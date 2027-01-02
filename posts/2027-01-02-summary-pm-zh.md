---
layout: default
title: "Horizon Summary: 2027-01-02 晚报 (ZH)"
date: 2027-01-02 17:30:00 +0800
edition_label: " 晚报"
lang: zh
---

{% raw %}
> 从 284 条内容中筛选出 15 条重要资讯。

---

**本期概览** [伊朗向至少七国发动报复打击，并威胁攻击海湾停靠油轮](#item-world-1) · [电子产品信息清除强制性国标实施：旧手机未清除数据禁售](#item-consumer-1) · [Givaudan Sense Colour 失控反应爆炸事故调查报告](#item-world-2)

**AI Frontiers**
1. 【重点关注】[Anthropic 在美三州试点 Claude 注册年龄核验，未满 18 岁不可用](#item-ai-1)
2. 【重点关注】[AI 按摩机器人自营门店已实现盈利](#item-ai-2)
3. 【重点关注】[游戏 UI 数据库遭抓取 AI 重绘，原作者称六年心血被拿走](#item-ai-3)
4. 【重点关注】[马斯克、杨立昆：大模型无法实时控制机器人](#item-ai-4)

**Code &amp; Open Source**
1. 【重点关注】[用 300 行 C 挑战 Rust HashMap：评论质疑性能比较缺乏权衡](#item-software-1)
2. 【重点关注】[将 Linux Wi-Fi 驱动移至用户态运行](#item-software-2)
3. 【重点关注】[Show HN：OoOpsie——乱序流水线模拟器与交互式探索器](#item-software-3)
4. 【重点关注】[索泰 RTX 2070 Super 成功开核，3072 个 CUDA 核心追平 RTX 2080 Super](#item-software-4)

**Consumer Tech**
1. 【深度阅读】[电子产品信息清除强制性国标实施：旧手机未清除数据禁售](#item-consumer-1)
2. 【重点关注】[Plaud 确认部分用户录音与 AI 摘要遭未授权访问](#item-consumer-2)

**China**
1. 【重点关注】[实测 10 家医院线上适老化挂号：普遍需 7 至 11 步，异地代办常卡人脸识别](#item-domestic-1)

**World**
1. 【深度阅读】[伊朗向至少七国发动报复打击，并威胁攻击海湾停靠油轮](#item-world-1)
2. 【重点关注】[Givaudan Sense Colour 失控反应爆炸事故调查报告](#item-world-2)
3. 【重点关注】[消息人士：伊朗在 2 月美以空袭后才尝试芬太尼武器化](#item-world-3)
4. 【重点关注】[伊朗打击前 Polymarket 新账户异常下注](#item-world-4)

---

## AI Frontiers

<a id="item-ai-1"></a>
### [Anthropic 在美三州试点 Claude 注册年龄核验，未满 18 岁不可用](https://www.ithome.com/1/050/973.htm)

IT 之家 1 月 2 日消息，Anthropic 依据加州、科罗拉多州和纽约州新规，自 2027 年 1 月 1 日起对三州部分新账号在注册时及发送首条消息前实施年龄核验，未满 18 岁无法使用 Claude。核验按邮箱、自拍估龄、证件递进，未通过账号暂停；目前仅覆盖网页端与桌面端新账号。

rss · IT之家 · 1月2日 09:06

**标签**: `#Claude`, `#年龄核验`, `#隐私`

---

<a id="item-ai-2"></a>
### [AI 按摩机器人自营门店已实现盈利](https://36kr.com/p/4137839154292482?f=rss)

36 氪报道，非常解压以自营小店运营 AI 按摩机器人，每店 40—60 平方米、4—8 台设备，定价 10 分钟 29.9 元起；目前已开五家店，均可月度盈利，单店月净利数万元，周复购率超两成，回本约 10 个月。公司计划一年内扩至 100 家，但规模化仍待验证。

rss · 36氪 · 1月2日 01:00

**标签**: `#AI机器人`, `#商业模式`, `#消费服务`

---

<a id="item-ai-3"></a>
### [游戏 UI 数据库遭抓取 AI 重绘，原作者称六年心血被拿走](https://www.ithome.com/1/050/969.htm)

Game UI Database 创始人 Edd Coates 指控 OpenGame 抓取其截图并用 AI 重绘，上线同名库。OpenGame 联合创始人 Rishi Prasad 称约 24%在架图片疑似源自该站，已移除，但拒绝改名并否认整体抄袭；Coates 称同名系刻意误导，是否采取法律手段未说明。

rss · IT之家 · 1月2日 08:54

**标签**: `#AI版权`, `#数据抓取`, `#游戏UI`

---

<a id="item-ai-4"></a>
### [马斯克、杨立昆：大模型无法实时控制机器人](https://www.ithome.com/1/050/945.htm)

1 月 1 日，马斯克与杨立昆在 X 讨论 Optimus 架构并达成共识：大模型功耗与延迟难满足实时控制。马斯克称采用卷积编码器加小型 Transformer 解码器，智能主要在编码器，动作约每 55 毫秒一次、视觉延迟约 110 毫秒；杨立昆主张机器人应走世界模型路线。

rss · IT之家 · 1月2日 05:49

**标签**: `#机器人`, `#AI架构`, `#实时控制`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [用 300 行 C 挑战 Rust HashMap：评论质疑性能比较缺乏权衡](https://fredric-cover.me/outperforming-rusts-hashmap-with-300-lines-of-c/)

作者以约 300 行 C 实现挑战 Rust 的 HashMap；所给材料未含源码细节或基准条件。评论者认为优势可能来自 C 编译器的短字符串优化或更快的哈希器，比较还需考虑键类型与权衡，并质疑未说明取舍却称“超越”。

hackernews · fredric-cover · 1月1日 23:40 · [社区讨论](https://news.ycombinator.com/item?id=51153896)

**标签**: `#hashmap`, `#性能优化`, `#rust`

---

<a id="item-software-2"></a>
### [将 Linux Wi-Fi 驱动移至用户态运行](https://media.ccc.de/v/40c3-2663-the-kernel-is-optional-running-wi-fi-drivers-in-userspace)

CCC 演讲介绍将真实 Linux Wi-Fi 驱动移出内核、作为用户态进程运行，并开源 Exsul 项目。评论称其工程量巨大，也讨论了与 wifibox 虚拟机方案及移植到其他系统的取舍。

hackernews · titusblair · 1月1日 16:58 · [社区讨论](https://news.ycombinator.com/item?id=51148809)

**标签**: `#linux`, `#wifi-drivers`, `#userspace`

---

<a id="item-software-3"></a>
### [Show HN：OoOpsie——乱序流水线模拟器与交互式探索器](https://ooopsie.dev/)

Matt Godbolt 发布 OoOpsie，一个可交互的 CPU 乱序流水线可视化工具，支持多种 CPU 类型实验，站点声明借助了大量 AI 辅助。评论者推荐命令行工具 llvm-mca，也有人称其为教学利器，并建议去掉 3D 界面。

hackernews · mattgodbolt · 1月1日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51146566)

**标签**: `#cpu`, `#模拟器`, `#编译器`

---

<a id="item-software-4"></a>
### [索泰 RTX 2070 Super 成功开核，3072 个 CUDA 核心追平 RTX 2080 Super](https://www.ithome.com/1/050/954.htm)

2026 年 12 月 31 日，玩家用 nv-uefi-unlocker 将索泰 RTX 2070 Super 从 2560 个 CUDA 核心解锁至 3072 个，追平 RTX 2080 Super，Superposition 最高提升 18.4%；但断电即失效，240W 下热点达 95℃，稳定性存疑。

rss · IT之家 · 1月2日 06:55

**标签**: `#GPU开核`, `#开源工具`, `#硬件性能`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [电子产品信息清除强制性国标实施：旧手机未清除数据禁售](https://www.ithome.com/1/050/958.htm)

强制性国家标准 GB 46864—2025《数据安全技术 电子产品信息清除技术要求》于 2027 年 1 月 1 日实施。标准要求回收经营者按存储介质清除用户数据，并在再次销售前验证效果；未清除的设备禁止再销售和运输出境。恢复出厂设置仅删除文件目录，数据仍可能被恢复，因此标准提出数据覆写、块擦除等要求。部分回收平台已调整流程，但仍有平台协议把清除义务设为“有权但无义务”。

rss · IT之家 · 1月2日 07:29

**「背景」** 标准起草人之一、中国电子技术标准化研究院网络安全研究中心测评实验室副主任何延哲介绍，恢复出厂设置只是删除文件目录，数据仍保存在存储介质中，设备落入不法分子手中后可通过技术手段恢复。新国标据此要求采用数据覆写、块擦除等方式，并覆盖通讯录、应用程序数据、账号口令、缓存数据等。外部背景显示，该标准由中央网信办提出并归口，公开标准页面载明其规定电子产品信息清除的基本要求、功能要求及二手电子产品信息清除过程要求。

**「影响与待观察问题」** 厂商须提供内置信息清除功能，无法开发的须提供外部或第三方工具信息、免费清除服务；回收经营者须按存储介质特点清除、销售前验证，并记录清除与验证结果不少于 3 年。爱回收称已对每台回收设备做覆写深度清除，转转称正修改协议并增加隐私复核抽检，中资环电子技术研究（深圳）有限公司称将逐台签发《信息清除证书》。电子产品信息清除公共服务平台已上线并接入部分回收商日志，但报道同时发现仍有平台将用户列为唯一义务方，何延哲表示平台协议与强制性国标冲突时优先执行国家标准。现有报道未给出各平台的全面合规核查结果，也未说明未达标回收商的处罚案例。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cac.gov.cn/2025-12/14/c_1767349770073163.htm">cac.gov.cn/ 2025 -12/14/c_1767349770073163.htm</a></li>
<li><a href="https://www.biaozhun.org/guojia/383992.html">GB 46864 - 2025 ...</a></li>

</ul>
</details>

**标签**: `#数据安全`, `#二手回收`, `#国家标准`

---

<a id="item-consumer-2"></a>
### [Plaud 确认部分用户录音与 AI 摘要遭未授权访问](https://www.ithome.com/1/050/952.htm)

Plaud 于 2026 年 12 月 31 日确认，部分用户的录音、转写文字和 AI 摘要遭未授权访问，受影响人数未公布。公司称 12 月 15 日发现 AWS 云存储异常，现已修复，尚无数据被滥用证据；建议用户开启两步验证，并为部分用户提供 90 天会员补偿。

rss · IT之家 · 1月2日 06:50

**标签**: `#数据泄露`, `#AI录音设备`, `#账号安全`

---

## China

<a id="item-domestic-1"></a>
### [实测 10 家医院线上适老化挂号：普遍需 7 至 11 步，异地代办常卡人脸识别](https://m.thepaper.cn/newsDetail_forward_34833450)

澎湃新闻实测 10 家医院微信小程序和支付宝端发现，微信端 9 家设老年版等适老化入口，但完成挂号普遍需 7 至 11 步，个别医院要求先填职业、单位等建卡；支付宝端仅 1 家设老年版。异地代办规则不一，多家仍需就诊人本人人脸识别，专家建议统一核验授权规则。

rss · 澎湃新闻 · 要闻 · 1月2日 07:09

**标签**: `#适老化`, `#医院挂号`, `#人脸识别`

---

## World

<a id="item-world-1"></a>
### [伊朗向至少七国发动报复打击，并威胁攻击海湾停靠油轮](https://www.zaobao.com/news/world/story20270102-10237653)

1 月 2 日，伊朗革命卫队称，为报复美以新一轮袭击，已启动“法特赫·穆宾”行动，向以色列及沙特、阿联酋、卡塔尔、巴林、科威特、约旦发动导弹和无人机打击，多国防空拦截，约旦称击落 7 枚导弹，迪拜有拦截碎片造成 1 死 2 伤。伊朗同时宣布禁止油轮停靠波斯湾和阿曼湾码头，并威胁将违反者视为合法打击目标；美军也暂停霍尔木兹海峡护航，地区冲突进一步波及海湾航运与全球能源通道。

rss · 联合早报 · 最新国际 · 1月2日 08:33

**「冲突背景」** 这场冲突始于 2026 年 2 月底美以对伊朗的联合打击，报道指出首轮袭击导致伊朗最高领袖哈梅内伊身亡。此后战事持续约 10 个月，虽在夏季后多为零星交火，但双方在关键问题上均未妥协，霍尔木兹海峡及其航运安全始终是热点。伊朗港口受阻、中东航运遭袭已推高全球能源成本和通胀。近期压力与外交均未取得突破，美以再次发动代号为“True Alliance”的打击，目标包括伊朗指挥官、导弹发射阵地和防空系统；伊朗革命卫队则将首轮反击称为“法特赫·穆宾”行动。值得注意的是，德黑兰原定于 1 月 4 日接待土耳其、巴基斯坦、沙特、卡塔尔和埃及外长，磋商如何为危机降级。

**「地区影响与核验边界」** 打击范围覆盖以色列及六个阿拉伯国家，沙特、约旦分别称拦截 7 枚来袭导弹，阿联酋、卡塔尔、巴林和科威特均报告防空拦截或导弹威胁。迪拜媒体办公室称，拦截坠落碎片击中纳德阿尔舍巴区建筑，造成一名印度籍人士死亡、两人受伤；卡塔尔初步评估住宅区未受损。伊朗革命卫队还宣布禁止油轮停靠波斯湾和阿曼湾码头，并称将把违反者列为打击目标，这直接威胁已经承压的海湾航运和能源出口；美媒报道美军已通知航运公司暂停霍尔木兹海峡护航。另一方面，以军称正打击伊朗数百个军事目标，伊朗原子能组织称福尔道核设施遇袭但无辐射风险；这些战果、设施受损及辐射安全说法均尚缺独立核实，伊朗官员死讯等报道也未获伊方证实，人员伤亡和实际破坏规模仍不完整。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.euronews.com/2027/01/02/us-and-israel-launch-massive-strikes-across-iran-trump-warns-tehran-against-retaliation">Breaking news. - US, Israel launch new major combat operations ...</a></li>
<li><a href="https://www.globaltimes.cn/page/202701/1377291.shtml">Iran strikes back after US- Israel attack, as explosions... - Global Times</a></li>
<li><a href="https://www.bbc.com/news/articles/ck9ddqxx042do">What we know about US and Israel&#x27;s latest strikes on Iran</a></li>
<li><a href="https://www.reuters.com/world/europe/iran-renews-threats-hit-global-economy-if-us-strikes-again-2027-01-01/">US, Israel strike Iran in major escalation of 10-month-old war</a></li>
<li><a href="https://www.zaobao.com/news/world/story20270102-10236636">伊朗福尔道核设施遭到美以袭击</a></li>
<li><a href="https://m.thepaper.cn/newsDetail_forward_34839800">美媒称美军暂停在霍尔木兹海峡提供护航</a></li>
<li><a href="https://m.thepaper.cn/newsDetail_forward_34839788">以媒称伊朗武装部队总参谋部副部长在袭击中身亡</a></li>
<li><a href="https://h.xinhuaxmt.com/vh512/app/13448042">美以伊战事再起，新华社记者一线直击</a></li>
<li><a href="https://www.zaobao.com/news/world/story20270102-10237156">伊朗禁止所有油轮停靠波斯湾和阿曼湾码头</a></li>

</ul>
</details>

**标签**: `#伊朗`, `#西亚冲突`, `#导弹袭击`

---

<a id="item-world-2"></a>
### [Givaudan Sense Colour 失控反应爆炸事故调查报告](https://www.csb.gov/assets/1/20/givaudan_investigation_report_publication.pdf)

美国化学品安全委员会发布 Givaudan Sense Colour 工厂失控反应爆炸事故调查报告，揭示系统性缺陷；社区讨论提到阀门定位器未能找回、事故前约 15 分钟窗口、泄放能力不足以及压力温度控制问题。

hackernews · Jimmc414 · 1月2日 04:43 · [社区讨论](https://news.ycombinator.com/item?id=51156396)

**标签**: `#化工安全`, `#事故调查`, `#制造业`

---

<a id="item-world-3"></a>
### [消息人士：伊朗在 2 月美以空袭后才尝试芬太尼武器化](https://www.reuters.com/world/middle-east/irans-effort-weaponize-fentanyl-started-after-february-us-israeli-attacks-2027-01-02/)

2027 年 1 月 2 日路透社报道，特朗普称伊朗计划向人口密集区散布气溶胶化芬太尼，并以此为由发动新一轮空袭，但未提供证据。两名知情人士称，伊朗在 2 月 28 日美以空袭后才开始研究芬太尼气溶胶化，尚未成功；民主党议员希姆斯称审阅情报后未见迫在眉睫的威胁。

rss · Reuters World · 1月2日 04:59

**标签**: `#伊朗`, `#芬太尼`, `#美伊冲突`

---

<a id="item-world-4"></a>
### [伊朗打击前 Polymarket 新账户异常下注](https://www.petervijeh.com/projects/iran-strike)

作者称，伊朗打击前 174 个新 Polymarket 账户下注量为常态 18.6 倍，但未证实内幕交易。评论者对是否存在内幕交易看法不一：有人认为预测市场缺乏监管、易滋生腐败，也有人指出撤侨预警、空域和官方警告等公开信号足以提前判断，另有观点肯定其即时反映信息的作用。

hackernews · p-s-v · 1月2日 01:59 · [社区讨论](https://news.ycombinator.com/item?id=51155182)

**标签**: `#prediction-markets`, `#iran`, `#insider-trading`

---
{% endraw %}
