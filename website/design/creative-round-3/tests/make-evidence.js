// Evidence: same-width comparisons of the original B and the refined build, frame strips, and screen recordings.
//   cd /tmp/claude-0/s/457164069427/scratchpad/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node /home/user/cardinal/website/design/creative-round-3/tests/make-evidence.js
// Software-rendered headless Chromium: recordings look rougher than a real device. Not a substitute for device testing.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), EV = path.join(ROOT, 'evidence'), TMP = '/tmp/claude-0/s/457164069427/scratchpad/r3b/ev';
fs.mkdirSync(EV, { recursive: true }); fs.mkdirSync(TMP, { recursive: true });
const NEW = 'file://' + path.join(ROOT, 'index.html'), OLD = 'file://' + path.join(ROOT, '..', 'creative-round-1', 'direction-b', 'index.html');
const ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
(async () => {
  const b = await chromium.launch({ args: ARGS });
  // 1) same-width comparisons: the Accord product section, both builds, at each width, uncropped viewport
  for (const [w, h] of [[1440, 900], [1920, 1080], [2560, 1440], [390, 844], [320, 640]]) {
    for (const [tag, url] of [['original', OLD], ['refined', NEW]]) {
      const ctx = await b.newContext({ viewport: { width: w, height: h } }), p = await ctx.newPage(); await p.goto(url); await p.waitForTimeout(5800);
      if (tag === 'original') { await p.evaluate(() => window.__b.ensureAll()); await p.waitForTimeout(2500); }
      await p.evaluate(tag => { const c = document.querySelector('.pcard--accord'); const r = c.getBoundingClientRect(); const y = r.top + scrollY - (innerHeight - r.height) / 2 + (innerWidth < 761 ? 90 : 0); window.__t = y; scrollTo(0, y); }, tag);
      await p.waitForTimeout(3600);
      await p.screenshot({ path: path.join(TMP, `${w}-${tag}.png`) }); await ctx.close();
    }
  }
  // 2) frame strips
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); await p.goto(NEW);
  const shot = async n => p.screenshot({ path: path.join(TMP, n + '.png') });
  for (const [i, t] of [[0, 200], [1, 700], [2, 1100], [3, 1500], [4, 2500], [5, 4200]]) { await p.waitForTimeout(i === 0 ? t : t - [0, 200, 700, 1100, 1500, 2500][i]); await shot('load' + i); }
  await p.waitForTimeout(1500);
  const hy = await p.evaluate(() => document.querySelector('#products').offsetTop);
  for (let i = 0; i < 6; i++) { await p.evaluate(y => scrollTo(0, y), hy * (i / 5) - 0); await p.waitForTimeout(500); await shot('scroll' + i); }
  await p.evaluate(() => window.__b.jumpTo(0, true)); await p.waitForTimeout(2800);
  await p.evaluate(() => window.__b.setActive(1)); for (let i = 0; i < 6; i++) { await p.waitForTimeout(380); await shot('dissolve' + i); }
  await ctx.close();
  // 3) recordings (desktop and phone)
  for (const [name, w, h] of [['desktop', 1440, 900], ['phone', 390, 844]]) {
    const dir = path.join(TMP, 'rec-' + name); fs.rmSync(dir, { recursive: true, force: true });
    const c2 = await b.newContext({ viewport: { width: w, height: h }, recordVideo: { dir, size: { width: w, height: h } }, hasTouch: w < 500, isMobile: w < 500 }), q = await c2.newPage();
    await q.goto(NEW); await q.waitForTimeout(6500);
    await q.evaluate(() => { const y = document.querySelector('#products').offsetTop; window.scrollTo({ top: y, behavior: 'smooth' }); }); await q.waitForTimeout(3200);
    await q.click('#products .plist a[data-jump="4"]'); await q.waitForTimeout(4500);
    await q.evaluate(() => window.__b.setActive(2)); await q.waitForTimeout(2600);
    await q.evaluate(() => { document.querySelector('.pcard--accord').scrollIntoView({ behavior: 'smooth', block: 'center' }); }); await q.waitForTimeout(2600);
    await q.click('.pcard--accord a[data-go]'); await q.waitForTimeout(6200);
    await q.evaluate(() => scrollTo({ top: 1400, behavior: 'smooth' })); await q.waitForTimeout(2200);
    await q.goBack(); await q.waitForTimeout(6000);
    await c2.close();
  }
  await b.close();
})();
