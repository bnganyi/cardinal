/* Direction A engine: raw WebGL2, one shared context, scenes composed from sheared boxes (the open A's grammar). */
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const seg=(x,a,b)=>clamp((x-a)/(b-a));
const easeOut=t=>1-Math.pow(1-t,3);
const easeIO=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;

/* ---- matrices (column-major) ---- */
const mul=(a,b)=>{const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];o[c*4+r]=s}return o};
const MT=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1];
const MS=(x,y,z)=>[x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1];
const MRX=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1]};
const MRY=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1]};
const MRZ=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1]};
const MSH=(kx,kz)=>[1,0,0,0,kx,1,kz,0,0,0,1,0,0,0,0,1];
function persp(fov,asp,n,f,sx,sy){const t=1/Math.tan(fov/2),m=new Array(16).fill(0);m[0]=t/asp;m[5]=t;m[10]=(f+n)/(n-f);m[11]=-1;m[14]=2*f*n/(n-f);m[8]=-sx;m[9]=-sy;return m}
function look(e,c){let f=[c[0]-e[0],c[1]-e[1],c[2]-e[2]];let l=Math.hypot(...f);f=f.map(v=>v/l);let s=[f[1]*0-f[2]*1,f[2]*0-f[0]*0,f[0]*1-f[1]*0];/* f x up(0,1,0) */s=[-f[2],0,f[0]];l=Math.hypot(...s);s=s.map(v=>v/l);const u=[s[1]*f[2]-s[2]*f[1],s[2]*f[0]-s[0]*f[2],s[0]*f[1]-s[1]*f[0]];
  const d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];return[s[0],u[0],-f[0],0,s[1],u[1],-f[1],0,s[2],u[2],-f[2],0,-d(s,e),-d(u,e),d(f,e),1]}
const xf=(m,p)=>{const x=p[0],y=p[1],z=p[2];return[m[0]*x+m[4]*y+m[8]*z+m[12],m[1]*x+m[5]*y+m[9]*z+m[13],m[2]*x+m[6]*y+m[10]*z+m[14],m[3]*x+m[7]*y+m[11]*z+m[15]]};

/* ---- slab builder: T*RY*RX*RZ*SHEAR*S on a unit cube ---- */
function B(x,y,z,w,h,d,o={}){
  let m=MT(x,y,z);
  if(o.ry)m=mul(m,MRY(o.ry)); if(o.rx)m=mul(m,MRX(o.rx)); if(o.rz)m=mul(m,MRZ(o.rz));
  if(o.sh)m=mul(m,MSH(o.sh[0],o.sh[1]||0));
  m=mul(m,MS(w,h,d));
  return{m,c:o.c||[.1,.16,.3],a:o.a==null?.6:o.a,e:o.e||0,edge:o.edge==null?.5:o.edge,ec:o.ec||null,rk:o.rk,pos:[x,y,z],k:o.k||0};
}
/* rod from a to b with square section t */
function rod(a,b,t,o={}){const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],L=Math.hypot(dx,dy,dz);
  return B((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,L,t,t,Object.assign({ry:-Math.atan2(dz,dx),rz:Math.atan2(dy,Math.hypot(dx,dz))},o))}

/* ---- shaders ---- */
const VS=`#version 300 es
in vec3 aP;in vec3 aN;
uniform mat4 uVP,uM;uniform float uMir;
out vec3 vW;out vec3 vN;out vec3 vL;out float vH;
void main(){vec4 w=uM*vec4(aP,1.);vH=abs(w.y);if(uMir<0.)w.y=-w.y;vW=w.xyz;
 vec3 n=transpose(inverse(mat3(uM)))*aN;if(uMir<0.)n.y=-n.y;vN=n;vL=aP+.5;gl_Position=uVP*w;}`;
const FS=`#version 300 es
precision highp float;
in vec3 vW;in vec3 vN;in vec3 vL;in float vH;
uniform vec3 uCam,uC,uRim,uLP,uLC,uSP,uSC;
uniform float uA,uE,uMir,uFade,uMode,uEdge,uAmb,uRK;
out vec4 o;
void main(){
 float mf=uMir<0.?exp(-vH*uFade)*.55:1.;
 if(uMode>.5){float a=uEdge*mf;o=vec4(uRim*a,a*.85);return;}
 vec3 N=normalize(vN);bool ff=gl_FrontFacing;if(!ff)N=-N;
 vec3 V=normalize(uCam-vW);
 float nv=clamp(abs(dot(N,V)),0.,1.);float fres=pow(1.-nv,3.)*uRK;
 vec3 Ld=uLP-vW;float d=length(Ld);vec3 L=Ld/d;float att=1./(1.+.03*d*d);
 float diff=max(dot(N,L),0.)*att*6.;
 vec3 H=normalize(L+V);float spec=pow(max(dot(N,H),0.),90.)*att*3.5;
 vec3 K=normalize(vec3(-.45,.8,.4));float key=max(dot(N,K),0.);
 vec3 Sd=uSP-vW;float sd=length(Sd);float satt=1./(1.+.22*sd*sd);float sdif=max(dot(N,Sd/sd),0.)*satt*5.;
 float grad=smoothstep(0.,1.,vL.y);
 vec3 base=uC*(uAmb+.6*key+.28*grad);
 vec3 col=base+uLC*(diff*(.1+.2*uRK)+spec*uRK)+uRim*fres*.8+uSC*sdif+uC*uE*1.7;
 float a=clamp(uA+fres*.42+spec*.3+sdif*.22,0.,1.);
 if(!ff){col*=.5;a*=.7;}
 col*=mf;a*=mf;
 o=vec4(col*a,a);}`;
const FVS=`#version 300 es
in vec3 aP;uniform mat4 uVP;out vec3 vW;
void main(){vW=aP;gl_Position=uVP*vec4(aP,1.);}`;
const FFS=`#version 300 es
precision highp float;
in vec3 vW;uniform vec3 uAcc,uPool,uCtr;uniform float uSp,uPoolR,uPoolI;
out vec4 o;
void main(){
 vec2 g=vW.xz/uSp;vec2 f=abs(fract(g-.5)-.5)/fwidth(g);float ln=1.-min(min(f.x,f.y),1.);
 vec2 g5=vW.xz/(uSp*5.);vec2 f5=abs(fract(g5-.5)-.5)/fwidth(g5);float l5=1.-min(min(f5.x,f5.y),1.);
 float r=length(vW.xz-uCtr.xz);float fade=exp(-r*.1);
 float a1=(ln*.16+l5*.22)*fade;
 float pool=exp(-r*r/uPoolR)*uPoolI;
 vec3 c=uAcc*a1+uPool*pool+uAcc*.02*fade;
 float a=clamp(a1+pool*.6+.02*fade,0.,1.);
 o=vec4(c,a);}`;

/* ---- renderer ---- */
class Renderer{
  constructor(){
    this.cv=document.createElement('canvas');
    const gl=this.cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:false});
    if(!gl)throw new Error('no webgl2');
    this.gl=gl;this.W=0;this.H=0;
    const mk=(vs,fs)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(sh));gl.attachShader(p,sh)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p));return p};
    this.pm=mk(VS,FS);this.pf=mk(FVS,FFS);
    const u=(p,names)=>{const o={};names.forEach(n=>o[n]=gl.getUniformLocation(p,n));return o};
    this.um=u(this.pm,['uVP','uM','uMir','uCam','uC','uRim','uLP','uLC','uSP','uSC','uA','uE','uFade','uMode','uEdge','uAmb','uRK']);
    this.uf=u(this.pf,['uVP','uAcc','uPool','uCtr','uSp','uPoolR','uPoolI']);
    // unit cube (24 verts w/ normals), edges (8 corners)
    const F=[[[0,0,1],[-.5,-.5,.5],[.5,-.5,.5],[.5,.5,.5],[-.5,.5,.5]],[[0,0,-1],[.5,-.5,-.5],[-.5,-.5,-.5],[-.5,.5,-.5],[.5,.5,-.5]],[[1,0,0],[.5,-.5,.5],[.5,-.5,-.5],[.5,.5,-.5],[.5,.5,.5]],[[-1,0,0],[-.5,-.5,-.5],[-.5,-.5,.5],[-.5,.5,.5],[-.5,.5,-.5]],[[0,1,0],[-.5,.5,.5],[.5,.5,.5],[.5,.5,-.5],[-.5,.5,-.5]],[[0,-1,0],[-.5,-.5,-.5],[.5,-.5,-.5],[.5,-.5,.5],[-.5,-.5,.5]]];
    const vd=[],id=[];F.forEach((f,i)=>{for(let k=1;k<=4;k++)vd.push(...f[k],...f[0]);const b=i*4;id.push(b,b+1,b+2,b,b+2,b+3)});
    const mkvao=(data,idx,mode)=>{const vao=gl.createVertexArray();gl.bindVertexArray(vao);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(idx),gl.STATIC_DRAW);return{vao,n:idx.length}};
    this.cube=mkvao(vd,id);
    gl.bindVertexArray(this.cube.vao);
    const bindAttr=(p)=>{const a=gl.getAttribLocation(p,'aP');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,3,gl.FLOAT,false,24,0);const n=gl.getAttribLocation(p,'aN');if(n>=0){gl.enableVertexAttribArray(n);gl.vertexAttribPointer(n,3,gl.FLOAT,false,24,12)}};
    bindAttr(this.pm);
    const cr=[];for(const x of[-.5,.5])for(const y of[-.5,.5])for(const z of[-.5,.5])cr.push(x,y,z,0,0,0);
    const ed=[0,1,2,3,4,5,6,7,0,2,1,3,4,6,5,7,0,4,1,5,2,6,3,7];
    this.edges=mkvao(cr,ed);gl.bindVertexArray(this.edges.vao);bindAttr(this.pm);
    // floor
    const fl=[];const R=60;fl.push(-R,0,-R,R,0,-R,R,0,R,-R,0,-R,R,0,R,-R,0,R);
    this.floor=gl.createVertexArray();gl.bindVertexArray(this.floor);const fb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,fb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(fl),gl.STATIC_DRAW);const fa=gl.getAttribLocation(this.pf,'aP');gl.enableVertexAttribArray(fa);gl.vertexAttribPointer(fa,3,gl.FLOAT,false,12,0);
    gl.bindVertexArray(null);
  }
  ensure(w,h){if(w>this.W||h>this.H){this.W=Math.max(this.W,w);this.H=Math.max(this.H,h);this.cv.width=this.W;this.cv.height=this.H}}
  /* draw a scene description into region (0,0,w,h) of the GL canvas */
  draw(S,w,h,opt){
    const gl=this.gl;this.ensure(w,h);
    gl.viewport(0,0,w,h);gl.enable(gl.SCISSOR_TEST);gl.scissor(0,0,w,h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
    gl.disable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    const cam=S.cam,e=S.eye,VP=mul(persp(cam.fov,w/h,.5,200,cam.sx,cam.sy),look(e,[cam.tx,cam.ty,cam.tz]));
    // floor
    gl.useProgram(this.pf);gl.bindVertexArray(this.floor);const f=S.floor,uf=this.uf;
    gl.uniformMatrix4fv(uf.uVP,false,VP);gl.uniform3fv(uf.uAcc,f.acc);gl.uniform3fv(uf.uPool,f.pool);gl.uniform3fv(uf.uCtr,f.ctr||[0,0,0]);gl.uniform1f(uf.uSp,f.sp||1);gl.uniform1f(uf.uPoolR,f.poolR||6);gl.uniform1f(uf.uPoolI,f.poolI||.4);
    gl.drawArrays(gl.TRIANGLES,0,6);
    // slabs
    gl.useProgram(this.pm);const um=this.um;
    gl.uniformMatrix4fv(um.uVP,false,VP);gl.uniform3fv(um.uCam,e);gl.uniform3fv(um.uLP,S.lp);gl.uniform3fv(um.uLC,S.lc);gl.uniform3fv(um.uSP,S.slit.pos);gl.uniform3fv(um.uSC,S.slit.col);gl.uniform1f(um.uFade,S.fade||.55);gl.uniform1f(um.uAmb,S.amb==null?.3:S.amb);
    const sorted=S.slabs.map(s=>({s,d:(s.pos[0]-e[0])**2+(s.pos[1]-e[1])**2+(s.pos[2]-e[2])**2})).sort((a,b)=>b.d-a.d).map(o=>o.s);
    const pass=mir=>{
      gl.uniform1f(um.uMir,mir);gl.frontFace(mir<0?gl.CW:gl.CCW);
      for(const s of sorted){
        gl.uniformMatrix4fv(um.uM,false,s.m);gl.uniform3fv(um.uC,s.c);gl.uniform1f(um.uA,s.a);gl.uniform1f(um.uRK,s.rk==null?1:s.rk);gl.uniform1f(um.uE,s.e);gl.uniform3fv(um.uRim,s.ec||S.rim);
        gl.uniform1f(um.uMode,0);gl.bindVertexArray(this.cube.vao);gl.enable(gl.CULL_FACE);
        if(s.a>.02){gl.cullFace(gl.FRONT);gl.drawElements(gl.TRIANGLES,36,gl.UNSIGNED_SHORT,0);gl.cullFace(gl.BACK);gl.drawElements(gl.TRIANGLES,36,gl.UNSIGNED_SHORT,0)}
        if(s.edge>.01){gl.disable(gl.CULL_FACE);gl.uniform1f(um.uMode,1);gl.uniform1f(um.uEdge,s.edge);gl.bindVertexArray(this.edges.vao);gl.drawElements(gl.LINES,24,gl.UNSIGNED_SHORT,0)}
      }};
    if(!opt.noReflect)pass(-1);
    pass(1);gl.frontFace(gl.CCW);
    gl.bindVertexArray(null);
  }
}

/* ---- 2D fallback painter: same scenes, software projection ---- */
function paint2D(ctx,S,w,h){
  ctx.clearRect(0,0,w,h);
  const cam=S.cam,e=S.eye,VP=mul(persp(cam.fov,w/h,.5,200,cam.sx,cam.sy),look(e,[cam.tx,cam.ty,cam.tz]));
  const P=p=>{const c=xf(VP,p);return[(c[0]/c[3]*.5+.5)*w,(1-(c[1]/c[3]*.5+.5))*h]};
  const rim=S.rim.map(v=>Math.round(v*255)).join(',');
  const corners=[[-.5,-.5,-.5],[.5,-.5,-.5],[.5,.5,-.5],[-.5,.5,-.5],[-.5,-.5,.5],[.5,-.5,.5],[.5,.5,.5],[-.5,.5,.5]];
  const faces=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[3,2,6,7],[0,3,7,4],[1,2,6,5]];
  // floor grid
  ctx.save();ctx.strokeStyle='rgba('+S.floor.acc.map(v=>Math.round(v*255)).join(',')+',.16)';ctx.lineWidth=1;
  for(let i=-12;i<=12;i++){let a=P([i,0,-12]),b=P([i,0,12]);ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.stroke();a=P([-12,0,i]);b=P([12,0,i]);ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.stroke()}
  ctx.restore();
  const sorted=S.slabs.map(s=>({s,d:(s.pos[0]-e[0])**2+(s.pos[1]-e[1])**2+(s.pos[2]-e[2])**2})).sort((a,b)=>b.d-a.d).map(o=>o.s);
  for(const s of sorted){
    const wc=corners.map(c=>xf(s.m,c)),sp=wc.map(c=>P(c));
    const col=s.c.map(v=>Math.round(Math.min(1,v*1.5+s.e*.6)*255));
    const fo=faces.map(f=>{let z=0;f.forEach(i=>z+=(wc[i][0]-e[0])**2+(wc[i][1]-e[1])**2+(wc[i][2]-e[2])**2);return{f,z}}).sort((a,b)=>b.z-a.z);
    fo.forEach((o,k)=>{ctx.beginPath();o.f.forEach((i,j)=>j?ctx.lineTo(...sp[i]):ctx.moveTo(...sp[i]));ctx.closePath();
      const sh=.55+.45*(k/5);ctx.fillStyle='rgba('+col.map(v=>Math.round(v*sh)).join(',')+','+Math.min(.9,s.a*(.5+.5*k/5))+')';ctx.fill();
      if(s.edge>.01){ctx.strokeStyle='rgba('+(s.ec?s.ec.map(v=>Math.round(v*255)).join(','):rim)+','+Math.min(.8,s.edge*.7)+')';ctx.lineWidth=1;ctx.stroke()}});
  }
}
