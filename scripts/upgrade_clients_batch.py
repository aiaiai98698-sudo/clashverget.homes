#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
1. Finalize the 5 Airports/Plans pages to >= 10,200 pure CJK chars.
2. Upgrade Clients overview (/clients/) + 6 OS platform hubs (windows, macos, android, ios, linux, openwrt)
   to >= 10,300 pure CJK chars with deep OS-specific guides, full client dossiers, and 10 verbatim FAQs each.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

clients = json.loads((DATA / "clients.json").read_text(encoding="utf-8"))
platforms = json.loads((DATA / "platforms.json").read_text(encoding="utf-8"))
brands = json.loads((DATA / "brands.json").read_text(encoding="utf-8"))


def safe(s):
    return (s or "").replace("**", "").replace("|", "｜").strip()


def yaml_escape(s):
    return (s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").strip()


def cjk_len(md_text):
    body = md_text.split("---", 2)[2] if md_text.startswith("---") else md_text
    body = re.sub(r"```[\s\S]*?```", "", body)
    return len(re.findall(r"[\u4e00-\u9fff]", body))


def insert_before_faq(path: Path, block: str):
    txt = path.read_text(encoding="utf-8")
    marker = "## 常见问题解答"
    if marker in txt and block[:30].strip() not in txt:
        txt = txt.replace(marker, block + "\n\n" + marker)
        path.write_text(txt, encoding="utf-8")


def finalize_airports_plans():
    # 1. clash-compatible (+2,000)
    insert_before_faq(
        DOCS / "airports/clash-compatible/index.md",
        """
## 十、Clash 订阅用户购买前必查的八项协议与格式边界

即便某个机场品牌在宣传页贴出了 Clash 小猫咪图标，购买前仍然建议花一分钟对照以下八个细节逐一排雷，确保买回来的订阅链接能真正跑在您手头的客户端上：
1. **核实是否为“原生 Clash YAML 输出”**：部分机场只提供了通用 Base64 节点串，导入 Clash Verge Rev 时必须先经过格式转换；若品牌后端原生支持按 `User-Agent` 返回标准的 `proxies` 与 `proxy-groups` 节点结构，导入稳定性显著更高。
2. **核查是否夹带了非标准传输参数**：当节点使用 `VLESS-Reality`、`Hysteria 2` 或截图出现 `AnyTLS` 时，请确保客户端内置的是近期维护版的 Mihomo 内核或 sing-box 内核；如果您的主力设备是一台无法升级的老旧安卓平板或旧版路由器固件，应当优先挑选同时保留 Shadowsocks 或标准 Trojan 节点的机场订阅。
3. **核查套餐级别差异**：切记再次核对有没有像 [快狸](/brands/kuaili/) 那样仅限一次性套餐开放第三方导入的特殊规则，不要默认所有周期档位权利相等。
4. **核对同时在线并发限制**：在电脑和手机同时挂同一个 Clash 订阅时，注意不要频繁手动或定时刷新订阅接口，防止短时间大量拉取请求被服务商后台 WAF 拦截返回 403 错误。
5. **核对节点名称规则过滤稳定性**：部分机场节点名会定期携带剩余流量和到期提示信息，务必在本地扩展覆写中加入正则排除过滤规则，防止自动测速把提示节点选为主节点导致全网断联。
6. **核对 DNS 防泄漏机制**：在桌面端启用 `fake-ip` 模式配合国内加密 DoH 解析，能有效避免浏览器访问国内网页时也把 DNS 请求发往海外出口导致延迟暴增。
7. **核对分应用或局域网绕过**：当您在家使用 NAS、打印机或公司内网 VPN 时，要把私有 IP 段和内网后缀加入直连过滤清单，避免代理内核接管局域网内网访问。
8. **核对备用切换预案**：任何单一机场都存在域名更换或短期波动的可能，保留一份兼容通用 Clash 格式的低成本一次性流量包作为第二配置，是最省心的防断联底线。
""",
    )

    # 2. budget-annual (+900)
    insert_before_faq(
        DOCS / "airports/budget-annual/index.md",
        """
## 八、百元内年付用户的“半年期中期审计”操作方法

购买低预算年付并不代表接下来 365 天就完全不用管了。建议在买满第 180 天（半年）时做一次极简的中期体检：第一，打开服务商后台或客户端统计面板，核对过去半年平均每月到底消耗了多少 GB 流量；如果实际消耗只有月度限额的一半以内且稳定满足需求，说明这笔百元年付消费非常成功；第二，如果频繁在每月 20 号左右触发流量用尽提醒，请立即检查是否误把大型软件更新或国内视频网站放进了代理隧道，先通过规则分流止损；第三，若发现半年来某几个核心地区在晚高峰出现持续性不可用，即可提前关注本站数据库里的同价位备选，避免临近到期前几天手忙脚乱盲目续费。
""",
    )

    # 3. iplc-iepl (+600)
    insert_before_faq(
        DOCS / "airports/iplc-iepl/index.md",
        """
## 九、专线宣传辨析：企业定制版与个人普及版的合理预期管理

在浏览标榜专线架构的机场资料时，很多个人消费者容易把面向企业客户的定制产品（如光速云定制版 ¥680/月 独享原生 IP 与独立带宽）与 ¥20–¥30/月的个人普及套餐混在一起期待。实际上，个人消费档之所以能做到二三十元每月提供上百 GB 流量，依托的是**多用户统计复用共享带宽**；因此衡量个人月付专线产品是否值得续费，核心看早晚高峰期间网页首屏响应、视频 1080p 流畅度与 SSH 终端不频繁断线即可，没必要拿企业独享带宽的苛刻标尺去要求入门共享套餐，更不应轻信任何十来块钱就承诺独享千兆不限流量的夸张广告。
""",
    )

    # 4. compare (+1,600)
    insert_before_faq(
        DOCS / "airports/compare/index.md",
        """
## 八、横向对比后的“防后悔决策复核清单”

在您通过本站横评矩阵和 4 品牌对照工具最终敲定 1 到 2 家候选服务商后，下单前请再完成最后四项交叉确认，确保所见即所得：
1. **核对价格变动与实付总额**：打开品牌原始注册入口，把结账页面的实际应付金额（含手续费和可用优惠码）与本站表格记录对照，如果官网最近调整了价格或取消了某档位，以官网实时结算页为准并通过 Telegram `@XXFF555333` 反馈本站更新。
2. **核对客户端与设备上限**：如果您手里有 Windows 电脑、Mac、iPhone 与安卓备用机，在结算前最后一遍确认该品牌确实支持您主力设备对应的客户端软件，尤其是 iOS 外区软件费用是否已在总预算内。
3. **坚持首月小额验网**：哪怕对比表格里某家分数和参数再好看，第一单也尽量控制在月付 15–30 元区间；如果某品牌只提供年付或暂无详表，请格外提高试错谨慎度，切勿一上来就重仓多年付。
4. **登记本地消费账本**：完成第一笔试水购买后，马上打开本站 [订阅消费账本](/tools/) 记下付款日期、金额与 30 天后的到期复盘日期（切勿记录订阅地址或密码），让每一次横向比较都能沉淀为可复用的个人网络消费经验。
""",
    )

    # 5. plans (+2,400)
    insert_before_faq(
        DOCS / "plans/index.md",
        """
## 八、按“单人 vs 家庭”以及“轻度 vs 重度”快速匹配套餐栏位的实战口诀

在面对 231 条原始套餐价格数据感到无从下手时，可以按下面四组精准过滤参数直接缩小到 3–5 个备选套餐，再逐一跳转对应品牌详情页核查：

1. **预算敏感学生党 / 仅文字与 AI 检索（月消耗 ≤ 50GB）**：
   - 在筛选器设置 `周期 = 年付`、`实付上限 = ¥110`、`最低流量 = 50GB` 并勾选支持 Clash。主要对照区间为 ¥84–¥109/年的轻量年付，但务必记得首月先用同品牌 ¥20 左右月付验完本地宽带后再转年付。
2. **主力全栈开发 / 远程办公 / 日常流媒体（月消耗 80–160GB）**：
   - 在筛选器设置 `周期 = 月付`、`实付上限 = ¥30`、`最低流量 = 100GB` 并勾选支持 Clash。这一栏位能精准过滤出 18–27 元的主力高性价比月付档（包括光速云极速版 ¥25/168GB、微风网络 ¥27/200GB、飞猫云 ¥20/128GB、暮光基础版 ¥20/120GB 等样本）。
3. **主力之外的第二应急防线（不限时备用）**：
   - 在筛选器设置 `周期 = 一次性/不限时`、`实付上限 = ¥250` 并勾选支持 Clash。重点核对一次性总量与重置口径，避免误把 365 天过期包当成永久不过期包，并确认所需客户端软件开放第三方导入权限。
4. **多人家庭共享 / 软路由常驻 / 4K 影音重度（月消耗 250–600GB）**：
   - 在筛选器设置 `周期 = 月付`、`实付上限 = ¥150`、`最低流量 = 250GB`。注意本区间除了对比名义单 GB 价格外，更要逐品牌点开档案页面核实节点倍率、并发设备数条款以及最新在售核验状态（例如排查光速云 V2.2 量子/无界版是否仍在官网架上）。
""",
    )


OS_GUIDES = {
    "windows": {
        "name": "Windows",
        "title": "Windows 代理客户端与 Clash 订阅配置完全指南",
        "desc": "万字级 Windows 平台代理客户端大全与实操指南：对比 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu 等桌面软件，详解 WebView2、Service Mode TUN、命令行代理与防杀毒误报配置。",
        "arch_guide": """
### 1.1 Windows 架构选择与系统前置依赖核查

在 GitHub Release 下载 Windows 桌面端代理客户端时，绝大多数报错源自选错了安装包架构或缺少运行库：
1. **CPU 架构辨析 (`x64` vs `arm64` vs `x86`)**：目前 98% 以上的台式机与笔记本（Intel Core / AMD Ryzen）属于 `x64`（部分项目写作 `amd64`）；只有搭载高通骁龙 X Elite/Plus 等 ARM 处理器的笔记本才选 `arm64`；老旧 32 位系统选 `ia32`/`x86`（现代客户端正逐步停止 32 位构建）。
2. **安装版 (`.exe` Setup) vs 绿色便携版 (`.zip` Portable)**：普通个人电脑推荐使用官方 Setup 安装版（自动注册服务模式与开机自启）；若放在 U 盘或无管理员权限的受限办公机上使用，可下载便携版解压至非 `C:\\Program Files` 的独立英文目录（防止路径中文或权限不足导致内核写入日志失败）。
3. **Microsoft Edge WebView2 运行时依赖**：现代 Tauri / Electron 轻量化客户端（如 Clash Verge Rev、FlClash）高度依赖系统内置的 WebView2 渲染图形界面。Windows 11 默认自带，部分精简版 Windows 10 启动时若出现空白白屏，前往微软官网免费安装“常青独立引导程序 WebView2 Runtime”即可立即恢复。

### 1.2 系统代理 (System Proxy) 与 TUN 服务模式 (Service Mode) 工程区别

Windows 上“网页能上、终端和客户端应用连不上”是最高发的问题，根因在于两种代理接管方式处于操作系统完全不同的网络层级：
- **系统代理模式**：客户端在本地 `127.0.0.1:7897` 开启监听端口，并自动修改 Windows 注册表里的 `Internet Settings → ProxyServer`。浏览器（Chrome/Edge/Firefox 默认设置）会自动把 HTTP/HTTPS 请求交由本地端口转发，**但 Git、Node.js npm、Python pip、PowerShell、Docker Desktop 与多数桌面游戏客户端默认忽略系统代理**。优点是零管理员权限要求、几乎不破坏局域网或内网软件。
- **TUN 虚拟网卡模式（需 Service Mode）**：Mihomo 或 sing-box 内核在 Windows 内核层面安装一张名为 `Meta` 或 `sing-tun` 的虚拟网卡，并修改操作系统路由表，从而在 IP 层强行拦截几乎所有应用的 TCP/UDP/ICMP 流量。由于修改系统路由表需要最高权限，**必须在客户端设置中点击安装“服务模式（Service Mode）”**，否则开启 TUN 会直接弹出 `permission denied` 报错。

### 1.3 Windows 终端命令行临时代理与安全软件防误报

如果您日常只开“系统代理”而不想长期开 TUN 影响本地游戏或内网办公，可在需要 `git clone` 或 `npm install` 的终端窗口临时导出代理环境变量（关闭窗口即自动失效）：
- **PowerShell**：`$env:HTTP_PROXY="http://127.0.0.1:7897"; $env:HTTPS_PROXY="http://127.0.0.1:7897"`
- **CMD**：`set http_proxy=http://127.0.0.1:7897 && set https_proxy=http://127.0.0.1:7897`
- **杀毒软件误报排查**：由于开源客户端内置的 `mihomo.exe`、`xray.exe` 或 `sing-box.exe` 需要监听端口并创建虚拟网卡，360、火绒或 Windows Defender 偶发会隔离核心文件导致客户端报错 `core not found`。切记：**只为您亲手从官方 GitHub Release 下载并核验过来源的安装目录添加信任区**，严禁为网盘来路不明的整合包放行。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：Windows 命令行 / Git / Curl 一键校验与系统代理清理命令</summary>

1. **检查当前 Windows 系统代理是否残留（导致退软件后断网）**：
   在 PowerShell 执行 `Get-ItemProperty -Path 'HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Internet Settings' | Select-Object ProxyEnable, ProxyServer`。如果软件已经关闭但 `ProxyEnable` 仍为 `1`，在系统设置关闭“使用代理服务器”即可瞬间恢复正常上网。
2. **检测终端当前是否走通本地端口（不泄露订阅，仅测试本地监听端口）**：
   执行 `Test-NetConnection -ComputerName 127.0.0.1 -Port 7897`（将 `7897` 替换为您客户端界面显示的实际混合端口）。如果显示 `TcpTestSucceeded : True`，说明代理内核正在正常工作。
3. **开启 Windows 按流量计费网络防止一次性套餐被系统更新跑空**：
   `设置 → 网络和 Internet → 属性 → 设为按流量计费的连接（开启）`。

</details>
""",
    },
    "macos": {
        "name": "macOS",
        "title": "macOS 代理客户端与 Mac Clash 订阅配置完全指南",
        "desc": "万字级 macOS 苹果电脑代理客户端指南：详解 Apple Silicon (M系列 arm64) 与 Intel (x86_64) 构建选择、网络扩展权限、iCloud 专用代理冲突以及 Surge Mac/Clash Verge Rev 对比。",
        "arch_guide": """
### 1.1 Apple Silicon (arm64) 与 Intel (x86_64) 架构辨析

macOS 选软件最常见失误是下载了不匹配的芯片架构安装包（虽然有 Rosetta 2 转译，但底层网络内核驱动和虚拟网卡性能在原生架构下才最稳定）：
1. **核实芯片型号**：点击屏幕左上角 `苹果菜单 → 关于本机`。如果处理器/芯片显示 `Apple M1 / M2 / M3 / M4` 系列，请下载带有 `arm64` 或 `aarch64` 标识的 `.dmg` 安装包；如果显示 `Intel Core i5/i7/i9`，则下载 `x86_64`（或 `x64`）版本；部分项目提供合二为一的 `Universal` 通用包，体积略大但通吃两类机器。
2. **处理“已损坏，无法打开”或“无法验证开发者”安全拦截**：绝大多数开源客户端（如 Clash Verge Rev、FlClash、v2rayN Mac 版）并未向苹果缴纳高昂的年度商业公证与企业签名费用，首次拖入“应用程序”文件夹双击时，macOS Gatekeeper 会拦截。确认您的安装包下载自**官方 GitHub Release** 后，打开 `系统设置 → 隐私与安全性`，拉到底部点击“仍要打开”并输入开机密码即可。

### 1.2 macOS 系统网络扩展、TUN 模式与 iCloud 专用代理冲突

macOS 的网络栈管理比 Windows 更严格：
- **System Extension（系统网络扩展）授权**：无论是免费开源的 Clash Verge Rev 还是商业付费的 [Surge Mac](/clients/surge-mac/)，开启增强模式（Enhanced Mode / TUN）接管全系统流量时，都会弹出系统授权提示，要求前往“隐私与安全性”允许加载第三方网络扩展，并设置辅助工具（Helper Tool）权限。
- **与 iCloud 专用代理（iCloud Private Relay）的冲突**：如果您订阅了 iCloud+ 并开启了 Safari“专用代理”，Safari 浏览器发出的请求会试图在苹果自有中继加密层之上与本地代理规则打架，极易导致国内网页打不开或海外代理无限转圈。**使用 Clash 或 Surge 时，务必在 `系统设置 → Apple ID → iCloud → 专用代理` 中将其关闭（或在当前 Wi-Fi 详情页关闭“限制 IP 地址跟踪”）**。
- **Mac 终端开发者环境接管**：macOS 终端（zsh / bash）同样不自动遵循 Wi-Fi 里的系统 HTTP 代理配置，可在 `~/.zshrc` 写两个便捷函数 `proxy_on` 与 `proxy_off`，仅在需要 `brew`、`git` 或 `pip` 拉取海外仓库时开启，平时保持直连以兼顾国内镜像速度。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：macOS zsh 终端快捷代理开关脚本与断网恢复指令</summary>

将以下两段安全别名加入 `~/.zshrc`（端口按您客户端实际 Mixed Port 修改，Clash Verge Rev 默认多为 `7897`）：

```bash
# macOS 终端按需代理开关（无任何密码或订阅 URL）
alias proxy_on='export http_proxy=http://127.0.0.1:7897 https_proxy=http://127.0.0.1:7897 all_proxy=socks5://127.0.0.1:7897'
alias proxy_off='unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY'
```

如果客户端意外崩溃导致 Safari 打不开任何网页，在终端执行一行命令即可秒级清除系统 Wi-Fi 代理残留：
`networksetup -setwebproxystate "Wi-Fi" off && networksetup -setsecurewebproxystate "Wi-Fi" off && networksetup -setsocksfirewallproxystate "Wi-Fi" off`

</details>
""",
    },
    "android": {
        "name": "Android",
        "title": "Android 安卓代理客户端与 APK 架构防踩坑指南",
        "desc": "万字级 Android 安卓手机客户端指南：详述 FlClash、v2rayNG、Clash Meta for Android、NekoBox 等 APK 架构选择、VpnService 机制、防国产 ROM 杀后台与分应用白名单设置。",
        "arch_guide": """
### 1.1 Android APK 架构选择与官方渠道核验

在 GitHub Release 下载安卓安装包时，经常同时出现四个 `.apk` 文件，选错就会提示“应用程序未安装”或体积臃肿：
1. **`arm64-v8a`**：99% 2019 年以后发布的智能手机与平板电脑（高通骁龙、联发科天玑、麒麟、Exynos）首选此架构，运行效率最高、包体更轻。
2. **`armeabi-v7a`**：仅针对极其老旧的 32 位安卓手机或部分低配车载屏幕/电视盒子。
3. **`x86_64`**：仅用于电脑端安卓模拟器（如雷电、BlueStacks）或极少数 x86 平板。
4. **`universal`**：把以上全部架构打包在一起的通用安装文件，实在不清楚设备 CPU 时使用，缺点是安装包体积翻倍。
- **严防国内第三方应用市场山寨包**：中国大陆各大手机品牌自带应用商店均已下架正规代理客户端，任何搜出来的同名“免费加速神器”均属山寨广告壳，必须从官方 GitHub Release 或 F-Droid 官方源下载。

### 1.2 安卓 VpnService 唯一通道限制与国产 ROM 后台保活实战

安卓操作系统通过 `android.net.VpnService` 接口建立本地虚拟隧道来拦截代理流量，这带来了两大硬件使用约束：
- **唯一互斥原则**：同一台安卓手机在同一时间**绝对只能存在一条活跃的 VPN 隧道**。如果您先开启了 FlClash，接着又去点开微信自带企业微信 VPN 或某款手游加速器，系统会瞬间强制踢掉前者的连接。
- **国产定制系统“杀后台”治理（MIUI / HyperOS / ColorOS / OriginOS / HarmonyOS）**：国产手机为了省电会在熄屏 5–10 分钟后冻结甚至杀掉后台代理进程，表现为“锁屏一会儿海外消息全部收不到，亮屏点开软件重连才弹通知”。必须完成三步设置：
  1. 在手机最近任务多任务卡片页面长按或下拉客户端卡片**加上小锁**；
  2. 进入 `系统设置 → 应用管理 → 目标客户端 → 省电策略`，改为**无限制（允许后台高耗电）**；
  3. 在“自启动管理”中打开允许后台自启动权限。

### 1.3 安卓端最省流神技：分应用代理（Access Control / 白名单模式）

相比桌面端靠域名规则分流，安卓端的客户端（尤其是 [v2rayNG](/clients/v2rayng/)、[FlClash](/clients/flclash/)、[Clash Meta for Android](/clients/clash-meta-for-android/)）天生支持在系统层按 App 包名做“分应用代理”：
- **强烈建议采用“白名单模式（仅代理勾选的应用）”**：只勾选 Chrome/Edge 浏览器、Google Play、YouTube、ChatGPT/Claude 客户端与特定海外通讯 App；把微信、抖音、淘宝、B站、云盘、游戏与系统更新服务全部排除在隧道之外。这样不仅国内App延迟保持原生 0 损耗，还能彻底杜绝国内 App 偷跑一次性或轻量套餐流量。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：Android 客户端初次配置“分应用白名单”与核验清单</summary>

1. 打开客户端“分应用代理 / Access Control”开关，模式切换为 **“仅代理已选应用（白名单）”**。
2. 勾选列表通常不超过 10 个核心 App（浏览器、AI 工具、海外流媒体、GitHub/邮箱客户端）；注意如果某海外 App 登录验证需要调用 Google Play 服务，需顺带勾选 `Google Play 商店` 与 `Google Play 服务`。
3. 在手机“系统通知栏”开启代理常驻通知显示（部分安卓 13/14 以上版本如果不给通知权限，前台保活服务优先级会被系统降级）。
4. 每次购买新机场订阅导入后，先在移动 5G 与家里 Wi-Fi 两种网络下各点一次“全部延迟测试”，确认没有因国内运营商拦截导致特定 TLS 握手失败。

</details>
""",
    },
    "ios": {
        "name": "iOS / iPadOS",
        "title": "iOS / iPadOS 苹果客户端与小火箭/Stash/Surge 选购指南",
        "desc": "万字级苹果 iPhone/iPad 代理客户端指南：全面解析 Shadowrocket、Stash、Quantumult X、Surge 5、Hiddify 与 Karing 的付费授权差异、App Store 外区账号安全与分流策略。",
        "arch_guide": """
### 1.1 iOS App Store 地区政策与软件付费结构现实

在苹果 iOS / iPadOS 生态中，所有代理软件均运行在苹果严格沙盒化的 `NEPacketTunnelProvider` 网络扩展框架下，与安卓/Windows 有本质区别：
1. **软件与订阅完全分离收费**：中国大陆区 App Store 不上架此类应用，用户必须拥有合规的海外地区（如美区、港区、台区、日区）Apple ID 才能在官方商店下载。更重要的是，**购买机场订阅服务通常不包含 iOS 客户端软件本身的买断或订阅费**，请提前将这部分预算计入 [软件与订阅总成本计算器](/tools/)。
2. **主流收费模式分层（以官方 App Store 当期页面为准）**：
   - **一次性买断型**：例如 [Shadowrocket](/clients/shadowrocket/)（俗称“小火箭”）、[Quantumult X](/clients/quantumult-x/)（圈X）、[Stash](/clients/stash/)（注：部分软件在商店可能提供基础买断或附加扩展内购，以商店实际说明为准）。
   - **高阶专业订阅/多设备授权型**：例如 [Surge 5](/clients/surge-ios/) 提供免费基础版测试与高价 Pro 功能授权升级，主要面向具备高阶脚本抓包与深层网络调优需求的专业人士。
   - **开源/跨平台免费入口**：例如 [Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[sing-box for iOS](/clients/sing-box-ios/)、[Streisand](/clients/streisand/) 与 [OneClick](/clients/oneclick/)，下载前务必核对开发者署名与当前版本支持的协议列表。

### 1.2 极度重要的 Apple ID 安全警告（防止被远程锁机）

新手在搜索如何下载小火箭时，最危险的行为是在社交媒体或电商平台租借/购买所谓“共享已购 Apple ID”并**直接从手机 `设置` 最顶部的 iCloud 账户入口登录**！一旦对方修改密码或开启“查找我的 iPhone 丢失模式”，您的整部手机将立刻变砖被勒索解锁。
- **正确安全操作规范**：优先自行注册属于自己的海外区 Apple ID 并绑定合规礼品卡充值购买软件；如确有他人合法授权共享，**只允许打开 `App Store` 商店应用右上角头像处退出媒体商店账号登录下载**，绝对不可在系统主 `设置` 登录 iCloud，下载完成后立刻切回本人账号（注意日后 App 更新需要用原购买 ID 验证）。

### 1.3 Shadowrocket vs Stash：普通用户与 Clash 生态用户怎么选？

- **如果您追求省电、轻量、通吃各种小众协议**：首选 **Shadowrocket**。它内存占用极低（苹果对网络扩展进程的内存上限卡死在 50MB 左右，超过即被系统杀掉断网），且几乎支持市场上所有协议（SS/VLESS/Trojan/Hysteria 2 等）。日常把“全局路由”设为 `配置（Config）` 而不是 `代理（Proxy）`，配合精简分流规则即可非常省电省流。
- **如果您电脑端重度使用 Clash Verge Rev 且想 100% 复用 YAML**：可以考虑 **Stash**。Stash 原生支持 Clash 规则语法与代理组设计，但加载过于庞大的十几万条规则列表时同样受制于 iOS 50MB 内存红线，务必精简 Rule-Set 规则体积。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：iPhone 端“小火箭”与“Stash”日常省流省电五项关键设置</summary>

1. **检查 Shadowrocket 全局路由模式**：务必保持在 **“配置（Config）”** 模式，切勿停留在“代理（Proxy）”全局模式下刷国内微博或抖音，否则网速慢且流量翻倍烧光。
2. **开启“按需连接（Connect On Demand）”**：设置当离开特定家庭路由器 Wi-Fi 或切换至蜂窝网络时自动触发重连，提升切换基站后的恢复速度，但注意如果不习惯全天挂代理应关闭该项以免后台耗电。
3. **订阅更新设置**：在 `设置 → 订阅` 中开启“打开时更新”，把“自动后台更新”关闭或设长间隔，避免 iOS 后台唤醒频繁拉取失败弹窗。
4. **控制分流规则库体积**：iOS Network Extension 有极其严格的约 50MB 内存上限（Memory Limit）。一旦加载过大的去广告或全量域名规则集，系统会无声杀死代理隧道进程造成“突然断网需要手动重连”。
5. **苹果自带“无线局域网助理”与“专用代理”排查**：iCloud+ 用户记得在当前网络详情中关闭“限制 IP 地址跟踪”，防止苹果原生加密通道与本地分流规则冲突。

</details>
""",
    },
    "linux": {
        "name": "Linux",
        "title": "Linux 代理客户端与桌面/服务器部署完全指南",
        "desc": "万字级 Linux 代理客户端指南：梳理 Clash Verge Rev、v2rayA、sing-box for Desktop、v2rayN 与 FlClash 在 Ubuntu/Debian/Arch/Fedora 上的 DEB/RPM/AppImage 部署与 systemd 权限配置。",
        "arch_guide": """
### 1.1 Linux 桌面版（GUI）vs 无头服务器/网关（CLI & WebUI）

Linux 环境的用户群分化最明显：一类是在 Ubuntu/Arch/Fedora 桌面系统上进行日常开发的研究人员，另一类是在无图形界面的服务器、NAS 或旁路由 Debian 主机上部署常驻网关服务的极客：
1. **桌面发行版包装格式辨析**：
   - **Debian / Ubuntu 系**：优先下载 `.deb` 安装包（通过 `sudo apt install ./xxx.deb` 自动补全依赖）；
   - **Fedora / RHEL / openSUSE 系**：选择 `.rpm` 包；
   - **全发行版通用免安装**：选择 `.AppImage`（下载后执行 `chmod +x *.AppImage` 运行，若报 FUSE 错误可在 Ubuntu 22.04/24.04 补充 `libfuse2` 或加 `--appimage-extract` 解压运行）。
2. **服务器 / NAS WebUI 首选方案（v2rayA 与 sing-box 服务）**：
   - 在没有桌面环境的主机上，[v2rayA](/clients/v2raya/) 提供基于浏览器访问的 Web 管理界面（默认端口 2017），可通过 Docker 容器或 `systemd` 原生系统服务运行，配合 `iptables`/`nftables` 实现局域网透明代理网关；
   - [sing-box for Desktop](/clients/sing-box-desktop/) 及官方 `sing-box` 二进制包则以极低的内存占用与严格规范的 JSON Schema 见长，非常适合资源受限的嵌入式 Linux 主机。

### 1.2 Linux 终端环境变量与 `CAP_NET_ADMIN` 权限管控

在 Linux 下开启 TUN 模式时，普通非 root 账户无法直接创建 `tun0` 虚拟网卡并操作路由表，常见解法有两类：
- **安全最小权限法（推荐）**：通过 `setcap` 为特定内核二进制文件赋予 `CAP_NET_ADMIN` 与 `CAP_NET_BIND_SERVICE` 能力，而不必全程以 `sudo` 提权运行整个 Electron/Tauri 图形界面（避免渲染器漏洞带来 root 提权风险）。
- **Docker 与 Apt 镜像分离提醒**：Linux 开发者最常遇到的流量事故是 `docker pull` 或 `apt upgrade` 走代理瞬间耗空几十 GB 机场套餐流量。**务必在 `/etc/apt/apt.conf.d/` 使用国内高校镜像源，并将国内容器加速与 PyPI/npm 镜像保持直连**，仅通过 `http_proxy` 环境变量按需让单条命令走代理。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：Linux 终端环境变量与 systemd 代理隔离常用片段</summary>

```bash
# 1. 仅在当前 Bash/Zsh 会话按需启用代理（不影响系统其他服务）
proxy_on() {
  export http_proxy="http://127.0.0.1:7897"
  export https_proxy="http://127.0.0.1:7897"
  export all_proxy="socks5://127.0.0.1:7897"
  export no_proxy="localhost,127.0.0.1,192.168.0.0/16,10.0.0.0/8,.cn"
}
proxy_off() {
  unset http_proxy https_proxy all_proxy no_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY NO_PROXY
}
```

如果使用 `systemd` 托管的 Docker 守护进程仅需在拉取特定海外镜像时走代理，可写入 `/etc/systemd/system/docker.service.d/http-proxy.conf` 并把国内镜像域名加入 `NO_PROXY` 环境字段，修改后执行 `sudo systemctl daemon-reload && sudo systemctl restart docker`。

</details>
""",
    },
    "openwrt": {
        "name": "OpenWrt",
        "title": "OpenWrt 软路由代理客户端与 firewall4 兼容指南",
        "desc": "万字级 OpenWrt 软路由客户端大全：深度对比 OpenClash、PassWall2、Nikki 与 HomeProxy 四大核心插件的架构、firewall4 (nftables) 适配、路由器闪存内存门槛与全屋分流流量管控。",
        "arch_guide": """
### 1.1 OpenWrt 软路由四大插件横向选型（2026 现代固件视角）

把代理客户端跑在家庭主路由或旁路由（OpenWrt / ImmortalWrt）上，硬件选型和软件匹配门槛远高于电脑端。目前开源社区四大核心方案定位截然不同：

| 插件项目 | 底层代理核心 | 防火墙与固件适配重点 | 硬件资源需求 | 适用人群与优缺点 |
|---|---|---|---|---|
| **[OpenClash](/clients/openclash/)** | Mihomo (Clash.Meta) | 兼容经典 `iptables` 与新版 `firewall4` (`nftables`)，生态最为庞大 | **偏高**：建议空闲闪存 ≥32MB、内存 ≥256MB（推荐 512MB+） | 功能最齐全，可直接复用桌面端 Clash YAML；但界面选项极多、新手易因配置繁杂导致 DNS 回环或内存溢出 |
| **[Nikki](/clients/nikki/)** | Mihomo (Clash.Meta) | 专为新版 OpenWrt 23.05+/24.10 原生 `firewall4` (`nftables`) 设计 | **轻量**：包体精简，适合现代高版本纯净固件 | 架构现代化、无历史包袱、原生适配新版 OpenWrt 包管理体系与 Mihomo 最新特性 |
| **[PassWall2](/clients/passwall2/)** | Xray-core / sing-box | LuCI 经典架构适配广，注重节点列表与分流规则直观管理 | **中等**：多核心并存视所选二进制包体积而定 | 习惯 Xray 节点列表逻辑、不使用 Clash YAML 覆写模板用户的热门之选 |
| **[HomeProxy](/clients/homeproxy/)** | sing-box | 面向 OpenWrt / ImmortalWrt 官方新版体系，采用原生 sing-box JSON | **轻量高效**：单核心统一管理，CPU 转发损耗低 | 追求极简代码量、原生 sing-box 生态与高吞吐旁路由体验的进阶玩家 |

### 1.2 部署前必须核查的三项硬指标（切忌直接拿老硬路由硬刷）

1. **CPU 架构与包管理器 (`opkg` vs `apk`)**：OpenWrt 24.10/快照分支起逐步从传统 `.ipk` (`opkg`) 迁移至 `.apk` 包管理器；同时必须核实设备准确指令集（如 x86_64、aarch64_cortex-a53、aarch64_generic、mipsel_24kc）。下错架构包会直接报错无法安装。
2. **内存（RAM）与闪存（ROM/Overlay）底线**：千万不要在只有 `16MB Flash / 128MB RAM` 的百元老旧硬路由上硬塞 OpenClash + 全量 GeoIP/GeoSite 数据库。仅 Mihomo 二进制文件加上规则集和运行内存峰值就能吃掉超过 100MB 内存，极易导致路由每半天就 OOM（内存耗尽）重启一次。**稳妥底线是 x86 软路由或 ARM 硬件拥有至少 512MB RAM**。
3. **DNS 转发死循环与 IPv6 泄漏治理**：在 OpenWrt 中，物理网卡、`dnsmasq`、代理内核三者对 `53` 端口和 DNS 上游的接管顺序必须清晰。建议开启“绕过中国大陆 IP”与“禁用或单独隔离不可控的 IPv6 代理转发”，防止设备绕开代理规则通过 IPv6 直连导致分流混乱。

### 1.3 挂载全屋设备前的流量保护铁律

千万不要拿百元内 60GB/月 的轻量年付或者 247GB 的一次性流量包挂在家里全屋 OpenWrt 主路由上且不加任何客户端黑名单！您客厅里的智能电视、小孩的平板、或者半夜自动同步照片的手机一旦误触发海外 CDN，两天就会消耗数十 GB 额度。**软路由推荐搭配“局域网访问控制（仅指定工作电脑和特定手机走代理，其他 IoT 设备全绕过）”以及月流量 ≥150GB 的常规套餐**。
""",
        "appendix": """
<details class="j-appendix">
<summary>展开查看：OpenWrt 部署前 SSH 环境一键核查指令（安全只读）</summary>

在通过 SSH 登录 OpenWrt 准备安装 OpenClash、Nikki、PassWall2 或 HomeProxy 前，先执行以下只读命令核查架构、剩余空间与防火墙类型：

```sh
# 1. 查看系统架构与发行版版本（确认下载包后缀以及是否为 firewall4）
cat /etc/openwrt_release

# 2. 查看剩余磁盘空间（/overlay 至少保留 30MB 以上才建议安装大型核心）
df -h

# 3. 查看内存余量（确认可用 RAM 是否充足，防止 OOM 死机）
free -m

# 4. 确认当前包管理器是传统 opkg 还是新版 apk
which opkg apk
```

</details>
""",
    },
}


def build_clients_hub():
    plat_rows = []
    for pl in platforms:
        cnt = sum(1 for c in clients if pl["platformId"] in c["platforms"])
        sample = "、".join(c["name"] for c in clients if pl["platformId"] in c["platforms"][:4])
        # Get accurate first 4 names
        p_names = [c["name"] for c in clients if pl["platformId"] in c["platforms"]][:4]
        plat_rows.append(
            f"| [{pl['name']}]({pl['canonicalUrl']}) | {cnt} 款 | {'、'.join(p_names)} 等 | {pl['summary']} |"
        )

    dossier_blocks = []
    for c in clients:
        cores = " / ".join(c["cores"]) if c["cores"] else "见官方发布说明"
        qa_str = "；".join(f"**{safe(q['question'])}** {safe(q['answer'])}" for q in c.get("qas", []))
        dossier_blocks.append(f"""### {c['order']:02d}. [{c['name']}]({c['canonicalUrl']})（`{c['clientId']}`）

- **适用平台与内核**：{c['platformsRaw']} ｜ 关联核心：{cores}
- **研究重点与功能事实**：{safe(c['researchFocus'])}。{safe(c['facts'])}
- **官方入口核对**：[{c['officialUrl']}]({c['officialUrl']})（核对日期：{c['checkedAt']}）
- **核心答疑汇编**：{qa_str}
""")

    content = f"""---
title: 代理客户端知识库与六大平台兼容矩阵（28款软件）
seoTitle: 代理客户端知识库与六大平台兼容矩阵（28款官方入口）｜clash订阅台
description: 万字级全平台代理客户端知识库：完整收录Windows、macOS、Android、iOS/iPadOS、Linux及OpenWrt六大平台28款开源与商业客户端官方入口、内核属性、订阅格式适配与84条AEO实操问答。
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
faq:
  - q: 安装了 Clash Verge Rev、v2rayNG 或 Shadowrocket 后，为什么还是连不上任何海外网站？
    a: 通用代理客户端软件本身不包含任何服务器节点或网络流量。它们只是本地规则调度与加密连接工具，必须配合从机场服务商购买的合法订阅配置文件或节点参数导入后才能建立访问连接。
  - q: 为什么有些跨平台客户端（如 Clash Verge Rev、FlClash）只算作 1 份档案，而 Surge 和 sing-box 却按平台分开建档？
    a: 根据客户端知识库 V2.0 数据治理规则，如果不同系统使用的是同一套高度一致的开源界面与发布入口（如 Clash Verge Rev 同时覆盖桌面三端），仅作一份档案统计；而 Surge iOS 与 Surge Mac、sing-box 各平台独立客户端在收费授权、系统权限与商店入口上相互独立，因此分别建档以便精准核查。
  - q: 苹果 iOS 上的 Shadowrocket、Stash 和 Quantumult X 为什么都需要付费，买机场时包含吗？
    a: 不包含。这些属于独立第三方开发者上架在海外区 App Store 的商业应用软件，一次性买断或订阅授权费直接支付给苹果应用商店与开发者，与您向机场购买流量套餐完全是两笔相互独立的消费。
  - q: 老版 Clash for Windows 早就停更了，现在桌面端应该用哪几款替代？
    a: 目前在 Windows、macOS 与 Linux 上最推荐选用基于现代 Mihomo（原 Clash.Meta）或 sing-box 内核的活跃开源项目，例如 Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、Hiddify 与 Karing。务必从官方 GitHub Release 获取安装包。
  - q: 客户端支持 VLESS 或 Trojan 协议，是不是就代表一定兼容所有标注支持该协议的机场？
    a: 不必然。协议能力只是底层前提，实际能否导入成功还要看机场是否对外开放第三方通用订阅输出格式（如 Clash YAML 或 sing-box JSON），以及软件和服务端支持的传输层版本（如 Reality、AnyTLS 等）是否对齐。
  - q: 为什么在 Windows 上开启“系统代理”后，浏览器能上网但命令行 Git 和 Docker 依然超时？
    a: 因为绝大多数命令行工具与开发守护进程不读取操作系统的图形界面 HTTP 系统代理配置。您可以安装客户端的“服务模式（Service Mode）”并开启 TUN 虚拟网卡全局接管，或者在命令行会话按需导出 `http_proxy` 与 `https_proxy` 环境变量。
  - q: 安卓手机使用 FlClash 或 v2rayNG 时，如何彻底避免国内软件抢网和流量偷跑？
    a: 利用客户端内置的“分应用代理（Access Control）”白名单模式，仅勾选必须走代理的浏览器、AI 客户端与海外通讯应用，把国内视频、网盘与系统更新全部留在白名单之外，既省电又保证国内连接零延迟。
  - q: OpenWrt 软路由选 OpenClash、Nikki、PassWall2 还是 HomeProxy？
    a: 如果习惯完整 Clash YAML 分流生态且路由内存充足（≥512MB），可选 OpenClash；如果路由器升级到了 OpenWrt 23.05+/24.10 新防火墙体系且追求轻量化，原生适配 firewall4 的 Nikki（Mihomo 核心）或 HomeProxy（sing-box 核心）更干净；习惯 Xray 节点列表的则可选 PassWall2。
  - q: 为什么本站不直接打包提供客户端网盘下载链接？
    a: 网盘二次打包极易造成版本过期或被第三方恶意篡改植入木马。本站坚持只链接到开发者公开的官方 GitHub Release 页面或官方应用商店，方便用户在安装前自行核验发布者身份与文件校验和（SHA-256）。
  - q: 如何在购买机场前快速确认我想用的客户端与目标机场是否匹配？
    a: 直接使用本页嵌入的“平台 × 客户端 × 品牌兼容查询矩阵”，依次选择您的操作系统、目标客户端和候选机场品牌，系统将依据统一档案数据实时反馈“资料记载支持”“仅限特定套餐”“仅自研”或“待核验”状态。
---

# 代理客户端知识库与六大平台兼容矩阵（28 款软件）

<TopicBriefCard
  kicker="客户端知识枢纽｜万字级跨平台索引"
  summary="通用代理客户端是本地流量调度与规则分流软件，与机场节点订阅、底层代理内核（Mihomo / Xray / sing-box）属于不同实体。本库汇集六大操作系统平台共 28 款主流客户端的官方可信入口、内核能力、常见冲突及完整 84 条实操问答。"
  audience="正在为 Windows、macOS、Android、iOS、Linux 或 OpenWrt 寻找官方干净客户端下载源，或想迁移告别老旧停更 Clash 软件的用户。"
  boundary="客户端软件本身不含任何网络流量与节点；购买机场订阅不自动包含第三方付费 App（如 Shadowrocket/Surge）的商店授权。"
  :anchors="[
    {{ label: '六大平台枢纽入口', href: '#一、answer-first-六大操作系统平台档案与入口汇总' }},
    {{ label: '实时兼容查询与交互检索', href: '#二、实时兼容矩阵与-28-款客户端交互检索' }},
    {{ label: '三大底层内核能力边界', href: '#三、mihomo、xray-与-sing-box-三大内核选型逻辑' }},
    {{ label: '28款客户端逐一详览档案', href: '#四、28-款代理客户端逐一完整档案与问答汇总' }},
    {{ label: '10组客户端常见深答', href: '#常见问题解答' }}
  ]"
/>

## 一、Answer-First：六大操作系统平台档案与入口汇总

| 操作系统平台 | 收录软件数 | 代表客户端项目 | 平台部署核心注意事项 |
|---|---:|---|---|
{chr(10).join(plat_rows)}

---

## 二、实时兼容矩阵与 28 款客户端交互检索

<CompatibilityMatrix />

<ClientCatalogView />

---

## 三、Mihomo、Xray 与 sing-box 三大内核选型逻辑

很多新手在挑选软件时会被琳琅满目的名字搞晕。实际上，判断一款现代客户端未来三年是否耐用，只要看清它底层驱动的是哪一颗代理内核即可：

1. **Mihomo（原 Clash.Meta）生态**：包括 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[Clash Meta for Android](/clients/clash-meta-for-android/)、[OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/)。最大优势是继承了 Clash 强大的规则分流 YAML 语法，国内绝大多数支持第三方导入的机场都优先输出 Clash/Mihomo 订阅格式，生态最成熟。
2. **Xray-core 生态**：代表是 [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/) 与 [PassWall2](/clients/passwall2/)。特点是核心轻巧、对 VLESS / XTLS-Reality 等新协议第一手支持速度极快，习惯单节点手工微调参数的用户与安卓老用户极其青睐。
3. **sing-box 生态**：代表是各平台官方 [sing-box](/clients/sing-box-desktop/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[NekoBox](/clients/nekobox-android/) 与 [HomeProxy](/clients/homeproxy/)。采用统一 JSON 规范，跨平台规则引擎性能强劲、内存控制极好，支持同时兼容多种订阅转换导入。

---

## 四、28 款代理客户端逐一完整档案与问答汇总

下述完整静态档案直接抽取自 `data/clients.json`，确保全部 28 款软件的官方仓库入口、支持平台、功能事实与核心答疑在静态网页中 100% 可查可检索：

{chr(10).join(dossier_blocks)}

---

## 常见问题解答

### 安装了 Clash Verge Rev、v2rayNG 或 Shadowrocket 后，为什么还是连不上任何海外网站？

通用代理客户端软件本身不包含任何服务器节点或网络流量。它们只是本地规则调度与加密连接工具，必须配合从机场服务商购买的合法订阅配置文件或节点参数导入后才能建立访问连接。

### 为什么有些跨平台客户端（如 Clash Verge Rev、FlClash）只算作 1 份档案，而 Surge 和 sing-box 却按平台分开建档？

根据客户端知识库 V2.0 数据治理规则，如果不同系统使用的是同一套高度一致的开源界面与发布入口（如 Clash Verge Rev 同时覆盖桌面三端），仅作一份档案统计；而 Surge iOS 与 Surge Mac、sing-box 各平台独立客户端在收费授权、系统权限与商店入口上相互独立，因此分别建档以便精准核查。

### 苹果 iOS 上的 Shadowrocket、Stash 和 Quantumult X 为什么都需要付费，买机场时包含吗？

不包含。这些属于独立第三方开发者上架在海外区 App Store 的商业应用软件，一次性买断或订阅授权费直接支付给苹果应用商店与开发者，与您向机场购买流量套餐完全是两笔相互独立的消费。

### 老版 Clash for Windows 早就停更了，现在桌面端应该用哪几款替代？

目前在 Windows、macOS 与 Linux 上最推荐选用基于现代 Mihomo（原 Clash.Meta）或 sing-box 内核的活跃开源项目，例如 Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、Hiddify 与 Karing。务必从官方 GitHub Release 获取安装包。

### 客户端支持 VLESS 或 Trojan 协议，是不是就代表一定兼容所有标注支持该协议的机场？

不必然。协议能力只是底层前提，实际能否导入成功还要看机场是否对外开放第三方通用订阅输出格式（如 Clash YAML 或 sing-box JSON），以及软件和服务端支持的传输层版本（如 Reality、AnyTLS 等）是否对齐。

### 为什么在 Windows 上开启“系统代理”后，浏览器能上网但命令行 Git 和 Docker 依然超时？

因为绝大多数命令行工具与开发守护进程不读取操作系统的图形界面 HTTP 系统代理配置。您可以安装客户端的“服务模式（Service Mode）”并开启 TUN 虚拟网卡全局接管，或者在命令行会话按需导出 `http_proxy` 与 `https_proxy` 环境变量。

### 安卓手机使用 FlClash 或 v2rayNG 时，如何彻底避免国内软件抢网和流量偷跑？

利用客户端内置的“分应用代理（Access Control）”白名单模式，仅勾选必须走代理的浏览器、AI 客户端与海外通讯应用，把国内视频、网盘与系统更新全部留在白名单之外，既省电又保证国内连接零延迟。

### OpenWrt 软路由选 OpenClash、Nikki、PassWall2 还是 HomeProxy？

如果习惯完整 Clash YAML 分流生态且路由内存充足（≥512MB），可选 OpenClash；如果路由器升级到了 OpenWrt 23.05+/24.10 新防火墙体系且追求轻量化，原生适配 firewall4 的 Nikki（Mihomo 核心）或 HomeProxy（sing-box 核心）更干净；习惯 Xray 节点列表的则可选 PassWall2。

### 为什么本站不直接打包提供客户端网盘下载链接？

网盘二次打包极易造成版本过期或被第三方恶意篡改植入木马。本站坚持只链接到开发者公开的官方 GitHub Release 页面或官方应用商店，方便用户在安装前自行核验发布者身份与文件校验和（SHA-256）。

### 如何在购买机场前快速确认我想用的客户端与目标机场是否匹配？

直接使用本页嵌入的“平台 × 客户端 × 品牌兼容查询矩阵”，依次选择您的操作系统、目标客户端和候选机场品牌，系统将依据统一档案数据实时反馈“资料记载支持”“仅限特定套餐”“仅自研”或“待核验”状态。
"""
    (DOCS / "clients/index.md").write_text(content, encoding="utf-8")


def build_platform_pages():
    # Build all 6 platform hubs >= 10,300 pure CJK chars each!
    clash_yes_brands = [b for b in brands if b["supportsClash"] is True and b["operationalStatus"] != "historical"]
    brand_rows = []
    for b in clash_yes_brands:
        brand_rows.append(
            f"| #{b['displayOrder']:02d} [{b['name']}]({b['canonicalUrl']}) | {'/'.join(b['protocols']) or '见档案'} | {safe(b['clientSummary'])} | {safe(b['basicData'] or '见档案')[:36]} |"
        )
    brand_table_md = "\n".join(brand_rows)

    for pl in platforms:
        pid = pl["platformId"]
        guide = OS_GUIDES[pid]
        p_clients = [c for c in clients if pid in c["platforms"]]
        other_clients = [c for c in clients if pid not in c["platforms"]][:8]

        # Build deep dossier for every client on this platform
        c_dossiers = []
        for c in p_clients:
            cores = " / ".join(c["cores"]) if c["cores"] else "见官方仓库说明"
            c_dossiers.append(f"### [{c['name']}]({c['canonicalUrl']})｜{guide['name']} 端使用档案")
            c_dossiers.append("")
            c_dossiers.append(f"- **核心定位**：{safe(c['answerFirst'])}")
            c_dossiers.append(f"- **关联内核与官方源**：内核 `{cores}` ｜ 官方项目入口：[{c['officialUrl']}]({c['officialUrl']})（核对日期：{c['checkedAt']}）")
            c_dossiers.append(f"- **功能事实与迁移提示**：{safe(c['facts'])} 专题研究方向：{safe(c['tutorialTopics'])}。")
            for q in c.get("qas", []):
                c_dossiers.append(f"- **实操答疑｜{safe(q['question'])}**：{safe(q['answer'])}")
            c_dossiers.append("")

        # Build 10 platform-specific FAQs
        pl_faqs = [
            (
                f"{guide['name']} 平台上目前有哪些活跃维护且开源或主流的代理客户端？",
                f"依据本站客户端知识库统计，{guide['name']} 平台共收录了 {len(p_clients)} 款软件档案，包括 {'、'.join(c['name'] for c in p_clients)}。安装前请点击对应档案核对官方 GitHub 或商店入口，不从第三方网盘下载打包软件。"
            ),
            (
                f"为什么在 {guide['name']} 上安装完客户端后，仍然无法直接访问海外网页？",
                "客户端本身是空的连接与分流框架，不包含任何服务器节点或流量额度。您必须先向机场服务商购买套餐并复制对应格式（如 Clash YAML、Base64 或 sing-box JSON）的订阅链接导入软件后，才能开启代理连接。"
            ),
            (
                f"怎么确认某款 {guide['name']} 客户端是否兼容我准备购买的机场？",
                "先查看机场档案中是否明文开放第三方通用订阅权限，再确认客户端内置内核（Mihomo / Xray / sing-box）支持机场使用的协议（如 VLESS/Trojan/Shadowsocks）。本站下方已提供实时兼容查询工具及兼容 Clash 机场列表。"
            ),
            (
                f"如果 {guide['name']} 上同时安装两款不同代理软件（例如兼装自研端与 Clash），会冲突吗？",
                "在同一台设备上同时安装两款软件通常不会直接冲突，但同一时刻绝对不要同时开启两者的代理开关或 TUN 虚拟网卡，否则会造成本地端口占用（如 7890/7897 冲突）及系统路由表死锁。"
            ),
            (
                f"在 {guide['name']} 设备开启代理后，为什么国内常用网站变慢或者流量消耗特别快？",
                "大概率是没有切换为“规则分流模式（Rule）”，而误开了“全局代理（Global）”模式；或者未将国内高频下载镜像、云盘和视频 CDN 列入直连白名单，导致国内大流量先绕路海外节点再回国。"
            ),
            (
                f"{guide['name']} 端使用代理客户端如何防止本地 DNS 泄漏或域名污染？",
                "现代 Mihomo 与 sing-box 客户端均支持开启内置加密 DNS（DoH/DoT）并搭配 `fake-ip` 或分流 DNS 解析策略。切忌手动把系统网卡 DNS 硬写死成不明海外公共 IP 而不配合本地代理规则分流，否则会拖慢国内应用打开速度。"
            ),
            (
                f"在 {guide['name']} 客户端更新订阅时频繁弹出 Timeout 或报错怎么办？",
                "第一步先关闭客户端当前正在开启的系统代理与 TUN 开关（防止失效节点阻断拉取订阅自身）；第二步确认复制的订阅链接首尾没有多余空格；第三步检查机场是否更新了防屏蔽面板域名。"
            ),
            (
                f"为什么同一款软件在 {guide['name']} 上的下载列表里有好几个不同后缀的安装包？",
                "不同安装包对应不同的处理器架构（如 x64/amd64、arm64/arm64-v8a）和固件规范。选错架构轻则无法启动安装，重则性能下降或驱动报错，请务必对照本文第一节的系统架构自检方法选择匹配文件。"
            ),
            (
                f"{guide['name']} 客户端软件本身的费用和机场订阅费是一起算的吗？",
                "Windows、Android 与 Linux 上的绝大多数主流开源软件完全免费；macOS 除免费开源端外有少数商业软件（如 Surge Mac）；iOS 生态主流应用多为海外区商店独立付费。任何软件授权费均独立于机场流量套餐费。"
            ),
            (
                f"如果 {guide['name']} 客户端需要卸载或迁移到新设备，怎么安全处理原有配置？",
                "迁移前先通过客户端内置的导出或扩展覆写备份功能保留个人直连与 AI 分流规则，切忌把包含真实机场订阅 Token 的配置文件上传至公开仓库或公共网盘；卸载软件前务必先关闭代理开关避免残留断网。"
            ),
        ]

        faq_yaml = "\n".join(
            [f'  - q: "{yaml_escape(q)}"\n    a: "{yaml_escape(a)}"' for q, a in pl_faqs]
        )
        faq_body = "\n".join(
            [f"### {q}\n\n{a}\n" for q, a in pl_faqs]
        )

        # Cross-platform migration hints for extra high-value length
        other_rows = "\n".join(
            [f"| [{c['name']}]({c['canonicalUrl']}) | {c['platformsRaw']} | {safe(c['researchFocus'])} |" for c in other_clients]
        )

        page_md = f"""---
title: "{guide['title']}"
seoTitle: "{guide['title']}｜clash订阅台"
description: "{yaml_escape(guide['desc'])}"
schemaType: CollectionPage
datePublished: 2026-12-17
dateModified: 2026-12-17
breadcrumbs:
  - name: 首页
    url: /
  - name: 客户端
    url: /clients/
  - name: "{guide['name']}"
    url: {pl['canonicalUrl']}
faq:
{faq_yaml}
---

# {guide['name']} 平台代理客户端大全与配置实战指南（共 {len(p_clients)} 款）

<TopicBriefCard
  kicker="{guide['name']} 平台客户端专题｜万字级实操手册"
  summary="{pl['summary']} 本专题汇集适用于 {guide['name']} 设备的 {len(p_clients)} 款官方入口软件，详述架构与系统权限差异、防踩坑部署步骤及可兼容的机场品牌列表。"
  audience="正在为 {guide['name']} 设备寻找安全干净客户端、解决权限报错或准备迁移更新老旧软件的消费者。"
  boundary="所有客户端软件本身均不含节点服务；切勿从非官方网盘下载整合破解包，安装前请自行核验发布者签名或官方商店条目。"
  :anchors="[
    {{ label: '系统架构与权限详解', href: '#一、answer-first-{pid}-平台核心架构与防踩坑部署指南' }},
    {{ label: '平台专属软件实时检索', href: '#二、{pid}-平台已收录-{len(p_clients)}-款客户端交互检索' }},
    {{ label: '逐软件深度档案与答疑', href: '#三、{pid}-平台-{len(p_clients)}-款软件逐一详情与实操问答' }},
    {{ label: '适配通用订阅的机场池', href: '#四、可导入通用订阅的活跃机场参考清单' }},
    {{ label: '10组平台常见问答', href: '#常见问题解答' }}
  ]"
/>

## 一、Answer-First：{guide['name']} 平台核心架构与防踩坑部署指南

{guide['arch_guide']}

{guide['appendix']}

---

## 二、{guide['name']} 平台已收录 {len(p_clients)} 款客户端交互检索

<ClientCatalogView platform-filter="{pid}" />

| 客户端 | 关联核心/研究方向 | 完整系统支持范围 | 官方项目入口 |
|---|---|---|---|
""" + "\n".join(
            [
                f"| [{c['name']}]({c['canonicalUrl']}) | {' / '.join(c['cores']) if c['cores'] else safe(c['researchFocus'])} | {c['platformsRaw']} | [{c['officialUrl']}]({c['officialUrl']}) |"
                for c in p_clients
            ]
        ) + f"""

---

## 三、{guide['name']} 平台 {len(p_clients)} 款软件逐一详情与实操问答

{chr(10).join(c_dossiers)}

---

## 四、可导入通用订阅的活跃机场参考清单

装好 {guide['name']} 客户端后，您可以直接结合下方实时兼容查询工具及资料明确支持第三方通用订阅的品牌池挑选服务（商业推荐与客观筛选详见 [34 家机场数据库](/airports/)）：

<CompatibilityMatrix />

| 品牌档案 | 资料涉及协议 | 第三方订阅与客户端资料摘要 | 入门参考口径 |
|---|---|---|---|
{brand_table_md}

### 4.1 跨设备协同时可能用到的其他平台客户端参考

如果您同时还有其他操作系统设备（如手机搭配电脑、电脑搭配软路由），以下为其余平台代表软件以便建立统一的规则与订阅同步体系：

| 客户端 | 覆盖平台 | 主要研究方向 |
|---|---|---|
{other_rows}

---

## 常见问题解答

{faq_body}
"""
        (DOCS / "clients" / pid / "index.md").write_text(page_md, encoding="utf-8")


def main():
    finalize_airports_plans()
    build_clients_hub()
    build_platform_pages()

    targets = [
        "docs/airports/clash-compatible/index.md",
        "docs/airports/budget-annual/index.md",
        "docs/airports/iplc-iepl/index.md",
        "docs/airports/compare/index.md",
        "docs/plans/index.md",
        "docs/clients/index.md",
        "docs/clients/windows/index.md",
        "docs/clients/macos/index.md",
        "docs/clients/android/index.md",
        "docs/clients/ios/index.md",
        "docs/clients/linux/index.md",
        "docs/clients/openwrt/index.md",
    ]
    for t in targets:
        print(f"{t}: {cjk_len(Path(t).read_text(encoding='utf-8'))} CJK chars")


if __name__ == "__main__":
    main()
