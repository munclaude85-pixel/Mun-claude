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
# one ding for every scene change and every line of text, the same sound as the ingredient lines
for c in (3.2,6.8,7.7,8.7,9.7,11.4,11.7,13.0,14.3,16.0): put(s,c,0.14*tone(880,0.3,dec=14)+0.07*tone(1320,0.3,dec=14))
# hook: ting on the headline and again on "awet muda"
for c in (0.05,0.85): put(s,c,0.14*tone(880,0.3,dec=14)+0.07*tone(1320,0.3,dec=14))
# button click (press + release) when "Tekan beg kuning" appears
def click(at,g,f):
    x=np.arange(int(0.03*sr))/sr
    put(s,at,g*(0.3*np.diff(rng.standard_normal(len(x)+1))*np.exp(-x*500)+0.45*np.sin(2*np.pi*f*x)*np.exp(-x*260)))
click(16.55,1.0,1800); click(16.63,0.7,2400)
save('assets/sfx.wav',s)
