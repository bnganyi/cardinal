// Startup long tasks (1x and 4x CPU throttle) and measured text contrast over the images, at several positions and viewports.
//   cd /tmp/claude-0/s/457164069427/scratchpad/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node /home/user/cardinal/website/design/site/tests/perf-contrast.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), url = 'file://' + path.join(ROOT, 'index.html');
const ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
const out = { perf: {}, contrast: [] };
function lum(c) { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
(async () => {
  const b = await chromium.launch({ args: ARGS });
  for (const [label, rate] of [['1x', 1], ['4x', 4]]) {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }), page = await ctx.newPage(), cdp = await ctx.newCDPSession(page);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    await page.addInitScript(() => { window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push(Math.round(e.duration)))).observe({ entryTypes: ['longtask'] }); } catch (e) { } });
    await page.addInitScript(() => { addEventListener('load', () => { if (location.search === '?probe') { const t = performance.now(); while (performance.now() - t < 130); } }); });
    const t0 = Date.now(); await page.goto(url + (label === '1x' ? '?probe#/' : '#/')); await page.waitForFunction(() => document.querySelectorAll('.slot.is-ready').length >= 1, null, { timeout: 60000 }); const firstImage = Date.now() - t0;
    await page.waitForTimeout(5000);
    const lt = await page.evaluate(() => window.__lt); if (label === '1x') { out.perf.detectorProbe = { deliberate130msBusyLoopSeen: lt.some(x => x >= 120) }; console.log('probe', JSON.stringify(out.perf.detectorProbe)); }
    if (label === '1x') { await ctx.close(); const c2 = await b.newContext({ viewport: { width: 1440, height: 900 } }), p2 = await c2.newPage(); await p2.addInitScript(() => { window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push(Math.round(e.duration)))).observe({ entryTypes: ['longtask'] }); } catch (e) { } }); const t1 = Date.now(); await p2.goto(url + '#/'); await p2.waitForFunction(() => document.querySelectorAll('.slot.is-ready').length >= 1, null, { timeout: 60000 }); const fi = Date.now() - t1; await p2.waitForTimeout(5000); const l2 = await p2.evaluate(() => window.__lt); out.perf['1x'] = { longestMs: Math.max(0, ...l2), count: l2.length, tasksOver100ms: l2.filter(x => x > 100).length, firstImageMs: fi }; console.log(label, JSON.stringify(out.perf['1x'])); await c2.close(); continue; }
    out.perf[label] = { longestMs: Math.max(0, ...lt), count: lt.length, tasksOver100ms: lt.filter(x => x > 100).length, firstImageMs: firstImage };
    console.log(label, JSON.stringify(out.perf[label])); await ctx.close();
  }
  // contrast (the top 8 px of tall links is skipped: it holds the decorative accent hairline, not text): hide the text of one element at a time, average the pixels behind its box, compare with its colour
  const cases = [[1440, 900, 'desktop 1440'], [1920, 1080, 'desktop 1920'], [2560, 1440, 'desktop 2560'], [390, 844, 'phone 390']];
  for (const [vw, vh, label] of cases) {
    const ctx = await b.newContext({ viewport: { width: vw, height: vh } }), page = await ctx.newPage(); await page.goto(url + '#/'); await page.waitForTimeout(5800);
    const route = async h => { await page.evaluate(h => { location.hash = '#/' + h; }, h); await page.waitForTimeout(4200); };
    const spots = [['home hero', async () => { await route(''); await page.evaluate(() => scrollTo(0, 0)); }], ['home hero 40%', async () => { await page.evaluate(y => scrollTo(0, y), vh * 0.4); }]];
    for (let i = 0; i < 5; i++) spots.push([`home product ${i}`, async () => { await page.evaluate(i => window.__b.jumpTo(i, true), i); await page.waitForTimeout(2800); }]);
    spots.push(['home company', async () => { await page.evaluate(() => { document.querySelector('#company').scrollIntoView(); }); await page.waitForTimeout(1500); }]);
    for (const k of ['people', 'accord', 'connect', 'trade', 'procurement']) {
      spots.push([`page ${k} top`, async () => { await route('products/' + k); await page.evaluate(() => scrollTo(0, 0)); }]);
      spots.push([`page ${k} groups`, async () => { await page.evaluate(() => { const g = document.querySelector('.view:not([hidden]) .groups'); if (g) g.scrollIntoView(); }); await page.waitForTimeout(1500); }]);
      spots.push([`page ${k} second`, async () => { await page.evaluate(() => { const g = document.querySelector('.view:not([hidden]) .cu, .view:not([hidden]) .band--p'); if (g) g.scrollIntoView({ block: 'center' }); }); await page.waitForTimeout(1500); }]);
      spots.push([`page ${k} closing`, async () => { await page.evaluate(() => { const g = document.querySelector('.view:not([hidden]) .closing'); if (g) g.scrollIntoView({ block: 'center' }); }); await page.waitForTimeout(1500); }]);
    }
    spots.push(['contact', async () => { await route('contact'); await page.evaluate(() => scrollTo(0, 0)); }], ['contact lower', async () => { await page.evaluate(() => scrollTo(0, 600)); await page.waitForTimeout(800); }], ['privacy', async () => { await route('privacy'); await page.evaluate(() => scrollTo(0, 0)); }], ['not found', async () => { await route('nowhere'); }]);
    for (const [name, go] of spots) {
      await go(); await page.waitForTimeout(1300);
      const els = await page.evaluate(() => { const r = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const seen = new Set(); while (w.nextNode()) { const n = w.currentNode; if (!n.textContent.trim()) continue; const el = n.parentElement; if (!el || seen.has(el) || ['SCRIPT', 'STYLE'].includes(el.tagName)) continue; const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue; let op = 1; for (let p = el; p; p = p.parentElement) op *= +getComputedStyle(p).opacity; if (op < 0.9) continue; const b = el.getBoundingClientRect(); const hb = document.getElementById('hdr').getBoundingClientRect().bottom; if (!el.closest('#hdr') && b.top < hb - 1) continue; /* text scrolled under the fixed header is covered, not read */ if (b.width < 4 || b.height < 4 || b.bottom < 0 || b.top > innerHeight || b.right < 0 || b.left > innerWidth) continue; seen.add(el); const m = cs.color.match(/[\d.]+/g).map(Number); r.push({ x: b.left, y: b.top, w: b.width, h: b.height, col: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3], size: parseFloat(cs.fontSize), bold: +cs.fontWeight >= 700, t: n.textContent.trim().slice(0, 30), id: (el.className || el.tagName) + '' }); } return r; });
      if (!els.length) continue;
      await page.addStyleTag({ content: '*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}svg{visibility:hidden!important}' }).then(h => h.evaluate(e => { e.id = '__hide'; }));
      const png = await page.screenshot(); await page.evaluate(() => document.getElementById('__hide').remove());
      const px = await page.evaluate(async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0); window.__cv = x; return [im.width, im.height]; }, png.toString('base64'));
      for (const e of els) {
        const d = await page.evaluate(e => { const x = window.__cv, pad = /btn/.test(e.id) ? 0.22 : 0, X = Math.max(0, Math.floor(e.x + e.w * pad)), Y = Math.max(0, Math.floor(e.y + e.h * pad + (e.h > 28 ? 8 : 0))), W = Math.max(1, Math.min(Math.ceil(e.w * (1 - 2 * pad)), innerWidth - X)), H = Math.max(1, Math.min(Math.ceil(e.h * (1 - 2 * pad) - (e.h > 28 ? 8 : 0)), innerHeight - Y)); const d = x.getImageData(X, Y, W, H).data; let worst = null, n = 0; const lums = []; for (let i = 0; i < d.length; i += 4 * 7) { lums.push([d[i], d[i + 1], d[i + 2]]); } return lums; }, e);
        // worst case: the background sample that is closest in luminance to the text (use the 90th percentile of closeness)
        const tl = lum(e.col), scored = d.map(c => ({ c, r: ratio(e.col, c) })).sort((a, b) => a.r - b.r); const p = scored[Math.floor(scored.length * 0.05)] || scored[0];
        const large = e.size >= 24 || (e.size >= 18.66 && e.bold), need = large ? 3 : 4.5;
        out.contrast.push({ view: label, spot: name, text: e.t, ratio: +(p.r).toFixed(2), need, ok: p.r >= need });
      }
    }
    await ctx.close();
  }
  await b.close();
  const bad = out.contrast.filter(c => !c.ok), min = {};
  out.contrast.forEach(c => { if (!min[c.view] || c.ratio < min[c.view].ratio) min[c.view] = c; });
  out.summary = { samples: out.contrast.length, below: bad.length, minimaByView: min };
  fs.writeFileSync(path.join(ROOT, 'perf-contrast.json'), JSON.stringify(out, null, 1));
  console.log('contrast samples', out.contrast.length, 'below threshold', bad.length); bad.slice(0, 15).forEach(c => console.log(' ', JSON.stringify(c)));
  Object.values(min).forEach(c => console.log(' min', JSON.stringify(c)));
})();
