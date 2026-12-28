"""Records an episode in Mimi's voice. Usage: python3 kit/voice.py episodes/NAME
ep.json lines: {"s":scene,"t":text,"n":1|2,"kind":"s"|"c","at":0.5,"fix":true,"gap":0.3}
n=2 splits a line into two cues at the pause nearest "at"; kind "c" = split falls mid-sentence.
Needs models: ~/.mimi/k.onnx and v.bin (see README)."""
import sys,os,json,subprocess;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,soundfile as sf,pyworld as pw
from kokoro_onnx import Kokoro
ep=sys.argv[1];W=ep+'/work';os.makedirs(W,exist_ok=True);M=os.path.expanduser('~/.mimi/')
k=Kokoro(M+'k.onnx',M+'v.bin');g=k.get_voice_style
V=(g('af_heart')*.68+g('zf_xiaoyi')*.32).astype(np.float32);F=2**(4.6/12);TEMPO=.99;R=44100
# Voice "1A": record slower, then resample. That raises the pitch with no resynthesis, so it stays natural.
# Each line is recorded a few ways and the take with the best melody and sentence ending is kept.
def stat(a,r):
    f,t=pw.harvest(a,r,f0_floor=80,f0_ceil=600);f=pw.stonemask(a,f,t,r);v=f[f>0]
    if len(v)<20:return 1,1,0
    m=np.median(v);v=np.where(v>1.75*m,v/2,v);return m,np.median(v[-14:])/m,np.std(np.log2(v/m))*12
# "act" picks how a line is performed. Many takes are recorded and scored for that feeling.
#   mix = voice blend, st = pitch shift added to the base, tempo = speed, rng = wanted melody range (semitones), end = wanted final pitch / median
# Settings below were chosen by measuring naturalness (speechmos DNSMOS): one pure voice, recorded at normal speed,
# a modest pitch lift, almost no processing. Slow recording, voice blends and heavy EQ all scored more robotic.
from speechmos import dnsmos
CAST={'mimi':({'af_heart':1},3.4)}
CMIX,CST=CAST['mimi'];F=2**(CST/12);CRAT=1;V=sum(w*g(n) for n,w in CMIX.items()).astype(np.float32)
#      pitch shift added, tempo, wanted melody range, wanted final pitch / median
ACT={'normal':(0,1.0,3.6,.7),'excited':(.4,1.07,4.8,.72),'deadpan':(-.4,.95,2.4,.8),'curious':(.2,.98,4.2,1.15),'secret':(-.2,.95,3.2,.7),'worried':(.2,.94,3.6,.8),'proud':(0,1.0,4.4,.64)}
def natural(a,r,Fl):
    """0-5, higher sounds more human. Scored after the pitch lift, the way viewers hear it."""
    sf.write(W+'/q.wav',a,r);subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/q.wav','-af',f'asetrate={r*Fl:.0f},aresample=16000,atempo={1/Fl:.4f}','-ac','1',W+'/q2.wav'],check=True)
    x,_=sf.read(W+'/q2.wav');x=x/abs(x).max()*.7;x=np.concatenate([x]*int(np.ceil(16000*9.1/len(x))))[:160000].astype(np.float32);d=dnsmos.run(x,sr=16000);return .5*d['sig_mos']+.5*d['p808_mos']
def take(L):
    st,tp,want,wend=ACT[L.get('act','normal')];Fl=F*2**(st/12);t=L['t'];c=[]
    X={t}|({t[:-1]+'.'} if t.endswith('!') else set())
    for q in (.94,.98,1.02,1.06):
        for x in X:
            a,r=k.create(x,voice=V,speed=tp*L.get('speed',1)*q,lang='en-us');a=np.asarray(a,dtype=np.float64);m,e,s=stat(a,r)
            c.append([abs(s-want)*.16+(abs(e-wend)*2.6 if L.get('fix',True) or 'act' in L else 0)+abs(q-1)*.8,e,a,r])
    c.sort(key=lambda z:z[0])
    for z in c[:5]:z.append(natural(z[2],z[3],Fl))
    z=min(c[:5],key=lambda z:z[0]-z[4]*1.3);L['_F']=Fl;L['_tp']=1;L['_mos']=z[4];return z[2],z[3],z[1]
_AR=None
def heard(a,r,Fl,t):
    """How much of the line a listener would catch, 0-1 (speech recognition on the lifted voice)."""
    global _AR
    import sherpa_onnx as so,re,difflib
    if _AR is None:
        d=os.path.expanduser('~/.mimi/asr/base.en-');_AR=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt')
    x,_=sf.read(W+'/q2.wav',dtype='float32');x=np.concatenate([np.zeros(4800,np.float32),x/abs(x).max()*.7,np.zeros(8000,np.float32)]);q=_AR.create_stream();q.accept_waveform(16000,x);_AR.decode_stream(q)
    N={'5':'five','13':'thirteen','45':'forty five','10':'ten','11':'eleven','6':'six','2':'two','17':'seventeen','24':'twenty four','40':'forty','4':'four','30':'thirty'}
    f=lambda z:re.sub(r'[^a-z ]','',re.sub(r'\d+',lambda m:N.get(m[0],m[0]),z.lower().replace('-',' ').replace('%',' percent')).replace('oclock','')).split()
    return difflib.SequenceMatcher(None,f(t),f(q.result.text)).ratio()
def act(L):
    """Directed line ("mood" in ep.json). Recorded many ways; the take that is clear AND most natural is kept. See kit/actor.py
    "tone": change the mood for one line, e.g. {"end":2} lets a question rise. "speed" is relative to a relaxed narrator pace."""
    import actor,hashlib,pickle;b=None;md={**actor.MOOD[L['mood']],**L.get('tone',{})};ck=W+'/take_'+hashlib.md5((json.dumps({q:v for q,v in L.items() if q not in('gap','lead','s','cap','vol','cut')},sort_keys=True)+str(md)+'v6').encode()).hexdigest()[:10]
    if os.path.exists(ck):b=pickle.load(open(ck,'rb'));L['mixes']=[]
    for mx in L.get('mixes',[None,['af_bella',.5],['af_bella',1],['af_nicole',.5],['af_sarah',.5]]):
        for sp in (.96,1,1.04):
            a,r,w=actor.perform(L['t'],md,L.get('w',{}),L.get('pz',{}),speed=sp*L.get('speed',1)*(1 if 'curve' in L else 1.12),mix=mx,curve=L.get('curve'));m=natural(a,r,F);h=heard(a,r,F,L['t']) if 'curve' not in L else 1
            z=m-2.2*(1-h)
            if b is None or z>b[4]:b=(m,a,r,w,z,h)
    pickle.dump(b,open(ck,'wb'));L['_F']=F;L['_tp']=1;L['_mos']=b[0];L['vol']=L.get('vol',md.get('vol',.85));print('   clear %.2f'%b[5],end=' ')
    if 'cut' in L:L['_cut']=(b[3][L['cut']][2],b[3][L['cut']+1][1])
    L['_w']=b[3];return b[1],b[2],1
def split(a,r,at):
    h=r//100;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);q=e<e.max()*.045;L=[];s=None
    for i,z in enumerate(list(q)+[False]):
        if z and s is None:s=i
        if not z and s is not None:
            if .1*len(q)<(s+i)/2<.9*len(q):L.append((s,i))
            s=None
    if not L:c=int(at*len(a));return c,c
    s,i=max(L,key=lambda z:(z[1]-z[0])-abs((z[0]+z[1])/2/len(q)-at)*60);return s*h,i*h
def swoop(L):
    """Excited sliding shout. "swoop": seconds. Stretches the vowel and draws a rollercoaster melody with a wobble. "breath" (0-1) makes it airy, for a yawn."""
    a,r=k.create(L['t'],voice=V,speed=L.get('speed',.85),lang='en-us');a=np.ascontiguousarray(a,dtype=np.float64);f,tt=pw.harvest(a,r,f0_floor=80,f0_ceil=600);f=pw.stonemask(a,f,tt,r);sp=pw.cheaptrick(a,f,tt,r);ap=pw.d4c(a,f,tt,r)
    v=np.where(f>0)[0];b,e=v[0],v[-1];n=int(L['swoop']*F/.005);p0=max(0,b-8);h1=int(b+(e-b)*.6);h2=int(b+(e-b)*.8)
    idx=np.concatenate([np.arange(p0,h1),np.linspace(h1,h2,max(2,n-(h1-p0)-(e-h2))),np.arange(h2,e)]);N=len(idx);i0=np.clip(idx.astype(int),0,len(f)-1);w=np.arange(N)/N
    mx,my=L.get('mel',[[0,.14,.42,.6,.78,1],[290,350,540,460,510,330]]);mel=np.interp(w,mx,my)*CRAT;mel=mel*(1+L.get('wob',.022)*np.sin(2*np.pi*6.2*w*L['swoop'])*np.clip(w*3,0,1))
    y=pw.synthesize(np.where(f[i0]>0,mel/F,0),sp[i0].copy(order='C'),np.maximum(ap[i0],L.get('breath',0)).copy(order='C'),r);y*=np.interp(np.arange(len(y))/len(y),[0,.01,.5,.85,1],[0,1,1,.8,0]);return y,r,1
E=json.load(open(ep+'/ep.json'));t=.2;C=[];D=[];S=[0];last=0;full=np.zeros(R*90)
WT=[]
for L in E['lines']:
    a,r,end=swoop(L) if 'swoop' in L else act(L) if 'mood' in L else take(L);nz=np.where(abs(a)>.004)[0];z0=max(0,nz[0]-300);a=a[z0:nz[-1]+int(.09*r)];P=[(a,0)];pk=abs(a).max()
    if L.get('n',1)==2:
        s,i=split(a,r,L.get('at',.5));P=[(a[:s+int(.04*r)],max(0,(i-s)/r-.04)),(a[i:],0)]
    if '_cut' in L:
        i=int(L['_cut'][1]*r)-z0-int(.02*r);j=max(0,min(i,int(L['_cut'][0]*r)-z0));P=[(a[:i],0),(a[i:],0)]
    for i in range(len(P)):  # exact time of every spoken word, for captions and drawing
        o0=i and (len(a)-len(P[1][0]))/r;WT.append([])
        if '_w' in L:
            cut=L.get('cut',10**6);WT[-1]=[[w,round(max(0,x0-z0/r-o0),3)] for j,(w,x0,x1) in enumerate(L['_w']) if (j>cut)==(i==1)]
    if L['s']!=last:S.append(round(t-L.get('lead',.12),3));last=L['s']
    for i,(a,pause) in enumerate(P):
        sf.write(W+'/r.wav',a,r);FF=L.get('_F',F)
        subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/r.wav','-af',f'asetrate={r*FF:.0f},aresample={R}'+(f',atempo={1/FF:.4f}' if L.get('_tp') else '')+',highpass=f=85'+(',lowpass=f=1500' if L.get('muffle') else ''),'-ac','1',W+'/o.wav'],check=True)
        o,_=sf.read(W+'/o.wav');m=int(.03*R);o[-m:]*=np.linspace(1,0,m);o*=.85*L.get('vol',1)/max(.3,abs(o).max()) if 'mood' not in L else .85*L['vol']/pk;p=int(t*R);full[p:p+len(o)]+=o
        C.append(round(t,3));D.append(round(len(o)/R,3));t+=len(o)/R+pause
    print(f"{L['t'][:34]:36} end {end:.2f}  natural {L.get('_mos',0):.2f}");t+=L.get('gap',.3)
S.append(round(t,3));T=[]
for L in E['lines']:q=L.get('cap',L['t']);T+=q if isinstance(q,list) else [q]*L.get('n',1)
WT=[[[w,round(c+x,3)] for w,x in q] for c,q in zip(C,WT)]
json.dump(dict(C=C,D=D,S=S,T=T,WT=WT),open(W+'/t.json','w'));sf.write(W+'/voice.wav',full[:int(R*t)],R)
print('cues',list(enumerate(C)));print('scenes',S)
