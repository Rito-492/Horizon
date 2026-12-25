"""Turn public publisher indexes into dated entries for the feed pipeline."""

from datetime import datetime, timezone
from email.utils import format_datetime
import json
import re
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
import httpx

from ..models import RSSSourceConfig
from ..url_security import DEFAULT_MAX_ARTICLE_BYTES, safe_request

SHANGHAI = ZoneInfo("Asia/Shanghai")


def _links(kind: str, response: httpx.Response, since: datetime) -> list[tuple[str, str]]:
    """Only follow canonical article paths, never arbitrary links from the list."""
    links = {}
    if kind == "gov_policy":
        rows = response.json()
        if not rows:
            raise ValueError("Missing policy index")
        first_date = since.astimezone(SHANGHAI).date().isoformat()
        for row in rows:
            url = row["URL"]
            if row["DOCRELPUBTIME"] < first_date:
                continue
            if re.fullmatch(r"https://www\.gov\.cn/zhengce/(?:content/)?\d{6}/content_\d+\.htm", url):
                links[url] = row["TITLE"]
    else:
        page = BeautifulSoup(response.text, "html.parser")
        if kind == "thepaper":
            data = page.select_one("script#__NEXT_DATA__")
            if not data:
                raise ValueError("Missing The Paper index")
            rows = json.loads(data.text)["props"]["pageProps"]["data"]["list"]
            for row in rows:
                # Outbound syndication (CCTV, People etc.) redirects to a
                # different publisher. Skip before spending the article budget.
                if row.get("link"):
                    continue
                if int(row["pubTimeLong"]) < since.timestamp() * 1000:
                    continue
                if str(row["contId"]).isdigit():
                    links[f"https://www.thepaper.cn/newsDetail_forward_{row['contId']}"] = row["name"]
        elif kind == "china_weather":
            cards = page.select(".toutiaoright .newcard")
            if not cards:
                raise ValueError("Missing weather headlines")
            # National headlines and travel outlook, excluding the international carousel.
            for card in cards[:2]:
                for a in card.select("a[href]"):
                    if re.fullmatch(r"https?://news\.weather\.com\.cn/\d{4}/\d{2}/\d+\.shtml", a["href"]):
                        links[a["href"].replace("http:", "https:")] = a.get_text(strip=True)
            if not links:
                raise ValueError("No weather article links")
    return list(links.items())


def _article(kind: str, html: str) -> tuple[datetime, str]:
    page = BeautifulSoup(html, "html.parser")
    if kind == "thepaper":
        stamp = page.select_one('meta[property="article:published_time"]')
        if not stamp or not stamp.get("content"):
            raise ValueError("Missing The Paper publication time")
        published = datetime.fromisoformat(stamp["content"])
        selector = 'div[class*="cententWrap"] p, div[class*="contentWrap"] p'
    elif kind == "gov_policy":
        stamp = page.select_one('meta[name="firstpublishedtime"]')
        published = datetime.strptime(stamp["content"], "%Y-%m-%d-%H:%M:%S").replace(tzinfo=SHANGHAI)
        selector = ".trs_editor_view p, #UCAP-CONTENT p"
    else:
        stamp = page.select_one(".articleTimeSizeleft span")
        published = datetime.strptime(stamp.get_text(strip=True), "%Y-%m-%d %H:%M:%S").replace(tzinfo=SHANGHAI)
        selector = ".articleBody p"
    text = "\n".join(p.get_text(strip=True) for p in page.select(selector)).strip()
    if not text or not published.tzinfo:
        raise ValueError("Missing article body or publication time")
    return published, text


def juya_stories(issue: dict) -> list[dict]:
    """Split a Juya issue at linked story headings, ignoring the overview and footer."""
    page = BeautifulSoup(issue["content"][0]["value"], "html.parser")
    stories = []
    for heading in page.select("h3"):
        link = heading.select_one("a[href]")
        if not link or not link.get_text(strip=True):
            continue
        paragraphs = []
        for block in heading.find_next_siblings():
            if block.name in {"h1", "h2", "h3", "hr"}:
                break
            if block.name in {"blockquote", "p"}:
                text = block.get_text(strip=True)
                if text.startswith("相关链接"):
                    break
                if text:
                    paragraphs.append(text)
        stories.append(dict(title=link.get_text(strip=True), link=link["href"],
                            summary="\n".join(paragraphs), published=issue["published"]))
    if not stories:
        raise ValueError("Missing Juya story headings")
    return stories


def _lmsys_entries(html: str, since: datetime, failures: dict[str, str]) -> list[dict]:
    """Read the Next.js post list without executing publisher scripts."""
    chunks = []
    prefix = "self.__next_f.push("
    for script in BeautifulSoup(html, "html.parser").select("script"):
        if script.text.startswith(prefix + "[1,"):
            payload, _ = json.JSONDecoder().raw_decode(script.text[len(prefix):])
            chunks.append(payload[1])
    _, marker, data = "".join(chunks).partition('"posts":')
    if not marker:
        raise ValueError("Missing LMSYS post index")
    posts, _ = json.JSONDecoder().raw_decode(data.lstrip())
    if not isinstance(posts, list) or not posts:
        raise ValueError("Invalid LMSYS post index")

    entries = {}
    now = datetime.now(timezone.utc)
    for index, post in enumerate(posts, 1):
        try:
            slug = post["slug"]
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", slug) or slug in {".", ".."}:
                raise ValueError("Invalid LMSYS slug")
            # The publisher supplies a calendar date only, sometimes different from the slug.
            date = post["date"].split(" (Updated")[0].strip()
            pattern = "%b %d, %Y" if len(date.partition(" ")[0]) == 3 else "%B %d, %Y"
            published = datetime.strptime(date, pattern).replace(tzinfo=timezone.utc)
            if since <= published <= now:
                entries[slug] = dict(link=f"https://www.lmsys.org/blog/{slug}/",
                                     title=post["title"], published=format_datetime(published),
                                     summary=post.get("excerpt") or "")
        except (KeyError, TypeError, ValueError) as exc:
            failures[f"LMSYS Blog/entry:{index}"] = str(exc)
    return list(entries.values())


async def publisher_entries(
    source: RSSSourceConfig, response: httpx.Response, since: datetime,
    client: httpx.AsyncClient, failures: dict[str, str],
) -> list[dict]:
    if source.feed_format == "lmsys":
        return _lmsys_entries(response.text, since, failures)
    links = _links(source.feed_format, response, since)
    entries = []
    limit = source.candidate_limit or 10
    # Bounded requests per publisher, including a few spare links for stale headlines.
    for index, (url, title) in enumerate(links[:limit + 3], 1):
        try:
            article = await safe_request(client, "GET", url, max_bytes=DEFAULT_MAX_ARTICLE_BYTES)
            article.raise_for_status()
            if source.feed_format == "thepaper" and article.url.host != "www.thepaper.cn":
                continue
            published, content = _article(source.feed_format, article.text)
            if since <= published <= datetime.now(timezone.utc):
                entries.append(dict(link=url, title=title, published=format_datetime(published),
                                    summary=content))
                if len(entries) >= limit:
                    break
        except (httpx.HTTPError, ValueError, KeyError, TypeError, AttributeError) as exc:
            failures[f"{source.name}/article:{index}"] = type(exc).__name__
    return entries
