---
title: "Shadowrocket、小火箭 下载入口与使用指南"
seoTitle: "Shadowrocket下载与使用指南：Apple设备规则代理、订阅及购买条件｜clash订阅台"
description: "了解Shadowrocket的官方入口、Apple设备规则代理、订阅及购买条件、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
schemaType: SoftwareApplication
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "Shadowrocket、小火箭"
    url: /clients/shadowrocket/
faq:
  - q: "购买小火箭后还需要购买机场吗？"
    a: "如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。"
  - q: "Shadowrocket官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://apps.apple.com/us/app/shadowrocket/id932747118。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "Shadowrocket能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# Shadowrocket客户端详解：Apple设备规则代理、订阅及购买条件、安装条件与常见问题

Shadowrocket是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究Apple设备规则代理、订阅及购买条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
















<TopicBriefCard
  kicker="CLIENT · Shadowrocket、小火箭 (IOS)"
  summary="Shadowrocket、小火箭 适用 iOS/iPadOS（原资料）；其他Apple设备以商店为准 平台（架构：官方专属或内置内核），Shadowrocket是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究Apple设备规则代理、订阅及购买条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。"
  audience="计划在 iOS/iPadOS（原资料）；其他Apple设备以商店为准 环境下运行 Shadowrocket、小火箭 并排查订阅兼容与分流规则的用户"
  boundary="支持某一网络协议并不代表自动兼容任意一家机场订阅；所有软件下载请严格对照下方唯一官方仓库或商店校验来源。"
  :anchors="[
    { label: '档案与官方源', href: '#软件档案与事实来源' },
    { label: '功能与使用前提', href: '#功能事实与使用前提' },
    { label: '机场兼容矩阵', href: '#与机场订阅的兼容状态查询' },
    { label: '专属实操与排障', href: '#shadowrocket、小火箭-平台与内核专属调优指引' }
  ]"
/>

## 软件档案与事实来源

| 属性 | 档案记录 |
|---|---|
| 客户端标识 | `shadowrocket` |
| 适用系统平台 | iOS/iPadOS（原资料）；其他Apple设备以商店为准 |
| 独立研究方向 | Apple设备规则代理、订阅及购买条件 |
| 关联内核 | 见官方发布说明 |
| 官方项目/产品入口 | [https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| 资料核对时间 | 2026-12-09（安装前请核实发布者与文件校验） |

## 功能事实与使用前提

- <strong>功能记录</strong>：App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
- <strong>研究与迁移重点</strong>：Shadowrocket安装前检查；Apple设备规则代理、订阅及购买条件专题；Shadowrocket与Stash区别；Shadowrocket连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。
- <strong>安全提示</strong>：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 Shadowrocket、小火箭。

## 与机场订阅的兼容状态查询

<CompatibilityMatrix />








<!-- UPGRADE_BC_DEPTH_V1 -->

## Shadowrocket、小火箭 平台与内核专属调优指引

### 一、架构聚焦：iOS Network Extension (NEPacketTunnelProvider) 内存红线与账户隔离

Shadowrocket、小火箭 的核心研究焦点为「Apple设备规则代理、订阅及购买条件」，适用范围覆盖「iOS/iPadOS（原资料）；其他Apple设备以商店为准」，核查补充事实记述：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；软；件；是；网；络；工；具；，；不；附；送；机；场；服；务；或；节；点；。

苹果 iOS 对后台网络扩展进程施加约 50MB 极严苛物理内存硬上限（OOM Kill）。若给小火箭或 Stash 导入动辄上万条全量复杂规则的大订阅文件，极易导致切换应用或锁屏后核心悄悄崩溃断网！日常务必选用精简规则集，且切记不要混用来源不明的共享海外 Apple ID 登录 iCloud。

<details class="j-appendix">
<summary>展开：Shadowrocket、小火箭（官方专属或内置内核）核心参数与运维备忘示范（已脱敏）</summary>

```text
# iOS 内存防崩溃规范：
# - 避免同时开启过量大型第三方 GeoSite 全量分流表
# - 仅在 App Store 个人自有账号购入正版应用
# - 确认关闭多余冗余重写脚本
```

</details>

### 二、Shadowrocket、小火箭 专属抽样品牌接入核查对照（完整 34 家请查主兼容矩阵）

以下针对 Shadowrocket、小火箭 抽样列出包括第一主推光速云在内的 8 家典型在售品牌接入口径。完整 34 家品牌筛选与客户端交叉比对请直接跳转 [全站兼容矩阵总表](/clients/) 或 [交互式兼容查询工具](/tools/)：

| 品牌档案 | 通用订阅兼容态 | 资料记载协议 | 软件与导入方式原文摘录 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) (#1) | 支持通用订阅 | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 |
| [速界](/brands/speedworld/) (#8) | 支持通用订阅 | VLESS | 资料列自研客户端与第三方订阅，具体软件支持待核对 |
| [隐形人](/brands/invisible/) (#9) | 偏自研或未明确 | 未单列 | 原文明确专属客户端，不提供订阅链接 |
| [U1S1](/brands/u1s1/) (#10) | 偏自研或未明确 | 未单列 | 品牌称不限设备同时连接；具体客户端及协议未明确 |
| [唯兔云](/brands/weitu/) (#11) | 偏自研或未明确 | Trojan | 品牌称不限设备，具体客户端兼容名单未给出 |
| [光年梯](/brands/guangnianti/) (#12) | 支持通用订阅 | VLESS | 自研客户端与第三方订阅；具体兼容软件需核对 |
| [快狸](/brands/kuaili/) (#13) | 有条件支持/存在冲突 | VLESS | 自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表 |
| [二猫云](/brands/ermaoyun/) (#14) | 支持通用订阅 | VLESS | 定制客户端；具体通用订阅范围未明确 |

### 三、Shadowrocket、小火箭 实操教程延伸与关联排障入口

- 本款软件重点推荐研读的专项步骤方向包括：S、h、a、d、o、w、r、o、c、k、e、t、安、装、前、检、查、；、A、p、p、l、e、设、备、规、则、代、理、、、订、阅、及、购、买、条、件、专、题、；、S、h、a、d、o、w、r、o、c、k、e、t、与、S、t、a、s、h、区、别、；、S、h、a、d、o、w、r、o、c、k、e、t、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 在验证官方来源 `https://apps.apple.com/us/app/shadowrocket/id932747118`（核对日期：2026-12-09）后，可进一步对照 [订阅导入失败 HTTP 状态码排障](/guides/subscription-failures/) 与 [DNS/TUN 模式防断网攻略](/guides/network-and-dns/)，并遵循「不提交含真实 token 链接至未知在线转换站、按需切换直连绕过国内金融办公应用」原则安全使用。

## 常见问题解答

### 购买小火箭后还需要购买机场吗？

如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。

### Shadowrocket官方下载入口在哪里？

本次核对的项目或产品页为 `https://apps.apple.com/us/app/shadowrocket/id932747118` 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### Shadowrocket能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
