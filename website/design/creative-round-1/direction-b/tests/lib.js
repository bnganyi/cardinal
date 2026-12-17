const {chromium}=require('playwright'),path=require('path');
exports.URL='file://'+path.join(__dirname,'..','index.html');
exports.launch=async()=>chromium.launch();
exports.open=async(b,{w=1440,h=900,rm=false,hash='',dsf=1,touch=false}={})=>{
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:dsf,reducedMotion:rm?'reduce':'no-preference',hasTouch:touch,isMobile:touch});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto(exports.URL+hash);
  await p.waitForFunction(()=>document.querySelectorAll('.slot.is-ready').length>=1,null,{timeout:20000});
  p.errs=errs;return p};
exports.allReady=async(p,n)=>{await p.evaluate(()=>window.__b.ensureAll());await p.waitForFunction((n)=>document.querySelectorAll('.slot.is-ready').length>=n,n,{timeout:60000})};
