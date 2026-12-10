#!/usr/bin/env python3
"""Ten different synthesised music beds (one style per video). Pure numpy."""
import numpy as np
SR = 44100
SC = dict(maj=[0,2,4,5,7,9,11], min=[0,2,3,5,7,8,10], hijaz=[0,1,4,5,7,8,10])
def t(d): return np.arange(int(SR*d))/SR
def mf(m): return 440.0*2**((m-69)/12)
def lp1(x, fc):
    a = np.exp(-2*np.pi*fc/SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1-a)*x[i] + a*s; y[i] = s
    return y
def add(y, x, at, g=1.0):
    s = int(at*SR)
    if s >= len(y) or s < 0: return
    e = min(len(y), s+len(x)); y[s:e] += x[:e-s]*g
def deg_note(root, sc, deg):
    s = SC[sc]; return root + s[deg % 7] + 12*(deg//7)
def chord(root, sc, deg): return [deg_note(root, sc, deg+k) for k in (0,2,4)]
# ---- instruments -------------------------------------------------------
def pluck(f, d=.9, bright=.5):
    n = int(SR/f); rng = np.random.default_rng(int(f)); buf = rng.uniform(-1,1,n)*bright + np.sin(np.arange(n)/n*2*np.pi)*(1-bright)
    out = np.empty(int(SR*d)); 
    for i in range(len(out)):
        j = i % n; v = buf[j]; out[i] = v; buf[j] = .5*(v + buf[(j+1) % n])*.996
    return out*np.minimum(1, np.arange(len(out))/(.004*SR))
def ep(f, d=1.2):
    x = t(d); return (np.sin(2*np.pi*f*x)*np.exp(-x*2.4) + .35*np.sin(2*np.pi*2*f*x+np.sin(2*np.pi*f*x)*1.5)*np.exp(-x*5) + .12*np.sin(2*np.pi*4*f*x)*np.exp(-x*9))*np.minimum(1, x/.005)
def piano(f, d=1.6):
    x = t(d); y = sum(a*np.sin(2*np.pi*f*k*x*(1+.0004*k*k))*np.exp(-x*(1.8+1.3*k)) for k, a in ((1,1),(2,.5),(3,.28),(4,.14),(5,.07)))
    return y*np.minimum(1, x/.003)
def marimba(f, d=.5):
    x = t(d); return (np.sin(2*np.pi*f*x)*np.exp(-x*9) + .4*np.sin(2*np.pi*4*f*x)*np.exp(-x*22))*np.minimum(1, x/.002)
def bell(f, d=1.4):
    x = t(d); return (np.sin(2*np.pi*f*x) + .5*np.sin(2*np.pi*2.76*f*x) + .25*np.sin(2*np.pi*5.4*f*x))*np.exp(-x*3.2)*np.minimum(1, x/.002)*.6
def bass(f, d=.5):
    x = t(d); return (np.sin(2*np.pi*f*x) + .3*np.sin(2*np.pi*2*f*x))*np.exp(-x*4.5)*np.minimum(1, x/.006)
def pad(f, d, vib=0.0):
    x = t(d); y = 0
    for det in (-.004, 0, .004):
        ph = 2*np.pi*f*(1+det)*x + vib*np.sin(2*np.pi*5*x)
        y = y + sum(np.sin(k*ph)/k**1.6 for k in (1,2,3,4,5))
    env = np.minimum(1, x/.7)*np.minimum(1, (d-x)/.8)
    return y*env/6
def kick(): x = t(.28); f = 110*np.exp(-x*18)+45; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*11)
def snare(): x = t(.2); n = np.random.default_rng(3).standard_normal(len(x)); return (n*.6*np.exp(-x*22) + np.sin(2*np.pi*190*x)*.5*np.exp(-x*25))
def hat(o=False):
    d = .22 if o else .05; x = t(d); n = np.random.default_rng(5).standard_normal(len(x)); n = n - lp1(n, 6000); return n*np.exp(-x*(14 if o else 70))*.4
def clap():
    x = t(.18); n = np.random.default_rng(7).standard_normal(len(x)); n = lp1(n, 4000)-lp1(n, 800)
    return n*(np.exp(-x*30) + .6*np.exp(-np.maximum(0, x-.012)*35)*(x>.012) + .4*np.exp(-np.maximum(0, x-.024)*35)*(x>.024))*3
def shaker(): x = t(.07); n = np.random.default_rng(9).standard_normal(len(x)); n = n - lp1(n, 5000); return n*np.exp(-x*50)*np.minimum(1, x/.01)*.5
def rim(): x = t(.06); return np.sin(2*np.pi*1700*x)*np.exp(-x*70)*.5 + np.random.default_rng(2).standard_normal(len(x))*np.exp(-x*120)*.2
def dum(): x = t(.25); return np.sin(2*np.pi*(95+60*np.exp(-x*30))*x)*np.exp(-x*14)
def tek(): x = t(.09); n = np.random.default_rng(4).standard_normal(len(x)); return (np.sin(2*np.pi*820*x)*.5 + (n-lp1(n, 3000))*.4)*np.exp(-x*45)
def crackle(d):
    y = np.zeros(int(SR*d)); r = np.random.default_rng(11)
    for _ in range(int(d*14)): y[int(r.random()*len(y))] = r.uniform(.2,.6)
    return lp1(y, 5000)*.5
def reverb(y, wet=.22, sec=1.3):
    r = np.random.default_rng(1); n = int(SR*sec); ir = r.standard_normal(n)*np.exp(-np.arange(n)/SR*4.2); ir[:int(.012*SR)] *= .2
    N = 1 << int(np.ceil(np.log2(len(y)+n))); w = np.fft.irfft(np.fft.rfft(y, N)*np.fft.rfft(ir, N), N)[:len(y)]
    return y + wet*w/ (np.abs(w).max()+1e-9)*np.abs(y).max()
# ---- styles ------------------------------------------------------------
def grid(bpm, d): b = 60/bpm; return b, int(d/(b*4))+1
def st_acoustic(d, rng):   # warm acoustic pop, 96 bpm, G major
    y = np.zeros(int(SR*d)); b, bars = grid(96, d); root = 55; prog = [0,4,5,3]
    for bar in range(bars):
        ch = chord(root+12, "maj", prog[bar%4]); t0 = bar*b*4
        for n in range(8): add(y, pluck(mf(ch[(0,1,2,1,2,1,2,1)[n]]+(12 if n%4==3 else 0)), .9, .6), t0+n*b/2, .5)
        add(y, pad(mf(ch[0]-12), b*4.4), t0, .09); add(y, bass(mf(chord(root, "maj", prog[bar%4])[0]), .6), t0, .8); add(y, bass(mf(chord(root, "maj", prog[bar%4])[0]), .6), t0+b*2.5, .5)
        for k in range(8): add(y, shaker(), t0+k*b/2+(b/4 if k%2 else 0)*0, .5 if k%2 else .3)
        add(y, kick(), t0, .35); add(y, clap(), t0+b, .12); add(y, kick(), t0+b*2, .3); add(y, clap(), t0+b*3, .12)
    return y
def st_cinematic(d, rng):  # slow ambient, D minor
    y = np.zeros(int(SR*d)); b, bars = grid(70, d); root = 50; prog = [0,5,3,4]
    for bar in range(bars):
        ch = chord(root, "min", prog[bar%4]); t0 = bar*b*4
        for k, m in enumerate(ch): add(y, pad(mf(m), b*4.6, 1.0), t0, .12)
        add(y, pad(mf(ch[0]-12), b*4.6), t0, .16)
        for n in (0, 3, 5): add(y, piano(mf(ch[n%3]+12*(1+n//3)), 2.0), t0+n*b*.75, .22)
        add(y, bell(mf(ch[2]+24), 1.6), t0+b*3, .08)
    return y
def st_lofi(d, rng):       # lo-fi hip-hop, swung, A minor
    y = np.zeros(int(SR*d)); b, bars = grid(80, d); root = 57; prog = [0,3,5,4]; sw = b/2*.18
    for bar in range(bars):
        ch = chord(root, "min", prog[bar%4]); t0 = bar*b*4
        for m in ch: add(y, ep(mf(m+12), 2.4), t0, .2); add(y, ep(mf(m+12), 1.2), t0+b*2+sw, .13)
        add(y, bass(mf(ch[0]-12), .7), t0, .9); add(y, bass(mf(ch[0]-12), .5), t0+b*2.5, .6)
        add(y, kick(), t0, .55); add(y, kick(), t0+b*2.5+sw, .4); add(y, snare(), t0+b, .35); add(y, snare(), t0+b*3, .35)
        for k in range(8): add(y, hat(k==7), t0+k*b/2+(sw if k%2 else 0), .35)
        add(y, ep(mf(ch[2]+24+(2 if bar%2 else 0)), .8), t0+b*1.5+sw, .12)
    return y + crackle(d)*.35
def st_hijaz(d, rng):      # darbuka + plucked oud-like melody, D hijaz
    y = np.zeros(int(SR*d)); b, bars = grid(100, d); root = 50
    mel = [0,2,3,2,1,0,1,2, 3,4,3,2,1,0,-1,0]
    for bar in range(bars):
        t0 = bar*b*4
        add(y, pad(mf(root-12), b*4.4), t0, .15); add(y, pad(mf(root-5), b*4.4), t0, .10)
        for k, (dm, vel) in enumerate([("d",1),("t",.5),("t",.5),("d",.8),("t",.5),("d",.9),("t",.5),("t",.6)]): add(y, dum() if dm=="d" else tek(), t0+k*b/2, .5*vel)
        for n in range(8): 
            deg = mel[(bar%2)*8+n]; 
            if n in (0,1,3,4,6): add(y, pluck(mf(deg_note(root+12, "hijaz", deg)), .8, .7), t0+n*b/2, .5)
    return y
def st_dreamy(d, rng):     # glassy bells + pad, C major, very soft
    y = np.zeros(int(SR*d)); b, bars = grid(72, d); root = 48; prog = [0,5,3,4]
    for bar in range(bars):
        ch = chord(root+12, "maj", prog[bar%4]); t0 = bar*b*4
        for m in ch: add(y, pad(mf(m), b*4.6, .6), t0, .13)
        for n in range(6): add(y, bell(mf(deg_note(root+36, "maj", int(rng.integers(0,7)))), 1.4), t0+n*b*.66, .07)
        add(y, bass(mf(ch[0]-24), 1.4), t0, .5)
    return y
def st_pop(d, rng):        # bright upbeat pop, 118 bpm C major
    y = np.zeros(int(SR*d)); b, bars = grid(118, d); root = 48; prog = [0,4,5,3]
    for bar in range(bars):
        ch = chord(root+12, "maj", prog[bar%4]); t0 = bar*b*4; bt = chord(root, "maj", prog[bar%4])[0]
        for k in range(4): add(y, kick(), t0+k*b, .5)
        for k in (1,3): add(y, clap(), t0+k*b, .18)
        for k in range(8): add(y, hat(k%2==1), t0+k*b/2+(b/4 if False else 0), .3)
        for k in range(8): add(y, bass(mf(bt), .3), t0+k*b/2, .5)
        for n, off in enumerate((0, .75, 1.5, 2.5, 3)):
            for m in ch: add(y, pluck(mf(m), .35, .9), t0+off*b, .22)
        for n in range(4): add(y, marimba(mf(deg_note(root+24, "maj", (0,2,4,2)[n]+(prog[bar%4]))), .4), t0+n*b+b/2, .3)
    return y
def st_warm(d, rng):       # chill bossa-ish, F major
    y = np.zeros(int(SR*d)); b, bars = grid(92, d); root = 53; prog = [0,5,1,4]
    for bar in range(bars):
        ch = chord(root, "maj", prog[bar%4]); t0 = bar*b*4
        for off in (0, 1.5, 2.5): 
            for m in ch: add(y, ep(mf(m+12), .9), t0+off*b, .15)
        add(y, bass(mf(ch[0]-12), .6), t0, .8); add(y, bass(mf(ch[2]-12), .6), t0+b*2, .6)
        for k in range(8): add(y, shaker(), t0+k*b/2, .5)
        add(y, rim(), t0+b*1.5, .4); add(y, rim(), t0+b*3, .35)
    return y
def st_piano(d, rng):      # soft piano + strings, Eb major, slow
    y = np.zeros(int(SR*d)); b, bars = grid(76, d); root = 51; prog = [0,5,3,4]
    for bar in range(bars):
        ch = chord(root, "maj", prog[bar%4]); t0 = bar*b*4
        for n in range(8): add(y, piano(mf(ch[(0,1,2,1,2,1,0,1)[n]]+12*(1 if n%2 else 0)), 1.8), t0+n*b/2, .33)
        add(y, piano(mf(ch[0]-12), 2.5), t0, .35)
        for m in ch: add(y, pad(mf(m+12), b*4.6, 1.5), t0, .10)
        add(y, kick(), t0, .12)
    return y
def st_marimba(d, rng):    # playful marimba + pizzicato bass + claps, D major
    y = np.zeros(int(SR*d)); b, bars = grid(112, d); root = 50; prog = [0,3,4,0]
    for bar in range(bars):
        ch = chord(root+12, "maj", prog[bar%4]); t0 = bar*b*4; bt = chord(root-12, "maj", prog[bar%4])[0]
        for n in range(8): add(y, marimba(mf(ch[(0,2,1,2,0,1,2,1)[n]]+(12 if n in (3,7) else 0))), t0+n*b/2, .4)
        for k in (0, 1.5, 2, 3.5): add(y, bass(mf(bt), .25), t0+k*b, .7)
        for k in (1, 3): add(y, clap(), t0+k*b, .16)
        for k in range(4): add(y, shaker(), t0+k*b+b/2, .5)
        add(y, kick(), t0, .3); add(y, kick(), t0+b*2, .25)
    return y
def st_trust(d, rng):      # confident build: strings + piano octaves + steady kick, E minor
    y = np.zeros(int(SR*d)); b, bars = grid(104, d); root = 52; prog = [0,5,2,6]
    for bar in range(bars):
        ch = chord(root, "min", prog[bar%4]); t0 = bar*b*4; g = min(1, .55+bar*.18)
        for m in ch: add(y, pad(mf(m+12), b*4.6, 1.2), t0, .13*g)
        add(y, pad(mf(ch[0]-12), b*4.6), t0, .16)
        for k in range(4): add(y, piano(mf(ch[0]+12), .9), t0+k*b, .25); add(y, kick(), t0+k*b, .38*g)
        add(y, rim(), t0+b*1.5, .4*g); add(y, rim(), t0+b*3.5, .4*g)
        for k in range(8): add(y, hat(), t0+k*b/2, .2*g)
        add(y, piano(mf(ch[2]+24), 1.2), t0+b*2, .2)
    return y
STYLE = {"v01":st_acoustic,"v02":st_cinematic,"v03":st_lofi,"v04":st_hijaz,"v05":st_dreamy,"v06":st_pop,"v07":st_warm,"v08":st_piano,"v09":st_marimba,"v10":st_trust}
def music_style(name, d):
    rng = np.random.default_rng(int(name[1:]))
    y = STYLE[name](d, rng)[:int(SR*d)]
    y = reverb(y, .25 if name in ("v02","v05","v08") else .14)
    y = y/(np.abs(y).max()+1e-9)*.24
    x = np.linspace(0, d, len(y)); y *= np.minimum(1, x/.5)*np.minimum(1, (d-x)/1.2)
    return y
if __name__ == "__main__":
    import sys, wave, os
    os.makedirs("/tmp/claude-0/s/719554466114/scratchpad/mus", exist_ok=True)
    for n in (sys.argv[1:] or STYLE):
        y = music_style(n, 16.0); pcm = (np.stack([y,y],1)*32767).astype("<i2")
        with wave.open(f"/tmp/claude-0/s/719554466114/scratchpad/mus/{n}.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
        print(n, "ok", round(float(np.sqrt((y**2).mean())),3))
