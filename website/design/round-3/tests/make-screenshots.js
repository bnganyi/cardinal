// Makes the screenshots used in the Round 3 handoffs. Run: NODE_PATH=$(npm root -g) node make-screenshots.js [outdir]
// "base-" pictures are the default (baseline) view. "prop-" pictures have Proposals switched on, so every proposal carries its label.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = process.argv[2] || path.resolve(__dirname, '..', 'screenshots'); fs.mkdirSync(OUT, { recursive: true });
for (const f of fs.readdirSync(OUT)) if (/\.png$/.test(f)) fs.unlinkSync(path.join(OUT, f));
(async () => {
  const b = await chromium.launch(); const hide = p => p.evaluate(() => { const s = document.querySelector('#study'); if (s) s.style.display = 'none' });
  const go = async (p, hash, prop) => { await p.goto('about:blank'); await p.goto(FILE + hash); await p.evaluate(v => window.__study.setOpt('proposals', v ? 'on' : 'off'), !!prop); await hide(p); await p.waitForTimeout(60) };
  const shot = async (p, name, opt = {}) => p.screenshot({ path: path.join(OUT, name + '.png'), fullPage: !!opt.full });
  const el = async (p, sel, name) => (await p.$(sel)).screenshot({ path: path.join(OUT, name + '.png') });
  // desktop, 1440
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 }); const p = await ctx.newPage();
    await go(p, '#home'); await shot(p, 'base-01-home-1440', { full: true });
    await go(p, '#people'); await shot(p, 'base-02-people-1440', { full: true });
    await go(p, '#accord'); await p.click('#a-btn'); await p.waitForTimeout(60); await el(p, '#d-a', 'base-03-accord-example-1440');
    await go(p, '#trade'); await p.click('#t-btn'); await p.click('#t-sell'); await p.waitForTimeout(80); await el(p, '#d-t', 'base-04-trade-example-refused-1440');
    await p.fill('#t-d', '5'); await p.click('#t-del'); await p.click('#t-pay'); await p.waitForTimeout(80); await el(p, '#d-t', 'base-05-trade-example-after-1440');
    await go(p, '#procurement'); await shot(p, 'base-06-procurement-1440', { full: true });
    await go(p, '#accord'); await shot(p, 'base-08-accord-1440', { full: true });
    await go(p, '#connect'); await shot(p, 'base-09-connect-1440', { full: true });
    await go(p, '#accord', true); await p.click('#a-btn'); await p.waitForTimeout(60); await el(p, '#d-a', 'prop-02-accord-example-before-1440'); await p.click('[data-stage=after]'); await p.waitForTimeout(60); await el(p, '#d-a', 'prop-03-accord-example-after-1440');
    await go(p, '#trade', true); await p.click('#t-btn'); await p.click('#t-sell'); await p.waitForTimeout(80); await el(p, '#d-t', 'prop-04-trade-example-1440');
    // enquiry: delivery uncertain, both views
    for (const prop of [false, true]) { await go(p, '#contact-accord', prop); await p.evaluate(() => { document.querySelector('#s-out').value = 'unk' }); await p.fill('#f-name', 'A Tester'); await p.fill('#f-email', 'a@example.com'); await p.fill('#f-msg', 'A short test message here.'); await p.click('#send'); await p.waitForSelector('#status:not([hidden])', { timeout: 8000 }); await el(p, '#status', (prop ? 'prop-05' : 'base-07') + '-enquiry-uncertain-1440') }
    await go(p, '#trade'); await p.evaluate(() => { document.querySelector('#study').style.display = ''; window.__study.setReview(true) }); await p.waitForTimeout(100); await shot(p, 'rev-01-trade-review-layer-1440');
    await ctx.close() }
  // phone, 390, device scale 2
  { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await ctx.newPage();
    await go(p, '#home'); await shot(p, 'base-ph-01-home-390', { full: true });
    let i = 2; for (const k of ['people', 'accord', 'connect', 'trade', 'procurement']) { await go(p, '#' + k); await shot(p, `base-ph-${String(i++).padStart(2, '0')}-${k}-390-first-screen`) }
    await go(p, '#trade'); await p.click('#t-btn'); await p.click('#t-sell'); await p.waitForTimeout(80); await el(p, '#d-t', 'base-ph-07-trade-example-refused-390');
    await p.fill('#t-d', '5'); await p.click('#t-del'); await p.waitForTimeout(80); await el(p, '#d-t', 'base-ph-08-trade-example-after-delivery-390');
    await go(p, '#contact-trade'); await shot(p, 'base-ph-09-contact-390', { full: true });
    await go(p, '#accord', true); await p.click('#a-btn'); await p.click('[data-stage=after]'); await p.waitForTimeout(60); await el(p, '#d-a', 'prop-ph-01-accord-example-after-390');
    await go(p, '#accord'); await shot(p, 'base-ph-10-accord-390', { full: true });
    await go(p, '#connect'); await shot(p, 'base-ph-11-connect-390', { full: true });
    await ctx.close() }
  // 320
  { const ctx = await b.newContext({ viewport: { width: 320, height: 640 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const p = await ctx.newPage();
    await go(p, '#home'); await shot(p, 'base-320-01-home-first-screen');
    await go(p, '#procurement'); await shot(p, 'base-320-02-procurement-first-screen');
    await go(p, '#accord', true); await p.click('#a-btn'); await p.waitForTimeout(60); await el(p, '#d-a', 'prop-320-01-accord-example');
    await ctx.close() }
  await b.close(); console.log(fs.readdirSync(OUT).length + ' screenshots in ' + OUT);
})();
