const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'covers.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const i of [1,2,3]) await p.locator('#c'+i).screenshot({path:path.join(__dirname,`cover_V${i}.jpg`),type:'jpeg',quality:93});
const bad=await p.evaluate(()=>{const o=[];document.querySelectorAll('.c').forEach(c=>{const f=c.getBoundingClientRect();c.querySelectorAll('.t').forEach(e=>{const r=e.getBoundingClientRect();
 const box=e.classList.contains('big')||e.classList.contains('tag')||e.classList.contains('foot')||e.classList.contains('brand')&&c.id!='c1'?null:1;
 const x=r.left-f.left,y=r.top-f.top,x2=r.right-f.left,y2=r.bottom-f.top; if(x<60||y<150||x2>960||y2>1540)o.push(c.id+' '+e.className+' '+[x,y,x2,y2].map(Math.round))})});return o});
console.log('SAFE:',bad);await b.close()})();
