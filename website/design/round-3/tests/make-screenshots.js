// Makes the screenshots used in the Round 3 handoff. Run: NODE_PATH=$(npm root -g) node make-screenshots.js [outdir]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = process.argv[2] || path.resolve(__dirname, '..', 'screenshots'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(); const hide = p => p.evaluate(() => { const s = document.querySelector('#study'); if (s) s.style.display = 'none' });
  // desktop, 1440
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
    await p.goto(FILE + '#home'); await hide(p); await p.screenshot({ path: path.join(OUT, '01-home-1440.png'), fullPage: true });
    await p.goto(FILE + '#trade'); await hide(p); await p.screenshot({ path: path.join(OUT, '02-trade-1440-closed.png'), fullPage: true });
    await p.click('#t-btn'); await p.click('#t-sell'); await p.waitForTimeout(80); await (await p.$('#d-t')).screenshot({ path: path.join(OUT, '03-trade-example-1440-refused.png') });
    await p.fill('#t-d', '5'); await p.click('#t-del'); await p.click('#t-pay'); await p.waitForTimeout(80); await (await p.$('#d-t')).screenshot({ path: path.join(OUT, '04-trade-example-1440-after.png') });
    await p.goto('about:blank'); await p.goto(FILE + '#procurement'); await hide(p); await p.screenshot({ path: path.join(OUT, '05-procurement-1440.png'), fullPage: true });
    await p.goto(FILE + '#trade'); await p.evaluate(() => { document.querySelector('#study').style.display = ''; window.__study.setReview(true) }); await p.waitForTimeout(100); await p.screenshot({ path: path.join(OUT, '06-trade-review-layer-1440.png') });
    await ctx.close() }
  // phone, 390, device scale 2
  { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await ctx.newPage();
    await p.goto(FILE + '#home'); await hide(p); await p.screenshot({ path: path.join(OUT, '07-home-390.png'), fullPage: true });
    let i = 8; for (const k of ['people', 'accord', 'connect', 'trade', 'procurement']) { await p.goto(FILE + '#' + k); await hide(p); await p.screenshot({ path: path.join(OUT, `${String(i++).padStart(2, '0')}-${k}-390-first-screen.png`) }) }
    await p.goto(FILE + '#trade'); await hide(p); await p.click('#t-btn'); await p.click('#t-sell'); await p.waitForTimeout(80); await (await p.$('#d-t')).screenshot({ path: path.join(OUT, '13-trade-example-390-refused.png') });
    await p.fill('#t-d', '5'); await p.click('#t-del'); await p.waitForTimeout(80); await (await p.$('#d-t')).screenshot({ path: path.join(OUT, '14-trade-example-390-after-delivery.png') });
    await p.goto(FILE + '#contact-trade'); await hide(p); await p.screenshot({ path: path.join(OUT, '15-contact-390.png'), fullPage: true });
    await ctx.close() }
  // 320
  { const ctx = await b.newContext({ viewport: { width: 320, height: 640 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await ctx.newPage();
    await p.goto(FILE + '#home'); await hide(p); await p.screenshot({ path: path.join(OUT, '16-home-320-first-screen.png') });
    await p.goto(FILE + '#procurement'); await hide(p); await p.screenshot({ path: path.join(OUT, '17-procurement-320-first-screen.png') });
    await ctx.close() }
  await b.close(); console.log(fs.readdirSync(OUT).length + ' screenshots in ' + OUT);
})();
