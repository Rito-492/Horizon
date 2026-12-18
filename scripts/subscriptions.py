"""Inspect and validate the Pages source config without loading model credentials."""
import argparse
import asyncio
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
import sys

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.models import Config
from src.processing.profiles import ProfileRegistry
from src.scrapers.rss import RSSScraper


def rows(sources):
    for feed in sources.rss:
        yield "RSS" if feed.feed_format == "rss" else "官网栏目", feed.name, feed, True
    for repo in sources.github:
        yield "GitHub", repo.username or f"{repo.owner}/{repo.repo}", repo, True
    yield "Hacker News", "Top stories", sources.hackernews, True
    for channel in sources.telegram.channels:
        yield "Telegram", "@" + channel.channel, channel, sources.telegram.enabled
    for sub in sources.reddit.subreddits:
        yield "Reddit", "r/" + sub.subreddit, sub, sources.reddit.enabled
    for user in sources.reddit.users:
        yield "Reddit", "u/" + user.username, user, sources.reddit.enabled


def directory(config):
    lines = ["| 类型 | 名称 | 状态 | 评分策略 | 分类标签 | 每期候选上限 | 选稿优先级 |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for kind, name, source, active in rows(config.sources):
        profile = source.profile or "auto"
        status = "启用" if active and source.enabled else "停用"
        limit = getattr(source, "candidate_limit", None) or getattr(source, "fetch_limit", None)
        priority = {"weekly": "周刊必选", "monthly": "月刊必选", "preferred": "过线优先"}.get(
            getattr(source, "edition_priority", None), "手动干预优先" if source.category == "arch" else "常规"
        )
        cells = [kind, name, status, ", ".join(profile) if isinstance(profile, list) else profile,
                 source.category or "—", str(limit or "—"), priority]
        lines.append("| " + " | ".join(escape(cell).replace("|", "&#124;").replace("\n", " ")
                                       for cell in cells) + " |")
    return "\n".join(lines)


async def check_rss(config):
    since = datetime.now(timezone.utc) - timedelta(hours=config.collection.time_window_hours)
    async with httpx.AsyncClient(timeout=25) as client:
        result = await RSSScraper(config.sources.rss, client).fetch(since)
    for feed in config.sources.rss:
        if feed.enabled:
            count = sum(i.metadata["feed_name"] == feed.name for i in result.items)
            print(f"{feed.name}  {count}")
    for source, error in result.failures.items():
        print(source, error, file=sys.stderr)
    return int(bool(result.failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--page", type=Path)
    parser.add_argument("--check-rss", action="store_true")
    args = parser.parse_args()
    config = Config.model_validate_json((ROOT / "data/config.github.json").read_text())
    registry = ProfileRegistry.load(Path(config.processing.profiles_dir),
                                    config.processing.default_profile, base_dir=ROOT)
    registry.validate_source_references(config.sources.model_dump(mode="json"))
    registry.validate_digest_references(config.digest)
    for key in [*config.processing.profile_settings, *config.digest.profile_order]:
        registry.get(key)
    table = directory(config)
    if args.page:
        guide = (ROOT / "docs/manage-sources.md").read_text()
        args.page.write_text("---\nlayout: default\ntitle: 订阅源\n---\n" + guide.replace("<!-- subscriptions -->", "{% raw %}\n\n" + table +
                                           "\n\n{% endraw %}"))
    elif not args.check_rss:
        print(table)
    return asyncio.run(check_rss(config)) if args.check_rss else 0


if __name__ == "__main__":
    raise SystemExit(main())
