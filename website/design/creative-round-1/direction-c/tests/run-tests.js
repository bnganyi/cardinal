// Lab checks for Direction C. Run:
//   NODE_PATH=$(npm root -g):<dir containing node_modules/axe-core> node run-tests.js
// Writes results.json and results.md next to this file. Headless Chromium only: no people, no real devices, no assistive technology.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const zlib = require('zlib');
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html');
const C = JSON.parse(fs.readFileSync(path.resolve(__dirname, '..', '..', 'shared', 'content.json'), 'utf8'));
const R = []; const add = (id, area, check, ok, detail = '') => R.push({ id, area, check, result: ok === null ? 'info' : (ok ? 'pass' : 'FAIL'), detail });
const AXETAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'];
const norm = s => s.replace(/\s+/g, ' ').trim();
// ---- approved copy, flattened per route
const H = C.home, A = C.accord;
const homeCopy = [H.tagline, H.intro, H.cta, H.productsHeading, ...H.products.flatMap(p => [p.name, p.kind, p.text]), H.aboutHeading, ...H.about, H.aboutCta];
const accordCopy = [A.name, A.kind, A.headline, A.lead, A.cta, ...A.groups[0].items.map(i => i.b + ' ' + i.t), A.groups[0].heading, A.groups[1].heading, A.groups[1].paragraph, A.closing];
const chrome = [...C.nav, ...C.footer];
const FORBID = /\b(status|available|availability|coming soon|roadmap|launch|beta|pilot|upcoming|release|planned|under construction|in development|live now|first release|next phase|where we(?:'|’)re (?:starting|headed)|direction)\b/i;
const lum = c => { const a = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4 }); return .2126 * a[0] + .7152 * a[1] + .0722 * a[2] };
const ratio = (l1, l2) => (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05);

(async () => {
  const b = await chromium.launch();
  const mk = async (w, h = 900, o = {}) => { const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, ...o }); const p = await ctx.newPage(); p._errs = []; p._reqs = []; p.on('pageerror', e => p._errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') p._errs.push(m.text()); }); p.on('request', r => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) p._reqs.push(r.url()); }); return { ctx, p }; };
  const open = async (p, hash = '', reveal = true) => { await p.goto(FILE + hash); await p.waitForTimeout(1300); if (reveal) await p.evaluate(() => document.documentElement.classList.add('reveal-all')); await p.waitForTimeout(250); };
  const settle = p => p.waitForTimeout(1500);

  // T01 network and errors
  { const { ctx, p } = await mk(1440); await open(p); await open(p, '#/accord'); const errs = p._errs, reqs = p._reqs; await ctx.close();
    add('T01', 'Network', 'Both routes load with no script errors and no network request (everything is in one file)', !errs.length && !reqs.length, errs.concat(reqs).join('; ')); }

  // T02 copy fidelity
  for (const [route, hash, copy] of [['home', '', homeCopy], ['accord', '#/accord', accordCopy]]) for (const w of [1440, 390]) {
    const { ctx, p } = await mk(w); await open(p, hash);
    const texts = await p.evaluate(() => { const out = []; const wk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = wk.nextNode())) { const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue; const el = n.parentElement; if (el.closest('script,style,[hidden],noscript')) continue; const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue; if (!el.getClientRects().length) continue; out.push(t); } return out; });
    const all = copy.concat(chrome).map(norm); const strays = texts.filter(t => !all.some(a => a.includes(t) || t === 'Skip to content'));
    const whole = norm(texts.join(' ')); const missing = copy.map(norm).filter(c => !whole.includes(c) && !texts.join(' ').replace(/\s+/g, ' ').includes(c));
    const hit = texts.filter(t => FORBID.test(t) && !all.some(a => a.includes(t) && FORBID.test(a) === false ? false : false));
    const forbidHits = texts.filter(t => FORBID.test(t));
    add('T02', 'Copy', `${route} at ${w} px: every visible text node is approved copy (CRD-WEB-002 v0.5), navigation or footer; nothing else`, strays.length === 0, strays.join(' | '));
    add('T02', 'Copy', `${route} at ${w} px: every approved passage for the route is present, word for word`, missing.length === 0, missing.join(' | '));
    add('T02', 'Copy', `${route} at ${w} px: no status, availability, rollout or roadmap wording in visible text`, forbidHits.length === 0, forbidHits.join(' | '));
    await ctx.close();
  }
  { const { ctx, p } = await mk(1440); await open(p); const links = await p.evaluate(() => [...document.querySelectorAll('.prow')].map(r => ({ k: r.dataset.k, link: !!r.querySelector('a[href^="#/"]') })));
    add('T02', 'Copy', 'Only the Accord card links to the Accord page; the other four are non-link cards', links.filter(l => l.link).map(l => l.k).join() === 'accord', JSON.stringify(links)); await ctx.close(); }

  // T03 accessibility with axe
  for (const [route, hash] of [['home', ''], ['accord', '#/accord']]) for (const w of [390, 1440]) {
    const { ctx, p } = await mk(w); await open(p, hash); await settle(p); await p.evaluate(AXE);
    const res = await p.evaluate(async tags => { const r = await axe.run(document, { runOnly: { type: 'tag', values: tags } }); return { v: r.violations.map(v => v.id + ' (' + v.nodes.length + '): ' + v.nodes.slice(0, 2).map(n => n.target.join(' ')).join(', ')), inc: r.incomplete.map(i => i.id + ' (' + i.nodes.length + ')') }; }, AXETAGS);
    add('T03', 'Accessibility', `axe-core WCAG 2.2 A/AA + best practice, ${route} at ${w} px: zero violations`, res.v.length === 0, res.v.join('; '));
    if (res.inc.length) add('T03', 'Accessibility', `axe "needs review" items, ${route} at ${w} px (checked separately by T04 pixel sampling)`, null, res.inc.join('; '));
    await ctx.close();
  }

  // T04 contrast: every LINE of text against the REAL rendered background (screenshot with text hidden), many scroll positions
  const HIDE = '*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}';
  async function sampleLines(p, selector) {
    const items = await p.evaluate(sel => {
      const out = []; const wk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
      while ((n = wk.nextNode())) {
        const t = n.textContent; if (!t.trim()) continue; const el = n.parentElement;
        if (el.closest('svg,canvas,script,style,[hidden],.skip') || (sel && !el.closest(sel))) continue;
        const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || +cs.opacity === 0 || cs.display === 'none') continue;
        const rg = document.createRange(); rg.selectNodeContents(n);
        for (const r of rg.getClientRects()) {
          if (r.width < 3 || r.height < 3) continue;
          const x0 = Math.max(0, r.left), y0 = Math.max(0, r.top), x1 = Math.min(innerWidth, r.right), y1 = Math.min(innerHeight, r.bottom); if (x1 - x0 < 4 || y1 - y0 < 4) continue;
          const hit = document.elementFromPoint((x0 + x1) / 2, (y0 + y1) / 2); if (!hit || !(el === hit || el.contains(hit) || hit.contains(el))) continue; // covered by something else (e.g. the header bar)
          const col = cs.color.match(/[\d.]+/g).map(Number); const fs = parseFloat(cs.fontSize); const big = fs >= 24 || (fs >= 18.66 && +cs.fontWeight >= 700);
          out.push({ t: t.trim().slice(0, 26), x0, y0, x1, y1, col, big });
        }
      } return out;
    }, selector || null);
    const h = await p.addStyleTag({ content: HIDE }); await p.waitForTimeout(60);
    const b64 = (await p.screenshot()).toString('base64');
    const stats = await p.evaluate(async ([b64, items]) => {
      const img = await createImageBitmap(await (await fetch('data:image/png;base64,' + b64)).blob()); const cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height; const c = cv.getContext('2d'); c.drawImage(img, 0, 0); const sx = img.width / innerWidth;
      const lin = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
      return items.map(it => { const w = Math.max(1, Math.round((it.x1 - it.x0) * sx)), hh = Math.max(1, Math.round((it.y1 - it.y0) * sx)); const d = c.getImageData(Math.round(it.x0 * sx), Math.round(it.y0 * sx), w, hh).data; const L = [];
        for (let i = 0; i < d.length; i += 8) L.push(.2126 * lin(d[i]) + .7152 * lin(d[i + 1]) + .0722 * lin(d[i + 2])); L.sort((a, b) => a - b); return { lo: L[0], hi: L[L.length - 1], p01: L[Math.floor(L.length * .01)], p99: L[Math.floor(L.length * .99)] }; });
    }, [b64, items]);
    await h.evaluate(e => e.remove());
    return items.map((it, i) => { const s = stats[i], tl = lum(it.col), light = tl > .4, need = it.big ? 3 : 4.5; return { t: it.t, need, strict: light ? ratio(tl, s.hi) : ratio(tl, s.lo), p99: light ? ratio(tl, s.p99) : ratio(tl, s.p01) }; });
  }
  async function contrastSweep(p, label, step) {
    const total = await p.evaluate(() => document.documentElement.scrollHeight), vh = await p.evaluate(() => innerHeight);
    let worst = { r: 99, t: '' }, fails = [], n = 0;
    for (let y = 0; y < total - vh + step; y += step) {
      await p.evaluate(y => scrollTo(0, y), Math.min(y, total - vh)); await p.waitForTimeout(1000);
      for (const s of await sampleLines(p)) { n++; if (s.strict < worst.r) worst = { r: s.strict, t: s.t }; if (s.p99 < s.need || s.strict < s.need * .66) fails.push(`${label} y=${y} "${s.t}" strict ${s.strict.toFixed(2)} p99 ${s.p99.toFixed(2)} need ${s.need}`); }
    }
    return { worst, fails, n };
  }
  for (const [route, hash] of [['home', ''], ['accord', '#/accord']]) for (const w of [1440, 390]) {
    const { ctx, p } = await mk(w, w > 500 ? 900 : 844, { isMobile: w < 500, hasTouch: w < 500 }); await open(p, hash); await settle(p);
    const r = await contrastSweep(p, `${route}@${w}`, w > 500 ? 380 : 330);
    add('T04', 'Contrast', `${route} at ${w} px: ${r.n} lines of text checked against the rendered background (screenshot with text hidden) at scroll steps down the whole page; lowest strict ratio ${r.worst.r.toFixed(2)} ("${r.worst.t}"). Pass = 99th-percentile background gives 4.5:1 (3:1 for large text)`, r.fails.length === 0, r.fails.slice(0, 8).join(' | '));
    await ctx.close();
  }
  { const { ctx, p } = await mk(1440); await open(p); let worst = 99, fails = [], n = 0;
    for (const i of [0, 1, 2, 3, 4]) { await p.evaluate(i => document.querySelectorAll('.prow')[i].scrollIntoView({ block: 'center', behavior: 'instant' }), i); await p.waitForTimeout(1400);
      await p.evaluate(j => window.__c.setHover(j), (i + 2) % 5);
      for (const t of [30, 140, 140, 180, 300]) { await p.waitForTimeout(t); for (const s of await sampleLines(p, '.prow')) { n++; worst = Math.min(worst, s.strict); if (s.p99 < s.need) fails.push(`row ${i} "${s.t}" ${s.p99.toFixed(2)}`); } }
      await p.evaluate(() => window.__c.setHover(null)); }
    add('T04', 'Contrast', `Product text while one colour world cross-fades into another (each row, five moments inside the fade, ${n} line samples; lowest strict ${worst.toFixed(2)})`, fails.length === 0, fails.slice(0, 8).join(', ')); await ctx.close(); }

  { const { ctx, p } = await mk(1440); await open(p); await settle(p); let n = 0, fails = [], worst = 99;
    for (const [x, y] of [[1400, 80], [900, 820], [60, 450], [1440, 450]]) { await p.mouse.move(x, y, { steps: 8 }); await p.waitForTimeout(1500); for (const s of await sampleLines(p, '.hero-copy')) { n++; worst = Math.min(worst, s.strict); if (s.p99 < s.need || s.strict < s.need * .66) fails.push(`pointer ${x},${y} "${s.t}" strict ${s.strict.toFixed(2)} p99 ${s.p99.toFixed(2)}`); } }
    add('T04', 'Contrast', `Hero text with the pointer parked at four extremes (the illustration turns toward it): ${n} line samples, lowest strict ${worst.toFixed(2)}`, fails.length === 0, fails.join(' | ')); await ctx.close(); }

  // T05 reflow
  { const bad = []; for (const w of [320, 360, 390, 640, 768, 1024, 1440, 1920]) { const { ctx, p } = await mk(w, 900); for (const h of ['', '#/accord']) { await open(p, h); await p.waitForTimeout(300); const o = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); if (o > 0) bad.push(`${w}px ${h || 'home'} +${o}`); } await ctx.close(); }
    add('T05', 'Reflow', 'No horizontal scrolling on either route at 320, 360, 390, 640, 768, 1024, 1440 and 1920 px (640 px is the equivalent of 200% browser zoom at 1280 px; 320 px is 400% at 1280 px)', bad.length === 0, bad.join(', ')); }
  { const { ctx, p } = await mk(640, 900, { deviceScaleFactor: 2 }); await open(p); const clipped = await p.evaluate(() => [...document.querySelectorAll('h1,h2,h3,p,a,li')].filter(e => e.getClientRects().length && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible').map(e => e.textContent.slice(0, 20)));
    add('T05', 'Reflow', 'At the 200% zoom equivalent (640 px viewport) no text block is cut off', clipped.length === 0, clipped.join(', ')); await ctx.close(); }

  // T06 keyboard
  { const { ctx, p } = await mk(1440); await open(p, '', false); const seq = [];
    for (let i = 0; i < 12; i++) { await p.keyboard.press('Tab'); seq.push(await p.evaluate(() => { const e = document.activeElement; const cs = getComputedStyle(e); const r = e.getBoundingClientRect(); return { t: (e.getAttribute('aria-label') || e.textContent.trim().slice(0, 24)), outline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2, vis: r.width > 0 && r.bottom > 0 && r.top < innerHeight }; })); }
    const named = seq.map(s => s.t).join(' > ');
    add('T06', 'Keyboard', 'Tab reaches every control in a sensible order, each with a visible focus indicator: ' + named, seq.every(s => s.outline) && /^Skip to content > Cardinal > Products > Company > Contact > Explore products > Cardinal Accord/.test(named), JSON.stringify(seq.filter(s => !s.outline)));
    await ctx.close(); }
  { const { ctx, p } = await mk(390, 844, { isMobile: true, hasTouch: true }); await open(p, '', false); await p.focus('#menubtn'); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    const opened = await p.evaluate(() => !document.querySelector('#menu').hidden && document.activeElement.closest('#menu') !== null); await p.keyboard.press('Escape'); await p.waitForTimeout(100);
    const closed = await p.evaluate(() => document.querySelector('#menu').hidden && document.activeElement.id === 'menubtn');
    add('T06', 'Keyboard', 'Mobile menu: opens with Enter and takes focus, closes with Escape and returns focus to the button', opened && closed, `opened ${opened} closed ${closed}`); await ctx.close(); }

  // T07 routing and the flood transition
  { const { ctx, p } = await mk(1440); await open(p, '', false); await p.evaluate(() => document.querySelector('.prow[data-k=accord]').scrollIntoView({ block: 'center' })); await p.waitForTimeout(900);
    const frames = []; await p.click('.pname a'); for (const t of [120, 260, 400, 560, 900, 1500]) { await p.waitForTimeout(t === 120 ? 120 : t - frames.length * 0 - 0 > 0 ? 140 : 0); frames.push(await p.evaluate(() => ({ route: window.__c.route, flood: getComputedStyle(document.querySelector('#flood')).visibility, clip: getComputedStyle(document.querySelector('#flood')).clipPath }))); }
    await p.waitForTimeout(1200); const end = await p.evaluate(() => ({ route: window.__c.route, h: document.activeElement.tagName, y: scrollY, hash: location.hash, floodHidden: getComputedStyle(document.querySelector('#flood')).visibility, w: window.__c.weights()[1] }));
    add('T07', 'Routing', 'Clicking Cardinal Accord floods the screen with Accord\'s colour, swaps to the Accord page at the top, focuses its heading, then reveals it; the overlay is gone afterwards', end.route === 'accord' && end.h === 'H1' && end.y === 0 && end.hash === '#/accord' && end.floodHidden === 'hidden' && end.w > .95, JSON.stringify({ frames: frames.map(f => f.flood + '/' + f.route), end }));
    await p.goBack(); await p.waitForTimeout(1600); const back = await p.evaluate(() => window.__c.route); add('T07', 'Routing', 'Browser Back returns to the home page', back === 'home', back);
    await ctx.close(); }
  { const { ctx, p } = await mk(1440); await open(p, '#/accord', false); const r = await p.evaluate(() => ({ route: window.__c.route, w: window.__c.weights()[1], title: document.title })); add('T07', 'Routing', 'Opening #/accord directly shows the Accord page already in Accord colour (no transition)', r.route === 'accord' && r.w > .99 && r.title === 'Cardinal Accord', JSON.stringify(r)); await ctx.close(); }
  { const { ctx, p } = await mk(1440); await open(p, '', false); const out = []; for (const [i, k] of ['people', 'accord', 'connect', 'trade', 'procurement'].entries()) { await p.evaluate(k => document.querySelector(`.prow[data-k=${k}]`).scrollIntoView({ block: 'center', behavior: 'instant' }), k); await p.waitForTimeout(1300); out.push((await p.evaluate(() => window.__c.weights())).map(v => +v.toFixed(2)).indexOf(1) === i || (await p.evaluate(() => window.__c.weights()))[i] > .95); }
    add('T07', 'Environment', 'Scrolling to each product row takes the environment over in that product\'s colour world', out.every(Boolean), out.join()); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(1500); const hero = await p.evaluate(() => window.__c.weights().reduce((a, b) => a + b, 0)); add('T07', 'Environment', 'Scrolled back to the top the environment returns to Midnight', hero < .05, hero.toFixed(3)); await ctx.close(); }

  // T08 reduced motion
  { const { ctx, p } = await mk(1440, 900, { reducedMotion: 'reduce' }); await p.goto(FILE); await p.waitForTimeout(1200);
    const a = (await p.screenshot()).toString('base64'); await p.waitForTimeout(900); const b2 = (await p.screenshot()).toString('base64');
    add('T08', 'Reduced motion', 'With prefers-reduced-motion the hero is a composed still: two screenshots 0.9 s apart are identical', a === b2);
    const vis = await p.evaluate(() => [...document.querySelectorAll('.tag .w>span, .lede, .btn, .art')].every(e => +getComputedStyle(e).opacity === 1 && getComputedStyle(e).transform === 'none' || getComputedStyle(e).transform === 'matrix(1, 0, 0, 1, 0, 0)'));
    add('T08', 'Reduced motion', 'Everything is visible at once (no entrance choreography)', vis);
    await p.evaluate(() => document.querySelector('.prow[data-k=trade]').scrollIntoView({ block: 'center', behavior: 'instant' })); await p.waitForTimeout(300); const w1 = await p.evaluate(() => window.__c.weights()[3]); add('T08', 'Reduced motion', 'Colour worlds switch instantly (no cross-fade) with no parallax', w1 > .99, w1.toFixed(2));
    await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(200); const t0 = Date.now(); await p.evaluate(() => document.querySelector('a[href="#/products"]').click()); await p.waitForTimeout(100);
    await p.evaluate(() => window.__c.go('accord', { x: 400, y: 400 })); await p.waitForTimeout(150); const r = await p.evaluate(() => ({ route: window.__c.route, fl: getComputedStyle(document.querySelector('#flood')).visibility })); add('T08', 'Reduced motion', 'Route change is instant with no flood overlay', r.route === 'accord' && r.fl === 'hidden', JSON.stringify(r));
    await p.screenshot({ path: path.resolve(__dirname, '..', 'screenshots', '_rm-accord.png') }); fs.unlinkSync(path.resolve(__dirname, '..', 'screenshots', '_rm-accord.png')); await ctx.close(); }

  // T09 performance and behaviour
  { const { ctx, p } = await mk(1440); await open(p); await p.waitForTimeout(500);
    const perf = await p.evaluate(() => { const n = 90; const t0 = performance.now(); for (let i = 0; i < n; i++) { ENV.draw(i / 60); } const env = (performance.now() - t0) / n; const vis = window.__c.scenes.filter(s => s.vis); const t1 = performance.now(); for (let i = 0; i < n; i++) vis.forEach(s => s.draw(i / 60)); const sc = (performance.now() - t1) / n; return { env, sc, vis: vis.length, dpr: ENV.dpr, cw: ENV.cv.width, iw: innerWidth }; });
    add('T09', 'Performance', `Software rendering in headless Chromium (no GPU), 1440 px: environment ${perf.env.toFixed(1)} ms + ${perf.vis} visible illustration(s) ${perf.sc.toFixed(1)} ms per frame (budget 16.7 ms on a GPU-less CI machine is a pessimistic proxy)`, perf.env + perf.sc < 34, JSON.stringify(perf));
    add('T09', 'Performance', 'Canvas pixel ratio is capped (<= 1.5 desktop) and only visible illustrations are drawn', perf.cw <= perf.iw * 1.5 + 1 && perf.vis <= 2, JSON.stringify(perf)); await ctx.close(); }
  { const { ctx, p } = await mk(390, 844, { isMobile: true, hasTouch: true, deviceScaleFactor: 3 }); await open(p); const cw = await p.evaluate(() => [ENV.cv.width, innerWidth, ENV.dpr]); add('T09', 'Performance', 'On a 3x phone the environment canvas is capped at 1.25x', cw[0] <= cw[1] * 1.25 + 1, JSON.stringify(cw));
    const perf = await p.evaluate(() => { const n = 60; const t0 = performance.now(); for (let i = 0; i < n; i++) { ENV.draw(i / 60); window.__c.scenes.filter(s => s.vis).forEach(s => s.draw(i / 60)); } return (performance.now() - t0) / n; }); add('T09', 'Performance', `Phone layout, software rendering: ${perf.toFixed(1)} ms per full frame`, null, perf.toFixed(1)); await ctx.close(); }
  { const { ctx, p } = await mk(1440); await p.addInitScript(() => { window.__raf = 0; const o = window.requestAnimationFrame; window.requestAnimationFrame = f => { window.__raf++; return o(f); }; }); await open(p); await p.waitForTimeout(400);
    await p.evaluate(() => { Object.defineProperty(document, 'hidden', { get: () => true, configurable: true }); document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(250); const c1 = await p.evaluate(() => window.__raf); await p.waitForTimeout(500); const c2 = await p.evaluate(() => window.__raf);
    add('T09', 'Performance', 'The animation loop stops when the tab is hidden', c2 - c1 <= 1, `${c2 - c1} frames in 0.5 s while hidden`);
    await p.evaluate(() => { Object.defineProperty(document, 'hidden', { get: () => false, configurable: true }); document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(400); const c3 = await p.evaluate(() => window.__raf); add('T09', 'Performance', 'The loop resumes when the tab is shown again', c3 - c2 > 10, `${c3 - c2} frames`); await ctx.close(); }
  { const html = fs.readFileSync(path.resolve(__dirname, '..', 'index.html'), 'utf8'); const css = (html.match(/<style>([\s\S]*?)<\/style>/) || [, ''])[1].replace(/@font-face\{[^}]*\}/g, ''); const js = (html.match(/<script>([\s\S]*?)<\/script>/) || [, ''])[1];
    add('T09', 'Weight', `index.html ${(html.length / 1024).toFixed(0)} KB (${(zlib.gzipSync(html).length / 1024).toFixed(0)} KB gzip); JS ${(js.length / 1024).toFixed(0)} KB + CSS ${(css.length / 1024).toFixed(0)} KB excluding fonts (budget 450 KB)`, (js.length + css.length) / 1024 < 450); }

  // T10 identity
  { const { ctx, p } = await mk(1440); await open(p); const r = await p.evaluate(() => ({ fonts: [...new Set([...document.querySelectorAll('h1,h2,h3,p,a,b,li')].map(e => getComputedStyle(e).fontFamily.split(',')[0].replace(/['"]/g, '')))], wm: document.querySelectorAll('.brand svg').length, crim: !!document.querySelector('.brand svg [fill="#B51232"], .brand svg [fill="#BE2E4B"]') }));
    add('T10', 'Identity', 'Only Sora and Inter are used; the approved wordmark (inline SVG from the v1.0.0 library) is in the header in both tones', r.fonts.sort().join() === 'Inter,Sora' && r.wm === 2, JSON.stringify(r)); await ctx.close(); }

  const pass = R.filter(r => r.result === 'pass').length, fail = R.filter(r => r.result === 'FAIL').length, info = R.filter(r => r.result === 'info').length;
  fs.writeFileSync(path.join(__dirname, 'results.json'), JSON.stringify(R, null, 1));
  const md = `# Direction C · lab checks\n\nGenerated by \`tests/run-tests.js\` in headless Chromium on a machine without a GPU. These are lab checks only: no people, no real phones or other browsers, no screen reader.\n\n**${pass} pass, ${fail} fail, ${info} informational.**\n\n| ID | Area | Check | Result | Detail |\n|---|---|---|---|---|\n` + R.map(r => `| ${r.id} | ${r.area} | ${r.check.replace(/\|/g, '/')} | ${r.result} | ${String(r.detail).replace(/\|/g, '/').slice(0, 300)} |`).join('\n') + '\n';
  fs.writeFileSync(path.join(__dirname, 'results.md'), md);
  console.log(`${pass} pass, ${fail} fail, ${info} info`); R.filter(r => r.result === 'FAIL').forEach(r => console.log('FAIL', r.id, r.check, '\n   ', String(r.detail).slice(0, 600)));
  await b.close();
})();
