<div align="center">
  <img src="docs/public/brand/logo.svg" width="64" height="64" alt="clash订阅台 Logo" />
  <h1>clash订阅台 · clashverget.homes</h1>
  <p><strong>看懂订阅、选对套餐、管理网络消费。</strong></p>
  <p>基于数字订阅研究期刊与可计算数据控制台理念打造的中文网络订阅消费研究平台</p>
  <p>
    <a href="https://clashverget.homes/"><img src="https://img.shields.io/badge/Domain-clashverget.homes-253D76" alt="Domain clashverget.homes" /></a>
    <img src="https://img.shields.io/badge/VitePress-1.6.4-253D76" alt="VitePress 1.6.4" />
    <img src="https://img.shields.io/badge/Vue-3.5%20%2B%20TypeScript-357F6B" alt="Vue 3.5 + TypeScript" />
    <img src="https://img.shields.io/badge/Search-Pagefind%201.6%20(zh--cn)-BB8047" alt="Pagefind 1.6" />
    <img src="https://img.shields.io/badge/Node-%3E%3D20%20(v22)-357F6B" alt="Node >= 20" />
    <img src="https://img.shields.io/badge/Indexable-true%20(env%20switch)-357F6B" alt="Indexable: true" />
  </p>
</div>

---

## 核心定位与 Site DNA

**clash订阅台**（正式主域名：`https://clashverget.homes/`）不是简单换皮的“机场排行榜”，也不是非官方软件镜像下载站，而是围绕用户完整的 **10 阶段网络订阅消费生命周期** 构建的原创研究与工具平台：

```text
需求识别 → 软件兼容确认 → 套餐研究 → 预算安排 → 品牌选择 → 注册购买 → 使用知识 → 续费评估 → 服务风险判断 → 替代服务研究
```

- **第一主推品牌**：[光速云](https://clashverget.homes/brands/guangsuyun/)（2020 年运营记载 · 25 元/月 168GB、99 元/年 69GB/月、147 元一次性 247GB 等专项研究，商业展示序与客观筛选/证据完整度严格分离）
- **六维研究坐标**：`使用需求 × 软件兼容性 × 流量周期 × 实际支付金额 × 证据完整度 × 服务权益`
- **资料纠错与联系渠道**：Telegram `@XXFF555333`（不冒充 Clash、Clash Verge Rev、Mihomo 或任何收录品牌官方客服）

---

## 全站规模与核验实况

| 工程与内容维度 | 当前核验规模 | 数据 / 验证来源 |
|---|---:|---|
| 机场品牌独立研究档案 | **34 家**（1 家 S 级主推 + 14 家重点 + 15 家收录 + 4 家历史归档） | `data/brands.json` · `/brands/*/` |
| 原始套餐价格数据行 | **231 条**（覆盖月付 / 季付 / 半年付 / 年付 / 一次性不限时） | `data/plans.json` · `/plans/` |
| 通用客户端与操作系统平台 | **28 款客户端 + 6 大系统**（Windows / macOS / Android / iOS / Linux / OpenWrt） | `data/clients.json` · `/clients/` |
| 测速与流媒体解锁原图证据 | **24 张**（全部生成高压缩 WebP 并保留原图入口，保存原始标注局限） | `data/evidence.json` · `/intelligence/evidence/` |
| 扩展实用知识实体 | **45 款 AI + 48 项免费资源 + 40 款 AI 短剧工具**（去重共 180 个唯一实体） | `data/ai-tools.json` 等 |
| 静态 HTML 与有效中文正文 | **119 页**（117 页可索引）· **`830,044` 纯汉字**（35 篇 ≥10k + 28 篇 ≥5k 达标） | `content-wordcount-report.md` |
| 原创纯前端消费决策工具 | **12 款**（本地消费账本零上传、年度成本对比、续费评估、一次性寿命测算等） | `src/lib/subscriptionMath.ts` · `/tools/` |
| 站内全文搜索引擎 | **Pagefind 1.6 Extended**：索引 **117 页 / 51,881 词**，含原生分类过滤器 | `/search/` |
| 关键词 URL 映射与审计 | **960 条**映射（0 虚构搜索量）；V2.0 本地/预览健康分 **98.26 / 100** | `keyword-url-map.csv` · `reports/` |

---

## 信息架构与目录结构

```text
├── docs/                       # VitePress 站点源码、9 大专题集群与原创期刊主题
│   ├── .vitepress/
│   │   ├── config.mts          # SEO Head、JSON-LD @graph、transformHtml Pagefind 标记、手动分包
│   │   └── theme/              # 数字订阅期刊视觉 Token（#F5F3EE/#253D76）、异步交互组件与页脚
│   ├── subscriptions/          # 一级专题 A：订阅生命周期中心（6 篇万字级研究）
│   ├── airports/ & brands/     # 一级专题 B：34 家机场品牌数据库 + 独立深评
│   ├── plans/                  # 一级专题 C：231 条套餐实付金额、单 GB 成本与周期对照
│   ├── clients/                # 一级专题 D：6 大平台索引 + 28 款差异化客户端档案
│   ├── knowledge/ & guides/    # 一级专题 E/F：协议/专线百科与 HTTP/DNS/TUN 故障诊断
│   ├── intelligence/           # 一级专题 G：24 张原图证据库、4 家历史风险档案与退场预警
│   ├── tools/                  # 一级专题 H：12 款纯前端计算与诊断工具台
│   ├── resources/ & ai/        # 一级专题 I：48 项免费资源、45 款 AI 工具与 40 款 AI 短剧全流
│   └── public/                 # Logo、1200×630 OG 分享图、WebP+原图证据、_headers、robots.txt
├── data/                       # 统一结构化 JSON 单一事实源（禁止手工多处硬编码价格）
├── src/lib/                    # 消费金融数学公式与输入边界验证（Zero-Token 防泄露拦截）
├── scripts/                    # 数据解析、prebuild/postbuild SEO、内容/SEO/Playwright 自动化审计、IndexNow
├── deploy/apache/              # Apache 2.4+ .htaccess（HTTPS/尾斜杠/WebP+WASM 缓存/404）与 vhost
├── reports/                    # V2.0 + V6.0 非公开 SEO/GEO/AEO 全站审计、119 URL 盘点与上线清单
└── source/                     # 只读原始资料母档案（永不直接构建发布）
```

---

## 本地开发、审计与多环境构建

运行环境要求 **Node.js ≥ 20**（仓库根目录 [`.node-version`](./.node-version) 已锁定 `22`）。

```bash
# 1. 安装依赖
npm install

# 2. 启动热更新开发服务器
npm run dev

# 3. 执行类型检查、统一数据完整性校验与数学边界单元测试
npm run check
npm run test

# 4. 生产候选构建（默认 INDEXABLE=true：Allow: /、sitemap.xml 117 条、robots index, follow 及 Pagefind）
npm run build

# 5. 全站自动化质量、SEO 规范与 10 断点 Playwright 浏览器验收
npm run audit:content
npm run audit
npm run test:browser

# 6. 临时内测 / 预览锁定收录（仅生成 dist/robots.txt Disallow: /、空 Sitemap 与全站 noindex，不污染源码）
INDEXABLE=false npm run build && INDEXABLE=false npm run audit

# 7. IndexNow 协议预演（上线并部署公钥文件后再传入 INDEXNOW_KEY 与 --submit）
npm run indexnow
```

---

## 生产部署方案

### 方案 A｜Cloudflare Pages（零配置 Git 直连）
仓库已按照永久生产上线规范完成默认配置：
- **Build command**：`npm run build`
- **Build output directory**：`docs/.vitepress/dist`
- **Node 版本**：仓库内置 `.node-version`（`22`）及 `package.json` `"engines": { "node": ">=20" }`，平台自动匹配。
- **安全与缓存头**：`docs/public/_headers` 自动部署（不含 `X-Robots-Tag: noindex`，配置 `/robots.txt`、`sitemap.xml`、`/assets/*` 与 `/images/*` 缓存）。

### 方案 B｜Apache 静态网站部署
参考 [deployment-guide.md](./deployment-guide.md) 与 [deploy/apache/clashverget.homes.conf](./deploy/apache/clashverget.homes.conf)：
1. 将 `npm run build` 产出的 `docs/.vitepress/dist/` 全量上传至站点根目录（例如 `/var/www/clashverget.homes/dist/`）。
2. 确保 Apache 已开启 `mod_rewrite`、`mod_headers`、`mod_expires`、`mod_deflate` 与 SSL，并将 [deploy/apache/.htaccess](./deploy/apache/.htaccess) 随产物一同启用。

---

## 数据治理与商业透明声明

1. **禁止虚构与价格混淆**：严格区分「实际付款金额」与「年付折合月均价」、区分「每月重置额度」与「一次性总流量」，所有未核验或待复核字段明确标注，绝不以 `0` 冒充未知。
2. **商业披露清晰**：所有推广链接均完整保留原始参数与大小写，附加 `target="_blank" rel="nofollow sponsored noopener"` 并在页面显式披露潜在佣金归属。
3. **只读保留母档案**：原始资料归档在 `source/` 下只读保存；所有结构化审计文档保留于 `reports/` 供运营与站长平台核查，不进入构建产物 `dist/`。
