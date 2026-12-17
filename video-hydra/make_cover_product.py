from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
GOLD=(233,184,104); BROWN=(42,21,0); WH=(255,255,255); CX=540
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line((0,y,W,y),fill=(int(120-70*t),int(20-10*t),int(45-24*t)))
img=Image.open('/tmp/claude-0/s/840942911590/scratchpad/dl/img_c.jpg').convert('RGB').crop((0,330,1080,1030))
bg.paste(img,(0,760))
def mont(s,w):
    f=ImageFont.truetype('fonts/Montserrat-VF.ttf',s); f.set_variation_by_axes([w]); return f
d=ImageDraw.Draw(bg,'RGBA')
t='YEAR END SALE'; f=mont(40,800); w=int(d.textlength(t,font=f)+110); h=88; y=240
grad=Image.new('RGB',(w,h)); gd=ImageDraw.Draw(grad); c0=(247,208,136); c1=(214,148,58)
for x in range(w):
    k=x/(w-1); gd.line((x,0,x,h),fill=tuple(int(c0[i]+(c1[i]-c0[i])*k) for i in range(3)))
mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
bg.paste(grad,(CX-w//2,y-h//2),mk); d.text((CX,y-1),t,font=f,fill=BROWN,anchor='mm')
f2=mont(124,900)
for txt,yy,c in (("Beli 2",375,WH),("Percuma 1",510,GOLD)):
    d.text((CX,yy+6),txt,font=f2,fill=(0,0,0,110),anchor='mm'); d.text((CX,yy),txt,font=f2,fill=c,anchor='mm')
bg.save('cover_hydra_produk.png'); bg.save('cover_hydra_produk.jpg',quality=95)
