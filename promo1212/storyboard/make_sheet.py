"""Builds sheet.html: one storyboard for the 3 Promotion 12.12 videos."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

# (time, beat, what we see, TEKS, KLIP, BUNYI)
V = [
 ('VIDEO 1/3', '"Beli 2, Percuma 1"', 'Hydra Fresh Tinted Moisturiser · produk: <b>kotak Hydra Fresh</b> (Promo2) · <b>10.6 saat</b> · suara asal Promo2 penuh (0.0–9.8) + 0.8s penutup', [
  ('0.0–2.0s', 'Hook', 'Terus buka dengan tawaran. Panel kaca emas di atas, wajah bebas.', '"PROMOSI 12.12 · Beli 2, percuma 1! · Beli 2 Hydra Fresh 30g, percuma 5g."', 'Promo2, saat 0.0–2.0 (suara)', 'Whoosh + pop, muzik mula perlahan'),
  ('2.0–4.0s', 'Product placement', 'Kotak Hydra Fresh diangkat. Klip dibingkai (inset emas) supaya kotak dalam safe zone.', '"CHARMS · Hydra Fresh · Tinted Moisturiser · SPF50+ PA++++ · Lembap · Lindung · Tint"', 'Promo2, saat 2.0–4.0 (suara)', 'Shimmer + 3 pop pada cip'),
  ('4.0–6.0s', 'Solution', 'Ikon skincare: titisan (lembap), matahari (SPF), bulatan tona (tint). Potong pada jeda 5.7–6.3s.', '"1 balang, 3 fungsi · Lembap · SPF50+ · Tint"', 'Promo2, saat 4.0–6.0 (suara)', '3× pop lembut'),
  ('6.0–8.0s', 'Offer', 'Latar studio emas + poster 2 balang + 1 FREE. Suara anda terus berjalan di bawah visual.', '"PROMOSI 12.12 · Beli 2 × 30g, percuma 5g · Hydra Fresh Tinted Moisturiser · Beli 2 (30g) · Percuma 1 (5g)"', 'Poster promosi (visual) + suara Promo2 6.0–8.0', 'Whoosh pendek + pop + sparkle'),
  ('8.0–10.6s', 'CTA', 'Panel CTA + butang bakul kuning bergoyang. Frame akhir ditahan 0.8s.', '"Jom masuk LIVE Cik Mun atau tengok bakul kuning. · [Tekan bakul kuning sekarang] · Promosi 12.12 · harga penjimatan."', 'Promo2, saat 8.0–9.8 (suara) + tahan', 'Pop + ting penutup, muzik pudar'),
 ]),
 ('VIDEO 2/3', '"Promo Dah Berlangsung"', 'Hydra Fresh Tinted Moisturiser · produk: <b>balang Hydra Fresh</b> (Promo4) · <b>13.0 saat</b> · suara asal Promo4 penuh (0.0–13.0)', [
  ('0.0–2.0s', 'Hook', 'Buka dengan promo, selari dengan suara "Buy 2 free 1".', '"PROMOSI 12.12 · Promo 12.12 dah berlangsung! · Hydra Fresh dengan harga penjimatan."', 'Promo4, saat 0.0–2.0 (suara)', 'Whoosh + pop'),
  ('2.0–4.0s', 'Product placement', 'Balang Hydra Fresh diangkat dekat wajah, label jelas (klip di-flip).', '"CHARMS · Hydra Fresh · Tinted Moisturiser · SPF50+ PA++++ · Lembap · Lindung · Tint"', 'Promo4, saat 2.0–4.0 (suara)', 'Shimmer + pop'),
  ('4.0–5.8s', 'Visual skincare', 'Latar studio. Ilustrasi UV: sinar matahari dihalang perisai di atas lapisan kulit. Suara terus berjalan; kembali ke wajah pada jeda 5.5–6.0s.', '"SPF50+ PA++++ · Bantu lindungi kulit daripada UVA &amp; UVB. · UVA · UVB · KULIT"', 'Ilustrasi UV (visual) + suara Promo4 4.0–5.8', 'Whoosh pendek + shimmer apabila perisai muncul'),
  ('5.8–8.2s', 'Benefit', 'Teks manfaat tint, balang masih kelihatan dalam tangan.', '"Tona kulit nampak sekata · Dengan warna tint semula jadi."', 'Promo4, saat 5.8–8.2 (suara)', 'Klik lembut'),
  ('8.2–10.4s', 'Offer', 'Ikon hadiah + tawaran. Masuk pada jeda 8.0–8.5s.', '"PROMOSI 12.12 · Beli 2, percuma 1 · Beli 2 × 30g · Percuma 1 × 5g"', 'Promo4, saat 8.2–10.4 (suara)', 'Pop + sparkle'),
  ('10.4–13.0s', 'CTA', 'Panel CTA + butang bakul kuning.', '"Beli 2 Hydra Fresh, percuma 1. · [Tekan bakul kuning sekarang] · Sementara stok masih ada."', 'Promo4, saat 10.4–13.0 (suara)', 'Pop + ting penutup'),
 ]),
 ('VIDEO 3/3', '"Diskaun + Hadiah"', 'Advance Night Spa · produk: <b>kotak Advance Night Spa</b> (Promo5) · <b>10.8 saat</b> · suara asal Promo5 penuh (0.0–10.1) + 0.7s penutup', [
  ('0.0–2.7s', 'Hook', 'Lokasi luar rumah. Hook diskaun + hadiah, selari dengan suara.', '"PROMOSI 12.12 · Diskaun 12.12, ada hadiah! · Termasuk Advance Night Spa."', 'Promo5, saat 0.0–2.7 (suara)', 'Whoosh + pop'),
  ('2.7–4.2s', 'Solution', 'Ikon skincare: bulan (malam), perisai (barrier), titisan (selesa).', '"Penjagaan waktu malam · Hidrasi malam · Sokong barrier · Kulit selesa"', 'Promo5, saat 2.7–4.2 (suara)', '3× pop lembut'),
  ('4.2–6.75s', 'Product placement', 'Kotak Advance Night Spa diangkat, klip dibingkai supaya kotak dalam safe zone.', '"CHARMS · Advance Night Spa · Penjagaan malam · Tripeptide-56 · Hidrasi · Barrier · Selesa"', 'Promo5, saat 4.2–6.75 (suara)', 'Shimmer + pop'),
  ('6.75–8.6s', 'Offer', 'Latar studio emas + poster promosi Advance Night Spa (2 balang + 1 FREE). Suara terus berjalan.', '"PROMOSI 12.12 · Beli 2 × 15g, percuma 5g · Advance Night Spa · Beli 2 (15g) · Percuma 1 (5g)"', 'Poster promosi Night Spa (Drive) + suara Promo5 6.75–8.6', 'Whoosh pendek + pop + sparkle'),
  ('8.6–10.8s', 'CTA', 'Panel CTA + butang LIVE (merah). Frame akhir ditahan 0.7s.', '"Nak harga runtuh? Jom masuk LIVE Cik Mun. · [Masuk LIVE sekarang] · Sementara stok masih ada."', 'Promo5, saat 8.6–10.1 (suara) + tahan', 'Pop + ting penutup'),
 ]),
]

CAPL = {1: 'Korang, kita dah promo <b>12.12!</b> Untuk siapa yang nak beli <b>CHARMS</b> dengan harga <b>penjimatan,</b> jom masuk <b>LIVE</b> <b>Cik Mun</b> sekarang ataupun tengok dekat <b>bakul kuning.</b>', 2: '<b>Buy 2 free 1!</b> Promo <b>12.12</b> dah berlangsung tau korang. Untuk yang dapatkan <b>Hydra Tinted</b> dengan harga <b>penjimatan,</b> tengok dekat <b>bakul kuning</b> sementara stok masih ada.', 3: 'Korang cuba tengok, <b>diskaun</b> semuanya, ada <b>gift.</b> Jadi kalau korang nak <b>harga runtuh,</b> jom masuk <b>LIVE</b> <b>Cik Mun</b> sekarang sementara stok masih ada.'}

def card(v, i, row):
    t, beat, see, teks, klip, bunyi = row
    return (f'<div class="c"><img src="out/v{v}f{i}_guide.png"><div class="n">{i} · {t} · {beat}</div><div class="d">{see}</div>'
            f'<div class="l">TEKS</div><div class="d">{teks}</div><div class="l">KLIP</div><div class="d">{klip}</div>'
            f'<div class="l">BUNYI</div><div class="d">{bunyi}</div></div>')

sections = ''
for v, (lab, title, meta, rows) in enumerate(V, 1):
    sections += (f'<h2>{lab}: <span>{title}</span></h2><div class="meta">{meta}</div><div class="capline">KAPSYEN SUARA (emas = highlight): {CAPL[v]}</div>'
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
.capline{{font-size:23px;background:#fff;border-left:6px solid #B8862B;padding:10px 16px;margin-bottom:16px;border-radius:8px}} .capline b{{color:#B8862B}}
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
<div class="intro">CHARMS · 9:16 (1080×1920) · 10–13 saat setiap video · suara asal dikekalkan · Matlamat: <b>conversion</b> (tawaran 12.12 → tekan bakul kuning) · Gaya DNA CHARMS sesi lepas: panel "kaca emas", Playfair + Inter, SFX lembut.<br>
Struktur: Hook → Product placement → Solution/Evidence → Offer → CTA · Garis putus-putus hijau = safe zone TikTok/Reels · Kawasan merah = ruang kapsyen &amp; butang app (tiada teks/produk di sini) · Semua footage di-flip supaya label produk tidak terbalik.</div>
{sections}
<div class="bot"><div>
<h3>Pelan footage: tiada saat berulang</h3>
<table><tr><th>Sumber</th><th>Video 1</th><th>Video 2</th><th>Video 3</th></tr>
<tr><td><b>Promo2</b> (9.8s) · kotak Hydra Fresh</td><td>0.0–9.8 (satu take, suara penuh)</td><td>–</td><td>–</td></tr>
<tr><td><b>Promo4</b> (13.0s) · balang Hydra Fresh</td><td>–</td><td>0.0–13.0 (satu take, suara penuh)</td><td>–</td></tr>
<tr><td><b>Promo5</b> (10.1s) · kotak Advance Night Spa</td><td>–</td><td>–</td><td>0.0–10.1 (satu take, suara penuh)</td></tr>
<tr><td><b>Visual rujukan</b></td><td>Poster promosi 2+1</td><td>Ilustrasi UV (UVA/UVB)</td><td>Poster promosi Night Spa 2+1</td></tr>
</table>
<div class="box" style="margin-top:20px"><b>Suara dikekalkan:</b> setiap video guna satu take penuh, jadi ayat anda tidak dipotong. Visual studio (poster/ilustrasi) masuk di atas suara pada titik jeda yang dikesan (Promo2: 5.7s · Promo4: 1.6s, 5.5s, 8.0s · Promo5: 2.5s, 4.0s, 6.6s).<br>
<b>Product placement:</b> V1 kotak Hydra Fresh · V2 balang Hydra Fresh · V3 kotak Advance Night Spa (3 footage produk berbeza).<br>
<b>Tawaran:</b> PROMO 12.12 · Beli 2 Hydra Fresh 30g, percuma Hydra Fresh 5g · Beli 2 Advance Night Spa 15g, percuma Advance Night Spa 5g.</div>
</div><div>
<h3>DNA CHARMS &amp; teknikal</h3>
<div class="box"><b>Font:</b> Playfair Display (tajuk, italik emas) + Inter (ayat) · <b>Warna:</b> emas #D9A441 · krim #FFF7E8 · coklat #2A1A0C<br>
<b>Gerak:</b> panel naik lembut 0.45s, ease-out, cip "pop" · <b>Audio:</b> <b>suara anda dikekalkan</b> (−14 LUFS), muzik ceria bebas royalti direndahkan −20 dB di bawah suara, SFX lembut (whoosh, pop, sparkle, klik)<br>
<b>Kualiti:</b> footage asal 360×640 akan di-upscale ke 1080×1920 + penajaman ringan; render H.264 30fps</div>
<div class="box warn"><b>Untuk anda semak:</b><br>
1. <b>Ejaan kapsyen</b> dibetulkan dari skrip anda: "berlansung" → <b>berlangsung</b>, "stock" → <b>stok</b>, "atau pun" → <b>ataupun</b>, "CIKMUN" → <b>Cik Mun</b>, "Hydra Tinter" → <b>Hydra Tinted</b>. "Buy 2 free 1", "LIVE" &amp; "gift" dikekalkan seperti disebut.<br>
2. <b>Video 3:</b> teks "Termasuk Advance Night Spa" berdasarkan suara anda "diskaun semuanya". Betul Night Spa ada diskaun 12.12?<br>
3. <b>Masa kapsyen</b> dianggar dari jeda suara (tiada model transkripsi di sesi ini). Saya akan semak dan laraskan dalam preview.<br>
4. <b>Footage 360×640</b> (WhatsApp). Fail asal dari telefon akan jadi lebih tajam.<br>5. <b>Tiada sijil/laporan</b> dalam video promo, seperti diminta. Diganti visual skincare.</div>
</div></div>
</body></html>'''
open(f'{HERE}/sheet.html', 'w').write(html)
