---
layout: default
title: "Horizon Summary: 2026-12-20 早报 (ZH)"
date: 2026-12-20 06:36:00 +0800
edition_label: " 早报"
lang: zh
---

{% raw %}
> 从 217 条内容中筛选出 15 条重要资讯。

---

**AI Frontiers**
1. 【重点关注】[OpenAI 模型 28 小时为 Etched 新硬件写出内核，达 roofline 97%](#item-ai-1) ⭐️ 8.5/10

**Code &amp; Open Source**
1. 【重点关注】[1Password 拟停用公司 Linux 设备](#item-software-1) ⭐️ 6.5/10
2. 【重点关注】[OpenAI 发布 Codex 插件示例库](#item-software-2) ⭐️ 6.5/10
3. 【快讯】[Superpowers：编程智能体技能框架](#item-software-3) ⭐️ 6.5/10
4. 【快讯】[微软调整驱动认证：2027 下半年起生产驱动须 WHCP 签名](#item-software-4) ⭐️ 6.0/10
5. 【快讯】[Google 开源 Gemini 技能库](#item-software-5) ⭐️ 6.0/10
6. 【快讯】[anarlog：本地优先开源会议笔记](#item-software-6) ⭐️ 6.0/10

**Consumer Tech**
1. 【快讯】[翻新内存进入低价手机](#item-consumer-1) ⭐️ 5.5/10
2. 【快讯】[蔚来 ET5T 发布：租电 17.08 万起，2027 年 4 月交付](#item-consumer-2) ⭐️ 5.5/10

**Everyday Life**
1. 【快讯】[三部门调查组认定尊界 V800 制动踏板结构强度设计有问题，江淮将召回](#item-life-1) ⭐️ 7.0/10
2. 【快讯】[肇庆启动中小学 AI 教育全覆盖项目](#item-life-2) ⭐️ 6.0/10
3. 【快讯】[南铁 19 日 18 时启动二级应急处置应对雨雪冰冻](#item-life-3) ⭐️ 6.0/10
4. 【快讯】[成年居民健康生活方式行动指南发布](#item-life-4) ⭐️ 6.0/10
5. 【快讯】[中央气象台 12 月 19 日 10 时发布暴雪黄色预警](#item-life-5) ⭐️ 6.0/10
6. 【快讯】[强降雪区域东移 多地气温创下半年新低](#item-life-6) ⭐️ 6.0/10

---

## AI Frontiers

<a id="item-ai-1"></a>
### [OpenAI 模型 28 小时为 Etched 新硬件写出内核，达 roofline 97%](https://openai.com/index/faster-inference-with-etched/) ⭐️ 8.5/10

OpenAI 与 Etched 称，模型从未见过该架构，仅凭文档从零写出 Kimi-K3 内核，28 小时优化至 roofline 97%；另称 prefill 提升 14.2%、DeepSeek-V3.1 解码在并发 1/16/256 下提升 27%/49%/116%，输出相似度超 0.999。为厂商公布的实验结果，未见第三方复现。

telegram · zaihuapd · 12月19日 04:18

**标签**: `#OpenAI`, `#inference optimization`, `#kernel development`

---

## Code &amp; Open Source

<a id="item-software-1"></a>
### [1Password 拟停用公司 Linux 设备](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) ⭐️ 6.5/10

1Password 称，一起始于虚假求职面试的入侵促使其停止使用公司 Linux 设备，并以技术手段阻断对公司机器的入站远程访问，此前该类访问仅由政策禁止。评论者认为 Linux 的 MDM 能力薄弱，但此为社区观点，非官方说明。

hackernews · taubek · 12月19日 15:15 · [社区讨论](https://news.ycombinator.com/item?id=50965782)

**标签**: `#1Password`, `#Linux`, `#MDM`

---

<a id="item-software-2"></a>
### [OpenAI 发布 Codex 插件示例库](https://github.com/openai/plugins) ⭐️ 6.5/10

OpenAI 于 2026 年 12 月 19 日发布 Codex 插件示例库，说明插件清单结构、skills 与 MCP 等扩展面及 marketplace 配置，并收录 Figma、Notion、iOS/macOS/Web 等示例。为开发者编写插件提供可复用模板，属文档与示例而非新功能；API 密钥登录用户使用独立 marketplace。首批收录哪些插件以仓库为准。

rss · GitHub Trending - Daily · 12月19日 05:53

**标签**: `#Codex plugins`, `#OpenAI Codex`

---

<a id="item-software-3"></a>
### [Superpowers：编程智能体技能框架](https://github.com/obra/superpowers) ⭐️ 6.5/10

GitHub Trending 2026-12-19：obra/superpowers 自述为编程智能体的可组合技能方法，可装于多种工具，效果未验证。

rss · GitHub Trending - Daily · 12月19日 05:53

**标签**: `#coding agents`, `#developer tools`

---

<a id="item-software-4"></a>
### [微软调整驱动认证：2027 下半年起生产驱动须 WHCP 签名](https://techcommunity.microsoft.com/blog/hardware-dev-center/driver-certification-requirements-are-changing-attestation-signing-for-testing-w/4583417) ⭐️ 6.0/10

微软宣布 2027 下半年起零售 Windows 设备生产驱动须经 HLK 测试和 WHCP 签名，Attestation 仅限测试；non-PnP 驱动该签名 2028 上半年弃用。

telegram · zaihuapd · 12月19日 13:16

**标签**: `#Windows drivers`, `#Microsoft`

---

<a id="item-software-5"></a>
### [Google 开源 Gemini 技能库](https://github.com/google-gemini/gemini-skills) ⭐️ 6.0/10

Google 开源 gemini-skills（2026-12-19）：Gemini API/SDK 技能库，官方评估称代码正确率升至 87%和 96%，尚无第三方验证。

rss · GitHub Trending - Daily · 12月19日 05:53

**标签**: `#Gemini`, `#LLM tooling`

---

<a id="item-software-6"></a>
### [anarlog：本地优先开源会议笔记](https://github.com/fastrepl/anarlog) ⭐️ 6.0/10

开源 MIT、本地优先的 Rust/GPUI 会议笔记 anarlog：转写可本机、笔记存本地 SQLite、支持自带密钥；仅据仓库描述，功能与采用度未验证。

rss · GitHub Trending - Daily · 12月19日 05:53

**标签**: `#open source`, `#AI notetaking`

---

## Consumer Tech

<a id="item-consumer-1"></a>
### [翻新内存进入低价手机](https://mp.weixin.qq.com/s/gLxtWfAOfoIlJgR5WNlJzA) ⭐️ 5.5/10

Counterpoint 数据显示 2026 年约 2000 万台手机用翻新内存，2027 年或超 5000 万台；主流品牌未采用，多为低价非正规机型。

telegram · zaihuapd · 12月19日 14:51

**标签**: `#memory chips`, `#smartphones`

---

<a id="item-consumer-2"></a>
### [蔚来 ET5T 发布：租电 17.08 万起，2027 年 4 月交付](https://www.ithome.com/1/044/602.htm) ⭐️ 5.5/10

蔚来在 2026 NIO Day 发布全新 ET5T，租电 17.08 万元起、整车 27.88 万元起，宣称 CLTC 最高 805 公里，2027 年 4 月上旬交付。

rss · IT之家 · 12月19日 12:55

**标签**: `#蔚来ET5T`, `#电动汽车`

---

## Everyday Life

<a id="item-life-1"></a>
### [三部门调查组认定尊界 V800 制动踏板结构强度设计有问题，江淮将召回](https://mp.weixin.qq.com/s/L7lIVlNex5k5okmwGEs-8A) ⭐️ 7.0/10

据 Telegram 频道转述（标注人民日报）：三部门联合调查组认定尊界 V800 制动踏板断裂源于结构强度设计问题，江淮称立即启动召回；结论细节待官方通报核实。

telegram · zaihuapd · 12月19日 01:10

**标签**: `#尊界V800`, `#汽车召回`

---

<a id="item-life-2"></a>
### [肇庆启动中小学 AI 教育全覆盖项目](https://www.chinanews.com.cn/sh/2026/12-19/10751791.shtml) ⭐️ 6.0/10

广东肇庆 12 月 19 日启动中小学人工智能教育全覆盖项目，计划 2027 年起全市中小学开设 AI 通识课，按小学、初中、高中梯度培养，拟用两到三年推进全覆盖。

rss · 中国新闻网 · 社会 · 12月19日 13:17

**标签**: `#中小学AI教育`, `#肇庆`

---

<a id="item-life-3"></a>
### [南铁 19 日 18 时启动二级应急处置应对雨雪冰冻](https://www.chinanews.com.cn/sh/2026/12-19/10751756.shtml) ⭐️ 6.0/10

南铁称，为保障铁路运输安全，12 月 19 日 18 时起启动二级应急处置，应对低温雨雪天气的不利影响；未说明具体线路、停运情况及旅客措施。

rss · 中国新闻网 · 社会 · 12月19日 12:27

**标签**: `#南铁`, `#雨雪冰冻天气`

---

<a id="item-life-4"></a>
### [成年居民健康生活方式行动指南发布](https://news.google.com/rss/articles/CBMigwFBVV95cUxQa0wxdjEwT3RMZHVoWG5hY21NZFhhY2VfU2xXV1ZPemlocXV1SUtnTWQ4cUdvSmxkYWFuc3Vzb1lCXzNNWnJxNXkyYW5uY192UEhvMnNSMjVtbUlMV05HMUlVMEpmYWlxb19EcE1mZm54Q3FSVUZkbmlqaklhU250Z3RUTQ?oc=5) ⭐️ 6.0/10

新华网报道成年居民健康生活方式行动指南发布，旨在为日常健康行为提供指导；发布机构、生效时间及具体条款未见披露。

rss · 新华社 · 新华网（Google News） · 12月19日 14:16

**标签**: `#健康指南`, `#公共卫生`

---

<a id="item-life-5"></a>
### [中央气象台 12 月 19 日 10 时发布暴雪黄色预警](https://news.google.com/rss/articles/CBMigwFBVV95cUxQQnpvNDBEYmdwSlpyRjJRMXlUUmRwRTNleWp2MjVNT1RCN0VfTzFYcUdKYUlDVnZqV3BPOW1LZ2EwMWUxS1lrT0NIcVM1bm9UTGJ4WG9aNzhFLXUwNnpkdlJmbG9KalJ0aWFOclMydHFSTlAtRnBwckZiNmtlQXFrblF1VQ?oc=5) ⭐️ 6.0/10

中央气象台于 12 月 19 日 10 时发布暴雪黄色预警，提示降雪风险；但条目仅有标题，受影响区域、降雪量与持续时间等具体信息无法核实。

rss · 新华社 · 新华网（Google News） · 12月19日 02:31

**标签**: `#暴雪预警`, `#天气`

---

<a id="item-life-6"></a>
### [强降雪区域东移 多地气温创下半年新低](https://news.weather.com.cn/2026/12/4901062.shtml) ⭐️ 6.0/10

中国天气网 12 月 19 日称，强降雪东移，安徽南部、湖南东部、江西北部、浙江西北部等地或有暴雪至大暴雪；20—21 日晨多地最低气温或创下半年新低。

rss · 中国天气网 · 12月19日 08:00

**标签**: `#强降雪预警`, `#寒潮低温`

---
{% endraw %}
