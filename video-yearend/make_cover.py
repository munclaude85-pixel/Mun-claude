from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
base=Image.open('build/end.png').convert('RGB').resize((W,H),Image.LANCZOS)
# darken top for legibility
g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
for y in range(0,900): d.line((0,y,W,y),fill=int(150*(1-y/900)))
base=Image.composite(Image.new('RGB',(W,H),(0,0,0)),base,g)
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
GOLD=(248,190,72); WH=(255,255,255); CX=540
d=ImageDraw.Draw(base,'RGBA')
# pill
f=ImageFont.truetype(F%'ExtraBold',42); t='YEAR END SALE'
w=d.textlength(t,font=f)+90; h=86; y=300
d.rounded_rectangle((CX-w/2,y-h/2,CX+w/2,y+h/2),radius=h/2,fill=(20,20,20,235))
d.text((CX,y+2),t,font=f,fill=GOLD,anchor='mm')
# headline
f2=ImageFont.truetype(F%'Black',150)
d.text((CX,450),'Beli 2',font=f2,fill=WH,anchor='mm',stroke_width=3,stroke_fill=(0,0,0,120))
d.text((CX,610),'Percuma 1',font=f2,fill=GOLD,anchor='mm',stroke_width=3,stroke_fill=(0,0,0,120))
base.save('cover_yearend_advance_night_spa.png')
