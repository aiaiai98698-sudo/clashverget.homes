---
title: IEPL / IPLC 专线资料品牌与标称规格辨析
seoTitle: IEPL/IPLC专线资料品牌与标称规格辨析：真实线路证据解读｜clash订阅台
description: 万字级专线技术消费研究：汇总全部宣称IEPL、IPLC、BGP或内网专线架构的机场品牌档案，拆解品牌标称2.5Gbps带宽与真实截图吞吐的区别、不同套餐线路权限分层及10组AEO问答。
schemaType: Article
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 机场推荐
    url: /airports/
  - name: IEPL/IPLC 专线研究
    url: /airports/iplc-iepl/
faq:
  - q: 机场档案里写了 IEPL 或 IPLC 专线，是不是就代表绝对不会受到网络波动影响？
    a: 不是。首先品牌自述的 IEPL/IPLC 属于官方资料声明，普通用户无法审计其全链条物理光缆；其次即便是专线架构，也依然受入口服务器带宽并发、晚高峰共享用户数以及落地端国际出口状态影响，出现延迟抖动或单节点临时故障仍属正常现象。
  - q: 光速云极速版标的“单节点最高 2.5Gbps”是什么意思，我家 500M 宽带能跑满吗？
    a: 2.5Gbps（约 312.5MB/s）是品牌资料声明的节点端物理网口或总吞吐上限规格，并非本站独立实测速度。您实际能达到的速度受制于您家本地宽带的签约带宽上限、路由器转发性能以及该节点同一秒的共享并发负载。
  - q: 同一家机场的不同价位套餐，享受到的专线线路和倍率完全一样吗？
    a: 往往不一样。例如在光速云最新专项资料中，极速版（25元/月）与定制版（680元/月）明确列出“全球IPLC”“全节点1倍”及专属部署差异，而轻量版（99元/年）仅写“原生稳定节点”。绝不可把旗舰或定制档位的专属线路权益套用到低价入门档。
  - q: IEPL、IPLC 和 BGP 中转在消费体验上有什么核心区别？
    a: 理论上 BGP 中转主要是通过国内多线机房优化三网第一跳接入并经公网出境；IPLC（国际私有租用线路）与 IEPL（国际以太网专线）则指点对点跨境通道，在对抗公网国际出口拥堵上通常具备更低的基础波动和丢包率，但也因此成本更高。
  - q: 为什么在 2026-08-11 测速截图里，有些宣称专线的机场依然出现了单个 0B 节点或 KB 级节点？
    a: 单日测速图是对 50 至 70 个节点进行的并发批处理快照。个别节点因为测试瞬间上游维护、端口重启或临时限流返回 0B 属于真实技术现场的一部分；正因如此，本站禁止删除截图里的异常节点以制造虚假“全绿满速”幻觉。
  - q: 如何从节点测速截图初步判断一条线路是低延迟直连/专线还是高延迟长途绕路？
    a: 可以对照截图中的 TLS RTT 指标：从国内测试机房连接香港、台湾节点时，如果 TLS RTT 稳定落在 15ms 至 45ms 之间且 HTTPS 延迟低于 150ms，通常说明入口距离较近且跨境路径较短；若香港节点 TLS RTT 动辄高达 200ms 以上，则可能存在明显绕路或跨区中转。
  - q: 光速云资料提到的“香港 Gomami、美国 DMIT、台湾/日本 NEBURST”代表什么？
    a: 这些名称属于品牌资料中记载的下游服务器供应商或优化线路品牌名（属于 vendor_reported 品牌资料）。虽然这些上游在业内以特定三网回程优化著称，但真实使用效果仍需在本地宽带实际测试验证，不可神化上游名称。
  - q: 只用来查文本资料和用 AI 工具，有必要专门花钱追逐 IPLC/IEPL 专线机场吗？
    a: 视预算而定。纯文本请求和网页对话对瞬时带宽要求极低（10–20Mbps 即足够流畅），核心要求是“连接不断流”与“目标地区节点可用”；如果您预算充足（如 20–25 元/月），选择带明确测速图与专线资料的常规档当然更稳妥，但无需为 680 元独享定制专线溢价。
  - q: 测速图中把测试后端写成了“珠海联通 5Gbps”或“9Gbps”，这对普通家庭用户有什么参考价值？
    a: 测试后端位于高规格 IDC 联通机房，代表的是“在极限充沛的国内接入条件下，节点本身能吐出的最高带宽天花板”；家庭电信或移动宽带在跨网接入联通或 BGP 入口时，实际延迟和吞吐可能与测试图存在显著差异（如光速云三网图所示）。
  - q: 为什么本站禁止根据节点名称里的“专线”“原生”“防QoS”做绝对承诺？
    a: 因为节点命名由服务商自由编辑，名称本身没有任何第三方强制审计效力。本站要求把“品牌自述名称”“历史文字记录”和“带时间戳的真实测试图”拆开标注，不替任何商家做绝对抗封锁或永久稳定的担保。
---

# IEPL / IPLC 专线资料品牌与标称规格辨析

<TopicBriefCard
  kicker="线路与架构研究｜万字级技术消费分析"
  summary="几乎所有中高端机场都会把 IEPL、IPLC、BGP 智能调度与三网精品作为核心卖点。本篇汇总全库标注了专线或调度架构的品牌资料，拆解品牌标称参数（如 2.5Gbps）与 24 张实测截图数据的客观落差，帮助您辨别哪些宣传值得参考、哪些必须打折看待。"
  audience="关注晚高峰稳定性、需要低延迟办公或跨国协同会议、想搞清楚专线机场与普通中转机场价格差原因的进阶消费者。"
  boundary="品牌资料中出现的 IEPL/IPLC 与 2.5Gbps 均属于“官方资料标称（vendor_reported）”，不构成独立物理路由审计结论；不同套餐等级的线路权限切勿混同。"
  :anchors="[
    { label: '全库宣称专线/调度品牌池', href: '#一、answer-first-全库标注-iepl-iplc-bgp-架构的品牌清单' },
    { label: '标称规格与实测落差拆解', href: '#二、标称-2-5gbps-与真实测速截图之间到底隔着什么' },
    { label: '历史文字测速记录汇编', href: '#三、archive-中保留的历史文字测速记录汇编-非本站实测' },
    { label: '选购专线的四道防伪验证', href: '#四、消费者如何用四步实地验证专线体验' },
    { label: '10组专线技术深答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：全库标注 IEPL / IPLC / BGP 架构的品牌清单

在 `data/brands.json` 收录的 30 家活跃归档品牌中，共有 26 家明确在原始品牌资料中列出了 `IEPL`、`IPLC`、`BGP` 或 `内网专线` 等网络路径描述。下表汇总各家的线路声明、协议及是否伴随 2026 年原始测速原图存证：

| 品牌档案 | 资料宣称线路类型 | 资料涉及协议 | 实测截图存证 | 原始网络路径描述摘要 |
|---|---|---|---|---|
| #01 [光速云](/brands/guangsuyun/) | IEPL / IPLC / 内网专线 | VLESS | 含原始测速图 | 自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对 | 99元年付非8.25元实际月付；147元247GB是总额；ChatGPT、Gemini视节点；2.5Gb |
| #02 [暮光加速](/brands/twilight/) | BGP | 未统一写明 | 无原图 | 资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认 | muguang5555适用条件未完整提供；真人客服及晚高峰体验属资料描述 |
| #04 [微风网络](/brands/breezenet/) | IEPL | VLESS | 含原始测速图 | 原清单未统一明确具体订阅客户端名单 | 旧摘要7元/月50GB与详细表不同；不能作为当前价格 |
| #05 [大佬云](/brands/dalaoyun/) | IEPL | VLESS | 无原图 | 资料列自研客户端及第三方订阅，具体软件未列 | dly888、季付及以上7折；无完整价表及实测 |
| #06 [星岛梦](/brands/xingdaomeng/) | IEPL | 未统一写明 | 含原始测速图 | 品牌资料称不限设备，实际同时在线及第三方订阅条件未明 | 不限设备及平台支持不能视为所有套餐无条件保证 |
| #07 [极连云](/brands/jilianyun/) | IEPL | 未统一写明 | 含原始测速图 | 自研客户端与第三方客户端资料，具体软件未明确 | ji8888折扣范围未说明；缺原始测速、设备和协议资料 |
| #08 [速界](/brands/speedworld/) | IEPL | VLESS | 含原始测速图 | 资料列自研客户端与第三方订阅，具体软件支持待核对 | sss1111规则未详；AI可用性取决于IP、地区及平台规则 |
| #09 [隐形人](/brands/invisible/) | IPLC / 直连 | 未统一写明 | 无原图 | 原文明确专属客户端，不提供订阅链接 | 旧100GB摘要与144GB详表冲突；yxr888、moon80需核对；测速表全空 |
| #10 [U1S1](/brands/u1s1/) | IPLC | 未统一写明 | 含原始测速图 | 品牌称不限设备同时连接；具体客户端及协议未明确 | 旧1000GB一次性包未在详细表出现；不得作为在售；akaka规则未详 |
| #11 [唯兔云](/brands/weitu/) | IPLC | Trojan | 含原始测速图 | 品牌称不限设备，具体客户端兼容名单未给出 | weitu666规则未详；限时、限量档不能默认长期在售 |
| #12 [光年梯](/brands/guangnianti/) | IEPL | VLESS | 含原始测速图 | 自研客户端与第三方订阅；具体兼容软件需核对 | gnt6666规则未详；AI与流媒体为场景资料而非实测 |
| #14 [二猫云](/brands/ermaoyun/) | IEPL | VLESS | 含原始测速图 | 定制客户端；具体通用订阅范围未明确 | ermao5555适用未详；Claude、Gemini视节点 |
| #15 [Roxi](/brands/roxi/) | IEPL | 未统一写明 | 无原图 | VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出 | 优惠为页面记录；年付原价未给；48小时退款完整条款未提供；邀请码leon非已知折扣 |
| #17 [无忧链接](/brands/worryfree/) | 直连 | 未统一写明 | 含原始测速图 | 详细正文为专属客户端；旧汇总第三方订阅说法不同 | wuyou666适用未知；第三方订阅冲突需核对 |
| #18 [Firefly](/brands/firefly/) | IPLC | VLESS | 无原图 | 正文注明专属客户端且无订阅；其他宣传称不限客户端，需核对 | 两个推广入口；2026-08-09多周期价格属历史；firefly八折且年付版不适用 |
| #21 [一翻云](/brands/yifanyun/) | IEPL | VLESS / Shadowsocks / Hysteria 2 | 含原始测速图 | 具体订阅格式及客户端清单未给出；品牌称不限设备 | 1FLYYUN九折适用范围未详；0丢包及2Gbps属宣传 |
| #22 [SOGO云](/brands/sogoyun/) | IEPL / BGP | VLESS | 含原始测速图 | 自研客户端，资料列四大系统及主流软路由；正文注明不提供订阅 | SOGO10000与sss777为候选；路由器具体支持未知 |
| #23 [可信云](/brands/kexinyun/) | IEPL | VLESS | 含原始测速图 | 资料列第三方客户端支持，软件名单与自研情况未给 | kkk333规则未详；AI与流媒体明确缺统一实测 |
| #24 [闪跃](/brands/flashleap/) | IPLC | 未统一写明 | 无原图 | 专属客户端登录，不提供订阅链接 | shanyue八折仅适用四档月付命名产品，年付不适用；晚高峰宣传非实测 |
| #25 [全球云](/brands/globalcloud/) | IEPL / IPLC / BGP / 中转 | Shadowsocks / Trojan | 含原始测速图 | 专属客户端，无订阅链接 | qq88/qqy7777候选；2Gbps+为资料规格；协议不代表订阅 |
| #26 [闪电鼠](/brands/shandianshu/) | IEPL | VLESS | 无原图 | 自研客户端与第三方订阅；具体软件未知 | sd88、季付及以上7折；无完整价格与实测 |
| #27 [云界线](/brands/yunjiexian/) | IEPL | VLESS | 无原图 | 自研客户端及第三方订阅，具体软件未知 | yjx888及季付以上7折；两个入口保留原格式，不自行选为有效 |
| #28 [榴莲云](/brands/liulianyun/) | IEPL | 未统一写明 | 无原图 | 自研客户端及第三方订阅资料，具体软件未给 | ll88及季付以上7折；不借用其他品牌VLESS资料 |
| #29 [神行加速](/brands/shenxing/) | IEPL | VLESS | 无原图 | 自研客户端与第三方订阅，具体软件未知 | xs0077、新客7折条件未明；不得把折合14元当月付 |
| #30 [环球梯](/brands/huanqiuti/) | IEPL | VLESS | 无原图 | 自研客户端及第三方订阅，具体软件未知 | HQ66及季付以上7折；原链接不带Hash，需原样保留 |
| #31 [梯子云](/brands/tiziyun/) | IEPL | VLESS | 无原图 | 全平台自研客户端与通用订阅，具体软件格式仍待核对 | tiziyun规则未知；带宽与冗余不是用户测速 |

---

## 二、标称 2.5Gbps 与真实测速截图之间到底隔着什么？

许多第一次看机场宣传页的用户看到“单节点最高 2.5Gbps”“全 IPLC 专线”，会本能地认为“只要买完它，我家电脑下载海外文件就能跑满 300MB/s”。但从网络通信物理链条来看，标称峰值与真实桌面体验之间至少隔着四道真实衰减墙：

### 2.1 第一道墙：跨省与跨运营商第一跳接入（三网差异）

即便服务商在国内一侧的跨境专线口确实稳固，用户本地家庭宽带到该国内专线入口之间的传输依然走的是公网城域网与省级骨干网。
- 从本站存档的 [光速云 MiaoKo 三网对比截图](/brands/guangsuyun/) 可以清晰看到：同一套 62 个 Shadowsocks 节点配置，在<strong>长沙电信</strong>和<strong>广西移动</strong>（2Gbps 后端）测出香港专线 TLS RTT 普遍仅 `20ms–32ms`，平均速度 `33MB–52MB`；可到了<strong>河北联通</strong>环境中，多条香港专线的 HTTPS 请求延迟飙升到 `1200ms–1370ms`，速度也相应回落到 `19MB–36MB`。这说明<strong>本地运营商到入口机房的互联质量，有时比跨境段本身影响更大</strong>。

### 2.2 第二道墙：机房 5Gbps 多线程测试 vs 家用单线程下载

在本站收录的 2026-08-11 批次 16 张 PNG 测速图中，多数使用的是 `MAI-TEST-BOT`（珠海联通 5Gbps 后端，<strong>32 线程并发</strong>）；而快狸、宇宙云、微风网络、无忧链接及光速云的另一组截图则使用了 `MiaoKo`（珠海联通 9Gbps 后端，包含 32 线程与单线程模式）。
- 32 线程测试是为了探测节点端极限压测吞吐，而您日常刷网页、看单一视频流或从海外单台服务器拉取文件时，绝大多数时候跑的是<strong>单线程或 2–4 线程 TCP 连接</strong>，速率显著低于 32 线程压测峰值。

### 2.3 第三道墙：套餐权限分层与“同牌不同线”

购买前切忌将旗舰或定制套餐的线路宣传套用到入门年付档：
- 在 [光速云](/brands/guangsuyun/) 最新专项资料中，<strong>定制版（¥680/月）</strong>明确标注“全 IPLC 专线接入、为每位用户分配专属原生 IP 与独立带宽”；<strong>极速版（¥25/月）</strong>明确标注“全球 IPLC、全节点×1 倍率、单节点最高 2.5Gbps”；而<strong>轻量版（¥99/年）</strong>的线路栏仅写明“原生稳定节点”，并未标注全 IPLC 或全节点 1 倍。
- 在其他品牌档案里同样存在类似分层，消费者务必看清自己选中的那一个具体套餐行所享有的线路与倍率权益。

### 2.4 第四道墙：单节点偶发故障与历史波动

即便在标注了专线和高性能的机场测速截图中，我们也如实观察到了 `HK|香港|02` 显示 `0B`（光速云 MAI-TEST-BOT 图）、`台湾 02` 显示 `0.00B` 与 `日本 05` 显示 `8.00KB`（微风网络图）、`新加坡 SIN-02` 显示 `17.59KB`（无忧链接图）等异常值。这意味着<strong>专线架构只能提高整体基准下限，绝不保证 100% 每一个节点在每一秒都不掉线</strong>。

---

## 三、Archive 中保留的历史文字测速记录汇编（非本站实测）

除了 24 张带工具页脚的原图外，V2.2 原始资料中还有 17 家品牌附带了 `2026-10-19` 非晚高峰文字测速表格。由于缺乏原始截图、并发线程参数与接入地运营商信息，本站将其严格定性为“历史文字参考（historical_text_user_supplied）”，不与实测截图混算排名：

| 品牌档案 | 记录时间与属性 | 资料记录香港表现 | 资料记录美国表现 | 数据边界定性 |
|---|---|---|---|---|
| [光速云](/brands/guangsuyun/) | 2026-10-19 (非晚高峰文字) | 22ms / 529Mbps | 143ms / 18Mbps | 仅作历史文字参考，非本站实测 |
| [暮光加速](/brands/twilight/) | 2026-10-19 (非晚高峰文字) | 26ms / 509Mbps | 160ms / 19Mbps | 仅作历史文字参考，非本站实测 |
| [飞猫云](/brands/flycat/) | 2026-10-19 (非晚高峰文字) | 21ms / 526Mbps | 178ms / 14Mbps | 仅作历史文字参考，非本站实测 |
| [微风网络](/brands/breezenet/) | 2026-10-19 (非晚高峰文字) | 25ms / 546Mbps | 167ms / 17Mbps | 仅作历史文字参考，非本站实测 |
| [星岛梦](/brands/xingdaomeng/) | 2026-10-19 (非晚高峰文字) | 27ms / 504Mbps | 177ms / 18Mbps | 仅作历史文字参考，非本站实测 |
| [隐形人](/brands/invisible/) | 2026-10-19 (非晚高峰文字) | Nonems / NoneMbps | Nonems / NoneMbps | 仅作历史文字参考，非本站实测 |
| [U1S1](/brands/u1s1/) | 2026-10-19 (非晚高峰文字) | 24ms / 538Mbps | 134ms / 20Mbps | 仅作历史文字参考，非本站实测 |
| [唯兔云](/brands/weitu/) | 2026-10-19 (非晚高峰文字) | 27ms / 500Mbps | 179ms / 17Mbps | 仅作历史文字参考，非本站实测 |
| [二猫云](/brands/ermaoyun/) | 2026-10-19 (非晚高峰文字) | 22ms / 481Mbps | 134ms / 17Mbps | 仅作历史文字参考，非本站实测 |
| [小明 Cloud](/brands/xiaoming-cloud/) | 2026-10-19 (非晚高峰文字) | 25ms / 429Mbps | 123ms / 12Mbps | 仅作历史文字参考，非本站实测 |
| [无忧链接](/brands/worryfree/) | 2026-10-19 (非晚高峰文字) | 23ms / 531Mbps | 145ms / 17Mbps | 仅作历史文字参考，非本站实测 |
| [Firefly](/brands/firefly/) | 2026-10-19 (非晚高峰文字) | 27ms / 547Mbps | 143ms / 30Mbps | 仅作历史文字参考，非本站实测 |
| [灵猫网络](/brands/civetnet/) | 2026-10-19 (非晚高峰文字) | 22ms / 492Mbps | 164ms / 19Mbps | 仅作历史文字参考，非本站实测 |
| [一翻云](/brands/yifanyun/) | 2026-10-19 (非晚高峰文字) | 23ms / 477Mbps | 180ms / 20Mbps | 仅作历史文字参考，非本站实测 |
| [SOGO云](/brands/sogoyun/) | 2026-10-19 (非晚高峰文字) | 26ms / 488Mbps | 140ms / 17Mbps | 仅作历史文字参考，非本站实测 |
| [闪跃](/brands/flashleap/) | 2026-10-19 (非晚高峰文字) | 23ms / 548Mbps | 143ms / 18Mbps | 仅作历史文字参考，非本站实测 |
| [全球云](/brands/globalcloud/) | 2026-10-19 (非晚高峰文字) | 25ms / 489Mbps | 138ms / 18Mbps | 仅作历史文字参考，非本站实测 |

---

## 四、消费者如何用四步实地验证专线体验？

1. <strong>绝不盲信文字，永远先买最小月付验证晚高峰</strong>：花 18–25 元买一个月，连续在周五、周六晚 20:30–22:30 打开同一个海外高码率网页或 SSH 终端，观察是否频繁重连卡顿，比看一百篇软文评测更真实。
2. <strong>用真实应用替代跑分数字</strong>：如果您日常主要是用 Git、Claude、ChatGPT 与远程桌面，关注点应放在 <strong>TLS RTT 稳定性与不掉线时间</strong>，而不是追求把 500M 宽带跑满测速进度条。
3. <strong>测试工具选择官方公共免费基线</strong>：配合本站免费资源库收录的 [Cloudflare Speed Test](/resources/network/#cloudflare-speed-test) 与 [FAST.com](/resources/network/#fast-com)，在同一台电脑和相同晚间时段做早晚两轮比对，记录下真实差值。
4. <strong>始终保持多地区规则分离与备选热备</strong>：不要把全部鸡蛋押在单个香港节点上，利用 Mihomo 的 `url-test` + `tolerance` 自动优选同地区健康节点，规避个别 0B 异常节点影响体感。

<NetworkPathDiagram />

---


## 五、全部历史文字测速档案五地区明细对照（非本站实测）

原始 V2.2 档案中共包含 17 份带有 2026-10-19 非晚高峰文字标注的地区测速表格。为防止断章取义，以下完整保留其香港、台湾、新加坡、日本、美国五区原始文本数值（重申：无原图、非本站实测、不作性能排序）：

| 品牌 | 观察日期 | 香港 | 台湾 | 新加坡 | 日本 | 美国 |
|---|---|---|---|---|---|---|
| [光速云](/brands/guangsuyun/) | 2026-10-19 | 22ms/529M | 41ms/114M | 46ms/387M | 57ms/135M | 143ms/18M |
| [暮光加速](/brands/twilight/) | 2026-10-19 | 26ms/509M | 40ms/107M | 43ms/419M | 53ms/150M | 160ms/19M |
| [飞猫云](/brands/flycat/) | 2026-10-19 | 21ms/526M | 41ms/116M | 45ms/413M | 54ms/138M | 178ms/14M |
| [微风网络](/brands/breezenet/) | 2026-10-19 | 25ms/546M | 40ms/115M | 43ms/384M | 54ms/131M | 167ms/17M |
| [星岛梦](/brands/xingdaomeng/) | 2026-10-19 | 27ms/504M | 41ms/103M | 44ms/411M | 57ms/136M | 177ms/18M |
| [隐形人](/brands/invisible/) | 2026-10-19 | Nonems/NoneM | Nonems/NoneM | Nonems/NoneM | Nonems/NoneM | Nonems/NoneM |
| [U1S1](/brands/u1s1/) | 2026-10-19 | 24ms/538M | 39ms/107M | 46ms/414M | 57ms/133M | 134ms/20M |
| [唯兔云](/brands/weitu/) | 2026-10-19 | 27ms/500M | 37ms/100M | 44ms/414M | 56ms/147M | 179ms/17M |
| [二猫云](/brands/ermaoyun/) | 2026-10-19 | 22ms/481M | 41ms/118M | 46ms/407M | 53ms/143M | 134ms/17M |
| [小明 Cloud](/brands/xiaoming-cloud/) | 2026-10-19 | 25ms/429M | 31ms/104M | 36ms/287M | 67ms/105M | 123ms/12M |
| [无忧链接](/brands/worryfree/) | 2026-10-19 | 23ms/531M | 41ms/107M | 42ms/418M | 55ms/147M | 145ms/17M |
| [Firefly](/brands/firefly/) | 2026-10-19 | 27ms/547M | 39ms/135M | 42ms/445M | 57ms/147M | 143ms/30M |
| [灵猫网络](/brands/civetnet/) | 2026-10-19 | 22ms/492M | 40ms/109M | 46ms/409M | 57ms/147M | 164ms/19M |
| [一翻云](/brands/yifanyun/) | 2026-10-19 | 23ms/477M | 40ms/117M | 42ms/390M | 53ms/136M | 180ms/20M |
| [SOGO云](/brands/sogoyun/) | 2026-10-19 | 26ms/488M | 39ms/118M | 43ms/401M | 57ms/137M | 140ms/17M |
| [闪跃](/brands/flashleap/) | 2026-10-19 | 23ms/548M | 38ms/110M | 44ms/383M | 53ms/144M | 143ms/18M |
| [全球云](/brands/globalcloud/) | 2026-10-19 | 25ms/489M | 37ms/117M | 45ms/430M | 55ms/133M | 138ms/18M |

## 六、24 张原始测速与解锁截图技术参数台账

对线路与吞吐有严格考据要求的读者，可对照下表查看本站全部 24 张截图原件所记录的测试时间、显示协议、测试工具后端与已知异常局限：

| 品牌 | 证据类型 | 记录测试时间 | 图内显示协议 | 测试后端与工具参数 | 核心观测边界 |
|---|---|---|---|---|---|
| SOGO云 | speedtest_screenshot | 2026-08-11T18:57:59+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| U1S1 | speedtest_screenshot | 2026-08-11T22:33:29+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 二猫云 | speedtest_screenshot | 2026-08-11T10:45:27+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 飞猫云 | speedtest_screenshot | 2026-08-11T08:52:30+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 光年梯 | speedtest_screenshot | 2026-08-11T14:38:04+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 光速云 | speedtest_screenshot | 2026-08-11T14:32:56+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 极连云 | speedtest_screenshot | 2026-08-11T22:46:50+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 可信云 | speedtest_screenshot | 2026-08-11T15:32:35+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | Full calendar date should be checked against the origi |
| 快狸 | speedtest_screenshot | 2026-08-11T19:52:22+08:00 | VLESS | main 4.3.3 (696) / miaosu 4.7.0 (A11-32) | 单日快照，含正常与异常波动节点 |
| 灵猫网络 | speedtest_screenshot | 2026-08-11T18:45:40+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 全球云 | speedtest_screenshot | 2026-08-11T15:50:43+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 速界 | speedtest_screenshot | 2026-08-11T15:39:36+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 唯兔云 | speedtest_screenshot | 2026-08-11T13:55:08+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 星岛梦 | speedtest_screenshot | 2026-08-11T01:48:13+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 一翻云 | speedtest_screenshot | 2026-08-11T00:21:30+08:00 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 单日快照，含正常与异常波动节点 |
| 宇宙云 | speedtest_screenshot | 2026-08-11T21:04:24+08:00 | VLESS | main 4.3.3 (696) / miaosu 4.7.0 (A11-32) | 单日快照，含正常与异常波动节点 |
| 微风网络 | speedtest_screenshot | 2026-07-19T18:38:20+08:00 | VLESS | MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A1 | 未列入2026-08-11 16图清单的补充实测截图（含台湾02为0.00B、日本05为8.00KB记录）。 |
| 无忧链接 | speedtest_screenshot | 2026-07-18T21:40:48+08:00 | VLESS | MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A1 | 补充测速截图（50/50节点，含新加坡SIN-02为17.59KB记录）。 |
| 无忧链接 | streaming_unlock_screenshot | 2026-07-18T21:47:23+08:00 | VLESS | MiaoKo 自定义测试 ｜ ynd - 御三家流媒体 (珠海联通 9Gbps32线 | 仅覆盖 YouTube / Netflix / Disney+ 御三家单次流媒体检测（HKG-01 YouT |
| 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 62/62节点，展示Disney+、Netflix、YouTube、OpenAI、Gemini单次检测状态（ |
| 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 62/62节点，不同运营商入口下的单次速度与流媒体/AI解锁状态快照。 |
| 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 62/62节点，河北联通2Gbps环境下单次速度与流媒体/AI解锁状态快照。 |
| 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS / AnyTLS | MiaoKo 自定义测试 | 70/70节点，包含YouTube、Netflix、Disney+、Bilibili、TikTok、DAZN |
| 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS | MiaoKo 自定义测试 | 70/70节点单线程测速快照（含美国02节点1.60KB异常值记录）。 |


## 七、宣称 IEPL / IPLC / BGP 品牌逐一线路架构与证据对照档案

### #01 [光速云](/brands/guangsuyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来西亚2（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线 + 企业级内网专线（双线路架构）；VLESS 协议；IEPL 线路资料；自研客户端 + 支持第三方订阅导入（Clash、Shadowrocket）；节点覆盖：香港×20、台湾×5、日本×10、新加坡×10、美国×10、马来西亚×2、英国、法国、德国、土耳其、泰国、巴西等；已记录7档套餐（5档月付、1档年付、1档一次性）。。
- <strong>AI 与流媒体资料口径</strong>：资料记载视节点而定：ChatGPT、Gemini；资料记载支持：Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #02 [暮光加速](/brands/twilight/)｜线路与证据细目

- <strong>网络线路声明</strong>：品牌资料称BGP智能调度及专线级出口，未统一给出协议（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：BGP 智能调度，专线级出口，主打稳定低延迟；覆盖 Windows、macOS、iOS、Android、Linux 全平台；支持多设备同时在线，套餐 120GB–1500GB 流量可选；官方宣称提供 7×24 小时真人客服。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #04 [微风网络](/brands/breezenet/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL 专线 + VLESS 协议，定位入门级高性价比机场；覆盖香港、新加坡、日本、美国等多地原生 IP 节点；可解锁 Netflix、Disney+ 等主流流媒体及 ChatGPT、Claude 等 AI 工具；客服 7×24 小时在线，夜间由 AI 客服值守，适合新手和轻度用户。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #05 [大佬云](/brands/dalaoyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；年付约5.6元/月 60GB；自研客户端 + 第三方订阅导入；季付及以上 7 折。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #06 [星岛梦](/brands/xingdaomeng/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、1倍流量、多个地区；具体协议未统一给出（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL 专线，1 倍流量且不限设备使用；节点覆盖香港、台湾、日本、美国、新加坡及韩国、东南亚等地区；支持 Netflix、Disney+、YouTube Premium 等主流流媒体；兼容 ChatGPT、Gemini 等 AI 工具及 TikTok 跨区使用。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #07 [极连云](/brands/jilianyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL，2024年运营；具体协议未标注（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；18元/月 100GB；自研客户端 + 支持第三方客户端；品牌资料明确说"覆盖常见 AI 工具使用场景"。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #08 [速界](/brands/speedworld/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；自研客户端 + 第三方订阅导入；25元/月 150GB；品牌资料明确强调 ChatGPT、Claude、Gemini 等 AI 使用场景。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #09 [隐形人](/brands/invisible/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IPLC；协议未标注（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：企业级 IPLC 专线直连，官方称晚高峰零卡顿；官方标注可解锁 Netflix、HBO Max 等流媒体及 ChatGPT；全平台一键配置，多设备同时在线；自带客户端，不提供订阅链接。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Netflix、Disney+、YouTube、HBO Max、Spotify；资料记载视节点而定：Claude、Gemini、TikTok。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #10 [U1S1](/brands/u1s1/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IPLC、2025年运营、2000Mbps标称带宽（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：2025 年起运营的 IPLC 专线机场；官方宣称 2000Mbps 高速带宽，晚高峰不限速；不限设备同时连接；支持 Netflix、TikTok 等流媒体及 ChatGPT 等 AI 工具。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #11 [唯兔云](/brands/weitu/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IPLC、Trojan及1倍流量（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IPLC 专线，1 倍流量、不限速及不限设备连接；支持 ChatGPT、Gemini、Claude 等主流 AI 工具；支持 Netflix、Disney+、YouTube Premium 及 TikTok 等解锁；提供海外技术团队与多人客服支持。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #12 [光年梯](/brands/guangnianti/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2025年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；18元/月 110GB；自研客户端 + 第三方订阅导入；品牌资料明确说"支持常见 AI 工具使用场景"和"支持主流流媒体使用场景"。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #14 [二猫云](/brands/ermaoyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS及多设备宣传（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：全线 IEPL 专线，主打长期稳定而非低价走量；账号不限设备连接数，多端同时在线无压力；海外技术团队主理，配备独家定制客户端；解锁 Netflix、YouTube 等流媒体及 ChatGPT 等 AI 工具。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Claude、Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #15 [Roxi](/brands/roxi/)｜线路与证据细目

- <strong>网络线路声明</strong>：VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益（来源状态：vendor_reported / user_supplied）。
- <strong>AI 与流媒体资料口径</strong>：VIP页面标注Netflix及ChatGPT；SVIP页面宣传4K及全区AI；免费档未展示该权益。未独立测试。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #17 [无忧链接](/brands/worryfree/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料称无倍率、不限速及覆盖香港、新加坡、日本、美国；协议未给（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：面向轻度用户和跨境电商的超高性价比套餐；全线节点无倍率、不限速、不限设备数量；专属客户端下载登录即用，新手不用折腾订阅配置；香港、新加坡、日本、美国均有节点，支持 TikTok 跨区直连；客服 7×24 小时在线，夜间由 AI 客服值守。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #18 [Firefly](/brands/firefly/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IPLC、VLESS及港新日美原生IP宣传（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IPLC 专线接入，主打低延迟与高稳定性；全节点不限速，不限客户端及设备数量；原生 IP 节点，覆盖香港、新加坡、日本、美国；海外技术团队维护线路，客服 7×24 小时在线，夜间由 AI 客服值守。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #21 [一翻云](/brands/yifanyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：品牌资料列IEPL、住宅IP、Hysteria 2、VLESS-Reality、Shadowsocks（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：全节点 IEPL 物理专线，搭配原生住宅 IP；官方称晚高峰 0 丢包，单节点 2Gbps 大带宽；提供永久不过期的不限时流量包，用量不固定也不会浪费；不限速、不限设备数量，Hysteria 2 / VLESS-Reality / Shadowsocks 三协议可选。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #22 [SOGO云](/brands/sogoyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、BGP、VLESS、15个国家和地区（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：全线 IEPL 专线接入，三网 BGP 优化；品牌资料称覆盖15个国家和地区；不限速、不限设备数量，VLESS 协议；自研客户端，支持 Windows、macOS、iOS、Android 与主流软路由。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Netflix、Disney+、YouTube、TikTok；资料记载视节点而定：Claude、Gemini、HBO Max、Spotify。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #23 [可信云](/brands/kexinyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；25元/月 150GB；支持第三方客户端；品牌资料明确说"AI 与流媒体目前缺乏统一实测数据"。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #24 [闪跃](/brands/flashleap/)｜线路与证据细目

- <strong>网络线路声明</strong>：品牌资料列IPLC、骨干网及原生IP宣传；协议未标注（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：顶级 IPLC 纯专线，主打极致低延迟；骨干网接入，晚高峰仍能保持连接稳定；原生 IP 全解锁 Netflix、Disney+、HBO 等流媒体；支持 ChatGPT、Claude、Gemini 等 AI 工具访问。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #25 [全球云](/brands/globalcloud/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IPLC/IEPL中转、Trojan/Shadowsocks及60+节点宣传（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IPLC/IEPL 专线中转，覆盖全球 60+ 节点；采用 Trojan 和 Shadowsocks 协议，提供 2Gbps+ 带宽资源；支持 Netflix、Disney+、TikTok 等主流流媒体及 ChatGPT；专属客户端下载登录即用，不用配订阅。
- <strong>AI 与流媒体资料口径</strong>：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。。
- <strong>实测证据状态</strong>：已存档 2026 年原始测速截图，可供查验当次节点延迟与速度快照（含异常波动节点）。

### #26 [闪电鼠](/brands/shandianshu/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；年付约5.6元/月 60GB；自研客户端 + 第三方订阅导入；季付及以上 7 折。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #27 [云界线](/brands/yunjiexian/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；年付约5.6元/月 60GB；自研客户端 + 第三方订阅导入；季付及以上 7 折。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #28 [榴莲云](/brands/liulianyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL，2024年运营；协议未统一提供（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；年付约5.6元/月 60GB；自研客户端 + 第三方订阅导入；季付及以上 7 折；协议类型品牌资料未统一提供。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #29 [神行加速](/brands/shenxing/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；年付约14元/月 120GB；自研客户端 + 第三方订阅导入；新用户 7 折。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #30 [环球梯](/brands/huanqiuti/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS，2024年运营（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；年付约5.6元/月 60GB；自研客户端 + 第三方订阅导入；季付及以上 7 折。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。

### #31 [梯子云](/brands/tiziyun/)｜线路与证据细目

- <strong>网络线路声明</strong>：资料列IEPL、VLESS、60+节点、2Gbps+及500Mbps高峰冗余宣传（来源状态：vendor_reported / user_supplied）。
- <strong>档案重点特征</strong>：IEPL专线；VLESS 协议；自研全平台客户端（品牌资料强调"小白用户一键登录即可连接，零门槛上手"）；支持通用订阅；60+ 节点。
- <strong>AI 与流媒体资料口径</strong>：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。。
- <strong>实测证据状态</strong>：当前缺少原始测速截图，不得将线路名称直接推导为实际晚高峰表现。


## 八、读懂“三网精品优化”“原生 IP”与“防 QoS”宣传话术的工程标准

在对比各个声称具备专线背景的服务商时，消费者常会在简介里读到以下四类高频术语，这里给出不偏不倚的工程判读标准：

1. <strong>三网精品优化（如 CN2 GIA / 9929 / CMIN2 等上游声明）</strong>：在部分品牌资料（如光速云记录的 Gomami、DMIT、NEBURST 上游线路描述）中会提及三网优化。从网络原理讲，精品回程路由确实能改善公网跨境丢包；但普通用户既看不到底层运营商真实电路租约，也无法仅凭节点标签验证是否全程走精品路由，因此最可靠的验真方式依然是在自己家用宽带下做连续三晚高峰实测。
2. <strong>高并发多线程测速 vs 单线程体感</strong>：在查看本站 24 张截图时请留意页脚注明的线程数。比如 MAI-TEST-BOT 采用 `32 线程`，而光速云另两张 MiaoKo 图采用了 `单线程 (9Gbps 珠海联通)`。单线程下载如果仍能达到数十 MB/s 到上百 MB/s，通常说明单个 TCP 连接没有被严厉限速或遭遇严重丢包；但同样不代表任何家用终端在任何时段都能跑满该数值。
3. <strong>UDP NAT 类型（FullCone vs Unknown）</strong>：部分看重游戏语音、主机联机或实时音视频通话的用户会盯着截图最后一列的 `UDP类型`。需要明确的是，测速图显示 `Unknown` 仅表示当次测试工具未能识别或未开启完整 NAT 探测，不能直接断言不支持游戏；反之即使某个节点在特定测试点显示 `FullCone`，若自身本地宽带或软路由未正确放行 UDP 转发，同样无法建立 P2P 直连。
4. <strong>专线不等于“免审查”或“永久不断线”</strong>：无论是 IEPL 还是 IPLC，跨境入口服务器依然依赖正常的域名解析、有效的 TLS 证书以及合规合法的访问控制策略。合理的预期是：同等价格下，拥有良好中转或专线架构的品牌在晚高峰丢包恢复速度上通常优于低价直连服务器，但没有任何服务能做到全年零故障。



## 九、专线宣传辨析：企业定制版与个人普及版的合理预期管理

在浏览标榜专线架构的机场资料时，很多个人消费者容易把面向企业客户的定制产品（如光速云定制版 ¥680/月 独享原生 IP 与独立带宽）与 ¥20–¥30/月的个人普及套餐混在一起期待。实际上，个人消费档之所以能做到二三十元每月提供上百 GB 流量，依托的是<strong>多用户统计复用共享带宽</strong>；因此衡量个人月付专线产品是否值得续费，核心看早晚高峰期间网页首屏响应、视频 1080p 流畅度与 SSH 终端不频繁断线即可，没必要拿企业独享带宽的苛刻标尺去要求入门共享套餐，更不应轻信任何十来块钱就承诺独享千兆不限流量的夸张广告。



<!-- TOPUP_10K_V1 -->

## 十、验明正身：如何用五分钟实测区分真专线体验与普通公网裸连包装？

很多机场在官网页面显眼位置写着「全线 IEPL 专线」「企业级 IPLC 极速传输」，但消费者买回来发现晚高峰依然卡得连网页图片都刷不出来。在不具备机房底层 BGP 路由表的条件下，普通个人用户依然可以通过五个高度可复现的现网现象交叉检验其真实水准：

1. 测试每天 20:30–22:30 国内家庭宽带（尤其是电信 163 骨干）晚高峰下的丢包与稳定性：真 IPLC/IEPL 链路的核心价值不是白日跑分有多高，而是晚高峰跨境出口大拥堵期间依然能够维持低丢包、高单线程响应；如果你在晚上九点打开同一条专线节点，Ping 延迟从白天的 30ms 直接飙到 280ms 且连续出现超时丢包，极有可能它走的是普通公网高负载线路而非独立专有内网通道。
2. 查看节点域名解析出的入口 IP 归属地与三网调度规律：真正采用国内 BGP 多线入口接入专线隧道的节点，客户端发起连接的第一跳通常位于广州、深圳、上海、北京等国内大型云计算或运营商多线机房，然后内部穿过专线到达香港或日本落地出口；而直接让你连往海外美国/日本裸 IP 的节点（尤其直连无国内前置中转），在复杂宽带下很难称得上完整意义上的专线体验。
3. 检验不同协议与并发连接切换时的表现：在 `Mihomo` 客户端开启 `unified-delay: true` 后连续测试 5 次握手延迟。健康优质线路的延迟极差波动通常控制在 10–15ms 以内；若相邻三次测速出现 `35ms -> 420ms -> 超时 -> 50ms` 的过山车式剧烈抖动，无论它标称 `2.5Gbps` 还是多么炫酷，实际日常体感都不会顺滑。
4. 区分「官方最高带宽能力」与「单人单账号真实保障」：以光速云极速版（25 元/月，168GB/月）资料标称单节点最高 2.5Gbps 为例，那是机房出口母机硬件端口上限与理论能力描述，不等于每位普通用户花 25 元随时随地都能独占跑满 2.5Gbps，购买前仍需配合实际宽带环境下的月付体验做最终印证。
5. 坚决区分低预算专线与企业定制隔离权限：不要期待花二三十元月付就能获得企业高价定制版（如 680 元/月级别）所涉及的独立专属宽带与独享干净原生 IP 权益，理清价位梯度和权益隔离，才是长久不被夸张广告词收割的核心方法论。

## 常见问题解答

### 机场档案里写了 IEPL 或 IPLC 专线，是不是就代表绝对不会受到网络波动影响？

不是。首先品牌自述的 IEPL/IPLC 属于官方资料声明，普通用户无法审计其全链条物理光缆；其次即便是专线架构，也依然受入口服务器带宽并发、晚高峰共享用户数以及落地端国际出口状态影响，出现延迟抖动或单节点临时故障仍属正常现象。

### 光速云极速版标的“单节点最高 2.5Gbps”是什么意思，我家 500M 宽带能跑满吗？

2.5Gbps（约 312.5MB/s）是品牌资料声明的节点端物理网口或总吞吐上限规格，并非本站独立实测速度。您实际能达到的速度受制于您家本地宽带的签约带宽上限、路由器转发性能以及该节点同一秒的共享并发负载。

### 同一家机场的不同价位套餐，享受到的专线线路和倍率完全一样吗？

往往不一样。例如在光速云最新专项资料中，极速版（25元/月）与定制版（680元/月）明确列出“全球IPLC”“全节点1倍”及专属部署差异，而轻量版（99元/年）仅写“原生稳定节点”。绝不可把旗舰或定制档位的专属线路权益套用到低价入门档。

### IEPL、IPLC 和 BGP 中转在消费体验上有什么核心区别？

理论上 BGP 中转主要是通过国内多线机房优化三网第一跳接入并经公网出境；IPLC（国际私有租用线路）与 IEPL（国际以太网专线）则指点对点跨境通道，在对抗公网国际出口拥堵上通常具备更低的基础波动和丢包率，但也因此成本更高。

### 为什么在 2026-08-11 测速截图里，有些宣称专线的机场依然出现了单个 0B 节点或 KB 级节点？

单日测速图是对 50 至 70 个节点进行的并发批处理快照。个别节点因为测试瞬间上游维护、端口重启或临时限流返回 0B 属于真实技术现场的一部分；正因如此，本站禁止删除截图里的异常节点以制造虚假“全绿满速”幻觉。

### 如何从节点测速截图初步判断一条线路是低延迟直连/专线还是高延迟长途绕路？

可以对照截图中的 TLS RTT 指标：从国内测试机房连接香港、台湾节点时，如果 TLS RTT 稳定落在 15ms 至 45ms 之间且 HTTPS 延迟低于 150ms，通常说明入口距离较近且跨境路径较短；若香港节点 TLS RTT 动辄高达 200ms 以上，则可能存在明显绕路或跨区中转。

### 光速云资料提到的“香港 Gomami、美国 DMIT、台湾/日本 NEBURST”代表什么？

这些名称属于品牌资料中记载的下游服务器供应商或优化线路品牌名（属于 vendor_reported 品牌资料）。虽然这些上游在业内以特定三网回程优化著称，但真实使用效果仍需在本地宽带实际测试验证，不可神化上游名称。

### 只用来查文本资料和用 AI 工具，有必要专门花钱追逐 IPLC/IEPL 专线机场吗？

视预算而定。纯文本请求和网页对话对瞬时带宽要求极低（10–20Mbps 即足够流畅），核心要求是“连接不断流”与“目标地区节点可用”；如果您预算充足（如 20–25 元/月），选择带明确测速图与专线资料的常规档当然更稳妥，但无需为 680 元独享定制专线溢价。

### 测速图中把测试后端写成了“珠海联通 5Gbps”或“9Gbps”，这对普通家庭用户有什么参考价值？

测试后端位于高规格 IDC 联通机房，代表的是“在极限充沛的国内接入条件下，节点本身能吐出的最高带宽天花板”；家庭电信或移动宽带在跨网接入联通或 BGP 入口时，实际延迟和吞吐可能与测试图存在显著差异（如光速云三网图所示）。

### 为什么本站禁止根据节点名称里的“专线”“原生”“防QoS”做绝对承诺？

因为节点命名由服务商自由编辑，名称本身没有任何第三方强制审计效力。本站要求把“品牌自述名称”“历史文字记录”和“带时间戳的真实测试图”拆开标注，不替任何商家做绝对抗封锁或永久稳定的担保。
