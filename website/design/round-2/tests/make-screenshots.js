// Regenerates screenshots/ for Round 2 from ../index.html.  Run: NODE_PATH=$(npm root -g) node tests/make-screenshots.js
// "Before" pictures are Round 1's, in ../../round-1/screenshots/.
const { chromium } = require('playwright'); const path = require('path');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html'); const OUT = path.resolve(__dirname, '..', 'screenshots');
(async () => {
  const b = await chromium.launch();
  const open = async (p, h, opts = {}) => {
    await p.goto('about:blank'); await p.goto(FILE + h); await p.waitForTimeout(250);
    await p.evaluate((o) => { const s = document.querySelector('#study'); if (s) s.open = false; if (!document.getElementById('shot-css')) { const st = document.createElement('style'); st.id = 'shot-css'; st.textContent = '#study{visibility:hidden}'; document.head.appendChild(st); } for (const [k, v] of Object.entries(o)) window.__study.setOpt(k, v); }, opts);
    await p.waitForTimeout(120);
  };
  const full = (p, n) => p.screenshot({ path: `${OUT}/${n}.jpg`, fullPage: true, type: 'jpeg', quality: 82 });
  const view = (p, n) => p.screenshot({ path: `${OUT}/${n}.png` });
  for (const [tag, vp, mob] of [['desktop', { width: 1440, height: 900 }, false], ['phone', { width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, isMobile: mob, hasTouch: mob, deviceScaleFactor: mob ? 2 : 1 }); const p = await ctx.newPage();
    for (const r of ['home', 'accord', 'people', 'connect']) { await open(p, '#' + r); await full(p, `${tag}-${r}`); await view(p, `${tag}-${r}-first-view`); }
    await open(p, '#accord', { ah: 'b' }); await view(p, `${tag}-accord-headline-b`);
    await open(p, '#accord', { ah: 'c' }); await view(p, `${tag}-accord-headline-c`);
    await open(p, '#accord', { hd: 'b' }); await view(p, `${tag}-accord-lockup-header`);
    await open(p, '#people', { hd: 'b' }); await view(p, `${tag}-people-lockup-header`);
    await open(p, '#home', { co: 'b' }); await p.evaluate(() => document.querySelector('#company').scrollIntoView()); await p.waitForTimeout(150); await view(p, `${tag}-home-company-option-b`);
    await open(p, '#home', { hs: 'b' }); await view(p, `${tag}-home-sentence-current`);
    await ctx.close();
  }
  // 320 px
  { const ctx = await b.newContext({ viewport: { width: 320, height: 640 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }); const p = await ctx.newPage();
    for (const r of ['home', 'accord', 'people', 'connect']) { await open(p, '#' + r); await full(p, `w320-${r}`); }
    await open(p, '#accord', { hd: 'b' }); await view(p, 'w320-accord-lockup-header'); await ctx.close(); }
  await b.close(); console.log('ok');
})();
