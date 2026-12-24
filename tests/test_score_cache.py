"""Cross-run score reuse with no network or paid provider."""

import asyncio
import json
from pathlib import Path
from unittest.mock import AsyncMock

import pytest

from src.ai.analyzer import ContentAnalyzer
from src.ai.score_cache import ScoreCache, TTL
from src.ai.tokens import record_usage
from src.models import Config, ContentItem
from src.orchestrator import HorizonOrchestrator
from src.processing import ProfileRegistry
from src.processing.editions import Edition
from src.storage.manager import StorageManager

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ProfileRegistry.load(ROOT / "profiles", "tech-news")
LOW = dict(value=14, relevance=10, impact=4, credibility=10, timeliness=2)
HIGH = dict(value=24, relevance=21, impact=15, credibility=13, timeliness=8)
VALID = dict(score=LOW, reason="not relevant", summary="private scoring summary",
             tags=["one", "two", "three"], section="ai", reading="brief")


def article(title="Example", content="Original text", slug="story"):
    return ContentItem(id=slug, title=title, source_type="rss", profile="tech-news",
                       url=f"https://example.com/{slug}", published_at="2026-12-18T01:00:00Z",
                       content=content, metadata={"edition_policy": True, "feed_name": "Example"})


@pytest.fixture
def config(tmp_path, monkeypatch):
    config = Config.model_validate_json((ROOT / "data/config.github.json").read_text())
    config.processing.profiles_dir = str(ROOT / "profiles")
    config.ai.throttle_sec = 0
    monkeypatch.setenv(config.ai.api_key_env, "test-key")
    monkeypatch.setenv("HORIZON_SCORE_CACHE", str(tmp_path / "scores.enc"))
    return config


def score(config, item, response=VALID):
    cache = ScoreCache.from_env(config.ai)
    client = AsyncMock()
    client.complete.return_value = json.dumps(response)
    asyncio.run(ContentAnalyzer(client, PROFILES, score_cache=cache).analyze_batch([item]))
    cache.save()
    return cache, client.complete.await_count


def test_encrypted_round_trip_and_mutation_isolation(config):
    first = article()
    cache, calls = score(config, first)
    assert calls == cache.writes == 1
    assert b"private scoring summary" not in cache.path.read_bytes()
    assert b"test-key" not in cache.path.read_bytes()
    warm = article()
    restored, calls = score(config, warm)
    assert restored.hits == 1 and calls == 0
    assert first.processing.analysis == warm.processing.analysis
    warm.processing.analysis.tags.clear()
    assert next(iter(restored.entries.values())).result.tags == VALID["tags"]


@pytest.mark.parametrize("change", ["content", "feed", "engagement", "policy", "profile", "model", "endpoint",
                                    "key", "expired", "corrupt"])
def test_changed_inputs_and_unusable_cache_rescore(config, monkeypatch, change):
    cache, _ = score(config, article())
    item = article()
    if change == "content":
        item.content += " update"
    elif change == "feed":
        item.metadata["feed_name"] = "Other"
    elif change == "engagement":
        item.metadata["score"] = 10
    elif change == "policy":
        monkeypatch.setattr("src.ai.analyzer.POLICY", "Different policy")
    elif change == "profile":
        item.profile = "tech-blog"
    elif change == "model":
        config.ai.model = "other"
    elif change == "endpoint":
        config.ai.base_url = "https://example.com/v1"
    elif change == "key":
        monkeypatch.setenv(config.ai.api_key_env, "rotated")
    elif change == "expired":
        entry = next(iter(cache.entries.values()))
        entry.created -= TTL
        cache.save()
    else:
        cache.path.write_bytes(b"invalid")
    assert score(config, item)[1] == 1


def test_invalid_scores_never_reused_and_zero_is_valid(config):
    cache, calls = score(config, article(), {"score": 2})
    assert calls == 2 and not cache.path.exists()
    cache, calls = score(config, article(), dict(VALID, section="drop", score=dict.fromkeys(LOW, 0)))
    assert calls == 1
    item = article()
    assert score(config, item)[1] == 0
    assert item.processing.analysis.score == 0


def test_cache_disabled_or_unwritable(config, monkeypatch, tmp_path):
    monkeypatch.setenv("HORIZON_SCORE_CACHE", str(tmp_path))
    assert score(config, article())[1] == 1
    config.ai.provider_chain = "openai,deepseek"
    assert ScoreCache.from_env(config.ai) is None
    config.ai.provider_chain = None
    monkeypatch.delenv("HORIZON_SCORE_CACHE")
    assert ScoreCache.from_env(config.ai) is None


def test_edition_reuses_rejected_scores_and_rechecks_new_items(config, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    calls = []

    async def complete(system, user, **kwargs):
        assert "content curator" in system
        calls.append(user)
        record_usage("test", 30, 7)
        return json.dumps(VALID)

    for slot in ("am", "pm"):
        monkeypatch.setattr(Edition, "current", lambda: Edition("2026-12-18", slot))
        runner = HorizonOrchestrator(config, StorageManager(str(tmp_path / "data")))
        batch = [article()]
        if slot == "pm":
            batch.append(article("New", slug="new"))
        runner.fetch_all_sources = AsyncMock(return_value=batch)
        runner.ai_client = AsyncMock()
        runner.ai_client.complete = complete
        asyncio.run(runner.run())
    assert len(calls) == 2
    assert "Title: New" in calls[-1]
    text = summary.read_text()
    assert "**1/2**" in text and text.count("| 30 | 7 |") == 2
    assert "private scoring summary" not in text
    paths = list((tmp_path / "data/digests").rglob("*.zh.json"))
    assert len(paths) == 2
    for path in paths:
        digest = json.loads(path.read_text())
        assert digest["selected"] == 0
        assert not any("cache" in key for key in digest["run"])


def test_cached_overflow_can_be_published_in_next_edition(config, tmp_path, monkeypatch):
    """A full seven-story edition leaves one cached story for the evening."""
    config.digest.edition_limits.selection["am"].sources["Example"] = 7
    config.digest.edition_limits.am.deep = 0
    config.digest.edition_limits.am.focus = 0
    config.digest.edition_limits.am.brief = 7
    monkeypatch.chdir(tmp_path)
    stats = {"score": 0, "enrich": 0}

    async def complete(system, user, **kwargs):
        if "content curator" in system:
            stats["score"] += 1
            return json.dumps(dict(VALID, score=HIGH))
        if "deduplication assistant" in system:
            return json.dumps({"duplicates": [], "published_matches": []})
        stats["enrich"] += 1
        return json.dumps({"title": "Update", "blocks": [
            {"id": "summary", "title": "Summary", "content": "One fact."}
        ]})

    root = tmp_path / "data"
    for slot, expected in (("am", 7), ("pm", 1)):
        monkeypatch.setattr(Edition, "current", lambda: Edition("2026-12-18", slot))
        runner = HorizonOrchestrator(config, StorageManager(str(root)))
        batch = [article(f"Example {i}", slug=str(i)) for i in range(8)]
        runner.fetch_all_sources = AsyncMock(return_value=batch)
        runner.ai_client = AsyncMock()
        runner.ai_client.complete = complete
        asyncio.run(runner.run())
        path = root / f"digests/2026/12/2026-12-18-{slot}.zh.json"
        digest = json.loads(path.read_text())
        assert digest["selected"] == expected
        assert all(i["score"] == 8.1 for i in digest["items"])
        assert stats["score"] == 8
    assert digest["items"][0]["url"] == "https://example.com/7"
    assert stats["enrich"] == 8


@pytest.mark.parametrize("bad", [8, 80, dict(HIGH, impact=21), dict(HIGH, value=True),
                                  dict(HIGH, credibility=9.5), dict(HIGH, relevance=-1)])
def test_edition_rejects_wrong_units_or_invalid_components(bad):
    result, failure = ContentAnalyzer._validate_analysis_response(
        json.dumps(dict(VALID, score=bad)), edition=True)
    assert result is None and failure


@pytest.mark.parametrize("weak", [dict(HIGH, credibility=9), dict(HIGH, value=13)])
def test_high_totals_cannot_bypass_evidence_or_information_floor(weak):
    result, failure = ContentAnalyzer._validate_analysis_response(
        json.dumps(dict(VALID, score=weak)), edition=True)
    assert not failure and result.section == "drop" and result.score == 0


def test_cached_points_keep_integer_scale(config):
    score(config, article(), dict(VALID, score=HIGH))
    restored = article()
    assert score(config, restored)[1] == 0
    analysis = restored.processing.analysis
    assert analysis.score == 81 and analysis.display_score == 8.1
    assert ContentItem.model_validate_json(restored.model_dump_json()).processing.analysis == analysis
