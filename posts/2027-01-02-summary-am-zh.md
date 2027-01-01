---
layout: default
title: "Horizon Summary: 2027-01-02 早报 (ZH)"
date: 2027-01-02 05:30:00 +0800
edition_label: " 早报"
lang: zh
---

{% raw %}
> 从 184 条内容中筛选出 20 条重要资讯。

---

**本期概览** [道氏公司向密西西比河排放创纪录疑似致癌物](#item-world-1) · [广州中院裁定宣告恒大地产集团破产](#item-domestic-1) · [AI 辅助攻击四个月增 91 倍，安全团队承压](#item-ai-1)

**AI Frontiers**
1. 【重点关注】[AI 辅助攻击四个月增 91 倍，安全团队承压](#item-ai-1)
2. 【重点关注】[中国移动拟集采 1.1 万张平头哥 PPU 1.5 加速卡](#item-ai-2)
3. 【重点关注】[River AI 发布并开放 River-1-Base 权重，衍生模型须以 River-1 命名](#item-ai-3)
4. 【重点关注】[MiniMax M4 权重开放倒计时上线 Hugging Face](#item-ai-4)
5. 【重点关注】[OpenAI 更新 openai/math 数学仓库](#item-ai-5)
6. 【重点关注】[18 KiB C 代码无 AI 语音活动检测](#item-ai-6)
7. 【重点关注】[DINO.mp4：将小型视觉模型编译为 H.264 视频流](#item-ai-7)

**Code &amp; Open Source**
1. 【重点关注】[Travis CI 将于 2027 年 6 月 30 日停服](#item-software-1)
2. 【重点关注】[Jeff Geerling 开源 Windfall：苹果芯片 Mac 重获 eGPU 支持，RTX PRO 6000 跑分逼近 M5 Ultra](#item-software-2)
3. 【重点关注】[Cloudflare 因单一钓鱼举报对结账平台域名实施 clientHold](#item-software-3)
4. 【重点关注】[Keygraph 开源 AI 渗透测试工具 Shannon](#item-software-4)
5. 【重点关注】[软件业瓶颈或在需求而非供给](#item-software-5)
6. 【重点关注】[手机飞线外接 GTX 1650：《反恐精英：起源》最高 180fps](#item-software-6)
7. 【重点关注】[localhost 自动子域名](#item-software-7)

**Consumer Tech**
1. 【重点关注】[华为上汽调整尚界合作：转为轻量化模式，上汽主导](#item-consumer-1)
2. 【重点关注】[亚马逊玩具手机固件被曝暗藏联网程序](#item-consumer-2)

**Everyday Life**
1. 【重点关注】[“月入过万”AI 培训围猎中老年人：有人交 6479 元仅赚 0.4 元](#item-life-1)

**China**
1. 【重点关注】[广州中院裁定宣告恒大地产集团破产](#item-domestic-1)
2. 【重点关注】[《跨境赌博防治条例》1 月 1 日起施行](#item-domestic-2)

**World**
1. 【深度阅读】[道氏公司向密西西比河排放创纪录疑似致癌物](#item-world-1)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [AI 辅助攻击四个月增 91 倍，安全团队承压](https://www.ithome.com/1/050/840.htm)

CBS 12 月 31 日报道，CrowdStrike 观测 2026 年 7 至 11 月 AI 辅助入侵增 91 倍；Counter Hack 创始人称响应专家周工作达 80 小时，部分公司拒接委托。ISC2 调查显示 63%从业者称缺人，77%压力中高。专家预计 2027 年或一天多次遇袭，但尚不能确认 AI 驱动每次中断。

rss · IT之家 · 1月1日 15:15

**标签**: `#网络安全`, `#AI 攻击`, `#劳动力`

---

<a id="item-ai-2"></a>
### [中国移动拟集采 1.1 万张平头哥 PPU 1.5 加速卡](https://www.ithome.com/1/050/796.htm)

中国移动 2026 年 12 月 30 日发布 2027—2028 年 AI 服务器集采资格预审公告，拟采购 1375 台搭载平头哥 PPU 1.5 的服务器，共 1.1 万张加速卡，其中 144GB 版 375 台、96GB 版 1000 台；资金自筹并已落实，申请截止 2027 年 1 月 11 日 9 时。

rss · IT之家 · 1月1日 09:36

**标签**: `#AI芯片`, `#中国移动`, `#平头哥`

---

<a id="item-ai-3"></a>
### [River AI 发布并开放 River-1-Base 权重，衍生模型须以 River-1 命名](https://river.ai/river-1-base)

River AI 发布开放权重的基座模型 River-1-Base：总参数 2.66T、激活 52.8B、1M 上下文，称 4 人约 60 天用 2304 张 GB300 训练完成，代码与数学自测超过 DeepSeek-V4-Pro-Base。许可允许商用，但衍生模型须以 River-1 命名。

rss · 橘鸦AI早报 · 1月1日 01:56

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ithome.com/1/050/790.htm">4 人 60 天训出 2.66T 开源 AI 基座：River-1-Base 登场，性能超 10 倍算力训练的 AI</a></li>

</ul>
</details>

**标签**: `#开放权重`, `#基础模型`, `#模型许可`

---

<a id="item-ai-4"></a>
### [MiniMax M4 权重开放倒计时上线 Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-M4)

MiniMax 在 Hugging Face 上线 MiniMax M4 权重开放倒计时页，预计北京时间 1 月 5 日零时发布。官方此前称该原生多模态模型总参 2.74T、激活 66B，支持 100 万 token 上下文，并以 MFlashKV 将 KV Cache 转存 SSD。

rss · 橘鸦AI早报 · 1月1日 01:56

**标签**: `#开放权重`, `#KV Cache`, `#多模态模型`

---

<a id="item-ai-5"></a>
### [OpenAI 更新 openai/math 数学仓库](https://github.com/openai/math/blob/main/history.md)

OpenAI 更新公开仓库 openai/math，新增 388 至 391 四组共 55 篇由未公开内部模型生成的数学与理论物理手稿，涉及流体力学、广义相对论、多体引力与数论，部分附 Lean 材料，均未经同行评议；仓库累计 821 篇，约 42% 主要结果附形式化材料，相关主张仍需学界验证。

rss · 橘鸦AI早报 · 1月1日 01:56

**标签**: `#AI数学`, `#形式化验证`, `#开放研究`

---

<a id="item-ai-6"></a>
### [18 KiB C 代码无 AI 语音活动检测](https://arxiv.org/abs/2612.49265)

arXiv 论文提出仅 18 KiB C 代码、857 个高斯参数的无 AI 语音活动检测方法，并附开源仓库；评论指出作者承认开发集划分选择暴露、密封留出集尚待验证，且神经模型在 babble 场景仍以 0.779 对 0.724 领先。

hackernews · freelaptops · 1月1日 20:54 · [社区讨论](https://news.ycombinator.com/item?id=51152038)

**标签**: `#开源`, `#语音活动检测`, `#C语言`

---

<a id="item-ai-7"></a>
### [DINO.mp4：将小型视觉模型编译为 H.264 视频流](https://github.com/dimentary/dino-mp4)

DINO.mp4 将小型视觉模型编译进 H.264 视频流，并用独立线性分类器在 470 张 Stanford Background 图像上验证冻结特征迁移。社区指出其灵感来自 hmm.divagr.com，质疑相对深度评估可能依赖检测或颜色等捷径，并关注密集编码的 FFmpeg 耗时及闪烁警告。

hackernews · reqo · 1月1日 15:29 · [社区讨论](https://news.ycombinator.com/item?id=51147777)

**标签**: `#开源项目`, `#视觉模型`, `#模型压缩`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [Travis CI 将于 2027 年 6 月 30 日停服](https://news.ycombinator.com/item?id=51150413)

Travis CI 通知用户：在线 CI/CD 平台将于 2027 年 6 月 30 日后停服，此前照常运营，并称竞争格局已显著变化。Hacker News 用户缅怀其早期界面，有人称其影响了 GitHub Actions 语法，并猜测私募收购与 LLM 降低了迁移门槛；这些属个人回忆或推测。

hackernews · smsm42 · 1月1日 18:48

**标签**: `#CI/CD`, `#Travis CI`, `#开发者工具`

---

<a id="item-software-2"></a>
### [Jeff Geerling 开源 Windfall：苹果芯片 Mac 重获 eGPU 支持，RTX PRO 6000 跑分逼近 M5 Ultra](https://www.ithome.com/1/050/841.htm)

Jeff Geerling 发布开源 Windfall，借第三方驱动让 Apple Silicon Mac 支持 AMD/英伟达外接显卡并驱动桌面。项目尚属实验性，需关闭 SIP，目前仅在 M4 Mac mini 与 MacBook Air 验证，并受接口带宽与兼容性限制。

rss · IT之家 · 1月1日 15:16

**标签**: `#开源`, `#eGPU`, `#Apple Silicon`

---

<a id="item-software-3"></a>
### [Cloudflare 因单一钓鱼举报对结账平台域名实施 clientHold](https://news.ycombinator.com/item?id=51150910)

2027 年 1 月 1 日，Cloudflare 因平台未回应一店铺冒充卫生部登录页的钓鱼举报，将域名置为 clientHold，致全部店铺、结账、控制台和 API 下线。平台早前漏看 12 月 23 日邮件；经支持升级后 1 小时恢复，总停机 3 小时 23 分钟。平台称举报邮件缺乏紧迫提示且无停服预警，并已在上周上线自动钓鱼检测。

hackernews · fishsander · 1月1日 19:22

**标签**: `#Cloudflare`, `#域名安全`, `#平台治理`

---

<a id="item-software-4"></a>
### [Keygraph 开源 AI 渗透测试工具 Shannon](https://github.com/KeygraphHQ/shannon)

Keygraph 开源 AI 渗透测试工具 Shannon，面向 Web 应用与 API，分析源码定位攻击路径并实际执行漏洞利用，仅在生成可用概念验证后报告。项目采用 AGPL-3.0，可在本地或 GitHub Actions 运行，需自备源码、模型凭证并承担模型费用。

rss · GitHub Trending - Daily · 1月1日 07:54

**标签**: `#开源项目`, `#安全工具`, `#AI Agent`

---

<a id="item-software-5"></a>
### [软件业瓶颈或在需求而非供给](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/)

文章以移动应用为例提出，软件业瓶颈可能在需求而非供给：用户未必需要更多功能。评论称 AI 虽加快开发却未必带来增长，有开发者发现增长主要来自少数固定功能，也有人认为 AI 产品仍显单薄；另有观点称企业瓶颈常是业务决策与外部环境。上述均为个人经验，原文未提供可核实内容。

hackernews · lokicik · 1月1日 15:43 · [社区讨论](https://news.ycombinator.com/item?id=51147917)

**标签**: `#软件工程`, `#AI编程`, `#行业分析`

---

<a id="item-software-6"></a>
### [手机飞线外接 GTX 1650：《反恐精英：起源》最高 180fps](https://www.ithome.com/1/050/833.htm)

IT 之家 1 月 1 日消息，博主 DZTerror 于 12 月 27 日发布视频，为刷入 Ubuntu 的 POCO X3 Pro（骁龙 860）飞线经 OCuLink 外接 GTX 1650 运行游戏。《反恐精英：起源》达 100～180fps，但《GTA 5》重载场景约 8fps，瓶颈在处理器。改装中还遇电池鼓包，提醒勿用主力机。

rss · IT之家 · 1月1日 14:20

**标签**: `#Linux`, `#手机改装`, `#外接显卡`

---

<a id="item-software-7"></a>
### [localhost 自动子域名](https://charemza.name/blog/posts/development/tips/subdomains-of-localhost/)

文章介绍 localhost 自动子域名。评论提醒 cookie 会跨端口共享；127.0.0.0/8 亦可提供多个本地地址，但有人质疑实为浏览器而非系统解析。RFC 6761 自 2013 年发布，至 2027 年 8.8.8.8 与 1.1.1.1 仍未实现其 SHOULD，Quad9 已支持。

hackernews · michalc · 1月1日 12:46 · [社区讨论](https://news.ycombinator.com/item?id=51146184)

**标签**: `#localhost`, `#web-development`, `#dns`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [华为上汽调整尚界合作：转为轻量化模式，上汽主导](https://36kr.com/p/4137741513877249?f=rss)

36 氪独家获悉，华为与上汽本周初敲定调整尚界合作，转为轻量化模式：产品定义、设计、渠道零售和服务体系由上汽主导，部分车型品牌营销华为仍深度参与。分析认为这有助于华为聚焦中高端，尚界现有 H5、Z7、Z7T，上汽接棒后或面临品牌向上考验。

rss · 36氪 · 1月1日 16:08

**标签**: `#鸿蒙智行`, `#上汽`, `#华为`

---

<a id="item-consumer-2"></a>
### [亚马逊玩具手机固件被曝暗藏联网程序](https://www.ithome.com/1/050/820.htm)

博主 Aaddrick Williams 借助 Claude 在亚马逊加拿大站售卖的 KOKODI PH05 玩具手机固件中发现隐藏联网程序，累计开机 20 天后会尝试联系服务器、上报 SIM 信息并接收短信等指令。设备无 SIM 卡槽、天线等联网硬件，Unicorn 模拟验证了其机制，但未见实际外发信息。

rss · IT之家 · 1月1日 13:05

**标签**: `#固件安全`, `#物联网`, `#儿童产品`

---

## Everyday Life

<a id="item-life-1"></a>
### [“月入过万”AI 培训围猎中老年人：有人交 6479 元仅赚 0.4 元](https://www.ithome.com/1/050/819.htm)

南方网调查报道，一批以“学 AI 剪辑月入过万”为噱头的培训瞄准中老年人，以免费课引流至微信群连环推销。学员交费数千元收益微薄，有人交 6479 元仅赚 0.4 元，占学费 0.006%；“不满意全额退款”多为口头承诺，退款难兑现，部分直播还以剧情嵌入带货。中消协已将数字技能培训列入七类技能培训投诉。

rss · IT之家 · 1月1日 12:59

**标签**: `#消费维权`, `#AI培训`, `#中老年人`

---

## China

<a id="item-domestic-1"></a>
### [广州中院裁定宣告恒大地产集团破产](https://36kr.com/newsflashes/4136831724709639?f=rss)

据广州中院公告，法院于 2026 年 8 月 21 日受理恒大地产破产清算并指定清算组为管理人。经审计清查，恒大地产不能清偿到期债务且资产不足清偿全部债务，无人申请重整或和解，法院于 2026 年 12 月 31 日裁定宣告其破产。

rss · 36氪 · 1月1日 01:47

**标签**: `#恒大地产`, `#破产清算`, `#房地产`

---

<a id="item-domestic-2"></a>
### [《跨境赌博防治条例》1 月 1 日起施行](https://www.ithome.com/1/050/830.htm)

据 IT 之家，《跨境赌博防治条例》1 月 1 日起施行，明确境内远程投注境外赌场、通过赌博网站或应用参与境外赌博属跨境赌博，禁止为赌博网站提供域名解析、跳转等服务，并将虚拟货币转移资金纳入监管。

rss · IT之家 · 1月1日 14:05

**标签**: `#跨境赌博`, `#政策法规`, `#网络治理`

---

## World

<a id="item-world-1"></a>
### [道氏公司向密西西比河排放创纪录疑似致癌物](https://floodlightnews.org/dow-dioxane-mississippi-river-louisiana/)

Floodlight 调查报道称，道氏公司（Dow）位于路易斯安那州的工厂向密西西比河排放了创纪录数量的疑似致癌物 1,4-二氧六环。该排放两年前已向当局报告，但监管机构未评估其后果，事件直到近期才进入公众视野。报道将此事置于当地长期工业污染和监管不力的背景下，引发对下游饮用水源及周边居民健康的担忧。

hackernews · Jimmc414 · 1月1日 05:54 · [社区讨论](https://news.ycombinator.com/item?id=51143406)

**「背景与监管缺口」** 据《卫报》报道，涉事工厂位于新奥尔良附近，2024 年非法向空气和密西西比河排放了超过 40 吨 1,4-二氧六环，违反了《清洁空气法》；该调查由 Floodlight 新闻室完成（tool-2-1）。ZeroHedge 报道称，美国环保署曾就 14 项《清洁空气法》违规通知道氏，其中 6 项与该次二氧六环排放有关，而环保署和路易斯安那州环境质量部均未罚款或采取有意义的执法行动（tool-2-2）。Common Dreams 还指出，与 40 多个州不同，路易斯安那州尚未针对饮用水源中的二氧六环污染建立保护标准（tool-2-3）。这些外部报道补充了事件背景，但该条目未提供原始报道全文或监管文件。

**「影响与信息边界」** 潜在受影响者包括工厂周边社区以及下游依赖密西西比河水源的居民。报道将事发地区与“癌症走廊”的长期工业污染联系起来，但监管机构未评估此次排放，因此现有信息无法确定实际暴露水平、饮用水是否超标或是否造成新增癌症病例。事件同时暴露出报告与问责环节的缺口：排放已上报，却未触发影响评估，也未及时引起公众注意；是否会展开调查、处罚或修复，目前尚无信息。

**「社区讨论」** 评论者多从监管失灵和地区污染常态化角度回应。marcyb5st 认为此类排放在该地区并不罕见，并称若无严厉刑责就难以改变，同时提到当地癌症发病率高于美国平均水平；这是个人判断，未附数据。throw10920 追问为何报告两年后仍无评估，猜测可能是邮件遗漏、跟进人员变动、垃圾邮件过滤或优先级排序所致，但均未获证实。qtqtqt 称查阅维基百科后了解到道氏 2024 年非法排放超过 40 吨、为近 30 年来向环保署报告的最大宗二氧六环排放之一。corvad 以休斯敦航道周边为例称类似污染“比想象中更常见”；ksec 则质疑为何美国比欧洲更常发生此类事件，并讨论减少日用品中的化学添加剂。这些均为社区观点或轶事，不能替代监管调查。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/environment/2026/dec/07/dow-chemical-cancer-causing-toxins-mississippi-river-louisiana">Dow dumped record amount of likely cancer -causing... | The Guardian</a></li>
<li><a href="https://www.zerohedge.com/medical/dow-chemical-dumped-massive-dose-likely-carcinogen-cancer-alley-upstream-million">Dow Chemical Dumped Massive Dose Of Likely... | ZeroHedge</a></li>
<li><a href="https://www.commondreams.org/news/dow-dioxane-dump-cancer-alley">Dow Released Likely Carcinogen in &#x27; Cancer Alley ... | Common Dreams</a></li>

</ul>
</details>

**标签**: `#环境污染`, `#美国`, `#监管失职`

---
{% endraw %}
