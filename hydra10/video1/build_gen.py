import json,os
os.chdir('/home/user/Mun-claude/hydra10/video1')
CSS="""@font-face{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf');font-weight:400 900}
#root{position:absolute;inset:0;font-family:Inter,sans-serif;color:#4A3220}
.p{position:absolute;left:120px;background:rgba(251,245,236,.95);border-radius:26px;padding:32px 38px;box-shadow:0 18px 44px rgba(0,0,0,.28)}
.bar{width:84px;height:6px;background:#B8862B;border-radius:3px;margin-bottom:20px}
.h{font-family:'Cinzel',serif;font-weight:700;line-height:1.1;color:#4A3220}
.g{color:#946515}
.s{font-size:34px;font-weight:400;line-height:1.35;margin-top:12px;color:#5b4532}
.chips{display:flex;gap:14px;margin-top:20px}
.chip{padding:12px 26px;border-radius:40px;background:#9C6E1C;color:#fff;font-weight:700;font-size:30px}
.row{display:flex;align-items:center}
.num{flex:none;display:flex;align-items:center;justify-content:center;width:88px;height:88px;border-radius:50%;background:#9C6E1C;color:#fff;font:900 48px Inter;margin-right:24px}
.ico{display:flex;gap:20px;margin-top:22px}
.ib{flex:1;background:#fff;border-radius:20px;padding:18px;text-align:center;font-weight:700;font-size:30px;border:2px solid #E8C27A}
.ib svg{width:72px;height:72px;display:block;margin:0 auto 8px}
.ib2{display:inline-flex;align-items:center;gap:10px;padding:8px 22px 8px 12px;border-radius:40px;background:#fff;border:2px solid #E8C27A;font-weight:700;font-size:30px}
.ib2 svg{width:40px;height:40px}
.card{position:absolute;background:#fff;border:6px solid #fff;border-radius:14px;box-shadow:0 22px 56px rgba(0,0,0,.5);overflow:hidden}
.card img{width:100%;display:block}
.tag{position:absolute;background:#3E4A2E;color:#fff;font-weight:700;font-size:28px;padding:10px 22px;border-radius:30px}
.pill{display:inline-block;padding:12px 40px;border-radius:60px;background:#9C6E1C;color:#fff;font-weight:900;font-size:38px;margin-top:14px}
.ln{font-weight:700;font-size:31px;color:#4A3220;margin-top:10px}
.ln2{font-size:30px;color:#5b4532;margin-top:6px}"""
DROP='<svg viewBox="0 0 64 64"><path d="M32 6C22 22 14 31 14 41a18 18 0 0 0 36 0C50 31 42 22 32 6z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/></svg>'
SUN='<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="12" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><g stroke="#B8862B" stroke-width="4" stroke-linecap="round"><path d="M32 4v9M32 51v9M4 32h9M51 32h9M12 12l6 6M46 46l6 6M12 52l6-6M46 18l6-6"/></g></svg>'
BAG='<svg viewBox="0 0 64 64" style="width:42px;height:42px;vertical-align:-9px;margin-right:10px"><path d="M10 22h44l-4 34H14z" fill="#FFD21F" stroke="#4A3220" stroke-width="3" stroke-linejoin="round"/><path d="M22 26v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#4A3220" stroke-width="4" stroke-linecap="round"/></svg>'
# (id, dur, html, tweens)
up=lambda sel,t,d=0.35:f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:{d},ease:"power3.out"}},{t});'
pop=lambda sel,t:f'tl.fromTo("{sel}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{t});'
S=[
("hook",2.0,f'''<div id="hook-p" class="p" style="top:288px;width:768px;padding:22px 32px"><div class="h" style="font-size:64px">Pagi sibuk?</div><div class="s" style="font-size:31px;margin-top:6px">Cuba 3 langkah ini.</div></div>''',
 'tl.fromTo("#hook-p",{y:18},{y:0,duration:0.5,ease:"power3.out"},0);'),
("need",2.0,f'''<div id="need-p" class="p" style="top:288px;width:768px;padding:22px 32px"><div class="h" style="font-size:40px">Kulit perlu <span class="g">2 perkara</span>:</div><div class="chips" style="margin-top:14px"><span id="need-a" class="ib2">{DROP}Lembapan</span><span id="need-b" class="ib2">{SUN}Lindung UV</span></div></div>''',
 up("#need-p",0.05)+pop("#need-a",0.35)+pop("#need-b",0.6)),
("prod",2.0,'''<div id="prod-p" class="p" style="top:300px;width:768px"><div class="bar"></div><div class="h" style="font-size:58px">CHARMS Hydra Fresh</div><div class="s" style="margin-top:6px">Tinted Moisturiser <b>SPF50+ PA++++</b></div><div class="chips"><span id="prod-c1" class="chip">Lembap</span><span id="prod-c2" class="chip">Lindung</span><span id="prod-c3" class="chip">Tint</span></div></div>''',
 up("#prod-p",0.05)+pop("#prod-c1",0.4)+pop("#prod-c2",0.52)+pop("#prod-c3",0.64)),
("st1",2.0,'''<div id="st1-p" class="p" style="top:288px;width:768px;padding:22px 30px"><div class="row"><span id="st1-n" class="num" style="width:76px;height:76px;font-size:42px">1</span><div><div class="h" style="font-size:44px">Titikkan</div><div class="s" style="margin-top:2px;font-size:29px">pada dahi, pipi, hidung &amp; dagu</div></div></div></div></div>''',
 up("#st1-p",0.05)+pop("#st1-n",0.2)),
("st2",2.0,'''<div id="st2-p" class="p" style="top:288px;width:768px;padding:22px 30px"><div class="row"><span id="st2-n" class="num" style="width:76px;height:76px;font-size:42px">2</span><div><div class="h" style="font-size:44px">Ratakan</div><div class="s" style="margin-top:2px;font-size:29px">perlahan ke seluruh wajah</div></div></div></div></div>''',
 up("#st2-p",0.05)+pop("#st2-n",0.2)),
("st3",2.0,'''<div id="st3-p" class="p" style="top:288px;width:768px;padding:22px 30px"><div class="row"><span id="st3-n" class="num" style="width:76px;height:76px;font-size:42px">3</span><div><div class="h" style="font-size:44px">Tepuk lembut</div><div class="s" style="margin-top:2px;font-size:29px">hingga sebati. <b id="st3-ok">Siap!</b></div></div></div></div></div>''',
 up("#st3-p",0.05)+pop("#st3-n",0.2)+'tl.fromTo("#st3-ok",{opacity:0},{opacity:1,duration:0.25},0.55);'),
("bukti",2.0,'''<div id="bukti-p" class="p" style="top:300px;width:768px"><div class="h" style="font-size:52px">Bukan sekadar <span class="g">cantik</span></div><div class="s" style="font-size:32px;margin-top:8px">Ada laporan ujian SPF &amp; sijil halal.</div></div>
<div id="bukti-c1" class="card" style="left:140px;top:560px;width:330px"><img src="assets/img/spf.jpg" alt="Laporan ujian SPF"></div>
<div id="bukti-c2" class="card" style="left:430px;top:640px;width:330px"><img src="assets/img/halal.jpg" alt="Sijil Halal"></div>
<div id="bukti-t1" class="tag" style="left:150px;top:960px">Laporan ujian SPF</div><div id="bukti-t2" class="tag" style="left:500px;top:960px">Sijil Halal</div>''',
 up("#bukti-p",0.05)+'tl.fromTo("#bukti-c1",{x:-220,opacity:0,rotation:-12},{x:0,opacity:1,rotation:-4,duration:0.45,ease:"power3.out"},0.25);tl.fromTo("#bukti-c2",{x:220,opacity:0,rotation:10},{x:0,opacity:1,rotation:3,duration:0.45,ease:"power3.out"},0.45);'+pop("#bukti-t1",0.75)+pop("#bukti-t2",0.85)),
("cta",2.6,f'''<div id="cta-p" class="p" style="top:288px;width:768px;text-align:center;padding:22px 30px"><div class="h" style="font-size:38px">Lembap. Terlindung.<br><span class="g">Tona nampak sekata.</span></div><div id="cta-b" class="pill">Dapatkan sekarang</div><div id="cta-l" class="ln">{BAG}Tekan beg kuning</div><div class="ln2">Saiz 5g · 15g · 30g</div></div>''',
 up("#cta-p",0.0)+pop("#cta-b",0.2)+'tl.fromTo("#cta-l",{opacity:0,y:12},{opacity:1,y:0,duration:0.3,ease:"power3.out"},0.35);tl.to("#cta-b",{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"},1.4);'),
]
hosts=[];vids=[];t=0.0
for i,(sid,d,html,tw) in enumerate(S,1):
    open(f'compositions/{sid}.html','w').write(f'''<template>
<style>
{CSS}
</style>
<div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{html}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{tw}
window.__timelines["{sid}"] = tl;
</script>
</template>
''')
    if sid=='cta':
        vids.append(f'<div id="ctabg" class="clip" data-start="{t:.2f}" data-duration="{d}" data-track-index="4" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,#FBF5EC 0%,#F1E2C6 100%);z-index:1"></div>')
        vids.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{d}" data-track-index="0" muted playsinline style="position:absolute;left:150px;top:600px;width:780px;height:1387px;object-fit:cover;border-radius:30px;box-shadow:0 20px 50px rgba(74,50,32,.35);z-index:2"></video>')
    else:
        vids.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{d}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
    hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t:.2f}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>')
    t+=d
TOTAL=round(t,2)
sfx=[("whoosh-short",1.97,0.45),("pop",2.36,0.5),("pop",2.61,0.45),("whoosh",3.95,0.4),("sparkle",4.12,0.45),
     ("click-soft",6.22,0.6),("click-soft",8.22,0.6),("click-soft",10.22,0.6),("sparkle",10.55,0.4),
     ("whoosh-short",11.97,0.45),("pop",12.77,0.45),("pop",12.87,0.4),("whoosh",13.97,0.4),("pop",14.22,0.5)]
auds=[f'<audio id="fx{j}" class="clip" src="assets/sfx/{n}.mp3" data-start="{s}" data-track-index="{2 + (j%2)}" data-volume="{v}"></audio>' for j,(n,s,v) in enumerate(sfx,1)]
open('index.html','w').write(f'''<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(hosts)}
{chr(10).join(auds)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
''')
print("total",TOTAL)
