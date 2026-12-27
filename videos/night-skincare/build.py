D=20.0
CSS = """
#root{position:absolute;inset:0;font-family:Montserrat,sans-serif;color:#fff;text-align:center}
.abs{position:absolute;left:120px;width:840px}
.tag{display:inline-block;padding:14px 30px;border-radius:18px;background:#fff;color:#1d1712;font-weight:900;line-height:1.2}
.dark{display:inline-block;padding:14px 30px;border-radius:18px;background:rgba(20,14,10,.86);color:#fff;font-weight:700;line-height:1.3}
.gold{background:#ffd86b;color:#1d1712}
"""
def scene(name,dur,css,body,anim):
    return f'''<template>
<style>{CSS}{css}</style>
<div id="root" data-composition-id="{name}" data-width="1080" data-height="1920">
{body}
</div>
<script>
(function(){{
const tl = gsap.timeline({{ paused: true }});
const pop=(s,at)=>tl.fromTo(s,{{opacity:0,scale:.7,y:30}},{{opacity:1,scale:1,y:0,duration:.3,ease:"back.out(2)"}},at);
{anim}
window.__timelines["{name}"] = tl;
}})();
</script>
</template>
'''
def clip(i,dur,style,inner,start=0):
    return f'<div id="{i}" class="clip abs" data-start="{start}" data-duration="{round(dur-start,2)}" style="{style}">{inner}</div>'
S={}
S["hook"]=(0,3.2,scene("hook",3.2,"",
 clip("hook-top",3.2,"top:295px",'<div id="hook-a" class="tag gold" style="font-size:86px">JANGAN SKIP</div><br><div id="hook-b" class="tag" style="font-size:62px;margin-top:14px">NIGHT SKINCARE!</div>')+
 clip("hook-bot",3.2,"top:575px",'<div class="dark" style="font-size:46px">kalau nak kulit<br>nampak <span style="color:#ffd86b">awet muda</span></div>',0.8),
 'tl.fromTo("#hook-a",{scale:1.12},{scale:1,duration:.35,ease:"power3.out"},0);\ntl.fromTo("#hook-b",{rotation:-3},{rotation:0,duration:.35},0);\npop("#hook-bot > div",.8);'))
S["kenapa"]=(3.2,3.6,scene("kenapa",3.6,"",
 clip("why-top",3.6,"top:295px",'<div class="tag" style="font-size:54px">Waktu tidur = masa<br>kulit <span style="color:#b5651d">berehat &amp; pulih</span></div>')+
 clip("why-bot",3.6,"top:500px",'<div class="dark" style="font-size:42px">Selalu skip? Kulit mudah<br>nampak <span style="color:#ffd86b">kering &amp; kusam</span></div>',1.5),
 'pop("#why-top > div",.05);\npop("#why-bot > div",1.5);'))
rows="".join(f'<div id="ing{i}" style="margin-bottom:10px"><div class="dark" style="width:720px;font-size:28px;padding:8px 20px"><span style="color:#ffd86b;font-size:34px;font-weight:900">{a}</span><br>{b}</div></div>' for i,(a,b) in enumerate([("Niacinamide","bantu sekata warna kulit"),("Tripeptide","bantu kulit rasa anjal"),("Tangerine Extract","bantu cerahkan kulit")],1))
S["bahan"]=(6.8,4.6,scene("bahan",4.6,"#bg{position:absolute;inset:0;background:#f3e9dc}#ph{width:520px;border-radius:32px;display:block;margin:0 auto;box-shadow:0 20px 60px rgba(60,40,20,.25)}",
 '<div id="bg"></div>'+
 clip("ing-title",4.6,"top:292px",'<div class="tag gold" style="font-size:52px">Malam ni, bagi kulit:</div>')+
 clip("ing-photo",4.6,"top:400px",'<img id="ph" src="assets/bahan.jpg" alt="">')+
 clip("ing-list",4.6,"top:890px;left:160px;width:720px",rows),
 'pop("#ing-title > div",.05);\ntl.fromTo("#ph",{scale:.92},{scale:1,duration:4.5,ease:"none"},0);\npop("#ing1",.9);pop("#ing2",1.9);pop("#ing3",2.9);'))
cards="".join(f'<div id="rv{i}" style="background:#fff;border-radius:24px;padding:14px;margin-bottom:22px;box-shadow:0 14px 40px rgba(0,0,0,.3)"><img src="assets/review{i}.jpg" alt="" style="width:100%;display:block"></div>' for i in (1,2,3))
S["review"]=(11.4,4.6,scene("review",4.6,"#bg2{position:absolute;inset:0;background:linear-gradient(#3a2c22,#1d1712)}",
 '<div id="bg2"></div>'+
 clip("rv-title",4.6,"top:295px",'<div class="tag gold" style="font-size:54px">Apa kata pengguna?</div>')+
 clip("rv-cards",4.6,"top:415px;left:160px;width:760px",cards)+
 clip("rv-note",4.6,"top:1160px;left:150px;width:720px",'<div style="font-size:28px;line-height:1.3;opacity:.85">*Pengalaman pengguna.<br>Hasil berbeza ikut individu.</div>'),
 'pop("#rv-title > div",0);\npop("#rv1",.3);pop("#rv2",1.6);pop("#rv3",2.9);'))
S["cta"]=(16.0,4.0,scene("cta",4.0,"",
 clip("cta-top",4,"top:295px",'<div class="tag" style="font-size:56px">Mula night routine<br><span style="color:#b5651d">MALAM NI</span></div>')+
 clip("cta-bot",4,"top:520px",'<div class="dark" style="font-size:36px">CHARMS Advance Night Spa</div><br><div id="cta-btn" class="tag gold" style="font-size:52px;margin-top:18px">Tekan beg kuning</div>',0.5),
 'pop("#cta-top > div",.05);\npop("#cta-bot > div",.5);\ntl.fromTo("#cta-btn",{scale:.9},{scale:1.06,duration:.4,yoyo:true,repeat:3,ease:"sine.inOut"},1.2);'))
for k,(a,d,h) in S.items(): open(f"compositions/{k}.html","w").write(h)
vids=[("v1",0,3.2,8.0),("v2",3.2,3.6,2.0),("v3",16.0,4.0,8.6)]
v="".join(f'<video id="{i}" class="clip" src="assets/footage-blur.mp4" muted playsinline data-start="{a}" data-duration="{d}" data-media-start="{m}" data-track-index="0"></video>\n' for i,a,d,m in vids)
hosts="".join(f'<div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n' for k,(a,d,_) in S.items())
open("index.html","w").write(f'''<!doctype html>
<html lang="ms">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#1d1712}}#root{{position:relative;width:1080px;height:1920px}}video{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}#root>div{{position:absolute;inset:0;z-index:5}}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{v}{hosts}<audio id="music" src="assets/music.wav" data-start="0" data-duration="{D}" data-track-index="2" data-volume="1"></audio>
<audio id="sfx" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="3" data-volume="1"></audio>
</div>
<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script>
</body></html>
''')
