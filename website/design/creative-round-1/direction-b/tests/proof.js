// Two behavioural proofs the design depends on:
//  1. Slot swap: a photograph supplied through CardinalSlots.set() replaces a procedural plate without moving anything.
//  2. Reduced motion: the static alternative is genuinely static and still complete.
const L = require('./lib.js'), fs = require('fs'), path = require('path');
const res = []; const ok = (n, c, d) => { res.push({ name: n, pass: !!c, detail: d || '' }); console.log((c ? 'PASS ' : 'FAIL ') + n + (d ? '  ' + d : '')); };

(async () => {
  const b = await L.launch();

  /* ---- 1. slot swap ---- */
  for (const [w, h, tag] of [[1440, 900, 'desktop'], [390, 844, 'mobile']]) {
    const p = await L.open(b, { w, h });
    await L.allReady(p, 8);
    const sizes = await p.evaluate(() => {
      const rects = () => [...document.querySelectorAll('.hero__title, .hero__lead, .pcard, .about, .slot[data-slot=about], .slot[data-slot=accord], #stage, footer')]
        .map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)]; });
      const before = JSON.stringify(rects());
      // a stand-in "photograph": 1200x800 JPEG-like gradient with a clear colour cast, made in the page
      const c = document.createElement('canvas'); c.width = 1200; c.height = 800; const x = c.getContext('2d');
      const g = x.createLinearGradient(0, 0, 1200, 800); g.addColorStop(0, '#ffb347'); g.addColorStop(1, '#0b3d5c'); x.fillStyle = g; x.fillRect(0, 0, 1200, 800);
      const url = c.toDataURL('image/jpeg', .8);
      return new Promise(res => {
        const done = () => setTimeout(() => {
          const img = document.querySelector('.slot[data-slot=accord] img, .slot[data-slot=about] img');
          res({ before, after: JSON.stringify(rects()), swapped: !!document.querySelector('.slot[data-slot=about] .slot__media img'), accordSwapped: !!document.querySelector('.slot[data-slot=accord] .slot__media img'), ready: document.querySelectorAll('.slot.is-ready').length });
        }, 900);
        window.CardinalSlots.set('about', { desktop: url, mobile: url });
        window.CardinalSlots.set('accord', { desktop: url });
        done();
      });
    });
    ok('slot swap (' + tag + '): photograph mounted in "about" and "accord" slots', sizes.swapped && sizes.accordSwapped);
    ok('slot swap (' + tag + '): no element moved or resized (' + sizes.before.length + ' bytes of rects compared)', sizes.before === sizes.after);
    await p.evaluate(() => { window.CardinalSlots.reset('about'); window.CardinalSlots.reset('accord'); });
    await p.waitForFunction(() => !document.querySelector('.slot[data-slot=about] .slot__media img'), null, { timeout: 15000 });
    ok('slot swap (' + tag + '): reset returns the procedural plate', true);
    ok('slot swap (' + tag + '): no page errors', p.errs.length === 0, p.errs.join('|'));
    await p.context().close();
  }

  /* ---- 2. reduced motion ---- */
  for (const [w, h, tag] of [[1440, 900, 'desktop'], [390, 844, 'mobile']]) {
    const p = await L.open(b, { w, h, rm: true });
    await L.allReady(p, 8);
    await p.waitForTimeout(1500);
    const a = await p.evaluate(() => ({
      rm: document.documentElement.classList.contains('rm'),
      infinite: document.getAnimations().filter(an => an.playState === 'running' && an.effect && an.effect.getComputedTiming().iterations === Infinity).map(an => (an.animationName || an.transitionProperty || '?')),
      heroOn: [...document.querySelectorAll('.slot--hero')].map(f => f.classList.contains('is-on')),
      figsInCards: [...document.querySelectorAll('.pcard')].every(c => !!c.querySelector('.slot--stage')),
      cardsVisible: [...document.querySelectorAll('.pcard')].every(c => { const r = c.getBoundingClientRect(); return r.height > 80; }),
      leakOp: Math.max(...[...document.querySelectorAll('.hero__leak,.stage__leak')].map(e => +getComputedStyle(e).opacity)),
      grain: getComputedStyle(document.querySelector('.grain')).display + '/' + getComputedStyle(document.querySelector('.grain')).opacity,
      wordsRevealed: [...document.querySelectorAll('.hero__title .w>span')].every(s => getComputedStyle(s).transform === 'none' || getComputedStyle(s).transform === 'matrix(1, 0, 0, 1, 0, 0)')
    }));
    await p.waitForTimeout(11000); // longer than the 9.5 s hero cycle
    const after = await p.evaluate(() => [...document.querySelectorAll('.slot--hero')].map(f => f.classList.contains('is-on')));
    ok('reduced motion (' + tag + '): html.rm set', a.rm);
    ok('reduced motion (' + tag + '): no infinite animation running', a.infinite.length === 0, a.infinite.join(','));
    ok('reduced motion (' + tag + '): hero plate does not cycle after 11 s', JSON.stringify(after) === JSON.stringify(a.heroOn), JSON.stringify(a.heroOn) + ' → ' + JSON.stringify(after));
    ok('reduced motion (' + tag + '): every product plate sits inside its card', a.figsInCards && a.cardsVisible);
    ok('reduced motion (' + tag + '): headline words fully revealed', a.wordsRevealed);
    ok('reduced motion (' + tag + '): light leak is off', a.leakOp === 0, 'max opacity ' + a.leakOp);
    ok('reduced motion (' + tag + '): no page errors', p.errs.length === 0, p.errs.join('|'));
    await p.context().close();
  }

  await b.close();
  fs.writeFileSync(path.join(__dirname, 'proof.json'), JSON.stringify(res, null, 1));
  const f = res.filter(r => !r.pass).length; console.log('\n' + (res.length - f) + ' pass, ' + f + ' fail'); process.exit(f ? 1 : 0);
})();
