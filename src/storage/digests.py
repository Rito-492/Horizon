"""Versioned public JSON derived from the same localized view as Markdown."""

from datetime import date, datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from pydantic import HttpUrl, ValidationError

from .._file_utils import _atomic_write_text
from ..ai.localization import normalize_language
from ..ai.summarizer import DailySummaryView, SummaryItemView
from ..scrapers.base import URL_IS_FALLBACK_KEY
from .identity import linkless_id
from .manager import safe_output_path


SCHEMA_VERSION = 1
_FILENAME = re.compile(r"(\d{4}-\d{2}-\d{2})(?:-(am|pm))?\.([A-Za-z]{2,8}(?:[-_][a-zA-Z0-9]{1,8})*)\.json")


def digest_date() -> str:
    """Use the publication timezone without changing the UTC collection window."""
    name = os.getenv("HORIZON_TIMEZONE")
    return datetime.now(ZoneInfo(name) if name else timezone.utc).date().isoformat()


def _link(raw: object) -> str | None:
    if not isinstance(raw, (str, HttpUrl)):
        return None
    try:
        url = HttpUrl(raw)
    except ValidationError:
        return None
    return None if url.username or url.password else str(url)


def _news(entry: SummaryItemView, profile: str, group: str, language: str) -> dict:
    item = entry.item
    analysis = item.processing.analysis if item.processing else None
    artifact = item.processing.artifacts.get(language) if item.processing else None
    meta = item.metadata
    if meta.get("edition_policy") and item.processing:
        profile = item.processing.classification.profile

    def localized(text: str) -> str:
        return normalize_language(text, language)

    # Only expose fields intended for readers. Never serialize raw metadata/content.
    blocks = artifact.blocks if artifact else []
    summary = next((block.content for block in blocks if block.primary), "")
    if not artifact and analysis:
        summary = analysis.summary
    source = meta.get("feed_name") or item.author or "unknown"
    if meta.get("subreddit"):
        source = f"r/{meta['subreddit']} · {source}"
    linkless = meta.get(URL_IS_FALLBACK_KEY)
    url = None if linkless else _link(item.url)
    discussion = _link(meta.get("discussion_url"))
    return {
        "id": (linkless_id(item.id) if linkless else
               sha256(f"{profile}\0{item.id}\0{item.url}".encode()).hexdigest()[:24]),
        **({key: meta[key] for key in ("section", "reading") if key in meta}
           if meta.get("edition_policy") else {}),
        "anchor": entry.anchor_id,
        "profile": profile,
        "group": group,
        "title": entry.title,
        "score": analysis.score if analysis else None,
        "category": meta.get("category") if isinstance(meta.get("category"), str) else None,
        "tags": [localized(tag) for tag in analysis.tags] if analysis else [],
        "source_type": item.source_type.value,
        "source": str(source),
        "published_at": item.published_at.isoformat(),
        "url": url,
        "discussion_url": discussion if discussion != url else None,
        "summary": localized(summary),
        "sections": [
            {"title": localized(block.title), "content": localized(block.content)}
            for block in blocks if not block.primary
        ],
        "references": [
            {"title": localized(ref.title), "url": _link(ref.url)}
            for ref in artifact.sources
        ] if artifact else [],
    }


def save_digest(
    data_dir: Path, day: str, language: str, total: int, view: DailySummaryView,
    *, edition: str = "", run: dict | None = None,
) -> Path:
    """Write one edition, then rebuild a small, deterministic index from filenames."""
    if edition not in {"", "am", "pm"}:
        raise ValueError("Invalid digest edition")
    suffix = f"-{edition}" if edition else ""
    filename = f"{day}{suffix}.{language}.json"
    if not _FILENAME.fullmatch(filename):
        raise ValueError("Invalid digest date or language")
    published = date.fromisoformat(day)
    root = data_dir / "digests"
    folder = root / published.strftime("%Y/%m")
    folder.mkdir(parents=True, exist_ok=True)
    path = safe_output_path(folder, filename)
    digest = {
        "schema_version": SCHEMA_VERSION,
        "date": day,
        **({"edition": edition} if edition else {}),
        "language": language,
        **({"run": run} if run is not None else {}),
        "total": total,
        "selected": view.item_count,
        "items": [
            _news(entry, group.profile_id, group.name, language)
            for group in view.groups for entry in group.items
        ],
    }
    _atomic_write_text(path, json.dumps(digest, ensure_ascii=False, indent=2) + "\n")

    entries = []
    for file in sorted(root.glob("????/??/*.json"), reverse=True):
        match = _FILENAME.fullmatch(file.name)
        if match and file.is_file():
            entries.append({
                "date": match[1], "language": match[3],
                **({"edition": match[2]} if match[2] else {}),
                "path": file.relative_to(root).as_posix(),
            })
    entries.sort(key=lambda e: (e["date"], e.get("edition", ""), e["language"]), reverse=True)
    index = {"schema_version": SCHEMA_VERSION, "entries": entries}
    _atomic_write_text(root / "index.json", json.dumps(index, indent=2) + "\n")
    return path
