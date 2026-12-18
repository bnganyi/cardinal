/* Scene: elevated interchange at dusk, long-exposure light trails. Violet in the sky, amber and red in the lanes. */
Img.scenes.interchange = function (W, H, o) {
  var port = H > W, u = Math.min(W, H) * (port ? 1.25 : 1), r = rng(o.seed || 21), L = cv(W, H), c = ctx2(L), hy = H * (port ? 0.5 : 0.52), i;
  c.fillStyle = lingrad(c, 0, 0, 0, hy, [[0, '#050823'], [0.45, '#17155a'], [0.8, '#5d3a8c'], [1, '#d17a96']]); c.fillRect(0, 0, W, H);
  c.save(); c.translate(W * 0.62, hy); c.scale(1, 0.38); c.fillStyle = radgrad(c, 0, 0, 0, W * 0.7, [[0, 'rgba(255,200,170,0.85)'], [0.2, 'rgba(230,130,160,0.4)'], [1, 'rgba(230,130,160,0)']]); c.fillRect(-W, -H * 3, W * 2, H * 6); c.restore();
  clouds(c, W, hy * 0.2, hy, 4, function (yn) { return [Math.round(lerp(60, 230, yn)), Math.round(lerp(60, 130, yn)), Math.round(lerp(150, 170, yn))]; }, 0.7, 0.5, 2.2, 8);
  /* far city */
  for (i = 0; i < 70; i++) { var bw = W * (0.012 + r() * 0.03), bh = H * (0.02 + Math.pow(r(), 2) * 0.16), bx = r() * W; c.fillStyle = mixh('#2a1f55', '#7a4a86', r() * 0.4); c.fillRect(bx, hy - bh, bw, bh + 6); for (var wy = hy - bh + 3; wy < hy - 2; wy += 5) if (r() < 0.35) { c.fillStyle = 'rgba(255,214,160,' + (0.3 + r() * 0.5) + ')'; c.fillRect(bx + r() * bw * 0.8, wy, 2, 2); } }
  c.fillStyle = lingrad(c, 0, hy - H * 0.12, 0, hy + 6, [[0, 'rgba(190,110,160,0)'], [1, 'rgba(190,110,160,0.45)']]); c.fillRect(0, hy - H * 0.12, W, H * 0.13);
  c.fillStyle = lingrad(c, 0, hy - 2, 0, H, [[0, '#3d2459'], [0.03, '#2a1850'], [0.11, '#180f38'], [0.34, '#0e0926'], [1, '#04040e']]); c.fillRect(0, hy - 2, W, H);
  function bez(p, t) { var m = 1 - t; return [m * m * m * p[0][0] + 3 * m * m * t * p[1][0] + 3 * m * t * t * p[2][0] + t * t * t * p[3][0], m * m * m * p[0][1] + 3 * m * m * t * p[1][1] + 3 * m * t * t * p[2][1] + t * t * t * p[3][1]]; }
  var roads = [
    { p: [[-W * 0.12, H * 1.02], [W * 0.18, H * 0.76], [W * 0.5, H * 0.64], [W * 0.92, hy + 10]], w0: W * (port ? 0.34 : 0.2) },
    { p: [[W * 1.15, H * 0.96], [W * 0.86, H * 0.74], [W * 0.62, H * 0.62], [W * 0.4, hy + 6]], w0: W * (port ? 0.3 : 0.17) },
    { p: [[-W * 0.1, H * 0.62], [W * 0.3, H * 0.54], [W * 0.7, H * 0.5], [W * 1.1, H * 0.5]], w0: W * 0.05, flat: true }
  ];
  roads.forEach(function (rd, ri) {
    var steps = 160, left = [], right = [], mid = [], s;
    for (s = 0; s <= steps; s++) { var t = s / steps, q = bez(rd.p, t), q2 = bez(rd.p, Math.min(1, t + 0.01)), dx = q2[0] - q[0], dy = q2[1] - q[1], dl = Math.hypot(dx, dy) || 1, nx = -dy / dl, ny = dx / dl, hw = rd.flat ? rd.w0 * (0.6 + t * 0.2) : lerp(rd.w0, 1, Math.pow(t, 0.55)); left.push([q[0] + nx * hw, q[1] + ny * hw * 0.9, hw]); right.push([q[0] - nx * hw, q[1] - ny * hw * 0.9, hw]); mid.push([q[0], q[1], hw, nx, ny]); }
    c.beginPath(); left.forEach(function (p, k) { k ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); for (s = steps; s >= 0; s--) c.lineTo(right[s][0], right[s][1]); c.closePath();
    c.fillStyle = lingrad(c, 0, hy, 0, H, [[0, '#1a1236'], [1, '#07071a']]); c.fill();
    if (!rd.flat) { for (s = 6; s < steps; s += 9) { var m = mid[s], pw = m[2] * 0.09 + 1; c.fillStyle = 'rgba(6,5,20,0.92)'; c.fillRect(m[0] - pw, m[1] + m[2] * 0.2, pw * 2, H); } }
    [left, right].forEach(function (edge, side) { c.strokeStyle = 'rgba(210,190,255,0.5)'; c.lineWidth = Math.max(1, u * 0.002); c.beginPath(); edge.forEach(function (p, k) { k ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); c.stroke(); for (s = 4; s < steps; s += 8) { var p = edge[s], rad = Math.max(1.5, p[2] * 0.06); c.fillStyle = radgrad(c, p[0], p[1], 0, rad * 4, [[0, 'rgba(255,226,170,0.95)'], [0.3, 'rgba(255,200,130,0.4)'], [1, 'rgba(255,200,130,0)']]); c.fillRect(p[0] - rad * 4, p[1] - rad * 4, rad * 8, rad * 8); } });
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
    var lanes = [-0.78, -0.5, -0.24, 0.24, 0.5, 0.78], li;
    for (li = 0; li < lanes.length; li++) {
      var cnt = rd.flat ? 3 : 6, tk, off = lanes[li], red = off > 0;
      for (tk = 0; tk < cnt; tk++) {
        var ta = r() * 0.8, tb = Math.min(1, ta + 0.1 + r() * 0.5), violet = r() < 0.1, col = violet ? '170,150,255' : red ? '255,58,76' : '255,214,150', w0 = u * (rd.flat ? 0.004 : 0.011 + r() * 0.009);
        c.beginPath(); for (s = Math.floor(ta * steps); s <= Math.floor(tb * steps); s++) { var m2 = mid[s], px = m2[0] + m2[3] * m2[2] * off, py = m2[1] + m2[4] * m2[2] * off * 0.9; s === Math.floor(ta * steps) ? c.moveTo(px, py) : c.lineTo(px, py); }
        var sm = mid[Math.floor((ta + tb) / 2 * steps)], wd = Math.max(0.8, w0 * (sm[2] / rd.w0) * 0.7 + 0.6);
        c.strokeStyle = 'rgba(' + col + ',0.07)'; c.lineWidth = wd * 4.5; c.stroke(); c.strokeStyle = 'rgba(' + col + ',0.2)'; c.lineWidth = wd * 2; c.stroke(); c.strokeStyle = 'rgba(255,250,240,' + (0.3 + r() * 0.3) + ')'; c.lineWidth = Math.max(0.7, wd * 0.6); c.stroke();
      }
    }
    c.restore();
  });
  return finish([L], { shadow: '#0a0c2c', high: '#ffd6b4', shAmt: 0.3, hiAmt: 0.12, contrast: 1.14, lift: 0.01, sat: 1.05, vig: 0.42, grain: 0.034, bloom: { threshold: 0.5, strength: 0.7, tint: [1, 0.82, 0.9] } }, false);
};
