# Jana index.html: ubah teks atau masa di sini, kemudian jalankan `python3 build.py`.
clips = [("muka",0,3),("duo1",3,2),("serap",5,1.5),("essence",6.5,2),("tinted",8.5,1.5),("jar",10,2),("duo",12,3)]
# (id, mula, tempoh, kedudukan atas px, baris besar, baris kecil)
texts = [
 ("hook",0,3,1330,"Kulit kering, jeragat<br>pula makin jelas?",""),
 ("combo",3,2,230,"Haa, cuba combo ni!",""),
 ("essence",5,3.5,230,"Mula-mula,<br>sapu Essence dulu","Nano Hyaluronic Acid<br>bantu kulit rasa lembap"),
 ("tinted",8.5,3.5,230,"Lepas tu,<br>sapu Hydra Tinted","Warna kulit nampak sekata<br>Ada Aloe Vera, Vitamin E<br>dan SPF50+ PA++++"),
 ("cta",12,3,230,"Kulit nampak<br>lembap &amp; sekata","Cuba tengok<br>beg kuning sekarang 👇"),
]
v = "\n".join(f'      <video id="v-{n}" class="clip" src="assets/{n}.mp4" data-start="{s}" data-duration="{d}" data-track-index="0" muted playsinline></video>' for n,s,d in clips)
t = "\n".join(f'      <div id="t-{i}" class="clip text" style="top:{y}px" data-start="{s}" data-duration="{d}" data-track-index="1"><div class="in"><p class="big">{a}</p>' + (f'<p class="small">{b}</p>' if b else '') + '</div></div>' for i,s,d,y,a,b in texts)
a = "\n".join(f'      tl.fromTo("#t-{i} .in", {{opacity:0, y:40, scale:0.92}}, {{opacity:1, y:0, scale:1, duration:0.3, ease:"back.out(1.6)"}}, {s});' for i,s,*_ in texts)
open("index.html","w").write(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:1080px; height:1920px; font-family:"Montserrat", sans-serif; }}
      video {{ position:absolute; inset:0; width:1080px; height:1920px; object-fit:cover; z-index:0; }}
      .text {{ position:absolute; left:100px; width:880px; z-index:1; text-align:center; }}
      .in {{ display:flex; flex-direction:column; align-items:center; gap:18px; }}
      .big {{ background:#fff; color:#2b1a12; font-weight:900; font-size:60px; line-height:1.3; padding:26px 36px; border-radius:30px; }}
      .small {{ background:#f6c945; color:#2b1a12; font-weight:700; font-size:46px; line-height:1.3; padding:16px 30px; border-radius:22px; }}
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
{a}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
