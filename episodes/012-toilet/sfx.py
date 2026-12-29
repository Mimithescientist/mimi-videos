"""Sound effects on the exact spoken words. Run after kit/narrate.py, before kit/sound.py"""
import json,re
p='episodes/012-toilet/';J=json.load(open(p+'work/t.json'));E=json.load(open(p+'ep.json'));C,S,WT=J['C'],J['S'],J['WT']
def w(i,q):return next(t for a,t in WT[i] if re.sub('[^a-z-]','',a.lower())==q)-C[i]
def drips(c,a,b,n):return [['plop' if i%2 else 'tock',c,a+(b-a)*i/n]+([] if i%2 else [900+i%3*160,.22]) for i in range(n)]
name=lambda c:[['ding',c,.05]]
X=[['plop',0,.05],['whoosh',1,1.2],['rustle',2,-.1,5],['plop',2,w(2,'hole')]]+drips(3,0,1.2,6)
X+=[['whoosh',4,-.1],['tock',4,.05,170,.8],['whoosh',4,w(4,'pipe')-.1],['tock',4,w(4,'pipe')+.35,130,.8]]+name(5)+[['squish',6,w(6,'clogs')-.3],['tock',6,w(6,'clogs'),90,.9]]
a=w(7,'pull')+.25;X+=[['whoosh',7,.05],['tock',7,.5,260,.8],['tock',7,a-.05,1200,.4],['tock',7,a+.03,1000,.4],['rustle',7,a+.1,12],['down',7,a+.5],['plop',7,a+1.2]]+name(8)+[['boing',9,w(9,'smell')]]
X+=[['tock',10,w(10,'bend')+.1,330,.9],['tock',10,w(10,'bend')+.2,420,.6],['plop',10,w(10,'stuck')],['squish',10,w(10,'smell')]]+name(11)+[['tock',12,.35+i*.15,700+i*28,.2] for i in range(22)]+[['ding',12,w(12,'hundred')+.3]]
r=w(13,'raining');X+=[['rustle',13,r-.7,14]]+drips(13,r-.6,r+1.2,8)+[['cork',14,w(14,'ball')],['up',14,w(14,'rises')],['tock',14,w(14,'shuts')+.2,300,.9]]+name(15)
f=w(16,'floor');X+=[['plop',16,.5+i*.55] for i in range(5)]+[['rumble',16,f-.5,1.0],['squish',16,f-.2],['squish',16,f+.2],['whoosh',17,.15],['tock',17,w(17,'river'),200,.8],['plop',17,w(17,'river')+.1]]+[['tock',17,w(17,'everybody')+i*.12,180+i*40,.6] for i in range(5)]
X+=[['boing',18,.6],['rustle',18,w(18,'curtains')-.1,6]]+[['plop',18,w(18,'curtains')+.3+i*.25] for i in range(4)]
X+=[['rumble',19,.3,w(19,'giant')+.9],['tock',19,w(19,'giant')+.9,90,1],['rustle',19,w(19,'carries'),14]]+name(20)
X+=[['whoosh',21,w(21,'down')-.5],['tock',21,w(21,'down')+.05,280,.9],['tock',21,w(21,'handle'),620,.7],['rustle',21,w(21,'handle')+.15,10],['down',21,w(21,'handle')+.6],['whoosh',21,w(21,'tuck')],['tock',21,w(21,'tuck')+.2,420,.8],['tada',22,.1]]
X+=[['plop',23,.3],['ding',23,w(23,'bend')],['squish',24,w(24,'smell')],['whoosh',24,w(24,'smell')+.35]]
E['sfx']=X;json.dump(E,open(p+'ep.json','w'),indent=1)
