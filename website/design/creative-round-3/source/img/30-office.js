/* Scene: an office interior facing a wall of glass; morning light (or dusk with the lamps on). Soft backlit figures, desks in perspective, a teal partition. */
Img.scenes.office = function (W, H, o) {
  var dusk = o.mode === 'dusk', port = H > W, u = Math.min(W, H) * (port ? 1.2 : 1), r = rng(o.seed || 5), L = cv(W, H), c = ctx2(L), vx = W * (port ? 0.5 : 0.47), vy = H * 0.44;
  var wx0 = W * (port ? 0.1 : 0.2), wx1 = W * (port ? 0.9 : 0.74), wy0 = H * 0.13, wy1 = H * 0.6, i;
  c.fillStyle = '#0b1322'; c.fillRect(0, 0, W, H);
  /* the view outside, kept soft */
  var win = cv(W, H), wc = ctx2(win);
  wc.fillStyle = lingrad(wc, 0, wy0, 0, wy1, dusk ? [[0, '#16224a'], [0.5, '#6b4a86'], [1, '#f0925f']] : [[0, '#86aad6'], [0.6, '#dfe6ee'], [1, '#fff0d6']]); wc.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  for (i = 0; i < 26; i++) { var bw = (wx1 - wx0) * (0.03 + r() * 0.06), bh = (wy1 - wy0) * (0.12 + r() * 0.34), bx = wx0 + r() * (wx1 - wx0); wc.fillStyle = dusk ? mixh('#2a2150', '#8d5a8a', r() * 0.5) : mixh('#b9c7d8', '#e6ecf2', r()); wc.fillRect(bx, wy1 - bh, bw, bh); }
  wc.fillStyle = lingrad(wc, 0, wy1 - (wy1 - wy0) * 0.4, 0, wy1, [[0, 'rgba(255,240,214,0)'], [1, dusk ? 'rgba(255,170,110,0.6)' : 'rgba(255,244,226,0.8)']]); wc.fillRect(wx0, wy1 - (wy1 - wy0) * 0.4, wx1 - wx0, (wy1 - wy0) * 0.4);
  wc.fillStyle = radgrad(wc, wx0 + (wx1 - wx0) * 0.68, wy1 - (wy1 - wy0) * 0.1, 0, (wx1 - wx0) * 0.6, [[0, dusk ? 'rgba(255,190,130,0.95)' : 'rgba(255,252,240,1)'], [0.4, dusk ? 'rgba(255,160,110,0.4)' : 'rgba(255,238,206,0.55)'], [1, 'rgba(255,230,190,0)']]); wc.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  var soft = softCopy(win, 2.4); c.drawImage(soft, 0, 0);
  /* ceiling and floor */
  function PR(X, Y, Z) { return [vx + X * W * 0.9 / Z, vy - (Y - 1.5) * W * 0.9 / Z]; }
  function quad(a, b, cc, d) { c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(cc[0], cc[1]); c.lineTo(d[0], d[1]); c.closePath(); }
  c.fillStyle = lingrad(c, 0, 0, 0, wy0, [[0, '#06090f'], [1, dusk ? '#2b2037' : '#2c3445']]); c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(wx1, wy0); c.lineTo(wx0, wy0); c.closePath(); c.fill();
  c.fillStyle = lingrad(c, 0, wy1, 0, H, dusk ? [[0, '#6b4a57'], [0.2, '#2a2331'], [1, '#07090f']] : [[0, '#9aa7b7'], [0.18, '#4a5566'], [1, '#080c14']]); c.beginPath(); c.moveTo(wx0, wy1); c.lineTo(wx1, wy1); c.lineTo(W, H); c.lineTo(0, H); c.closePath(); c.fill();
  c.fillStyle = lingrad(c, 0, 0, W, 0, [[0, '#070b14'], [1, '#0d1524']]); c.beginPath(); c.moveTo(0, 0); c.lineTo(wx0, wy0); c.lineTo(wx0, wy1); c.lineTo(0, H); c.closePath(); c.fill(); c.beginPath(); c.moveTo(W, 0); c.lineTo(wx1, wy0); c.lineTo(wx1, wy1); c.lineTo(W, H); c.closePath(); c.fill();
  /* light strips on the ceiling */
  c.fillStyle = dusk ? 'rgba(255,214,160,0.9)' : 'rgba(255,248,236,0.95)'; [-0.9, -0.3, 0.3, 0.9].forEach(function (x) { var k; for (k = 0; k < 4; k++) { var z0 = 1.2 + k * 1.5; quad(PR(x - 0.05, 3.2, z0), PR(x + 0.05, 3.2, z0), PR(x + 0.05, 3.2, z0 + 0.9), PR(x - 0.05, 3.2, z0 + 0.9)); c.fill(); } });
  /* window mullions */
  var n = port ? 4 : 6; for (i = 0; i <= n; i++) { var mx = wx0 + (wx1 - wx0) * i / n; c.fillStyle = 'rgba(8,13,24,0.96)'; c.fillRect(mx - u * 0.004, wy0, u * 0.008, wy1 - wy0); c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(mx + u * 0.004, wy0, 1.5, wy1 - wy0); }
  c.fillStyle = 'rgba(8,13,24,0.96)'; c.fillRect(wx0, wy0 + (wy1 - wy0) * 0.62, wx1 - wx0, u * 0.006); c.fillRect(wx0, wy0 - u * 0.003, wx1 - wx0, u * 0.01); c.fillRect(wx0, wy1 - u * 0.004, wx1 - wx0, u * 0.01);
  /* sun patches on the floor, and the glass reflected in it */
  c.save(); c.globalCompositeOperation = 'screen';
  for (i = 0; i < n; i++) { var px = wx0 + (wx1 - wx0) * (i + 0.1) / n, pw = (wx1 - wx0) / n * 0.8, g = lingrad(c, 0, wy1, 0, H, [[0, dusk ? 'rgba(255,170,110,0.45)' : 'rgba(255,240,214,0.55)'], [1, 'rgba(255,230,190,0.04)']]); c.fillStyle = g; c.beginPath(); c.moveTo(px, wy1); c.lineTo(px + pw, wy1); c.lineTo(px + pw * 1.55 - W * 0.22, H); c.lineTo(px - pw * 0.55 - W * 0.22, H); c.closePath(); c.fill(); }
  c.restore();
  /* desks, monitors, chairs along both sides */
  [-1, 1].forEach(function (side) { for (var k = 0; k < 4; k++) { var z = 1.7 + k * 1.5, x0 = side * 1.3, x1 = side * 2.6, hh = 0.74, a = PR(x0, hh, z), b = PR(x1, hh, z), cc = PR(x1, hh, z + 0.8), d = PR(x0, hh, z + 0.8);
    c.fillStyle = dusk ? '#1d1a2a' : '#2b3446'; quad(a, b, cc, d); c.fill(); c.fillStyle = dusk ? 'rgba(255,200,150,0.35)' : 'rgba(255,255,255,0.3)'; c.fillRect(Math.min(a[0], b[0]), a[1] - 1, Math.abs(b[0] - a[0]), 1.5);
    var m0 = PR(side * 1.8, hh + 0.5, z + 0.35), m1 = PR(side * 2.3, hh, z + 0.35); c.fillStyle = '#080b12'; c.fillRect(Math.min(m0[0], m1[0]), m0[1], Math.abs(m1[0] - m0[0]), m1[1] - m0[1]); c.fillStyle = dusk ? 'rgba(255,190,140,0.28)' : 'rgba(150,190,240,0.3)'; c.fillRect(Math.min(m0[0], m1[0]) + 2, m0[1] + 2, Math.abs(m1[0] - m0[0]) - 4, (m1[1] - m0[1]) * 0.8);
    } });
  /* teal partition on the left */
  var t0 = PR(-1.05, 2.4, 1.3), t1 = PR(-1.05, 0, 1.3), t2 = PR(-1.05, 0, 6.5), t3 = PR(-1.05, 2.4, 6.5); c.fillStyle = 'rgba(60,142,157,0.34)'; quad(t0, t3, t2, t1); c.fill(); c.strokeStyle = 'rgba(190,235,240,0.5)'; c.lineWidth = Math.max(1, u * 0.002); quad(t0, t3, t2, t1); c.stroke();
  /* pendant lights, out of focus */
  for (i = 0; i < 5; i++) { var lp = PR(-0.6 + i * 0.3, 3.0, 1.0 + i * 0.5), rad = u * (0.035 - i * 0.004); c.fillStyle = radgrad(c, lp[0], lp[1], 0, rad, [[0, dusk ? 'rgba(255,214,160,0.55)' : 'rgba(255,248,236,0.45)'], [1, 'rgba(255,230,190,0)']]); c.beginPath(); c.arc(lp[0], lp[1], rad, 0, 6.2832); c.fill(); }
  /* two figures against the window, backlit and soft */
  var fig = [[0.43, 1], [0.5, 0.94]]; fig.forEach(function (f) {
    var fx = W * (port ? f[0] + 0.07 : f[0]), fh = H * 0.18 * f[1], fy = wy1 + H * 0.025, sw = fh * 0.13;
    c.save(); c.shadowColor = 'rgba(8,12,20,0.9)'; c.shadowBlur = u * 0.011; c.fillStyle = '#0b0f19';
    c.beginPath(); c.moveTo(fx - sw * 0.9, fy); c.lineTo(fx - sw * 0.2, fy); c.lineTo(fx, fy - fh * 0.42); c.lineTo(fx + sw * 0.2, fy); c.lineTo(fx + sw * 0.9, fy); c.lineTo(fx + sw * 0.8, fy - fh * 0.48); c.lineTo(fx + sw * 1.5, fy - fh * 0.78); c.quadraticCurveTo(fx + sw * 0.6, fy - fh * 0.86, fx, fy - fh * 0.86); c.quadraticCurveTo(fx - sw * 0.6, fy - fh * 0.86, fx - sw * 1.5, fy - fh * 0.78); c.lineTo(fx - sw * 0.8, fy - fh * 0.48); c.closePath(); c.fill();
    c.beginPath(); c.arc(fx, fy - fh * 0.94, fh * 0.07, 0, 6.2832); c.fill(); c.restore(); c.fillStyle = 'rgba(255,236,206,0.3)'; c.fillRect(fx + sw * 1.2, fy - fh * 0.78, 1.5, fh * 0.35); });
  return finish([L], { shadow: dusk ? '#150f2c' : '#0a1426', high: dusk ? '#ffc9a0' : '#ffe6c2', shAmt: 0.28, hiAmt: 0.16, contrast: 1.1, lift: 0.015, sat: 0.96, vig: 0.4, grain: 0.032, bloom: { threshold: 0.66, strength: 1.0, tint: [1, 0.88, 0.74] } }, false);
};
