---
title: "Hiddify、Hiddify App 下载入口与使用指南"
seoTitle: "Hiddify下载与使用指南：跨平台多协议及配置导入｜clash订阅台"
description: "了解Hiddify的官方入口、跨平台多协议及配置导入、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
schemaType: SoftwareApplication
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "Hiddify、Hiddify App"
    url: /clients/hiddify/
faq:
  - q: "自动选择节点是否保证最快？"
    a: "不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。"
  - q: "Hiddify官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "Hiddify能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# Hiddify客户端详解：跨平台多协议及配置导入、安装条件与常见问题

Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
















<TopicBriefCard
  kicker="CLIENT · Hiddify、Hiddify App (SINGBOX)"
  summary="Hiddify、Hiddify App 适用 Windows、Android、iOS/iPadOS、macOS、Linux 平台（架构：Xray、sing-box），Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。"
  audience="计划在 Windows、Android、iOS/iPadOS、macOS、Linux 环境下运行 Hiddify、Hiddify App 并排查订阅兼容与分流规则的用户"
  boundary="支持某一网络协议并不代表自动兼容任意一家机场订阅；所有软件下载请严格对照下方唯一官方仓库或商店校验来源。"
  :anchors="[
    { label: '档案与官方源', href: '#软件档案与事实来源' },
    { label: '功能与使用前提', href: '#功能事实与使用前提' },
    { label: '机场兼容矩阵', href: '#与机场订阅的兼容状态查询' },
    { label: '专属实操与排障', href: '#hiddify、hiddify-app-平台与内核专属调优指引' }
  ]"
/>

## 软件档案与事实来源

| 属性 | 档案记录 |
|---|---|
| 客户端标识 | `hiddify` |
| 适用系统平台 | Windows、Android、iOS/iPadOS、macOS、Linux |
| 独立研究方向 | 跨平台多协议及配置导入 |
| 关联内核 | Xray / sing-box |
| 官方项目/产品入口 | [https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app) |
| 资料核对时间 | 2026-12-09（安装前请核实发布者与文件校验） |

## 功能事实与使用前提

- <strong>功能记录</strong>：项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- <strong>研究与迁移重点</strong>：Hiddify安装前检查；跨平台多协议及配置导入专题；Hiddify与Karing区别；Hiddify连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。
- <strong>安全提示</strong>：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 Hiddify、Hiddify App。

## 与机场订阅的兼容状态查询

<CompatibilityMatrix />








<!-- UPGRADE_BC_DEPTH_V1 -->

## Hiddify、Hiddify App 平台与内核专属调优指引

### 一、架构聚焦：sing-box 多核 JSON Rule-Set 架构与跨协议统一入站排障

Hiddify、Hiddify App 的核心研究焦点为「跨平台多协议及配置导入」，适用范围覆盖「Windows、Android、iOS/iPadOS、macOS、Linux」，核查补充事实记述：项；目；资；料；列；出；s；i；n；g；-；b；o；x；、；X；r；a；y；及；多；种；协；议；支；持；；；具；体；功；能；以；平；台；发；行；版；为；准；。

基于 sing-box 架构的客户端已逐步弃用早期大体积 GeoIP.dat/GeoSite.dat 静态二进制数据库，改由按需拉取远程 `.srs` 二进制规则集（Rule-Set）。更新机场订阅后若发现日志提示 rule-set 下载超时，需检查内置 Bootstrap DNS 连通性，并确认软件本体版本不低于 1.9/1.10 以解析最新协议参数。

<details class="j-appendix">
<summary>展开：Hiddify、Hiddify App（Xray、sing-box）核心参数与运维备忘示范（已脱敏）</summary>

```text
{
  "route": { "auto_detect_interface": true, "final": "PROXY" },
  "dns": { "independent_cache": true }
}
```

</details>

### 二、Hiddify、Hiddify App 专属抽样品牌接入核查对照（完整 34 家请查主兼容矩阵）

以下针对 Hiddify、Hiddify App 抽样列出包括第一主推光速云在内的 8 家典型在售品牌接入口径。完整 34 家品牌筛选与客户端交叉比对请直接跳转 [全站兼容矩阵总表](/clients/) 或 [交互式兼容查询工具](/tools/)：

| 品牌档案 | 通用订阅兼容态 | 资料记载协议 | 软件与导入方式原文摘录 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) (#1) | 支持通用订阅 | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 |
| [无忧链接](/brands/worryfree/) (#17) | 支持通用订阅 | 未单列 | 详细正文为专属客户端；旧汇总第三方订阅说法不同 |
| [Firefly](/brands/firefly/) (#18) | 偏自研或未明确 | VLESS | 正文注明专属客户端且无订阅；其他宣传称不限客户端，需核对 |
| [宇宙云](/brands/yuzoucloud/) (#19) | 偏自研或未明确 | VLESS | 使用方式未提供 |
| [灵猫网络](/brands/civetnet/) (#20) | 偏自研或未明确 | 未单列 | 专属客户端登录，不提供订阅链接 |
| [一翻云](/brands/yifanyun/) (#21) | 偏自研或未明确 | VLESS、Shadowsocks、Hysteria 2 | 具体订阅格式及客户端清单未给出；品牌称不限设备 |
| [SOGO云](/brands/sogoyun/) (#22) | 偏自研或未明确 | VLESS | 自研客户端，资料列四大系统及主流软路由；正文注明不提供订阅 |
| [可信云](/brands/kexinyun/) (#23) | 支持通用订阅 | VLESS | 资料列第三方客户端支持，软件名单与自研情况未给 |

### 三、Hiddify、Hiddify App 实操教程延伸与关联排障入口

- 本款软件重点推荐研读的专项步骤方向包括：H、i、d、d、i、f、y、安、装、前、检、查、；、跨、平、台、多、协、议、及、配、置、导、入、专、题、；、H、i、d、d、i、f、y、与、K、a、r、i、n、g、区、别、；、H、i、d、d、i、f、y、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 在验证官方来源 `https://github.com/hiddify/hiddify-app`（核对日期：2026-12-09）后，可进一步对照 [订阅导入失败 HTTP 状态码排障](/guides/subscription-failures/) 与 [DNS/TUN 模式防断网攻略](/guides/network-and-dns/)，并遵循「不提交含真实 token 链接至未知在线转换站、按需切换直连绕过国内金融办公应用」原则安全使用。

## 常见问题解答

### 自动选择节点是否保证最快？

不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。

### Hiddify官方下载入口在哪里？

本次核对的项目或产品页为 `https://github.com/hiddify/hiddify-app` 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### Hiddify能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
