const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/Mun-claude/storyboard/frames.html');await p.waitForTimeout(800);
for(const guide of [false,true]){
 await p.evaluate(g=>document.querySelectorAll('.f').forEach(e=>e.classList.toggle('guide',g)),guide);
 for(let i=1;i<=6;i++){await p.locator('#f'+i).screenshot({path:`/home/user/Mun-claude/storyboard/frame${i}${guide?'_guide':''}.png`});}
}
await b.close()})();
