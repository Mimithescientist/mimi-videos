"""Original score and sound for 015. Real recordings: VSCO 2 Community Edition (CC0). python3 music.py OUT.wav"""
import numpy as np,soundfile as sf,glob,re,os,sys,math
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=48000;END=42.5;N=int((END+3)*SR);V='/root/smp/vsco/';rg=np.random.default_rng(3)
DRY=np.zeros((N,2));WET=np.zeros((N,2));FX=np.zeros((N,2));C={}
NM=dict(zip(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'],range(12)))
def bank(pat,rx,off=24):
    o=[]
    for p in glob.glob(V+pat):
        m=re.search(rx,os.path.basename(p))
        if m:o.append((NM[m[1]]+12*int(m[2])+off,p))
    return sorted(o)
B={'vn':bank('Strings/Violin Section/susVib/*v1.wav',r'_([A-G]#?)(\d)_v'),'vnf':bank('Strings/Violin Section/susVib/*v2.wav',r'_([A-G]#?)(\d)_v'),'va':bank('Strings/Viola Section/susvib/*v1_1.wav',r'_([A-G]#?)(\d)_v'),'vaf':bank('Strings/Viola Section/susvib/*v2_1.wav',r'_([A-G]#?)(\d)_v'),
 'vc':bank('Strings/Cello Section/susvib/*v1_1.wav',r'_([A-G]#?)(\d)_v'),'vcf':bank('Strings/Cello Section/susvib/*v3_1.wav',r'_([A-G]#?)(\d)_v'),'cb':bank('Strings/Solo Contrabass/SusVib/*v1_rr1.wav',r'_([A-G]#?)(\d)_v'),'cbs':bank('Strings/Solo Contrabass/Spic/*.wav',r'_([A-G]#?)(\d)_'),
 'hn':bank('Brass/F Horn/sus/*v2_1.wav',r'_([A-G]#?)(\d)_v'),'hnf':bank('Brass/F Horn/sus/*v3_1.wav',r'_([A-G]#?)(\d)_v'),'vt':bank('Strings/Violin Section/Trem/*.wav',r'_([A-G]#?)(\d)'),'at':bank('Strings/Viola Section/trem/*.wav',r'_([A-G]#?)(\d)'),
 'sv':bank('Strings/Solo Violin/Arco Vib/*_p.wav',r'_([A-G]#?)(\d)_',12)}
for d in(1,2,3):B['p%d'%d]=sorted((21+2*int(re.search(r'_(\d{3})\.wav',p)[1])//1 if 0 else 21+int(re.search(r'_(\d{3})\.wav',p)[1])*2,p) for p in glob.glob(V+f'Keys/Upright Piano/Player_dyn{d}_rr1_*.wav'))
B['gl']=[(m,p) for m,p in bank('Percussion/Glock/*.wav',r'([A-G]#?)(\d)',24)]
def load(p):
    if p not in C:
        x,r=sf.read(p,always_2d=True);x=x[:,:2] if x.shape[1]>1 else np.repeat(x,2,1)
        if r!=SR:x=resample_poly(x,SR,r,axis=0)
        e=np.abs(x).max(1);a=int(np.argmax(e>.06*e.max()));x=x[max(0,a-120):];C[p]=x/np.sqrt((x[:int(1.2*SR)]**2).mean()+1e-9)*.1
    return C[p]
def shift(x,s):
    if abs(s)<.01:return x
    k=2**(s/12);i=np.arange(0,len(x)-2,k);j=i.astype(int);f=(i-j)[:,None];return x[j]*(1-f)+x[j+1]*f
PAN={'vn':-.35,'vnf':-.35,'vt':-.35,'va':.15,'vaf':.15,'at':.2,'vc':.35,'vcf':.35,'cb':.3,'cbs':.3,'hn':-.15,'hnf':-.15,'sv':-.1,'gl':.25}
def add(bus,x,t,g=1,pan=0):
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(bus)-i)
    if n>0:bus[i:i+n]+=x[:n]*g*np.array([math.cos((pan+1)*math.pi/4),math.sin((pan+1)*math.pi/4)])*1.414
FXONLY='--fx' in sys.argv   # sound effects without the score, for posts that use a song from Instagram's own library
def note(ins,m,t,d,v=1,a=.02,r=.35,sw=None,wet=.5):
    """sw=(from,to): swell"""
    if FXONLY:return
    mm,p=min(B[ins],key=lambda q:abs(q[0]-m)+(.1 if q[0]<m else 0));x=shift(load(p),m-mm);n=min(len(x),int((d+r)*SR));x=x[:n].copy();e=np.ones(n);k=min(n,max(1,int(a*SR)));e[:k]=np.linspace(0,1,k)**1.3;q=min(n,int(r*SR));e[-q:]*=np.linspace(1,0,q)**1.6
    if sw:e*=np.interp(np.arange(n)/SR,[0,d],sw)
    x*=(e*v)[:,None];add(DRY,x,t,1-wet*.5,PAN.get(ins,0));add(WET,x,t,wet,PAN.get(ins,0))
def pno(m,t,v=.6,d=2.5,wet=.45):
    h=t+rg.normal(0,.006);note('p1' if v<.45 else 'p2' if v<.8 else 'p3',m,h,d,v*1.5,.002,.5,None,wet)
def ch(ins,ms,t,d,v,**k):[note(ins,m,t+i*.008,d,v,**k) for i,m in enumerate(ms)]
# ---------------- score ----------------
def drive(t0,t1,chs,v0,v1,step=.1905):   # running piano and bass under the falling line
    n=int(round((t1-t0)/step));step=(t1-t0)/n
    for k in range(n):
        u=k/n;c=chs[int(u*len(chs))];v=v0+(v1-v0)*u;pt=[0,2,1,2,3,2,1,2][k%8];b=[c[1],c[2],c[3],c[1]+12];pno(b[pt],t0+k*step,v*(1.12 if k%4==0 else .82),.7,.4)
        if k%2==0:note('cbs',c[0],t0+k*step,.3,v*1.0,.002,.12,None,.35)
    L=(t1-t0)/len(chs)
    for i,c in enumerate(chs):
        v=v0+(v1-v0)*(i/len(chs));ch('vc',[c[0]+12],t0+i*L,L,v*.9,a=.08,r=.3);ch('at',[c[2]+12,c[3]+12],t0+i*L,L,v*.42,a=.1,r=.25);ch('cb',[c[0]],t0+i*L,L,v*.8,a=.05,r=.25)
Dm,Bb,Gm,A_,C_,F_=(38,50,57,62),(34,53,58,62),(31,50,55,58),(33,49,52,57),(36,48,55,60),(41,53,57,60)
drive(0,3.2,[Dm,Bb],.62,.78);drive(3.2,6,[Gm,A_],.80,.98)
note('vn',74,.0,3.1,.42,a=.5,r=.3,sw=(.4,1));note('vn',77,3.2,1.4,.55,a=.1);note('vnf',76,4.6,1.35,.55,a=.05,r=.15)
# the edge: everything stops
ch('vt',[74,81],6.05,2.8,.26,a=.6,r=.4,sw=(.5,1));note('cb',38,6.05,2.8,.55,a=.2,r=.5)
for m,t,v in((77,6.25,.5),(76,6.95,.42),(74,7.65,.4),(69,8.3,.36)):pno(m,t,v,2,.7)
# the promise: the melody everything comes back to
def theme(t,b,v,oct=0,ins=None):
    for m,p,d in((69,0,1),(72,1,1),(77,2,1.8),(76,4,1),(72,5,1),(74,6,2)):
        if ins:note(ins,m+oct,t+p*b,d*b*1.12,v,a=.09,r=.35)
        else:pno(m+oct,t+p*b,v,2.6,.6)
b=.5;theme(9.05,b,.62);theme(9.05,b,.05,12)
for i,(c,lo) in enumerate(((53,(57,60)),(50,(53,58)),(52,(55,60)),(46,(53,58)))):
    pno(c,9.05+i*2*b,.42,2);[pno(q,9.05+i*2*b+b*(j+1)*.66,.32,1.6,.6) for j,q in enumerate(lo)];note('vc',c,9.05+i*2*b,2*b,.38,a=.25,r=.5);ch('va',lo,9.05+i*2*b,2*b,.20,a=.3,r=.5)
drive(13,15.2,[Dm,A_],.92,1.12,.183);ch('hn',[62,65],13,1.1,.55,a=.08);ch('hn',[61,64],14.1,1.0,.65,a=.08,r=.2)
note('cb',38,15.25,3.2,.6,a=.05,r=.2);ch('vt',[74,75],15.3,3.2,.20,a=.8,r=.1,sw=(.3,1.6));ch('hnf',[50,51],16.75,1.75,.55,a=.5,r=.08,sw=(.2,1.4));ch('at',[62,68],16.7,1.8,.4,a=.3,r=.06,sw=(.4,1.5))
# close your eyes: the promise, slow and in minor
for m,t,v in((69,18.95,.5),(72,19.45,.5),(77,19.95,.6),(76,20.75,.45)):pno(m,t,v,2.4,.7)
for c,t in((50,18.85),(46,20.0)):pno(c,t,.42,2.4,.6);note('vc',c,t,1.2,.42,a=.2,r=.5);note('va',c+7+ (0 if c==50 else 0),t,1.2,.28,a=.3,r=.5)
# he turns round
drive(21.2,23.2,[Bb,C_],.6,.85,.182);drive(23.2,25.5,[Dm,A_],.9,1.25,.164)
ch('hn',[58,65],21.25,.95,.45,a=.15);ch('hn',[60,67],22.2,.95,.6,a=.1);ch('hnf',[62,69],23.2,1.15,.65,a=.08);ch('hnf',[61,69],24.35,1.12,.8,a=.06,r=.06,sw=(.7,1.3))
note('vnf',74,21.25,.95,.45,a=.15);note('vnf',76,22.2,.95,.5,a=.1);note('vnf',81,23.2,1.15,.6,a=.08);note('vnf',85,24.35,1.12,.7,a=.05,r=.05,sw=(.7,1.4))
# impact, and the push: the promise at full voice
T=25.72;b=.40
for m,p,d in((69,0,1),(72,1,1),(77,2,1.9),(76,4,1),(72,5,1),(74,6,2.3)):note('vnf',m+12,T+p*b,d*b*1.1,.78,a=.03,r=.3,sw=(1,1) if p<6 else (1,.2));note('hnf',m-12,T+p*b,d*b*1.05,.72,a=.03,r=.3,sw=(1,1) if p<6 else (1,.15));note('vaf',m,T+p*b,d*b*1.1,.55,a=.03,r=.3,sw=(1,1) if p<6 else (1,.2))
for i,(c,x) in enumerate(((34,(58,62,65)),(38,(57,62,65)),(36,(55,60,64)),(34,(58,62,65)))):
    s_=(1,1) if i<3 else (1,.1);note('cb',c,T+i*2*b,2*b,1.0,a=.02,r=.3,sw=s_);note('vcf',c+12,T+i*2*b,2*b,.8,a=.02,r=.3,sw=s_);ch('vaf',x,T+i*2*b,2*b,.35,a=.03,r=.3,sw=s_);[pno(q,T+i*2*b,1.1*(1 if i<3 else .5),1.6) for q in(c,c+12,x[0],x[2])]
# silence, one note at a time
for m,t,v in((62,30.0,.34),(57,31.1,.30),(53,32.1,.26)):pno(m,t,v,3,.85)
note('sv',81,32.7,3.4,.20,a=1.3,r=.8,sw=(.3,1));
for m,t,v in((69,33.35,.34),(72,34.0,.36),(77,34.7,.42)):pno(m,t,v,3,.8)
note('vc',50,34.6,1.5,.30,a=.6,r=.5)
# she leans in: the promise answered
T=36.05;b=.56
theme(T,b,.72);theme(T,b,.36,12);theme(T,b,.40,0,'vn');theme(T,b,.34,-12,'vc')
for i,(c,x) in enumerate(((41,(57,60,65)),(38,(58,62,65)),(40,(55,60,67)),(34,(58,62,65)))):
    t=T+i*2*b;g=.40+.10*i;note('cb',c,t,2*b,g*1.1,a=.12,r=.5);ch('va',x,t,2*b,g*.55,a=.2,r=.5);note('hn',x[0],t,2*b,g*.55,a=.2,r=.5);pno(c,t,.55,2.2);[pno(q,t+b*.5*(j+1),.40,1.8,.6) for j,q in enumerate(x)]
t=T+8*b   # 40.53 last chord
for m,v in((29,.8),(41,.6),(53,.5),(57,.5),(60,.5),(69,.6),(79,.42),(84,.40)):pno(m,t+(m-29)*.004,v,3.6,.75)
note('cb',29+12,t,1.6,.6,a=.15,r=1.6);note('vc',53,t,1.6,.45,a=.15,r=1.6);ch('va',[57,60],t,1.6,.3,a=.2,r=1.6);ch('vn',[69,77],t,1.6,.34,a=.2,r=1.7);note('hn',60,t,1.5,.3,a=.2,r=1.5)
for m,p in((93,0),(96,.28),(101,.56),(105,.9)):
    if B['gl']:note('gl',m,t+.1+p,1.5,.10,.001,.6,None,.8)
# ---------------- sound ----------------
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
st=lambda x:np.repeat(x[:,None],2,1)
def clack(big=1,bright=1,sd=0):   # one heavy tile meets the next
    r=np.random.default_rng(sd);n=int(.9*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for f,a,d in((410,.7,.045),(930,.8,.035),(1510,.6,.028),(2480,.5*bright,.018),(3900,.3*bright,.010)):x+=a*np.sin(2*np.pi*f*r.uniform(.96,1.04)/big**.35*t)*np.exp(-t/d/big**.5)
    x+=bp(r.normal(0,1,n),900,6000)*np.exp(-t/.006)*1.0*bright;th=np.sin(2*np.pi*(62*t+26*.05*(1-np.exp(-t/.05))*2))*np.exp(-t/.13/big**.4)*1.1*big;return st(x*.35+th*.55)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));WK=eval(re.search(r'^WK=(\[.*\])',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.py')).read(),re.M)[1])
def hits():
    for i in range(33,-1,-1):
        for (a,p),(c,q) in zip(WK,WK[1:]):
            if p>i>=q and p!=q:yield i,a+(c-a)*(p-i)/(p-q)
for i,t in hits():
    if i==0:continue
    g,br,w=(.10+.05*t,.35,.6) if t<3.2 else (.62,1,.3) if t<6 else (.13,.3,.6) if t<9 else (.50,.8,.4) if t<15.2 else (.12,.3,.6) if t<21.2 else (.30,.6,.5) if t<23.2 else (.66,1,.35)
    x=clack(1.3,br,i);add(FX,x,t,g,-.3 if t<3.2 else 0);add(WET,x,t,g*w,0)
def hop(t,g=.16):x=clack(.5,.7,int(t*100));add(FX,x,t,g);add(WET,x,t,g*.4)
for t in(10.48,11.55,12.0,22.1):hop(t)
hop(36.75,.13)
bd=lambda v,k=1:load(V+f'Percussion/BDrumNewhit_v{v}_rr1_Sum.wav')
def drum(t,v,g,bus=DRY):x=bd(v);add(bus,x,t,g);add(WET,x,t,g*.5)
for t in(0,1.6,3.2,4.6,13,14.1,21.2,22.2,23.2):FXONLY or drum(t,5,.8)
for t,g in((15.4,.5),(15.62,.35),(16.3,.55),(16.52,.38),(18.75,.45),(18.97,.3),(19.75,.45),(19.97,.3),(20.75,.42),(20.97,.28)):drum(t,2,g)   # heartbeat
for k in range(0 if FXONLY else 22):drum(23.9+k*.075,3 if k<12 else 5,.15+.030*k)
cr=load(V+'Percussion/susCymb1-cresc-Median_v1.wav');pk=int(np.argmax(np.convolve(np.abs(cr).mean(1),np.ones(4800)/4800,'same')));x=cr[:pk+2000].copy();x[-2000:]*=np.linspace(1,0,2000)[:,None];x*=0 if FXONLY else 1;add(DRY,x,25.56-pk/SR,.42);add(WET,x,25.56-pk/SR,.2)
# he falls in the vision, she drops away
n=int(1.3*SR);tt=np.arange(n)/SR;x=bp(rg.normal(0,1,n),180,1400)*np.sin(np.pi*tt/1.3)**2*.35;add(FX,st(x),17.3,.5);add(FX,clack(2.2,1,5),17.02,.9);add(WET,clack(2.2,1,5),17.02,.5)
# impact
T=25.70
for v,g in((7,1.5),(6,1.0)):drum(T,v,g)
add(FX,clack(3.2,1,9),T,1.5);add(WET,clack(3.2,1,9),T,1.0);cc=load(V+'Percussion/cymbal-crash1_ff_rr1.wav');add(DRY,cc,T,.75);add(WET,cc,T,.3)
n=int(1.6*SR);tt=np.arange(n)/SR;add(FX,st(np.sin(2*np.pi*(34*tt+5*(1-np.exp(-tt*7))))*np.exp(-tt/.5)),T,.55)
# scraping toward her, slower and slower
n=int(3.2*SR);tt=np.arange(n)/SR;gr=rg.normal(0,1,n);am=np.exp(-.95*tt)*(.6+.4*np.sign(np.sin(2*np.pi*np.cumsum(38*np.exp(-.7*tt)+6)/SR)));x=(bp(gr,300,2600)*.5+bp(gr,90,300)*1.0)*lp(am,120);x*=np.clip((3.2-tt)/.12,0,1);add(FX,st(x),T+.12,.42);add(WET,st(x),T+.12,.12)
add(FX,clack(.7,.5,3),28.93,.10)   # touches her, barely
# his light fails, then comes back
def fz(t,d,g):n=int(d*SR);x=bp(rg.normal(0,1,n),2500,9000)*(rg.random(n)>.985)*3+np.sin(2*np.pi*120*np.arange(n)/SR)*.12;x*=np.hanning(n)**.3;add(FX,st(x),t,g);add(WET,st(x),t,g*.5)
for t,d in((29.7,.10),(30.25,.07),(30.7,.13),(31.15,.06),(31.45,.16)):fz(t,d,.16)
x=load(V+'Percussion/susCymb1-cresc-Long_v1.wav');add(WET,x[:int(3*SR)]*np.interp(np.arange(int(3*SR))/SR,[0,2.2,3],[1,1,0])[:,None],36.9,.10)
wn=lp(rg.normal(0,1,N),420);wn=st(wn/np.abs(wn).max())*(.6+.4*np.sin(2*np.pi*.11*np.arange(N)/SR))[:,None];ev=np.interp(np.arange(N)/SR,[0,6,6.3,8.8,9.1,13,15.2,18.6,25.4,28.5,29.2,34,37,42.5],[.03,.03,.16,.16,.03,.03,.10,.08,.05,.05,.17,.12,.05,.05]);FX+=wn*ev[:,None]
# hall
n=int(2.8*SR);tt=np.arange(n)/SR;ir=rg.normal(0,1,(n,2))*np.exp(-tt/.55)[:,None]*np.clip(tt/.012,0,1)[:,None]
for c in(0,1):ir[:,c]=.75*lp(ir[:,c],5200)
ir/=np.sqrt((ir**2).sum(0));RV=np.stack([fftconvolve(WET[:,c],ir[:,c])[:N] for c in(0,1)],1)
def duck(x,a,b,g,f=.03):
    e=np.interp(np.arange(N)/SR,[a-f,a,b,b+.004],[1,g,g,1]);return x*e[:,None]
for q in('DRY','RV'):globals()[q]=duck(globals()[q],25.53,25.695,.02);globals()[q]=duck(globals()[q],18.50,18.62,.0,.02)
FX=duck(FX,25.53,25.695,.05);mix=DRY*1.0+RV*.62+FX*1.0;mix=mix[:int(END*SR)];mix*=(10**(np.interp(np.arange(len(mix))/SR,[0,6,6.5,12.8,13,25.5,29,30,35.5,36.2,42.5],[0,0,3,2.5,0,0,1,6,6,3.5,3.5])/20))[:,None];mix[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]**1.2
mix/=np.percentile(np.abs(mix),99.7)*(2.6 if FXONLY else 1.35);k=np.abs(mix)>.6;mix=np.where(k,np.sign(mix)*(.6+.38*np.tanh((np.abs(mix)-.6)/.38)),mix);sf.write(sys.argv[1],mix,SR);print('ok',np.abs(mix).max(),{k:len(v) for k,v in B.items()})
r=[round(20*np.log10(np.sqrt((mix[i*SR:(i+1)*SR]**2).mean())+1e-6)) for i in range(42)];print(r)
