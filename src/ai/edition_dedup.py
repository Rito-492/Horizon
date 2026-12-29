"""Compare bounded groups of new stories using stable, edition-wide indices."""

import asyncio
import json
import logging
from itertools import zip_longest

from .errors import AIProviderUnavailableError
from .prompting.deduplication import EDITION_DEDUP_SYSTEM, EDITION_DEDUP_USER
from .utils import gather_ai_tasks, parse_json_response

logger = logging.getLogger(__name__)
BATCH_SIZE = 20
MAX_CONCURRENCY = 4


async def compare_edition(client, items, published, concurrency):
    """Compare each pair in the batch of the later article, across languages."""
    semaphore = asyncio.Semaphore(max(1, min(concurrency, MAX_CONCURRENCY)))
    articles = []
    for item in items:
        analysis = item.processing.analysis
        articles.append({
            "title": item.title[:180], "summary": analysis.summary[:180],
            "source": item.url.host, "grade": analysis.grade,
        })

    async def compare(start, end, retries=2):
        active = range(start, end)
        # Previous candidates can supply matches, but only this batch is ranked.
        context = {
            "active": {i: articles[i] for i in active},
            "earlier": {i: [articles[i]["title"], articles[i]["summary"]] for i in range(start)},
            "published": published,
        }
        prompt = EDITION_DEDUP_USER + json.dumps(context, ensure_ascii=False)
        try:
            async with semaphore:
                reply = await client.complete(system=EDITION_DEDUP_SYSTEM, user=prompt)
            result = parse_json_response(reply)
            if not result or not isinstance(result.get("duplicates"), list):
                raise ValueError("Missing duplicate groups")
            groups = result["duplicates"]
            matches = result.get("published_matches", [])
            priority = result.get("priority", [])
            if not isinstance(matches, list) or not isinstance(priority, list):
                raise ValueError("Invalid comparison result")
        except AIProviderUnavailableError:
            raise
        except Exception as exc:
            if not retries:
                raise RuntimeError(f"Edition deduplication failed for [{start}, {end})") from exc
            logger.warning("Retrying comparison of [%s, %s) after %s", start, end, type(exc).__name__)
            if end - start <= 5:
                return await compare(start, end, retries - 1)
            middle = (start + end) // 2
            left = await compare(start, middle, retries - 1)
            right = await compare(middle, end, retries - 1)
            return left + right

        valid_groups = []
        for group in groups:
            if not isinstance(group, list):
                continue
            ids = [i for i in group if type(i) is int and 0 <= i < end]
            if len(ids) >= 2 and any(i in active for i in ids):
                valid_groups.append(ids)
        valid_matches = [
            pair for pair in matches if isinstance(pair, list) and len(pair) == 2
            and type(pair[0]) is int and pair[0] in active
            and isinstance(pair[1], str) and pair[1] in published
        ]
        return [(valid_groups, valid_matches, [i for i in priority if type(i) is int and i in active])]

    batches = await gather_ai_tasks([
        compare(start, min(start + BATCH_SIZE, len(items)))
        for start in range(0, len(items), BATCH_SIZE)
    ])
    pieces = [piece for batch in batches for piece in batch]
    # Interleave recommendations so the first batch cannot occupy every slot.
    ranks = zip_longest(*(rank for _, _, rank in pieces))
    for rank, index in enumerate(i for row in ranks for i in row if i is not None):
        items[index].metadata.setdefault("editor_rank", rank)
    return (
        [group for groups, _, _ in pieces for group in groups],
        {i for _, pairs, _ in pieces for i, _ in pairs},
    )
