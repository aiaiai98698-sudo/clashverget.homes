# source-audit.md｜九份项目资料与测试证据完整审计

> 审计日期：2026-12-17｜原始母档案只读保存在 `source/`，构建与展示层读取经清洗的 `data/*.json` 与 `docs/public/images/evidence/`。

## 一、九份核心文本资料清单

| 序号 | 仓库相对路径 | 版本/日期 | 解析规模（原始记录） | 冲突/处理结论 |
|---:|---|---|---|---|
| 1 | `source/docs/八份知识资料融合补充指令 V2.0.txt` | V2.0（2026-12-11） | 融合规范与跨库去重规则 | 作为资料治理与跨库映射依据 |
| 2 | `source/docs/通用全站内容矩阵生产系统 V3.0.txt` | V3.0（2026-12-11） | 12 大内容体系、S/A/B/C 分级 | 指导内容架构与验收，不重复执行旧 V2.0 |
| 3 | `source/docs/机场品牌图表样式.txt` | V2.0（2026-12-09） | 12 类专业网络可视化口径 | 区分 `measured`、`vendor_reported`、`user_supplied`、`historical` |
| 4 | `source/docs/通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt` | V2.0（2026-12-09） | 28 份客户端档案、6 大平台 | 全部导入 `data/clients.json` 与 `data/platforms.json` |
| 5 | `source/docs/通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt` | V1.0（2026-12-09） | 48 份免费资源、8 大分类 | 全部导入 `data/free-resources.json` |
| 6 | `source/docs/通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt` | V1.0（2026-12-09） | 45 份 AI 工具档案、8 大分类 | 全部导入 `data/ai-tools.json` |
| 7 | `source/docs/通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt` | V1.0（2026-12-11） | 40 份短剧工具、6 大环节 | 全部导入 `data/short-drama-tools.json`，与 AI 库完成 15 项同实体复用 |
| 8 | `source/docs/推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt` | V2.2（2026-12-09） | 34 家品牌、231 条含 ¥ 套餐行、204 条问答 | 全部导入 `data/brands.json`、`data/plans.json`、`data/questions.json` |
| 9 | `source/docs/主推光速云品牌信息.txt` | 专项资料 | 光速云 4 档核心在售规格、优惠码 `AMM`、节点数量 | 优先作为光速云核心展示依据，与 V2.2 的 7 档记录并列披露差异 |

## 二、测速与解锁图片证据审计（共 24 张）

| 批次 | 仓库相对路径 | 数量 | 格式与尺寸 | 数据属性与局限 |
|---|---|---:|---|---|
| 16 品牌节点测速实测包 | `source/evidence/speedtest/*.png`（依 `speedtest-manifest.json`） | 16 张 | PNG，1122×1402 | `measured` / `review-required`，2026-08-11 不同时间段 MAI-TEST-BOT / MiaoKo 快照，非受控同窗横向排名 |
| 额外节点测速/解锁图 | `微风-节点测速实测.png`、`无忧链接.jpg`、`无忧链接2.jpg` | 3 张 | 2091×3192 / 870×1280 / 789×1280 | `user_supplied` / `review-required`，2026-07-18 至 2026-07-19 MiaoKo 单次测速与御三家流媒体快照 |
| 光速云测速与解锁截图 | `source/evidence/guangsuyun/photo_2026-08-19_*.jpg` | 5 张 | JPG，825×808 至 869×1067 | `user_supplied` / `review-required`，图内无印刷日历日期（仅文件时间 `2026-08-19`），呈现长沙电信/广西移动/河北联通/珠海联通不同环境结果及部分地区 Gemini 失败状态 |

## 三、原始规模 vs 独立核验规模说明

- **34 家机场品牌**：全部具备原始档案与结构化数据，其中 30 家标注 `unverified_active`（待线上实时核验），4 家（宇宙云、灵动云、浪网、边缘节点）保留为 `historical`（历史档案，不纳入现行价格榜）。
- **12 家仅含入门参考价的品牌**（大佬云、极连云、速界、光年梯、宇宙云、可信云、闪电鼠、云界线、榴莲云、神行加速、环球梯、梯子云）：原档案未提供多档位明细表，结构化数据不推算未知总额。
- **扩展实体（AI 45 + 免费资源 48 + AI 短剧 40）**：原始工具资料合计 133 份，跨库去重后对应 118 个不重复扩展工具/资源实体；其中与通用 AI 工具重复的 15 项（ChatGPT、Claude、Gemini、DeepSeek、Kimi、豆包、Midjourney、ChatGPT Image、Adobe Firefly、FLUX、可灵AI Kling、Runway、ElevenLabs、Suno、Udio）均复用主实体 ID，不把即梦与 Seedance、Flow 与 Veo、剪映与 CapCut 混淆合并。
