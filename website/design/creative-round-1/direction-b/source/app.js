/* Cardinal · Direction B · motion and interaction layer.
   Rules it follows: fast first paint, work only when visible, pause when the tab is hidden, no scroll-jacking,
   and a composed static alternative when the visitor prefers reduced motion. */
(function () {
  'use strict';
  var D = document, root = D.documentElement, Img = window.__Img;
  var SLOTS = JSON.parse(D.getElementById('slots').textContent);
  var mqRM = matchMedia('(prefers-reduced-motion: reduce)'), mqM = matchMedia('(max-width: 760px)');
  var $ = function (s, r) { return (r || D).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
  var reduced = mqRM.matches, mobile = mqM.matches, route = 'home', overrides = {};
  var forceRM = /[?&]motion=reduce/.test(location.search); if (forceRM) reduced = true;
  var forceTop = /[?&]at=/.test(location.search);

  /* ---------- grain tile (generated once, no network) ---------- */
  (function () {
    var c = D.createElement('canvas'); c.width = c.height = 160; var x = c.getContext('2d'), im = x.createImageData(160, 160), i, v;
    for (i = 0; i < im.data.length; i += 4) { v = Math.random() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = Math.random() * 255; }
    x.putImageData(im, 0, 0); $('.grain').style.backgroundImage = 'url(' + c.toDataURL('image/png') + ')';
  })();

  /* ---------- image slots: render, cache, mount, swap ---------- */
  var cache = {}, queue = [], busy = false, mounted = {};
  function dims() { return mobile ? [900, 1125] : [1600, 1000]; }
  function ensure(id) {
    var S = SLOTS[id], key = (S.same || id) + (mobile ? '|m' : '|d');
    if (cache[key]) return cache[key];
    cache[key] = new Promise(function (res) {
      queue.push(function () { var d = dims(), SS = SLOTS[S.same || id], r = Img.render(SS.scene, d[0], d[1], Object.assign({}, SS.o)); res(r); });
      pump();
    });
    return cache[key];
  }
  function pump() {
    if (busy || !queue.length) return; busy = true;
    var run = function () { var job = queue.shift(); try { job(); } catch (e) { console.error(e); } busy = false; if (queue.length) pump(); };
    if ('requestIdleCallback' in window) requestIdleCallback(run, { timeout: 400 }); else setTimeout(run, 30);
  }
  function copyCanvas(src, cls) { var c = D.createElement('canvas'); c.width = src.width; c.height = src.height; c.getContext('2d').drawImage(src, 0, 0); if (cls) c.className = cls; return c; }
  function focal(fig) { var S = SLOTS[fig.dataset.slot], f = mobile ? S.fm : S.fd, m = $('.slot__media', fig); m.style.setProperty('--fx', f[0] * 100 + '%'); m.style.setProperty('--fy', f[1] * 100 + '%'); }
  function mount(fig) {
    var id = fig.dataset.slot, media = $('.slot__media', fig); focal(fig);
    if (overrides[id]) { var o = overrides[id], u = mobile ? (o.mobile || o.desktop) : (o.desktop || o.mobile), im = new Image(); im.alt = ''; im.onload = function () { media.textContent = ''; media.appendChild(im); fig.classList.add('is-ready'); fig.dispatchEvent(new CustomEvent('slotready')); }; im.src = u; return Promise.resolve(); }
    return ensure(id).then(function (r) {
      media.textContent = ''; r.layers.forEach(function (l) { media.appendChild(copyCanvas(l, 'layer')); }); if (r.glow) media.appendChild(copyCanvas(r.glow, 'layer glow'));
      fig.classList.add('is-ready'); fig.dispatchEvent(new CustomEvent('slotready'));
    });
  }
  function mountAll(sel) { return Promise.all($$(sel || '.slot').map(mount)); }
  /* Swap a procedural plate for a real photograph without touching layout or motion */
  window.CardinalSlots = {
    data: SLOTS,
    set: function (id, urls) { overrides[id] = urls; $$('.slot[data-slot="' + id + '"]').forEach(function (f) { mount(f); }); },
    reset: function (id) { delete overrides[id]; $$('.slot[data-slot="' + id + '"]').forEach(function (f) { mount(f); }); }
  };
  var sections = { home: ['hero-a', 'hero-b', 'people', 'accord', 'connect', 'trade', 'procurement', 'about'], accord: ['accord-hero', 'accord-branch'] };
  function mountOrder(view) {
    var ids = sections[view], first = ids[0], rest = ids.slice(1);
    return mount($('.slot[data-slot="' + first + '"]')).then(function () { rest.forEach(function (id) { $$('.slot[data-slot="' + id + '"]').forEach(function (f) { if (!f.classList.contains('is-ready')) mount(f); }); }); });
  }

  /* ---------- layout mode for the product stage ---------- */
  var stage = $('#stage'), cards = $$('.pcard'), plates = $('.stage__plates'), figs = {};
  $$('.slot--stage').forEach(function (f) { figs[f.dataset.slot] = f; });
  function layoutStage() {
    var inline = reduced;
    cards.forEach(function (c) { var f = figs[c.dataset.key]; if (inline) c.insertBefore(f, c.firstChild); else plates.insertBefore(f, plates.firstChild); });
    $$('.slot--stage').forEach(function (f) { f.classList.toggle('is-active', false); f.classList.remove('is-leaving'); });
    if (!inline) setActive(active == null ? 0 : active, true);
  }
  var active = null, lastScroll = 0;
  var ACC = { people: ['#0B7285', '#3C8E9D'], accord: ['#8E2B70', '#B26F9E'], connect: ['#4F3FC9', '#8075D8'], trade: ['#8B6A00', '#C9A227'], procurement: ['#3C7A2A', '#6FA85E'] };
  function setActive(i, quiet) {
    if (i === active && !quiet) return;
    var prev = active, keys = Object.keys(figs), nf = figs[keys[i]], pf = prev == null ? null : figs[keys[prev]];
    stage.dataset.dir = (prev != null && i < prev) ? 'up' : 'down';
    keys.forEach(function (k) { var f = figs[k]; f.classList.remove('is-leaving'); if (f !== nf) f.classList.remove('is-active'); });
    if (pf && pf !== nf && !quiet) { pf.classList.add('is-leaving'); setTimeout(function () { pf.classList.remove('is-leaving'); }, 1500); }
    nf.classList.add('is-active'); active = i; stage.dataset.active = i;
    var k = keys[i]; stage.style.setProperty('--acc', ACC[k][0]); stage.style.setProperty('--acc-l', ACC[k][1]);
    cards.forEach(function (c, j) { c.classList.toggle('is-on', j === i); });
    if (!quiet && !reduced) { var lk = $('.stage__leak'); lk.classList.remove('flash'); void lk.offsetWidth; lk.classList.add('flash'); }
  }
  function trackStage() {
    if (reduced || route !== 'home') return;
    var r = stage.getBoundingClientRect(), vh = innerHeight; if (r.bottom < 0 || r.top > vh) return;
    var mid = vh * 0.5, best = 0, bd = 1e9; cards.forEach(function (c, i) { var b = c.getBoundingClientRect(), d = Math.abs((b.top + b.height / 2) - mid); if (d < bd) { bd = d; best = i; } });
    setActive(best);
  }
  cards.forEach(function (c, i) { c.addEventListener('mouseenter', function () { stage.dataset.hov = 1; }); c.addEventListener('mouseleave', function () { stage.dataset.hov = 0; }); });
  $$('.tile').forEach(function (t) { t.addEventListener('click', function (e) { e.preventDefault(); var c = cards[+t.dataset.jump]; var y = c.getBoundingClientRect().top + scrollY - (reduced ? 0 : 0); scrollTo({ top: y, behavior: reduced ? 'auto' : 'smooth' }); }); });

  /* ---------- hero: title choreography, plate cycle, parallax ---------- */
  var heroHome = $('#top'), hA = $('.slot[data-slot="hero-a"]'), hB = $('.slot[data-slot="hero-b"]'), cycleT = null, heroVis = true, px = 0, py = 0, tx = 0, ty = 0, raf = 0;
  function cycleHero() {
    if (reduced || D.hidden || !heroVis || route !== 'home') return;
    var on = hA.classList.contains('is-on'), from = on ? hA : hB, to = on ? hB : hA; if (!to.classList.contains('is-ready')) return;
    var lk = $('.hero__leak', heroHome); lk.classList.remove('flash'); void lk.offsetWidth; lk.classList.add('flash');
    to.classList.add('is-on'); from.classList.remove('is-on');
  }
  function startCycle() { stopCycle(); if (reduced) return; cycleT = setInterval(cycleHero, 9500); }
  function stopCycle() { clearInterval(cycleT); cycleT = null; }
  function loop() {
    raf = 0; if (reduced || !heroVis || D.hidden || route !== 'home') return;
    var t = performance.now() / 1000; tx += (px - tx) * 0.05; ty += (py - ty) * 0.05;
    var drift = Math.sin(t * 0.18) * 7, sy = Math.min(scrollY, innerHeight) / innerHeight;
    var layers = $$('.slot[data-slot="hero-a"] .layer');
    layers.forEach(function (l, i) { var k = [0.25, 0.6, 1.1, 0.6][i] || 0.6; l.style.transform = 'translate3d(' + (-tx * 18 * k + drift * k) + 'px,' + (-ty * 8 * k + sy * 60 * k) + 'px,0) scale(1.02)'; });
    var b = $('.slot[data-slot="hero-b"] .slot__media'); if (b) b.style.setProperty('--py', (sy * 40) + 'px');
    raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf && !reduced) raf = requestAnimationFrame(loop); }
  addEventListener('pointermove', function (e) { if (e.pointerType === 'touch') return; px = e.clientX / innerWidth - 0.5; py = e.clientY / innerHeight - 0.5; kick(); }, { passive: true });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { heroVis = es[0].isIntersecting; if (heroVis) { hA.classList.add('parallax'); kick(); } }, { threshold: 0.05 }).observe(heroHome);
  }
  D.addEventListener('visibilitychange', function () { if (!D.hidden) kick(); });

  /* ---------- scroll: header theme, stage, pull-quote reveal ---------- */
  var hdr = $('#hdr'), pull = $('#pull'), rws = $$('.rw', pull), ticking = false;
  function themeAt(y) {
    var els = $$('[data-theme]').filter(function (e) { return e.offsetParent !== null || e.id === 'contact'; }), th = 'dark', i;
    for (i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); if (r.top <= y && r.bottom > y) th = els[i].dataset.theme; }
    return th;
  }
  function onScroll() {
    ticking = false; hdr.classList.toggle('is-light', themeAt(hdr.offsetHeight * 0.5) === 'light' || themeAt(hdr.offsetHeight + 30) === 'light'); /* light as soon as a Mist section is within reach of the scrim, so no dark band is ever drawn over it */
    trackStage();
    if (!reduced && route === 'home') {
      var r = pull.getBoundingClientRect(), vh = innerHeight, p = clamp((vh * 0.88 - r.top) / (r.height + vh * 0.32), 0, 1), n = Math.round(p * rws.length * 1.06);
      rws.forEach(function (w, i) { w.classList.toggle('on', i < n); });
      var band = $('.band .slot__media'); if (band) { var b = $('.band').getBoundingClientRect(), q = clamp((vh - b.top) / (vh + b.height), 0, 1); band.style.transform = 'scale(1.08) translate3d(0,' + ((q - 0.5) * -46) + 'px,0)'; }
    }
  }
  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', function () { requestAnimationFrame(onScroll); });

  /* ---------- reveals ---------- */
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.14, rootMargin: '0px 0px -6% 0px' }) : null;
  function observeReveals(scope) { $$('[data-reveal],[data-mask]', scope).forEach(function (e) { if (io && !reduced) io.observe(e); else e.classList.add('in'); }); }

  /* ---------- routing and the home → Accord transition ---------- */
  var views = { home: $('#view-home'), accord: $('#view-accord') }, jump = { products: 'products', company: 'company', contact: 'contact' };
  function show(name) {
    route = name; $$('.view').forEach(function (v) { v.hidden = v.dataset.view !== name; }); D.body.dataset.route = name;
    var hero = $('.hero', views[name]); hero.classList.remove('is-in'); void hero.offsetWidth; requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add('is-in'); }); });
    mountOrder(name).then(function () { if (name === 'home') { layoutStage(); } onScroll(); });
    observeReveals(views[name]); if (name === 'home') { startCycle(); kick(); } else stopCycle();
  }
  function resolve() {
    var h = location.hash.replace(/^#\/?/, '');
    if (h === 'accord') { if (route !== 'accord') { show('accord'); scrollTo(0, 0); } return; }
    if (h === '' || jump[h]) { if (route !== 'home') show('home'); var id = jump[h]; if (id) { var el = D.getElementById(id); if (el) setTimeout(function () { scrollTo({ top: el.getBoundingClientRect().top + scrollY - (id === 'stage' ? 0 : 0), behavior: reduced ? 'auto' : 'smooth' }); }, route === 'home' ? 0 : 60); } else if (!forceTop) scrollTo(0, 0); }
  }
  function go(name) {
    if (reduced) { location.hash = '#/' + name; return; }
    var vt = $('.vt'); vt.style.clipPath = ''; vt.classList.add('on');
    var feather = !!(window.CSS && CSS.supports && CSS.supports('mask-image', 'radial-gradient(circle,#000,transparent)')), a;
    if (feather) { vt.classList.add('feather'); a = vt.animate([{ '--vr': '0%' }, { '--vr': '190%' }], { duration: 820, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' }); }
    else a = vt.animate([{ clipPath: 'circle(0% at 50% 62%)' }, { clipPath: 'circle(150% at 50% 62%)' }], { duration: 760, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' });
    $('.stage__plates').animate([{ transform: 'scale(1)' }, { transform: 'scale(1.07)' }], { duration: 760, easing: 'ease-in', fill: 'forwards' });
    a.onfinish = function () {
      location.hash = '#/' + name; scrollTo(0, 0);
      setTimeout(function () { var b = vt.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 1000, easing: 'ease-out', fill: 'forwards' }); b.onfinish = function () { vt.classList.remove('on'); vt.getAnimations().forEach(function (x) { x.cancel(); }); $('.stage__plates').getAnimations().forEach(function (x) { x.cancel(); }); }; }, 140);
    };
  }
  D.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-go]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); go(a.dataset.go);
  });
  addEventListener('hashchange', resolve);
  $$('a[href="#"]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); }); });

  /* ---------- reduced motion, live ---------- */
  function applyRM() { root.classList.toggle('rm', reduced); if (reduced) { stopCycle(); rws.forEach(function (w) { w.classList.add('on'); }); } else if (route === 'home') startCycle(); layoutStage(); }
  mqRM.addEventListener('change', function () { reduced = mqRM.matches || forceRM; applyRM(); observeReveals(D); });
  var rz; mqM.addEventListener('change', function () { mobile = mqM.matches; cache = {}; clearTimeout(rz); rz = setTimeout(function () { $$('.slot').forEach(function (f) { f.classList.remove('is-ready'); }); mountOrder(route); }, 120); });

  /* ---------- go ---------- */
  root.classList.toggle('rm', reduced);
  show('home'); applyRM(); resolve();
  window.__b = { stopCycle: stopCycle, show: show, go: go, cycleHero: cycleHero, setActive: setActive, ensureAll: function () { return mountAll(); }, ready: function () { return mountOrder('home'); }, get route() { return route; } };
})();
