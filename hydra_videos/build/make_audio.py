#!/usr/bin/env python3
"""Synthesise music bed + sound effects per video. No whoosh/swoosh/swipe sounds."""
import numpy as np, wave, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_music import music_style
SR = 44100
OUT = "/home/user/Mun-claude/hydra_videos/audio"; os.makedirs(OUT, exist_ok=True)
def t(d): return np.arange(int(SR*d))/SR
def env(n, a=.003, r=.1):
    e = np.ones(n); na = max(1,int(a*SR)); e[:na] = np.linspace(0,1,na)
    nr = int(r*SR); 
    if nr: e[-nr:] *= np.linspace(1,0,nr)
    return e
def lp(x, fc):
    a = np.exp(-2*np.pi*fc/SR); y = np.zeros_like(x); s = 0
    for i, v in enumerate(x): s = (1-a)*v + a*s; y[i] = s
    return y
def addp(*a):
    n=max(len(x) for x in a); y=np.zeros(n)
    for x in a: y[:len(x)]+=x
    return y
def sine(f, d, dec=8): x=t(d); return np.sin(2*np.pi*f*x)*np.exp(-dec*x)
def pop(rng):   x=t(.09); f=700*np.exp(-x*22)+180; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*38)*.9
def bubble(rng):x=t(.12); f=350+900*x/.12; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*28)*.7
def tick(rng):  n=rng.standard_normal(int(.02*SR))*np.exp(-t(.02)*180); return (n-lp(n,1500))*.5+sine(2100,.02,120)*.5
def click(rng): return np.concatenate([tick(rng)*.9, np.zeros(int(.035*SR)), tick(rng)*.6])
def pen(rng):   return click(rng)*.8
def tap(rng):
    k=sine(240,.08,45)*.9; k[:int(.02*SR)]+=tick(rng)[:int(.02*SR)]*.4; return k
def thud(rng):  return sine(85,.22,16)*1.0
def squish(rng):n=rng.standard_normal(int(.2*SR)); n=lp(n,500)*np.exp(-t(.2)*14)*6; return n*.6
def paper(rng): n=rng.standard_normal(int(.16*SR)); n=(n-lp(n,2500))*np.exp(-t(.16)*16); return n*.35
def shutter(rng):a=tick(rng); return np.concatenate([a,np.zeros(int(.05*SR)),a*.8])*1.1
def shimmer(rng):
    x=t(.9); y=sum(np.sin(2*np.pi*f*x+rng.random()*6)*np.exp(-x*3.2)/(i+1)**.3 for i,f in enumerate([2093,2637,3136,3951,4699]))
    return y*(1-np.exp(-x*40))*.28
def sparkle(rng):
    y=np.zeros(int(.7*SR))
    for k in range(5):
        s=int(rng.random()*.35*SR); p=sine(rng.choice([2637,3136,3951,4699]),.25,14)*.4; y[s:s+len(p)]+=p[:len(y)-s]
    return y*.8
def softpop(rng): x=t(.22); f=420*np.exp(-x*9)+190; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*13)*np.minimum(1,x/.012)*.9
def softting(rng): return addp(sine(1568,.9,4.2), .25*sine(2349,.6,7))*np.minimum(1,t(.9)/.01)*.6
def ping(rng):  return addp(sine(1318,.7,5.5), .4*sine(2637,.5,8), .15*sine(3951,.3,12))*.55
def chime(rng):
    y=np.zeros(int(1.3*SR))
    for i,f in enumerate([1046.5,1318.5,1568.0]):
        p=addp(sine(f,1.0,3.8),.3*sine(2*f,.6,6))*.5; s=int(i*.11*SR); y[s:s+len(p)]+=p[:len(y)-s]
    return y
SETS = {  # beat cues: pill, headline, problem, evidence, product, cert1, cert2, cta, button
 "a": ["pop","tap","tick","shimmer","click","ping","ping","chime","pop"],
 "b": ["bubble","pop","paper","sparkle","squish","ping","ping","chime","bubble"],
 "c": ["pop","thud","pen","shimmer","shutter","ping","ping","chime","pop"],
}
CUES = [.25,.55,2.95,5.65,8.95,11.9,12.45,13.95,14.35]
FX = dict(pop=pop,bubble=bubble,tick=tick,click=click,pen=pen,tap=tap,thud=thud,squish=squish,paper=paper,shutter=shutter,shimmer=shimmer,sparkle=sparkle,softpop=softpop,softting=softting,ping=ping,chime=chime)
def music(seed, d=16.0):
    d = 17.0 if seed == 2 else d
    rng = np.random.default_rng(seed); bpm = [92,96,100,104][seed%4]; beat = 60/bpm
    roots = [261.63,293.66,246.94,220.0,277.18]; r = roots[seed%5]
    prog = [(1,1.25,1.5),(1.125,1.333,1.68),(.89,1.125,1.335),(1,1.25,1.5)]  # simple major-ish voicings
    y = np.zeros(int(d*SR))
    bar = beat*4
    for b in range(int(d/bar)+1):
        ch = prog[b%4]
        for k,m in enumerate(ch):
            x = t(bar+.8); p = np.sin(2*np.pi*r*m*x)+.3*np.sin(2*np.pi*r*m*2*x)
            p *= np.minimum(1,x/.5)*np.exp(-np.maximum(0,x-bar)*4)*.07
            s = int(b*bar*SR); e = min(len(y), s+len(p)); y[s:e] += p[:e-s]
        for n in range(8):   # plucked arpeggio, 8th notes
            m = ch[(n*3+seed)%3]*(2 if n%4==3 else 1); f = r*m*2
            x = t(.5); p = (np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*f*3*x))*np.exp(-x*7)*.06
            s = int((b*bar+n*beat/2)*SR)
            if s < len(y): e = min(len(y), s+len(p)); y[s:e] += p[:e-s]
    y *= np.minimum(1, np.linspace(0, d, len(y))/.6) * np.minimum(1, (d-np.linspace(0,d,len(y)))/1.0)
    return y
SKIN_WAV = "/tmp/claude-0/s/719554466114/scratchpad/skin/skin.wav"
SKIN_AT = {"v02":(2.0,0.0,10.0)}   # (video time, clip start, length): original clip sound kept
CUES_SKIN = [.25,.55,None,None,None,12.15,12.7,14.55,14.95]   # evidence cue dropped: real sound plays instead
def build(name, seed, sfxset):
    rng = np.random.default_rng(seed*7+1); y = music_style(name, 17.0 if name == 'v02' else 16.0)
    if os.environ.get('NOMUSIC'): y = y*0.0
    sfx = np.zeros_like(y)
    cues = CUES_SKIN if name in SKIN_AT else CUES
    if name in SKIN_AT:
        at, cs, ln = SKIN_AT[name]
        with wave.open(SKIN_WAV) as w: a = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1,2)[:,0]/32768.0
        a = a[int(cs*SR):int((cs+ln)*SR)]; a = a/(np.abs(a).max()+1e-9)*.8
        a = a*np.minimum(1, np.minimum(np.arange(len(a)), len(a)-np.arange(len(a)))/(.08*SR))
        duck = np.ones_like(y); i0 = int(at*SR); i1 = i0+len(a)
        duck[i0:i1] = .3
        k = int(.25*SR); duck = np.convolve(duck, np.ones(k)/k, mode="same")
        y = y*duck; y[i0:i1] += a[:len(y)-i0]
    REAL = f"/home/user/Mun-claude/hydra_videos/audio_real/{name}.wav"
    if os.path.exists(REAL):   # original footage sound kept; music sits lower beneath it
        with wave.open(REAL) as w: a = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1,2)[:,0]/32768.0
        n = min(len(a), len(y)); y = y*.55; y[:n] += a[:n]*1.0
    for cue, fx in zip(cues, SETS[sfxset]):
        if cue is None: continue
        p = FX[fx](rng); p = p/ (np.abs(p).max()+1e-9) * (.55 if fx in ("chime","shimmer","sparkle") else .7)
        s = int(cue*SR); e = min(len(y), s+len(p)); sfx[s:e] += p[:e-s]
    mix = y*1.0 + sfx
    mix = np.tanh(mix*1.2)/1.2
    mix = mix/np.abs(mix).max()*.8
    st = np.stack([mix, mix], 1); pcm = (st*32767).astype("<i2")
    with wave.open(f"{OUT}/{name}.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print(name, "ok")
if __name__ == "__main__":
    plan = {"v01":(1,"a"),"v02":(2,"b"),"v03":(3,"c"),"v04":(4,"a"),"v05":(5,"b"),"v06":(6,"c"),"v07":(7,"a"),"v08":(8,"b"),"v09":(9,"c"),"v10":(10,"a")}
    for k,(s,st) in plan.items(): build(k,s,st)
