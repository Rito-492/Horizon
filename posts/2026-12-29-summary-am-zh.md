---
layout: default
title: "Horizon Summary: 2026-12-29 早报 (ZH)"
date: 2026-12-29 05:30:00 +0800
edition_label: " 早报"
lang: zh
---

{% raw %}
> 从 327 条内容中筛选出 25 条重要资讯。

---

**本期概览** [美军空袭哈瓦那，古巴宣布断交](#item-world-1) · [Ansible Galaxy 官方注册表遭重大入侵](#item-software-1) · [中国首部人工智能法草案提请人大审议](#item-domestic-1)

**AI Frontiers**
1. 【重点关注】[“十五五”开局之年创新药产业一线观察](#item-ai-1)
2. 【重点关注】[Mistral AI 披露 Vibe 沙箱遭入侵，要求用户轮换凭证](#item-ai-2)
3. 【重点关注】[红杉等押注，MirroS 累计融资超亿美元：用代码重写物理世界](#item-ai-3)
4. 【重点关注】[vLLM-Omni 对 MAGI-2 提供 day-0 支持](#item-ai-4)
5. 【重点关注】[Hinton 主张禁止开放权重模型](#item-ai-5)
6. 【重点关注】[腾讯混元发布物理世界智能体 Hypa](#item-ai-6)

**Code &amp; Open Source**
1. 【深度阅读】[Ansible Galaxy 官方注册表遭重大入侵](#item-software-1)
2. 【重点关注】[vLLM Ascend 从厂商 Fork 到原生插件的架构演进](#item-software-2)
3. 【重点关注】[Gmail 将停用两项功能](#item-software-3)
4. 【重点关注】[Linux man-pages 因缺乏资金停止维护](#item-software-4)

**Consumer Tech**
1. 【重点关注】[Rabbit R1 取消免费 AI 功能](#item-consumer-1)

**China**
1. 【重点关注】[中国首部人工智能法草案提请人大审议](#item-domestic-1)
2. 【重点关注】[公路法修正草案提请初审：收费期届满高速拟征管理养护基金](#item-domestic-2)
3. 【重点关注】[国产运 12E 南极首飞，补齐固定翼飞机“国产化”短板](#item-domestic-3)
4. 【重点关注】[2027 年起我国调整部分商品关税税率税目](#item-domestic-4)
5. 【重点关注】[国补带动销售超 2.4 万亿，将优化实施机制](#item-domestic-5)
6. 【重点关注】[南京启动首批词元券兑付](#item-domestic-6)
7. 【重点关注】[珠江水运形成“两湾”联动新格局](#item-domestic-7)

**World**
1. 【深度阅读】[美军空袭哈瓦那，古巴宣布断交](#item-world-1)
2. 【重点关注】[乌称首次仅用国产导弹打击俄境内目标](#item-world-2)
3. 【重点关注】[普京承认俄巡航导弹进入芬兰领空](#item-world-3)
4. 【重点关注】[在伊朗英籍夫妇联名发表公开信求援](#item-world-4)
5. 【重点关注】[哈西娜回国受阻，誓言再试](#item-world-5)
6. 【重点关注】[泽连斯基：俄或在停火前发动大规模导弹袭击](#item-world-6)
7. 【重点关注】[俄巡航导弹侵入芬兰领空并被击落](#item-world-7)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [“十五五”开局之年创新药产业一线观察](https://h.xinhuaxmt.com/vh512/app/13440213)

新华社 2026 年 12 月 28 日报道：前 11 个月中国至少 69 个创新药获批、对外授权 164 笔约 1688 亿美元，均超上年；但原创靶点不足、首付款与里程碑兑现存疑。AI 候选分子Ⅰ期成功率 80%—90%，Ⅱ期回落至约 40%，仅比传统基线高 3 个百分点，提效主要在早期环节。

rss · 新华社 · 要闻 · 12月28日 10:22

**标签**: `#创新药`, `#AI制药`, `#产业分析`

---

<a id="item-ai-2"></a>
### [Mistral AI 披露 Vibe 沙箱遭入侵，要求用户轮换凭证](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)

Mistral AI 披露少量 Vibe 沙箱遭未确认身份的第三方未授权访问，要求受影响用户轮换凭证。有评论指出该公司在德国大量投放广告、主打安全与合规，此次事件与营销承诺落差明显；另有意见认为沙箱内存放 API 密钥、密码及开放外网访问本就易出事，应由服务商以密钥注入代理和默认禁止外网来防范。

hackernews · pluc · 12月28日 18:06 · [社区讨论](https://news.ycombinator.com/item?id=51091536)

**标签**: `#安全事件`, `#Mistral AI`

---

<a id="item-ai-3"></a>
### [红杉等押注，MirroS 累计融资超亿美元：用代码重写物理世界](https://36kr.com/p/4131289995912713?f=rss)

MirroS 完成三轮累计超亿美元融资，红杉中国等参投。团队主张代码是理解物理世界的通用语言：AgentGarten 中智能体只看渲染画面、写 Python 行动，躲藏方第 4 轮学会搭掩体；EmbodiVerse 上 GPT-6 Astra 在 500 任务子集成功率 29.2%。结果来自仿真，真机验证待做。

rss · 36氪 · 12月28日 02:47

**标签**: `#具身智能`, `#世界模型`, `#AI研究`

---

<a id="item-ai-4"></a>
### [vLLM-Omni 对 MAGI-2 提供 day-0 支持](https://vllm.ai/blog/2026-12-29-magi2-day0)

vLLM-Omni 为 Sand.ai 的 482B 视频+音频扩散模型 MAGI-2 提供 day-0 支持。8×B300 上路由专家改用 NVFP4 后峰值显存 173.42→89.41 GiB，生成时间基本不变；作者称每配置仅测一次，且 RGB 误差升至 7.23。

rss · vLLM Blog · 12月29日 00:00

**标签**: `#vLLM`, `#模型部署`, `#量化`

---

<a id="item-ai-5"></a>
### [Hinton 主张禁止开放权重模型](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)

Hinton 主张禁止开放权重模型，并将 AI 比作“2027 年的切尔诺贝利”。HN 评论多表反对：禁令主要打击合法使用而非非法使用；制造生物武器关键在物理实验室与既有文献，而非 AI；全面禁令只会使美国和中国以外各方失去防护。亦有人以核武器为例，认为风险被低估。因无原文，主张细节尚待核实。

hackernews · baddash · 12月28日 16:47 · [社区讨论](https://news.ycombinator.com/item?id=51090253)

**标签**: `#开放权重`, `#AI安全`, `#AI政策`

---

<a id="item-ai-6"></a>
### [腾讯混元发布物理世界智能体 Hypa](https://www.ithome.com/1/048/787.htm)

腾讯混元发布物理世界智能体 Hypa，复用 Claude Code 等编程智能体框架经五个接口操控机器人；其 Hy4-Hypa 在 RoboDojo、RoboTwin 2.0 双臂基准成功率由 34.0%升至 64.7%，Token 消耗减约 66%。团队计划开源框架并推进真机验证。

rss · IT之家 · 12月28日 14:47

**标签**: `#具身智能`, `#智能体`, `#机器人`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [Ansible Galaxy 官方注册表遭重大入侵](https://lava.security/blog/ansible-galaxy-compromise)

据 Lava Security 博客（由 Hacker News 用户 geerlingguy 提交），Ansible 官方注册表 Galaxy 遭重大入侵。自 12 月 7 日攻击发生以来，直接或通过镜像、缓存下载过 collection 的组织应立即验证其完整性与来源。目前缺少源文细节，受影响范围尚不确定。社区讨论中，有评论认为包管理仓库当前风险最高（frostbyte64），并建议对照 Ansible 论坛帖核查已安装 collection 的版本、路径与来源（andreashaerter）；另有观点将事件与 AI 加剧供应链攻击、以及自托管服务应置于 VPN 之后的反思相联系。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**标签**: `#Ansible`, `#供应链安全`, `#漏洞`

---

<a id="item-software-2"></a>
### [vLLM Ascend 从厂商 Fork 到原生插件的架构演进](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin)

vLLM Ascend 团队详述其从厂商 fork 演进为原生插件架构：Platform/Worker 等接口支撑 TPU、Gaudi 后端，Triton Dispatcher 按对象身份重绑定内核，替代此前需补丁五个上游模块的做法；作者称 Model Runner V2 数据就绪契约仍在探索。

rss · vLLM Blog · 12月28日 00:00

**标签**: `#vLLM`, `#开源`, `#插件架构`

---

<a id="item-software-3"></a>
### [Gmail 将停用两项功能](https://www.macrumors.com/2026/12/27/gmail-to-lose-two-features/)

据 MacRumors 报道，谷歌 2027 年 1 月停用 Gmail“从其他账户收取邮件”和 Gmailify，未给确切日期。用户可网页版“账号和导入”检查并改用自动转发（Yahoo 需付费）；苹果邮件和 Gmail 应用不受影响，“以其他地址发送”因反馈保留。

rss · MacRumors · 12月27日 22:00

**标签**: `#Gmail`, `#服务变更`

---

<a id="item-software-4"></a>
### [Linux man-pages 因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/)

据 LWN 帖子（2026-12-28，原始正文未提供），Linux man-pages 项目因缺乏资金不再维护。社区讨论存在分歧：有人担忧技术文档岗位受 AI 冲击；也有人认为 man page 本就过于简洁、部分信息已过时，AI 至少可提示文档与内核改动脱节。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**标签**: `#开源`, `#Linux`, `#文档维护`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [Rabbit R1 取消免费 AI 功能](https://www.ithome.com/1/048/713.htm)

据 IT 之家 12 月 28 日引报道，Rabbit 于 12 月 24 日发布 R1 Rebirth，R1 全部 AI 功能改按 OS3 用量计费并移除免费复古模式；最便宜年费 240 美元已超硬件原价，用户可用自有 API 或本地模型替代。

rss · IT之家 · 12月28日 10:48

**标签**: `#AI硬件`, `#订阅制`, `#消费者权益`

---

## China

<a id="item-domestic-1"></a>
### [中国首部人工智能法草案提请人大审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html)

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议，共 6 章 81 条，涵盖发展、治理与国际合作。草案要求建立协调机制、全生命周期安全风险防治体系、分级分类治理与动态监管，并明确相关法律责任，为行业应用预留制度空间。

telegram · zaihuapd · 12月28日 08:18

**标签**: `#人工智能法`, `#立法`, `#AI治理`

---

<a id="item-domestic-2"></a>
### [公路法修正草案提请初审：收费期届满高速拟征管理养护基金](https://h.xinhuaxmt.com/vh512/app/13439103)

12 月 28 日，公路法修正草案提请十四届全国人大常委会第二十六次会议初次审议。草案拟规定：收费期限届满的高速公路和独立桥梁、隧道可按养护需要向通行车辆征收管理养护基金，办法由国务院财政部门会同交通运输主管部门制定；收费标准审批改为省级人民政府，收费期限依据改依国务院规定。基金费率未定，出行成本待观察。

rss · 新华社 · 要闻 · 12月28日 02:41

**标签**: `#政策`, `#交通`, `#公共费用`

---

<a id="item-domestic-3"></a>
### [国产运 12E 南极首飞，补齐固定翼飞机“国产化”短板](https://www.ithome.com/1/048/759.htm)

国产运 12E 近日降落南极中山冰雪机场，实现国产固定翼飞机南极首降、首次洲内飞行及首次降落我国自主冰雪机场。该机经 36 架次、138 小时、32000 公里转场，12 月 4 日进入南极，将执行第 43 次考察物资投送、人员转运与应急救援任务，预计 2 月中旬回国；此前南极固定翼飞机依赖美制 BT-67“雪鹰 601”。

rss · IT之家 · 12月28日 12:13

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.chinanews.com.cn/sh/2026/12-28/10756299.shtml">中国国产固定翼飞机首次落地南极</a></li>

</ul>
</details>

**标签**: `#南极考察`, `#航空工业`

---

<a id="item-domestic-4"></a>
### [2027 年起我国调整部分商品关税税率税目](https://h.xinhuaxmt.com/vh512/app/13439835)

国务院关税税则委员会发布《2027 年关税调整方案》，自 2027 年 1 月 1 日起实施：对 936 项商品实施低于最惠国税率的暂定税率，降低燃料电池零部件、医疗产品等进口关税，取消部分商品暂定税率，增列钠离子蓄电池等本国子目至 8982 项，并继续实施协定税率与特惠税率。

rss · 新华社 · 要闻 · 12月28日 08:33

**标签**: `#政策`, `#关税`, `#贸易`

---

<a id="item-domestic-5"></a>
### [国补带动销售超 2.4 万亿，将优化实施机制](https://sspai.com/post/121734)

商务部 12 月 24 日披露，2024 年下半年以来国补累计带动销售超 2.4 万亿元、惠及逾 3 亿人次，2027 年将优化实施机制。2026 年补贴已收窄至 2500 亿元，前 11 个月社零仅增 1%、汽车零售同比降 16%，野村预计 2027 年补贴不增。

rss · 少数派 · 12月27日 23:21

**标签**: `#消费政策`, `#网络安全`, `#AI应用`

---

<a id="item-domestic-6"></a>
### [南京启动首批词元券兑付](https://www.ithome.com/1/048/720.htm)

南京市工信局、市财政局 12 月 28 日启动首批词元券兑付：模型调用补贴按实际支付不超 50%、最高 500 万元；智算租赁补贴其他主体不超 30%、最高 500 万元，OPC 主体最高 25 万元。申报期为 2026 年 12 月 28 日至 2027 年 1 月 10 日，覆盖 2026 年 7 月至 10 月已发生费用，所调模型需已备案。

rss · IT之家 · 12月28日 11:28

**标签**: `#AI补贴`, `#地方政策`, `#算力`

---

<a id="item-domestic-7"></a>
### [珠江水运形成“两湾”联动新格局](https://www.chinanews.com.cn/sh/2026/12-28/10756285.shtml)

据交通运输部珠航局 2027 年工作会议 12 月 28 日消息，2026 年该局以“一网四化”为主攻方向，推动珠江水运基建取得进展：新中国首条国家层面统筹建设的通江达海运河——平陆运河建成通航，开辟西南出海新通道；一批高等级航道、通航建筑物和数智基础设施同步推进，内河水运体系加快联通。

rss · 中国新闻网 · 社会 · 12月28日 14:09

**标签**: `#交通`, `#基础设施`, `#区域经济`

---

## World

<a id="item-world-1"></a>
### [美军空袭哈瓦那，古巴宣布断交](https://www.reuters.com/world/americas/trump-says-us-military-launched-precision-strike-against-cuba-2026-12-28/)

特朗普称美军 12 月 28 日凌晨对哈瓦那港军事设施和海军船厂实施“精确打击”，摧毁攻击型无人机与导弹项目，并警告若古巴报复将发动更强攻击；防长称由南方司令部 F-35 执行，未动用地面部队。古巴领导人迪亚斯-卡内尔称袭击规模有限、仅一人受伤，否认发展进攻性武器，随后宣布与美断交。白宫称监控古巴军备数月，但路透无法核实其公布照片，前情报官员认为无证据显示古巴有攻击型无人机。中、俄、法及联合国等谴责其违反国际法，巴西、墨西哥谴责，哥伦比亚、阿根廷及迈阿密古巴裔支持；美国国内亦有分歧，白宫未事先寻求国会授权。

rss · Reuters World · 12月28日 21:20

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/ckz66p2x3lzeo">What we know so far about US attack on Cuba</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261229-10216677">古巴宣布与美国断交 将限令美外交人员离境</a></li>
<li><a href="https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1">US launches airstrikes on Cuba</a></li>
<li><a href="https://truthsocial.com/@realDonaldTrump/posts/117862674195337436">美国12月28日凌晨袭击古巴，首都哈瓦那能够听到爆炸声。</a></li>
<li><a href="https://www.bbc.com/news/articles/c6d99q3lgje4o">Trump said Cuba&#x27;s drones and weapons were a threat - what do analysts believe?</a></li>
<li><a href="https://www.bbc.com/news/articles/ckeddn7gq3d1o">Macron and UN say US strikes on Cuba violated international law</a></li>
<li><a href="https://www.bbc.com/news/articles/c3lyyerrvewqo">Trump chose a limited strike on Cuba - but what comes next is unclear</a></li>
<li><a href="https://www.bbc.com/news/videos/cmkggngw9n96o">The US and Cuba: How we got here</a></li>
<li><a href="https://www.reuters.com/world/americas/us-prepared-cuba-retaliation-that-never-came-2026-12-28/">US prepared for Cuba retaliation that never came</a></li>
<li><a href="https://www.reuters.com/world/americas/trumps-cuba-strikes-defy-voters-midterm-rebuke-2026-12-28/">Trump&#x27;s Cuba strikes defy voters&#x27; midterm rebuke</a></li>
<li><a href="https://www.news.cn/20261229/dec5c548c6304ce88669e6e49d5acd0b/c.html">古巴外长罗德里格斯28日宣布，古巴与美国断绝外交关系，美国外交人员必须立即撤离古巴领土。</a></li>
<li><a href="https://www.bbc.com/news/articles/cm1wweylqrpvo">UK &#x27;concerned&#x27; after US military strike on Cuba</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216141">美对古巴动武惹众怒 欧洲盟友与中俄齐斥违国际法</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216441">空袭古巴引发共和党内部分歧 民主党议员促切断军费</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216390">古巴主席：军队进入战备状态 将回击任何侵略</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216398">美监控古巴军备数月 前情报官员质疑无人机威胁</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10215886">从猪湾事件到美军空袭 回顾美古逾60年恩怨</a></li>
<li><a href="https://www.reuters.com/live/live-trump-says-us-has-launched-military-strike-against-cuba-2026-12-28/">古巴国家主席迪亚斯-卡内尔称，美国当天对古巴的袭击规模有限，造成一人受伤。</a></li>
<li><a href="https://h.xinhuaxmt.com/vh512/app/13440291">外交部发言人就美国对古巴发动打击答记者问</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10215683">特朗普谈古巴前景：总得有人接手治理</a></li>
<li><a href="https://www.bbc.com/news/videos/cm0llzyw4p6wo">Frank Gardner: Cuba strike &#x27;hasn&#x27;t come out of nowhere&#x27;</a></li>
<li><a href="https://edition.cnn.com/2026/12/28/politics/live-news/us-cuba-trump-strike-intl-hnk">特朗普表示，国务卿鲁比奥正直接与古巴领导层沟通，试图控制局势。</a></li>
<li><a href="https://www.bbc.com/news/articles/ckn88ye6e4v5o">&#x27;It&#x27;s bombs, not thunder&#x27;: Cubans at home and abroad react</a></li>
<li><a href="https://www.zaobao.com/news/world/story20261228-10216465">美空袭古巴引拉美分歧 巴墨谴责哥伦比亚力挺</a></li>

</ul>
</details>

**标签**: `#地缘政治`, `#美古关系`, `#军事冲突`

---

<a id="item-world-2"></a>
### [乌称首次仅用国产导弹打击俄境内目标](https://www.bbc.com/news/articles/cx2447z85m8do)

泽连斯基称，乌克兰首次仅用国产巡航与弹道导弹打击俄境内布良斯克卡拉切夫一电子厂，并实现年底前国产弹道导弹实战化目标。俄方称 3 人受伤、民宅受损，未提该厂。俄多州持续遭袭，双方另将于 12 月 31 日至 1 月 2 日、1 月 6 日至 8 日停火。

rss · BBC News · 12月27日 23:05

**标签**: `#俄乌冲突`, `#乌克兰`, `#导弹`

---

<a id="item-world-3"></a>
### [普京承认俄巡航导弹进入芬兰领空](https://www.bbc.com/news/articles/c9m223jg817po)

普京承认一枚 Kh-101 巡航导弹因技术故障于 12 月 23 日进入芬兰领空，并在 Havukkamäki 上空被 F/A-18 击落，称将彻查并防止重演。芬兰总统斯图普称普京罕见道歉。普京另确认俄军飞机 12 月 25 日在芬兰湾上空侵犯领空三分钟，称其为技术问题。北约与欧盟此前谴责。

rss · BBC News · 12月28日 20:03

**标签**: `#俄乌冲突`, `#北约`, `#俄罗斯`

---

<a id="item-world-4"></a>
### [在伊朗英籍夫妇联名发表公开信求援](https://www.bbc.com/news/articles/c63ee1yv4gy0o)

被伊朗以间谍罪判刑十年的英籍夫妇林赛与克雷格·福尔曼自 2025 年 1 月被拘，上周被英外交部认定为任意拘押。二人与埃文监狱其他外籍在押者联名发表公开信，称狱中遭炸弹袭击后医疗、药品与卫生几近中断，并遭单独监禁与心理施压，呼吁欧洲政府、国际组织与媒体援手。家属称该认定是重要一步，但尚不能使人获释。

rss · BBC News · 12月28日 18:24

**标签**: `#伊朗`, `#英国`, `#人质外交`

---

<a id="item-world-5"></a>
### [哈西娜回国受阻，誓言再试](https://www.bbc.com/news/articles/cm755z9y31plo)

2026 年 12 月 28 日，被判死刑的孟加拉国前总理哈西娜在印度边境受阻、未能回国，誓言再试；其子称政府更迭前不会再试，或返新德里。分析人士认为她在试探达卡政府权威；总理拉赫曼紧急会商防乱，本月支持者冲突已致多人死伤。

rss · BBC News · 12月28日 10:58

**标签**: `#南亚政治`, `#孟加拉国`

---

<a id="item-world-6"></a>
### [泽连斯基：俄或在停火前发动大规模导弹袭击](https://www.reuters.com/world/europe/zelenskiy-says-russia-gearing-up-new-mass-attacks-infrastructure-2026-12-28/)

泽连斯基 12 月 28 日称，据情报，俄方正准备在第二次（元旦）停火前对能源、关键基础设施和供水系统发射约 70 枚导弹；他已指示与美方沟通，并指 NASAMS 拦截弹交付延迟。此为乌方说法，未经俄方证实。

rss · Reuters World · 12月28日 19:21

**标签**: `#俄乌冲突`, `#乌克兰`, `#军事`

---

<a id="item-world-7"></a>
### [俄巡航导弹侵入芬兰领空并被击落](https://www.reuters.com/business/aerospace-defense/presidents-finland-ukraine-discuss-russian-cruise-missile-incident-2026-12-28/)

12 月 23 日俄 Kh-101 巡航导弹侵入芬兰领空并被击落，为俄乌开战以来俄巡航导弹首次在欧洲北约国家被击落；芬兰已确认型号并回收电子部件，12 月 28 日向乌通报调查。标题称普京承认侵犯并归咎技术故障，但正文称俄方尚未公开置评，两者不一致。

rss · Reuters World · 12月28日 18:01

**标签**: `#俄罗斯`, `#北约`, `#地缘政治`

---
{% endraw %}
