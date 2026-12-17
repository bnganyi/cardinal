/* Scene: a plot being surveyed at golden hour. Low sun, backlit grass, string lines and pegs, a small group at the edge of the land. */
Img.scenes.plot = function (W, H, o) {
  var port = H > W, u = Math.min(W, H) * (port ? 1.25 : 1), r = rng(o.seed || 11), L = cv(W, H), c = ctx2(L), hy = H * (port ? 0.31 : 0.5), sx = W * (port ? 0.62 : 0.7), sy = hy * 0.97, vx = W * (port ? 0.46 : 0.42), F = u * 0.62;
  c.fillStyle = lingrad(c, 0, 0, 0, hy, [[0, '#1d1540'], [0.38, '#5a3377'], [0.68, '#c76683'], [0.9, '#f2a572'], [1, '#fbd199']]); c.fillRect(0, 0, W, hy + 2);
  c.save(); c.translate(sx, sy); c.scale(1, 0.6); c.fillStyle = radgrad(c, 0, 0, 0, W * 0.8, [[0, 'rgba(255,246,214,1)'], [0.04, 'rgba(255,238,196,0.95)'], [0.14, 'rgba(255,196,130,0.6)'], [0.45, 'rgba(240,130,120,0.2)'], [1, 'rgba(240,130,120,0)']]); c.fillRect(-W, -H, W * 2, H * 2); c.restore();
  clouds(c, W, hy * 0.12, hy * 0.98, 23, function (yn) { var t = smooth((yn - 0.15) * 1.4); return [Math.round(lerp(120, 255, t)), Math.round(lerp(70, 170, t)), Math.round(lerp(150, 140, t))]; }, 0.85, 0.44, 2.3, 8);
  /* far edge of the land: low trees and roofs, hazed into the glow */
  var i, hz = '#3b2b4a';
  for (i = 0; i < 90; i++) { var tx = r() * W * 1.05, tr = u * (0.01 + r() * 0.026), ty = hy - tr * 0.45; c.fillStyle = mixh(hz, '#c0728a', 0.18 + 0.5 * Math.exp(-Math.pow((tx - sx) / (W * 0.35), 2))); c.beginPath(); c.ellipse(tx, ty, tr * 1.7, tr, 0, 0, 6.2832); c.fill(); }
  for (i = 0; i < 9; i++) { var bx = W * (0.04 + r() * 0.9), bw = u * (0.016 + r() * 0.02), bh = u * (0.012 + r() * 0.018); c.fillStyle = mixh('#34253f', '#d08a8a', 0.35 + r() * 0.2); c.fillRect(bx, hy - bh - 1, bw, bh + 2); c.fillStyle = 'rgba(255,214,150,0.6)'; c.fillRect(bx + bw * 0.2, hy - bh * 0.7, bw * 0.15, bh * 0.2); }
  c.fillStyle = lingrad(c, 0, hy - H * 0.08, 0, hy + 2, [[0, 'rgba(250,176,130,0)'], [1, 'rgba(250,176,130,0.5)']]); c.fillRect(0, hy - H * 0.08, W, H * 0.08);
  /* ground */
  c.fillStyle = lingrad(c, 0, hy, 0, H, [[0, '#a07a45'], [0.16, '#6a5a30'], [0.5, '#2c2f18'], [1, '#0d1209']]); c.fillRect(0, hy, W, H - hy);
  c.save(); c.translate(sx, hy); c.scale(0.5, 1); c.fillStyle = radgrad(c, 0, 0, 0, (H - hy) * 1.1, [[0, 'rgba(255,214,140,0.62)'], [0.4, 'rgba(255,190,110,0.24)'], [1, 'rgba(255,190,110,0)']]); c.fillRect(-W * 2, 0, W * 4, H); c.restore();
  var n = port ? 9000 : 15000, k;
  for (k = 0; k < n; k++) {
    var z = Math.pow(r(), 1.9), y = hy + 2 + z * (H - hy), x = r() * W * 1.1 - W * 0.05, len = lerp(1.5, 34, z) * u / 1000, lw = lerp(0.5, 2.1, z), lean = (r() - 0.5) * 0.5 - 0.1;
    var back = Math.exp(-Math.pow((x - sx) / (W * 0.55), 2)) * (1 - z * 0.55), cl = r();
    c.strokeStyle = cl < back ? 'rgba(255,214,140,' + (0.25 + r() * 0.5) + ')' : 'rgba(' + Math.round(lerp(34, 90, r())) + ',' + Math.round(lerp(40, 80, r())) + ',22,' + (0.35 + r() * 0.4) + ')'; c.lineWidth = lw;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + lean * len, y - len); c.stroke();
  }
  /* survey grid */
  function G(X, Z) { return [vx + X * F / Z, hy + F * 0.5 / Z]; }
  var xs = [-7, -5, -3, -1, 1, 3, 5, 7], zs = [1.7, 2.7, 4.0, 5.8, 8.2, 11.5], pegs = [], zi, xi;
  for (zi = 0; zi < zs.length; zi++) for (xi = 0; xi < xs.length; xi++) { var p = G(xs[xi] * 0.9, zs[zi]); p.push(zs[zi]); pegs.push(p); }
  function peg(xi, zi) { return pegs[zi * xs.length + xi]; }
  c.lineCap = 'round';
  for (zi = 0; zi < zs.length; zi++) for (xi = 0; xi < xs.length; xi++) {
    var a = peg(xi, zi), hp = F * 0.2 / a[2], sc = Math.max(0.7, 1.8 / a[2] * 1.3);
    c.strokeStyle = 'rgba(40,20,40,0.34)'; c.lineWidth = sc * 1.2; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(a[0] - hp * 5.2, a[1] + hp * 0.9); c.stroke();
    c.strokeStyle = 'rgba(255,236,206,0.78)'; c.lineWidth = Math.max(0.7, sc * 0.9);
    if (xi < xs.length - 1) { var b = peg(xi + 1, zi); c.beginPath(); c.moveTo(a[0], a[1] - hp * 0.9); c.quadraticCurveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - hp * 0.9 + hp * 0.12, b[0], b[1] - hp * 0.9); c.stroke(); }
    if (zi < zs.length - 1) { var d = peg(xi, zi + 1), hp2 = F * 0.2 / d[2]; c.beginPath(); c.moveTo(a[0], a[1] - hp * 0.9); c.lineTo(d[0], d[1] - hp2 * 0.9); c.stroke(); }
  }
  for (zi = 0; zi < zs.length; zi++) for (xi = 0; xi < xs.length; xi++) {
    var q = peg(xi, zi), h2 = F * 0.2 / q[2], s2 = Math.max(0.9, 2.6 / q[2]);
    c.fillStyle = '#d7b27a'; c.fillRect(q[0] - s2 * 0.7, q[1] - h2, s2 * 1.4, h2);
    c.fillStyle = (xi + zi) % 3 === 0 ? '#e0559a' : '#c36fa8'; c.beginPath(); c.moveTo(q[0] + s2 * 0.7, q[1] - h2); c.lineTo(q[0] + s2 * 0.7 + h2 * 0.55, q[1] - h2 * 0.86); c.lineTo(q[0] + s2 * 0.7, q[1] - h2 * 0.68); c.closePath(); c.fill();
  }
  /* a small group at the edge of the plot, in silhouette */
  var gz = 7.4, gx = -3.4, ppl = [0, 0.38, 0.7, 1.02, 1.3];
  ppl.forEach(function (dx, i) {
    var p = G(gx + dx * 1.3, gz + (i % 2) * 0.25), hh = F * 1.55 / gz * 0.42 * (0.92 + (i * 7 % 5) * 0.03), ww = hh * 0.13;
    c.strokeStyle = 'rgba(30,14,34,0.32)'; c.lineWidth = Math.max(1, ww * 1.1); c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(p[0] - hh * 1.1, p[1] + hh * 0.16); c.stroke();
    c.save(); c.shadowColor = 'rgba(20,10,28,0.9)'; c.shadowBlur = 1.5; c.fillStyle = '#1a1024';
    c.beginPath(); c.moveTo(p[0] - ww * 0.9, p[1]); c.lineTo(p[0] - ww * 0.15, p[1]); c.lineTo(p[0], p[1] - hh * 0.4); c.lineTo(p[0] + ww * 0.15, p[1]); c.lineTo(p[0] + ww * 0.9, p[1]); c.lineTo(p[0] + ww * 0.95, p[1] - hh * 0.46); c.lineTo(p[0] + ww * 1.15, p[1] - hh * 0.8); c.lineTo(p[0] + ww * 0.5, p[1] - hh * 0.86); c.lineTo(p[0] - ww * 0.5, p[1] - hh * 0.86); c.lineTo(p[0] - ww * 1.15, p[1] - hh * 0.8); c.lineTo(p[0] - ww * 0.95, p[1] - hh * 0.46); c.closePath(); c.fill();
    c.beginPath(); c.arc(p[0], p[1] - hh * 0.93, hh * 0.075, 0, 6.2832); c.fill(); c.restore();
  });
  c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = lingrad(c, sx - W * 0.6, 0, sx + W * 0.6, 0, [[0, 'rgba(255,200,140,0)'], [0.5, 'rgba(255,224,180,0.55)'], [1, 'rgba(255,200,140,0)']]); c.fillRect(sx - W * 0.6, sy - 1.5, W * 1.2, 3); c.restore();
  return finish([L], { shadow: '#150f33', high: '#ffd29c', shAmt: 0.26, hiAmt: 0.2, contrast: 1.1, lift: 0.012, sat: 1.0, vig: 0.4, grain: 0.032, bloom: { threshold: 0.6, strength: 0.9, tint: [1, 0.8, 0.62] } }, false);
};
