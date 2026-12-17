/* Direction A checks (headless Chromium, software GL). Run:
   cd <scratch>/webtest && NODE_PATH=$(npm root -g):$PWD/node_modules node <this file>
   Writes results.json and results.md next to this file. Not a test with people, real devices or assistive technology. */
const {chromium}=require('playwright');
const fs=require('fs'),path=require('path'),zlib=require('zlib');
const DIR=path.resolve(__dirname,'..');
const URL='file://'+path.join(DIR,'index.html');
const axeSrc=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
const content=JSON.parse(fs.readFileSync(path.join(DIR,'..','shared','content.json'),'utf8'));
const R=[];const log=(id,ok,detail)=>{R.push({id,ok,detail});console.log((ok?'PASS ':'FAIL ')+id+' '+detail)};
const ARGS=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function open(b,w,h,hash,opt={}){const ctx=await b.newContext(Object.assign({viewport:{width:w,height:h},deviceScaleFactor:1},opt));const p=await ctx.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')p.errs.push(m.text())});await p.goto(URL+(hash||''));await sleep(900);return p}
async function revealAll(p){const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<=H;y+=300){await p.evaluate(y=>scrollTo(0,y),y);await sleep(120)}await sleep(1200);await p.evaluate(()=>scrollTo(0,0));await sleep(700)}

(async()=>{
const b=await chromium.launch({args:ARGS});

/* 1. console errors + load */
{const p=await open(b,1440,900,'');await sleep(2500);
 const m=await p.evaluate(()=>({gl:document.documentElement.dataset.gl,first:performance.getEntriesByName('first-scene-drawn')[0]&&Math.round(performance.getEntriesByName('first-scene-drawn')[0].startTime),dcl:Math.round(performance.timing.domContentLoadedEventEnd-performance.timing.navigationStart),frames:window.__A.frames}));
 log('T01 loads, WebGL2, no console errors',m.gl==='webgl2'&&p.errs.length===0,`gl=${m.gl}, errors=${p.errs.length}, DOMContentLoaded ${m.dcl} ms, first scene drawn at ${m.first} ms (software GL)`);
 await p.context().close()}

/* 2. file weight */
{const f=fs.readFileSync(path.join(DIR,'index.html'));const gz=zlib.gzipSync(f).length;const html=f.toString();
 const font=(html.match(/@font-face[^}]*}/g)||[]).join('').length;const css=html.match(/<style>([\s\S]*?)<\/style>/)[1].length-font;const js=html.match(/<script>([\s\S]*?)<\/script>/)[1].length;
 log('T02 weight',(css+js)/1024<450,`index.html ${Math.round(f.length/1024)} KB, gzip ${Math.round(gz/1024)} KB; CSS+JS ${Math.round((css+js)/1024)} KB of 450 budget; fonts ${Math.round(font/1024)} KB (base64 woff2); no network requests`)}

/* 3. no network */
{const ctx=await b.newContext({viewport:{width:1440,height:900}});const p=await ctx.newPage();const reqs=[];p.on('request',r=>{if(!r.url().startsWith('file:')&&!r.url().startsWith('data:'))reqs.push(r.url())});await p.goto(URL);await sleep(1500);log('T03 no external requests',reqs.length===0,reqs.length+' non-file requests');await ctx.close()}

/* 4. reflow at widths, both routes, incl. 200% root font size */
for(const route of ['','#/accord']){for(const w of [320,360,390,768,1024,1440]){
 for(const zoom of [100,200]){
  const p=await open(b,w,Math.round(w<500?800:900),route);await p.evaluate(z=>document.documentElement.style.fontSize=z+'%',zoom);await sleep(500);
  const o=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth}));
  if(!(zoom===200&&w>=1024))log(`T04 no horizontal scroll ${route||'#/'} ${w}px @${zoom}%`,o.sw<=o.iw,`scrollWidth ${o.sw} / viewport ${o.iw}`);
  await p.context().close()}}}

/* 5. copy fidelity: every visible text block is approved copy */
const approved=new Set();const add=s=>{if(typeof s==='string')approved.add(s.replace(/\s+/g,' ').trim())};
(function walk(o){if(typeof o==='string')add(o);else if(Array.isArray(o))o.forEach(walk);else if(o&&typeof o==='object')for(const k in o)if(k!=='source'&&k!=='notes')walk(o[k])})(content);
add('Skip to content');
for(const route of ['','#/accord']){const p=await open(b,1440,900,route);await revealAll(p);
 const blocks=await p.evaluate(()=>{const out=[];const vis=e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);return cs.display!=='none'&&cs.visibility!=='hidden'&&e.closest('[hidden]')==null&&(r.width>0||r.height>0)};
  document.querySelectorAll('h1,h2,h3,p,li>b,li>span,a,.nm,.kd,.skip').forEach(e=>{if(!vis(e))return;const t=e.textContent.replace(/\s+/g,' ').trim();if(t)out.push({tag:e.tagName.toLowerCase(),cls:e.className,t})});return out});
 const bad=blocks.filter(x=>!approved.has(x.t)&&!(x.tag==='li'));
 // anchors containing other blocks (e.g. none) handled by direct match
 log(`T05 copy fidelity ${route||'#/'}`,bad.length===0,`${blocks.length} visible text blocks checked against content.json; unapproved: ${bad.length}${bad.length?' '+JSON.stringify(bad.slice(0,4)):''}`);
 // forbidden wording scan
 const text=(await p.evaluate(()=>document.body.innerText)).toLowerCase();
 const re=/(coming soon|in development|under construction|roadmap|first release|next phase|launch|beta|pilot|available now|live now|where we'?re (starting|headed)|ambition|longer-term|currently|upcoming|planned|will be)/;
 const m=text.match(re);log(`T06 no status/rollout wording ${route||'#/'}`,!m,m?('matched: '+m[0]):'none of the scanned phrases present');
 await p.context().close()}

/* 7. axe */
for(const route of ['','#/accord']){for(const [w,h] of [[1440,900],[390,844]]){
 const p=await open(b,w,h,route);await revealAll(p);await p.evaluate(s=>{const sc=document.createElement('script');sc.textContent=s;document.head.appendChild(sc)},axeSrc);
 const res=await p.evaluate(async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}));
 log(`T07 axe ${route||'#/'} ${w}px`,res.violations.length===0,`${res.violations.length} violations, ${res.passes.length} rules passed${res.violations.length?': '+res.violations.map(v=>v.id+'('+v.nodes.length+')').join(', '):''}`);
 await p.context().close()}}

/* 8. keyboard */
{const p=await open(b,1440,900,'');const seq=[];for(let i=0;i<12;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const e=document.activeElement;const cs=getComputedStyle(e);return{t:(e.getAttribute('aria-label')||e.textContent).trim().slice(0,24),outline:(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>=2)||(e.closest('.pcard.link')&&getComputedStyle(e.closest('.pcard.link')).outlineStyle!=='none'),}}))}
 const allOutline=seq.every(s=>s.outline);log('T08 keyboard: tab order starts at skip link and every stop shows a 2px+ focus outline',seq[0].t==='Skip to content'&&allOutline,seq.map(s=>s.t.replace(/\s+/g,' ')+(s.outline?'':' [NO OUTLINE]')).join(' > '));
 // activate Accord card link by keyboard
 await p.evaluate(()=>document.querySelector('.pcard.link a.stretch').focus());await p.keyboard.press('Enter');await sleep(2600);
 const r=await p.evaluate(()=>({route:document.documentElement.dataset.route,veil:!!document.querySelector('.veil'),hash:location.hash,focus:document.activeElement&&document.activeElement.tagName}));
 log('T09 Enter on the Accord card moves to the Accord page, veil removed, focus on heading',r.route==='accord'&&!r.veil&&r.focus==='H1',JSON.stringify(r));
 await p.goBack();await sleep(1500);const r2=await p.evaluate(()=>document.documentElement.dataset.route);log('T09b browser Back returns to home',r2==='home',r2);
 await p.context().close()}

/* 9. reduced motion */
for(const route of ['','#/accord']){
 const p=await open(b,1440,900,route,{reducedMotion:'reduce'});await sleep(1800);
 const m=await p.evaluate(()=>{const anim=document.getAnimations().filter(a=>a.playState==='running').length;const w=[...document.querySelectorAll('h1 .w>span')].map(e=>getComputedStyle(e).transform);const f0=window.__A.frames;
   const cv=document.querySelector('.route:not([hidden]) .hero canvas');const c=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;let n=0;for(let i=3;i<c.length;i+=97*4)if(c[i]>20)n++;
   return{anim,transformed:w.filter(t=>t!=='none').length,f0,painted:n}});
 await sleep(1500);const f1=await p.evaluate(()=>window.__A.frames);
 log(`T10 reduced motion ${route||'#/'}: composed static frame, no running animations, render loop idle`,m.anim===0&&m.transformed===0&&m.painted>200&&f1-m.f0<=2,`running animations ${m.anim}, offset words ${m.transformed}, painted samples ${m.painted}, frames in 1.5 s ${f1-m.f0}`);
 if(!route){await p.evaluate(()=>scrollTo(0,1400));await sleep(900);const sc=await p.evaluate(()=>window.scrollY);log('T10b reduced motion: no scroll hijack (scrollY follows the request)',sc===1400,'scrollY '+sc)}
 await p.context().close()}

/* 10. no-WebGL fallback */
for(const route of ['','#/accord']){const p=await open(b,1440,900,'?gl=0'+route);await sleep(1500);
 const m=await p.evaluate(()=>{const cv=document.querySelector('.route:not([hidden]) .hero canvas');const c=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;let n=0;for(let i=3;i<c.length;i+=97*4)if(c[i]>20)n++;return{gl:document.documentElement.dataset.gl,n}});
 log(`T11 no-WebGL fallback paints the composition ${route||'#/'}`,m.gl==='2d'&&m.n>300&&p.errs.length===0,`mode ${m.gl}, painted samples ${m.n}, errors ${p.errs.length}`);await p.context().close()}

/* 11. pause when hidden */
{const p=await open(b,1440,900,'');await sleep(1500);const a=await p.evaluate(()=>window.__A.frames);
 await p.evaluate(()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))});await sleep(1200);const b1=await p.evaluate(()=>window.__A.frames);await sleep(1200);const c=await p.evaluate(()=>window.__A.frames);
 log('T12 render loop stops when the tab is hidden',c-b1<=1,`frames while hidden over 1.2 s: ${c-b1} (visible loop ran ${b1-a} in 1.2 s)`);await p.context().close()}

/* 12. off-screen targets do not render */
{const p=await open(b,1440,900,'');await sleep(1500);const vis=await p.evaluate(()=>window.__A.targets.map(t=>t.name+':'+(t.vis?1:0)).join(' '));
 const nv=await p.evaluate(()=>window.__A.targets.filter(t=>t.vis).length);log('T13 only on-screen scenes are active',nv<=2,'visible targets at load: '+vis);await p.context().close()}

/* 13. mobile: tap target sizes */
{const p=await open(b,390,844,'');const small=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);return r.width>0&&cs.display!=='none'&&(r.height<24||r.width<24)}).map(e=>(e.getAttribute('aria-label')||e.textContent).trim().slice(0,20)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height)));
 log('T14 touch targets at least 24 CSS px (WCAG 2.2 AA minimum)',small.length===0,small.length?small.join(','):'all links/buttons >= 24 px');await p.context().close()}

fs.writeFileSync(path.join(__dirname,'results.json'),JSON.stringify(R,null,1));
const pass=R.filter(r=>r.ok).length;
fs.writeFileSync(path.join(__dirname,'results.md'),`# Direction A checks\n\nHeadless Chromium with software GL, ${new Date().toISOString().slice(0,10)}. Lab checks only: no people, no real devices, no assistive technology.\n\n**${pass} pass, ${R.length-pass} fail**\n\n| Check | Result | Detail |\n|---|---|---|\n`+R.map(r=>`| ${r.id} | ${r.ok?'pass':'**FAIL**'} | ${r.detail.replace(/\|/g,'/')} |`).join('\n')+'\n');
console.log(`\n${pass} pass, ${R.length-pass} fail`);await b.close();
})();
