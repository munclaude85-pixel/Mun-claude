const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:1200}});
await p.goto('file://'+path.resolve('sheet6.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.screenshot({path:'STORYBOARD_Promo1212_V6_IntelligenceSerum.png',fullPage:true});await b.close()})();
