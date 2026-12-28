---
layout: default
title: "Horizon Summary: 2026-12-28 晚报 (ZH)"
date: 2026-12-28 17:30:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 310 条内容中筛选出 15 条重要资讯。

---

**本期概览** [美军空袭哈瓦那港军事设施 古巴称将自卫](#item-world-1) · [OpenSSH 10.7 发布：大量修复与默认密钥类型变更](#item-software-1) · [特朗普社交媒体称台湾为中国的一部分](#item-world-2)

**AI Frontiers**
1. 【重点关注】[AI 能力集中与未来锁定的讨论](#item-ai-1)
2. 【重点关注】[中国发现针对 AI 开发环境的木马：窃取凭据并盗用算力](#item-ai-2)
3. 【重点关注】[Claude Desktop 设备检查模块被曝采集硬件信息，官方称测试已关闭](#item-ai-3)
4. 【重点关注】[特朗普拒签芯片出口管制法案但不否决，法案将于 1 月 1 日成法](#item-ai-4)
5. 【重点关注】[OpenAI 被曝拟明年对外销售自研芯片](#item-ai-5)

**Code &amp; Open Source**
1. 【深度阅读】[OpenSSH 10.7 发布：大量修复与默认密钥类型变更](#item-software-1)
2. 【重点关注】[GPU 上解析 JSON：pleasant 算法与对标 simdjson](#item-software-2)

**China**
1. 【重点关注】[黑客借 AI 入侵 50 多家支付机构银企直联账户](#item-domestic-1)
2. 【重点关注】[全国人大常委会会议审议人工智能法草案等多部法律案](#item-domestic-2)

**World**
1. 【深度阅读】[美军空袭哈瓦那港军事设施 古巴称将自卫](#item-world-1)
2. 【深度阅读】[特朗普社交媒体称台湾为中国的一部分](#item-world-2)
3. 【重点关注】[特朗普拟禁止美国向索马里汇款](#item-world-3)
4. 【重点关注】[真主党参谋长在以军空袭中死亡](#item-world-4)
5. 【重点关注】[新加坡首次起诉英伟达风波核心公司 Megaspeed](#item-world-5)
6. 【重点关注】[塞尔维亚总统选举投票结束](#item-world-6)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [AI 能力集中与未来锁定的讨论](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/)

文章论证 AI 能力与资源正集中于少数公司、未来被锁定。有评论以陶哲轩向开放模型提问数学为例，担忧未来仅少数公司雇员可从事研究；另一评论认为平等目标不现实，独立性更可行，关键是随时可切换模型。作者回应称已删减关于前沿模型应属公共领域的章节，或另文讨论。

hackernews · joshstrange · 12月27日 15:02 · [社区讨论](https://news.ycombinator.com/item?id=51074546)

**标签**: `#AI 治理`, `#开放性`, `#产业格局`

---

<a id="item-ai-2"></a>
### [中国发现针对 AI 开发环境的木马：窃取凭据并盗用算力](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml)

国家计算机病毒应急处理中心等机构称发现针对 Windows 的 AI 开发环境木马：伪装系统服务、延时休眠反调试，长期后台用 CPU/GPU 挖矿（7 款程序、30 余币种），窃取 Claude Code、Cursor 等 AI 工具及 18 款浏览器登录凭据，或致信息泄露与损失。

telegram · zaihuapd · 12月28日 06:00

**标签**: `#安全`, `#恶意软件`, `#AI工具`

---

<a id="item-ai-3"></a>
### [Claude Desktop 设备检查模块被曝采集硬件信息，官方称测试已关闭](https://x.com/WildVariable01/status/2137028909870858703)

Claude Desktop 被曝内置 Umber Finch 设备检查模块：Windows 离线测试执行 153 次系统查询、生成 136 字段报告，采集硬件标识、键鼠、TPM 与虚拟机特征等。Addy Osmani 称该测试针对部分账号、用于识别账号农场与转售、未读聊天且已关闭；社区批评加密回传难审查。

telegram · zaihuapd · 12月28日 03:28

<details><summary>参考链接</summary>
<ul>
<li><a href="https://twitter.com/addyosmani/status/2137276318526148657">Anthropic engineer confirms putting a trojan in Claude Desktop</a></li>
<li><a href="https://x.com/addyosmani/status/2137276318526148657">Anthropic 成员称 Claude Desktop 设备检查测试已关闭</a></li>

</ul>
</details>

**标签**: `#Claude`, `#隐私安全`, `#Anthropic`

---

<a id="item-ai-4"></a>
### [特朗普拒签芯片出口管制法案但不否决，法案将于 1 月 1 日成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d)

特朗普 12 月 27 日表示不签署两院全票通过的《2026 年出口管制现代化法案》（较本周早些时候表态反转），但不否决，法案将于 2027 年 1 月 1 日自动生效。法案将 Blackwell 级芯片对华禁令、芯片位置验证、远程算力许可及模型蒸馏纳入法律；中方称将坚决反制，欧盟反对域外条款。

telegram · zaihuapd · 12月28日 01:01

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/cr4ggw79p2qvo">Trump says he will not sign bill that puts tight limits on AI chip exports</a></li>

</ul>
</details>

**标签**: `#芯片出口管制`, `#AI芯片`, `#中美科技`

---

<a id="item-ai-5"></a>
### [OpenAI 被曝拟明年对外销售自研芯片](https://www.ithome.com/1/048/782.htm)

据《金融时报》12 月 28 日报道，OpenAI 拟 2027 年上半年上市，年化营收达 500 亿美元后增速放缓，上季度现金消耗 135 亿美元；公司计划通过扩大广告、向第三方销售与博通合作开发的自研芯片增收，并预计 2027 年广告收入可覆盖全部免费用户成本。

rss · IT之家 · 12月28日 14:25

**标签**: `#芯片`, `#OpenAI`, `#AI产业`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [OpenSSH 10.7 发布：大量修复与默认密钥类型变更](https://www.openssh.org/releasenotes.html)

OpenSSH 10.7 发布。发布说明称其修复数量史无前例，部分涉安全影响；10.6 到 10.7 仅 2.5 个月的提交量已超过 2025 全年。该项目还称这是对经典密码学（有限域、256 位素数域椭圆曲线）不确定性增长的初步应对。默认密钥类型改为 ECDSA P-384，依赖 id\_ed25519 的脚本须显式传入 -t ed25519。社区亦关注 ECDSA nonce 复用等运行时风险（意见，未有结论）。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**标签**: `#security`, `#openssh`, `#cryptography`

---

<a id="item-software-2"></a>
### [GPU 上解析 JSON：pleasant 算法与对标 simdjson](http://chunkofcoal.com/posts/gpu-json/)

文章介绍 GPU 解析 JSON 的算法（pleasant 项目），作者称正用 graph.profile\(\)优化，以对标 simdjson 的吞吐与能效。评论提醒：显存带宽、PCIe 传输与调度延迟是瓶颈，小文档收益有限，未计入传输开销的测量仍不完整。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**标签**: `#GPU`, `#性能优化`, `#开源项目`

---

## China

<a id="item-domestic-1"></a>
### [黑客借 AI 入侵 50 多家支付机构银企直联账户](https://finance.caixin.com/2026-12-26/102519369.html)

据财新报道，50 多家第三方支付机构银企直联端口及结算账户遭黑客借 AI 工具入侵，个别企业被盗划数百万元，最近一波攻击在 12 月 24 日夜间。攻击者利用 ERP、OA 漏洞篡改代码下发伪造划款指令。12 月 25 日央行等发出风险提示，金蝶、用友建议关闭银企直联或启用网银二次审核。汇付天下否认涉事，称已升级验证机制。

rss · 橘鸦AI早报 · 12月28日 01:21

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sspai.com/post/121734">派早报：国补带动销售超 2.4 万亿，将优化实施机制</a></li>

</ul>
</details>

**标签**: `#security`, `#payment`, `#fraud`

---

<a id="item-domestic-2"></a>
### [全国人大常委会会议审议人工智能法草案等多部法律案](https://www.thepaper.cn/newsDetail_forward_34804272)

十四届全国人大常委会第二十六次会议 12 月 28 日在北京举行。国务院首次提请审议人工智能法草案，还提请审议价格法修正草案（整治低价无序竞争）、教师法修订草案等；国有资产法草案三审稿、刑诉法修正草案二审稿经审议后拟提请十四届全国人大五次会议审议。

rss · 澎湃新闻 · 中国政库 · 12月28日 14:20

**标签**: `#人工智能立法`, `#全国人大常委会`, `#立法动态`

---

## World

<a id="item-world-1"></a>
### [美军空袭哈瓦那港军事设施 古巴称将自卫](https://www.zaobao.com/news/world/story20261228-10215428)

特朗普 12 月 28 日凌晨下令美军以 F-35 空袭哈瓦那港军事设施和海军造船厂，称摧毁进攻性无人机与导弹项目、投下 32 枚炸弹，警告古巴勿报复否则更严厉打击；系 1961 年以来美国首次对古巴动武。古巴主席迪亚斯-卡内尔称袭击有限但毫无正当理由，仅一人受伤，否认拥有攻美武器，军队已进入战备并保留自卫权。白宫称情报监控古巴军备数月，但前情报官员阿姆斯特朗称无证据。FAA 禁止 12 月 28 日 14 时前进入古巴空域，欧洲航空安全局建议避开至 2027 年 1 月 4 日。中、俄等国谴责，美两党议员质疑未获国会授权。

rss · 联合早报 · 最新国际 · 12月28日 14:25

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/ckz66p2x3lzeo">What we know so far about US attack on Cuba</a></li>
<li><a href="https://www.reuters.com/world/americas/trump-says-us-military-launched-precision-strike-against-cuba-2026-12-28/">US launches long-threatened attack on Cuban military targets</a></li>
<li><a href="https://www.reuters.com/world/americas/cubans-jolted-out-bed-by-us-military-strikes-havana-port-2026-12-28/">Cubans jolted out of bed by US military strikes on Havana port</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10215683">特朗普谈古巴前景：总得有人接手治理</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216141">美对古巴动武惹众怒 欧洲盟友与中俄齐斥违国际法</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216441">空袭古巴引发共和党内部分歧 民主党议员促切断军费</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216390">古巴主席：军队进入战备状态 将回击任何侵略</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216398">美监控古巴军备数月 前情报官员质疑无人机威胁</a></li>
<li><a href="https://www.reuters.com/live/live-trump-says-us-has-launched-military-strike-against-cuba-2026-12-28/">古巴国家主席迪亚斯-卡内尔称，美国当天对古巴的袭击规模有限，造成一人受伤。</a></li>
<li><a href="https://h.xinhuaxmt.com/vh512/app/13440291">外交部发言人就美国对古巴发动打击答记者问</a></li>
<li><a href="https://www.bbc.com/news/videos/cm0llzyw4p6wo">Frank Gardner: Cuba strike &#x27;hasn&#x27;t come out of nowhere&#x27;</a></li>
<li><a href="https://truthsocial.com/@realDonaldTrump/posts/117862674195337436">美国12月28日凌晨袭击古巴，首都哈瓦那能够听到爆炸声。</a></li>
<li><a href="https://www.bbc.com/news/articles/cm1wweylqrpvo">UK &#x27;concerned&#x27; after US military strike on Cuba</a></li>
<li><a href="https://www.reuters.com/world/americas/miamis-little-havana-erupts-celebration-after-us-strikes-cuba-2026-12-28/">Miami&#x27;s Little Havana erupts in celebration after US strikes on Cuba</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10215482">俄罗斯谴责美国侵略古巴 警告美俄关系或受影响</a></li>

</ul>
</details>

**标签**: `#军事冲突`, `#美古关系`, `#航空安全`

---

<a id="item-world-2"></a>
### [特朗普社交媒体称台湾为中国的一部分](https://www.reuters.com/world/china/trump-calls-taiwan-part-china-social-media-post-2026-12-28/)

12 月 27 日，特朗普在 Truth Social 发文批评一项阻止先进 AI 芯片流入中国的法案，称

rss · Reuters World · 12月28日 12:40

**标签**: `#芯片`, `#台湾`, `#中美关系`

---

<a id="item-world-3"></a>
### [特朗普拟禁止美国向索马里汇款](https://www.bbc.com/news/articles/cqm223kp3py8o)

特朗普 12 月 27 日称将签署行政令禁止美国向索马里汇款，称资金流入恐怖分子手中；生效时间与豁免不明。侨汇每年约 20 亿美元、占 GDP 约 25%（美国务院 2025 年报告），是家庭主要收入。索马里使馆警告将影响数百万家庭；索政府已加强反洗钱合规。

rss · BBC News · 12月27日 21:44

**标签**: `#美国政策`, `#索马里`, `#侨汇`

---

<a id="item-world-4"></a>
### [真主党参谋长在以军空袭中死亡](https://www.bbc.com/news/articles/cw5yy4l24873o)

以色列军方称 12 月 26 日晚空袭黎巴嫩山省，击毙真主党参谋长阿布·伊萨；若证实，他将是 2023 年 10 月以来第三名被以军击杀的真主党军事负责人。黎卫生部称 3 月以来至少 4390 人死于以方袭击。

rss · BBC News · 12月27日 17:51

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.news.cn/20261227/b68b960b9fb849788d5240879dac9a66/c.html">以色列军队12月26日晚对黎巴嫩山省多海特霍斯地区一处住宅公寓发动空袭，造成3人死亡、多人受伤。真主党高级军事指挥官阿布·伊萨在袭击中死亡。 （新华社）</a></li>

</ul>
</details>

**标签**: `#军事冲突`, `#中东局势`, `#以色列`

---

<a id="item-world-5"></a>
### [新加坡首次起诉英伟达风波核心公司 Megaspeed](https://www.bbc.com/news/articles/c6wyy9080x2mo)

新加坡对英伟达芯片风波核心公司 Megaspeed 提起两项洗钱相关刑事指控，成为全球首个起诉该公司的国家；法庭同意延期八周。黄仁勋称无证据显示该公司参与芯片走私，美检方持不同看法，美国另案调查其对华出口管制违规。

rss · BBC News · 12月28日 03:37

**标签**: `#semiconductors`, `#export controls`, `#US-China`

---

<a id="item-world-6"></a>
### [塞尔维亚总统选举投票结束](https://www.bbc.com/news/articles/cw2447qzr0vro)

塞尔维亚 27 日总统选举投票结束，据 BBC，学生名单候选人、65 岁化学教授萨伊契奇领跑，投票率低于 10 月议会选举。武契奇因学生运动在议会选举中被推翻辞职参选，其政党未推候选人。本月工厂爆炸致 20 死 1800 伤笼罩选情，学生名单推举的总理什斯基奇仍需议会批准。

rss · BBC News · 12月28日 03:10

**标签**: `#塞尔维亚`, `#选举`, `#欧洲政治`

---
{% endraw %}
