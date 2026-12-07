const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1200}});
await p.goto('file://'+path.resolve('v1_sheet.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.screenshot({path:'STORYBOARD_Video1.png',fullPage:true});await b.close()})();
