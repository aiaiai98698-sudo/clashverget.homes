#!/usr/bin/env node
import fs from 'node:fs'
import path from 'node:path'
import { chromium } from 'playwright'

const root = process.cwd()
const evJsonPath = path.join(root, 'data/evidence.json')
const evidence = JSON.parse(fs.readFileSync(evJsonPath, 'utf-8'))

function detectChrome() {
  const candidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium'
  ]
  for (const p of candidates) {
    if (fs.existsSync(p)) return p
  }
  return undefined
}

const executablePath = detectChrome()
const browser = await chromium.launch({
  headless: true,
  ...(executablePath ? { executablePath } : {})
})

try {
  const page = await browser.newPage()
  let totalPngBytes = 0
  let totalWebpBytes = 0

  for (const ev of evidence) {
    const srcRel = ev.publicPath.replace(/^\//, '')
    const pngPath = path.join(root, 'docs/public', srcRel)
    const webpRel = srcRel.replace(/\.(png|jpe?g)$/i, '.webp')
    const webpPath = path.join(root, 'docs/public', webpRel)

    const imgBuf = fs.readFileSync(pngPath)
    totalPngBytes += imgBuf.length
    const mimeType = /\.png$/i.test(srcRel) ? 'image/png' : 'image/jpeg'
    const dataUri = `data:${mimeType};base64,${imgBuf.toString('base64')}`

    const webpB64 = await page.evaluate(
      ({ uri, w, h }) =>
        new Promise((resolve, reject) => {
          const img = new Image()
          img.onload = () => {
            const canvas = document.createElement('canvas')
            canvas.width = w || img.naturalWidth
            canvas.height = h || img.naturalHeight
            const ctx = canvas.getContext('2d')
            ctx.drawImage(img, 0, 0, canvas.width, canvas.height)
            const out = canvas.toDataURL('image/webp', 0.85)
            resolve(out.split(',')[1])
          }
          img.onerror = reject
          img.src = uri
        }),
      { uri: dataUri, w: ev.width, h: ev.height }
    )

    const webpBuf = Buffer.from(webpB64, 'base64')
    fs.writeFileSync(webpPath, webpBuf)
    totalWebpBytes += webpBuf.length
    ev.webpPath = '/' + webpRel
    console.log(
      `${ev.evidenceId}: 原图 ${(imgBuf.length / 1024).toFixed(1)} KB -> WebP ${(webpBuf.length / 1024).toFixed(1)} KB`
    )
  }

  fs.writeFileSync(evJsonPath, JSON.stringify(evidence, null, 2) + '\n', 'utf-8')
  console.log(
    `Total PNG: ${(totalPngBytes / 1024 / 1024).toFixed(2)} MB -> WebP: ${(totalWebpBytes / 1024 / 1024).toFixed(2)} MB (${((1 - totalWebpBytes / totalPngBytes) * 100).toFixed(1)}% saved)`
  )
} finally {
  await browser.close()
}
