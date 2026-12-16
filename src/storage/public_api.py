"""Publish a read-only Chinese API from an indexed archive, independent of Jekyll."""

import argparse
from collections import Counter, defaultdict
from datetime import date as Date
from hashlib import sha256
import json
from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import urlsplit

from pydantic import (
    AwareDatetime, BaseModel, Field, HttpUrl, NonNegativeInt, field_validator, model_validator,
)

from .identity import url_key

Text = Annotated[str, Field(min_length=1)]


class Collector(BaseModel):
    name: Text
    status: Literal["success", "empty", "partial_failure", "failure"]
    fetched: NonNegativeInt


class Run(BaseModel):
    generated_at: AwareDatetime
    candidates: NonNegativeInt
    analysis_failures: NonNegativeInt
    by_section: dict[str, NonNegativeInt]
    passed_by_section: dict[str, NonNegativeInt]
    attempted_by_section: dict[str, NonNegativeInt]
    passed: NonNegativeInt
    deduplicated: NonNegativeInt
    attempted: NonNegativeInt
    failed: NonNegativeInt
    collectors: list[Collector]


class Link(BaseModel):
    title: str
    url: HttpUrl | None

    @field_validator("url", "discussion_url", check_fields=False)
    @classmethod
    def public_link(cls, value):
        if value and (value.username or value.password):
            raise ValueError("Unexpected credentials in public link")
        return value


class Block(BaseModel):
    title: str
    content: str


class Story(Link):
    id: Annotated[str, Field(pattern=r"^[a-zA-Z0-9_-]+$")]
    anchor: str
    profile: Text
    section: Text | None = None
    reading: Literal["brief", "focus", "deep"] | None = None
    group: Text
    title: Text
    score: Annotated[float, Field(ge=0, le=10)] | None
    category: str | None
    tags: list[str]
    source_type: Text
    source: Text
    published_at: AwareDatetime
    discussion_url: HttpUrl | None
    summary: str
    sections: list[Block]
    references: list[Link]


class Entry(BaseModel):
    date: Date
    edition: Literal["am", "pm"] | None = None
    language: Literal["zh"]

    @property
    def key(self) -> str:
        return f"{self.date}-{self.edition}" if self.edition else str(self.date)


class Digest(Entry):
    schema_version: Literal[1]
    total: NonNegativeInt
    selected: NonNegativeInt
    items: list[Story]
    run: Run | None = None

    @model_validator(mode="after")
    def check_counts(self):
        if self.selected != len(self.items) or len({i.id for i in self.items}) != self.selected:
            raise ValueError("Incorrect count or duplicate item IDs")
        if self.run:
            run = self.run
            if not (self.total >= run.candidates >= run.passed >= run.deduplicated
                    >= run.attempted == self.selected + run.failed
                    and sum(run.passed_by_section.values()) == run.passed
                    and sum(run.attempted_by_section.values()) == run.attempted):
                raise ValueError("Inconsistent generation counts")
        return self


class Article(Story):
    article_id: str
    source_id: str
    edition_id: str
    revision: str


class Edition(Digest):
    edition_id: str
    items: list[Article]


def encode(data) -> bytes:
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode()


def fingerprint(value) -> str:
    return sha256(encode(value)).hexdigest()[:24]


def article(story: Story, edition_id: str) -> Article:
    data = story.model_dump(mode="json")
    identity = url_key(str(story.url)) if story.url else ("legacy", story.id)
    host = urlsplit(str(story.url)).hostname
    # Keep the original id for joins with the blog. Neither position nor
    # processing profile belongs to the identity of a linked document.
    content = {key: data[key] for key in ("title", "summary", "sections", "references")}
    return Article(**data, edition_id=edition_id, article_id=fingerprint(identity),
                   source_id=host or story.source_type, revision=fingerprint(content))


def read_editions(root: Path):
    index = root / "index.json"
    if not index.exists() and not any(root.rglob("*.json")):
        return
    raw = json.loads(index.read_bytes())
    if raw["schema_version"] != 1 or not isinstance(raw["entries"], list):
        raise ValueError("Invalid archive index")
    seen = set()
    for row in sorted(raw["entries"], key=lambda r: (r["date"], r.get("edition", "")), reverse=True):
        if row["language"] != "zh":
            continue
        entry = Entry.model_validate(row)
        expected = f"{entry.date:%Y/%m}/{entry.key}.zh.json"
        path = root / expected
        if (expected != row["path"] or expected in seen
                or not path.resolve().is_relative_to(root.resolve())):
            raise ValueError(f"Unexpected archive entry for {entry.key}")
        seen.add(expected)
        digest = Digest.model_validate_json(path.read_bytes(), strict=True)
        if digest.key != entry.key:
            raise ValueError(f"Edition mismatch in {expected}")
        yield Edition(**digest.model_dump(exclude={"items"}), edition_id=entry.key,
                      items=[article(story, entry.key) for story in digest.items])


def build(root: Path, output: Path) -> dict:
    """Write into a fresh directory. Never merge an earlier build or a removed issue."""
    if output.exists() and any(output.iterdir()):
        raise ValueError("API destination must be empty")
    output.mkdir(parents=True, exist_ok=True)
    hashes = {}

    def write(name, payload):
        data = encode(payload)
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        hashes[name] = sha256(data).hexdigest()
        return hashes[name]

    index = []
    tags, sections, tiers, sources = Counter(), Counter(), Counter(), Counter()
    by_month = defaultdict(list)
    articles = {}
    latest = None
    for issue in read_editions(root):
        data = issue.model_dump(mode="json")
        if latest is None:
            latest = data
        name = f"digests/{issue.date:%Y/%m}/{issue.key}.zh.json"
        index.append({key: data[key] for key in (
            "date", "edition", "language", "edition_id", "selected", "total", "run"
        )} | {"path": name, "sha256": write(name, data)})
        for item in data["items"]:
            key = item["article_id"]
            if key not in articles:
                articles[key] = {"article": item, "appearances": []}
            articles[key]["appearances"].append({
                field: item[field] for field in ("edition_id", "id", "anchor", "revision")
            })
            tags.update(set(item["tags"]))
            sections[item["section"] or item["profile"]] += 1
            tiers[item["reading"] or "unknown"] += 1
            sources[item["source_id"]] += 1
            by_month[str(issue.date)[:7]].append({field: item[field] for field in (
                "article_id", "edition_id", "title", "source_id", "section", "tags", "reading", "summary"
            )})

    for key, detail in articles.items():
        write(f"articles/{key}.json", detail)
    for month, items in by_month.items():
        write(f"search/{month}.json", items)
    write("digests/index.json", {"schema_version": 1, "entries": index})
    write("latest.json", latest)
    write("tags.json", tags)
    write("categories.json", sections)
    write("sources.json", sources)
    write("stats.json", {"editions": len(index), "unique_articles": len(articles),
                         "appearances": sum(sections.values()), "reading": tiers})
    write("edition.schema.json", Edition.model_json_schema(mode="serialization"))
    manifest = {
        "schema_version": 1, "language": "zh", "revision": fingerprint(hashes),
        "latest": index[0]["edition_id"] if index else None,
        "months": sorted(by_month, reverse=True),
        "checksums": {k: v for k, v in hashes.items() if not k.startswith("articles/")},
    }
    write("manifest.json", manifest)
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print("Published API revision", build(args.archive, args.output)["revision"])
