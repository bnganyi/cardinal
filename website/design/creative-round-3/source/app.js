/* Cardinal · refined Direction B · motion and interaction layer.
   Motion language: calm, long, decelerating; nothing bounces or flashes. Tokens live in styles.css (--e-*, --d*) and mirrored below as T / EASE.
   Rules it follows: no image rendering at runtime (plates are baked WebP), work only when visible, pause when the tab is hidden,
   ordinary scrolling only (no scroll capture, forced stops or waiting), and a composed static alternative for reduced motion. */
(function () {
  'use strict';
  var D = document, root = D.documentElement;
  var SLOTS = JSON.parse(D.getElementById('slots').textContent);
  var mqRM = matchMedia('(prefers-reduced-motion: reduce)'), mqM = matchMedia('(max-width: 760px)');
  var $ = function (s, r) { return (r || D).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
  var forceRM = /[?&](rm=1|motion=reduce)/.test(location.search);
  var reduced = mqRM.matches || forceRM, mobile = mqM.matches, route = null, overrides = {}, busy = false;
  var T = { micro: 450, reveal: 900, transition: 1400, dissolve: 2200 };
  var EASE = { out: 'cubic-bezier(.16,.84,.24,1)', io: 'cubic-bezier(.7,0,.2,1)', soft: 'cubic-bezier(.4,0,.2,1)' };
  var clamp = function (x, a, b) { return x < a ? a : x > b ? b : x; };
  if (!(window.CSS && CSS.registerProperty)) root.classList.add('np'); /* no @property: dissolves fall back to opacity */

  /* ---------- image slots: baked WebP plates, mounted lazily and decoded off the main thread ---------- */
  var mounted = {};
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
  /* Swap a procedural plate for a real photograph without touching layout or motion */
  window.CardinalSlots = {
    data: SLOTS,
    set: function (id, urls) { overrides[id] = urls; $$('.slot[data-slot="' + id + '"]').forEach(mount); },
    reset: function (id) { delete overrides[id]; $$('.slot[data-slot="' + id + '"]').forEach(function (f) { f._k = null; mount(f); }); }
  };
  var VIEW_SLOTS = { home: ['hero-a', 'hero-b', 'people', 'accord', 'connect', 'trade', 'procurement', 'about'], accord: ['accord-hero', 'accord-branch'] };
  function mountView(name, first) {
    var ids = VIEW_SLOTS[name], figs = [];
    ids.forEach(function (id) { $$('.slot[data-slot="' + id + '"]').forEach(function (f) { figs.push(f); }); });
    var head = figs.filter(function (f) { return f.dataset.slot === (first || ids[0]); }), rest = figs.filter(function (f) { return head.indexOf(f) < 0; });
    var p = Promise.all(head.map(mount));
    p.then(function () {
      var i = 0; (function next() { if (i >= rest.length) return; var f = rest[i++]; var run = function () { mount(f).then(next); }; if ('requestIdleCallback' in window) requestIdleCallback(run, { timeout: 900 }); else setTimeout(run, 60); })();
    });
    return p;
  }
  window.__ready = function () { return Promise.all($$('.slot').map(mount)); };

  /* ---------- the portfolio stage ---------- */
  var stage = $('#stage'), cards = $$('.pcard'), plates = $('.stage__plates'), figs = {}, sidx = $$('.sindex a'), active = null, jumpLock = false, lockT = 0;
  $$('.slot--stage').forEach(function (f) { figs[f.dataset.slot] = f; });
  var KEYS = Object.keys(figs);
  var ACC = { people: '#3C8E9D', accord: '#B26F9E', connect: '#8075D8', trade: '#C9A227', procurement: '#6FA85E' };
  function layoutStage() {
    cards.forEach(function (c) { var f = figs[c.dataset.key]; if (reduced) c.insertBefore(f, c.firstChild); else plates.insertBefore(f, plates.firstChild); });
    KEYS.forEach(function (k) { figs[k].classList.remove('is-active', 'is-leaving'); });
    active = null; if (!reduced) setActive(0, true);
  }
  function setActive(i, quiet) {
    if (i === active && !quiet) return;
    var prev = active, nf = figs[KEYS[i]], pf = prev == null ? null : figs[KEYS[prev]];
    stage.dataset.dir = (prev != null && i < prev) ? 'up' : 'down';
    if (quiet) { stage.classList.add('no-tr'); setTimeout(function () { stage.classList.remove('no-tr'); }, 120); }
    KEYS.forEach(function (k) { var f = figs[k]; f.classList.remove('is-leaving'); if (f !== nf) f.classList.remove('is-active'); });
    if (pf && pf !== nf && !quiet) { pf.classList.add('is-leaving'); setTimeout(function () { pf.classList.remove('is-leaving'); }, T.dissolve + 150); }
    nf.classList.add('is-active'); active = i; stage.dataset.active = i;
    stage.style.setProperty('--acc-l', ACC[KEYS[i]]);
    cards.forEach(function (c, j) { c.classList.toggle('is-on', j === i); });
    sidx.forEach(function (a, j) { a.classList.toggle('is-active', j === i); if (j === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  function trackStage() {
    if (reduced || route !== 'home' || jumpLock) return;
    var r = stage.getBoundingClientRect(), vh = innerHeight; if (r.bottom < 0 || r.top > vh) return;
    var mid = vh * 0.5, best = 0, bd = 1e9; cards.forEach(function (c, i) { var b = c.getBoundingClientRect(), d = Math.abs((b.top + b.height / 2) - mid); if (d < bd) { bd = d; best = i; } });
    setActive(best);
  }
  cards.forEach(function (c, i) {
    c.addEventListener('mouseenter', function () { stage.dataset.hov = 1; }); c.addEventListener('mouseleave', function () { stage.dataset.hov = 0; });
    c.addEventListener('focusin', function () { if (!reduced && active !== i) { jumpLock = false; setActive(i); } stage.dataset.hov = 1; }); c.addEventListener('focusout', function () { stage.dataset.hov = 0; });
  });
  /* A direct jump (Products links, the index): the plate dissolves once to the chosen product, the cards that scroll past stay quiet. */
  function unlockSoon() { clearTimeout(lockT); lockT = setTimeout(function () { jumpLock = false; trackStage(); }, 200); }
  addEventListener('scroll', function () { if (jumpLock) unlockSoon(); }, { passive: true });
  function cardTop(i) { return cards[i].getBoundingClientRect().top + scrollY; }
  function jumpTo(i, instant) {
    if (reduced) { scrollTo({ top: cardTop(i), behavior: 'auto' }); return; }
    jumpLock = true; setActive(i, !!instant); scrollTo({ top: cardTop(i), behavior: instant ? 'auto' : 'smooth' }); unlockSoon();
  }

  /* ---------- hero: choreography, plate dissolve, hand-over ---------- */
  var heroHome = $('#top'), hA = $('.slot[data-slot="hero-a"]'), hB = $('.slot[data-slot="hero-b"]'), cycleT = null, px = 0, tx = 0, raf = 0;
  function startHero(hero) {
    hero.classList.remove('is-in', 'is-lit'); void hero.offsetWidth;
    requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add('is-in'); setTimeout(function () { hero.classList.add('is-lit'); }, 4600); }); });
  }
  function cycleHero() {
    if (reduced || D.hidden || route !== 'home' || heroHome.classList.contains('is-covered') || !hB.classList.contains('is-ready')) return;
    var on = hA.classList.contains('is-on'), from = on ? hA : hB, to = on ? hB : hA;
    to.classList.add('is-on'); from.classList.remove('is-on');
  }
  function startCycle() { stopCycle(); if (reduced) return; cycleT = setInterval(cycleHero, 11000); }
  function stopCycle() { clearInterval(cycleT); cycleT = null; }
  function loop() {
    raf = 0; if (reduced || D.hidden || route !== 'home') return;
    tx += (px - tx) * 0.05; heroHome.style.setProperty('--px', (-tx * 14).toFixed(2) + 'px');
    if (Math.abs(px - tx) > 0.0004) raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf && !reduced) raf = requestAnimationFrame(loop); }
  addEventListener('pointermove', function (e) { if (e.pointerType === 'touch') return; px = e.clientX / innerWidth - 0.5; kick(); }, { passive: true });
  D.addEventListener('visibilitychange', function () { if (!D.hidden) kick(); });

  /* ---------- scroll: header theme, hand-over, stage, pull-quote and band ---------- */
  var hdr = $('#hdr'), pull = $('#pull'), rws = $$('.rw', pull), ticking = false;
  function themeAt(y) {
    var els = $$('[data-theme]').filter(function (e) { return e.offsetParent !== null || e.classList.contains('hero'); }), th = 'dark', i;
    for (i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); if (r.top <= y && r.bottom > y) th = els[i].dataset.theme; }
    return th;
  }
  function onScroll() {
    ticking = false;
    hdr.classList.toggle('is-light', themeAt(hdr.offsetHeight * 0.5) === 'light' || themeAt(hdr.offsetHeight + 30) === 'light'); /* light as soon as a Mist section is within reach of the scrim, so no dark band is ever drawn over it */
    var hero = $('.hero', views[route]);
    if (hero) {
      var hp = reduced ? 0 : clamp(scrollY / hero.offsetHeight, 0, 1);
      hero.style.setProperty('--hp', hp.toFixed(3)); hero.classList.toggle('is-covered', scrollY > hero.offsetHeight * 1.02);
    }
    trackStage();
    if (!reduced && route === 'home') {
      var r = pull.getBoundingClientRect(), vh = innerHeight, p = clamp((vh * 0.88 - r.top) / (r.height + vh * 0.32), 0, 1), n = Math.round(p * rws.length * 1.06);
      rws.forEach(function (w, i) { w.classList.toggle('on', i < n); });
      var band = $('.band .slot__media'); if (band) { var b = $('.band').getBoundingClientRect(), q = clamp((vh - b.top) / (vh + b.height), 0, 1); band.style.transform = 'scale(1.08) translate3d(0,' + ((q - 0.5) * -46) + 'px,0)'; }
    }
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', function () { requestAnimationFrame(onScroll); });

  /* ---------- reveals ---------- */
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.14, rootMargin: '0px 0px -6% 0px' }) : null;
  function observeReveals(scope) { $$('[data-reveal],[data-mask]', scope).forEach(function (e) { if (io && !reduced) io.observe(e); else e.classList.add('in'); }); }

  /* ---------- views ---------- */
  var views = { home: $('#view-home'), accord: $('#view-accord') };
  function show(name) {
    route = name; $$('.view').forEach(function (v) { v.hidden = v.dataset.view !== name; }); D.body.dataset.route = name;
    var hero = $('.hero', views[name]); startHero(hero);
    mountView(name, name === 'home' ? 'hero-a' : 'accord-hero').then(function () { if (name === 'home') mountView('home'); });
    if (name === 'home') { mountView('home').then(function () { }); layoutStage(); }
    observeReveals(views[name]);
    if (name === 'home') { startCycle(); kick(); } else stopCycle();
    onScroll();
  }
  function scrollToId(id, instant) { var el = D.getElementById(id); if (el) scrollTo({ top: el.getBoundingClientRect().top + scrollY, behavior: (reduced || instant) ? 'auto' : 'smooth' }); }

  /* page change: lights down, the product mark travels, lights up. Used for Home <-> Accord. */
  var vt = $('.vt');
  function swap(o) {
    return new Promise(function (done) {
      if (reduced || !vt.animate) { o.doSwitch(); if (o.after) o.after(); done(); return; }
      var fr = o.fromEl && o.fromEl.getBoundingClientRect(), fly = null; busy = true;
      if (fr && fr.width) { fly = o.fromEl.cloneNode(true); fly.className = 'fly'; fly.style.cssText = 'left:' + fr.left + 'px;top:' + fr.top + 'px;width:' + fr.width + 'px;height:' + fr.height + 'px'; D.body.appendChild(fly); }
      vt.classList.add('on');
      var a = vt.animate([{ opacity: 0 }, { opacity: 1 }], { duration: T.reveal, easing: EASE.io, fill: 'forwards' });
      a.onfinish = function () {
        o.doSwitch();
        requestAnimationFrame(function () { requestAnimationFrame(function () {
          var to = o.toEl && o.toEl(), tr = to && to.getBoundingClientRect();
          if (fly && tr && tr.width) fly.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: 'translate(' + (tr.left - fr.left) + 'px,' + (tr.top - fr.top) + 'px) scale(' + (tr.width / fr.width) + ')' }], { duration: T.transition, easing: EASE.io, fill: 'forwards' });
          var b = vt.animate([{ opacity: 1 }, { opacity: 0 }], { duration: T.transition, delay: 120, easing: EASE.soft, fill: 'forwards' });
          b.onfinish = function () { vt.getAnimations().forEach(function (x) { x.cancel(); }); vt.classList.remove('on'); if (fly) fly.remove(); if (o.after) o.after(); busy = false; done(); };
        }); });
      };
    });
  }
  function focusMain() { var m = $('#main'); m.focus({ preventScroll: true }); }
  function enterAccord(initial) {
    var hero = $('.hero', views.accord);
    var fromTile = (route === 'home' && !reduced) ? $('.pcard--accord .pcard__tile') : null;
    if (initial || !fromTile) { show('accord'); scrollTo(0, 0); return; }
    swap({ fromEl: fromTile, doSwitch: function () { hero.classList.add('fly-wait'); show('accord'); scrollTo(0, 0); }, toEl: function () { return $('.eyebrow .pcard__tile', hero); }, after: function () { hero.classList.remove('fly-wait'); focusMain(); } });
  }
  function leaveToHome(p, st, initial) {
    var hero = $('.hero', views.accord), fromTile = (!reduced && !initial) ? $('.eyebrow .pcard__tile', hero) : null;
    var restore = function () {
      show('home');
      if (st) { scrollTo(0, st.y); setActive(st.active == null ? 0 : st.active, true); onScroll(); cards[st.active == null ? 0 : st.active].classList.add('fly-wait'); }
      else applyHome(p, true);
    };
    if (!fromTile) { restore(); if (st) cards.forEach(function (c) { c.classList.remove('fly-wait'); }); return; }
    swap({ fromEl: fromTile, doSwitch: restore, toEl: function () { var c = cards[st && st.active != null ? st.active : 1]; return $('.pcard__tile', c); }, after: function () { cards.forEach(function (c) { c.classList.remove('fly-wait'); }); focusMain(); } });
  }
  function applyHome(p, instant) {
    var m = /^products\/(\w+)$/.exec(p);
    if (m) { var i = KEYS.indexOf(m[1]); if (i >= 0) { instant ? (setActive(i, true), scrollTo({ top: cardTop(i), behavior: 'auto' })) : jumpTo(i); } return; }
    if (p === 'products') scrollToId('products', instant); else if (p === 'company') scrollToId('company', instant); else if (!/[?&]at=/.test(location.search)) scrollTo({ top: 0, behavior: 'auto' });
  }
  function resolve(initial) {
    if (busy) return;
    var p = location.hash.replace(/^#\/?/, ''), st = (!initial && history.state && history.state.restore) || null;
    if (p === 'accord') { if (route !== 'accord') enterAccord(initial); return; }
    if (route === 'accord') { leaveToHome(p, st, initial); return; }
    if (route === null) { show('home'); window.setTimeout(function () { applyHome(p, true); }, 0); return; }
    applyHome(p, false);
  }
  /* internal links: smooth where the target exists, history only where the page really changes */
  D.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#/"]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var h = a.getAttribute('href'), p = h.replace(/^#\/?/, '');
    if (a.hasAttribute('data-go')) { e.preventDefault(); history.replaceState({ restore: { y: scrollY, active: active } }, ''); location.hash = '#/accord'; return; }
    if (route === 'accord') { return; } /* leaving Accord by a link is an ordinary navigation: hashchange handles it */
    e.preventDefault();
    if (a.dataset.jump != null) { var i = +a.dataset.jump; history.replaceState(history.state, '', h); jumpTo(i); }
    else { history.replaceState(history.state, '', h); applyHome(p, false); }
  });
  addEventListener('hashchange', function () { resolve(false); });
  $$('a[href="#"]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); }); });

  /* ---------- reduced motion, live; breakpoint changes ---------- */
  function applyRM() { root.classList.toggle('rm', reduced); if (reduced) { stopCycle(); rws.forEach(function (w) { w.classList.add('on'); }); } else if (route === 'home') startCycle(); layoutStage(); }
  mqRM.addEventListener('change', function () { reduced = mqRM.matches || forceRM; applyRM(); observeReveals(D); onScroll(); });
  var rz; mqM.addEventListener('change', function () { mobile = mqM.matches; clearTimeout(rz); rz = setTimeout(function () { $$('.slot').forEach(function (f) { if (f.classList.contains('is-ready')) mount(f); }); }, 120); });

  /* ---------- go ---------- */
  root.classList.toggle('rm', reduced);
  resolve(true); applyRM(); requestAnimationFrame(function () { hdr.classList.add('in'); });
  window.__b = { stopCycle: stopCycle, cycleHero: cycleHero, setActive: setActive, jumpTo: jumpTo, ready: window.__ready, get route() { return route; }, get busy() { return busy; }, get active() { return active; } };
})();
