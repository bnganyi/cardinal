// Bakes the procedural plates to WebP at build time, so the page does no image rendering at runtime.
// node bake.js <out.json> [quality]   -> {id:{d:dataURI,m:dataURI}} for each unique scene, plus {grain:dataURI}
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.join(__dirname, 'img'), SLOTS = JSON.parse(fs.readFileSync(path.join(__dirname, 'slots.json'), 'utf8'));
const OUT = process.argv[2], Q = parseFloat(process.argv[3] || '0.8');
const SIZES = { d: [1920, 1200], m: [840, 1050] };
(async () => {
  const src = fs.readdirSync(dir).filter(f => f.endsWith('.js')).sort().map(f => fs.readFileSync(path.join(dir, f), 'utf8')).join('\n');
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.setContent('<html><body></body></html>');
  await p.addScriptTag({ content: '(function(){' + src + ';window.Img=Img;})()' });
  const out = {}, ids = Object.keys(SLOTS).filter(k => !SLOTS[k].same);
  for (const id of ids) {
    const S = SLOTS[id]; out[id] = {};
    for (const k of ['d', 'm']) {
      const [w, h] = SIZES[k], t0 = Date.now();
      const url = await p.evaluate(([scene, w, h, o, q]) => {
        const r = Img.render(scene, w, h, o), L = r.layers, c = document.createElement('canvas'); c.width = L[0].width; c.height = L[0].height;
        const x = c.getContext('2d'); L.forEach(l => x.drawImage(l, 0, 0)); if (r.glow) { x.globalCompositeOperation = 'screen'; x.drawImage(r.glow, 0, 0); }
        return c.toDataURL('image/webp', q);
      }, [S.scene, w, h, S.o || {}, Q]);
      out[id][k] = url; console.log(id, k, w + 'x' + h, Math.round(url.length / 1024) + ' KB (base64)', (Date.now() - t0) + ' ms');
    }
  }
  // grain tile (160px, seeded so the build is reproducible)
  out.grain = await p.evaluate(() => { let a = 12345; const r = () => { a = (a * 1664525 + 1013904223) >>> 0; return a / 4294967296; }; const c = document.createElement('canvas'); c.width = c.height = 160; const x = c.getContext('2d'), im = x.createImageData(160, 160); for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = r() * 255; } x.putImageData(im, 0, 0); return c.toDataURL('image/png'); });
  fs.writeFileSync(OUT, JSON.stringify(out)); await b.close();
})();
