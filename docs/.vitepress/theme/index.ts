import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import { defineAsyncComponent } from 'vue'
import Layout from './Layout.vue'
import TopicBriefCard from './components/TopicBriefCard.vue'

import './styles/tokens.css'
import './styles/journal.css'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('TopicBriefCard', TopicBriefCard)
    app.component(
      'HomeJournal',
      defineAsyncComponent(() => import('./components/HomeJournal.vue'))
    )
    app.component(
      'BrandHeaderBox',
      defineAsyncComponent(() => import('./components/BrandHeaderBox.vue'))
    )
    app.component(
      'BrandCatalogConsole',
      defineAsyncComponent(() => import('./components/BrandCatalogConsole.vue'))
    )
    app.component(
      'PlansExplorer',
      defineAsyncComponent(() => import('./components/PlansExplorer.vue'))
    )
    app.component(
      'CompatibilityMatrix',
      defineAsyncComponent(() => import('./components/CompatibilityMatrix.vue'))
    )
    app.component(
      'DecisionToolsSuite',
      defineAsyncComponent(() => import('./components/DecisionToolsSuite.vue'))
    )
    app.component(
      'EvidenceGallery',
      defineAsyncComponent(() => import('./components/EvidenceGallery.vue'))
    )
    app.component(
      'NetworkPathDiagram',
      defineAsyncComponent(() => import('./components/NetworkPathDiagram.vue'))
    )
    app.component(
      'PricingComparisonChart',
      defineAsyncComponent(() => import('./components/PricingComparisonChart.vue'))
    )
    app.component(
      'PagefindSearchBox',
      defineAsyncComponent(() => import('./components/PagefindSearchBox.vue'))
    )
    app.component(
      'ClientCatalogView',
      defineAsyncComponent(() => import('./components/ClientCatalogView.vue'))
    )
    app.component(
      'AiToolsCatalogView',
      defineAsyncComponent(() => import('./components/AiToolsCatalogView.vue'))
    )
    app.component(
      'FreeResourcesView',
      defineAsyncComponent(() => import('./components/FreeResourcesView.vue'))
    )
  }
} satisfies Theme
