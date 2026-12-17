---
title: "macOS 代理客户端与 Mac Clash 订阅配置完全指南"
seoTitle: "macOS 代理客户端与 Mac Clash 订阅配置完全指南｜clash订阅台"
description: "万字级 macOS 苹果电脑代理客户端指南：详解 Apple Silicon (M系列 arm64) 与 Intel (x86_64) 构建选择、网络扩展权限、iCloud 专用代理冲突以及 Surge Mac/Clash Verge Rev 对比。"
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "macOS"
    url: /clients/macos/
faq:
  - q: "macOS 平台上目前有哪些活跃维护且开源或主流的代理客户端？"
    a: "依据本站客户端知识库统计，macOS 平台共收录了 11 款软件档案，包括 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Hiddify App、Karing、Clash Mi、Mihomo Party、Clash Party、Surge Mac、SFM、sing-box for macOS、v2rayA。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。"
  - q: "为什么在 macOS 上安装完客户端后，仍然无法直接访问海外网页？"
    a: "客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。"
  - q: "怎么确认某款 macOS 客户端是否兼容我准备购买的机场？"
    a: "先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。"
  - q: "如果 macOS 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？"
    a: "在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。"
  - q: "在 macOS 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？"
    a: "大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。"
  - q: "macOS 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？"
    a: "现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。"
  - q: "在 macOS 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？"
    a: "第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。"
  - q: "为什么同一款软件在 macOS 上的下载列表里有好几个不同后缀的安装包？"
    a: "不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。"
  - q: "macOS 客户端软件本身的费用和机场订阅费是一起算的吗？"
    a: "Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。"
  - q: "如果 macOS 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？"
    a: "迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。"
---

# macOS 平台代理客户端大全与配置实战指南（共 11 款）

<TopicBriefCard
  kicker="macOS 平台客户端专题｜万字级实操手册"
  summary="需区分 Apple Silicon (arm64)、Intel (x86_64) 与 Universal 构建及系统代理权限。 本专题汇集适用于 macOS 设备的 11 款官方入口软件，详述架构与系统权限差异、防踩坑部署步骤及可兼容的机场品牌列表。"
  audience="正在为 macOS 设备寻找安全干净客户端、解决权限报错或准备迁移更新老旧软件的消费者。"
  boundary="所有客户端软件本身均不含节点服务；切勿从非官方网盘下载整合破解包，安装前请自行核验发布者签名或官方商店条目。"
  :anchors="[
    { label: '系统架构与权限详解', href: '#一、answer-first-macos-平台核心架构与防踩坑部署指南' },
    { label: '平台专属软件实时检索', href: '#二、macos-平台已收录-11-款客户端交互检索' },
    { label: '逐软件深度档案与答疑', href: '#三、macos-平台-11-款软件逐一详情与实操问答' },
    { label: '适配通用订阅的机场池', href: '#四、可导入通用订阅的活跃机场参考清单' },
    { label: '10组平台常见问答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：macOS 平台核心架构与防踩坑部署指南


### 1.1 Apple Silicon (arm64) 与 Intel (x86_64) 架构辨析

macOS 选软件最常见失误是下载了不匹配的芯片架构安装包（虽然有 Rosetta 2 转译，但底层网络内核驱动和虚拟网卡性能在原生架构下才最稳定）：
1. **核实芯片型号**：点击屏幕左上角 `苹果菜单 → 关于本机`。如果处理器/芯片显示 `Apple M1 / M2 / M3 / M4` 系列，请下载带有 `arm64` 或 `aarch64` 标识的 `.dmg` 安装包；如果显示 `Intel Core i5/i7/i9`，则下载 `x86_64`（或 `x64`）版本；部分项目提供合二为一的 `Universal` 通用包，体积略大但通吃两类机器。
2. **处理“已损坏，无法打开”或“无法验证开发者”安全拦截**：绝大多数开源客户端（如 Clash Verge Rev、FlClash、v2rayN Mac 版）并未向苹果缴纳高昂的年度商业公证与企业签名费用，首次拖入“应用程序”文件夹双击时，macOS Gatekeeper 会拦截。确认您的安装包下载自**官方 GitHub Release** 后，打开 `系统设置 → 隐私与安全性`，拉到底部点击“仍要打开”并输入开机密码即可。

### 1.2 macOS 系统网络扩展、TUN 模式与 iCloud 专用代理冲突

macOS 的网络栈管理比 Windows 更严格：
- **System Extension（系统网络扩展）授权**：无论是免费开源的 Clash Verge Rev 还是商业付费的 [Surge Mac](/clients/surge-mac/)，开启增强模式（Enhanced Mode / TUN）接管全系统流量时，都会弹出系统授权提示，要求前往“隐私与安全性”允许加载第三方网络扩展，并设置辅助工具（Helper Tool）权限。
- **与 iCloud 专用代理（iCloud Private Relay）的冲突**：如果您订阅了 iCloud+ 并开启了 Safari“专用代理”，Safari 浏览器发出的请求会试图在苹果自有中继加密层之上与本地代理规则打架，极易导致国内网页打不开或海外代理无限转圈。**使用 Clash 或 Surge 时，务必在 `系统设置 → Apple ID → iCloud → 专用代理` 中将其关闭（或在当前 Wi-Fi 详情页关闭“限制 IP 地址跟踪”）**。
- **Mac 终端开发者环境接管**：macOS 终端（zsh / bash）同样不自动遵循 Wi-Fi 里的系统 HTTP 代理配置，可在 `~/.zshrc` 写两个便捷函数 `proxy_on` 与 `proxy_off`，仅在需要 `brew`、`git` 或 `pip` 拉取海外仓库时开启，平时保持直连以兼顾国内镜像速度。



<details class="j-appendix">
<summary>展开查看：macOS zsh 终端快捷代理开关脚本与断网恢复指令</summary>

将以下两段安全别名加入 `~/.zshrc`（端口按您客户端实际 Mixed Port 修改，Clash Verge Rev 默认多为 `7897`）：

```bash
# macOS 终端按需代理开关（无任何密码或订阅 URL）
alias proxy_on='export http_proxy=http://127.0.0.1:7897 https_proxy=http://127.0.0.1:7897 all_proxy=socks5://127.0.0.1:7897'
alias proxy_off='unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY'
```

如果客户端意外崩溃导致 Safari 打不开任何网页，在终端执行一行命令即可秒级清除系统 Wi-Fi 代理残留：
`networksetup -setwebproxystate "Wi-Fi" off && networksetup -setsecurewebproxystate "Wi-Fi" off && networksetup -setsocksfirewallproxystate "Wi-Fi" off`

</details>


---

## 二、macOS 平台已收录 11 款客户端交互检索

<ClientCatalogView platform-filter="macos" />

| 客户端 | 关联核心/研究方向 | 完整系统支持范围 | 官方项目入口 |
|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo (Clash.Meta) | Windows、macOS、Linux | [https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) |
| [v2rayN](/clients/v2rayn/) | Xray / sing-box | Windows、macOS、Linux | [https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN) |
| [FlClash](/clients/flclash/) | Mihomo (Clash.Meta) | Windows、Android、macOS、Linux | [https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | 桌面配置增强、内核与迁移 | Windows、macOS、Linux | [https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Hiddify、Hiddify App](/clients/hiddify/) | Xray / sing-box | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | sing-box | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/KaringX/karing](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Mihomo (Clash.Meta) | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi) |
| [Mihomo Party、Clash Party](/clients/clash-party/) | 项目更名、配置迁移及覆写 | Windows（原资料）；macOS、Linux安装包需按发行版核对 | [https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party) |
| [Surge Mac](/clients/surge-mac/) | 桌面网络调试、授权及版本迁移 | macOS | [https://nssurge.com/support/mac/release-notes/](https://nssurge.com/support/mac/release-notes/) |
| [SFM、sing-box for macOS](/clients/sing-box-macos/) | Apple原生配置与独立安装包 | macOS | [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/) |
| [v2rayA](/clients/v2raya/) | Xray | Linux、部分路由与网关（原资料）；项目亦列Windows、macOS | [https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA) |

---

## 三、macOS 平台 11 款软件逐一详情与实操问答

### [Clash Verge Rev](/clients/clash-verge-rev/)｜macOS 端使用档案

- **核心定位**：Clash Verge Rev是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究Mihomo、Clash YAML、系统代理与TUN，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev)（核对日期：2026-12-09）
- **功能事实与迁移提示**：桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。 专题研究方向：Clash Verge Rev安装前检查；Mihomo、Clash YAML、系统代理与TUN专题；Clash Verge Rev与Clash Party区别；Clash Verge Rev连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜开启系统代理是否就等于开启TUN？**：不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。
- **实操答疑｜Clash Verge Rev官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/clash-verge-rev/clash-verge-rev。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Verge Rev能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [v2rayN](/clients/v2rayn/)｜macOS 端使用档案

- **核心定位**：v2rayN是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多核心、节点管理与配置格式，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。 专题研究方向：v2rayN安装前检查；多核心、节点管理与配置格式专题；v2rayN与Clash Verge Rev区别；v2rayN连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜为什么同一节点换核心后可能无法连接？**：核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。
- **实操答疑｜v2rayN官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/2dust/v2rayN。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜v2rayN能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [FlClash](/clients/flclash/)｜macOS 端使用档案

- **核心定位**：FlClash是面向Windows、Android、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台规则管理与Clash配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash)（核对日期：2026-12-09）
- **功能事实与迁移提示**：原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。 专题研究方向：FlClash安装前检查；跨平台规则管理与Clash配置专题；FlClash与Clash Verge Rev区别；FlClash连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜旧版下载链接是否需要更新？**：需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。
- **实操答疑｜FlClash官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/concord-net/FlClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜FlClash能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Clash Nyanpasu](/clients/clash-nyanpasu/)｜macOS 端使用档案

- **核心定位**：Clash Nyanpasu是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究桌面配置增强、内核与迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu)（核对日期：2026-12-09）
- **功能事实与迁移提示**：原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。 专题研究方向：Clash Nyanpasu安装前检查；桌面配置增强、内核与迁移专题；Clash Nyanpasu与Clash Verge Rev区别；Clash Nyanpasu连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜能直接复用其他Clash客户端的全部设置吗？**：不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。
- **实操答疑｜Clash Nyanpasu官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/LibNyanpasu/clash-nyanpasu。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Nyanpasu能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Hiddify、Hiddify App](/clients/hiddify/)｜macOS 端使用档案

- **核心定位**：Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。 专题研究方向：Hiddify安装前检查；跨平台多协议及配置导入专题；Hiddify与Karing区别；Hiddify连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜自动选择节点是否保证最快？**：不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。
- **实操答疑｜Hiddify官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Hiddify能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Karing](/clients/karing/)｜macOS 端使用档案

- **核心定位**：Karing是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多订阅、路由规则与sing-box生态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- **关联内核与官方源**：内核 `sing-box` ｜ 官方项目入口：[https://github.com/KaringX/karing](https://github.com/KaringX/karing)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。 专题研究方向：Karing安装前检查；多订阅、路由规则与sing-box生态专题；Karing与Hiddify区别；Karing连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜支持Clash规则是否意味着所有Clash YAML都能直接使用？**：不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。
- **实操答疑｜Karing官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/karing。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Karing能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Clash Mi](/clients/clash-mi/)｜macOS 端使用档案

- **核心定位**：Clash Mi是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台Mihomo与YAML配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。 专题研究方向：Clash Mi安装前检查；跨平台Mihomo与YAML配置专题；Clash Mi与Karing区别；Clash Mi连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Clash Mi和Karing是同一个软件吗？**：不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。
- **实操答疑｜Clash Mi官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/clashmi。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Mi能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Mihomo Party、Clash Party](/clients/clash-party/)｜macOS 端使用档案

- **核心定位**：Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party)（核对日期：2026-12-09）
- **功能事实与迁移提示**：本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。 专题研究方向：Clash Party安装前检查；项目更名、配置迁移及覆写专题；Clash Party与Clash Verge Rev区别；Clash Party连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Mihomo Party是不是停更了？**：不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。
- **实操答疑｜Clash Party官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/mihomo-party-org/clash-party。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Party能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Surge Mac](/clients/surge-mac/)｜macOS 端使用档案

- **核心定位**：Surge Mac是面向macOS的网络配置与连接管理软件档案。本文重点研究桌面网络调试、授权及版本迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://nssurge.com/support/mac/release-notes/](https://nssurge.com/support/mac/release-notes/)（核对日期：2026-12-09）
- **功能事实与迁移提示**：官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。 专题研究方向：Surge Mac安装前检查；桌面网络调试、授权及版本迁移专题；Surge Mac与Surge 5区别；Surge Mac连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Surge Mac应该去哪里下载？**：从开发者官网的发布与下载入口核对适用版本；不要把iOS应用商店版本与Mac独立安装程序混为一谈。
- **实操答疑｜Surge Mac官方下载入口在哪里？**：本次核对的项目或产品页为https://nssurge.com/support/mac/release-notes/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Surge Mac能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge Mac当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [SFM、sing-box for macOS](/clients/sing-box-macos/)｜macOS 端使用档案

- **核心定位**：sing-box for macOS是面向macOS的网络配置与连接管理软件档案。本文重点研究Apple原生配置与独立安装包，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/)（核对日期：2026-12-09）
- **功能事实与迁移提示**：官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。 专题研究方向：sing-box for macOS安装前检查；Apple原生配置与独立安装包专题；sing-box for macOS与Clash Verge Rev区别；sing-box for macOS连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜SFM与sing-box命令行内核相同吗？**：不是同一交付形态。图形客户端提供平台管理功能，命令行核心侧重配置执行；版本及安装包须分别核对。
- **实操答疑｜sing-box for macOS官方下载入口在哪里？**：本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜sing-box for macOS能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for macOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [v2rayA](/clients/v2raya/)｜macOS 端使用档案

- **核心定位**：v2rayA是面向Linux、部分路由与网关（原资料）；项目亦列Windows、macOS的网络配置与连接管理软件档案。本文重点研究Web管理、Linux主机及透明代理，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。
- **关联内核与官方源**：内核 `Xray` ｜ 官方项目入口：[https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。 专题研究方向：v2rayA安装前检查；Web管理、Linux主机及透明代理专题；v2rayA与v2rayN区别；v2rayA连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜没有桌面环境的Linux设备能使用v2rayA吗？**：原资料将其列为适合无传统桌面的场景。需核对服务运行环境、权限、管理界面访问范围与网络配置。
- **实操答疑｜v2rayA官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/v2rayA/v2rayA。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜v2rayA能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayA当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。


---

## 四、可导入通用订阅的活跃机场参考清单

装好 macOS 客户端后，您可以直接结合下方实时兼容查询工具及资料明确支持第三方通用订阅的品牌池挑选服务（商业推荐与客观筛选详见 [34 家机场数据库](/airports/)）：

<CompatibilityMatrix />

| 品牌档案 | 资料涉及协议 | 第三方订阅与客户端资料摘要 | 入门参考口径 |
|---|---|---|---|
| #01 [光速云](/brands/guangsuyun/) | VLESS | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 | 2020年运营（资料记载）；优惠码 AMM；年付入门99元/年、69GB |
| #02 [暮光加速](/brands/twilight/) | 见档案 | 资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认 | 2023年运营 ｜ 20元/月 120GB/月 ｜ 优惠码 `mugua |
| #03 [飞猫云](/brands/flycat/) | 见档案 | 专属客户端下载登录；第三方订阅政策未明确 | 2023年运营 ｜ 年付约7元/月 50GB/月 ｜ 优惠码 `flyc |
| #05 [大佬云](/brands/dalaoyun/) | VLESS | 资料列自研客户端及第三方订阅，具体软件未列 | 2024年运营 ｜ 年付约5.6元/月 60GB/月 ｜ 优惠码 `dl |
| #06 [星岛梦](/brands/xingdaomeng/) | 见档案 | 品牌资料称不限设备，实际同时在线及第三方订阅条件未明 | 2020年运营 ｜ 年付约8元/月 60GB/月 ｜ 优惠码 `nmw8 |
| #07 [极连云](/brands/jilianyun/) | 见档案 | 自研客户端与第三方客户端资料，具体软件未明确 | 2024年运营 ｜ 18元/月 100GB/月 ｜ 优惠码 `ji888 |
| #08 [速界](/brands/speedworld/) | VLESS | 资料列自研客户端与第三方订阅，具体软件支持待核对 | 2024年运营 ｜ 25元/月 150GB/月 ｜ 优惠码 `sss11 |
| #12 [光年梯](/brands/guangnianti/) | VLESS | 自研客户端与第三方订阅；具体兼容软件需核对 | 2025年运营 ｜ 18元/月 110GB/月 ｜ 优惠码 `gnt66 |
| #14 [二猫云](/brands/ermaoyun/) | VLESS | 定制客户端；具体通用订阅范围未明确 | 2023年运营 ｜ 20元/月 130GB/月 ｜ 优惠码 `ermao |
| #16 [小明 Cloud](/brands/xiaoming-cloud/) | VLESS | 资料列Clash、Shadowrocket第三方订阅 | 2024年运营、优惠码 xm688 |
| #17 [无忧链接](/brands/worryfree/) | 见档案 | 详细正文为专属客户端；旧汇总第三方订阅说法不同 | 2025年运营 ｜ 19元/月 100GB/月 ｜ 优惠码 `wuyou |
| #23 [可信云](/brands/kexinyun/) | VLESS | 资料列第三方客户端支持，软件名单与自研情况未给 | 2024年运营 ｜ 25元/月 150GB/月 ｜ 优惠码 `kkk33 |
| #26 [闪电鼠](/brands/shandianshu/) | VLESS | 自研客户端与第三方订阅；具体软件未知 | 2024年运营 ｜ 年付约5.6元/月 60GB/月 ｜ 优惠码 `sd |
| #27 [云界线](/brands/yunjiexian/) | VLESS | 自研客户端及第三方订阅，具体软件未知 | 2024年运营 ｜ 年付约5.6元/月 60GB/月 ｜ 优惠码 `yj |
| #28 [榴莲云](/brands/liulianyun/) | 见档案 | 自研客户端及第三方订阅资料，具体软件未给 | 2024年运营 ｜ 年付约5.6元/月 60GB/月 ｜ 优惠码 `ll |
| #29 [神行加速](/brands/shenxing/) | VLESS | 自研客户端与第三方订阅，具体软件未知 | 2024年运营 ｜ 年付约14元/月 120GB/月 ｜ 优惠码 `xs |
| #30 [环球梯](/brands/huanqiuti/) | VLESS | 自研客户端及第三方订阅，具体软件未知 | 2024年运营 ｜ 年付约5.6元/月 60GB/月 ｜ 优惠码 `HQ |
| #31 [梯子云](/brands/tiziyun/) | VLESS | 全平台自研客户端与通用订阅，具体软件格式仍待核对 | 2025年运营 ｜ 年付约7.4元/月 60GB/月 ｜ 优惠码 `ti |

### 4.1 跨设备协同时可能用到的其他平台客户端参考

如果您同时还有其他操作系统设备（如手机搭配电脑、电脑搭配软路由），以下为其余平台代表软件以便建立统一的规则与订阅同步体系：

| 客户端 | 覆盖平台 | 主要研究方向 |
|---|---|---|
| [v2rayNG](/clients/v2rayng/) | Android | Android节点管理、Xray与v2fly |
| [Clash Meta for Android、CMFA](/clients/clash-meta-for-android/) | Android | Android规则配置、VPN权限及订阅 |
| [NekoBox for Android、NekoBox](/clients/nekobox-android/) | Android | 历史客户端、维护归档及迁移 |
| [SFA、sing-box for Android](/clients/sing-box-android/) | Android | 官方图形客户端与原生配置 |
| [Shadowrocket、小火箭](/clients/shadowrocket/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | Apple设备规则代理、订阅及购买条件 |
| [Stash](/clients/stash/) | iOS/iPadOS（原资料）；Apple TV等以商店为准 | Clash风格规则、策略组与覆写 |
| [Quantumult X、圈X、圈 X](/clients/quantumult-x/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 规则、请求重写、脚本与DNS |
| [Surge 5、Surge iOS](/clients/surge-ios/) | iOS/iPadOS | 移动端网络诊断、规则与授权 |

---


## 五、macOS 苹果电脑高阶排错与电池能耗治理要点

1. **macOS 系统更新后原本正常的 TUN 模式突然失效或提示网络扩展权限丢失**：大版本 macOS 升级后，苹果偶尔会重置第三方系统扩展授权状态。前往客户端设置关闭再重新打开 TUN 开关，并在“系统设置 → 隐私与安全性”核实是否出现“允许开发者的网络扩展”确认按钮，点击解锁授权后即可恢复。
2. **MacBook 合盖休眠唤醒后出现海外网页长达 10 秒断流**：休眠唤醒时 Wi-Fi 网卡重连、本地 DHCP 续租与客户端原有长连接 socket 断开之间存在几秒钟的时间差。建议开启客户端的“网络变更自动重置连接”选项，或避免长期让几十个并发后台探测在休眠状态下不断重连。
3. **Homebrew、Git、Docker Desktop 与 Surge/Clash 协同配置**：macOS 开发者经常遇到终端不走代理的问题。若使用 Docker Desktop，除了终端导出变量外，还可在 Docker Desktop 的 `Settings → Resources → Proxies` 手动填入本地 HTTP/HTTPS 代理地址，并用 `no_proxy` 放行国内镜像，比开启全局 TUN 更节省系统内存与续航。
4. **苹果原装 Safari 浏览器无法打开特定海外网页而 Chrome 正常**：检查 Safari 设置中的“隐私 → 隐藏 IP 地址”以及 iCloud 专用代理状态；同时关闭任何可能与本地代理端口冲突的浏览器第三方代理扩展插件。

## 六、macOS 端与 18 家主流收录机场订阅适配备忘

- **#01 [光速云](/brands/guangsuyun/)**：自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对；协议/线路：IEPL, IPLC, 内网专线, VLESS；档案问答：光速云：99元轻量版每月多少流量？→原表为99元/年、69GB/月，折合8.25元/月，不是月付套餐。
- **#02 [暮光加速](/brands/twilight/)**：资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认；协议/线路：BGP；档案问答：暮光加速：109元年付折合多少钱？→109÷12约9.08元/月，月度流量70GB，实际付款109元。
- **#03 [飞猫云](/brands/flycat/)**：专属客户端下载登录；第三方订阅政策未明确；协议/线路：见档案；档案问答：飞猫云：学生版是不是7元月付？→84元/年，50GB/月，折合7元/月；不是独立月付档。
- **#04 [微风网络](/brands/breezenet/)**：原清单未统一明确具体订阅客户端名单；协议/线路：IEPL, VLESS；档案问答：微风网络年付到底多少钱？→详细表清风137元/年100GB/月，折合约11.42元；旧摘要另行归档。
- **#05 [大佬云](/brands/dalaoyun/)**：资料列自研客户端及第三方订阅，具体软件未列；协议/线路：IEPL, VLESS；档案问答：大佬云：5.6元能按月买吗？→这是资料中的年付折合月价，未提供实际月付或年付总价。
- **#06 [星岛梦](/brands/xingdaomeng/)**：品牌资料称不限设备，实际同时在线及第三方订阅条件未明；协议/线路：IEPL；档案问答：星岛梦：96元年付有多少流量？→60GB/月，折合8元/月。
- **#07 [极连云](/brands/jilianyun/)**：自研客户端与第三方客户端资料，具体软件未明确；协议/线路：IEPL；档案问答：极连云：与光年梯价格一样吗？→已知两者均18元/月，极连云100GB、光年梯110GB。
- **#08 [速界](/brands/speedworld/)**：资料列自研客户端与第三方订阅，具体软件支持待核对；协议/线路：IEPL, VLESS；档案问答：速界是否永久支持所有AI？→不能保证，原资料亦强调IP、地区和平台规则影响。
- **#09 [隐形人](/brands/invisible/)**：原文明确专属客户端，不提供订阅链接；协议/线路：IPLC, 直连；档案问答：隐形人支持Clash订阅吗？→原文明确不提供订阅链接，按专属客户端使用；不能标注通用订阅支持。
- **#10 [U1S1](/brands/u1s1/)**：品牌称不限设备同时连接；具体客户端及协议未明确；协议/线路：IPLC；档案问答：U1S1有1000GB一次性套餐吗？→旧介绍有提及，但详细表无记录，不能当作现行在售。
- **#11 [唯兔云](/brands/weitu/)**：品牌称不限设备，具体客户端兼容名单未给出；协议/线路：IPLC, Trojan；档案问答：唯兔云：14.9元是常规价格吗？→原表标为节假日限时档，常规普通版19.90元150GB/月。
- **#12 [光年梯](/brands/guangnianti/)**：自研客户端与第三方订阅；具体兼容软件需核对；协议/线路：IEPL, VLESS；档案问答：光年梯：比极连云多多少流量？→同为18元/月，110GB对100GB，名义差10GB。
- **#13 [快狸](/brands/kuaili/)**：自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表；协议/线路：VLESS；档案问答：快狸：月付套餐能导入Clash吗？→资料明确第三方客户端仅限一次性订阅，不应把月付档写成兼容。
- **#14 [二猫云](/brands/ermaoyun/)**：定制客户端；具体通用订阅范围未明确；协议/线路：IEPL, VLESS；档案问答：二猫云：20元月付多少GB？→白猫套餐130GB/月。
- **#15 [Roxi](/brands/roxi/)**：VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出；协议/线路：IEPL；档案问答：Roxi：VIP与SVIP差别是什么？→VIP 300GB/月、3台、500M标称；SVIP 800GB/月、5台、1000M标称且资料列住宅家宽权益。
- **#16 [小明 Cloud](/brands/xiaoming-cloud/)**：资料列Clash、Shadowrocket第三方订阅；协议/线路：VLESS；档案问答：小明 Cloud：20元600GB每月重置吗？→不，原表365天总额度600GB。
- **#17 [无忧链接](/brands/worryfree/)**：详细正文为专属客户端；旧汇总第三方订阅说法不同；协议/线路：直连；档案问答：无忧链接：MINI年付折合多少？→79÷12约6.58元/月，40GB/月。
- **#18 [Firefly](/brands/firefly/)**：正文注明专属客户端且无订阅；其他宣传称不限客户端，需核对；协议/线路：IPLC, VLESS；档案问答：Firefly：8元是实际月付吗？→96元年付折合8元/月；原文括号的按月购买与价表不符，按年付处理。


## 七、macOS 平台其余活跃收录品牌（#19–#31）订阅支持与系统安全细则

- **#20 [灵猫网络](/brands/civetnet/)**：专属客户端登录，不提供订阅链接；协议/线路：见档案；关键提示：旧19元月付与详表25元不同；lmao888/lingmao优惠候选。
- **#21 [一翻云](/brands/yifanyun/)**：具体订阅格式及客户端清单未给出；品牌称不限设备；协议/线路：IEPL, VLESS, Shadowsocks, Hysteria 2；关键提示：1FLYYUN九折适用范围未详；0丢包及2Gbps属宣传。
- **#22 [SOGO云](/brands/sogoyun/)**：自研客户端，资料列四大系统及主流软路由；正文注明不提供订阅；协议/线路：IEPL, BGP, VLESS；关键提示：SOGO10000与sss777为候选；路由器具体支持未知。
- **#23 [可信云](/brands/kexinyun/)**：资料列第三方客户端支持，软件名单与自研情况未给；协议/线路：IEPL, VLESS；关键提示：kkk333规则未详；AI与流媒体明确缺统一实测。
- **#24 [闪跃](/brands/flashleap/)**：专属客户端登录，不提供订阅链接；协议/线路：IPLC；关键提示：shanyue八折仅适用四档月付命名产品，年付不适用；晚高峰宣传非实测。
- **#25 [全球云](/brands/globalcloud/)**：专属客户端，无订阅链接；协议/线路：IEPL, IPLC, BGP, 中转, Shadowsocks, Trojan；关键提示：qq88/qqy7777候选；2Gbps+为资料规格；协议不代表订阅。
- **#26 [闪电鼠](/brands/shandianshu/)**：自研客户端与第三方订阅；具体软件未知；协议/线路：IEPL, VLESS；关键提示：sd88、季付及以上7折；无完整价格与实测。
- **#27 [云界线](/brands/yunjiexian/)**：自研客户端及第三方订阅，具体软件未知；协议/线路：IEPL, VLESS；关键提示：yjx888及季付以上7折；两个入口保留原格式，不自行选为有效。
- **#28 [榴莲云](/brands/liulianyun/)**：自研客户端及第三方订阅资料，具体软件未给；协议/线路：IEPL；关键提示：ll88及季付以上7折；不借用其他品牌VLESS资料。
- **#29 [神行加速](/brands/shenxing/)**：自研客户端与第三方订阅，具体软件未知；协议/线路：IEPL, VLESS；关键提示：xs0077、新客7折条件未明；不得把折合14元当月付。
- **#30 [环球梯](/brands/huanqiuti/)**：自研客户端及第三方订阅，具体软件未知；协议/线路：IEPL, VLESS；关键提示：HQ66及季付以上7折；原链接不带Hash，需原样保留。
- **#31 [梯子云](/brands/tiziyun/)**：全平台自研客户端与通用订阅，具体软件格式仍待核对；协议/线路：IEPL, VLESS；关键提示：tiziyun规则未知；带宽与冗余不是用户测速。

### 7.1 macOS 苹果电脑多网络场景与终端开发者进阶排查

经常带着 MacBook 在办公室 Wi-Fi、家庭宽带与手机热点之间切换的开发者，建议注意三项细节：第一，不同 Wi-Fi 环境下如果系统网络接口名称从 `Wi-Fi` 变为外接扩展坞的有线 `USB 10/100/1000 LAN`，纯系统代理模式需要对新接口重新激活，而开启增强 TUN 模式后可以自动跨物理网卡无缝接管；第二，使用 `ssh` 连接海外服务器或拉取私有 Git 仓库时，尽量不要把高并发大流量传输与敏感鉴权长期绑定在不稳定的免费节点上；第三，退出客户端软件时优先采用菜单栏规范退出，确保 macOS 系统网络配置里的代理勾选被正常清理。








<!-- ENRICHED_AKGI_10K_V1 -->

## 八、macOS 平台兼容客户端全量档案与系统安全排查问答

macOS 环境下涉及系统扩展权限（Network Extension）、Apple Silicon 原生架构与增强模式（Enhanced Mode）DNS 接管，下表列出全库对应客户端的核查要点。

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

## 常见问题解答

### macOS 平台上目前有哪些活跃维护且开源或主流的代理客户端？

依据本站客户端知识库统计，macOS 平台共收录了 11 款软件档案，包括 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Hiddify App、Karing、Clash Mi、Mihomo Party、Clash Party、Surge Mac、SFM、sing-box for macOS、v2rayA。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。

### 为什么在 macOS 上安装完客户端后，仍然无法直接访问海外网页？

客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。

### 怎么确认某款 macOS 客户端是否兼容我准备购买的机场？

先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。

### 如果 macOS 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？

在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。

### 在 macOS 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？

大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。

### macOS 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？

现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。

### 在 macOS 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？

第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。

### 为什么同一款软件在 macOS 上的下载列表里有好几个不同后缀的安装包？

不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。

### macOS 客户端软件本身的费用和机场订阅费是一起算的吗？

Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。

### 如果 macOS 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？

迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。

