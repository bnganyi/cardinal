// Uniform checks for the three creative directions. Run:
//   cd /tmp/claude-0/s/457164069427/scratchpad/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node /home/user/cardinal/website/design/creative-round-1/tests/check.js [a b c]
// Writes ../checks.json and ../checks.md. Lab checks only: no people, no assistive technology, one browser.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = path.resolve(__dirname, '..');
const C = JSON.parse(fs.readFileSync(path.join(ROOT, 'shared', 'content.json'), 'utf8'));
const norm = s => s.replace(/\s+/g, ' ').trim();
// allowed corpus = every string in content.json (except notes/source) + the mark
const strings = [];
(function walk(o, k) { if (typeof o === 'string') { if (k !== 'notes' && k !== 'source' && k !== 'key') strings.push(norm(o)); } else if (Array.isArray(o)) o.forEach(x => walk(x, k)); else if (o && typeof o === 'object') for (const [kk, v] of Object.entries(o)) walk(v, kk); })(C);
const corpus = strings.join(' | ');
const dirs = (process.argv.slice(2).length ? process.argv.slice(2) : ['a', 'b', 'c']);
const results = []; const log = (d, name, ok, detail) => { results.push({ dir: d, name, ok, detail: detail || '' }); console.log((ok ? 'PASS' : 'FAIL'), d, name, detail || ''); };
const ROUTES = ['#/', '#/accord'];
async function visibleText(page) {
  return page.evaluate(() => {
    const out = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) {
      const n = w.currentNode; const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue;
      const el = n.parentElement; if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE'].includes(el.tagName)) continue;
      const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
      let hidden = false; for (let p = el; p; p = p.parentElement) { if (p.getAttribute('aria-hidden') === 'true') { hidden = true; break; } }
      out.push({ t, tag: el.tagName, ariaHidden: hidden });
    }
    return out;
  });
}
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const d of dirs) {
    const file = path.join(ROOT, 'direction-' + d, 'index.html'); if (!fs.existsSync(file)) { log(d, 'exists', false, 'missing'); continue; }
    const url = 'file://' + file; const kb = Math.round(fs.statSync(file).size / 1024);
    log(d, 'single file size', kb < 2600, kb + ' KB');
    log(d, 'no network references', !/(src|href)=["']https?:|url\(https?:|@import|fetch\(['"]http/.test(fs.readFileSync(file, 'utf8')), '');
    for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone'], [320, 640, 'narrow']]) {
      const ctx = await b.newContext({ viewport: { width: vw, height: vh } }); const page = await ctx.newPage();
      const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      for (const r of ROUTES) {
        await page.goto(url + r); await page.reload(); await page.waitForTimeout(2500);
        const sw = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
        log(d, `no horizontal scroll ${label} ${r}`, sw[0] <= sw[1] + 1, sw.join('/'));
        if (label !== 'narrow') {
          // scroll through so lazy/reveal content exists, then read text
          const H = await page.evaluate(() => document.documentElement.scrollHeight);
          for (let y = 0; y <= H; y += vh * 0.7) { await page.evaluate(y => window.scrollTo(0, y), y); await page.waitForTimeout(120); }
          await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(1500);
          const texts = await visibleText(page);
          const bad = texts.filter(x => !x.ariaHidden && !corpus.includes(x.t) && !['Cardinal', 'Skip to content'].includes(x.t));
          log(d, `copy fidelity ${label} ${r}`, bad.length === 0, bad.length ? bad.slice(0, 5).map(x => `"${x.t.slice(0, 60)}"`).join('; ') : texts.length + ' text nodes, all approved');
          const must = r === '#/' ? [C.home.tagline, C.home.intro, C.home.cta, ...C.home.products.map(p => p.name), ...C.home.products.map(p => p.text), C.home.about[0], C.home.about[1], C.home.aboutCta] : [C.accord.headline, C.accord.lead, C.accord.cta, C.accord.closing, ...C.accord.groups.flatMap(g => g.items ? g.items.map(i => i.t) : [g.paragraph])];
          const all = norm(await page.evaluate(() => document.body.innerText));
          const missing = must.filter(m => !all.includes(norm(m)));
          log(d, `all approved copy present ${label} ${r}`, missing.length === 0, missing.length ? 'missing: ' + missing.slice(0, 3).map(m => m.slice(0, 50)).join('; ') : '');
          const ax = await page.evaluate(async src => { eval(src); return (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => v.id + ' x' + v.nodes.length); }, axeSrc);
          log(d, `axe ${label} ${r}`, ax.length === 0, ax.join(', '));
        }
      }
      log(d, `no script errors ${label}`, errs.length === 0, errs.slice(0, 3).join(' | '));
      await ctx.close();
    }
    // reduced motion: nothing animates; page still has content
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }); const page = await ctx.newPage();
    await page.goto(url + '#/'); await page.waitForTimeout(1500);
    const anim = await page.evaluate(() => document.getAnimations().filter(a => a.playState === 'running' && !(a.effect && a.effect.getTiming && a.effect.getTiming().iterations === 1 && a.effect.getTiming().duration < 400)).length);
    log(d, 'reduced motion: no running CSS animations beyond short fades', anim === 0, anim + ' running');
    const h1 = await page.evaluate(() => (document.querySelector('h1') || {}).textContent);
    log(d, 'reduced motion: headline present', !!h1 && norm(h1).includes(C.home.tagline), h1 ? norm(h1) : 'none');
    await ctx.close();
    // landmarks / skip link / focus
    const ctx2 = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p2 = await ctx2.newPage(); await p2.goto(url + '#/'); await p2.waitForTimeout(1200);
    await p2.keyboard.press('Tab'); const first = await p2.evaluate(() => { const e = document.activeElement; return e ? (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 40) : ''; });
    log(d, 'first Tab stop is a skip link', /skip/i.test(first), first);
    const lm = await p2.evaluate(() => ({ main: !!document.querySelector('main'), nav: !!document.querySelector('nav'), footer: !!document.querySelector('footer'), h1: [...document.querySelectorAll('h1')].filter(h => h.getBoundingClientRect().height > 0).length }));
    log(d, 'landmarks and single h1', lm.main && lm.nav && lm.footer && lm.h1 === 1, JSON.stringify(lm));
    await ctx2.close();
  }
  await b.close();
  const pass = results.filter(r => r.ok).length;
  fs.writeFileSync(path.join(ROOT, 'checks.json'), JSON.stringify(results, null, 1));
  let md = `# Creative round 1: uniform lab checks\n\n${pass} pass, ${results.length - pass} fail. Headless Chromium only; no people, no assistive technology, no other browsers.\n\n| Direction | Check | Result | Detail |\n|---|---|---|---|\n` + results.map(r => `| ${r.dir.toUpperCase()} | ${r.name} | ${r.ok ? 'pass' : '**FAIL**'} | ${r.detail.replace(/\|/g, '/')} |`).join('\n') + '\n';
  fs.writeFileSync(path.join(ROOT, 'checks.md'), md);
  console.log(`\n${pass} pass, ${results.length - pass} fail`);
})();
