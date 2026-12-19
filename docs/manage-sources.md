# 我的订阅源与维护指南

[查看现行配置](https://github.com/Rito-492/Horizon/blob/main/data/config.github.json) · [在线编辑](https://github.com/Rito-492/Horizon/edit/main/data/config.github.json) · [查看构建记录](https://github.com/Rito-492/Horizon/actions/workflows/deploy-docs.yml)

[线上订阅清单](https://rito-492.github.io/Horizon/subscriptions) 在每次 Pages 构建时从同一份 JSON 生成。启用表示参与采集，实际入选还受时间窗口、采集成功率、质量和配额影响。

<!-- subscriptions -->

## 重点订阅

| 来源 | 如何入选 | 预期位置 |
| --- | --- | --- |
| 科技爱好者周刊 | 正式刊期必选 | Tech Blogs · 深读 |
| HelloGitHub 月刊 | 正式刊期必选 | Code & Open Source · 重点 |
| Last Week in AI | 仍需通过质量线和去重，在同栏目优先分配名额 | 由内容决定 |
| Arch Linux News | 沿用原规则，仅手动干预公告优先 | Arch Alerts · 重点 |

前两项会核对官网地址、刊名、期号和正文。只处理采集窗口内的内容，按链接和刊期去重。正式刊期不受模型低分或排除标签影响，保留原始分数，仍占用当期的栏目与阅读名额。如果单篇摘要生成失败，保留原刊标题和链接。来源不可用、整批模型服务中断时无法保证刊登。

在 RSS 配置中，`edition_priority` 的 `weekly` 和 `monthly` 分别对应上表两种正式刊物的识别规则。其他来源要优先考虑可填 `preferred`。删除该字段即可恢复普通选稿。Arch 继续使用 `category: arch`。

## 直接在 GitHub 修改

1. 打开上面的在线编辑链接。只修改 `main` 分支的 `data/config.github.json`。想暂停一个源就把它的 `enabled` 改为 `false`。需要恢复时改回 `true`。永久移除就删除整个对象和多余的逗号。
2. 新增时先找到订阅地址。浏览器打开网站，查看网页源代码，搜索 `application/rss+xml` 或 `application/atom+xml`，复制对应的 `href`，相对地址需补全域名。打开后应有 RSS 的 `item` 或 Atom 的 `entry`、发布时间和原文链接。普通首页通常不能直接订阅。没有订阅的 GitHub 项目可以使用下面的 Releases 方式。
3. 在对应数组里复制一项修改。相邻对象之间要有逗号，数组最后一项后面不要加逗号。使用英文双引号，JSON 不支持注释。仓库和历史归档公开，勿写入私人订阅链接、令牌或密码。
4. 提交到 `main`，或将修改合并到 `main`。Actions 会校验配置并重新发布清单，已有日报保留。检查最新一次构建和清单。下一次定时生成使用新配置。手动点 Run workflow 会调用模型并可能替换当期内容，检查订阅源无需这一步。
5. 如果构建失败，查看红色步骤的日志。配置文件的 History 可以查看上一个版本，复制原来的配置再提交即可恢复。不要修改存放历史结果的 `digest-history` 分支。

## 添加示例

以下示例已在使用，复制后请改成新来源，避免重复。每段都是数组中的单个对象。

### 网站或博客

放入 `sources.rss`。

```json
{
  "name": "Julia Evans",
  "url": "https://jvns.ca/atom.xml",
  "enabled": true,
  "category": "engineering",
  "profile": "tech-blog"
}
```

- `name` 用于清单和日志，请保持唯一。`url` 填 RSS 或 Atom 地址。
- `profile` 指定评分与摘要策略。即时科技资讯、AI、开源项目选 `tech-news`，原创工程文章选 `tech-blog`，社会与国际报道选 `society`。混合来源可以写 `["tech-news", "society"]`，每条只选一种，会增加分类调用。
- `category` 是来源标签。早晚报按文章内容生成最终板块。保留标签 `arch` 只用于 Arch 官方干预公告，`weekly` 只用于阮一峰周刊。
- 高频源可加 `"candidate_limit": 8`，表示初筛后每期最多抽取 8 条交给模型。按发布时间分散抽样，不保证覆盖全部文章。正文截断且网站允许读取时可加 `"content_extractor": "trafilatura"`。它会在初筛前额外请求网页，适合长文。
- GitHub Trending 的条目没有单独日期，使用 `"use_feed_date": true` 允许回退到整张榜单的发布时间。普通文章不要开启，以免旧文反复出现。
- HelloGitHub 当前订阅月刊。新华社通过 Google News 限定新华网 `news.cn/politics/` 栏目获取，链接可能经中转，涵盖新华网转载内容。BBC World 提供国际补充。

### 官网栏目

少数派使用 [官方 RSS](https://sspai.com/feed) 并尝试提取正文。其他三个网站各有专用解析器，也放在 `sources.rss`。这些入口只适用于对应网站，新增普通 RSS 时请省略 `feed_format`。

| 入口 | feed_format | 取材范围 |
| --- | --- | --- |
| [中国天气网](https://news.weather.com.cn/) | china_weather | 国内天气与出行影响，优先有明确时间和地区的预警，最多入选 1 条 |
| [中国政府网](https://www.gov.cn/zhengce/zuixin/) | gov_policy | 最新政策，使用列表 JSON 和原文首次发布时间 |
| [中国政库](https://www.thepaper.cn/list_25462) | thepaper | 国内政策与公共事务 |

官网栏目从原文获取发布时间与正文，按最近 24 小时过滤。网站改版可能导致解析失败。用下面的检查命令区分本期无稿与请求、解析错误。

### GitHub

放入 `sources.github`。第一种只跟踪 Releases，第二种跟踪用户公开活动。

```json
{"type":"repo_releases","owner":"vllm-project","repo":"vllm","enabled":true,"profile":"tech-news"}
```

```json
{"type":"user_events","username":"karpathy","enabled":true,"profile":"tech-news"}
```

### Telegram、Hacker News 与 Reddit

公开频道放入 `sources.telegram.channels`，只填写用户名，去掉 @ 和网址。

```json
{"channel":"tnews365","enabled":true,"fetch_limit":12,"profile":"society"}
```

Hacker News 在 `sources.hackernews` 调整 `fetch_top_stories` 和 `min_score`。Reddit 在 `sources.reddit.subreddits` 复制现有对象并修改 `subreddit`。Telegram 和 Reddit 还需打开各自上层的 `enabled`。频道预览和社区接口可能限流。

## 本地检查与提交

在仓库根目录运行。前两条分别列出清单和校验配置，第三条联网抓取 RSS 和官网栏目，显示时间窗口内的条数。官网栏目会读取原文，普通 RSS 检查跳过可选的正文提取。这些命令都不会调用模型。0 条可能是近期没有更新，也可能是订阅过期或日期无法解析。

```bash
uv run --locked python scripts/subscriptions.py
uv run --locked python skills/horizon/scripts/horizon_ops.py validate_config --params '{"config_path":"data/config.github.json","check_env":false}'
uv run --locked python scripts/subscriptions.py --check-rss
```

测试其他来源可把下面的 `telegram` 替换为 `github`、`reddit` 或 `hackernews`。这里选的是采集器类型。

```bash
uv run --locked python skills/horizon/scripts/horizon_ops.py fetch_items --params '{"config_path":"data/config.github.json","hours":24,"sources":["telegram"]}'
```

如果你在本地的 main 分支编辑，确认差异后提交。

```bash
git diff -- data/config.github.json
git add data/config.github.json
git commit -m "Update Horizon subscriptions"
git push origin main
```

## 从配置到发布

1. [工作流](https://github.com/Rito-492/Horizon/blob/main/.github/workflows/deploy-docs.yml) 由 VPS 在北京时间 06:36 和 18:36 触发。实际时间受运行队列影响。它恢复归档，把配置复制为临时的 `data/config.json`，再运行 Horizon。日常维护只改 `data/config.github.json`。
   - VPS 在每期开始后的两小时内检查归档，缺报且没有任务在运行时补发，两次生成请求至少间隔 30 分钟。
   - 同一并发组内先恢复最新的 `digest-history`，再按日期、版次和语言检查索引、JSON 路径、数量与条目 ID。中文归档完整（含有效的空日报）就跳过。缺少中文才生成当期，归档损坏则报错，先检查 Actions 日志。
   - 手动运行默认也会去重。需要重做当期时勾选 `force`，保持 `replace_history` 关闭。后者会替换整个历史。博客另行检查发布状态，无需给 Horizon 配置博客的写权限。
2. [采集器](https://github.com/Rito-492/Horizon/tree/main/src/scrapers) 读取各来源近 24 小时内可见的文章。两次采集有重叠，订阅源自身只保留最近几十条时，较早的内容可能已被挤出。
3. [早晚报规则](https://github.com/Rito-492/Horizon/blob/main/src/processing/editions.py) 排除今天其他版次和昨天已刊登的链接、明显促销和游戏标题，限制高频源候选数。Arch 官方仅保留明确提及手动干预的公告。
4. [评分策略](https://github.com/Rito-492/Horizon/tree/main/profiles) 下的 `match.md` 负责选择策略，`analysis.md` 负责质量评分，`enrichment.md` 负责深读写作，`profile.json` 规定结构和可用工具。已有类型添加订阅只要修改 JSON。早晚报优先使用 `digest.edition_limits.thresholds` 中的栏目分数。没有设置时才回退到 `processing.profile_settings` 里的 `threshold`。
5. [主流程](https://github.com/Rito-492/Horizon/blob/main/src/orchestrator.py) 对合格文章做事件去重。模型也会比对今天其他版次和昨天的标题，跳过同一事件的重复报道，保留新进展、不同地区或时段的预警。判断不确定或事件去重失败时仍可能有重复。
6. [选稿规则](https://github.com/Rito-492/Horizon/blob/main/src/processing/editions.py) 控制栏目、来源和阅读层级。只输出中文，定时生成和手动补报使用模型，发布渠道仅为 GitHub Pages。

## 查看运行统计与评分缓存

在 [Horizon Daily Pages](https://github.com/Rito-492/Horizon/actions/workflows/deploy-docs.yml) 打开一次实际生成简报的运行，在 Summary 查看以下数据。仅发布页面或跳过已有版次时不会生成统计。

- 展开 **逐条选稿记录**，按来源或标题查找。重点订阅排在前面。可查看模型分类、分数，以及标题过滤、历史去重、分数不足、配额、摘要失败等结果。评分前已被过滤的条目显示“—”。模型分类与必选刊物的最终栏目可能不同。
- 记录从采集器返回条目开始。未抓到的文章需先检查下方的信息源健康状况。运行摘要在公开仓库中可见，包含截短的标题，不记录正文、评分解释原文或请求参数。逐条记录不写入简报归档和博客 API。
- 评分缓存显示命中次数和查询次数。命中一次可省去一次首轮评分请求。模型重试可能重复查询，自动分类、事件去重和摘要仍按当期执行。
- 分阶段查看采集、分类与评分、筛选与去重、摘要与扩展的耗时和模型返回的输入、输出 Token。统计不含独立的模型连通性测试。
- 采集条数是过滤前的数量。状态 `empty` 表示采集成功但没有新内容，`partial_failure` 表示部分失败，`failure` 表示本次采集失败。连续多期失败时可按上文方法检查对应来源。

早晚报默认复用 24 小时内的有效评分，包含未入选稿件。模型配置、处理规则或送给模型的文字发生变化时重新评分。命中不会延长有效期。有效期限制复用时间，Actions 中旧缓存文件的保留时间由 GitHub 管理。

评分结果和输入指纹使用由当前模型密钥派生的密钥加密，最多保留 500 条，不保存原始提示词和密钥。缓存独立于简报归档和 Pages。密钥更换、缓存损坏或不可用时正常重新评分。未指定模型地址、使用多服务商回退或没有密钥时不启用缓存。

如需临时关闭，在仓库 Settings → Secrets and variables → Actions → Variables 将 `HORIZON_SCORE_CACHE` 设为 `off`，删除变量即可恢复。手动勾选 `force` 或 `replace_history` 时自动绕过缓存。请勿用 `replace_history` 清理缓存，它会替换全部简报归档。

## 调整早晚报

在 `data/config.github.json` 下修改 `digest.edition_limits`。早报用 `am`，晚报用 `pm`。下表列出最低分和常规名额，合格稿不足时留空。

| 栏目 | 配置键 | 最低分 | 早报 | 晚报 |
| --- | --- | ---: | ---: | ---: |
| AI Frontiers | ai | 6.5 | 7 | 4 |
| Code & Open Source | software | 6 | 5 | 3 |
| Tech Blogs | blog | 7.5 | 3 | 2 |
| Consumer Tech | consumer | 5.5 | 5 | 4 |
| Everyday Life | life | 6 | 5 | 3 |
| China | domestic | 6 | 3 | 3 |
| World | world | 6.5 | 2 | 1 |

- `selection.am.sections` 和 `selection.pm.sections` 设置各栏目常规名额。缺少的栏目按 0 处理。China 栏目入选 2 条后才选第 1 条国际报道，达到 3 条后早报才可选第 2 条。Arch Alerts（手动干预公告）优先，占用当期总名额。
- `selection.am.extra_briefs` 和 `selection.pm.extra_briefs` 控制简讯补位。常规分配后还有简讯空位时，从已过线且去重的稿件中按分数补选。编程、生活、国内新闻每栏最多多选 1 条，仍受来源和当期总量限制。删除对应配置即可关闭补位。
- `selection.am.sources` 和 `selection.pm.sources` 设置来源上限，RSS 使用准确的订阅名称，其他来源用采集器类型。Hacker News 早晚各最多 5、4 条，IT之家每期最多 4 条。`per_blog` 按博客域名限制，早晚各最多 2、1 条。同一栏目内优先高分，多栏目按配额轮流选取。
- `am` 和 `pm` 下的 `deep`、`focus`、`brief` 三项之和决定当期总上限。建议保留 `digest.max_items` 为 `null`，避免提前截断。层级满额后只能缩短文章，不会为填满名额而扩写简讯。

| 阅读层级 | 早报 | 晚报 | 中文摘要目标 |
| --- | ---: | ---: | --- |
| 深读 deep | 3 | 2 | 200–400 字，背景等补充段落另计 |
| 重点 focus | 7 | 5 | 100–180 字 |
| 简讯 brief | 20 | 13 | 40–80 字 |

简讯每条最多 2 个标签，重点和深读每条最多 3 个。同一期忽略大小写合并同名标签，优先保留能筛选出多条内容的主题。

证据不足时允许更短。摘要超上限会使用原有的一次纠错机会，仍不合格就跳过该条，避免截断句子。可从 [最新一期](api/v1/latest.json) 的 `run` 对比各栏目分类、过线与尝试生成的数量，最终刊登以 `items` 为准。旧归档可能没有这些统计。
