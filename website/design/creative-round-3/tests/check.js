// Creative round 3 (refined original B): lab checks. Run:
//   cd /tmp/claude-0/s/457164069427/scratchpad/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node /home/user/cardinal/website/design/creative-round-3/tests/check.js
// Writes ../checks.json and ../checks.md. Headless Chromium only: no people, no assistive technology, no other browsers.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = path.resolve(__dirname, '..');
const C = JSON.parse(fs.readFileSync(path.join(ROOT, '..', 'creative-round-1', 'shared', 'content.json'), 'utf8'));
const norm = s => s.replace(/\s+/g, ' ').trim();
const strings = [];
(function walk(o, k) { if (typeof o === 'string') { if (k !== 'notes' && k !== 'source' && k !== 'key') strings.push(norm(o)); } else if (Array.isArray(o)) o.forEach(x => walk(x, k)); else if (o && typeof o === 'object') for (const [kk, v] of Object.entries(o)) walk(v, kk); })(C);
const corpus = strings.join(' | ');
const results = []; const log = (name, ok, detail) => { results.push({ name, ok, detail: detail || '' }); console.log((ok ? 'PASS' : 'FAIL'), name, detail || ''); };
const file = path.join(ROOT, 'index.html'), url = 'file://' + file;
const ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
async function visibleText(page) {
  return page.evaluate(() => {
    const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) {
      const n = w.currentNode, t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue;
      const el = n.parentElement; if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE'].includes(el.tagName)) continue;
      const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
      let hidden = false; for (let p = el; p; p = p.parentElement) { if (p.getAttribute('aria-hidden') === 'true') { hidden = true; break; } }
      out.push({ t, ariaHidden: hidden });
    }
    return out;
  });
}
async function sweep(page, vh) { const H = await page.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y <= H; y += vh * 0.7) { await page.evaluate(y => scrollTo(0, y), y); await page.waitForTimeout(110); } await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(1200); }
(async () => {
  const b = await chromium.launch({ args: ARGS });
  const html = fs.readFileSync(file, 'utf8'), kb = Math.round(fs.statSync(file).size / 1024);
  log('single file size under 2.5 MB', kb < 2560, kb + ' KB');
  log('no network references', !/(src|href)=["']https?:|url\(https?:|@import|fetch\(['"]http/.test(html), '');
  for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone'], [320, 640, 'narrow'], [1920, 1080, '1920'], [2560, 1440, '2560']]) {
    const ctx = await b.newContext({ viewport: { width: vw, height: vh } }), page = await ctx.newPage();
    const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    for (const r of ['#/', '#/accord']) {
      await page.goto(url + r); await page.reload(); await page.waitForTimeout(2500);
      const sw = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      log(`no horizontal scroll ${label} ${r}`, sw[0] <= sw[1] + 1, sw.join('/'));
      if (['desktop', 'phone'].includes(label)) {
        await sweep(page, vh);
        const texts = await visibleText(page);
        const bad = texts.filter(x => !x.ariaHidden && !corpus.includes(x.t) && !['Cardinal', 'Skip to content'].includes(x.t));
        log(`copy fidelity ${label} ${r}`, bad.length === 0, bad.length ? bad.slice(0, 5).map(x => `"${x.t.slice(0, 60)}"`).join('; ') : texts.length + ' text nodes, all approved');
        const must = r === '#/' ? [C.home.tagline, C.home.intro, C.home.cta, ...C.home.products.map(p => p.name), ...C.home.products.map(p => p.text), C.home.about[0], C.home.about[1], C.home.aboutCta] : [C.accord.headline, C.accord.lead, C.accord.cta, C.accord.closing, ...C.accord.groups.flatMap(g => g.items ? g.items.map(i => i.t) : [g.paragraph])];
        const all = norm(await page.evaluate(() => document.body.innerText));
        const missing = must.filter(m => !all.includes(norm(m)));
        log(`all approved copy present ${label} ${r}`, missing.length === 0, missing.length ? 'missing: ' + missing.slice(0, 3).map(m => m.slice(0, 50)).join('; ') : '');
        const ax = await page.evaluate(async src => { eval(src); return (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => v.id + ' x' + v.nodes.length); }, axeSrc);
        log(`axe ${label} ${r}`, ax.length === 0, ax.join(', '));
      }
    }
    log(`no script errors ${label}`, errs.length === 0, errs.slice(0, 3).join(' | '));
    await ctx.close();
  }
  // 200% text: 1440 wide viewport with a doubled root font size must still reflow
  { const ctx = await b.newContext({ viewport: { width: 720, height: 900 } }), page = await ctx.newPage(); await page.goto(url + '#/'); await page.addStyleTag({ content: 'html{font-size:200%!important}' }); await page.waitForTimeout(1800);
    const sw = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log('200% text, no horizontal scroll (720 px viewport)', sw[0] <= sw[1] + 1, sw.join('/')); await ctx.close(); }
  // reduced motion: nothing animates, the composed static alternative shows every product with its own image
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }), page = await ctx.newPage(); await page.goto(url + '#/'); await page.waitForTimeout(1800);
    const anim = await page.evaluate(() => document.getAnimations().filter(a => a.playState === 'running').length); log('reduced motion: no running animations', anim === 0, anim + ' running');
    const inl = await page.evaluate(() => [...document.querySelectorAll('.pcard')].map(c => !!c.querySelector('.slot')).every(Boolean)); log('reduced motion: every product card carries its own image', inl, '');
    const idx = await page.evaluate(() => { const n = document.querySelector('.sindex'); return !n || getComputedStyle(n).display === 'none'; }); log('reduced motion: floating index hidden (cards are inline)', idx, '');
    const h1 = await page.evaluate(() => (document.querySelector('h1') || {}).textContent); log('reduced motion: headline present', !!h1 && norm(h1).includes(C.home.tagline), h1 ? norm(h1) : 'none');
    await page.goto(url + '#/accord'); await page.waitForTimeout(800); log('reduced motion: Accord route shows at once', await page.evaluate(() => window.__b.route) === 'accord', '');
    await ctx.close(); }
  // keyboard, landmarks, index, Back
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); await p.goto(url + '#/'); await p.waitForTimeout(1500);
    await p.keyboard.press('Tab'); const first = await p.evaluate(() => { const e = document.activeElement; return e ? (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 40) : ''; });
    log('first Tab stop is a skip link', /skip/i.test(first), first);
    const lm = await p.evaluate(() => ({ main: !!document.querySelector('main'), nav: !!document.querySelector('nav'), footer: !!document.querySelector('footer'), h1: [...document.querySelectorAll('h1')].filter(h => h.getBoundingClientRect().height > 0).length }));
    log('landmarks and single visible h1', lm.main && lm.nav && lm.footer && lm.h1 === 1, JSON.stringify(lm));
    const eq = await p.evaluate(() => { const a = [...document.querySelectorAll('#products .plist a')], b2 = [...document.querySelectorAll('.sindex a')]; return { n: a.length, nn: b2.length, names: a.map(x => x.getAttribute('aria-label')).join('|') }; });
    log('five equal named product links in the portfolio list and in the index', eq.n === 5 && eq.nn === 5 && /Procurement/.test(eq.names), JSON.stringify(eq));
    const toProc = await p.evaluate(async () => { document.querySelector('#products .plist a[data-jump="4"]').click(); await new Promise(r => setTimeout(r, 3200)); return { active: window.__b.active, y: scrollY, top: document.querySelectorAll('.pcard')[4].getBoundingClientRect().top }; });
    log('Procurement is one click from the list', toProc.active === 4 && Math.abs(toProc.top) < 120, JSON.stringify(toProc));
    await p.keyboard.press('Tab'); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(500);
    const notBtn = await p.evaluate(() => [...document.querySelectorAll('.plain')].every(e => e.tagName !== 'A' && e.tagName !== 'BUTTON' && getComputedStyle(e).cursor === 'default'));
    log('actions without a real destination are plain text, not links or buttons', notBtn, '');
    const keyJump = await p.evaluate(async () => { const a = document.querySelectorAll('.sindex a')[2]; a.focus(); return document.activeElement === a; }); log('index links are focusable', keyJump, '');
    // go to Accord, then Back restores the exact place and the selected product
    await p.evaluate(() => { window.__b.jumpTo(1, true); }); await p.waitForTimeout(2600);
    const before = await p.evaluate(() => ({ y: scrollY, a: window.__b.active }));
    await p.click('.pcard--accord a[data-go]'); await p.waitForTimeout(4800);
    log('Accord route opens with its own page', await p.evaluate(() => window.__b.route) === 'accord', await p.evaluate(() => location.hash));
    await p.goBack(); await p.waitForTimeout(4800);
    const after = await p.evaluate(() => ({ y: scrollY, a: window.__b.active, r: window.__b.route }));
    log('Back restores scroll position and selected product', after.r === 'home' && Math.abs(after.y - before.y) < 4 && after.a === before.a, JSON.stringify({ before, after }));
    await ctx.close(); }
  await b.close();
  const pass = results.filter(r => r.ok).length;
  fs.writeFileSync(path.join(ROOT, 'checks.json'), JSON.stringify(results, null, 1));
  fs.writeFileSync(path.join(ROOT, 'checks.md'), `# Creative round 3: lab checks\n\n${pass} pass, ${results.length - pass} fail. Headless Chromium only; no people, no assistive technology, no other browsers.\n\n| Check | Result | Detail |\n|---|---|---|\n` + results.map(r => `| ${r.name} | ${r.ok ? 'pass' : '**FAIL**'} | ${r.detail.replace(/\|/g, '/')} |`).join('\n') + '\n');
  console.log(`\n${pass} pass, ${results.length - pass} fail`);
})();
