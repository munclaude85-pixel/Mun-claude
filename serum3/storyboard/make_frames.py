"""Storyboard frames for CHARMS Intelligence Serum, 3 conversion videos (~10 s each).
Same 'Kaca emas' DNA as Hydra Fresh / Promo 12.12 (style + templates in _shared/style.py).
Writes frames.html: one 1080x1920 frame per scene (final state of its animation)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f'{HERE}/../_shared')
import style as g
g.SH = f'{HERE}/assets'
CSS, T, STUDIO, K = g.CSS, g.T, g.STUDIO, g.K
# Intelligence Serum font pair (different from Hydra Fresh / Promo 12.12): Cormorant Garamond (titles) + Montserrat (text).
# Family aliases PF / PFI / InterV are kept so every template keeps working.
CSS = (CSS.replace("url('assets/fonts/Playfair.ttf')", "url('assets/fonts/Cormorant.ttf')")
          .replace("url('assets/fonts/PlayfairDisplay-Italic.ttf')", "url('assets/fonts/Cormorant-Italic.ttf')")
          .replace("url('assets/fonts/Inter.ttf')", "url('assets/fonts/Montserrat.ttf')")
       + "\n.h{font-size-adjust:0.5;font-weight:700;letter-spacing:.005em}.g{font-weight:700}.ln2{font-size-adjust:0.5}"
       + "\n.s,.chip,.ib2,.tag,.pill,.k{letter-spacing:-.01em}")
DROP, BAG = g.DROP, g.BAG

SPARK = '<svg viewBox="0 0 64 64"><path d="M32 4l6 20 20 8-20 8-6 20-6-20-20-8 20-8z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/></svg>'
SHIELD = '<svg viewBox="0 0 64 64"><path d="M32 6l20 8v16c0 14-9 23-20 28C21 53 12 44 12 30V14z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><path d="M23 32l7 7 12-14" fill="none" stroke="#2A1A0C" stroke-width="4" stroke-linecap="round"/></svg>'
ORANGE = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#F6B443" stroke="#B8862B" stroke-width="3"/><circle cx="32" cy="32" r="17" fill="#FFD98A"/><g stroke="#F6B443" stroke-width="3"><path d="M32 15v34M15 32h34M20 20l24 24M44 20L20 44"/></g></svg>'
GIFT = '<svg viewBox="0 0 64 64"><rect x="10" y="26" width="44" height="30" rx="3" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><rect x="6" y="18" width="52" height="10" rx="3" fill="#F6DC93" stroke="#B8862B" stroke-width="3"/><path d="M32 18v38" stroke="#B8862B" stroke-width="4"/><path d="M32 18c-6-10-18-10-16-2 1 4 10 3 16 2zM32 18c6-10 18-10 16-2-1 4-10 3-16 2z" fill="#F6DC93" stroke="#B8862B" stroke-width="3"/></svg>'

# ---------- skincare illustrations (studio scenes) ----------
BRIGHT_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<radialGradient id="dull" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#C9B3A0"/><stop offset="1" stop-color="#9C8574"/></radialGradient>
<radialGradient id="glo" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFE9D6"/><stop offset=".6" stop-color="#F3C9A6"/><stop offset="1" stop-color="#E2AC84"/></radialGradient>
<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="rgba(255,230,160,.75)"/><stop offset="1" stop-color="rgba(255,230,160,0)"/></radialGradient></defs>
<circle cx="640" cy="300" r="230" fill="url(#halo)"/>
<circle cx="210" cy="300" r="165" fill="url(#dull)" stroke="#7E6A5C" stroke-width="5"/>
<g fill="#7E6A5C" opacity=".55"><circle cx="160" cy="250" r="12"/><circle cx="250" cy="230" r="9"/><circle cx="210" cy="340" r="14"/><circle cx="270" cy="320" r="8"/><circle cx="140" cy="350" r="9"/></g>
<circle cx="640" cy="300" r="165" fill="url(#glo)" stroke="#F0CC75" stroke-width="6"/>
<ellipse cx="590" cy="230" rx="55" ry="30" fill="#fff" opacity=".55" transform="rotate(-25 590 230)"/>
<g fill="#FFF1C4"><path d="M760 140l9 24 24 9-24 9-9 24-9-24-24-9 24-9z"/><path d="M800 380l7 18 18 7-18 7-7 18-7-18-18-7 18-7z"/><path d="M520 120l6 15 15 6-15 6-6 15-6-15-15-6 15-6z"/></g>
<path d="M392 300h66" stroke="#F0CC75" stroke-width="10" stroke-linecap="round"/><path d="M450 276l30 24-30 24z" fill="#F0CC75"/>
<path d="M425 210c-14 22-22 34-22 46a22 22 0 0 0 44 0c0-12-8-24-22-46z" fill="rgba(255,250,235,.95)" stroke="#D9A441" stroke-width="4"/>
<g font-family="InterV,Arial" font-weight="800" font-size="38" text-anchor="middle">
<rect x="85" y="510" width="250" height="66" rx="33" fill="rgba(255,250,240,.92)"/><text x="210" y="555" fill="#5A3C18">Kusam</text>
<rect x="460" y="510" width="360" height="66" rx="33" fill="url(#glo)" stroke="#F0CC75" stroke-width="3"/><text x="640" y="555" fill="#2A1A0C">Nampak cerah</text></g></svg>"""

ACTIVE_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<radialGradient id="bub" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFF6E4"/><stop offset=".7" stop-color="#F6DDB0"/><stop offset="1" stop-color="#E8BE72"/></radialGradient></defs>
<g stroke="#F0CC75" stroke-width="5" fill="none" opacity=".9"><path d="M300 330 Q430 250 560 330"/></g>
<circle cx="215" cy="330" r="190" fill="url(#bub)" stroke="#F0CC75" stroke-width="6"/>
<circle cx="645" cy="330" r="190" fill="url(#bub)" stroke="#F0CC75" stroke-width="6"/>
<g stroke="#C89A4A" stroke-width="4" fill="none" opacity=".55"><path d="M170 175l22-13 22 13v26l-22 13-22-13z"/><path d="M214 175l22-13 22 13v26l-22 13-22-13z"/><path d="M600 175l22-13 22 13v26l-22 13-22-13z"/><path d="M644 201l22 13v26l-22 13"/></g>
<g font-family="PF,Georgia,serif" font-weight="700" text-anchor="middle" fill="#2A1A0C"><text x="215" y="330" font-size="110">5%</text><text x="645" y="330" font-size="104">2.5%</text></g>
<g font-family="InterV,Arial" font-weight="800" text-anchor="middle" fill="#5A3C18" font-size="30"><text x="215" y="385">Sodium Ascorbyl</text><text x="215" y="422">Phosphate</text><text x="645" y="400">Niacinamide</text></g>
<g font-family="InterV,Arial" font-weight="800" font-size="32" text-anchor="middle">
<rect x="20" y="560" width="390" height="66" rx="33" style="fill:#F6DC93"/><text x="215" y="605" fill="#2A1A0C">Derivatif Vitamin C</text>
<rect x="495" y="560" width="300" height="66" rx="33" style="fill:#F6DC93"/><text x="645" y="605" fill="#2A1A0C">Vitamin B3</text></g></svg>"""

SHIELD_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3CDB0"/><stop offset="1" stop-color="#D9A27E"/></linearGradient>
<linearGradient id="dome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(255,236,180,.55)"/><stop offset="1" stop-color="rgba(240,200,120,.12)"/></linearGradient></defs>
<path d="M90 520 Q430 40 770 520" fill="url(#dome)" stroke="#F0CC75" stroke-width="7"/>
<g fill="#4A3A36" stroke="#2A1A0C" stroke-width="3"><circle cx="120" cy="170" r="26"/><circle cx="300" cy="90" r="22"/><circle cx="640" cy="110" r="24"/><circle cx="790" cy="260" r="22"/><circle cx="70" cy="380" r="20"/></g>
<g stroke="#4A3A36" stroke-width="3" fill="#2A1A0C"><circle cx="120" cy="170" r="4"/><circle cx="300" cy="90" r="3"/><circle cx="640" cy="110" r="4"/></g>
<g stroke="#FFE08A" stroke-width="6" stroke-linecap="round" fill="none"><path d="M160 210l40 40M160 250l40-40" opacity="0"/>
<path d="M150 200 q40 30 60 70"/><path d="M320 120 q20 40 20 80"/><path d="M615 140 q-20 40 -30 80"/><path d="M760 280 q-40 30 -50 90"/></g>
<g fill="#FFF1C4"><path d="M430 250l10 26 26 10-26 10-10 26-10-26-26-10 26-10z"/><path d="M330 380l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/><path d="M540 370l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/></g>
<rect x="60" y="520" width="740" height="130" rx="26" fill="url(#sk)"/>
<path d="M60 565 Q245 545 430 565 T800 565" fill="none" stroke="#C88E6A" stroke-width="4" opacity=".6"/>
<g font-family="InterV,Arial" font-weight="800" font-size="32" text-anchor="middle">
<rect x="535" y="20" width="300" height="58" rx="29" fill="#FFF7E8"/><text x="685" y="60" fill="#2A1A0C">Radikal bebas</text>
<text x="430" y="610" fill="#5A3C18" font-size="34">KULIT</text></g></svg>"""


def prod(sid, y, sub, chips):
    ch = ''.join(f'<span class="chip">{c}</span>' for c in chips)
    return (f'<div class="p" style="top:{y}px">{K(sid, "CHARMS")}'
            f'<div class="h" style="font-size:76px">Intelligence <span class="g">Serum</span></div>'
            f'<div class="s" style="margin-top:8px;font-size:31px">{sub}</div><div class="chips">{ch}</div></div>')


def studio_art(y, title, sub, art, kick=None):
    k = f'<div class="k">{kick}</div><br>' if kick else ''
    return (STUDIO + f'<div class="p" style="top:{y}px">{k}<div class="h" style="font-size:64px">{title}</div><div class="s">{sub}</div></div>'
            f'<div class="art" style="position:absolute;left:110px;top:{y + 400}px;width:860px;height:720px">{art}</div>')


def offer(y, title, sub, img, w, tag, rot=-2):
    return (STUDIO + f'<div class="p" style="top:{y}px"><div class="k">PROMO 12.12</div><br><div class="h" style="font-size:66px">{title}</div><div class="s">{sub}</div></div>'
            f'<div class="card" style="left:{540 - w // 2}px;top:{y + 420}px;width:{w}px;transform:rotate({rot}deg)"><img src="assets/img/{img}"></div>'
            f'<div class="tag" data-y="tag" style="left:50%;top:TAGY;transform:translateX(-50%);font-size:32px;padding:14px 32px">{tag}</div>')


def cta_poster(line):
    """Bottle-in-hand clip as full-bleed background; Beli 2 Percuma 1 poster overlaid in the centre + checkout button."""
    return (f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,rgba(20,12,4,.38),rgba(20,12,4,.12) 70%)"></div>'
            f'<div class="card" style="left:140px;top:660px;width:800px;transform:rotate(-1.5deg)"><img src="assets/img/offer_beli2.jpg"></div>'
            f'<div style="position:absolute;left:60px;width:900px;top:1110px;text-align:center"><div class="pill" style="margin-top:0">{BAG}Checkout di bakul kuning</div></div>')


def cta(y, l1, l2, line):
    return (f'<div class="p" style="top:{y}px;padding:26px 30px 28px"><div class="h" style="font-size:48px">{l1}<br><span class="g" style="font-size:54px">{l2}</span></div>'
            f'<div class="pill">{BAG}Checkout di bakul kuning</div><div class="ln2">{line}</div></div>')


def offerpanel(y, title, sub):
    return (f'<div class="p" style="top:{y}px"><div class="k">PROMO 12.12</div><br>'
            f'<div style="display:flex;align-items:center;justify-content:center;gap:22px"><div class="gift" style="width:100px;height:100px">{GIFT}</div>'
            f'<div class="h" style="font-size:68px;text-align:left">{title}</div></div><div class="s">{sub}</div></div>')


Y = 190
OFFER_LINE = 'Beli 2 Intelligence Serum 15ml,<br><b>percuma 1 unit Advance Night Spa 5g</b>.'
# (frame id, footage still or None, layout 'sq' = square clip A framed | 'tall' = clip B framed | None = studio, body html)
V = {
 1: [
  ('v1f1', 'sq', T['hook']('v1f1', 'top', Y, title='Kulit nampak <span class="g">kusam?</span>', sub='Cuba serum <b>5% derivatif Vitamin C</b> ini.', fs=64, kick='CHARMS INTELLIGENCE SERUM')[0]),
  ('v1f2', 'tall', prod('v1f2', Y, '5% Derivatif Vitamin C · <b>2.5% Niacinamide</b>', ('Cerah', 'Antioksidan', 'Daya tahan'))),
  ('v1f3', None, studio_art(Y, 'Bantu kulit <span class="g">nampak lebih cerah</span>', 'Dengan penjagaan antioksidan setiap hari.', BRIGHT_ART)),
  ('v1f4', None, offer(Y, 'Beli 2, <span class="g">percuma 1!</span>', OFFER_LINE, 'flatlay.jpg', 470, 'Percuma 1 unit Advance Night Spa 5g', rot=-3)),
  ('v1f5', 'full', cta_poster('Beli 2 Serum 15ml, percuma 1 unit Night Spa 5g')),
 ],
 2: [
  ('v2f1', 'tall', T['hook']('v2f1', 'top', Y, title='Serum cerah<br><span class="g">2 bahan aktif</span>', sub='CHARMS Intelligence Serum <b>(15ml)</b>', fs=60, kick='PROMO 12.12')[0]),
  ('v2f2', None, studio_art(Y, 'Vitamin C<br><span class="g">+ Niacinamide</span>', 'Dua bahan aktif untuk kulit nampak lebih cerah.', ACTIVE_ART)),
  ('v2f3', 'sq', T['text']('v2f3', 'top', Y, title='Tekstur<br><span class="g">jernih &amp; ringan</span>', sub='', icons=[(DROP, 'Serum'), (SPARK, 'Berseri'), (SHIELD, 'Antioksidan')], fs=58)[0]),
  ('v2f4', None, offer(Y, 'Beli 2, <span class="g">percuma 1!</span>', OFFER_LINE, 'sale_vitc.jpg', 700, 'Intelligence Serum 15ml', rot=2)),
  ('v2f5', 'full', cta_poster('Promo 12.12 · beli 2 percuma 1')),
 ],
 3: [
  ('v3f1', 'tall', offerpanel(Y, 'Beli 2,<br><span class="g">percuma 1!</span>', 'Beli 2 Serum 15ml,<br>percuma <b>1 unit Advance Night Spa 5g</b>')),
  ('v3f2', None, offer(Y, 'Serum + <span class="g">Night Spa</span>', OFFER_LINE, 'offer_beli2.jpg', 800, '2 × Serum 15ml + 1 unit Night Spa 5g', rot=-1.5)),
  ('v3f3', None, studio_art(Y, 'Penjagaan <span class="g">antioksidan</span>', 'Bantu sokong daya tahan kulit.', SHIELD_ART)),
  ('v3f4', 'sq', T['text']('v3f4', 'top', Y, title='Kulit nampak<br><span class="g">lebih berseri</span>', sub='5% derivatif Vitamin C + 2.5% Niacinamide.', fs=58)[0]),
  ('v3f5', 'full', cta_poster('Serum 15ml + 1 unit Night Spa 5g')),
 ],
}
TAGY = {'v1f4': 1275, 'v2f4': 1275, 'v3f2': 1100}

frames = []
for v, scenes in V.items():
    for fid, lay, body in scenes:
        if lay == 'sq':
            bgh = (f'<img class="bg" src="assets/{fid}.jpg" style="filter:blur(30px) brightness(.62);transform:scale(1.25)">'
                   f'<img class="inset sq" src="assets/{fid}.jpg">')
        elif lay == 'full':  # sharp full-bleed clip; poster overlaid in the centre
            bgh = f'<img class="bg" src="assets/{fid}.jpg" >'
        elif lay in ('tall', 'small'):
            bgh = (f'<img class="bg" src="assets/{fid}.jpg" style="filter:blur(30px) brightness(.62);transform:scale(1.15)">'
                   f'<img class="inset {lay}" src="assets/{fid}.jpg">')
        else:
            bgh = ''
        body = body.replace('TAGY', f'{TAGY.get(fid, 1440)}px')
        frames.append(f'<div class="f" id="{fid}">{bgh}<div id="root">{body}</div><div class="sz"></div></div>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{margin:0;background:#222}}
.f{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;margin-bottom:20px}}
.f .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.p{{box-sizing:border-box;left:96px;width:816px}}
.inset{{position:absolute;object-fit:cover;border:5px solid #E8C27A;box-shadow:0 24px 60px rgba(0,0,0,.5);box-sizing:border-box}}
.inset.tall{{left:250px;top:470px;width:580px;height:1031px;border-radius:30px}}
.inset.small{{left:305px;top:790px;width:420px;height:747px;border-radius:28px}}
.inset.sq{{left:100px;top:620px;width:860px;height:860px;border-radius:34px}}
.sz{{display:none;position:absolute;left:60px;top:150px;width:900px;height:1390px;border:6px dashed #36E0C8;box-sizing:border-box;pointer-events:none}}
body.guide .sz{{display:block}}
body.guide .f::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:380px;background:rgba(220,40,40,.28)}}
body.guide .f::before{{content:"";position:absolute;right:0;top:0;width:120px;height:100%;background:rgba(220,40,40,.18);z-index:5}}
</style></head><body>{"".join(frames)}</body></html>'''
open(f'{HERE}/frames.html', 'w').write(html)
print(len(frames), 'frames')
