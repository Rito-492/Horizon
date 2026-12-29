# 订阅与早晚报选稿

早报目标 25 条，晚报目标 15 条。当前回看 24 小时。Horizon 根据同一份阅读偏好选稿，必读刊物可以留在 Miniflux 直接阅读。

## 修改入口

| 想调整什么 | 在 GitHub 上编辑 | 改法 |
| --- | --- | --- |
| 订阅清单 | [data/sources.json](https://github.com/Rito-492/Horizon/edit/main/data/sources.json) | 增删来源，或用 `enabled` 开关暂停 |
| 关注和忽略的内容 | [data/preferences.md](https://github.com/Rito-492/Horizon/edit/main/data/preferences.md) | 用自然语言描述兴趣、判断依据和例外 |
| 每期数量、最低等级、时间窗口 | [data/config.github.json](https://github.com/Rito-492/Horizon/edit/main/data/config.github.json) | 改 `digest.morning_limit`、`evening_limit`、`minimum_grade` 或 `collection.time_window_hours` |

修改合并到 main 后，[Actions](https://github.com/Rito-492/Horizon/actions/workflows/deploy-docs.yml) 校验配置并更新清单，下一次生成使用新配置。无需手动重发已有版次。外部 VPS 每天北京时间 05:30、17:30 触发工作流。手动触发时按北京时间当天选版，17:30 前选早报，17:30 起选晚报。已有完整归档时默认跳过生成。

仓库和历史公开，偏好会发给模型，请勿填写密钥、私人订阅地址或敏感信息。

## 选稿方式

1. **采集与清洗**。合并同链接内容，排除空条目和今天其他版次、昨天已刊登的相同链接。没有独立链接的 RSS 条目按条目 ID 去重。普通 RSS 在时间窗口内不按数量抽样。社区采集器仍按上游列表取数据，Hacker News 看 Top 30，两个 Reddit 社区各看热门 10 条，票数下限均为 0。Telegram 两个公开频道各看最近 20 和 12 条。订阅端已移除的内容无法回溯。
2. **阅读与评级**。普通来源最多取 6000 字符正文，技术博客（`tech-blog`）最多取 12000 字符，长文取首、中、尾，并可附带社区讨论。每批最多 6 篇，逐篇缓存，批次中缺失或无效的评级单独重试。所有文章使用同一份偏好，按实际主题分入 AI、开发与开源、消费科技、生活、国内、国际六栏。专栏评论、技术博客和 Arch 公告也按内容判断。
3. **合并与排序**。达到最低等级的文章一起做跨来源、跨语言事件去重，并比较已刊标题。同一事实保留一条，其他报道可在参考资料中查看。同一事件的回应、致歉和例行调查进度合并，独立论证、原创调查、新决定和更正可单独入选。先按等级，同级参考模型推荐顺序和主题多样性，其余按发布时间从新到旧。同级重复主题最多让出两个位置，主题取首标签，无标签时取栏目。不设配额。每批最多比较 20 篇，同时参考前面批次的标题和摘要和历史标题。去重响应解析失败时缩小批次重试，重试仍失败则停止生成，保留已有版次。
4. **按空位生成摘要**。先按本期目标生成，某条摘要校验失败会尝试修正，仍失败则从剩余队列补位，直至满额或合格候选用尽。栏目、媒体、阅读层级和国内国际比例都没有配额。未发布稿件在下一期仍可被采集和选中。有采集结果但没有合格稿时发布空版。采集结果为空时不生成新版。全部采集失败、评级全部失败或摘要全部失败会报错。

| 等级 | 判断 | 阅读层级 | 中文摘要目标 |
| --- | --- | --- | --- |
| S | 错过会有明显损失，或需要采取行动 | deep | 150–300 字 |
| A | 重要消息、实用经验或独到洞见 | focus | 80–150 字 |
| B | 有明确事实，值得知道 | brief | 30–60 字 |
| C | 不相关、空洞、推广或证据不足 | 跳过 | — |

深度阅读展开后包含背景和影响分析，有实质性社区评论时还可附上讨论。只有入选的深读会按需检索历史简报和网页补充背景，引用的资料列入参考来源，历史摘要不能用作独立证据。150–300 字只针对主摘要。重点和简讯保留单段摘要。各段必须以完整句收尾，缺段、重复整段或缺少句末标点会触发一次修正，仍失败则补位。

最低等级默认 B，也可改为 A 或 S。只想多看某类内容时，先在偏好里写清楚什么值得读。例如「关注开源模型在消费级显卡上的部署经验，优先有实测显存和吞吐量的文章」。提高最低等级会减少可补位的文章。

## 订阅清单

<!-- subscriptions -->

### 添加来源

在 `sources.json` 顶层的 `rss` 数组里追加一个对象，替换名称和订阅地址。相邻对象之间用逗号，最后一个对象后不要加逗号。

```json
{
  "name": "示例博客",
  "url": "https://example.org/feed.xml",
  "enabled": true
}
```

- 名称保持唯一。使用 RSS 或 Atom 地址，普通首页通常不能直接订阅。正文过短且网站允许读取时，可加 `"content_extractor": "trafilatura"`。普通订阅省略 `feed_format`。GitHub Trending 使用 `use_feed_date` 回退到榜单日期。
- 已有的 `category` 和 `profile` 保留来源标签和归档兼容性，不直接决定等级。`tech-blog` 会提高正文采样上限。普通单次运行仍支持独立 Profile。
- GitHub 项目在 `github` 数组复制一项修改 `owner` 和 `repo`。Reddit 在 `reddit.subreddits` 修改。Telegram 在 `telegram.channels` 添加频道用户名，省略 @。社区和频道还要打开上层开关。
- 从官网栏目换到普通 RSS 时，同时更新 `name`、`url` 并删除旧的 `feed_format`。例如「澎湃新闻 · 要闻」使用 [全文 RSS](https://feed.quanwenrss.com/feed/thepaper-latest.xml)，保留 `thepaper` 会让采集器按官网栏目页解析 XML。橘鸦AI早报使用 `juya` 将一期 RSS 拆成多条新闻，需要保留。
- 36氪使用 `https://www.36kr.com/feed`，直接读取订阅正文或摘要。排查时检查响应类型和实际内容。裸域名曾返回 HTTP 200 和 HTML 页面，文章页也可能返回安全检测提示，开启网页提取会把这段提示当成正文。

## 检查选稿与补位

在一次生成任务的 Actions Summary 展开「逐条选稿记录」，查看每条的等级和处理结果。先检查采集器是否为空或报错，再看过线、去重、尝试生成及摘要失败数。比如尝试 27 条、失败 2 条、最终发布 25 条，说明补位成功。公开接口中对应 `run.attempted`、`run.failed` 和 `selected`。

工作流默认复用评级缓存，有效期 24 小时，最多 500 条，包含未入选内容。偏好、模型配置或输入变化后重新评级。事件去重和摘要每期重新执行。仓库变量 `HORIZON_SCORE_CACHE=off` 可关闭缓存。运行时需要缓存路径、模型 API 密钥和明确的 `base_url`，使用提供商链或 Azure 端点环境变量时禁用。

手动运行时 `force` 会重做当期，`replace_history` 会替换全部历史。两者都会跳过缓存的读取和写入。重发某一期只选 `force`。

## 如何分析生成耗时

[2026-12-28 晚报强制重跑](https://github.com/Rito-492/Horizon/actions/runs/52320912406) 从触发到部署完成共 20 分 14 秒，含启动前等待约 72 秒。生成命令用时 18 分 11 秒，Jekyll 构建约 2.6 秒。以下按日志时间取整，Token 统计不含模型预检。

| 生成阶段 | 处理量 | 耗时 | Token |
| --- | --- | ---: | ---: |
| 采集与清洗 | 310 条，留下 267 条候选 | 约 16 秒 | 0 |
| 评级 | 267 条中 144 条达标 | 11 分 50 秒 | 261,673 |
| 事件去重 | 144 条合并为 115 条 | 4 分 40 秒 | 80,538 |
| 摘要与输出 | 发布 15 条 | 1 分 26 秒 | 56,323 |

评级和去重占本次生成时间约 91%。这次运行时评级并发为 5，去重并发为 3。当前配置将 `ai.analysis_concurrency` 提至 8，去重并发取该值和 `src/ai/edition_dedup.py` 中 `MAX_CONCURRENCY`（4）的较小值。摘要并发保持 5。

按这期的候选量估算，假设每批耗时相同，45 批评级可从 9 轮降至 6 轮，8 批去重可从 3 轮降至 2 轮。后面的去重批次需要比较更多上下文，实际耗时以运行记录为准。

修改并发会让旧评级缓存失效。对比至少两次连续的常规生成，在 Actions Summary 的「Horizon 运行统计」中核对候选量、评分缓存命中率、分阶段耗时和 Token。在日志中检查 HTTP 429、评级重试和去重拆批。每次模型请求默认最多输出 8192 Token，只有反复出现输出截断时才考虑提高对应阶段的上限。

## 本地检查

下列命令在项目根目录执行。前两条离线，第三条联网检查 RSS 和官网栏目，均不调用模型。

```bash
uv run --locked python scripts/subscriptions.py
uv run --locked python skills/horizon/scripts/horizon_ops.py validate_config --params '{"config_path":"data/config.github.json","check_env":false}'
uv run --locked python scripts/subscriptions.py --check-rss
```

本地复制配置时保留三个文件在同一目录。工作流将 `config.github.json` 复制为 `data/config.json`，同目录加载 `sources.json` 和 `preferences.md`。使用内嵌 sources 对象的其他配置仍可直接加载。
