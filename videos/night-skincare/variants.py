# Two 15 s variants (B: problem/solution, C: three reasons). Run from videos/night-skincare.
import os, shutil, wave, numpy as np
exec(open("build.py").read().split("S={}")[0])   # reuse CSS, scene(), clip()
D=15.0; sr=44100
def sfx(path, tings, click_at):
    s=np.zeros(int(sr*D)); rng=np.random.default_rng(7)
    def put(at,sig):
        i=int(at*sr); e=min(len(s),i+len(sig)); s[i:e]+=sig[:e-i]
    x=np.arange(int(0.3*sr))/sr; env=np.minimum(1,x/0.01)*np.exp(-x*14)
    ting=(0.14*np.sin(2*np.pi*880*x)+0.07*np.sin(2*np.pi*1320*x))*env
    for t in tings: put(t,ting)
    y=np.arange(int(0.03*sr))/sr
    for at,g,f in ((click_at,1.0,1800),(click_at+0.08,0.7,2400)):
        put(at,g*(0.3*np.diff(rng.standard_normal(len(y)+1))*np.exp(-y*500)+0.45*np.sin(2*np.pi*f*y)*np.exp(-y*260)))
    w=wave.open(path,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(s,-1,1)*32767).astype("<i2").tobytes()); w.close()
def top(n,dur,html,at=0): return clip(n,dur,"top:295px",html,at)
def low(n,dur,html,at=0): return clip(n,dur,"top:520px",html,at)
def tag(t,size=56,cls="tag"): return f'<div class="{cls}" style="font-size:{size}px">{t}</div>'
def gold(t): return f'<span style="color:#ffd86b">{t}</span>'
def brown(t): return f'<span style="color:#b5651d">{t}</span>'
def cta(name,dur,headline):
    body=(top("c-top",dur,tag(headline,52))+
      clip("c-bot",dur,"top:520px",'<div class="dark" style="font-size:36px">CHARMS Advance Night Spa</div><br><div id="c-btn" class="tag gold" style="font-size:52px;margin-top:18px">Tekan beg kuning<br>SEKARANG</div>',0.2))
    return scene(name,dur,"",body,'pop("#c-top > div",.05);pop("#c-bot > div",.2);')
def build(folder, scenes, vids, tings, click_at):
    os.makedirs(folder+"/compositions",exist_ok=True); os.makedirs(folder+"/assets",exist_ok=True); os.makedirs(folder+"/renders",exist_ok=True)
    for f in ("gsap.min.js","footage-blur.mp4","produk.jpg","review2.jpg"): shutil.copy("assets/"+f, folder+"/assets/"+f)
    for f in ("hyperframes.json","package.json",".gitignore"): shutil.copy(f, folder+"/"+f)
    sfx(folder+"/assets/sfx.wav", tings, click_at)
    for k,(a,d,h) in scenes.items(): open(f"{folder}/compositions/{k}.html","w").write(h)
    v="".join(f'<video id="v{i}" class="clip" src="assets/footage-blur.mp4" muted playsinline data-start="{a}" data-duration="{d}" data-media-start="{m}" data-track-index="0"></video>\n' for i,(a,d,m) in enumerate(vids,1))
    hosts="".join(f'<div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n' for k,(a,d,_) in scenes.items())
    page=open("index.html").read(); head=page[:page.index('<div id="root"')]
    open(folder+"/index.html","w").write(head+f'''<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{v}{hosts}<audio id="sfx" src="assets/sfx.wav" data-start="0" data-duration="{D}" data-track-index="2" data-volume="1"></audio>
</div>
<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script>
</body></html>
''')

# B: problem -> solution
B={}
B["b-hook"]=(0,3.2,scene("b-hook",3.2,"",
  top("h1",3.2,tag("Bangun pagi,",70,"tag gold")+"<br>"+tag("muka rasa kering?",60))+
  clip("h2",3.2,"top:575px",tag("Nampak kusam pula?",46,"dark"),1.0),
  'tl.fromTo("#h1 > div",{scale:1.1},{scale:1,duration:.35},0);pop("#h2 > div",1.0);'))
B["b-sebab"]=(3.2,3.3,scene("b-sebab",3.3,"",
  top("s1",3.3,tag("Mungkin malam tadi<br>awak "+brown("skip skincare"),52))+
  low("s2",3.3,tag("Masa tidur, kulit perlukan<br>"+gold("kelembapan"),42,"dark"),1.2),
  'pop("#s1 > div",.05);pop("#s2 > div",1.2);'))
B["b-produk"]=(6.5,3.3,scene("b-produk",3.3,"#bg{position:absolute;inset:0;background:#f3e9dc}#ph{width:720px;border-radius:32px;display:block;margin:0 auto;box-shadow:0 20px 60px rgba(60,40,20,.25)}",
  '<div id="bg"></div>'+top("p1",3.3,tag("Cuba night cream ni",52,"tag gold"))+
  clip("p2",3.3,"top:410px",'<img id="ph" src="assets/produk.jpg" alt="">')+
  clip("p3",3.3,"top:1080px",tag("Ringan &amp; tak melekit",40,"dark"),1.0),
  'pop("#p1 > div",.05);tl.fromTo("#ph",{scale:.93},{scale:1,duration:3.2,ease:"none"},0);pop("#p3 > div",1.0);'))
B["b-review"]=(9.8,2.7,scene("b-review",2.7,"#bg2{position:absolute;inset:0;background:linear-gradient(#3a2c22,#1d1712)}",
  '<div id="bg2"></div>'+top("r1",2.7,tag("Pengguna kata:",54,"tag gold"))+
  clip("r2",2.7,"top:560px;left:150px;width:750px",'<div id="card" style="background:#fff;border-radius:24px;padding:16px"><img src="assets/review2.jpg" alt="" style="width:100%;display:block"></div>')+
  clip("r3",2.7,"top:860px",'<div style="font-size:28px;line-height:1.3">*Pengalaman pengguna.<br>Hasil berbeza ikut individu.</div>'),
  'pop("#r1 > div",0);pop("#card",.2);'))
B["b-cta"]=(12.5,2.5,cta("b-cta",2.5,"Malam ni<br>"+brown("jangan skip lagi")))
build("../night-skincare-b", B, [(0,3.2,8.0),(3.2,3.3,2.0),(12.5,2.5,9.8)], (0.05,1.0,3.2,4.4,6.5,7.5,9.8,10.0,12.5), 13.0)

# C: three reasons
C={}
C["c-hook"]=(0,2.6,scene("c-hook",2.6,"",
  top("h1",2.6,tag("3 SEBAB",96,"tag gold")+"<br>"+tag("jangan skip night cream",50)),
  'tl.fromTo("#h1 > div",{scale:1.1},{scale:1,duration:.35},0);'))
def reason(n,dur,num,title,sub):
    return scene(n,dur,"",top("a",dur,tag(num,80,"tag gold")+"<br>"+tag(title,48))+
      clip("b",dur,"top:620px",tag(sub,40,"dark"),0.7),'pop("#a",.05);pop("#b > div",.7);')
C["c-satu"]=(2.6,3.0,reason("c-satu",3.0,"1","Kunci kelembapan","sementara awak tidur"))
C["c-dua"]=(5.6,3.0,reason("c-dua",3.0,"2","Ada Niacinamide","bantu sekata warna kulit"))
C["c-tiga"]=(8.6,3.0,reason("c-tiga",3.0,"3","Ada Tripeptide","bantu kulit rasa anjal"))
C["c-cta"]=(11.6,3.4,cta("c-cta",3.4,"Dah tahu kan?<br>"+brown("Mula malam ni")))
build("../night-skincare-c", C, [(0,2.6,8.2),(2.6,3.0,2.0),(5.6,3.0,9.0),(8.6,3.0,2.6),(11.6,3.4,8.6)], (0.05,2.6,3.3,5.6,6.3,8.6,9.3,11.6), 12.1)
