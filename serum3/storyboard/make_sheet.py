"""Builds sheet.html: one storyboard for the 3 Intelligence Serum conversion videos."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OFF = 'Beli 2 Intelligence Serum 15ml, percuma 1 unit Advance Night Spa 5g.'

# (time, beat, what we see, TEKS, KLIP, BUNYI)
V = [
 ('VIDEO 1/3', '"Kulit Kusam?"', 'Sudut: <b>masalah → penyelesaian</b> · produk: <b>botol serum di tangan (latar orkid)</b> + <b>foto flatlay 2 botol</b> · <b>10.0 saat</b>', [
  ('0.0–2.2s', 'Hook', 'Titisan serum jatuh ke hujung jari (klip tekstur dibingkai emas). Panel kaca emas di atas.', '"CHARMS INTELLIGENCE SERUM · Kulit nampak kusam? · Cuba serum 5% derivatif Vitamin C ini."', 'Video A, saat 0.0–2.2', 'Bunyi titisan asal + sparkle, muzik mula'),
  ('2.2–4.6s', 'Product placement', 'Botol Intelligence Serum diangkat, label jelas, dibingkai dalam safe zone.', '"CHARMS · Intelligence Serum · 5% Derivatif Vitamin C · 2.5% Niacinamide · Cerah · Antioksidan · Daya tahan"', 'Video B, saat 0.0–2.4', 'Shimmer + 3 pop pada cip'),
  ('4.6–6.4s', 'Visual skincare', 'Ilustrasi: kulit kusam (bertompok) → titisan serum → kulit nampak cerah bersinar.', '"Bantu kulit nampak lebih cerah · Dengan penjagaan antioksidan setiap hari. · Kusam · Nampak cerah"', 'Ilustrasi (visual)', 'Whoosh pendek + sparkle'),
  ('6.4–8.2s', 'Offer', 'Latar studio emas + foto flatlay 2 botol serum.', f'"PROMO 12.12 · Beli 2, percuma 1! · {OFF} · Percuma 1 unit Advance Night Spa 5g"', 'Foto flatlay (Drive)', 'Whoosh + pop + ting'),
  ('8.2–10.0s', 'CTA', 'Gambar Beli 2 Percuma 1 di atas, butang checkout bergoyang, botol dipegang di bawah.', '"[Gambar Beli 2 Percuma 1] · [Checkout di bakul kuning] · Beli 2 Serum 15ml, percuma 1 unit Night Spa 5g"', 'Video B, saat 2.4–4.2', 'Pop + ting penutup, muzik pudar'),
 ]),
 ('VIDEO 2/3', '"2 Bahan Aktif"', 'Sudut: <b>edukasi bahan aktif</b> · produk: <b>botol serum di tangan (latar daun)</b> + <b>poster 12.12 Sale 5% Vitamin C</b> · <b>10.6 saat</b>', [
  ('0.0–2.0s', 'Hook', 'Botol diangkat dekat kamera, dibingkai emas.', '"PROMO 12.12 · Serum cerah, 2 bahan aktif · CHARMS Intelligence Serum (15ml)"', 'Video B, saat 4.3–6.3', 'Whoosh pendek + sparkle'),
  ('2.0–4.4s', 'Visual skincare', 'Ilustrasi 2 gelembung bahan aktif: 5% Sodium Ascorbyl Phosphate &amp; 2.5% Niacinamide.', '"Vitamin C + Niacinamide · Dua bahan aktif untuk kulit nampak lebih cerah. · Derivatif Vitamin C · Vitamin B3"', 'Ilustrasi (visual)', '2 pop ikut gelembung'),
  ('4.4–6.8s', 'Demo tekstur', 'Titisan serum jernih atas jari (klip tekstur dibingkai).', '"Tekstur jernih &amp; ringan · Serum · Berseri · Antioksidan"', 'Video A, saat 2.3–4.7', 'Bunyi titisan asal + 3 pop'),
  ('6.8–8.4s', 'Offer + produk', 'Latar studio emas + poster 12.12 Sale (5% Vitamin C).', f'"PROMO 12.12 · Beli 2, percuma 1! · {OFF} · Intelligence Serum 15ml"', 'Poster 12.12 Sale (Drive)', 'Whoosh + pop + ting'),
  ('8.4–10.6s', 'CTA', 'Gambar Beli 2 Percuma 1 di atas, butang checkout, botol dipegang di bawah.', '"[Gambar Beli 2 Percuma 1] · [Checkout di bakul kuning] · Promo 12.12 · beli 2 percuma 1"', 'Video B, saat 6.3–8.5', 'Pop + ting penutup'),
 ]),
 ('VIDEO 3/3', '"Beli 2, Percuma 1"', 'Sudut: <b>tawaran dahulu</b> · produk: <b>botol serum di tangan (latar dinding putih)</b> + <b>poster set Beli 2 + Night Spa</b> · <b>10.8 saat</b>', [
  ('0.0–2.0s', 'Hook', 'Terus buka dengan tawaran + ikon hadiah atas klip botol.', '"PROMO 12.12 · Beli 2, percuma 1! · Beli 2 Serum 15ml, percuma 1 unit Advance Night Spa 5g"', 'Video B, saat 8.6–10.6', 'Whoosh + pop'),
  ('2.0–4.0s', 'Product placement', 'Latar studio emas + poster 2 botol serum + 1 balang Night Spa (FREE).', f'"PROMO 12.12 · Serum + Night Spa · {OFF} · 2 × Serum 15ml + 1 unit Night Spa 5g"', 'Poster Beli 2 (Drive)', 'Shimmer + pop'),
  ('4.0–5.8s', 'Visual skincare', 'Ilustrasi perisai antioksidan: radikal bebas ditepis di atas lapisan kulit.', '"Penjagaan antioksidan · Bantu sokong daya tahan kulit. · Radikal bebas · KULIT"', 'Ilustrasi (visual)', 'Whoosh pendek + sparkle'),
  ('5.8–8.8s', 'Demo', 'Titisan serum terakhir + sapuan di jari (klip tekstur dibingkai).', '"Kulit nampak lebih berseri · 5% derivatif Vitamin C + 2.5% Niacinamide."', 'Video A, saat 5.0–8.0', 'Bunyi titisan asal + klik lembut'),
  ('8.8–10.8s', 'CTA', 'Gambar Beli 2 Percuma 1 di atas, butang checkout, botol dipegang di bawah.', '"[Gambar Beli 2 Percuma 1] · [Checkout di bakul kuning] · Serum 15ml + 1 unit Night Spa 5g"', 'Video B, saat 10.6–12.6', 'Pop + ting penutup'),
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
<div class="intro">CHARMS · 9:16 (1080×1920) · ±10 saat setiap video · Matlamat: <b>conversion</b> (Promo 12.12: beli 2 Serum 15ml, percuma 1 unit Advance Night Spa 5g → checkout di bakul kuning) · Gaya DNA CHARMS sesi lepas: panel "kaca emas", SFX lembut · font baharu Cormorant Garamond + Montserrat.<br>
Struktur: Hook → Product placement → Visual skincare → Offer → CTA · Garis putus-putus hijau = safe zone TikTok/Reels · Kawasan merah = ruang kapsyen &amp; butang app (tiada teks/produk di sini) · Klip dibingkai emas supaya produk &amp; titisan sentiasa dalam safe zone.</div>
{sections}
<div class="bot"><div>
<h3>Pelan footage: tiada saat berulang</h3>
<table><tr><th>Sumber</th><th>Video 1</th><th>Video 2</th><th>Video 3</th></tr>
<tr><td><b>Video A</b> (8.2s) · titisan serum ke jari</td><td>0.0–2.2</td><td>2.3–4.7</td><td>5.0–8.0</td></tr>
<tr><td><b>Video B</b> (13.0s) · botol serum di tangan</td><td>0.0–4.2</td><td>4.3–8.5</td><td>8.6–12.6</td></tr>
<tr><td><b>Gambar produk</b> (product placement)</td><td>Foto flatlay 2 botol</td><td>Poster 12.12 Sale 5% Vit C</td><td>Poster Beli 2 + Night Spa</td></tr>
<tr><td><b>Visual skincare</b></td><td>Kusam → nampak cerah</td><td>2 bahan aktif (5% + 2.5%)</td><td>Perisai antioksidan</td></tr>
</table>
<div class="box" style="margin-top:20px"><b>Kenapa ada visual studio:</b> footage asal hanya 21.2 saat (8.2s + 13.0s). Untuk 3 video × 10s tanpa ulang saat, setiap video guna ±6.5–7s footage + 2 babak studio (ilustrasi skincare &amp; gambar produk).<br>
<b>Product placement:</b> setiap video guna bahagian botol yang berbeza (V1 latar orkid · V2 latar daun · V3 latar dinding putih) + gambar produk yang berbeza.<br>
<b>Tawaran (disahkan anda):</b> PROMO 12.12 BELI 2 PERCUMA 1 · Beli 2 Serum 15ml, percuma Advance Night Spa 5g (1 unit).</div>
</div><div>
<h3>DNA CHARMS &amp; teknikal</h3>
<div class="box"><b>Font baharu (khas Intelligence Serum):</b> Cormorant Garamond (tajuk, italik emas) + Montserrat (ayat) · <b>Warna:</b> emas #D9A441 · krim #FFF7E8 · coklat #2A1A0C<br>
<b>Gerak:</b> panel naik lembut 0.45s, ease-out, cip "pop" · <b>Audio:</b> muzik latar elegan bebas royalti (−20 dB), bunyi titisan asal Video A dikekalkan, SFX lembut (whoosh, pop, sparkle, ting) setiap kali teks/visual masuk<br>
<b>Kualiti:</b> Video B 360×640 &amp; Video A 848×848 di-upscale ke 1080×1920 + penajaman ringan; render H.264 30fps, −14 LUFS</div>
<div class="box warn"><b>Keputusan anda (dah dimasukkan):</b><br>
1. <b>Lagu Video B dibuang.</b> Diganti muzik latar asli bebas royalti (dicipta khas, tiada hak cipta pihak lain).<br>
2. <b>Teks Inggeris Video A ditutup &amp; ditulis semula dalam BM:</b> "Anti-aging" → <b>Anti-penuaan</b> · "High Hydration" → <b>Hidrasi tinggi</b> · "Performance Ingredient" → <b>Bahan aktif berprestasi tinggi</b>. Logo "CHARMS" dikekalkan.<br>
3. <b>Tuntutan</b> diluluskan.<br>
4. <b>CTA:</b> "Checkout di bakul kuning" dalam ketiga-tiga video.<br>5. <b>Babak penutup:</b> botol dipegang + gambar Beli 2 Percuma 1 di atasnya (permintaan anda).</div>
</div></div>
</body></html>'''
open(f'{HERE}/sheet.html', 'w').write(html)
