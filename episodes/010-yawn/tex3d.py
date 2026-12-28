"""Mouth movement and timing for the 3D Mimi shots in kit/yawn3d.py. Run after voice.py."""
import json,os,numpy as np,soundfile as sf
B=os.path.dirname(os.path.abspath(__file__));O=B+'/work/f3/';os.makedirs(O,exist_ok=True)
J=json.load(open(B+'/work/t.json'));a,r=sf.read(B+'/work/voice.wav');a=np.pad(a,(0,r));S,C,D=J['S'],J['C'],J['D'];out={}
def env(s0,n):
    e=[float(np.sqrt((a[int(max(0,s0+f/30)*r):int((max(0,s0+f/30)+.05)*r)]**2).mean()+1e-12)) for f in range(n)];M=max(e);return [round(min(1,q/M*1.1),3) for q in e]
for k,i in(('open',0),('yawn',4),('end',7)):
    n=int((S[i+1]-S[i])*30)+2;out[k]=dict(n=n,env=env(S[i],n))
out['yawn'].update(y0=C[7]-S[4]-.45,y1=C[7]+D[7]-S[4]+.1);out['end']['ask2']=C[13]-S[7]
a0=C[3]-.08;n=int((S[3]-a0)*30)+3;out['stare']=dict(n=n,env=env(a0,n))
json.dump(out,open(O+'yawn.json','w'));print({k:(v['n'],{q:w for q,w in v.items() if q!="env"}) for k,v in out.items()})
