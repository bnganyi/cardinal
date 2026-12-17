/* Worst-case text contrast over the animated scenes. For each state, text is made transparent, the page is screenshotted,
   and python measures the brightest 0.5% of pixels behind each text box; contrast is computed against the real text colour. */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const DIR=path.resolve(__dirname,'..');const URL='file://'+path.join(DIR,'index.html');
const OUT=process.argv[2]||'/tmp/claude-0/s/457164069427/scratchpad/dirA/contrast';fs.mkdirSync(OUT,{recursive:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const jobs=[];
for(const [w,h] of [[1440,900],[390,844]]){for(const route of ['','#/accord']){
 const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await ctx.newPage();await p.goto(URL+route);await sleep(3200);
 const stops=await p.evaluate(()=>{const r=document.querySelector('.route:not([hidden])');const sel=['.hero','.pcard','.about','.agrid','.inst','.closing','.foot'];const out=[];sel.forEach(s=>r.parentElement.parentElement.querySelectorAll(s).forEach((e,i)=>{if(!e.closest('[hidden]'))out.push([s,i])}));return out});
 let k=0;
 for(const [sel,i] of stops){
  for(const pos of [[.5,.5],[.08,.1],[.92,.9]]){
   await p.evaluate(([s,i])=>{const e=document.querySelectorAll(s)[i];const rr=e.getBoundingClientRect();const top=rr.height>innerHeight?rr.top+scrollY:rr.top+scrollY-(innerHeight-rr.height)/2;scrollTo(0,Math.max(0,top))},[sel,i]);
   await p.mouse.move(w*pos[0],h*pos[1]);await sleep(2600);
   // text elements + colours (computed before hiding)
   const els=await p.evaluate(()=>{const out=[];document.querySelectorAll('.route:not([hidden]) :is(h1,h2,h3,p,b,span,a):not(.w):not(.tick)').forEach(e=>{const t=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).length||e.classList.contains('w')||e.querySelector('.w');if(!t)return;const r=e.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight||r.width<2||r.top+r.height/2<76)return;const cs=getComputedStyle(e);const bg=cs.backgroundColor;out.push({n:e.tagName.toLowerCase()+'.'+(e.className||''),t:e.textContent.trim().slice(0,28),c:cs.color,bg,x:r.left,y:r.top,w:r.width,h:r.height,fs:parseFloat(cs.fontSize),fw:cs.fontWeight})});
     document.querySelectorAll('header .top nav a,.top nav a,.foot nav a').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;const cs=getComputedStyle(e);out.push({n:'nav',t:e.textContent.trim(),c:cs.color,bg:'rgba(0, 0, 0, 0)',x:r.left,y:r.top,w:r.width,h:r.height,fs:parseFloat(cs.fontSize),fw:cs.fontWeight})});return out});
   await p.addStyleTag({content:'*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}.btn svg,.btn svg *{stroke:transparent!important}'});
   const f=`${OUT}/s-${w}-${route?'acc':'home'}-${k}.png`;await p.screenshot({path:f});
   await p.evaluate(()=>{[...document.querySelectorAll('style')].filter(s=>s.textContent.startsWith('*{color:transparent')).forEach(s=>s.remove())});
   jobs.push({file:f,els,w,h,state:`${w}px ${route||'#/'} ${sel}[${i}] pointer ${pos}`});k++;
  }}
 await ctx.close()}}
fs.writeFileSync(OUT+'/jobs.json',JSON.stringify(jobs));console.log('jobs',jobs.length);await b.close()})();
