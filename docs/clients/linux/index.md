---
title: "Linux 代理客户端与桌面/服务器部署完全指南"
seoTitle: "Linux 代理客户端与桌面/服务器部署完全指南｜clash订阅台"
description: "万字级 Linux 代理客户端指南：梳理 Clash Verge Rev、v2rayA、sing-box for Desktop、v2rayN 与 FlClash 在 Ubuntu/Debian/Arch/Fedora 上的 DEB/RPM/AppImage 部署与 systemd 权限配置。"
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "Linux"
    url: /clients/linux/
faq:
  - q: "Linux 平台上目前有哪些活跃维护且开源或主流的代理客户端？"
    a: "依据本站客户端知识库统计，Linux 平台共收录了 10 款软件档案，包括 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Hiddify App、Karing、Clash Mi、Mihomo Party、Clash Party、v2rayA、sing-box for Desktop、SFW、SFL（名称按发行版核实）。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。"
  - q: "为什么在 Linux 上安装完客户端后，仍然无法直接访问海外网页？"
    a: "客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。"
  - q: "怎么确认某款 Linux 客户端是否兼容我准备购买的机场？"
    a: "先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。"
  - q: "如果 Linux 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？"
    a: "在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。"
  - q: "在 Linux 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？"
    a: "大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。"
  - q: "Linux 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？"
    a: "现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。"
  - q: "在 Linux 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？"
    a: "第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。"
  - q: "为什么同一款软件在 Linux 上的下载列表里有好几个不同后缀的安装包？"
    a: "不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。"
  - q: "Linux 客户端软件本身的费用和机场订阅费是一起算的吗？"
    a: "Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。"
  - q: "如果 Linux 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？"
    a: "迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。"
---

# Linux 平台代理客户端大全与配置实战指南（共 10 款）

<TopicBriefCard
  kicker="Linux 平台客户端专题｜万字级实操手册"
  summary="需区分桌面发行版（DEB/RPM/AppImage）与网关服务（v2rayA / sing-box）运行权限。 本专题汇集适用于 Linux 设备的 10 款官方入口软件，详述架构与系统权限差异、防踩坑部署步骤及可兼容的机场品牌列表。"
  audience="正在为 Linux 设备寻找安全干净客户端、解决权限报错或准备迁移更新老旧软件的消费者。"
  boundary="所有客户端软件本身均不含节点服务；切勿从非官方网盘下载整合破解包，安装前请自行核验发布者签名或官方商店条目。"
  :anchors="[
    { label: '系统架构与权限详解', href: '#一、answer-first-linux-平台核心架构与防踩坑部署指南' },
    { label: '平台专属软件实时检索', href: '#二、linux-平台已收录-10-款客户端交互检索' },
    { label: '逐软件深度档案与答疑', href: '#三、linux-平台-10-款软件逐一详情与实操问答' },
    { label: '适配通用订阅的机场池', href: '#四、可导入通用订阅的活跃机场参考清单' },
    { label: '10组平台常见问答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：Linux 平台核心架构与防踩坑部署指南


### 1.1 Linux 桌面版（GUI）vs 无头服务器/网关（CLI & WebUI）

Linux 环境的用户群分化最明显：一类是在 Ubuntu/Arch/Fedora 桌面系统上进行日常开发的研究人员，另一类是在无图形界面的服务器、NAS 或旁路由 Debian 主机上部署常驻网关服务的极客：
1. **桌面发行版包装格式辨析**：
   - **Debian / Ubuntu 系**：优先下载 `.deb` 安装包（通过 `sudo apt install ./xxx.deb` 自动补全依赖）；
   - **Fedora / RHEL / openSUSE 系**：选择 `.rpm` 包；
   - **全发行版通用免安装**：选择 `.AppImage`（下载后执行 `chmod +x *.AppImage` 运行，若报 FUSE 错误可在 Ubuntu 22.04/24.04 补充 `libfuse2` 或加 `--appimage-extract` 解压运行）。
2. **服务器 / NAS WebUI 首选方案（v2rayA 与 sing-box 服务）**：
   - 在没有桌面环境的主机上，[v2rayA](/clients/v2raya/) 提供基于浏览器访问的 Web 管理界面（默认端口 2017），可通过 Docker 容器或 `systemd` 原生系统服务运行，配合 `iptables`/`nftables` 实现局域网透明代理网关；
   - [sing-box for Desktop](/clients/sing-box-desktop/) 及官方 `sing-box` 二进制包则以极低的内存占用与严格规范的 JSON Schema 见长，非常适合资源受限的嵌入式 Linux 主机。

### 1.2 Linux 终端环境变量与 `CAP_NET_ADMIN` 权限管控

在 Linux 下开启 TUN 模式时，普通非 root 账户无法直接创建 `tun0` 虚拟网卡并操作路由表，常见解法有两类：
- **安全最小权限法（推荐）**：通过 `setcap` 为特定内核二进制文件赋予 `CAP_NET_ADMIN` 与 `CAP_NET_BIND_SERVICE` 能力，而不必全程以 `sudo` 提权运行整个 Electron/Tauri 图形界面（避免渲染器漏洞带来 root 提权风险）。
- **Docker 与 Apt 镜像分离提醒**：Linux 开发者最常遇到的流量事故是 `docker pull` 或 `apt upgrade` 走代理瞬间耗空几十 GB 机场套餐流量。**务必在 `/etc/apt/apt.conf.d/` 使用国内高校镜像源，并将国内容器加速与 PyPI/npm 镜像保持直连**，仅通过 `http_proxy` 环境变量按需让单条命令走代理。



<details class="j-appendix">
<summary>展开查看：Linux 终端环境变量与 systemd 代理隔离常用片段</summary>

```bash
# 1. 仅在当前 Bash/Zsh 会话按需启用代理（不影响系统其他服务）
proxy_on() {
  export http_proxy="http://127.0.0.1:7897"
  export https_proxy="http://127.0.0.1:7897"
  export all_proxy="socks5://127.0.0.1:7897"
  export no_proxy="localhost,127.0.0.1,192.168.0.0/16,10.0.0.0/8,.cn"
}
proxy_off() {
  unset http_proxy https_proxy all_proxy no_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY NO_PROXY
}
```

如果使用 `systemd` 托管的 Docker 守护进程仅需在拉取特定海外镜像时走代理，可写入 `/etc/systemd/system/docker.service.d/http-proxy.conf` 并把国内镜像域名加入 `NO_PROXY` 环境字段，修改后执行 `sudo systemctl daemon-reload && sudo systemctl restart docker`。

</details>


---

## 二、Linux 平台已收录 10 款客户端交互检索

<ClientCatalogView platform-filter="linux" />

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
| [v2rayA](/clients/v2raya/) | Xray | Linux、部分路由与网关（原资料）；项目亦列Windows、macOS | [https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA) |
| [sing-box for Desktop、SFW、SFL（名称按发行版核实）](/clients/sing-box-desktop/) | 官方桌面客户端与核心程序区分 | Linux（原资料）；官方目录另列Windows | [https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/) |

---

## 三、Linux 平台 10 款软件逐一详情与实操问答

### [Clash Verge Rev](/clients/clash-verge-rev/)｜Linux 端使用档案

- **核心定位**：Clash Verge Rev是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究Mihomo、Clash YAML、系统代理与TUN，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev)（核对日期：2026-12-09）
- **功能事实与迁移提示**：桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。 专题研究方向：Clash Verge Rev安装前检查；Mihomo、Clash YAML、系统代理与TUN专题；Clash Verge Rev与Clash Party区别；Clash Verge Rev连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜开启系统代理是否就等于开启TUN？**：不是。系统代理依赖应用遵循代理设置，TUN是另一类流量接管机制；具体权限、路由及行为取决于系统和客户端版本。
- **实操答疑｜Clash Verge Rev官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/clash-verge-rev/clash-verge-rev。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Verge Rev能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Verge Rev当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [v2rayN](/clients/v2rayn/)｜Linux 端使用档案

- **核心定位**：v2rayN是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多核心、节点管理与配置格式，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/2dust/v2rayN](https://github.com/2dust/v2rayN)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。 专题研究方向：v2rayN安装前检查；多核心、节点管理与配置格式专题；v2rayN与Clash Verge Rev区别；v2rayN连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜为什么同一节点换核心后可能无法连接？**：核心实现、传输参数与版本能力可能不同；应核对节点协议、TLS及传输配置，不能认为所有核心完全兼容。
- **实操答疑｜v2rayN官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/2dust/v2rayN。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜v2rayN能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayN当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [FlClash](/clients/flclash/)｜Linux 端使用档案

- **核心定位**：FlClash是面向Windows、Android、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台规则管理与Clash配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/concord-net/FlClash](https://github.com/concord-net/FlClash)（核对日期：2026-12-09）
- **功能事实与迁移提示**：原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。项目基于ClashMeta。 专题研究方向：FlClash安装前检查；跨平台规则管理与Clash配置专题；FlClash与Clash Verge Rev区别；FlClash连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜旧版下载链接是否需要更新？**：需要检查项目迁移后的发布页与安装包签名；旧仓库跳转不代表任意镜像或同名安装包都可信。
- **实操答疑｜FlClash官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/concord-net/FlClash。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜FlClash能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及FlClash当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Clash Nyanpasu](/clients/clash-nyanpasu/)｜Linux 端使用档案

- **核心定位**：Clash Nyanpasu是面向Windows、macOS、Linux的网络配置与连接管理软件档案。本文重点研究桌面配置增强、内核与迁移，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://github.com/LibNyanpasu/clash-nyanpasu](https://github.com/LibNyanpasu/clash-nyanpasu)（核对日期：2026-12-09）
- **功能事实与迁移提示**：原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。 专题研究方向：Clash Nyanpasu安装前检查；桌面配置增强、内核与迁移专题；Clash Nyanpasu与Clash Verge Rev区别；Clash Nyanpasu连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜能直接复用其他Clash客户端的全部设置吗？**：不能保证。订阅内容、应用偏好、覆写脚本与内核设置是不同层次，迁移时须分别核对。
- **实操答疑｜Clash Nyanpasu官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/LibNyanpasu/clash-nyanpasu。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Nyanpasu能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Nyanpasu当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Hiddify、Hiddify App](/clients/hiddify/)｜Linux 端使用档案

- **核心定位**：Hiddify是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台多协议及配置导入，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。
- **关联内核与官方源**：内核 `Xray / sing-box` ｜ 官方项目入口：[https://github.com/hiddify/hiddify-app](https://github.com/hiddify/hiddify-app)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。 专题研究方向：Hiddify安装前检查；跨平台多协议及配置导入专题；Hiddify与Karing区别；Hiddify连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜自动选择节点是否保证最快？**：不保证。选择逻辑依赖测试目标、网络波动与配置；一次探测的结果不等于长期体验。
- **实操答疑｜Hiddify官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/hiddify/hiddify-app。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Hiddify能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Hiddify当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Karing](/clients/karing/)｜Linux 端使用档案

- **核心定位**：Karing是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究多订阅、路由规则与sing-box生态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。
- **关联内核与官方源**：内核 `sing-box` ｜ 官方项目入口：[https://github.com/KaringX/karing](https://github.com/KaringX/karing)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。 专题研究方向：Karing安装前检查；多订阅、路由规则与sing-box生态专题；Karing与Hiddify区别；Karing连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜支持Clash规则是否意味着所有Clash YAML都能直接使用？**：不是。规则支持、配置解析与节点协议兼容性分别核对，不能以其中一项推断全部兼容。
- **实操答疑｜Karing官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/karing。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Karing能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Karing当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Clash Mi](/clients/clash-mi/)｜Linux 端使用档案

- **核心定位**：Clash Mi是面向Windows、Android、iOS/iPadOS、macOS、Linux的网络配置与连接管理软件档案。本文重点研究跨平台Mihomo与YAML配置，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。
- **关联内核与官方源**：内核 `Mihomo (Clash.Meta)` ｜ 官方项目入口：[https://github.com/KaringX/clashmi](https://github.com/KaringX/clashmi)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。 专题研究方向：Clash Mi安装前检查；跨平台Mihomo与YAML配置专题；Clash Mi与Karing区别；Clash Mi连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Clash Mi和Karing是同一个软件吗？**：不是。它们是不同软件实体；应分别记录内核、配置能力、发行渠道与适用条件。
- **实操答疑｜Clash Mi官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/KaringX/clashmi。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Mi能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Mi当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [Mihomo Party、Clash Party](/clients/clash-party/)｜Linux 端使用档案

- **核心定位**：Clash Party是面向Windows（原资料）；macOS、Linux安装包需按发行版核对的网络配置与连接管理软件档案。本文重点研究项目更名、配置迁移及覆写，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://github.com/mihomo-party-org/clash-party](https://github.com/mihomo-party-org/clash-party)（核对日期：2026-12-09）
- **功能事实与迁移提示**：本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。 专题研究方向：Clash Party安装前检查；项目更名、配置迁移及覆写专题；Clash Party与Clash Verge Rev区别；Clash Party连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜Mihomo Party是不是停更了？**：不能仅凭旧名称判断。原项目已以Clash Party名称发布；旧教程须标注对应版本，升级前备份配置。
- **实操答疑｜Clash Party官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/mihomo-party-org/clash-party。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜Clash Party能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及Clash Party当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [v2rayA](/clients/v2raya/)｜Linux 端使用档案

- **核心定位**：v2rayA是面向Linux、部分路由与网关（原资料）；项目亦列Windows、macOS的网络配置与连接管理软件档案。本文重点研究Web管理、Linux主机及透明代理，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。
- **关联内核与官方源**：内核 `Xray` ｜ 官方项目入口：[https://github.com/v2rayA/v2rayA](https://github.com/v2rayA/v2rayA)（核对日期：2026-12-09）
- **功能事实与迁移提示**：项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。 专题研究方向：v2rayA安装前检查；Web管理、Linux主机及透明代理专题；v2rayA与v2rayN区别；v2rayA连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜没有桌面环境的Linux设备能使用v2rayA吗？**：原资料将其列为适合无传统桌面的场景。需核对服务运行环境、权限、管理界面访问范围与网络配置。
- **实操答疑｜v2rayA官方下载入口在哪里？**：本次核对的项目或产品页为https://github.com/v2rayA/v2rayA。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜v2rayA能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及v2rayA当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。

### [sing-box for Desktop、SFW、SFL（名称按发行版核实）](/clients/sing-box-desktop/)｜Linux 端使用档案

- **核心定位**：sing-box for Desktop是面向Linux（原资料）；官方目录另列Windows的网络配置与连接管理软件档案。本文重点研究官方桌面客户端与核心程序区分，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。
- **关联内核与官方源**：内核 `见官方仓库说明` ｜ 官方项目入口：[https://sing-box.sagernet.org/clients/](https://sing-box.sagernet.org/clients/)（核对日期：2026-12-09）
- **功能事实与迁移提示**：本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。 专题研究方向：sing-box for Desktop安装前检查；官方桌面客户端与核心程序区分专题；sing-box for Desktop与SFA区别；sing-box for Desktop连接故障诊断及配置迁移。按真实搜索意图合并正文或章节，核实实际版本后编写操作步骤。。
- **实操答疑｜sing-box Desktop和命令行版本需要分别写教程吗？**：可以合并在一个软件实体下分章节，明确图形版及核心程序的安装、配置方式差异，不应混用安装命令。
- **实操答疑｜sing-box for Desktop官方下载入口在哪里？**：本次核对的项目或产品页为https://sing-box.sagernet.org/clients/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。
- **实操答疑｜sing-box for Desktop能使用所有机场套餐吗？**：不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for Desktop当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。


---

## 四、可导入通用订阅的活跃机场参考清单

装好 Linux 客户端后，您可以直接结合下方实时兼容查询工具及资料明确支持第三方通用订阅的品牌池挑选服务（商业推荐与客观筛选详见 [34 家机场数据库](/airports/)）：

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


## 五、Linux 桌面端与无头服务器（Ubuntu / Debian / Arch / Docker）深入运维手册

1. **桌面环境与无图形服务器的选型分野**：如果您是在带有 GNOME/KDE 桌面的工作站日常开发，[Clash Verge Rev](/clients/clash-verge-rev/)、FlClash 或 v2rayN 提供了几乎与 Windows/macOS 一致的可视化体验；如果您是在无桌面环境的 HomeLab Debian 服务器、树莓派或远程 Linux 网关上部署共享转发服务，基于 WebUI 管理界面和系统服务的 [v2rayA](/clients/v2raya/) 或轻量纯净的官方 `sing-box` 二进制服务更稳健，资源占用极低。
2. **非 root 权限运行 TUN 网卡的安全做法**：在 Linux 中不建议使用 `sudo` 直接运行整个 Tauri/Electron 桌面图形客户端（可能导致桌面环境变量丢失或主题渲染错乱）。规范做法是在系统安装包安装完成后，通过系统服务或 `sudo setcap cap_net_admin,cap_net_bind_service=+ep /path/to/mihomo` 单独为代理内核二进制授予虚拟网卡创建权限。
3. **排查 Linux `systemd-resolved` 与客户端 DNS 53 端口冲突**：Ubuntu 等现代发行版默认启用 `systemd-resolved` 监听 `127.0.0.53:53`。如果配置本地透明代理或占用 53 端口转发，需要把客户端内置 DNS 监听端口改到 `1053` 或 `5353` 再做流量重定向，切忌直接暴力停止系统解析服务导致本机容器解析瘫痪。
4. **严格隔离容器拉取与系统更新流量**：在配置全局代理前，务必把国内 Apt/Yum 软件源及 Docker Hub 加速器放入 `no_proxy` 或规则直连列表，避免一次系统更新或拉取大型 AI 权重镜像把套餐流量全部跑干。

## 六、Linux 端与 18 家主流收录机场订阅适配备忘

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


## 七、Linux 平台其余活跃收录品牌（#19–#31）订阅支持与服务运维细则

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

### 7.1 Linux 无桌面网关与桌面工作站分流审计实战

在 Ubuntu/Debian 服务器或开发者主力 Linux 笔记本上跑代理服务时，最值得建立的两项运维监控能力是：第一，学会用 `ss -tulpn | grep -E '789|2017|1080'` 快速核查代理本地监听端口究竟绑在 `127.0.0.1` 还是 `0.0.0.0`（公网云服务器或公共 Wi-Fi 下严禁将无鉴权代理端口裸露在 `0.0.0.0` 上，否则会被全网扫描器发现并瞬间盗刷光套餐流量）；第二，用 `curl -x http://127.0.0.1:7897 -I https://www.google.com` 验证代理通道本身的真实 HTTP 响应码，迅速把本地客户端问题与浏览器本身缓存问题剥离清楚。








<!-- ENRICHED_AKGI_10K_V1 -->

## 八、Linux 桌面与服务器无头模式兼容客户端全量档案

Linux 用户既可能使用 Wayland/X11 桌面客户端，也可能在无图形界面的容器或命令行主机运行 systemd 服务，以下为全部 Linux 兼容客户端档案。

## 九、Linux 桌面（Wayland/X11）、无头服务器与 Docker 环境变量代理工程规范

### 1. systemd 守护进程权限最小化与安全基线
在 Ubuntu、Debian 或 Arch Linux 中后台长期运行 Mihomo 或 sing-box 时，建议新建独立系统用户并将配置文件置于只读权限目录，利用 `setcap cap_net_admin,cap_net_bind_service=+ep` 授予创建 TUN 设备与监听低端口的能力，尽量避免整进程以 UID 0（root）身份对外暴露管理接口。同时确保 `external-controller` 仅监听 `127.0.0.1:9090` 并配置强随机 `secret`，若需要远程 Web 面板操控，建议通过 SSH 本地端口转发或内网安全通道映射过去，绝对不要在公网 IP 直接裸露无密码控制端口。

### 2. 终端命令行与 GUI 环境变量统一治理
Linux 桌面开启系统代理后，部分终端程序（如 `curl`、`git`、`pip`、`npm`、`docker`）并不读取桌面环境设置。需要在 `~/.bashrc` 或 `~/.zshrc` 中封装简短函数（如 `proxy_on` 与 `proxy_off`），按需导出 `http_proxy=http://127.0.0.1:7890`、`https_proxy=http://127.0.0.1:7890` 与 `no_proxy=localhost,127.0.0.1,10.0.0.0/8,192.168.0.0/16`，防止内网仓库请求意外绕道海外。

### 3. Docker 镜像拉取与容器内访问隔离
开发机配置 Docker 拉取外部镜像时，正确做法是修改 `/etc/systemd/system/docker.service.d/http-proxy.conf` 并刷新守护进程，而不是在 `Dockerfile` 的 `ENV` 中硬编码本机代理地址，更禁止把含真实机场订阅 URL 的下载命令写入代码库或镜像层缓存。

### 4. 无桌面 Headless Linux 主机通过 Web 面板远程排障与日志诊断
在树莓派、Ubuntu Server 或轻量级 Linux 虚拟机中部署无图形界面的 Mihomo 或 sing-box 核心时，很多初学者会困在「不知道怎么切换节点」的窘境里。成熟工程做法是在配置文件启用 `external-ui` 指向本地解压好的静态面板（如 Metacubexd 或 Zashboard），并将 `external-controller` 绑定到仅限内网或 `127.0.0.1:9090`，再从自己常用的 Windows 或 macOS 笔记本电脑通过浏览器访问面板界面完成节点延迟测试、实时连接查看（Connections）与日志抓包（Logs）。排障时先在宿主机使用 `curl -I -x http://127.0.0.1:7890 https://www.google.com` 验证代理端口通路，再运行 `journalctl -u mihomo -n 80 --no-pager` 检查核心报错，可迅速定位证书过期、DNS 上游超时或 YAML 格式缩进错误等问题。

### 5. Linux 宿主机编译开发场景与 Git / SSH / NPM 代理实战
对于在 Ubuntu、Debian 或 WSL2 上频繁使用 `git clone`、`npm install`、`pip` 或 `cargo` 的开发者来说，直接开启全系统 TUN 模式固然省心，但在公司双网环境下也可以通过局部工具配置实现优雅分流：例如用 `~/.ssh/config` 针对 `github.com` 配置 `ProxyCommand nc -X 5 -x 127.0.0.1:7890 %h %p`（走本地 SOCKS5），让企业内网 GitLab 服务器继续保持直连；对于 Python 与 Node 包管理器则配合国内镜像源或按需开启会话环境变量，尽量不要长期将公开下载脚本里的订阅地址明文存入 `~/.bash_history` 历史文件，用完含认证令牌的临时环境变量应及时清理终端历史并设定只读权限（`chmod 600`），避免本机多用户协作时意外泄露机场订阅凭据。

<details class="j-appendix">
<summary>展开：Linux systemd 最小权限运行 Mihomo 守护单元配置参考（脱敏）</summary>

```ini
[Unit]
Description=Mihomo Proxy Daemon (Non-Root Least Privilege)
After=network.target NetworkManager.service systemd-resolved.service

[Service]
Type=simple
User=mihomo
AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_ADMIN CAP_NET_BIND_SERVICE
ExecStart=/usr/local/bin/mihomo -d /etc/mihomo
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

建议配置完成后使用 `systemd-analyze verify` 校验单元语法，再执行 `systemctl enable --now mihomo` 并配合 `systemctl status mihomo` 观察端口监听情况；切勿把包含私密订阅凭据的原始下载命令留在公共可读写目录中，做到配置文件与脚本仓库彻底隔离。

另外，Ubuntu Desktop 等现代发行版默认自带 `systemd-resolved` 监听本地 `127.0.0.53:53`。如果用户直接修改 Mihomo 配置把 `dns.listen` 绑定在 `0.0.0.0:53` 而未改端口为 `1053` 或配合 TUN 的 `dns-hijack: [any:53]` 接管，核心启动瞬间就会报 `bind: address already in use` 失败。在 Wayland 桌面环境下运行 Clash Verge Rev 或 FlClash 若遇到界面模糊或系统托盘菜单无法弹窗，可在桌面启动器参数追加 `--enable-features=UseOzonePlatform --ozone-platform=wayland` 或安装 GNOME AppIndicator 扩展解决托盘显示兼容问题，切勿因界面托盘不可见就连续点击启动多个客户端后台实例造成端口踩踏；如果从零安装系统服务版包管理器软件，务必只从官方校验渠道获取安装包并核对校验指纹，远离非官方第三方 PPA 仓库中的未知改装版本。

</details>

## 常见问题解答

### Linux 平台上目前有哪些活跃维护且开源或主流的代理客户端？

依据本站客户端知识库统计，Linux 平台共收录了 10 款软件档案，包括 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Hiddify App、Karing、Clash Mi、Mihomo Party、Clash Party、v2rayA、sing-box for Desktop、SFW、SFL（名称按发行版核实）。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。

### 为什么在 Linux 上安装完客户端后，仍然无法直接访问海外网页？

客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。

### 怎么确认某款 Linux 客户端是否兼容我准备购买的机场？

先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。

### 如果 Linux 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？

在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。

### 在 Linux 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？

大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。

### Linux 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？

现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。

### 在 Linux 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？

第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。

### 为什么同一款软件在 Linux 上的下载列表里有好几个不同后缀的安装包？

不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。

### Linux 客户端软件本身的费用和机场订阅费是一起算的吗？

Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。

### 如果 Linux 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？

迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。

