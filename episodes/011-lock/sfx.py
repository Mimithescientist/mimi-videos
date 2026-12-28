"""Places the sound effects on the exact spoken words. Run after kit/voice.py, before kit/sound.py"""
import json,re
p='episodes/011-lock/';J=json.load(open(p+'work/t.json'));E=json.load(open(p+'ep.json'));C,S,WT=J['C'],J['S'],J['WT']
def w(i,q):return next(t for a,t in WT[i] if re.sub('[^a-z-]','',a.lower())==q)-C[i]
X=[['beat',0,-.1],['beat',0,.45],['whoosh',0,.6]]
for i in(0,.5,1):X.append(['tock',1,.35+i*.5,300])
d=w(2,'drop')-.1;X+=[['tock',2,d+.45+i*.2,210-i*20,.8] for i in range(3)]
k=w(3,'key');X+=[['tock',3,.1+i*.19,150,.35] for i in range(3)]+[['whoosh',3,k-.5],['tock',3,k+.4,330],['whoosh',3,k+.7]]
X+=[['crash',4,w(4,'breaks')+.1,.5],['tock',4,w(4,'breaks')+.1,90,.9]]
X+=[['tock',5,.05+i*.55,1150,.45] for i in range(4)]
h=w(6,'hits');X+=[['whoosh',6,-.05]]+[['tock',6,h+i*.24,430-i*20,.7-i*.12] for i in range(4)]
f=w(7,'files');X+=[['rustle',7,f-.05,9],['whoosh',7,w(7,'slips')-.15],['tock',7,w(7,'slips')+.65,260,.9],['ding',7,w(7,'slips')+.7]]
X+=[['tock',8,.3+i*.16,700+i*60,.35] for i in range(4)]
j=w(9,'jams');X+=[['tock',9,j,120,1],['buzz',9,j+.02],['buzz',9,j+.42],['boing',9,j]]
X+=[['tock',10,.5+i*.62,820,.22] for i in range(4)]+[['down',11,.15]]
X+=[['tock',12,i*.25,1400,.16] for i in range(int((C[13]+w(13,'later')-C[12])/.25))]+[['tock',13,w(13,'later'),240,.9],['ding',13,w(13,'later')+.05]]
X+=[['rumble',14,-.1,1.1],['tock',14,w(14,'one'),110,.7],['tock',16,w(16,'perfect')+.1,600,.8]]
X+=[['tock',17,.3+i*.2,900+i*25,.2] for i in range(int((C[18]-C[17]-.2)/.2))]+[['down',18,.7]]
X+=[['tock',19,w(19,'thirty'),180,.6]]
for c in(20,21,22):X+=[['tock',c,-.05,200,.6]]+[['tock',c,.75+i*.17,520+(c-20)*110+i*40,.5] for i in range(4)]
X+=[['tock',22,.2+i*.2,900+i*45,.45] for i in range(4)]+[['beat',22,1.0],['beat',22,1.5]]
X+=[['tock',23,-.16,170,1.1],['tock',23,-.1,340,.8],['tada',23,.1],['cork',24,w(24,'open')],['tock',24,w(24,'open')+.02,260,.8]]
X+=[['tock',25,.05+i*.52,1150,.4] for i in range(3)]+[['beat',25,.9],['whoosh',25,1.0]]
E['sfx']=X;E['mute']=[22,.95,8];json.dump(E,open(p+'ep.json','w'),indent=1)
