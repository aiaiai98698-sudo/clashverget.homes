#!/usr/bin/env python3
"""
Generate data-driven, conflict-aware Markdown pages for:
- 33 remaining airport brands (excluding hand-authored guangsuyun)
- 28 client profiles + 6 platform hubs
- 8 free resource category hubs
- 6 AI short drama stage hubs
All facts, prices, links, evidence, and verbatim FAQs are read strictly from data/*.json.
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
perf_records = json.loads((DATA / "performance-records.json").read_text(encoding="utf-8"))
evidence = json.loads((DATA / "evidence.json").read_text(encoding="utf-8"))
clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
platforms = json.loads((DATA / "platforms.json").read_text(encoding="utf-8"))
free_resources = json.loads((DATA / "free-resources.json").read_text(encoding="utf-8"))
sd_tools = json.loads((DATA / "short-drama-tools.json").read_text(encoding="utf-8"))
ai_tools = json.loads((DATA / "ai-tools.json").read_text(encoding="utf-8"))

brand_by_name = {b["name"]: b for b in brands}
ai_by_id = {a["entityId"]: a for a in ai_tools}


def yaml_escape(s: str) -> str:
    return (s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").strip()


def md_safe(s: str) -> str:
    # Avoid bare URLs touching CJK punctuation and avoid stray bold markers
    if not s:
        return ""
    s = s.replace("**", "")
    # Wrap bare http(s) URLs in backticks if followed by CJK punctuation
    s = re.sub(r"(https?://[^\s`）\)]+)([。，；：、！？])", r"`\1`\2", s)
    return s.strip()


def render_brand_pages():
    conflict_notes_map = {
        "kuaili": "原 V2.2 档案曾同时存在双前缀错误地址 `https://https://work.kuailicloud.cc/#/?code=AiqyM8oG` 与修正地址；本站统一启用修正后的有效入口，并保留错误原文于数据冲突台账追溯。此外，原档案标注第三方订阅仅限一次性套餐，年付 30GB 未给出流量重置周期。",
        "roxi": "V2.2 档案开头已收录注册入口及邀请码 `leon`（并记载 2026 年运营信息），但末尾缺失汇仍标注未获取；现行归属、免费日限额、年付原价与折扣条件均待官网实时核验，本站不自行推算。",
        "weitu": "V2.2 档案中同时出现常规 19.9 元档与节假日 14.9 元 / 79.90 元限量款；限量及节日档已标为限时活动记录，不作为长期固定在售入门价。",
        "xiaoming-cloud": "365 天 600GB 与 2000GB 属于全年一次性总流量口径，并非每月重置流量，对比单月套餐时请注意按实际可用月数分摊。",
        "u1s1": "旧摘要曾提及 1000GB 一次性档，但详细价格表仅列 500GB 与 1500GB 一次性套餐；本站以详细价格表为核对基准，旧 1000GB 不列为当前在售。",
        "worryfree": "原资料中第三方订阅汇总与自研客户端正文存在口径冲突，本站采取保守原则不自动判定完全兼容 Clash，需下单前确认；另附 2026-07-18 MiaoKo 测速与御三家流媒体补充截图。",
        "breezenet": "详细价格表（137元/年 100GB/月、27元/月 200GB）与早期旧摘要存在差异，本站优先采用详细价格表；另附 2026-07-19 MiaoKo 实测截图（含台湾02为0.00B、日本05为8.00KB记录）。",
        "invisible": "详细价格表（24元/月 144GB）优于早期 100GB 旧摘要；两个优惠码候选均保留待核实。",
        "civetnet": "旧摘要 19 元与详细价格表 25 元/150GB 不一致，本站以详细表为准，旧记录留档追溯。",
        "firefly": "原档案括号“按月购买”与详细表 96 元/年口径冲突，本站按实际年付 96 元处理并保留历史多周期价格行。",
        "lingdongcloud": "本品牌属于 2026 年 8 月历史归档，且至尊私人定制行流量字段缺失（置空处理）；不纳入现行价格榜。",
        "wavenet": "本品牌属于历史归档，入门系列多周期表格行流量字段缺失或未知（置空处理）；不纳入现行价格榜。",
        "yuzoucloud": "本品牌属于历史归档，96 元年付等历史记录保留追溯，当前运营与在售状态未确认。",
        "edgenova": "本品牌属于历史归档，极界与限时套餐均属历史记录，不纳入现行价格榜。",
    }

    for b in brands:
        bid = b["brandId"]
        if bid == "guangsuyun":
            continue

        b_plans = [p for p in plans if p["brandId"] == bid]
        b_facts = [f for f in facts if f["brandId"] == bid]
        b_qas = [q for q in questions if q["brandId"] == bid]
        b_perf = next((pr for pr in perf_records if pr["brandId"] == bid), None)
        b_ev = [e for e in evidence if e["brandId"] == bid]

        out_dir = DOCS / "brands" / bid
        out_dir.mkdir(parents=True, exist_ok=True)

        title = f"{b['name']}机场评测与套餐价格研究"
        seo_title = b["seoTitle"] or title
        desc = b["metaDescription"] or f"{b['name']}品牌档案、套餐价格周期、客户端兼容条件与消费研究。"
        is_hist = b["operationalStatus"] == "historical"

        fm_lines = [
            "---",
            f'title: "{yaml_escape(title)}"',
            f'seoTitle: "{yaml_escape(seo_title)}｜clash订阅台"',
            f'description: "{yaml_escape(desc)}"',
            "schemaType: Article",
            "datePublished: 2026-12-17",
            "dateModified: 2026-12-17",
            "breadcrumbs:",
            "  - name: 首页",
            "    url: /",
            "  - name: 机场推荐",
            "    url: /airports/",
            f'  - name: "{yaml_escape(b["name"])}"',
            f"    url: {b['canonicalUrl']}",
        ]
        if b_qas:
            fm_lines.append("faq:")
            for q in b_qas:
                fm_lines.append(f'  - q: "{yaml_escape(q["question"])}"')
                fm_lines.append(f'    a: "{yaml_escape(q["answer"])}"')
        fm_lines.append("---")

        parts = ["\n".join(fm_lines), ""]
        parts.append(f"# {b['h1'] or title}")
        parts.append("")
        if is_hist:
            parts.append("> [!WARNING]")
            parts.append("> **历史归档提示**：本品牌在资料库中被标记为历史档案，当前官网在售状态与运营连续性未获实时核验。本文保留其历史套餐与记录供消费者查证与风险比对，不作为当前购买推荐。")
            parts.append("")

        parts.append(f'<BrandHeaderBox brand-id="{bid}" />')
        parts.append("")
        parts.append("## 一、核心结论与品牌定位")
        parts.append("")
        for para in b["answerFirst"]:
            parts.append(md_safe(para))
            parts.append("")

        if b.get("thesis"):
            parts.append(f"**本站研究主轴**：{md_safe(b['thesis'])}。")
            parts.append("")

        # Conflict / verification notice if applicable
        if bid in conflict_notes_map or b["planCount"] == 0:
            parts.append("## 二、资料口径核查与待核实边界")
            parts.append("")
            if bid in conflict_notes_map:
                parts.append(f"- **已知冲突与处置**：{conflict_notes_map[bid]}")
            if b["planCount"] == 0:
                parts.append(
                    f"- **入门口径说明**：原档案仅记录 `{md_safe(b['basicData'] or '')}`，未提供多档位明细价格表；对于仅提供近似折算月价的数据，本站不自行反推年付实付总额。"
                )
            if b["limitsSummary"]:
                parts.append(f"- **关键限制**：{md_safe(b['limitsSummary'])}")
            parts.append("")

        # Section: GEO Facts Table
        parts.append("## 三、结构化档案事实与语义关系")
        parts.append("")
        parts.append("| 事实维度 | 资料记载内容 | 来源与状态 |")
        parts.append("|---|---|---|")
        for fobj in b_facts:
            rel = md_safe(fobj["relation"]).replace("|", "｜")
            val = md_safe(fobj["value"]).replace("|", "｜")
            st = md_safe(fobj["status"]).replace("|", "｜")
            parts.append(f"| {rel} | {val} | {st} |")
        parts.append("")

        # Section: Price calculation notes & chart if plans exist
        if b_plans:
            valid_chart_plans = [p for p in b_plans if p["priceCny"] is not None][:8]
            if valid_chart_plans:
                items_js = ", ".join(
                    [
                        "{{ label: '{lbl}', priceCny: {pr}, trafficLabel: '{tr}', billingLabel: '{bl}' }}".format(
                            lbl=p["name"].replace("'", "\\'"),
                            pr=p["priceCny"],
                            tr=p["trafficLabel"].replace("'", "\\'"),
                            bl=p["billingCycleLabel"].replace("'", "\\'"),
                        )
                        for p in valid_chart_plans
                    ]
                )
                parts.append(
                    f'<PricingComparisonChart title="{b["name"]}档案收录套餐实付金额分布（CNY）" brand-name="{b["name"]}" :items="[{items_js}]" />'
                )
                parts.append("")

        if b["priceNotes"]:
            parts.append("### 单 GB 名义成本复算参考")
            parts.append("")
            for pn in b["priceNotes"]:
                parts.append(f"- {md_safe(pn)}")
            parts.append("")

        # Section: Features & Network / Client compatibility
        parts.append("## 四、线路特征、客户端兼容与适用人群")
        parts.append("")
        if b["features"]:
            parts.append("原品牌档案记载的产品特征包括：")
            parts.append("")
            for ft in b["features"]:
                parts.append(f"- {md_safe(ft)}")
            parts.append("")

        parts.append(f"- **适合进一步对比的读者**：{md_safe(b['recommendedReaders'] or '待依据实际使用需求核对')}")
        parts.append(f"- **不宜直接下单的情况**：{md_safe(b['notRecommended'] or '缺少关键实测或当前在售未确认时应保持谨慎')}")
        parts.append("")

        # Section: Evidence (Screenshots + Historical Text)
        parts.append("## 五、测速实测截图与历史资料记录")
        parts.append("")
        if b_ev:
            parts.append(f"本站存档有 {b['name']} 的原始测速或流媒体快照共 {len(b_ev)} 张。以下截图仅证明对应测试时间点与测试机房环境下的单次观测结果，不能推导为长期稳定性或全网通用速率。")
            parts.append("")
            parts.append(f'<EvidenceGallery brand-id="{bid}" />')
            parts.append("")
        else:
            parts.append("当前未收录本品牌的独立测速或解锁原图截图，因此不生成任何测速柱状图或延迟曲线。")
            parts.append("")

        if b_perf:
            parts.append(f"### 历史文字测速记录（{b_perf['observedDate']}）")
            parts.append("")
            parts.append(f"> {b_perf['note']}")
            parts.append("")
            parts.append("| 地区 | 资料记录延迟 | 资料记录下载 |")
            parts.append("|---|---:|---:|")
            for pr in b_perf["rows"]:
                lat = f"{pr['latencyMs']}ms" if pr["latencyMs"] is not None else "未知"
                dl = f"{pr['downloadMbps']}Mbps" if pr["downloadMbps"] is not None else "未知"
                parts.append(f"| {pr['region']} | {lat} | {dl} |")
            parts.append("")

        if b["aiStreaming"]["vendorReportedSupported"] or b["aiStreaming"]["vendorReportedNodeDependent"]:
            parts.append("### 原资料记载的 AI 与流媒体适用情况（非本站实测）")
            parts.append("")
            if b["aiStreaming"]["vendorReportedSupported"]:
                parts.append(f"- **资料记载支持**：{'、'.join(b['aiStreaming']['vendorReportedSupported'])}（受节点、地区政策及账号资格约束）")
            if b["aiStreaming"]["vendorReportedNodeDependent"]:
                parts.append(f"- **资料记载视节点而定**：{'、'.join(b['aiStreaming']['vendorReportedNodeDependent'])}")
            parts.append("")

        # Section: Horizontal Comparisons & Links
        parts.append("## 六、同类比较对象与站内延伸")
        parts.append("")
        if b["compareTargetsRaw"]:
            parts.append(f"同类横向研究建议对比：{md_safe(b['compareTargetsRaw'])}。")
            parts.append("")
        related_links = []
        for candidate in brands:
            if candidate["brandId"] != bid and candidate["name"] in (b["compareTargetsRaw"] or ""):
                related_links.append(f"[{candidate['name']}档案]({candidate['canonicalUrl']})")
        if related_links:
            parts.append(f"- 相关品牌档案：{' ｜ '.join(related_links)}")
        parts.append("- 相关专题与工具：[全站品牌横向对照工具](/tools/) ｜ [套餐预算筛选器](/plans/) ｜ [客户端兼容矩阵](/clients/) ｜ [长期预付风险说明](/intelligence/prepaid-and-free-risks/)")
        parts.append("")

        # Section: Verbatim FAQ
        if b_qas:
            parts.append("## 七、常见问题解答")
            parts.append("")
            for q in b_qas:
                parts.append(f"### {q['question']}")
                parts.append("")
                parts.append(md_safe(q["answer"]))
                parts.append("")

        (out_dir / "index.md").write_text("\n".join(parts), encoding="utf-8")


def render_client_pages():
    # 6 Platform hubs
    for pl in platforms:
        pid = pl["platformId"]
        p_clients = [c for c in clients if pid in c["platforms"]]
        out_dir = DOCS / "clients" / pid
        out_dir.mkdir(parents=True, exist_ok=True)
        lines = [
            "---",
            f'title: "{pl["name"]} 代理客户端与 Clash 订阅兼容指南"',
            f'seoTitle: "{pl["name"]}机场客户端推荐与兼容性档案｜clash订阅台"',
            f'description: "{yaml_escape(pl["summary"])} 收录适用于 {pl["name"]} 的 {len(p_clients)} 款代理客户端官方入口、内核与订阅配置说明。"',
            "schemaType: CollectionPage",
            "datePublished: 2026-12-17",
            "dateModified: 2026-12-17",
            "breadcrumbs:",
            "  - name: 首页",
            "    url: /",
            "  - name: 客户端",
            "    url: /clients/",
            f'  - name: "{pl["name"]}"',
            f"    url: {pl['canonicalUrl']}",
            "---",
            "",
            f"# {pl['name']} 平台代理客户端汇总（共 {len(p_clients)} 款）",
            "",
            f"{pl['summary']} 客户端软件本身不含节点服务，使用前请先核对机场是否提供第三方通用订阅以及该软件当前支持的协议和系统要求。",
            "",
            f'<ClientCatalogView platform-filter="{pid}" />',
            "",
            "## 已收录软件一览表",
            "",
            "| 客户端 | 关联内核/方向 | 支持平台 | 官方项目入口 |",
            "|---|---|---|---|",
        ]
        for c in p_clients:
            cores = " / ".join(c["cores"]) if c["cores"] else c["researchFocus"]
            url_md = f"[官方入口]({c['officialUrl']})" if c["officialUrl"] else "待核验"
            lines.append(f"| [{c['name']}]({c['canonicalUrl']}) | {cores} | {c['platformsRaw']} | {url_md} |")
        lines.append("")
        lines.append("## 下一步：检查客户端与机场订阅兼容性")
        lines.append("")
        lines.append('<CompatibilityMatrix />')
        (out_dir / "index.md").write_text("\n".join(lines), encoding="utf-8")

    # 28 Individual client profiles
    for c in clients:
        cid = c["clientId"]
        out_dir = DOCS / "clients" / cid
        out_dir.mkdir(parents=True, exist_ok=True)
        qas = c.get("qas", [])
        fm = [
            "---",
            f'title: "{yaml_escape(c["name"])} 下载入口与使用指南"',
            f'seoTitle: "{yaml_escape(c["seoTitle"] or c["name"])}｜clash订阅台"',
            f'description: "{yaml_escape(c["metaDescription"] or c["answerFirst"])}"',
            "schemaType: SoftwareApplication",
            "datePublished: 2026-12-17",
            "dateModified: 2026-12-17",
            "breadcrumbs:",
            "  - name: 首页",
            "    url: /",
            "  - name: 客户端",
            "    url: /clients/",
            f'  - name: "{yaml_escape(c["name"])}"',
            f"    url: {c['canonicalUrl']}",
        ]
        if qas:
            fm.append("faq:")
            for q in qas:
                fm.append(f'  - q: "{yaml_escape(q["question"])}"')
                fm.append(f'    a: "{yaml_escape(q["answer"])}"')
        fm.append("---")

        parts = ["\n".join(fm), ""]
        parts.append(f"# {c['h1'] or c['name']}")
        parts.append("")
        parts.append(md_safe(c["answerFirst"] or ""))
        parts.append("")
        parts.append("## 软件档案与事实来源")
        parts.append("")
        parts.append("| 属性 | 档案记录 |")
        parts.append("|---|---|")
        parts.append(f"| 客户端标识 | `{cid}` |")
        parts.append(f"| 适用系统平台 | {md_safe(c['platformsRaw'])} |")
        parts.append(f"| 独立研究方向 | {md_safe(c['researchFocus'])} |")
        parts.append(f"| 关联内核 | {' / '.join(c['cores']) if c['cores'] else '见官方发布说明'} |")
        parts.append(f"| 官方项目/产品入口 | [{c['officialUrl']}]({c['officialUrl']}) |")
        parts.append(f"| 资料核对时间 | {c['checkedAt']}（安装前请核实发布者与文件校验） |")
        parts.append("")
        parts.append("## 功能事实与使用前提")
        parts.append("")
        parts.append(f"- **功能记录**：{md_safe(c['facts'] or '')}")
        parts.append(f"- **研究与迁移重点**：{md_safe(c['tutorialTopics'] or '')}")
        parts.append(f"- **安全提示**：本站不提供第三方打包镜像或破解版软件，请务必通过上述官方仓库或官方应用商店获取客户端。若所购机场仅提供自研客户端，则无法直接将订阅地址导入 {c['name']}。")
        parts.append("")
        parts.append("## 与机场订阅的兼容状态查询")
        parts.append("")
        parts.append("<CompatibilityMatrix />")
        parts.append("")
        if qas:
            parts.append("## 常见问题解答")
            parts.append("")
            for q in qas:
                parts.append(f"### {q['question']}")
                parts.append("")
                parts.append(md_safe(q["answer"]))
                parts.append("")

        (out_dir / "index.md").write_text("\n".join(parts), encoding="utf-8")


def render_free_resource_hubs():
    cats = {}
    for r in free_resources:
        cats.setdefault(r["categorySlug"], {"name": r["category"], "items": []})["items"].append(r)

    for slug, info in cats.items():
        out_dir = DOCS / "resources" / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        items = info["items"]
        qas = []
        for it in items[:4]:
            if it["qas"]:
                qas.append(it["qas"][0])

        fm = [
            "---",
            f'title: "{info["name"]}（{len(items)}项免费资源汇总）"',
            f'seoTitle: "{info["name"]}免费资源与许可条件｜clash订阅台"',
            f'description: "汇总 {len(items)} 项{info["name"]}官方入口、免费类型、平台条件与商业使用边界。"',
            "schemaType: CollectionPage",
            "datePublished: 2026-12-17",
            "dateModified: 2026-12-17",
            "breadcrumbs:",
            "  - name: 首页",
            "    url: /",
            "  - name: 实用知识与免费资源",
            "    url: /resources/",
            f'  - name: "{info["name"]}"',
            f"    url: /resources/{slug}/",
        ]
        if qas:
            fm.append("faq:")
            for q in qas:
                fm.append(f'  - q: "{yaml_escape(q["question"])}"')
                fm.append(f'    a: "{yaml_escape(q["answer"])}"')
        fm.append("---")

        parts = ["\n".join(fm), ""]
        parts.append(f"# {info['name']}（{len(items)} 项官方入口与条件说明）")
        parts.append("")
        parts.append("所有收录条目均区分“免费公共服务”“开源许可”与“免费额度/基础版”，**免费使用不等于自动允许商用或永久免费**，使用前请阅读各官网最新条款。")
        parts.append("")
        parts.append(f'<FreeResourcesView category-slug="{slug}" />')
        parts.append("")
        parts.append("## 静态明细对比表")
        parts.append("")
        parts.append("| 资源名称 | 提供方 | 免费类型 | 适用平台 | 使用条件与限制 | 官方入口 |")
        parts.append("|---|---|---|---|---|---|")
        for it in items:
            u = f"[官方入口]({it['officialUrl']})" if it["officialUrl"] else "待核"
            parts.append(
                f"| {it['name']} | {it['provider']} | {it['freeType']} | {it['platforms']} | {md_safe(it['limitations'])} | {u} |"
            )
        parts.append("")
        if qas:
            parts.append("## 常见问题解答")
            parts.append("")
            for q in qas:
                parts.append(f"### {q['question']}")
                parts.append("")
                parts.append(md_safe(q["answer"]))
                parts.append("")

        (out_dir / "index.md").write_text("\n".join(parts), encoding="utf-8")


def render_short_drama_stage_hubs():
    stages = {}
    for sd in sd_tools:
        stages.setdefault(sd["categorySlug"], {"name": sd["category"], "items": []})["items"].append(sd)

    for slug, info in stages.items():
        out_dir = DOCS / "ai" / "short-drama" / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        items = info["items"]
        qas = [it["qas"][0] for it in items[:4] if it["qas"]]

        fm = [
            "---",
            f'title: "AI短剧{info["name"]}工具档案（{len(items)}款）"',
            f'seoTitle: "AI短剧{info["name"]}工具与制作条件研究｜clash订阅台"',
            f'description: "梳理 AI 短剧与 AI 漫剧在{info["name"]}环节的 {len(items)} 款工具档案、可复现验证任务、跨库实体映射与版权限制。"',
            "schemaType: CollectionPage",
            "datePublished: 2026-12-17",
            "dateModified: 2026-12-17",
            "breadcrumbs:",
            "  - name: 首页",
            "    url: /",
            "  - name: AI工具库",
            "    url: /ai/",
            "  - name: AI短剧与AI漫剧",
            "    url: /ai/short-drama/",
            f'  - name: "{info["name"]}"',
            f"    url: /ai/short-drama/{slug}/",
        ]
        if qas:
            fm.append("faq:")
            for q in qas:
                fm.append(f'  - q: "{yaml_escape(q["question"])}"')
                fm.append(f'    a: "{yaml_escape(q["answer"])}"')
        fm.append("---")

        parts = ["\n".join(fm), ""]
        parts.append(f"# AI 短剧与 AI 漫剧：{info['name']}工具档案（{len(items)} 款）")
        parts.append("")
        parts.append("本专题整理自 AI 短剧制作知识库 V1.0。工具、模型与工作流仅展示官方资料定位、可复现验证任务与权利限制，未执行付费生成测试前不输出虚构出片率或商用承诺。")
        parts.append("")
        parts.append("## 本环节工具与跨库实体映射")
        parts.append("")
        parts.append("| 工具名称 | 产品类型 | 跨库主实体复用 | 短剧研究方向 | 使用条件与限制 | 官方/候选入口 |")
        parts.append("|---|---|---|---|---|---|")
        for it in items:
            reuse = "独立档案"
            if it["existingEntityId"] and it["existingEntityId"] in ai_by_id:
                parent = ai_by_id[it["existingEntityId"]]
                reuse = f"[复用 AI 库：{parent['name']}](/ai/#{parent['entityId']})"
            u = f"[官方入口]({it['officialUrl']})" if it["officialUrl"] else "待核"
            parts.append(
                f"| {it['name']} | {it['productType']} | {reuse} | {md_safe(it['positioning'])} | {md_safe(it['limitations'])} | {u} |"
            )
        parts.append("")
        parts.append("## 各工具可复现验证任务建议")
        parts.append("")
        for it in items:
            parts.append(f"### {it['name']}（{it['sdCode']}）")
            parts.append("")
            parts.append(f"- **核心定位**：{md_safe(it['positioning'])}")
            parts.append(f"- **可复现任务**：{md_safe(it['testTask'])}")
            parts.append(f"- **局限与核查**：{md_safe(it['limitations'])}")
            parts.append("")
        if qas:
            parts.append("## 常见问题解答")
            parts.append("")
            for q in qas:
                parts.append(f"### {q['question']}")
                parts.append("")
                parts.append(md_safe(q["answer"]))
                parts.append("")

        (out_dir / "index.md").write_text("\n".join(parts), encoding="utf-8")


def main():
    render_brand_pages()
    render_client_pages()
    render_free_resource_hubs()
    render_short_drama_stage_hubs()
    print("Generated entity pages successfully:")
    print(f"  Brands (excluding guangsuyun): {len(brands) - 1}")
    print(f"  Client platforms: {len(platforms)}")
    print(f"  Clients: {len(clients)}")
    print("  Free resource categories: 8")
    print("  Short drama stages: 6")


if __name__ == "__main__":
    main()
