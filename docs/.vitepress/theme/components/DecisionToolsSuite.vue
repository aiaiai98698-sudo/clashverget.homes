<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import brandsData from '../../../../data/brands.json'
import plansData from '../../../../data/plans.json'
import factsData from '../../../../data/facts.json'
import evidenceData from '../../../../data/evidence.json'
import CompatibilityMatrix from './CompatibilityMatrix.vue'
import PlansExplorer from './PlansExplorer.vue'
import {
  cycleLabel,
  estimateHorizonOutlay,
  estimateMonthlyTrafficGb,
  estimateOneTimeDurationMonths,
  estimateRenewalDiff,
  estimateShortDramaBudget,
  estimateSoftwarePlusSubscription,
  summarizeLedger,
  type LedgerEntry
} from '../../../../src/lib/subscriptionMath'

const props = defineProps<{
  initialTab?: string
}>()

const tabs = [
  { id: 'ledger', label: '1. 订阅消费账本' },
  { id: 'annual', label: '2. 年度成本比较' },
  { id: 'filter', label: '3. 套餐预算筛选' },
  { id: 'traffic', label: '4. 流量需求估算' },
  { id: 'onetime', label: '5. 一次性周期估算' },
  { id: 'renewal', label: '6. 续费决策对照' },
  { id: 'compare', label: '7. 品牌横向对照' },
  { id: 'compat', label: '8. 客户端兼容查询' },
  { id: 'evidence', label: '9. 证据完整度查询' },
  { id: 'troubleshoot', label: '10. 网络故障诊断' },
  { id: 'stack', label: '11. 软件+订阅总成本' },
  { id: 'shortdrama', label: '12. AI短剧成本计算' }
]

const activeTab = ref(props.initialTab || 'ledger')

/* --- 1. Ledger (localStorage only, no sensitive URLs/tokens) --- */
const STORAGE_KEY = 'clash_sub_desk_ledger_v1'
const ledgerEntries = ref<LedgerEntry[]>([])
const newEntryName = ref('')
const newEntryPrice = ref<number>(25)
const newEntryCycle = ref<number>(1)
const newEntryPurchase = ref('2026-12-17')
const newEntryRenewal = ref('2027-01-17')
const ledgerMsg = ref('')

onMounted(() => {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw)
      if (Array.isArray(parsed)) ledgerEntries.value = parsed
    }
  } catch {
    ledgerEntries.value = []
  }
})

function saveLedger() {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(ledgerEntries.value))
  } catch {
    // ignore storage quota errors
  }
}

function addLedgerItem() {
  const name = newEntryName.value.trim()
  if (!name) {
    ledgerMsg.value = '请填写套餐备注名称（不要填写订阅链接或密码）。'
    return
  }
  if (/https?:\/\/|token=|sub=/i.test(name)) {
    ledgerMsg.value = '安全限制：禁止在本账本输入任何订阅 URL、Token 或凭据。'
    return
  }
  if (!Number.isFinite(newEntryPrice.value) || newEntryPrice.value <= 0) {
    ledgerMsg.value = '实付金额必须大于 0。'
    return
  }
  ledgerEntries.value.push({
    id: `${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
    name,
    priceCny: Number(newEntryPrice.value),
    cycleMonths: Number(newEntryCycle.value),
    purchaseDate: newEntryPurchase.value,
    renewalDate: newEntryRenewal.value
  })
  saveLedger()
  newEntryName.value = ''
  ledgerMsg.value = '已保存至当前浏览器本地存储（未上传任何服务器）。'
}

function removeLedgerItem(id: string) {
  ledgerEntries.value = ledgerEntries.value.filter((x) => x.id !== id)
  saveLedger()
}

function clearLedger() {
  ledgerEntries.value = []
  try {
    window.localStorage.removeItem(STORAGE_KEY)
  } catch {
    // ignore
  }
  ledgerMsg.value = '已清空本地账本数据。'
}

const ledgerSummary = computed(() => summarizeLedger(ledgerEntries.value))

/* --- 2. Annual Cost Comparator --- */
const annualHorizon = ref(12)
const planAName = ref('光速云·极速版（月付）')
const planAPrice = ref(25)
const planACycle = ref(1)
const planBName = ref('光速云·轻量版（年付）')
const planBPrice = ref(99)
const planBCycle = ref(12)

const annualResA = computed(() =>
  estimateHorizonOutlay({
    priceCny: planAPrice.value,
    cycleMonths: planACycle.value,
    horizonMonths: annualHorizon.value
  })
)
const annualResB = computed(() =>
  estimateHorizonOutlay({
    priceCny: planBPrice.value,
    cycleMonths: planBCycle.value,
    horizonMonths: annualHorizon.value
  })
)

/* --- 4. Traffic Estimator --- */
const trWebHrs = ref(2)
const trVideoHrs = ref(1)
const trVideoQual = ref<'1080p' | '1440p' | '4k'>('1080p')
const trAiDevGb = ref(15)
const trMultiplier = ref(1)
const trafficResult = computed(() =>
  estimateMonthlyTrafficGb({
    webHoursPerDay: trWebHrs.value,
    videoHoursPerDay: trVideoHrs.value,
    videoQuality: trVideoQual.value,
    aiDevGbPerMonth: trAiDevGb.value,
    multiplier: trMultiplier.value
  })
)

/* --- 5. One-time Traffic Duration --- */
const otTotalGb = ref(247)
const otUsedGb = ref(0)
const otMonthlyUsage = ref(35)
const otMultiplier = ref(1)
const oneTimeResult = computed(() =>
  estimateOneTimeDurationMonths({
    totalGb: otTotalGb.value,
    usedGb: otUsedGb.value,
    monthlyUsageGb: otMonthlyUsage.value,
    multiplier: otMultiplier.value
  })
)

/* --- 6. Renewal Comparator --- */
const renCurrMonthly = ref(25)
const renCurrRemaining = ref(40)
const renCandPlanId = ref('guangsuyun-plan-06')
const candidatePlan = computed(() => plansData.find((p) => p.planId === renCandPlanId.value))
const renCandPrice = ref(99)
const renCandMonths = ref(12)
function syncCandidatePlan() {
  const p = candidatePlan.value
  if (!p || p.priceCny === null) return
  renCandPrice.value = p.priceCny
  const mMap: Record<string, number> = {
    monthly: 1,
    quarterly: 3,
    semiannual: 6,
    annual: 12,
    biennial: 24,
    triennial: 36
  }
  renCandMonths.value = mMap[p.billingCycle] || 12
}
const renewalResult = computed(() =>
  estimateRenewalDiff({
    currentMonthlyCostCny: renCurrMonthly.value,
    currentRemainingValueCny: renCurrRemaining.value,
    candidatePriceCny: renCandPrice.value,
    candidateMonths: renCandMonths.value
  })
)

/* --- 7. Multi-Brand Horizontal Compare --- */
const cmpBrandIds = ref<string[]>(['guangsuyun', 'twilight', 'flycat'])
function toggleCompareBrand(id: string) {
  if (cmpBrandIds.value.includes(id)) {
    if (cmpBrandIds.value.length > 1) {
      cmpBrandIds.value = cmpBrandIds.value.filter((x) => x !== id)
    }
  } else if (cmpBrandIds.value.length < 4) {
    cmpBrandIds.value = [...cmpBrandIds.value, id]
  }
}
const comparedBrands = computed(() =>
  brandsData.filter((b) => cmpBrandIds.value.includes(b.brandId))
)

/* --- 9. Evidence Coverage Explorer --- */
const evBrandId = ref('guangsuyun')
const evBrandCoverage = computed(() => {
  const b = brandsData.find((x) => x.brandId === evBrandId.value)
  if (!b) return null
  const brandFacts = factsData.filter((f) => f.brandId === b.brandId)
  const brandPlans = plansData.filter((p) => p.brandId === b.brandId)
  const brandImgs = evidenceData.filter((e) => e.brandId === b.brandId)
  const checklist = [
    { label: '官方/推广入口记录', ok: Boolean(b.primaryAffiliateUrl) },
    { label: '明确价格明细表格', ok: brandPlans.length > 0 },
    { label: '线路或协议资料记载', ok: b.routeTypes.length > 0 || b.protocols.length > 0 },
    { label: 'Clash/第三方兼容状态明确', ok: b.supportsClash !== 'unknown' },
    { label: '独立测速或解锁原图存档', ok: brandImgs.length > 0 },
    { label: '非历史归档状态', ok: b.operationalStatus !== 'historical' }
  ]
  const satisfied = checklist.filter((c) => c.ok).length
  return {
    brand: b,
    factCount: brandFacts.length,
    planCount: brandPlans.length,
    imageCount: brandImgs.length,
    checklist,
    satisfied,
    totalChecks: checklist.length
  }
})

/* --- 10. Network Troubleshooter --- */
const tsSymptom = ref('sub_fail')
const tsEnv = ref('clash_verge')
const tsResult = computed(() => {
  const map: Record<string, { cause: string; steps: string[]; guideUrl: string }> = {
    sub_fail: {
      cause: '常见原因包括订阅链接含非法空格、客户端格式不兼容（如将 V2Ray Base64 直接导入仅支持 Clash YAML 的旧配置）、或系统代理阻断订阅拉取。',
      steps: [
        '核对机场是否区分自研客户端与第三方 Clash/Mihomo 订阅权限。',
        '尝试关闭当前系统代理或 TUN 后再刷新订阅地址，避免环回请求失败。',
        '检查软件是否为当前维护版本，或使用官方支持的订阅格式（YAML / sing-box JSON）。'
      ],
      guideUrl: '/guides/subscription-failures/'
    },
    node_timeout: {
      cause: '节点全部超时通常与本地系统时间偏差（TLS/VLESS 校验失败）、DNS 污染回环或节点临时失效有关。',
      steps: [
        '确认系统时间与网络标准时间误差在 60 秒以内。',
        '切换至支持 DoH/DoT 的基础 DNS 设置，避免与客户端 fake-ip 冲突。',
        '使用内置延迟测试区分“全节点超时”与“单地区故障”。'
      ],
      guideUrl: '/guides/network-and-dns/'
    },
    tun_conflict: {
      cause: '同时运行多款代理软件、杀毒防火墙或 VPN 客户端会导致 TUN 虚拟网卡路由表冲突。',
      steps: [
        '确保同一时刻仅运行一款代理客户端的 TUN/系统代理模式。',
        '检查 Windows 管理员权限或 macOS 网络扩展授权状态。',
        '排查游戏加速器、企业 VPN 与本地网卡 DNS 锁定问题。'
      ],
      guideUrl: '/guides/network-and-dns/'
    }
  }
  return map[tsSymptom.value]
})

/* --- 11. Software + Subscription Total Cost --- */
const stSoftOneTime = ref(20) // e.g. Shadowrocket USD ~ ¥20
const stSoftAnnual = ref(0)
const stSubPrice = ref(99)
const stSubCycle = ref(12)
const stHorizon = ref(12)
const stackResult = computed(() =>
  estimateSoftwarePlusSubscription({
    softwareOneTimeCny: stSoftOneTime.value,
    softwareAnnualCny: stSoftAnnual.value,
    subscriptionPriceCny: stSubPrice.value,
    subscriptionCycleMonths: stSubCycle.value,
    horizonMonths: stHorizon.value
  })
)

/* --- 12. AI Short Drama Cost Calculator --- */
const sdEpisodes = ref(10)
const sdSecondsPerEp = ref(60)
const sdRetryFactor = ref(2.5)
const sdUnitPrice = ref(0.8)
const sdMemberShare = ref(198)
const sdAudioCost = ref(80)
const sdLaborCost = ref(0)
const sdResult = computed(() =>
  estimateShortDramaBudget({
    episodes: sdEpisodes.value,
    secondsPerEpisode: sdSecondsPerEp.value,
    retryFactor: sdRetryFactor.value,
    unitPricePerSecond: sdUnitPrice.value,
    membershipShareCost: sdMemberShare.value,
    audioAndAssetCost: sdAudioCost.value,
    laborAndEditingCost: sdLaborCost.value
  })
)
</script>

<template>
  <section class="dt-shell" aria-label="clash订阅台消费决策工具台">
    <div class="dt-tabs" role="tablist" aria-label="决策工具列表">
      <button
        v-for="t in tabs"
        :key="t.id"
        type="button"
        role="tab"
        :aria-selected="activeTab === t.id"
        :class="['dt-tab', { active: activeTab === t.id }]"
        @click="activeTab = t.id"
      >
        {{ t.label }}
      </button>
    </div>

    <!-- 1. Ledger -->
    <div v-show="activeTab === 'ledger'" class="dt-panel">
      <h3>1. 订阅消费账本（纯浏览器本地保存）</h3>
      <p class="dt-desc">
        用于记录已购套餐的名称、实际支出与到期时间。<strong>零账户、零上传：</strong>数据仅存储在您的本地浏览器 <code>localStorage</code>，禁止输入任何订阅链接、Token 或账号密码。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>套餐备注名称</span>
          <input v-model="newEntryName" type="text" placeholder="如：光速云-轻量版" />
        </label>
        <label>
          <span>实际支付 (CNY)</span>
          <input v-model.number="newEntryPrice" type="number" min="1" step="0.5" />
        </label>
        <label>
          <span>付款周期</span>
          <select v-model.number="newEntryCycle">
            <option :value="1">月付 (1个月)</option>
            <option :value="3">季付 (3个月)</option>
            <option :value="6">半年付 (6个月)</option>
            <option :value="12">年付 (12个月)</option>
            <option :value="0">一次性套餐</option>
          </select>
        </label>
        <label>
          <span>购买日期</span>
          <input v-model="newEntryPurchase" type="date" />
        </label>
        <label>
          <span>预计续费日期</span>
          <input v-model="newEntryRenewal" type="date" />
        </label>
      </div>
      <div class="dt-btn-row">
        <button type="button" class="j-btn j-btn-primary" @click="addLedgerItem">添加到本地账本</button>
        <button type="button" class="j-btn j-btn-outline" @click="clearLedger">清空全部本地记录</button>
      </div>
      <p v-if="ledgerMsg" class="dt-msg">{{ ledgerMsg }}</p>

      <div class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">已记录累计支出</span>
          <strong class="dt-kpi-val">¥{{ ledgerSummary.totalRecordedSpendCny }}</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">周期折合月均支出</span>
          <strong class="dt-kpi-val">¥{{ ledgerSummary.recurringMonthlyEquivalentCny }}/月</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">周期年化推算支出</span>
          <strong class="dt-kpi-val">¥{{ ledgerSummary.projectedAnnualSpendCny }}/年</strong>
        </div>
      </div>

      <div v-if="ledgerSummary.upcomingRenewals.length" class="dt-table-scroll">
        <table id="ledger-table" class="dt-table tabular-nums">
          <thead>
            <tr>
              <th>套餐备注</th>
              <th>周期</th>
              <th>实付金额</th>
              <th>购买日期</th>
              <th>续费日期</th>
              <th>距离到期</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in ledgerSummary.upcomingRenewals" :key="item.id">
              <td>{{ item.name }}</td>
              <td>{{ cycleLabel(item.cycleMonths) }}</td>
              <td>¥{{ item.priceCny }}</td>
              <td>{{ item.purchaseDate || '—' }}</td>
              <td>{{ item.renewalDate || '—' }}</td>
              <td>
                {{
                  item.daysRemaining === null
                    ? '—'
                    : item.daysRemaining >= 0
                      ? `剩余 ${item.daysRemaining} 天`
                      : `已过 ${Math.abs(item.daysRemaining)} 天`
                }}
              </td>
              <td>
                <button type="button" class="dt-del-btn" @click="removeLedgerItem(item.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <p v-else class="dt-empty">当前本地账本为空，可在上方录入您的历史订阅消费进行管理。</p>
    </div>

    <!-- 2. Annual Cost Comparator -->
    <div v-show="activeTab === 'annual'" class="dt-panel">
      <h3>2. 年度订阅成本比较器</h3>
      <p class="dt-desc">
        按实际整周期付款口径计算指定评估月数内的预计支出（<code>所需周期数 = ceil(评估月数 / 周期月数)</code>），不虚构未核验折扣。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>评估时间窗口 (月)</span>
          <input v-model.number="annualHorizon" type="number" min="1" max="36" />
        </label>
        <label>
          <span>方案 A 名称</span>
          <input v-model="planAName" type="text" />
        </label>
        <label>
          <span>方案 A 实付 (CNY)</span>
          <input v-model.number="planAPrice" type="number" min="0" />
        </label>
        <label>
          <span>方案 A 周期 (月)</span>
          <select v-model.number="planACycle">
            <option :value="1">月付 (1)</option>
            <option :value="3">季付 (3)</option>
            <option :value="6">半年付 (6)</option>
            <option :value="12">年付 (12)</option>
          </select>
        </label>
        <label>
          <span>方案 B 名称</span>
          <input v-model="planBName" type="text" />
        </label>
        <label>
          <span>方案 B 实付 (CNY)</span>
          <input v-model.number="planBPrice" type="number" min="0" />
        </label>
        <label>
          <span>方案 B 周期 (月)</span>
          <select v-model.number="planBCycle">
            <option :value="1">月付 (1)</option>
            <option :value="3">季付 (3)</option>
            <option :value="6">半年付 (6)</option>
            <option :value="12">年付 (12)</option>
          </select>
        </label>
      </div>

      <div v-if="annualResA.error || annualResB.error" class="dt-warn">
        {{ annualResA.error || annualResB.error }}
      </div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">{{ planAName }} ({{ annualHorizon }}个月)</span>
          <strong class="dt-kpi-val">¥{{ annualResA.totalOutlayCny }}</strong>
          <small>需买 {{ annualResA.periodsNeeded }} 次 · 折合 ¥{{ annualResA.effectiveMonthlyCny }}/月</small>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">{{ planBName }} ({{ annualHorizon }}个月)</span>
          <strong class="dt-kpi-val">¥{{ annualResB.totalOutlayCny }}</strong>
          <small>需买 {{ annualResB.periodsNeeded }} 次 · 折合 ¥{{ annualResB.effectiveMonthlyCny }}/月</small>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">窗口期支出差额 (A - B)</span>
          <strong class="dt-kpi-val">¥{{ Number((annualResA.totalOutlayCny - annualResB.totalOutlayCny).toFixed(2)) }}</strong>
          <small>提示：长周期单价低，但承担更高的预付服务持续风险</small>
        </div>
      </div>
    </div>

    <!-- 3. Plan Budget Filter -->
    <div v-show="activeTab === 'filter'" class="dt-panel">
      <h3>3. 套餐预算筛选器</h3>
      <p class="dt-desc">直接读取统一套餐库 <code>data/plans.json</code>，按实付上限、周期与流量需求筛选。</p>
      <PlansExplorer />
    </div>

    <!-- 4. Traffic Estimator -->
    <div v-show="activeTab === 'traffic'" class="dt-panel">
      <h3>4. 每月流量需求估算器</h3>
      <p class="dt-desc">
        按网页约 0.25GB/h、1080p 视频约 1.8GB/h、1440p 约 3.2GB/h、4K 约 7.0GB/h 的经验估算口径乘以节点倍率，实际消耗受缓存、编码与并发下载影响（波动范围约 ±30%）。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>每日网页/AI/办公 (小时)</span>
          <input v-model.number="trWebHrs" type="number" min="0" step="0.5" />
        </label>
        <label>
          <span>每日流媒体视频 (小时)</span>
          <input v-model.number="trVideoHrs" type="number" min="0" step="0.5" />
        </label>
        <label>
          <span>视频主力清晰度</span>
          <select v-model="trVideoQual">
            <option value="1080p">1080p 高清</option>
            <option value="1440p">1440p 2K</option>
            <option value="4k">4K 超高清</option>
          </select>
        </label>
        <label>
          <span>每月大文件/代码拉取 (GB)</span>
          <input v-model.number="trAiDevGb" type="number" min="0" step="5" />
        </label>
        <label>
          <span>节点流量倍率</span>
          <input v-model.number="trMultiplier" type="number" min="0.1" step="0.1" />
        </label>
      </div>
      <div v-if="trafficResult.error" class="dt-warn">{{ trafficResult.error }}</div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">估算实际月用量</span>
          <strong class="dt-kpi-val">{{ trafficResult.baseGb }} GB/月</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">乘以倍率后计费需求</span>
          <strong class="dt-kpi-val">{{ trafficResult.billedGb }} GB/月</strong>
        </div>
      </div>
    </div>

    <!-- 5. One-time Traffic Duration -->
    <div v-show="activeTab === 'onetime'" class="dt-panel">
      <h3>5. 一次性流量使用周期计算器</h3>
      <p class="dt-desc">
        计算公式：<code>预计可用月数 = (总流量 - 已用流量) / (预计月用量 × 倍率)</code>。<strong>重要提示：</strong>计算结果仅为流量消耗估算，不代表服务商运营期限或永不失效承诺。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>套餐总流量 (GB)</span>
          <input v-model.number="otTotalGb" type="number" min="1" />
        </label>
        <label>
          <span>已消耗流量 (GB)</span>
          <input v-model.number="otUsedGb" type="number" min="0" />
        </label>
        <label>
          <span>预计每月真实消耗 (GB)</span>
          <input v-model.number="otMonthlyUsage" type="number" min="1" />
        </label>
        <label>
          <span>常用节点倍率</span>
          <input v-model.number="otMultiplier" type="number" min="0.1" step="0.1" />
        </label>
      </div>
      <div v-if="oneTimeResult.error" class="dt-warn">{{ oneTimeResult.error }}</div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">剩余可用基础流量</span>
          <strong class="dt-kpi-val">{{ oneTimeResult.remainingGb }} GB</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">预计消耗完所需时间</span>
          <strong class="dt-kpi-val">{{ oneTimeResult.estimatedMonths }} 个月</strong>
        </div>
      </div>
    </div>

    <!-- 6. Renewal Comparator -->
    <div v-show="activeTab === 'renewal'" class="dt-panel">
      <h3>6. 续费决策比较器</h3>
      <p class="dt-desc">
        对比继续续费现有套餐与更换为候选套餐之间的资金支出与回本周期差异（仅做客观费用比较，不编造“推荐评分”）。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>当前套餐折合月费 (CNY)</span>
          <input v-model.number="renCurrMonthly" type="number" min="0" />
        </label>
        <label>
          <span>当前未用完沉没成本/余额 (CNY)</span>
          <input v-model.number="renCurrRemaining" type="number" min="0" />
        </label>
        <label>
          <span>从库中载入候选套餐</span>
          <select v-model="renCandPlanId" @change="syncCandidatePlan">
            <option v-for="p in plansData.filter(x => x.priceCny && x.billingCycle !== 'one_time' && x.saleStatus !== 'historical').slice(0, 60)" :key="p.planId" :value="p.planId">
              {{ p.brandName }} · {{ p.name }} (¥{{ p.priceCny }}/{{ p.billingCycleLabel }})
            </option>
          </select>
        </label>
        <label>
          <span>候选套餐实付 (CNY)</span>
          <input v-model.number="renCandPrice" type="number" min="0" />
        </label>
        <label>
          <span>候选套餐周期 (月)</span>
          <input v-model.number="renCandMonths" type="number" min="1" />
        </label>
      </div>
      <div v-if="renewalResult.error" class="dt-warn">{{ renewalResult.error }}</div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">候选方案折合月费</span>
          <strong class="dt-kpi-val">¥{{ renewalResult.candidateMonthlyCny }}/月</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">12个月预计差额 (负值代表更省)</span>
          <strong class="dt-kpi-val">¥{{ renewalResult.annualDiffCny }}</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">抵消沉没余额回本时间</span>
          <strong class="dt-kpi-val">{{ renewalResult.breakEvenMonths !== null ? `${renewalResult.breakEvenMonths} 个月` : '候选方案不更省' }}</strong>
        </div>
      </div>
    </div>

    <!-- 7. Brand Horizontal Compare -->
    <div v-show="activeTab === 'compare'" class="dt-panel">
      <h3>7. 品牌横向对照工具（最多选择 4 家）</h3>
      <p class="dt-desc">勾选需要横向对照的品牌，真实展示价格起价、协议、Clash 兼容性、实测原图状态与已知限制。</p>
      <div class="dt-chip-grid">
        <button
          v-for="b in brandsData"
          :key="b.brandId"
          type="button"
          :class="['dt-chip', { active: cmpBrandIds.includes(b.brandId) }]"
          @click="toggleCompareBrand(b.brandId)"
        >
          #{{ b.displayOrder }} {{ b.name }}
        </button>
      </div>
      <div class="dt-table-scroll">
        <table class="dt-table tabular-nums">
          <thead>
            <tr>
              <th>比较维度</th>
              <th v-for="b in comparedBrands" :key="b.brandId">
                <a :href="b.canonicalUrl">{{ b.name }}</a>
              </th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>运营状态</td>
              <td v-for="b in comparedBrands" :key="b.brandId">
                {{ b.operationalStatus === 'historical' ? '历史档案' : '资料收录（待核验）' }}
              </td>
            </tr>
            <tr>
              <td>基础入门参考</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.basicData || '见详表' }}</td>
            </tr>
            <tr>
              <td>线路与协议</td>
              <td v-for="b in comparedBrands" :key="b.brandId">
                {{ b.routeTypes.join('/') || '未知' }} · {{ b.protocols.join('/') || '未知' }}
              </td>
            </tr>
            <tr>
              <td>Clash 通用订阅</td>
              <td v-for="b in comparedBrands" :key="b.brandId">
                {{ b.supportsClash === true ? '支持' : b.supportsClash === false ? '仅自研' : b.supportsClash === 'conditional' ? '限指定套餐' : '未核验' }}
              </td>
            </tr>
            <tr>
              <td>原始测速截图</td>
              <td v-for="b in comparedBrands" :key="b.brandId">
                {{ b.hasSpeedtestImage ? '有（见档案）' : '暂无' }}
              </td>
            </tr>
            <tr>
              <td>核心限制</td>
              <td v-for="b in comparedBrands" :key="b.brandId">{{ b.limitsSummary || '待核实' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 8. Client Compatibility -->
    <div v-show="activeTab === 'compat'" class="dt-panel">
      <h3>8. 客户端兼容性查询</h3>
      <p class="dt-desc">区分“操作系统平台”“客户端软件”与“机场品牌订阅权限”，不支持自动推定。</p>
      <CompatibilityMatrix />
    </div>

    <!-- 9. Evidence Coverage -->
    <div v-show="activeTab === 'evidence'" class="dt-panel">
      <h3>9. 事实证据完整度工具</h3>
      <p class="dt-desc">
        统计每家品牌在本站 6 项核心核验维度的资料覆盖情况。<strong>声明：</strong>资料完整度仅代表当前收录数据的可追溯程度，<strong>不代表</strong>品牌速度、稳定性或安全评分。
      </p>
      <label class="dt-single-select">
        <span>选择品牌查看证据明细：</span>
        <select v-model="evBrandId">
          <option v-for="b in brandsData" :key="b.brandId" :value="b.brandId">
            #{{ b.displayOrder }} {{ b.name }}
          </option>
        </select>
      </label>
      <div v-if="evBrandCoverage" class="ev-cov-box">
        <div class="dt-kpi-row tabular-nums">
          <div class="dt-kpi">
            <span class="dt-kpi-label">核验维度满足数</span>
            <strong class="dt-kpi-val">{{ evBrandCoverage.satisfied }} / {{ evBrandCoverage.totalChecks }}</strong>
          </div>
          <div class="dt-kpi">
            <span class="dt-kpi-label">结构化事实条目</span>
            <strong class="dt-kpi-val">{{ evBrandCoverage.factCount }} 条</strong>
          </div>
          <div class="dt-kpi">
            <span class="dt-kpi-label">原始套餐表格行</span>
            <strong class="dt-kpi-val">{{ evBrandCoverage.planCount }} 行</strong>
          </div>
          <div class="dt-kpi">
            <span class="dt-kpi-label">实测/解锁原图</span>
            <strong class="dt-kpi-val">{{ evBrandCoverage.imageCount }} 张</strong>
          </div>
        </div>
        <ul class="ev-check-list">
          <li v-for="(chk, i) in evBrandCoverage.checklist" :key="i">
            <span :class="['j-badge', chk.ok ? 'j-badge-ok' : 'j-badge-neutral']">
              {{ chk.ok ? '已覆盖' : '待核实/无' }}
            </span>
            {{ chk.label }}
          </li>
        </ul>
      </div>
    </div>

    <!-- 10. Network Troubleshooter -->
    <div v-show="activeTab === 'troubleshoot'" class="dt-panel">
      <h3>10. 网络故障诊断助手</h3>
      <div class="dt-form-grid">
        <label>
          <span>当前遇到的问题类型</span>
          <select v-model="tsSymptom">
            <option value="sub_fail">订阅导入失败或更新报错</option>
            <option value="node_timeout">全部节点超时 / 无法连接</option>
            <option value="tun_conflict">开启 TUN 后断网或软件冲突</option>
          </select>
        </label>
        <label>
          <span>当前客户端环境</span>
          <select v-model="tsEnv">
            <option value="clash_verge">Clash Verge Rev / Mihomo 桌面端</option>
            <option value="mobile">Shadowrocket / FlClash / v2rayNG</option>
            <option value="openwrt">OpenWrt 软路由 (OpenClash/Nikki)</option>
          </select>
        </label>
      </div>
      <div class="dt-diag-box">
        <p><strong>可能根因：</strong>{{ tsResult.cause }}</p>
        <ol>
          <li v-for="(st, i) in tsResult.steps" :key="i">{{ st }}</li>
        </ol>
        <a :href="tsResult.guideUrl" class="j-btn j-btn-outline">阅读完整故障排查文档 →</a>
      </div>
    </div>

    <!-- 11. Software + Subscription Total Cost -->
    <div v-show="activeTab === 'stack'" class="dt-panel">
      <h3>11. 软件授权与订阅服务总成本计算器</h3>
      <p class="dt-desc">许多 iOS/macOS 第三方客户端（如 Shadowrocket、Stash、Surge）需单独付费买断或年付，应与机场订阅费用分开统计后合并估算。</p>
      <div class="dt-form-grid">
        <label>
          <span>客户端一次性买断费 (CNY)</span>
          <input v-model.number="stSoftOneTime" type="number" min="0" />
        </label>
        <label>
          <span>客户端年费/订阅费 (CNY/年)</span>
          <input v-model.number="stSoftAnnual" type="number" min="0" />
        </label>
        <label>
          <span>机场订阅单期金额 (CNY)</span>
          <input v-model.number="stSubPrice" type="number" min="0" />
        </label>
        <label>
          <span>机场付款周期 (月)</span>
          <select v-model.number="stSubCycle">
            <option :value="1">月付 (1)</option>
            <option :value="3">季付 (3)</option>
            <option :value="12">年付 (12)</option>
          </select>
        </label>
        <label>
          <span>总评估周期 (月)</span>
          <input v-model.number="stHorizon" type="number" min="1" max="36" />
        </label>
      </div>
      <div v-if="stackResult.error" class="dt-warn">{{ stackResult.error }}</div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">软件授权总支出</span>
          <strong class="dt-kpi-val">¥{{ stackResult.softwareTotalCny }}</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">网络订阅总支出</span>
          <strong class="dt-kpi-val">¥{{ stackResult.subscriptionTotalCny }}</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">合计总消费 ({{ stHorizon }}个月)</span>
          <strong class="dt-kpi-val">¥{{ stackResult.combinedTotalCny }}</strong>
          <small>摊薄月均 ¥{{ stackResult.combinedMonthlyCny }}/月</small>
        </div>
      </div>
    </div>

    <!-- 12. AI Short Drama Cost Calculator -->
    <div v-show="activeTab === 'shortdrama'" class="dt-panel">
      <h3>12. AI短剧与AI漫剧制作成本计算器</h3>
      <p class="dt-desc">
        依据公式：<code>预计计费生成秒数 = 集数 × 每集成片秒数 × 生成与重试系数</code>；<code>总预算 = 视频生成费 + 会员分摊 + 配音素材 + 剪辑人工</code>。本工具输出为项目预算估算，不代表平台真实实时报价。
      </p>
      <div class="dt-form-grid">
        <label>
          <span>短剧集数</span>
          <input v-model.number="sdEpisodes" type="number" min="1" />
        </label>
        <label>
          <span>每集成片时长 (秒)</span>
          <input v-model.number="sdSecondsPerEp" type="number" min="1" />
        </label>
        <label>
          <span>生成与抽卡重试系数 (≥1)</span>
          <input v-model.number="sdRetryFactor" type="number" min="1" step="0.5" />
        </label>
        <label>
          <span>视频生成单价 (元/秒)</span>
          <input v-model.number="sdUnitPrice" type="number" min="0" step="0.1" />
        </label>
        <label>
          <span>工具会员分摊费用 (元)</span>
          <input v-model.number="sdMemberShare" type="number" min="0" />
        </label>
        <label>
          <span>配音/音效/授权素材 (元)</span>
          <input v-model.number="sdAudioCost" type="number" min="0" />
        </label>
        <label>
          <span>人工与后期剪辑 (元)</span>
          <input v-model.number="sdLaborCost" type="number" min="0" />
        </label>
      </div>
      <div v-if="sdResult.error" class="dt-warn">{{ sdResult.error }}</div>
      <div v-else class="dt-kpi-row tabular-nums">
        <div class="dt-kpi">
          <span class="dt-kpi-label">成片总时长 / 计费总秒数</span>
          <strong class="dt-kpi-val">{{ sdResult.finishedSeconds }}s / {{ sdResult.billedGenerationSeconds }}s</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">视频生成估算费</span>
          <strong class="dt-kpi-val">¥{{ sdResult.videoGenerationCost }}</strong>
        </div>
        <div class="dt-kpi">
          <span class="dt-kpi-label">项目总预算估算</span>
          <strong class="dt-kpi-val">¥{{ sdResult.totalBudget }}</strong>
          <small>单集摊薄 ¥{{ sdResult.costPerEpisode }}/集</small>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.dt-shell {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  overflow: hidden;
  margin: 18px 0;
}
.dt-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  padding: 12px;
  background: var(--journal-surface-alt);
  border-bottom: 1px solid var(--journal-border);
}
.dt-tab {
  padding: 6px 12px;
  font-size: 0.83rem;
  font-weight: 600;
  border: 1px solid var(--journal-border-strong);
  background: var(--journal-surface);
  color: var(--journal-ink);
  border-radius: 4px;
  cursor: pointer;
}
.dt-tab.active {
  background: var(--journal-brand);
  color: #fff;
  border-color: var(--journal-brand);
}
.dt-panel {
  padding: 20px;
}
.dt-panel h3 {
  margin-top: 0 !important;
}
.dt-desc {
  font-size: 0.88rem;
  color: var(--journal-muted);
  margin-bottom: 16px;
}
.dt-form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 12px;
  margin-bottom: 14px;
}
.dt-form-grid label,
.dt-single-select {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 0.82rem;
  font-weight: 600;
}
.dt-form-grid input,
.dt-form-grid select,
.dt-single-select select {
  padding: 7px 10px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
  color: var(--journal-ink);
}
.dt-btn-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 10px;
}
.dt-msg {
  font-size: 0.85rem;
  color: var(--journal-ok);
  margin: 6px 0;
}
.dt-warn {
  padding: 10px 14px;
  background: var(--journal-warn-soft);
  border: 1px solid rgba(183, 91, 76, 0.3);
  border-radius: 4px;
  color: var(--journal-warn);
  font-size: 0.88rem;
  margin: 10px 0;
}
.dt-kpi-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 12px;
  margin: 16px 0;
}
.dt-kpi {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.dt-kpi-label {
  font-size: 0.78rem;
  color: var(--journal-muted);
}
.dt-kpi-val {
  font-size: 1.3rem;
  color: var(--journal-brand);
}
.dt-kpi small {
  font-size: 0.76rem;
  color: var(--journal-muted);
}
.dt-table-scroll {
  overflow-x: auto;
}
.dt-table {
  width: 100%;
  margin-top: 10px;
}
.dt-del-btn {
  padding: 3px 8px;
  font-size: 0.78rem;
  border: 1px solid var(--journal-warn);
  color: var(--journal-warn);
  background: transparent;
  border-radius: 3px;
  cursor: pointer;
}
.dt-empty {
  padding: 16px;
  border: 1px dashed var(--journal-border-strong);
  border-radius: 4px;
  text-align: center;
  color: var(--journal-muted);
  font-size: 0.88rem;
}
.dt-chip-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}
.dt-chip {
  padding: 4px 10px;
  font-size: 0.8rem;
  border: 1px solid var(--journal-border-strong);
  background: var(--journal-surface-alt);
  border-radius: 4px;
  cursor: pointer;
}
.dt-chip.active {
  background: var(--journal-brand);
  color: #fff;
  border-color: var(--journal-brand);
}
.ev-check-list {
  list-style: none;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 8px;
}
.ev-check-list li {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.88rem;
}
.dt-diag-box {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px 16px;
  font-size: 0.9rem;
}
</style>
