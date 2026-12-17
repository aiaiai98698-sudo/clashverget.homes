<script setup lang="ts">
import { computed, ref } from 'vue'
import clientsData from '../../../../data/clients.json'
import platformsData from '../../../../data/platforms.json'

const props = defineProps<{
  platformFilter?: string
}>()

const query = ref('')
const activePlatform = ref(props.platformFilter || 'all')

const filteredClients = computed(() => {
  const q = query.value.trim().toLowerCase()
  return clientsData.filter((c) => {
    if (activePlatform.value !== 'all' && !c.platforms.includes(activePlatform.value)) {
      return false
    }
    if (q) {
      const hay = `${c.name} ${c.clientId} ${c.researchFocus} ${c.cores.join(' ')} ${c.platformsRaw}`.toLowerCase()
      if (!hay.includes(q)) return false
    }
    return true
  })
})
</script>

<template>
  <section class="cc-wrap" aria-label="代理客户端档案筛选">
    <div class="cc-bar">
      <input
        v-model="query"
        type="search"
        placeholder="检索客户端：Clash Verge Rev、Mihomo、Shadowrocket、sing-box..."
        aria-label="检索客户端"
      />
      <select v-if="!platformFilter" v-model="activePlatform" aria-label="按平台筛选">
        <option value="all">全部六大平台 ({{ clientsData.length }}款)</option>
        <option v-for="p in platformsData" :key="p.platformId" :value="p.platformId">
          {{ p.name }}
        </option>
      </select>
    </div>

    <div class="cc-grid">
      <article v-for="c in filteredClients" :key="c.clientId" class="cc-card">
        <div class="cc-head">
          <a :href="c.canonicalUrl" class="cc-name">{{ c.name }}</a>
          <span class="j-badge j-badge-neutral">内核: {{ c.cores.join(' / ') || '见官方仓库' }}</span>
        </div>
        <p class="cc-focus">{{ c.researchFocus }}</p>
        <div class="cc-plats">
          <span v-for="pl in c.platforms" :key="pl" class="j-badge j-badge-brand">{{ pl }}</span>
        </div>
        <div class="cc-links">
          <a :href="c.canonicalUrl">独立档案与问答 →</a>
          <a v-if="c.officialUrl" :href="c.officialUrl" target="_blank" rel="noopener noreferrer">官方项目入口</a>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.cc-wrap { margin: 16px 0; }
.cc-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}
.cc-bar input {
  flex: 1;
  min-width: 220px;
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.cc-bar select {
  padding: 8px 12px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.cc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 12px;
}
.cc-card {
  background: var(--journal-surface-alt);
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  padding: 14px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.cc-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
}
.cc-name {
  font-weight: 700;
  color: var(--journal-brand);
  text-decoration: none;
}
.cc-focus {
  margin: 0;
  font-size: 0.84rem;
  color: var(--journal-muted);
}
.cc-plats {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}
.cc-links {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  font-size: 0.82rem;
  padding-top: 8px;
  border-top: 1px dashed var(--journal-border);
}
</style>
