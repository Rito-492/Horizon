---
layout: default
title: Horizon 与 Astro 博客
---

# Horizon 日报接入个人博客

Horizon 负责采集、模型调用和归档。[个人博客](https://github.com/Rito-492/Rito-492.github.io) 在构建时读取中文归档，提供[最新一期](https://rito-492.github.io/horizon/)、[历史列表](https://rito-492.github.io/horizon/archive/)和[资讯 RSS](https://rito-492.github.io/horizon/rss.xml)。博客路径为小写 `/horizon/`，[Horizon 项目站](https://rito-492.github.io/Horizon/) 使用大写 `/Horizon/`，保留 Jekyll 页面和订阅。

## 当前接口

博客读取 `digest-history` 分支的 `digests/` 目录。[只读 API](public-api.md) 另行提供独立文章、搜索分片、分类和版本校验，构建时使用同一份归档导出。不要将两个来源不同版本的数据拼接在一起。

博客的 `src/lib/horizon/schema.ts` 已保留 `reading`。简讯最多 2 个标签，重点和深读各最多 3 个，允许无标签。旧归档保持原有 `id`，新增的 `article_id`、`edition_id` 和 `revision` 位于 API 的版次文件内。跨版收藏使用 `article_id`，当前版次内跳转可继续使用原来的 `id`。

栏目使用英文显示名，标题和正文仍为中文。按稳定的 `section` 分组并直接显示 `group`（如 Consumer Tech 和 Everyday Life），生成目录时允许新栏目。每期可能有栏目缺席。早晚报目标各 25、15 条，阅读层级不限数量。新归档用 deep、focus、brief 对应 S、A、B，仅显示阅读层级，`score` 为 `null`。历史分数保持原值。

## 先获取数据

| 用途 | 仓库 | 分支 | 目录 |
| --- | --- | --- | --- |
| 线上数据 | Rito-492/Horizon | `digest-history` | `digests/` |
| 本地演示 | Rito-492/Horizon | `main` | `examples/digests/` |

[线上索引](https://raw.githubusercontent.com/Rito-492/Horizon/digest-history/digests/index.json) 和 [样例索引](https://github.com/Rito-492/Horizon/blob/main/examples/digests/index.json) 使用相同结构。演示数据只供开发，禁止作为线上资讯兜底。Horizon 本地运行后也可以从 `data/digests/` 读取。

在博客构建前，将同一提交的 `digests/` 内容放到 `src/content/horizon/`。如果使用 GitHub Actions，可在检出博客后、构建前加入以下示例步骤。请从空的数据目录开始。

```yaml
- name: Checkout Horizon archive
  uses: actions/checkout@v7
  with:
    repository: Rito-492/Horizon
    ref: digest-history
    path: _horizon
    sparse-checkout: digests
    persist-credentials: false
- name: Prepare Horizon data
  run: |
    test -s _horizon/digests/index.json
    mkdir -p src/content/horizon
    cp -R _horizon/digests/. src/content/horizon/
```

示例中的临时目录和下载的归档应加入博客的 Git 忽略列表。无需给博客增加模型密钥、私有内容访问权限或外部写入权限。

## 数据约定 v1

归档根目录内的 `index.json` 包含 `schema_version: 1` 和 `entries`。每项包含 `date`、`language`、`path`。路径相对于归档根目录，例如 `2026/12/2026-12-15.zh.json`。新归档另有可选字段 `edition`，例如 `2026/12/2026-12-16-am.zh.json` 和 `2026/12/2026-12-16-pm.zh.json`。以日期、版次和语言为唯一键，重跑只替换同一期。索引按日期倒序，同日晚报优先，旧日报没有版次。先按语言过滤，再找最新一期。

博客的 `src/content.config.ts` 使用 `src/lib/horizon/schema.ts` 中的 `readArchive` 读取索引，并用 Zod 校验。只加载索引列出的中文文件。日期保留为字符串，避免跨时区显示偏移。

下面列出磁盘归档的主要字段，省略了可选的 `run` 统计。通过 Pages API 读取时请使用 [API 类型定义](assets/horizon-api.d.ts)。

```ts
type Digest = {
  schema_version: 1
  date: string // YYYY-MM-DD，北京时间
  edition?: "am" | "pm"
  language: "zh"
  total: number // 去重前采集的条目数
  selected: number // 本语言实际发布条目数，等于 items.length
  items: Array<{
    id: string // 从处理策略、来源条目 ID 和 URL 生成
    anchor: string // 当前版面的跳转锚点，排序变化后可能改变
    profile: string // tech-news、tech-blog、society 等
    section?: "ai" | "software" | "consumer" | "blog" | "arch" | "life" | "domestic" | "world"
    reading?: "deep" | "focus" | "brief"
    group: string // 已本地化的分组标题
    title: string
    score: number | null
    category: string | null
    tags: string[]
    source_type: string
    source: string
    published_at: string // ISO 8601 原文发布时间
    url: string | null
    discussion_url: string | null
    summary: string
    sections: Array<{ title: string, content: string }>
    references: Array<{ title: string, url: string | null }>
  }>
}
```

- `items` 已按 Markdown 的分组和顺序排列。用 `section ?? profile` 分组、`group` 显示标题，保留源顺序。缺少分数时不显示徽章。
- `summary` 是主摘要，新深读的背景、影响和可选的社区讨论按顺序保存在 `sections`。兼容旧归档时，只有分段就以首段作摘要，只有摘要则不要求分析段落。内容来自外部资讯和模型，按文本插值渲染，避免 `set:html`。链接仅允许 HTTP(S)，空链接显示纯文本。
- `selected: 0` 是有效的空日报。没有采集到数据、没有密钥或执行失败时可能没有新文件，此时显示最新可用日期。栏目仅展示中文。
- 只读取索引中相对路径与日期、版次、语言匹配的文件。检查版本、文件内容和数量。归档下载或校验失败时，优先使用最近一次通过校验的缓存。没有可用缓存时停止新部署，保留上次成功的 Pages 内容。
- 用 `uv run horizon --config data/config.github.json --hours 24` 本地生成会产生真实 API 用量。早晚报固定按北京时间确定日期，17:30 起默认为晚报，可用 `HORIZON_EDITION=am` 或 `pm` 指定当天版次。

## 接入检查

1. 确认最新一期与中文索引一致，`selected` 等于 `items.length`。分别测试空版、没有 `reading` 的旧稿和 `score: null` 的新稿。
2. 核对 `/horizon/YYYY-MM-DD/am/` 和 `/horizon/YYYY-MM-DD/pm/` 能分别访问，同日晚报排在早报前。旧日报保留 `/horizon/YYYY-MM-DD/`。
3. 在窄屏和深色模式下检查栏目、层级筛选、参考资料和原文链接。分别检查博客资讯 RSS、博客个人文章 RSS 和项目站 `feed-zh.xml`。
