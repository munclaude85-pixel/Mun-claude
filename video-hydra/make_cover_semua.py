from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
GOLD=(233,184,104); BROWN=(42,21,0); WH=(255,255,255); CX=540
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line((0,y,W,y),fill=(int(120-70*t),int(20-10*t),int(45-24*t)))
def mont(s,w):
    f=ImageFont.truetype('fonts/Montserrat-VF.ttf',s); f.set_variation_by_axes([w]); return f
P='/tmp/claude-0/s/840942911590/scratchpad/dl/'
CW=460; CH=int(CW*700/1080)
def card(k):
    im=Image.open(P+k+'.jpg').convert('RGB').crop((0,330,1080,1030)).resize((CW,CH),Image.LANCZOS)
    mk=Image.new('L',(CW,CH),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,CW-1,CH-1),radius=26,fill=255)
    return im,mk
pos=[(60,650),(560,650),(310,650+CH+36)]
ImageDraw.Draw(bg)
for k,(x,y) in zip(['img_c','img_b','img_a'],pos):
    im,mk=card(k); dd=ImageDraw.Draw(bg); dd.rounded_rectangle((x-5,y-5,x+CW+5,y+CH+5),radius=30,fill=GOLD); bg.paste(im,(x,y),mk)
d=ImageDraw.Draw(bg,'RGBA')
t='YEAR END SALE'; f=mont(40,800); w=int(d.textlength(t,font=f)+110); h=88; y=240
grad=Image.new('RGB',(w,h)); gd=ImageDraw.Draw(grad); c0=(247,208,136); c1=(214,148,58)
for x in range(w):
    k=x/(w-1); gd.line((x,0,x,h),fill=tuple(int(c0[i]+(c1[i]-c0[i])*k) for i in range(3)))
mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
bg.paste(grad,(CX-w//2,y-h//2),mk); d.text((CX,y-1),t,font=f,fill=BROWN,anchor='mm')
def fit(txt,maxw=800,size=124):
    while d.textlength(txt,font=mont(size,900))>maxw: size-=2
    return mont(size,900)
for txt,yy,c in (("Beli 2 Percuma 1",385,WH),("masih ada, nak jimat?",500,GOLD)):
    f2=fit(txt); d.text((CX,yy+6),txt,font=f2,fill=(0,0,0,110),anchor='mm'); d.text((CX,yy),txt,font=f2,fill=c,anchor='mm')
bg.save('cover_hydra_semua.png'); bg.save('cover_hydra_semua.jpg',quality=95)
