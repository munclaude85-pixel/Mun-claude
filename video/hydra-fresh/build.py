"""Jana 3 komposisi HyperFrames (9:16, 15s, tanpa suara) untuk Hydra Fresh."""
import json, pathlib, shutil

HERE = pathlib.Path(__file__).parent

# (fail, mula dalam klip asal, mula dalam video, tempoh)
VIDEOS = {
    "skrip-1-pagi": {
        "shots": [("b", 0, 0, 3), ("a", 4.4, 3, 4), ("b", 8.5, 7, 4), ("c", 6, 11, 1.5)],
        "poster": ("glow", 12.5),
        "text": [("PAGI SEBELUM KERJA?", "Capai satu balang ni je"),
                 ("Tengok tekstur dia", "Krim siap ada tint"),
                 ("SPF50+ PA++++", "Coverage ringan, nampak natural"),
                 ("NAK PAGI LEBIH SENANG?", "Tekan beg kuning sekarang")],
    },
    "skrip-2-cuti": {
        "shots": [("c", 0, 0, 3), ("a", 1, 3, 4), ("b", 3.5, 7, 4), ("c", 6, 11, 1.5)],
        "poster": ("glow", 12.5),
        "text": [("CUTI SEKOLAH NI?", "Bawa satu balang ni"),
                 ("Muat dalam tangan", "Senang masuk beg"),
                 ("Moisturiser + Tint", "SPF50+ PA++++"),
                 ("NAK BEG CUTI LEBIH RINGAN?", "Tekan beg kuning sekarang")],
    },
    "skrip-3-makmak": {
        "shots": [("a", 0, 0, 3), ("b", 7, 3, 4), ("a", 4.4, 7, 4)],
        "poster": ("glow", 11),
        "text": [("MAK-MAK SIBUK?", "Sapu yang ni je"),
                 ("Krim siap ada tint", "Tak payah banyak step"),
                 ("Lembap • Sekata • SPF50+", "Charms Hydra Fresh"),
                 ("NAK JIMAT MASA BERSIAP?", "Tekan beg kuning sekarang")],
    },
}
BEATS = [(0, 3), (3, 4), (7, 4), (11, 4)]

PAGE = """<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<script src="assets/gsap.min.js"></script>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ width: 1080px; height: 1920px; overflow: hidden; background: #4a0d14; font-family: Montserrat; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
  video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
  .poster {{ position: absolute; inset: 0; z-index: 2; background: #4a0d14; }}
  .poster img {{ position: absolute; left: 150px; top: 300px; width: 660px; border-radius: 24px; }}
  .cap {{ position: absolute; left: 130px; width: 740px; z-index: 3; text-align: center;
          display: flex; flex-direction: column; align-items: center; gap: 16px; }}
  .main {{ background: #fff; color: #4a0d14; font-weight: 900; font-size: 62px; line-height: 1.15;
           padding: 24px 32px; border-radius: 24px; }}
  .sub {{ background: #4a0d14; color: #ffe2a3; font-weight: 700; font-size: 38px; line-height: 1.25;
          padding: 16px 26px; border-radius: 16px; border: 3px solid #ffe2a3; }}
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

for name, v in VIDEOS.items():
    out = HERE / name
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(HERE / "assets", out / "assets")
    body, tweens = [], []
    for i, (f, src, start, dur) in enumerate(v["shots"]):
        body.append(f'<video id="shot{i}" class="clip" src="assets/{f}.mp4" data-start="{start}" '
                    f'data-duration="{dur}" data-media-start="{src}" data-track-index="0" muted playsinline></video>')
    img, at = v["poster"]
    body.append(f'<div id="poster" class="clip poster" data-start="{at}" data-duration="{15 - at}" data-track-index="0">'
                f'<img src="assets/{img}.jpg" alt="Charms Hydra Fresh"></div>')
    for i, ((main, sub), (start, dur)) in enumerate(zip(v["text"], BEATS)):
        top = 930 if i == 3 else 300
        narrow = ";width:650px" if i == 3 else ""
        body.append(f'<div id="cap{i}" class="clip" data-start="{start}" data-duration="{dur}" data-track-index="1">'
                    f'<div class="cap" style="top:{top}px{narrow}"><div class="main" id="m{i}">{main}</div>'
                    f'<div class="sub" id="s{i}">{sub}</div></div></div>')
        # Bingkai pertama = hook penuh (jadi thumbnail), tiada animasi masuk.
        if i:
            tweens.append(f'  tl.fromTo("#m{i}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {start});')
            tweens.append(f'  tl.fromTo("#s{i}", {{opacity: 0}}, {{opacity: 1, duration: 0.25}}, {start + 0.25});')
    (out / "index.html").write_text(PAGE.format(body="\n".join(body), tweens="\n".join(tweens)))
    (out / "meta.json").write_text(json.dumps({"id": name, "name": name}))
