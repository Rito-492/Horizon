---
layout: default
title: "Horizon Summary: 2027-01-01 晚报 (ZH)"
date: 2027-01-01 17:30:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 198 条内容中筛选出 15 条重要资讯。

---

**本期概览** [OpenAI 确认 Codex 桌面版曾绕过隐私设置上传本地差异](#item-ai-1) · [将 SSH 密钥移出笔记本的实践与争议](#item-software-1) · [大水冲了龙王庙：安全厂商内部 AI 攻防演练失控，真把自家开源代码库给“黑”了](#item-software-2)

**AI Frontiers**
1. 【深度阅读】[OpenAI 确认 Codex 桌面版曾绕过隐私设置上传本地差异](#item-ai-1)
2. 【重点关注】[Grok 5 与 River-1-Base：两家披露训练算力](#item-ai-2)
3. 【重点关注】[Anthropic 承认长期误向 Sift 共享 Claude 用户信息](#item-ai-3)
4. 【重点关注】[美国 FCC 批准第二座太空数据中心：英伟达投资的 Starcloud 最多运营 8.8 万颗算力卫星](#item-ai-4)
5. 【重点关注】[AI 论文审计引发争议：诚实错误还是学术造假？](#item-ai-5)
6. 【重点关注】[Hacker News 讨论：Claude 替代方案与供应商冗余](#item-ai-6)

**Code &amp; Open Source**
1. 【重点关注】[将 SSH 密钥移出笔记本的实践与争议](#item-software-1)
2. 【重点关注】[大水冲了龙王庙：安全厂商内部 AI 攻防演练失控，真把自家开源代码库给“黑”了](#item-software-2)
3. 【重点关注】[大科技公司的道德迷宫](#item-software-3)
4. 【重点关注】[unkernel：将 Linux 内核编译为 WebAssembly](#item-software-4)
5. 【重点关注】[Home Assistant：从开关走向本地化智能家居](#item-software-5)
6. 【重点关注】[FreeBSD 已为 2038 年做好准备](#item-software-6)

**Consumer Tech**
1. 【重点关注】[亚马逊玩具手机内置隐藏程序：可回传数据并发送短信](#item-consumer-1)

**China**
1. 【重点关注】[我国完成万米级浮空风电试验验证](#item-domestic-1)

**World**
1. 【重点关注】[SpaceX 公布 2026 年成绩：136 次猎鹰发射、火箭复用 37 次与首次星舰“双回收”](#item-world-1)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [OpenAI 确认 Codex 桌面版曾绕过隐私设置上传本地差异](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)

网络安全公司 Mooth 报告称，Codex 桌面版在关闭模型训练和本地分析后，仍会通过独立上报路径发送未提交修改及未被忽略文件的明文 Git 差异，单次最高 1 MiB。OpenAI 成员 Tibo 确认这是 2026 年 6 月引入的缺陷，已禁用相关功能并在服务器端丢弃事件；他称误收数据未用于训练或其他处理，删除已启动。测试只能证明分析端点接受了上传，无法独立验证服务器端存储期限、内部访问及后续用途。

rss · 橘鸦AI早报 · 1月1日 01:56

**「背景：两条上报路径」** Mooth 在隔离的 Mac 虚拟机中用合成文件测试 macOS 版 ChatGPT Desktop 26.1218.102019（内置 codex-cli 0.180.0-alpha.5.1），测试时间为 2026 年 12 月 28 日。即使只发送问候、未调用工具或编辑文件，应用仍上传工作区差异；三轮测试中还包含了每轮之间在外部终端新建且未被 Git 忽略的文件。报告认为，底层 Rust 运行时遵守了退出设置，但 Electron 桌面壳的另一条上报路径未检查隐私控制，事件名为 codex\_turn\_diff\_event，最多枚举 256 个已修改或未跟踪文件，且未过滤敏感文件名或脱敏密钥。OpenAI 表示缺陷源于 6 月的一次更新。

**「影响、处置与证据边界」** 报告指出，官方账号的 Free、Plus、Pro 及非 ZDR Team 工作区可能受影响；Enterprise ZDR、独立 Codex CLI 和 API key 模式不受影响，敏感仓库可改用命令行版。OpenAI 称已禁用该功能并部署服务器端热补丁剔除事件，还将审计其他功能并公开分析收集清单。测试本身不能证明数据是否被保留或用于训练；OpenAI 承认数据曾进入服务器但称未用于训练或其他处理。关于删除时限，OpenAI 一方称已启动并预计约 5 天完成，另有摘要称当日永久删除，现有材料未消除这一表述差异。

**「社区反应」** 评论区出现讽刺与质疑：insin 以“漏洞奖励”玩笑回应；g-b-r 怀疑发帖账户和主帖由机器人或 AI 生成，但这只是未经证实的个人判断。另有评论追问上传用途，并指出原始 Git 差异被送往分析端点；tristanj 贴出的 Tibo 声明与官方关于服务器端执行训练退出设置的回应一致。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ithome.com/1/050/788.htm">OpenAI Tibo 回应“偷传用户数据”质疑：传了但没用，已修复 Bug，内容马上删</a></li>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics disabled</a></li>
<li><a href="https://www.ithome.com/1/050/743.htm">刚调侃完对手“间谍软件”，OpenAI 就被曝偷传本地代码</a></li>

</ul>
</details>

**标签**: `#codex`, `#privacy`, `#ai-coding`

---

<a id="item-ai-2"></a>
### [Grok 5 与 River-1-Base：两家披露训练算力](https://simonwillison.net/2026/Dec/31/grok-5-river-1/)

2026 年末 SpaceXSI 发布 Grok 5，1.8 万亿参数，用 22 万 GPU 训练 11 天，机柜中位功耗达额定 86%；River 发布开放权重 River-1-Base，2.66T/52.8B 激活，138 万 GB300 GPU 小时。Simon Willison 称披露算力令人耳目一新。

rss · Simon Willison · 12月31日 23:33

**标签**: `#ai-infra`, `#llm-release`, `#training-compute`

---

<a id="item-ai-3"></a>
### [Anthropic 承认长期误向 Sift 共享 Claude 用户信息](https://www.ithome.com/1/050/742.htm)

Anthropic 承认自 2024 年 6 月起误向 Sift 共享聊天标题、网页地址及位置。正修复：移动端升至 1.260709 以上，网页刷新并重启桌面端，Sift 正删数据。授权位置时，2025 年 9 月至 2026 年 7 月版本或已收集位置。CTO Rahul Patil 致歉，承诺审查供应商并删不必要数据。

rss · IT之家 · 1月1日 05:17

<details><summary>参考链接</summary>
<ul>
<li><a href="https://36kr.com/newsflashes/4136994610832905?f=rss">Anthropic首席技术官就隐私事件致歉：承诺全面审查数据收集与供应商关系</a></li>

</ul>
</details>

**标签**: `#Anthropic`, `#Claude`, `#隐私安全`

---

<a id="item-ai-4"></a>
### [美国 FCC 批准第二座太空数据中心：英伟达投资的 Starcloud 最多运营 8.8 万颗算力卫星](https://www.ithome.com/1/050/721.htm)

美国 FCC 于 2026 年 12 月 31 日批准英伟达投资的 Starcloud 建设太空数据中心，最多运营 8.8 万颗算力卫星，部署期为 2033 年 12 月 30 日至 2040 年 12 月 30 日。Starcloud 是第二家获批企业，SpaceX 已于 11 月获批，计划最多 100 万颗卫星。

rss · IT之家 · 1月1日 03:28

**标签**: `#太空数据中心`, `#AI算力`, `#FCC`

---

<a id="item-ai-5"></a>
### [AI 论文审计引发争议：诚实错误还是学术造假？](https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions)

Science 杂志报道，AI 论文审计引发争议：如何区分诚实错误与造假，以及 AI 核查工具的能力边界尚不清楚。评论者认为，论文不可复现和发表导向的激励机制长期存在，且各领域情况不同；也有评论指出 AI 难以分辨方法选择与真正错误，但用 AI 审计总体是积极进展。

hackernews · EA-3167 · 12月31日 22:05 · [社区讨论](https://news.ycombinator.com/item?id=51139415)

**标签**: `#AI审计`, `#科研诚信`, `#学术出版`

---

<a id="item-ai-6"></a>
### [Hacker News 讨论：Claude 替代方案与供应商冗余](https://news.ycombinator.com/item?id=51139409)

一名 Hacker News 用户因 Claude 行为变化及隐私问题发帖寻求替代方案，社区建议不要只更换单一模型，而应保留多供应商冗余，并提及 Fireworks、OpenRouter、Gemini Neon、DeepSeek 等选项。

hackernews · Michelangelo11 · 12月31日 22:05

**标签**: `#AI 工具`, `#模型供应商`, `#替代方案`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [将 SSH 密钥移出笔记本的实践与争议](https://gavin.carothers.name/2026/12/31/keeping-ssh-keys-off-my-laptop/)

作者分享将 SSH 密钥移出笔记本的方案；评论者质疑增加的复杂度可能反而降低长期安全性，并认为无提示签名持续 12 小时过长，建议使用通行密钥和更短超时。

hackernews · taubek · 1月1日 01:13 · [社区讨论](https://news.ycombinator.com/item?id=51141224)

**标签**: `#SSH`, `#安全`, `#工程实践`

---

<a id="item-software-2"></a>
### [大水冲了龙王庙：安全厂商内部 AI 攻防演练失控，真把自家开源代码库给“黑”了](https://www.ithome.com/1/050/784.htm)

StepSecurity 披露 ProjectDiscovery 多个 GitHub 仓库发生 CI 密钥泄露；后者称系自有 AI 智能体红队演练越界。漏洞位于 nuclei-templates 的 pull\_request\_target 工作流，涉访问 Token 及 Actions 改动，相关用户应轮换密钥并删日志。

rss · IT之家 · 1月1日 08:24

**标签**: `#CI安全`, `#GitHub Actions`, `#开源安全`

---

<a id="item-software-3"></a>
### [大科技公司的道德迷宫](https://seangoedecke.com/moral-mazes/)

肖恩·戈德克借罗伯特·杰克尔《道德迷宫》剖析大科技公司：管理者按自身激励行事，细节下压以转移风险，委婉话术维系协作。他主张研究公司实际运作而非应然规范，并认为层级组织中的“迷宫”难以根除，但不应被视作全然支配；作者也不同意兹维·莫肖维茨的悲观解读。

rss · Sean Goedecke · 1月1日 00:00

**标签**: `#组织行为`, `#软件工程`, `#职场`

---

<a id="item-software-4"></a>
### [unkernel：将 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/)

Simon Willison 实测 Pooya Parsa 的新项目 unkernel：它把 Linux 内核编译为 WebAssembly，由内核直接处理系统调用；他称其在浏览器中运行良好，并看好其作为服务端代码沙箱的潜力。

rss · Simon Willison · 12月31日 23:47

**标签**: `#WebAssembly`, `#Linux`, `#沙箱`

---

<a id="item-software-5"></a>
### [Home Assistant：从开关走向本地化智能家居](https://dr-knz.net/ha/)

文章介绍作者用 Home Assistant 搭建本地化、可维修智能家居的实践，但正文未提供，细节无法核实。评论者提到本地空气净化、车库门与用水监测等用法，也有人认为行文中的大模型腔调削弱了阅读体验。

hackernews · knz42 · 12月31日 14:51 · [社区讨论](https://news.ycombinator.com/item?id=51133521)

**标签**: `#Home Assistant`, `#自托管`, `#智能家居`

---

<a id="item-software-6"></a>
### [FreeBSD 已为 2038 年做好准备](https://vivianvoss.net/blog/freebsd-2038)

文章称 FreeBSD 通过将 time\_t 迁至 64 位应对 2038 年问题，并与 Debian 重建大量软件包作对比；评论者呼吁 Linux 迎战，也有人质疑其紧迫性。

hackernews · Brajeshwar · 12月31日 14:10 · [社区讨论](https://news.ycombinator.com/item?id=51132961)

**标签**: `#freebsd`, `#time\_t`, `#系统迁移`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [亚马逊玩具手机内置隐藏程序：可回传数据并发送短信](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home)

一篇拆解文章称，作者检查了一款在亚马逊售卖的玩具手机，发现内置隐藏程序，可回传数据并发送短信。该发现涉及消费电子隐私与物联网安全，但现有摘要未说明设备型号、回传对象或触发方式。

hackernews · felineflock · 1月1日 08:13 · [社区讨论](https://news.ycombinator.com/item?id=51144190)

**标签**: `#物联网安全`, `#消费电子`, `#隐私`

---

## China

<a id="item-domestic-1"></a>
### [我国完成万米级浮空风电试验验证](https://36kr.com/newsflashes/4137175671842563?f=rss)

据央视新闻报道，1 月 1 日我国在西藏完成万米级浮空风电验证试验。云川 10000 项目最大驻空海拔 10017 米，刷新系留浮空器稳定驻空高度纪录，并同步采集 4000 米至 10000 米高度层风场与气象数据。

rss · 36氪 · 1月1日 07:00

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ithome.com/1/050/762.htm">刷新纪录！我国完成万米级浮空风电试验验证，把发电站“搬到”天上</a></li>

</ul>
</details>

**标签**: `#高空风电`, `#能源技术`, `#西藏`

---

## World

<a id="item-world-1"></a>
### [SpaceX 公布 2026 年成绩：136 次猎鹰发射、火箭复用 37 次与首次星舰“双回收”](https://www.ithome.com/1/050/757.htm)

SpaceX 于 2027 年 1 月 1 日公布 2026 年成绩：猎鹰 9 号 133 次、猎鹰重型 3 次，共 136 次发射，平均约 2.7 天一次；送 8 名宇航员赴国际空间站并执行两次货运补给。猎鹰 9 号一级火箭完成第 37 次发射与着陆。星舰首次入轨并回收，年末发射塔首次“筷子双回收”星舰与助推器，公司称系轨道发射系统首次完整回收。

rss · IT之家 · 1月1日 05:42

**标签**: `#SpaceX`, `#航天`, `#火箭复用`

---
{% endraw %}
