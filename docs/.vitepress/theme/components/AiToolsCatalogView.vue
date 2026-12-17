<script setup lang="ts">
import { computed, ref } from 'vue'
import aiToolsData from '../../../../data/ai-tools.json'

const query = ref('')
const cat = ref('all')

const categories = computed(() => {
  const s = new Set<string>()
  for (const t of aiToolsData) if (t.category) s.add(t.category)
  return Array.from(s)
})

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return aiToolsData.filter((t) => {
    if (cat.value !== 'all' && t.category !== cat.value) return false
    if (q) {
      const hay = `${t.name} ${t.provider} ${t.category} ${t.answerFirst} ${t.limitations}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <section class="ai-wrap" aria-label="AI工具知识库筛选">
    <div class="ai-bar">
      <input v-model="query" type="search" placeholder="搜索AI工具、提供方或使用限制..." aria-label="搜索AI工具" />
      <select v-model="cat" aria-label="按分类筛选AI工具">
        <option value="all">全部分类 ({{ aiToolsData.length }}款)</option>
        <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
      </select>
    </div>

    <div class="ai-grid">
      <article v-for="t in filtered" :key="t.entityId" :id="t.entityId" class="ai-card">
        <div class="ai-top">
          <strong>{{ t.name }}</strong>
          <span class="j-badge j-badge-brand">{{ t.category }}</span>
        </div>
        <div class="ai-prov">提供方：{{ t.provider }} · <span class="j-badge j-badge-neutral">官方资料已查</span></div>
        <p class="ai-desc">{{ t.answerFirst }}</p>
        <p class="ai-lim"><strong>限制提示：</strong>{{ t.limitations }}</p>
        <div class="ai-foot">
          <a v-if="t.officialUrl" :href="t.officialUrl" target="_blank" rel="noopener noreferrer">官方入口 →</a>
          <span class="tabular-nums">核对：{{ t.checkedAt }}</span>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.ai-wrap { margin: 16px 0; }
.ai-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}
.ai-bar input {
  flex: 1;
  min-width: 220px;
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.ai-bar select {
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.ai-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 12px;
}
.ai-card {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.ai-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.ai-prov {
  font-size: 0.8rem;
  color: var(--journal-muted);
}
.ai-desc,
.ai-lim {
  margin: 0;
  font-size: 0.84rem;
  line-height: 1.5;
}
.ai-lim {
  color: var(--journal-warn);
}
.ai-foot {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  color: var(--journal-muted);
  padding-top: 8px;
  border-top: 1px dashed var(--journal-border);
}
</style>
