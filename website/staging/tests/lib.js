// Shared helpers for the staging checks (ported from website/design/site/tests/lib.js). Needs playwright and axe-core resolvable:
//   export NODE_PATH=$(npm root -g):<a folder whose node_modules has axe-core>/node_modules && node website/staging/tests/check.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
exports.ROOT = ROOT; exports.REPO = path.resolve(ROOT, '..', '..');
exports.BASE = 'http://127.0.0.1:4173';   // set by the check before any page opens
exports.ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];
exports.KEYS = ['people', 'accord', 'connect', 'trade', 'procurement'];
exports.ROUTES = ['', 'products/people/', 'products/accord/', 'products/connect/', 'products/trade/', 'products/procurement/', 'contact/', 'privacy/', 'nowhere/'];
exports.launch = () => chromium.launch({ args: exports.ARGS });
exports.open = async (b, { w = 1440, h = 900, path: rp = '', rm = false, qs = '', wait = 1800, touch = false, base, js = true } = {}) => {
  const ctx = await b.newContext({ javaScriptEnabled: js, viewport: { width: w, height: h }, reducedMotion: rm ? 'reduce' : 'no-preference', hasTouch: touch, isMobile: touch });
  const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') p.errs.push(m.text()); });
  let url = (base || exports.BASE) + '/' + rp; if (qs) url += (url.includes('?') ? '&' : '?') + qs.replace(/^\?/, ''); p.resp = await p.goto(url); await p.waitForTimeout(wait); p.ctx = ctx; return p;
};
// Playwright's own click()/tap() on a phone-emulated page sometimes scrolls the page first (it judges the element outside the viewport). A person's tap does not, so
// tests that must not disturb the scroll position tap at the element's centre instead.
exports.tap = async (p, sel) => { const bb = await (await p.$(sel)).boundingBox(); await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); };
exports.norm = s => s.replace(/\s+/g, ' ').trim();
// the approved corpus is built from the Markdown itself, not from content.json: bracketed editorial lines are NOT public copy and are excluded
exports.corpus = () => {
  const md = fs.readFileSync(path.join(exports.REPO, 'docs', 'proposed', 'CRD-WEB-002_Website_Copy.md'), 'utf8');
  const lines = [];
  for (let l of md.split('\n')) {
    l = l.trim(); const nav = /^\[(Navigation|Footer)\]\s*(.+)$/.exec(l); if (nav) { nav[2].split(' · ').forEach(x => lines.push(x.trim())); continue; }
    if (!l || l.startsWith('[') || l.startsWith('|') || l.startsWith('---')) continue;
    l = l.replace(/^#+\s*/, '').replace(/^- /, '').replace(/\*\*/g, '').replace(/(^|\s)\*([^*]+)\*/g, '$1$2').replace(/\s*\[[^\]]*\]\s*/g, ' ');
    lines.push(exports.norm(l));
  }
  const names = ['People', 'Accord', 'Connect', 'Trade', 'Procurement'];
  lines.push('We’ve received your enquiry. Our team will review your message and reply by email.');
  names.forEach(n => lines.push(`We’ve received your enquiry about Cardinal ${n}. Our team will review your message and reply by email.`));
  names.forEach(n => lines.push('Cardinal ' + n));
  return lines.join(' | ');
};
exports.proto = () => { const P = JSON.parse(fs.readFileSync(path.join(ROOT, 'src', 'proto.json'), 'utf8')); return [...Object.values(P.fieldErrors), ...P.privacyPlaceholders, P.notFound.heading, P.notFound.link, 'Skip to content', 'Cardinal', '.', P.noJsFormNote]; };
exports.visibleText = page => page.evaluate(() => {
  const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const n = w.currentNode, t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE', 'OPTION'].includes(el.tagName)) continue;
    let hidden = false, ah = false; for (let p = el; p; p = p.parentElement) { const cs = getComputedStyle(p); if (cs.display === 'none' || cs.visibility === 'hidden') hidden = true; if (p.getAttribute('aria-hidden') === 'true') ah = true; if (p.hidden) hidden = true; }
    if (hidden) continue; const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
    out.push({ t, ah, cls: el.className && el.className.baseVal === undefined ? el.className : '' });
  }
  return out;
});
exports.sweep = async (page, vh) => { const H = await page.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y <= H; y += vh * 0.7) { await page.evaluate(y => scrollTo(0, y), y); await page.waitForTimeout(100); } await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(900); };
exports.axeSrc = () => fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
exports.axe = (page) => page.evaluate(async src => { if (!window.axe) eval(src); return (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => v.id + ' x' + v.nodes.length + ' ' + (v.nodes[0] && v.nodes[0].target ? v.nodes[0].target.join(' ') : '')); }, exports.axeSrc());
exports.report = (results, file, title) => {
  const pass = results.filter(r => r.ok).length;
  fs.writeFileSync(path.join(ROOT, file + '.json'), JSON.stringify(results, null, 1));
  fs.writeFileSync(path.join(ROOT, file + '.md'), `# ${title}\n\n${pass} pass, ${results.length - pass} fail. Headless Chromium, software rendered; no people, no assistive technology, no other browsers.\n\n| Check | Result | Detail |\n|---|---|---|\n` + results.map(r => `| ${r.name} | ${r.ok ? 'pass' : '**FAIL**'} | ${String(r.detail || '').replace(/\|/g, '/')} |`).join('\n') + '\n');
  console.log(`\n${pass} pass, ${results.length - pass} fail`);
};
