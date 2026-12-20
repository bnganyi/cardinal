// Whole-site checks for the staging build (ported and extended from website/design/site/tests/check.js).
// dist/ is served by a PLAIN static server (no history fallback; 404.html for unknown paths), so the pages must stand on their own.
//   export NODE_PATH=$(npm root -g):<folder with node_modules/axe-core>/node_modules ; python3 website/staging/build.py ; node website/staging/tests/check.js
const fs = require('fs'), path = require('path'), cp = require('child_process'), os = require('os');
const L = require('./lib'), S = require('./server'); const { norm } = L;
const results = []; const log = (name, ok, detail) => { results.push({ name, ok: !!ok, detail: detail || '' }); console.log(ok ? 'PASS' : 'FAIL', name, detail || ''); };
const DIST = path.join(L.ROOT, 'dist'), SRC = path.join(L.ROOT, 'src');
const CORPUS = L.corpus(), PROTO = L.proto(); const okText = t => CORPUS.includes(t) || PROTO.includes(t);
const C = JSON.parse(fs.readFileSync(path.join(SRC, 'content.json'), 'utf8')), PR = JSON.parse(fs.readFileSync(path.join(SRC, 'proto.json'), 'utf8'));
const SITE = 'https://staging.example.invalid';
const FILEOF = r => r === '' ? 'index.html' : r.startsWith('nowhere') ? '404.html' : r + 'index.html';
const html = r => fs.readFileSync(path.join(DIST, FILEOF(r)), 'utf8');
// titles as written in website/design/site/spec/ROUTES.md (the table), descriptions are the approved text
const TITLES = { '': 'Cardinal · Run with confidence.', 'products/people/': 'Cardinal People · Workforce management and payroll', 'products/accord/': 'Cardinal Accord · Financial services software', 'products/connect/': 'Cardinal Connect · Payments hub', 'products/trade/': 'Cardinal Trade · Commerce and distribution management', 'products/procurement/': 'Cardinal Procurement · Enterprise procurement and contracting', 'contact/': 'Talk to Cardinal · Cardinal', 'privacy/': 'How we use your information · Cardinal', 'nowhere/': 'Page not found · Cardinal' };
const DESCS = { '': 'Cardinal designs enterprise software for Africa. We believe the size of your organisation should never limit the quality of the systems you can rely on.', 'contact/': 'What would you like to make easier for your organisation?', 'privacy/': 'How we use your information.', 'nowhere/': '' };
for (const k of L.KEYS) DESCS[`products/${k}/`] = C.products[k].lead;
const attr = (h, re) => { const m = re.exec(h); return m ? m[1].replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>') : null; };
const meta = (h, n) => attr(h, new RegExp(`<meta (?:name|property)="${n}" content="([^"]*)"`));
function jpegSize(f) { const b = fs.readFileSync(f); let i = 2; while (i < b.length) { if (b[i] !== 0xFF) { i++; continue; } const m = b[i + 1]; if (m >= 0xC0 && m <= 0xC3) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; i += 2 + b.readUInt16BE(i + 2); } return null; }
function resolveLocal(root, u) { u = u.split('#')[0].split('?')[0]; if (!u.startsWith('/')) return true; const p = path.join(root, u); if (fs.existsSync(p) && fs.statSync(p).isFile()) return true; return fs.existsSync(path.join(p, 'index.html')); }
async function copyCheck(page, label) {
  const texts = await L.visibleText(page); const bad = texts.filter(x => !x.ah && !okText(x.t));
  log(`copy fidelity ${label}`, bad.length === 0, bad.length ? bad.slice(0, 4).map(x => `"${x.t.slice(0, 70)}"`).join('; ') : texts.length + ' text nodes, all approved or declared');
}
const mustFor = r => { let must = []; if (r === '') must = [C.home.tagline, C.home.intro, C.home.cta, ...C.home.products.flatMap(x => [x.name, x.kind, x.text]), C.home.about[0], C.home.about[1], C.home.aboutCta];
  const m = /^products\/(\w+)\/$/.exec(r); if (m) { const d = C.products[m[1]]; must = [d.name, d.kind, d.headline, d.lead, d.cta, d.closing, ...d.groups.flatMap(g => [g.heading, g.paragraph, ...(g.items || []).flatMap(i => [i.b, i.t])]).filter(Boolean)]; }
  if (r === 'contact/') must = [C.contact.heading, C.contact.question, C.contact.topicLabel, ...Object.values(C.contact.labels), C.contact.notice, C.contact.noticeLink, C.contact.submit, C.contact.states.prototype]; return must; };
const FILL = async (p, o = {}) => { await p.fill('#name', o.name ?? 'Test Person'); await p.fill('#email', o.email ?? 'test@example.com'); await p.fill('#message', o.message ?? 'A short note.'); };
const emptyErrVisible = p => p.evaluate(() => [...document.querySelectorAll('.ferr')].filter(e => !e.textContent.trim()).filter(e => { const cs = getComputedStyle(e), r = e.getBoundingClientRect(), b = getComputedStyle(e, '::before'); return cs.display !== 'none' || r.width > 0 || r.height > 0 || (b.content !== 'none' && b.display !== 'none' && e.offsetParent !== null); }).length);
const clickLink = (p, href) => p.evaluate(h => { const a = document.createElement('a'); a.href = h; a.textContent = 'x'; document.body.appendChild(a); a.click(); a.remove(); }, href);
const weigh = async (b, path_, w, h, touch) => {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch }); const p = await ctx.newPage(); const rs = [];
  p.on('requestfinished', async r => { try { const s = await r.sizes(), rsp = await r.response(); rs.push({ url: r.url(), type: r.resourceType(), bytes: s.responseBodySize + s.responseHeadersSize, status: rsp.status() }); } catch (e) { } });
  await p.goto(L.BASE + '/' + path_); await p.waitForTimeout(4500); await ctx.close(); return rs;
};

(async () => {
  cp.execSync('python3 build.py', { cwd: L.ROOT, stdio: 'inherit' });   // one command, from the repo: builds dist/
  const sv = await S.start(DIST, 4173); L.BASE = sv.base; const mock = await S.startMock(4174); const b = await L.launch();
  const man = JSON.parse(fs.readFileSync(path.join(DIST, 'build-manifest.json'), 'utf8'));

  // ============ static checks on the files
  { const md = fs.readFileSync(path.join(L.REPO, 'docs', 'proposed', 'CRD-WEB-002_Website_Copy.md')); const sha = require('crypto').createHash('sha256').update(md).digest('hex');
    log('manifest records the copy source version and its sha256', man.copySource.sha256 === sha && /^v[\d.]+ · /.test(man.copySource.version), man.copySource.version + ' ' + sha.slice(0, 12));
    log('manifest lists every file with a hash; mode staging', Object.keys(man.files).length > 100 && man.settings.mode === 'staging', Object.keys(man.files).length + ' files');
    const files = []; (function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : files.push(path.relative(DIST, p)); } })(DIST);
    log('every file in dist/ is in the manifest (except the manifest)', files.filter(f => f !== 'build-manifest.json').every(f => man.files[f]), '');
  }
  for (const r of L.ROUTES) {
    const h = html(r), tag = '#/' + r;
    log(`page file exists and is a complete document ${r || '/'}`, /^<!DOCTYPE html>/.test(h) && /<\/html>\s*$/.test(h) && /<main id="main"/.test(h), FILEOF(r));
    log(`title and description exactly as the reference ${r || '/'}`, attr(h, /<title>([^<]*)<\/title>/) === TITLES[r] && (r === 'nowhere/' || meta(h, 'description') === DESCS[r]), attr(h, /<title>([^<]*)<\/title>/));
    const canon = attr(h, /<link rel="canonical" href="([^"]*)"/), want = SITE + (r === '' ? '/' : r.startsWith('nowhere') ? '/' : '/' + r);
    log(`canonical from SITE_URL ${r || '/'}`, canon === want, canon);
    log(`noindex,nofollow meta (staging) ${r || '/'}`, meta(h, 'robots') === 'noindex, nofollow', '');
    if (r !== 'nowhere/') {
      const img = meta(h, 'og:image'), f = img && path.join(DIST, img.replace(SITE, '')), sz = f && fs.existsSync(f) ? jpegSize(f) : null;
      const need = ['og:type', 'og:site_name', 'og:title', 'og:description', 'og:url', 'og:image', 'og:image:width', 'og:image:height', 'og:image:alt', 'twitter:card', 'twitter:title', 'twitter:description', 'twitter:image'].filter(n => !meta(h, n));
      log(`open graph and twitter tags; og:image exists at 1200x630 ${r || '/'}`, need.length === 0 && sz && sz[0] === 1200 && sz[1] === 630 && meta(h, 'twitter:card') === 'summary_large_image' && meta(h, 'og:title') === TITLES[r], need.join(',') + ' ' + (sz || 'missing').join?.('x'));
    }
  }
  { const ts = L.ROUTES.map(r => TITLES[r]); const ds = L.ROUTES.filter(r => r !== 'nowhere/').map(r => meta(html(r), 'description')); log('unique titles and descriptions', new Set(ts).size === ts.length && new Set(ds).size === ds.length, ''); }
  { const rb = fs.readFileSync(path.join(DIST, 'robots.txt'), 'utf8'), hd = fs.readFileSync(path.join(DIST, '_headers'), 'utf8'), sm = fs.readFileSync(path.join(DIST, 'sitemap.xml'), 'utf8');
    log('staging: robots.txt disallows all and has no Sitemap line', /Disallow: \/\s/.test(rb) && !/Sitemap/i.test(rb), JSON.stringify(rb));
    log('staging: _headers sets X-Robots-Tag noindex; hashed assets immutable; HTML no-cache', /X-Robots-Tag: noindex, nofollow/.test(hd) && /\/assets\/\*\n  Cache-Control: public, max-age=31536000, immutable/.test(hd) && /\/\n  Cache-Control: no-cache/.test(hd), '');
    log('sitemap.xml lists the eight pages', (sm.match(/<loc>/g) || []).length === 8 && sm.includes(SITE + '/products/accord/'), ''); }
  { let broken = [], n = 0; const all = [...L.ROUTES.map(r => html(r)), fs.readFileSync(path.join(DIST, man.files ? Object.keys(man.files).find(f => /assets\/app\.\w+\.css$/.test(f)) : ''), 'utf8')];
    for (const h of all) for (const m of h.matchAll(/(?:href|src)="(\/[^"]*)"|url\((\/[^)]+)\)|imagesrcset="([^"]*)"|srcset="([^"]*)"/g)) { const us = m[1] ? [m[1]] : m[2] ? [m[2]] : (m[3] || m[4]).split(',').map(x => x.trim().split(/\s+/)[0]); for (const u of us) { n++; if (!resolveLocal(DIST, u)) broken.push(u); } }
    log('every internal link and asset resolves to a file in dist/', broken.length === 0 && n > 400, n + ' references' + (broken.length ? '; missing: ' + broken.slice(0, 4).join(' ') : '')); }
  { const blob = L.ROUTES.map(r => html(r)).join('') + Object.keys(man.files).filter(f => /\.(js|css)$/.test(f)).map(f => fs.readFileSync(path.join(DIST, f), 'utf8')).join('');
    const ext = [...blob.matchAll(/(?:src|href|action)="(https?:\/\/[^"]+)"|url\((https?:[^)]+)\)|fetch\(['"]https?:/g)].map(m => m[1] || m[2] || m[0]).filter(u => !/staging\.example\.invalid/.test(u));
    log('no third-party or external references, no analytics', ext.length === 0 && !/google-analytics|gtag\(|plausible\.io|segment\.com|hotjar/i.test(blob), ext.slice(0, 3).join(' ')); }

  // ============ production mode: built to a temp folder (not committed), checked, discarded
  { const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'cardinal-prod-'));
    cp.execSync(`python3 build.py --out ${tmp}`, { cwd: L.ROOT, env: { ...process.env, SITE_MODE: 'production', SITE_URL: 'https://www.example.com', FORM_ENDPOINT: 'https://forms.example.com/enquiry' }, stdio: 'pipe' });
    const ph = fs.readFileSync(path.join(tmp, 'products/accord/index.html'), 'utf8'), ch = fs.readFileSync(path.join(tmp, 'contact/index.html'), 'utf8'), rb = fs.readFileSync(path.join(tmp, 'robots.txt'), 'utf8'), hd = fs.readFileSync(path.join(tmp, '_headers'), 'utf8');
    log('production: pages are indexable (no noindex), canonical from SITE_URL', meta(ph, 'robots') === 'index, follow' && attr(ph, /<link rel="canonical" href="([^"]*)"/) === 'https://www.example.com/products/accord/' && !/noindex/.test(hd + ph), '');
    log('production: robots.txt allows all with a Sitemap line', /Allow: \//.test(rb) && /Sitemap: https:\/\/www\.example\.com\/sitemap\.xml/.test(rb) && !/Disallow: \/\s/.test(rb), JSON.stringify(rb));
    log('production: no demonstration notice, form posts to the endpoint without script', !/This is a demonstration/.test(ch) && /<form id="enq"[^>]*method="post" action="https:\/\/forms\.example\.com\/enquiry"/.test(ch) && !/disabled/.test(/<button class="btn btn--dark" type="submit" id="send"[^>]*>/.exec(ch)[0]), '');
    log('production: 404 page stays noindex', meta(fs.readFileSync(path.join(tmp, '404.html'), 'utf8'), 'robots') === 'noindex, nofollow', '');
    const bad = (() => { try { cp.execSync(`python3 build.py --out ${tmp}x`, { cwd: L.ROOT, env: { ...process.env, SITE_MODE: 'production', SITE_URL: 'https://www.example.com', FORM_ENDPOINT: '' }, stdio: 'pipe' }); return false; } catch (e) { return true; } })();
    log('production build refuses to run without an endpoint (never a simulator)', bad, ''); fs.rmSync(tmp, { recursive: true, force: true }); }
  // endpoint build for the form tests below (staging mode, endpoint is the mock on another port: also proves the cross-origin request works)
  const tmpE = fs.mkdtempSync(path.join(os.tmpdir(), 'cardinal-ep-')); cp.execSync(`python3 build.py --out ${tmpE}`, { cwd: L.ROOT, env: { ...process.env, FORM_ENDPOINT: mock.url }, stdio: 'pipe' });
  const svE = await S.start(tmpE, 4175);

  // ============ weights (Home and a product page, 390 and 1440)
  for (const [w, h, touch] of [[390, 844, true], [1440, 900, false]]) for (const pth of ['', 'products/accord/']) {
    const rs = await weigh(b, pth, w, h, touch), kb = x => Math.round(x / 1024);
    const crit = rs.filter(r => /\.(html|css|js|woff2)$/.test(new URL(r.url).pathname) || r.type === 'document' || (r.type === 'image' && /-hero|hero-a/.test(r.url)) ).reduce((a, r) => a + r.bytes, 0), total = rs.reduce((a, r) => a + r.bytes, 0), js = rs.filter(r => r.type === 'script').reduce((a, r) => a + r.bytes, 0);
    const plates = rs.filter(r => r.type === 'image' && /\/assets\/img\//.test(r.url));
    log(`first load critical (HTML+CSS+JS+fonts+first plate) <= 350 KB, ${w}px /${pth}`, crit <= 350 * 1024, kb(crit) + ' KB over the network (compressed)');
    log(`first view data <= 700 KB, ${w}px /${pth}`, total <= 700 * 1024, kb(total) + ' KB in all, ' + rs.length + ' requests; JS ' + kb(js) + ' KB');
    log(`plates load by need: ${w}px /${pth} fetches only its first plate(s) before scrolling`, pth === '' ? plates.length <= 2 : plates.length <= 2, plates.map(r => path.basename(new URL(r.url).pathname)).join(' '));
    log(`plate format and width fit the screen, ${w}px /${pth}`, plates.every(r => /\.avif$/.test(r.url) || /hero-b/.test(r.url)) && plates.every(r => w < 761 ? /-m-/.test(r.url) : /-d-/.test(r.url)) && !plates.some(r => /-(1920|840)\./.test(r.url) && w < 761 && /-d-/.test(r.url)), '');
    log(`no failed requests and none to another origin, ${w}px /${pth}`, rs.every(r => r.status < 400 && new URL(r.url).origin === L.BASE) && !rs.some(r => /^(POST|PUT)/.test(r.method || '')), '');
  }

  // ============ JavaScript OFF: every route
  for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone']]) for (const r of L.ROUTES) {
    const p = await L.open(b, { w: vw, h: vh, path: r, js: false, wait: 700 }); const tag = `JS off ${label} /${r}`;
    log(`${tag}: HTTP status`, p.resp.status() === (r === 'nowhere/' ? 404 : 200), p.resp.status());
    { const H = await p.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y < H; y += 600) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(120); } await p.evaluate(() => scrollTo(0, 0)); }
    await p.waitForTimeout(500); await copyCheck(p, tag);
    const all = norm(await p.evaluate(() => document.body.innerText)); const must = mustFor(r), miss = must.filter(x => !all.includes(norm(x)));
    if (must.length) log(`${tag}: all approved copy present`, miss.length === 0, miss.length ? 'missing: ' + miss.slice(0, 3).map(x => x.slice(0, 50)).join('; ') : must.length + ' strings');
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`${tag}: no horizontal scroll`, sw[0] <= sw[1] + 1, sw.join('/'));
    { // timers do not run in a page with JavaScript disabled, and axe needs them: the same static HTML is audited with page scripts blocked by a CSP instead (only the <noscript> note differs)
      const c2 = await b.newContext({ viewport: { width: vw, height: vh } }); await c2.route('**/*', async rt => { const rs = await rt.fetch(); await rt.fulfill({ response: rs, headers: { ...rs.headers(), 'content-security-policy': "script-src 'none'" } }); });
      const q = await c2.newPage(); await q.goto(L.BASE + '/' + r); await q.waitForTimeout(500); await q.evaluate(L.axeSrc()); const ax = await L.axe(q);
      log(`${tag}: axe (scripts blocked)`, ax.length === 0 && (await q.evaluate(() => document.documentElement.className)) === 'rm', ax.join(', ')); await c2.close(); }
    if (r === '' || r.startsWith('products')) {
      const im = await p.evaluate(() => [...document.querySelectorAll('.slot img')].map(i => ({ ok: i.complete && i.naturalWidth > 0, alt: !!i.alt, vis: i.getBoundingClientRect().width > 0 })));
      log(`${tag}: every plate is a real image with alt text and loaded`, im.length >= 2 && im.every(i => i.ok && i.alt), im.length + ' images');
    }
    if (r === '') { const nav = await p.evaluate(() => ({ hdr: [...document.querySelectorAll('#hdr nav a')].map(a => a.getAttribute('href')), cards: [...document.querySelectorAll('.pname a')].map(a => a.getAttribute('href')), jump: document.querySelectorAll('.plist a').length }));
      log(`${tag}: nav and the five product names are real links`, nav.hdr.join() === '/#products,/#company,/contact/' && nav.cards.join() === L.KEYS.map(k => `/products/${k}/`).join() && nav.jump === 5, JSON.stringify(nav)); }
    if (r === 'contact/') {
      const f = await p.evaluate(() => ({ form: !!document.querySelector('form#enq'), labels: [...document.querySelectorAll('#enq .field')].every(f => document.querySelector(`label[for="${f.dataset.field}"]`)), dis: document.getElementById('send').disabled, note: !!document.querySelector('.nojs') && getComputedStyle(document.querySelector('.nojs')).display !== 'none' }));
      log(`${tag}: a real labelled form; with no endpoint the button is off and a declared note says why`, f.form && f.labels && f.dis && f.note, JSON.stringify(f));
      const dflt = await p.evaluate(() => { const s = document.getElementById('topic'); return s ? s.options[s.selectedIndex].value : ''; });
      log(`${tag}: with no preselected product the Topic defaults to General enquiry (not the first product)`, dflt === 'general', dflt);
    }
    log(`${tag}: no empty form error row visible`, (await emptyErrVisible(p)) === 0, ''); await p.ctx.close();
  }

  // ============ JavaScript ON: every route at phone and desktop (and narrow)
  { const p = await L.open(b, { path: '', wait: 2200 }); const dup = () => p.evaluate(() => { const c = {}; document.querySelectorAll('[id]').forEach(e => { c[e.id] = (c[e.id] || 0) + 1; }); return Object.keys(c).filter(k => c[k] > 1).join(','); });
    log('ids are unique at load', (await dup()) === '', await dup());
    await p.evaluate(() => { window.__sentinel = 1; }); await clickLink(p, '/products/procurement/'); await p.waitForTimeout(1500); log('ids are unique while a tile is in flight, with two pages in one document', (await dup()) === '', await dup());
    await p.waitForTimeout(3500); const glyph = await p.evaluate(() => { const t = document.querySelector('#view-p-procurement .eyebrow .pcard__tile svg'); const m = t.querySelector('mask'); return !!m && t.querySelector('[mask]').getAttribute('mask') === 'url(#' + m.id + ')' && document.querySelectorAll('#' + CSS.escape(m.id)).length === 1; });
    log('the product page tile keeps its glyph (procurement)', glyph, '');
    log('a link click swaps the page without a full reload; URL, title and canonical follow', await p.evaluate(() => window.__sentinel === 1 && location.pathname === '/products/procurement/' && /^Cardinal Procurement/.test(document.title) && document.querySelector('link[rel=canonical]').href === 'https://staging.example.invalid/products/procurement/'), '');
    await p.ctx.close(); }
  for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone'], [320, 640, 'narrow']]) for (const r of L.ROUTES) {
    const reqs = []; const p0 = await (async () => { const ctx = await b.newContext({ viewport: { width: vw, height: vh } }); const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !(r.startsWith('nowhere') && /404/.test(m.text()))) p.errs.push(m.text()); }); p.on('request', q => reqs.push(q)); p.ctx = ctx; p.resp = await p.goto(L.BASE + '/' + r); await p.waitForTimeout(2600); return p; })();
    const p = p0, tag = `${label} /${r}`;
    log(`no network request except same-origin GETs on load ${tag}`, reqs.every(q => q.method() === 'GET' && new URL(q.url()).origin === L.BASE), reqs.length + ' requests');
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`no horizontal scroll ${tag}`, sw[0] <= sw[1] + 1, sw.join('/'));
    if (label !== 'narrow') {
      await L.sweep(p, vh); await copyCheck(p, tag); const all = norm(await p.evaluate(() => document.body.innerText)); const must = mustFor(r), miss = must.filter(x => !all.includes(norm(x)));
      if (must.length) log(`all approved copy present ${tag}`, miss.length === 0, miss.length ? 'missing: ' + miss.slice(0, 3).map(x => x.slice(0, 50)).join('; ') : must.length + ' strings');
      const ax = await L.axe(p); log(`axe ${tag}`, ax.length === 0, ax.join(', '));
      log(`no empty form error row visible before an error ${tag}`, (await emptyErrVisible(p)) === 0, '');
    }
    log(`no script errors ${tag}`, p.errs.length === 0, p.errs.slice(0, 2).join(' | ')); await p.ctx.close();
  }
  for (const w of [1920, 2560]) for (const r of ['', 'products/accord/', 'contact/']) { const p = await L.open(b, { w, h: Math.round(w * 9 / 16), path: r, wait: 2000 }); const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`no horizontal scroll ${w} /${r}`, sw[0] <= sw[1] + 1, sw.join('/')); await p.ctx.close(); }
  for (const w of [390, 320]) for (const r of L.ROUTES) {
    const p = await L.open(b, { w, h: 700, path: r, wait: 1400 }); await p.addStyleTag({ content: 'html{font-size:200%!important}' }); await p.waitForTimeout(900);
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`200% text, no horizontal scroll ${w} /${r}`, sw[0] <= sw[1] + 1, sw.join('/')); await p.ctx.close();
  }

  // ============ the form (simulator, staging)
  {
    const p = await L.open(b, { path: 'contact/?topic=procurement&from=procurement', wait: 1800 }); const reqs = []; p.on('request', q => reqs.push(q));
    log('Contact opens with the product topic preselected and visible', await p.inputValue('#topic') === 'procurement' && await p.isVisible('#topic'), '');
    log('the demonstration notice is shown (staging, simulator)', norm(await p.textContent('.proto')) === C.contact.states.prototype, '');
    log('Back link names the originating product', (await p.textContent('#backlink span')).trim() === 'Cardinal Procurement' && (await p.getAttribute('#backlink', 'href')) === '/products/procurement/', '');
    log('no empty form error row before an error', (await emptyErrVisible(p)) === 0, '');
    await p.fill('#name', 'Kept Name'); await p.click('#send'); await p.waitForTimeout(300);
    log('missing details: focus moves to the error summary', await p.evaluate(() => document.activeElement && document.activeElement.id) === 'errsum', '');
    log('missing details: inline errors beside the empty fields only', await p.evaluate(() => [...document.querySelectorAll('.field.is-bad')].map(f => f.dataset.field).join()) === 'email,message', '');
    log('missing details: exactly the empty fields show an error row', await p.evaluate(() => [...document.querySelectorAll('.ferr')].filter(e => e.getBoundingClientRect().height > 0).length) === 2, '');
    log('missing details: valid entry retained', await p.inputValue('#name') === 'Kept Name', '');
    await copyCheck(p, 'form: missing details'); log('axe form: missing details', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    await p.fill('#email', 'nope'); await p.fill('#message', 'x'); await p.click('#send'); await p.waitForTimeout(200);
    log('invalid email gets its own message', /Check the email address/.test(await p.textContent('#email-err')), '');
    await p.fill('#email', ''); await p.fill('#email', 'a@b.co'); await p.waitForTimeout(100);
    log('fixing a field hides its error row again (no empty row left visible)', (await emptyErrVisible(p)) === 0, '');
    await p.click('#send'); await p.waitForTimeout(250);
    log('sending: duplicate submit is disabled', await p.evaluate(() => document.getElementById('send').disabled) === true, '');
    await copyCheck(p, 'form: sending'); log('axe form: sending', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    await p.click('#send', { force: true, timeout: 500 }).catch(() => { }); await p.waitForTimeout(1600);
    log('confirmed: one simulated record after a double click', await p.evaluate(() => window.__sim.records.length) === 1, '');
    log('simulator makes no network request (no POST, nothing but page assets)', !reqs.some(q => q.method() !== 'GET') && reqs.every(q => new URL(q.url()).origin === L.BASE), reqs.length + ' requests after load');
    log('confirmed: message names the product', /about Cardinal Procurement/.test(await p.textContent('#confirmed')), norm(await p.textContent('#confirmed')));
    await copyCheck(p, 'form: confirmed'); log('axe form: confirmed', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    log('confirmed: focus on the confirmation', await p.evaluate(() => document.activeElement.id) === 'confirmed', '');
    await p.ctx.close();
    for (const mode of ['fail', 'uncertain', 'offline']) {
      const q = await L.open(b, { path: 'contact/', qs: '?sim=' + mode, wait: 1500 }); await FILL(q); await q.click('#send'); await q.waitForTimeout(1900);
      const txt = norm(await q.textContent('#fstate')); const want = mode === 'uncertain' ? C.contact.states.uncertain : C.contact.states.notSent;
      log(`state ${mode}: approved message, answers retained, retry available`, txt === want && await q.inputValue('#message') === 'A short note.' && !(await q.evaluate(() => document.getElementById('send').disabled)), txt);
      await copyCheck(q, `form: ${mode}`); const ax = await L.axe(q); log(`axe form: ${mode}`, ax.length === 0, ax.join(', '));
      if (mode === 'uncertain') { await q.click('#send'); await q.waitForTimeout(1900); log('uncertain then retry: confirmed with a single record (idempotent)', await q.evaluate(() => window.__sim.records.length) === 1 && !(await q.isHidden('#confirmed')) && await q.evaluate(() => window.__sim.attempts.length) === 2, ''); }
      await q.ctx.close();
    }
    const g = await L.open(b, { path: 'contact/', wait: 1200 }); await FILL(g); await g.click('#send'); await g.waitForTimeout(1900);
    log('general version omits "about [product]"', norm(await g.textContent('#confirmed .pull')) === C.contact.states.confirmedGeneral, ''); await g.ctx.close();
  }
  // ---- the form against a real endpoint (a mock on another port: cross-origin, idempotent, with failure modes)
  {
    const T = async (mode, steps) => { mock.m.mode = mode; mock.m.records.length = 0; mock.m.requests.length = 0; const p = await L.open(b, { path: 'contact/?topic=trade', base: svE.base, wait: 1500 }); const posts = []; p.on('request', q => { if (q.method() === 'POST') posts.push(q); }); await FILL(p); await steps(p, posts); await p.ctx.close(); };
    await T('slow', async (p, posts) => {
      log('endpoint build: no demonstration notice, because the form really sends', (await p.$('.proto')) === null, '');
      await p.click('#send'); await p.waitForTimeout(300); await p.click('#send', { force: true, timeout: 400 }).catch(() => { });
      log('endpoint: confirmed is NOT shown while the request is pending; the button is locked', await p.isHidden('#confirmed') && await p.evaluate(() => document.getElementById('send').disabled), '');
      await p.waitForTimeout(1600);
      log('endpoint: exactly one request for a double click; Idempotency-Key header equals the body key; JSON; no cookies sent', posts.length === 1 && mock.m.requests.length === 1 && mock.m.requests[0].key === mock.m.requests[0].body.idempotencyKey && /json/.test(mock.m.requests[0].ct) && mock.m.requests[0].cookie === '', mock.m.requests.length + ' request(s)');
      log('endpoint: confirmed only after the service said accepted:true (201)', !(await p.isHidden('#confirmed')) && /about Cardinal Trade/.test(await p.textContent('#confirmed')) && mock.m.records.length === 1, '');
      log('endpoint: payload carries topic, topicKey, intent, source and an ISO timestamp', (() => { const j = mock.m.requests[0].body; return j.topic === 'Trade' && j.topicKey === 'trade' && j.intent === 'product' && j.source.route === 'contact' && /^\d{4}-\d\d-\d\dT/.test(j.submittedAt) && j.email === 'test@example.com'; })(), '');
    });
    await T('lose', async (p, posts) => {
      await p.click('#send'); await p.waitForTimeout(700);
      log('endpoint: a 503 after storing shows "delivery uncertain", never confirmed; answers kept', norm(await p.textContent('#fstate')) === C.contact.states.uncertain && await p.isHidden('#confirmed') && await p.inputValue('#message') === 'A short note.', '');
      await p.click('#send'); await p.waitForTimeout(700);
      log('endpoint: retry reuses the same idempotency key; the service holds one record; then confirmed', posts.length === 2 && mock.m.requests[0].key === mock.m.requests[1].key && mock.m.records.length === 1 && !(await p.isHidden('#confirmed')), '');
    });
    await T('html200', async (p) => { await p.click('#send'); await p.waitForTimeout(700); log('endpoint: a 200 that is not {"accepted":true} (e.g. a proxy page) is uncertain, not confirmed', norm(await p.textContent('#fstate')) === C.contact.states.uncertain && await p.isHidden('#confirmed'), ''); });
    await T('reject422', async (p) => { await p.click('#send'); await p.waitForTimeout(700); log('endpoint: a 4xx refusal shows "not sent" with answers kept and retry available', norm(await p.textContent('#fstate')) === C.contact.states.notSent && await p.inputValue('#name') === 'Test Person' && !(await p.evaluate(() => document.getElementById('send').disabled)), ''); });
    await T('drop', async (p) => { await p.click('#send'); await p.waitForTimeout(900); log('endpoint: a dropped connection is uncertain, never confirmed', norm(await p.textContent('#fstate')) === C.contact.states.uncertain && await p.isHidden('#confirmed'), ''); });
    { const ctx = await b.newContext({ javaScriptEnabled: false }); const p = await ctx.newPage(); await p.goto(svE.base + '/contact/'); const f = await p.evaluate(() => { const fm = document.getElementById('enq'); return { m: fm.method, a: fm.action, dis: document.getElementById('send').disabled, names: [...fm.elements].map(e => e.name).filter(Boolean).join() }; });
      log('endpoint build without script: the form posts natively to the endpoint, button enabled', f.m === 'post' && f.a === mock.url && !f.dis && /topic,name,email,org,message/.test(f.names), JSON.stringify(f)); await ctx.close(); }
  }

  // ============ metadata, focus, history (JS on)
  {
    const p = await L.open(b, { path: '', wait: 1500 }); const out = {};
    for (const r of L.ROUTES.slice(1, 8)) { await clickLink(p, '/' + r); await p.waitForTimeout(r === 'nowhere/' ? 300 : 3200); const f = await p.evaluate(() => { const e = document.activeElement; return e ? e.tagName : ''; }); out[r] = [await p.title(), await p.getAttribute('meta[name=description]', 'content'), f, await p.evaluate(() => location.pathname)]; }
    log('JS navigation: titles and descriptions follow every route and equal the static pages', L.ROUTES.slice(1, 8).every(r => out[r][0] === TITLES[r] && out[r][1] === DESCS[r] && out[r][3] === '/' + r), '');
    log('focus lands on the new page heading after every route change', L.ROUTES.slice(1, 8).every(r => out[r][2] === 'H1'), Object.entries(out).map(([r, x]) => r + '=' + x[2]).join('; '));
    await p.ctx.close();
  }
  {
    const p = await L.open(b, { path: 'products/accord/', wait: 3500 });
    await p.evaluate(() => scrollTo(0, 900)); await p.waitForTimeout(500); await clickLink(p, '/#company'); await p.waitForTimeout(3600);
    const a = await p.evaluate(() => ({ r: window.__b.route, y: scrollY, top: document.getElementById('company').getBoundingClientRect().top, f: document.activeElement.tagName + ':' + document.activeElement.textContent.trim() }));
    log('"Company" from a product page lands on About Cardinal on Home, heading focused', a.r === 'home' && Math.abs(a.top) < 60 && /H2/.test(a.f), JSON.stringify(a));
    await clickLink(p, '/products/trade/'); await p.waitForTimeout(3600); await p.evaluate(() => scrollTo(0, 700)); await p.waitForTimeout(400);
    await clickLink(p, '/#products'); await p.waitForTimeout(3600); const b2 = await p.evaluate(() => ({ r: window.__b.route, top: document.getElementById('products').getBoundingClientRect().top })); log('"Products" from another page lands on Our products on Home', b2.r === 'home' && Math.abs(b2.top) < 60, JSON.stringify(b2));
    await p.goBack(); await p.waitForTimeout(3600); const c = await p.evaluate(() => ({ r: window.__b.route, y: Math.round(scrollY) })); log('Back restores the product page and its scroll position', c.r === 'product:trade' && Math.abs(c.y - 700) < 40, JSON.stringify(c));
    await p.goForward(); await p.waitForTimeout(3600); log('Forward returns to Home at Our products', await p.evaluate(() => window.__b.route + ' ' + location.hash) === 'home #products', '');
    await p.ctx.close();
  }
  { const p = await L.open(b, { path: 'nowhere/', wait: 1500 }); log('unknown address: the server answers 404 and the page shows "Page not found"', p.resp.status() === 404 && await p.evaluate(() => window.__b.route) === 'notfound' && /Page not found/.test(await p.textContent('#view-404 h1')), ''); await p.ctx.close();
    const q = await L.open(b, { path: 'contact', wait: 800 }); log('a path without its trailing slash is redirected by the host to the folder', new URL(q.url()).pathname === '/contact/', q.url()); await q.ctx.close();
    const r = await L.open(b, { path: 'products/accord/', wait: 800 }); await clickLink(r, '/nowhere/'); await r.waitForTimeout(1500); log('an internal link to an unknown address is not intercepted (real navigation, real 404)', await r.evaluate(() => document.title) === 'Page not found · Cardinal' && await r.evaluate(() => location.pathname) === '/nowhere/', ''); await r.ctx.close(); }

  // ============ reduced motion, keyboard, journeys, deep links, opening
  for (const r of ['', 'products/trade/', 'contact/']) {
    const p = await L.open(b, { path: r, rm: true, wait: 1600 }); const anim = await p.evaluate(() => document.getAnimations().filter(a => a.playState === 'running').length);
    log(`reduced motion: no running animations /${r}`, anim === 0, anim + ' running'); await p.ctx.close();
  }
  { const p = await L.open(b, { path: '', rm: true, wait: 1500 }); const inl = await p.evaluate(() => [...document.querySelectorAll('.pcard')].every(c => !!c.querySelector('.slot'))); log('reduced motion: every product card carries its own image', inl, '');
    await p.click('.pcard--procurement .pname a'); await p.waitForTimeout(900); log('reduced motion: product page opens at once', await p.evaluate(() => window.__b.route) === 'product:procurement', ''); await p.ctx.close(); }
  {
    const p = await L.open(b, { path: '', wait: 1500 }); await p.keyboard.press('Tab'); const first = await p.evaluate(() => (document.activeElement.textContent || '').trim()); log('first Tab stop is the skip link', /skip/i.test(first), first);
    await p.keyboard.press('Enter'); await p.waitForTimeout(300); log('the skip link moves focus to the main content', await p.evaluate(() => document.activeElement.id) === 'main', '');
    const lm = await p.evaluate(() => ({ main: !!document.querySelector('main'), nav: document.querySelectorAll('nav').length, footer: !!document.querySelector('footer'), h1: [...document.querySelectorAll('h1')].filter(h => h.getBoundingClientRect().height > 0 && !h.closest('[hidden]')).length })); log('landmarks and a single visible h1 (home)', lm.main && lm.nav >= 2 && lm.footer && lm.h1 === 1, JSON.stringify(lm));
    await p.goto(L.BASE + '/contact/?topic=trade&from=trade'); await p.waitForTimeout(1500);
    await p.focus('#name'); await p.keyboard.type('Key Board'); await p.keyboard.press('Tab'); await p.keyboard.type('k@b.co'); await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); await p.keyboard.type('Typed with the keyboard'); await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); await p.keyboard.press('Enter'); await p.waitForTimeout(1900);
    log('form is completable and submittable by keyboard alone', await p.evaluate(() => window.__sim.records.length) === 1 && await p.evaluate(() => window.__sim.records[0].topic) === 'Trade', '');
    await p.ctx.close();
  }
  for (const key of ['procurement', 'accord']) {
    const p = await L.open(b, { path: '', wait: 5200 });
    await p.click(`#products .plist a[data-jump="${L.KEYS.indexOf(key)}"]`); await p.waitForTimeout(3200);
    log(`journey ${key}: the list jumps to the product`, await p.evaluate(() => window.__b.active) === L.KEYS.indexOf(key), '');
    await p.click(`.pcard--${key} .pname a`); await p.waitForTimeout(4200);
    log(`journey ${key}: the page opens`, await p.evaluate(() => window.__b.route) === 'product:' + key && await p.evaluate(() => !window.__b.busy) && await p.evaluate(() => location.pathname) === `/products/${key}/`, '');
    await p.evaluate(() => scrollTo(0, document.body.scrollHeight)); await p.waitForTimeout(900); await p.click(`#view-p-${key} .closing .btn`); await p.waitForTimeout(3200);
    log(`journey ${key}: the enquiry has ${key} selected`, await p.inputValue('#topic') === key, '');
    await p.click('#send'); await p.waitForTimeout(250); await p.fill('#name', 'Journey Person'); await p.click('#send'); await p.waitForTimeout(250);
    log(`journey ${key}: error recovery keeps the entry and shows the summary`, await p.inputValue('#name') === 'Journey Person' && await p.evaluate(() => document.activeElement.id) === 'errsum', '');
    await p.fill('#email', 'j@x.co'); await p.fill('#message', 'Hello'); await p.click('#send'); await p.waitForTimeout(1900);
    log(`journey ${key}: confirmed`, !(await p.isHidden('#confirmed')), '');
    await p.click('#backlink2'); await p.waitForTimeout(3600);
    log(`journey ${key}: returns to the same product page`, await p.evaluate(() => window.__b.route) === 'product:' + key, '');
    await p.goBack(); await p.waitForTimeout(3200); await p.goBack(); await p.waitForTimeout(3200); await p.goBack(); await p.waitForTimeout(4200);
    const st = await p.evaluate(() => ({ r: window.__b.route, a: window.__b.active })); log(`journey ${key}: Back returns to Home on the same product`, st.r === 'home' && st.a === L.KEYS.indexOf(key), JSON.stringify(st));
    await p.ctx.close();
  }
  { // a visitor who lands directly on a product page (new tab, shared link) and goes round: no JS-built state is needed
    const p = await L.open(b, { path: 'products/procurement/', wait: 3000 }); await p.click('#view-p-procurement .hero .btn'); await p.waitForTimeout(3200);
    log('direct landing on a product page: Ask opens Contact with the product selected and a way back', await p.inputValue('#topic') === 'procurement' && (await p.getAttribute('#backlink', 'href')) === '/products/procurement/', '');
    await p.goBack(); await p.waitForTimeout(3200); log('direct landing: Back returns to the product page', await p.evaluate(() => window.__b.route) === 'product:procurement', ''); await p.ctx.close(); }
  for (const r of L.ROUTES.slice(1, 6)) { const p = await L.open(b, { path: r, wait: 1800 }); const k = r.split('/')[1]; const h1 = norm(await p.textContent('#view-p-' + k + ' h1')); log(`deep link /${r}`, await p.evaluate(() => window.__b.route) === 'product:' + k && h1.length > 10, h1); await p.ctx.close(); }
  { const p = await L.open(b, { path: '', wait: 2500 }); await p.click('.about__foot .btn'); await p.waitForTimeout(2800); log('Talk to Cardinal opens Contact with General enquiry', await p.inputValue('#topic') === 'general', ''); await p.ctx.close(); }
  {
    const p = await L.open(b, { path: '', wait: 0 }); await p.waitForTimeout(250);
    const t0 = await p.evaluate(() => ({ pe: ['#hdr nav a', '.hero .btn', '.hero__title'].map(s => getComputedStyle(document.querySelector(s)).pointerEvents).join() }));
    log('opening: nothing is inert at 250 ms (pointer events on)', !/none/.test(t0.pe), JSON.stringify(t0));
    await p.click('.hero .btn', { timeout: 1500 }); await p.waitForTimeout(1200); log('opening: "Explore products" works at ~300 ms', await p.evaluate(() => scrollY) > 100, '');
    await p.ctx.close();
    const q = await L.open(b, { path: '', wait: 0 }); await q.waitForTimeout(280); for (let i = 0; i < 5; i++) await q.keyboard.press('Tab'); await q.keyboard.press('Enter'); await q.waitForTimeout(3000);
    log('opening: header navigation works from the keyboard at ~300 ms', await q.evaluate(() => window.__b.route) === 'contact', await q.evaluate(() => window.__b.route)); await q.ctx.close();
  }
  await b.close(); await sv.close(); await svE.close(); await mock.close(); fs.rmSync(tmpE, { recursive: true, force: true });
  L.report(results, 'checks', 'Cardinal staging site: lab checks');
})();
