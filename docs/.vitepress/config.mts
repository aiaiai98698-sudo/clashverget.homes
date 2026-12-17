import { defineConfig, type HeadConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'

const siteUrl = 'https://clashverget.homes'
const siteName = 'clash订阅台'
const isIndexable = process.env.INDEXABLE !== 'false'

const brandsData = JSON.parse(
  fs.readFileSync(path.resolve(process.cwd(), 'data/brands.json'), 'utf-8')
) as Array<{ brandId: string; name: string; displayOrder: number; tier: string }>

const featuredBrands = brandsData
  .filter((b) => b.displayOrder <= 15)
  .sort((a, b) => a.displayOrder - b.displayOrder)

function normalizeCanonicalPath(relativePath: string): string {
  if (relativePath === 'index.md') return '/'
  if (relativePath === '404.md') return '/404.html'
  const withoutMd = relativePath.replace(/\.md$/, '')
  if (withoutMd.endsWith('/index')) {
    return '/' + withoutMd.slice(0, -'index'.length)
  }
  return '/' + withoutMd + '/'
}

export default defineConfig({
  lang: 'zh-CN',
  title: siteName,
  titleTemplate: ':title｜clash订阅台',
  description: '看懂订阅、选对套餐、管理网络消费。clash订阅台提供Clash订阅研究、34家机场品牌档案、231条套餐数据对比、28款客户端兼容矩阵与12款免费消费决策工具。',
  cleanUrls: true,
  lastUpdated: false,
  appearance: false,
  ignoreDeadLinks: false,

  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' }],
    ['meta', { name: 'theme-color', content: '#253D76' }],
    ['meta', { property: 'og:site_name', content: siteName }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ...(process.env.SITE_VERIFY_GOOGLE
      ? [['meta', { name: 'google-site-verification', content: process.env.SITE_VERIFY_GOOGLE }] as HeadConfig]
      : []),
    ...(process.env.SITE_VERIFY_BING
      ? [['meta', { name: 'msvalidate.01', content: process.env.SITE_VERIFY_BING }] as HeadConfig]
      : []),
    ...(process.env.SITE_VERIFY_BAIDU
      ? [['meta', { name: 'baidu-site-verification', content: process.env.SITE_VERIFY_BAIDU }] as HeadConfig]
      : []),
    ...(process.env.SITE_VERIFY_SHENMA
      ? [['meta', { name: 'shenma-site-verification', content: process.env.SITE_VERIFY_SHENMA }] as HeadConfig]
      : [])
  ],

  markdown: {
    config(md) {
      const defaultRender =
        md.renderer.rules.link_open ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options)
        }
      md.renderer.rules.link_open = (tokens, idx, options, env, self) => {
        const href = tokens[idx].attrGet('href') || ''
        if (/^https?:\/\//i.test(href) && !href.startsWith(siteUrl)) {
          tokens[idx].attrSet('target', '_blank')
          const existingRel = tokens[idx].attrGet('rel') || ''
          if (!existingRel.includes('sponsored')) {
            tokens[idx].attrSet('rel', 'noopener noreferrer')
          }
        }
        return defaultRender(tokens, idx, options, env, self)
      }
    }
  },

  transformHead({ pageData }) {
    const heads: HeadConfig[] = []
    const canonicalPath = normalizeCanonicalPath(pageData.relativePath)
    const canonicalUrl = `${siteUrl}${canonicalPath}`
    const fm = pageData.frontmatter || {}
    const isNoindex =
      !isIndexable ||
      canonicalPath === '/404.html' ||
      canonicalPath === '/search/' ||
      fm.noindex === true

    heads.push(['link', { rel: 'canonical', href: canonicalUrl }])
    heads.push([
      'meta',
      { name: 'robots', content: isNoindex ? 'noindex, nofollow' : 'index, follow' }
    ])

    const pageTitle = fm.seoTitle || pageData.title || siteName
    const pageDesc = fm.description || pageData.description || ''
    heads.push(['meta', { property: 'og:title', content: pageTitle }])
    if (pageDesc) {
      heads.push(['meta', { property: 'og:description', content: pageDesc }])
    }
    heads.push(['meta', { property: 'og:url', content: canonicalUrl }])
    heads.push([
      'meta',
      { property: 'og:type', content: canonicalPath === '/' ? 'website' : 'article' }
    ])
    heads.push(['meta', { property: 'og:image', content: `${siteUrl}/brand/og-share.png` }])
    heads.push(['meta', { property: 'og:image:width', content: '1200' }])
    heads.push(['meta', { property: 'og:image:height', content: '630' }])
    heads.push(['meta', { name: 'twitter:card', content: 'summary_large_image' }])
    heads.push(['meta', { name: 'twitter:title', content: pageTitle }])
    if (pageDesc) {
      heads.push(['meta', { name: 'twitter:description', content: pageDesc }])
    }
    heads.push(['meta', { name: 'twitter:image', content: `${siteUrl}/brand/og-share.png` }])

    // Structured data graph
    const graph: Record<string, unknown>[] = [
      {
        '@type': 'Organization',
        '@id': `${siteUrl}/#organization`,
        name: siteName,
        url: `${siteUrl}/`,
        logo: {
          '@type': 'ImageObject',
          url: `${siteUrl}/brand/logo.svg`,
          width: 36,
          height: 36
        },
        sameAs: ['https://t.me/XXFF555333']
      },
      {
        '@type': 'WebSite',
        '@id': `${siteUrl}/#website`,
        url: `${siteUrl}/`,
        name: siteName,
        inLanguage: 'zh-CN',
        publisher: { '@id': `${siteUrl}/#organization` },
        potentialAction: {
          '@type': 'SearchAction',
          target: `${siteUrl}/search/?q={search_term_string}`,
          'query-input': 'required name=search_term_string'
        }
      }
    ]

    const schemaType = (fm.schemaType as string) || (canonicalPath === '/' ? 'WebPage' : 'Article')
    if (canonicalPath !== '/404.html') {
      const mainEntity: Record<string, unknown> = {
        '@type': schemaType,
        '@id': `${canonicalUrl}#webpage`,
        url: canonicalUrl,
        name: pageTitle,
        headline: pageTitle,
        description: pageDesc,
        inLanguage: 'zh-CN',
        isPartOf: { '@id': `${siteUrl}/#website` },
        publisher: { '@id': `${siteUrl}/#organization` }
      }
      if (fm.dateModified) {
        mainEntity.dateModified = String(fm.dateModified)
      }
      if (fm.datePublished) {
        mainEntity.datePublished = String(fm.datePublished)
      }
      graph.push(mainEntity)
    }

    if (Array.isArray(fm.breadcrumbs) && fm.breadcrumbs.length > 0) {
      graph.push({
        '@type': 'BreadcrumbList',
        itemListElement: fm.breadcrumbs.map((b: { name: string; url: string }, idx: number) => ({
          '@type': 'ListItem',
          position: idx + 1,
          name: b.name,
          item: `${siteUrl}${b.url}`
        }))
      })
    }

    if (Array.isArray(fm.faq) && fm.faq.length > 0) {
      graph.push({
        '@type': 'FAQPage',
        mainEntity: fm.faq.map((q: { q: string; a: string }) => ({
          '@type': 'Question',
          name: q.q,
          acceptedAnswer: {
            '@type': 'Answer',
            text: q.a
          }
        }))
      })
    }

    heads.push([
      'script',
      { type: 'application/ld+json' },
      JSON.stringify({ '@context': 'https://schema.org', '@graph': graph })
    ])

    return heads
  },

  transformHtml(code, _id, ctx) {
    const canonicalPath = normalizeCanonicalPath(ctx.pageData.relativePath)
    if (canonicalPath === '/404.html' || canonicalPath === '/search/') {
      return code
    }
    let cat = 'overview'
    if (
      canonicalPath.startsWith('/brands/') ||
      canonicalPath.startsWith('/airports/') ||
      canonicalPath.startsWith('/plans/')
    ) {
      cat = 'brands'
    } else if (
      canonicalPath.startsWith('/subscriptions/') ||
      canonicalPath.startsWith('/tools/')
    ) {
      cat = 'subscriptions'
    } else if (canonicalPath.startsWith('/clients/')) {
      cat = 'clients'
    } else if (
      canonicalPath.startsWith('/knowledge/') ||
      canonicalPath.startsWith('/guides/')
    ) {
      cat = 'knowledge'
    } else if (canonicalPath.startsWith('/intelligence/')) {
      cat = 'intelligence'
    } else if (
      canonicalPath.startsWith('/resources/') ||
      canonicalPath.startsWith('/ai/')
    ) {
      cat = 'resources'
    }

    return code
      .replace('<main', `<main data-pagefind-body data-pagefind-filter="category:${cat}"`)
      .replace(/<header class="VPNav"/g, '<header data-pagefind-ignore class="VPNav"')
      .replace(/<aside class="VPSidebar"/g, '<aside data-pagefind-ignore class="VPSidebar"')
      .replace(/<div class="aside"/g, '<div data-pagefind-ignore class="aside"')
      .replace(/<footer class="VPDocFooter"/g, '<footer data-pagefind-ignore class="VPDocFooter"')
  },

  vite: {
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes('/data/brands.json') || id.includes('/data/plans.json')) return 'data-airports'
            if (id.includes('/data/ai-tools') || id.includes('/data/short-drama')) return 'data-ai'
            if (id.includes('/data/free-resources')) return 'data-resources'
            if (id.includes('/data/clients')) return 'data-clients'
            if (id.includes('node_modules')) return 'vendor'
          }
        }
      }
    }
  },

  themeConfig: {
    siteTitle: 'clash订阅台',
    outline: { level: [2, 2], label: '本页目录' },
    docFooter: { prev: '上一篇研究', next: '下一篇研究' },
    darkModeSwitchLabel: '外观',
    sidebarMenuLabel: '专题目录',
    returnToTopLabel: '回到顶部',

    nav: [
      {
        text: '订阅中心',
        items: [
          { text: '订阅生命周期总览', link: '/subscriptions/' },
          { text: 'Clash订阅推荐指南', link: '/subscriptions/clash-guide/' },
          { text: '新手订阅与购前核查', link: '/subscriptions/beginner/' },
          { text: '月付与年付周期研究', link: '/subscriptions/billing-cycles/' },
          { text: '不限时与一次性流量', link: '/subscriptions/one-time-traffic/' },
          { text: '续费评估与替代迁移', link: '/subscriptions/renewal-and-migration/' }
        ]
      },
      {
        text: '机场推荐',
        items: [
          { text: '光速云旗舰评测（主推）', link: '/brands/guangsuyun/' },
          { text: '34家品牌数据库与商业目录', link: '/airports/' },
          { text: 'Clash通用订阅兼容筛选', link: '/airports/clash-compatible/' },
          { text: '低预算年付机场研究', link: '/airports/budget-annual/' },
          { text: 'IEPL/IPLC专线资料研究', link: '/airports/iplc-iepl/' },
          { text: '品牌横向对照研究', link: '/airports/compare/' }
        ]
      },
      {
        text: '套餐档案',
        link: '/plans/'
      },
      {
        text: '客户端',
        items: [
          { text: '客户端知识库与兼容矩阵', link: '/clients/' },
          { text: 'Windows 客户端', link: '/clients/windows/' },
          { text: 'macOS 客户端', link: '/clients/macos/' },
          { text: 'Android 客户端', link: '/clients/android/' },
          { text: 'iOS / iPadOS 客户端', link: '/clients/ios/' },
          { text: 'Linux 客户端', link: '/clients/linux/' },
          { text: 'OpenWrt 软路由', link: '/clients/openwrt/' }
        ]
      },
      {
        text: '技术百科',
        items: [
          { text: '网络技术百科枢纽', link: '/knowledge/' },
          { text: '内核与代理协议', link: '/knowledge/cores-and-protocols/' },
          { text: 'IEPL / IPLC / BGP 线路', link: '/knowledge/routes-and-iplc/' },
          { text: 'IP属性与测速指标', link: '/knowledge/ip-and-metrics/' },
          { text: 'VPN 与代理订阅区别', link: '/knowledge/vpn-vs-proxy/' }
        ]
      },
      {
        text: '使用与故障',
        items: [
          { text: '故障诊断总览', link: '/guides/' },
          { text: '订阅导入与更新失败', link: '/guides/subscription-failures/' },
          { text: '节点超时 / DNS / TUN', link: '/guides/network-and-dns/' }
        ]
      },
      {
        text: '风险与情报',
        items: [
          { text: '风险情报与历史档案', link: '/intelligence/' },
          { text: '24张测速与解锁证据库', link: '/intelligence/evidence/' },
          { text: '预付风险与免费陷阱', link: '/intelligence/prepaid-and-free-risks/' }
        ]
      },
      {
        text: '决策工具',
        link: '/tools/'
      },
      {
        text: '实用知识',
        items: [
          { text: '48项免费资源导航', link: '/resources/' },
          { text: '45款AI工具使用条件库', link: '/ai/' },
          { text: 'AI短剧与AI漫剧制作专题', link: '/ai/short-drama/' },
          { text: '全站检索 (Pagefind)', link: '/search/' }
        ]
      }
    ],

    sidebar: {
      '/subscriptions/': [
        {
          text: '订阅生命周期研究',
          items: [
            { text: '订阅中心总览', link: '/subscriptions/' },
            { text: 'Clash订阅推荐与消费指南', link: '/subscriptions/clash-guide/' },
            { text: '新手订阅与购前核查', link: '/subscriptions/beginner/' },
            { text: '月付、季付与年付研究', link: '/subscriptions/billing-cycles/' },
            { text: '不限时与一次性流量研究', link: '/subscriptions/one-time-traffic/' },
            { text: '续费评估、多设备与迁移', link: '/subscriptions/renewal-and-migration/' }
          ]
        }
      ],
      '/airports/': [
        {
          text: '机场推荐与研究',
          items: [
            { text: '34家品牌数据库总览', link: '/airports/' },
            { text: 'Clash通用订阅兼容机场', link: '/airports/clash-compatible/' },
            { text: '低预算年付机场核查', link: '/airports/budget-annual/' },
            { text: 'IEPL/IPLC专线资料品牌', link: '/airports/iplc-iepl/' },
            { text: '同价位与同周期横向比较', link: '/airports/compare/' }
          ]
        },
        {
          text: '商业重点品牌（按展示序）',
          items: featuredBrands.map((b) => ({
            text: `${String(b.displayOrder).padStart(2, '0')} · ${b.name}`,
            link: `/brands/${b.brandId}/`
          }))
        }
      ],
      '/brands/': [
        {
          text: '第一主推与重点推荐（01–15）',
          items: featuredBrands.map((b) => ({
            text: `${String(b.displayOrder).padStart(2, '0')} · ${b.name}`,
            link: `/brands/${b.brandId}/`
          }))
        },
        {
          text: '其他收录与历史档案（16–34）',
          collapsed: false,
          items: brandsData
            .filter((b) => b.displayOrder > 15)
            .sort((a, b) => a.displayOrder - b.displayOrder)
            .map((b) => ({
              text: `${String(b.displayOrder).padStart(2, '0')} · ${b.name}`,
              link: `/brands/${b.brandId}/`
            }))
        }
      ],
      '/clients/': [
        {
          text: '六大操作系统平台',
          items: [
            { text: '客户端与兼容矩阵总览', link: '/clients/' },
            { text: 'Windows 桌面客户端', link: '/clients/windows/' },
            { text: 'macOS 桌面客户端', link: '/clients/macos/' },
            { text: 'Android 移动客户端', link: '/clients/android/' },
            { text: 'iOS / iPadOS 客户端', link: '/clients/ios/' },
            { text: 'Linux 客户端与网关', link: '/clients/linux/' },
            { text: 'OpenWrt 软路由客户端', link: '/clients/openwrt/' }
          ]
        }
      ],
      '/knowledge/': [
        {
          text: '网络与订阅技术百科',
          items: [
            { text: '技术百科总览', link: '/knowledge/' },
            { text: '内核、协议与订阅格式', link: '/knowledge/cores-and-protocols/' },
            { text: 'IEPL、IPLC、BGP 与中转', link: '/knowledge/routes-and-iplc/' },
            { text: 'IP属性、流量倍率与测速指标', link: '/knowledge/ip-and-metrics/' },
            { text: 'VPN 与代理订阅本质区别', link: '/knowledge/vpn-vs-proxy/' }
          ]
        }
      ],
      '/guides/': [
        {
          text: '使用与故障排查',
          items: [
            { text: '故障排查中心', link: '/guides/' },
            { text: '订阅导入与更新失败排查', link: '/guides/subscription-failures/' },
            { text: '节点超时、DNS 与 TUN 模式', link: '/guides/network-and-dns/' }
          ]
        }
      ],
      '/intelligence/': [
        {
          text: '风险与事实证据',
          items: [
            { text: '风险情报与历史档案', link: '/intelligence/' },
            { text: '24张实测与解锁证据库', link: '/intelligence/evidence/' },
            { text: '长期预付、退款与免费风险', link: '/intelligence/prepaid-and-free-risks/' }
          ]
        }
      ],
      '/resources/': [
        {
          text: '免费资源分类（48项）',
          items: [
            { text: '免费资源总览', link: '/resources/' },
            { text: '免费网络资源与检测', link: '/resources/network/' },
            { text: '免费SEO与网站检测', link: '/resources/seo/' },
            { text: '免费建站与开发资源', link: '/resources/dev/' },
            { text: '免费设计素材与字体', link: '/resources/design/' },
            { text: '免费在线与办公工具', link: '/resources/office/' },
            { text: '免费开源桌面软件', link: '/resources/opensource/' },
            { text: '免费学习、文档与电子书', link: '/resources/learning/' },
            { text: '免费AI资源入口', link: '/resources/ai/' }
          ]
        }
      ],
      '/ai/': [
        {
          text: 'AI工具与短剧制作体系',
          items: [
            { text: '45款AI工具使用条件库', link: '/ai/' },
            { text: 'AI短剧与AI漫剧专题首页', link: '/ai/short-drama/' },
            { text: '剧本策划与故事开发', link: '/ai/short-drama/script/' },
            { text: '角色设计与分镜图像', link: '/ai/short-drama/image/' },
            { text: '视频生成模型与平台', link: '/ai/short-drama/video/' },
            { text: '一站式短剧创作工作室', link: '/ai/short-drama/studio/' },
            { text: '配音、音乐与音频制作', link: '/ai/short-drama/audio/' },
            { text: '剪辑、字幕与画质交付', link: '/ai/short-drama/editing/' }
          ]
        }
      ]
    }
  }
})
