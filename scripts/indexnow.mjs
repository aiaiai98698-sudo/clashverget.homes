#!/usr/bin/env node
/**
 * IndexNow submission helper for Bing & IndexNow-compatible engines.
 * Defaults to --dry-run (safe offline check). Real network POST runs ONLY when
 * explicitly passed --submit AND INDEXNOW_KEY environment variable.
 */
import fs from 'node:fs'
import path from 'node:path'

const args = process.argv.slice(2)
const isSubmit = args.includes('--submit')
const isDryRun = args.includes('--dry-run') || !isSubmit
const isIndexable = process.env.INDEXABLE !== 'false'
const host = process.env.INDEXNOW_HOST || 'clashverget.homes'
const key = (process.env.INDEXNOW_KEY || '').trim()
const keyLocation = process.env.INDEXNOW_KEY_LOCATION || `https://${host}/${key || 'REPLACE_WITH_INDEXNOW_KEY'}.txt`
const sitemapPath = path.join(process.cwd(), 'docs/.vitepress/dist/sitemap.xml')

if (!fs.existsSync(sitemapPath)) {
  console.error('[indexnow] dist/sitemap.xml not found. Run npm run build first.')
  process.exit(1)
}

const sm = fs.readFileSync(sitemapPath, 'utf-8')
const rawUrls = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1])
const dedupedUrls = [...new Set(rawUrls)].filter((u) => u.startsWith(`https://${host}/`))

console.log(`[indexnow] Mode: ${isDryRun ? 'DRY-RUN (zero network calls)' : 'SUBMIT'}`)
console.log(`[indexnow] Host=${host}, Indexable=${isIndexable}, Eligible URLs=${dedupedUrls.length}`)
console.log(`[indexnow] Sample URLs:`, dedupedUrls.slice(0, 5))

if (isDryRun) {
  console.log('[indexnow] Dry-run PASS. To submit only changed/published URLs after launch authorization:')
  console.log(`           INDEXNOW_KEY=<your-hex-key> node scripts/indexnow.mjs --submit`)
  process.exit(0)
}

if (!isIndexable) {
  console.error('[indexnow] Refusing to submit while INDEXABLE=false.')
  process.exit(1)
}

if (!key || key.length < 8) {
  console.error('[indexnow] Missing valid INDEXNOW_KEY environment variable.')
  process.exit(1)
}

if (dedupedUrls.length === 0) {
  console.error('[indexnow] No eligible host URLs found in sitemap.xml.')
  process.exit(1)
}

const payload = {
  host,
  key,
  keyLocation,
  urlList: dedupedUrls.slice(0, 10000)
}

const resp = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify(payload)
})

if (!resp.ok) {
  const errTxt = await resp.text()
  console.error(`[indexnow] Submission failed HTTP ${resp.status}: ${errTxt}`)
  process.exit(1)
}

console.log(`[indexnow] Submitted ${payload.urlList.length} URLs -> HTTP ${resp.status}`)
