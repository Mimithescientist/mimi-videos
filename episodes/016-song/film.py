"""016 The song his father taught him. python3 film.py SHOT OUTDIR [--still u,u..] [w h spp]  (u = seconds inside the shot). 15 fps, resumable. python3 film.py list"""
import sys,os,math,time
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../../kit')
FPS=15
SHOTS=[('hide',3.4),('door',3.2),('play',5.0),('catch',4.0),('miss',5.2),('again',5.0),('street',5.4),('leave',4.2),('road',5.4),('hands',4.2),('lost',5.4),('alone',4.2),('camp',5.6),('fire',6.6),('stick',5.2),('girl',9.6),('years',11.4),('free',5.0),('home',5.4),('ruin',5.4),('wait',8.0),('mat',5.0),('today',5.4),('kid',5.6),('teach',5.4),('song',12.0),('sky',15.0)]
T0={};_t=0
for n,d in SHOTS:T0[n]=(_t,d);_t=round(_t+d,3)
if __name__=='__main__' and sys.argv[1]=='list':[print(n,a,round(a+d,2)) for n,(a,d) in T0.items()];print('END',_t);sys.exit()
from doll import *
import doll as DL
from doll import _C
KIND['gran']=dict(leg=.80,tor=.62,hr=.285,sh=.185,w=.98,skin=SK1,hair=(.50,.49,.48),style='bob',top=(.50,.20,.26),low=(.12,.05,.09),adult=1,old=1,fem=1)
A=sys.argv[1:];SH,OUT=A[:2];A=A[2:];ST=None
if '--still' in A:i=A.index('--still');ST=[float(q) for q in A[i+1].split(',')];A=A[:i]+A[i+2:]
RW,RH,SPP=[int(q) for q in A[:3]] if len(A)>=3 else (720,1280,5)
DUR=T0[SH][1];os.makedirs(OUT,exist_ok=True);rad=math.radians;Q=random.Random(11)
cl=lambda x:max(0,min(1,x));sm=lambda x:(lambda x:x*x*(3-2*x))(cl(x));L=lambda a,b,k:a+(b-a)*k;mix=lambda a,b,k:tuple(L(x,y,k) for x,y in zip(a,b));ss=lambda a,b,x:sm((x-a)/(b-a))
wob=lambda t,f,o=0:math.sin(t*f*2.1+o)*.6+math.sin(t*f*3.7+o*2)*.4
bl=lambda u,*T:max([max(0,1-abs(u-t)/.10) for t in T]+[0])   # blinks at these times
def key(t,K):
    if t<=K[0][0]:return K[0][1]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:k=sm((t-a)/(b-a));return mix(p,q,k) if isinstance(p,tuple) else L(p,q,k)
    return K[-1][1]
# ------------------------------------------------ camera, light, air
CAM=D.objects.new('c',D.cameras.new('c'));link(CAM);S.camera=CAM;CAM.data.sensor_fit='VERTICAL';CAM.data.dof.use_dof=True
def cam(p,q,fov,foc=None,fs=2.0,roll=0,shake=0,t=0):
    p,q=Vector(p),Vector(q)
    if shake:p=p+Vector((wob(t,2.2),wob(t,1.9,2),wob(t,2.5,4)))*shake
    CAM.location=p;CAM.rotation_mode='QUATERNION';CAM.rotation_quaternion=(q-p).to_track_quat('-Z','Y')@Matrix.Rotation(rad(roll),3,'Z').to_quaternion();CAM.data.angle=rad(fov);CAM.data.dof.focus_distance=(Vector(foc or q)-p).length;CAM.data.dof.aperture_fstop=fs
def lamp(k,p,e,c,s_,q=None,spot=None,gl=False):
    l=D.lights.new('l',k);l.color=c;l.energy=e;o=link(D.objects.new('l',l));o.location=p;o.visible_glossy=gl
    if k=='AREA':l.size=s_
    elif k=='SUN':l.angle=s_
    else:l.shadow_soft_size=s_
    if spot:l.spot_size=rad(spot);l.spot_blend=.6
    if q is not None:o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return o
def world(lo,mid_,hi,e=1):
    w=D.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;tc=N(t,'TexCoord');sp=N(t,'SeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);mr=N(t,'MapRange');mr.inputs['From Min'].default_value=-.25;mr.inputs['From Max'].default_value=.75;t.links.new(sp.outputs['Z'],mr.inputs[0]);r=ramp(t,mr.outputs[0],[(.0,lo),(.27,mid_),(.75,hi)]);t.links.new(r.outputs[0],t.nodes['Background'].inputs[0]);t.nodes['Background'].inputs[1].default_value=e
def sky(c0,c1,y=40,z0=-2,z1=26,w=60,e=1,x=0):   # painted glowing sky card
    m=D.materials.new('sky');m.use_nodes=True;t=m.node_tree;t.nodes.clear();tc=N(t,'TexCoord');sp=N(t,'SeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);no=N(t,'TexNoise',Scale=2.2,Detail=7,Roughness=.55);mp=N(t,'Mapping');mp.inputs['Scale'].default_value=(1,1,3.2);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],no.inputs['Vector']);ad=N(t,'Math',operation='MULTIPLY_ADD');ad.inputs[1].default_value=.30;t.links.new(no.outputs[0],ad.inputs[0]);t.links.new(sp.outputs['Z'],ad.inputs[2]);r=ramp(t,ad.outputs[0],[(.12,c0),(.45,tuple((a+b)/2 for a,b in zip(c0,c1))),(.95,c1)]);q=N(t,'Emission',Strength=e);ti=N(t,'MixRGB',blend_type='MULTIPLY');ti.name='tint';ti.inputs[0].default_value=1;ti.inputs[2].default_value=(1,1,1,1);t.links.new(r.outputs[0],ti.inputs[1]);t.links.new(ti.outputs[0],q.inputs[0]);o=N(t,'OutputMaterial');t.links.new(q.outputs[0],o.inputs[0]);return bx(x-w/2,y,z0,x+w/2,y+.1,z1,m,0)
def dust(u,c,s_,n=46,col=(1,.72,.38),e=1.6,r=.006,sd=2,rise=.05):
    q=random.Random(sd);n=int(n*.6);m=glow('du%s'%str(col),col,e*.45);r*=.75
    for i in range(n):p=[q.uniform(-1,1) for _ in range(3)];v=q.uniform(.5,1.6);ball((c[0]+p[0]*s_[0]+.1*math.sin(u*.5*v+i),c[1]+p[1]*s_[1]+.1*math.sin(u*.4*v+i*2),c[2]+((p[2]*s_[2]+u*rise*v+s_[2])%(2*s_[2]))-s_[2]),(r*q.uniform(.6,1.5),)*3,m)
GOLD=glow('spark',(1,.44,.055),3.0);GOLD2=glow('spark2',(1,.36,.035),1.9);GREY=plain('dead',(.10,.10,.11),r=.7)
def note_(src,age,i,life=3.2,up=1.0,swirl=1,way=(0,0,0),r=.024,toward=None):
    """one gold spark: the picture of a musical note. age in seconds since it left the flute"""
    if age<0 or age>life:return None
    q=random.Random(i*7+1);k=age/life;a=q.uniform(0,6.28)+age*(1.7+q.random())*(1 if i%2 else -1);R_=(.10+.26*k**.7)*swirl
    def P_(ag):
        k=ag/life;a_=a-(age-ag)*2.2;R1=(.06+.34*max(0,k)**.7)*swirl;p=Vector(src)+Vector((math.cos(a_)*R1+way[0]*ag,math.sin(a_)*R1*.8+way[1]*ag,up*(ag*.42+.05*math.sin(ag*3+i))+way[2]*ag))
        return p.lerp(Vector(toward),sm(k)) if toward is not None else p
    f=min(1,age/.18)*min(1,(life-age)/.7);p=P_(age);ball(p,(r*f*(.8+.5*q.random()),)*3,GOLD)
    for j in(1,2,3,4):
        if age-j*.055>0:ball(P_(age-j*.055),(r*f*(.62-.12*j),)*3,GOLD2)
    return p
# ------------------------------------------------ bodies: poses
def mouthat(kind,pel,lean=0,over=None):
    k=dict(KIND[kind],**(over or {}));r=k['hr'];h=k['tor']+r*.90+(.035 if not k.get('adult') else .075);M=Matrix.Rotation(lean,3,'Y');return Vector(pel)+M@Vector((.02,0,h))+Matrix.Rotation(lean*.55,3,'Y')@Vector((r*.80,0,-r*.50))
def seat(kind,**f):   # sitting cross-legged on the floor
    k=KIND[kind];a=k['leg'];z=.12+k['sh']*.25;d=dict(pelvis=(0,0,z),footR=(a*.40,a*.16,.07),footL=(a*.30,-a*.16,.10),knR=(.75,-1,.22),knL=(.75,1,.22));d.update(f);return d
def play(kind,loc,yaw,u,amt=1,stick=False,ln=None,par=None,pose=None,**f):
    """sits and plays; amt 1: flute at the lips, 0: lowered to the lap"""
    p=seat(kind) if pose is None else dict(pose);lean=f.pop('lean',.06);hp=f.get('head_',(0,.12*amt,0));f['head_']=hp;ad=KIND[kind].get('adult');ln=ln or (.62 if ad else .50);m=mouthat(kind,p['pelvis'],lean,f.get('over'))+Vector((.012,0,-.10*KIND[kind]['hr']*1-hp[1]*.10));a=m.lerp(Vector((.30 if ad else .24,.06,p['pelvis'][2]+.16)),1-amt);d=Vector((.42,0,-.90)).normalized().lerp(Vector((.30,-.95,.12)).normalized(),1-amt).normalized();b=a+d*ln
    w=lambda i:.010*math.sin(u*9+i*2)*amt
    R_=doll(kind,loc,yaw,par,lean=lean,handR=a+d*ln*.62+Vector((-.045,-.050+w(1),.0)),handL=a+d*ln*.36+Vector((-.045,.050+w(2),.0)),palmR=(.35,.93,0),palmL=(.35,-.93,0),gripR=.75,gripL=.75,elbR=(-.2,-1,-.55),elbL=(-.2,1,-.55),**{**p,**f})
    if stick:tb(G:=([],[]),[a,a+d*ln*.4+Vector((.006,.008,0)),b],[.012,.015,.011],6,8);o=DL._mesh(G,wood('stk',(.10,.055,.03),(.24,.14,.08)),R_)
    else:flute(R_,a,b,.021 if ad else .019)
    M=Matrix.Rotation(yaw,3,'Z');return Vector(loc)+M@b,Vector(loc)+M@m
def stepper(kind,ph,sw=1,carry=None,**f):   # a walking pose at phase ph
    k=KIND[kind];lg=k['leg'];an=.075 if not k.get('adult') else .09;s,c=math.sin(ph),math.cos(ph);st=lg*.36*sw;z=lg+an-.035*lg*(1+math.cos(2*ph))*.5*sw-.02*lg;h=k['tor'];al=.58 if not k.get('adult') else .80
    d=dict(pelvis=(0,0,z),lean=.05*sw,footR=(st*s,-k['sh']*.5,an+max(0,c)*.16*lg*sw),footL=(-st*s,k['sh']*.5,an+max(0,-c)*.16*lg*sw),handR=(-st*.72*s+.03,-k['sh']*1.25,z+h*.9-al*.92),handL=(st*.72*s+.03,k['sh']*1.25,z+h*.9-al*.92));d.update(f);return d
def fuse(key,make):   # a whole figure welded into one object: cheap to copy into a crowd
    if key not in _C:
        b=set(D.objects);make();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V,F,MI,mats=[],[],[],[]
        for o in [o for o in D.objects if o not in b]:
            if o.type!='MESH':continue
            e=o.evaluated_get(dg);me=e.to_mesh();n=len(V);V.extend(tuple(o.matrix_world@v.co) for v in me.vertices);ms=[m for m in o.data.materials] or [None]
            for m in ms:
                if m not in mats:mats.append(m)
            for p in me.polygons:F.append([n+i for i in p.vertices]);MI.append(mats.index(ms[min(p.material_index,len(ms)-1)]))
            e.to_mesh_clear()
        me=D.meshes.new('fz');me.from_pydata(V,[],F);[me.materials.append(m) for m in mats];me.polygons.foreach_set('material_index',MI);me.polygons.foreach_set('use_smooth',[True]*len(F));me.use_fake_user=True;_C[key]=me
        for o in [o for o in D.objects if o not in b]:D.objects.remove(o,do_unlink=True)
    return _C[key]
CW=[('papa',dict(top=(.34,.16,.12),low=(.06,.06,.07),style='man')),('papa',dict(top=(.16,.24,.30),low=(.12,.09,.06),style='old',hair=(.35,.34,.33))),('papa',dict(top=(.50,.30,.14),low=(.20,.06,.10),style='bob',fem=1,sh=.19)),('dara',dict(top=(.20,.36,.28))),('papa',dict(top=(.62,.58,.50),low=(.05,.08,.12),style='bob',fem=1,sh=.19)),('girl',dict(top=(.55,.40,.16),low=(.25,.08,.10))),('papa',dict(top=(.09,.10,.13),low=(.10,.08,.06),style='man'))]
def bundle(par,p,r=.2,c=(.45,.34,.22)):o=ball(p,(r,r*1.1,r*.85),cloth('bd%d'%int(c[0]*99),c,40,.5));o.parent=par;t_=ball((p[0],p[1],p[2]+r*.86),(r*.25,r*.3,r*.22),cloth('bd%d'%int(c[0]*99),c,40,.5));t_.parent=par
def walker(i,ph,x,y,yaw=-pi/2,sad=.5):
    k,ov=CW[i%7];n=int(ph/(2*pi)*8)%8;b_=(i//7)%3;t_=ov['top'];ov=dict(ov,top=(t_,(t_[2]*.8+.06,t_[0]*.7+.05,t_[1]*.7+.04),(t_[1]*.6+.16,t_[1]*.6+.14,t_[2]*.6+.12))[b_],skin=(SK1,SK2,SK3)[(i+b_)%3])
    def mk():
        p=stepper(k,n*pi/4,.9,sad=.6,open_=.9,smile=-.2,over=ov);z=p['pelvis'][2]+KIND[k]['tor'];ad=KIND[k].get('adult')
        if b_==1 and ad:p.update(handR=(.12,-.20,z+.50),elbR=(.4,-1,.1))
        if b_==2:p.update(handR=(.22,-.10,z-.22),handL=(.22,.10,z-.22),elbR=(-.3,-1,-.6),elbL=(-.3,1,-.6))
        R_=doll(k,vox=.024,**p)
        if b_==1 and ad:bundle(R_,(.02,-.02,z+.86),.24,(.42,.30,.20))
        if b_==2:bundle(R_,(.30,0,z-.16),.17,(.30,.34,.36))
    o=link(D.objects.new('w',fuse(('w',i%7,n,b_),mk)));o.location=(x,y,0);o.rotation_euler=(0,0,yaw);return o
# ------------------------------------------------ places
dark=plain('dkw',(.05,.03,.02),r=.7)
def palm(x,y,h=6,s_=1,lit=True,seed=0):   # sugar palm, the tree of Cambodia
    q=random.Random(seed+int(x*7));tr=wood('ptr',(.09,.065,.045),(.20,.15,.11));lf=plain('plf',(.055,.095,.030),r=.6,var=.5);G=([],[]);b=q.uniform(-.2,.2);tb(G,[(0,0,-.2),(b*.3,0,h*.5),(b,0,h)],[.17*s_,.12*s_,.13*s_],6,10);o=DL._mesh(G,tr,None,(x,y,0));V,F=[],[]
    for i in range(24):   # round fan leaves
        a=q.uniform(0,6.28);e=q.uniform(-.7,1.35);d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));c=d*.75*s_;u_=d.orthogonal().normalized();v_=d.cross(u_);n=11
        for j in range(n):
            t0=2*pi*j/n;b0=len(V);r=.62*s_*q.uniform(.85,1.1);V.extend([tuple(c),tuple(c+(u_*math.cos(t0-.17)+v_*math.sin(t0-.17))*r*.62+d*.12*s_),tuple(c+(u_*math.cos(t0)+v_*math.sin(t0))*r+d*.05*s_),tuple(c+(u_*math.cos(t0+.17)+v_*math.sin(t0+.17))*r*.62+d*.12*s_)]);F.append((b0,b0+1,b0+2,b0+3))
        b0=len(V);V.extend([(0,0,0),tuple(c),tuple(c+Vector((0,0,.03)))]);F.append((b0,b0+1,b0+2))
    me=D.meshes.new('pl');me.from_pydata(V,[],F);me.materials.append(lf);o=link(D.objects.new('pl',me));o.location=(x+b,y,h);return o
def room(mode):
    ruin=mode=='ruin';now=mode=='now';fa,fb=((.16,.085,.045),(.34,.20,.11)) if not ruin else ((.12,.095,.075),(.26,.21,.17));W1,W2=((.15,.085,.05),(.30,.185,.11)) if not ruin else ((.13,.11,.09),(.27,.235,.20))
    if now:W1,W2=(.18,.12,.075),(.36,.25,.16)
    fl=wood('flo'+mode,fa,fb,False,.42 if not ruin else .8);wl=wood('wal'+mode,W1,W2,True,.7);fr=wood('frm'+mode,(.09,.05,.03),(.18,.10,.06),True,.6);q=random.Random(3)
    for i in range(22):y=-1.6+i*.24;bx(-3.4,y,-.06+q.uniform(-.006,.006),3.4,y+.232,0,fl,.008)
    X0,X1,Z0,Z1=-.15,1.55,.80,2.10
    for i in range(29):
        x=-3.4+i*.24
        if ruin and i in(5,22):continue
        for z0,z1 in ([(0,Z0),(Z1,3.2)] if X0-.12<x+.12<X1+.12 else [(0,3.2)]):bx(x,3.2,z0,x+.234,3.26+q.uniform(0,.012),z1,wl,.006)
    for s in(-1,1):
        for i in range(20):
            y=-1.6+i*.24
            if s<0 and .5<y<1.7:bx(-3.46,y,2.25,-3.40,y+.234,3.2,wl,.006);continue
            bx(s*3.43-.03,y,0,s*3.43+.03,y+.234,3.2,wl,.006)
    for a,b,c_,d in((X0-.09,Z0-.09,X1+.09,Z0),(X0-.09,Z1,X1+.09,Z1+.09),(X0-.09,Z0,X0,Z1),(X1,Z0,X1+.09,Z1)):bx(a,3.10,b,c_,3.30,d,fr,.012)
    for x in(-3.3,-1.15,2.45,3.3):bx(x-.07,3.06,0,x+.07,3.2,3.2,fr,.015)
    bx(-3.4,2.98,2.86,3.4,3.2,3.02,fr,.015)
    for s,x in((-1,X0-.05),(1,X1+.05)):   # shutters, opened outward
        h=empty((x,3.30,0),(0,0,rad(-(62 if s<0 else -62)) if not (ruin and s>0) else rad(38)));
        if ruin and s>0:h.rotation_euler=(rad(4),rad(16),rad(38))
        w=.80;xx=lambda a:a*-s;pa=lambda a,b,c_,d,e,f_:bx(min(xx(a),xx(d)),b,c_,max(xx(a),xx(d)),e,f_,sh_,.008,h)
        sh_=wood('shu'+mode,(.05,.12,.11),(.10,.22,.20),True,.6) if not ruin else wood('shur',(.10,.12,.11),(.20,.22,.20),True,.8);pa(0,0,Z0,.07,.04,Z1);pa(w-.07,0,Z0,w,.04,Z1);pa(0,0,Z0,w,.04,Z0+.07);pa(0,0,Z1-.07,w,.04,Z1)
        for i in range(11):
            if not(ruin and i in(3,4,8)):pa(.07,.005,Z0+.10+i*.105,w-.07,.03,Z0+.16+i*.105)
    if not ruin:
        for i in range(26):o=bx(-3.5,-1.7+i*.2,3.16+.0*i,3.5,-1.7+i*.2+.19,3.20,wl,.006);o.visible_shadow=False;o.visible_diffuse=False
        for x in(-2.4,-.8,.8,2.4):o=bx(x-.06,-1.7,3.02,x+.06,3.2,3.16,fr,.01);o.visible_shadow=False;o.visible_diffuse=False
    mt=brick('mat'+mode,(.50,.38,.20) if not ruin else (.24,.20,.15),(.38,.26,.13) if not ruin else (.18,.15,.11),(.20,.13,.07),.11,.028,.85,0,.003);bx(-1.45,.35,0,1.35,2.25,.018,mt,.004)
    cy=plain('clay'+mode,(.30,.13,.07) if not ruin else (.16,.11,.09),r=.75,nb=.2)
    def pot(x,y,s_,tilt=0,lid=True):G=([],[]);el(G,(0,0,.22*s_),(.22*s_,.22*s_,.21*s_));tb(G,[(0,0,.36*s_),(0,0,.44*s_)],[.12*s_,.14*s_],3,16);o=DL._mesh(G,cy,None,(x,y,.0));o.rotation_euler=(0,tilt,0);return o
    if not ruin:pot(-2.55,2.6,1.25);pot(-2.05,2.8,.85);pot(2.7,2.7,1.5)
    else:pot(-2.5,2.4,1.1,1.45).location.z=.24;pot(2.4,1.2,.8,1.5).location.z=.17
    if not ruin:
        bx(1.95,2.86,1.45,3.2,3.14,1.50,fr,.01);dr=wood('drm',(.20,.07,.03),(.38,.15,.07));cyl((2.35,2.98,1.50),(2.35,2.98,1.86),.17,dr,None,.17);cyl((2.35,2.98,1.86),(2.35,2.98,1.875),.165,plain('hide',(.72,.62,.46),r=.7));pt=plain('brs',(.60,.40,.12),r=.3,metal=1);cyl((2.85,2.98,1.50),(2.85,2.98,1.56),.10,pt);ball((2.85,2.98,1.64),(.05,.05,.10),pt)
        n=3 if not now else 11
        for i in range(n):x=-2.75+i*.26 if not now else -2.95+i*.165;z=1.95+(.06 if i%2 else 0);[setattr(o,'parent',o.parent) for o in flute(None,(x,3.14,z),(x+.02,3.14,z-.62-.05*(i%3)),.022)]
        if now:
            for i in range(5):x=2.0+i*.26;flute(None,(x,3.14,2.55),(x+.01,3.14,2.55-.55),.022)
    if now:
        gr=plain('lfn',(.06,.17,.05),r=.5,var=.4);
        for x,y,s_ in((-1.55,2.85,1),(1.9,2.75,.8)):
            pot(x,y,.75*s_);G=([],[]);q2=random.Random(int(x*9))
            for i in range(15):a=q2.uniform(0,6.28);r_=q2.uniform(.16,.34)*s_;h=q2.uniform(.55,.95)*s_;tb(G,[(0,0,.30*s_),(math.cos(a)*r_*.5,math.sin(a)*r_*.5,h*.8),(math.cos(a)*r_,math.sin(a)*r_*.6,h)],[.008,.030,.006],5,7,.25)
            DL._mesh(G,gr,None,(x,y,0))
        cyl((-.95,1.9,3.2),(-.95,1.9,2.66),.006,dark);ball((-.95,1.9,2.60),(.05,.05,.07),glow('bulb',(1,.72,.38),7))
    if ruin:
        gv=plain('vin',(.05,.10,.035),r=.6,var=.5);lf=plain('dlf',(.20,.13,.06),r=.9,var=.6);G=([],[])
        for i in range(6):x=X0+.1+i*.29;l=q.uniform(.35,1.0);tb(G,[(x,3.22,Z1+.05),(x+.05,3.12,Z1-l*.4),(x-.03,3.14,Z1-l*.75),(x+.04,3.12,Z1-l)],[.012,.010,.010,.004],5,6);[el(G,(x+q.uniform(-.05,.05),3.10,Z1-l*k/7),(.045,.012,.035),(q.uniform(-1,1),q.uniform(-1,1),0),8,6) for k in range(1,8)]
        DL._mesh(G,gv,None);G=([],[]);[el(G,(q.uniform(-3,3),q.uniform(-.8,3),.012),(.05,.028,.006),(q.uniform(-.2,.2),q.uniform(-.2,.2),q.uniform(0,6)),8,5) for i in range(70)];DL._mesh(G,lf,None)
def outside(c0,c1,e=1,sil=(.02,.03,.03)):sky(c0,c1,18,-4,16,40,e);[palm(x,y,h,1.0,seed=i) for i,(x,y,h) in enumerate(((-.6,9,3.4),(1.9,12,4.4),(3.6,10,3.0)))];bx(-20,5,-3,20,30,-.6,plain('fld',(.09,.13,.05),r=.9,var=.4),0)
def street():
    rd=plain('asp',(.30,.255,.20),r=.95,nb=.4,ns=14,var=.25);bx(-14,-14,-.2,14,60,0,rd,0);cols=[(.62,.44,.20),(.66,.56,.40),(.55,.36,.20),(.60,.50,.30),(.48,.42,.36)];sh_=wood('sst',(.05,.12,.12),(.10,.22,.22));q=random.Random(5);wn=plain('win',(.03,.035,.04),r=.3);cr_=plain('cor',(.70,.62,.50),r=.8)
    for s in(-1,1):
        for i in range(8):
            y=-3+i*4.3;h=6.4+q.uniform(-.6,1.8);w=plain('bl%d%d'%(s,i),cols[(i*2+(s>0))%5],r=.9,nb=.12,ns=6,var=.28);x=s*4.6;f=lambda a,b,c_,d,e,g,m,bv=.02:bx(min(x+s*a,x+s*d),b,c_,max(x+s*a,x+s*d),e,g,m,bv);f(0,y,0,4,y+4.2,h,w,0);f(-.12,y,2.75,.2,y+4.2,2.95,cr_);f(-.16,y,h-.25,.2,y+4.2,h+.05,cr_);f(-.9,y+.15,2.80,.1,y+4.05,2.92,cr_)
            for b in range(3):
                yy=y+.35+b*1.28;f(-.02,yy,.1,.05,yy+1.0,2.4,wn,0);f(-.05,yy+.05,3.3,.05,yy+.95,5.0,wn,0)
                for a in(0,1):f(-.10,yy+.04+a*.48,3.3,-.04,yy+.47+a*.48,5.0,sh_,.01)
                f(-.92,yy,2.92,-.86,yy+.03,3.75,dark,0)
            f(-.92,y+.15,3.72,-.86,y+4.05,3.78,dark,0)
    sky((.95,.74,.46),(.62,.66,.66),46,-2,30,70,1.0);sm_=plain('smk',(.20,.18,.17),r=1)
def truck(x,y,yaw):
    e=empty((x,y,0),(0,0,yaw));g=plain('trk',(.075,.095,.06),r=.6,nb=.08,var=.3);tr=plain('tyr',(.02,.02,.02),r=.9);bx(-1.9,-.85,.62,1.0,.85,.80,g,.03,e);[bx(-1.9,s*.85-.03,.80,1.0,s*.85+.03,1.45,g,.02,e) for s in(-1,1)];bx(-1.93,-.85,.80,-1.87,.85,1.45,g,.02,e);bx(1.05,-.85,.55,2.0,.85,1.95,g,.10,e);bx(2.0,-.75,.55,2.75,.75,1.25,g,.12,e);bx(1.98,-.70,1.32,2.03,.70,1.80,plain('gls',(.10,.13,.14),r=.1,coat=1),.02,e)
    for a in(-1.2,1.75):
        for s in(-1,1):o=cyl((a,s*.72,.40),(a,s*.98,.40),.40,tr);o.parent=e
    for s in(-1,1):o=ball((2.76,s*.52,.92),(.04,.11,.11),plain('hdl',(.8,.8,.7),r=.1));o.parent=e
    return e
def country(mode):
    pal={'sun':((1.0,.42,.14),(.34,.24,.36)),'night':((.030,.050,.110),(.006,.010,.030)),'dawn':((1.0,.66,.40),(.40,.50,.66)),'day':((.80,.74,.60),(.52,.60,.64))}[mode];sky(pal[0],pal[1],70,-3,44,150,{'sun':1.15,'night':.8,'dawn':1.1,'day':1.0}[mode])
    er=dirt('er'+mode,1.5 if mode!='night' else 1.1);bx(-80,-20,-.5,80,72,-.12,plain('gra'+mode,(.12,.14,.045),r=.95,nb=.5,ns=5,var=.5),0);bx(-1.9,-20,-.3,1.9,72,0,er,.05);wt=plain('wat',(.05,.06,.06),r=.06,coat=1,nb=.03,ns=8);q=random.Random(8)
    for s in(-1,1):
        for i in range(8):
            for j in range(4):x=s*(3.0+j*6.2);y=-6+i*8.2;x0,x1=sorted((x,x+s*5.6));bx(x0,y,-.14,x1,y+7.5,-.10,wt,0)
    G=([],[]);rs=plain('rice'+mode,(.16,.22,.05),r=.8,var=.4)
    for i in range(420):
        s=q.choice((-1,1));x=s*(3.2+q.random()*9);y=q.uniform(-4,22);
        for k in range(3):a=q.uniform(-.25,.25);tb(G,[(x+k*.03,y,-.12),(x+k*.03+a*.4,y+.03,.10),(x+k*.03+a,y+.05,.20)],[.008,.007,.002],2,4)
    DL._mesh(G,rs,None)
    for i,(x,y,h) in enumerate(((-5.2,14,6.0),(-8.5,24,7),(6.3,18,6.6),(4.4,30,6.2),(10,34,7),(-4.0,38,6.4),(-13,40,7.5),(15,46,7),(-7,54,7),(6,56,6.5))):palm(x,y,h,1.15,seed=i)
def camp():
    sky((.80,.66,.46),(.52,.52,.50),60,-3,34,120,1.0);er=dirt('erc',1.7);bx(-60,-14,-.5,60,62,0,er,0)
    G=([],[]);q=random.Random(4)
    for i in range(60):x=-14+i*.48;el(G,(x,9+q.uniform(-.2,.2),.2),(.9,2.6,1.7+q.uniform(-.12,.12)),(0,0,q.random()),14,9)
    DL._mesh(G,er,None);th=wood('tha',(.16,.12,.06),(.34,.27,.15),True,.95);pl=wood('pol',(.12,.08,.05),(.26,.18,.11))
    for x,y in((-5.2,15),(4.6,16),(0,19)):
        for s in(-1,1):o=bx(-2.2,-.06,-1.3,2.2,.06,1.3,th,.04);o.location=(x,y+s*.9,2.7);o.rotation_euler=(s*-.85,0,0)
        [cyl((x+a,y+b,0),(x+a,y+b,2.4),.06,pl) for a in(-1.9,1.9) for b in(-1.2,1.2)]
    [palm(x,y,h,1.1,seed=i) for i,(x,y,h) in enumerate(((-8,22,6.5),(8.5,26,7),(3,34,6.5)))]
def carrier(i,ph,x,y,yaw,z=0,full=True):
    n=int(ph/(2*pi)*8)%8;k=('camp','girl','camp','camp')[i%4]
    def mk():
        p=stepper(k,n*pi/4,.8,sad=.7,open_=.7,smile=-.3,over=dict(skin=[SK1,SK2,SK3][i%3]));zz=p['pelvis'][2]+KIND[k]['tor'];p.update(handR=(.20,-.06,zz-.02),elbR=(.3,-1,-.7),lean=.16);R_=doll(k,vox=.022,**p);pl=wood('pol',(.12,.08,.05),(.26,.18,.11));bk=plain('bsk',(.34,.24,.12),r=.9,nb=.4,ns=40)
        o=cyl((-.62,-.15,zz+.02),(.66,-.15,zz-.04),.018,pl);o.parent=R_
        for a in(-.60,.62):
            for b in(-.11,.11):o=cyl((a,-.15,zz),(a+b,-.15,zz-.48),.006,pl);o.parent=R_
            o=cyl((a,-.15,zz-.66),(a,-.15,zz-.48),.10,bk,None,.17);o.parent=R_;o=ball((a,-.15,zz-.47),(.155,.155,.07 if full else .02),dirt('erb',1.3));o.parent=R_
    o=link(D.objects.new('w',fuse(('c',k,i%3,n,full),mk)));o.location=(x,y,z);o.rotation_euler=(0,0,yaw);return o
def hut():
    bm_=wood('bmb',(.16,.12,.055),(.36,.28,.14),False,.6);bv=wood('bmv',(.10,.075,.045),(.22,.17,.09),True,.75);bx(-6,-6,-.1,6,6,0,dirt('erh',.9),0)
    for i in range(46):y=-.35+i*.062;cyl((-4,y,.46),(4,y,.46),.027,bm_)
    for x in(-3.5,-1.4,1.4,3.5):cyl((x,-.3,.40),(x,2.5,.40),.05,bv);cyl((x,-.25,0),(x,-.25,.42),.06,bv)
    q=random.Random(9)
    for i in range(80):
        x=-4.2+i*.106
        if .95<x<1.95:cyl((x,2.62,0),(x+q.uniform(-.02,.02),2.62,1.25),.046,bv);cyl((x,2.62,2.15),(x,2.62,3.2),.046,bv);continue
        cyl((x,2.62,0),(x+q.uniform(-.02,.02),2.62,3.2),.044,bv)
    cyl((-4.2,2.56,1.25),(4.2,2.56,1.25),.05,bv);cyl((-4.2,2.56,2.17),(4.2,2.56,2.17),.05,bv);o=bx(-4.6,-3.0,-.05,4.6,3.2,.05,wood('tha',(.16,.12,.06),(.34,.27,.15),True,.95),0);o.location=(0,0,3.15);o.rotation_euler=(-.12,0,0)
def sleeper(i,x,y=1.95,side=0):
    k=('camp','girl','camp','camp','girl')[i%5]
    def mk():
        q=random.Random(i);e=empty((0,0,0),(0,-pi/2,0));doll(k,(0,0,0),0,e,vox=.022,blink=1,smile=-.15,sad=.3,over=dict(skin=[SK1,SK2,SK3][i%3]),handR=(.13,-.06,KIND[k]['leg']+.30),handL=(.02,.24,KIND[k]['leg']+.08),footR=(.02,-.09,.08),footL=(.16,.13,.24),knL=(1,.6,.2),head_=(0,.05,q.choice((-.5,.4,.1))))
    o=link(D.objects.new('s',fuse(('s',i%7),mk)));o.location=(x,y,.60);o.rotation_euler=(0,0,pi/2);return o
def tint(c):[setattr(m.node_tree.nodes['tint'].inputs[2],'default_value',(*c,1)) for m in D.materials if m.name.startswith('sky')]
R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SPP;C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_quality='BALANCED';C.denoising_prefilter='FAST';C.max_bounces=3;C.glossy_bounces=1;C.diffuse_bounces=2;C.transmission_bounces=1;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=3;R.use_persistent_data=True;R.resolution_x,R.resolution_y=RW,RH;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';R.image_settings.file_format='JPEG';R.image_settings.quality=95
EX=lambda v:setattr(S.view_settings,'exposure',v)
exec(open(HERE+'/shots.py').read())
SETUP,FRAME=SHOT[SH];SETUP();BASE=set(D.objects)
fr=[(int(round(u*FPS)),u) for u in ST] if ST else [(k,k/FPS) for k in range(int(round(DUR*FPS)))]
for k,u in fr:
    f=f'{OUT}/{SH}_{k:04d}.jpg'
    if os.path.exists(f) and not ST:continue
    q=time.time()
    for o in [o for o in D.objects if o not in BASE]:D.objects.remove(o,do_unlink=True)
    for b in(D.meshes,D.lights,D.curves):
        for m in [m for m in b if m.users==0]:b.remove(m)
    FRAME(u);R.filepath=f[:-4]+'_.jpg';bpy.ops.render.render(write_still=True);os.replace(f[:-4]+'_.jpg',f);print('F',SH,k,round(time.time()-q,1),flush=True)
print('DONE',SH,flush=True)
