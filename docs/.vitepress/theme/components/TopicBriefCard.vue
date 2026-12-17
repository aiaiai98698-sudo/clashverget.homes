<script setup lang="ts">
interface AnchorItem {
  label: string
  href: string
}

defineProps<{
  kicker?: string
  summary: string
  audience: string
  boundary: string
  anchors?: AnchorItem[]
}>()
</script>

<template>
  <section class="tb-card" aria-label="本页核心结论速览">
    <div class="tb-head">
      <span class="j-badge j-badge-brand">{{ kicker || '核心结论速览' }}</span>
      <span class="tb-meta">Answer-First 研究摘要</span>
    </div>
    <p class="tb-summary">{{ summary }}</p>
    <div class="tb-cols">
      <div class="tb-cell">
        <strong>适用读者：</strong>{{ audience }}
      </div>
      <div class="tb-cell">
        <strong>事实边界：</strong>{{ boundary }}
      </div>
    </div>
    <nav v-if="anchors && anchors.length" class="tb-anchors" aria-label="场景快速跳转" data-pagefind-ignore>
      <span class="tb-anchor-label">快速跳转：</span>
      <a v-for="a in anchors" :key="a.href" :href="a.href" class="tb-anchor-link">{{ a.label }}</a>
    </nav>
  </section>
</template>

<style scoped>
.tb-card {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-left: 4px solid var(--journal-accent);
  border-radius: 6px;
  padding: 18px 20px;
  margin: 14px 0 24px;
}
.tb-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 10px;
  margin-bottom: 10px;
}
.tb-head :deep(.j-badge) {
  white-space: normal;
  word-break: break-word;
  line-height: 1.45;
  max-width: 100%;
}
.tb-meta {
  font-size: 0.78rem;
  color: var(--journal-muted);
  white-space: nowrap;
  flex-shrink: 0;
}
.tb-summary {
  margin: 0 0 12px;
  font-size: 0.98rem;
  line-height: 1.72;
  font-weight: 600;
  color: var(--journal-ink);
}
.tb-cols {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 10px 16px;
  font-size: 0.85rem;
  line-height: 1.62;
  color: var(--journal-muted);
  padding-top: 12px;
  border-top: 1px dashed var(--journal-border);
}
.tb-anchors {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid var(--journal-border);
}
.tb-anchor-label {
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--journal-brand);
}
.tb-anchor-link {
  font-size: 0.82rem;
  line-height: 1.35;
  padding: 4px 10px;
  background: #FFFFFF;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  color: var(--journal-brand);
  text-decoration: none !important;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}
.tb-anchor-link:hover {
  border-color: var(--journal-brand);
  background: var(--journal-brand-soft);
}
@media (max-width: 540px) {
  .tb-card {
    padding: 14px 14px;
  }
  .tb-cols {
    grid-template-columns: 1fr;
  }
}
</style>
