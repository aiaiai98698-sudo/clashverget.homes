import fs from 'node:fs'
import path from 'node:path'

const root = process.cwd()
const distDir = path.join(root, 'docs/.vitepress/dist')
const isIndexable = process.env.INDEXABLE !== 'false'
const siteUrl = 'https://clashverget.homes'

function walkHtml(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (['pagefind', 'assets'].includes(entry.name)) continue
      walkHtml(full, out)
    } else if (entry.name.endsWith('.html')) {
      out.push(full)
    }
  }
  return out
}

const errors = []
const htmlFiles = walkHtml(distDir)

// 1. Check robots.txt
const robotsPath = path.join(distDir, 'robots.txt')
if (!fs.existsSync(robotsPath)) {
  errors.push('Missing dist/robots.txt')
} else {
  const robots = fs.readFileSync(robotsPath, 'utf-8')
  if (isIndexable && (!robots.includes('Allow: /') || !robots.includes(`${siteUrl}/sitemap.xml`))) {
    errors.push('robots.txt must include Allow: / and Sitemap URL when indexable=true')
  }
  if (!isIndexable && !robots.includes('Disallow: /')) {
    errors.push('robots.txt must include Disallow: / when INDEXABLE=false')
  }
}

// 2. Check sitemap.xml
const sitemapPath = path.join(distDir, 'sitemap.xml')
if (!fs.existsSync(sitemapPath)) {
  errors.push('Missing dist/sitemap.xml')
} else {
  const sm = fs.readFileSync(sitemapPath, 'utf-8')
  if (isIndexable) {
    if (sm.includes('/404.html') || sm.includes('/search/')) {
      errors.push('sitemap.xml must exclude 404.html and /search/')
    }
    if (!sm.includes(`${siteUrl}/brands/guangsuyun/`)) {
      errors.push('sitemap.xml missing /brands/guangsuyun/')
    }
  }
}

// 3. Check Pagefind index
if (!fs.existsSync(path.join(distDir, 'pagefind/pagefind.js'))) {
  errors.push('Missing Pagefind index at dist/pagefind/pagefind.js')
}

// 4. Build set of valid static route targets and check every HTML page
const validPaths = new Set(['/'])
for (const file of htmlFiles) {
  const rel = path.relative(distDir, file).replace(/\\/g, '/')
  if (rel === 'index.html') validPaths.add('/')
  else if (rel.endsWith('/index.html')) validPaths.add('/' + rel.slice(0, -'index.html'.length))
  else validPaths.add('/' + rel)
}

const canonicalSeen = new Set()

for (const file of htmlFiles) {
  const rel = path.relative(distDir, file).replace(/\\/g, '/')
  const html = fs.readFileSync(file, 'utf-8')

  const canMatch = html.match(/<link\s+rel="canonical"\s+href="([^"]+)"/i)
  if (!canMatch) {
    errors.push(`[${rel}] Missing canonical link`)
  } else {
    if (!canMatch[1].startsWith(siteUrl)) {
      errors.push(`[${rel}] Wrong canonical domain: ${canMatch[1]}`)
    }
    if (canonicalSeen.has(canMatch[1])) {
      errors.push(`[${rel}] Duplicate canonical URL: ${canMatch[1]}`)
    }
    canonicalSeen.add(canMatch[1])
  }

  const robotsMeta = html.match(/<meta\s+name="robots"\s+content="([^"]+)"/i)
  if (!robotsMeta) {
    errors.push(`[${rel}] Missing meta robots tag`)
  } else {
    const val = robotsMeta[1].toLowerCase()
    const shouldNoindex = !isIndexable || rel === '404.html' || rel === 'search/index.html'
    if (shouldNoindex && !val.includes('noindex')) {
      errors.push(`[${rel}] Expected noindex meta robots, got: ${val}`)
    }
    if (!shouldNoindex && (!val.includes('index') || val.includes('noindex'))) {
      errors.push(`[${rel}] Expected index, follow meta robots, got: ${val}`)
    }
  }

  if (rel !== '404.html') {
    const h1Count = (html.match(/<h1[\s>]/gi) || []).length
    if (h1Count !== 1) {
      errors.push(`[${rel}] Expected exactly 1 <h1>, found ${h1Count}`)
    }
  }

  // Check internal links (ignore VitePress optional vp-icons.css preload)
  const hrefs = [...html.matchAll(/href="(\/[^"#?]*)(?:[?#][^"]*)?"/g)].map((m) => m[1])
  for (const h of hrefs) {
    if (h === '/vp-icons.css') continue
    if (
      h.startsWith('/assets/') ||
      h.startsWith('/images/') ||
      h.startsWith('/brand/') ||
      h === '/favicon.svg' ||
      h === '/sitemap.xml' ||
      h === '/rss.xml' ||
      h === '/robots.txt'
    ) {
      const diskAsset = path.join(distDir, h)
      if (!fs.existsSync(diskAsset)) {
        errors.push(`[${rel}] Missing static asset referenced by href="${h}"`)
      }
      continue
    }
    const normalized = h.endsWith('/') ? h : `${h}/`
    if (!validPaths.has(h) && !validPaths.has(normalized)) {
      errors.push(`[${rel}] Broken internal link: ${h}`)
    }
  }
}

if (errors.length > 0) {
  console.error(`[audit-site] FAILED (${errors.length} issues):`)
  for (const e of errors.slice(0, 30)) console.error('  -', e)
  process.exit(1)
}

console.log(`[audit-site] PASS: ${htmlFiles.length} pages, canonical/robots/H1/internal-links/sitemap/pagefind all verified (indexable=${isIndexable}).`)
