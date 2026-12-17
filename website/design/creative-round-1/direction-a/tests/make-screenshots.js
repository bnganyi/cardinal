/* Direction A screenshots (deviceScaleFactor 1). Run like run.js. Output: ../screenshots/ */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const DIR=path.resolve(__dirname,'..');const URL='file://'+path.join(DIR,'index.html');const OUT=path.join(DIR,'screenshots');fs.mkdirSync(OUT,{recursive:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const ARGS=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];
async function open(b,w,h,q,opt={}){const ctx=await b.newContext(Object.assign({viewport:{width:w,height:h},deviceScaleFactor:1},opt));const p=await ctx.newPage();await p.goto(URL+q);await sleep(900);return p}
const full=async p=>{const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<=H;y+=260){await p.evaluate(y=>scrollTo(0,y),y);await sleep(150)}await sleep(1500);await p.evaluate(()=>window.__A.pin(true));await sleep(4000);await p.evaluate(()=>scrollTo(0,0));await sleep(900)};
const to=async(p,sel,pos='center')=>{await p.evaluate(([s,pos])=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();const top=pos==='top'?r.top+scrollY-84:r.top+scrollY-(innerHeight-r.height)/2;scrollTo(0,Math.max(0,top))},[sel,pos]);await sleep(2600)};
(async()=>{const b=await chromium.launch({args:ARGS});
for(const [tag,w,h] of [['1440',1440,900],['390',390,844]]){
 // hero, two pointer/scroll states
 let p=await open(b,w,h,'');await p.mouse.move(w*.2,h*.25);await sleep(3800);await p.screenshot({path:`${OUT}/${tag}-01-home-hero-a.png`});
 await p.mouse.move(w*.9,h*.85);await p.evaluate(()=>scrollTo(0,Math.round(innerHeight*.45)));await sleep(2600);await p.screenshot({path:`${OUT}/${tag}-02-home-hero-b-scrolled.png`});
 await to(p,'#products','top');await p.screenshot({path:`${OUT}/${tag}-03-home-products.png`});
 await to(p,'.pcard[data-p=accord]');await p.mouse.move(w*.5,h*.5);await sleep(1500);await p.screenshot({path:`${OUT}/${tag}-04-home-accord-card-hover.png`});
 await to(p,'#company');await p.screenshot({path:`${OUT}/${tag}-05-home-about.png`});
 // full page home
 await full(p);await p.screenshot({path:`${OUT}/${tag}-06-home-full.png`,fullPage:true});await p.context().close();
 // accord
 p=await open(b,w,h,'#/accord');await sleep(3400);await p.screenshot({path:`${OUT}/${tag}-07-accord-top.png`});
 await to(p,'.agrid');await p.screenshot({path:`${OUT}/${tag}-08-accord-groups.png`});
 await full(p);await p.screenshot({path:`${OUT}/${tag}-09-accord-full.png`,fullPage:true});await p.context().close();
 // reduced motion
 p=await open(b,w,h,'',{reducedMotion:'reduce'});await sleep(1800);await p.screenshot({path:`${OUT}/${tag}-10-reduced-motion-hero.png`});await p.context().close();
 // no webgl
 p=await open(b,w,h,'?gl=0');await sleep(1800);await p.screenshot({path:`${OUT}/${tag}-11-no-webgl-hero.png`});await p.context().close();
}
// frame strips
{const w=1100,h=680;
 let p=await open(b,w,h,'');await p.context().close();
 const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});p=await ctx.newPage();await p.goto(URL);
 for(let i=0;i<6;i++){await p.screenshot({path:`${OUT}/_strip-hero-${i}.png`});await sleep(i<2?300:500)}
 // scroll evolution strip
 await sleep(2500);for(let i=0;i<5;i++){await p.evaluate(y=>scrollTo(0,y),i*150);await sleep(1600);await p.screenshot({path:`${OUT}/_strip-scroll-${i}.png`})}
 await p.evaluate(()=>scrollTo(0,0));await sleep(1500);
 // pointer parallax strip
 const pts=[[.1,.2],[.5,.5],[.9,.8]];for(let i=0;i<3;i++){await p.mouse.move(w*pts[i][0],h*pts[i][1]);await sleep(1800);await p.screenshot({path:`${OUT}/_strip-pointer-${i}.png`})}
 // transition: scroll to accord card, click, shoot
 await to(p,'.pcard[data-p=accord]');await p.mouse.move(w*.5,h*.5);await sleep(600);
 const link=await p.$('.pcard.link a.stretch');await link.click();
 for(let i=0;i<6;i++){await sleep(i===0?120:230);await p.screenshot({path:`${OUT}/_strip-transition-${i}.png`})}
 await sleep(2500);await p.screenshot({path:`${OUT}/_strip-transition-6.png`});
 await ctx.close()}
await b.close();console.log('shots done')})();
