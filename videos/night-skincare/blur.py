# Blur the background of the footage and lightly smooth skin on the hand.
import sys, subprocess, numpy as np, cv2
from rembg import new_session, remove
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
only = [int(a) for a in sys.argv[3:]]
W, H = 1080, 1920
ses = new_session("isnet-general-use")
rd = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
wr = None if only else subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-",
    "-c:v","libx264","-crf","18","-g","30","-keyint_min","30","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
prev, i = None, 0
while True:
    b = rd.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    used = 58 <= i < 172 or 238 <= i < 382   # frames the edit plays
    if not only and not used: wr.stdin.write(b); prev = None
    if (not only and used) or i in only:
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        m = np.array(remove(Image.fromarray(f[:,:,::-1]), session=ses, only_mask=True), np.float32)/255
        # the model sometimes drops the hand: add the skin region that touches the jar
        yc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
        sk = cv2.inRange(yc, (45,139,86), (250,188,132))
        sk = cv2.morphologyEx(sk, cv2.MORPH_OPEN, np.ones((7,7),np.uint8))
        near = cv2.dilate((m > 0.5).astype(np.uint8), np.ones((41,41),np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(sk)
        hand = np.zeros_like(sk)
        for k in range(1, n):
            if st[k, cv2.CC_STAT_AREA] > 8000 and near[lab == k].any(): hand[lab == k] = 255
        hand = cv2.morphologyEx(hand, cv2.MORPH_CLOSE, np.ones((31,31),np.uint8))
        cnt, _ = cv2.findContours(hand, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(hand, cnt, -1, 255, -1)   # fill the ring and other holes
        m = np.maximum(m, hand.astype(np.float32)/255)
        if prev is not None and not only: m = 0.75*m + 0.25*prev   # steady the edge between frames
        prev = m
        a = cv2.GaussianBlur(np.clip((m-0.25)/0.5, 0, 1), (0,0), 2.5)[...,None]
        # background blur that does not bleed the foreground into its surroundings
        w = (1 - cv2.dilate((m > 0.3).astype(np.uint8), np.ones((15,15),np.uint8))).astype(np.float32)
        num = cv2.GaussianBlur(f.astype(np.float32)*w[...,None], (0,0), 14)
        den = cv2.GaussianBlur(w, (0,0), 14)[...,None]
        bg = np.where(den > 0.02, num/np.maximum(den,1e-3), cv2.GaussianBlur(f.astype(np.float32),(0,0),14))
        # subtle skin smoothing, skin-coloured pixels of the foreground only
        ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
        skin = cv2.inRange(ycc, (40,138,85), (245,185,135)).astype(np.float32)/255
        skin = cv2.GaussianBlur(skin, (0,0), 4)[...,None] * 0.65
        soft = cv2.bilateralFilter(f, 11, 40, 9)
        fg = f*(1-skin) + soft*skin
        res = np.clip(fg*a + bg*(1-a), 0, 255).astype(np.uint8)
        if only: cv2.imwrite(f"{out}_{i}.jpg", res); cv2.imwrite(f"{out}_{i}_m.jpg", (m*255).astype(np.uint8))
        else: wr.stdin.write(res.tobytes())
    i += 1
if wr: wr.stdin.close(); wr.wait()
