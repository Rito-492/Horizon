# 我的订阅源与维护指南

[查看现行配置](https://github.com/Rito-492/Horizon/blob/main/data/config.github.json) · [在线编辑](https://github.com/Rito-492/Horizon/edit/main/data/config.github.json) · [查看构建记录](https://github.com/Rito-492/Horizon/actions/workflows/deploy-docs.yml)

[线上订阅清单](https://rito-492.github.io/Horizon/subscriptions) 在每次 Pages 构建时从同一份 JSON 生成。启用表示参与采集，实际入选还受时间窗口、采集成功率、质量和配额影响。

<!-- subscriptions -->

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

在仓库根目录运行。前两条分别列出清单和校验配置，第三条联网抓取 RSS，显示时间窗口内的条数，不下载文章正文。这些命令都不会调用模型。0 条可能是近期没有更新，也可能是订阅过期或日期无法解析。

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

1. [工作流](https://github.com/Rito-492/Horizon/blob/main/.github/workflows/deploy-docs.yml) 在北京时间 06:36 和 18:36 计划启动。实际时间受运行队列影响。它恢复归档，把配置复制为临时的 `data/config.json`，再运行 Horizon。日常维护只改 `data/config.github.json`。
   - 北京时间 07:06、19:06 各安排一次补发。07:36、19:36 只检查，仍缺报则工作流失败。定时任务可能延迟或漏跑。过了当前版次窗口就跳过，避免跨日或跨版次误发。
   - 同一并发组内先恢复最新的 `digest-history`，再按日期、版次和语言检查索引、JSON 路径、数量与条目 ID。中文归档完整（含有效的空日报）就跳过。仅缺英文不会重跑，缺少中文才生成当期，归档损坏则报错，先检查 Actions 日志。
   - 手动运行默认也会去重。需要重做当期时勾选 `force`，保持 `replace_history` 关闭。后者会替换整个历史。博客另行检查发布状态，无需给 Horizon 配置博客的写权限。
2. [采集器](https://github.com/Rito-492/Horizon/tree/main/src/scrapers) 读取各来源近 24 小时内可见的文章。两次采集有重叠，订阅源自身只保留最近几十条时，较早的内容可能已被挤出。
3. [早晚报规则](https://github.com/Rito-492/Horizon/blob/main/src/processing/editions.py) 排除今天其他版次和昨天已刊登的链接、明显促销和游戏标题，限制高频源候选数。Arch 官方仅保留明确提及手动干预的公告。
4. [评分策略](https://github.com/Rito-492/Horizon/tree/main/profiles) 下的 `match.md` 负责选择策略，`analysis.md` 负责质量评分，`enrichment.md` 负责深读写作，`profile.json` 规定结构和可用工具。已有类型添加订阅只要修改 JSON。要调整录取分数，改 `processing.profile_settings` 中对应的 `threshold`。
5. [主流程](https://github.com/Rito-492/Horizon/blob/main/src/orchestrator.py) 在当期合格文章中进行 AI 事件去重，按分数和配额选稿。跨期按链接去重，不同链接的同一事件仍可能再次出现。每期社会新闻最多 3 条，至少有 2 条合格国内报道才加入最多 1 条国际报道。
6. 在 `data/config.github.json` 的 `digest.edition_limits` 修改各期的 `deep`、`focus`、`brief`。三者之和就是当期上限。早报最多 5、10、15 条，晚报最多 3、7、10 条，全天合计最多 50 条。只允许缩短阅读层级，不为凑数扩写。保留 `digest.max_items: null`，避免在分级前额外截断。只生成中文简报，保留历史英文归档，归档中的 `am` 和 `pm` 分别代表早报和晚报。定时触发和手动运行才调用模型，发布渠道仅为 GitHub Pages。
