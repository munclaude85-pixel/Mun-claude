import numpy as np, wave, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_audio as m
SR=m.SR; d=29.5; n=int(d*SR)
y=m.music_style("v05",d)
with wave.open("/home/user/Mun-claude/hydra_videos/audio_real/v05.wav") as w: a=np.frombuffer(w.readframes(w.getnframes()),"<i2").reshape(-1,2)[:,0]/32768.0
k=min(len(a),len(y)); y=y*.55; y[:k]+=a[:k]
y=np.tanh(y*1.2)/1.2; y=y/np.abs(y).max()*.8
def kalimba(f):
    x=np.arange(int(1.1*SR))/SR
    w=np.sin(2*np.pi*f*x)*np.exp(-x*5.5)+.18*np.sin(2*np.pi*f*4.0*x)*np.exp(-x*22)+.08*np.sin(2*np.pi*f*2*x)*np.exp(-x*9)
    return w*np.minimum(1,x/.006)
cues=[(.25,659.3),(.7,783.99),(3.25,880),(6.25,783.99),(9.75,987.77),(18.75,880),(24.75,1174.7),(25.15,1318.5)]
sfx=np.zeros(n)
for t,f in cues:
    p=kalimba(f); i=int(t*SR); e=min(n,i+len(p)); sfx[i:e]+=p[:e-i]
sfx=sfx/np.abs(sfx).max()*.05
mix=y[:n]+sfx
pcm=(np.stack([mix,mix],1)*32767).astype("<i2")
with wave.open("/home/user/Mun-claude/hydra_videos/audio/v05.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok",len(mix)/SR)
