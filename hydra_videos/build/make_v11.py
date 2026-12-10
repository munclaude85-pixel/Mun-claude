#!/usr/bin/env python3
"""v11: storyboard 'Video 3' from the Charms script (Hydra Fresh, malas rutin berlapis) - 25 s."""
import os, sys, subprocess, shutil, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = "/home/user/Mun-claude/hydra_videos"; SRC = "/tmp/claude-0/s/719554466114/scratchpad/footage"
F = {"04":"2026-10-07-200058590.mp4","08":"2026-10-30-151554034.mp4","11":"2026-11-20-120303273.mp4","15":"VID_20261209_143939_217.mp4"}
SFX_GAIN = 0.2   # quiet effects: voice-over goes on top later
BT = [0, 3, 7, 11.5, 16, 20, 25]
# (clip, src_start, src_len, cx, cy, z0, z1)  same hijab, same car, same gold jar
# face+closed jar / face / OPEN jar / texture / application (calit) / face after / CLOSED jar held
SEG = [("08",8.8,2.8,.50,.50,1.2,1.3),("11",0.0,4.0,.50,.55,1.25,1.35),("15",0.0,1.8,.50,.50,1.0,1.1),("15",1.8,2.0,.50,.50,1.1,1.25),
       ("08",0.0,4.5,.50,.55,1.5,1.7),("11",7.0,4.0,.50,.55,1.3,1.4),("04",9.5,4.7,.50,.52,1.15,1.25)]
DS = [3.0,4.0,2.25,2.25,4.5,4.0,5.0]
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(" ".join(c)); print(r.stderr[-1500:]); sys.exit(1)
def base():
    outs = []
    for i, (clip, ss, ln, cx, cy, z0, z1) in enumerate(SEG):
        d = DS[i]; sp = ln/d; zexp = f"({z0}+({z1}-{z0})*t/{d})"
        vf = ["fps=30","setpts=PTS-STARTPTS"]
        if abs(sp-1) > .02: vf += [f"setpts=PTS/{sp:.4f}", "minterpolate=fps=30:mi_mode=blend"]
        vf += ["tpad=stop_mode=clone:stop_duration=3",
               f"scale=w='trunc(1080*{zexp}/2)*2':h='trunc(1920*{zexp}/2)*2':eval=frame:flags=lanczos",
               f"crop=1080:1920:x='min(max({cx}*iw-540,0),iw-1080)':y='min(max({cy}*ih-960,0),ih-1920)'",
               "eq=contrast=1.05:saturation=1.08","unsharp=5:5:0.5","format=yuv420p"]
        o = f"{ROOT}/base/tmp_v11_{i}.mp4"
        run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(ln+.1),"-i",f"{SRC}/{F[clip]}","-an","-vf",",".join(vf),"-t",str(d),"-r","30","-c:v","libx264","-crf","14","-preset","medium",o]); outs.append(o)
    lst = f"{ROOT}/base/v11.txt"; open(lst,"w").write("".join(f"file '{o}'\n" for o in outs))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{ROOT}/base/v11.mp4"])
    for o in outs: os.remove(o)
    os.remove(lst)
def audio():
    import make_audio as m
    d = 25.0; y = m.music_style("v03", d); sfx = np.zeros_like(y); rng = np.random.default_rng(11)
    cues = [(.25,"pop"),(3.25,"tap"),(7.25,"tick"),(11.75,"click"),(11.95,"ping"),(16.25,"chime"),(20.35,"ping"),(20.8,"click")]
    for cue, fx in cues:
        p = m.FX[fx](rng); p = p/(np.abs(p).max()+1e-9)*(.55 if fx in ("chime","shimmer","sparkle") else .7)
        s = int(cue*m.SR); e = min(len(y), s+len(p)); sfx[s:e] += p[:e-s]
    mix = np.tanh((y+sfx*SFX_GAIN)*1.2)/1.2; mix = mix/np.abs(mix).max()*.8
    pcm = (np.stack([mix,mix],1)*32767).astype("<i2")
    with wave.open(f"{ROOT}/audio/v11.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(m.SR); w.writeframes(pcm.tobytes())
def html():
    import make_html as mh
    B = mh.B; card = mh.card
    certs = "".join(card(*c) for c in [("doc:spf","Laporan SPF","SPF50+ PA++++"),("derm","Diuji dermatologi","Hydra Fresh")])
    du = lambda i: round(BT[i+1]-BT[i], 2)
    p = f"{ROOT}/p/v11"; os.makedirs(f"{p}/assets/badges", exist_ok=True); os.makedirs(f"{p}/assets/certs", exist_ok=True)
    for f in ("hyperframes.json","package.json","meta.json"): shutil.copy(f"{ROOT}/proj/{f}", f"{p}/{f}")
    for f in os.listdir(f"{ROOT}/certs"): shutil.copy(f"{ROOT}/certs/{f}", f"{p}/assets/certs/{f}")
    for b in ("derm",): shutil.copy(f"{ROOT}/badges/{b}.png", f"{p}/assets/badges/{b}.png")
    shutil.copy(f"{ROOT}/base/v11.mp4", f"{p}/assets/base.mp4"); shutil.copy(f"{ROOT}/audio/v11.wav", f"{p}/assets/mix.wav")
    blk = lambda i, cls, pill, h, hs, sub="", extra="": (f'<div id="b{i+1}" class="blk {cls} clip" data-start="{BT[i]}" data-duration="{du(i)}" data-track-index="2">'
        f'<span class="pill" id="b{i+1}p">{pill}</span><div class="h" id="b{i+1}h" style="font-size:{hs}px">{h}</div>'
        + (f'<div class="sub" id="b{i+1}s">{sub}</div>' if sub else "") + extra + '</div>')
    body = "\n ".join([
      blk(0,"top","MALAS RUTIN PANJANG?","Tak suka skincare "+B("berlapis-lapis?"),78),
      blk(1,"bot","PAGI MEMANG SIBUK","Rutin panjang tu "+B("memenatkan."),56,"Lagi-lagi waktu pagi."),
      blk(2,"bot","SATU PRODUK","Hydra Fresh "+B("multifungsi"),56,"Protect • Hydrate • Support • Enhance"),
      f'<div id="b4" class="blk bot clip" style="left:130px;width:820px" data-start="{BT[3]}" data-duration="{du(3)}" data-track-index="2"><span class="pill" id="b4p">LAPORAN SPF • SPF50+ PA++++</span><div class="cards" id="b4c" style="width:820px"><div class="dcard" style="width:820px"><img src="assets/certs/spf_full.jpg" style="width:820px" alt=""></div>{card("derm","Diuji dermatologi","Hydra Fresh")}</div></div>',
      blk(4,"bot","HASILNYA","Nampak lebih "+B("sekata")+" dan "+B("sihat"),56,"Untuk pakai harian."),
      f'<div id="b6" class="blk bot clip" data-start="{BT[5]}" data-duration="{du(5)}" data-track-index="2"><div class="h" id="b6h" style="font-size:50px;margin-top:0">Satu langkah je, '+B("siap lindung.")+f'</div><div class="btn" id="b6b">Cuba tengok bakul kuning sekarang</div></div>'])
    shows = "\n".join(f'show("#b{i+1}", {BT[i]}, {BT[i+1]}, [' + ",".join(k) + ']);' for i, k in enumerate(
        [['"#b1p"','"#b1h"'],['"#b2p"','"#b2h"','"#b2s"'],['"#b3p"','"#b3h"','"#b3s"'],['"#b4p"','"#b4c"'],['"#b5p"','"#b5h"','"#b5s"']]))
    page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{mh.CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="25" data-width="1080" data-height="1920">
 <video id="base" class="clip" data-start="0" data-duration="25" data-track-index="0" muted playsinline src="assets/base.mp4"></video>
 <div id="st" class="scrim clip" data-start="0" data-duration="25" data-track-index="1"></div>
 {body}
 <audio id="mix" class="clip" data-start="0" data-duration="25" data-track-index="3" src="assets/mix.wav"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
function show(id, t0, t1, kids) {{
  tl.fromTo(id, {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, t0);
  (kids||[]).forEach((k,i)=>tl.fromTo(k, {{opacity:0,y:20,scale:.96}}, {{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(1.6)"}}, t0+.06+i*.1));
  tl.to(id, {{opacity:0,duration:.14,ease:"power1.in"}}, t1-.16);
}}
{shows}
tl.fromTo("#b6", {{opacity:0,y:26}}, {{opacity:1,y:0,duration:.3,ease:"power3.out"}}, {BT[5]});
tl.fromTo("#b6b", {{scale:.92}}, {{scale:1,duration:.45,ease:"back.out(2)"}}, {BT[5]+.35});
tl.to("#b6b", {{scale:1.04,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}}, {BT[5]+.9});
window.__timelines["main"] = tl;
</script></body></html>"""
    open(f"{p}/index.html","w").write(page); print("html ok")
if __name__ == "__main__":
    base(); audio(); html()
