import re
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
FLIP = set()                                # never mirror the user's footage (user request)
CROP = {'D': 'crop=316:562:43:39', 'P': 'crop=360:500:0:0', 'S': 'crop=300:420:30:60'}  # P: cut the bottom so the jar in her other hand stays out         # D has a black bar on the left
# Jar size per clip (one size per video, except video8 which shows all 3):
#   squat jar, white liner (same jars/session): A, C, F, E   tall frosted jar: G, H 0-11.2, I   talent jar: B, D
#   small 5g (clear glass): H 11.2-15, L, M     J: lineup of all 3 sizes
CUTS = {'N': [9.0], 'P': [7.69], 'B': [12.86], 'D': [5.48, 8.49, 9.06], 'E': [8.58], 'H': [5.58, 11.2], 'I': [6.2], 'L': [8.7], 'M': [17.43]}

# ---------- style: "Kaca emas" (warm gold glass) ----------
CSS = """@font-face{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf');font-weight:400 900}
@font-face{font-family:'PF';src:url('assets/fonts/Playfair.ttf');font-weight:400 900}
@font-face{font-family:'PFI';src:url('assets/fonts/PlayfairDisplay-Italic.ttf');font-style:italic;font-weight:400 900}
@font-face{font-family:'InterV';src:url('assets/fonts/Inter.ttf');font-weight:100 900}
@font-face{font-family:'Mont';src:url('assets/fonts/Montserrat.woff2') format('woff2');font-weight:100 900}
#root{position:absolute;inset:0;font-family:'Mont',sans-serif;color:#fff;font-variant-numeric:lining-nums}
.h,.g,.ln2{font-variant-numeric:lining-nums}
.p{position:absolute;left:120px;width:768px;text-align:center;color:#fff;padding:30px 36px 34px;border-radius:40px;
 background:linear-gradient(160deg,rgba(74,48,20,.50),rgba(36,22,8,.40));backdrop-filter:blur(22px) saturate(1.25);-webkit-backdrop-filter:blur(22px) saturate(1.25);
 border:2px solid rgba(255,236,190,.55);box-shadow:0 24px 60px rgba(0,0,0,.32),inset 0 1px 0 rgba(255,255,255,.35)}
.k{display:inline-block;font-family:'Mont',sans-serif;font-style:normal;font-weight:800;font-size:28px;letter-spacing:.06em;padding:8px 26px 10px;border-radius:14px;background:linear-gradient(180deg,#FFE9A8 0%,#F2C55C 55%,#D9A441 100%);border:1.5px solid rgba(255,240,200,.8);color:#2A1A0C;margin-bottom:14px;box-shadow:0 6px 16px rgba(0,0,0,.35)}
.h{font-family:'Mont',sans-serif;font-weight:800;line-height:1.12;letter-spacing:-.01em;color:#fff;text-shadow:0 3px 0 rgba(30,18,6,.55),0 6px 18px rgba(0,0,0,.45)}
.g{font-family:'Mont',sans-serif;font-style:normal;font-weight:800;background:linear-gradient(180deg,#FFE7A6 0%,#F5B54A 55%,#E08A2A 100%);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 3px 0 rgba(40,20,4,.7)) drop-shadow(0 5px 10px rgba(0,0,0,.4))}
.s{font-size:33px;font-weight:500;line-height:1.35;margin-top:12px;color:#FFF7E8;text-shadow:0 2px 10px rgba(0,0,0,.4)}
.chips{display:flex;gap:14px;margin-top:18px;justify-content:center;flex-wrap:wrap}
.chip{padding:10px 26px;border-radius:40px;background:linear-gradient(180deg,#F6DC93,#D9A441);color:#2A1A0C;font-weight:800;font-size:28px}
.ib2{display:inline-flex;align-items:center;gap:10px;padding:8px 22px 8px 12px;border-radius:40px;background:rgba(255,250,240,.95);color:#2A1A0C;font-weight:800;font-size:29px}
.ib2 svg{width:40px;height:40px}
.card{position:absolute;background:#fff;border:6px solid #fff;border-radius:14px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden}
.card img{width:100%;display:block}
.tag{position:absolute;background:linear-gradient(180deg,#F6DC93,#D9A441);color:#2A1A0C;font-weight:800;font-size:28px;padding:10px 26px;border-radius:30px;white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.35)}
.pill{display:inline-flex;align-items:center;gap:12px;padding:16px 34px 16px 22px;border-radius:60px;background:linear-gradient(180deg,#FFE9A8 0%,#F2C55C 55%,#D9A441 100%);color:#2A1A0C;font-weight:900;font-size:33px;margin-top:20px;box-shadow:0 10px 26px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.8)}
.pill svg{width:50px;height:50px;flex:none}
.ln2{font-family:'Mont',sans-serif;font-style:normal;font-weight:600;font-size:32px;color:#FFF1D0;margin-top:14px}
.ing{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
.ing div{display:flex;align-items:center;gap:12px;background:rgba(255,250,240,.95);color:#2A1A0C;border-radius:18px;padding:12px 16px;font-weight:800;font-size:29px;text-align:left}
.ing svg{width:52px;height:52px;flex:none}
.studio{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#8A6430 0%,#5A3C18 38%,#2A1A0C 100%)}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,220,140,.45) 0%,rgba(255,220,140,0) 70%)}
.ring{position:absolute;border:3px solid rgba(240,205,130,.45);border-radius:50%}"""

CLEAN = {'video11', 'video12', 'video13', 'video14', 'video15', 'video16', 'video17'}  # no boxes/frames: text straight on full-screen footage, product shots push in
CLEAN_CSS = """.p{background:none!important;border:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;box-shadow:none!important}
.s,.ln2{text-shadow:0 2px 4px rgba(0,0,0,.7),0 0 14px rgba(0,0,0,.55)}
.scrim{position:absolute;left:0;width:1080px;pointer-events:none}
.scrim.top{top:0;height:1000px;background:linear-gradient(180deg,rgba(20,12,4,.78) 0%,rgba(20,12,4,.55) 60%,rgba(20,12,4,0) 100%)}
.scrim.bot{bottom:0;height:1150px;background:linear-gradient(0deg,rgba(20,12,4,.68) 0%,rgba(20,12,4,.45) 55%,rgba(20,12,4,0) 100%)}
.studio2{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,#7A5628 0%,#4A3014 45%,#22150A 100%)}"""

DROP = '<svg viewBox="0 0 64 64"><path d="M32 6C22 22 14 31 14 41a18 18 0 0 0 36 0C50 31 42 22 32 6z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/></svg>'
SUN = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="12" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><g stroke="#B8862B" stroke-width="4" stroke-linecap="round"><path d="M32 4v9M32 51v9M4 32h9M51 32h9M12 12l6 6M46 46l6 6M12 52l6-6M46 18l6-6"/></g></svg>'
TINT = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#E9C3A0" stroke="#B8862B" stroke-width="3"/><circle cx="24" cy="26" r="6" fill="#F6DEC6"/></svg>'
LEAF = '<svg viewBox="0 0 64 64"><path d="M32 58C20 44 18 24 32 6c14 18 12 38 0 52z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/><path d="M32 14v40" stroke="#3E4A2E" stroke-width="3"/></svg>'
OLIVE = '<svg viewBox="0 0 64 64"><ellipse cx="30" cy="38" rx="14" ry="18" fill="#8E9B4A" stroke="#3E4A2E" stroke-width="3"/><path d="M34 20c6-10 16-12 22-10-4 8-12 12-22 10z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/></svg>'
CAPS = '<svg viewBox="0 0 64 64"><g transform="rotate(-35 32 32)"><rect x="12" y="22" width="40" height="20" rx="10" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><path d="M32 22v20" stroke="#B8862B" stroke-width="3"/></g></svg>'
BAG = '<svg viewBox="0 0 64 64"><path d="M8 24h48l-6 32H14z" fill="#FFD21F" stroke="#2A1A0C" stroke-width="3" stroke-linejoin="round"/><path d="M20 24l8-14M44 24l-8-14" fill="none" stroke="#2A1A0C" stroke-width="4" stroke-linecap="round"/><path d="M22 34v14M32 34v14M42 34v14" stroke="#2A1A0C" stroke-width="3" stroke-linecap="round"/></svg>'

def pop(sel, t):
    return f'tl.fromTo("{sel}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{t});'

def reveal(sid, sub=True, kick=True):
    """Glass panel fades up, kicker drops in, title wipes up, subtitle follows."""
    tw = (f'tl.fromTo("#{sid}-p",{{opacity:0,y:30,scale:0.97}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"power3.out"}},0);'
          f'tl.fromTo("#{sid}-h",{{clipPath:"inset(0% 0% 100% 0%)",y:18}},{{clipPath:"inset(0% 0% 0% 0%)",y:0,duration:0.5,ease:"power3.out"}},0.1);')
    if kick: tw += f'tl.fromTo("#{sid}-k",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.05);'
    if sub: tw += f'tl.fromTo("#{sid}-s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.22);'
    return tw

def pstyle(pos, y):
    if pos == 'low':  # under the chin when the face sits high in frame
        return 'top:auto;bottom:640px;left:90px;width:760px;padding:16px 24px 18px'
    if pos == 'bot':  # bottom edge at y=1208, narrower right edge below y 840
        return 'top:auto;bottom:712px;width:660px;padding:24px 28px 28px'
    return f'top:{y}px'

def K(sid, text): return f'<div id="{sid}-k" class="k">{text}</div><br>'

# ---------- scene templates: (sid, pos, y, **args) -> (html, tweens, sfx[(name, t, vol)]) ----------
def T_hook(sid, pos, y, title, sub, fs=72, kick='CHARMS HYDRA FRESH'):
    fs = int(fs * 1.0)  # Montserrat is wide: use spec sizes as given
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{K(sid, kick)}<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div>'
         f'<div id="{sid}-s" class="s" style="font-size:34px">{sub}</div></div>')
    return h, reveal(sid), [('ting', 0.1, 0.4)]

def T_text(sid, pos, y, title, sub, icons=(), fs=56, kick=None):
    fs = int(fs * 1.0)  # Montserrat is wide: use spec sizes as given
    chips = ''
    if icons:
        chips = '<div class="chips">' + ''.join(f'<span id="{sid}-i{k}" class="ib2">{ic}{lb}</span>' for k, (ic, lb) in enumerate(icons)) + '</div>'
    subh = f'<div id="{sid}-s" class="s">{sub}</div>' if sub else ''
    h = f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{K(sid, kick) if kick else ""}<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div>{subh}{chips}</div>'
    tw = reveal(sid, bool(sub), bool(kick)); fx = []
    for k in range(len(icons)):
        tw += pop(f'#{sid}-i{k}', 0.4 + 0.2 * k); fx.append(('pop', 0.4 + 0.2 * k, 0.45))
    return h, tw, fx

def T_step(sid, pos, y, n, title, sub, fs=60, lab=None):
    fs = int(fs * 1.0)  # Montserrat is wide: use spec sizes as given
    lab = lab or f'LANGKAH {n}'
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{K(sid, lab)}'
         f'<div id="{sid}-h" class="h" style="font-size:{fs}px"><span class="g">{title}</span></div><div id="{sid}-s" class="s" style="font-size:32px">{sub}</div></div>')
    return h, reveal(sid), [('click-soft', 0.15, 0.6)]

def T_prod(sid, pos, y, note=None, chips=('Lembap', 'Lindung', 'Tint')):
    ch = ''.join(f'<span id="{sid}-c{k}" class="chip">{c}</span>' for k, c in enumerate(chips))
    nt = f'<div class="s" style="font-size:28px;margin-top:12px">{note}</div>' if note else ''
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{K(sid, "CHARMS")}'
         f'<div id="{sid}-h" class="h" style="font-size:{78 if pos == "top" else 64}px">Hydra <span class="g">Fresh</span></div>'
         f'<div id="{sid}-s" class="s" style="margin-top:8px;font-size:{31 if pos == "top" else 28}px">Tinted Moisturiser · <b>SPF50+ PA++++</b></div><div class="chips">{ch}</div>{nt}</div>')
    tw = reveal(sid) + ''.join(pop(f'#{sid}-c{k}', 0.45 + 0.12 * k) for k in range(len(chips)))
    return h, tw, [('ting', 0.12, 0.4), ('pop', 0.45, 0.4)]

def card_dims(img, maxw=480, maxh=440):
    w, h = Image.open(f'{SH}/img/{img}').size
    cw = min(maxw, maxh * w / h)
    return int(cw), int(cw * h / w)

STUDIO = '<div class="studio"></div><div class="glow" style="left:90px;top:500px;width:900px;height:900px"></div><div class="ring" style="left:250px;top:640px;width:580px;height:580px"></div>'

def T_bukti(sid, pos, y, title, sub, cards, blur=False):
    """cards: [(img, tag)] - one card centred, or two side by side."""
    bg = '' if blur else STUDIO
    h = bg + (f'<div id="{sid}-p" class="p" style="top:{y}px"><div id="{sid}-h" class="h" style="font-size:56px">{title}</div>'
              f'<div id="{sid}-s" class="s" style="font-size:31px">{sub}</div></div>')
    tw = reveal(sid, True, False); top0 = y + 250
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
    h = (STUDIO + f'<div id="{sid}-p" class="p" style="top:{y + 60}px"><div id="{sid}-h" class="h" style="font-size:60px">{title}</div><div id="{sid}-s" class="s" style="font-size:31px">{sub}</div><div class="ing">{cells}</div></div>')
    tw = reveal(sid, True, False) + ''.join(pop(f'#{sid}-g{k}', 0.4 + 0.16 * k) for k in range(len(items)))
    return h, tw, [('pop', 0.4 + 0.16 * k, 0.4) for k in range(len(items))]

CTA_Y = 360
def T_cta(sid, pos, y, l1, l2, btn, line):
    h = (f'<div id="{sid}-p" class="p" style="top:{CTA_Y}px;padding:26px 30px 28px"><div id="{sid}-h" class="h" style="font-size:46px">{l1}<br><span class="g" style="font-size:52px">{l2}</span></div>'
         f'<div id="{sid}-b" class="pill">{BAG}{btn}</div><div id="{sid}-s" class="ln2">{line}</div></div>')
    tw = (reveal(sid, False, False) + pop(f'#{sid}-b', 0.3) +
          f'tl.fromTo("#{sid}-s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},0.5);'
          f'tl.to("#{sid}-b",{{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"}},1.4);'
          f'tl.fromTo("#{sid}-b svg",{{rotation:0}},{{rotation:-12,duration:0.15,yoyo:true,repeat:3,ease:"sine.inOut"}},1.45);')
    return h, tw, [('pop', 0.32, 0.5), ('ting', 1.4, 0.35)]

def T_halal(sid, pos, y, title, sub, tag='Sijil Pengesahan Halal Malaysia', clean=False):
    """Halal certificate shown big, then a slow push-in on the Hydra Fresh line, highlighted."""
    W = 1000 if clean else 880; H = int(W * 1031 / 1280); k = W / 1280; top0 = y + 250
    hl = (int(262 * k), int(576 * k), int(472 * k), int(34 * k))  # 'CHARMS HYDRA FRESH TINTED MOISTURISER' row in image px
    box = (f'position:absolute;overflow:hidden;border-radius:6px;box-shadow:0 30px 70px rgba(0,0,0,.6)' if clean else '')
    h = ('<div class="studio2"></div>' if clean else STUDIO) + (f'<div id="{sid}-p" class="p" style="top:{y}px"><div id="{sid}-h" class="h" style="font-size:{72 if clean else 56}px">{title}</div>'
                  f'<div id="{sid}-s" class="s" style="font-size:{34 if clean else 31}px">{sub}</div></div>'
                  f'<div id="{sid}-c0" class="{"" if clean else "card"}" style="{box};left:{540 - W // 2}px;top:{top0}px;width:{W}px;height:{H}px">'
                  f'<div id="{sid}-z" style="position:absolute;inset:0;transform-origin:39% 57%">'
                  f'<img src="assets/img/halal_full.jpg" alt="Sijil Halal" style="width:{W}px;display:block">'
                  f'<div id="{sid}-hl" style="position:absolute;left:{hl[0]}px;top:{hl[1]}px;width:{hl[2]}px;height:{hl[3]}px;'
                  f'background:rgba(240,204,117,.45);border:3px solid #D9A441;border-radius:6px"></div></div></div>'
                  )
    tw = reveal(sid, True, False)
    tw += (f'tl.fromTo("#{sid}-c0",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"power3.out"}},0.15);'
           f'tl.fromTo("#{sid}-z",{{scale:1}},{{scale:1.55,duration:1.3,ease:"power2.inOut"}},0.8);'
           f'tl.fromTo("#{sid}-hl",{{opacity:0,scaleX:0.2}},{{opacity:1,scaleX:1,duration:0.35,ease:"power2.out"}},1.5);')
    return h, tw, [('ting', 0.1, 0.4), ('pop', 1.5, 0.45)]

CERT = {'spf.jpg': (1161, 1280), 'rise_cert.jpg': (1320, 1784), 'uthm_news.jpg': (1290, 2104), 'journal.jpg': (1320, 2236)}
def T_cert(sid, pos, y, title, sub, img, off=0.0, org='50% 50%', sc=1.4):
    """A proof document (lab report, award, news, journal) shown big, then a push-in on the part the line talks about."""
    iw, ih = CERT[img]; W = 1000; Hc = 1000; y = 240; top0 = y + 220
    op = off * 100 * ih / max(1, ih - Hc * iw / W)
    h = ('<div class="studio2"></div>' + f'<div id="{sid}-p" class="p" style="top:{y}px"><div id="{sid}-h" class="h" style="font-size:64px">{title}</div>'
         f'<div id="{sid}-s" class="s" style="font-size:32px">{sub}</div></div>'
         f'<div id="{sid}-c0" style="position:absolute;overflow:hidden;border-radius:6px;box-shadow:0 30px 70px rgba(0,0,0,.6);left:{540 - W // 2}px;top:{top0}px;width:{W}px;height:{Hc}px;background:#fff">'
         f'<div id="{sid}-z" style="position:absolute;inset:0;transform-origin:{org}">'
         f'<img src="assets/img/{img}" alt="{re.sub('<[^>]+>', '', title)}" style="width:{W}px;height:{Hc}px;display:block;object-fit:cover;object-position:50% {op:.1f}%"></div></div>')
    tw = reveal(sid, True, False)
    tw += (f'tl.fromTo("#{sid}-c0",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"power3.out"}},0.15);'
           f'tl.fromTo("#{sid}-z",{{scale:1}},{{scale:{sc},duration:1.2,ease:"power2.inOut"}},0.7);')
    return h, tw, [('ting', 0.1, 0.4), ('pop', 1.2, 0.45)]

def T_dna(sid, pos, y, title, sub):
    """JHPR porcine-DNA paper (UTHM, 2023): page shown, then push-in on its title, highlighted."""
    W = 940; Hc = 760; k = W / 896; top0 = y + 250
    hl = (int(110 * k), int(190 * k), int(676 * k), int(58 * k))  # paper title rows in image px
    h = ('<div class="studio2"></div>' + f'<div id="{sid}-p" class="p" style="top:{y}px"><div id="{sid}-h" class="h" style="font-size:66px">{title}</div>'
         f'<div id="{sid}-s" class="s" style="font-size:32px">{sub}</div></div>'
         f'<div id="{sid}-c0" style="position:absolute;overflow:hidden;border-radius:6px;box-shadow:0 30px 70px rgba(0,0,0,.6);left:{540 - W // 2}px;top:{top0}px;width:{W}px;height:{Hc}px;background:#fff">'
         f'<div id="{sid}-z" style="position:absolute;inset:0;transform-origin:50% 30%">'
         f'<img src="assets/img/jhpr.jpg" alt="Jurnal JHPR: ujian DNA babi" style="width:{W}px;display:block">'
         f'<div id="{sid}-hl" style="position:absolute;left:{hl[0]}px;top:{hl[1]}px;width:{hl[2]}px;height:{hl[3]}px;'
         f'background:rgba(240,204,117,.40);border:3px solid #D9A441;border-radius:6px"></div></div></div>')
    tw = reveal(sid, True, False)
    tw += (f'tl.fromTo("#{sid}-c0",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"power3.out"}},0.15);'
           f'tl.fromTo("#{sid}-z",{{scale:1}},{{scale:1.4,duration:1.3,ease:"power2.inOut"}},0.8);'
           f'tl.fromTo("#{sid}-hl",{{opacity:0,scaleX:0.2}},{{opacity:1,scaleX:1,duration:0.35,ease:"power2.out"}},1.5);')
    return h, tw, [('ting', 0.1, 0.4), ('pop', 1.5, 0.45)]

T = dict(hook=T_hook, text=T_text, step=T_step, prod=T_prod, bukti=T_bukti, ingr=T_ingr, cta=T_cta, halal=T_halal, dna=T_dna, cert=T_cert)

# ---------- specs ----------
# scene: (kind, out_dur, seg or None, pos, args)  seg = (clip, src_start, src_dur[, 'blur'])
# per video: (title, panel top y for 'top' panels, scenes)
# CTA variations around "Cuba tengok bakul kuning sekarang" (soft, different per video)
C = {
 1: ('Cuba tengok bakul kuning sekarang', 'Mana tahu ada yang berkenan.'),
 2: ('Jenguk bakul kuning sekarang', 'Tengok harga dulu.'),
 3: ('Tekan bakul kuning sekarang', 'Mungkin ada harga yang sesuai untuk awak.'),
 4: ('Cuba tengok bakul kuning sekarang', 'Tengok dulu harganya.'),
 7: ('Tengok bakul kuning sekarang', 'Tengok dulu, baru buat keputusan.'),
 8: ('Tekan bakul kuning sekarang', 'Tengok harga setiap saiz.'),
 9: ('Cuba jenguk bakul kuning', 'Mana tahu ada harga yang sesuai.'),
 10: ('Cuba tengok bakul kuning sekarang', 'Tengok dulu, tak rugi.'),
 11: ('Tekan bakul kuning sekarang', 'Tengok dulu harga terkini.'),
 12: ('Cuba tengok bakul kuning', 'Tengok dulu, baru pilih.'),
 13: ('Tekan bakul kuning sekarang', 'Mana tahu ada yang sesuai.'),
 14: ('Jenguk bakul kuning sekarang', 'Tengok harga dulu.'),
 15: ('Cuba tengok bakul kuning sekarang', 'Tengok dulu, tak rugi.'),
 16: ('Tekan bakul kuning sekarang', 'Tengok dulu harganya.'),
 17: ('Jenguk bakul kuning', 'Mungkin ada harga yang sesuai.'),
}
def cta(n, l1, l2): return dict(l1=l1, l2=l2, btn=C[n][0], line=C[n][1])

VIDEOS = {
 'video1': ('3 Langkah Pagi', 320, [
   ('hook', 2.0, ('D', 0.0, 2.0), 'top', dict(title='Pagi sibuk?', sub='Cuba 3 langkah ini.', fs=70)),
   ('text', 2.0, ('D', 5.55, 2.0), 'top', dict(title='Kulit perlu <span class="g">2 perkara</span>', sub='', icons=[(DROP, 'Lembapan'), (SUN, 'Lindung UV')], fs=46)),
   ('prod', 2.0, ('H', 1.0, 2.0), 'top', dict()),
   ('step', 2.0, ('B', 0.0, 2.0), 'top', dict(n=1, title='Titikkan', sub='pada dahi, pipi, hidung &amp; dagu.')),
   ('step', 2.0, ('B', 4.0, 2.0), 'top', dict(n=2, title='Ratakan', sub='perlahan ke seluruh wajah.')),
   ('step', 2.0, ('B', 9.0, 2.0), 'top', dict(n=3, title='Tepuk lembut', sub='hingga sebati. Siap!')),
   ('bukti', 2.0, ('H', 6.0, 2.0, 'blur'), 'top', dict(title='Bukan sekadar <span class="g">cantik</span>', sub='Ada laporan ujian SPF &amp; sijil halal.', cards=[('spf.jpg', 'Laporan ujian SPF'), ('halal.jpg', 'Sijil Halal')], blur=True)),
   ('cta', 2.6, ('G', 8.0, 2.6), 'top', cta(1, 'Lembap. Terlindung.', 'Tona nampak sekata.')),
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
 'video7': ('Halal dan Bukti Sains', 420, [
   ('hook', 2.0, ('M', 0.0, 2.0), 'top', dict(title='Halal ke produk ni?', sub='Ini buktinya.', fs=56)),
   ('prod', 2.2, ('M', 2.0, 2.2), 'top', dict()),
   ('bukti', 2.2, None, 'top', dict(title='Ujian DNA <span class="g">halal</span>', sub='Diuji oleh penyelidik UTHM.', cards=[('jhpr.jpg', 'Jurnal JHPR, 2023')])),
   ('text', 2.8, ('M', 4.2, 2.2), 'top', dict(title='<span class="g">Keputusannya?</span>', sub='Tiada DNA babi dikesan dalam produk CHARMS yang diuji.', fs=56)),
   ('halal', 3.0, None, 'top', dict(title='Sijil <span class="g">Halal JAKIM</span>', sub='Hydra Fresh Tinted Moisturiser tersenarai.')),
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
 'video11': ('Demo, Produk & Sijil Halal', 420, [
   ('hook', 1.8, ('N', 1.0, 1.8), 'top', dict(_y=240, kick='POV: MAK-MAK SIBUK', title='Tak sempat <span class="g">bersiap</span> pagi-pagi?', sub='Anak dah tunggu dalam kereta.', fs=60)),
   ('step', 2.0, ('N', 2.8, 2.0), 'top', dict(_y=240, n=1, lab='CALIT &amp; RATAKAN', title='Cepat &amp; ringkas', sub='Calit, ratakan, terus gerak.', fs=60)),
   ('prod', 2.4, ('A', 4.7, 2.4), 'top', dict()),
   ('text', 2.2, ('O', 2.2, 2.2), 'top', dict(_y=240, title='Sekali <span class="g">sapu</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=60)),
   ('halal', 3.0, None, 'top', dict(title='Sijil <span class="g">Halal JAKIM</span>', sub='Hydra Fresh Tinted Moisturiser tersenarai.')),
   ('cta', 2.8, ('O', 6.4, 2.8), 'top', dict(cta(11, 'Halal, lembap', '&amp; SPF50+ PA++++.'), _zoom=(1.25, 1.45, '50% 72%'))),
 ]),
 'video12': ('Kulit Kering Tegang', 420, [
   ('hook', 2.4, ('P', 2.7, 2.4), 'top', dict(_y=240, _dzo='50% 50%', _dsc=(1.0, 1.04), kick='KULIT KERING?', title='Muka rasa <span class="g">tegang</span> pagi-pagi?', sub='Ramai mak-mak alami.', fs=60)),
   ('step', 2.2, ('P', 5.2, 2.2), 'top', dict(_y=240, _dzo='50% 50%', _dsc=(1.0, 1.04), n=1, lab='CALIT &amp; RATAKAN', title='Lembap &amp; ringan', sub='Tekstur mudah diratakan.', fs=60)),
   ('prod', 2.2, ('Q', 0.2, 2.2), 'top', dict(_y=250, _zoom=(1.0, 1.12, '50% 40%'))),
   ('text', 2.0, ('Q', 3.0, 2.0), 'low', dict(_zoom=(1.2, 1.38, '50% 30%'), title='Lembap sambil <span class="g">dilindungi</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=54)),
   ('cert', 3.4, None, 'top', dict(img='spf.jpg', org='5% 95%', sc=1.4, title='Lindungan <span class="g">SPF diuji</span>', sub='Laporan ujian SPF di makmal.')),
   ('cta', 2.8, ('Q', 7.0, 2.8), 'top', dict(cta(12, 'Kulit kering?', 'Mula dengan lembap.'), _zoom=(1.15, 1.3, '50% 80%'))),
 ]),
 'video13': ('Kulit Kering Make Up Bertompok', 420, [
   ('hook', 2.4, ('B', 0.3, 2.4), 'top', dict(_y=230, _dzo='50% 0%', kick='MAK-MAK', title='Make up selalu <span class="g">bertompok?</span>', sub='Mungkin kulit tengah kering.', fs=54)),
   ('step', 2.2, ('B', 2.7, 2.2), 'top', dict(_y=230, _dzo='50% 0%', n=1, lab='LEMBAPKAN DULU', title='Sapu nipis', sub='Ratakan di seluruh muka.', fs=56)),
   ('prod', 2.2, ('I', 0.3, 1.8), 'top', dict(_y=250, _zoom=(1.35, 1.45, '12% 62%'))),
   ('text', 2.0, ('I', 6.3, 1.8), 'top', dict(_y=240, _zoom=(1.45, 1.55, '15% 64%'), title='Satu balang, <span class="g">3 fungsi</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=54)),
   ('cert', 3.4, None, 'top', dict(img='uthm_news.jpg', off=0.2, org='0% 82%', sc=1.3, title='Dikaji bersama <span class="g">UTHM</span>', sub='Kerjasama kajian produk CHARMS.')),
   ('cta', 2.8, ('I', 2.2, 2.2), 'top', dict(cta(13, 'Lembap, tint', '&amp; SPF50+ PA++++.'), _zoom=(1.5, 1.6, '5% 58%'))),
 ]),
 'video14': ('Kulit Kering Tak Sempat Skincare', 420, [
   ('hook', 2.4, ('O', 0.0, 2.4), 'top', dict(_y=250, _zoom=(1.0, 1.15, '50% 60%'), kick='POV: KULIT KERING', title='Tak sempat <span class="g">skincare</span> berlapis?', sub='Satu langkah je pagi ni.', fs=52)),
   ('prod', 2.2, ('E', 1.8, 2.2), 'top', dict(_y=240, _dzo='40% 0%', _dsc=(1.6, 1.75))),
   ('step', 2.2, ('E', 4.2, 2.2), 'top', dict(_y=240, _dzo='25% 0%', _dsc=(1.7, 1.8), n=1, lab='CALIT &amp; RATAKAN', title='Siap, terus gerak', sub='Lembap, lindung &amp; tint.', fs=50)),
   ('text', 2.0, ('R', 2.6, 2.0), 'top', dict(_y=240, _zoom=(1.0, 1.08, '50% 60%'), title='Sekali <span class="g">sapu</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=60)),
   ('halal', 3.4, None, 'top', dict(title='Pilihan <span class="g">halal</span>', sub='Untuk mak-mak. Disahkan Halal JAKIM.')),
   ('cta', 2.8, ('O', 6.4, 2.8), 'top', dict(cta(14, 'Ringkas untuk', 'mak-mak sibuk.'), _zoom=(1.3, 1.5, '50% 70%'))),
 ]),
 'video15': ('Jeragat Tak Yakin', 420, [
   ('hook', 2.4, ('D', 0.3, 2.4), 'top', dict(_y=230, _dzo='0% 0%', kick='ADA JERAGAT?', title='Rasa <span class="g">tak yakin</span> tanpa make up?', sub='Cuba rutin pagi ringkas ni.', fs=52)),
   ('step', 2.2, ('D', 2.7, 2.2), 'top', dict(_y=230, _dzo='0% 0%', n=1, lab='CALIT &amp; RATAKAN', title='Tint yang ringan', sub='Tona kulit nampak lebih sekata.', fs=54)),
   ('prod', 2.2, ('A', 0.0, 2.2), 'top', dict(_y=250, _zoom=(1.0, 1.12, '50% 55%'))),
   ('text', 2.0, ('A', 2.3, 2.0), 'top', dict(_zoom=(1.3, 1.45, '45% 55%'), _y=240, title='Tint + <span class="g">SPF50+</span>', sub='', icons=[(TINT, 'Tint'), (SUN, 'Lindung'), (DROP, 'Lembap')], fs=60)),
   ('cert', 3.4, None, 'top', dict(img='rise_cert.jpg', off=0.04, org='50% 50%', sc=1.4, title='Tona kulit: <span class="g">menang anugerah</span>', sub='RISE 2023, projek CHARMS untuk tona kulit.')),
   ('cta', 2.8, ('A', 4.4, 2.8), 'top', dict(cta(15, 'Nampak sekata,', 'tetap ringan.'), _zoom=(1.05, 1.18, '30% 75%'))),
 ]),
 'video16': ('Jeragat dan Panas Matahari', 420, [
   ('hook', 2.4, ('S', 3.85, 1.0), 'top', dict(_y=230, _zoom=(1.0, 1.04, '50% 40%'), kick='JERAGAT &amp; PANAS', title='Selalu kena <span class="g">panas</span> matahari?', sub='Hantar anak, pasar, jemur kain.', fs=52)),
   ('step', 2.2, ('S', 8.0, 2.2), 'top', dict(_y=230, _zoom=(1.0, 1.04, '50% 40%'), n=1, lab='LINDUNG SETIAP PAGI', title='SPF50+ PA++++', sub='Bantu lindungi daripada UVA &amp; UVB.', fs=50)),
   ('prod', 2.2, ('H', 0.3, 1.65), 'top', dict(_y=250, _zoom=(1.0, 1.15, '50% 30%'))),
   ('text', 2.0, ('H', 2.0, 1.5), 'top', dict(_y=240, _zoom=(1.3, 1.45, '40% 55%'), title='Sekali <span class="g">sapu</span>', sub='', icons=[(SUN, 'Lindung'), (DROP, 'Lembap'), (TINT, 'Tint')], fs=60)),
   ('cert', 3.4, None, 'top', dict(img='spf.jpg', org='5% 66%', sc=1.4, title='Diuji sekat <span class="g">UVA &amp; UVB</span>', sub='Laporan ujian SPF di makmal.')),
   ('cta', 2.8, ('H', 3.55, 1.95), 'top', dict(cta(16, 'Lindung setiap pagi,', 'walau sibuk.'), _zoom=(1.15, 1.3, '45% 70%'))),
 ]),
 'video17': ('Jeragat Tanpa Make Up Tebal', 420, [
   ('hook', 2.2, ('N', 4.8, 2.2), 'top', dict(_y=240, _dzo='15% 55%', _dsc=(1.55, 1.7), kick='POV: MAK-MAK', title='Nak nampak <span class="g">sekata</span> tanpa make up tebal?', sub='Untuk yang ada jeragat.', fs=54)),
   ('step', 1.8, ('N', 7.0, 1.8), 'top', dict(_y=240, _dzo='12% 35%', n=1, lab='SAPU NIPIS', title='Ratakan perlahan', sub='Tint ringan, tak berat.', fs=56)),
   ('prod', 2.2, ('I', 4.5, 1.6), 'top', dict(_y=250, _zoom=(1.35, 1.45, '12% 62%'))),
   ('text', 2.0, ('I', 8.2, 1.9), 'top', dict(_y=240, _zoom=(1.45, 1.55, '15% 64%'), title='Lembap, lindung <span class="g">&amp; tint</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=46)),
   ('cert', 3.4, None, 'top', dict(img='journal.jpg', off=0.15, org='0% 62%', sc=1.3, title='Tona sekata, <span class="g">ada kajian</span>', sub='Jurnal saintifik tentang CHARMS & tona kulit, 2025.')),
   ('cta', 3.4, ('I', 10.2, 3.0), 'top', dict(cta(17, 'Ringan &amp; sekata,', 'setiap hari.'), _zoom=(1.45, 1.55, '5% 60%'))),
 ]),
}

def check_overlaps():
    used = []
    for vid, (_, _, scenes) in VIDEOS.items():
        for sc in scenes:
            if sc[2]:
                c, s, d = sc[2][:3]; used.append((vid, c, s, s + d))
                for cut in CUTS.get(c, []):
                    assert not (s < cut < s + d), f'{vid} {c} {s}+{d} spans cut {cut}'
    used.sort()
    for a, b in zip(used, used[1:]):
        if a[:2] == b[:2]: assert b[2] >= a[3] - 1e-6, f'overlap {a} {b}'
    prod = sorted((sc[2][0], sc[2][1], sc[2][1] + sc[2][2], v) for v in ['video12', 'video13', 'video14', 'video15', 'video16', 'video17'] if v in VIDEOS
                  for sc in VIDEOS[v][2] if sc[2] and sc[2][0] in 'AOQGHIR')
    for a, b in zip(prod, prod[1:]):
        if a[0] == b[0]: assert b[1] >= a[2] - 1e-6, f'product footage repeats across videos: {a} {b}'
    print('footage: no repeats within a video, no cuts spanned;', len(used), 'segments')

def make_seg(dst, clip, ss, sd, out, mode=None):
    speed = sd / out
    vf = [CROP[clip]] if clip in CROP else []
    if speed < 0.97:
        vf += [f'setpts=PTS/{speed:.4f}', 'minterpolate=fps=30:mi_mode=blend']
    if clip in FLIP: vf.append('hflip')
    if clip in ('D', 'P', 'S'):  # D is a tight close-up: show it smaller over a soft blurred fill so the face isn't too near (user request)
        vf += ['split[a][b]', '[a]scale=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg]', f"[b]scale={1080 if clip == 'S' else 860}:-2:flags=lanczos" + ',unsharp=5:5:0.5,format=yuva420p,geq=lum=lum(X\\,Y):cb=cb(X\\,Y):cr=cr(X\\,Y):a=255*min(1\\,min(min(X\\,W-X)\\,min(Y\\,H-Y))/90)[fg]',
               f"[bg][fg]overlay=(W-w)/2:(H-h)/2+{ {'P': 120, 'S': 190}.get(clip, 40)}"]
    else:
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
    clips, hosts, sfx, log, zoom = [], [], [], [], []
    t = 0.0
    for i, (kind, dur, seg, pos, args) in enumerate(scenes, 1):
        sid = f'{kind}{i}'
        if seg:
            fp = f'{d}/assets/footage/s{i}.mp4'
            if not (keep_footage and os.path.exists(fp)): make_seg(fp, *seg[:3], dur, *(seg[3:] or [None]))
            if seg[0] in FLIP and pos == 'top' and kind != 'cta':
                log.append(f'  s{i} {seg[:3]} faces(top,bottom)={face_top(fp)} panel y={Y}')
            if vid in CLEAN:
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 68%;z-index:1"></video>')
                if seg[0] in 'ENPBD' and vid != 'video11':  # demo: closer framing, gentle push-in, origin keeps the face clear of the text
                    zo = args.get('_dzo') or {'N': '32% 35%', 'P': '50% 78%', 'E': '50% 82%', 'B': '50% 95%', 'D': '50% 95%'}[seg[0]]
                    zoom.append(f'tl.fromTo("#v{i}",{{scale:{args.get('_dsc',(1.0,1.06) if seg[0] in 'BD' else (1.15,1.25))[0]},transformOrigin:"{zo}"}},{{scale:{args.get('_dsc',(1.0,1.06) if seg[0] in 'BD' else (1.15,1.25))[1]},duration:{dur},ease:"none"}},{t:.2f});')
                if seg[0] not in 'ENPBD':  # product footage: slow push-in
                    z0, z1, zo = args.get('_zoom', (1.0, 1.22, '50% 68%'))
                    zoom.append(f'tl.fromTo("#v{i}",{{scale:{z0},transformOrigin:"{zo}"}},{{scale:{z1},duration:{dur},ease:"none"}},{t:.2f});')
            elif kind == 'cta':
                clips.append(f'<div id="ctabg" class="clip" data-start="{t:.2f}" data-duration="{dur}" data-track-index="6" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 40%,#8A6430 0%,#5A3C18 40%,#2A1A0C 100%);z-index:1"></div>')
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:230px;top:{CTA_Y + 380}px;width:620px;height:1102px;object-fit:cover;border-radius:30px;border:4px solid #E8C27A;box-shadow:0 24px 60px rgba(0,0,0,.5);z-index:2"></video>')
            else:
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
        for img, _ in args.get('cards', []): shutil.copy(f'{SH}/img/{img}', f'{d}/assets/img/')
        if kind == 'halal': shutil.copy(f'{SH}/img/halal_full.jpg', f'{d}/assets/img/')
        if kind == 'dna': shutil.copy(f'{SH}/img/jhpr.jpg', f'{d}/assets/img/')
        if kind == 'cert': shutil.copy(f'{SH}/img/{args["img"]}', f'{d}/assets/img/')
        if vid in CLEAN and kind == 'halal': args = dict(args, clean=True)
        args = dict(args); y_ = args.pop('_y', Y); args.pop('_zoom', None); args.pop('_dzo', None); args.pop('_dsc', None)  # optional per-scene panel top
        html, tw, fx = T[kind](sid, pos, y_, **args)
        if vid in CLEAN and seg: html = f'<div class="scrim {"bot" if pos in ("bot", "low") else "top"}"></div>' + html
        open(f'{d}/compositions/{sid}.html', 'w').write(f'''<template>
<style>
{CSS}
{CLEAN_CSS if vid in CLEAN else ''}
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
        if not any(rt < 0.5 for _, rt, _ in fx): fx = [('ting', 0.1, 0.4)] + fx  # every text reveal gets a 'ting'
        sfx += [(n, round(t + rt, 2), v) for n, rt, v in fx]
        t += dur
    total = round(t, 2)
    sfx = [x for x in sfx if not x[0].startswith('whoosh')]  # no whoosh ('zass') SFX, per user request
    DUR = {'ting': 0.35, 'click-soft': 0.36, 'pop': 0.72, 'whoosh-short': 0.57, 'whoosh': 0.57}
    lanes = {2: -1, 3: -1, 4: -1, 5: -1, 7: -1, 8: -1, 9: -1}; auds = []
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
{chr(10).join(zoom)}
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
