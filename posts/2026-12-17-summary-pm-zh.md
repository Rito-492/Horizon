---
layout: default
title: "Horizon Summary: 2026-12-17 晚报 (ZH)"
date: 2026-12-17 18:36:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 301 条内容中筛选出 15 条重要资讯。

---

**AI 与技术前沿**
1. 【重点关注】[Google 发布 Gemini Live 1 与 Gemini Live Duplex 1](#item-ai-1) ⭐️ 7.5/10
2. 【重点关注】[Meta 发布 Muse Video 2，报道列称其居多项视频榜单首位](#item-ai-2) ⭐️ 7.5/10
3. 【快讯】[腾讯混元发布混元图像 3.5，面向专业视觉设计](#item-ai-3) ⭐️ 7.0/10

**编程与开源**
1. 【重点关注】[Linux 内核 DirtyWrap 提权漏洞影响 v4.20 起内核](#item-software-1) ⭐️ 8.0/10
2. 【快讯】[PgBouncer 1.26.2 修复 10 个 CVE](#item-software-2) ⭐️ 8.0/10

**消费科技**
1. 【快讯】[绿联 ZFS 存储模式开启公测招募，仅限 DXP 机型](#item-consumer-1) ⭐️ 6.5/10
2. 【快讯】[赛力斯 AIROB 首款消费级四足机器人 Brio 首秀](#item-consumer-2) ⭐️ 6.0/10

**技术博客与思考**
1. 【深度阅读】[用 pymobiledevice3 逆向 iOS「系统数据」存储](#item-blog-1) ⭐️ 7.5/10

**生活与服务**
1. 【重点关注】[涉“幽灵外卖”，快手平台被罚没 4.17 亿元](#item-life-1) ⭐️ 8.5/10
2. 【快讯】[17 家平台金融营销整改情况通报，8 家被指不到位](#item-life-2) ⭐️ 7.0/10
3. 【快讯】[言短意长｜高铁电子发票 180 天开票时限的三层规则出处与旅客诉讼](#item-life-3) ⭐️ 7.0/10

**国内社会**
1. 【重点关注】[全球碳计划预测 2026 年中国碳排放或现 2016 年以来首次下降](#item-domestic-1) ⭐️ 6.5/10
2. 【快讯】[上海警方披露两起“回流药”跨省贩售案](#item-domestic-2) ⭐️ 6.5/10
3. 【快讯】[国家移民管理局推出 6 项措施支持海南自贸港，新增 20 国免签入境](#item-domestic-3) ⭐️ 6.5/10

**国际动态**
1. 【快讯】[美参议院通过网联汽车法案 尚待签署](#item-world-1) ⭐️ 7.0/10

---

## AI 与技术前沿

<a id="item-ai-1"></a>
### [Google 发布 Gemini Live 1 与 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 7.5/10

Google 发布实时全双工语音模型 Gemini Live 1 与 Gemini Live Duplex 1，可在 AI Studio 体验。Hacker News 有用户称测试数分钟后音频滞后、文字转写超前；另有人复现外放时模型听到自身声音。讨论亦提及账户锁号顾虑。

hackernews · acossta · 12月16日 20:07 · [社区讨论](https://news.ycombinator.com/item?id=50925298)

**标签**: `#gemini`, `#google`, `#voice-ai`, `#full-duplex-speech`, `#real-time-ai`

---

<a id="item-ai-2"></a>
### [Meta 发布 Muse Video 2，报道列称其居多项视频榜单首位](https://www.ithome.com/1/043/500.htm) ⭐️ 7.5/10

据 IT 之家 12 月 17 日报道，Meta 于当地时间 16 日发布 Muse Video 2 和 Muse Image 2。前者可生成 4 至 30 秒的 720p 视频并同步生成音频，报道列称其在 Arena 三项视频榜居首、Artificial Analysis 六项中获五项、Intelligence 文生视频榜居首。相关榜单表现尚待独立验证。

rss · IT之家 · 12月17日 07:37

**标签**: `#video generation`, `#Meta`, `#AI models`, `#benchmarks`, `#text-to-video`

---

<a id="item-ai-3"></a>
### [腾讯混元发布混元图像 3.5，面向专业视觉设计](https://mp.weixin.qq.com/s/-QoneSVOidO5HAzHU0A8yg) ⭐️ 7.0/10

腾讯混元发布混元图像 3.5，支持文生图、2K 分辨率及多轮编辑，已上线元宝与腾讯云 API，2K 图 0.20 元/张；官方称内部盲测提升超 30%，未经独立验证。

telegram · zaihuapd · 12月17日 08:59

**标签**: `#text-to-image`, `#image-editing`, `#generative-ai`, `#Tencent-Hunyuan`

---

## 编程与开源

<a id="item-software-1"></a>
### [Linux 内核 DirtyWrap 提权漏洞影响 v4.20 起内核](https://seclists.org/oss-sec/2026/q4/1214) ⭐️ 8.0/10

据披露，Linux 内核 DirtyWrap 提权漏洞影响 v4.20 及之后多数内核，含可用 PoC；披露者称可在 Ubuntu 22.04/24.04 上从默认 Docker 容器逃逸至主机 root，有评论者对其原理存疑。截至 2026-12-17 尚无补丁，Android 通常未启用 kTLS，BSD 情况未明。

hackernews · MarcScott · 12月17日 00:04 · [社区讨论](https://news.ycombinator.com/item?id=50928210)

**标签**: `#linux-kernel`, `#privilege-escalation`, `#security-vulnerability`, `#docker-escape`, `#ktls`

---

<a id="item-software-2"></a>
### [PgBouncer 1.26.2 修复 10 个 CVE](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) ⭐️ 8.0/10

据 2026 年 12 月 17 日 Hacker News 帖，PgBouncer 1.26.2 修复 10 个 CVE，含 md5 密码认证绕过问题，评论者称该问题已存在约 13 年。

hackernews · wondersky · 12月17日 01:12 · [社区讨论](https://news.ycombinator.com/item?id=50928992)

**标签**: `#pgbouncer`, `#security`, `#cve`, `#postgresql`, `#open-source`

---

## 消费科技

<a id="item-consumer-1"></a>
### [绿联 ZFS 存储模式开启公测招募，仅限 DXP 机型](https://www.ithome.com/1/043/597.htm) ⭐️ 6.5/10

绿联宣布 UGOS 存储管理器 ZFS 模式公测招募，2026 年 12 月 31 日截止、18 日起推送，仅支持 DXP 机型，需 1-2 块闲置硬盘，覆盖建池、快照及升级兼容测试。

rss · IT之家 · 12月17日 09:32

**标签**: `#NAS`, `#ZFS`, `#UGOS`, `#存储`, `#公测`

---

<a id="item-consumer-2"></a>
### [赛力斯 AIROB 首款消费级四足机器人 Brio 首秀](https://www.ithome.com/1/043/534.htm) ⭐️ 6.0/10

据 IT 之家报道，赛力斯 AIROB 在 2026 火山引擎大会发布首款消费级四足机器人 Brio，搭载豆包模型、采用轮足设计，目前仅亮相，未公布价格、上市时间与配置。

rss · IT之家 · 12月17日 08:27

**标签**: `#四足机器人`, `#具身智能`, `#消费级硬件`, `#豆包模型`, `#产品发布`

---

## 技术博客与思考

<a id="item-blog-1"></a>
### [用 pymobiledevice3 逆向 iOS「系统数据」存储](https://sebastian.io/blog/tracking-ios-storage-system-data) ⭐️ 7.5/10

博客作者 skimberk1 通过 pymobiledevice3 和 iOS 反馈（Feedback）App 生成的文件系统元数据报告，逆向分析了 iOS 设置中不透明的「系统数据」（System Data）究竟统计了哪些内容，为长期困扰用户的存储占用谜题提供了具体方法论。该文在 Hacker News 获得 222 分、72 条评论，读者跟帖复现并补充了 APFS 快照行为的解释：APFS 大量采用写时复制（copy-on-write），快照之间可去重，因此「空闲空间」和「删除」变得模糊——文件在引用它的所有快照消失前并不真正释放。需要说明的是，这是个人技术调查而非 Apple 官方披露，文中方法也存在可用性限制，例如有读者反馈反馈 App 生成报告后只显示文件名和大小、缺少分享按钮。

hackernews · skimberk1 · 12月16日 16:00 · [社区讨论](https://news.ycombinator.com/item?id=50921498)

**「背景」** iOS 的「设置 &gt; 通用 &gt; iPhone 储存空间」只把占用归入「系统数据」这一笼统分类，不列出具体文件，用户长期难以查明其构成。本次分析所用的 pymobiledevice3 是一个纯 Python 实现、可在 Windows、Linux 和 macOS 上与 iPhone/iPad 交互的工具，提供文件系统访问与诊断数据读取等命令，这正是作者提取逐文件大小、还原「系统数据」明细所依赖的途径。

**「对存储受限用户的实际影响」** 长期受「系统数据」膨胀困扰的用户可尝试用 pymobiledevice3 拉取文件系统元数据报告（有读者验证可通过 \`pymobiledevice3 crash pull\` 获取），以定位实际占用来源，而非反复全盘抹掉并恢复——有评论称抹掉重装只能短暂缓解，之后占用会重新涨回。同时，因 APFS 快照会延迟空间释放，删除文件或卸载应用未必立即反映为可用空间增加。

**「读者讨论：复现方法与 APFS 快照解释」** prattmic 称赞文章解决了对 System Data 缺乏透明度的长期困扰，但报告称备用方法不可用——反馈 App 只显示归档文件名和大小、无分享按钮，不过他验证了用 \`pymobiledevice3 crash pull\` 仍可取到报告。TazeTSchnitzel 补充了技术背景，指出 APFS 的写时复制与快照机制让「空闲空间」和「删除」变得复杂：文件须等所有引用它的快照消失才真正删除，另有后台清理进程；另有读者（pgib、theryan）反映 128GB 机型上 System Data 与 iOS 长期占用高达约 64GB，属于个人报告而非独立测量。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sebastian.io/blog/tracking-ios-storage-system-data">Detailed View of iOS Storage, including System Data</a></li>
<li><a href="https://daily.dev/posts/what-s-using-all-my-system-data-on-ios--xdpdrp03t">What&#x27;s using all my System Data on iOS? - daily.dev</a></li>
<li><a href="https://github.com/doronz88/pymobiledevice3">GitHub - doronz88/pymobiledevice3: Pure python3 ... pymobiledevice3 · PyPI File System and Data Access | doronz88/pymobiledevice3 | DeepWiki File System and Data Commands | doronz88/pymobiledevice3 ... System &amp; device - pymobiledevice3</a></li>

</ul>
</details>

**标签**: `#ios`, `#storage`, `#apfs`, `#filesystem`, `#reverse-engineering`

---

## 生活与服务

<a id="item-life-1"></a>
### [涉“幽灵外卖”，快手平台被罚没 4.17 亿元](https://content-static.cctvnews.cctv.com/snow-book/index.html?item_id=3951529932942218615) ⭐️ 8.5/10

据央视新闻转述市场监管总局通报，快手平台因未依法审查 3740 家入网餐饮店铺资质，被罚没 4.17 亿元，责令暂停新增网络餐饮外卖店铺业务 3 个月；平台法定代表人和食品安全总监因未履行食品安全管理职责，合计被罚 327.29 万元，涉案店铺已全部下架。总局称将进一步开展网络餐饮食品安全专项治理，从严打击“幽灵外卖”。

telegram · zaihuapd · 12月17日 10:30

**标签**: `#食品安全`, `#幽灵外卖`, `#快手`, `#市场监管`, `#外卖平台`, `#消费者权益`

---

<a id="item-life-2"></a>
### [17 家平台金融营销整改情况通报，8 家被指不到位](https://www.thepaper.cn/newsDetail_forward_34722388) ⭐️ 7.0/10

中国互联网金融协会 12 月 16 日通报，17 家平台开展金融产品营销专项整改，快手、抖音商城、拼多多等 8 家被指整改不到位，须在 15 个工作日内完成整改并报送报告。

rss · 澎湃新闻 · 澎湃质量观 · 12月17日 09:20

**标签**: `#金融监管`, `#消费者权益`, `#互联网平台`, `#信贷营销`, `#行业自律`

---

<a id="item-life-3"></a>
### [言短意长｜高铁电子发票 180 天开票时限的三层规则出处与旅客诉讼](https://www.thepaper.cn/newsDetail_forward_34721519) ⭐️ 7.0/10

报道称 12306 电子发票 180 天开票时限不见于 2024 年 9 月 29 日公告正文，而由同日解读及铁路旅客运输规程层层追加，南京旅客超期无法开票已诉至法院。

rss · 澎湃新闻 · 中国政库 · 12月17日 08:18

**标签**: `#消费者权益`, `#铁路`, `#电子发票`, `#12306`

---

## 国内社会

<a id="item-domestic-1"></a>
### [全球碳计划预测 2026 年中国碳排放或现 2016 年以来首次下降](https://www.reuters.com/sustainability/cop/chinas-carbon-emissions-set-first-fall-decade-early-peak-looks-likelier-2026-12-17/) ⭐️ 6.5/10

全球碳计划预测，2026 年中国化石二氧化碳排放将降 0.9%至 123 亿吨，可能为 2016 年以来首次年度下降；石油、水泥、天然气排放预计分别降 4.6%、6.2%、0.9%，煤炭仍微增 0.3%。专家调查最普遍预计 2028 年达峰，但经济刺激与煤化工扩张仍可能令排放回升。此为预测而非既成事实，对煤电、油气需求预期有参考意义。

telegram · zaihuapd · 12月17日 08:26

**标签**: `#碳排放`, `#气候变化`, `#能源`, `#中国`, `#预测`, `#煤炭`, `#可再生能源`

---

<a id="item-domestic-2"></a>
### [上海警方披露两起“回流药”跨省贩售案](https://www.chinanews.com.cn/sh/2026/12-17/10750386.shtml) ⭐️ 6.5/10

2026 年 12 月 17 日报道，上海警方披露两起医保“回流药”跨省贩售案：药品以三折收购、五折转售，部分网上药店实际存发货点为简陋出租屋。

rss · 中国新闻网 · 社会 · 12月17日 08:42

**标签**: `#医保基金`, `#回流药`, `#警方`, `#药品安全`, `#上海`

---

<a id="item-domestic-3"></a>
### [国家移民管理局推出 6 项措施支持海南自贸港，新增 20 国免签入境](https://www.thepaper.cn/newsDetail_forward_34721540) ⭐️ 6.5/10

国家移民管理局宣布 2026 年 12 月 18 日起在海南实施 4 项、2027 年 2 月 1 日起实施 2 项出入境便利措施，含新增 20 国免签入境、快捷通关、就医停留等。

rss · 澎湃新闻 · 中国政库 · 12月17日 07:01

**标签**: `#海南自贸港`, `#出入境管理`, `#免签政策`, `#口岸通关`, `#公共政策`

---

## 国际动态

<a id="item-world-1"></a>
### [美参议院通过网联汽车法案 尚待签署](https://m.thepaper.cn/newsDetail_forward_34721527?hl=zh-CN) ⭐️ 7.0/10

美参议院 12 月 16 日通过修正版《2026 年网联汽车安全法案》，拟限制中企整车输美至 2042 年，尚待众议院表决及总统签署；外交部敦促美方停止将经贸问题政治化。

telegram · zaihuapd · 12月17日 07:50

**标签**: `#中美关系`, `#汽车出口`, `#立法`, `#网联汽车`, `#贸易限制`

---
{% endraw %}
