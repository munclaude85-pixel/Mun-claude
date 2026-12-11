"""Build the 3 CHARMS Promotion 12.12 videos as HyperFrames projects (style = storyboard v4).
Usage: python3 build.py [1 2 3]
Footage: founder takes (Promo2/4/5) from Drive, in FT. Voice = full take, kept continuous.
Visual cuts follow the approved storyboard; studio scenes play over the continuing voice."""
import os, sys, json, re, shutil, subprocess, importlib.util
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
FT = '/tmp/claude-0/s/642442062798/scratchpad/ft'
SH = f'{ROOT}/_shared'
spec = importlib.util.spec_from_file_location('mf', f'{ROOT}/storyboard/make_frames.py')
mf = importlib.util.module_from_spec(spec); spec.loader.exec_module(mf)   # scene html + CSS (same as storyboard)
CAPS = json.load(open(f'{ROOT}/captions.json'))
CAPS['Promo6cut'] = json.load(open(f'{ROOT}/captions_v4.json'))
CAPS['Promo7cut'] = json.load(open(f'{ROOT}/captions_v5.json'))
FPS = 30

# scene: (index into storyboard V[video], start, end, footage) footage = 'full' | 'inset' | None (studio)
PLAN = {
 1: dict(name='BeliDuaPercumaSatu', clip='Promo2', total=10.6, scenes=[
     (0, 0.0, 2.0, 'full'), (1, 2.0, 4.0, 'inset'), (2, 4.0, 6.0, 'full'), (3, 6.0, 8.0, None), (4, 8.0, 10.6, 'full')]),
 2: dict(name='PromoDahBerlangsung', clip='Promo4', total=13.0, scenes=[
     (0, 0.0, 2.0, 'full'), (1, 2.0, 4.0, 'full'), (2, 4.0, 5.8, None), (3, 5.8, 8.2, 'full'), (4, 8.2, 10.4, 'full'), (5, 10.4, 13.0, 'full')]),
 4: dict(name='PromoBermula', clip='Promo6cut', total=13.0, scenes=[   # Promo6 take cut + 3% speed-up (see TIKTOK notes)
     (0, 0.0, 2.52, 'full'), (1, 2.52, 4.95, None), (2, 4.95, 6.88, None), (3, 6.88, 9.24, None), (4, 9.24, 13.0, 'wide')]),
 5: dict(name='BeliDuaLagiJimat', clip='Promo7cut', total=12.17, scenes=[   # Promo7 take, pauses cut, voice untouched
     (0, 0.0, 2.56, 'full'), (1, 2.56, 3.89, None), (2, 3.89, 7.04, None), (3, 7.04, 12.17, 'wide')]),
 # Intelligence Serum (b-roll, no voice): scene = (k, start, end, mode, clip, in-point)
 6: dict(name='SerumDulang', clip=None, total=10.8, scenes=[
     (0, 0.0, 2.6, 'full', 'IS_c', 0.0), (1, 2.6, 5.3, None), (2, 5.3, 8.0, None), (3, 8.0, 10.8, 'full', 'IS_c', 2.0)]),
 7: dict(name='SerumPam', clip=None, total=12.4, scenes=[
     (0, 0.0, 2.8, 'full', 'IS_b', 0.0), (1, 2.8, 5.8, 'full', 'IS_b', 2.8), (2, 5.8, 8.6, None), (3, 8.6, 12.4, 'full', 'IS_b', 5.8)]),
 8: dict(name='SerumTitisan', clip=None, total=11.6, scenes=[
     (0, 0.0, 2.8, 'full', 'IS_w', 0.0), (1, 2.8, 5.6, None), (2, 5.6, 8.4, 'full', 'IS_w', 2.8), (3, 8.4, 11.6, 'full', 'IS_w', 5.6)]),
 9: dict(name='SerumEmas', clip=None, total=12.0, scenes=[
     (0, 0.0, 2.8, 'full', 'IS_a', 3.4), (1, 2.8, 5.6, None), (2, 5.6, 8.6, 'full', 'IS_a', 6.2), (3, 8.6, 12.0, 'full', 'IS_a', 9.2)]),
 3: dict(name='DiskaunHadiah', clip='Promo5', total=10.8, scenes=[
     (0, 0.0, 2.7, 'full'), (1, 2.7, 4.2, 'full'), (2, 4.2, 6.75, 'inset'), (3, 6.75, 8.6, None), (4, 8.6, 10.8, 'full')]),
}

def dur_of(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())

def masks(w=520, h=900, name='inset'):
    """Rounded-corner alpha mask + gold border for a framed shot (inset 520x900 or wide 864x1536), radius 30, 4px."""
    m = f'{SH}/{name}_mask.png'; b = f'{SH}/{name}_border.png'
    if not os.path.exists(m):
        im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255); im.save(m)
        bd = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(bd).rounded_rectangle((1, 1, w - 2, h - 2), 30, outline=(232, 194, 122, 255), width=4); bd.save(b)
    return m, b

CLEAN = 'fps=30,scale=1080:1920:flags=lanczos,hqdn3d=1.2:1.2:4:4,unsharp=5:5:0.8:3:3:0.3'

def seg(src, ss, dur, out, mode, hold=0.0):
    """Cut [ss, ss+dur) from the take (original orientation, upscaled, 30 fps, no audio); hold = freeze last frame."""
    nf = round((dur + hold) * FPS)
    tp = f',tpad=stop_mode=clone:stop_duration={hold}' if hold else ''
    if mode == 'full':
        fc = f'[0:v]{CLEAN}{tp},format=yuv420p[o]'; ins = ['-i', src]
    elif mode == 'wide':   # whole frame at 80% (864x1536 at 60,150) over a blurred copy: hand-held product stays in the safe zone
        m, b = masks(864, 1536, 'wide')
        fc = (f'[0:v]{CLEAN}{tp},split[a][b];[a]boxblur=40:2,eq=brightness=-0.12:saturation=0.9[bg];'
              f'[b]scale=864:1536:flags=lanczos,format=rgba[fg0];[1:v]format=gray[mk];[fg0][mk]alphamerge[fg1];'
              f'[fg1][2:v]overlay=0:0[fg];[bg][fg]overlay=60:150,format=yuv420p[o]')
        ins = ['-i', src]
    else:
        m, b = masks()
        fc = (f'[0:v]{CLEAN}{tp},split[a][b];[a]boxblur=40:2,eq=brightness=-0.12:saturation=0.9[bg];'
              f'[b]scale=520:924:flags=lanczos,crop=520:900:0:10,format=rgba[fg0];[1:v]format=gray[mk];[fg0][mk]alphamerge[fg1];'
              f'[fg1][2:v]overlay=0:0[fg];[bg][fg]overlay=250:640,format=yuv420p[o]')
        ins = ['-i', src, '-loop', '1', '-i', m, '-loop', '1', '-i', b]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur}'] + ins[:2] + ins[2:] + \
          ['-filter_complex', fc, '-map', '[o]', '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-r', '30', out]
    if mode != 'full':  # -ss/-t only for the take, not the still masks
        m, b = masks(864, 1536, 'wide') if mode == 'wide' else masks()
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{dur}', '-i', src, '-loop', '1', '-i', m, '-loop', '1', '-i', b,
               '-filter_complex', fc, '-map', '[o]', '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-r', '30', out]
    subprocess.run(cmd, check=True)

def voice(src, out):
    """Founder voice, whole take: rumble cut + light denoise. Loudness is normalised on the final mix."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-af', 'highpass=f=80,afftdn=nr=8:nf=-40,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120',
                    '-ar', '48000', '-ac', '2', out], check=True)

# ---------- animation (scoped to each scene wrapper #S<sid>) ----------
def tweens(sid, kind):
    P = f'#S{sid}'
    t = []
    a = t.append
    if kind in ('offer', 'uv', 'ingr', 'poster', 'offer2', 'offer1'):
        a(f'tl.fromTo("{P} .studio",{{opacity:0}},{{opacity:1,duration:0.18,ease:"none"}},0);')
        a(f'tl.fromTo("{P} .glow",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.8,ease:"power2.out"}},0);')
        a(f'tl.fromTo("{P} .ring",{{opacity:0,scale:0.85,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:0.9,ease:"power2.out"}},0.05);')
    a(f'tl.fromTo("{P} .p",{{opacity:0,y:30,scale:0.97}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"power3.out"}},0.02);')
    a(f'tl.fromTo("{P} .k",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.07);')
    a(f'tl.fromTo("{P} .h",{{clipPath:"inset(0% 0% 100% 0%)",y:18}},{{clipPath:"inset(0% 0% 0% 0%)",y:0,duration:0.5,ease:"power3.out"}},0.12);')
    a(f'tl.fromTo("{P} .s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.24);')
    a(f'tl.fromTo("{P} .chip, {P} .ib2",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)",stagger:0.14}},0.42);')
    a(f'tl.fromTo("{P} .ing div",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)",stagger:0.14}},0.4);')
    a(f'tl.fromTo("{P} .card",{{y:160,opacity:0,rotation:-7}},{{y:0,opacity:1,rotation:-2,duration:0.55,ease:"power3.out"}},0.22);')
    a(f'tl.to("{P} .card",{{scale:1.04,duration:1.2,ease:"sine.inOut"}},0.8);')
    a(f'tl.fromTo("{P} .tag",{{opacity:0,y:20,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.32,ease:"back.out(1.6)"}},0.7);')
    a(f'tl.fromTo("{P} .art",{{opacity:0,scale:0.86}},{{opacity:1,scale:1,duration:0.55,ease:"power3.out"}},0.3);')
    a(f'tl.fromTo("{P} .art path[stroke-dasharray]",{{strokeDashoffset:96}},{{strokeDashoffset:0,duration:1.4,ease:"none"}},0.45);')
    a(f'tl.fromTo("{P} .gift",{{scale:0.5,opacity:0,rotation:-15}},{{scale:1,opacity:1,rotation:0,duration:0.4,ease:"back.out(2)"}},0.3);')
    a(f'tl.to("{P} .gift",{{rotation:8,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"}},1.0);')
    a(f'tl.fromTo("{P} .pill",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.32,ease:"back.out(1.6)"}},0.32);')
    a(f'tl.fromTo("{P} .ln2",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.5);')
    a(f'tl.to("{P} .pill",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},1.2);')
    a(f'tl.fromTo("{P} .pill svg",{{rotation:0}},{{rotation:-12,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},1.25);')
    # small floating jar badge: pops in after the panel, then bobs gently
    a(f'tl.fromTo("{P} .jb",{{scale:0.3,opacity:0,rotation:-12}},{{scale:1,opacity:1,rotation:0,duration:0.45,ease:"back.out(2)"}},0.6);')
    a(f'tl.to("{P} .jb .jr",{{y:-12,duration:0.9,yoyo:true,repeat:5,ease:"sine.inOut"}},1.05);')
    a(f'tl.fromTo("{P} .jb .jl",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},0.85);')
    return ''.join(t)

def sfx_for(kind, first):
    """(name, offset, volume): kept low under the voice."""
    fx = [('tap-soft', 0.0, 0.4)]   # owner: no whoosh; soft warm tap on each scene change
    if kind == 'hook': fx.append(('pop', 0.45, 0.3))
    if kind == 'prod2': fx += [('sparkle', 0.15, 0.28), ('pop', 0.45, 0.25)]
    if kind == 'text': fx += [('pop', 0.42 + 0.14 * k, 0.24) for k in range(3)]
    if kind == 'offer': fx += [('pop', 0.7, 0.3), ('sparkle', 0.75, 0.28)]
    if kind == 'offerpanel': fx += [('pop', 0.3, 0.3), ('sparkle', 1.0, 0.25)]
    if kind == 'uv': fx += [('sparkle', 0.5, 0.25)]
    if kind == 'poster': fx += [('pop', 0.42 + 0.14 * k, 0.24) for k in range(3)]
    if kind == 'offer1': fx += [('pop', 0.5, 0.28), ('pop', 0.75, 0.26)]
    if kind == 'offer2': fx += [('pop', 0.7, 0.3), ('pop', 0.85, 0.26)]
    if kind == 'ingr': fx += [('pop', 0.4 + 0.14 * k, 0.22) for k in range(4)] + [('sparkle', 1.1, 0.2)]
    if kind == 'hookmini': fx += [('pop', 0.12, 0.3), ('pop', 0.62, 0.26)]   # panel, then jar badge
    if kind == 'ctamini': fx += [('pop', 0.34, 0.32), ('pop', 0.62, 0.24)]
    if kind == 'cta': fx += [('pop', 0.34, 0.32), ('sparkle', 1.2, 0.3)]
    return [f for f in fx if f[0] != 'sparkle']   # owner: never use the sparkle sound

DROP_SFX = {(2, 'sparkle', 2.15), (3, 'sparkle', 4.35), (4, 'pop', 5.65)}   # owner asked: no first (product-reveal) sparkle in V2, V3
SFX_LEN = {'tap-soft': 0.36, 'click-soft': 0.36, 'pop': 0.72, 'sparkle': 1.8, 'whoosh-short': 0.57, 'whoosh': 0.57, 'key-press': 0.3}
COMP_CSS = mf.CSS + """
.p{box-sizing:border-box;left:96px;width:816px}
.cap{position:absolute;left:90px;width:830px;top:1330px;text-align:center;font-family:'InterV';font-weight:800;font-size:54px;line-height:1.15;color:#fff;-webkit-text-stroke:2px rgba(42,26,12,.9);paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.6);opacity:0}
.cap .hl{color:#F6D27A;white-space:nowrap}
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
    pl = PLAN[v]; d = f'{ROOT}/video{v}'; src = f'{FT}/{pl["clip"]}.mp4' if pl['clip'] else None
    shutil.rmtree(d, ignore_errors=True)
    for sub in ['compositions', 'assets/footage', 'assets/audio']: os.makedirs(f'{d}/{sub}')
    shutil.copytree(f'{SH}/fonts', f'{d}/assets/fonts'); shutil.copytree(f'{SH}/sfx', f'{d}/assets/sfx'); shutil.copytree(f'{SH}/img', f'{d}/assets/img')
    json.dump({'$schema': 'https://hyperframes.heygen.com/schema/hyperframes.json', 'paths': {'blocks': 'compositions', 'assets': 'assets'}, 'media': {'autoProxy': True}, 'authoringSkill': 'hyperframes'}, open(f'{d}/hyperframes.json', 'w'), indent=2)
    json.dump({'name': f'promo1212-video{v}', 'private': True, 'type': 'module'}, open(f'{d}/package.json', 'w'), indent=2)
    if src and not os.path.exists(src): src = src[:-4] + '.mov'
    if src: vd = dur_of(src); voice(src, f'{d}/assets/audio/voice.wav')
    clips, hosts, fx = [], [], []
    for i, (k, st, en, foot, *own) in enumerate(pl['scenes'], 1):
        bg, kind, args = mf.V[v][k]; sid = f's{i}'; dur = round(en - st, 3)
        if foot and own:   # b-roll scene: its own clip and in-point
            fsrc = f'{FT}/{own[0]}.mp4'; real = min(dur, dur_of(fsrc) - own[1]); hold = round(dur - real, 3) if dur - real > 0.02 else 0.0
            seg(fsrc, own[1], round(real if hold else dur, 3), f'{d}/assets/footage/{sid}.mp4', foot, hold)
        elif foot:
            real = min(dur, vd - st); hold = round(dur - real, 3) if dur - real > 0.02 else 0.0
            seg(src, st, round(real if hold else dur, 3), f'{d}/assets/footage/{sid}.mp4', foot, hold)
        if foot:
            clips.append(f'<video id="v{i}" class="clip" src="assets/footage/{sid}.mp4" data-start="{st:.3f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
        html = mf.scene(kind, sid, mf.Y[v], **args)
        if 'LIVE sekarang' in html: html = html.replace(mf.BAG, mf.LIVE)
        html = html.replace('<div style="position:absolute;left:190px;top:800px', '<div class="art" style="position:absolute;left:190px;top:800px')
        html = html.replace('<div style="position:absolute;left:140px', '<div class="art" style="position:absolute;left:140px')
        html = html.replace('<div style="width:96px;height:96px">', '<div class="gift" style="width:96px;height:96px">')
        html = html.replace('src="img/', 'src="assets/img/')
        cid = f'{sid}-{kind}'
        open(f'{d}/compositions/{cid}.html', 'w').write(comp(cid, f'<div id="S{sid}" class="look-{mf.LOOK.get(v, "glass")}" style="position:absolute;inset:0">{html}</div>', tweens(sid, kind), dur))
        hosts.append(f'<div id="h{i}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st:.3f}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:5"></div>')
        fx += [(n, round(st + o, 3), vol) for n, o, vol in sfx_for(kind, i == 1) if (v, n, round(st + o, 3)) not in DROP_SFX]
    # captions: founder's words, one chunk at a time
    caps = CAPS.get(pl['clip'], []); body, js = '', ''
    for j, c in enumerate(caps):
        txt = re.sub(r'\[(.+?)\]', r'<span class="hl">\1</span>', c['text'])
        body += f'<div id="c{j}" class="cap">{txt}</div>'
        st, en = c['start'], min(c['end'], pl['total'] - 0.05)
        js += (f'tl.fromTo("#c{j}",{{opacity:0,scale:0.92,y:10}},{{opacity:1,scale:1,y:0,duration:0.14,ease:"power2.out"}},{st});'
               f'tl.to("#c{j}",{{opacity:0,duration:0.08,ease:"none"}},{max(st + 0.2, en - 0.08)});')
    open(f'{d}/compositions/captions.html', 'w').write(comp('captions', body, js, pl['total']))
    hosts.append(f'<div id="hcap" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{pl["total"]}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:8"></div>')
    auds = [f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{min(vd, pl["total"]):.3f}" data-track-index="3" data-volume="1"></audio>'] if src else []
    lanes = {k: -1 for k in range(4, 12)}
    for j, (n, s, vol) in enumerate(sorted(fx, key=lambda x: x[1]), 1):
        dd = min(SFX_LEN[n], round(pl['total'] - s, 3)); ln = next(k for k, e in lanes.items() if e <= s); lanes[ln] = s + dd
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
<div id="root" data-composition-id="main" data-start="0" data-duration="{pl['total']}" data-width="1080" data-height="1920" data-fps="30">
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
    print(f'video{v}', pl['name'], 'total', pl['total'], 'voice', round(vd, 2) if src else None)

if __name__ == '__main__':
    for v in [int(x) for x in sys.argv[1:]] or [1, 2, 3]:
        build(v)
