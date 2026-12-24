"""Jana 3 komposisi HyperFrames (9:16, 15s, tanpa suara) untuk Hydra Fresh.

Perlu dalam assets/: a.mp4, b.mp4, c.mp4 (rakaman produk) dan gsap.min.js.
"""
import json, pathlib, shutil

HERE = pathlib.Path(__file__).parent

# shots: (fail, mula dalam klip asal, mula dalam video, tempoh)
END = ("c", 6, 11, 4)
VIDEOS = {
    "skrip-1-pagi": {
        "shots": [("b", 0, 0, 3), ("a", 4.4, 3, 4), ("b", 8.5, 7, 4), END],
        "text": [("PAGI SEBELUM KERJA, DAH LEWAT?", "Capai yang ni dulu"),
                 ("Satu bekas, 3 fungsi", "Lembap • Warna • SPF"),
                 ("Warna dia lembut", "Liputan ringan, nampak natural")],
        "ask": "NAK PAGI TAK KELAM-KABUT?",
        "ticks": ["Kurang step", "Ada tint", "SPF50+"],
    },
    "skrip-2-cuti": {
        "shots": [("c", 0, 0, 3), ("a", 1, 3, 4), ("b", 3.5, 7, 4), END],
        "text": [("CUTI SEKOLAH, ANAK AJAK JALAN?", "Jangan lupa jaga muka"),
                 ("Bekas kecil je", "Muat dalam beg, senang bawa"),
                 ("Berjalan pun ada perlindungan", "SPF50+ PA++++")],
        "ask": "NAK JALAN CUTI, MUKA TETAP SERI?",
        "ticks": ["Pelembap", "Tint", "SPF50+"],
    },
    "skrip-3-makmak": {
        "shots": [("a", 0, 0, 3), ("a", 1, 3, 4), ("a", 4.4, 7, 4), END],
        "text": [("MAK-MAK SIBUK, DIRI SENDIRI LUPA?", "Yang ni untuk awak"),
                 ("Tak payah layer macam-macam!", "Multifungsi: lembap, tint &amp; SPF sekali sapu"),
                 ("Muka nampak sekata", "Kulit rasa lembap")],
        "ask": "MAK PUN NAK NAMPAK SERI, KAN?",
        "ticks": ["Cepat", "Sekata", "SPF50+"],
    },
}
BEATS = [(0, 3), (3, 4), (7, 4)]
TICK = ('<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#ffd60a" stroke-width="4" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M4 13l5 5L20 6"/></svg>')
ARROW = ('<svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke="#ffd60a" stroke-width="3.5" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M18 5L6 17M6 8v9h9"/></svg>')

PAGE = """<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<script src="assets/gsap.min.js"></script>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ width: 1080px; height: 1920px; overflow: hidden; background: #111; font-family: Montserrat; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
  video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
  .shade {{ position: absolute; inset: 0; z-index: 2; background: rgba(12, 8, 4, 0.72); }}
  .cap {{ position: absolute; left: 120px; width: 768px; top: 430px; z-index: 3; text-align: center;
          display: flex; flex-direction: column; align-items: center; gap: 16px; }}
  .main, .sub {{ background: rgba(12, 8, 4, 0.82); border-radius: 24px; }}
  .main {{ color: #fff; font-weight: 900; font-size: 60px; line-height: 1.18; padding: 24px 32px; }}
  .sub {{ color: #ffd60a; font-weight: 700; font-size: 44px; line-height: 1.25; padding: 16px 28px; }}
  .name {{ position: absolute; left: 130px; width: 740px; top: 296px; z-index: 4; display: flex; justify-content: center; }}
  .name div {{ background: #ffd60a; color: #1a1200; font-weight: 900; font-size: 34px; line-height: 1.25; text-align: center;
               padding: 14px 24px; border-radius: 18px; }}
  .end {{ position: absolute; left: 130px; width: 650px; z-index: 3; }}
  .ask {{ top: 430px; color: #fff; font-weight: 900; font-size: 64px; line-height: 1.18; text-align: center; }}
  .ticks {{ top: 700px; display: flex; flex-direction: column; gap: 26px; padding-left: 130px; }}
  .tick {{ display: flex; align-items: center; gap: 22px; color: #ffd60a; font-weight: 700; font-size: 52px; }}
  .btn {{ top: 990px; }}
  .btn div {{ background: #ffd60a; color: #1a1200; font-weight: 900; font-size: 50px; text-align: center;
             padding: 36px 16px; border-radius: 80px; }}
  .arrow {{ top: 1125px; height: 120px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="15" data-width="1080" data-height="1920">
{body}
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
{tweens}
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""


def clip(id_, start, dur, track, inner, cls=""):
    return (f'<div id="{id_}" class="clip {cls}" data-start="{start}" data-duration="{dur}" '
            f'data-track-index="{track}">{inner}</div>')


for name, v in VIDEOS.items():
    out = HERE / name
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(HERE / "assets", out / "assets")
    body, tw = [], []
    for i, (f, src, start, dur) in enumerate(v["shots"]):
        body.append(f'<video id="shot{i}" class="clip" src="assets/{f}.mp4" data-start="{start}" '
                    f'data-duration="{dur}" data-media-start="{src}" data-track-index="0" muted playsinline></video>')
    for i, ((main, sub), (start, dur)) in enumerate(zip(v["text"], BEATS)):
        body.append(clip(f"cap{i}", start, dur, 1,
                         f'<div class="cap"><div class="main" id="m{i}">{main}</div>'
                         f'<div class="sub" id="s{i}">{sub}</div></div>'))
        # Bingkai pertama = hook penuh (jadi thumbnail), tiada animasi masuk.
        if i:
            tw.append(f'tl.fromTo("#m{i}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {start});')
            tw.append(f'tl.fromTo("#s{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.25}}, {start + 0.25});')

    body.append(clip("name", 3, 8, 7, "<div>CHARMS HYDRA FRESH<br>TINTED MOISTURISER</div>", "name"))
    body.append(clip("shade", 11, 4, 2, "", "shade"))
    body.append(clip("ask", 11, 4, 3, f'<div id="askt">{v["ask"]}</div>', "end ask"))
    ticks = "".join(f'<div class="tick" id="t{i}">{TICK}<span>{t}</span></div>' for i, t in enumerate(v["ticks"]))
    body.append(clip("ticks", 11, 4, 4, ticks, "end ticks"))
    body.append(clip("btn", 11, 4, 5, '<div id="btnb">TEKAN BEG KUNING</div>', "end btn"))
    body.append(clip("arrow", 11, 4, 6, f'<div id="arr">{ARROW}</div>', "end arrow"))

    tw.append('tl.fromTo("#askt", {opacity: 0, scale: 0.85}, {opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}, 11);')
    for i in range(3):
        tw.append(f'tl.fromTo("#t{i}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: 0.3, ease: "power3.out"}}, {11.5 + i * 0.4});')
    tw.append('tl.fromTo("#btnb", {opacity: 0, scale: 0.6}, {opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}, 12.7);')
    tw.append('tl.fromTo("#btnb", {scale: 1}, {scale: 1.06, duration: 0.3, yoyo: true, repeat: 5, immediateRender: false}, 13.05);')
    tw.append('tl.fromTo("#arr", {opacity: 0}, {opacity: 1, duration: 0.2}, 13);')
    tw.append('tl.fromTo("#arr", {x: 0, y: 0}, {x: -18, y: 18, duration: 0.3, yoyo: true, repeat: 5, immediateRender: false}, 13.05);')

    (out / "index.html").write_text(PAGE.format(body="\n".join(body), tweens="\n".join("  " + t for t in tw)))
    (out / "meta.json").write_text(json.dumps({"id": name, "name": name}))
