"""017 opening, finishing: in-betweens, glow, one word at a time, title. python3 post.py FRAMES OUT.mp4 [--still t,..]"""
import cv2,numpy as np,sys,os,glob,subprocess,math,json
from PIL import Image,ImageDraw,ImageFont
H_=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];SRC=A[0];sys.argv=[sys.argv[0]]
src=open(H_+'/../014-fall/post.py').read();exec(src[src.index("dis="):src.index("r=[float(q)")])
L=[l.split() for l in subprocess.run([sys.executable,H_+'/film.py','list'],capture_output=True,text=True).stdout.splitlines()];T0={a[0]:(float(a[1]),float(a[2])) for a in L if a[0]!='END'};END=float(L[-1][1]);TAIL=3.2;W,H,FPS=1080,1920,30
class _D:
    def __init__(z,d):z.d=d
    def calc(z,A,B,_):h,w=A.shape[:2];q=[cv2.resize(i,(w//2,h//2),interpolation=cv2.INTER_AREA) for i in(A,B)];return cv2.resize(z.d.calc(q[0],q[1],None),(w,h))*2
dis=_D(dis)
F={}
for p in glob.glob(SRC+'/*.jpg'):
    n=os.path.basename(p)[:-4]
    if not n.endswith('_'):s,k=n.rsplit('_',1);F.setdefault(s,{})[int(k)]=p
FN='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(z,w=800):
    f=ImageFont.truetype(FN,z)
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
OUTC=dict(n=(38,52,120),d=(214,98,16),p=(24,104,150));WORDS=json.load(open(H_+'/work/words.json'))
def word(t,c):
    f=font(104);w=int(f.getlength(t))+120;im=Image.new('RGBA',(w,210),(0,0,0,0));sh=Image.new('L',(w,210),0);ImageDraw.Draw(sh).text((w/2,112),t,font=f,fill=190,anchor='mm',stroke_width=16,stroke_fill=190);sh=sh.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(9));im.paste((0,0,0,150),(0,0),sh);d=ImageDraw.Draw(im);d.text((w/2,105),t,font=f,fill=c,anchor='mm',stroke_width=13,stroke_fill=c);d.text((w/2,105),t,font=f,fill=(255,253,246),anchor='mm');return np.asarray(im,np.float32)
WC=[(a,b,word(t.strip('.,').lower() if t not in('I',) and not t.startswith("You'll") else t.strip('.,').lower(),OUTC[w])) for t,a,b,w in WORDS]
def title(t,z,y,sp=0,w=700):
    f=font(z,w);m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);tw=sum(f.getlength(c)+sp for c in t)-sp;x=(W-tw)/2
    for c in t:d.text((x,y),c,font=f,fill=255,anchor='lm');x+=f.getlength(c)+sp
    return np.asarray(m,np.float32)[...,None]/255
TI,T2=title('THE LAST NOTE',84,930,10,700),title('PART 1',40,1040,16,600)
yy=np.linspace(-1,1,H,dtype=np.float32)[:,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None];VG=np.clip(1.05-.30*(xx**2*.6+yy**2*.8),0,1)[...,None];rg=np.random.default_rng(1);GR=[rg.normal(0,2.0,(H//2,W//2)).astype(np.float32) for _ in range(6)]
def raw(s,u):
    D=F.get(s,{});x=u*15;a=int(math.floor(x+1e-6));fr=x-a;K=sorted(D)
    if not K:return np.zeros((1280,720,3),np.uint8)
    q=a if a in D else min(K,key=lambda z:abs(z-a));A_=cv2.imread(D[q])
    if fr<.2 or a+1 not in D or a not in D:return A_
    return mid(A_,cv2.imread(D[a+1]),.5)
def look(s,u):
    im=cv2.resize(raw(s,u),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);im+=(im-cv2.GaussianBlur(im,(0,0),1.5))*.30;g=im.mean(2,keepdims=True);im=g+(im-g)*1.04
    m=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);mx=m.max(2,keepdims=True);b=np.clip(m-190,0,None)*2.2*np.clip((mx-cv2.GaussianBlur(mx,(0,0),26)[...,None]-30)/50,0,1);warm=np.clip((m[...,2:3]-m[...,0:1])/60,0,1.2);b=b*(.25+.9*warm)*np.array((.26,.68,1.05),np.float32);im+=cv2.resize(cv2.GaussianBlur(b,(0,0),5)*.55+cv2.GaussianBlur(b,(0,0),20)*.75,(W,H));return im
ORD=[a[0] for a in L if a[0]!='END']
def fin(k):
    t=k/FPS
    if t>=END:
        u=t-END;a=min(1,max(0,(u-.45)/.5))*min(1,max(0,(TAIL-1.0-u)/.45));b=min(1,max(0,(u-.95)/.5))*min(1,max(0,(TAIL-1.0-u)/.45));return np.clip((TI*a+T2*b*.7)*np.array((214,236,250),np.float32),0,255).astype(np.uint8)
    s=next(n for n in ORD if T0[n][0]-1e-6<=t<T0[n][1]-1e-6);u=t-T0[s][0];im=look(s,u)
    if s=='lesson' and u<.33:q=u/.33;q=q*q*(3-2*q);im=look('fear',T0['fear'][1]-T0['fear'][0]-1/15)*(1-q)+im*q+np.array((60,120,170),np.float32)*(.45*math.sin(math.pi*q))
    im=im*VG+cv2.resize(GR[k%6],(W,H))[...,None]
    for a,b,c in WC:
        if a<=t<b:
            z=min(1,(t-a)/.09);z=.80+.28*z-.08*max(0,min(1,(t-a-.09)/.07));h,w=c.shape[:2];q=cv2.resize(c,(int(w*z),int(h*z)),interpolation=cv2.INTER_AREA);h,w=q.shape[:2];y0=1470-h//2;x0=540-w//2;x1=max(0,x0);q=q[:,x1-x0:x1-x0+min(w,W)];al=q[...,3:]/255;R_=im[y0:y0+h,x1:x1+q.shape[1]];R_[:]=R_*(1-al)+q[...,2::-1]*al;break
    return np.clip(im,0,255).astype(np.uint8)
if '--still' in A:
    for q in A[A.index('--still')+1].split(','):cv2.imwrite('/tmp/toy/sg_%06.2f.jpg'%float(q),fin(int(round(float(q)*FPS))))
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',H_+'/work/mix.wav','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(END+TAIL),A[1]],stdin=subprocess.PIPE)
    for k in range(int(round((END+TAIL)*FPS))):p.stdin.write(fin(k).tobytes());(k%150==0) and print(k,flush=True)
    p.stdin.close();p.wait();print('VIDEO DONE')
