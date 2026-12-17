# seo-geo-aeo-audit.md｜技术 SEO、GEO 实体网络与 AEO 问答验收报告

## 1. 技术 SEO 验收结果（源自 `npm run audit` 与 `npm run audit:content`）

- **页面级元信息**：全部 `119` 个静态 HTML 页面均包含独立 `<title>`、`<meta name="description">`、唯一 `<link rel="canonical" href="https://clashverget.homes/...">` 与 Open Graph 标签，且无重复规范 URL。
- **唯一 `<h1>` 与标题层级**：除 VitePress 客户端水合型 `404.html` 外，全部 `118` 个内容页均有且仅有 `1` 个 `<h1>`，`0` 同页重复 `<h2>`。
- **索引控制策略**：仓库默认开启生产索引开关 `process.env.INDEXABLE !== 'false'`；当前默认构建中 `117` 个公开页面输出 `index, follow` 并进入 `docs/.vitepress/dist/sitemap.xml`（逐页提取真实 `dateModified` 写入 `<lastmod>`），`404.html` 与 `/search/` 保持 `noindex, nofollow` 且不进入 Sitemap。
- **Robots、RSS 与 llms.txt**：`dist/robots.txt`、`dist/rss.xml` 与 `dist/llms.txt` 均随构建自动生成，且支持通过 `INDEXABLE=false npm run build` 一键切换为暂存禁止收录。
- **多平台验证钩子与 IndexNow**：`docs/.vitepress/config.mts` 预留 `SITE_VERIFY_GOOGLE`/`BING`/`BAIDU`/`SHENMA` 零占位符环境变量注入；`npm run indexnow` 默认 `--dry-run`。

## 2. GEO 与 AEO 结构化验收

- **Schema 图谱**：全站通过 `#organization` 与 `#website` 建立统一实体关联，按页面类型分别输出 `WebPage`、`Article`、`TechArticle`、`CollectionPage`、`Dataset`、`SoftwareApplication`、`WebApplication` 与 `BreadcrumbList`，零虚构评分或评论。
- **FAQPage 逐字一致**：`audit:content` 验证所有含 `FAQPage` JSON-LD 的页面，问题文本与页面可见 `<h3>` 标题 **0 处错位**。
- **Pagefind 中文全文检索**：静态构建后索引 `118` 个页面、`16,639` 个中文分词词条；实测中文（`光速云`）与英文（`Clash Verge Rev`）查询均正常返回结果并跳转。
