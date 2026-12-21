from datetime import datetime, timezone
import json
from pathlib import Path
from unittest.mock import patch

import pytest

from src.ai.summarizer import DailySummarizer
from src.models import ContentItem
from src.storage.digests import digest_date, save_digest


def sample():
    return ContentItem.model_validate({
        "id": "rss:example:1", "source_type": "rss", "title": "Unlocalized title",
        "url": "https://example.com/article?x=1&y=2", "content": "PRIVATE",
        "published_at": "2026-12-14T12:30:00Z",
        "metadata": {"category": "engineering", "feed_name": "Example Blog",
                     "discussion_url": "https://example.com/discussion", "debug": "PRIVATE"},
        "processing": {
            "classification": {"method": "source_override", "profile": "tech-blog"},
            "analysis": {"score": 8.5, "reason": "PRIVATE", "summary": "PRIVATE", "tags": ["RSS"]},
            "artifacts": {
                lang: {
                    "language": lang, "title": title,
                    "blocks": [
                        {"id": "overview", "title": "", "content": summary, "primary": True},
                        {"id": "context", "title": heading, "content": detail},
                    ],
                    "sources": [{"id": "s1", "title": "Example", "url": "https://example.com/ref"}],
                }
                for lang, title, summary, heading, detail in [
                    ("zh", "示例文章", "这是一条模拟日报。", "背景", "仅用于本地预览。"),
                    ("en", "Example article", "A sample digest.", "Context", "For local preview only."),
                ]
            },
        },
    })


def write_examples(root):
    item = sample()
    renderer = DailySummarizer(profile_names={"tech-blog": {"zh": "技术博客", "en": "Tech Blogs"}})
    for lang in ("zh", "en"):
        view = renderer.build_view([item], lang)
        save_digest(root, "2026-12-15", lang, 3, view)


def test_examples_match_contract_and_repeated_runs(tmp_path):
    write_examples(tmp_path)
    write_examples(tmp_path)
    folder = tmp_path / "digests"
    expected = Path(__file__).resolve().parents[1] / "examples/digests"
    for file in folder.rglob("*.json"):
        content = file.read_text()
        assert "PRIVATE" not in content
        assert content == (expected / file.relative_to(folder)).read_text()
    entries = json.loads((folder / "index.json").read_text())["entries"]
    assert [entry["language"] for entry in entries] == ["zh", "en"]
    zh, en = [json.loads((folder / entry["path"]).read_text())["items"][0] for entry in entries]
    assert zh["id"] == en["id"]
    assert zh["title"] == "示例文章" and en["title"] == "Example article"
    assert zh["url"].endswith("?x=1&y=2")


def test_empty_edition_rebuilds_index_after_restore(tmp_path):
    write_examples(tmp_path)
    index = tmp_path / "digests/index.json"
    index.write_text("stale")
    empty = DailySummarizer().build_view([], "zh")
    path = save_digest(tmp_path, "2027-01-01", "zh", 10, empty)
    assert json.loads(path.read_text()) == {
        "schema_version": 1, "date": "2027-01-01", "language": "zh",
        "total": 10, "selected": 0, "items": [],
    }
    entries = json.loads(index.read_text())["entries"]
    assert len(entries) == 3 and entries[0]["path"] == "2027/01/2027-01-01.zh.json"
    with pytest.raises(ValueError):
        save_digest(tmp_path, "2026-01-01", "../../bad", 0, empty)


def test_public_urls_and_profile_identity(tmp_path):
    item = sample()
    item.metadata["discussion_url"] = "javascript:alert(1)"
    item.processing.artifacts["en"].sources[0].url = "https://user:PRIVATE@example.com/x"
    other = item.model_copy(deep=True)
    other.processing.classification.profile = "tech-news"
    view = DailySummarizer(profile_order=["tech-news", "tech-blog"]).build_view([item, other], "en")
    path = save_digest(tmp_path, "2026-12-15", "en", 2, view)
    first, second = json.loads(path.read_text())["items"]
    assert first["id"] != second["id"]
    assert first["profile"] == "tech-news"
    assert first["discussion_url"] is None and first["references"][0]["url"] is None
    assert "PRIVATE" not in path.read_text()


def test_publication_timezone(monkeypatch):
    instant = datetime(2026, 12, 14, 23, 0, tzinfo=timezone.utc)
    with patch("src.storage.digests.datetime") as clock:
        clock.now.side_effect = instant.astimezone
        monkeypatch.delenv("HORIZON_TIMEZONE", raising=False)
        assert digest_date() == "2026-12-14"
        monkeypatch.setenv("HORIZON_TIMEZONE", "Asia/Shanghai")
        assert digest_date() == "2026-12-15"


@pytest.mark.parametrize("bad", ["http://4.10.2.0/", "https://user:private@example.org"])
def test_invalid_links_keep_story_and_reference(tmp_path, bad, caplog):
    item = sample()
    item.title = "Emby 4.10.2.0 未授权字幕接口参数注入或致远程代码执行"
    item.url = type(item.url)(bad)
    item.metadata["discussion_url"] = bad
    item.processing.artifacts["zh"].sources[0].url = bad
    view = DailySummarizer().build_view([item, sample()], "zh")
    path = save_digest(tmp_path, "2026-12-21", "zh", 2, view, edition="am")
    first, second = json.loads(path.read_text())["items"]
    assert first["url"] is first["discussion_url"] is None
    assert first["references"] == [{"title": "Example", "url": None}]
    assert first["summary"] and second["url"].startswith("https://example.com/")
    assert "private" not in caplog.text


@pytest.mark.parametrize("raw", [
    "4.10.2.0", "123", "ordinary text", "http://123/", "http:example.org",
    "https://[broken", "https://example.org:99999", "javascript:alert(1)",
    "https://host\n.example.org", "https://name:pass@example.org", 42,
])
def test_reject_non_links(raw):
    from src.links import public_url

    assert public_url(raw) is None


@pytest.mark.parametrize("url", [
    "https://example.com/4.10.2.0?q=123#release", "http://192.0.2.1:8080/news",
    "https://[2001:db8::1]/", "https://1.1.1.1/", "https://123.example.org/",
])
def test_preserve_explicit_links(url):
    from src.links import public_url

    assert public_url(url, context=f"Emby 4.10.2.0 {url}") == url
