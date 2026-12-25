"""Jana 3 komposisi HyperFrames (9:16, 15s, tanpa suara) untuk Hydra Fresh.

Perlu dalam assets/: a.mp4, b.mp4, c.mp4 (rakaman produk) dan gsap.min.js.
"""
import json, pathlib, shutil

HERE = pathlib.Path(__file__).parent

# shots: (fail, mula dalam klip asal, mula dalam video, tempoh, top)
# "top" = berapa px klip diturunkan supaya bekas tak ditutup teks.
# Kaca lut sinar putih; setiap video ada bentuk kad, urutan klip, gerakan teks dan penutup sendiri.
VIDEOS = {
    "skrip-1-pagi": {
        "style": "pagi", "shots": [("b", 0, 0, 3, 220), ("a", 4.4, 3, 4, 220), ("b", 8.5, 7, 4, 220), ("c", 6, 11, 4, 360)],
        "text": [("PAGI SEBELUM KERJA, DAH LEWAT?", "Capai yang ni dulu"),
                 ("Satu bekas, 3 fungsi", "Lembap • Warna<br>SPF50+ PA++++"),
                 ("Warna dia lembut", "Liputan ringan, nampak natural")],
        "ask": "NAK PAGI TAK KELAM-KABUT?",
        "ticks": ["Kurang step", "Ada tint", "SPF50+ PA++++"],
    },
    "skrip-2-cuti": {
        "style": "cuti", "shots": [("c", 0, 0, 3, 220), ("a", 1, 3, 4, 220), ("b", 3.5, 7, 4, 220), ("b", 0, 11, 4, 220)],
        "text": [("CUTI SEKOLAH, ANAK AJAK BERCUTI?", "Jangan lupa jaga muka"),
                 ("Bekas kecil je", "Muat dalam beg, senang bawa"),
                 ("Berjalan pun ada perlindungan", "SPF50+ PA++++")],
        "ask": "NAK JALAN CUTI, MUKA TETAP SERI?",
        "ticks": ["Pelembap", "Tint", "SPF50+ PA++++"],
    },
    "skrip-3-makmak": {
        "style": "mak", "shots": [("a", 4.4, 0, 3, 220), ("a", 1, 3, 4, 220), ("b", 7, 7, 4, 220), ("c", 8, 11, 4, 220)],
        "text": [("MAK-MAK SIBUK, NAK NAMPAK SERI JUGA?", "Yang ni memang untuk awak"),
                 ("Tak payah layer macam-macam!", "Multifungsi: lembap, tint &amp; SPF50+ PA++++"),
                 ("Muka nampak sekata", "Kulit rasa lembap")],
        "ask": "MAK PUN NAK NAMPAK SERI, KAN?",
        "ticks": ["Cepat", "Sekata", "SPF50+ PA++++"],
    },
}
BEATS = [(0, 3), (3, 4), (7, 4)]
TICK = ('<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#ffe14d" stroke-width="4" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M4 13l5 5L20 6"/></svg>')
ARROW = ('<svg width="84" height="84" viewBox="0 0 24 24" fill="none" stroke="#ffd60a" stroke-width="4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M18 5L6 17M6 8v9h9"/></svg>')

PAGE = """<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<script src="assets/gsap.min.js"></script>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f6f2ea; font-family: Montserrat; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
  video {{ position: absolute; left: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
  .fade {{ position: absolute; left: 0; width: 1080px; height: 200px; z-index: 2;
           background: linear-gradient(#f6f2ea, rgba(246, 242, 234, 0)); }}
  .glass {{ background: linear-gradient(135deg, rgba(255, 255, 255, 0.46), rgba(255, 255, 255, 0.22));
            -webkit-backdrop-filter: blur(20px); backdrop-filter: blur(20px);
            border: 3px solid rgba(255, 255, 255, 0.85);
            box-shadow: inset 0 2px 20px rgba(255, 255, 255, 0.55), 0 12px 34px rgba(60, 40, 0, 0.22);
            -webkit-text-stroke: 9px #3b2a12; paint-order: stroke fill; }}
  .tick svg {{ filter: drop-shadow(0 0 3px #3b2a12) drop-shadow(0 0 3px #3b2a12) drop-shadow(0 0 2px #3b2a12); }}
  .cap {{ position: absolute; left: 120px; width: 768px; z-index: 3; text-align: center;
          display: flex; flex-direction: column; align-items: center; gap: 16px; }}
  .main {{ color: #fff; font-weight: 900; font-size: 60px; line-height: 1.18; padding: 22px 32px; }}
  .sub {{ color: #ffe14d; font-weight: 700; font-size: 44px; line-height: 1.25; padding: 14px 28px; }}
  .name {{ position: absolute; left: 120px; width: 768px; top: 296px; z-index: 4; display: flex; justify-content: center; }}
  .name div {{ color: #fff; font-weight: 900; font-size: 34px; line-height: 1.25; text-align: center; padding: 10px 24px; }}
  .end {{ position: absolute; left: 130px; width: 650px; z-index: 3; }}
  .ask {{ top: 296px; display: flex; justify-content: center; }}
  .ask div {{ color: #fff; font-weight: 900; font-size: 52px; line-height: 1.18; text-align: center; padding: 18px 26px; }}
  .ticks {{ top: 500px; display: flex; flex-direction: column; align-items: center; gap: 12px; }}
  .tick {{ display: flex; align-items: center; gap: 16px; color: #ffe14d; font-weight: 700; font-size: 46px; padding: 8px 32px; }}
  .btn {{ top: 1145px; }}
  .btn div {{ background: #ffd60a; color: #3a2600; font-weight: 900; font-size: 46px; text-align: center;
             padding: 24px 16px; border-radius: 80px; border: 4px solid #fff; }}
  .arrow {{ top: 1255px; height: 90px; }}
  /* pagi: kad bulat lembut */
  .pagi .glass {{ border-radius: 30px; }}
  /* cuti: kad macam pelekat */
  .cuti .glass {{ border-radius: 12px; border-width: 5px; border-color: #fff; }}
  .cuti .ticks {{ flex-direction: row; justify-content: center; align-items: flex-start; gap: 10px; }}
  .cuti .tick {{ flex-direction: column; gap: 4px; font-size: 33px; padding: 14px 12px; white-space: nowrap; }}
  /* mak: kad kapsul */
  .mak .glass {{ border-radius: 56px; }}
</style>
</head>
<body>
<div id="root" class="{style}" data-composition-id="main" data-start="0" data-duration="15" data-width="1080" data-height="1920">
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


def clip(id_, start, dur, track, inner, cls="", style=""):
    return (f'<div id="{id_}" class="clip {cls}" data-start="{start}" data-duration="{dur}" '
            f'data-track-index="{track}" style="{style}">{inner}</div>')


def ft(sel, a, b, at):
    return f'tl.fromTo("{sel}", {a}, {b}, {at});'


def motion(style, i, start, dur):
    """Gerakan klip + teks untuk satu bahagian, ikut gaya video."""
    out = []
    v, m, s = f"#shot{i}", f"#m{i}", f"#s{i}"
    if style == "pagi":
        out.append(ft(v, '{scale: 1, transformOrigin: "50% 0%"}', f'{{scale: 1.06, duration: {dur}, ease: "none"}}', start))
        if i and i < 3:
            out.append(ft(m, '{opacity: 0, y: -50}', '{opacity: 1, y: 0, duration: 0.45, ease: "power2.out"}', start))
            out.append(ft(s, '{opacity: 0, y: -30}', '{opacity: 1, y: 0, duration: 0.4}', start + 0.25))
    elif style == "cuti":
        if i:
            out.append(ft(v, '{x: 1080}', '{x: 0, duration: 0.3, ease: "power3.out"}', start))
        if i < 3:
            x = -700 if i else 0
            out.append(ft(m, f'{{x: {x}, rotation: -3}}', '{x: 0, rotation: -3, duration: 0.4, ease: "power3.out"}', start))
            out.append(ft(s, f'{{x: {-x}, rotation: 2}}', '{x: 0, rotation: 2, duration: 0.4, ease: "power3.out"}', start + 0.1 if i else 0))
    else:
        out.append(ft(v, '{scale: 1.16, transformOrigin: "50% 0%"}', '{scale: 1, duration: 0.5, ease: "power3.out"}', start))
        if i:
            out.append(ft("#flash", '{opacity: 0.8}', '{opacity: 0, duration: 0.25, immediateRender: false}', start))
        if i and i < 3:
            out.append(ft(m, '{opacity: 0, scale: 0.4}', '{opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)"}', start))
            out.append(ft(s, '{opacity: 0, scale: 0.6}', '{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}', start + 0.2))
    return out


for name, v in VIDEOS.items():
    out = HERE / name
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(HERE / "assets", out / "assets")
    style = v["style"]
    body, tw = [], []
    for i, (f, src, start, dur, top) in enumerate(v["shots"]):
        body.append(f'<video id="shot{i}" class="clip" src="assets/{f}.mp4" data-start="{start}" style="top:{top}px" '
                    f'data-duration="{dur}" data-media-start="{src}" data-track-index="0" muted playsinline></video>')
        body.append(clip(f"fade{i}", start, dur, 8, "", "fade", f"top:{top}px"))
    for i, ((main, sub), (start, dur)) in enumerate(zip(v["text"], BEATS)):
        body.append(clip(f"cap{i}", start, dur, 1,
                         f'<div class="cap" style="top:{300 if i == 0 else 420}px"><div class="main glass" id="m{i}">{main}</div>'
                         f'<div class="sub glass" id="s{i}">{sub}</div></div>'))
    for i, (_, _, start, dur, _) in enumerate(v["shots"]):
        tw += motion(style, i, start, dur)
    body.append(clip("name", 3, 8, 7, '<div class="glass">CHARMS HYDRA FRESH<br>TINTED MOISTURISER</div>', "name"))
    if style == "mak":
        body.append(clip("flashc", 3, 12, 9, '<div id="flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>',
                         "", "position:absolute;inset:0;z-index:2"))

    body.append(clip("ask", 11, 4, 3, f'<div class="glass" id="askt">{v["ask"]}</div>', "end ask"))
    ticks = "".join(f'<div class="tick glass" id="t{i}">{TICK}<span>{t}</span></div>' for i, t in enumerate(v["ticks"]))
    body.append(clip("ticks", 11, 4, 4, ticks, "end ticks"))
    body.append(clip("btn", 11, 4, 5, '<div id="btnb">TEKAN BEG KUNING</div>', "end btn"))
    body.append(clip("arrow", 11, 4, 6, f'<div id="arr">{ARROW}</div>', "end arrow"))

    enter = {"pagi": ('{opacity: 0, y: -40}', '{opacity: 0, x: -80}'),
             "cuti": ('{opacity: 0, x: -500}', '{opacity: 0, y: 90}'),
             "mak": ('{opacity: 0, scale: 0.5}', '{opacity: 0, scale: 0.3}')}[style]
    done = '{opacity: 1, x: 0, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.7)"}'
    tw.append(ft("#askt", enter[0], done, 11))
    for i in range(3):
        tw.append(ft(f"#t{i}", enter[1], done, 11.4 + i * 0.35))
    tw.append(ft("#btnb", '{opacity: 0, y: 70}' if style == "cuti" else '{opacity: 0, scale: 0.6}', done, 12.5))
    tw.append(ft("#btnb", '{scale: 1}', '{scale: 1.06, duration: 0.3, yoyo: true, repeat: 5, immediateRender: false}', 13.05))
    tw.append(ft("#arr", '{opacity: 0}', '{opacity: 1, duration: 0.2}', 12.8))
    tw.append(ft("#arr", '{x: 0, y: 0}', '{x: -16, y: 16, duration: 0.3, yoyo: true, repeat: 5, immediateRender: false}', 13.05))

    (out / "index.html").write_text(PAGE.format(body="\n".join(body), tweens="\n".join("  " + t for t in tw),
                                                style=style))
    (out / "meta.json").write_text(json.dumps({"id": name, "name": name}))
