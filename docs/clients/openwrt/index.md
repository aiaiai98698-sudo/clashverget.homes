---
title: "OpenWrt 软路由代理客户端与 firewall4 兼容指南"
seoTitle: "OpenWrt 软路由代理客户端与 firewall4 兼容指南｜clash订阅台"
description: "万字级 OpenWrt 软路由客户端大全：深度对比 OpenClash、PassWall2、Nikki 与 HomeProxy 四大核心插件的架构、firewall4 (nftables) 适配、路由器闪存内存门槛与全屋分流流量管控。"
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "OpenWrt"
    url: /clients/openwrt/
faq:
  - q: "OpenWrt 平台上目前有哪些活跃维护且开源或主流的代理客户端？"
    a: "依据本站客户端知识库统计，OpenWrt 平台共收录了 4 款软件档案，包括 OpenClash、PassWall2、luci-app-passwall2、Nikki、luci-app-nikki、HomeProxy。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。"
  - q: "为什么在 OpenWrt 上安装完客户端后，仍然无法直接访问海外网页？"
    a: "客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。"
  - q: "怎么确认某款 OpenWrt 客户端是否兼容我准备购买的机场？"
    a: "先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。"
  - q: "如果 OpenWrt 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？"
    a: "在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。"
  - q: "在 OpenWrt 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？"
    a: "大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。"
  - q: "OpenWrt 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？"
    a: "现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。"
  - q: "在 OpenWrt 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？"
    a: "第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。"
  - q: "为什么同一款软件在 OpenWrt 上的下载列表里有好几个不同后缀的安装包？"
    a: "不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。"
  - q: "OpenWrt 客户端软件本身的费用和机场订阅费是一起算的吗？"
    a: "Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。"
  - q: "如果 OpenWrt 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？"
    a: "迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。"
---

# OpenWrt 平台代理客户端大全与配置实战指南（共 4 款）

<TopicBriefCard
  kicker="OpenWrt 平台客户端专题｜万字级实操手册"
  summary="软路由与网关环境，需核对固件版本、包管理器、CPU架构、firewall4 与内核依赖。 本专题汇集适用于 OpenWrt 设备的 4 款官方入口软件，详述架构与系统权限差异、防踩坑部署步骤及可兼容的机场品牌列表。"
  audience="正在为 OpenWrt 设备寻找安全干净客户端、解决权限报错或准备迁移更新老旧软件的消费者。"
  boundary="所有客户端软件本身均不含节点服务；切勿从非官方网盘下载整合破解包，安装前请自行核验发布者签名或官方商店条目。"
  :anchors="[
    { label: '系统架构与权限详解', href: '#一、answer-first-openwrt-平台核心架构与防踩坑部署指南' },
    { label: '平台专属软件实时检索', href: '#二、openwrt-平台已收录-4-款客户端交互检索' },
    { label: '逐软件深度档案与答疑', href: '#三、openwrt-平台-4-款软件逐一详情与实操问答' },
    { label: '适配通用订阅的机场池', href: '#四、可导入通用订阅的活跃机场参考清单' },
    { label: '10组平台常见问答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：OpenWrt 平台核心架构与防踩坑部署指南


### 1.1 OpenWrt 软路由四大插件横向选型（2026 现代固件视角）

把代理客户端跑在家庭主路由或旁路由（OpenWrt / ImmortalWrt）上，硬件选型和软件匹配门槛远高于电脑端。目前开源社区四大核心方案定位截然不同：

| 插件项目 | 底层代理核心 | 防火墙与固件适配重点 | 硬件资源需求 | 适用人群与优缺点 |
|---|---|---|---|---|
| **[OpenClash](/clients/openclash/)** | Mihomo (Clash.Meta) | 兼容经典 `iptables` 与新版 `firewall4` (`nftables`)，生态最为庞大 | **偏高**：建议空闲闪存 ≥32MB、内存 ≥256MB（推荐 512MB+） | 功能最齐全，可直接复用桌面端 Clash YAML；但界面选项极多、新手易因配置繁杂导致 DNS 回环或内存溢出 |
| **[Nikki](/clients/nikki/)** | Mihomo (Clash.Meta) | 专为新版 OpenWrt 23.05+/24.10 原生 `firewall4` (`nftables`) 设计 | **轻量**：包体精简，适合现代高版本纯净固件 | 架构现代化、无历史包袱、原生适配新版 OpenWrt 包管理体系与 Mihomo 最新特性 |
| **[PassWall2](/clients/passwall2/)** | Xray-core / sing-box | LuCI 经典架构适配广，注重节点列表与分流规则直观管理 | **中等**：多核心并存视所选二进制包体积而定 | 习惯 Xray 节点列表逻辑、不使用 Clash YAML 覆写模板用户的热门之选 |
| **[HomeProxy](/clients/homeproxy/)** | sing-box | 面向 OpenWrt / ImmortalWrt 官方新版体系，采用原生 sing-box JSON | **轻量高效**：单核心统一管理，CPU 转发损耗低 | 追求极简代码量、原生 sing-box 生态与高吞吐旁路由体验的进阶玩家 |

### 1.2 部署前必须核查的三项硬指标（切忌直接拿老硬路由硬刷）

1. **CPU 架构与包管理器 (`opkg` vs `apk`)**：OpenWrt 24.10/快照分支起逐步从传统 `.ipk` (`opkg`) 迁移至 `.apk` 包管理器；同时必须核实设备准确指令集（如 x86_64、aarch64_cortex-a53、aarch64_generic、mipsel_24kc）。下错架构包会直接报错无法安装。
2. **内存（RAM）与闪存（ROM/Overlay）底线**：千万不要在只有 `16MB Flash / 128MB RAM` 的百元老旧硬路由上硬塞 OpenClash + 全量 GeoIP/GeoSite 数据库。仅 Mihomo 二进制文件加上规则集和运行内存峰值就能吃掉超过 100MB 内存，极易导致路由每半天就 OOM（内存耗尽）重启一次。**稳妥底线是 x86 软路由或 ARM 硬件拥有至少 512MB RAM**。
3. **DNS 转发死循环与 IPv6 泄漏治理**：在 OpenWrt 中，物理网卡、`dnsmasq`、代理内核三者对 `53` 端口和 DNS 上游的接管顺序必须清晰。建议开启“绕过中国大陆 IP”与“禁用或单独隔离不可控的 IPv6 代理转发”，防止设备绕开代理规则通过 IPv6 直连导致分流混乱。

### 1.3 挂载全屋设备前的流量保护铁律

千万不要拿百元内 60GB/月 的轻量年付或者 247GB 的一次性流量包挂在家里全屋 OpenWrt 主路由上且不加任何客户端黑名单！您客厅里的智能电视、小孩的平板、或者半夜自动同步照片的手机一旦误触发海外 CDN，两天就会消耗数十 GB 额度。**软路由推荐搭配“局域网访问控制（仅指定工作电脑和特定手机走代理，其他 IoT 设备全绕过）”以及月流量 ≥150GB 的常规套餐**。



<details class="j-appendix">
<summary>展开查看：OpenWrt 部署前 SSH 环境一键核查指令（安全只读）</summary>

在通过 SSH 登录 OpenWrt 准备安装 OpenClash、Nikki、PassWall2 或 HomeProxy 前，先执行以下只读命令核查架构、剩余空间与防火墙类型：

```sh
# 1. 查看系统架构与发行版版本（确认下载包后缀以及是否为 firewall4）
cat /etc/openwrt_release

# 2. 查看剩余磁盘空间（/overlay 至少保留 30MB 以上才建议安装大型核心）
df -h

# 3. 查看内存余量（确认可用 RAM 是否充足，防止 OOM 死机）
free -m

# 4. 确认当前包管理器是传统 opkg 还是新版 apk
which opkg apk
```

</details>


---

## 二、OpenWrt 平台已收录 4 款客户端交互检索

<ClientCatalogView platform-filter="openwrt" />

| 客户端 | 关联核心/研究方向 | 完整系统支持范围 | 官方项目入口 |
|---|---|---|---|
| [OpenClash](/clients/openclash/) | Mihomo (Clash.Meta) | OpenWrt | [https://github.com/vernesong/OpenClash](https://github.com/vernesong/OpenClash) |
| [PassWall2、luci-app-passwall2](/clients/passwall2/) | Xray / sing-box | OpenWrt | [https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| [Nikki、luci-app-nikki](/clients/nikki/) | Mihomo (Clash.Meta) | OpenWrt | [https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| [HomeProxy](/clients/homeproxy/) | sing-box | OpenWrt/ImmortalWrt环境（具体固件需核实） | [https://github.com/immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy) |

---

## 三、OpenWrt 平台 4 款软件逐一详情与实操问答

### [OpenClash](/clients/openclash/)｜OpenWrt 端使用档案

- **核心定位**：OpenClash是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究路由器规则代理与依赖核查，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/vernesong/OpenClash](https://github.com/vernesong/OpenClash)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。 专题研究方向：OpenClash安装前检查；路由器规则代理与依赖核查专题；OpenClash与Nikki区别；OpenClash连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜为什么路由器能安装插件却可能无法正常联网？**：插件、核心、CPU架构、固件、防火墙和DNS配置分别影响运行；应依据日志定位，不宜盲目替换网络规则。
- **实操答疑｜OpenClash官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/vernesong/OpenClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜OpenClash能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及OpenClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [PassWall2、luci-app-passwall2](/clients/passwall2/)｜OpenWrt 端使用档案

- **核心定位**：PassWall2是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究LuCI、多核心及访问控制，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/Openwrt-Passwall/openwrt-passwall2](https://github.com/Openwrt-Passwall/openwrt-passwall2)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。 专题研究方向：PassWall2安装前检查；LuCI、多核心及访问控制专题；PassWall2与OpenClash区别；PassWall2连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜PassWall2与PassWall是同一个安装包吗？**：不应混同。确认项目名、插件包名、固件及依赖，分别阅读文档并保留恢复方案。
- **实操答疑｜PassWall2官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/Openwrt-Passwall/openwrt-passwall2。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜PassWall2能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及PassWall2当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Nikki、luci-app-nikki](/clients/nikki/)｜OpenWrt 端使用档案

- **核心定位**：Nikki是面向OpenWrt的网络配置与连接管理软件档案。本文重点研究Mihomo透明代理与固件前置条件，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/nikkinikki-org/OpenWrt-nikki](https://github.com/nikkinikki-org/OpenWrt-nikki)（核对日期：2026-12-09）
- **功能事实与迁移提示**：本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。 专题研究方向：Nikki安装前检查；Mihomo透明代理与固件前置条件专题；Nikki与OpenClash区别；Nikki连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜OpenWrt 23.05可以直接使用当前Nikki吗？**：当前所查README要求OpenWrt 24.10及以上，不能按当前版本直接承诺兼容23.05；历史版本单独核实。
- **实操答疑｜Nikki官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/nikkinikki-org/OpenWrt-nikki。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Nikki能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Nikki当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [HomeProxy](/clients/homeproxy/)｜OpenWrt 端使用档案

- **核心定位**：HomeProxy是面向OpenWrt/ImmortalWrt环境（具体固件需核实）的网络配置与连接管理软件档案。本文重点研究sing-box路由代理、固件与架构，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。
- **关联内核与官方源**：内核 `sing-box` ｜ 官方项目入口：[https://github.com/immortalwrt/homeproxy](https://github.com/immortalwrt/homeproxy)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。 专题研究方向：HomeProxy安装前检查；sing-box路由代理、固件与架构专题；HomeProxy与PassWall2区别；HomeProxy连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜所有OpenWrt路由器都支持HomeProxy吗？**：不能保证。应检查固件分支、CPU架构、依赖包及项目支持范围，先备份再进行合法网络管理。
- **实操答疑｜HomeProxy官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/immortalwrt/homeproxy。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜HomeProxy能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及HomeProxy当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。


---

## 四、可导入通用订阅的活跃机场参考清单

装好 OpenWrt 客户端后，您可以直接结合下方实时兼容查询工具及资料明确支持第三方通用订阅的品牌池挑选服务（商业推荐与客观筛选详见 [34 家机场数据库](/airports/)）：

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
| [Hiddify、Hiddify App](/clients/hiddify/) | Windows、Android、iOS/iPadOS、macOS、Linux | 跨平台多协议及配置导入 |
| [Karing](/clients/karing/) | Windows、Android、iOS/iPadOS、macOS、Linux | 多订阅、路由规则与sing-box生态 |
| [Clash Mi](/clients/clash-mi/) | Windows、Android、iOS/iPadOS、macOS、Linux | 跨平台Mihomo与YAML配置 |
| [Mihomo Party、Clash Party](/clients/clash-party/) | Windows（原资料）；macOS、Linux安装包需按发行版核对 | 项目更名、配置迁移及覆写 |

---


## 五、OpenWrt 软路由深度调优：硬件选型、内存防爆与全屋设备隔离架构

把代理直接部署在 OpenWrt / ImmortalWrt 路由器上，虽然能够实现电视、游戏机（Switch/PS5）、手机、电脑开机即自动分流免装软件，但对路由器硬件规格与固件网络架构有着严格的门槛要求：

### 5.1 硬件规格分级与固件匹配建议

| 路由器硬件配置 | 可用闪存与内存 | 推荐客户端插件策略 | 绝对禁止行为 |
|---|---|---|---|
| **百元低配硬路由 (如 16MB Flash / 128MB RAM)** | 极度紧张 | **不建议在路由本机跑代理内核**，建议各电脑手机各自装客户端 | 严禁强刷 OpenClash + 全量规则集，必然频繁死机重启 |
| **主流 ARM64 路由器 (如 256MB–512MB RAM / MT7981/RK3568)** | 适中 | 推荐轻量化原生适配新防火墙的 **Nikki** 或 **HomeProxy**，规则选轻量版 | 禁止开启完整调试日志持久化写入闪存导致坏块或存储爆满 |
| **x86_64 软路由 / 高配 ARM 主机 (≥1GB RAM / ≥8GB SSD)** | 极度充沛 | **OpenClash、Nikki、PassWall2、HomeProxy 全部游刃有余** | 仍需控制并发设备数与大流量直连规则，防止机场后台封号 |

### 5.2 OpenWrt 23.05 / 24.10 新版 `firewall4` (`nftables`) 避坑指南

从 OpenWrt 22.03/23.05 开始，官方全面淘汰了老旧的 `iptables`（`fw3`），转而采用基于 `nftables` 的新一代防火墙 `firewall4`（`fw4`）；同时最新快照分支起逐步由 `opkg` 过渡到 `apk` 包管理器。如果您在网上照搬五年前的老教程去装依赖 `iptables-mod-tproxy` 的老插件，会导致固件报错、规则完全不生效甚至整个内网无法上网。**选型前请先执行 `cat /etc/openwrt_release` 与 `which fw4`，新版 fw4 环境优先考虑原生适配的 Nikki、HomeProxy 或近期持续维护的 OpenClash / PassWall2。**

### 5.3 全屋流量与防风控隔离架构（防客厅电视跑光流量）

在 OpenWrt 后台设置分流时，务必启用“访问控制（Access Control / 仅代理指定局域网设备）”或反向黑名单机制：
1. **将所有不需要海外访问的物联网与娱乐设备设为完全直连（绕过代理内核）**：例如小米/苹果智能音箱、智能摄像头、扫地机器人、客厅国产智能电视盒子以及 NAS 下载机（PT/BT 下载流量绝不能进代理）；
2. **游戏主机（PS5/Switch/Xbox）按需走 UDP 友好节点**：仅当遇到联机匹配失败或商店下载慢时临时启用，且尽量挑选测速图明确标明支持 `FullCone` NAT 的节点组；
3. **DNS 防污染与国内解析加速**：把 `dnsmasq` 上游与代理核心分流 DNS 清晰对接，国内域名交给本地运营商或国内加密 DoH 快速解析，仅海外域名交由代理内核远端解析，防止因为全屋所有智能设备频繁查询域名而拖垮路由器 CPU。

## 六、OpenWrt 端与 18 家主流收录机场订阅适配备忘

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


## 七、OpenWrt 软路由其余活跃收录品牌（#19–#31）兼容观察与全套排障矩阵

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

### 7.1 OpenWrt 四大插件实战故障排查对照表

| 软路由异常现象 | 常见底层原因 | 一线SSH/LuCI排查与修复方法 |
|---|---|---|
| **插件显示已启动但全屋所有设备突然上不去国内网** | `dnsmasq` 与代理内核 DNS 监听端口冲突，或者 `firewall4` 规则注入失败 | 在 LuCI 临时停用代理插件验证 `dnsmasq` 是否恢复解析；检查 `/etc/config/dhcp` 上游转发设置并开启绕过大陆 IP |
| **订阅更新成功但核心进程启动几秒后自动退出** | 机场下发 YAML 含有未知协议、规则集过大导致路由器内存不足 (OOM) | SSH 执行 `dmesg | grep -i oom` 或查看插件运行日志；关闭无关庞大规则集并升级至最新版 Mihomo 内核 |
| **电脑手机都能连，唯独游戏机 (Switch/PS5) NAT 类型显示严格 D/F** | 未放行 UDP 转发或所购机场节点本身不支持 FullCone NAT | 检查软路由是否开启 UDP 转发与 `redir-host` 模式（主机联机常偏好关闭 fake-ip 干扰）；对照测速图核实节点 UDP 类型 |
| **升级 OpenWrt 24.10 后找不到旧插件安装包或依赖报错** | 包管理器由 `opkg` 切换至 `apk` 或防火墙完全转向 `firewall4` | 确认固件使用的包格式，优先选择原生适配新版 fw4 与 apk 的 Nikki 或 HomeProxy 插件，切忌强装老旧 `iptables` 依赖包 |

### 7.2 软路由挂载家庭订阅的定期维护规范

建议每两周登录一次 OpenWrt LuCI 管理面板，重点查看 `/overlay` 剩余磁盘空间（避免日志文件膨胀写满闪存导致配置无法保存）、核对一次代理插件核心进程运行内存曲线，并在月底对照机场控制台剩余流量检查家里的电视盒子或手机有没有偷跑异常。只要做好局域网设备访问控制与国内直连分流，OpenWrt 软路由就能成为全屋体验最连贯的网络中枢。








<!-- ENRICHED_AKGI_10K_V1 -->

## 八、OpenWrt 软路由核心插件档案与全库适配问答清单

软路由插件直接接管网关级数据包转发与局域网 DHCP/DNS 响应，选型错误比桌面端更容易引发全家断网。以下为 OpenWrt 与路由器相关客户端的完整档案与工程注意项。

## 九、四大主流 OpenWrt 代理插件架构、硬件门槛与防火墙兼容深度对照

| 插件名称 | 底层内核生态 | 最低推荐物理内存 | 防火墙适配趋势 | 典型排障卡点与消费提醒 |
|---|---|---|---|---|
| OpenClash | Mihomo / Clash Meta | 建议 >= 512MB（最低 256MB 精简模式） | 逐步迁移至 fw4 / nftables，兼容旧版 iptables | 新手极易在「覆写设置」与上游 dnsmasq 端口同时抢占 53 端口造成全屋 DNS 解析中断 |
| Nikki（原 MihomoTProxy） | 原生 Mihomo | 建议 >= 256MB–512MB | 原生针对 OpenWrt 23/24+ nftables TProxy 透明代理优化 | 配置结构清爽贴近原生 YAML，适合已熟悉桌面版 Mihomo 语法的进阶用户直接复用配置 |
| PassWall / PassWall 2 | Xray + sing-box + Hysteria | 128MB–256MB 起步（无复杂规则集时较轻） | 兼容传统与新版防火墙，独立 TCP/UDP 分流开关明确 | 与机场原生 YAML 不直接通用，需要内置分流订阅解析或多后端节点拼接 |
| HomeProxy | 原生 sing-box | 建议 >= 256MB | 专为 OpenWrt 23.05+ / nftables 打造的官方风格轻量插件 | 对旧版 OpenWrt 19/21 fw3 不适用，导入机场 Clash YAML 需经内核规则格式转换 |

## 十、OpenWrt 软路由防断网架构设计六原则与多设备共存规范

1. 硬件内存底线评估：Mihomo / Meta 与 sing-box 加载完整 GeoSite + GeoIP 数据库并在启用 Fake-IP 缓存后，常驻内存占用极易达到 150MB 至 350MB；64MB 或 128MB 内存的旧硬路由切勿强行开启完整全量规则集与 GeoData 模式。
2. 旁路由（单臂路由）与主路由模式抉择：家庭多人同住环境下，初学者最稳妥的方案是将 OpenWrt 设为旁路由，主路由维持普通光猫或硬路由拨号上网；仅把需要研究或办公的终端设备网关与 DNS 指向旁路由，确保全家基本通信与看电视永不连带瘫痪。
3. dnsmasq 与插件内核端口分工：若采用 Redir-Host 架构，由 dnsmasq 作为上游入口将国外域名转发至核心 7874 端口，国内域名直交 ISP 或 DoH；若采用 TUN + Fake-IP，则应避免开启重复的 DNS 劫持规则引发环形查询风暴。
4. 正确配置 IPv6 泄漏与回环阻断：若宽带已分配公网 IPv6 但所购机场仅支持 IPv4 出口或缺乏 IPv6 规则分流，必须关闭插件的 IPv6 代理转发或在防火墙显式管控 IPv6 DNS 查询，防止浏览器优先走原生 IPv6 导致分流失效。
5. 游戏机与 IoT 设备访问控制列表（ACL）：Switch、PS5、Xbox 与智能扫地机、门锁摄像头应默认加入绕过局域网列表或强制直连分流名单，避免大流量固件更新白白消耗高倍率机场配额。
6. 内核二进制文件与软件源分离保存：在 LuCI 升级系统插件或更换固件前，先备份 `/etc/openclash` 或 `/etc/nikki` 目录下的配置文件、外部面板与自定义规则组，绝不将机场订阅 URL 直接硬编码进公开备份仓库。
7. 定期核对品牌同时在线规则与总流量耗损：当软路由接管全屋设备后，电视盒子缓存预加载、手机后台云同步以及系统补丁下载往往会在不知不觉中跑光月度或一次性包总流量。务必将高流量静态更新域名与本地设备加入 ACL 绕过白名单，并在 Clash 仪表盘每周巡检 `Connections` 连接统计。
8. 多线路灾难切换与定时重启保护：长期高并发运行软路由的闪存日志写满或内存泄漏容易触发凌晨断流。开启合理的 `health-check` URL 测活间隔并设定低峰期配置自检，同时保留主路由单线直通作为家人的零维护保障。

## 十一、全库 34 家归档品牌在软路由长期挂机时的计费与兼容核对

将订阅部署到 24 小时在线的 OpenWrt 软路由后，流量消耗、设备数及高倍率扣费风险会比单机桌面使用放大数倍。下单前建议先核对全库 34 家品牌的基础消费规则：

| 展示顺序 | 品牌 | 运营状态 | 收录关键事实与常见消费问答摘录 |
|---|---|---|---|
| #1 | [光速云](/brands/guangsuyun/) | unverified_active | 光速云：99元轻量版每月多少流量？ 答：原表为99元/年、69GB/月，折合8.25元/月，不是月付套餐。；光速云：147元套餐每月重置吗？ 答：不是，原表为247GB一次性总量，产品原文称不过期，不等于无限流量或永久运营。 |
| #2 | [暮光加速](/brands/twilight/) | unverified_active | 暮光加速：109元年付折合多少钱？ 答：109÷12约9.08元/月，月度流量70GB，实际付款109元。；暮光加速：不限时流量有哪几档？ 答：原表列219元150GB、529元400GB、959元800GB一次性总额。 |
| #3 | [飞猫云](/brands/flycat/) | unverified_active | 飞猫云：学生版是不是7元月付？ 答：84元/年，50GB/月，折合7元/月；不是独立月付档。；飞猫云需要配置订阅吗？ 答：资料主打专属客户端登录；第三方订阅是否提供尚未明确。 |
| #4 | [微风网络](/brands/breezenet/) | unverified_active | 微风网络年付到底多少钱？ 答：详细表清风137元/年100GB/月，折合约11.42元；旧摘要另行归档。；微风网络：27元乘风有多少流量？ 答：原表200GB/月；57元破风为500GB/月。 |
| #5 | [大佬云](/brands/dalaoyun/) | unverified_active | 大佬云：5.6元能按月买吗？ 答：这是资料中的年付折合月价，未提供实际月付或年付总价。；大佬云：优惠码是什么？ 答：资料记录dly888及季付以上7折，具体叠加与适用条件未明。 |
| #6 | [星岛梦](/brands/xingdaomeng/) | unverified_active | 星岛梦：96元年付有多少流量？ 答：60GB/月，折合8元/月。；星岛梦：1000GB一次性套餐多少钱？ 答：原表600元一次性，产品原称永久不限时，不等于无限流量。 |
| #7 | [极连云](/brands/jilianyun/) | unverified_active | 极连云：与光年梯价格一样吗？ 答：已知两者均18元/月，极连云100GB、光年梯110GB。；极连云是什么协议？ 答：原清单未明确，不能借用光年梯的VLESS资料。 |
| #8 | [速界](/brands/speedworld/) | unverified_active | 速界是否永久支持所有AI？ 答：不能保证，原资料亦强调IP、地区和平台规则影响。；速界：25元套餐是多少流量？ 答：已知150GB/月，其他档位未给出。 |
| #9 | [隐形人](/brands/invisible/) | unverified_active | 隐形人支持Clash订阅吗？ 答：原文明确不提供订阅链接，按专属客户端使用；不能标注通用订阅支持。；隐形人：入门月付到底多少流量？ 答：详细表24元144GB/月，旧100GB记录保留不覆盖。 |
| #10 | [U1S1](/brands/u1s1/) | unverified_active | U1S1有1000GB一次性套餐吗？ 答：旧介绍有提及，但详细表无记录，不能当作现行在售。；U1S1：40元档有多少流量？ 答：300GB/月，20元档120GB/月。 |
| #11 | [唯兔云](/brands/weitu/) | unverified_active | 唯兔云：14.9元是常规价格吗？ 答：原表标为节假日限时档，常规普通版19.90元150GB/月。；唯兔云：79.90元年付有多少流量？ 答：限量款45GB/月；年付加强专线120元75GB/月。 |
| #12 | [光年梯](/brands/guangnianti/) | unverified_active | 光年梯：比极连云多多少流量？ 答：同为18元/月，110GB对100GB，名义差10GB。；光年梯：是否一定比极连云稳定？ 答：无可比测试，不能以流量差判断稳定性。 |
| #13 | [快狸](/brands/kuaili/) | unverified_active | 快狸：月付套餐能导入Clash吗？ 答：资料明确第三方客户端仅限一次性订阅，不应把月付档写成兼容。；快狸：年付30GB每月重置吗？ 答：原文未注明，不能自动按月重置或全年总量计算。 |
| #14 | [二猫云](/brands/ermaoyun/) | unverified_active | 二猫云：20元月付多少GB？ 答：白猫套餐130GB/月。；二猫云：89元年付折合多少钱？ 答：约7.42元/月，60GB/月，实际付款89元。 |
| #15 | [Roxi](/brands/roxi/) | unverified_active | Roxi：VIP与SVIP差别是什么？ 答：VIP 300GB/月、3台、500M标称；SVIP 800GB/月、5台、1000M标称且资料列住宅家宽权益。；Roxi：免费档每天多少流量？ 答：资料仅写每日限额、5Mbps限速、1台同时在线，具体额度未知。 |
| #16 | [小明 Cloud](/brands/xiaoming-cloud/) | unverified_active | 小明 Cloud：20元600GB每月重置吗？ 答：不，原表365天总额度600GB。；小明 Cloud：40元2000GB属于什么套餐？ 答：1年有效期内总量2000GB，并非每月2000GB。 |
| #17 | [无忧链接](/brands/worryfree/) | unverified_active | 无忧链接：MINI年付折合多少？ 答：79÷12约6.58元/月，40GB/月。；无忧链接：可以导入第三方订阅吗？ 答：详细正文主打专属客户端，旧汇总有冲突，尚不能确定。 |
| #18 | [Firefly](/brands/firefly/) | unverified_active | Firefly：8元是实际月付吗？ 答：96元年付折合8元/月；原文括号的按月购买与价表不符，按年付处理。；Firefly：优惠码能用于年付版吗？ 答：详细资料注明firefly八折，年付版不适用；历史折扣不能默认仍有效。 |
| #19 | [宇宙云](/brands/yuzoucloud/) | historical | 宇宙云现在96元一年吗？ 答：96元是历史起价，现行价格及流量未确认。；宇宙云：60+节点是否仍然有效？ 答：属于历史宣传记录，不代表当前在线数量。 |
| #20 | [灵猫网络](/brands/civetnet/) | unverified_active | 灵猫网络：灵猫月付Small多少钱？ 答：详细表25元150GB/月，旧19元摘要不能作为当前价。；灵猫网络：Big有哪些付款周期？ 答：45元月付、125元季付、295元年付，均300GB/月。 |
| #21 | [一翻云](/brands/yifanyun/) | unverified_active | 一翻云有哪些协议？ 答：资料列Hysteria 2、VLESS-Reality和Shadowsocks；实际产品支持需核对。；一翻云：35元套餐多少流量？ 答：350GB/月。 |
| #22 | [SOGO云](/brands/sogoyun/) | unverified_active | SOGO云：SOGO支持VLESS是否表示可导入Clash？ 答：不等于；正文注明不提供订阅链接。；SOGO云：年付小包价格多少？ 答：98元/年60GB/月，折合约8.17元/月。 |
| #23 | [可信云](/brands/kexinyun/) | unverified_active | 可信云支持哪些AI？ 答：原文件明确缺乏统一实测，不能列全绿支持矩阵。；可信云：与速界价格相同吗？ 答：已知均25元/月150GB，但不能据此判断线路及性能相同。 |
| #24 | [闪跃](/brands/flashleap/) | unverified_active | 闪跃：shanyue适用于年付吗？ 答：原文限制仅闪动、飞跃、瞬移、跃迁，年付不适用。；闪跃入门月付多少？ 答：24元150GB/月。 |
| #25 | [全球云](/brands/globalcloud/) | unverified_active | 全球云：99元年付月流量是多少？ 答：59GB/月，折合8.25元/月。；全球云：支持Trojan能否导入第三方？ 答：正文明确专属客户端不提供订阅，不能凭协议推断。 |
| #26 | [闪电鼠](/brands/shandianshu/) | unverified_active | 闪电鼠：sd88是什么？ 答：资料列为优惠码，另记季付及以上7折；不能确定叠加或续费适用。；闪电鼠：是否真的5.6元每月付款？ 答：不是已知月付价，而是年付折合记录。 |
| #27 | [云界线](/brands/yunjiexian/) | unverified_active | 云界线：两个注册链接哪个有效？ 答：原清单保存A和另一候选代码，当前有效性未核验，保留两者而不擅自替换。；云界线：不带Hash是错误吗？ 答：不能这样判断；原始URL照录。 |
| #28 | [榴莲云](/brands/liulianyun/) | unverified_active | 榴莲云是VLESS吗？ 答：原资料未统一提供协议，不能凭同价品牌猜测。；榴莲云：60GB是什么周期？ 答：基础数据记载60GB/月，价格是年付折合。 |
| #29 | [神行加速](/brands/shenxing/) | unverified_active | 神行加速：神行的120GB比60GB多多少？ 答：名义月度额度为两倍，其他权益及成本仍需比较。；神行加速：14元是否月付？ 答：是年付折算记录，当前实际月付和年付总价未给。 |
| #30 | [环球梯](/brands/huanqiuti/) | unverified_active | 环球梯与其他5.6元档有什么独有优势？ 答：资料规格接近，没有足够证据证明独有性能或服务优势。；环球梯：注册地址为何无Hash？ 答：原地址如此记录，不自行添加。 |
| #31 | [梯子云](/brands/tiziyun/) | unverified_active | 梯子云与隐形人订阅政策差别？ 答：梯子云资料列自研及通用订阅，隐形人正文明确不提供订阅。；梯子云：60+节点是真实在线数吗？ 答：品牌资料所列数量，当前在线未核验。 |
| #32 | [灵动云](/brands/lingdongcloud/) | historical | 灵动云：历史99元年付多少流量？ 答：2026-08-09记录为70G/月，不代表现行报价。；灵动云：历史测速如何？ 答：原文摘要记载2026-07-20/21珠海联通测试20–80MB/s、HTTPS延迟偏高；无完整原始证据。 |
| #33 | [浪网](/brands/wavenet/) | historical | 浪网：历史30元入门有多少流量？ 答：原表字段缺失，不补写数字。；浪网：200元商业档多少流量？ 答：2026-08-09历史记录2000G/月。 |
| #34 | [边缘节点](/brands/edgenova/) | historical | 边缘节点15元档现在还有吗？ 答：2026-08-09历史记录注明限时月付72G，现行活动未知。；边缘节点：108元年付每月多少？ 答：历史表45G/月，不能作为当前报价。 |

<details class="j-appendix">
<summary>展开：OpenWrt 旁路由环境 Mihomo 最小稳健分流模板（已脱敏可直接覆写参考）</summary>

```yaml
mixed-port: 7890
redir-port: 7892
tproxy-port: 7895
mode: rule
allow-lan: true
bind-address: '*'
ipv6: false
unified-delay: true
tcp-concurrent: true
external-controller: 0.0.0.0:9090
secret: 'REPLACE_WITH_STRONG_LOCAL_SECRET'
dns:
  enable: true
  listen: 0.0.0.0:7874
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    - '*.lan'
    - '*.local'
    - 'time.*.com'
    - 'ntp.*.com'
    - '+.msftconnecttest.com'
  nameserver:
    - 223.5.5.5
    - 119.29.29.29
  fallback:
    - https://1.1.1.1/dns-query
    - https://8.8.8.8/dns-query
  fallback-filter:
    geoip: true
    geoip-code: CN
```

</details>

## 常见问题解答

### OpenWrt 平台上目前有哪些活跃维护且开源或主流的代理客户端？

依据本站客户端知识库统计，OpenWrt 平台共收录了 4 款软件档案，包括 OpenClash、PassWall2、luci-app-passwall2、Nikki、luci-app-nikki、HomeProxy。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。

### 为什么在 OpenWrt 上安装完客户端后，仍然无法直接访问海外网页？

客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。

### 怎么确认某款 OpenWrt 客户端是否兼容我准备购买的机场？

先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。

### 如果 OpenWrt 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？

在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。

### 在 OpenWrt 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？

大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。

### OpenWrt 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？

现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。

### 在 OpenWrt 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？

第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。

### 为什么同一款软件在 OpenWrt 上的下载列表里有好几个不同后缀的安装包？

不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。

### OpenWrt 客户端软件本身的费用和机场订阅费是一起算的吗？

Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。

### 如果 OpenWrt 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？

迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。

