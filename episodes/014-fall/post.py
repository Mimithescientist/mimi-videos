"""Turns the 3D frames (15 or 7.5 a second) into 30 smooth full-size frames in work/b. python3 post.py [t0 t1]"""
import cv2,numpy as np,glob,os,sys,re
H=os.path.dirname(os.path.abspath(__file__))+'/work/';os.makedirs(H+'b',exist_ok=True);F={}
for q in glob.glob(H+'f/*.jpg'):s,k,h_=re.match(r'(.+)_(\d+)(h?)',os.path.basename(q)).groups();F.setdefault(s,{})[int(k)+(.5 if h_ else 0)]=q
TL=[('hook',0,7.04),('hoist',7.04,13.44),('spring',13.44,16.72),('teeth',16.72,20.39),('hall',20.39,28.9),('fast',28.9,32.3),('gov',32.3,36.66),('jaws',36.66,37.94),('gov',37.94,39.19),('today',39.19,45.87),('tower',45.87,50.75),('snap',50.75,56.37),('woman',56.37,61.32),('rush',61.32,62.05),(None,62.05,62.77),('lives',62.77,69.01),('stop',69.01,75.67)]
CUT=[24.25,25.42];dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
def rd(q):
    if q not in C:
        if len(C)>6:C.pop(next(iter(C)))
        C[q]=cv2.imread(q)
    return C[q]
dis.setFinestScale(0);dis.setPatchSize(12);dis.setPatchStride(4);dis.setGradientDescentIterations(40);dis.setVariationalRefinementIterations(20);dis.setVariationalRefinementAlpha(60)
def field(A,B):  # smooth motion from tracked corners: keeps straight edges straight on blank bright panels
    o=cv2.goodFeaturesToTrack(A,1500,.004,7)
    if o is None:return None
    k=dict(winSize=(31,31),maxLevel=4);n,st,_=cv2.calcOpticalFlowPyrLK(A,B,o,None,**k);bk,_,_=cv2.calcOpticalFlowPyrLK(B,A,n,None,**k);ok=(st[:,0]==1)&(np.abs(bk-o).reshape(-1,2).max(1)<.7)
    if ok.sum()<40:return None
    o=o[ok].reshape(-1,2);d=n[ok].reshape(-1,2)-o;h,w=A.shape;W=np.zeros((h//4,w//4),np.float32);U=np.zeros((h//4,w//4,2),np.float32)
    for (x,y),v in zip(o,d):q=(min(h//4-1,int(y/4)),min(w//4-1,int(x/4)));W[q]+=1;U[q]+=v
    F=np.zeros_like(U);T=np.full_like(W,1e-6)
    for sg,wt in((3,1),(8,.05),(25,.002),(70,1e-4)):F+=wt*cv2.GaussianBlur(U,(0,0),sg)*sg*sg;T+=wt*cv2.GaussianBlur(W,(0,0),sg)*sg*sg
    return cv2.resize(F/T[...,None],(w,h),interpolation=1)
def mid(a,b,u):
    h,w=a.shape[:2];A,B=cv2.cvtColor(a,6),cv2.cvtColor(b,6);f=dis.calc(A,B,None);g=dis.calc(B,A,None);X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    bl=lambda q,s:cv2.GaussianBlur(q.astype(np.float32),(0,0),s)
    lit=np.clip(bl(cv2.dilate(((A>225)|(B>225)).astype(np.uint8)*(cv2.boxFilter(A.astype(np.float32),-1,(41,41))>120),np.ones((25,25))),5)*1.3,0,1)[...,None]
    e=np.hypot(*np.moveaxis(f+cv2.remap(g,X+f[...,0],Y+f[...,1],1,borderMode=1),-1,0));sp=np.maximum(np.hypot(f[...,0],f[...,1]),np.hypot(g[...,0],g[...,1]))
    m=np.clip(bl((e>4)&(sp>14),5)*2,0,1)[...,None]   # cannot be followed (shaft walls rushing by): keep the real frame
    F=field(A,B) if lit.max()>.1 else None
    if F is not None:f=f*(1-lit)+F*lit;g=g*(1-lit)-F*lit;m=m*(1-lit)
    p=cv2.remap(a,X-f[...,0]*u,Y-f[...,1]*u,1,borderMode=1);q=cv2.remap(b,X-g[...,0]*(1-u),Y-g[...,1]*(1-u),1,borderMode=1)
    return (cv2.addWeighted(p,1-u,q,u,0)*(1-m)+(a if u<.5 else b)*m).astype(np.uint8)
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
