<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vitepress'
import brandsData from '../../../../data/brands.json'
import plansData from '../../../../data/plans.json'
import clientsData from '../../../../data/clients.json'
import evidenceData from '../../../../data/evidence.json'
import siteConfig from '../../../../data/site-config.json'
import CompatibilityMatrix from './CompatibilityMatrix.vue'
import NetworkPathDiagram from './NetworkPathDiagram.vue'

const router = useRouter()
const searchQ = ref('')

function goSearch() {
  const q = searchQ.value.trim()
  router.go(q ? `/search/?q=${encodeURIComponent(q)}` : '/search/')
}

/* Second Screen: Interactive Subscription Decision Console */
const budgetMax = ref(35)
const cyclePref = ref<'all' | 'monthly' | 'annual' | 'one_time'>('all')
const minGb = ref(60)
const requireClash = ref(true)

const brandLookup = computed(() => {
  const m = new Map<string, (typeof brandsData)[number]>()
  for (const b of brandsData) m.set(b.brandId, b)
  return m
})

const consoleMatches = computed(() => {
  return plansData
    .filter((p) => {
      if (p.saleStatus === 'historical' || p.saleStatus === 'unverified_in_latest_brief') return false
      if (p.priceCny === null || p.priceCny > budgetMax.value) return false
      if (cyclePref.value !== 'all' && p.billingCycle !== cyclePref.value) return false
      if (p.trafficGb === null || p.trafficGb < minGb.value) return false
      const b = brandLookup.value.get(p.brandId)
      if (requireClash.value && b?.supportsClash !== true && b?.supportsClash !== 'conditional') return false
      return true
    })
    .slice(0, 6)
    .map((p) => ({
      ...p,
      brand: brandLookup.value.get(p.brandId)
    }))
})

/* Third Screen: Guangsuyun 4-tier special brief */
const guangsuyun = computed(() => brandsData.find((b) => b.brandId === 'guangsuyun'))
const gsyPlans = computed(() => {
  const g = guangsuyun.value as { specialBrief?: { featuredPlans?: Array<Record<string, unknown>> } } | undefined
  return g?.specialBrief?.featuredPlans || []
})

/* Fourth Screen: Commercial 1–15 + Cataloged 16–34 */
const showAllBrands = ref(false)
const displayedBrands = computed(() =>
  showAllBrands.value ? brandsData : brandsData.slice(0, 15)
)

/* Fifth Screen: Plan Cost Study Samples (verified numeric snapshots) */
const planCostSamples = computed(() => [
  {
    brand: '光速云',
    url: '/brands/guangsuyun/',
    plan: '极速版',
    cycle: '月付',
    pay: '¥25',
    eqMonth: '¥25.00/月',
    traffic: '168GB/月',
    perGb: '¥0.149/GB',
    note: 'IPLC 1倍流量，标称最高2.5Gbps'
  },
  {
    brand: '光速云',
    url: '/brands/guangsuyun/',
    plan: '轻量版',
    cycle: '年付',
    pay: '¥99',
    eqMonth: '¥8.25/月（折算）',
    traffic: '69GB/月（全年828GB）',
    perGb: '¥0.120/GB',
    note: '实际一次性支付¥99，不打折'
  },
  {
    brand: '光速云',
    url: '/brands/guangsuyun/',
    plan: '致敬斯诺克147',
    cycle: '一次性',
    pay: '¥147',
    eqMonth: '不按月计费',
    traffic: '247GB 总流量',
    perGb: '¥0.595/GB',
    note: '非每月247GB；不打折'
  },
  {
    brand: '暮光加速',
    url: '/brands/twilight/',
    plan: '基础版 / 年付轻量版',
    cycle: '月付 / 年付',
    pay: '¥20 / ¥109',
    eqMonth: '¥20.00 / ¥9.08',
    traffic: '120GB/月 / 70GB/月',
    perGb: '¥0.167 / ¥0.130',
    note: '第三方订阅支持未单独写明'
  },
  {
    brand: '飞猫云',
    url: '/brands/flycat/',
    plan: '学生版年付',
    cycle: '年付',
    pay: '¥84',
    eqMonth: '¥7.00/月（折算）',
    traffic: '60GB/月',
    perGb: '¥0.117/GB',
    note: '同时提供128GB月付¥20'
  }
])
</script>

<template>
  <main class="hj-page">
    <!-- Screen 1: Digital Subscription Journal Masthead -->
    <section class="hj-masthead">
      <div class="hj-container">
        <div class="hj-mast-grid">
          <div class="hj-mast-left">
            <div class="hj-kicker">
              <span class="j-badge j-badge-brand">DIGITAL SUBSCRIPTION JOURNAL</span>
              <span class="hj-domain">clashverget.homes</span>
              <span class="hj-issue tabular-nums">数据核对日期：2026-12-17</span>
            </div>
            <h1 class="hj-h1">Clash订阅推荐、机场套餐与消费决策指南</h1>
            <p class="hj-lead">
              <strong>看懂订阅、选对套餐、管理网络消费。</strong>
              clash订阅台不是单纯的机场排行榜或软件下载站，而是围绕“需求识别 → 客户端兼容 → 周期预算 → 证据核查 → 续费评估”全生命周期的数据研究平台。
            </p>
            <div class="hj-search-bar">
              <input
                v-model="searchQ"
                type="search"
                placeholder="检索机场品牌、套餐价格、Clash Verge Rev、IPLC、故障..."
                aria-label="全站搜索"
                @keydown.enter="goSearch"
              />
              <button type="button" class="j-btn j-btn-primary" @click="goSearch">全站检索</button>
              <a href="/subscriptions/clash-guide/" class="j-btn j-btn-outline">进入订阅研究</a>
            </div>
          </div>

          <aside class="hj-mast-stats" aria-label="全站实体数据底座规模">
            <div class="hj-stat-title">统一数据底座实时统计</div>
            <div class="hj-stat-grid tabular-nums">
              <div class="hj-stat-cell">
                <strong>{{ brandsData.length }} 家</strong>
                <span>收录品牌档案（含4家历史）</span>
              </div>
              <div class="hj-stat-cell">
                <strong>{{ plansData.length }} 条</strong>
                <span>原始套餐价格表格行</span>
              </div>
              <div class="hj-stat-cell">
                <strong>{{ clientsData.length }} 款</strong>
                <span>六大平台通用客户端</span>
              </div>
              <div class="hj-stat-cell">
                <strong>{{ evidenceData.length }} 张</strong>
                <span>原始测速与解锁截图</span>
              </div>
            </div>
            <p class="hj-stat-foot">
              全部价格、折扣、兼容关系与推广入口统一源自 <code>data/*.json</code>，未核验字段明示为待核实，绝不以 0 冒充未知。
            </p>
          </aside>
        </div>
      </div>
    </section>

    <!-- Screen 2: Subscription Decision Console -->
    <section class="hj-section">
      <div class="hj-container">
        <div class="hj-sec-head">
          <div>
            <span class="hj-sec-num">02｜订阅决策控制台</span>
            <h2>按实际支付上限、付款周期与 Clash 兼容条件筛选</h2>
          </div>
          <a href="/tools/" class="hj-more">打开全部 12 款消费决策工具 →</a>
        </div>

        <div class="hj-console">
          <div class="hj-console-controls">
            <label>
              <span>实付金额上限 (¥{{ budgetMax }})</span>
              <input v-model.number="budgetMax" type="range" min="15" max="300" step="5" />
            </label>
            <label>
              <span>付款周期偏好</span>
              <select v-model="cyclePref">
                <option value="all">全部在录周期</option>
                <option value="monthly">仅月付</option>
                <option value="annual">仅年付</option>
                <option value="one_time">仅一次性/不限时</option>
              </select>
            </label>
            <label>
              <span>最低流量 (GB)</span>
              <input v-model.number="minGb" type="number" min="0" step="10" />
            </label>
            <label class="hj-check-inline">
              <input v-model="requireClash" type="checkbox" />
              <span>仅看资料支持 Clash 通用订阅</span>
            </label>
          </div>

          <div class="hj-console-results">
            <div v-if="consoleMatches.length === 0" class="hj-empty">
              当前条件无匹配套餐，请调高预算上限或放宽周期与流量过滤。
            </div>
            <div v-else class="hj-match-grid">
              <article v-for="m in consoleMatches" :key="m.planId" class="hj-match-card">
                <div class="hj-match-top">
                  <a :href="m.brand?.canonicalUrl" class="hj-match-brand">{{ m.brandName }}</a>
                  <span class="j-badge j-badge-neutral">{{ m.billingCycleLabel }}</span>
                </div>
                <div class="hj-match-name">{{ m.name }}</div>
                <div class="hj-match-price tabular-nums">
                  ¥{{ m.priceCny }} <span>· {{ m.trafficLabel }} ({{ m.resetCycleLabel }})</span>
                </div>
              </article>
            </div>
            <p class="hj-console-note">
              说明：本筛选器为纯客观条件匹配，已排除 4 家历史归档品牌；仅提供折算参考价的 12 家品牌请见下方完整目录。
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- Screen 3: Primary Brand Research — Guangsuyun -->
    <section class="hj-section hj-section-tint">
      <div class="hj-container">
        <div class="hj-sec-head">
          <div>
            <span class="hj-sec-num">03｜第一主推专项研究</span>
            <h2>光速云（2020年运营资料）：四档专项核对套餐与消费研究</h2>
          </div>
          <a href="/brands/guangsuyun/" class="hj-more">阅读光速云万字级旗舰深评 →</a>
        </div>

        <div class="hj-gsy-box">
          <div class="hj-gsy-summary">
            <div class="hj-gsy-badges">
              <span class="j-badge j-badge-accent">第一主推品牌</span>
              <span class="j-badge j-badge-brand">IEPL / 极速与定制版标称 IPLC</span>
              <span class="j-badge j-badge-ok">自研客户端 + Clash / Shadowrocket</span>
            </div>
            <p>
              光速云在本站专项资料中明确列出 4 档在售规格（月付 → 年付 → 一次性）：极速版 ¥25/月（168GB）、定制版 ¥680/月（500GB）、轻量版 ¥99/年（69GB/月，折合 ¥8.25/月）、致敬斯诺克147永久套餐 ¥147一次性（247GB总流量）。新人优惠码 <code>AMM</code>（具体折扣与有效期以实际活动为准；轻量版与147套餐专项资料标注不打折）。
            </p>
            <p class="hj-gsy-caveat">
              <strong>口径核查提示：</strong>V2.2 综合清单另存流光版（¥34/268GB）、量子版（¥68/568GB）、无界版（¥138/900GB）3 档记录；因最新专项资料未列，本站将其标为“待官网核实是否在售”。单节点最高 2.5Gbps 为品牌标称规格，非本站实测速度。
            </p>
            <div class="hj-gsy-cta">
              <a
                v-if="guangsuyun?.primaryAffiliateUrl"
                :href="guangsuyun.primaryAffiliateUrl"
                target="_blank"
                rel="nofollow sponsored noopener"
                class="j-btn j-btn-accent"
              >
                前往光速云注册入口（优惠码 AMM）
              </a>
              <a href="/brands/guangsuyun/" class="j-btn j-btn-outline">查看7档对照与5张解锁原图</a>
            </div>
            <p class="j-disclosure">{{ siteConfig.disclosureText }}</p>
          </div>

          <div class="hj-gsy-cards">
            <article v-for="(p, idx) in gsyPlans" :key="idx" class="hj-gsy-card">
              <div class="hj-gsy-card-top">
                <span class="j-badge j-badge-brand">{{ p.billingCycleLabel }}</span>
                <strong>{{ p.name }}</strong>
              </div>
              <div class="hj-gsy-price tabular-nums">
                ¥{{ p.priceCny }}
                <small>/{{ p.billingCycle === 'monthly' ? '月' : p.billingCycle === 'annual' ? '年' : '一次性' }}</small>
              </div>
              <div class="hj-gsy-traffic">
                {{ p.trafficGb }}GB{{ p.resetCycle === 'monthly' ? '/月（每月重置）' : '总流量（非每月重置）' }}
              </div>
              <div class="hj-gsy-meta">
                {{ p.route }} · {{ p.discountPolicy }}
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <!-- Screen 4: Commercial Directory & 34 Brands -->
    <section class="hj-section">
      <div class="hj-container">
        <div class="hj-sec-head">
          <div>
            <span class="hj-sec-num">04｜机场品牌档案与推荐目录</span>
            <h2>按商业展示序收录的 34 家机场品牌档案（商业顺序 ≠ 性能排名）</h2>
          </div>
          <a href="/airports/" class="hj-more">进入 34 家品牌筛选数据库 →</a>
        </div>

        <div class="hj-brand-grid">
          <article v-for="b in displayedBrands" :key="b.brandId" class="hj-brand-card">
            <div class="hj-brand-top">
              <span class="hj-brand-idx tabular-nums">#{{ String(b.displayOrder).padStart(2, '0') }}</span>
              <a :href="b.canonicalUrl" class="hj-brand-name">{{ b.name }}</a>
              <span :class="['j-badge', b.operationalStatus === 'historical' ? 'j-badge-warn' : b.displayOrder === 1 ? 'j-badge-accent' : 'j-badge-neutral']">
                {{ b.operationalStatus === 'historical' ? '历史' : b.displayOrder === 1 ? '主推' : b.displayOrder <= 15 ? '推荐' : '收录' }}
              </span>
            </div>
            <p class="hj-brand-desc">{{ b.basicData || b.plansSummary }}</p>
            <div class="hj-brand-foot">
              <span>{{ b.supportsClash === true ? 'Clash兼容' : b.supportsClash === false ? '仅自研' : b.supportsClash === 'conditional' ? '条件兼容' : '待核验' }}</span>
              <a :href="b.canonicalUrl">完整档案 →</a>
            </div>
          </article>
        </div>

        <div class="hj-toggle-row">
          <button type="button" class="j-btn j-btn-outline" @click="showAllBrands = !showAllBrands">
            {{ showAllBrands ? '收起其余 19 家收录档案' : '展开全部 34 家收录品牌（含4家历史档案）' }}
          </button>
        </div>
      </div>
    </section>

    <!-- Screen 5: Plan Consumption Study -->
    <section class="hj-section hj-section-tint">
      <div class="hj-container">
        <div class="hj-sec-head">
          <div>
            <span class="hj-sec-num">05｜套餐消费研究</span>
            <h2>实付金额、折合月成本与名义单 GB 成本对照（统一口径）</h2>
          </div>
          <a href="/plans/" class="hj-more">查看全部 231 条套餐数据表 →</a>
        </div>

        <div class="hj-table-wrap">
          <table class="hj-table tabular-nums">
            <thead>
              <tr>
                <th>品牌</th>
                <th>代表套餐</th>
                <th>计费周期</th>
                <th>实际支付</th>
                <th>折合月均</th>
                <th>名义流量</th>
                <th>名义单GB</th>
                <th>口径与权益说明</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(row, i) in planCostSamples" :key="i">
                <td><a :href="row.url">{{ row.brand }}</a></td>
                <td>{{ row.plan }}</td>
                <td>{{ row.cycle }}</td>
                <td>{{ row.pay }}</td>
                <td>{{ row.eqMonth }}</td>
                <td>{{ row.traffic }}</td>
                <td>{{ row.perGb }}</td>
                <td>{{ row.note }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Screen 6: Compatibility Lookup -->
    <section class="hj-section">
      <div class="hj-container">
        <div class="hj-sec-head">
          <div>
            <span class="hj-sec-num">06｜订阅兼容性查询</span>
            <h2>平台 × 客户端 × 机场订阅关系即时核查</h2>
          </div>
          <a href="/clients/" class="hj-more">查看 28 款客户端与六大平台 →</a>
        </div>
        <CompatibilityMatrix />
      </div>
    </section>

    <!-- Screen 7 & 8: Deep Research + Tech Wiki & Troubleshooting -->
    <section class="hj-section hj-section-tint">
      <div class="hj-container">
        <div class="hj-dual-grid">
          <div>
            <span class="hj-sec-num">07｜原创深度研究</span>
            <h2 class="hj-sub-h2">订阅生命周期与消费决策专栏</h2>
            <ul class="hj-link-cards">
              <li>
                <a href="/subscriptions/clash-guide/">
                  <strong>Clash订阅推荐与消费指南（S级旗舰）</strong>
                  <span>厘清软件、内核、订阅地址与机场服务四层概念，避免买错不可用套餐。</span>
                </a>
              </li>
              <li>
                <a href="/subscriptions/billing-cycles/">
                  <strong>月付、季付与年付套餐完整研究</strong>
                  <span>拆解折合月价陷阱、长周期预付风险与回本周期计算方法。</span>
                </a>
              </li>
              <li>
                <a href="/subscriptions/one-time-traffic/">
                  <strong>不限时与一次性流量套餐消费研究</strong>
                  <span>区分总量包与月重置套餐，附 247GB 等一次性包消耗周期算法。</span>
                </a>
              </li>
              <li>
                <a href="/subscriptions/renewal-and-migration/">
                  <strong>续费评估、多设备限制与替代迁移</strong>
                  <span>判断是否值得继续续费，以及自研客户端向通用订阅迁移核查清单。</span>
                </a>
              </li>
            </ul>
          </div>

          <div>
            <span class="hj-sec-num">08｜技术百科与故障知识</span>
            <h2 class="hj-sub-h2">网络原理、协议与常见问题排查</h2>
            <ul class="hj-link-cards">
              <li>
                <a href="/knowledge/cores-and-protocols/">
                  <strong>内核、代理协议与订阅格式解析</strong>
                  <span>Mihomo、Xray、sing-box 与 VLESS / Trojan / Shadowsocks / Hysteria 2。</span>
                </a>
              </li>
              <li>
                <a href="/knowledge/routes-and-iplc/">
                  <strong>IEPL、IPLC、BGP 与中转线路区别</strong>
                  <span>区分宣传术语与真实网络拓扑，理解晚高峰波动根因。</span>
                </a>
              </li>
              <li>
                <a href="/guides/subscription-failures/">
                  <strong>订阅导入失败与更新超时排查</strong>
                  <span>解决配置格式不兼容、代理环回阻断与节点列表空白问题。</span>
                </a>
              </li>
              <li>
                <a href="/guides/network-and-dns/">
                  <strong>节点超时、DNS 异常与 TUN 冲突诊断</strong>
                  <span>排查系统时间、fake-ip 污染与多软件网卡接管冲突。</span>
                </a>
              </li>
            </ul>
          </div>
        </div>

        <NetworkPathDiagram />
      </div>
    </section>

    <!-- Screen 9 & 10: Evidence/Updates + AI/Resources -->
    <section class="hj-section">
      <div class="hj-container">
        <div class="hj-dual-grid">
          <div class="hj-panel-card">
            <span class="hj-sec-num">09｜事实证据与价格更新</span>
            <h2 class="hj-sub-h2">24 张实测与解锁原图存档及风险警示</h2>
            <p class="hj-panel-p">
              本站严格区分实测截图（2026-08-11 批次 16 图 + 补充 3 图 + 光速云 5 张解锁测速图）、品牌官方声明与历史档案（宇宙云、灵动云、浪网、边缘节点）。
            </p>
            <div class="hj-panel-links">
              <a href="/intelligence/evidence/" class="j-btn j-btn-primary">浏览 24 张原始证据图库</a>
              <a href="/intelligence/" class="j-btn j-btn-outline">历史档案与风险情报</a>
              <a href="/changelog/" class="j-btn j-btn-outline">更新与勘误日志</a>
            </div>
          </div>

          <div class="hj-panel-card">
            <span class="hj-sec-num">10｜AI、流媒体与扩展知识库</span>
            <h2 class="hj-sub-h2">45 款 AI 工具 · 48 项免费资源 · AI 短剧专题</h2>
            <p class="hj-panel-p">
              独立整理 AI 对话/编程/音视频工具的地区与账号前置条件、合法免费资源商用许可边界，以及 AI 短剧与漫剧 9 步工作流及制作成本计算器。
            </p>
            <div class="hj-panel-links">
              <a href="/ai/" class="j-btn j-btn-primary">45款AI工具库</a>
              <a href="/resources/" class="j-btn j-btn-outline">48项免费资源</a>
              <a href="/ai/short-drama/" class="j-btn j-btn-outline">AI短剧制作专题</a>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.hj-page {
  background: var(--journal-bg);
}
.hj-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 24px;
}
.hj-masthead {
  background: #FFFFFF;
  border-bottom: 2px solid var(--journal-brand);
  padding: 34px 0 38px;
}
.hj-mast-grid {
  display: grid;
  grid-template-columns: 1.55fr 1fr;
  gap: 28px;
  align-items: start;
}
@media (max-width: 960px) {
  .hj-mast-grid {
    grid-template-columns: 1fr;
  }
}
.hj-kicker {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}
.hj-domain {
  font-family: var(--vp-font-family-mono);
  font-size: 0.85rem;
  color: var(--journal-muted);
}
.hj-issue {
  font-size: 0.82rem;
  color: var(--journal-muted);
}
.hj-h1 {
  font-size: 2.15rem;
  line-height: 1.25;
  color: var(--journal-brand);
  margin: 0 0 14px;
  font-weight: 800;
  letter-spacing: -0.02em;
}
@media (max-width: 640px) {
  .hj-h1 {
    font-size: 1.65rem;
  }
}
.hj-lead {
  font-size: 1rem;
  line-height: 1.65;
  color: var(--journal-ink);
  margin: 0 0 20px;
}
.hj-search-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.hj-search-bar input {
  flex: 1;
  min-width: 220px;
  padding: 9px 14px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
  font-size: 0.92rem;
}
.hj-mast-stats {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-top: 3px solid var(--journal-accent);
  border-radius: 6px;
  padding: 18px;
}
.hj-stat-title {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--journal-brand);
  margin-bottom: 12px;
}
.hj-stat-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}
.hj-stat-cell {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  border-radius: 4px;
  padding: 10px 12px;
}
.hj-stat-cell strong {
  display: block;
  font-size: 1.25rem;
  color: var(--journal-brand);
}
.hj-stat-cell span {
  font-size: 0.76rem;
  color: var(--journal-muted);
}
.hj-stat-foot {
  margin: 12px 0 0;
  font-size: 0.78rem;
  color: var(--journal-muted);
  line-height: 1.5;
}

.hj-section {
  padding: 36px 0;
  border-bottom: 1px solid var(--journal-border);
}
.hj-section-tint {
  background: #FFFFFF;
}
.hj-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 12px;
  margin-bottom: 18px;
}
.hj-sec-num {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--journal-accent);
  letter-spacing: 0.04em;
  margin-bottom: 4px;
}
.hj-sec-head h2,
.hj-sub-h2 {
  margin: 0;
  font-size: 1.45rem;
  color: var(--journal-ink);
  font-weight: 700;
}
.hj-more {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--journal-brand);
  text-decoration: none;
}
.hj-more:hover {
  text-decoration: underline;
}

.hj-console {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 18px;
}
.hj-console-controls {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 14px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--journal-border);
  align-items: end;
}
.hj-console-controls label {
  display: flex;
  flex-direction: column;
  gap: 5px;
  font-size: 0.82rem;
  font-weight: 600;
}
.hj-console-controls label.hj-check-inline {
  flex-direction: row;
  align-items: center;
  gap: 6px;
  padding-bottom: 6px;
}
.hj-console-controls input,
.hj-console-controls select {
  padding: 7px 10px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.hj-match-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 12px;
  margin-top: 16px;
}
.hj-match-card {
  border: 1px solid var(--journal-border);
  background: var(--journal-surface-alt);
  border-radius: 5px;
  padding: 12px;
}
.hj-match-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}
.hj-match-brand {
  font-weight: 700;
  color: var(--journal-brand);
  text-decoration: none;
}
.hj-match-name {
  font-size: 0.88rem;
  color: var(--journal-ink);
  margin-bottom: 6px;
}
.hj-match-price {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--journal-ok);
}
.hj-match-price span {
  font-size: 0.8rem;
  font-weight: 400;
  color: var(--journal-muted);
}
.hj-console-note {
  margin: 12px 0 0;
  font-size: 0.8rem;
  color: var(--journal-muted);
}

.hj-gsy-box {
  display: grid;
  grid-template-columns: 1.1fr 1.4fr;
  gap: 22px;
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-left: 4px solid var(--journal-accent);
  border-radius: 6px;
  padding: 20px;
}
@media (max-width: 920px) {
  .hj-gsy-box {
    grid-template-columns: 1fr;
  }
}
.hj-gsy-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 10px;
}
.hj-gsy-summary p {
  font-size: 0.9rem;
  line-height: 1.6;
  margin: 8px 0;
}
.hj-gsy-caveat {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  padding: 10px 12px;
  border-radius: 4px;
  font-size: 0.83rem !important;
}
.hj-gsy-cta {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 14px;
}
.hj-gsy-cards {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}
@media (max-width: 560px) {
  .hj-gsy-cards {
    grid-template-columns: 1fr;
  }
}
.hj-gsy-card {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
}
.hj-gsy-card-top {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 6px;
}
.hj-gsy-price {
  font-size: 1.35rem;
  font-weight: 800;
  color: var(--journal-brand);
}
.hj-gsy-price small {
  font-size: 0.82rem;
  font-weight: 400;
  color: var(--journal-muted);
}
.hj-gsy-traffic {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--journal-ok);
  margin: 4px 0;
}
.hj-gsy-meta {
  font-size: 0.78rem;
  color: var(--journal-muted);
  line-height: 1.45;
}

.hj-brand-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(235px, 1fr));
  gap: 12px;
}
.hj-brand-card {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.hj-brand-top {
  display: flex;
  align-items: center;
  gap: 6px;
}
.hj-brand-idx {
  font-size: 0.78rem;
  color: var(--journal-muted);
}
.hj-brand-name {
  font-weight: 700;
  color: var(--journal-brand);
  text-decoration: none;
  margin-right: auto;
}
.hj-brand-name:hover {
  text-decoration: underline;
}
.hj-brand-desc {
  margin: 0;
  font-size: 0.82rem;
  color: var(--journal-muted);
  line-height: 1.5;
}
.hj-brand-foot {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  padding-top: 8px;
  border-top: 1px dashed var(--journal-border);
}
.hj-brand-foot a {
  font-weight: 600;
  color: var(--journal-brand);
  text-decoration: none;
}
.hj-toggle-row {
  margin-top: 18px;
  text-align: center;
}

.hj-table-wrap {
  overflow-x: auto;
}
.hj-table {
  width: 100%;
  border-collapse: collapse;
  background: #FFFFFF;
  font-size: 0.88rem;
}
.hj-table th,
.hj-table td {
  border: 1px solid var(--journal-border);
  padding: 9px 12px;
  text-align: left;
}
.hj-table th {
  background: var(--journal-surface-alt);
  color: var(--journal-brand);
}

.hj-dual-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
  margin-bottom: 22px;
}
@media (max-width: 860px) {
  .hj-dual-grid {
    grid-template-columns: 1fr;
  }
}
.hj-link-cards {
  list-style: none;
  padding: 0;
  margin: 14px 0 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.hj-link-cards a {
  display: block;
  padding: 12px 14px;
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  text-decoration: none;
}
.hj-link-cards a:hover {
  border-color: var(--journal-brand);
}
.hj-link-cards strong {
  display: block;
  color: var(--journal-brand);
  font-size: 0.96rem;
  margin-bottom: 3px;
}
.hj-link-cards span {
  display: block;
  color: var(--journal-muted);
  font-size: 0.83rem;
}
.hj-panel-card {
  background: #FFFFFF;
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 20px;
}
.hj-panel-p {
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--journal-muted);
  margin: 10px 0 16px;
}
.hj-panel-links {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.hj-empty {
  padding: 16px;
  text-align: center;
  color: var(--journal-muted);
}
</style>
