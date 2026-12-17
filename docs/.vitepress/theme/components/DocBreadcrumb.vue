<script setup lang="ts">
import { useData } from 'vitepress'
import { computed } from 'vue'

const { frontmatter, page } = useData()

const crumbs = computed(() => {
  if (Array.isArray(frontmatter.value?.breadcrumbs) && frontmatter.value.breadcrumbs.length) {
    return frontmatter.value.breadcrumbs as Array<{ name: string; url: string }>
  }
  return null
})

const isHome = computed(() => page.value.relativePath === 'index.md')
</script>

<template>
  <nav v-if="!isHome && crumbs" class="j-breadcrumb" aria-label="面包屑导航" data-pagefind-ignore>
    <template v-for="(c, idx) in crumbs" :key="c.url">
      <a v-if="idx < crumbs.length - 1" :href="c.url">{{ c.name }}</a>
      <span v-else aria-current="page">{{ c.name }}</span>
      <span v-if="idx < crumbs.length - 1" aria-hidden="true">/</span>
    </template>
  </nav>
</template>
