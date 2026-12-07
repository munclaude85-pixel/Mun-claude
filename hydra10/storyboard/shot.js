const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('v1_frames.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const g of [false,true]){await p.evaluate(g=>document.body.classList.toggle('guide',g),g);
 for(let i=1;i<=8;i++) await p.locator('#f'+i).screenshot({path:`v1_frame${i}${g?'_guide':''}.png`});}
// safe-zone check: every text/card element must sit inside safe box
const bad=await p.evaluate(()=>{const out=[];document.querySelectorAll('.f').forEach(f=>{const fr=f.getBoundingClientRect();
 f.querySelectorAll('.panel,.card,.tag').forEach(e=>{const r=e.getBoundingClientRect();const x=r.left-fr.left,y=r.top-fr.top,x2=r.right-fr.left,y2=r.bottom-fr.top;
 if(x<55||y<245||x2>905||y2>1445) out.push(f.id+' '+e.className+' '+[x,y,x2,y2].map(Math.round))})});return out});
console.log('SAFE-ZONE ISSUES:',bad.length?bad:'none');await b.close()})();
