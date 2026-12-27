# Blur the background of the footage.
import sys, subprocess, numpy as np, cv2
from rembg import new_session, remove
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
ses = new_session("isnet-general-use")
rd = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-",
    "-c:v","libx264","-crf","18","-g","30","-keyint_min","30","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
def rawmask(f):
    m = np.array(remove(Image.fromarray(f[:,:,::-1]), session=ses, only_mask=True), np.float32)/255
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
    cv2.drawContours(hand, cnt, -1, 255, -1)
    base = np.maximum((m*255).astype(np.uint8), hand)
    return refine(f, base)

def refine(f, base):
    # follow the real edges of the fingers (shaded sides were being left to the blur)
    sm = cv2.resize(f, (W//2, H//2)); b = cv2.resize(base, (W//2, H//2)) > 127
    k = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    u = b.astype(np.uint8)
    g = np.full(u.shape, cv2.GC_BGD, np.uint8)
    g[cv2.dilate(u, k(61)) > 0] = cv2.GC_PR_BGD
    g[b] = cv2.GC_PR_FGD
    g[cv2.erode(u, k(17)) > 0] = cv2.GC_FGD
    cv2.setRNGSeed(1)
    cv2.grabCut(sm, g, None, np.zeros((1,65)), np.zeros((1,65)), 4, cv2.GC_INIT_WITH_MASK)
    cut = ((g == cv2.GC_FGD) | (g == cv2.GC_PR_FGD)).astype(np.uint8)
    cut = cv2.morphologyEx(cut, cv2.MORPH_CLOSE, k(9))
    # never smaller than before, and a few pixels of margin so no edge is eaten
    out = cv2.dilate(cut | u, k(7))
    return cv2.resize(out*255, (W, H), interpolation=cv2.INTER_LINEAR)

# pass 1: a mask for every frame the edit plays
RANGES = [(58,172),(238,382)]
frames, masks, i = [], {}, 0
while True:
    b = rd.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    frames.append(b)
    if any(a <= i < z for a,z in RANGES): masks[i] = rawmask(np.frombuffer(b,np.uint8).reshape(H,W,3))
    i += 1

# pass 2: steady each mask with its neighbours, moved along with the picture
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gray = {k: cv2.resize(cv2.cvtColor(np.frombuffer(frames[k],np.uint8).reshape(H,W,3), cv2.COLOR_BGR2GRAY), (W//2,H//2)) for k in masks}
gx, gy = np.meshgrid(np.arange(W//2,dtype=np.float32), np.arange(H//2,dtype=np.float32))
small = {k: cv2.resize(v,(W//2,H//2)) for k,v in masks.items()}
for k, b in enumerate(frames):
    if k not in masks: wr.stdin.write(b); continue
    stack = [small[k]]
    for j in range(k-5, k+6):
        if j == k or j not in masks or any((a <= k < z) != (a <= j < z) for a,z in RANGES): continue
        fl = dis.calc(gray[k], gray[j], None)
        stack.append(cv2.remap(small[j], gx+fl[...,0], gy+fl[...,1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    m = cv2.resize(np.median(np.stack(stack),axis=0).astype(np.float32)/255, (W,H))
    f = np.frombuffer(b,np.uint8).reshape(H,W,3)
    a = cv2.GaussianBlur(np.clip((m-0.25)/0.5,0,1), (0,0), 4)[...,None]
    w = (1 - cv2.dilate((m > 0.3).astype(np.uint8), np.ones((15,15),np.uint8))).astype(np.float32)
    ff = f.astype(np.float32)
    num = cv2.GaussianBlur(ff*w[...,None], (0,0), 14); den = cv2.GaussianBlur(w, (0,0), 14)[...,None]
    bg = np.where(den > 0.02, num/np.maximum(den,1e-3), cv2.GaussianBlur(ff,(0,0),14))
    fg = f   # the hand is left untouched; only the background is blurred
    wr.stdin.write(np.clip(fg*a + bg*(1-a), 0, 255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait()
