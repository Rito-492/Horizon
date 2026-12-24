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


def test_spare_capacity_accepts_briefs_without_promoting_them():
    items = editions.prioritize([item(f"{s}-{i}", section=s, reading="brief")
                                 for s in ("ai", "software", "consumer", "life", "domestic")
                                 for i in range(10)])
    selected = editions.assign_reading(items, "pm", config().digest.edition_limits)
    assert len(selected) == 20
    assert all(i.metadata["reading"] == "brief" for i in selected)
    assert {"life", "domestic"} <= {i.metadata["section"] for i in selected}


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
                               "reason": "original", "score": dict(value=24, relevance=20,
                               impact=15, credibility=13, timeliness=8)})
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
        assert article["score"] == 8 and "8.0/10" in post.read_text()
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
    for name, band in config().digest.edition_limits.score_bands.items():
        article, = editions.prioritize([item(1, section=name, edition_policy=True)])
        article.processing.analysis.score = band.reserve / 10
        assert runner.passes_profile_filter(article)
        article.processing.analysis.score -= 0.1
        assert not runner.passes_profile_filter(article)
        assert runner.passes_profile_filter(article, threshold=4)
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
    limits.score_bands.clear()
    policy = limits.selection[slot]
    policy.extra_briefs = {"software": 1, "life": 1, "domestic": 1}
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
    limits.score_bands.clear()
    limits.selection["pm"].extra_briefs = {"life": 1}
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


def periodical(monthly=False):
    if monthly:
        story = item("month", "HelloGitHub 第 128 期", feed_name="HelloGitHub 月刊")
        story.url = HttpUrl("https://hellogithub.com/periodical/volume/128")
    else:
        story = item("week", "科技爱好者周刊（第 424 期）：Awesome 仓库不再 awesome",
                     feed_name="科技爱好者周刊", category="weekly")
        story.url = HttpUrl("http://www.ruanyifeng.com/blog/2026/12/weekly-issue-424.html")
        story.profile = "tech-blog"
    story.content = "<p>本期分享了开源项目、技术文章和开发工具。</p>"
    return story


def test_periodical_authenticity_and_history():
    from src.processing.subscriptions import mark_subscriptions, required

    feeds = config().sources.rss
    weekly = periodical()
    monthly = periodical(True)
    empty = periodical()
    empty.content = "<p> &nbsp; </p>"
    unrelated = periodical()
    unrelated.title = "一篇普通博文"
    wrong = periodical(True)
    wrong.title = "HelloGitHub 第 127 期"
    fake = periodical()
    fake.url = HttpUrl("https://example.com/blog/2026/12/weekly-issue-424.html")
    batch = [weekly, monthly, empty, unrelated, wrong, fake]
    mark_subscriptions(batch, feeds)
    assert [required(i) for i in batch] == [True, True, False, False, False, False]
    past = [str(weekly.url).replace("http:", "https:"), str(monthly.url) + "?utm_source=news"]
    assert not editions.candidates([weekly, monthly, empty, unrelated], feeds, past, _deduplication_url_key)
    assert "缺少正文" in empty.metadata["decision"]
    assert "已刊登" in weekly.metadata["decision"]
    assert "非周刊" in unrelated.metadata["decision"]


def test_preferred_still_needs_score_and_counts_toward_quota(tmp_path):
    from src.processing.subscriptions import mark_subscriptions

    cfg = config()
    runner = HorizonOrchestrator(cfg, StorageManager(str(tmp_path)))
    preferred = item("preferred", feed_name="Last Week in AI", edition_policy=True)
    preferred.processing.analysis.score = 5.4
    batch = [item(i) for i in range(8)] + [preferred]
    mark_subscriptions(batch, cfg.sources.rss)
    editions.prioritize(batch)
    assert not runner.passes_profile_filter(preferred)
    preferred.processing.analysis.score = 6.5
    assert runner.passes_profile_filter(preferred)
    selected = editions.assign_reading(batch, "pm", cfg.digest.edition_limits)
    assert selected[0] is preferred
    assert len(selected) == 9
    assert all(i.metadata.get("selection_pass") == "跨栏补位" for i in selected[4:])


def test_required_periodicals_survive_drop_dedup_and_summary_failure(tmp_path, monkeypatch):
    from src.storage.public_api import build

    cfg = config()
    cfg.ai.throttle_sec = 0
    cfg.processing.profiles_dir = str(ROOT / "profiles")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "stats"))
    monkeypatch.setattr(editions.Edition, "current", lambda: editions.Edition("2026-12-18", "pm"))
    runner = HorizonOrchestrator(cfg, StorageManager(str(tmp_path / "data")))
    weekly, monthly = periodical(), periodical(True)
    repost = item("copy", "Repost")
    repost.url = monthly.url
    repost.content = "Longer content" * 20
    batch = [repost, weekly, monthly, item("low", "Low priority"), item("noise", "游戏更新")]
    runner.fetch_all_sources = AsyncMock(return_value=batch)

    async def complete(system, user, **kwargs):
        if "content curator" in system:
            low = "Low priority" in user
            rating = dict(value=15, relevance=12, impact=8, credibility=10, timeliness=5)
            return json.dumps(dict(score=rating if low else dict.fromkeys(rating, 0),
                                   section="blog" if low else "drop",
                                   reading="brief", reason="sensitive model output", summary="test"))
        if "deduplication assistant" in system:
            return json.dumps({"duplicates": [[0, 1]]})
        return "invalid"

    runner.ai_client = AsyncMock()
    runner.ai_client.complete = complete
    asyncio.run(runner.run())
    build(tmp_path / "data/digests", tmp_path / "api")
    digest = json.loads((tmp_path / "api/latest.json").read_text())
    assert digest["selected"] == 2
    assert {(i["title"], i["section"], i["reading"], i["score"]) for i in digest["items"]} == {
        (weekly.title, "blog", "deep", 0), (monthly.title, "software", "focus", 0),
    }
    assert all(i["url"] and "请点击标题" in i["summary"] for i in digest["items"])
    stats = (tmp_path / "stats").read_text()
    assert weekly.title in stats and "保留原刊链接" in stats
    assert "Low priority | blog | 50 | 评分：未达 60 分" in stats
    assert "初筛：标题命中噪声规则" in stats and "合并同链接来源" in stats
    assert "候选 3，评分失败 0，过线 2，去重后 2，尝试生成 2，摘要失败 0" in stats
    assert "sensitive model output" not in stats
    assert "decision" not in str(digest) and "Low priority" not in str(digest)


def test_issue_slots_precede_higher_scores_and_do_not_expand_budget():
    from src.processing.subscriptions import mark_subscriptions

    cfg = config()
    weekly, monthly = periodical(), periodical(True)
    batch = [item(f"{section}-{i}", section=section) for section in ("blog", "software", "ai")
             for i in range(10)]
    for i, story in enumerate(batch):
        story.url = HttpUrl(f"https://author{i}.example.com/{i}")
    for story in (weekly, monthly):
        story.processing.analysis.score = 2
        story.processing.analysis.reading = "brief"
        batch.append(story)
    mark_subscriptions(batch, cfg.sources.rss)
    selected = editions.assign_reading(editions.prioritize(batch), "pm", cfg.digest.edition_limits)
    assert weekly in selected and weekly.metadata["reading"] == "deep"
    assert monthly in selected and monthly.metadata["reading"] == "focus"
    assert len(selected) == 20
    assert sum("selection_pass" in i.metadata for i in selected) == 11
    assert Counter(i.metadata["reading"] for i in selected) == {"deep": 2, "focus": 5, "brief": 13}


def test_selection_summary_escapes_untrusted_titles_and_excludes_body():
    from src.run_metrics import _selection_rows

    story = item("bad", "<b>headline</b> |\n[x](https://example.com/?token=secret)")
    story.content = "private body"
    story.metadata["decision"] = "评分失败"
    text = "\n".join(_selection_rows([story]))
    assert "headline" in text and "评分失败" in text
    assert all(value not in text for value in ("private body", "<b>", "secret", "[x]"))


def test_top_k_then_overflow_then_reserves_without_filling_below_floor():
    limits = config().digest.edition_limits
    limits.selection["pm"].sections = {"ai": 1, "software": 1, "blog": 1}
    batch = []
    for section, points in [("ai", 55), ("ai", 78), ("software", 60), ("ai", 90),
                            ("blog", 62), ("ai", 54), ("software", 59)]:
        story = item(points, section=section)
        story.processing.analysis.score = points / 10
        batch.append(story)
    selected = editions.assign_reading(editions.prioritize(batch), "pm", limits)
    assert [i.id for i in selected] == ["90", "60", "78", "62", "59", "55"]
    assert selected[2].metadata["selection_pass"] == "跨栏补位"
    assert all(i.metadata["selection_pass"] == "候补快讯" and i.metadata["reading"] == "brief"
               for i in selected[3:])
    limits.pm.deep = limits.pm.focus = 0
    limits.pm.brief = 3
    assert editions.assign_reading(batch, "pm", limits) == selected[:3]


def test_source_limits_shared_with_reserves_and_overflow():
    limits = config().digest.edition_limits
    limits.selection["pm"].sections["ai"] = 1
    batch = [item(i, feed_name="IT之家") for i in range(5)]
    batch[-1].processing.analysis.score = 5.6
    result = editions.assign_reading(editions.prioritize(batch), "pm", limits)
    assert len(result) == 4
    assert batch[-1].metadata["decision"] == "配额：单一来源已满"


def test_reserves_follow_same_topic_and_publication_dedup(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [[0, 1]], "published_matches": [[2, "P0"]],
    })
    batch = [item(i, edition_policy=True) for i in range(4)]
    for story, score in zip(batch, (8, 6, 5.9, 5.4)):
        story.processing.analysis.score = score
    result = asyncio.run(runner.select_digest_items(
        editions.prioritize(batch), previous_titles=("已刊登",),
    ))
    assert result.threshold_count == 3 and result.items == batch[:1]


def test_score_statistics_distinguish_selected_from_attempted():
    from src.run_metrics import _score_summary

    batch = [item(i, edition_policy=True) for i in range(4)]
    for story, decision, route in zip(batch, ("入选：deep", "入选：brief", "入选：brief", "摘要：生成或校验失败"),
                                     ("首轮", "跨栏补位", "候补快讯", "候补快讯")):
        story.metadata.update(decision=decision, selection_pass=route)
    stats = "\n".join(_score_summary(batch, None, editions.prioritize(batch[:3])))
    assert "有效评分 4，发布 3" in stats
    assert "首轮 1 · 跨栏补位 1 · 候补快讯 1" in stats
    assert "| 0 | 4 | 0 | 0 | 0 | 0 |" in stats


def test_dec24_hu_henghua_only_original_survives_even_if_model_misses_group(tmp_path):
    # digest-history 2026-12-24-am.zh.json items 17, 21 and 22
    rows = [
        ("胡衡华被开除党籍并移送起诉", 85, "tnews365",
         "https://www.ccdi.gov.cn/toutiaon/202612/t20261223_529281.html",
         "中纪委通报重庆市长胡衡华涉违纪违法被审查，中央政治局决定开除其党籍并移送检察机关审查起诉。"),
        ("重庆市政府党组会议拥护对胡衡华处分决定", 59, "澎湃新闻 · 中国政库",
         "https://www.thepaper.cn/newsDetail_forward_34772032",
         "重庆市政府党组近日召开会议，通报并表示拥护中央纪委国家监委对胡衡华开除党籍、开除公职的处分决定。"),
        ("重庆市委常委会表态拥护胡衡华“双开”决定", 58, "澎湃新闻 · 中国政库",
         "https://www.thepaper.cn/newsDetail_forward_34771479",
         "重庆市委常委会近日召开会议，与会者表示坚决拥护，并要求以案为鉴推进全面从严治党。"),
    ]
    batch = []
    for idx, (title, points, source, url, summary) in enumerate(rows):
        story = item(idx, title, section="domestic", edition_policy=True, feed_name=source)
        story.url = HttpUrl(url)
        story.processing.analysis.score = points / 10
        story.processing.analysis.summary = summary
        batch.append(story)
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = '{"duplicates":[],"storylines":[]}'
    eligible = asyncio.run(runner.select_digest_items(
        editions.prioritize(batch), previous_titles=("昨日其他新闻",),
    ))
    assert editions.assign_reading(eligible.items, "am", config().digest.edition_limits) == batch[:1]
    assert all("仅表态" in story.metadata["decision"] for story in batch[1:])


@pytest.mark.parametrize("title", [
    "某市常委会传达学习会议精神，审议通过公交补贴办法",
    "某市政府党组表态支持改革，新规自1月1日起生效",
    "某市政府坚决拥护处分决定，同时公布整改方案",
])
def test_meeting_with_concrete_decision_survives(title):
    story = item(1, title, section="domestic", edition_policy=True)
    assert editions.prioritize([story]) == [story]


def test_distinct_case_stages_survive_bad_duplicate_and_history_matches(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [[0, 1]], "published_matches": [[0, "P0"], [1, "P0"]],
        "storylines": [[0, 1]],
    })
    batch = [item(i, title, section="domestic", edition_policy=True) for i, title in enumerate(
        ["检察机关对某案提起公诉", "法院对某案一审宣判"])]
    result = asyncio.run(runner.select_digest_items(
        editions.prioritize(batch), previous_titles=("当事人被开除党籍并移送审查起诉",),
    ))
    assert result.items == batch
    assert "storylines" in runner.ai_client.complete.call_args.kwargs["system"]


def test_diversity_across_sections_and_backfill(tmp_path):
    limits = config().digest.edition_limits
    limits.selection["pm"].sections = {"software": 1, "consumer": 1}
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [], "storylines": [[0, 1, 3], [False, 2], [2, 999]],
    })
    batch = []
    for i, (title, section, points) in enumerate([
        ("产品发布", "software", 90), ("同一产品首批发货", "consumer", 85),
        ("独立硬件评测", "consumer", 80), ("同一产品供货范围扩大", "consumer", 54),
    ]):
        story = item(i, title, section=section, edition_policy=True)
        story.processing.analysis.score = points / 10
        batch.append(story)
    pool = asyncio.run(runner.select_digest_items(editions.prioritize(batch))).items
    assert editions.assign_reading(pool, "pm", limits) == [batch[0], batch[2], batch[1]]
    assert "同一主线" in batch[3].metadata["decision"]


def test_soft_similarity_penalty_never_bans_shared_names():
    limits = config().digest.edition_limits
    limits.selection["pm"].sections = {"software": 2}
    batch = []
    for i, title in enumerate(["Acme Studio 新增字幕编辑功能", "Acme Studio 新增字幕导出功能", "数据库查询优化"]):
        story = item(i, title, section="software")
        story.processing.analysis.score = 9 - i / 10
        batch.append(story)
    assert editions.assign_reading(editions.prioritize(batch), "pm", limits) == [
        batch[0], batch[2], batch[1],
    ]


@pytest.mark.parametrize("slot,cap", [("am", 5), ("pm", 4)])
def test_domestic_and_publisher_limits_include_reserves(slot, cap):
    batch = [item(i, section="domestic", feed_name="甲" if i < 5 else "乙") for i in range(8)]
    for story in batch[5:]:
        story.processing.analysis.score = 5.3
    selected = editions.assign_reading(editions.prioritize(batch), slot, config().digest.edition_limits)
    assert len(selected) == cap
    assert sum(i.metadata["feed_name"] == "甲" for i in selected) == 3


def test_thin_aggregate_and_only_headline_claims_are_filtered():
    story = item(1, "快递业务量创新高 - 新华网", section="domestic")
    story.url = HttpUrl("https://news.google.com/rss/articles/1")
    story.content = "<a>快递业务量创新高</a> 新华网"
    second = item(2, "统计数据", section="domestic")
    second.processing.analysis.summary = "报道仅提供标题，未披露统计口径。"
    assert not editions.prioritize([story, second])


def test_overlapping_groups_merge_rewrites_without_losing_new_legal_stage(tmp_path):
    runner = HorizonOrchestrator(config(), StorageManager(str(tmp_path)))
    runner.ai_client = AsyncMock()
    runner.ai_client.complete.return_value = json.dumps({
        "duplicates": [[0, 1], [1, 2]], "storylines": [[0, 2]],
    })
    batch = [item(i, title, section="domestic", edition_policy=True) for i, title in enumerate(
        ["检察机关对某案提起公诉", "某案被正式起诉", "某案一审宣判"])]
    batch[1].url = HttpUrl("https://www.spp.gov.cn/example")
    selected = asyncio.run(runner.merge_topic_duplicates(batch))
    assert selected == batch[1:]
    assert selected[0].metadata["storyline"] == selected[1].metadata["storyline"]
