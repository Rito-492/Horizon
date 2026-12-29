"""Reader-facing HTTP links shared by collection and digest rendering."""

import logging
import re
from urllib.parse import quote, urlsplit

from pydantic import HttpUrl

logger = logging.getLogger(__name__)


def _validated(text: str, context: str) -> str | None:
    # Check before HttpUrl repairs missing slashes or normalizes numeric hosts.
    if not re.match(r"^https?://", text, re.I) or re.search(r"[\\\x00-\x1f\x7f]", text):
        return None
    parts = urlsplit(text)
    if not parts.hostname or "@" in parts.netloc:
        return None

    url = HttpUrl(text)
    host = url.host or ""
    if re.fullmatch(r"[0-9.]+", host):
        if parts.hostname != host:
            return None
        # Telegram auto-links dotted versions. Preserve IP links with a port,
        # path, query or fragment, and explicit URLs in the surrounding text.
        bare = parts.port is None and parts.path in ("", "/") and not parts.query and not parts.fragment
        if bare and re.search(rf"(?<!//)(?<![\d.]){re.escape(host)}(?!\d)", context):
            return None
    return str(url)


def public_url(raw: object, *, context: str = "", field: str = "url") -> str | None:
    """Drop individual bad links without logging their potentially sensitive values."""
    if raw is None:
        return None
    if isinstance(raw, (str, HttpUrl)):
        try:
            link = _validated(str(raw), context)
            if link:
                return link
        except ValueError:
            pass
    logger.warning("Discarding invalid or ambiguous %s", field)
    return None


def encode_digest_url(url: str) -> str:
    """Encode Markdown delimiters such as parentheses, preserving existing escapes.

    Square brackets are kept only in the host, where IPv6 addresses need them.
    """
    encoded = quote(url, safe=":/?#[]@!$&'*,;=~%+")
    try:
        host = urlsplit(encoded).netloc
    except ValueError:
        return encoded
    before, separator, after = encoded.partition(f"//{host}")
    return before + separator + after.replace("[", "%5B").replace("]", "%5D")
