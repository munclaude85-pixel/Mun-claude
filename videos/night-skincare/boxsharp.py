# Keep the yellow product box sharp: copy it back from the original footage. Run after blur.py.
import subprocess, os, sys, numpy as np, cv2
W,H=1080,1920
def reader(p): return subprocess.Popen(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
def frame(r):
    b=r.stdout.read(W*H*3)
    return np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else None
def boxmask(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    y=cv2.inRange(hsv,(20,80,110),(34,255,255))
    y[:500]=0; y[1500:]=0; y[:,850:]=0          # only where the box sits on the dashboard
    y=cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(y)
    keep=[k for k in range(1,n) if st[k,cv2.CC_STAT_AREA]>600]
    m=np.zeros((H,W),np.uint8)
    if keep:
        pts=cv2.findNonZero(np.isin(lab,keep).astype(np.uint8))
        cv2.fillConvexPoly(m,cv2.convexHull(pts),255)
        m=cv2.dilate(m,np.ones((9,9),np.uint8))
    return cv2.GaussianBlur(m,(0,0),3).astype(np.float32)/255
if __name__=="__main__":
    o,b=reader("assets/footage.mp4"),reader("assets/footage-blur.mp4")
    w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-",
        "-c:v","libx264","-crf","18","-g","30","-keyint_min","30","-pix_fmt","yuv420p","assets/footage-box.mp4"],stdin=subprocess.PIPE)
    while True:
        f,g=frame(o),frame(b)
        if f is None or g is None: break
        a=boxmask(f)[...,None]
        w.stdin.write((f*a+g*(1-a)).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait(); os.replace("assets/footage-box.mp4","assets/footage-blur.mp4")
