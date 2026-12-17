/* Direction C · dimensional illustration engine.
   A tiny software 3D renderer on Canvas2D: extruded prisms, perspective camera, per-face lighting,
   soft projected shadows, hairline edges. No libraries, no WebGL, so it works everywhere. */
'use strict';
const TAU = Math.PI * 2;
const hx = h => { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; };
const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const rgb = (c, a) => (a == null || a >= 1) ? `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})` : `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a.toFixed(3)})`;
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const cen = (b, t) => { const all = b.concat(t); return [0, 1, 2].map(k => all.reduce((s, p) => s + p[k], 0) / all.length); };

/* ---------- geometry ---------- */
function mk(b, e, col, o) {
  const t = b.map(p => [p[0] + e[0], p[1] + e[1], p[2] + e[2]]);
  return { b, t, c: cen(b, t), col: typeof col === 'string' ? hx(col) : col, o: o || {}, off: [0, 0, 0], sc: 1, ry: 0 };
}
const prismXZ = (poly, y0, y1, col, o) => mk(poly.map(p => [p[0], y0, p[1]]), [0, y1 - y0, 0], col, o);
const prismXY = (poly, z0, z1, col, o) => mk(poly.map(p => [p[0], p[1], z0]), [0, 0, z1 - z0], col, o);
const box = (x, y, z, w, h, d, col, o) => prismXZ([[x - w / 2, z - d / 2], [x + w / 2, z - d / 2], [x + w / 2, z + d / 2], [x - w / 2, z + d / 2]], y, y + h, col, o);
const hexp = (x, y, z, r, h, col, o) => prismXZ([0, 1, 2, 3, 4, 5].map(i => [x + r * Math.cos(i * Math.PI / 3), z + r * Math.sin(i * Math.PI / 3)]), y, y + h, col, o);
function seg(x0, z0, x1, z1, w, y, h, col, o) {
  const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz), nx = -dz / L * w / 2, nz = dx / L * w / 2;
  return prismXZ([[x0 + nx, z0 + nz], [x1 + nx, z1 + nz], [x1 - nx, z1 - nz], [x0 - nx, z0 - nz]], y, y + h, col, o);
}
function xf(list, T) {
  const { s = 1, x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0 } = T;
  const cy = Math.cos(ry), sy = Math.sin(ry), cx = Math.cos(rx), sx = Math.sin(rx), cz = Math.cos(rz), sz = Math.sin(rz);
  const f = p => {
    let X = p[0] * s, Y = p[1] * s, Z = p[2] * s, a, b, c;
    a = X * cz - Y * sz; b = X * sz + Y * cz; X = a; Y = b;
    b = Y * cx - Z * sx; c = Y * sx + Z * cx; Y = b; Z = c;
    a = X * cy + Z * sy; c = -X * sy + Z * cy; X = a; Z = c;
    return [X + x, Y + y, Z + z];
  };
  return list.map(q => { const b = q.b.map(f), t = q.t.map(f); return { ...q, b, t, c: cen(b, t), off: [0, 0, 0], sc: q.sc * s, ry: q.ry + ry }; });
}
/* offset a (possibly placed) prism in its own local frame */
function setOff(p, dx, dy, dz) {
  const c = Math.cos(p.ry), s = Math.sin(p.ry), x = dx * p.sc, z = dz * p.sc;
  p.off = [x * c + z * s, dy * p.sc, -x * s + z * c];
}
function hull(pts) { // monotone chain on [x,z]
  pts = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lo = []; for (const p of pts) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
  const up = []; for (let i = pts.length - 1; i >= 0; i--) { const p = pts[i]; while (up.length >= 2 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); }
  lo.pop(); up.pop(); return lo.concat(up);
}

/* ---------- renderer ---------- */
const LIGHT = (() => { const l = [-.5, .72, .48], n = Math.hypot(...l); return l.map(v => v / n); })();
const LG = [-.42, .86, .3]; // ground-shadow direction (world)

class Scene {
  constructor(cv, def) {
    this.cv = cv; this.ctx = cv.getContext('2d'); this.def = def; this.built = def.build();
    this.prisms = this.built.prisms; this.lines = this.built.lines || []; this.dots = this.built.dots || [];
    this.yaw = def.yaw ?? -.55; this.pitch = (def.pitch ?? 30) * Math.PI / 180; this.fit = this.built.fit || 4; this.vis = false;
    this.light = !!def.light; this.px = 0; this.py = 0; this.tilt = 0; this.W = 0; this.H = 0; this.dpr = 1;
  }
  resize(maxDpr) {
    const r = this.cv.getBoundingClientRect(); const w = Math.round(r.width), h = Math.round(r.height);
    if (!w || !h) return false;
    const d = Math.min(window.devicePixelRatio || 1, maxDpr);
    if (w === this.W && h === this.H && d === this.dpr) return true;
    this.W = w; this.H = h; this.dpr = d; this.cv.width = Math.round(w * d); this.cv.height = Math.round(h * d); return true;
  }
  draw(time) {
    if (!this.W) return;
    const { ctx, W, H, def } = this, light = this.light;
    ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    if (def.anim) def.anim(this, time);
    const yaw = this.yaw + this.px * (def.pointer ?? .32) + this.tilt, pitch = this.pitch;
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    const Dd = this.fit * 4.2, k = Math.min(W, H) * .5 * (def.fill ?? .9) / this.fit * ((Dd - 0) / Dd);
    const ox = W / 2 + (def.ox || 0) * W, oy = H / 2 + (def.oy || 0) * H;
    const rot = p => { // world -> view
      const a = p[0] * cy + p[2] * sy, c = -p[0] * sy + p[2] * cy;
      return [a, p[1] * cp - c * sp, p[1] * sp + c * cp];
    };
    const sc = v => { const s = Dd / (Dd - v[2]); return [ox + v[0] * s * k, oy - v[1] * s * k + (def.dy || 0) * H, s]; };
    const proj = p => sc(rot(p));
    const ink = light ? [11, 22, 40] : [0, 0, 0];
    /* ground ring */
    if (this.built.ring) {
      const R = this.built.ring, N = 72; ctx.beginPath();
      for (let i = 0; i <= N; i++) { const a = i / N * TAU, q = proj([Math.cos(a) * R, 0, Math.sin(a) * R]); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }
      ctx.closePath(); ctx.fillStyle = light ? 'rgba(11,22,40,.035)' : 'rgba(255,255,255,.028)'; ctx.fill();
      ctx.lineWidth = 1; ctx.strokeStyle = light ? 'rgba(11,22,40,.16)' : 'rgba(255,255,255,.16)'; ctx.stroke();
      if (this.built.ring2) { const R2 = this.built.ring2; ctx.beginPath(); for (let i = 0; i <= N; i++) { const a = i / N * TAU, q = proj([Math.cos(a) * R2, 0, Math.sin(a) * R2]); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } ctx.setLineDash([2, 6]); ctx.strokeStyle = light ? 'rgba(11,22,40,.2)' : 'rgba(255,255,255,.2)'; ctx.stroke(); ctx.setLineDash([]); }
    }
    /* shadows (one path, consistent winding, soft by stacked strokes) */
    const sk = 1.1; ctx.beginPath();
    if (!def.noShadow)
    for (const p of this.prisms) {
      if (p.o.noshadow) continue;
      const pts = [];
      for (const q of p.b.concat(p.t)) { const y = q[1] + p.off[1], x = q[0] + p.off[0], z = q[2] + p.off[2]; pts.push([x - LG[0] / LG[1] * y * sk, z - LG[2] / LG[1] * y * sk]); }
      const h = hull(pts); if (h.length < 3) continue;
      const sp2 = h.map(q => proj([q[0], 0, q[1]])); let area = 0;
      for (let i = 0; i < sp2.length; i++) { const a = sp2[i], b = sp2[(i + 1) % sp2.length]; area += a[0] * b[1] - b[0] * a[1]; }
      if (area < 0) sp2.reverse();
      sp2.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath();
    }
    ctx.lineJoin = 'round';
    for (const [w, a] of [[26, .035], [14, .05], [6, .06]]) { ctx.lineWidth = w; ctx.strokeStyle = rgb(ink, a * (light ? .9 : 1.5)); ctx.stroke(); }
    ctx.fillStyle = rgb(ink, light ? .2 : .38); ctx.fill(); ctx.lineJoin = 'miter';
    /* lines + travelling light */
    for (const L of this.lines) {
      const a = proj(L.a), b = proj(L.b); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]);
      ctx.lineWidth = L.w || 1; ctx.strokeStyle = rgb(L.col || (light ? [11, 22, 40] : [255, 255, 255]), L.al ?? .3);
      if (L.dash) ctx.setLineDash(L.dash); ctx.stroke(); ctx.setLineDash([]);
    }
    for (const d of this.dots) {
      const path = d.path, n = path.length - 1; let L = 0; const ls = [];
      for (let i = 0; i < n; i++) { const l = Math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1], path[i + 1][2] - path[i][2]); ls.push(l); L += l; }
      let t = d.static != null ? d.static : ((time * (d.speed || .1) + (d.phase || 0)) % 1);
      let dist = t * L, i = 0; while (i < n - 1 && dist > ls[i]) { dist -= ls[i]; i++; }
      const f = clamp(dist / ls[i], 0, 1), a = path[i], b = path[i + 1], pp = [lerp(a[0], b[0], f), lerp(a[1], b[1], f), lerp(a[2], b[2], f)];
      const q = proj(pp), r = (d.size || 5) * q[2] * Math.min(W, H) / 560, fade = Math.sin(Math.PI * t);
      const g = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], r * 4);
      g.addColorStop(0, rgb(d.col, .95 * fade)); g.addColorStop(.25, rgb(d.col, .35 * fade)); g.addColorStop(1, rgb(d.col, 0));
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(q[0], q[1], r * 4, 0, TAU); ctx.fill();
      ctx.fillStyle = rgb([255, 255, 255], .95 * fade); ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(1, r * .55), 0, TAU); ctx.fill();
    }
    /* prisms, far to near */
    const order = this.prisms.map(p => { const c = [p.c[0] + p.off[0], p.c[1] + p.off[1], p.c[2] + p.off[2]]; return { p, z: p.o.ground ? -1e9 : rot(c)[2] }; }).sort((a, b) => a.z - b.z);
    const edge = light ? 'rgba(11,22,40,.34)' : 'rgba(255,255,255,.26)', rim = light ? 'rgba(11,22,40,.5)' : 'rgba(255,255,255,.5)';
    ctx.lineWidth = .8; ctx.lineJoin = 'round';
    for (const { p } of order) {
      const o = p.off, n = p.b.length, B = p.b.map(q => [q[0] + o[0], q[1] + o[1], q[2] + o[2]]), T = p.t.map(q => [q[0] + o[0], q[1] + o[1], q[2] + o[2]]);
      const pc = [p.c[0] + o[0], p.c[1] + o[1], p.c[2] + o[2]];
      const faces = [];
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; faces.push({ pts: [B[i], B[j], T[j], T[i]], side: true }); }
      faces.push({ pts: T, top: true }); faces.push({ pts: B.slice().reverse(), bot: true });
      const fl = [];
      for (const f of faces) {
        const a = f.pts[0], b = f.pts[1], c = f.pts[2];
        let nx = (b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1]), ny = (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]), nz = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
        const fc = [0, 1, 2].map(k => f.pts.reduce((s, q) => s + q[k], 0) / f.pts.length);
        if (nx * (fc[0] - pc[0]) + ny * (fc[1] - pc[1]) + nz * (fc[2] - pc[2]) < 0) { nx = -nx; ny = -ny; nz = -nz; }
        const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
        const rn = [nx * cy + nz * sy, 0, 0]; const cc = -nx * sy + nz * cy; rn[0] = nx * cy + nz * sy; rn[1] = ny * cp - cc * sp; rn[2] = ny * sp + cc * cp;
        const rc = rot(fc); if (rn[0] * (0 - rc[0]) + rn[1] * (0 - rc[1]) + rn[2] * (Dd - rc[2]) <= 0) continue;
        fl.push({ f, rn, rz: rc[2] });
      }
      fl.sort((a, b) => a.rz - b.rz);
      for (const { f, rn } of fl) {
        const d = Math.max(0, rn[0] * LIGHT[0] + rn[1] * LIGHT[1] + rn[2] * LIGHT[2]);
        let sh = .34 + .82 * d; if (f.top) sh += .08;
        const col = p.col, base = [col[0] * sh, col[1] * sh, col[2] * sh].map(v => clamp(v, 0, 255));
        const sp3 = f.pts.map(q => proj(q));
        ctx.globalAlpha = p.o.alpha ?? 1; ctx.beginPath(); sp3.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath();
        if (f.side) {
          const top = [(sp3[2][0] + sp3[3][0]) / 2, (sp3[2][1] + sp3[3][1]) / 2], bot = [(sp3[0][0] + sp3[1][0]) / 2, (sp3[0][1] + sp3[1][1]) / 2];
          const g = ctx.createLinearGradient(top[0], top[1], bot[0], bot[1]);
          g.addColorStop(0, rgb(base.map(v => clamp(v * 1.12, 0, 255)))); g.addColorStop(1, rgb(base.map(v => v * .6)));
          ctx.fillStyle = g;
        } else ctx.fillStyle = rgb(f.top ? base.map(v => clamp(v * 1.04 + 6, 0, 255)) : base);
        ctx.fill(); ctx.strokeStyle = f.top ? (p.o.edge || rim) : (p.o.edge || edge); ctx.stroke();
      }
    }
    ctx.globalAlpha = 1; ctx.lineJoin = 'miter';
    if (def.post) def.post(this, proj, time);
  }
}
