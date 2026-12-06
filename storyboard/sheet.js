const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2000,height:1000}});
await p.goto('file:///home/user/Mun-claude/storyboard/sheet.html');await p.waitForTimeout(600);
await p.screenshot({path:'/home/user/Mun-claude/storyboard/STORYBOARD_Video1.png',fullPage:true});await b.close()})();
