// node render.js <scene> <w> <h> <out.png> [json opts]   — renders one procedural plate to PNG for review
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const dir=path.join(__dirname,'..','source','img');
(async()=>{const [scene,w,h,out,opts]=process.argv.slice(2);
 const src=fs.readdirSync(dir).filter(f=>f.endsWith('.js')).sort().map(f=>fs.readFileSync(path.join(dir,f),'utf8')).join('\n');
 const b=await chromium.launch();const p=await b.newPage();
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('log',m.text()));
 await p.setContent('<html><body></body></html>');
 await p.addScriptTag({content:'(function(){'+src+';window.Img=Img;})()'});
 const t0=Date.now();
 const url=await p.evaluate(([s,w,h,o])=>{const t=performance.now();const r=Img.render(s,+w,+h,JSON.parse(o||'{}'));const L=r.layers;const c=document.createElement('canvas');c.width=L[0].width;c.height=L[0].height;const x=c.getContext('2d');L.forEach(l=>x.drawImage(l,0,0));if(r.glow){x.globalCompositeOperation='screen';x.drawImage(r.glow,0,0)}return [c.toDataURL('image/png'),performance.now()-t]},[scene,w,h,opts||'{}']);
 fs.writeFileSync(out,Buffer.from(url[0].split(',')[1],'base64'));console.log(scene,w+'x'+h,Math.round(url[1])+'ms');await b.close()})();
