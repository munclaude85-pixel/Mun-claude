"""Original royalty-free music bed for the Intelligence Serum videos (synthesised here, no samples).
Soft, elegant: warm pad chords + bell arpeggio + light shaker, 96 BPM, F major. Writes _shared/music/bed.wav (12 s)."""
import os, subprocess, wave
import numpy as np

SR = 48000
BPM = 96
BEAT = 60 / BPM
DUR = 12.5
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f'{HERE}/_shared/music'
os.makedirs(OUT, exist_ok=True)
t_all = np.arange(int(SR * DUR)) / SR
mix = np.zeros((len(t_all), 2))


def note(m):  # midi -> Hz
    return 440 * 2 ** ((m - 69) / 12)


def add(sig, start, pan=0.0):
    i = int(start * SR)
    j = min(len(mix), i + len(sig))
    if j <= i: return
    s = sig[:j - i]
    mix[i:j, 0] += s * (1 - pan) / 2 * 2 ** 0.5
    mix[i:j, 1] += s * (1 + pan) / 2 * 2 ** 0.5


def pad(freqs, dur):
    t = np.arange(int(SR * dur)) / SR
    s = sum(np.sin(2 * np.pi * f * t + k) * 0.5 + np.sin(2 * np.pi * f * 1.003 * t) * 0.3 + np.sin(2 * np.pi * f * 2 * t) * 0.08 for k, f in enumerate(freqs))
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return s * env * 0.06


def bell(f, dur=1.6):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 6) + 0.15 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 9)
    return s * np.exp(-t * 3.2) * np.minimum(1, t / 0.004) * 0.10


def shaker(dur=0.09):
    n = int(SR * dur)
    s = np.random.default_rng(len(mix)).standard_normal(n)
    s = np.diff(np.concatenate([[0], s]))  # brighter
    return s * np.exp(-np.arange(n) / SR * 45) * 0.025


def bass(f, dur):
    t = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 1.2) * np.minimum(1, t / 0.01) * 0.12


# F maj7 | A m7 | D m9 | Bb maj7 (2 bars of 4 beats each = 5 s per pair... one chord per 2 beats x 2)
CH = [[53, 57, 60, 64], [57, 60, 64, 67], [50, 57, 60, 64], [46, 53, 57, 62]]
bar = 4 * BEAT
pos, k = 0.0, 0
while pos < DUR:
    c = CH[k % 4]
    add(pad([note(m + 12) for m in c[1:]], bar + 0.8), pos)
    add(bass(note(c[0] - 12), bar), pos)
    arp = [c[1] + 24, c[2] + 24, c[3] + 24, c[2] + 24, c[1] + 24, c[3] + 24, c[2] + 24, c[3] + 36]
    for n_i, m in enumerate(arp):
        add(bell(note(m)), pos + n_i * BEAT / 2, pan=(-0.4 if n_i % 2 else 0.4))
    for b in range(8):
        add(shaker(), pos + b * BEAT / 2 + BEAT / 4, pan=0.2)
    pos += bar; k += 1

mix /= np.max(np.abs(mix)) * 1.12
raw = f'{OUT}/bed_dry.wav'
with wave.open(raw, 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
# room reverb + gentle fade in/out
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af',
                'aecho=0.8:0.6:60|110|170:0.25|0.18|0.12,highpass=f=50,afade=t=in:d=0.4,afade=t=out:st=11.2:d=1.3,alimiter=limit=0.9',
                f'{OUT}/bed.wav'], check=True)
os.remove(raw)
print('ok', f'{OUT}/bed.wav')
