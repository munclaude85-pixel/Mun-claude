# Jana index.html: ubah teks atau masa di sini, kemudian jalankan `python3 build.py`.
import re
# (klip, mula, tempoh, arah masuk)
clips = [("muka",0,3,""),("kering",3,2,"x"),("kilau",5,1.5,"z"),("pegang",6.5,1.5,"y"),("kacau",8,2,"x"),("bekas",10,2,"z"),("belah",12,3,"y")]
# (id, mula, tempoh, atas px, tajuk, baris kecil). Perkataan dalam *bintang* diwarnakan.
texts = [
 ("hook",0,3,310,"Selalu keluar rumah,|*jeragat makin gelap?*",""),
 ("kering",3,2,310,"Kulit pun rasa|*kering sampai tak selesa?*",""),
 ("essence",5,3,310,"Mula dengan *Essence*","Nano Hyaluronic Acid,|kulit terasa lembap"),
 ("tinted",8,2,310,"Terus sapu|*Hydra Tinted*","SPF50+ PA++++ untuk harian"),
 ("iron",10,2,310,"Siap ada|*Iron Oxides!*","Bantu lindung dari cahaya|yang buat jeragat makin gelap"),
 ("cta",12,3,800,"Nak kulit lembap,|*jeragat pun terjaga?*","Tengok beg kuning sekarang 👇"),
]
def words(s):
    out = []
    for line in s.split("|"):
        hl, row = False, []
        for w in line.split(" "):
            if w.startswith("*"): hl = True
            row.append(f'<span class="w{" hl" if hl else ""}">{w.strip("*")}</span>')
            if w.endswith("*"): hl = False
        out.append('<p class="line">' + " ".join(row) + "</p>")
    return "".join(out)
v, anim = [], []
for i,(n,s,d,way) in enumerate(clips):
    dur = d if i == len(clips)-1 else d + 0.25   # bertindih sedikit untuk peralihan
    v.append(f'      <video id="v-{n}" class="clip" style="z-index:{i}" src="assets/{n}.mp4" data-start="{s}" data-duration="{dur}" data-track-index="{i%2}" muted playsinline></video>')
    frm = {"x":"{xPercent:100}","y":"{yPercent:100}","z":"{scale:1.35,opacity:0}"}.get(way)
    if frm:
        to = "{scale:1,opacity:1" if way=="z" else "{xPercent:0,yPercent:0"
        anim.append(f'      tl.fromTo("#v-{n}", {frm}, {to}, duration:0.28, ease:"power3.out"}}, {s});')
t = []
for i,s,d,y,a,b in texts:
    t.append(f'      <div id="t-{i}" class="clip text" style="top:{y}px" data-start="{s}" data-duration="{d}" data-track-index="2"><div class="big">{words(a)}</div>' + (f'<div class="small">{words(b)}</div>' if b else '') + '</div>')
    anim.append(f'      tl.fromTo("#t-{i} .big .w", {{opacity:0, y:50, scale:0.6}}, {{opacity:1, y:0, scale:1, duration:0.25, stagger:0.09, ease:"back.out(2)"}}, {s+0.05});')
    if b: anim.append(f'      tl.fromTo("#t-{i} .small .w", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.2, stagger:0.05, ease:"power2.out"}}, {s+0.4});')
v, t, anim = "\n".join(v), "\n".join(t), "\n".join(anim)
open("index.html","w").write(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Poppins", sans-serif; }}
      video {{ position:absolute; inset:0; width:1080px; height:1920px; object-fit:cover; }}
      .text {{ position:absolute; left:90px; width:900px; z-index:20; text-align:center; }}
      .line {{ line-height:1.28; }}
      .w {{ display:inline-block; margin:0 8px; color:#fff; paint-order:stroke fill; -webkit-text-stroke:12px #2b1a08; text-shadow:0 7px 20px rgba(0,0,0,0.55); }}
      .big .w {{ font-weight:900; font-size:66px; }}
      .big .w.hl {{ color:#ffc93c; font-size:72px; }}
      .small {{ margin-top:14px; }}
      .small .w {{ font-weight:800; font-size:46px; color:#fff; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="15" data-width="1080" data-height="1920">
{v}
{t}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused:true }});
{anim}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
