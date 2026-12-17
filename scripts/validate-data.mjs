import fs from 'node:fs'
import path from 'node:path'

const root = process.cwd()
function loadJson(rel) {
  return JSON.parse(fs.readFileSync(path.join(root, rel), 'utf-8'))
}

const brands = loadJson('data/brands.json')
const plans = loadJson('data/plans.json')
const clients = loadJson('data/clients.json')
const aiTools = loadJson('data/ai-tools.json')
const freeResources = loadJson('data/free-resources.json')
const sdTools = loadJson('data/short-drama-tools.json')
const evidence = loadJson('data/evidence.json')

const errors = []

if (brands.length !== 34) errors.push(`Expected 34 brands, got ${brands.length}`)
if (plans.length !== 231) errors.push(`Expected 231 plan rows, got ${plans.length}`)
if (clients.length !== 28) errors.push(`Expected 28 clients, got ${clients.length}`)
if (aiTools.length !== 45) errors.push(`Expected 45 AI tools, got ${aiTools.length}`)
if (freeResources.length !== 48) errors.push(`Expected 48 free resources, got ${freeResources.length}`)
if (sdTools.length !== 40) errors.push(`Expected 40 short drama tools, got ${sdTools.length}`)
if (evidence.length !== 24) errors.push(`Expected 24 evidence images, got ${evidence.length}`)

const gsy = brands.find((b) => b.brandId === 'guangsuyun')
if (!gsy) {
  errors.push('Missing guangsuyun brand')
} else {
  if (gsy.displayOrder !== 1) errors.push('guangsuyun must be displayOrder 1')
  if (gsy.primaryAffiliateUrl !== 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y') {
    errors.push(`guangsuyun affiliate URL mismatch: ${gsy.primaryAffiliateUrl}`)
  }
  if (!gsy.specialBrief || gsy.specialBrief.featuredPlans.length !== 4) {
    errors.push('guangsuyun must have 4 featuredPlans in specialBrief')
  }
}

for (const b of brands) {
  if (!b.primaryAffiliateUrl || b.primaryAffiliateUrl.startsWith('https://https://')) {
    errors.push(`Invalid primaryAffiliateUrl on ${b.brandId}: ${b.primaryAffiliateUrl}`)
  }
}

for (const ev of evidence) {
  const diskPath = path.join(root, 'docs/public', ev.publicPath)
  if (!fs.existsSync(diskPath)) {
    errors.push(`Missing evidence image on disk: ${diskPath}`)
  }
  if (ev.webpPath) {
    const webpDiskPath = path.join(root, 'docs/public', ev.webpPath)
    if (!fs.existsSync(webpDiskPath)) {
      errors.push(`Missing evidence WebP on disk: ${webpDiskPath}`)
    }
  }
  if (!ev.width || !ev.height) {
    errors.push(`Missing width/height metadata on evidence: ${ev.evidenceId}`)
  }
}

if (errors.length > 0) {
  console.error('[validate-data] FAILED:')
  for (const e of errors) console.error('  -', e)
  process.exit(1)
}

console.log('[validate-data] PASS: 34 brands, 231 plans, 28 clients, 45 AI, 48 free, 40 short-drama, 24 evidence images verified.')
