const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const [,, url, outdir] = process.argv; fs.mkdirSync(outdir,{recursive:true});
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1280,height:900}, deviceScaleFactor:2});
await p.goto(url); await p.waitForTimeout(900); await p.evaluate(()=>document.fonts.ready);
const marks = await p.evaluate(()=>{
  const out=[]; const abs=e=>e.getBoundingClientRect().top+scrollY;
  const cov=document.querySelector('.cover'); out.push({n:'00-cover', t:abs(cov), b:abs(cov)+cov.offsetHeight});
  const ans=document.querySelector('#answer'); out.push({n:'01-recommendation', t:abs(ans), b:abs(ans)+ans.offsetHeight});
  const hs=[...document.querySelectorAll('#apps h4, #wordmark h4, #colour h4, #family h4')];
  hs.forEach((h,i)=>{ const sec=h.closest('section'); const next=hs[i+1]; const end = (next && next.closest('section')===sec)? abs(next) : abs(sec)+sec.offsetHeight-40;
    const slug=h.textContent.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,48);
    out.push({n:String(i+2).padStart(2,'0')+'-'+slug, t:abs(h)-6, b:end-18}); });
  return out;});
for (const m of marks){ const h=Math.round(m.b-m.t); if(h<60) continue; await p.screenshot({path:`${outdir}/${m.n}.png`, clip:{x:0,y:Math.max(0,Math.round(m.t)),width:1280,height:Math.min(h,3000)}, fullPage:true}); }
console.log(marks.length,'shots'); await b.close();})();
