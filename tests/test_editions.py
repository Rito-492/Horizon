import asyncio
from collections import Counter
import json
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from pydantic import HttpUrl

from scripts.subscriptions import directory
from src.models import Config, ContentItem, SourceType
from src.orchestrator import HorizonOrchestrator, _deduplication_url_key
from src.processing import editions
from src.storage.manager import StorageManager

ROOT = Path(__file__).resolve().parents[1]


def config():
    return Config.model_validate_json((ROOT / "data/config.github.json").read_text())


def item(n, title="Article", section="ai", reading="deep", **meta):
    profile = "society" if section in ("world", "domestic", "life") else "tech-news"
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
    assert "澎湃质量观" not in directory(c)
    assert "澎湃新闻 · 中国政库" in directory(c)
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
        policy = digest.edition_limits.selection[slot]
        batch = []
        for section in policy.sections:
            for i in range(12):
                article = item(f"{section}-{i}", section=section)
                article.url = HttpUrl(f"https://author{i}.example.com/{article.id}")
                batch.append(article)
        selected = editions.assign_reading(editions.prioritize(batch), slot, digest.edition_limits)
        assert len(selected) == expected
        assert Counter(i.metadata["section"] for i in selected) == policy.sections
        counts.update(i.metadata["reading"] for i in selected)
    assert counts == {"deep": 5, "focus": 12, "brief": 33}


def test_briefs_do_not_expand_to_fill_other_tiers():
    items = editions.prioritize([item(f"{s}-{i}", section=s, reading="brief")
                                 for s in ("ai", "software", "consumer", "life", "domestic")
                                 for i in range(10)])
    selected = editions.assign_reading(items, "pm", config().digest.edition_limits)
    assert len(selected) == 13
    assert all(i.metadata["reading"] == "brief" for i in selected)
    assert {"life", "domestic"} <= {i.metadata["section"] for i in selected}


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
        if "deduplication assistant" in kwargs["system"]:
            return json.dumps({"duplicates": [], "published_matches": []})
        if "content curator" in kwargs["system"]:
            assert '"reading"' in kwargs["system"]
            assert "at most 2 reusable topic tags" in kwargs["system"]
            return json.dumps({"section": "ai", "reading": "brief", "summary": "news",
                               "tags": ["Mistral", "AI", "AI", "models"],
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
    assert json.loads((out / "tags.json").read_text()) == {"Mistral": 2, "AI": 2}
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
        assert article["group"] == "AI Frontiers"
        assert article["tags"] == ["Mistral", "AI"]
        assert "## AI Frontiers" in post.read_text()
        assert "**标签**: `#Mistral`, `#AI`\n" in post.read_text()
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


def test_source_caps_and_manual_arch_priority():
    batch = [item(i) for i in range(8)]
    for article in batch:
        article.source_type = SourceType.HACKERNEWS
    batch.extend(item(i, section="consumer", feed_name="IT之家") for i in range(8, 15))
    batch.extend(item(i, section="life", feed_name="中国天气网") for i in range(15, 20))
    batch.extend(item(i, section="blog") for i in range(20, 25))
    batch.append(item(25, category="arch"))
    selected = editions.assign_reading(editions.prioritize(batch), "am", config().digest.edition_limits)
    assert selected[0].metadata["section"] == "arch"
    assert Counter(i.metadata["section"] for i in selected) == {
        "arch": 1, "ai": 5, "consumer": 4, "life": 1, "blog": 2,
    }


@pytest.mark.parametrize("n,expected", [(0, 0), (1, 0), (2, 1), (3, 2)])
def test_world_stays_secondary_in_morning(n, expected):
    batch = [item(f"world-{i}", section="world") for i in range(5)]
    batch.extend(item(i, section="domestic") for i in range(n))
    selected = editions.assign_reading(editions.prioritize(batch), "am", config().digest.edition_limits)
    assert sum(i.metadata["section"] == "world" for i in selected) == expected


def test_thresholds_are_per_section_only_in_editions(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    for name, threshold in config().digest.edition_limits.thresholds.items():
        article, = editions.prioritize([item(1, section=name, edition_policy=True)])
        article.processing.analysis.score = threshold
        assert runner.passes_profile_filter(article)
        article.processing.analysis.score -= 0.5
        assert not runner.passes_profile_filter(article)
        assert runner.passes_profile_filter(article, threshold=5)
    article = item(1, section="life")
    article.processing.analysis.score = 6
    assert not runner.passes_profile_filter(article)


def test_cross_edition_dedup_requires_a_valid_pair_and_protects_arch(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [[0, 1]],
        "published_matches": [[0, "P0"], [2, "P9"], [True, "P0"], [3, "P0"], [2, {}]],
    })
    batch = editions.prioritize([item(0), item(1), item(2), item(3, category="arch")])
    result = asyncio.run(runner.merge_topic_duplicates(batch, previous_titles=("昨天的公告",)))
    assert [i.id for i in result] == ["2", "3"]
    assert "昨天的公告" in runner.ai_client.complete.call_args.kwargs["user"]
    runner.ai_client.complete.return_value = json.dumps({"published_matches": [[0, "P0"]]})
    assert not asyncio.run(runner.merge_topic_duplicates(batch[:1], previous_titles=("昨天的公告",)))


def test_edition_tags_share_spelling_and_prefer_reusable_topics():
    assert editions.compact_tags([
        ("focus", ["   #Apple  ", "apple", " ", "iOS", "Test"]),
        ("brief", ["Private relay", "IOS", "Relay"]),
        ("deep", ["#Apple", "AI   models", "#", "test-case", "extra"]),
        ("brief", []),
    ]) == [
        ["Apple", "iOS", "Test"], ["iOS", "Private relay"],
        ["Apple", "AI models", "test-case"], [],
    ]


def test_tag_limit_uses_final_reading_tier():
    limits = config().digest.edition_limits
    limits.pm.deep = limits.pm.focus = 0
    article = item("shortened", reading="deep")
    article.processing.analysis.tags = ["Python", "Tooling", "CLI"]
    result, = editions.assign_reading(editions.prioritize([article]), "pm", limits)
    assert result.metadata["reading"] == "brief"
    assert result.processing.analysis.tags == ["Python", "Tooling"]
    assert all(label.isascii() for label in editions.SECTIONS.values())


def test_linkless_feed_entries_survive_selection_archive_and_api(tmp_path):
    from src.ai.summarizer import DailySummarizer
    from src.scrapers.base import URL_IS_FALLBACK_KEY
    from src.storage.digests import save_digest
    from src.storage.public_api import build

    feed = HttpUrl("https://example.com/notes.xml")
    rows = [item(i, title=f"Story {i}") for i in range(3)]
    for row in rows:
        row.url = feed
        row.metadata[URL_IS_FALLBACK_KEY] = True
    selected = editions.candidates(rows[:2], [], [str(feed)], _deduplication_url_key)
    assert len(selected) == 2
    renderer = DailySummarizer()
    view = renderer.build_view(editions.prioritize(selected), "zh")
    assert str(feed) not in renderer.render_summary(view, "2026-12-18", 2, "zh")
    save_digest(tmp_path, "2026-12-18", "zh", 2, view, edition="am")
    build(tmp_path / "digests", tmp_path / "api")
    published = json.loads((tmp_path / "api/latest.json").read_text())["items"]
    assert len({i["article_id"] for i in published}) == 2
    assert all(i["url"] is None for i in published)
    remaining = editions.candidates(rows, [], [], _deduplication_url_key,
                                    published_ids=[i["id"] for i in published])
    assert remaining == [rows[2]]


@pytest.mark.parametrize("slot", ["am", "pm"])
def test_extra_briefs_only_use_spare_capacity(slot):
    limits = config().digest.edition_limits
    policy = limits.selection[slot]
    batch = [item(f"{name}-{i}", section=name) for name in policy.extra_briefs
             for i in range(policy.sections[name] + 3)]
    selected = editions.assign_reading(editions.prioritize(batch), slot, limits)
    assert Counter(i.metadata["section"] for i in selected) == {
        name: policy.sections[name] + 1 for name in policy.extra_briefs
    }
    assert all(i.metadata["reading"] == "brief" for i in selected[-3:])
    policy.extra_briefs.clear()
    assert len(editions.assign_reading(batch, slot, limits)) == len(selected) - 3


def test_extra_briefs_respect_regular_source_slots_and_score():
    limits = config().digest.edition_limits
    limits.pm.brief = 1
    batch = [item(i, section="life") for i in range(6)]
    batch[3].metadata["feed_name"] = "中国天气网"
    batch[4].processing.analysis.score = 6
    batch[5].processing.analysis.score = 7
    batch.append(item(6, section="consumer", feed_name="中国天气网"))
    batch[-1].processing.analysis.score = 6
    selected = editions.assign_reading(editions.prioritize(batch), "pm", limits)
    assert [i.id for i in selected] == ["0", "6", "1", "2", "5"]
    assert selected[-1].metadata["reading"] == "brief"
