# Haluskan kulit tangan sahaja (ikut warna kulit). Guna: python3 smooth.py assets/a.mp4 ...
import os, subprocess, sys
import cv2, numpy as np
def zone(name, W, H):
    """Kawasan tangan bagi setiap klip (pecahan lebar, tinggi), supaya krim dan kotak tak terkena."""
    name = name.split("_")[-1].split(".")[0]
    z = np.zeros((H, W), np.uint8)
    def box(x0, y0, x1, y1): z[int(y0*H):int(y1*H), int(x0*W):int(x1*W)] = 255
    if name == "pegang": box(0, .2, .56, 1)
    elif name == "bekas": box(0, .34, .17, 1); box(0, .63, .45, 1)
    elif name == "belah": box(0, .15, .17, 1); box(0, .8, .34, 1)
    return z
# Garisan luar produk pada bingkai ke-24 (koordinat grid 600x1066).
PRODUCT = {
 "pegang": [[(108,132),(192,132),(198,248),(246,252),(272,378),(336,418),(392,730),(372,784),(200,822),(158,818),(122,762),(94,500),(108,398),(96,262),(108,250)]],
 "bekas": [[(30,326),(376,326),(378,380),(410,430),(362,642),(220,680),(78,668),(38,622),(-2,450),(30,380)]],
 "belah": [[(155,128),(307,128),(307,250),(367,340),(362,534),(98,534),(96,330),(153,250)],
           cv2.ellipse2Poly((228,724),(214,204),0,0,360,10).tolist()],
}
def product_masks(path):
    """Ikut pergerakan produk dari bingkai rujukan, supaya label dan kaca kekal asal."""
    name = os.path.basename(path).split(".")[0]
    cap = cv2.VideoCapture(path); frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        frames.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
    cap.release()
    ref = min(24, len(frames)-1)
    orb = cv2.ORB_create(3000); match = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    result = []
    polys = [(np.array(p, np.float32) * 1.8) for p in PRODUCT[name]]
    bases = []
    for p in polys:
        base = np.zeros(frames[0].shape, np.uint8); cv2.fillPoly(base, [p.astype(np.int32)], 255)
        base = cv2.dilate(base, np.ones((3,3), np.uint8))
        bases.append((base, orb.detectAndCompute(frames[ref], base)))
    for g in frames:
        kp2, d2 = orb.detectAndCompute(g, None)
        total = np.zeros(g.shape, np.uint8)
        for base, (kp1, d1) in bases:
            M = None
            pairs = match.match(d1, d2)
            if len(pairs) >= 8:
                M, _ = cv2.estimateAffinePartial2D(np.float32([kp1[m.queryIdx].pt for m in pairs]),
                    np.float32([kp2[m.trainIdx].pt for m in pairs]), ransacReprojThreshold=4)
            total |= base if M is None else cv2.warpAffine(base, M, (g.shape[1], g.shape[0]))
        result.append(total)
    return result
for path in sys.argv[1:]:
    products = product_masks(path); n = -1; prev = None
    cap = cv2.VideoCapture(path)
    tmp = path + ".tmp.mp4"
    out = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-",
        "-c:v","libx264","-crf","18","-g","30","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok: break
        n += 1
        y, cr, cb = cv2.split(cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb))
        # Julat longgar supaya bahagian kulit yang terang dan gelap sama-sama kena.
        m = ((cr > 134) & (cr < 185) & (cb > 75) & (cb < 132) & (y > 20) & (y < 240)).astype(np.uint8) * 255
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7,7), np.uint8))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25,25), np.uint8))
        # Tangan sentiasa bersambung ke tepi bingkai; krim di dalam bekas tidak.
        _, lab, st, _ = cv2.connectedComponentsWithStats(m)
        H, W = m.shape
        keep = [k for k in range(1, len(st)) if st[k,4] > 6000 and
                (st[k,0] <= 2 or st[k,1] <= 2 or st[k,0]+st[k,2] >= W-2 or st[k,1]+st[k,3] >= H-2)]
        m = np.isin(lab, keep).astype(np.uint8) * 255
        m = cv2.bitwise_and(m, zone(os.path.basename(path), W, H))
        if os.environ.get("MASK"): cv2.imwrite(os.environ["MASK"] + "_" + os.path.basename(path) + ".jpg", np.where((m > 0)[...,None] & (products[n] == 0)[...,None], f // 2 + np.array([0,128,0], np.uint8), f))
        keepout = products[n]
        m = cv2.GaussianBlur(m, (21,21), 0)
        m = cv2.bitwise_and(m, cv2.GaussianBlur(255 - keepout, (7,7), 0)).astype(np.float32)[..., None] / 255
        m = m if prev is None else 0.6 * m + 0.4 * prev
        prev = m
        m = m * 0.7
        soft = f
        for _ in range(2): soft = cv2.bilateralFilter(soft, 13, 35, 9)
        out.stdin.write(np.clip(f * (1 - m) + soft * m, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close(); out.wait(); cap.release()
    os.replace(tmp, path)
    print("siap", path)
