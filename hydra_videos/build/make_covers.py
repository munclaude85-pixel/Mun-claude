import os,shutil
R=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
C=[("01","Kulit kering?","Dah pakai moisturiser, <span class=y>masih kering?</span>"),
("02","Jeragat?","Makin nampak lepas kena <span class=y>matahari?</span>"),
("03","Kulit kusam?","Banyak produk, kulit <span class=y>tetap kusam?</span>"),
("11","Malas rutin panjang?","Tak suka skincare <span class=y>berlapis-lapis?</span>"),
("04","Halal ke?","Jom semak <span class=y>sampai DNA</span>"),
("05","Tona tak sekata?","Lindung dulu <span class=y>visible light</span>"),
("06","POV: Mak-mak sibuk","Tak sempat <span class=y>bersiap?</span>"),
("07","Masalah makeup","Foundation pecah <span class=y>tengah hari?</span>"),
("08","Umur 30-an","Kulit nampak <span class=y>letih?</span>"),
("09","Bajet RM100?","Mula dengan <span class=y>Protect</span>"),
("10","Halal · Diuji","Ramai <span class=y>percaya</span>")]
POS={'01': 'top', '02': 'mid', '04': 'top', '05': 'bot', '08': 'bot', '09': 'mid', '10': 'top', '03': 'top', '06': 'top', '07': 'bot', '11': 'high'}
T=open(R+"/hydra_videos/build/cover_tpl.html").read()
for n,p,h in C:
    d=f"{R}/hydra_videos/covers/c{n}"; os.makedirs(d+"/assets",exist_ok=True)
    for f in("package.json","hyperframes.json","meta.json"): shutil.copy(f"{R}/hydra_videos/p/v01/{f}",d)
    shutil.copy(f"{R}/hydra_videos/covers/frame_v{n}.png",d+"/assets/frame.png")
    open(d+"/index.html","w").write(T.replace("@@POS@@",POS[n]).replace("@@P@@",p).replace("@@H@@",h))
