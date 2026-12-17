---
title: "SFI、sing-box（SFI） 下载入口与使用指南"
seoTitle: "sing-box for iOS下载与使用指南：Apple官方客户端、配置及分发状态｜clash订阅台"
description: "了解sing-box for iOS的官方入口、Apple官方客户端、配置及分发状态、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
schemaType: SoftwareApplication
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "SFI、sing-box（SFI）"
    url: /clients/sing-box-ios/
faq:
  - q: "找不到旧名称的sing-box应用怎么办？"
    a: "先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。"
  - q: "sing-box for iOS官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "sing-box for iOS能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# sing-box for iOS客户端详解：Apple官方客户端、配置及分发状态、安装条件与常见问题

sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
















<TopicBriefCard
  kicker="CLIENT · SFI、sing-box（SFI） (IOS)"
  summary="SFI、sing-box（SFI） 适用 iOS/iPadOS 平台（架构：官方专属或内置内核），sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。"
  audience="计划在 iOS/iPadOS 环境下运行 SFI、sing-box（SFI） 并排查订阅兼容与分流规则的用户"
  boundary="支持某一网络协议并不代表自动兼容任意一家机场订阅；所有软件下载请严格对照下方唯一官方仓库或商店校验来源。"
  :anchors="[
    { label: '档案与官方源', href: '#软件档案与事实来源' },
    { label: '功能与使用前提', href: '#功能事实与使用前提' },
    { label: '机场兼容矩阵', href: '#与机场订阅的兼容状态查询' },
    { label: '专属实操与排障', href: '#sfi、sing-box-sfi-平台与内核专属调优指引' }
  ]"
/>

## 软件档案与事实来源

| 属性 | 档案记录 |
|---|---|
| 客户端标识 | `sing-box-ios` |
| 适用系统平台 | iOS/iPadOS |
| 独立研究方向 | Apple官方客户端、配置及分发状态 |
| 关联内核 | 见官方发布说明 |
| 官方项目/产品入口 | [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/) |
| 资料核对时间 | 2026-12-09（安装前请核实发布者与文件校验） |

## 功能事实与使用前提

- <strong>功能记录</strong>：官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- <strong>研究与迁移重点</strong>：sing-box for iOS安装前检查；Apple官方客户端、配置及分发状态专题；sing-box for iOS与Hiddify区别；sing-box for iOS连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。
- <strong>安全提示</strong>：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 SFI、sing-box（SFI）。

## 与机场订阅的兼容状态查询

<CompatibilityMatrix />








<!-- UPGRADE_BC_DEPTH_V1 -->

## SFI、sing-box（SFI） 平台与内核专属调优指引

### 一、架构聚焦：iOS Network Extension (NEPacketTunnelProvider) 内存红线与账户隔离

SFI、sing-box（SFI） 的核心研究焦点为「Apple官方客户端、配置及分发状态」，适用范围覆盖「iOS/iPadOS」，核查补充事实记述：官；方；A；p；p；l；e；平；台；文；档；确；认；S；F；I；/；S；F；M；/；S；F；T；命；名；体；系；；；A；p；p；；S；t；o；r；e；名；称；与；分；发；渠；道；可；能；变；化；，；实；际；入；口；需；从；该；文；档；复；核；。

苹果 iOS 对后台网络扩展进程施加约 50MB 极严苛物理内存硬上限（OOM Kill）。若给小火箭或 Stash 导入动辄上万条全量复杂规则的大订阅文件，极易导致切换应用或锁屏后核心悄悄崩溃断网！日常务必选用精简规则集，且切记不要混用来源不明的共享海外 Apple ID 登录 iCloud。

<details class="j-appendix">
<summary>展开：SFI、sing-box（SFI）（官方专属或内置内核）核心参数与运维备忘示范（已脱敏）</summary>

```text
# iOS 内存防崩溃规范：
# - 避免同时开启过量大型第三方 GeoSite 全量分流表
# - 仅在 App Store 个人自有账号购入正版应用
# - 确认关闭多余冗余重写脚本
```

</details>

### 二、SFI、sing-box（SFI） 专属抽样品牌接入核查对照（完整 34 家请查主兼容矩阵）

以下针对 SFI、sing-box（SFI） 抽样列出包括第一主推光速云在内的 8 家典型在售品牌接入口径。完整 34 家品牌筛选与客户端交叉比对请直接跳转 [全站兼容矩阵总表](/clients/) 或 [交互式兼容查询工具](/tools/)：

| 品牌档案 | 通用订阅兼容态 | 资料记载协议 | 软件与导入方式原文摘录 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) (#1) | 支持通用订阅 | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 |
| [灵猫网络](/brands/civetnet/) (#20) | 偏自研或未明确 | 未单列 | 专属客户端登录，不提供订阅链接 |
| [一翻云](/brands/yifanyun/) (#21) | 偏自研或未明确 | VLESS、Shadowsocks、Hysteria 2 | 具体订阅格式及客户端清单未给出；品牌称不限设备 |
| [SOGO云](/brands/sogoyun/) (#22) | 偏自研或未明确 | VLESS | 自研客户端，资料列四大系统及主流软路由；正文注明不提供订阅 |
| [可信云](/brands/kexinyun/) (#23) | 支持通用订阅 | VLESS | 资料列第三方客户端支持，软件名单与自研情况未给 |
| [闪跃](/brands/flashleap/) (#24) | 偏自研或未明确 | 未单列 | 专属客户端登录，不提供订阅链接 |
| [全球云](/brands/globalcloud/) (#25) | 偏自研或未明确 | Shadowsocks、Trojan | 专属客户端，无订阅链接 |
| [闪电鼠](/brands/shandianshu/) (#26) | 支持通用订阅 | VLESS | 自研客户端与第三方订阅；具体软件未知 |

### 三、SFI、sing-box（SFI） 实操教程延伸与关联排障入口

- 本款软件重点推荐研读的专项步骤方向包括：s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、安、装、前、检、查、；、A、p、p、l、e、官、方、客、户、端、、、配、置、及、分、发、状、态、专、题、；、s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、与、H、i、d、d、i、f、y、区、别、；、s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 在验证官方来源 `https://sing-box.sagernet.org/clients/apple/`（核对日期：2026-12-09）后，可进一步对照 [订阅导入失败 HTTP 状态码排障](/guides/subscription-failures/) 与 [DNS/TUN 模式防断网攻略](/guides/network-and-dns/)，并遵循「不提交含真实 token 链接至未知在线转换站、按需切换直连绕过国内金融办公应用」原则安全使用。

## 常见问题解答

### 找不到旧名称的sing-box应用怎么办？

先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。

### sing-box for iOS官方下载入口在哪里？

本次核对的项目或产品页为 `https://sing-box.sagernet.org/clients/apple/` 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### sing-box for iOS能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
