/* Cardinal · Direction B · procedural "photographic" image system: core.
   No photographs exist yet. These plates are rendered from light, depth, haze, bloom and grade so that the
   layout, crops and transitions can be judged. Every plate is a swappable SLOT (see slots in app.js). */
var Img = { scenes: {} };
function rng(seed) { var a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
function lerp(a, b, t) { return a + (b - a) * t; }
function smooth(t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }
function hex(c) { return [parseInt(c.substr(1, 2), 16), parseInt(c.substr(3, 2), 16), parseInt(c.substr(5, 2), 16)]; }
function mix(c1, c2, t) { var a = hex(c1), b = hex(c2); return 'rgb(' + [0, 1, 2].map(function (i) { return Math.round(lerp(a[i], b[i], t)); }).join(',') + ')'; }
function mixh(c1, c2, t) { var a = hex(c1), b = hex(c2); return '#' + [0, 1, 2].map(function (i) { return ('0' + Math.round(lerp(a[i], b[i], t)).toString(16)).slice(-2); }).join(''); }
function rgba(c, a) { var k = hex(c); return 'rgba(' + k[0] + ',' + k[1] + ',' + k[2] + ',' + a + ')'; }
function cv(w, h) { var c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
function ctx2(c) { return c.getContext('2d', { willReadFrequently: true }); }
function lingrad(c, x0, y0, x1, y1, stops) { var g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g; }
function radgrad(c, x, y, r0, r1, stops) { var g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g; }
function pick(r, arr) { return arr[Math.floor(r() * arr.length)]; }

/* value-noise fbm on a small float grid, returned as Float32Array w*h in 0..1 */
function fbm(w, h, seed, fx, fy, oct) {
  var r = rng(seed), N = 128, lat = new Float32Array(N * N), i, x, y, o;
  for (i = 0; i < lat.length; i++) lat[i] = r();
  function vn(px, py) {
    var xi = Math.floor(px), yi = Math.floor(py), xf = px - xi, yf = py - yi;
    var u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
    function g(a, b) { return lat[((b & 127) << 7) + (a & 127)]; }
    return lerp(lerp(g(xi, yi), g(xi + 1, yi), u), lerp(g(xi, yi + 1), g(xi + 1, yi + 1), u), v);
  }
  var out = new Float32Array(w * h);
  for (y = 0; y < h; y++) for (x = 0; x < w; x++) {
    var a = 0.5, s = 0, f = 1, tot = 0;
    for (o = 0; o < oct; o++) { s += a * vn(x / w * fx * f + o * 17.3, y / h * fy * f + o * 5.1); tot += a; a *= 0.5; f *= 2; }
    out[y * w + x] = s / tot;
  }
  return out;
}
/* soft cloud streaks drawn into ctx between y0..y1. col(yNorm)-> [r,g,b], strength 0..1 */
function clouds(c, W, y0, y1, seed, col, strength, cover, fx, fy) {
  var nw = 300, nh = 70, n = fbm(nw, nh, seed, fx || 3, fy || 9, 5), t = cv(nw, nh), tc = t.getContext('2d'), im = tc.createImageData(nw, nh), d = im.data, x, y;
  for (y = 0; y < nh; y++) {
    var yn = y / nh, k = col(yn), edge = smooth(yn * 6) * smooth((1 - yn) * 3);
    for (x = 0; x < nw; x++) {
      var v = n[y * nw + x], a = smooth((v - cover) / 0.22) * edge * strength, i = (y * nw + x) * 4;
      d[i] = k[0]; d[i + 1] = k[1]; d[i + 2] = k[2]; d[i + 3] = a * 255;
    }
  }
  tc.putImageData(im, 0, 0);
  c.save(); c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high'; c.drawImage(t, 0, y0, W, y1 - y0); c.restore();
}
/* cheap blur by pyramid down/up */
function softCopy(src, k) {
  var w = src.width, h = src.height, a = cv(w / k, h / k), ac = a.getContext('2d');
  ac.imageSmoothingQuality = 'high'; ac.drawImage(src, 0, 0, a.width, a.height);
  var b = cv(w, h), bc = b.getContext('2d'); bc.imageSmoothingQuality = 'high'; bc.drawImage(a, 0, 0, w, h); return b;
}
/* bloom: threshold the plate, blur through a pyramid, return a transparent glow canvas (to be screened over) */
function bloom(srcCanvas, o) {
  var W = srcCanvas.width, H = srcCanvas.height, sw = Math.max(48, Math.round(W / 8)), sh = Math.round(sw * H / W);
  var s = cv(sw, sh), sc = ctx2(s); sc.imageSmoothingQuality = 'high'; sc.drawImage(srcCanvas, 0, 0, sw, sh);
  var im = sc.getImageData(0, 0, sw, sh), d = im.data, i, th = o.threshold, tint = o.tint || [1, 0.86, 0.74];
  for (i = 0; i < d.length; i += 4) {
    var l = (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) / 255, v = clamp((l - th) / (1 - th), 0, 1); v = v * v * (0.5 + 0.5 * v);
    d[i] = d[i] * v * tint[0]; d[i + 1] = d[i + 1] * v * tint[1]; d[i + 2] = d[i + 2] * v * tint[2]; d[i + 3] = 255;
  }
  sc.putImageData(im, 0, 0);
  var out = cv(W, H), oc = out.getContext('2d'); oc.globalCompositeOperation = 'lighter'; oc.imageSmoothingQuality = 'high';
  var cur = s, level, weights = o.weights || [0.5, 0.45, 0.4, 0.3];
  for (level = 0; level < weights.length; level++) {
    var nxt = cv(Math.max(4, cur.width / 2), Math.max(3, cur.height / 2)), nc = nxt.getContext('2d'); nc.imageSmoothingQuality = 'high'; nc.drawImage(cur, 0, 0, nxt.width, nxt.height);
    oc.globalAlpha = weights[level] * o.strength; oc.drawImage(nxt, 0, 0, W, H); cur = nxt;
  }
  return out;
}
/* colour grade + vignette + fine grain, in place. alpha-aware so it can be applied per layer */
function grade(c, o) {
  var W = c.width, H = c.height, x = ctx2(c), im = x.getImageData(0, 0, W, H), d = im.data;
  var sh = hex(o.shadow || '#09132a'), hi = hex(o.high || '#ffdcb0'), shA = o.shAmt == null ? 0.3 : o.shAmt, hiA = o.hiAmt == null ? 0.14 : o.hiAmt;
  var con = o.contrast || 1.1, lift = o.lift == null ? 0.02 : o.lift, sat = o.sat == null ? 1 : o.sat, expo = o.exposure || 1, vig = o.vig == null ? 0.38 : o.vig, grain = o.grain == null ? 0.03 : o.grain;
  var lut = new Float32Array(1024), i, p, t;
  for (i = 0; i < 1024; i++) { t = i / 1023; t = clamp(t * expo, 0, 1); p = t < 0.5 ? 0.5 * Math.pow(2 * t, con) : 1 - 0.5 * Math.pow(2 * (1 - t), con); lut[i] = lift + p * (1 - lift); }
  var cx = W * (o.vx == null ? 0.5 : o.vx), cy = H * 0.5, r = rng(99 + W), y, xx, k = 0;
  for (y = 0; y < H; y++) {
    var dy = (y - cy) / (H * 0.75);
    for (xx = 0; xx < W; xx++, k += 4) {
      if (d[k + 3] === 0) continue;
      var R = d[k] / 255, G = d[k + 1] / 255, B = d[k + 2] / 255, L = 0.2126 * R + 0.7152 * G + 0.0722 * B;
      R = L + (R - L) * sat; G = L + (G - L) * sat; B = L + (B - L) * sat;
      var sw = (1 - L); sw = sw * sw * shA; var hw = L * L * hiA;
      R += (sh[0] / 255 - R) * sw + (hi[0] / 255 - R) * hw; G += (sh[1] / 255 - G) * sw + (hi[1] / 255 - G) * hw; B += (sh[2] / 255 - B) * sw + (hi[2] / 255 - B) * hw;
      R = lut[clamp(R * 1023 | 0, 0, 1023)]; G = lut[clamp(G * 1023 | 0, 0, 1023)]; B = lut[clamp(B * 1023 | 0, 0, 1023)];
      var dx = (xx - cx) / (W * 0.75), v = 1 - vig * clamp(dx * dx + dy * dy, 0, 1.4), n = (r() - 0.5) * grain * (1.2 - L);
      d[k] = clamp((R * v + n) * 255, 0, 255); d[k + 1] = clamp((G * v + n) * 255, 0, 255); d[k + 2] = clamp((B * v + n) * 255, 0, 255);
    }
  }
  x.putImageData(im, 0, 0);
}
/* finish a scene: layers is [canvas,...] bottom to top. Returns {layers:[...], glow:canvas|null}. split=false merges to one canvas. */
function finish(layers, post, split) {
  var W = layers[0].width, H = layers[0].height, comp = cv(W, H), cc = ctx2(comp);
  layers.forEach(function (l) { cc.drawImage(l, 0, 0); });
  var glow = post.bloom ? bloom(comp, post.bloom) : null;
  layers.forEach(function (l) { grade(l, post); });
  if (!split) {
    var one = cv(W, H), oc = one.getContext('2d'); layers.forEach(function (l) { oc.drawImage(l, 0, 0); });
    if (glow) { oc.globalCompositeOperation = 'screen'; oc.drawImage(glow, 0, 0); }
    return { layers: [one], glow: null };
  }
  return { layers: layers, glow: glow };
}
Img.render = function (name, W, H, o) { var s = Img.scenes[name]; if (!s) throw new Error('no scene ' + name); return s(W, H, o || {}); };
