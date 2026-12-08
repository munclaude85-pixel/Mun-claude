"""Caption chunks for the founder's voice (spelling cleaned from her own script) and their timing.
Timing: syllables spread over the speech parts found by ffmpeg silencedetect (no Whisper model available).
Words in [brackets] are highlighted gold. `say` = how it is spoken (for syllable counting) when it differs."""
import re, json, sys

SPEECH = {  # (start, end) of speech, from silencedetect n=-30dB d=0.12
 'Promo2': [(0.36, 3.21), (3.33, 5.72), (6.31, 8.10), (8.23, 9.42)],
 'Promo4': [(0.0, 0.41), (0.54, 0.81), (1.26, 1.65), (2.06, 5.53), (6.03, 7.95), (8.46, 11.47), (11.82, 12.87)],
 'Promo5': [(0.0, 0.26), (0.38, 2.53), (2.81, 3.95), (4.40, 6.55), (6.90, 8.42), (8.55, 10.08)],
}
CHUNKS = {
 'Promo2': [('Korang, kita dah', None), ('promo [12.12!]', 'promo dua belas dua belas'), ('Untuk siapa yang nak', None),
            ('beli [CHARMS]', 'beli charms'), ('dengan harga [penjimatan,]', None), ('jom masuk [LIVE]', 'jom masuk laiv'),
            ('[Cik Mun] sekarang', None), ('ataupun tengok dekat', None), ('[bakul kuning.]', None)],
 'Promo4': [('[Buy 2 free 1!]', 'bai tu fri wan'), ('Promo [12.12]', 'promo dua belas dua belas'), ('dah berlangsung tau korang.', None),
            ('Untuk yang dapatkan', None), ('[Hydra Tinted]', 'haidra tinted'), ('dengan harga [penjimatan,]', None),
            ('tengok dekat [bakul kuning]', None), ('sementara stok masih ada.', None)],
 'Promo5': [('Korang cuba tengok,', None), ('[diskaun] semuanya,', None), ('ada [gift.]', 'ada gif'), ('Jadi kalau korang', None),
            ('nak [harga runtuh,]', None), ('jom masuk [LIVE]', 'jom masuk laiv'), ('[Cik Mun] sekarang', None),
            ('sementara stok masih ada.', None)],
}

def syl(t):
    t = re.sub(r'[^a-z ]', '', t.lower())
    return max(1, len(re.findall(r'ai|au|oi|[aeiou]', t)))

def timed(clip):
    sp = SPEECH[clip]; tot = sum(b - a for a, b in sp)
    ch = CHUNKS[clip]; n = [syl(s or re.sub(r'[\[\]]', '', t)) for t, s in ch]; N = sum(n)
    def at(frac):  # position in speech time -> clip time
        x = frac * tot
        for a, b in sp:
            if x <= b - a: return a + x
            x -= b - a
        return sp[-1][1]
    out, acc = [], 0
    for (t, s), k in zip(ch, n):
        st, en = at(acc / N), at((acc + k) / N); acc += k
        out.append(dict(text=t, start=round(st, 2), end=round(en, 2)))
    gaps = [(sp[i][1], sp[i + 1][0]) for i in range(len(sp) - 1)]
    for i in range(len(out) - 1):  # snap a boundary to a nearby pause: chunk ends as the pause starts
        b = out[i]['end']; g = min(gaps, key=lambda g: abs(g[0] - b), default=None)
        if g and abs(g[0] - b) < 0.45 and out[i]['start'] < g[0] < out[i + 1]['end']:
            out[i]['end'] = g[0]; out[i + 1]['start'] = g[1]
    for i in range(len(out) - 1):  # hold each chunk until the next one starts
        out[i]['end'] = out[i + 1]['start']
    out[-1]['end'] = round(sp[-1][1] + 0.3, 2)
    return out

if __name__ == '__main__':
    res = {c: timed(c) for c in CHUNKS}
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'captions.json', 'w'), indent=1, ensure_ascii=False)
    for c, L in res.items():
        print(c); [print(f"  {x['start']:5.2f}-{x['end']:5.2f}  {x['text']}") for x in L]
