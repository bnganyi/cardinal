// Phone product headings: after settling, is every card heading whole, below the sticky plate and selector bar, and never covered?
// Cases: every product x width 320/390 x text 100%/200% x how we got there (selector tap, direct jump hash, Back from the product page).
// Writes phone-headings.json and prints a table. Run from the scratchpad harness (see lib.js).
const L = require('./lib.js'); const fs = require('fs'), path = require('path');
const out = [];
async function measure(p, key) {
  return p.evaluate(key => {
    const card = document.querySelector('.pcard--' + key), h = card.querySelector('.pname'), pl = document.querySelector('.stage__plates'), sx = document.querySelector('.sindex');
    const hr = h.getBoundingClientRect(), pr = pl.getBoundingClientRect(), sr = sx.getBoundingClientRect(), vh = innerHeight;
    // the heading text itself (the link) rather than the block
    const a = h.querySelector('a').getBoundingClientRect(); const hb = h.getBoundingClientRect();
    return { headTop: Math.round(a.top), headBottom: Math.round(a.bottom), platesBottom: Math.round(pr.bottom), selTop: Math.round(sr.top), selBottom: Math.round(sr.bottom), vh, active: window.__b.active, ok: a.top >= pr.bottom - 1 && a.top - pr.bottom <= vh * 0.45 && a.bottom <= vh + 1 && a.width > 0 && a.left >= -1 && a.right <= innerWidth + 1 };
  }, key);
}
(async () => {
  const b = await L.launch(); let bad = 0;
  for (const w of [320, 390]) for (const big of [false, true]) for (const [i, key] of L.KEYS.entries()) for (const how of ['selector', 'direct', 'back']) {
    const p = await L.open(b, { w, h: w === 320 ? 640 : 844, hash: how === 'direct' ? 'products' : '', wait: 4800, touch: true });
    if (big) { await p.addStyleTag({ content: 'html{font-size:200%!important}' }); await p.waitForTimeout(900); }
    if (how === 'selector') { await p.evaluate(() => document.querySelector('#stage').scrollIntoView()); await p.waitForTimeout(600); try { await L.tap(p, `.sindex a[data-jump="${i}"]`); } catch (e) { const g = await p.evaluate(i => { const a = document.querySelectorAll('.sindex a')[i].getBoundingClientRect(), s = document.querySelector('.stage__plates').getBoundingClientRect(); return { vh: innerHeight, a: [Math.round(a.top), Math.round(a.bottom)], plates: [Math.round(s.top), Math.round(s.bottom)], y: Math.round(scrollY) }; }, i); console.log('CLICK FAIL', w, big, key, JSON.stringify(g)); out.push({ w, text: big ? '200%' : '100%', how, key, ok: false, clickFail: g }); bad++; await p.ctx.close(); continue; } }
    else if (how === 'direct') { await p.evaluate(i => window.__b.jumpTo(i, true), i); }
    else { await p.evaluate(i => window.__b.jumpTo(i, true), i); await p.waitForTimeout(1500); await L.tap(p, `.pcard--${key} .pname a`); await p.waitForTimeout(4200); await p.goBack(); }
    await p.waitForTimeout(3600);
    const m = await measure(p, key); const row = { w, text: big ? '200%' : '100%', how, key, ...m }; out.push(row); if (!m.ok) bad++;
    if (!m.ok) console.log('FAIL', JSON.stringify(row));
    await p.ctx.close();
  }
  await b.close();
  fs.writeFileSync(path.join(L.ROOT, 'phone-headings.json'), JSON.stringify(out, null, 1));
  console.log(`phone headings: ${out.length} cases, ${bad} not settled-visible`);
})();
