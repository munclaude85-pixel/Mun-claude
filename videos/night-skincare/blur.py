# Blur the background of the footage.
import os, sys, subprocess, numpy as np, cv2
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

# the Advance Night Spa box stays sharp: find it in every frame by matching its print
# against frame 300, then move the outline drawn on that frame along with it
BOX = np.float32([(60,633),(455,685),(534,740),(515,1020),(43,1010),(40,920),(55,695)])
_ref = subprocess.run(["ffmpeg","-v","error","-i",src,"-vf","select=eq(n\\,300)","-frames:v","1",
    "-f","rawvideo","-pix_fmt","gray","-"], capture_output=True).stdout
_ref = np.frombuffer(_ref, np.uint8).reshape(H, W)
_sift = cv2.SIFT_create(contrastThreshold=0.02)
_roi = np.zeros((H,W), np.uint8); cv2.fillPoly(_roi, [BOX.astype(np.int32)], 255)
_kr, _dr = _sift.detectAndCompute(_ref, _roi)

def sliver(f):
    # only a corner of the box showing at the left edge: take its yellow directly
    out = np.zeros((H,W), np.uint8)
    hsv = cv2.cvtColor(f[800:1300, :160], cv2.COLOR_BGR2HSV)
    y = cv2.morphologyEx(cv2.inRange(hsv, (17,70,110), (38,255,255)), cv2.MORPH_CLOSE, np.ones((15,15),np.uint8))
    out[800:1300, :160] = cv2.dilate(y, np.ones((9,9),np.uint8))
    return out

def boxmove(f):
    # how the box sits in this frame compared with frame 300, or None if it cannot be found
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    where = np.zeros((H,W), np.uint8); where[350:1500, :750] = 255
    k, d = _sift.detectAndCompute(g, where)
    if d is None or len(k) < 2: return None
    good = [m for m,n in cv2.BFMatcher().knnMatch(_dr, d, k=2) if m.distance < 0.82*n.distance]
    if len(good) < 5: return None
    M, inl = cv2.estimateAffinePartial2D(np.float32([_kr[m.queryIdx].pt for m in good]),
        np.float32([k[m.trainIdx].pt for m in good]), ransacReprojThreshold=4)
    if M is None or inl.sum() < 10 or not 0.6 < np.hypot(M[0,0], M[1,0]) < 1.6: return None
    return M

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
    i += 1

cache = 'assets/masks.npz'
if os.path.exists(cache):
    masks = {int(k): v for k, v in np.load(cache).items()}
else:
    masks = {k: rawmask(np.frombuffer(b,np.uint8).reshape(H,W,3)) for k, b in enumerate(frames) if any(a <= k < z for a,z in RANGES)}
    np.savez_compressed(cache, **{str(k): v for k, v in masks.items()})

# the box: sharp in every frame; where the match fails, borrow from the nearest frame that has one
moves = {k: boxmove(np.frombuffer(frames[k],np.uint8).reshape(H,W,3)) for k in masks if k >= 238}
found = [k for k,M in moves.items() if M is not None]
print('box found in', len(found), 'of', len(moves), 'frames')

def gray1(k): return cv2.cvtColor(np.frombuffer(frames[k],np.uint8).reshape(H,W,3), cv2.COLOR_BGR2GRAY)
def follow(j, k):
    # carry the box from frame j to the next frame k using what moves around it (not the hand or jar)
    a, b = gray1(j), gray1(k)
    where = np.where(masks[j] > 127, 0, 255).astype(np.uint8)
    where[:250] = 0; where[1500:] = 0; where[:, 700:] = 0
    cv2.fillPoly(where, [cv2.transform(BOX[None], moves[j])[0].astype(np.int32)], 255)
    where[masks[j] > 127] = 0
    p = cv2.goodFeaturesToTrack(a, 400, 0.005, 7, mask=where)
    q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(31,31), maxLevel=4)
    T, _ = cv2.estimateAffinePartial2D(p[ok[:,0]==1], q[ok[:,0]==1], ransacReprojThreshold=3)
    return (np.vstack([T,[0,0,1]]) @ np.vstack([moves[j],[0,0,1]]))[:2]

keys = sorted(moves)
for order in (keys, keys[::-1]):
    for j, k in zip(order, order[1:]):
        if moves[k] is None and moves[j] is not None and abs(j-k) == 1: moves[k] = follow(j, k)
for k in masks:
    if k < 238:
        box = sliver(np.frombuffer(frames[k],np.uint8).reshape(H,W,3))
    else:
        j = k
        box = np.zeros((H,W), np.uint8)
        cv2.fillPoly(box, [cv2.transform(BOX[None], moves[j])[0].astype(np.int32)], 255)
    masks[k] = np.maximum(masks[k], box)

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
