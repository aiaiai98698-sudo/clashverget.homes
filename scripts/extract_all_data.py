#!/usr/bin/env python3
"""
Extract structured JSON datasets from read-only source/docs and source/evidence
into data/*.json without modifying any source files or fabricating unknown values.
"""
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DOCS = ROOT / "source" / "docs"
SRC_EVIDENCE = ROOT / "source" / "evidence"
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def split_keywords(raw: str) -> list[str]:
    if not raw:
        return []
    parts = re.split(r"[、；;,]+", raw)
    out = []
    for p in parts:
        p = clean(p).strip("`")
        if p and p not in out:
            out.append(p)
    return out


def parse_price_number(s: str):
    m = re.search(r"¥\s*(\d+(?:\.\d+)?)", s)
    if m:
        val = float(m.group(1))
        return int(val) if val.is_integer() else val
    return None


def parse_traffic_gb(s: str):
    if not s or s.strip() in ("-", "—", "缺失", "未知"):
        return None
    m_tb = re.search(r"(\d+(?:\.\d+)?)\s*TB?", s, re.I)
    if m_tb:
        val = float(m_tb.group(1)) * 1024
        return int(val) if val.is_integer() else val
    m_gb = re.search(r"(\d+(?:\.\d+)?)\s*GB?", s, re.I)
    if m_gb:
        val = float(m_gb.group(1))
        return int(val) if val.is_integer() else val
    return None


def normalize_billing_cycle(raw: str) -> str:
    r = clean(raw)
    if "月" in r and "半" not in r and "两" not in r and "三" not in r:
        return "monthly"
    if "季" in r:
        return "quarterly"
    if "半年" in r:
        return "semiannual"
    if "年" in r and "两" not in r and "三" not in r and "2" not in r and "3" not in r:
        return "annual"
    if "两年" in r or "2年" in r:
        return "biennial"
    if "三年" in r or "3年" in r:
        return "triennial"
    if "一次" in r or "永久" in r or "365" in r or "不限时" in r:
        return "one_time"
    if "免费" in r:
        return "free"
    return "other"


def normalize_reset_cycle(raw: str) -> str:
    r = clean(raw)
    if not r or r in ("-", "—", "未给", "未知"):
        return "unknown"
    if "一次" in r or "不过期" in r or "不限时" in r or "永久" in r or "全年" in r or "总流量" in r or "365" in r:
        return "one_time_total"
    if "每日" in r or "每天" in r or "日" in r:
        return "daily"
    if "每月" in r or "月" in r:
        return "monthly"
    return "other"


def parse_brands():
    p = SRC_DOCS / "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt"
    text = p.read_text(encoding="utf-8")
    main_text = text.split("## 附录 A")[0]

    # Split by brand headings ## 01｜... to ## 34｜...
    blocks = re.split(r"\n(?=## \d{2}｜)", main_text)
    brand_blocks = [b for b in blocks if re.match(r"^## (?:0[1-9]|[1-9]\d)｜(?!品牌总索引)", b)]

    # Also read Guangsuyun special brief
    gsy_brief_path = SRC_DOCS / "主推光速云品牌信息.txt"
    gsy_brief_text = gsy_brief_path.read_text(encoding="utf-8")

    brands = []
    plans = []
    facts = []
    questions = []
    affiliate_links = []
    price_history = []
    performance_records = []

    historical_brands = {"yuzoucloud", "lingdongcloud", "wavenet", "edgenova"}

    for b in brand_blocks:
        lines = b.splitlines()
        title_line = lines[0]
        m_title = re.match(r"^## (\d{2})｜(.+?)\s*·\s*(.+)$", title_line)
        order = int(m_title.group(1))
        name = clean(m_title.group(2))
        role_label = clean(m_title.group(3))

        m_id = re.search(r"\*\*实体 ID：\*\*\s*`([^`]+)`", b)
        brand_id = m_id.group(1) if m_id else f"brand-{order}"

        m_status = re.search(r"\*\*档案状态：\*\*\s*(.+?)\s*｜", b)
        archive_status = clean(m_status.group(1)) if m_status else "用户提供资料"

        # Section A
        def get_field(label):
            m = re.search(rf"-\s*\*\*{re.escape(label)}：\*\*\s*(.+)", b)
            return clean(m.group(1)) if m else None

        seo_title = get_field("Title 候选")
        h1 = get_field("H1 候选")
        meta_desc = get_field("Meta Description 候选")
        search_intent = get_field("核心搜索意图")
        info_delta = get_field("信息增量")
        alt_candidate = get_field("图片 Alt 候选")

        # Section B
        b_match = re.search(r"### B\. Answer-First 品牌介绍[^\n]*\n+(.*?)(?=\n### C\.)", b, re.S)
        answer_first = clean(b_match.group(1)) if b_match else ""
        answer_first_paras = [clean(p) for p in b_match.group(1).strip().split("\n\n") if clean(p)] if b_match else []

        # Section C: GEO facts table
        c_match = re.search(r"### C\. GEO 实体事实表与语义关系\n+(.*?)(?=\n\*\*引用方式|\n### D\.)", b, re.S)
        brand_facts = []
        if c_match:
            for row in c_match.group(1).splitlines():
                if row.startswith("|") and not row.startswith("| 事实") and not row.startswith("|---"):
                    cols = [clean(c) for c in row.strip("|").split("|")]
                    if len(cols) >= 4:
                        fid = cols[0].strip("`")
                        fact_obj = {
                            "factId": fid,
                            "brandId": brand_id,
                            "relation": cols[1],
                            "value": cols[2],
                            "status": cols[3],
                        }
                        brand_facts.append(fact_obj)
                        facts.append(fact_obj)

        # Section D: Keywords
        d_match = re.search(r"### D\. 关键词矩阵与搜索意图[^\n]*\n+(.*?)(?=\n>|\n### E\.)", b, re.S)
        kw_rows = []
        if d_match:
            for row in d_match.group(1).splitlines():
                if row.startswith("|") and not row.startswith("| 搜索意图") and not row.startswith("|---"):
                    cols = [clean(c) for c in row.strip("|").split("|")]
                    if len(cols) >= 3:
                        kw_rows.append({
                            "intent": cols[0],
                            "keywords": split_keywords(cols[1]),
                            "targetAnchor": cols[2].strip("`"),
                        })

        # Section E: Price calc examples
        e_match = re.search(r"### E\. 价格信息增量[^\n]*\n+(.*?)(?=\n### F\.)", b, re.S)
        price_notes = []
        if e_match:
            for line in e_match.group(1).splitlines():
                if line.strip().startswith("- "):
                    price_notes.append(clean(line.strip()[2:]))

        # Section F: AEO QA
        f_match = re.search(r"### F\. AEO 自然语言问题与直接答案\n+(.*?)(?=\n### G\.)", b, re.S)
        brand_qas = []
        if f_match:
            qa_matches = re.findall(r"\*\*Q(\d+)\.\s*(.+?)\*\*\s*\n+(.+?)(?=\n+\*\*Q|\Z)", f_match.group(1).strip(), re.S)
            for qnum, qtext, atext in qa_matches:
                qa_obj = {
                    "questionId": f"{brand_id}-q{qnum}",
                    "brandId": brand_id,
                    "question": clean(qtext),
                    "answer": clean(atext),
                    "canonicalUrl": f"/brands/{brand_id}/",
                }
                brand_qas.append(qa_obj)
                questions.append(qa_obj)

        # Section G: Editorial expansion
        g_match = re.search(r"### G\. 深评拓展、内链及转化\n+(.*?)(?=\n### H\.)", b, re.S)
        thesis = get_field("文章独立论点")
        recommended_readers = get_field("推荐读者")
        not_recommended = get_field("不宜直接推荐的情况")
        horizontal_compare = get_field("横向研究")

        # Section H: Raw archive
        h_idx = b.find("### H. 原始资料归档")
        h_sec = b[h_idx:] if h_idx != -1 else ""

        # Affiliate link(s)
        # Check for registered links
        reg_links = re.findall(r"\*\*注册链接[^：]*：\*\*\s*`([^`]+)`", h_sec)
        if not reg_links:
            # Check in Section C guangsuyun-entry or brand-entry
            for fobj in brand_facts:
                if fobj["factId"].endswith("-entry"):
                    urls = re.findall(r"https?://[^\s`]+", fobj["value"])
                    reg_links.extend(urls)
        # Special fix per Appendix A for 快狸 (duplicate https://https:// in raw text, corrected URL first)
        primary_url = None
        alternate_urls = []
        for u in reg_links:
            if u.startswith("https://https://"):
                alternate_urls.append({"url": u, "status": "malformed_raw_archive"})
            elif primary_url is None:
                primary_url = u
            else:
                alternate_urls.append({"url": u, "status": "alternate_or_historical"})
        if brand_id == "kuaili":
            primary_url = "https://work.kuailicloud.cc/#/?code=AiqyM8oG"

        # Basic data line
        m_basic = re.search(r"\*\*基础数据\*\*[：:]\s*(.+)", h_sec)
        basic_data = clean(m_basic.group(1)) if m_basic else None

        # Founded year
        founded_year = None
        if basic_data:
            m_yr = re.search(r"(\d{4})年运营", basic_data)
            if m_yr:
                founded_year = int(m_yr.group(1))
        if not founded_year:
            m_yr2 = re.search(r"(\d{4})\s*年.*?(?:运营|开业)", h_sec)
            if m_yr2:
                founded_year = int(m_yr2.group(1))

        # Coupon code
        coupons = []
        for m_cp in re.finditer(r"优惠码\s*`([^`]+)`|邀请码\s*`([^`]+)`|优惠码资料为\s*([A-Za-z0-9_-]+)|优惠码[：:]\s*`?([A-Za-z0-9_-]+)`?", h_sec):
            code = next((g for g in m_cp.groups() if g), None)
            if code and code not in coupons and code not in ("暂无", "无", "待核实"):
                coupons.append(code)
        if brand_id == "roxi" and "leon" not in coupons:
            coupons.append("leon")
        if brand_id == "invisible":
            for c in ["invisible15off", "yinxingren"]:
                if c in h_sec and c not in coupons:
                    coupons.append(c)

        # Features list
        feat_match = re.search(r"#### (?:品牌特征|核心特色)[^\n]*\n+(.*?)(?=\n####|\Z)", h_sec, re.S)
        features = []
        if feat_match:
            for fl in feat_match.group(1).splitlines():
                if fl.strip().startswith("- "):
                    features.append(clean(fl.strip()[2:].replace("**", "")))

        # Price table rows in Section H
        brand_plans = []
        # Support multi-table or slightly irregular column counts (e.g. 灵动云 / 浪网)
        for line_no, line in enumerate(h_sec.splitlines(), 1):
            if line.startswith("|") and "¥" in line:
                cols = [clean(c) for c in line.strip("|").split("|")]
                # Skip header/separator
                if len(cols) >= 3:
                    pname = cols[0]
                    # Check standard 5-column layout: name | cycle | ¥price | traffic | reset
                    billing_raw = cols[1] if len(cols) > 1 else ""
                    price_raw = cols[2] if len(cols) > 2 else ""
                    # Sometimes price is in col 1 or col 2
                    price_cny = parse_price_number(price_raw)
                    if price_cny is None:
                        for c in cols:
                            price_cny = parse_price_number(c)
                            if price_cny is not None:
                                break
                    traffic_raw = cols[3] if len(cols) > 3 else ""
                    reset_raw = cols[4] if len(cols) > 4 else ""
                    if len(cols) == 4 and ("每" in cols[3] or "一次" in cols[3]):
                        # Missing traffic column case (e.g. 灵动云/浪网 missing traffic cell)
                        reset_raw = cols[3]
                        traffic_raw = "缺失"

                    traffic_gb = parse_traffic_gb(traffic_raw)
                    b_cycle = normalize_billing_cycle(billing_raw)
                    r_cycle = normalize_reset_cycle(reset_raw)

                    sale_status = "historical" if brand_id in historical_brands else "user_supplied"
                    if brand_id == "weitu" and ("限量" in pname or "节假日" in pname or "国庆" in pname):
                        sale_status = "limited_promo"

                    is_featured_brief = False
                    if brand_id == "guangsuyun":
                        if any(k in pname for k in ["极速版", "定制套餐", "定制版", "轻量版", "147"]):
                            is_featured_brief = True
                        else:
                            sale_status = "unverified_in_latest_brief"

                    plan_id = f"{brand_id}-plan-{len(brand_plans)+1:02d}"
                    plan_obj = {
                        "planId": plan_id,
                        "brandId": brand_id,
                        "brandName": name,
                        "name": pname,
                        "billingCycle": b_cycle,
                        "billingCycleLabel": billing_raw,
                        "priceCny": price_cny,
                        "trafficGb": traffic_gb,
                        "trafficLabel": traffic_raw if traffic_raw else "未知",
                        "resetCycle": r_cycle,
                        "resetCycleLabel": reset_raw if reset_raw else "未知",
                        "isFeaturedBrief": is_featured_brief,
                        "saleStatus": sale_status,
                        "sourceRef": f"V2.2#{order:02d}-H",
                    }
                    brand_plans.append(plan_obj)
                    plans.append(plan_obj)

        # Historical speedtest table in Section H
        perf_match = re.search(r"#### 历史测速资料[^\n]*\n+(.*?)(?=\n####|\Z)", h_sec, re.S)
        perf_rows = []
        perf_date = None
        if perf_match:
            m_pd = re.search(r"(\d{4}-\d{2}-\d{2})", h_sec[perf_match.start():perf_match.start()+60])
            if m_pd:
                perf_date = m_pd.group(1)
            for row in perf_match.group(1).splitlines():
                if row.startswith("|") and not row.startswith("| 地区") and not row.startswith("|---"):
                    cols = [clean(c) for c in row.strip("|").split("|")]
                    if len(cols) >= 3:
                        perf_rows.append({
                            "region": cols[0],
                            "latencyMs": int(re.search(r"\d+", cols[1]).group()) if re.search(r"\d+", cols[1]) else None,
                            "downloadMbps": int(re.search(r"\d+", cols[2]).group()) if re.search(r"\d+", cols[2]) else None,
                        })
        if perf_rows:
            performance_records.append({
                "recordId": f"perf-text-{brand_id}",
                "brandId": brand_id,
                "brandName": name,
                "observedDate": perf_date,
                "sourceType": "historical_text_user_supplied",
                "isPeakHours": False,
                "note": "用户提供历史文字记录，非本站独立实测；无原始测速截图。",
                "rows": perf_rows,
            })

        # AI & Streaming in Section H
        ai_match = re.search(r"#### AI 与流媒体资料[^\n]*\n+(.*?)(?=\n####|\Z)", h_sec, re.S)
        ai_supported = []
        ai_conditional = []
        if ai_match:
            for line in ai_match.group(1).splitlines():
                if "视节点而定" in line:
                    items = re.split(r"[：:]", line, 1)[-1]
                    ai_conditional = [clean(x) for x in re.split(r"[、，,]", items) if clean(x)]
                elif "资料记载支持" in line:
                    items = re.split(r"[：:]", line, 1)[-1]
                    ai_supported = [clean(x) for x in re.split(r"[、，,]", items) if clean(x)]

        # Extract network protocols / lines / clients / regions from Section C facts
        net_fact = next((f["value"] for f in brand_facts if f["factId"].endswith("-network")), "")
        client_fact = next((f["value"] for f in brand_facts if f["factId"].endswith("-client")), "")
        limits_fact = next((f["value"] for f in brand_facts if f["factId"].endswith("-limits")), "")
        plans_fact = next((f["value"] for f in brand_facts if f["factId"].endswith("-plans")), "")

        protocols = []
        for proto in ["VLESS", "Shadowsocks", "Trojan", "Hysteria 2", "Hysteria2", "VMess", "AnyTLS"]:
            if re.search(re.escape(proto), net_fact + " " + h_sec, re.I):
                norm_p = "Hysteria 2" if proto.lower().startswith("hysteria") else proto
                if norm_p not in protocols:
                    protocols.append(norm_p)

        route_types = []
        for rt in ["IEPL", "IPLC", "BGP", "中转", "直连", "内网专线"]:
            if rt in net_fact + " " + h_sec and rt not in route_types:
                route_types.append(rt)

        # Client compatibility flags based on documented facts (strictly preserving unknown!)
        has_proprietary_client = "自研" in client_fact + " " + h_sec or "专属客户端" in client_fact + " " + h_sec
        supports_clash = None
        if "不支持第三方" in client_fact or "仅支持自研" in client_fact:
            supports_clash = False
        elif "仅限一次性" in client_fact or "特定套餐" in client_fact:
            supports_clash = "conditional"
        elif "Clash" in client_fact or "第三方订阅" in client_fact or "通用订阅" in client_fact or "第三方客户端" in client_fact:
            supports_clash = True
        else:
            supports_clash = "unknown"

        tier_type = "primary" if order == 1 else ("featured" if order <= 15 else "cataloged")
        operational_status = "historical" if brand_id in historical_brands else "unverified_active"

        # Entry price summary (only verifiable values)
        monthly_plans = [pl for pl in brand_plans if pl["billingCycle"] == "monthly" and pl["priceCny"] is not None]
        annual_plans = [pl for pl in brand_plans if pl["billingCycle"] == "annual" and pl["priceCny"] is not None]
        onetime_plans = [pl for pl in brand_plans if pl["billingCycle"] == "one_time" and pl["priceCny"] is not None]

        min_monthly = min((pl["priceCny"] for pl in monthly_plans), default=None)
        min_annual = min((pl["priceCny"] for pl in annual_plans), default=None)
        min_onetime = min((pl["priceCny"] for pl in onetime_plans), default=None)

        brand_obj = {
            "brandId": brand_id,
            "displayOrder": order,
            "name": name,
            "roleLabel": role_label,
            "tier": tier_type,
            "operationalStatus": operational_status,
            "archiveStatus": archive_status,
            "canonicalUrl": f"/brands/{brand_id}/",
            "foundedYear": founded_year,
            "basicData": basic_data,
            "coupons": coupons,
            "primaryAffiliateUrl": primary_url,
            "alternateUrls": alternate_urls,
            "seoTitle": seo_title.replace("｜{{SITE_NAME}}", "") if seo_title else f"{name}评测与套餐研究",
            "h1": h1,
            "metaDescription": meta_desc,
            "searchIntent": search_intent,
            "infoDelta": info_delta,
            "answerFirst": answer_first_paras,
            "plansSummary": plans_fact,
            "networkSummary": net_fact,
            "clientSummary": client_fact,
            "limitsSummary": limits_fact,
            "protocols": protocols,
            "routeTypes": route_types,
            "hasProprietaryClient": has_proprietary_client,
            "supportsClash": supports_clash,
            "features": features,
            "aiStreaming": {
                "vendorReportedSupported": ai_supported,
                "vendorReportedNodeDependent": ai_conditional,
            },
            "compareTargetsRaw": horizontal_compare,
            "thesis": thesis,
            "recommendedReaders": recommended_readers,
            "notRecommended": not_recommended,
            "priceNotes": price_notes,
            "keywordGroups": kw_rows,
            "planCount": len(brand_plans),
            "minMonthlyCny": min_monthly,
            "minAnnualCny": min_annual,
            "minOneTimeCny": min_onetime,
            "hasSpeedtestImage": False,
            "speedtestImageFile": None,
            "hasHistoricalTextPerf": len(perf_rows) > 0,
            "updatedAt": "2026-12-17",
            "sourceCollectedAt": "2026-12-09",
        }
        brands.append(brand_obj)

        affiliate_links.append({
            "brandId": brand_id,
            "brandName": name,
            "displayOrder": order,
            "url": primary_url,
            "alternateUrls": alternate_urls,
            "coupons": coupons,
            "rel": "nofollow sponsored noopener",
            "target": "_blank",
            "disclosure": "含推广链接，通过链接注册可能为本站带来佣金。",
            "verificationStatus": "raw_preserved_unverified_live",
        })

    # Add Guangsuyun special brief enrichment (preserving 4 featured tiers + 3 extra V2.2 tiers)
    gsy = next(x for x in brands if x["brandId"] == "guangsuyun")
    gsy["specialBrief"] = {
        "sourceFile": "source/docs/主推光速云品牌信息.txt",
        "foundedYear": 2020,
        "couponCode": "AMM",
        "paymentMethods": ["支付宝", "微信", "USDT"],
        "nodeBreakdown": "香港×20、台湾×5、日本×10、新加坡×10、美国×10、马来西亚×2、英国、法国、德国、土耳其、泰国、巴西等",
        "nominalPeakSpeed": "单节点最高2.5Gbps（部分套餐标称，非本站实测）",
        "featuredPlans": [
            {
                "name": "极速版",
                "billingCycle": "monthly",
                "billingCycleLabel": "月付",
                "priceCny": 25,
                "trafficGb": 168,
                "resetCycle": "monthly",
                "route": "全球IPLC",
                "multiplier": "全节点×1",
                "nominalSpeed": "单节点最高2.5Gbps",
                "devices": "不限设备",
                "discountPolicy": "半年9折 / 年付8折 / 两年75折 / 三年7折",
            },
            {
                "name": "定制版",
                "billingCycle": "monthly",
                "billingCycleLabel": "月付",
                "priceCny": 680,
                "trafficGb": 500,
                "resetCycle": "monthly",
                "route": "按需独立部署，线下确认需求、全IPLC专线接入",
                "multiplier": "独享原生IP / 独立带宽（客服一对一确认）",
                "nominalSpeed": "单节点最高2.5Gbps",
                "devices": "不限客户端数量，多端同时在线无门槛",
                "discountPolicy": "半年9折 / 年付8折 / 两年75折 / 三年7折",
            },
            {
                "name": "轻量版",
                "billingCycle": "annual",
                "billingCycleLabel": "年付",
                "priceCny": 99,
                "equivalentMonthlyCny": 8.25,
                "trafficGb": 69,
                "resetCycle": "monthly",
                "route": "原生稳定节点",
                "multiplier": "未单独标注",
                "nominalSpeed": "未单独标注",
                "devices": "不限设备",
                "discountPolicy": "不打折",
            },
            {
                "name": "致敬斯诺克147永久套餐",
                "billingCycle": "one_time",
                "billingCycleLabel": "一次性",
                "priceCny": 147,
                "trafficGb": 247,
                "resetCycle": "one_time_total",
                "route": "原生稳定节点",
                "multiplier": "未单独标注",
                "nominalSpeed": "单节点最高2.5Gbps",
                "devices": "不限设备",
                "discountPolicy": "不打折",
            },
        ],
    }

    return brands, plans, facts, questions, affiliate_links, performance_records


def parse_clients():
    p = SRC_DOCS / "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt"
    text = p.read_text(encoding="utf-8")

    # Parse platforms section 02
    platforms = [
        {"platformId": "windows", "name": "Windows", "canonicalUrl": "/clients/windows/", "summary": "桌面端主流平台，常见 Mihomo 与 Xray/sing-box 图形客户端集中于此。"},
        {"platformId": "macos", "name": "macOS", "canonicalUrl": "/clients/macos/", "summary": "需区分 Apple Silicon (arm64)、Intel (x86_64) 与 Universal 构建及系统代理权限。"},
        {"platformId": "android", "name": "Android", "canonicalUrl": "/clients/android/", "summary": "需关注 APK 架构（arm64-v8a/armeabi-v7a）、VpnService 权限与后台保活。"},
        {"platformId": "ios", "name": "iOS / iPadOS", "canonicalUrl": "/clients/ios/", "summary": "受 App Store 地区上架与付费授权规则约束，部分应用为一次性买断或内购。"},
        {"platformId": "linux", "name": "Linux", "canonicalUrl": "/clients/linux/", "summary": "需区分桌面发行版（DEB/RPM/AppImage）与网关服务（v2rayA / sing-box）运行权限。"},
        {"platformId": "openwrt", "name": "OpenWrt", "canonicalUrl": "/clients/openwrt/", "summary": "软路由与网关环境，需核对固件版本、包管理器、CPU架构、firewall4 与内核依赖。"},
    ]

    blocks = re.split(r"\n={30,}\n(?=04\.\d{2}｜)", text)
    clients = []
    for blk in blocks:
        if not re.match(r"^04\.\d{2}｜", blk):
            continue
        lines = blk.splitlines()
        m_hdr = re.match(r"^04\.(\d{2})｜(.+)$", lines[0])
        order = int(m_hdr.group(1))
        title_name = clean(m_hdr.group(2))

        def get_kv(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", blk, re.M)
            return clean(m.group(1)) if m else None

        cid = get_kv("客户端ID")
        name = get_kv("名称/别名") or title_name
        plat_raw = get_kv("平台范围") or ""
        official_url = get_kv("官方项目/产品入口")
        checked_raw = get_kv("资料检查")
        facts_raw = get_kv("功能事实与更新")
        focus = get_kv("独立研究方向")
        answer_first = get_kv("Answer-First介绍")
        seo_title = get_kv("SEO Title")
        h1 = get_kv("H1")
        meta_desc = get_kv("Meta Description")
        kw_raw = get_kv("搜索关键词（12组候选）")
        intent = get_kv("搜索意图")
        geo = get_kv("GEO实体关系")
        topics = get_kv("原创教程选题")
        links = get_kv("内部链接")

        qas = []
        for idx, cn in enumerate(["一", "二", "三"], 1):
            qm = re.search(rf"^AEO问答{cn}[：:]\s*(.+?)\n答[：:]\s*(.+?)$", blk, re.M)
            if qm:
                qas.append({
                    "questionId": f"{cid}-q{idx}",
                    "question": clean(qm.group(1)),
                    "answer": clean(qm.group(2)),
                })

        plat_tags = []
        for ptag, kw_list in [
            ("windows", ["Windows"]),
            ("macos", ["macOS"]),
            ("android", ["Android"]),
            ("ios", ["iOS", "iPadOS"]),
            ("linux", ["Linux"]),
            ("openwrt", ["OpenWrt", "ImmortalWrt"]),
        ]:
            if any(k in plat_raw for k in kw_list):
                plat_tags.append(ptag)

        cores = []
        for c_name in ["Mihomo", "ClashMeta", "Clash Meta", "Xray", "sing-box", "v2ray"]:
            if c_name.lower() in (facts_raw or "").lower() or c_name.lower() in (focus or "").lower():
                norm_c = "Mihomo (Clash.Meta)" if "clash" in c_name.lower() or "mihomo" in c_name.lower() else c_name
                if norm_c not in cores:
                    cores.append(norm_c)

        clients.append({
            "clientId": cid,
            "order": order,
            "name": name,
            "platformsRaw": plat_raw,
            "platforms": plat_tags,
            "officialUrl": official_url,
            "checkedNote": checked_raw,
            "facts": facts_raw,
            "researchFocus": focus,
            "answerFirst": answer_first,
            "cores": cores,
            "seoTitle": seo_title,
            "h1": h1,
            "metaDescription": meta_desc,
            "canonicalUrl": f"/clients/{cid}/",
            "keywords": split_keywords(kw_raw or ""),
            "searchIntent": intent,
            "geoRelations": geo,
            "qas": qas,
            "tutorialTopics": topics,
            "internalLinks": links,
            "checkedAt": "2026-12-09",
        })

    return platforms, clients


def parse_free_resources():
    p = SRC_DOCS / "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt"
    text = p.read_text(encoding="utf-8")

    cat_map = {
        "免费网络资源与检测": "network",
        "免费SEO与网站检测": "seo",
        "免费建站与开发资源": "dev",
        "免费设计素材与字体": "design",
        "免费在线与办公工具": "office",
        "免费开源桌面软件": "opensource",
        "免费学习、文档与电子书": "learning",
        "免费AI资源": "ai",
    }

    blocks = re.split(r"\n(?=### FR-\d{3}｜)", text)
    resources = []
    for blk in blocks:
        if not re.match(r"^### FR-\d{3}｜", blk):
            continue
        lines = blk.splitlines()
        m_hdr = re.match(r"^### (FR-\d{3})｜(.+)$", lines[0])
        fr_num = m_hdr.group(1)
        name = clean(m_hdr.group(2))

        m_meta = re.search(r"资源ID：([^；]+)；提供方：([^；]+)；所属分类：([^；]+)；访问平台：([^\n。]+)", blk)
        rid = clean(m_meta.group(1)) if m_meta else fr_num.lower()
        provider = clean(m_meta.group(2)) if m_meta else ""
        category = clean(m_meta.group(3)) if m_meta else ""
        platforms = clean(m_meta.group(4)) if m_meta else ""

        def get_line(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", blk, re.M)
            return clean(m.group(1)) if m else None

        official_url = get_line("官方入口")
        verify_status = get_line("资料核验状态")
        free_type = get_line("免费类型")
        answer_first = get_line("Answer-First介绍")
        limitations = get_line("使用条件与限制")
        seo_title = get_line("SEO Title候选")
        h1 = get_line("H1候选")
        meta_desc = get_line("Meta Description候选")
        kw_raw = get_line("SEO候选词（不代表实际搜索量）")
        url_cand = get_line("URL候选")
        tutorial_dir = get_line("原创教程选题及步骤方向")
        compare_dir = get_line("横向对比研究")

        cat_slug = cat_map.get(category, "other")
        canonical_url = f"/resources/{cat_slug}/{rid}/"
        if url_cand:
            m_u = re.search(r"(/resources/[^\s；]+)", url_cand)
            if m_u:
                canonical_url = m_u.group(1)

        qas = []
        for idx in range(1, 4):
            qm = re.search(rf"^AEO Q{idx}[：:]\s*(.+?)\nA{idx}[：:]\s*(.+?)$", blk, re.M)
            if qm:
                qas.append({
                    "questionId": f"{rid}-q{idx}",
                    "question": clean(qm.group(1)),
                    "answer": clean(qm.group(2)),
                })

        resources.append({
            "resourceCode": fr_num,
            "resourceId": rid,
            "name": name,
            "provider": provider,
            "category": category,
            "categorySlug": cat_slug,
            "platforms": platforms,
            "officialUrl": official_url,
            "verificationStatus": verify_status,
            "freeType": free_type,
            "answerFirst": answer_first,
            "limitations": limitations,
            "seoTitle": seo_title,
            "h1": h1,
            "metaDescription": meta_desc,
            "keywords": split_keywords(kw_raw or ""),
            "canonicalUrl": canonical_url,
            "tutorialDirection": tutorial_dir,
            "compareDirection": compare_dir,
            "qas": qas,
            "checkedAt": "2026-12-09",
        })

    return resources


def parse_ai_tools():
    p = SRC_DOCS / "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt"
    text = p.read_text(encoding="utf-8")

    blocks = re.split(r"\n(?====== AI-\d{3}｜)", text)
    tools = []
    for blk in blocks:
        m_hdr = re.match(r"^===== (AI-\d{3})｜(.+?) =====", blk)
        if not m_hdr:
            continue
        ai_num = m_hdr.group(1)
        name = clean(m_hdr.group(2))

        def get_line(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", blk, re.M)
            return clean(m.group(1)) if m else None

        category = get_line("分类")
        eid = get_line("实体ID")
        provider = get_line("提供方")
        official_url = get_line("入口")
        status = get_line("状态")
        sources_raw = get_line("来源")
        seo_title = get_line("Title")
        h1 = get_line("H1")
        meta_desc = get_line("Description")
        url_cand = get_line("规范URL建议")
        kw_raw = get_line("关键词候选（12组）")
        answer_first = get_line("B｜Answer-First原创介绍") or blk.split("B｜Answer-First原创介绍")[-1].split("C｜GEO实体及关系")[0].strip() if "B｜Answer-First原创介绍" in blk else ""
        answer_first = clean(answer_first)
        main_task = get_line("主要研究任务")
        limitations = get_line("实际限制")

        qas = []
        for idx in range(1, 4):
            qm = re.search(rf"^Q{idx}[：:]\s*(.+?)\nA[：:]\s*(.+?)$", blk, re.M)
            if qm:
                qas.append({
                    "questionId": f"{eid}-q{idx}",
                    "question": clean(qm.group(1)),
                    "answer": clean(qm.group(2)),
                })

        tools.append({
            "aiCode": ai_num,
            "entityId": eid,
            "name": name,
            "category": category,
            "provider": provider,
            "officialUrl": official_url,
            "status": status,
            "sources": [clean(x) for x in (sources_raw or "").split(";") if clean(x)],
            "seoTitle": seo_title,
            "h1": h1,
            "metaDescription": meta_desc,
            "canonicalUrl": url_cand or f"/ai/tools/{eid.replace('ai-', '')}/",
            "keywords": split_keywords(kw_raw or ""),
            "answerFirst": answer_first,
            "mainTask": main_task,
            "limitations": limitations,
            "qas": qas,
            "checkedAt": "2026-12-09",
        })

    return tools


def parse_short_drama_tools(ai_tools):
    p = SRC_DOCS / "通用AI短剧与AI漫剧制作大全及SEO_GEO_AEO知识库 V1.0.txt"
    text = p.read_text(encoding="utf-8")

    # Map existing AI tools for cross-library deduplication
    ai_by_url = {}
    ai_by_name = {}
    for t in ai_tools:
        if t["officialUrl"]:
            ai_by_url[t["officialUrl"].rstrip("/").lower()] = t
        ai_by_name[t["name"].lower()] = t

    cat_slug_map = {
        "剧本策划与故事开发": "script",
        "角色设计与分镜图像": "image",
        "视频生成模型与创作平台": "video",
        "一站式创作与短剧工作室": "studio",
        "配音、音乐与音频制作": "audio",
        "剪辑、字幕与画质交付": "editing",
    }

    blocks = re.split(r"\n={30,}\n(?=SD-\d{3}｜)", text)
    sd_tools = []
    for blk in blocks:
        m_hdr = re.match(r"^(SD-\d{3})｜(.+)$", blk.splitlines()[0])
        if not m_hdr:
            continue
        sd_num = m_hdr.group(1)
        name = clean(m_hdr.group(2))

        def get_line(prefix):
            m = re.search(rf"^{re.escape(prefix)}[：:]\s*(.+)$", blk, re.M)
            return clean(m.group(1)) if m else None

        eid_raw = get_line("实体ID") or sd_num.lower()
        sd_id = eid_raw.split("（")[0].strip()
        cat_line = get_line("分类") or ""
        m_cat = re.match(r"([^；]+)；产品类型[：:]\s*(.+)", cat_line)
        category = clean(m_cat.group(1)) if m_cat else cat_line
        product_type = clean(m_cat.group(2)) if m_cat else ""
        official_url = get_line("官方或候选入口")
        status_line = get_line("资料状态")
        positioning = get_line("核心定位")
        seo_title = get_line("SEO Title候选")
        h1 = get_line("H1候选")
        meta_desc = get_line("Meta Description候选")
        kw_raw = get_line("关键词候选（12组）")
        test_task = get_line("原创教程与测试任务")
        limitations = get_line("使用条件与限制")
        compare_targets = get_line("比较对象")

        # Deduplicate against ai_tools (exact name match first; keep distinct products like 即梦AI vs Seedance, Flow vs Veo, 剪映 vs CapCut separate!)
        reuse_entity_id = None
        url_norm = (official_url or "").rstrip("/").lower()
        if name.lower() in ai_by_name:
            reuse_entity_id = ai_by_name[name.lower()]["entityId"]
        elif url_norm and url_norm in ai_by_url:
            matched = ai_by_url[url_norm]
            if matched["name"].lower() == name.lower() or (
                matched["name"].lower() in name.lower()
                and "image" not in name.lower()
                and "image" not in matched["name"].lower()
            ):
                reuse_entity_id = matched["entityId"]

        qas = []
        for idx in range(1, 4):
            qm = re.search(rf"^AEO Q{idx}[：:]\s*(.+?)\nA{idx}[：:]\s*(.+?)$", blk, re.M)
            if qm:
                qas.append({
                    "questionId": f"{sd_id}-q{idx}",
                    "question": clean(qm.group(1)),
                    "answer": clean(qm.group(2)),
                })

        cat_slug = cat_slug_map.get(category, "other")
        sd_tools.append({
            "sdCode": sd_num,
            "sdId": sd_id,
            "existingEntityId": reuse_entity_id,
            "name": name,
            "category": category,
            "categorySlug": cat_slug,
            "productType": product_type,
            "officialUrl": official_url,
            "statusLine": status_line,
            "positioning": positioning,
            "seoTitle": seo_title,
            "h1": h1,
            "metaDescription": meta_desc,
            "keywords": split_keywords(kw_raw or ""),
            "testTask": test_task,
            "limitations": limitations,
            "compareTargets": compare_targets,
            "qas": qas,
            "canonicalUrl": f"/ai/short-drama/{cat_slug}/",
            "checkedAt": "2026-12-11",
        })

    return sd_tools


def parse_evidence(brands):
    manifest_path = SRC_EVIDENCE / "speedtest" / "speedtest-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    brand_by_name = {b["name"]: b for b in brands}
    # Normalize minor name variants (e.g. "SOGO 云" -> "SOGO云", "微风" -> "微风网络")
    alias_to_brand_id = {
        "SOGO 云": "sogoyun",
        "SOGO云": "sogoyun",
        "微风": "breezenet",
        "微风网络": "breezenet",
        "无忧链接": "worryfree",
        "小明Cloud": "xiaoming-cloud",
        "小明 Cloud": "xiaoming-cloud",
    }

    evidence_items = []

    def img_dims(path: Path):
        out = subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], text=True)
        w = int(re.search(r"pixelWidth:\s*(\d+)", out).group(1))
        h = int(re.search(r"pixelHeight:\s*(\d+)", out).group(1))
        return w, h

    for asset in manifest["assets"]:
        bname = asset["brand"]
        bid = alias_to_brand_id.get(bname) or (brand_by_name[bname]["brandId"] if bname in brand_by_name else None)
        img_path = SRC_EVIDENCE / "speedtest" / asset["file"]
        w, h = img_dims(img_path)
        public_path = f"/images/evidence/speedtest/{asset['file']}"

        for b in brands:
            if b["brandId"] == bid:
                b["hasSpeedtestImage"] = True
                b["speedtestImageFile"] = public_path

        evidence_items.append({
            "evidenceId": f"ev-speedtest-{bid}",
            "brandId": bid,
            "brandName": bname.replace(" ", ""),
            "type": "speedtest_screenshot",
            "batchId": manifest["batchId"],
            "file": asset["file"],
            "publicPath": public_path,
            "width": w,
            "height": h,
            "testedAt": asset["testedAt"],
            "displayDate": "2026-08-11",
            "protocolDisplayed": asset["protocolDisplayed"],
            "toolFamily": asset["toolFamily"],
            "dateConfidence": asset["dateConfidence"],
            "reviewNote": asset.get("reviewNote"),
            "dataStatus": "measured",
            "reviewStatus": "review-required",
            "limitations": manifest["commonLimitations"],
        })

    # Additional 3 images in speedtest folder not in manifest
    extra_speedtest = [
        {
            "evidenceId": "ev-speedtest-breezenet",
            "brandId": "breezenet",
            "brandName": "微风网络",
            "type": "speedtest_screenshot",
            "file": "微风-节点测速实测.png",
            "testedAt": "2026-07-19T18:38:20+08:00",
            "displayDate": "2026-07-19",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程)",
            "dateConfidence": "visible-in-image",
            "note": "未列入2026-08-11 16图清单的补充实测截图（含台湾02为0.00B、日本05为8.00KB记录）。",
        },
        {
            "evidenceId": "ev-speedtest-worryfree-speed",
            "brandId": "worryfree",
            "brandName": "无忧链接",
            "type": "speedtest_screenshot",
            "file": "无忧链接.jpg",
            "testedAt": "2026-07-18T21:40:48+08:00",
            "displayDate": "2026-07-18",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo / main 4.3.3 (696) miaosu 4.7.0 (A11-32 珠海联通 9Gbps32线程)",
            "dateConfidence": "visible-in-image",
            "note": "补充测速截图（50/50节点，含新加坡SIN-02为17.59KB记录）。",
        },
        {
            "evidenceId": "ev-unlock-worryfree",
            "brandId": "worryfree",
            "brandName": "无忧链接",
            "type": "streaming_unlock_screenshot",
            "file": "无忧链接2.jpg",
            "testedAt": "2026-07-18T21:47:23+08:00",
            "displayDate": "2026-07-18",
            "protocolDisplayed": "VLESS",
            "toolFamily": "MiaoKo 自定义测试 | ynd - 御三家流媒体 (珠海联通 9Gbps32线程)",
            "dateConfidence": "visible-in-image",
            "note": "仅覆盖 YouTube / Netflix / Disney+ 御三家单次流媒体检测（HKG-01 YouTube 显示送中 CN）。",
        },
    ]
    for item in extra_speedtest:
        img_path = SRC_EVIDENCE / "speedtest" / item["file"]
        w, h = img_dims(img_path)
        item["publicPath"] = f"/images/evidence/speedtest/{item['file']}"
        item["width"] = w
        item["height"] = h
        item["dataStatus"] = "user_supplied"
        item["reviewStatus"] = "review-required"
        item["limitations"] = [
            "single-day snapshot",
            "does not prove long-term stability",
            "only reflects specific test node & environment shown in footer",
        ]
        evidence_items.append(item)
        if item["type"] == "speedtest_screenshot":
            for b in brands:
                if b["brandId"] == item["brandId"] and not b["hasSpeedtestImage"]:
                    b["hasSpeedtestImage"] = True
                    b["speedtestImageFile"] = item["publicPath"]

    # Guangsuyun 5 unlock/speed images
    gsy_imgs = [
        ("photo_2026-08-19_12-13-01.jpg", "MiaoKo normalspeed + 解锁测试（长沙电信@2Gbps）", "Shadowsocks", "62/62节点，展示Disney+、Netflix、YouTube、OpenAI、Gemini单次检测状态（香港OpenAI仅APP，部分地区Gemini失败）。"),
        ("photo_2026-08-19_12-13-50.jpg", "MiaoKo normalspeed + 解锁测试（广西移动@2Gbps）", "Shadowsocks", "62/62节点，不同运营商入口下的单次速度与流媒体/AI解锁状态快照。"),
        ("photo_2026-08-19_12-13-58.jpg", "MiaoKo normalspeed + 解锁测试（河北联通@2Gbps）", "Shadowsocks", "62/62节点，河北联通2Gbps环境下单次速度与流媒体/AI解锁状态快照。"),
        ("photo_2026-08-19_12-18-40.jpg", "MiaoKo test 基础流媒体与AI检测（珠海联通9Gbps单线程）", "VLESS / AnyTLS", "70/70节点，包含YouTube、Netflix、Disney+、Bilibili、TikTok、DAZN、Abema、巴哈姆特、OpenAI及Steam货币检测。"),
        ("photo_2026-08-19_12-20-10.jpg", "MiaoKo speed 订阅速度测试（珠海联通9Gbps单线程）", "VLESS", "70/70节点单线程测速快照（含美国02节点1.60KB异常值记录）。"),
    ]
    for idx, (fn, title, proto, note) in enumerate(gsy_imgs, 1):
        img_path = SRC_EVIDENCE / "guangsuyun" / fn
        w, h = img_dims(img_path)
        evidence_items.append({
            "evidenceId": f"ev-gsy-unlock-{idx:02d}",
            "brandId": "guangsuyun",
            "brandName": "光速云",
            "type": "unlock_and_speed_screenshot",
            "title": title,
            "file": fn,
            "publicPath": f"/images/evidence/guangsuyun/{fn}",
            "width": w,
            "height": h,
            "testedAt": None,
            "displayDate": "2026-08-19（文件整理时间，图内未印日期）",
            "protocolDisplayed": proto,
            "toolFamily": "MiaoKo 自定义测试",
            "dateConfidence": "file-mtime-only-no-date-in-image",
            "dataStatus": "user_supplied",
            "reviewStatus": "review-required",
            "note": note,
            "limitations": [
                "file timestamp 2026-08-19, no calendar date printed inside screenshot",
                "single-test snapshot under specific ISP backend",
                "does not guarantee permanent unlock or account eligibility",
            ],
        })

    return evidence_items


def build_entity_relationships(brands, clients, ai_tools, free_resources, sd_tools):
    entities = []
    relationships = []
    dedup_map = []

    for b in brands:
        entities.append({
            "entityId": b["brandId"],
            "type": "airport_brand",
            "name": b["name"],
            "canonicalUrl": b["canonicalUrl"],
            "source": "brand_list_v2_2",
        })
        for p in b["protocols"]:
            relationships.append({"from": b["brandId"], "relation": "supports_protocol_reported", "to": p})

    for c in clients:
        entities.append({
            "entityId": c["clientId"],
            "type": "proxy_client",
            "name": c["name"],
            "canonicalUrl": c["canonicalUrl"],
            "source": "client_kb_v2_0",
        })
        for pl in c["platforms"]:
            relationships.append({"from": c["clientId"], "relation": "runs_on", "to": pl})

    for a in ai_tools:
        entities.append({
            "entityId": a["entityId"],
            "type": "ai_tool",
            "name": a["name"],
            "canonicalUrl": a["canonicalUrl"],
            "source": "ai_kb_v1_0",
        })

    for fr in free_resources:
        # Check overlap with AI tools (e.g. ChatGPT Free -> ai-chatgpt)
        entities.append({
            "entityId": f"fr-{fr['resourceId']}",
            "type": "free_resource",
            "name": fr["name"],
            "canonicalUrl": fr["canonicalUrl"],
            "source": "free_resources_kb_v1_0",
        })

    for sd in sd_tools:
        if sd["existingEntityId"]:
            dedup_map.append({
                "sdId": sd["sdId"],
                "sdName": sd["name"],
                "reusedEntityId": sd["existingEntityId"],
                "verticalUrl": sd["canonicalUrl"],
            })
        else:
            entities.append({
                "entityId": sd["sdId"],
                "type": "short_drama_tool",
                "name": sd["name"],
                "canonicalUrl": sd["canonicalUrl"],
                "source": "short_drama_kb_v1_0",
            })
        relationships.append({"from": sd["existingEntityId"] or sd["sdId"], "relation": "used_in_short_drama_stage", "to": sd["category"]})

    return {
        "entities": entities,
        "relationships": relationships,
        "crossLibraryDedup": dedup_map,
        "stats": {
            "totalBrands": len(brands),
            "totalClients": len(clients),
            "totalAiTools": len(ai_tools),
            "totalFreeResources": len(free_resources),
            "totalShortDramaRaw": len(sd_tools),
            "shortDramaReusedEntities": len(dedup_map),
            "totalUniqueEntities": len(entities),
        },
    }


def main():
    brands, plans, facts, questions, affiliate_links, perf_records = parse_brands()
    platforms, clients = parse_clients()
    free_resources = parse_free_resources()
    ai_tools = parse_ai_tools()
    sd_tools = parse_short_drama_tools(ai_tools)
    evidence = parse_evidence(brands)
    er_map = build_entity_relationships(brands, clients, ai_tools, free_resources, sd_tools)

    outputs = {
        "brands.json": brands,
        "plans.json": plans,
        "facts.json": facts,
        "questions.json": questions,
        "affiliate-links.json": affiliate_links,
        "performance-records.json": perf_records,
        "platforms.json": platforms,
        "clients.json": clients,
        "free-resources.json": free_resources,
        "ai-tools.json": ai_tools,
        "short-drama-tools.json": sd_tools,
        "evidence.json": evidence,
        "entity-relationship-map.json": er_map,
    }
    for fn, obj in outputs.items():
        (DATA_DIR / fn).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

    # Also write root entity-relationship-map.json required by Section 26
    (ROOT / "entity-relationship-map.json").write_text(
        json.dumps(er_map, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print("Extraction summary:")
    print(f"  Brands: {len(brands)}")
    print(f"  Plans (table rows): {len(plans)}")
    print(f"  Facts: {len(facts)}")
    print(f"  Brand QAs: {len(questions)}")
    print(f"  Clients: {len(clients)} across {len(platforms)} platforms")
    print(f"  Free Resources: {len(free_resources)}")
    print(f"  AI Tools: {len(ai_tools)}")
    print(f"  Short Drama Tools: {len(sd_tools)} (reused AI entities: {len(er_map['crossLibraryDedup'])})")
    print(f"  Evidence Images: {len(evidence)}")
    print(f"  Total Unique Entities: {er_map['stats']['totalUniqueEntities']}")


if __name__ == "__main__":
    main()
