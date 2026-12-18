/* Scene: a covered market hall / distribution warehouse in one-point perspective. Skylight shafts, ochre racking, polished floor. */
Img.scenes.hall = function (W, H, o) {
  var port = H > W, u = Math.min(W, H) * (port ? 1.2 : 1), r = rng(o.seed || 31), L = cv(W, H), c = ctx2(L), vx = W * (port ? 0.5 : 0.46), vy = H * 0.47, F = W * (port ? 0.62 : 0.52), camH = 1.5, ceil = 7.5, A = 2.4;
  function PR(X, Y, Z) { return [vx + X * F / Z, vy - (Y - camH) * F / Z]; }
  function quad(a, b, cc, d) { c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.lineTo(cc[0], cc[1]); c.lineTo(d[0], d[1]); c.closePath(); }
  c.fillStyle = '#0b1220'; c.fillRect(0, 0, W, H);
  var zFar = 26, zNear = 0.9;
  /* far end: a bright opening */
  var e0 = PR(-3.2, 0, zFar), e1 = PR(3.2, ceil - 1.2, zFar); c.fillStyle = radgrad(c, vx, vy, 0, W * 0.3, [[0, 'rgba(255,246,226,1)'], [0.3, 'rgba(255,220,170,0.7)'], [1, 'rgba(255,200,140,0)']]); c.fillRect(0, 0, W, H);
  c.fillStyle = '#fff4de'; c.fillRect(e0[0], e1[1], e1[0] - e0[0], e0[1] - e1[1]);
  /* ceiling & floor & walls */
  c.fillStyle = lingrad(c, 0, 0, 0, vy, [[0, '#070c18'], [1, '#2a2f3e']]); quad(PR(-A * 2.6, ceil, zNear), PR(A * 2.6, ceil, zNear), PR(A * 2.6, ceil, zFar), PR(-A * 2.6, ceil, zFar)); c.fill();
  c.fillStyle = lingrad(c, 0, vy, 0, H, [[0, '#8d8372'], [0.12, '#4c4a47'], [1, '#0b0e16']]); quad(PR(-A * 2.6, 0, zNear), PR(A * 2.6, 0, zNear), PR(A * 2.6, 0, zFar), PR(-A * 2.6, 0, zFar)); c.fill();
  /* trusses */
  c.strokeStyle = 'rgba(12,16,28,0.95)'; c.lineWidth = u * 0.006; var z;
  for (z = zNear; z < zFar; z *= 1.28) { var a = PR(-A * 2.4, ceil, z), b = PR(A * 2.4, ceil, z), m = PR(0, ceil + 0.6, z); c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(m[0], m[1]); c.lineTo(b[0], b[1]); c.stroke(); var a2 = PR(-A * 2.4, ceil - 1.1, z), b2 = PR(A * 2.4, ceil - 1.1, z); c.beginPath(); c.moveTo(a2[0], a2[1]); c.lineTo(b2[0], b2[1]); c.stroke(); }
  /* skylights and their beams */
  var beams = [], sk;
  for (z = 2.0; z < zFar; z *= 1.45) { for (sk = -1; sk <= 1; sk += 2) { var x0 = sk * 1.2 - 0.5, x1 = sk * 1.2 + 0.5, zz = z, z2 = z * 1.22; beams.push([x0, x1, zz, z2]); } }
  beams.forEach(function (bm) { c.fillStyle = 'rgba(255,244,224,0.95)'; quad(PR(bm[0], ceil, bm[2]), PR(bm[1], ceil, bm[2]), PR(bm[1], ceil, bm[3]), PR(bm[0], ceil, bm[3])); c.fill(); });
  c.save(); c.globalCompositeOperation = 'screen';
  beams.forEach(function (bm, i) { var sh = 2.2, g = lingrad(c, 0, PR(0, ceil, bm[2])[1], 0, PR(0, 0, bm[2] * 0.9)[1], [[0, 'rgba(255,230,190,0.30)'], [1, 'rgba(255,210,150,0.03)']]); c.fillStyle = g; quad(PR(bm[0], ceil, bm[2]), PR(bm[1], ceil, bm[2]), PR(bm[1] - sh, 0, bm[2] + 0.5), PR(bm[0] - sh, 0, bm[2] + 0.5)); c.fill(); c.fillStyle = 'rgba(255,224,170,' + (0.05 + 0.14 / (1 + bm[2] * 0.2)) + ')'; quad(PR(bm[0] - sh, 0, bm[2] + 0.5), PR(bm[1] - sh, 0, bm[2] + 0.5), PR(bm[1] - sh, 0, bm[3] + 0.5), PR(bm[0] - sh, 0, bm[3] + 0.5)); c.fill(); });
  c.restore();
  /* racking both sides: uprights, ochre beams, pallets and cartons */
  var ochre = '#d79a12', carton = ['#a77c52', '#b98d5f', '#8f6c47', '#c19a6b'], side, bay, lv, bayLen = 1.35;
  for (side = -1; side <= 1; side += 2) {
    for (bay = 38; bay >= 0; bay--) {
      var za = zNear + bay * bayLen * (1 + bay * 0.02), zb = zNear + (bay + 1) * bayLen * (1 + (bay + 1) * 0.02), X = side * A, fog = smooth(bay / 38) * 0.6;
      for (lv = 0; lv < 4; lv++) {
        var Y0 = 0.25 + lv * 1.45, Y1 = Y0 + 1.25;
        c.fillStyle = 'rgba(8,12,22,0.8)'; quad(PR(X, Y0, za), PR(X, Y0, zb), PR(X, Y1, zb), PR(X, Y1, za)); c.fill();
        var nbx = 2 + Math.floor(r() * 2), bi;
        for (bi = 0; bi < nbx; bi++) { if (r() < 0.14) continue; var s0 = lerp(za, zb, bi / nbx + 0.02), s1 = lerp(za, zb, (bi + 0.92) / nbx), hgt = Y0 + 0.14 + r() * 1.0;
          c.fillStyle = mixh(pick(r, carton), '#1a1620', 0.25 + fog * 0.3); quad(PR(X, Y0 + 0.08, s0), PR(X, Y0 + 0.08, s1), PR(X, hgt, s1), PR(X, hgt, s0)); c.fill();
          c.fillStyle = 'rgba(255,236,200,0.16)'; quad(PR(X, hgt - 0.03, s0), PR(X, hgt - 0.03, s1), PR(X, hgt, s1), PR(X, hgt, s0)); c.fill();
          if (r() < 0.4) { c.fillStyle = 'rgba(0,0,0,0.25)'; var mm = lerp(s0, s1, 0.5); quad(PR(X, Y0 + 0.08, mm), PR(X, Y0 + 0.08, mm + 0.03), PR(X, hgt, mm + 0.03), PR(X, hgt, mm)); c.fill(); } }
        c.fillStyle = mixh(ochre, '#2a1d0a', fog); quad(PR(X, Y0 - 0.08, za), PR(X, Y0 - 0.08, zb), PR(X, Y0 + 0.06, zb), PR(X, Y0 + 0.06, za)); c.fill();
      }
      c.fillStyle = mixh('#1b2f4f', '#0a1424', fog + 0.2); quad(PR(X, 0, za), PR(X, 0, za + 0.16), PR(X, 6.4, za + 0.16), PR(X, 6.4, za)); c.fill();
      if (fog > 0.01) { c.fillStyle = 'rgba(255,226,180,' + fog * 0.25 + ')'; quad(PR(X, 0, za), PR(X, 0, zb), PR(X, 6.6, zb), PR(X, 6.6, za)); c.fill(); }
    }
  }
  c.save(); c.globalCompositeOperation = 'screen'; beams.forEach(function (bm) { var p = PR((bm[0] + bm[1]) / 2, 0, bm[2]), wd = (bm[1] - bm[0]) * F / bm[2], g = c.createLinearGradient(p[0] - wd * 0.6, 0, p[0] + wd * 0.6, 0); g.addColorStop(0, 'rgba(255,236,200,0)'); g.addColorStop(0.5, 'rgba(255,236,200,0.1)'); g.addColorStop(1, 'rgba(255,236,200,0)'); c.fillStyle = g; c.fillRect(p[0] - wd * 0.6, p[1], wd * 1.2, (H - p[1])); }); c.restore();
  var fp = PR(-0.1, 0, 11), fh = F * 1.7 / 11; c.save(); c.shadowColor = 'rgba(10,8,14,0.9)'; c.shadowBlur = 3; c.fillStyle = '#16121a'; c.fillRect(fp[0] - fh * 0.09, fp[1] - fh * 0.5, fh * 0.07, fh * 0.5); c.fillRect(fp[0] + fh * 0.02, fp[1] - fh * 0.5, fh * 0.07, fh * 0.5); c.fillRect(fp[0] - fh * 0.12, fp[1] - fh * 0.9, fh * 0.24, fh * 0.42); c.beginPath(); c.arc(fp[0], fp[1] - fh * 0.96, fh * 0.07, 0, 6.2832); c.fill(); c.restore();
  return finish([L], { shadow: '#0a1022', high: '#ffd9a2', shAmt: 0.3, hiAmt: 0.2, contrast: 1.12, lift: 0.015, sat: 1.0, vig: 0.42, grain: 0.034, bloom: { threshold: 0.62, strength: 0.9, tint: [1, 0.84, 0.66] } }, false);
};
