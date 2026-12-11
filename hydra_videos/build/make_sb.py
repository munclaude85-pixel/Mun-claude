#!/usr/bin/env python3
"""Storyboard videos (Charms script): sb01 = Video 1, sb07 = Video 7, sb12 = Video 12.  usage: make_sb.py sb01|sb07|sb12"""
import os, sys, subprocess, shutil, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = "/home/user/Mun-claude/hydra_videos"; SRC = "/tmp/claude-0/s/719554466114/scratchpad/footage"
F = {"05":"2026-10-09-161652035.mp4","03":"2026-10-04-235807170.mp4","04":"2026-10-07-200058590.mp4","08":"2026-10-30-151554034.mp4","09":"2026-11-01-112107688.mp4",
     "10":"2026-11-06-101626735.mp4","12":"2026-12-02-082646345.mp4","17":"d6c0b16da14e69a301e3cb8629f70362.mp4"}
SFX_GAIN = 0.2
B = lambda s: f'<span class="y">{s}</span>'
PILLX = {"sb30": ".pill{font-size:46px;padding:20px 42px}"}
CTA = "Cuba tengok bakul kuning sekarang"
# block spec: (cls, pill, headline, font-size, sub, [cards])   last block = CTA: ("cta", headline, font-size)
CFG = {
 "sb01": dict(  # Video 1: viral tinted sunscreen vs tinted moisturiser (halal) - black hijab, gold jar, car
   BT=[0, 2.5, 7.5, 11.5], music="v08",
   SEG=[("04",2.5,1.5,.50,.46,1.1,1.2),("08",4.5,4.3,.50,.55,1.4,1.6),("10",0.0,4.0,.50,.52,1.1,1.25)],
   DS=[2.5,5.0,4.0],
   BL=[("top","VIRAL TINTED SUNSCREEN?","Ini lagi "+B("berbaloi."),78,"",[("halal","Siap HALAL!","Sijil Halal JAKIM")]),
       ("bot","MUDAH BLEND • RINGAN","Senang "+B("blend,")+" rasa ringan.",56,"SPF50+ PA++++",[("raw:spf_full","","")]),
       ("cta","Perlindungan harian tu "+B("penting."),50)],
   cues=[(.25,"pop"),(.9,"ping"),(2.75,"tap"),(3.3,"tick"),(4.6,"chime"),(7.75,"click"),(8.3,"ping")]),
 "sb07": dict(  # Video 7: musim jerebu - cream hijab (face) + white open jar (hands)
   BT=[0, 3, 8.5, 14.5, 20.5, 25], music="v05",
   SEG=[("09",0.0,2.8,.50,.46,1.3,1.4),("09",2.8,4.5,.50,.46,1.3,1.4),("17",16.4,3.9,.50,.58,1.1,1.3),("17",20.3,3.9,.50,.58,1.2,1.45),("09",7.3,3.0,.50,.46,1.3,1.4)],
   DS=[3.0,5.5,6.0,6.0,4.5],
   BL=[("top","MUSIM JEREBU","Ini yang ramai "+B("terlepas pandang"),66,"Waktu cuaca tak elok.",[]),
       ("bot","JANGAN TINGGAL RUTIN ASAS","Cuci, "+B("lembapkan,")+" lindungi.",56,"Rutin asas tetap penting.",[]),
       ("bot","UJIAN MAKMAL UTHM","Fenolik "+B("tertinggi")+" antara produk Charms yang diuji",44,"Ujian makmal (in vitro), bukan bukti rawatan.",
         [("doc:uthm","Kerjasama CHARMS × UTHM",""),("txt","Total Phenolic Content","Hydra Fresh: 324.14 mg GAE/g")]),
       ("bot","PAGI","Siapkan dengan "+B("Hydra Fresh"),56,"SPF50+ PA++++ untuk perlindungan harian.",[("raw:spf_full","","")]),
       ("cta","Rutin musim jerebu awak "+B("apa?")+" Komen bawah.",46)],
   cues=[(.25,"pop"),(3.25,"tap"),(8.75,"tick"),(9.3,"ping"),(14.75,"click"),(15.3,"chime"),(20.75,"ping"),(21.2,"click")]),
 "sb11": dict(  # Video 11: kusam & bertompok -> pilih sunscreen yang ada kajian - cream hijab (face) + white open jar (hands)
   BT=[0, 3, 8.5, 14.5, 20.5, 25], music="v05",
   SEG=[("09",0.0,2.8,.50,.46,1.3,1.4),("09",2.8,4.5,.50,.36,1.3,1.4),("17",16.4,3.9,.50,.58,1.1,1.3),("17",20.3,3.9,.50,.58,1.2,1.45),("09",7.3,3.0,.50,.46,1.3,1.4)],
   DS=[3.0,5.5,6.0,6.0,4.5],
   BL=[("top","KUSAM & BERTOMPOK?","Pilih sunscreen yang "+B("ada kajian."),64,"",[]),
       ("bot","KAJIAN CHARMS × UTHM","Dikaji bersama "+B("penyelidik UTHM"),52,"Set 7 produk • 20 sukarelawan • 4 minggu. Hasil boleh berbeza.",[("doc:uthm","Kerjasama CHARMS × UTHM","")]),
       ("bot","UJIAN MAKMAL (IN VITRO)","Fenolik "+B("tertinggi")+" antara produk Charms yang diuji",44,"Ujian makmal, bukan bukti rawatan.",[("txt","Total Phenolic Content","Hydra Fresh: 324.14 mg GAE/g")]),
       ("bot","SPF50+ PA++++","Siap "+B("lindung UV"),60,"Ada iron oxides untuk perlindungan tambahan.",[("raw:spf_full","","")]),
       ("cta","Pilih yang "+B("ada kajian."),50)],
   cues=[(.25,"pop"),(3.25,"tap"),(8.75,"tick"),(9.3,"ping"),(14.75,"click"),(15.3,"chime"),(20.75,"ping"),(21.2,"click")]),
 "sb30": dict(  # Video 30: Bajet RM100 - beli yang paling penting dahulu (15 s, room for voice-over)
   BT=[0, 3, 6.2, 10.2, 12.2, 15], music="v09",
   SEG=[("05",5.7,2.7,.50,.55,1.25,1.4),("04",6.8,2.1,.50,.45,1.3,1.45),("10",0.0,4.0,.50,.55,1.1,1.25),("03",2.0,2.0,.50,.50,1.0,1.15),("04",12.0,2.2,.50,.50,1.3,1.6)],
   DS=[3.0,3.2,4.0,2.0,2.8],
   BL=[("top","BAJET RM100?","Beli yang paling "+B("penting")+" dahulu.",64,"",[]),
       ("bot","","Kami tak minta awak "+B("beli semua."),56,"",[]),
       ("bot","","Mula dengan "+B("perlindungan harian."),48,"SPF50+ PA++++",[("doc:spf","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")]),
       ("bot","","CHARMS "+B("Hydra Fresh"),56,"Tinted Moisturiser SPF50+ PA++++",[]),
       ("cta","Mula yang paling penting "+B("dulu."),46)],
   cues=[(.25,"softting"),(.75,"softting"),(3.25,"softting"),(6.45,"softting"),(7.0,"softting"),(10.45,"softting"),(12.45,"softting"),(12.9,"softting")]),
 "sb12": dict(  # Video 12: apa yang buat Hydra Fresh lain - hands only, open jar
   BT=[0, 3, 9.5, 11.5, 14.5], music="v10",
   SEG=[("12",0.0,1.7,.50,.50,1.0,1.1),("12",1.7,3.3,.50,.50,1.15,1.35),("12",5.0,1.1,.50,.50,1.2,1.4),("12",6.1,1.4,.50,.50,1.0,1.1)],
   DS=[3.0,6.5,2.0,3.0],
   BL=[("top","BEZA DENGAN YANG LAIN?","Apa yang buat Hydra Fresh "+B("lain?"),66,"",[("txt","Jurnal kajian Charms","Antioxidant assessment of CHARMS skincare cosmetics toward skin tone improvement")]),
       ("bot","EMPAT PERANAN","Satu produk, "+B("empat peranan"),56,"",
         [("txt","Protect","SPF50+ PA++++"),("txt","Hydrate","Lembapkan kulit"),("txt","Support","Bantu sokong kulit"),("txt","Enhance","Tint nampak natural")]),
       ("bot","SATU PRODUK","Rutin harian "+B("ringkas."),56,"",[]),
       ("cta","Satu langkah je, "+B("siap lindung."),50)],
   cues=[(.25,"pop"),(.9,"ping"),(3.25,"tap"),(4.2,"click"),(5.3,"click"),(6.4,"click"),(7.5,"click"),(9.75,"tick"),(12,"ping"),(12.4,"click")]),
}
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(" ".join(c)); print(r.stderr[-1500:]); sys.exit(1)
def base(n):
    c = CFG[n]; outs = []
    for i, (clip, ss, ln, cx, cy, z0, z1) in enumerate(c["SEG"]):
        d = c["DS"][i]; sp = ln/d; zexp = f"({z0}+({z1}-{z0})*t/{d})"
        vf = ["fps=30","setpts=PTS-STARTPTS"]
        if abs(sp-1) > .02: vf += [f"setpts=PTS/{sp:.4f}", "minterpolate=fps=30:mi_mode=blend"]
        vf += ["tpad=stop_mode=clone:stop_duration=3",
               f"scale=w='trunc(1080*{zexp}/2)*2':h='trunc(1920*{zexp}/2)*2':eval=frame:flags=lanczos",
               f"crop=1080:1920:x='min(max({cx}*iw-540,0),iw-1080)':y='min(max({cy}*ih-960,0),ih-1920)'",
               "eq=contrast=1.05:saturation=1.08","unsharp=5:5:0.5","format=yuv420p"]
        o = f"{ROOT}/base/tmp_{n}_{i}.mp4"
        run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(ln+.1),"-i",f"{SRC}/{F[clip]}","-an","-vf",",".join(vf),"-t",str(d),"-r","30","-c:v","libx264","-crf","14","-preset","medium",o]); outs.append(o)
    lst = f"{ROOT}/base/{n}.txt"; open(lst,"w").write("".join(f"file '{o}'\n" for o in outs))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{ROOT}/base/{n}.mp4"])
    for o in outs: os.remove(o)
    os.remove(lst)
def audio(n):
    import make_audio as m
    c = CFG[n]; d = float(c["BT"][-1]); y = m.music_style(c["music"], d); sfx = np.zeros_like(y); rng = np.random.default_rng(7)
    for cue, fx in c["cues"]:
        p = m.FX[fx](rng); p = p/(np.abs(p).max()+1e-9)*(.55 if fx in ("chime","shimmer","sparkle") else .7)
        s = int(cue*m.SR); e = min(len(y), s+len(p)); sfx[s:e] += p[:e-s]
    mix = np.tanh((y+sfx*SFX_GAIN)*1.2)/1.2; mix = mix/np.abs(mix).max()*.8
    pcm = (np.stack([mix,mix],1)*32767).astype("<i2")
    with wave.open(f"{ROOT}/audio/{n}.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(m.SR); w.writeframes(pcm.tobytes())
def html(n):
    import make_html as mh
    c = CFG[n]; BT = c["BT"]; D = BT[-1]
    def card(*a):
        if a[0].startswith("raw:"): return f'<div class="dcard"><img src="assets/certs/{a[0][4:]}.jpg" alt=""></div>'
        return mh.card(*a)
    p = f"{ROOT}/p/{n}"; os.makedirs(f"{p}/assets/badges", exist_ok=True); os.makedirs(f"{p}/assets/certs", exist_ok=True)
    for f in ("hyperframes.json","package.json","meta.json"): shutil.copy(f"{ROOT}/proj/{f}", f"{p}/{f}")
    for f in os.listdir(f"{ROOT}/certs"): shutil.copy(f"{ROOT}/certs/{f}", f"{p}/assets/certs/{f}")
    for f in os.listdir(f"{ROOT}/badges"): shutil.copy(f"{ROOT}/badges/{f}", f"{p}/assets/badges/{f}")
    shutil.copy(f"{ROOT}/base/{n}.mp4", f"{p}/assets/base.mp4"); shutil.copy(f"{ROOT}/audio/{n}.wav", f"{p}/assets/mix.wav")
    du = lambda i: round(BT[i+1]-BT[i], 2)
    body = []; shows = []
    for i, b in enumerate(c["BL"]):
        if b[0] == "cta":
            body.append(f'<div id="b{i+1}" class="blk bot clip" data-start="{BT[i]}" data-duration="{du(i)}" data-track-index="2"><div class="h" id="b{i+1}h" style="font-size:{b[2]}px;margin-top:0">{b[1]}</div><div class="btn" id="b{i+1}b">{CTA}</div></div>')
            continue
        cls, pill, h, hs, sub, cards = b; kids = ([f'"#b{i+1}p"'] if pill else []) + [f'"#b{i+1}h"']
        pillhtml = f'<span class="pill" id="b{i+1}p">{pill}</span>' if pill else ""
        x = f'<div class="sub" id="b{i+1}s">{sub}</div>' if sub else ""
        if sub: kids.append(f'"#b{i+1}s"')
        cs = ""
        if cards:
            cs = f'<div class="cards" id="b{i+1}c">' + "".join(card(*k) for k in cards) + '</div>'; kids.append(f'"#b{i+1}c"')
        body.append(f'<div id="b{i+1}" class="blk {cls} clip" data-start="{BT[i]}" data-duration="{du(i)}" data-track-index="2">{pillhtml}<div class="h" id="b{i+1}h" style="font-size:{hs}px">{h}</div>{x}{cs}</div>')
        shows.append(f'show("#b{i+1}", {BT[i]}, {BT[i+1]}, [{",".join(kids)}]);')
    k = len(c["BL"]) - 1
    page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{mh.CSS}{PILLX.get(n,'')}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
 <video id="base" class="clip" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline src="assets/base.mp4"></video>
 <div id="st" class="scrim clip" data-start="0" data-duration="{D}" data-track-index="1"></div>
 {chr(10).join(body)}
 <audio id="mix" class="clip" data-start="0" data-duration="{D}" data-track-index="3" src="assets/mix.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function show(id, t0, t1, kids) {{
  tl.fromTo(id, {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, t0);
  (kids||[]).forEach((k,i)=>tl.fromTo(k, {{opacity:0,y:20,scale:.96}}, {{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(1.6)"}}, t0+.06+i*.1));
  tl.to(id, {{opacity:0,duration:.14,ease:"power1.in"}}, t1-.16);
}}
{chr(10).join(shows)}
tl.fromTo("#b{k+1}", {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, {BT[k]});
tl.fromTo("#b{k+1}b", {{scale:.92}}, {{scale:1,duration:.45,ease:"back.out(2)"}}, {BT[k]+.35});
tl.to("#b{k+1}b", {{scale:1.04,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}}, {BT[k]+.9});
window.__timelines["main"] = tl;
</script></body></html>"""
    open(f"{p}/index.html","w").write(page); print("html ok", n)
if __name__ == "__main__":
    n = sys.argv[1]; base(n); audio(n); html(n)
