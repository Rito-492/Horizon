import asyncio
import json
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from pydantic import HttpUrl

from scripts.subscriptions import directory
from src.models import Config, ContentItem, EditionAnalysis, RSSSourceConfig
from src.orchestrator import HorizonOrchestrator, _deduplication_url_key
from src.processing import editions
from src.run_metrics import RunMetrics
from src.storage.manager import StorageManager, read_config_data

ROOT = Path(__file__).resolve().parents[1]


def config():
    return Config.model_validate(read_config_data(ROOT / "data/config.github.json"))


def item(n, title="Article", section="ai", grade="A", **meta):
    profile = "society" if section in ("world", "domestic", "life") else "tech-news"
    return ContentItem.model_validate({
        "id": str(n), "title": title, "source_type": "rss",
        "published_at": "2026-12-15T01:00:00Z", "url": f"https://example.com/{n}",
        "metadata": {"edition_policy": True, **meta}, "profile": profile,
        "processing": {
            "classification": {"profile": profile, "method": "source_override"},
            "analysis": {"section": section, "grade": grade, "reason": "ok",
                         "summary": title}
        }
    })


def test_directory_and_preferences_follow_sibling_files():
    c = config()
    feeds = json.loads((ROOT / "data/sources.json").read_text())["rss"]
    assert [f.name for f in c.sources.rss] == [f["name"] for f in feeds]
    assert c.digest.preferences == (ROOT / "data/preferences.md").read_text().strip()
    assert "评级" not in directory(c).splitlines()[0]


def test_no_sampling_or_keyword_exclusions():
    batch = [item(i, "游戏引擎", feed_name="IT之家") for i in range(75)]
    batch.append(item("a", "Linux release", category="arch"))
    kept = editions.candidates(batch, ["https://example.com/6?utm_source=x"],
                               _deduplication_url_key)
    assert len(kept) == 75
    assert batch[6] not in kept and batch[-1] in kept


@pytest.mark.parametrize("minute, expected", [(29, "am"), (30, "pm")])
def test_manual_edition_boundary(monkeypatch, minute, expected):
    now = editions.datetime(2026, 12, 16, 17, minute)
    monkeypatch.delenv("HORIZON_EDITION", raising=False)
    with patch.object(editions, "datetime") as clock:
        clock.now.return_value = now
        assert editions.Edition.current().slot == expected
        monkeypatch.setenv("HORIZON_EDITION", "am")
        assert editions.Edition.current().slot == "am"


def test_chinese_runs_keep_both_editions(tmp_path, monkeypatch):
    c = config()
    c.digest.preferences = "关注自托管"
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
            assert "自托管" in kwargs["system"]
            return json.dumps({"section": "ai", "grade": "B", "summary": "news",
                               "tags": ["Mistral", "AI", "AI", "models"],
                               "reason": "original"})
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
        timestamp = "05:30" if entry["edition"] == "am" else "17:30"
        assert f"date: 2026-12-15 {timestamp}:00 +0800" in post.read_text()
        assert article["group"] == "AI Frontiers"
        assert article["tags"] == ["Mistral", "AI"]
        assert article["score"] is None and "快讯" in post.read_text()
        assert "/10" not in post.read_text() and "【B】" not in post.read_text()
        assert "## AI Frontiers" in post.read_text()
        assert "**标签**: `#Mistral`, `#AI`\n" in post.read_text()
        assert ("早报" if entry["edition"] == "am" else "晚报") in post.read_text()


def test_trending_uses_channel_date_only_when_enabled():
    from datetime import datetime, timezone

    import httpx
    from src.scrapers.rss import RSSScraper

    feed = RSSSourceConfig(name="Trending", url="https://example.com/feed", use_feed_date=True)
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


def test_cross_edition_dedup_requires_a_valid_pair_for_all_sources(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [[0, 1]],
        "published_matches": [[0, "P0"], [2, "P9"], [True, "P0"], [3, "P0"], [2, {}]],
    })
    batch = editions.graded([item(0), item(1), item(2), item(3, category="arch")])
    result = asyncio.run(runner.merge_topic_duplicates(batch, previous_titles=("昨天的公告",)))
    assert [i.id for i in result] == ["2"]
    assert "昨天的公告" in runner.ai_client.complete.call_args.kwargs["user"]
    runner.ai_client.complete.return_value = json.dumps({"duplicates": [], "published_matches": [[0, "P0"]]})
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
    selected = editions.candidates(rows[:2], [str(feed)], _deduplication_url_key)
    assert len(selected) == 2
    renderer = DailySummarizer()
    view = renderer.build_view(editions.graded(selected), "zh")
    assert str(feed) not in renderer.render_summary(view, "2026-12-18", 2, "zh")
    save_digest(tmp_path, "2026-12-18", "zh", 2, view, edition="am")
    build(tmp_path / "digests", tmp_path / "api")
    published = json.loads((tmp_path / "api/latest.json").read_text())["items"]
    assert len({i["article_id"] for i in published}) == 2
    assert all(i["url"] is None for i in published)
    remaining = editions.candidates(rows, [], _deduplication_url_key,
                                    published_ids=[i["id"] for i in published])
    assert remaining == [rows[2]]


def test_selection_summary_escapes_untrusted_titles_and_excludes_body():
    from src.run_metrics import _selection_rows

    story = item("bad", "<b>headline</b> |\n[x](https://example.com/?token=secret)")
    story.content = "private body"
    story.metadata["decision"] = "评分失败"
    text = "\n".join(_selection_rows([story]))
    assert "headline" in text and "评分失败" in text
    assert all(value not in text for value in ("private body", "<b>", "secret", "[x]"))


@pytest.mark.parametrize("grade,reading", [
    ("S", "deep"), ("A", "focus"), ("B", "brief"), ("C", None),
])
def test_grade_controls_display_fields(grade, reading):
    a = EditionAnalysis(grade=grade, section="world", summary="news", reason="ok")
    assert (a.reading, a.display_score) == (reading, None)


@pytest.mark.parametrize("minimum,expected", [("S", ["3"]), ("A", ["3", "1"]), ("B", ["3", "1", "0"])])
def test_global_floor_and_editor_rank(tmp_path, minimum, expected):
    cfg = config()
    cfg.digest.minimum_grade = minimum
    runner = HorizonOrchestrator(cfg, StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({"duplicates": [], "priority": [2, True, -1, 1, 0]})
    batch = editions.graded([item(i, grade=g) for i, g in enumerate("BACS")])
    result = asyncio.run(runner.filter_items(batch))
    assert [i.id for i in result.items] == expected


def deep_reply():
    return json.dumps({"title": "News", "blocks": [
        {"id": "summary", "title": "摘要", "content": "Summary."},
        {"id": "background", "title": "背景", "content": "Prior situation."},
        {"id": "impact", "title": "影响", "content": "Practical impact."},
    ]})


@pytest.mark.parametrize("slot,limit", [("am", 20), ("pm", 15)])
def test_fills_slot_after_dedup_and_failed_summary(tmp_path, monkeypatch, slot, limit):
    from src.storage.public_api import build

    cfg = config()
    cfg.processing.profiles_dir = str(ROOT / "profiles")
    cfg.ai.throttle_sec = 0
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(editions.Edition, "current", lambda: editions.Edition("2026-12-18", slot))
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "metrics.md"))
    runner = HorizonOrchestrator(cfg, StorageManager(str(tmp_path / "data")))
    runner.fetch_all_sources = AsyncMock(return_value=[
        item(i, title=f"Report {i}", section="world", feed_name="BBC News") for i in range(32)
    ])
    runner.ai_client = AsyncMock()

    async def complete(system, user, **kwargs):
        if "content curator" in system:
            def rate(prompt):
                index = int(prompt.split("Title: Report ")[1].splitlines()[0])
                grade = {0: "S", 1: "A", 31: "C"}.get(index, "B")
                return dict(grade=grade, reason="specific", summary="news", section="world")
            return json.dumps({key: rate(value) for key, value in json.loads(user).items()})
        if "deduplication assistant" in system:
            return json.dumps({"duplicates": [[0, 2], [2, 3]], "priority": [4]})
        if "# Tool planning" in system:
            return '{"tool_requests": []}'
        if "Title: Report 0\n" in user:
            assert "`background` required" in system and "`impact` required" in system
            return deep_reply()
        if "Title: Report 5\n" in user:
            return "{}"
        return json.dumps({"title": "News", "summary": "Summary."})

    runner.ai_client.complete = complete
    asyncio.run(runner.run())
    build(tmp_path / "data/digests", tmp_path / "api")
    digest = json.loads((tmp_path / "api/latest.json").read_text())
    run = digest["run"]
    assert digest["selected"] == limit
    assert (run["passed"], run["deduplicated"], run["attempted"], run["failed"]) == (31, min(31, 2 * limit) - 2, limit + 1, 1)
    assert run["attempted_by_section"] == {"world": limit + 1}
    stories = digest["items"]
    assert [i["reading"] for i in stories[:3]] == ["deep", "focus", "brief"]
    assert stories[0]["summary"] == "Summary."
    assert [s["title"] for s in stories[0]["sections"]] == ["背景", "影响"]
    assert not stories[1]["sections"] and not stories[2]["sections"]
    assert len(stories[0]["references"]) == 2
    assert "本期概览" in next((tmp_path / "data/summaries").glob("*.md")).read_text()
    assert stories[2]["url"].endswith("/4")
    assert not any(i["url"].endswith(("/5", "/31")) for i in stories)
    assert "补位 1" in (tmp_path / "metrics.md").read_text()


def test_remaining_pool_exhausted_before_target(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({"duplicates": []})
    batch = editions.graded([item(i, grade=g) for i, g in enumerate("SABCC")])
    pool = asyncio.run(runner.filter_items(batch)).items
    assert len(pool) == 3
    runner.ai_client.complete.side_effect = [
        '{"duplicates": []}', '{"tool_requests": []}', deep_reply(),
        '{"title":"Second","summary":"News."}',
        '{}', '{}',
    ]
    attempted, _ = asyncio.run(runner._fill_edition(pool, 25, (), RunMetrics()))
    assert len(attempted) == 3
    assert sum(bool(i.processing.artifacts) for i in attempted) == 2
    assert all(i.metadata["decision"].startswith("评级") for i in batch[-2:])


def test_same_link_across_profiles_prefers_full_text(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    tech = item(1, section="ai")
    news = item(1, section="world")
    news.content = "Full text"
    assert len(runner.merge_cross_source_duplicates([tech, news])) == 2
    merged = runner.merge_cross_source_duplicates([tech, news], across_profiles=True)
    assert len(merged) == 1 and merged[0].content == news.content


@pytest.mark.parametrize("concurrency, expected_peak", [(8, 4), (2, 2)])
def test_edition_dedup_respects_both_concurrency_limits(tmp_path, concurrency, expected_peak):
    cfg = config()
    cfg.ai.analysis_concurrency = concurrency
    runner = HorizonOrchestrator(cfg, StorageManager(str(tmp_path)))
    active = peak = 0

    async def complete(system, user):
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(0)
        active -= 1
        return '{"duplicates": []}'

    runner.ai_client = AsyncMock()
    runner.ai_client.complete = complete
    pool = editions.graded([item(i, title=f"Story {i}") for i in range(100)])
    asyncio.run(runner.merge_topic_duplicates(pool))
    assert peak == expected_peak


def test_large_edition_compares_across_batches_and_splits_truncated_response(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    windows = []

    async def complete(system, user):
        context = json.loads(user.split("Input follows.\n")[1])
        active = list(map(int, context["active"]))
        windows.append((active[0], len(active)))
        assert len(active) <= 20
        if active[0] == 0 and len(active) == 20:
            return '{"duplicates": [['
        if active[0] == 10:
            assert context["earlier"]["0"] == ["Story 0", "Story 0"]
            return json.dumps({"duplicates": [[0, 10]]})
        if active[0] == 140:
            assert "10" in context["earlier"] and context["published"]["P0"] == "Old"
            return json.dumps({"duplicates": [[10, 140], [1, 2]], "published_matches": [[144, "P0"]]})
        return '{"duplicates": []}'

    runner.ai_client.complete = complete
    pool = editions.graded([item(i, title=f"Story {i}") for i in range(145)])
    results = asyncio.run(runner.merge_topic_duplicates(pool, previous_titles=("Old",)))
    assert len(windows) == 10 and (0, 10) in windows and (10, 10) in windows
    assert [i.id for i in results] == [str(i) for i in range(145) if i not in {10, 140, 144}]
    assert len(results[0].metadata["coverage"]) == 2


def test_unrecoverable_comparison_never_publishes_unchecked_candidates(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = '{"duplicates": ['
    batch = editions.graded([item(1), item(2)])
    with pytest.raises(RuntimeError, match="Edition deduplication failed"):
        asyncio.run(runner.merge_topic_duplicates(batch))
    assert runner.ai_client.complete.await_count == 3


def test_nearby_new_topic_wins_without_crossing_grades():
    pool = editions.graded([item(i, grade=g) for i, g in enumerate("SAAAAB")])
    for story, topic in zip(pool, ["AI", "AI", "ai", "Linux", "Health", "Cloud"]):
        story.processing.analysis.tags = [topic]
    assert [i.id for i in editions.spread_topics(pool)] == ["0", "1", "3", "4", "2", "5"]


def test_cross_batch_incident_keeps_both_headlines_and_independent_analysis(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    pool = editions.graded([item(i, title=f"Report {i}") for i in range(22)])
    pool[0].title = "Russia acknowledges missile over Finland"
    pool[0].processing.analysis.summary = "俄方回应12月23日芬兰领空事件。"
    pool[20].title = "芬兰调查12月23日俄导弹进入领空事件"
    pool[21].title = "基于雷达数据独立评估防空漏洞"

    async def compare(system, user):
        context = json.loads(user.split("Input follows.\n")[1])
        if "20" in context["active"]:
            assert context["earlier"]["0"] == [pool[0].title, pool[0].processing.analysis.summary]
            return '{"duplicates": [[0, 20]]}'
        return '{"duplicates": []}'

    runner.ai_client = AsyncMock()
    runner.ai_client.complete = compare
    kept = asyncio.run(runner.merge_topic_duplicates(pool))
    assert pool[21] in kept and pool[20] not in kept
    assert pool[0].metadata["coverage"][0]["title"] == pool[20].title


def test_long_blog_keeps_more_evidence_in_same_rating_request(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    stories = [item(1), item(2)]
    stories[1].profile = "tech-blog"
    for story in stories:
        story.content = "start" + "文" * 9500 + "end"
    runner.ai_client.complete.return_value = json.dumps({
        key: dict(grade="A", reason="evidence", summary="news", section="software")
        for key in ("i0", "i1")
    })
    asyncio.run(runner.analyze_items(stories))
    runner.ai_client.complete.assert_awaited_once()
    prompts = json.loads(runner.ai_client.complete.call_args.kwargs["user"])
    assert "start" in prompts["i0"] and "end" in prompts["i0"]
    assert 1800 < prompts["i0"].count("文") < 2000
    assert 5800 < prompts["i1"].count("文") < 6000
    assert "end" in prompts["i1"]


def test_shortlist_refill_checks_selected_events_and_respects_highlights(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    pool = editions.graded([item(i, title=f"Article {i}") for i in range(8)])
    pool[-1].processing.analysis.highlight = True
    contexts = []

    async def complete(system, user, **kwargs):
        if "deduplication assistant" in system:
            ctx = json.loads(user.split("Input follows.\n")[1])
            contexts.append(ctx)
            if len(contexts) == 1:
                return '{"duplicates":[[0,1,2,3]]}'
            return '{"duplicates":[],"published_matches":[[0,"P1"]]}'
        return '{"title":"News","summary":"Complete."}'

    runner.ai_client.complete = complete
    metrics = RunMetrics()
    ranked = asyncio.run(runner.filter_items(pool, topic_dedup=False, apply_balance=False))
    attempted, count = asyncio.run(runner._fill_edition(ranked.items, 2, ("Yesterday",), metrics))
    assert count == 2 and [x.id for x in attempted] == ["7", "4"]
    assert [len(c["active"]) for c in contexts] == [4, 2]
    assert "Article 7" in contexts[1]["published"]["P1"]
    assert len(metrics.stages) == 2


def test_all_s_reach_first_window_and_failed_summaries_do_not_block_reserve(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    pool = editions.graded([item(i, title=f"Story {i}", grade=g) for i, g in enumerate("SSSSSAA")])
    contexts = []

    async def complete(system, user, **kwargs):
        if "deduplication assistant" in system:
            contexts.append(json.loads(user.split("Input follows.\n")[1]))
            return '{"duplicates":[[0,1,2,3,4]]}' if len(contexts) == 1 else '{"duplicates":[]}'
        if "Title: Story 0\n" in user:
            return "{}"
        return '{"title":"News","summary":"Done."}'

    runner.ai_client.complete = complete
    attempted, unique = asyncio.run(runner._fill_edition(pool, 2, (), RunMetrics()))
    assert [len(c["active"]) for c in contexts] == [5, 2]
    assert not contexts[1]["published"]
    assert unique == 3
    assert [i.id for i in attempted if i.processing.artifacts] == ["5", "6"]


@pytest.mark.parametrize("limit,features,failed,news", [
    (20, 12, None, 12), (15, 10, None, 9), (20, 3, None, 17),
    (15, 6, "Feature 0", 10), (15, 10, "News 0", 9), (15, 0, None, 15),
])
def test_news_soft_limit_uses_successful_picks_across_sources(tmp_path, limit, features, failed, news):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    # Even low-ranked originals from the same news outlet must reach the shortlist.
    pool = [item(i, f"News {i}", feed_name="Outlet") for i in range(50)]
    for i in range(features):
        story = item(50 + i, f"Feature {i}", grade="B", feed_name="Outlet")
        story.processing.analysis.is_news = False
        pool.append(story)

    async def complete(system, user, **kwargs):
        if "deduplication assistant" in system:
            return '{"duplicates":[]}'
        if failed and f"Title: {failed}\n" in user:
            return "{}"
        return '{"title":"Done","summary":"Complete."}'

    runner.ai_client.complete = complete
    attempted, _ = asyncio.run(runner._fill_edition(editions.graded(pool), limit, (), RunMetrics()))
    selected = [i for i in attempted if i.processing.artifacts]
    assert len(selected) == limit
    assert sum(i.processing.analysis.is_news for i in selected) == news
