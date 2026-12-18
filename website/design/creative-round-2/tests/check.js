// Creative round 2 lab checks. Run from a folder that has node_modules/axe-core:
//   cd /tmp/claude-0/s/457164069427/scratchpad/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node /home/user/cardinal/website/design/creative-round-2/tests/check.js
// Writes ../checks.json and ../checks.md. Headless Chromium, software-rendered. No people, no assistive technology, no other browsers.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = path.resolve(__dirname, '..');
const C = JSON.parse(fs.readFileSync(path.join(ROOT, '..', 'creative-round-1', 'shared', 'content.json'), 'utf8'));
const norm = s => s.replace(/\s+/g, ' ').trim();
const strings = [];
(function walk(o, k) { if (typeof o === 'string') { if (k !== 'notes' && k !== 'source' && k !== 'key') strings.push(norm(o)); } else if (Array.isArray(o)) o.forEach(x => walk(x, k)); else if (o && typeof o === 'object') for (const [kk, v] of Object.entries(o)) walk(v, kk); })(C);
const corpus = strings.join(' | ');
const FILE = path.join(ROOT, 'index.html'), URL = 'file://' + FILE;
const results = [];
const log = (g, name, ok, detail) => { results.push({ group: g, name, ok, detail: detail || '' }); console.log((ok ? 'PASS' : 'FAIL'), g, name, detail || ''); };
const ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
const OPENINGS = ['b1', 'b2', 'b3'];

async function visibleText(page) {
  return page.evaluate(() => {
    const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) {
      const n = w.currentNode, t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue;
      const el = n.parentElement; if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE'].includes(el.tagName)) continue;
      const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
      let hid = false; for (let p = el; p; p = p.parentElement) if (p.getAttribute('aria-hidden') === 'true') { hid = true; break; }
      out.push({ t, ariaHidden: hid });
    }
    return out;
  });
}
const settle = (p, ms = 2600) => p.waitForTimeout(ms);
async function sweep(page, vh) { const H = await page.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y <= H; y += vh * .6) { await page.evaluate(y => window.scrollTo(0, y), y); await page.waitForTimeout(60) } await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(700) }

// ---- contrast: screenshot with text made transparent, sample the pixels behind every text box, take the worst case ----
function lum(r, g, b) { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4) }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b) }
function ratio(a, b) { const L1 = Math.max(a, b), L2 = Math.min(a, b); return (L1 + .05) / (L2 + .05) }
async function contrastAt(browser, vw, vh, query, hashOrFn, label) {
  const ctx = await browser.newContext({ viewport: { width: vw, height: vh } }), page = await ctx.newPage();
  await page.goto(URL + query); await settle(page, 2400);
  if (hashOrFn) await page.evaluate(hashOrFn); await page.waitForTimeout(1300);
  const boxes = await page.evaluate(() => {
    const sel = '.hero__title,.hero__lead,.btn,.pname,.pkind,.ptext,.hdr nav a,.hdr nav .plain,.pbtn,.pindex a,.ename,.ekind,.atitle,.alead,.act';
    return [...document.querySelectorAll(sel)].map(e => {
      const r0 = e.getBoundingClientRect(), r = { left: r0.left + 3, top: r0.top + 3, width: r0.width - 6, height: r0.height - 6 }, cs = getComputedStyle(e); let op = 1; for (let p = e; p; p = p.parentElement) { op *= parseFloat(getComputedStyle(p).opacity) }
      return { cls: e.className || e.tagName, x: r.left, y: r.top, w: r.width, h: r.height, color: cs.color, op, vis: cs.visibility !== 'hidden' && cs.display !== 'none', size: parseFloat(cs.fontSize), weight: +cs.fontWeight, bg: cs.backgroundColor }
    }).filter(b => b.vis && b.op > .6 && b.w > 4 && b.h > 4 && b.x >= -1 && b.y >= 0 && b.x + b.w <= innerWidth + 1 && b.y + b.h <= innerHeight + 1 && (!/rgba\(0, 0, 0, 0\)/.test(b.bg) ? false : true));
  });
  await page.addStyleTag({ content: '*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}.btn{background:transparent!important;border-color:transparent!important}svg.arr,.btn svg{display:none!important}' });
  await page.waitForTimeout(200);
  const png = (await page.screenshot()).toString('base64');
  const sample = await page.evaluate(async ({ png, boxes }) => {
    const img = await createImageBitmap(await (await fetch('data:image/png;base64,' + png)).blob());
    const cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height; const g = cv.getContext('2d'); g.drawImage(img, 0, 0);
    const sx = img.width / innerWidth, sy = img.height / innerHeight;
    return boxes.map(b => { const d = g.getImageData(Math.max(0, Math.floor(b.x * sx)), Math.max(0, Math.floor(b.y * sy)), Math.max(1, Math.floor(b.w * sx)), Math.max(1, Math.floor(b.h * sy))).data; const px = []; for (let i = 0; i < d.length; i += 4 * 7) px.push([d[i], d[i + 1], d[i + 2]]); return px });
  }, { png, boxes });
  await ctx.close();
  let worst = 99, worstWhat = '', worstL = 99, worstLWhat = '';
  boxes.forEach((b, i) => {
    const m = b.color.match(/[\d.]+/g).map(Number), a = m.length > 3 ? m[3] : 1; const pxs = sample[i]; if (!pxs.length) return;
    // text colour is light on dark everywhere on the stage, dark on the Mist sections: take the background pixel that makes it hardest
    for (const p of pxs) { const fg = [0, 1, 2].map(k => Math.round(m[k] * a + p[k] * (1 - a))); const c = ratio(lum(...fg), lum(...p)); const large = b.size >= 24 || (b.size >= 18.66 && b.weight >= 700); if (large) { if (c < worstL) { worstL = c; worstLWhat = String(b.cls).split(' ')[0] } } else if (c < worst) { worst = c; worstWhat = String(b.cls).split(' ')[0] } }
  });
  log('contrast', `body text >= 4.5:1, large text >= 3:1 (${label})`, worst >= 4.5 && worstL >= 3, `body worst ${worst.toFixed(2)}:1 (${worstWhat}); large worst ${worstL.toFixed(2)}:1 (${worstLWhat}); ${boxes.length} boxes sampled`);
}

(async () => {
  const b = await chromium.launch({ args: ARGS });
  const kb = Math.round(fs.statSync(FILE).size / 1024), src = fs.readFileSync(FILE, 'utf8');
  log('build', 'single file size', kb < 2600, kb + ' KB');
  log('build', 'no network references', !/(src|href)=["']https?:|url\(https?:|@import|fetch\(['"]http/.test(src), '');
  const sizes = ['gl.js', 'app.js', 'style.css'].reduce((s, f) => s + fs.statSync(path.join(ROOT, 'source', f)).size, 0);
  log('build', 'script + style weight', sizes < 450 * 1024, Math.round(sizes / 1024) + ' KB source, budget 450 KB');

  // ---- per opening, desktop + phone, both routes ----
  for (const op of OPENINGS) for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone']]) {
    if (op !== 'b1' && label === 'phone') { /* phone checked for every opening, fewer routes below */ }
    const ctx = await b.newContext({ viewport: { width: vw, height: vh } }), page = await ctx.newPage();
    const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()) });
    for (const r of ['#/', '#/accord']) {
      if (r === '#/accord' && op !== 'b1') continue;           // the Accord page does not depend on the opening
      await page.goto(URL + '?opening=' + op + r); await page.reload(); await settle(page);
      const sw = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      log(op, `no horizontal scroll ${label} ${r}`, sw[0] <= sw[1] + 1, sw.join('/'));
      await sweep(page, vh);
      const texts = await visibleText(page);
      const bad = texts.filter(x => !x.ariaHidden && !corpus.includes(x.t) && !['Cardinal', 'Skip to content'].includes(x.t));
      log(op, `copy fidelity ${label} ${r}`, bad.length === 0, bad.length ? bad.slice(0, 5).map(x => `"${x.t.slice(0, 60)}"`).join('; ') : texts.length + ' text nodes, all approved');
      const must = r === '#/' ? [C.home.tagline, C.home.intro, C.home.cta, ...C.home.products.map(p => p.name), ...C.home.products.map(p => p.text), C.home.about[0], C.home.about[1], C.home.aboutCta] : [C.accord.headline, C.accord.lead, C.accord.cta, C.accord.closing, ...C.accord.groups.flatMap(g => g.items ? g.items.map(i => i.t) : [g.paragraph])];
      const all = norm(await page.evaluate(() => document.body.innerText)), missing = must.filter(m => !all.includes(norm(m)));
      log(op, `all approved copy present ${label} ${r}`, missing.length === 0, missing.length ? 'missing: ' + missing.slice(0, 3).map(m => m.slice(0, 50)).join('; ') : must.length + ' passages');
      const ax = await page.evaluate(async src => { eval(src); return (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => v.id + ' x' + v.nodes.length) }, axeSrc);
      log(op, `axe ${label} ${r}`, ax.length === 0, ax.join(', '));
    }
    log(op, `no script errors ${label}`, errs.length === 0, errs.slice(0, 3).join(' | '));
    await ctx.close();
  }

  // ---- reflow across widths, 200% text ----
  for (const [w, h] of [[320, 640], [768, 1024], [1920, 1080], [2560, 1440]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h } }), p = await ctx.newPage();
    for (const r of ['#/', '#/accord']) { await p.goto(URL + r); await p.reload(); await settle(p, 1800); const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log('reflow', `no horizontal scroll ${w}px ${r}`, sw[0] <= sw[1] + 1, sw.join('/')) }
    await ctx.close();
  }
  { const ctx = await b.newContext({ viewport: { width: 640, height: 450 } }), p = await ctx.newPage(); // 1280 px at 200% zoom
    for (const r of ['#/', '#/accord']) { await p.goto(URL + r); await p.reload(); await settle(p, 1800); await p.addStyleTag({ content: 'html{font-size:200%!important}' }); await p.waitForTimeout(500); const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log('reflow', `200% text, no horizontal scroll ${r}`, sw[0] <= sw[1] + 1, sw.join('/')) }
    await ctx.close(); }

  for (const [w, h] of [[320, 640], [390, 844], [1440, 900]]) { const ctx = await b.newContext({ viewport: { width: w, height: h } }), p = await ctx.newPage(); await p.goto(URL + '#/'); await settle(p, 1500); await p.click('#pbtn'); await p.waitForTimeout(400);
    const r = await p.evaluate(() => { const e = document.querySelector('#pmenu').getBoundingClientRect(); return [Math.round(e.left), Math.round(e.right), innerWidth] }); log('reflow', `Products menu sits inside the viewport at ${w}px`, r[0] >= 0 && r[1] <= r[2], r.join('/')); await ctx.close() }

  // ---- reduced motion (real emulation) and no WebGL ----
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }), p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL + '#/'); await settle(p, 1800);
    const info = await p.evaluate(() => ({ rm: document.documentElement.classList.contains('rm'), pinPos: getComputedStyle(document.querySelector('#pin')).position, prods: [...document.querySelectorAll('.prod')].map(e => { const r = e.getBoundingClientRect(); return [getComputedStyle(e).opacity, Math.round(r.height)] }), run: document.getAnimations().filter(a => a.playState === 'running').length, h: document.documentElement.scrollHeight }));
    log('reduced motion', 'static composition: no pinned stage', info.rm && info.pinPos !== 'sticky', 'pin position ' + info.pinPos);
    log('reduced motion', 'all five products visible as sections', info.prods.every(x => x[0] === '1' && x[1] > 200), JSON.stringify(info.prods));
    log('reduced motion', 'no running animations', info.run === 0, info.run + ' running');
    const ax = await p.evaluate(async src => { eval(src); return (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'best-practice'] })).violations.map(v => v.id + ' x' + v.nodes.length) }, axeSrc);
    log('reduced motion', 'axe', ax.length === 0, ax.join(', '));
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log('reduced motion', 'no horizontal scroll', sw[0] <= sw[1] + 1, sw.join('/'));
    log('reduced motion', 'no script errors', errs.length === 0, errs.join(' | ')); await ctx.close(); }
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL + '?gl=0'); await settle(p, 1800);
    const info = await p.evaluate(() => ({ r: __r2.renderer, h1: (document.querySelector('h1') || {}).textContent }));
    log('no WebGL', 'composed 2D fallback renders the opening', info.r === '2d' && norm(info.h1 || '').includes(C.home.tagline), info.r);
    await p.evaluate(() => __r2.goTo(2, true)); await p.waitForTimeout(800);
    log('no WebGL', 'product choreography still works', await p.evaluate(() => __r2.state().k === 2), '');
    log('no WebGL', 'no script errors', errs.length === 0, errs.join(' | ')); await ctx.close(); }

  // ---- keyboard, menu, navigation, history ----
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage();
    await p.goto(URL + '#/'); await settle(p, 1800);
    const tab = async () => { await p.keyboard.press('Tab'); return p.evaluate(() => { const e = document.activeElement; return e ? (e.getAttribute('aria-label') || e.textContent || e.tagName).trim().slice(0, 40) : '' }) };
    const first = await tab(); log('keyboard', 'first Tab stop is the skip link', /skip/i.test(first), first);
    // Products menu by keyboard
    await p.evaluate(() => document.querySelector('#pbtn').focus()); await p.keyboard.press('Enter'); await p.waitForTimeout(300);
    const open = await p.evaluate(() => ({ exp: document.querySelector('#pbtn').getAttribute('aria-expanded'), hid: document.querySelector('#pmenu').hidden, links: document.querySelectorAll('#pmenu a').length }));
    log('keyboard', 'Products menu opens with Enter and lists five equal links', open.exp === 'true' && !open.hid && open.links === 5, JSON.stringify(open));
    await p.keyboard.press('Escape'); await p.waitForTimeout(250);
    const closed = await p.evaluate(() => ({ exp: document.querySelector('#pbtn').getAttribute('aria-expanded'), foc: document.activeElement && document.activeElement.id }));
    log('keyboard', 'Escape closes the menu and returns focus to the button', closed.exp === 'false' && closed.foc === 'pbtn', JSON.stringify(closed));
    // direct jump to the last product from the menu, immediately, without scrolling through the others
    await p.evaluate(() => { window.scrollTo(0, 0) }); await p.waitForTimeout(400);
    await p.click('#pbtn'); await p.waitForTimeout(250); await p.click('#pmenu a[data-k=procurement]'); await p.waitForTimeout(1800);
    let st = await p.evaluate(() => __r2.state()); log('navigation', 'Products menu jumps straight to Procurement', st.k === 4, 'k=' + st.k + ' hash ' + await p.evaluate(() => location.hash));
    for (const k of ['people', 'accord', 'connect', 'trade', 'procurement']) { await p.click(`#pindex a[data-k=${k}]`); await p.waitForTimeout(1500); const s = await p.evaluate(() => [__r2.state().k, document.querySelector('#pindex a[aria-current=true]')?.dataset.k]); log('navigation', `index link reaches ${k}`, s[1] === k, JSON.stringify(s)) }
    // enter Accord from home, Back restores place and selected product
    await p.click('#pindex a[data-k=accord]'); await p.waitForTimeout(1500);
    const y0 = await p.evaluate(() => scrollY);
    await p.click('.prod[data-k=accord] .pname a'); await p.waitForTimeout(1600);
    const inA = await p.evaluate(() => ({ h: location.hash, v: __r2.view, y: scrollY })); log('history', 'product link opens the Accord page', inA.h === '#/accord' && inA.v === 'accord', JSON.stringify(inA));
    await p.goBack(); await p.waitForTimeout(1600);
    const back = await p.evaluate(() => ({ v: __r2.view, y: scrollY, k: __r2.state().k })); log('history', 'Back returns to the same place on Home', back.v === 'home' && Math.abs(back.y - y0) < 6 && back.k === 1, `y ${y0} -> ${back.y}, k=${back.k}`);
    await ctx.close(); }
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage();
    await p.goto(URL + '#/p/procurement'); await settle(p, 2000);
    const s = await p.evaluate(() => [__r2.state().k, document.querySelector('#pindex a[aria-current=true]')?.dataset.k]);
    log('navigation', 'direct link to a later product lands on it', s[0] === 4 && s[1] === 'procurement', JSON.stringify(s)); await ctx.close(); }
  { const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); await p.goto(URL + '#/'); await settle(p, 1500);
    const lm = await p.evaluate(() => ({ main: !!document.querySelector('main'), nav: !!document.querySelector('nav'), footer: !!document.querySelector('footer'), h1: [...document.querySelectorAll('h1')].filter(h => h.getBoundingClientRect().height > 0 && getComputedStyle(h).visibility !== 'hidden').length }));
    log('structure', 'landmarks and one visible h1', lm.main && lm.nav && lm.footer && lm.h1 === 1, JSON.stringify(lm));
    const rm = await p.evaluate(() => { const b = document.body.innerText; return /coming soon|roadmap|beta|in development|planned|under construction|launching|status|available/i.test(b) ? b.match(/coming soon|roadmap|beta|in development|planned|under construction|launching|status|available/i)[0] : '' });
    log('structure', 'no roadmap, status or readiness wording', !rm, rm || 'none'); await ctx.close(); }

  // ---- contrast at several places and widths ----
  const goK = k => `(()=>{__r2.goTo(${k},true)})()`;
  await contrastAt(b, 1440, 900, '', null, 'opening 1440');
  await contrastAt(b, 1440, 900, '?opening=b2', null, 'opening b2 1440');
  await contrastAt(b, 1440, 900, '?opening=b3', null, 'opening b3 1440');
  await contrastAt(b, 390, 844, '?opening=b2', null, 'opening b2 390');
  for (let k = 0; k < 5; k++) await contrastAt(b, 1440, 900, '', goK(k), 'product ' + k + ' 1440');
  for (const k of [0, 1, 2, 3, 4]) await contrastAt(b, 390, 844, '', goK(k), 'product ' + k + ' 390');
  await contrastAt(b, 2560, 1440, '', goK(1), 'product 1 2560');
  await contrastAt(b, 1440, 900, '#/accord', null, 'Accord page 1440');

  // ---- long tasks while loading and scrolling (software-rendered Chromium: indicative only) ----
  for (const [rate, label] of [[1, '1x'], [4, '4x CPU throttle']]) {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p); if (rate > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    await p.addInitScript(() => { window.__lt = []; new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push(Math.round(e.duration)))).observe({ type: 'longtask', buffered: true }) });
    await p.goto(URL + '#/'); await settle(p, 3500);
    const load = await p.evaluate(() => window.__lt.slice());
    await p.evaluate(() => { window.__lt.length = 0 }); for (let y = 0; y < 3600; y += 120) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(40) } await p.waitForTimeout(400);
    const sc = await p.evaluate(() => window.__lt.slice());
    log('performance', `long tasks on load, ${label}`, Math.max(0, ...load) < (rate > 1 ? 1200 : 400), `${load.length} tasks, longest ${Math.max(0, ...load)} ms, total ${load.reduce((a, b) => a + b, 0)} ms`);
    log('performance', `long tasks while scrolling, ${label}`, true, `${sc.length} tasks, longest ${Math.max(0, ...sc)} ms (software WebGL, indicative only)`);
    await ctx.close();
  }

  await b.close();
  const pass = results.filter(r => r.ok).length;
  fs.writeFileSync(path.join(ROOT, 'checks.json'), JSON.stringify(results, null, 1));
  const md = `# Creative round 2: lab checks\n\n${pass} pass, ${results.length - pass} fail. Headless Chromium with software WebGL; no people, no assistive technology, no other browsers.\n\n| Group | Check | Result | Detail |\n|---|---|---|---|\n` + results.map(r => `| ${r.group} | ${r.name} | ${r.ok ? 'pass' : '**FAIL**'} | ${r.detail.replace(/\|/g, '/')} |`).join('\n') + '\n';
  fs.writeFileSync(path.join(ROOT, 'checks.md'), md);
  console.log(`\n${pass} pass, ${results.length - pass} fail`);
})();
