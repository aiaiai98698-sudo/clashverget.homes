# data-conflict-report.md｜跨资料冲突与待核实清单

> 所有冲突均遵循"保留原文追溯、前台明示状态、禁止静默覆盖或用 0 替代未知"的原则处理。

| 编号 | 涉及实体 | 冲突或异常描述 | 处理方式（已落地到 `data/`） |
|---|---|---|---|
| C-01 | 光速云 (`guangsuyun`) | `主推光速云品牌信息.txt` 明确列出 4 款套餐（极速版 25元/月、定制版 680元/月、轻量版 99元/年、致敬斯诺克147永久套餐 147元一次性）；而 `V2.2` 清单保存了 7 档记录（另含流光版 ¥34、量子版 ¥68、无界版 ¥138）。 | 固定商业展示卡采用专项资料的 4 档（月付 → 年付 → 一次性）；其余 3 档在完整套餐库保留并标注 `unverified_in_latest_brief`（最新专项未列，购买前须在官网核实是否在售）。 |
| C-02 | 光速云解锁截图 (`photo_2026-08-19_*.jpg`) | 5 张图文件修改时间为 `2026-08-19`，但截图底部页脚未显示完整日历测试日期；同时三网图显示香港节点 OpenAI 多为 `仅APP(HK)` 且部分节点 Gemini 显示 `失败`，与文字资料"视节点而定"需并列说明。 | `evidence.json` 明确标记 `dateConfidence: "file-mtime-only-no-date-in-image"`，页面展示具体条件与失败节点，不做无条件解锁宣传。 |
| C-03 | 快狸 (`kuaili`) | `V2.2` 原文同时出现双前缀错误链接 `https://https://work.kuailicloud.cc/#/?code=AiqyM8oG` 与修正后链接 `https://work.kuailicloud.cc/#/?code=AiqyM8oG`；且年付 30GB 未给出流量重置周期。 | `primaryAffiliateUrl` 使用修正后的 `https://work.kuailicloud.cc/#/?code=AiqyM8oG`，错误原文存放在 `alternateUrls` 作内部追溯；年付重置周期保持 `unknown`。 |
| C-04 | Roxi (`roxi`) | `V2.2` 开头已记录 `https://www.roxi123.us/leon` 与邀请码 `leon` 及 2026 运营记载，但末尾缺失汇总仍写未获取；年付原价与折扣条件未完整提供。 | 保留注册地址与 `leon` 优惠码，明确标记归属、免费日限额与退款条款为待核验，不自行反推年付原价。 |
| C-05 | 灵动云、浪网 (`lingdongcloud`, `wavenet`) | 个别表格行流量字段缺失（如 `浪网 入门` 多周期行标为 `缺失`/`未知`，`灵动云·至尊私人定制` 标为 `缺失`）；且两品牌属历史档案。 | 解析器保留原始行并将 `trafficGb` 置为 `null`（不填 0），`operationalStatus` 标为 `historical`，不纳入现行价格榜。 |
| C-06 | 唯兔云 (`weitu`) | 节假日 14.9 元与 79.90 元限量款与常规 19.9 元档并存。 | 限量/节日款标记 `saleStatus: "limited_promo"`，不作为长期固定入门价宣传。 |
| C-07 | 小明 Cloud (`xiaoming-cloud`) | 365 天 600GB 与 2000GB 易被误读为每月流量。 | `resetCycle` 统一设为 `one_time_total`（全年总额度，非每月重置）。 |
| C-08 | 微风网络、隐形人、灵猫网络、Firefly、U1S1、无忧链接 | 详细价格表与旧版摘要存在价格/流量/客户端口径差异（如微风 137元/年 vs 旧摘要、隐形人 24元/144GB vs 旧 100GB、灵猫 25元 vs 旧 19元、Firefly 按月购买括号 vs 96元年付、U1S1 旧 1000GB 一次性无详表、无忧链接第三方兼容冲突）。 | 全部依据 `V2.2 附录 A` 以详细价格表和保守兼容性口径为准，旧记录保留在 `raw` 字段与冲突说明中，无忧链接不自动判定完全兼容。 |
| C-09 | 大佬云等 7 家低价年付品牌 | 仅给出近似折算月价（如 `年付约5.6元/月`、`年付约14元/月`、`年付约7.4元/月`），未给出实际年付支付总额。 | 价格计算器与套餐对比表不反推实际付款总额，仅在卡片原样标注 `资料折算参考` 与 `实际总额待核实`。 |
| C-10 | 可信云 (`kexinyun`) 测速图 | `可信云-节点测速实测.png` 底部仅显示 `15:32:35 CST`，未显示完整日期，依据批次归入 `2026-08-11`。 | 在 `evidence.json` 保留 `dateConfidence: "date-inferred-from-batch-time-visible-in-image"`，页面提示发布前复核原始记录。 |
| C-11 | `ChatGPT` vs `ChatGPT Image` 等跨库实体 | 在短剧库与 AI 库合并时，同域名入口可能碰撞；且即梦AI/Seedance、Flow/Veo、剪映/CapCut 属于不同实体。 | 解析脚本优先按规范名称匹配主实体 ID，`ChatGPT` 复用 `ai-chatgpt`，`ChatGPT Image` 复用 `ai-chatgpt-image`，模型与工作室分别保留独立档案。 |
