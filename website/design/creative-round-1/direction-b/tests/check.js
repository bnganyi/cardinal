// Direction B checks. Run:  NODE_PATH=$(npm root -g):<dir with axe-core> node tests/check.js
const L=require('./lib.js'),fs=require('fs'),path=require('path');
const axeSrc=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
const C=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','shared','content.json'),'utf8'));
const res=[];const ok=(n,pass,info='')=>{res.push({n,pass,info});console.log((pass?'PASS ':'FAIL ')+n+(info?'  '+info:''))};
const lum=(r,g,b)=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const allowedStrings=()=>{const out=[];const walk=o=>{if(typeof o==='string')out.push(o);else if(Array.isArray(o))o.forEach(walk);else if(o&&typeof o==='object')for(const k of Object.keys(o))if(k!=='source'&&k!=='notes'&&k!=='key')walk(o[k])};walk(C);return out};
const norm=s=>s.replace(/\s+/g,' ').trim();
(async()=>{const b=await L.launch();
 const allowed=norm(allowedStrings().join(' '));
 /* 1. copy fidelity, per route and viewport */
 for(const hash of ['','#/accord']){const p=await L.open(b,{hash});await L.allReady(p,2);await p.waitForTimeout(2500);
  const texts=await p.evaluate(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const e=n.parentElement;if(e.closest('script,style,canvas,[hidden],[aria-hidden=true]'))continue;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;out.push(t)}return out});
  const extra=texts.filter(t=>t!=='Skip to content'&&!allowed.includes(norm(t)));
  ok('copy: every visible text node is approved copy ('+(hash||'#/')+')',extra.length===0,extra.length?JSON.stringify(extra.slice(0,5)):texts.length+' text nodes');
  const hay=await p.evaluate(()=>document.querySelector('.view:not([hidden])').textContent.replace(/\s+/g,' '));
  const need=hash?[C.accord.headline,C.accord.lead,C.accord.closing,C.accord.groups[1].paragraph,...C.accord.groups[0].items.map(i=>i.b+' '+i.t)]:[C.home.intro,C.home.about[0],C.home.about[1],...C.home.products.map(p=>p.text)];
  const miss=need.filter(s=>!hay.includes(norm(s)));ok('copy: every required passage present word for word ('+(hash||'#/')+')',miss.length===0,miss.length?JSON.stringify(miss):need.length+' passages');
  await p.context().close()}
 /* 2. axe, both routes, both widths, both motion modes */
 for(const [w,h] of [[1440,900],[390,844]])for(const hash of ['','#/accord'])for(const rm of [false,true]){
  const p=await L.open(b,{w,h,hash,rm});await L.allReady(p,hash?2:8);await p.waitForTimeout(2600);
  const ys=hash?[0,1.2,2.4]:[0,1,2,4,5.5,7,9];
  let viol=[];for(const k of ys){await p.evaluate(([k,h])=>scrollTo(0,k*h),[k,h]);await p.waitForTimeout(rm?200:900);await p.addScriptTag({content:axeSrc}).catch(()=>{});const r=await p.evaluate(()=>axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}));viol.push(...r.violations.map(v=>v.id+':'+v.nodes.length+' '+v.nodes[0].target.join(' ')))}
  viol=[...new Set(viol)];ok(`axe ${w}px ${hash||'#/'} ${rm?'reduced-motion':'motion'}`,viol.length===0,viol.join(' | '));await p.context().close()}
 /* 3. reflow and 200% */
 for(const hash of ['','#/accord']){for(const w of [320,360,390,768,1024,1440,1920]){const p=await L.open(b,{w,h:800,hash});await L.allReady(p,hash?2:8);await p.waitForTimeout(1200);
   const o=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));ok(`reflow ${w}px ${hash||'#/'}`,o.sw<=o.cw,o.sw+'/'+o.cw);await p.context().close()}
  const p=await L.open(b,{w:1280,h:800,hash});await L.allReady(p,hash?2:8);await p.evaluate(()=>{document.documentElement.style.fontSize='200%'});await p.waitForTimeout(800);
  const o=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));ok('200% text size '+(hash||'#/'),o.sw<=o.cw,o.sw+'/'+o.cw);await p.context().close()}
 /* 4. keyboard */
 {const p=await L.open(b,{});await L.allReady(p,8);const seq=[];for(let i=0;i<14;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const e=document.activeElement,cs=getComputedStyle(e);return [e.textContent.trim().slice(0,22)||e.getAttribute('aria-label'),cs.outlineStyle,cs.outlineWidth]}))}
  const bad=seq.filter(s=>s[1]==='none'||parseFloat(s[2])<2);ok('keyboard: first 14 tab stops show a focus outline',bad.length===0,seq.map(s=>s[0]).join(' > '));
  ok('keyboard: skip link is first',seq[0][0]==='Skip to content');await p.context().close()}
 fs.writeFileSync(path.join(__dirname,'results.json'),JSON.stringify(res,null,1));
 const f=res.filter(r=>!r.pass).length;console.log(`\n${res.length-f} pass, ${f} fail`);await b.close();process.exit(f?1:0)})();
