/* Scene: a glass-and-concrete facade seen in sharp perspective, looking up along it, in raking morning light (warm) or cooler daylight with planted terraces (green). */
Img.scenes.facade = function (W, H, o) {
  var green = o.mode === 'green', r = rng(o.seed || 3), port = H > W, u = Math.min(W, H) * (port ? 1.5 : 1), L = cv(W, H), c = ctx2(L);
  var skyT = green ? '#6a93bb' : '#4871a6', skyM = green ? '#bcd2e3' : '#e6cdb4', skyB = green ? '#eef1f0' : '#fbe4c8';
  c.fillStyle = lingrad(c, 0, 0, 0, H, [[0, skyT], [0.62, skyM], [1, skyB]]); c.fillRect(0, 0, W, H);
  var vx = W * (port ? 0.88 : 0.8), vy = H * (port ? 0.5 : 0.47), f = W * (port ? 1.55 : 0.95), wallL = 1.0, eye = 0;
  c.fillStyle = radgrad(c, vx, vy * 0.25, 0, W * 0.7, [[0, 'rgba(255,244,222,0.95)'], [0.3, 'rgba(255,228,190,0.45)'], [1, 'rgba(255,228,190,0)']]); c.fillRect(0, 0, W, H);
  clouds(c, W, 0, H * 0.55, 17, function () { return [255, 247, 238]; }, 0.55, 0.5, 2.2, 6);
  function P(z, Y) { return [vx - wallL * f / z, vy - (Y - eye) * f / z]; }
  function quad(a, b, cc, d) { c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(cc[0], cc[1]); c.lineTo(d[0], d[1]); c.closePath(); }
  /* a second, far tower for depth, dissolving in haze */
  var fx = vx + W * 0.04; c.fillStyle = lingrad(c, 0, vy - H * 0.28, 0, H, [[0, rgba(mixh(skyM, '#8aa0b8', 0.5), 0.0)], [0.25, rgba(mixh(skyM, '#8aa0b8', 0.5), 0.55)], [1, rgba(skyB, 0.2)]]); c.fillRect(fx, vy - H * 0.28, W * 0.07, H * 0.8); c.fillStyle = lingrad(c, 0, vy - H * 0.14, 0, H, [[0, rgba('#9fb3c7', 0)], [0.3, rgba('#9fb3c7', 0.4)], [1, rgba(skyB, 0.1)]]); c.fillRect(fx + W * 0.075, vy - H * 0.14, W * 0.05, H * 0.7);
  var glassTop = green ? '#a4c4dd' : '#93b8da', glassDeep = green ? '#1b3245' : '#13243d';
  var z0 = port ? 0.62 : 1.0, bay = 0.5, nb = 46, fl = 0.46, nf = 30, j, k;
  for (j = nb - 1; j >= 0; j--) {
    var za = z0 + j * bay * (1 + j * 0.018), zb = z0 + (j + 1) * bay * (1 + (j + 1) * 0.018), fog = smooth(j / nb * 1.1);
    for (k = -nf / 2; k < nf; k++) {
      var Y0 = k * fl, Y1 = Y0 + fl, st = fl * 0.2;
      var a = P(za, Y1), b = P(zb, Y1), cc = P(zb, Y0 + st), d = P(za, Y0 + st);
      if (Math.max(a[0], b[0]) < -20 || Math.min(a[1], d[1]) > H + 40 || Math.max(a[1], b[1]) < -40) continue;
      var higher = clamp((Y0 + 6) / 14, 0, 1), cr = r(), base = mixh(glassTop, glassDeep, clamp(0.55 - higher * 0.35 + cr * 0.32, 0, 1));
      var yTop = Math.min(a[1], b[1]), yBot = Math.max(cc[1], d[1]);
      c.fillStyle = lingrad(c, 0, yTop, 0, yBot, [[0, mixh(base, glassTop, 0.35)], [1, mixh(base, glassDeep, 0.5)]]); quad(a, b, cc, d); c.fill();
      c.fillStyle = 'rgba(6,14,28,0.34)'; var e1 = P(lerp(za, zb, 0.06), Y1), e2 = P(lerp(za, zb, 0.34), Y1), e3 = P(lerp(za, zb, 0.34), Y0 + st), e4 = P(lerp(za, zb, 0.06), Y0 + st); quad(e1, e2, e3, e4); c.fill();
      if (r() < (green ? 0.07 : 0.13)) { c.fillStyle = 'rgba(255,214,150,' + (0.35 + r() * 0.4) + ')'; quad(P(lerp(za, zb, 0.2), Y1 - fl * 0.18), P(lerp(za, zb, 0.9), Y1 - fl * 0.18), P(lerp(za, zb, 0.9), Y0 + st * 1.8), P(lerp(za, zb, 0.2), Y0 + st * 1.8)); c.fill(); }
      c.fillStyle = lingrad(c, 0, P(za, Y0 + st)[1], 0, P(za, Y0)[1], [[0, '#dcd4c6'], [1, '#a29c91']]); quad(P(za, Y0 + st), P(zb, Y0 + st), P(zb, Y0), P(za, Y0)); c.fill();
      c.strokeStyle = 'rgba(255,248,232,0.9)'; c.lineWidth = Math.max(1, u * 0.002 * (1.4 / za + 0.4)); c.beginPath(); c.moveTo(cc[0], cc[1]); c.lineTo(d[0], d[1]); c.stroke();
      var fw = 0.055, f1 = P(za, Y1), f2 = P(za + fw, Y1), f3 = P(za + fw, Y0), f4 = P(za, Y0);
      c.fillStyle = lingrad(c, f1[0], 0, f2[0] + 1, 0, [[0, '#efe6d6'], [1, '#9a948a']]); quad(f1, f2, f3, f4); c.fill();
      if (green && k % 4 === 3) { for (var g = 0; g < 6; g++) { var gz = lerp(za, zb, r()), gp = P(gz, Y0 + st * 0.2), gr = (f / gz) * 0.03 * (0.6 + r()); c.fillStyle = mixh('#2f6a22', '#79b45a', r()); c.beginPath(); c.ellipse(gp[0], gp[1] - gr * 0.5, gr * 0.9, gr * 0.75, 0, 0, 6.2832); c.fill(); } }
      if (fog > 0.01) { c.fillStyle = rgba(mixh(skyM, skyB, 0.4), fog * 0.62); quad(P(za, Y1 + 0.01), P(zb, Y1 + 0.01), P(zb, Y0 - 0.01), P(za, Y0 - 0.01)); c.fill(); }
    }
  }
  c.fillStyle = lingrad(c, 0, H, W, 0, [[0, 'rgba(5,12,26,0.82)'], [0.34, 'rgba(5,12,26,0.52)'], [0.55, 'rgba(5,12,26,0.04)'], [1, 'rgba(5,12,26,0)']]); c.fillRect(0, 0, W, H);
  c.fillStyle = radgrad(c, vx, vy * 0.3, 0, W * 0.42, [[0, 'rgba(255,240,210,0.55)'], [1, 'rgba(255,240,210,0)']]); c.fillRect(0, 0, W, H);
  return finish([L], { shadow: green ? '#0c2230' : '#0b1832', high: '#ffdcb4', shAmt: 0.26, hiAmt: 0.16, contrast: 1.1, lift: 0.015, sat: 0.95, vig: 0.38, grain: 0.03, bloom: { threshold: 0.72, strength: 0.6, tint: [1, 0.88, 0.74] } }, false);
};
