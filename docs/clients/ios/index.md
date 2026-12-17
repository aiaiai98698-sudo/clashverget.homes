---
title: "iOS / iPadOS 苹果客户端与小火箭/Stash/Surge 选购指南"
seoTitle: "iOS / iPadOS 苹果客户端与小火箭/Stash/Surge 选购指南｜clash订阅台"
description: "万字级苹果 iPhone/iPad 代理客户端指南：全面解析 Shadowrocket、Stash、Quantumult X、Surge 5、Hiddify 与 Karing 的付费授权差异、App Store 外区账号安全与分流策略。"
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "iOS / iPadOS"
    url: /clients/ios/
faq:
  - q: "iOS / iPadOS 平台上目前有哪些活跃维护且开源或主流的代理客户端？"
    a: "依据本站客户端知识库统计，iOS / iPadOS 平台共收录了 11 款软件档案，包括 Hiddify、Hiddify App、Karing、Clash Mi、Shadowrocket、小火箭、Stash、Quantumult X、圈X、圈 X、Surge 5、Surge iOS、SFI、sing-box（SFI）、Streisand、Potatso、OneClick。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。"
  - q: "为什么在 iOS / iPadOS 上安装完客户端后，仍然无法直接访问海外网页？"
    a: "客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。"
  - q: "怎么确认某款 iOS / iPadOS 客户端是否兼容我准备购买的机场？"
    a: "先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。"
  - q: "如果 iOS / iPadOS 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？"
    a: "在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。"
  - q: "在 iOS / iPadOS 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？"
    a: "大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。"
  - q: "iOS / iPadOS 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？"
    a: "现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。"
  - q: "在 iOS / iPadOS 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？"
    a: "第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。"
  - q: "为什么同一款软件在 iOS / iPadOS 上的下载列表里有好几个不同后缀的安装包？"
    a: "不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。"
  - q: "iOS / iPadOS 客户端软件本身的费用和机场订阅费是一起算的吗？"
    a: "Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。"
  - q: "如果 iOS / iPadOS 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？"
    a: "迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。"
---

# iOS / iPadOS 平台代理客户端大全与配置实战指南（共 11 款）

<TopicBriefCard
  kicker="iOS / iPadOS 平台客户端专题｜万字级实操手册"
  summary="受 App Store 地区上架与付费授权规则约束，部分应用为一次性买断或内购。 本专题汇集适用于 iOS / iPadOS 设备的 11 款官方入口软件，详述架构与系统权限差异、防踩坑部署步骤及可兼容的机场品牌列表。"
  audience="正在为 iOS / iPadOS 设备寻找安全干净客户端、解决权限报错或准备迁移更新老旧软件的消费者。"
  boundary="所有客户端软件本身均不含节点服务；切勿从非官方网盘下载整合破解包，安装前请自行核验发布者签名或官方商店条目。"
  :anchors="[
    { label: '系统架构与权限详解', href: '#一、answer-first-ios-ipados-平台核心架构与防踩坑部署指南' },
    { label: '平台专属软件实时检索', href: '#二、ios-ipados-平台已收录-11-款客户端交互检索' },
    { label: '逐软件深度档案与答疑', href: '#三、ios-ipados-平台-11-款软件逐一详情与实操问答' },
    { label: '适配通用订阅的机场池', href: '#四、可导入通用订阅的活跃机场参考清单' },
    { label: '10组平台常见问答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：iOS / iPadOS 平台核心架构与防踩坑部署指南


### 1.1 iOS App Store 地区政策与软件付费结构现实

在苹果 iOS / iPadOS 生态中，所有代理软件均运行在苹果严格沙盒化的 `NEPacketTunnelProvider` 网络扩展框架下，与安卓/Windows 有本质区别：
1. **软件与订阅完全分离收费**：中国大陆区 App Store 不上架此类应用，用户必须拥有合规的海外地区（如美区、港区、台区、日区）Apple ID 才能在官方商店下载。更重要的是，**购买机场订阅服务通常不包含 iOS 客户端软件本身的买断或订阅费**，请提前将这部分预算计入 [软件与订阅总成本计算器](/tools/)。
2. **主流收费模式分层（以官方 App Store 当期页面为准）**：
   - **一次性买断型**：例如 [Shadowrocket](/clients/shadowrocket/)（俗称“小火箭”）、[Quantumult X](/clients/quantumult-x/)（圈X）、[Stash](/clients/stash/)（注：部分软件在商店可能提供基础买断或附加扩展内购，以商店实际说明为准）。
   - **高阶专业订阅/多设备授权型**：例如 [Surge 5](/clients/surge-ios/) 提供免费基础版测试与高价 Pro 功能授权升级，主要面向具备高阶脚本抓包与深层网络调优需求的专业人士。
   - **开源/跨平台免费入口**：例如 [Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[sing-box for iOS](/clients/sing-box-ios/)、[Streisand](/clients/streisand/) 与 [OneClick](/clients/oneclick/)，下载前务必核对开发者署名与当前版本支持的协议列表。

### 1.2 极度重要的 Apple ID 安全警告（防止被远程锁机）

新手在搜索如何下载小火箭时，最危险的行为是在社交媒体或电商平台租借/购买所谓“共享已购 Apple ID”并**直接从手机 `设置` 最顶部的 iCloud 账户入口登录**！一旦对方修改密码或开启“查找我的 iPhone 丢失模式”，您的整部手机将立刻变砖被勒索解锁。
- **正确安全操作规范**：优先自行注册属于自己的海外区 Apple ID 并绑定合规礼品卡充值购买软件；如确有他人合法授权共享，**只允许打开 `App Store` 商店应用右上角头像处退出媒体商店账号登录下载**，绝对不可在系统主 `设置` 登录 iCloud，下载完成后立刻切回本人账号（注意日后 App 更新需要用原购买 ID 验证）。

### 1.3 Shadowrocket vs Stash：普通用户与 Clash 生态用户怎么选？

- **如果您追求省电、轻量、通吃各种小众协议**：首选 **Shadowrocket**。它内存占用极低（苹果对网络扩展进程的内存上限卡死在 50MB 左右，超过即被系统杀掉断网），且几乎支持市场上所有协议（SS/VLESS/Trojan/Hysteria 2 等）。日常把“全局路由”设为 `配置（Config）` 而不是 `代理（Proxy）`，配合精简分流规则即可非常省电省流。
- **如果您电脑端重度使用 Clash Verge Rev 且想 100% 复用 YAML**：可以考虑 **Stash**。Stash 原生支持 Clash 规则语法与代理组设计，但加载过于庞大的十几万条规则列表时同样受制于 iOS 50MB 内存红线，务必精简 Rule-Set 规则体积。



<details class="j-appendix">
<summary>展开查看：iPhone 端“小火箭”与“Stash”日常省流省电五项关键设置</summary>

1. **检查 Shadowrocket 全局路由模式**：务必保持在 **“配置（Config）”** 模式，切勿停留在“代理（Proxy）”全局模式下刷国内微博或抖音，否则网速慢且流量翻倍烧光。
2. **开启“按需连接（Connect On Demand）”**：设置当离开特定家庭路由器 Wi-Fi 或切换至蜂窝网络时自动触发重连，提升切换基站后的恢复速度，但注意如果不习惯全天挂代理应关闭该项以免后台耗电。
3. **订阅更新设置**：在 `设置 → 订阅` 中开启“打开时更新”，把“自动后台更新”关闭或设长间隔，避免 iOS 后台唤醒频繁拉取失败弹窗。
4. **控制分流规则库体积**：iOS Network Extension 有极其严格的约 50MB 内存上限（Memory Limit）。一旦加载过大的去广告或全量域名规则集，系统会无声杀死代理隧道进程造成“突然断网需要手动重连”。
5. **苹果自带“无线局域网助理”与“专用代理”排查**：iCloud+ 用户记得在当前网络详情中关闭“限制 IP 地址跟踪”，防止苹果原生加密通道与本地分流规则冲突。

</details>


---

## 二、iOS / iPadOS 平台已收录 11 款客户端交互检索

<ClientCatalogView platform-filter="ios" />

| 客户端 | 关联核心/研究方向 | 完整系统支持范围 | 官方项目入口 |
|---|---|---|---|
| [Hiddify、Hiddify App](/clients/hiddify/) | Xray / sing-box | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | sing-box | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/KaringX/karing](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Mihomo (Clash.Meta) | Windows、Android、iOS/iPadOS、macOS、Linux | [https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi) |
| [Shadowrocket、小火箭](/clients/shadowrocket/) | Apple设备规则代理、订阅及购买条件 | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | [https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| [Stash](/clients/stash/) | Clash风格规则、策略组与覆写 | iOS/iPadOS（原资料）；Apple TV等以商店为准 | [https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) |
| [Quantumult X、圈X、圈 X](/clients/quantumult-x/) | 规则、请求重写、脚本与DNS | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | [https://apps.apple.com/us/app/quantumult-x/id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620) |
| [Surge 5、Surge iOS](/clients/surge-ios/) | 移动端网络诊断、规则与授权 | iOS/iPadOS | [https://apps.apple.com/us/app/surge-5/id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678) |
| [SFI、sing-box（SFI）](/clients/sing-box-ios/) | Apple官方客户端、配置及分发状态 | iOS/iPadOS | [https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/) |
| [Streisand](/clients/streisand/) | 多协议节点及Apple端版本条件 | iOS/iPadOS | [https://apps.apple.com/us/app/streisand/id6450534064](https://apps.apple.com/us/app/streisand/id6450534064) |
| [Potatso](/clients/potatso/) | Mihomo (Clash.Meta) | iOS/iPadOS（原资料） | [https://apps.apple.com/us/app/potatso/id1239860606](https://apps.apple.com/us/app/potatso/id1239860606) |
| [OneClick](/clients/oneclick/) | 轻量客户端与软件身份辨别 | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | [https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197) |

---

## 三、iOS / iPadOS 平台 11 款软件逐一详情与实操问答

### [Hiddify、Hiddify App](/clients/hiddify/)｜iOS / iPadOS 端使用档案

- **核心定位**：Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。 专题研究方向：Hiddify安装前检查；跨平台多协议及配置导入专题；Hiddify与Karing区别；Hiddify连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜自动选择节点是否保证最快？**：不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。
- **实操答疑｜Hiddify官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Hiddify能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Karing](/clients/karing/)｜iOS / iPadOS 端使用档案

- **核心定位**：Karing是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多订阅、路由规则与sing-box生态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- **关联内核与官方源**：内核 `sing-box` ｜ 官方项目入口：[https://github.com/KaringX/karing](https://github.com/KaringX/karing)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。 专题研究方向：Karing安装前检查；多订阅、路由规则与sing-box生态专题；Karing与Hiddify区别；Karing连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜支持Clash规则是否意味着所有Clash YAML都能直接使用？**：不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。
- **实操答疑｜Karing官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/karing。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Karing能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Clash Mi](/clients/clash-mi/)｜iOS / iPadOS 端使用档案

- **核心定位**：Clash Mi是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台Mihomo与YAML配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。 专题研究方向：Clash Mi安装前检查；跨平台Mihomo与YAML配置专题；Clash Mi与Karing区别；Clash Mi连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Clash Mi和Karing是同一个软件吗？**：不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。
- **实操答疑｜Clash Mi官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/clashmi。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Mi能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Shadowrocket、小火箭](/clients/shadowrocket/)｜iOS / iPadOS 端使用档案

- **核心定位**：Shadowrocket是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究Apple设备规则代理、订阅及购买条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；软件是网络工具，不附送机场服务或节点。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/shadowrocket/id932747118](https://apps.apple.com/us/app/shadowrocket/id932747118)（核对日期：2026-12-09）
- **功能事实与迁移提示**：App Store产品页已核对；软件是网络工具，不附送机场服务或节点。 专题研究方向：Shadowrocket安装前检查；Apple设备规则代理、订阅及购买条件专题；Shadowrocket与Stash区别；Shadowrocket连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜购买小火箭后还需要购买机场吗？**：如果没有已有的兼容网络服务或服务器配置，仍需要另行取得合法可用的服务；软件购买与服务订阅不是同一费用。
- **实操答疑｜Shadowrocket官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/shadowrocket/id932747118。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Shadowrocket能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Shadowrocket当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Stash](/clients/stash/)｜iOS / iPadOS 端使用档案

- **核心定位**：Stash是面向iOS/iPadOS（原资料）；Apple TV等以商店为准的网络配置与连接管理软件档案。本文重点研究Clash风格规则、策略组与覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349)（核对日期：2026-12-09）
- **功能事实与迁移提示**：App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。 专题研究方向：Stash安装前检查；Clash风格规则、策略组与覆写专题；Stash与Shadowrocket区别；Stash连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Stash支持Clash配置是否代表完全兼容Mihomo？**：不能如此推断。配置字段、策略组、覆写和协议实现存在版本差异，须核对文档与实际配置。
- **实操答疑｜Stash官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Stash能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Stash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Quantumult X、圈X、圈 X](/clients/quantumult-x/)｜iOS / iPadOS 端使用档案

- **核心定位**：Quantumult X是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究规则、请求重写、脚本与DNS，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录高级规则、重写、脚本功能。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/quantumult-x/id1443988620](https://apps.apple.com/us/app/quantumult-x/id1443988620)（核对日期：2026-12-09）
- **功能事实与迁移提示**：App Store产品页已核对；原资料记录高级规则、重写、脚本功能。 专题研究方向：Quantumult X安装前检查；规则、请求重写、脚本与DNS专题；Quantumult X与Stash区别；Quantumult X连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Quantumult X能直接使用所有Clash订阅吗？**：不保证。应区分专用配置格式、节点订阅及规则资源，第三方脚本或证书须审慎审核。
- **实操答疑｜Quantumult X官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/quantumult-x/id1443988620。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Quantumult X能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Quantumult X当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Surge 5、Surge iOS](/clients/surge-ios/)｜iOS / iPadOS 端使用档案

- **核心定位**：Surge 5是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究移动端网络诊断、规则与授权，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/surge-5/id1442620678](https://apps.apple.com/us/app/surge-5/id1442620678)（核对日期：2026-12-09）
- **功能事实与迁移提示**：App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。 专题研究方向：Surge 5安装前检查；移动端网络诊断、规则与授权专题；Surge 5与Quantumult X区别；Surge 5连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜购买iOS版本是否自动获得Mac授权？**：不能假定。不同平台及授权类型可能具有不同购买条件，以官方授权说明为准。
- **实操答疑｜Surge 5官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/surge-5/id1442620678。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Surge 5能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Surge 5当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [SFI、sing-box（SFI）](/clients/sing-box-ios/)｜iOS / iPadOS 端使用档案

- **核心定位**：sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://sing-box.sagernet.org/clients/apple/](https://sing-box.sagernet.org/clients/apple/)（核对日期：2026-12-09）
- **功能事实与迁移提示**：官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。 专题研究方向：sing-box for iOS安装前检查；Apple官方客户端、配置及分发状态专题；sing-box for iOS与Hiddify区别；sing-box for iOS连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜找不到旧名称的sing-box应用怎么办？**：先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。
- **实操答疑｜sing-box for iOS官方下载入口在哪里？**：本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜sing-box for iOS能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Streisand](/clients/streisand/)｜iOS / iPadOS 端使用档案

- **核心定位**：Streisand是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究多协议节点及Apple端版本条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/streisand/id6450534064](https://apps.apple.com/us/app/streisand/id6450534064)（核对日期：2026-12-09）
- **功能事实与迁移提示**：App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。 专题研究方向：Streisand安装前检查；多协议节点及Apple端版本条件专题；Streisand与Shadowrocket区别；Streisand连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜是否支持所有Hysteria版本？**：不能只凭协议家族名称确认。Hysteria与Hysteria 2以及传输参数应按当前版本逐项核对。
- **实操答疑｜Streisand官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/streisand/id6450534064。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Streisand能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Streisand当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Potatso](/clients/potatso/)｜iOS / iPadOS 端使用档案

- **核心定位**：Potatso是面向iOS/iPadOS（原资料）的网络配置与连接管理软件档案。本文重点研究协议兼容、产品变化及软件付费，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://apps.apple.com/us/app/potatso/id1239860606](https://apps.apple.com/us/app/potatso/id1239860606)（核对日期：2026-12-09）
- **功能事实与迁移提示**：本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。 专题研究方向：Potatso安装前检查；协议兼容、产品变化及软件付费专题；Potatso与Shadowrocket区别；Potatso连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Potatso还是只支持旧版Shadowsocks吗？**：不是可靠的当前概括。当前商店说明已涉及Mihomo兼容，具体协议与收费规则应按版本及地区重新核对。
- **实操答疑｜Potatso官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/potatso/id1239860606。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Potatso能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Potatso当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [OneClick](/clients/oneclick/)｜iOS / iPadOS 端使用档案

- **核心定位**：OneClick是面向iOS/iPadOS（原资料）；其他Apple设备以商店为准的网络配置与连接管理软件档案。本文重点研究轻量客户端与软件身份辨别，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197)（核对日期：2026-12-09）
- **功能事实与迁移提示**：商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。 专题研究方向：OneClick安装前检查；轻量客户端与软件身份辨别专题；OneClick与Streisand区别；OneClick连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜OneClick是否代表所有同名应用都兼容？**：不是。必须根据App Store产品ID及开发者身份确定软件，不能按同名搜索结果随意下载安装。
- **实操答疑｜OneClick官方下载入口在哪里？**：本次核对的项目或产品页为https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜OneClick能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OneClick当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。


---

## 四、可导入通用订阅的活跃机场参考清单

装好 iOS / iPadOS 客户端后，您可以直接结合下方实时兼容查询工具及资料明确支持第三方通用订阅的品牌池挑选服务（商业推荐与客观筛选详见 [34 家机场数据库](/airports/)）：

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
| [Clash Verge Rev](/clients/clash-verge-rev/) | Windows、macOS、Linux | Mihomo、Clash YAML、系统代理与TUN |
| [v2rayN](/clients/v2rayn/) | Windows、macOS、Linux | 多核心、节点管理与配置格式 |
| [FlClash](/clients/flclash/) | Windows、Android、macOS、Linux | 跨平台规则管理与Clash配置 |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows、macOS、Linux | 桌面配置增强、内核与迁移 |
| [Mihomo Party、Clash Party](/clients/clash-party/) | Windows（原资料）；macOS、Linux安装包需按发行版核对 | 项目更名、配置迁移及覆写 |
| [v2rayNG](/clients/v2rayng/) | Android | Android节点管理、Xray与v2fly |
| [Clash Meta for Android、CMFA](/clients/clash-meta-for-android/) | Android | Android规则配置、VPN权限及订阅 |
| [NekoBox for Android、NekoBox](/clients/nekobox-android/) | Android | 历史客户端、维护归档及迁移 |

---


## 五、iPhone / iPad 网络扩展（NEPacketTunnelProvider）内存红线与高阶防断连指引

1. **理解苹果 iOS 严苛的 50MB 内存红线**：苹果系统对 VPN/代理扩展后台进程实施硬性内存封顶（约 50MB 左右）。一旦用户在 Shadowrocket 或 Stash 里导入了包含十多万条广告屏蔽正则和全量域名的超大型规则配置，扩展进程的内存瞬间就会冲破上限被系统直接静默杀掉，表现为“顶部 VPN 图标突然消失、过一会儿才重新连上”。因此 iOS 端配置原则永远是**精简规则集、少用庞大正则、优先使用轻量 GEOIP/GEOSITE 规则**。
2. **Apple TV (tvOS) 大屏流媒体接入方案差异**：Shadowrocket、Stash 与 Quantumult X 的部分新版已支持 Apple TV（tvOS），但跨端是否需要单独内购、哪些硬件型号支持以 App Store 当期商品详情页为准；如果您家中已部署了 OpenWrt 软路由或支持局域网网关转发的桌面 Mac，Apple TV 也可以直接将网关指向局域网代理设备实现免装软件接入。
3. **iPhone 更新订阅报错 `NSURLErrorDomain` 或证书异常**：多因当前正处于代理连接状态且节点已失效导致自举更新失败，或者本地手机时间未设为自动。关闭小火箭开关、打开 Wi-Fi 确认能访问常规国内网页后再点更新，若仍报证书错误则需登录官网获取最新订阅地址。

## 六、iOS 端与 18 家主流收录机场订阅适配备忘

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


## 七、iOS / iPadOS 平台其余活跃收录品牌（#19–#31）订阅支持与使用细则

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

### 7.1 iPhone 后台切换、蜂窝低数据模式与苹果商店更新管理

在使用 iPhone 和 iPad 接入代理订阅时，两项苹果系统设置常被忽视：第一，在 `设置 → 蜂窝网络 → 蜂窝数据选项` 中如果开启了“低数据模式”，系统会限制部分后台刷新与预加载，可能导致 Shadowrocket 或 Stash 切换回前台时连接建立偏慢；第二，由于跨区购买的应用在后续版本更新时仍然需要验证原购买 Apple ID，建议关闭系统“自动更新 App”里的跨区软件，需要升级新版核心特性（如新协议支持）时再安全切入商店媒体账号手动更新并立即退回本人主账号。


## 常见问题解答

### iOS / iPadOS 平台上目前有哪些活跃维护且开源或主流的代理客户端？

依据本站客户端知识库统计，iOS / iPadOS 平台共收录了 11 款软件档案，包括 Hiddify、Hiddify App、Karing、Clash Mi、Shadowrocket、小火箭、Stash、Quantumult X、圈X、圈 X、Surge 5、Surge iOS、SFI、sing-box（SFI）、Streisand、Potatso、OneClick。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。

### 为什么在 iOS / iPadOS 上安装完客户端后，仍然无法直接访问海外网页？

客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。

### 怎么确认某款 iOS / iPadOS 客户端是否兼容我准备购买的机场？

先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。

### 如果 iOS / iPadOS 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？

在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。

### 在 iOS / iPadOS 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？

大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。

### iOS / iPadOS 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？

现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。

### 在 iOS / iPadOS 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？

第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。

### 为什么同一款软件在 iOS / iPadOS 上的下载列表里有好几个不同后缀的安装包？

不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。

### iOS / iPadOS 客户端软件本身的费用和机场订阅费是一起算的吗？

Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。

### 如果 iOS / iPadOS 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？

迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。

