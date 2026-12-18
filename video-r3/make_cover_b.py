from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops
W,H=1080,1920
raw=Image.open('build/f8.0.png').convert('RGB')
SH=250
canvas=Image.new('RGB',(W,H))
top=ImageOps.flip(raw.crop((0,0,W,SH))).filter(ImageFilter.GaussianBlur(8))
canvas.paste(top,(0,0)); canvas.paste(raw.crop((0,0,W,H-SH)),(0,SH))
g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
for y in range(0,800): d.line((0,y,W,y),fill=int(120*(1-y/800)))
canvas=Image.composite(Image.new('RGB',(W,H),(0,0,0)),canvas,g)
import os, numpy as np
from PIL import ImageFilter as IF
if os.path.exists('build/base_mask.png'):
    m=Image.open('build/base_mask.png').convert('L')
    a=np.array(m)>0
    from scipy import ndimage as ndi
    lab,n=ndi.label(a)
    if n>1:
        sizes=ndi.sum(a,lab,range(1,n+1)); a=lab==(1+int(np.argmax(sizes)))
    mm=Image.fromarray((a*255).astype('uint8')).filter(IF.MaxFilter(15)).filter(IF.GaussianBlur(10))
    ramp=Image.new('L',(W,H),0); rd=ImageDraw.Draw(ramp)
    for y in range(H):
        rd.line((0,y,W,y),fill=int(255*min(1,max(0,(y-1150)/180))))
    sharp=ImageChops.lighter(mm,ramp)
    blur=canvas.filter(IF.GaussianBlur(22))
    canvas=Image.composite(canvas,blur,sharp)
else:
    canvas.save('build/base_b.png')
GOLD=(233,184,104); BROWN=(42,21,0); WH=(255,255,255); CX=540
def mont(size,w):
    f=ImageFont.truetype('Montserrat-VF.ttf',size); f.set_variation_by_axes([w]); return f
d=ImageDraw.Draw(canvas,'RGBA')
t='YEAR END SALE'; f=mont(40,800); w=int(d.textlength(t,font=f)+110); h=88; y=240
grad=Image.new('RGB',(w,h)); gd=ImageDraw.Draw(grad); c0=(247,208,136); c1=(214,148,58)
for x in range(w):
    k=x/(w-1); gd.line((x,0,x,h),fill=tuple(int(c0[i]+(c1[i]-c0[i])*k) for i in range(3)))
mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
canvas.paste(grad,(CX-w//2,y-h//2),mk); d.text((CX,y-1),t,font=f,fill=BROWN,anchor='mm')
def fit(txt,maxw=800,size=140):
    while d.textlength(txt,font=mont(size,900))>maxw: size-=2
    return mont(size,900)
for txt,yy,c in (("Beli 2",375,WH),("Percuma 1",510,GOLD)):
    f2=fit(txt); d.text((CX,yy+6),txt,font=f2,fill=(0,0,0,110),anchor='mm'); d.text((CX,yy),txt,font=f2,fill=c,anchor='mm')
bt='MASUK LIVE SEKARANG'; fb=mont(46,900); bw=int(d.textlength(bt,font=fb)+110); bh=104; by=1330
d.rounded_rectangle((CX-bw//2,by-bh//2+7,CX+bw//2,by+bh//2+7),radius=26,fill=(0,0,0,120))
d.rounded_rectangle((CX-bw//2,by-bh//2,CX+bw//2,by+bh//2),radius=26,fill=(255,205,40))
d.text((CX,by),bt,font=fb,fill=BROWN,anchor='mm')
canvas.save('cover_r3_b.png'); canvas.save('cover_r3_b.jpg',quality=95)
