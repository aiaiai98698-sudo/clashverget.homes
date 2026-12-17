<script setup lang="ts">
import { computed } from 'vue'
import brandsData from '../../../../data/brands.json'
import plansData from '../../../../data/plans.json'
import siteConfig from '../../../../data/site-config.json'
import { calculatePlanMetrics } from '../../../../src/lib/subscriptionMath'

const props = defineProps<{
  brandId: string
}>()

const brand = computed(() => brandsData.find((b) => b.brandId === props.brandId))

const orderedPlans = computed(() => {
  const cycleRank: Record<string, number> = {
    monthly: 1,
    quarterly: 2,
    semiannual: 3,
    annual: 4,
    biennial: 5,
    triennial: 6,
    one_time: 7,
    free: 8,
    other: 9
  }
  return plansData
    .filter((p) => p.brandId === props.brandId)
    .sort((a, b) => (cycleRank[a.billingCycle] ?? 9) - (cycleRank[b.billingCycle] ?? 9))
})

const guangsuyunFeatured = computed(() => {
  if (props.brandId !== 'guangsuyun') return []
  const b = brand.value as { specialBrief?: { featuredPlans?: Array<Record<string, unknown>> } } | undefined
  return b?.specialBrief?.featuredPlans ?? []
})

const guangsuyunUnverifiedExtra = computed(() => {
  if (props.brandId !== 'guangsuyun') return []
  return orderedPlans.value.filter((p) => p.saleStatus === 'unverified_in_latest_brief')
})

function clashLabel(v: unknown) {
  if (v === true) return '资料记载支持通用订阅'
  if (v === false) return '资料标明仅专属客户端'
  if (v === 'conditional') return '限特定套餐或条件支持'
  return '待核验（未明确写明）'
}

function statusBadge(op: string) {
  if (op === 'historical') return { text: '历史档案（状态未确认）', cls: 'j-badge-warn' }
  return { text: '资料收录（实时在售待核验）', cls: 'j-badge-brand' }
}

function formatPlanMetric(p: {
  priceCny: number | null
  trafficGb: number | null
  billingCycle: string
  resetCycle: string
}) {
  return calculatePlanMetrics({
    priceCny: p.priceCny,
    trafficGb: p.trafficGb,
    billingCycle: p.billingCycle as 'monthly',
    resetCycle: p.resetCycle
  })
}
</script>

<template>
  <section v-if="brand" class="bh-box">
    <div class="bh-top">
      <div class="bh-badges">
        <span class="j-badge j-badge-accent">
          {{ brand.displayOrder === 1 ? '第一主推品牌' : brand.displayOrder <= 15 ? `商业推荐序 #${String(brand.displayOrder).padStart(2, '0')}` : `收录档案 #${String(brand.displayOrder).padStart(2, '0')}` }}
        </span>
        <span :class="['j-badge', statusBadge(brand.operationalStatus).cls]">
          {{ statusBadge(brand.operationalStatus).text }}
        </span>
        <span v-if="brand.hasSpeedtestImage" class="j-badge j-badge-ok">含原始测速截图</span>
        <span v-else class="j-badge j-badge-neutral">暂无独立测速截图</span>
      </div>
      <div class="bh-meta tabular-nums">
        <span>档案核对日期：{{ brand.updatedAt }}</span>
        <span v-if="brand.foundedYear">｜资料记载运营年份：{{ brand.foundedYear }} 年</span>
      </div>
    </div>

    <div class="bh-grid">
      <div class="bh-fact-cell">
        <div class="bh-label">线路与协议资料</div>
        <div class="bh-val">
          {{ brand.routeTypes.length ? brand.routeTypes.join(' / ') : '线路待核验' }}
          ·
          {{ brand.protocols.length ? brand.protocols.join(' / ') : '协议未统一标注' }}
        </div>
      </div>
      <div class="bh-fact-cell">
        <div class="bh-label">Clash 兼容性状态</div>
        <div class="bh-val">{{ clashLabel(brand.supportsClash) }}</div>
      </div>
      <div class="bh-fact-cell">
        <div class="bh-label">优惠码 / 邀请码</div>
        <div class="bh-val">
          <code v-if="brand.coupons.length">{{ brand.coupons.join(' / ') }}</code>
          <span v-else>资料未提供</span>
        </div>
      </div>
      <div class="bh-fact-cell">
        <div class="bh-label">商业入口</div>
        <div class="bh-val">
          <a
            v-if="brand.primaryAffiliateUrl"
            :href="brand.primaryAffiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="j-btn j-btn-accent"
          >
            前往{{ brand.name }}注册入口
          </a>
          <p class="j-disclosure">{{ siteConfig.disclosureText }}</p>
        </div>
      </div>
    </div>

    <!-- Fixed commercial showcase for Guangsuyun (4 verified tiers from special brief) -->
    <div v-if="brandId === 'guangsuyun' && guangsuyunFeatured.length" id="pricing" class="bh-plans">
      <h3 class="bh-subhead">最新专项资料明确列出的 4 档套餐（月付 → 年付 → 一次性）</h3>
      <div class="bh-cards">
        <article v-for="(fp, idx) in guangsuyunFeatured" :key="idx" class="bh-plan-card">
          <div class="bh-plan-head">
            <span class="j-badge j-badge-brand">{{ fp.billingCycleLabel }}</span>
            <strong>{{ fp.name }}</strong>
          </div>
          <div class="bh-plan-price tabular-nums">
            ¥{{ fp.priceCny }}
            <span class="bh-plan-unit">
              /{{ fp.billingCycle === 'monthly' ? '月' : fp.billingCycle === 'annual' ? '年' : '一次性' }}
            </span>
          </div>
          <div v-if="fp.equivalentMonthlyCny" class="bh-plan-eq tabular-nums">
            折合 ¥{{ fp.equivalentMonthlyCny }}/月（按12个月折算，不可按月支付）
          </div>
          <ul class="bh-plan-list">
            <li><strong>流量：</strong>{{ fp.trafficGb }}GB{{ fp.resetCycle === 'monthly' ? '/月（每月重置）' : '总流量（非每月247GB）' }}</li>
            <li><strong>线路：</strong>{{ fp.route }}</li>
            <li><strong>标称速率：</strong>{{ fp.nominalSpeed }}</li>
            <li><strong>设备与折扣：</strong>{{ fp.devices }}；{{ fp.discountPolicy }}</li>
          </ul>
        </article>
      </div>

      <div v-if="guangsuyunUnverifiedExtra.length" class="bh-extra-note">
        <strong>V2.2 综合清单另存 3 档历史/待核实记录（最新专项资料未列，购买前须核实是否在售）：</strong>
        <span v-for="(ep, i) in guangsuyunUnverifiedExtra" :key="ep.planId">
          {{ ep.name }}（¥{{ ep.priceCny }}/月 · {{ ep.trafficLabel }}）{{ i < guangsuyunUnverifiedExtra.length - 1 ? '；' : '。' }}
        </span>
      </div>
    </div>

    <!-- Fixed plan table for all other brands with tabular plans -->
    <div v-else-if="orderedPlans.length" id="pricing" class="bh-plans">
      <h3 class="bh-subhead">原始档案收录套餐明细（按月付 → 季/半年 → 年付 → 一次性固定排序）</h3>
      <table class="bh-table tabular-nums">
        <thead>
          <tr>
            <th>套餐名称</th>
            <th>付款周期</th>
            <th>实付金额</th>
            <th>折合月均</th>
            <th>流量口径</th>
            <th>名义每GB</th>
            <th>资料状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="pl in orderedPlans" :key="pl.planId">
            <td>{{ pl.name }}</td>
            <td>{{ pl.billingCycleLabel }}</td>
            <td>{{ pl.priceCny !== null ? `¥${pl.priceCny}` : '未知' }}</td>
            <td>
              {{
                formatPlanMetric(pl).equivalentMonthlyCny !== null
                  ? `¥${formatPlanMetric(pl).equivalentMonthlyCny}/月`
                  : '—'
              }}
            </td>
            <td>{{ pl.trafficLabel }}（{{ pl.resetCycleLabel }}）</td>
            <td>
              {{
                formatPlanMetric(pl).nominalCostPerGb !== null
                  ? `¥${formatPlanMetric(pl).nominalCostPerGb}/GB`
                  : '未推算'
              }}
            </td>
            <td>
              {{
                pl.saleStatus === 'historical'
                  ? '历史档案'
                  : pl.saleStatus === 'limited_promo'
                    ? '限量/活动档'
                    : '待核实在售'
              }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else id="pricing" class="bh-extra-note">
      <strong>套餐说明：</strong>原档案仅给出基础入门口径（{{ brand.basicData || '见正文' }}），未提供多档位完整表格；本站严格遵守资料原则，不反推未知年付总额。
    </div>
  </section>
</template>

<style scoped>
.bh-box {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-left: 4px solid var(--journal-brand);
  border-radius: 6px;
  padding: 18px 20px;
  margin: 16px 0 24px;
}
.bh-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--journal-border);
}
.bh-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.bh-meta {
  font-size: 0.8rem;
  color: var(--journal-muted);
}
.bh-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 14px;
  margin: 16px 0;
}
.bh-fact-cell {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 4px;
  padding: 10px 12px;
}
.bh-label {
  font-size: 0.76rem;
  color: var(--journal-muted);
  margin-bottom: 4px;
}
.bh-val {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--journal-ink);
}
.bh-subhead {
  font-size: 1rem !important;
  margin: 14px 0 10px !important;
  color: var(--journal-brand) !important;
}
.bh-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 12px;
}
.bh-plan-card {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
}
.bh-plan-head {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}
.bh-plan-price {
  font-size: 1.45rem;
  font-weight: 700;
  color: var(--journal-brand);
}
.bh-plan-unit {
  font-size: 0.85rem;
  font-weight: 400;
  color: var(--journal-muted);
}
.bh-plan-eq {
  font-size: 0.78rem;
  color: var(--journal-ok);
  margin-top: 2px;
}
.bh-plan-list {
  margin: 10px 0 0;
  padding-left: 16px;
  font-size: 0.82rem;
  color: var(--journal-ink);
  line-height: 1.55;
}
.bh-extra-note {
  margin-top: 12px;
  padding: 10px 12px;
  background: var(--journal-accent-soft);
  border: 1px solid rgba(187, 128, 71, 0.3);
  border-radius: 4px;
  font-size: 0.84rem;
  line-height: 1.6;
}
.bh-table {
  width: 100%;
  background: var(--journal-surface);
}
</style>
