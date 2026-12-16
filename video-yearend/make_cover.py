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
FD='fonts/Poppins-%s.ttf'
GOLD=(246,194,100); PILL=(252,214,148); BROWN=(52,26,0); WH=(255,255,255); CX=540
d=ImageDraw.Draw(canvas,'RGBA')
f=ImageFont.truetype(FD%'SemiBold',40); t='YEAR END SALE'
w=d.textlength(t,font=f)+96; h=84; y=240
d.rounded_rectangle((CX-w/2,y-h/2,CX+w/2,y+h/2),radius=h/2,fill=PILL+(255,))
d.text((CX,y-2),t,font=f,fill=BROWN,anchor='mm')
f2=ImageFont.truetype(FD%'ExtraBold',128)
def sh(txt,yy,col):
    d.text((CX+0,yy+6),txt,font=f2,fill=(0,0,0,110),anchor='mm')
    d.text((CX,yy),txt,font=f2,fill=col,anchor='mm')
sh("Beli 2",375,WH); sh("Percuma 1",510,GOLD)
canvas.save('cover_yearend_advance_night_spa_v4.png')
