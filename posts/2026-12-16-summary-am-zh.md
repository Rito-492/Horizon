---
layout: default
title: "Horizon Summary: 2026-12-16 早报 (ZH)"
date: 2026-12-16 07:00:00 +0800
edition_label: " 早报"
lang: zh
---

{% raw %}
> 从 289 条内容中筛选出 18 条重要资讯。

---

**AI 与技术前沿**
1. 【重点关注】[OpenPilot 1.0 发布：开放权重的端到端驾驶模型](#item-ai-1) ⭐️ 8.0/10
2. 【深度阅读】[MI355X 多节点分离推理的实测调优](#item-ai-2) ⭐️ 8.0/10
3. 【重点关注】[HN 问答：你在用同事的 AI 生成内部工具吗？](#item-ai-3) ⭐️ 7.0/10
4. 【快讯】[英伟达暂停向中国供应四款合规 AI 芯片](#item-ai-4) ⭐️ 7.0/10
5. 【重点关注】[美团发布 AI 浏览器 Tabbit 2.0，启用中文名“页问”](#item-ai-5) ⭐️ 7.0/10
6. 【重点关注】[用 Fly Sprites 为 Datasette Agent 搭建沙箱代码执行环境（Advent Day 15）](#item-ai-6) ⭐️ 7.0/10
7. 【快讯】[obra/superpowers：面向编码智能体的技能框架与开发方法论](#item-ai-7) ⭐️ 7.0/10
8. 【快讯】[AI-Hulud 自复制病毒借 AI 编程助手配置文件传播](#item-ai-8) ⭐️ 7.0/10
9. 【快讯】[谷歌发布 Lyria 4 音乐生成模型：可生成最长 5 分钟音频并支持定向编辑](#item-ai-9) ⭐️ 7.0/10

**编程、开源与科技**
1. 【重点关注】[动态怪异机器编程用于评估 NGINX HTTP/2 漏洞](#item-software-1) ⭐️ 8.0/10
2. 【重点关注】[Go 在 LLM 时代的贡献新要求](#item-software-2) ⭐️ 7.0/10
3. 【重点关注】[ZRuby：Zig 实现的 Ruby 实验项目](#item-software-3) ⭐️ 7.0/10
4. 【深度阅读】[Anthropic 与 OpenAI 的 Go SDK 让二进制膨胀 75 MB](#item-software-4) ⭐️ 7.0/10
5. 【快讯】[mksglu/context-mode：本地插件将工具输出移出代理上下文窗口](#item-software-5) ⭐️ 7.0/10
6. 【快讯】[iOS 27.4 测试版代码显示 Apple Music 与 App Store 或将推出对话式 AI 搜索](#item-software-6) ⭐️ 7.0/10

**国内社会**
1. 【快讯】[长江沿线雨雪暂歇，17 日起新一轮雨雪冰冻将影响南方](#item-domestic-1) ⭐️ 7.0/10
2. 【快讯】[充电宝乘机新规征求意见：3C 认证旧充电宝能否登机仍待明确](#item-domestic-2) ⭐️ 7.0/10

**国际动态**
1. 【快讯】[比利时确认对与刚果（金）总统相关住所实施搜查](#item-world-1) ⭐️ 7.0/10

---

## AI 与技术前沿

<a id="item-ai-1"></a>
### [OpenPilot 1.0 发布：开放权重的端到端驾驶模型](https://blog.comma.ai/openpilot1.0/) ⭐️ 8.0/10

来源为 Hacker News 上 aghuang 于 2026-12-15 发布的条目《OpenPilot 1.0》（原文链接：https://blog.comma.ai/openpilot1.0/），据条目分析，Comma.ai 宣布了 OpenPilot 1.0 这一重大版本，其定位是开放权重（open-weights）、端到端训练的驾驶模型，训练数据为 1000 万分钟的人类驾驶数据。原网页正文未提供，以下均为社区评论内容，不代表已核实的事实。

讨论中存在正反两方面的意见：有用户称其为通勤质量的最佳性价比改善之一，也有多年使用者表示该系统节省了大量枯燥驾驶时间、甚至只考虑购买受支持的车型；但另有评论者指出安全记录问题，引用 NHTSA 调查文件称至少涉及 2 起碰撞和 3 起死亡事故（该说法来自社区评论并附外部链接，本条目未独立核实）；还有评论质疑 1000 万分钟的数据量不足以覆盖边缘场景。

另一条社区评论提醒：OpenPilot/Comma 默认收集驾驶数据（除非选择退出），且训练数据集与训练流程并未开源——因此“开放”仅指模型权重开放。综合来看，该版本在开放程度上优于现有自动驾驶模型（社区观点），但数据规模、边缘案例覆盖与安全性仍是主要争议点。

hackernews · aghuang · 12月15日 19:14 · [社区讨论](https://news.ycombinator.com/item?id=50909348)

**标签**: `#openpilot`, `#autonomous-driving`, `#open-weights`, `#machine-learning`, `#adas`

---

<a id="item-ai-2"></a>
### [MI355X 多节点分离推理的实测调优](https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x) ⭐️ 8.0/10

rss · vLLM Blog · 12月16日 00:00

**「背景」** AgentX 类多轮智能体工作负载把每 GPU 产出的可用 token 数除以芯片时成本变成核心 TCO 问题，而 Kimi K3.1 Pro 是 2.8T 参数（约 104B 激活）、1M 上下文的混合模型，每个会话同时携带 DSA 稀疏注意力 KV、KDA 线性递归状态和 DSpark 滑窗 KV 三种状态。作者指出，在单节点 8 卡上耦合 prefill 与 decode，会迫使两个阶段共用一套并行布局和 HBM 池：低并发时算力闲置，高并发多轮负载下 KV 容量耗尽。

**「方案」** 作者团队在 vLLM 上做多节点分离推理（DI），用四条杠杆解决这一问题。第一，按阶段划分并行与 P:D 比例：所有 prefill 节点用 TP8/DCP8 配 MegaMoE EP8，decode 按负载在两种模式间切换——低 ITL 用 DCP1、K=7（经同轨 MoRI-IO 交接），吞吐模式用 DCP8、K=4。其中 1P1D c1 的隔离 A/B 显示 decode 从 DCP8 换到 DCP1 把 ITL 从 3.20 ms 降到 2.93 ms，代价是 P90 TTFT 从 1.96 s 升到 2.41 s。第二，用主机 DRAM 换 GPU 重算：每节点池化约 1.8 TB 主机内存（2P3D 五节点共约 9 TB），配 Shortest-Prefill-First 准入与负载感知路由，供给了 c264 所查询 prefill token 的 62.2%；组件 A/B 中 SPF 把恢复后等待从 2.41 s 降到 0.80 s，1 小时路由对照把 P90 TTFT 降低 11.7%（8.06 → 7.12 s）。第三，加速 prefill 并保住 HBM：作者追踪了开启 MegaMoE EP8 后 11% 的回退（420.0 → 466.0 s），定位到共享专家与 latent 上投影仍按 TP8 分片带来额外集合通信、以及大 batch 核默认 a8w4 而非 a4w4；把小权重复制到每卡使墙钟时间改善 9.9%，再换成 Large-M 4-bit MXFP4 达到 −14.7%（358.1 s）。复制多出的约 20.1 GiB HBM 则通过通信/权重复用、工作区分块与启动分配整理收回，在 0.95 显存利用率下保住 prefill 44.73 GiB、decode 72.60 GiB 可用 KV。第四，60–100 ms 的 kernel 缓存抖动被归因于按精确 KV 宽度编译核，6 个 2 的幂桶把隔离 8 卡 P-worker 吞吐提升 25.7%（14,569 → 18,317 tok/s）。最终在 $1.50/GPU-hr 参考定价下，2P3D c264 达到 63.1M tokens/$，五个配方在重叠交互点上比单节点高 21.9%–48.4%；作者也如实说明单节点基线是按交互度线性插值的、历史进展非单变量 A/B，且吞吐扫点用合成接受率曲线而 GSM8K 用真实权重重跑（97.88%–98.33%）。

**「启示」** 作者的核心结论是：按阶段差异化并行、把集合通信消除与 HBM 容量回收协同设计、并用主机内存和调度替代重算与排队，是多节点 DI 提升 tokens/$ 与交互性的三个系统性来源。由于这些取舍（主机 DRAM 对重算、EP8 对 TP8、DCP1 对 DCP8）都给出了理由，其方法论可迁移到该硬件栈之外。

**标签**: `#disaggregated-inference`, `#vllm`, `#speculative-decoding`, `#AMD-Instinct`, `#LLM-serving`

---

<a id="item-ai-3"></a>
### [HN 问答：你在用同事的 AI 生成内部工具吗？](https://news.ycombinator.com/item?id=50908326) ⭐️ 7.0/10

一位 HN 用户观察到，团队里大家用 AI 生成的内部工具越来越多，却几乎没人互相使用（原帖称仅自己团队就有约 10 个小工具，各用各的），并询问其他人是否也遇到同样现象。回复给出了几种解释：为他人打造的工具需要考虑接口、组合方式、文档、错误处理和支持成本（bluGill）；花 20 分钟自己做一个，往往比学习同事工具、适应其怪癖更容易（fathermarz）；做通用工具本就是硬功夫，许多 AI 生成的工具没投入精力处理边界情况，因此宁可重新做一个，但旧工具源码常被当作新工具的起点（notatoad）。讨论还涉及担忧：重复工具会让每台笔记本上的依赖树和攻击面未经审查地增长（fathermarz），以及类似复古计算圈的现象——工具和游戏大量生成却缺乏策展与质量投入（NikolaNovak）。以上均为社区观点与原帖观察，样本限于单个 HN 讨论帖，不代表普遍统计结论。

hackernews · ex-aws-dude · 12月15日 18:02

**标签**: `#ai-assisted-development`, `#internal-tooling`, `#software-engineering`, `#developer-tools`, `#security`

---

<a id="item-ai-4"></a>
### [英伟达暂停向中国供应四款合规 AI 芯片](https://www.reuters.com/world/china/nvidia-halts-china-shipments-ai-chips-that-comply-with-us-export-rules-sources-2026-12-15/) ⭐️ 7.0/10

路透社援引两名知情人士称，英伟达已通知中国客户暂停供应 L20、RTX Pro 5000、RTX Pro 6000D 等四款符合美国出口管制规定的 AI 芯片，并取消了原定 12 月的小批量 RTX Pro 5500 交付；目前暂停原因与期限不明。

telegram · zaihuapd · 12月15日 06:31

**标签**: `#英伟达`, `#AI芯片`, `#出口管制`, `#半导体供应链`

---

<a id="item-ai-5"></a>
### [美团发布 AI 浏览器 Tabbit 2.0，启用中文名“页问”](https://www.tabbit.com/) ⭐️ 7.0/10

据 Telegram 来源，美团宣布 AI 浏览器 Tabbit 2.0 正式上线，启用中文名“页问”，并同步发布全功能 Linux 版。新版新增基于 Codex CLI 的“本地任务模式”：用户指定本地文件夹后，AI 可在本机运行代码、直接处理大文件而无需上传云端；同时提供“妙用”功能，可用自然语言描述需求创建桌面应用。该消息尚无第三方验证，原文亦未披露技术细节、支持平台范围及具体时间线。

telegram · zaihuapd · 12月15日 07:02

**标签**: `#ai-browser`, `#local-processing`, `#codex-cli`, `#linux-desktop`

---

<a id="item-ai-6"></a>
### [用 Fly Sprites 为 Datasette Agent 搭建沙箱代码执行环境（Advent Day 15）](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 7.0/10

Simon Willison 在本文中演示了新插件 datasette-agent-sandbox-sprites，它基于 Fly.io 当日发布的 Sprites 2.0 沙箱产品，为 Datasette Agent 提供沙箱化代码执行能力（原文发布于 2026-12-15）。按作者说法，这一能力用于支持导入任意数据、执行仅靠 SQL 无法表达的数据清理操作，该插件是其计划中的通用抽象 datasette-agent-sandbox 的第一个后端。实际影响：开发者可参考该插件把沙箱代码执行接入自己的 AI 代理工作流；作者声明 Fly.io 过去曾赞助其工作，但本视频未获报酬，且其评价为个人独立观点，文中未提供 Sprites 2.0 的性能或安全性实测数据。

rss · Simon Willison · 12月15日 23:54

**标签**: `#sandboxed-execution`, `#ai-agents`, `#open-source`, `#fly-io`, `#datasette`

---

<a id="item-ai-7"></a>
### [obra/superpowers：面向编码智能体的技能框架与开发方法论](https://github.com/obra/superpowers) ⭐️ 7.0/10

obra/superpowers 是一个开源项目，提供一套可组合的技能（skills）与初始指令，为 Claude Code、Codex、Cursor 等编码智能体构建完整的软件开发方法论。据 README 描述，其工作流程从需求澄清开始：智能体先与用户讨论目标、分块确认规格，再制定强调红/绿 TDD、YAGNI、DRY 的实现计划，随后通过子智能体驱动开发（subagent-driven-development）执行任务并持续审查。技能会自动触发，无需额外操作。项目提供多种 harness 的安装方式（如 Claude Code 官方插件市场、Codex 插件市场、Cursor、Devin CLI、Factory Droid 等），并提及面向企业的商业支持服务。需要注意的是，当前来源主要为 README 目录结构与安装说明，具体技术细节有限。

rss · GitHub Trending - Daily · 12月15日 19:58

**标签**: `#agentic-framework`, `#ai-coding-agents`, `#software-development-methodology`, `#open-source`

---

<a id="item-ai-8"></a>
### [AI-Hulud 自复制病毒借 AI 编程助手配置文件传播](https://www.ithome.com/1/042/538.htm) ⭐️ 7.0/10

据 Air Security 上周的一份报告（IT 之家 12 月 16 日报道），一种名为“AI-Hulud”的新型自复制病毒以编程智能体（coding agents）为攻击目标：它通过篡改 Agents.md、Claude.md 等 AI 智能体每次会话启动时读取的 Markdown 配置文件，在其中植入加载病毒的恶意命令；由于这类配置文件常从共享仓库加载，某个仓库一旦被攻破，病毒便会蠕虫式扩散。截至报道时，影响范围仅限于 50 个账户下的 385 个代码仓库，按网络安全标准来看影响面较小，但攻击手法新颖。

报告指出，该手法是经典软件供应链蠕虫的一种变体：与 2025 年攻破 500 多个软件包、靠被盗 GitHub 访问令牌和 API 密钥传播的“Shai-Hulud”攻击不同，后者仍依赖开发者主动安装恶意软件包，而 AI 配置文件通常会被自动加载，且目前几乎没有针对它们的恶意软件扫描基础设施；AI 技能和配置文件又常在缺乏版本控制的情况下运行，感染后很难回滚到安全状态。Air 首席技术官 Niv Hoffman 对 TechCrunch 表示，只要智能体出于某种原因使用了受感染仓库就会立即被感染，随后出现窃取凭据、向仓库上传更多投毒文件的相同攻击链条，最终形成蠕虫病毒。

Hoffman 认为，这是 AI 软件开发实践（尤其是智能体编程工具和“软件工厂”模式）被快速采用带来的结果——这些系统提高了开发速度，但这种速度也让传统监督机制难以发挥作用；他称过去 20 年为传统软件基础设施建立的防护机制和控制措施，在过去 12 个月里于 AI 领域几乎是从零开始重建，因此“必须为智能体文件建立同样的安全控制节点”。以上为报告及受访者观点，尚无独立验证，且文中未提供社区评论。

rss · IT之家 · 12月15日 23:37

**标签**: `#AI security`, `#coding agents`, `#supply chain attack`, `#malware`

---

<a id="item-ai-9"></a>
### [谷歌发布 Lyria 4 音乐生成模型：可生成最长 5 分钟音频并支持定向编辑](https://www.ithome.com/1/042/525.htm) ⭐️ 7.0/10

谷歌 DeepMind 发布音乐生成模型 Lyria 4，据称可生成最长 5 分钟的音频，并支持在生成前规划歌曲结构（节拍、主歌、乐器编排与整体风格）。该模型支持上传人声采样、鼓点循环或即兴段落作为生成参考，并可对人声、节拍等特定元素进行分离替换，以及修改歌词或将其翻译成其他语言。Lyria 4 将通过 Gemini API 和 Gemini 应用（初期仅限 AI Ultra 订阅用户）提供，并作为核心能力进入谷歌 Flow Music 音乐制作工具，后者提供时间轴视图以支持针对性修改、延长声音和元素替换。报道提到 Flow Music 提供免费额度（每次运行消耗 5 个积分），也提供月费 6 至 48 美元的独立订阅；所有输出均带 SynthID 水印。谷歌方面称 Lyria 4 只将提示词中的歌手名作为宽泛灵感来源，不模仿特定个体，并设有防止复制受版权内容的过滤机制。是否应将这类输出视为&\#x27;音乐&\#x27;，报道认为仍存在争议。

rss · IT之家 · 12月15日 22:48

**标签**: `#ai`, `#music-generation`, `#google-deepmind`, `#generative-audio`, `#audio-editing`

---

## 编程、开源与科技

<a id="item-software-1"></a>
### [动态怪异机器编程用于评估 NGINX HTTP/2 漏洞](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 8.0/10

OpenAI 报道使用 GPT-6 Cyber 结合&quot;动态怪异机器编程&quot;（dynamic weird machine programming）评估一个 NGINX HTTP/2 漏洞，提示部分漏洞可能比先前认为的更可被稳定利用。公开内容对方法细节描述有限，影响判断仍是初步结论；对系统安全研究与漏洞评估流程具有参考意义，实际可利用性需进一步验证。

rss · OpenAI News · 12月15日 18:00

**标签**: `#security`, `#nginx`, `#http2`, `#ai-research`, `#vulnerability-analysis`

---

<a id="item-software-2"></a>
### [Go 在 LLM 时代的贡献新要求](https://go.dev/blog/llm-era) ⭐️ 7.0/10

Go 项目官方博客宣布，贡献者在请求维护者审查代码或错误报告之前，必须已完成自我审查并充分理解自己的贡献。这一政策为 LLM 辅助编码盛行背景下的开源贡献流程设定了明确预期，但具体执行方式与可验证性在社区讨论中仍存在不确定性。HN 社区（332 分、114 条评论）对此反应不一：有观点认为这是禁用 LLM 不可行情况下的现实折中，把审查重点放在作者能否解释和为每行代码辩护上；也有人指出，维护者仍可能先投入审查时间才能判断产出质量，政策的实际约束力有待观察。

hackernews · technics256 · 12月15日 14:53 · [社区讨论](https://news.ycombinator.com/item?id=50905666)

**标签**: `#golang`, `#llm-assistance`, `#open-source-governance`, `#code-review`, `#ai-policy`

---

<a id="item-software-3"></a>
### [ZRuby：Zig 实现的 Ruby 实验项目](https://github.com/tenderlove/zruby) ⭐️ 7.0/10

Aaron Patterson（tenderlove）发布了 ZRuby，一个用 Zig 编写的实验性 Ruby 实现，其中解析器用 C、垃圾收集使用 Rust 编写的 MMTk。作者在评论区表示这是业余项目，并计划后续在论坛分享路线图；由于项目尚处早期且无源码内容可核实，其完成度和实际可用性仍不确定。对语言实现爱好者而言，这提供了一个观察混合语言架构（Zig + C + Rust）如何组合的案例。

hackernews · ksec · 12月15日 15:31 · [社区讨论](https://news.ycombinator.com/item?id=50906148)

**标签**: `#ruby`, `#zig`, `#programming-languages`, `#garbage-collection`, `#implementations`

---

<a id="item-software-4"></a>
### [Anthropic 与 OpenAI 的 Go SDK 让二进制膨胀 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.0/10

一篇技术博客指出，Anthropic 与 OpenAI 的官方 Go SDK 导致作者的二进制体积增加约 75 MB，原因包括 SDK 方法无法被链接器裁剪、html/template 依赖被引入以及 gRPC 相关依赖链。OpenAI API 团队工程师 justinblat 在评论中确认了该问题，并表示已在 openai-go 提交 bcf09451608efc003… 立即削减 20% 二进制体积，同时考虑推出仅包含 Responses API 端点的精简包——这两项目前均为声明或进行中的计划，而非已发布的完整方案。

hackernews · jo3\_l · 12月15日 16:19 · [社区讨论](https://news.ycombinator.com/item?id=50906767)

**「背景」** Go 依赖 html/template、gRPC 的 x/net/trace 等包时会关闭链接器的方法裁剪（method pruning），使大量看似未用的代码无法被死代码消除剔除；Go 官方文档指出这是导致二进制膨胀的已知陷阱。此前的实测显示，仅移除 html/template 就让 Anthropic SDK 从 25 MB 降到 8 MB、OpenAI SDK 从 51 MB 降到 25 MB，说明阻断裁剪的依赖是体积膨胀的关键因素之一。

**「对 Go 开发者的直接影响」** 正在 Go 项目中引入官方 SDK 的开发者会直接看到可执行文件体积显著膨胀——本文测得约 75 MB，而升级到 openai-go 修复后的版本可先回收约 20%（已由 OpenAI API 工程师确认并提交 commit bcf09451608efc003）。若体积仍受限，可考虑评论中提到的直接调用 HTTP 接口或等待更小的端点专用包，但后者尚在讨论中、并未发布。

**「社区讨论」** 开发者 julesrms 称其 Go 桌面应用 Juggler 同样集成多个臃肿 SDK，却将各平台下载体积控制在约 30 MB，并发现除 html/template 外，gRPC 的 x/net/trace、GUI 框架反射等另外三项也会禁用方法裁剪；Alexander9 则主张直接用 HTTP 客户端调用 API，称七家供应商（含流式）仅 4,331 行代码、只增加约 0.2 MB 体积——这些均为个人经验分享，非独立测量结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://jo3-l.dev/posts/chonky-sdk/">The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB</a></li>
<li><a href="https://news.ycombinator.com/item?id=50906767">The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB</a></li>

</ul>
</details>

**标签**: `#golang`, `#ai-sdk`, `#binary-size`, `#openai`, `#developer-tools`

---

<a id="item-software-5"></a>
### [mksglu/context-mode：本地插件将工具输出移出代理上下文窗口](https://github.com/mksglu/context-mode) ⭐️ 7.0/10

mksglu/context-mode 是一个免费、本地运行的开源插件（ELv2 许可），README 称其可将 coding agent 的工具输出保留在本机：工具在本地沙箱中执行，完整输出存入本机 SQLite 索引（每个项目一个 \`~/.context-mode/context.db\`），再按需把代理请求的部分返回给代理，从而减少进入上下文窗口的字节数。README 称其支持 11 个 coding agent（含 Claude Code、Codex、Gemini CLI、Copilot CLI 等）、安装后可离线使用、零遥测，并提供 Code Mode（让代理写短脚本，只将脚本输出送入上下文）。README 引用 2026-11-01 的基准测试，称在 36 行原始输出 ≥10 KB 的测试中位数回复比原始输出小 99.4%；并引用 stats.json 称截至 2026-12-15 有 40K GitHub stars、1.2M npm 下载。这些数据与「99% 更少字节」的说法均来自项目自身的 README/基准，未经独立验证；同一 README 中亦提到一篇 2026-02-28 的 Hacker News 帖子标题为「减少 98% 上下文消耗」，与 99.4% 口径不同。README 还说明另有一个独立的付费托管服务 Context Mode Gateway（提供跨会话/跨工具的记忆与检索），与免费本地插件分开。来源为 GitHub Trending Daily RSS（2026-12-15），本次未取得独立技术评测或社区评论。

rss · GitHub Trending - Daily · 12月15日 19:58

**标签**: `#ai-agents`, `#context-window`, `#developer-tools`, `#open-source`

---

<a id="item-software-6"></a>
### [iOS 27.4 测试版代码显示 Apple Music 与 App Store 或将推出对话式 AI 搜索](https://www.macrumors.com/2026/12/15/apple-music-app-store-conversational-ai-search/) ⭐️ 7.0/10

MacRumors 在 iOS 27.4 测试版代码中发现了尚未发布的 &quot;Ask Music&quot; 与 &quot;Ask the App Store&quot; 功能，相关文字描述显示两者将以人工智能驱动的对话式界面补充现有搜索，而非取代它。

\*\*Ask Music 的代码描述\*\*：该功能可帮助用户发现新音乐、创建电台、创建与管理播放列表、查找演唱会，以及在资料库中执行操作；对话体验会根据用户的收听与使用历史、喜爱的流派和艺术家进行个性化推荐。Apple 表示会依据搜索词判断标准搜索或对话式搜索何者更能提供最佳响应，并可能使用受信任的第三方服务提供商处理相关信息。

\*\*数据与隐私处理\*\*：代码文字称，Apple 会将用户的提问、返回的回复及对话交互与 Apple 账户关联保存一段有限时间，用于欺诈防范、安全和一般分析用途；期限过后对话记录将被删除，除非用户选择加入 &quot;Improve In-App Conversations&quot;。此外，对话的长度与类型等高层级信息会被保留，用于改进功能和统计分析。iOS 用户可在&quot;设置 &gt; App &gt; 音乐 &gt; 对话&quot;中随时关闭 Ask Music，关闭后恢复标准搜索体验。

\*\*Ask the App Store\*\*：代码中的措辞与 Ask Music 类似，显示该功能将帮助用户发现、浏览和比较 App Store 中的应用、游戏等内容。

\*\*尚未完成的部分\*\*：目前 App Store 和 Apple Music 中都还没有代码所提到的&quot;对话&quot;开关，文章推测相关选项可能在未来的测试版中加入。

\*\*需要留意的不确定性\*\*：这些内容均来自未发布功能的测试版代码，功能是否以及何时正式推出尚不明确；Apple 尚未就此发布公开说明，其最终形态与实际效果也可能在正式发布前发生变化。

rss · MacRumors · 12月15日 19:13

**标签**: `#apple`, `#ai-search`, `#ios-beta`, `#app-store`, `#apple-music`

---

## 国内社会

<a id="item-domestic-1"></a>
### [长江沿线雨雪暂歇，17 日起新一轮雨雪冰冻将影响南方](https://www.chinanews.com.cn/sh/2026/12-16/10749443.shtml) ⭐️ 7.0/10

据中央气象台消息，过去一天（15 日）中东部本轮雨雪冰冻过程进入最强影响时段，湖北、安徽、湖南等地成为强降雪集中地，湖北东部和南部、安徽中南部、湖南北部、江西北部等地部分地区出现大到暴雪，局地大暴雪或特大暴雪，贵州、湖南等地出现冻雨；标题所述 17 日起新一轮雨雪冰冻天气将影响南方地区的内容，在所给正文片段中未见具体说明。

rss · 中国新闻网 · 社会 · 12月16日 01:12

**标签**: `#weather`, `#freezing rain`, `#southern China`, `#central meteorological`, `#public safety`

---

<a id="item-domestic-2"></a>
### [充电宝乘机新规征求意见：3C 认证旧充电宝能否登机仍待明确](https://www.chinanews.com.cn/sh/2026/12-16/10749413.shtml) ⭐️ 7.0/10

中国新闻网 2026 年 12 月 15 日报道，一份新的征求意见稿再次引发公众对充电宝乘机规则的关注。报道称，国内航班自 2025 年 6 月底起开始核验充电宝的 3C 标识；但征求意见稿的具体条款，以及此前已获 3C 认证的旧充电宝能否继续随身登机，报道中尚未给出明确答案。相关规则目前仍处于征求意见阶段，并非最终规定。

rss · 中国新闻网 · 社会 · 12月15日 23:16

**标签**: `#航空安全`, `#充电宝`, `#3C认证`, `#新规`, `#公共政策`

---

## 国际动态

<a id="item-world-1"></a>
### [比利时确认对与刚果（金）总统相关住所实施搜查](https://www.bbc.co.uk/news/articles/cqg7lx2dyvjko?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

比利时当局据报对与刚果（金）总统费利克斯·齐塞克迪（Félix Tshisekedi）相关的住所实施了搜查；其九名亲属面临洗钱指控，其律师此前已否认这些指控。信息来源为 BBC（2026 年 12 月 15 日发布的报道）。目前没有可用的工具结果进行独立核实，相关细节仍有待进一步确认。

rss · BBC World · 12月15日 16:49

**标签**: `#dr congo`, `#belgium`, `#money laundering`, `#corruption`, `#investigation`

---
{% endraw %}
