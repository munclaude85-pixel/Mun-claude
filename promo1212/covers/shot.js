const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('covers.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const i of [1,2,3,4,5]) await p.locator('#c'+i).screenshot({path:`cover_V${i}.jpg`,type:'jpeg',quality:92});
console.log(await p.$$eval('.t',ts=>ts.map(t=>{const r=t.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top%1920),Math.round(r.right),Math.round(r.bottom%1920)]})));await b.close()})();
