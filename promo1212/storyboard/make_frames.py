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
    if kind == 'ingr':
        h = T['ingr'](sid, 'top', y, **a)[0]
        return h + ('<div class="card" style="left:290px;top:860px;width:440px;transform:rotate(-2deg)"><img src="img/halal.jpg"></div>'
                    '<div class="tag" style="left:50%;top:1250px;transform:translateX(-50%)">Sijil Halal Malaysia</div>')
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
  (None, 'bukti', dict(title='SPF50+ PA++++ <span class="g">diuji</span>', sub='Ada laporan ujian SPF &amp; data transmisi UV.', cards=[('spf.jpg', 'Laporan ujian SPF'), ('uv_graph.jpg', 'Data transmisi UV')])),
  ('v2f4', 'text', dict(title='Lindung <span class="g">UVA &amp; UVB</span>', sub='Sambil melembapkan dan memberi tint.', fs=58)),
  ('v2f5', 'offerpanel', dict(title='Beli 2,<br><span class="g">percuma 1</span>', sub='Beli 2 × 30g · Percuma 1 × 5g')),
  ('v2f6', 'cta', cta('Beli 2 Hydra Fresh,', 'percuma 1.', 'Tekan bakul kuning sekarang', 'Sementara stok masih ada.')),
 ],
 3: [
  ('v3f1', 'hook', dict(title='Diskaun 12.12, <span class="g">ada hadiah!</span>', sub='Termasuk Advance Night Spa.', fs=60, kick='PROMOSI 12.12')),
  ('v3f2', 'text', dict(title='Penjagaan <span class="g">waktu malam</span>', sub='', icons=[(MOON, 'Hidrasi malam'), (SHIELD, 'Sokong barrier'), (DROP, 'Kulit selesa')], fs=56)),
  ('v3f4', 'prod2', dict(name=('Advance', 'Night Spa'), line='Penjagaan malam · <b>Tripeptide-56</b>', chips=('Hidrasi', 'Barrier', 'Selesa'))),
  (None, 'ingr', dict(title='Apa di <span class="g">dalamnya?</span>', sub='Antara bahan dalam formula:', items=[(PEP, 'Tripeptide-56'), (CAPS, 'Niacinamide'), (DROP, 'Sodium Hyaluronate'), (LEAF, 'Allantoin')])),
  ('v3f5', 'cta', cta('Nak harga runtuh?', 'Jom masuk LIVE Cik Mun.', 'Masuk LIVE sekarang', 'Sementara stok masih ada.')),
 ],
}
Y = {1: 300, 2: 300, 3: 300}
import json
CAPS_J = json.load(open(f'{HERE}/../captions.json'))
# frame -> (source take, moment shown in the storyboard); studio frames show the voice that plays under them
AT = {'v1f1': ('Promo2', 1.0), 'v1f2': ('Promo2', 3.6), 'v1f3': ('Promo2', 5.0), 'v1f4': ('Promo2', 7.0), 'v1f5': ('Promo2', 8.9),
      'v2f1': ('Promo4', 1.0), 'v2f2': ('Promo4', 3.0), 'v2f3': ('Promo4', 4.9), 'v2f4': ('Promo4', 6.6), 'v2f5': ('Promo4', 9.0), 'v2f6': ('Promo4', 11.8),
      'v3f1': ('Promo5', 1.8), 'v3f2': ('Promo5', 3.1), 'v3f3': ('Promo5', 5.6), 'v3f4': ('Promo5', 7.7), 'v3f5': ('Promo5', 8.8)}
LIVE = '<svg viewBox="0 0 64 64"><rect x="4" y="16" width="56" height="32" rx="8" fill="#FE2C55" stroke="#2A1A0C" stroke-width="3"/><text x="32" y="40" font-family="Arial" font-weight="900" font-size="18" text-anchor="middle" fill="#fff">LIVE</text></svg>'
INSET = {'v1f2', 'v3f4'}

frames = []
for v, scenes in V.items():
    for i, (bg, kind, a) in enumerate(scenes, 1):
        fid = f'v{v}f{i}'
        bgh = f'<img class="bg" src="assets/{bg}.jpg">' if bg else ''
        if bg in INSET:  # framed product shot: blurred full frame + inset so the product sits inside the safe zone
            bgh = (f'<img class="bg" src="assets/{bg}.jpg" style="filter:blur(28px) brightness(.7);transform:scale(1.1)">'
                   f'<img class="inset" src="assets/{bg}.jpg">')
        body = scene(kind, fid, Y[v], **a)
        if 'LIVE sekarang' in body: body = body.replace(BAG, LIVE)
        clip, t = AT[fid]
        cap = next((c['text'] for c in CAPS_J[clip] if c['start'] <= t < c['end']), '')
        cap = re.sub(r'\[(.+?)\]', r'<span class="hl">\1</span>', cap)
        frames.append(f'<div class="f" id="{fid}">{bgh}<div id="root">{body}<div class="cap">{cap}</div></div><div class="sz"></div></div>')

css = CSS.replace("url('assets/fonts/", "url('assets/fonts/")
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}
body{{margin:0;background:#222}}
.f{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;margin-bottom:20px}}
.f .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.card img{{width:100%}}
.p{{box-sizing:border-box;left:96px;width:816px}}
.cap{{position:absolute;left:90px;width:830px;top:1330px;text-align:center;font-family:'InterV';font-weight:800;font-size:54px;line-height:1.15;color:#fff;-webkit-text-stroke:2px rgba(42,26,12,.9);paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.6)}}
.cap .hl{{color:#F6D27A}}
.inset{{position:absolute;left:250px;top:640px;width:520px;height:900px;object-fit:cover;object-position:50% 40%;border-radius:30px;border:4px solid #E8C27A;box-shadow:0 24px 60px rgba(0,0,0,.5);box-sizing:border-box}}
.sz{{display:none;position:absolute;left:60px;top:150px;width:900px;height:1390px;border:6px dashed #36E0C8;box-sizing:border-box;pointer-events:none}}
body.guide .sz{{display:block}}
body.guide .f::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:380px;background:rgba(220,40,40,.28)}}
body.guide .f::before{{content:"";position:absolute;right:0;top:0;width:120px;height:100%;background:rgba(220,40,40,.18);z-index:5}}
</style></head><body>{"".join(frames)}</body></html>'''
html = html.replace('assets/img/', 'img/').replace('src="img/', 'src="assets/img/')
open(f'{HERE}/frames.html', 'w').write(html)
print(len(frames), 'frames')
