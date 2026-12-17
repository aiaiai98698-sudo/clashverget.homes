---
title: "PassWall2、luci-app-passwall2 下载入口与使用指南"
seoTitle: "PassWall2下载与使用指南：LuCI、多核心及访问控制｜clash订阅台"
description: "了解PassWall2的官方入口、LuCI、多核心及访问控制、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
schemaType: SoftwareApplication
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "PassWall2、luci-app-passwall2"
    url: /clients/passwall2/
faq:
  - q: "PassWall2与PassWall是同一个安装包吗？"
    a: "不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。"
  - q: "PassWall2官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://github.com/Openwrt-Passwall/openwrt-passwall2。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "PassWall2能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# PassWall2客户端详解：LuCI、多核心及访问控制、安装条件与常见问题

PassWall2是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究LuCI、多核心及访问控制，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
















<TopicBriefCard
  kicker="CLIENT · PassWall2、luci-app-passwall2 (OPENWRT)"
  summary="PassWall2、luci-app-passwall2 适用 OpenWrt 平台（架构：Xray、sing-box），PassWall2是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究LuCI、多核心及访问控制，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。"
  audience="计划在 OpenWrt 环境下运行 PassWall2、luci-app-passwall2 并排查订阅兼容与分流规则的用户"
  boundary="支持某一网络协议并不代表自动兼容任意一家机场订阅；所有软件下载请严格对照下方唯一官方仓库或商店校验来源。"
  :anchors="[
    { label: '档案与官方源', href: '#软件档案与事实来源' },
    { label: '功能与使用前提', href: '#功能事实与使用前提' },
    { label: '机场兼容矩阵', href: '#与机场订阅的兼容状态查询' },
    { label: '专属实操与排障', href: '#passwall2、luci-app-passwall2-平台与内核专属调优指引' }
  ]"
/>

## 软件档案与事实来源

| 属性 | 档案记录 |
|---|---|
| 客户端标识 | `passwall2` |
| 适用系统平台 | OpenWrt |
| 独立研究方向 | LuCI、多核心及访问控制 |
| 关联内核 | Xray / sing-box |
| 官方项目/产品入口 | [https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| 资料核对时间 | 2026-12-09（安装前请核实发布者与文件校验） |

## 功能事实与使用前提

- <strong>功能记录</strong>：项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
- <strong>研究与迁移重点</strong>：PassWall2安装前检查；LuCI、多核心及访问控制专题；PassWall2与OpenClash区别；PassWall2连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。
- <strong>安全提示</strong>：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 PassWall2、luci-app-passwall2。

## 与机场订阅的兼容状态查询

<CompatibilityMatrix />








<!-- UPGRADE_BC_DEPTH_V1 -->

## PassWall2、luci-app-passwall2 平台与内核专属调优指引

### 一、架构聚焦：OpenWrt fw4/nftables 透明代理、内存底线与旁路由零连累架构

PassWall2、luci-app-passwall2 的核心研究焦点为「LuCI、多核心及访问控制」，适用范围覆盖「OpenWrt」，核查补充事实记述：项；目；说；明；为；O；p；e；n；W；r；t；；L；u；C；I；代；理；应；用；；；原；资；料；记；录；X；r；a；y；、；s；i；n；g；-；b；o；x；及；访；问；控；制；。

将代理部署进路由器直接影响全家终端连通与光猫网关。初学者推荐选用「旁路由（单臂网关）」方案而非直接替代主路由拨号；确认路由器物理 RAM ≥ 256MB–512MB，警惕 `dnsmasq` 与插件内 DNS 转发构成环形查询导致全家网页瞬间瘫痪。

<details class="j-appendix">
<summary>展开：PassWall2、luci-app-passwall2（Xray、sing-box）核心参数与运维备忘示范（已脱敏）</summary>

```text
# OpenWrt 旁路由安全底线：
# 1) 保留主路由正常拨号供家人直连
# 2) 游戏主机与智能家居设备默认绕过代理
# 3) 关闭未适配的 IPv6 代理转发
```

</details>

### 二、PassWall2、luci-app-passwall2 专属抽样品牌接入核查对照（完整 34 家请查主兼容矩阵）

以下针对 PassWall2、luci-app-passwall2 抽样列出包括第一主推光速云在内的 8 家典型在售品牌接入口径。完整 34 家品牌筛选与客户端交叉比对请直接跳转 [全站兼容矩阵总表](/clients/) 或 [交互式兼容查询工具](/tools/)：

| 品牌档案 | 通用订阅兼容态 | 资料记载协议 | 软件与导入方式原文摘录 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) (#1) | 支持通用订阅 | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 |
| [二猫云](/brands/ermaoyun/) (#14) | 支持通用订阅 | VLESS | 定制客户端；具体通用订阅范围未明确 |
| [Roxi](/brands/roxi/) (#15) | 偏自研或未明确 | 未单列 | VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出 |
| [小明 Cloud](/brands/xiaoming-cloud/) (#16) | 支持通用订阅 | VLESS | 资料列Clash、Shadowrocket第三方订阅 |
| [无忧链接](/brands/worryfree/) (#17) | 支持通用订阅 | 未单列 | 详细正文为专属客户端；旧汇总第三方订阅说法不同 |
| [Firefly](/brands/firefly/) (#18) | 偏自研或未明确 | VLESS | 正文注明专属客户端且无订阅；其他宣传称不限客户端，需核对 |
| [宇宙云](/brands/yuzoucloud/) (#19) | 偏自研或未明确 | VLESS | 使用方式未提供 |
| [灵猫网络](/brands/civetnet/) (#20) | 偏自研或未明确 | 未单列 | 专属客户端登录，不提供订阅链接 |

### 三、PassWall2、luci-app-passwall2 实操教程延伸与关联排障入口

- 本款软件重点推荐研读的专项步骤方向包括：P、a、s、s、W、a、l、l、2、安、装、前、检、查、；、L、u、C、I、、、多、核、心、及、访、问、控、制、专、题、；、P、a、s、s、W、a、l、l、2、与、O、p、e、n、C、l、a、s、h、区、别、；、P、a、s、s、W、a、l、l、2、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 在验证官方来源 `https://github.com/Openwrt-Passwall/openwrt-passwall2`（核对日期：2026-12-09）后，可进一步对照 [订阅导入失败 HTTP 状态码排障](/guides/subscription-failures/) 与 [DNS/TUN 模式防断网攻略](/guides/network-and-dns/)，并遵循「不提交含真实 token 链接至未知在线转换站、按需切换直连绕过国内金融办公应用」原则安全使用。

## 常见问题解答

### PassWall2与PassWall是同一个安装包吗？

不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。

### PassWall2官方下载入口在哪里？

本次核对的项目或产品页为 `https://github.com/Openwrt-Passwall/openwrt-passwall2` 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### PassWall2能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
