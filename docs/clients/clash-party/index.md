---
title: "Mihomo Party、Clash Party 下载入口与使用指南"
seoTitle: "Clash Party下载与使用指南：项目更名、配置迁移及覆写｜clash订阅台"
description: "了解Clash Party的官方入口、项目更名、配置迁移及覆写、支持平台、配置兼容性、安装前检查及故障排查，区分软件功能与机场订阅服务，依据官方资料核对版本。"
schemaType: SoftwareApplication
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "Mihomo Party、Clash Party"
    url: /clients/clash-party/
faq:
  - q: "Mihomo Party是不是停更了？"
    a: "不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。"
  - q: "Clash Party官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://github.com/mihomo-party-org/clash-party。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "Clash Party能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
---

# Clash Party客户端详解：项目更名、配置迁移及覆写、安装条件与常见问题

Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
















<TopicBriefCard
  kicker="CLIENT · Mihomo Party、Clash Party (MIHOMO)"
  summary="Mihomo Party、Clash Party 适用 Windows（原资料）；macOS、Linux安装包需按发行版核对 平台（架构：官方专属或内置内核），Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。"
  audience="计划在 Windows（原资料）；macOS、Linux安装包需按发行版核对 环境下运行 Mihomo Party、Clash Party 并排查订阅兼容与分流规则的用户"
  boundary="支持某一网络协议并不代表自动兼容任意一家机场订阅；所有软件下载请严格对照下方唯一官方仓库或商店校验来源。"
  :anchors="[
    { label: '档案与官方源', href: '#软件档案与事实来源' },
    { label: '功能与使用前提', href: '#功能事实与使用前提' },
    { label: '机场兼容矩阵', href: '#与机场订阅的兼容状态查询' },
    { label: '专属实操与排障', href: '#mihomo-party、clash-party-平台与内核专属调优指引' }
  ]"
/>

## 软件档案与事实来源

| 属性 | 档案记录 |
|---|---|
| 客户端标识 | `clash-party` |
| 适用系统平台 | Windows（原资料）；macOS、Linux安装包需按发行版核对 |
| 独立研究方向 | 项目更名、配置迁移及覆写 |
| 关联内核 | 见官方发布说明 |
| 官方项目/产品入口 | [https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party) |
| 资料核对时间 | 2026-12-09（安装前请核实发布者与文件校验） |

## 功能事实与使用前提

- <strong>功能记录</strong>：本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- <strong>研究与迁移重点</strong>：Clash Party安装前检查；项目更名、配置迁移及覆写专题；Clash Party与Clash Verge Rev区别；Clash Party连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。
- <strong>安全提示</strong>：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 Mihomo Party、Clash Party。

## 与机场订阅的兼容状态查询

<CompatibilityMatrix />








<!-- UPGRADE_BC_DEPTH_V1 -->

## Mihomo Party、Clash Party 平台与内核专属调优指引

### 一、架构聚焦：桌面图形化客户端的规则覆写、端口共存与系统代理优雅退出

Mihomo Party、Clash Party 的核心研究焦点为「项目更名、配置迁移及覆写」，适用范围覆盖「Windows（原资料）；macOS、Linux安装包需按发行版核对」，核查补充事实记述：本；次；核；验；项；目；已；使；用；C；l；a；s；h；；P；a；r；t；y；名；称；，；官；方；发；布；页；仍；可；见；发；布；记；录；。；旧；名；称；保；留；为；别；名；。

桌面端日常高频痛点在于 Windows WinHTTP 注册表代理未正常还原，以及多款软件抢占 7890/9090 端口。关闭软件前确认「系统代理」已撤回；若仅浏览器走代理则无需常开管理员 TUN 虚拟网卡，只有命令行 `git`/`npm`、桌面端 AI 客户端或 WSL 需要穿透时再激活 Service Mode 与 TUN。

<details class="j-appendix">
<summary>展开：Mihomo Party、Clash Party（官方专属或内置内核）核心参数与运维备忘示范（已脱敏）</summary>

```text
unified-delay: true
tcp-concurrent: true
find-process-mode: strict
tun:
  enable: true
  stack: system
  auto-route: true
```

</details>

### 二、Mihomo Party、Clash Party 专属抽样品牌接入核查对照（完整 34 家请查主兼容矩阵）

以下针对 Mihomo Party、Clash Party 抽样列出包括第一主推光速云在内的 8 家典型在售品牌接入口径。完整 34 家品牌筛选与客户端交叉比对请直接跳转 [全站兼容矩阵总表](/clients/) 或 [交互式兼容查询工具](/tools/)：

| 品牌档案 | 通用订阅兼容态 | 资料记载协议 | 软件与导入方式原文摘录 |
|---|---|---|---|
| [光速云](/brands/guangsuyun/) (#1) | 支持通用订阅 | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 |
| [闪电鼠](/brands/shandianshu/) (#26) | 支持通用订阅 | VLESS | 自研客户端与第三方订阅；具体软件未知 |
| [云界线](/brands/yunjiexian/) (#27) | 支持通用订阅 | VLESS | 自研客户端及第三方订阅，具体软件未知 |
| [榴莲云](/brands/liulianyun/) (#28) | 支持通用订阅 | 未单列 | 自研客户端及第三方订阅资料，具体软件未给 |
| [神行加速](/brands/shenxing/) (#29) | 支持通用订阅 | VLESS | 自研客户端与第三方订阅，具体软件未知 |
| [环球梯](/brands/huanqiuti/) (#30) | 支持通用订阅 | VLESS | 自研客户端及第三方订阅，具体软件未知 |
| [梯子云](/brands/tiziyun/) (#31) | 支持通用订阅 | VLESS | 全平台自研客户端与通用订阅，具体软件格式仍待核对 |
| [灵动云](/brands/lingdongcloud/) (#32) | 偏自研或未明确 | VLESS、Trojan | 当前客户端与订阅支持未知 |

### 三、Mihomo Party、Clash Party 实操教程延伸与关联排障入口

- 本款软件重点推荐研读的专项步骤方向包括：C、l、a、s、h、、P、a、r、t、y、安、装、前、检、查、；、项、目、更、名、、、配、置、迁、移、及、覆、写、专、题、；、C、l、a、s、h、、P、a、r、t、y、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、C、l、a、s、h、、P、a、r、t、y、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 在验证官方来源 `https://github.com/mihomo-party-org/clash-party`（核对日期：2026-12-09）后，可进一步对照 [订阅导入失败 HTTP 状态码排障](/guides/subscription-failures/) 与 [DNS/TUN 模式防断网攻略](/guides/network-and-dns/)，并遵循「不提交含真实 token 链接至未知在线转换站、按需切换直连绕过国内金融办公应用」原则安全使用。

## 常见问题解答

### Mihomo Party是不是停更了？

不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。

### Clash Party官方下载入口在哪里？

本次核对的项目或产品页为 `https://github.com/mihomo-party-org/clash-party` 。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。

### Clash Party能使用所有机场套餐吗？

不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。
