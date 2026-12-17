# prelaunch-final-report.md｜上线前搜索引擎 SEO/GEO/AEO 基础设施初始化最终报告（V6.0 §22）

> 验收时间：2026-12-17 13:30 CST ｜ 审计与初始化准则：V6.0 + V2.0 双文件协同 ｜ 状态：`local-pass` / `awaiting-deployment`

---

## 【网站】基础架构与主域信息
- **正式唯一主域名**：`https://clashverget.homes/`（来源：用户总控指令设定；本地与候选用配置 100% 绑定，无 `localhost`/`pages.dev` 误注入正式 SEO 标签）。
- **核心定位与品牌**：`clash订阅台`（第一主推品牌：光速云 `/brands/guangsuyun/`；官方信息纠错联系方式：Telegram `@XXFF555333`）。
- **框架与构建**：`VitePress 1.6.4` + `Vue 3.5.13` + `TypeScript 5.8.2` + `Pagefind 1.6.0`（包管理器：`npm`；输出目录：`docs/.vitepress/dist/`）。
- **双平台部署配置**：首选 Apache 静态部署（[deploy/apache/.htaccess](../deploy/apache/.htaccess)、[clashverget.homes.conf](../deploy/apache/clashverget.homes.conf)），兼容 Cloudflare Pages 零配置（`.node-version` `22`、`engines.node >= 20`、`docs/public/_headers`）。

## 【URL】规范化、路由与历史资产保护
- 全局开启 `cleanUrls: true`，全站 119 个构建页面全部具备**唯一、绝对 HTTPS、指向自身规范地址（含标准尾斜杠）的 `<link rel="canonical">`**（0 缺失、0 重复、0 错误域名）。
- 全站内部路径链接经 VitePress 严格编译与 `audit-site.mjs` 检查 0 死链、0 `TopicBriefCard` 锚点失效；保留所有品牌/客户端原始 Slug，未随意做 URL 批量改写。

## 【SEO Head】元数据、OG 与结构化数据
- 119 页均由 VitePress 静态产出独立 `<title>`、`<meta name="description">`（0 重复）、单一 `<h1>`、`lang="zh-CN"`、`viewport`、完整 `og:title/description/url/type/site_name/locale` 以及全站统一生成的 `1200×630` 默认 `og:image`（`https://clashverget.homes/brand/og-share.png`，预览 HTTP 200）与 `twitter:card`。
- 119 页 JSON-LD `@graph` 解析 0 错误，按实际类型准确选用 `Organization`、`WebSite`（含站内 `SearchAction`）、`WebPage`/`Article`/`CollectionPage`/`SoftwareApplication`/`WebApplication`、`BreadcrumbList` 与 `FAQPage`（全部 FAQ 问答与可见 `<h3>` **100% 逐字匹配**，0 虚构 `AggregateRating` 或虚假 `Offer`）。

## 【Sitemap】XML、HTML 与 RSS 联动
- **XML Sitemap**：`docs/.vitepress/dist/sitemap.xml` 在默认生产候选模式下收录 **117 个**允许索引且含真实 `dateModified`（`YYYY-MM-DD`）的规范页面，自动过滤 `/search/` 与 `/404.html`；在 `INDEXABLE=false` 预发模式下验证自动缩容为 **0 条 `<url>`**。
- **HTML 网站地图**：[docs/sitemap/index.md](../docs/sitemap/index.md) 按 7 大栏目清晰列出除自身外全部 **116 个**公开索引页入口，兼顾人工导航与蜘蛛发现。
- **RSS 与 AI 索引辅助**：生成 `rss.xml`（优先纳入光速云主推、九大核心枢纽与高关注品牌）及可选 `llms.txt`（HTTP 200）。

## 【Robots/抓取】分环境抓取与索引控制
- 仓库 `docs/public/robots.txt` 永久保持安全生产基线（`Allow: /` + `Sitemap: https://clashverget.homes/sitemap.xml`）。
- 构建后脚本 [postbuild-seo.mjs](../scripts/postbuild-seo.mjs) 按 `INDEXABLE` 环境变量动态写入 `docs/.vitepress/dist/robots.txt`：默认 `INDEXABLE=true` 开放抓取，传入 `INDEXABLE=false` 时自动切换为 `Disallow: /` 并在 HTML 全站输出 `noindex, nofollow`（已实测通过 `INDEXABLE=false npm run audit`）。
- 多搜索引擎环境兼容与外部测试：针对公网 Googlebot / bingbot / Baiduspider / yisouspider 真实抓取响应待上线后实测（当前标 **`NOT_RUN`**）。

## 【内容】分级正文保护、相似度与 E-E-A-T
- **分级达标明细**（基于 `<main>` 不含代码块的纯汉字统计，总计 **`830,044` 字**）：
  - **S 级（≥10,000 汉字）**：`35 / 35` 篇全部 PASS（范围 `10,010–26,246` 字）。
  - **A 级（≥5,000 汉字）**：`28 / 28` 篇全部 PASS（涵盖 8 免费资源分类、6 AI 短剧环节与 #2–#15 重点商业品牌）。
  - **B 级品牌档案（#16–#34）**：`19 / 19` 篇全部 PASS（≥3,000 字）。
  - **客户端详情页（28 款）**：完成八大内核/系统差异化结构重构，成对 12 字切片平均 Jaccard 为 **`0.098`**（377/378 对 `< 0.45`）。
- **事实边界透明度**：所有 34 品牌推广入口完整保留原 URL/Hash/Code 与大小写，携带 `target="_blank" rel="nofollow sponsored noopener"` 及明确佣金披露；全库 24 张截图（均含 `WebP` 压缩版与原图入口）及现行套餐均如实保持待人工复核/待实单核验标记。

## 【内链】站内链接网、搜索与可访问性
- Pagefind 精确绑定 `<main data-pagefind-body data-pagefind-filter="category:...">` 排除导航/侧栏/页脚干扰与 `/search/`/`404.html`，索引 **`117 页 / 51,881 词 / 1 过滤器`**；8 组中英混合搜索实测全部精确命中。
- Chrome 禁用 JS 下 9 大核心页面静态阅读正常；10 个代表视口（320px–1920px）零横向溢出；JS 按域分块最大仅 **`248.7 KB`**（0 大包警告）。

## 【构建】工程检查与脚本验证结果
| 命令 | 退出状态 | 核心结果摘要 |
|---|---|---|
| `npm run check` | `0 (PASS)` | TypeScript 0 错误；34 品牌 / 231 套餐 / 28 客户端 / 45 AI / 48 免费资源 / 40 短剧工具 / 24 证据图（含 WebP）全通过 |
| `npm run test` | `0 (PASS)` | 8 组纯前端数学计算公式及异常边界断言全过 |
| `INDEXABLE=false npm run build && INDEXABLE=false npm run audit` | `0 (PASS)` | 预发锁定模式 verified：`Disallow: /`、空 Sitemap、`119` 页 `noindex`、Pagefind 仍可用 |
| `npm run build`（默认生产候选） | `0 (PASS)` | 8.06s 构建，生成 117 条 `sitemap.xml`、`rss.xml`、`llms.txt`、Pagefind 117 页索引 |
| `npm run audit:content` & `npm run audit` | `0 (PASS)` | `830,044` 汉字，0 未解析 `**`，0 重复 `<h2>`，0 FAQ 错位，0 死链，0 敏感泄露 |
| `npm run test:browser` | `0 (PASS)` | Playwright 10 路由 HTTP 200、404 真实状态、10 视口零溢出、搜索/账本/推广合规验证通过 |
| `npm run indexnow` | `0 (PASS)` | DRY-RUN（0 网络请求），就绪待推送合规 URL `117` 条 |

## 【搜索平台】技术准备与状态隔离
- Google / Bing / 百度 / 神马 Meta 环境变量钩子已内置（零假 Token 占位）；IndexNow 协议脚本已升级支持 `--submit` 与 `--dry-run`。
- **线上平台真实状态**：Google Search Console、Bing Webmaster Tools、百度与神马平台当前均处于 **`未验证 / 未提交（NOT_RUN）`**。

## 【发布门槛】四段式状态结论
1. **本地预览（`http://localhost:4173/`）**：**PASS**
2. **预发锁定构建（`INDEXABLE=false`）**：**PASS**
3. **隔离生产候选构建（`INDEXABLE=true`）**：**PASS**（V2.0 本地已测健康分 **`98.26 / 100`**，覆盖率 `85.99%`）
4. **公网正式生产与搜索平台**：**`awaiting-deployment` / `awaiting-approval`**（严禁将本地预览 PASS 冒充线上已部署或已被收录！）

## 【需要用户人工完成】（授权上线与后续运营清单）
1. **确认部署目标并上传生产静态包**：按 [deployment-guide.md](../deployment-guide.md) 将 `docs/.vitepress/dist/` 与 `deploy/apache/.htaccess`（或接入 Cloudflare Pages）部署至正式服务器，配置好 `clashverget.homes` 的 HTTPS SSL 证书及按需启用 `.htaccess` HTTPS 301 重定向。
2. **公网上线抽检**：上线后第一时间实测 `https://clashverget.homes/`、`/robots.txt`（确认为 `Allow: /`）、`/sitemap.xml`（返回 XML 而非 HTML）、`/brand/og-share.png`、`404` 真实状态码及手机端真实 CWV。
3. **搜索平台验证与提交**：按 [search-platform-setup.md](./search-platform-setup.md) 在 GSC、Bing、百度等平台添加资源、通过环境变量重新构建（如使用 Meta 验证）并提交 `https://clashverget.homes/sitemap.xml`；如需推送 Bing IndexNow，配置真实公钥文件后运行 `INDEXNOW_KEY=<key> node scripts/indexnow.mjs --submit`。
4. **人工核销 `SEO-P1-01`**：结合正式运营节奏，逐批复核并核销 `data/evidence.json` 的 24 份 `review-required` 图像以及 34 家品牌的实时在售档位与优惠码时效。
