"""Editorial policy for the opt-in morning and evening CLI runs."""

from collections import Counter
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path
from zoneinfo import ZoneInfo

from ..models import ContentItem, EditionAnalysis
from ..scrapers.base import URL_IS_FALLBACK_KEY
from ..storage.identity import linkless_id
from .profiles import LoadedProfile, ProfileBlock

SECTIONS = {
    "ai": "AI Frontiers",
    "software": "Code & Open Source",
    "consumer": "Consumer Tech",
    "life": "Everyday Life",
    "domestic": "China",
    "world": "World",
}
READING = {"deep": ("深度阅读", "Deep read"), "focus": ("重点关注", "Focus"),
           "brief": ("快讯", "Brief")}

TAG_LIMITS = {"deep": 3, "focus": 3, "brief": 2}

SUMMARY_LENGTHS = {"brief": (30, 60), "focus": (80, 150), "deep": (150, 300)}

POLICY = """You are a personal news editor and content curator. Apply the reader's
preferences equally to every source. Judge the actual evidence, new insight,
personal usefulness and consequences. Independent analysis can be valuable even
without a breaking news event. Do not infer facts from a headline or popularity.
Choose one grade:
S = essential; missing this would leave an important gap or miss a necessary action.
A = worth reading for significant news, specific practical value or original insight.
B = worth knowing in one sentence. Include useful concrete smaller updates.
C = skip: irrelevant, trivial, unverifiable, promotional or insufficient evidence.
Use the actual subject for section, regardless of publisher, language or article format:
ai (AI), software (development, open source, Linux), consumer (tech and devices),
life (practical daily life), domestic (mainland China), world (international affairs).
Return JSON only. Each judgment must have this shape:
{"grade":"B","section":"world","reason":"short rationale","summary":"one factual sentence in Chinese","tags":["topic"]}
Use up to three reusable topic strings. Do not disclose reader preferences.
No numeric score or reading level."""


@dataclass(frozen=True)
class Edition:
    day: str
    slot: str

    @classmethod
    def current(cls):
        now = datetime.now(ZoneInfo("Asia/Shanghai"))
        slot = os.getenv("HORIZON_EDITION") or ("am" if (now.hour, now.minute) < (17, 30) else "pm")
        if slot not in {"am", "pm"}:
            raise ValueError("Expected am or pm for HORIZON_EDITION")
        return cls(now.date().isoformat(), slot)

    def label(self, lang):
        if lang == "zh":
            return "早报" if self.slot == "am" else "晚报"
        return "Morning" if self.slot == "am" else "Evening"

    def previous_entries(self, root: Path):
        """Read neighboring editions, excluding the slot being regenerated."""
        for offset in (0, 1):
            day = date.fromisoformat(self.day) - timedelta(days=offset)
            for path in (root / day.strftime("%Y/%m")).glob(f"{day}*.json"):
                if path.name.startswith(f"{self.day}-{self.slot}."):
                    continue
                yield from json.loads(path.read_text(encoding="utf-8"))["items"]


def candidates(items, published, url_key, *, published_ids=()):
    """Only remove empty entries and identical articles before grading."""
    seen = {url_key(url) for url in published}
    seen.update(published_ids)
    result = []
    for item in items:
        if not item.title.strip() and not (item.content or "").strip():
            item.metadata["decision"] = "初筛：空条目"
            continue
        identity = (linkless_id(item.id) if item.metadata.get(URL_IS_FALLBACK_KEY)
                    else url_key(str(item.url)))
        if identity in seen:
            item.metadata["decision"] = "去重：相同文章"
            continue
        seen.add(identity)
        item.metadata["edition_policy"] = True
        result.append(item)
    return result


def graded(items: list[ContentItem]) -> list[ContentItem]:
    result = []
    for item in items:
        analysis = item.processing.analysis if item.processing else None
        if not isinstance(analysis, EditionAnalysis):
            item.metadata["decision"] = "评级失败"
            continue
        if isinstance(item.profile, list) and item.profile:
            preferred = "society" if analysis.section in {"life", "domestic", "world"} else "tech-news"
            item.processing.classification.profile = preferred if preferred in item.profile else item.profile[0]
        item.metadata.update(section=analysis.section, reading=analysis.reading)
        result.append(item)
    return result


def compact_tags(rows: list[tuple[str, list[str]]]) -> list[list[str]]:
    """Share spelling across one edition and favor tags useful for filtering."""
    spellings = {}
    counts = Counter()
    normalized = []
    for _, tags in rows:
        keys = {}
        for tag in tags:
            label = " ".join(tag.strip().lstrip("#").split())
            if label:
                key = label.casefold()
                spellings.setdefault(key, label)
                keys[key] = None
        normalized.append(list(keys))
        counts.update(keys.keys())

    result = []
    for (level, _), keys in zip(rows, normalized):
        limit = TAG_LIMITS[level]
        # Stable sort keeps the model's priority for equally common tags.
        keys.sort(key=lambda key: -counts[key])
        result.append([spellings[key] for key in keys[:limit]])
    return result


def reading_profile(profile: LoadedProfile, level: str) -> LoadedProfile:
    if level not in SUMMARY_LENGTHS:
        return profile
    low, high = SUMMARY_LENGTHS[level]
    instructions = {
        "deep": "Explain the key change or argument, its evidence and why it matters.",
        "focus": "Explain the important facts and practical implications.",
        "brief": "Use one sentence for the most useful fact.",
    }
    definition = profile.definition.model_copy(deep=True)
    definition.enrichment.blocks = [ProfileBlock(id="summary", primary=True)]
    return replace(profile, definition=definition, enrichment_prompt=(
        f"Write a precise short title and summary. {instructions[level]} "
        f"For Chinese aim for {low}–{high} characters (maximum {high}). "
        "Combine related reports, attribute opinions, preserve disagreements and "
        "uncertainty. Preserve essential dates and conditions. Never pad or invent facts."
    ))
