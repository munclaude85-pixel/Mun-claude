from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W,H=1080,1920
raw=Image.open('build/front_raw.png').convert('RGB')
bl=raw.filter(ImageFilter.GaussianBlur(20))
m=Image.new('L',raw.size,0); ImageDraw.Draw(m).rectangle((-80,918,330,1400),fill=255)
raw=Image.composite(bl,raw,m.filter(ImageFilter.GaussianBlur(14)))
big=raw.resize((W,H),Image.LANCZOS)
SH=250
canvas=Image.new('RGB',(W,H))
top=ImageOps.flip(big.crop((0,0,W,SH))).filter(ImageFilter.GaussianBlur(8))
canvas.paste(top,(0,0)); canvas.paste(big.crop((0,0,W,H-SH)),(0,SH))
# soft darkening at top
g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
for y in range(0,800): d.line((0,y,W,y),fill=int(120*(1-y/800)))
canvas=Image.composite(Image.new('RGB',(W,H),(0,0,0)),canvas,g)
GOLD=(233,184,104); BROWN=(42,21,0); WH=(255,255,255); CX=540
def mont(size,w):
    f=ImageFont.truetype('fonts/Montserrat-VF.ttf',size); f.set_variation_by_axes([w]); return f
d=ImageDraw.Draw(canvas,'RGBA')
t='YEAR END SALE'; f=mont(40,800)
w=int(d.textlength(t,font=f)+110); h=88; y=240
grad=Image.new('RGB',(w,h))
gd=ImageDraw.Draw(grad)
c0=(247,208,136); c1=(214,148,58)
for x in range(w):
    k=x/(w-1); gd.line((x,0,x,h),fill=tuple(int(c0[i]+(c1[i]-c0[i])*k) for i in range(3)))
mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
canvas.paste(grad,(CX-w//2,y-h//2),mk)
d.text((CX,y-1),t,font=f,fill=BROWN,anchor='mm')
f2=mont(124,900)
def sh(txt,yy,col):
    d.text((CX,yy+6),txt,font=f2,fill=(0,0,0,110),anchor='mm')
    d.text((CX,yy),txt,font=f2,fill=col,anchor='mm')
sh("Beli 2",375,WH); sh("Percuma 1",510,GOLD)
canvas.save('cover_yearend_advance_night_spa_v6.png')
