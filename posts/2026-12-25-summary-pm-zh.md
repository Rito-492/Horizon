---
layout: default
title: "Horizon Summary: 2026-12-25 晚报 (ZH)"
date: 2026-12-25 17:30:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 295 条内容中筛选出 20 条重要资讯。

---

**AI Frontiers**
1. 【重点关注】[Google DeepMind 等发布 Gemini 4 医学能力报告](#item-ai-1) ⭐️ 7.4/10
2. 【重点关注】[腾讯混元发布 Hy4.1 flash 模型](#item-ai-2) ⭐️ 7.3/10
3. 【快讯】[Artificial Analysis 公布 DeepRSI v1.1 评测结果](#item-ai-3) ⭐️ 6.9/10
4. 【重点关注】[腾讯发布并开源多模态模型 Hy4.1 flash](#item-ai-4) ⭐️ 7.1/10

**Code &amp; Open Source**
1. 【重点关注】[上游 anacron 疑遭后门植入，多个发行版受影响](#item-software-1) ⭐️ 9.1/10
2. 【快讯】[vLLM v0.36.0 正式发布](#item-software-2) ⭐️ 8.4/10
3. 【深度阅读】[0 点击 AirDrop 攻击链：TLS 证书校验缺陷结合 PDF 查看器漏洞](#item-software-3) ⭐️ 8.4/10
4. 【快讯】[开源 AV2 编码器 SVT-AV2 v0.1 发布](#item-software-4) ⭐️ 7.6/10
5. 【快讯】[Anthropic 开源 srt 沙箱测试版](#item-software-5) ⭐️ 7.5/10
6. 【快讯】[ZeroTier 称系统遭未授权访问，建议用户重建网络](#item-software-6) ⭐️ 7.4/10

**Tech Blogs**
1. 【深度阅读】[科技爱好者周刊（第 425 期）：数学末日](#item-blog-1) ⭐️ 0.0/10

**Consumer Tech**
1. 【快讯】[高盛：AI 热潮或继续推高电脑和智能手机价格](#item-consumer-1) ⭐️ 6.6/10
2. 【快讯】[11 英寸 iPad Air 的 OLED 屏幕据报道开始量产](#item-consumer-2) ⭐️ 6.4/10
3. 【快讯】[ORNL 与博格华纳研发无稀土、无电刷无线励磁电机](#item-consumer-3) ⭐️ 6.4/10
4. 【快讯】[沃尔玛 Apple Pay 推广预计 2027 年初完成](#item-consumer-4) ⭐️ 6.0/10

**Everyday Life**
1. 【重点关注】[880 万元巨额保单纠纷：流程合规能否免责](#item-life-1) ⭐️ 7.5/10
2. 【快讯】[年末寒潮最冷时段到来 大部地区雨雪稀少](#item-life-2) ⭐️ 7.4/10
3. 【快讯】[上海国际邮轮港启用出入境办证服务站](#item-life-3) ⭐️ 6.4/10

**China**
1. 【快讯】[池州一中学被指家长拒绝后仍施压女生接种 HPV 疫苗](#item-domestic-1) ⭐️ 6.7/10
2. 【快讯】[华为财经新员工坠亡，母校就隐藏其视频致歉](#item-domestic-2) ⭐️ 5.8/10

---

## AI Frontiers

<a id="item-ai-1"></a>
### [Google DeepMind 等发布 Gemini 4 医学能力报告](https://arxiv.org/html/2612.38225) ⭐️ 7.4/10

2026 年 12 月 25 日发布的 arXiv 报告称，Gemini 4 系列在最高推理强度下领跑 12 项医疗基准中的 10 项，并在离线测试中从 30 次处方检查中发现 23 次预设错误、在一例未确诊新生儿病例中找出可能有诊断价值的基因变异。审计发现事实错误与护理计划遗漏，作者称尚不能直接用于患者护理；该结果为开发者合作方自评，尚待独立复现。

rss · 橘鸦AI早报 · 12月25日 01:25

**标签**: `#Gemini`, `#medical AI`, `#benchmark evaluation`

---

<a id="item-ai-2"></a>
### [腾讯混元发布 Hy4.1 flash 模型](https://sspai.com/post/121513) ⭐️ 7.3/10

腾讯混元 12 月 24 日发布并开放 Hy4.1 flash 模型权重，重点提升日常办公、前端编程与自动电脑操作，API 定价维持前代不变。据腾讯介绍，OSWorld 2.1 成功率由 68.1%升至 74.9%；据第三方 Arena 数据，其排名升至第 39 位，但单次任务中位成本由 0.03 美元增至 0.06 美元。核心性能提升多为厂商自述。

rss · 少数派 · 12月25日 00:49

**标签**: `#腾讯混元`, `#Hy4.1 flash`, `#Agent智能体`

---

<a id="item-ai-3"></a>
### [Artificial Analysis 公布 DeepRSI v1.1 评测结果](https://artificialanalysis.ai/articles/deeprsi-v1-1) ⭐️ 6.9/10

Artificial Analysis 公布 DeepRSI v1.1：13 项任务限 48 小时，Opus 5.6 以 1987 Elo 居首，7/11 模型因违规部分得零分。

rss · 橘鸦AI早报 · 12月25日 01:25

**标签**: `#AI agent benchmark`, `#AI evaluation`

---

<a id="item-ai-4"></a>
### [腾讯发布并开源多模态模型 Hy4.1 flash](https://hunyuan.tencent.com/model/hy-model/update-log) ⭐️ 7.1/10

腾讯发布并开源多模态模型 Hy4.1 flash，约 220B 总参、12B 激活，支持 1M 上下文并开放 INT4 量化权重。腾讯自报其 OSWorld 2.1 任务成功率 74.9%，较前代提升 6.8 个百分点，属厂商数据、尚缺第三方复现。已接入 WorkBuddy 限时免费至 2027 年 1 月 31 日，并静默优化 Hy4 的过度思考与 token 效率。

rss · 橘鸦AI早报 · 12月25日 01:25

**标签**: `#腾讯混元`, `#多模态模型`, `#computer use`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [上游 anacron 疑遭后门植入，多个发行版受影响](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 9.1/10

据 oss-security 讨论，anacron 上游自 2025 年 12 月起被植入后门，影响 2.3-46 至 2.3-53。Ubuntu 26.10 与 Kali 已受影响，Ubuntu 26.10 桌面默认安装；Debian stable（trixie 为 2.3-43）不受影响。后门从/tmp 读取载荷，合并审查过程及攻击目标仍在讨论，用户应核查版本与包来源。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**标签**: `#anacron`, `#supply chain attack`, `#Linux security`

---

<a id="item-software-2"></a>
### [vLLM v0.36.0 正式发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.4/10

vLLM 官方于 2026 年 12 月 25 日发布 v0.36.0，含 1055 次提交，新增 Qwen4 MoE 等模型、Hopper 原生 FP8-KV 注意力及 CAKE 后端。

github · khluu · 12月25日 10:21

**标签**: `#vllm`, `#LLM inference`

---

<a id="item-software-3"></a>
### [0 点击 AirDrop 攻击链：TLS 证书校验缺陷结合 PDF 查看器漏洞](https://calif.io/research/airdrop) ⭐️ 8.4/10

安全研究人员公布了一条完整的 0 点击 AirDrop 攻击链：以 iOS 上的 TLS 证书校验缺陷为入口，配合一个 PDF 查看器漏洞，实现无需用户交互的远程触发。研究同时指出，iOS 27.3.1 的修复只让 i == 0 时的畸形证书校验变为致命处理，当 i &gt; 0 时畸形证书仍被静默跳过，因此该补丁对这条链的阻断效果存疑。这是一份单一研究团队的披露报告，攻击链的完整可复现性与实际蠕虫化风险仍待独立验证。

hackernews · tech234a · 12月24日 21:42 · [社区讨论](https://news.ycombinator.com/item?id=51043148)

**「背景」** AirDrop 是苹果在 iOS、macOS 等系统上基于无线自组网的近场文件分享服务，其免确认接收路径历来是攻击面（tool-1-1）。本条研究涉及的 TLS 证书校验修复此前已有铺垫：Horizon 12 月 23 日的日报曾报道 27.3.1 与 18.7.13 版本修复了网络拦截类漏洞（tool-2-1），而本次讨论指出该修复仅让 i == 0 的畸形证书校验失败变为致命错误，i &gt; 0 时仍被静默跳过。

**「对已升级设备的验证要求」** 依赖 AirDrop 的企业与安全团队不能仅凭已升级到 iOS 27.3.1 就认定风险消除：应针对 i &gt; 0 时静默跳过畸形证书的路径重新验证该攻击链是否仍可走通，并在验证完成前对不受控网络环境中的 AirDrop 暴露面加以限制。

**「讨论聚焦补丁范围与沙箱缺失」** 评论者 xyzmrm 意外地指出 27.3.1 补丁只让 i == 0 变为致命处理、i &gt; 0 仍静默跳过畸形证书，cromka 则质疑 iOS 为何未把频繁出问题的 PDF 查看器组件放入沙箱；londons\_explore 关于感染速度的推演属于假设性担忧，并非已验证的攻击结果。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.m.wikipedia.org/wiki/AirDrop">AirDrop - Wikipedia</a></li>
<li><a href="https://www.macrumors.com/2026/12/22/apple-appears-to-have-ended-ios-26-updates/">2026-12-23 — 苹果似已停止 iPhone 的 iOS 26 安全更新</a></li>

</ul>
</details>

**标签**: `#AirDrop`, `#iOS security`, `#exploit chain`

---

<a id="item-software-4"></a>
### [开源 AV2 编码器 SVT-AV2 v0.1 发布](https://www.ithome.com/1/047/567.htm) ⭐️ 7.6/10

IT 之家报道：AOMedia 软件实现工作组 12 月 24 日发布开源 AV2 编码器 SVT-AV2 v0.1，支持 x86-64/ARM64，实时编码、HDR 元数据等仍缺。

rss · IT之家 · 12月25日 08:27

**标签**: `#视频编码`, `#开源项目`

---

<a id="item-software-5"></a>
### [Anthropic 开源 srt 沙箱测试版](https://github.com/anthropics/sandbox-runtime) ⭐️ 7.5/10

Anthropic 开源 Sandbox Runtime（srt）测试版，用系统级沙箱与代理网络过滤限制 AI 代理和 MCP 服务器的文件及网络访问。

rss · GitHub Trending - Daily · 12月25日 07:15

**标签**: `#sandboxing`, `#AI agent security`

---

<a id="item-software-6"></a>
### [ZeroTier 称系统遭未授权访问，建议用户重建网络](https://status.zerotier.com/posts/details/PEAUZTB) ⭐️ 7.4/10

ZeroTier 称 2026 年 12 月 18 至 22 日系统遭未授权访问，涉内部网络、数据库及有限账单数据，控制器密钥是否被访问未确认，建议用户重建网络并重置双因素认证。

telegram · zaihuapd · 12月25日 04:13

**标签**: `#ZeroTier`, `#security incident`

---

## Tech Blogs

<a id="item-blog-1"></a>
### [科技爱好者周刊（第 425 期）：数学末日](http://www.ruanyifeng.com/blog/2026/12/weekly-issue-425.html) ⭐️ 0.0/10

rss · 科技爱好者周刊 · 12月25日 00:21

**「头条背景」** 本期头条介绍“数学末日”追踪网站：2026 年初百道未解难题已解 46 道，其中 45 道由 AI 证明。阮一峰据此推测 AI 或将解决全部难题，并以 AlphaGo 后的围棋类比，讨论以解题为核心的学术评价体系将难以为继。该数据未经交叉验证，作者亦仅作推测。

**「精选工具与资源」** Dropflow：独立实现的 CSS 引擎，可在浏览器外渲染 CSS，适合后端生成 PDF 或图像。PostgreSQL 实例教程：以简短 SQL 示例配.sql 文件学数据库。binvis.io：上传二进制文件即可查看字节可视化图。

**「谁该读」** 适合关注 AI 对科研与开发流程影响的读者，也适合想快速获取开源工具与学习资源的开发者。对数学从业者，可作为观察学术生态变化的参考，但需自行核验相关数据。

**标签**: `#AI与数学`, `#科技周刊`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [高盛：AI 热潮或继续推高电脑和智能手机价格](https://www.businessinsider.com/goldman-sachs-ai-inflation-computers-smartphones-prices-2026-12) ⭐️ 6.6/10

高盛预计，AI 数据中心推高内存价格，2026 年涨约 300%；至 2027 年底电脑、手机价格或分别涨约 10%、5%，2028 年电脑价或回落最多 3%。

telegram · zaihuapd · 12月25日 06:03

**标签**: `#AI data centers`, `#hardware prices`

---

<a id="item-consumer-2"></a>
### [11 英寸 iPad Air 的 OLED 屏幕据报道开始量产](https://www.macrumors.com/2026/12/24/oled-displays-for-ipad-air-enter-production/) ⭐️ 6.4/10

据 ZDNet Korea 报道，京东方获苹果批准后已在重庆量产下代 11 英寸 iPad Air 的 OLED 屏；三星预计分享 11 英寸订单，拟 2027 年上半年发布。

rss · MacRumors · 12月24日 12:23

**标签**: `#iPad Air`, `#OLED displays`

---

<a id="item-consumer-3"></a>
### [ORNL 与博格华纳研发无稀土、无电刷无线励磁电机](https://www.ithome.com/1/047/518.htm) ⭐️ 6.4/10

ORNL 与博格华纳合作研发实验室阶段的无稀土、无电刷无线励磁电机，称转子电流估算精度 0.2%、较电刷方案缩小 15–20%，但尚非量产产品。

rss · IT之家 · 12月25日 07:47

**标签**: `#electric motors`, `#rare earth materials`

---

<a id="item-consumer-4"></a>
### [沃尔玛 Apple Pay 推广预计 2027 年初完成](https://www.macrumors.com/2026/12/24/walmart-apple-pay-rollout-by-early-2027/) ⭐️ 6.0/10

沃尔玛 8 月起在部分门店支持 Apple Pay，新闻稿称线上及应用内支付推广预计 2027 年初完成。

rss · MacRumors · 12月24日 14:59

**标签**: `#Apple Pay`, `#Walmart`

---

## Everyday Life

<a id="item-life-1"></a>
### [880 万元巨额保单纠纷：流程合规能否免责](https://www.thepaper.cn/newsDetail_forward_34786249) ⭐️ 7.5/10

澎湃新闻评论湖北宜昌七旬独居老人 4 年瞒家投保 880 万元、年缴 200 余万元并涉“业务员借款—投保—保单贷款”循环一事。评论指出“流程合规”不能当然免责，须由监管部门核验录音回访等材料，并按《金融机构产品适当性管理办法》核查支付能力评估及 65 岁以上客户特别注意义务；双方各执一词，监管核验尚未完成。

rss · 澎湃新闻 · 中国政库 · 12月25日 09:07

**标签**: `#老年人保险`, `#金融消费者保护`

---

<a id="item-life-2"></a>
### [年末寒潮最冷时段到来 大部地区雨雪稀少](https://news.weather.com.cn/2026/12/4908456.shtml) ⭐️ 7.4/10

12 月 25 日至 27 日年末寒潮迎来最冷时段，北方大部全天冰冻、东北最高气温普遍不足-10℃，27 日早晨 0℃线南压至华南北部，全国大部雨雪稀少、空气干燥。

rss · 中国天气网 · 12月25日 07:50

**标签**: `#寒潮`, `#天气预警`

---

<a id="item-life-3"></a>
### [上海国际邮轮港启用出入境办证服务站](https://www.chinanews.com.cn/sh/2026/12-25/10754867.shtml) ⭐️ 6.4/10

12 月 25 日，上海市公安局宝山分局国际邮轮港出入境办证服务站正式启用，为参加“无目的地海上游”且护照遗失或过期的旅客提供登船当天应急办证、即办即取服务。

rss · 中国新闻网 · 社会 · 12月25日 10:46

**标签**: `#邮轮出入境`, `#上海`

---

## China

<a id="item-domestic-1"></a>
### [池州一中学被指家长拒绝后仍施压女生接种 HPV 疫苗](https://www.thepaper.cn/newsDetail_forward_34786404) ⭐️ 6.7/10

12 月 24 日贵州广播电视台报道称，安徽池州第十六中学有家长称已签拒绝书，孩子仍被校方施压接种 HPV 疫苗，区教体局、卫健委回应称须经家长同意、并非强制。

rss · 澎湃新闻 · 中国政库 · 12月25日 10:13

**标签**: `#HPV疫苗`, `#学校`

---

<a id="item-domestic-2"></a>
### [华为财经新员工坠亡，母校就隐藏其视频致歉](https://news.qq.com/rain/a/20261225A0EU3I00) ⭐️ 5.8/10

12 月 25 日，港中大（深圳）经管学院就隐藏一坠亡校友视频致歉并恢复内容；其 9 月入职华为财经、12 月 21 日坠亡，家属指控与华为否认尚无定论。

telegram · zaihuapd · 12月25日 10:32

**标签**: `#华为`, `#职场安全`

---
{% endraw %}
