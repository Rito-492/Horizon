"""Issue identity and priority for the personal morning and evening editions."""

from html import unescape
import re
from urllib.parse import urlsplit

from ..models import ContentArtifact, ContentBlock, ContentItem, SourceType
from ..scrapers.base import URL_IS_FALLBACK_KEY

# A roundup can cover several topics. Its issue number, not its lead story,
# distinguishes it from earlier editions and individual news articles.
ISSUES = {
    "weekly": ("blog", "deep", "科技爱好者周刊"),
    "monthly": ("software", "focus", "HelloGitHub"),
}


def issue_id(url: str) -> tuple[str, int] | None:
    parsed = urlsplit(url)
    host = (parsed.hostname or "").removeprefix("www.")
    path = parsed.path.rstrip("/")
    if host == "ruanyifeng.com":
        match = re.fullmatch(r"/blog/\d{4}/\d{2}/weekly-issue-(\d{1,6})\.html", path)
        if match:
            return "weekly", int(match[1])
    if host == "hellogithub.com":
        match = re.fullmatch(r"/periodical/volume/(\d{1,6})", path)
        if match:
            return "monthly", int(match[1])
    return None


def mark_subscriptions(items, feeds):
    """Recognize official issues before a richer aggregator copy can replace them."""
    rules = {feed.name: feed.edition_priority for feed in feeds if feed.enabled}
    for item in items:
        item.metadata.pop("decision", None)
        item.metadata.pop("priority", None)
        if item.source_type != SourceType.RSS:
            continue
        meta = item.metadata
        rule = rules.get(meta.get("feed_name"))
        if rule == "preferred":
            meta["priority"] = rule
        elif rule in ISSUES:
            identity = issue_id(str(item.url))
            number = re.search(r"第\s*(\d{1,6})\s*期", item.title)
            if (not identity or not number or identity != (rule, int(number[1]))
                    or ISSUES[rule][2] not in item.title or meta.get(URL_IS_FALLBACK_KEY)):
                continue
            text = unescape(re.sub(r"<[^>]*>", " ", item.content or ""))
            if not re.search(r"\w", text) or text.strip() == item.title.strip():
                meta["decision"] = "初筛：正式刊期缺少正文"
                continue
            meta["priority"] = rule


def required(item: ContentItem) -> bool:
    return item.metadata.get("priority") in ISSUES


def protected(item: ContentItem) -> bool:
    return item.metadata.get("section") == "arch" or required(item)


def priority(item: ContentItem) -> int:
    if item.metadata.get("section") == "arch":
        return 3
    if required(item):
        return 2
    return int(item.metadata.get("priority") == "preferred")


def finalize_issues(items, languages):
    """Retain the official title and link even if an individual summary fails."""
    for item in items:
        if not required(item):
            continue
        for lang in languages:
            artifact = item.processing.artifacts.get(lang)
            if artifact:
                artifact.title = item.title
            else:
                text = ("本期摘要生成失败，请点击标题阅读原刊。" if lang == "zh"
                        else "Summary unavailable. Open the title to read the original issue.")
                item.processing.artifacts[lang] = ContentArtifact(
                    language=lang, title=item.title,
                    blocks=[ContentBlock(id="summary", title="Summary", content=text, primary=True)],
                )
                item.metadata["decision"] = "必选：摘要失败，保留原刊链接"
