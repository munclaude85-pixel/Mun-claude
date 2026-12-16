from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; CX=500
def mont(size,w):
    f=ImageFont.truetype('fonts/Montserrat-VF.ttf',size); f.set_variation_by_axes([w]); return f
BROWN=(42,21,0); CREAM=(255,238,200)
# background gradient (gold, same family as the cover pill)
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
c0=(248,210,140); c1=(214,148,58)
for y in range(H):
    k=y/(H-1); d.line((0,y,W,y),fill=tuple(int(c0[i]+(c1[i]-c0[i])*k) for i in range(3)))
bg.save('build/ec_bg.png')
def layer(name,fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(im),im); im.save(f'build/{name}.png')
def a(d,im):
    f=mont(44,800); t='YEAR END SALE  ·  BELI 2 PERCUMA 1'
    d.text((CX,450),t,font=f,fill=BROWN,anchor='mm')
    d.line((CX-300,510,CX+300,510),fill=BROWN,width=4)
def b(d,im):
    f=mont(120,900)
    d.text((CX,700),'MASUK LIVE',font=f,fill=BROWN,anchor='mm')
    d.text((CX,830),'SEKARANG',font=f,fill=BROWN,anchor='mm')
def c(d,im):
    f=mont(46,700); t='atau cuba tengok bakul kuning'
    w=d.textlength(t,font=f)+100; h=100; y=1010
    d.rounded_rectangle((CX-w/2,y-h/2,CX+w/2,y+h/2),radius=h/2,fill=BROWN+(255,))
    d.text((CX,y-1),t,font=f,fill=CREAM,anchor='mm')
layer('ec_a',a); layer('ec_b',b); layer('ec_c',c)
