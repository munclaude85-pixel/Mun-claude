const { chromium } = require('playwright');
const S='/tmp/claude-0/s/987036156507/scratchpad/cv/', FONT='/home/user/Mun-claude/hydra10/_shared/fonts/Montserrat.woff2', OUT='/tmp/claude-0/s/987036156507/scratchpad/cvnew/';
const base=`@font-face{font-family:M;src:url(file://${FONT})}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:M;position:relative;background:#000}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}.g{color:#F5B54A}`;
const C={
7:{img:'M_6.0.png',pos:'55% 25%',css:`.bg{background-size:auto 150%!important}.sh{position:absolute;top:0;left:0;right:0;height:1100px;background:linear-gradient(rgba(0,0,0,.7),rgba(0,0,0,0))}.seal{position:absolute;top:250px;right:80px;width:230px;height:230px;border-radius:50%;background:#1E7B45;border:8px solid #fff;color:#fff;text-align:center;font-weight:900;font-size:42px;line-height:1.05;padding-top:58px;box-shadow:0 10px 40px rgba(0,0,0,.5)}.t{position:absolute;top:360px;left:80px;right:80px;color:#fff;text-shadow:0 6px 26px rgba(0,0,0,.7)}.h{font-weight:900;font-size:110px;line-height:1.02}.k{display:inline-block;margin-top:26px;background:#fff;color:#1E7B45;font-weight:800;font-size:46px;padding:12px 30px;border-radius:40px}`,
 html:`<div class=sh></div><div class=seal>HALAL<br>JAKIM</div><div class=t><div class=h>Halal ke<br><span class=g>produk ni?</span></div><div class=k>Ini buktinya &#8594;</div></div>`},
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [v,c] of Object.entries(C)){require("fs").writeFileSync(`${S}../cvh/c${v}.html`,`<html><style>${base}${c.css}</style><body><div class=bg style="background-image:url(file://${S}${c.img});background-position:${c.pos}"></div>${c.html}</body></html>`);await p.goto(`file://${S}../cvh/c${v}.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${OUT}cover_V${v}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
