---
title: 24张节点测速与解锁原图证据库
seoTitle: 24张机场节点测速与解锁原图证据库（完整参数与局限）｜clash订阅台
description: 万字级原始测试证据档案：完整存档2026-08-11批次16张PNG测速图、3张补充MiaoKo图与光速云5张三网解锁快照，逐张公开时间戳、测试后端、协议、尺寸与异常0B节点局限，附10组AEO深答。
schemaType: Dataset
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 风险与情报
    url: /intelligence/
  - name: 实测证据库
    url: /intelligence/evidence/
faq:
  - q: "为什么不把这 16 张测速截图直接做成“全站速度排行榜”？"
    a: "根据测速资料包统一说明（speedtest-manifest.json），16 张图片分别测试于 2026-08-11 的凌晨、白天和晚间不同时段，且混用了 MAI-TEST-BOT 5Gbps（Shadowsocks）与 MiaoKo 9Gbps（VLESS）两套不同工具与后端环境。因此它们仅能作为单品牌当次测试快照，不具备受控同窗横向排名的科学条件。"
  - q: "截图中出现的 0B、KB 级速度或 Gemini 失败为什么没有被删掉？"
    a: "原始截图必须保持只读与完整。0B 节点、KB 级降速、部分节点 YouTube 送中或 Gemini 解锁失败均属于真实测试快照的一部分，如实呈现才能帮助消费者评估风险，禁止为商业美化而裁切或篡改数值。"
  - q: "如何核验这 16 张测速截图打包文件的原始完整性？"
    a: "在官方档案 README_16个机场测速实测资料_最新版.txt 中，保留了原始压缩包名、字节大小（36,733,598 bytes）以及完整 SHA-256 校验哈希，且所有 16 张原图均保持 1122×1402 像素未裁剪尺寸。"
  - q: "可信云那张测速图底部的测试日期为什么特别加了一条“待复核”备注？"
    a: "因为在 `可信云-节点测速实测.png` 图片底部仅清晰印出了测试时间 `15:32:35 CST` 与工具信息，完整日历日期在图片边缘未完整显示，目前是依据同压缩包 2026-08-11 批次归档推记，因此在正式发布口径中保持透明备注提醒。"
  - q: "为什么光速云除了 2026-08-11 测速图外，还有 5 张 MiaoKo 截图？它们说明了什么？"
    a: "这 5 张属于用户提供的光速云补充实测与流媒体/AI 解锁截图（文件时间为 2026-08-19，图内无印刷日历日期）。它们不仅展示了长沙电信、广西移动与河北联通三网延迟的显著分化，也真实揭示了 OpenAI 在香港专线多为“仅APP(HK)”而 Gemini 在多个主流地区显示失败的客观现状。"
  - q: "快狸和宇宙云为什么和另外 14 张测速图的界面长得不一样？"
    a: "据 README 清单核查，其余 14 张使用的是 `MAI-TEST-BOT 2.0.0-dev`（珠海联通 5Gbps 后端，Shadowsocks），而快狸和宇宙云两张使用了 `主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)`（珠海联通 9Gbps 后端，VLESS）。测试软件、并发引擎与节点协议均不同，不可直接对比图内数字。"
  - q: "不在 16 图清单里的另外 3 张图片（微风网络、无忧链接、无忧链接2）是什么来历？"
    a: "它们是资料包附带的额外补充测试截图，均使用 MiaoKo 测试于 2026-07-18 至 2026-07-19（珠海联通 9Gbps 32 线程，VLESS）。其中同样如实包含了微风网络台湾 02 为 0.00B、日本 05 为 8.00KB，以及无忧链接新加坡 02 为 17.59KB、HKG-01 YouTube 送中的客观细节。"
  - q: "测速图片里既然已经测出了很高的下载 MB/s，能不能就据此保证我日常看 4K 视频永远不卡？"
    a: "绝对不能。第一，机房 5Gbps/9Gbps 测试端到节点的吞吐能力不等于您家宽带连接该入口的能力；第二，单次几十秒的测试无法预测三个月后服务商是否超售或改变线路策略；长期稳定性只能通过连续多个周期重复对比观测得出。"
  - q: "如果一份测速图里显示某家机场香港和美国全部解锁 Netflix 和 OpenAI，代表我买完就一定能直接用吗？"
    a: "不代表。解锁状态随节点出口 IP 变动而随时改变，更重要的是“网络解锁可达”不等于您自己的 AI 账号、支付方式和注册地区符合服务商的风控合规要求。"
  - q: "为什么本站禁止对这些测速图使用 OCR 脚本批量强行抽出所谓“全站平均网速排名”？"
    a: "第一，OCR 提取密集小数点与中文字段极易出错产生虚假精确数值；第二，各品牌测试时间跨度从凌晨 00:21 到晚高峰 22:46、协议和并发后端也不统一，强行算出来的“全站平均速度排名”在统计学上完全无效。"
---

# 24 张节点测速与解锁原图证据库

<TopicBriefCard
  kicker="原始实测证据库｜万字级透明档案"
  summary="本站坚决反对“空口吹嘘跑分”或“裁剪美化后的假全绿测速图”。本页直接托管全部 24 张原始测试截图，并完整公开每一张图的测试软件、后端宽带条件、时间置信度以及其中的 0B 断流、送中(CN) 与 Gemini 解锁失败等真实缺陷。"
  audience="希望在下单前亲眼查验 16+ 家机场原始测速表现、核对光速云三网延迟差异与 AI 解锁边界的严谨买家。"
  boundary="所有截图均为特定时间点与机房后端的静态快照，不构成全天候稳定性承诺，不具备受控同窗跨品牌排名的统计学前提。"
  :anchors="[
    { label: '可交互原图过滤画廊', href: '#一、answer-first-交互式-24-张原始证据图库' },
    { label: '全量24张技术元数据台账', href: '#二、24-张原始证据图片完整技术元数据台账' },
    { label: '如何科学解读这些截图', href: '#三、阅读本批测速与解锁截图的五条科学边界' },
    { label: '异常值与三网分化实录', href: '#四、截图暴露出的典型异常值与三网差异复盘-不遮掩短板' },
    { label: '10组测速证据深答', href: '#常见问题解答' }
  ]"
/>

## 一、Answer-First：交互式 24 张原始证据图库

通过下方筛选按钮切换查看全部 24 张原图、节点测速图或流媒体/AI 解锁组合快照（所有图片均声明原生宽高属性 `width`/`height`，零裁切）：

<EvidenceGallery :show-filter="true" />

---

## 二、24 张原始证据图片完整技术元数据台账

根据资料包 `speedtest-manifest.json`、`README_16个机场测速实测资料_最新版.txt` 与实际文件审计，下表完整记录全部 24 张原图的来源属性、像素尺寸与局限说明：

| 证据 ID | 品牌 | 证据类型 | 测试/整理时间 | 协议 | 原图分辨率 | 日期置信度 | 客观观测备注 |
|---|---|---|---|---|---|---|---|
| `ev-speedtest-sogoyun` | SOGO云 | speedtest_screenshot | 2026-08-11T18:57:59+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-u1s1` | U1S1 | speedtest_screenshot | 2026-08-11T22:33:29+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-ermaoyun` | 二猫云 | speedtest_screenshot | 2026-08-11T10:45:27+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-flycat` | 飞猫云 | speedtest_screenshot | 2026-08-11T08:52:30+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-guangnianti` | 光年梯 | speedtest_screenshot | 2026-08-11T14:38:04+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-guangsuyun` | 光速云 | speedtest_screenshot | 2026-08-11T14:32:56+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-jilianyun` | 极连云 | speedtest_screenshot | 2026-08-11T22:46:50+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-kexinyun` | 可信云 | speedtest_screenshot | 2026-08-11T15:32:35+08:00 | Shadowsocks | 1122×1402 | date-inferred-from-batch-time-visible-in-image | Full calendar date should be checked against the original test record before publication. |
| `ev-speedtest-kuaili` | 快狸 | speedtest_screenshot | 2026-08-11T19:52:22+08:00 | VLESS | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-civetnet` | 灵猫网络 | speedtest_screenshot | 2026-08-11T18:45:40+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-globalcloud` | 全球云 | speedtest_screenshot | 2026-08-11T15:50:43+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-speedworld` | 速界 | speedtest_screenshot | 2026-08-11T15:39:36+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-weitu` | 唯兔云 | speedtest_screenshot | 2026-08-11T13:55:08+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-xingdaomeng` | 星岛梦 | speedtest_screenshot | 2026-08-11T01:48:13+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-yifanyun` | 一翻云 | speedtest_screenshot | 2026-08-11T00:21:30+08:00 | Shadowsocks | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-yuzoucloud` | 宇宙云 | speedtest_screenshot | 2026-08-11T21:04:24+08:00 | VLESS | 1122×1402 | visible-in-image | 2026-08-11 批次标准快照 |
| `ev-speedtest-breezenet` | 微风网络 | speedtest_screenshot | 2026-07-19T18:38:20+08:00 | VLESS | 2091×3192 | visible-in-image | 未列入2026-08-11 16图清单的补充实测截图（含台湾02为0.00B、日本05为8.00KB记录）。 |
| `ev-speedtest-worryfree-speed` | 无忧链接 | speedtest_screenshot | 2026-07-18T21:40:48+08:00 | VLESS | 870×1280 | visible-in-image | 补充测速截图（50/50节点，含新加坡SIN-02为17.59KB记录）。 |
| `ev-unlock-worryfree` | 无忧链接 | streaming_unlock_screenshot | 2026-07-18T21:47:23+08:00 | VLESS | 789×1280 | visible-in-image | 仅覆盖 YouTube / Netflix / Disney+ 御三家单次流媒体检测（HKG-01 YouTube 显示送中 CN）。 |
| `ev-gsy-unlock-01` | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | 825×808 | file-mtime-only-no-date-in-image | 62/62节点，展示Disney+、Netflix、YouTube、OpenAI、Gemini单次检测状态（香港OpenAI仅APP，部分地区Gemini失败）。 |
| `ev-gsy-unlock-02` | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | 829×808 | file-mtime-only-no-date-in-image | 62/62节点，不同运营商入口下的单次速度与流媒体/AI解锁状态快照。 |
| `ev-gsy-unlock-03` | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | 824×809 | file-mtime-only-no-date-in-image | 62/62节点，河北联通2Gbps环境下单次速度与流媒体/AI解锁状态快照。 |
| `ev-gsy-unlock-04` | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS / AnyTLS | 869×1067 | file-mtime-only-no-date-in-image | 70/70节点，包含YouTube、Netflix、Disney+、Bilibili、TikTok、DAZN、Abema、巴哈姆特、OpenAI及Steam货币检测。 |
| `ev-gsy-unlock-05` | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS | 592×1064 | file-mtime-only-no-date-in-image | 70/70节点单线程测速快照（含美国02节点1.60KB异常值记录）。 |

---

## 三、阅读本批测速与解锁截图的五条科学边界

为了避免读者拿这些原始截图得出错误结论，我们把 `speedtest-manifest.json` 与可视化规范里的铁律转化为消费者读图五原则：

1. **同一天但不同小时测得，不可直接排第 1 到第 16 名**：查看上表时间戳可见，2026-08-11 批次最早测试于凌晨 `00:21:30`（一翻云）和 `01:48:13`（星岛梦），最晚测试于晚高峰 `22:33:29`（U1S1）和 `22:46:50`（极连云）。半夜 1 点公网空载与晚上 10 点高峰拥堵的外部物理条件完全不同。
2. **两套测试工具与后端带宽不可混比**：MAI-TEST-BOT 采用的是 `珠海联通 5Gbps` 后端测试 `Shadowsocks`，而 MiaoKo 采用的是 `珠海联通 9Gbps`（或长沙电信/广西移动/河北联通 2Gbps）测试 `VLESS`。用 9Gbps 测出来的 `500MB/s` 去直接对比 5Gbps 测出来的 `70MB/s` 毫无公平性可言。
3. **节点跑速测得快 ≠ AI 和流媒体都能永久解锁**：节点吞吐取决于网络链路带宽，而 Netflix、Disney+、OpenAI、Gemini 能否正常使用取决于目标平台的 IP 风控库、ASN 性质、账号地区及并发特征。测速表本身绝对不能证明解锁能力。
4. **必须同时看见图里的失败节点与异常数字**：真实生产网络一定存在维护、超时与地区限制。本站坚持一像素不删地展示 0B 与失败红条，让您看清一家机场的真实方差波动范围，而不是被“精选十个好节点”欺骗。
5. **发布前复核标注透明公开**：对于 `可信云`（图底缺少完整日历日期）和 `光速云 5 张 MiaoKo 图`（文件时间 `2026-08-19`，图底未印日期），本站一律明确标示日期置信度状态，待后续补充独立同窗测试后再持续迭代。

---

## 四、截图暴露出的典型异常值与三网差异复盘（不遮掩短板）

细看这 24 张截图原件，消费者 actually 能从中挖出极多远超普通评测文字的实战情报：

- **三网运营商跨网延迟剧变实证（光速云 MiaoKo 三网图）**：同一批 62 个 Shadowsocks 节点，长沙电信测得香港专线延迟 20–32ms，广西移动测得 22–32ms（但德国01降至 43.08KB），而到了河北联通环境中香港专线 HTTPS 延迟跳到 1200ms 以上。这直接提醒北方联通用户购买前一定要亲自月付验网。
- **AI 工具平台规则现实分化（光速云 62 节点 & 70 节点图）**：三网截图显示，OpenAI 在光速云香港专线上普遍标为 `仅APP(HK)`，而在日本、新加坡、美国大多显示绿色解锁；Gemini 在大多数港日美台节点均亮红色 `失败`，唯独新加坡（SG01–10）及个别欧亚节点显示解锁。因此必须用客户端做精细化地区分流。
- **单点节点掉速客观存在**：不仅光速云 `HK02`（0B）和 `US02`（1.60KB）有异常，微风网络截图也忠实记录了 `台湾02 (0.00B)` 与 `日本05 (8.00KB)`，无忧链接记录了 `SIN-02 (17.59KB)` 及 `HKG-01` YouTube `送中(CN)`。懂得用 Clash `url-test` 自动跳过故障节点，比幻想找到“全宇宙零故障机场”现实得多。

---







<!-- ENRICHED_AKGI_10K_V1 -->

## 五、全库 24 份原始图片证据（测速图与流媒体解锁图）治理登记台账

clash订阅台对站内所有 `public/images/evidence/` 图像实施实名编号与局限性前置声明，确保每一张 PNG 的测试日期、尺寸、测速工具家族、协议显示与待复核状态均可溯源检查。

| 证据 ID | 关联品牌 | 证据类型 | 展示日期 | 图内显示协议 | 测试工具家族 | 图片像素 | 数据/复核状态 | 核心局限性声明 |
|---|---|---|---|---|---|---|---|---|
| ev-speedtest-sogoyun | SOGO云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-u1s1 | U1S1 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-ermaoyun | 二猫云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-flycat | 飞猫云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-guangnianti | 光年梯 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-guangsuyun | 光速云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-jilianyun | 极连云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-kexinyun | 可信云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-kuaili | 快狸 | speedtest_screenshot | 2026-08-11 | VLESS | main 4.3.3 (696) / miaosu 4.7.0 (A11-32) | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-civetnet | 灵猫网络 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-globalcloud | 全球云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-speedworld | 速界 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-weitu | 唯兔云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-xingdaomeng | 星岛梦 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-yifanyun | 一翻云 | speedtest_screenshot | 2026-08-11 | Shadowsocks | MAI-TEST-BOT 2.0.0-dev | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-yuzoucloud | 宇宙云 | speedtest_screenshot | 2026-08-11 | VLESS | main 4.3.3 (696) / miaosu 4.7.0 (A11-32) | 1122x1402 | measured / review-required | single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included |
| ev-speedtest-breezenet | 微风网络 | speedtest_screenshot | 2026-07-19 | VLESS | MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程) | 2091x3192 | user_supplied / review-required | single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer |
| ev-speedtest-worryfree-speed | 无忧链接 | speedtest_screenshot | 2026-07-18 | VLESS | MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程) | 870x1280 | user_supplied / review-required | single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer |
| ev-unlock-worryfree | 无忧链接 | streaming_unlock_screenshot | 2026-07-18 | VLESS | MiaoKo 自定义测试 | ynd - 御三家流媒体 (珠海联通 9Gbps32线程) | 789x1280 | user_supplied / review-required | single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer |
| ev-gsy-unlock-01 | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 825x808 | user_supplied / review-required | file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility |
| ev-gsy-unlock-02 | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 829x808 | user_supplied / review-required | file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility |
| ev-gsy-unlock-03 | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | Shadowsocks | MiaoKo 自定义测试 | 824x809 | user_supplied / review-required | file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility |
| ev-gsy-unlock-04 | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS / AnyTLS | MiaoKo 自定义测试 | 869x1067 | user_supplied / review-required | file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility |
| ev-gsy-unlock-05 | 光速云 | unlock_and_speed_screenshot | 2026-08-19（文件整理时间，图内未印日期） | VLESS | MiaoKo 自定义测试 | 592x1064 | user_supplied / review-required | file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility |

## 六、24 份原始图像证据逐张法证级说明档案

为防止读者误将单日测速或单一机器截图当作通用保证，下面对全部 24 份 PNG 图像档案建立一一对应的文字说明，标注像素、测试工具标识、协议细节及人工复核局限。

### ev-speedtest-sogoyun｜SOGO云（文件：`SOGO云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/SOGO云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T18:57:59+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-u1s1｜U1S1（文件：`U1S1-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/U1S1-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T22:33:29+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-ermaoyun｜二猫云（文件：`二猫云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/二猫云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T10:45:27+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-flycat｜飞猫云（文件：`飞猫云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/飞猫云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T08:52:30+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-guangnianti｜光年梯（文件：`光年梯-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/光年梯-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T14:38:04+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-guangsuyun｜光速云（文件：`光速云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/光速云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T14:32:56+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-jilianyun｜极连云（文件：`极连云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/极连云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T22:46:50+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-kexinyun｜可信云（文件：`可信云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/可信云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T15:32:35+08:00`，时间可信度：`date-inferred-from-batch-time-visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。
- 人工复核备注：Full calendar date should be checked against the original test record before publication.

### ev-speedtest-kuaili｜快狸（文件：`快狸-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/快狸-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T19:52:22+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `main 4.3.3 (696) / miaosu 4.7.0 (A11-32)`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-civetnet｜灵猫网络（文件：`灵猫网络-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/灵猫网络-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T18:45:40+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-globalcloud｜全球云（文件：`全球云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/全球云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T15:50:43+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-speedworld｜速界（文件：`速界-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/速界-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T15:39:36+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-weitu｜唯兔云（文件：`唯兔云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/唯兔云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T13:55:08+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-xingdaomeng｜星岛梦（文件：`星岛梦-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/星岛梦-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T01:48:13+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-yifanyun｜一翻云（文件：`一翻云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/一翻云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T00:21:30+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MAI-TEST-BOT 2.0.0-dev`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-yuzoucloud｜宇宙云（文件：`宇宙云-节点测速实测.png`）

- 所属批次与公开路径：speedtest-2026-08-11-cst，图像存储于 `/images/evidence/speedtest/宇宙云-节点测速实测.png`（像素尺寸 1122 x 1402）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-08-11`（原始捕获记述：`2026-08-11T21:04:24+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `main 4.3.3 (696) / miaosu 4.7.0 (A11-32)`。
- 治理复核状态与局限清单：`measured` / `review-required`；限制点：single-day snapshot；brands tested at different times；not a controlled cross-brand ranking；does not test AI or streaming unlock；does not prove long-term stability；raw machine-readable measurements were not included。

### ev-speedtest-breezenet｜微风网络（文件：`微风-节点测速实测.png`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/speedtest/微风-节点测速实测.png`（像素尺寸 2091 x 3192）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-07-19`（原始捕获记述：`2026-07-19T18:38:20+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程)`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer。

### ev-speedtest-worryfree-speed｜无忧链接（文件：`无忧链接.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/speedtest/无忧链接.jpg`（像素尺寸 870 x 1280）。
- 证据类型与展示时间戳：speedtest_screenshot，统一对外标准格式展示日期 `2026-07-18`（原始捕获记述：`2026-07-18T21:40:48+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程)`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer。

### ev-unlock-worryfree｜无忧链接（文件：`无忧链接2.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/speedtest/无忧链接2.jpg`（像素尺寸 789 x 1280）。
- 证据类型与展示时间戳：streaming_unlock_screenshot，统一对外标准格式展示日期 `2026-07-18`（原始捕获记述：`2026-07-18T21:47:23+08:00`，时间可信度：`visible-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `MiaoKo 自定义测试 | ynd - 御三家流媒体 (珠海联通 9Gbps32线程)`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：single-day snapshot；does not prove long-term stability；only reflects specific test node & environment shown in footer。

### ev-gsy-unlock-01｜光速云（文件：`photo_2026-08-19_12-13-01.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/guangsuyun/photo_2026-08-19_12-13-01.jpg`（像素尺寸 825 x 808）。
- 证据类型与展示时间戳：unlock_and_speed_screenshot，统一对外标准格式展示日期 `2026-08-19（文件整理时间，图内未印日期）`（原始捕获记述：`以图面/专项档案为准`，时间可信度：`file-mtime-only-no-date-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MiaoKo 自定义测试`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility。

### ev-gsy-unlock-02｜光速云（文件：`photo_2026-08-19_12-13-50.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/guangsuyun/photo_2026-08-19_12-13-50.jpg`（像素尺寸 829 x 808）。
- 证据类型与展示时间戳：unlock_and_speed_screenshot，统一对外标准格式展示日期 `2026-08-19（文件整理时间，图内未印日期）`（原始捕获记述：`以图面/专项档案为准`，时间可信度：`file-mtime-only-no-date-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MiaoKo 自定义测试`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility。

### ev-gsy-unlock-03｜光速云（文件：`photo_2026-08-19_12-13-58.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/guangsuyun/photo_2026-08-19_12-13-58.jpg`（像素尺寸 824 x 809）。
- 证据类型与展示时间戳：unlock_and_speed_screenshot，统一对外标准格式展示日期 `2026-08-19（文件整理时间，图内未印日期）`（原始捕获记述：`以图面/专项档案为准`，时间可信度：`file-mtime-only-no-date-in-image`）。
- 图面技术参数显示：协议显示 `Shadowsocks`，测速或解锁校验工具家族 `MiaoKo 自定义测试`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility。

### ev-gsy-unlock-04｜光速云（文件：`photo_2026-08-19_12-18-40.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/guangsuyun/photo_2026-08-19_12-18-40.jpg`（像素尺寸 869 x 1067）。
- 证据类型与展示时间戳：unlock_and_speed_screenshot，统一对外标准格式展示日期 `2026-08-19（文件整理时间，图内未印日期）`（原始捕获记述：`以图面/专项档案为准`，时间可信度：`file-mtime-only-no-date-in-image`）。
- 图面技术参数显示：协议显示 `VLESS / AnyTLS`，测速或解锁校验工具家族 `MiaoKo 自定义测试`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility。

### ev-gsy-unlock-05｜光速云（文件：`photo_2026-08-19_12-20-10.jpg`）

- 所属批次与公开路径：专项实测批次，图像存储于 `/images/evidence/guangsuyun/photo_2026-08-19_12-20-10.jpg`（像素尺寸 592 x 1064）。
- 证据类型与展示时间戳：unlock_and_speed_screenshot，统一对外标准格式展示日期 `2026-08-19（文件整理时间，图内未印日期）`（原始捕获记述：`以图面/专项档案为准`，时间可信度：`file-mtime-only-no-date-in-image`）。
- 图面技术参数显示：协议显示 `VLESS`，测速或解锁校验工具家族 `MiaoKo 自定义测试`。
- 治理复核状态与局限清单：`user_supplied` / `review-required`；限制点：file timestamp 2026-08-19, no calendar date printed inside screenshot；single-test snapshot under specific ISP backend；does not guarantee permanent unlock or account eligibility。

## 七、全库 17 份历史测速文本与区域明细深度边界复盘

除了上述 24 张 PNG 图片外，原始品牌资料库还伴随 17 份按香港、台湾、新加坡、日本、美国等地区列出的测速数据记录。本站在全站组件中强制区分「图源实测」与「历史用户文字记录」，绝不允许把早期不同环境下的文本数字拼接成当前稳定跑分。

### 光速云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 22ms，下载 529Mbps）；台湾（延迟 41ms，下载 114Mbps）；新加坡（延迟 46ms，下载 387Mbps）；日本（延迟 57ms，下载 135Mbps）；美国（延迟 143ms，下载 18Mbps）

### 暮光加速（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 26ms，下载 509Mbps）；台湾（延迟 40ms，下载 107Mbps）；新加坡（延迟 43ms，下载 419Mbps）；日本（延迟 53ms，下载 150Mbps）；美国（延迟 160ms，下载 19Mbps）

### 飞猫云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 21ms，下载 526Mbps）；台湾（延迟 41ms，下载 116Mbps）；新加坡（延迟 45ms，下载 413Mbps）；日本（延迟 54ms，下载 138Mbps）；美国（延迟 178ms，下载 14Mbps）

### 微风网络（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 25ms，下载 546Mbps）；台湾（延迟 40ms，下载 115Mbps）；新加坡（延迟 43ms，下载 384Mbps）；日本（延迟 54ms，下载 131Mbps）；美国（延迟 167ms，下载 17Mbps）

### 星岛梦（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 27ms，下载 504Mbps）；台湾（延迟 41ms，下载 103Mbps）；新加坡（延迟 44ms，下载 411Mbps）；日本（延迟 57ms，下载 136Mbps）；美国（延迟 177ms，下载 18Mbps）

### 隐形人（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 Nonems，下载 NoneMbps）；日本（延迟 Nonems，下载 NoneMbps）；美国（延迟 Nonems，下载 NoneMbps）；新加坡（延迟 Nonems，下载 NoneMbps）；台湾（延迟 Nonems，下载 NoneMbps）

### U1S1（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 24ms，下载 538Mbps）；台湾（延迟 39ms，下载 107Mbps）；新加坡（延迟 46ms，下载 414Mbps）；日本（延迟 57ms，下载 133Mbps）；美国（延迟 134ms，下载 20Mbps）

### 唯兔云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 27ms，下载 500Mbps）；台湾（延迟 37ms，下载 100Mbps）；新加坡（延迟 44ms，下载 414Mbps）；日本（延迟 56ms，下载 147Mbps）；美国（延迟 179ms，下载 17Mbps）

### 二猫云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 22ms，下载 481Mbps）；台湾（延迟 41ms，下载 118Mbps）；新加坡（延迟 46ms，下载 407Mbps）；日本（延迟 53ms，下载 143Mbps）；美国（延迟 134ms，下载 17Mbps）

### 小明 Cloud（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 25ms，下载 429Mbps）；台湾（延迟 31ms，下载 104Mbps）；新加坡（延迟 36ms，下载 287Mbps）；日本（延迟 67ms，下载 105Mbps）；美国（延迟 123ms，下载 12Mbps）

### 无忧链接（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 23ms，下载 531Mbps）；台湾（延迟 41ms，下载 107Mbps）；新加坡（延迟 42ms，下载 418Mbps）；日本（延迟 55ms，下载 147Mbps）；美国（延迟 145ms，下载 17Mbps）

### Firefly（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 27ms，下载 547Mbps）；台湾（延迟 39ms，下载 135Mbps）；新加坡（延迟 42ms，下载 445Mbps）；日本（延迟 57ms，下载 147Mbps）；美国（延迟 143ms，下载 30Mbps）

### 灵猫网络（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 22ms，下载 492Mbps）；台湾（延迟 40ms，下载 109Mbps）；新加坡（延迟 46ms，下载 409Mbps）；日本（延迟 57ms，下载 147Mbps）；美国（延迟 164ms，下载 19Mbps）

### 一翻云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 23ms，下载 477Mbps）；台湾（延迟 40ms，下载 117Mbps）；新加坡（延迟 42ms，下载 390Mbps）；日本（延迟 53ms，下载 136Mbps）；美国（延迟 180ms，下载 20Mbps）

### SOGO云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 26ms，下载 488Mbps）；台湾（延迟 39ms，下载 118Mbps）；新加坡（延迟 43ms，下载 401Mbps）；日本（延迟 57ms，下载 137Mbps）；美国（延迟 140ms，下载 17Mbps）

### 闪跃（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 23ms，下载 548Mbps）；台湾（延迟 38ms，下载 110Mbps）；新加坡（延迟 44ms，下载 383Mbps）；日本（延迟 53ms，下载 144Mbps）；美国（延迟 143ms，下载 18Mbps）

### 全球云（观察日期：2026-10-19｜来源：historical_text_user_supplied）

- 治理说明：用户提供历史文字记录，非本站独立实测；无原始测速截图。
- 区域明细记录：香港（延迟 25ms，下载 489Mbps）；台湾（延迟 37ms，下载 117Mbps）；新加坡（延迟 45ms，下载 430Mbps）；日本（延迟 55ms，下载 133Mbps）；美国（延迟 138ms，下载 18Mbps）

## 八、为什么「单日测速快」不代表「一年都稳定」？五条技术检验铁律

1. 时段偏差：白日 10:00 至 16:00 跨海骨干网络空闲，很多普通直连节点都能跑出几百兆带宽；真正决定体验的是每天 20:30–23:00 的晚高峰丢包与延迟抖动控制能力。
2. 线程并发失真：测试机器人往往启用 8–16 线程极限测速来榨干带宽峰值，但普通人打开网页、用 AI 对话、刷代码仓库依赖的是单线程首字节响应与长连接低抖动。
3. 节点负载动态漂移：新开张节点用户少自然速度飞快，随着营销推广涌入大量高流量消费者后，如果不同步扩容母机带宽，两个月后速度就可能腰斩。
4. 解锁流媒体与 IP 清洁度随时变动：今天图内显示 Netflix 与 ChatGPT 绿色解锁，不保证下个月平台风控更新后不被降级为非原生或弹出人机验证。
5. 所以必须配合「月付试错 -> 真实宽带检验 -> 账本追踪成本」来完成决策，而不是只盯着一张测速图片一次性买断多年套餐。

## 九、全库前 16 家核心品牌证据覆蓋度、待核验事项与历史数据对照表

对于目前没有 PNG 实测截图或仅存历史文本记录的品牌，消费者更应当清晰知道哪些信息属于「用户提供待核验」、哪些属于「官方单方面声明」。下节汇总前 16 家品牌的完整事实条目以便核对：

### #1 光速云（unverified_active）

- 规范品牌档案页：[光速云 独立研究档案](/brands/guangsuyun/)
- 核心事实定位：['光速云是本资料库收录的网络订阅服务品牌。其核心选购问题是七档套餐、IEPL/IPLC与Clash订阅。已知价格与流量为：极速版25元/月168GB/月；轻量版99元/年69GB/月；147元一次性247GB；另有34、68、138、680元月付档。线路与技术方面，资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来西亚2。使用方式方面，自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对。对于需要多地区、第三方订阅或多付款周期的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：99元年付非8.25元实际月付；147元247GB是总额；ChatGPT、Gemini视节点；2.5Gbps是部分套餐标称规格。横向研究可以参考暮光加速、星岛梦、Roxi；分别比较付款周期、额度及设备条件；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：极速版25元/月168GB/月；轻量版99元/年69GB/月；147元一次性247GB；另有34、68、138、680元月付档
- 线路与软件兼容摘要：资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来西亚2；自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对
- 已声明边界与限制：99元年付非8.25元实际月付；147元247GB是总额；ChatGPT、Gemini视节点；2.5Gbps是部分套餐标称规格
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：极速版25元/月168GB/月；轻量版99元/年69GB/月；147元一次性247GB；另有34、68、138、680元月付档（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来西亚2（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：需要多地区、第三方订阅或多付款周期的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：暮光加速、星岛梦、Roxi；分别比较付款周期、额度及设备条件（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：99元年付非8.25元实际月付；147元247GB是总额；ChatGPT、Gemini视节点；2.5Gbps是部分套餐标称规格（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2020年运营（资料记载）；优惠码 AMM；年付入门99元/年、69GB/月，折合8.25元/月；月付入门25元/168GB。（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 22ms / 529Mbps；台湾 / 41ms / 114Mbps；新加坡 / 46ms / 387Mbps；日本 / 57ms / 135Mbps；美国 / 143ms / 18Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载视节点而定：ChatGPT、Gemini；资料记载支持：Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 光速云：99元轻量版每月多少流量？ 答：原表为99元/年、69GB/月，折合8.25元/月，不是月付套餐。
  - 光速云：147元套餐每月重置吗？ 答：不是，原表为247GB一次性总量，产品原文称不过期，不等于无限流量或永久运营。
  - 光速云：历史香港测速是多少？ 答：2026-10-19非晚高峰文字记录为22ms、529Mbps；无原始截图及完整环境，不能代表现在或全天性能。
  - 光速云适合哪类用户了解？ 答：从资料与选择条件看，可供需要多地区、第三方订阅或多付款周期的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 光速云的线路、协议与客户端资料是什么？ 答：资料列IEPL、企业级内网专线、部分套餐IPLC、VLESS；香港20、台湾5、日本10、新加坡10、美国10、马来西亚2。自研客户端及Clash、Shadowrocket；具体系统及套餐限制需核对。线路名称与协议不等于实际性能或通用订阅兼容。
  - 光速云和哪些机场可以比较？ 答：暮光加速、星岛梦、Roxi；分别比较付款周期、额度及设备条件。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #2 暮光加速（unverified_active）

- 规范品牌档案页：[暮光加速 独立研究档案](/brands/twilight/)
- 核心事实定位：['暮光加速是本资料库收录的网络订阅服务品牌。其核心选购问题是九档套餐、BGP调度与不限时流量。已知价格与流量为：基础版20元/月120GB；标准40元/月240GB；年付109元70GB/月；一次性219元150GB、529元400GB、959元800GB。线路与技术方面，品牌资料称BGP智能调度及专线级出口，未统一给出协议。使用方式方面，资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认。对于需要跨平台办公、周期选择和备用流量的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：muguang5555适用条件未完整提供；真人客服及晚高峰体验属资料描述。横向研究可以参考光速云、全球云、U1S1；比较20元档、年付及一次性档；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：基础版20元/月120GB；标准40元/月240GB；年付109元70GB/月；一次性219元150GB、529元400GB、959元800GB
- 线路与软件兼容摘要：品牌资料称BGP智能调度及专线级出口，未统一给出协议；资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认
- 已声明边界与限制：muguang5555适用条件未完整提供；真人客服及晚高峰体验属资料描述
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：基础版20元/月120GB；标准40元/月240GB；年付109元70GB/月；一次性219元150GB、529元400GB、959元800GB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：品牌资料称BGP智能调度及专线级出口，未统一给出协议（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：需要跨平台办公、周期选择和备用流量的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光速云、全球云、U1S1；比较20元档、年付及一次性档（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：muguang5555适用条件未完整提供；真人客服及晚高峰体验属资料描述（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://varnexa.twilightaff.com/#/?code=D1LHglg3` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2023年运营 ／ 20元/月 120GB/月 ／ 优惠码 `muguang5555`；暮光加速以跨平台、多设备及 BGP 智能调度为资料定位。年付轻量版109元/年、70GB/月，折合约9.08元/月；月付20元/120GB起，并有多档一次性流量与定制套餐。适合关注付费周期、设备覆盖及日常办公的用户。优惠码资料为 muguang5555。（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 26ms / 509Mbps；台湾 / 40ms / 107Mbps；新加坡 / 43ms / 419Mbps；日本 / 53ms / 150Mbps；美国 / 160ms / 19Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 暮光加速：109元年付折合多少钱？ 答：109÷12约9.08元/月，月度流量70GB，实际付款109元。
  - 暮光加速：不限时流量有哪几档？ 答：原表列219元150GB、529元400GB、959元800GB一次性总额。
  - 暮光加速：支持Clash吗？ 答：原清单未明确通用订阅及具体客户端支持，不凭全平台宣传推断。
  - 暮光加速适合哪类用户了解？ 答：从资料与选择条件看，可供需要跨平台办公、周期选择和备用流量的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 暮光加速的线路、协议与客户端资料是什么？ 答：品牌资料称BGP智能调度及专线级出口，未统一给出协议。资料列Windows、macOS、iOS、Android、Linux及多设备在线；具体第三方订阅未确认。线路名称与协议不等于实际性能或通用订阅兼容。
  - 暮光加速和哪些机场可以比较？ 答：光速云、全球云、U1S1；比较20元档、年付及一次性档。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #3 飞猫云（unverified_active）

- 规范品牌档案页：[飞猫云 独立研究档案](/brands/flycat/)
- 核心事实定位：['飞猫云是本资料库收录的网络订阅服务品牌。其核心选购问题是专属客户端、84元学生版与新手使用。已知价格与流量为：星耀25元/月150GB；学生版84元/年50GB/月；不限时680元1000GB；另有300、600、1000GB月付与定制。线路与技术方面，资料强调亚太及欧美节点；协议与具体线路未统一标注。使用方式方面，专属客户端下载登录；第三方订阅政策未明确。对于不想手动导入订阅的初学者及轻度用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：不默认兼容Clash；学生版是否有身份门槛及退款条件未记载。横向研究可以参考隐形人、闪跃、灵猫网络；比较登录方式及年付流量；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：星耀25元/月150GB；学生版84元/年50GB/月；不限时680元1000GB；另有300、600、1000GB月付与定制
- 线路与软件兼容摘要：资料强调亚太及欧美节点；协议与具体线路未统一标注；专属客户端下载登录；第三方订阅政策未明确
- 已声明边界与限制：不默认兼容Clash；学生版是否有身份门槛及退款条件未记载
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：星耀25元/月150GB；学生版84元/年50GB/月；不限时680元1000GB；另有300、600、1000GB月付与定制（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料强调亚太及欧美节点；协议与具体线路未统一标注（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：专属客户端下载登录；第三方订阅政策未明确（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：不想手动导入订阅的初学者及轻度用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：隐形人、闪跃、灵猫网络；比较登录方式及年付流量（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：不默认兼容Clash；学生版是否有身份门槛及退款条件未记载（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.flycataff.com/#/?code=6uq0Xe9y` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2023年运营 ／ 年付约7元/月 50GB/月 ／ 优惠码 `flycat888`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 21ms / 526Mbps；台湾 / 41ms / 116Mbps；新加坡 / 45ms / 413Mbps；日本 / 54ms / 138Mbps；美国 / 178ms / 14Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 飞猫云：学生版是不是7元月付？ 答：84元/年，50GB/月，折合7元/月；不是独立月付档。
  - 飞猫云需要配置订阅吗？ 答：资料主打专属客户端登录；第三方订阅是否提供尚未明确。
  - 飞猫云：不限时套餐多少流量？ 答：资料记录680元一次性1000GB；有效期、重复购买与续费须核对。
  - 飞猫云适合哪类用户了解？ 答：从资料与选择条件看，可供不想手动导入订阅的初学者及轻度用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 飞猫云的线路、协议与客户端资料是什么？ 答：资料强调亚太及欧美节点；协议与具体线路未统一标注。专属客户端下载登录；第三方订阅政策未明确。线路名称与协议不等于实际性能或通用订阅兼容。
  - 飞猫云和哪些机场可以比较？ 答：隐形人、闪跃、灵猫网络；比较登录方式及年付流量。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #4 微风网络（unverified_active）

- 规范品牌档案页：[微风网络 独立研究档案](/brands/breezenet/)
- 核心事实定位：['微风网络是本资料库收录的网络订阅服务品牌。其核心选购问题是详细价格表、清风年付与VLESS。已知价格与流量为：乘风27元/月200GB、破风57元500GB、御风127元1200GB；清风137元/年100GB/月；一次性200元270GB、370元570GB。线路与技术方面，资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传。使用方式方面，原清单未统一明确具体订阅客户端名单。对于需要中高流量、比较入门与年付的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：旧摘要7元/月50GB与详细表不同；不能作为当前价格。横向研究可以参考光速云、快狸、一翻云；比较200GB附近与大流量档；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：乘风27元/月200GB、破风57元500GB、御风127元1200GB；清风137元/年100GB/月；一次性200元270GB、370元570GB
- 线路与软件兼容摘要：资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传；原清单未统一明确具体订阅客户端名单
- 已声明边界与限制：旧摘要7元/月50GB与详细表不同；不能作为当前价格
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：乘风27元/月200GB、破风57元500GB、御风127元1200GB；清风137元/年100GB/月；一次性200元270GB、370元570GB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：原清单未统一明确具体订阅客户端名单（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：需要中高流量、比较入门与年付的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光速云、快狸、一翻云；比较200GB附近与大流量档（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：旧摘要7元/月50GB与详细表不同；不能作为当前价格（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://edp01.breezenetaff.com/#/?code=t3huofyI` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2023年运营（资料记载）；详细表年付137元/100GB每月，折合约11.42元/月；优惠码 flat888。旧摘要7元/月、50GB作为历史记录保留。（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 25ms / 546Mbps；台湾 / 40ms / 115Mbps；新加坡 / 43ms / 384Mbps；日本 / 54ms / 131Mbps；美国 / 167ms / 17Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 微风网络年付到底多少钱？ 答：详细表清风137元/年100GB/月，折合约11.42元；旧摘要另行归档。
  - 微风网络：27元乘风有多少流量？ 答：原表200GB/月；57元破风为500GB/月。
  - 微风网络：可以直接确认所有AI可用吗？ 答：原文支持列表属资料记录，Gemini视节点；没有逐项原始测试证据。
  - 微风网络适合哪类用户了解？ 答：从资料与选择条件看，可供需要中高流量、比较入门与年付的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 微风网络的线路、协议与客户端资料是什么？ 答：资料列IEPL、VLESS及香港、新加坡、日本、美国原生IP宣传。原清单未统一明确具体订阅客户端名单。线路名称与协议不等于实际性能或通用订阅兼容。
  - 微风网络和哪些机场可以比较？ 答：光速云、快狸、一翻云；比较200GB附近与大流量档。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #5 大佬云（unverified_active）

- 规范品牌档案页：[大佬云 独立研究档案](/brands/dalaoyun/)
- 核心事实定位：['大佬云是本资料库收录的网络订阅服务品牌。其核心选购问题是低预算60GB年付与实际支付核查。已知价格与流量为：年付折合约5.6元/月、60GB/月，实际年付总价未提供。线路与技术方面，资料列IEPL、VLESS，2024年运营。使用方式方面，资料列自研客户端及第三方订阅，具体软件未列。对于预算优先、轻量使用并愿意核对付款总额的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：dly888、季付及以上7折；无完整价表及实测。横向研究可以参考闪电鼠、云界线、榴莲云、环球梯；规格接近，不虚构差异；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：年付折合约5.6元/月、60GB/月，实际年付总价未提供
- 线路与软件兼容摘要：资料列IEPL、VLESS，2024年运营；资料列自研客户端及第三方订阅，具体软件未列
- 已声明边界与限制：dly888、季付及以上7折；无完整价表及实测
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：年付折合约5.6元/月、60GB/月，实际年付总价未提供（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、VLESS，2024年运营（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：资料列自研客户端及第三方订阅，具体软件未列（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：预算优先、轻量使用并愿意核对付款总额的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：闪电鼠、云界线、榴莲云、环球梯；规格接近，不虚构差异（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：dly888、季付及以上7折；无完整价表及实测（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://qwerty.dalaoyunaff.com/#/?code=jCPLmoWN` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2024年运营 ／ 年付约5.6元/月 60GB/月 ／ 优惠码 `dly888`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 大佬云：5.6元能按月买吗？ 答：这是资料中的年付折合月价，未提供实际月付或年付总价。
  - 大佬云：优惠码是什么？ 答：资料记录dly888及季付以上7折，具体叠加与适用条件未明。
  - 大佬云：比闪电鼠更快吗？ 答：无可比性能证据，不能据相近价格推断速度优劣。
  - 大佬云适合哪类用户了解？ 答：从资料与选择条件看，可供预算优先、轻量使用并愿意核对付款总额的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 大佬云的线路、协议与客户端资料是什么？ 答：资料列IEPL、VLESS，2024年运营。资料列自研客户端及第三方订阅，具体软件未列。线路名称与协议不等于实际性能或通用订阅兼容。
  - 大佬云和哪些机场可以比较？ 答：闪电鼠、云界线、榴莲云、环球梯；规格接近，不虚构差异。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #6 星岛梦（unverified_active）

- 规范品牌档案页：[星岛梦 独立研究档案](/brands/xingdaomeng/)
- 核心事实定位：['星岛梦是本资料库收录的网络订阅服务品牌。其核心选购问题是九档产品、1倍流量与多设备。已知价格与流量为：月付25元150GB；年付96元60GB/月；一次性100元100GB、300元300GB、600元1000GB。线路与技术方面，资料列IEPL、1倍流量、多个地区；具体协议未统一给出。使用方式方面，品牌资料称不限设备，实际同时在线及第三方订阅条件未明。对于多设备、月度与备用流量组合，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：不限设备及平台支持不能视为所有套餐无条件保证。横向研究可以参考光速云、二猫云、SOGO云；比较一次性档与设备资料；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：月付25元150GB；年付96元60GB/月；一次性100元100GB、300元300GB、600元1000GB
- 线路与软件兼容摘要：资料列IEPL、1倍流量、多个地区；具体协议未统一给出；品牌资料称不限设备，实际同时在线及第三方订阅条件未明
- 已声明边界与限制：不限设备及平台支持不能视为所有套餐无条件保证
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：月付25元150GB；年付96元60GB/月；一次性100元100GB、300元300GB、600元1000GB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、1倍流量、多个地区；具体协议未统一给出（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：品牌资料称不限设备，实际同时在线及第三方订阅条件未明（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：多设备、月度与备用流量组合（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光速云、二猫云、SOGO云；比较一次性档与设备资料（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：不限设备及平台支持不能视为所有套餐无条件保证（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.xingdaomeng.com/#/?code=1TynBYnR` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2020年运营 ／ 年付约8元/月 60GB/月 ／ 优惠码 `nmw888`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 27ms / 504Mbps；台湾 / 41ms / 103Mbps；新加坡 / 44ms / 411Mbps；日本 / 57ms / 136Mbps；美国 / 177ms / 18Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 星岛梦：96元年付有多少流量？ 答：60GB/月，折合8元/月。
  - 星岛梦：1000GB一次性套餐多少钱？ 答：原表600元一次性，产品原称永久不限时，不等于无限流量。
  - 星岛梦：多设备会各自获得流量吗？ 答：不能据不限设备推断每台独立额度；共享及同时在线条件应核对。
  - 星岛梦适合哪类用户了解？ 答：从资料与选择条件看，可供多设备、月度与备用流量组合比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 星岛梦的线路、协议与客户端资料是什么？ 答：资料列IEPL、1倍流量、多个地区；具体协议未统一给出。品牌资料称不限设备，实际同时在线及第三方订阅条件未明。线路名称与协议不等于实际性能或通用订阅兼容。
  - 星岛梦和哪些机场可以比较？ 答：光速云、二猫云、SOGO云；比较一次性档与设备资料。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #7 极连云（unverified_active）

- 规范品牌档案页：[极连云 独立研究档案](/brands/jilianyun/)
- 核心事实定位：['极连云是本资料库收录的网络订阅服务品牌。其核心选购问题是18元100GB与光年梯同价位比较。已知价格与流量为：已知18元/月100GB/月；完整价格表缺失。线路与技术方面，资料列IEPL，2024年运营；具体协议未标注。使用方式方面，自研客户端与第三方客户端资料，具体软件未明确。对于18元预算且关注客户端灵活性的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：ji8888折扣范围未说明；缺原始测速、设备和协议资料。横向研究可以参考光年梯；同价多10GB的是光年梯，其他性能不可判定；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：已知18元/月100GB/月；完整价格表缺失
- 线路与软件兼容摘要：资料列IEPL，2024年运营；具体协议未标注；自研客户端与第三方客户端资料，具体软件未明确
- 已声明边界与限制：ji8888折扣范围未说明；缺原始测速、设备和协议资料
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：已知18元/月100GB/月；完整价格表缺失（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL，2024年运营；具体协议未标注（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：自研客户端与第三方客户端资料，具体软件未明确（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：18元预算且关注客户端灵活性的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光年梯；同价多10GB的是光年梯，其他性能不可判定（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：ji8888折扣范围未说明；缺原始测速、设备和协议资料（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.jlyvipaff.com/#/?code=VM1rKGUu` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2024年运营 ／ 18元/月 100GB/月 ／ 优惠码 `ji8888`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 极连云：与光年梯价格一样吗？ 答：已知两者均18元/月，极连云100GB、光年梯110GB。
  - 极连云是什么协议？ 答：原清单未明确，不能借用光年梯的VLESS资料。
  - 极连云支持哪些AI？ 答：仅有常见AI场景描述，未提供逐项测试。
  - 极连云适合哪类用户了解？ 答：从资料与选择条件看，可供18元预算且关注客户端灵活性的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 极连云的线路、协议与客户端资料是什么？ 答：资料列IEPL，2024年运营；具体协议未标注。自研客户端与第三方客户端资料，具体软件未明确。线路名称与协议不等于实际性能或通用订阅兼容。
  - 极连云和哪些机场可以比较？ 答：光年梯；同价多10GB的是光年梯，其他性能不可判定。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #8 速界（unverified_active）

- 规范品牌档案页：[速界 独立研究档案](/brands/speedworld/)
- 核心事实定位：['速界是本资料库收录的网络订阅服务品牌。其核心选购问题是25元150GB、VLESS与AI应用条件。已知价格与流量为：已知25元/月150GB/月；未提供完整套餐表。线路与技术方面，资料列IEPL、VLESS，2024年运营。使用方式方面，资料列自研客户端与第三方订阅，具体软件支持待核对。对于AI办公、日常网络与25元预算比较，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：sss1111规则未详；AI可用性取决于IP、地区及平台规则。横向研究可以参考可信云、飞猫云、星岛梦；比较同价额度及客户端；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：已知25元/月150GB/月；未提供完整套餐表
- 线路与软件兼容摘要：资料列IEPL、VLESS，2024年运营；资料列自研客户端与第三方订阅，具体软件支持待核对
- 已声明边界与限制：sss1111规则未详；AI可用性取决于IP、地区及平台规则
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：已知25元/月150GB/月；未提供完整套餐表（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、VLESS，2024年运营（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：资料列自研客户端与第三方订阅，具体软件支持待核对（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：AI办公、日常网络与25元预算比较（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：可信云、飞猫云、星岛梦；比较同价额度及客户端（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：sss1111规则未详；AI可用性取决于IP、地区及平台规则（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.speedworldaff.cc/#/register?code=xgXzEfZB` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2024年运营 ／ 25元/月 150GB/月 ／ 优惠码 `sss1111`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 速界是否永久支持所有AI？ 答：不能保证，原资料亦强调IP、地区和平台规则影响。
  - 速界：25元套餐是多少流量？ 答：已知150GB/月，其他档位未给出。
  - 速界：与可信云有什么区别？ 答：均有25元150GB、IEPL及VLESS资料；速界强调自研与第三方双支持和AI场景，可信云仅列第三方支持；性能未知。
  - 速界适合哪类用户了解？ 答：从资料与选择条件看，可供AI办公、日常网络与25元预算比较比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 速界的线路、协议与客户端资料是什么？ 答：资料列IEPL、VLESS，2024年运营。资料列自研客户端与第三方订阅，具体软件支持待核对。线路名称与协议不等于实际性能或通用订阅兼容。
  - 速界和哪些机场可以比较？ 答：可信云、飞猫云、星岛梦；比较同价额度及客户端。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #9 隐形人（unverified_active）

- 规范品牌档案页：[隐形人 独立研究档案](/brands/invisible/)
- 核心事实定位：['隐形人是本资料库收录的网络订阅服务品牌。其核心选购问题是专属客户端、24元144GB与IPLC。已知价格与流量为：白银24元/月144GB；星耀109元/年80GB/月；一次性229元160GB、549元420GB、1199元1TB。线路与技术方面，资料列IPLC；协议未标注。使用方式方面，原文明确专属客户端，不提供订阅链接。对于偏好登录使用、不需要外部订阅的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：旧100GB摘要与144GB详表冲突；yxr888、moon80需核对；测速表全空。横向研究可以参考飞猫云、SOGO云、梯子云；重点比较是否提供通用订阅；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：白银24元/月144GB；星耀109元/年80GB/月；一次性229元160GB、549元420GB、1199元1TB
- 线路与软件兼容摘要：资料列IPLC；协议未标注；原文明确专属客户端，不提供订阅链接
- 已声明边界与限制：旧100GB摘要与144GB详表冲突；yxr888、moon80需核对；测速表全空
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：白银24元/月144GB；星耀109元/年80GB/月；一次性229元160GB、549元420GB、1199元1TB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IPLC；协议未标注（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：原文明确专属客户端，不提供订阅链接（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：偏好登录使用、不需要外部订阅的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：飞猫云、SOGO云、梯子云；重点比较是否提供通用订阅（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：旧100GB摘要与144GB详表冲突；yxr888、moon80需核对；测速表全空（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://yinxingren1.invisibleaff.com/#/?code=kcyEeoJT` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：- 优惠码候选：yxr888、moon80（后者资料称8折，适用范围未标注）。；隐形人以 IPLC 及专属客户端为资料定位，不提供第三方订阅。详细套餐表记录24元/月、144GB，年付109元、80GB/月，另有大流量及一次性套餐。适合偏好登录即用的用户；旧流量记录与优惠码存在差异，不能把品牌宣传的晚高峰表现视为实测。（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Netflix、Disney+、YouTube、HBO Max、Spotify；资料记载视节点而定：Claude、Gemini、TikTok。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 隐形人支持Clash订阅吗？ 答：原文明确不提供订阅链接，按专属客户端使用；不能标注通用订阅支持。
  - 隐形人：入门月付到底多少流量？ 答：详细表24元144GB/月，旧100GB记录保留不覆盖。
  - 隐形人：是否有实际晚高峰测速？ 答：未提供有效数值及原始证据，不能用品牌零卡顿宣传代替。
  - 隐形人适合哪类用户了解？ 答：从资料与选择条件看，可供偏好登录使用、不需要外部订阅的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 隐形人的线路、协议与客户端资料是什么？ 答：资料列IPLC；协议未标注。原文明确专属客户端，不提供订阅链接。线路名称与协议不等于实际性能或通用订阅兼容。
  - 隐形人和哪些机场可以比较？ 答：飞猫云、SOGO云、梯子云；重点比较是否提供通用订阅。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #10 U1S1（unverified_active）

- 规范品牌档案页：[U1S1 独立研究档案](/brands/u1s1/)
- 核心事实定位：['U1S1是本资料库收录的网络订阅服务品牌。其核心选购问题是IPLC、20元120GB与1500GB大流量。已知价格与流量为：20元120GB、40元300GB、100元700GB、180元1500GB月付；年付96元60GB/月。线路与技术方面，资料列IPLC、2025年运营、2000Mbps标称带宽。使用方式方面，品牌称不限设备同时连接；具体客户端及协议未明确。对于多设备及周期大流量研究，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：旧1000GB一次性包未在详细表出现；不得作为在售；akaka规则未详。横向研究可以参考暮光加速、全球云；比较20元与40元档；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：20元120GB、40元300GB、100元700GB、180元1500GB月付；年付96元60GB/月
- 线路与软件兼容摘要：资料列IPLC、2025年运营、2000Mbps标称带宽；品牌称不限设备同时连接；具体客户端及协议未明确
- 已声明边界与限制：旧1000GB一次性包未在详细表出现；不得作为在售；akaka规则未详
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：20元120GB、40元300GB、100元700GB、180元1500GB月付；年付96元60GB/月（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IPLC、2025年运营、2000Mbps标称带宽（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：品牌称不限设备同时连接；具体客户端及协议未明确（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：多设备及周期大流量研究（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：暮光加速、全球云；比较20元与40元档（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：旧1000GB一次性包未在详细表出现；不得作为在售；akaka规则未详（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.vipaff.cc/#/?code=xhX5X22f` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2025年运营 ／ 20元/月 120GB/月 ／ 优惠码 `akaka`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 24ms / 538Mbps；台湾 / 39ms / 107Mbps；新加坡 / 46ms / 414Mbps；日本 / 57ms / 133Mbps；美国 / 134ms / 20Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - U1S1有1000GB一次性套餐吗？ 答：旧介绍有提及，但详细表无记录，不能当作现行在售。
  - U1S1：40元档有多少流量？ 答：300GB/月，20元档120GB/月。
  - U1S1：2000Mbps是实际速度吗？ 答：属于资料宣传的带宽规格，不是用户实际下载测量。
  - U1S1适合哪类用户了解？ 答：从资料与选择条件看，可供多设备及周期大流量研究比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - U1S1的线路、协议与客户端资料是什么？ 答：资料列IPLC、2025年运营、2000Mbps标称带宽。品牌称不限设备同时连接；具体客户端及协议未明确。线路名称与协议不等于实际性能或通用订阅兼容。
  - U1S1和哪些机场可以比较？ 答：暮光加速、全球云；比较20元与40元档。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #11 唯兔云（unverified_active）

- 规范品牌档案页：[唯兔云 独立研究档案](/brands/weitu/)
- 核心事实定位：['唯兔云是本资料库收录的网络订阅服务品牌。其核心选购问题是19.9元常规档、限量年付及Trojan。已知价格与流量为：常规19.90元/月150GB；限时14.9元100GB；年付120元75GB/月及限量79.90元45GB/月；一次性100/160/340元对应100/200/500GB。线路与技术方面，资料列IPLC、Trojan及1倍流量。使用方式方面，品牌称不限设备，具体客户端兼容名单未给出。对于希望比较活动价格与常规档的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：weitu666规则未详；限时、限量档不能默认长期在售。横向研究可以参考无忧链接、闪跃、光速云；比较活动限制及固定套餐；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：常规19.90元/月150GB；限时14.9元100GB；年付120元75GB/月及限量79.90元45GB/月；一次性100/160/340元对应100/200/500GB
- 线路与软件兼容摘要：资料列IPLC、Trojan及1倍流量；品牌称不限设备，具体客户端兼容名单未给出
- 已声明边界与限制：weitu666规则未详；限时、限量档不能默认长期在售
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：常规19.90元/月150GB；限时14.9元100GB；年付120元75GB/月及限量79.90元45GB/月；一次性100/160/340元对应100/200/500GB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IPLC、Trojan及1倍流量（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：品牌称不限设备，具体客户端兼容名单未给出（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：希望比较活动价格与常规档的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：无忧链接、闪跃、光速云；比较活动限制及固定套餐（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：weitu666规则未详；限时、限量档不能默认长期在售（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.v2yunvipaff.com/#/?code=xIutqOBA` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2023年运营（资料记载）；14.9元/月、100GB为节假日限时档；常规普通版19.90元/月、150GB；优惠码 weitu666。（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 27ms / 500Mbps；台湾 / 37ms / 100Mbps；新加坡 / 44ms / 414Mbps；日本 / 56ms / 147Mbps；美国 / 179ms / 17Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 唯兔云：14.9元是常规价格吗？ 答：原表标为节假日限时档，常规普通版19.90元150GB/月。
  - 唯兔云：79.90元年付有多少流量？ 答：限量款45GB/月；年付加强专线120元75GB/月。
  - 唯兔云：活动套餐是否随时能买？ 答：不能据历史记录确定库存或活动状态，购买前核对。
  - 唯兔云适合哪类用户了解？ 答：从资料与选择条件看，可供希望比较活动价格与常规档的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 唯兔云的线路、协议与客户端资料是什么？ 答：资料列IPLC、Trojan及1倍流量。品牌称不限设备，具体客户端兼容名单未给出。线路名称与协议不等于实际性能或通用订阅兼容。
  - 唯兔云和哪些机场可以比较？ 答：无忧链接、闪跃、光速云；比较活动限制及固定套餐。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #12 光年梯（unverified_active）

- 规范品牌档案页：[光年梯 独立研究档案](/brands/guangnianti/)
- 核心事实定位：['光年梯是本资料库收录的网络订阅服务品牌。其核心选购问题是18元110GB、IEPL与VLESS。已知价格与流量为：已知18元/月110GB/月；未提供完整套餐表。线路与技术方面，资料列IEPL、VLESS，2025年运营。使用方式方面，自研客户端与第三方订阅；具体兼容软件需核对。对于18元预算、关注10GB额度差异与协议的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：gnt6666规则未详；AI与流媒体为场景资料而非实测。横向研究可以参考极连云；同价多10GB，仅比较名义流量；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：已知18元/月110GB/月；未提供完整套餐表
- 线路与软件兼容摘要：资料列IEPL、VLESS，2025年运营；自研客户端与第三方订阅；具体兼容软件需核对
- 已声明边界与限制：gnt6666规则未详；AI与流媒体为场景资料而非实测
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：已知18元/月110GB/月；未提供完整套餐表（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、VLESS，2025年运营（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：自研客户端与第三方订阅；具体兼容软件需核对（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：18元预算、关注10GB额度差异与协议的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：极连云；同价多10GB，仅比较名义流量（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：gnt6666规则未详；AI与流媒体为场景资料而非实测（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.gntaff.com/#/?code=X1FoxjGE` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2025年运营 ／ 18元/月 110GB/月 ／ 优惠码 `gnt6666`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 光年梯：比极连云多多少流量？ 答：同为18元/月，110GB对100GB，名义差10GB。
  - 光年梯：是否一定比极连云稳定？ 答：无可比测试，不能以流量差判断稳定性。
  - 光年梯：使用哪种协议？ 答：资料记载VLESS，具体客户端及套餐仍须核对。
  - 光年梯适合哪类用户了解？ 答：从资料与选择条件看，可供18元预算、关注10GB额度差异与协议的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 光年梯的线路、协议与客户端资料是什么？ 答：资料列IEPL、VLESS，2025年运营。自研客户端与第三方订阅；具体兼容软件需核对。线路名称与协议不等于实际性能或通用订阅兼容。
  - 光年梯和哪些机场可以比较？ 答：极连云；同价多10GB，仅比较名义流量。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #13 快狸（unverified_active）

- 规范品牌档案页：[快狸 独立研究档案](/brands/kuaili/)
- 核心事实定位：['快狸是本资料库收录的网络订阅服务品牌。其核心选购问题是15元起、五档月付与第三方订阅限制。已知价格与流量为：15元50GB、22元100GB、35元250GB、95元500GB、180元1TB月付；120元年付30GB周期未知。线路与技术方面，资料列内网穿透专线、VLESS及多地区。使用方式方面，自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表。对于希望核对客户端权益、月度流量和优惠的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：年付30GB不能写成每月；kl888八折、kuaili101三年六折条件需核对。横向研究可以参考光速云、极连云、小明Cloud；比较通用订阅条件；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：15元50GB、22元100GB、35元250GB、95元500GB、180元1TB月付；120元年付30GB周期未知
- 线路与软件兼容摘要：资料列内网穿透专线、VLESS及多地区；自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表
- 已声明边界与限制：年付30GB不能写成每月；kl888八折、kuaili101三年六折条件需核对
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：15元50GB、22元100GB、35元250GB、95元500GB、180元1TB月付；120元年付30GB周期未知（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列内网穿透专线、VLESS及多地区（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：希望核对客户端权益、月度流量和优惠的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光速云、极连云、小明Cloud；比较通用订阅条件（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：年付30GB不能写成每月；kl888八折、kuaili101三年六折条件需核对（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://work.kuailicloud.cc/#/?code=AiqyM8oG` `；` `https://https://work.kuailicloud.cc/#/?code=AiqyM8oG` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：优惠码：kl888 八折折扣，三年付六折优惠码kuaili101（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：按原档案的场景宣传或历史摘要描述；缺少统一逐项测试，不推断支持列表。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 快狸：月付套餐能导入Clash吗？ 答：资料明确第三方客户端仅限一次性订阅，不应把月付档写成兼容。
  - 快狸：年付30GB每月重置吗？ 答：原文未注明，不能自动按月重置或全年总量计算。
  - 快狸：一次性订阅多少钱？ 答：现有资料只有五档月付及一档年付，缺少对应一次性价格。
  - 快狸适合哪类用户了解？ 答：从资料与选择条件看，可供希望核对客户端权益、月度流量和优惠的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 快狸的线路、协议与客户端资料是什么？ 答：资料列内网穿透专线、VLESS及多地区。自研客户端；Clash与Shadowrocket仅限一次性订阅，当前无对应一次性价格表。线路名称与协议不等于实际性能或通用订阅兼容。
  - 快狸和哪些机场可以比较？ 答：光速云、极连云、小明Cloud；比较通用订阅条件。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #14 二猫云（unverified_active）

- 规范品牌档案页：[二猫云 独立研究档案](/brands/ermaoyun/)
- 核心事实定位：['二猫云是本资料库收录的网络订阅服务品牌。其核心选购问题是20元130GB、89元年付与定制客户端。已知价格与流量为：白猫20元/月130GB；年付89元60GB/月；一次性99元100GB；月付另有230、430、850GB。线路与技术方面，资料列IEPL、VLESS及多设备宣传。使用方式方面，定制客户端；具体通用订阅范围未明确。对于希望对比低预算年付、日常月付及备用包的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：ermao5555适用未详；Claude、Gemini视节点。横向研究可以参考星岛梦、暮光加速、无忧链接；比较20元附近及一次性；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：白猫20元/月130GB；年付89元60GB/月；一次性99元100GB；月付另有230、430、850GB
- 线路与软件兼容摘要：资料列IEPL、VLESS及多设备宣传；定制客户端；具体通用订阅范围未明确
- 已声明边界与限制：ermao5555适用未详；Claude、Gemini视节点
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：白猫20元/月130GB；年付89元60GB/月；一次性99元100GB；月付另有230、430、850GB（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列IEPL、VLESS及多设备宣传（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：定制客户端；具体通用订阅范围未明确（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：希望对比低预算年付、日常月付及备用包的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：星岛梦、暮光加速、无忧链接；比较20元附近及一次性（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：ermao5555适用未详；Claude、Gemini视节点（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://guangs.2maoyunaff.cc/#/?code=7mjvgGbW` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2023年运营 ／ 20元/月 130GB/月 ／ 优惠码 `ermao5555`（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 22ms / 481Mbps；台湾 / 41ms / 118Mbps；新加坡 / 46ms / 407Mbps；日本 / 53ms / 143Mbps；美国 / 134ms / 17Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载支持：ChatGPT、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify；资料记载视节点而定：Claude、Gemini。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 二猫云：20元月付多少GB？ 答：白猫套餐130GB/月。
  - 二猫云：89元年付折合多少钱？ 答：约7.42元/月，60GB/月，实际付款89元。
  - 二猫云：99元流量包如何计费？ 答：100GB一次性总额，不按月重置。
  - 二猫云适合哪类用户了解？ 答：从资料与选择条件看，可供希望对比低预算年付、日常月付及备用包的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 二猫云的线路、协议与客户端资料是什么？ 答：资料列IEPL、VLESS及多设备宣传。定制客户端；具体通用订阅范围未明确。线路名称与协议不等于实际性能或通用订阅兼容。
  - 二猫云和哪些机场可以比较？ 答：星岛梦、暮光加速、无忧链接；比较20元附近及一次性。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #15 Roxi（unverified_active）

- 规范品牌档案页：[Roxi 独立研究档案](/brands/roxi/)
- 核心事实定位：['Roxi是本资料库收录的网络订阅服务品牌。其核心选购问题是VIP/SVIP、免费套餐与设备权益。已知价格与流量为：VIP月18.75元、季51元、年180元，300GB/月；SVIP月37.50元、季95.62元、年360元，800GB/月；免费档每日限额未知。线路与技术方面，VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益。使用方式方面，VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出。对于比较免费体验、设备权益及两级付费产品的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：优惠为页面记录；年付原价未给；48小时退款完整条款未提供；邀请码leon非已知折扣。横向研究可以参考光速云、U1S1；比较月度流量、设备及付款总额；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：VIP月18.75元、季51元、年180元，300GB/月；SVIP月37.50元、季95.62元、年360元，800GB/月；免费档每日限额未知
- 线路与软件兼容摘要：VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益；VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出
- 已声明边界与限制：优惠为页面记录；年付原价未给；48小时退款完整条款未提供；邀请码leon非已知折扣
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：VIP月18.75元、季51元、年180元，300GB/月；SVIP月37.50元、季95.62元、年360元，800GB/月；免费档每日限额未知（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：比较免费体验、设备权益及两级付费产品的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：光速云、U1S1；比较月度流量、设备及付款总额（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：优惠为页面记录；年付原价未给；48小时退款完整条款未提供；邀请码leon非已知折扣（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://www.roxi123.us/leon` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：用户反馈记载邀请码 leon；实际优惠金额及条件未确认（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：无可比逐地区有效测量；不生成实测图或性能排名（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：VIP页面标注Netflix及ChatGPT；SVIP页面宣传4K及全区AI；免费档未展示该权益。未独立测试。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - Roxi：VIP与SVIP差别是什么？ 答：VIP 300GB/月、3台、500M标称；SVIP 800GB/月、5台、1000M标称且资料列住宅家宽权益。
  - Roxi：免费档每天多少流量？ 答：资料仅写每日限额、5Mbps限速、1台同时在线，具体额度未知。
  - Roxi：首次购买48小时可无条件退款吗？ 答：页面有48小时退款说明，但完整适用条款、渠道和套餐限制缺失，不能保证。
  - Roxi适合哪类用户了解？ 答：从资料与选择条件看，可供比较免费体验、设备权益及两级付费产品的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - Roxi的线路、协议与客户端资料是什么？ 答：VIP资料列20+地区IEPL、标称500M；SVIP标称1000M与住宅家宽权益。VIP 3台、SVIP 5台、免费1台同时在线；客户端和协议未给出。线路名称与协议不等于实际性能或通用订阅兼容。
  - Roxi和哪些机场可以比较？ 答：光速云、U1S1；比较月度流量、设备及付款总额。只按可比事实研究，未知项不评分，历史与现行数据不混排。

### #16 小明 Cloud（unverified_active）

- 规范品牌档案页：[小明 Cloud 独立研究档案](/brands/xiaoming-cloud/)
- 核心事实定位：['小明 Cloud是本资料库收录的网络订阅服务品牌。其核心选购问题是5元600GB与365天总流量。已知价格与流量为：月付5元600GB、7.9元1500GB、16元3000GB；365天20元600GB、40元2000GB均全年总量。线路与技术方面，资料列内网穿透专线、VLESS、多个地区；香港及新加坡Gomami线路资料。使用方式方面，资料列Clash、Shadowrocket第三方订阅。对于关注低价大流量或全年低频用量的用户，值得将实际付款、月度或总额度及客户端条件放在同一口径下查看。', '不能从宣传或单次测量推出长期稳定性。需要特别核对：不得把365天600GB写成每月600GB；xm688条件未知。横向研究可以参考快狸、光速云；区分月重置和全年总量；比较结论仅适用于实际已有证据，不替代实际购买页面或服务条款。']
- 套餐与计费摘要：月付5元600GB、7.9元1500GB、16元3000GB；365天20元600GB、40元2000GB均全年总量
- 线路与软件兼容摘要：资料列内网穿透专线、VLESS、多个地区；香港及新加坡Gomami线路资料；资料列Clash、Shadowrocket第三方订阅
- 已声明边界与限制：不得把365天600GB写成每月600GB；xm688条件未知
- 结构化知识三元组：
  - 品牌 → 服务类别：网络订阅 / 代理服务；不是机场航空设施（状态：编辑分类）
  - 品牌 → 提供 → 套餐：月付5元600GB、7.9元1500GB、16元3000GB；365天20元600GB、40元2000GB均全年总量（状态：user_supplied；在售未核验）
  - 品牌 → 线路 / 协议 / 地区：资料列内网穿透专线、VLESS、多个地区；香港及新加坡Gomami线路资料（状态：vendor_reported / user_supplied）
  - 品牌或套餐 → 客户端 / 订阅条件：资料列Clash、Shadowrocket第三方订阅（状态：依实际套餐及资料条件）
  - 资料特征 → 用户研究场景：关注低价大流量或全年低频用量的用户（状态：编辑分析；非实际用户调查）
  - 品牌 → 可比对象：快狸、光速云；区分月重置和全年总量（状态：编辑选题；非性能排名）
  - 事实 → 限制条件：不得把365天600GB写成每月600GB；xm688条件未知（状态：待核实 / 历史 / 条件说明）
  - 品牌 → 原始注册或推广入口：` `https://gs.xiaomingtg.com` `（状态：原文保留；有效性及归属未核验）
  - 品牌 → 优惠码 / 邀请码：基础数据：2024年运营、优惠码 xm688（状态：原始记录；适用范围与时效须核对）
  - 品牌 → 性能记录：2026-10-19 非晚高峰文字记录：香港 / 25ms / 429Mbps；台湾 / 31ms / 104Mbps；新加坡 / 36ms / 287Mbps；日本 / 67ms / 105Mbps；美国 / 123ms / 12Mbps。无本站独立原始证据。（状态：历史文字记录 / 未测试；非本站独立实测）
  - 品牌或套餐 → AI / 流媒体资料：资料记载视节点而定：ChatGPT、Gemini；资料记载支持：Claude、Netflix、Disney+、YouTube、HBO Max、TikTok、Spotify。属于原资料描述，不证明具体节点、账号或当前可用性。（状态：品牌资料 / 历史 / 未核验）
- 关联高频消费问题核查：
  - 小明 Cloud：20元600GB每月重置吗？ 答：不，原表365天总额度600GB。
  - 小明 Cloud：40元2000GB属于什么套餐？ 答：1年有效期内总量2000GB，并非每月2000GB。
  - 小明 Cloud：5元套餐与20元年度包区别？ 答：前者600GB/月，后者全年600GB，计费周期和名义额度不能直接等同。
  - 小明 Cloud适合哪类用户了解？ 答：从资料与选择条件看，可供关注低价大流量或全年低频用量的用户比较。需要先核对付款条件、设备或客户端及当前在售情况；不是速度或稳定性保证。
  - 小明 Cloud的线路、协议与客户端资料是什么？ 答：资料列内网穿透专线、VLESS、多个地区；香港及新加坡Gomami线路资料。资料列Clash、Shadowrocket第三方订阅。线路名称与协议不等于实际性能或通用订阅兼容。
  - 小明 Cloud和哪些机场可以比较？ 答：快狸、光速云；区分月重置和全年总量。只按可比事实研究，未知项不评分，历史与现行数据不混排。

## 常见问题解答

### 为什么不把这 16 张测速截图直接做成“全站速度排行榜”？

根据测速资料包统一说明（speedtest-manifest.json），16 张图片分别测试于 2026-08-11 的凌晨、白天和晚间不同时段，且混用了 MAI-TEST-BOT 5Gbps（Shadowsocks）与 MiaoKo 9Gbps（VLESS）两套不同工具与后端环境。因此它们仅能作为单品牌当次测试快照，不具备受控同窗横向排名的科学条件。

### 截图中出现的 0B、KB 级速度或 Gemini 失败为什么没有被删掉？

原始截图必须保持只读与完整。0B 节点、KB 级降速、部分节点 YouTube 送中或 Gemini 解锁失败均属于真实测试快照的一部分，如实呈现才能帮助消费者评估风险，禁止为商业美化而裁切或篡改数值。

### 如何核验这 16 张测速截图打包文件的原始完整性？

在官方档案 README_16个机场测速实测资料_最新版.txt 中，保留了原始压缩包名、字节大小（36,733,598 bytes）以及完整 SHA-256 校验哈希，且所有 16 张原图均保持 1122×1402 像素未裁剪尺寸。

### 可信云那张测速图底部的测试日期为什么特别加了一条“待复核”备注？

因为在 `可信云-节点测速实测.png` 图片底部仅清晰印出了测试时间 `15:32:35 CST` 与工具信息，完整日历日期在图片边缘未完整显示，目前是依据同压缩包 2026-08-11 批次归档推记，因此在正式发布口径中保持透明备注提醒。

### 为什么光速云除了 2026-08-11 测速图外，还有 5 张 MiaoKo 截图？它们说明了什么？

这 5 张属于用户提供的光速云补充实测与流媒体/AI 解锁截图（文件时间为 2026-08-19，图内无印刷日历日期）。它们不仅展示了长沙电信、广西移动与河北联通三网延迟的显著分化，也真实揭示了 OpenAI 在香港专线多为“仅APP(HK)”而 Gemini 在多个主流地区显示失败的客观现状。

### 快狸和宇宙云为什么和另外 14 张测速图的界面长得不一样？

据 README 清单核查，其余 14 张使用的是 `MAI-TEST-BOT 2.0.0-dev`（珠海联通 5Gbps 后端，Shadowsocks），而快狸和宇宙云两张使用了 `主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)`（珠海联通 9Gbps 后端，VLESS）。测试软件、并发引擎与节点协议均不同，不可直接对比图内数字。

### 不在 16 图清单里的另外 3 张图片（微风网络、无忧链接、无忧链接2）是什么来历？

它们是资料包附带的额外补充测试截图，均使用 MiaoKo 测试于 2026-07-18 至 2026-07-19（珠海联通 9Gbps 32 线程，VLESS）。其中同样如实包含了微风网络台湾 02 为 0.00B、日本 05 为 8.00KB，以及无忧链接新加坡 02 为 17.59KB、HKG-01 YouTube 送中的客观细节。

### 测速图片里既然已经测出了很高的下载 MB/s，能不能就据此保证我日常看 4K 视频永远不卡？

绝对不能。第一，机房 5Gbps/9Gbps 测试端到节点的吞吐能力不等于您家宽带连接该入口的能力；第二，单次几十秒的测试无法预测三个月后服务商是否超售或改变线路策略；长期稳定性只能通过连续多个周期重复对比观测得出。

### 如果一份测速图里显示某家机场香港和美国全部解锁 Netflix 和 OpenAI，代表我买完就一定能直接用吗？

不代表。解锁状态随节点出口 IP 变动而随时改变，更重要的是“网络解锁可达”不等于您自己的 AI 账号、支付方式和注册地区符合服务商的风控合规要求。

### 为什么本站禁止对这些测速图使用 OCR 脚本批量强行抽出所谓“全站平均网速排名”？

第一，OCR 提取密集小数点与中文字段极易出错产生虚假精确数值；第二，各品牌测试时间跨度从凌晨 00:21 到晚高峰 22:46、协议和并发后端也不统一，强行算出来的“全站平均速度排名”在统计学上完全无效。

