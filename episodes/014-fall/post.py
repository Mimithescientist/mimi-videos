"""Turns the 3D frames (15 or 7.5 a second) into 30 smooth full-size frames in work/b. python3 post.py [t0 t1]"""
import cv2,numpy as np,glob,os,sys,re
H=os.path.dirname(os.path.abspath(__file__))+'/work/';os.makedirs(H+'b',exist_ok=True);F={}
for q in glob.glob(H+'f/*.jpg'):s,k=re.match(r'(.+)_(\d+)',os.path.basename(q)).groups();F.setdefault(s,{})[int(k)]=q
TL=[('hook',0,7.04),('hoist',7.04,13.44),('spring',13.44,16.72),('teeth',16.72,20.39),('hall',20.39,28.9),('fast',28.9,32.3),('gov',32.3,36.66),('jaws',36.66,37.94),('gov',37.94,39.19),('today',39.19,45.87),('tower',45.87,50.75),('snap',50.75,56.37),('woman',56.37,61.32),('rush',61.32,62.05),(None,62.05,62.77),('lives',62.77,69.01),('stop',69.01,75.67)]
CUT=[24.25,25.42];dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
def rd(q):
    if q not in C:
        if len(C)>6:C.pop(next(iter(C)))
        C[q]=cv2.imread(q)
    return C[q]
def mid(a,b,u):
    h,w=a.shape[:2];A,B=cv2.cvtColor(a,6),cv2.cvtColor(b,6);f=dis.calc(A,B,None);g=dis.calc(B,A,None);X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    p=cv2.remap(a,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=1);q=cv2.remap(b,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=1);r=cv2.addWeighted(p,1-u,q,u,0);m=cv2.GaussianBlur(np.clip((np.maximum(np.hypot(f[...,0],f[...,1]),np.hypot(g[...,0],g[...,1]))-13)/9,0,1),(0,0),3)[...,None]  # too fast to follow (shaft walls): keep the real frame
    return (r*(1-m)+(a if u<.5 else b)*m).astype(np.uint8)
r=[float(q) for q in sys.argv[1:3]] or [0,75.67]
for n in range(int(r[0]*30),int(r[1]*30)+1):
    t=n/30;s=next((s for s,a,b in TL if a<=t<b),'stop');o=f'{H}b/{n:05d}.jpg'
    if s is None:cv2.imwrite(o,np.zeros((1920,1080,3),np.uint8));continue
    K=sorted(F.get(s,{}));x=t*15
    if not K:continue
    a=max([k for k in K if k<=x+1e-6],default=K[0]);b=min([k for k in K if k>=x-1e-6],default=K[-1]);c=next((q for q in CUT if a/15<q<=b/15),None)
    if c:a=b=a if t<c else b
    I=rd(F[s][a]) if a==b else mid(rd(F[s][a]),rd(F[s][b]),(x-a)/(b-a))
    I=cv2.resize(I,(1080,1920),interpolation=cv2.INTER_LANCZOS4);I=cv2.addWeighted(I,1.55,cv2.GaussianBlur(I,(0,0),2.2),-.55,0);cv2.imwrite(o,I,[1,90])
