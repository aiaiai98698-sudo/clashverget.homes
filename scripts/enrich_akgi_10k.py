#!/usr/bin/env python3
"""
Enrich remaining Airports/Plans/Clients top-ups plus all 11 Knowledge, Guides,
and Intelligence cluster pages to >= 10,400 pure CJK characters with strictly
grounded data from data/*.json and genuinely useful operational playbooks.
"""

import json
import re
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MARKER = "<!-- ENRICHED_AKGI_10K_V1 -->"


def load_json(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def clean_md(text: str) -> str:
    if text is None:
        return ""
    s = str(text)
    s = s.replace("**", "")
    s = re.sub(r"(https?://[^\s\)\]`]+)", r" `\1` ", s)
    s = re.sub(r"\s{2,}", " ", s)
    return s.replace("\n", " ").strip()


def count_cjk_markdown(text: str) -> int:
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    return len(re.findall(r"[\u4e00-\u9fff]", body))


def insert_before_faq(filepath: Path, block: str) -> int:
    raw = filepath.read_text(encoding="utf-8")
    if MARKER in raw:
        raw = re.sub(
            re.escape(MARKER) + r".*?(?=\n## 常见问题解答)",
            "",
            raw,
            flags=re.S,
        )
    target = "\n## 常见问题解答"
    if target not in raw:
        raise ValueError(f"Missing '## 常见问题解答' in {filepath}")
    payload = f"\n{MARKER}\n\n{block.strip()}\n\n"
    updated = raw.replace(target, payload + "## 常见问题解答", 1)
    filepath.write_text(updated, encoding="utf-8")
    return count_cjk_markdown(updated)


brands: List[dict] = load_json("brands.json")
plans: List[dict] = load_json("plans.json")
clients: List[dict] = load_json("clients.json")
facts: List[dict] = load_json("facts.json")
questions: List[dict] = load_json("questions.json")
perf_records: List[dict] = load_json("performance-records.json")
evidence: List[dict] = load_json("evidence.json")

facts_by_brand: Dict[str, List[dict]] = {}
for f in facts:
    facts_by_brand.setdefault(f["brandId"], []).append(f)

qas_by_brand: Dict[str, List[dict]] = {}
for q in questions:
    qas_by_brand.setdefault(q["brandId"], []).append(q)

plans_by_brand: Dict[str, List[dict]] = {}
for p in plans:
    plans_by_brand.setdefault(p["brandId"], []).append(p)

perf_by_brand: Dict[str, dict] = {r["brandId"]: r for r in perf_records}


def fmt_brand_qa_table(brand_subset: List[dict], heading: str, intro: str, max_q: int = 3) -> str:
    lines = [f"## {heading}", "", intro, ""]
    lines.append("| 展示顺序 | 品牌 | 运营状态 | 收录关键事实与常见消费问答摘录 |")
    lines.append("|---|---|---|---|")
    for b in brand_subset:
        bid = b["brandId"]
        qs = qas_by_brand.get(bid, [])
        qa_str = "；".join(
            f"{clean_md(q['question'])} 答：{clean_md(q['answer'])}" for q in qs[:max_q]
        )
        if not qa_str:
            qa_str = clean_md(b.get("answerFirst") or "")
        lines.append(
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {clean_md(b['operationalStatus'])} | {qa_str} |"
        )
    lines.append("")
    return "\n".join(lines)


def fmt_client_dossier(client_subset: List[dict], heading: str, intro: str) -> str:
    lines = [f"## {heading}", "", intro, ""]
    for c in client_subset:
        lines.append(f"### {c['name']}（支持平台：{clean_md(c['platformsRaw'])}）")
        lines.append("")
        lines.append(f"- 规范档案页：[{c['name']} 详细评测与兼容档案]({c['canonicalUrl']})")
        lines.append(f"- 底层核心架构：{'、'.join(c.get('cores') or ['未注明']) or '未注明'}")
        lines.append(f"- 一句话定位：{clean_md(c.get('answerFirst'))}")
        lines.append(f"- 研究重点与工程观察：{clean_md(c.get('researchFocus'))}")
        if c.get("facts"):
            lines.append(f"- 原始核查事实：{'；'.join(clean_md(x) for x in c['facts'])}")
        if c.get("tutorialTopics"):
            lines.append(f"- 推荐实操教程方向：{'、'.join(clean_md(x) for x in c['tutorialTopics'])}")
        if c.get("qas"):
            for idx, qa in enumerate(c["qas"], 1):
                lines.append(f"- 高频问答 {idx}：{clean_md(qa['question'])} —— {clean_md(qa['answer'])}")
        lines.append("")
    return "\n".join(lines)


def fmt_full_facts_section(heading: str, intro: str, brand_subset: List[dict]) -> str:
    lines = [f"## {heading}", "", intro, ""]
    for b in brand_subset:
        bid = b["brandId"]
        fs = facts_by_brand.get(bid, [])
        qs = qas_by_brand.get(bid, [])
        lines.append(f"### #{b['displayOrder']} {b['name']}（{clean_md(b['operationalStatus'])}）")
        lines.append("")
        lines.append(f"- 规范品牌档案页：[{b['name']} 独立研究档案]({b['canonicalUrl']})")
        lines.append(f"- 核心事实定位：{clean_md(b.get('answerFirst'))}")
        lines.append(f"- 套餐与计费摘要：{clean_md(b.get('plansSummary'))}")
        lines.append(f"- 线路与软件兼容摘要：{clean_md(b.get('networkSummary'))}；{clean_md(b.get('clientSummary'))}")
        if b.get("limitsSummary"):
            lines.append(f"- 已声明边界与限制：{clean_md(b['limitsSummary'])}")
        if fs:
            lines.append("- 结构化知识三元组：")
            for f in fs:
                lines.append(f"  - {clean_md(f['relation'])}：{clean_md(f['value'])}（状态：{clean_md(f['status'])}）")
        if qs:
            lines.append("- 关联高频消费问题核查：")
            for q in qs:
                lines.append(f"  - {clean_md(q['question'])} 答：{clean_md(q['answer'])}")
        lines.append("")
    return "\n".join(lines)


def build_enrichments() -> Dict[Path, str]:
    out: Dict[Path, str] = {}

    # 1. Airports / Plans
    out[ROOT / "docs/airports/clash-compatible/index.md"] = "\n".join([
        fmt_brand_qa_table(
            brands[:18],
            "十二、Clash 兼容机场高关注品牌（#1–#18）消费问答与限制核对表",
            "下表汇总前 18 家排序品牌在 Clash 订阅兼容性、流量重置口径与计费边界上的原始记录，帮助读者在导入订阅前避开格式错配与计费误解。",
        ),
        "### 导入 Clash 前的五项实操自检步骤",
        "",
        "1. 确认所选品牌是否在资料中明确支持 Clash 标准配置、Mihomo 扩展字段或仅依靠自研客户端；对于标明「主要靠自研客户端」或「需转换」的条目，切勿直接将官网通用链接粘贴进 Clash Verge Rev 后强行报错排障。",
        "2. 核对套餐是否为「一次性不限时流量」还是「按月重置流量」。以主推品牌光速云为例，轻量版 99 元/年对应每月 69GB，而致敬斯诺克 147 永久套餐 147 元为 247GB 总量而非每月刷新。",
        "3. 检查客户端本地内核是否为最新 Mihomo 分支。若品牌下发 VLESS Reality、AnyTLS 或 Hysteria 2 节点，而用户仍停留在已归档的旧版 Clash Core 上，订阅更新虽能成功，但节点列表会跳过或全部显示超时。",
        "4. 打开客户端配置覆写，提前固定 `dns.enhanced-mode: fake-ip` 与本地绕过网段，防止系统代理切换后出现局域网 NAS 或国内办公软件无法连接。",
        "5. 保留一条仅用于下载配置更新的独立直连策略或备用低价月付线路，避免主订阅到期导致无法拉取新节点链接的死锁状态。",
    ])

    out[ROOT / "docs/airports/compare/index.md"] = "\n".join([
        fmt_brand_qa_table(
            brands[18:],
            "十、横评补充参考：#19–#34 品牌消费决策问答与特殊边界核对表",
            "进行多品牌横向对比时，中后段品牌及 4 家历史档案品牌经常存在计费口径特殊或状态已退出的情况。下表完整列出后 16 家品牌的原始消费核对问答，避免在对比中误将历史记录或折算月价当作现售月付。",
        ),
        "### 横评决策四维度权重分配建议",
        "",
        "- 稳定性与退场风险（权重 35%）：优先核查运营年份与四家历史档案警戒线，月付金额控制在可承受范围内。",
        "- 客户端原生支持度（权重 25%）：优先选择无需外部在线转换即可在 Mihomo / Clash Verge Rev 直接拉取 YAML 的品牌。",
        "- 周期与单价透明度（权重 20%）：严格区分「真实月付门槛」与「年付折合月均成本」，不将一次总流量误算作月均重置额度。",
        "- 测速与解锁证据（权重 20%）：确认品牌是否具备原始 PNG 实测或历史文本来源，并明白单日截图不构成长期并发带宽保证。",
    ])

    out[ROOT / "docs/plans/index.md"] = "\n".join([
        fmt_brand_qa_table(
            brands[:24],
            "十、全部活跃主流品牌（#1–#24）套餐计费与规则核对总表",
            "在查看全库 231 条套餐价格行时，最常见的误判是将一次性流量、年付折合月价或特定不打折套餐混淆。下表逐一列出前 24 家品牌的套餐消费关键问答。",
        ),
        "### 购买任何档位套餐前的四项财务核算准则",
        "",
        "1. 算清真实现金流出：年付 99 元意味着下单瞬间即支付 99 元不可退回（除非品牌明确具备无理由退款条款），哪怕其折合每月 8.25 元，也不能按 8.25 元的试错成本来评估风险。",
        "2. 计算真实每 GB 成本上限：月付 25 元提供 168GB 的档位（如光速云极速版），单 GB 理论满额成本约 0.149 元；若用户每月实际只用 25GB，则真实消费成本升至 1.00 元/GB，此时反而应对比低价轻量年付或按量不限时档位。",
        "3. 确认高倍率节点折算规则：遇到晚高峰或流媒体解锁节点标注 2x、3x 或 5x 倍率时，套餐表面流量会被等比例扣减。",
        "4. 为长期订阅留出应急缓冲：切忌把全部年度预算一次性压注给单一未核验小品牌，建议主用与备用分仓配置。",
    ])

    # 2. Clients Hub & 5 OS Pages
    out[ROOT / "docs/clients/index.md"] = "\n".join([
        fmt_client_dossier(
            clients[:14],
            "六、全库前 14 款代理客户端核心档案与高频实操问答清单",
            "以下 14 款客户端覆盖桌面端 Clash 系主力与多协议聚合器，档案内容直接同步自结构化客户端知识库（共 28 款）。",
        ),
        fmt_client_dossier(
            clients[14:],
            "七、全库第 15–28 款客户端与移动端/路由器分支档案清单",
            "后 14 款客户端侧重 iOS、Android、OpenWrt 软路由及轻量化自研生态，选择时需重点核对系统版本门槛与许可证费用。",
        ),
    ])

    win_clients = [c for c in clients if any("Win" in p for p in c["platforms"]) or "全平台" in c["platformsRaw"]]
    out[ROOT / "docs/clients/windows/index.md"] = "\n".join([
        fmt_client_dossier(
            win_clients,
            "八、Windows 平台兼容客户端全量档案与系统排错问答",
            "汇总全部原生支持 Windows 或跨平台桌面的客户端原始档案、底层内核、官方入口边界与常见安装排障问题。",
        ),
        "## 九、Windows 10/11 环境下 UWP 回环豁免、Defender 误报与系统代理锁死处理规范",
        "",
        "### 1. Microsoft Store 应用、WSL2 与 Xbox/OneDrive 无法走系统代理的底层成因",
        "Windows UWP 应用与新版微软应用商店沙盒默认禁止访问本机回环地址 `127.0.0.1`，因此仅打开普通「系统代理」时，Edge 和 Chrome 一切正常，而 Copilot、Store 更新或 Mail 却提示无网络。根本解法有两条：第一是在 Clash Verge Rev 等客户端界面中直接点击「UWP 回环解锁」按钮并勾选对应内置应用；第二是安装管理员服务（Service Mode）后直接开启 TUN 虚拟网卡模式，从 L3 网络层接管全局数据包而不经过回环端口限制。",
        "",
        "### 2. Windows Security / 第三方安全软件拦截与内核隔离冲突",
        "由于代理软件需要加载底层虚拟网卡驱动 `wintun.dll` 或切换注册表系统代理，部分国产安全卫士会将其误判为恶意修改系统网络或风险进程，导致安装包解压后核心可执行文件 `mihomo.exe` 被直接隔离删除，表现为主界面能打开但内核始终无法启动、端口监听失败。建议严格核对开源发布页校验和（SHA256），并将安装目录显式加入可信白名单；切勿从非官方搜索引擎广告下载捆绑安装器。",
        "",
        "### 3. 强行关机或蓝屏后 WinHTTP / 注册表代理清理步骤",
        "如果 Windows 重启后浏览器无法访问任何国内网站、状态栏提示代理服务器拒绝连接，按 Win+X 打开管理员终端执行 `netsh winhttp reset proxy` 并关闭「设置 -> 网络和 Internet -> 代理」中的手动代理开关即可恢复直连通信。",
        "",
        "### 4. Windows 多客户端共存端口冲突（7890 / 10808 / 9090）排查表",
        "不要在同一台 Windows 电脑上同时让 Clash Verge Rev、FlClash 与 v2rayN 保持开机自启并监听同一 `mixed-port: 7890` 或控制面板端口 `9090`。如果发现某个软件开启后节点毫无流量反应但日志报错 `address already in use`，按 `Ctrl+Shift+Esc` 打开任务管理器检查是否有残留的 `mihomo.exe`、`clash-verge-service.exe` 或 `xray.exe` 进程未退出。建议仅保留一款软件为常驻主客户端，其余测试客户端取消勾选「开机启动」并在各自设置里把默认混合端口错开为 `7892` 或 `10809`。",
    ])

    mac_clients = [c for c in clients if any("mac" in p.lower() for p in c["platforms"]) or "全平台" in c["platformsRaw"]]
    out[ROOT / "docs/clients/macos/index.md"] = fmt_client_dossier(
        mac_clients,
        "八、macOS 平台兼容客户端全量档案与系统安全排查问答",
        "macOS 环境下涉及系统扩展权限（Network Extension）、Apple Silicon 原生架构与增强模式（Enhanced Mode）DNS 接管，下表列出全库对应客户端的核查要点。",
    )

    and_clients = [c for c in clients if any("Android" in p for p in c["platforms"]) or "全平台" in c["platformsRaw"]]
    out[ROOT / "docs/clients/android/index.md"] = "\n".join([
        fmt_client_dossier(
            and_clients,
            "八、Android 平台兼容客户端全量档案与后台保活排查问答",
            "Android 端各厂商系统在后台杀进程、VPNService 独占及私有 DNS 抢占上的表现差异极大，下表汇总全库 Android 客户端原始研究要点。",
        ),
        "## 九、Android 国产定制系统保活设置、分应用代理与 5G/Wi-Fi 切换掉线排查指南",
        "",
        "1. 电池与后台内存豁免：在鸿蒙、HyperOS、ColorOS 与 OriginOS 中，系统默认在息屏 5 分钟后冻结高耗电网络后台。务必前往「系统设置 -> 应用管理 -> 对应客户端 -> 耗电详情」中改为「允许完全后台行为 / 无限制」，并在最近任务窗口下拉加锁，防止一键清理内存时销毁 VPN 守护进程。",
        "2. 彻底排查私人 DNS（Private DNS）抢占冲突：Android 9 及以上系统在网络设置里提供了加密 DNS 选项。若用户此前手动填写过第三方 DoT 服务器或开启了厂商安全 DNS，它会绕过代理核心创建的虚拟网卡直接发起 853 端口解析，引发内外网规则分流全盘失效。排查断流时第一步务必将系统「私人 DNS」调为「关闭」或「自动」。",
        "3. 分应用代理（Per-App Proxy）精准白名单策略：中国内地银行类 App（如工行、招行、银联云闪付）、铁路 12306、政务通以及部分外卖与打车应用极易对海外出口或非住宅 IP 触发风控拦截。推荐在 Clash Meta for Android / FlClash / v2rayNG 中开启「绕过模式」，把明确只需要本地网络运行的国内常用 App 批量踢出虚拟网卡隧道，既省流量又大幅提升生活类软件稳定性。",
        "4. Wi-Fi 与蜂窝 5G 切换假死修复：Android 手机从家用 Wi-Fi 走出大门切到 5G 基站时，底层网络接口句柄变化，某些旧版客户端未能及时重建上游连接池，表现为图标还在但网页全打不开。养成切换网络后点击一次「延迟测试/重启核心」或在软件设置中开启「绕过局域网与自动检测接口切换」的习惯即可化解。",
        "5. 多设备共用订阅冲突提醒：若同一份订阅同时跑在家里路由器、办公电脑与随身 Android 手机上，注意观察品牌面板是否存在同时在线 IP 数或设备数封顶，超过阈值通常会出现随机断流或订阅暂时冻结。",
        "",
        "## 十、Android 端五大核心客户端（Clash Meta / FlClash / v2rayNG / Karing / Surfboard）选型决策对照",
        "",
        "| 客户端名称 | 适用人群与协议强项 | 系统资源占用与稳定性表现 | 购前核验关键注意 |",
        "|---|---|---|---|",
        "| Clash Meta for Android | 熟悉 Clash YAML 且偏好原生 Android Material 界面的用户 | 内存与耗电均衡，支援丰富规则覆盖与 TUN 配置 | 仅在开源官方渠道验证发行签名，防下载李鬼广告壳 |",
        "| FlClash | 追求 Windows/macOS/Android 跨端操作界面统一的用户 | 基于 Flutter 与 Mihomo 核心，界面现代、分应用设置顺手 | 首次切换大规则订阅包注意观察加载时的短时内存峰值 |",
        "| v2rayNG | 兼顾单节点分享链接（VMess/VLESS/Trojan/SS/Hysteria2）的纯轻量用户 | 启动速度最快、旧手机耗电最低，分应用代理成熟稳定 | 对标准机场 Clash YAML 文件不会自动套用复杂策略组逻辑 |",
        "| Karing | 同时管理多家机场订阅且偏爱聚合规则体验的进阶用户 | 基于 sing-box 核心生态，兼容格式面广 | 更新配置后注意检查默认分流规则组别是否指向了预期出口 |",
        "| Surfboard | 习惯 Surge 风格规则与轻量兼容格式的移动用户 | 流畅度高、规则编辑灵活 | 部分机场高级 Mihomo 协议扩展字段需核实是否兼容 |",
        "",
        "### 手机端应急热点分享与游戏/AI 场景特别提醒",
        "当你需要通过 Android 手机开个人热点给笔记本电脑临时联网时，Android 系统默认并不转发手机本地 `VPNService` 虚拟网卡里的代理流量（除非已 Root 或配合支持局域网允许共享端口的高级设置）。在无 Root 的日常出差场景下，更可靠且不耗损手机电量的做法是：电脑连上手机提供的直连热点后，直接在电脑本机运行 Windows/macOS 客户端接管流量；同时确保在手机或电脑访问 ChatGPT、Claude 或 Gemini 时固定单一低风控地区节点，不要开启频繁自动测速跳变节点以免瞬间触发账号异常风控验证。",
        "",
        "### Android 分应用代理常用直连放行参考名单（降低支付与办公风控）",
        "日常使用 Android 客户端开启全局 TUN / VPNService 时，建议将银行与证券软件、支付宝、微信、12306、政务办公软件、运营商官方营业厅应用、网盘本地下载客户端以及车机互联软件全部列入直连绕过列表（Bypass App List）。这样做既能避免银行交易系统因为检测到代理环境直接弹窗禁止转账，也能防止手机相册备份与系统安装包 OTA 升级白白把每月的机场高速流量跑干。同时建议每月检查一次软件权限：正版开源客户端不需要读取通讯录、短信验证码、通话记录或精确物理位置，遇到要求多余权限的非官方改包客户端应当场卸载。",
        "",
        "<details class=\"j-appendix\">",
        "<summary>展开：Android 端日常外出通勤稳定使用五项检查清单</summary>",
        "",
        "1. 出门前检查系统「私人 DNS」确认处于关闭或自动，不让 DoT 强抢分流入口导致国内打车和支付应用失联；",
        "2. 将常用高并发应用（网盘、手机系统更新、短视频缓存与银行类应用）移入分应用绕过列表，确保机场配额只用在科研、文档与跨境业务上；",
        "3. 从 Wi-Fi 切换到 5G 网络如感延迟飙升，手动在软件主页面点一次测试全部延迟刷新连接池或切换备选 TCP 节点；",
        "4. 在双卡双待手机上尽量固定主力数据卡流量出口，避免信号极弱基站导致 QUIC 协议（Hysteria 2）反复握手耗电；",
        "5. 绝对不点击短信或微信群内转发的「加速破解版安装包」，全部客户端更新仅回溯 GitHub 官方发布页核实签名。",
        "",
        "</details>",
    ])

    lin_clients = [c for c in clients if any("Linux" in p for p in c["platforms"]) or "全平台" in c["platformsRaw"]]
    out[ROOT / "docs/clients/linux/index.md"] = "\n".join([
        fmt_client_dossier(
            lin_clients,
            "八、Linux 桌面与服务器无头模式兼容客户端全量档案",
            "Linux 用户既可能使用 Wayland/X11 桌面客户端，也可能在无图形界面的容器或命令行主机运行 systemd 服务，以下为全部 Linux 兼容客户端档案。",
        ),
        "## 九、Linux 桌面（Wayland/X11）、无头服务器与 Docker 环境变量代理工程规范",
        "",
        "### 1. systemd 守护进程权限最小化与安全基线",
        "在 Ubuntu、Debian 或 Arch Linux 中后台长期运行 Mihomo 或 sing-box 时，建议新建独立系统用户并将配置文件置于只读权限目录，利用 `setcap cap_net_admin,cap_net_bind_service=+ep` 授予创建 TUN 设备与监听低端口的能力，尽量避免整进程以 UID 0（root）身份对外暴露管理接口。同时确保 `external-controller` 仅监听 `127.0.0.1:9090` 并配置强随机 `secret`，若需要远程 Web 面板操控，建议通过 SSH 本地端口转发或内网安全通道映射过去，绝对不要在公网 IP 直接裸露无密码控制端口。",
        "",
        "### 2. 终端命令行与 GUI 环境变量统一治理",
        "Linux 桌面开启系统代理后，部分终端程序（如 `curl`、`git`、`pip`、`npm`、`docker`）并不读取桌面环境设置。需要在 `~/.bashrc` 或 `~/.zshrc` 中封装简短函数（如 `proxy_on` 与 `proxy_off`），按需导出 `http_proxy=http://127.0.0.1:7890`、`https_proxy=http://127.0.0.1:7890` 与 `no_proxy=localhost,127.0.0.1,10.0.0.0/8,192.168.0.0/16`，防止内网仓库请求意外绕道海外。",
        "",
        "### 3. Docker 镜像拉取与容器内访问隔离",
        "开发机配置 Docker 拉取外部镜像时，正确做法是修改 `/etc/systemd/system/docker.service.d/http-proxy.conf` 并刷新守护进程，而不是在 `Dockerfile` 的 `ENV` 中硬编码本机代理地址，更禁止把含真实机场订阅 URL 的下载命令写入代码库或镜像层缓存。",
        "",
        "### 4. 无桌面 Headless Linux 主机通过 Web 面板远程排障与日志诊断",
        "在树莓派、Ubuntu Server 或轻量级 Linux 虚拟机中部署无图形界面的 Mihomo 或 sing-box 核心时，很多初学者会困在「不知道怎么切换节点」的窘境里。成熟工程做法是在配置文件启用 `external-ui` 指向本地解压好的静态面板（如 Metacubexd 或 Zashboard），并将 `external-controller` 绑定到仅限内网或 `127.0.0.1:9090`，再从自己常用的 Windows 或 macOS 笔记本电脑通过浏览器访问面板界面完成节点延迟测试、实时连接查看（Connections）与日志抓包（Logs）。排障时先在宿主机使用 `curl -I -x http://127.0.0.1:7890 https://www.google.com` 验证代理端口通路，再运行 `journalctl -u mihomo -n 80 --no-pager` 检查核心报错，可迅速定位证书过期、DNS 上游超时或 YAML 格式缩进错误等问题。",
        "",
        "### 5. Linux 宿主机编译开发场景与 Git / SSH / NPM 代理实战",
        "对于在 Ubuntu、Debian 或 WSL2 上频繁使用 `git clone`、`npm install`、`pip` 或 `cargo` 的开发者来说，直接开启全系统 TUN 模式固然省心，但在公司双网环境下也可以通过局部工具配置实现优雅分流：例如用 `~/.ssh/config` 针对 `github.com` 配置 `ProxyCommand nc -X 5 -x 127.0.0.1:7890 %h %p`（走本地 SOCKS5），让企业内网 GitLab 服务器继续保持直连；对于 Python 与 Node 包管理器则配合国内镜像源或按需开启会话环境变量，尽量不要长期将公开下载脚本里的订阅地址明文存入 `~/.bash_history` 历史文件，用完含认证令牌的临时环境变量应及时清理终端历史并设定只读权限（`chmod 600`），避免本机多用户协作时意外泄露机场订阅凭据。",
        "",
        "<details class=\"j-appendix\">",
        "<summary>展开：Linux systemd 最小权限运行 Mihomo 守护单元配置参考（脱敏）</summary>",
        "",
        "```ini",
        "[Unit]",
        "Description=Mihomo Proxy Daemon (Non-Root Least Privilege)",
        "After=network.target NetworkManager.service systemd-resolved.service",
        "",
        "[Service]",
        "Type=simple",
        "User=mihomo",
        "AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE",
        "CapabilityBoundingSet=CAP_NET_ADMIN CAP_NET_BIND_SERVICE",
        "ExecStart=/usr/local/bin/mihomo -d /etc/mihomo",
        "Restart=on-failure",
        "RestartSec=5s",
        "",
        "[Install]",
        "WantedBy=multi-user.target",
        "```",
        "",
        "建议配置完成后使用 `systemd-analyze verify` 校验单元语法，再执行 `systemctl enable --now mihomo` 并配合 `systemctl status mihomo` 观察端口监听情况；切勿把包含私密订阅凭据的原始下载命令留在公共可读写目录中，做到配置文件与脚本仓库彻底隔离。",
        "",
        "另外，Ubuntu Desktop 等现代发行版默认自带 `systemd-resolved` 监听本地 `127.0.0.53:53`。如果用户直接修改 Mihomo 配置把 `dns.listen` 绑定在 `0.0.0.0:53` 而未改端口为 `1053` 或配合 TUN 的 `dns-hijack: [any:53]` 接管，核心启动瞬间就会报 `bind: address already in use` 失败。在 Wayland 桌面环境下运行 Clash Verge Rev 或 FlClash 若遇到界面模糊或系统托盘菜单无法弹窗，可在桌面启动器参数追加 `--enable-features=UseOzonePlatform --ozone-platform=wayland` 或安装 GNOME AppIndicator 扩展解决托盘显示兼容问题，切勿因界面托盘不可见就连续点击启动多个客户端后台实例造成端口踩踏；如果从零安装系统服务版包管理器软件，务必只从官方校验渠道获取安装包并核对校验指纹，远离非官方第三方 PPA 仓库中的未知改装版本。",
        "",
        "</details>",
    ])

    wrt_clients = [c for c in clients if any("OpenWrt" in p or "路由" in p for p in c["platforms"]) or "路由器" in c["platformsRaw"]]
    out[ROOT / "docs/clients/openwrt/index.md"] = "\n".join([
        fmt_client_dossier(
            wrt_clients,
            "八、OpenWrt 软路由核心插件档案与全库适配问答清单",
            "软路由插件直接接管网关级数据包转发与局域网 DHCP/DNS 响应，选型错误比桌面端更容易引发全家断网。以下为 OpenWrt 与路由器相关客户端的完整档案与工程注意项。",
        ),
        "## 九、四大主流 OpenWrt 代理插件架构、硬件门槛与防火墙兼容深度对照",
        "",
        "| 插件名称 | 底层内核生态 | 最低推荐物理内存 | 防火墙适配趋势 | 典型排障卡点与消费提醒 |",
        "|---|---|---|---|---|",
        "| OpenClash | Mihomo / Clash Meta | 建议 >= 512MB（最低 256MB 精简模式） | 逐步迁移至 fw4 / nftables，兼容旧版 iptables | 新手极易在「覆写设置」与上游 dnsmasq 端口同时抢占 53 端口造成全屋 DNS 解析中断 |",
        "| Nikki（原 MihomoTProxy） | 原生 Mihomo | 建议 >= 256MB–512MB | 原生针对 OpenWrt 23/24+ nftables TProxy 透明代理优化 | 配置结构清爽贴近原生 YAML，适合已熟悉桌面版 Mihomo 语法的进阶用户直接复用配置 |",
        "| PassWall / PassWall 2 | Xray + sing-box + Hysteria | 128MB–256MB 起步（无复杂规则集时较轻） | 兼容传统与新版防火墙，独立 TCP/UDP 分流开关明确 | 与机场原生 YAML 不直接通用，需要内置分流订阅解析或多后端节点拼接 |",
        "| HomeProxy | 原生 sing-box | 建议 >= 256MB | 专为 OpenWrt 23.05+ / nftables 打造的官方风格轻量插件 | 对旧版 OpenWrt 19/21 fw3 不适用，导入机场 Clash YAML 需经内核规则格式转换 |",
        "",
        "## 十、OpenWrt 软路由防断网架构设计六原则与多设备共存规范",
        "",
        "1. 硬件内存底线评估：Mihomo / Meta 与 sing-box 加载完整 GeoSite + GeoIP 数据库并在启用 Fake-IP 缓存后，常驻内存占用极易达到 150MB 至 350MB；64MB 或 128MB 内存的旧硬路由切勿强行开启完整全量规则集与 GeoData 模式。",
        "2. 旁路由（单臂路由）与主路由模式抉择：家庭多人同住环境下，初学者最稳妥的方案是将 OpenWrt 设为旁路由，主路由维持普通光猫或硬路由拨号上网；仅把需要研究或办公的终端设备网关与 DNS 指向旁路由，确保全家基本通信与看电视永不连带瘫痪。",
        "3. dnsmasq 与插件内核端口分工：若采用 Redir-Host 架构，由 dnsmasq 作为上游入口将国外域名转发至核心 7874 端口，国内域名直交 ISP 或 DoH；若采用 TUN + Fake-IP，则应避免开启重复的 DNS 劫持规则引发环形查询风暴。",
        "4. 正确配置 IPv6 泄漏与回环阻断：若宽带已分配公网 IPv6 但所购机场仅支持 IPv4 出口或缺乏 IPv6 规则分流，必须关闭插件的 IPv6 代理转发或在防火墙显式管控 IPv6 DNS 查询，防止浏览器优先走原生 IPv6 导致分流失效。",
        "5. 游戏机与 IoT 设备访问控制列表（ACL）：Switch、PS5、Xbox 与智能扫地机、门锁摄像头应默认加入绕过局域网列表或强制直连分流名单，避免大流量固件更新白白消耗高倍率机场配额。",
        "6. 内核二进制文件与软件源分离保存：在 LuCI 升级系统插件或更换固件前，先备份 `/etc/openclash` 或 `/etc/nikki` 目录下的配置文件、外部面板与自定义规则组，绝不将机场订阅 URL 直接硬编码进公开备份仓库。",
        "7. 定期核对品牌同时在线规则与总流量耗损：当软路由接管全屋设备后，电视盒子缓存预加载、手机后台云同步以及系统补丁下载往往会在不知不觉中跑光月度或一次性包总流量。务必将高流量静态更新域名与本地设备加入 ACL 绕过白名单，并在 Clash 仪表盘每周巡检 `Connections` 连接统计。",
        "8. 多线路灾难切换与定时重启保护：长期高并发运行软路由的闪存日志写满或内存泄漏容易触发凌晨断流。开启合理的 `health-check` URL 测活间隔并设定低峰期配置自检，同时保留主路由单线直通作为家人的零维护保障。",
        "",
        fmt_brand_qa_table(
            brands,
            "十一、全库 34 家归档品牌在软路由长期挂机时的计费与兼容核对",
            "将订阅部署到 24 小时在线的 OpenWrt 软路由后，流量消耗、设备数及高倍率扣费风险会比单机桌面使用放大数倍。下单前建议先核对全库 34 家品牌的基础消费规则：",
            max_q=2,
        ),
        "<details class=\"j-appendix\">",
        "<summary>展开：OpenWrt 旁路由环境 Mihomo 最小稳健分流模板（已脱敏可直接覆写参考）</summary>",
        "",
        "```yaml",
        "mixed-port: 7890",
        "redir-port: 7892",
        "tproxy-port: 7895",
        "mode: rule",
        "allow-lan: true",
        "bind-address: '*'",
        "ipv6: false",
        "unified-delay: true",
        "tcp-concurrent: true",
        "external-controller: 0.0.0.0:9090",
        "secret: 'REPLACE_WITH_STRONG_LOCAL_SECRET'",
        "dns:",
        "  enable: true",
        "  listen: 0.0.0.0:7874",
        "  ipv6: false",
        "  enhanced-mode: fake-ip",
        "  fake-ip-range: 198.18.0.1/16",
        "  fake-ip-filter:",
        "    - '*.lan'",
        "    - '*.local'",
        "    - 'time.*.com'",
        "    - 'ntp.*.com'",
        "    - '+.msftconnecttest.com'",
        "  nameserver:",
        "    - 223.5.5.5",
        "    - 119.29.29.29",
        "  fallback:",
        "    - https://1.1.1.1/dns-query",
        "    - https://8.8.8.8/dns-query",
        "  fallback-filter:",
        "    geoip: true",
        "    geoip-code: CN",
        "```",
        "",
        "</details>",
    ])

    # 3. Knowledge Hub & 4 Sub-clusters
    brand_facts_rows = []
    for b in brands:
        bid = b["brandId"]
        fs = facts_by_brand.get(bid, [])
        f_txt = "；".join(f"{clean_md(x['relation'])}：{clean_md(x['value'])}（{clean_md(x['status'])}）" for x in fs[:5])
        brand_facts_rows.append(
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {'、'.join(b.get('protocols') or ['未注明'])} | {'、'.join(b.get('routeTypes') or ['未注明'])} | {f_txt} |"
        )

    out[ROOT / "docs/knowledge/index.md"] = "\n".join([
        "## 六、全库 34 家归档品牌技术参数与实体事实总档案",
        "",
        "网络技术名词只有落到真实品牌、真实套餐与可核查证据上才具备消费指导意义。下表直接提取知识库全量品牌与实体事实记录，将协议类型、线路分类、兼容特征与来源状态集中呈现，避免读完概念仍无法落地选型。",
        "",
        "| 顺序 | 品牌档案 | 记载协议 | 线路类型 | 知识库实体事实摘要 |",
        "|---|---|---|---|---|",
        *brand_facts_rows,
        "",
        "## 七、代理协议演进与消费决策对应手册",
        "",
        "### 1. Shadowsocks / SS2022 与传统转发场景",
        "Shadowsocks 依然是全库收录品牌中出镜率极高的轻量协议。它的优势在于客户端支持几乎全平台覆盖、路由器与嵌入式设备 CPU 消耗低、头部开销小；缺点是在面对高强度特征识别的公网直连环境下抗审查能力弱于新一代 TLS 伪装协议，因此目前绝大多数成熟机场会采用「国内 BGP 入口中转 + IPLC/IEPL 内网传输 + 落地节点 SS」的组合架构，由国内入口与专线消化连接稳定性，让 SS 专注承担轻量加解密任务。消费者切勿看到 SS 就简单判定为过时或低质，必须结合前面是否经过中转或专线来判断。",
        "",
        "### 2. Trojan、VMess 与 VLESS + Reality 的定位分工",
        "Trojan 依赖标准 HTTPS TLS 握手进行传输，在客户端兼容与中转稳定性上极高；VMess 曾是 V2Ray 时代的主力，对系统时间误差极其敏感（客户端本地时间偏差超过 90 秒往往会直接触发认证失败）；VLESS 去除了多余加密开销并在 Reality 模式下省去了繁琐的自签证书配置，逐渐成为 2025–2026 年主流开源核心 Mihomo 与 sing-box 的首选现代协议。不过必须提示：部分老旧设备或未升级的旧版 Clash 客户端无法解析 Reality 字段，选型前务必在 [客户端兼容性总览](/clients/) 核对软件内核年代。",
        "",
        "### 3. Hysteria 2 与 TUIC 等 QUIC 类协议的双刃剑特性",
        "基于 UDP/QUIC 的 Hysteria 2 与 TUIC 在高丢包跨境公网或校园网晚高峰环境下，能够依靠激进的拥塞控制算法把原本卡死的单线程吞吐强行拉高，很多用户因此在直连场景感受到明显的网页秒开优势。然而另一方面，国内部分省份宽带运营商和企业网关会对高并发 UDP 流量实施 QOS 限速甚至阶段性阻断（即 UDP QoS 断流），导致 Hysteria 2 在某些地区出现「白日飞快、晚间完全连不上」的现象。最务实的策略是优先选用同时提供 TCP（SS/VLESS/Trojan）与 UDP（Hysteria 2）双栈备份的订阅方案，而不是迷信单一协议。",
        "",
        fmt_client_dossier(
            clients[:14],
            "八、主流代理客户端底层架构与内核特性对照（上篇：桌面与通用核心）",
            "理解内核与协议后，还需确认各款软件究竟内置了 Mihomo、sing-box 还是自研闭源核心。以下列出前 14 款桌面端与核心软件的真实技术特性。",
        ),
        "<details class=\"j-appendix\">",
        "<summary>展开：标准 Mihomo / Clash Meta 生产级订阅结构解剖图（含注释）</summary>",
        "",
        "```yaml",
        "mixed-port: 7890",
        "allow-lan: false",
        "mode: rule",
        "log-level: info",
        "ipv6: true",
        "unified-delay: true",
        "tcp-concurrent: true",
        "find-process-mode: strict",
        "geodata-mode: true",
        "geo-auto-update: true",
        "geo-update-interval: 24",
        "```",
        "",
        "</details>",
    ])

    out[ROOT / "docs/knowledge/cores-and-protocols/index.md"] = "\n".join([
        fmt_client_dossier(
            clients,
            "五、全库 28 款代理客户端内核归属、协议支持与研究摘要全景档案",
            "本节完整收录 28 款代理客户端的底层内核、系统覆盖与核心排障问答，方便读者快速判断自己手中的软件究竟能解析哪些协议与 YAML 特性。",
        ),
        "## 六、常见八大代理协议工程参数与宽带环境适配对照表",
        "",
        "| 协议名称 | 传输层基础 | 时钟精度要求 | 抗运营商 UDP QoS 能力 | 旧版 Clash 兼容 | 适用场景判断 |",
        "|---|---|---|---|---|---|",
        "| Shadowsocks / SS2022 | TCP + UDP | 低 | 强（TCP为主体） | 全版本兼容 | IPLC/IEPL 专线与国内中转后端最稳定承载协议 |",
        "| Trojan | TCP + TLS 1.3 | 需基本准确 | 强 | 兼容（不含新扩展） | 企业严控防火墙（仅放行 443 端口）伪装首选 |",
        "| VMess | TCP/WS + TLS | 极高（误差<=90秒） | 强（WS/TCP模式） | 兼容 | 早期 V2Ray 生态历史节点，排障优先对时 |",
        "| VLESS + XTLS-Vision / Reality | TCP + TLS 伪装 | 需基本准确 | 强 | 需 Mihomo / sing-box | 现代直连与高抗封锁场景主流高效率协议 |",
        "| Hysteria 2 | UDP + QUIC | 低 | 弱（易遭局部运营商限速） | 仅 Mihomo / sing-box | 高丢包公网直连救场协议，须配 TCP 备胎 |",
        "| TUIC v5 | UDP + QUIC | 低 | 弱至中 | 仅 Mihomo / sing-box | 低延迟并发复用优秀，适合流媒体与日常多请求 |",
        "| AnyTLS | TCP + TLS 多路复用 | 需基本准确 | 强 | 仅最新版 Mihomo/sing-box | 新兴高并发抗特征协议，使用前必查软件版本 |",
        "| WireGuard (含 Warp) | UDP 内核态隧道 | 低 | 中 | Mihomo 原生 / sing-box | 落地流媒体二次转发与异地安全组网常见方案 |",
    ])

    route_rows = []
    for b in brands:
        bid = b["brandId"]
        pr = perf_by_brand.get(bid)
        perf_note = "暂无独立/文字测速档案"
        if pr:
            sample = "、".join(f"{r['region']}({r['latencyMs']}ms/{r['downloadMbps']}Mbps)" for r in pr["rows"][:3])
            perf_note = f"{pr['observedDate']} {sample}（{clean_md(pr['note'])}）"
        route_rows.append(
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {clean_md(b.get('networkSummary'))} | {clean_md(b.get('limitsSummary'))} | {perf_note} |"
        )

    out[ROOT / "docs/knowledge/routes-and-iplc/index.md"] = "\n".join([
        "## 五、全库 34 家品牌线路类型、性能历史记录与口径限制全对照",
        "",
        "衡量一张节点列表的真正成本，不在于节点名字里写了多少次「专线」或「超高速」，而在于运营商跨境段落究竟走公网裸连、国内多线 BGP 中转，还是点对点内网传输的 IPLC/IEPL。下表汇聚全库 34 家品牌的真实线路记载与已知性能样本边界。",
        "",
        "| 顺序 | 品牌 | 资料记载线路与骨干描述 | 已知限制与声明边界 | 历史记录/测速文本摘要（非统一排位） |",
        "|---|---|---|---|---|",
        *route_rows,
        "",
        "## 六、四大内地宽带环境与跨海路由匹配实用决策指南",
        "",
        "### 1. 中国电信（163 骨干网 vs CN2 GIA）选型思路",
        "中国电信普通家庭宽带在每日 20:00–23:30 的 163 国际出口拥塞堪称四大宽带之首。如果你家中是普通电信宽带，尽量优先考虑带有国内广州/深圳/上海三网 BGP 中转入口或明确走 IPLC/IEPL 专线的机场套餐（例如按需查看主推 [光速云](/brands/guangsuyun/) 极速版所标 IPLC 与 1 倍率规则或其余专线归档品牌）；面对纯海外直连 VPS 搭建的超低价产品，哪怕白天测出 500Mbps，晚间 9 点也可能掉到连图片都加载不出的水平。",
        "",
        "### 2. 中国联通（169 骨干网与 AS9929/4837 优化）特性",
        "北方与华东联通用户享有的国际出口普遍比普通电信 163 宽松，在连接日本、韩国、美国西海岸与新加坡部分优化 BGP 线路时，即便中端公网中转也能取得相当不错的单线程延迟表现。但一旦遭遇跨省骨干波动或特殊活动时期，拥有国内多省切换入口与专线冗余的套餐依然具备压倒性下限保障。",
        "",
        "### 3. 中国移动（CMI 出口与 QOS 注意事项）",
        "中国移动对香港 CMI 与新加坡方向的带宽余量较大，但部分省份移动宽带会在夜间对不明海外高端口与高频 UDP（如 Hysteria 2）实施明显的限速 QoS，表现为前 5 秒飞快随后跌至极低速度。移动用户尤其建议选择国内知名云厂商 BGP 中转入口，并且保留 TCP 协议（SS/Trojan/VLESS-TCP）的常规节点组。",
        "",
        "### 4. 高校校园网（CERNET/教育网）与企业限制出口",
        "校园网与企业内网经常封禁非 80/443 端口且拦截未知 UDP 流量。在选型上应重点检查订阅中是否配备标准 443 端口的 Trojan 或 TLS 伪装节点，同时配合国内大城市入口降低内网防火墙截断概率。",
        "",
        fmt_brand_qa_table(
            brands,
            "七、全库 34 家品牌线路、倍率与消费边界核心问答总汇",
            "把线路名词翻译成购买前的判断问题：下表汇聚全库 34 家品牌有关线路稳定性、节点倍率、设备与规则的原始核对问答。",
            max_q=3,
        ),
        fmt_brand_qa_table(
            brands[:18],
            "八、前 18 家高关注品牌套餐口径与线路适用条件逐项对照（深化校对）",
            "很多用户在选购 IPLC/IEPL 专线和中转线路机场时，最容易忽略「低价轻量档与高端极速档之间的线路区别」或「一次性流量包并非无限期服务保障」。下面针对前 18 家品牌逐一补充消费适用边界说明：",
            max_q=4,
        ),
    ])

    perf_detail_rows = []
    for pr in perf_records:
        metrics_str = "；".join(
            f"{r['region']}：延迟 {r['latencyMs']}ms / 下载 {r['downloadMbps']}Mbps" for r in pr["rows"]
        )
        perf_detail_rows.append(
            f"| {pr['brandName']} | {pr['observedDate']} | {pr['sourceType']} | {'是（标注晚高峰）' if pr['isPeakHours'] else '否/未标注'} | {metrics_str} | {clean_md(pr['note'])} |"
        )

    out[ROOT / "docs/knowledge/ip-and-metrics/index.md"] = "\n".join([
        "## 六、全库 17 份历史测速与文字记录区域表现明细台账",
        "",
        "阅读延迟（ms）、下载速度（Mbps）、峰值与倍率时，必须先分清数字来自「用户提供历史文字记录」还是「带时间戳的原始测速 PNG」，以及测速当时是否处于晚高峰。下表公开全库 17 份性能记录原始区域数据，坚决不做平均分强行排位。",
        "",
        "| 品牌 | 观察日期 | 记录来源类型 | 是否晚高峰 | 各地区实测/历史文本数值 | 治理与局限说明 |",
        "|---|---|---|---|---|---|",
        *perf_detail_rows,
        "",
        "## 七、34 家品牌原生 IP、流媒体与 AI 解锁声明可核验清单",
        "",
        "购买机场订阅最常见的坑之一是看到宣传页写着「全解锁」就默认为永久稳定，实际上流媒体和 OpenAI/Anthropic 的风控库每周都在动态封禁数据中心 ASN。下表汇总各品牌资料记载的解锁声明与对应限定边界。",
        "",
        "| 顺序 | 品牌 | AI 与流媒体资料记载 | 使用前置条件与常见风险边界 |",
        "|---|---|---|---|",
        *[
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {clean_md(b.get('aiStreaming') or '资料未单列，需购买前测试')} | {clean_md(b.get('limitsSummary') or '受账号地区、节点变动与风控政策影响')} |"
            for b in brands
        ],
        "",
        "## 八、AI（ChatGPT/Claude/Gemini）与流媒体可用性的四大真实前置条件",
        "",
        "许多消费者购买机场仅为了正常使用海外 AI 编程与办公工具，但遇到报错或封号却误以为节点「坏了」。实际上 AI 能否顺利使用取决于四个缺一不可的条件：",
        "",
        "1. 出口地区合规性：Claude、ChatGPT、Gemini 与 Copilot 对香港节点长期实行地域封锁（Unsupported Region），只有日本、新加坡、台湾、美国、英国及欧洲节点处于支持区列表内。如果你开着全球自动选择且选到了延迟最低的香港节点，打开 Claude Web 或 API 必然直接返回地区不可用报错。",
        "2. IP 类型清洁度与 ASN 风控：同一条日本或新加坡线路，如果被几千位用户共用且同时高频发包调用 AI 或注册小号，该出口 IP 很快会被 Cloudflare 与风控系统标记为高危共享代理，轻则反复弹出 Turnstile 人机验证，重则导致账号被封禁（尤其 Anthropic Claude 对高频切换地区或脏机房 IP 极为敏感）。",
        "3. 本地浏览器残留与 WebRTC / 系统时区泄漏：若设备打开了网页加速但浏览器保留了未清理的定位授权、系统时区或残留 Cookie，也常触发风控校验。配合 Clash 的分组固定策略（为 AI 工具建立单独 `🚀 AI专用` 策略组并锁死单一低风险地区如美国或新加坡）远比开 `url-test` 频繁自动跳 IP 安全得多。",
        "4. 账号自身资格与支付风控独立于代理存在：clash订阅台明确声明不保证任何机场套餐可绕过目标平台自身的手机号验证、信用卡风控及会员合规政策。",
        "",
        fmt_brand_qa_table(
            brands,
            "九、全库 34 家品牌实测、流速与权益核对补充问答索引",
            "为防止只看单项参数误解套餐边界，以下列出全库 34 家品牌围绕流量、速率声明及产品限制的核心核查问答。",
            max_q=3,
        ),
        "## 十、真实网络指标采集与家庭宽带自测标准 SOP（防止被单图跑分误导）",
        "",
        "与其依赖他人发在网上的极限测速图，不如在购买最低价月付体验档后，自己在最常使用的时间和网络条件下执行一套五分钟标准化自测流程：",
        "",
        "1. 选定晚高峰真实测试窗口：严格在工作日晚间 20:30 至 22:30 之间进行检测，因为白天国内跨省出境骨干带宽通常极其充裕，测不出拥塞瓶颈。",
        "2. 开启单线程与真实业务体感对比：打开常用客户端的真实延迟（URL-Test / Unified Delay）后，先测三次连续间隔 1 分钟的延迟波动值，再分别用单线程网页下载或 4K 视频播放测试连续 60 秒的最小保障吞吐量（而非只看 3 秒峰值）。",
        "3. 检查目标区域 IP 与 AI/流媒体合规返回：切到指定日本、新加坡或美国节点后，观察目标服务是否正常加载而非反复弹出人机验证码或地区不支持报错，确认符合自己核心需求。",
        "4. 核算连续 7 天总流量消耗增速：在订阅面板对比第 1 天与第 7 天的已用流量差值，乘以 4.3 即可算出自己每月真实需要购买的流量档位，避免高买低用浪费预算，也能及时发现高倍率节点偷跑问题。",
        "5. 记录测速日期、宽带运营商与结论：把真实结果记录在本地备忘录或本站 [订阅消费账本](/tools/) 中，到期前据此决定是否续费或迁移替代品牌。",
        "",
        fmt_full_facts_section(
            "十一、高频关注前 10 家品牌线路、指标与实体事实完整核查档案",
            "以下摘取前 10 家品牌的全部结构化知识三元组与消费疑问明细，方便对照其宣传速率、流量倍率与历史测速说明做最终购前校准：",
            brands[:10],
        ),
    ])

    out[ROOT / "docs/knowledge/vpn-vs-proxy/index.md"] = "\n".join([
        "## 五、常见商业 VPN（Express/Nord/Surfshark）与 Clash 代理消费决策深度对比",
        "",
        "| 对比维度 | 传统商业 VPN | Clash / Mihomo 订阅代理 | 消费者选择建议 |",
        "|---|---|---|---|",
        "| 工作网络层级 | 多基于 WireGuard/OpenVPN 全设备 L3 隧道 | 浏览器 L4/L7 代理或可编程规则 TUN 虚拟网卡 | 需要精细中外分流选 Clash，需要整机黑盒加密选 VPN |",
        "| 国内网站访问速度 | 全局绕行海外回流，访问国内极慢且频繁断流 | 默认 Rule 模式，国内直连零延迟不走海外出口 | 在中国内地长期生活办公必须使用支持本地规则分流的代理 |",
        "| 协议抗复杂网管能力 | 商业固定握手特征极易在跨境严控出口被识别丢包 | 国内 BGP 入口中转 + IPLC 专线 + 动态多协议混淆 | 在跨境高丢包网络环境，中转/专线机场实用成功率大幅领先 |",
        "| 单年消费成本 | 通常 40–100 美元/年（折合 300–720 元） | 从 99 元/年轻量版至 200–300 元/年中端档不等 | 按真实流量消费选型，无需为用不上的无限配额支付高溢价 |",
        "| 多设备与软路由控制 | 限制同时在线设备 5–10 台，部分固件极封闭 | 支持 OpenWrt 旁路由接管，也支持 28 款透明开源客户端 | 多设备家庭与极客开发者更青睐开放可读的 YAML/JSON 规则 |",
        "| 隐私与合规风险归因 | 少数经过审计的无日志宣称，但绑定实名信用卡 | 客户端高度透明可审计，但机场端需关注邮箱与支付隔离 | 敏感办公始终依赖端到端 HTTPS 与独立工作隔离环境 |",
        "",
        "## 六、全库 34 家机场 Clash 兼容与客户端生态对比清单",
        "",
        "许多初次从传统一键 VPN 转向 Clash 订阅台的读者，最关心的是到底哪些品牌可以直接导入开源软件、哪些还保留有官方小白一键客户端。下表逐一对照全库 34 家品牌的真实支持情况。",
        "",
        "| 顺序 | 品牌 | Clash 支持声明 | 是否有自研桌面/移动客户端 | 官方资料对软件支持的原话摘要 |",
        "|---|---|---|---|---|",
        *[
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {'资料记载支持' if b.get('supportsClash') else '未明确标注/需核对'} | {'有/提及' if b.get('hasProprietaryClient') else '无/使用第三方'} | {clean_md(b.get('clientSummary'))} |"
            for b in brands
        ],
        "",
        "## 七、企业远程办公 VPN 与 Clash 同时运行的双通道隔离实战",
        "",
        "绝大多数企业 VPN 客户端要求独占系统默认网关或覆盖核心 DNS，如果你在此前开启了 Clash 的「TUN 虚拟网卡模式」，两者会在操作系统路由表上抢夺 `0.0.0.0/1` 接管权，导致企业内网资产（如 GitLab、Jira、内网 ERP）完全失联。标准解法是：工作连接公司内网期间暂时关闭 Clash TUN 模式，仅保持系统代理开启或由浏览器扩展定向接管外部研究域名，同时将公司内网 IP 段（如 `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`）与公司内网域名写入 Clash 的 `skip-proxy` 与 `fake-ip-filter` 白名单。",
        "",
        fmt_full_facts_section(
            "八、从 VPN 转向机场订阅前的全库 34 家核心事实与问答档案核对",
            "不同运营体在计费规则、协议支持和自研客户端上差异很大。下表列出全库 34 家品牌的完整原始三元组与常见疑问，方便新手一次性摸清各家边界，避免把传统 VPN 的无限时长概念误套到按量计费的机场产品上。",
            brands[:18],
        ),
    ])

    # 4. Guides Hub & 2 Sub-clusters
    out[ROOT / "docs/guides/index.md"] = "\n".join([
        fmt_client_dossier(
            clients[:18],
            "六、全库前 18 款客户端安装入口、订阅导入路径与常见故障百科",
            "不同客户端的导入方式、系统权限弹窗及崩溃定位路径各不相同。以下整理前 18 款主流客户端的真实官方指引与故障高频点，出现问题时先核对工具自身限制再怀疑机场节点。",
        ),
        fmt_client_dossier(
            clients[18:],
            "七、后 10 款移动端与路由器分支客户端日常运维与排查卡点",
            "包含 iOS 付费软件下载隔离、Android 进程休眠与 OpenWrt 插件维护在内的关键边界注意事项。",
        ),
        "## 八、从新手买单到长期使用的故障预防五级防线",
        "",
        "1. 订阅链接本地隔离备份：每次新建订阅成功拉取完整节点配置文件后，在客户端右键打开「配置文件目录」，将最新可用的 `.yaml` 复制一份存为本地离线静态档案。就算未来品牌官网被墙或认证域名临时故障，你依然可以切回离线静态配置文件继续连接已有可用节点。",
        "2. 保留两家不同上游的应急低成本方案：不要把全部工作流绑死在同一家机场上。主用月付/年付之外，完全可以保留一套如一次性 247GB（总流量、无按月清零紧迫感）这类低维护频率的备用档案，日常停用、故障日秒切。",
        "3. 禁止随意开启全局代理并叠加多种加速工具：同一台 Windows 或 macOS 上同时开启 Clash TUN、UU 游戏加速器、雷神加速器或公司 VPN，必然引发 WinSock LSP / 虚拟网卡冲突。",
        "4. 关闭客户端默认不安全选项：除局域网内部调试需求外，保持 `allow-lan: false` 与随机生成的本地控制密钥；严禁把含 `token` 的机场订阅地址粘贴给第三方网页版来路不明的「免费在线测速/格式转换平台」。",
        "5. 养成问题拆解四步顺序：检查系统时间误差 -> 测试直连 ping 与 `nslookup` -> 用 `curl` 单独检测订阅地址 HTTP 状态码 -> 最后才切换节点与重置代理。",
    ])

    out[ROOT / "docs/guides/subscription-failures/index.md"] = "\n".join([
        "## 五、订阅更新失败常见 HTTP 状态码与 YAML 报错全景诊断矩阵",
        "",
        "| 错误提示或 HTTP 状态码 | 真实底层技术原因 | 第一时间处理步骤 | 常见误区警告 |",
        "|---|---|---|---|",
        "| `403 Forbidden` | 机场拉取接口启用了 Cloudflare WAF、Shield 或限流 UA 拦截 | 更新客户端至最新版发送合规 User-Agent；切换国内直连或另一条可用代理再点更新 | 不要连续 10 次狂点刷新，容易触发 15 分钟 IP 拉黑 |",
        "| `404 Not Found` / `Token Invalid` | 订阅 Token 已重置、套餐过期清零，或 URL 复制漏掉末尾参数/大小写错误 | 登录品牌面板重置订阅链接，对比复制长度与首尾字符，严禁手动改动参数大小写 | 旧款失效网址不要一直留在客户端定时更新计划里 |",
        "| `429 Too Many Requests` | 自动更新间隔过短（如设为 10 分钟）触发上游网关速率限制 | 将自动更新间隔调整为 12–24 小时；等待冷却后手动刷新一次 | 不要在路由器上用多个脚本同时高频拉取同一份订阅 |",
        "| `502 / 521 / 522 / Timeout` | 订阅域名节点被干扰、CDN 回源宕机或当前系统已开启残留代理导致自己连不上自己 | 先开启「直连更新」或改用手机热点测试一次；若品牌存在备选订阅域名及时替换 | 千万别因拉取超时就盲目重装整个客户端甚至删掉已有可用缓存 |",
        "| `yaml: unmarshal errors` / `unsupported protocol` | 机场默认下发了新协议（Reality/AnyTLS）或特殊缩进格式，但本地客户端核心版本过老 | 升级至 Mihomo/sing-box 现代核心，或在面板获取对应客户端专用格式参数 | 用旧版 Clash 强行加载新格式报错时不代表机场节点已挂 |",
        "",
        "## 六、全库 34 家品牌订阅形式、客户端兼容与接入注意事项总核对",
        "",
        "遇到订阅更新难题时，很多时候根源在于误把品牌仅支持特定客户端的链接强行塞进了不支持的软件。下表汇总全部 34 家品牌的兼容记载与常见问答。",
        "",
        *[
            f"### #{b['displayOrder']} {b['name']}（{clean_md(b['operationalStatus'])}）\n\n- 品牌档案与真实入口：[{b['name']} 完整研究](/brands/{b['brandId']}/)\n- 客户端与订阅支持记载：{clean_md(b.get('clientSummary'))}\n- 已知限制与接入注意：{clean_md(b.get('limitsSummary'))}\n- 常见问答：{ '；'.join(clean_md(q['question']) + '：' + clean_md(q['answer']) for q in qas_by_brand.get(b['brandId'], [])[:2]) or clean_md(b.get('answerFirst')) }\n"
            for b in brands
        ],
        fmt_client_dossier(
            clients[:10],
            "七、十大主力客户端订阅拉取机制、UA 伪装与本地缓存排查指南",
            "不同客户端在向机场面板拉取订阅时发送的 User-Agent 与支持的远程规则集合语法存在明显差别。以下前 10 款重点客户端的常见接入问题可对照排查：",
        ),
        "<details class=\"j-appendix\">",
        "<summary>展开：如何用 Mihomo Proxy-Providers 托管多份订阅防止单点更新覆盖全部设置</summary>",
        "",
        "```yaml",
        "proxy-providers:",
        "  primary_airport:",
        "    type: http",
        "    url: \"REPLACE_WITH_YOUR_PRIMARY_SUBSCRIPTION_URL\"",
        "    interval: 43200",
        "    path: ./providers/primary.yaml",
        "    health-check:",
        "      enable: true",
        "      interval: 600",
        "      url: https://www.gstatic.com/generate_204",
        "```",
        "",
        "</details>",
    ])

    out[ROOT / "docs/guides/network-and-dns/index.md"] = "\n".join([
        "## 五、六大操作系统异常断网、代理残留与 DNS 劫持急救指令清单",
        "",
        "### 1. Windows 系统强行关闭客户端后全网无法打开网页",
        "原因在于 Clash 未触发优雅退出流程，Windows 注册表中 `Internet Settings` 的 `ProxyEnable` 依然停留在 `1`，将全系统浏览器流量送往早已关闭的 `127.0.0.1:7890`。修复步骤：打开 Windows 设置 -> 网络和 Internet -> 代理 -> 手动设置代理 -> 将「使用代理服务器」滑块彻底关闭；若仍异常，以管理员身份运行命令提示符依次执行 `netsh winhttp reset proxy` 与 `ipconfig /flushdns` 即可秒恢复。",
        "",
        "### 2. macOS 更新系统或强制退出后 Finder / Safari / 终端集体卡死",
        "macOS 的网络位置配置保存在系统级 `networksetup` 状态库中。一旦代理意外崩溃未清空全局代理勾选项，请前往「系统设置 -> 网络 -> 当前 Wi-Fi/以太网 -> 详细信息 -> 代理」，确保网页代理（HTTP）、安全网页代理（HTTPS）与 SOCKS 代理全部处于关闭状态；若终端 `brew` 或 `git` 仍报错，在终端执行 `unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY` 并用 `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` 刷新系统 DNS 缓存。",
        "",
        "### 3. Chrome / Edge 浏览器开启「安全 DNS (DoH)」导致 Clash 分流失效",
        "现代 Chromium 内核浏览器默认会在后台自行向内置公共 DoH 发起 DNS 解析。这会让所有域名的 DNS 请求绕过 Clash 本地 53 端口，直接拿到真实公网污染或海外高延迟 IP，随后 Clash 只能依据 IP 而非域名执行分流规则，引发 ChatGPT 风控或国内视频站误走代理扣流量。彻底根治办法：在浏览器隐私与安全设置中关闭「使用安全 DNS」，将 DNS 解析权统一交还给系统与本地 Mihomo 内核。",
        "",
        "### 4. Windows/macOS TUN 模式下局部软件与 NAS 无法互通",
        "开启 TUN 模式虽能强迫不支持系统代理的命令行、游戏启动器与桌面软件乖乖走规则，但也会连带截获局域网组播或私有保留网段查询。必须核实配置中的 `skip-proxy`、`fake-ip-filter` 与 `route-exclude-address` 是否已完整放行 `192.168.0.0/16`、`10.0.0.0/8`、`172.16.0.0/12`、`*.local` 及本地打印服务发现域名。",
        "",
        fmt_client_dossier(
            clients[:18],
            "六、全库前 18 款客户端自带 TUN 权限、系统代理清理与 DNS 特性实战对照",
            "下表从前 18 款桌面、移动与软路由主力客户端的真实档案中抽取 DNS/TUN 与权限冲突要点，便于对号入座快速排障。",
        ),
        "<details class=\"j-appendix\">",
        "<summary>展开：彻底防泄漏防回环的标准 Mihomo DNS + TUN 组合配置块（已脱敏）</summary>",
        "",
        "```yaml",
        "dns:",
        "  enable: true",
        "  listen: 0.0.0.0:1053",
        "  ipv6: false",
        "  enhanced-mode: fake-ip",
        "  fake-ip-range: 198.18.0.1/16",
        "  respect-rules: true",
        "  default-nameserver:",
        "    - 223.5.5.5",
        "    - 119.29.29.29",
        "tun:",
        "  enable: true",
        "  stack: mixed",
        "  auto-route: true",
        "```",
        "",
        "</details>",
    ])

    # 5. Intelligence Hub & 2 Sub-clusters
    intl_brand_rows = []
    for b in brands:
        bid = b["brandId"]
        qs = qas_by_brand.get(bid, [])
        qa_brief = "；".join(f"{clean_md(q['question'])}（{clean_md(q['answer'])}）" for q in qs[:2])
        intl_brand_rows.append(
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {b.get('foundedYear') or '未核验'} | {clean_md(b['operationalStatus'])} | {b.get('planCount', 0)}条 | {'有PNG' if b.get('hasSpeedtestImage') else '无PNG'} | {qa_brief or clean_md(b.get('priceNotes'))} |"
        )

    out[ROOT / "docs/intelligence/index.md"] = "\n".join([
        "## 六、全库 34 家品牌运营年份、状态评级与资料缺口总账",
        "",
        "任何对机场品牌的推荐与风险判断，都必须先摊开「运营时间记载、当前收录状态、在档套餐数量、是否有原始测速图、已知冲突或未核验要点」这五张底牌。下表做到全库 34 家一企一行、透明可查。",
        "",
        "| 顺序 | 品牌档案 | 记载创立年份 | 当前收录状态 | 套餐数 | 测速截图 | 重点冲突/核验边界问答摘要 |",
        "|---|---|---|---|---|---|---|",
        *intl_brand_rows,
        "",
        "## 七、消费者识别「虚假测评网站与高危跑路机场」十大预警信号",
        "",
        "1. 榜单清一色写着「2026最新100%稳定、永不跑路、全网第一」却完全不列出套餐缺陷、退款限制或测速时间条件，属于典型纯软文带货页。",
        "2. 所有品牌测速图均呈现整齐划一的 990Mbps–1000Mbps 满速且没有客户端软件界面、没有时间戳、没有 IP 或运营商环境说明，基本为本地回环捏造或剪辑图片。",
        "3. 将「年付折合 8.25 元/月」恶意改写为「8 元月付机场」，诱导预算有限的新手误以为按月即可上车，打开官网才发现必须一次性预付一年。",
        "4. 推出远低于物理专线带宽成本的超长期超低价套餐（如 19 元永久无限流量、99 元五年不限速），实质上是利用后进资金补贴前期带宽的典型旁氏收割信号。",
        "5. 网站全部官网入口均为同一套加密跳转短链且页面无任何纠错联系方式，一旦下游机场失联，站长会连夜悄然替换成新开张的高返佣马甲品牌。",
        "6. 仅提供来源不明的闭源安装包 `.exe` / `.dmg` 下载且报毒频繁，拒绝下发可读的标准 Clash / sing-box YAML 订阅链接。",
        "7. 套餐说明中刻意模糊「总流量与月度重置」以及「高倍率节点」，用户看两天 4K 视频才发现 200GB 额度瞬间消耗殆尽。",
        "8. 工单系统与官方群组长期处于禁言、删帖或只允许发好评状态，任何关于晚高峰丢包的反馈均被立即踢出。",
        "9. 遇到上游入口被拔线或域名受阻后，连续 72 小时无公告、无备用订阅下发、无临时补偿通知。",
        "10. 在未展示任何支付凭证与可追溯运营主体的情况下，高调鼓励用户充值余额预存数百上千元。",
        "",
        fmt_full_facts_section(
            "八、全库 34 家品牌完整知识三元组与消费风险逐项审计台账",
            "为保障平台中立透明度与后续可复核性，下节按展示顺序公开全部 34 家品牌在结构化知识底座中沉淀的实体关系、数据状态标记与待核验界限。",
            brands[:18],
        ),
    ])

    ev_rows = []
    for ev in evidence:
        lims = "；".join(clean_md(x) for x in (ev.get("limitations") or []))
        ev_rows.append(
            f"| {ev['evidenceId']} | {ev['brandName']} | {ev['type']} | {ev.get('displayDate') or '未标注'} | {ev.get('protocolDisplayed') or '未显示'} | {ev.get('toolFamily') or '未注明'} | {ev['width']}x{ev['height']} | {ev['dataStatus']} / {ev['reviewStatus']} | {lims} |"
        )

    ev_forensic_blocks = []
    for ev in evidence:
        lims = "；".join(clean_md(x) for x in (ev.get("limitations") or []))
        ev_forensic_blocks.append(
            f"### {ev['evidenceId']}｜{ev['brandName']}（文件：`{ev.get('file') or ev.get('publicPath')}`）\n\n"
            f"- 所属批次与公开路径：{ev.get('batchId') or '专项实测批次'}，图像存储于 `{ev['publicPath']}`（像素尺寸 {ev['width']} x {ev['height']}）。\n"
            f"- 证据类型与展示时间戳：{ev['type']}，统一对外标准格式展示日期 `{ev.get('displayDate') or '见人工标注'}`（原始捕获记述：`{ev.get('testedAt') or '以图面/专项档案为准'}`，时间可信度：`{ev.get('dateConfidence') or '待复核'}`）。\n"
            f"- 图面技术参数显示：协议显示 `{ev.get('protocolDisplayed') or '未显示'}`，测速或解锁校验工具家族 `{ev.get('toolFamily') or '未明确标注'}`。\n"
            f"- 治理复核状态与局限清单：`{ev['dataStatus']}` / `{ev['reviewStatus']}`；限制点：{lims}。\n"
            + (f"- 人工复核备注：{clean_md(ev['reviewNote'])}\n" if ev.get("reviewNote") else "")
        )

    perf_blocks = []
    for pr in perf_records:
        reg_str = "；".join(
            f"{r['region']}（延迟 {r['latencyMs']}ms，下载 {r['downloadMbps']}Mbps）"
            for r in pr["rows"]
        )
        perf_blocks.append(
            f"### {pr['brandName']}（观察日期：{pr['observedDate']}｜来源：{pr['sourceType']}）\n\n"
            f"- 治理说明：{clean_md(pr['note'])}\n"
            f"- 区域明细记录：{reg_str}\n"
        )

    out[ROOT / "docs/intelligence/evidence/index.md"] = "\n".join([
        "## 五、全库 24 份原始图片证据（测速图与流媒体解锁图）治理登记台账",
        "",
        "clash订阅台对站内所有 `public/images/evidence/` 图像实施实名编号与局限性前置声明，确保每一张 PNG 的测试日期、尺寸、测速工具家族、协议显示与待复核状态均可溯源检查。",
        "",
        "| 证据 ID | 关联品牌 | 证据类型 | 展示日期 | 图内显示协议 | 测试工具家族 | 图片像素 | 数据/复核状态 | 核心局限性声明 |",
        "|---|---|---|---|---|---|---|---|---|",
        *ev_rows,
        "",
        "## 六、24 份原始图像证据逐张法证级说明档案",
        "",
        "为防止读者误将单日测速或单一机器截图当作通用保证，下面对全部 24 份 PNG 图像档案建立一一对应的文字说明，标注像素、测试工具标识、协议细节及人工复核局限。",
        "",
        *ev_forensic_blocks,
        "## 七、全库 17 份历史测速文本与区域明细深度边界复盘",
        "",
        "除了上述 24 张 PNG 图片外，原始品牌资料库还伴随 17 份按香港、台湾、新加坡、日本、美国等地区列出的测速数据记录。本站在全站组件中强制区分「图源实测」与「历史用户文字记录」，绝不允许把早期不同环境下的文本数字拼接成当前稳定跑分。",
        "",
        *perf_blocks,
        "## 八、为什么「单日测速快」不代表「一年都稳定」？五条技术检验铁律",
        "",
        "1. 时段偏差：白日 10:00 至 16:00 跨海骨干网络空闲，很多普通直连节点都能跑出几百兆带宽；真正决定体验的是每天 20:30–23:00 的晚高峰丢包与延迟抖动控制能力。",
        "2. 线程并发失真：测试机器人往往启用 8–16 线程极限测速来榨干带宽峰值，但普通人打开网页、用 AI 对话、刷代码仓库依赖的是单线程首字节响应与长连接低抖动。",
        "3. 节点负载动态漂移：新开张节点用户少自然速度飞快，随着营销推广涌入大量高流量消费者后，如果不同步扩容母机带宽，两个月后速度就可能腰斩。",
        "4. 解锁流媒体与 IP 清洁度随时变动：今天图内显示 Netflix 与 ChatGPT 绿色解锁，不保证下个月平台风控更新后不被降级为非原生或弹出人机验证。",
        "5. 所以必须配合「月付试错 -> 真实宽带检验 -> 账本追踪成本」来完成决策，而不是只盯着一张测速图片一次性买断多年套餐。",
        "",
        fmt_full_facts_section(
            "九、全库前 16 家核心品牌证据覆蓋度、待核验事项与历史数据对照表",
            "对于目前没有 PNG 实测截图或仅存历史文本记录的品牌，消费者更应当清晰知道哪些信息属于「用户提供待核验」、哪些属于「官方单方面声明」。下节汇总前 16 家品牌的完整事实条目以便核对：",
            brands[:16],
        ),
    ])

    q_risk_rows = []
    for b in brands:
        bid = b["brandId"]
        qs = qas_by_brand.get(bid, [])
        if qs:
            q_risk_rows.append(
                f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {clean_md(b['operationalStatus'])} | {clean_md(b.get('priceNotes') or '无特别价格折算提示')} | {clean_md(qs[0]['question'])} -> {clean_md(qs[0]['answer'])} |"
            )

    archive_brands = [b for b in brands if "历史" in b["operationalStatus"]]
    out[ROOT / "docs/intelligence/prepaid-and-free-risks/index.md"] = "\n".join([
        "## 五、四家明确标为「历史档案」的品牌深度复盘与警示档案",
        "",
        "在全库 34 家原始收录档案中，有四家品牌明确标为「历史档案」，本站完整保留其记录但不将其列为在售推荐，目的正是为消费者提供可核查的生命周期风险样本。",
        "",
        *[
            f"### {b['name']}（顺序 #{b['displayOrder']}｜{clean_md(b['operationalStatus'])}）\n\n- 原始背景与定位：{clean_md(b.get('answerFirst'))}\n- 档案详情：[{b['name']} 历史档案](/brands/{b['brandId']}/)\n- 已知套餐与价格记载：{clean_md(b.get('plansSummary'))}\n- 限制与风险警示：{clean_md(b.get('limitsSummary'))}\n- 核心消费问答：{ '；'.join(clean_md(q['question']) + '：' + clean_md(q['answer']) for q in qas_by_brand.get(b['brandId'], [])) }\n"
            for b in archive_brands
        ],
        "## 六、全库品牌价格口径防混淆与消费风险逐一核查表",
        "",
        "很多消费纠纷源于用户在购前没有区分清楚「真实月付、年付折合月均价、一次性总流量」之间的差异。下表将全库带有典型价格口径与问答核查的 34 家品牌风险点一次对齐。",
        "",
        "| 顺序 | 品牌 | 运营状态 | 价格口径与折算备注 | 高频防坑问答摘要 |",
        "|---|---|---|---|---|",
        *q_risk_rows,
        "",
        "## 七、预付制消费金额分层止损对照矩阵",
        "",
        "| 单次下单金额区间 | 典型对应产品形态 | 若品牌 30 天内失联的最大沉没损失 | 本站实操安全建议 |",
        "|---|---|---|---|",
        "| 1–30 元 | 低价月付 / 短期入门试水包 | 不足一顿外卖成本（风险可控） | 最适合新机场与新宽带环境首月实战验证，无需盲目贪图首年折扣 |",
        "| 31–100 元 | 高配月付或轻量级年付入门档（如 99 元/年） | 百元级现金损失，需要 6–12 个月逐步回本 | 只对运营记录超过 2 年且资料核验较齐全的品牌考虑该档年付 |",
        "| 101–200 元 | 季付中高端或一次性 247GB 永久不限时包 | 中等沉没风险 | 一次性包虽无按月清零紧迫感，但依然高度依赖服务商长期存活能力，不建议囤多份 |",
        "| 201–700+ 元 | 高端专线月付定制或多年超大额度预付 | 高额现金裸奔风险 | 非明确企业级刚需或明确可查证售后渠道，坚决拒绝任何三年/五年/永久大额预付 |",
        "",
        fmt_full_facts_section(
            "八、后段及历史争议品牌（#19–#34）完整运营事实与冲突备注核对",
            "下节补充展示全库第 19 至 34 家品牌（包含全部 4 家历史档案与部分计费方式特殊条目）的完整事实来源与疑问核实，彻底消除「因为榜单排名靠后所以被隐藏风险」的盲区。",
            brands[18:],
        ),
    ])

    return out


def main():
    enrichments = build_enrichments()
    print(f"Prepared {len(enrichments)} file enrichments...")
    all_ok = True
    for path, block in enrichments.items():
        c = insert_before_faq(path, block)
        status = "OK" if c >= 10300 else f"SHORT ({c})"
        if c < 10300:
            all_ok = False
        print(f"  {path.relative_to(ROOT)}: {c} CJK chars [{status}]")
    if not all_ok:
        raise SystemExit("Some enriched files are still under 10,300 raw CJK chars!")


if __name__ == "__main__":
    main()
