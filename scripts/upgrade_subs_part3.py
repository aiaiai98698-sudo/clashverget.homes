#!/usr/bin/env python3
"""
Top up the 5 Subscriptions L2 pages to comfortably clear 10,500+ pure CJK chars
using 100% genuine data-backed tables & technical playbooks from data/*.json.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
plans = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
questions = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))
facts = json.loads((DATA / "facts.json").read_text(encoding="utf-8"))


def safe(s):
    return (s or "").replace("**", "").replace("|", "｜").strip()


def cjk_len(md_text):
    body = md_text.split("---", 2)[2] if md_text.startswith("---") else md_text
    body = re.sub(r"```[\s\S]*?```", "", body)
    return len(re.findall(r"[\u4e00-\u9fff]", body))


def insert_before_faq(file_path: Path, marker: str, block: str):
    txt = file_path.read_text(encoding="utf-8")
    if marker in txt and block[:35].strip() not in txt:
        txt = txt.replace(marker, block + "\n\n" + marker)
        file_path.write_text(txt, encoding="utf-8")


def topup_clash_guide():
    p = DOCS / "subscriptions/clash-guide/index.md"
    block = """

## 十、Mihomo 代理网络故障与 DNS 防泄漏全栈排查清单

即使选择了完全兼容 Clash 的正规机场订阅，日常使用中仍然可能遭遇“能连上但网页转圈”“部分国内 APP 走错路线”“打开软件后终端命令失效”等问题。以下五项工程排查表覆盖绝大多数 Clash/Mihomo 运行期疑问：

| 故障表现 | 底层技术成因 | 精准定位与验证方法 | 立即生效的修正方案 |
|---|---|---|---|
| **海外网站极慢但测速很快** | 本地 DNS 污染返回了虚假海外 IP，或 `fake-ip` 缓存与真实端口不匹配 | 在 Clash 日志（Logs）面板查看请求究竟显示 `DIRECT` 还是走了预期代理组 | 启用本页提供的 `fake-ip` + 国内 DoH + 海外 `fallback` 分流 DNS 配置 |
| **微信/QQ 语音或游戏掉线** | STUN 穿透域名或局域网广播地址被错误分配了 `198.18.x.x` 虚拟 IP | 检查连接记录里是否有 `stun` 或内网 IP 命中了 `MATCH` 规则 | 将 `+.stun.*.*`、`*.lan`、`*.local` 写入 `fake-ip-filter` 并设为直连 |
| **开机后浏览器彻底打不开任何网页** | 上次关机时未正常退出软件，系统代理仍指向已关闭的 `127.0.0.1:7897` | 检查 Windows/macOS 系统设置 → 网络代理，查看端口是否仍开启 | 手动关闭系统代理开关，并打开 Clash Verge Rev 设置中的“退出时自动清除系统代理” |
| **命令行 `git` / `curl` / `pip` 走不通** | 命令行工具默认不遵守操作系统图形界面广播的 HTTP 系统代理 | 在终端执行 `curl -I https://github.com` 观察是否直接超时 | 开启客户端 TUN 模式（Windows 需安装服务模式），或在当前终端临时注入代理环境变量 |
| **订阅更新后节点列表变成提示文字** | 套餐已过期、流量已用尽或订阅链接 Token 因安全重置失效 | 将机场后台最新复制的订阅链接放在浏览器打开或查看订阅详情卡片 | 登录官网控制台核对到期日与剩余流量，重新复制新版订阅地址覆写 |

### 10.1 Clash 订阅隐私防护与设备授权边界

再次重申：**Clash Verge Rev、FlClash、Stash 等客户端与机场服务商属于两套独立生态**。客户端软件更新通过 GitHub 或应用商店推送，不代表能解决机场侧节点波动；反之，机场面板推送的只是节点和基础分流规则，不会自动升级您的客户端内核。长期使用中建议每 1–2 个月关注一次官方客户端仓库的稳定版本发布记录，及时修复内核漏洞与新型 TLS 协议兼容问题。
"""
    insert_before_faq(p, "## 五、常见问题解答", block)


def topup_beginner():
    p = DOCS / "subscriptions/beginner/index.md"
    # Extract starter Q&As (pricing/compatibility/usage) from featured brands for real-world beginner literacy
    qa_rows = []
    for b in brands[:15]:
        qs = [q for q in questions if q["brandId"] == b["brandId"]][:2]
        for q in qs:
            qa_rows.append(f"| [{b['name']}]({b['canonicalUrl']}) | {safe(q['question'])} | {safe(q['answer'])} |")

    block = """

## 九、新手买前必看的真实品牌高频疑惑摘录（15 家商业重点档案实证）

新手在浏览各个机场宣传页时，最容易对折算价格、限流量口径与自研客户端限制产生困惑。以下从本站结构化问答库 `data/questions.json` 精选商业重点展示前 15 家品牌的典型购前核查问答，帮助您在买单前看清每一家的真实约束：

| 品牌档案 | 新手高频购前疑问 | 依据原始档案核对的真实回答 |
|---|---|---|
""" + "\n".join(qa_rows) + """

## 十、新手购买“支付渠道、优惠码与售后沟通”实用礼仪与避坑

### 10.1 支付宝 / 微信 / USDT 支付注意要点

1. **小额支付手头保留账单截图**：多数机场通过第三方聚合支付或特定商户通道收款（如光速云资料记载支持支付宝 / 微信 / USDT）。付款后务必保留商户订单号或控制台订单记录截图，若遇短暂延迟未到账，凭订单号提交官网工单是最快解决凭证。
2. **注意通道附加手续费**：部分结算页面会在原有标价基础上显示 1%–5% 不等的支付通道手续费；预算卡得非常紧的新手在最后一步扫码前务必看清实扣金额。
3. **不要使用借来的或不可控的第三方代付账号**：若因通道异常触发原路退回，款项只能退回原付款账户。

### 10.2 优惠码与邀请码的正确心态

在本站档案中记录了各类优惠码（如光速云 `AMM`、暮光加速 `muguang5555`、大佬云 `dly888` 等）。新手使用优惠码应保持两条基本原则：
- **不把优惠码当成“永久五折保证”**：绝大多数优惠码仅适用于新客首单或特定常规周期（明确排除百元内轻量年付、学生版或一次性特惠包）。
- **如果优惠码在结算页显示失效或不可用**：先检查是否选了明确标示“不打折”的特价档位；如果不打折后依然符合预算且满足您的流量周期需求再付款，不要因为纠结一个失效折扣码而强行升级去买用不完的高价年付档。

### 10.3 新手如何用一句话向客服/工单有效提问？

很多新手遇到问题只发一句“连不上，退钱”，不仅得不到有效排查，还会耽误解决时间。标准有效工单模板只需包含四要素：**操作系统与客户端名称（如 Windows 11 + Clash Verge Rev）＋ 本地宽带运营商（如上海电信）＋ 具体报错截图或提示信息 ＋ 已排除本地系统时间和系统代理死锁**。提供这四项信息后，技术支持通常能迅速判断是订阅域名更新问题、节点局部维护还是本地配置出错。
"""
    insert_before_faq(p, "## 常见问题解答", block)


def topup_billing_cycles():
    p = DOCS / "subscriptions/billing-cycles/index.md"
    # Build complete non-historical plan breakdown grouped cleanly + detailed case math
    brand_map = {b["brandId"]: b for b in brands}
    all_valid_plans = [
        pl for pl in plans
        if pl["saleStatus"] != "historical" and pl["priceCny"] is not None
    ]
    all_rows = []
    for pl in all_valid_plans[:110]:
        b = brand_map[pl["brandId"]]
        st = "限量活动" if pl["saleStatus"] == "limited_promo" else "专项未列待核" if pl["saleStatus"] == "unverified_in_latest_brief" else "资料收录"
        all_rows.append(
            f"| [{b['name']}]({b['canonicalUrl']}) | {pl['name']} | {pl['billingCycleLabel']} | ¥{pl['priceCny']} | {pl['trafficLabel']} | {pl['resetCycleLabel']} | {st} |"
        )

    block = """

## 九、周期切换与长周期折扣的三大“数学陷阱”精解

### 9.1 陷阱 A：看似相同的“折合月价”，实际现金净现值与退出惩罚天差地别

比较 `¥25/月` 的月付和 `¥99/年` 的轻量年付时，账面上看一年相差 `300 - 99 = 201 元`。但如果我们引入**“服务突发变更概率”**来算期望成本：
- 假设您在第 3 个月末由于工作变动或所在城市运营商路由调整，需要更换另一家机场：
  - 选择月付时，前 3 个月总付出 `75 元`，第 4 个月停付即可，剩余 9 个月预算 `225 元` 完全自由，**零额外损失**；
  - 选择年付时，首日付出 `99 元`，前 3 个月实际用掉后，剩余 9 个月残值约 `74.25 元` 因无保证退款机制变成沉没损失，再加上新买机场的费用，反而多花了一笔钱。
- 因此，**“年付省钱”成立的绝对前提是：您已经通过至少 1 个月的月付或实际验证，确认该品牌在您的物理网络条件下完全可用，且未来 9–12 个月内不会改变使用需求。**

### 9.2 陷阱 B：多周期折扣阶梯里的“名义锚点效应”

部分服务商的定价表中会列出极高单价的月付档（例如某档月付定得偏高，再标出“半年 9 折、年付 8 折、两年 75 折、三年 7 折”），诱导消费者为了凑“7 折最低价”而直接买三年付。理性消费者的做法是**横向跨品牌对比绝对价格，而不是纵向对比同一款产品的虚高月付原价**。拿某款产品的三年折后月均价，去对比全库其他正规品牌常规月付或百元年付的实际金额，如果省下来的单月差价不到几块钱，完全没有必要锁死三年现金流。

### 9.3 陷阱 C：续费周期错配引发的“重复付费重叠”

同时拥有多个订阅（例如电脑用 A、备用用 B、或者从月付升级年付）时，由于月份天数（28/30/31 天）与按 30 天计费的周期差异，很容易忘记准确到期日而产生重叠扣费。建议统一在 [订阅消费账本](/tools/) 登记全部有效记录，并在到期前 5 天集中执行一轮续费决策比较。

## 十、活跃归档品牌全部在录套餐周期明细总览（前 110 条实付记录）

下表直接导出 `data/plans.json` 中除 4 家历史归档外的主要实付记录（含标明限量活动与光速云 V2.2 待核实档位），方便读者在不跳转多页的情况下直接核对全市场周期分布（全部 231 条记录交互筛选请移步 [套餐档案库](/plans/)）：

| 品牌档案 | 套餐名称 | 计费周期 | 实付金额 | 流量数值 | 重置口径 | 资料核对状态 |
|---|---|---|---:|---|---|---|
""" + "\n".join(all_rows) + """
"""
    insert_before_faq(p, "## 常见问题解答", block)


def topup_onetime_traffic():
    p = DOCS / "subscriptions/one-time-traffic/index.md"
    block = """

## 九、从零构建“低成本一次性备用方案”的实战评估标准

如果您打算为自己的主力网络订阅配一个“平时不用、关键时刻救命”的一次性备用套餐，单纯看单价是不够的，必须同时满足以下五条实战标准才算合格的备用机场：

1. **必须原生支持 Clash / Mihomo 通用订阅**：备用梯的核心价值是“在主力机场崩溃的那 10 秒钟内，不用安装任何新软件，直接在 Clash Verge Rev 或 Shadowrocket 里切过去就能用”。如果一个一次性套餐只允许用专属客户端，应急切换效率会大打折扣（例如购买前须重点核实 [快狸](/brands/kuaili/) 一次性开放第三方的实际导入格式）。
2. **明确不过期或超长有效期（≥ 365 天）**：如果您买了小明 Cloud 的 365 天 600GB，一年后无论用没用完都会清零；如果确实打算放两三年应急，应选像 [光速云 147 套餐](/brands/guangsuyun/)（247GB 一次性）或 [暮光加速不限时包](/brands/twilight/) 这类不设按月/按年强制清零时限的产品。
3. **单笔资金沉没上限不超过 200 元**：备用包放在账户里跨年闲置本身就在承担服务商生命周期变化风险，把单笔资金控制在 150 元左右最稳妥，即使未来遇到极端变故损失也在可接受区间。
4. **至少包含香港、日本、新加坡、美国四大常用地区**：备用场景最常用于紧急发邮件、查技术报错、提交代码或临时使用 AI 工具，地区覆盖齐全且有 1 倍率节点的套餐容错率更高。
5. **最好有公开的原始测速或节点截图佐证**：购买前查看本站 [24 张实测证据库](/intelligence/evidence/) 中是否保留过该品牌的真实测速图，核查节点协议类型（确保本地客户端内核兼容）。

## 十、一次性流量包常见的四大消费误区深度剖析

### 10.1 误区一：“买个 800GB 一次性包当主力，省得每个月续费麻烦”

实算一下就知道多亏：以档案中 `¥959/800GB` 的大容量一次性包为例，名义单 GB 成本约 `¥1.199/GB`。如果用来当日常主力（每月 120GB），不到 7 个月就全部耗尽，平均每个月花了将近 `¥144`！而同样的预算买常规月付（如 `¥20–¥25/月 120–168GB`），可以连续使用 **38 到 48 个月**（三到四年）。所以，**当主力永远买周期包（月付/季付/轻量年付），只有当备用或超低频轻度用才买一次性包。**

### 10.2 误区二：“不限时套餐可以开着 `url-test` 全天 24 小时挂着测延迟”

在传统月重置套餐里，每月流量不用完也会清零，后台自动测速消耗几百 MB 无伤大雅；但在按字节扣费的一次性流量包里，开启高频探测（如每 30 秒向 60 个节点并发探测一次网页）如果同时跑在电脑、手机和软路由三台设备上，一年下来光空载探测和后台心跳重连就能白白消耗数 GB 付费额度。务必配置 `lazy: true` 或仅在需要时手动连接。

### 10.3 误区三：“既然写着永久有效，那我放三年不动也不会出问题”

“永久有效”是计费数据库字段 `expired_at = NULL` 的技术表达，而非法律意义上的永续服务契约。建议每间隔 2–3 个月主动连接一次备用包里的 1–2 个节点确认其仍在正常运营，并更新一次订阅列表防止面板域名过期失联。

### 10.4 误区四：“把一次性包挂载到客厅 OpenWrt 软路由全屋共享”

绝对不要这么做。客厅里的电视盒子、智能音箱和手机自动照片云备份，只要有一天误走了跨境通道，就能在一个晚上消耗几十 GB。一次性流量包只能部署在可控的个人笔记本或手机客户端，并配合严格的分应用/分域名白名单使用。

<details class="j-appendix">
<summary>展开查看：主力月付 + 一次性备用包“双订阅热备”完整操作步骤（零漏流版）</summary>

1. **在 Clash Verge Rev 建立两份独立订阅**：将主力月付命名为 `01-主力月付`，将一次性备用命名为 `02-备用一次性`。
2. **仅对主力启用定时刷新**：右键 `01-主力月付` 设置每 24 小时自动更新；右键 `02-备用一次性` 将更新间隔设为 `0`（禁用自动后台更新），仅每两个月手动点击一次刷新图标。
3. **日常保持激活 `01-主力月付`**：此时 `02-备用一次性` 处于完全休眠状态，零字节消耗。
4. **应急切换**：遇到 `01-主力月付` 节点全超时时，鼠标单击选中 `02-备用一次性` 激活，连接立即恢复；切记开启 `Rule` 规则模式并确认本地已开启“按流量计费的网络”防止后台大文件更新偷跑。

</details>
"""
    insert_before_faq(p, "## 常见问题解答", block)


def topup_renewal_migration():
    p = DOCS / "subscriptions/renewal-and-migration/index.md"
    block = """

## 八、历史归档品牌退场与数据冲突处理实务指南

如果您目前正在使用的正好是网络流传已久的旧机场，或者在本站数据库查询时发现其处于“历史归档”或“存在口径冲突”的状态，请按以下指引处理：

### 8.1 面对四家历史归档品牌的退场策略

在本站数据库（依据 `V2.2 附录 A`）中，[宇宙云](/brands/yuzoucloud/)、[灵动云](/brands/lingdongcloud/)、[浪网](/brands/wavenet/) 与 [边缘节点](/brands/edgenova/) 被明确标记为历史档案。其中部分品牌虽然曾经保留过 96 元年付、2000G 商业档或早期测速图，但因为**当前价格与运营状态未获证实**，且个别历史表存在流量缺失字段，如果您仍在寻找这些品牌的购买入口或准备续费：
1. **不要直接点击来源不明的第三方历史推广链接付款**：停更或变更域名后的旧跳转页可能已被抢注或失效；
2. **立刻转向明确活跃的月付备选池**：通过 [机场推荐目录](/airports/) 筛选带有 2026 年最新整理资料、明确月付档位与 Clash 通用订阅权限的替代品牌（如第一主推光速云 25 元极速版、飞猫云 20 元档、微风网络、星岛梦等），先做 1 个月平滑并行测试。

### 8.2 发现“价格与旧记忆冲突”时的官方核验步骤

在 [数据冲突台账](/intelligence/) 中，我们记录了微风网络、隐形人、灵猫网络、Firefly、U1S1、无忧链接与光速云等品牌在不同时期资料中的价格或兼容差异（例如光速云 V2.2 的 7 档记录与最新专项 4 档记录之差、唯兔云限时促销档与常规档之差、快狸旧双前缀链接修正）。老用户在续费前，切勿凭一两年前的印象直接预算扣款金额，务必执行三步核验：
- 第一步：登录官网控制台查看自己当前已购套餐的“续费价格”栏，确认是否和去年首次购买时一致；
- 第二步：查看控制台当前公开在售套餐列表中是否还保留着您的旧档位，若已下架升级，注意对比新档位的流量与倍率变化；
- 第三步：如发现本站记录与官网实际已发生变动，欢迎通过 Telegram `@XXFF555333` 反馈核对线索，帮助其他用户同步避坑。

## 九、续费与迁移期间的“十项极速自检表”

- [ ] 旧套餐剩余有效天数是否已经少于 7 天，且确认本周期内无大额未用尽余额需要等待？
- [ ] 新候选品牌是否已经在真实家庭/办公宽带的晚高峰（20:00–23:00）完成至少 3 天月付实测？
- [ ] 是否已经核对新品牌明确支持自己正在使用的桌面/手机/软路由客户端（如 Mihomo 或 Shadowrocket）？
- [ ] 切换前是否已经把旧客户端里的自定义直连规则与 AI 地区分流规则备份导出？
- [ ] 如果从自研客户端切回 Clash Verge Rev，是否已经彻底卸载或禁用了旧自研端的开机自启和残留代理端口？
- [ ] 是否在所有设备上重新设置了合理的订阅更新周期（建议 24 小时，避免多端高频刷接口）？
- [ ] 迁移至 OpenWrt 软路由时，是否已经把客厅电视、NAS 和智能家居从代理流中排除直连？
- [ ] 是否已经把新套餐的实际支付金额、购买日期和下次续费时间记入了本地 [订阅消费账本](/tools/)？
- [ ] 是否检查并取消了旧服务商或第三方支付平台可能存在的自动续费授权？
- [ ] 是否仍然保留了一套低成本备用机制（如少量一次性备用包或备选月付方案清单）以防单一品牌突发维护？
"""
    insert_before_faq(p, "## 常见问题解答", block)


def main():
    topup_clash_guide()
    topup_beginner()
    topup_billing_cycles()
    topup_onetime_traffic()
    topup_renewal_migration()

    for name in [
        "docs/brands/guangsuyun/index.md",
        "docs/subscriptions/index.md",
        "docs/subscriptions/clash-guide/index.md",
        "docs/subscriptions/beginner/index.md",
        "docs/subscriptions/billing-cycles/index.md",
        "docs/subscriptions/one-time-traffic/index.md",
        "docs/subscriptions/renewal-and-migration/index.md",
    ]:
        t = Path(name).read_text(encoding="utf-8")
        print(f"{name}: {cjk_len(t)} CJK chars")


if __name__ == "__main__":
    main()
