# Haluskan kulit tangan sahaja (ikut warna kulit). Guna: python3 smooth.py assets/a.mp4 ...
import os, subprocess, sys
import cv2, numpy as np
for path in sys.argv[1:]:
    cap = cv2.VideoCapture(path)
    tmp = path + ".tmp.mp4"
    out = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-",
        "-c:v","libx264","-crf","18","-g","30","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok: break
        y, cr, cb = cv2.split(cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb))
        m = ((cr > 139) & (cr < 180) & (cb > 80) & (cb < 128) & (y > 35) & (y < 180)).astype(np.uint8) * 255
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9,9), np.uint8))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21,21), np.uint8))
        m = cv2.GaussianBlur(m, (31,31), 0).astype(np.float32)[..., None] / 255 * 0.95
        soft = f
        for _ in range(3): soft = cv2.bilateralFilter(soft, 17, 55, 11)
        out.stdin.write(np.clip(f * (1 - m) + soft * m, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close(); out.wait(); cap.release()
    os.replace(tmp, path)
    print("siap", path)
