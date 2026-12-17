# search-platform-setup.md｜搜索引擎接入准备与平台配置清单（V6.0 §09/§20）

> 严格执行不编造验证令牌、不擅自提交站点地图、不自动修改 DNS/WAF 边界。全部环境变量为空时不渲染无意义占位 Meta 标签。

---

## 一、站点多平台 Meta 验证钩子（已预置于 `docs/.vitepress/config.mts`）

当前项目在构建阶段通过环境变量条件注入对应验证标签（零硬编码假 Token）：

| 搜索平台 | 项目环境变量 | 渲染 HTML `<meta name>` | 当前本地状态 |
|---|---|---|---|
| **Google Search Console** | `SITE_VERIFY_GOOGLE` | `google-site-verification` | 技术钩子就绪，待取得真实令牌 |
| **Bing Webmaster Tools** | `SITE_VERIFY_BING` | `msvalidate.01` | 技术钩子就绪，待取得真实令牌 |
| **百度搜索资源平台** | `SITE_VERIFY_BAIDU` | `baidu-site-verification` | 技术钩子就绪，待取得真实令牌 |
| **神马站长平台** | `SITE_VERIFY_SHENMA` | `shenma-site-verification` | 技术钩子就绪（仅在平台实际下发时填入，不盲猜生效） |

---

## 二、正式上线后的逐平台接入步骤（需人工核对官方菜单）

### 1. Google Search Console
1. 先确认线上 `https://clashverget.homes/`、`robots.txt`、`sitemap.xml` 与 HTTPS 重定向响应正常。
2. 打开 Search Console 添加站点资源（建议按域名属性 DNS TXT 验证，或按网址前缀 `https://clashverget.homes/` 使用 `SITE_VERIFY_GOOGLE` 重新构建部署）。
3. 进入「站点地图（Sitemaps）」提交：`https://clashverget.homes/sitemap.xml`。
4. 利用「网址检查（URL Inspection）」人工抽查首页、`/brands/guangsuyun/`、`/subscriptions/` 与 `/tools/` 抓取渲染实况。*注：Google 不支持 IndexNow，请勿使用针对特定招聘/直播流类型的 Indexing API 提交普通研究文章。*

### 2. Bing Webmaster Tools 与 IndexNow
1. 登录 Bing Webmaster Tools 添加 `https://clashverget.homes/`，可通过 DNS、导入已验证的 GSC 属性，或传入 `SITE_VERIFY_BING` 触发构建验证。
2. 在 Sitemaps 栏位提交：`https://clashverget.homes/sitemap.xml`。
3. **可选接入 IndexNow（协议支持脚本已就绪于 `scripts/indexnow.mjs`）**：
   - 第一步：生成 8–128 位十六进制密钥（例如 `<your-hex-key>`），将同名验证文件 `<your-hex-key>.txt`（正文仅为该 key 本身）放置到 `docs/public/<your-hex-key>.txt` 重新构建上传，确保 `https://clashverget.homes/<your-hex-key>.txt` 返回 HTTP `200` 纯文本。
   - 第二步：先本地脱敏预演：
     `npm run indexnow`（默认 `--dry-run`，不发外网请求）。
   - 第三步：仅在上线且有实际新增/更新页面需要推送时执行：
     `INDEXNOW_KEY=<your-hex-key> node scripts/indexnow.mjs --submit`

### 3. 百度搜索资源平台 / 神马 / UC·夸克发现生态
1. 百度：使用已认证账号添加 `https://clashverget.homes/`，按平台可选 HTTPS 文件验证或传入 `SITE_VERIFY_BAIDU` 完成归属校验后，核对当前账号实际开放的站点地图或主动推送额度。
2. 神马 / UC·夸克：上线后前往当时官方可用站长入口核实实际支持的验证与数据提交能力；若提供 Meta 验证码再填入 `SITE_VERIFY_SHENMA`，无可核验入口则不作额外假承诺。
