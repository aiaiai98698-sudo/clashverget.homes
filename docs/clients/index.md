---
title: 代理客户端知识库与六大平台兼容矩阵（28款软件）
seoTitle: 代理客户端知识库与六大平台兼容矩阵（28款官方入口）｜clash订阅台
description: 万字级全平台代理客户端知识库：完整收录Windows、macOS、Android、iOS/iPadOS、Linux及OpenWrt六大平台28款开源与商业客户端官方入口、内核属性、订阅格式适配与84条AEO实操问答。
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
faq:
  - q: 安装了 Clash Verge Rev、v2rayNG 或 Shadowrocket 后，为什么还是连不上任何海外网站？
    a: 通用代理客户端软件本身不包含任何服务器节点或网络流量。它们只是本地规则调度与加密连接工具，必须配合从机场服务商购买的合法订阅配置文件或节点参数导入后才能建立访问连接。
  - q: 为什么有些跨平台客户端（如 Clash Verge Rev、FlClash）只算作 1 份档案，而 Surge 和 sing-box 却按平台分开建档？
    a: 根据客户端知识库 V2.0 数据治理规则，如果不同系统使用的是同一套高度一致的开源界面与发布入口（如 Clash Verge Rev 同时覆盖桌面三端），仅作一份档案统计；而 Surge iOS 与 Surge Mac、sing-box 各平台独立客户端在收费授权、系统权限与商店入口上相互独立，因此分别建档以便精准核查。
  - q: 苹果 iOS 上的 Shadowrocket、Stash 和 Quantumult X 为什么都需要付费，买机场时包含吗？
    a: 不包含。这些属于独立第三方开发者上架在海外区 App Store 的商业应用软件，一次性买断或订阅授权费直接支付给苹果应用商店与开发者，与您向机场购买流量套餐完全是两笔相互独立的消费。
  - q: 老版 Clash for Windows 早就停更了，现在桌面端应该用哪几款替代？
    a: 目前在 Windows、macOS 与 Linux 上最推荐选用基于现代 Mihomo（原 Clash.Meta）或 sing-box 内核的活跃开源项目，例如 Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、Hiddify 与 Karing。务必从官方 GitHub Release 获取安装包。
  - q: 客户端支持 VLESS 或 Trojan 协议，是不是就代表一定兼容所有标注支持该协议的机场？
    a: 不必然。协议能力只是底层前提，实际能否导入成功还要看机场是否对外开放第三方通用订阅输出格式（如 Clash YAML 或 sing-box JSON），以及软件和服务端支持的传输层版本（如 Reality、AnyTLS 等）是否对齐。
  - q: 为什么在 Windows 上开启“系统代理”后，浏览器能上网但命令行 Git 和 Docker 依然超时？
    a: 因为绝大多数命令行工具与开发守护进程不读取操作系统的图形界面 HTTP 系统代理配置。您可以安装客户端的“服务模式（Service Mode）”并开启 TUN 虚拟网卡全局接管，或者在命令行会话按需导出 `http_proxy` 与 `https_proxy` 环境变量。
  - q: 安卓手机使用 FlClash 或 v2rayNG 时，如何彻底避免国内软件抢网和流量偷跑？
    a: 利用客户端内置的“分应用代理（Access Control）”白名单模式，仅勾选必须走代理的浏览器、AI 客户端与海外通讯应用，把国内视频、网盘与系统更新全部留在白名单之外，既省电又保证国内连接零延迟。
  - q: OpenWrt 软路由选 OpenClash、Nikki、PassWall2 还是 HomeProxy？
    a: 如果习惯完整 Clash YAML 分流生态且路由内存充足（≥512MB），可选 OpenClash；如果路由器升级到了 OpenWrt 23.05+/24.10 新防火墙体系且追求轻量化，原生适配 firewall4 的 Nikki（Mihomo 核心）或 HomeProxy（sing-box 核心）更干净；习惯 Xray 节点列表的则可选 PassWall2。
  - q: 为什么本站不直接打包提供客户端网盘下载链接？
    a: 网盘二次打包极易造成版本过期或被第三方恶意篡改植入木马。本站坚持只链接到开发者公开的官方 GitHub Release 页面或官方应用商店，方便用户在安装前自行核验发布者身份与文件校验和（SHA-256）。
  - q: 如何在购买机场前快速确认我想用的客户端与目标机场是否匹配？
    a: 直接使用本页嵌入的“平台 × 客户端 × 品牌兼容查询矩阵”，依次选择您的操作系统、目标客户端和候选机场品牌，系统将依据统一档案数据实时反馈“资料记载支持”“仅限特定套餐”“仅自研”或“待核验”状态。
---

# 代理客户端知识库与六大平台兼容矩阵（28 款软件）

<TopicBriefCard
  kicker="客户端知识枢纽｜万字级跨平台索引"
  summary="通用代理客户端是本地流量调度与规则分流软件，与机场节点订阅、底层代理内核（Mihomo / Xray / sing-box）属于不同实体。本库汇集六大操作系统平台共 28 款主流客户端的官方可信入口、内核能力、常见冲突及完整 84 条实操问答。"
  audience="正在为 Windows、macOS、Android、iOS、Linux 或 OpenWrt 寻找官方干净客户端下载源，或想迁移告别老旧停更 Clash 软件的用户。"
  boundary="客户端软件本身不含任何网络流量与节点；购买机场订阅不自动包含第三方付费 App（如 Shadowrocket/Surge）的商店授权。"
  :anchors="[
    { label: '六大平台枢纽入口', href: '#一、answer-first-六大操作系统平台档案与入口汇总' },
    { label: '实时兼容查询与交互检索', href: '#二、实时兼容矩阵与-28-款客户端交互检索' },
    { label: '三大底层内核能力边界', href: '#三、mihomo、xray-与-sing-box-三大内核选型逻辑' },
    { label: '28款客户端逐一详览档案', href: '#四、28-款代理客户端逐一完整档案与问答汇总' },
    { label: '10组客户端常见深答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：六大操作系统平台档案与入口汇总

| 操作系统平台 | 收录软件数 | 代表客户端项目 | 平台部署核心注意事项 |
|---|---:|---|---|
| [Windows](/clients/windows/) | 10 款 | Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu 等 | 桌面端主流平台，常见 Mihomo 与 Xray/sing-box 图形客户端集中于此。 |
| [macOS](/clients/macos/) | 11 款 | Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu 等 | 需区分 Apple Silicon (arm64)、Intel (x86_64) 与 Universal 构建及系统代理权限。 |
| [Android](/clients/android/) | 8 款 | FlClash、Hiddify、Hiddify App、Karing、Clash Mi 等 | 需关注 APK 架构（arm64-v8a/armeabi-v7a）、VpnService 权限与后台保活。 |
| [iOS / iPadOS](/clients/ios/) | 11 款 | Hiddify、Hiddify App、Karing、Clash Mi、Shadowrocket、小火箭 等 | 受 App Store 地区上架与付费授权规则约束，部分应用为一次性买断或内购。 |
| [Linux](/clients/linux/) | 10 款 | Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu 等 | 需区分桌面发行版（DEB/RPM/AppImage）与网关服务（v2rayA / sing-box）运行权限。 |
| [OpenWrt](/clients/openwrt/) | 4 款 | OpenClash、PassWall2、luci-app-passwall2、Nikki、luci-app-nikki、HomeProxy 等 | 软路由与网关环境，需核对固件版本、包管理器、CPU架构、firewall4 与内核依赖。 |

---

## 二、实时兼容矩阵与 28 款客户端交互检索

<CompatibilityMatrix />

<ClientCatalogView />

---

## 三、Mihomo、Xray 与 sing-box 三大内核选型逻辑

很多新手在挑选软件时会被琳琅满目的名字搞晕。实际上，判断一款现代客户端未来三年是否耐用，只要看清它底层驱动的是哪一颗代理内核即可：

1. <strong>Mihomo（原 Clash.Meta）生态</strong>：包括 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[Clash Meta for Android](/clients/clash-meta-for-android/)、[OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/)。最大优势是继承了 Clash 强大的规则分流 YAML 语法，国内绝大多数支持第三方导入的机场都优先输出 Clash/Mihomo 订阅格式，生态最成熟。
2. <strong>Xray-core 生态</strong>：代表是 [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/) 与 [PassWall2](/clients/passwall2/)。特点是核心轻巧、对 VLESS / XTLS-Reality 等新协议第一手支持速度极快，习惯单节点手工微调参数的用户与安卓老用户极其青睐。
3. <strong>sing-box 生态</strong>：代表是各平台官方 [sing-box](/clients/sing-box-desktop/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[NekoBox](/clients/nekobox-android/) 与 [HomeProxy](/clients/homeproxy/)。采用统一 JSON 规范，跨平台规则引擎性能强劲、内存控制极好，支持同时兼容多种订阅转换导入。

---

## 四、28 款代理客户端逐一完整档案与问答汇总

下述完整静态档案直接抽取自 `data/clients.json`，确保全部 28 款软件的官方仓库入口、支持平台、功能事实与核心答疑在静态网页中 100% 可查可检索：

### 01. [Clash Verge Rev](/clients/clash-verge-rev/)（`clash-verge-rev`）

- <strong>适用平台与内核</strong>：Windows、macOS、Linux ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：Mihomo、Clash YAML、系统代理与TUN。桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。
- <strong>官方入口核对</strong>：[https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>开启系统代理是否就等于开启TUN？</strong> 不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。；<strong>Clash Verge Rev官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/clash-verge-rev/clash-verge-rev。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Clash Verge Rev能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 02. [v2rayN](/clients/v2rayn/)（`v2rayn`）

- <strong>适用平台与内核</strong>：Windows、macOS、Linux ｜ 关联核心：Xray / sing-box
- <strong>研究重点与功能事实</strong>：多核心、节点管理与配置格式。项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。
- <strong>官方入口核对</strong>：[https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>为什么同一节点换核心后可能无法连接？</strong> 核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。；<strong>v2rayN官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/2dust/v2rayN。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>v2rayN能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 03. [FlClash](/clients/flclash/)（`flclash`）

- <strong>适用平台与内核</strong>：Windows、Android、macOS、Linux ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：跨平台规则管理与Clash配置。原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。
- <strong>官方入口核对</strong>：[https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>旧版下载链接是否需要更新？</strong> 需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。；<strong>FlClash官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/concord-net/FlClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>FlClash能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 04. [Clash Nyanpasu](/clients/clash-nyanpasu/)（`clash-nyanpasu`）

- <strong>适用平台与内核</strong>：Windows、macOS、Linux ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：桌面配置增强、内核与迁移。原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。
- <strong>官方入口核对</strong>：[https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>能直接复用其他Clash客户端的全部设置吗？</strong> 不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。；<strong>Clash Nyanpasu官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/LibNyanpasu/clash-nyanpasu。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Clash Nyanpasu能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 05. [Hiddify、Hiddify App](/clients/hiddify/)（`hiddify`）

- <strong>适用平台与内核</strong>：Windows、Android、iOS/iPadOS、macOS、Linux ｜ 关联核心：Xray / sing-box
- <strong>研究重点与功能事实</strong>：跨平台多协议及配置导入。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- <strong>官方入口核对</strong>：[https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>自动选择节点是否保证最快？</strong> 不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。；<strong>Hiddify官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Hiddify能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 06. [Karing](/clients/karing/)（`karing`）

- <strong>适用平台与内核</strong>：Windows、Android、iOS/iPadOS、macOS、Linux ｜ 关联核心：sing-box
- <strong>研究重点与功能事实</strong>：多订阅、路由规则与sing-box生态。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- <strong>官方入口核对</strong>：[https://github.com/KaringX/karing](https://github.com/KaringX/karing)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>支持Clash规则是否意味着所有Clash YAML都能直接使用？</strong> 不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。；<strong>Karing官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/KaringX/karing。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Karing能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 07. [Clash Mi](/clients/clash-mi/)（`clash-mi`）

- <strong>适用平台与内核</strong>：Windows、Android、iOS/iPadOS、macOS、Linux ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：跨平台Mihomo与YAML配置。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- <strong>官方入口核对</strong>：[https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Clash Mi和Karing是同一个软件吗？</strong> 不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。；<strong>Clash Mi官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/KaringX/clashmi。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Clash Mi能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 08. [Mihomo Party、Clash Party](/clients/clash-party/)（`clash-party`）

- <strong>适用平台与内核</strong>：Windows（原资料）；macOS、Linux安装包需按发行版核对 ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：项目更名、配置迁移及覆写。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- <strong>官方入口核对</strong>：[https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Mihomo Party是不是停更了？</strong> 不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。；<strong>Clash Party官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/mihomo-party-org/clash-party。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Clash Party能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 09. [v2rayNG](/clients/v2rayng/)（`v2rayng`）

- <strong>适用平台与内核</strong>：Android ｜ 关联核心：Xray / v2ray
- <strong>研究重点与功能事实</strong>：Android节点管理、Xray与v2fly。项目说明为Android客户端，支持Xray及v2fly核心；不要与桌面v2rayN混同。
- <strong>官方入口核对</strong>：[https://github.com/2dust/v2rayNG](https://github.com/2dust/v2rayNG)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>v2rayNG和v2rayN有什么区别？</strong> 前者面向Android，后者是桌面客户端，核心、界面及配置导入能力须按各自版本判断。；<strong>v2rayNG官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/2dust/v2rayNG。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>v2rayNG能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayNG当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 10. [Clash Meta for Android、CMFA](/clients/clash-meta-for-android/)（`clash-meta-for-android`）

- <strong>适用平台与内核</strong>：Android ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：Android规则配置、VPN权限及订阅。官方仓库说明为Android规则隧道应用；包名com.github.metacubex.clash.meta。
- <strong>官方入口核对</strong>：[https://github.com/MetaCubeX/ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>与旧Clash for Android是什么关系？</strong> 两者不能仅凭名称视为相同发行包。应核实项目仓库、包名、维护状态与配置能力，旧教程单独标注。；<strong>Clash Meta for Android官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/MetaCubeX/ClashMetaForAndroid。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Clash Meta for Android能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Meta for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 11. [NekoBox for Android、NekoBox](/clients/nekobox-android/)（`nekobox-android`）

- <strong>适用平台与内核</strong>：Android ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：历史客户端、维护归档及迁移。原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。
- <strong>官方入口核对</strong>：[https://github.com/MatsuriDayo/NekoBoxForAndroid](https://github.com/MatsuriDayo/NekoBoxForAndroid)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>现在还适合把NekoBox列为首选吗？</strong> 不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。；<strong>NekoBox for Android官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/MatsuriDayo/NekoBoxForAndroid。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>NekoBox for Android能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及NekoBox for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 12. [SFA、sing-box for Android](/clients/sing-box-android/)（`sing-box-android`）

- <strong>适用平台与内核</strong>：Android ｜ 关联核心：sing-box
- <strong>研究重点与功能事实</strong>：官方图形客户端与原生配置。官方客户端目录确认Android入口；配置与协议应按sing-box文档及实际版本核对。
- <strong>官方入口核对</strong>：[https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>SFA能否导入任意机场订阅？</strong> 不能保证。原生配置、节点URI及其他客户端订阅格式不是同一概念，应核实当前客户端实际解析能力。；<strong>sing-box for Android官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://sing-box.sagernet.org/clients/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>sing-box for Android能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 13. [Shadowrocket、小火箭](/clients/shadowrocket/)（`shadowrocket`）

- <strong>适用平台与内核</strong>：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：Apple设备规则代理、订阅及购买条件。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>购买小火箭后还需要购买机场吗？</strong> 如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。；<strong>Shadowrocket官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/shadowrocket/id932747118。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Shadowrocket能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 14. [Stash](/clients/stash/)（`stash`）

- <strong>适用平台与内核</strong>：iOS/iPadOS（原资料）；Apple TV等以商店为准 ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：Clash风格规则、策略组与覆写。App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Stash支持Clash配置是否代表完全兼容Mihomo？</strong> 不能如此推断。配置字段、策略组、覆写和协议实现存在版本差异，须核对文档与实际配置。；<strong>Stash官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Stash能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Stash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 15. [Quantumult X、圈X、圈 X](/clients/quantumult-x/)（`quantumult-x`）

- <strong>适用平台与内核</strong>：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：规则、请求重写、脚本与DNS。App Store产品页已核对；原资料记录高级规则、重写、脚本功能。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/quantumult-x/id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Quantumult X能直接使用所有Clash订阅吗？</strong> 不保证。应区分专用配置格式、节点订阅及规则资源，第三方脚本或证书须审慎审核。；<strong>Quantumult X官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/quantumult-x/id1443988620。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Quantumult X能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Quantumult X当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 16. [Surge 5、Surge iOS](/clients/surge-ios/)（`surge-ios`）

- <strong>适用平台与内核</strong>：iOS/iPadOS ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：移动端网络诊断、规则与授权。App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/surge-5/id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>购买iOS版本是否自动获得Mac授权？</strong> 不能假定。不同平台及授权类型可能具有不同购买条件，以官方授权说明为准。；<strong>Surge 5官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/surge-5/id1442620678。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Surge 5能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge 5当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 17. [SFI、sing-box（SFI）](/clients/sing-box-ios/)（`sing-box-ios`）

- <strong>适用平台与内核</strong>：iOS/iPadOS ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：Apple官方客户端、配置及分发状态。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- <strong>官方入口核对</strong>：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>找不到旧名称的sing-box应用怎么办？</strong> 先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。；<strong>sing-box for iOS官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>sing-box for iOS能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 18. [Streisand](/clients/streisand/)（`streisand`）

- <strong>适用平台与内核</strong>：iOS/iPadOS ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：多协议节点及Apple端版本条件。App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/streisand/id6450534064](https://apps.apple.com/us/app/streisand/id6450534064)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>是否支持所有Hysteria版本？</strong> 不能只凭协议家族名称确认。Hysteria与Hysteria 2以及传输参数应按当前版本逐项核对。；<strong>Streisand官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/streisand/id6450534064。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Streisand能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Streisand当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 19. [Potatso](/clients/potatso/)（`potatso`）

- <strong>适用平台与内核</strong>：iOS/iPadOS（原资料） ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：协议兼容、产品变化及软件付费。本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/potatso/id1239860606](https://apps.apple.com/us/app/potatso/id1239860606)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Potatso还是只支持旧版Shadowsocks吗？</strong> 不是可靠的当前概括。当前商店说明已涉及Mihomo兼容，具体协议与收费规则应按版本及地区重新核对。；<strong>Potatso官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/potatso/id1239860606。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Potatso能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Potatso当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 20. [OneClick](/clients/oneclick/)（`oneclick`）

- <strong>适用平台与内核</strong>：iOS/iPadOS（原资料）；其他Apple设备以商店为准 ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：轻量客户端与软件身份辨别。商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。
- <strong>官方入口核对</strong>：[https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>OneClick是否代表所有同名应用都兼容？</strong> 不是。必须根据App Store产品ID及开发者身份确定软件，不能按同名搜索结果随意下载安装。；<strong>OneClick官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>OneClick能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OneClick当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 21. [Surge Mac](/clients/surge-mac/)（`surge-mac`）

- <strong>适用平台与内核</strong>：macOS ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：桌面网络调试、授权及版本迁移。官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。
- <strong>官方入口核对</strong>：[https://nssurge.com/support/mac/release-notes/](https://nssurge.com/support/mac/release-notes/)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>Surge Mac应该去哪里下载？</strong> 从开发者官网的发布与下载入口核对适用版本；不要把iOS应用商店版本与Mac独立安装程序混为一谈。；<strong>Surge Mac官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://nssurge.com/support/mac/release-notes/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Surge Mac能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge Mac当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 22. [SFM、sing-box for macOS](/clients/sing-box-macos/)（`sing-box-macos`）

- <strong>适用平台与内核</strong>：macOS ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：Apple原生配置与独立安装包。官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。
- <strong>官方入口核对</strong>：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>SFM与sing-box命令行内核相同吗？</strong> 不是同一交付形态。图形客户端提供平台管理功能，命令行核心侧重配置执行；版本及安装包须分别核对。；<strong>sing-box for macOS官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>sing-box for macOS能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for macOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 23. [v2rayA](/clients/v2raya/)（`v2raya`）

- <strong>适用平台与内核</strong>：Linux、部分路由与网关（原资料）；项目亦列Windows、macOS ｜ 关联核心：Xray
- <strong>研究重点与功能事实</strong>：Web管理、Linux主机及透明代理。项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。
- <strong>官方入口核对</strong>：[https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>没有桌面环境的Linux设备能使用v2rayA吗？</strong> 原资料将其列为适合无传统桌面的场景。需核对服务运行环境、权限、管理界面访问范围与网络配置。；<strong>v2rayA官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/v2rayA/v2rayA。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>v2rayA能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayA当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 24. [sing-box for Desktop、SFW、SFL（名称按发行版核实）](/clients/sing-box-desktop/)（`sing-box-desktop`）

- <strong>适用平台与内核</strong>：Linux（原资料）；官方目录另列Windows ｜ 关联核心：见官方发布说明
- <strong>研究重点与功能事实</strong>：官方桌面客户端与核心程序区分。本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。
- <strong>官方入口核对</strong>：[https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>sing-box Desktop和命令行版本需要分别写教程吗？</strong> 可以合并在一个软件实体下分章节，明确图形版及核心程序的安装、配置方式差异，不应混用安装命令。；<strong>sing-box for Desktop官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://sing-box.sagernet.org/clients/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>sing-box for Desktop能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Desktop当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 25. [OpenClash](/clients/openclash/)（`openclash`）

- <strong>适用平台与内核</strong>：OpenWrt ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：路由器规则代理与依赖核查。项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。
- <strong>官方入口核对</strong>：[https://github.com/vernesong/OpenClash](https://github.com/vernesong/OpenClash)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>为什么路由器能安装插件却可能无法正常联网？</strong> 插件、核心、CPU架构、固件、防火墙和DNS配置分别影响运行；应依据日志定位，不宜盲目替换网络规则。；<strong>OpenClash官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/vernesong/OpenClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>OpenClash能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OpenClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 26. [PassWall2、luci-app-passwall2](/clients/passwall2/)（`passwall2`）

- <strong>适用平台与内核</strong>：OpenWrt ｜ 关联核心：Xray / sing-box
- <strong>研究重点与功能事实</strong>：LuCI、多核心及访问控制。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
- <strong>官方入口核对</strong>：[https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>PassWall2与PassWall是同一个安装包吗？</strong> 不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。；<strong>PassWall2官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/Openwrt-Passwall/openwrt-passwall2。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>PassWall2能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 27. [Nikki、luci-app-nikki](/clients/nikki/)（`nikki`）

- <strong>适用平台与内核</strong>：OpenWrt ｜ 关联核心：Mihomo (Clash.Meta)
- <strong>研究重点与功能事实</strong>：Mihomo透明代理与固件前置条件。本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。
- <strong>官方入口核对</strong>：[https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>OpenWrt 23.05可以直接使用当前Nikki吗？</strong> 当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。；<strong>Nikki官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/nikkinikki-org/OpenWrt-nikki。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>Nikki能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### 28. [HomeProxy](/clients/homeproxy/)（`homeproxy`）

- <strong>适用平台与内核</strong>：OpenWrt/ImmortalWrt环境（具体固件需核实） ｜ 关联核心：sing-box
- <strong>研究重点与功能事实</strong>：sing-box路由代理、固件与架构。项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。
- <strong>官方入口核对</strong>：[https://github.com/immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy)（核对日期：2026-12-09）
- <strong>核心答疑汇编</strong>：<strong>所有OpenWrt路由器都支持HomeProxy吗？</strong> 不能保证。应检查固件分支、CPU架构、依赖包及项目支持范围，先备份再进行合法网络管理。；<strong>HomeProxy官方下载入口在哪里？</strong> 本次核对的项目或产品页为https://github.com/immortalwrt/homeproxy。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。；<strong>HomeProxy能使用所有机场套餐吗？</strong> 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及HomeProxy当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。


---


## 五、客户端使用期安全审计与官方更新校验规范

由于代理客户端本身运行在操作系统高权限网络接口（涉及系统代理注册表、TUN 虚拟网卡驱动、macOS 系统网络扩展或安卓 VpnService），软件本身的来源纯净度直接决定了个人隐私与设备安全。无论您选用上述 28 款收录客户端中的哪一款，长期使用中都应遵守四项安全准则：
1. <strong>坚持单一官方源更新</strong>：每次客户端弹出新版本升级提示时，务必确认下载地址指向开发者原始 GitHub Release 仓库或官方应用商店页面，不随意点击搜索引擎推广位的“国内高速镜像站”。
2. <strong>开启内置核心自动更新需谨慎</strong>：部分图形客户端支持一键在线更新底层 `mihomo` 或 `xray` 内核，若在代理本身断连的情况下更新内核失败可能导致内核文件损坏（表现为启动后提示 `core missing`），此时关闭代理直连下载或手动前往官方 Release 覆盖对应平台内核二进制即可恢复。
3. <strong>绝不导入来源不明的“他人定制完整配置文件”</strong>：部分热心网友分享的整套 Clash YAML 文件里不仅包含规则，还可能暗藏恶意 `external-controller` 开放局域网远程控制端口、被篡改的 `dns` 劫持服务器甚至硬编码路由规则；安全做法是仅复用公开可审计的开源规则集，订阅链接只使用自己正规购入的渠道。
4. <strong>多设备统一管理与定期清理</strong>：淘汰旧手机或转卖二手电脑前，除了卸载代理客户端外，切记彻底清除软件残留本地配置目录并重置机场后台订阅链接（Reset Token），确保旧设备无法继续拉取您的最新节点列表。



### 5.1 跨平台客户端通用安装与版本回滚备忘

在下载和升级任何一款代理客户端时，保持良好的版本管理习惯可以大幅减少突发故障对工作流的影响：首先，在覆盖安装大版本更新之前，顺手在软件设置里导出一份本地自定义规则或扩展覆写配置备份；其次，如果刚升级到最新版本后发现特定环境下出现界面白屏、TUN 无法拉起或 CPU 占用飙升等退化 Bug，不要急于删除全部数据，可以直接前往同一官方 GitHub Release 页面下载上一稳定版本号（例如上一个小版本补丁）覆盖安装回滚，并通过仓库 Issues 检索已知报错与临时规避参数。








<!-- ENRICHED_AKGI_10K_V1 -->

## 六、全库前 14 款代理客户端核心档案与高频实操问答清单

以下 14 款客户端覆盖桌面端 Clash 系主力与多协议聚合器，档案内容直接同步自结构化客户端知识库（共 28 款）。

### Clash Verge Rev（支持平台：Windows、macOS、Linux）

- 规范档案页：[Clash Verge Rev 详细评测与兼容档案](/clients/clash-verge-rev/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：Clash Verge Rev是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究Mihomo、Clash YAML、系统代理与TUN，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。
- 研究重点与工程观察：Mihomo、Clash YAML、系统代理与TUN
- 原始核查事实：桌；面；图；形；客；户；端；，；项；目；说；明；支；持；W；i；n；d；o；w；s；、；m；a；c；O；S；与；L；i；n；u；x；；；原；资；料；记；录；M；i；h；o；m；o；、；规；则；及；T；U；N；。
- 推荐实操教程方向：C、l、a、s、h、、V、e、r、g、e、、R、e、v、安、装、前、检、查、；、M、i、h、o、m、o、、、C、l、a、s、h、、Y、A、M、L、、、系、统、代、理、与、T、U、N、专、题、；、C、l、a、s、h、、V、e、r、g、e、、R、e、v、与、C、l、a、s、h、、P、a、r、t、y、区、别、；、C、l、a、s、h、、V、e、r、g、e、、R、e、v、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：开启系统代理是否就等于开启TUN？ —— 不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。
- 高频问答 2：Clash Verge Rev官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/clash-verge-rev/clash-verge-rev。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Clash Verge Rev能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### v2rayN（支持平台：Windows、macOS、Linux）

- 规范档案页：[v2rayN 详细评测与兼容档案](/clients/v2rayn/)
- 底层核心架构：Xray、sing-box
- 一句话定位：v2rayN是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多核心、节点管理与配置格式，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。
- 研究重点与工程观察：多核心、节点管理与配置格式
- 原始核查事实：项；目；说；明；支；持；X；r；a；y；、；s；i；n；g；-；b；o；x；等；核；心；及；三；大；桌；面；平；台；；；具；体；协；议；按；选；用；核；心；与；版；本；核；对；。
- 推荐实操教程方向：v、2、r、a、y、N、安、装、前、检、查、；、多、核、心、、、节、点、管、理、与、配、置、格、式、专、题、；、v、2、r、a、y、N、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、v、2、r、a、y、N、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：为什么同一节点换核心后可能无法连接？ —— 核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。
- 高频问答 2：v2rayN官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/2dust/v2rayN。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：v2rayN能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### FlClash（支持平台：Windows、Android、macOS、Linux）

- 规范档案页：[FlClash 详细评测与兼容档案](/clients/flclash/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：FlClash是面向Windows、Android、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台规则管理与Clash配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。
- 研究重点与工程观察：跨平台规则管理与Clash配置
- 原始核查事实：原；仓；库；c；h；e；n；0；8；2；0；9；/；F；l；C；l；a；s；h；本；次；访；问；跳；转；至；c；o；n；c；o；r；d；-；n；e；t；/；F；l；C；l；a；s；h；；；保；留；原；地；址；供；历；史；教；程；识；别；。；项；目；基；于；C；l；a；s；h；M；e；t；a；。
- 推荐实操教程方向：F、l、C、l、a、s、h、安、装、前、检、查、；、跨、平、台、规、则、管、理、与、C、l、a、s、h、配、置、专、题、；、F、l、C、l、a、s、h、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、F、l、C、l、a、s、h、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：旧版下载链接是否需要更新？ —— 需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。
- 高频问答 2：FlClash官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/concord-net/FlClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：FlClash能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Clash Nyanpasu（支持平台：Windows、macOS、Linux）

- 规范档案页：[Clash Nyanpasu 详细评测与兼容档案](/clients/clash-nyanpasu/)
- 底层核心架构：未注明
- 一句话定位：Clash Nyanpasu是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究桌面配置增强、内核与迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。
- 研究重点与工程观察：桌面配置增强、内核与迁移
- 原始核查事实：原；资；料；记；录；桌；面；配；置；管；理；及；多；内；核；；；各；核；心；与；平；台；的；具；体；发；行；资；产；以；项；目；版；本；为；准；。
- 推荐实操教程方向：C、l、a、s、h、、N、y、a、n、p、a、s、u、安、装、前、检、查、；、桌、面、配、置、增、强、、、内、核、与、迁、移、专、题、；、C、l、a、s、h、、N、y、a、n、p、a、s、u、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、C、l、a、s、h、、N、y、a、n、p、a、s、u、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：能直接复用其他Clash客户端的全部设置吗？ —— 不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。
- 高频问答 2：Clash Nyanpasu官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/LibNyanpasu/clash-nyanpasu。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Clash Nyanpasu能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Hiddify、Hiddify App（支持平台：Windows、Android、iOS/iPadOS、macOS、Linux）

- 规范档案页：[Hiddify、Hiddify App 详细评测与兼容档案](/clients/hiddify/)
- 底层核心架构：Xray、sing-box
- 一句话定位：Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- 研究重点与工程观察：跨平台多协议及配置导入
- 原始核查事实：项；目；资；料；列；出；s；i；n；g；-；b；o；x；、；X；r；a；y；及；多；种；协；议；支；持；；；具；体；功；能；以；平；台；发；行；版；为；准；。
- 推荐实操教程方向：H、i、d、d、i、f、y、安、装、前、检、查、；、跨、平、台、多、协、议、及、配、置、导、入、专、题、；、H、i、d、d、i、f、y、与、K、a、r、i、n、g、区、别、；、H、i、d、d、i、f、y、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：自动选择节点是否保证最快？ —— 不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。
- 高频问答 2：Hiddify官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Hiddify能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Karing（支持平台：Windows、Android、iOS/iPadOS、macOS、Linux）

- 规范档案页：[Karing 详细评测与兼容档案](/clients/karing/)
- 底层核心架构：sing-box
- 一句话定位：Karing是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多订阅、路由规则与sing-box生态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- 研究重点与工程观察：多订阅、路由规则与sing-box生态
- 原始核查事实：项；目；说；明；支；持；C；l；a；s；h；/；s；i；n；g；-；b；o；x；路；由；规；则；；；原；资；料；将；其；列；为；s；i；n；g；-；b；o；x；系；跨；平；台；客；户；端；。
- 推荐实操教程方向：K、a、r、i、n、g、安、装、前、检、查、；、多、订、阅、、、路、由、规、则、与、s、i、n、g、-、b、o、x、生、态、专、题、；、K、a、r、i、n、g、与、H、i、d、d、i、f、y、区、别、；、K、a、r、i、n、g、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：支持Clash规则是否意味着所有Clash YAML都能直接使用？ —— 不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。
- 高频问答 2：Karing官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/KaringX/karing。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Karing能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Clash Mi（支持平台：Windows、Android、iOS/iPadOS、macOS、Linux）

- 规范档案页：[Clash Mi 详细评测与兼容档案](/clients/clash-mi/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：Clash Mi是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台Mihomo与YAML配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- 研究重点与工程观察：跨平台Mihomo与YAML配置
- 原始核查事实：项；目；名；称；及；说；明；明；确；覆；盖；上；述；五；类；系；统；；；具；体；发；布；包；和；系；统；要；求；以；版；本；为；准；。
- 推荐实操教程方向：C、l、a、s、h、、M、i、安、装、前、检、查、；、跨、平、台、M、i、h、o、m、o、与、Y、A、M、L、配、置、专、题、；、C、l、a、s、h、、M、i、与、K、a、r、i、n、g、区、别、；、C、l、a、s、h、、M、i、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Clash Mi和Karing是同一个软件吗？ —— 不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。
- 高频问答 2：Clash Mi官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/KaringX/clashmi。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Clash Mi能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Mihomo Party、Clash Party（支持平台：Windows（原资料）；macOS、Linux安装包需按发行版核对）

- 规范档案页：[Mihomo Party、Clash Party 详细评测与兼容档案](/clients/clash-party/)
- 底层核心架构：未注明
- 一句话定位：Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- 研究重点与工程观察：项目更名、配置迁移及覆写
- 原始核查事实：本；次；核；验；项；目；已；使；用；C；l；a；s；h；；P；a；r；t；y；名；称；，；官；方；发；布；页；仍；可；见；发；布；记；录；。；旧；名；称；保；留；为；别；名；。
- 推荐实操教程方向：C、l、a、s、h、、P、a、r、t、y、安、装、前、检、查、；、项、目、更、名、、、配、置、迁、移、及、覆、写、专、题、；、C、l、a、s、h、、P、a、r、t、y、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、C、l、a、s、h、、P、a、r、t、y、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Mihomo Party是不是停更了？ —— 不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。
- 高频问答 2：Clash Party官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/mihomo-party-org/clash-party。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Clash Party能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### v2rayNG（支持平台：Android）

- 规范档案页：[v2rayNG 详细评测与兼容档案](/clients/v2rayng/)
- 底层核心架构：Xray、v2ray
- 一句话定位：v2rayNG是面向Android的网络配置与连接管理软件档案。本文重点研究Android节点管理、Xray与v2fly，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Android客户端，支持Xray及v2fly核心；不要与桌面v2rayN混同。
- 研究重点与工程观察：Android节点管理、Xray与v2fly
- 原始核查事实：项；目；说；明；为；A；n；d；r；o；i；d；客；户；端；，；支；持；X；r；a；y；及；v；2；f；l；y；核；心；；；不；要；与；桌；面；v；2；r；a；y；N；混；同；。
- 推荐实操教程方向：v、2、r、a、y、N、G、安、装、前、检、查、；、A、n、d、r、o、i、d、节、点、管、理、、、X、r、a、y、与、v、2、f、l、y、专、题、；、v、2、r、a、y、N、G、与、C、l、a、s、h、、M、e、t、a、、f、o、r、、A、n、d、r、o、i、d、区、别、；、v、2、r、a、y、N、G、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：v2rayNG和v2rayN有什么区别？ —— 前者面向Android，后者是桌面客户端，核心、界面及配置导入能力须按各自版本判断。
- 高频问答 2：v2rayNG官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/2dust/v2rayNG。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：v2rayNG能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayNG当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Clash Meta for Android、CMFA（支持平台：Android）

- 规范档案页：[Clash Meta for Android、CMFA 详细评测与兼容档案](/clients/clash-meta-for-android/)
- 底层核心架构：未注明
- 一句话定位：Clash Meta for Android是面向Android的网络配置与连接管理软件档案。本文重点研究Android规则配置、VPN权限及订阅，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方仓库说明为Android规则隧道应用；包名com.github.metacubex.clash.meta。
- 研究重点与工程观察：Android规则配置、VPN权限及订阅
- 原始核查事实：官；方；仓；库；说；明；为；A；n；d；r；o；i；d；规；则；隧；道；应；用；；；包；名；c；o；m；.；g；i；t；h；u；b；.；m；e；t；a；c；u；b；e；x；.；c；l；a；s；h；.；m；e；t；a；。
- 推荐实操教程方向：C、l、a、s、h、、M、e、t、a、、f、o、r、、A、n、d、r、o、i、d、安、装、前、检、查、；、A、n、d、r、o、i、d、规、则、配、置、、、V、P、N、权、限、及、订、阅、专、题、；、C、l、a、s、h、、M、e、t、a、、f、o、r、、A、n、d、r、o、i、d、与、F、l、C、l、a、s、h、区、别、；、C、l、a、s、h、、M、e、t、a、、f、o、r、、A、n、d、r、o、i、d、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：与旧Clash for Android是什么关系？ —— 两者不能仅凭名称视为相同发行包。应核实项目仓库、包名、维护状态与配置能力，旧教程单独标注。
- 高频问答 2：Clash Meta for Android官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/MetaCubeX/ClashMetaForAndroid。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Clash Meta for Android能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Meta for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### NekoBox for Android、NekoBox（支持平台：Android）

- 规范档案页：[NekoBox for Android、NekoBox 详细评测与兼容档案](/clients/nekobox-android/)
- 底层核心架构：未注明
- 一句话定位：NekoBox for Android是面向Android的网络配置与连接管理软件档案。本文重点研究历史客户端、维护归档及迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。
- 研究重点与工程观察：历史客户端、维护归档及迁移
- 原始核查事实：原；项；目；于；2；0；2；6；-；1；1；-；2；1；归；档；；；原；资；料；亦；记；录；其；同；名；G；o；o；g；l；e；；P；l；a；y；版；本；被；第；三；方；控；制；的；警；告；。
- 推荐实操教程方向：N、e、k、o、B、o、x、、f、o、r、、A、n、d、r、o、i、d、安、装、前、检、查、；、历、史、客、户、端、、、维、护、归、档、及、迁、移、专、题、；、N、e、k、o、B、o、x、、f、o、r、、A、n、d、r、o、i、d、与、v、2、r、a、y、N、G、区、别、；、N、e、k、o、B、o、x、、f、o、r、、A、n、d、r、o、i、d、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：现在还适合把NekoBox列为首选吗？ —— 不宜无条件推荐原归档项目。可保留历史资料与合法迁移指南，其他同名或分叉项目须单独验证。
- 高频问答 2：NekoBox for Android官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/MatsuriDayo/NekoBoxForAndroid。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：NekoBox for Android能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及NekoBox for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### SFA、sing-box for Android（支持平台：Android）

- 规范档案页：[SFA、sing-box for Android 详细评测与兼容档案](/clients/sing-box-android/)
- 底层核心架构：sing-box
- 一句话定位：sing-box for Android是面向Android的网络配置与连接管理软件档案。本文重点研究官方图形客户端与原生配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方客户端目录确认Android入口；配置与协议应按sing-box文档及实际版本核对。
- 研究重点与工程观察：官方图形客户端与原生配置
- 原始核查事实：官；方；客；户；端；目；录；确；认；A；n；d；r；o；i；d；入；口；；；配；置；与；协；议；应；按；s；i；n；g；-；b；o；x；文；档；及；实；际；版；本；核；对；。
- 推荐实操教程方向：s、i、n、g、-、b、o、x、、f、o、r、、A、n、d、r、o、i、d、安、装、前、检、查、；、官、方、图、形、客、户、端、与、原、生、配、置、专、题、；、s、i、n、g、-、b、o、x、、f、o、r、、A、n、d、r、o、i、d、与、H、i、d、d、i、f、y、区、别、；、s、i、n、g、-、b、o、x、、f、o、r、、A、n、d、r、o、i、d、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：SFA能否导入任意机场订阅？ —— 不能保证。原生配置、节点URI及其他客户端订阅格式不是同一概念，应核实当前客户端实际解析能力。
- 高频问答 2：sing-box for Android官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://sing-box.sagernet.org/clients/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：sing-box for Android能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Android当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Shadowrocket、小火箭（支持平台：iOS/iPadOS（原资料）；其他Apple设备以商店为准）

- 规范档案页：[Shadowrocket、小火箭 详细评测与兼容档案](/clients/shadowrocket/)
- 底层核心架构：未注明
- 一句话定位：Shadowrocket是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究Apple设备规则代理、订阅及购买条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
- 研究重点与工程观察：Apple设备规则代理、订阅及购买条件
- 原始核查事实：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；软；件；是；网；络；工；具；，；不；附；送；机；场；服；务；或；节；点；。
- 推荐实操教程方向：S、h、a、d、o、w、r、o、c、k、e、t、安、装、前、检、查、；、A、p、p、l、e、设、备、规、则、代、理、、、订、阅、及、购、买、条、件、专、题、；、S、h、a、d、o、w、r、o、c、k、e、t、与、S、t、a、s、h、区、别、；、S、h、a、d、o、w、r、o、c、k、e、t、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：购买小火箭后还需要购买机场吗？ —— 如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。
- 高频问答 2：Shadowrocket官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/shadowrocket/id932747118。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Shadowrocket能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Stash（支持平台：iOS/iPadOS（原资料）；Apple TV等以商店为准）

- 规范档案页：[Stash 详细评测与兼容档案](/clients/stash/)
- 底层核心架构：未注明
- 一句话定位：Stash是面向iOS/iPadOS（原资料）；Apple TV等以商店为准的网络配置与连接管理软件档案。本文重点研究Clash风格规则、策略组与覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。
- 研究重点与工程观察：Clash风格规则、策略组与覆写
- 原始核查事实：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；具；体；协；议；、；覆；写；及；平；台；支；持；参；考；对；应；版；本；。
- 推荐实操教程方向：S、t、a、s、h、安、装、前、检、查、；、C、l、a、s、h、风、格、规、则、、、策、略、组、与、覆、写、专、题、；、S、t、a、s、h、与、S、h、a、d、o、w、r、o、c、k、e、t、区、别、；、S、t、a、s、h、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Stash支持Clash配置是否代表完全兼容Mihomo？ —— 不能如此推断。配置字段、策略组、覆写和协议实现存在版本差异，须核对文档与实际配置。
- 高频问答 2：Stash官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Stash能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Stash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

## 七、全库第 15–28 款客户端与移动端/路由器分支档案清单

后 14 款客户端侧重 iOS、Android、OpenWrt 软路由及轻量化自研生态，选择时需重点核对系统版本门槛与许可证费用。

### Quantumult X、圈X、圈 X（支持平台：iOS/iPadOS（原资料）；其他Apple设备以商店为准）

- 规范档案页：[Quantumult X、圈X、圈 X 详细评测与兼容档案](/clients/quantumult-x/)
- 底层核心架构：未注明
- 一句话定位：Quantumult X是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究规则、请求重写、脚本与DNS，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录高级规则、重写、脚本功能。
- 研究重点与工程观察：规则、请求重写、脚本与DNS
- 原始核查事实：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；原；资；料；记；录；高；级；规；则；、；重；写；、；脚；本；功；能；。
- 推荐实操教程方向：Q、u、a、n、t、u、m、u、l、t、、X、安、装、前、检、查、；、规、则、、、请、求、重、写、、、脚、本、与、D、N、S、专、题、；、Q、u、a、n、t、u、m、u、l、t、、X、与、S、t、a、s、h、区、别、；、Q、u、a、n、t、u、m、u、l、t、、X、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Quantumult X能直接使用所有Clash订阅吗？ —— 不保证。应区分专用配置格式、节点订阅及规则资源，第三方脚本或证书须审慎审核。
- 高频问答 2：Quantumult X官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/quantumult-x/id1443988620。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Quantumult X能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Quantumult X当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Surge 5、Surge iOS（支持平台：iOS/iPadOS）

- 规范档案页：[Surge 5、Surge iOS 详细评测与兼容档案](/clients/surge-ios/)
- 底层核心架构：未注明
- 一句话定位：Surge 5是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究移动端网络诊断、规则与授权，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。
- 研究重点与工程观察：移动端网络诊断、规则与授权
- 原始核查事实：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；原；资；料；记；录；应；用；内；购；买；，；具；体；授；权；和；功；能；按；地；区；与；版；本；核；对；。
- 推荐实操教程方向：S、u、r、g、e、、5、安、装、前、检、查、；、移、动、端、网、络、诊、断、、、规、则、与、授、权、专、题、；、S、u、r、g、e、、5、与、Q、u、a、n、t、u、m、u、l、t、、X、区、别、；、S、u、r、g、e、、5、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：购买iOS版本是否自动获得Mac授权？ —— 不能假定。不同平台及授权类型可能具有不同购买条件，以官方授权说明为准。
- 高频问答 2：Surge 5官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/surge-5/id1442620678。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Surge 5能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge 5当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### SFI、sing-box（SFI）（支持平台：iOS/iPadOS）

- 规范档案页：[SFI、sing-box（SFI） 详细评测与兼容档案](/clients/sing-box-ios/)
- 底层核心架构：未注明
- 一句话定位：sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- 研究重点与工程观察：Apple官方客户端、配置及分发状态
- 原始核查事实：官；方；A；p；p；l；e；平；台；文；档；确；认；S；F；I；/；S；F；M；/；S；F；T；命；名；体；系；；；A；p；p；；S；t；o；r；e；名；称；与；分；发；渠；道；可；能；变；化；，；实；际；入；口；需；从；该；文；档；复；核；。
- 推荐实操教程方向：s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、安、装、前、检、查、；、A、p、p、l、e、官、方、客、户、端、、、配、置、及、分、发、状、态、专、题、；、s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、与、H、i、d、d、i、f、y、区、别、；、s、i、n、g、-、b、o、x、、f、o、r、、i、O、S、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：找不到旧名称的sing-box应用怎么办？ —— 先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。
- 高频问答 2：sing-box for iOS官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：sing-box for iOS能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Streisand（支持平台：iOS/iPadOS）

- 规范档案页：[Streisand 详细评测与兼容档案](/clients/streisand/)
- 底层核心架构：未注明
- 一句话定位：Streisand是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究多协议节点及Apple端版本条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。
- 研究重点与工程观察：多协议节点及Apple端版本条件
- 原始核查事实：A；p；p；；S；t；o；r；e；产；品；页；已；核；对；；；原；资；料；列；举；V；L；E；S；S；、；V；M；e；s；s；、；T；r；o；j；a；n；及；H；y；s；t；e；r；i；a；等；，；具；体；版；本；支；持；需；确；认；。
- 推荐实操教程方向：S、t、r、e、i、s、a、n、d、安、装、前、检、查、；、多、协、议、节、点、及、A、p、p、l、e、端、版、本、条、件、专、题、；、S、t、r、e、i、s、a、n、d、与、S、h、a、d、o、w、r、o、c、k、e、t、区、别、；、S、t、r、e、i、s、a、n、d、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：是否支持所有Hysteria版本？ —— 不能只凭协议家族名称确认。Hysteria与Hysteria 2以及传输参数应按当前版本逐项核对。
- 高频问答 2：Streisand官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/streisand/id6450534064。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Streisand能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Streisand当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Potatso（支持平台：iOS/iPadOS（原资料））

- 规范档案页：[Potatso 详细评测与兼容档案](/clients/potatso/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：Potatso是面向iOS/iPadOS（原资料）的网络配置与连接管理软件档案。本文重点研究协议兼容、产品变化及软件付费，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。
- 研究重点与工程观察：协议兼容、产品变化及软件付费
- 原始核查事实：本；次；商；店；资；料；称；其；兼；容；M；i；h；o；m；o；(；C；l；a；s；h；)；，；并；列；出；月；订；阅；、；年；订；阅；或；一；次；性；购；买；；；原；旧；协；议；描；述；作；为；历；史；资；料；。
- 推荐实操教程方向：P、o、t、a、t、s、o、安、装、前、检、查、；、协、议、兼、容、、、产、品、变、化、及、软、件、付、费、专、题、；、P、o、t、a、t、s、o、与、S、h、a、d、o、w、r、o、c、k、e、t、区、别、；、P、o、t、a、t、s、o、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Potatso还是只支持旧版Shadowsocks吗？ —— 不是可靠的当前概括。当前商店说明已涉及Mihomo兼容，具体协议与收费规则应按版本及地区重新核对。
- 高频问答 2：Potatso官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/potatso/id1239860606。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Potatso能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Potatso当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### OneClick（支持平台：iOS/iPadOS（原资料）；其他Apple设备以商店为准）

- 规范档案页：[OneClick 详细评测与兼容档案](/clients/oneclick/)
- 底层核心架构：未注明
- 一句话定位：OneClick是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究轻量客户端与软件身份辨别，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。
- 研究重点与工程观察：轻量客户端与软件身份辨别
- 原始核查事实：商；店；资；料；列；出；S；h；a；d；o；w；s；o；c；k；s；、；T；r；o；j；a；n；、；V；M；e；s；s；等；；；原；资；料；还；记；录；订；阅；链；接；能；力；，；须；按；版；本；核；对；。
- 推荐实操教程方向：O、n、e、C、l、i、c、k、安、装、前、检、查、；、轻、量、客、户、端、与、软、件、身、份、辨、别、专、题、；、O、n、e、C、l、i、c、k、与、S、t、r、e、i、s、a、n、d、区、别、；、O、n、e、C、l、i、c、k、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：OneClick是否代表所有同名应用都兼容？ —— 不是。必须根据App Store产品ID及开发者身份确定软件，不能按同名搜索结果随意下载安装。
- 高频问答 2：OneClick官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：OneClick能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OneClick当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Surge Mac（支持平台：macOS）

- 规范档案页：[Surge Mac 详细评测与兼容档案](/clients/surge-mac/)
- 底层核心架构：未注明
- 一句话定位：Surge Mac是面向macOS的网络配置与连接管理软件档案。本文重点研究桌面网络调试、授权及版本迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。
- 研究重点与工程观察：桌面网络调试、授权及版本迁移
- 原始核查事实：官；方；网；站；提；供；M；a；c；版；本；发；布；说；明；，；官；方；购；买；F；A；Q；明；确；M；a；c；版；并；非；M；a；c；；A；p；p；；S；t；o；r；e；分；发；。
- 推荐实操教程方向：S、u、r、g、e、、M、a、c、安、装、前、检、查、；、桌、面、网、络、调、试、、、授、权、及、版、本、迁、移、专、题、；、S、u、r、g、e、、M、a、c、与、S、u、r、g、e、、5、区、别、；、S、u、r、g、e、、M、a、c、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：Surge Mac应该去哪里下载？ —— 从开发者官网的发布与下载入口核对适用版本；不要把iOS应用商店版本与Mac独立安装程序混为一谈。
- 高频问答 2：Surge Mac官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://nssurge.com/support/mac/release-notes/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Surge Mac能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge Mac当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### SFM、sing-box for macOS（支持平台：macOS）

- 规范档案页：[SFM、sing-box for macOS 详细评测与兼容档案](/clients/sing-box-macos/)
- 底层核心架构：未注明
- 一句话定位：sing-box for macOS是面向macOS的网络配置与连接管理软件档案。本文重点研究Apple原生配置与独立安装包，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。
- 研究重点与工程观察：Apple原生配置与独立安装包
- 原始核查事实：官；方；A；p；p；l；e；平；台；文；档；列；出；S；F；M；，；具；体；安；装；方；式；与；C；P；U；架；构；以；官；方；文；档；和；发；布；资；产；为；准；。
- 推荐实操教程方向：s、i、n、g、-、b、o、x、、f、o、r、、m、a、c、O、S、安、装、前、检、查、；、A、p、p、l、e、原、生、配、置、与、独、立、安、装、包、专、题、；、s、i、n、g、-、b、o、x、、f、o、r、、m、a、c、O、S、与、C、l、a、s、h、、V、e、r、g、e、、R、e、v、区、别、；、s、i、n、g、-、b、o、x、、f、o、r、、m、a、c、O、S、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：SFM与sing-box命令行内核相同吗？ —— 不是同一交付形态。图形客户端提供平台管理功能，命令行核心侧重配置执行；版本及安装包须分别核对。
- 高频问答 2：sing-box for macOS官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：sing-box for macOS能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for macOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### v2rayA（支持平台：Linux、部分路由与网关（原资料）；项目亦列Windows、macOS）

- 规范档案页：[v2rayA 详细评测与兼容档案](/clients/v2raya/)
- 底层核心架构：Xray
- 一句话定位：v2rayA是面向Linux、部分路由与网关（原资料）；项目亦列Windows、macOS的网络配置与连接管理软件档案。本文重点研究Web管理、Linux主机及透明代理，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。
- 研究重点与工程观察：Web管理、Linux主机及透明代理
- 原始核查事实：项；目；说；明；为；W；e；b；客；户；端；，；涉；及；X；r；a；y；系；核；心；及；L；i；n；u；x；、；W；i；n；d；o；w；s；、；m；a；c；O；S；；；各；平；台；透；明；代；理；能；力；需；按；文；档；确；认；。
- 推荐实操教程方向：v、2、r、a、y、A、安、装、前、检、查、；、W、e、b、管、理、、、L、i、n、u、x、主、机、及、透、明、代、理、专、题、；、v、2、r、a、y、A、与、v、2、r、a、y、N、区、别、；、v、2、r、a、y、A、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：没有桌面环境的Linux设备能使用v2rayA吗？ —— 原资料将其列为适合无传统桌面的场景。需核对服务运行环境、权限、管理界面访问范围与网络配置。
- 高频问答 2：v2rayA官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/v2rayA/v2rayA。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：v2rayA能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayA当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### sing-box for Desktop、SFW、SFL（名称按发行版核实）（支持平台：Linux（原资料）；官方目录另列Windows）

- 规范档案页：[sing-box for Desktop、SFW、SFL（名称按发行版核实） 详细评测与兼容档案](/clients/sing-box-desktop/)
- 底层核心架构：未注明
- 一句话定位：sing-box for Desktop是面向Linux（原资料）；官方目录另列Windows的网络配置与连接管理软件档案。本文重点研究官方桌面客户端与核心程序区分，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。
- 研究重点与工程观察：官方桌面客户端与核心程序区分
- 原始核查事实：本；次；官；方；图；形；客；户；端；目；录；已；明；确；列；出；W；i；n；d；o；w；s；及；L；i；n；u；x；的；D；e；s；k；t；o；p；入；口；。
- 推荐实操教程方向：s、i、n、g、-、b、o、x、、f、o、r、、D、e、s、k、t、o、p、安、装、前、检、查、；、官、方、桌、面、客、户、端、与、核、心、程、序、区、分、专、题、；、s、i、n、g、-、b、o、x、、f、o、r、、D、e、s、k、t、o、p、与、S、F、A、区、别、；、s、i、n、g、-、b、o、x、、f、o、r、、D、e、s、k、t、o、p、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：sing-box Desktop和命令行版本需要分别写教程吗？ —— 可以合并在一个软件实体下分章节，明确图形版及核心程序的安装、配置方式差异，不应混用安装命令。
- 高频问答 2：sing-box for Desktop官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://sing-box.sagernet.org/clients/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：sing-box for Desktop能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Desktop当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### OpenClash（支持平台：OpenWrt）

- 规范档案页：[OpenClash 详细评测与兼容档案](/clients/openclash/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：OpenClash是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究路由器规则代理与依赖核查，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。
- 研究重点与工程观察：路由器规则代理与依赖核查
- 原始核查事实：项；目；说；明；为；O；p；e；n；W；r；t；的；C；l；a；s；h；客；户；端；；；原；资；料；记；录；M；i；h；o；m；o；/；C；l；a；s；h；规；则；代；理；及；透；明；代；理；。
- 推荐实操教程方向：O、p、e、n、C、l、a、s、h、安、装、前、检、查、；、路、由、器、规、则、代、理、与、依、赖、核、查、专、题、；、O、p、e、n、C、l、a、s、h、与、N、i、k、k、i、区、别、；、O、p、e、n、C、l、a、s、h、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：为什么路由器能安装插件却可能无法正常联网？ —— 插件、核心、CPU架构、固件、防火墙和DNS配置分别影响运行；应依据日志定位，不宜盲目替换网络规则。
- 高频问答 2：OpenClash官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/vernesong/OpenClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：OpenClash能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OpenClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### PassWall2、luci-app-passwall2（支持平台：OpenWrt）

- 规范档案页：[PassWall2、luci-app-passwall2 详细评测与兼容档案](/clients/passwall2/)
- 底层核心架构：Xray、sing-box
- 一句话定位：PassWall2是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究LuCI、多核心及访问控制，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
- 研究重点与工程观察：LuCI、多核心及访问控制
- 原始核查事实：项；目；说；明；为；O；p；e；n；W；r；t；；L；u；C；I；代；理；应；用；；；原；资；料；记；录；X；r；a；y；、；s；i；n；g；-；b；o；x；及；访；问；控；制；。
- 推荐实操教程方向：P、a、s、s、W、a、l、l、2、安、装、前、检、查、；、L、u、C、I、、、多、核、心、及、访、问、控、制、专、题、；、P、a、s、s、W、a、l、l、2、与、O、p、e、n、C、l、a、s、h、区、别、；、P、a、s、s、W、a、l、l、2、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：PassWall2与PassWall是同一个安装包吗？ —— 不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。
- 高频问答 2：PassWall2官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/Openwrt-Passwall/openwrt-passwall2。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：PassWall2能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### Nikki、luci-app-nikki（支持平台：OpenWrt）

- 规范档案页：[Nikki、luci-app-nikki 详细评测与兼容档案](/clients/nikki/)
- 底层核心架构：Mihomo (Clash.Meta)
- 一句话定位：Nikki是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究Mihomo透明代理与固件前置条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。
- 研究重点与工程观察：Mihomo透明代理与固件前置条件
- 原始核查事实：本；次；项；目；R；E；A；D；M；E；列；出；O；p；e；n；W；r；t；不；低；于；2；4；.；1；0；、；L；i；n；u；x；内；核；不；低；于；5；.；1；3；及；f；i；r；e；w；a；l；l；4；。
- 推荐实操教程方向：N、i、k、k、i、安、装、前、检、查、；、M、i、h、o、m、o、透、明、代、理、与、固、件、前、置、条、件、专、题、；、N、i、k、k、i、与、O、p、e、n、C、l、a、s、h、区、别、；、N、i、k、k、i、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：OpenWrt 23.05可以直接使用当前Nikki吗？ —— 当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。
- 高频问答 2：Nikki官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/nikkinikki-org/OpenWrt-nikki。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：Nikki能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### HomeProxy（支持平台：OpenWrt/ImmortalWrt环境（具体固件需核实））

- 规范档案页：[HomeProxy 详细评测与兼容档案](/clients/homeproxy/)
- 底层核心架构：sing-box
- 一句话定位：HomeProxy是面向OpenWrt/ImmortalWrt环境（具体固件需核实）的网络配置与连接管理软件档案。本文重点研究sing-box路由代理、固件与架构，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。
- 研究重点与工程观察：sing-box路由代理、固件与架构
- 原始核查事实：项；目；说；明；定；位；I；m；m；o；r；t；a；l；W；r；t；，；明；确；A；R；M；6；4；/；A；M；D；6；4；；；不；能；将；其；描；述；为；适；配；全；部；O；p；e；n；W；r；t；设；备；。
- 推荐实操教程方向：H、o、m、e、P、r、o、x、y、安、装、前、检、查、；、s、i、n、g、-、b、o、x、路、由、代、理、、、固、件、与、架、构、专、题、；、H、o、m、e、P、r、o、x、y、与、P、a、s、s、W、a、l、l、2、区、别、；、H、o、m、e、P、r、o、x、y、连、接、故、障、诊、断、及、配、置、迁、移、。、按、真、实、搜、索、意、图、合、并、正、文、或、章、节、，、核、实、实、际、版、本、后、编、写、操、作、步、骤、。
- 高频问答 1：所有OpenWrt路由器都支持HomeProxy吗？ —— 不能保证。应检查固件分支、CPU架构、依赖包及项目支持范围，先备份再进行合法网络管理。
- 高频问答 2：HomeProxy官方下载入口在哪里？ —— 本次核对的项目或产品页为 `https://github.com/immortalwrt/homeproxy。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。`
- 高频问答 3：HomeProxy能使用所有机场套餐吗？ —— 不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及HomeProxy当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

## 常见问题解答

### 安装了 Clash Verge Rev、v2rayNG 或 Shadowrocket 后，为什么还是连不上任何海外网站？

通用代理客户端软件本身不包含任何服务器节点或网络流量。它们只是本地规则调度与加密连接工具，必须配合从机场服务商购买的合法订阅配置文件或节点参数导入后才能建立访问连接。

### 为什么有些跨平台客户端（如 Clash Verge Rev、FlClash）只算作 1 份档案，而 Surge 和 sing-box 却按平台分开建档？

根据客户端知识库 V2.0 数据治理规则，如果不同系统使用的是同一套高度一致的开源界面与发布入口（如 Clash Verge Rev 同时覆盖桌面三端），仅作一份档案统计；而 Surge iOS 与 Surge Mac、sing-box 各平台独立客户端在收费授权、系统权限与商店入口上相互独立，因此分别建档以便精准核查。

### 苹果 iOS 上的 Shadowrocket、Stash 和 Quantumult X 为什么都需要付费，买机场时包含吗？

不包含。这些属于独立第三方开发者上架在海外区 App Store 的商业应用软件，一次性买断或订阅授权费直接支付给苹果应用商店与开发者，与您向机场购买流量套餐完全是两笔相互独立的消费。

### 老版 Clash for Windows 早就停更了，现在桌面端应该用哪几款替代？

目前在 Windows、macOS 与 Linux 上最推荐选用基于现代 Mihomo（原 Clash.Meta）或 sing-box 内核的活跃开源项目，例如 Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、Hiddify 与 Karing。务必从官方 GitHub Release 获取安装包。

### 客户端支持 VLESS 或 Trojan 协议，是不是就代表一定兼容所有标注支持该协议的机场？

不必然。协议能力只是底层前提，实际能否导入成功还要看机场是否对外开放第三方通用订阅输出格式（如 Clash YAML 或 sing-box JSON），以及软件和服务端支持的传输层版本（如 Reality、AnyTLS 等）是否对齐。

### 为什么在 Windows 上开启“系统代理”后，浏览器能上网但命令行 Git 和 Docker 依然超时？

因为绝大多数命令行工具与开发守护进程不读取操作系统的图形界面 HTTP 系统代理配置。您可以安装客户端的“服务模式（Service Mode）”并开启 TUN 虚拟网卡全局接管，或者在命令行会话按需导出 `http_proxy` 与 `https_proxy` 环境变量。

### 安卓手机使用 FlClash 或 v2rayNG 时，如何彻底避免国内软件抢网和流量偷跑？

利用客户端内置的“分应用代理（Access Control）”白名单模式，仅勾选必须走代理的浏览器、AI 客户端与海外通讯应用，把国内视频、网盘与系统更新全部留在白名单之外，既省电又保证国内连接零延迟。

### OpenWrt 软路由选 OpenClash、Nikki、PassWall2 还是 HomeProxy？

如果习惯完整 Clash YAML 分流生态且路由内存充足（≥512MB），可选 OpenClash；如果路由器升级到了 OpenWrt 23.05+/24.10 新防火墙体系且追求轻量化，原生适配 firewall4 的 Nikki（Mihomo 核心）或 HomeProxy（sing-box 核心）更干净；习惯 Xray 节点列表的则可选 PassWall2。

### 为什么本站不直接打包提供客户端网盘下载链接？

网盘二次打包极易造成版本过期或被第三方恶意篡改植入木马。本站坚持只链接到开发者公开的官方 GitHub Release 页面或官方应用商店，方便用户在安装前自行核验发布者身份与文件校验和（SHA-256）。

### 如何在购买机场前快速确认我想用的客户端与目标机场是否匹配？

直接使用本页嵌入的“平台 × 客户端 × 品牌兼容查询矩阵”，依次选择您的操作系统、目标客户端和候选机场品牌，系统将依据统一档案数据实时反馈“资料记载支持”“仅限特定套餐”“仅自研”或“待核验”状态。
