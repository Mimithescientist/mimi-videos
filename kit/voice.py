"""Records an episode in Mimi's voice. Usage: python3 kit/voice.py episodes/NAME
ep.json lines: {"s":scene,"t":text,"n":1|2,"kind":"s"|"c","at":0.5,"fix":true,"gap":0.3}
n=2 splits a line into two cues at the pause nearest "at"; kind "c" = split falls mid-sentence.
Needs models: ~/.mimi/k.onnx and v.bin (see README)."""
import sys,os,json,subprocess,numpy as np,soundfile as sf,pyworld as pw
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
def take(L):
    c=[];t=L['t'];sp0=L.get('speed',1.0)*TEMPO/F
    for q in (.94,.97,1,1.03,1.06):
        for x in ({t,t[:-1]+'.'} if t.endswith('!') else {t}):
            a,r=k.create(x,voice=V,speed=sp0*q,lang='en-us');a=np.asarray(a,dtype=np.float64);m,e,s=stat(a,r)
            c.append(((max(0,e-.72)*4+max(0,.5-e)*2 if L.get('fix',True) else 0)-min(s,4.5)*.12+abs(q-1),e,a,r))
    z=min(c,key=lambda z:z[0]);return z[2],z[3],z[1]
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
    """Excited sliding shout. "swoop": seconds. Stretches the vowel and draws a rollercoaster melody with a wobble."""
    a,r=k.create(L['t'],voice=V,speed=L.get('speed',.85),lang='en-us');a=np.ascontiguousarray(a,dtype=np.float64);f,tt=pw.harvest(a,r,f0_floor=80,f0_ceil=600);f=pw.stonemask(a,f,tt,r);sp=pw.cheaptrick(a,f,tt,r);ap=pw.d4c(a,f,tt,r)
    v=np.where(f>0)[0];b,e=v[0],v[-1];n=int(L['swoop']*F/.005);p0=max(0,b-8);h1=int(b+(e-b)*.6);h2=int(b+(e-b)*.8)
    idx=np.concatenate([np.arange(p0,h1),np.linspace(h1,h2,max(2,n-(h1-p0)-(e-h2))),np.arange(h2,e)]);N=len(idx);i0=np.clip(idx.astype(int),0,len(f)-1);w=np.arange(N)/N
    mx,my=L.get('mel',[[0,.14,.42,.6,.78,1],[290,350,540,460,510,330]]);mel=np.interp(w,mx,my);mel=mel*(1+.022*np.sin(2*np.pi*6.2*w*L['swoop'])*np.clip(w*3,0,1))
    y=pw.synthesize(np.where(f[i0]>0,mel/F,0),sp[i0].copy(order='C'),ap[i0].copy(order='C'),r);y*=np.interp(np.arange(len(y))/len(y),[0,.01,.5,.85,1],[0,1,1,.8,0]);return y,r,1
E=json.load(open(ep+'/ep.json'));t=.2;C=[];D=[];S=[0];last=0;full=np.zeros(R*90)
for L in E['lines']:
    a,r,end=swoop(L) if 'swoop' in L else take(L);nz=np.where(abs(a)>.004)[0];a=a[max(0,nz[0]-300):nz[-1]+int(.09*r)];P=[(a,0)]
    if L.get('n',1)==2:
        s,i=split(a,r,L.get('at',.5));P=[(a[:s+int(.04*r)],max(0,(i-s)/r/F-.04)),(a[i:],0)]
    if L['s']!=last:S.append(round(t-.12,3));last=L['s']
    for i,(a,pause) in enumerate(P):
        sf.write(W+'/r.wav',a,r)
        subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/r.wav','-af',f'asetrate={r*F:.0f},aresample={R},highpass=f=130,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-18dB:ratio=1.7:attack=12:release=160'+(',lowpass=f=1500' if L.get('muffle') else ''),'-ac','1',W+'/o.wav'],check=True)
        o,_=sf.read(W+'/o.wav');m=int(.03*R);o[-m:]*=np.linspace(1,0,m);o*=.85/max(.3,abs(o).max());p=int(t*R);full[p:p+len(o)]+=o
        C.append(round(t,3));D.append(round(len(o)/R,3));t+=len(o)/R+pause
    print(f"{L['t'][:34]:36} end {end:.2f}");t+=L.get('gap',.3)
S.append(round(t,3));json.dump(dict(C=C,D=D,S=S),open(W+'/t.json','w'));sf.write(W+'/voice.wav',full[:int(R*t)],R)
print('cues',list(enumerate(C)));print('scenes',S)
