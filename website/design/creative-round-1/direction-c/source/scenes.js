/* Direction C · the scenes. Every object is abstract geometry. Nothing here depicts live data, a real screen or a customer. */
'use strict';
const PAL = {
  people:      { ramp: ['#1F5C69', '#3C8E9D', '#8FD0DC'], acc: '#0B7285', onMid: '#3C8E9D', hi: '#8FD0DC' },
  accord:      { ramp: ['#6B2057', '#B26F9E', '#E8BEDA'], acc: '#8E2B70', onMid: '#B26F9E', hi: '#E8BEDA' },
  connect:     { ramp: ['#3B3190', '#8075D8', '#C9C3F5'], acc: '#4F3FC9', onMid: '#8075D8', hi: '#C9C3F5' },
  trade:       { ramp: ['#6E5500', '#A8892A', '#E9D07E'], acc: '#8B6A00', onMid: '#997C1F', hi: '#E9D07E' },
  procurement: { ramp: ['#2E6120', '#5B8F4C', '#B2DBA3'], acc: '#3C7A2A', onMid: '#5B8F4C', hi: '#B2DBA3' }
};
const CRIM = '#BE2E4B';
const PKEYS = ['people', 'accord', 'connect', 'trade', 'procurement'];

/* ---- the five product objects, canonical size: radius about 2.8, height up to about 2.2 ---- */
function objPeople() {
  const [d, m, l] = PAL.people.ramp, P = [], dots = [];
  P.push(box(0, -.12, 0, 5.8, .12, 4.2, '#143A45', { noshadow: true, ground: true }));
  const link = (x0, z0, x1, z1) => seg(x0, z0, x1, z1, .14, 0, .1, d, { noshadow: true });
  // org connectors on the ground
  P.push(link(0, -1.5, 0, -.55), link(-1.5, -.55, 1.5, -.55), link(-1.5, -.55, -1.5, -.2), link(1.5, -.55, 1.5, -.2));
  P.push(link(-1.5, -.2, -1.5, .5), link(1.5, -.2, 1.5, .5), link(-2.35, .5, -.7, .5), link(.7, .5, 2.35, .5));
  [-2.35, -.7, .7, 2.35].forEach(x => P.push(link(x, .5, x, 1.3)));
  P.push(hexp(0, 0, -1.5, .62, 1.7, m, { id: 'root' }));
  P.push(hexp(-1.5, 0, -.2, .5, 1.05, m), hexp(1.5, 0, -.2, .5, 1.05, m));
  [[-2.35, .55], [-.7, .85], [.7, .65], [2.35, .95]].forEach(([x, h], i) => P.push(hexp(x, 0, 1.3, .42, h, l, { id: 'leaf' + i })));
  dots.push({ path: [[0, .2, -1.5], [0, .2, -.55], [-1.5, .2, -.55], [-1.5, .2, .5], [-2.35, .2, .5], [-2.35, .2, 1.3]], col: hx(PAL.people.hi), speed: .07, size: 4.5 });
  dots.push({ path: [[0, .2, -1.5], [0, .2, -.55], [1.5, .2, -.55], [1.5, .2, .5], [.7, .2, .5], [.7, .2, 1.3]], col: hx(PAL.people.hi), speed: .07, phase: .4, size: 4.5 });
  return { prisms: P, dots, fit: 3.7, ring: 3.3 };
}
function objAccord(scale = 1) {
  const [d, m, l] = PAL.accord.ramp, P = [];
  const W = [4.4, 3.9, 3.4], D = [2.9, 2.55, 2.2], Y = [0, .78, 1.56];
  P.push(box(0, 0, 0, W[0], .2, D[0], d, { id: 'p0' }));
  for (let lv = 0; lv < 2; lv++) for (const sx of [-1, 1]) for (const sz of [-1, 1])
    P.push(box(sx * (W[lv + 1] / 2 - .22), Y[lv] + .2, sz * (D[lv + 1] / 2 - .22), .16, .58, .16, l, { noshadow: true }));
  P.push(box(0, Y[1], 0, W[1], .2, D[1], mix(hx(d), hx(m), .55), { id: 'p1' }));
  P.push(box(0, Y[2], 0, W[2], .2, D[2], m, { id: 'p2' }));
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) P.push(box(sx * (W[2] / 2 - .22), Y[2] + .2, sz * (D[2] / 2 - .22), .16, .5, .16, l, { noshadow: true, id: 'tp' }));
  P.push(box(0, Y[2] + .2, 0, 1.1, 1.0, .9, l, { id: 'core' }));
  P.push(box(-1.0, Y[2] + .2, .35, .5, .45, .5, mix(hx(m), hx(l), .5), { id: 'c2' }), box(.95, Y[2] + .2, -.4, .4, .3, .4, mix(hx(m), hx(l), .35), { id: 'c3' }));
  return { prisms: P, fit: 3.7, ring: 3.3 };
}
function objConnect() {
  const [d, m, l] = PAL.connect.ramp, P = [], dots = [];
  P.push(box(0, -.12, 0, 6, .12, 3.6, '#232060', { noshadow: true, ground: true }));
  const zs = [-1.15, 0, 1.15], xin = -2.35, xm = -.55, xj = .55, xh = 1.9;
  zs.forEach((z, i) => {
    P.push(box(xin, 0, z, .5, .5 + i * .1, .5, m, { id: 'in' + i }));
    P.push(seg(xin + .3, z, xm, z, .16, 0, .1, l, { noshadow: true }));
    P.push(seg(xm, z, xj, 0, .16, 0, .1, l, { noshadow: true }));
    dots.push({ path: [[xin + .3, .18, z], [xm, .18, z], [xj, .18, 0], [xh - .6, .18, 0]], col: hx(PAL.connect.hi), speed: .075, phase: i * .31, size: 4.5 });
    dots.push({ path: [[xin + .3, .18, z], [xm, .18, z], [xj, .18, 0], [xh - .6, .18, 0]], col: hx(PAL.connect.hi), speed: .075, phase: i * .31 + .5, size: 3.5 });
  });
  P.push(seg(xj, 0, xh - .5, 0, .2, 0, .1, l, { noshadow: true }));
  P.push(box(xh, 0, 0, 1.15, 1.35, 1.15, m, { id: 'hub' }), box(xh, 1.35, 0, .75, .3, .75, l, { id: 'hubtop' }));
  return { prisms: P, dots, fit: 3.7, ring: 3.35 };
}
function objTrade() {
  const [d, m, l] = PAL.trade.ramp, P = [], lines = [];
  P.push(box(0, -.12, 0, 5.2, .12, 3.8, '#3D3000', { noshadow: true, ground: true }));
  const H = [[.5, .9, .6, .7], [.8, .5, 1.1, .55], [.6, .75, .5, .95]];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) {
    const x = (c - 1.5) * 1.12, z = (r - 1) * 1.12; if (r === 1 && c === 2) continue;
    P.push(box(x, 0, z, .86, H[r][c], .86, (r + c) % 3 === 0 ? m : mix(hx(d), hx(m), .6), { id: 'c' + r + c }));
  }
  const gx = .56, gz = 0; // slot of the moving unit
  const sq = [[-.43, -.43], [.43, -.43], [.43, .43], [-.43, .43]].map(q => [gx + q[0], .01, gz + q[1]]);
  sq.forEach((a, i) => lines.push({ a, b: sq[(i + 1) % 4], col: hx(PAL.trade.hi), al: .55 }));
  sq.forEach(a => lines.push({ a, b: [a[0], 1.9, a[2]], col: hx(PAL.trade.hi), al: .14, dash: [2, 5] }));
  P.push(box(gx, 0, gz, .86, 1.0, .86, l, { id: 'mover' }));
  return { prisms: P, lines, fit: 3.5, ring: 3.2 };
}
function objProcurement() {
  const [d, m, l] = PAL.procurement.ramp, P = [];
  P.push(box(0, -.12, 0, 6.1, .12, 3.6, '#1C3D13', { noshadow: true, ground: true }));
  // two keyed halves of one block; B slides to engage
  P.push(box(-1.0, 0, 0, 2.4, 1.0, 2.4, m, { id: 'a1' }), box(.6, 0, -.7, .8, 1.0, 1.0, m, { id: 'a2' }));
  P.push(box(1.6, 0, 0, 1.2, 1.0, 2.4, l, { id: 'b1' }), box(.6, 0, .6, .8, 1.0, 1.2, l, { id: 'b2' }));
  P.push(box(-1.0, 1.0, 0, 2.4, .14, 2.4, d, { id: 'a3', edge: 'rgba(255,255,255,.4)' }));
  P.push(box(.1, 1.34, 0, 3.4, .12, .6, m, { id: 'span' }));
  P.push(box(-2.6, 0, 1.3, .4, 2.0, .4, d, { id: 'col1' }), box(2.6, 0, -1.3, .4, 1.5, .4, d, { id: 'col2' }));
  return { prisms: P, fit: 3.9, ring: 3.5 };
}
const OBJ = { people: objPeople, accord: objAccord, connect: objConnect, trade: objTrade, procurement: objProcurement };

function animProduct(key) {
  return (S, t) => {
    const g = id => S.prisms.filter(p => p.o.id === id);
    if (key === 'accord') { g('p2').forEach(p => setOff(p, 0, .08 * Math.sin(t * .9), 0)); g('tp').forEach(p => setOff(p, 0, .08 * Math.sin(t * .9), 0)); g('core').forEach(p => setOff(p, 0, .08 * Math.sin(t * .9) + .1 + .12 * Math.sin(t * .9 + .8), 0)); g('c2').forEach(p => setOff(p, 0, .08 * Math.sin(t * .9) + .06 * Math.sin(t * 1.3), 0)); g('c3').forEach(p => setOff(p, 0, .08 * Math.sin(t * .9) + .06 * Math.sin(t * 1.1 + 2), 0)); }
    if (key === 'trade') { g('mover').forEach(p => setOff(p, 0, .55 + .4 * Math.sin(t * 1.1), 0)); }
    if (key === 'procurement') { const s = .5 + .5 * Math.sin(t * .8); g('b1').concat(g('b2')).forEach(p => setOff(p, .5 * s, 0, 0)); g('span').forEach(p => setOff(p, 0, .1 * Math.sin(t * .9), 0)); }
    if (key === 'people') { g('root').forEach(p => setOff(p, 0, .06 * Math.sin(t * 1.2), 0)); }
    if (key === 'connect') { g('hubtop').forEach(p => setOff(p, 0, .06 * Math.sin(t * 1.3), 0)); }
  };
}
function productDef(key, extra) {
  return Object.assign({ fill: 1.0, yaw: { people: -.5, accord: -.62, connect: -.45, trade: -.6, procurement: -.55 }[key], build: OBJ[key], anim: animProduct(key), pointer: .3 }, extra || {});
}

/* ---- hero: the connected family around the open A ---- */
const A_BARS = [[[22.58, 79], [33.37, 79], [55.72, 21], [44.28, 21]], [[66.63, 79], [77.42, 79], [55.72, 21], [44.28, 21]]];
function openA(scale, depth, col, y0) {
  const poly = b => b.map(p => [(p[0] - 50) / 10 * scale, (79 - p[1]) / 10 * scale + y0]);
  return A_BARS.map(b => prismXY(poly(b), -depth / 2, depth / 2, col, { edge: 'rgba(255,255,255,.45)' }));
}
function heroBuild() {
  const P = [], lines = [], dots = [], R = 4.6, ang = i => (-90 + 72 * ((i + 2) % 5) + 46) * Math.PI / 180;
  const sc = .64, pos = PKEYS.map((k, i) => [Math.cos(ang(i)) * R, Math.sin(ang(i)) * R]);
  PKEYS.forEach((k, i) => {
    const o = OBJ[k]().prisms.filter(p => !p.o.ground);
    P.push(...xf(o, { s: sc, x: pos[i][0], z: pos[i][1], ry: -ang(i) + Math.PI / 2 + .3 }));
  });
  P.push(...openA(.78, .62, CRIM, 0).map(p => { p.o.id = 'hub'; return p; }));
  const hubPts = [[0, .02, 0]]; pos.forEach((p, i) => {
    const a = [0, .03, 0], b = [p[0], .03, p[1]], key = PKEYS[i];
    lines.push({ a, b, col: hx(PAL[key].hi), al: .5, w: 1 });
    const q = pos[(i + 1) % 5]; lines.push({ a: b, b: [q[0], .03, q[1]], col: hx(PAL[key].hi), al: .26 });
    dots.push({ path: [a, b], col: hx(PAL[key].hi), speed: .085, phase: i * .21, size: 5 });
    dots.push({ path: [b, [q[0], .03, q[1]]], col: hx(PAL[key].hi), speed: .06, phase: i * .17 + .3, size: 3.6 });
  });
  return { prisms: P, lines, dots, fit: 6.3, ring: 5.9, ring2: 2.9 };
}
function animHero(S, t) {
  S.prisms.forEach(p => { if (p.o.id === 'hub') setOff(p, 0, .06 * Math.sin(t * .9), 0); });
}

/* ---- about: five connected planes on Mist ---- */
function aboutBuild() {
  const P = [], lines = [];
  const cols = PKEYS.map(k => hx(PAL[k].acc));
  const poly = [[-2.4, -1.5], [2.4, -1.5], [2.4, 1.5], [-2.4, 1.5]];
  cols.forEach((c, i) => {
    const q = prismXZ(poly, 0, .07, c, { alpha: .88, noshadow: i % 2 === 1, edge: 'rgba(11,22,40,.5)' });
    const [fx] = xf([q], { y: .55 + i * .62, ry: (i - 2) * .27, rx: (i % 2 ? .04 : -.04) });
    P.push(fx);
  });
  const corner = i => { const a = (i - 2) * .27, c = Math.cos(a), s = Math.sin(a), x = 2.4, z = -1.5; return [x * c + z * s, .55 + i * .62 + .035, -x * s + z * c]; };
  for (let i = 0; i < 4; i++) lines.push({ a: corner(i), b: corner(i + 1), col: [11, 22, 40], al: .45 });
  lines.push({ a: [0, 0, 0], b: [0, 4.2, 0], col: [11, 22, 40], al: .25, dash: [2, 5] });
  const A = openA(.34, .22, '#B51232', 3.75).map(p => { p.o.id = 'crown'; p.o.edge = 'rgba(11,22,40,.5)'; return p; });
  P.push(...A);
  return { prisms: P, lines, dots: [], fit: 5.5, ring: 3.4 };
}
function animAbout(S, t) { S.prisms.forEach(p => { if (p.o.id === 'crown') setOff(p, 0, .08 * Math.sin(t * 1), 0); }); }

/* ---- accord group studies ---- */
function gGovern() {
  const [d, m, l] = PAL.accord.ramp, P = [];
  const cs = [d, mix(hx(d), hx(m), .5), m, l];
  cs.forEach((c, i) => P.push(box(i * .42 - .6, i * .44, -i * .2, 3.1, .34, 2.1, c, { id: 'g' + i })));
  return { prisms: P, fit: 2.75, ring: 2.5 };
}
function gAccount() {
  const [d, m, l] = PAL.accord.ramp, P = [];
  [[-1.5, 1.7, d], [0, 1.15, m], [1.5, .72, l]].forEach(([x, h, c], i) => P.push(box(x, 0, -.35, 1.05, h, 1.05, c, { id: 'v' + i })));
  P.push(box(0, 0, 1.3, 3.6, .08, .9, '#F3F6FA', { id: 'sheet', edge: 'rgba(255,255,255,.7)' }));
  return { prisms: P, fit: 2.75, ring: 2.5 };
}
function gInvest() {
  const [d, m, l] = PAL.accord.ramp, P = [], dots = [];
  P.push(box(-1.7, 0, .6, 1.4, .22, 1.4, d, { id: 'i0' }), box(0, 0, 0, 1.0, .9, 1.0, m, { id: 'i1' }), box(1.75, 0, -.6, 1.1, 1.7, 1.1, l, { id: 'i2' }));
  P.push(seg(-1.0, .6, -.5, 0, .14, 0, .08, d, { noshadow: true }), seg(.5, 0, 1.2, -.6, .14, 0, .08, m, { noshadow: true }));
  [[-2.4, -.9], [-.9, -1.1], [.2, 1.2], [1.3, .9], [2.5, .9]].forEach((q, i) => P.push(box(q[0], 0, q[1], .26, .26, .26, mix(hx(m), hx(l), .4), { noshadow: true, id: 'n' + i })));
  dots.push({ path: [[-1.0, .15, .6], [-.5, .15, 0], [.5, .15, 0], [1.2, .15, -.6]], col: hx(PAL.accord.hi), speed: .08, size: 4 });
  return { prisms: P, dots, fit: 2.95, ring: 2.7 };
}

const SCENES = {
  hero: { build: heroBuild, anim: animHero, yaw: .55, pitch: 36, pointer: .4, fill: .9 },
  people: productDef('people'), accord: productDef('accord'), connect: productDef('connect'), trade: productDef('trade'), procurement: productDef('procurement'),
  accordHero: productDef('accord', { yaw: -.5, pitch: 28, fill: .98 }),
  about: { build: aboutBuild, anim: animAbout, yaw: -.5, pitch: 24, light: true, pointer: .3, fill: .96, noShadow: true, dy: .17 },
  gGovern: { fill: 1.0, build: gGovern, yaw: -.6, pitch: 30, anim(S, t) { S.prisms.forEach((p, i) => setOff(p, 0, .05 * Math.sin(t * .9 + i * .7), 0)); } },
  gAccount: { fill: 1.0, build: gAccount, yaw: -.5, pitch: 30, anim(S, t) { S.prisms.forEach(p => { if (/^v/.test(p.o.id || '')) setOff(p, 0, .06 * Math.sin(t + (p.c[0])), 0); }); } },
  gInvest: { fill: 1.0, build: gInvest, yaw: -.5, pitch: 30, anim(S, t) { S.prisms.forEach(p => { if (/^i/.test(p.o.id || '')) setOff(p, 0, .05 * Math.sin(t * 1.1 + p.c[0]), 0); }); } }
};
