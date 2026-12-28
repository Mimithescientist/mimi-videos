"""Mimi's acting. Opens up the voice model so pitch, loudness and timing can be directed word by word
BEFORE the sound is made, so it stays as natural as an ordinary recording (no pitch editing afterwards).
  perform("I just broke a chip!", mood={...}, words={"broke":[3,1.3,.2]}, pause={"okay":.2})
  words: word -> [semitones up, how much longer, extra loudness]     pause: seconds of silence after a word"""
import os,numpy as np,onnx,onnxruntime as ort
from onnx import helper as H,TensorProto as TP
from kokoro_onnx import Kokoro
M=os.path.expanduser('~/.mimi/');SR=24000
def build():
    a,b=M+'k_plan.onnx',M+'k_say.onnx'
    if os.path.exists(a) and os.path.exists(b):return a,b
    DUR,F0,N='/encoder/Clip_output_0','/encoder/Squeeze_output_0','/encoder/Squeeze_1_output_0'
    m=onnx.load(M+'k.onnx');g=m.graph
    for n in g.node:
        for i,q in enumerate(n.input):
            if n.name=='/encoder/Cast' and q==DUR:n.input[i]='dur_in'
            if n.name=='/encoder/Reshape' and q==F0:n.input[i]='f0_in'
            if n.name=='/encoder/Reshape_1' and q==N:n.input[i]='n_in'
    g.input.extend([H.make_tensor_value_info('dur_in',TP.FLOAT,None),H.make_tensor_value_info('f0_in',TP.FLOAT,None),H.make_tensor_value_info('n_in',TP.FLOAT,None)])
    onnx.save(m,b)
    m=onnx.load(M+'k.onnx');g=m.graph;del g.output[:]
    g.output.extend([H.make_tensor_value_info(q,TP.FLOAT,None) for q in(DUR,F0,N)])
    onnx.utils.Extractor(m)  # validates names
    from onnx.utils import extract_model
    onnx.save(m,a+'.tmp');os.replace(a+'.tmp',a);return a,b
_A,_B=build();o=ort.SessionOptions();o.log_severity_level=3
PLAN=ort.InferenceSession(_A,o,providers=['CPUExecutionProvider']);SAY=ort.InferenceSession(_B,o,providers=['CPUExecutionProvider']);K=Kokoro(M+'k.onnx',M+'v.bin')
# mood: st = pitch up/down (semitones), rng = how big the ups and downs are (1 = as recorded), tempo, vol, end = slide over the last third (semitones),
#       wob = nervous tremble (semitones), rise = builds from start to end (semitones)
MOOD={'normal':{},'panic':dict(st=2.2,rng=1.35,tempo=1.12,vol=1,wob=.35),'nervous':dict(st=.8,rng=1.3,tempo=1.0,vol=.8,wob=.3),'gleeful':dict(st=1.4,rng=1.5,tempo=1.06,vol=.95),
'awe':dict(st=.2,rng=1.35,tempo=.88,vol=.72),'shocked':dict(st=1.4,rng=1.45,tempo=1.0,vol=1,rise=2.2),'flat':dict(st=-1.6,rng=.6,tempo=.93,vol=.66),'dazed':dict(st=-1.2,rng=1.15,tempo=.84,vol=.66,end=-1.5),
'curious':dict(st=.5,rng=1.4,tempo=.98,vol=.8),'proud':dict(st=.5,rng=1.4,tempo=.98,vol=.88,end=-1),'story':dict(st=.2,rng=1.4,tempo=1.02,vol=.85)}
VOW=set('aeiouæɑɐɒɔəɚɛɜɪʊʌyøœᵻAIOWY');FPS=40
def warp(v,d0,d1):
    """v has 2 values per frame. Move it from timing d0 to timing d1, token by token."""
    out=[];p=0
    for a,b in zip(d0,d1):
        a,b=int(a)*2,int(b)*2;s=v[p:p+a];p+=a
        if b:out.append(s if a==b else np.interp((np.arange(b)+.5)/b*a-.5,np.arange(a),s))
    return np.concatenate(out)
def words_split(ph,t,lang):
    """The phonemizer glues some small words together ("than a"). Cut them apart so every written word has its own sounds."""
    from difflib import SequenceMatcher as SM;from itertools import combinations
    bare=lambda q:''.join(c for c in q if c not in 'ˈˌ.,!?…;:');W=t.split();P=ph.split();k=len(W)-len(P)
    if k<=0:return ' '.join(P)
    ind=['ɐ' if w.lower()=='a' else bare(K.tokenizer.phonemize(w,lang)).strip() for w in W];best=None
    for M_ in combinations(range(len(P)),k):  # which spoken chunks hold two written words
        j=0;z=0
        for i,p in enumerate(P):
            q=ind[j]+(ind[j+1] if i in M_ else '');j+=2 if i in M_ else 1;z+=SM(None,bare(p),q).ratio()
        if best is None or z>best[0]:best=(z,M_)
    out=[];j=0
    for i,p in enumerate(P):
        if i in best[1]:
            c=len(p);n=len(ind[j+1])
            while n>0 and c>1:
                c-=1
                if p[c] not in 'ˈˌ.,!?…;:':n-=1
            if p[c-1] in 'ˈˌ':c-=1
            out+=[p[:c],p[c:]];j+=2
        else:out.append(p);j+=1
    return ' '.join(out)
def perform(t,mood='normal',words={},pause={},voice='af_heart',speed=1,styl=0,curve=None,mix=None,lang='en-us'):
    """Returns audio, sample rate, [(word, start, end)]"""
    md=dict(MOOD[mood]) if isinstance(mood,str) else dict(mood);V=K.get_voice_style(voice)
    ph=words_split(K.tokenizer.phonemize(t,lang),t,lang);ph=''.join(c for c in ph if K.tokenizer.tokenize(c));tk=K.tokenizer.tokenize(ph);assert len(tk)==len(ph)
    n=int(np.clip(md.get('sty') or len(tk)+styl,0,509))  # 'sty': same voice colour however long the text is
    sty=np.array(V[n],dtype=np.float32).reshape(1,256)
    if mix:sty[:,128:]=(1-mix[1])*sty[:,128:]+mix[1]*np.array(K.get_voice_style(mix[0])[n]).reshape(1,256)[:,128:]
    ids=np.array([[0,*tk,0]],dtype=np.int64);sp=np.array([speed*md.get('tempo',1)],np.float32)
    d,f,e=[q[0].astype(np.float64) for q in PLAN.run(None,{'tokens':ids,'style':sty,'speed':sp})]
    W=t.split();spans=[];s=0
    for i,c in enumerate(ph+' '):
        if c==' ':
            if i>s:spans.append((s+1,i+1))
            s=i+1
    assert len(spans)==len(W),(ph,W)
    nm=lambda w:w.lower().strip('.,!?…');D=d.copy();get=lambda M_,j,w:M_.get(f'{nm(w)}#{sum(nm(q)==nm(w) for q in W[:j])}',M_.get(nm(w)))
    ch=' '+ph+' '
    i=1  # silences inside a line: keep them short and snappy (about .2 s after a sentence, .1 s after a comma)
    while i<len(D)-1:
        if ch[i] in '.,!?…; ':
            j=i
            while j<len(D)-1 and ch[j] in '.,!?…; ':j+=1
            tot=D[i:j].sum();mx=(9 if any(c in '.!?…' for c in ch[i:j]) else 5 if ',' in ch[i:j] else 99)
            if tot>mx:D[i:j]=np.maximum(1,np.round(D[i:j]*mx/tot))
            i=j
        else:i+=1
    for j,(a,b) in enumerate(spans):
        q=get(words,j,W[j])
        if q and q[1]!=1:
            for i in range(a,b):
                if ch[i] in VOW:D[i]=max(1,round(d[i]*(1+(q[1]-1)*1.35)))
                elif ch[i] not in 'ˈˌ.,!?…;:':D[i]=max(1,round(d[i]*(1+(q[1]-1)*.45)))
        z=get(pause,j,W[j])
        if z:D[min(b,len(D)-1)]+=round(z*FPS)
    f=warp(f,d,D);e=warp(e,d,D);cs=np.concatenate([[0],np.cumsum(D)])*2;N=len(f);vo=f>70;med=np.median(f[vo]);u=np.where(vo,12*np.log2(np.maximum(f,1)/med),0)
    u=np.where(vo,np.where(u>0,u*md.get('rng',1),u*(1+(md.get('rng',1)-1)*.6)),0)+md.get('st',0);x=np.arange(N);up=np.zeros(N)
    for j,(a,b) in enumerate(spans):
        q=get(words,j,W[j])
        if not q:continue
        i0,i1=cs[a],cs[b];k=next((i for i in range(a,b) if ch[i]=='ˈ'),None);v=next((i for i in range(k or a,b) if ch[i] in VOW),a);c=(cs[v]+cs[v+1])/2;wd=max(7,(i1-i0)*.42)
        h=np.exp(-.5*((x-c)/np.where(x<c,wd*.75,wd))**2);up+=q[0]*h
        if len(q)>2:e+=np.where(e>0,q[2]*np.exp(-.5*((x-c)/wd)**2)*3,0)
    vi=np.where(vo)[0];w=np.clip((x-vi[0])/(vi[-1]-vi[0]),0,1);u=u+up+md.get('rise',0)*(w-.35)+md.get('end',0)*np.clip((w-.66)/.34,0,1)
    u-=1.1*w-.45  # a real voice drifts down as the breath runs out
    dr=np.interp(x,np.arange(0,N+40,26),np.random.default_rng(len(t)*7+N).normal(0,.28,len(np.arange(0,N+40,26))));u=u+dr  # and is never perfectly even
    wb=md.get('wob',0);u+=wb*np.sin(2*np.pi*6.5*x/80)*(.6+.4*np.sin(x*.05))
    f2=md.get('base',med)*2**(np.clip(u,-9,12)/12)  # 'base': every passage sits on the same home pitch
    if curve is not None:f2=np.interp(w,*curve)*(1+.018*np.sin(2*np.pi*6*x/80)*np.clip(w*3,0,1))
    ker=np.hanning(7);ker/=ker.sum();f2=np.convolve(np.pad(f2,3,'edge'),ker,'valid');f2=np.where(vo,f2,f)
    a=SAY.run(None,{'tokens':ids,'style':sty,'speed':sp,'dur_in':D[None].astype(np.float32),'f0_in':f2[None].astype(np.float32),'n_in':e[None].astype(np.float32)})[0].reshape(-1)
    return a.astype(np.float64),SR,[(W[j],cs[a]/80,cs[b]/80) for j,(a,b) in enumerate(spans)]
