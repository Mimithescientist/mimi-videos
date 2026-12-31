"""015 the last domino. python3 film.py OUTDIR [--still t,t..] [--range t0 t1] [w h spp]   30 fps, resumable. No voice: pictures, music, a few lines (post.py)."""
import sys,os,math,time;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../kit'))
from b3 import *
import bmesh
A=sys.argv[1:];OUT=A.pop(0);ST=None;RG=None
if '--still' in A:i=A.index('--still');ST=[float(q) for q in A[i+1].split(',')];A=A[:i]+A[i+2:]
if '--range' in A:i=A.index('--range');RG=(float(A[i+1]),float(A[i+2]));A=A[:i]+A[i+3:]
RW,RH,SPP=[int(q) for q in A[:3]] if len(A)>=3 else (720,1280,6)
FAST=[(0,6),(13,15.2),(16.6,18.7),(21.2,28.2),(39.6,42.5)];FPS=30;END=42.5;os.makedirs(OUT,exist_ok=True)
sm=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)));cl=lambda x:max(0,min(1,x));lerp=lambda a,b,k:a+(b-a)*k
def key(t,K,e=sm):
    if t<=K[0][0]:return K[0][1]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:
            k=e((t-a)/(b-a));return tuple(lerp(x,y,k) for x,y in zip(p,q)) if isinstance(p,tuple) else lerp(p,q,k)
    return K[-1][1]
lin=lambda x:cl(x)
GOLD=(1,.56,.10);TEAL=(.05,.85,.72);RED=(1,.05,.06)
# ---------- line of dominoes ----------
CH,CW,CT,SP=2.0,1.0,.30,1.05;NC=112;X0=-4.3
pos=[];hd=[];p=[X0,0.];s=0
for i in range(NC):
    h=0 if s<8 else 1.15*math.sin((s-8)/11.5)*min(1,(s-8)/9);pos.append(tuple(p));hd.append(h);p[0]-=math.cos(h)*SP;p[1]-=math.sin(h)*SP;s+=SP
# when the wave reaches each one: time -> index (falls toward 0). vision and memory shots hold time still
WK=[(0,33),(3.2,19.5),(6,13),(9,11.8),(13,11.8),(15.2,8),(18.6,8),(21.2,6),(23.2,4.1),(25.7,-.001)]
def hit(i):
    for (a,p),(b,q) in zip(WK,WK[1:]):
        if p>=i>=q and p!=q:return a+(b-a)*(p-i)/(p-q)
    return -(i-33)*.22 if i>33 else 99
TH=[hit(i) for i in range(NC)];TH=[t if t!=99 else -1 for t in TH];TC=math.asin((SP-CT)/CH)
def lean(phi,d,H=CH,th=CT):   # biggest tilt before the top corner touches the next one's back
    n=(math.cos(phi),-math.sin(phi));B=(d-th*math.cos(phi),th*math.sin(phi));lo,hi=0,1.5
    for _ in range(16):
        m=(lo+hi)/2;c=(H*math.sin(m)-B[0],H*math.cos(m)-B[1])
        if c[0]*n[0]+c[1]*n[1]>0 and c[1]>-5:hi=m
        else:lo=m
    return lo
def tilts(t,th0):
    o=[0]*NC
    for i in range(NC):
        a=TH[i];b=TH[i-1] if i else 25.7
        if t<=a:o[i]=0
        elif i==0:o[i]=th0
        elif t<b:o[i]=TC*((t-a)/max(1e-3,b-a))**1.6
        else:o[i]=max(TC,lean(o[i-1],SP))
    return o
# ---------- pieces ----------
def slab(n,H,W,T,body,mats,pips,line=True,eyes=False):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(T,W,H),verts=bm.verts);bmesh.ops.translate(bm,vec=(0,0,H/2),verts=bm.verts);bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=.055*W+.01,segments=4,profile=.6,affect='EDGES')
    for f in bm.faces:f.material_index=0
    def disc(y,z,r,mi,sx=1):
        g=bmesh.ops.create_cone(bm,cap_ends=True,segments=28,radius1=r,radius2=r*.86,depth=.016,matrix=Matrix.Translation((sx*(T/2+.004),y,z))@Matrix.Rotation(sx*pi/2,4,'Y'))
        for f in {f for v in g['verts'] for f in v.link_faces}:f.material_index=mi
    L={1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]}
    for sx in (1,) if eyes else (1,-1):
        for half,k in enumerate(pips):
            if k:
                for y,z in L[k]:disc(y*.25*W,H*(.26+.48*half)+z*.25*W,.085*W,1,sx)
    if line and not eyes:
        for sx in(1,-1):
            g=bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((sx*T/2,0,H/2))@Matrix.Diagonal((.016,W*.78,.022,1)))
            for f in {f for v in g['verts'] for f in v.link_faces}:f.material_index=1
    me=D.meshes.new(n);bm.to_mesh(me);bm.free();[me.materials.append(m) for m in [body]+mats];me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def objglow(n,k):   # light set per piece by its object color
    m,t,b=nodes(n);oi=N(t,'ObjectInfo');b.inputs['Base Color'].default_value=(.35,.36,.40,1);b.inputs['Roughness'].default_value=.4;t.links.new(oi.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=k;return m
def dyn(n,c):       # a light we can turn up and down
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();q=N(t,'Emission',Strength=1);q.inputs[0].default_value=(*c,1);o=N(t,'OutputMaterial');t.links.new(q.outputs[0],o.inputs[0]);return m,q
slate=plain('slate',(.050,.056,.075),.30,coat=.35,nb=.05,ns=60,var=.3);ivory=plain('ivory',(.80,.74,.62),.26,coat=.7,var=.06,sss=.06);ink=plain('ink',(.012,.012,.016),.35)
pg=objglow('pg',2.6);V=[slab('c%d'%i,CH,CW,CT,slate,[pg],q) for i,q in enumerate([(3,5),(6,2),(4,4),(1,6),(5,3),(2,1),(6,6)])]
crowd=[]
for i in range(NC):
    o=link(D.objects.new('d%d'%i,V[(i*5+i//3)%7]));o.rotation_mode='QUATERNION';crowd.append(o)
def ell(n,ry,rz,m,par,t=.02):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=14,radius=1);bmesh.ops.scale(bm,vec=(t,ry,rz),verts=bm.verts);me=D.meshes.new(n);bm.to_mesh(me);bm.free();me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=link(D.objects.new(n,me));o.parent=par;return o
class Hero:
    def __init__(s,n,H,W,T,c,pips):
        s.H,s.W,s.T=H,W,T;s.root=empty();s.root.rotation_mode='QUATERNION';s.body=link(D.objects.new(n,slab(n,H,W,T,ivory,[ink],(pips,0),eyes=True)));s.body.parent=s.root
        s.m,s.q=dyn(n+'g',c);s.em,s.eq=dyn(n+'e',tuple(.45+.55*x for x in c));s.eyes=[]
        for y in(-1,1):
            k=ell(n+'s',.155*W,.175*W,ink,s.root,.018);k.location=(T/2+.004,y*.235*W,H*.745);e=ell(n+'i',.098*W,.125*W,s.em,s.root,.02);s.eyes.append((e,y))
        r=.0;b=link(D.objects.new(n+'b',D.meshes.new(n+'b')));bm=bmesh.new();bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((T+.03,W+.03,.055*W+.012,1)));bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.012,segments=2,affect='EDGES');bm.to_mesh(b.data);bm.free();b.data.materials.append(s.m);b.parent=s.root;b.location=(0,0,H/2)
        l=D.lights.new(n,'POINT');l.color=c;l.shadow_soft_size=.25;s.l=link(D.objects.new(n+'l',l));s.l.parent=s.root;s.l.visible_glossy=False;s.l.location=(T/2+.55,0,H*.52)
    def set(s,x,y=0,z=0,yaw=0,tip=0,edge=1,power=1,op=1,gz=(0,0),wink=None,sad=0,k=1):
        """tip: lean angle toward +x (world); edge: which bottom edge it turns on"""
        T=s.T*k;pv=Vector((edge*T/2,0,0));q=Matrix.Rotation(tip,3,'Y');loc=Vector((x,y,z))+pv-q@pv;s.root.location=loc;s.root.rotation_quaternion=(q@Matrix.Rotation(yaw,3,'Z')).to_quaternion();s.root.scale=(k,)*3
        s.q.inputs[1].default_value=2.6*max(power,.05);s.eq.inputs[1].default_value=3.4*max(.03,power)**.8;s.l.data.energy=26*s.W*power
        for (e,yy) in s.eyes:
            o=op if wink is None or yy!=wink[0] else wink[1];e.location=(s.T/2+.018,yy*.235*s.W+gz[0]*.05*s.W,s.H*.745+gz[1]*.05*s.W-(1-o)*.03*s.W);e.scale=(1,1+.25*(1-o),max(.10,o));e.rotation_euler=(yy*sad*-.5,0,0)
    def hide(s,h):
        for o in [s.root]+list(s.root.children):o.hide_render=h
BR=Hero('br',2.35,1.2,.36,GOLD,3);SI=Hero('si',1.35,.74,.25,TEAL,1);XB,XS,EDGE=-2.55,-1.12,-.78
# ---------- table, cliff, air ----------
def table():
    m,t,b=nodes('tbl');tc=N(t,'TexCoord');a=N(t,'TexNoise',Scale=.35,Detail=9,Roughness=.62);c=N(t,'TexNoise',Scale=9,Detail=8);[t.links.new(tc.outputs['Object'],q.inputs['Vector']) for q in(a,c)]
    r=ramp(t,a.outputs[0],[(.3,(.010,.012,.020)),(.7,(.028,.032,.048))]);t.links.new(r.outputs[0],b.inputs['Base Color']);r2=ramp(t,a.outputs[0],[(.35,(.10,)*3),(.65,(.30,)*3)]);t.links.new(r2.outputs[0],b.inputs['Roughness']);bump(t,b,c.outputs[0],.10,.02);b.inputs['Coat Weight'].default_value=.4;return m
tb=table();bx(-140,-70,-14,EDGE,70,0,tb,.05)
rim=ball((0,0,-50),(.01,.01,.01),ink)
w=D.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];tc=N(t,'TexCoord');sp=N(t,'SeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);mr=N(t,'MapRange');mr.inputs['From Min'].default_value=-.6;mr.inputs['From Max'].default_value=.6;t.links.new(sp.outputs['Z'],mr.inputs[0])
WR=ramp(t,mr.outputs[0],[(.0,(.002,.003,.008)),(.42,(.012,.016,.045)),(.52,(.060,.050,.130)),(.62,(.018,.022,.060)),(1,(.004,.005,.014))]);HUE=N(t,'MixRGB',blend_type='MIX');HUE.inputs[0].default_value=0;HUE.inputs[2].default_value=(.20,.075,.018,1);t.links.new(WR.outputs[0],HUE.inputs[1]);t.links.new(HUE.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1
def area(c,e,s_):
    l=D.lights.new('a','AREA');l.color=c;l.energy=e;l.size=s_;return link(D.objects.new('a',l))
def aim(o,p,q):o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
WS=1
KEY=area((.55,.68,1),900,5);RIM=area((.62,.55,1),700,4);FILL=area((.5,.6,1),60,6)
for o in(KEY,RIM,FILL):o.visible_glossy=False
l=D.lights.new('rw','POINT');l.color=RED;l.shadow_soft_size=.5;RL=link(D.objects.new('rw',l))
q_=random.Random(4);mot,mq=dyn('mote',(.6,.7,1));MO=[]
for i in range(70):
    o=ell('m',.012,.012,mot,None,.012);MO.append((o,[q_.uniform(-1,1) for _ in range(3)],q_.uniform(.6,1.8),q_.uniform(0,6)))
spk,sq=dyn('spark',(1,.45,.10));SK=[]
for i in range(46):
    o=ell('k',.016,.016,spk,None,.016);SK.append((o,q_.uniform(-2.6,2.6),q_.uniform(-2.2,2.2),q_.uniform(1.2,5.2),q_.uniform(.5,1.7)))
CAM=D.objects.new('c',D.cameras.new('c'));link(CAM);S.camera=CAM;CAM.data.sensor_fit='VERTICAL';CAM.data.dof.use_dof=True
def cam(p,q,fov,foc=None,fs=2.8,roll=0):
    p,q=Vector(p),Vector(q);CAM.location=p;CAM.rotation_mode='QUATERNION';r=(q-p).to_track_quat('-Z','Y')@Matrix.Rotation(math.radians(roll),3,'Z').to_quaternion();CAM.rotation_quaternion=r;CAM.data.angle=math.radians(fov);CAM.data.dof.focus_distance=(Vector(foc or q)-p).length;CAM.data.dof.aperture_fstop=fs
R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SPP;C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=5;C.glossy_bounces=3;C.diffuse_bounces=2;C.transmission_bounces=1;C.caustics_reflective=C.caustics_refractive=False;C.sample_clamp_indirect=3;R.use_persistent_data=True
R.resolution_x,R.resolution_y=RW,RH;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';R.image_settings.file_format='JPEG';R.image_settings.quality=95
hash_=lambda n:(math.sin(n*127.1)*43758.5453)%1
wob=lambda t,f,o=0:math.sin(t*f*2.1+o)*.6+math.sin(t*f*3.7+o*2)*.4
def wave(t):
    for (a,p),(b,q) in zip(WK,WK[1:]):
        if a<=t<=b:return lerp(p,q,(t-a)/(b-a))
    return -1
def at(w):
    w=max(0,min(NC-1.001,w));i=int(w);f=w-i;return Vector((lerp(pos[i][0],pos[i+1][0],f),lerp(pos[i][1],pos[i+1][1],f),0)),lerp(hd[i],hd[i+1],f)
IMP=25.7
def pose(t):
    """everything that moves, at time t"""
    mem=9<=t<13;vis=16.7<=t<18.6;tw=t;shake=0
    # brother
    b=dict(x=XB,power=1,op=1,gz=(0,0));s=dict(x=XS,power=1,op=1,gz=(0,0));th0=0;W_=wave(t)
    bl=lambda a:1-.92*max(0,1-abs(t-a)/.075)
    tremble=.012*math.sin(t*46)*cl((1-W_/112)*1.4) if t<IMP and not mem else 0
    if t<3.2:s.update(gz=(.3*wob(t,1.2),.5),op=1.12*bl(1.9),sad=.5);b.update(gz=(.5*wob(t,.9),-.2),op=bl(2.4))
    elif t<9:s.update(gz=(.2,lerp(.0,-1.2,sm((t-6.4)/.7))-lerp(0,-1.8,sm((t-8.2)/.4))),op=1.1*bl(7.9),sad=.6);b.update(gz=(0,-.9))
    elif mem:
        u=t-9;j=sm((u-1.0)/.5);hop=abs(math.sin(pi*cl((u-1.0)/.5)))*.35
        s.update(x=-2.75,y=-.50,yaw=pi,k=.86,op=1.05*bl(9.7),gz=(lerp(.2,.7,j),lerp(.2,.9,j)),z=.07*abs(math.sin(u*7))*sm((u-2.1)/.2)*(1-sm((u-2.9)/.3)));b.update(x=-3.75,y=lerp(2.5,.30,j),yaw=pi-.0,z=hop,gz=(lerp(.0,-.5,sm((u-1.7)/.3)),lerp(-.6,-.5,j)),op=bl(11.9))
    elif t<16.7:s.update(op=1.1);b.update(gz=(-.9+.9*sm((t-15.9)/.3),lerp(.2,-.8,sm((t-15.9)/.3))),op=bl(15.95),sad=.3)
    elif vis:   # what happens if he just stands there
        u=(t-16.7)/1.9;a=max(0,u-.10);tb_=min(1.02,2.6*a*a*4);b.update(tip=tb_,edge=1,power=1-u*.6,op=1);dk=max(0,u-.36);s.update(x=XS+.2*sm(dk*5)+2.6*dk,z=-9.5*dk*dk*2.2,tip=min(5,.6*sm(dk*5)+6.5*dk*dk*3+4*dk),edge=1,op=1.2,power=1)
        th0=lean(tb_,XB-X0,CH,.36) if u>.1 else .9*u*8
    elif t<23.2:
        look=sm((t-18.9)/.4);s.update(gz=(0,1.1*look),op=(1.05 if t<20.6 else 1)*(1-sm((t-20.6)/.35))*bl(19.7),sad=.5);y=sm((t-21.45)/.65);b.update(gz=(0,-1.1*(1-sm((t-21.2)/.2))),op=bl(20.2)*lerp(1,.72,sm((t-22.1)/.3)),yaw=pi*y,z=.32*math.sin(pi*cl((t-21.45)/.65)),power=1+.5*sm((t-22.1)/.5),sad=-.6*sm((t-22.1)/.3))
    else:
        s.update(op=0);b.update(yaw=pi,op=.72,power=1.5,sad=-.35)
        if t<IMP:
            wd=sm((t-24.0)/.6)*.10-.0;f=cl((t-24.95)/(IMP-24.95));psi=-.0+wd*(1-f)*-1+.31*f**2.2;b.update(tip=-psi,edge=-1);th0=.42*cl((t-TH[0])/(IMP-TH[0]))**1.7
        else:
            d=t-IMP;sl=1.045*(1-math.exp(-1.35*d))/(1-math.exp(-1.35*3.2)) if d<3.2 else 1.045;psi=.31-.05*sm(d/2.5)+.035*math.exp(-3*d)*math.sin(d*30);b.update(x=XB+sl,tip=-psi,edge=-1);lo,hi=0,1.4
            pb=XB+sl-.18;p0=X0+CT/2
            for _ in range(20):
                m=(lo+hi)/2
                if p0+CH*math.sin(m)>pb-CH*math.cos(m)*math.tan(psi):hi=m
                else:lo=m
            th0=lo;fl=0
            if t<28.9:P_=1.5+1.2*math.exp(-4*d)+.35*math.sin(t*31)*math.exp(-.6*d)
            elif t<31.9:P_=1.5*(1-sm((t-29.6)/2.0))*(1 if hash_(int(t*14))>.33+.25*sm((t-29.6)/1.5) else .25) if t<31.6 else 0
            else:P_=0
            re=sm((t-37.1)/1.7);P_=max(P_,1.9*re*(1 if t>38.2 or hash_(int(t*13))>.35 else .4));b.update(sad=-.35*(1-sm((t-29.6)/1.0)),power=P_,op=.72*(1-.8*sm((t-29.8)/1.6))+.9*re)
            if t>=32.5:
                o1=sm((t-33.0)/.35);o2=sm((t-33.7)/.3);j=sm((t-36.0)/.8);s.update(op=o2,wink=(-1,o1),gz=(lerp(0,.8,sm((t-33.4)/.3))*(1-sm((t-35.6)/.4)),lerp(0,1.0,sm((t-34.0)/.4))-1.4*sm((t-36.4)/.5)*0),sad=.55*(1-sm((t-38.4)/.6)),x=XS-.0*j,tip=-.262*j,edge=-1,power=1+.5*sm((t-36.2)/.8))
                if t>38.3:s.update(op=1-sm((t-39.0)/.4)*.93,wink=None)
                elif 34.9<t<35.1:s.update(op=bl(35.0),wink=None)
    if t<IMP and not mem and not vis:s['y']=s.get('y',0)+tremble;b['y']=b.get('y',0)+tremble*.5
    BR.set(**b);SI.set(**s)
    TL=tilts(t if not vis else 26,th0)
    for i,o in enumerate(crowd):
        o.hide_render=mem;c,h=pos[i],hd[i];a=TL[i];zr=Matrix.Rotation(h,3,'Z');q=zr@Matrix.Rotation(a,3,'Y');pv=Vector((CT/2,0,0));o.location=Vector((c[0],c[1],0))+zr@pv-q@pv;o.rotation_quaternion=q.to_quaternion()
        ag=(t if not vis else 26)-TH[i];g=(1.5*math.exp(-.8*max(0,ag))+.34) if ag>0 else 0;g*=1-.85*sm((t-29)/3);n=(.05,.055,.075);o.color=(n[0]+RED[0]*g,n[1]+RED[1]*g,n[2]+RED[2]*g,1)
    p,h=at(W_ if W_>=0 else 0);RL.location=p+(Vector((1.3,-1.0,2.5)) if t<3.2 else Vector((.7,0,1.2)));RL.data.energy=(420 if not mem else 0)*(1 if t<IMP else 1.6*math.exp(-1.4*(t-IMP)))
    return W_,p,h,b,s,mem,vis
def frame(t):
    W_,p,h,b,s,mem,vis=pose(t);dv=Vector((math.cos(h),math.sin(h),0));nv=Vector((-dv.y,dv.x,0));jit=lambda a:Vector((wob(t,9)*a,wob(t,8,2)*a,wob(t,10,4)*a));mc=Vector((-1.5,0,1.4));kp,rp,kt=(-6,-7,8),(-9,7,5),(-2,0,1);ke,re_,fe=900,700,60;S.view_settings.exposure=.30
    if t<3.2:k=t/3.2;cam(Vector(key(t,[(0,(3.3,-.35,4.3)),(3.2,(2.2,-.45,3.0))],lin))+jit(.012+.02*k),key(t,[(0,(-4.6,-.72,.55)),(3.2,(-3.6,-.25,.9))],lin),50,(-2,0,1),6);fe=200
    elif t<6:k=(t-3.2)/2.8;q=p+dv*lerp(3.4,2.0,k)-nv*lerp(3.6,2.9,k);cam(q+Vector((0,0,lerp(.9,.55,k)))+jit(.03),p+dv*.4+Vector((0,0,.95)),46,p+dv*.6+Vector((0,0,1)),2.2,lerp(-5,4,k));mc=p+Vector((0,0,1));kp,rp,kt=p+Vector((-4,-7,7)),p+Vector((-6,6,5)),p
    elif t<9:cam(key(t,[(6,(1.9,-3.1,-.35)),(9,(1.5,-2.5,.35))]),key(t,[(6,(-1.35,.0,.55)),(9,(-1.25,0,.75))]),46,(XS,0,1),3.2);fe=210;mc=Vector((0,0,.4))
    elif mem:cam(key(t,[(9,(-9.6,-2.9,1.75)),(13,(-8.6,-2.4,1.5))]),(-3.1,.10,1.36),41,(-3.0,-.1,1),3.6);kp,rp,kt=(-9,-6,6),(2,4,4.5),(-3,0,1);ke,re_,fe=420,900,120;mc=Vector((-4.6,0,1.4))
    elif t<15.2:k=(t-13)/2.2;q=p+dv*1.6;cam(q+Vector((0,0,lerp(9.5,7.0,k)))-dv*2.2-nv*.8+jit(.03),q,44,q,6,lerp(12,-14,k));mc=p+Vector((0,0,2));kp,rp,kt=p+Vector((-4,-7,7)),p+Vector((-6,6,5)),p
    elif t<16.7:cam(key(t,[(15.2,(1.1,-1.35,2.15)),(16.7,(.55,-1.05,2.1))]),(XB,0,1.98),36,(XB+.2,0,1.75),2.4);fe=170
    elif vis:cam(key(t,[(16.7,(1.9,-5.2,1.3)),(18.6,(2.9,-4.6,.1))])if 0 else key(t,[(16.7,(1.6,-5.6,1.5)),(17.5,(2.0,-5.4,1.2)),(18.6,(2.7,-5.0,.2))]),key(t,[(16.7,(-1.7,0,1.1)),(17.5,(-1.3,0,.8)),(18.6,(.9,0,-1.2))]),44,(XS,0,1),5);fe=150
    elif t<21.2:cam(Vector(key(t,[(18.6,(1.75,-1.05,1.05)),(21.2,(1.25,-.75,1.12))]))+jit(.006),(-1.7,.02,1.40),42,(XS,0,1),3.2);fe=190
    elif t<23.2:cam(key(t,[(21.2,(-5.6,-3.3,1.25)),(23.2,(-4.75,-2.45,1.45))]),(-2.6,0,1.45),36,(XB,0,1.6),2.6);kp=(-7,-7,7);fe=220
    elif t<26.3:cam(Vector(key(t,[(23.2,(-3.6,-7.2,1.3)),(25.6,(-3.5,-5.4,1.35)),(26.3,(-3.4,-5.7,1.4))]))+jit(.01+.12*math.exp(-6*abs(t-IMP)) if t>=IMP else .01),key(t,[(23.2,(-3.7,0,1.25)),(25.6,(-3.4,0,1.35))]),42,(-3.3,0,1.3),4);fe=130
    elif t<29.5:cam(Vector(key(t,[(26.3,(.15,-4.5,.95)),(29.5,(-.25,-2.9,.72))]))+jit(.03*math.exp(-1.2*(t-26.3))),key(t,[(26.3,(-1.75,0,1.12)),(29.5,(-1.42,0,.86))]),42,(-1.3,0,.8),3.2);fe=170
    elif t<32.5:cam(key(t,[(29.5,(-4.0,-3.1,.62)),(32.5,(-3.6,-2.5,.75))]),key(t,[(29.5,(-2.2,0,1.32)),(32.5,(-2.0,0,1.4))]),38,(-1.95,0,1.6),2.6);kp=(-5,-7,6);ke=700;fe=150
    elif t<35.4:cam(key(t,[(32.5,(1.15,-.85,1.0)),(35.4,(.75,-.60,1.08))]),(-1.35,.02,1.12),40,(XS,0,1),2.4);fe=150
    elif t<39.6:cam(key(t,[(35.4,(1.9,-3.4,1.25)),(39.6,(1.45,-2.7,1.35))]),(-1.55,0,1.62),44,(XS,0,1),3.2);fe=150
    else:cam(key(t,[(39.6,(2.3,-3.6,2.2)),(42.5,(6.4,-3.4,8.4))],lambda x:cl(x)**1.4 if x<1 else 1),key(t,[(39.6,(-1.7,-.1,1.1)),(42.5,(-5.2,-.35,-.6))]),46,(XS,0,1),8);mc=Vector((-2,0,3));fe=130
    HUE.inputs[0].default_value=.6 if mem else 0;KEY.data.color=(1,.70,.40) if mem else (1,.25,.22) if vis else (.55,.68,1);RIM.data.color=(1,.58,.25) if mem else (1,.12,.12) if vis else (.62,.55,1)
    wm=sm((t-37.2)/2)
    KEY.data.energy=ke*.62;RIM.data.energy=re_*1.5;FILL.data.energy=fe*.42;RL.data.energy*=lerp(44,16,sm(t/3)) if t<3.2 else 1.3;aim(KEY,kp,kt);aim(RIM,rp,kt);d=(Vector(CAM.location)-mc);aim(FILL,Vector(CAM.location)+Vector((0,0,1.6)),(-1.6,0,1) if not(3.2<=t<6 or 13<=t<15.2) else p)
    mq.inputs[0].default_value=(1,.62,.25,1) if mem or wm>.5 else (.6,.7,1,1);mq.inputs[1].default_value=2.4 if mem else 1.1+1.4*wm
    for o,c,v,f in MO:o.location=mc+Vector((c[0]*3.2+.14*math.sin(t*.5*v+f),c[1]*2.6+.14*math.sin(t*.4*v+f*2),(c[2]*2.2+t*.07*v+2.2)%4.4-2.2))
    a=t-IMP;on=0<=a<3.3;sq.inputs[1].default_value=14*math.exp(-1.0*max(0,a)) if on else 0
    for j,(o,vx,vy,vz,lf) in enumerate(SK):   # burst at the hit, then sparks where he scrapes along the table
        o.hide_render=not on
        if on:
            if j<26:u=a;q=Vector((-3.35,0,1.95))+Vector((vx*1.2,vy*1.2,vz))*u+Vector((0,0,-4.9))*u*u
            else:u=(a+lf*3)%.55;q=Vector((b['x']-.15,vy*.22,.03))+Vector((-abs(vx)*.7,vy*.5,vz*.45))*u+Vector((0,0,-4.9))*u*u
            if q.z<.01 or (j<26 and u>lf):o.hide_render=True
            o.location=q
fr=[(int(round(q*FPS)),q) for q in ST] if ST else [(k,k/FPS) for k in [k for k in range(0,int(END*FPS)+2,2)]+[k for a,b in FAST for k in range(int(a*FPS)|1,int(b*FPS)+1,2)]]   # every other frame, then all frames where it moves fast
for k,t in fr:
    f=f'{OUT}/{k:05d}.jpg'
    if os.path.exists(f) and not ST:continue
    q=time.time();frame(t);R.filepath=f[:-4]+'_.jpg';bpy.ops.render.render(write_still=True);os.replace(f[:-4]+'_.jpg',f);print('F',k,round(time.time()-q,1),flush=True)
print('ALLDONE',flush=True)
