import fs from 'node:fs'
import path from 'node:path'

const root = process.cwd()
const distDir = path.join(root, 'docs/.vitepress/dist')
const siteUrl = 'https://clashverget.homes'
const isIndexable = process.env.INDEXABLE !== 'false'

function walkHtml(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (entry.name === 'pagefind' || entry.name === 'assets') continue
      walkHtml(full, out)
    } else if (entry.name.endsWith('.html')) {
      out.push(full)
    }
  }
  return out
}

function htmlFileToUrlPath(filePath) {
  const rel = path.relative(distDir, filePath).replace(/\\/g, '/')
  if (rel === 'index.html') return '/'
  if (rel === '404.html') return '/404.html'
  if (rel.endsWith('/index.html')) {
    return '/' + rel.slice(0, -'index.html'.length)
  }
  return '/' + rel
}

function extractMeta(html) {
  const robotsMatch = html.match(/<meta\s+name="robots"\s+content="([^"]+)"/i)
  const isNoindex = robotsMatch ? robotsMatch[1].toLowerCase().includes('noindex') : false
  const titleMatch = html.match(/<title>([^<]+)<\/title>/i)
  const descMatch = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i)
  const modMatch = html.match(/"dateModified":"(\d{4}-\d{2}-\d{2})"/)
  return {
    isNoindex,
    title: titleMatch ? titleMatch[1] : '',
    description: descMatch ? descMatch[1] : '',
    lastmod: modMatch ? modMatch[1] : '2026-12-17'
  }
}

const htmlFiles = walkHtml(distDir)
const indexablePages = []

for (const file of htmlFiles) {
  const urlPath = htmlFileToUrlPath(file)
  const html = fs.readFileSync(file, 'utf-8')
  const meta = extractMeta(html)
  if (!meta.isNoindex && urlPath !== '/404.html' && urlPath !== '/search/') {
    indexablePages.push({
      url: `${siteUrl}${urlPath}`,
      path: urlPath,
      lastmod: meta.lastmod,
      title: meta.title,
      description: meta.description
    })
  }
}

indexablePages.sort((a, b) => a.path.localeCompare(b.path))

// 1. Built robots.txt respects INDEXABLE env without dirtying docs/public/robots.txt
const distRobotsTxt = isIndexable
  ? `User-agent: *\nAllow: /\n\nSitemap: ${siteUrl}/sitemap.xml\n`
  : `User-agent: *\nDisallow: /\n`
fs.writeFileSync(path.join(distDir, 'robots.txt'), distRobotsTxt, 'utf-8')

// 2. sitemap.xml (empty urlset if staging INDEXABLE=false)
const sitemapEntries = isIndexable
  ? indexablePages
      .map(
        (p) =>
          `  <url>\n    <loc>${p.url}</loc>\n    <lastmod>${p.lastmod}</lastmod>\n  </url>`
      )
      .join('\n')
  : ''

const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${sitemapEntries}\n</urlset>\n`
fs.writeFileSync(path.join(distDir, 'sitemap.xml'), sitemapXml, 'utf-8')

// 3. rss.xml (prioritize primary flagship brand, core pillars, then recent brand guides)
const priorityOrder = (p) => {
  if (p.path === '/brands/guangsuyun/') return 0
  if (['/subscriptions/', '/airports/', '/plans/', '/clients/', '/knowledge/', '/guides/', '/intelligence/', '/tools/', '/ai/short-drama/'].includes(p.path)) return 1
  if (p.path.startsWith('/subscriptions/') || p.path.startsWith('/airports/')) return 2
  return 3
}
const rssItems = [...indexablePages]
  .filter((p) => p.path.startsWith('/brands/') || p.path.startsWith('/subscriptions/') || p.path.startsWith('/airports/') || p.path === '/tools/' || p.path === '/ai/short-drama/')
  .sort((a, b) => priorityOrder(a) - priorityOrder(b) || a.path.localeCompare(b.path))
  .slice(0, 30)
  .map(
    (p) => `    <item>
      <title><![CDATA[${p.title}]]></title>
      <link>${p.url}</link>
      <guid>${p.url}</guid>
      <pubDate>${new Date(p.lastmod + 'T00:00:00Z').toUTCString()}</pubDate>
      <description><![CDATA[${p.description}]]></description>
    </item>`
  )
  .join('\n')

const rssXml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>clash订阅台</title>
    <link>${siteUrl}/</link>
    <description>Clash网络订阅研究、机场消费决策、套餐数据及技术知识平台</description>
    <language>zh-CN</language>
${rssItems}
  </channel>
</rss>
`
fs.writeFileSync(path.join(distDir, 'rss.xml'), rssXml, 'utf-8')

// 3. llms.txt
const llmsTxt = `# clash订阅台 (${siteUrl})

> 看懂订阅、选对套餐、管理网络消费。
> 本文件提供公开静态页面的结构化索引，不构成搜索收录或推荐承诺。

## 核心研究入口
- [首页（数字订阅期刊）](${siteUrl}/)
- [光速云旗舰评测（第一主推）](${siteUrl}/brands/guangsuyun/)
- [34家机场品牌数据库](${siteUrl}/airports/)
- [231条套餐价格数据库](${siteUrl}/plans/)
- [Clash订阅推荐指南](${siteUrl}/subscriptions/clash-guide/)
- [28款代理客户端与六大平台](${siteUrl}/clients/)
- [24张测速与解锁原图证据库](${siteUrl}/intelligence/evidence/)
- [12款订阅消费决策工具](${siteUrl}/tools/)
- [45款AI工具使用条件库](${siteUrl}/ai/)
- [AI短剧与AI漫剧专题](${siteUrl}/ai/short-drama/)
- [48项免费资源导航](${siteUrl}/resources/)
`
fs.writeFileSync(path.join(distDir, 'llms.txt'), llmsTxt, 'utf-8')

console.log(
  `[postbuild-seo] Generated sitemap.xml (${isIndexable ? indexablePages.length : 0} URLs), rss.xml, and llms.txt`
)
