// Regenerates screenshots/ from index.html. Run: NODE_PATH=$(npm root -g) node tests/make-screenshots.js
const { chromium } = require('playwright'); const path = require('path');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html'); const OUT = path.resolve(__dirname, '..', 'screenshots');
(async () => {
  const b = await chromium.launch();
  const open = async (p, h) => { await p.goto('about:blank'); await p.goto(FILE + h); await p.waitForTimeout(250); await p.evaluate(() => { const s = document.querySelector('#study'); if (s) s.open = false; if (!document.getElementById('shot-css')) { const st = document.createElement('style'); st.id = 'shot-css'; st.textContent = '#study{visibility:hidden}'; document.head.appendChild(st); } }); };
  const shot = (p, n, full) => p.screenshot({ path: `${OUT}/${n}.${full ? 'jpg' : 'png'}`, fullPage: !!full, ...(full ? { type: 'jpeg', quality: 82 } : {}) });
  const fill = async (p) => { await p.fill('#f-name', 'Sample Person'); await p.fill('#f-email', 'sample.person@example.com'); await p.fill('#f-msg', 'We would like to talk about how a chama could use Cardinal Accord.'); };
  for (const [tag, vp, mob] of [['desktop', { width: 1440, height: 900 }, false], ['phone', { width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, isMobile: mob, hasTouch: mob, deviceScaleFactor: mob ? 2 : 1 }); const p = await ctx.newPage();
    for (const r of ['home', 'accord', 'people', 'connect']) { await open(p, '#' + r); await shot(p, `${tag}-${r}`, true); }
    // Accord example open: member and treasurer views
    await open(p, '#accord'); await p.click('#demo-btn'); await p.waitForTimeout(200); await shot(p, `${tag}-accord-example-member`, true);
    await p.click('[data-view=treasurer]'); await p.waitForTimeout(200); await shot(p, `${tag}-accord-example-treasurer`, true);
    // Contact states
    await open(p, '#contact-accord'); await shot(p, `${tag}-contact-preselected`, true);
    await p.click('#send'); await p.waitForTimeout(250); await shot(p, `${tag}-contact-errors`);
    await fill(p); await p.click('#send'); await p.waitForTimeout(2200); await shot(p, `${tag}-contact-success`);
    for (const [o, n] of [['fail', 'not-sent'], ['unk', 'uncertain']]) {
      await open(p, '#contact-accord'); await p.evaluate(() => { document.querySelector('#study').open = true }); await p.evaluate((v) => { const e = document.querySelector('#s-out'); e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); }, o); await p.evaluate(() => { document.querySelector('#study').open = false });
      await fill(p); await p.click('#send'); await p.waitForTimeout(2600); await shot(p, `${tag}-contact-${n}`);
    }
    await ctx.close();
  }
  // Direct mobile entry (cold open of the Accord address) and route from Home on a phone
  { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    await open(p, '#accord'); await shot(p, 'phone-route-direct-accord');
    await open(p, '#home'); await shot(p, 'phone-route-1-home'); await p.click('.pitem:nth-child(2) h3 a'); await p.waitForTimeout(300); await shot(p, 'phone-route-2-accord-from-home'); await ctx.close(); }
  // Desktop with phone layout toggle and review notes
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
    await open(p, '#accord'); await p.evaluate(() => { document.querySelector('#study').open = true; document.getElementById('shot-css') && document.getElementById('shot-css').remove(); }); await p.click('[data-layout=phone]'); await p.evaluate(() => { document.querySelector('#study').open = false }); await shot(p, 'desktop-with-phone-layout');
    await open(p, '#accord'); await p.evaluate(() => window.__study.setReview(true)); await p.waitForTimeout(250); await shot(p, 'desktop-review-notes-accord', true);
    await open(p, '#home'); await p.evaluate(() => window.__study.setReview(true)); await p.waitForTimeout(250); await shot(p, 'desktop-review-notes-home', true); await ctx.close(); }
  await b.close(); console.log('ok');
})();
