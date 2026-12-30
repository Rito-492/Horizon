---
layout: default
title: "Horizon Summary: 2026-12-30 晚报 (ZH)"
date: 2026-12-30 17:30:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 309 条内容中筛选出 15 条重要资讯。

---

**本期概览** [匿名者借 AI 发布朗兰兹纲领大规模证明，独立审计尚在进行](#item-ai-1) · [Linux glibc 曝出潜伏 26 年提权漏洞，改语言设置即可获 root](#item-software-1) · [字节跳动 UI-TARS MCP 服务器 CVSS 10.0 漏洞遭在野利用，npm 包仍未修复](#item-software-2)

**AI Frontiers**
1. 【深度阅读】[匿名者借 AI 发布朗兰兹纲领大规模证明，独立审计尚在进行](#item-ai-1)
2. 【重点关注】[Anthropic 就 Claude 防欺诈测试发说明，Osmani 代其致歉](#item-ai-2)
3. 【重点关注】[美团蔡勋梁：5 万张国产卡训练 1.6T 模型，主要代价在算子适配](#item-ai-3)
4. 【重点关注】[Telegram 开源 TinyASR 语音识别模型，支持 75 种语言](#item-ai-4)
5. 【重点关注】[华尔街预计五大科技巨头 2027 年资本支出达 1.2 万亿美元](#item-ai-5)
6. 【重点关注】[甲骨文拟向博通借款至多 157 亿美元采购 OpenAI 芯片并转租](#item-ai-6)

**Code &amp; Open Source**
1. 【深度阅读】[Linux glibc 曝出潜伏 26 年提权漏洞，改语言设置即可获 root](#item-software-1)
2. 【深度阅读】[字节跳动 UI-TARS MCP 服务器 CVSS 10.0 漏洞遭在野利用，npm 包仍未修复](#item-software-2)
3. 【重点关注】[Coinbase 圣诞节遭充值验证漏洞盗走约 8750 万美元](#item-software-3)

**Consumer Tech**
1. 【重点关注】[美国监管机构将特斯拉门把手调查扩至约 370 万辆](#item-consumer-1)

**World**
1. 【重点关注】[特朗普曾听取以色列情报称古巴无人机威胁美国](#item-world-1)
2. 【重点关注】[金正恩称对特朗普仍有好感并公开洲际导弹部署](#item-world-2)
3. 【重点关注】[德国勒沃库森住宅楼爆炸坍塌致七死 警方怀疑住户蓄意引发](#item-world-3)
4. 【重点关注】[新加坡多机构遭 AI 辅助网络攻击，数百万人信息泄露](#item-world-4)
5. 【重点关注】[沙特解除吉赞警报，英国机构称油轮在炼油厂附近被击中](#item-world-5)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [匿名者借 AI 发布朗兰兹纲领大规模证明，独立审计尚在进行](https://www.ithome.com/1/049/914.htm)

一名匿名 GitHub 用户借助 AI 公开了近 100GB、约 1800 万行代码，声称证明了朗兰兹纲领的大部分内容，涵盖所有常规线性群情形。麻省理工学院数学家安德鲁·萨瑟兰正牵头独立 AI 辅助审计；截至 12 月 29 日上午尚未发现错误，但评估仍在继续。发布者身份及所用模型尚未确认，现阶段只能视其为待验证声明，不能将审计未报错等同于证明成立。

rss · IT之家 · 12月30日 09:20

**「背景」** 《科学美国人》12 月 29 日报道了这一公开成果；朗兰兹纲领则由数学家罗伯特·朗兰兹在 20 世纪 60 年代末提出，意在数论、表示论和代数几何之间建立系统的对应关系，使一个领域的难题可以“翻译”到另一领域求解。《自然》将其比作数学的“翻译词典”。这一构想起源于 1966 年圣诞假期，当时朗兰兹致信安德烈·韦伊阐述相关设想。1995 年，安德鲁·怀尔斯证明费马大定理，只触及这张对应关系网中的一条线索；此次声称覆盖所有常规线性群的情形，范围被报道形容为远为广泛。

**「影响与不确定性」** 若后续验证确认证明成立，这可能成为 AI 参与数学研究的一项大范围成果，并让数学家利用自守形式解读许多原本属于数论的对象。智利天主教大学数学家赫克托·帕斯滕称，这类工具是数学家“以前只能梦想的宝贵工具”。具体影响仍取决于验证结果：当前证据仅表明截至 12 月 29 日上午未发现错误，评估尚未结束，发布者身份及成果能否被数学界接受均未确定；报道还推测发布者可能有权使用 OpenAI 或 Anthropic 的模型，但未获证实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.scientificamerican.com/article/was-maths-grand-unified-theory-just-solved-by-ai/">Was math’s ‘grand unified theory’ just solved by... | Scientific American</a></li>

</ul>
</details>

**标签**: `#AI数学`, `#朗兰兹纲领`, `#大模型`

---

<a id="item-ai-2"></a>
### [Anthropic 就 Claude 防欺诈测试发说明，Osmani 代其致歉](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)

Anthropic 就 Claude Desktop 防欺诈测试发说明，Osmani 代其致歉：12 月 15 日至 27 日测试覆盖不到 10%个人账户，未读取聊天、文档或输入内容，但承认代码范围过宽；iOS/Android 测试已关闭，数据正删除。另有 Reddit 称 20.3155.2 仍含两套指纹机制，未证实。

rss · 橘鸦AI早报 · 12月30日 01:28

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ithome.com/1/049/799.htm">刚道歉删完追踪程序，Claude 桌面版又被抓包暗藏两套“监控脚本”</a></li>
<li><a href="https://www.macrumors.com/2026/12/29/anthropic-removes-claude-spyware/">Anthropic Pulls Claude &#x27;Spyware&#x27; That Scanned User Devices</a></li>
<li><a href="http://s-cdn.anthropic.com/">🤖 Reddit 用户称 Claude 桌面版仍有两款 Anthropic 指纹识别服务</a></li>

</ul>
</details>

**标签**: `#AI隐私`, `#Claude`, `#Anthropic`

---

<a id="item-ai-3"></a>
### [美团蔡勋梁：5 万张国产卡训练 1.6T 模型，主要代价在算子适配](https://36kr.com/p/4133201263732232?f=rss)

美团 LongCat 负责人蔡勋梁称，团队 2023 年起选国产卡，2024 年 2 月跑通首轮长训，同年用 1.6 万张卡训出 450B MoE；2026 年 6 月在 5 万张国产卡集群完成 1.6T 的 LongCat-2.0 预训练与后训练，有效训练时长占比超 90%。他还称 AI 编程使国产卡算子适配从“一人周”降至“一人天”量级。

rss · 36氪 · 12月29日 11:24

**标签**: `#国产算力`, `#美团LongCat`, `#大模型训练`

---

<a id="item-ai-4"></a>
### [Telegram 开源 TinyASR 语音识别模型，支持 75 种语言](https://github.com/dkaraush/tinyasr)

Telegram 在 GitHub 与 Hugging Face 开源 TinyASR，含 INT4 量化 Zipformer，支持 75 种语言，单模型约 30–38 MiB，可在手机、电脑及浏览器 WebAssembly 运行。Pavel Durov 称 HF 全类别第一、75 种语言最佳端侧语音转文字模型。

telegram · zaihuapd · 12月29日 16:11

**标签**: `#语音识别`, `#开源模型`, `#端侧AI`

---

<a id="item-ai-5"></a>
### [华尔街预计五大科技巨头 2027 年资本支出达 1.2 万亿美元](https://www.ithome.com/1/049/863.htm)

《金融时报》援引 Visible Alpha 预测，亚马逊、Alphabet、Meta、微软和甲骨文 2027 年资本支出合计将达 1.2 万亿美元，超过标普 500 其余成分股总和；2026 年前三季度五家占该指数资本支出约 45%，2025 年为 34%。部分公司已削减回购、转向发债发股，市场担忧 AI 投资过热。

rss · IT之家 · 12月30日 08:52

**标签**: `#AI资本支出`, `#数据中心`, `#美国科技巨头`

---

<a id="item-ai-6"></a>
### [甲骨文拟向博通借款至多 157 亿美元采购 OpenAI 芯片并转租](https://www.cnbc.com/2026/12/30/oracle-broadcom-financing-openai-chips.html)

据 The Information 援引两名知情人士，甲骨文已安排向博通借款至多 157 亿美元，用于购买 OpenAI 的 Jalapeño 定制芯片，并可将芯片租给 OpenAI。两家公司监管文件披露的条款一致，但均未点名对方公司或芯片。

telegram · zaihuapd · 12月30日 07:31

**标签**: `#OpenAI定制芯片`, `#甲骨文`, `#博通`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [Linux glibc 曝出潜伏 26 年提权漏洞，改语言设置即可获 root](https://x.com/sysxplore/status/2138055330793693479)

据 sysxplore 转述，Wakefield 的 AI 智能体在测试德语报错信息时发现，Linux 核心库 glibc 存在潜伏 26 年的本地提权漏洞：普通用户仅修改语言设置即可绕过密码取得 root 权限。问题涉及 UTF-7 字符集，报错信息可被用于以 root 权限写内存；该智能体称在 Ubuntu、Debian、Fedora 等发行版上均成功提权。漏洞已于 12 月 8 日修复，未更新的系统应立即更新。

telegram · zaihuapd · 12月30日 05:37

**「漏洞背景」** 公开资料将该漏洞标识为 CVE-2026-136270。Wakefield 的研究称，用户可以选择 su 在处理报错信息时使用的字符集，其智能体在测试 UTF-7 下无效选项的报错时、密码提示出现前便取得了 root 权限。相关报道指出，该问题可通过 setuid 程序触发本地提权，影响可追溯至 2000 年 11 月 10 日发布的 glibc 2.2，并已为 Ubuntu 和 Debian 提供修复；该漏洞也被列为相关安全公告中四项漏洞里严重性评分最高的一项，发现者被记为 Wakefield 的 Ozgun Kultekin。

**「影响与处置」** 该漏洞属于高危本地提权问题：能够在本机运行代码的普通用户可能无需密码获得 root 权限，因此多用户主机、共享服务器和容器环境的风险尤其值得重视。由于相关修复已于 12 月 8 日发布，尚未更新的 Ubuntu、Debian、Fedora 等系统应尽快安装 glibc 安全更新并重启受影响的程序或系统。现有材料未给出完整的受影响版本范围、各发行版修复状态及现实中的利用情况，实际处置仍应以各发行版的安全公告为准。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://glibchit.com/">glib*hit: A 26 - year -old glibc bug gives you root without a password</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26 - Year -Old glibc Flaw Could Let Local Attackers Escalate Privileges ...</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>

</ul>
</details>

**标签**: `#glibc`, `#linux-security`, `#vulnerability`

---

<a id="item-software-2"></a>
### [字节跳动 UI-TARS MCP 服务器 CVSS 10.0 漏洞遭在野利用，npm 包仍未修复](https://www.ithome.com/1/049/807.htm)

据 The Hacker News 12 月 29 日报道，字节跳动开源项目 UI-TARS-desktop 的 MCP 服务器存在 CVSS 10.0 的 CVE-2026-81735：HTTP 模式缺少身份验证并监听所有接口，未认证攻击者可执行系统命令、读写文件，且已遭在野利用。Pluto Security 称 GitHub 补丁未同步至 npm；截至 12 月底，相关三个包的最新版本仍含漏洞，另有 CVSS 9.6 的 DNS 重绑定漏洞。

rss · IT之家 · 12月30日 07:50

**「背景：未认证的 MCP HTTP 接口与未发布补丁」** UI-TARS-desktop 的 MCP 服务器为智能体提供工具调用能力，其中命令服务器和文件系统服务器在 HTTP 模式下运行时缺少身份验证，并默认监听所有网络接口，导致可访问端口者无需凭据即可调用 run\_command 或读写文件。Pluto Security 称其于 2026 年 6 月发现并报告该问题，字节跳动已在 GitHub 合并修复，但未将其同步到 npm。Pluto 的分析将风险归纳为开放端口和修复从未发布，并把回环地址并非安全边界列为第二个独立问题；外部报道称该 DNS 重绑定问题由恶意网页触及本机服务，GHSA 编号为 GHSA-h392-jwjc-v348，Pluto 评为 9.6 分且尚无 CVE。

**「影响：npm 安装用户持续暴露」** 受影响的是使用 MCP HTTP 模式并从 npm 安装 mcp-http-server 1.2.4、@agent-infra/mcp-server-commands 1.2.29 或 @agent-infra/mcp-server-filesystem 1.2.29 的部署；只要端口可从网络访问，攻击者即可无凭据执行命令或读写服务器文件。Pluto Security 在 12 月 28 日测试发现，安装 npm 最新版仍会得到有漏洞的代码，因此截至当时仅依赖 npm 更新无法消除风险。DNS 重绑定问题还可能让恶意网页触及本应仅限本机的服务。报道未说明已遭利用的规模、攻击者身份或 npm 新版本的发布时间表；部署者应核查服务是否暴露于网络，并关注项目方是否发布修复版本。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://pluto.security/blog/cvss-10-in-bytedance/">TARS Wars: UI-TARS CVE-2026-81735 Is Under Attack</a></li>
<li><a href="https://biscomputer.com/security-advisory-cve-2026-81735/">ByteDance UI-TARS (CVE-2026-81735) | BIS</a></li>

</ul>
</details>

**标签**: `#安全漏洞`, `#MCP`, `#npm`

---

<a id="item-software-3"></a>
### [Coinbase 圣诞节遭充值验证漏洞盗走约 8750 万美元](https://www.ithome.com/1/049/825.htm)

Coinbase 12 月 29 日确认，圣诞节当天攻击者利用 Solana 充值验证漏洞，在 54 个账户发起 298 笔欺诈性充值，损失约 8750 万美元，约为其第三季度末现金及现金等价物的 1%。BitOK 称筹备始于 2025 年 5 月，约 98%损失在 35 分钟内转出。

rss · IT之家 · 12月30日 08:20

**标签**: `#加密货币安全`, `#Coinbase`, `#Solana`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [美国监管机构将特斯拉门把手调查扩至约 370 万辆](https://static.nhtsa.gov/odi/inv/2026/INOA-EA26008-95646.pdf)

美国国家公路交通安全管理局 12 月 28 日启动工程分析，将 9 月启动的调查扩大至约 370 万辆特斯拉 Model S、X、3、Y 和 Cybertruck。已收到 34 起电子门把手失效投诉，其中 29 起称乘员被困、1 起受伤；断电后门把手和门锁仅靠 12V 电池，机械释放杆若不会用仍有风险。

telegram · zaihuapd · 12月30日 00:05

**标签**: `#特斯拉`, `#汽车安全`, `#NHTSA`

---

## World

<a id="item-world-1"></a>
### [特朗普曾听取以色列情报称古巴无人机威胁美国](https://www.reuters.com/world/trump-was-briefed-israeli-intelligence-asserting-cuba-drone-threat-sources-say-2026-12-29/)

路透社 12 月 29 日援引三名知情人士称，特朗普 2025 年夏在椭圆形办公室听取以色列情报，称伊朗已向古巴交付无人机，目标或包括马拉阿戈。美方此后一年的情报未证实该说法，仅显示古巴试图获取伊朗技术。特朗普政府仍以古巴无人机项目威胁美国为由，于 12 月 28 日空袭古巴军事设施。

rss · Reuters World · 12月30日 08:23

**标签**: `#古巴`, `#美古关系`, `#情报评估`

---

<a id="item-world-2"></a>
### [金正恩称对特朗普仍有好感并公开洲际导弹部署](https://www.reuters.com/world/asia-pacific/north-koreas-kim-says-he-has-good-feelings-towards-trump-state-media-reports-2026-12-29/)

金正恩 12 月 29 日在最高人民会议施政演说中称美国打击古巴“野蛮”，但对特朗普仍有好感，若美方尊重朝鲜宪法地位并撤回敌对政策，朝方愿友好相处；他首次公开在三方向部署机动和地下洲际导弹，两支新导弹部队 2027 年 1 月起战备。韩国总统府 30 日称将推动朝美对话重启。

rss · Reuters World · 12月30日 05:25

<details><summary>参考链接</summary>
<ul>
<li><a href="http://kcna.kp/kp/article/detail/150274b0489aadf43e9721c9f032d5e1">朝鲜12月28日至29日举行第十五届最高人民会议第二次会议。</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261230-10224377">韩总统府回应金正恩施政演说 促朝美对话</a></li>

</ul>
</details>

**标签**: `#朝鲜`, `#金正恩`, `#洲际弹道导弹`

---

<a id="item-world-3"></a>
### [德国勒沃库森住宅楼爆炸坍塌致七死 警方怀疑住户蓄意引发](https://www.zaobao.com/news/world/story20261230-10224895)

德国西部勒沃库森一栋住宅楼 12 月 28 日发生爆炸后坍塌，消防部门 12 月 30 日称死亡人数升至七人。检方与警方正调查一名 56 岁住户，怀疑其蓄意引发爆炸；该男子重伤住院，尚无法接受问话，另有一人失踪，救援仍在继续，爆炸原因与动机未明。

rss · 联合早报 · 最新国际 · 12月30日 07:25

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/world/death-toll-rises-seven-deadly-building-collapse-germany-2026-12-30/">German police suspect blast that killed eight was deliberate</a></li>

</ul>
</details>

**标签**: `#勒沃库森住宅楼爆炸`, `#公共安全`, `#刑事调查`

---

<a id="item-world-4"></a>
### [新加坡多机构遭 AI 辅助网络攻击，数百万人信息泄露](https://www.ithome.com/1/049/748.htm)

据彭博社 12 月 30 日报道，新加坡樟宜机场、博彩公司、银行及医疗机构接连遭网络攻击，数百万人信息泄露，樟宜机场约 170 万乘客护照信息、博彩公司约 49.4 万人身份证号和住址受影响。新加坡网络安全局与警方 12 月 27 日称，攻击者使用包括“ARTEX”在内的智能体攻击框架。政府已提高警戒级别并敦促企业防护。

rss · IT之家 · 12月30日 07:14

**标签**: `#网络安全`, `#新加坡`, `#AI攻击`

---

<a id="item-world-5"></a>
### [沙特解除吉赞警报，英国机构称油轮在炼油厂附近被击中](https://www.reuters.com/world/middle-east/saudi-civil-defence-lifts-danger-warning-jazan-after-houthi-threats-2026-12-30/)

沙特民防部门 12 月 30 日对毗邻也门的吉赞地区发布危险警报，数分钟后宣布威胁解除，未说明威胁内容或是否波及设施。胡塞武装此前称袭击纳季兰、吉赞能源设施及延布以东阿美泵站，并要求船只避开吉达、延布、吉赞等七个沙特红海港口；沙特尚未证实其说法。英国海上贸易行动办公室称一艘油轮在炼油厂附近被击中。

rss · Reuters World · 12月30日 05:24

**标签**: `#也门胡塞武装`, `#红海航运`, `#沙特能源设施`

---
{% endraw %}
