# data-dictionary.md｜统一结构化数据底座字典

所有前端组件、Markdown 页面、计算器与 SEO/Schema 脚本统一从 `data/*.json` 读取，禁止各页面手写孤立数值。

## 1. 核心数据文件一览

| 文件路径 | 记录数 | 主键字段 | 说明 |
|---|---:|---|---|
| `data/site-config.json` | 1 | `siteDomain` | 域名、品牌、联系方式、配色令牌、索引开关 |
| `data/brands.json` | 34 | `brandId` | 机场品牌实体档案、展示顺序、协议、线路、兼容标志、SEO/GEO 字段 |
| `data/plans.json` | 231 | `planId` | 全量原始套餐表格行，含周期、币种金额、流量 GB、重置方式、在售状态 |
| `data/affiliate-links.json` | 34 | `brandId` | 完整保留 Hash/参数的商业推广入口与披露文本 |
| `data/facts.json` | 374 | `factId` | 品牌 GEO 事实三元组与资料状态 |
| `data/questions.json` | 204 | `questionId` | 品牌自然语言 AEO 问答 |
| `data/performance-records.json` | 14 | `recordId` | 历史文字测速记录（非本站实测） |
| `data/clients.json` | 28 | `clientId` | 通用代理客户端档案（含内核、平台、官方入口、3 组问答） |
| `data/platforms.json` | 6 | `platformId` | Windows / macOS / Android / iOS / Linux / OpenWrt 平台索引 |
| `data/ai-tools.json` | 45 | `entityId` | 通用 AI 工具档案与使用限制 |
| `data/free-resources.json` | 48 | `resourceId` | 免费资源档案与许可/条件说明 |
| `data/short-drama-tools.json` | 40 | `sdId` | AI 短剧/漫剧工具档案（含 `existingEntityId` 复用映射） |
| `data/evidence.json` | 24 | `evidenceId` | 原始测速/解锁图片清单、尺寸、时间戳、置信度与局限 |
| `data/entity-relationship-map.json` | 180 实体 | `entityId` | 跨库实体图谱、去重关系与语义三元组 |

## 2. 关键枚举值定义

- **`billingCycle`**：`monthly`（月付）、`quarterly`（季付）、`semiannual`（半年付）、`annual`（年付）、`biennial`（两年付）、`triennial`（三年付）、`one_time`（一次性/不限时）、`free`（免费）、`other`
- **`resetCycle`**：`monthly`（每月重置）、`one_time_total`（一次性总量/365天总额）、`daily`（每日限额）、`unknown`（未提供）
- **`saleStatus`**：`user_supplied`（资料提供待线上实时复核）、`historical`（历史归档）、`limited_promo`（限量/节日促销）、`unverified_in_latest_brief`（旧表有载但最新专项未列）
- **`supportsClash`**：`true`（资料明确支持 Clash/第三方通用订阅）、`false`（资料标明仅专属客户端）、`conditional`（限特定套餐或条件支持）、`unknown`（未明确，不推断）
- **`dataStatus`（证据）**：`measured`（实测批次截图）、`user_supplied`（用户提供截图/文本）、`vendor_reported`（品牌资料宣称）、`historical`（历史记录）
