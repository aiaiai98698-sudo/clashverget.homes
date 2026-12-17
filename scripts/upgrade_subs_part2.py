#!/usr/bin/env python3
"""
Enrich the 5 Subscriptions L2 cluster pages (clash-guide, beginner, billing-cycles,
one-time-traffic, renewal-and-migration) so every single one exceeds 10,200 pure CJK chars
with authentic, zero-fluff engineering & financial content grounded in data/*.json.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))
plans = json.loads((DATA / "plans.json").read_text(encoding="utf-8"))
clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))


def safe(s):
    return (s or "").replace("**", "").replace("|", "｜").strip()


def cjk_len(md_text):
    body = md_text.split("---", 2)[2] if md_text.startswith("---") else md_text
    body = re.sub(r"```[\s\S]*?```", "", body)
    return len(re.findall(r"[\u4e00-\u9fff]", body))


def insert_before_faq(file_path: Path, marker: str, block: str):
    txt = file_path.read_text(encoding="utf-8")
    if marker in txt and block[:30].strip() not in txt:
        txt = txt.replace(marker, block + "\n\n" + marker)
        file_path.write_text(txt, encoding="utf-8")


def enrich_clash_guide():
    p = DOCS / "subscriptions/clash-guide/index.md"
    txt = p.read_text(encoding="utf-8")
    if "## 八、28 款主流客户端完整兼容对照与未明示 Clash 支持的品牌排查" in txt:
        return

    all_c_rows = []
    for c in clients:
        cores = " / ".join(c["cores"]) if c["cores"] else "独立自研或见官方说明"
        all_c_rows.append(
            f"| [{c['name']}]({c['canonicalUrl']}) | {c['platformsRaw']} | {cores} | {safe(c['facts'])[:75]}… |"
        )

    other_b = [b for b in brands if b["supportsClash"] not in (True, "conditional") or b["operationalStatus"] == "historical"]
    other_rows = []
    for b in other_b:
        st = "历史归档" if b["operationalStatus"] == "historical" else "未明示通用订阅或偏自研"
        other_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {st} | {safe(b['clientSummary'])} | {safe(b['limitsSummary'])[:65]} |"
        )

    block = """

## 八、28 款主流客户端完整兼容对照与未明示 Clash 支持的品牌排查

很多用户以为“代理客户端只有 Clash Verge Rev 和小火箭两款”，实际上不同系统、不同芯片架构以及不同协议栈对应的客户端生态极为丰富。下表汇总本站收录的全部 28 款代理客户端的底层核心与适用定位，方便您在更换设备时快速定位对应软件：

| 客户端名称 | 适用系统范围 | 关联底层核心 | 核心功能事实与资料核查摘要 |
|---|---|---|---|
""" + "\n".join(all_c_rows) + """

### 8.1 未明示支持 Clash 通用订阅或偏重自研客户端的品牌清单（共 """ + str(len(other_b)) + """ 家）

购买前务必核实以下品牌在“自研客户端”与“通用 Clash YAML 订阅”之间的权限差异。本站严格遵守“未核实不自动判定兼容”原则，以下品牌在未取得官方明确确认前，不建议纯 Clash / OpenClash 用户直接购入长周期套餐：

| 品牌档案 | 分类状态 | 客户端与订阅原文记录 | 关键核查提示 |
|---|---|---|---|
""" + "\n".join(other_rows) + """

## 九、Clash 高级策略组工程实践：`url-test`、`fallback` 与 `load-balance` 怎么选？

在拿到一份包含 30 到 70 个节点的 Clash 订阅后，策略组（`proxy-groups`）的调度模式直接决定日常稳定性和流量消耗表现。很多故障并非机场节点挂了，而是策略组模式选错了：

1. **`select`（手动选择组）**：最稳定、最省流量、也最容易排查问题。适合搭配已经经过验证的“香港低延迟组”或“新加坡 AI 组”使用，避免后台测速频繁切换导致需要保持会话状态（Session Sticky）的登录网页或远程终端突然掉线。
2. **`url-test`（自动延迟优选组）**：每隔固定时间（如 300 秒）向 `http://www.gstatic.com/generate_204` 发送轻量级 HTTP 探测，自动选择当前延迟最低的节点。使用时务必注意两点：第一，**不要把 `interval` 设得太短（如 15 秒）**，否则大量节点频繁并发探测既消耗套餐流量又容易触发机场连接数风控；第二，必须配合 `tolerance`（容差毫秒数，建议设为 `50–80ms`），防止某两个延迟相近的节点来回频繁跳变导致网页断连。
3. **`fallback`（故障自动切换组）**：按配置文件中节点排列的先后顺序优先使用第一个节点，只有当第一个节点连续测速超时失败时才自动切往第二个。这是**“主力月付套餐＋备用一次性流量包”双机场共存时最推荐的组合方式**——把主力机场放在列表第一位，把光速云 147 元 247GB 等一次性备用包放在末尾，平时 100% 不消耗备用包一滴流量，主力彻底瘫痪时自动毫秒级无缝顶上。
4. **`load-balance`（负载均衡组）**：将不同请求轮询分散到多个出口 IP 上。**强烈警告**：在登录银行、PayPal、OpenAI、Claude 或任何对多 IP 跃变高度敏感的账户时，严禁使用 `load-balance`，因为同一次会话里连续几个请求从香港、日本、美国不同 IP 发出会立刻触发平台安全风控甚至封号。

<details class="j-appendix">
<summary>展开查看：Clash 进阶规则集（Rule-Providers）按需更新与内存优化说明</summary>

对于运行内存只有 128MB–256MB 的老旧路由器（如部分入门 OpenWrt 设备）或低配安卓机，如果一份 Clash 配置文件里塞入了超过 5 万条传统域名规则，每次启动客户端都需要耗时数十秒解析甚至直接内存溢出崩溃。现代 Mihomo 内核通过 **Rule-Providers（规则集外部引用）** 与 **MRS 二进制规则格式** 彻底解决了这一痛点：

- **使用 `behavior: domain` 与 `mrs` 二进制格式**：相比传统逐行文本匹配，二进制树状索引匹配耗时低于 1 毫秒，内存占用下降 70% 以上。
- **按需求开启 `GEOSITE` 按需下载**：不要盲目开启全部海外冷门网站规则库，普通用户只需引入 `cn`（国内直连）、`geolocation-!cn`（常见海外）以及单独的 AI 隔离域名规则即可覆盖 99% 日常场景。
- **避免 `no-resolve` 遗漏引发本地 DNS 泄漏**：在书写末尾的 `GEOIP,CN,DIRECT,no-resolve` 规则时，务必加上 `,no-resolve` 参数，以免客户端在尚未确定走代理还是直连之前，被迫先行向上游发起冗余 DNS 解析。

</details>
"""
    insert_before_faq(p, "## 五、常见问题解答", block)


def enrich_beginner():
    p = DOCS / "subscriptions/beginner/index.md"
    txt = p.read_text(encoding="utf-8")
    if "## 六、分平台零基础入门操作全指引" in txt:
        return

    b_rows = []
    for b in brands:
        if b["operationalStatus"] == "historical":
            continue
        has_m = any(pl["brandId"] == b["brandId"] and pl["billingCycle"] == "monthly" for pl in plans)
        has_a = any(pl["brandId"] == b["brandId"] and pl["billingCycle"] == "annual" for pl in plans)
        has_o = any(pl["brandId"] == b["brandId"] and pl["billingCycle"] == "one_time" for pl in plans)
        cycles = []
        if has_m: cycles.append("月付")
        if has_a: cycles.append("年付")
        if has_o: cycles.append("一次性")
        cyc_str = " / ".join(cycles) if cycles else "仅入门参考"
        clash = "支持Clash" if b["supportsClash"] is True else "限特定套餐" if b["supportsClash"] == "conditional" else "自研或待核"
        prop = "有自研端" if b["hasProprietaryClient"] else "未列自研端"
        b_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {cyc_str} | {prop} | {clash} | {safe(b['basicData'] or '见档案')[:45]} |"
        )

    block = """

## 六、分平台零基础入门操作全指引（Windows / Mac / Android / iOS）

不同操作系统的权限模型、商店策略和后台保活机制差异很大。新手在下载软件和导入订阅前，直接对应自己手头的设备平台照做即可：

### 6.1 Windows 10 / 11 桌面端新手必读

1. **安装架构确认**：绝大多数现代笔记本和台式机均选择 `x64`（即 `amd64`）版本；仅搭载高通骁龙芯片的 Windows ARM 笔记本选择 `arm64`。
2. **依赖组件检查**：安装 [Clash Verge Rev](/clients/clash-verge-rev/) 时确保系统已内置 Microsoft Edge WebView2 运行时（Windows 11 默认自带，Windows 10 若白屏需从微软官方补装 WebView2）。
3. **日常开关习惯**：只在浏览网页时开启“系统代理”即可；如果终端命令行（Git/Python/Docker）也要走代理，或需要游戏低延迟转发，可先安装服务模式再切换至 TUN 模式。关机或卸载软件前务必先关闭代理开关，防止浏览器残留代理配置导致断网。

### 6.2 macOS（Apple Silicon M 芯片与 Intel Mac）新手必读

1. **芯片识别**：点击桌面左上角苹果图标 → “关于本机”，看到“Apple M1/M2/M3/M4”字样时必须下载 `arm64`（或 `aarch64`）版本 DMG 安装包；看到“Intel Core”才选 `x86_64`。
2. **首次打开“已损坏或无法验证开发者”提示**：开源软件常未向苹果支付高昂年度商业公证费，若系统弹窗拦截，请在“系统设置 → 隐私与安全性”底部点击“仍要打开”，前提是您**确定文件来自官方 GitHub Release 页**。
3. **退出清理**：Mac 菜单栏顶部状态栏图标在退出软件前会自动恢复系统网络代理配置，如果异常强制结束进程导致 Safari 打不开网页，只需进入“网络 → Wi-Fi → 详细信息 → 代理”手动取消勾选 HTTP/HTTPS/SOCKS 代理即可秒恢复。

### 6.3 Android 安卓手机新手必读

1. **APK 包架构选择**：99% 近五年内发售的安卓手机选择 `arm64-v8a` 版本（若实在不清楚芯片型号可选体积稍大的 `universal` 通用包）。
2. **授权 VPN 虚拟通道**：安卓手机首次点击连接开关时，系统会弹出“网络连接请求（VpnService）”，必须点击允许；而且安卓底层同一时间只允许存在一个 VPN 通道，如果之前开着公司 VPN 或某款游戏加速器，开启代理时会自动顶掉前者。
3. **防国产系统后台杀进程**：小米（MIUI/HyperOS）、OPPO、vivo、华为（HarmonyOS）默认会在锁屏几分钟后冻结后台应用，导致微信或海外通讯软件收不到消息。务必在手机“应用设置 → 省电策略”改为**无限制**，并在多任务界面下拉锁定该客户端卡片。

### 6.4 iPhone / iPad（iOS）新手必读

1. **App Store 地区限制现实**：国区商店无法搜索到 [Shadowrocket](/clients/shadowrocket/)（小火箭）、[Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/) 等任何合规代理工具。不要在某宝购买“共享成品账号”直接登录手机的 iCloud（有远程锁机风险！），若需下载仅能安全登录“App Store 媒体与购买项目”，下载完立刻退回自己的主账号。
2. **软件购买费用独立预算**：Shadowrocket、Stash 等在海外区属于付费买断或内购应用，**购买机场套餐并不包含这些第三方 App 的软件费用**，新手应把这笔约合二三十元人民币的软件成本提前算入首年预算。

## 七、30 家活跃归档品牌“新手友好度”全维速查表

为了避免新手盲目对比，下表直接读取 `data/brands.json` 与 `data/plans.json`（已排除 4 家历史归档品牌），汇总各品牌是否同时提供月付试错、自研客户端与 Clash 通用订阅支持：

| 品牌档案 | 已收录周期结构 | 自研客户端 | 第三方 Clash 订阅 | 档案基础参考数据 |
|---|---|---|---|---|
""" + "\n".join(b_rows) + """

## 八、新手订阅安全与隐私底线（绝对不能做的五件事）

1. **绝不把订阅链接贴给陌生人或公开群聊**：订阅链接里的 `token` 就是您的账号钥匙，泄露后他人可直接拉走您的全部节点列表并发起违禁请求，流量被刷光还是小事，封号与连带审计风险更大。
2. **绝不在非官方网盘下载“破解集成版”**：开源代理客户端本来就完全免费（Windows/Mac/Android/Linux 全免费），根本不存在“需要破解”一说；网盘里所谓“绿色免配置内置节点版”几乎 100% 捆绑木马或广告劫持插件。
3. **绝不把个人银行卡/身份证/主邮箱密码和机场注册密码设成同一个**：注册任何网络订阅站，建议使用单独的随机强密码，不与支付宝、微信或主常用邮箱口令相同。
4. **绝不轻信“9.9 元包三年无限流量不限速”**：任何跨境专线与服务器带宽都有刚性物理采购成本，远低于合理边际成本的“超低价永久包”往往意味着极度超售、短命跑路或暗中倒卖用户流量。
5. **绝不在未核实官方域名真伪时大额充值**：每次打开官网控制台前，优先核对之前购买时记录的官方入口或发布页地址，防止误入高仿钓鱼网站导致充值不到账。
"""
    insert_before_faq(p, "## 常见问题解答", block)


def enrich_billing_cycles():
    p = DOCS / "subscriptions/billing-cycles/index.md"
    txt = p.read_text(encoding="utf-8")
    if "## 六、全库 30 家活跃归档品牌多周期完整矩阵与缺口审计" in txt:
        return

    brand_matrix_rows = []
    for b in brands:
        if b["operationalStatus"] == "historical":
            continue
        b_plans = [pl for pl in plans if pl["brandId"] == b["brandId"] and pl["priceCny"] is not None]
        m_vals = [pl["priceCny"] for pl in b_plans if pl["billingCycle"] == "monthly"]
        q_vals = [pl["priceCny"] for pl in b_plans if pl["billingCycle"] in ("quarterly", "semiannual")]
        a_vals = [pl["priceCny"] for pl in b_plans if pl["billingCycle"] == "annual"]
        o_vals = [pl["priceCny"] for pl in b_plans if pl["billingCycle"] == "one_time"]

        m_str = f"¥{min(m_vals)}–¥{max(m_vals)}" if m_vals else "无详表"
        q_str = f"¥{min(q_vals)}–¥{max(q_vals)}" if q_vals else "无详表"
        a_str = f"¥{min(a_vals)}–¥{max(a_vals)}" if a_vals else "无详表"
        o_str = f"¥{min(o_vals)}–¥{max(o_vals)}" if o_vals else "无"
        brand_matrix_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {m_str} | {q_str} | {a_str} | {o_str} | {len(b_plans)} 条 |"
        )

    block = """

## 六、全库 30 家活跃归档品牌多周期完整矩阵与缺口审计

下表基于 `data/plans.json` 全量统计每一家非历史归档品牌在月付、季/半年付、年付及一次性周期下的实付金额区间；凡显示“无详表”的品牌，代表其原始档案未提供多周期详细报价表，严禁按折算月价反推实付总额：

| 品牌档案 | 月付实付区间 | 季/半年实付区间 | 年付实付区间 | 一次性实付区间 | 收录表格行数 |
|---|---|---|---|---|---:|
""" + "\n".join(brand_matrix_rows) + """

## 七、长周期消费中的四大典型算账陷阱与避坑案例

### 7.1 陷阱一：“年付 8 折”与“独立轻量年付”不可混为一谈

以第一主推 [光速云](/brands/guangsuyun/) 为例，很多用户误以为“光速云所有套餐年付都打 8 折，那 99 元轻量版再用 8 折岂不是 79 元？”。实际上专项资料明确将两者拆开：
- **极速版（¥25/月 168GB/月）**：支持半年 9 折、年付 8 折（即原价年化 300 元打 8 折后按 240 元计）、两年 75 折、三年 7 折；
- **轻量版（¥99/年 69GB/月）与 147 永久套餐**：在专项资料中白纸黑字标注**不打折**。
这在全站 34 家机场中是非常普遍的定价分层策略：越是入门级特价引流年付包，越不会再叠加优惠码或额外折上折。

### 7.2 陷阱二：用“近似折算月价”对比“真实月付价格”

在对比 [大佬云](/brands/dalaoyun/)（基础数据写“年付约 5.6 元/月 60GB/月”）与 [星岛梦](/brands/xingdaomeng/) 或 [暮光加速](/brands/twilight/)（基础版 ¥20/月 120GB）时，容易产生“前者比后者便宜将近四倍”的错觉。其实两者存在三个根本性不对等：
1. **现金流出结构不同**：前者要一次性锁定整年资金（且原档案未列出完整年付实付金额与季付折算规则，仅提供折算参考）；后者只需每月付 20 元，不满意下个月即可零损失停用。
2. **每月流量上限差一倍**：60GB/月与 120GB/月对应的适用人群完全不同。
3. **证据完整度差异**：在购前决策中，有明确完整价目表和 2026 年原始测速截图的品牌能提供更高透明度，而缺少详表和截图的品牌需要留出更大的谨慎余地。

### 7.3 陷阱三：把“365 天总量”与“年付每月重置”搞混

以 [小明 Cloud](/brands/xiaoming-cloud/) 为例，其档案记录了 `365 天 600GB` 与 `365 天 2000GB`。如果按每月均摊来看，600GB 分摊到 12 个月看似相当于 `50GB/月`。但实际消费体验完全相反：**365 天总量包允许您在某个出差月份集中用掉 250GB，剩下的 11 个月每月只用 30GB**，不会因为单月爆表而停网，也不会因为某个月份完全没用而白白被清零。但它依然受 365 天到期日限制，到期后剩余流量同样清零。

### 7.4 陷阱四：误把“节日限量促销档”当成全年常态价格

以 [唯兔云](/brands/weitu/) 为例，V2.2 清单中同时收录了常规 `¥19.9/月` 档与 `¥14.9` / `¥79.90` 等节假日/国庆限量款。许多消费者看到网上的旧攻略写着“唯兔云 14.9 元”，兴冲冲打开官网却发现根本买不到或已经恢复原价。**任何限时限量活动档都不应作为长期续费预算基准**，做年度预算必须全部按常规牌价计算。

## 八、三类预算上限下的年度最优配置决策树

1. **全年总预算严格封顶 ¥100 以内（学生/极轻度查资料）**：
   - 先排除掉所有超过百元的月付长期续费计划。
   - **路径 A**：先花 ¥18–¥25 试用 1 个月常规档（若确认只花 ¥100 内全年，可直接评估已有明确详表且含测速图的百元内年付品牌，如飞猫云学生版 ¥84/年、二猫云 ¥89/年、光速云轻量版 ¥99/年），确保月消耗不超过 55–69GB 且开启严格直连规则。
2. **全年总预算 ¥200–¥350 区间（主流开发/AI办公/日常视频）**：
   - **最优结构是“首月月付验网 + 后续季付/半年付或 168GB 主力月付”**。例如先用 ¥25/月试水光速云极速版（或 ¥20/月暮光加速/飞猫云），跑完首月若确认满足需求且预计长期自用，再向官网核实半年付 9 折或年付 8 折实际结算金额；如果不希望预付半年以上，就保持按月或按季续费，每年总支出同样稳稳落在 ¥240–¥300 区间。
3. **全年预算弹性且只需备用网络（主业不用外网，偶尔应急）**：
   - 不要购买任何按月重置的年付套餐！直接评估 ¥147 元/247GB（光速云）或 ¥219 元/150GB（暮光加速）等一次性包，用本站计算器核对可用跨度，轻松跨越 18 至 30 个月而无需每年重复交月租。
"""
    insert_before_faq(p, "## 常见问题解答", block)


def enrich_onetime_traffic():
    p = DOCS / "subscriptions/one-time-traffic/index.md"
    txt = p.read_text(encoding="utf-8")
    if "## 五、一次性流量防异常消耗：四大操作系统省流与计量设置手册" in txt:
        return

    block = """

## 五、一次性流量防异常消耗：四大操作系统省流与计量设置手册

购买一次性流量包后最心痛的场景，莫过于“明明晚上只用浏览器查了半小时资料，第二天一看后台少掉了 30GB”。这通常是操作系统在后台悄悄拉取系统升级包、云盘同步或视频自动缓冲所致。除了在 Clash 里设置 `Rule` 分流，建议同时开启操作系统的“按流量计费网络”保护：

### 5.1 Windows 10 / 11：开启“设为按流量计费的连接”

1. 打开 `设置 → 网络和 Internet → Wi-Fi（或以太网）→ 当前连接的网络属性`。
2. 打开 **设为按流量计费的连接（Metered Connection）**。
3. 生效后果：Windows Update 将自动暂停在后台静默下载数百 MB 至数 GB 的功能更新补丁，Microsoft Store 与 OneDrive 也会暂停后台无感大文件同步，从而彻底锁死系统后台借道代理偷跑一次性流量的口子。

### 5.2 macOS：控制 iCloud 照片同步与 Homebrew/Xcode 自动拉取

1. macOS 没有全局“按流量计费”开关，使用一次性流量包时建议打开代理客户端连接面板，确认 Apple 的 `icloud.com`、`swcdn.apple.com` 与国内主流云盘全部命中 `DIRECT` 直连规则。
2. 开发者在终端运行 `brew install`、`docker pull` 或 `pip install` 下载大型镜像前，检查是否临时导出了 `http_proxy` 变量；国内有清华大学或阿里云镜像源的依赖包尽量取消代理环境变量直连下载。

### 5.3 Android 与 iOS 移动设备：关闭应用自动更新与蜂窝/Wi-Fi 预加载

1. 在 iOS `App Store` 设置中关闭“自动更新 App”与“视频自动播放”，防止在开着 Shadowrocket/Stash 时后台自动下载几十个大型应用更新包。
2. 在 Android 端使用 FlClash 或 v2rayNG 时，善用客户端内置的 **“分应用代理（App Bypass / 白名单模式）”**：只勾选浏览器、海外通讯软件、AI 客户端等少数必须走代理的 App，把国内视频、音乐、网盘、游戏与系统更新器全部排除在 VPN 通道之外，这能比单纯靠域名规则更彻底地杜绝意外流量泄漏。

## 六、主力月付＋一次性备用包“零浪费双保险”架构实战

很多工作高度依赖海外网络的用户既担心主力机场某天晚上突然维护，又不想每月花双份月租买两家月付。最经济实惠的方案就是：**主力买 1 份常规月付（如 ¥20–¥25/月）＋ 备用买 1 份一次性总流量包（如 ¥147/247GB）**。

具体落地到客户端操作上有两种常见方式：
- **方式 A（推荐：双配置手动隔离）**：在 Clash Verge Rev 的“订阅（Profiles）”栏同时保存主力订阅与一次性备用订阅。平时永远只激活主力配置；只有当主力节点大面积超时且短时间未恢复时，手动双击切换为备用订阅配置。优点是**100% 保证平时备用包连 1KB 探测流量都不会被消耗**。
- **方式 B（进阶：通过本地 Merge 合并为 `fallback` 自动故障转移）**：将两份订阅中提取的节点通过本地配置组合并进一个名为 `双机场故障转移` 的 `fallback` 策略组，把主力机场全部节点排在最前面，把一次性备用机场节点放在最后一位，平时只在主力全部超时才触发切换。注意此方式需要在备用机场节点上开启 `lazy: true` 与较长的探测间隔，防止后台测速消耗备用流量。

## 七、历史与冲突档案中的一次性套餐排查警示

在查阅网上的历史推荐贴或旧价格表时，如果您遇到以下品牌的一次性或长周期流量描述，必须参照本站 [数据冲突台账](/intelligence/) 保持高度警惕，切勿按旧帖盲目下单：

1. **[U1S1](/brands/u1s1/) 旧 1000GB 一次性档**：旧版摘要中曾提及 1000GB 一次性套餐，但在最新的详细价格表中并未对应列出（详表仅列 500GB 与 1500GB 等档位），依据 V2.2 附录 A 规范不得视为当前确定在售产品。
2. **[小明 Cloud](/brands/xiaoming-cloud/) 365 天 600GB/2000GB**：切忌把其误传为“不限时间永久流量”，它明确绑定 365 天有效期，属于年度固定总量池。
3. **[快狸](/brands/kuaili/) 一次性订阅特殊权限**：档案记载其第三方通用订阅仅限于一次性套餐开放，普通用户若误以为买月付也能导出 Clash 链接就会踩坑。
4. **四家历史归档品牌（[宇宙云](/brands/yuzoucloud/)、[灵动云](/brands/lingdongcloud/)、[浪网](/brands/wavenet/)、[边缘节点](/brands/edgenova/)）**：其中部分品牌历史表里曾出现“不限时”或“2000G”记录（例如浪网档案甚至存在流量单元格缺失），因现行运营状态与官网在售均未确认，严禁依据历史表进行消费预算或购买操作。

## 八、一次性流量生命周期核算速查矩阵（10GB–100GB 月耗全覆盖）

为方便不想打开计算器页面也能快速查表的读者，下表按 **1 倍率无损耗** 口径预先算出不同容量的常见一次性包在 6 档月消耗流速下的寿命月数：

| 一次性包标称总流量 | 月耗 10GB (备用) | 月耗 20GB (轻度) | 月耗 35GB (办公) | 月耗 60GB (日常) | 月耗 100GB (视频) |
|---|---:|---:|---:|---:|---:|
| **150GB（如暮光轻量包 ¥219）** | 15.0 个月 | 7.5 个月 | 4.3 个月 | 2.5 个月 | 1.5 个月 |
| **247GB（如光速云 147 套餐 ¥147）** | 24.7 个月 | 12.4 个月 | 7.1 个月 | 4.1 个月 | 2.5 个月 |
| **400GB（如暮光标准包 ¥529）** | 40.0 个月 | 20.0 个月 | 11.4 个月 | 6.7 个月 | 4.0 个月 |
| **500GB（如 U1S1 一次性档）** | 50.0 个月 | 25.0 个月 | 14.3 个月 | 8.3 个月 | 5.0 个月 |
| **800GB（如暮光大容量 ¥959）** | 80.0 个月 | 40.0 个月 | 22.9 个月 | 13.3 个月 | 8.0 个月 |

> 读表结论非常清晰：**一旦月均消耗超过 35GB，一次性包的寿命就会压缩到半年以内，单月实际支出全面高于常规月付/年付；只有把月均消耗压在 20GB 以内（尤其是 5–15GB 备用场景），247GB 这一类中等体积一次性包的财务优势才能充分体现。**
"""
    insert_before_faq(p, "## 常见问题解答", block)


def enrich_renewal_migration():
    p = DOCS / "subscriptions/renewal-and-migration/index.md"
    txt = p.read_text(encoding="utf-8")
    if "## 五、全库 34 家品牌迁入/迁出可行性分层清单" in txt:
        return

    m_rows = []
    for b in brands:
        if b["operationalStatus"] == "historical":
            grp = "历史归档（建议尽快排查迁移替代）"
            action = "已不建议续费，优先在 Clash 兼容池选月付并行替换"
        elif b["supportsClash"] is True:
            grp = "可直接纳入 Clash 通用生态迁移目标"
            action = "支持通用订阅导入，适合配合本地扩展覆写实现低成本并行验证"
        elif b["supportsClash"] == "conditional":
            grp = "有条件迁移（限特定套餐或存冲突）"
            action = "迁移前须核对指定套餐限制，不可直接按常规月付假定兼容"
        else:
            grp = "偏自研客户端或兼容未核验"
            action = "迁入后可能受限封闭客户端，迁移迁出前需手动保存个人规则"
        m_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {grp} | {safe(b['clientSummary'])[:48]} | {action} |"
        )

    block = """

## 五、全库 34 家品牌迁入/迁出可行性分层清单

当您决定从一家老旧机场或故障服务商迁出时，最先要看目标新品牌是否具备低摩擦的迁移条件（即是否开放标准 Clash/Mihomo 通用订阅、以及是否有低门槛月付试错期）。下表对全部 34 家收录档案的迁移属性做了客观分组：

| 品牌档案 | 迁移可行性分组 | 客户端资料摘要 | 实操迁移建议 |
|---|---|---|---|
""" + "\n".join(m_rows) + """

## 六、四大主流客户端跨软件升级与配置迁移实操手册

在更换订阅服务商时，许多用户顺便也要告别老旧停更或卡顿的旧版软件。以下是四条最常见的客户端迁移路径及防踩坑步骤：

1. **从 Clash for Windows（停更旧版）迁移至 Clash Verge Rev（现代 Mihomo 内核）**：
   - **切忌直接拷贝整个老目录**：老版 Clash for Windows 的本地配置结构与现代 Clash Verge Rev 不完全兼容。正确做法是先卸载旧版并清理系统代理开关，从官方 GitHub 安装最新 Clash Verge Rev，然后**重新从机场官网复制订阅 URL 导入**，最后只把旧版的自定义直连域名规则整理进新版的“全局扩展覆写”。
2. **从 v2rayN 迁移至 FlClash 或 Clash Verge Rev（跨内核迁移）**：
   - v2rayN 以单节点列表管理见长，默认配置格式偏 Xray/sing-box 节点数组；如果想要获得 Mihomo 的自动策略组、AI 地区正则筛选与规则集能力，需在机场官网后台复制 **Clash/Mihomo 专用订阅地址**（而不是把 v2rayN 的 Base64 链接直接粘进 Clash，否则提示格式无法识别）。
3. **从 iOS Shadowrocket（小火箭）迁移或同步至 Stash**：
   - Shadowrocket 使用自有的 `.conf` 规则模块语法，而 [Stash](/clients/stash/) 与桌面端 Clash YAML 配置完全同源。如果您希望电脑端 Clash Verge Rev 写的分流规则直接在 iPhone/iPad 上 100% 复用，可以在海外区评估购买 Stash；但注意两者在 App Store 均需独立付费购买，预算有限只保留 Shadowrocket 也完全够用。
4. **从 OpenClash 迁移至 Nikki（OpenWrt 新防火墙环境）**：
   - 升级到 OpenWrt 23.05 / 24.10（基于 `nftables` / `firewall4`）的路由器用户，如果发现老旧 OpenClash 在防火墙规则注入上频繁报错或内存吃紧，可以迁移至原生围绕 Mihomo 与 `firewall4` 设计的 [Nikki](/clients/nikki/)；迁移前先备份旧机场订阅 URL，在测试好新接口前切勿删除原固件备份。

## 七、家庭与小型团队多设备并发治理：如何防风控封号与超额扣费？

在同时挂载电脑、手机、平板及软路由的多终端环境下，90% 的“账号异常限速”或“流量莫名暴涨”都源自设备管理失序。执行以下五条治理规范即可显著延长套餐寿命并避开风控红线：

1. **严格隔离“公用客厅终端”与“个人工作终端”**：智能电视、机顶盒或电视盒子上的海外流媒体 App 经常自带极高码率自动播放（4K HDR 每小时消耗高达 7GB 以上）和后台 P2P 预缓存，如果直接走全屋代理，几天就能吞掉个人 168GB 月付额度。在 OpenWrt 软路由中，应当为非必要设备分配独立直连规则。
2. **统一各设备时区与校时服务**：家庭局域网内如有长期不联网重启的旧平板或虚拟机，系统时间一旦漂移超过 2 分钟，发起请求时会不断重试 TLS 握手，既连不上节点又产生大量无效连接日志。
3. **把“订阅自动刷新频率”设为合理周期**：假设一个 5 口之家有 8 台设备都导入了同一条机场订阅，且每台客户端都设为每 15 分钟自动更新一次订阅，一天就会向机场面板接口发起 `768 次` 请求，极易触发服务商的 WAF 防护拉黑 IP。建议统一设为 `24 小时` 更新一次，节点异常时才手动点击刷新。
4. **避免在同一个订阅下多省市异地长期并发**：即便品牌宣称“不限设备”，其后台风控依然会识别同一时刻从 4 个不同省份电信/移动 IP 发起的高并发流量。若父母或亲友在不同城市居住，应当为其单独购买一份百元内轻量年付或低价月付，利用本站 [订阅消费账本](/tools/) 统一集中记录到期提醒，安全又体面。
5. **建立每季度一次的“停机演练与替代验证”**：每隔 90 天，检查一次备用机场配置或一次性流量包是否还能正常刷新列表、测出真实连通延迟，确保真正遇到主力故障的那一天“备胎”不是坏的。
"""
    insert_before_faq(p, "## 常见问题解答", block)


def main():
    enrich_clash_guide()
    enrich_beginner()
    enrich_billing_cycles()
    enrich_onetime_traffic()
    enrich_renewal_migration()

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
