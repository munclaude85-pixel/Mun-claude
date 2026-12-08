const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'tiktok.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const i of [1,2,3]) await p.locator('#t'+i).screenshot({path:path.join(__dirname,`tiktok_cover_V${i}.jpg`),type:'jpeg',quality:95});
console.log(await p.evaluate(()=>[...document.querySelectorAll('.lbl')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top%1940),Math.round(r.right),Math.round(r.height)]})));await b.close()})();
