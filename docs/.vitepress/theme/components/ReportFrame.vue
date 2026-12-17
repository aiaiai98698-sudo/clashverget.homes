<script setup lang="ts">
defineProps<{
  title: string
  brandName?: string
  dataStatusLabel: string
  statusTone?: 'ok' | 'accent' | 'warn' | 'brand' | 'neutral'
  observedAt?: string
  sourceLabel?: string
  limitations?: string[]
}>()
</script>

<template>
  <section class="obs-frame" aria-label="数据研究报告面板">
    <header class="obs-header">
      <div>
        <div class="obs-meta-row">
          <span v-if="brandName" class="obs-brand-tag">{{ brandName }}</span>
          <span :class="['obs-status-tag', `tone-${statusTone || 'neutral'}`]">
            {{ dataStatusLabel }}
          </span>
          <span v-if="observedAt" class="obs-date tabular-nums">资料日期：{{ observedAt }}</span>
        </div>
        <h3 class="obs-title">{{ title }}</h3>
      </div>
      <div class="obs-watermark">clash订阅台 · clashverget.homes</div>
    </header>

    <div class="obs-body">
      <slot />
    </div>

    <footer class="obs-footer">
      <div v-if="sourceLabel" class="obs-source">
        <strong>事实来源：</strong>{{ sourceLabel }}
      </div>
      <ul v-if="limitations && limitations.length" class="obs-limits">
        <li v-for="(item, idx) in limitations" :key="idx">{{ item }}</li>
      </ul>
    </footer>
  </section>
</template>

<style scoped>
.obs-frame {
  background: var(--obs-bg);
  color: var(--obs-ink);
  border: 1px solid var(--obs-border);
  border-radius: 6px;
  padding: 20px;
  margin: 20px 0;
}

.obs-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--obs-border);
  margin-bottom: 16px;
}

.obs-meta-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}

.obs-brand-tag {
  background: rgba(140, 169, 214, 0.16);
  color: var(--obs-ink);
  border: 1px solid var(--obs-border);
  padding: 2px 8px;
  border-radius: 3px;
  font-size: 0.78rem;
  font-weight: 600;
}

.obs-status-tag {
  padding: 2px 8px;
  border-radius: 3px;
  font-size: 0.78rem;
  font-weight: 600;
}

.obs-status-tag.tone-ok {
  background: rgba(84, 198, 160, 0.15);
  color: var(--obs-ok);
  border: 1px solid rgba(84, 198, 160, 0.35);
}

.obs-status-tag.tone-accent {
  background: rgba(231, 185, 107, 0.15);
  color: var(--obs-cond);
  border: 1px solid rgba(231, 185, 107, 0.35);
}

.obs-status-tag.tone-warn {
  background: rgba(240, 139, 148, 0.15);
  color: var(--obs-fail);
  border: 1px solid rgba(240, 139, 148, 0.35);
}

.obs-status-tag.tone-brand,
.obs-status-tag.tone-neutral {
  background: rgba(160, 170, 188, 0.15);
  color: var(--obs-muted);
  border: 1px solid var(--obs-border);
}

.obs-date {
  font-size: 0.78rem;
  color: var(--obs-muted);
}

.obs-title {
  margin: 0 !important;
  color: var(--obs-ink) !important;
  font-size: 1.08rem !important;
  line-height: 1.4;
}

.obs-watermark {
  font-size: 0.75rem;
  color: rgba(179, 192, 209, 0.45);
  font-family: var(--vp-font-family-mono);
}

.obs-body {
  background: var(--obs-panel);
  border: 1px solid var(--obs-border);
  border-radius: 4px;
  padding: 16px;
}

.obs-footer {
  margin-top: 12px;
  font-size: 0.82rem;
  color: var(--obs-muted);
  line-height: 1.55;
}

.obs-limits {
  margin: 6px 0 0;
  padding-left: 18px;
}
</style>
