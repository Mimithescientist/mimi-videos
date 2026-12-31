"""People, third version: animated-film characters with big expressive faces. Everything is posed by where hands and feet should be (the joints solve themselves).
from doll import *;  doll(KIND, loc, yaw, handR=(x,y,z), handL=..., pelvis=(x,y,z), lean=.., head=(roll,pitch,yaw), eyes=.., smile=.., ...)   front is +x, left is +y, units: a grown man is about 2.2 tall"""
import b3
from mathutils.bvhtree import BVHTree
from b3 import *
from figure import cr,tb,el,melt,baked,hand,_C
from mathutils import Euler
SK1,SK2,SK3=(.47,.255,.150),(.40,.205,.115),(.52,.30,.185);BLK=(.012,.009,.008)
KIND={
 'dara':  dict(leg=.56,tor=.47,hr=.300,sh=.150,w=.88,skin=SK1,hair=BLK,style='boy',top=(.80,.74,.60),low=(.09,.13,.24),short=True),
 'dara2': dict(leg=.72,tor=.54,hr=.285,sh=.160,w=.74,skin=SK2,hair=BLK,style='boy',top=(.020,.020,.024),low=(.020,.020,.024),thin=1),
 'papa':  dict(leg=.95,tor=.72,hr=.285,sh=.225,w=1.0,skin=SK2,hair=BLK,style='man',top=(.74,.70,.62),low=(.10,.075,.055),adult=1),
 'old':   dict(leg=.88,tor=.68,hr=.285,sh=.205,w=.98,skin=SK2,hair=(.62,.61,.60),style='old',top=(.60,.66,.70),low=(.11,.10,.10),adult=1,old=1),
 'girl':  dict(leg=.52,tor=.44,hr=.292,sh=.138,w=.76,skin=SK1,hair=BLK,style='bob',top=(.022,.021,.026),low=(.022,.021,.026),thin=1,fem=1),
 'kid':   dict(leg=.50,tor=.44,hr=.300,sh=.140,w=.86,skin=SK3,hair=BLK,style='tails',top=(.80,.22,.20),low=(.13,.19,.36),fem=1),
 'soldier':dict(leg=.95,tor=.72,hr=.270,sh=.225,w=.98,skin=SK2,hair=BLK,style='cap',top=(.016,.016,.018),low=(.016,.016,.018),adult=1,krama=1),
 'camp':  dict(leg=.58,tor=.46,hr=.285,sh=.145,w=.76,skin=SK2,hair=BLK,style='boy',top=(.020,.020,.024),low=(.020,.020,.024),thin=1)}
def cloth(n,c,s=70,b=.22):return plain('cl'+n,c,r=.92,nb=b,ns=s,var=.14)
def _krama():
    m,t,b=nodes('krama');tc=N(t,'TexCoord');b.inputs['Roughness'].default_value=.95
    sp=N(t,'SeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0]);o=[]
    for a in 'XYZ':
        mu=N(t,'Math',operation='MULTIPLY');mu.inputs[1].default_value=150;t.links.new(sp.outputs[a],mu.inputs[0]);si=N(t,'Math',operation='SINE');t.links.new(mu.outputs[0],si.inputs[0]);o.append(si.outputs[0])
    g=[]
    for q in o[1:]:c=N(t,'Math',operation='GREATER_THAN');c.inputs[1].default_value=0;t.links.new(q,c.inputs[0]);g.append(c.outputs[0])
    p=N(t,'Math',operation='ADD');[t.links.new(q,p.inputs[i]) for i,q in enumerate(g)];h_=N(t,'Math',operation='MULTIPLY');h_.inputs[1].default_value=.5;t.links.new(p.outputs[0],h_.inputs[0]);r=ramp(t,h_.outputs[0],[(.10,(.42,.022,.022)),(.5,(.60,.20,.17)),(.9,(.80,.74,.68))]);t.links.new(r.outputs[0],b.inputs['Base Color']);return m
def krama():
    if 'krama' not in _C:_C['krama']=_krama()
    return _C['krama']
def ik(a,b,l1,l2,pole):   # shoulder->hand or hip->foot: where the elbow or knee goes
    a,b=Vector(a),Vector(b);d=b-a;L=min(d.length,(l1+l2)*.998);u=d.normalized() if d.length>1e-5 else Vector((0,0,-1));b=a+u*L;x=(l1*l1-l2*l2+L*L)/(2*L+1e-6);h=math.sqrt(max(0,l1*l1-x*x));p=Vector(pole);p=(p-u*p.dot(u));p=p.normalized() if p.length>1e-4 else u.orthogonal().normalized();return a+u*x+p*h,b
# ------------------------------------------------------------ head: unit size, front +x, center of the skull at the origin
def _skull(K,k):
    G=([],[]);old,ad,th=k.get('old'),k.get('adult'),k.get('thin')
    el(G,(-.04,0,.14),(.93,.90,.92));el(G,(.12,0,-.22),(.76,.74 if not ad else .72,.70));el(G,(.26,0,-.55 if ad else -.50),(.50,.46 if ad else .44,.34))
    c=(.27,.25,.27) if not th else (.27,.24,.25)
    for s in(-1,1):
        el(G,(.455,s*.385,-.32),(.305,.285,.29) if not (ad or th) else c);el(G,(-.10,s*.90,-.10),(.17,.09,.25),(0,0,s*.35));el(G,(-.06,s*.96,-.10),(.10,.05,.17),(0,0,s*.35));el(G,(.72,s*.33,.27),(.18,.26,.11))
    n=(.105,.125,.085) if not ad else (.13,.15,.10);tb(G,[(.80,0,.08),(.90,0,-.06),(.945 if not ad else .975,0,-.185)],[.07,.075,.09],4,12);el(G,(.90 if not ad else .92,0,-.20),n);[el(G,(.86 if not ad else .875,s*.10,-.215),(.075,.07,.055)) for s in(-1,1)]
    return melt(G,K,.032,5,.5)
def _lock(G,q,az,th0,l,r,R=1.03,drop=0,tw=0,fl=.55):
    P_=[]
    for i in range(5):u=i/4;th=th0+u*l;a=az+tw*u;P_.append((-.05+math.cos(a)*math.sin(th)*.95*R,math.sin(a)*math.sin(th)*.93*R,.12+math.cos(th)*.97*R-drop*u*u))
    tb(G,P_,[r*.6,r,r,r*.85,r*.25],4,8,fl)
def _hair(M,st,old=0):
    q=random.Random(5);G=([],[]);C0=.42
    el(G,(-.10,0,.24),(.93,.93,.90));el(G,(-.30,0,-.05),(.72,.86,.72))
    if st in('boy','cap','man'):
        for i in range(46):
            a=-pi+2*pi*i/46+q.uniform(-.05,.05);f=abs(a)<1.0;s_=abs(a)
            _lock(G,q,a+(.22 if f else 0),.10+q.uniform(0,.1),(1.05 if st=='boy' else .84)+q.uniform(-.10,.10) if f else 1.55 if s_<1.7 else 1.98+q.uniform(-.05,.05),.115 if st=='boy' else .10,1.05,0,.35 if st=='boy' and f else .1)
        for i in range(12):a=q.uniform(-pi,pi);_lock(G,q,a,.0,.62+q.uniform(-.1,.2),.11,1.10,0,.4)
        if st=='man':
            for i in range(10):y=-.46+i*.10;tb(G,[(.02,y-.06,1.04-.25*y*y),(.40,y,1.00-.25*y*y),(.66,y+.12,.84-.2*y*y),(.76,y+.24,.66)],[.08,.10,.09,.02],4,8,.7)
    elif st=='old':
        for i in range(40):
            a=-pi+2*pi*i/40
            if abs(a)<.9:continue
            _lock(G,q,a,.35,1.25 if abs(a)<1.7 else 1.62,.085,1.02)
        for i in range(8):y=-.40+i*.11;tb(G,[(-.10,y-.05,1.03-.3*y*y),(.25,y,1.02-.3*y*y),(.48,y+.06,.92-.25*y*y),(.60,y+.12,.80-.2*y*y)],[.07,.08,.07,.02],4,8,.7)
    else:
        for i in range(54):
            a=-pi+2*pi*i/54
            if abs(a)<.74:_lock(G,q,a,.05,.98+q.uniform(-.03,.03),.105,1.06,0,0)   # straight fringe
            elif st=='bob':
                c,s=math.cos(a),math.sin(a);e=-.52+q.uniform(-.03,.03);tb(G,[(-.05+c*.55,s*.55,.98),(-.06+c*.97,s*.98,.42),(-.06+c*1.0,s*1.03,-.10),(-.05+c*.93,s*.97,e)],[.10,.13,.125,.06],6,8,.7)
            else:_lock(G,q,a,.05,1.62 if abs(a)<1.7 else 2.0,.11,1.04)
        if st=='tails':
            for s in(-1,1):
                el(G,(-.18,s*.98,.02),(.13,.10,.13))
                for j in range(9):a=2*pi*j/9;tb(G,[(-.18,s*.98,.02),(-.20+.10*math.cos(a),s*(1.14+.04*math.sin(a)),-.14),(-.22+.13*math.cos(a),s*(1.17+.05*math.sin(a)),-.42),(-.20+.03*math.cos(a),s*1.10,-.72)],[.05,.075,.075,.02],5,8)
    return melt(G,M,.034,2,.35)
def _mesh(G,m,par,loc=(0,0,0)):
    me=D.meshes.new('q');me.from_pydata([tuple(v) for v in G[0]],[],G[1]);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(G[1]));o=link(D.objects.new('q',me));o.parent=par;o.location=loc;return o
def _lid(r,a0,a1,m,par,E,rx,tilt=0,n=22,mm=9):   # a piece of eyelid: a band of a sphere between two angles, turning on the eye's own axis
    V,F=[],[]
    for i in range(mm+1):
        t=a0+(a1-a0)*i/mm
        for j in range(n+1):p=-pi/2+pi*j/n;V.append((math.cos(p)*math.cos(t)*r[0],math.sin(p)*r[1],math.cos(p)*math.sin(t)*r[2]+tilt*math.sin(p)*math.cos(t)*.0))
    for i in range(mm):
        for j in range(n):a=i*(n+1)+j;F.append((a,a+1,a+n+2,a+n+1))
    o=_mesh((V,F),m,par,E);o.rotation_euler=(rx,0,0);return o
def head(k,par,at,rot,open_=1,smile=0,mouth=0,blink=0,gaze=(0,0),brow=0,sad=0,mad=0,wet=0,cheek=0,style=None):
    """open_: how wide the eyes are (1 normal, 1.3 scared); brow: up/down; sad: inner brows up; mad: inner brows down; wet: tears"""
    R_=empty(at,rot,par);r=k['hr'];R_.scale=(r,r,r);K=plain('sk%d'%int(k['skin'][0]*100),k['skin'],r=.50,sss=.10,var=.05,nb=.03,ns=40);H_=plain('hr%d'%int(k['hair'][0]*100),k['hair'],r=.45,nb=.25,ns=26,var=.35,coat=.15);old,ad=k.get('old'),k.get('adult')
    def h(o):o.parent=R_;return o
    so_=h(baked(('sk',k['style'],k['skin'],bool(old),bool(ad),bool(k.get('thin'))),lambda:_skull(K,k)));bk=('bvh',k['style'],k['skin'],bool(old),bool(ad),bool(k.get('thin')))
    if bk not in _C:me=so_.data;_C[bk]=BVHTree.FromPolygons([tuple(v.co) for v in me.vertices],[tuple(q.vertices) for q in me.polygons])
    def sf(y,z,out=0):   # the point on the face at this height and side
        q=_C[bk].ray_cast(Vector((2,y,z)),Vector((-1,0,0)));return Vector((q[0].x+out,y,z)) if q[0] else Vector((.5,y,z))
    st=style or k['style'];h(baked(('ha',st,k['hair']),lambda:_hair(H_,st)))
    ew=plain('ew3',(.90,.88,.84),r=.18,coat=.8,var=.02);ir=plain('ir3',(.085,.036,.014),r=.2,coat=1,var=.4);pu=plain('pu3',(.003,.003,.003),r=.1,coat=1);ln=plain('ln3',(.018,.010,.008),r=.6);hl=glow('hl3',(1,.98,.94),3.2);es=.245 if not ad else .205;ey=.355 if not ad else .345
    B=b3.ball
    gz=(max(-1,min(1,gaze[0])),max(-1,min(1,gaze[1])))
    for s in(-1,1):
        E=Vector((.640 if not ad else .655,s*ey,.055));rr=(es*.96,es*1.02,es*1.04);h(B(E,rr,ew));n=Vector((1,s*.13+gz[0]*.42,gz[1]*.40-.02)).normalized();a=(0,-math.asin(n.z),math.atan2(n.y,n.x));q=Vector((n.x*rr[0],n.y*rr[1],n.z*rr[2]));ii=.60 if not ad else .56
        if open_*(1-blink)>.30:
         h(B(E+q*.90,(es*.16,es*ii,es*ii*1.04),ir,a));h(B(E+q*.985,(es*.10,es*ii*.56,es*ii*.58),pu,a));up=Vector((.07,-.20*es-.0,.26*es));h(B(E+q*1.075+Vector((0,-.17*es,.22*es)),(es*.05,es*.135,es*.15),hl));h(B(E+q*1.08+Vector((0,.17*es,-.18*es)),(es*.04,es*.065,es*.07),hl))
        w=max(0,min(1.35,open_*(1-blink)));top=(pi/2)-(pi/2-(-.18))*(1-w*.60) if w<1.35 else 1;top=lerp_(-.30,.98,min(1,w/1.3));bot=lerp_(-.32,-.80 if smile<.4 else -.62,min(1,w/1.0));L=(rr[0]*1.10,rr[1]*1.10,rr[2]*1.10);tl=s*(-.10+.22*sad-.20*mad)
        _lid(L,top,pi*.98,K,R_,E,tl);_lid(L,-pi*.98,bot,K,R_,E,0)
        # lash line follows the upper lid
        P_=[]
        for j in range(9):
            p=-1.32+2.64*j/8;P_.append(Euler((tl,0,0)).to_matrix()@Vector((math.cos(p)*math.cos(top)*L[0]*1.02,math.sin(p)*L[1]*1.02,math.cos(p)*math.sin(top)*L[2]*1.02)))
        G=([],[]);th=.024 if not k.get('fem') else .030;tb(G,P_,[th*.4]+[th]*7+[th*.4],3,8);
        if k.get('fem'):e=P_[-1 if s>0 else 0];tb(G,[e,e+Vector((-.03,s*.07,.05))],[th*.8,th*.2],3,6)
        _mesh(G,ln,R_,E)
        y=lambda u:s*(ey-.20+.44*u);z0=.395+.07*brow+(.06*max(0,open_-1)*2);f=lambda u:math.sqrt(max(.05,1-(y(u)/1.0)**2));P_=[sf(y(u),z0+.055*math.sin(pi*min(1,u*1.05))+(sad*.13-mad*.11)*(1-u*1.35),.012) for u in(0,.3,.65,1)];G=([],[]);bt=(.034,.046,.040,.014) if not k.get('fem') else(.020,.030,.026,.010)
        if ad:bt=tuple(q*1.15 for q in bt)
        tb(G,P_,bt,5,8,.8);_mesh(G,H_,R_)
        if wet:
            h(B(E+Vector((es*.80,-s*.02,-es*.72)),(.035,es*.55*min(1,wet),.016*min(1,wet)),plain('tr3',(.52,.50,.50),r=.03,coat=1,var=.02)))
            if wet>1:
                d=min(1,wet-1);h(B(tuple(sf(E.y+s*(.03+.04*d),E.z-es*.95-.50*d,.0)),(.020,.030,.046),plain('tr3',(.52,.50,.50),r=.03,coat=1,var=.02)))
    if cheek:
        for s in(-1,1):q=sf(s*.47,-.27);h(B(tuple(q+Vector((-.012,0,0))),(.024,.13,.085),plain('ck%d'%int(k['skin'][0]*100),(k['skin'][0]*1.06,k['skin'][1]*.88,k['skin'][2]*.88),r=.55),(0,0,s*.75)))
    # mouth
    lip=plain('li%d'%int(k['skin'][0]*100),tuple(a*b for a,b in zip(k['skin'],(.62,.42,.42))),r=.45);mz=-.475 if not ad else -.49;mx=.735 if not ad else .752;wd=.175+.13*max(0,smile)-.05*mouth*(1-max(0,smile));op=.03+.14*mouth
    if mouth>.06:
        mx=sf(0,mz-.02).x+.012;h(B((mx-.050,0,mz-.02-.03*mouth+.02*max(0,smile)),(.066,wd*.93,op),plain('mo3',(.060,.010,.010),r=.6)))
        if smile>.25:h(B((mx-.022,0,mz-.01+op*.30),(.052,wd*.66,.030),ew))
        elif mouth>.35:h(B((mx-.030,0,mz-.03-op*.60),(.052,wd*.55,.030),plain('tg3',(.42,.10,.09),r=.5)))
    for g in((1,-1) if mouth>.06 else (0,)):
        P_=[]
        for i in range(9):u=-1+i/4;P_.append(sf(u*wd,mz-.02-.03*(mouth if g else 0)+g*op*math.sqrt(max(0,1-u*u))+(.125*smile-.075*sad)*u*u-(.028*smile if not g else 0),.004))
        G=([],[]);t_=.021 if not g else .015;tb(G,P_,[t_*.35]+[t_]*7+[t_*.35],3,8);_mesh(G,lip,R_)
    if old:
        wr=plain('wr3',tuple(q*.62 for q in k['skin']),r=.6)
        for z,w in((.60,.30),(.70,.26)):
            G=([],[]);tb(G,[sf(u*.62*w/.30*.6,z-.10+.02*math.cos(u*3),.001) for u in(-1,-.5,0,.5,1)],[.004,.010,.011,.010,.004],4,6);_mesh(G,wr,R_)
        for s in(-1,1):
            for dz,ln_ in((.05,.12),(-.02,.13),(-.09,.11)):G=([],[]);tb(G,[sf(s*.60,.05+dz*.5,.001),sf(s*(.60+ln_*.85),.06+dz*1.7,.001)],[.009,.003],3,6);_mesh(G,wr,R_)
            G=([],[]);tb(G,[sf(s*.17,-.25,.001),sf(s*.29,-.36,.001),sf(s*.33,-.47,.001)],[.004,.012,.004],4,6);_mesh(G,wr,R_)
    if k['style']=='man':
        G=([],[]);[tb(G,[sf(s*.02,-.350,.0),sf(s*.12,-.365,.0),sf(s*.21,-.40,.0)],[.016,.021,.006],4,8,.6) for s in(-1,1)];_mesh(G,H_,R_)
    if st=='cap':
        C_=cloth('cap',(.020,.021,.022));h(b3.cyl((-.04,0,.62),(-.06,0,1.12),1.0,C_,None,.93));h(b3.ball((-.06,0,1.10),(.93,.93,.16),C_));G=([],[]);el(G,(.86,0,.62),(.46,.62,.035),(0,.16,0));_mesh(G,C_,R_)
    return R_
lerp_=lambda a,b,k:a+(b-a)*k
def flute(par,a,b,r=.020,glow_=0):
    """bamboo flute from the mouth end a to the far end b"""
    a,b=Vector(a),Vector(b);d=b-a;m=plain('bam',(.62,.40,.16),r=.38,coat=.35,var=.25,nb=.06,ns=30);o=[b3.cyl(a,b,r,m,par)];dk=plain('hole',(.03,.018,.01),r=.8);n=d.normalized();u=n.cross(Vector((0,1,0)));u=u.normalized() if u.length>.1 else n.orthogonal()
    for f in(.02,.33,.98):o.append(b3.cyl(a+d*(f-.012),a+d*(f+.012),r*1.16,plain('bnd',(.30,.14,.05),r=.5),par))
    for i in range(6):p=a+d*(.45+i*.075);o.append(b3.ball(p+u*r*.86,(r*.34,)*3,dk));o[-1].parent=par
    return o
def doll(kind,loc=(0,0,0),yaw=0,par=None,pelvis=None,lean=0,side=0,twist=0,handR=None,handL=None,footR=None,footL=None,gripR=.35,gripL=.35,palmR=None,palmL=None,elbR=(-.35,-.5,-.8),elbL=(-.35,.5,-.8),knR=(1,-.15,.2),knL=(1,.15,.2),head_=(0,0,0),bare=True,vox=.0155,krama_=None,over=None,headonly=False,scale=1,breath=0,hide_head=False,**f):
    k=dict(KIND[kind],**(over or {}));R_=empty(loc,(0,0,yaw),par);R_.scale=(scale,)*3;T,Lg,sh,w=k['tor'],k['leg'],k['sh'],k['w'];ad=k.get('adult');K=plain('sk%d'%int(k['skin'][0]*100),k['skin'],r=.50,sss=.10,var=.05,nb=.03,ns=40)
    nm=lambda c:'%02d%02d%02d'%tuple(int(q*99) for q in c);A_,B_=cloth(nm(k['top']),k['top']),cloth(nm(k['low'])+'b',k['low']);ank=.075 if not ad else .09;p=Vector(pelvis or (0,0,Lg+ank));Ms=Matrix.Rotation(lean,3,'Y')@Matrix.Rotation(side,3,'X')@Matrix.Rotation(twist,3,'Z')
    def j(o):o.parent=R_;return o
    U=lambda x,y,z:p+Ms@Vector((x,y,z));br=1+.02*breath
    G=([],[]);W=sh*w;ls=.10 if not ad else .07;fem=k.get('fem');n_=36
    pr=[(-ls,.80,.97),(.10,.74,.90),(.34,.70*br,.86),(.58,.76*br,.96),(.76,.72*br,1.0),(.88,.58,.86),(.955,.42,.58),(1.0,.36,.44)];b0=len(G[0])
    for z,rx,ry in pr:
        for i in range(n_):a=2*pi*i/n_;G[0].append(U(math.cos(a)*W*rx*1.02+W*.05*(1 if math.cos(a)>0 else 0)*(1 if .3<z<.8 else 0),math.sin(a)*W*ry*1.04,z*T))
    for q in range(len(pr)-1):G[1].extend((b0+q*n_+i,b0+q*n_+(i+1)%n_,b0+(q+1)*n_+(i+1)%n_,b0+(q+1)*n_+i) for i in range(n_))
    G[1].append(tuple(range(b0,b0+n_))[::-1]);G[1].append(tuple(range(b0+(len(pr)-1)*n_,b0+len(pr)*n_)))
    tb(G,[U(0,-sh*.84,T*.885),U(0,-sh*.4,T*.925),U(0,sh*.4,T*.925),U(0,sh*.84,T*.885)],[W*.38,W*.42,W*.42,W*.38],5,14)
    if kind!='kid':   # collar flaps and buttons
        C2=cloth(nm(k['top'])+'c',tuple(q*.86 for q in k['top']));g=([],[])
        for s in(-1,1):tb(g,[U(W*.05,s*W*.46,T*1.01),U(W*.40,s*W*.36,T*.985),U(W*.62,s*W*.12,T*.915),U(W*.68,s*W*.20,T*.86)],[W*.10,W*.13,W*.12,W*.03],5,10,.45)
        j(melt(g,C2,.010,2));bn=plain('btn',(.30,.24,.18) if k['top'][0]>.1 else (.05,.05,.055),r=.35)
        for z in(.74,.54,.34,.14):xx=[q for q in pr if q[0]<=z][-1];j(b3.ball(tuple(U(W*(.80 if z>.5 else .765)+W*.045,0,z*T)),(W*.035,W*.05,W*.05),bn))
    al=(.30,.29) if not ad else (.43,.40)
    if kind=='dara2':al=(.36,.34)
    ar=(.40,.30,.24) if not ad else (.36,.28,.22);Hn=[]
    for s,hd,el_,gp,pm in((-1,handR,elbR,gripR,palmR),(1,handL,elbL,gripL,palmL)):
        a=U(0,s*sh*.98,T*.90);hd=Vector(hd) if hd else a+Vector((.05,s*.05,-(al[0]+al[1])*.97));ek,hd=ik(a,hd,al[0],al[1],el_);d=(hd-ek).normalized();cut=ek.lerp(hd,.30) if k.get('short') or kind in('kid','old') else hd-d*.02
        if k.get('short') or kind in('kid','old'):
            tb(G,[a,a.lerp(ek,.55),ek,cut],[W*ar[0],W*ar[1]*1.12,W*ar[1]*1.05,W*ar[1]*1.05],5,12);g2=([],[]);th=W*.17*(1 if not k.get('thin') else .8);tb(g2,[ek.lerp(hd,.05),ek.lerp(hd,.5),hd],[th*1.25,th*1.1,th*.86],5,12);j(melt(g2,K,.013,3))
        else:tb(G,[a,a.lerp(ek,.55),ek,ek.lerp(hd,.5),cut],[W*ar[0],W*ar[1],W*ar[1]*.92,W*ar[2]*1.05,W*ar[2]],5,12)
        Hn.append((s,ek,hd,d,gp,pm))
    j(melt(G,A_,vox,6))
    # collar and neck
    nk=U(.0,0,T*1.0);hc=U(.02 if not ad else .03,0,T*1.0+k['hr']*.90+(.035 if not ad else .075));g=([],[]);tb(g,[U(0,0,T*.90),nk,hc-(hc-nk)*.25],[k['hr']*.36 if not ad else k['hr']*.42]*3,4,14);j(melt(g,K,.016,3));pass
    for s,ek,hd,d,gp,pm in Hn:
        hs=(.72 if not ad else .92)*(1 if not k.get('thin') else .94);gp=round(gp*4)/4;o=j(baked(('hd3',k['skin'],gp),lambda:hand(K,gp)));inn=Vector(pm) if pm else Vector((0,-s,0));inn=inn-d*inn.dot(d);inn=inn.normalized() if inn.length>.05 else d.orthogonal().normalized();th=d.cross(inn)*1.0;M=Matrix((d,-inn,-th if s>0 else th)).transposed()
        if M.determinant()<0:o.scale=(hs,hs,-hs);M=Matrix((d,-inn,th if s>0 else -th)).transposed()
        else:o.scale=(hs,hs,hs)
        if M.determinant()<0:M=Matrix((d,-inn,d.cross(-inn))).transposed()
        o.rotation_mode='QUATERNION';o.rotation_quaternion=M.to_quaternion();o.location=hd+d*.018
    # legs
    G=([],[]);el(G,U(0,0,-.02*T),(W*.74,W*.84,T*.20));l1=l2=Lg*.5+.004
    for s,ft,kn in((-1,footR,knR),(1,footL,knL)):
        a=p+Ms@Vector((0,s*sh*.46,-.02));ft=Vector(ft) if ft else Vector((p.x*0,s*sh*.55,ank));ke,ft=ik(a,ft,l1,l2,kn);d=(ft-ke).normalized();sho=k.get('short') or kind=='kid';hem=ke.lerp(ft,.10 if sho else .84);r1,r2,r3=W*.46,W*.38,W*.33
        tb(G,[a,a.lerp(ke,.5),ke,hem],[r1,r1*.92,r2,r2 if sho else r3],6,12);g2=([],[]);th=W*.21*(1 if not k.get('thin') else .78);tb(g2,[ke.lerp(ft,.0),ke.lerp(ft,.45),ft],[th*1.1,th*1.12,th*.78],5,12)
        fw=Vector((-d.z,0,d.x));fw=fw if fw.x>0 else -fw;fw=(fw+Vector((0,s*.12,0))).normalized();flat=Vector((0,0,-1)) if ft.z<ank*1.35 else d
        if flat.z==-1:fw=Vector((1,s*.14,0)).normalized()
        fs=.80 if not ad else 1.0;b=ft+flat*ank*.55;tb(g2,[b-fw*.055*fs,b+fw*.05*fs,b+fw*.135*fs+flat*.008,b+fw*.175*fs+flat*.012],[.046*fs,.050*fs,.046*fs,.028*fs],5,12,.9);j(melt(g2,K if bare else plain('sho',(.05,.03,.02),r=.6),.0135,3))
    j(melt(G,B_,vox,6))
    if k.get('krama') or krama_:
        q=U(0,0,T*1.0);r=k['hr'];g=([],[])
        for i in range(2):
            pts=[q+Ms@Vector((math.cos(a)*r*(.52-.05*i)+.01,math.sin(a)*r*(.54-.05*i),r*(.06+.17*i)+.02*math.sin(a*2+i))) for a in [2*pi*n/12 for n in range(13)]];tb(g,pts,[r*.155]*13,3,10,.8)
        tb(g,[U(r*.46,.05,T*.98),U(W*.98,.07,T*.80),U(W*1.0,.08,T*.55)],[r*.13,r*.17,r*.15],5,12,.45);j(melt(g,krama(),.013,3))
    if not hide_head:head(k,R_,hc,Euler((head_[0],head_[1]+lean*.55,head_[2])),**f)
    R_['hc']=tuple(hc);return R_
