"""Jana 3 cover (1080x1920 PNG) ke renders/. Teks dalam kawasan tengah 3:4 (grid profil).

Perlu dalam assets/: a.mp4, b.mp4, c.mp4 dan montserrat-latin-{700,900}-normal.woff2.
"""
import pathlib, subprocess, tempfile

HERE = pathlib.Path(__file__).resolve().parent
# nama: (klip, saat, bentuk kad, senget, tajuk, ayat bawah)
COVERS = {
    "cover-1-pagi": ("a", 6.0, 30, 0, "PAGI SEBELUM<br>KERJA?", "Satu bekas, 3 fungsi"),
    "cover-2-cuti": ("c", 2.6, 12, -3, "PAKAI NI KALAU<br>NAK BERCUTI", "Bekas kecil, senang bawa"),
    "cover-3-makmak": ("b", 10.2, 60, 0, "MAK-MAK<br>SIBUK?", "Tak payah layer<br>macam-macam!"),
}
PAGE = """<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: M; font-weight: 700; src: url('{a}/montserrat-latin-700-normal.woff2'); }}
@font-face {{ font-family: M; font-weight: 900; src: url('{a}/montserrat-latin-900-normal.woff2'); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f6f2ea; font-family: M; }}
img {{ position: absolute; left: 0; top: 220px; width: 1080px; height: 1920px; }}
.fade {{ position: absolute; left: 0; top: 220px; width: 1080px; height: 200px;
         background: linear-gradient(#f6f2ea, rgba(246, 242, 234, 0)); }}
.box {{ position: absolute; left: 90px; width: 900px; top: 300px; display: flex; flex-direction: column;
        align-items: center; gap: 18px; text-align: center; }}
.glass {{ border-radius: {radius}px; transform: rotate({tilt}deg);
          background: linear-gradient(135deg, rgba(255,255,255,.46), rgba(255,255,255,.22));
          backdrop-filter: blur(20px); border: 4px solid rgba(255,255,255,.9);
          box-shadow: inset 0 2px 20px rgba(255,255,255,.55), 0 12px 34px rgba(60,40,0,.22);
          -webkit-text-stroke: 12px #3b2a12; paint-order: stroke fill; }}
.title {{ color: #fff; font-weight: 900; font-size: 80px; line-height: 1.08; padding: 30px 48px; }}
.sub {{ color: #ffe14d; font-weight: 700; font-size: 50px; padding: 18px 36px; }}
</style>
<img src="{frame}"><div class="fade"></div>
<div class="box"><div class="title glass">{title}</div><div class="sub glass">{sub}</div></div>
"""
SHOT = """const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) {
    await p.goto('file://' + a[i]); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: a[i + 1]});
  }
  await b.close();
})();
"""

(HERE / "renders").mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    tmp, args = pathlib.Path(tmp), []
    for name, (clip, t, radius, tilt, title, sub) in COVERS.items():
        frame = tmp / f"{name}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(HERE / "assets" / f"{clip}.mp4"),
                        "-frames:v", "1", "-vf", "scale=1080:1920:flags=lanczos", "-q:v", "2", str(frame)], check=True)
        page = tmp / f"{name}.html"
        page.write_text(PAGE.format(a=(HERE / "assets").as_uri(), frame=frame.as_uri(), radius=radius,
                                    tilt=tilt, title=title, sub=sub))
        args += [str(page), str(HERE / "renders" / f"{name}.png")]
    (tmp / "shot.js").write_text(SHOT)
    subprocess.run(["node", str(tmp / "shot.js"), *args], check=True)
