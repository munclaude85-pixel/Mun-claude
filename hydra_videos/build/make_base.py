#!/usr/bin/env python3
"""Build the 16 s base footage for each video: cuts + zoom, no text, no audio."""
import subprocess, sys, os, json
SRC = "/tmp/claude-0/s/719554466114/scratchpad/footage"
OUT = "/home/user/Mun-claude/hydra_videos/base"
os.makedirs(OUT, exist_ok=True)
F = {
 "01":"2026-10-04-205749584.mp4","02":"2026-10-04-213204882.mp4","03":"2026-10-04-235807170.mp4",
 "04":"2026-10-07-200058590.mp4","05":"2026-10-09-161652035.mp4","06":"2026-10-28-184453114.mp4",
 "07":"2026-10-29-120935925.mp4","08":"2026-10-30-151554034.mp4","10":"2026-11-06-101626735.mp4",
 "11":"2026-11-20-120303273.mp4","13":"VID_20261208_202122_846.mp4","14":"VID_20261208_211506_249.mp4",
 "15":"VID_20261209_143939_217.mp4","09":"2026-11-01-112107688.mp4","18":"2026-12-05-060151459.mp4","19":"uthm_lab.mov","20":"hydra_sizes.mp4","21":"video_murni.mp4","16":"VID_20261209_144038_105.mp4","17":"d6c0b16da14e69a301e3cb8629f70362.mp4",
}
DUR = [2.7, 2.7, 3.4, 2.8, 2.4, 2.0]   # beats: hook, problem, evidence, product, cert, CTA  (= 16.0 s)
# segment: (clip, src_start, src_len, cx, cy, z0, z1)   src_len/DUR = playback speed
V = {
 "v01": [("01",0.8,2.7,.56,.40,1.45,1.6),("01",4.6,2.7,.56,.40,1.45,1.6),("01",8.4,3.4,.54,.42,1.45,1.6),
         ("06",8.2,2.8,.55,.62,1.25,1.4),("06",5.2,2.4,.50,.48,1.12,1.25),("01",13.0,1.0,.20,.70,1.9,2.2)],
 "v02": [("03",0.0,2.0,.50,.72,1.5,1.7),("skin",0.0,10.0),("04",9.0,2.4,.50,.50,1.3,1.45),("04",11.6,2.5,.50,.50,1.4,1.7)],
 "v03": [("07",0.0,2.7,.52,.45,1.5,1.65),("07",2.7,2.7,.52,.45,1.5,1.65),("07",5.4,3.4,.52,.45,1.5,1.65),
         ("04",4.0,2.8,.50,.45,1.3,1.45),("07",8.0,2.4,.35,.55,1.4,1.6),("04",0.5,2.0,.76,.66,1.9,2.3)],
 "v04": [("14",0.0,2.7,.45,.58,1.25,1.4),("13",0.0,2.7,.50,.50,1.2,1.35),("13",2.7,3.4,.50,.50,1.2,1.35),
         ("14",2.7,2.2,.50,.55,1.25,1.4),("13",6.1,1.9,.50,.50,1.2,1.35),("14",4.9,1.3,.45,.58,1.35,1.7)],
 "v05": [("16",0.0,3.0,.50,.50,1.1,1.25),("18",0.0,3.0,.50,.50,1.0,1.1),("18",6.5,3.5,.50,.80,1.2,1.4),
         ("19",3.5,2.25,.60,.36,1.3,1.4),("19",7.5,2.25,.60,.36,1.3,1.4),("19",15.0,2.25,.60,.36,1.3,1.4),("19",17.5,2.25,.60,.36,1.3,1.4),
         ("20",0.0,6.0,.50,.50,1.0,1.1),("21",0.0,4.48,.43,.50,1.15,1.25)],
 "v06": [("02",0.0,2.7,.52,.46,1.5,1.65),("02",2.7,2.7,.52,.46,1.5,1.65),("02",5.4,2.5,.52,.46,1.5,1.65),
         ("06",0.0,2.8,.50,.62,1.15,1.3),("02",8.0,1.5,.50,.78,1.7,1.85),("02",10.2,1.7,.30,.78,2.1,2.4)],
 "v07": [("11",2.2,2.7,.50,.50,1.45,1.6),("11",4.9,2.7,.50,.50,1.45,1.6),("11",7.6,3.4,.40,.60,1.5,1.7),
         ("11",0.0,2.2,.30,.65,1.5,1.65),("08",2.0,2.4,.50,.50,1.45,1.6),("15",1.6,2.0,.50,.52,1.1,1.2)],
 "v08": [("17",10.0,2.7,.50,.50,1.3,1.45),("17",12.7,1.2,.50,.50,1.3,1.45),("17",4.0,3.4,.50,.55,1.15,1.3),
         ("17",0.0,2.8,.50,.55,1.15,1.3),("17",14.0,2.4,.50,.55,1.15,1.3),("17",7.6,1.8,.50,.62,1.2,1.5)],
 "v09": [("05",5.7,2.7,.50,.55,1.25,1.4),("04",6.8,2.1,.50,.45,1.3,1.45),
         ("03",2.0,2.8,.50,.50,1.0,1.15),("04",12.5,1.4,.50,.50,1.4,1.7)],
 "v10": [("16",8.0,2.7,.50,.50,1.1,1.25),("13",8.0,2.4,.50,.50,1.2,1.35),("16",10.7,3.4,.50,.50,1.1,1.25),
         ("14",6.2,2.8,.45,.58,1.25,1.4),("16",5.5,2.4,.50,.50,1.1,1.25),("14",8.2,1.0,.45,.58,1.35,1.7)],
}
DURV = {"v02":[2.0,10.0,2.4,2.6], "v09":[2.7,3.4,2.8,2.0], "v05":[3.0,3.0,3.5,2.25,2.25,2.25,2.25,6.0,5.0]}   # skin-animation videos: B3 plays 5 s uncut
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(" ".join(c)); print(r.stderr[-1500:]); sys.exit(1)
SKIN = "/home/user/Mun-claude/hydra_videos/footage_extra/skin.mp4"
def skin_seg(v, i, s, d):
    # s = ("skin", src_start, src_len): crop top 720x800 (drops the watermark), 1.5x, on navy backdrop
    _, ss, ln = s[:3]; sp = ln / d
    vf = ["fps=30","setpts=PTS-STARTPTS"]
    if abs(sp-1) > .02: vf += [f"setpts=PTS/{sp:.4f}", "minterpolate=fps=30:mi_mode=blend"]
    vf += ["tpad=stop_mode=clone:stop_duration=3","crop=720:800:0:0","scale=1080:1200:flags=lanczos",
           "pad=1080:1920:0:480:color=0x0a1024","format=yuv420p"]
    out = f"{OUT}/tmp_{v}_{i}.mp4"
    run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(ln+.1),"-i",SKIN,"-an","-vf",",".join(vf),
         "-t",str(d),"-r","30","-c:v","libx264","-crf","14","-preset","medium",out])
    return out
def seg(v, i, s, d):
    if s[0] == "skin": return skin_seg(v, i, s, d)
    clip, ss, ln, cx, cy, z0, z1 = s[:7]; flip = len(s) > 7
    sp = ln / d
    zexp = f"({z0}+({z1}-{z0})*t/{d})"
    vf = ["fps=30","setpts=PTS-STARTPTS"]
    if abs(sp-1) > .02:
        vf += [f"setpts=PTS/{sp:.4f}", "minterpolate=fps=30:mi_mode=blend"]
    vf += ["tpad=stop_mode=clone:stop_duration=3"]
    vf += [f"scale=w='trunc(1080*{zexp}/2)*2':h='trunc(1920*{zexp}/2)*2':eval=frame:flags=lanczos",
           f"crop=1080:1920:x='min(max({cx}*iw-540,0),iw-1080)':y='min(max({cy}*ih-960,0),ih-1920)'",
           "eq=contrast=1.05:saturation=1.08","unsharp=5:5:0.5"] + [] + ["format=yuv420p"]
    out = f"{OUT}/tmp_{v}_{i}.mp4"
    run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(ln+.1),"-i",f"{SRC}/{F[clip]}","-an",
         "-vf",",".join(vf),"-t",str(d),"-r","30","-c:v","libx264","-crf","14","-preset","medium",out])
    return out
REALAUDIO = {"v05": {"15": -10, "16": 10, "09": -60, "18": -60, "19": -60, "20": -60, "21": -60}}   # keep the original sound of the jar being twirled (dB gain per clip)
def real_audio(v):
    AU = f"/home/user/Mun-claude/hydra_videos/audio_real"; os.makedirs(AU, exist_ok=True)
    parts = []
    for i, sg in enumerate(V[v]):
        clip, ss, ln = sg[0], sg[1], sg[2]; d = DURV.get(v, DUR)[i]; sp = ln / d
        o = f"{AU}/tmp_{v}_{i}.wav"
        af = f"atempo={sp:.4f}," if .5 <= sp <= 2 and abs(sp-1) > .02 else ""
        af += f"volume={REALAUDIO[v].get(clip,0)}dB,apad=whole_dur={d},atrim=0:{d}"
        run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(ln),"-i",f"{SRC}/{F[clip]}","-vn","-ac","2","-ar","44100","-af",af,o]); parts.append(o)
    lst = f"{AU}/{v}.txt"; open(lst,"w").write("".join(f"file '{o}'\n" for o in parts))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{AU}/{v}.wav"])
    for o in parts: os.remove(o)
    os.remove(lst)
for v in (sys.argv[1:] or V):
    if v in REALAUDIO: real_audio(v)
    outs = [seg(v, i, s, DURV.get(v, DUR)[i]) for i, s in enumerate(V[v])]
    lst = f"{OUT}/{v}.txt"; open(lst,"w").write("".join(f"file '{o}'\n" for o in outs))
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",f"{OUT}/{v}.mp4"])
    for o in outs: os.remove(o)
    os.remove(lst); print(v, "ok")
