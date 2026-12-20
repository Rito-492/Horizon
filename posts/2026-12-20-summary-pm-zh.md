---
layout: default
title: "Horizon Summary: 2026-12-20 晚报 (ZH)"
date: 2026-12-20 18:36:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 206 条内容中筛选出 14 条重要资讯。

---

**AI Frontiers**
1. 【深度阅读】[OpenAI 数学项目声称证明 Q 上椭圆曲线的 BSD 秩猜想](#item-ai-1) ⭐️ 8.5/10
2. 【深度阅读】[内蒙古数据中心承诺容量约 34GW，远超此前估算](#item-ai-2) ⭐️ 8.0/10
3. 【快讯】[OpenAI 介绍 ChatGPT「智能 UI」：模型可为每个回答生成专属界面](#item-ai-3) ⭐️ 7.0/10
4. 【重点关注】[谷歌开源 GNM 三维人体参数模型生态](#item-ai-4) ⭐️ 7.0/10

**Code &amp; Open Source**
1. 【重点关注】[微软混合密码迁移目标提前至 2027 年底](#item-software-1) ⭐️ 6.5/10
2. 【快讯】[antirez 开源 DwarfStar 本地推理引擎](#item-software-2) ⭐️ 6.0/10

**Consumer Tech**
1. 【快讯】[Meta 在美推送 Hologram 虚拟分身体验版](#item-consumer-1) ⭐️ 6.5/10

**Everyday Life**
1. 【快讯】[上海出租汽车新规施行并同步整治](#item-life-1) ⭐️ 6.5/10
2. 【快讯】[中央气象台继续发布低温黄色预警](#item-life-2) ⭐️ 6.5/10
3. 【快讯】[中通回应海外直邮发货地质疑](#item-life-3) ⭐️ 6.0/10
4. 【快讯】[强冷空气袭粤 21 日全省将现大范围 5℃以下低温](#item-life-4) ⭐️ 6.0/10

**China**
1. 【快讯】[黑龙江对哈尔滨企业宰销濒死病猪问题提级调查](#item-domestic-1) ⭐️ 8.0/10
2. 【快讯】[黑龙江省就宰销濒死病猪问题召开会议要求严惩追责](#item-domestic-2) ⭐️ 7.0/10

**World**
1. 【快讯】[罗马尼亚指控俄罗斯袭击三艘货船](#item-world-1) ⭐️ 6.5/10

---

## AI Frontiers

<a id="item-ai-1"></a>
### [OpenAI 数学项目声称证明 Q 上椭圆曲线的 BSD 秩猜想](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) ⭐️ 8.5/10

OpenAI 的 math 开源仓库发布了一份借助 AI 完成的证明，声称解决了 Birch 和 Swinnerton-Dyer 猜想的秩部分：对有理数域 Q 上的椭圆曲线，其 L-函数在 s=1 处的零点阶数等于曲线的秩。该结果只涉及秩的对应关系，不包含完整 BSD 猜想中对 L-函数泰勒展开首项系数的预测。现有材料仅指向 GitHub 上的代码与证明文件，未提供独立数学界验证，因此这仍应视为待同行审查的声称性结果而非已确认定理。

hackernews · aghuang · 12月20日 00:59 · [社区讨论](https://news.ycombinator.com/item?id=50972208)

**「背景」** Birch 和 Swinnerton-Dyer（BSD）猜想是 2000 年公布的七个克雷数学研究所千禧年大奖难题之一，悬赏 100 万美元；其中秩猜想断言椭圆曲线的秩等于其 L 函数 L\(E,s\) 在 s=1 处的零点阶数，而完整猜想还预测该处泰勒展开的首个系数。相关资料提及，OpenAI 在 2026 年批量发布的一批 AI 生成数学论文中已包含对 BSD 猜想的部分结果，本次工作是该系列中专门针对秩部分的证明。

**「验证与悬赏的影响」** 由于现有材料只给出 OpenAI 的公开发布，尚无独立同行核查，数论研究者的下一步工作是逐条验证该证明中秩与 L 函数在 s=1 处零点阶数相等这一结论的每一步。另一个实际后果是：Clay 数学研究所的千禧年问题按完整 BSD 猜想表述（含 L\(E,s\) 在 s=1 处展开的首项系数预测），而该工作只处理秩部分，因此即使证明成立，也不能据此认为百万美元悬赏问题已被完整解决。

**「社区讨论」** Hacker News 上的 QuesnayJr 提醒读者这是 BSD 的原始版本（秩等于 L\(E,1\) 的零点阶数），而非预测首项系数 C 的完整猜想；yyyk 则抱怨讨论几乎全在谈 AI 而无人分析数学内容本身。另有用户感叹进展速度空前，但这些情绪化反应不构成对证明正确性的任何验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers">OpenAI bulk release of mathematical papers - Wikipedia</a></li>
<li><a href="https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture">On the Birch and Swinnerton - Dyer Conjecture for elliptic... | alphaXiv</a></li>
<li><a href="https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture">On the Birch and Swinnerton - Dyer Conjecture for elliptic... | alphaXiv</a></li>
<li><a href="https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/">Birch and Swinnerton - Dyer Conjecture - Clay Mathematics Institute</a></li>

</ul>
</details>

**标签**: `#Birch and Swinnerton-Dyer conjecture`, `#AI mathematics`, `#OpenAI`

---

<a id="item-ai-2"></a>
### [内蒙古数据中心承诺容量约 34GW，远超此前估算](https://newsletter.semianalysis.com/p/chinas-west-texas-inside-inner-mongolias) ⭐️ 8.0/10

SemiAnalysis 根据实地走访和自建的中国数据中心模型估算，截至 2026 年 11 月，内蒙古乌兰察布承诺容量约 25GW、全区约 34GW，远高于此前广泛引用的乌兰察布 12.5GW（截至 6 月）；其中约 4GW 已交付、4GW 在建、7GW 已有开工时间表，其余处于土地或电力指标阶段。实地观察显示已交付机柜利用率保持 65%以上，乌兰察布数据中心用电较 2024 年增长约 6 倍、约占全市用电 9%，隐含负载率从 2025 年的约 60%升至 2026 年 8 月的约 80%。该机构预计 2026 至 2028 年投运容量增至三倍，但认为电力外送是瓶颈，现有配套电力规划仅支撑 7.6GW 满负荷负荷，2027 年将偏紧，需进一步扩建才能覆盖全部承诺容量。

rss · Semianalysis · 12月20日 05:34

**「背景：内蒙古的算力枢纽定位」** 内蒙古此前已被官方定位为全国一体化算力网络的重要节点，当地提出扩大绿色算力基础设施、打造“绿色算力+AI”应用基地的规划，这为乌兰察布、和林格尔等地大规模承接数据中心提供了政策与电力基础。中国电信云计算内蒙古信息园还入选了国家数据局首批“算力电力协同”示范项目，是该自治区绿色算力的标杆工程。这些布局解释了为何该区域能在短时间内积累数十 GW 级的承诺数据中心容量。

**「对算力规划的影响」** 对在中国境内部署或采购 AI 算力的机构而言，SemiAnalysis 将内蒙古已承诺容量估算上调至约 34GW（此前广泛引用的数字仅为乌兰察布 12.5GW），意味着远超预期的算力供给管线；但其中仅约 4GW 已交付、4GW 在建，且配套输变电难以跟上园区接入需求，SemiAnalysis 预计 2027 年电力将偏紧，现有电力规划仅支撑满建时 7.6GW 负荷。因此，把

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.chinadaily.com.cn/a/202606/14/WS6a2e5324a310986e2b45fcfb.html">Inner Mongolia to turn its vast renewable energy... - Chinadaily.com.cn</a></li>
<li><a href="https://www.eefocus.com/en/article/computing-power-and-electricity-synergy-why-is-inner-mongolia-taking-the-lead.html">Computing - Power and Electricity Synergy: Why is Inner Mongolia ...</a></li>
<li><a href="http://english.scio.gov.cn/chinavoices/2026-06/15/content_118548757.html">Inner Mongolia to turn its vast renewable energy... | english.scio.gov.cn</a></li>

</ul>
</details>

**标签**: `#AI datacenters`, `#China compute infrastructure`

---

<a id="item-ai-3"></a>
### [OpenAI 介绍 ChatGPT「智能 UI」：模型可为每个回答生成专属界面](https://openai.com/index/how-we-built-intelligent-ui/) ⭐️ 7.0/10

OpenAI 称 ChatGPT「智能 UI」可按用户与任务为每个回答生成专属界面，支持文字、语音、触控；转述称缺实现细节与实测证据。

telegram · zaihuapd · 12月20日 00:01

**标签**: `#ChatGPT`, `#Intelligent UI`

---

<a id="item-ai-4"></a>
### [谷歌开源 GNM 三维人体参数模型生态](https://github.com/google/GNM) ⭐️ 7.0/10

谷歌以 Apache 2.0 开源 GNM 参数化人体模型生态，现含 GNM Head 头部模型与 2026 年 12 月 17 日发布的 GNM Prediction 单目拟合工具（需 Python 3.12+），可用于非商业与商业场景。官方称其最准确完整，但该说法尚无独立验证；更多模型仍属规划。

rss · GitHub Trending - Daily · 12月20日 05:51

**标签**: `#GNM`, `#3D parametric human models`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [微软混合密码迁移目标提前至 2027 年底](https://www.ithome.com/1/044/787.htm) ⭐️ 6.5/10

微软宣布将全球关键产品和服务迁移至混合经典/后量子密码的目标从 2029 年提前到 2027 年底，理由是 AI 加速密码分析或削弱经典算法，该说法未附具体证据。完整路线图定于 2027 年 1 月下旬公布，统一密码资产清单计划 2027 年初推出。

rss · IT之家 · 12月20日 09:52

**标签**: `#post-quantum cryptography`, `#Microsoft`, `#AI security`

---

<a id="item-software-2"></a>
### [antirez 开源 DwarfStar 本地推理引擎](https://github.com/antirez/ds4) ⭐️ 6.0/10

antirez 推出 DwarfStar\(ds4\)本地推理引擎，支持 DeepSeek、GLM、Mistral 等模型与 Metal/CUDA/ROCm，项目自称测试版。

rss · GitHub Trending - Daily · 12月20日 05:51

**标签**: `#LLM inference engines`, `#DeepSeek`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [Meta 在美推送 Hologram 虚拟分身体验版](https://www.ithome.com/1/044/701.htm) ⭐️ 6.5/10

Meta 称已向美国雷朋智能眼镜用户推送 Hologram 体验版，初期仅支持 WhatsApp 视频通话，系 Codec Avatars 首次进入消费产品。

rss · IT之家 · 12月20日 04:34

**标签**: `#Meta Ray-Ban`, `#虚拟分身`

---

## Everyday Life

<a id="item-life-1"></a>
### [上海出租汽车新规施行并同步整治](https://www.chinanews.com.cn/sh/2026/12-20/10751999.shtml) ⭐️ 6.5/10

新修订的《上海市出租汽车条例》12 月 20 日起施行，上海对巡游出租车和网约车一体化管理；当日在虹桥枢纽等地普法，并启动整治非法客运、拒载议价等行为。

rss · 中国新闻网 · 社会 · 12月20日 08:43

**标签**: `#出租车`, `#网约车`

---

<a id="item-life-2"></a>
### [中央气象台继续发布低温黄色预警](https://news.weather.com.cn/2026/12/4902523.shtml) ⭐️ 6.5/10

中央气象台 12 月 20 日 06 时继续发布低温黄色预警：20 日 08 时至 22 日 08 时，全国多地最低气温较同期偏低 5℃以上，0℃线南压至云南北部至福建南部。

rss · 中国天气网 · 12月20日 06:05

**标签**: `#低温预警`, `#寒潮天气`

---

<a id="item-life-3"></a>
### [中通回应海外直邮发货地质疑](https://36kr.com/newsflashes/4120245296468225?f=rss) ⭐️ 6.0/10

针对“海外直邮实为青岛发货”的质疑，中通称正配合调查并暂停涉事网点国际业务；因正文为安全检测页面，仅标题提供上述信息，具体情况不明。

rss · 36氪 · 12月20日 07:30

**标签**: `#中通快递`, `#消费者权益`

---

<a id="item-life-4"></a>
### [强冷空气袭粤 21 日全省将现大范围 5℃以下低温](https://www.chinanews.com.cn/sh/2026/12-20/10752034.shtml) ⭐️ 6.0/10

广东受强冷空气持续影响，20 日早晨粤北已出现大范围 5℃以下低温；据广东省气象部门预计，21 日冷空气主体南下后全省最低气温继续下降，将有大范围 5℃以下低温。

rss · 中国新闻网 · 社会 · 12月20日 10:28

**标签**: `#寒潮`, `#广东`

---

## China

<a id="item-domestic-1"></a>
### [黑龙江对哈尔滨企业宰销濒死病猪问题提级调查](https://www.thepaper.cn/newsDetail_forward_34748120) ⭐️ 8.0/10

黑龙江省委、省政府对哈尔滨有关企业宰销濒死病猪问题提级调查；据记者获悉，公安机关已对 60 人采取刑事强制措施，检察机关批准逮捕 15 人，纪委监委对 5 人采取留置措施。

rss · 澎湃新闻 · 中国政库 · 12月20日 08:40

**标签**: `#食品安全`, `#哈尔滨病猪调查`

---

<a id="item-domestic-2"></a>
### [黑龙江省就宰销濒死病猪问题召开会议要求严惩追责](https://www.thepaper.cn/newsDetail_forward_34746144) ⭐️ 7.0/10

12 月 19 日国务院食安办等四部门因企业宰销濒死病猪约谈哈尔滨市政府后，黑龙江省召开会议要求深入调查、严惩违法犯罪并严肃追责问责，调查结果尚待公布。

rss · 澎湃新闻 · 中国政库 · 12月20日 01:30

**标签**: `#食品安全`, `#哈尔滨`

---

## World

<a id="item-world-1"></a>
### [罗马尼亚指控俄罗斯袭击三艘货船](https://www.bbc.co.uk/news/articles/ck1wrwzzd1vxo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.5/10

罗马尼亚指控俄方在该国海域袭击三艘货船，事件为官方指控、尚无独立核实；欧洲对俄针对援乌国家行动的担忧上升。

rss · BBC World · 12月19日 17:22

**标签**: `#Russia-NATO`, `#Black Sea`

---
{% endraw %}
