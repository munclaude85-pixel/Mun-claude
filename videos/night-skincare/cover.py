# Cover photo in the same cream frame as variant B. Usage: cover.py photo.png out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
photo=Image.open(sys.argv[1]).convert('RGB').resize((980,1742)).crop((0,81,980,1661))
card=Image.new('RGB',(1080,1920),'#f3e9dc'); m=Image.new('L',(980,1580),0)
ImageDraw.Draw(m).rounded_rectangle((0,0,979,1579),48,fill=255); card.paste(photo,(50,170),m); d=ImageDraw.Draw(card)
def text(y,t,s,ink,fill=None):
    f=F(s); w=d.textlength(t,font=f)
    if fill: d.rounded_rectangle((540-w/2-30,y,540+w/2+30,y+s*1.45),22,fill=fill); y+=s*.14
    d.text((540-w/2,y),t,font=f,fill=ink)
text(60,'NIGHT ROUTINE',62,'#6b4a2b'); text(1795,'CHARMS Advance Night Spa',48,'#6b4a2b')
text(300,'BANGUN PAGI,',104,'#1d1712','#ffd86b'); text(466,'MUKA KERING?',104,'#1d1712','white')
text(645,'Jangan skip night cream!',56,'white','#1d1712')
card.save(sys.argv[2],quality=93)
