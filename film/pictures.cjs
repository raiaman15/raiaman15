// Remakes the pictures taken from the film: the two opening pictures, one for each layer and the link preview.
// Run it from the repository root after the models or the first view changed (needs Playwright and Pillow):
//   python -m http.server 8123 &  node film/pictures.cjs
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), { writeFileSync } = require('fs')
const PAGE = 'http://localhost:8123/index.html', GL = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
const PREVIEW = '.site-header,.rail,.controls,.hint,.floor,.stage::before{display:none!important}.title{bottom:44px}h1{font-size:74px}.title p{font-size:24px}'

async function open(browser, width, height, deviceScaleFactor) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor })
  await page.goto(PAGE)
  await page.waitForFunction(() => window.stackFilm?.ready, null, { timeout: 60000 })
  return page
}

/** Transparent, so that the page's own background shows behind it. */
async function opening(browser, name, ...size) {
  const page = await open(browser, ...size)
  const url = await page.evaluate(() => { stackFilm.freeze(); stackFilm.at(0, 0); return stackFilm.renderer.domElement.toDataURL('image/png') })
  writeFileSync(`/tmp/${name}.png`, Buffer.from(url.split(',')[1], 'base64'))
}

/** Every layer alone, for the page without 3D. */
async function panels(browser) {
  const page = await open(browser, 1280, 1002, 1)
  const pictures = await page.evaluate(() => {
    stackFilm.freeze()
    return stackFilm.acts.filter(act => act.beats).map(act => {
      stackFilm.still(act.i); stackFilm.freeze()
      return [act.name, stackFilm.renderer.domElement.toDataURL('image/png')]
    })
  })
  for (const [name, url] of pictures) writeFileSync(`/tmp/panel-${name}.png`, Buffer.from(url.split(',')[1], 'base64'))
}

async function preview(browser) {
  const page = await open(browser, 1200, 630, 1)
  await page.addStyleTag({ content: PREVIEW })
  await page.evaluate(() => { stackFilm.freeze(); stackFilm.at(0); stackFilm.freeze() })
  await page.waitForTimeout(900)
  await page.screenshot({ path: '/tmp/og-image.png' })
}

const SAVE = `
from glob import glob
from PIL import Image
for file in glob('/tmp/panel-*.png'):
    Image.open(file).save(f'assets/img/stack/{file[11:-4]}.webp', quality=86, method=6)
Image.open('/tmp/start.png').save('assets/film/start.webp', quality=84, method=6)
tall = Image.open('/tmp/start-tall.png'); w, h = tall.size; top = int(h * .45) - w // 2
tall.crop((0, top, w, top + w)).save('assets/film/start-tall.webp', quality=84, method=6)
Image.open('/tmp/og-image.png').convert('RGB').quantize(256).save('assets/img/og-image.png', optimize=True)`

;(async () => {
  const browser = await chromium.launch({ args: GL })
  await Promise.all([opening(browser, 'start', 1600, 1000, 1), opening(browser, 'start-tall', 450, 975, 1.75), panels(browser), preview(browser)])
  await browser.close()
  execFileSync('python3', ['-c', SAVE], { stdio: 'inherit' })
})()
