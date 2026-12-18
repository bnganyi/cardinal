/* Scene: contemporary skyline, dusk or morning mist. Three depth layers (back / mid / front) + glow, so the hero can drift in parallax. */
var CITY = {
  dusk: { skyTop: '#040916', skyMid: '#101c3d', skyLow: '#4a4170', glow: '#ee8a72', core: '#ffd2a2', haze: '#8a6d8e', cloudA: [244, 148, 128], cloudB: [64, 66, 118], body: '#0a1224', lit: 0.1, ground: '#04070f', rim: [255, 170, 130] },
  morning: { skyTop: '#9fb6d3', skyMid: '#cfdbe8', skyLow: '#f3e5d3', glow: '#fff0d6', core: '#fffaf0', haze: '#e9edf2', cloudA: [255, 247, 234], cloudB: [186, 202, 224], body: '#5e7088', lit: 0.02, ground: '#4f6078', rim: [255, 236, 210] }
};
function sctx(c){return c.getContext('2d');}
function lightWin(c, x, y, w, h, lit, r, u, boost) {
  var cw = Math.max(2.2, u * 0.0046), ch = Math.max(3.4, u * 0.0074), cols = Math.max(1, Math.floor(w / cw)), rows = Math.floor(h / ch), j, i;
  for (j = 0; j < rows; j++) {
    var band = r() < 0.28 ? 3.2 : 0.35, yy = y + j * ch;
    for (i = 0; i < cols; i++) {
      if (r() < lit * band) { var k = r(); c.fillStyle = rgba(k < 0.6 ? '#ffcf90' : k < 0.85 ? '#ffe6bd' : '#cfe0ff', (0.35 + r() * 0.5) * boost); c.fillRect(x + i * cw + (w - cols * cw) / 2, yy, cw * 0.62, ch * 0.62); }
    }
  }
}
/* one building: sky-reflecting glass, sun-side rim, shadow side, sparse light, varied crowns (clipped to its own silhouette) */
function building(c, x, y, w, h, P, r, o) {
  var u = o.u, body = o.body || P.body, top = o.top || mixh(body, P.skyLow, o.sky == null ? 0.22 : o.sky), kind = r(), yb = y + h;
  c.save(); c.beginPath();
  if (kind < 0.2) { var sl = h * 0.05 + w * 0.5, left = r() < 0.5; c.moveTo(x, left ? y + sl : y); c.lineTo(x + w, left ? y : y + sl); c.lineTo(x + w, yb); c.lineTo(x, yb); c.closePath(); y = Math.min(y, y); }
  else if (kind < 0.38) { var up = w * 0.28, uh = h * 0.07; c.moveTo(x, y + uh); c.lineTo(x + up, y + uh); c.lineTo(x + up, y); c.lineTo(x + w - up, y); c.lineTo(x + w - up, y + uh); c.lineTo(x + w, y + uh); c.lineTo(x + w, yb); c.lineTo(x, yb); c.closePath(); }
  else if (kind < 0.5) { c.moveTo(x + w * 0.5, y - w * 0.55); c.lineTo(x + w, y + w * 0.1); c.lineTo(x + w, yb); c.lineTo(x, yb); c.lineTo(x, y + w * 0.1); c.closePath(); }
  else c.rect(x, y, w, h);
  c.clip();
  c.fillStyle = lingrad(c, 0, y - w * 0.5, 0, yb, [[0, top], [0.5, body], [1, mixh(body, P.ground, 0.5)]]); c.fillRect(x, y - w, w, h + w);
  c.fillStyle = lingrad(c, x, 0, x + w, 0, [[0, 'rgba(' + P.rim[0] + ',' + P.rim[1] + ',' + P.rim[2] + ',' + (o.rim == null ? 0.34 : o.rim) * 0.5 + ')'], [0.4, 'rgba(0,0,0,0)'], [1, rgba(P.ground, 0.62)]]); c.fillRect(x, y - w, w, h + w);
  var rim = P.rim, ra = o.rim == null ? 0.34 : o.rim;
  c.fillStyle = 'rgba(' + rim[0] + ',' + rim[1] + ',' + rim[2] + ',' + ra + ')'; c.fillRect(x, y - w, Math.max(1, u * 0.0018), h + w);
  if (o.lit) lightWin(c, x + w * 0.08, y + 4, w * 0.76, h - 4, o.lit, r, u, o.boost || 1);
  c.fillStyle = 'rgba(0,0,0,0.13)'; for (var k = y + u * 0.02; k < yb; k += u * (0.045 + r() * 0.03)) c.fillRect(x, k, w, Math.max(1, u * 0.0011));
  c.fillStyle = 'rgba(255,255,255,0.045)'; for (k = x + w / 5; k < x + w; k += w / 5) c.fillRect(k, y - w, Math.max(1, u * 0.0009), h + w);
  c.restore();
  if (kind > 0.8) { c.fillStyle = body; c.fillRect(x + w * 0.48, y - h * 0.12, Math.max(1.4, u * 0.0022), h * 0.12); }
  else if (kind > 0.62) { c.fillStyle = mixh(body, top, 0.5); c.fillRect(x + w * 0.12, y - h * 0.02, w * 0.76, h * 0.02); c.fillRect(x + w * 0.4, y - h * 0.07, w * 0.2, h * 0.055); }
}
function row(c, W, base, H, P, r, o) {
  var x = -o.wMax * r(), items = [];
  while (x < W) {
    var w = lerp(o.wMin, o.wMax, r()), bump = o.bump == null ? 0 : Math.exp(-Math.pow((x / W - o.bump) / (o.spread || 0.16), 2));
    var h = lerp(o.hMin, o.hMax, Math.pow(r(), 1.7)) * (1 + bump * (o.bumpAmt == null ? 1 : o.bumpAmt));
    items.push({ x: x, w: w, h: h }); x += w * lerp(o.gapMin == null ? 0.7 : o.gapMin, o.gapMax == null ? 1.25 : o.gapMax, r());
  }
  items.sort(function (a, b) { return a.h - b.h; });
  items.forEach(function (it) { building(c, it.x, base - it.h, it.w, H - (base - it.h), P, r, o); });
  return items;
}
function crane(c, x, base, h, u, col) {
  var m = u * 0.011; c.strokeStyle = col; c.fillStyle = col; c.lineWidth = Math.max(1, u * 0.0014);
  c.beginPath(); c.moveTo(x, base); c.lineTo(x, base - h); c.moveTo(x + m, base); c.lineTo(x + m, base - h); c.stroke();
  for (var yy = base; yy > base - h; yy -= m * 1.1) { c.beginPath(); c.moveTo(x, yy); c.lineTo(x + m, yy - m * 1.1); c.stroke(); }
  var jy = base - h, jl = u * 0.34, cl = u * 0.1;
  c.lineWidth = Math.max(1.2, u * 0.002);
  c.beginPath(); c.moveTo(x - cl, jy); c.lineTo(x + jl, jy); c.moveTo(x - cl, jy - m * 0.9); c.lineTo(x + jl, jy - m * 0.45); c.stroke();
  c.lineWidth = Math.max(1, u * 0.001);
  for (var q = -cl; q < jl; q += m * 1.5) { c.beginPath(); c.moveTo(x + q, jy); c.lineTo(x + q + m * 0.75, jy - m * 0.7); c.stroke(); }
  c.beginPath(); c.moveTo(x + m / 2, jy - m * 2.6); c.lineTo(x - cl, jy - m * 0.9); c.moveTo(x + m / 2, jy - m * 2.6); c.lineTo(x + jl, jy - m * 0.45); c.moveTo(x + m / 2, jy - m * 2.6); c.lineTo(x + m / 2, jy); c.stroke();
  c.fillRect(x - cl - m * 0.2, jy, m * 1.4, m * 1.9);
  c.beginPath(); c.moveTo(x + jl * 0.7, jy); c.lineTo(x + jl * 0.7, jy + h * 0.22); c.stroke(); c.fillRect(x + jl * 0.7 - m * 0.4, jy + h * 0.22, m * 0.8, m * 0.6);
}
Img.scenes.city = function (W, H, o) {
  var P = CITY[o.mode || 'dusk'], port = H > W, u = Math.min(W, H) * (port ? 1.3 : 1.0), r = rng(o.seed || 7), morning = o.mode === 'morning', hy = H * (port ? 0.47 : 0.76);
  var back = cv(W, H), mid = cv(W, H), front = cv(W, H), b = ctx2(back), m = ctx2(mid), f = ctx2(front);
  var sx = W * (port ? 0.5 : 0.53), sy = hy * 0.97;
  b.fillStyle = lingrad(b, 0, 0, 0, hy, [[0, P.skyTop], [0.4, P.skyMid], [0.78, P.skyLow], [1, mixh(P.skyLow, P.glow, 0.78)]]); b.fillRect(0, 0, W, H);
  b.save(); b.translate(sx, sy); b.scale(1, 0.52);
  b.fillStyle = radgrad(b, 0, 0, 0, W * 0.8, [[0, rgba(P.core, 1)], [0.06, rgba(P.core, 0.95)], [0.16, rgba(P.glow, 0.7)], [0.45, rgba(P.glow, 0.24)], [1, rgba(P.glow, 0)]]); b.fillRect(-W, -H * 2, W * 2, H * 4); b.restore();
  var ca = P.cloudA, cb = P.cloudB;
  clouds(b, W, hy * 0.25, hy * 0.99, 5, function (yn) { var t = smooth((yn - 0.1) * 1.35); return [Math.round(lerp(cb[0], ca[0], t)), Math.round(lerp(cb[1], ca[1], t)), Math.round(lerp(cb[2], ca[2], t))]; }, morning ? 0.6 : 0.85, 0.46, 2.4, 9);
  /* distant rows: hazed silhouettes that take on the colour of the sky behind them */
  var farC = mixh(P.haze, P.skyLow, 0.35);
  row(b, W, hy, H, P, rng(3), { u: u * 0.6, wMin: W * 0.02, wMax: W * 0.05, hMin: H * 0.03, hMax: H * 0.12, bump: 0.58, bumpAmt: 0.7, body: mixh(farC, P.glow, 0.15), top: mixh(farC, P.glow, 0.28), rim: 0.0, sky: 0.1 });
  b.fillStyle = lingrad(b, 0, hy - H * 0.22, 0, hy + H * 0.02, [[0, rgba(P.haze, 0)], [1, rgba(P.haze, morning ? 0.7 : 0.5)]]); b.fillRect(0, hy - H * 0.22, W, H * 0.26);
  row(b, W, hy, H, P, rng(11), { u: u * 0.8, wMin: W * 0.03, wMax: W * 0.065, hMin: H * 0.05, hMax: H * 0.2, bump: 0.7, bumpAmt: 1.1, body: mixh(P.body, P.haze, 0.5), lit: P.lit * 0.5, boost: 0.6, rim: 0.2, sky: 0.3 });
  b.fillStyle = lingrad(b, 0, hy - H * 0.26, 0, hy + H * 0.02, [[0, rgba(P.haze, 0)], [1, rgba(P.haze, morning ? 0.62 : 0.42)]]); b.fillRect(0, hy - H * 0.26, W, H * 0.3);
  b.save(); b.globalCompositeOperation = 'screen'; b.translate(sx, sy); b.scale(1, 0.55); b.fillStyle = radgrad(b, 0, 0, 0, W * 0.55, [[0, rgba(P.core, morning ? 0.35 : 0.7)], [0.12, rgba(P.glow, morning ? 0.2 : 0.38)], [1, rgba(P.glow, 0)]]); b.fillRect(-W, -H * 2, W * 2, H * 4); b.restore();
  var back2 = softCopy(back, 1.6); b.clearRect(0, 0, W, H); b.drawImage(back2, 0, 0);
  /* mid: the main buildings, fewer and slimmer so the horizon light shows between them */
  var items = row(m, W, hy + H * 0.015, H, P, r, { u: u, wMin: W * 0.034, wMax: W * 0.07, hMin: H * 0.07, hMax: H * 0.22, bump: port ? 0.58 : 0.7, bumpAmt: 1.35, spread: 0.13, gapMin: 1.0, gapMax: 1.9, lit: P.lit, rim: 0.34, sky: 0.2 });
  var tall = items[items.length - 1];
  m.fillStyle = 'rgba(224,56,88,0.9)'; m.fillRect(tall.x + tall.w * 0.74, hy + H * 0.015 - tall.h + 6, Math.max(2, u * 0.0032), tall.h * 0.82);
  items.slice(-4).forEach(function (it) { var ax = it.x + it.w * 0.5, ay = hy + H * 0.015 - it.h - H * 0.02; m.fillStyle = radgrad(m, ax, ay, 0, u * 0.011, [[0, 'rgba(255,92,102,1)'], [0.35, 'rgba(255,60,80,0.5)'], [1, 'rgba(255,60,80,0)']]); m.fillRect(ax - u * 0.012, ay - u * 0.012, u * 0.024, u * 0.024); });
  m.fillStyle = lingrad(m, 0, hy - H * 0.12, 0, hy + H * 0.04, [[0, rgba(P.haze, 0)], [1, rgba(P.haze, morning ? 0.4 : 0.22)]]); m.fillRect(0, hy - H * 0.12, W, H * 0.16);
  /* reflective plaza: the skyline and the horizon glow mirrored, softened and faded */
  var comp = cv(W, H), cc = comp.getContext('2d'); cc.drawImage(back, 0, 0); cc.drawImage(mid, 0, 0);
  var strip = cv(W, H - hy), sc = sctx(strip); sc.translate(0, H - hy); sc.scale(1, -1); sc.drawImage(comp, 0, H - 2 * hy, W, H); 
  var rf = softCopy(strip, 2.2), rc = rf.getContext('2d'); rc.globalCompositeOperation = 'destination-in'; rc.fillStyle = lingrad(rc, 0, 0, 0, rf.height, [[0, 'rgba(0,0,0,0.78)'], [0.55, 'rgba(0,0,0,0.32)'], [1, 'rgba(0,0,0,0.06)']]); rc.fillRect(0, 0, rf.width, rf.height);
  m.fillStyle = mixh(P.ground, P.skyLow, morning ? 0.4 : 0.1); m.fillRect(0, hy + H * 0.015, W, H); m.drawImage(rf, 0, hy + H * 0.015);
  var rr = rng(41), ri; for (ri = 0; ri < 140; ri++) { var ry = hy + H * 0.02 + Math.pow(rr(), 1.6) * (H - hy), rw = W * (0.03 + rr() * 0.12), rx = rr() * W; m.fillStyle = 'rgba(' + (morning ? '255,245,230' : '255,190,150') + ',' + (0.03 + rr() * 0.08) + ')'; m.fillRect(rx, ry, rw, Math.max(1, (ry - hy) * 0.012)); }
  m.fillStyle = lingrad(m, 0, hy + H * 0.015, 0, hy + H * 0.1, [[0, rgba(P.haze, morning ? 0.5 : 0.3)], [1, rgba(P.haze, 0)]]); m.fillRect(0, hy + H * 0.015, W, H * 0.09);
  var fg = P.ground;
  crane(f, W * (port ? 0.82 : 0.9), hy + H * 0.012, H * 0.5, u, morning ? '#42536b' : '#060b16');
  /* near edge of the plaza in deep shade, with out-of-focus lamps for depth of field */
  f.fillStyle = lingrad(f, 0, H * 0.84, 0, H, [[0, rgba(fg, 0)], [1, rgba(fg, morning ? 0.55 : 0.92)]]); f.fillRect(0, H * 0.84, W, H * 0.16);
  var q, bk = rng(77);
  for (q = 0; q < 7; q++) { var bx = bk() * W, by = H * (0.9 + bk() * 0.08), br = u * (0.03 + bk() * 0.05); f.fillStyle = radgrad(f, bx, by, 0, br, [[0, 'rgba(255,200,140,' + (morning ? 0.1 : 0.34) + ')'], [0.8, 'rgba(255,190,120,' + (morning ? 0.08 : 0.2) + ')'], [1, 'rgba(255,190,120,0)']]); f.beginPath(); f.arc(bx, by, br, 0, 6.2832); f.fill(); }
  var post = morning ? { shadow: '#2a3b57', high: '#ffe8c8', shAmt: 0.16, hiAmt: 0.1, contrast: 1.02, lift: 0.04, sat: 0.82, exposure: 1.0, vig: 0.22, grain: 0.03, bloom: { threshold: 0.82, strength: 0.45, tint: [1, 0.94, 0.86] } }
    : { shadow: '#0a1328', high: '#ffd0a4', shAmt: 0.3, hiAmt: 0.18, contrast: 1.1, lift: 0.012, sat: 1.0, exposure: 1.0, vig: 0.4, grain: 0.03, bloom: { threshold: 0.55, strength: 0.9, tint: [1, 0.78, 0.64] } };
  return finish([back, mid, front], post, !!o.split);
};
