"""Frames -> finished video in one pass: true or in-between frames, bloom, mist, words, sound.  python3 post.py FRAMES OUT.mp4 [--still t..]"""
import cv2,numpy as np,sys,os,glob,subprocess,re,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__));sys.argv,A=[sys.argv[0]],sys.argv[1:];SRC=A[0]
src=open(H_+'/../014-fall/post.py').read();i=src.index("dis=");j=src.index("r=[float(q)");exec(src[i:j])   # dis, field(), mid(): the smooth in-between maker from 014
W,H,FPS,END=1080,1920,30,42.5;F={int(os.path.basename(p)[:5]):p for p in glob.glob(SRC+'/*.jpg') if '_' not in os.path.basename(p)};K=sorted(F)
CUT=[0,3.2,6,9,13,15.2,16.7,18.6,21.2,23.2,26.3,29.5,32.5,35.4,39.6,99]
seg=lambda t:max(i for i,c in enumerate(CUT) if t>=c-1e-6)
FT='/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
TEAL=(150,255,238);GOLD=(255,214,140)
# start, end, words, color, x, y (center), size
TX=[(-.5,2.55,["It's","coming."],TEAL,232,900,92),(6.45,8.85,["There's nowhere","left to go."],TEAL,560,215,84),(10.55,12.85,["I'll always be","in front of you."],GOLD,540,250,88),(15.4,16.66,["If I just stand here…"],GOLD,540,250,84),(19.0,21.1,["Close your eyes."],GOLD,540,290,92),(36.9,41.4,["Then I'll always be","behind you."],TEAL,540,270,88)]
def card(lines,c,x,y,sz):
    f=ImageFont.truetype(FT,sz);f.set_variation_by_axes([600]);m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m)
    for i,l in enumerate(lines):d.text((x,y+(i-(len(lines)-1)/2)*sz*1.18),l,font=f,fill=255,anchor='mm')
    a=np.asarray(m,np.float32)/255;g=cv2.GaussianBlur(a,(0,0),22);s=cv2.GaussianBlur(a,(0,0),9);return a[...,None],g[...,None]*np.array(c[::-1],np.float32),np.clip(s*1.6,0,1)[...,None],(np.array(c[::-1],np.float32)*.55+255*.45)
CARDS=[card(l,c,x,y,z) for a,b,l,c,x,y,z in TX]
rg=np.random.default_rng(1);nz=sum(cv2.resize(rg.random((6*2**k,8*2**k)).astype(np.float32),(1600,1200),interpolation=cv2.INTER_CUBIC)/2**k for k in range(4));nz=(nz-nz.min())/(nz.max()-nz.min());nz=np.hstack([nz,nz[:,::-1]])
yy=np.linspace(0,1,H,dtype=np.float32)[:,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None];VG=np.clip(1.08-.42*(xx**2*.7+(yy*2-1)**2*.9),0,1)[...,None]
GR=[rg.normal(0,2.0,(H//2,W//2)).astype(np.float32) for _ in range(6)]
def base(k):
    if k in F:return cv2.imread(F[k])
    a=max((q for q in K if q<k),default=K[0]);b=min((q for q in K if q>k),default=K[-1])
    if seg(a/FPS)!=seg(b/FPS) or a==b:return cv2.imread(F[a if seg(a/FPS)==seg(k/FPS) else b])
    return mid(cv2.imread(F[a]),cv2.imread(F[b]),(k-a)/(b-a))
def fin(k):
    t=k/FPS;im=base(k);im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);sg=seg(t)
    im+=(im-cv2.GaussianBlur(im,(0,0),1.6))*.35
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);br=np.clip(s-178,0,None)*1.5;sat=s.max(2,keepdims=True)-s.min(2,keepdims=True);br*=.55+.9*np.clip(sat/120,0,1);gl=cv2.GaussianBlur(br,(0,0),7)*.42+cv2.GaussianBlur(br,(0,0),26)*.55;im+=cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)
    # slow mist near the table
    if sg not in(5,):
        ox=int((t*38)%1500);oy=int(60+40*math.sin(t*.2));m=cv2.resize(nz[oy:oy+900,ox:ox+800],(W,H));m=np.clip(m*1.7-.75,0,1)*np.exp(-((yy-.80)/.22)**2);c=(60,95,150) if sg==3 else (70,50,95) if sg!=6 else (40,25,90);im+=m[...,None]*np.array(c,np.float32)*.55
    if sg==6:   # what would happen: a red-black thought
        g=im.mean(2,keepdims=True);im=(im*.45+g*.55)*np.array((.62,.60,1.12),np.float32);u=(t-16.7);im+=255*max(0,1-u/.13)*np.array((.5,.5,1),np.float32)
        im*=1-max(0,(t-18.12)/.36)*1.0
    if sg==3:im+=np.array((150,205,255),np.float32)*(max(0,1-(t-9)/.35)*.55+max(0,(t-12.72)/.28)*.6)
    if 25.70<=t<26.4:
        u=t-25.70;im+=255*math.exp(-u*9)*np.array((.80,.93,1),np.float32)*.95
        r=u*2600;d=np.sqrt(((xx*W/2)-(-40))**2+((yy*H)-H*.43)**2);im+=(np.exp(-((d-r)/34)**2)*150*math.exp(-u*6))[...,None]*np.array((.6,.85,1),np.float32)
    im*=VG;im+=cv2.resize(GR[k%6],(W,H))[...,None]
    for (a,b,*_),(m,g,s,c) in zip(TX,CARDS):
        if a<=t<b:e=min(1,(t-a)/.28)*min(1,(b-t)/.25);e=e*e*(3-2*e);im=im*(1-s*.55*e);im+=g*.55*e;im=im*(1-m*e)+c*m*e
    im*=min(1,(END-t)/.55)**.8 if t>END-.55 else 1
    return np.clip(im,0,255).astype(np.uint8)
if '--still' in A:
    for q in A[A.index('--still')+1].split(','):cv2.imwrite('/tmp/ins/ps_%06.2f.jpg'%float(q),fin(int(round(float(q)*FPS))))
else:
    from concurrent.futures import ThreadPoolExecutor
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',H_+'/work/mix.wav','-c:v','libx264','-crf','18','-maxrate','9M','-bufsize','18M','-preset','medium','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=20,alimiter=limit=0.84:level=false','-ar','48000','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',A[1]],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)):p.stdin.write(fin(k).tobytes());(k%150==0) and print(k,flush=True)
    p.stdin.close();p.wait();print('VIDEO DONE')
