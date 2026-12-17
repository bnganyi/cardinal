// Captures every screenshot in ../screenshots (dsf 1). Needs playwright + python3 with Pillow.
//   NODE_PATH=$(npm root -g) node make-screenshots.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html'); const OUT = path.resolve(__dirname, '..', 'screenshots'); const TMP = path.join(OUT, '_tmp');
fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(TMP, { recursive: true });
const KEYS = ['people', 'accord', 'connect', 'trade', 'procurement'];
(async () => {
  const b = await chromium.launch();
  for (const [vw, vh, tag] of [[1440, 900, '1440'], [390, 844, '390']]) {
    const mob = vw < 500;
    const mk = async (o = {}) => { const ctx = await b.newContext({ viewport: { width: vw, height: vh }, deviceScaleFactor: 1, isMobile: mob, hasTouch: mob, ...o }); return { ctx, p: await ctx.newPage() }; };
    const shot = (p, name) => p.screenshot({ path: path.join(OUT, `${name}-${tag}.png`) });
    // hero, two states
    { const { ctx, p } = await mk(); await p.goto(FILE); await p.waitForTimeout(3200); await shot(p, '01-hero-a');
      if (!mob) { await p.mouse.move(1180, 210, { steps: 6 }); await p.waitForTimeout(1600); } await p.evaluate(y => scrollTo(0, y), mob ? 150 : 130); await p.waitForTimeout(1800); await shot(p, '02-hero-b');
      // products: each colour world takes over
      for (const [i, k] of KEYS.entries()) { await p.evaluate(k => document.querySelector(`.prow[data-k=${k}]`).scrollIntoView({ block: 'center', behavior: 'instant' }), k); await p.waitForTimeout(2000); await shot(p, `0${3 + i}-products-${k}`); }
      await p.evaluate(() => scrollTo(0, scrollY + document.querySelector('#company').getBoundingClientRect().top - (innerHeight > 800 && innerWidth > 500 ? 120 : 60))); await p.waitForTimeout(2000); await shot(p, '08-about');
      // frame strip of the environment evolving with scroll
      const frames = []; const stops = [['hero', null], ['people', 'people'], ['accord', 'accord'], ['connect', 'connect'], ['procurement', 'procurement'], ['about', '#company']];
      for (const [n, k] of stops) { if (n === 'hero') await p.evaluate(() => scrollTo(0, 0)); else if (k.startsWith('#')) await p.evaluate(sel => scrollTo(0, scrollY + document.querySelector(sel).getBoundingClientRect().top - 90), k); else await p.evaluate(k => document.querySelector(`.prow[data-k=${k}]`).scrollIntoView({ block: 'center', behavior: 'instant' }), k); await p.waitForTimeout(1900); const f = path.join(TMP, `env-${tag}-${frames.length}.png`); await p.screenshot({ path: f }); frames.push(f); }
      await ctx.close(); }
    // Accord top + stitched full page
    { const { ctx, p } = await mk(); await p.goto(FILE + '#/accord'); await p.waitForTimeout(3000); await shot(p, '09-accord-top');
      await p.evaluate(() => document.documentElement.classList.add('reveal-all')); const total = await p.evaluate(() => document.documentElement.scrollHeight); let i = 0;
      for (let y = 0; y < total; y += vh) { const yy = Math.min(y, total - vh); await p.evaluate(y => scrollTo(0, y), yy); if (i === 1) await p.addStyleTag({ content: '.hdr{visibility:hidden}' }); await p.waitForTimeout(1100); await p.screenshot({ path: path.join(TMP, `acc-${tag}-${String(i).padStart(2, '0')}-${yy}.png`) }); i++; if (yy === total - vh) break; }
      await ctx.close(); }
    // reduced-motion hero + accord
    { const { ctx, p } = await mk({ reducedMotion: 'reduce' }); await p.goto(FILE); await p.waitForTimeout(1500); await shot(p, '10-hero-reduced-motion'); await p.goto(FILE + '#/accord'); await p.waitForTimeout(1200); await shot(p, '11-accord-reduced-motion'); await ctx.close(); }
    // home -> Accord transition frames: the flood animation is sought to fixed moments so the frames are exact
    { const { ctx, p } = await mk(); await p.goto(FILE); await p.waitForTimeout(2000); await p.evaluate(() => document.querySelector('.prow[data-k=accord]').scrollIntoView({ block: 'center', behavior: 'instant' })); await p.waitForTimeout(1800);
      const box = await p.locator('.pname a').boundingBox(); const log = []; let k = 0; const snap = async label => { await p.screenshot({ path: path.join(TMP, `tr-${tag}-${String(k).padStart(2, '0')}.png`) }); log.push(label); k++; };
      await snap('before the click'); await p.mouse.click(box.x + 20, box.y + 14);
      for (const t of [200, 380, 560]) { await p.evaluate(t => document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.id === 'flood').forEach(a => { a.pause(); a.currentTime = t; }), t); await p.waitForTimeout(60); await snap(`flood at ${t} of 720 ms`); }
      await p.evaluate(() => document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.id === 'flood').forEach(a => a.play())); await p.waitForTimeout(1050); await snap('Accord colour holds, page revealed beneath'); await p.waitForTimeout(1900); await snap('settled');
      fs.writeFileSync(path.join(TMP, `tr-${tag}.json`), JSON.stringify(log)); await ctx.close(); }
  }
  await b.close();
  execFileSync('python3', [path.join(__dirname, 'stitch.py'), TMP, OUT], { stdio: 'inherit' }); fs.rmSync(TMP, { recursive: true, force: true });
  console.log(fs.readdirSync(OUT).join('\n'));
})();
