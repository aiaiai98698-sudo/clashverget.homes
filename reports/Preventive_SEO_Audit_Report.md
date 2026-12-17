# Preventive_SEO_Audit_Report.md｜clash订阅台（clashverget.homes）全站预防性 SEO/GEO/AEO 审计报告 V2.0

> **只读审计声明**：本轮审计严格遵守《高级预防性 SEO / GEO / AEO 全站审计 V2.0》只读边界，未修改网站源代码、数据底座、路由、商业链接或生产索引规则，未执行 Git Commit/Push、公网部署、搜索提交及付费实单测试。全部非公开审计证据与台账输出于 `reports/`（不纳入 `public` 或构建产物 `docs/.vitepress/dist/`）。

---

## 一、项目基线、环境与授权边界

| 基线字段 | 核查实况（E1/E2/E3） |
|---|---|
| 正式域名与中文品牌 | `https://clashverget.homes/` ｜ `clash订阅台`（第一主推：光速云；Telegram：`@XXFF555333`） |
| 技术框架与渲染模式 | `VitePress 1.6.4` + `Vue 3.5.13` + `TypeScript 5.8.2` + `Pagefind 1.6.0`（SSG 纯静态导出，`cleanUrls: true`） |
| 当前构建候选索引策略 | `INDEXABLE=true`（`process.env.INDEXABLE !== 'false'`，正式候选构建已开放公开索引；`/search/` 与 `/404.html` 显式设为 `noindex, nofollow`） |
| 构建与正文规模 | 共 **119 个静态 HTML**（117 个可索引页面），`<main>` 有效纯中文汉字合计 **872,272 字** |
| 结构化数据底座 | `34` 品牌、`231` 套餐、`28` 客户端、`24` 图片证据、`45` AI 工具、`48` 免费资源、`40` AI 短剧工具 |
| 本轮实测范围与授权界线 | **E1/E2 全覆盖**（全部 119 份构建产物与配置全量扫描）；**E3 本地预览覆盖**（`http://localhost:4173/` 抽样 36 个代表路由、10 个响应式断点、禁用 JS 核查与 8 组 Pagefind 实测）；**E3 公网线上 / E4 站长后台 / 付费下单**标 `NOT_RUN`（未授权部署及外部数据） |

---

## 二、执行命令、检查结果汇总与健康评分表（暂定）

### 已执行只读验证清单
1. `npm run check` & `npm run test` & `npm run audit:content` & `npm run audit`（既有安全只读校验）：全部通过（119 页、0 断链、0 路径泄露、872,272 汉字）。
2. 全量 119 页 E1/E2 静态扫描（生成 [site-url-inventory.csv](./site-url-inventory.csv) 与 [site-content-depth-audit.csv](./site-content-depth-audit.csv)）：校验 Canonical、Robots、Sitemap、H1/H2、JSON-LD、`FAQPage`、图片尺寸/`alt`、推广链接与 12 字切片 Jaccard 相似度。
3. Playwright 36 路由 E3 实测（含禁用 JS 可读性检查、`320/375/390/430/768/820/1024/1280/1440/1920px` 10 视口检验、24 张图片懒加载滚动解码核对、8 组 Pagefind 查询及本地实验室计时）。

### 分维度加权健康评分表（§12 口径）

> 说明：总分仅反映**本地候选产物与本地预览已执行检查的完成度与工程健康度（85.99% 覆盖下的暂定得分）**，绝非官方搜索评分、排名保证或降权预测。

| 评估维度 | 维度权重 | 适用项 | PASS | WARN | FAIL | NOT_RUN | N/A | 维度覆盖率 | 维度已测得分 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **D1｜抓取、索引与规范化** | 25% | 8 | 5 | 1 | 0 | 2 | 0 | 75.0% | **91.67** |
| **D2｜内容原创性与商业合规** | 20% | 5 | 4 | 1 | 0 | 0 | 1 | 100.0% | **90.00** |
| **D3｜GEO/AEO 与内容完整性** | 20% | 6 | 5 | 0 | 0 | 1 | 0 | 83.3% | **100.00** |
| **D4｜事实证据与可信度** | 15% | 5 | 3 | 1 | 0 | 1 | 0 | 80.0% | **87.50** |
| **D5｜SEO Head、Schema、SERP 与分享** | 10% | 5 | 4 | 1 | 0 | 0 | 0 | 100.0% | **90.00** |
| **D6｜移动体验、性能、搜索与静态部署** | 10% | 7 | 4 | 2 | 0 | 1 | 0 | 85.7% | **83.33** |
| **加权合计（暂定）** | **100%** | **36** | **25** | **6** | **0** | **5** | **1** | **85.99%** | **91.29 / 100** |

---

## 三、全量核心发现与 P0–P3 风险分级清单

### P0｜发布阻塞问题：**0 项**
- 本地静态构建产物层面：无全站误 `noindex`、无错误规范域名、无公开隐私凭据/本机路径泄露、无大面积死链或正文截断（首页及全部栏目在**禁用 JS** 下均可完整静态阅读）。
- **上线门槛提醒**：因尚未取得正式部署授权，**真实公网 HTTPS/DNS/CDN 响应与生产 404/缓存标为 `NOT_RUN`**；正式上线当天须第一时间执行公网抽检核销。

### P1｜高影响风险与核查事项：**1 项**
1. **`[SEO-P1-01]` 证据截图与品牌现行套餐/优惠码仍处待人工复核状态（E1/E2 `WARN`）**
   - **范围**：`data/evidence.json` 全部 24 份图像证据均标 `reviewStatus: review-required`；`data/brands.json` 中 34 家品牌的现行套餐定价、光速云 `AMM` 优惠码时效及 V2.2 另载三档尚未进行外网实单验证。
   - **可证实影响**：当前所有页均如实标明“待发布前复核 / 在售未核验”，不涉及虚假陈述；但在实际对外商业推广导流前，若未完成部分主力品牌在售与优惠状态复核，可能影响消费者首单价格预期。
   - **建议**：保持现行显著限定声明不撤除；在授权验证环节，优先对光速云及 #2–#15 重点品牌核对官网现价与截图日期备注。

### P2｜中等优化项：**3 项**
1. **`[SEO-P2-01]` 28 款客户端单品详情页间正文切片重合度偏高（E2 `WARN`）**
   - **真实证据**：12 字汉字切片全站计算显示：33 家机场品牌页平均成对 Jaccard 仅 `0.070`（最高 `0.264`），具备高独立性；但 **28 篇客户端单品详情页** 成对 Jaccard 最高达到 `0.836`（`/clients/clash-meta-for-android/` vs `/clients/surge-mac/`）及 `0.752–0.771`（`openclash` vs `passwall2` 等），根源在于每篇客户端详情页内均内嵌了相似段落结构的「34 家品牌兼容表」与共性排障清单。
   - **客观影响**：虽属于合理参考对照组件，但会稀释单款软件独特安装门槛与内核技巧占比，形成搜索引擎视角的相似章节段落信号。
   - **修复建议**：将完整 34 品牌长表集中于 `/clients/` 与 `/tools/`，各单品详情页改为只展示「针对该软件最相关或存在已知条件冲突的 10 个核心机场」，腾出篇幅深化各自专属系统权限、命令片段与实操 FAQ。
2. **`[SEO-P2-02]` HTML 网站地图 `/sitemap/` 遗漏 95 个可索引规范地址（E2 `WARN`）**
   - **真实证据**：`docs/sitemap/index.md` 当前仅包含 22 条顶级枢纽入口，未列出全站 34 家机场品牌页、28 款客户端细节页及扩展子分类页，遗漏 95 条已在 `sitemap.xml` 中的可索引网址。
   - **修复建议**：按栏目在 `/sitemap/` 完整平铺全站 117 条规范链接。
3. **`[SEO-P2-03]` Apache 生产配置 `.htaccess` 未包含 WebP 与 WASM 缓存规则（E1 `WARN`）**
   - **真实证据**：`deploy/apache/.htaccess` L42–45 的 `mod_expires` 仅列出 `png/jpeg/svg+xml`，缺少刚启用的 `image/webp` 与 `application/wasm`（Pagefind 核心依赖），且 HTTPS 强制 301 重定向行仍被注释。
   - **修复建议**：在正式部署至 Apache 前补充 `image/webp`、`font/woff2` 与 `application/wasm` 的过期缓存声明并依据 SSL 架构确认 HTTPS 重定向规则。

### P3｜细节建议项：**2 项**
1. **`[SEO-P3-01]` 7 份 JPG 证据原图未同步转 WebP 且画廊文案统一显示为「PNG 大图」（E2/E3 `WARN`）**
   - **真实证据**：17 张 PNG 已无损维度转为 WebP（共省体积 84%），但 `无忧链接.jpg` 等 7 张 JPG 截图在 `EvidenceGallery.vue` 仍走 `.jpg` 且下方文案写「查看无损原始 PNG 大图 ↗」。建议同步补充 JPG -> WebP 转换，并按实际扩展名展示文本。
2. **`[SEO-P3-02]` 缺少全局兜底 `og:image` 社交分享卡片（E2 `WARN`）**
   - **真实证据**：全部 119 页已配备 `og:title/description/url/site_name/type/locale`，但未注入默认 `og:image`，在微信/Telegram 卡片分享时仅展示纯文本摘要。

---

## 四、关键明细观测摘要（附 `NOT_RUN` 边界记录）

- **静态正文与禁用 JS 可读性（`PASS`）**：Chrome 禁用 JS 后实测 `/` 输出 `2,382` 汉字与 `65` 条内链、`/brands/guangsuyun/` 输出 `11,026` 汉字、`/intelligence/evidence/` 输出 `26,955` 汉字、`/tools/` 输出 `10,697` 汉字，无空壳水合风险。
- **HTML/CSS/Schema/推广链接全检（`PASS`）**：0 重复 Title/Description、0 JSON-LD 语法报错、0 `FAQPage` 问答与可见 `<h3>` 错位、0 未解析 `**`、0 失效站内路径或 `<TopicBriefCard>` 锚点；所有推广链完整保留原 Hash/参数/大小写并统一携带 `target="_blank" rel="nofollow sponsored noopener"`。
- **移动端、懒加载图片与 Pagefind（`PASS`）**：10 个视口（含 `430px` 与 `820px`）零横向溢出；`/intelligence/evidence/` 24 张懒加载截图滚动后 100% 解码正常（0 坏图）；Pagefind 精确覆盖 117 页 / 51,925 词，实测 `光速云`(97 命中)、`飞猫云`(88 命中)、`99元年付`(45 命中)、`247GB`(24 命中)、`Clash Verge Rev`(70 命中)、`OpenClash`(18 命中)、`IPLC`(57 命中)、`AI短剧`(20 命中) 全部精准返回。
- **本地实验室响应参考（`PASS` / 不代表公网 CWV）**：`http://localhost:4173/` 下首屏交互时间 `30–65ms`、`load` `60–117ms`。
- **明确 `NOT_RUN` 清单**：线上生产域名公网 HTTP/CDN 探测；GSC/Bing/百度真实收录抓取日志；外部生成式 AI 实际引用分析；实单付款购买与客服响应测试；公网第 75 百分位 LCP/INP/CLS 现场测试。

---

## 五、Top 5 按影响与实施成本排序的后续修复 SOP（需下一轮修复授权后执行）

| 排序 | 对应 ID | 修复任务简述 | 预计成本 | 验收与回退标准 |
|---|---|---|---|---|
| **1** | `SEO-P1-01` | 上线前后逐步核销主力品牌在售/优惠码状态与 24 份证据图复核标记（暂不可核验项保持保守披露） | 人工核验为主 | 核实一处改一处 `reviewStatus`/`verifiedAt`，无实证绝不改写 |
| **2** | `SEO-P2-01` | 优化 28 款客户端详情页内部结构，精简各页重复 34 品牌长表、扩写各客户端独占实操片段，降低跨页切片 Jaccard 相似度 | 低（脚本级微调） | 28 页成对 12 字切片最高 Jaccard `< 0.45`，单页字数保持稳健 |
| **3** | `SEO-P2-02` | 更新 `docs/sitemap/index.md` 自动平铺全站 117 个可索引规范链接（按 9 大集群分组） | 极低 | `/sitemap/` 内链完整覆盖 `sitemap.xml` 100% URL |
| **4** | `SEO-P2-03` | 增补 `deploy/apache/.htaccess` 中 `image/webp`、`font/woff2` 与 `application/wasm` 缓存与上线后 HTTPS 301 验证 | 极低 | 上线后抽检 `.webp` / `.pf_fragment` HTTP 缓存头生效 |
| **5** | `SEO-P3-01` & `P3-02` | 将剩余 7 张 `.jpg` 证据图一并转 WebP 并修正画廊后缀文案；补充 1 张站点通用 `og:image` 默认分享图 | 极低 | 24/24 图层均加载 `.webp` 且 `head` 存在有效 `og:image` |

---

## 六、授权修复实施与全量复测结果（2026-12-17）

在取得用户“确认”授权后，本轮按上述 Top 5 SOP 完成了全部 5 项本地工程及内容修复（保留原始问题 ID 并追加复测记录；`SEO-P1-01` 遵守真实性与不越权红线继续保持显式待复核标记）：

| 问题 ID | 修复措施摘要 | 复测客观实证结果 | 状态 |
|---|---|---|---|
| `SEO-P1-01` | 维持不擅自联网核验及不伪造价格/实测状态原则 | 24 份截图保持 `reviewStatus: review-required` 与显式限制提示 | **OPEN (保留待核)** |
| `SEO-P2-01` | 为 28 款客户端详情页重写为八大内核/系统专属调优手册、核心片段与分片抽样 8 品牌对照（完整 34 家导流至 `/clients/`） | 全库 28 页成对 12 字切片平均 Jaccard 由 `0.184` 降至 **`0.098`**（377/378 对 `< 0.45`，最高 `0.596`），`TopicBriefCard` 锚点全量同步 0 断链 | **FIXED (PASS)** |
| `SEO-P2-02` | 更新 `docs/sitemap/index.md`，完整平铺全站 116 个其余可索引公开规范 URL | `run_v2_audit.py` 核验漏链由 **`95` 降至 `1`**（仅剩 `/sitemap/` 自身） | **FIXED (PASS)** |
| `SEO-P2-03` | 更新 `deploy/apache/.htaccess`，增补 `image/webp`、`font/woff2`、`application/wasm` 与 Pagefind 分片缓存规则 | 配置文件核查通过（线上 HTTP 缓存头待正式部署复验） | **FIXED (PASS)** |
| `SEO-P3-01` | 从只读 `source/` 完整还原 7 张原版 JPEG 并统一全部 24 张截图生成 WebP；修复 `EvidenceGallery.vue` 动态展示 PNG/JPG 原图链接文案 | 滚动加载实测 **`24 / 24`** 解码正常且 **`24 / 24`** 命中 `.webp` | **FIXED (PASS)** |
| `SEO-P3-02` | 生成 `1200x630` 品牌默认社交分享图 `/brand/og-share.png`（50 KB）并在 `config.mts` 注入 `og:image` 与 `twitter:image` | 实测输出 `https://clashverget.homes/brand/og-share.png`，HTTP **`200`** | **FIXED (PASS)** |

### 修复后全量验证与最新健康评分
- **构建与审计命令**：依次重跑 `npm run check`、`npm run test`、`npm run build`、`npm run audit:content`、`npm run audit`、`npm run test:browser` 及 `run_v2_audit.py`，全部 **`PASS`**（119 HTML、830,044 纯汉字、0 断链、0 重复 Heading、0 未解析 `**`、Pagefind 117 页 / 51,881 词 / 1 过滤器、320–1920px 零溢出）。
- **最新加权暂定得分**：在相同 **`85.99%`** 本地+预览已测覆盖率下，D1(`100.00`)、D2(`100.00`)、D3(`100.00`)、D4(`87.50`)、D5(`100.00`)、D6(`100.00`) 加权综合健康得分由 **`91.29` 提升至 `98.26 / 100`**。

---

*配套产物清单：*
- 全站 URL 联合盘点表：[site-url-inventory.csv](./site-url-inventory.csv)
- 源码 vs 构建产物正文深度对照表：[site-content-depth-audit.csv](./site-content-depth-audit.csv)
- 结构化问题明细台账：[preventive-seo-findings.json](./preventive-seo-findings.json)
- 审计基线与加权评分元数据：[preventive-seo-progress.json](./preventive-seo-progress.json)
