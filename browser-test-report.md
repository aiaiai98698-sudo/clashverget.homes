# browser-test-report.md｜Playwright 真实浏览器验收报告

> 执行命令：`npm run test:browser`（基于系统空闲端口静态服务器 + 本地 Chrome 无头实测）｜执行日期：2026-12-17

## 1. 关键路由 HTTP 响应测试（全部 HTTP 200）

- `/`、`200`
- `/brands/guangsuyun/`、`200`
- `/airports/`、`200`
- `/plans/`、`200`
- `/clients/`、`200`
- `/tools/`、`200`
- `/search/`、`200`
- `/intelligence/evidence/`、`200`
- `/ai/short-drama/`、`200`
- `/resources/`、`200`
- 不存在路径 `/non-existent-route-check/`、`404`

## 2. 十档视口响应式与零横向溢出检查

在 `/`、`/brands/guangsuyun/` 与 `/tools/` 上分别验证了以下 **10 个视口宽度**：
`320px`、`360px`、`375px`、`390px`、`414px`、`768px`、`1024px`、`1280px`、`1440px`、`1920px`。

- **横向溢出失败数**：`0`（所有断点均满足 `scrollWidth <= clientWidth + 1`）。
- **控制台报错 / 未捕获异常**：`0` console errors、`0` page errors、`0` HTTP errors。

## 3. 核心交互功能实测结果

- **Pagefind 全文搜索**：在 `/search/` 输入中文 `光速云` 命中 `30` 条展示结果；输入英文 `Clash Verge Rev` 命中 `30` 条展示结果。
- **订阅消费账本本地读写与删除**：在 `/tools/` 添加测试条目后 `#ledger-table` 行数为 `1`，点击删除后行数为 `0`。
- **AI 短剧成本计算器**：切换页签后正常显示计算结果卡片（`shortDramaToolVisible: true`）。
- **首页品牌展开**：点击“展开全部 34 家收录品牌”后渲染全部 `34` 张品牌卡片。
- **移动端菜单**：在 `375px` 视口下汉堡菜单按钮可见且点击后成功打开 `.VPNavScreen`。
- **光速云商业推广入口**：页面中主链接 `href` 完整保留 `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y`，`rel` 属性为 `nofollow sponsored noopener`。
