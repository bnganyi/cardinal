/* Direction C · behaviour: routing, the flood transition, scroll-linked environment, reduced-motion alternative. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement, body = document.body;
  root.classList.add('js');
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  let reduce = RM.matches; ENV.rm = reduce; root.classList.toggle('rm', reduce);
  ENV.cv = $('#env'); ENV.ctx = ENV.cv.getContext('2d');
  const maxDpr = () => innerWidth < 700 ? 1.25 : 1.5;
  const fine = matchMedia('(pointer:fine)').matches;

  const scenes = $$('canvas[data-scene]').map(cv => { const s = new Scene(cv, SCENES[cv.dataset.scene]); cv.__s = s; return s; });
  const io = new IntersectionObserver(es => { es.forEach(e => { e.target.__s.vis = e.isIntersecting; }); if (reduce) schedule(); }, { rootMargin: '120px' });
  scenes.forEach(s => io.observe(s.cv));

  let route = 'home', hover = null, busy = false, raf = 0, t0 = performance.now() / 1000, last = 0, pending = false, vh = innerHeight;
  const ptr = { x: .5, y: .5, tx: .5, ty: .5 };
  const M = { rows: [], heroArt: null, accordObj: null };
  const TITLES = { home: 'Cardinal', accord: 'Cardinal Accord' };
  const cutPx = () => Math.min(Math.max(48, innerWidth * .08), 140);
  const mainEl = () => $('#' + route);

  /* ---------- measuring ---------- */
  function measure() {
    vh = innerHeight; ENV.scroll = scrollY; ENV.resize(maxDpr());
    scenes.forEach(s => { if (s.cv.offsetParent !== null || s.cv.getClientRects().length) s.resize(maxDpr()); });
    if (route === 'home') {
      M.rows = $$('.prow', $('#home')).map(el => ({ el, r: el.getBoundingClientRect(), o: $('.pobj', el).getBoundingClientRect() }));
      M.heroArt = $('.art', $('#home')).getBoundingClientRect();
    } else M.accordObj = $('.aheroobj', $('#accord')).getBoundingClientRect();
    retarget(); links(); tone(); lift();
  }
  const center = r => [r.left + r.width / 2, r.top + r.height / 2];
  function retarget() {
    const tg = [0, 0, 0, 0, 0];
    if (route === 'accord') { tg[1] = 1; const c = center(M.accordObj); ENV.tax = c[0]; ENV.tay = c[1]; }
    else {
      let idx = -1;
      if (hover != null) idx = hover;
      else {
        idx = M.rows.findIndex(o => o.r.top < vh * .62 && o.r.bottom > vh * .4);
        const last = M.rows[M.rows.length - 1];
        if (idx < 0 && last && last.r.bottom <= vh * .4) idx = 4;
      }
      if (idx >= 0) { tg[idx] = 1; const c = center(M.rows[idx].o); ENV.tax = c[0]; ENV.tay = c[1]; }
      else { const c = center(M.heroArt); ENV.tax = c[0]; ENV.tay = c[1]; }
    }
    ENV.target = tg;
  }
  function links() {
    ENV.links = [];
    if (route !== 'home') return;
    const mobile = innerWidth < 900;
    for (let i = 0; i < 4; i++) {
      const A = M.rows[i], B = M.rows[i + 1]; if (!A || !B) continue;
      const a = center(A.o), b = center(B.o), h = A.o.height;
      const p = clamp((vh * .94 - B.r.top) / (vh * .5), 0, 1);
      ENV.links.push(mobile ? { i, p, a: [12, a[1]], b: [12, b[1]] } : { i, p, a: [a[0], a[1] + h * .3], b: [b[0], b[1] - h * .3] });
    }
  }
  function tone() {
    let light = false;
    $$('.sheetwrap', mainEl()).forEach(w => { const r = w.getBoundingClientRect(); if (r.top + cutPx() * .5 <= 36 && r.bottom > 36) light = true; });
    body.classList.toggle('tone-light', light); $('.hdr').classList.toggle('bar', scrollY > 40);
  }
  function lift() {
    $$('.sheetwrap', mainEl()).forEach(w => {
      const r = w.getBoundingClientRect(); const p = reduce ? 1 : ease(clamp((vh - r.top) / (vh * .7), 0, 1));
      w.style.setProperty('--lift', ((1 - p) * 56).toFixed(1) + 'px');
    });
  }

  /* ---------- loop ---------- */
  function frame(ts) {
    raf = 0; const t = ts / 1000, dt = Math.min(.05, t - last || .016); last = t;
    ptr.x += (ptr.tx - ptr.x) * (1 - Math.exp(-dt * 5)); ptr.y += (ptr.ty - ptr.y) * (1 - Math.exp(-dt * 5));
    ENV.pxm = ptr.x; ENV.pym = ptr.y; ENV.since = t - t0; ENV.step(dt); ENV.draw(t);
    for (const s of scenes) if (s.vis) {
      const r = s.cv.getBoundingClientRect(); s.px = (ptr.x - .5) * 2; s.tilt = clamp(.5 - (r.top + r.height / 2) / vh, -.7, .7) * .85;
      s.draw(t);
    }
    if (!reduce && !document.hidden) raf = requestAnimationFrame(frame);
  }
  function start() { if (!raf && !reduce && !document.hidden) { last = 0; raf = requestAnimationFrame(frame); } }
  function renderOnce() {
    pending = false; ENV.rm = true; ENV.since = 99; ENV.pxm = .5; ENV.pym = .5; ENV.w = ENV.target.slice(); ENV.ax = ENV.tax; ENV.ay = ENV.tay; ENV.draw(0);
    for (const s of scenes) if (s.vis) { const r = s.cv.getBoundingClientRect(); s.px = 0; s.tilt = clamp(.5 - (r.top + r.height / 2) / vh, -.7, .7) * .5; s.draw(0); }
  }
  function schedule() { if (reduce && !pending) { pending = true; requestAnimationFrame(renderOnce); } }
  document.addEventListener('visibilitychange', () => { if (document.hidden) { cancelAnimationFrame(raf); raf = 0; } else start(); });
  RM.addEventListener('change', () => { reduce = RM.matches; ENV.rm = reduce; root.classList.toggle('rm', reduce); measure(); reduce ? schedule() : start(); });

  let mq = 0; const onScroll = () => { if (mq) return; mq = requestAnimationFrame(() => { mq = 0; measure(); schedule(); }); };
  addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll);
  if (fine) addEventListener('pointermove', e => { ptr.tx = e.clientX / innerWidth; ptr.ty = e.clientY / innerHeight; }, { passive: true });

  /* hover / focus take the environment over */
  $$('.prow').forEach((row, i) => {
    row.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hover = i; retarget(); schedule(); } });
    row.addEventListener('pointerleave', () => { hover = null; retarget(); schedule(); });
    row.addEventListener('focusin', () => { hover = i; retarget(); schedule(); });
    row.addEventListener('focusout', () => { hover = null; retarget(); schedule(); });
  });

  /* reveal on entry */
  const rio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -6% 0px' });
  $$('.rv').forEach(el => rio.observe(el));

  /* ---------- routing ---------- */
  const parse = () => { const m = (location.hash || '#/').match(/^#\/([a-z]*)/); return m ? m[1] : ''; };
  function sectionEl(s) { return s === 'products' ? $('#products') : s === 'company' ? $('#company') : s === 'contact' ? $('.foot') : null; }
  function scrollToSect(s, instant) { const el = sectionEl(s); if (!el) return; el.scrollIntoView({ behavior: (instant || reduce) ? 'auto' : 'smooth', block: s === 'contact' ? 'end' : 'start' }); }
  function show(r, o = {}) {
    route = r; $$('main.route').forEach(m => { m.hidden = m.id !== r; }); document.title = TITLES[r];
    root.dataset.route = r; scenes.forEach(s => { s.vis = false; });
    if (!o.keep) scrollTo(0, 0);
    measure();
    if (o.snap) { ENV.w = ENV.target.slice(); ENV.ax = ENV.tax; ENV.ay = ENV.tay; }
    $$('.rv', mainEl()).forEach(el => { if (!el.classList.contains('in')) rio.observe(el); });
    requestAnimationFrame(() => { scenes.forEach(s => { const r2 = s.cv.getBoundingClientRect(); s.vis = r2.width > 0 && r2.bottom > -120 && r2.top < vh + 120; }); schedule(); });
    if (o.focus) { const h = $('h1', mainEl()); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); } }
  }
  async function go(r, o, sect) {
    if (busy) return;
    if (r === route) { if (sect) scrollToSect(sect); return; }
    if (reduce || !o || !('animate' in Element.prototype)) { show(r, { snap: true, focus: true }); if (sect) scrollToSect(sect, true); return; }
    busy = true; const fl = $('#flood'), W = innerWidth, H = innerHeight, x = o.x ?? W / 2, y = o.y ?? H / 2;
    const colr = r === 'accord' ? WORLD[1].base : INK, rad = Math.hypot(Math.max(x, W - x), Math.max(y, H - y)) + 40;
    fl.style.background = rgb(colr); fl.style.visibility = 'visible';
    const a1 = fl.animate([{ clipPath: `circle(0px at ${x}px ${y}px)` }, { clipPath: `circle(${rad}px at ${x}px ${y}px)` }], { duration: 720, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' });
    try { await a1.finished; } catch (e) { }
    show(r, { snap: true, focus: true }); if (sect) scrollToSect(sect, true);
    await new Promise(res => setTimeout(res, 80));
    const a2 = fl.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 520, easing: 'ease-out', fill: 'forwards' });
    try { await a2.finished; } catch (e) { }
    a1.cancel(); a2.cancel(); fl.style.visibility = 'hidden'; busy = false;
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]'); if (!a) return;
    const h = a.getAttribute('href');
    if (h === '#main') { e.preventDefault(); const m = mainEl(); m.focus({ preventScroll: false }); return; }
    if (h === '#') { e.preventDefault(); return; }
    const m = h.match(/^#\/([a-z]*)$/); if (!m) return; e.preventDefault();
    const name = m[1], r = name === 'accord' ? 'accord' : 'home', sect = ['products', 'company', 'contact'].includes(name) ? name : null;
    closeMenu(); history.pushState(null, '', h);
    const rect = a.getBoundingClientRect(), o = { x: e.clientX || rect.left + rect.width / 2, y: e.clientY || rect.top + rect.height / 2 };
    if (r === 'home' && route === 'home' && !sect) { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); return; }
    go(r, o, sect);
  });
  addEventListener('popstate', () => { const n = parse(); go(n === 'accord' ? 'accord' : 'home', null, ['products', 'company', 'contact'].includes(n) ? n : null); });

  /* ---------- mobile menu ---------- */
  const mb = $('#menubtn'), mp = $('#menu');
  function openMenu() { mp.hidden = false; mb.setAttribute('aria-expanded', 'true'); body.classList.add('menu-open'); $('a', mp).focus(); }
  function closeMenu() { if (mp.hidden) return; mp.hidden = true; mb.setAttribute('aria-expanded', 'false'); body.classList.remove('menu-open'); }
  mb.addEventListener('click', () => mp.hidden ? openMenu() : closeMenu());
  $('#menuclose').addEventListener('click', () => { closeMenu(); mb.focus(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !mp.hidden) { closeMenu(); mb.focus(); } });
  addEventListener('resize', () => { if (innerWidth > 640) closeMenu(); });

  /* ---------- boot ---------- */
  const first = parse();
  show(first === 'accord' ? 'accord' : 'home', { snap: true, keep: false });
  if (['products', 'company', 'contact'].includes(first)) setTimeout(() => scrollToSect(first, true), 60);
  const ready = () => { root.classList.add('ready'); measure(); schedule(); };
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(() => setTimeout(ready, 60));
  setTimeout(() => { if (!root.classList.contains('ready')) ready(); }, 1500);
  start(); schedule();
  window.__c = { go, get route() { return route; }, weights: () => ENV.w.slice(), setHover: i => { hover = i; retarget(); schedule(); }, scenes, measure, renderOnce };
})();
