const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'frames.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ids=await p.$$eval('.f',fs=>fs.map(f=>f.id));
for(const g of [false,true]){await p.evaluate(g=>document.body.classList.toggle('guide',g),g);
 for(const id of ids) await p.locator('#'+id).screenshot({path:path.join(__dirname,`out/${id}${g?'_guide':''}.png`)});}
const bad=await p.evaluate(()=>{const out=[];document.querySelectorAll('.f').forEach(f=>{const fr=f.getBoundingClientRect();
 f.querySelectorAll('.p,.card,.tag,.inset').forEach(e=>{const r=e.getBoundingClientRect();const x=r.left-fr.left,y=r.top-fr.top,x2=r.right-fr.left,y2=r.bottom-fr.top;
 if(x<60||y<150||x2>960||y2>1540) out.push(f.id+' '+e.className+' '+[x,y,x2,y2].map(Math.round))})});return out});
console.log('SAFE-ZONE ISSUES:',bad.length?bad:'none');await b.close()})();
