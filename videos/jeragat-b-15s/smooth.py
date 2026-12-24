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
    else:  # kacau: semua kecuali bekas krim di tengah
        z[:] = 255
        cv2.ellipse(z, (int(.5*W), int(.42*H)), (int(.40*W), int(.22*H)), 0, 0, 360, 0, -1)
    return z
for path in sys.argv[1:]:
    cap = cv2.VideoCapture(path)
    tmp = path + ".tmp.mp4"
    out = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-",
        "-c:v","libx264","-crf","18","-g","30","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok: break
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
        if os.environ.get("MASK"): cv2.imwrite(os.environ["MASK"] + "_" + os.path.basename(path) + ".jpg", np.where(m[...,None] > 0, f // 2 + np.array([0,128,0], np.uint8), f))
        m = cv2.GaussianBlur(m, (21,21), 0).astype(np.float32)[..., None] / 255
        soft = f
        for _ in range(3): soft = cv2.bilateralFilter(soft, 17, 55, 11)
        out.stdin.write(np.clip(f * (1 - m) + soft * m, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close(); out.wait(); cap.release()
    os.replace(tmp, path)
    print("siap", path)
