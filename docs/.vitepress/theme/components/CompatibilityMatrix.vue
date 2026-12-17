<script setup lang="ts">
import { computed, ref } from 'vue'
import clientsData from '../../../../data/clients.json'
import platformsData from '../../../../data/platforms.json'
import brandsData from '../../../../data/brands.json'

const selectedPlatform = ref<string>('windows')
const selectedClient = ref<string>('clash-verge-rev')
const selectedBrand = ref<string>('guangsuyun')

const platformClients = computed(() =>
  clientsData.filter((c) => c.platforms.includes(selectedPlatform.value))
)

const currentClient = computed(
  () => clientsData.find((c) => c.clientId === selectedClient.value) || platformClients.value[0]
)

const currentBrand = computed(() => brandsData.find((b) => b.brandId === selectedBrand.value))

const compatibilitySummary = computed(() => {
  const b = currentBrand.value
  const c = currentClient.value
  if (!b || !c) return { tone: 'neutral', title: '未选择', detail: '请选择完整组合' }

  const isClashFamily =
    c.cores.some((x) => x.includes('Mihomo') || x.includes('Clash')) ||
    c.name.toLowerCase().includes('clash') ||
    ['stash', 'shadowrocket', 'karing', 'hiddify', 'surge-ios', 'surge-mac', 'quantumult-x'].includes(c.clientId)

  if (b.supportsClash === false) {
    return {
      tone: 'warn',
      title: '资料标明不支持通用第三方订阅',
      detail: `${b.name} 资料记载仅支持自研或指定客户端（${b.clientSummary}），不建议假设可直接导入 ${c.name}。`
    }
  }
  if (b.supportsClash === 'conditional') {
    return {
      tone: 'accent',
      title: '特定套餐或条件支持',
      detail: `${b.name} 资料注明存在套餐或订阅条件限制（${b.clientSummary}）。购买前请核实当前在售套餐是否开放 ${c.name} 所需格式。`
    }
  }
  if (b.supportsClash === true && isClashFamily) {
    return {
      tone: 'ok',
      title: '资料记载支持通用订阅 / Clash 生态',
      detail: `${b.name} 资料列有第三方订阅支持（${b.clientSummary}），与 ${c.name}（内核：${c.cores.join('/') || '见档案'}）属于常见搭配；仍需以最新订阅转换与节点协议为准。`
    }
  }
  return {
    tone: 'neutral',
    title: '未明确记载 / 需购买前核验',
    detail: `${b.name} 当前资料对 ${c.name} 的具体配置格式未作逐项确认（${b.clientSummary || '资料未提供'}），不能自动判定兼容或不兼容。`
  }
})
</script>

<template>
  <section class="cm-box" aria-label="客户端与品牌兼容性查询">
    <div class="cm-grid">
      <label class="cm-field">
        <span>1. 选择操作系统平台</span>
        <select v-model="selectedPlatform">
          <option v-for="p in platformsData" :key="p.platformId" :value="p.platformId">
            {{ p.name }}
          </option>
        </select>
      </label>

      <label class="cm-field">
        <span>2. 选择代理客户端 ({{ platformClients.length }}款)</span>
        <select v-model="selectedClient">
          <option v-for="c in platformClients" :key="c.clientId" :value="c.clientId">
            {{ c.name }}
          </option>
        </select>
      </label>

      <label class="cm-field">
        <span>3. 选择订阅服务品牌 (34家)</span>
        <select v-model="selectedBrand">
          <option v-for="b in brandsData" :key="b.brandId" :value="b.brandId">
            #{{ String(b.displayOrder).padStart(2, '0') }} {{ b.name }}
          </option>
        </select>
      </label>
    </div>

    <div :class="['cm-result', `tone-${compatibilitySummary.tone}`]">
      <div class="cm-result-title">{{ compatibilitySummary.title }}</div>
      <p class="cm-result-detail">{{ compatibilitySummary.detail }}</p>
      <div v-if="currentClient && currentBrand" class="cm-links">
        <a :href="currentClient.canonicalUrl">查看 {{ currentClient.name }} 客户端档案 →</a>
        <a :href="currentBrand.canonicalUrl">查看 {{ currentBrand.name }} 品牌档案 →</a>
      </div>
    </div>
  </section>
</template>

<style scoped>
.cm-box {
  background: var(--journal-surface);
  border: 1px solid var(--journal-border);
  border-radius: 6px;
  padding: 18px;
  margin: 16px 0;
}
.cm-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 12px;
}
.cm-field {
  display: flex;
  flex-direction: column;
  gap: 5px;
  font-size: 0.84rem;
  font-weight: 600;
}
.cm-field select {
  padding: 8px 10px;
  border: 1px solid var(--journal-border-strong);
  border-radius: 4px;
  background: var(--journal-surface-alt);
}
.cm-result {
  margin-top: 14px;
  padding: 14px 16px;
  border-radius: 5px;
  border: 1px solid var(--journal-border);
}
.cm-result.tone-ok {
  background: var(--journal-ok-soft);
  border-color: rgba(53, 127, 107, 0.35);
}
.cm-result.tone-accent {
  background: var(--journal-accent-soft);
  border-color: rgba(187, 128, 71, 0.35);
}
.cm-result.tone-warn {
  background: var(--journal-warn-soft);
  border-color: rgba(183, 91, 76, 0.35);
}
.cm-result.tone-neutral {
  background: var(--journal-surface-alt);
}
.cm-result-title {
  font-weight: 700;
  font-size: 0.98rem;
  margin-bottom: 4px;
}
.cm-result-detail {
  margin: 0;
  font-size: 0.88rem;
  line-height: 1.55;
}
.cm-links {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin-top: 10px;
  font-size: 0.85rem;
  font-weight: 600;
}
</style>
