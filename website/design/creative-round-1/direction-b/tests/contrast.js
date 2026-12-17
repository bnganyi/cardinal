// Worst-case text contrast over imagery. For every visible text run: hide the text, screenshot, take the
// lightest (for light text) or darkest (for dark text) 0.5% of the pixels behind it, and compare with the text colour.
const L=require('./lib.js'),fs=require('fs'),path=require('path');
const lum=(r,g,b)=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
(async()=>{const b=await L.launch(),dec=await (await b.newContext()).newPage(),out=[];let worst=[];
 const states=[];
 for(const [w,h,tag] of [[1440,900,'1440'],[390,844,'390'],[320,640,'320']]){
  states.push({w,h,tag,hash:'',name:'hero A',y:0});
  states.push({w,h,tag,hash:'',name:'hero B',y:0,cycle:true});
  for(let i=0;i<5;i++)states.push({w,h,tag,hash:'',name:'card '+i,card:i});
  states.push({w,h,tag,hash:'',name:'products band',sel:'#products',off:-40});states.push({w,h,tag,hash:'',name:'products entering',sel:'#products',off:-90});states.push({w,h,tag,hash:'',name:'products leaving',sel:'#products',off:150});states.push({w,h,tag,hash:'',name:'about',sel:'#company'});states.push({w,h,tag,hash:'',name:'footer',sel:'#contact'});
  states.push({w,h,tag,hash:'#/accord',name:'accord hero',y:0});states.push({w,h,tag,hash:'#/accord',name:'accord groups',sel:'.groups',off:60});states.push({w,h,tag,hash:'#/accord',name:'accord credit unions',sel:'.cu'});states.push({w,h,tag,hash:'#/accord',name:'accord closing',sel:'.closing'});
 }
 let cur=null,p=null;
 for(const s of states){const key=s.w+s.hash;if(cur!==key){if(p)await p.context().close();p=await L.open(b,{w:s.w,h:s.h,hash:s.hash});await L.allReady(p,s.hash?2:8);await p.waitForTimeout(2400);if(!s.hash)await p.evaluate(()=>window.__b.stopCycle());cur=key}
  if(s.hash==='')await p.evaluate(()=>{const a=document.querySelector('[data-slot=hero-a]');if(!a.classList.contains('is-on')){window.__b.cycleHero()}});
  if(s.cycle)await p.evaluate(()=>window.__b.cycleHero());
  if(s.card!=null){const y=await p.evaluate(i=>{const c=document.querySelectorAll('.pcard')[i];return c.getBoundingClientRect().top+scrollY},s.card);await p.evaluate(y=>scrollTo(0,y),y)}
  else if(s.sel){await p.evaluate(([sel,off])=>{const e=document.querySelector(sel);scrollTo(0,e.getBoundingClientRect().top+scrollY+(off||0))},[s.sel,s.off||0])}
  else await p.evaluate(y=>scrollTo(0,y),s.y||0);
  await p.waitForTimeout(2600);
  const runs=await p.evaluate(()=>{const r=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const e=n.parentElement;if(e.closest('script,style,canvas,[hidden],.skip'))continue;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none')continue;const hd=document.querySelector('.hdr'),hb=hd.getBoundingClientRect().height;const rg=document.createRange();rg.selectNodeContents(n);for(const q of rg.getClientRects()){if(q.top<hb-2&&!e.closest('.hdr'))continue;if(q.width<2||q.height<2||q.bottom<0||q.top>innerHeight||q.right<0||q.left>innerWidth)continue;const m=cs.color.match(/[\d.]+/g).map(Number);r.push({t:t.slice(0,30),x:Math.max(0,q.left),y:Math.max(0,q.top),w:Math.min(q.right,innerWidth)-Math.max(0,q.left),h:Math.min(q.bottom,innerHeight)-Math.max(0,q.top),c:m,fs:parseFloat(cs.fontSize),fw:+cs.fontWeight})}}return r});
  await p.addStyleTag({content:'*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}'});
  const shot=(await p.screenshot()).toString('base64');await p.evaluate(()=>{document.head.lastChild.remove()});
  const stats=await dec.evaluate(async([b64,runs])=>{const bl=await (await fetch('data:image/png;base64,'+b64)).blob(),bm=await createImageBitmap(bl),cv=new OffscreenCanvas(bm.width,bm.height),x=cv.getContext('2d');x.drawImage(bm,0,0);
   const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};
   return runs.map(r=>{const d=x.getImageData(Math.floor(r.x),Math.floor(r.y),Math.max(1,Math.ceil(r.w)),Math.max(1,Math.ceil(r.h))).data,ls=[];for(let i=0;i<d.length;i+=4)ls.push(.2126*f(d[i])+.7152*f(d[i+1])+.0722*f(d[i+2]));ls.sort((a,b)=>a-b);const n=ls.length,hi=ls[Math.min(n-1,Math.floor(n*.995))],lo=ls[Math.floor(n*.005)];
    const lt=.2126*f(r.c[0])+.7152*f(r.c[1])+.0722*f(r.c[2]),a=r.c.length>3?r.c[3]:1,light=lt>0.179;const bg=light?hi:lo,eff=a*lt+(1-a)*bg,ratio=light?(eff+.05)/(bg+.05):(bg+.05)/(eff+.05),large=r.fs>=24||(r.fs>=18.66&&r.fw>=700);return {t:r.t,ratio:Math.round(ratio*100)/100,need:large?3:4.5,fs:r.fs}})},[shot,runs]);
  const bad=stats.filter(q=>q.ratio<q.need),minr=Math.min(...stats.map(q=>q.ratio/q.need));
  out.push({w:s.w,state:s.name,n:stats.length,bad:bad.length,minMargin:Math.round(minr*100)/100,worst:bad.slice(0,3)});console.log((bad.length?'FAIL ':'PASS ')+s.w+'px '+s.name+'  runs '+stats.length+'  worst ratio/need '+Math.round(minr*100)/100+(bad.length?'  '+JSON.stringify(bad.slice(0,3)):''))}
 fs.writeFileSync(path.join(__dirname,'contrast.json'),JSON.stringify(out,null,1));
 const nb=out.reduce((a,o)=>a+(o.bad?1:0),0);console.log(nb?'\n'+nb+' states with failures':'\nall states pass');await b.close();process.exit(nb?1:0)})();
