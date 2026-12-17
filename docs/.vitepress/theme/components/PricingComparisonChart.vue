<script setup lang="ts">
import { computed } from 'vue'
import ReportFrame from './ReportFrame.vue'

interface PriceBarItem {
  label: string
  priceCny: number
  trafficLabel: string
  billingLabel: string
  note?: string
}

const props = defineProps<{
  title: string
  brandName?: string
  items: PriceBarItem[]
  sourceLabel?: string
  observedAt?: string
}>()

const maxPrice = computed(() => {
  const vals = props.items.map((i) => i.priceCny).filter((n) => n > 0)
  return vals.length ? Math.max(...vals) : 100
})

const svgHeight = computed(() => Math.max(120, props.items.length * 40 + 24))
</script>

<template>
  <ReportFrame
    :title="title"
    :brand-name="brandName"
    data-status-label="资料套餐价格对照"
    status-tone="brand"
    :observed-at="observedAt || '2026-12-09'"
    :source-label="sourceLabel || '统一套餐数据库 data/plans.json'"
    :limitations="[
      '零基线条形图仅展示同一计费口径下的标称价格（CNY），购买前请于官方页面复核实时售价。',
      '年付折合月价不等同于支持按月支付，一次性总量不等同于每月重置。'
    ]"
  >
    <div v-if="items.length === 0" class="obs-empty">暂无符合当前口径的套餐价格记录。</div>
    <div v-else class="chart-wrap">
      <svg
        width="680"
        :height="svgHeight"
        :viewBox="`0 0 680 ${svgHeight}`"
        role="img"
        :aria-label="title"
        style="max-width: 100%; height: auto; display: block;"
      >
        <g v-for="(item, idx) in items" :key="idx" :transform="`translate(0, ${14 + idx * 40})`">
          <text x="4" y="18" fill="#F1F5F9" font-size="12" font-weight="600">
            {{ item.label }}
          </text>
          <rect x="210" y="5" width="320" height="18" rx="3" fill="#1E2B40" stroke="#334155" />
          <rect
            x="210"
            y="5"
            :width="Math.max(4, Math.round((item.priceCny / maxPrice) * 320))"
            height="18"
            rx="3"
            fill="#8CA9D6"
          />
          <text x="542" y="18" fill="#54C6A0" font-size="12" font-weight="700">
            ¥{{ item.priceCny }} · {{ item.trafficLabel }}
          </text>
        </g>
      </svg>

      <table class="obs-static-table tabular-nums">
        <thead>
          <tr>
            <th>项目</th>
            <th>付款周期</th>
            <th>实付金额 (CNY)</th>
            <th>流量口径</th>
            <th>备注</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(item, idx) in items" :key="idx">
            <td>{{ item.label }}</td>
            <td>{{ item.billingLabel }}</td>
            <td>¥{{ item.priceCny }}</td>
            <td>{{ item.trafficLabel }}</td>
            <td>{{ item.note || '—' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </ReportFrame>
</template>

<style scoped>
.chart-wrap {
  overflow-x: auto;
}
.obs-empty {
  color: var(--obs-muted);
  font-size: 0.9rem;
}
.obs-static-table {
  width: 100%;
  margin-top: 14px;
  border-collapse: collapse;
  font-size: 0.85rem;
  color: var(--obs-ink);
}
.obs-static-table th,
.obs-static-table td {
  border: 1px solid var(--obs-border);
  padding: 6px 10px;
  text-align: left;
  background: var(--obs-panel-2);
}
.obs-static-table th {
  color: var(--obs-muted);
  background: var(--obs-bg);
}
</style>
