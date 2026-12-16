# Horizon 日报接入个人博客

目标仓库是 [Rito-492/Rito-492.github.io](https://github.com/Rito-492/Rito-492.github.io)。Horizon 负责采集、模型调用和归档，博客只在构建时读取公开 JSON。当前保留原有 Jekyll 页面和订阅，博客改造由博客仓库单独完成。

## 当前接口

博客已经接入中文 `digest-history/digests`。继续保留 Git 检出和原有路径。新增的 [只读 API](public-api) 提供独立文章、搜索分片、分类和版本校验，构建时使用同一份归档导出。不要将两个来源不同版本的数据拼接在一起。

博客的 `src/lib/horizon/schema.ts` 目前未声明 `reading`，Zod 解析时会丢弃它。以后在博客中做分级展示时，在条目 schema 里保留 `reading: z.enum(['deep', 'focus', 'brief']).optional()`。旧归档保持原有 `id`，新增的 `article_id`、`edition_id` 和 `revision` 位于 API 的版次文件内。跨版收藏使用 `article_id`，当前版次内跳转可继续使用原来的 `id`。

新增栏目 `consumer`（消费科技）和 `life`（生活与服务）。按 `section` 分组并直接显示 `group`，生成目录时允许新栏目。每期可能有栏目缺席。早晚报最多分别有 20、13 条 `brief`，适合默认以标题和一句话摘要展示。

## 先获取数据

| 用途 | 仓库 | 分支 | 目录 |
| --- | --- | --- | --- |
| 线上数据 | Rito-492/Horizon | `digest-history` | `digests/` |
| 本地演示 | Rito-492/Horizon | `main` | `examples/digests/` |

[线上索引](https://raw.githubusercontent.com/Rito-492/Horizon/digest-history/digests/index.json) 和 [样例索引](https://github.com/Rito-492/Horizon/blob/main/examples/digests/index.json) 使用相同结构。演示数据只供开发，禁止作为线上资讯兜底。Horizon 本地运行后也可以从 `data/digests/` 读取。

博客的 `.github/workflows/deploy.yml` 已有独立博客内容拉取步骤。在 `npm run build` 之前增加一次公开仓库检出，保留现有博客内容步骤和每四小时一次的定时构建（北京时间 06:50、10:50、14:50、18:50、22:50 和次日 02:50）。博客还在北京时间 07:21、07:51、19:21、19:51 检查中文归档和线上页面。仅在目标版次已归档且页面落后时补构建，此时不允许用旧缓存替代当期数据。下面是建议片段，目录名可随博客实现调整。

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

将 `_horizon/` 和 `src/content/horizon/` 加入博客的 Git 忽略列表。整个目录应来自同一个提交，防止读取索引后遇到跨版本文件。无需给博客增加模型密钥、私有内容访问权限或外部写入权限。

## 数据约定 v1

归档根目录内的 `index.json` 包含 `schema_version: 1` 和 `entries`。每项包含 `date`、`language`、`path`。路径相对于归档根目录，例如 `2026/12/2026-12-15.zh.json`。新归档另有可选字段 `edition`，例如 `2026/12/2026-12-16-am.zh.json` 和 `2026/12/2026-12-16-pm.zh.json`。以日期、版次和语言为唯一键，重跑只替换同一期。索引按日期倒序，同日晚报优先，旧日报没有版次。先按语言过滤，再找最新一期。

下面的 TypeScript 类型描述磁盘数据。建议在博客的 `src/content.config.ts` 里用 Zod 做运行时校验，单独定义 `horizon` collection，使用 `glob` 的 `*/*/*.json` 模式跳过根索引。保留日期为字符串，避免浏览器跨时区显示偏移。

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
- `summary` 是主摘要，其余分析段落按顺序保存在 `sections`。内容来自外部资讯和模型，按文本插值渲染，避免 `set:html`。链接仅允许 HTTP(S)，空链接显示纯文本。
- `selected: 0` 是有效的空日报。没有采集到数据、没有密钥或执行失败时可能没有新文件，此时显示最新可用日期。栏目仅展示中文。
- 只读取索引中相对路径与日期、版次、语言匹配的文件。检查版本、文件内容和数量。归档下载或校验失败时，优先使用最近一次通过校验的缓存。没有可用缓存时停止新部署，保留上次成功的 Pages 内容。
- 本地生成使用 `uv run horizon --config data/config.github.json --hours 24`，会产生真实 API 用量。时区默认为 UTC，可在 `.env` 中设置 `HORIZON_TIMEZONE=Asia/Shanghai` 与工作流保持一致。技能的分阶段调用需要 `save_to_horizon_data: true` 才写入归档。

## 博客会话的工作范围

1. 阅读博客的 `AGENTS.md` 并检查工作区已有修改。沿用 Astro、原生 CSS 和现有布局，保留个人文章、评论与 RSS 的原有行为。
2. 导航栏增加 Horizon。规划 `/horizon/`、`/horizon/archive/`、`/horizon/YYYY-MM-DD/` 和独立的资讯 RSS。新归档使用 `/horizon/YYYY-MM-DD/am/` 和 `/horizon/YYYY-MM-DD/pm/`，仅展示中文简报。
3. 复用主题、三栏布局、目录、移动端筛选和阅读进度。优先实现日期导航、新闻卡片、分组、评分、来源与标签筛选、参考资料和原文跳转。
4. 用样例和真实归档分别验证，覆盖空日报、重复构建、缺少语言、暗色、窄屏和深链接。检查原有博客页面与订阅没有混入日报。
5. 先并行验证个人博客与 [原站](https://rito-492.github.io/Horizon/)。确认小写 `/horizon/` 路径和旧项目站点大写 `/Horizon/` 的实际解析，核对旧文章、`feed.xml` 与 `feed-zh.xml` 后再安排迁移。订阅兼容需保留有效 XML，不能仅靠 HTML 跳转。
