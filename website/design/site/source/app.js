/* Cardinal · the complete site study · interaction layer.
   Motion language: calm, long, decelerating; light changes, objects do not bounce. Nothing is inert while artwork rises and nothing makes the visitor wait.
   Rules: no image rendering at runtime (plates are baked WebP), work only when visible, ordinary scrolling (no capture or forced stops),
   one navigation at a time with latest-wins (a new navigation finishes the running transition at once), and a composed static alternative for reduced motion. */
(function () {
  'use strict';
  var D = document, root = D.documentElement;
  var SLOTS = JSON.parse(D.getElementById('slots').textContent), CONF = JSON.parse(D.getElementById('conf').textContent);
  var KEYS = CONF.keys, NAMES = CONF.names, TOPICS = CONF.topics, KC = CONF.contact, PROTO = CONF.proto;
  var Q = new URLSearchParams(location.search);
  var mqRM = matchMedia('(prefers-reduced-motion: reduce)'), mqM = matchMedia('(max-width: 760px)');
  var $ = function (s, r) { return (r || D).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
  var reduced = mqRM.matches || Q.get('rm') === '1', mobile = mqM.matches, overrides = {}, busy = false, cur = null, justCancelled = false;
  var T = { micro: 450, reveal: 900, transition: 1400, dissolve: 2200 };
  var EASE = { out: 'cubic-bezier(.16,.84,.24,1)', io: 'cubic-bezier(.7,0,.2,1)', soft: 'cubic-bezier(.4,0,.2,1)' };
  var clamp = function (x, a, b) { return x < a ? a : x > b ? b : x; };
  if (!(window.CSS && CSS.registerProperty)) root.classList.add('np');
  if (Q.get('review') === '1') root.classList.add('review');
  try { history.scrollRestoration = 'manual'; } catch (e) { }

  /* ---------- image slots: baked WebP plates, mounted lazily and decoded off the main thread ---------- */
  function plate(id, kind) { var e = D.getElementById('pl-' + id + '-' + kind); return e ? e.textContent : ''; }
  function focal(fig) { var S = SLOTS[fig.dataset.slot], f = mobile ? S.fm : S.fd, m = $('.slot__media', fig); m.style.setProperty('--fx', f[0] * 100 + '%'); m.style.setProperty('--fy', f[1] * 100 + '%'); }
  function mount(fig) {
    var id = fig.dataset.slot, S = SLOTS[id], base = S.same || id, media = $('.slot__media', fig), kind = mobile ? 'm' : 'd', u, key;
    focal(fig);
    if (overrides[id]) { var o = overrides[id]; u = mobile ? (o.mobile || o.desktop) : (o.desktop || o.mobile); key = 'o|' + u; } else { key = base + '|' + kind; u = null; }
    if (fig._k === key) return Promise.resolve();
    fig._k = key; if (u === null) u = plate(base, kind);
    var im = new Image(); im.alt = ''; im.decoding = 'async'; im.src = u;
    return (im.decode ? im.decode() : Promise.resolve()).catch(function () { }).then(function () {
      if (fig._k !== key) return; media.textContent = ''; media.appendChild(im); fig.classList.add('is-ready'); fig.dispatchEvent(new CustomEvent('slotready'));
    });
  }
  window.CardinalSlots = {
    data: SLOTS,
    set: function (id, urls) { overrides[id] = urls; $$('.slot[data-slot="' + id + '"]').forEach(mount); },
    reset: function (id) { delete overrides[id]; $$('.slot[data-slot="' + id + '"]').forEach(function (f) { f._k = null; mount(f); }); }
  };
  /* plates load by need: the visible view's first plate at once, its other plates when idle; other views only when they are opened */
  function mountView(view, firstId) {
    var figs = $$('.slot', view), head = figs.filter(function (f) { return f.dataset.slot === firstId; }), rest = figs.filter(function (f) { return head.indexOf(f) < 0; });
    var p = Promise.all(head.map(mount));
    p.then(function () { var i = 0; (function next() { if (i >= rest.length) return; var f = rest[i++]; var run = function () { mount(f).then(next); }; if ('requestIdleCallback' in window) requestIdleCallback(run, { timeout: 900 }); else setTimeout(run, 60); })(); });
    return p;
  }
  window.__ready = function () { return Promise.all($$('.slot').map(mount)); };

  /* ---------- the portfolio stage (Home) ---------- */
  var stage = $('#stage'), cards = $$('.pcard'), plates = $('.stage__plates'), sview = $('.stage__view'), figs = {}, sidx = $$('.sindex a'), active = null, jumpLock = false, lockT = 0;
  $$('.slot--stage').forEach(function (f) { figs[f.dataset.slot] = f; });
  var ACC = { people: '#3C8E9D', accord: '#B26F9E', connect: '#8075D8', trade: '#C9A227', procurement: '#6FA85E' };
  function setPh() { stage.style.setProperty('--ph', Math.round(plates.getBoundingClientRect().height) + 'px'); }
  function layoutStage() {
    var keep = active == null ? 0 : active;
    cards.forEach(function (c) { var f = figs[c.dataset.key]; if (reduced) c.insertBefore(f, c.firstChild); else sview.insertBefore(f, sview.firstChild); });
    KEYS.forEach(function (k) { figs[k].classList.remove('is-active', 'is-leaving'); });
    active = null; if (!reduced) setActive(keep, true); setPh();
  }
  function setActive(i, quiet) {
    i = clamp(i | 0, 0, KEYS.length - 1);
    if (i === active && !quiet) return;
    var prev = active, nf = figs[KEYS[i]], pf = prev == null ? null : figs[KEYS[prev]];
    stage.dataset.dir = (prev != null && i < prev) ? 'up' : 'down';
    if (quiet) { stage.classList.add('no-tr'); setTimeout(function () { stage.classList.remove('no-tr'); }, 140); }
    KEYS.forEach(function (k) { var f = figs[k]; f.classList.remove('is-leaving'); if (f !== nf) f.classList.remove('is-active'); });
    if (pf && pf !== nf && !quiet) { pf.classList.add('is-leaving'); setTimeout(function () { pf.classList.remove('is-leaving'); }, T.dissolve + 150); }
    nf.classList.add('is-active'); active = i; stage.dataset.active = i;
    stage.style.setProperty('--acc-l', ACC[KEYS[i]]);
    cards.forEach(function (c, j) { c.classList.toggle('is-on', j === i); });
    sidx.forEach(function (a, j) { a.classList.toggle('is-active', j === i); if (j === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  function readingMid() { var vh = innerHeight; if (!mobile) return vh * 0.5; var ph = plates.getBoundingClientRect().height; return ph + (vh - ph) * 0.45; }
  function trackStage() {
    if (reduced || !cur || cur.view !== 'home' || jumpLock) return;
    var r = stage.getBoundingClientRect(), vh = innerHeight; if (r.bottom < 0 || r.top > vh) return;
    var mid = readingMid(), best = 0, bd = 1e9; cards.forEach(function (c, i) { var b = c.getBoundingClientRect(), d = Math.abs((b.top + b.height / 2) - mid); if (d < bd) { bd = d; best = i; } });
    setActive(best);
  }
  cards.forEach(function (c, i) {
    c.addEventListener('mouseenter', function () { stage.dataset.hov = 1; }); c.addEventListener('mouseleave', function () { stage.dataset.hov = 0; });
    c.addEventListener('focusin', function () { if (!reduced && active !== i) { jumpLock = false; setActive(i); } stage.dataset.hov = 1; }); c.addEventListener('focusout', function () { stage.dataset.hov = 0; });
  });
  function unlockSoon() { clearTimeout(lockT); lockT = setTimeout(function () { jumpLock = false; trackStage(); }, 220); }
  addEventListener('scroll', function () { if (jumpLock) unlockSoon(); }, { passive: true });
  function cardTop(i) { return cards[i].getBoundingClientRect().top + scrollY; }
  function jumpTo(i, instant) {
    i = clamp(i | 0, 0, KEYS.length - 1);
    if (reduced) { scrollTo({ top: cardTop(i), behavior: 'auto' }); return; }
    jumpLock = true; setActive(i, !!instant); scrollTo({ top: cardTop(i), behavior: instant ? 'auto' : 'smooth' }); unlockSoon();
  }
  if (window.ResizeObserver) new ResizeObserver(setPh).observe(plates); addEventListener('resize', setPh);

  /* ---------- heroes: choreography, plate dissolve, parallax ---------- */
  var heroHome = $('#top'), hA = $('.slot[data-slot="hero-a"]'), hB = $('.slot[data-slot="hero-b"]'), cycleT = null, px = 0, tx = 0, raf = 0;
  function startHero(hero) {
    if (!hero || hero.dataset.played) return; hero.dataset.played = 1;
    hero.classList.remove('is-in', 'is-lit'); void hero.offsetWidth;
    requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add('is-in'); setTimeout(function () { hero.classList.add('is-lit'); }, 4600); }); });
  }
  function cycleHero() {
    if (reduced || D.hidden || !cur || cur.view !== 'home' || heroHome.classList.contains('is-covered') || !hB.classList.contains('is-ready')) return;
    var on = hA.classList.contains('is-on'), from = on ? hA : hB, to = on ? hB : hA;
    to.classList.add('is-on'); from.classList.remove('is-on');
  }
  function startCycle() { stopCycle(); if (reduced) return; cycleT = setInterval(cycleHero, 11000); }
  function stopCycle() { clearInterval(cycleT); cycleT = null; }
  function curHero() { return cur ? $('.hero', viewEl(cur)) : null; }
  function loop() {
    raf = 0; if (reduced || D.hidden) return; var h = curHero();
    tx += (px - tx) * 0.05; if (h) h.style.setProperty('--px', (-tx * 14).toFixed(2) + 'px');
    if (Math.abs(px - tx) > 0.0004) raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf && !reduced) raf = requestAnimationFrame(loop); }
  addEventListener('pointermove', function (e) { if (e.pointerType === 'touch') return; px = e.clientX / innerWidth - 0.5; kick(); }, { passive: true });
  D.addEventListener('visibilitychange', function () { if (!D.hidden) kick(); });

  /* ---------- scroll: header theme, hero hand-over, stage, pull-quote and band ---------- */
  var hdr = $('#hdr'), pull = $('#pull'), rws = $$('.rw', pull), ticking = false;
  function themeAt(y) {
    var els = $$('[data-theme]').filter(function (e) { return e.offsetParent !== null || e.classList.contains('hero'); }), th = 'dark', i;
    for (i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); if (r.top <= y && r.bottom > y) th = els[i].dataset.theme; }
    return th;
  }
  function onScroll() {
    ticking = false; if (!cur) return;
    hdr.classList.toggle('is-light', themeAt(hdr.offsetHeight * 0.5) === 'light' || themeAt(hdr.offsetHeight + 30) === 'light');
    var v = viewEl(cur), hero = $('.hero', v);
    if (hero) { var hp = reduced ? 0 : clamp(scrollY / hero.offsetHeight, 0, 1); hero.style.setProperty('--hp', hp.toFixed(3)); hero.classList.toggle('is-covered', scrollY > hero.offsetHeight * 1.02); }
    trackStage();
    if (!reduced) {
      var vh = innerHeight;
      if (cur.view === 'home') { var r = pull.getBoundingClientRect(), p = clamp((vh * 0.88 - r.top) / (r.height + vh * 0.32), 0, 1), n = Math.round(p * rws.length * 1.06); rws.forEach(function (w, i) { w.classList.toggle('on', i < n); }); }
      $$('.band .slot__media', v).forEach(function (m) { var b = m.closest('.band').getBoundingClientRect(), q = clamp((vh - b.top) / (vh + b.height), 0, 1); m.style.transform = 'scale(1.08) translate3d(0,' + ((q - 0.5) * -46) + 'px,0)'; });
    }
    saveSoon();
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', function () { requestAnimationFrame(onScroll); });

  /* ---------- reveals ---------- */
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.14, rootMargin: '0px 0px -6% 0px' }) : null;
  function observeReveals(scope) { $$('[data-reveal],[data-mask]', scope).forEach(function (e) { if (io && !reduced) io.observe(e); else e.classList.add('in'); }); }

  /* ---------- routes ---------- */
  var ROUTES = CONF.routes, VIEW_ID = { home: 'view-home', contact: 'view-contact', privacy: 'view-privacy', notfound: 'view-404' };
  function viewEl(r) { return D.getElementById(r.view === 'product' ? 'view-p-' + r.key : VIEW_ID[r.view]); }
  function routeId(r) { return r.view === 'product' ? 'product:' + r.key : r.view; }
  function parse(h) {
    var s = (h || '').replace(/^#/, ''), q = '', i = s.indexOf('?'); if (i >= 0) { q = s.slice(i + 1); s = s.slice(0, i); }
    var seg = s.replace(/^\/+|\/+$/g, '').split('/').filter(Boolean), params = new URLSearchParams(q);
    if (!seg.length) return { view: 'home', anchor: null };
    if (seg[0] === 'products' && seg.length === 1) return { view: 'home', anchor: 'products' };
    if (seg[0] === 'company' && seg.length === 1) return { view: 'home', anchor: 'company' };
    if (seg[0] === 'products' && seg.length === 2 && KEYS.indexOf(seg[1]) >= 0) return { view: 'product', key: seg[1] };
    if (seg[0] === 'contact' && seg.length === 1) { var t = params.get('topic'), f = params.get('from'); return { view: 'contact', topic: (KEYS.indexOf(t) >= 0 || t === 'general') ? t : 'general', from: KEYS.indexOf(f) >= 0 ? f : null }; }
    if (seg[0] === 'privacy' && seg.length === 1) return { view: 'privacy' };
    return { view: 'notfound' };
  }
  function setMeta(r) {
    var M = ROUTES[routeId(r)]; D.title = M.title; $('meta[name=description]').setAttribute('content', M.description);
    var path = r.view === 'product' ? '/products/' + r.key : r.view === 'contact' ? '/contact' : r.view === 'privacy' ? '/privacy' : '/';
    $('link[rel=canonical]').setAttribute('href', 'https://example.invalid' + path); D.body.dataset.route = routeId(r);
  }
  function scrollToAnchor(a, instant) { var el = D.getElementById(a); if (el) scrollTo({ top: el.getBoundingClientRect().top + scrollY, behavior: (reduced || instant) ? 'auto' : 'smooth' }); }
  function focusFor(r) {
    var v = viewEl(r), el = r.view === 'home' && r.anchor ? $(r.anchor === 'products' ? '#products h2' : '#company h2') : $('h1', v);
    if (el) try { el.focus({ preventScroll: true }); } catch (e) { }
  }
  /* history state: scroll and selected product are saved on the current entry, so Back lands on the same place and product */
  var saveT = 0;
  function saveState() { if (!cur || busy) return; try { history.replaceState({ v: 1, y: Math.round(scrollY), a: active, id: routeId(cur) }, ''); } catch (e) { } }
  function saveSoon() { clearTimeout(saveT); saveT = setTimeout(saveState, 160); }
  function stateFor() { var s = history.state; return s && s.v === 1 ? s : null; }

  function showNow(r, o) {
    cur = r; $$('.view').forEach(function (v) { v.hidden = true; }); var v = viewEl(r); v.hidden = false; setMeta(r);
    var first = r.view === 'home' ? 'hero-a' : r.view === 'product' ? r.key + '-hero' : null;
    if (r.view === 'home' || r.view === 'product') mountView(v, first);
    startHero($('.hero', v)); observeReveals(v);
    if (r.view === 'home') startCycle(); else stopCycle();
    if (r.view === 'contact') openContact(r, o.st);
    var st = o.st && o.st.id === routeId(r) ? o.st : null;
    if (r.view === 'home') {
      setPh();
      if (st) { setActive(st.a == null ? 0 : st.a, true); scrollTo(0, st.y); }
      else if (r.anchor) { scrollTo(0, 0); scrollToAnchor(r.anchor, true); }
      else scrollTo(0, 0);
    } else scrollTo(0, st ? st.y : 0);
    onScroll(); kick();
  }
  var vt = $('.vt'), tr = null;
  function cancelTransition() { if (tr) { var t = tr; tr = null; t.cancel(); justCancelled = true; setTimeout(function () { justCancelled = false; }, 700); } }
  function swap(o) {
    cancelTransition();
    var dead = false, switched = false, fly = null, fr = o.fromEl && o.fromEl.getBoundingClientRect(), anims = [];
    busy = true;
    function fin() {
      if (dead) return; dead = true; anims.forEach(function (a) { try { a.cancel(); } catch (e) { } }); try { vt.getAnimations().forEach(function (x) { x.cancel(); }); } catch (e) { }
      vt.classList.remove('on'); if (fly) fly.remove(); tr = null;
      if (!switched) { switched = true; o.doSwitch(); }
      busy = false; if (o.after) o.after();
    }
    tr = { cancel: fin };
    if (!vt.animate) { fin(); return; }
    if (fr && fr.width) { fly = o.fromEl.cloneNode(true); fly.className = 'fly'; fly.removeAttribute('id'); fly.innerHTML = fly.innerHTML.replace(/\bid="([^"]+)"/g, 'id="$1-f"').replace(/url\(#([^)]+)\)/g, 'url(#$1-f)'); fly.style.cssText = 'left:' + fr.left + 'px;top:' + fr.top + 'px;width:' + fr.width + 'px;height:' + fr.height + 'px'; D.body.appendChild(fly); }
    var dn = o.fast ? 480 : T.reveal, up = o.fast ? 720 : T.transition;
    vt.classList.add('on');
    var a = vt.animate([{ opacity: 0 }, { opacity: 1 }], { duration: dn, easing: EASE.io, fill: 'forwards' }); anims.push(a);
    a.onfinish = function () {
      if (dead) return; switched = true; o.doSwitch();
      requestAnimationFrame(function () { requestAnimationFrame(function () {
        if (dead) return;
        var to = o.toEl && o.toEl(), trc = to && to.getBoundingClientRect();
        if (fly && trc && trc.width && trc.top > -4 && trc.top < innerHeight) anims.push(fly.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: 'translate(' + (trc.left - fr.left) + 'px,' + (trc.top - fr.top) + 'px) scale(' + (trc.width / fr.width) + ')' }], { duration: up, easing: EASE.io, fill: 'forwards' }));
        else if (fly) { fly.remove(); fly = null; }
        var b = vt.animate([{ opacity: 1 }, { opacity: 0 }], { duration: up, delay: 100, easing: EASE.soft, fill: 'forwards' }); anims.push(b); b.onfinish = fin;
      }); });
    };
  }
  function go(r, o) {
    o = o || {};
    var from = cur;
    if (!from) { showNow(r, o); return; }
    if (viewEl(from) === viewEl(r)) { /* a home anchor, or the same page again */
      cur = r; setMeta(r);
      if (r.view === 'home') { if (r.anchor) scrollToAnchor(r.anchor, o.instant); else scrollTo({ top: 0, behavior: (reduced || o.instant) ? 'auto' : 'smooth' }); if (!o.silent) focusFor(r); }
      if (r.view === 'contact') openContact(r, o.st);
      saveSoon(); return;
    }
    var animate = !reduced && !o.instant && !justCancelled;
    var after = function () { if (!o.silent) focusFor(r); saveState(); };
    if (!animate) { showNow(r, o); after(); return; }
    var fromEl = null, toEl = null;
    if (from.view === 'home' && r.view === 'product') {
      var c = $('.pcard--' + r.key), cr = c && c.getBoundingClientRect(); fromEl = c && $('.pcard__tile', c);
      if (!(cr && cr.top < innerHeight * 0.8 && cr.bottom > innerHeight * 0.2 && c.classList.contains('is-on'))) fromEl = null;
      toEl = function () { return $('.eyebrow .pcard__tile', viewEl(r)); };
    } else if (from.view === 'product' && r.view === 'home') {
      fromEl = $('.eyebrow .pcard__tile', viewEl(from));
      toEl = function () { var k = KEYS[active == null ? 0 : active], c2 = $('.pcard--' + k); return c2 && $('.pcard__tile', c2); };
    }
    swap({
      fromEl: fromEl, fast: !fromEl,
      doSwitch: function () {
        var h = $('.hero', viewEl(r)); if (r.view === 'product' && fromEl && h) h.classList.add('fly-wait');
        showNow(r, o); if (r.view === 'home' && fromEl) { var c3 = $('.pcard--' + KEYS[active == null ? 0 : active]); if (c3) c3.classList.add('fly-wait'); }
      },
      toEl: toEl,
      after: function () { $$('.fly-wait').forEach(function (e) { e.classList.remove('fly-wait'); }); after(); }
    });
  }
  function onHash(initial) {
    var wasBusy = busy; if (busy) cancelTransition();
    go(parse(location.hash), { st: stateFor(), instant: !!initial || wasBusy, silent: !!initial });
  }
  addEventListener('hashchange', function () { onHash(false); });

  /* selection links change the stage only; every other internal link navigates. A click on the link to the current place re-runs it. */
  D.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#/"]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var h = a.getAttribute('href');
    if (a.hasAttribute('data-jump') && cur && cur.view === 'home') { e.preventDefault(); if (busy) cancelTransition(); jumpTo(+a.dataset.jump); return; }
    saveState();
    if (h === location.hash || (h === '#/' && !location.hash)) { e.preventDefault(); if (busy) cancelTransition(); go(parse(h), { st: null, instant: true }); }
  });
  $$('a[href="#"]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); }); });

  /* ---------- the enquiry form: simulated delivery only, no network ---------- */
  var form = $('#enq'), errsum = $('#errsum'), fstate = $('#fstate'), confirmed = $('#confirmed'), send = $('#send'), FS = { sending: false, done: false, key: null, attempts: 0, draft: false };
  var SIM = window.__sim = { mode: Q.get('sim') || 'ok', records: [], last: null, attempts: [] };
  var FIELDS = ['topic', 'name', 'email', 'org', 'message'];
  function uid() { try { return crypto.randomUUID(); } catch (e) { return 'k' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10); } }
  function val(id) { return (form.elements[id].value || '').trim(); }
  function setErr(id, msg) {
    var f = $('[data-field=' + id + ']'), er = $('#' + id + '-err'), c = form.elements[id];
    f.classList.toggle('is-bad', !!msg);
    if (msg) { er.textContent = msg; er.hidden = false; c.setAttribute('aria-invalid', 'true'); if (root.classList.contains('review')) er.setAttribute('data-proposed', ''); }
    else { er.textContent = ''; er.hidden = true; c.removeAttribute('aria-invalid'); }
  }
  function validate() {
    var E = PROTO.fieldErrors, errs = [];
    if (!val('name')) errs.push(['name', E.name]);
    var em = val('email'); if (!em) errs.push(['email', E.email]); else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) errs.push(['email', E.emailBad]);
    if (!val('message')) errs.push(['message', E.message]);
    return errs;
  }
  function showSummary(errs) {
    var ul = $('ul', errsum); ul.textContent = '';
    errs.forEach(function (e) { var li = D.createElement('li'), b = D.createElement('button'); b.type = 'button'; b.className = 'linkbtn'; b.textContent = KC.labels[e[0]]; b.addEventListener('click', function () { form.elements[e[0]].focus(); }); li.appendChild(b); ul.appendChild(li); });
    errsum.hidden = false;
  }
  function state(kind) {
    var p = $('p', fstate); fstate.classList.toggle('is-error', kind === 'notSent');
    p.textContent = kind === 'sending' ? KC.states.sending : kind === 'notSent' ? KC.states.notSent : KC.states.uncertain; fstate.hidden = false;
  }
  function lock(on) { FS.sending = on; send.disabled = on; send.setAttribute('aria-disabled', on ? 'true' : 'false'); form.setAttribute('aria-busy', on ? 'true' : 'false'); }
  function resetForm() { form.reset(); FIELDS.forEach(function (f) { setErr(f, ''); }); errsum.hidden = true; fstate.hidden = true; confirmed.hidden = true; form.hidden = false; lock(false); FS.done = false; FS.key = null; FS.attempts = 0; }
  function openContact(r, st) {
    if (!(st && FS.draft)) resetForm();
    form.elements.topic.value = r.topic || 'general';
    var href = r.from ? '#/products/' + r.from : '#/', txt = r.from ? NAMES[r.from] : 'Cardinal';
    [$('#backlink'), $('#backlink2')].forEach(function (b) { b.setAttribute('href', href); $('span', b).textContent = txt; b.setAttribute('aria-label', 'Back to ' + txt); });
    FS.draft = true;
  }
  /* The simulated receiving end: it records an enquiry once per idempotency key. 'uncertain' stores it but loses the reply, so a retry must not duplicate. */
  function deliver(p) {
    return new Promise(function (resolve) {
      var m = SIM.mode, first = FS.attempts === 1;
      setTimeout(function () {
        SIM.attempts.push({ key: p.idempotencyKey, mode: m });
        if (p.website) { resolve('ok'); return; }
        if (m === 'fail' || m === 'offline') { resolve('fail'); return; }
        if (!SIM.records.some(function (x) { return x.idempotencyKey === p.idempotencyKey; })) SIM.records.push(p);
        resolve(m === 'uncertain' && first ? 'uncertain' : 'ok');
      }, m === 'offline' ? 250 : (reduced ? 300 : 1100));
    });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault(); if (FS.sending || FS.done) return;
    var errs = validate(); FIELDS.forEach(function (f) { setErr(f, ''); }); fstate.hidden = true;
    if (errs.length) { errs.forEach(function (x) { setErr(x[0], x[1]); }); showSummary(errs); errsum.focus(); return; }
    errsum.hidden = true; lock(true); state('sending'); FS.attempts++; FS.key = FS.key || uid();
    var t = val('topic'), p = { topic: t === 'general' ? 'General enquiry' : TOPICS[t], intent: t === 'general' ? 'general' : 'product', name: val('name'), email: val('email'), organisation: val('org'), message: val('message'),
      source: { route: routeId(cur), from: cur.from || null }, idempotencyKey: FS.key, submittedAt: new Date().toISOString(), website: form.elements.website.value };
    SIM.last = p;
    deliver(p).then(function (res) {
      lock(false);
      if (res === 'ok') {
        FS.done = true; fstate.hidden = true; form.hidden = true;
        $('p', confirmed).textContent = t === 'general' ? KC.states.confirmedGeneral : KC.states.confirmedAbout.replace('{product}', NAMES[t]);
        confirmed.hidden = false; confirmed.focus();
      } else { state(res === 'uncertain' ? 'uncertain' : 'notSent'); fstate.focus(); }
    });
  });
  FIELDS.forEach(function (f) {
    form.elements[f].addEventListener('input', function () {
      setErr(f, ''); if (!$$('.field.is-bad').length) errsum.hidden = true;
      else $$('li', errsum).forEach(function (li) { if (li.textContent === KC.labels[f]) li.remove(); });
    });
  });

  /* ---------- reduced motion, live; breakpoint changes ---------- */
  function applyRM() { root.classList.toggle('rm', reduced); if (reduced) { stopCycle(); rws.forEach(function (w) { w.classList.add('on'); }); } else if (cur && cur.view === 'home') startCycle(); layoutStage(); }
  mqRM.addEventListener('change', function () { reduced = mqRM.matches || Q.get('rm') === '1'; applyRM(); observeReveals(D); onScroll(); });
  var rz; mqM.addEventListener('change', function () { mobile = mqM.matches; clearTimeout(rz); rz = setTimeout(function () { $$('.slot').forEach(function (f) { if (f.classList.contains('is-ready')) mount(f); }); setPh(); }, 120); });
  addEventListener('pagehide', saveState);

  /* ---------- review layer (?review=1): never in the public presentation ---------- */
  function review() {
    var p = D.createElement('aside'); p.className = 'rv'; p.setAttribute('aria-label', 'Review notes');
    p.innerHTML = '<h2>Review notes</h2><ul><li>Route: <b id="rv-r"></b></li><li>Simulated delivery: <span id="rv-s"></span></li><li>Dashed outlines mark proposed text awaiting approval.</li></ul>';
    D.body.appendChild(p);
    var s = $('#rv-s', p); ['ok', 'fail', 'uncertain', 'offline'].forEach(function (m) { var a = D.createElement('a'); a.href = '#'; a.textContent = m; a.style.marginRight = '8px'; a.addEventListener('click', function (e) { e.preventDefault(); SIM.mode = m; upd(); }); s.appendChild(a); });
    function upd() { $('#rv-r', p).textContent = D.body.dataset.route; $$('a', s).forEach(function (a) { a.style.fontWeight = a.textContent === SIM.mode ? '700' : '400'; }); }
    addEventListener('hashchange', upd); upd();
    $$('.ph, #view-404 h1, #view-404 .page__lead a').forEach(function (e) { e.setAttribute('data-proposed', ''); });
  }

  /* ---------- go ---------- */
  root.classList.toggle('rm', reduced);
  onHash(true); applyRM(); saveState();
  if (root.classList.contains('review')) review();
  window.__b = { stopCycle: stopCycle, cycleHero: cycleHero, setActive: setActive, jumpTo: jumpTo, ready: window.__ready,
    get route() { return cur && routeId(cur); }, get busy() { return busy; }, get active() { return active; }, get cur() { return cur; } };
})();
