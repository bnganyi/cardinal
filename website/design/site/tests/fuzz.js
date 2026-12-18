// Fuzz: hundreds of randomised actions (selector, list links, card names, header, footer, Ask buttons, Back/Forward, hash changes, scrolling)
// fired at random intervals, including DURING transitions. After each session settles the page must be in a sound state:
// no transition overlay or flying tile left behind, not busy, exactly one visible view and it matches the route, the URL's route matches the view,
// scrolling works (the page is not locked), and no script error occurred. Seeded for repeatability.
const L = require('./lib.js'); const fs = require('fs'), path = require('path');
function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const SEL = {
  selector: '.sindex a', list: '#products .plist a', card: '.pcard .pname a', logo: '.brand', navProducts: '.hdr nav a[href="#/products"]', navCompany: '.hdr nav a[href="#/company"]',
  navContact: '.hdr nav a[data-contact]', footer: '.ftr a', ask: '.view:not([hidden]) a[href^="#/contact"]', back: '#backlink', talk: '.about__foot .btn'
};
(async () => {
  const b = await L.launch(); const results = []; let total = 0, bad = 0;
  const plan = [[1440, 900, false, 6, 60], [390, 844, true, 6, 60], [1440, 900, true, 2, 40]]; // width, height, touch, sessions, actions (the last: reduced motion)
  let seed = 20261218;
  for (const [w, h, touch, sessions, actions] of plan) for (let s = 0; s < sessions; s++) {
    const R = rng(seed++), rm = w === 1440 && touch === true; // desktop with reduced motion in the third plan
    const p = await L.open(b, { w, h, hash: '', wait: 1200, touch: touch && w < 800, rm });
    const log = []; let n = 0;
    for (let a = 0; a < actions; a++) {
      const kind = R(); let desc = '';
      try {
        if (kind < 0.62) {
          const names = Object.keys(SEL), nm = names[Math.floor(R() * names.length)]; const loc = p.locator(SEL[nm] + ':visible'); const c = await loc.count();
          if (c) { const i = Math.floor(R() * c); desc = nm + '#' + i; await loc.nth(i).click({ timeout: 700, noWaitAfter: true }).catch(() => { desc += ' (not clickable)'; }); }
        } else if (kind < 0.76) { desc = 'back'; await p.goBack({ timeout: 800 }).catch(() => { }); if (!/^file:/.test(p.url())) { desc += ' (left the site: forward again)'; await p.goForward({ timeout: 1500 }).catch(() => { }); await p.waitForTimeout(1200); } }
        else if (kind < 0.82) { desc = 'forward'; await p.goForward({ timeout: 800 }).catch(() => { }); }
        else if (kind < 0.9) { const r = L.ROUTES[Math.floor(R() * L.ROUTES.length)]; desc = 'hash ' + r; await p.evaluate(r => { location.hash = '#/' + r; }, r); }
        else { const y = Math.floor(R() * 3000); desc = 'scroll ' + y; await p.evaluate(y => scrollTo(0, y), y); }
      } catch (e) { desc += ' !' + String(e.message).slice(0, 60); }
      log.push(desc); n++; total++;
      await p.waitForTimeout(Math.floor(R() * R() * 700)); // mostly quick, occasionally slow: lands inside transitions
    }
    await p.waitForTimeout(5200);
    const st = await p.evaluate(() => {
      const vt = document.querySelector('.vt'), vis = [...document.querySelectorAll('.view')].filter(v => !v.hidden), hash = location.hash;
      const y0 = scrollY; scrollTo(0, y0 + 1); let scrolls = scrollY !== y0; if (!scrolls) { scrollTo(0, Math.max(0, y0 - 1)); scrolls = scrollY !== y0 || y0 === 0; } scrolls = scrolls || document.documentElement.scrollHeight <= innerHeight; scrollTo(0, y0);
      return { vtOn: !!vt && vt.classList.contains('on'), fly: document.querySelectorAll('.fly').length, busy: window.__b.busy, route: window.__b.route, visible: vis.map(v => v.id), hash, bodyLocked: getComputedStyle(document.body).overflow === 'hidden' || getComputedStyle(document.documentElement).overflow === 'hidden', scrolls };
    });
    const r = st.route, want = r === 'home' ? 'view-home' : r.startsWith('product:') ? 'view-p-' + r.slice(8) : r === 'contact' ? 'view-contact' : r === 'privacy' ? 'view-privacy' : 'view-404';
    const hashRoute = (st.hash.replace(/^#\/?/, '').split('?')[0]);
    const hashOk = r === 'home' ? ['', 'products', 'company'].includes(hashRoute) : r.startsWith('product:') ? hashRoute === 'products/' + r.slice(8) : r === 'contact' ? hashRoute === 'contact' : r === 'privacy' ? hashRoute === 'privacy' : true;
    const ok = !st.vtOn && st.fly === 0 && !st.busy && st.visible.length === 1 && st.visible[0] === want && hashOk && !st.bodyLocked && st.scrolls && p.errs.length === 0;
    results.push({ w, rm, session: s, actions: n, ok, st, errs: p.errs, tail: log.slice(-8) }); if (!ok) { bad++; console.log('FAIL', JSON.stringify(results[results.length - 1])); }
    await p.ctx.close();
  }
  await b.close();
  fs.writeFileSync(path.join(L.ROOT, 'fuzz.json'), JSON.stringify({ seedStart: 20261218, sessions: results.length, actions: total, failed: bad, results }, null, 1));
  console.log(`fuzz: ${results.length} sessions, ${total} actions, ${bad} sessions ended in a broken state`);
})();
