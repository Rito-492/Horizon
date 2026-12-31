# Edition selection and standard scoring

## Morning and evening editions

Edit `data/preferences.md` to describe what deserves attention. All sources
share these preferences. Each article receives a grade and a topical section.
The section groups articles for display and serves as a fallback topic for untagged items. The v1 score field is null. Readers see only the reading level.

| Grade | Meaning | Reading |
| --- | --- | --- |
| S | Essential | deep |
| A | Worth reading | focus |
| B | Useful in one sentence | brief |
| C | Skip | — |

The default minimum grade is B. Horizon merges coverage of the same event,
checks earlier editions, and orders eligible stories by grade. It uses the
editor's highlights and recency within each grade. Repeated topics can yield
up to two places to new topics of the same grade. The morning target is 20
and the evening target is 15. Failed summaries leave vacancies for the next
eligible stories. The edition can be shorter when the queue runs out.

The same rating call identifies news by substance, independently of publisher.
The default soft limit is 60% of the target (12 morning, 9 evening). Higher
ranked news beyond that stays available if eligible tutorials, projects,
research or independent analysis cannot fill the remaining slots. AI Infra is
a research priority in the shared preferences.

Each rating request covers up to six uncached articles, sampling up to 2,000
characters per article or 6,000 for tech blogs. DeepSeek's official endpoint
receives `thinking.type=disabled` for grading and deduplication only.
Grades, within-grade highlights, recency and topic variety determine a shortlist
of twice the edition target or all S items, whichever is larger. If it runs out,
check another target-sized group against recent history and the stories already
selected until full or exhausted. Deduplication compares up to
20 active candidates with earlier titles and summaries and recent published
headlines. Reports of one incident can be combined even when they disagree.
Independent arguments and original investigations can stand on their own. Invalid comparisons trigger smaller retries. If retries fail,
generation stops before publishing an unchecked edition.

Deep reads include background and impact sections, with substantive community
discussion when available. Only deep reads may request history or web searches
for background. Focus and brief items keep a single summary.

See the [subscription guide](https://rito-492.github.io/Horizon/subscriptions) for configuration and diagnostics.

## Standard pipeline

1. **Profile resolution** — An explicit source profile is used directly. A
   missing profile or `"auto"` is matched by AI using all loaded `match.md`
   prompts; a candidate array limits that choice to the listed profiles.
2. **Content preparation** — The profile's `content.analysis_max_chars` and
   `content.sampling` control how much article text reaches the model. Sampling
   keeps either the opening or excerpts from the beginning, middle, and end.
   Available comments and engagement metadata are added separately.
3. **Profile analysis** — The selected profile's `analysis.md` prompt evaluates
   the item and returns a score, reason, one-sentence summary, and tags.
4. **Validation and retry** — Responses are parsed as JSON. Failed AI calls are
   retried with exponential backoff. An invalid analysis response gets one repair
   attempt; if it still fails validation, the analysis is stored with a null score.
5. **Profile filtering** — If a runtime threshold is configured for the resolved
   profile, only items meeting it continue. Without a threshold, analyzed items
   continue without score filtering.
6. **Digest selection** — Topic deduplication runs within each profile. Optional
   category quotas and a final item cap select the items to enrich.

Analysis and enrichment concurrency are configured through
`ai.analysis_concurrency` and `ai.enrichment_concurrency`. Result order is
preserved during analysis.

## Profile Rubrics

Each profile defines its own rubric in `analysis.md`. The built-in `tech-news`
profile uses this scale:

| Score | Tier | Description |
| --- | --- | --- |
| 9-10 | Groundbreaking | Major breakthroughs, paradigm shifts, major versions, significant research, or industry-changing announcements |
| 7-8 | High value | Important developments, technical deep-dives, novel approaches, insightful analysis, or valuable tools |
| 5-6 | Interesting | Incremental improvements, useful tutorials, moderate community interest, or useful but non-urgent developments |
| 3-4 | Low priority | Routine updates, common knowledge, shallow treatment, or promotion-dominated content |
| 0-2 | Noise | Spam, off-topic material, trivial updates, or purely promotional content |

Its prompt considers technical depth, novelty, likely impact, source quality,
relevance, concrete evidence, and substantive community discussion. Other
profiles can define different criteria for different content forms.

## Filtering

Thresholds belong to the runtime configuration and are keyed by profile ID:

```json
{
  "processing": {
    "profile_settings": {
      "tech-news": {
        "threshold": 8.0
      }
    }
  }
}
```

`threshold` accepts values from 0 to 10. Items at or above the threshold
continue. To analyze content without dropping it by score, use `null` or omit
the profile's settings:

```json
{
  "processing": {
    "profile_settings": {
      "tech-news": {
        "threshold": null
      }
    }
  }
}
```

A threshold passed to an MCP operation overrides all configured profile
thresholds for that operation. Analysis still produces scores when filtering is
disabled; only score-based filtering is bypassed. Topic deduplication and digest
limits still apply when configured.

Collection and balanced digest settings remain in the runtime configuration:

```json
{
  "collection": {
    "time_window_hours": 24
  },
  "digest": {
    "max_items": 20,
    "category_groups": {
      "ai": {
        "limit": 5,
        "categories": ["ai-news", "ai-tools", "machine-learning"]
      }
    },
    "default_group": "other",
    "default_group_limit": 3
  }
}
```

`collection.time_window_hours` controls the fetch window. `category_groups`
limits each configured category group independently, and `max_items` caps the
merged result. These digest limits run after per-profile filtering and topic
deduplication, but before enrichment.

## Enrichment And Output

Selected items are enriched according to the profile's `enrichment.md` prompt
and block contract. A block can call a tool only when that tool is declared in
the block's `tools` list. The only built-in tool is `web_search`.

For every configured language, Horizon produces a localized title, section
blocks, and references when tool sources are cited. The renderer groups these
artifacts by profile and builds the Markdown briefing without a final AI call.
See [Processing Profiles](profiles.md) for the complete schema and output behavior.
