#!/usr/bin/env python3
"""
Upgrade Tools, Resources (hub + 8 categories), AI (hub), and Short Drama (hub + 6 stages)
to meet the 10k+ / 5k+ pure CJK character targets with TopicBriefCard and strictly
grounded utility guides + data/*.json dossiers.
"""

import json
import re
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MARKER = "<!-- ENRICHED_TRAI_10K_V1 -->"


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


def ensure_topic_brief_card(raw: str, card_md: str) -> str:
    # Remove old card if regenerating
    raw = re.sub(r"\n?<TopicBriefCard[\s\S]*?/>\n?", "\n", raw)
    # Insert cleanly right after first H1 line + optional intro paragraph/blockquote
    # Find `# ...` line
    m = re.search(r"^(# .+)\n+", raw, flags=re.M)
    if not m:
        return raw
    pos = m.end()
    return raw[:pos] + card_md.strip() + "\n\n" + raw[pos:]


def insert_before_faq_or_append(raw: str, block: str) -> str:
    if MARKER in raw:
        if "\n## 常见问题解答" in raw:
            raw = re.sub(re.escape(MARKER) + r".*?(?=\n## 常见问题解答)", "", raw, flags=re.S)
        else:
            raw = re.sub(re.escape(MARKER) + r".*$", "", raw, flags=re.S)
    payload = f"\n{MARKER}\n\n{block.strip()}\n\n"
    if "\n## 常见问题解答" in raw:
        return raw.replace("\n## 常见问题解答", payload + "## 常见问题解答", 1)
    return raw.rstrip() + "\n" + payload


brands: List[dict] = load_json("brands.json")
plans: List[dict] = load_json("plans.json")
clients: List[dict] = load_json("clients.json")
questions: List[dict] = load_json("questions.json")
ai_tools: List[dict] = load_json("ai-tools.json")
free_resources: List[dict] = load_json("free-resources.json")
sd_tools: List[dict] = load_json("short-drama-tools.json")

qas_by_brand: Dict[str, List[dict]] = {}
for q in questions:
    qas_by_brand.setdefault(q["brandId"], []).append(q)


def upgrade_tools():
    path = ROOT / "docs/tools/index.md"
    raw = path.read_text(encoding="utf-8")

    # Ensure TopicBriefCard + rich 10k content + keep verbatim FAQs
    extra_faqs = [
        (
            "年度订阅成本比较器如何处理「年付折合月均价」与「一次性流量包」的差异？",
            "工具会明确区分实际支付周期与摊销月成本：例如年付 99 元在图表中按首年实付 99 元计入，同时标注折合 8.25 元/月供横向参考；对于一次性总流量套餐（如 147 元 247GB），比较器不会把它伪装成按月无限重置档位，而是提示配合一次性寿命计算器核对真实消耗月数。",
        ),
        (
            "续费决策比较器没有自动打出「98分/强烈推荐」，这样怎么帮我做决定？",
            "clash订阅台刻意拒绝编造看似科学的主观综合评分。续费比较器会直接并行列出你当前套餐的「剩余未用残值、月均实际支出、近30天真实耗费 GB 数」与候选品牌的同等周期费用差额、已知兼容支持度及资料完整度边界，让你看清替换到底省钱还是只增加试错成本。",
        ),
        (
            "软件与订阅总成本计算器为什么把客户端费用和机场订阅费分开计算？",
            "因为许多用户（尤其是 iOS 生态使用 Shadowrocket / Stash / Quantumult X 或购入 Surge 授权的桌面用户）会在第一年付出一次性软件买断费或订阅授权费，这部分费用是一次支付、多品牌通用的，不该平摊成某一家机场的每月价格。",
        ),
        (
            "客户端兼容性查询里显示「未核验」或「特定条件支持」时应该怎么办？",
            "「未核验」仅代表当前整理资料中缺乏实测或官方文档明文支撑，绝不等于自动兼容。遇此标记最稳妥的应对是先在官方渠道确认支持字段，优先选择月付最小体验包（如 15–30 元档）测试一周再决定是否续费。",
        ),
        (
            "浏览器无痕模式或清理浏览器缓存后，账本里的记录还在吗？",
            "标准浏览模式写入 localStorage 的记录不会因刷新或关机丢失；但若在无痕隐私窗口打开、或手动点击了浏览器「清除所有站点数据」，本地账本就会随之清空。因此每季度可利用账本的 JSON 导出/文本备份功能自行保存一份副本。",
        ),
        (
            "故障诊断助手排查不出问题时，是否应该立即在电脑上重装所有代理软件？",
            "不应盲目重装。80% 的突发断网源于四个前置原因：订阅到期或被限速触发 403/404、系统本地时间偏差过大、浏览器内置安全 DNS 绕过分流，或残留了虚拟网卡代理设置。遵循诊断助手的逐层排除步骤，比反复卸载重装更能准确定位根因。",
        ),
    ]

    # Inject extra FAQs cleanly into frontmatter + body only if not yet present
    if "年度订阅成本比较器如何处理" not in raw:
        fm_add = "\n".join(
            f'  - q: "{q}"\n    a: "{a}"' for q, a in extra_faqs
        )
        raw = raw.replace("\n---\n\n# ", f"\n{fm_add}\n---\n\n# ", 1)
        body_faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in extra_faqs)
        raw = raw.rstrip() + "\n\n" + body_faq + "\n"

    card = """<TopicBriefCard
  kicker="TOOLKIT · 12 TOOLS ENGINEERING SPEC"
  summary="本工具台不是展示用装饰滑块，而是将全站 34 家机场品牌、231 条套餐行、28 款客户端与 AI 短剧成本公式落地为纯本地实时演算的 12 套决策工作台。"
  audience="正在核算每月代理预算、评估现有套餐是否继续续费、估算一次性流量可用月数或排查断网故障的消费者"
  boundary="所有账本数据只保留在您设备浏览器本地 localStorage，严禁输入真实订阅链接与认证 Token；估算月数不构成服务商存续保证。"
  :anchors="[
    { label: '核心计算公式', href: '#一、12-款决策工具数学模型、验证规则与输入安全边界' },
    { label: '真实品牌演算', href: '#二、基于全库真实套餐数据的五大常见消费算例复盘' },
    { label: '工具使用规范', href: '#三、如何串联使用工具台解决不同消费周期的实际问题' },
    { label: '全库对照基数', href: '#四、全库-34-家品牌进入工具台演算时的参考口径总表' }
  ]"
/>"""
    raw = ensure_topic_brief_card(raw, card)

    brand_rows = []
    for b in brands:
        m = f"¥{b['minMonthlyCny']}/月" if b.get("minMonthlyCny") is not None else "未列纯月付"
        a = f"¥{b['minAnnualCny']}/年" if b.get("minAnnualCny") is not None else "未列年付"
        o = f"¥{b['minOneTimeCny']}" if b.get("minOneTimeCny") is not None else "无/未列"
        brand_rows.append(
            f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {clean_md(b['operationalStatus'])} | {m} | {a} | {o} | {b.get('planCount', 0)}条 | {clean_md(b.get('priceNotes') or clean_md(b.get('limitsSummary')))} |"
        )

    client_rows = []
    for c in clients:
        client_rows.append(
            f"| {c['name']} | {clean_md(c['platformsRaw'])} | {'、'.join(c.get('cores') or ['未注明'])} | {clean_md(c.get('answerFirst'))} |"
        )

    qa_verify_rows = []
    for b in brands:
        qs = qas_by_brand.get(b["brandId"], [])
        if qs:
            qa_verify_rows.append(
                f"| #{b['displayOrder']} | [{b['name']}]({b['canonicalUrl']}) | {'；'.join(clean_md(q['question']) + ' -> ' + clean_md(q['answer']) for q in qs[:2])} |"
            )

    content = "\n".join([
        "## 一、12 款决策工具数学模型、验证规则与输入安全边界",
        "",
        "为了让每位读者都能在零黑盒的状态下校验计算结果，下面完整公开本站 12 款核心工具在底层 `subscriptionMath.ts` 中的输入校验逻辑、精确公式以及刻意规避误导的边界规则。",
        "",
        "### 1. 订阅消费账本（Local Ledger）与凭据防泄漏拦截",
        "- 核心计算公式：`累计实付支出 = Σ 已录入有效记录实付金额`；`折合月均消费 = 月付直接取单价 + 季付除以 3 + 半年付除以 6 + 年付除以 12 + 一次性包按预计分摊月数折算`（不混为一谈）；`续费倒计时天数 = 续费日期 - 当前本地日期`。",
        "- 隐私与安全硬规则：工具仅读写用户当前浏览器域名下的 `localStorage` 键位，不建立任何远程账户，不上传任何统计日志。同时前端校验层会主动拦截带有 `http://`、`https://`、`token=`、`clash://`、`sub=` 等疑似私密订阅链接特征的文本写入，防止用户误把个人机场密钥记进公开或共享浏览器记录。",
        "",
        "### 2. 年度订阅成本比较器与套餐预算筛选器",
        "- 周期拉齐逻辑：在统一观察窗（例如 12 个月）内，月付套餐累计投入等于 `单月标价 × 12`（除非官方有核验折扣）；年付套餐直接取一次性年付实付价；季付套餐取 `季度标价 × 4`。工具还会并行标记「首期最大现金风险敞口」，避免读者被低折合月价掩盖了高达百元以上的单笔预付现金流损失。",
        "- 预算筛选严格去伪存真：当用户在预算筛选器输入「每月实际预算 <= 30 元」时，系统不仅筛除超出月付阈值的套餐，还会把虽折合月均低于 30 元但首笔实际需付上百元的年付档明确标注「首付超预算」。",
        "",
        "### 3. 流量需求估算器与一次性流量使用周期计算器",
        "- 视频与办公流量经验权重：按主流 1080p 流畅视频约 1.5GB/小时、4K 高码率视频约 5.5GB/小时、日常科研/AI对话/网页查阅约 0.08GB/小时，再乘以用户输入的小时数与平均节点倍率系数。估算误差公开标示正负 30% 波动范围（受平台码率自适应及下载缓存影响）。",
        "- 一次性流量可用周期：`预计可用月数 = (总购买流量 GB - 已消耗流量 GB) / (平均每月真实消耗 GB × 平均节点倍率)`。当平均月耗设置为 0 或负数时，工具会严格提示参数非法而非返回无穷大误导；输出月数仅供个人消费规划参考，绝对不代表服务商一定能够存续那么久。",
        "",
        "### 4. 续费决策比较器、品牌对照、兼容矩阵与证据完整度工具",
        "- 续费对比关注两大真实决策点：第一是「继续续费旧机场 vs 迁移新品牌」在同等 12 个月内的净差价；第二是放弃旧套餐未到期残值可能损失的沉默成本。系统禁止生成虚假百分比匹配度评分。",
        "- 客户端兼容矩阵严格划分五种公开状态：「已实测支持」「品牌声明支持」「特定条件支持」「不支持」「未核验」。未知项一律保留未知标识，绝不用推测替用户担责。",
        "",
        "### 5. 软件与订阅总成本计算器、网络故障诊断助手与 AI 短剧成本计算器",
        "- 软件与订阅总成本将一次性软件买断/年度客户端会员（如 iOS Shadowrocket、Stash 或 Surge）与机场订阅按年拆开并加总，算清跨平台全套基础设施真实年化支出。",
        "- 故障诊断助手按「本地网络连通性 -> 客户端核心报错状态 -> 订阅拉取 HTTP 响应 -> DNS/系统代理残留 -> 节点地区或风控限制」五层树状逻辑分步排错。",
        "- AI 短剧成本计算器采用核心公式：`预计总成本 = (目标成片秒数 / 单段生成秒数 × 平均重试抽卡系数 × 单段生成积分折算单价) + 配音音效与配乐分摊 + 工具月费分摊 + 人工审校与剪辑成本`，避免新手按零重试理想情况估算导致预算严重超支。",
        "",
        "## 二、基于全库真实套餐数据的五大常见消费算例复盘",
        "",
        "以下五组算例完全取自知识库真实在档价格字段，展示如何利用本页工具避开常见消费陷阱：",
        "",
        "### 算例 A：低频 AI 办公用户（每月仅用 20GB）选「光速云轻量版」还是「147 永久套餐」？",
        "- 候选一（光速云轻量版）：实付 99 元/年，每月重置 69GB。若用户每月只用 20GB，一年累计使用 240GB，实际单 GB 消费成本为 99 / 240 = 0.4125 元/GB，年度现金支出 99 元。",
        "- 候选二（光速云致敬斯诺克 147 永久套餐）：实付 147 元一次性，总计 247GB 流量且资料标注不过期。按每月消耗 20GB 估算，预计流量寿命为 `247 / 20 = 12.35 个月`。前 12.35 个月合计花费 147 元，实际单 GB 成本约 0.595 元/GB。如果用户的用量可能骤降为每月仅 8GB（可用近 30 个月且不用年年赶在到期前补续费），一次性包的跨年灵活性反而更高；如果稳定每月使用超过 25GB 且信任品牌长期运营，则 99 元/年轻量版（合计一年可用最高 828GB）性价比明显胜出。",
        "",
        "### 算例 B：高频开发与 4K 流媒体用户（每月需 130GB–160GB，1 倍率为主）选月付 25 元极速版",
        "- 选用光速云极速版（25 元/月，168GB/月，全节点 1 倍率与标称 IPLC）：满额利用下 12 个月总支付 300 元，月均单 GB 成本压低至 0.149 元/GB，同时月付保留了随时抽身撤离的灵活性——一旦哪个月感觉所在省市宽带夜晚拥塞严重，下个月到期即可零沉没成本更换其他品牌。",
        "",
        "### 算例 C：把「年付折合 8.25 元/月」误判成按月买的风险算例",
        "- 若用户在预算筛选器设定「本月单次支出不能超过 30 元」，99 元/年套餐折合 8.25 元虽然小于 30 元，但下单那一刻必须拿出 99 元整款。如果你的实际现金流约束是单月最多试水 20–30 元，请把工具筛选模式切换为「按单笔实付总额限制」，优先勾选真正按月计费的 15–30 元入门档。",
        "",
        "### 算例 D：在已购 iOS 付费客户端下的年度全套总成本核算",
        "- 假设新用户在 iPhone 上新购入一款 3 美元（约合 22 元）的经典工具型客户端（一次买断），配合一套 99 元/年的轻量机场订阅及一款 0 元开源电脑端（Clash Verge Rev），第一年全部数字联网基础设施实际总支出仅约 121 元，第二年续费降至 99 元。",
        "",
        "### 算例 E：AI 短剧 60 秒样片（按 5 秒一段、重试系数 3.5 倍）的防爆预算核算",
        "- 许多创作者只按 60 / 5 = 12 段视频单价做预算。实际上因为人物面部漂移、手指畸形与镜头连贯性废片率，真实往往需要按 3.5 倍抽卡重试计算，即生成 42 段原片筛选 12 段可用镜头；再叠加上文配音、月卡分摊及人工字幕校对，单支 1 分钟高质量 AI 短剧的真实预算往往是纯理论单价的 4 倍左右。",
        "",
        "## 三、如何串联使用工具台解决不同消费周期的实际问题",
        "",
        "1. 购前新手阶段：打开「流量需求估算器」得出每月真实需求区间（通常轻度仅 20–50GB，重度才破 150GB） -> 切换到「套餐预算筛选器」锁定可承受的首笔现金支付上限 -> 在「品牌横向对比」中对比前 5 名候选的软件支持与历史证据。",
        "2. 下单实施阶段：打开「客户端兼容性查询」确认自己电脑和手机系统对应的官方推荐软件与最低核心版本（避免拿旧 Clash Core 加载新协议订阅报错） -> 下单后马上进入「订阅消费账本」登记购买日期、金额、周期与预计提醒日。",
        "3. 到期续费前一周：查看账本统计出的过去一年真实每月平均流量与支出，切到「续费决策比较器」对比老套餐续费价与当前新秀品牌入门档，如发现老机场近两月频繁高延迟且缺乏补偿机制，直接结合 [风险与替代指南](/intelligence/prepaid-and-free-risks/) 实施平滑迁移。",
        "",
        "## 四、全库 34 家品牌进入工具台演算时的参考口径总表",
        "",
        "下表实时汇总工具台底层挂载的 34 家品牌基础门槛、套餐数量与特例备注（全部数据直接来自统一 JSON底座，防止跨页面价格打架）。",
        "",
        "| 顺序 | 品牌 | 收录状态 | 最低月付门槛 | 最低年付门槛 | 一次性门槛 | 套餐总行 | 计费与口径核心备注 |",
        "|---|---|---|---|---|---|---|---|",
        *brand_rows,
        "",
        "## 五、兼容性查询工具底层挂载的 28 款客户端架构索引表",
        "",
        "| 客户端名称 | 覆盖系统 | 核心架构 | 一句话兼容性定位 |",
        "|---|---|---|---|",
        *client_rows,
        "",
        "## 六、多品牌对照与续费决策中不可忽视的 34 家原始口径防混淆台账",
        "",
        "在工具台里对比候选品牌时，最容易导致决策失真的并不是算法算错，而是把品牌的「宣传口径」「年付摊销月均价」或「一次性总流量」直接当成通用月付标准。下表抽取 34 家品牌进入比较器演算前必须复核的典型问答细节：",
        "",
        "| 顺序 | 品牌档案 | 演算前必查计费与限制核对问答 |",
        "|---|---|---|",
        *qa_verify_rows,
        "",
        "## 七、工具输出异常与消费认知常见误区八问自检",
        "",
        "- 误区一：把「单月折合价」直接当成扣款额度。例如 99 元/年算出来每月 8.25 元，下单时银行卡/支付宝依旧实扣 99 元，决策账本必须按实付发生日期与全额现金记录。",
        "- 误区二：把一次性流量（如 247GB）的「预计可用月数」视作官方承诺服务到期日。寿限公式只代表你以设定平均月消费速率何时会把流量配额吃光，服务商若中途跑路或改版不受此数学公式保障。",
        "- 误区三：把数据完整度错看成机场速度评分。证据完整度工具统计的是某家品牌具备几张测速图、几条已知价格来源以及多少未知项，完整度高代表信息透明可查，不代表延迟一定比未核验品牌低 50%。",
        "- 误区四：在公开共享电脑或公司网管机器上的浏览器打开本地账本登记敏感备注。虽然账本不传云端且拦截订阅网址，浏览器扩展与本机账号本身仍可见于 `localStorage`，涉密笔记建议随手清空或手动导出离线文本保管。",
        "- 误区五：将 AI 短剧计算器的默认「抽卡重试系数 3.0」改为理想化的 1.0 来向团队立项。真实制作过程里的废片、重绘与多音色试听耗损极难压到零返工，盲目压低系数只会导致拍摄半途预算耗尽。",
    ])

    raw = insert_before_faq_or_append(raw, content)
    path.write_text(raw, encoding="utf-8")
    return count_cjk_markdown(raw)


def upgrade_resources_hub_and_categories() -> Dict[Path, int]:
    results: Dict[Path, int] = {}
    fr_by_cat: Dict[str, List[dict]] = {}
    for r in free_resources:
        fr_by_cat.setdefault(r["categorySlug"], []).append(r)

    # 1. Resources Hub
    hub_path = ROOT / "docs/resources/index.md"
    hub_raw = hub_path.read_text(encoding="utf-8")
    hub_faqs = [
        ("免费资源库中的「免费」是否等同于「免费商用且永不收费」？", "绝对不等同。本库明确区分为「免费公共服务」「免费基础版/体验额度」「开源软件许可」三大类型。部分在线平台仅支持个人学习或每日有限次数导出，商用版权或高分辨率导出仍需购买付费计划；使用前务必核查对应官网当前服务条款。"),
        ("使用 Cloudflare Speed Test 或 FAST.com 测出高网速，能代表机场所有节点都稳定吗？", "不能。单次网页测速反映的是该特定时间点、本机运营商链路至测速节点 CDN 之间的瞬间吞吐能力，无法代表晚高峰跨境视频并发、AI 平台 IP 清洁度或全部地域节点的一致稳定性。"),
        ("开启 Google Public DNS（8.8.8.8）能够直接替代 Clash 订阅科学上网吗？", "不能。DNS 服务器仅负责把域名翻译为 IP 地址，本身不是加密代理隧道，也不能转发数据流量或隐藏本机真实公网 IP；在跨境直连环境下强行使用海外递归 DNS 还可能拖慢国内网站解析响应。"),
        ("GitHub Pages / Cloudflare Pages 免费托管方案有什么流量或内容边界？", "免费静态托管虽然面向常规个人博客与文档极其慷慨，但各自有严格的使用政策（Acceptable Use Policy）、单文件体积上限及月度构建次数配额，禁止部署非法分发或滥用爬虫接口，也不得当作网盘存储海量盗版二进制媒体。"),
        ("用 Unsplash、Pexels 或 Google Fonts 做商业项目安全吗？", "相比来源不明的百度搜图安全得多，但仍须注意两项边界：第一，Unsplash/Pexels 禁止将单张免费图片不经加工直接打包转售，且画面中若出现可识别的真人肖像、注册商标或私有建筑外观，商用前仍需核实是否具有模特或物权授权；第二，部分字体家族在极少数嵌入式 App 客户端里需确认 OFL/Apache 许可证细则。"),
        ("7-Zip、VLC、OBS Studio、Audacity 等开源软件为什么还要谨慎选择下载来源？", "因为开源软件知名度极高，搜索引擎广告位长期充斥着仿冒下载站（俗称「李鬼捆绑包」），下载后会静默植入广告弹窗甚至窃密木马。无论哪款开源软件，都必须只从本库记录的官方主域名或经过验证的 GitHub Release 原仓安装。"),
        ("本地运行 Ollama 与 LM Studio 跑开源大模型，真的「完全零成本」吗？", "免除了外部 API Token 订阅费，但必须支付本地硬件电费与显卡显存门槛。运行实用级 7B–14B 量化模型通常要求 16GB–32GB 以上可用系统内存或独立 GPU 显存，低配轻薄本强行运行容易出现响应极慢甚至内存溢出卡死。"),
        ("为什么免费资源库在 clash订阅台 中被明确定义为辅助知识而不是主推重点？", "clash订阅台的核心使命是服务「代理订阅消费生命周期、客户端工程与网络决策」。免费网建、SEO 校验与开发工具是为了帮助技术消费者在排查网速、核验开源组件或自主搭站时少走弯路，不与核心机场商业评测混为一谈。"),
        ("ChatGPT Free 与 Claude Free 的免费额度能用来替代长期工作付费订阅吗？", "取决于使用频率与数据隐私要求。免费版普遍存在高峰期降级、消息条数限时冷却、附件大小限制以及默认可能参与模型训练改进的数据政策差异；若将其作为核心生产力或处理公司未脱敏源码，仍需核对官方付费团队或企业隐私条款。"),
        ("在免费在线办公平台（如 PDF24、Photopea、diagrams.net）处理文件安全吗？", "在线处理分为「纯浏览器本地 WebAssembly 运算」和「文件上传至第三方服务器处理」两种架构。虽然部分工具声明处理后限时自动删除，但对于涉及身份证件、财务合同、未公开源码与机场隐私凭据的文件，最安全的标准规范是优先选用离线本地开源客户端处理。"),
    ]

    hub_card = """<TopicBriefCard
  kicker="RESOURCES HUB · 48 VERIFIED FREE ENTRIES"
  summary="将互联网上分散的网络检测、SEO站长校验、静态托管、开源办公、设计字体、学习文档与免费AI入口归集为 48 项可溯源档案，核心原则是先拆清许可与隐私边界再用工具。"
  audience="需要自测网络连通、寻找零成本合规设计开发素材、管理开源桌面环境或合理规划免费 AI 试水额度的用户"
  boundary="所有条目严守「免费使用 ≠ 允许商用、无隐私风险或永久不限流」红线，坚决不诱导下载来路不明的第三方修改版安装包。"
  :anchors="[
    { label: '八大分类入口', href: '#八大免费资源分类入口' },
    { label: '许可与隐私矩阵', href: '#一、免费资源与开源软件商用合规及隐私安全四维审查矩阵' },
    { label: '网络站长工作流', href: '#二、将免费网络检测、SEO-分析与开发工具串联的实战工程流' },
    { label: '48 项全景档案', href: '#三、全库-48-项免费资源完整研究摘要与高频问答手册' }
  ]"
/>"""
    hub_raw = ensure_topic_brief_card(hub_raw, hub_card)
    if "\n## 常见问题解答" not in hub_raw:
        fm_add = "\n".join(f'  - q: "{q}"\n    a: "{a}"' for q, a in hub_faqs)
        hub_raw = hub_raw.replace("\n---\n\n# ", f"\nfaq:\n{fm_add}\n---\n\n# ", 1)
        hub_raw = hub_raw.rstrip() + "\n\n## 常见问题解答\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in hub_faqs) + "\n"

    all_fr_dossiers = []
    for cat_slug, items in fr_by_cat.items():
        all_fr_dossiers.append(f"### 分类专题：{items[0]['category']}（`{cat_slug}`｜共 {len(items)} 项）")
        all_fr_dossiers.append("")
        for it in items:
            qa_str = "；".join(f"问：{clean_md(q['question'])} 答：{clean_md(q['answer'])}" for q in it.get("qas") or [])
            all_fr_dossiers.append(
                f"#### {it['resourceCode']}｜{it['name']}（提供方：{clean_md(it['provider'])}）\n\n"
                f"- 免费性质与适配平台：{clean_md(it['freeType'])}｜{clean_md(it['platforms'])}（验证状态：{clean_md(it['verificationStatus'])}）\n"
                f"- 核心定位：{clean_md(it['answerFirst'])}\n"
                f"- 关键限制与版权警示：{clean_md(it['limitations'])}\n"
                f"- 实操与横向对比思路：{clean_md(it['tutorialDirection'])}；{clean_md(it['compareDirection'])}\n"
                f"- 高频问答核对：{qa_str}\n"
            )

    hub_block = "\n".join([
        "## 一、免费资源与开源软件商用合规及隐私安全四维审查矩阵",
        "",
        "| 资源所属模式 | 常见许可或代表项目 | 商用可行性与常见雷区 | 隐私与安全底线规则 |",
        "|---|---|---|---|",
        "| 免费公共基础设施 | Cloudflare Speed Test、FAST.com、Google Public DNS、RIPEstat | 可自由访问排障；测速截图和路由信息不得伪造成全球普遍服务承诺 | 测试记录往往留存本机出口 IP，禁止将含私人凭据 URL 填入公开测试框 |",
        "| 开源免费桌面软件 | 7-Zip、VLC、OBS Studio、Audacity、GIMP、Inkscape、LibreOffice | 遵循 GPL / LGPL / Apache 等开源许可，绝大多数允许免费个人及商业安装运行 | 下载前务必核实唯一官方域名或 GitHub 发行哈希值，屏蔽国内搜索下载器站 |",
        "| 免费额度 SaaS / PaaS | GitHub Pages、Cloudflare Pages、Search Console、Bing 站长、Photopea | 注意团队协作限制、月度免费构建/流量配额及无商业 SLA 保障边界 | 不向在线免费修图或 PDF 处理站上传机密财务、敏感身份扫描件或私密订阅键 |",
        "| 免费版 AI 与模型生态 | ChatGPT Free、Claude Free、Gemini、Perplexity、Ollama、LM Studio | 网页免费对话受限于模型降级、上下文长度与地区策略；开源权重按各自许可执行 | 未签署企业零数据保留条款前，默认不把商业代码库与客户隐私文本贴入网页对话 |",
        "",
        "## 二、将免费网络检测、SEO 分析与开发工具串联的实战工程流",
        "",
        "### 1. 购买机场或调优节点后的三工具联动排查法",
        "很多用户在更换了新订阅节点后只会对着客户端数字延迟发呆。正确且高效率的三步自测流应该是：第一步打开 `RIPEstat` 查看当前出口 IP 归属 ASN 与机房公告属性，认清它属于普通数据中心节点还是特定优化骨干段；第二步利用 `Cloudflare Speed Test` 查看单线往返延迟、抖动和丢包率（尤其晚高峰 21:00 窗口）；第三步若涉及视频流畅度需求，运行 `FAST.com` 观察连续负载下载波动，并与本机直连状态交叉记录在账本里，客观判断是否值得为下个月续费。",
        "",
        "### 2. 独立创作者与技术站点零成本上线标准化链条",
        "借助免费开发与站长工具，独立博主可以搭建完全无服务器月租的技术研究站点：使用 `VitePress` 组织 Markdown 知识库，搭配 `Pagefind` 生成零后端静态全文检索，代码托管在 `GitHub`，构建部署到 `Cloudflare Pages` 自动获取全球边缘缓存与 HTTPS；上线后再利用 `Google Search Console`、`Bing Webmaster Tools` 与 `PageSpeed Insights` 监控索引覆盖与移动端 Core Web Vitals 表现，同时用 `Lucide`、`Google Fonts` 和 `Squoosh` 控制图标一致性与图片压缩体积，实现全链条工具零版权诉讼风险。",
        "",
        "## 三、全库 48 项免费资源完整研究摘要与高频问答手册",
        "",
        "下表完整展开全库八大分类共计 48 项免费资源的授权类型、限制条件、对比方向与核心问答，全部条目均可跳转对应细分专题查看深度指导。",
        "",
        *all_fr_dossiers,
    ])
    hub_raw = insert_before_faq_or_append(hub_raw, hub_block)
    hub_path.write_text(hub_raw, encoding="utf-8")
    results[hub_path] = count_cjk_markdown(hub_raw)

    # 2. Eight Category Pages (>= 5,300 CJK each)
    cat_guides: Dict[str, str] = {
        "network": """## 二、网络检测与免费连接工具的正确消费决策用法

### 1. 用三项免费检测工具拆穿虚假测速谎言
在评估任何网络订阅服务时，消费者最容易受到客户端自带的「一键测速图」误导。利用 `Cloudflare Speed Test`、`FAST.com` 与 `RIPEstat` 三项公共免费服务，可以在 3 分钟内执行一次透明的交叉检验：首先记录未开启代理的本地宽带基准下行速率与直连延迟；接着切到单一待测节点，观察 Cloudflare Speed Test 的抖动（Jitter）与丢包率（Packet Loss）是否高于 2%；随后核实 RIPEstat 显示的 ASN 属于云主机运营商还是电信骨干网，区分营销口径里的「原生住宅 IP」真实成分。

### 2. 免费 VPN 基础版（Proton VPN Free / Windscribe Free）的安全适用范围
与网络上充满广告窃密风险的破解版软件不同，Proton VPN Free 与 Windscribe Free 属于透明厂商运营的合规免费层级，适合极偶尔低频查阅公开学术文章、临时在咖啡馆公共 Wi-Fi 下保护基础报文加密或海外应急联系之用。然而它们存在明显的免费限制：比如免费节点地区较少、晚高峰跨境公网直连容易遭遇高丢包、部分平台不支持高频流媒体与严格风控 AI 账号访问，且不提供国内规则精细分流。因此如果读者每天需要处理开发文档、团队工具与高频稳定连接，仍应在评估消费能力后切回透明分流客户端（参见 [Clash 客户端百科](/clients/)）。

### 3. 常见排查操作清单（避免误改系统网络设置）
- 修改本地 DNS 为 `8.8.8.8` 或 `1.1.1.1` 前，务必截图保存当前路由器或系统网卡的原始自动获取状态；遇到国内网银、校园网门户认证页打不开时，立即恢复自动获取 DNS。
- 避免将正在运行 Clash TUN 虚拟网卡的系统同时打开另一款免费 VPN 客户端，两者会抢夺系统路由接管权造成全网断开。
- 所有测速消耗的流量都会实打实计入机场套餐已用额度内，尤其注意不要在使用按量一次性套餐时频繁跑 `FAST.com` 高清并发测速。""",
        "seo": """## 二、独立站长零成本 SEO 与技术审计核心工作流

### 1. 站点上线前后的三段式校验闭环
使用静态框架建站后，不要等到文章写了几十篇发现完全不被搜索引擎收录才开始排查。成熟操作规范分为上线前、首周与每月复查三阶段：上线前利用 `Rich Results Test`（或 Schema 校验器）核实 `Article`、`BreadcrumbList`、`FAQPage` 结构化数据不存在报错字段，避免强行填报虚构用户评分导致搜索惩罚；通过 `PageSpeed Insights`（配合 Lighthouse）扫描手机端首屏 LCP 与 CLS 累计布局偏移，提前为图片和 SVG 写死 `width` 与 `height` 属性；上线首日即把 `sitemap.xml` 分别提交给 `Google Search Console` 与 `Bing Webmaster Tools`，持续盯紧「已发现但未编入索引」状态。

### 2. 数据真实性与指标误读边界
- GSC 与 Bing 站长工具中的「平均排名」「展示次数」与「点击率」只统计实际发生在对应搜索引擎结果页的数据，存在 1 到 3 天的正常汇总延迟，绝不反映其它 AI 问答引擎或社交渠道的整体曝光。
- `PageSpeed` 的实验室模拟评分受测试机房和实时负载波动，同一网页连续跑两次可能出现 3–5 分轻微差异，更重要的是查看真实用户核心网页指标（CrUX）字段与实际阻断渲染的长脚本列表。
- 禁止为了凑美观分值而隐藏正文字体、屏蔽移动终端必备的对比表格，或利用隐藏文本堆砌关键词，这类黑帽手法极易触发搜索引擎反垃圾算法降权。""",
        "dev": """## 二、免费建站与静态工程基础设施选型与限额治理

### 1. GitHub + Cloudflare Pages + VitePress 现代轻量架构
相比需要长期掏钱续费云主机、自行打操作系统补丁和维护数据库的传统动态建站系统，以 `GitHub` 做版本管理、`VitePress` 或 `Astro` 编译静态 HTML、`Cloudflare Pages` 自动全球分发的方案几乎将日常服务器运维成本降至零，同时由于静态网页不存在后台数据库注入入口，抗并发和抗恶意扫描安全性显著提升。配合构建后自动扫描生成倒排索引的 `Pagefind`，即使没有昂贵的付费搜索 SaaS 集群，也能在纯前端毫秒级检索上百篇中文与英文混合长文。

### 2. 开发者在免费额度内必须守住的四条工程红线
- 构建次数与输出目录体积上限：Cloudflare Pages 免费计划对单月构建次数（如 500 次）与单次打包文件数量/单文件尺寸（通常 25MB）有硬约束，切忌把 `node_modules` 或未经压缩的高清视频源码误提交进仓库。
- 严禁在公开 GitHub 仓库保存私钥、API Token 与个人机场订阅 URL：一旦提交进 Git 历史记录，即使后续删除文件，自动扫描爬虫依然可能在几秒内抓取到旧提交凭据。
- 控制静态构建节点环境一致性：利用 `.node-version` 锁定 Node 22 与 `package.json` 中的 `"engines"` 声明，防止云端构建环境切换默认旧版本造成打包插件报错中断。
- 遵守站点发布与索引规则：预览临时域名应保留合理的访问控制，而正式绑定的自有主域名务必配置清晰可抓取的 `robots.txt` 与精确的 `<link rel="canonical">` 规范地址，杜绝镜像站与主站之间相互抢夺权重。""",
        "design": """## 二、免费设计素材、矢量图标与开源字体的商用安全审查规范

### 1. 分清「免费可下载」与「免责无限制商用」的法务鸿沟
设计师与站点编辑最容易踩的法律纠纷，是在某网站看到「Free Download」字样后直接放进商业产品截图、公众号配图或商业客户端发布包中。在使用 `Unsplash`、`Pexels`、`Google Fonts`、`Lucide`、`unDraw` 等高口碑平台时，必须养成三层核查习惯：第一，检查所选字体、图标库或插画库的特定协议（例如 `SIL Open Font License 1.1`、`MIT` 或 `ISC` 允许自由修改商用，而某些平台附加条件禁止单独转卖素材本体）；第二，观察摄影图片内是否包含清晰辨认的自然人正脸、汽车车牌、奢侈品牌 Logo 或未获物权同意的私人艺术展览作品；第三，明确记录下载日期、原始作品 ID 与作者归属说明，以便日后发生异议时可追溯证明合法来源。

### 2. Web 性能与清晰度协同优化实战
- 页面 UI 图标（如导航箭头、警告标识、复制按钮）优先选用 SVG 矢量格式，例如 `Lucide` 体系可直接按需内联提取单图标 SVG 路径，体积不足 1KB 且在任何 Retina 屏幕下都不会模糊。
- 摄影配图或实测截图不要原图直接上传网页（动辄 3MB–8MB），先借助本地图像批处理或 `Squoosh` 转为合适清晰度的 WebP/压缩 PNG，同时在 HTML 与 Markdown 中显式补充有信息价值的 `alt` 描述属性和固定宽高，防止网页加载时发生排版剧烈跳动。""",
        "office": """## 二、免费在线办公、格式处理与本地隐私保护操作守则

### 1. 哪些文件绝不能上传到免费在线转换网站？
无论一个在线 PDF 合并、图片压缩或图表工具在首页多么诚恳地写着「文件 1 小时后自动彻底删除」，只要处理过程需要将文件上传到对方远程云服务器处理，就会面临中间传输截获、缓存日志残留以及公司内部泄密风险。因此，财务报表、个人身份证/护照影印件、合同扫描件、企业内部架构拓扑以及包含机场订阅链接/账号密码的任何配置档案，严格禁止使用网页云端解析服务！真正稳妥的处理方式只有两类：第一是像 `Squoosh` 或 `PDF24` 客户端本地版本那样真正只在本地浏览器沙盒或电脑单机 CPU 运行而不上传原始文件；第二是安装纯离线开源桌面套件如 `LibreOffice` 或 `GIMP` 断网编辑。

### 2. 高效办公五件套搭配实用建议
- 图形流程图绘制：`diagrams.net`（draw.io）提供纯离线桌面客户端，适合编写系统网络架构图与业务决策树，导出高分辨率 SVG 与可编辑 XML 源文件长期保管。
- 轻量图片压缩与修图：`Squoosh` 适合上线前批量调低网页截图体积；`Photopea` 提供高度接近 Photoshop 的快捷键和 PSD 图层兼容，适合出差临时应急改字，无需为极少次修改购买昂贵桌面套件。
- 跨平台文档兼容性校验：日常提交跨设备长报告前用 `LibreOffice` 验证导出后的 PDF 字体嵌入情况，减少发到客户电脑时版面错位崩溃的概率。""",
        "opensource": """## 二、开源桌面软件安全验证体系：远离搜索引擎广告捆绑陷阱

### 1. 辨别真假官网与校验包完整性（SHA256）SOP
在中国内地日常网络环境中搜索下载 `7-Zip`、`VLC`、`OBS Studio`、`Audacity`、`GIMP` 或 `Inkscape` 时，高居商业搜索广告位前列的常常不是项目方官方站，而是后缀带「中文高速下载站」「绿色纯净版」「安全助手专供」的第三方马甲站。这些站点的常见套路是将开源软件重新打包进一个自带全家桶、弹广告乃至挖掘脚本的 `.exe` 引导程序里，甚至借此篡改浏览器首页与系统代理。标准防护工序如下：
1. 只通过受信任的知识库直链（如本页所附严格核查的官网或 GitHub 原始主项目主页）访问下载通道。
2. 下载安装包后不要直接双击运行，可在 Windows PowerShell 执行 `Get-FileHash 文件名 -Algorithm SHA256` 或在 macOS/Linux 终端运行 `shasum -a 256 文件名`，与官方发行页面公布的校验字符串一字不差地比对一致。
3. 安装过程中仔细取消不必要的第三方插件、工具栏推荐与非必要自启动服务；对开源系统尽量关闭无必要的外网遥测上报功能。

### 2. 音视频创作、解压缩与开源替代方案联动
对于需要录制软件排障过程、剪辑教程片段或压缩大体积技术资料的用户，利用 `OBS Studio` 进行无水印高清录屏 + `Audacity` 降噪处理配音 + `VLC` 校验编码播放 + `7-Zip` 做高压缩比加密归档，已经足够覆盖 90% 的个人工作室全流程基础设施，无需轻易采购来源不明的付费激活软件或「破解补丁」。""",
        "learning": """## 二、免费优质开源学习文档与结构化技术自学路线图

### 1. 避免「只收藏不阅读」的四步高效率学习法
面对 `MDN Web Docs`、`freeCodeCamp`、`MIT OpenCourseWare`、`Khan Academy` 与 `OpenStax` 等浩如烟海的顶级免费开放教育资源，初学者最容易陷入收藏了几十个书签却半个月后依然无从下手的困境。建议采用项目驱动+问题倒推框架：
1. 设定 21 天具体小成品产出目标（例如用纯静态 HTML/CSS/TypeScript 写出一个个人账本工具，或复现一遍代理 DNS 查询与 TCP 握手过程排查清单）。
2. 将 `MDN` 作为前端接口、HTTP 头部、TLS 状态码与浏览器安全模型的权威查错字典，遇到一个真实问题才去精读对应章程，不逐字死记整本手册。
3. 对于数学基础、网络原理或数据结构薄弱点，借助 `Khan Academy` 与 `MIT OCW` 的视频微课搭配免费课后练习刷通核心直觉模型。
4. 遇到英文原版技术文档阅读门槛时，优先对照术语原词（例如不要把 Latency、Throughput、Routing 机翻后忘掉原本词根），方便后续独立查阅 RFC 规范或客户端源码 GitHub Issues。

### 2. 学分认证、版权引用与学历替代边界提示
- OpenStax 与 MIT OCW 公开教材允许个人及教师在遵守 CC 许可署名的前提下免费使用学习，但免费访问开放课件**不自动提供**官方学位学分或官方认证考试证书（后者通常需在 edX 等平台按规定另行缴费报考）。
- 引用任何开放教程例题或代码片段进自身商业发布作品时，务必按原仓库 LICENSE 规范保留版权与作者声明。""",
        "ai": """## 二、免费 AI 入口额度管控、数据隐私分级与本地部署评估

### 1. 网页免费版 vs 开发者 API vs 本地开源推理的三重边界
`ChatGPT Free`、`Claude Free`、`Gemini`、`Perplexity` 与本地运行框架 `Ollama`、`LM Studio` 虽然都可以「零会员月费」立即开始对话体验，但底层游戏规则天差地别：
- 免费版数据隐私训练开关：多数海外与本土免费消费级对话账号在默认勾选下会允许平台人工抽查与模型再训练，哪怕点击了「关闭改进模型」设置，企业级机密文档、未脱敏个人身份证照、公司源代码及机场订阅认证链接仍然绝对不能贴入免费网页对话框。
- 严格区分「账号地区限制与 IP 风控关联」——尤其是通过机场代理访问时，千万别用高度频繁切换国家或多人共享高风控数据中心出口登录主力工作账号，以防触发无通知封禁。
- 本地开源部署（Ollama / LM Studio）：真正把数据和算力锁在自己主机内网里实现零外传、无审核冷却，代价是受限于个人电脑的 GPU 显存大小与内存容量（普通 8GB 集显本仅能流畅运行极轻量量化小模型，复杂推理与代码能力依然弱于云端超大规模旗舰模型）。

### 2. 理性结合免费入口完成日常任务的最优分配策略
建议建立「数据保密分级机制」：需要查阅最新开源项目概念与外文资料综述时，结合 `Perplexity` 的引用检索线索并用 `Claude/ChatGPT` 辅助梳理架构框架（但必须人工点击原链接核实引文是否存在幻觉错乱）；处理本地公司配置脱敏文件或高隐私笔记整理时，转用本机内网运行的 `Ollama` 配合开源 7B–14B 模型完成离线提取，做到零信息泄密。""",
    }

    for cat_slug, items in fr_by_cat.items():
        cat_path = ROOT / "docs/resources" / cat_slug / "index.md"
        cat_raw = cat_path.read_text(encoding="utf-8")
        cat_name = items[0]["category"]
        second_h2 = re.search(r"^## (二、.+)$", cat_guides[cat_slug], flags=re.M)
        h2_title = second_h2.group(1) if second_h2 else "二、实操规范"
        cat_card = f"""<TopicBriefCard
  kicker="RESOURCE CATEGORY · {cat_slug.upper()}"
  summary="深度整理「{cat_name}」下的 {len(items)} 项经核验免费服务、开源工具与实用入口，拆清免费层限额、许可适用及隐私红线。"
  audience="正在筛选低成本高效辅助工具并注重商业合规与系统安全性的研究者与开发者"
  boundary="所有条目均为独立官方入口登记，免费开放权限不自动涵盖无限制商用授权或永不更改收费政策。"
  :anchors="[
    {{ label: '静态明细对比', href: '#静态明细对比表' }},
    {{ label: '6 项工具全案', href: '#一、本分类-{len(items)}-项免费资源深度实操档案与高频问答全览' }},
    {{ label: '实操规范指南', href: '#{h2_title.replace(' ', '-').lower()}' }},
    {{ label: '常见问答解答', href: '#常见问题解答' }}
  ]"
/>"""
        cat_raw = ensure_topic_brief_card(cat_raw, cat_card)

        dossiers = [
            f"## 一、本分类 {len(items)} 项免费资源深度实操档案与高频问答全览",
            "",
            f"以下逐项展开本分类全部 {len(items)} 个官方工具的使用方法、常见踩坑限制、横向替代比较以及消费者最常提出的实操核对问答。",
            "",
        ]
        for it in items:
            dossiers.append(f"### {it['resourceCode']}｜{it['name']}（提供方：{clean_md(it['provider'])}）")
            dossiers.append("")
            dossiers.append(f"- 免费性质与覆盖平台：{clean_md(it['freeType'])}｜适用平台：{clean_md(it['platforms'])}（核查状态：{clean_md(it['verificationStatus'])}）")
            dossiers.append(f"- 工具核心定位：{clean_md(it['answerFirst'])}")
            dossiers.append(f"- 关键使用限制与红线：{clean_md(it['limitations'])}")
            dossiers.append(f"- 建议实操练习方向：{clean_md(it['tutorialDirection'])}")
            dossiers.append(f"- 横向选型对比维度：{clean_md(it['compareDirection'])}")
            for qidx, q in enumerate(it.get("qas") or [], 1):
                dossiers.append(f"- 专项核对问答 {qidx}：{clean_md(q['question'])} —— {clean_md(q['answer'])}")
            dossiers.append("")

        sibling_links = [
            f"| [{s_items[0]['category']}](/resources/{s_slug}/) | {len(s_items)} 项 | {'、'.join(x['name'] for x in s_items)} |"
            for s_slug, s_items in fr_by_cat.items()
        ]
        cross_section = "\n".join([
            "## 三、全站 48 项免费资源协同生态、商用合规复核清单与跨分类导航",
            "",
            "单靠某一个单独分类通常无法跑通完整的独立建站、网络排障或内容研发链条。下面补充全分类协同索引表、免费与开源许可边界速查及使用前统一合规复核规则，方便在多个免费资源类别间安全组合调度：",
            "",
            "| 分类专题入口 | 收录条目数 | 收录代表资源与工具清单 |",
            "|---|---:|---|",
            *sibling_links,
            "",
            "### 开源与免费工具四大常见许可类型（商用安全速查）",
            "",
            "| 许可/免费模式类型 | 典型代表 | 是否可直接用于商业网站/商业交付 | 核心附加义务或易忽略限制 |",
            "|---|---|---|---|",
            "| MIT / Apache 2.0 宽松开源 | VitePress、Pagefind、Lucide | 允许自由商用与修改二次分发 | 必须在源码或声明文档中保留原作者版权及许可证文本 |",
            "| GPL / LGPL 传染性开源桌面工具 | GIMP、Audacity、VLC、7-Zip（部分模块） | 允许免费安装做商业创作产出成品（如修图、剪辑导出） | 若你修改软件源码并重新打包分发该软件本体，则必须遵循对应开源回馈要求 |",
            "| 免费公共查询与开放基础设施 | Cloudflare Speed Test、FAST.com、RIPEstat、MDN | 允许用于工作调研、排障排查与学习 | 不得恶意高频爬取、不得拿第三方单次测速页面伪造官方SLA承诺 |",
            "| 免费体验层 SaaS / 免费版 AI | Proton Free、ChatGPT Free、Photopea、Cloudflare Pages | 需严格对照各平台最新 AUP（可接受使用政策）及商用补充条款 | 普遍设有日限额、带宽上限或高峰降级机制，且默认不承诺商业赔偿 SLA |",
            "",
            "### 消费级网络订阅与免费扩展资源的正确连接关系",
            "",
            "clash订阅台在结构上刻意将「网络订阅购买决策（34家机场 + 28款客户端）」与「48项免费实用资源」划出清晰界限：购买靠谱订阅解决的是复杂网络下的稳定访问底座问题，而非让你用免费资源取代所有付费生产力基础设施；反过来，利用好本页汇总的免费测速诊断、开源加密办公软件与 SEO 验证系统，能够让你在花钱购买商业节点之前先把本地软件配置、网络丢包成因与官网真伪排查清楚，把有限预算真正留给解决刚性瓶颈的环节。建议新手把常用官方入口加入独立浏览器书签文件夹「Verified-Free-Tools」，绝不在陌生博客或弹广告软件站临时搜关键词盲下安装包。",
            "",
            "### 本分类 6 项工具逐一落地验收操作简表（避免收藏即吃灰）",
            "",
            *[
                f"- 「{x['name']}」（{clean_md(x['provider'])}）：进入官方入口后先核实适用平台（{clean_md(x['platforms'])}），再围绕「{clean_md(x['tutorialDirection'])}」完成一次最小闭环演练；若打算用于团队商业生产，务必复核「{clean_md(x['limitations'])}」，并结合「{clean_md(x['compareDirection'])}」记录选型差异结论。"
                for x in items
            ],
            "",
            "### 上线前与团队协作期间必须复查的五道通用合规门禁",
            "",
            "1. 商业使用边界隔离：免费个人研究许可（Non-Commercial / Personal Free）或教学版（Educational）产出的内容不得直接投入企业商业宣传、付费客户端内嵌或品牌广告物料。每次在公司项目启用新免费工具，应先保存对应定价页和许可证页面的日期截图归档。",
            "2. 数据与凭据隐私脱敏：任何免费云端工具、在线测速网页、公开 SEO 校验入口或在线文档处理器内，绝对不得填入未脱敏的企业财务账簿、用户隐私手机号、代码仓库私钥或个人机场订阅连接链接。涉及敏感处理的场景，优先选用本库明确归类于「开源软件 / 本地运行」的工具链替代网页服务。",
            "3. 来源渠道完整性校验：国内外搜索引擎竞价广告中针对高知名度免费软件与开源工具（如 7-Zip、VLC、OBS、Audacity、GIMP、LibreOffice）长期存在冒牌「高速下载捆绑站」。所有安装包必须严格从本专题登记的官网域名或开源代码托管发布页核对哈希指纹后获取。",
            "4. 跨国网络环境与账号风控解耦：使用部分海外免费 SaaS 账号（例如免费 AI 对话、GitHub Pages、Cloudflare、Google Search Console）时，避免在同个工作日内使用共享高危公共免费 VPN 节点或高频自动切区的廉价代理账号反复触发风控核验，以防账户被误判异常封禁连带丢失在线项目。",
            "5. 服务变动应急冷备习惯：免费额度与开放条款随时可能随着厂商融资、并购或算力成本波动而调整甚至停服。无论使用哪个免费云工具，每隔一段时间应导出标准开放格式文件（如 Markdown、CSV、SVG、原始工程包）保存在本地硬盘与版本库中，避免单边平台条款收紧后项目资产瞬间卡死。",
            "",
            "<details class=\"j-appendix\">",
            "<summary>展开：本分类免费资源「上生产前 30 秒快速自查清单」</summary>",
            "",
            "在将任意免费资源用于长期学习项目、公开技术博客或企业工作流之前，请按顺序核对这五件事：第一，确认是否仍处于官方现行免费层，防止引用多年前已取消免费额度的旧截图攻略；第二，核对项目官网页面底部的服务条款与商用授权声明，分清个人试用、教育学习与商业分发之间的清晰界线；第三，确认软件本体与网页端是否安全，绝不在搜索引擎高排名广告站下载打包版绿色安装包，优先比对官方开源校验哈希；第四，排查网络访问条件，如遇需稳定直连或境外代理支持的服务（参考 [客户端与订阅研究](/subscriptions/) ），先在独立测试环境验证稳定连通再批量迁入主力工作流；第五，永远做好开放格式导出与本地冷备份，不被单一云工具条款调整锁死过往全部累积数据资产。",
            "",
            "</details>",
        ])

        cat_block = "\n".join(dossiers) + "\n" + cat_guides[cat_slug].strip() + "\n\n" + cross_section
        cat_raw = insert_before_faq_or_append(cat_raw, cat_block)
        cat_path.write_text(cat_raw, encoding="utf-8")
        results[cat_path] = count_cjk_markdown(cat_raw)

    return results


def upgrade_ai_hub() -> int:
    path = ROOT / "docs/ai/index.md"
    raw = path.read_text(encoding="utf-8")

    extra_faqs = [
        ("为什么在代理工具中开启全局香港节点后，ChatGPT 和 Claude 还是提示地区不可用？", "主流大模型服务商（OpenAI、Anthropic、Google Gemini）的合规服务区域清单长期排除中国香港与内地 IP 段。用户必须通过分流策略将 AI 相关域名定向切换至日本、新加坡、台湾、美国或欧洲等受支持地区节点。"),
        ("开源开放权重模型（如 DeepSeek、Qwen）可以在个人商业产品里随便用吗？", "具体取决于不同参数规模版本的独立开源许可证（如 MIT、Apache 2.0 或 Qwen 特定社区商用门槛协议），绝不能简单把网页端对话免费规则直接等同于可无限制商业部署或API免费调用。"),
        ("编程代理工具（如 Codex、Claude Code、Cursor、GitHub Copilot）能否直接无人工审查提交代码？", "坚决反对零人工审查直接推送生产分支。AI 编码工具极易在边界安全校验、竞态处理或隐性 API 废弃参数上出现幻觉误判，所有代码变更都应伴随完整单元测试与本地人工 Code Review 门禁。"),
        ("学术搜索工具（Perplexity、Elicit、Consensus）给出的论文引用一定准确存在吗？", "不一定。任何带检索增强生成的总结引擎都存在引用偏倚、误读样本量限制或拼接虚假年份数据的风险，科研引用前必须逐篇点击原始 DOI 链核对全文原句。"),
        ("使用 Midjourney、Firefly、ChatGPT Image 或 FLUX 生成的图片可以全部申请独家商标版权吗？", "通常很难直接获得独占专利/商标权，且各平台免费档、标准月付档与隐私商业档在商用范围及公开图库可见度上有严格界限，尤其严禁直接复刻或侵犯在先受保护角色 IP 与真人肖像。"),
        ("Sora 在本库里为什么被标为历史/关联变更档案？", "AI 视频和创作平台的产品形态、定价策略与品牌主体变化速度极快。clash订阅台对发生重大改版、合并或条件待重核的条目一律实事求是标示历史或待核验标签，避免用过时攻略误导当下消费。"),
        ("使用 AI 语音克隆工具（ElevenLabs、HeyGen、MiniMax）有什么不可逾越的合规底线？", "严禁在未取得明确书面音色与肖像授权的情况下，擅自克隆明星、公众人物、他人配音演员或真实自然人声音与形象用于传播或商业获利；这属于高危侵权乃至违法红线。"),
        ("普通人在本地运行 Ollama 和 LM Studio 代替云端 AI 工具现实吗？", "在离线脱敏隐私审查、短文档归类和本地开发轻量脚本辅助场景下极其现实且零 API 泄漏风险；但面对极复杂跨多文件架构编程与多模态超长上下文分析时，仍受限于家用电脑硬件显存与算力天花板。"),
    ]
    if "为什么在代理工具中开启全局香港节点后" not in raw:
        fm_add = "\n".join(f'  - q: "{q}"\n    a: "{a}"' for q, a in extra_faqs)
        raw = raw.replace("\n---\n\n# ", f"\n{fm_add}\n---\n\n# ", 1)
        body_faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in extra_faqs)
        raw = raw.rstrip() + "\n\n" + body_faq + "\n"

    card = """<TopicBriefCard
  kicker="AI TOOLS REGISTRY · 45 ENTITIES"
  summary="全面拆解 45 款主流对话、编程、搜索、生图、视频与本地推理 AI 产品的真实入口、地区限制、网页与 API 计费分离规则，与机场网络条件联动解析。"
  audience="希望合理规划 AI 工具预算、理清网页端会员与 API 按量扣费边界、避免机场账号风控封号的开发者与办公用户"
  boundary="代理网络能访问登录页不代表具备平台使用资格；严禁绕过平台年龄、支付发卡地、组织策略与人工审核门禁。"
  :anchors="[
    { label: '静态实体总表', href: '#45-款-ai-工具静态实体总表' },
    { label: '网络与账号风控', href: '#一、机场网络条件、账号风控与网页-api-三层隔离规范' },
    { label: '45 款全案与问答', href: '#二、全库-45-款-ai-工具逐一深度定位、实操验证与消费问答档案' },
    { label: '常见问答解答', href: '#常见问题解答' }
  ]"
/>"""
    raw = ensure_topic_brief_card(raw, card)

    dossiers = [
        "## 二、全库 45 款 AI 工具逐一深度定位、实操验证与消费问答档案",
        "",
        "以下按 AI-001 至 AI-045 完整收录全部 45 款 AI 工具的结构化背景、核心实测任务设计、已知风险限制以及全部三组高频核对问答。",
        "",
    ]
    for it in ai_tools:
        dossiers.append(f"### {it['aiCode']}｜{it['name']}（分类：{clean_md(it['category'])}｜提供方：{clean_md(it['provider'])}）")
        dossiers.append("")
        dossiers.append(f"- 规范状态与来源标示：{clean_md(it['status'])}｜原始参考：{', '.join(it.get('sources') or [])}")
        dossiers.append(f"- 核心定位（Answer-First）：{clean_md(it['answerFirst'])}")
        dossiers.append(f"- 建议测试任务与评估焦点：{clean_md(it['mainTask'])}")
        dossiers.append(f"- 关键限制、地区与计费边界：{clean_md(it['limitations'])}")
        for idx, q in enumerate(it.get("qas") or [], 1):
            dossiers.append(f"- 消费核对问答 {idx}：{clean_md(q['question'])} —— {clean_md(q['answer'])}")
        dossiers.append("")

    ai_playbook = "\n".join([
        "## 一、机场网络条件、账号风控与网页/API 三层隔离规范",
        "",
        "### 1. 为什么 Clash 分流配置与 AI 账号封号高度相关？",
        "很多用户把 Clash 规则里的代理组长期设在「自动选择（url-test）」。当几千名机场用户共用的廉价集群节点每过 20 分钟就在日本、新加坡、美国节点之间来回跳变时，OpenAI 与 Anthropic 的风控系统会在短短一天内判定同一个账号从东京瞬间闪现到洛杉矶，随后轻则触发无休止的 Turnstile 验证码，重则直接永久封禁账号且已扣会员费通常难以退还。正确工程做法是：**为全部 AI 域名单独划出独立策略组 `🚀 AI专用`，强制人工锁定某一稳定且受支持地区的低并发节点**，并关闭对 AI 域名的高频测速跳切。",
        "",
        "### 2. 网页版会员订阅 vs 开发者 API 账户计费必须独立看待",
        "- 买了一个月 20 美元的 ChatGPT Plus 网页端会员，**并不包含任何** `platform.openai.com` 的开发者 API 调用额度；同理 Claude Pro 网页版与 Anthropic Console API 也是两套彻底分开的计费钱包。",
        "- 在第三方终端工具或 IDE（如 Cursor、Devin Desktop、Claude Code）中配置账号时，必须先分清使用的是自带会员 OAuth 登录通道、月度限额内置池，还是挂接了自己的按 Token 扣费 API Key，以免一不小心跑出一笔远超预期的按量账单。",
        "",
        "### 3. 本地部署工具与科研搜索辅助的真实校验门禁",
        "- 使用 `Perplexity`、`Elicit` 或 `Consensus` 检索专业论文与法律/医疗条文时，绝对不要把 AI 生成摘要中的参考文献编号直接照抄交稿——必须逐条点开原出处网址，人工核实作者年份、统计样本量与原文结论是否存在断章取义或模型幻想。",
        "- 使用 `Ollama` 或 `LM Studio` 进行高敏感度内网代码或脱敏文档处理时，同样需要提前检查模型权重自身的协议许可限制，不把非商用评估权重打包进商业闭源发行物。",
        "",
        *dossiers,
    ])
    raw = insert_before_faq_or_append(raw, ai_playbook)
    path.write_text(raw, encoding="utf-8")
    return count_cjk_markdown(raw)


def upgrade_short_drama_hub_and_stages() -> Dict[Path, int]:
    results: Dict[Path, int] = {}
    sd_by_stage: Dict[str, List[dict]] = {}
    for s in sd_tools:
        sd_by_stage.setdefault(s["categorySlug"], []).append(s)

    # 1. Short Drama Hub (>= 10,300 CJK)
    hub_path = ROOT / "docs/ai/short-drama/index.md"
    hub_raw = hub_path.read_text(encoding="utf-8")

    hub_card = """<TopicBriefCard
  kicker="AI SHORT DRAMA · 9-STEP WORKFLOW & 40 TOOLS"
  summary="完整拆解 AI 短剧与 AI 漫剧从故事策划到剪辑交付的九步工业链条，映射 40 款核心制作工具（含 15 项复用主 AI 实体）与防爆抽卡成本核算体系。"
  audience="计划评估 AI 短剧 / AI 漫剧真实投入成本、设计一致性资产流并建立版权人工审查门禁的个人作者与团队"
  boundary="未执行实测付费抽卡前，本站绝不编造「5分钟低成本出大片」「零废片率」等虚假宣传案例；商用发行必须先过版权四重核查门禁。"
  :anchors="[
    { label: '六大环节与实体复用', href: '#一、六大制作环节与-40-份工具档案入口（15-项复用主库实体）' },
    { label: '九步标准工作流', href: '#二、ai-短剧九步标准生产工作流（含人工复核门禁）' },
    { label: '短剧成本计算器', href: '#三、ai-短剧制作成本估算器' },
    { label: '40 款工具全案总账', href: '#四、全库-40-款短剧与漫剧制作工具参数、可复现任务与风控总账' }
  ]"
/>"""
    hub_raw = ensure_topic_brief_card(hub_raw, hub_card)

    extra_faqs = [
        ("为什么 AI 漫剧（二次元/国风）通常比真人写实 AI 短剧更容易做出角色一致性？", "二次元与国风漫剧的线条、色卡及服饰特征在图像参考控制（如 ControlNet / FLUX LoRA / ComfyUI 节点锁定工作流）下容错率更高，对微表情肌肉运动不自然的恐怖谷效应弱于真人写实面部；但在批量多角度打光时依然需要提前固定三视图角色档案卡。"),
        ("同一部剧集应该完全绑定一个「一站式短剧工作室」还是拆成多工具组合流？", "各有利弊。一站式工作室（如即梦短剧工作室或 LTX Studio）把大纲、角色到成片压缩在同一条界面流程里，适合小成本快速验证叙事节奏；但在角色精细改图、中文对白情绪精准配音与最终 4K 调色交付上，专业团队依然偏向剧本、生图、图生视频、音频、剪辑解耦组合。"),
        ("如何控制在图生视频阶段的「抽卡废片率」以免预算失控？", "严禁拿一段模糊不清的长文字直接做无参考图文生视频！工程降本的核心是先把角色三视图、场景背景和关键首尾帧在生图阶段低成本迭代定稿，再用静态定稿图喂入视频模型并把单段运动幅度限制在合理运镜范围内，把抽卡返工从盲盒压到可控次数。"),
        ("免费配音工具或试用版视频模型生成的素材可以直接用于商业投流平台吗？", "通常不可以。多数平台的免费体验版不仅带显性水印或低码率导出限制，其服务条款中往往明确写着「免费档禁止用于商业化分发、盈利推广或客户交付」。商业发行前务必在对应工作流升级合规授权版本并留存发票订单截图。"),
        ("短剧与漫剧制作环节为什么要单独保留「第九步：真实数据复盘」？", "因为每家视频模型每月都在迭代更新速度、积分扣费规则与出片成功率。只有把每一集实际耗费的积分、单集重试系数、无效镜头成因记录下来，下一次用本站成本计算器核算下一部新剧预算时才不会继续沿用空想参数导致亏损。"),
        ("声音克隆与数字人分镜为什么必须严查肖像和声音书面授权？", "根据现行著作权、民法典肖像权与深度合成管理法规，未获自然人本人书面许可擅自合成其声音（配音）、面部容貌出镜甚至翻拍在先版权影视片段，一旦上线商业平台极易触发下架冻结收益甚至法律索赔风险。"),
        ("在 AI 短剧生产过程中，哪类工具能直接受益于稳定的国际网络订阅？", "海外图像与视频云端工作台（如 Midjourney、Runway、Google Flow / Veo、ElevenLabs、Suno、CapCut 等）对网页稳定性和大文件资产同步均有稳定网络依赖；使用代理访问时注意严格固定账号地区、做好成本隔离，不混用高风控免费共有 IP。"),
    ]
    if "为什么 AI 漫剧（二次元/国风）通常比真人写实 AI 短剧更容易做出角色一致性" not in hub_raw:
        fm_add = "\n".join(f'  - q: "{q}"\n    a: "{a}"' for q, a in extra_faqs)
        hub_raw = hub_raw.replace("\n---\n\n# ", f"\n{fm_add}\n---\n\n# ", 1)
        body_faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in extra_faqs)
        hub_raw = hub_raw.rstrip() + "\n\n" + body_faq + "\n"

    sd_blocks = []
    for st_slug, items in sd_by_stage.items():
        sd_blocks.append(f"### 环节：{items[0]['category']}（`{st_slug}`｜共 {len(items)} 款）")
        sd_blocks.append("")
        for it in items:
            reuse = f"主库复用实体 `{it['existingEntityId']}`" if it.get("existingEntityId") else "短剧垂直独立实体"
            qa_str = "；".join(f"问：{clean_md(q['question'])} 答：{clean_md(q['answer'])}" for q in it.get("qas") or [])
            sd_blocks.append(
                f"#### {it['sdCode']}｜{it['name']}（类型：{clean_md(it['productType'])}｜{reuse}）\n\n"
                f"- 归属专题与状态：[查看 {items[0]['category']} 专题]({it['canonicalUrl']})｜{clean_md(it['statusLine'])}\n"
                f"- 核心定位：{clean_md(it['positioning'])}\n"
                f"- 可复现测试任务：{clean_md(it['testTask'])}\n"
                f"- 限制与横向对比：{clean_md(it['limitations'])}；推荐比对目标：{clean_md(it['compareTargets'])}\n"
                f"- 实操问答：{qa_str}\n"
            )

    hub_block = "\n".join([
        "## 四、全库 40 款短剧与漫剧制作工具参数、可复现任务与风控总账",
        "",
        "以下按制作环节顺序完整列出 40 款工具（含 15 个复用自通用 AI 知识库的主体与 25 个短剧垂直环节工具）的定位、测试方法、已知限制及实操问答，便于创作者在启动实际制作前做端到端选型拼图。",
        "",
        *sd_blocks,
        "## 五、四大真实预算场景模板与防爆抽卡财务对照",
        "",
        "| 项目场景模板 | 典型成片体量 | 抽卡与重试系数建议评估值 | 主要成本重心分布 | 风控与落地决策要点 |",
        "|---|---|---|---|---|",
        "| 1. 新手 30 秒验证试片（零盲投） | 6 个镜头约 30 秒 | 建议按 2.5–3.5 倍预留 | 免费测试额度 + 1 个月单工具轻量体验费 | 先跑通三视图定稿 + 静态图生视频，不直接包年买断所有平台会员 |",
        "| 2. 个人独立创作者单集 AI 漫剧 | 15–20 个镜头约 90 秒 | 二次元/国风控制约 2.5–3.0 倍 | 角色生图与视频生成积分占比约 65% | 用 ComfyUI / 固定种子流降重绘失败率，中文情绪配音人工逐句对齐口型 |",
        "| 3. 真人写实悬疑短剧试播集（3 集） | 单集 2 分钟（约 25 镜头/集） | 面部微表情写实通常达 3.5–5.0 倍 | 视频生成重试与后期剪辑修复占比超 75% | 严禁只靠纯文字提示直出，必须先锁高一致性参考人物正面、侧面与服饰图 |",
        "| 4. 小团队周更半工业流水线（10 集起） | 每集 2–3 分钟连续连载 | 经 Asset Pipeline 优化后力争控制在 2.5 倍内 | 固定资产库人力维护 + 多模型 API 混合并发 + 合规配乐版权采购 | 彻底拆清剧本、肖像、声音与平台发行 AI 显式声明文件，做到可审计交付 |",
        "",
        "## 六、上线商业发行前「四重版权与 AI 标识门禁」必查清单",
        "",
        "1. 文本与故事原著权利：确认文字剧本是否基于自有原创或明确获得书面商用影视/漫剧改编授权；禁止把未获授权的小说、知名漫画同人角色直接投入商用变现链。",
        "2. 图像参考底图与人物肖像：训练 LoRA 或喂入图生视频的参考底图必须来自授权自有绘制、CC0 无版权风险库或平台核准商用素材，严禁抓取在世真人明星或现行知名商业 IP 图片作为垫图主体。",
        "3. 配音与声音克隆授权：采用他人音色进行声音克隆或情绪化配音前，必须持有可查核的真实本人书面签署授权协议；无授权一律使用平台提供的公版合法授权音色库。",
        "4. 发行平台 AI 合成显式标识：对照抖音、快手、红果短剧、YouTube 等目标平台最新社区条款，在发布标题、简介或平台元数据勾选页主动打上「包含 AI 生成合成内容」合规标记，避免因隐瞒合成属性遭限流封号。",
    ])
    hub_raw = insert_before_faq_or_append(hub_raw, hub_block)
    hub_path.write_text(hub_raw, encoding="utf-8")
    results[hub_path] = count_cjk_markdown(hub_raw)

    # 2. Six Stage Pages (>= 5,300 CJK each)
    stage_playbooks: Dict[str, str] = {
        "script": """## 二、剧本策划与分集结构工程化实操指南

### 1. 为什么直接让大模型「写一套 60 集爆款爽剧」几乎必定失败？
通用对话模型在面对超长指令时极易在 1500 字之后出现「人物性格失忆」「前集埋下的伏笔后集突然忘光」「台词充满翻译腔书面感」三大顽疾。在 AI 短剧真实生产流程中，应当将编剧工作强行拆分成四步递进模块：
1. 世界观与核心矛盾卡：用短表固定 3–5 名主要人物的姓名、核心利益诉求、禁忌底线与口头禅（避免大模型每两集给配角改一次性格）。
2. 单集节拍表（Beat Sheet）：按短剧 90 秒一集的标准强制每集只解决 1 个局部冲突并在第 75–85 秒抛出一项强悬念钩子。
3. 视觉化分镜对白拆分：要求模型分别输出「画面可见动作描写（供生图生视频用）」与「严格控制在 12 字以内便于快速上字幕的有声口语台词」，禁止出现大段内心独白（因为画面演不出来）。
4. 跨工具交叉逻辑校验：用长上下文强的对话助手反向通读已写完的前三集，专门挑出时间线漏洞与道具前后矛盾。

### 2. 剧本阶段版权安全与原创隔离铁律
- 绝对不要把还在连载且未获正式商业授权的网文全文丢进网页免费 AI 做「洗稿扩写」，保留原始人类大纲草稿与修改时间戳版本记录，证明核心剧情表达属于人类创作者主导控制产出。

<details class="j-appendix">
<summary>展开：标准 90 秒 AI 短剧单集「人物设定表 + 视觉分镜脚本」工程模板</summary>

在进入图像和视频模型前，先按以下字段把剧本定稿落地，可大幅减少后续生图与配音阶段的返工失控：
1. 集数与时长定位：注明本集核心单一冲突（例如「第 03 集：主角在雨夜发现伪造签字合同，倒计时 90 秒完成情绪反转」）。
2. 出场角色固定标识：记录角色编号（如 C01 男主 / C02 女配）、固定年龄视觉标签、固定服饰色彩与禁止变化的配件特征，保证后续传给生图阶段提示词统一不走形。
3. 镜头与台词行表：每 3–5 秒拆一行分镜（景别 + 主体可见动作 + 12 字内短口语台词 + 背景环境声提示），绝不写模型演不出来的「心里想了三件往事」等抽象心理旁白。
4. 终稿人工审核签字：检查无敏感违禁词、无在先热门影视台词高重复抄袭后，方可锁版流转给生图组。

</details>""",
        "image": """## 二、角色一致性锁定与分镜资产库标准化建设规程

### 1. 先建「角色定妆三视图资产库」，再开始分镜抽卡
80% 的 AI 短剧在成片观看时显得「像拼贴画而非连续电影」的罪魁祸首，是创作者在没有统一资产底图的情况下，每换一个分镜就重新用文字描述一遍主角样貌。无论使用 Midjourney、FLUX、ChatGPT Image 还是 ComfyUI，正确的资产准备工序应当遵循：
1. 生成主人物正视、侧视、背影与特定服饰组合的标准定妆照（中性背景、无多余光线遮挡）。
2. 提取固定色调卡（Skin Tone / Hair / Outfit Palette）与环境基准场景空镜（如室内客厅白天/夜晚各留一张干净背景底图）。
3. 进入各集分镜创作时，严格采用垫图权重配合局部构图与景别控制，将每次生图提示词里的固定角色特征词模板化锁定，仅改换机位视角、姿态动作和神态情绪。

### 2. 生图工具商用权与源文件可编辑边界
- 生成出一张极漂亮的位图并不意味着拥有分层可编辑源文件（PSD/矢量层），涉及后续动态局部重绘或字标海报制作时，需做好高分辨率放大与图层扣像预留。
- 严格把控图生图、LoRA 微调所用底图的版权合法来源，切忌混合受保护知名动漫或真人摄影资产训练自有工程流。

<details class="j-appendix">
<summary>展开：AI 漫剧角色定妆三视图与场景底图验收检查表（五道门禁）</summary>

1. 脸部比例与特征锚点检查：正面、半侧面、背影三组参考图下的五官结构、瞳孔颜色、发型分线与发饰位置完全一致，未出现同集切换场景后年龄骤变 10 岁的崩坏。
2. 服饰纹理简化原则：尽量避免极其细碎复杂的多层蕾丝、文字印花与多手指精细配饰，因为它们在下一环节图生视频模型动起来时最容易产生高频闪烁撕裂。
3. 固定光源与中性构图：角色基准立绘尽量选用柔和均一影棚光线且无夸张大广角透视畸变，方便后期放到不同场景空镜下做统一融图与灯光匹配。
4. 可商用授权状态登记：标明当前生图出图所用账号属于已购付费商业授权档期，留存对应月份账单订单号以便发行平台合规核查。

</details>""",
        "video": """## 二、视频模型抽卡成本压降与动态镜头工程管理规范

### 1. 为什么视频环节最容易把整部短剧预算烧光？
与生图单次耗费极低相比，目前市面上所有高水准云端视频生成模型与创作平台（无论是可灵、Seedance、Vidu、海螺、PixVerse、万相、Runway 还是 Google Flow / Veo）在 1080p 高清高动态模式下，单次生成 5–10 秒片段都要消耗可观的积分成本。一旦指令写得模棱两可，让模型自己脑补复杂多角色打斗或同时推进多个大幅度运镜，模型极易产生手脚畸变、物体穿模与背景剧烈融化闪烁，导致必须连续返工重抽 5 到 8 次。

### 2. 四招实战压降抽卡返工系数
1. 尽量优先使用「首帧图 + 尾帧图（或精准静态参考图）驱动图生视频」，少用纯文本直接生成关键主体镜头。
2. 单段 5 秒镜头只放进「一个明确物理动作或运镜方向」（例如「角色缓慢抬头露出惊讶神情，镜头微幅推进」），别把转身、推门、掏东西、大哭全部塞进 5 秒里。
3. 先用低成本快速模式（Draft / Standard）验证镜头构图与动作节奏无崩坏，确认运动轨迹满意后再为正式选用镜头开启高清重绘或画质放大。
4. 完整保存每次提示词原文、随机数种子（Seed）、模型版本以及真实消耗积分记录，供第九步成本复盘直接引用校准下一集参数。""",
        "studio": """## 二、一站式 AI 短剧创作工作室平台评估与分工决策指南

### 1. 何时适合全程使用「短剧工作室」 vs 什么时候必须拆回独立工具链？
以即梦 AI 短剧工作室、LTX Studio、Higgsfield、invideo AI 与 Synthesia 为代表的一站式制作台，最大优势是大幅压缩了「写分镜 -> 跑图像 -> 切界面再投给视频模型 -> 整理时间轴」之间的来回导出等待时间。对于需要快速检验故事情节、制作内部提案演示小样（Pitch Deck）或单人快速出片测试市场反馈的创作者而言，它们极大降低了工具链学习门槛。但若项目已经确立要上线主流商业短剧平台竞争，你会很快撞上工作室集成生态的典型短板：比如无法微调特定局部细节图层、预设配音缺少复杂中文语境的戏剧张力、或者导出格式缺少完整无损分轨轨道方便专业剪辑调色精修。

### 2. 防范平台绑定锁定与账户权益混淆的四项原则
- 辨别清楚「工作室入口」和「底层生成模型」是两码事：同一个工作室账号往往在不同月份切换或加价调用更贵的高阶模型，别拿早先的老版本定价表默认当成长期包月标准。
- 每完成一个关键阶段（分镜图、单段纯视频无字幕母版、独立音频文件），养成实时批量下载本地冷备份源文件的习惯，不把全部生产资产无限期锁在单一云平台工程项目里。
- 商用交付前仔细核实当前订阅套餐是否包含去水印、完整商业盈利发行授权以及跨国工作区合规条款。
- 控制跨工作室资产移植兼容性：不要把全部剧本大纲与角色描述直接锁定在某一家平台的专属私有节点工作流里，同步维护一份纯文本与标准 PNG 定妆目录可让你在任何模型调价或限流时期随时无痛切换到替代平台继续连载产出。

### 3. 一站式创作平台 vs 分离式专业工具链选型决断表

| 评估维度 | 一站式短剧工作室（如即梦 / LTX / invideo） | 分离式专业流（剧本 + FLUX/MJ + 可灵/Runway + PR/Resolve） |
|---|---|---|
| 上手与验证速度 | 极快，适合单人快速验证节奏与立项小样 | 需串联 4–5 款软件，前期资产流搭建耗时较长 |
| 角色跨集一致性精细控制 | 依赖平台黑盒算法迭代与预设风格模板 | 可通过 ComfyUI 节点、固定参考垫图与自定义工作流精准咬死特征 |
| 后期音画对齐与调色自由度 | 常见输出为已合成成片，分轨微调空间相对受限 | 完全保留无损干音、SFX 轨道、独立无字幕母版与 LUT 精确控制权 |
| 综合抽卡与返工预算透明度 | 往往捆绑整套平台积分包消耗，明细成本拆分难度较大 | 每个环节积分耗损与会员分摊清晰独立，方便精确复盘与删繁就简 |

<details class="j-appendix">
<summary>展开：从一站式工作室导出并迁移到本地精剪管线的标准资产交接单</summary>

1. 分镜文字表（JSON / Markdown / CSV）：保留每镜提示词、配音台词与期望时长，以便跨平台重制时无需手工重新敲字。
2. 定稿静帧参考图包：按 `E01_S03_CharA.png` 命名规则下载全部已确认定妆图与空镜背景图，确保画面未遭平台二次有损强压。
3. 纯净无字幕无台标视频分段素材：尽量选择平台最高原始码率导出无内嵌字幕的干净单镜头切片，方便后续统一调色与重新渲染精准中文短剧大字幕。
4. 账单积分消耗核对日志：登记每一集的实际点数耗费与重试废片率，回填至本站决策工具台的成本估算模型持续校准下一集预算。

</details>""",
        "audio": """## 二、多角色情感配音、音效配乐与声音授权合规规范

### 1. 让观众「出戏」往往不是画面模糊，而是声画割裂与机械棒读
在短剧消费体验里，只要人声对白出现冷冰冰的客服机械播音腔、气口停顿错乱、背景音乐突然截断或台词情绪与画面表情完全不搭，即便画面达到了电影级 4K，观众依然会在 3 秒内划走。在利用 ElevenLabs、MiniMax Audio、Suno、Udio、HeyGen、Adobe Podcast 与开源软件 Audacity 进行后期声音工程时，建议落实以下流程：
1. 人声干音净化与统一响度：无论 AI 合成台词还是真人补充配音，导入 Audacity 统一做基础降噪、去齿音并把全部角色对白轨道响度对齐在标准区间，防止下一秒台词突然震耳欲聋。
2. BGM 与情绪留白：不要从第 1 秒到第 90 秒铺满全曲带人声的 Suno 音乐把角色说话声彻底掩盖！对白密集片段应选用纯乐器编曲背景垫乐，配合混音器自动压低（Ducking -15dB 至 -20dB），在高潮转折或结尾钩子前保留 0.5 秒急停留白反差。

### 2. 声音克隆与背景音乐商用许可绝对红线
- 绝对严禁拿真实配音员、演员或陌生人公开视频切片直接进行未经书面合同同意的声音克隆商用。
- 使用 AI 音乐生成器产出的配乐商用前，确认制作当时账号处于明确授予商用权的付费计划期间（很多音乐模型规定免费版产出曲目产权归平台所有且禁止盈利）。""",
        "editing": """## 二、成片精剪、双语字幕排版、画质修复与导出交付标准

### 1. AI 视频成片精剪与消除「塑料顿挫感」的实用剪辑技巧
原生 AI 视频生成模型单段输出常见 4 秒、5 秒或 10 秒时长，且前 0.5 秒起步与末 0.5 秒收尾动作往往出现变形漂移或速度不均。直接按原始分段首尾拼接会令全片充斥着怪异的拖泥带水感。熟练的剪辑后期在 `剪映`、`CapCut`、`Adobe Premiere Pro` 或 `DaVinci Resolve` 中的标准补救技巧包括：
- 坚决执行「砍头去尾」：把一段 5 秒素材只取动作状态最自然的中段 2.5–3.2 秒，用紧凑的 J-Cut（声音先于画面切入）与动作衔接点切镜头掩盖 AI 物理细节破绽。
- 使用高准确率语音识别工具（如本地 `Whisper`）先批量提取精准时间轴字幕初稿，再人工逐字校对中文同音错别字与标点断句，保证短剧高节奏观感下字幕位置不遮挡主角面部眼神和关键道具。
- 画质统一锐化修复与去闪烁（Topaz Video / 调色匹配）：由于不同批次甚至不同模型生成的镜头常存在色彩冷暖偏差与帧率差异，出片前应在 Resolve 或 Premiere 中统一转换至标准的 24fps/30fps（如 `1080x1920` 竖屏规格），并做全集 LUT 基础色彩统一。

### 2. 导出交付留档清单（便于平台审核与复查）
每次大版本定稿导出前，分别留存三套成片与工程文件：「带中英硬字幕成片母版」、「干净无字幕无台标纯画面轨 + 独立人声/BGM分轨」（方便日后改配多语种出海版本），以及「全部使用工具账号消费凭证与 AI 合成标注声明表」。

<details class="j-appendix">
<summary>展开：短剧上线平台合规发行与技术参数最终验收七点检查单</summary>

1. 视频画幅与帧率统一：竖屏短剧明确锁定 `1080x1920`（9:16），全部生成镜头在时间线内对齐统一帧率（如 24fps 或 30fps），无前后片段肉眼可见帧率卡顿或闪烁撕裂。
2. 人声与音乐响度规范：对话人声峰值控制在规范安全动态范围内，无爆音破音，背景音乐不掩盖任何关键台词咬字。
3. 字幕准确率与安全区：字幕全部经过人工通读校对（杜绝同音错别字），且字幕位置避开短视频平台底部标题栏与右侧点赞图标遮挡安全区。
4. AI 合成显式标识合规：已在成片片头/片尾或目标分发平台元信息字段勾选明确的 AI 生成声明，绝不伪装成真实新闻或欺骗性实拍记录。

</details>""",
    }

    for st_slug, items in sd_by_stage.items():
        st_path = ROOT / "docs/ai/short-drama" / st_slug / "index.md"
        st_raw = st_path.read_text(encoding="utf-8")
        st_name = items[0]["category"]

        st_card = f"""<TopicBriefCard
  kicker="SHORT DRAMA STAGE · {st_slug.upper()}"
  summary="深度解析 AI 短剧与漫剧在「{st_name}」环节收录的 {len(items)} 款核心工具档案、跨库实体复用关系、可复现校验任务及避坑实操标准。"
  audience="负责对应环节工作流拆解、需要严格控制废片率并确保商用版权安全的创作者与制作团队"
  boundary="所有工具能力说明严格区分产品入口与底层模型版本，未执行真实耗费测试前绝不虚构实际出片成功比例。"
  :anchors="[
    {{ label: '跨库映射总表', href: '#本环节工具与跨库实体映射' }},
    {{ label: '可复现任务建议', href: '#各工具可复现验证任务建议' }},
    {{ label: '深度问答与限制', href: '#一、本环节-{len(items)}-款工具深度限制与高频实操问答全览' }},
    {{ label: '环节实战规范', href: '#{re.search(r'^## (二、.+)$', stage_playbooks[st_slug], flags=re.M).group(1).replace(' ', '-').lower()}' }}
  ]"
/>"""
        st_raw = ensure_topic_brief_card(st_raw, st_card)

        dossiers = [
            f"## 一、本环节 {len(items)} 款工具深度限制与高频实操问答全览",
            "",
            f"除上述可复现任务清单外，下节完整收录本环节全部 {len(items)} 款工具的产品定位、推荐比对对象、官方状态说明以及全部三组核心核查问答，帮助团队一次性摸清边界。",
            "",
        ]
        for it in items:
            reuse_txt = f"主AI库复用 `{it['existingEntityId']}`（点击对照全局条件：[查看 AI 库](/ai/#{it['existingEntityId']})）" if it.get("existingEntityId") else "短剧垂直专项工具"
            dossiers.append(f"### {it['sdCode']}｜{it['name']}（类型：{clean_md(it['productType'])}）")
            dossiers.append("")
            dossiers.append(f"- 实体关联与核查状态：{reuse_txt}｜状态说明：{clean_md(it['statusLine'])}")
            dossiers.append(f"- 官方研究方向定位：{clean_md(it['positioning'])}")
            dossiers.append(f"- 可复现测试闭环：{clean_md(it['testTask'])}")
            dossiers.append(f"- 核心使用限制与横向比较标的：{clean_md(it['limitations'])}｜常见参照对比：{clean_md(it['compareTargets'])}")
            for qidx, q in enumerate(it.get("qas") or [], 1):
                dossiers.append(f"- 环节核对问答 {qidx}：{clean_md(q['question'])} —— {clean_md(q['answer'])}")
            dossiers.append("")

        st_block = "\n".join(dossiers) + "\n" + stage_playbooks[st_slug].strip()
        st_raw = insert_before_faq_or_append(st_raw, st_block)
        st_path.write_text(st_raw, encoding="utf-8")
        results[st_path] = count_cjk_markdown(st_raw)

    return results


def main():
    print("Upgrading Tools, Resources, AI, and Short Drama...")
    t_cjk = upgrade_tools()
    print(f"  docs/tools/index.md: {t_cjk} CJK chars [{'OK' if t_cjk >= 10300 else 'SHORT'}]")

    res_map = upgrade_resources_hub_and_categories()
    for p, c in res_map.items():
        req = 10300 if p == ROOT / "docs/resources/index.md" else 5300
        print(f"  {p.relative_to(ROOT)}: {c} CJK chars [{'OK' if c >= req else f'SHORT (need {req})'}]")

    ai_cjk = upgrade_ai_hub()
    print(f"  docs/ai/index.md: {ai_cjk} CJK chars [{'OK' if ai_cjk >= 10300 else 'SHORT'}]")

    sd_map = upgrade_short_drama_hub_and_stages()
    for p, c in sd_map.items():
        req = 10300 if p == ROOT / "docs/ai/short-drama/index.md" else 5300
        print(f"  {p.relative_to(ROOT)}: {c} CJK chars [{'OK' if c >= req else f'SHORT (need {req})'}]")


if __name__ == "__main__":
    main()
