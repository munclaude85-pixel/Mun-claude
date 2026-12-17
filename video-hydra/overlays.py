from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; CX=500
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def inter(w,s): return ImageFont.truetype(F%w,s)
def mont(size,w):
    f=ImageFont.truetype('Montserrat-VF.ttf',size); f.set_variation_by_axes([w]); return f
GOLD=(240,200,110,255); WH=(255,255,255,255); RED=(140,29,58,245); BROWN=(42,21,0,255); CREAM=(255,238,200,255)
def new(): return Image.new('RGBA',(W,H),(0,0,0,0))
def text(im,t,y,f,fill,stroke=5):
    ImageDraw.Draw(im).text((CX,y),t,font=f,fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=(0,0,0,200))
def pill(im,t,y,f,bg,fg,border=None,pad=(46,26)):
    d=ImageDraw.Draw(im); w=min(d.textlength(t,font=f)+pad[0]*2,860); h=f.size*1.18+pad[1]*2-f.size*0.18
    x0=CX-w/2; y0=y-h/2
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+w,y0+h+8),radius=h/2,fill=(0,0,0,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=h/2,fill=bg,outline=border,width=4 if border else 0)
    d.text((CX,y),t,font=f,fill=fg,anchor='mm')
# S1 hook
i=new(); text(i,'YEAR END SALE',240,inter('ExtraBold',44),GOLD,3); text(i,'STOP SCROLL!',325,inter('Black',84),WH)
pill(i,'BELI 2 PERCUMA 1',1180,inter('Black',66),RED,WH,border=GOLD); i.save('build/o_s1.png')
# promo cards: bg + overlay
src={'1':'/tmp/claude-0/s/840942911590/scratchpad/dl/img_c.jpg','2':'/tmp/claude-0/s/840942911590/scratchpad/dl/img_b.jpg','3':'/tmp/claude-0/s/840942911590/scratchpad/dl/img_a.jpg'}
names={'1':'HYDRA FRESH','2':'ADVANCE NIGHT SPA','3':'INTELLIGENCE SERUM'}
for k in '123':
    bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(110-60*t),int(18-8*t),int(42-20*t)))
    bg.paste(Image.open(src[k]).convert('RGB').crop((0,330,1080,1030)),(0,670)); bg.save(f'build/bg_c{k}.png')
    o=new(); text(o,'YEAR END SALE',215,inter('ExtraBold',44),GOLD,3)
    text(o,'BELI 2 PERCUMA 1',320,inter('Black',70),WH,5)
    text(o,'CEPAT-CEPAT, STOK MASIH ADA',430,inter('Black',50),GOLD,5)
    o.save(f'build/o_c{k}.png')
# gold end card
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg); c0=(248,210,140); c1=(214,148,58)
for y in range(H):
    k=y/(H-1); d.line((0,y,W,y),fill=tuple(int(c0[j]+(c1[j]-c0[j])*k) for j in range(3)))
bg.save('build/ec_bg.png')
a=new(); d=ImageDraw.Draw(a); d.text((CX,450),'YEAR END SALE  ·  BELI 2 PERCUMA 1',font=mont(44,800),fill=BROWN,anchor='mm'); d.line((CX-300,510,CX+300,510),fill=BROWN,width=4); a.save('build/ec_a.png')
b=new(); d=ImageDraw.Draw(b); f=mont(120,900); d.text((CX,700),'MASUK LIVE',font=f,fill=BROWN,anchor='mm'); d.text((CX,830),'SEKARANG',font=f,fill=BROWN,anchor='mm'); b.save('build/ec_b.png')
c=new(); d=ImageDraw.Draw(c); f=mont(44,700); t='ataupun tengok dekat bakul kuning'; w=d.textlength(t,font=f)+100; h=100; y=1010
d.rounded_rectangle((CX-w/2,y-h/2,CX+w/2,y+h/2),radius=h/2,fill=BROWN); d.text((CX,y-1),t,font=f,fill=CREAM,anchor='mm'); c.save('build/ec_c.png')
# S4 final footage overlay
o=new(); text(o,'BELI 2 PERCUMA 1',260,inter('Black',64),WH,4); o.save('build/o_s4.png')

caps=[(0,1.5,'Korang, cuba tengok'),(1.5,4.2,'semua diskaun ni, semuanya ada GIFT!'),(4.25,6.7,'Jadi kalau korang nak harga runtuh,'),(6.75,9.2,'jom masuk LIVE sekarang,'),(9.25,10.2,'ataupun tengok dekat bakul kuning.'),(10.25,11.7,'Sementara stok masih ada.')]
for i,(a,b,t) in enumerate(caps):
    o=new(); text(o,t,1395,inter('ExtraBold',46),WH,6); o.save(f'build/cap{i}.png')
