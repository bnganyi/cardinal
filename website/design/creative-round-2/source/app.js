/* Cardinal creative round 2: scroll choreography, routes, symbol flight. Ordinary scrolling only: the page is never captured,
   held or snapped; every product is one click or one hash away. */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
  const sm = t => { t = clamp(t); return t * t * (3 - 2 * t) };
  const KEYS = ['people', 'accord', 'connect', 'trade', 'procurement'];
  const Q = new URLSearchParams(location.search);
  const OPENING = ['b1', 'b2', 'b3'].includes(Q.get('opening')) ? Q.get('opening') : 'b1';
  const mq = matchMedia('(prefers-reduced-motion: reduce)');
  let RM = mq.matches || Q.get('rm') === '1';
  const B = .8, HK = .62;                                  // bridge length and per-product length, in viewport heights
  const root = document.documentElement; root.classList.toggle('rm', RM);
  history.scrollRestoration = 'manual';

  const rig = $('#rig'), pin = $('#pin'), edge = $('#edge'), cv = $('#open'), hero = $('#hero'), hcomp = $('#hcomp');
  const fields = $$('.field'), prods = $$('.prod'), pindex = $('#pindex'), ilinks = $$('#pindex a'), hdr = $('#hdr');
  const viewHome = $('#view-home'), viewAcc = $('#view-accord');
  viewAcc.classList.add('off');
  let vw = 0, vh = 0, dpr = 1, renderer = null, ctx2 = null, view = 'home';
  let tanT = Math.tan(CardinalGL.LEG_ANGLE), qStar = .3, L0 = null;
  let px = 0, py = 0, tpx = 0, tpy = 0, raf = 0, last = { q: 0, u: 0, k: 0 };

  /* ---------- opening renderer (WebGL2, else a composed 2D painter) ---------- */
  try { if (Q.get('gl') === '0') throw 0; renderer = new CardinalGL.OpeningRenderer(cv) } catch (e) { renderer = null; ctx2 = cv.getContext('2d'); root.classList.add('nogl') }

  function anchorFor(op) {
    const cs = getComputedStyle(hcomp), pad = parseFloat(cs.paddingLeft), r = hcomp.getBoundingClientRect(), cl = r.left + pad, cw = r.width - 2 * pad;
    if (vw < 900) return op === 'b1' ? { ax: vw * .62, ay: vh * .31, size: vh * .36 } : op === 'b2' ? { ax: vw * .72, ay: vh * .27, size: vh * 1.15 } : { ax: vw * .66, ay: vh * .30, size: vh * .9 };
    return op === 'b1' ? { ax: cl + cw * .80, ay: vh * .52, size: vh * .60 } : op === 'b2' ? { ax: cl + cw * .84, ay: vh * .50, size: vh * 2.0 } : { ax: cl + cw * .76, ay: vh * .50, size: vh };
  }
  function sizeCanvas() {
    dpr = Math.max(1, Math.min(window.devicePixelRatio || 1, vw < 900 ? 1.75 : 2, Math.sqrt(3.4e6 / (vw * vh))));
    const w = Math.round(vw * dpr), h = Math.round(vh * dpr); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h }
  }
  function drawOpen(q, t) {
    const an = anchorFor(OPENING), cosT = Math.cos(Math.atan(tanT)), sinT = Math.sin(Math.atan(tanT));
    const tau = sm(clamp((q - .06) / .86)) * vh * 1.5;
    const o = { cssW: vw, cssH: vh, phone: vw < 900, ax: an.ax - tau * sinT, ay: an.ay - tau * cosT, size: an.size, px, py, t, fade: 1 - sm((q - .5) / .42), floor: 1 - sm(q / .34), opening: OPENING };
    if (renderer) renderer.draw(OPENING, o);
    else { const c = cv.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.globalAlpha = o.fade; CardinalGL.paint2D(c, OPENING, o); c.globalAlpha = 1 }
  }
  function measureEdge() {                                  // the lit outer edge of the A's right leg, at rest: the line the first colour field takes over
    if (!renderer) {
      const an = anchorFor(OPENING); const c = cv.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0);
      const e = CardinalGL.paint2D(c, OPENING, { cssW: vw, cssH: vh, phone: vw < 900, ax: an.ax, ay: an.ay, size: an.size }); return e;
    }
    const an = anchorFor(OPENING); renderer.resize(vw, vh, dpr);
    renderer.draw(OPENING, { cssW: vw, cssH: vh, phone: vw < 900, ax: an.ax, ay: an.ay, size: an.size, px: 0, py: 0, t: 0, fade: 1, floor: 1, opening: OPENING });
    return renderer.edgeLine();
  }

  /* ---------- geometry of the colour-field boundary: parallel to the A's leg edge ---------- */
  const xtOf = a => lerp(vw, -tanT * vh, a);
  function setField(el, a) {
    if (a <= .001) { el.style.clipPath = 'polygon(100% 0,100% 0,100% 0,100% 0)'; return }
    if (a >= .999) { el.style.clipPath = 'none'; return }
    const xt = xtOf(a); el.style.clipPath = `polygon(${xt.toFixed(1)}px 0,${vw}px 0,${vw}px ${vh}px,${(xt + tanT * vh).toFixed(1)}px ${vh}px)`;
  }
  function setEdge(a, lightCol) {
    if (a <= .015 || a >= .985) { edge.style.opacity = 0; return }
    const xt = xtOf(a), ang = Math.atan(tanT);
    edge.style.height = (vh / Math.cos(ang) + 4) + 'px';
    edge.style.transform = `translate(${xt.toFixed(1)}px,0) rotate(${(-ang).toFixed(5)}rad)`;
    edge.style.boxShadow = `0 0 26px 3px ${lightCol}`;
    edge.style.opacity = Math.min(1, Math.min(a, 1 - a) * 9);
  }
  function solveQStar() {                                   // q at which the field boundary lies exactly on the A's leg edge
    if (!L0) return .3; const xs = L0.a[0] - L0.a[1] * tanT, as = (vw - xs) / (vw + tanT * vh); let lo = 0, hi = 1;
    for (let i = 0; i < 30; i++) { const m = (lo + hi) / 2; if (sm(m) < as) lo = m; else hi = m } return (lo + hi) / 2;
  }

  /* ---------- the scroll model ---------- */
  const rigTop = () => rig.getBoundingClientRect().top + window.scrollY;
  const yFor = k => rigTop() + (B + k * HK) * vh;
  function state() {
    const s = (window.scrollY - rigTop()) / vh, q = clamp(s / B), u = clamp((s - B) / HK, 0, 4);
    return { s, q, u, k: q < .5 ? 0 : clamp(Math.round(u), 0, 4) };
  }
  const LIGHT = { people: 'rgba(120,215,232,.6)', accord: 'rgba(230,150,205,.6)', connect: 'rgba(160,150,255,.6)', trade: 'rgba(235,200,90,.6)', procurement: 'rgba(150,220,120,.6)' };
  function update(t) {
    if (view !== 'home' || RM) { if (RM) headerTheme(); return }
    const st = state(); last = st; const { q, u } = st;
    // hero copy: leaves ahead of the A
    const ho = 1 - sm(q / .38); hero.style.opacity = ho; hero.style.transform = `translate3d(0,${(-q * vh * .30).toFixed(1)}px,0)`; hero.style.pointerEvents = ho < .5 ? 'none' : '';
    // fields
    const a = [sm(q)]; for (let k = 0; k < 4; k++) a.push(sm((u - k - .3) / .4));
    fields.forEach((f, k) => setField(f, a[k]));
    let sweeping = -1; for (let k = 0; k < 5; k++) if (a[k] > .015 && a[k] < .985) sweeping = k;
    if (sweeping >= 0) setEdge(a[sweeping], LIGHT[KEYS[sweeping]]); else edge.style.opacity = 0;
    // opening
    cv.style.visibility = q >= 1 ? 'hidden' : '';
    if (q < 1) drawOpen(q, t || 0);
    // products
    const tr = []; for (let k = 0; k < 4; k++) tr.push(a[k + 1]);
    prods.forEach((p, k) => {
      const inn = k === 0 ? sm((q - .6) / .3) : sm((tr[k - 1] - .55) / .45);
      const out = k < 4 ? 1 - sm(tr[k] / .45) : 1, o = inn * out;
      p.style.opacity = o.toFixed(3); p.style.transform = `translate3d(0,${((1 - inn) * 26 - (1 - out) * 18).toFixed(1)}px,0)`;
      p.style.pointerEvents = o > .6 ? 'auto' : 'none'; p.dataset.live = o > .6 ? '1' : '0';
    });
    pindex.classList.toggle('on', q > .45);
    ilinks.forEach((l, k) => l.setAttribute('aria-current', q > .45 && k === st.k ? 'true' : 'false'));
    headerTheme();
  }
  function headerTheme() {
    let light = false; const y = 34;
    for (const el of $$('[data-theme=light]')) { if (el.closest('.off')) continue; const r = el.getBoundingClientRect(); if (r.top <= y && r.bottom > y) { light = true; break } }
    hdr.classList.toggle('is-light', light);
  }
  function needLoop() { return !RM && view === 'home' && !document.hidden && last.q < 1 }
  function tick(t) {
    raf = 0; px += (tpx - px) * .06; py += (tpy - py) * .06; update(t);
    if (needLoop()) raf = requestAnimationFrame(tick);
  }
  const kick = () => { if (!raf) raf = requestAnimationFrame(tick) };

  /* ---------- layout ---------- */
  function layout() {
    vw = document.documentElement.clientWidth; vh = RM ? Math.max(window.innerHeight, 560) : pin.clientHeight || window.innerHeight;
    if (!RM) rig.style.height = Math.round(vh * (1 + B + 4 * HK + .3)) + 'px'; else rig.style.height = '';
    sizeCanvas();
    const prevOff = viewHome.classList.contains('off'); // measure even if hidden
    if (!prevOff) {
      const e = measureEdge(); if (e) { L0 = { a: e.a, b: e.b }; const t = (e.a[0] - e.b[0]) / (e.a[1] - e.b[1]); if (isFinite(t) && t > .15 && t < .7) tanT = t; qStar = solveQStar() }
    }
    if (RM) { staticFrame() } else update(performance.now());
    kick();
  }
  function staticFrame() {
    const an = anchorFor(OPENING); const o = { cssW: vw, cssH: vh, phone: vw < 900, ax: an.ax, ay: an.ay, size: an.size, px: 0, py: 0, t: 0, fade: 1, floor: 1, opening: OPENING };
    if (renderer) renderer.draw(OPENING, o); else { const c = cv.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); CardinalGL.paint2D(c, OPENING, o) }
    cv.style.height = vh + 'px'; headerTheme();
    ilinks.forEach((l, k) => l.setAttribute('aria-current', 'false'));
  }

  /* ---------- navigation ---------- */
  function goTo(k, instant) {
    const beh = RM || instant ? 'auto' : 'smooth';
    if (RM) { const el = $('#p-' + KEYS[k]); window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 0, behavior: 'auto' }); return }
    window.scrollTo({ top: yFor(k) + 1, behavior: beh });
  }
  function toCompany() { const el = $('#company'); window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY, behavior: RM ? 'auto' : 'smooth' }) }
  function setView(v) { view = v; document.body.dataset.route = v; viewHome.classList.toggle('off', v !== 'home'); viewAcc.classList.toggle('off', v !== 'accord'); document.body.classList.toggle('route-accord', v === 'accord') }

  const fly = $('#fly');
  function flight(srcSvg, srcRect, dstSvg, done) {
    if (RM || !srcRect) { done && done(); return }
    const dst = dstSvg.getBoundingClientRect(); const c = srcSvg.cloneNode(true); c.removeAttribute('class'); c.style.width = srcRect.width + 'px'; c.style.height = srcRect.height + 'px'; c.style.left = srcRect.left + 'px'; c.style.top = srcRect.top + 'px';
    fly.innerHTML = ''; fly.appendChild(c); dstSvg.style.opacity = 0;
    const s = dst.width / srcRect.width, dx = dst.left - srcRect.left, dy = dst.top - srcRect.top;
    const an = c.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx}px,${dy}px) scale(${s})` }], { duration: 760, easing: 'cubic-bezier(.65,0,.2,1)', fill: 'forwards' });
    an.onfinish = () => { dstSvg.style.opacity = ''; fly.innerHTML = ''; done && done() };
    an.oncancel = () => { dstSvg.style.opacity = ''; fly.innerHTML = '' };
  }
  function enterAccord(push) {
    const src = $('.prod[data-k=accord] .sym'); const sr = src && view === 'home' && !RM ? src.getBoundingClientRect() : null; const srcSvg = src;
    if (push) { history.replaceState({ scroll: window.scrollY, k: last.k }, '', location.href); history.pushState({ v: 'accord' }, '', '#/accord') }
    setView('accord'); window.scrollTo(0, 0); closeMenu(); $$('[data-reveal]', viewAcc).forEach(e => e.classList.remove('in')); observe();
    const dst = $('#asym .sym'); if (sr && srcSvg && last.q > .5) flight(srcSvg, sr, dst); headerTheme();
  }
  function enterHome(st) {
    const from = view === 'accord' ? $('#asym .sym') : null; const sr = from && !RM ? from.getBoundingClientRect() : null;
    setView('home'); layout();
    if (st && st.scroll != null) window.scrollTo(0, st.scroll); update(performance.now());
    if (sr && from) { const dst = $('.prod[data-k=accord] .sym'); if (dst && last.k === 1) flight(from, sr, dst) }
    headerTheme(); kick();
  }
  function route(ev) {
    const h = location.hash || '#/', st = history.state;
    if (h === '#/accord') { if (view !== 'accord') enterAccord(false); return }
    if (view !== 'home') { enterHome(st); if (st && st.scroll != null) return }
    if (h.startsWith('#/p/')) { const k = KEYS.indexOf(h.slice(4)); if (k >= 0) goTo(k, ev === 'init') } else if (h === '#/company') toCompany(); else if (h === '#/' || h === '') { if (ev !== 'init') window.scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' }) }
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#/"]'); if (!a) return; const h = a.getAttribute('href'); e.preventDefault(); closeMenu();
    if (h === '#/accord') { if (location.hash !== '#/accord') enterAccord(true); return }
    if (location.hash !== h) { if (view === 'accord') { history.pushState({}, '', h); route() } else history.replaceState(history.state, '', h) }
    if (view !== 'home') return;
    if (h.startsWith('#/p/')) goTo(KEYS.indexOf(h.slice(4))); else if (h === '#/company') toCompany(); else window.scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' });
  });
  addEventListener('popstate', () => route('pop'));
  // a keyboard user can tab to any product copy: bring it into view first
  prods.forEach((p, k) => p.addEventListener('focusin', () => { if (!RM && p.dataset.live !== '1') goTo(k, true) }));

  /* ---------- the Products menu ---------- */
  const pbtn = $('#pbtn'), pmenu = $('#pmenu');
  function closeMenu() { pmenu.hidden = true; pbtn.setAttribute('aria-expanded', 'false') }
  pbtn.addEventListener('click', e => { e.stopPropagation(); const open = pmenu.hidden; pmenu.hidden = !open; pbtn.setAttribute('aria-expanded', String(open)); if (open) $('a', pmenu).focus() });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !pmenu.hidden) { closeMenu(); pbtn.focus() } });
  document.addEventListener('click', e => { if (!pmenu.hidden && !e.target.closest('.pm')) closeMenu() });

  /* ---------- reveals ---------- */
  let io; function observe() {
    if (!io) io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target) } }), { threshold: .15 });
    $$('[data-reveal]:not(.in)').forEach(e => { if (RM) e.classList.add('in'); else io.observe(e) });
  }

  /* ---------- events ---------- */
  addEventListener('scroll', () => { if (view === 'home') { kick(); update(performance.now()) } else headerTheme() }, { passive: true });
  let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (view === 'home') layout() }, 120) });
  addEventListener('pointermove', e => { if (e.pointerType === 'touch') return; tpx = e.clientX / innerWidth * 2 - 1; tpy = e.clientY / innerHeight * 2 - 1; kick() }, { passive: true });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) kick() });
  mq.addEventListener && mq.addEventListener('change', () => location.reload());

  /* ---------- start ---------- */
  const noise = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), d = x.createImageData(128, 128); for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255 } x.putImageData(d, 0, 0); return c.toDataURL() })();
  $('.grain').style.backgroundImage = `url(${noise})`;
  setView(location.hash === '#/accord' ? 'accord' : 'home');
  if (view === 'accord') viewHome.classList.remove('off');       // measure first, then hide
  layout(); if (view === 'accord') viewHome.classList.add('off');
  observe();
  const ready = () => requestAnimationFrame(() => requestAnimationFrame(() => hero.classList.add('is-in')));
  if (RM) hero.classList.add('is-in'); else (document.fonts && document.fonts.ready ? document.fonts.ready.then(ready) : ready());
  route('init');
  window.__r2 = { state, goTo, layout, opening: OPENING, get tanT() { return tanT }, get qStar() { return qStar }, get L0() { return L0 }, get renderer() { return renderer ? 'webgl2' : '2d' }, get view() { return view }, get RM() { return RM } };
})();
