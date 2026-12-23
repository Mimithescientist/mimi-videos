"""Records an episode in Mimi's voice. Usage: python3 kit/voice.py episodes/NAME
ep.json lines: {"s":scene,"t":text,"n":1|2,"kind":"s"|"c","at":0.5,"fix":true,"gap":0.3}
n=2 splits a line into two cues at the pause nearest "at"; kind "c" = split falls mid-sentence.
Needs models: ~/.mimi/k.onnx and v.bin (see README)."""
import sys,os,json,subprocess,numpy as np,soundfile as sf,pyworld as pw
from kokoro_onnx import Kokoro
ep=sys.argv[1];W=ep+'/work';os.makedirs(W,exist_ok=True);M=os.path.expanduser('~/.mimi/')
k=Kokoro(M+'k.onnx',M+'v.bin');g=k.get_voice_style
V=(g('af_heart')*.68+g('zf_xiaoyi')*.32).astype(np.float32);END=.66;PITCH=318;FORMANT=2**(3.4/12);R=44100
def f0(a,r):
    f,t=pw.harvest(a,r,f0_floor=90,f0_ceil=650);return pw.stonemask(a,f,t,r),t
def shape(a,r,do,up):
    a=np.ascontiguousarray(a,dtype=np.float64);f,t=f0(a,r);sp=pw.cheaptrick(a,f,t,r);ap=pw.d4c(a,f,t,r);v=np.where(f>0)[0];f=f.copy()
    if len(v)>20:
        med=np.median(f[v]);f[f>1.75*med]/=2;f[(f>0)&(f<.45*med)]*=2
        if do:
            n=min(95,int(len(v)*.5));b,e=v[-n],v[-1];s0=min(np.median(f[v[-n:-n+12]]),1.12*med)
            p=np.clip((np.arange(len(f))-b)/max(1,(e-b)*.92),0,1);line=s0*(END*med/s0)**p;w=np.clip(p*2.5,0,1)
            f=np.where(f>0,np.exp((1-w)*np.log(np.maximum(f,1))+w*np.log(line)),0)
    return pw.synthesize(f*up,sp,ap,r)
def split(a,r,at):
    h=r//100;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);q=e<e.max()*.045;L=[];s=None
    for i,z in enumerate(list(q)+[False]):
        if z and s is None:s=i
        if not z and s is not None:
            if .1*len(q)<(s+i)/2<.9*len(q):L.append((s,i))
            s=None
    if not L:c=int(at*len(a));return c,c
    s,i=max(L,key=lambda z:(z[1]-z[0])-abs((z[0]+z[1])/2/len(q)-at)*60);return s*h,i*h
E=json.load(open(ep+'/ep.json'));raw=[];meds=[]
for L in E['lines']:
    a,r=k.create(L['t'],voice=V,speed=L.get('speed',.96),lang='en-us');a=np.asarray(a,dtype=np.float64);nz=np.where(abs(a)>.004)[0];a=a[max(0,nz[0]-200):nz[-1]+int(.06*r)]
    P=[(a,0)]
    if L.get('n',1)==2:
        s,i=split(a,r,L.get('at',.5));P=[(a[:s+int(.03*r)],max(0,(i-s)/r-.03)),(a[i:],0)]
    raw.append((L,P));f,_=f0(a,r);meds.append(np.median(f[f>0]))
UP=PITCH/np.median(meds)/FORMANT;t=.2;C=[];D=[];S=[0];last=0;full=np.zeros(R*90)
for L,P in raw:
    if L['s']!=last:S.append(round(t-.12,3));last=L['s']
    for i,(a,pause) in enumerate(P):
        y=shape(a,r,L.get('fix',True) and not(L.get('kind')=='c' and i==0),UP);sf.write(W+'/r.wav',y,r)
        subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/r.wav','-af',f'asetrate={r*FORMANT:.0f},aresample={R},atempo={1/FORMANT:.4f},highpass=f=130,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2:attack=8:release=140','-ac','1',W+'/o.wav'],check=True)
        o,_=sf.read(W+'/o.wav');m=int(.03*R);o[-m:]*=np.linspace(1,0,m);o*=.85/max(.3,abs(o).max());p=int(t*R);full[p:p+len(o)]+=o
        C.append(round(t,3));D.append(round(len(o)/R,3));t+=len(o)/R+pause
    t+=L.get('gap',.3)
S.append(round(t,3));json.dump(dict(C=C,D=D,S=S),open(W+'/t.json','w'));sf.write(W+'/voice.wav',full[:int(R*t)],R)
print('cues',list(enumerate(C)));print('scenes',S)
