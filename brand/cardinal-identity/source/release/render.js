// node render.js jobs.json  -- renders PNG (inline SVG, transparent) and PDF (html file) jobs with Chromium
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch(); const p = await b.newPage(); const p2 = await (await b.newContext({ deviceScaleFactor: 2 })).newPage(); const p1 = await (await b.newContext({ deviceScaleFactor: 1 })).newPage(); let n = 0;
  for (const j of jobs) {
    fs.mkdirSync(path.dirname(j.out), { recursive: true });
    if (j.type === 'png') {
      await p.setViewportSize({ width: j.w, height: j.h });
      await p.setContent(`<!DOCTYPE html><html><body style="margin:0;background:transparent;line-height:0">${j.svg}</body></html>`);
      await p.screenshot({ path: j.out, omitBackground: true, clip: { x: 0, y: 0, width: j.w, height: j.h } }); n++;
    } else if (j.type === 'pdf') {
      await p.goto('file://' + j.html); await p.evaluate(() => document.fonts.ready);
      await p.pdf({ path: j.out, printBackground: true, preferCSSPageSize: true }); n++;
    } else if (j.type === 'shot') {
      const q = j.dsf === 1 ? p1 : p2;
      await q.setViewportSize({ width: j.w, height: j.h }); await q.goto('file://' + j.html); await q.evaluate(() => document.fonts.ready);
      const loc = j.sel ? q.locator(j.sel).first() : null;
      if (loc) await loc.screenshot({ path: j.out, omitBackground: !!j.transparent }); else await q.screenshot({ path: j.out, fullPage: true }); n++;
    }
  }
  await b.close(); console.log('rendered', n);
})();
