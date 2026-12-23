// Records a demo take with a visible cursor, captions and marked cuts. edit.py turns the take into an mp4.
//
//   const { record } = require('<this skill>/scripts/recorder.js')
//   record({ take: __dirname + '/take1', viewport: { width: 390, height: 844 } }, async ({ page, cut, caption, tap, type, scrollTo, hold }) => {
//     await cut('sign in', async () => { await page.goto('http://localhost:3000/...'); /* sign in */ })
//     await caption('1. Pick a plan'); await hold(2500)
//     await tap(page.getByRole('button', { name: 'Pay monthly' }))
//     await cut('loading', () => page.waitForURL(/payment/))
//   })
//
// Labels 'sign in' and 'manual' (a step the user does by hand, with HEADED=1) are cut from their first
// frame. Any other label keeps 0.3 seconds, so the viewer sees the tap that started the load.
//
// Needs Playwright. NODE_PATH points at any node_modules folder that has it:
//   NODE_PATH=<project>/node_modules node <script>.js      (HEADED=1 to watch)
// Uses your installed Chrome, or Playwright's own Chromium when Chrome isn't there.
// Writes <take>.webm, <take>.marks.json, and <take>-error.png when the flow throws.
const fs = require('fs'); const os = require('os'); const path = require('path'); const { chromium } = require('playwright')
const hold = (ms) => new Promise(r => setTimeout(r, ms))

const overlay = () => {
  if (window !== window.top) return
  const ready = () => {
    if (document.getElementById('__demo_cursor')) return
    const st = document.createElement('style'); st.textContent = `
      #__demo_cursor{position:fixed;left:0;top:0;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:rgba(17,24,39,.55);border:2px solid #fff;box-shadow:0 1px 6px rgba(0,0,0,.35);z-index:2147483647;pointer-events:none;transition:transform .5s cubic-bezier(.4,0,.2,1)}
      #__demo_cursor.pulse::after{content:'';position:absolute;inset:-12px;border-radius:50%;border:3px solid rgba(16,185,129,.9);animation:__demo_p .45s ease-out forwards}
      @keyframes __demo_p{from{transform:scale(.4);opacity:1}to{transform:scale(1.4);opacity:0}}
      #__demo_caption{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);width:max-content;max-width:86vw;box-sizing:border-box;text-align:center;background:rgba(17,24,39,.86);color:#fff;font:600 15px/1.3 -apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif;padding:10px 18px;border-radius:16px;z-index:2147483646;pointer-events:none}
      #__demo_caption.top{bottom:auto;top:20px}
      #__demo_caption:empty{display:none}`
    document.head.appendChild(st)
    const c = document.createElement('div'); c.id = '__demo_cursor'
    const [x, y] = JSON.parse(sessionStorage.getItem('__demo_pos') || '[200,200]')
    c.style.transition = 'none'; c.style.transform = `translate(${x}px,${y}px)`
    const cap = document.createElement('div'); cap.id = '__demo_caption'; cap.textContent = sessionStorage.getItem('__demo_caption') || ''
    document.body.append(c, cap); requestAnimationFrame(() => { c.style.transition = '' })
  }
  if (document.body) ready(); else document.addEventListener('DOMContentLoaded', ready)
  // Rails Turbo swaps the body on navigation, which removes the overlay.
  document.addEventListener('turbo:load', ready)
}

async function record({ take, viewport = { width: 390, height: 844 }, context = {} }, flow) {
  const phone = viewport.width < 600
  const headless = !process.env.HEADED
  const browser = await chromium.launch({ channel: 'chrome', headless }).catch(() => chromium.launch({ headless }))
  const raw = fs.mkdtempSync(path.join(os.tmpdir(), 'demo-'))
  // recordVideo ignores deviceScaleFactor: any size other than the viewport pads the frame grey.
  const ctx = await browser.newContext({ viewport, deviceScaleFactor: 2, isMobile: phone, hasTouch: phone, recordVideo: { dir: raw, size: viewport }, ...context })
  await ctx.addInitScript(overlay)
  const page = await ctx.newPage(); const t0 = Date.now(); const now = () => (Date.now() - t0) / 1000
  const marks = []; const cuts = []; const errs = []; let failed = null
  page.on('pageerror', e => errs.push('JS ' + e.message.slice(0, 200)))
  page.on('response', r => { if (r.status() >= 500) errs.push(`${r.status()} ${r.url().split('?')[0]}`) })

  const mark = (label) => marks.push({ t: now(), label })
  const caption = async (text) => {
    mark(text || 'caption off')
    await page.evaluate((t) => { sessionStorage.setItem('__demo_caption', t); const c = document.getElementById('__demo_caption'); if (c) c.textContent = t }, text)
  }
  const cut = async (label, fn) => {
    const s = now(); await fn(); await page.waitForLoadState('load'); await page.waitForLoadState('networkidle', { timeout: 10000 }).catch(() => {}); await hold(400)
    cuts.push({ s, e: now(), label })
  }
  const center = async (loc) => {
    await loc.waitFor({ state: 'visible' }); let b = await loc.boundingBox()
    if (b.y < 80 || b.y + b.height > viewport.height - 110) {
      await loc.evaluate(e => e.scrollIntoView({ block: 'center', behavior: 'smooth' })); await hold(900); b = await loc.boundingBox()
    }
    return [Math.round(b.x + b.width / 2), Math.round(b.y + b.height / 2)]
  }
  const point = async (loc) => {
    const [x, y] = await center(loc)
    await page.evaluate(([x, y]) => { sessionStorage.setItem('__demo_pos', JSON.stringify([x, y])); const c = document.getElementById('__demo_cursor'); if (c) c.style.transform = `translate(${x}px,${y}px)`; const cap = document.getElementById('__demo_caption'); if (cap) cap.classList.toggle('top', y > innerHeight - 110) }, [x, y])
    await hold(520); return [x, y]
  }
  const tap = async (loc) => {
    const [x, y] = await point(loc)
    await page.evaluate(() => { const c = document.getElementById('__demo_cursor'); if (c) { c.classList.remove('pulse'); void c.offsetWidth; c.classList.add('pulse') } }); await hold(160)
    if (phone) await page.touchscreen.tap(x, y); else await page.mouse.click(x, y)
  }
  const type = async (loc, text) => { await tap(loc); await loc.pressSequentially(text, { delay: 60 }) }
  const scrollTo = async (y) => { await page.evaluate((y) => window.scrollTo({ top: y, behavior: 'smooth' }), y); await hold(1000) }

  // The video starts a moment after the page does. A green screen that ends at a known time lets
  // edit.py line the two clocks up. It is trimmed from the finished video.
  await page.evaluate(() => { document.documentElement.style.background = 'rgb(0,255,0)' }); await hold(700)
  await page.evaluate(() => { document.documentElement.style.background = '#fff' }); const sync = now(); await hold(200)
  const start = now()

  try { await flow({ page, cut, caption, point, tap, type, scrollTo, hold, mark }) } catch (e) {
    failed = e; await page.screenshot({ path: `${take}-error.png` }).catch(() => {})
  }
  mark('end')
  fs.writeFileSync(`${take}.marks.json`, JSON.stringify({ viewport, sync, start, marks, cuts, errs }, null, 1))
  const video = page.video(); await ctx.close(); await video.saveAs(`${take}.webm`); await browser.close(); fs.rmSync(raw, { recursive: true, force: true })
  console.log(`saved ${take}.webm`, 'page errors:', errs.length ? errs : 'none')
  if (failed) { console.error('FLOW FAILED:', failed.message.split('\n')[0]); process.exitCode = 1 }
}

module.exports = { record }
