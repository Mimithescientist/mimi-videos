"""Mixes voice, music and effects. ep.json: "sfx":[[kind,cue,offset],...], "mystery":n scenes, "mute":[cue,offset,scene]"""
import sys,json,numpy as np,soundfile as sf
ep=sys.argv[1];W=ep+'/work';J=json.load(open(W+'/t.json'));E=json.load(open(ep+'/ep.json'));C,S=J['C'],J['S'];R=44100;v,_=sf.read(W+'/voice.wav');N=len(v);L=N/R;h=R//30
e=np.array([np.sqrt((v[i*h:(i+1)*h]**2).mean()) for i in range(N//h)]);json.dump([round(float(min(1,z/(e.max()*.75))),3) for z in e],open(W+'/env.json','w'))
rng=np.random.default_rng(E.get('seed',3));mu=np.zeros(N+3*R);fx=np.zeros(N+3*R)
def add(o,t,y):
    i=int(max(0,t)*R);y=y[:len(o)-i];o[i:i+len(y)]+=y
m=lambda n:440*2**((n-69)/12)
def pl(f,d,g):
    t=np.arange(int(d*R))/R;return g*(np.sin(2*np.pi*f*t)+.2*np.sin(6*np.pi*f*t)*np.exp(-10*t))*np.exp(-t*5/d)*np.minimum(1,t*300)
K=E.get('key',0);b=60/E.get('bpm',124);A=[[(45,[69,72,76,81]),(41,[69,72,77,81]),(48,[67,72,76,79]),(43,[67,71,74,79])],[(48,[67,72,76,79]),(43,[67,71,74,79]),(45,[69,72,76,81]),(41,[69,72,77,81])],[(50,[69,74,77,81]),(43,[71,74,79,83]),(48,[67,72,76,79]),(45,[69,72,76,81])]][E.get('prog',0)]
mt=E.get('mute');stop,res=(C[mt[0]]+mt[1],S[mt[2]]) if mt else (1e9,1e9);myst=S[E.get('mystery',1)]
for i in range(int(L/b)):
    t=i*b;r,c=A[(i//4)%4];r+=K;c=[q+K for q in c]
    if stop<=t<res:continue
    n=np.arange(int(.2*R))/R
    if t<myst:add(mu,t,pl(m(r-12 if i%2==0 else r-5),.4,.35));add(mu,t+b/2,pl(m(c[i%2]),.2,.07));continue
    if i%2==0:add(mu,t,.42*np.sin(2*np.pi*(48*n+4*(1-np.exp(-30*n))))*np.exp(-16*n));add(mu,t,pl(m(r),.5,.22))
    else:add(mu,t,.09*rng.normal(size=6000)*np.exp(-np.arange(6000)/1200))
    for q in (0,.5):add(mu,t+q*b,pl(m(c[(i+int(q*4))%4]),.35,.1));add(mu,t+q*b,.02*rng.normal(size=1500)*np.exp(-np.arange(1500)/250))
def swp(t,a,z,d,g):
    n=np.arange(int(d*R))/R;f=a*(z/a)**(n/d);add(fx,t,g*np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-n*3/d)*np.minimum(1,n*400))
def whoosh(t,d=.3,g=.12):
    n=np.arange(int(d*R));y=np.convolve(rng.normal(size=len(n)),np.ones(12)/12,'same');add(fx,t,g*2.5*y*np.sin(np.pi*n/len(n)))
for s in S[1:-1]:whoosh(s-.08)
def tock(t,f=520,g=.5):
    n=np.arange(int(.16*R))/R;y=np.sin(2*np.pi*f*n)*np.exp(-38*n)+.5*np.sin(2*np.pi*f*2.76*n)*np.exp(-70*n)+.5*np.sin(2*np.pi*f*.5*n)*np.exp(-30*n);y[:220]+=rng.normal(size=220)*np.exp(-np.arange(220)/40)*.5;add(fx,t,g*y)
def squish(t,g=.5):
    d=.34;n=np.arange(int(d*R))/R;z=rng.normal(size=len(n));F=np.fft.rfft(z);q=np.fft.rfftfreq(len(n),1/R);y=np.fft.irfft(F*np.exp(-((q-750)/450)**2),len(n));y/=abs(y).max()
    y*=np.sin(np.pi*n/d)**1.5*(.55+.45*np.sin(2*np.pi*(24*n+30*n*n)));add(fx,t,g*(y+.35*np.sin(2*np.pi*(170*n-120*n*n))*np.sin(np.pi*n/d)))
def cork(t,g=.6):
    n=np.arange(int(.12*R))/R;add(fx,t,g*np.sin(2*np.pi*(380*n+3200*n*n))*np.exp(-32*n)*np.minimum(1,n*2500))
for ev in E.get('sfx',[]):
    kind,cue,off=ev[:3];t=C[cue]+off
    if kind=='tock':tock(t,*ev[3:])
    if kind=='squish':squish(t)
    if kind=='cork':cork(t)
    if kind=='beeps':[swp(q,980,980,.09,.13) for q in np.arange(C[cue]+off,C[ev[3]]-.15,1/2.2)]
    if kind=='flat':
        n=np.arange(int(1.6*R))/R;add(fx,t,.1*np.sin(2*np.pi*980*n)*np.minimum(1,(1.6-n)*8))
    if kind=='rumble':
        d=ev[3];n=np.arange(int(d*R))/R;y=np.convolve(rng.normal(size=len(n)),np.ones(260)/260,'same');y/=abs(y).max();add(fx,t,.75*y*(n/d)**1.3*(.7+.3*np.sin(2*np.pi*11*n)))
    if kind=='crash':
        d=ev[3]
        for q in np.sort(rng.random(70))*d:tock(t+q,float(rng.uniform(150,520)),float(rng.uniform(.1,.26)))
        n=np.arange(int((d+.4)*R))/R;y=np.convolve(rng.normal(size=len(n)),np.ones(90)/90,'same');y/=abs(y).max();add(fx,t,.6*y*np.minimum(1,n*8)*np.minimum(1,(d+.4-n)*4))
    if kind=='drum':
        d=ev[3]
        for q in np.arange(0,d,.045):
            n=np.arange(int(.06*R))/R;add(fx,t+q,(.07+.16*q/d)*(rng.normal(size=len(n))*.5+np.sin(2*np.pi*190*n))*np.exp(-60*n))
    if kind=='buzz':
        n=np.arange(int(.34*R))/R;add(fx,t,.13*np.sign(np.sin(2*np.pi*118*n))*np.minimum(1,(.34-n)*25))
    if kind=='beat':
        for q,k in((0,1),(.15,.7)):
            n=np.arange(int(.22*R))/R;add(fx,t+q,.85*k*np.sin(2*np.pi*(52*n+34*(1-np.exp(-30*n))/30*1.6))*np.exp(-16*n)*np.minimum(1,n*300))
    if kind=='ding':add(fx,t,pl(m(88),.9,.3));add(fx,t+.09,pl(m(93),.9,.22))
    if kind=='rustle':
        for q in range(ev[3] if len(ev)>3 else 4):
            n=np.arange(int(.1*R));y=np.diff(rng.normal(size=len(n)+1));add(fx,t+q*.11,.1*y*np.sin(np.pi*n/len(n)))
    if kind=='cricket':
        for c0 in range(ev[3] if len(ev)>3 else 2):
            for q in range(3):
                n=np.arange(int(.035*R))/R;add(fx,t+c0*.42+q*.055,.13*np.sin(2*np.pi*4300*n)*np.sin(np.pi*n/.035))
    if kind=='crunch':
        for c0 in range(ev[3] if len(ev)>3 else 1):
            n=np.arange(int(.13*R))/R;y=rng.normal(size=len(n))*(rng.random(len(n))>.86);y=np.convolve(y,np.ones(7)/7,'same');y/=abs(y).max()+1e-9;add(fx,t+c0*.14,.42*y*np.exp(-15*n)+.3*np.sin(2*np.pi*(260-60*n/.13)*n)*np.exp(-34*n))
    if kind=='skitter':
        for q in np.arange(0,ev[3],.047):tock(t+q,float(rng.uniform(900,1500)),.09)
    if kind=='run':[tock(t+i*ev[4],m(ev[5]+[0,2,4,7,9][i%5]+12*(i//5)),.42) for i in range(ev[3])]
    if kind=='pop':swp(t,420,1100,.09,.22)
    if kind=='plop':swp(t,520,150,.14,.4)
    if kind=='down':swp(t,300,45,.6,.4)
    if kind=='up':swp(t,250,1300,.5,.14)
    if kind=='rewind':[swp(t+j*.07,1400-j*90,700-j*40,.07,.12) for j in range(12)]
    if kind=='boing':
        n=np.arange(int(.5*R))/R;add(fx,t,.25*np.sin(2*np.pi*(180*n+14*np.sin(2*np.pi*9*n)/9))*np.exp(-7*n))
    if kind=='tada':[add(fx,t+q*.07,pl(m(f),.5,.16)) for q,f in enumerate([76,81,88])]
    if kind=='whoosh':whoosh(t,.6,.2)
    if kind=='inhale':  # breath drawn in before a yawn: airy noise that brightens as it fills
        d=ev[3];n=np.arange(int(d*R));z=rng.normal(size=len(n));lo=np.convolve(z,np.ones(40)/40,'same');hi=np.convolve(z,np.ones(9)/9,'same')-lo;q=n/len(n);y=lo*(1-q)*2.2+hi*q*1.3;add(fx,t,.55*y*np.sin(np.pi*q**1.4)**1.2)
    if kind=='dogyawn':  # small squeaky whine that rises, then falls
        d=ev[3];n=np.arange(int(d*R))/R;q=n/d;f=np.interp(q,[0,.18,.45,1],[620,980,1280,430]);ph=2*np.pi*np.cumsum(f)/R;y=np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph)+.25*np.convolve(rng.normal(size=len(n)),np.ones(8)/8,'same');add(fx,t,.17*y*np.minimum(1,q*9)*np.minimum(1,(1-q)*4))
    if kind in('wind','clang','screech','prop','cheer','creak'):  # [kind,cue,offset,seconds,gain]
        d=ev[3];g=ev[4] if len(ev)>4 else .1;n=int(d*R);T=np.arange(n)/R;u=T/d
        def band(f0,w):
            z=rng.normal(size=n);F=np.fft.rfft(z);q=np.fft.rfftfreq(n,1/R);y=np.fft.irfft(F*np.exp(-((np.log(q+1)-np.log(f0))/w)**2),n);return y/(y.std()+1e-9)
        if kind=='wind':y=band(320,.8)*(1+.3*np.sin(2*np.pi*1.7*T))+.45*band(1500,.5)*(1+.5*np.sin(2*np.pi*2.9*T));y*=np.minimum(1,np.minimum(T/.25,(d-T)/.12))
        if kind=='clang':y=sum(a*np.sin(2*np.pi*f*T+p)*np.exp(-T*k) for a,f,p,k in((1,196,0,5),(.8,523,1,6),(.7,811,2,8),(.6,1287,.5,10),(.45,2210,1.5,14),(.3,3490,.2,20)))+1.6*band(2600,.9)*np.exp(-T*38)
        if kind=='screech':f=2300-900*u+90*np.sin(2*np.pi*31*T);y=(.5*np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*.5+band(3200,.35)+.6*band(5200,.3))*np.interp(u,[0,.04,.6,1],[0,1,.75,0])
        if kind=='prop':f=82-6*u;ph=2*np.pi*np.cumsum(f)/R;y=(np.sin(ph)+.7*np.sin(2*ph+.4)+.5*np.sin(3*ph)+.35*np.sin(4.02*ph)+.3*band(500,.7))*(1+.35*np.sin(2*np.pi*13*T))*np.interp(u,[0,.35,.75,1],[.35,1,.7,.35])*np.minimum(1,(d-T)/.05)
        if kind=='cheer':y=(band(900,.45)+.7*band(1700,.4)*(1+.6*np.sin(2*np.pi*7*T+np.sin(5*T))))*np.interp(u,[0,.15,.5,1],[0,1,.7,0])
        if kind=='creak':f=170+60*np.sin(2*np.pi*.9*T)+40*u;y=np.sign(np.sin(2*np.pi*np.cumsum(f*.35)/R))*band(900,.5)*np.interp(u,[0,.2,.8,1],[0,1,1,0])
        add(fx,t,g*y)
    if kind in('rain','water','thunder'):  # real weather: shaped noise. [kind,cue,offset,seconds,gain]
        d=ev[3];g=ev[4] if len(ev)>4 else .1;n=int(d*R);z=rng.normal(size=n);F=np.fft.rfft(z);q=np.fft.rfftfreq(n,1/R);T=np.arange(n)/R
        sh={'rain':np.exp(-((np.log(q+1)-np.log(3200))/.95)**2),'water':np.exp(-((np.log(q+1)-np.log(700))/.7)**2),'thunder':np.exp(-q/95)*(q>22)}[kind];y=np.fft.irfft(F*sh,n);y/=y.std()+1e-9
        if kind=='rain':
            for i in rng.integers(0,max(1,n-900),int(d*26)):k=np.arange(900)/R;y[i:i+900]+=rng.uniform(.6,2.2)*np.sin(2*np.pi*rng.uniform(1500,4200)*k)*np.exp(-k*260)
        if kind=='water':y*=1+.35*np.sin(2*np.pi*5.3*T+2*np.sin(2*np.pi*1.7*T))
        if kind=='thunder':y*=np.interp(T/d,[0,.03,.12,.2,.4,1],[0,1,.45,.8,.3,0])
        else:y*=np.minimum(1,np.minimum(T/.12,(d-T)/.35))
        add(fx,t,g*y)
mu=mu[:N];fx=fx[:N];w=np.convolve(np.repeat(e,h),np.ones(R//5)/(R//5),'same');w=np.pad(w,(0,N-len(w)))/w.max();mu*=E.get('music',.3)/abs(mu).max()*(1-.45*w);q=int((.08 if E.get('loop') else .6)*R);mu[-q:]*=np.linspace(1,0,q)
dk=np.clip(np.convolve((np.abs(v)>.02).astype(float),np.ones(int(.12*R))/int(.12*R),'same')*1.6,0,1)
fx*=1-E.get('duck',0)*dk
sf.write(W+'/mix.wav',np.clip(v+mu+fx*E.get('fx',.55),-.99,.99),R)
