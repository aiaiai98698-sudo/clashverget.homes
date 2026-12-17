<script setup lang="ts">
import { computed, ref } from 'vue'
import plansData from '../../../../data/plans.json'
import brandsData from '../../../../data/brands.json'
import { calculatePlanMetrics } from '../../../../src/lib/subscriptionMath'

const cycleFilter = ref<string>('all')
const maxPrice = ref<number>(1000)
const minTraffic = ref<number>(0)
const includeHistorical = ref(false)
const clashOnly = ref(false)
const sortKey = ref<'default' | 'price_asc' | 'unit_asc'>('default')

const brandMap = computed(() => {
  const m = new Map<string, (typeof brandsData)[number]>()
  for (const b of brandsData) m.set(b.brandId, b)
  return m
})

const filteredPlans = computed(() => {
  const rows = plansData
    .map((p) => {
      const b = brandMap.value.get(p.brandId)
      const metrics = calculatePlanMetrics({
        priceCny: p.priceCny,
        trafficGb: p.trafficGb,
        billingCycle: p.billingCycle as 'monthly',
        resetCycle: p.resetCycle
      })
      return { ...p, brand: b, ...metrics }
    })
    .filter((row) => {
      if (!includeHistorical.value && row.saleStatus === 'historical') return false
      if (cycleFilter.value !== 'all' && row.billingCycle !== cycleFilter.value) return false
      if (row.priceCny !== null && row.priceCny > maxPrice.value) return false
      if (minTraffic.value > 0 && (row.trafficGb === null || row.trafficGb < minTraffic.value)) return false
      if (clashOnly.value && row.brand?.supportsClash !== true && row.brand?.supportsClash !== 'conditional') {
        return false
      }
      return true
    })

  if (sortKey.value === 'price_asc') {
    return rows.sort((a, b) => (a.priceCny ?? 999999) - (b.priceCny ?? 999999))
  }
  if (sortKey.value === 'unit_asc') {
    return rows.sort((a, b) => (a.nominalCostPerGb ?? 999) - (b.nominalCostPerGb ?? 999))
  }
  return rows.sort((a, b) => (a.brand?.displayOrder ?? 99) - (b.brand?.displayOrder ?? 99))
})
</script>

<template>
  <section class="pe-wrap" aria-label="套餐价格数据库筛选">
    <div class="pe-controls">
      <label class="pe-field">
        <span>付款周期</span>
        <select v-model="cycleFilter">
          <option value="all">全部周期</option>
          <option value="monthly">月付</option>
          <option value="quarterly">季付</option>
          <option value="semiannual">半年付</option>
          <option value="annual">年付</option>
          <option value="one_time">一次性 / 不限时</option>
        </select>
      </label>

      <label class="pe-field">
        <span>实付上限 (¥{{ maxPrice }})</span>
        <input v-model.number="maxPrice" type="range" min="10" max="2500" step="10" />
      </label>

      <label class="pe-field">
        <span>最低流量要求 (GB)</span>
        <input v-model.number="minTraffic" type="number" min="0" step="10" />
      </label>

      <label class="pe-field">
        <span>排序口径</span>
        <select v-model="sortKey">
          <option value="default">按品牌展示序</option>
          <option value="price_asc">按实付金额升序</option>
          <option value="unit_asc">按名义每GB升序</option>
        </select>
      </label>

      <div class="pe-checks">
        <label><input v-model="clashOnly" type="checkbox" /> 仅看支持 Clash 品牌</label>
        <label><input v-model="includeHistorical" type="checkbox" /> 含历史档案记录</label>
      </div>
    </div>

    <p class="pe-note tabular-nums">
      共检索到 <strong>{{ filteredPlans.length }}</strong> 条套餐记录（全库 {{ plansData.length }} 条原始表格行）。
      部分仅提供“入门折算参考价”的 12 家品牌无多档价格表，未纳入下表推算。
    </p>

    <div class="pe-table-wrap">
      <table class="pe-table tabular-nums">
        <thead>
          <tr>
            <th>品牌</th>
            <th>套餐名称</th>
            <th>付款周期</th>
            <th>实付金额</th>
            <th>折合月均</th>
            <th>流量与重置</th>
            <th>名义每GB</th>
            <th>状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in filteredPlans" :key="row.planId">
            <td><a :href="row.brand?.canonicalUrl">{{ row.brandName }}</a></td>
            <td>{{ row.name }}</td>
            <td>{{ row.billingCycleLabel }}</td>
            <td>{{ row.priceCny !== null ? `¥${row.priceCny}` : '未知' }}</td>
            <td>{{ row.equivalentMonthlyCny !== null ? `¥${row.equivalentMonthlyCny}/月` : '—' }}</td>
            <td>{{ row.trafficLabel }} · {{ row.resetCycleLabel }}</td>
            <td>{{ row.nominalCostPerGb !== null ? `¥${row.nominalCostPerGb}` : '不推算' }}</td>
            <td>
              <span :class="['j-badge', row.saleStatus === 'historical' ? 'j-badge-warn' : row.saleStatus === 'unverified_in_latest_brief' ? 'j-badge-accent' : 'j-badge-neutral']">
                {{
                  row.saleStatus === 'historical'
                    ? '历史档案'
                    : row.saleStatus === 'unverified_in_latest_brief'
                      ? '专项未列待核'
                      : row.saleStatus === 'limited_promo'
                        ? '限量/节日档'
                        : '资料收录'
                }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.pe-wrap {
  margin: 18px 0;
}
.pe-controls {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 12px;
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 14px;
  align-items: end;
}
.pe-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 0.82rem;
  font-weight: 600;
}
.pe-field input,
.pe-field select {
  padding: 6px 8px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface);
}
.pe-checks {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 0.83rem;
}
.pe-note {
  margin: 12px 0;
  font-size: 0.85rem;
  color: var(--journal-muted);
}
.pe-table-wrap {
  overflow-x: auto;
}
.pe-table {
  width: 100%;
  background: var(--journal-surface);
}
</style>
