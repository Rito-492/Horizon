"""Validation shared by scrapers that consume RSS or Atom."""

import feedparser
from bs4 import BeautifulSoup, NavigableString


def validate_feed(feed: feedparser.FeedParserDict, *, allow_mislabeled: bool = False) -> bool:
    """Keep recoverable entries, but require a recognizable feed for an empty result."""
    if feed.entries:
        return True
    # An empty body can omit version; a well-formed HTML page can have bozo=False.
    if not feed.get("version"):
        return False
    return not feed.bozo or (
        allow_mislabeled and isinstance(feed.get("bozo_exception"), feedparser.NonXMLContentType)
    )


_BLOCKS = ("p", "div", "li", "pre", "blockquote", "tr", "h1", "h2", "h3", "h4", "h5", "h6")


def html_to_text(value: str) -> str:
    """Preserve inline text, paragraph boundaries and indentation in code blocks."""
    if "<" not in value and "&" not in value:
        return value

    soup = BeautifulSoup(value, "lxml")
    for block in soup.find_all(_BLOCKS):
        previous = block.previous_sibling
        # Ignore formatting whitespace between blocks, never inside preformatted text.
        if (
            isinstance(previous, NavigableString)
            and previous.isspace()
            and getattr(previous.previous_sibling, "name", None) in _BLOCKS
            and block.find_parent("pre") is None
        ):
            previous.extract()
        elif previous is not None and previous.name not in _BLOCKS:
            # Hacker News often starts with bare text followed by a <p>.
            block.insert_before("\n\n")
        block.append("\n\n")
    for br in soup.find_all("br"):
        br.replace_with("\n")
    for cell in soup.find_all(["td", "th"]):
        cell.append(" ")
    return soup.get_text().replace("\xa0", " ").strip("\r\n")


def feed_text(value: object, media_type: object) -> str:
    if not isinstance(value, str):
        return ""
    media_type = str(media_type).partition(";")[0].strip().lower()
    if media_type in {"text/html", "html", "xhtml", "application/xhtml+xml"}:
        return html_to_text(value)
    return value


def feed_field(entry: dict, field: str) -> str:
    detail = entry.get(f"{field}_detail")
    if detail is None:
        # feedparser copies content into a missing summary without its type.
        value, content = entry.get(field), entry.get("content")
        parts = content if isinstance(content, (list, tuple)) else []
        detail = next((part for part in parts if isinstance(part, dict) and part.get("value") == value), None)
    media_type = detail.get("type") if isinstance(detail, dict) else None
    return feed_text(entry.get(field), media_type)
