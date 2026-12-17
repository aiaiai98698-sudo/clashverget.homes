<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import DocBreadcrumb from './components/DocBreadcrumb.vue'
import JournalFooter from './components/JournalFooter.vue'

const { Layout } = DefaultTheme
</script>

<template>
  <Layout>
    <template #nav-bar-title-before>
      <img
        src="/brand/logo.svg"
        width="24"
        height="24"
        alt="clash订阅台标识"
        style="margin-right: 8px; flex-shrink: 0; border-radius: 4px;"
      />
    </template>
    <template #doc-before>
      <DocBreadcrumb />
    </template>
    <template #not-found>
      <div style="max-width: 720px; margin: 48px auto; padding: 28px; background: #fff; border: 1px solid var(--journal-border); border-radius: 6px;">
        <h1 style="color: var(--journal-brand); margin-top: 0;">404｜页面未找到</h1>
        <p style="color: var(--journal-muted); line-height: 1.65;">
          您请求的页面不存在或地址已迁移。您可以通过下方入口返回研究首页或全站搜索：
        </p>
        <ul style="line-height: 1.9;">
          <li><a href="/">返回首页（数字订阅期刊）</a></li>
          <li><a href="/search/">使用全站全文检索</a></li>
          <li><a href="/airports/">查看 34 家机场品牌数据库</a></li>
          <li><a href="/brands/guangsuyun/">查看第一主推光速云评测</a></li>
          <li><a href="/tools/">打开 12 款消费决策工具</a></li>
        </ul>
      </div>
    </template>
    <template #layout-bottom>
      <JournalFooter />
    </template>
  </Layout>
</template>
