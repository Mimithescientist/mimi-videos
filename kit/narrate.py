"""Story narrator. Usage: python3 kit/narrate.py episodes/NAME  (use this instead of voice.py for walkthroughs)
One voice, one home pitch, whole passages read in a single go, so it sounds like one person telling one story.
ep.json lines: {"s":scene,"p":passage,"t":text,"gap":silence after,"w":{word:[semitones,length]}}; each line is one cue.
ep.json "arc": per passage [pitch shift, tempo, loudness]. Keep the steps small."""
import sys,os,json,subprocess,re,difflib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,soundfile as sf,actor,sherpa_onnx as so
from speechmos import dnsmos
ep=sys.argv[1];W=ep+'/work';os.makedirs(W,exist_ok=True);E=json.load(open(ep+'/ep.json'));R=44100;F=2**(E.get('lift',3.4)/12);NAR=dict(rng=1.18,wob=0,sty=150,**E.get('narrator',{}))
def lift(a,r,o,sr):sf.write(W+'/r.wav',a,r);subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/r.wav','-af',f'asetrate={r*F:.0f},aresample={sr},atempo={1/F:.4f},highpass=f=85','-ac','1',o],check=True);return sf.read(o)[0]
d=os.path.expanduser('~/.mimi/asr/base.en-');AR=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt')
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
num=lambda n:ONES[n] if n<20 else TENS[n//10]+(' '+ONES[n%10] if n%10 else '') if n<100 else str(n)
norm=lambda z:re.sub(r'[^a-z ]','',re.sub(r'\d+',lambda m:num(int(m[0])),z.lower().replace('-',' '))).split()
def score(a,r,t):
    x=lift(a,r,W+'/q2.wav',16000);x=(x/abs(x).max()*.7).astype(np.float32);q=AR.create_stream();q.accept_waveform(16000,np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]));AR.decode_stream(q);h=difflib.SequenceMatcher(None,norm(t),norm(q.result.text)).ratio()
    y=np.concatenate([x]*int(np.ceil(16000*9.1/len(x))))[:160000];m=dnsmos.run(y,sr=16000);return .5*m['sig_mos']+.5*m['p808_mos'],h
L=E['lines'];PS=sorted({l['p'] for l in L});arc=E.get('arc',[[0,1,.85]]*len(PS));bare=lambda w:w.lower().strip('.,!?…')
# home pitch: what this voice naturally uses on the whole script
base=E.get('base',197)
def words_of(p):
    G=[l for l in L if l['p']==p];t=' '.join(l['t'] for l in G);seen={};wd={};pz={}
    for l in G:
        for i,w in enumerate(l['t'].split()):
            b=bare(w);n=seen.get(b,0);seen[b]=n+1
            if b in l.get('w',{}):wd[f'{b}#{n}']=l['w'][b]
            if i==len(l['t'].split())-1 and l is not G[-1] and l.get('gap'):pz[f'{b}#{n}']=l['gap']
    return G,t,wd,pz
full=np.zeros(R*100);t=.2;C=[];D=[];S=[0];T=[];WT=[];last=0
for p in PS:
    G,tx,wd,pz=words_of(p);st,tp,vol=arc[p];best=None
    for sp in (.97,1,1.03):
        a,r,w=actor.perform(tx,dict(NAR,st=st,tempo=tp,base=base),wd,pz,speed=sp*E.get('pace',1.08));m,h=score(a,r,tx);z=m-2.2*(1-h)
        if best is None or z>best[0]:best=(z,a,r,w,m,h)
    _,a,r,w,m,h=best;o=lift(a,r,W+'/o.wav',R);z0=max(0,np.where(abs(o)>.004)[0][0]-300);z1=np.where(abs(o)>.004)[0][-1]+int(.09*R);o=o[z0:z1];k=int(.03*R);o[-k:]*=np.linspace(1,0,k)
    e=np.sqrt(np.convolve(o**2,np.ones(2205)/2205,'same'));o=o*(.2*vol/.85/np.sqrt((o[e>e.max()*.15]**2).mean()));o=np.where(abs(o)>.7,np.sign(o)*(.7+.25*np.tanh((abs(o)-.7)/.25)),o)  # same loudness by ear, not by peak
    i0=int(t*R);full[i0:i0+len(o)]+=o;j=0;off=z0/R
    for l in G:
        n=len(l['t'].split());q=w[j:j+n];j+=n;c=t+max(0,q[0][1]-off);C.append(round(c,3));D.append(round(q[-1][2]-q[0][1],3));T.append(l['t']);WT.append([[u,round(t+max(0,x-off),3)] for u,x,_ in q])
        if l['s']!=last:S.append(round(c-l.get('lead',.12),3));last=l['s']
    t+=len(o)/R+G[-1].get('gap',.3);print(f'{p:2} clear {h:.2f} natural {m:.2f}  {tx[:60]}',flush=True)
S.append(round(t,3));json.dump(dict(C=C,D=D,S=S,T=T,WT=WT),open(W+'/t.json','w'));sf.write(W+'/voice.wav',full[:int(R*t)],R);print('scenes',S)
