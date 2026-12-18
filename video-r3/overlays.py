from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; CX=500
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def inter(w,s): return ImageFont.truetype(F%w,s)
def mont(size,w):
    f=ImageFont.truetype('Montserrat-VF.ttf',size); f.set_variation_by_axes([w]); return f
GOLD=(240,200,110,255); WH=(255,255,255,255); YEL=(255,205,40,255); BROWN=(42,21,0,255)
def new(): return Image.new('RGBA',(W,H),(0,0,0,0))
def text(im,t,y,f,fill,stroke=5):
    ImageDraw.Draw(im).text((CX,y),t,font=f,fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=(0,0,0,210))
def pill(im,t,y,f,bg,fg,pad=(50,24)):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f)+pad[0]*2; h=f.size+pad[1]*2
    d.rounded_rectangle((CX-w/2,y-h/2+6,CX+w/2,y+h/2+6),radius=22,fill=(0,0,0,110))
    d.rounded_rectangle((CX-w/2,y-h/2,CX+w/2,y+h/2),radius=22,fill=bg); d.text((CX,y),t,font=f,fill=fg,anchor='mm')
def gpill(im,t,y,f):  # gold gradient pill
    d=ImageDraw.Draw(im); w=int(d.textlength(t,font=f)+90); h=int(f.size*1.9)
    g=Image.new('RGBA',(w,h)); gd=ImageDraw.Draw(g)
    for x in range(w):
        k=x/(w-1); gd.line((x,0,x,h),fill=(int(247-33*k),int(208-60*k),int(136-78*k),255))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
    im.paste(g,(int(CX-w/2),int(y-h/2)),m); d.text((CX,y-1),t,font=f,fill=BROWN,anchor='mm')
P='/tmp/claude-0/s/840942911590/scratchpad/r3/'
# promo cards (Hydra, Night Spa, Serum): bg + overlay
src={'1':P+'p2.jpg','2':P+'p1.jpg','3':P+'p3.jpg'}
names={'1':'HYDRA FRESH','2':'ADVANCE NIGHT SPA','3':'INTELLIGENCE SERUM'}
for k in '123':
    bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H; d.line((0,y,W,y),fill=(int(110-60*t),int(18-8*t),int(42-20*t)))
    bg.paste(Image.open(src[k]).convert('RGB').crop((0,330,1080,1030)),(0,640)); bg.save(f'build/bg_c{k}.png')
    o=new(); gpill(o,'YEAR END SALE',230,mont(38,800))
    text(o,'BELI 2 PERCUMA 1',350,inter('Black',74),WH,5)
    text(o,names[k],455,inter('Black',54),GOLD,5)
    o.save(f'build/o_c{k}.png')
# footage overlays
o=new(); gpill(o,'YEAR END SALE',230,mont(38,800)); o.save('build/o_a.png')            # 0-1.0
o=new(); gpill(o,'CEPAT-CEPAT',230,mont(40,800)); text(o,'STOK MASIH ADA',350,inter('Black',84),WH,6); o.save('build/o_b.png')  # 3.9-6.9
o=new(); text(o,'NAK JIMAT?',250,inter('Black',74),WH,6); text(o,'MASUK LIVE',360,inter('Black',104),GOLD,6)
pill(o,'JOIN LIVE KITA SEKARANG',1040,inter('Black',46),YEL,BROWN); o.save('build/o_c.png')   # 6.9-end
# captions: (start,end,[(word,gold?)])
caps=[(0,1.3,[('Korang, kita ada',0)]),(1.3,3.4,[('Buy 2 Free 1',1),('ni,',0)]),(3.5,5.5,[('tapi siapa cepat,',0),('dia dapat',1)]),
 (5.5,6.9,[('sementara',0),('stok masih ada.',1)]),(6.9,8.8,[('Jadi kalau korang',0),('nak jimat,',1)]),(8.85,10.6,[('jom',0),('masuk live',1),('sekarang.',0)])]
for i,(a,b,ws) in enumerate(caps):
    o=new(); f=inter('ExtraBold',54); d=ImageDraw.Draw(o)
    full=' '.join(w for w,_ in ws); tw=d.textlength(full,font=f); x=CX-tw/2
    for w,g in ws:
        d.text((x,1385),w,font=f,fill=GOLD if g else WH,anchor='lm',stroke_width=7,stroke_fill=(0,0,0,220)); x+=d.textlength(w+' ',font=f)
    o.save(f'build/cap{i}.png')
