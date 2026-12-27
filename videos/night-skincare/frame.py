# Put a 1080x1920 video inside the cream "NIGHT ROUTINE" frame. Usage: frame.py in.mp4 out.mp4
import sys, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
card=Image.new('RGBA',(1080,1920),'#f3e9dc'); d=ImageDraw.Draw(card)
d.rounded_rectangle((50,170,1029,1749),48,fill=(0,0,0,0))
for y,t,s in ((60,'NIGHT ROUTINE',62),(1795,'CHARMS Advance Night Spa',48)):
    d.text((540-d.textlength(t,font=F(s))/2,y),t,font=F(s),fill='#6b4a2b')
png=os.path.join(tempfile.mkdtemp(),'card.png'); card.save(png)
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-i',png,'-filter_complex',
  '[0:v]scale=980:-2,crop=980:1580,pad=1080:1920:50:170[v];[v][1:v]overlay,format=yuv420p',
  '-c:v','libx264','-crf','20','-c:a','copy','-movflags','+faststart',sys.argv[2]],check=True)
