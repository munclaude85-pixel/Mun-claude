"""Storyboard frames for CHARMS Intelligence Serum, 3 conversion videos (~10 s each) - design v2 "Editorial Luxe".
No glass boxes: big editorial type straight on the picture, gold hairlines, letter-spaced labels.
Client rule: all on-screen text is gold + white only (no dark/black, red or blue text). V1/V2 espresso, V3 crimson; footage scenes get a dark scrim.
Writes frames.html: one 1080x1920 frame per scene (final state of its animation)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from arts import BRIGHT_ART, SHIELD_ART

BAG = '<svg viewBox="0 0 64 64"><path d="M8 24h48l-6 32H14z" fill="#FFD21F" stroke="#2A1A0C" stroke-width="3" stroke-linejoin="round"/><path d="M20 24l8-14M44 24l-8-14" fill="none" stroke="#2A1A0C" stroke-width="4" stroke-linecap="round"/><path d="M22 34v14M32 34v14M42 34v14" stroke="#2A1A0C" stroke-width="3" stroke-linecap="round"/></svg>'
GIFT = '<svg viewBox="0 0 64 64"><rect x="10" y="26" width="44" height="30" rx="3" fill="#F6DC93" stroke="#B8862B" stroke-width="3"/><rect x="6" y="18" width="52" height="10" rx="3" fill="#FFF1C4" stroke="#B8862B" stroke-width="3"/><path d="M32 18v38" stroke="#B8862B" stroke-width="4"/><path d="M32 18c-6-10-18-10-16-2 1 4 10 3 16 2zM32 18c6-10 18-10 16-2-1 4-10 3-16 2z" fill="#FFF1C4" stroke="#B8862B" stroke-width="3"/></svg>'
STAR = '<svg viewBox="0 0 64 64"><path d="M32 2l5 25 25 5-25 5-5 25-5-25-25-5 25-5z" fill="#FFF1C4"/></svg>'

CSS = """@font-face{font-family:'CG';src:url('assets/fonts/Cormorant.ttf');font-weight:300 700}
@font-face{font-family:'CGI';src:url('assets/fonts/Cormorant-Italic.ttf');font-style:italic;font-weight:300 700}
@font-face{font-family:'MO';src:url('assets/fonts/Montserrat.ttf');font-weight:100 900}
#root{position:absolute;inset:0;font-family:'MO',sans-serif;overflow:hidden}
.t{position:absolute}
.champ{--ink:#33200C;--gold:#A8701C;--body:#5A3C18;--line:#B8862B}
.esp{--ink:#FFF7E8;--gold:#E8C27A;--body:#F3E3C3;--line:#E8C27A}
.crim{--ink:#FFFFFF;--gold:#F6D27A;--body:#FFE9D0;--line:#F6D27A}
.bg-champ{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#FFF9EE 0%,#F6E6C8 55%,#E9CFA0 100%)}
.bg-esp{position:absolute;inset:0;background:radial-gradient(circle at 50% 48%,#7A5426 0%,#3A2410 48%,#140B04 100%)}
.bg-crim{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#B3203A 0%,#7A0F22 52%,#3E0611 100%)}
.rays{position:absolute;left:-420px;top:-260px;width:1920px;height:1920px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,225,160,.08) 0 5deg,rgba(255,225,160,0) 5deg 15deg)}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,226,150,.5) 0%,rgba(255,226,150,0) 70%)}
.kick{font-weight:700;font-size:25px;letter-spacing:.36em;color:var(--gold);text-transform:uppercase;display:flex;align-items:center;gap:20px;white-space:nowrap}
.kick:before{content:"";width:64px;height:2px;background:var(--line);display:block}
.kick.c{justify-content:center}.kick.c:after{content:"";width:64px;height:2px;background:var(--line);display:block}
.hl{font-family:'CG';font-weight:600;line-height:.94;color:var(--ink);letter-spacing:-.005em}
.hl i{font-family:'CGI';font-weight:600;color:var(--gold)}
.esp .hl i,.crim .hl i{background:linear-gradient(180deg,#FFF1C4 0%,#F0CC75 55%,#C99232 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.body{font-weight:500;font-size:33px;line-height:1.35;color:var(--body)}
.body b{font-weight:700;color:var(--ink)}
.tags{font-weight:700;font-size:24px;letter-spacing:.24em;color:var(--gold);text-transform:uppercase;white-space:nowrap}
.tags span{margin:0 14px}
.lab{font-weight:600;font-size:27px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);display:flex;align-items:center;gap:14px;white-space:nowrap}
.lab:before{content:"";width:14px;height:14px;border-radius:50%;background:var(--line);box-shadow:0 0 0 6px rgba(232,194,122,.25)}
.rule{height:2px;background:linear-gradient(90deg,var(--line),rgba(0,0,0,0))}
.num{font-family:'CG';font-weight:700;line-height:.8;background:linear-gradient(180deg,#FFF1C4 0%,#F0CC75 50%,#C99232 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.photo{border-radius:26px;box-shadow:0 40px 90px rgba(0,0,0,.45),0 0 0 1.5px rgba(240,205,130,.75);overflow:hidden}
.photo img{width:100%;display:block}
.btn{display:inline-flex;align-items:center;gap:14px;padding:20px 44px 20px 28px;border-radius:70px;background:linear-gradient(180deg,#FFE9A8 0%,#F2C55C 55%,#D9A441 100%);color:#2A1A0C;font-weight:800;font-size:36px;box-shadow:0 14px 34px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.8);white-space:nowrap}
.btn svg{width:56px;height:56px}
.spk{position:absolute;width:44px;height:44px;filter:drop-shadow(0 0 10px rgba(255,236,190,.9))}
.sweep{position:absolute;top:-300px;left:-700px;width:420px;height:2600px;transform:rotate(18deg);background:linear-gradient(90deg,rgba(255,244,214,0),rgba(255,244,214,.38),rgba(255,244,214,0))}
.full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.scrimL{position:absolute;inset:0;background:linear-gradient(90deg,rgba(26,15,5,.8) 0%,rgba(26,15,5,.55) 55%,rgba(26,15,5,.15) 100%)}
.scrimT{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(20,12,4,.72) 0%,rgba(20,12,4,.35) 55%,rgba(20,12,4,0) 100%)}
.promo .pk{font-weight:700;font-size:25px;letter-spacing:.36em;color:var(--gold);text-transform:uppercase;white-space:nowrap}
.promo .ph{font-family:'CG';font-weight:700;line-height:.9;color:var(--ink);white-space:nowrap;margin-top:10px}
.promo .ph i{font-family:'CGI';font-weight:700;color:var(--gold)}
.esp .promo .ph i,.crim .promo .ph i{background:linear-gradient(180deg,#FFF1C4 0%,#F0CC75 55%,#C99232 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.ps{font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:var(--ink);white-space:nowrap;display:flex;align-items:center;gap:14px;margin-top:18px}
.ps:before{content:"";width:12px;height:12px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 6px rgba(232,194,122,.25)}
.big{font-weight:900;line-height:.86;letter-spacing:-.02em;text-align:center}
.big .a{display:block;font-size:230px;color:#fff;text-shadow:0 10px 30px rgba(0,0,0,.35)}
.big .b{display:block;font-size:128px;white-space:nowrap;background:linear-gradient(180deg,#FFF1C4 0%,#F0CC75 55%,#C99232 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 6px 14px rgba(0,0,0,.35))}
/* client choice (Dec 2026): headlines in Montserrat ExtraBold instead of Cormorant serif */
@font-face{font-family:'HL';src:url('assets/fonts/Montserrat.ttf');font-weight:100 900;size-adjust:80%}
.hl,.hl i,.promo .ph,.promo .ph i,.num{font-family:'HL',sans-serif!important;font-weight:800!important;font-style:normal!important;letter-spacing:-.02em}
.hl,.promo .ph{line-height:1.02}
.num{font-size-adjust:none}
"""


def sparks(pts):
    return ''.join(f'<div class="spk" style="left:{x}px;top:{y}px;transform:scale({s})">{STAR}</div>' for x, y, s in pts)


OFFER = 'Beli 2 Intelligence Serum 15ml,<br>percuma <b>1 unit Advance Night Spa 5g</b>.'
H_OF = {'offer_beli2.jpg': 377 / 720, 'sale_vitc.jpg': 645 / 720}


def tagline(items, left=66, top=0, extra=''):
    inner = '·'.join(f'<span{" style=\"margin-left:0\"" if k == 0 and not extra else ""}>{x}</span>' for k, x in enumerate(items))
    return f'<div class="t tags" style="left:{left}px;top:{top}px;{extra}">{inner}</div>'


def promo(left, top, size, width=None, center=False, hl='Beli 2,<br><i>percuma 1!</i>'):
    """Opening offer line: Beli 2 Percuma 1 + 'sementara stok masih ada' (first seconds of every video)."""
    al = f'width:{width}px;text-align:center;' if center else ''
    ps_al = 'justify-content:center;' if center else ''
    return (f'<div class="t promo" style="left:{left}px;top:{top}px;{al}"><div class="pk">Promo 12.12</div>'
            f'<div class="ph" style="font-size:{size}px">{hl}</div><div class="ps" style="{ps_al}">Sementara stok masih ada</div></div>')


def footage_text(kick, hl, body, lab, tags=None, y=860):
    """Clip A full-bleed (cream macro): dark type in the empty cream band, left-aligned, no box."""
    tg = tagline(tags, 66, y + 360) if tags else ''
    return (f'<div class="scrimL"></div><div class="t kick" style="left:66px;top:{y}px">{kick}</div>'
            f'<div class="t hl" style="left:62px;top:{y + 48}px;width:720px;font-size:104px">{hl}</div>'
            f'<div class="t body" style="left:66px;top:{y + 260}px;width:540px;font-size:31px">{body}</div>{tg}'
            f'<div class="t lab" style="left:66px;top:{y + (410 if tags else 330)}px">{lab}</div>')


def product_hero(img, kick, hl, body, tags, pos='50% 50%'):
    """Real product photo full-bleed, slow push-in + light sweep + sparkles, type on a top scrim."""
    return (f'<div class="bg-esp"></div><div class="kb" style="position:absolute;left:0;top:560px;width:1080px;height:1440px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 220px)"><img class="full" src="assets/img/{img}" style="object-position:{pos}"></div>'
            f'<div class="sweep"></div>'
            + sparks([(820, 980, .9), (150, 1240, .7), (900, 1400, .6)]) +
            f'<div class="t kick" style="left:66px;top:200px">{kick}</div>'
            f'<div class="t hl" style="left:62px;top:250px;width:880px;font-size:104px">{hl}</div>'
            f'<div class="t body" style="left:66px;top:390px;width:880px">{body}</div>'
            + tagline(tags, 66, 456))


def art_scene(theme, kick, hl, body, art):
    lbl = {'champ': '#5A3C18', 'esp': '#FFF1D0', 'crim': '#FFF1D0'}[theme]
    return (f'<div class="bg-{theme}"></div><div class="glow" style="left:90px;top:520px;width:900px;height:900px"></div>'
            f'<div class="t kick c" style="left:60px;width:900px;top:210px">{kick}</div>'
            f'<div class="t hl" style="left:60px;width:900px;top:262px;text-align:center;font-size:110px">{hl}</div>'
            f'<div class="t body" style="left:110px;width:800px;top:500px;text-align:center">{body}</div>'
            f'<div class="art" style="position:absolute;left:110px;top:640px;width:860px;height:720px">{art.replace("LBL", lbl)}</div>')


def numbers_scene():
    """Espresso editorial: two huge numerals, gold rules, no bubbles or boxes."""
    return ('<div class="bg-esp"></div><div class="glow" style="left:300px;top:300px;width:1000px;height:1000px"></div>'
            '<div class="t kick" style="left:66px;top:200px">Dua bahan aktif</div>'
            '<div class="t n1" style="inset:0"><div class="t num" style="left:64px;top:270px;font-size:330px">5%</div>'
            '<div class="t tags" style="left:70px;top:560px">Sodium Ascorbyl Phosphate</div>'
            '<div class="t hl" style="left:66px;top:604px;font-size:72px"><i>Derivatif Vitamin C</i></div></div>'
            '<div class="t rule" style="left:66px;top:730px;width:820px"></div>'
            '<div class="t n2" style="inset:0"><div class="t num" style="left:64px;top:790px;font-size:330px">2.5%</div>'
            '<div class="t tags" style="left:70px;top:1080px">Niacinamide</div>'
            '<div class="t hl" style="left:66px;top:1124px;font-size:72px"><i>Vitamin B3</i></div></div>'
            '<div class="t body" style="left:66px;top:1270px;width:820px">Untuk kulit <b>nampak lebih cerah</b>.</div>')


def offer_cta(theme, hl, img, w, note, top=600):
    """Offer + checkout end card: big headline, real offer poster floating, yellow-basket button."""
    rays = '<div class="rays"></div>' if theme != 'champ' else ''
    h = round(w * H_OF[img])
    return (f'<div class="bg-{theme}"></div>{rays}<div class="glow" style="left:40px;top:{top - 200}px;width:1000px;height:1000px"></div>'
            f'<div class="t kick c" style="left:60px;width:900px;top:200px">Promo 12.12</div>'
            f'<div class="t hl" style="left:60px;width:900px;top:250px;text-align:center;font-size:96px;white-space:nowrap">{hl}</div>'
            f'<div class="t body" style="left:90px;width:840px;top:{top - 150}px;text-align:center;font-size:31px">{OFFER}</div>'
            f'<div class="t photo kbp" style="left:{540 - w // 2}px;top:{top}px;width:{w}px"><img src="assets/img/{img}"></div>'
            + sparks([(110, top - 30, .8), (900, top + h - 40, .9), (930, top + 20, .6)]) +
            f'<div class="t cta" style="left:60px;width:900px;top:{top + h + 50}px;text-align:center"><div class="btn">{BAG}Checkout di bakul kuning</div></div>'
            f'<div class="t tags" style="left:60px;width:900px;top:{top + h + 170}px;text-align:center;font-size:21px;letter-spacing:.16em">{note}</div>')


def kinetic():
    return ('<div class="bg-crim"></div><div class="rays"></div><div class="glow" style="left:40px;top:300px;width:1000px;height:1000px"></div>'
            '<div class="t kick c" style="left:60px;width:900px;top:300px">Promo 12.12</div>'
            '<div class="t big" style="left:60px;width:900px;top:380px"><span class="a">BELI 2</span><span class="b">PERCUMA 1</span></div>'
            f'<div class="t gift" style="left:440px;top:800px;width:200px;height:200px">{GIFT}</div>'
            '<div class="t body" style="left:90px;width:840px;top:1050px;text-align:center">Beli 2 <b>Intelligence Serum 15ml</b>,<br>percuma <b>1 unit Advance Night Spa 5g</b>.</div>'
            '<div class="t ps" style="left:60px;width:900px;top:1170px;justify-content:center">Sementara stok masih ada</div>'
            + sparks([(140, 420, .9), (880, 760, 1.0), (170, 960, .7), (860, 1240, .6)]))


def poster_show(theme, kick, hl, img, w, tags, top=560):
    h = round(w * H_OF[img])
    return (f'<div class="bg-{theme}"></div><div class="rays"></div><div class="glow" style="left:40px;top:{top - 250}px;width:1000px;height:1000px"></div>'
            f'<div class="t kick c" style="left:60px;width:900px;top:200px">{kick}</div>'
            f'<div class="t hl" style="left:60px;width:900px;top:250px;text-align:center;font-size:100px;white-space:nowrap">{hl}</div>'
            + ('' if tags else '<div class="t ps" style="left:60px;width:900px;top:575px;justify-content:center;margin-top:0">Sementara stok masih ada</div>') +
            f'<div class="t photo kbp" style="left:{540 - w // 2}px;top:{top}px;width:{w}px"><img src="assets/img/{img}"></div>'
            + sparks([(110, top - 40, .8), (920, top + h - 30, .9)]) +
            (tagline(tags, 60, top + h + 60, 'width:900px;text-align:center') +
             f'<div class="t body" style="left:90px;width:840px;top:{top + h + 120}px;text-align:center">{OFFER}</div>' if tags else ''))


def sale_hero():
    return ('<div class="bg-esp"></div><div class="rays"></div><div class="glow" style="left:40px;top:500px;width:1000px;height:1000px"></div>'
            + promo(60, 190, 112, 900, True, 'Beli 2, <i>percuma 1!</i>') +
            '<div class="t photo kbp" style="left:130px;top:540px;width:820px"><img src="assets/img/sale_vitc.jpg"></div>'
            + sparks([(90, 520, .8), (930, 1300, .9), (950, 600, .6)]) +
            '<div class="t tags" style="left:60px;width:900px;top:1380px;text-align:center">Intelligence Serum · 2 bahan aktif</div>')


def cta_end():
    return ('<div class="bg-crim"></div><div class="rays"></div><div class="glow" style="left:40px;top:400px;width:1000px;height:1000px"></div>'
            '<div class="t kick c" style="left:60px;width:900px;top:330px">Promo 12.12</div>'
            '<div class="t hl" style="left:60px;width:900px;top:390px;text-align:center;font-size:132px">Jangan<br><i>terlepas!</i></div>'
            f'<div class="t body" style="left:90px;width:840px;top:700px;text-align:center">{OFFER}</div>'
            f'<div class="t cta" style="left:60px;width:900px;top:900px;text-align:center"><div class="btn" style="font-size:42px;padding:26px 54px 26px 34px">{BAG}Checkout di bakul kuning</div></div>'
            f'<div class="t gift" style="left:470px;top:1110px;width:140px;height:140px">{GIFT}</div>'
            + sparks([(150, 360, .9), (880, 620, .8), (160, 1080, .7), (860, 1250, .9)]))


# (frame id, clip A still or None, theme, body html)
V = {
 1: [
  ('v1f1', 'A', 'esp', footage_text('Intelligence Serum', 'Kulit nampak<br><i>kusam?</i>', 'Cuba <b>serum 5% Vitamin C</b> ini.', 'Anti-penuaan') + promo(66, 190, 94)),
  ('v1f2', None, 'esp', product_hero('flatlay.jpg', 'CHARMS', 'Intelligence <i>Serum</i>', '5% Derivatif Vitamin C · <b>2.5% Niacinamide</b>', ('Cerah', 'Antioksidan', 'Daya tahan'), '40% 50%')),
  ('v1f3', None, 'esp', art_scene('esp', 'Hasil', 'Bantu kulit nampak<br><i>lebih cerah</i>', 'Dengan penjagaan antioksidan setiap hari.', BRIGHT_ART)),
  ('v1f4', None, 'esp', offer_cta('esp', 'Beli 2, <i>percuma 1!</i>', 'offer_beli2.jpg', 840, 'Intelligence Serum 15ml + Advance Night Spa 5g')),
 ],
 2: [
  ('v2f1', None, 'esp', sale_hero()),
  ('v2f2', None, 'esp', numbers_scene()),
  ('v2f3', 'A', 'esp', footage_text('Tekstur', 'Jernih &amp;<br><i>ringan</i>', 'Dengan penjagaan antioksidan.', 'Hidrasi tinggi', ('Serum', 'Berseri', 'Antioksidan'))),
  ('v2f4', None, 'esp', offer_cta('esp', 'Beli 2, <i>percuma 1!</i>', 'offer_beli2.jpg', 840, 'Intelligence Serum 15ml + Advance Night Spa 5g')),
 ],
 3: [
  ('v3f1', None, 'crim', kinetic()),
  ('v3f2', None, 'crim', poster_show('crim', 'Promo 12.12', 'Beli 2 Serum 15ml,<br><i>percuma Advance<br>Night Spa 5g</i>', 'offer_beli2.jpg', 840, None, top=670)),
  ('v3f3', None, 'crim', art_scene('crim', 'Perlindungan', 'Penjagaan<br><i>antioksidan</i>', 'Bantu sokong daya tahan kulit.', SHIELD_ART)),
  ('v3f4', 'A', 'esp', footage_text('Glow', 'Kulit nampak<br><i>lebih berseri</i>', '5% Vitamin C + 2.5% Niacinamide', 'Bahan berprestasi tinggi', y=830)),
  ('v3f5', None, 'crim', cta_end()),
 ],
}
STILL = {'v1f1': 1.6, 'v2f3': 3.8, 'v3f4': 5.8}   # clip A moment shown in the storyboard
A_CROP_X = 300   # full-bleed crop of the 848x848 macro clip (scaled to 1920x1920)

if __name__ == '__main__':
    frames = []
    for v, scenes in V.items():
        for fid, foot, theme, body in scenes:
            bgh = f'<img class="full" src="assets/{fid}.jpg">' if foot else ''
            frames.append(f'<div class="f" id="{fid}">{bgh}<div id="root" class="{theme}">{body}</div><div class="sz"></div></div>')
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{margin:0;background:#222}}
.f{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;margin-bottom:20px}}
.f > .full{{position:absolute;inset:0}}
.sz{{display:none;position:absolute;left:60px;top:150px;width:900px;height:1390px;border:6px dashed #36E0C8;box-sizing:border-box;pointer-events:none}}
body.guide .sz{{display:block}}
body.guide .f::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:380px;background:rgba(220,40,40,.28)}}
body.guide .f::before{{content:"";position:absolute;right:0;top:0;width:120px;height:100%;background:rgba(220,40,40,.18);z-index:5}}
</style></head><body>{"".join(frames)}</body></html>'''
    open(f'{HERE}/frames.html', 'w').write(html)
    print(len(frames), 'frames')
