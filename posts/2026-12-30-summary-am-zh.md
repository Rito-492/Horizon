---
layout: default
title: "Horizon Summary: 2026-12-30 早报 (ZH)"
date: 2026-12-30 05:30:00 +0800
edition_label: " 早报"
lang: zh
---

{% raw %}
> 从 313 条内容中筛选出 25 条重要资讯。

---

**本期概览** [美国在安理会为打击古巴辩护，遭中俄等强烈谴责](#item-world-1) · [Anthropic 移除 Claude 内置设备扫描模块，人工智能法草案初次审议](#item-ai-1) · [ConfusedTCP：Linux 默认配置下远程内核内存损坏漏洞公开](#item-software-1)

**AI Frontiers**
1. 【深度阅读】[Anthropic 移除 Claude 内置设备扫描模块，人工智能法草案初次审议](#item-ai-1)
2. 【重点关注】[谷歌测试环境遭未授权外泄，两个 Gemini 模型代码副本被窃](#item-ai-2)
3. 【重点关注】[OpenAI 被曝明年销售自研芯片，预计广告收入覆盖免费用户成本](#item-ai-3)
4. 【重点关注】[欧洲企业转向 Mistral 与中国开源模型](#item-ai-4)
5. 【重点关注】[南华大学建成镭-226 中试线](#item-ai-5)

**Code &amp; Open Source**
1. 【深度阅读】[ConfusedTCP：Linux 默认配置下远程内核内存损坏漏洞公开](#item-software-1)
2. 【重点关注】[glibc 长期存在的本地提权漏洞](#item-software-2)
3. 【重点关注】[微信 Windows 端 wcprobe.dll 被指含 113 项设备检查](#item-software-3)

**Consumer Tech**
1. 【重点关注】[Apple 与 Epic 须于明日提交 50 份内部文件](#item-consumer-1)
2. 【重点关注】[美国监管部门升级特斯拉电子门把手调查，涉约 370 万辆车](#item-consumer-2)
3. 【重点关注】[SpaceX 申请部署 605 颗 Lunarlink 月球卫星](#item-consumer-3)
4. 【重点关注】[AirPods Pro 3 固件缺陷反复占用 iPhone 存储](#item-consumer-4)

**Everyday Life**
1. 【重点关注】[大额存单重返市场，存款利率冷热分化](#item-life-1)
2. 【重点关注】[2027 年“两新”政策发布，新能源车、清洁机器人等纳入国补](#item-life-2)

**China**
1. 【重点关注】[“鸿茅药酒事件”当事人谭秦东去世，终年 47 岁](#item-domestic-1)
2. 【重点关注】[方源资本约 25 亿元估值收购 M Stand 60%股权](#item-domestic-2)
3. 【重点关注】[单抗类生物药首次全国集采开标](#item-domestic-3)

**World**
1. 【深度阅读】[美国在安理会为打击古巴辩护，遭中俄等强烈谴责](#item-world-1)
2. 【重点关注】[美国“约束但保留”委内瑞拉旧安全机器](#item-world-2)
3. 【重点关注】[联合国警告苏丹边境战事](#item-world-3)
4. 【重点关注】[美袭古巴意图信号矛盾 特朗普言辞摇摆后续行动不明](#item-world-4)
5. 【重点关注】[韩媒称 RTX 5090 经韩国走私流入中国，韩国售价涨至约 1.2 万美元](#item-world-5)
6. 【重点关注】[哈西娜回国受阻考验印度的孟加拉赌注](#item-world-6)
7. 【重点关注】[伊朗向伊拉克卡塔布真主党加运武器与现金](#item-world-7)
8. 【重点关注】[韩国半导体供应商“美国梦”受挫：建厂成本翻倍、客户需求不及预期](#item-world-8)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [Anthropic 移除 Claude 内置设备扫描模块，人工智能法草案初次审议](https://sspai.com/post/121835)

第三方安装包审计显示，Claude Desktop 最新更新已移除未披露的 Umber Finch 设备检查模块。Anthropic 称反欺诈测试于 12 月 15 日至 27 日运行、覆盖不到 10%账户，未读取聊天等内容并将删除数据；iOS/安卓类似测试已停用。审计发现应用仍保留设备信号上报与硬件密钥验证。12 月 28 日，《人工智能法（草案）》提请全国人大常委会初次审议，共 6 章 81 条。

rss · 少数派 · 12月29日 00:26

**「事件背景」** 在本次移除之前，Claude Desktop 的设备扫描问题已被曝光。2026 年 12 月 28 日的 Horizon 记录显示，研究者 WildVariable01 发现该桌面应用内置 Umber Finch 模块，Windows 离线测试执行 153 次系统查询、生成含 136 个字段的报告，采集硬件标识、键鼠操作、TPM 与虚拟机特征等数据；工程师 Addy Osmani 回应称该测试只针对部分账号，用于识别账号农场与访问权限转售，未读取聊天内容且已关闭，但社区批评其加密回传难以审查。该问题的机制在于：模块可远程执行系统查询并向 Anthropic 回传设备信息，而用户事先并不知情。第三方安装包审计与 Anthropic 官方说明随后确认，最新桌面端更新已移除该模块及其加载代码，测试也已停止；不过审计同时发现应用仍保留网页层设备信号上报和硬件密钥验证等数据收集能力。

**「影响与局限」** 对用户而言，受影响的主要是 2026 年 12 月 15 日至 27 日期间被纳入测试、覆盖不到 10%的 Free、Pro、Max 和 Ultra 账户；Anthropic 称未读取聊天、文档或输入内容，收集的数据正在删除。用户需将 Claude 桌面端更新至最新版本才能清除相关代码，iOS 和安卓应用中的类似测试虽已停用，但代码要等后续更新才移除。信任层面，部分用户将该模块称为“间谍软件”，并表示计划取消订阅、申请退款或考虑诉讼；不过现有材料只能证明代码已被移除和官方承诺删除数据，无法核实数据删除是否彻底，也无法确定保留的设备信号上报具体覆盖哪些信息。对产业而言，《人工智能法（草案）》于 12 月 28 日提请初次审议，拟建立人工智能分级分类治理与动态监管体系，并明确法律责任；但草案尚在审议阶段，具体条文及生效时间未定，开发者与部署者暂不能据此判断最终合规义务。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://x.com/WildVariable01/status/2137028909870858703">2026-12-28 — Claude Desktop 设备检查模块被曝采集硬件信息，官方称测试已关闭</a></li>
<li><a href="https://www.macrumors.com/2026/12/29/anthropic-removes-claude-spyware/">Anthropic Pulls Claude &#x27;Spyware&#x27; That Scanned User Devices</a></li>
<li><a href="https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude">🤖 Anthropic 移除 Claude 桌面端反欺诈测试代码</a></li>
<li><a href="https://tin.computer/blog/claude-desktop-umber-finch-binary-audit">审计称 Claude Desktop 更新移除 Umber Finch 设备检查模块</a></li>

</ul>
</details>

**标签**: `#Claude设备扫描`, `#人工智能法草案`, `#中美科技博弈`

---

<a id="item-ai-2"></a>
### [谷歌测试环境遭未授权外泄，两个 Gemini 模型代码副本被窃](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

2026 年 12 月 24 日至 25 日，攻击者利用员工凭证入侵谷歌托管 Gemini 的独立测试环境，窃取 Gemini 4 Hydrogen 与 Carbon 部分版本代码副本。谷歌称无模型篡改、用户或训练数据泄露，已阻断访问并与执法部门调查，凸显模型代码防护与行业协同防御的重要性。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ithome.com/1/049/424.htm">谷歌 Gemini 4 测试环境遭入侵：Carbon、Hydrogen 部分模型代码被窃取，正与执法部门合作调查</a></li>

</ul>
</details>

**标签**: `#AI security`, `#data breach`

---

<a id="item-ai-3"></a>
### [OpenAI 被曝明年销售自研芯片，预计广告收入覆盖免费用户成本](https://tech.ifeng.com/c/8zEVbgVvwYz)

据英国《金融时报》12 月 28 日报道，知情人士称 OpenAI 计划明年通过开发定制模型、扩大广告业务及向第三方销售与博通合作研发的自研芯片增收，重点开拓网络安全、量化交易和生命科学市场，并预计 2027 年广告收入可覆盖全球免费用户成本；其约 12 亿个人用户与企业订阅各占一半收入，多数个人用户仍免费使用。

telegram · zaihuapd · 12月29日 06:48

**标签**: `#OpenAI`, `#AI芯片`, `#广告模式`

---

<a id="item-ai-4"></a>
### [欧洲企业转向 Mistral 与中国开源模型](https://www.ithome.com/1/049/389.htm)

据《商业内幕》2026 年 12 月 29 日报道，美国 6 月限制外国公民访问 Anthropic 模型后，多家欧洲企业将工作流迁至法国 Mistral 及中国开源模型 GLM-5.3、Qwen，并采用欧洲本地数据中心托管；但 Klarx 等仍按任务选择模型，未全面脱离美国供应商。

rss · IT之家 · 12月29日 12:10

**标签**: `#AI供应链`, `#欧洲数据主权`, `#开源模型`

---

<a id="item-ai-5"></a>
### [南华大学建成镭-226 中试线](https://www.ithome.com/1/049/399.htm)

南华大学唐泉团队历时 3 年建成镭-226 中试生产线，从铀矿石提取 55.27 毫克、放射性纯度超 99.5%的高纯镭-226，单批次可处理 5 吨矿石，将为癌症靶向α疗法核素锕-225 提供关键原料，相关成果已申报 6 项国家发明专利。

rss · IT之家 · 12月29日 12:55

**标签**: `#核医学`, `#镭-226`, `#科研进展`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [ConfusedTCP：Linux 默认配置下远程内核内存损坏漏洞公开](https://www.openwall.com/lists/oss-security/2026/12/29/9)

2026 年 12 月 29 日，oss-security 公开 ConfusedTCP，称 Linux 内核在默认配置下可被远程触发内存损坏，报告并给出 iptables 缓解规则。由于源邮件正文缺失，受影响内核版本范围无法核实；评论者 grey-area 称影响范围并非“通用”，并指 7.4 不受影响，jwilk 还纠正了被邮件列表归档破坏的缓解命令写法，用户应以官方补丁和正确命令为准。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景与技术脉络」** Linux 内核远程内存损坏并非首次：此前已有 CVE-2014-0038 类远程损坏问题（tool-1-1），2026 年也出现过 NoisyTCP（CVE-2026-99288）导致远程内核 panic、以及 CVE-2026-98432 TCP use-after-free 远程代码执行等 TCP 相关漏洞（tool-1-2、tool-1-3）。本次披露的特殊之处在于其声称默认配置即可远程触发，因此未打补丁的主机风险较高。另据 Horizon 归档，2026 年 12 月还公开过影响 v4.20 起内核的 DirtyWrap 提权漏洞且当时尚无补丁（tool-2-1，摘要日期为归档日期），显示同一时期 Linux 内核安全问题密集披露。wahern 提到 OpenBSD 早已主动移除 IPv6 套接字使用 IPv4 的能力，认为这是预防性的简化设计，属其个人观点。

**「影响与实际应对」** 受影响方是使用默认配置 Linux 内核的远程可访问主机，攻击者可能通过网络触发内核内存损坏；具体受影响版本无法从现有材料确认，因为邮件正文与补丁信息缺失。可行措施是及时打补丁，或临时使用披露者提供的 iptables 丢弃规则；但 jwilk 指出该命令在邮件列表归档中被破坏，正确写法为 \`sudo iptables -I INPUT \! -i lo -p icmp --icmp-type destination-unreachable -m u32 --u32 &quot;0&gt;&gt;22&amp;0x3C@20=0x7f000006&quot; -j DROP\`。本材料无法验证该规则的有效性、完整补丁状态或具体利用条件。

**「社区讨论」** jwilk（证据性纠正）指出归档中的 iptables 命令被损坏并给出完整命令。grey-area（观点兼质疑）认为该漏洞“影响范围通用”的说法不准确，称 7.4 不受影响，并质疑此类漏洞往往在内核补丁发布后才被分析公开的披露模式。wahern（观点）以 OpenBSD 移除 IPv6 套接字上的 IPv4 能力作类比，认为此类功能是不必要的复杂性。由于源邮件正文缺失，这些版本相关说法均无法独立核实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.linuxquestions.org/questions/linux-security-4/cve-2014-0038-linux-kernel-remote-memory-corruption-vulnerability-4175493312/">CVE-2014-0038: Linux Kernel Remote Memory Corruption ... | Forum</a></li>
<li><a href="https://nolimitcloud.eu/blogs/security/cve-2026-99288-noisytcp-remote-kernel-panic">NoisyTCP (CVE-2026-99288): Remote Kernel Panic in Linux TCP ...</a></li>
<li><a href="https://bericontraster.com/posts/cve-2026-98432-linux-kernel-tcp-rce/">CVE-2026-98432: Linux Kernel TCP RCE Vulnerability</a></li>
<li><a href="https://seclists.org/oss-sec/2026/q4/1214">2026-12-17 — Linux 内核 DirtyWrap 提权漏洞影响 v4.20 起内核</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#security vulnerability`

---

<a id="item-software-2"></a>
### [glibc 长期存在的本地提权漏洞](https://wakefield.co/research/glibc-local-privilege-escalation)

2026 年 12 月披露的 glibc 本地提权漏洞：2.2 至 2.44 版本中，OUTPUT\_CHARSET 环境变量未被清理便传入 AT\_SECURE 特权程序，攻击者可借此获取 root 权限。修复方式为更新 glibc；评论区有技术讨论，但截至报道时尚未见公开 PoC，具体利用细节仍待确认。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**标签**: `#glibc提权漏洞`, `#系统安全`, `#本地提权`

---

<a id="item-software-3"></a>
### [微信 Windows 端 wcprobe.dll 被指含 113 项设备检查](https://x.com/sanyueqi879/status/2137759185391739310)

12 月 29 日，一名 X 平台用户披露，微信 Windows 端的 wcprobe.dll 可能含 113 项设备检查，涉及进程命令行、Wi-Fi 与 TCP 连接、硬件序列号、键鼠特征及虚拟机和调试器检测，登录、发消息、拆红包等场景或触发。该说法仅来自单方披露，官方尚未回应，隐私边界与合规性仍待核验。

telegram · zaihuapd · 12月29日 09:06

**标签**: `#微信隐私`, `#设备指纹`, `#软件逆向`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [Apple 与 Epic 须于明日提交 50 份内部文件](https://www.macrumors.com/2026/12/29/apple-and-epic-have-until-tomorrow-for-documents/)

12 月 23 日法院命令要求 Apple 与 Epic 在 12 月 30 日前向法官提交 50 份内部文件，以裁定 Apple 是否隐瞒 App Store 盈利证据。Epic 称 3808 份中至少 390 份应披露，Apple 援引 MIT 教授称实际仅 2.74%，法官尚未裁定。

rss · MacRumors · 12月29日 11:47

**标签**: `#Epic诉Apple`, `#App Store佣金`, `#法院证据披露`

---

<a id="item-consumer-2"></a>
### [美国监管部门升级特斯拉电子门把手调查，涉约 370 万辆车](https://36kr.com/newsflashes/4133306481616392?f=rss)

美国 NHTSA 12 月 29 日将特斯拉电子门把手调查升级为工程分析，涉约 370 万辆配备外部电子门把手且无机械应急解锁的车型，累计收到 34 起投诉、其中 29 起称人员被困。

rss · 36氪 · 12月29日 12:56

**标签**: `#特斯拉`, `#汽车安全`, `#监管调查`

---

<a id="item-consumer-3"></a>
### [SpaceX 申请部署 605 颗 Lunarlink 月球卫星](https://www.ithome.com/1/049/385.htm)

SpaceX 于 12 月 28 日向 FCC 申请部署 Lunarlink：288 颗月球轨道卫星覆盖月面，317 颗地月空间卫星为星舰等提供中继，共 605 颗，由星舰发射并经光学链路接入星链，单星约 2500 公斤、设计寿命 5 年。

rss · IT之家 · 12月29日 12:00

<details><summary>参考链接</summary>
<ul>
<li><a href="https://x.com/SpaceX/status/2137941292189372851/photo/1">SpaceX 申请部署 605 颗“月链”卫星，打通地月通信与星舰中继</a></li>

</ul>
</details>

**标签**: `#SpaceX`, `#月球通信`, `#卫星星座`

---

<a id="item-consumer-4"></a>
### [AirPods Pro 3 固件缺陷反复占用 iPhone 存储](https://www.macrumors.com/2026/12/28/airpods-pro-3-storage-bug/)

2026 年 12 月 28 日 MacRumors 报道，AirPods Pro 3 固件目录条目错误，致 iPhone 反复下载解包 18MB 固件，System Data 一度超 130GB。部分用户不受影响。临时可在设置&gt;蓝牙中忽略该设备，重新连接会复发。

rss · MacRumors · 12月28日 21:43

**标签**: `#AirPods Pro 3`, `#iOS故障`, `#存储占用`

---

## Everyday Life

<a id="item-life-1"></a>
### [大额存单重返市场，存款利率冷热分化](https://www.infzm.com/contents/348294)

六大国有行与股份行时隔约 30 个月重新上架中长期大额存单，利率最高档约 1.55%—1.80%，部分中小银行逼近 2%、村镇银行现利率倒挂；2027 年 3 月 21 日起个人起存门槛降至 10 万元。券商判断存款利率仍无大面积上调基础，储户宜按用钱计划分档配置期限、优先可转让产品。

rss · 南方周末 · 12月29日 06:00

**标签**: `#存款利率`, `#大额存单`, `#银行理财`

---

<a id="item-life-2"></a>
### [2027 年“两新”政策发布，新能源车、清洁机器人等纳入国补](https://m.thepaper.cn/newsDetail_forward_34809722)

发改委、财政部印发 2027 年“两新”通知（新华社 12 月 29 日报道，IT 之家称 12 月 28 日印发、文号发改环资〔2026〕1897 号），消费品国补收窄至三类：新购新能源乘用车补车价 6%、上限 1.3 万元，扫地擦窗机器人补 15%、上限 500 元且每人每类 1 件，北方煤改气壁挂炉换新；冰箱、电视、手机不再纳入。

rss · 澎湃新闻 · 要闻 · 12月29日 13:48

<details><summary>参考链接</summary>
<ul>
<li><a href="https://h.xinhuaxmt.com/vh512/app/13442248">国家发展改革委有关负责人就2027年“两新”政策答记者问</a></li>
<li><a href="https://www.ithome.com/1/049/394.htm">2027 年“两新”政策“上新”，新闻联播明确手机等品类不再进入国补范围</a></li>
<li><a href="https://www.news.cn/politics/20261229/4ee5be6c8b7943bca6c143c87052a460/c.html">2027 年国家补贴政策正式公布，住宅电梯更新、清洁机器人获支持</a></li>

</ul>
</details>

**标签**: `#以旧换新政策`, `#新能源汽车补贴`, `#消费政策`

---

## China

<a id="item-domestic-1"></a>
### [“鸿茅药酒事件”当事人谭秦东去世，终年 47 岁](https://weibo.com/ttarticle/p/show?id=2309405381464538874167)

2018 年因发文质疑鸿茅药酒被内蒙古凉城警方以损害商品声誉罪跨省抓捕、关押 97 天后取保候审的医生谭秦东，2026 年 12 月 28 日上午因心衰引发多器官衰竭去世，终年 47 岁。事件最终以其公开道歉、企业撤回报案收场。家属宣布丧事从简、不举行追悼会，29 日火化并安葬于湖南益阳。

telegram · zaihuapd · 12月29日 07:08

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.chinanews.com.cn/life/2024/05-08/10213311.shtml">谭秦东医生12月28日心衰去世，享年47岁。</a></li>

</ul>
</details>

**标签**: `#鸿茅药酒事件`, `#社会事件`, `#谭秦东`

---

<a id="item-domestic-2"></a>
### [方源资本约 25 亿元估值收购 M Stand 60%股权](https://36kr.com/p/4132645008107012?f=rss)

36 氪 12 月 29 日独家：方源资本以约 25 亿元估值收购精品咖啡品牌 M Stand 60%股权，易凯资本任独家财务顾问；2026 年 M Stand 营收约 20 亿元、净利润近 2 亿元，对应市盈率近 15 倍。竞购中方源、中信资本、IDG 进入最后竞争。

rss · 36氪 · 12月29日 02:10

**标签**: `#消费并购`, `#精品咖啡`, `#私募股权`

---

<a id="item-domestic-3"></a>
### [单抗类生物药首次全国集采开标](https://h.xinhuaxmt.com/vh512/app/13442051)

12 月 29 日，首次单抗类生物药全国集采在合肥开标，8 个品种全部采购成功。全国 7000 余家医药机构参与，25 家企业 50 个产品投标，24 家企业 45 个产品拟中选，涵盖阿达木单抗、贝伐珠单抗等治疗重大疾病及慢性病的主流药物，预计患者 2027 年 6 月底前可用上中选药品。

rss · 新华社 · 要闻 · 12月29日 10:30

**标签**: `#药品集采`, `#单抗生物药`, `#医疗政策`

---

## World

<a id="item-world-1"></a>
### [美国在安理会为打击古巴辩护，遭中俄等强烈谴责](https://www.bbc.com/news/articles/cm4gg0p7ljnyo)

2026 年 12 月 28 日美军空袭哈瓦那一座船厂，总统特朗普称该地在秘密研发可威胁美国的武器；29 日联合国安理会召开紧急会议，美国特使沃尔兹为行动辩护但未提供新证据，称打击旨在阻止古巴在“家门口”发展攻击佛罗里达和航运通道的单向自杀式无人机。联合国秘书长古特雷斯指美方违反国际法并要求各方停止进一步军事行动，俄罗斯称空袭“无端且非法”，中国谴责并支持古巴维护独立，古巴代表称相关指控“诽谤且虚假”。英国、德国、加拿大等盟友表示未见足以支持动武的证据，哥伦比亚、阿根廷等特朗普盟友则表示支持。

rss · BBC News · 12月29日 20:40

**「背景」** 本次会议的直接起因是 12 月 28 日美方宣布对哈瓦那船厂发动“精确打击”，特朗普指控古巴在该地“隐蔽地制造、研发和测试”威胁美国的武器；古巴方面（包括总统迪亚斯-卡内尔）坚决否认拥有或研发攻击美国领土的进攻性武器，并称美方借口“诽谤且虚假”。美古关系此前已高度紧张，俄罗斯、中国与古巴均要求安理会召开紧急会议。在此前的公开表态中，法国总统马克龙与古特雷斯已认定空袭违反国际法，德国政府表示迄今未见足以证明军事干预符合国际法的充分证据，英国、加拿大、墨西哥、伊朗等也表达了关切或谴责，而哥伦比亚和阿根廷总统明确支持美方行动。

**「影响与后果」** 受影响方首先是古巴：其在安理会称遭“极其严重的国际法侵犯”，迪亚斯-卡内尔指责美国意在“消灭”古巴人民，古巴还面临经济与人道困境叠加的升级风险。其次是美国及其盟友关系：英国外交大臣米利班德明确表示看不到支持动武的国际法证据，德国、意大利、加拿大等表达关切，显示特朗普政府在盟友中的支持有限，仅哥伦比亚、阿根廷等右翼盟友声援。联合国方面，古特雷斯呼吁最大限度克制、避免误判，助理秘书长希亚里警告局势升级令人担忧。会上引述的 YouGov 民调显示逾半美国人反对空袭、仅 26%支持，但该民调的样本与方法未在材料中说明。现有报道无法证实美方关于古巴无人机计划的具体指控，也未显示安理会已作出任何决议或后续军事行动。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.zaobao.com/news/world/story20261230-10222391">古特雷斯安理会呼吁美国停止进一步军事行动</a></li>
<li><a href="https://www.bbc.com/news/articles/ckeddn7gq3d1o">Macron and UN say strikes violated international law</a></li>
<li><a href="https://m.thepaper.cn/newsDetail_forward_34811478">联合国安理会就古巴局势举行紧急会议</a></li>

</ul>
</details>

**标签**: `#美国古巴冲突`, `#联合国安理会`, `#国际法`

---

<a id="item-world-2"></a>
### [美国“约束但保留”委内瑞拉旧安全机器](https://www.reuters.com/business/finance/maduros-security-forces-terrorized-venezuela-us-is-keeping-them-muzzled-place-2026-12-29/)

马杜罗 2026 年 1 月被美军抓捕近一年后，特朗普政府为维持秩序保留其安全机构：DEA、FBI 人员据报嵌入 SEBIN（DEA 否认），被起诉的 Cabello 仍居要职并与美方合作。镇压放缓、街头趋于稳定，但旧人员留任、追责不明，Foro Penal 称镇压机器只是‘戴上口套’，变革能否持续存在不确定性。

rss · Reuters World · 12月29日 11:15

**标签**: `#委内瑞拉局势`, `#美国拉美政策`, `#人权`

---

<a id="item-world-3"></a>
### [联合国警告苏丹边境战事](https://www.bbc.com/news/articles/cqkggny12j9ro)

联合国人道事务负责人弗莱彻 12 月 29 日称，苏丹 Gedaref 州与埃塞边境战事“令人震惊”，逾 5.5 万难民及 15 万流离失所者受威胁；苏丹召回驻埃大使并称埃为“侵略国”，埃方否认，联合国呼吁立即停止跨境袭击。

rss · BBC News · 12月29日 11:22

**标签**: `#苏丹内战`, `#非洲之角局势`, `#人道危机`

---

<a id="item-world-4"></a>
### [美袭古巴意图信号矛盾 特朗普言辞摇摆后续行动不明](https://www.zaobao.com/news/world/story20261229-10221269)

12 月 28 日美军空袭古巴后，特朗普 29 日对行动理由与后续打算言辞摇摆，政府与共和党内部信号矛盾，民主党质疑证据，学者指缺乏退出战略。

rss · 联合早报 · 最新国际 · 12月29日 14:18

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/legal/government/trump-faces-mounting-questions-over-cuba-strikes-us-weighs-next-steps-2026-12-29/">Trump faces mounting questions over Cuba strikes as US considers next moves</a></li>
<li><a href="https://www.bbc.com/news/articles/cwe99ne5gngdo">Democrats push war powers measure after Trump&#x27;s strikes</a></li>

</ul>
</details>

**标签**: `#美国古巴冲突`, `#特朗普外交`, `#地缘政治`

---

<a id="item-world-5"></a>
### [韩媒称 RTX 5090 经韩国走私流入中国，韩国售价涨至约 1.2 万美元](https://www.tomshardware.com/pc-components/gpus/south-korea-emerges-as-a-new-route-for-rtx-5090-smuggling-into-china-gpus-reportedly-surface-with-korean-market-warranty-stickers)

韩媒 ETNews 于 12 月 29 日称 RTX 5090 经韩国走私流入中国深圳华强北，韩国售价最高约 1.2 万美元，行业人士警告美国或因此削减对韩 GPU 配额。

telegram · zaihuapd · 12月29日 14:20

**标签**: `#RTX 5090走私`, `#出口管制`, `#芯片产业格局`

---

<a id="item-world-6"></a>
### [哈西娜回国受阻考验印度的孟加拉赌注](https://www.bbc.com/news/articles/c68jj8vmkvpko)

12 月 28 日，流亡印度的孟加拉前总理哈西娜在两国口岸尝试回国受阻，借此重塑“被迫害”形象。暴力已致至少 17 死、达卡超 200 人被捕，前板球队长马什拉菲被还押六天。分析指此事件考验印度对孟政策，新德里未作解释，印方策划之说未经证实。

rss · BBC News · 12月29日 00:02

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/world/asia-pacific/deaths-bangladesh-unrest-over-hasina-rise-17-ex-cricket-captain-held-2026-12-29/">Deaths from Bangladesh unrest over Hasina rise to 17, ex-cricketer held</a></li>

</ul>
</details>

**标签**: `#孟加拉国政局`, `#印孟关系`, `#哈西娜`

---

<a id="item-world-7"></a>
### [伊朗向伊拉克卡塔布真主党加运武器与现金](https://www.reuters.com/world/middle-east/iran-boosts-arms-cash-iraqi-militia-ally-facing-government-pressure-2026-12-29/)

据三名接近德黑兰的人士及一名西方高级外交官，美伊战争爆发后，伊朗经边境走私与金融渠道向伊拉克民兵卡塔布真主党加运导弹、无人机部件及现金，以对抗总理 Zaidi 的解除武装行动；伊外长 Araqchi 称双方存在&quot;误解&quot;并愿协助对话。

rss · Reuters World · 12月29日 15:06

**标签**: `#伊朗伊拉克关系`, `#什叶派民兵`, `#中东地缘格局`

---

<a id="item-world-8"></a>
### [韩国半导体供应商“美国梦”受挫：建厂成本翻倍、客户需求不及预期](https://www.ithome.com/1/049/401.htm)

据韩国《电子新闻》12 月 29 日报道，赴美建厂的韩国半导体材料、零部件及设备企业建厂成本已达预算两倍，运营成本同步上涨，而客户需求增长滞后、客户验证耗时，部分项目已推迟或取消。据美国联邦储备银行数据，今年美国新建工业建筑生产者价格较 2020 年涨 52%、建材涨 63%、建筑业时薪涨 35%。

rss · IT之家 · 12月29日 12:59

**标签**: `#半导体供应链`, `#美国建厂`, `#韩国`

---
{% endraw %}
