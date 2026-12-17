<script setup lang="ts">
import { computed, ref } from 'vue'
import brandsData from '../../../../data/brands.json'
import siteConfig from '../../../../data/site-config.json'

const query = ref('')
const tierFilter = ref<'all' | 'featured' | 'cataloged' | 'historical'>('all')
const clashOnly = ref(false)
const evidenceOnly = ref(false)
const sortBy = ref<'commercial' | 'price_asc' | 'plans_desc'>('commercial')

const filteredBrands = computed(() => {
  const q = query.value.trim().toLowerCase()
  const list = brandsData.filter((b) => {
    if (q) {
      const hay = `${b.name} ${b.brandId} ${b.basicData || ''} ${b.protocols.join(' ')} ${b.routeTypes.join(' ')}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    if (tierFilter.value === 'featured' && b.displayOrder > 15) return false
    if (tierFilter.value === 'cataloged' && (b.displayOrder <= 15 || b.operationalStatus === 'historical')) return false
    if (tierFilter.value === 'historical' && b.operationalStatus !== 'historical') return false
    if (clashOnly.value && b.supportsClash !== true && b.supportsClash !== 'conditional') return false
    if (evidenceOnly.value && !b.hasSpeedtestImage) return false
    return true
  })

  if (sortBy.value === 'commercial') {
    return list.sort((a, b) => a.displayOrder - b.displayOrder)
  }
  if (sortBy.value === 'price_asc') {
    return list.sort((a, b) => {
      const pa = a.minMonthlyCny ?? 99999
      const pb = b.minMonthlyCny ?? 99999
      return pa - pb || a.displayOrder - b.displayOrder
    })
  }
  return list.sort((a, b) => b.planCount - a.planCount || a.displayOrder - b.displayOrder)
})

function clashText(v: unknown) {
  if (v === true) return '支持通用订阅'
  if (v === 'conditional') return '限指定套餐'
  if (v === false) return '仅专属客户端'
  return '待核验'
}
</script>

<template>
  <section class="bc-wrap" aria-label="机场品牌数据库筛选控制台">
    <div class="bc-controls">
      <label class="bc-field">
        <span>关键词检索</span>
        <input v-model="query" type="search" placeholder="输入品牌名、VLESS、IEPL、年付..." />
      </label>

      <label class="bc-field">
        <span>收录分组</span>
        <select v-model="tierFilter">
          <option value="all">全部 34 家品牌</option>
          <option value="featured">商业重点展示（01–15）</option>
          <option value="cataloged">其他收录品牌（16–30）</option>
          <option value="historical">历史归档品牌（4家）</option>
        </select>
      </label>

      <label class="bc-field">
        <span>主动排序方式</span>
        <select v-model="sortBy">
          <option value="commercial">按商业展示序（默认）</option>
          <option value="price_asc">按已知月付起价升序</option>
          <option value="plans_desc">按收录套餐行数量降序</option>
        </select>
      </label>

      <div class="bc-checks">
        <label><input v-model="clashOnly" type="checkbox" /> 仅看资料支持 Clash</label>
        <label><input v-model="evidenceOnly" type="checkbox" /> 仅看含原始测速截图</label>
      </div>
    </div>

    <div class="bc-summary tabular-nums">
      当前匹配 <strong>{{ filteredBrands.length }}</strong> / {{ brandsData.length }} 家品牌。
      说明：默认顺序为本站商业展示顺序，不等同于独立性能排名；缺失字段以"待核验"显示，不补零。
    </div>

    <div v-if="filteredBrands.length === 0" class="bc-empty">
      没有符合当前筛选条件的品牌记录，请放宽条件或清空搜索词。
    </div>

    <div v-else class="bc-grid">
      <article v-for="b in filteredBrands" :key="b.brandId" class="bc-card">
        <div class="bc-card-head">
          <div>
            <span class="bc-order tabular-nums">#{{ String(b.displayOrder).padStart(2, '0') }}</span>
            <a :href="b.canonicalUrl" class="bc-name">{{ b.name }}</a>
          </div>
          <span :class="['j-badge', b.operationalStatus === 'historical' ? 'j-badge-warn' : b.displayOrder === 1 ? 'j-badge-accent' : 'j-badge-brand']">
            {{ b.operationalStatus === 'historical' ? '历史档案' : b.displayOrder === 1 ? '第一主推' : b.displayOrder <= 15 ? '重点推荐' : '收录档案' }}
          </span>
        </div>

        <p class="bc-basic">{{ b.basicData || b.plansSummary }}</p>

        <div class="bc-tags">
          <span class="j-badge j-badge-neutral">{{ clashText(b.supportsClash) }}</span>
          <span v-if="b.routeTypes.length" class="j-badge j-badge-neutral">{{ b.routeTypes.slice(0, 2).join(' / ') }}</span>
          <span v-if="b.hasSpeedtestImage" class="j-badge j-badge-ok">有测速图</span>
          <span v-if="b.coupons.length" class="j-badge j-badge-accent">优惠码: {{ b.coupons[0] }}</span>
        </div>

        <div class="bc-actions">
          <a :href="b.canonicalUrl" class="j-btn j-btn-outline">查看档案与套餐</a>
          <a
            v-if="b.primaryAffiliateUrl"
            :href="b.primaryAffiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="j-btn j-btn-primary"
          >
            注册入口
          </a>
        </div>
        <p v-if="b.primaryAffiliateUrl" class="j-disclosure">{{ siteConfig.disclosureText }}</p>
      </article>
    </div>
  </section>
</template>

<style scoped>
.bc-wrap {
  margin: 18px 0;
}
.bc-controls {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 12px;
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 14px;
  align-items: end;
}
.bc-field {
  display: flex;
  flex-direction: column;
  gap: 5px;
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--journal-ink);
}
.bc-field input,
.bc-field select {
  padding: 7px 10px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface);
  color: var(--journal-ink);
  font-size: 0.88rem;
}
.bc-checks {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 0.84rem;
}
.bc-checks label {
  display: flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
}
.bc-summary {
  margin: 12px 0;
  font-size: 0.85rem;
  color: var(--journal-muted);
}
.bc-empty {
  padding: 20px;
  border: 1px dashed var(--journal-border-strong);
  border-radius: 6px;
  text-align: center;
  color: var(--journal-muted);
}
.bc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 14px;
}
.bc-card {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.bc-card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.bc-order {
  font-size: 0.8rem;
  color: var(--journal-muted);
  margin-right: 6px;
}
.bc-name {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--journal-brand);
  text-decoration: none;
}
.bc-name:hover {
  text-decoration: underline;
}
.bc-basic {
  margin: 0;
  font-size: 0.85rem;
  color: var(--journal-ink);
  line-height: 1.5;
}
.bc-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.bc-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: auto;
}
</style>
