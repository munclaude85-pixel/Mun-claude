"""Build the 3 CHARMS Intelligence Serum conversion videos as HyperFrames projects - design v2 "Editorial Luxe".
Usage: python3 build.py [1 2 3]
Footage: raw/A_clean.mp4 only (serum drip macro, English labels removed), full-bleed 1080x1920; no bottle-in-hand clip.
Graphics = storyboard scenes (storyboard/make_frames.py) animated with GSAP; audio = original music + drip sound + SFX."""
import os, sys, json, shutil, subprocess, importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
SB = f'{ROOT}/storyboard'
SH = f'{ROOT}/_shared'
spec = importlib.util.spec_from_file_location('mf', f'{SB}/make_frames.py')
mf = importlib.util.module_from_spec(spec); spec.loader.exec_module(mf)
FPS = 30
SRC_A = f'{ROOT}/raw/A_clean.mp4'

# scene: (storyboard frame id, start, end, clip A in-point or None, kind)
PLAN = {
 1: dict(name='KulitKusam', total=10.0, scenes=[
     ('v1f1', 0.0, 2.2, 0.0, 'hook'), ('v1f2', 2.2, 4.6, None, 'prod'), ('v1f3', 4.6, 6.4, None, 'art'), ('v1f4', 6.4, 10.0, None, 'offer')]),
 2: dict(name='DuaBahanAktif', total=10.6, scenes=[
     ('v2f1', 0.0, 2.0, None, 'sale'), ('v2f2', 2.0, 4.4, None, 'numbers'), ('v2f3', 4.4, 6.8, 2.3, 'text'), ('v2f4', 6.8, 10.6, None, 'offer')]),
 3: dict(name='Beli2Percuma1', total=10.8, scenes=[
     ('v3f1', 0.0, 2.0, None, 'kinetic'), ('v3f2', 2.0, 4.0, None, 'poster'), ('v3f3', 4.0, 5.8, None, 'art'),
     ('v3f4', 5.8, 8.8, 5.0, 'text'), ('v3f5', 8.8, 10.8, None, 'end')]),
}
BODY = {fid: (theme, body) for v in mf.V.values() for fid, _, theme, body in v}


def seg(ss, dur, out):
    """Clip A full-bleed: 848x848 -> 1920x1920, crop the 9:16 window used in the storyboard, light sharpen."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur + 0.2}', '-i', SRC_A, '-vf',
                    f'fps=30,scale=1920:1920:flags=lanczos,crop=1080:1920:{mf.A_CROP_X}:0,unsharp=5:5:0.45:3:3:0.2,format=yuv420p',
                    '-frames:v', str(round(dur * FPS)), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-r', '30', out], check=True)


def drip_audio(ss, dur, out):
    """Natural drip sound from clip A (quiet in the source): lift it, cut rumble."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur}', '-i', SRC_A, '-vn', '-af',
                    f'highpass=f=120,volume=12dB,afade=t=in:d=0.05,afade=t=out:st={dur - 0.15}:d=0.15', '-ar', '48000', '-ac', '2', out], check=True)


# ---------- animation (scoped to each scene wrapper #S<sid>) ----------
def tweens(sid, kind, dur):
    P = f'#S{sid}'
    t = []; a = t.append
    late = kind in ('offer', 'end')
    # ambient motion
    a(f'tl.fromTo("{P} .rays",{{rotation:0}},{{rotation:14,duration:{dur},ease:"none"}},0);')
    a(f'tl.fromTo("{P} .glow",{{opacity:0.35,scale:0.85}},{{opacity:1,scale:1.06,duration:{dur},ease:"sine.out"}},0);')
    a(f'tl.fromTo("{P} .kb",{{scale:1.0}},{{scale:1.09,duration:{dur},ease:"none",transformOrigin:"50% 40%"}},0);')
    a(f'tl.fromTo("{P} .sweep",{{x:0}},{{x:2300,duration:1.3,ease:"power1.inOut"}},0.45);')
    # editorial type
    a(f'tl.fromTo("{P} .kick",{{clipPath:"inset(0% 100% 0% 0%)",opacity:0}},{{clipPath:"inset(0% 0% 0% 0%)",opacity:1,duration:0.55,ease:"power2.out"}},0.04);')
    a(f'tl.fromTo("{P} .hl:not(.n1 .hl):not(.n2 .hl)",{{opacity:0,y:46,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.65,ease:"power3.out"}},0.1);')
    a(f'tl.fromTo("{P} > .body, {P} .t.body",{{opacity:0,y:18}},{{opacity:1,y:0,duration:0.45,ease:"power2.out"}},{0.5 if kind == "numbers" else 0.34});')
    a(f'tl.fromTo("{P} .tags:not(.n1 .tags):not(.n2 .tags)",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:0.45,ease:"power2.out"}},{1.15 if late else 0.55});')
    a(f'tl.fromTo("{P} .lab",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:0.4,ease:"back.out(1.6)"}},0.7);')
    a(f'tl.fromTo("{P} .rule",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power2.inOut",transformOrigin:"0% 50%"}},0.55);')
    # opening offer line (Beli 2 Percuma 1 + sementara stok masih ada)
    a(f'tl.fromTo("{P} .promo",{{opacity:0,y:-30,scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.5,ease:"back.out(1.6)",transformOrigin:"0% 50%"}},0.02);')
    a(f'tl.fromTo("{P} .ps",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:0.4,ease:"power2.out"}},0.5);')
    a(f'tl.to("{P} .ps",{{scale:1.05,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut",transformOrigin:"50% 50%"}},0.95);')
    # numbers
    a(f'tl.fromTo("{P} .n1",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.55,ease:"power3.out"}},0.1);')
    a(f'tl.fromTo("{P} .n2",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.55,ease:"power3.out"}},0.8);')
    # product pictures
    a(f'tl.fromTo("{P} .kbp",{{opacity:0,y:140,rotation:-3}},{{opacity:1,y:0,rotation:0,duration:0.65,ease:"power3.out"}},0.22);')
    a(f'tl.fromTo("{P} .kbp img",{{scale:1}},{{scale:1.06,duration:{dur},ease:"none"}},0);')
    a(f'tl.fromTo("{P} .art",{{opacity:0,scale:0.86}},{{opacity:1,scale:1,duration:0.55,ease:"power3.out"}},0.3);')
    a(f'tl.to("{P} .art",{{scale:1.03,duration:{max(dur - 0.9, 0.3):.2f},ease:"sine.inOut"}},0.85);')
    # kinetic offer
    a(f'tl.fromTo("{P} .big .a",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(1.4)"}},0.05);')
    a(f'tl.fromTo("{P} .big .b",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.45,ease:"back.out(1.6)"}},0.35);')
    a(f'tl.fromTo("{P} .gift",{{scale:0.4,opacity:0,rotation:-18}},{{scale:1,opacity:1,rotation:0,duration:0.45,ease:"back.out(2)"}},{1.1 if late else 0.6});')
    a(f'tl.to("{P} .gift",{{rotation:8,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"}},{1.6 if late else 1.1});')
    # sparkles twinkle
    a(f'tl.fromTo("{P} .spk",{{opacity:0,rotation:-60}},{{opacity:1,rotation:30,duration:0.5,ease:"power2.out",stagger:0.18}},0.45);')
    a(f'tl.to("{P} .spk",{{opacity:0.35,duration:0.4,yoyo:true,repeat:{max(1, int((dur - 1.2) / 0.4)) | 1},ease:"sine.inOut",stagger:0.12}},1.0);')
    # checkout button
    if kind in ('offer', 'end'):
        bt = 0.95 if kind == 'offer' else 0.7
        a(f'tl.fromTo("{P} .cta",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(1.8)"}},{bt});')
        a(f'tl.to("{P} .btn",{{scale:1.07,duration:0.32,yoyo:true,repeat:{max(1, int((dur - bt - 0.7) / 0.32)) | 1},ease:"sine.inOut"}},{bt + 0.5});')
        a(f'tl.fromTo("{P} .btn svg",{{rotation:0}},{{rotation:-12,duration:0.14,yoyo:true,repeat:5,ease:"sine.inOut"}},{bt + 0.5});')
    return ''.join(t)


def sfx_for(kind, first):
    """(name, offset, volume) - a sound on every text/visual entrance, kept tasteful."""
    fx = []  # client rule: never use whoosh SFX (too loud)
    # client rules: no whoosh, no sparkle. Soft 'ting' (chime), gentle pops and clicks only.
    fx += {
        'hook': [('chime', 0.15, 0.22), ('click-soft', 0.7, 0.5)],
        'prod': [('chime', 0.5, 0.22), ('pop', 0.6, 0.24)],
        'art': [('chime', 0.35, 0.22)],
        'offer': [('pop', 0.3, 0.3), ('chime', 0.95, 0.3)],
        'sale': [('chime', 0.3, 0.22)],
        'numbers': [('pop', 0.12, 0.32), ('pop', 0.82, 0.32)],
        'text': [('click-soft', 0.14, 0.5), ('pop', 0.6, 0.24)],
        'kinetic': [('pop', 0.06, 0.24), ('pop', 0.36, 0.22), ('chime', 0.62, 0.2)],
        'poster': [('pop', 0.25, 0.3), ('chime', 0.5, 0.22)],
        'end': [('pop', 0.7, 0.36), ('chime', 1.15, 0.32)],
    }[kind]
    return fx


def flen(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())


COMP_CSS = mf.CSS


def comp(cid, body, js, dur):
    return f'''<template>
<style>
{COMP_CSS}
</style>
<div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{dur}">
{body}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["{cid}"] = tl;
</script>
</template>
'''


def build(v):
    pl = PLAN[v]; d = f'{ROOT}/video{v}'; total = pl['total']
    shutil.rmtree(d, ignore_errors=True)
    for sub in ['compositions', 'assets/footage', 'assets/audio']: os.makedirs(f'{d}/{sub}')
    shutil.copytree(f'{SB}/assets/fonts', f'{d}/assets/fonts'); shutil.copytree(f'{SH}/sfx', f'{d}/assets/sfx')
    shutil.copytree(f'{SB}/assets/img', f'{d}/assets/img')
    json.dump({'$schema': 'https://hyperframes.heygen.com/schema/hyperframes.json', 'paths': {'blocks': 'compositions', 'assets': 'assets'}, 'media': {'autoProxy': True}, 'authoringSkill': 'hyperframes'}, open(f'{d}/hyperframes.json', 'w'), indent=2)
    json.dump({'name': f'serum-video{v}', 'private': True, 'type': 'module'}, open(f'{d}/package.json', 'w'), indent=2)
    # music bed (original, royalty-free), trimmed + faded to the video length
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{SH}/music/bed.wav', '-t', f'{total}', '-af', f'afade=t=in:d=0.3,afade=t=out:st={total - 1.0}:d=1.0', f'{d}/assets/audio/music.wav'], check=True)
    clips, hosts, auds, fx = [], [], [], []
    for i, (fid, st, en, ain, kind) in enumerate(pl['scenes'], 1):
        sid = f's{i}'; dur = round(en - st, 3); theme, html = BODY[fid]
        if ain is not None:
            seg(ain, dur, f'{d}/assets/footage/{sid}.mp4')
            clips.append(f'<video id="v{i}" class="clip" src="assets/footage/{sid}.mp4" data-start="{st:.3f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
            drip_audio(ain, dur, f'{d}/assets/audio/drip{i}.wav')
            auds.append(f'<audio id="drip{i}" class="clip" src="assets/audio/drip{i}.wav" data-start="{st:.3f}" data-duration="{dur}" data-track-index="3" data-volume="1"></audio>')
        cid = f'{sid}-{kind}'
        open(f'{d}/compositions/{cid}.html', 'w').write(comp(cid, f'<div id="S{sid}" class="{theme}" style="position:absolute;inset:0">{html}</div>', tweens(sid, kind, dur), dur))
        hosts.append(f'<div id="h{i}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st:.3f}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:5"></div>')
        SC = {'chime': 0.3, 'sparkle': 0.55, 'pop': 0.65, 'click-soft': 0.65, 'whoosh': 0.75, 'whoosh-short': 0.75}  # softer SFX under a TikTok music track
        fx += [(n, round(st + o, 3), round(vol * SC.get(n, 1), 3)) for n, o, vol in sfx_for(kind, i == 1)]
    auds.insert(0, f'<audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{total}" data-track-index="2" data-volume="0.55"></audio>')
    lanes = {k: -1 for k in range(4, 14)}
    for j, (n, s, vol) in enumerate(sorted(fx, key=lambda x: x[1]), 1):
        dd = round(min(flen(f'{SH}/sfx/{n}.mp3'), total - s), 3); ln = next(k for k, e in lanes.items() if e <= s); lanes[ln] = s + dd
        auds.append(f'<audio id="fx{j}" class="clip" src="assets/sfx/{n}.mp3" data-start="{s}" data-duration="{dd}" data-track-index="{ln}" data-volume="{vol}"></audio>')
    open(f'{d}/index.html', 'w').write(f'''<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join(clips)}
{chr(10).join(hosts)}
{chr(10).join(auds)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
''')
    print(f'video{v}', pl['name'], 'total', total)


if __name__ == '__main__':
    for v in [int(x) for x in sys.argv[1:]] or [1, 2, 3]:
        build(v)
