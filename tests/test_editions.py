import asyncio
from collections import Counter
import json
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest

from scripts.subscriptions import directory
from src.models import Config, ContentItem
from src.orchestrator import HorizonOrchestrator, _deduplication_url_key
from src.processing import editions
from src.storage.manager import StorageManager

ROOT = Path(__file__).resolve().parents[1]


def config():
    return Config.model_validate_json((ROOT / "data/config.github.json").read_text())


def item(n, title="Article", section="ai", reading="deep", **meta):
    profile = "society" if section in ("world", "domestic") else "tech-news"
    return ContentItem.model_validate({
        "id": str(n), "title": title, "source_type": "rss",
        "published_at": "2026-12-15T01:00:00Z", "url": f"https://example.com/{n}",
        "metadata": meta, "profile": profile,
        "processing": {
            "classification": {"profile": profile, "method": "source_override"},
            "analysis": {"section": section, "score": 8, "reason": "ok",
                         "reading": reading, "summary": title}
        }
    })


def test_source_policy():
    c = config()
    assert "finance-news" not in directory(c)
    assert "HelloGitHub" in directory(c) and "BBC World" in directory(c)
    batch = [item(1, "领券立减"), item(2, "游戏更新"), item(3, "Linux", category="arch"),
             item(4, "Manual intervention required", category="arch"),
             item(5, section="drop"), item(6)]
    batch += [item(i, feed_name="IT之家") for i in range(10, 70)]
    kept = editions.candidates(batch, c.sources.rss, ["https://example.com/6?utm_source=x"],
                               _deduplication_url_key)
    assert len(kept) == 14
    accepted = editions.prioritize(kept)
    assert len(accepted) == 13
    assert accepted[0].metadata["section"] == "arch"
    assert accepted[0].processing.analysis.score == 10


@pytest.mark.parametrize("n", [0, 1, 2, 3])
def test_domestic_first(n):
    batch = [item("bbc", section="world"), item("tg", section="world")]
    batch += [item(i, section="domestic") for i in range(n)]
    ranked = editions.rank(editions.prioritize(batch))
    assert [i.id for i in ranked[:3]] == [str(i) for i in range(min(n, 2))] + (
        ["bbc"] if n >= 2 else []
    )
    assert "tg" not in [i.id for i in ranked]


def test_limits():
    counts = Counter()
    digest = config().digest
    assert digest.max_items is None
    for slot, expected in (("am", 30), ("pm", 20)):
        selected = editions.assign_reading(
            editions.prioritize([item(i) for i in range(60)]), slot, digest.edition_limits
        )
        assert len(selected) == expected
        counts.update(i.metadata["reading"] for i in selected)
    assert counts == {"deep": 8, "focus": 17, "brief": 25}


def test_briefs_do_not_expand_to_fill_other_tiers():
    items = editions.prioritize([item(i, reading="brief") for i in range(40)])
    assert len(editions.assign_reading(items, "pm", config().digest.edition_limits)) == 10


@pytest.mark.parametrize("minute, expected", [(35, "am"), (36, "pm")])
def test_manual_edition_boundary(monkeypatch, minute, expected):
    now = editions.datetime(2026, 12, 16, 18, minute)
    monkeypatch.delenv("HORIZON_EDITION", raising=False)
    with patch.object(editions, "datetime") as clock:
        clock.now.return_value = now
        assert editions.Edition.current().slot == expected
        monkeypatch.setenv("HORIZON_EDITION", "am")
        assert editions.Edition.current().slot == "am"


def test_chinese_runs_keep_both_editions(tmp_path, monkeypatch):
    c = config()
    c.ai.throttle_sec = 0
    c.processing.profiles_dir = str(ROOT / "profiles")
    monkeypatch.chdir(tmp_path)
    runner = HorizonOrchestrator(c, StorageManager(str(tmp_path / "data")))
    first = item(1)
    second = item(2)
    runner.fetch_all_sources = AsyncMock(side_effect=[[first], [first, second], [first, second]])

    async def complete(**kwargs):
        if "content curator" in kwargs["system"]:
            assert '"reading"' in kwargs["system"]
            return json.dumps({"section": "ai", "reading": "brief", "summary": "news",
                               "reason": "original", "score": 8})
        assert "one sentence" in kwargs["system"]
        return json.dumps({"title": "News", "blocks": [
            {"id": "summary", "title": "Summary", "content": "One fact."}
        ]})
    runner.ai_client = AsyncMock()
    runner.ai_client.complete = complete
    for slot in ("am", "pm", "pm"):
        monkeypatch.setattr(editions.Edition, "current", lambda: editions.Edition("2026-12-15", slot))
        asyncio.run(runner.run())

    from src.storage.public_api import build
    root = tmp_path / "data/digests"
    out = tmp_path / "api"
    build(root, out)
    run = json.loads((out / "latest.json").read_text())["run"]
    assert run["attempted"] == run["candidates"] == 1
    assert run["failed"] == 0
    assert run["by_section"] == {"ai": 1}
    entries = json.loads((root / "index.json").read_text())["entries"]
    assert [e["edition"] for e in entries] == ["pm", "am"]
    assert {e["language"] for e in entries} == {"zh"}
    assert len(list((tmp_path / "data/summaries").glob("*.md"))) == 2
    for entry in entries:
        payload = json.loads((root / entry["path"]).read_text())
        assert payload["selected"] == 1
        article = payload["items"][0]
        assert article["url"].endswith("1" if entry["edition"] == "am" else "2")
        assert article["profile"] == "tech-news"
        assert article["reading"] == "brief" and article["section"] == "ai"
        post = tmp_path / f"docs/_posts/2026-12-15-summary-{entry['edition']}-{entry['language']}.md"
        timestamp = "06:36" if entry["edition"] == "am" else "18:36"
        assert f"date: 2026-12-15 {timestamp}:00 +0800" in post.read_text()
        assert article["group"] in post.read_text()
        assert ("早报" if entry["edition"] == "am" else "晚报") in post.read_text()


def test_trending_uses_channel_date_only_when_enabled():
    from datetime import datetime, timezone

    import httpx
    from src.scrapers.rss import RSSScraper

    feed = next(f for f in config().sources.rss if f.category == "github-trending")
    xml = """<rss version="2.0"><channel><title>Daily</title>
        <pubDate>Mon, 14 Dec 2026 15:05:11 GMT</pubDate>
        <item><title>Repo</title><link>https://example.com/repo</link></item>
        </channel></rss>"""

    async def check():
        transport = httpx.MockTransport(lambda request: httpx.Response(200, text=xml))
        async with httpx.AsyncClient(transport=transport) as client:
            scraper = RSSScraper([feed], client)
            since = datetime(2026, 12, 14, tzinfo=timezone.utc)
            result = await scraper.fetch(since)
            assert result.items[0].published_at.hour == 15
            feed.use_feed_date = False
            assert not (await scraper.fetch(since)).items

    asyncio.run(check())
