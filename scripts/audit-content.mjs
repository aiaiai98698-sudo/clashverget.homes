import fs from 'node:fs'
import path from 'node:path'

const root = process.cwd()
const distDir = path.join(root, 'docs/.vitepress/dist')

function walkFiles(dir, ext, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) {
      if (['node_modules', '.git', 'pagefind', 'assets', 'cache'].includes(entry.name)) continue
      walkFiles(full, ext, out)
    } else if (entry.name.endsWith(ext)) {
      out.push(full)
    }
  }
  return out
}

const htmlFiles = walkFiles(distDir, '.html')
const errors = []
const wordCounts = []
let totalCjkChars = 0

function stripTags(s) {
  return s
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&[a-z#0-9]+;/gi, ' ')
}

for (const file of htmlFiles) {
  const rel = path.relative(distDir, file).replace(/\\/g, '/')
  const html = fs.readFileSync(file, 'utf-8')

  // 1. Check for machine-local /Users/ path leaks
  if (/\/Users\/[A-Za-z0-9_-]+/i.test(html)) {
    errors.push(`[${rel}] Found machine-local /Users/ path leak`)
  }

  // 2. Check rendered doc prose for unparsed **
  const mainMatch = html.match(/<main[^>]*>([\s\S]*?)<\/main>/i)
  const mainHtml = mainMatch ? mainMatch[1] : html
  const mainNoCode = mainHtml
    .replace(/<pre[\s\S]*?<\/pre>/gi, ' ')
    .replace(/<code[\s\S]*?<\/code>/gi, ' ')
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
  const plainText = stripTags(mainNoCode)
  if (plainText.includes('**')) {
    errors.push(`[${rel}] Found unparsed '**' in rendered prose`)
  }

  // 3. Check duplicate <h2> on the same page
  const h2Matches = [...mainHtml.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/gi)].map((m) =>
    stripTags(m[1]).replace(/\u200b/g, '').trim()
  )
  const seenH2 = new Set()
  for (const h2 of h2Matches) {
    if (!h2) continue
    if (seenH2.has(h2)) {
      errors.push(`[${rel}] Duplicate <h2> heading: "${h2}"`)
    }
    seenH2.add(h2)
  }

  // 4. Verify FAQPage JSON-LD matches visible <h3> headings verbatim
  const ldMatches = [...html.matchAll(/<script\s+type="application\/ld\+json">([\s\S]*?)<\/script>/gi)]
  for (const lm of ldMatches) {
    try {
      const json = JSON.parse(lm[1])
      const graph = json['@graph'] || [json]
      const faqNode = graph.find((n) => n['@type'] === 'FAQPage')
      if (faqNode && Array.isArray(faqNode.mainEntity)) {
        const h3Texts = [...mainHtml.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>/gi)].map((m) =>
          stripTags(m[1]).replace(/[\u200b#]/g, '').trim()
        )
        for (const item of faqNode.mainEntity) {
          const qName = (item.name || '').trim()
          if (!h3Texts.some((h) => h === qName || h.includes(qName))) {
            errors.push(`[${rel}] FAQPage JSON-LD question not matched in visible <h3>: "${qName}"`)
          }
        }
      }
    } catch {
      errors.push(`[${rel}] Invalid JSON-LD syntax`)
    }
  }

  // 5. Check all <img> have explicit width and height
  const imgTags = [...html.matchAll(/<img\b[^>]*>/gi)]
  for (const im of imgTags) {
    const tag = im[0]
    if (!/\bwidth=/.test(tag) || !/\bheight=/.test(tag)) {
      errors.push(`[${rel}] <img> missing explicit width/height: ${tag.slice(0, 80)}`)
    }
  }

  // 6. Count CJK characters in main content
  const cjk = (plainText.match(/[\u4e00-\u9fff]/g) || []).length
  totalCjkChars += cjk
  wordCounts.push({ rel, cjk })
}

// Also scan source/repo text files (excluding source/ archival copies & node_modules) for /Users/ leaks
for (const dirName of ['docs', 'data', 'scripts']) {
  const dir = path.join(root, dirName)
  for (const ext of ['.md', '.ts', '.mts', '.vue', '.json', '.mjs', '.py']) {
    for (const f of walkFiles(dir, ext)) {
      const rel = path.relative(root, f)
      const content = fs.readFileSync(f, 'utf-8')
      if (/\/Users\/[A-Za-z0-9_-]+/i.test(content)) {
        errors.push(`[${rel}] Found machine-local /Users/ path in repo file`)
      }
    }
  }
}

wordCounts.sort((a, b) => b.cjk - a.cjk)

const core10kTargets = [
  'brands/guangsuyun/index.html',
  'subscriptions/index.html',
  'subscriptions/clash-guide/index.html',
  'subscriptions/beginner/index.html',
  'subscriptions/billing-cycles/index.html',
  'subscriptions/one-time-traffic/index.html',
  'subscriptions/renewal-and-migration/index.html',
  'airports/index.html',
  'airports/clash-compatible/index.html',
  'airports/budget-annual/index.html',
  'airports/iplc-iepl/index.html',
  'airports/compare/index.html',
  'plans/index.html',
  'clients/index.html',
  'clients/windows/index.html',
  'clients/macos/index.html',
  'clients/android/index.html',
  'clients/ios/index.html',
  'clients/linux/index.html',
  'clients/openwrt/index.html',
  'knowledge/index.html',
  'knowledge/cores-and-protocols/index.html',
  'knowledge/routes-and-iplc/index.html',
  'knowledge/ip-and-metrics/index.html',
  'knowledge/vpn-vs-proxy/index.html',
  'guides/index.html',
  'guides/subscription-failures/index.html',
  'guides/network-and-dns/index.html',
  'intelligence/index.html',
  'intelligence/evidence/index.html',
  'intelligence/prepaid-and-free-risks/index.html',
  'tools/index.html',
  'resources/index.html',
  'ai/index.html',
  'ai/short-drama/index.html'
]

const secondary5kTargets = [
  'resources/network/index.html',
  'resources/seo/index.html',
  'resources/dev/index.html',
  'resources/design/index.html',
  'resources/office/index.html',
  'resources/opensource/index.html',
  'resources/learning/index.html',
  'resources/ai/index.html',
  'ai/short-drama/script/index.html',
  'ai/short-drama/image/index.html',
  'ai/short-drama/video/index.html',
  'ai/short-drama/studio/index.html',
  'ai/short-drama/audio/index.html',
  'ai/short-drama/editing/index.html',
  'brands/twilight/index.html',
  'brands/flycat/index.html',
  'brands/breezenet/index.html',
  'brands/dalaoyun/index.html',
  'brands/xingdaomeng/index.html',
  'brands/jilianyun/index.html',
  'brands/speedworld/index.html',
  'brands/invisible/index.html',
  'brands/u1s1/index.html',
  'brands/weitu/index.html',
  'brands/guangnianti/index.html',
  'brands/kuaili/index.html',
  'brands/ermaoyun/index.html',
  'brands/roxi/index.html'
]

const wcMap = new Map(wordCounts.map((w) => [w.rel, w.cjk]))
for (const t of core10kTargets) {
  const c = wcMap.get(t) ?? 0
  if (c < 10000) {
    errors.push(`[${t}] Core hub/cluster below 10,000 CJK chars: ${c}`)
  }
}
for (const t of secondary5kTargets) {
  const c = wcMap.get(t) ?? 0
  if (c < 5000) {
    errors.push(`[${t}] Secondary cluster below 5,000 CJK chars: ${c}`)
  }
}

const reportLines = [
  '# content-wordcount-report.md｜全站中文有效正文长度统计',
  '',
  `> 统计口径：统计构建后 \`<main>\` 区域（不含 \`<pre>\`/\`<code>\`）纯中文汉字字符数（\`[\\u4e00-\\u9fff]\`）。`,
  '',
  `- **构建 HTML 页面总数**：${htmlFiles.length}`,
  `- **全站有效中文汉字总数**：${totalCjkChars.toLocaleString('en-US')} 字`,
  `- **万字级专题与群集目标**：${core10kTargets.length} 页（要求 ≥ 10,000 汉字）`,
  `- **5,000 字级专题与重点品牌页**：${secondary5kTargets.length} 页（要求 ≥ 5,000 汉字）`,
  '',
  '## 万字级专题与核心群集达标明细',
  '',
  '| 页面路径 | 纯中文汉字数 | 达标状态 |',
  '|---|---:|---|'
]
for (const t of core10kTargets) {
  const c = wcMap.get(t) ?? 0
  reportLines.push(`| \`/${t}\` | ${c} | ${c >= 10000 ? 'PASS (≥10,000)' : 'FAIL'} |`)
}
reportLines.push('', '## 全站字数前 60 页面分布', '', '| 页面路径 | 纯中文汉字数 |', '|---|---:|')
for (const row of wordCounts.slice(0, 60)) {
  reportLines.push(`| \`/${row.rel}\` | ${row.cjk} |`)
}
fs.writeFileSync(path.join(root, 'content-wordcount-report.md'), reportLines.join('\n') + '\n', 'utf-8')

if (errors.length > 0) {
  console.error(`[audit-content] FAILED (${errors.length} issues):`)
  for (const e of errors.slice(0, 30)) console.error('  -', e)
  process.exit(1)
}

console.log(`[audit-content] PASS: ${htmlFiles.length} HTML files audited, 0 unparsed **, 0 duplicate <h2>, 0 FAQ mismatches, 0 /Users/ leaks. Total CJK chars: ${totalCjkChars}`)
