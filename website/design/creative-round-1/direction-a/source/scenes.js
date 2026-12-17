/* Scenes. Every scene is a function of P = {t,p,intro,hover,px,py,narrow,detail} returning slabs + camera + lights.
   Grammar: the open A = two sheared legs leaning to a narrow apex gap. Crimson appears only as light through that gap. */
const RIM=[.56,.70,.96];
const GLASS=[.075,.135,.26];
const CRIM=[.72,.07,.17];
function orbit(az,el,dist,tx,ty,tz){return[tx+dist*Math.cos(el)*Math.sin(az),ty+dist*Math.sin(el),tz+dist*Math.cos(el)*Math.cos(az)]}
function tint(a,b,t){return[lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]}

function sceneHome(P){
  const{t,p,intro,px,py,narrow}=P;
  const H=narrow?6.4:7.2,w=narrow?1.0:1.15,dp=narrow?1.45:1.7,bx=narrow?1.75:2.35;
  const gap=lerp(.34,.7,p)+.03*Math.sin(t*.6);
  const sl=[];
  const legIn=[easeOut(seg(intro,0,.55)),easeOut(seg(intro,.12,.67))];
  [-1,1].forEach((sg,i)=>{
    const hh=Math.max(H*legIn[i],.001),topc=sg*(gap/2+w/2),kx=(topc-sg*bx)/H;
    sl.push(B(sg*bx+kx*hh/2,hh/2,0,w,hh,dp,{sh:[kx,0],c:GLASS,a:.84,edge:.8,ec:RIM,rk:.5}));
  });
  const sepAt=y=>2*(bx-(bx-(gap/2+w/2))*y/H);
  // strata: wide floating layers the A passes through, rotated so they never read as rungs
  const ST=narrow?[[1.2,6.4,3.2,.5],[3.3,6.8,3.4,-.3],[5.3,5.8,3,.34]]:[[1.35,11.5,5,.5],[3.35,12.5,5.4,-.32],[5.6,10.5,4.6,.36]];
  ST.forEach((q,i)=>{const k=easeOut(seg(intro,.3+.08*i,.85+.08*i));if(k<=0)return;
    const y=q[0]*(1+.3*p)*(.5+.5*k)+(1-k)*1.6,sg=i%2?-1:1;
    sl.push(B(0,y,0,q[1]*(.6+.4*k),.05,q[2],{ry:q[3]+.07*Math.sin(t*.22+i*1.7)+p*.5*sg,c:[.3,.44,.7],a:.055*k,edge:.6*k,ec:RIM,rk:.1}));
  });
  // vertical planes: connected systems seen edge-on
  const VP2=narrow?[[.2,3.2,-2.1,4.6,6.6,.34],[1.0,2.4,2.2,2.6,4.2,-.5]]:[[.7,3.7,-2.6,7.4,8.2,.34],[2.0,2.7,2.6,4.2,5,-.5]];
  VP2.forEach((q,i)=>{const k=easeOut(seg(intro,.42+.1*i,.95));if(k<=0)return;
    sl.push(B(q[0],q[1]*k,q[2],q[3],q[4]*k,.04,{ry:q[5]+.05*Math.sin(t*.2+i*2)+p*.3*(i?-1:1),c:[.3,.44,.7],a:.045*k,edge:.5*k,ec:RIM,rk:.1}));
  });
  // nodes on both legs
  [1.5,3.4,5.3].forEach((y,i)=>[-1,1].forEach(s2=>{
    const k=easeOut(seg(intro,.4+.08*i,.9));if(k<=0)return;
    const cx=s2*(bx-(bx-(gap/2+w/2))*y/H);
    const pulse=Math.pow(Math.max(0,Math.sin(t*1.1-i*.9+(s2>0?.6:0))),4);
    sl.push(B(cx,y,dp/2+.04,.3,.3,.3,{c:[.5,.64,.9],a:.7*k,e:.1+.6*pulse,edge:.9*k,ec:[.75,.86,1],rk:.4}));
  }));
  const on=easeOut(seg(intro,.55,1));
  // crimson light through the apex gap
  const slitH=1.7;
  sl.push(B(0,H-slitH/2+.02,0,gap*.5,slitH,dp*.7,{c:CRIM,a:.92*on,e:.9,edge:0,rk:0}));
  sl.push(B(0,H+.45,0,gap*.2,1.3,dp*.5,{c:CRIM,a:.08*on,e:1,edge:0,rk:0}));
  const wide=!narrow;
  return{slabs:sl,rim:RIM,
    cam:{az:-.5+p*.95+px*.14,el:.17+.04*py,dist:(narrow?29:20)-p*3+(1-easeOut(intro))*5,tx:0,ty:3.1+p*1.1,tz:0,fov:.56,sx:wide?.43:0,sy:wide?0:.27},
    lp:[px*7,5-py*2.5,7.5],lc:[.4,.52,.7],slit:{pos:[0,H-.8,.3],col:[.42,.04,.1].map(v=>v*on)},
    floor:{acc:[.4,.55,.85],pool:[.9,.14,.26],poolR:narrow?3:4.5,poolI:.22*on,ctr:[0,0,0],sp:1},fade:.5,amb:.2};
}

function sceneAbout(P){
  const{t,p,px,py,narrow}=P;const H=narrow?5:6,w=1,dp=1.5,bx=narrow?1.7:2.1;
  const gap=lerp(1.5,.16,easeIO(clamp(p*1.2)));
  const sl=[];
  [-1,1].forEach(sg=>{const kx=(sg*(gap/2+w/2)-sg*bx)/H;sl.push(B(sg*bx+kx*H/2,H/2,0,w,H,dp,{sh:[kx,0],c:GLASS,a:.84,edge:.8,ec:RIM,rk:.5}))});
  const lit=easeOut(clamp(p*1.3));
  sl.push(B(0,H-.75,0,Math.max(gap*.5,.04),1.5,dp*.7,{c:CRIM,a:.92*lit,e:.9,edge:0,rk:0}));
  [2,3.6].forEach((y,i)=>sl.push(B(0,y,0,gap+2*bx*(1-y/H)+2,.04,3,{ry:.12*(i?-1:1)+.05*Math.sin(t*.3+i),c:[.3,.44,.7],a:.06,edge:.5,ec:RIM,rk:.12})));
  return{slabs:sl,rim:RIM,cam:{az:-.42+px*.12+p*.5,el:.1+.03*py,dist:narrow?19:17.5,tx:0,ty:narrow?3.2:2.9,tz:0,fov:.56,sx:narrow?0:.42,sy:0},
    lp:[px*6,5,7],lc:[.38,.5,.68],slit:{pos:[0,H-.4,.3],col:[.6,.06,.14].map(v=>v*lit)},
    floor:{acc:[.4,.55,.85],pool:[.9,.14,.26],poolR:3.2,poolI:.36*lit,ctr:[0,0,0],sp:1},fade:.5,amb:.28};
}

/* ---------- product environments ---------- */
function frame(P,col,extra){(extra.slabs||[]).forEach(s=>{if(s.rk==null)s.rk=.55});return Object.assign({rim:col.rim,lp:[P.px*5,4.5-P.py*2,6.5],lc:col.light.map(v=>v*.7),fade:.6,amb:.26,
  slit:{pos:[0,3,0],col:[0,0,0]}},extra)}

function scenePeople(P){
  const{t,p,hover:h,px,py}=P;const RM=[.5,.8,.88],G=[.07,.2,.26];const sl=[];const sp=1+.2*h;
  sl.push(B(0,.05,0,8.4,.1,5,{c:[.12,.3,.36],a:.16,edge:.35,ec:RM}));
  const root=[0,3.7,0],mid=[[-2.1*sp,2.4,.4],[2.1*sp,2.4,.4]],leaf=[[-3.3*sp,1.15,1.1],[-1.0*sp,1.15,1.1],[1.0*sp,1.15,1.1],[3.3*sp,1.15,1.1]];
  const node=(q,s,i)=>sl.push(B(q[0],q[1],q[2],s,s,s,{c:G,a:.75,edge:.85,ec:RM,e:.1+.5*Math.pow(Math.max(0,Math.sin(t*1.2-i*.8)),4)+.3*h,rk:.6}));
  node(root,1.2,0);mid.forEach((m,i)=>node(m,.95,i+1));leaf.forEach((l,i)=>node(l,.75,i+3));
  const link=(a,b,i)=>{sl.push(rod(a,b,.05,{c:RM,a:.9,e:.35+.9*h,edge:0,rk:0}));const q=((t*(.3+.5*h)+i*.31)%1);sl.push(B(lerp(a[0],b[0],q),lerp(a[1],b[1],q),lerp(a[2],b[2],q),.16,.16,.16,{c:[.8,1,1],a:.9,e:1,edge:0,rk:0}))};
  mid.forEach((m,i)=>link(root,m,i));
  leaf.forEach((l,i)=>link(mid[i<2?0:1],l,i+2));
  link(mid[0],mid[1],7);link(leaf[1],leaf[2],8);
  sl.push(B(0,2.4,.4,8.6*sp*.8,.04,1.6,{c:RM,a:.04,edge:.3,ec:RM,rk:.1}));
  return frame(P,{rim:RM,light:[.4,.7,.8]},{slabs:sl,cam:{az:-.45+px*.18+p*.5,el:.2+.03*py,dist:15,tx:0,ty:2.3,tz:0,fov:.6,sx:0,sy:0},
    floor:{acc:[.3,.7,.8],pool:[.2,.6,.7],poolR:7,poolI:.16+.14*h,sp:1}});
}

function sceneAccord(P){
  const{t,p,hover:h,px,py,detail,big}=P;const C=[.3,.12,.26],RM=[.72,.5,.68];const sl=[];
  const n=big?(detail>.5?13:9):9;const lift=.32+.3*h+.9*(P.sep||0);
  const grow=P.grow==null?1:P.grow;
  // two legs behind (grammar)
  [-1,1].forEach(sg=>{const H=big?6.4:5.2,bx=2.6,w=.95,g=.3,kx=(sg*(g/2+w/2)-sg*bx)/H;sl.push(B(sg*bx+kx*H/2,H/2,-1.8,w,H,1.4,{sh:[kx,0],c:[.07,.06,.17],a:.6,edge:.5,ec:RM}))});
  for(let i=0;i<n;i++){
    const k=clamp(grow*n-i);if(k<=0)continue;
    const top=i===n-1;const y=.2+i*lift*(.7+.3*k)+(1-easeOut(k))*1.2;
    sl.push(B(0,y,0,4.4-i*.1,.15,3.2-i*.06,{ry:i*.12+.12*Math.sin(t*.3+i*.4)+p*.5,c:tint(C,[.5,.24,.42],i/n),a:.46*Math.min(1,k),edge:.8*Math.min(1,k),ec:RM,e:top?.18:0}));
  }
  const ty=.2+(n-1)*lift*.7;
  sl.push(B(0,ty+.5,0,1.1,.9,1.1,{c:[.6,.26,.5],a:.8,e:.4,edge:.9,ec:[.9,.7,.85]}));
  return frame(P,{rim:RM,light:[.8,.5,.7]},{slabs:sl,cam:{az:-.5+px*.16+p*.6,el:.3+.03*py,dist:big?(P.narrow?29:19.5):14,tx:0,ty:big?3:2.3,tz:0,fov:.58,sx:big&&!P.narrow?.5:0,sy:big&&P.narrow?.44:0},
    slit:{pos:[0,ty+1,0],col:[.1,.03,.08]},floor:{acc:[.7,.4,.62],pool:[.7,.2,.5],poolR:6,poolI:.3+.2*h,sp:1}});
}

function sceneConnect(P){
  const{t,p,hover:h,px,py}=P;const V=[.22,.18,.55],RM=[.6,.56,1];const sl=[];
  [-1,1].forEach(sg=>{const H=4.4,bx=3.0,kx=(sg*.9-sg*bx)/H;sl.push(B(sg*bx+kx*H/2,H/2,0,.9,H,1.8,{sh:[kx,0],c:[.09,.08,.25],a:.8,edge:.85,ec:RM}))});
  sl.push(B(0,.05,0,8,.1,4.2,{c:V,a:.18,edge:.4,ec:RM}));
  const ends=[[.6,-1.0],[1.4,-.3],[2.2,.4],[3.0,1.0],[3.7,.0]];
  ends.forEach((e,i)=>{
    const a=[-2.3,e[0]+(i%2?.5:-.3),e[1]],b=[2.3,e[0]+(i%2?-.5:.8),-e[1]*.8+.2];
    sl.push(rod(a,b,.05,{c:RM,a:.9,e:.35+.7*h,edge:0}));
    const sp=(.16+.1*i)*(1+3*h),q=((t*sp+i*.37)%1);
    sl.push(B(lerp(a[0],b[0],q),lerp(a[1],b[1],q),lerp(a[2],b[2],q),.26,.26,.26,{c:[.85,.83,1],a:.95,e:1.1,edge:.9,ec:[.9,.9,1]}));
  });
  sl.push(B(0,2.25,-.2,.06,3.2,2.4,{c:V,a:.12,edge:.4,ec:RM}));
  return frame(P,{rim:RM,light:[.7,.65,1]},{slabs:sl,cam:{az:-.45+px*.16+p*.4,el:.25+.03*py,dist:12.5,tx:0,ty:2,tz:0,fov:.62,sx:0,sy:0},
    floor:{acc:[.5,.45,.95],pool:[.4,.3,.95],poolR:8,poolI:.24+.2*h,sp:1}});
}

function sceneTrade(P){
  const{t,p,hover:h,px,py}=P;const O=[.36,.28,.04],RM=[.95,.78,.3];const sl=[];
  sl.push(B(0,.05,0,8,.1,5,{c:O,a:.18,edge:.4,ec:RM}));
  const hs=[[1.1,.7,1.5,.9],[.8,1.6,1.0,1.3],[1.4,.9,.7,1.7]];
  for(let r=0;r<3;r++){
    const sh=r===1?Math.sin(t*.6)*.3+1.1*h:0;
    for(let c=0;c<4;c++){const hh=hs[r][c];
      sl.push(B(-2.7+c*1.8+sh,hh/2+.1,-1.6+r*1.7,1.1,hh,1.1,{c:[.12,.1,.03],a:.74,edge:.8,ec:RM,e:(r===1&&c===2)?.35+.3*h:.04}));
      if(c%2===r%2)sl.push(B(-2.7+c*1.8+sh,hh+.16,-1.6+r*1.7,.7,.06,.7,{c:RM,a:.85,e:.5,edge:.6,ec:RM}));
    }
  }
  return frame(P,{rim:RM,light:[1,.88,.55]},{slabs:sl,cam:{az:-.6+px*.16+p*.4,el:.46+.03*py,dist:13,tx:0,ty:.8,tz:0,fov:.62,sx:0,sy:0},
    floor:{acc:[.95,.75,.3],pool:[.9,.6,.15],poolR:8,poolI:.22+.2*h,sp:1}});
}

function sceneProc(P){
  const{t,p,hover:h,px,py}=P;const G=[.2,.4,.15],RM=[.55,.85,.45];const sl=[];
  sl.push(B(0,.05,0,8,.1,4.6,{c:G,a:.18,edge:.4,ec:RM}));
  const fr=(x,y,z,w,hh,ry)=>{const tk=.18,dd=.7,o={ry,c:[.08,.17,.06],a:.78,edge:.85,ec:RM};
    const cs=Math.cos(ry),sn=Math.sin(ry);const loc=(lx,ly)=>[x+lx*cs,y+ly,z-lx*sn];
    [[0,hh/2-tk/2,w,tk],[0,-hh/2+tk/2,w,tk]].forEach(a=>{const q=loc(a[0],a[1]);sl.push(B(q[0],q[1],q[2],a[2],a[3],dd,o))});
    [[w/2-tk/2],[-w/2+tk/2]].forEach(a=>{const q=loc(a[0],0);sl.push(B(q[0],q[1],q[2],tk,hh-2*tk,dd,o))})};
  const al=1-h*.85;
  [[-2.2,2.2,-.9,3.1,3.6,.5],[-.7,2.0,-.2,2.8,3.2,.3],[.9,1.8,.5,2.5,2.8,.1],[2.4,1.6,1.2,2.2,2.4,-.1]].forEach((f,i)=>fr(f[0],f[1],f[2],f[3],f[4],f[5]*al+.04*Math.sin(t*.4+i)*(1-h)));
  sl.push(B(.2,.55,1.6,2.4,.9,.9,{c:[.1,.22,.08],a:.75,edge:.85,ec:RM,e:.1+.3*h}));
  sl.push(B(1.5,1.0,1.6,.9,.9+h*.4,.9,{c:[.1,.22,.08],a:.75,edge:.85,ec:RM,e:.1+.3*h}));
  return frame(P,{rim:RM,light:[.8,1,.7]},{slabs:sl,cam:{az:-.5+px*.16+p*.5,el:.3+.03*py,dist:13.5,tx:0,ty:1.7,tz:0,fov:.62,sx:0,sy:0},
    floor:{acc:[.5,.85,.4],pool:[.4,.8,.3],poolR:8,poolI:.22+.2*h,sp:1}});
}

const SCENES={home:sceneHome,about:sceneAbout,accordHero:P=>sceneAccord(Object.assign({},P,{big:true})),accordMid:P=>{const S=sceneAccord(Object.assign({},P,{big:false,grow:clamp(.12+P.p*1.1)}));S.cam.dist=17;S.cam.ty=3.1;S.cam.sy=-.04;return S},closing:P=>sceneAbout(Object.assign({},P,{p:clamp(P.p*1.15)})),people:scenePeople,accord:sceneAccord,connect:sceneConnect,trade:sceneTrade,procurement:sceneProc};
