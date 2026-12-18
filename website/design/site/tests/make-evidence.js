// Evidence for the site study (software-rendered Chromium; lab evidence, not device evidence).
//   node make-evidence.js <out-dir>   -> PNGs + webm in <out-dir>/raw ; convert.py then makes the JPEG sheets and mp4s.
const L = require('./lib.js'); const fs = require('fs'), path = require('path');
const OUT = path.resolve(process.argv[2] || path.join(L.ROOT, 'evidence', '_raw')); fs.mkdirSync(OUT, { recursive: true });
const R3 = 'file://' + path.join(L.ROOT, '..', 'creative-round-3', 'index.html');
const only = process.argv[3] || 'all';
const shot = (p, name, o = {}) => p.screenshot({ path: path.join(OUT, name + '.png'), ...o });
(async () => {
  const b = await L.launch();
  // 1. settled mobile views: every product x 320/390 x text size x how we got there
  if (only === 'all' || only === 'mobile') for (const w of [320, 390]) for (const big of [false, true]) for (const [i, key] of L.KEYS.entries()) for (const how of ['selected', 'direct', 'back']) {
    const p = await L.open(b, { w, h: w === 320 ? 640 : 844, hash: how === 'direct' ? 'products' : '', wait: 4800, touch: true });
    if (big) { await p.addStyleTag({ content: 'html{font-size:200%!important}' }); await p.waitForTimeout(900); }
    if (how === 'selected') { await p.evaluate(() => document.querySelector('#stage').scrollIntoView()); await p.waitForTimeout(500); await L.tap(p, `.sindex a[data-jump="${i}"]`).catch(() => { }); }
    else if (how === 'direct') await p.evaluate(i => window.__b.jumpTo(i, true), i);
    else { await p.evaluate(i => window.__b.jumpTo(i, true), i); await p.waitForTimeout(1500); await L.tap(p, `.pcard--${key} .pname a`).catch(() => { }); await p.waitForTimeout(4200); await p.goBack(); }
    await p.waitForTimeout(3600); await shot(p, `m-${w}-${big ? 'txt200' : 'txt100'}-${how}-${key}`); await p.ctx.close();
  }
  // 2. Connect seam: round 3 (before) and this site (after) at 1440, then every plate at 1920 and 2560
  if (only === 'all' || only === 'seam') {
    for (const [label, url] of [['before', R3 + '#/'], ['after', L.URL + '#/']]) {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); await p.goto(url); await p.waitForTimeout(5200);
      await p.evaluate(() => window.__b.jumpTo(2, true)); await p.waitForTimeout(3200); await shot(p, `seam-1440-${label}`); await ctx.close();
    }
    for (const [vw, vh] of [[1920, 1080], [2560, 1440]]) {
      const ctx = await b.newContext({ viewport: { width: vw, height: vh } }), p = await ctx.newPage(); await p.goto(L.URL + '#/'); await p.waitForTimeout(5200);
      await shot(p, `wide-${vw}-home-hero`);
      for (const [i, key] of L.KEYS.entries()) { await p.evaluate(i => window.__b.jumpTo(i, true), i); await p.waitForTimeout(2800); await shot(p, `wide-${vw}-stage-${key}`); }
      await p.evaluate(() => document.querySelector('#company').scrollIntoView()); await p.waitForTimeout(1800); await shot(p, `wide-${vw}-company`);
      for (const key of L.KEYS) { await p.evaluate(k => { location.hash = '#/products/' + k; }, key); await p.waitForTimeout(4800); await shot(p, `wide-${vw}-page-${key}-top`);
        await p.evaluate(() => scrollTo(0, document.body.scrollHeight * 0.55)); await p.waitForTimeout(1800); await shot(p, `wide-${vw}-page-${key}-mid`);
        await p.evaluate(() => { location.hash = '#/'; }); await p.waitForTimeout(3600); }
      await ctx.close();
    }
  }
  // 3. Contact states and Privacy
  if (only === 'all' || only === 'contact') {
    const FILL = async p => { await p.fill('#name', 'Amina Otieno'); await p.fill('#email', 'amina@example.co.ke'); await p.fill('#org', 'Kilimani Distributors'); await p.fill('#message', 'We would like to understand how Cardinal can help us.'); };
    for (const [w, h, tag] of [[1440, 900, 'd'], [390, 844, 'p']]) {
      const o = { w, h, touch: w < 800 };
      let p = await L.open(b, { ...o, hash: 'contact?topic=procurement&from=procurement', wait: 1800 }); await shot(p, `contact-${tag}-1-open-product`, { fullPage: true });
      await p.click('#send'); await p.waitForTimeout(600); await shot(p, `contact-${tag}-2-missing`, { fullPage: true });
      await p.fill('#name', 'Amina Otieno'); await p.waitForTimeout(300); await shot(p, `contact-${tag}-3-recovering`, { fullPage: true }); await p.ctx.close();
      p = await L.open(b, { ...o, hash: 'contact?topic=accord&from=accord', wait: 1500 }); await FILL(p); await p.click('#send'); await p.waitForTimeout(400); await shot(p, `contact-${tag}-4-sending`, { fullPage: true });
      await p.waitForTimeout(1800); await shot(p, `contact-${tag}-5-confirmed-about`); await p.ctx.close();
      p = await L.open(b, { ...o, hash: 'contact', wait: 1500 }); await FILL(p); await p.click('#send'); await p.waitForTimeout(2200); await shot(p, `contact-${tag}-6-confirmed-general`); await p.ctx.close();
      for (const [m, n] of [['fail', '7-not-sent'], ['uncertain', '8-uncertain']]) { p = await L.open(b, { ...o, hash: 'contact?topic=connect&from=connect', qs: '?sim=' + m, wait: 1500 }); await FILL(p); await p.click('#send'); await p.waitForTimeout(2200); await shot(p, `contact-${tag}-${n}`, { fullPage: true }); await p.ctx.close(); }
      p = await L.open(b, { ...o, hash: 'privacy', wait: 1500 }); await shot(p, `privacy-${tag}`, { fullPage: true }); await p.ctx.close();
      p = await L.open(b, { ...o, hash: 'nowhere', wait: 1500 }); await shot(p, `notfound-${tag}`); await p.ctx.close();
    }
  }
  // 4. The first acceptance journey, recorded
  if (only === 'all' || only === 'journey') for (const [w, h, tag] of [[1440, 900, 'desktop-1440x900'], [390, 844, 'phone-390x844']]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 800, isMobile: w < 800, recordVideo: { dir: path.join(OUT, 'vid-' + tag), size: { width: w, height: h } } });
    const p = await ctx.newPage(); await p.goto(L.URL + '#/'); const wait = ms => p.waitForTimeout(ms);
    await wait(4800);                                                       // the opening
    await p.evaluate(() => scrollTo({ top: innerHeight * 0.9, behavior: 'smooth' })); await wait(2200);   // first scroll: Our products
    await p.evaluate(() => document.querySelector('#stage').scrollIntoView({ behavior: 'smooth' })); await wait(1800);
    await L.tap(p, '.sindex a[data-jump="4"]'); await wait(3200);            // choose Procurement from the selector
    await L.tap(p, '.pcard--procurement .pname a'); await wait(4200);         // open its page
    await p.evaluate(() => scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' })); await wait(2200);
    await p.click('#view-p-procurement .closing .btn'); await wait(3000);   // Ask about Procurement
    await p.click('#send'); await wait(1800);                               // empty submit: the summary
    await p.fill('#name', 'Amina Otieno'); await wait(900);                 // recover
    await p.fill('#email', 'amina@example.co.ke'); await wait(500); await p.fill('#message', 'We want a clear record from tender to contract.'); await wait(900);
    await p.click('#send'); await wait(3000);                               // confirmed
    await p.click('#backlink2'); await wait(3600);                          // back to the product
    await p.goBack(); await wait(3000); await p.goBack(); await wait(3000); await p.goBack(); await wait(4000);   // history back to Home on Procurement
    await ctx.close();
  }
  await b.close(); console.log('evidence in', OUT);
})();
