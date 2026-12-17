/* Direction C · the environment: one fixed canvas whose colour, light, pattern and connections follow what the visitor is looking at. */
'use strict';
const INK = [11, 22, 40];
const WORLD = PKEYS.map(k => {
  const acc = hx(PAL[k].acc), lift = hx(PAL[k].onMid);
  return { key: k, base: mix(INK, acc, k === 'trade' ? .34 : .4), glow: mix(lift, [255, 255, 255], .1), hi: hx(PAL[k].hi) };
});
function hash(n) { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); }

const ENV = {
  cv: null, ctx: null, W: 0, H: 0, dpr: 1,
  w: [0, 0, 0, 0, 0], target: [0, 0, 0, 0, 0], ax: 0, ay: 0, tax: 0, tay: 0, pxm: 0, pym: 0, scroll: 0, route: 'home',
  anchors: [], links: [], heroFade: 1, rm: false,
  resize(maxDpr) {
    const w = innerWidth, h = innerHeight, d = Math.min(devicePixelRatio || 1, maxDpr);
    if (w === this.W && h === this.H && d === this.dpr) return;
    this.W = w; this.H = h; this.dpr = d; this.cv.width = Math.round(w * d); this.cv.height = Math.round(h * d);
  },
  step(dt) {
    const k = this.rm ? 1 : 1 - Math.exp(-dt * 4.2), ka = this.rm ? 1 : 1 - Math.exp(-dt * 5);
    for (let i = 0; i < 5; i++) this.w[i] += (this.target[i] - this.w[i]) * k;
    this.ax += (this.tax - this.ax) * ka; this.ay += (this.tay - this.ay) * ka;
  },
  colors() {
    const hero = 1 - this.w.reduce((a, b) => a + b, 0);
    let base = INK.map(v => v * Math.max(0, hero)), glow = [0, 0, 0], hi = [0, 0, 0];
    const heroGlow = [190, 46, 75], heroHi = [220, 228, 240];
    glow = glow.map((v, i) => v + heroGlow[i] * Math.max(0, hero)); hi = hi.map((v, i) => v + heroHi[i] * Math.max(0, hero));
    WORLD.forEach((wd, i) => { const w = this.w[i]; base = base.map((v, j) => v + wd.base[j] * w); glow = glow.map((v, j) => v + wd.glow[j] * w); hi = hi.map((v, j) => v + wd.hi[j] * w); });
    return { base, glow, hi, hero: Math.max(0, hero) };
  },
  draw(time) {
    const { ctx, W, H } = this; if (!W) return;
    ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    const C = this.colors(), sc = this.scroll, rm = this.rm, t = rm ? 0 : time;
    ctx.fillStyle = rgb(C.base); ctx.fillRect(0, 0, W, H);
    /* pools of light follow the anchor (the object being looked at) */
    const px = (this.pxm - .5) * 26, py = (this.pym - .5) * 18;
    const ax = this.ax + (rm ? 0 : px), ay = this.ay + (rm ? 0 : py), R = Math.max(W, H) * (W < 700 ? .85 : .62);
    let g = ctx.createRadialGradient(ax, ay, 0, ax, ay, R);
    g.addColorStop(0, rgb(C.glow, .34)); g.addColorStop(.45, rgb(C.glow, .11)); g.addColorStop(1, rgb(C.glow, 0));
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    /* two light sheets at the angle of the open A's legs */
    const slope = Math.tan(21 * Math.PI / 180), band = (x0, wd, a, edge) => {
      const dx = H * slope, sh = rm ? 0 : (sc * .05 + px * .6);
      ctx.beginPath(); ctx.moveTo(x0 + sh, 0); ctx.lineTo(x0 + wd + sh, 0); ctx.lineTo(x0 + wd - dx + sh, H); ctx.lineTo(x0 - dx + sh, H); ctx.closePath();
      const gg = ctx.createLinearGradient(0, 0, 0, H); gg.addColorStop(0, rgb(C.hi, a)); gg.addColorStop(1, rgb(C.hi, 0)); ctx.fillStyle = gg; ctx.fill();
      if (edge) { ctx.beginPath(); ctx.moveTo(x0 + sh, 0); ctx.lineTo(x0 - dx + sh, H); ctx.lineWidth = 1; ctx.strokeStyle = rgb(C.hi, edge); ctx.stroke(); }
    };
    band(W * .68, W * .2, .05, .1); band(W * .94, W * .035, .06, .12);
    /* the patterns of each world, weighted */
    ctx.lineWidth = 1;
    const sy = rm ? 0 : sc * .12;
    for (let i = 0; i < 5; i++) {
      const w = this.w[i]; if (w < .01) continue; const col = WORLD[i].hi;
      const A = a => rgb(col, a * w);
      if (i === 0) { // organisation: rings and spokes around the anchor
        for (let r = 70; r < Math.max(W, H) * 1.1; r += 74) { ctx.beginPath(); ctx.arc(ax, ay, r, 0, TAU); ctx.strokeStyle = A(.085 * Math.max(.25, 1 - r / (Math.max(W, H) * 1.1))); ctx.stroke(); }
        for (let s = 0; s < 14; s++) { const a = s / 14 * TAU + t * .01; ctx.beginPath(); ctx.moveTo(ax + Math.cos(a) * 70, ay + Math.sin(a) * 70); ctx.lineTo(ax + Math.cos(a) * W, ay + Math.sin(a) * W); ctx.strokeStyle = A(.04); ctx.stroke(); }
        for (let s = 0; s < 9; s++) { const r = 70 + 74 * (1 + s % 4), a = s * 2.4 + t * .05 * (s % 2 ? 1 : -1); ctx.beginPath(); ctx.arc(ax + Math.cos(a) * r, ay + Math.sin(a) * r, 3, 0, TAU); ctx.fillStyle = A(.26); ctx.fill(); }
      } else if (i === 1) { // accumulation: strata and stacked plates
        for (let y = -sy % 46; y < H; y += 46) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.strokeStyle = A(.05); ctx.stroke(); }
        for (let s = 0; s < 22; s++) { const y = ((s * 97 - sy * 1.6) % (H + 100) + H + 100) % (H + 100) - 20, x = hash(s) * W, l = 60 + hash(s + 9) * 180; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + l, y); ctx.strokeStyle = A(.16); ctx.stroke(); }
        for (let s = 0; s < 6; s++) { const cy = ay + 150 + s * 34, hw = 260 - s * 8, hh = hw * .3; ctx.beginPath(); ctx.moveTo(ax, cy - hh); ctx.lineTo(ax + hw, cy); ctx.lineTo(ax, cy + hh); ctx.lineTo(ax - hw, cy); ctx.closePath(); ctx.strokeStyle = A(.07 - s * .008); ctx.stroke(); }
      } else if (i === 2) { // flowing routes
        for (let s = 0; s < 8; s++) {
          const y0 = H * (s + .5) / 8 - sy * .5, ph = s * .9 + t * .12; ctx.beginPath(); ctx.moveTo(-40, y0);
          ctx.bezierCurveTo(W * .3, y0 + Math.sin(ph) * 70, W * .6, y0 - Math.cos(ph * .8) * 90, W + 40, y0 + Math.sin(ph + 1) * 50); ctx.strokeStyle = A(.085); ctx.stroke();
        }
      } else if (i === 3) { // precision grid and a stepping highlight
        const p = 72, ox = (-sy * .3) % p, oy = (-sy) % p;
        for (let x = ox; x < W; x += p) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.strokeStyle = A(.05); ctx.stroke(); }
        for (let y = oy; y < H; y += p) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.strokeStyle = A(.05); ctx.stroke(); }
        for (let s = 0; s < 7; s++) { const x = Math.floor(hash(s + 3) * W / p) * p + ox, y = Math.floor(hash(s + 17) * H / p) * p + oy; ctx.strokeStyle = A(.17); ctx.strokeRect(x + .5, y + .5, p, p); }
        const st = Math.floor(t * .7), mx = (Math.floor(hash(st) * W / p)) * p + ox, my = (Math.floor(hash(st + 40) * H / p)) * p + oy; ctx.fillStyle = A(.07); ctx.fillRect(mx, my, p, p);
      } else { // interlock: bonded courses and joints
        const bh = 62, bw = 170;
        for (let row = 0, y = -sy % bh - bh; y < H; row++, y += bh) {
          ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.strokeStyle = A(.05); ctx.stroke();
          for (let x = (row % 2 ? bw / 2 : 0) - bw; x < W; x += bw) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + bh); ctx.stroke(); }
        }
        for (let s = 0; s < 6; s++) { const x = hash(s + 5) * W, y = hash(s + 25) * H, l = 26; ctx.beginPath(); ctx.moveTo(x + l, y); ctx.lineTo(x, y); ctx.lineTo(x, y + l); ctx.strokeStyle = A(.2); ctx.stroke(); }
      }
    }
    /* hero (Midnight): a dot lattice and one crimson hairline at the open A's angle */
    if (C.hero > .01) {
      ctx.fillStyle = rgb([255, 255, 255], .075 * C.hero);
      const p = 46, ox = (rm ? 0 : -sc * .06) % p;
      for (let x = ox; x < W; x += p) for (let y = (rm ? 0 : -sc * .12) % p; y < H; y += p) ctx.fillRect(x, y, 1.4, 1.4);
      const dx = H * slope, x0 = W * (W < 900 ? 1.18 : .64) + (rm ? 0 : px * .8), prog = rm ? 1 : clamp(((this.since ?? 99) - .5) * .7, 0, 1), e = ease(prog);
      ctx.beginPath(); ctx.moveTo(x0 + dx * (1 - e) * .0, 0); ctx.lineTo(x0 - dx * e, H * e); ctx.strokeStyle = rgb([190, 46, 75], .55 * C.hero); ctx.lineWidth = 1.2; ctx.stroke(); ctx.lineWidth = 1;
    }
    /* connections between the five products: formed as each is reached, bending toward the pointer */
    if (this.links.length) {
      const hi = C.hi, mobile = W < 900;
      for (const L of this.links) {
        const p = L.p; if (p <= .001) continue;
        const a = L.a, b = L.b; let c1, c2;
        if (mobile) { c1 = [a[0], a[1] + (b[1] - a[1]) * .35]; c2 = [b[0], b[1] - (b[1] - a[1]) * .35]; }
        else { const sw = (L.i % 2 ? -1 : 1) * 70, pull = clamp((this.pxm * W - (a[0] + b[0]) / 2) * .08, -60, 60); c1 = [a[0] + sw + pull, a[1] + (b[1] - a[1]) * .3]; c2 = [b[0] - sw + pull, b[1] - (b[1] - a[1]) * .3]; }
        const N = 40, pts = []; for (let s = 0; s <= N; s++) { const u = s / N, v = 1 - u; pts.push([v * v * v * a[0] + 3 * v * v * u * c1[0] + 3 * v * u * u * c2[0] + u * u * u * b[0], v * v * v * a[1] + 3 * v * v * u * c1[1] + 3 * v * u * u * c2[1] + u * u * u * b[1]]); }
        const upto = Math.max(1, Math.floor(N * p)); ctx.beginPath(); pts.slice(0, upto + 1).forEach((q, s) => s ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]));
        ctx.lineWidth = 6; ctx.strokeStyle = rgb(hi, .035); ctx.stroke(); ctx.lineWidth = 1; ctx.strokeStyle = rgb(hi, .42); ctx.stroke();
        if (p > .98 && !rm) { const u = ((t * .1 + L.i * .27) % 1), k = Math.floor(u * N), q = pts[k]; const gr = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], 14); gr.addColorStop(0, rgb(hi, .9)); gr.addColorStop(1, rgb(hi, 0)); ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(q[0], q[1], 14, 0, TAU); ctx.fill(); }
        for (const e of [a, b]) { if (mobile) { ctx.beginPath(); ctx.arc(e[0], e[1], 3.5, 0, TAU); ctx.fillStyle = rgb(hi, .9); ctx.fill(); ctx.beginPath(); ctx.arc(e[0], e[1], 9, 0, TAU); ctx.strokeStyle = rgb(hi, .3); ctx.stroke(); } }
      }
    }
    /* vignette for depth */
    g = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * .35, W / 2, H / 2, Math.max(W, H) * .85);
    g.addColorStop(0, 'rgba(5,10,20,0)'); g.addColorStop(1, 'rgba(5,10,20,.34)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }
};
