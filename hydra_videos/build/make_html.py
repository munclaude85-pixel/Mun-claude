#!/usr/bin/env python3
"""Generate one HyperFrames project per video: footage + yellow/white overlay text + audio."""
import os, shutil, sys, html
ROOT = "/home/user/Mun-claude/hydra_videos"
BEATS = [0.0, 2.7, 5.4, 8.8, 11.6, 13.8, 16.0]
BEATS_SKIN = [0.0, 2.2, 4.4, 9.4, 11.8, 13.8, 16.0]
SKINV = ()
B = lambda s: f'<span class="y">{s}</span>'
V = {
 "v01": dict(pill="KULIT KERING?", hook="Dah pakai moisturiser, "+B("kulit masih kering?"), pp="TAK SEDAR", prob="Mungkin kulit korang "+B("kurang lembap."),
      ep="CUBA INI", ev="Lembap, siap "+B("lindung UV"), ev2="SPF50+ PA++++ dalam satu bekas", certs=[("doc:spf","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Senang kan? Satu langkah je."),
 "v02": dict(pill="JERAGAT?", hook="Jeragat makin nampak "+B("lepas kena matahari?"), pp="KENAPA YA", prob="Sinaran "+B("UV")+" memang antara pencetusnya.",
      ep="TAPI BOLEH LINDUNG", ev="Lindung kulit "+B("setiap hari"), ev2="SPF50+ PA++++", certs=[("doc:spf","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Lindung dahulu."),
 "v03": dict(pill="KULIT KUSAM", hook="Kulit kusam bukan sebab "+B("kurang produk."), pp="MASALAH", prob="Banyak produk, kulit "+B("tetap kusam?"),
      ep="KAJIAN CHARMS × UTHM", ev="Kecerahan kulit "+B("+3.23%"), ev2="Set 7 produk • 20 sukarelawan wanita • 4 minggu", certs=[("doc:uthm","Kerjasama CHARMS × UTHM",""),("doc:journal","Jurnal 2025","")], top="Bina rutin yang bijak."),
 "v04": dict(pill="HALAL KE?", hook="Skincare ni halal ke? "+B("Jom semak sampai DNA."), pp="HALAL", prob="Halal ni bukan "+B("sekadar logo."),
      ep="SARINGAN DNA", ev="Tiada DNA "+B("babi")+" dikesan", ev2="dalam 7 produk CHARMS yang dikaji", certs=[("doc:halal","Sijil Halal","Hydra Fresh disenaraikan"),("doc:dna","Jurnal Halal JHPR 2023","")], top="Halal sampai ke DNA."),
 "v05": dict(firstpill=True, pill="MAHAL ATAU BERBALOI?", hook="Hydra Fresh ni mahal atau "+B("berbaloi?"), pp="", prob="Satu produk, "+B("banyak fungsi."),
      ep="", ev="Lindung, lembap dan", ev2="tint semula jadi • SPF50+ PA++++", b3c=("derm","Dermatologically tested","Hydra Fresh"), certs=[("doc:uthm","Kerjasama CHARMS × UTHM",""),("doc:halal","Sijil Halal","Hydra Fresh disenaraikan")], top="Berbaloi tak? Komen bawah."),
 "v06": dict(pill="POV: MAK-MAK SIBUK", hook="Tak sempat "+B("bersiap?"), pp="MASALAH", prob="3 langkah "+B("makan masa."),
      ep="1 PRODUK, 3 FUNGSI", ev="SPF50+ PA++++", ev2="Melembapkan • Warna tinted", certs=[("doc:spf","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh"),("halal","Sijil Halal","CHARMS")], b3c=("txt","Laporan SPF","SPF50+ PA++++"), top="Siap dalam 1 langkah."),
 "v07": dict(pill="FOUNDATION PECAH", hook="Foundation pecah "+B("tengah hari?"), pp="PUNCA", prob="Kulit kurang lembap nampak "+B("kasar")+" di bawah makeup.",
      ep="CARA PAKAI", ev="Lembapkan dahulu,", ev2="tinted selepas itu", certs=[("doc:spf","Laporan SPF","SPF50+ PA++++"),("doc:halal","Sijil Halal","Hydra Fresh disenaraikan")], top="Lembap + tinted."),
 "v08": dict(pill="KULIT LETIH?", hook="Umur 30-an, kulit "+B("nampak letih?"), pp="BETUL TAK", prob="Kerja, keluarga, "+B("tidur pun tak cukup."),
      ep="KAJIAN CHARMS × UTHM", ev="Antioksidan "+B("paling tinggi"), ev2="Antara produk CHARMS yang dikaji UTHM", certs=[("doc:mbr","Malaysia Book of Records",""),("doc:uthm","Kerjasama UTHM","")], top="Mula dengan lindung setiap hari."),
 "v09": dict(nocert=True, pill="BAJET RM100?", hook="Bajet RM100? "+B("Mula dengan Protect."), pp="TAK PERLU", prob="Tak perlu beli "+B("semua sekali."),
      ep="KIRA YANG PENTING DULU", ev="Tak perlu beli "+B("semua sekali."), ev2="Protect dulu, lepas tu baru Correct & Repair", b3c=("txt","Laporan SPF","SPF50+ PA++++"), certs=[("doc:spf","Laporan SPF","SPF50+ PA++++"),("txt","Finalis Top EC Merchant","Malaysia Top E-Commerce Merchant Awards 2025")], top="Mula yang paling penting dulu."),
 "v10": dict(pill="HALAL • DIUJI", hook="Halal, diuji, "+B("ramai percaya."), pp="SEBAB ITU", prob="Kepercayaan tu "+B("dibina,")+" bukan sekadar janji.",
      ep="RAMAI DAH PERCAYA", ev="1M+ produk terjual", ev2="51% pelanggan beli semula", certs=[("doc:halal","Sijil Halal","Hydra Fresh disenaraikan"),("doc:rise","RISE 2023","")], top="Pilihan ramai."),
}
CSS = """
:root{--y:#F5B73A;--ink:#fff;--dark:rgba(18,16,14,.80)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:'Montserrat',sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}
#base{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.scrim{position:absolute;left:0;width:1080px}
#st{top:0;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.65),rgba(0,0,0,.3) 60%,rgba(0,0,0,0))}
#sb{bottom:0;height:1000px;background:linear-gradient(0deg,rgba(0,0,0,.78),rgba(0,0,0,.45) 55%,rgba(0,0,0,0))}
.blk{position:absolute;left:120px;width:768px;opacity:0}
.top{top:300px}
.bot{top:300px;width:768px;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.pill{display:inline-block;background:var(--dark);color:var(--y);font-weight:700;font-size:38px;letter-spacing:.05em;text-transform:uppercase;padding:16px 36px;border-radius:999px}
.h{color:var(--ink);font-weight:800;line-height:1.1;text-shadow:0 2px 3px rgba(0,0,0,.85),0 0 10px rgba(0,0,0,.6),0 4px 16px rgba(0,0,0,.6);margin-top:22px}
.bot .h{margin-top:0}
.y{color:inherit}
.sub{color:#fff;font-weight:600;font-size:34px;line-height:1.25;text-shadow:0 2px 3px rgba(0,0,0,.9),0 0 10px rgba(0,0,0,.7),0 3px 14px rgba(0,0,0,.6)}
.cards{display:flex;flex-direction:column;gap:14px;width:768px}
.card{display:flex;align-items:center;gap:16px;background:var(--dark);border-radius:28px;padding:18px 18px}
.ic{flex:none;width:92px;height:92px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ic img{width:74px;height:74px;object-fit:contain}
.ic.ck{background:var(--y);color:#1b1713;font-size:52px;font-weight:800}
.ct{color:#fff;font-weight:700;font-size:32px;line-height:1.15}
.cs{color:#fff;opacity:.85;font-weight:600;font-size:28px;line-height:1.2;margin-top:4px}
.btn{display:inline-flex;align-items:center;gap:16px;background:var(--y);color:#1b1713;font-weight:800;font-size:36px;padding:20px 32px;border-radius:999px;box-shadow:0 8px 26px rgba(0,0,0,.35)}
.hl{width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}
.hl img{width:80px;height:80px;object-fit:contain}
.dcard{position:relative;width:768px;border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 6px 22px rgba(0,0,0,.4)}
.dcard img{display:block;width:768px;height:auto}
.dt{position:absolute;left:12px;bottom:12px;background:var(--dark);color:#fff;font-weight:700;font-size:28px;line-height:1.2;padding:8px 18px;border-radius:999px}
.dt span{color:inherit;font-weight:600}
.row{display:flex;align-items:center;gap:20px}
"""
def card(kind, title, sub):
    if kind.startswith("doc:"):
        sb = f' <span>{html.escape(sub)}</span>' if sub else ""
        return f'<div class="dcard"><img src="assets/certs/{kind[4:]}.jpg" alt=""><div class="dt">✓ {html.escape(title)}{sb}</div></div>' 
    if kind == "txt": ic = '<div class="ic ck">✓</div>'
    else: ic = f'<div class="ic"><img src="assets/badges/{kind}.png" alt=""></div>'
    s = f'<div class="cs">{html.escape(sub)}</div>' if sub else ""
    return f'<div class="card">{ic}<div><div class="ct">{html.escape(title)}</div>{s}</div></div>'
def page(v, d):
    h = _page(v, d)
    if d.get('nocert'):
        h = h.replace('data-duration="16"','data-duration="10.9"')
        h = "\n".join(l for l in h.split("\n") if 'id="b5"' not in l and 'show("#b5"' not in l and 'id="b2"' not in l and 'show("#b2"' not in l)
    if d.get('firstpill'):
        import re
        h = re.sub(r'<span class="pill" id="b[2-5]p">[^<]*</span>','',h)
        for k in ("b2p","b3p","b4p","b5p"): h = h.replace(f'"#{k}",','')
    return h
def _page(v, d):
    bt = BEATS_SKIN if v in SKINV else BEATS
    if d.get('nocert'): bt = [0, 2.7, 2.7, 6.1, 8.9, 8.9, 10.9]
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
 <div id="b6" class="blk bot clip" data-start="{bt[5]}" data-duration="{du(5)}" data-track-index="2"><div class="row"><div class="hl" id="b6l"><img src="assets/badges/halal.png" alt=""></div><div class="h" id="b6h" style="font-size:44px;margin-top:0">{d['top']}</div></div><div class="btn" id="b6b">Cuba tengok bakul kuning sekarang</div></div>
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
def page_v05(v, d):
    """29.5 s: hook, product close-ups, UTHM lab (4 clips, 9 s), sizes (6 s), face CTA - room for the full voice-over."""
    BT = [0, 3, 6, 9.5, 18.5, 24.5, 29.5]
    du = lambda i: round(BT[i+1]-BT[i], 2)
    return f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="29.5" data-width="1080" data-height="1920">
 <video id="base" class="clip" data-start="0" data-duration="29.5" data-track-index="0" muted playsinline src="assets/base.mp4"></video>
 <div id="st" class="scrim clip" data-start="0" data-duration="29.5" data-track-index="1"></div>
 <div id="b1" class="blk top clip" data-start="{BT[0]}" data-duration="{du(0)}" data-track-index="2"><span class="pill" id="b1p">MAHAL ATAU BERBALOI?</span><div class="h" id="b1h" style="font-size:78px">Hydra Fresh ni mahal atau {B('berbaloi?')}</div></div>
 <div id="b2" class="blk bot clip" data-start="{BT[1]}" data-duration="{du(1)}" data-track-index="2"><div class="h" id="b2h" style="font-size:56px">Satu produk, {B('banyak fungsi.')}</div></div>
 <div id="b3" class="blk bot clip" data-start="{BT[2]}" data-duration="{du(2)}" data-track-index="2"><div class="h" id="b3h" style="font-size:56px">Lindung, lembap dan</div><div class="sub" id="b3s">tint semula jadi • SPF50+ PA++++</div><div class="cards" id="b3k" style="margin-top:6px">{card("derm","Dermatologically tested","Hydra Fresh")}</div></div>
 <div id="b4" class="blk bot clip" data-start="{BT[3]}" data-duration="{du(3)}" data-track-index="2"><div class="h" id="b4h" style="font-size:48px">Kerjasama CHARMS × UTHM</div><div class="sub" id="b4s" style="font-size:30px">Kajian 20 sukarelawan • set produk • 4 minggu</div></div>
 <div id="b5" class="blk bot clip" data-start="{BT[4]}" data-duration="{du(4)}" data-track-index="2"><div class="h" id="b5h" style="font-size:60px">CHARMS {B('Hydra Fresh')}</div><div class="sub" id="b5s">Pilih saiz: 5g • 15g • 30g</div><div class="sub" id="b5t">5g untuk cuba<br>15g untuk sebulan<br>30g 2 hingga 2½ bulan</div></div>
 <div id="b6" class="blk bot clip" data-start="{BT[5]}" data-duration="{du(5)}" data-track-index="2" style="top:1180px"><div class="row"><div class="hl" id="b6l"><img src="assets/badges/halal.png" alt=""></div><div class="h" id="b6h" style="font-size:44px;margin-top:0">Berbaloi tak? Komen bawah.</div></div><div class="btn" id="b6b">Cuba tengok bakul kuning sekarang</div></div>
 <audio id="mix" class="clip" data-start="0" data-duration="29.5" data-track-index="3" src="assets/mix.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function show(id, t0, t1, kids) {{
  tl.fromTo(id, {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, t0);
  (kids||[]).forEach((k,i)=>tl.fromTo(k, {{opacity:0,y:20,scale:.96}}, {{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(1.6)"}}, t0+.06+i*.1));
  tl.to(id, {{opacity:0,duration:.14,ease:"power1.in"}}, t1-.16);
}}
show("#b1", {BT[0]}, {BT[1]}, ["#b1p","#b1h"]);
show("#b2", {BT[1]}, {BT[2]}, ["#b2h"]);
show("#b3", {BT[2]}, {BT[3]}, ["#b3h","#b3s","#b3k"]);
show("#b4", {BT[3]}, {BT[4]}, ["#b4h","#b4s"]);
show("#b5", {BT[4]}, {BT[5]}, ["#b5h","#b5s","#b5t"]);
tl.fromTo("#b6", {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, {BT[5]});
tl.fromTo("#b6b", {{scale:.92}}, {{scale:1,duration:.45,ease:"back.out(2)"}}, {BT[5]+.35});
tl.to("#b6b", {{scale:1.04,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}}, {BT[5]+.9});
window.__timelines["main"] = tl;
</script></body></html>"""
def page_v02(v, d):
    """17 s layout: the whole 10 s skin animation plays uncut (2.0-12.0) with its own sound."""
    hl = len(d["hook"].replace('<span class="y">','').replace('</span>',''))
    hs = 92 if hl <= 22 else (78 if hl <= 36 else 68)
    cards = "".join(card(*c) for c in d["certs"])
    spf = '<div class="cards" id="e1k" style="margin-top:6px">'+card(*d["b3c"])+'</div>'
    return f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="17" data-width="1080" data-height="1920">
 <video id="base" class="clip" data-start="0" data-duration="17" data-track-index="0" muted playsinline src="assets/base.mp4"></video>
 <div id="st" class="scrim clip" data-start="0" data-duration="17" data-track-index="1"></div>
 <div id="h1" class="blk top clip" data-start="0" data-duration="2" data-track-index="2"><span class="pill" id="h1p">{d['pill']}</span><div class="h" id="h1h" style="font-size:{hs}px">{d['hook']}</div></div>
 <div id="p1" class="blk bot clip" data-start="2" data-duration="4" data-track-index="2"><span class="pill" id="p1p">{d['pp']}</span><div class="h" id="p1h" style="font-size:56px">{d['prob']}</div></div>
 <div id="e1" class="blk bot clip" data-start="6" data-duration="6" data-track-index="2"><span class="pill" id="e1p">{d['ep']}</span><div class="h" id="e1h" style="font-size:56px">{d['ev']}</div><div class="sub" id="e1s">{d['ev2']}</div>{spf}</div>
 <div id="c1" class="blk bot clip" data-start="12" data-duration="2.4" data-track-index="2"><span class="pill" id="c1p">DIPERCAYAI</span><div class="cards" id="c1c">{cards}</div></div>
 <div id="c2" class="blk bot clip" data-start="14.4" data-duration="2.6" data-track-index="2"><span class="pill" id="c2p">PRODUK</span><div class="h" id="c2h" style="font-size:60px">CHARMS {B('Hydra Fresh')}</div><div class="sub" id="c2s">Tinted Moisturiser SPF50+ PA++++</div><div class="btn" id="c2b">Cuba tengok bakul kuning sekarang</div></div>
 <audio id="mix" class="clip" data-start="0" data-duration="17" data-track-index="3" src="assets/mix.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function show(id, t0, t1, kids, keep) {{
  tl.fromTo(id, {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, t0);
  (kids||[]).forEach((k,i)=>tl.fromTo(k, {{opacity:0,y:20,scale:.96}}, {{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(1.6)"}}, t0+.06+i*.1));
  if(!keep) tl.to(id, {{opacity:0,duration:.14,ease:"power1.in"}}, t1-.16);
}}
show("#h1", 0, 2, ["#h1p","#h1h"]);
show("#p1", 2, 6, ["#p1p","#p1h"]);
show("#e1", 6, 12, ["#e1p","#e1h","#e1s","#e1k"]);
show("#c1", 12, 14.4, ["#c1p","#c1c"]);
show("#c2", 14.4, 17, ["#c2p","#c2h","#c2s","#c2b"], true);
tl.to("#c2b", {{scale:1.04,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}}, 15.5);
window.__timelines["main"] = tl;
</script></body></html>"""
def build(v):
    d = V[v]; p = f"{ROOT}/p/{v}"
    os.makedirs(f"{p}/assets/badges", exist_ok=True)
    for f in ("hyperframes.json","package.json","meta.json"):
        s = f"{ROOT}/proj/{f}"
        if os.path.exists(s): shutil.copy(s, f"{p}/{f}")
    os.makedirs(f"{p}/assets/certs", exist_ok=True)
    for f in os.listdir(f"{ROOT}/certs"): shutil.copy(f"{ROOT}/certs/{f}", f"{p}/assets/certs/{f}")
    shutil.copy(f"{ROOT}/base/{v}.mp4", f"{p}/assets/base.mp4")
    shutil.copy(f"{ROOT}/audio/{v}.wav", f"{p}/assets/mix.wav")
    for b in ("derm","uthm","halal","mbr"): shutil.copy(f"{ROOT}/badges/{b}.png", f"{p}/assets/badges/{b}.png")
    open(f"{p}/index.html","w").write({"v02":page_v02,"v05":page_v05}.get(v,page)(v, d)); print(v, "html ok")
if __name__ == "__main__":
    for v in (sys.argv[1:] or V): build(v)
