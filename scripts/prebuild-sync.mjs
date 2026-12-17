import fs from 'node:fs'
import path from 'node:path'

const root = process.cwd()
const isIndexable = process.env.INDEXABLE !== 'false'
const siteUrl = 'https://clashverget.homes'

// Always keep docs/public/robots.txt in production-safe Allow state per site-launch defaults;
// staging/preview INDEXABLE=false lock is written to dist/robots.txt in postbuild-seo.mjs.
const publicRobotsTxt = `User-agent: *\nAllow: /\n\nSitemap: ${siteUrl}/sitemap.xml\n`
fs.writeFileSync(path.join(root, 'docs/public/robots.txt'), publicRobotsTxt, 'utf-8')
console.log(`[prebuild-sync] Verified docs/public/robots.txt (repo default Allow: /, build INDEXABLE=${isIndexable})`)
