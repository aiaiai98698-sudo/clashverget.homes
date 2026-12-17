# originality-audit.md｜独立站点原创性与跨库去重审计

## 1. 独立站点差异化清单（Site DNA 合规）

- **独立品牌与主张**：`clash订阅台`（`clashverget.homes`），围绕“看懂订阅、选对套餐、管理网络消费”构建 10 阶段消费生命周期模型，非机场排行榜或软件下载站翻版。
- **独立视觉架构**：采用暖白期刊底色（`#F5F3EE`）、深钴蓝标题体系（`#253D76`）与铜金强调色（`#BB8047`）搭配深海军蓝网络观测面板（`#101827`），首页为 11 屏研究期刊与交互预算控制台。
- **独立工具体系**：12 款纯前端工具涵盖本地账本（零上传 + URL/Token 拦截）、跨周期总成本、一次性流量寿命、软件+订阅总账、证据覆盖度以及 AI 短剧预算估算。

## 2. 跨库实体去重与边界检查

- **AI 工具库（45）与 AI 短剧库（40）去重**：`data/entity-relationship-map.json` 完成 15 项同一产品实体复用（ChatGPT、Claude、Gemini、DeepSeek、Kimi、豆包、Midjourney、ChatGPT Image、Adobe Firefly、FLUX、可灵AI Kling、Runway、ElevenLabs、Suno、Udio），统一指向 `/ai/#<entityId>`。
- **产品与模型边界隔离**：未将 `即梦AI` 与 `Seedance`、`Google Flow` 与 `Veo`、`剪映` 与 `CapCut`、`ChatGPT` 与 `ChatGPT Image` 混淆合并。
- **内容重复与模板审计**：全站 `119` 个静态 HTML 页面经过 `npm run audit:content` 检测，`0` 未解析 `**`、`0` 同页重复 `<h2>`、`0` 机器本地路径泄露。
