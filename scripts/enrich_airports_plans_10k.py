#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enrich Airports (5 pages), Plans (1 page), and one-time-traffic to >= 10,300 pure CJK chars
using genuine brand/plan/question/performance/evidence records from data/*.json.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
plans = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
facts = json.loads((DATA / "facts.json").read_text(encoding="utf-8"))
questions = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))
clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
evidence = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
perf_records = json.loads((DATA / "performance-records.json").read_text(encoding="utf-8"))


def safe(s):
    return (s or "").replace("**", "").replace("|", "｜").strip()


def cjk_len(md_text):
    body = md_text.split("---", 2)[2] if md_text.startswith("---") else md_text
    body = re.sub(r"```[\s\S]*?```", "", body)
    return len(re.findall(r"[\u4e00-\u9fff]", body))


def insert_before_faq(path: Path, block: str):
    txt = path.read_text(encoding="utf-8")
    marker = "## 常见问题解答"
    if marker in txt and block[:35].strip() not in txt:
        txt = txt.replace(marker, block + "\n\n" + marker)
        path.write_text(txt, encoding="utf-8")


def enrich_onetime():
    p = DOCS / "subscriptions/one-time-traffic/index.md"
    insert_before_faq(
        p,
        """
### 17.1 一次性流量包选购后常见的三类账户维护检查

第一，检查购买完成后的后台到期字段显示：如果界面出现了“365 天后重置或到期”字样，说明它属于带时间截止线的年度总量包（例如小明 Cloud 的 365 天总量口径），而不是真正无期限的不限时流量；如果到期时间栏明确显示“长期有效 / 不过期”（例如光速云致敬斯诺克147永久套餐的后台口径），才属于真正仅按总额消耗的不限时包。第二，建立跨设备消费节制意识：一次性流量包虽然不限制您同时在电脑和手机上登录，但每次打开高清流媒体或系统自动同步相册都在直接扣减有限的总池子，建议只把最核心的工作浏览器、科研检索和应急通讯软件放进代理分流名单，其他高耗流应用一律绕过。第三，每使用满 50GB 做一次消耗复盘：把已用流量和过去两个月的天数相除，动态更新您的预计耗尽日期，一旦发现消耗速率快于预期，及时评估下阶段是否要改回更具单价优势的常规月付或百元轻量年付，避免长期用单 GB 五毛以上的一次性包硬抗主力消费。
""",
    )


def enrich_airports_hub():
    p = DOCS / "airports/index.md"
    dossier_lines = ["\n## 六、34 家机场品牌逐一核心定位与适用边界详览（按展示序）\n"]
    dossier_lines.append(
        "为了方便读者无需连续点开 34 个详情页也能快速掌握每家品牌的“核心定位、适合人群、不宜直接下单情形与特色标签”，以下直接同步自 `data/brands.json` 逐品牌整理：\n"
    )
    for b in brands:
        intro = safe(" ".join(b.get("answerFirst", [])))
        rec = safe(b.get("recommendedReaders") or "待结合实际需求核对")
        not_rec = safe(b.get("notRecommended") or "缺少关键实测或当前在售未确认时保持谨慎")
        dossier_lines.append(f"### #{b['displayOrder']:02d} {b['name']}（{b['roleLabel']}）")
        dossier_lines.append("")
        dossier_lines.append(f"- **资料概述**：{intro}")
        dossier_lines.append(f"- **适合比较对象**：{rec}；**不宜盲目下单**：{not_rec}。")
        dossier_lines.append(f"- **档案入口与核对**：前往 [{b['name']}独立档案与价格明细]({b['canonicalUrl']})")
        dossier_lines.append("")

    insert_before_faq(p, "\n".join(dossier_lines))


def enrich_clash_compatible():
    p = DOCS / "airports/clash-compatible/index.md"
    clash_brands = [
        b for b in brands
        if b["supportsClash"] in (True, "conditional") and b["operationalStatus"] != "historical"
    ]
    rows = []
    for b in clash_brands:
        b_qs = [q for q in questions if q["brandId"] == b["brandId"]]
        compat_qa = next((q for q in b_qs if any(k in q["question"] for k in ["Clash", "客户端", "订阅", "Shadowrocket", "协议"])), b_qs[0] if b_qs else None)
        qa_str = f"**{safe(compat_qa['question'])}** {safe(compat_qa['answer'])}" if compat_qa else safe(b["clientSummary"])
        rows.append(f"### #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']})｜Clash 兼容核对笔记\n\n- **协议与客户端事实**：{safe(b['clientSummary'])}；资料线路/协议：{', '.join(b['routeTypes'] + b['protocols']) or '见档案'}。\n- **适用与限制判断**：{safe(b['limitsSummary'] or '需核对官网最新订阅输出格式与套餐限制')}。\n- **档案兼容问答摘录**：{qa_str}\n")

    client_matrix = [
        "\n## 七、主流 Clash/Mihomo 与通用客户端能力对比参考（28 款收录中核心代表）\n",
        "| 客户端 | 支持平台 | 底层核心 | Clash YAML 兼容度 | 安装与配置要点 |",
        "|---|---|---|---|---|",
    ]
    for c in clients[:18]:
        cores = " / ".join(c["cores"]) if c["cores"] else "见官方说明"
        yaml_ok = "原生 Clash/Mihomo YAML" if any(k in (c["name"] + " " + cores).lower() for k in ["clash", "mihomo", "stash", "flclash"]) else "多协议/需对照导入格式"
        client_matrix.append(
            f"| [{c['name']}]({c['canonicalUrl']}) | {c['platformsRaw']} | {cores} | {yaml_ok} | {safe(c['facts'])[:55]}… |"
        )

    block = "\n## 六、支持及有条件支持 Clash 订阅的品牌逐一核对笔记\n\n" + "\n".join(rows) + "\n".join(client_matrix)
    insert_before_faq(p, block)


def enrich_budget_annual():
    p = DOCS / "airports/budget-annual/index.md"
    low_brands = [
        b for b in brands
        if b["operationalStatus"] != "historical"
        and (
            (b["minAnnualCny"] is not None and b["minAnnualCny"] <= 140)
            or b["planCount"] == 0
        )
    ]
    notes = ["\n## 五、低预算年付与折算参考品牌逐一消费核查（共 " + str(len(low_brands)) + " 家）\n"]
    notes.append("下述逐品牌分析涵盖所有百元级年付详表品牌以及仅提供约 5.6 元–14 元/月年付折算口径的品牌，重点揭示各自真实成本算法与未披露项：\n")
    for b in low_brands:
        b_qs = [q for q in questions if q["brandId"] == b["brandId"]][:2]
        qa_txt = "；".join([f"{safe(q['question'])}→{safe(q['answer'])}" for q in b_qs])
        notes.append(f"### #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']})")
        notes.append("")
        notes.append(f"- **基础价格口径**：{safe(b['basicData'] or b['plansSummary'])}")
        notes.append(f"- **关键限制与对比线索**：{safe(b['limitsSummary'] or '需官网核实实时总额与优惠条件')}；可横向参考：{safe(b.get('compareTargetsRaw') or '同价位低预算档')}。")
        if qa_txt:
            notes.append(f"- **档案重点答疑**：{qa_txt}")
        notes.append("")

    notes.append("""
## 六、百元年付“60GB–100GB/月”在不同真实月用量下的真实单价换算表

买年付不能只看名义“全年 720GB 或 828GB”。因为未用完不结转，真实每 GB 成本完全取决于您自己每月到底用多少 GB。以下以 ¥84/年（60GB月）、¥99/年（69GB月）、¥109/年（70GB月）与 ¥137/年（100GB月）四档详表样本为例，演示不同月用量下的真实消费单价：

| 您的真实月均耗流 | ¥84/年 (60GB月) 真实单价 | ¥99/年 (69GB月) 真实单价 | ¥109/年 (70GB月) 真实单价 | ¥137/年 (100GB月) 真实单价 | 消费结论 |
|---|---:|---:|---:|---:|---|
| **15 GB/月（全年180GB）** | ¥0.467/GB | ¥0.550/GB | ¥0.606/GB | ¥0.761/GB | 均产生大量闲置；应同步对照 147 元 247GB 一次性包跨年表现 |
| **35 GB/月（全年420GB）** | ¥0.200/GB | ¥0.236/GB | ¥0.260/GB | ¥0.326/GB | **84–99 元档甜蜜区间**，兼顾冗余与低现金总额 |
| **55 GB/月（全年660GB）** | ¥0.127/GB | ¥0.150/GB | ¥0.165/GB | ¥0.208/GB | 接近上限，必须做好 Clash 国内直连防止超额 |
| **85 GB/月（全年1020GB）** | 爆流量（超额） | 爆流量（超额） | 爆流量（超额） | **¥0.134/GB** | 只有 ¥137/100GB 月能覆盖，或需直接改买 ¥20–¥25 主力月付 |
""")
    insert_before_faq(p, "\n".join(notes))


def enrich_iplc_iepl():
    p = DOCS / "airports/iplc-iepl/index.md"
    # Add full 14-brand historical text records + 16+3+5 screenshot observation inventory
    perf_full = ["\n## 五、全部历史文字测速档案五地区明细对照（非本站实测）\n"]
    perf_full.append("原始 V2.2 档案中共包含 " + str(len(perf_records)) + " 份带有 2026-10-19 非晚高峰文字标注的地区测速表格。为防止断章取义，以下完整保留其香港、台湾、新加坡、日本、美国五区原始文本数值（重申：无原图、非本站实测、不作性能排序）：\n")
    perf_full.append("| 品牌 | 观察日期 | 香港 | 台湾 | 新加坡 | 日本 | 美国 |")
    perf_full.append("|---|---|---|---|---|---|---|")
    for pr in perf_records:
        b = next((x for x in brands if x["brandId"] == pr["brandId"]), None)
        if not b:
            continue
        rmap = {r["region"]: f"{r['latencyMs']}ms/{r['downloadMbps']}M" for r in pr["rows"]}
        perf_full.append(
            f"| [{b['name']}]({b['canonicalUrl']}) | {pr['observedDate']} | {rmap.get('香港', '—')} | {rmap.get('台湾', '—')} | {rmap.get('新加坡', '—')} | {rmap.get('日本', '—')} | {rmap.get('美国', '—')} |"
        )

    ev_rows = ["\n## 六、24 张原始测速与解锁截图技术参数台账\n"]
    ev_rows.append("对线路与吞吐有严格考据要求的读者，可对照下表查看本站全部 24 张截图原件所记录的测试时间、显示协议、测试工具后端与已知异常局限：\n")
    ev_rows.append("| 品牌 | 证据类型 | 记录测试时间 | 图内显示协议 | 测试后端与工具参数 | 核心观测边界 |")
    ev_rows.append("|---|---|---|---|---|---|")
    for ev in evidence:
        t_str = ev.get("testedAt") or ev.get("displayDate")
        note = safe(ev.get("note") or ev.get("reviewNote") or "单日快照，含正常与异常波动节点")
        ev_rows.append(
            f"| {ev['brandName']} | {ev['type']} | {t_str} | {ev['protocolDisplayed']} | {safe(ev['toolFamily'])[:42]} | {note[:54]} |"
        )

    insert_before_faq(p, "\n".join(perf_full) + "\n" + "\n".join(ev_rows))


def enrich_compare():
    p = DOCS / "airports/compare/index.md"
    # Add 6 structured peer-group deep essays + brand-by-brand comparison clues
    essays = ["""
## 五、六大典型横向对比场景深度拆解

### 5.1 对比组一：光速云 vs 暮光加速 vs 星岛梦 vs Roxi（重点展示梯队综合对照）

这四家构成了本站头部比较中最常见的“多周期跨度样本”：
- **套餐跨度对比**：[光速云](/brands/guangsuyun/) 最新专项资料明确列出 4 档（¥25 月付 168GB、¥680 定制 500GB、¥99 年付 69GB/月、¥147 一次性 247GB，另有 V2.2 另载 3 档待核实）；[暮光加速](/brands/twilight/) 拥有 9 档完整表格（¥20–¥180 月付、¥600 定制、¥109 年付 70GB/月以及 ¥219/¥529/¥959 三档不限时包）；[星岛梦](/brands/xingdaomeng/) 提供 9 档全 1 倍率与多设备支持；[Roxi](/brands/roxi/) 则呈现 VIP/SVIP 体系并保留免费体验与 `leon` 邀请码线索（年付原价及日限额待核）。
- **证据完整度对比**：光速云与星岛梦均具备 2026-08-11 原始测速图（光速云另附 5 张 MiaoKo 三网及解锁截图），而暮光加速与 Roxi 当前无原始测速截图存档，仅保留资料描述与文字测速线索。
- **兼容性对比**：光速云与星岛梦资料明确写入第三方通用订阅支持；暮光加速未单独写明 Clash 订阅详情；Roxi 兼容性待核验。

### 5.2 对比组二：极连云（18元/100GB）vs 光年梯（18元/110GB）（同价位精准直面对比）

两家均为 18 元入门档位的代表样本，核心差异极度聚焦：
- **流量与协议差异**：[极连云](/brands/jilianyun/) 标注 `18 元/月 100GB`、IEPL 专线及 AI 工具使用场景；[光年梯](/brands/guangnianti/) 标注 `18 元/月 110GB`、IEPL 专线且明确写出 `VLESS` 协议。两者均标注支持自研与第三方客户端，且均存有 2026-08-11 测速图（Shadowsocks 显示）。
- **共同限制**：两者在当前数据库中均未提供多周期完整表格，因此均不可反推季度或年付折扣，适合先核实官方当前注册页在售详情后再做首月比选。

### 5.3 对比组三：飞猫云 vs 微风网络 vs 二猫云（兼有月付与百元左右年付的详表池）

对于想“先月付试错、满意转年付”的理性买家，这三家提供了完整的阶梯价格依据：
- **[飞猫云](/brands/flycat/)**：¥20/月 128GB 起步，同时提供 ¥84/年（60GB/月）的学生版低预算过渡路径，兼有专属客户端与通用订阅，并含 2026-08-11 测速图。
- **[微风网络](/brands/breezenet/)**：详细表给出 ¥27/月 200GB 与 ¥137/年 清风年付（100GB/月），单月与年付给的流量上限在百元档中相对充沛，并附 2026-07-19 MiaoKo 测速原图（图内如实保留台湾02为 0.00B 异常记录）。
- **[二猫云](/brands/ermaoyun/)**：¥20/月 130GB 与 ¥89/年 组合，兼顾定制客户端，含 2026-08-11 测速图，适合作为同档位候选池比对。

### 5.4 对比组四：一翻云 vs 可信云 vs 速界 vs 闪跃（20–25元/150GB 区间）

这一组在月付 150GB 流量段形成直接竞争：
- **[一翻云](/brands/yifanyun/)**：¥20/月 150GB，资料记载支持三种协议与多档流量；
- **[可信云](/brands/kexinyun/)**：¥25/月 150GB，支持第三方客户端，但需注意其测速图底部未印完整日期（由批次推记 2026-08-11 待复核）；
- **[速界](/brands/speedworld/)**：¥25/月 150GB，明确标注 IEPL/VLESS 并强调 AI 工具场景，同时也诚实注明 AI 可用性受风控限制；
- **[闪跃](/brands/flashleap/)**：¥24/月 150GB 并衔接 ¥96/年 年付及活动规则。

### 5.5 对比组五：大佬云、闪电鼠、云界线、榴莲云、环球梯（五家高度同质化低价年付池）

如前所述，这五家均记录了“年付约 5.6 元/月 60GB/月”以及“季付及以上 7 折”，且均缺乏完整多档价格表与实测截图。横向对照时**不能仅凭档案文字分出优劣**，必须以各自官网真实结算页面、支持支付方式与客服响应作为最终鉴别点。

### 5.6 对比组六：在用主力与四家历史归档的替代对照原则

当您原本使用的品牌落入宇宙云、灵动云、浪网或边缘节点这四家历史归档时，替代品筛选应当优先从 **同时具备详表 + 2026 测速原图 + 明确 Clash 支持** 的第一/二对照池里挑选月付，绝不要从一个无详表品牌盲跳进另一个无详表品牌。
"""]
    # Also add full 34-brand comparison clues table
    clue_rows = ["\n## 六、全库 34 家品牌独立信息增量与对比线索全览\n", "| 品牌档案 | 核心信息增量与对比定位 | 档案独立论点 |", "|---|---|---|"]
    for b in brands:
        clue_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {safe(b.get('infoDelta') or b['basicData'])} | {safe(b.get('thesis') or '见详情页')} |"
        )

    insert_before_faq(p, "\n".join(essays) + "\n" + "\n".join(clue_rows))


def enrich_plans_hub():
    p = DOCS / "plans/index.md"
    # Add comprehensive Appendix A conflict audit table + price/traffic tier distribution analysis across all 231 rows
    conflict_section = """
## 五、231 条套餐库的数据冲突治理与异常记录清单（依据 V2.2 附录 A）

为了确保您在对比全站套餐价格时不被历史脏数据或同牌异名版本误导，以下列出数据库构建过程中识别并保留追溯的全部 **九项典型套餐价格/周期冲突处理规则**：

| 涉及品牌 | 原始冲突或异常现象 | 本数据库最终采信与隔离规则 | 消费者避坑提示 |
|---|---|---|---|
| **[光速云](/brands/guangsuyun/)** | 最新专项资料列出 4 档套餐，而 V2.2 综合清单保存 7 档记录 | 专项 4 档为固定主推展示；流光版(¥34)、量子版(¥68)、无界版(¥138)标为“专项未列待核” | 购买这 3 档中大流量月付前务必登录官网确认当前在售列表 |
| **[快狸](/brands/kuaili/)** | 第三方订阅限一次性套餐；年付 30GB 行未给出重置周期 | 重置周期保持 `unknown`（未知），绝不自动推定为每月 30GB | 如需导入 Clash Verge Rev，务必核实快狸是否仅限一次性包 |
| **[微风网络](/brands/breezenet/)** | 详细价格表（137元/年 100GB月、27元/月 200GB）与旧摘要不一致 | 优先采信最新详细价格表数值，旧摘要留档供内部溯源 | 对比百元年付时请按 ¥137/年（折合 ¥11.42/月）核算 |
| **[隐形人](/brands/invisible/)** | 详细月付 24元/144GB 与旧版 100GB 摘要存在差异 | 以详细价格表 24元/144GB 为准；两个候选优惠码一并保留待核 | 偏重自研客户端，Clash 用户下单前确认导入规则 |
| **[唯兔云](/brands/weitu/)** | 常规 19.9 元档与节假日 14.9 元 / 79.90 元限量款并存 | 限量与节日款在 `data/plans.json` 标记为 `limited_promo` | 不可把节假日限量促销款作为全年常规续费比价基准 |
| **[小明 Cloud](/brands/xiaoming-cloud/)** | 365 天 600GB 与 2000GB 易被误看成每月 600GB | `resetCycle` 统一强制标定为 `one_time_total`（全年固定总量） | 适合波动型跨季消费，但注意 365 天到期日后剩余清零 |
| **[U1S1](/brands/u1s1/)** | 旧版摘要含 1000GB 一次性档，但详细价格表仅列 500GB 与 1500GB | 旧 1000GB 不纳入在售列表，以详表 500GB / 1500GB 为准 | 大流量用户建议以官网现行详表及 2026-08-11 测速图为参考 |
| **[Firefly](/brands/firefly/)** & **[灵猫网络](/brands/civetnet/)** | Firefly 括号“按月购买”与 96 元年付冲突；灵猫旧 19 元与详表 25 元冲突 | Firefly 按实际 96 元年付处理并留存历史多周期；灵猫以 25 元/150GB 详表为准 | 切忌沿用搜索引擎里过期的旧文章报价做当下预算 |
| **[灵动云](/brands/lingdongcloud/)** & **[浪网](/brands/wavenet/)** | 个别原始表格行缺失流量数值（或列数不齐）且均属历史档案 | 缺失流量严格置空 `null`（不填 0），两品牌全部标记为 `historical` | 历史档案默认从推荐筛选器剔除，不做现行消费推荐 |

## 六、全库套餐价格段与流量档位消费分布画像

将全库活跃归档品牌（排除 4 家历史品牌）的明确价格行按消费结构归类，可以帮助您迅速看清当前市场供给集中在哪些价位段：

1. **百元内轻度年付段（¥84–¥99/年）**：共有 8 个活跃品牌在此区间提供明确详表，月重置流量集中在 `60GB–69GB/月`，折合月均约 `¥7.00–¥8.25/月`，名义单 GB 成本约 `¥0.117–¥0.124/GB`。适合用量稳定且不折腾高频流媒体的轻度刚需人群。
2. **20 元级主力月付试水段（¥15–¥27/月）**：全库供给最丰富的核心段，月重置流量普遍在 `100GB–200GB/月` 之间（如暮光 120GB、飞猫 128GB、一翻云/可信云/速界 150GB、光速云 168GB、微风 200GB），名义单 GB 成本落在 `¥0.135–¥0.167/GB`，兼顾低试错资金风险与充沛月流量。
3. **40–180 元级中高流量月付段（240GB–1500GB/月）**：覆盖团队小规模办公、高频 4K 流媒体与家庭多设备路由器挂载场景。选购这一区间务必检查节点倍率与设备并发风控，避免大流量买来却只因多 IP 并发受限。
4. **147–959 元一次性不限时流量包段（150GB–800GB 总量）**：名义单 GB 成本普遍在 `¥0.595–¥1.46/GB` 之间，核心卖点是“无按月清零限制”，专为备用双保险与极低频跨季用户设计。
5. **600–680 元级企业定制独享段（如光速云定制版、暮光定制节点）**：提供专属原生 IP、独立带宽与一对一按需部署，适合跨境电商、社媒矩阵合规场景，个人消费者不必涉足。
"""
    insert_before_faq(p, conflict_section)


def main():
    enrich_onetime()
    enrich_airports_hub()
    enrich_clash_compatible()
    enrich_budget_annual()
    enrich_iplc_iepl()
    enrich_compare()
    enrich_plans_hub()

    for name in [
        "docs/subscriptions/one-time-traffic/index.md",
        "docs/subscriptions/renewal-and-migration/index.md",
        "docs/airports/index.md",
        "docs/airports/clash-compatible/index.md",
        "docs/airports/budget-annual/index.md",
        "docs/airports/iplc-iepl/index.md",
        "docs/airports/compare/index.md",
        "docs/plans/index.md",
    ]:
        print(f"{name}: {cjk_len(Path(name).read_text(encoding='utf-8'))} CJK chars")


if __name__ == "__main__":
    main()
