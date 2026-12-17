<script setup lang="ts">
import { computed, ref } from 'vue'
import evidenceData from '../../../../data/evidence.json'

const props = defineProps<{
  brandId?: string
  showFilter?: boolean
}>()

const selectedType = ref<'all' | 'speedtest_screenshot' | 'unlock_and_speed_screenshot' | 'streaming_unlock_screenshot'>('all')

const filteredEvidence = computed(() => {
  return evidenceData.filter((item) => {
    if (props.brandId && item.brandId !== props.brandId) return false
    if (selectedType.value !== 'all' && item.type !== selectedType.value) return false
    return true
  })
})

function statusLabel(s: string) {
  if (s === 'measured') return '实测批次截图'
  if (s === 'user_supplied') return '用户提供原始截图'
  return '待核实资料'
}
</script>

<template>
  <div class="ev-wrap">
    <div v-if="showFilter" class="ev-toolbar">
      <button
        type="button"
        :class="['ev-tab', { active: selectedType === 'all' }]"
        @click="selectedType = 'all'"
      >
        全部证据 ({{ evidenceData.length }})
      </button>
      <button
        type="button"
        :class="['ev-tab', { active: selectedType === 'speedtest_screenshot' }]"
        @click="selectedType = 'speedtest_screenshot'"
      >
        节点测速截图
      </button>
      <button
        type="button"
        :class="['ev-tab', { active: selectedType === 'unlock_and_speed_screenshot' || selectedType === 'streaming_unlock_screenshot' }]"
        @click="selectedType = 'unlock_and_speed_screenshot'"
      >
        解锁与测速组合图
      </button>
    </div>

    <div v-if="filteredEvidence.length === 0" class="ev-empty">
      当前品牌暂无独立测速或解锁原图存档，相关结论仅以文字档案及待核实状态展示。
    </div>

    <div class="ev-grid">
      <figure v-for="ev in filteredEvidence" :key="ev.evidenceId" class="ev-card">
        <div class="ev-head">
          <span class="j-badge j-badge-brand">{{ ev.brandName }}</span>
          <span class="j-badge j-badge-accent">{{ statusLabel(ev.dataStatus) }}</span>
          <span class="j-badge j-badge-neutral">待发布前复核</span>
        </div>
        <div class="ev-img-box">
          <picture>
            <source v-if="ev.webpPath" :srcset="ev.webpPath" type="image/webp" />
            <img
              :src="ev.publicPath"
              :width="ev.width"
              :height="ev.height"
              loading="lazy"
              decoding="async"
              :alt="`${ev.brandName} ${ev.displayDate} 测试截图，展示节点协议、延迟或解锁快照`"
            />
          </picture>
        </div>
        <figcaption class="ev-cap">
          <p class="ev-meta tabular-nums">
            <strong>时间：</strong>{{ ev.testedAt ? ev.testedAt.replace('T', ' ').replace('+08:00', ' CST') : ev.displayDate }}
            ｜ <strong>协议：</strong>{{ ev.protocolDisplayed }}
          </p>
          <p class="ev-tool"><strong>测试环境：</strong>{{ ev.toolFamily }}</p>
          <p v-if="ev.note" class="ev-note">{{ ev.note }}</p>
          <p class="ev-warn">
            局限：仅代表截图当次测试环境下的单点快照，不代表长期稳定性、全部用户体验或无条件解锁保证。
          </p>
          <p class="ev-raw-row">
            <a :href="ev.publicPath" target="_blank" rel="noopener noreferrer" class="ev-raw-link">
              查看原始 {{ ev.publicPath.toLowerCase().endsWith('.png') ? 'PNG' : 'JPG' }} 大图 ↗
            </a>
          </p>
        </figcaption>
      </figure>
    </div>
  </div>
</template>

<style scoped>
.ev-toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}
.ev-tab {
  padding: 6px 12px;
  border: 1px solid var(--journal-border-strong);
  background: var(--journal-surface);
  color: var(--journal-ink);
  border-radius: 4px;
  font-size: 0.85rem;
  cursor: pointer;
}
.ev-tab.active {
  background: var(--journal-brand);
  color: #fff;
  border-color: var(--journal-brand);
}
.ev-empty {
  padding: 16px;
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 4px;
  color: var(--journal-muted);
  font-size: 0.9rem;
}
.ev-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 18px;
  margin: 16px 0;
}
.ev-card {
  margin: 0;
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.ev-head {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.ev-img-box {
  background: #F0EDE6;
  border: 1px solid var(--journal-border);
  border-radius: 4px;
  overflow: hidden;
}
.ev-img-box img {
  display: block;
  width: 100%;
  height: auto;
}
.ev-cap {
  font-size: 0.82rem;
  color: var(--journal-ink);
  line-height: 1.5;
}
.ev-cap p {
  margin: 4px 0;
}
.ev-warn {
  color: var(--journal-warn);
}
.ev-raw-row {
  margin-top: 6px !important;
}
.ev-raw-link {
  font-size: 0.78rem;
  color: var(--journal-brand);
  text-decoration: none;
}
.ev-raw-link:hover {
  text-decoration: underline;
}
</style>
