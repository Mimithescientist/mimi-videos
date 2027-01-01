"""017 opening: narration, two voices, the unfinished flute song, sound effects. python3 sound.py -> work/mix.wav, work/words.json"""
import sys,os,json,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../kit')
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;L_=[l.split() for l in subprocess.run([sys.executable,H+'/film.py','list'],capture_output=True,text=True).stdout.splitlines()];T={a[0]:float(a[1]) for a in L_};END=T['END'];N=int((END+3.2)*SR);DRY=np.zeros((N,2));WET=np.zeros((N,2));g=np.random.default_rng(3)
def f(x,lo=None,hi=None,o=2):return sosfilt(butter(o,[lo,hi] if lo and hi else lo or hi,'band' if lo and hi else 'high' if lo else 'low',fs=SR,output='sos'),x)
def add(x,t,v=1,pan=0,wet=.25):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0:s=np.stack([x[:n]*(1-max(0,pan)),x[:n]*(1+min(0,pan))],1)*v;DRY[i:i+n]+=s;WET[i:i+n]+=s*wet
tt=lambda s:np.arange(int(s*SR))/SR;ns=lambda s:g.normal(0,1,int(s*SR));nm=lambda x:x/(np.abs(x).max()+1e-9)
def bed(a,b,x,v,fi=.4,fo=.4,wet=.1):n=int((b-a)*SR);y=x[:n].copy();e=np.ones(n);k=int(fi*SR);e[:k]=np.linspace(0,1,k);k=int(fo*SR);e[-k:]*=np.linspace(1,0,k);add(y*e,a,v,0,wet)
# ---------- voices: (who, start, text, word directions)
NAR=dict(v='am_michael',md=dict(st=-.7,rng=1.2,tempo=.95,vol=.8,sty=120,base=None),lift=0,vol=.23)
WHO=dict(n=NAR,d=dict(v='af_sky',md=dict(st=.6,rng=1.4,tempo=.98,vol=.9,sty=90),lift=4.2,vol=.20),p=dict(v='am_onyx',md=dict(st=-.8,rng=1.25,tempo=.90,vol=.8,sty=110),lift=-.8,vol=.21))
LINES=[('n',T['hook']+.22,"My father only taught me one song.",{'one':[1.5,1.25]}),('n',T['fear']+.10,"And he never let me hear the end.",{'never':[1.6,1.2],'end':[-1,1.25]}),('n',T['lesson']+.55,"Every night, he played it for me.",{'every':[1.2,1.1]}),('n',T["stop"]+1.28,"But he always stopped before the last note.",{"always":[1.0,1.1],"stopped":[1.2,1.15],'last':[1.4,1.25]}),('d',T['what']+.50,"What comes next?",{'next':[2.5,1.2]}),('p',T['ready']+.22,"You'll hear it when you're ready.",{'ready':[1.5,1.2]}),('n',T['boots']+.45,"Then the soldiers came.",{'soldiers':[1.2,1.2],'came':[-1.5,1.3]})]
import actor
WD=[]
for who,t0,tx,wd in LINES:
    q=WHO[who];md={k:v for k,v in q['md'].items() if v is not None};a,r,w=actor.perform(tx,md,wd,voice=q['v']);F=2**(q['lift']/12);sf.write(H+'/work/v.wav',a,r);subprocess.run(['ffmpeg','-y','-v','error','-i',H+'/work/v.wav','-af',f'asetrate={r*F:.0f},aresample={SR},atempo={1/F:.4f},highpass=f=70'+(',bass=g=2.5:f=160' if who!='d' else ''),'-ac','1',H+'/work/v2.wav'],check=True);x=sf.read(H+'/work/v2.wav')[0]
    on=np.where(np.abs(x)>.006*np.abs(x).max()/.5)[0];z=max(0,on[0]-400);x=x[z:on[-1]+3000];x[-2500:]*=np.linspace(1,0,2500);e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same'));x=x*(q['vol']/np.sqrt((x[e>e.max()*.15]**2).mean()));x=np.where(np.abs(x)>.6,np.sign(x)*(.6+.3*np.tanh((np.abs(x)-.6)/.3)),x);add(x,t0,1,0,.05 if who=='n' else .22);print(who,round(t0,2),round(t0+len(x)/SR,2),tx)
    for k,(ww,s,e_) in enumerate(w):WD.append([ww,round(t0+max(0,s-z/SR),3),round(t0+min(len(x)/SR,(w[k+1][1] if k+1<len(w) else e_+.25)-z/SR),3),who])
json.dump(WD,open(H+'/work/words.json','w'))
VO=DRY.copy()
# ---------- the song (ours): pentatonic, and it never lands on its home note
def flute(seq,t0,v,wet=.8,slow=1):
    n=int((sum(d for _,d in seq)*slow+.6)*SR);fr=np.zeros(n);am=np.zeros(n);i=0;pf=None
    for q,d in seq:
        k=int(d*slow*SR);m=np.arange(k)/SR
        if q:
            fr[i:i+k]=q*(1+.0052*np.sin(2*np.pi*5.1*m)*np.clip((m-.22)/.3,0,1))
            if pf:gl=int(.045*SR);fr[i:i+gl]=pf+(fr[i:i+gl]-pf)*np.linspace(0,1,gl)**.6
            e=np.clip(m/.05,0,1)*(1-.10*np.clip(m/.5,0,1))*(1+.05*np.sin(2*np.pi*5.1*m))*np.clip((k/SR-m)/.06,0.35,1);am[i:i+k]=e;pf=q
        i+=k
    am=np.convolve(am,np.hanning(961)/np.hanning(961).sum(),'same');fr[fr==0]=pf;ph=2*np.pi*np.cumsum(fr)/SR;x=sum(a*np.sin(h*ph+h) for h,a in((1,1),(2,.30),(3,.17),(4,.055),(5,.03)));br=f(ns(n/SR)[:n],1200,6500)*.055+f(ns(n/SR)[:n],400,1400)*.06;x=(x*.5+br*(1+.6*np.sin(ph)))*am;i=0
    for q,d in seq:
        if q:c=int(.05*SR);y=f(ns(.05),900,5000)*np.hanning(c)*.10;x[i:i+c]+=y[:max(0,min(c,n-i))]
        i+=int(d*slow*SR)
    add(x,t0,v,.08,wet);return
D5,E5,F5,A5,B4,A4=587.3,659.3,740.0,880.0,493.9,440.0;stop=T['stop']+1.15
song=[(D5,.42),(E5,.42),(F5,.84),(A5,.63),(F5,.21),(E5,.42),(D5,.42),(B4,.84),(A4,.42),(B4,.42),(D5,.84),(E5,.63),(F5,.21),(A5,.42),(F5,.42),(E5,.84)];t0=stop-sum(d for _,d in song);flute(song,t0,.135)
flute([(F5,.9),(E5,1.5)],END+.35,.075,1.4)
# ---------- the red morning
def thud(t,v,h=46,d=.17):q=tt(d*5);add(np.sin(2*np.pi*(h*q+9*.05*(1-np.exp(-q/.05))))*np.exp(-q/d)+f(ns(d*5),90,500)*np.exp(-q/.035)*.25,t,v,0,.5)
def creak(t,v,p=210):q=tt(.55);add(np.sin(2*np.pi*(p+70*np.sin(7*q))*q)*np.hanning(len(q))*f(ns(.55),None,42)*5,t,v,-.2,.5)
def rustle(t,d,v):q=tt(d);add(f(ns(d),1500,7000)*np.hanning(len(q))*np.abs(f(ns(d),None,18))*18,t,v,.1,.2)
drone=lambda s:f(ns(s),None,150)*.9+.25*np.sin(2*np.pi*49*tt(s))+.18*np.sin(2*np.pi*51.9*tt(s))
bed(0,T['lesson']+.2,drone(6),.075,.01,.7);bed(T['boots']-.05,END,drone(3.6),.12,.25,.01)
for i in range(7):thud(.02+i*.9,.30 if i<3 else .22);thud(.30+i*.9,.17) if i<6 else 0
for t,v in((.35,.10),(1.0,.08),(2.9,.07),(4.1,.06)):rustle(T['hook']+t,.6,v)
q=tt(.15);add((np.sin(2*np.pi*430*q)*np.exp(-q/.016)+np.sin(2*np.pi*1010*q)*np.exp(-q/.009)*.5),1.78,.20,0,.6);creak(2.05,.05)
for i in range(6):b=T['fear']+.2+i*.47;thud(b,.16,54,.07);thud(b+.13,.10,50,.06)
# ---------- the warm night
def crickets(s):
    t=tt(s);x=np.zeros_like(t)
    for h in(4100,4550,3850):p=g.uniform(0,1);x+=np.sin(2*np.pi*h*t)*np.clip(np.sin(2*np.pi*(17+h%3)*t),0,1)*(np.sin(2*np.pi*(.7+h%7*.05)*t+p*6)>.1)
    return f(nm(x),2500)
bed(T['lesson']-.3,T['boots'],crickets(18)*.6+f(ns(18),None,300)*.35,.020,.8,.12)
x=f(ns(17),300,3000)*.03
for _ in range(70):i=int(g.uniform(0,16.8)*SR);n=int(g.uniform(.002,.010)*SR);x[i:i+n]+=g.normal(0,1,n)*g.uniform(.1,.7)
bed(T['lesson'],T['boots'],x,.030,.5,.1);rustle(T['stop']+1.9,.8,.035);rustle(T['ready']+.9,.6,.04)
q=tt(.10);add(np.sin(2*np.pi*(900*q+2600*q*q))*np.exp(-q/.02),T['ready']+1.86,.08,.1,.5)   # the poke
# ---------- boots at the door
for i in range(5):thud(T['boots']+.05+i*.60,.30+.07*i,44,.2);creak(T['boots']+.12+i*.60,.03+.008*i,180+i*12)
q=tt(1.6);add(np.sin(2*np.pi*(38*q+14*.09*(1-np.exp(-q/.09))))*np.exp(-q/.42),END-.02,.55,0,.8)
# ---------- duck under the voice, room, limiter
e=np.convolve(np.abs(VO).max(1),np.ones(9600)/9600,'same');du=1/(1+np.clip(e/.05,0,1)*.75);bgD=(DRY-VO)*du[:,None]
n=int(2.0*SR);q=np.arange(n)/SR;ir=g.normal(0,1,(n,2))*np.exp(-q/.34)[:,None]*np.clip(q/.008,0,1)[:,None];ir/=np.sqrt((ir**2).sum(0));R=np.stack([fftconvolve(WET[:,c],f(ir[:,c],180,5200))[:N] for c in(0,1)],1)*(.25+.75*du[:,None])
m=VO+bgD+R*.75;m=np.tanh(m*1.25)/1.25;m*=min(1.6,.86/np.abs(m).max());k=int(.5*SR);m[-k:]*=np.linspace(1,0,k)[:,None];sf.write(H+'/work/mix.wav',m,SR);print('mix',N/SR)
