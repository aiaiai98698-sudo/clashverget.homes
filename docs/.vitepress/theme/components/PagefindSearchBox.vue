<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'

interface SearchItem {
  id: string
  url: string
  title: string
  excerpt: string
  category: string
}

const query = ref('')
const activeCategory = ref('all')
const results = ref<SearchItem[]>([])
const totalHits = ref(0)
const loading = ref(false)
const indexReady = ref(false)
const indexUnavailable = ref(false)
let pagefindApi: {
  init?: () => Promise<void>
  search: (
    q: string,
    opts?: { filters?: Record<string, string[]> }
  ) => Promise<{
    results: Array<{
      id: string
      data: () => Promise<{ url: string; meta?: { title?: string }; excerpt?: string }>
    }>
  }>
} | null = null

const categories = [
  { id: 'all', label: '全站结果' },
  { id: 'brands', label: '机场品牌' },
  { id: 'subscriptions', label: '订阅研究' },
  { id: 'clients', label: '客户端档案' },
  { id: 'knowledge', label: '技术与故障' },
  { id: 'intelligence', label: '证据与风险' },
  { id: 'resources', label: 'AI与免费资源' }
]

function inferCategory(url: string): string {
  if (url.startsWith('/brands/') || url.startsWith('/airports/') || url.startsWith('/plans/')) return 'brands'
  if (url.startsWith('/subscriptions/') || url.startsWith('/tools/')) return 'subscriptions'
  if (url.startsWith('/clients/')) return 'clients'
  if (url.startsWith('/knowledge/') || url.startsWith('/guides/')) return 'knowledge'
  if (url.startsWith('/intelligence/')) return 'intelligence'
  if (url.startsWith('/resources/') || url.startsWith('/ai/')) return 'resources'
  return 'all'
}

function catLabel(cat: string): string {
  return categories.find((c) => c.id === cat)?.label || '研究正文'
}

async function initPagefind() {
  try {
    const pfUrl = '/pagefind/pagefind.js'
    const mod = await import(/* @vite-ignore */ pfUrl)
    if (mod?.init) await mod.init()
    pagefindApi = mod
    indexReady.value = true
  } catch {
    indexUnavailable.value = true
  }
}

let timer: ReturnType<typeof setTimeout> | null = null
let searchSeq = 0

async function runSearch() {
  if (timer) {
    clearTimeout(timer)
    timer = null
  }
  const q = query.value.trim()
  if (!q) {
    results.value = []
    totalHits.value = 0
    return
  }
  const seq = ++searchSeq
  if (!pagefindApi) {
    await initPagefind()
  }
  if (!pagefindApi || seq !== searchSeq) return
  loading.value = true
  try {
    const searchOpts =
      activeCategory.value !== 'all'
        ? { filters: { category: [activeCategory.value] } }
        : undefined
    const searchRes = await pagefindApi.search(q, searchOpts)
    if (seq !== searchSeq) return
    totalHits.value = searchRes.results.length
    const slice = searchRes.results.slice(0, 30)
    const loaded = await Promise.all(
      slice.map(async (item) => {
        const d = await item.data()
        const cleanUrl = d.url.replace(/index\.html$/, '')
        return {
          id: item.id,
          url: cleanUrl,
          title: d.meta?.title || cleanUrl,
          excerpt: d.excerpt || '',
          category: inferCategory(cleanUrl)
        }
      })
    )
    if (seq === searchSeq) {
      results.value = loaded
    }
  } finally {
    if (seq === searchSeq) {
      loading.value = false
    }
  }
}

const filteredResults = computed(() => results.value)

watch(query, () => {
  if (timer) clearTimeout(timer)
  timer = setTimeout(() => {
    void runSearch()
  }, 180)
})

watch(activeCategory, () => {
  if (query.value.trim()) {
    void runSearch()
  }
})

onMounted(() => {
  const params = new URLSearchParams(window.location.search)
  const initialQ = params.get('q')
  if (initialQ) {
    query.value = initialQ
  }
  void initPagefind().then(() => {
    if (query.value) void runSearch()
  })
})
</script>

<template>
  <section class="pf-box" aria-label="全站全文搜索引擎">
    <div class="pf-input-row">
      <input
        v-model="query"
        type="search"
        class="pf-input"
        placeholder="输入中文、英文或混合关键词：光速云、Clash Verge Rev、IPLC、99元年付、OpenClash..."
        aria-label="全站关键词搜索"
        @keydown.enter="runSearch"
        @keydown.esc="query = ''"
      />
      <button type="button" class="j-btn j-btn-primary" @click="runSearch">检索</button>
    </div>

    <div class="pf-cats" role="tablist" aria-label="搜索结果分类筛选">
      <button
        v-for="c in categories"
        :key="c.id"
        type="button"
        :class="['pf-cat-btn', { active: activeCategory === c.id }]"
        @click="activeCategory = c.id"
      >
        {{ c.label }}
      </button>
    </div>

    <div v-if="indexUnavailable" class="pf-notice">
      提示：当前处于开发环境，Pagefind 全文索引在执行静态构建（<code>npm run build</code>）后生成。您可在生产构建预览中检索全站全部页面。
    </div>

    <div v-else-if="loading" class="pf-status">正在检索静态索引...</div>

    <div v-else-if="query.trim() && filteredResults.length === 0" class="pf-empty">
      未找到与“{{ query }}”匹配的{{ activeCategory === 'all' ? '全站' : catLabel(activeCategory) }}结果。请尝试缩短关键词（如仅搜品牌名、协议名或客户端名称）。
    </div>

    <div v-else-if="filteredResults.length > 0">
      <p class="pf-status tabular-nums">
        {{ activeCategory === 'all' ? '全站' : catLabel(activeCategory) }}共匹配 {{ totalHits }} 个页面（展示前 {{ filteredResults.length }} 条高相关结果）
      </p>
      <ul class="pf-list">
        <li v-for="r in filteredResults" :key="r.id" class="pf-item">
          <div class="pf-item-top">
            <span class="j-badge j-badge-brand">{{ catLabel(r.category) }}</span>
            <a :href="r.url" class="pf-item-title">{{ r.title }}</a>
          </div>
          <p class="pf-excerpt" v-html="r.excerpt" />
          <div class="pf-url">{{ r.url }}</div>
        </li>
      </ul>
    </div>

    <div v-else class="pf-hints">
      <p>热门检索词建议（点击快速填入）：</p>
      <div class="pf-hint-chips">
        <button
          v-for="term in ['光速云', 'Clash Verge Rev', '99元年付', '一次性流量', 'IPLC', 'OpenClash', 'AI短剧']"
          :key="term"
          type="button"
          class="pf-chip"
          @click="query = term"
        >
          {{ term }}
        </button>
      </div>
    </div>
  </section>
</template>

<style scoped>
.pf-box {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 20px;
  margin: 16px 0;
}
.pf-input-row {
  display: flex;
  gap: 10px;
}
.pf-input {
  flex: 1;
  padding: 10px 14px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  font-size: 0.95rem;
  background: var(--journal-surface-alt);
  color: var(--journal-ink);
}
.pf-cats {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 14px 0;
}
.pf-cat-btn {
  padding: 5px 12px;
  font-size: 0.83rem;
  border: 1px solid var(--journal-border-strong);
  background: var(--journal-surface);
  border-radius: 4px;
  cursor: pointer;
}
.pf-cat-btn.active {
  background: var(--journal-brand);
  color: #fff;
  border-color: var(--journal-brand);
}
.pf-notice,
.pf-empty,
.pf-status {
  padding: 16px;
  background: var(--journal-surface-alt);
  border: 1px dashed var(--journal-border-strong);
  border-radius: 4px;
  font-size: 0.9rem;
  color: var(--journal-muted);
}
.pf-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.pf-item {
  padding: 14px;
  border: 1px solid var(--journal-border);
  border-radius: 5px;
  background: var(--journal-surface-alt);
}
.pf-item-top {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 6px;
}
.pf-item-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--journal-brand);
  text-decoration: none;
}
.pf-item-title:hover {
  text-decoration: underline;
}
.pf-excerpt {
  margin: 4px 0;
  font-size: 0.88rem;
  line-height: 1.55;
  color: var(--journal-ink);
}
.pf-excerpt :deep(mark) {
  background: var(--journal-accent-soft);
  color: var(--journal-ink);
  padding: 0 2px;
  border-radius: 2px;
}
.pf-url {
  font-size: 0.78rem;
  color: var(--journal-muted);
  font-family: var(--vp-font-family-mono);
}
.pf-hint-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.pf-chip {
  padding: 5px 11px;
  border: 1px solid var(--journal-border-strong);
  background: var(--journal-surface-alt);
  border-radius: 4px;
  font-size: 0.84rem;
  cursor: pointer;
}
@media (max-width: 600px) {
  .pf-input-row {
    flex-direction: column;
  }
}
</style>
