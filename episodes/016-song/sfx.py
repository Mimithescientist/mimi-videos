"""016 sound effects only, no music: he adds the song. python3 sfx.py OUT.wav"""
import numpy as np,sys,os,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;H=os.path.dirname(os.path.abspath(__file__));T={l.split()[0]:float(l.split()[1]) for l in subprocess.run([sys.executable,H+'/film.py','list'],capture_output=True,text=True).stdout.splitlines() if l.split()[0]!='END'};E_=float(subprocess.run([sys.executable,H+'/film.py','list'],capture_output=True,text=True).stdout.splitlines()[-1].split()[1]);N=int((E_+2.6)*SR);X=np.zeros((N,2));W=np.zeros((N,2));g=np.random.default_rng(5)
def f(x,lo=None,hi=None,o=2):
    if lo and hi:return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
    return sosfilt(butter(o,lo or hi,'high' if lo else 'low',fs=SR,output='sos'),x)
def add(x,t,v=1,pan=0,wet=.3):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0:s=np.stack([x[:n]*(1-max(0,pan)),x[:n]*(1+min(0,pan))],1)*v;X[i:i+n]+=s;W[i:i+n]+=s*wet
def bed(a,b,x,v,fi=.5,fo=.5):n=int((b-a)*SR);y=x[:n].copy();e=np.ones(n);k=int(fi*SR);e[:k]=np.linspace(0,1,k);k=int(fo*SR);e[-k:]*=np.linspace(1,0,k);add(y*e,a,v,0,.15)
ns=lambda s:g.normal(0,1,int(s*SR));nm=lambda x:x/(np.abs(x).max()+1e-9);tt=lambda s:np.arange(int(s*SR))/SR
def wind(s,lo=120,hi=700,sp=.13):t=tt(s);return nm(f(ns(s),lo,hi))*(.55+.45*np.sin(2*np.pi*sp*t+1))
def crickets(s):
    t=tt(s);x=np.zeros_like(t)
    for q in(4100,4550,3850):p=g.uniform(0,1);x+=np.sin(2*np.pi*q*t)*np.clip(np.sin(2*np.pi*(17+q%3)*t),0,1)*(np.sin(2*np.pi*(.7+q%7*.05)*t+p*6)>.1)
    return f(nm(x),2500)
def birds(s,k=1.1):
    x=np.zeros(int(s*SR))
    for _ in range(int(s*k)):
        d=g.uniform(.06,.16);t=tt(d);b=g.uniform(2300,4200);a=int(g.uniform(0,s-.6)*SR)
        for j in range(g.integers(1,4)):y=np.sin(2*np.pi*(b*t+g.uniform(-3000,3000)*t*t))*np.hanning(len(t))*g.uniform(.3,1);i=a+int(j*.13*SR);x[i:i+len(y)]+=y[:max(0,len(x)-i)]
    return x
def step(h=1):t=tt(.16);return (f(ns(.16),200,1800)*np.exp(-t/.022)*.5+np.sin(2*np.pi*75*t)*np.exp(-t/.03))*h
def steps(a,b,rate,v,n=1,sp=.5):
    for _ in range(n):
        t=a+g.uniform(0,1/rate);q=rate*g.uniform(.85,1.15);p=g.uniform(-.7,.7)
        while t<b:add(step(g.uniform(.5,1)),t,v,p,.25);t+=1/q*g.uniform(.92,1.08)
def crowd(s):
    x=np.zeros(int(s*SR));t=tt(s)
    for i in range(9):y=f(ns(s),g.uniform(180,320),g.uniform(600,1300));e=np.clip(f(ns(s),None,3.5),0,None);x+=y/np.abs(y).max()*e/(e.max()+1e-9)
    return nm(x)
def horn(s):   # a voice through a loudspeaker, no real words
    t=tt(s);e=np.clip(np.sin(2*np.pi*2.6*t)+.35*np.sin(2*np.pi*4.3*t+1),0,1)**.6*(np.sin(2*np.pi*.38*t+.4)>-.55);p=np.cumsum(165+28*np.sin(2*np.pi*.9*t)+16*np.sin(2*np.pi*3.1*t))/SR;v=np.sign(np.sin(2*np.pi*p))*.6+f(ns(s),None,4000)*.25;return nm(np.tanh(2.5*f(v,650,2100)*e))
def tock(v,t,k=1):q=tt(.12);add((np.sin(2*np.pi*620*k*q)*np.exp(-q/.012)+np.sin(2*np.pi*1450*k*q)*np.exp(-q/.007)*.5+f(ns(.12),900,5000)*np.exp(-q/.003)*.3),t,v,0,.5)
def thud(t,v,h=48,d=.16):q=tt(d*5);add(np.sin(2*np.pi*(h*q+10*.05*(1-np.exp(-q/.05))))*np.exp(-q/d),t,v,0,.4)
def rustle(t,d,v):q=tt(d);add(f(ns(d),1500,7000)*np.hanning(len(q))*np.abs(f(ns(d),None,18))*18,t,v,0,.2)
def fire(s,v=1):
    x=f(ns(s),None,240)*.8+f(ns(s),400,2500)*.05
    for _ in range(int(s*13)):i=int(g.uniform(0,s-.05)*SR);n=int(g.uniform(.002,.012)*SR);x[i:i+n]+=g.normal(0,1,n)*g.uniform(.2,1.4)
    return nm(x)
t=T
# hiding
bed(t['hide'],t['play'],f(ns(8),None,160),.10,.02,.3);bed(t['hide'],t['door'],horn(4),.05,.02,.4)
for i in range(9):thud(t['hide']+.25+i*.72,.32 if i<8 else .1);thud(t['hide']+.43+i*.72,.20)
rustle(t['hide']+.6,.9,.10);rustle(t['hide']+1.4,.5,.10)
for i in range(4):add(step(1.6),t['door']+.35+i*.36,.55,-.4,.6)
q=tt(.7);add(np.sin(2*np.pi*(190+90*q)*q)*f(ns(.7),None,30)*3*np.hanning(len(q)),t['door']+.2,.05,-.4,.5)
# lesson
for a,b in(('play','street'),('today','sky')):bed(t[a],t[b],birds(t[b]-t[a]+.1)*.5+wind(t[b]-t[a]+.1)*.35,.085,.8,.5)
for s in('miss','kid'):
    b=t[s]+(2.45 if s=='miss' else 2.35);tock(.42,b+.38);tock(.20,b+.70,1.06);tock(.10,b+.92,1.1)
for s,a in(('again',1.6),('teach',2.2)):rustle(t[s]+a,1.5,.045)
# evacuation
bed(t['street'],t['hands'],crowd(16)*.8+wind(16)*.3,.11,.15,.6);bed(t['street'],t['leave']+2,horn(7.6),.075,.05,1.5);steps(t['street'],t['leave']+4.2,1.9,.05,16);steps(t['road'],t['road']+5.4,1.7,.045,18)
x=f(ns(6),40,170);bed(t['street'],t['street']+5.4,x*(.7+.3*np.sign(np.sin(2*np.pi*23*tt(6)))),.05,.1,.5)
bed(t['hands'],t['alone'],crowd(10)*.8,.12,.3,.2);steps(t['hands'],t['alone'],1.9,.06,14);rustle(t['hands']+2.0,.9,.12);thud(t['hands']+2.5,.5,42,.3)
for i in range(12):thud(t['hands']+2.9+i*.62,.26+.012*i);thud(t['hands']+3.08+i*.62,.16)
bed(t['alone'],t['camp'],crickets(5)*.35+wind(5)*.6,.07,.5,.5)
# camp
bed(t['camp'],t['fire'],wind(7,150,900)+.0,.10,.4,.3);steps(t['camp'],t['fire'],1.5,.045,12)
for i in range(5):tock(.07,t['camp']+.6+i*1.03,.35);rustle(t['camp']+.3+i*1.1,.4,.05)
bed(t['fire'],t['stick'],fire(7),.16,.3,.5);add(fire(1.2)*np.exp(-tt(1.2)/.4),t['fire']+1.78,.5);add(f(ns(1.4),200,2200)*np.exp(-tt(1.4)/.35),t['fire']+1.76,.10)
bed(t['stick'],t['free'],crickets(27)*.40+wind(27)*.35,.055,.6,.6);r=f(ns(4.4),900,9000)+f(ns(4.4),150,500)*.5;bed(t['years']+3.7,t['years']+7.7,r,.035,.4,.4)
rustle(t['stick']+1.5,.5,.06)
# after
bed(t['free'],t['home'],wind(6)+birds(6,.5)*.4,.10,.5,.4);bed(t['home'],t['ruin'],wind(6)*.6+birds(6,.9)*.5,.09,.4,.4);steps(t['home'],t['ruin'],1.7,.12,2)
bed(t['ruin'],t['today'],wind(19,110,600),.10,.5,.7)
for i in range(6):add(step(1.1),t['ruin']+.3+i*.46,.20,-.3,.5)
for i in range(3):q=tt(.5);add(np.sin(2*np.pi*(240+60*np.sin(9*q))*q)*np.hanning(len(q))*f(ns(.5),None,40)*4,t['ruin']+1.0+i*1.1,.035,-.3,.5)
bed(t['wait']+.6,t['wait']+1.9,crickets(2),.030);bed(t['wait']+3.0,t['wait']+4.3,crickets(2),.030)
for i in range(5):q=tt(.34);add(f(ns(.34),1200,6000)*np.hanning(len(q)),t['today']+.15+i*.55,.05,.1,.2)   # the knife
steps(t['today']+3.2,t['today']+4.6,3.4,.10,1)
bed(t['sky'],t['sky']+15,crickets(15.2)*.30+wind(15.2)*.4,.05,1,1.5)
n=int(1.7*SR);q=np.arange(n)/SR;ir=g.normal(0,1,(n,2))*np.exp(-q/.28)[:,None];ir/=np.sqrt((ir**2).sum(0));R=np.stack([fftconvolve(W[:,c],f(ir[:,c],None,5000))[:N] for c in(0,1)],1);m=X+R*.6;m[int(E_*SR):]=0;m=np.tanh(m*1.5)/1.5;m*=.55/np.percentile(np.abs(m),99.95);m=np.clip(m,-.9,.9);sf.write(sys.argv[1],m,SR);print('sfx',N/SR)
