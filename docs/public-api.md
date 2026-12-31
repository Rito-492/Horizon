# Horizon 静态数据 API v1

[读取最新一期](api/v1/latest.json) · [版本清单](api/v1/manifest.json) · [版次 JSON Schema](api/v1/edition.schema.json) · [TypeScript 类型](assets/horizon-api.d.ts)

根地址是 `https://rito-492.github.io/Horizon/api/v1/`。使用 HTTP GET 读取公开中文数据，无需模型密钥。每次发布从同一份已索引归档构建。博客仍可在构建时直接检出 [digest-history](https://github.com/Rito-492/Horizon/tree/digest-history/digests)，接入细节见 [Astro 文档](astro-integration.md)。

| 相对路径 | 用途 |
| --- | --- |
| [manifest.json](api/v1/manifest.json) | 检测整站内容变化、列出搜索月份和主要文件的 SHA-256 |
| [latest.json](api/v1/latest.json) | 最新版次，初次部署无归档时为 null |
| [digests/index.json](api/v1/digests/index.json) | 从新到旧的版次、路径和校验值。path 相对 API 根目录 |
| `articles/{article_id}.json` | 最新文章版本及历史出现记录。按 edition_id 和原始 id 可找回当期内容 |
| `search/YYYY-MM.json` | 按简报月份分片的标题、摘要和标签，适合前端按需下载搜索 |
| [stats.json](api/v1/stats.json) | 版次数、出现次数、独立文章数和阅读分级计数 |
| [categories.json](api/v1/categories.json) · [tags.json](api/v1/tags.json) · [sources.json](api/v1/sources.json) | 按板块、标签和原文链接主机名汇总的出现次数 |

## 在 Astro 构建时读取

下面的片段从同一清单取得一期，并校验下载文件的原始字节。前端使用文本插值显示外部内容，避免把摘要作为 HTML 注入。生产构建建议同时校验 JSON Schema，失败时保留上一次成功的数据。

```ts
import { createHash } from 'node:crypto'
import type { DigestIndex, Edition } from './horizon-api'

const base = new URL('https://rito-492.github.io/Horizon/api/v1/')
const response = await fetch(new URL('digests/index.json', base))
if (!response.ok) throw new Error('Index unavailable')
const index: DigestIndex = await response.json()
const entry = index.entries[0]
if (!entry) throw new Error('No published editions')
const url = new URL(entry.path, base)
if (!url.href.startsWith(base.href)) throw new Error('Unexpected path')
const file = await fetch(url)
if (!file.ok) throw new Error('Edition unavailable')
const bytes = Buffer.from(await file.arrayBuffer())
if (createHash('sha256').update(bytes).digest('hex') !== entry.sha256)
  throw new Error('Archive changed during download')
const edition: Edition = JSON.parse(bytes.toString('utf8'))
```

## 稳定链接和统计口径

- `article_id` 是原文链接规范化后的摘要标识。去掉常见跟踪参数、锚点和末尾斜杠，保留有业务含义的查询参数。修改评分策略、标题或顺序不会改变有链接文章的标识。无链接时回退到旧 id。不同网址报道的同一事件仍可能拥有不同标识。
- `edition_id` 使用北京日期和 am 或 pm，旧日报仅有日期。版内的 `id` 与博客旧归档一致。`revision` 标记标题、摘要、段落或引用的变化。标识用于匹配，文件完整性使用完整 SHA-256 校验。
- `source_type` 是采集渠道，`source` 可能是提交者、频道或订阅名，`source_id` 取原文链接主机名。中转链接可能指向聚合服务。缺少链接时使用采集类型。发布次数不能代表某个源的可用率。
- 个人早晚报的 S、A、B 通过 `reading` 的 deep、focus、brief 表示，`score` 保留为 `null`。历史归档不重算。摘要失败时补位，`run.attempted` 可以超过本期目标，`selected = run.attempted - run.failed`。
- `section` 用于主题分组，`reading` 对应 deep、focus、brief。旧数据可为空。新深读的主摘要放在 `summary`，背景、影响和可选的社区讨论放在 `sections`。旧深读可能只有摘要或只有分段，缺少摘要时卡片可显示首段。`total` 是去重前采集总数，`selected` 等于最终发布数量。
- 新版次的 `run` 包含初筛候选、分析失败、达标、去重后、送入生成和生成失败的数量。采用按需去重后，`passed` 仍统计所有达标稿件，`deduplicated` 仅统计实际送入去重后留下的稿件，差值包含未进入去重的候选。三个按板块统计的字段分别记录分类后、达到最低阅读等级后和送入生成时的数量。`collectors` 只记录采集器级别的状态和条数。旧版次缺少这些数据时返回 null。
- 本地可用 `uv run --locked python -m src.storage.public_api data/digests /tmp/horizon-api-v1` 生成文件。输出目录需为空，防止旧文章残留。已有样例可将输入目录改为 `examples/digests`。该操作不联网调用模型。
