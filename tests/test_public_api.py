import json
from hashlib import sha256
from pathlib import Path

import pytest

from src.storage.public_api import Edition, build


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data))


@pytest.fixture
def archive(tmp_path):
    root = tmp_path / "archive"
    example = Path(__file__).resolve().parents[1] / "examples/digests/2026/12/2026-12-15.zh.json"
    entries = []
    for slot in ("am", "pm"):
        digest = read(example)
        digest["edition"] = slot
        story = digest["items"][0]
        story.update(reading="brief", section="blog", internal="PRIVATE", id=slot)
        story["url"] = f"https://example.com/article/?utm_source={slot}"
        if slot == "pm":
            story.update(profile="tech-news", title="Updated")
        path = f"2026/12/2026-12-15-{slot}.zh.json"
        entries.append(dict(date=digest["date"], edition=slot, language="zh", path=path))
        write(root / path, digest)
    write(root / "index.json", {"schema_version": 1, "entries": entries})
    return root


def test_public_api_joins_revisions_and_preserves_archive(archive, tmp_path):
    out = tmp_path / "v1"
    first = build(archive, out)
    assert first == build(archive, tmp_path / "copy")
    assert first["latest"] == "2026-12-15-pm"
    for path, checksum in first["checksums"].items():
        assert sha256((out / path).read_bytes()).hexdigest() == checksum
    assert "PRIVATE" not in "".join(p.read_text() for p in out.rglob("*.json"))
    latest = Edition.model_validate_json((out / "latest.json").read_bytes(), strict=True)
    story = latest.items[0]
    assert story.id == "pm" and story.source_id == "example.com"
    detail = read(out / f"articles/{story.article_id}.json")
    assert detail["article"]["title"] == "Updated"
    assert [i["id"] for i in detail["appearances"]] == ["pm", "am"]
    assert len({i["revision"] for i in detail["appearances"]}) == 2
    assert read(out / "stats.json")["unique_articles"] == 1
    assert read(out / "categories.json") == {"blog": 2}
    assert read(out / "sources.json") == {"example.com": 2}
    assert len(read(out / "search/2026-12.json")) == 2
    assert read(archive / "index.json")["entries"][0]["edition"] == "am"
    with pytest.raises(ValueError, match="destination must be empty"):
        build(archive, out)


@pytest.mark.parametrize("bad", ["url", "credentials", "day", "path", "count", "duplicate", "run"])
def test_invalid_archive_blocks_build(archive, tmp_path, bad):
    index = read(archive / "index.json")
    path = archive / index["entries"][0]["path"]
    digest = read(path)
    if bad == "url":
        digest["items"][0]["url"] = "javascript:alert(1)"
    if bad == "credentials":
        digest["items"][0]["discussion_url"] = "https://name:pass@example.org"
    if bad == "day":
        digest["date"] = "2026-12-14"
    if bad == "path":
        index["entries"][0]["path"] = "../other.json"
    if bad == "count":
        digest["selected"] = 0
    if bad == "duplicate":
        index["entries"].append(index["entries"][0])
    if bad == "run":
        digest["run"] = {"attempted": 3}
    write(archive / "index.json", index)
    write(path, digest)
    with pytest.raises(ValueError):
        build(archive, tmp_path / "api")
    assert not (tmp_path / "api/manifest.json").exists()


def test_empty_and_legacy_archive(tmp_path):
    assert build(tmp_path / "empty", tmp_path / "api")["latest"] is None
    archive = Path(__file__).resolve().parents[1] / "examples/digests"
    manifest = build(archive, tmp_path / "legacy")
    assert manifest["latest"] == "2026-12-15"
    assert read(tmp_path / "legacy/latest.json")["language"] == "zh"
    assert read(tmp_path / "legacy/latest.json")["run"] is None
