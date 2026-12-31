"""016 finishing: frames + in-betweens + glow + words + sound + 2 s of black. python3 post.py FRAMES OUT.mp4 [--still t,..] [--range a b]"""
import cv2,numpy as np,sys,os,glob,subprocess,math
from PIL import Image,ImageDraw,ImageFont
H_=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];SRC=A[0];sys.argv=[sys.argv[0]]
src=open(H_+'/../014-fall/post.py').read();exec(src[src.index("dis="):src.index("r=[float(q)")])
L=[l.split() for l in subprocess.run([sys.executable,H_+'/film.py','list'],capture_output=True,text=True).stdout.splitlines()];T0={a[0]:(float(a[1]),float(a[2])) for a in L if a[0]!='END'};END=float(L[-1][1]);BLACK=2.0;W,H,FPS=1080,1920,30
F={}
for p in glob.glob(SRC+'/*.jpg'):
    n=os.path.basename(p)[:-4]
    if not n.endswith('_'):s,k=n.rsplit('_',1);F.setdefault(s,{})[int(k)]=p
class _D:   # flow at half size: four times faster, same result by eye
    def __init__(z,d):z.d=d
    def calc(z,A,B,_):h,w=A.shape[:2];q=[cv2.resize(i,(w//2,h//2),interpolation=cv2.INTER_AREA) for i in(A,B)];return cv2.resize(z.d.calc(q[0],q[1],None),(w,h))*2
dis=_D(dis)
G='/usr/share/fonts/truetype/google-fonts/';IT,RG=G+'Lora-Italic-Variable.ttf',G+'Lora-Variable.ttf';RG=RG if os.path.exists(RG) else next(iter(glob.glob(G+'Lora*[!c]-Variable.ttf')+glob.glob(G+'Lora[[]*')),IT)
PA,DA,GI,KI,NA=(255,206,140),(255,246,228),(168,236,226),(255,196,196),(255,250,240)
Tx=[('hide',-.5,3.2,"Hide it.",PA,1,1500,96),('door',.25,3.0,"Don't let them\nfind it.",PA,1,1500,88),('play',.35,3.9,"One month earlier\nPhnom Penh, Cambodia",NA,0,300,66),
('miss',3.75,5.15,"I always miss\nthe last note.",DA,1,300,84),('again',.9,4.7,"Then you'll have to\nkeep practicing.",PA,1,300,84),
('street',.35,2.3,"April 17, 1975",NA,0,300,84),('street',2.55,5.25,"Soldiers ordered\nthe whole city to leave.",NA,0,300,68),('road',.7,5.0,"They walked for days.",NA,0,300,76),('lost',.3,2.45,"Papa?",DA,1,290,110),
('camp',.5,5.3,"Children were sent\nto work camps.",NA,0,300,74),('fire',.35,2.95,"Music from before\nwas forbidden.",NA,0,300,74),
('girl',.5,2.1,"What are you doing?",GI,1,1610,80),('girl',2.6,4.15,"Practicing.",DA,1,1610,86),('girl',4.5,6.25,"But I can't\nhear anything.",GI,1,1590,82),('girl',6.6,9.35,"I can.",DA,1,1610,100),
('years',.35,3.3,"1976",NA,0,1500,96),('years',4.15,7.1,"1977",NA,0,1500,96),('years',7.95,11.0,"1978",NA,0,1500,96),
('free',.5,2.5,"January 1979",NA,0,300,84),('free',2.7,4.85,"The soldiers\nwere gone.",NA,0,300,78),('wait',.7,3.9,"He waited\nfor his father.",NA,0,1560,80),('wait',4.5,7.75,"His father\nnever came.",NA,0,1560,80),
('today',.9,4.6,"Today",NA,0,1500,96),('kid',3.75,5.5,"I always miss\nthe last note.",KI,1,300,84),('teach',1.3,5.1,"Then you'll have to\nkeep practicing.",DA,1,300,84),('song',7.55,9.33,"I can hear it now.",GI,1,1620,92),
('sky',1.3,4.5,"An estimated 2 million people\ndied under the Khmer Rouge.",NA,0,430,62),('sky',4.8,8.6,"As many as 9 in 10\nof Cambodia's performing artists\nwere among them.",NA,0,430,62),('sky',8.9,11.5,"The ones who survived\ntaught the rest.",NA,0,430,68),('sky',11.8,14.6,"This family is fictional.\nWhat happened to Cambodia is not.",NA,0,430,58)]
def card(t,c,it,y,z):
    f=ImageFont.truetype(IT if it else RG,z);f.set_variation_by_axes([620 if it else 560]);m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);ls=t.split('\n')
    for i,l in enumerate(ls):d.text((540,y+(i-(len(ls)-1)/2)*z*1.22),l,font=f,fill=255,anchor='mm')
    a=np.asarray(m,np.float32)/255;return a[...,None],np.clip(cv2.GaussianBlur(a,(0,0),12)*1.7,0,1)[...,None],np.clip(cv2.GaussianBlur(a,(0,0),42)*1.6,0,1)[...,None],np.array(c[::-1],np.float32)
TX=[(T0[s][0]+a,T0[s][0]+b,card(t,c,i,y,z)) for s,a,b,t,c,i,y,z in Tx]
yy=np.linspace(-1,1,H,dtype=np.float32)[:,None];xx=np.linspace(-1,1,W,dtype=np.float32)[None];VG=np.clip(1.05-.26*(xx**2*.6+yy**2*.8),0,1)[...,None];rg=np.random.default_rng(1);GR=[rg.normal(0,2.2,(H//2,W//2)).astype(np.float32) for _ in range(6)]
SUB={'years':[3.8,7.6],'song':[6.6,9.4],'lost':[2.6],'fire':[3.0]}   # cuts inside a shot
DIP={'play':.45,'street':.35,'camp':.5,'free':.6,'today':.8}            # these begin out of black
SAT={'camp':.72,'fire':.95,'stick':.88,'girl':.95,'years':.88,'free':.85,'home':.95,'ruin':.78,'wait':.85,'mat':.88}
GAIN={'years':1.3,'stick':1.42,'girl':1.25,'alone':1.18}
part=lambda s,u:sum(u>=c-1e-6 for c in SUB.get(s,[]))
def raw(s,u):
    D=F.get(s,{});x=u*15;a=int(math.floor(x+1e-6));fr=x-a;K=sorted(D)
    if not K:return np.zeros((1280,720,3),np.uint8)
    near=lambda q:q if q in D else min(K,key=lambda z:abs(z-q))
    A_=cv2.imread(D[near(a)])
    if fr<.2 or a+1 not in D or a not in D or part(s,a/15)!=part(s,(a+1)/15):return A_
    return mid(A_,cv2.imread(D[a+1]),.5)
def look(s,u,t,k):
    im=cv2.resize(raw(s,u),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    if s=='years':   # years melt into each other
        for c in SUB['years']:
            if 0<=u-c<.5:o=cv2.resize(raw(s,c-1/15),(W,H)).astype(np.float32);q=(u-c)/.5;im=o*(1-q)+im*q
    im+=(im-cv2.GaussianBlur(im,(0,0),1.5))*.30;q=SAT.get(s,1.06);g=im.mean(2,keepdims=True);im=g+(im-g)*q;gn=GAIN.get(s,1)
    if gn!=1:im=255*(1-(1-np.clip(im,0,255)/255)**gn)
    m=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);mx=m.max(2,keepdims=True);b=np.clip(m-196,0,None)*2.2*np.clip((mx-cv2.GaussianBlur(mx,(0,0),26)[...,None]-34)/50,0,1);warm=np.clip((m[...,2:3]-m[...,0:1])/60,0,1.2);b=b*(.25+.9*warm)*np.array((.26,.68,1.05),np.float32);im+=cv2.resize(cv2.GaussianBlur(b,(0,0),5)*.55+cv2.GaussianBlur(b,(0,0),20)*.75,(W,H))
    return im
ORD=[a[0] for a in L if a[0]!='END']
def fin(k):
    t=k/FPS
    if t>=END:return np.zeros((H,W,3),np.uint8)
    s=next(n for n in ORD if T0[n][0]-1e-6<=t<T0[n][1]-1e-6);u=t-T0[s][0];im=look(s,u,t,k)
    if s=='sky' and u<.7:im=look('song',T0['song'][1]-T0['song'][0]-1/15,t,k)*(1-u/.7)+im*(u/.7)
    im=im*VG+cv2.resize(GR[k%6],(W,H))[...,None]
    for a,b,(m,d,w,c) in TX:
        if a<=t<b:
            e=min(1,(t-a)/.3)*min(1,(b-t)/.25);e=e*e*(3-2*e)
            if s=='sky':
                q=np.clip(w*2.2,0,1)*e;sm=cv2.resize(cv2.erode(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),np.ones((13,13))),(W,H));im=im*(1-q)+cv2.GaussianBlur(sm,(0,0),16)*q
            im=im*(1-(d*.55+w*(.62 if s=='sky' else .30))*e);im=im*(1-m*e)+c*m*e
    n=ORD[min(len(ORD)-1,ORD.index(s)+1)]
    if s in DIP and u<DIP[s]:im*=(u/DIP[s])**1.2
    if n in DIP and n!=s and T0[s][1]-t<DIP[n]*.8:im*=((T0[s][1]-t)/(DIP[n]*.8))**1.2
    if s=='hands' and u>3.35:im*=max(0,1-(u-3.35)/.5)
    if s=='lost' and u<.25:im*=u/.25
    if s=='sky' and END-t<.9:im*=((END-t)/.9)**1.1
    return np.clip(im,0,255).astype(np.uint8)
if '--still' in A:
    for q in A[A.index('--still')+1].split(','):cv2.imwrite('/tmp/ins/sg_%07.2f.jpg'%float(q),fin(int(round(float(q)*FPS))))
else:
    a,b=(0,END+BLACK) if '--range' not in A else [float(q) for q in A[A.index('--range')+1:A.index('--range')+3]]
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-ss',str(a),'-i',H_+'/work/sfx.wav','-c:v','libx264','-crf','19','-maxrate','5M','-bufsize','12M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(b-a),A[1]],stdin=subprocess.PIPE)
    for k in range(int(round(a*FPS)),int(round(b*FPS))):p.stdin.write(fin(k).tobytes());(k%300==0) and print(k,flush=True)
    p.stdin.close();p.wait();print('VIDEO DONE')
