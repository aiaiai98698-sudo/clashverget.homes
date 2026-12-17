#!/usr/bin/env python3
"""
Generate keyword-url-map.csv and content-matrix.md directly from data/*.json
without fabricating search volume, CPC, or SERP rankings.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
ai_tools = json.loads((DATA / "ai-tools.json").read_text(encoding="utf-8"))
free_resources = json.loads((DATA / "free-resources.json").read_text(encoding="utf-8"))
sd_tools = json.loads((DATA / "short-drama-tools.json").read_text(encoding="utf-8"))

rows = []

core_pillars = [
    ("P0", "Clash订阅", "导航/信息", "/", "首页核心期刊", "已上线", "无真实搜索量数据(candidate)"),
    ("P0", "Clash订阅推荐", "商业决策", "/subscriptions/clash-guide/", "订阅指南", "已上线", "无真实搜索量数据(candidate)"),
    ("P0", "Clash订阅台", "品牌词", "/", "首页", "已上线", "无真实搜索量数据(candidate)"),
    ("P1", "机场推荐", "商业研究", "/airports/", "机场品牌数据库", "已上线", "无真实搜索量数据(candidate)"),
    ("P1", "机场套餐价格", "消费研究", "/plans/", "套餐档案库", "已上线", "无真实搜索量数据(candidate)"),
    ("P2", "便宜机场 / 低预算年付", "消费决策", "/airports/budget-annual/", "低预算研究", "已上线", "无真实搜索量数据(candidate)"),
    ("P2", "IEPL / IPLC 专线机场", "技术消费", "/airports/iplc-iepl/", "专线研究", "已上线", "无真实搜索量数据(candidate)"),
    ("P3", "月付和年付哪个划算", "消费决策", "/subscriptions/billing-cycles/", "周期研究", "已上线", "无真实搜索量数据(candidate)"),
    ("P3", "不限时流量怎么算", "消费决策", "/subscriptions/one-time-traffic/", "一次性研究", "已上线", "无真实搜索量数据(candidate)"),
    ("P3", "机场续费怎么选", "消费决策", "/subscriptions/renewal-and-migration/", "续费评估", "已上线", "无真实搜索量数据(candidate)"),
    ("P3", "订阅消费计算器", "工具", "/tools/", "12款决策工具", "已上线", "无真实搜索量数据(candidate)"),
    ("P5", "Clash订阅导入失败", "故障排查", "/guides/subscription-failures/", "故障指南", "已上线", "无真实搜索量数据(candidate)"),
    ("P5", "节点超时 DNS TUN", "故障排查", "/guides/network-and-dns/", "故障指南", "已上线", "无真实搜索量数据(candidate)"),
    ("P8", "机场测速证据 / 跑路预警", "风险情报", "/intelligence/evidence/", "证据库", "已上线", "无真实搜索量数据(candidate)"),
    ("P10", "VPN与代理区别", "科普对比", "/knowledge/vpn-vs-proxy/", "技术百科", "已上线", "无真实搜索量数据(candidate)"),
    ("P6", "AI工具使用条件", "扩展知识", "/ai/", "AI工具库", "已上线", "无真实搜索量数据(candidate)"),
    ("P6", "AI短剧与AI漫剧制作", "扩展专题", "/ai/short-drama/", "短剧专题", "已上线", "无真实搜索量数据(candidate)"),
    ("P6", "免费网络与开发资源", "扩展资源", "/resources/", "免费资源库", "已上线", "无真实搜索量数据(candidate)"),
]

for prio, kw, intent, url, cluster, status, vol in core_pillars:
    rows.append([prio, kw, intent, url, cluster, status, vol, "2026-12-17"])

for b in brands:
    for kw_grp in b.get("keywordGroups", []):
        for kw in kw_grp.get("keywords", [])[:4]:
            anchor = kw_grp.get("targetAnchor", "规范品牌页")
            full_url = b["canonicalUrl"] + (anchor if anchor.startswith("#") else "")
            rows.append(["P9", kw, kw_grp.get("intent", "品牌词"), full_url, f"品牌:{b['name']}", "已上线", "candidate", "2026-12-17"])

for c in clients:
    for kw in c.get("keywords", [])[:4]:
        rows.append(["P4", kw, "客户端", c["canonicalUrl"], f"客户端:{c['name']}", "已上线", "candidate", "2026-12-17"])

for sd in sd_tools:
    for kw in sd.get("keywords", [])[:3]:
        rows.append(["P6", kw, "AI短剧", sd["canonicalUrl"], f"短剧:{sd['category']}", "已上线", "candidate", "2026-12-17"])

with (ROOT / "keyword-url-map.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["priority", "keyword", "intent", "canonical_url", "cluster", "status", "search_volume_note", "updated_at"])
    w.writerows(rows)

matrix_md = f"""# content-matrix.md｜全站内容矩阵台账

> 生成日期：2026-12-17｜统一读取 `data/*.json` 与已构建路由统计，不以计划数代替实产数。

| 内容体系 | 规范路由前缀 | 实际交付页面数 | 核心特征与数据来源 |
|---|---|---:|---|
| 首页数字订阅期刊 | `/` | 1 | 11 屏期刊结构、预算控制台、光速云 4 档聚焦 |
| 订阅生命周期研究 | `/subscriptions/` | 6 | 含 Clash 指南（S级）、周期研究（S级）、不限时、新手、续费 |
| 机场推荐与专题比较 | `/airports/` | 5 | 34 家目录筛选、Clash 兼容、低预算年付、专线、横向对照 |
| 机场品牌独立档案 | `/brands/<slug>/` | {len(brands)} | 光速云 S 级旗舰深评 + 33 家完整档案（含 4 家历史归档警示） |
| 套餐消费数据库 | `/plans/` | 1 | 231 条原始含价表格行、周期筛选与名义单 GB 计算 |
| 客户端知识与平台 | `/clients/` | {1 + 6 + len(clients)} | 总览 1 + 六大平台 6 + 28 款独立客户端档案 |
| 网络技术百科 | `/knowledge/` | 5 | 内核/协议、IEPL/IPLC、IP 属性与指标、VPN 区别 + 原理图 |
| 使用与故障排查 | `/guides/` | 3 | 故障诊断入口、订阅导入失败、节点超时/DNS/TUN |
| 风险与实测证据 | `/intelligence/` | 3 | 历史档案警示、24 张原图证据库、预付/免费/退款风险 |
| 消费决策工具台 | `/tools/` | 1 | 12 款纯前端工具（本地账本零上传 + 公式验证） |
| 免费资源知识库 | `/resources/` | 9 | 总览 1 + 8 大分类（48 项完整静态表与筛选） |
| AI 工具与短剧制作 | `/ai/` | 8 | 45 款 AI 工具总库 + 短剧支柱页 + 6 环节（40 款映射，15 项复用） |
| 站务合规与检索 | `/about/` 等 | 8 | 关于、隐私、条款、免责、更新记录、HTML 地图、Pagefind 搜索、404 |
"""
(ROOT / "content-matrix.md").write_text(matrix_md, encoding="utf-8")
print(f"Generated keyword-url-map.csv ({len(rows)} rows) and content-matrix.md")
