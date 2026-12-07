import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
V={1:('3LangkahPagi',['PAGI SIBUK?','CARA PAKAI HYDRA FRESH','DALAM 3 LANGKAH']),
2:('TeksturDariDekat',['TEKSTUR HYDRA FRESH','DARI DEKAT']),
3:('1Balang3Fungsi',['1 BALANG, 3 FUNGSI.','BETUL KE?']),
4:('MaksudSPF50PA',['SPF50+ PA++++','TU MAKSUDNYA APA?']),
7:('HalalBuktiSains',['HYDRA FRESH','HALAL KE?']),
8:('PilihSaiz',['5G, 15G ATAU 30G?','SAIZ MANA SESUAI?']),
9:('3TipPakai',['3 TIP PAKAI','TINTED MOISTURISER']),
10:('SPFDalamPejabat',['DALAM PEJABAT','PUN PERLU SPF?'])}
T=float(sys.argv[1]) if len(sys.argv)>1 else 0.1
for v,(n,lines) in V.items():
    src=f'final/CHARMS_HydraFresh_V{v}_{n}.mp4'; fr=f'covers/_f{v}.png'
    if v==1: fr='covers/_src1.png'  # product frame so the title never covers the talent's face
    else: subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(T),'-i',src,'-frames:v','1',fr],check=True)
    im=Image.open(fr).convert('RGB'); d=ImageDraw.Draw(im)
    font=ImageFont.truetype(F,64); pad_x,pad_y,gap=34,20,10
    sizes=[d.textbbox((0,0),l,font=font) for l in lines]
    w=max(b[2]-b[0] for b in sizes)+2*pad_x
    lh=max(b[3]-b[1] for b in sizes); h=len(lines)*lh+(len(lines)-1)*gap+2*pad_y+10
    x0=(1080-w)//2; y0=1180
    d.rectangle([x0,y0,x0+w,y0+h],fill='white')
    y=y0+pad_y
    for l,b in zip(lines,sizes):
        tw=b[2]-b[0]; x=(1080-tw)//2-b[0]; yy=y-b[1]
        d.text((x-4,yy),l,font=font,fill=(37,244,238))
        d.text((x+4,yy),l,font=font,fill=(254,44,85))
        d.text((x,yy),l,font=font,fill=(22,22,22))
        y+=lh+gap
    im.save(f'covers/cover_V{v}.jpg',quality=92)
