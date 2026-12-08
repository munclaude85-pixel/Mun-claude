"""Builds sheet.html: one storyboard for the 3 Promotion 12.12 videos."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

# (time, beat, what we see, TEKS, KLIP, BUNYI)
V = [
 ('VIDEO 1/3', '"Beli 2, Percuma 1"', 'Hydra Fresh Tinted Moisturiser · produk: <b>kotak Hydra Fresh</b> (Promo2) · <b>10.8 saat</b> · fokus: tawaran', [
  ('0.0–2.0s', 'Hook', 'Terus buka dengan tawaran. Panel kaca emas di atas, wajah bebas.', '"PROMOSI 12.12 · Beli 2, percuma 1! · Hydra Fresh Tinted Moisturiser"', 'Promo2, saat 0.0–2.0', 'Whoosh + pop (muzik mula)'),
  ('2.0–4.0s', 'Product placement', 'Kotak Hydra Fresh diangkat. Klip dibingkai (inset emas) supaya kotak berada dalam safe zone.', '"CHARMS · Hydra Fresh · Tinted Moisturiser · SPF50+ PA++++ · Lembap · Lindung · Tint"', 'Promo2, saat 2.6–4.6', 'Shimmer + 3 pop pada cip'),
  ('4.0–6.0s', 'Solution', 'Ikon skincare: titisan (lembap), matahari (SPF), bulatan tona (tint).', '"1 balang, 3 fungsi · Lembap · SPF50+ · Tint"', 'Promo2, saat 4.8–6.8', '3× pop lembut, satu bagi setiap ikon'),
  ('6.0–8.2s', 'Offer', 'Latar studio emas. Poster promosi 2 balang + 1 FREE masuk sebagai kad.', '"PROMOSI 12.12 · Beli 2, dapat 1 lagi percuma · Sempena promosi 12.12. · Beli 2 · Percuma 1"', 'Poster promosi (Drive) – tiada footage', 'Whoosh pendek + pop + sparkle'),
  ('8.2–10.8s', 'CTA', 'Panel CTA + butang bakul kuning bergoyang.', '"Sempena 12.12, jangan terlepas. · [Tekan bakul kuning sekarang] · Tawaran 12.12 sahaja."', 'Promo2, saat 7.2–9.8', 'Pop + ting penutup, muzik pudar'),
 ]),
 ('VIDEO 2/3', '"Memandu Waktu Siang"', 'Hydra Fresh Tinted Moisturiser · produk: <b>balang Hydra Fresh</b> (Promo4) · <b>12.9 saat</b> · fokus: SPF + bukti', [
  ('0.0–2.0s', 'Hook', 'Situasi dalam kereta: relate dengan penonton yang memandu.', '"PROMOSI 12.12 · Selalu memandu waktu siang? · Kulit tetap perlukan perlindungan."', 'Promo4, saat 0.0–2.0', 'Whoosh + pop'),
  ('2.0–4.0s', 'Product placement', 'Balang Hydra Fresh diangkat dekat wajah, label jelas (klip di-flip).', '"CHARMS · Hydra Fresh · Tinted Moisturiser · SPF50+ PA++++ · Lembap · Lindung · Tint"', 'Promo4, saat 2.0–4.0', 'Shimmer + pop'),
  ('4.0–6.2s', 'Evidence', 'Latar studio. Laporan ujian SPF + graf transmisi UV masuk sebagai kad.', '"SPF50+ PA++++ diuji · Ada laporan ujian SPF &amp; data transmisi UV."', 'Laporan SPF + graf UV (sesi lepas)', 'Whoosh pendek + 2 bunyi kertas'),
  ('6.2–8.4s', 'Benefit', 'Teks manfaat, balang masih kelihatan dalam tangan.', '"Lindung UVA &amp; UVB · Sambil melembapkan dan memberi tint."', 'Promo4, saat 4.6–6.8', 'Klik lembut'),
  ('8.4–10.4s', 'Offer', 'Ikon hadiah + tawaran.', '"PROMOSI 12.12 · Beli 2, percuma 1 · Hydra Fresh Tinted Moisturiser"', 'Promo4, saat 7.2–9.2', 'Pop + sparkle'),
  ('10.4–12.9s', 'CTA', 'Panel CTA + butang bakul kuning.', '"Sedia untuk 12.12? · [Tekan bakul kuning sekarang] · Tengok harga promosi dulu."', 'Promo4, saat 10.5–13.0', 'Pop + ting penutup'),
 ]),
 ('VIDEO 3/3', '"Rutin Malam"', 'Advance Night Spa · produk: <b>kotak Advance Night Spa</b> (Promo5) · <b>11.2 saat</b> · fokus: rutin malam + halal', [
  ('0.0–2.0s', 'Hook', 'Lokasi luar rumah. Soalan hook: dari rutin siang ke rutin malam.', '"PROMOSI 12.12 · Siang dah jaga, malam pula? · Rutin malam yang ringkas."', 'Promo5, saat 0.0–2.0', 'Whoosh + pop'),
  ('2.0–4.2s', 'Solution', 'Ikon skincare: bulan (malam), perisai (barrier), titisan (selesa).', '"Penjagaan waktu malam · Hidrasi malam · Sokong barrier · Kulit selesa"', 'Promo5, saat 2.0–4.2', '3× pop lembut'),
  ('4.2–6.4s', 'Ingredients + halal', 'Latar studio. Grid bahan (dari katalog) + Sijil Halal yang menyenaraikan Advance Night Spa.', '"Apa di dalamnya? · Antara bahan dalam formula: · Tripeptide-56 · Niacinamide · Sodium Hyaluronate · Allantoin · Sijil Halal Malaysia"', 'Sijil halal (sesi lepas) – tiada footage', '4× pop + whoosh pendek'),
  ('6.4–8.4s', 'Product placement', 'Kotak Advance Night Spa, klip dibingkai supaya kotak dalam safe zone.', '"CHARMS · Advance Night Spa · Penjagaan malam · Tripeptide-56 · Hidrasi · Barrier · Selesa"', 'Promo5, saat 4.8–6.8', 'Shimmer + pop'),
  ('8.4–11.2s', 'CTA', 'Panel CTA + butang bakul kuning.', '"Promosi 12.12: rutin malam lebih mudah. · [Tekan bakul kuning sekarang] · Semak harga promosi 12.12."', 'Promo5, saat 7.2–10.0', 'Pop + ting penutup'),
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
                 f'<div class="row" style="grid-template-columns:repeat(6,1fr)">' + ''.join(card(v, i, r) for i, r in enumerate(rows, 1)) + '</div>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cinzel';src:url('assets/fonts/Cinzel.ttf')}}
@font-face{{font-family:'InterV';src:url('assets/fonts/Inter.ttf');font-weight:100 900}}
body{{margin:0;background:#FBF5EC;font-family:'InterV',sans-serif;color:#2A1A0C;padding:44px 50px}}
h1{{font-family:Cinzel;font-size:58px;margin:0 0 10px;color:#3A2410}} h1 span{{color:#B8862B}}
.intro{{font-size:25px;line-height:1.45;color:#6A5440;margin-bottom:10px}}
h2{{font-family:Cinzel;font-size:40px;margin:40px 0 4px;color:#3A2410;border-top:4px solid #B8862B;padding-top:22px}} h2 span{{color:#B8862B}}
.meta{{font-size:24px;color:#6A5440;margin-bottom:18px}}
.row{{display:grid;gap:20px}}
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
<h1>Storyboard <span>Promotion 12.12</span> · 3 Video Conversion</h1>
<div class="intro">CHARMS · 9:16 (1080×1920) · 10–13 saat setiap video · Matlamat: <b>conversion</b> (tawaran 12.12 → tekan bakul kuning) · Gaya DNA CHARMS sesi lepas: panel "kaca emas", Playfair + Inter, SFX lembut.<br>
Struktur: Hook → Product placement → Solution/Evidence → Offer → CTA · Garis putus-putus hijau = safe zone TikTok/Reels · Kawasan merah = ruang kapsyen &amp; butang app (tiada teks/produk di sini) · Semua footage di-flip supaya label produk tidak terbalik.</div>
{sections}
<div class="bot"><div>
<h3>Pelan footage: tiada saat berulang</h3>
<table><tr><th>Sumber</th><th>Video 1</th><th>Video 2</th><th>Video 3</th><th>Tak guna</th></tr>
<tr><td><b>Promo2</b> (9.8s) · kotak Hydra Fresh</td><td>0.0–2.0 · 2.6–4.6 · 4.8–6.8 · 7.2–9.8</td><td>–</td><td>–</td><td>2.0–2.6 · 4.6–4.8 · 6.8–7.2</td></tr>
<tr><td><b>Promo4</b> (13.0s) · balang Hydra Fresh</td><td>–</td><td>0.0–4.0 · 4.6–6.8 · 7.2–9.2 · 10.5–13.0</td><td>–</td><td>4.0–4.6 · 6.8–7.2 · 9.2–10.5</td></tr>
<tr><td><b>Promo5</b> (10.1s) · kotak Advance Night Spa</td><td>–</td><td>–</td><td>0.0–4.2 · 4.8–6.8 · 7.2–10.0</td><td>4.2–4.8 · 6.8–7.2</td></tr>
<tr><td><b>Visual rujukan</b></td><td>Poster promosi 2+1</td><td>Laporan SPF · graf UV</td><td>Grid bahan · Sijil Halal</td><td>Setiap visual sekali sahaja</td></tr>
</table>
<div class="box" style="margin-top:20px"><b>Product placement:</b> V1 kotak Hydra Fresh · V2 balang Hydra Fresh · V3 kotak Advance Night Spa (3 footage produk berbeza).<br>
<b>Mesej + produk:</b> setiap video sebut "Promosi 12.12" + nama produk + butang "Tekan bakul kuning sekarang".</div>
</div><div>
<h3>DNA CHARMS &amp; teknikal</h3>
<div class="box"><b>Font:</b> Playfair Display (tajuk, italik emas) + Inter (ayat) · <b>Warna:</b> emas #D9A441 · krim #FFF7E8 · coklat #2A1A0C<br>
<b>Gerak:</b> panel naik lembut 0.45s, ease-out, cip "pop" · <b>Audio:</b> suara asal dimatikan (seperti video Hydra Fresh), muzik ceria bebas royalti + SFX (whoosh, pop, sparkle, klik), −14 LUFS<br>
<b>Kualiti:</b> footage asal 360×640 akan di-upscale ke 1080×1920 + penajaman ringan; render H.264 30fps</div>
<div class="box warn"><b>Perlu keputusan anda:</b><br>
1. <b>Terma tawaran:</b> saya guna "Beli 2, percuma 1" berdasarkan poster. Betul? Saiz balang percuma (poster nampak lebih kecil), harga dan tarikh promosi (12.12 sahaja atau beberapa hari)?<br>
2. <b>Promo5 ialah kotak Advance Night Spa</b>, bukan Hydra Fresh. Adakah Night Spa termasuk dalam promosi 12.12? Jika tidak, Video 3 boleh guna teks "harga istimewa" atau tawaran lain yang anda beri.<br>
3. <b>Suara:</b> ikut DNA lepas, suara asal dimatikan. Mahu kekalkan suara anda? (Perlu transkrip: model transkripsi disekat rangkaian di sini, jadi saya perlukan skrip/apa yang disebut.)<br>
4. <b>Footage 360×640</b> (WhatsApp). Fail asal dari telefon akan jadi lebih tajam.<br>
5. Tuntutan diambil dari katalog &amp; laporan sesi lepas: SPF50+ PA++++ (laporan DAISO), bahan Night Spa ikut senarai ingredients.</div>
</div></div>
</body></html>'''
open(f'{HERE}/sheet.html', 'w').write(html)
