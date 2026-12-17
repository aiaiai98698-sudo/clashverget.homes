<script setup lang="ts">
import { computed, ref } from 'vue'
import freeData from '../../../../data/free-resources.json'

const props = defineProps<{
  categorySlug?: string
}>()

const query = ref('')
const activeCat = ref(props.categorySlug || 'all')

const categories = [
  { slug: 'network', name: '免费网络资源与检测' },
  { slug: 'seo', name: '免费SEO与网站检测' },
  { slug: 'dev', name: '免费建站与开发资源' },
  { slug: 'design', name: '免费设计素材与字体' },
  { slug: 'office', name: '免费在线与办公工具' },
  { slug: 'opensource', name: '免费开源桌面软件' },
  { slug: 'learning', name: '免费学习、文档与电子书' },
  { slug: 'ai', name: '免费AI资源入口' }
]

const filtered = computed(() => {
  const q = query.value.trim().toLowerCase()
  return freeData.filter((r) => {
    if (activeCat.value !== 'all' && r.categorySlug !== activeCat.value) return false
    if (q) {
      const hay = `${r.name} ${r.provider} ${r.category} ${r.answerFirst} ${r.limitations}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <section class="fr-wrap" aria-label="免费资源筛选">
    <div class="fr-bar">
      <input v-model="query" type="search" placeholder="检索免费资源、开源软件或许可条件..." aria-label="检索免费资源" />
      <select v-if="!categorySlug" v-model="activeCat" aria-label="按分类筛选免费资源">
        <option value="all">全部 48 项资源</option>
        <option v-for="c in categories" :key="c.slug" :value="c.slug">{{ c.name }}</option>
      </select>
    </div>

    <div class="fr-grid">
      <article v-for="r in filtered" :key="r.resourceId" :id="r.resourceId" class="fr-card">
        <div class="fr-head">
          <strong>{{ r.name }}</strong>
          <span class="j-badge j-badge-ok">{{ r.freeType }}</span>
        </div>
        <div class="fr-meta">{{ r.provider }} · {{ r.platforms }}</div>
        <p class="fr-desc">{{ r.answerFirst }}</p>
        <p class="fr-lim"><strong>条件限制：</strong>{{ r.limitations }}</p>
        <div class="fr-foot">
          <a v-if="r.officialUrl" :href="r.officialUrl" target="_blank" rel="noopener noreferrer">官方入口 →</a>
          <span>{{ r.resourceCode }}</span>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.fr-wrap { margin: 16px 0; }
.fr-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}
.fr-bar input {
  flex: 1;
  min-width: 220px;
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.fr-bar select {
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.fr-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(275px, 1fr));
  gap: 12px;
}
.fr-card {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 7px;
}
.fr-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.fr-meta {
  font-size: 0.78rem;
  color: var(--journal-muted);
}
.fr-desc,
.fr-lim {
  margin: 0;
  font-size: 0.84rem;
  line-height: 1.5;
}
.fr-lim {
  color: var(--journal-warn);
}
.fr-foot {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  color: var(--journal-muted);
  padding-top: 8px;
  border-top: 1px dashed var(--journal-border);
}
</style>
