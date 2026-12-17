---
title: 代理内核、通信协议与订阅格式解析
seoTitle: 代理内核（Mihomo/Xray/sing-box）、协议与订阅格式全解｜clash订阅台
description: 万字级内核与协议深度科普：全面解析 Mihomo、Xray、sing-box 三大内核架构差异，对比 Shadowsocks、VLESS、Trojan、Hysteria 2 与 AnyTLS 协议特性及 YAML/JSON/Base64 订阅格式边界，附完整 28 款客户端映射与 10 组问答。
schemaType: TechArticle
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 技术百科
    url: /knowledge/
  - name: 内核与协议
    url: /knowledge/cores-and-protocols/
faq:
  - q: "Mihomo（Clash.Meta）、Xray 和 sing-box 哪个内核最好？"
    a: "没有绝对最好，只有场景分工。Mihomo 在 Clash YAML 分流生态下最为成熟且支持几乎全部新协议；Xray 在 VLESS/XTLS-Reality 核心支持上最为直接轻快；sing-box 以统一 JSON 架构和低内存占用在跨平台与 OpenWrt 新固件中表现突出。"
  - q: "为什么老版 Clash for Windows 早就不能用了，很多人还在搜它？"
    a: "原版 Clash 内核于 2023 年底归档停止维护，既无法解析近年来机场广泛部署的 VLESS、Hysteria 2 与 AnyTLS 等协议，也不再获得安全漏洞修复。请直接切换至 Clash Verge Rev、FlClash 或 Clash Nyanpasu 等活跃替代品。"
  - q: "VLESS 协议和传统的 Shadowsocks (SS) 协议在消费时有什么实际感知差异？"
    a: "在本站 2026-08-11 测速图包中，16 家中有 14 家（含光速云、星岛梦、飞猫云等）仍以 Shadowsocks 展示测速，而快狸、宇宙云及微风/无忧/光速云部分组显示 VLESS/AnyTLS。只要在现代 Mihomo 或 sing-box 客户端下运行，两者的加密安全性与日常速率更多取决于后端线路质量，而非协议名称本身。"
  - q: "Hysteria 2 协议为什么在部分地区跑得特别快，在另一部分宽带却极易断流？"
    a: "Hysteria 2 基于 QUIC (UDP) 协议并采用主动拥塞控制机制，在传统 TCP 高丢包环境下往往能强力拉满带宽；但部分省份或高校运营商在晚高峰会对持续高并发 UDP 流量实施严格 QoS 限速或阻断，导致反而不如标准 TCP/TLS 稳定。"
  - q: "什么是“订阅格式不兼容”，Base64、Clash YAML 和 sing-box JSON 能通用吗？"
    a: "不能直接混用。Base64 仅是一行行编码后的纯节点参数列表（给 v2rayNG/Shadowrocket 用）；Clash YAML 包含完整的代理组与分流规则（给 Clash Verge Rev/Stash/OpenClash 用）；sing-box JSON 是结构化对象（给 sing-box/HomeProxy 用）。"
  - q: "机场写着支持 Trojan 协议，我用 iOS 的 Shadowrocket 能连吗？"
    a: "Trojan 是非常成熟的标准协议，Shadowrocket 早已原生支持。但前提依然是您能够从该机场官网获取到合法可用的节点链接或标准订阅地址，而不是被锁定在仅限自研客户端内。"
  - q: "为什么截图里光速云 70 节点测试会出现一个叫 AnyTLS 的类型？"
    a: "随着传输协议演进，部分服务商开始尝试引入如 AnyTLS 等新型增强传输层以应对特定网络识别特征。遇到这类新协议时，只有紧跟上游升级的现代 Mihomo / sing-box 客户端（如新版 Clash Verge Rev 或测试版核心）才能正确识别解析。"
  - q: "我在路由器安装 OpenClash 时提示要选择“Meta 内核”还是旧内核，应该选哪个？"
    a: "必须选择并升级至最新的 Mihomo（Meta）内核。旧版原版 Clash 内核早已停止更新且缺少对现代协议和 MRS 二进制规则集的支持，几乎无法流畅跑通现行多数机场订阅。"
  - q: "自己写 Clash 扩展覆写规则时，如果不小心写错了 YAML 缩进会怎么样？"
    a: "YAML 语法对空格缩进极其敏感（只能用两个空格，绝不能混用 Tab 制表符）。一旦缩进对齐错误，客户端在重新加载配置时会直接弹出 `yaml: line xx: did not find expected key` 语法报错并拒绝切换，按行号修改对齐即可。"
  - q: "同一家机场同时下发 VLESS 和 Shadowsocks 节点时，普通用户该选哪个？"
    a: "在支持现代内核的客户端下，两者均可用；通常先利用本地自动延迟测试组对比连通率和晚高峰实际打开速度，哪个稳选哪个。若您的设备正好运行在老旧路由器或受限终端上不支持 VLESS，则保留 Shadowsocks/Trojan 节点可保证最高兼容度。"
---

# 代理内核、通信协议与订阅格式解析

<TopicBriefCard
  kicker="技术百科｜内核、协议与订阅层"
  summary="很多用户以为“选协议就像挑手机型号一样，谁名字高级谁就快”，其实在代理网络中，内核决定了您的软件能解析什么配置，协议决定了数据如何加密传输，而订阅格式决定了机场配置能不能导入客户端——三者必须严丝合缝。"
  audience="被 Clash YAML、sing-box JSON、Base64、Mihomo、VLESS、Trojan、Hysteria 2 等技术名词搞糊涂，或因协议不支持导致订阅导入失败的用户。"
  boundary="客户端与内核支持某项协议，不等于该机场必然开放第三方订阅；协议先进程度也不直接等同于跨省宽带实际下载速率。"
  :anchors="[
    { label: '三大核心引擎架构对照', href: '#一、answer-first-三大主流代理内核工程对照' },
    { label: '五大通信协议真实特性', href: '#二、五大主流代理协议特性与现实网络约束' },
    { label: '三大订阅格式语法拆解', href: '#三、base64、clash-yaml-与-sing-box-json-订阅格式区别' },
    { label: '全库品牌协议与客户端映射', href: '#四、全库-34-家品牌协议记载与-28-款客户端内核映射' },
    { label: '10组内核协议深答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：三大主流代理内核工程对照

如果您把 Clash Verge Rev、FlClash、v2rayN、Hiddify 或 OpenClash 比作一辆汽车的“方向盘、仪表盘和中控台”，那么**代理内核（Core）才是真正在引擎盖下面运转的发动机**。不同客户端界面可能长得千差万别，只要底层驱动的是同一颗内核，它们对协议、DNS 和规则的解析能力就高度相通。

| 核心维度 | **Mihomo（原 Clash.Meta）** | **Xray-core** | **sing-box** |
|---|---|---|---|
| **生态定位** | 继承原版 Clash 生态，是目前中文订阅市场事实标准 | 专注于 VLESS / XTLS-Reality 与 VMess 的轻量化协议栈 | 新一代统一通用代理平台，面向桌面、移动及嵌入式网关 |
| **典型上层客户端** | Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、OpenClash、Nikki | v2rayN、v2rayNG、PassWall2 | sing-box 官方全端、Hiddify、Karing、HomeProxy、NekoBox |
| **配置文件语言** | **YAML**（支持强大正则代理组 `url-test`/`fallback` 与 `MRS` 二进制规则） | JSON 节点数组（通常由界面或第三方转换生成多出站路由） | 强规范化 **JSON**（结构统一，解析速度快、内存占用极低） |
| **协议兼容广度** | 极广：SS、VMess、VLESS(Reality)、Trojan、Hysteria 2、TUIC、AnyTLS 等 | 专注于 SS、VMess、VLESS(XTLS/Reality)、Trojan 等核心标准 | 极广：覆盖现代主流协议并原生支持多形态混合入站/出站 |
| **消费选型建议** | **大多数机场订阅用户首选**，因为 90% 开放第三方导入的机场原生提供 YAML | 适合喜欢直白管理单节点、频繁微调 Xray 参数的进阶玩家 | 适合追求超低内存占用（如低配路由器 HomeProxy）或跨平台统一格式人群 |

---

## 二、五大主流代理协议特性与现实网络约束

在 34 家机场档案以及 24 张实测/解锁截图中，出现频率最高的协议一共有五种。理解它们的原理和短板，能帮您避开不少连接挫折：

### 2.1 Shadowsocks (SS) 与 SS-2022

- **工作特征**：历史最悠久、生态兼容性近乎 100% 的轻量级对称加密代理协议。在本站 `2026-08-11` 批次 16 张 PNG 测速原图中，有 **14 家品牌**（包含光速云、星岛梦、飞猫云、U1S1、一翻云等）的测试节点显示采用 `Shadowsocks`。
- **消费提醒**：虽然经常在部分技术文章里看到“SS 太老了不能用了”，但在中转及专线（IPLC/IEPL）架构的掩护下，现代 AEAD 加密套件的 Shadowsocks 依然广泛稳定服役，且加密计算开销极低，对老旧手机、路由器 CPU 极为友好。

### 2.2 VLESS（配合 TLS / WebSocket / Reality）

- **工作特征**：极度精简的无状态传输协议，去除了早期 VMess 冗余的内置加密头部，把传输安全性直接交由标准 TLS 或创新的 `XTLS-Reality` 完成，降低握手开销与特征识别率。在本站档案中，光速云、微风网络、大佬云、速界、光年梯、云界线、神行加速、环球梯、梯子云等多家品牌均明确记载支持 VLESS（快狸与宇宙云测速图也显式展示 `VLESS`）。
- **消费提醒**：**老旧原版 Clash 内核不支持 VLESS**！只要您的机场节点里包含 VLESS，客户端必须选用基于 Mihomo、Xray 或 sing-box 的现代软件。

### 2.3 Trojan

- **工作特征**：将代理数据流直接伪装成常规互联网 HTTPS (TLS 443) 网页访问，并在验证失败时可回落展示正常网页响应。在本站档案中，唯兔云、全球云、一翻云等均列有 Trojan 支持。
- **消费提醒**：高度依赖设备本地精确时钟；若手机/电脑系统时间比标准 UTC 时间快或慢超过 90 秒，Trojan 节点会瞬间全部报握手超时。

### 2.4 Hysteria 2（基于 QUIC / UDP）

- **工作特征**：彻底抛弃传统 TCP 拥塞控制算法，底层直接运行在 Google 主导的 QUIC (UDP) 之上，结合服务端/客户端协商带宽速率，在跨国高丢包公网直连环境下拥有极强的抗抖动拉满能力。
- **消费提醒**：对**运营商 UDP QoS 策略极其敏感**。如果您所处的地区宽带、公司内网或校园网在晚间对高频大流量 UDP 连接进行限速或丢包打压，Hysteria 2 的体验可能会急转直下甚至彻底连不上，此时在客户端切换回基于 TCP 的 VLESS/Trojan/SS 节点往往立刻恢复。

### 2.5 AnyTLS（部分截图新现传输机制）

- **消费观测事实**：在光速云 `photo_2026-08-19_12-18-40.jpg` 的 70 节点测试截图末尾（第 61–70 行电信专列节点），`类型` 一栏明确出现了 `AnyTLS`。这意味着服务商在部分新批次节点中引入了新型 TLS 封装机制以适应复杂网络环境。遇到此类节点时，用户需要保持桌面或移动客户端核心处于较新版本（如最新稳定版 Mihomo 或 sing-box），以免本地核心因尚未合入对应协议补丁而漏掉该部分节点。

---

## 三、Base64、Clash YAML 与 sing-box JSON 订阅格式区别

当您在机场官网后台点击“复制订阅地址”时，实际上后台接口是根据客户端发出的 HTTP `User-Agent` 来动态决定返回哪一种格式文件的。常见三种格式对照如下：

| 订阅格式 | 内部数据结构特点 | 原生支持它的主流软件 | 格式不匹配时的典型报错 |
|---|---|---|---|
| **通用 Base64 节点串** | 将几十条 `ss://`、`vless://`、`trojan://` 链接换行拼接后做 Base64 编码，**不含任何分流规则** | v2rayN、v2rayNG、Shadowrocket、NekoBox | 如果机场只给 Base64 却被直接放进老版 Clash 导入，提示 YAML 解析失败 |
| **Clash / Mihomo YAML** | 完整包含 `proxies`（节点）、`proxy-groups`（策略组）与 `rules`（数千条分流规则）的树状文本 | Clash Verge Rev、FlClash、Clash Nyanpasu、Stash、OpenClash、Nikki | 缩进多一个空格或少一个短横线都会引起整份文件加载中断 |
| **sing-box JSON** | 严格符合 JSON Schema 的结构化 `inbounds`/`outbounds`/`route` 规则对象 | sing-box 官方客户端、HomeProxy、部分版本 Hiddify/Karing | 不允许出现任何多余逗号或注释文字（标准 JSON 语法） |

<details class="j-appendix">
<summary>展开查看：脱敏 Clash YAML 节点与策略组基本语法解剖（教你读懂机场发来的配置文件）</summary>

在日常排错时，用纯文本编辑器（如 VS Code 或记事本）打开一份正常的 Clash YAML 订阅文件，其实只要看懂顶层三大核心区块即可（以下全部字段为技术语法示例，不含任何真实密码或服务器 IP）：

```yaml
# 1. 节点定义区：每行一个代理服务器及其协议参数
proxies:
  - name: "香港示例节点-01"
    type: vless
    server: example-hk.invalid
    port: 443
    uuid: 00000000-0000-0000-0000-000000000000
    tls: true
    network: ws

# 2. 策略组区：决定界面上看到哪些分组以及如何自动选路
proxy-groups:
  - name: "手动切换"
    type: select
    proxies:
      - "自动优选"
      - "香港示例节点-01"
  - name: "自动优选"
    type: url-test
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    proxies:
      - "香港示例节点-01"

# 3. 路由规则区：从上到下逐行匹配，越靠前优先级越高
rules:
  - DOMAIN-SUFFIX,github.com,手动切换
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
  - MATCH,手动切换
```

核心排错逻辑：当您的某个软件死活走错路线时，检查第 3 区块 `rules` 里有没有更高优先级的直连或代理规则把流量提前截胡了；`MATCH` 永远必须放在最后一行作为兜底规则。

</details>

---

## 四、全库 34 家品牌协议记载与 28 款客户端内核映射

为了便于您根据“自己手头的内核软件”反查机场，或根据“机场声明的协议”挑选客户端，下方完整映射当前数据库中的协议记录与客户端核心分布：

### 4.1 活跃品牌档案协议与线路总表

| 品牌档案 | 资料线路声明 | 资料涉及协议 | 原始网络摘要 |
|---|---|---|---|
| #01 [光速云](/brands/guangsuyun/) | IEPL / IPLC / 内网专线 | VLESS | 资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来 |
| #02 [暮光加速](/brands/twilight/) | BGP | 待核 | 品牌资料称BGP智能调度及专线级出口，未统一给出协议 |
| #03 [飞猫云](/brands/flycat/) | 待核 | 待核 | 资料强调亚太及欧美节点；协议与具体线路未统一标注 |
| #04 [微风网络](/brands/breezenet/) | IEPL | VLESS | 资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传 |
| #05 [大佬云](/brands/dalaoyun/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #06 [星岛梦](/brands/xingdaomeng/) | IEPL | 待核 | 资料列IEPL、1倍流量、多个地区；具体协议未统一给出 |
| #07 [极连云](/brands/jilianyun/) | IEPL | 待核 | 资料列IEPL，2024年运营；具体协议未标注 |
| #08 [速界](/brands/speedworld/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #09 [隐形人](/brands/invisible/) | IPLC / 直连 | 待核 | 资料列IPLC；协议未标注 |
| #10 [U1S1](/brands/u1s1/) | IPLC | 待核 | 资料列IPLC、2025年运营、2000Mbps标称带宽 |
| #11 [唯兔云](/brands/weitu/) | IPLC | Trojan | 资料列IPLC、Trojan及1倍流量 |
| #12 [光年梯](/brands/guangnianti/) | IEPL | VLESS | 资料列IEPL、VLESS，2025年运营 |
| #13 [快狸](/brands/kuaili/) | 待核 | VLESS | 资料列内网穿透专线、VLESS及多地区 |
| #14 [二猫云](/brands/ermaoyun/) | IEPL | VLESS | 资料列IEPL、VLESS及多设备宣传 |
| #15 [Roxi](/brands/roxi/) | IEPL | 待核 | VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益 |
| #16 [小明 Cloud](/brands/xiaoming-cloud/) | 待核 | VLESS | 资料列内网穿透专线、VLESS、多个地区；香港及新加坡Gomami线路资料 |
| #17 [无忧链接](/brands/worryfree/) | 直连 | 待核 | 资料称无倍率、不限速及覆盖香港、新加坡、日本、美国；协议未给 |
| #18 [Firefly](/brands/firefly/) | IPLC | VLESS | 资料列IPLC、VLESS及港新日美原生IP宣传 |
| #20 [灵猫网络](/brands/civetnet/) | 待核 | 待核 | 资料列1倍流量与多地区；协议未标注 |
| #21 [一翻云](/brands/yifanyun/) | IEPL | VLESS / Shadowsocks / Hysteria 2 | 品牌资料列IEPL、住宅IP、Hysteria 2、VLESS-Reality、Shadowsocks |
| #22 [SOGO云](/brands/sogoyun/) | IEPL / BGP | VLESS | 资料列IEPL、BGP、VLESS、15个国家和地区 |
| #23 [可信云](/brands/kexinyun/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #24 [闪跃](/brands/flashleap/) | IPLC | 待核 | 品牌资料列IPLC、骨干网及原生IP宣传；协议未标注 |
| #25 [全球云](/brands/globalcloud/) | IEPL / IPLC / BGP / 中转 | Shadowsocks / Trojan | 资料列IPLC/IEPL中转、Trojan/Shadowsocks及60+节点宣传 |
| #26 [闪电鼠](/brands/shandianshu/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #27 [云界线](/brands/yunjiexian/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #28 [榴莲云](/brands/liulianyun/) | IEPL | 待核 | 资料列IEPL，2024年运营；协议未统一提供 |
| #29 [神行加速](/brands/shenxing/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #30 [环球梯](/brands/huanqiuti/) | IEPL | VLESS | 资料列IEPL、VLESS，2024年运营 |
| #31 [梯子云](/brands/tiziyun/) | IEPL | VLESS | 资料列IEPL、VLESS、60+节点、2Gbps+及500Mbps高峰冗余宣传 |

### 4.2 全部 28 款代理客户端核心归属全表

| 客户端档案 | 支持系统 | 关联核心 | 功能事实摘要 |
|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Windows、macOS、Linux | Mihomo (Clash.Meta) | 桌面图形客户端，项目说明支持Windows、macOS与Linux；原资料记录Mihomo、规则及TUN。 |
| [v2rayN](/clients/v2rayn/) | Windows、macOS、Linux | Xray / sing-box | 项目说明支持Xray、sing-box等核心及三大桌面平台；具体协议按选用核心与版本核对。 |
| [FlClash](/clients/flclash/) | Windows、Android、macOS、Linux | Mihomo (Clash.Meta) | 原仓库chen08209/FlClash本次访问跳转至concord-net/FlClash；保留原地址供历史教程识别。 |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows、macOS、Linux | 见官方说明 | 原资料记录桌面配置管理及多内核；各核心与平台的具体发行资产以项目版本为准。 |
| [Hiddify、Hiddify App](/clients/hiddify/) | Windows、Android、iOS/iPadOS、macOS、Linux | Xray / sing-box | 项目资料列出sing-box、Xray及多种协议支持；具体功能以平台发行版为准。 |
| [Karing](/clients/karing/) | Windows、Android、iOS/iPadOS、macOS、Linux | sing-box | 项目说明支持Clash/sing-box路由规则；原资料将其列为sing-box系跨平台客户端。 |
| [Clash Mi](/clients/clash-mi/) | Windows、Android、iOS/iPadOS、macOS、Linux | Mihomo (Clash.Meta) | 项目名称及说明明确覆盖上述五类系统；具体发布包和系统要求以版本为准。 |
| [Mihomo Party、Clash Party](/clients/clash-party/) | Windows（原资料）；macOS、Linux安装包需按发行版核对 | 见官方说明 | 本次核验项目已使用Clash Party名称，官方发布页仍可见发布记录。旧名称保留为别名。 |
| [v2rayNG](/clients/v2rayng/) | Android | Xray / v2ray | 项目说明为Android客户端，支持Xray及v2fly核心；不要与桌面v2rayN混同。 |
| [Clash Meta for Android、CMFA](/clients/clash-meta-for-android/) | Android | 见官方说明 | 官方仓库说明为Android规则隧道应用；包名com.github.metacubex.clash.meta。 |
| [NekoBox for Android、NekoBox](/clients/nekobox-android/) | Android | 见官方说明 | 原项目于2026-11-21归档；原资料亦记录其同名Google Play版本被第三方控制的警告。 |
| [SFA、sing-box for Android](/clients/sing-box-android/) | Android | sing-box | 官方客户端目录确认Android入口；配置与协议应按sing-box文档及实际版本核对。 |
| [Shadowrocket、小火箭](/clients/shadowrocket/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 见官方说明 | App Store产品页已核对；软件是网络工具，不附送机场服务或节点。 |
| [Stash](/clients/stash/) | iOS/iPadOS（原资料）；Apple TV等以商店为准 | 见官方说明 | App Store产品页已核对；具体协议、覆写及平台支持参考对应版本。 |
| [Quantumult X、圈X、圈 X](/clients/quantumult-x/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 见官方说明 | App Store产品页已核对；原资料记录高级规则、重写、脚本功能。 |
| [Surge 5、Surge iOS](/clients/surge-ios/) | iOS/iPadOS | 见官方说明 | App Store产品页已核对；原资料记录应用内购买，具体授权和功能按地区与版本核对。 |
| [SFI、sing-box（SFI）](/clients/sing-box-ios/) | iOS/iPadOS | 见官方说明 | 官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复 |
| [Streisand](/clients/streisand/) | iOS/iPadOS | 见官方说明 | App Store产品页已核对；原资料列举VLESS、VMess、Trojan及Hysteria等，具体版本支持需确认。 |
| [Potatso](/clients/potatso/) | iOS/iPadOS（原资料） | Mihomo (Clash.Meta) | 本次商店资料称其兼容Mihomo(Clash)，并列出月订阅、年订阅或一次性购买；原旧协议描述作为历史资料。 |
| [OneClick](/clients/oneclick/) | iOS/iPadOS（原资料）；其他Apple设备以商店为准 | 见官方说明 | 商店资料列出Shadowsocks、Trojan、VMess等；原资料还记录订阅链接能力，须按版本核对。 |
| [Surge Mac](/clients/surge-mac/) | macOS | 见官方说明 | 官方网站提供Mac版本发布说明，官方购买FAQ明确Mac版并非Mac App Store分发。 |
| [SFM、sing-box for macOS](/clients/sing-box-macos/) | macOS | 见官方说明 | 官方Apple平台文档列出SFM，具体安装方式与CPU架构以官方文档和发布资产为准。 |
| [v2rayA](/clients/v2raya/) | Linux、部分路由与网关（原资料）；项目亦列Windows、macOS | Xray | 项目说明为Web客户端，涉及Xray系核心及Linux、Windows、macOS；各平台透明代理能力需按文档确认。 |
| [sing-box for Desktop、SFW、SFL（名称按发行版核实）](/clients/sing-box-desktop/) | Linux（原资料）；官方目录另列Windows | 见官方说明 | 本次官方图形客户端目录已明确列出Windows及Linux的Desktop入口。 |
| [OpenClash](/clients/openclash/) | OpenWrt | Mihomo (Clash.Meta) | 项目说明为OpenWrt的Clash客户端；原资料记录Mihomo/Clash规则代理及透明代理。 |
| [PassWall2、luci-app-passwall2](/clients/passwall2/) | OpenWrt | Xray / sing-box | 项目说明为OpenWrt LuCI代理应用；原资料记录Xray、sing-box及访问控制。 |
| [Nikki、luci-app-nikki](/clients/nikki/) | OpenWrt | Mihomo (Clash.Meta) | 本次项目README列出OpenWrt不低于24.10、Linux内核不低于5.13及firewall4。 |
| [HomeProxy](/clients/homeproxy/) | OpenWrt/ImmortalWrt环境（具体固件需核实） | sing-box | 项目说明定位ImmortalWrt，明确ARM64/AMD64；不能将其描述为适配全部OpenWrt设备。 |

---







<!-- ENRICHED_AKGI_10K_V1 -->

## 五、全库 28 款代理客户端内核归属、协议支持与研究摘要全景档案

本节完整收录 28 款代理客户端的底层内核、系统覆盖与核心排障问答，方便读者快速判断自己手中的软件究竟能解析哪些协议与 YAML 特性。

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

## 六、常见八大代理协议工程参数与宽带环境适配对照表

| 协议名称 | 传输层基础 | 时钟精度要求 | 抗运营商 UDP QoS 能力 | 旧版 Clash 兼容 | 适用场景判断 |
|---|---|---|---|---|---|
| Shadowsocks / SS2022 | TCP + UDP | 低 | 强（TCP为主体） | 全版本兼容 | IPLC/IEPL 专线与国内中转后端最稳定承载协议 |
| Trojan | TCP + TLS 1.3 | 需基本准确 | 强 | 兼容（不含新扩展） | 企业严控防火墙（仅放行 443 端口）伪装首选 |
| VMess | TCP/WS + TLS | 极高（误差<=90秒） | 强（WS/TCP模式） | 兼容 | 早期 V2Ray 生态历史节点，排障优先对时 |
| VLESS + XTLS-Vision / Reality | TCP + TLS 伪装 | 需基本准确 | 强 | 需 Mihomo / sing-box | 现代直连与高抗封锁场景主流高效率协议 |
| Hysteria 2 | UDP + QUIC | 低 | 弱（易遭局部运营商限速） | 仅 Mihomo / sing-box | 高丢包公网直连救场协议，须配 TCP 备胎 |
| TUIC v5 | UDP + QUIC | 低 | 弱至中 | 仅 Mihomo / sing-box | 低延迟并发复用优秀，适合流媒体与日常多请求 |
| AnyTLS | TCP + TLS 多路复用 | 需基本准确 | 强 | 仅最新版 Mihomo/sing-box | 新兴高并发抗特征协议，使用前必查软件版本 |
| WireGuard (含 Warp) | UDP 内核态隧道 | 低 | 中 | Mihomo 原生 / sing-box | 落地流媒体二次转发与异地安全组网常见方案 |

## 常见问题解答

### Mihomo（Clash.Meta）、Xray 和 sing-box 哪个内核最好？

没有绝对最好，只有场景分工。Mihomo 在 Clash YAML 分流生态下最为成熟且支持几乎全部新协议；Xray 在 VLESS/XTLS-Reality 核心支持上最为直接轻快；sing-box 以统一 JSON 架构和低内存占用在跨平台与 OpenWrt 新固件中表现突出。

### 为什么老版 Clash for Windows 早就不能用了，很多人还在搜它？

原版 Clash 内核于 2023 年底归档停止维护，既无法解析近年来机场广泛部署的 VLESS、Hysteria 2 与 AnyTLS 等协议，也不再获得安全漏洞修复。请直接切换至 Clash Verge Rev、FlClash 或 Clash Nyanpasu 等活跃替代品。

### VLESS 协议和传统的 Shadowsocks (SS) 协议在消费时有什么实际感知差异？

在本站 2026-08-11 测速图包中，16 家中有 14 家（含光速云、星岛梦、飞猫云等）仍以 Shadowsocks 展示测速，而快狸、宇宙云及微风/无忧/光速云部分组显示 VLESS/AnyTLS。只要在现代 Mihomo 或 sing-box 客户端下运行，两者的加密安全性与日常速率更多取决于后端线路质量，而非协议名称本身。

### Hysteria 2 协议为什么在部分地区跑得特别快，在另一部分宽带却极易断流？

Hysteria 2 基于 QUIC (UDP) 协议并采用主动拥塞控制机制，在传统 TCP 高丢包环境下往往能强力拉满带宽；但部分省份或高校运营商在晚高峰会对持续高并发 UDP 流量实施严格 QoS 限速或阻断，导致反而不如标准 TCP/TLS 稳定。

### 什么是“订阅格式不兼容”，Base64、Clash YAML 和 sing-box JSON 能通用吗？

不能直接混用。Base64 仅是一行行编码后的纯节点参数列表（给 v2rayNG/Shadowrocket 用）；Clash YAML 包含完整的代理组与分流规则（给 Clash Verge Rev/Stash/OpenClash 用）；sing-box JSON 是结构化对象（给 sing-box/HomeProxy 用）。

### 机场写着支持 Trojan 协议，我用 iOS 的 Shadowrocket 能连吗？

Trojan 是非常成熟的标准协议，Shadowrocket 早已原生支持。但前提依然是您能够从该机场官网获取到合法可用的节点链接或标准订阅地址，而不是被锁定在仅限自研客户端内。

### 为什么截图里光速云 70 节点测试会出现一个叫 AnyTLS 的类型？

随着传输协议演进，部分服务商开始尝试引入如 AnyTLS 等新型增强传输层以应对特定网络识别特征。遇到这类新协议时，只有紧跟上游升级的现代 Mihomo / sing-box 客户端（如新版 Clash Verge Rev 或测试版核心）才能正确识别解析。

### 我在路由器安装 OpenClash 时提示要选择“Meta 内核”还是旧内核，应该选哪个？

必须选择并升级至最新的 Mihomo（Meta）内核。旧版原版 Clash 内核早已停止更新且缺少对现代协议和 MRS 二进制规则集的支持，几乎无法流畅跑通现行多数机场订阅。

### 自己写 Clash 扩展覆写规则时，如果不小心写错了 YAML 缩进会怎么样？

YAML 语法对空格缩进极其敏感（只能用两个空格，绝不能混用 Tab 制表符）。一旦缩进对齐错误，客户端在重新加载配置时会直接弹出 `yaml: line xx: did not find expected key` 语法报错并拒绝切换，按行号修改对齐即可。

### 同一家机场同时下发 VLESS 和 Shadowsocks 节点时，普通用户该选哪个？

在支持现代内核的客户端下，两者均可用；通常先利用本地自动延迟测试组对比连通率和晚高峰实际打开速度，哪个稳选哪个。若您的设备正好运行在老旧路由器或受限终端上不支持 VLESS，则保留 Shadowsocks/Trojan 节点可保证最高兼容度。

