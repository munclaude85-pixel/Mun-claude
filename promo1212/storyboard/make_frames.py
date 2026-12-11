"""Storyboard frames for CHARMS Promotion 12.12 (3 videos).
Reuses the 'Kaca emas' style + scene templates from hydra10/gen_all.py (previous session).
Writes frames.html (one 1080x1920 frame per scene, final state of each animation)."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = '/tmp/claude-0/s/642442062798/scratchpad/prev/hydra10/gen_all.py'
src = open(GEN).read().split('# ---------- specs')[0]
src = src.replace('import cv2\n', '').replace("ROOT = '/home/user/Mun-claude/hydra10'", f"ROOT = '{HERE}/..'")
g = {}
exec(src, g)
g['SH'] = f'{HERE}/../_shared'
CSS, T, STUDIO = g['CSS'], g['T'], g['STUDIO']
DROP, SUN, TINT, LEAF, CAPS, BAG = (g[k] for k in ('DROP', 'SUN', 'TINT', 'LEAF', 'CAPS', 'BAG'))
GIFT = '<svg viewBox="0 0 64 64"><rect x="10" y="26" width="44" height="30" rx="3" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><rect x="6" y="18" width="52" height="10" rx="3" fill="#F6DC93" stroke="#B8862B" stroke-width="3"/><path d="M32 18v38" stroke="#B8862B" stroke-width="4"/><path d="M32 18c-6-10-18-10-16-2 1 4 10 3 16 2zM32 18c6-10 18-10 16-2-1 4-10 3-16 2z" fill="#F6DC93" stroke="#B8862B" stroke-width="3"/></svg>'
MOON = '<svg viewBox="0 0 64 64"><path d="M40 8a24 24 0 1 0 16 38A20 20 0 0 1 40 8z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><circle cx="48" cy="16" r="2.5" fill="#B8862B"/></svg>'
SHIELD = '<svg viewBox="0 0 64 64"><path d="M32 6l20 8v16c0 14-9 23-20 28C21 53 12 44 12 30V14z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><path d="M23 32l7 7 12-14" fill="none" stroke="#2A1A0C" stroke-width="4" stroke-linecap="round"/></svg>'
PEP = '<svg viewBox="0 0 64 64"><g stroke="#B8862B" stroke-width="3"><path d="M14 44L28 22L44 36L54 16" fill="none"/></g><g fill="#E8C27A" stroke="#B8862B" stroke-width="3"><circle cx="14" cy="44" r="7"/><circle cx="28" cy="22" r="7"/><circle cx="44" cy="36" r="7"/><circle cx="54" cy="16" r="5"/></g></svg>'
UVA = f'{SUN}'

def T_prod2(sid, pos, y, name, line, chips, kick='CHARMS'):
    """Product name card (same look as hydra10 T_prod, any product)."""
    a, b = name
    ch = ''.join(f'<span class="chip">{c}</span>' for c in chips)
    return (f'<div class="p" style="top:{y}px">{g["K"](sid, kick)}'
            f'<div class="h" style="font-size:74px">{a} <span class="g">{b}</span></div>'
            f'<div class="s" style="margin-top:8px;font-size:31px">{line}</div><div class="chips">{ch}</div></div>')

def T_offer(sid, y, title, sub, img=None, tag=None):
    """Studio offer scene: glass panel + wide product image card (promo poster)."""
    h = STUDIO + f'<div class="p" style="top:{y}px"><div class="k">PROMOSI 12.12</div><br><div class="h" style="font-size:64px">{title}</div><div class="s">{sub}</div></div>'
    if img:
        h += (f'<div class="card" style="left:100px;top:{y + 400}px;width:820px;transform:rotate(-2deg)"><img src="img/{img}"></div>'
              f'<div class="tag" style="left:50%;top:{y + 740}px;transform:translateX(-50%);font-size:34px;padding:14px 34px">{tag}</div>')
    return h

def T_offerpanel(sid, y, title, sub):
    """Offer badge over footage."""
    return (f'<div class="p" style="top:{y}px"><div class="k">PROMOSI 12.12</div><br>'
            f'<div style="display:flex;align-items:center;justify-content:center;gap:22px"><div style="width:96px;height:96px">{GIFT}</div>'
            f'<div class="h" style="font-size:70px;text-align:left">{title}</div></div><div class="s">{sub}</div></div>')

def scene(kind, sid, y, **a):
    if kind == 'prod2': return T_prod2(sid, 'top', y, **a)
    if kind == 'offer': return T_offer(sid, y, **a)
    if kind == 'offerpanel': return T_offerpanel(sid, y, **a)
    if kind == 'ingr':  # ingredient grid + night-skincare illustration (no certificates in promo videos)
        h = T['ingr'](sid, 'top', y, **a)[0]
        return h + f'<div style="position:absolute;left:190px;top:800px;width:700px;height:520px">{NIGHT_ART}</div>'
    if kind == 'uv':  # UV-protection illustration: sun rays stopped by a shield above the skin
        return (STUDIO + f'<div class="p" style="top:{y}px"><div class="h" style="font-size:66px">{a["title"]}</div><div class="s">{a["sub"]}</div></div>'
                f'<div style="position:absolute;left:140px;top:{y + 330}px;width:800px;height:640px">{UV_ART}</div>')
    return T[kind](sid, 'top', y, **a)[0]

def cta(l1, l2, btn, line): return dict(l1=l1, l2=l2, btn=btn, line=line)

# (bg image or None, kind, args)
V = {
 1: [
  ('v1f1', 'hook', dict(title='Beli 2, <span class="g">percuma 1!</span>', sub='Beli 2 Hydra Fresh 30g, <b>percuma 5g</b>.', fs=66, kick='PROMOSI 12.12')),
  ('v1f2', 'prod2', dict(name=('Hydra', 'Fresh'), line='Tinted Moisturiser · <b>SPF50+ PA++++</b>', chips=('Lembap', 'Lindung', 'Tint'))),
  ('v1f3', 'text', dict(title='1 balang, <span class="g">3 fungsi</span>', sub='', icons=[(DROP, 'Lembap'), (SUN, 'SPF50+'), (TINT, 'Tint')], fs=56)),
  (None, 'offer', dict(title='Beli 2 × 30g, <span class="g">percuma 5g</span>', sub='Hydra Fresh Tinted Moisturiser', img='promo_poster.jpg', tag='Beli 2 (30g) · Percuma 1 (5g)')),
  ('v1f5', 'cta', cta('Jom masuk LIVE Cik Mun', 'atau tengok bakul kuning.', 'Tekan bakul kuning sekarang', 'Promosi 12.12 · harga penjimatan.')),
 ],
 2: [
  ('v2f1', 'hook', dict(title='Promo 12.12 <span class="g">dah berlangsung!</span>', sub='Hydra Fresh dengan harga penjimatan.', fs=58, kick='PROMOSI 12.12')),
  ('v2f2', 'prod2', dict(name=('Hydra', 'Fresh'), line='Tinted Moisturiser · <b>SPF50+ PA++++</b>', chips=('Lembap', 'Lindung', 'Tint'))),
  (None, 'uv', dict(title='SPF50+ <span class="g">PA++++</span>', sub='Bantu lindungi kulit daripada UVA &amp; UVB.')),
  ('v2f4', 'text', dict(title='Tona kulit <span class="g">nampak sekata</span>', sub='Dengan warna tint semula jadi.', fs=58)),
  ('v2f5', 'offerpanel', dict(title='Beli 2,<br><span class="g">percuma 1</span>', sub='Beli 2 × 30g · Percuma 1 × 5g')),
  ('v2f6', 'cta', cta('Beli 2 Hydra Fresh,', 'percuma 1.', 'Tekan bakul kuning sekarang', 'Sementara stok masih ada.')),
 ],
 3: [
  ('v3f1', 'hook', dict(title='Diskaun 12.12, <span class="g">ada hadiah!</span>', sub='Termasuk Advance Night Spa.', fs=60, kick='PROMOSI 12.12')),
  ('v3f2', 'text', dict(title='Penjagaan <span class="g">waktu malam</span>', sub='', icons=[(MOON, 'Hidrasi malam'), (SHIELD, 'Sokong barrier'), (DROP, 'Kulit selesa')], fs=56)),
  ('v3f4', 'prod2', dict(name=('Advance', 'Night Spa'), line='Penjagaan malam · <b>Tripeptide-56</b>', chips=('Hidrasi', 'Barrier', 'Selesa'))),
  (None, 'offer', dict(title='Beli 2 × 15g, <span class="g">percuma 5g</span>', sub='Advance Night Spa', img='promo_poster_nightspa.jpg', tag='Beli 2 (15g) · Percuma 1 (5g)')),
  ('v3f5', 'cta', cta('Nak harga runtuh?', 'Jom masuk LIVE Cik Mun.', 'Masuk LIVE sekarang', 'Sementara stok masih ada.')),
 ],
}
UV_ART = """<svg viewBox="0 0 800 640" width="800" height="640"><defs>
<radialGradient id="sg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE9A8"/><stop offset="1" stop-color="#F2B441"/></radialGradient>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3CDB0"/><stop offset="1" stop-color="#D9A27E"/></linearGradient>
<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(255,240,200,.55)"/><stop offset="1" stop-color="rgba(240,200,120,.25)"/></linearGradient></defs>
<circle cx="140" cy="120" r="78" fill="url(#sg)"/><g stroke="#F6D27A" stroke-width="8" stroke-linecap="round"><path d="M140 16v-0M140 224v0"/></g>
<g stroke="#FFE08A" stroke-width="7" stroke-linecap="round" fill="none" stroke-dasharray="18 14">
<path d="M210 170 L360 330"/><path d="M190 210 L300 380"/><path d="M240 130 L470 300"/></g>
<g fill="#FFE08A"><path d="M360 330 l-6 -22 l22 6z"/><path d="M300 380 l-10 -20 l22 2z"/><path d="M470 300 l-14 -18 l22 -2z"/></g>
<path d="M110 430 Q400 250 690 430" fill="none" stroke="url(#sh)" stroke-width="36" stroke-linecap="round"/>
<path d="M110 430 Q400 250 690 430" fill="none" stroke="#F0CC75" stroke-width="5" stroke-linecap="round"/>
<g stroke="#FFE08A" stroke-width="6" stroke-linecap="round"><path d="M372 322 l-40 -24"/><path d="M314 372 l-44 -6"/><path d="M482 294 l-30 -34"/></g>
<rect x="60" y="470" width="680" height="120" rx="24" fill="url(#sk)"/>
<path d="M60 512 Q230 494 400 512 T740 512" fill="none" stroke="#C88E6A" stroke-width="4" opacity=".6"/>
<g font-family="InterV,Arial" font-weight="800" font-size="34"><rect x="470" y="96" width="120" height="58" rx="29" fill="#FFF7E8"/><text x="530" y="136" text-anchor="middle" fill="#2A1A0C">UVA</text>
<rect x="610" y="96" width="120" height="58" rx="29" fill="#FFF7E8"/><text x="670" y="136" text-anchor="middle" fill="#2A1A0C">UVB</text>
<text x="400" y="560" text-anchor="middle" fill="#5A3C18" font-size="32">KULIT</text></g></svg>"""
NIGHT_ART = """<svg viewBox="0 0 700 520" width="700" height="520"><defs><radialGradient id="mg" cx="40%" cy="40%" r="60%"><stop offset="0" stop-color="#FFF4D2"/><stop offset="1" stop-color="#E8BE62"/></radialGradient></defs>
<path d="M410 60a170 170 0 1 0 120 290A140 140 0 0 1 410 60z" fill="url(#mg)"/>
<g fill="#FFE9B8"><path d="M560 90l8 22 22 8-22 8-8 22-8-22-22-8 22-8z"/><path d="M150 140l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/><path d="M600 300l5 13 13 5-13 5-5 13-5-13-13-5 13-5z"/></g>
<g fill="rgba(255,236,190,.9)" stroke="#D9A441" stroke-width="3"><path d="M150 330c-22 34-34 52-34 72a34 34 0 0 0 68 0c0-20-12-38-34-72z"/><path d="M560 380c-16 24-24 38-24 52a24 24 0 0 0 48 0c0-14-8-28-24-52z"/></g></svg>"""

Y = {1: 300, 2: 300, 3: 300}
import json
CAPS_J = json.load(open(f'{HERE}/../captions.json'))
# frame -> (source take, moment shown in the storyboard); studio frames show the voice that plays under them
AT = {'v1f1': ('Promo2', 1.0), 'v1f2': ('Promo2', 3.6), 'v1f3': ('Promo2', 5.0), 'v1f4': ('Promo2', 7.0), 'v1f5': ('Promo2', 8.9),
      'v2f1': ('Promo4', 1.0), 'v2f2': ('Promo4', 3.0), 'v2f3': ('Promo4', 4.9), 'v2f4': ('Promo4', 6.6), 'v2f5': ('Promo4', 9.0), 'v2f6': ('Promo4', 11.8),
      'v3f1': ('Promo5', 1.8), 'v3f2': ('Promo5', 3.1), 'v3f3': ('Promo5', 5.6), 'v3f4': ('Promo5', 7.7), 'v3f5': ('Promo5', 8.8)}
LIVE = '<svg viewBox="0 0 64 64"><rect x="4" y="16" width="56" height="32" rx="8" fill="#FE2C55" stroke="#2A1A0C" stroke-width="3"/><text x="32" y="40" font-family="Arial" font-weight="900" font-size="18" text-anchor="middle" fill="#fff">LIVE</text></svg>'
INSET = {'v1f2', 'v3f4'}

# ---------- Video 4 (Promo6 take, 11 Dis): cut to 13.0 s, voice kept (word-level cuts only) ----------
def T_poster(sid, y, kick, title, sub, img, chips, w=700, ct=440):
    """Studio scene: product name panel + catalogue poster card (certificate logos cropped out) + chips."""
    ch = ''.join(f'<span class="chip">{c}</span>' for c in chips)
    return (STUDIO + f'<div class="p" style="top:{y}px"><div class="k">{kick}</div><br><div class="h" style="font-size:62px">{title}</div>'
            f'<div class="s">{sub}</div><div class="chips">{ch}</div></div>'
            f'<div class="card" style="left:{540 - w // 2}px;top:{y + ct}px;width:{w}px;transform:rotate(-2deg)"><img src="img/{img}"></div>')
def T_offer2(sid, y, title):
    """Studio scene: the two separate 12.12 offers, each with its own promo image (as in the owner's Drive examples)."""
    h = STUDIO + f'<div class="p" style="top:{y}px"><div class="k">PROMOSI 12.12</div><br><div class="h" style="font-size:66px">{title}</div></div>'
    for i, (img, tag) in enumerate([('promo_poster.jpg', 'Beli 2 Hydra Fresh 30g, <b>percuma Hydra Fresh 5g</b>'),
                                    ('promo_poster_nightspa.jpg', 'Beli 2 Advance Night Spa 15g, <b>percuma Advance Night Spa 5g</b>')]):
        top = y + 230 + i * 370
        h += (f'<div class="card" style="left:150px;top:{top}px;width:760px;transform:rotate({-1.5 if i == 0 else 1.5}deg)"><img src="img/{img}"></div>'
              f'<div class="tag" style="left:530px;top:{top + 255}px;transform:translateX(-50%);font-size:28px;padding:10px 24px;width:780px;box-sizing:border-box;text-align:center;line-height:1.25;white-space:normal">{tag}</div>')
    return h
def T_offer1(sid, y, title, sub, img, tag, tt=770):
    """Studio scene: one 12.12 offer with its own promo image from the owner's Drive."""
    return (STUDIO + f'<div class="p" style="top:{y}px"><div class="k">PROMOSI 12.12</div><br><div class="h" style="font-size:66px">{title}</div><div class="s">{sub}</div></div>'
            f'<div class="card" style="left:130px;top:{y + 400}px;width:800px;transform:rotate(-2deg)"><img src="img/{img}"></div>'
            f'<div class="tag" style="left:530px;top:{y + tt}px;transform:translateX(-50%);font-size:30px;padding:14px 24px;width:860px;box-sizing:border-box;text-align:center;line-height:1.25;white-space:normal">{tag}</div>')
CSS += """
.jb{position:absolute;width:200px;text-align:center}
.jb .jr{width:200px;height:200px;border-radius:50%;overflow:hidden;border:6px solid #E8C27A;box-shadow:0 14px 34px rgba(0,0,0,.45);box-sizing:border-box;background:#fff}
.jb .jr img{width:100%;height:100%;object-fit:cover;display:block}
.jb .jl{margin-top:10px;font-family:'InterV';font-weight:800;font-size:30px;color:#fff;-webkit-text-stroke:1.5px rgba(42,26,12,.9);paint-order:stroke fill;text-shadow:0 3px 10px rgba(0,0,0,.6);white-space:nowrap;margin-left:-40px;margin-right:-40px}
"""
def JB(label, left, top, img='hydra_badge.jpg'):
    """Small floating jar badge over footage (as in the earlier combo video's 'Tekstur krim' bubble)."""
    return f'<div class="jb" style="left:{left}px;top:{top}px"><div class="jr"><img src="img/{img}"></div><div class="jl">{label}</div></div>'
_scene0 = scene
def scene(kind, sid, y, **a):
    y = a.pop('_y', y)   # per-scene panel height (V4 CTA sits above the face)
    jb = a.pop('_jb', None)
    if jb: return _scene1(kind, sid, y, **a) + JB(*jb)
    return _scene1(kind, sid, y, **a)
def _scene1(kind, sid, y, **a):
    if kind == 'poster': return T_poster(sid, y, **a)
    if kind == 'offer2': return T_offer2(sid, y, **a)
    if kind == 'ctamini':  # compact CTA (one line + button) that fits above the face
        ln = f'<div class="ln2" style="margin-top:12px">{a["line"]}</div>' if a.get('line') else ''
        return (f'<div class="p" style="top:{y}px;padding:22px 30px 26px"><div class="h" style="font-size:52px">{a["title"]}</div>'
                f'<div class="pill">{BAG}{a["btn"]}</div>{ln}</div>')
    if kind == 'hookmini':  # compact hook (kicker + one line) above the face
        return (f'<div class="p" style="top:{y}px;padding:22px 30px 26px"><div class="k">{a["kick"]}</div><br>'
                f'<div class="h" style="font-size:{a.get("fs", 66)}px">{a["title"]}</div></div>')
    if kind == 'offer1': return T_offer1(sid, y, **a)
    return _scene0(kind, sid, y, **a)
V[4] = [
  ('v4f1', 'hook', dict(title='Promo 12.12 <span class="g">dah bermula!</span>', sub='Ada hadiah, sementara stok masih ada.', fs=60, kick='CHARMS')),
  (None, 'poster', dict(kick='PAGI · SPF50+', title='Hydra Fresh <span class="g">Tinted Moisturiser</span>', sub='Lembap, lindung &amp; tint dalam satu langkah.', img='poster_hydra_ingr.jpg', chips=('Lembap', 'SPF50+', 'Tint'))),
  (None, 'poster', dict(kick='KRIM MALAM', title='Advance <span class="g">Night Spa</span>', sub='Dengan Niacinamide &amp; Tripeptide-56.', img='poster_nightspa_glow.jpg', chips=('Niacinamide', 'Tripeptide-56'))),
  (None, 'offer2', dict(title='Beli 2, <span class="g">percuma 1</span>')),
  ('v4f5', 'ctamini', dict(title='Jom masuk <span class="g">LIVE Cik Mun!</span>', btn='Masuk LIVE sekarang', _y=158)),
]
Y[4] = 300
WIDE = {'v4f5'}   # whole frame scaled to 80% so the boxes in her hand stay inside the safe zone
CAPS_J['V4'] = json.load(open(f'{HERE}/../captions_v4.json'))
AT.update({'v4f1': ('V4', 1.0), 'v4f2': ('V4', 4.2), 'v4f3': ('V4', 6.5), 'v4f4': ('V4', 8.6), 'v4f5': ('V4', 11.5)})
# ---------- Video 5 (Promo7 take, 11 Dis, tudung krim dalam kereta): pauses cut to 12.17 s, voice kept ----------
V[5] = [
  ('v5f1', 'hookmini', dict(kick='PROMO 12.12', title='Beli 2, <span class="g">lagi jimat!</span>', _y=158, _jb=('Hydra Fresh', 720, 820))),
  (None, 'poster', dict(kick='SPF50+ PA++++', title='Hydra Fresh <span class="g">Tinted Moisturiser</span>', sub='Lembap, lindung &amp; tint dalam satu langkah.', img='hydra_new.jpg', chips=('Aloe Vera', 'Olive Oil', 'Vitamin E'), w=470)),
  (None, 'offer1', dict(title='Beli 2, <span class="g">percuma 1!</span>', sub='Sementara stok masih ada.', img='promo_poster.jpg', tag='Beli 2 Hydra Fresh 30g, <b>percuma Hydra Fresh 5g</b>')),
  ('v5f4', 'ctamini', dict(title='Jom masuk <span class="g">LIVE Cik Mun!</span>', btn='Masuk LIVE sekarang', line='atau tekan bakul kuning', _y=158, _jb=('Tekstur tint', 720, 820))),
]
Y[5] = 300
WIDE.add('v5f4')
CAPS_J['V5'] = json.load(open(f'{HERE}/../captions_v5.json'))
AT.update({'v5f1': ('V5', 2.0), 'v5f2': ('V5', 3.2), 'v5f3': ('V5', 4.5), 'v5f4': ('V5', 9.0)})
# ---------- Videos 6-9 (Intelligence Serum folder, 11 Dis): b-roll only (no voice), ~12 s each ----------
# footage: IS_c (dulang + jari pada serum), IS_b (pam serum, dulang), IS_w (makro titisan, label bakar dipotong)
OFF = 'Beli 2 Intelligence Serum 15ml, <b>percuma Advance Night Spa 5g</b>'
STOK = 'Sementara stok masih ada'
ISB = lambda x, y: ('Intelligence Serum', x, y, 'is_badge.jpg')
# one source clip per video (owner: never mix clips between videos); studio scenes use product photos only
OFFER = lambda: (None, 'offer1', dict(title='Beli 2, <span class="g">percuma 1!</span>', sub=STOK + '.', img='is_offer.jpg', tag=OFF, tt=760))
CTA = lambda y, jb=None: dict(title='Cuba tengok <span class="g">bakul kuning</span> sekarang', btn='Checkout sekarang', line=STOK, _y=y, **({'_jb': jb} if jb else {}))
V[6] = [   # klip c: dulang, jari sentuh serum
  ('v6f1', 'hook', dict(title='Beli 2, <span class="g">percuma 1!</span>', sub=OFF + '. ' + STOK + '.', fs=66, kick='PROMO 12.12', _y=158, _jb=ISB(150, 1270))),
  (None, 'poster', dict(kick='MANFAAT INTELLIGENCE SERUM', title='Kulit nampak <span class="g">cerah &amp; licin</span>', sub='Bantu tingkatkan seri kulit, hidrasi mendalam &amp; kulit nampak lebih sihat.', img='is_dull.jpg', chips=('Seri kulit', 'Hidrasi mendalam', 'Nampak sihat'), w=700, ct=520)),
  OFFER(),
  ('v6f4', 'ctamini', CTA(158, ISB(150, 1270))),
]
V[7] = [   # klip b: pam serum | cerita MANFAAT: soalan -> bahan aktif -> tawaran -> CTA
  ('v7f1', 'text', dict(kick='SERUM VITAMIN C', title='Nak kulit nampak lebih <span class="g">cerah &amp; sekata?</span>', sub=None, fs=52, _y=1080)),
  ('v7f2', 'text', dict(kick='MANFAAT', title='3 bahan, <span class="g">3 manfaat</span>', sub=None, icons=((DROP, 'Vitamin C: bantu kulit nampak cerah'), (LEAF, 'Niacinamide: bantu kawal minyak'), (SHIELD, 'Postbiotic: bantu kuatkan lapisan pelindung kulit')), fs=54, _y=980)),
  OFFER(),
  ('v7f4', 'ctamini', CTA(1110, ISB(150, 830))),
]
V[8] = [   # klip w: makro titisan | cerita BAHAN AKTIF: makro -> poster produk -> hadiah -> CTA
  ('v8f1', 'hook', dict(kick='PROMO 12.12', title='Beli 2 serum, <span class="g">percuma 1 unit Advance Night Spa 5g</span>', sub='Sementara stok masih ada.', fs=54, _y=180)),
  (None, 'poster', dict(kick='MANFAAT', title='3 bahan untuk <span class="g">kulit berseri</span>', sub='Vitamin C, Niacinamide &amp; Postbiotic.', img='is_ingr3.jpg', chips=('Nampak cerah', 'Kawal minyak', 'Kuatkan pelindung kulit'), w=680, ct=560)),
  ('v8f3', 'offerpanel', dict(title='Beli 2, <span class="g">percuma 1!</span>', sub=OFF + '. ' + STOK + '.', _y=180)),
  ('v8f4', 'ctamini', CTA(180)),
]
V[9] = [   # klip a: latar emas | cerita URGENSI: stok -> tawaran -> 3 sebab -> CTA
  ('v9f1', 'hook', dict(kick='PROMO 12.12', title='Sementara <span class="g">stok masih ada!</span>', sub='Beli 2, percuma 1. Jangan tunggu lama.', fs=66, _y=158)),
  OFFER(),
  ('v9f3', 'text', dict(kick='MANFAAT INTELLIGENCE SERUM', title='3 manfaat <span class="g">untuk kulit</span>', sub=None, icons=((DROP, 'Bantu tingkatkan seri kulit'), (LEAF, 'Tekstur kulit nampak lebih licin'), (SHIELD, 'Ringan &amp; cepat meresap')), fs=44, _y=158)),
  ('v9f4', 'ctamini', CTA(158)),
]
for _v in (6, 7, 8, 9):
    Y[_v] = 300; CAPS_J[f'V{_v}'] = []
    AT.update({f'v{_v}f{i}': (f'V{_v}', 1) for i in range(1, 5)})

# ---------- per-video looks (owner: not every video in the same glass box) ----------
LOOK = {6: 'glass', 7: 'bold', 8: 'ribbon', 9: 'cream'}
CSS += """
@font-face{font-family:'MS';src:url('assets/fonts/Montserrat.woff2');font-weight:100 900}
/* BOLD: no box, big heavy type straight on the footage */
.look-bold .p{background:none;backdrop-filter:none;-webkit-backdrop-filter:none;border:none;box-shadow:none;padding:0}
.look-bold .k{background:#2A1A0C;border:none;border-radius:6px;padding:8px 18px 8px 22px;color:#F6D27A;font-size:28px;letter-spacing:.3em}
.look-bold .h{font-size:64px!important}
.look-bold .g{white-space:nowrap}
.look-bold .h{font-family:'MS',sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-.01em;line-height:1.02;-webkit-text-stroke:3px rgba(42,26,12,.95);paint-order:stroke fill;text-shadow:0 6px 20px rgba(0,0,0,.55)}
.look-bold .g{font-family:'MS',sans-serif;font-style:normal;font-weight:900;background:none;color:#F6D27A;-webkit-text-fill-color:#F6D27A;filter:none}
.look-bold .s,.look-bold .ln2{font-weight:700;-webkit-text-stroke:1.5px rgba(42,26,12,.9);paint-order:stroke fill;text-shadow:0 3px 10px rgba(0,0,0,.7)}
.look-bold .ln2{font-family:'MS',sans-serif;font-style:normal;font-size:32px}
.look-bold .studio{background:radial-gradient(circle at 50% 45%,#6B4A22 0%,#3A260F 45%,#140C04 100%)}
/* RIBBON: gold band with notched ends, dark type, maroon studio like the 12.12 poster */
.look-ribbon .p{background:linear-gradient(180deg,#FFE9A8 0%,#F2C55C 55%,#D9A441 100%);backdrop-filter:none;-webkit-backdrop-filter:none;border:none;border-radius:6px;
 clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%);padding:26px 70px 30px;box-shadow:none;transform:rotate(-2.5deg);color:#2A1A0C}
.look-ribbon .h[style*="70px"]{font-size:60px!important}
.look-ribbon .k{background:#7A1424;border:none;color:#FFE9B8;font-size:26px}
.look-ribbon .h{color:#3A1408;text-shadow:none;font-weight:800}
.look-ribbon .g{background:none;color:#9A1A2C;-webkit-text-fill-color:#9A1A2C;filter:none}
.look-ribbon .s,.look-ribbon .ln2{color:#3A1408;text-shadow:none;font-weight:600}
.look-ribbon .pill{background:linear-gradient(180deg,#B0283A,#7A1424);color:#FFF1D0}
.look-ribbon .pill svg path,.look-ribbon .pill svg rect{stroke:#FFF1D0}
.look-ribbon .chip{background:#7A1424;color:#FFE9B8}
.look-ribbon .studio{background:radial-gradient(circle at 50% 45%,#B0283A 0%,#6E0F1E 42%,#2A040A 100%)}
/* CREAM: CHARMS cover card - cream card, spaced orange kicker, heavy dark-brown Montserrat */
.look-cream .p{background:#FFF6E6;backdrop-filter:none;-webkit-backdrop-filter:none;border:none;border-radius:34px;box-shadow:0 18px 44px rgba(90,50,10,.35);color:#3A2410}
.look-cream .k{background:none;border:none;padding:0;color:#E2701E;font-size:26px;letter-spacing:.34em}
.look-cream .h{font-family:'MS',sans-serif;font-weight:900;color:#3A2410;text-shadow:none;line-height:1.05}
.look-cream .g{font-family:'MS',sans-serif;font-style:normal;font-weight:900;background:none;color:#E2701E;-webkit-text-fill-color:#E2701E;filter:none}
.look-cream .s{color:#5A3A1C;text-shadow:none;font-weight:600}
.look-cream .ln2{font-family:'MS',sans-serif;font-style:normal;font-weight:700;color:#E2701E;font-size:30px}
.look-cream .studio{background:radial-gradient(circle at 50% 40%,#F2CF6A 0%,#D4A42F 50%,#9C7418 100%)}
.look-cream .ring{border-color:rgba(255,246,230,.6)}
"""
ONLY = os.environ.get('ONLY')   # e.g. ONLY=4 renders just video 4

frames = []
for v, scenes in V.items():
    if ONLY and str(v) != ONLY: continue
    for i, (bg, kind, a) in enumerate(scenes, 1):
        fid = f'v{v}f{i}'
        bgh = f'<img class="bg" src="assets/{bg}.jpg">' if bg else ''
        if bg in INSET:  # framed product shot: blurred full frame + inset so the product sits inside the safe zone
            bgh = (f'<img class="bg" src="assets/{bg}.jpg" style="filter:blur(28px) brightness(.7);transform:scale(1.1)">'
                   f'<img class="inset" src="assets/{bg}.jpg">')
        if bg in globals().get('WIDE', ()):
            bgh = (f'<img class="bg" src="assets/{bg}.jpg" style="filter:blur(28px) brightness(.7);transform:scale(1.1)">'
                   f'<img class="wide" src="assets/{bg}.jpg">')
        body = scene(kind, fid, Y[v], **a)
        if 'LIVE sekarang' in body: body = body.replace(BAG, LIVE)
        clip, t = AT[fid]
        cap = next((c['text'] for c in CAPS_J[clip] if c['start'] <= t < c['end']), '')
        cap = re.sub(r'\[(.+?)\]', r'<span class="hl">\1</span>', cap)
        frames.append(f'<div class="f look-{LOOK.get(v, "glass")}" id="{fid}">{bgh}<div id="root">{body}<div class="cap">{cap}</div></div><div class="sz"></div></div>')

css = CSS.replace("url('assets/fonts/", "url('assets/fonts/")
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}
body{{margin:0;background:#222}}
.f{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;margin-bottom:20px;isolation:isolate}}
.f .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.card img{{width:100%}}
.p{{box-sizing:border-box;left:96px;width:816px}}
.cap{{position:absolute;left:90px;width:830px;top:1330px;text-align:center;font-family:'InterV';font-weight:800;font-size:54px;line-height:1.15;color:#fff;-webkit-text-stroke:2px rgba(42,26,12,.9);paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.6)}}
.cap .hl{{color:#F6D27A}}
.inset{{position:absolute;left:250px;top:640px;width:520px;height:900px;object-fit:cover;object-position:50% 40%;border-radius:30px;border:4px solid #E8C27A;box-shadow:0 24px 60px rgba(0,0,0,.5);box-sizing:border-box}}
.wide{{position:absolute;left:60px;top:150px;width:864px;height:1536px;object-fit:cover;border-radius:30px;border:4px solid #E8C27A;box-shadow:0 24px 60px rgba(0,0,0,.5);box-sizing:border-box}}
.sz{{display:none;position:absolute;left:60px;top:150px;width:900px;height:1390px;border:6px dashed #36E0C8;box-sizing:border-box;pointer-events:none}}
body.guide .sz{{display:block}}
body.guide .f::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:380px;background:rgba(220,40,40,.28)}}
body.guide .f::before{{content:"";position:absolute;right:0;top:0;width:120px;height:100%;background:rgba(220,40,40,.18);z-index:5}}
</style></head><body>{"".join(frames)}</body></html>'''
html = html.replace('assets/img/', 'img/').replace('src="img/', 'src="assets/img/')
open(f'{HERE}/frames.html', 'w').write(html)
print(len(frames), 'frames')
