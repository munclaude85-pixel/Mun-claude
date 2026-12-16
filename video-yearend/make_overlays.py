from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
W,H=1080,1920
CX=500  # centre of safe box x 60..940
def font(w,s): return ImageFont.truetype(F%w,s)
def new(): return Image.new('RGBA',(W,H),(0,0,0,0))
def text(img,t,y,size,fill,weight='Black',stroke=6,anchor_cx=CX,sc=(0,0,0,200)):
    d=ImageDraw.Draw(img); f=font(weight,size)
    d.text((anchor_cx,y),t,font=f,fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=sc)
def pill(img,t,y,size,bg,fg,pad=(46,26),border=None,weight='Black',maxw=860,lines=None):
    d=ImageDraw.Draw(img); f=font(weight,size)
    ls=lines or [t]
    ws=[d.textlength(l,font=f) for l in ls]
    w=min(max(ws)+pad[0]*2,maxw); lh=size*1.18; h=lh*len(ls)+pad[1]*2-size*0.18
    x0=CX-w/2; y0=y-h/2
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+w,y0+h+8),radius=h/2 if len(ls)==1 else 60,fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(sh)
    d=ImageDraw.Draw(img)
    d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=h/2 if len(ls)==1 else 60,fill=bg,outline=border,width=4 if border else 0)
    for i,l in enumerate(ls):
        d.text((CX,y0+pad[1]-size*0.02+lh*i+lh/2-size*0.1),l,font=f,fill=fg,anchor='mm')
RED=(140,29,58,245);GOLD=(240,200,110,255);WH=(255,255,255,255);YEL=(255,210,60,255);DK=(58,21,0,255)
# S1
i=new(); text(i,'YEAR END SALE',240,44,GOLD,'ExtraBold',3); text(i,'STOP SCROLL!',325,84,WH,'Black',5); pill(i,'',1180,70,RED,WH,border=GOLD,lines=['BELI 2 PERCUMA 1']); i.save('build/o1.png')
# S2
i=new(); pill(i,'',250,48,RED,WH,border=GOLD,lines=['ADVANCE NIGHT SPA'])
text(i,'Langkah terakhir rutin malam',350,56,WH,'Black',4)
pill(i,'',1190,48,(0,0,0,150),WH,weight='Bold',lines=['Niacinamide · Sodium Hyaluronate','Tripeptide-56'],pad=(34,24)); i.save('build/o2.png')
# S3 text (over promo)
i=new(); text(i,'YEAR END SALE',230,46,GOLD,'ExtraBold',3); text(i,'BELI 2',330,120,GOLD,'Black',6); text(i,'PERCUMA 1',440,76,WH,'Black',5)
pill(i,'',1400,50,RED,WH,border=GOLD,lines=['Sementara stok masih ada']); i.save('build/o3.png')
# S4
i=new(); text(i,'YEAR END SALE',240,44,GOLD,'ExtraBold',3); text(i,'BELI 2 PERCUMA 1',320,62,WH,'Black',4)
pill(i,'',1195,74,YEL,DK,lines=['MASUK LIVE','SEKARANG'],pad=(60,34)); pill(i,'',1375,40,(0,0,0,170),WH,weight='Bold',lines=['atau cuba tengok bakul kuning'],pad=(34,20)); i.save('build/o4.png')
# S3 background: gradient + promo crop (no logo)
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line((0,y,W,y),fill=(int(110-60*t),int(18-8*t),int(42-20*t)))
src=Image.open('/tmp/claude-0/s/840942911590/scratchpad/dl/img_b.jpg').convert('RGB').crop((0,330,1080,1030))
bg.paste(src,(0,670)); bg.save('build/bg3.png')
