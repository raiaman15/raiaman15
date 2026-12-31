// Takes a picture of every [data-print] in art/prints/<plate>.html, then art/prints/pack.py puts those of one plate on one sheet.
//   node art/prints/shoot.cjs [plate ...]
const { chromium } = require('playwright')
const fs = require('fs'), os = require('os'), path = require('path')

;(async () => {
  const here = __dirname, out = fs.mkdtempSync(path.join(os.tmpdir(), 'prints-'))
  const plates = process.argv.length > 2 ? process.argv.slice(2) : fs.readdirSync(here).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5))
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1500, height: 1000 } })
  for (const plate of plates) {
    await page.goto(`file://${here}/${plate}.html`)
    await page.evaluate(() => document.fonts.ready)
    fs.mkdirSync(path.join(out, plate))
    for (const el of await page.$$('[data-print]')) await el.screenshot({ path: path.join(out, plate, `${await el.getAttribute('data-print')}.png`) })
  }
  await browser.close()
  require('child_process').execFileSync('python3', [path.join(here, 'pack.py'), out], { stdio: 'inherit' })
  fs.rmSync(out, { recursive: true })
})()
