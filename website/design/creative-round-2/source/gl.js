/* Cardinal creative round 2: opening renderer.
   One WebGL2 context. Geometry is extruded, bevelled convex polygons taken from the open A's own legs
   (identity geometry: two sheared parallelograms in a 100 box). Material: polished dark glass/metal lit by a
   procedural studio environment (soft box, strip light) plus one restrained crimson light. No grid, no cubes. */
(function () {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, t) => a + (b - a) * t;
  /* ---------- identity geometry ---------- */
  const A_L = [[22.58, 79], [33.37, 79], [55.72, 21], [44.28, 21]];
  const A_R = [[66.63, 79], [77.42, 79], [55.72, 21], [44.28, 21]];
  const W = ([x, y]) => [(x - 50) / 20, (50 - y) / 20];            // world: A is 2.9 high, y up
  const LEG_ANGLE = Math.atan2(22.35, 58);                         // 21.07 deg from vertical: the A's leg edge
  /* ---------- matrices (column-major) ---------- */
  const mul = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s } return o };
  const MT = (x, y, z) => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1];
  const MS = (x, y, z) => [x, 0, 0, 0, 0, y, 0, 0, 0, 0, z, 0, 0, 0, 0, 1];
  const MRY = a => { const c = Math.cos(a), s = Math.sin(a); return [c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1] };
  const MRX = a => { const c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1] };
  const MRZ = a => { const c = Math.cos(a), s = Math.sin(a); return [c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1] };
  function persp(fov, asp, n, f) { const t = 1 / Math.tan(fov / 2), m = new Array(16).fill(0); m[0] = t / asp; m[5] = t; m[10] = (f + n) / (n - f); m[11] = -1; m[14] = 2 * f * n / (n - f); return m }
  function look(e, c) {
    let f = [c[0] - e[0], c[1] - e[1], c[2] - e[2]]; let l = Math.hypot(...f); f = f.map(v => v / l);
    let s = [-f[2], 0, f[0]]; l = Math.hypot(...s); s = s.map(v => v / l);
    const u = [s[1] * f[2] - s[2] * f[1], s[2] * f[0] - s[0] * f[2], s[0] * f[1] - s[1] * f[0]];
    const d = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    return [s[0], u[0], -f[0], 0, s[1], u[1], -f[1], 0, s[2], u[2], -f[2], 0, -d(s, e), -d(u, e), d(f, e), 1];
  }
  const xf = (m, p) => { const x = p[0], y = p[1], z = p[2]; return [m[0] * x + m[4] * y + m[8] * z + m[12], m[1] * x + m[5] * y + m[9] * z + m[13], m[2] * x + m[6] * y + m[10] * z + m[14], m[3] * x + m[7] * y + m[11] * z + m[15]] };

  /* ---------- extruded convex polygon with a chamfer: pos(3) normal(3) edge(1) ---------- */
  function extrude(poly, depth, bev) {
    let area = 0; for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length]; area += a[0] * b[1] - b[0] * a[1] } if (area < 0) poly = poly.slice().reverse();
    const n = poly.length, en = [];
    for (let i = 0; i < n; i++) { const a = poly[i], b = poly[(i + 1) % n]; const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); en.push([dy / l, -dx / l]) }   // outward normals (CCW)
    const Q = []; for (let i = 0; i < n; i++) {
      const p = (i + n - 1) % n, n1 = en[p], n2 = en[i]; const a = poly[i];
      // intersection of lines offset inward by bev along edges p and i, both passing near vertex i
      const d1 = [a[0] - n1[0] * bev, a[1] - n1[1] * bev], d2 = [a[0] - n2[0] * bev, a[1] - n2[1] * bev];
      const t1 = [-n1[1], n1[0]], t2 = [-n2[1], n2[0]];
      const den = t1[0] * t2[1] - t1[1] * t2[0]; const s = ((d2[0] - d1[0]) * t2[1] - (d2[1] - d1[1]) * t2[0]) / den;
      Q.push([d1[0] + t1[0] * s, d1[1] + t1[1] * s]);
    }
    const h = depth / 2, v = []; const P = (p, z, nn, e) => v.push(p[0], p[1], z, nn[0], nn[1], nn[2], e);
    const tri = (a, b, c, nn, e) => {
      const u = [b[0][0] - a[0][0], b[0][1] - a[0][1], b[1] - a[1]], w = [c[0][0] - a[0][0], c[0][1] - a[0][1], c[1] - a[1]];
      const cr = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
      if (cr[0] * nn[0] + cr[1] * nn[1] + cr[2] * nn[2] < 0) { const t = b; b = c; c = t }
      P(a[0], a[1], nn, e); P(b[0], b[1], nn, e); P(c[0], c[1], nn, e) };
    const quad = (a, b, c, d, nn, e) => { tri(a, b, c, nn, e); tri(a, c, d, nn, e) };
    // front / back faces (fan)
    for (let i = 1; i < n - 1; i++) {
      tri([Q[0], h], [Q[i], h], [Q[i + 1], h], [0, 0, 1], 0);
      tri([Q[0], -h], [Q[i + 1], -h], [Q[i], -h], [0, 0, -1], 0);
    }
    for (let i = 0; i < n; i++) {
      const j = (i + 1) % n, nx = en[i][0], ny = en[i][1], r = Math.SQRT1_2;
      // outer side (between the two chamfers)
      quad([poly[i], h - bev], [poly[j], h - bev], [poly[j], -(h - bev)], [poly[i], -(h - bev)], [nx, ny, 0], 0);
      // front chamfer
      quad([Q[i], h], [Q[j], h], [poly[j], h - bev], [poly[i], h - bev], [nx * r, ny * r, r], 1);
      // back chamfer
      quad([Q[j], -h], [Q[i], -h], [poly[i], -(h - bev)], [poly[j], -(h - bev)], [nx * r, ny * r, -r], 1);
    }
    return new Float32Array(v);
  }
  // quad helper arg shape: ([xy, z], ...) -> convert
  const _tri = null;

  /* ---------- shaders ---------- */
  const VS = `#version 300 es
in vec3 aP;in vec3 aN;in float aE;
uniform mat4 uVP,uM;uniform float uMir,uFloorY;uniform vec2 uTr;
out vec3 vW;out vec3 vN;out float vE;
void main(){vec4 w=uM*vec4(aP,1.);vec3 n=mat3(uM)*aN;
 if(uMir<0.){w.y=2.*uFloorY-w.y;n.y=-n.y;}
 vW=w.xyz;vN=n;vE=aE;vec4 p=uVP*w;p.xy+=uTr*p.w;gl_Position=p;}`;
  const FS = `#version 300 es
precision highp float;
in vec3 vW;in vec3 vN;in float vE;
uniform vec3 uCam,uBase,uK,uS,uCP,uCC,uFog;
uniform float uKI,uSI,uCA,uFogN,uFogF,uMir,uFloorY,uMF,uAlpha,uEdge,uSpec,uAmbient;
out vec4 o;
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 env(vec3 r){
 float h=r.y*.5+.5;
 vec3 c=mix(vec3(.012,.020,.038),vec3(.07,.10,.17),smoothstep(.1,.95,h));
 vec3 K=normalize(uK);float kd=max(dot(r,K),0.);
 float soft=pow(kd,14.)*.5+pow(kd,60.)*.9+pow(kd,420.)*3.2;
 vec3 S=normalize(uS);float sd=dot(normalize(vec3(r.x,.0,r.z)+1e-4),normalize(vec3(S.x,0.,S.z)));
 float strip=smoothstep(.972,.992,sd)*smoothstep(-.3,.25,r.y)*(1.-smoothstep(.55,.95,r.y));
 float sh=pow(max(dot(r,normalize(vec3(-.28,.34,.9))),0.),7.)*.5;
 return c+vec3(.40,.54,.82)*sh*uKI+vec3(.80,.88,1.)*soft*uKI+vec3(.74,.84,1.)*strip*uSI;}
void main(){
 vec3 N=normalize(vN);vec3 V=normalize(uCam-vW);
 float isFace=step(.9,abs(N.z))*(1.-vE);
 N=normalize(N+isFace*vec3(vW.x*.15,vW.y*.085+(vW.x*.03),0.)*sign(N.z));
 float nv=clamp(dot(N,V),0.,1.);
 float F=.04+.96*pow(1.-nv,5.);
 vec3 R=reflect(-V,N);
 vec3 re=env(R);
 vec3 K=normalize(uK);
 float dif=max(dot(N,K),0.);
 vec3 col=uBase*(uAmbient+.55*dif)+re*(.30+1.35*F)*uSpec;
 // lit chamfer: the edge light that makes the form read
 float eg=pow(max(dot(N,normalize(K+V)),0.),6.);
 col+=vE*uEdge*(.10+.55*eg)*vec3(.62,.78,1.);
 // one crimson light
 vec3 Lc=uCP-vW;float d=length(Lc);Lc/=d;float att=1./(1.+d*d*uCA);
 col+=uCC*(max(dot(N,Lc),0.)*att*.75+pow(max(dot(N,normalize(Lc+V)),0.),48.)*att*1.6+vE*att*.5);
 float dist=length(uCam-vW);col=mix(col,uFog,clamp((dist-uFogN)/(uFogF-uFogN),0.,1.));
 float a=uAlpha;
 if(uMir<0.){float depth=max(uFloorY-vW.y,0.);a*=exp(-depth*uMF)*.55;}
 col+=(hash(gl_FragCoord.xy)-.5)/200.;
 o=vec4(max(col,0.)*a,a);}`;
  const FLVS = `#version 300 es
in vec3 aP;uniform mat4 uVP;uniform vec2 uTr;out vec3 vW;
void main(){vW=aP;vec4 p=uVP*vec4(aP,1.);p.xy+=uTr*p.w;gl_Position=p;}`;
  const FLFS = `#version 300 es
precision highp float;
in vec3 vW;uniform vec3 uCtr,uCC,uBg,uCamF;uniform float uPool,uCrim,uAlpha;out vec4 o;
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){
 vec2 d=vW.xz-uCtr.xz;float r2=dot(d,d);
 float pool=exp(-r2/9.)*uPool;
 float cr=exp(-dot(d-vec2(0.,.1),d-vec2(0.,.1))/1.6)*uCrim;
 float far=smoothstep(14.,48.,length(vW.xz-uCamF.xz));
 vec3 c=vec3(.045,.07,.12)*pool*1.6+uCC*cr*.5+uBg*.0;
 float a=clamp((pool*.55+cr*.45+.0)*(1.-far)*uAlpha,0.,1.);
 c+=(hash(gl_FragCoord.xy)-.5)/220.;
 o=vec4(max(c,0.)*a/max(a,.001),a);}`;
  const GVS = `#version 300 es
in vec2 aP;out vec2 vP;void main(){vP=aP;gl_Position=vec4(aP,0.,1.);}`;
  const GFS = `#version 300 es
precision highp float;
in vec2 vP;uniform vec2 uC,uAsp;uniform vec3 uCol;uniform float uR,uI,uAlpha;out vec4 o;
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 d=(vP-uC)*uAsp;float g=exp(-dot(d,d)/(uR*uR));float a=clamp(g*uI*uAlpha,0.,1.);
 vec3 c=uCol+(hash(gl_FragCoord.xy)-.5)/160.;o=vec4(c*a,a);}`;

  function compile(gl, vs, fs) {
    const p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); gl.attachShader(p, sh) }
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); return p;
  }
  const uni = (gl, p, names) => { const o = {}; names.forEach(n => o[n] = gl.getUniformLocation(p, n)); return o };

  /* ---------- scene library: three characters, same material ---------- */
  const legs = (depth, bev, off) => [
    { shape: 'L', m: MT(0, 0, -off) }, { shape: 'R', m: MT(0, 0, off) }];
  /* returns {items:[{shape,m}], eye, target, fov, light:{K,S,I..}, crimson:{pos,col,att}, glow, floor} for a canvas of w x h at time t */
  function sceneFor(opening, o) {
    const asp = o.w / o.h, ph = o.phone, px = o.px || 0, py = o.py || 0;           // pointer -1..1
    const t = o.t || 0;
    const S = { floorY: -1.45, fogCol: [.043, .086, .157], base: [.016, .028, .055], items: [], lights: {} };
    const wob = Math.sin(t * .00035) * .018;
    if (opening === 'b1') {
      // SCULPTURE: the complete open A, a single quiet object, three-quarter on a polished floor
      const yaw = (ph ? -.30 : -.44) + px * .05 + wob;
      S.items = [{ shape: 'L', m: mul(MRY(yaw), MT(0, 0, -.045)) }, { shape: 'R', m: mul(MRY(yaw), MT(0, 0, .045)) }];
      S.height = 2.9; S.fov = .42; S.eyeY = .55; S.target = [0, -.02, 0]; S.dist = null;
      S.K = [-.42 + px * .35, .52 + py * .18, .80]; S.KI = 1.25; S.S = [.95, 0, .30]; S.SI = .9;
      S.crimson = { pos: [.02, .98, -.12], col: [.92, .12, .27], att: 2.4 }; S.floorOn = 1; S.mf = .85;
      S.glow = { y: .62, r: .30, i: .26, col: [.80, .09, .22] };
      S.edge = 1.0; S.spec = 1.0;
    } else if (opening === 'b2') {
      // CLOSE-UP: the A is a landscape of light; only its edges and the opening are lit
      const yaw = -.20 + px * .04 + wob * .6;
      S.items = [{ shape: 'L', m: mul(MRY(yaw), MT(0, 0, -.05)) }, { shape: 'R', m: mul(MRY(yaw), MT(0, 0, .05)) }];
      S.height = ph ? 6.6 : 5.6; S.fov = .34; S.eyeY = .0; S.target = [0, -.12, 0];
      S.K = [.70 + px * .5, .40 + py * .25, .60]; S.KI = 1.05; S.S = [-.9, 0, .40]; S.SI = .55;
      S.crimson = { pos: [0, .55, -.35], col: [.95, .10, .26], att: 3.2 }; S.floorOn = 0; S.mf = 1;
      S.glow = { y: .72, r: .38, i: .30, col: [.80, .09, .22] };
      S.edge = 1.5; S.spec = .85; S.base = [.010, .018, .038];
    } else {
      // ARCHITECTURE: a procession of A-frames in perspective; the nearest crops past the viewport
      const N = ph ? 7 : 9, sp = 1.05;
      const yaw = px * .035 + wob * .5;
      for (let i = 0; i < N; i++) {
        const z = -i * sp, s = 1;
        const m = mul(MRY(yaw), MT(0, 0, z));
        S.items.push({ shape: 'PL', m }, { shape: 'PR', m, k: i });
      }
      S.height = 2.9; S.fov = .72; S.eyeY = -.45; S.target = [0, .05, -4.6]; S.camZ = 3.6;
      S.K = [-.30 + px * .3, .55, .75]; S.KI = .95; S.S = [.9, 0, .25]; S.SI = .6;
      S.crimson = { pos: [0, .25, -(N - 1) * sp - .3], col: [.95, .11, .27], att: .07 }; S.floorOn = 1; S.mf = 1.1;
      S.glow = { y: .30, r: .20, i: .36, col: [.90, .10, .25] };
      S.edge = 1.1; S.spec = .95; S.fogN = 5; S.fogF = 14; S.base = [.014, .024, .048];
    }
    return S;
  }

  class OpeningRenderer {
    constructor(canvas) {
      const gl = canvas.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: true, powerPreference: 'high-performance' });
      if (!gl) throw new Error('no webgl2');
      this.cv = canvas; this.gl = gl;
      this.pm = compile(gl, VS, FS); this.pf = compile(gl, FLVS, FLFS); this.pg = compile(gl, GVS, GFS);
      this.um = uni(gl, this.pm, ['uVP', 'uM', 'uMir', 'uFloorY', 'uTr', 'uCam', 'uBase', 'uK', 'uS', 'uCP', 'uCC', 'uFog', 'uKI', 'uSI', 'uCA', 'uFogN', 'uFogF', 'uMF', 'uAlpha', 'uEdge', 'uSpec', 'uAmbient']);
      this.uf = uni(gl, this.pf, ['uVP', 'uTr', 'uCtr', 'uCC', 'uBg', 'uCamF', 'uPool', 'uCrim', 'uAlpha']);
      this.ug = uni(gl, this.pg, ['uC', 'uAsp', 'uCol', 'uR', 'uI', 'uAlpha']);
      const mk = (data) => { const vao = gl.createVertexArray(); gl.bindVertexArray(vao); const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); const loc = (n) => gl.getAttribLocation(this.pm, n); gl.enableVertexAttribArray(loc('aP')); gl.vertexAttribPointer(loc('aP'), 3, gl.FLOAT, false, 28, 0); gl.enableVertexAttribArray(loc('aN')); gl.vertexAttribPointer(loc('aN'), 3, gl.FLOAT, false, 28, 12); gl.enableVertexAttribArray(loc('aE')); gl.vertexAttribPointer(loc('aE'), 1, gl.FLOAT, false, 28, 24); return { vao, n: data.length / 7 } };
      const L = A_L.map(W), R = A_R.map(W);
      this.shapes = {
        L: mk(extrude(L, .62, .085)), R: mk(extrude(R, .62, .085)),
        PL: mk(extrude(L, .16, .03)), PR: mk(extrude(R, .16, .03)),
      };
      // floor + glow quads
      const fl = new Float32Array([-60, 0, -60, 60, 0, -60, 60, 0, 60, -60, 0, -60, 60, 0, 60, -60, 0, 60]);
      this.fvao = gl.createVertexArray(); gl.bindVertexArray(this.fvao); const fb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, fb); gl.bufferData(gl.ARRAY_BUFFER, fl, gl.STATIC_DRAW);
      const fa = gl.getAttribLocation(this.pf, 'aP'); gl.enableVertexAttribArray(fa); gl.vertexAttribPointer(fa, 3, gl.FLOAT, false, 0, 0);
      this.gvao = gl.createVertexArray(); gl.bindVertexArray(this.gvao); const gb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, gb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1]), gl.STATIC_DRAW);
      const ga = gl.getAttribLocation(this.pg, 'aP'); gl.enableVertexAttribArray(ga); gl.vertexAttribPointer(ga, 2, gl.FLOAT, false, 0, 0);
      gl.bindVertexArray(null);
    }
    /* camera for a scene: places the subject at anchor (px in css space) with height `size` css px */
    camera(S, w, h, o) {
      const fov = S.fov, asp = w / h;
      const dist = o.dist || (S.height / (o.size / o.cssH * 2 * Math.tan(fov / 2)));
      const target = S.target.slice(); const eye = [target[0] + Math.sin(o.yaw || 0) * dist * .0, S.eyeY, (S.camZ != null ? S.camZ : target[2] + dist)];
      const V = look(eye, target), P = persp(fov, asp, .5, 120);
      // NDC translation so the subject centre lands on the anchor
      const tr = [(o.ax / o.cssW) * 2 - 1, 1 - (o.ay / o.cssH) * 2];
      const c0 = xf(mul(P, V), [S.target[0], S.target[1], S.target[2]]); const ndc = [c0[0] / c0[3], c0[1] / c0[3]];
      return { VP: mul(P, V), eye, tr: [tr[0] - ndc[0], tr[1] - ndc[1]], dist };
    }
    draw(opening, o) {
      const gl = this.gl, w = this.cv.width, h = this.cv.height;
      const S = sceneFor(opening, { w, h, phone: o.phone, px: o.px, py: o.py, t: o.t });
      const cam = this.camera(S, w, h, o);
      this.last = { S, cam, o };
      gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.DEPTH_TEST);
      const fade = o.fade == null ? 1 : o.fade;                     // whole-scene alpha (scroll)
      // crimson bloom behind the A (the single restrained accent), in screen space
      const g = S.glow; const apex = xf(cam.VP, [0, 1.0 + (g.y - .6) * .6, -.1]);
      gl.useProgram(this.pg); gl.bindVertexArray(this.gvao);
      const gx = apex[0] / apex[3] + cam.tr[0], gy = apex[1] / apex[3] + cam.tr[1];
      gl.uniform2f(this.ug.uC, gx, gy); gl.uniform2f(this.ug.uAsp, asp(w, h), 1); gl.uniform3fv(this.ug.uCol, g.col);
      gl.uniform1f(this.ug.uR, g.r * (o.phone ? 1.0 : 1.0) * (h / w < 1 ? 1 : 1)); gl.uniform1f(this.ug.uI, g.i * (1 + (o.glowBoost || 0))); gl.uniform1f(this.ug.uAlpha, fade);
      gl.drawArrays(gl.TRIANGLES, 0, 6);
      // floor pool (reflective ground read: soft light pool only; no grid)
      gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
      if (S.floorOn) {
        gl.disable(gl.DEPTH_TEST);
        gl.useProgram(this.pf); gl.bindVertexArray(this.fvao);
        const mfl = MT(0, S.floorY, 0);
        gl.uniformMatrix4fv(this.uf.uVP, false, mul(cam.VP, mfl)); gl.uniform2fv(this.uf.uTr, cam.tr);
        gl.uniform3f(this.uf.uCtr, 0, 0, o.opening === 'b3' ? -4 : 0); gl.uniform3fv(this.uf.uCC, S.crimson.col); gl.uniform3fv(this.uf.uBg, S.fogCol); gl.uniform3fv(this.uf.uCamF, cam.eye);
        gl.uniform1f(this.uf.uPool, 1.0); gl.uniform1f(this.uf.uCrim, opening === 'b3' ? .2 : .35); gl.uniform1f(this.uf.uAlpha, fade * (o.floor == null ? 1 : o.floor));
        gl.drawArrays(gl.TRIANGLES, 0, 6);
        gl.enable(gl.DEPTH_TEST);
      }
      // geometry (mirror pass then real pass)
      gl.useProgram(this.pm); const u = this.um;
      gl.uniformMatrix4fv(u.uVP, false, cam.VP); gl.uniform2fv(u.uTr, cam.tr); gl.uniform3fv(u.uCam, cam.eye);
      gl.uniform3fv(u.uBase, S.base); gl.uniform3fv(u.uK, S.K); gl.uniform3fv(u.uS, S.S); gl.uniform3fv(u.uCP, S.crimson.pos); gl.uniform3fv(u.uCC, S.crimson.col);
      gl.uniform3fv(u.uFog, S.fogCol); gl.uniform1f(u.uKI, S.KI); gl.uniform1f(u.uSI, S.SI); gl.uniform1f(u.uCA, S.crimson.att);
      gl.uniform1f(u.uFogN, S.fogN || 12); gl.uniform1f(u.uFogF, S.fogF || 60); gl.uniform1f(u.uFloorY, S.floorY); gl.uniform1f(u.uMF, S.mf);
      gl.uniform1f(u.uEdge, S.edge); gl.uniform1f(u.uSpec, S.spec); gl.uniform1f(u.uAmbient, .55);
      gl.enable(gl.CULL_FACE);
      const pass = mir => {
        gl.uniform1f(u.uMir, mir); gl.frontFace(mir < 0 ? gl.CW : gl.CCW);
        gl.clear(gl.DEPTH_BUFFER_BIT);
        for (const it of S.items) {
          const sh = this.shapes[it.shape]; gl.bindVertexArray(sh.vao); gl.uniformMatrix4fv(u.uM, false, it.m);
          gl.uniform1f(u.uAlpha, fade); gl.drawArrays(gl.TRIANGLES, 0, sh.n);
        }
      };
      if (S.floorOn) pass(-1);
      pass(1); gl.frontFace(gl.CCW); gl.bindVertexArray(null);
    }
    resize(cssW, cssH, dpr) { const w = Math.round(cssW * dpr), h = Math.round(cssH * dpr); if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h } }
    /* screen position (css px) of the right leg's outer edge: two points, used to align the colour-field boundary */
    edgeLine() {
      const L = this.last; if (!L) return null; const { cam, o } = L; const w = o.cssW, h = o.cssH;
      const it = L.S.items.find(i => i.shape === 'R'); if (!it) return null;
      const outer = [W([77.42, 79]), W([55.72, 21])];
      const P = outer.map(([x, y]) => { const c = xf(cam.VP, xf(it.m, [x, y, 0])); const nx = c[0] / c[3] + cam.tr[0], ny = c[1] / c[3] + cam.tr[1]; return [(nx * .5 + .5) * w, (1 - (ny * .5 + .5)) * h] });
      return { a: P[0], b: P[1] };
    }
  }
  const asp = (w, h) => w / h;

  /* ---------- 2D composed fallback / still: same scenes, silhouettes with edge light ---------- */
  function paint2D(ctx, opening, o) {
    const w = o.cssW, h = o.cssH; ctx.clearRect(0, 0, w, h);
    const S = sceneFor(opening, { w, h, phone: o.phone, px: 0, py: 0, t: 0 });
    const fov = S.fov, dist = o.dist || (S.height / (o.size / h * 2 * Math.tan(fov / 2)));
    const target = S.target, eye = [target[0], S.eyeY, S.camZ != null ? S.camZ : target[2] + dist];
    const VP = mul(persp(fov, w / h, .5, 120), look(eye, target));
    const c0 = xf(VP, target); const tr = [(o.ax / w) * 2 - 1 - c0[0] / c0[3], 1 - (o.ay / h) * 2 - c0[1] / c0[3]];
    const P = p => { const c = xf(VP, p); return [((c[0] / c[3] + tr[0]) * .5 + .5) * w, (1 - ((c[1] / c[3] + tr[1]) * .5 + .5)) * h] };
    const polys = { L: A_L.map(W), R: A_R.map(W), PL: A_L.map(W), PR: A_R.map(W) };
    const g = S.glow, apex = P([0, 1.0 + (g.y - .6) * .6, -.1]);
    const rg = ctx.createRadialGradient(apex[0], apex[1], 0, apex[0], apex[1], g.r * h * 1.1); rg.addColorStop(0, `rgba(${g.col.map(v => Math.round(v * 255)).join(',')},${(g.i * 1.1).toFixed(2)})`); rg.addColorStop(1, 'rgba(200,20,60,0)');
    ctx.fillStyle = rg; ctx.fillRect(0, 0, w, h);
    const draw = (mirror) => {
      ctx.save();
      for (const it of S.items.slice().reverse()) {
        const pts = polys[it.shape].map(([x, y]) => { const q = xf(it.m, [x, y, 0]); if (mirror) q[1] = 2 * S.floorY - q[1]; return P(q) });
        const ys = pts.map(p => p[1]); const g2 = ctx.createLinearGradient(0, Math.min(...ys), 0, Math.max(...ys));
        g2.addColorStop(0, 'rgba(34,52,84,.98)'); g2.addColorStop(.5, 'rgba(14,24,44,.98)'); g2.addColorStop(1, 'rgba(8,14,28,.98)');
        ctx.globalAlpha = mirror ? .22 : 1; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); ctx.fillStyle = g2; ctx.fill();
        ctx.lineWidth = 1.2; ctx.strokeStyle = 'rgba(170,200,255,.55)'; ctx.stroke();
      }
      ctx.restore();
    };
    if (S.floorOn) draw(true); draw(false);
    const it = S.items.find(i => i.shape === 'R'); if (!it) return null;
    const e = [W([77.42, 79]), W([55.72, 21])].map(([x, y]) => P(xf(it.m, [x, y, 0]))); return { a: e[0], b: e[1] };
  }

  window.CardinalGL = { OpeningRenderer, paint2D, LEG_ANGLE, A_L, A_R };
})();
