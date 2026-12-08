"""CHARMS 'Kaca emas' style + scene templates (copied from hydra10/gen_all.py, Hydra Fresh project)."""

import os, sys, shutil, subprocess, json
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = f'{ROOT}/_shared'
FT = ''
CLIPS = {f.split('_')[0]: f for f in os.listdir(FT)} if os.path.isdir(FT) else {}
FLIP = {'B', 'D', 'E'}                     # front-camera selfies: jar label is mirrored
CROP = {'D': 'crop=316:562:43:39'}         # D has a black bar on the left
# Jar size per clip (one size per video, except video8 which shows all 3):
#   squat jar, white liner (same jars/session): A, C, F, E   tall frosted jar: G, H 0-11.2, I   talent jar: B, D
#   small 5g (clear glass): H 11.2-15, L, M     J: lineup of all 3 sizes
CUTS = {'B': [12.86], 'D': [5.48, 8.49, 9.06], 'E': [8.58], 'H': [5.58, 11.2], 'I': [6.2], 'L': [8.7], 'M': [17.43]}

# ---------- style: "Kaca emas" (warm gold glass) ----------
CSS = """@font-face{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf');font-weight:400 900}
@font-face{font-family:'PF';src:url('assets/fonts/Playfair.ttf');font-weight:400 900}
@font-face{font-family:'PFI';src:url('assets/fonts/PlayfairDisplay-Italic.ttf');font-style:italic;font-weight:400 900}
@font-face{font-family:'InterV';src:url('assets/fonts/Inter.ttf');font-weight:100 900}
#root{position:absolute;inset:0;font-family:'InterV',sans-serif;color:#fff;font-variant-numeric:lining-nums}
.h,.g,.ln2{font-variant-numeric:lining-nums}
.p{position:absolute;left:120px;width:768px;text-align:center;color:#fff;padding:30px 36px 34px;border-radius:40px;
 background:linear-gradient(160deg,rgba(74,48,20,.50),rgba(36,22,8,.40));backdrop-filter:blur(22px) saturate(1.25);-webkit-backdrop-filter:blur(22px) saturate(1.25);
 border:2px solid rgba(255,236,190,.55);box-shadow:0 24px 60px rgba(0,0,0,.32),inset 0 1px 0 rgba(255,255,255,.35)}
.k{display:inline-block;font-weight:800;font-size:28px;letter-spacing:.22em;padding:8px 22px 8px 26px;border-radius:30px;background:rgba(42,26,12,.6);border:1.5px solid rgba(240,205,130,.7);color:#FFE9B8;margin-bottom:14px}
.h{font-family:'PF',serif;font-weight:700;line-height:1.06;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.35)}
.g{font-family:'PFI',serif;font-style:italic;font-weight:700;background:linear-gradient(180deg,#FFF1C4 0%,#F0CC75 50%,#D9A441 100%);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 3px 8px rgba(0,0,0,.35))}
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
.ln2{font-family:'PFI',serif;font-style:italic;font-weight:600;font-size:34px;color:#FFF1D0;margin-top:14px}
.ing{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
.ing div{display:flex;align-items:center;gap:12px;background:rgba(255,250,240,.95);color:#2A1A0C;border-radius:18px;padding:12px 16px;font-weight:800;font-size:29px;text-align:left}
.ing svg{width:52px;height:52px;flex:none}
.studio{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#8A6430 0%,#5A3C18 38%,#2A1A0C 100%)}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,220,140,.45) 0%,rgba(255,220,140,0) 70%)}
.ring{position:absolute;border:3px solid rgba(240,205,130,.45);border-radius:50%}"""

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
    if pos == 'bot':  # bottom edge at y=1208, narrower right edge below y 840
        return 'top:auto;bottom:712px;width:660px;padding:24px 28px 28px'
    return f'top:{y}px'

def K(sid, text): return f'<div id="{sid}-k" class="k">{text}</div><br>'

# ---------- scene templates: (sid, pos, y, **args) -> (html, tweens, sfx[(name, t, vol)]) ----------
def T_hook(sid, pos, y, title, sub, fs=72, kick='CHARMS HYDRA FRESH'):
    fs = int(fs * 1.15)  # Playfair is narrower than Cinzel: same spec sizes read bigger
    h = (f'<div id="{sid}-p" class="p" style="{pstyle(pos, y)}">{K(sid, kick)}<div id="{sid}-h" class="h" style="font-size:{fs}px">{title}</div>'
         f'<div id="{sid}-s" class="s" style="font-size:34px">{sub}</div></div>')
    return h, reveal(sid), [('sparkle', 0.1, 0.4)]

def T_text(sid, pos, y, title, sub, icons=(), fs=56, kick=None):
    fs = int(fs * 1.15)  # Playfair is narrower than Cinzel: same spec sizes read bigger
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
    fs = int(fs * 1.15)  # Playfair is narrower than Cinzel: same spec sizes read bigger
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
    return h, tw, [('sparkle', 0.12, 0.4), ('pop', 0.45, 0.4)]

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
    return h, tw, [('pop', 0.32, 0.5), ('sparkle', 1.4, 0.35)]

T = dict(hook=T_hook, text=T_text, step=T_step, prod=T_prod, bukti=T_bukti, ingr=T_ingr, cta=T_cta)

