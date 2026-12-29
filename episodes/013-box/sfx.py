"""Sound effects on the exact spoken words. Run after kit/narrate.py, before kit/sound.py"""
import json,re
p='episodes/013-box/';J=json.load(open(p+'work/t.json'));E=json.load(open(p+'ep.json'));C,S,WT=J['C'],J['S'],J['WT']
def w(i,q):return next(t for a,t in WT[i] if re.sub('[^a-z-]','',a.lower())==q)-C[i]
def drips(c,a,b,n):return [['plop' if i%3==0 else 'tock',c,a+(b-a)*i/n]+([] if i%3==0 else [1100+i%4*170,.13]) for i in range(n)]
name=lambda c:[['tock',c,.03,760,.35]]
X=[['rain',0,-.25,S[1]+.2,.075],['thunder',0,-.2,2.6,.16],['thunder',0,1.95,3.0,.13]]+[['crunch',0,.15+i*.45] for i in range(7)]
X+=[['rain',2,-.2,S[5]-S[1],.016],['tock',2,.1,95,1],['crunch',2,w(2,'under')-.05,3],['rumble',2,w(2,'under')-.1,w(2,'under')+.5],['tock',2,w(2,'pipe')+.35,150,.9]]+name(3)+[['squish',4,w(4,'clogging')-.25],['tock',4,w(4,'clogging'),80,.9]]
a=w(5,'pull')+.25;X+=[['tock',5,.42,210,.9],['tock',5,a-.05,1300,.35],['tock',5,a+.03,1000,.35],['water',5,a+.05,1.9,.085],['plop',5,a+1.5]]+name(6)+[['thunder',7,w(7,'something')-.3,3.2,.10],['beat',7,w(7,'something')],['beat',7,w(7,'something')+.9],['beat',7,w(7,'something')+1.8]]
X+=[['tock',8,w(8,'bend')+.1,300,.9],['tock',8,w(8,'bend')+.2,420,.5],['water',8,w(8,'stuck')-.1,.7,.05],['plop',8,w(8,'stuck')+.3],['tock',8,w(8,'nothing'),110,.8]]+name(9)+[['tock',10,.35+i*.12,760+i*16,.13] for i in range(int((w(10,'hundred')+.2-.35)/.12))]+[['tock',10,w(10,'hundred')+.35,240,.7]]
r=w(11,'raining');X+=[['water',11,r-.75,C[12]-C[11]-r+.75,.05]]+drips(11,r-.6,r+1.2,9)+[['plop',12,w(12,'ball')],['water',12,w(12,'rises'),w(12,'shuts')-w(12,'rises')+.2,.04],['tock',12,w(12,'shuts')+.2,330,.9]]+name(13)
f=w(14,'floor');X+=[['water',14,.1,f+.6,.05],['rumble',14,f-.5,f+.6],['squish',14,f-.2],['squish',14,f+.25],['whoosh',15,.15],['tock',15,w(15,'river'),180,.8],['water',15,w(15,'river'),1.4,.05]]+[['tock',15,w(15,'everybody')+i*.12,170+i*30,.5] for i in range(5)]
X+=[['rustle',16,w(16,'curtains')-.2,8]]+drips(16,w(16,'curtains')+.4,w(16,'curtains')+1.6,6)
X+=[['rumble',17,.3,w(17,'giant')+.9],['tock',17,w(17,'giant')+.9,80,1],['water',17,w(17,'giant')+.8,S[7]-C[17]-w(17,'giant')-.8,.055]]+name(18)
o=w(20,'box')+.25;X+=[['whoosh',19,w(19,'down')-.4],['tock',19,w(19,'down')+.3,190,.9],['tock',19,w(19,'handle'),640,.5],['whoosh',19,w(19,'hide')],['tock',19,w(19,'hide')+.65,220,.8],['skitter',20,w(20,'take'),o-w(20,'take')-.05],['whoosh',20,o-.1],['tock',20,o,120,1],['ding',20,o+.06],['tada',20,o+.12]]
X+=[['plop',22,w(22,'puddle')],['ding',22,w(22,'bend')],['water',22,w(22,'still')-.1,1.6,.03],['whoosh',22,S[9]-C[22]-.75],['rain',22,S[9]-C[22]-.8,.8,.05]]
E['sfx']=X;E['music']=.15;json.dump(E,open(p+'ep.json','w'),indent=1)
