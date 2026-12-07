"""Generator for CHARMS Hydra Fresh videos 2-10 (HyperFrames projects).
Usage: python3 gen_all.py [video2 video3 ...]   (default: all)
"""
import os, sys, shutil, subprocess, json
import cv2

ROOT = '/home/user/Mun-claude/hydra10'
FT = '/tmp/claude-0/s/987036156507/scratchpad/ft'
IMG = '/tmp/claude-0/s/987036156507/scratchpad/img'
V1 = f'{ROOT}/video1'
CLIPS = {k: f for f in os.listdir(FT) for k in [f.split('_')[0]]}
FLIP = {'B', 'D', 'E'}
CROP = {'D': 'crop=316:562:43:39'}  # D has a black bar on the left (zoomed recording)  # front-camera selfies: label mirrored
# seconds already used by Video 1 (clip, start, end)
USED_V1 = [('D', 0, 2), ('D', 5.55, 7.55), ('D', 9.1, 11.7), ('B', 0, 2), ('B', 4, 6), ('B', 9, 11), ('H', 1, 3), ('H', 6, 8)]
# in-clip hard cuts that a segment must not span
CUTS = {'B': [12.86], 'D': [5.48, 8.49, 9.06], 'E': [8.58], 'H': [5.58, 11.2], 'I': [6.2], 'L': [8.7], 'M': [17.43]}

CSS = open(f'{V1}/build_gen.py').read().split('CSS="""')[1].split('"""')[0]
CSS += """
.ing{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px}
.ing div{display:flex;align-items:center;gap:12px;background:#fff;border:2px solid #E8C27A;border-radius:18px;padding:12px 16px;font-weight:700;font-size:29px}
.ing svg{width:52px;height:52px;flex:none}
.cream{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#FFFDF8 0%,#FBF5EC 45%,#EBD6AE 100%)}
.ring{position:absolute;border:3px solid rgba(184,134,43,.35);border-radius:50%}"""

DROP = '<svg viewBox="0 0 64 64"><path d="M32 6C22 22 14 31 14 41a18 18 0 0 0 36 0C50 31 42 22 32 6z" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/></svg>'
SUN = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="12" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><g stroke="#B8862B" stroke-width="4" stroke-linecap="round"><path d="M32 4v9M32 51v9M4 32h9M51 32h9M12 12l6 6M46 46l6 6M12 52l6-6M46 18l6-6"/></g></svg>'
TINT = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#E9C3A0" stroke="#B8862B" stroke-width="3"/><circle cx="24" cy="26" r="6" fill="#F6DEC6"/></svg>'
LEAF = '<svg viewBox="0 0 64 64"><path d="M32 58C20 44 18 24 32 6c14 18 12 38 0 52z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/><path d="M32 14v40" stroke="#3E4A2E" stroke-width="3"/></svg>'
OLIVE = '<svg viewBox="0 0 64 64"><ellipse cx="30" cy="38" rx="14" ry="18" fill="#8E9B4A" stroke="#3E4A2E" stroke-width="3"/><path d="M34 20c6-10 16-12 22-10-4 8-12 12-22 10z" fill="#A9BF7A" stroke="#3E4A2E" stroke-width="3"/></svg>'
CAPS = '<svg viewBox="0 0 64 64"><g transform="rotate(-35 32 32)"><rect x="12" y="22" width="40" height="20" rx="10" fill="#E8C27A" stroke="#B8862B" stroke-width="3"/><path d="M32 22v20" stroke="#B8862B" stroke-width="3"/></g></svg>'
BAG = '<svg viewBox="0 0 64 64" style="width:42px;height:42px;vertical-align:-9px;margin-right:10px"><path d="M10 22h44l-4 34H14z" fill="#FFD21F" stroke="#4A3220" stroke-width="3" stroke-linejoin="round"/><path d="M22 26v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#4A3220" stroke-width="4" stroke-linecap="round"/></svg>'

def up(sel, t, d=0.35):
    return f'tl.fromTo("{sel}",{{y:40,opacity:0}},{{y:0,opacity:1,duration:{d},ease:"power3.out"}},{t});'
def pop(sel, t):
    return f'tl.fromTo("{sel}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{t});'

def panel_style(pos, extra=''):
    if pos == 'bot':  # bottom edge at y=1248, narrower right edge below y 840
        return f'top:auto;bottom:712px;width:660px;padding:22px 30px;{extra}'
    return f'top:288px;width:768px;padding:22px 32px;{extra}'

# ---------- scene templates: return (html, tweens, sfx[(name, t, vol)]) ----------
def T_hook(sid, pos, title, sub, fs=60):
    h = f'<div id="{sid}-p" class="p" style="{panel_style(pos)}"><div class="h" style="font-size:{fs}px">{title}</div><div class="s" style="font-size:31px;margin-top:6px">{sub}</div></div>'
    tw = f'tl.fromTo("#{sid}-p",{{y:18,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"power3.out"}},0);'
    return h, tw, [('whoosh', 0.02, 0.4)]

def T_text(sid, pos, title, sub, icons=(), fs=42):
    chips = ''
    if icons:
        chips = '<div class="chips" style="margin-top:14px;flex-wrap:wrap">' + ''.join(
            f'<span id="{sid}-i{k}" class="ib2">{ic}{lb}</span>' for k, (ic, lb) in enumerate(icons)) + '</div>'
    subh = f'<div class="s" style="font-size:30px;margin-top:6px">{sub}</div>' if sub else ''
    h = f'<div id="{sid}-p" class="p" style="{panel_style(pos)}"><div class="h" style="font-size:{fs}px">{title}</div>{subh}{chips}</div>'
    tw = up(f'#{sid}-p', 0.05); sfx = []
    for k in range(len(icons)):
        tw += pop(f'#{sid}-i{k}', 0.35 + 0.22 * k); sfx.append(('pop', 0.35 + 0.22 * k, 0.45))
    return h, tw, sfx

def T_step(sid, pos, n, title, sub, fs=44):
    h = (f'<div id="{sid}-p" class="p" style="{panel_style(pos)}"><div class="row"><span id="{sid}-n" class="num" style="width:76px;height:76px;font-size:{42 if len(str(n)) < 2 else 30}px">{n}</span>'
         f'<div><div class="h" style="font-size:{fs}px">{title}</div><div class="s" style="margin-top:2px;font-size:29px">{sub}</div></div></div></div>')
    return h, up(f'#{sid}-p', 0.05) + pop(f'#{sid}-n', 0.2), [('click-soft', 0.22, 0.6)]

def T_prod(sid, pos, note=None, chips=('Lembap', 'Lindung', 'Tint')):
    ch = ''.join(f'<span id="{sid}-c{k}" class="chip">{c}</span>' for k, c in enumerate(chips))
    nt = f'<div class="s" style="font-size:28px;margin-top:12px">{note}</div>' if note else ''
    h = (f'<div id="{sid}-p" class="p" style="{panel_style(pos, "padding:26px 34px")}"><div class="bar"></div><div class="h" style="font-size:{56 if pos=="top" else 48}px">CHARMS Hydra Fresh</div>'
         f'<div class="s" style="margin-top:6px;font-size:{32 if pos=="top" else 28}px">Tinted Moisturiser <b>SPF50+ PA++++</b></div><div class="chips">{ch}</div>{nt}</div>')
    tw = up(f'#{sid}-p', 0.05) + ''.join(pop(f'#{sid}-c{k}', 0.4 + 0.12 * k) for k in range(len(chips)))
    return h, tw, [('sparkle', 0.12, 0.4), ('pop', 0.4, 0.4)]

def card_dims(img, maxw=480, maxh=500):
    from PIL import Image
    w, h = Image.open(f'{IMG}/{img}' if os.path.exists(f'{IMG}/{img}') else f'{V1}/assets/img/{img}').size
    cw = min(maxw, maxh * w / h)
    return int(cw), int(cw * h / w)

def T_bukti(sid, pos, title, sub, img, tag):
    cw, ch = card_dims(img)
    left = 540 - cw // 2; top = 560 + (500 - ch) // 2
    h = (f'<div class="cream"></div><div class="ring" style="left:240px;top:520px;width:600px;height:600px"></div>'
         f'<div id="{sid}-p" class="p" style="{panel_style("top")}"><div class="h" style="font-size:46px">{title}</div><div class="s" style="font-size:30px;margin-top:6px">{sub}</div></div>'
         f'<div id="{sid}-c" class="card" style="left:{left}px;top:{top}px;width:{cw}px"><img src="assets/img/{img}" alt="{tag}"></div>'
         f'<div id="{sid}-t" class="tag" style="left:50%;top:1100px;transform:translateX(-50%);white-space:nowrap">{tag}</div>')
    tw = (up(f'#{sid}-p', 0.0) + f'tl.fromTo("#{sid}-c",{{y:160,opacity:0,rotation:-6}},{{y:0,opacity:1,rotation:-2,duration:0.5,ease:"power3.out"}},0.2);'
          f'tl.to("#{sid}-c",{{scale:1.04,duration:1.4,ease:"sine.inOut"}},0.7);'
          f'tl.fromTo("#{sid}-t",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},0.65);')
    return h, tw, [('whoosh-short', 0.18, 0.4), ('pop', 0.65, 0.45)]

def T_ingr(sid, pos, title, sub, items):
    cells = ''.join(f'<div id="{sid}-g{k}">{ic}{lb}</div>' for k, (ic, lb) in enumerate(items))
    h = (f'<div class="cream"></div><div class="ring" style="left:190px;top:760px;width:700px;height:700px"></div>'
         f'<div id="{sid}-p" class="p" style="top:420px;width:840px;left:120px;width:768px;padding:30px 34px"><div class="bar"></div><div class="h" style="font-size:50px">{title}</div><div class="s" style="font-size:30px;margin-top:6px">{sub}</div><div class="ing">{cells}</div></div>')
    tw = up(f'#{sid}-p', 0.0) + ''.join(pop(f'#{sid}-g{k}', 0.3 + 0.18 * k) for k in range(len(items)))
    return h, tw, [('pop', 0.3 + 0.18 * k, 0.4) for k in range(len(items))]

def T_cta(sid, pos, l1, l2, extra=None):
    ex = f'<div class="ln2">{extra}</div>' if extra else ''
    h = (f'<div id="{sid}-p" class="p" style="top:288px;width:768px;text-align:center;padding:22px 30px"><div class="h" style="font-size:38px">{l1}<br><span class="g">{l2}</span></div>'
         f'<div id="{sid}-b" class="pill">Dapatkan sekarang</div><div id="{sid}-l" class="ln">{BAG}Tekan beg kuning</div>{ex}</div>')
    tw = (up(f'#{sid}-p', 0.0) + pop(f'#{sid}-b', 0.2) + f'tl.fromTo("#{sid}-l",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},0.35);'
          f'tl.to("#{sid}-b",{{scale:1.06,duration:0.3,yoyo:true,repeat:1,ease:"sine.inOut"}},1.4);')
    return h, tw, [('pop', 0.22, 0.5), ('sparkle', 1.4, 0.35)]

T = dict(hook=T_hook, text=T_text, step=T_step, prod=T_prod, bukti=T_bukti, ingr=T_ingr, cta=T_cta)

# ---------- specs ----------
# scene: (kind, out_dur, seg or None, pos, args)   seg = (clip, src_start, src_dur)
P = 'auto'
VIDEOS = {
 'video2': ('Tekstur Dari Dekat', [
   ('hook', 2.0, ('A', 0.0, 2.0), 'top', dict(title='Tekstur dari dekat', sub='Lihat sendiri sebelum beli.', fs=56)),
   ('text', 2.2, ('A', 2.0, 1.6), 'top', dict(title='Krim <span class="g">lembut</span>', sub='dengan warna tint semula jadi.', fs=50)),
   ('prod', 2.2, ('F', 0.0, 1.6), 'top', dict()),
   ('step', 2.2, ('F', 2.0, 2.2), 'top', dict(n=1, title='Ambil secukupnya', sub='dengan hujung jari yang bersih.', fs=40)),
   ('step', 2.0, ('F', 4.2, 2.0), 'top', dict(n=2, title='Ratakan nipis', sub='Tona kulit nampak lebih sekata.', fs=42)),
   ('ingr', 2.2, None, 'top', dict(title='Apa di dalamnya?', sub='Antara bahan dalam formula:', items=[(LEAF, 'Aloe Vera'), (OLIVE, 'Minyak Zaitun'), (CAPS, 'Vitamin E'), (DROP, 'Gliserin')])),
   ('cta', 2.6, ('F', 6.2, 2.6), 'top', dict(l1='Satu langkah, rutin siang.', l2='Lembap. Lindung. Tint.')),
 ]),
 'video3': ('1 Balang, 3 Fungsi', [
   ('hook', 2.0, ('C', 0.0, 2.0), 'bot', dict(title='Malas pakai banyak lapis?', sub='Satu balang, 3 fungsi.', fs=46)),
   ('step', 1.9, ('C', 2.0, 1.9), 'bot', dict(n=1, title='Lembapkan', sub='Bantu kulit kekal lembap.')),
   ('step', 1.9, ('C', 3.9, 1.9), 'bot', dict(n=2, title='Lindungi', sub='SPF50+ PA++++ untuk UVA &amp; UVB.')),
   ('step', 1.9, ('C', 5.8, 1.9), 'bot', dict(n=3, title='Beri tint', sub='Tona kulit nampak lebih sekata.')),
   ('prod', 2.4, ('C', 10.0, 2.4), 'top', dict()),
   ('text', 2.0, ('L', 0.0, 2.0), 'top', dict(title='Rutin siang jadi ringkas', sub='Sesuai untuk hari yang sibuk.', fs=40)),
   ('bukti', 2.0, None, 'top', dict(title='Disahkan <span class="g">halal</span>', sub='Hydra Fresh tersenarai dalam sijil halal.', img='halal_full.jpg', tag='Sijil Pengesahan Halal')),
   ('cta', 2.6, ('C', 12.5, 2.4), 'top', dict(l1='3 fungsi, 1 langkah.', l2='Mudah setiap pagi.')),
 ]),
 'video4': ('SPF50+ PA++++ Maksudnya', [
   ('hook', 2.2, ('H', 3.0, 2.2), 'top', dict(title='SPF50+ PA++++', sub='Apa maksudnya? Jom faham.', fs=60)),
   ('text', 2.0, ('H', 8.0, 2.0), 'top', dict(title='<span class="g">SPF50+</span>', sub='Perlindungan daripada sinaran UVB.', icons=[(SUN, 'UVB')], fs=52)),
   ('text', 1.9, ('H', 10.0, 1.15), 'top', dict(title='<span class="g">PA++++</span>', sub='Gred tertinggi perlindungan UVA.', icons=[(SUN, 'UVA')], fs=52)),
   ('prod', 2.2, ('G', 1.0, 2.2), 'top', dict()),
   ('text', 2.2, ('G', 3.2, 2.2), 'top', dict(title='Pakai setiap pagi', sub='Ulang pakai jika lama di bawah matahari.', fs=44)),
   ('bukti', 2.2, None, 'top', dict(title='Diuji di <span class="g">makmal</span>', sub='Graf transmisi UV daripada ujian makmal.', img='uv_graph.jpg', tag='Data transmisi UV')),
   ('cta', 2.6, ('G', 5.4, 2.6), 'top', dict(l1='Lindung UVA &amp; UVB,', l2='setiap pagi.')),
 ]),
 'video5': ('Touch-up Dalam Kereta', [
   ('hook', 2.0, ('E', 0.0, 2.0), 'bot', dict(title='Dalam kereta pun sempat', sub='Touch-up dalam 3 langkah.', fs=46)),
   ('prod', 2.2, ('H', 11.25, 2.2), 'top', dict(note='Saiz kecil, muat dalam beg.')),
   ('step', 2.0, ('E', 2.0, 2.0), 'bot', dict(n=1, title='Ambil sedikit', sub='dengan hujung jari.')),
   ('step', 2.2, ('E', 4.0, 2.2), 'bot', dict(n=2, title='Titik &amp; ratakan', sub='pada pipi, dahi &amp; dagu.')),
   ('step', 2.3, ('E', 6.2, 2.3), 'bot', dict(n=3, title='Tepuk hingga sebati', sub='Wajah nampak segar semula.', fs=38)),
   ('bukti', 2.2, None, 'top', dict(title='Inovasi <span class="g">tempatan</span>', sub='Penyelidikan CHARMS menang di RISE 2023, UTHM.', img='rise_medal.jpg', tag='Pingat RISE 2023')),
   ('cta', 2.6, ('E', 8.65, 1.7), 'top', dict(l1='Segar semula,', l2='di mana-mana.')),
 ]),
 'video6': ('Sebelum Keluar Rumah', [
   ('hook', 2.0, ('D', 2.0, 2.0), 'top', dict(title='Nak keluar rumah?', sub='Ini langkah terakhir rutin pagi.', fs=52)),
   ('text', 2.0, ('D', 4.0, 1.45), 'top', dict(title='1 langkah, 3 fungsi', sub='Lembap, lindung &amp; tint sekali gus.', fs=44)),
   ('step', 2.0, ('B', 2.0, 2.0), 'top', dict(n=1, title='Mula dari pipi', sub='titikkan sedikit demi sedikit.')),
   ('step', 2.6, ('B', 6.0, 2.6), 'top', dict(n=2, title='Ratakan ke luar', sub='dari tengah wajah ke tepi.')),
   ('step', 2.2, ('B', 11.0, 1.8), 'top', dict(n=3, title='Jangan lupa dagu', sub='&amp; bahagian tepi wajah.', fs=40)),
   ('bukti', 2.2, None, 'top', dict(title='Bukan sekadar <span class="g">tint</span>', sub='SPF50+ PA++++ ada laporan ujian.', img='spf.jpg', tag='Laporan ujian SPF')),
   ('cta', 2.6, ('B', 12.92, 1.38), 'top', dict(l1='CHARMS Hydra Fresh.', l2='Siap untuk keluar.')),
 ]),
 'video7': ('Halal dan Bukti Sains', [
   ('hook', 2.0, ('M', 0.0, 2.0), 'top', dict(title='Halal ke produk ni?', sub='Ini buktinya.', fs=54)),
   ('prod', 2.2, ('M', 2.0, 2.2), 'top', dict()),
   ('bukti', 2.2, None, 'top', dict(title='Ujian DNA <span class="g">halal</span>', sub='Penyelidik UTHM menguji produk CHARMS di makmal.', img='jhpr.jpg', tag='Jurnal JHPR, 2023')),
   ('text', 2.5, ('M', 4.2, 2.2), 'top', dict(title='Keputusannya?', sub='Tiada DNA babi dikesan dalam produk CHARMS yang diuji.', fs=46)),
   ('bukti', 2.2, None, 'top', dict(title='Turut <span class="g">dikaji</span>', sub='Kajian kulit CHARMS diterbitkan dalam jurnal.', img='journal.jpg', tag='Jurnal saintifik, 2025')),
   ('text', 2.0, ('F', 8.8, 1.6), 'top', dict(title='Formula 3 dalam 1', sub='Lembap, lindung &amp; tint.', fs=46)),
   ('cta', 2.6, ('M', 6.4, 2.1), 'top', dict(l1='Halal &amp;', l2='berasaskan kajian.')),
 ]),
 'video8': ('Pilih Saiz', [
   ('hook', 2.0, ('J', 0.0, 2.0), 'top', dict(title='Saiz mana sesuai?', sub='Ada 3 pilihan.', fs=56)),
   ('step', 2.0, ('J', 2.0, 2.0), 'top', dict(n='5g', title='Mudah dibawa', sub='Muat dalam beg tangan.')),
   ('step', 2.0, ('J', 4.0, 2.0), 'top', dict(n='15g', title='Untuk harian', sub='Sesuai untuk rutin setiap pagi.')),
   ('step', 2.0, ('J', 6.0, 2.0), 'top', dict(n='30g', title='Lebih tahan lama', sub='Untuk pemakaian lebih lama.', fs=40)),
   ('prod', 2.4, ('L', 2.0, 2.4), 'top', dict()),
   ('text', 2.2, ('L', 4.4, 2.2), 'top', dict(title='Formula yang sama', sub='dalam setiap saiz.', fs=46)),
   ('cta', 2.6, ('J', 8.2, 2.6), 'top', dict(l1='Pilih saiz anda.', l2='<span style="font-family:Inter,sans-serif;font-weight:800">5g · 15g · 30g</span>')),
 ]),
 'video9': ('3 Tip Pakai', [
   ('hook', 2.0, ('I', 0.0, 2.0), 'top', dict(title='3 tip pakai tinted moisturiser', sub='supaya hasil nampak sekata.', fs=42)),
   ('prod', 2.2, ('I', 2.0, 2.2), 'top', dict()),
   ('step', 2.0, ('I', 4.2, 1.9), 'top', dict(n=1, title='Kulit bersih', sub='Pakai selepas cuci muka &amp; toner.')),
   ('step', 2.2, ('I', 6.3, 2.2), 'top', dict(n=2, title='Ambil secukupnya', sub='Lapisan nipis lebih mudah sebati.', fs=40)),
   ('step', 2.2, ('I', 8.5, 2.2), 'top', dict(n=3, title='Ulang pakai', sub='jika lama di bawah matahari.')),
   ('bukti', 2.2, None, 'top', dict(title='Kerjasama <span class="g">penyelidikan</span>', sub='CHARMS bekerjasama dengan UTHM sejak 2022.', img='uthm_news.jpg', tag='Berita, Februari 2022')),
   ('cta', 2.6, ('I', 10.7, 2.6), 'top', dict(l1='Rutin pagi lebih mudah.', l2='Cuba hari ini.')),
 ]),
 'video10': ('SPF Dalam Pejabat', [
   ('hook', 2.0, ('M', 8.5, 2.0), 'top', dict(title='Kerja dalam pejabat?', sub='SPF tetap penting.', fs=52)),
   ('text', 2.0, ('M', 10.5, 2.0), 'top', dict(title='UVA boleh menembusi kaca', sub='seperti tingkap pejabat &amp; kereta.', icons=[(SUN, 'UVA')], fs=40)),
   ('text', 2.0, ('M', 12.5, 2.0), 'top', dict(title='Ada <span class="g">PA++++</span>', sub='Perlindungan UVA gred tertinggi.', fs=48)),
   ('prod', 2.2, ('G', 8.0, 2.2), 'top', dict()),
   ('text', 2.2, ('G', 10.2, 2.2), 'top', dict(title='Sekali sapu', sub='', icons=[(DROP, 'Lembap'), (SUN, 'Lindung'), (TINT, 'Tint')], fs=48)),
   ('bukti', 2.2, None, 'top', dict(title='Hasil <span class="g">penyelidikan</span>', sub='Anugerah RISE 2023, UTHM.', img='rise_cert.jpg', tag='Sijil Anugerah RISE 2023')),
   ('cta', 2.8, ('M', 14.5, 2.8), 'top', dict(l1='Lindung setiap hari,', l2='di mana pun anda.')),
 ]),
}

def check_overlaps():
    used = [(c, s, e, 'video1') for c, s, e in USED_V1]
    for vid, (_, scenes) in VIDEOS.items():
        for sc in scenes:
            if sc[2]:
                c, s, d = sc[2]; used.append((c, s, s + d, vid))
                for cut in CUTS.get(c, []):
                    assert not (s < cut < s + d), f'{vid} {c} {s}+{d} spans cut {cut}'
    used.sort()
    for a, b in zip(used, used[1:]):
        if a[0] == b[0]: assert b[1] >= a[2] - 1e-6, f'overlap {a} {b}'
    print('footage: no overlaps, no cuts spanned;', len(used), 'segments')

def make_seg(dst, clip, ss, sd, out):
    speed = sd / out
    vf = [CROP[clip]] if clip in CROP else []
    if speed < 0.97:
        vf += [f'setpts=PTS/{speed:.4f}', 'minterpolate=fps=30:mi_mode=blend']
    if clip in FLIP: vf.append('hflip')
    vf += ['scale=1080:1920:flags=lanczos', f"scale=w='1080*(1+0.06*t/{out})':h=-2:eval=frame:flags=lanczos",
           'crop=1080:1920', 'unsharp=5:5:0.5', 'fps=30', 'format=yuv420p']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(sd), '-i', f'{FT}/{CLIPS[clip]}', '-an',
                    '-vf', ','.join(vf), '-t', str(out), '-c:v', 'libx264', '-crf', '16', '-preset', 'slow',
                    '-movflags', '+faststart', dst], check=True)

FC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
def faces(path):
    cap = cv2.VideoCapture(path); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); out = []
    for f in [2, n // 2, n - 3]:
        cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, im = cap.read()
        if not ok: continue
        g = cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2GRAY)
        for (x, y, w, h) in FC.detectMultiScale(g, 1.05, 4, minSize=(100, 100)):
            out.append((y * 2, (y + h) * 2))
    return out

def auto_pos(path):
    fs = faces(path)
    if not fs: return 'top', fs
    top = min(a for a, b in fs); bot = max(b for a, b in fs)
    if top >= 500: return 'top', fs
    if bot <= 1030: return 'bot', fs
    return 'top', fs  # fallback, flagged in log

def build(vid):
    title, scenes = VIDEOS[vid]
    d = f'{ROOT}/{vid}'
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(f'{d}/compositions'); os.makedirs(f'{d}/assets/footage'); os.makedirs(f'{d}/assets/img')
    for f in ['AGENTS.md', 'CLAUDE.md', 'hyperframes.json', '.gitignore']: shutil.copy(f'{V1}/{f}', d)
    shutil.copytree(f'{V1}/assets/fonts', f'{d}/assets/fonts'); shutil.copytree(f'{V1}/assets/sfx', f'{d}/assets/sfx')
    pk = json.load(open(f'{V1}/package.json')); pk['name'] = vid; json.dump(pk, open(f'{d}/package.json', 'w'), indent=2)
    json.dump({'id': vid, 'name': f'CHARMS Hydra Fresh - {title}'}, open(f'{d}/meta.json', 'w'), indent=2)
    clips, hosts, sfx, log = [], [], [], []
    t = 0.0
    for i, (kind, dur, seg, pos, args) in enumerate(scenes, 1):
        sid = f'{kind}{i}'
        if seg:
            fp = f'{d}/assets/footage/s{i}.mp4'; make_seg(fp, *seg, dur)
            if pos == 'auto':
                pos, fs = auto_pos(fp); log.append(f'  s{i} {seg} faces={fs} -> {pos}')
            if kind == 'cta':
                clips.append(f'<div id="ctabg" class="clip" data-start="{t:.2f}" data-duration="{dur}" data-track-index="6" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,#FBF5EC 0%,#F1E2C6 100%);z-index:1"></div>')
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:150px;top:600px;width:780px;height:1387px;object-fit:cover;border-radius:30px;box-shadow:0 20px 50px rgba(74,50,32,.35);z-index:2"></video>')
            else:
                clips.append(f'<video id="v{i}" class="clip" src="assets/footage/s{i}.mp4" data-start="{t:.2f}" data-duration="{dur}" data-track-index="0" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;z-index:1"></video>')
        if 'img' in args:
            src = f'{IMG}/{args["img"]}'
            shutil.copy(src if os.path.exists(src) else f'{V1}/assets/img/{args["img"]}', f'{d}/assets/img/')
        html, tw, fx = T[kind](sid, 'top' if pos == 'auto' else pos, **args)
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
    check_overlaps()
    for v in (sys.argv[1:] or list(VIDEOS)):
        build(v)
