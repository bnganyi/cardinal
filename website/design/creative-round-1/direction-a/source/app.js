/* Direction A page runtime: targets, loop, pointer, scroll, router, transitions. */
(()=>{
const D=document,W=window,root=D.documentElement;
const RMQ=W.matchMedia('(prefers-reduced-motion: reduce)');
const Q=new URLSearchParams(location.search);
let RM=RMQ.matches;RMQ.addEventListener&&RMQ.addEventListener('change',e=>{RM=e.matches;relayout();kick()});
root.classList.remove('nojs');
const narrowMQ=W.matchMedia('(max-width:900px)');
let R=null,GLOK=false;
if(Q.get('gl')!=='0'){try{R=new Renderer();GLOK=true}catch(e){R=null}}
root.dataset.gl=GLOK?'webgl2':'2d';

/* ---------- targets ---------- */
const targets=[];
const lowPower=(navigator.hardwareConcurrency||8)<=4||/Android|iPhone|iPad/.test(navigator.userAgent);
let qual=1; // adaptive resolution multiplier
function dprCap(){return Math.min(W.devicePixelRatio||1,narrowMQ.matches||lowPower?1.5:2)*qual}
D.querySelectorAll('canvas[data-scene]').forEach(cv=>{
  const T={cv,ctx:cv.getContext('2d'),name:cv.dataset.scene,vis:false,w:0,h:0,hover:0,hoverT:0,px:0,py:0,lpx:0,lpy:0,pt:0,t0:performance.now(),intro:RM?1:0,p:0,rect:null,card:cv.closest('.pcard'),done:false};
  targets.push(T);
});
const io='IntersectionObserver'in W?new IntersectionObserver(es=>{es.forEach(e=>{const T=targets.find(t=>t.cv===e.target);T.vis=e.isIntersecting;if(e.isIntersecting)kick()})},{rootMargin:'120px'}):null;
targets.forEach(T=>{io?io.observe(T.cv):T.vis=true});
function sizeAll(){targets.forEach(T=>{const r=T.cv.getBoundingClientRect(),d=dprCap();const w=Math.max(2,Math.round(r.width*d)),h=Math.max(2,Math.round(r.height*d));if(w!==T.w||h!==T.h){T.w=w;T.h=h;T.cv.width=w;T.cv.height=h;T.done=false}})}
const ro='ResizeObserver'in W?new ResizeObserver(()=>{sizeAll();kick()}):null;
targets.forEach(T=>ro&&ro.observe(T.cv));
function relayout(){sizeAll();targets.forEach(T=>T.done=false)}

/* ---------- pointer ---------- */
const ptr={x:0,y:0,has:0,last:-1e9};
W.addEventListener('pointermove',e=>{ptr.x=(e.clientX/W.innerWidth-.5)*2;ptr.y=(e.clientY/W.innerHeight-.5)*2;ptr.last=performance.now();kick()},{passive:true});
targets.forEach(T=>{if(!T.card)return;
  T.card.addEventListener('pointerenter',()=>{T.hoverT=1;kick()});
  T.card.addEventListener('pointerleave',()=>{T.hoverT=0;kick()});
  T.card.addEventListener('focusin',()=>{T.hoverT=1;kick()});
  T.card.addEventListener('focusout',()=>{T.hoverT=0;kick()});
  T.card.addEventListener('pointermove',e=>{const r=T.cv.getBoundingClientRect();T.lpx=clamp((e.clientX-r.left)/r.width*2-1,-1,1);T.lpy=clamp((e.clientY-r.top)/r.height*2-1,-1,1)},{passive:true});
});

/* ---------- loop ---------- */
let pinned=false;
let raf=0,hidden=D.hidden,lastT=performance.now(),ftAvg=16,ftN=0,frames=0,drawn=0,msSum=0;
const composedT=14;
function params(T,now,dt){
  const narrow=narrowMQ.matches;
  const r=T.cv.getBoundingClientRect(),vh=W.innerHeight;
  let p;
  if(T.name==='home'||T.name==='accordHero'){const hh=T.cv.parentElement.parentElement.getBoundingClientRect().height;p=clamp(-r.top/hh*1.15)}
  else p=clamp((vh-r.top)/(vh+r.height));
  if(RM){p=T.name==='home'?.2:T.name==='about'?.7:T.name==='accordHero'?.3:T.name==='accordMid'?.7:.45}
  const idle=now-ptr.last>4000;
  const gx=idle?.4*Math.sin(now/1000*.31):ptr.x,gy=idle?.25*Math.sin(now/1000*.23):ptr.y;
  const hov=T.card&&T.hoverT?1:0;
  const tx=hov?T.lpx:gx*.4,ty=hov?T.lpy:gy*.3;
  const k=1-Math.exp(-dt*6);
  T.px=lerp(T.px,RM?.18:tx,RM?1:k);T.py=lerp(T.py,RM?.1:ty,RM?1:k);
  T.hover=RM?0:lerp(T.hover,T.hoverT,1-Math.exp(-dt*5));
  T.pt=lerp(T.pt,p,RM?1:1-Math.exp(-dt*7));
  const intro=RM?1:clamp((now-T.t0)/(T.name==='home'||T.name==='accordHero'?2600:1)),
        ii=(T.name==='home'||T.name==='accordHero')?intro:1;
  return{t:RM?composedT:now/1000,p:T.pt,intro:ii,px:T.px,py:T.py,hover:T.hover,narrow,detail:narrow||lowPower?.3:1,sep:T.name==='accordMid'?T.pt:0};
}
function frame(now){
  raf=0;if(hidden)return;frames++;
  const dt=Math.min(.1,(now-lastT)/1000);lastT=now;
  let busy=false;const t0=performance.now();
  for(const T of targets){
    if(!(T.vis||pinned)||!T.w)continue;
    const P=params(T,now,dt);
    if(RM&&T.done)continue;
    const S=SCENES[T.name](P);S.eye=orbit(S.cam.az,S.cam.el,S.cam.dist,S.cam.tx,S.cam.ty,S.cam.tz);
    if(R){R.draw(S,T.w,T.h,{noReflect:false});T.ctx.clearRect(0,0,T.w,T.h);T.ctx.drawImage(R.cv,0,R.cv.height-T.h,T.w,T.h,0,0,T.w,T.h)}
    else paint2D(T.ctx,S,T.w,T.h);
    T.done=true;drawn++;if(drawn===1)performance.mark('first-scene-drawn');
    if(T.name==='home'||T.name==='accordHero'){const c=S.cam,VPm=mul(persp(c.fov,T.w/T.h,.5,200,c.sx,c.sy),look(S.eye,[c.tx,c.ty,c.tz]));const q=xf(VPm,S.slit.pos);const gl=T.cv.parentElement.querySelector('.glow');if(gl){gl.style.setProperty('--gx',((q[0]/q[3]*.5+.5)*100).toFixed(1)+'%');gl.style.setProperty('--gy',((1-(q[1]/q[3]*.5+.5))*100).toFixed(1)+'%')}}
    busy=true;
  }
  // adaptive quality: if the shared context is slow, step resolution down once
  if(!RM&&busy&&R){const ft=performance.now()-t0;msSum+=ft;ftAvg=lerp(ftAvg,ft,.08);if(++ftN>90&&ftAvg>22&&qual>.6){qual=Math.max(.6,qual-.2);ftN=0;ftAvg=12;relayout()}}
  if(!RM||targets.some(T=>(T.vis||pinned)&&!T.done))raf=requestAnimationFrame(frame);
}
function kick(){if(!raf&&!hidden){lastT=performance.now();raf=requestAnimationFrame(frame)}}
D.addEventListener('visibilitychange',()=>{hidden=D.hidden;if(!hidden)kick()});
W.addEventListener('resize',()=>{sizeAll();kick()});
W.addEventListener('scroll',()=>{kick();topbar()},{passive:true});
function topbar(){D.getElementById('top').classList.toggle('solid',W.scrollY>40)}

/* ---------- word split + reveal ---------- */
D.querySelectorAll('[data-split]').forEach(h=>{
  const txt=h.textContent.trim().split(/\s+/);h.textContent='';
  txt.forEach((w,i)=>{const o=D.createElement('span');o.className='w';o.style.setProperty('--i',i);const s=D.createElement('span');s.textContent=w;o.appendChild(s);h.appendChild(o);if(i<txt.length-1)h.appendChild(D.createTextNode(' '))});
});
const revealIO='IntersectionObserver'in W?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');revealIO.unobserve(e.target)}}),{threshold:.14,rootMargin:'0px 0px -6% 0px'}):null;
function armReveal(scope){
  scope.querySelectorAll('.rv,[data-split]').forEach(el=>{el.classList.remove('in');el.querySelectorAll&&el.querySelectorAll('.w').forEach(w=>w.classList.remove('on'));
    if(RM||!revealIO){el.classList.add('in');el.querySelectorAll('.w').forEach(w=>w.classList.add('on'));return}
    revealIO.observe(el)});
}

/* ---------- router ---------- */
const routes={home:D.querySelector('[data-route="home"]'),accord:D.querySelector('[data-route="accord"]')};
const titles={home:'Cardinal',accord:'Cardinal Accord'};
let cur='home',busyNav=false;
function parse(){const h=location.hash.replace(/^#\/?/,'');if(h==='accord')return{route:'accord'};if(h==='products'||h==='company'||h==='contact')return{route:'home',sec:h};return{route:'home'}}
function show(route,sec,noScroll,boot){
  cur=route;
  Object.keys(routes).forEach(k=>{routes[k].hidden=k!==route});
  D.title=titles[route];root.dataset.route=route;
  targets.forEach(T=>{T.t0=performance.now();T.intro=RM?1:0;T.done=false;T.pt=0});
  armReveal(routes[route]);
  const go=()=>{if(sec){const el=D.getElementById(sec);el&&el.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}else if(!noScroll)W.scrollTo(0,0)};
  go();relayout();kick();
  if(!sec&&!boot){const h1=routes[route].querySelector('h1');h1&&(h1.tabIndex=-1,h1.focus({preventScroll:true}))}
}
function playVeil(from,done){
  const cv=from.querySelector('canvas'),r=cv.getBoundingClientRect(),v=D.createElement('div');
  v.className='veil';Object.assign(v.style,{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px'});
  const c=D.createElement('canvas');c.width=cv.width;c.height=cv.height;c.getContext('2d').drawImage(cv,0,0);v.appendChild(c);const i=D.createElement('i');v.appendChild(i);D.body.appendChild(v);
  const a=v.animate([{left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',borderRadius:'22px'},{left:'0px',top:'0px',width:W.innerWidth+'px',height:W.innerHeight+'px',borderRadius:'0px'}],{duration:760,easing:'cubic-bezier(.75,0,.2,1)',fill:'forwards'});
  i.animate([{opacity:0},{opacity:1}],{duration:760,easing:'ease-in',fill:'forwards'});
  a.onfinish=()=>{done();v.animate([{opacity:1},{opacity:0}],{duration:600,easing:'ease-out',fill:'forwards'}).onfinish=()=>{v.remove();busyNav=false}};
}
function nav(to,from){
  if(to.route===cur){if(to.sec){const el=D.getElementById(to.sec);el&&el.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}else W.scrollTo({top:0,behavior:RM?'auto':'smooth'});return}
  if(RM||!from){
    if(RM){show(to.route,to.sec);return}
    // quick cross-fade for back/forward and non-card navigation
    busyNav=true;const f=D.createElement('div');f.className='veil';Object.assign(f.style,{inset:'0',left:0,top:0,width:'100%',height:'100%',borderRadius:0,background:'#0B1628',opacity:0});D.body.appendChild(f);
    f.animate([{opacity:0},{opacity:1}],{duration:260,fill:'forwards'}).onfinish=()=>{show(to.route,to.sec);f.animate([{opacity:1},{opacity:0}],{duration:420,fill:'forwards'}).onfinish=()=>{f.remove();busyNav=false}};
    return;
  }
  busyNav=true;playVeil(from,()=>{show(to.route,to.sec)});
}
W.addEventListener('hashchange',()=>{const to=parse();if(busyNav)return;nav(to,null)});
D.addEventListener('click',e=>{
  const a=e.target.closest&&e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey)return;
  const h=a.getAttribute('href');if(!h||h[0]!=='#')return;
  e.preventDefault();if(busyNav)return;
  if(h==='#/accord'&&cur!=='accord'){const card=a.closest('.pcard');history.pushState(null,'','#/accord');nav({route:'accord'},card?card.querySelector('.art'):null);return}
  if(h==='#'||h==='#/'&&cur==='home'&&!location.hash.replace('#','')){return}
  const x=h.replace(/^#\/?/,'');
  const to=x==='accord'?{route:'accord'}:(x==='products'||x==='company'||x==='contact')?{route:'home',sec:x}:{route:'home'};
  history.pushState(null,'','#/'+(x==='accord'?'accord':x));nav(to,null);
});

/* ---------- boot ---------- */
sizeAll();
const to0=parse();
show(to0.route,to0.sec,!!to0.sec,true);
topbar();kick();
W.__A={pin(v){pinned=v;relayout();kick()},targets,get frames(){return frames},get drawn(){return drawn},get msAvg(){return drawn?msSum/Math.max(1,frames):0},get qual(){return qual},get gl(){return GLOK},setQual:v=>{qual=v;relayout()},frameAvg:()=>ftAvg,nav,show};
})();
