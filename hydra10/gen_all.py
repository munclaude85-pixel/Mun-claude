"""Generator for CHARMS Hydra Fresh videos 1-10 (HyperFrames projects), style v2.
Usage: python3 gen_all.py [video1 video2 ...]   (default: all)
Shared files (fonts, sfx, certificate images, project boilerplate) live in hydra10/_shared.
"""
import os, sys, shutil, subprocess, json
import cv2
from PIL import Image

ROOT = '/home/user/Mun-claude/hydra10'
SH = f'{ROOT}/_shared'
FT = '/tmp/claude-0/s/987036156507/scratchpad/ft'   # source footage (downloaded from Drive)
CLIPS = {f.split('_')[0]: f for f in os.listdir(FT)} if os.path.isdir(FT) else {}
FLIP = {'B', 'D', 'E'}                     # front-camera selfies: jar label is mirrored
CROP = {'D': 'crop=316:562:43:39'}         # D has a black bar on the left
# Jar size per clip (one size per video, except video8 which shows all 3):
#   squat jar, white liner (same jars/session): A, C, F, E   tall frosted jar: G, H 0-11.2, I   talent jar: B, D
#   small 5g (clear glass): H 11.2-15, L, M     J: lineup of all 3 sizes
CUTS = {'B': [12.86], 'D': [5.48, 8.49, 9.06], 'E': [8.58], 'H': [5.58, 11.2], 'I': [6.2], 'L': [8.7], 'M': [17.43]}

# ---------- style ----------
CSS = """@font-face{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf');font-weight:400 900}
@font-face{font-family:'PlayfairI';src:url('assets/fonts/PlayfairDisplay-Italic.ttf');font-style:italic;font-weight:400 900}
@font-face{font-family:'InterV';src:url('assets/fonts/Inter.ttf');font-weight:100 900}
#root{position:absolute;inset:0;font-family:'InterV',sans-serif;color:#3F2A1A}
.p{position:absolute;left:120px;width:768px;text-align:center;background:linear-gradient(160deg,rgba(255,253,248,.97),rgba(247,236,214,.97));border:2px solid rgba(184,134,43,.6);border-radius:30px;padding:24px 36px 28px;box-shadow:0 18px 44px rgba(40,25,10,.30),inset 0 0 0 7px rgba(255,255,255,.55)}
.orn{display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:10px}
.orn i{display:block;height:2px;width:74px;background:linear-gradient(90deg,rgba(184,134,43,0),#B8862B)}
.orn i.r{background:linear-gradient(90deg,#B8862B,rgba(184,134,43,0))}
.orn b{display:block;width:12px;height:12px;background:#B8862B;transform:rotate(45deg)}
.lab{font-weight:800;font-size:28px;letter-spacing:.18em;color:#7A5410;margin-bottom:4px}
.h{font-family:'Cinzel',serif;font-weight:700;line-height:1.12;color:#3F2A1A;letter-spacing:.01em}
.g{font-family:'PlayfairI',serif;font-style:italic;font-weight:700;color:#7A5410;letter-spacing:0}
.s{font-size:31px;font-weight:500;line-height:1.35;margin-top:10px;color:#4A3220}
.chips{display:flex;gap:14px;margin-top:16px;justify-content:center;flex-wrap:wrap}
.chip{padding:10px 26px;border-radius:40px;background:linear-gradient(180deg,#9C6E1C,#7A5410);color:#fff;font-weight:700;font-size:28px;letter-spacing:.03em}
.ib2{display:inline-flex;align-items:center;gap:10px;padding:8px 22px 8px 12px;border-radius:40px;background:#fff;border:2px solid #E8C27A;font-weight:700;font-size:29px}
.ib2 svg{width:40px;height:40px}
.card{position:absolute;background:#fff;border:6px solid #fff;border-radius:14px;box-shadow:0 22px 56px rgba(0,0,0,.45);overflow:hidden}
.card img{width:100%;display:block}
.tag{position:absolute;background:#3E4A2E;color:#fff;font-weight:700;font-size:28px;padding:10px 24px;border-radius:30px;white-space:nowrap}
.pill{display:inline-flex;align-items:center;gap:12px;padding:14px 40px 14px 26px;border-radius:60px;background:linear-gradient(180deg,#9C6E1C,#7A5410);color:#fff;font-weight:800;font-size:36px;margin-top:16px;box-shadow:0 8px 20px rgba(122,84,16,.35)}
.pill svg{width:50px;height:50px}
.ln2{font-family:'PlayfairI',serif;font-style:italic;font-weight:600;font-size:33px;color:#5A3D12;margin-top:12px}
.ing{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px}
.ing div{display:flex;align-items:center;gap:12px;background:#fff;border:2px solid #E8C27A;border-radius:18px;padding:12px 16px;font-weight:700;font-size:29px;text-align:left}
.ing svg{width:52px;height:52px;flex:none}
.cream{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#FFFDF8 0%,#FBF5EC 45%,#EBD6AE 100%)}
.ring{position:absolute;border:3px solid rgba(184,134,43,.35);border-radius:50%}"""

DROP = '<svg viewBox="0 0 64 64"><path d="M32 6C22 22 14 31 14 41a18 18 0 0 0 36 0C50 31 42 22 32 6z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/></svg>'
SUN = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="12" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><g stroke="#B8862B" stroke-width="4" stroke-linecap="round"><path d="M32 4v9M32 51v9M4 32h9M51 32h9M12 12l6 6M46 46l6 6M12 52l6-6M46 18l6-6"/></g></svg>'
TINT = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#E9C3A0" stroke="#B8862B" stroke-width="3"/><circle cx="24" cy="26" r="6" fill="#F6DEC6"/></svg>'
LEAF = '<svg viewBox="0 0 64 64"><path d="M32 58C20 44 18 24 32 6c14 18 12 38 0 52z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/><path d="M32 14v40" stroke="#3E4A2E" stroke-width="3"/></svg>'
OLIVE = '<svg viewBox="0 0 64 64"><ellipse cx="30" cy="38" rx="14" ry="18" fill="#8E9B4A" stroke="#3E4A2E" stroke-width="3"/><path d="M34 20c6-10 16-12 22-10-4 8-12 12-22 10z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/></svg>'
CAPS = '<svg viewBox="0 0 64 64"><g transform="rotate(-35 32 32)"><rect x="12" y="22" width="40" height="20" rx="10" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><path d="M32 22v20" stroke="#B8862B" stroke-width="3"/></g></svg>'
BAG = '<svg viewBox="0 0 64 64"><path d="M10 22h44l-4 34H14z" fill="#FFD21F" stroke="#3F2A1A" stroke-width="3" stroke-linejoin="round"/><path d="M22 26v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#3F2A1A" stroke-width="4" stroke-linecap="round"/></svg>'
ORN = '<div class="orn"><i></i><b></b><i class="r"></i></div>'

def pop(sel, t):
    return f'tl.fromTo("{sel}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{t});'

def reveal(sid, sub=True):
    """Panel fades up, ornament draws out, title wipes up, subtitle follows."""
    tw = (f'tl.fromTo("#{sid}-p",{{opacity:0,y:26}},{{opacity:1,y:0,duration:0.42,ease:"power3.out"}},0);'
          f'tl.fromTo("#{sid}-p .orn i",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.out"}},0.08);'
          f'tl.fromTo("#{sid}-p .orn b",{{scale:0,rotation:-135}},{{scale:1,rotation:45,duration:0.4,ease:"back.out(2)"}},0.12);'
          f'tl.fromTo("#{sid}-h",{{clipPath:"inset(0% 0% 100% 0%)",y:16}},{{clipPath:"inset(0% 0% 0% 0%)",y:0,duration:0.5,ease:"power3.out"}},0.1);')
    if sub:
        tw += f'tl.fromTo("#{sid}-s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.22);'
    return tw

def pstyle(pos, y):
    if pos == 'bot':  # bottom edge at y=1208, narrower right edge below y 840
        return 'top:auto;bottom:712px;width:660px;padding:20px 28px 24px'
    return f'top:{y}px'

# ---------- scene templates: (sid, pos, y, **args) -> (html, tweens, sfx[(name, t, vol)]) ----------
def T_hook(sid, pos, y, title, sub, fs=62):
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{ORN}<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div>'
         f'<div id="{sid}-s" class="s" style="font-size:33px">{sub}</div></div>')
    return h, reveal(sid), [('whoosh', 0.02, 0.4)]

def T_text(sid, pos, y, title, sub, icons=(), fs=46):
    chips = ''
    if icons:
        chips = '<div class="chips">' + ''.join(f'<span id="{sid}-i{k}" class="ib2">{ic}{lb}</span>' for k, (ic, lb) in enumerate(icons)) + '</div>'
    subh = f'<div id="{sid}-s" class="s">{sub}</div>' if sub else ''
    h = f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{ORN}<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div>{subh}{chips}</div>'
    tw = reveal(sid, bool(sub)); fx = []
    for k in range(len(icons)):
        tw += pop(f'#{sid}-i{k}', 0.4 + 0.2 * k); fx.append(('pop', 0.4 + 0.2 * k, 0.45))
    return h, tw, fx

def T_step(sid, pos, y, n, title, sub, fs=48, lab=None):
    lab = lab or f'LANGKAH {n}'
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}"><div id="{sid}-l" class="lab">{lab}</div>{ORN}'
         f'<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div><div id="{sid}-s" class="s" style="font-size:30px;margin-top:6px">{sub}</div></div>')
    tw = reveal(sid) + f'tl.fromTo("#{sid}-l",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.05);'
    return h, tw, [('click-soft', 0.15, 0.6)]

def T_prod(sid, pos, y, note=None, chips=('Lembap', 'Lindung', 'Tint')):
    ch = ''.join(f'<span id="{sid}-c{k}" class="chip">{c}</span>' for k, c in enumerate(chips))
    nt = f'<div class="s" style="font-size:28px;margin-top:12px">{note}</div>' if note else ''
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}"><div class="lab">CHARMS</div>{ORN}'
         f'<div id="{sid}-h" class="h" style="font-size:{66 if pos == "top" else 56}px">Hydra <span class="g">Fresh</span></div>'
         f'<div id="{sid}-s" class="s" style="margin-top:6px;font-size:{30 if pos == "top" else 28}px">Tinted Moisturiser · <b>SPF50+ PA++++</b></div><div class="chips">{ch}</div>{nt}</div>')
    tw = reveal(sid) + ''.join(pop(f'#{sid}-c{k}', 0.45 + 0.12 * k) for k in range(len(chips)))
    return h, tw, [('sparkle', 0.12, 0.4), ('pop', 0.45, 0.4)]

def card_dims(img, maxw=480, maxh=440):
    w, h = Image.open(f'{SH}/img/{img}').size
    cw = min(maxw, maxh * w / h)
    return int(cw), int(cw * h / w)

def T_bukti(sid, pos, y, title, sub, cards, blur=False):
    """cards: [(img, tag)] - one card centred, or two side by side."""
    bg = '' if blur else '<div class="cream"></div><div class="ring" style="left:250px;top:610px;width:580px;height:580px"></div>'
    h = bg + (f'<div id="{sid}-p" class="p" style="top:{y}px">{ORN}<div id="{sid}-h" class="h" style="font-size:48px">{title}</div>'
              f'<div id="{sid}-s" class="s" style="font-size:30px">{sub}</div></div>')
    tw = reveal(sid); top0 = y + 260
    if len(cards) == 1:
        img, tag = cards[0]; cw, ch = card_dims(img)
        h += (f'<div id="{sid}-c0" class="card" style="left:{540 - cw // 2}px;top:{top0 + (440 - ch) // 2}px;width:{cw}px"><img src="assets/img/{img}" alt="{tag}"></div>'
              f'<div id="{sid}-t0" class="tag" style="left:50%;top:{top0 + 470}px;transform:translateX(-50%)">{tag}</div>')
        tw += (f'tl.fromTo("#{sid}-c0",{{y:160,opacity:0,rotation:-6}},{{y:0,opacity:1,rotation:-2,duration:0.5,ease:"power3.out"}},0.2);'
               f'tl.to("#{sid}-c0",{{scale:1.04,duration:1.4,ease:"sine.inOut"}},0.7);'
               f'tl.fromTo("#{sid}-t0",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},0.65);')
    else:
        for k, (img, tag) in enumerate(cards):
            cw, ch = card_dims(img, 300, 360); left = 150 if k == 0 else 470; rot = -4 if k == 0 else 3
            h += (f'<div id="{sid}-c{k}" class="card" style="left:{left}px;top:{top0 + (360 - ch) // 2}px;width:{cw}px"><img src="assets/img/{img}" alt="{tag}"></div>'
                  f'<div id="{sid}-t{k}" class="tag" style="left:{left + cw // 2}px;top:{top0 + 400}px;transform:translateX(-50%)">{tag}</div>')
            tw += (f'tl.fromTo("#{sid}-c{k}",{{x:{-220 if k == 0 else 220},opacity:0,rotation:{-12 if k == 0 else 10}}},{{x:0,opacity:1,rotation:{rot},duration:0.45,ease:"power3.out"}},{0.25 + 0.2 * k});'
                   f'tl.fromTo("#{sid}-t{k}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{0.75 + 0.1 * k});')
    return h, tw, [('whoosh-short', 0.18, 0.4), ('pop', 0.65, 0.45)]

def T_ingr(sid, pos, y, title, sub, items):
    cells = ''.join(f'<div id="{sid}-g{k}">{ic}{lb}</div>' for k, (ic, lb) in enumerate(items))
    h = (f'<div class="cream"></div><div class="ring" style="left:190px;top:760px;width:700px;height:700px"></div>'
         f'<div id="{sid}-p" class="p" style="top:{y + 60}px">{ORN}<div id="{sid}-h" class="h" style="font-size:52px">{title}</div><div id="{sid}-s" class="s" style="font-size:30px">{sub}</div><div class="ing">{cells}</div></div>')
    tw = reveal(sid) + ''.join(pop(f'#{sid}-g{k}', 0.4 + 0.16 * k) for k in range(len(items)))
    return h, tw, [('pop', 0.4 + 0.16 * k, 0.4) for k in range(len(items))]

CTA_Y = 380
def T_cta(sid, pos, y, l1, l2, btn, line):
    h = (f'<div id="{sid}-p" class="p" style="top:{CTA_Y}px;padding:22px 30px 26px">{ORN}<div id="{sid}-h" class="h" style="font-size:40px">{l1}<br><span class="g" style="font-size:44px">{l2}</span></div>'
         f'<div id="{sid}-b" class="pill">{BAG}{btn}</div><div id="{sid}-s" class="ln2">{line}</div></div>')
    tw = (reveal(sid, False) + pop(f'#{sid}-b', 0.3) +
          f'tl.fromTo("#{sid}-s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.5);'
          f'tl.to("#{sid}-b",{{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"}},1.4);'
          f'tl.fromTo("#{sid}-b svg",{{rotation:0}},{{rotation:-12,duration:0.15,yoyo:true,repeat:3,ease:"sine.inOut"}},1.45);')
    return h, tw, [('pop', 0.32, 0.5), ('sparkle', 1.4, 0.35)]

T = dict(hook=T_hook, text=T_text, step=T_step, prod=T_prod, bukti=T_bukti, ingr=T_ingr, cta=T_cta)

# ---------- specs ----------
# scene: (kind, out_dur, seg or None, pos, args)  seg = (clip, src_start, src_dur[, 'blur'])
# per video: (title, panel top y for 'top' panels, scenes)
# CTA variations (soft, different per video)
C = {
 1: ('Jenguk beg kuning dulu', 'Tengok dulu, mana tahu berkenan.'),
 2: ('Tekan beg kuning', 'Tengok harga dulu.'),
 3: ('Tengok dekat beg kuning', 'Mungkin ada harga yang sesuai untuk awak.'),
 4: ('Jenguk beg kuning sekejap', 'Tengok dulu harganya.'),
 5: ('Tekan beg kuning', 'Tengok dulu, tak rugi.'),
 6: ('Jenguk beg kuning dulu', 'Mana tahu ada harga yang sesuai.'),
 7: ('Tengok dekat beg kuning', 'Tengok dulu, baru buat keputusan.'),
 8: ('Tekan beg kuning', 'Tengok harga setiap saiz.'),
 9: ('Jenguk beg kuning dulu', 'Tengok harga dulu.'),
 10: ('Tengok dekat beg kuning', 'Mungkin ada harga yang sesuai untuk awak.'),
}
def cta(n, l1, l2): return dict(l1=l1, l2=l2, btn=C[n][0], line=C[n][1])

VIDEOS = {
 'video1': ('3 Langkah Pagi', 340, [
   ('hook', 2.0, ('D', 0.0, 2.0), 'top', dict(title='Pagi sibuk?', sub='Cuba 3 langkah ini.', fs=70)),
   ('text', 2.0, ('D', 5.55, 2.0), 'top', dict(title='Kulit perlu <span class="g">2 perkara</span>', sub='', icons=[(DROP, 'Lembapan'), (SUN, 'Lindung UV')], fs=46)),
   ('prod', 2.0, ('H', 1.0, 2.0), 'top', dict()),
   ('step', 2.0, ('B', 0.0, 2.0), 'top', dict(n=1, title='Titikkan', sub='pada dahi, pipi, hidung &amp; dagu.')),
   ('step', 2.0, ('B', 4.0, 2.0), 'top', dict(n=2, title='Ratakan', sub='perlahan ke seluruh wajah.')),
   ('step', 2.0, ('B', 9.0, 2.0), 'top', dict(n=3, title='Tepuk lembut', sub='hingga sebati. Siap!')),
   ('bukti', 2.0, ('H', 6.0, 2.0, 'blur'), 'top', dict(title='Bukan sekadar <span class="g">cantik</span>', sub='Ada laporan ujian SPF &amp; sijil halal.', cards=[('spf.jpg', 'Laporan ujian SPF'), ('halal.jpg', 'Sijil Halal')], blur=True)),
   ('cta', 2.6, ('D', 9.1, 2.6), 'top', cta(1, 'Lembap. Terlindung.', 'Tona nampak sekata.')),
 ]),
 'video2': ('Tekstur Dari Dekat', 400, [
   ('hook', 2.0, ('F', 0.0, 1.6), 'top', dict(title='Tekstur dari dekat', sub='Lihat sendiri sebelum beli.', fs=58)),
   ('text', 2.2, ('F', 2.0, 2.2), 'top', dict(title='Krim <span class="g">lembut</span>', sub='dengan warna tint semula jadi.', fs=58)),
   ('step', 2.0, ('F', 4.2, 2.0), 'top', dict(n=1, title='Ambil secukupnya', sub='dengan hujung jari yang bersih.', fs=44)),
   ('step', 2.0, ('F', 6.2, 2.0), 'top', dict(n=2, title='Ratakan nipis', sub='Tona kulit nampak lebih sekata.')),
   ('prod', 2.2, ('C', 10.0, 2.2), 'top', dict()),
   ('ingr', 2.2, None, 'top', dict(title='Apa di <span class="g">dalamnya?</span>', sub='Antara bahan dalam formula:', items=[(LEAF, 'Aloe Vera'), (OLIVE, 'Minyak Zaitun'), (CAPS, 'Vitamin E'), (DROP, 'Gliserin')])),
   ('cta', 2.6, ('C', 12.2, 2.6), 'top', cta(2, 'Satu langkah, rutin siang.', 'Lembap. Lindung. Tint.')),
 ]),
 'video3': ('1 Balang, 3 Fungsi', 430, [
   ('hook', 2.0, ('C', 0.0, 2.0), 'bot', dict(title='Malas pakai banyak lapis?', sub='Satu balang, 3 fungsi.', fs=44)),
   ('step', 1.9, ('C', 2.0, 1.9), 'bot', dict(n=1, title='Lembapkan', sub='Bantu kulit kekal lembap.', fs=46)),
   ('step', 1.9, ('C', 3.9, 1.9), 'bot', dict(n=2, title='Lindungi', sub='SPF50+ PA++++ untuk UVA &amp; UVB.', fs=46)),
   ('step', 1.9, ('C', 5.8, 1.9), 'bot', dict(n=3, title='Beri tint', sub='Tona kulit nampak lebih sekata.', fs=46)),
   ('prod', 2.2, ('C', 7.7, 2.2), 'bot', dict()),
   ('text', 2.0, ('A', 0.0, 2.0), 'top', dict(title='Rutin siang jadi <span class="g">ringkas</span>', sub='Sesuai untuk hari yang sibuk.', fs=44)),
   ('bukti', 2.0, None, 'top', dict(title='Disahkan <span class="g">halal</span>', sub='Hydra Fresh tersenarai dalam sijil halal.', cards=[('halal_full.jpg', 'Sijil Pengesahan Halal')])),
   ('cta', 2.6, ('A', 2.0, 2.6), 'top', cta(3, '3 fungsi, 1 langkah.', 'Mudah setiap pagi.')),
 ]),
 'video4': ('SPF50+ PA++++ Maksudnya', 420, [
   ('hook', 2.2, ('H', 3.0, 2.2), 'top', dict(title='SPF50+ PA++++', sub='Apa maksudnya? Jom faham.', fs=64)),
   ('text', 2.0, ('H', 8.0, 2.0), 'top', dict(title='<span class="g">SPF50+</span>', sub='Perlindungan daripada sinaran UVB.', icons=[(SUN, 'UVB')], fs=60)),
   ('text', 1.9, ('H', 10.0, 1.15), 'top', dict(title='<span class="g">PA++++</span>', sub='Gred tertinggi perlindungan UVA.', icons=[(SUN, 'UVA')], fs=60)),
   ('prod', 2.2, ('G', 1.0, 2.2), 'top', dict()),
   ('text', 2.2, ('G', 3.2, 2.2), 'top', dict(title='Pakai <span class="g">setiap pagi</span>', sub='Ulang pakai jika lama di luar.', fs=50)),
   ('bukti', 2.2, None, 'top', dict(title='Diuji di <span class="g">makmal</span>', sub='Graf transmisi UV daripada ujian makmal.', cards=[('uv_graph.jpg', 'Data transmisi UV')])),
   ('cta', 2.6, ('G', 5.4, 2.6), 'top', cta(4, 'Lindung UVA &amp; UVB,', 'setiap pagi.')),
 ]),
 'video5': ('Touch-up Dalam Kereta', 420, [
   ('hook', 2.0, ('E', 0.0, 2.0), 'bot', dict(title='Dalam kereta pun <span class="g">sempat</span>', sub='Touch-up dalam 3 langkah.', fs=44)),
   ('prod', 2.2, ('F', 8.8, 1.6), 'top', dict()),
   ('step', 2.0, ('E', 2.0, 2.0), 'bot', dict(n=1, title='Ambil sedikit', sub='dengan hujung jari.', fs=44)),
   ('step', 2.2, ('E', 4.0, 2.2), 'bot', dict(n=2, title='Titik &amp; ratakan', sub='pada pipi, dahi &amp; dagu.', fs=44)),
   ('step', 2.3, ('E', 6.2, 2.3), 'bot', dict(n=3, title='Tepuk hingga sebati', sub='Wajah nampak segar semula.', fs=38)),
   ('bukti', 2.2, None, 'top', dict(title='Inovasi <span class="g">tempatan</span>', sub='Pingat di RISE 2023, UTHM.', cards=[('rise_medal.jpg', 'Pingat RISE 2023')])),
   ('cta', 2.6, ('E', 8.65, 1.7), 'top', cta(5, 'Segar semula,', 'di mana-mana.')),
 ]),
 'video6': ('Sebelum Keluar Rumah', 340, [
   ('hook', 2.0, ('D', 2.0, 2.0), 'top', dict(title='Nak keluar rumah?', sub='Ini langkah terakhir rutin pagi.', fs=58)),
   ('text', 2.0, ('D', 4.0, 1.45), 'top', dict(title='1 langkah, <span class="g">3 fungsi</span>', sub='Lembap, lindung &amp; tint sekali gus.', fs=50)),
   ('step', 2.0, ('B', 2.0, 2.0), 'top', dict(n=1, title='Mula dari pipi', sub='titikkan sedikit demi sedikit.')),
   ('step', 2.6, ('B', 6.0, 2.6), 'top', dict(n=2, title='Ratakan ke luar', sub='dari tengah wajah ke tepi.')),
   ('step', 2.2, ('B', 11.0, 1.8), 'top', dict(n=3, title='Jangan lupa dagu', sub='&amp; bahagian tepi wajah.', fs=46)),
   ('bukti', 2.2, None, 'top', dict(title='Bukan sekadar <span class="g">tint</span>', sub='SPF50+ PA++++ ada laporan ujian.', cards=[('spf.jpg', 'Laporan ujian SPF')])),
   ('cta', 2.6, ('B', 12.92, 1.38), 'top', cta(6, 'CHARMS Hydra Fresh.', 'Siap untuk keluar.')),
 ]),
 'video7': ('Halal dan Bukti Sains', 420, [
   ('hook', 2.0, ('M', 0.0, 2.0), 'top', dict(title='Halal ke produk ni?', sub='Ini buktinya.', fs=56)),
   ('prod', 2.2, ('M', 2.0, 2.2), 'top', dict()),
   ('bukti', 2.2, None, 'top', dict(title='Ujian DNA <span class="g">halal</span>', sub='Diuji oleh penyelidik UTHM.', cards=[('jhpr.jpg', 'Jurnal JHPR, 2023')])),
   ('text', 2.8, ('M', 4.2, 2.2), 'top', dict(title='<span class="g">Keputusannya?</span>', sub='Tiada DNA babi dikesan dalam produk CHARMS yang diuji.', fs=56)),
   ('bukti', 2.2, None, 'top', dict(title='Turut <span class="g">dikaji</span>', sub='Kajian kulit CHARMS diterbitkan dalam jurnal.', cards=[('journal.jpg', 'Jurnal saintifik, 2025')])),
   ('text', 2.0, ('L', 0.0, 2.0), 'top', dict(title='Formula <span class="g">3 dalam 1</span>', sub='Lembap, lindung &amp; tint.', fs=50)),
   ('cta', 2.6, ('M', 6.4, 2.1), 'top', cta(7, 'Halal &amp;', 'berasaskan kajian.')),
 ]),
 'video8': ('Pilih Saiz', 400, [
   ('hook', 2.0, ('J', 0.0, 2.0), 'top', dict(title='Saiz mana <span class="g">sesuai?</span>', sub='Ada 3 pilihan.', fs=58)),
   ('step', 2.0, ('J', 2.0, 2.0), 'top', dict(n=1, lab='SAIZ 5g', title='Mudah dibawa', sub='Muat dalam beg tangan.')),
   ('step', 2.0, ('J', 4.0, 2.0), 'top', dict(n=2, lab='SAIZ 15g', title='Untuk harian', sub='Sesuai untuk rutin setiap pagi.')),
   ('step', 2.0, ('J', 6.0, 2.0), 'top', dict(n=3, lab='SAIZ 30g', title='Lebih tahan lama', sub='Untuk pemakaian lebih lama.', fs=46)),
   ('prod', 2.4, ('L', 2.0, 2.4), 'top', dict()),
   ('text', 2.2, ('L', 4.4, 2.2), 'top', dict(title='Formula <span class="g">yang sama</span>', sub='dalam setiap saiz.', fs=52)),
   ('cta', 2.6, ('J', 8.2, 2.6), 'top', cta(8, 'Pilih saiz anda.', '5g · 15g · 30g')),
 ]),
 'video9': ('3 Tip Pakai', 420, [
   ('hook', 2.0, ('I', 0.0, 2.0), 'top', dict(title='3 tip pakai <span class="g">tinted moisturiser</span>', sub='supaya hasil nampak sekata.', fs=46)),
   ('prod', 2.2, ('I', 2.0, 2.2), 'top', dict()),
   ('step', 2.0, ('I', 4.2, 1.9), 'top', dict(n=1, lab='TIP 1', title='Kulit bersih', sub='Pakai selepas cuci muka &amp; toner.')),
   ('step', 2.2, ('I', 6.3, 2.2), 'top', dict(n=2, lab='TIP 2', title='Ambil secukupnya', sub='Lapisan nipis lebih mudah sebati.', fs=44)),
   ('step', 2.2, ('I', 8.5, 2.2), 'top', dict(n=3, lab='TIP 3', title='Ulang pakai', sub='jika lama di bawah matahari.')),
   ('bukti', 2.2, None, 'top', dict(title='Kerjasama <span class="g">penyelidikan</span>', sub='CHARMS bekerjasama dengan UTHM sejak 2022.', cards=[('uthm_news.jpg', 'Berita, Februari 2022')])),
   ('cta', 2.6, ('I', 10.7, 2.6), 'top', cta(9, 'Rutin pagi lebih mudah.', 'Cuba hari ini.')),
 ]),
 'video10': ('SPF Dalam Pejabat', 420, [
   ('hook', 2.0, ('M', 8.5, 2.0), 'top', dict(title='Kerja dalam <span class="g">pejabat?</span>', sub='SPF tetap penting.', fs=58)),
   ('text', 2.0, ('M', 10.5, 2.0), 'top', dict(title='UVA boleh menembusi <span class="g">kaca</span>', sub='seperti tingkap pejabat &amp; kereta.', icons=[(SUN, 'UVA')], fs=42)),
   ('text', 2.0, ('M', 12.5, 2.0), 'top', dict(title='Ada <span class="g">PA++++</span>', sub='Perlindungan UVA gred tertinggi.', fs=56)),
   ('prod', 2.2, ('H', 13.45, 1.55), 'top', dict()),
   ('text', 2.2, ('H', 11.25, 2.2), 'top', dict(title='Sekali <span class="g">sapu</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=56)),
   ('bukti', 2.2, None, 'top', dict(title='Hasil <span class="g">penyelidikan</span>', sub='Anugerah RISE 2023, UTHM.', cards=[('rise_cert.jpg', 'Sijil Anugerah RISE 2023')])),
   ('cta', 2.8, ('M', 14.5, 2.8), 'top', cta(10, 'Lindung setiap hari,', 'di mana pun anda.')),
 ]),
}

def check_overlaps():
    used = []
    for vid, (_, _, scenes) in VIDEOS.items():
        for sc in scenes:
            if sc[2]:
                c, s, d = sc[2][:3]; used.append((c, s, s + d, vid))
                for cut in CUTS.get(c, []):
                    assert not (s < cut < s + d), f'{vid} {c} {s}+{d} spans cut {cut}'
    used.sort()
    for a, b in zip(used, used[1:]):
        if a[0] == b[0]: assert b[1] >= a[2] - 1e-6, f'overlap {a} {b}'
    print('footage: no overlaps, no cuts spanned;', len(used), 'segments')

def make_seg(dst, clip, ss, sd, out, mode=None):
    speed = sd / out
    vf = [CROP[clip]] if clip in CROP else []
    if speed < 0.97:
        vf += [f'setpts=PTS/{speed:.4f}', 'minterpolate=fps=30:mi_mode=blend']
    if clip in FLIP: vf.append('hflip')
    vf += ['scale=1080:1920:flags=lanczos', f"scale=w='1080*(1+0.06*t/{out})':h=-2:eval=frame:flags=lanczos",
           'crop=1080:1920', 'unsharp=5:5:0.5']
    if mode == 'blur': vf += ['gblur=sigma=28', 'eq=brightness=-0.18']
    vf += ['fps=30', 'format=yuv420p']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(sd), '-i', f'{FT}/{CLIPS[clip]}', '-an',
                    '-vf', ','.join(vf), '-t', str(out), '-c:v', 'libx264', '-crf', '16', '-preset', 'slow',
                    '-movflags', '+faststart', dst], check=True)

FC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
def face_top(path):
    """Smallest top edge of the largest detected face over 3 frames (None if no face)."""
    cap = cv2.VideoCapture(path); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); tops = []
    for f in [2, n // 2, n - 3]:
        cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, im = cap.read()
        if not ok: continue
        g = cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2GRAY)
        fs = cv2.CascadeClassifier.detectMultiScale(FC, g, 1.05, 4, minSize=(140, 140))
        if len(fs): x, y, w, h = max(fs, key=lambda a: a[2] * a[3]); tops.append((y * 2, (y + h) * 2))
    return tops

def build(vid, keep_footage=False):
    title, Y, scenes = VIDEOS[vid]
    d = f'{ROOT}/{vid}'
    old = f'{d}/assets/footage'
    if os.path.exists(d):
        for sub in ['compositions', 'assets/img', 'assets/fonts', 'assets/sfx'] + ([] if keep_footage else ['assets/footage']):
            shutil.rmtree(f'{d}/{sub}', ignore_errors=True)
    for sub in ['compositions', 'assets/footage', 'assets/img']: os.makedirs(f'{d}/{sub}', exist_ok=True)
    for f in ['AGENTS.md', 'CLAUDE.md', 'hyperframes.json', '.gitignore']: shutil.copy(f'{SH}/{f}', d)
    shutil.copytree(f'{SH}/fonts', f'{d}/assets/fonts'); shutil.copytree(f'{SH}/sfx', f'{d}/assets/sfx')
    pk = json.load(open(f'{SH}/package.json')); pk['name'] = vid; json.dump(pk, open(f'{d}/package.json', 'w'), indent=2)
    json.dump({'id': vid, 'name': f'CHARMS Hydra Fresh - {title}'}, open(f'{d}/meta.json', 'w'), indent=2)
    for stale in ['build_gen.py']:
        if os.path.exists(f'{d}/{stale}'): os.remove(f'{d}/{stale}')
    clips, hosts, sfx, log = [], [], [], []
    t = 0.0
    for i, (kind, dur, seg, pos, args) in enumerate(scenes, 1):
        sid = f'{kind}{i}'
        if seg:
            fp = f'{d}/assets/footage/s{i}.mp4'
            if not (keep_footage and os.path.exists(fp)): make_seg(fp, *seg[:3], dur, *(seg[3:] or [None]))
            if seg[0] in FLIP and pos == 'top' and kind != 'cta':
                log.append(f'  s{i} {seg[:3]} faces(top,bottom)={face_top(fp)} panel y={Y}')
            if kind == 'cta':
                clips.append(f'<div id="ctabg" class="clip" data-start="{t:.2f}" data-duration="{dur}" data-track-index="6" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 30%,#FFFDF8 0%,#FBF5EC 45%,#EBD6AE 100%);z-index:1"></div>')
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:220px;top:{CTA_Y + 340}px;width:640px;height:1138px;object-fit:cover;border-radius:30px;border:4px solid #E8C27A;box-shadow:0 20px 50px rgba(74,50,32,.35);z-index:2"></video>')
            else:
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
        for img, _ in args.get('cards', []): shutil.copy(f'{SH}/img/{img}', f'{d}/assets/img/')
        html, tw, fx = T[kind](sid, pos, Y, **args)
        open(f'{d}/compositions/{sid}.html', 'w').write(f'''<template>
<style>
{CSS}
</style>
<div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{html}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{tw}
window.__timelines["{sid}"] = tl;
</script>
</template>
''')
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t:.2f}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>')
        if i > 1 and kind != 'hook': fx = [('whoosh-short', -0.03, 0.4)] + fx
        sfx += [(n, round(t + rt, 2), v) for n, rt, v in fx]
        t += dur
    total = round(t, 2)
    DUR = {'click-soft': 0.36, 'pop': 0.72, 'sparkle': 1.8, 'whoosh-short': 0.57, 'whoosh': 0.57}
    lanes = {2: -1, 3: -1, 4: -1, 5: -1}; auds = []
    for j, (n, s, v) in enumerate(sorted(sfx, key=lambda x: x[1]), 1):
        s = max(0, s); dd = min(DUR[n], round(total - s, 2))
        ln = next(k for k, e in lanes.items() if e <= s); lanes[ln] = s + dd
        auds.append(f'<audio id="fx{j}" class="clip" src="assets/sfx/{n}.mp3" data-start="{s}" data-duration="{dd}" data-track-index="{ln}" data-volume="{v}"></audio>')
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
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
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
    print(vid, title, 'total', total, *log, sep='\n')

if __name__ == '__main__':
    args = sys.argv[1:]
    keep = '--keep-footage' in args
    args = [a for a in args if a != '--keep-footage']
    check_overlaps()
    for v in (args or list(VIDEOS)):
        build(v, keep)
