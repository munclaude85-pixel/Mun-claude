"""Build the 3 CHARMS Intelligence Serum conversion videos as HyperFrames projects (style = storyboard).
Usage: python3 build.py [1 2 3]
Footage: raw/A_bm.mp4 (serum drip, English labels replaced by Malay) + raw/B_2104.mp4 (bottle in hand, song muted).
Each scene's footage is pre-framed by FFmpeg (blurred backdrop + gold-framed inset inside the TikTok safe zone);
graphics are HyperFrames/GSAP compositions; audio = original music bed + drip sound from clip A + SFX."""
import os, sys, json, shutil, subprocess, importlib.util
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
SB = f'{ROOT}/storyboard'
SH = f'{ROOT}/_shared'
spec = importlib.util.spec_from_file_location('mf', f'{SB}/make_frames.py')
mf = importlib.util.module_from_spec(spec); spec.loader.exec_module(mf)
FPS = 30
SRC = {'A': f'{ROOT}/raw/A_bm.mp4', 'B': f'{ROOT}/raw/B_2104.mp4'}

# scene: (storyboard frame id, start, end, footage (clip, source in-point) or None, kind for animation/SFX)
PLAN = {
 1: dict(name='KulitKusam', total=10.0, scenes=[
     ('v1f1', 0.0, 2.2, ('A', 0.0), 'hook'), ('v1f2', 2.2, 4.6, ('B', 0.0), 'prod'), ('v1f3', 4.6, 6.4, None, 'art'),
     ('v1f4', 6.4, 8.2, None, 'offer'), ('v1f5', 8.2, 10.0, ('B', 2.4), 'cta')]),
 2: dict(name='DuaBahanAktif', total=10.6, scenes=[
     ('v2f1', 0.0, 2.0, ('B', 4.3), 'hook'), ('v2f2', 2.0, 4.4, None, 'art'), ('v2f3', 4.4, 6.8, ('A', 2.3), 'text'),
     ('v2f4', 6.8, 8.4, None, 'offer'), ('v2f5', 8.4, 10.6, ('B', 6.3), 'cta')]),
 3: dict(name='Beli2Percuma1', total=10.8, scenes=[
     ('v3f1', 0.0, 2.0, ('B', 8.6), 'offerpanel'), ('v3f2', 2.0, 4.0, None, 'offer'), ('v3f3', 4.0, 5.8, None, 'art'),
     ('v3f4', 5.8, 8.8, ('A', 5.0), 'text'), ('v3f5', 8.8, 10.8, ('B', 10.6), 'cta')]),
}
BODY = {fid: (lay, body) for v in mf.V.values() for fid, lay, body in v}

# inset geometry (same as storyboard CSS)
GEO = {'tall': (250, 470, 580, 1031, 30), 'small': (305, 790, 420, 747, 28), 'sq': (100, 620, 860, 860, 34)}


def masks(kind):
    x, y, w, h, r = GEO[kind]
    m, b = f'{SH}/mask_{kind}.png', f'{SH}/border_{kind}.png'
    if not os.path.exists(m):
        im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); im.save(m)
        bd = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(bd).rounded_rectangle((2, 2, w - 3, h - 3), r - 2, outline=(232, 194, 122, 255), width=5); bd.save(b)
    return m, b


def seg(clip, ss, dur, out, kind):
    """Framed footage scene: blurred full-bleed backdrop + gold-framed inset, 1080x1920, 30 fps, no audio."""
    if kind == 'full':  # sharp full-bleed clip (offer poster is overlaid in the centre by the graphics layer)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur + 0.2}', '-i', SRC[clip], '-vf',
                        'fps=30,scale=1080:1920:flags=lanczos,hqdn3d=1.2:1.2:4:4,unsharp=5:5:0.8:3:3:0.3,format=yuv420p',
                        '-frames:v', str(round(dur * FPS)), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-r', '30', out], check=True)
        return
    x, y, w, h, _ = GEO[kind]
    m, b = masks(kind)
    nf = round(dur * FPS)
    if kind != 'sq':  # 360x640 phone clip: upscale, light denoise + sharpen
        base = 'fps=30,scale=1080:1920:flags=lanczos,hqdn3d=1.2:1.2:4:4'
        fg = f'scale={w}:{h}:flags=lanczos,unsharp=5:5:0.7:3:3:0.3'
    else:  # 848x848 studio clip
        base = 'fps=30,scale=1920:1920:flags=lanczos,crop=1080:1920'
        fg = f'scale={w}:{h}:flags=lanczos,unsharp=5:5:0.4'
    fc = (f'[0:v]split[a][b];[a]{base},boxblur=40:2,eq=brightness=-0.16:saturation=0.9[bg];'
          f'[b]fps=30,{fg},format=rgba[f0];[1:v]format=gray[mk];[f0][mk]alphamerge[f1];[f1][2:v]overlay=0:0[fg];'
          f'[bg][fg]overlay={x}:{y},format=yuv420p[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur + 0.2}', '-i', SRC[clip], '-loop', '1', '-i', m, '-loop', '1', '-i', b,
                    '-filter_complex', fc, '-map', '[o]', '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-r', '30', out], check=True)


def drip_audio(ss, dur, out):
    """Natural drip sound from clip A (quiet in the source): lift it, cut rumble."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur}', '-i', SRC['A'], '-vn', '-af',
                    f'highpass=f=120,volume=12dB,afade=t=in:d=0.05,afade=t=out:st={dur - 0.15}:d=0.15', '-ar', '48000', '-ac', '2', out], check=True)


# ---------- animation (scoped to each scene wrapper #S<sid>) ----------
def tweens(sid, kind):
    P = f'#S{sid}'
    t = []; a = t.append
    if kind in ('art', 'offer'):
        a(f'tl.fromTo("{P} .studio",{{opacity:0}},{{opacity:1,duration:0.18,ease:"none"}},0);')
        a(f'tl.fromTo("{P} .glow",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.8,ease:"power2.out"}},0);')
        a(f'tl.fromTo("{P} .ring",{{opacity:0,scale:0.85,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:0.9,ease:"power2.out"}},0.05);')
    a(f'tl.fromTo("{P} .p",{{opacity:0,y:30,scale:0.97}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"power3.out"}},0.02);')
    a(f'tl.fromTo("{P} .k",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.07);')
    a(f'tl.fromTo("{P} .h",{{clipPath:"inset(0% 0% 100% 0%)",y:18}},{{clipPath:"inset(0% 0% 0% 0%)",y:0,duration:0.5,ease:"power3.out"}},0.12);')
    a(f'tl.fromTo("{P} .s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.24);')
    a(f'tl.fromTo("{P} .chip, {P} .ib2",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)",stagger:0.14}},0.42);')
    a(f'tl.fromTo("{P} .card",{{y:160,opacity:0,rotation:-7}},{{y:0,opacity:1,rotation:-2,duration:0.55,ease:"power3.out"}},0.22);')
    a(f'tl.to("{P} .card",{{scale:1.04,duration:1.2,ease:"sine.inOut"}},0.8);')
    a(f'tl.fromTo("{P} .tag",{{opacity:0,y:20,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.32,ease:"back.out(1.6)"}},0.7);')
    a(f'tl.fromTo("{P} .art",{{opacity:0,scale:0.86}},{{opacity:1,scale:1,duration:0.55,ease:"power3.out"}},0.3);')
    a(f'tl.to("{P} .art",{{scale:1.03,duration:1.2,ease:"sine.inOut"}},0.85);')
    a(f'tl.fromTo("{P} .gift",{{scale:0.5,opacity:0,rotation:-15}},{{scale:1,opacity:1,rotation:0,duration:0.4,ease:"back.out(2)"}},0.3);')
    a(f'tl.to("{P} .gift",{{rotation:8,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"}},1.0);')
    a(f'tl.fromTo("{P} .pill",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.32,ease:"back.out(1.6)"}},0.32);')
    a(f'tl.fromTo("{P} .ln2",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.5);')
    a(f'tl.to("{P} .pill",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},1.0);')
    a(f'tl.fromTo("{P} .pill svg",{{rotation:0}},{{rotation:-12,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},1.05);')
    return ''.join(t)


def sfx_for(kind, first, nchips):
    """(name, offset, volume) - a sound on every text/visual entrance, kept tasteful."""
    fx = [('whoosh' if first else 'whoosh-short', 0.0, 0.35)]
    if kind == 'hook': fx += [('sparkle', 0.12, 0.35), ('pop', 0.45, 0.32)]
    if kind == 'prod': fx += [('sparkle', 0.12, 0.32)] + [('pop', 0.42 + 0.14 * k, 0.26) for k in range(nchips)]
    if kind == 'text': fx += [('click-soft', 0.14, 0.5)] + [('pop', 0.42 + 0.14 * k, 0.26) for k in range(nchips)]
    if kind == 'art': fx += [('sparkle', 0.35, 0.34)]
    if kind == 'offer': fx += [('pop', 0.3, 0.3), ('chime', 0.72, 0.3)]
    if kind == 'offerpanel': fx += [('pop', 0.3, 0.34), ('chime', 1.0, 0.28)]
    if kind == 'cta': fx += [('pop', 0.34, 0.36), ('chime', 1.0, 0.32)]
    return fx


def flen(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())


COMP_CSS = mf.CSS + """
.p{box-sizing:border-box;left:96px;width:816px}
.card img{width:100%;display:block}
"""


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
    for i, (fid, st, en, foot, kind) in enumerate(pl['scenes'], 1):
        sid = f's{i}'; dur = round(en - st, 3); lay, html = BODY[fid]
        if foot:
            clip, ss = foot
            seg(clip, ss, dur, f'{d}/assets/footage/{sid}.mp4', lay)
            clips.append(f'<video id="v{i}" class="clip" src="assets/footage/{sid}.mp4" data-start="{st:.3f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
            if clip == 'A':
                drip_audio(ss, dur, f'{d}/assets/audio/drip{i}.wav')
                auds.append(f'<audio id="drip{i}" class="clip" src="assets/audio/drip{i}.wav" data-start="{st:.3f}" data-duration="{dur}" data-track-index="3" data-volume="1"></audio>')
        html = html.replace('TAGY', f'{mf.TAGY.get(fid, 1440)}px')
        cid = f'{sid}-{kind}'
        open(f'{d}/compositions/{cid}.html', 'w').write(comp(cid, f'<div id="S{sid}" style="position:absolute;inset:0">{html}</div>', tweens(sid, kind), dur))
        hosts.append(f'<div id="h{i}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st:.3f}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:5"></div>')
        nchips = html.count('class="chip"') + html.count('class="ib2"')
        fx += [(n, round(st + o, 3), vol) for n, o, vol in sfx_for(kind, i == 1, nchips)]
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
