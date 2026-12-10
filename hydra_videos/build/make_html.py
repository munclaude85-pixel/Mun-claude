#!/usr/bin/env python3
"""Generate one HyperFrames project per video: footage + yellow/white overlay text + audio."""
import os, shutil, sys, html
ROOT = "/home/user/Mun-claude/hydra_videos"
BEATS = [0.0, 2.7, 5.4, 8.8, 11.6, 13.8, 16.0]
BEATS_SKIN = [0.0, 2.2, 4.4, 9.4, 11.8, 13.8, 16.0]
SKINV = ("v02", "v06")
B = lambda s: f'<span class="y">{s}</span>'
V = {
 "v01": dict(pill="KULIT KERING", hook="Kulit kering walaupun dah "+B("pakai moisturiser?"), pp="PUNCA", prob="Kelembapan mungkin "+B("tak cukup."),
      ep="SATU LANGKAH", ev="Lembap + lindung UV", ev2="SPF50+ PA++++", certs=[("txt","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Lembap + terlindung."),
 "v02": dict(pill="JERAGAT & MATAHARI", hook="Jeragat nampak makin jelas "+B("lepas kena matahari?"), pp="PUNCA", prob="Pendedahan "+B("UV")+" antara pencetusnya.",
      ep="PERLINDUNGAN", ev="Perlindungan UV harian", ev2="SPF50+ PA++++", certs=[("txt","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Lindung dahulu."),
 "v03": dict(pill="KULIT KUSAM", hook="Kulit kusam bukan sebab "+B("kurang produk."), pp="MASALAH", prob="Banyak produk, kulit "+B("tetap kusam?"),
      ep="KAJIAN CHARMS × UTHM", ev="Kecerahan kulit "+B("+3.23%"), ev2="Set 7 produk • 20 sukarelawan wanita • 4 minggu", certs=[("uthm","Kajian bersama UTHM","Set 7 produk"),("txt","Jurnal 2025","Dermatologic Science & Cosmetic Tech.")], top="Bina rutin yang bijak."),
 "v04": dict(pill="SOALAN HALAL", hook="Skincare ni halal ke? "+B("Semak sampai DNA."), pp="HALAL", prob="Halal bukan "+B("sekadar logo."),
      ep="SARINGAN DNA", ev="Saringan DNA babi", ev2="dalam produk skincare CHARMS", certs=[("halal","Sijil Halal","CHARMS"),("txt","DNA Halal Verification","Journal of Halal Product & Research 2023")], top="Halal by DNA."),
 "v05": dict(pill="TONA TAK SEKATA", hook="Tona kulit tak sekata? "+B("Cuba lindung dahulu."), pp="CAHAYA", prob=B("Visible light")+" sentiasa ada.",
      ep="IRON OXIDES", ev="Menyokong perlindungan", ev2="daripada visible light", certs=[("txt","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh"),("txt","RISE 2023","Gold Award")], top="Lindung dahulu."),
 "v06": dict(pill="POV: MAK-MAK SIBUK", hook="Tak sempat "+B("bersiap?"), pp="MASALAH", prob="3 langkah "+B("makan masa."),
      ep="1 PRODUK, 3 FUNGSI", ev="SPF50+ PA++++", ev2="Melembapkan • Warna tinted", certs=[("txt","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh"),("halal","Sijil Halal","CHARMS")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Siap dalam 1 langkah."),
 "v07": dict(pill="FOUNDATION PECAH", hook="Foundation pecah "+B("tengah hari?"), pp="PUNCA", prob="Kulit kurang lembap nampak "+B("kasar")+" di bawah makeup.",
      ep="CARA PAKAI", ev="Lembapkan dahulu,", ev2="tinted selepas itu", certs=[("txt","Notifikasi NPRA","Hydra Fresh"),("derm","Diuji dermatologi","Hydra Fresh")], top="Lembap + tinted."),
 "v08": dict(pill="KULIT LETIH", hook="Umur 30-an, kulit "+B("nampak letih?"), pp="REALITI", prob="Kerja, keluarga, "+B("tidur tak cukup."),
      ep="KAJIAN CHARMS × UTHM", ev=B("TPC")+" tertinggi", ev2="antara produk CHARMS yang dikaji", certs=[("mbr","Malaysia Book of Records","Pengiktirafan nasional"),("uthm","Kajian bersama UTHM","")], top="Mulakan dengan lindungan harian."),
 "v09": dict(pill="BAJET RM100", hook="Bajet RM100? "+B("Mulakan dengan Protect."), pp="TIP", prob="Tak perlu beli "+B("semua sekali."),
      ep="KEUTAMAAN", ev="Protect dahulu,", ev2="kemudian Correct & Repair", b3c=("txt","Laporan SPF","SPF50+ PA++++"), certs=[("txt","Laporan SPF","SPF50+ PA++++"),("txt","Finalis Top EC Merchant","Malaysia Top E-Commerce Merchant Awards 2025")], top="Mulakan yang paling penting."),
 "v10": dict(pill="HALAL • DIUJI", hook="Halal. Diuji. "+B("Dipercayai."), pp="KEPERCAYAAN", prob="Kepercayaan "+B("dibina,")+" bukan dijanjikan.",
      ep="DIPERCAYAI RAMAI", ev="1M+ produk terjual", ev2="51% pelanggan berulang", certs=[("halal","Sijil Halal","CHARMS"),("txt","RISE 2023","Gold Award")], top="Pilihan yang dipercayai."),
}
CSS = """
:root{--y:#F5B73A;--ink:#fff;--dark:rgba(18,16,14,.80)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:'Poppins',sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}
#base{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.scrim{position:absolute;left:0;width:1080px}
#st{top:0;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.65),rgba(0,0,0,.3) 60%,rgba(0,0,0,0))}
#sb{bottom:0;height:1000px;background:linear-gradient(0deg,rgba(0,0,0,.78),rgba(0,0,0,.45) 55%,rgba(0,0,0,0))}
.blk{position:absolute;left:120px;width:768px;opacity:0}
.top{top:300px}
.bot{top:300px;width:768px;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.pill{display:inline-block;background:var(--dark);color:var(--y);font-weight:700;font-size:30px;letter-spacing:.05em;text-transform:uppercase;padding:12px 28px;border-radius:999px}
.h{color:var(--ink);font-weight:800;line-height:1.1;text-shadow:0 4px 20px rgba(0,0,0,.55);margin-top:22px}
.bot .h{margin-top:0}
.y{color:var(--y)}
.sub{color:#fff;font-weight:600;font-size:34px;line-height:1.25;text-shadow:0 3px 14px rgba(0,0,0,.6)}
.cards{display:flex;flex-direction:column;gap:14px;width:768px}
.card{display:flex;align-items:center;gap:16px;background:var(--dark);border-radius:28px;padding:18px 18px}
.ic{flex:none;width:92px;height:92px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ic img{width:74px;height:74px;object-fit:contain}
.ic.ck{background:var(--y);color:#1b1713;font-size:52px;font-weight:800}
.ct{color:#fff;font-weight:700;font-size:32px;line-height:1.15}
.cs{color:var(--y);font-weight:600;font-size:28px;line-height:1.2;margin-top:4px}
.btn{display:inline-flex;align-items:center;gap:16px;background:var(--y);color:#1b1713;font-weight:800;font-size:36px;padding:20px 32px;border-radius:999px;box-shadow:0 8px 26px rgba(0,0,0,.35)}
.hl{width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}
.hl img{width:80px;height:80px;object-fit:contain}
.row{display:flex;align-items:center;gap:20px}
"""
def card(kind, title, sub):
    if kind == "txt": ic = '<div class="ic ck">✓</div>'
    else: ic = f'<div class="ic"><img src="assets/badges/{kind}.png" alt=""></div>'
    s = f'<div class="cs">{html.escape(sub)}</div>' if sub else ""
    return f'<div class="card">{ic}<div><div class="ct">{html.escape(title)}</div>{s}</div></div>'
def page(v, d):
    bt = BEATS_SKIN if v in SKINV else BEATS
    du = lambda i: round(bt[i+1]-bt[i], 2)
    b3k = ',"#b3k"' if "b3c" in d else ""
    hl = len(d["hook"].replace('<span class="y">','').replace('</span>',''))
    hs = 92 if hl <= 22 else (78 if hl <= 36 else 68)
    cards = "".join(card(*c) for c in d["certs"])
    b3c = '<div class="cards" id="b3k" style="margin-top:6px">'+card(*d["b3c"])+'</div>' if "b3c" in d else ""
    return f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="16" data-width="1080" data-height="1920">
 <video id="base" class="clip" data-start="0" data-duration="16" data-track-index="0" muted playsinline src="assets/base.mp4"></video>
 <div id="st" class="scrim clip" data-start="0" data-duration="16" data-track-index="1"></div>
 <div id="b1" class="blk top clip" data-start="{bt[0]}" data-duration="{du(0)}" data-track-index="2"><span class="pill" id="b1p">{d['pill']}</span><div class="h" id="b1h" style="font-size:{hs}px">{d['hook']}</div></div>
 <div id="b2" class="blk bot clip" data-start="{bt[1]}" data-duration="{du(1)}" data-track-index="2"><span class="pill" id="b2p">{d['pp']}</span><div class="h" id="b2h" style="font-size:56px">{d['prob']}</div></div>
 <div id="b3" class="blk bot clip" data-start="{bt[2]}" data-duration="{du(2)}" data-track-index="2"><span class="pill" id="b3p">{d['ep']}</span><div class="h" id="b3h" style="font-size:56px">{d['ev']}</div><div class="sub" id="b3s">{d['ev2']}</div>{b3c}</div>
 <div id="b4" class="blk bot clip" data-start="{bt[3]}" data-duration="{du(3)}" data-track-index="2"><span class="pill" id="b4p">PRODUK</span><div class="h" id="b4h" style="font-size:60px">CHARMS {B('Hydra Fresh')}</div><div class="sub" id="b4s">Tinted Moisturiser SPF50+ PA++++</div></div>
 <div id="b5" class="blk bot clip" data-start="{bt[4]}" data-duration="{du(4)}" data-track-index="2"><span class="pill" id="b5p">DIPERCAYAI</span><div class="cards" id="b5c">{cards}</div></div>
 <div id="b6" class="blk bot clip" data-start="{bt[5]}" data-duration="{du(5)}" data-track-index="2"><div class="row"><div class="hl" id="b6l"><img src="assets/badges/halal.png" alt=""></div><div class="h" id="b6h" style="font-size:44px;margin-top:0">{d['top']}</div></div><div class="btn" id="b6b">Klik troli kuning sekarang</div></div>
 <audio id="mix" class="clip" data-start="0" data-duration="16" data-track-index="3" src="assets/mix.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function show(id, t0, t1, kids) {{
  tl.fromTo(id, {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, t0);
  (kids||[]).forEach((k,i)=>tl.fromTo(k, {{opacity:0,y:20,scale:.96}}, {{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(1.6)"}}, t0+.06+i*.1));
  tl.to(id, {{opacity:0,duration:.14,ease:"power1.in"}}, t1-.16);
}}
show("#b1", {bt[0]}, {bt[1]}, ["#b1p","#b1h"]);
show("#b2", {bt[1]}, {bt[2]}, ["#b2p","#b2h"]);
show("#b3", {bt[2]}, {bt[3]}, ["#b3p","#b3h","#b3s"{b3k}]);
show("#b4", {bt[3]}, {bt[4]}, ["#b4p","#b4h","#b4s"]);
show("#b5", {bt[4]}, {bt[5]}, ["#b5p","#b5c"]);
tl.fromTo("#b6", {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, {bt[5]});
tl.fromTo("#b6b", {{scale:.92}}, {{scale:1,duration:.45,ease:"back.out(2)"}}, {round(bt[5]+.35,2)});
tl.to("#b6b", {{scale:1.04,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}}, {round(bt[5]+.9,2)});
window.__timelines["main"] = tl;
</script></body></html>"""
def build(v):
    d = V[v]; p = f"{ROOT}/p/{v}"
    os.makedirs(f"{p}/assets/badges", exist_ok=True)
    for f in ("hyperframes.json","package.json","meta.json"):
        s = f"{ROOT}/proj/{f}"
        if os.path.exists(s): shutil.copy(s, f"{p}/{f}")
    shutil.copy(f"{ROOT}/base/{v}.mp4", f"{p}/assets/base.mp4")
    shutil.copy(f"{ROOT}/audio/{v}.wav", f"{p}/assets/mix.wav")
    for b in ("derm","uthm","halal","mbr"): shutil.copy(f"{ROOT}/badges/{b}.png", f"{p}/assets/badges/{b}.png")
    open(f"{p}/index.html","w").write(page(v, d)); print(v, "html ok")
if __name__ == "__main__":
    for v in (sys.argv[1:] or V): build(v)
