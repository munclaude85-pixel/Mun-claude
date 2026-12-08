"""Builds sheet.html: one storyboard for the 3 Intelligence Serum conversion videos."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OFF = 'Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g.'

# (time, beat, what we see, TEKS, KLIP, BUNYI)
V = [
 ('VIDEO 1/3', '"Kulit Kusam?"', 'Tema <b>champagne</b> · produk: <b>foto flatlay 2 botol</b> + poster Beli 2 Percuma 1 · <b>10.0 saat</b>', [
  ('0.0–2.2s', 'Hook', 'Makro titisan serum skrin penuh. Tajuk editorial terus atas latar cream, tiada kotak.', '"INTELLIGENCE SERUM · Kulit nampak kusam? · Cuba serum 5% Vitamin C ini. · ANTI-PENUAAN"', 'Video A, saat 0.0–2.2', 'Titisan asal + sparkle, muzik mula'),
  ('2.2–4.6s', 'Product placement', 'Foto flatlay 2 botol, zum perlahan + sinar cahaya emas + kilauan. Tajuk di ruang espresso atas.', '"CHARMS · Intelligence Serum · 5% Derivatif Vitamin C · 2.5% Niacinamide · CERAH · ANTIOKSIDAN · DAYA TAHAN"', 'Foto flatlay (Drive)', 'Whoosh lembut + shimmer'),
  ('4.6–6.4s', 'Visual skincare', 'Ilustrasi kulit kusam → titisan → nampak cerah, latar champagne.', '"HASIL · Bantu kulit nampak lebih cerah · Dengan penjagaan antioksidan setiap hari."', 'Ilustrasi (visual)', 'Sparkle'),
  ('6.4–10.0s', 'Offer + CTA', 'Tajuk besar, poster Beli 2 Percuma 1 terapung, butang bakul kuning berdenyut.', '"PROMO 12.12 · Beli 2, percuma 1! · Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g. · [Checkout di bakul kuning]"', 'Poster Beli 2 (Drive)', 'Whoosh + pop + ting, muzik pudar'),
 ]),
 ('VIDEO 2/3', '"2 Bahan Aktif"', 'Tema <b>espresso emas</b> · produk: <b>poster 12.12 Sale (botol atas podium)</b> + poster Beli 2 Percuma 1 · <b>10.6 saat</b>', [
  ('0.0–2.0s', 'Hook + produk', 'Poster 12.12 Sale terapung, sinar cahaya berputar, tajuk editorial di atas.', '"CHARMS INTELLIGENCE SERUM · Serum cerah, 2 bahan aktif · SERUM 15ML · PROMO 12.12"', 'Poster 12.12 Sale (Drive)', 'Whoosh + sparkle'),
  ('2.0–4.4s', 'Visual skincare', 'Angka emas gergasi 5% dan 2.5% muncul satu demi satu, garis emas halus.', '"DUA BAHAN AKTIF · 5% Sodium Ascorbyl Phosphate · Derivatif Vitamin C · 2.5% Niacinamide · Vitamin B3 · Untuk kulit nampak lebih cerah."', 'Grafik (visual)', '2 pop ikut angka'),
  ('4.4–6.8s', 'Demo tekstur', 'Makro titisan serum skrin penuh.', '"TEKSTUR · Jernih &amp; ringan · Dengan penjagaan antioksidan. · SERUM · BERSERI · ANTIOKSIDAN · HIDRASI TINGGI"', 'Video A, saat 2.3–4.7', 'Titisan asal + klik'),
  ('6.8–10.6s', 'Offer + CTA', 'Latar espresso + sinar, poster Beli 2 Percuma 1, butang bakul kuning.', '"PROMO 12.12 · Beli 2, percuma 1! · Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g. · [Checkout di bakul kuning]"', 'Poster Beli 2 (Drive)', 'Whoosh + pop + ting'),
 ]),
 ('VIDEO 3/3', '"Beli 2, Percuma 1"', 'Tema <b>merah tawaran</b> · produk: <b>poster set Beli 2 + Night Spa</b> · <b>10.8 saat</b>', [
  ('0.0–2.0s', 'Hook', 'Tipografi kinetik "BELI 2 / PERCUMA 1" besar, ikon hadiah melantun, sinar berputar.', '"PROMO 12.12 · BELI 2 · PERCUMA 1 · Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g."', '–', 'Impact + pop'),
  ('2.0–4.0s', 'Product placement', 'Poster set (2 serum + 1 Night Spa) terapung dengan zum perlahan.', '"PROMO 12.12 · Beli 2 Serum 15ml, percuma Advance Night Spa 5g · 2 × SERUM 15ML · PERCUMA 1 UNIT"', 'Poster Beli 2 (Drive)', 'Whoosh + shimmer'),
  ('4.0–5.8s', 'Visual skincare', 'Ilustrasi perisai antioksidan atas lapisan kulit, latar merah.', '"PERLINDUNGAN · Penjagaan antioksidan · Bantu sokong daya tahan kulit."', 'Ilustrasi (visual)', 'Sparkle'),
  ('5.8–8.8s', 'Demo', 'Makro titisan serum terakhir skrin penuh.', '"GLOW · Kulit nampak lebih berseri · 5% Vitamin C + 2.5% Niacinamide · BAHAN BERPRESTASI TINGGI"', 'Video A, saat 5.0–8.0', 'Titisan asal + klik'),
  ('8.8–10.8s', 'CTA', 'Kad penutup merah: "Jangan terlepas!" + butang bakul kuning besar berdenyut.', '"PROMO 12.12 · Jangan terlepas! · Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g. · [Checkout di bakul kuning]"', '–', 'Pop + ting penutup'),
 ]),
]


def card(v, i, row):
    t, beat, see, teks, klip, bunyi = row
    return (f'<div class="c"><img src="out/v{v}f{i}_guide.png"><div class="n">{i} · {t} · {beat}</div><div class="d">{see}</div>'
            f'<div class="l">TEKS</div><div class="d">{teks}</div><div class="l">KLIP</div><div class="d">{klip}</div>'
            f'<div class="l">BUNYI</div><div class="d">{bunyi}</div></div>')


sections = ''
for v, (lab, title, meta, rows) in enumerate(V, 1):
    sections += (f'<h2>{lab}: <span>{title}</span></h2><div class="meta">{meta}</div>'
                 f'<div class="row">' + ''.join(card(v, i, r) for i, r in enumerate(rows, 1)) + '</div>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf')}}
@font-face{{font-family:'InterV';src:url('assets/fonts/Inter.ttf');font-weight:100 900}}
body{{margin:0;background:#FBF5EC;font-family:'InterV',sans-serif;color:#2A1A0C;padding:44px 50px}}
h1{{font-family:Cinzel;font-size:58px;margin:0 0 10px;color:#3A2410}} h1 span{{color:#B8862B}}
.intro{{font-size:25px;line-height:1.45;color:#6A5440;margin-bottom:10px}}
h2{{font-family:Cinzel;font-size:40px;margin:40px 0 4px;color:#3A2410;border-top:4px solid #B8862B;padding-top:22px}} h2 span{{color:#B8862B}}
.meta{{font-size:24px;color:#6A5440;margin-bottom:18px}}
.row{{display:grid;gap:20px;grid-template-columns:repeat(5,1fr)}}
.c{{background:#fff;border-radius:16px;padding:14px;box-shadow:0 4px 14px rgba(0,0,0,.06);border-top:6px solid #B8862B}}
.c img{{width:100%;border-radius:10px;display:block}}
.n{{font-family:Cinzel;font-weight:700;color:#B8862B;font-size:23px;margin:12px 0 6px}}
.l{{font-size:15px;font-weight:800;color:#B8862B;letter-spacing:.08em;margin-top:9px}}
.d{{font-size:19px;line-height:1.38}}
.bot{{display:grid;grid-template-columns:1.25fr 1fr;gap:34px;margin-top:44px}}
h3{{font-family:Cinzel;font-size:34px;color:#B8862B;margin:0 0 14px}}
table{{width:100%;border-collapse:collapse;font-size:21px;background:#fff}}
th{{background:#B8862B;color:#fff;text-align:left;padding:10px 12px}} td{{padding:9px 12px;border-bottom:1px solid #eee;vertical-align:top}}
.box{{background:#fff;border-radius:14px;padding:20px 24px;font-size:21px;line-height:1.5}}
.box b{{color:#8A5A1A}}
.warn{{background:#FCEFE6;border-left:6px solid #D2693A;margin-top:20px}}
.warn b{{color:#B0461A}}
</style></head><body>
<h1>Storyboard <span>Intelligence Serum</span> · 3 Video Conversion</h1>
<div class="intro">CHARMS · 9:16 (1080×1920) · ±10 saat setiap video · Matlamat: <b>conversion</b> (Promo 12.12: beli 2 Serum 15ml, percuma 1 unit Advance Night Spa 5g → checkout di bakul kuning) · SFX lembut · font baharu Cormorant Garamond + Montserrat.<br>
Reka bentuk baharu "Editorial Luxe" (tiada kotak) · tema: V1 champagne · V2 espresso · V3 merah · Garis putus-putus hijau = safe zone TikTok/Reels · Kawasan merah = ruang kapsyen &amp; butang app (tiada teks/produk di sini)</div>
{sections}
<div class="bot"><div>
<h3>Pelan footage: tiada saat berulang</h3>
<table><tr><th>Sumber</th><th>Video 1</th><th>Video 2</th><th>Video 3</th></tr>
<tr><td><b>Video A</b> (8.2s) · makro titisan serum</td><td>0.0–2.2</td><td>2.3–4.7</td><td>5.0–8.0</td></tr>
<tr><td><b>Video B</b> (botol dipegang)</td><td colspan="3">Tidak digunakan (permintaan anda)</td></tr>
<tr><td><b>Gambar produk</b></td><td>Foto flatlay</td><td>Poster 12.12 Sale</td><td>Poster set Beli 2</td></tr>
<tr><td><b>Tema warna</b></td><td>Champagne</td><td>Espresso emas</td><td>Merah tawaran</td></tr>
</table>
<div class="box" style="margin-top:20px"><b>Reka bentuk baharu "Editorial Luxe":</b> tiada kotak/panel. Tajuk besar terus atas visual, garis emas halus, label huruf jarang. Setiap video ada tema warna sendiri (sama dengan cover).<br><b>Shot botol dipegang dibuang.</b> Produk ditunjuk melalui gambar produk asli dengan zum perlahan, sinar cahaya &amp; kilauan.<br><b>Tawaran:</b> PROMO 12.12 · Beli 2 Serum 15ml, percuma Advance Night Spa 5g (1 unit).</div>
</div><div>
<h3>DNA CHARMS &amp; teknikal</h3>
<div class="box"><b>Font baharu (khas Intelligence Serum):</b> Cormorant Garamond (tajuk, italik emas) + Montserrat (ayat) · <b>Warna:</b> emas #D9A441 · champagne #F8E6C2 · espresso #2A1A0C · merah #7A0F22<br>
<b>Gerak:</b> tajuk muncul lembut huruf demi baris, garis emas melebar, zum perlahan pada gambar, sinar cahaya &amp; kilauan, butang bakul kuning berdenyut · <b>Audio:</b> muzik latar elegan bebas royalti (−20 dB), bunyi titisan asal Video A dikekalkan, SFX lembut (whoosh, pop, sparkle, ting) setiap kali teks/visual masuk<br>
<b>Kualiti:</b> Video A 848×848 di-upscale ke 1080×1920 + penajaman ringan; render H.264 30fps, −14 LUFS</div>
<div class="box warn"><b>Keputusan anda (dah dimasukkan):</b><br>
1. <b>Lagu Video B dibuang.</b> Diganti muzik latar asli bebas royalti (dicipta khas, tiada hak cipta pihak lain).<br>
2. <b>Teks Inggeris Video A ditutup &amp; ditulis semula dalam BM:</b> "Anti-aging" → <b>Anti-penuaan</b> · "High Hydration" → <b>Hidrasi tinggi</b> · "Performance Ingredient" → <b>Bahan aktif berprestasi tinggi</b>. Logo "CHARMS" dikekalkan.<br>
3. <b>Tuntutan</b> diluluskan.<br>
4. <b>CTA:</b> "Checkout di bakul kuning" dalam ketiga-tiga video.<br>5. <b>Shot botol dipegang dibuang sepenuhnya</b> &amp; reka bentuk kotak diganti gaya editorial baharu (permintaan anda).</div>
</div></div>
</body></html>'''
open(f'{HERE}/sheet.html', 'w').write(html)
