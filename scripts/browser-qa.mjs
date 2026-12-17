import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'
import { chromium } from 'playwright'

const root = process.cwd()
const distDir = path.join(root, 'docs/.vitepress/dist')

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.wasm': 'application/wasm',
  '.pagefind': 'application/octet-stream',
  '.pf_meta': 'application/octet-stream',
  '.pf_index': 'application/octet-stream',
  '.pf_fragment': 'application/octet-stream'
}

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const reqUrl = (req.url || '/').split('?')[0]
      let target = path.join(distDir, decodeURIComponent(reqUrl))
      if (fs.existsSync(target) && fs.statSync(target).isDirectory()) {
        target = path.join(target, 'index.html')
      }
      if (!fs.existsSync(target)) {
        const htmlTry = target + '.html'
        if (fs.existsSync(htmlTry)) target = htmlTry
      }
      if (!fs.existsSync(target) || fs.statSync(target).isDirectory()) {
        res.statusCode = 404
        const notFound = path.join(distDir, '404.html')
        res.setHeader('Content-Type', 'text/html; charset=utf-8')
        res.end(fs.existsSync(notFound) ? fs.readFileSync(notFound) : '404')
        return
      }
      const ext = path.extname(target).toLowerCase()
      res.setHeader('Content-Type', mimeTypes[ext] || 'application/octet-stream')
      fs.createReadStream(target).pipe(res)
    })
    // Ephemeral port 0 avoids colliding with running dev/preview servers
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address()
      resolve({ server, port: addr.port })
    })
  })
}

function detectChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium'
  ].filter(Boolean)
  for (const c of candidates) {
    if (fs.existsSync(c)) return c
  }
  return undefined
}

const viewports = [320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920]
const keyRoutes = [
  '/',
  '/brands/guangsuyun/',
  '/airports/',
  '/plans/',
  '/clients/',
  '/tools/',
  '/search/',
  '/intelligence/evidence/',
  '/ai/short-drama/',
  '/resources/'
]

const report = {
  executedAt: new Date().toISOString().slice(0, 10),
  routesChecked: [],
  viewportsChecked: viewports,
  overflowFailures: [],
  consoleErrors: [],
  pageErrors: [],
  httpErrors: [],
  interactiveChecks: {}
}

const { server, port } = await startStaticServer()
const baseUrl = `http://127.0.0.1:${port}`

const executablePath = detectChrome()
const browser = await chromium.launch({
  headless: true,
  ...(executablePath ? { executablePath } : {})
})

try {
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 } })
  const page = await context.newPage()
  let ignore404Console = false
  page.on('console', (msg) => {
    if (msg.type() === 'error') {
      const txt = msg.text()
      if (ignore404Console && txt.includes('404')) return
      report.consoleErrors.push(txt)
    }
  })
  page.on('pageerror', (err) => {
    report.pageErrors.push(String(err))
  })

  // 1. Check key routes HTTP status & rendering
  for (const r of keyRoutes) {
    const resp = await page.goto(`${baseUrl}${r}`, { waitUntil: 'networkidle' })
    const status = resp ? resp.status() : 0
    if (status !== 200) report.httpErrors.push(`${r} -> HTTP ${status}`)
    report.routesChecked.push({ route: r, status })
  }

  // 2. Check 404 route returns 404
  ignore404Console = true
  const resp404 = await page.goto(`${baseUrl}/non-existent-route-check/`, { waitUntil: 'networkidle' })
  report.interactiveChecks.route404Status = resp404 ? resp404.status() : 0
  ignore404Console = false

  // 3. Check all 10 responsive viewports on homepage, brand page, tools page
  for (const w of viewports) {
    await page.setViewportSize({ width: w, height: 840 })
    for (const r of ['/', '/brands/guangsuyun/', '/tools/']) {
      await page.goto(`${baseUrl}${r}`, { waitUntil: 'domcontentloaded' })
      await page.waitForTimeout(120)
      const overflow = await page.evaluate(() => {
        return document.documentElement.scrollWidth > document.documentElement.clientWidth + 1
      })
      if (overflow) {
        report.overflowFailures.push(`${r} @ ${w}px`)
      }
    }
  }

  // 4. Test Pagefind search on /search/
  await page.setViewportSize({ width: 1280, height: 900 })
  await page.goto(`${baseUrl}/search/`, { waitUntil: 'networkidle' })
  await page.fill('.pf-input', '光速云')
  await page.click('.pf-input-row button')
  await page.waitForSelector('.pf-item, .pf-empty', { timeout: 10000 })
  const searchCount = await page.locator('.pf-item').count()
  report.interactiveChecks.pagefindGuangsuyunHits = searchCount

  // Also test English query
  await page.fill('.pf-input', 'Clash Verge Rev')
  await page.click('.pf-input-row button')
  await page.waitForFunction(
    () => !document.querySelector('.pf-status') && document.querySelectorAll('.pf-item').length > 0,
    null,
    { timeout: 10000 }
  ).catch(() => {})
  const engHits = await page.locator('.pf-item').count()
  report.interactiveChecks.pagefindEnglishHits = engHits

  // 5. Test Tools (Ledger add + delete + Short Drama calculator)
  await page.goto(`${baseUrl}/tools/`, { waitUntil: 'networkidle' })
  await page.fill('input[placeholder*="光速云"]', '光速云-测试记录')
  await page.click('button:has-text("添加到本地账本")')
  await page.waitForTimeout(150)
  const ledgerRowsAfterAdd = await page.locator('#ledger-table tbody tr').count()
  await page.click('#ledger-table .dt-del-btn')
  await page.waitForTimeout(150)
  const ledgerRowsAfterDel = await page.locator('#ledger-table tbody tr').count()
  report.interactiveChecks.ledgerAddCount = ledgerRowsAfterAdd
  report.interactiveChecks.ledgerDeleteCount = ledgerRowsAfterDel

  await page.click('button[role="tab"]:has-text("AI短剧成本计算")')
  await page.waitForTimeout(150)
  const sdBudgetVisible = await page.locator('text=项目总预算估算').isVisible()
  report.interactiveChecks.shortDramaToolVisible = sdBudgetVisible

  // 6. Test Homepage console & brand toggle
  await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' })
  await page.click('button:has-text("展开全部 34 家收录品牌")')
  await page.waitForTimeout(150)
  const totalBrandCards = await page.locator('.hj-brand-card').count()
  report.interactiveChecks.homeExpandedBrandsCount = totalBrandCards

  // 7. Test mobile menu at 375px
  await page.setViewportSize({ width: 375, height: 812 })
  await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' })
  const menuBtn = page.locator('button.VPNavBarHamburger')
  const menuBtnVisible = await menuBtn.isVisible()
  if (menuBtnVisible) {
    await menuBtn.click()
    await page.waitForTimeout(150)
  }
  const navScreenVisible = await page.locator('.VPNavScreen').isVisible()
  report.interactiveChecks.mobileMenuOpens = menuBtnVisible && navScreenVisible

  // 8. Check affiliate link attributes on /brands/guangsuyun/
  await page.goto(`${baseUrl}/brands/guangsuyun/`, { waitUntil: 'networkidle' })
  const gsyHref = await page.locator('a[href*="sahude.gsyvipaff.com"]').first().getAttribute('href')
  const gsyRel = await page.locator('a[href*="sahude.gsyvipaff.com"]').first().getAttribute('rel')
  report.interactiveChecks.guangsuyunAffiliateHref = gsyHref
  report.interactiveChecks.guangsuyunAffiliateRel = gsyRel
} finally {
  await browser.close()
  server.close()
}

console.log(JSON.stringify(report, null, 2))

const failed =
  report.httpErrors.length > 0 ||
  report.overflowFailures.length > 0 ||
  report.consoleErrors.length > 0 ||
  report.pageErrors.length > 0 ||
  report.interactiveChecks.pagefindGuangsuyunHits < 1 ||
  report.interactiveChecks.pagefindEnglishHits < 1 ||
  report.interactiveChecks.ledgerAddCount !== 1 ||
  report.interactiveChecks.ledgerDeleteCount !== 0 ||
  report.interactiveChecks.homeExpandedBrandsCount !== 34 ||
  report.interactiveChecks.route404Status !== 404 ||
  report.interactiveChecks.guangsuyunAffiliateHref !== 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y'

if (failed) {
  console.error('[browser-qa] FAILED')
  process.exit(1)
}
console.log('[browser-qa] PASS')
