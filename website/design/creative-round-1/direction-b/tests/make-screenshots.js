// Produces ../screenshots/*.png (1440 and 390, device scale 1) and the three frame strips (raw frames in ../screenshots/frames/).
const L = require('./lib.js'), fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, '..', 'screenshots'), FR = path.join(OUT, 'frames');
fs.mkdirSync(FR, { recursive: true });
const scrollTo = (p, sel, off = 0) => p.evaluate(([s, o]) => { const e = document.querySelector(s); scrollTo(0, e.getBoundingClientRect().top + scrollY + o); }, [sel, off]);
const settle = (p, ms = 2600) => p.waitForTimeout(ms);

(async () => {
  const b = await L.launch();
  for (const [w, h, t] of [[1440, 900, 'desktop'], [390, 844, 'mobile']]) {
    let p = await L.open(b, { w, h });
    await L.allReady(p, 8); await settle(p, 3200);
    // hero: dusk city is first; force a known state for each
    await p.evaluate(() => { window.__b.stopCycle(); });
    await p.screenshot({ path: `${OUT}/${t}-01-hero-dusk.png` });
    await p.evaluate(() => window.__b.cycleHero()); await settle(p, 3000);
    await p.screenshot({ path: `${OUT}/${t}-02-hero-morning.png` });
    await scrollTo(p, '#products', -40); await settle(p); await p.screenshot({ path: `${OUT}/${t}-03-products.png` });
    for (const i of [0, 2, 4]) {
      await p.evaluate(i => { const c = document.querySelectorAll('.pcard')[i]; scrollTo(0, c.getBoundingClientRect().top + scrollY - (innerWidth < 600 ? 40 : 90)); }, i);
      await settle(p, 2800); await p.screenshot({ path: `${OUT}/${t}-04-stage-${['people', 'accord', 'procurement'][[0, 2, 4].indexOf(i)]}.png` });
    }
    await scrollTo(p, '#company', 0); await settle(p, 3200); await p.screenshot({ path: `${OUT}/${t}-05-about.png` });
    await scrollTo(p, '#contact', 0); await settle(p); await p.screenshot({ path: `${OUT}/${t}-06-footer.png` });
    await p.context().close();

    p = await L.open(b, { w, h, hash: '#/accord' });
    await L.allReady(p, 2); await settle(p, 3200);
    await p.screenshot({ path: `${OUT}/${t}-07-accord-top.png` });
    await p.evaluate(() => document.querySelectorAll('[data-reveal]').forEach(e => e.classList.add('in')));
    await settle(p, 1500);
    await p.screenshot({ path: `${OUT}/${t}-08-accord-full.png`, fullPage: true });
    await p.context().close();

    p = await L.open(b, { w, h, rm: true });
    await L.allReady(p, 8); await settle(p, 1800);
    await p.screenshot({ path: `${OUT}/${t}-09-reduced-motion-hero.png` });
    await scrollTo(p, '.pcard', -60); await settle(p, 1200);
    await p.screenshot({ path: `${OUT}/${t}-10-reduced-motion-products.png` });
    await p.context().close();
  }

  // ----- frame strips (desktop viewport, frames taken as fast as the browser allows; times recorded) -----
  const times = {};
  async function strip(name, p, trigger, n, gap) {
    const t0 = Date.now(); const ts = [];
    await trigger();
    for (let i = 0; i < n; i++) { ts.push(Date.now() - t0); await p.screenshot({ path: `${FR}/${name}-${i}.png` }); await p.waitForTimeout(gap); }
    times[name] = ts;
  }
  let p = await L.open(b, { w: 1440, h: 900 }); await L.allReady(p, 8); await settle(p, 3200); await p.evaluate(() => window.__b.stopCycle());
  await strip('hero-transition', p, () => p.evaluate(() => window.__b.cycleHero()), 6, 330);
  await settle(p, 1500);
  await scrollTo(p, '.pcard', -90); await settle(p, 2400);
  await strip('stage-wipe', p, () => p.evaluate(() => { const c = document.querySelectorAll('.pcard')[1]; scrollTo(0, c.getBoundingClientRect().top + scrollY - 90); }), 6, 260);
  await p.context().close();

  p = await L.open(b, { w: 1440, h: 900 }); await L.allReady(p, 8); await settle(p, 3200); await p.evaluate(() => window.__b.stopCycle());
  await scrollTo(p, '.pcard:nth-child(2) a', -300); await settle(p, 2200);
  const link = await p.evaluate(() => { const a = [...document.querySelectorAll('a')].find(a => /accord/i.test(a.getAttribute('href') || '') && a.closest('.pcard')); return a ? a.getAttribute('href') : null; });
  await strip('home-to-accord', p, () => p.evaluate(h => { window.__b.go ? window.__b.go('accord') : (location.hash = h); }, link), 7, 120);
  fs.writeFileSync(`${FR}/timings.json`, JSON.stringify(times, null, 1));
  await b.close();
  console.log('done', JSON.stringify(times));
})();
