// Indicative performance numbers (headless Chromium, software rendering, this container). Not a substitute for real devices.
const L = require('./lib.js'), fs = require('fs'), path = require('path');
(async () => {
  const b = await L.launch(), out = {};
  for (const [w, h, tag, cpu] of [[1440, 900, 'desktop', 1], [390, 844, 'mobile', 1], [390, 844, 'mobile-4x-cpu-throttle', 4]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p);
    if (cpu > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu });
    await p.addInitScript(() => { window.__lt = []; try { new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push([Math.round(e.startTime), Math.round(e.duration)]))).observe({ type: 'longtask', buffered: true }); } catch (e) { } });
    const t0 = Date.now(); await p.goto(L.URL);
    await p.waitForFunction(() => document.querySelector('.hero .slot.is-ready'), null, { timeout: 60000 }); const heroReady = Date.now() - t0;
    await p.waitForFunction(() => document.querySelectorAll('.slot.is-ready').length >= 8, null, { timeout: 120000, polling: 100 }); const allReady = Date.now() - t0;
    await p.waitForTimeout(1500);
    // scroll the whole home page in ~6 s while the stage animates, record frame gaps
    const fr = await p.evaluate(() => new Promise(res => {
      const gaps = []; let last = performance.now(), start = last, y0 = scrollY; const total = document.documentElement.scrollHeight - innerHeight;
      (function f(t) { gaps.push(t - last); last = t; const k = Math.min(1, (t - start) / 6000); scrollTo(0, y0 + total * k); if (k < 1) requestAnimationFrame(f); else res(gaps); })(performance.now());
    }));
    const lt = await p.evaluate(() => window.__lt), heap = await p.evaluate(() => performance.memory ? Math.round(performance.memory.usedJSHeapSize / 1048576) : null);
    fr.sort((a, b) => a - b);
    out[tag] = { heroReadyMs: heroReady, allPlatesReadyMs: allReady, scrollFrames: fr.length, medianFrameMs: +fr[fr.length >> 1].toFixed(1), p95FrameMs: +fr[Math.floor(fr.length * .95)].toFixed(1), worstFrameMs: +fr[fr.length - 1].toFixed(1), framesOver50ms: fr.filter(g => g > 50).length, longTasks: lt.length, longestTaskMs: lt.reduce((m, x) => Math.max(m, x[1]), 0), heapMB: heap };
    console.log(tag, JSON.stringify(out[tag]));
    await ctx.close();
  }
  await b.close(); fs.writeFileSync(path.join(__dirname, 'perf.json'), JSON.stringify(out, null, 1));
})();
