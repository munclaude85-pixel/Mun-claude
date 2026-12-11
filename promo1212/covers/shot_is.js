const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/covers_is.html');await p.waitForTimeout(800);
for(const n of [6,7,8,9]){await (await p.$('#c'+n)).screenshot({path:`cover_V${n}.jpg`,type:'jpeg',quality:92});}await b.close()})();
