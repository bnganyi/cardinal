// Whole-site lab checks: copy fidelity, axe, reflow, 200% text, reduced motion, keyboard, metadata, focus, the founder's journey, immediate use, phone headings.
const L = require('./lib'); const { norm } = L;
const results = []; const log = (name, ok, detail) => { results.push({ name, ok: !!ok, detail: detail || '' }); console.log(ok ? 'PASS' : 'FAIL', name, detail || ''); };
const CORPUS = L.corpus(), PROTO = L.proto();
const okText = t => CORPUS.includes(t) || PROTO.includes(t);
async function copyCheck(page, label) {
  const texts = await L.visibleText(page); const bad = texts.filter(x => !x.ah && !okText(x.t));
  log(`copy fidelity ${label}`, bad.length === 0, bad.length ? bad.slice(0, 4).map(x => `"${x.t.slice(0, 70)}"`).join('; ') : texts.length + ' text nodes, all approved or declared');
}
const FILL = async (p, o = {}) => { await p.fill('#name', o.name ?? 'Test Person'); await p.fill('#email', o.email ?? 'test@example.com'); await p.fill('#message', o.message ?? 'A short note.'); };
(async () => {
  const b = await L.launch(); const C = JSON.parse(require('fs').readFileSync(L.ROOT + '/source/content.json', 'utf8'));
  const html = require('fs').readFileSync(L.ROOT + '/index.html', 'utf8'), kb = Math.round(html.length / 1024);
  log('single reference file under 3.2 MB', kb < 3200, kb + ' KB');
  log('no network references', !/(src|href)=["']https?:|url\(https?:|@import|fetch\(['"]http|XMLHttpRequest/.test(html.replace(/https:\/\/example\.invalid/g, '')), '');
  log('prototype is noindex with a canonical placeholder', /name="robots" content="noindex, nofollow"/.test(html) && /rel="canonical" href="https:\/\/example\.invalid/.test(html), '');
  { // a duplicated id (e.g. an SVG mask) resolves to the first copy, which may sit in a hidden view, and the glyph disappears: ids must be unique, also while a tile is in flight
    const p = await L.open(b, { hash: '', wait: 2200 }); const dup = () => p.evaluate(() => { const c = {}; document.querySelectorAll('[id]').forEach(e => { c[e.id] = (c[e.id] || 0) + 1; }); return Object.keys(c).filter(k => c[k] > 1).join(','); });
    log('ids are unique at load', (await dup()) === '', await dup());
    await p.evaluate(() => { location.hash = '#/products/procurement'; }); await p.waitForTimeout(1500); log('ids are unique while a tile is in flight', (await dup()) === '', await dup());
    await p.waitForTimeout(3500); const glyph = await p.evaluate(() => { const t = document.querySelector('#view-p-procurement .eyebrow .pcard__tile svg'); const m = t.querySelector('mask'); return !!m && t.querySelector('[mask]').getAttribute('mask') === 'url(#' + m.id + ')' && document.querySelectorAll('#' + CSS.escape(m.id)).length === 1; });
    log('the product page tile keeps its glyph (procurement)', glyph, ''); await p.ctx.close();
  }
  log('no analytics or third-party scripts', !/google-analytics|gtag\(|plausible\.io|segment\.com|hotjar|<script[^>]+src=/i.test(html), '');
  // ---- every route at phone and desktop: copy, required copy present, axe, no script errors, reflow
  for (const [vw, vh, label] of [[1440, 900, 'desktop'], [390, 844, 'phone'], [320, 640, 'narrow']]) {
    for (const r of L.ROUTES) {
      const p = await L.open(b, { w: vw, h: vh, hash: r, wait: 2600 }); const tag = `${label} #/${r}`;
      const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`no horizontal scroll ${tag}`, sw[0] <= sw[1] + 1, sw.join('/'));
      if (label !== 'narrow') {
        await L.sweep(p, vh); await copyCheck(p, tag);
        const all = norm(await p.evaluate(() => document.body.innerText)); let must = [];
        if (r === '') must = [C.home.tagline, C.home.intro, C.home.cta, ...C.home.products.flatMap(x => [x.name, x.kind, x.text]), C.home.about[0], C.home.about[1], C.home.aboutCta];
        const m = /^products\/(\w+)$/.exec(r); if (m) { const d = C.products[m[1]]; must = [d.name, d.kind, d.headline, d.lead, d.cta, d.closing, ...d.groups.flatMap(g => [g.heading, g.paragraph, ...(g.items || []).flatMap(i => [i.b, i.t])]).filter(Boolean)]; }
        if (r === 'contact') must = [C.contact.heading, C.contact.question, C.contact.topicLabel, ...Object.values(C.contact.labels), C.contact.notice, C.contact.noticeLink, C.contact.submit, C.contact.states.prototype];
        const miss = must.filter(x => !all.includes(norm(x))); if (must.length) log(`all approved copy present ${tag}`, miss.length === 0, miss.length ? 'missing: ' + miss.slice(0, 3).map(x => x.slice(0, 50)).join('; ') : must.length + ' strings');
        const ax = await L.axe(p); log(`axe ${tag}`, ax.length === 0, ax.join(', '));
      }
      log(`no script errors ${tag}`, p.errs.length === 0, p.errs.slice(0, 2).join(' | ')); await p.ctx.close();
    }
  }
  // ---- wide reflow
  for (const w of [1920, 2560]) for (const r of ['', 'products/accord', 'contact']) { const p = await L.open(b, { w, h: Math.round(w * 9 / 16), hash: r, wait: 2000 }); const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`no horizontal scroll ${w} #/${r}`, sw[0] <= sw[1] + 1, sw.join('/')); await p.ctx.close(); }
  // ---- 200% text: every route at 390 and 320 stays inside the viewport
  for (const w of [390, 320]) for (const r of L.ROUTES) {
    const p = await L.open(b, { w, h: 700, hash: r, wait: 1400 }); await p.addStyleTag({ content: 'html{font-size:200%!important}' }); await p.waitForTimeout(900);
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]); log(`200% text, no horizontal scroll ${w} #/${r}`, sw[0] <= sw[1] + 1, sw.join('/')); await p.ctx.close();
  }
  // ---- form states: copy, axe, focus
  {
    const p = await L.open(b, { hash: 'contact?topic=procurement&from=procurement', wait: 1800 });
    log('Contact opens with the product topic preselected and visible', await p.inputValue('#topic') === 'procurement' && await p.isVisible('#topic'), '');
    log('Back link names the originating product', (await p.textContent('#backlink span')).trim() === 'Cardinal Procurement' && (await p.getAttribute('#backlink', 'href')) === '#/products/procurement', '');
    await p.fill('#name', 'Kept Name'); await p.click('#send'); await p.waitForTimeout(300);
    const foc = await p.evaluate(() => document.activeElement && document.activeElement.id); log('missing details: focus moves to the error summary', foc === 'errsum', foc);
    log('missing details: inline errors beside the empty fields only', await p.evaluate(() => [...document.querySelectorAll('.field.is-bad')].map(f => f.dataset.field).join()) === 'email,message', '');
    log('missing details: valid entry retained', await p.inputValue('#name') === 'Kept Name', '');
    await copyCheck(p, 'form: missing details'); log('axe form: missing details', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    await p.fill('#email', 'nope'); await p.fill('#message', 'x'); await p.click('#send'); await p.waitForTimeout(200);
    log('invalid email gets its own message', /Check the email address/.test(await p.textContent('#email-err')), '');
    await p.fill('#email', 'a@b.co'); await p.click('#send'); await p.waitForTimeout(250);
    log('sending: duplicate submit is disabled', await p.evaluate(() => document.getElementById('send').disabled) === true, '');
    await copyCheck(p, 'form: sending'); log('axe form: sending', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    await p.click('#send', { force: true, timeout: 500 }).catch(() => { }); await p.waitForTimeout(1600);
    log('confirmed: one simulated record after a double click', await p.evaluate(() => window.__sim.records.length) === 1, '');
    log('confirmed: message names the product', /about Cardinal Procurement/.test(await p.textContent('#confirmed')), norm(await p.textContent('#confirmed')));
    await copyCheck(p, 'form: confirmed'); log('axe form: confirmed', (await L.axe(p)).length === 0, (await L.axe(p)).join(', '));
    log('confirmed: focus on the confirmation', await p.evaluate(() => document.activeElement.id) === 'confirmed', '');
    await p.ctx.close();
    for (const mode of ['fail', 'uncertain', 'offline']) {
      const q = await L.open(b, { hash: 'contact', qs: '?sim=' + mode, wait: 1500 }); await FILL(q); await q.click('#send'); await q.waitForTimeout(1900);
      const txt = norm(await q.textContent('#fstate')); const want = mode === 'uncertain' ? C.contact.states.uncertain : C.contact.states.notSent;
      log(`state ${mode}: approved message, answers retained, retry available`, txt === want && await q.inputValue('#message') === 'A short note.' && !(await q.evaluate(() => document.getElementById('send').disabled)), txt);
      await copyCheck(q, `form: ${mode}`); const ax = await L.axe(q); log(`axe form: ${mode}`, ax.length === 0, ax.join(', '));
      if (mode === 'uncertain') { await q.click('#send'); await q.waitForTimeout(1900); log('uncertain then retry: confirmed with a single record (idempotent)', await q.evaluate(() => window.__sim.records.length) === 1 && !(await q.isHidden('#confirmed')) && await q.evaluate(() => window.__sim.attempts.length) === 2, ''); }
      await q.ctx.close();
    }
    const g = await L.open(b, { hash: 'contact', wait: 1200 }); await FILL(g); await g.click('#send'); await g.waitForTimeout(1900);
    log('general version omits "about [product]"', norm(await g.textContent('#confirmed .pull')) === C.contact.states.confirmedGeneral, ''); await g.ctx.close();
  }
  // ---- metadata, focus, history
  {
    const p = await L.open(b, { hash: '', wait: 1500 }); const titles = {};
    for (const r of L.ROUTES) { await p.evaluate(h => { location.hash = '#/' + h; }, r); await p.waitForTimeout(r === '' ? 300 : 2800); const t = await p.title(), d = await p.getAttribute('meta[name=description]', 'content'), c = await p.getAttribute('link[rel=canonical]', 'href'); const f = await p.evaluate(() => { const e = document.activeElement; return e ? e.tagName + ':' + (e.textContent || '').trim().slice(0, 24) : ''; }); titles[r] = [t, d, c, f]; }
    const ts = Object.values(titles).map(x => x[0]); log('every route has a unique title', new Set(ts).size === ts.length, ts.join(' || '));
    log('every route but 404 has a description; canonical set', Object.entries(titles).every(([r, x]) => (r === 'nowhere' || x[1]) && /example\.invalid/.test(x[2])), '');
    log('focus lands on the new page heading after a route change', ['products/people', 'products/accord', 'products/connect', 'products/trade', 'products/procurement', 'contact', 'privacy', 'nowhere'].every(r => /^H1:/.test(titles[r][3])), Object.entries(titles).map(([r, x]) => r + '=' + x[3]).join('; '));
    await p.ctx.close();
  }
  // ---- reduced motion
  for (const r of ['', 'products/trade', 'contact']) {
    const p = await L.open(b, { hash: r, rm: true, wait: 1600 }); const anim = await p.evaluate(() => document.getAnimations().filter(a => a.playState === 'running').length);
    log(`reduced motion: no running animations #/${r}`, anim === 0, anim + ' running'); await p.ctx.close();
  }
  { const p = await L.open(b, { hash: '', rm: true, wait: 1500 }); const inl = await p.evaluate(() => [...document.querySelectorAll('.pcard')].every(c => !!c.querySelector('.slot'))); log('reduced motion: every product card carries its own image', inl, '');
    await p.click('.pcard--procurement .pname a'); await p.waitForTimeout(500); log('reduced motion: product page opens at once', await p.evaluate(() => window.__b.route) === 'product:procurement', ''); await p.ctx.close(); }
  // ---- keyboard
  {
    const p = await L.open(b, { hash: '', wait: 1500 }); await p.keyboard.press('Tab'); const first = await p.evaluate(() => (document.activeElement.textContent || '').trim()); log('first Tab stop is the skip link', /skip/i.test(first), first);
    const lm = await p.evaluate(() => ({ main: !!document.querySelector('main'), nav: document.querySelectorAll('nav').length, footer: !!document.querySelector('footer'), h1: [...document.querySelectorAll('h1')].filter(h => h.getBoundingClientRect().height > 0 && !h.closest('[hidden]')).length })); log('landmarks and a single visible h1 (home)', lm.main && lm.nav >= 2 && lm.footer && lm.h1 === 1, JSON.stringify(lm));
    await p.goto(L.URL + '#/contact?topic=trade&from=trade'); await p.reload(); await p.waitForTimeout(1500);
    await p.focus('#name'); await p.keyboard.type('Key Board'); await p.keyboard.press('Tab'); await p.keyboard.type('k@b.co'); await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); await p.keyboard.type('Typed with the keyboard'); await p.keyboard.press('Tab'); await p.keyboard.press('Tab'); await p.keyboard.press('Enter'); await p.waitForTimeout(1900);
    log('form is completable and submittable by keyboard alone', await p.evaluate(() => window.__sim.records.length) === 1 && await p.evaluate(() => window.__sim.records[0].topic) === 'Trade', '');
    await p.ctx.close();
  }
  // ---- the first acceptance journey (steps are logged for the evidence recording too)
  for (const key of ['procurement', 'accord']) {
    const p = await L.open(b, { hash: '', wait: 5200 });
    await p.click(`#products .plist a[data-jump="${L.KEYS.indexOf(key)}"]`); await p.waitForTimeout(3200);
    log(`journey ${key}: the list jumps to the product`, await p.evaluate(() => window.__b.active) === L.KEYS.indexOf(key), '');
    await p.click(`.pcard--${key} .pname a`); await p.waitForTimeout(4200);
    log(`journey ${key}: the page opens`, await p.evaluate(() => window.__b.route) === 'product:' + key && await p.evaluate(() => !window.__b.busy), '');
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
  // ---- all five deep links and General enquiry
  for (const r of ['products/people', 'products/accord', 'products/connect', 'products/trade', 'products/procurement']) { const p = await L.open(b, { hash: r, wait: 1800 }); const h1 = norm(await p.textContent('#view-p-' + r.split('/')[1] + ' h1')); log(`deep link #/${r}`, await p.evaluate(() => window.__b.route) === 'product:' + r.split('/')[1] && h1.length > 10, h1); await p.ctx.close(); }
  { const p = await L.open(b, { hash: '', wait: 2500 }); await p.click('.about__foot .btn'); await p.waitForTimeout(2400); log('Talk to Cardinal opens Contact with General enquiry', await p.inputValue('#topic') === 'general', ''); await p.click('.hdr nav a[data-contact]'); await p.waitForTimeout(300);
    await p.ctx.close(); }
  // ---- immediate use: nothing inert while the artwork rises
  {
    const p = await L.open(b, { hash: '', wait: 0 }); await p.waitForTimeout(250);
    const t0 = await p.evaluate(() => { const q = s => document.querySelector(s), op = e => +getComputedStyle(e).opacity; return { hdr: op(q('#hdr')), btn: op(q('.hero .btn')), pe: ['#hdr nav a', '.hero .btn', '.hero__title'].map(s => getComputedStyle(q(s)).pointerEvents).join() }; });
    log('opening: nothing is inert at 250 ms (pointer events on)', !/none/.test(t0.pe), JSON.stringify(t0));
    await p.click('.hero .btn', { timeout: 1500 }); await p.waitForTimeout(1200); log('opening: "Explore products" works at ~300 ms', await p.evaluate(() => scrollY) > 100, '');
    await p.ctx.close();
    const q = await L.open(b, { hash: '', wait: 0 }); await q.waitForTimeout(280); for (let i = 0; i < 5; i++) await q.keyboard.press('Tab'); await q.keyboard.press('Enter'); await q.waitForTimeout(2600);
    log('opening: header navigation works from the keyboard at ~300 ms', await q.evaluate(() => window.__b.route) === 'contact', await q.evaluate(() => window.__b.route)); await q.ctx.close();
    const r = await L.open(b, { hash: '', wait: 0 }); await r.waitForTimeout(300); await r.click('#hdr nav a[data-contact]'); await r.waitForTimeout(2200); log('opening: Contact works at ~300 ms', await r.evaluate(() => window.__b.route) === 'contact', ''); await r.ctx.close();
  }
  await b.close(); L.report(results, 'checks', 'Cardinal site: lab checks');
})();
