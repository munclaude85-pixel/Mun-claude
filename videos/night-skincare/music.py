import numpy as np, wave, sys
sr=44100; D=20.0; n=int(sr*D); t=np.arange(n)/sr
rng=np.random.default_rng(7)
def put(buf,at,sig):
    i=int(at*sr)
    if i>=len(buf): return
    e=min(len(buf),i+len(sig)); buf[i:e]+=sig[:e-i]
def save(p,x):
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
def tone(f,dur,a=0.01,dec=3.0):
    x=np.arange(int(dur*sr))/sr
    return np.sin(2*np.pi*f*x)*np.minimum(1,x/a)*np.exp(-x*dec)
m=np.zeros(n); beat=60/92
chords=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,220,261.6,329.6],[196,246.9,293.7,349.2]]
k=0; at=0
while at<D:
    for f in chords[k%4]:
        L=beat*4; x=np.arange(int(L*sr))/sr
        env=np.minimum(1,x/0.4)*np.minimum(1,(L-x)/0.4)
        put(m,at,0.035*(np.sin(2*np.pi*f*x)+0.25*np.sin(4*np.pi*f*x))*env)
    for j,idx in enumerate([0,2,1,3,2,1,3,2]):
        put(m,at+j*beat/2,0.05*tone(chords[k%4][idx]*2,0.6,dec=6))
    for b in range(4):
        x=np.arange(int(0.18*sr))/sr
        if b%2==0: put(m,at+b*beat,0.22*np.sin(2*np.pi*(50*x+60*(1-np.exp(-x*30))/30))*np.exp(-x*22))
        else: put(m,at+b*beat,0.05*np.diff(rng.standard_normal(len(x)+1))*np.exp(-x*35))
    at+=beat*4; k+=1
m*=np.minimum(1,(D-t)/1.2)
save('assets/music.wav',m)
s=np.zeros(n)
def tap(at,g=1.0):
    # short fingernail tap on a jar: click of noise plus two damped resonances
    x=np.arange(int(0.07*sr))/sr
    click=np.diff(rng.standard_normal(len(x)+1))*np.exp(-x*900)
    body=np.sin(2*np.pi*1150*x)*np.exp(-x*95)+0.6*np.sin(2*np.pi*2700*x)*np.exp(-x*140)
    put(s,at,g*(0.32*body+0.14*click))
for c in (3.2,6.8,11.4,16.0): tap(c-0.1); tap(c+0.04,0.8)
for c in (7.7,8.7,9.7,11.7,13.0,14.3): put(s,c,0.14*tone(880,0.3,dec=14)+0.07*tone(1320,0.3,dec=14))
save('assets/sfx.wav',s)
