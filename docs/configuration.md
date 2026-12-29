---
layout: default
title: Configuration Guide
---

# Configuration Guide

## Personal morning and evening editions

The deployed CLI runs with `digest.twice_daily` enabled. Keep these files together.
The CLI resolves references relative to the chosen configuration file.

| File in `data/` | Purpose |
| --- | --- |
| `config.github.json` | Model, rolling 24-hour window, `digest.morning_limit` (25), `evening_limit` (15) and `minimum_grade` (B) |
| `sources.json` | The source object itself, with `rss`, `github`, `hackernews`, `reddit` and `telegram` keys |
| `preferences.md` | One shared editorial policy for all sources |

The top-level `sources` value can be `"sources.json"`. The optional
`digest.preferences_file` value is `"preferences.md"`. These filenames are fixed. Inline source objects remain
supported. Keep credentials in environment variables. Reading preferences go to
the model as literal text.

To validate offline from the repository root, run

```bash
uv run --locked python skills/horizon/scripts/horizon_ops.py validate_config --params '{"config_path":"data/config.github.json","check_env":false}'
uv run --locked python scripts/subscriptions.py
```

To generate an edition with real model calls, use `uv run horizon --config data/config.github.json`.
The Shanghai date determines the filename. The slot changes at 17:30.
`HORIZON_EDITION=am` or `pm` overrides the slot for that day. Local runs use
local history. The workflow restores published history before generating.

See [edition selection](scoring.md) and the [live source directory](https://rito-492.github.io/Horizon/subscriptions).
The standard profile, score threshold and category quota examples below apply
to the single-run pipeline. The standard CLI defaults to `data/config.json`.

## Configuration Paths

`horizon`, `horizon-wizard`, and `horizon-webhook` all resolve configuration and state paths the same way:

| Option | Effect |
| --- | --- |
| `-d`, `--data-dir PATH` | Changes the state directory used for summaries, subscribers, and the default `<data-dir>/config.json` path. |
| `-c`, `--config PATH` | Uses an explicit config file without changing the state directory. |

```bash
uv run horizon --data-dir /srv/horizon
uv run horizon --config /etc/horizon/config.json
uv run horizon --data-dir /srv/horizon --config /etc/horizon/config.json
```

When both options are present, configuration is loaded from `--config`, while summaries and subscribers remain under `--data-dir`. Because this logic is identical across all three CLIs, passing the same `-d`/`-c` flags to each one keeps them pointed at the same files — for example, generating a config with `horizon-wizard --data-dir /srv/horizon`, then running `horizon --data-dir /srv/horizon` and testing with `horizon-webhook --data-dir /srv/horizon`.

Without either flag, all three default to `data/config.json`. To bootstrap a custom location without the wizard, initialize it manually:

```bash
mkdir -p /etc/horizon
cp data/config.example.json /etc/horizon/config.json
```

## Interactive Wizard

`horizon-wizard` asks about your interests and generates `data/config.json` from matched presets and, optionally, AI recommendations:

```bash
uv run horizon-wizard
```

| Option | Default | Description |
|--------|---------|-------------|
| `-d`, `--data-dir PATH` | `data` | Path to the data directory |
| `-c`, `--config PATH` | `<data-dir>/config.json` | Path to config file |
| `-l`, `--log-level LEVEL` | `WARNING` | Logging level (DEBUG/INFO/WARNING/ERROR/CRITICAL) |

## Terminal Icons

The `display.icon_style` setting controls icons printed to the terminal:

```json
{
  "display": {
    "icon_style": "nerd"
  }
}
```

Supported styles:

| Value | Description |
| --- | --- |
| `emoji` | Color emoji icons. This is the default when `display` is omitted. |
| `nerd` | Monochrome Nerd Font icons. Requires a Nerd Font in the terminal. |
| `ascii` | ASCII-only markers for terminals without Unicode icon support. |

This setting affects terminal output only. Icons embedded in generated Markdown
and webhook message content are unchanged.

## Processing Profiles

Profiles define how to evaluate and present content; the runtime configuration
defines what you collect, how much you keep, and where it goes. Use `tech-news`
for events and context, `tech-blog` for engineering lessons, `society` for
public affairs, or `ai-creator` for content ideas.

The `processing` section controls profile discovery and the fallback used when
automatic matching cannot select a profile:

```json
{
  "processing": {
    "profiles_dir": "profiles",
    "default_profile": "tech-news",
    "profile_settings": {
      "tech-news": {
        "threshold": 7.0,
        "topic_dedup": true
      },
      "tech-blog": {
        "threshold": 4.0,
        "topic_dedup": false
      }
    }
  }
}
```

- `profiles_dir`: Directory containing one subdirectory per processing profile.
- `default_profile`: ID of a profile present in `profiles_dir`.
- `profile_settings`: User preferences keyed by profile ID. `threshold` accepts
  `0` through `10` or `null` for no score filter; `topic_dedup` defaults to
  `true`. Unknown profile IDs are rejected when Horizon starts.

Each profile owns its matching, analysis, and enrichment behavior. Runtime
filtering preferences stay in the main JSON configuration. See [Processing
Profiles](profiles.md) for the file layout, complete schema, source routing
rules, and block tool permissions.

## AI Providers

Configure which AI model analyzes and enriches your content.

Set `ai.languages` to `["ru"]` for Russian Markdown digests or `["en", "ru"]`
to produce both English and Russian digests. The same language setting applies
to the overview and individual articles in multipart Markdown webhooks, webhook
message titles, and Feishu/Lark collapsible cards.

Fixed interface text (headings, labels, dates, message titles) is built in for
`en`, `zh`, and `ru`. Other language tags still get AI-generated content in that
language, but the fixed interface text falls back to English.

`api_key_env` is always an environment variable name, not the API key value.
Store secrets in `.env` or your shell environment, then point `api_key_env` at
that variable:

```bash
OPENAI_API_KEY=sk-your-key
DEEPSEEK_API_KEY=your-key
```

When Horizon starts, environment variables have priority because
the active config file does not store the secret. For local VS Code runs, create
`.env` in the repository root and launch Horizon from that same root directory.

Common API key variable names:

| Provider | `api_key_env` value |
| --- | --- |
| OpenAI | `OPENAI_API_KEY` |
| Azure OpenAI | `AZURE_OPENAI_API_KEY` |
| MiniMax | `MINIMAX_API_KEY` |
| Aliyun DashScope | `DASHSCOPE_API_KEY` |
| Doubao | `DOUBAO_API_KEY` |
| DeepSeek | `DEEPSEEK_API_KEY` |
| Atlas Cloud | `ATLASCLOUD_API_KEY` |

For Azure OpenAI and OpenAI-compatible APIs, Horizon retries without `temperature` when the
model explicitly rejects it, then omits it for the rest of that client's lifetime.
This also applies to internal `temperature=0` overrides and a `temperature` field
in `ai.extra_body`. Models that accept temperature keep the configured value.
OpenAI-compatible and Azure clients can adapt both the token-limit parameter and
temperature in the same call, with at most one retry per parameter.

**OpenAI**:

```json
{
  "ai": {
    "provider": "openai",
    "model": "gpt-4",
    "api_key_env": "OPENAI_API_KEY",
    "throttle_sec": 0
  }
}
```

**Azure OpenAI**:

```json
{
  "ai": {
    "provider": "azure",
    "model": "gpt-4o-production",
    "api_key_env": "AZURE_OPENAI_API_KEY",
    "azure_endpoint_env": "AZURE_OPENAI_ENDPOINT",
    "api_version": "2024-10-21",
    "throttle_sec": 0
  }
}
```

Set `AZURE_OPENAI_API_KEY` and `AZURE_OPENAI_ENDPOINT` in your `.env`. The `model` field should be your Azure deployment name, not just the base model family name.

**MiniMax**:

The built-in provider defaults to `MiniMax-M3.1-Flash` and the global
OpenAI-compatible endpoint:

```json
{
  "ai": {
    "provider": "minimax",
    "model": "MiniMax-M3.1-Flash",
    "api_key_env": "MINIMAX_API_KEY",
    "base_url": "https://api.minimax.io/v1",
    "throttle_sec": 0
  }
}
```

Recommended models: `MiniMax-M3.1-Flash` (default), `MiniMax-M3`.
Existing configurations and explicitly entered model IDs are left unchanged,
including when MiniMax is the configured provider in a fallback chain. Model
availability still depends on the configured endpoint and account.
By default Horizon leaves thinking and reasoning effort unset, using the API
defaults; Flash uses adaptive thinking with maximum effort. The completion
interface is single-turn and does not expose tool conversations; to send
provider-specific fields such as effort settings, use
[`ai.extra_body`](#extra-request-fields).

Use the endpoint for your account region:

| Region | OpenAI-compatible base URL |
| --- | --- |
| Global | `https://api.minimax.io/v1` |
| China | `https://api.minimax.cn/v1` |

These are the current [China SDK endpoints](https://platform.minimaxi.com/docs/api-reference/text-openai-api).
Existing custom base URLs, including previously configured regional URLs, are
passed through unchanged.

**Aliyun DashScope** (OpenAI-compatible):

```json
{
  "ai": {
    "provider": "ali",
    "model": "qwen-plus",
    "api_key_env": "DASHSCOPE_API_KEY",
    "throttle_sec": 0
  }
}
```

Use the [DashScope compatible-mode](https://help.aliyun.com/zh/dashscope/developer-reference/use-dashscope-by-calling-openai-api) endpoint. Set `DASHSCOPE_API_KEY` in your `.env`. Optional: set `base_url` to override the default `https://dashscope.aliyuncs.com/compatible-mode/v1`.

**Atlas Cloud** (OpenAI-compatible gateway):

```json
{
  "ai": {
    "provider": "atlascloud",
    "model": "deepseek-ai/deepseek-v4-flash",
    "api_key_env": "ATLASCLOUD_API_KEY",
    "throttle_sec": 0
  }
}
```

Create a key in the [Atlas Cloud console](https://console.atlascloud.ai/api-keys) and set `ATLASCLOUD_API_KEY` in your `.env`. The default `base_url` is `https://api.atlascloud.ai/v1`. Model ids use the `vendor/model` form; list the current ones with `GET https://api.atlascloud.ai/v1/models`.

**Ollama**:

```json
{
  "ai": {
    "provider": "ollama",
    "model": "llama3.1",
    "api_key_env": "",
    "base_url": "http://192.168.1.10:11434",
    "throttle_sec": 0
  }
}
```

Omit `base_url` to use the default `http://localhost:11434/v1`.
For remote Ollama servers, set `ai.base_url` in the active config file or set
`HORIZON_OLLAMA_BASE_URL` in `.env`. `OLLAMA_BASE_URL` and `OLLAMA_HOST` are
also recognized. If the value omits `/v1`, Horizon appends it automatically
for Ollama's OpenAI-compatible endpoint.

### Model output limits

The personal configuration sets `ai.max_tokens` to 8192 per request.
An explicit length stop logs the model, stage and limit, counts usage and
discards the incomplete text. Existing stage retries handle the empty result.
See [search timeouts and citation checks](profiles.md#search-and-generation).

### AI throttling

If your model has a strict per-minute request cap, you can slow the scorer down in the active config file:

```json
{
  "ai": {
    "throttle_sec": 4.5
  }
}
```

- `throttle_sec`: Pause between scored items in seconds. Default is `0`.
- `4.5` is a reasonable starting point for free-tier models capped around 15 requests per minute.
- Set it back to `0` if you have enough throughput headroom and want maximum speed.

### AI Concurrency

The deployed configuration allows 8 concurrent rating requests, each with up to
6 uncached articles. Deduplication uses batches of 20 and limits concurrent
requests to the smaller of `ai.analysis_concurrency` and 4. Summaries run 5 at a time. The analysis delay is 1 second per
completed batch except the last. Changing concurrency or other model settings
changes the rating cache fingerprint.

In standard mode, AI scoring and enrichment default to one item at a time. For example:

```json
{
  "ai": {
    "analysis_concurrency": 4,
    "enrichment_concurrency": 2
  }
}
```

- `analysis_concurrency`: Number of items scored in parallel. Default is `1`.
- `enrichment_concurrency`: Number of high-scoring items enriched in parallel. Default is `1`.
- Both values are clamped to a minimum of `1`.
- Preserve the existing retry behavior per item.
- Result ordering is preserved regardless of concurrency.
- If you also use `throttle_sec`, each concurrent task sleeps independently after finishing an item.

### Extra request fields

Some servers accept request fields that Horizon does not set itself. Use
`ai.extra_body` to send them with every request. For example, to turn off the
thinking phase of Qwen3-style models served by llama.cpp or vLLM, which
otherwise return reasoning text instead of the requested JSON:

```json
{
  "ai": {
    "provider": "ollama",
    "model": "qwen3",
    "api_key_env": "",
    "base_url": "http://127.0.0.1:8080",
    "extra_body": {
      "chat_template_kwargs": {"enable_thinking": false}
    }
  }
}
```

- `extra_body`: Optional JSON object merged into the request body as is. Which
  fields work depends on the server; Horizon does not validate them.
- Supported for OpenAI-compatible providers and Azure OpenAI.
- With `provider_chain`, it applies only to the configured `provider`, like
  `base_url`.

**Custom Base URL** (for proxies):

```json
{
  "ai": {
    "provider": "openai",
    "base_url": "https://your-proxy.com/v1",
    "model": "gpt-4",
    "api_key_env": "OPENAI_API_KEY"
  }
}
```

For OpenAI-compatible gateways, Horizon sends `temperature` by default. If a newer reasoning-style model rejects that parameter with an error such as `temperature is deprecated for this model`, Horizon retries once without it and remembers that capability for later requests.

## Information Sources

For the personal editions, edit the arrays in `data/sources.json` directly.
The examples below show an inline `sources` object for a standalone config.
Both layouts support `profile`. The table describes standard single-run routing.
Personal editions use shared preferences without a profile matching call.

| Value | Behavior |
| --- | --- |
| `"tech-blog"` | Use that profile directly, without an AI matching call |
| `"auto"` or omitted | Let AI choose one of all loaded profiles |
| `["tech-news", "society"]` | Let AI choose one profile from this candidate list |

An unknown profile ID is an error. For nested sources, set the field on the
item-producing entry, such as an RSS feed, Reddit subreddit or user, Telegram
channel. See [Source Routing](profiles.md#source-routing)
for validation and fallback rules.

### GitHub

```json
{
  "sources": {
    "github": [
      {
        "type": "user_events",
        "username": "gvanrossum",
        "enabled": true,
        "category": "oss",
        "profile": "tech-news"
      },
      {
        "type": "repo_releases",
        "owner": "python",
        "repo": "cpython",
        "enabled": true,
        "category": "oss"
      }
    ]
  }
}
```

### Hacker News

```json
{
  "sources": {
    "hackernews": {
      "enabled": true,
      "fetch_top_stories": 30,
      "min_score": 100,
      "category": "tech"
    }
  }
}
```

### RSS Feeds

For RSS or Atom, omit `feed_format` when switching from a publisher listing.
Check the [parser guide](scrapers.md#rss) for exceptions and run
`uv run --locked python scripts/subscriptions.py --check-rss` to test the
deployment feeds without a model call.

```json
{
  "sources": {
    "rss": [
      {
        "name": "Blog Name",
        "url": "https://example.com/feed.xml",
        "enabled": true,
        "category": "ai-ml",
        "profile": "auto"
      }
    ]
  }
}
```

### Reddit

Reddit scraping is free and does not require API keys. Subreddit posts and comments prefer `old.reddit.com`; JSON and RSS endpoints are used as fallbacks when needed.

```json
{
  "sources": {
    "reddit": {
      "enabled": true,
      "fetch_comments": 5,
      "subreddits": [
        {
          "subreddit": "MachineLearning",
          "sort": "hot",
          "fetch_limit": 25,
          "min_score": 10,
          "category": "ai-ml"
        }
      ],
      "users": [
        {
          "username": "spez",
          "sort": "new",
          "fetch_limit": 10,
          "category": "social"
        }
      ]
    }
  }
}
```

### Telegram

Telegram scraping uses the public web preview at `https://t.me/s/<channel>`, so no API key is required. Only public channels are supported.

```json
{
  "sources": {
    "telegram": {
      "enabled": true,
      "channels": [
        {
          "channel": "zaihuapd",
          "enabled": true,
          "fetch_limit": 20,
          "category": "ai-news"
        }
      ]
    }
  }
}
```

- `enabled` — enable or disable Telegram fetching globally
- `channels` — list of public Telegram channels to monitor
- `channel` — Telegram channel username only, without `@` or the full `https://t.me/` URL
- `fetch_limit` — maximum number of recent messages to inspect per channel per run (default: `20`)
- `category` — optional tag for balanced digest grouping (e.g., `"ai-news"`, `"society"`)

### Twitter

Requires an [Apify](https://apify.com) account. Set `APIFY_TOKEN` in your `.env` file. The free tier includes $5/month of credit, enough for roughly 20,000 tweets.

```json
{
  "sources": {
    "twitter": {
      "enabled": true,
      "users": ["karpathy", "ylecun"],
      "keywords": ["LLM", "open source"],
      "fetch_limit": 10,
      "category": "social",
      "fetch_reply_text": false,
      "max_replies_per_tweet": 3,
      "max_tweets_to_expand": 10,
      "reply_min_likes": 5
    }
  }
}
```

- `users` — Twitter screen names to monitor, without the `@` prefix
- `keywords` — independent X search queries fetched via Apify scweet `source_mode: "search"`. These search beyond the configured `users`; they do not filter those users' timelines. Playwright mode logs a warning and skips keyword fetching.
- `fetch_limit` — in Apify mode, the requested tweet limit per actor run is `max(100, fetch_limit)`. All configured users share one profile run, and each non-empty keyword query starts a separate search run. This is not a total limit for the Twitter source.
- `category` — optional tag for balanced digest grouping (applies to all tweets from this source)
- `fetch_reply_text` — when `true`, fetch actual reply bodies for important tweets and append them under `--- Top Comments ---` so the AI can factor in community discussion. Disabled by default.
- `max_replies_per_tweet` — maximum reply lines to append per tweet (default: 3)
- `max_tweets_to_expand` — cap on how many tweets get reply expansion per run, to control Apify credit usage (default: 10)
- `reply_min_likes` — only include replies with at least this many likes (default: 0)

You can configure users, keywords, or both. Results are filtered to the current time window and merged, with duplicate tweet IDs removed across timelines and searches.

For example, the configuration above starts three discovery runs: one for both users and one for each of the two keywords. Each run requests up to 100 tweets, for up to 300 before time filtering and deduplication. Adding keyword queries increases Apify usage; optional reply expansion starts additional runs.

The scraper uses the `altimis/scweet` actor by default. You can override it with `actor_id` if needed.

### OSS Insight (Removed)

OSS Insight [shut down on December 4, 2026](https://ossinsight.io/blog/ossinsight-is-shutting-down), and `api.ossinsight.io` now returns `410 Gone`. The OSS Insight source has been removed. Existing configs that still contain a `sources.ossinsight` section continue to load, but the section is ignored; if it is enabled, Horizon prints a warning on each run. Remove the section from your config to silence it.

## Filtering

Score filtering is configured under `processing.profile_settings` in the runtime
configuration. Each profile can use a different `threshold`; set it to `null` or
omit that profile's settings to disable score filtering. See [Processing
Profiles](profiles.md#filtering) and [Scoring](scoring.md).

The runtime `collection` section controls the fetch window and contains only
`time_window_hours`:

```json
{
  "collection": {
    "time_window_hours": 24
  }
}
```

- `time_window_hours`: Fetch content from last N hours

The runtime `digest` section controls final section order and optional balanced
digest limits:

```json
{
  "digest": {
    "max_items": 20,
    "profile_order": ["tech-news", "tech-blog", "society"],
    "category_groups": {
      "ai": {
        "name": "AI / Machine Learning",
        "limit": 5,
        "categories": ["ai-news", "ai-tools", "machine-learning", "llm"]
      },
      "society": {
        "name": "Society",
        "limit": 5,
        "categories": ["domestic", "world", "life"]
      }
    },
    "default_group": "other",
    "default_group_limit": 3
  }
}
```

- `max_items`: Optional final cap after all group limits are applied
- `profile_order`: Optional final-summary section priority. When non-empty,
  loaded profiles not listed here are appended in profile discovery order.
  When empty or omitted, sections follow their first appearance in the selected
  items. Unknown or duplicate IDs are rejected. The example prioritizes the
  three listed profiles in that order.
- `category_groups`: Optional map of quota groups. Each group requires a positive
  `limit` and a non-empty `categories` list. Items within each group are kept by
  analysis score, highest first.
- `category_groups.*.name`: Optional display name used in run logs
- `group_by`: What `category_groups` match. `"category"` (default) uses the
  source category; `"profile"` uses the resolved processing profile, and the
  `categories` lists then contain profile IDs.
- `default_group`: Group key for items whose category (or profile, with
  `group_by: "profile"`) does not match any configured group. Default is
  `other`.
- `default_group_limit`: Optional positive limit for unmatched items. If omitted,
  unmatched items are unlimited except for `max_items`.

Balanced digest filtering runs after configured profile filtering and topic
deduplication, but before enrichment. This reduces enrichment calls to only the
items that can appear in the final digest.

Group matching uses the source category stored in `ContentItem.metadata.category`.
All source types support a `category` field: `sources.rss[].category`,
`sources.github[].category`, `sources.hackernews.category`,
`sources.reddit.subreddits[].category`, `sources.reddit.users[].category`,
`sources.telegram.channels[].category`, `sources.twitter.category`,
`sources.gdelt.category`, and `sources.google_news.category`.
Sources without a category set enter the default group.

With `"group_by": "profile"`, group matching uses the final resolved profile in
`item.processing.classification.profile` instead, and each `categories` list
contains profile IDs. This lets quotas follow the content domain rather than the
source, for example with mixed feeds that use automatic or candidate-profile
routing:

```json
{
  "digest": {
    "max_items": 18,
    "group_by": "profile",
    "category_groups": {
      "tech": {
        "name": "Technology",
        "limit": 12,
        "categories": ["tech-news", "tech-blog"]
      },
      "society": {
        "name": "Society",
        "limit": 5,
        "categories": ["society"]
      }
    },
    "default_group_limit": 3
  }
}
```

Profiles in the same group share its limit: `tech-news` and `tech-blog` items
together contribute at most 12 items. Profiles not listed in any group, such as
`ai-creator`, enter the default group and its `default_group_limit`. Unknown
profile IDs are rejected at startup and by MCP config validation.

If the same category appears in multiple groups, Horizon logs a warning and uses
the first group in configuration order. Omitting `category_groups`,
`max_items`, and `default_group_limit` disables balanced digest limits;
configured profile thresholds still apply.

## Environment Variable Substitution

String values in the configuration JSON and the referenced sources JSON support `${VAR_NAME}` syntax. The Markdown preferences file is read literally. JSON variables are expanded at runtime from the environment (including values loaded from `.env`). This lets you keep secrets, tenant-specific endpoints, and private URLs out of the checked-in JSON file.

Example:

```json
{
  "ai": {
    "base_url": "${HORIZON_AI_BASE_URL}"
  },
  "sources": {
    "rss": [
      {
        "name": "LWN.net",
        "url": "https://lwn.net/headlines/full_text?key=${LWN_KEY}",
        "enabled": true
      }
    ]
  },
  "webhook": {
    "url_env": "HORIZON_WEBHOOK_URL",
    "headers": "Authorization: Bearer ${HORIZON_WEBHOOK_TOKEN}"
  }
}
```

- `${NAME}` is replaced only when `NAME` is a valid identifier like `LWN_KEY` or `HORIZON_AI_BASE_URL`.
- Unset variables are left as `${NAME}` instead of becoming an empty string, so configuration mistakes fail loudly downstream.
- Expansion is recursive through dicts, lists, and tuples; non-string values are left unchanged.

## Email Subscription

Email delivery is optional and disabled unless `email.enabled` is `true`. Horizon uses SMTP to send daily summaries and IMAP to check subscribe/unsubscribe requests.

```json
{
  "email": {
    "enabled": true,
    "smtp_server": "smtp.qq.com",
    "smtp_port": 465,
    "smtp_username": null,
    "imap_enabled": true,
    "imap_server": "imap.qq.com",
    "imap_port": 993,
    "email_address": "xxx@qq.com",
    "password_env": "EMAIL_PASSWORD",
    "sender_name": "Horizon Daily",
    "subscribe_keyword": "SUBSCRIBE",
    "unsubscribe_keyword": "UNSUBSCRIBE"
  }
}
```

- `enabled`: Turns email subscription handling and daily email delivery on or off.
- `smtp_server` / `smtp_port`: SMTP server used to send emails.
- `smtp_username`: Optional SMTP login username. If omitted, Horizon uses `email_address`.
- `imap_enabled`: Turns IMAP subscribe/unsubscribe checks on or off. Set it to `false` for send-only SMTP providers.
- `imap_server` / `imap_port`: IMAP server used to scan incoming subscription requests when `imap_enabled` is `true`.
- `email_address`: Sender account and mailbox checked for subscription requests.
- `password_env`: Environment variable containing the email password or app password. Defaults to `EMAIL_PASSWORD`.
- `sender_name`: Display name shown in sent emails.
- `subscribe_keyword` / `unsubscribe_keyword`: Keywords Horizon looks for in incoming email subjects.

Resend SMTP example:

```json
{
  "email": {
    "enabled": true,
    "smtp_server": "smtp.resend.com",
    "smtp_port": 465,
    "smtp_username": "resend",
    "password_env": "RESEND_API_KEY",
    "imap_enabled": false,
    "imap_server": "",
    "imap_port": 993,
    "email_address": "noreply@example.com",
    "sender_name": "Horizon Daily"
  }
}
```

Set `RESEND_API_KEY` in `.env`. Recipients are loaded from `<data-dir>/subscribers.json` (`data/subscribers.json` by default).

## Webhook Notification

Webhook notification is optional and disabled unless `webhook.enabled` is `true`. Horizon can call Feishu/Lark, DingTalk, Slack, Discord, or any custom webhook endpoint when the pipeline succeeds or fails.

```json
{
  "webhook": {
    "enabled": true,
    "url_env": "HORIZON_WEBHOOK_URL",
    "delivery": "summary",
    "overview_position": "first",
    "platform": "generic",
    "layout": "markdown",
    "fallback_layout": "markdown",
    "languages": null,
    "request_body": {
      "text": "#{message_title}\n#{summary}"
    },
    "headers": ""
  }
}
```

- `enabled`: Turns webhook delivery on or off. The default is `false`.
- `url_env`: Environment variable that contains the webhook URL. For example, set `HORIZON_WEBHOOK_URL=https://...` in `.env`.
- `delivery`: Controls how messages are sent. Use `summary` for one full message, or `summary_and_items` for one overview message followed by one message per selected item.
- `overview_position`: Controls where the overview is sent in `summary_and_items` mode. Use `first` for the traditional order, or `last` to send item details in reverse and keep the overview as the newest chat message.
- `platform`: Optional webhook platform hint. Use `generic` by default, or `feishu` / `lark` to enable platform-specific card rendering.
- `layout`: Controls the message layout. Use `markdown` for templated Markdown delivery, or `collapsible` with `platform: "feishu"` / `"lark"` for a single Feishu Card JSON 2.0 message with each item in a collapsed panel.
- `fallback_layout`: Reserved fallback layout for unsupported platform/layout combinations. The current safe fallback is `markdown`.
- `languages`: Optional webhook-only language filter. Use `["zh"]` or `["en"]` to send only selected languages; use `null` or omit it to send all configured `ai.languages`.
- `request_body`: Optional request body. If empty, Horizon sends a `GET` request. If provided, Horizon sends a `POST` request.
- `headers`: Optional custom headers, one `Key: Value` pair per line.

When `request_body` is a JSON object or array, Horizon renders placeholders and serializes it as JSON. When it is a string, Horizon renders it directly and detects JSON if the rendered string is valid JSON.

### Delivery Modes And Layouts

`delivery` controls how many webhook messages Horizon sends:

- `summary`: Sends one message containing the full daily summary. This is simple, but some chat platforms may reject long messages.
- `summary_and_items`: Sends one overview message plus one message per selected item. In each item message, `#{summary}` contains only that item's Markdown body. This is useful for platforms that reject or truncate long messages.

`layout` controls how each message is rendered:

- `markdown`: Uses your `request_body` template for each message. This is the default and works with generic webhooks, DingTalk, Slack, Discord, Feishu, and Lark.
- `collapsible`: Currently supported for `platform: "feishu"` or `"lark"`. Horizon ignores `request_body` and builds one Feishu/Lark Card JSON 2.0 message with each item in a collapsed panel.

For platforms without a platform-specific layout, keep `layout: "markdown"` and choose the message count with `delivery`.

Example `summary_and_items` Markdown delivery config:

```json
{
  "webhook": {
    "enabled": true,
    "url_env": "HORIZON_WEBHOOK_URL",
    "delivery": "summary_and_items",
    "overview_position": "last",
    "platform": "generic",
    "layout": "markdown",
    "request_body": {
      "text": "#{message_title}\n\n#{summary?limit=3000&split=---}"
    }
  }
}
```

With `summary_and_items`, Horizon sends one overview plus one message per selected item. `overview_position: "last"` sends item messages first and keeps the overview as the newest chat message; omit it or set `"first"` to send the overview first.

### Webhook Templates

Available variables:

| Variable | Description |
|----------|-------------|
| `#{date}` | Report date, for example `2026-04-24` |
| `#{language}` | Language code, such as `en` or `zh` |
| `#{important_items}` | Number of items selected by profile filtering |
| `#{all_items}` | Total number of fetched items |
| `#{result}` | `success` or `failed` |
| `#{timestamp}` | Unix timestamp |
| `#{message_title}` | Message title, such as the daily title, overview title, or item title |
| `#{message_kind}` | Message kind: `summary`, `overview`, `item`, `failure`, or `manual` |
| `#{summary}` | Message Markdown. In `summary_and_items` mode this is the overview or one item body, depending on the message |

When `delivery` is `summary_and_items`, item messages also include:

| Variable | Description |
|----------|-------------|
| `#{item_index}` | 1-based item number |
| `#{item_count}` | Total number of item messages |
| `#{profile_item_index}` | 1-based item number within the current Profile |
| `#{profile_item_count}` | Number of item messages in the current Profile |
| `#{item_profile}` | Current Profile ID |
| `#{item_profile_name}` | Localized current Profile name |
| `#{item_title}` | Current item title |
| `#{item_url}` | Current item URL |
| `#{item_score}` | Current item analysis score |

For webhook delivery, Horizon flattens HTML disclosure blocks such as `<details><summary>...</summary>` in `#{summary}` into plain Markdown link lists. This makes the generated summary easier to render in chat products. Saved Markdown files, GitHub Pages, and email content are unchanged.

Use `#{key?limit=N&split=DELIM}` to truncate long values by splitting on `DELIM` and keeping segments until the total character count reaches `N`.

```text
#{summary?limit=3000&split=---}
```

### DingTalk

In DingTalk, create a custom group robot and use a custom keyword such as `Horizon`. The keyword must appear in the body content.

```json
{
  "msgtype": "markdown",
  "markdown": {
    "title": "Horizon #{date} Daily",
    "text": "Horizon result: #{result}\n\nHorizon important items: #{important_items}/#{all_items}\n\n#{summary}"
  }
}
```

### Feishu / Lark

In Feishu or Lark, create a custom group robot and use a custom keyword such as `Horizon`. The keyword must appear in the body content.

Use Card JSON 2.0 for Markdown rendering. The card must include `"schema": "2.0"` and put rich-text Markdown components under `card.body.elements`.

To keep the group chat compact while still allowing readers to browse the full briefing inside Feishu, use the collapsible layout:

```json
{
  "webhook": {
    "enabled": true,
    "url_env": "HORIZON_WEBHOOK_URL",
    "platform": "feishu",
    "layout": "collapsible",
    "fallback_layout": "markdown",
    "languages": ["zh"]
  }
}
```

With this layout, Horizon sends one interactive card containing the overview and one collapsed panel per selected item. Each panel can be expanded in Feishu to read the full item detail. The regular `request_body` template is ignored for this rendered card.

```json
{
  "msg_type": "interactive",
  "card": {
    "schema": "2.0",
    "config": {
      "wide_screen_mode": true
    },
    "header": {
      "title": {
        "tag": "plain_text",
        "content": "#{message_title}"
      },
      "template": "blue"
    },
    "body": {
      "elements": [
        {
          "tag": "markdown",
          "content": "Horizon result: #{result}\nHorizon important items: #{important_items}/#{all_items}"
        },
        {
          "tag": "hr"
        },
        {
          "tag": "markdown",
          "content": "#{summary}"
        }
      ]
    }
  }
}
```

### Testing

Use `horizon-webhook` to preview or send a test notification without running the full pipeline:

Dry-run previews remove URL query strings and redact token-bearing Discord and Slack webhook paths.

```bash
uv run horizon-webhook --dry-run
```

| Option | Default | Description |
|--------|---------|-------------|
| `--lang LANG` | first configured language | Language to test |
| `--dry-run` | off | Preview rendered content without sending |
| `--delivery {summary,summary_and_items}` | value from config | Override delivery mode for this test |
| `-d`, `--data-dir PATH` | `data` | Path to the data directory |
| `-c`, `--config PATH` | `<data-dir>/config.json` | Path to config file |
| `-l`, `--log-level LEVEL` | `WARNING` | Logging level (DEBUG/INFO/WARNING/ERROR/CRITICAL) |


## Static Site

The [Horizon Daily Pages workflow](https://github.com/Rito-492/Horizon/actions/workflows/deploy-docs.yml) builds this site with Jekyll and deploys it directly to GitHub Pages. In the repository settings, select **GitHub Actions** as the Pages source.

An external VPS dispatches the workflow at 05:30 and 17:30 Shanghai time.
Forks need their own scheduler. Use **Run workflow** on `main` for manual
generation. Matching pushes publish existing content without calling a model.
The deployment generates Chinese editions only. Email and webhooks are disabled.

The workflow restores `posts/`, `summaries/` and `digests/` from the public
`digest-history` branch. It copies `data/config.github.json` to `data/config.json`
before running the CLI. The default skips a complete edition. Use `force` to
replace the current edition only. `replace_history` replaces all published history.
Both bypass the encrypted rating cache. See [Astro integration](astro-integration.md)
for the archive format.

The checked-in configuration uses `DEEPSEEK_API_KEY` unless overridden.
Set the selected secret in Actions Secrets. For a model override, set `AI_PROVIDER` and `AI_MODEL` together in Actions Variables or a local `.env`. Include `AI_BASE_URL` for a custom API and `AI_API_KEY_ENV` for the name of the matching secret (defaults to `AI_API_KEY`). For example, Xiaomi MiMo uses the `openai` protocol, a model such as `mimo-v2.6-flash`, `https://api.xiaomimimo.com/v1` and the secret name `MIMO_API_KEY`. Keep the value in Actions Secrets or your local environment. Removing all four overrides restores the JSON settings. A dispatch that generates an edition first makes a small JSON test request.

## MCP Server

Horizon includes an MCP server for AI assistants and MCP-compatible clients.

```bash
uv run horizon-mcp
```

Available tools include `hz_validate_config`, `hz_fetch_items`, `hz_score_items`, `hz_filter_items`, `hz_enrich_items`, `hz_generate_summary`, and `hz_run_pipeline`.

See [`src/mcp/README.md`](../src/mcp/README.md) for the full tool reference and [`src/mcp/integration.md`](../src/mcp/integration.md) for client setup.
