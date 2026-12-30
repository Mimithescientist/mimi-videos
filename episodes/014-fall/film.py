"""Animated 3D shots for "You're on the 75th floor". Every shot runs on the video's own clock (seconds), so it lands on the words.
python3 film.py SHOT OUTDIR [--still t1,t2..] [w h spp]   writes OUTDIR/00000.jpg, one per 1/15 s, numbered by global frame"""
import sys,os,json,time;HERE=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];SHOT,OUTD=A[:2];ST=[float(q) for q in A[A.index('--still')+1].split(',')] if '--still' in A else None
if ST:i=A.index('--still');A=A[:i]+A[i+2:]
HALF=None
if '--half' in A:i=A.index('--half');HALF=(float(A[i+1]),float(A[i+2]));A=A[:i]+A[i+3:]   # the true in-between frames, for fast motion
RW,RH,SPP=(int(q) for q in (A[2:5] or (576,1024,10)));FPS=15
src=open(HERE+'/look.py').read();sys.argv=['x','none','x'];exec(compile(src.split("if SH=='hook'")[0].replace('os.path.abspath(__file__)','HERE+"/look.py"'),'look','exec'))
import bpy
# plain-data versions of the basic shapes: quicker than operators, and safe with cached render data
_T={}
def _uv(n,m):
    if (n,m) not in _T:
        V=[(0,0,1)]+[(math.sin(pi*i/m)*math.cos(2*pi*j/n),math.sin(pi*i/m)*math.sin(2*pi*j/n),math.cos(pi*i/m)) for i in range(1,m) for j in range(n)]+[(0,0,-1)];F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,m-1) for j in range(n)]+[(1+(m-2)*n+j,len(V)-1,1+(m-2)*n+(j+1)%n) for j in range(n)];_T[n,m]=(V,F)
    return _T[n,m]
def _mk(V,F,m,loc,q=None,smooth=None,par=None,bev=0):
    me=D.meshes.new('m');me.from_pydata(V,[],F);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[bool(smooth is True or len(f)==4) for f in F])
    o=D.objects.new('m',me);o.location=loc
    if q is not None:o.rotation_mode='QUATERNION';o.rotation_quaternion=q
    if par:o.parent=par
    if bev:k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=2;k.limit_method='ANGLE'
    S.collection.objects.link(o);return o
def ball(p,sc,m,rot=(0,0,0)):
    big=max(sc);n,k=(28,16) if big>.1 else (14,8);V,F=_uv(n,k);return _mk([(a*sc[0],b*sc[1],c*sc[2]) for a,b,c in V],F,m,p,__import__('mathutils').Euler(rot).to_quaternion(),True)
def bx(x0,y0,z0,x1,y1,z1,m,bev=.015,par=None,rot=(0,0,0)):
    X,Y_,Z=abs(x1-x0)/2,abs(y1-y0)/2,abs(z1-z0)/2;V=[(a*X,b*Y_,c*Z) for a in(-1,1) for b in(-1,1) for c in(-1,1)];return _mk(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),__import__('mathutils').Euler(rot).to_quaternion(),None,par,bev)
def cyl(p,q,r,m,par=None,r2=None,seg=28):
    p,q=Vector(p),Vector(q);d=q-p;r2=r if r2 is None else r2;h=d.length;V=[(math.cos(2*pi*i/seg)*a,math.sin(2*pi*i/seg)*a,z) for a,z in((r,0),(r2,h)) for i in range(seg)];return _mk(V,[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]+[tuple(range(seg))[::-1],tuple(range(seg,2*seg))],m,p,d.to_track_quat('Z','Y'),4,par)
def torus(R_,r_,loc,rot,m,par=None,sc=(1,1,1),n=40,k=12):
    V=[((R_+r_*math.cos(2*pi*j/k))*math.cos(2*pi*i/n)*sc[0],(R_+r_*math.cos(2*pi*j/k))*math.sin(2*pi*i/n)*sc[1],r_*math.sin(2*pi*j/k)*sc[2]) for i in range(n) for j in range(k)];return _mk(V,[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)],m,loc,__import__('mathutils').Euler(rot).to_quaternion(),True,par)
import b3
b3.ball,b3.bx,b3.cyl,b3.torus=ball,bx,cyl,torus
import figure;from figure import person
rad=math.radians;cl=lambda v,a=0,b=1:max(a,min(b,v));sm=lambda v:(lambda q:q*q*(3-2*q))(cl(v));lerp=lambda a,b,u:a+(b-a)*u;mix=lambda a,b,u:tuple(lerp(p,q,u) for p,q in zip(a,b));back=lambda v:(lambda q:1+2.7*(q-1)**3+1.7*(q-1)**2)(cl(v))
wob=lambda t,k,s=0:math.sin(t*k+s)*.6+math.sin(t*k*1.73+s*2.1)*.4
def key(t,K):  # smooth keyframes: [(time, value or tuple)]
    if t<=K[0][0]:return K[0][1]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:u=sm((t-a)/(b-a));return mix(p,q,u) if isinstance(p,tuple) else lerp(p,q,u)
    return K[-1][1]
# ---------- objects that live for one frame ----------
_dyn=[]
def fresh():
    for o in _dyn:
        d=o.data if o.name in D.objects else None
        try:D.objects.remove(o,do_unlink=True)
        except ReferenceError:continue
        if d and d.users==0:{'MESH':D.meshes,'CURVE':D.curves}.get(getattr(d,'rna_type',None) and ('MESH' if isinstance(d,bpy.types.Mesh) else 'CURVE' if isinstance(d,bpy.types.Curve) else 'L'),D.lights).remove(d)
    _dyn.clear()
class live:
    def __enter__(s):s.b=set(D.objects)
    def __exit__(s,*a):_dyn.extend(o for o in D.objects if o not in s.b)
def bits(segs,r,m,par=None):  # many short streaks as one object
    c=D.curves.new('b','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=1
    for a,b in segs:
        s=c.splines.new('POLY');s.points.add(1);s.points[0].co=(*a,1);s.points[1].co=(*b,1);s.points[1].radius=.35
    o=link(D.objects.new('b',c));c.materials.append(m)
    if par:o.parent=par
    return o
def hotmetal(c=[]):   # lit like real metal, with a faint heat glow (pure glow looked like a flat sticker)
    if not c:
        m=plain('hotm',(.95,.20,.04),.32,.6);q=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
        q.inputs['Emission Color'].default_value=(1,.14,.02,1);q.inputs['Emission Strength'].default_value=.22;c.append(m)
    return c[0]
SP1,SP2=glow('sp',(1,.50,.12),60),glow('sp2',(1,.85,.5),110)
def sparks(p,t,n=70,spread=1.6,dirv=(0,-.5,.6),sd=1,g=6,k=1,rate=2.2):
    q=random.Random(sd);A_,B_=[],[];p=Vector(p);dv=Vector(dirv)
    for i in range(n):
        u=(t*rate*q.uniform(.8,1.3)+q.random())%1;v=Vector((q.gauss(0,1),q.gauss(0,.8),q.gauss(0,1)))*spread+dv*q.uniform(1,3.4);T=u*.42;a=p+v*T+Vector((0,0,-g*T*T));d=(v+Vector((0,0,-2*g*T)))*.028*(1.1-u);(A_ if q.random()<.35 else B_).append((a,a+d))
    if A_:bits(A_,.011*k,SP2)
    if B_:bits(B_,.009*k,SP1)
    ball(p,(.05*k,.05*k,.05*k),SP2)
_cam=D.cameras.new('c');CO=link(D.objects.new('c',_cam));S.camera=CO;_cam.sensor_fit='VERTICAL';_cam.sensor_height=36;_cam.clip_end=600
def cam(loc,to,lens=31,roll=0,f=None,focus=None):
    CO.location=loc;q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y');CO.rotation_euler=(q@Matrix.Rotation(rad(roll),3,'Z').to_quaternion()).to_euler();_cam.lens=lens;_cam.dof.use_dof=bool(f)
    if f:_cam.dof.aperture_fstop=f;_cam.dof.focus_distance=focus or (Vector(to)-Vector(loc)).length
def world(c,k):
    W=D.worlds.new('w');S.world=W;W.use_nodes=True;b=W.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=k
EXP=[.25]
# ---------- the shaft and the cab ----------
def shaft(warm=False):
    mv=empty()
    for s in(-1,1):
        for i in range(36):bx(s*3.0-.12*(s<0),-3,-24+i*1.5,s*3.0+.12*(s>0),3.2,-24+i*1.5+1.46,conc,0,mv)
        cyl((s*2.62,0,-26),(s*2.62,0,32),.075,steel,mv);bx(s*2.62+.05*s,-.25,-26,s*2.95,.25,32,dark,0,mv)
        for i in range(12):bx(s*2.70,-.36,-24+i*4.5,s*2.98,.36,-23.6+i*4.5,steel,0,mv)
    for i in range(24):bx(-3,3.1,-24+i*2.25,3,3.3,-24+i*2.25+2.2,conc,0,mv)
    c=(1,.62,.26) if warm else (1,.12,.05);red=glow('red',c,22 if not warm else 14)
    for i in range(6):
        for a,b in((-2.95,-2.2),(2.2,2.95)):bx(a,2.95,-24+i*9,b,3.05,-24+i*9+.18,red,0,mv)
        light('POINT',(0,2.2,-24+i*9),150,c,.4).parent=mv
    return mv
def slide(mv,z,dz):  # move with real motion blur, wrapped so the shaft never ends
    f=S.frame_current;z%=9;mv.animation_data_clear();mv.location=(0,0,z);mv.keyframe_insert('location',frame=f);mv.location=(0,0,z+dz);mv.keyframe_insert('location',frame=f+1)
    a=mv.animation_data.action;fc=a.layers[0].strips[0].channelbags[0].fcurves if hasattr(a,'layers') and len(a.layers) else a.fcurves
    for q in fc:
        for k in q.keyframe_points:k.interpolation='LINEAR'
def travel(v,t0,t,n=60):  # integrate a speed curve
    h=(t-t0)/n;return sum(v(t0+(i+.5)*h) for i in range(n))*h if t>t0 else 0
FALLV=34
def floater(e,t,g=1,face=-68):  # weightless
    k=t*1.15;person((-.15+.12*wob(k,1.3),-.5+.1*wob(k,1.1,2),1.05+.22*wob(k,1.7,1)),(rad(8+10*wob(k,1.2)),rad(-24+9*wob(k,1.0,3)),rad(face+12*wob(k,.8,1))),e,mouth=.75+.25*wob(k,2.6),fear=1,gripR=0,gripL=0,blink=1 if (t+.35)%2.6<.10 else 0,gaze=(.3*wob(k,1.7),.2+.3*wob(k,1.3,1)),head=(.1*wob(k,2.2),.10+.12*wob(k,1.9,2),.2*wob(k,1.5)),
      armR=((.10+.1*wob(k,3.1),-.62,2.45+.12*wob(k,3.4,1)),(.28+.22*wob(k,3.3,2),-.80-.1*wob(k,2.2),2.95+.22*wob(k,3.6))),armL=((-.10,.66,2.30+.14*wob(k,3.0,4)),(.10+.2*wob(k,3.5,1),.98,2.72+.28*wob(k,3.2,3))),
      legR=((.42+.1*wob(k,2.7),-.16,1.05+.05*wob(k,2.7,1)),(.18+.22*wob(k,2.7,2),-.24,.45+.08*wob(k,2.7))),legL=((.16-.12*wob(k,2.7),.18,.82),(-.28-.2*wob(k,2.7,2),.28,.38+.08*wob(k,2.7,3))),**YOU)
def loose(e,t,drop=None):  # phone, cup and coffee. drop = seconds since the stop
    d=0 if drop is None else drop;f=lambda z,lo:max(lo,z-14*d*d)
    a=empty((1.03+.1*wob(t,1.1),-1.0,f(3.15+.18*wob(t,1.3,2),.05)),(.3+t*.9 if not d else 0,.5+t*.7 if not d else 1.57,.2),e);bx(-.11,-.02,-.205,.11,.02,.205,plain('ph',(.02,.02,.025),.2),.03,a);bx(-.095,-.04,-.175,.095,-.02,.175,glow('sc',(.35,.6,1),3),0,a)
    cp=empty((-1.62+.06*wob(t,1.2,1),-.5,f(3.55+.18*wob(t,1.1),.14)),(.4+t*.8 if not d else 1.57,1.0+t*.5 if not d else 0,.2),e);cyl((0,0,0),(0,0,.42),.11,plain('cup',(.85,.83,.78),.5),cp,r2=.145)
    q=random.Random(4);cf=plain('cof',(.13,.055,.02),.08)
    for i in range(18):
        r=q.uniform(.015,.06);z=3.2+q.uniform(-.1,.75)+.12*wob(t,1.4,i);z=f(z,.012);fl=z<.02;ball((-1.25+q.uniform(-.1,.95)+.1*wob(t,.9,i*2),(-.05 if not d else -.9)+q.uniform(-.25,.25),z+(.46 if not fl else 0)),(r*(3 if fl else 1),r*(3 if fl else 1),r*(.3 if fl else 1+.25*wob(t,5,i))),cf).parent=e
def cabset(style='now',cut=True):
    mv=shaft(style!='now');e=empty();cab(e,style=style)
    if not cut:
        for i in range(6):rope([(-.5+i*.2,0,5.3),(-.5+i*.2,0,34)],.05,wire,par=e,strands=4)
    light('AREA',(0,-1.6,3.9),70,(.92,.96,1) if style=='now' else (1,.80,.55),1.6,(0,0,1.4)).parent=e;light('AREA',(-3,-8,1),190,(.5,.65,1),3,(0,0,2));light('AREA',(-.6,-4.2,2.0),55,(1,.90,.80),1.2,(-.2,0,2.7)).parent=e;light('POINT',(0,-.5,-1.6),50,(1,.35,.15) if style=='now' else (1,.7,.4),.4);world((.05,.07,.12),.5);return mv,e
def tail(e,t):  # the snapped cables whipping above the roof
    for i in range(4):rope([(-.24+i*.16,0,5.3),(-.3+i*.2+.1*wob(t,7,i),0,6.2),(-.9+i*.55+.3*wob(t,6,i*2),-.4,7.3),(-.7+i*.7+.6*wob(t,5,i*3),-.9+i*.3,8.4+i*.2)],.055,wire,par=e,strands=4)
def shoes(e,g,t):  # brake blocks under the floor biting the rails. g 0-1
    for s in(-1,1):
        for k in(-1,1):bx(s*2.62-.15,k*(.34-.21*g)-.10,-1.02,s*2.62+.15,k*(.34-.21*g)+.10,-.48,hotmetal() if g>.9 else brass,.02,e)
class cabshot:
    def __init__(s):s.mv,s.e=cabset('old' if SHOT=='woman' else 'now',SHOT!='fast')
    def frame(s,t):
        e=s.e
        if SHOT=='hook':
            z=t*FALLV;e.rotation_euler=(rad(1.5*wob(t,2.3)),rad(5+2.2*wob(t,1.9)),0);slide(s.mv,z,FALLV/FPS);floater(e,t);loose(e,t);tail(e,t);cam(key(t,[(0,(.75,-5.0,.55)),(1.5,(.55,-5.6,.1)),(2.6,(-.4,-7.6,-1.1)),(4.0,(-1.0,-7.2,-.6)),(5.2,(-.75,-4.4,1.7)),(7.1,(-.35,-4.0,1.8))]),key(t,[(0,(-.12,-.3,2.95)),(1.5,(-.1,-.2,2.9)),(2.6,(0,0,2.7)),(4,(0,0,2.7)),(5.2,(-.42,-.4,2.95)),(7.1,(-.40,-.4,3.0))]),key(t,[(0,33.),(1.5,32.),(2.6,31.),(4,31.),(5.2,34.),(7.1,34.)]),-5+3*wob(t,.9))
        if SHOT=='fast':
            v=lambda q:lerp(5,40,sm((q-29.6)/2.2));slide(s.mv,travel(v,28.8,t),v(t)/FPS);k=sm((t-30.3)/1.2);e.rotation_euler=(0,rad(.8*k*wob(t,9)),0)
            q=k*wob(t,8.5)*.03;pr=person((-.15,.35,0),(0,0,rad(-72)),e,head=(.10*q,lerp(.30,-.12,k)+q,lerp(.10,.30*wob(t,1.6),k)),mouth=.5*k,fear=k,blink=1 if 29.35<t<29.47 else 0,gaze=(.5*k*wob(t,2.2),.5*k),lean=-.03*k,armR=(mix((-.06,-.35,1.80),(.02,-.52,1.92),k),mix((.10,-.31,1.42),(.10,-.86,1.72+q),k)),armL=(mix((.04,.36,1.80),(.04,.40,1.86),k),mix((.38,.14,1.98),(.30,.34,2.12+q),k)),gripR=lerp(.35,.0,k),gripL=.75,legR=((.05+.12*k,-.13-.05*k,.78),(.02,-.14-.12*k,.13)),legL=((.05+.12*k,.13+.05*k,.78),(-.04,.14+.12*k,.13)),**YOU)
            h_=empty(mix((.50,.10,2.10),(.42,.27,2.26),k),(0,rad(-28),0),pr);bx(-.02,-.10,-.17,.02,.10,.17,plain('ph',(.02,.02,.025),.2),.02,h_);bx(-.028,-.085,-.15,-.018,.085,.15,glow('sc',(.35,.6,1),3),0,h_);cam(key(t,[(28.9,(-.9,-6.0,2.0)),(30.4,(-.8,-6.3,1.2)),(32.4,(-.5,-6.6,-.6))]),key(t,[(28.9,(0,.2,2.35)),(30.4,(0,.1,2.5)),(32.4,(0,0,2.6))]),31,3*k+1.5*wob(t,1.2))
        if SHOT=='jaws':   # 36.65-38: the blocks grab the rail
            g=sm((t-36.78)/.14);v=lambda q:lerp(38,0,sm((q-36.85)/.95));slide(s.mv,travel(v,36.5,t),v(t)/FPS);shoes(e,g,t);tail(e,t);hot=g*(v(t)>1);person((-.1,.3,0),(0,0,rad(-75)),e,**YOU)
            if hot:sparks((2.62,-.2,-.5),t,150,2.0,(-.4,-1.0,2.2),3,k=1.5);light('POINT',(2.2,-1.0,-.7),38,(1,.55,.2),.1)
            cam(key(t,[(36.6,(1.0,-3.9,-1.7)),(38.1,(1.35,-3.3,-1.35))]),(2.35,0,-.65),30,-6)
        if SHOT=='stop':
            v=lambda q:FALLV*(1-sm((q-72.82)/.75));V=v(t);slide(s.mv,travel(v,69,t),V/FPS);g=sm((t-72.70)/.12);w=1-sm((t-72.9)/.5);sh=math.exp(-max(0,t-73.5)*5)*(t>73.5);e.rotation_euler=(0,rad((5+2.2*wob(t,1.9))*w),0);e.location=(0,0,.10*math.sin((t-73.5)*26)*sh)
            shoes(e,g,t)
            if g>.5 and V>.5:
                for q in(-1,1):sparks((q*2.62,-.2,-.45),t,80,2.0,(-q*.5,-.9,2.2),3+q,k=1.4)
                light('POINT',(0,-2.6,-.9),260,(1,.5,.18),.3)
            st=t-73.05
            if st<0:floater(e,t);loose(e,t)
            else:
                f=sm(st/.38);c=math.exp(-max(0,st-.38)*3.2)*(st>.3);r=sm((st-.9)/.9);bk=.42*c;br=.012*math.sin((t-74)*7)*r;person((-.15,-.4,lerp(1.05,0,f)-bk*.55),(0,rad(lerp(-24,0,f)),rad(-72)),e,mouth=max(0,1-1.0*sm((st-1.2)/.5)),fear=1-r,smile=.8*sm((st-1.5)/.6),blink=1 if 1.0<st<1.16 or 1.9<st<2.0 else 0,head=(0,-.1+.35*c+.10*r,.18*wob(st,1.2)*r),lean=.25*c+br,gripR=lerp(0,.25,r),gripL=lerp(0,.35,r),armR=(mix((.05,-.55,2.0+.35*(1-f)),(.10,-.43,1.84),r),mix((.35+.1*c,-.72,2.1),(.27,-.06,2.02+br),r)),armL=(mix((-.05,.52,1.95),(-.06,.34,1.80),r),mix((.22,.86,1.75),(.08,.31,1.42),r)),legR=((.12+.38*c,-.15,.80+.10*c),(.02,-.17,.13+bk*.55)),legL=((.12+.38*c,.15,.80+.10*c),(-.06,.17,.13+bk*.55)),**YOU);loose(e,t,st)
            cam(key(t,[(69,(-1.2,-8.0,-1.3)),(72.6,(.9,-7.8,-1.6)),(73.6,(.5,-6.6,.4)),(75.7,(.15,-3.9,2.3))]),key(t,[(69,(0,0,2.7)),(72.6,(0,0,2.0)),(73.6,(0,0,2.1)),(75.7,(-.12,-.3,2.42))]),31,lerp(-5,0,sm((t-73)/.8))+3*wob(t,.9)*w)
        if SHOT=='woman':
            fall=59.28;v=lambda q:0 if q<fall else min(46,30*(q-fall)+3);V=v(t);slide(s.mv,travel(v,56,t),V/FPS);k=sm((t-fall)/.5);e.rotation_euler=(0,rad((1.2+3*k)*wob(t,1.6+k)),0);tail(e,t);lo=.55*k+.12*wob(t,1.6)*k
            up_=sm((t-57.0)/.7);nv=.012*wob(t,6)
            person((.1,.55,lo),(rad(7*k*wob(t,1.3)),rad(-14*k),rad(-86)),e,mouth=k,fear=max(.45+.35*up_,k),blink=1 if 57.75<t<57.87 else 0,gaze=(.4*wob(t,1.9)*(1-k),.6*up_),longhair=True,hair=(.10,.035,.015),top=(.30,.035,.045),legs=(.035,.03,.045),shoes=(.02,.02,.022),skin=(.60,.36,.26),head=(0,.06-.26*up_*(1-k)-.12*k,.10+.22*wob(t,1.1)),gripR=lerp(.5,0,k),gripL=lerp(.5,0,k),
              armR=(mix((.03,-.36,1.78),(.02,-.58,2.36+.1*wob(t,3)),k),mix((.27,-.05,1.66+nv),(.20,-.82,2.82+.15*wob(t,3.4)),k)),armL=(mix((.03,.36,1.78),(.02,.60,2.25+.1*wob(t,3,2)),k),mix((.28,.05,1.70+nv),(.24,.92,2.62+.18*wob(t,3.2,1)),k)),legR=((.06+.26*k,-.12,.79+.16*k),(-.02-.05*k,-.13-.04*k,.13+.22*k)),legL=((.06+.05*k,.12,.79),(-.04-.42*k*(.6+.4*wob(t,2.4)),.13,.13+.14*k)))
            cam(key(t,[(56.3,(-.6,-5.4,2.1)),(59.2,(-.15,-3.7,2.35)),(59.8,(.5,-6.2,.2)),(62,(-.3,-5.4,-.1))]),key(t,[(56.3,(.05,0,2.3)),(59.2,(.1,.4,2.5)),(59.8,(.1,0,2.6)),(62,(.1,0,2.85))]),31,4*k*wob(t,1.3))
# ---------- 1850: one rope ----------
class hoist:
    def __init__(s):
        bk=brick('hb',(.20,.075,.045),(.31,.125,.07),(.12,.10,.09),.42,.15);bx(-14,3.2,-14,14,3.6,26,bk,0)
        for z in(-6,1.4,8.8,16.2):
            for a,b in((-14,-3),(3,14)):bx(a,-.5,z-.4,b,3.2,z,oakh,.03);[bx(a+i*(b-a)/9,-.55,z-.85,a+i*(b-a)/9+.25,3.2,z-.4,oak,.02) for i in range(9)]
            q=random.Random(int(z*3)+40)
            for i in range(4):
                x=(-1 if i%2 else 1)*q.uniform(4,7.5);w_=q.uniform(.5,.9);bx(x-w_,.9,z,x+w_,2.4,z+w_*1.7,oakh,.03);bx(x-w_-.03,.86,z+.12,x+w_+.03,.92,z+.3,oak,.01)
            for sx in(-1,1):light('POINT',(sx*3.6,-.1,z+2.6),190,(1,.55,.22),.12);ball((sx*3.6,.2,z+2.6),(.07,.07,.13),glow('lm3',(1,.42,.10),6));cyl((sx*3.6,.2,z+2.86),(sx*3.6,.2,z+3.02),.17,dark,None,.05);cyl((sx*3.6,.2,z+2.30),(sx*3.6,.2,z+2.38),.15,dark);cyl((sx*3.6,.2,z+3.0),(sx*3.6,.2,z+6.4),.018,dark);[cyl((sx*3.6+math.cos(a)*.13,.2+math.sin(a)*.13,z+2.36),(sx*3.6+math.cos(a)*.13,.2+math.sin(a)*.13,z+2.88),.012,dark) for a in(.8,2.36,3.93,5.5)]
        for sx in(-1,1):bx(sx*2.5-.17,-.2,-14,sx*2.5+.17,.2,26,oak,.03)
        light('AREA',(-5,-8,13),520,(.62,.74,1),3,(0,0,6));light('AREA',(5,-8,4),300,(1,.7,.42),4,(0,0,5));world((.08,.09,.14),.5)
        s.e=empty();bx(-2.2,-1.2,-.22,2.2,1.4,0,oakh,.03,s.e);[bx(-2.2+i*.55,-1.22,0,-2.2+i*.55+.53,1.4,.07,oakh,.012,s.e) for i in range(8)]
        for sx in(-1,1):bx(sx*2.1-.1,-.1,0,sx*2.1+.1,.12,4.3,oak,.02,s.e)
        bx(-2.2,-.12,4.2,2.2,.14,4.45,oakh,.03,s.e);bx(-1.75,.2,.07,-.75,1.2,1.0,oakh,.03,s.e);bx(-1.5,.3,1.0,-.85,1.0,1.55,oak,.03,s.e);cyl((0,0,4.45),(0,0,4.7),.12,dark,s.e)
    def frame(s,t):
        B=11.02;z=lerp(3.6,5.6,sm((t-7)/4.6)) if t<B else 5.42;d=max(0,t-B);z-=13*d*d;e=s.e;e.location=(0,0,z);e.rotation_euler=(0,rad(.6*wob(t,2)+(9*sm(d/.6))),0);k=sm(d/.18);ht=(.02,.02,.022)
        person((.55,.1,.07+.5*k),(0,0,rad(-80)),e,long=True,top=(.06,.09,.17),legs=(.07,.05,.04),hat=None if d>.1 else ht,mouth=k,fear=max(k,.7*sm((t-10.3)/.4)),gaze=(0,.8*sm((t-9.6)/.5)*(1-k)),blink=1 if 8.6<t<8.72 else 0,gripR=.35*(1-k),gripL=.35*(1-k),flare=.6*k,scarf=(.38,.06,.05),head=(0,-.15*(1-k)*sm((t-9.6)/.6)-.4*k,.25*wob(t,.9)*(1-k)),armR=((lerp(-.1,.1,k),lerp(-.31,-.6,k),lerp(1.78,2.5,k)),(lerp(.05,.3,k),lerp(-.33,-.8,k),lerp(1.38,3.0,k))),armL=((lerp(-.1,-.1,k),lerp(.31,.62,k),lerp(1.78,2.45,k)),(lerp(.05,.1,k),lerp(.33,.95,k),lerp(1.38,2.9,k))))
        f=sm((t-10.2)/.8)
        if t<B:
            rope([(0,0,z+4.6),(0,0,z+6.2),(0,0,24)],.085*(1-.25*f),rp)
            for i in range(int(9*f)):q=random.Random(i);a=q.uniform(0,6.28);b=Vector((0,0,z+6.3+q.uniform(-.3,.3)));tube([b,b+Vector((math.cos(a)*.16,math.sin(a)*.16,.05)),b+Vector((math.cos(a)*.3,math.sin(a)*.3,q.uniform(-.25,.2)))],[.02,.014,.006],rp)
        else:
            u=min(1,d*2.2);rope([(0,0,24),(.2*wob(t,5),0,18),(.7*wob(t,6)*math.exp(-d),0,14+u*2),(.9*wob(t,7,1)*math.exp(-d*.8),-.1,12.2+u*3)],.07,rp);rope([(0,0,z+4.6),(.25,-.1,z+5.6+d*2),(-.35+.3*wob(t,8),-.2,z+6.3+d*4)],.07,rp)
            hz=9.0+1.2*math.sin(min(1.57,d*2.2))-max(0,d-.7)*2.3;h=empty((.55+.55*math.sin(d*2.6),-.2,hz),(.5*math.sin(d*2.6+1),.5*math.cos(d*2.6),d*2));f_=plain('felt',ht,r=.95,nb=.3,ns=50);cyl((0,0,0),(0,0,.018),.262,f_,h);cyl((0,0,.01),(-.012,0,.27),.160,f_,h,r2=.168)
        c=sm((t-B-.05)/.8);cam(key(t,[(7,(-1.7,-8.6,5.6)),(9.6,(-.6,-6.8,7.2)),(10.9,(-.4,-6.9,10.0)),(11.3,(-.6,-9.8,8.8)),(13.5,(-.4,-10.8,7.6))]),key(t,[(7,(0,0,5.6)),(9.6,(.1,0,7.7)),(10.9,(0,0,10.6)),(11.3,(0,0,8.2)),(13.5,(.1,0,7.2))]),30,1.5*wob(t,.7))
# ---------- the spring on the roof ----------
def posts():
    for s in(-1,1):
        bx(s*2.55-.3,-.3,-8,s*2.55+.3,.3,14,oak,.03);bx(s*2.2-.06,-.2,-8,s*2.2+.06,.2,14,grease,.01)
        for i in range(44):
            z=-7.8+i*.5;me=D.meshes.new('t');V=[(-s*1.86,-.18,z),(-s*2.16,-.18,z),(-s*2.16,-.18,z+.38),(-s*1.86,.18,z),(-s*2.16,.18,z),(-s*2.16,.18,z+.38)];me.from_pydata(V,[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);me.materials.append(grease);link(D.objects.new('t',me))
class spring:
    def __init__(s):
        posts();s.e=empty();bx(-1.75,-.35,-.35,1.75,.35,0,oakh,.03,s.e);[bx(q*1.6-.12,-.2,-6,q*1.6+.12,.2,-.3,oak,.02,s.e) for q in(-1,1)];bx(-1.75,-1.5,-6.2,1.75,1.5,-6,oakh,.03,s.e);bx(-.35,-.42,0,.35,.42,.12,dark,.02,s.e)
        bx(-20,6.5,-14,20,6.9,24,brick('bb',(.20,.085,.055),(.30,.13,.08),(.12,.10,.09),.62,.22),0);light('AREA',(-5,-6,6),420,(1,.78,.52),2.5,(0,0,.6));light('AREA',(5,-4,-2),170,(.45,.62,1),2,(0,0,.4));light('AREA',(0,5,5),260,(1,.6,.32),3,(0,0,1));light('POINT',(3.5,6,3),160,(1,.55,.25),.4);light('POINT',(-4,6,-3),130,(1,.55,.25),.4);world((.05,.06,.09),.6)
    def frame(s,t):
        on=back((t-13.95)/.4);cut=t-16.12;rl=sm(cut/.13) if cut>0 else 0;osc=math.exp(-max(0,cut)*6)*math.sin(max(0,cut)*40)*.12;z=0-(3.2*max(0,cut-.1)**2 if cut>.1 else 0);z=max(-.42,z);s.e.location=(0,0,z);up=(1-on)*4;H=lerp(1.02,.30,rl)+osc
        for k in range(4):
            w_=1.52-.30*k+(.10*rl);h=H-.08*k;tube([(-w_,0,.26+up),(-w_*.55,0,.26+(h-.26)*.72+up),(0,0,h+up),(w_*.55,0,.26+(h-.26)*.72+up),(w_,0,.26+up)],[.045,.06,.07,.06,.045],steel).parent=s.e
        cyl((0,-.2,H-.12+up),(0,.2,H-.12+up),.10,brass,s.e)
        for q in(-1,1):  # the teeth
            pv=empty((q*(1.36+.20*rl),0,.18+up),(0,0,0),s.e);bx(-.32,-.13,-.10,.26,.13,.10,steel,.02,pv);me=D.meshes.new('p');me.from_pydata([(q*.24,-.13,-.10),(q*.52,-.13,.10),(q*.24,-.13,.10),(q*.24,.13,-.10),(q*.52,.13,.10),(q*.24,.13,.10)],[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);me.materials.append(steel);o=link(D.objects.new('p',me));o.parent=pv
        if cut<0:rope([(0,0,H+z-.05+up),(0,0,6),(0,0,16)],.085,rp)
        else:dr=sm(cut/.55);rope([(0,0,H+z),(.12,-.1,H+z+.9-.6*dr),(.5+.2*wob(t,7),-.25,H+z+2.0-1.75*dr),(1.0,-.35,H+z+3.0-2.85*dr),(1.5,-.45,H+z+3.6-3.7*dr)],.08,rp);rope([(.0,0,16),(.3*wob(t,8),0,8+cut*4),(.5*wob(t,9),0,5+cut*9)],.08,rp)
        cam(key(t,[(13.4,(-1.6,-7.6,3.0)),(15.2,(-.6,-6.7,1.9)),(17,(.5,-6.0,1.3))]),key(t,[(13.4,(0,0,1.7)),(15.2,(0,0,.75)),(17,(.15,0,.35))]),30,2*wob(t,.8))
class teeth:   # the moment it bites
    def __init__(s):
        bx(.35,-.45,-9,1.7,.6,10,oak,.04);bx(.10,-.32,-9,.36,.34,10,grease,.015)
        for i in range(30):
            z=-8.7+i*.62;me=D.meshes.new('t');me.from_pydata([(-.38,-.3,z+.50),(.12,-.3,z),(.12,-.3,z+.50),(-.38,.32,z+.50),(.12,.32,z),(.12,.32,z+.50)],[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);me.materials.append(grease);link(D.objects.new('t',me))
        s.e=e=empty();bx(-5,-.5,-.95,-.62,.7,-.45,oakh,.04,e);bx(-1.0,-.34,-1.0,-.60,.4,1.7,oak,.03,e);[bx(-1.15,y,-.35,-.45,y+.05,.35,dark,.02,e) for y in(-.40,.36)]
        for k in range(4):tube([(-5,0,1.75+k*.13),(-3.2+k*.25,0,1.9+k*.12),(-1.5+k*.12,0,1.35+k*.11),(-1.02,0,.85+k*.09)],[.075,.075,.075,.07],steel).parent=e
        cyl((-1.05,-.2,.86),(-1.05,.2,.86),.10,brass,e);cyl((-1.05,0,.86),(-1.1,0,.1),.055,steel,e);light('AREA',(-4,-5,5),260,(1,.74,.48),2.5,(-.5,0,.4));light('AREA',(4,-4,-2),130,(.45,.62,1),2,(0,0,.4));light('AREA',(-2,4,3),150,(.6,.75,1),2,(0,0,.5));world((.05,.06,.09),.6)
        bx(-20,5.2,-14,20,5.6,20,brick('tb',(.20,.085,.055),(.30,.13,.08),(.12,.10,.09),.62,.22),0);light('AREA',(-3.5,1.5,4),260,(1,.62,.32),2,(-3,5,-1));light('AREA',(-2.6,-3.5,-.8),110,(1,.8,.55),1.2,(.1,0,.3))
    def frame(s,t):
        H=17.62;d=t-H;z=.30+max(0,-d)*5.2 if d<0 else .30+.09*math.exp(-d*7)*math.cos(d*38);s.e.location=(0,0,z);a=lerp(38,0,sm((t-16.95)/.45));pv=empty((-.82,0,z),(0,rad(a),0));bx(-.35,-.2,-.13,.66,.22,.13,steel,.03,pv);cyl((0,-.48,0),(0,.48,0),.14,brass,pv)
        me=D.meshes.new('p');me.from_pydata([(.6,-.2,-.13),(1.0,-.2,.12),(.6,-.2,.22),(.6,.22,-.13),(1.0,.22,.12),(.6,.22,.22)],[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);me.materials.append(steel);o=link(D.objects.new('p',me));o.parent=pv
        k=math.exp(-max(0,d)*1.7) if d>0 else 0
        if k>.08:sparks((-.02,-.3,z+.10),d*.8+.05,int(170*k),1.5+1.2*k,(-.8,-.6,1.2),5,k=1.15,rate=1.6);light('POINT',(-.1,-.9,z+.2),90*k,(1,.55,.2),.1)
        cam(key(t,[(16.6,(-2.9,-6.0,2.0)),(17.6,(-2.4,-6.2,1.3)),(20.5,(-1.9,-5.2,.9))]),key(t,[(16.6,(-.4,0,1.1)),(17.6,(-.45,0,.5)),(20.5,(-.4,0,.42))]),42,4,1.8,6.4 if t<18 else None)
# ---------- 1854: the hall ----------
def cloudy():
    m=D.materials.new('cloudy');m.use_nodes=True;t=m.node_tree;t.nodes.clear();tc=N(t,'TexCoord');mp=N(t,'Mapping');mp.inputs['Scale'].default_value=(.05,.05,.12);no=N(t,'TexNoise',Scale=1.6,Detail=8);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],no.inputs['Vector']);c=ramp(t,no.outputs[0],[(.34,(.10,.16,.30)),(.52,(.42,.34,.30)),(.70,(1,.62,.28))]);e=N(t,'Emission',Strength=.62);t.links.new(c.outputs[0],e.inputs[0]);o=N(t,'OutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
class hall:
    def __init__(s):
        fr=plain('fr',(.12,.17,.17),.45,.7,nb=.1);bx(-40,30,-6,40,30.2,40,cloudy(),0);bx(-40,-20,30,40,34,30.2,cloudy(),0);[bx(-25+i*3-.07,-20,29.6,-25+i*3+.07,30,29.8,fr,0) for i in range(18)];[bx(-30,-20+i*3-.07,29.6,30,-20+i*3+.07,29.8,fr,0) for i in range(17)]
        for i in range(18):bx(-25+i*3-.07,22,-4,-25+i*3+.07,22.3,32,fr,0)
        for i in range(14):bx(-30,22,-2+i*2.4,30,22.3,-1.86+i*2.4,fr,0)
        for d in(3,9,15,21):
            for q in(-1,1):bx(q*8.5-.28,d-.28,-4,q*8.5+.28,d+.28,12,fr,.03);bx(q*8.5-.42,d-.42,-4,q*8.5+.42,d+.42,-2.9,fr,.03);bx(q*8.5-.42,d-.42,11.4,q*8.5+.42,d+.42,11.9,fr,.03)
            for R_,r in((8.5,.24),(7.4,.11)):tube([(R_*math.cos(a),d,11.5+(R_-1)*math.sin(a)) for a in [pi*i/16 for i in range(17)]],r,fr)
            for i in range(1,16):a=pi*i/16;tube([(8.5*math.cos(a),d,11.5+7.5*math.sin(a)),(7.4*math.cos(a+.06),d,11.5+6.4*math.sin(a+.06))],.05,fr)
        for q in(-1,1):  # balconies with people and lamps
            bx(q*7.4,2,4.5,q*13,24,4.8,oakh,.02);bx(q*7.4-.05,2,5.8,q*7.4+.05,24,5.92,brass,0)
            for i in range(40):cyl((q*7.4,2+i*.55,4.8),(q*7.4,2+i*.55,5.85),.028,dark,seg=8)
            for i in range(9):s.body(q*(8.2+.4*(i%2)),3+i*2.2,4.8,i+q*20)
            for d in(3,9,15):ball((q*7.7,d,8.2),(.24,.24,.24),glow('gas',(1,.70,.36),12));light('POINT',(q*6.9,d-.5,8.0),190,(1,.66,.34),.25)
        for i,c in enumerate([(.45,.06,.05),(.62,.45,.10),(.07,.16,.32),(.45,.06,.05),(.62,.45,.10)]):bx(-6.6+i*3,12,9.6,-5.6+i*3,12.05,13,plain(f'bn{i}',c,.9,nb=.3),.02)
        for q in(-1,1):
            bx(q*2.2-.2,-.2,-4,q*2.2+.2,.2,13,oak,.03);bx(q*2.0-.05,-.12,-4,q*2.0+.05,.12,13,dark,0)
            for i in range(56):bx(q*1.92-.06,-.12,-3.9+i*.3,q*1.92+.06,.12,-3.77+i*.3,dark,0)
        bx(-3,-.35,12.7,4.4,.35,13.2,oakh,.04)
        for X in(0,3.1):cyl((X,-.25,12.35),(X,.25,12.35),.40,dark);cyl((X,-.3,12.35),(X,.3,12.35),.08,brass)
        s.e=e=empty();bx(-1.75,-1.3,-.28,1.75,1.3,-.08,oakh,.03,e);[bx(-1.75,-1.3+i*.372,-.08,1.75,-1.3+i*.372+.35,0,oakh,.012,e) for i in range(7)]
        for q in(-1,1):bx(q*1.66-.09,-.12,-.28,q*1.66+.09,.12,4.0,oak,.02,e)
        bx(-1.75,-.14,3.8,1.75,.14,4.05,oakh,.03,e)
        bx(2.6,-1.0,8.55,5.6,1.0,8.65,oakh,.02);[bx(X-.1,y-.1,-4,X+.1,y+.1,8.6,oak,.02) for X in(2.75,5.4) for y in(-.85,.85)]
        q=random.Random(5)
        for r in range(6):
            for i in range(13):
                x=-6.6+i*1.1+q.uniform(-.25,.25);y=-6.8+r*1.35+q.uniform(-.2,.2)
                if not(y>-1.6 and abs(x)<2.9):s.body(x,y,-4+q.uniform(-.12,.12),q.randrange(9999))
        bx(-30,-20,-4.2,30,30,-4,plain('fl',(.16,.12,.09),.6,nb=.3),0);light('SUN',(9,14,26),4.4,(1,.82,.55),to=(0,0,4),ang=.03);light('AREA',(-6,-9,9),1300,(1,.80,.56),5,(0,0,8));light('AREA',(0,-7,1),220,(1,.7,.42),4,(0,0,6));light('AREA',(8,-6,13),420,(.65,.78,1),3,(3.4,0,10));world((.50,.50,.62),.18)
    def body(s,x,y,z,sd):
        q=random.Random(sd);c=q.choice([(.03,.03,.04),(.07,.05,.04),(.05,.07,.10),(.12,.05,.05),(.10,.09,.06)]);tube([(x,y,z),(x,y,z+1.3),(x,y,z+2.15),(x,y,z+2.4)],[.42,.34,.33,.10],plain('cr',c,.9,nb=.3,ns=30));ball((x,y,z+2.66),(.17,.17,.21),plain('hs',q.choice([(.5,.28,.18),(.42,.22,.14),(.55,.33,.22)]),.6));ball((x-.03,y-.05,z+2.72),(.175,.18,.19),plain('hh',q.choice([(.03,.018,.01),(.12,.06,.02),(.25,.22,.2)]),.7))
        if q.random()<.62:f=plain('ht',(.02,.02,.022),.9);cyl((x,y,z+2.76),(x,y,z+2.785),.28,f);cyl((x,y,z+2.77),(x,y,z+3.12),.165,f)
    def frame(s,t):
        CUT=25.22;d=t-CUT;z=5.7-(min(.42,11*d*d) if d>0 else 0)+(.05*math.exp(-(d-.2)*7)*math.cos((d-.2)*40) if d>.2 else 0);s.e.location=(0,0,z);k=sm((d)/.12)*(1-sm((d-.5)/.8)) if d>0 else 0;p=sm((t-27.9)/.7)
        person((0,-.25,z),(0,0,rad(-90)),None,long=True,top=(.035,.035,.045),hat=(.018,.018,.02),lean=.10*k,head=(0,.12+.25*k-.20*p,.12*wob(t,.8)),mouth=max(k,.5*p),fear=.8*k,smile=p,blink=1 if 22.0<t<22.12 or 26.9<t<27.02 else 0,gripR=.35*(1-p),gripL=.35*(1-p),armR=((.10,-lerp(.42,.62,p),lerp(1.95,2.30,p)),(.18+.1*k,-lerp(.55,1.12,p),lerp(1.55,2.60,p)+.5*k)),armL=((.10,lerp(.42,.62,p),lerp(1.95,2.30,p)),(.18+.1*k,lerp(.55,1.12,p),lerp(1.55,2.60,p)+.5*k)),scarf=(.35,.06,.05),legR=((.08+.2*k,-.13,.78),(0,-.15,.13)),legL=((.08+.2*k,.13,.78),(-.02,.15,.13)))
        r=sm((t-24.35)/.5);h=cl((t-25.02)/.2)**2;a=lerp(lerp(.25,1.15,r),-.35,h);sx=.60;hx,hz=(.26+.42*math.cos(a*1.1),1.75+1.15*max(-.3,a));m=person((3.92,-.05,8.65),(0,0,rad(180)),None,gripR=1,gripL=1,top=(.52,.47,.36),legs=(.10,.075,.05),lean=.16*h-.08*r*(1-h),head=(0,.1,0),armR=((.22,-.36,lerp(1.95,2.5,a)),(hx,-.10,hz)),armL=((.24,.34,lerp(1.95,2.5,a)),(hx+.05,.12,hz-.12)))
        ax=empty((hx+.05,0,hz+.03),(0,rad(lerp(80,-50,sm((a+.35)/1.5))),0),m);cyl((0,0,-.45),(0,0,.95),.035,walnut,ax);bx(.03,-.03,.68,.42,.03,1.02,steel,.02,ax)
        top=z+4.05;H=lerp(1.0,.28,sm(d/.1)) if d>0 else 1.0
        for j in range(3):w_=1.6-.3*j;tube([(-w_,0,top+.14),(-w_*.5,0,top+.14+H*.32),(0,0,top+.12+H*.5-.05*j),(w_*.5,0,top+.14+H*.32),(w_,0,top+.14)],[.04,.055,.065,.055,.04],steel)
        if d<0:rope([(0,0,top+.6),(0,0,11.4),(0,0,12.0)],.075,rp);tube([(0,0,12.0),(.15,0,12.72),(1.5,0,12.62),(2.95,0,12.72),(3.5,0,12.35),(3.5,0,12.0)],.07,rp);rope([(3.5,0,12.1),(3.5,0,10.4),(3.5,0,8.7)],.075,rp)
        else:
            u=min(d,1.4);rope([(0,0,top+.4),(.3*wob(t,6),-.1,top+1.6),(-.2+.3*wob(t,7),0,top+3.0),(0,0,12.0)],.075,rp);tube([(0,0,12.0),(.15,0,12.72),(1.5,0,12.62),(2.95,0,12.72),(3.5,0,12.35)],.07,rp);rope([(3.5,0,12.3),(3.5+.3*wob(t,8)*math.exp(-u),0,11.7),(3.5+.5*wob(t,7)*math.exp(-u),-.1,11.1+.25*u)],.075,rp);rope([(3.5,0,8.7),(3.55,-.1,9.4-.3*u),(3.2,-.2,9.0-.2*u),(3.0,-.3,8.75)],.075,rp)
            if d<.45:
                for q in(-1,1):sparks((q*1.9,-.2,top+.1),d,45,1.3,(-q*.6,-.5,.8),q+4)
        if t>28.05:
            q=random.Random(9);u=t-28.05
            for i in range(9):x=q.uniform(-4.5,4.5);v=q.uniform(8.5,11);zz=-1.0+v*u-6.5*u*u;h_=empty((x+q.uniform(-.5,.5)*u,-6.4+q.uniform(0,2.5),zz),(u*q.uniform(-4,4),u*q.uniform(-4,4),0));f=plain('ht',(.02,.02,.022),.9);cyl((0,0,0),(0,0,.025),.28,f,h_);cyl((0,0,.01),(0,0,.36),.165,f,h_)
        if t<24.25:cam(key(t,[(20.3,(-2.6,-13.6,-1.0)),(22.2,(-1.4,-13.0,.3)),(24.3,(-.2,-10.2,5.6))]),key(t,[(20.3,(.2,0,5.6)),(22.2,(.2,0,6.6)),(24.3,(.6,0,8.0))]),29)
        elif t<25.42:cam(key(t,[(24.25,(1.1,-5.0,10.2)),(25.42,(1.6,-4.4,10.5))]),(3.45,0,10.55),31,-3)
        else:cam(key(t,[(25.42,(-1.3,-7.6,7.6)),(27.6,(-.6,-6.6,7.9)),(28.9,(.4,-9.6,6.6))]),key(t,[(25.42,(.1,0,7.7)),(27.6,(0,0,7.6)),(28.9,(0,0,7.4))]),30,1.5*wob(t,.8))
# ---------- the wheel that feels the speed ----------
class gov:
    def __init__(s):
        bk=brick('gb',(.13,.10,.09),(.19,.14,.12),(.08,.07,.065),.42,.15);bx(-9,3.4,-9,9,3.7,12,bk,0);bx(-9,-1.2,-3.1,9,3.4,-2.8,oakh,.02)
        for q in(-1,1):bx(q*2.2-.18,.5,-2.8,q*2.2+.18,.9,2.4,dark,.04);tube([(q*2.2,.7,2.2),(q*1.2,.7,1.0),(0,.7,0)],[.12,.12,.12],dark)
        cyl((0,-.5,0),(0,1.0,0),.16,steel);cyl((3.9,2.6,3.6),(3.9,2.7,3.6),.75,brass);cyl((3.9,2.55,3.6),(3.9,2.6,3.6),.66,glow('dial',(1,.86,.6),.5));tube([(3.9,2.52,3.6),(3.9,2.52,4.12)],.03,dark);tube([(3.9,2.52,3.6),(4.22,2.52,3.42)],.036,dark);[tube([(3.9+math.cos(a)*.50,2.53,3.6+math.sin(a)*.50),(3.9+math.cos(a)*.59,2.53,3.6+math.sin(a)*.59)],.018,dark) for a in [pi*i/6 for i in range(12)]];light('AREA',(-4,-5,4),330,(1,.74,.46),2,(0,0,0));light('AREA',(5,-3,-1),170,(.45,.62,1),2,(0,0,0));light('POINT',(-3.6,2,3.4),170,(1,.56,.24),.3);ball((-3.6,2.6,3.6),(.16,.16,.22),glow('lm',(1,.6,.25),16));light('AREA',(1,-5,-3),90,(1,.7,.4),2,(0,0,-.8));world((.05,.06,.09),.6)
        cyl((3.2,1.5,-2.8),(3.2,1.5,.6),.8,plain('drum',(.06,.16,.18),.4,.5))
    def frame(s,t):
        T=36.10;w=lambda q:0 if q>T else lerp(2.2,24,sm((q-34.9)/.9));a=travel(w,32,min(t,T),160);kick=math.exp(-max(0,t-T)*7)*math.sin(max(0,t-T)*36)*.10 if t>T else 0;a+=kick;out=sm((min(t,T)-34.95)/.85);r=empty((0,0,0),(0,a,0));show=back((t-33.6)/.5);sc=max(.01,show);r.scale=(sc,1,sc)
        torus(1.55,.13,(0,0,0),(pi/2,0,0),brass,r,n=64,k=14);cyl((0,-.12,0),(0,.16,0),.34,brass,r)
        for i in range(6):b=i*pi/3;tube([(math.cos(b)*.3,0,math.sin(b)*.3),(math.cos(b)*1.48,0,math.sin(b)*1.48)],[.075,.055],brass).parent=r
        for q in(-1,1):  # weights that swing out
            h=empty((q*.55,-.22,0),(0,rad(-38+92*out),0),r);tube([(0,0,0),(0,0,q*.72)],[.05,.05],steel).parent=h;b=ball((0,0,q*.86),(.21,.17,.21),hotmetal() if t>T else copper_);b.parent=h;cyl((0,-.1,0),(0,.1,0),.08,steel,h)
        ph=(a*1.55)%.22;th=.045;top=1.55
        for q in(-1,1):rope([(q*top,0,-9),(q*top,0,-4),(q*top,0,0)],th,wire,strands=3)
        tube([(top*math.cos(b),0,top*math.sin(b)) for b in [pi*i/20 for i in range(21)]],th,wire)
        if t<T:
            for q in(-1,1):
                for i in range(12):z=-5.6+((i*.6-q*a*1.55)%7.2);z<-.05 and cyl((q*top,0,z),(q*top,0,z+.09),.062,brass,seg=12)
        g=sm((t-T)/.10)
        for q in(-1,1):bx(top+q*(.34-.18*g)-.16,-.26,-2.05,top+q*(.34-.18*g)+.16,.26,-1.45,steel,.03)
        bx(top-.75,-.1,-2.3,top+.75,.35,-2.1,dark,.03)
        if 0<t-T<.6:sparks((top,-.2,-1.6),t-T,90,1.6,(0,-.7,.8),6);light('POINT',(top,-.9,-1.5),80,(1,.55,.2),.1)
        cam(key(t,[(32.2,(-1.2,-7.8,-5.2)),(33.7,(-1.6,-7.6,-1.0)),(35.3,(-.8,-6.6,.3)),(36.1,(-.3,-5.8,.0)),(38.0,(-1.2,-6.6,.6)),(39.3,(-.8,-6.1,.4))]),key(t,[(32.2,(.6,0,-3.4)),(33.7,(.1,0,-.2)),(35.3,(0,0,0)),(36.1,(.3,0,-.3)),(38,(.1,0,-.1)),(39.3,(.1,0,-.1))]),33,2*wob(t,.9))
copper_=plain('copper',(.60,.27,.13),.32,1,nb=.1,var=.35)
# ---------- today, cut open ----------
wl_=plain('wl',(.62,.60,.56),.9,nb=.3,ns=10,var=.12)
class today:
    def __init__(s):
        body=src.split("if SH=='today':")[1].split("\n",1)[1].split("if SH=='pit'")[0].replace('\n    ','\n');body=body.strip('\n').lstrip();a=body.index("for i in range(6):x=-.95+i*.10;rope(");b=body.index("cyl((.55,-.45,zt)");body=body[:a]+body[b:];body=body[:body.index("shoot(OUT")]
        g=dict(globals());exec(compile(body,'today','exec'),g);s.zt=31.5;[person((-5.2+.7*(f%2),1.5,f*6.2),(0,0,rad(-60+50*(f%3))),None,top=[(.10,.25,.30),(.45,.12,.10),(.30,.30,.34),(.12,.28,.14)][f%4],legs=(.05,.05,.07),skin=[(.50,.27,.17),(.62,.40,.28),(.30,.16,.10)][f%3],longhair=f%2==0) for f in range(-2,6)];s.rooms();world((.25,.36,.7),.35);s.r=[rope([(-1.35+i*.26,-.05,6.2+4.5+.8),(-1.35+i*.26,-.05,31.5)],.06,wire,strands=4) for i in range(6)]
        for i in range(6):light('POINT',(-.7,-1.2,13+i*3.2),30,(.8,.88,1),.3)
    def rooms(s):
        dk=plain('dsk',(.28,.15,.07),.6);so=plain('sofa',(.10,.22,.30),.9,nb=.2);rg=plain('rug',(.40,.12,.08),.95);sh=glow('shd',(1,.62,.28),2.2);nt=glow('nt',(.03,.06,.16),1)
        for f in range(-2,6):
            z=f*6.2;bx(6.2,5.6,z+1.9,8.6,5.8,z+4.5,nt,0);bx(6.1,5.55,z+3.15,8.7,5.62,z+3.25,wl_,0);bx(7.35,5.55,z+1.9,7.45,5.62,z+4.5,wl_,0);bx(5.6,.4,z,10.4,4,z+.04,rg,0)
            if f%2:bx(6.0,1.6,z+1.25,9.2,3.0,z+1.4,dk,.02);[bx(x-.07,y-.07,z,x+.07,y+.07,z+1.25,dk,0) for x in(6.2,9.0) for y in(1.8,2.8)];bx(7.0,2.2,z+1.45,8.3,2.3,z+2.3,plain('mon',(.02,.02,.025),.3),.02);bx(7.05,2.17,z+1.5,8.25,2.21,z+2.25,glow('msc',(.35,.6,1),1.2),0);person((7.6,1.0,z),(0,0,rad(100)),None,top=[(.12,.25,.32),(.42,.30,.08)][f%4//2],legs=(.05,.05,.07),armR=((.10,-.36,1.80),(.45,-.22,1.62)),armL=((.10,.36,1.80),(.45,.22,1.62)),longhair=f%4==1)
            else:bx(5.8,2.4,z,9.2,3.8,z+.8,so,.12);bx(5.8,3.5,z+.6,9.2,4.0,z+1.7,so,.12);cyl((9.8,3.2,z),(9.8,3.2,z+2.6),.04,brass);cyl((9.8,3.2,z+2.5),(9.8,3.2,z+3.1),.42,sh,None,.26);person((7.2,1.5,z),(0,0,rad(-120+40*(f%3))),None,top=(.35,.33,.30) if f%4 else (.32,.06,.07),legs=(.05,.05,.07),skin=(.30,.16,.10) if f%4 else (.6,.38,.28),longhair=f%4==0)
    def frame(s,t):
        for i,o in enumerate(s.r):u=back((t-(40.05+i*.15))/.3);o.location=(0,0,(1-u)*14);o.hide_render=u<=0
        cam(key(t,[(39.1,(-3.6,-12.5,15.5)),(41.0,(-1.8,-11.5,13.6)),(42.9,(2.2,-46,11)),(45.9,(1.9,-41,10.6))]),key(t,[(39.1,(-.7,0,13.6)),(41.0,(-.7,0,12.6)),(42.9,(.75,0,9.7)),(45.9,(.4,0,9.6))]),30.5)
# ---------- 1945: lost in the fog ----------
def fog(n,c,dens,fc=(.36,.40,.47),r=.8,em=None):
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    if em:b.inputs['Emission Color'].default_value=(*em[0],1);b.inputs['Emission Strength'].default_value=em[1]
    cd=N(t,'CameraData');mu=N(t,'Math',operation='MULTIPLY');mu.inputs[1].default_value=-dens;ex=N(t,'Math',operation='EXPONENT');sb=N(t,'Math',operation='SUBTRACT');sb.inputs[0].default_value=1;e=N(t,'Emission',Strength=1);e.inputs[0].default_value=(*fc,1);mx=N(t,'MixShader');o=[q for q in t.nodes if q.type=='OUTPUT_MATERIAL'][0]
    t.links.new(cd.outputs['View Distance'],mu.inputs[0]);t.links.new(mu.outputs[0],ex.inputs[0]);t.links.new(ex.outputs[0],sb.inputs[1]);t.links.new(sb.outputs[0],mx.inputs[0]);t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return m
class tower:
    def __init__(s):
        st=fog('st',(.30,.27,.23),.0085);wd=fog('wd',(.03,.035,.05),.0085,r=.2);wl=fog('wl',(.2,.15,.08),.0085,em=((1,.68,.32),2.2));q=random.Random(2);W_,G_=[],[]
        def quadmesh(R,m):
            V,F=[],[]
            for (a,b,c,d) in R:i=len(V);V+=[a,b,c,d];F.append((i,i+1,i+2,i+3))
            me=D.meshes.new('q');me.from_pydata(V,[],F);me.materials.append(m);link(D.objects.new('q',me))
        def slab(w,d,z0,z1,x=0,y=0,m=st,win=1.0,p=.2):
            bx(x-w,y-d,z0,x+w,y+d,z1,m,0);n=max(2,int(w*2/win));
            for i in range(n):
                X=x-w+(i+.5)*2*w/n;h=.28*win
                for k in range(int((z1-z0)/1.5)):z=z0+.4+k*1.5;(G_ if q.random()<p else W_).append(((X-h,y-d-.03,z),(X+h,y-d-.03,z),(X+h,y-d-.03,z+.85),(X-h,y-d-.03,z+.85)))
                if i%2==0:bx(X-2*w/n*.5-.09,y-d-.16,z0,X-2*w/n*.5+.09,y-d,z1,m,0)
        slab(11,9,-90,-30);slab(9,7.5,-30,-5);slab(7,6,-5,42);slab(5.6,5,42,50);slab(3.6,3.4,50,56);slab(2.2,2.2,56,64,win=.8);cyl((0,0,64),(0,0,72),1.5,st,r2=.9);cyl((0,0,72),(0,0,84),.28,st,r2=.05)
        for i in range(46):x=q.uniform(-70,70);y=q.uniform(12,95);h=q.uniform(-48,-6);w=q.uniform(4,8);slab(w,w*.8,-90,h,x,y,win=1.6,p=.12) if abs(x)>14 or y>30 else None
        quadmesh(W_,wd);quadmesh(G_,wl);world((.36,.40,.47),1.0);light('SUN',(-10,-20,30),1.2,(.85,.9,1),to=(0,0,0),ang=.4)
        pl=fog('pl',(.09,.10,.09),.0085,r=.45);s.p=p=empty();p.scale=(1.55,)*3;ball((0,0,0),(3.0,.62,.70),pl).parent=p;ball((2.3,0,.35),(.8,.42,.40),fog('gl',(.03,.04,.06),.0085,r=.1)).parent=p
        me=D.meshes.new('w');me.from_pydata([(1.0,0,.05),(-.6,0,.05),(-.05,5.6,.30),(.55,5.6,.30),(-.05,-5.6,.30),(.55,-5.6,.30),(.2,0,.24)],[],[(0,1,2,3),(0,5,4,1),(6,3,2),(6,4,5),(6,0,3),(6,5,0),(6,2,1),(6,1,4)]);me.materials.append(pl);link(D.objects.new('w',me)).parent=p
        for y in(-1.7,1.7):ball((.75,y,.02),(1.05,.36,.38),pl).parent=p
        bx(-3.2,-1.7,.18,-2.5,1.7,.27,pl,.02,p);[bx(-3.3,y-.04,-.35,-2.45,y+.04,.95,pl,.02,p) for y in(-1.7,1.7)]
        s.props=[(1.85,y,.02) for y in(-1.7,1.7)];s.m=fog('pr',(.05,.05,.05),.0085)
    def frame(s,t):
        u=(t-45.8)/5.2;p=mix((52,-84,33.5),(17,-34,30),u);d=Vector((17,-34,30))-Vector((52,-84,33.5));s.p.location=p;s.p.rotation_euler=(rad(5*wob(t,1.3)),rad(2),math.atan2(d.y,d.x))
        for (x,y,z) in s.props:
            for k in(0,1,2):b=t*31+k*2.094;tube([(x,y,z),(x,y+math.cos(b)*1.0,z+math.sin(b)*1.0)],[.06,.05],s.m).parent=s.p
        cam(key(t,[(45.8,(46,-104,17)),(50.9,(38,-92,25))]),key(t,[(45.8,(9,0,22)),(50.9,(6,0,30))]),33,-2)
# ---------- six cables, and the thin one ----------
SN=[52.95,53.10,53.28,53.45,53.62,53.80,55.28]
class snap:
    def __init__(s):
        for q in(-1,1):
            for i in range(20):bx(q*3.0-.12*(q<0),-3,-12+i*1.5,q*3.0+.12*(q>0),3.2,-12+i*1.5+1.46,conc,.02)
        for i in range(14):bx(-3,3.1,-12+i*2.25,3,3.3,-12+i*2.25+2.2,conc,.02)
        bx(-3.2,-1.4,-4.4,3.2,2.6,-4.1,dark,.03);bx(-1.9,-.5,-4.1,1.9,.5,-3.6,steel,.03);[cyl((-1.6+i*.55,0,-3.6),(-1.6+i*.55,0,-3.1),.13,brass) for i in range(6)];light('AREA',(-3,-5,5),260,(1,.72,.42),2,(0,0,0));light('AREA',(3,-4,-2),120,(.45,.62,1),2,(0,0,0));light('POINT',(-2.3,2.4,4),120,(1,.6,.28),.3);light('POINT',(2.2,2.3,-1.5),100,(1,.6,.28),.3);world((.05,.06,.10),.5)
    def frame(s,t):
        jt=math.exp(-max(0,t-50.9)*1.4)
        for i in range(7):
            x=-1.6+i*.55 if i<6 else 2.35;y=0 if i<6 else .5;r=.115 if i<6 else .06;m=wire if i<6 else copper_;d=t-SN[i];n=6 if i<6 else 3;w_=.05*jt*wob(t,30,i);C_=.2 if i<6 else -.3;C_+=.5*math.sin(i*2.3)
            if d<0:
                rope([(x,y,-3.4),(x+w_,y,C_),(x,y,16)],r,m,strands=n)
                if d>-.35 or (i==6 and d>-1.2):
                    q=random.Random(i);A_=[]
                    for k in range(9):a=q.uniform(0,6.28);b=Vector((x,y,C_+q.uniform(-.2,.2)));u=sm((d+(.35 if i<6 else 1.2))/(.35 if i<6 else 1.2));tube([b,b+Vector((math.cos(a)*r*1.6,math.sin(a)*r*1.6,.08))*u,b+Vector((math.cos(a)*r*3.6,math.sin(a)*r*3.6,q.uniform(-.2,.3)))*u],[.016,.012,.005],m)
            else:
                k=min(1,d*3.2);h=C_+.3+(7*k*k+3*d)*(1 if i<6 else .22);f=math.exp(-d*1.6);rope([(x,y,16),(x+.5*wob(t,13,i)*f,y,h+3),(x+1.3*wob(t,15,i*2)*f,y-.3,h+1.1),(x+1.7*wob(t,17,i*3)*f,y-.4,h)],r,m,strands=n);l=C_-.2-(1.8 if i<6 else .8)*sm(d*2.4);rope([(x,y,-3.4),(x+.15,y-.1,lerp(-1.5,-2.4,sm(d*3))),(x+.5*math.sin(i*4+1)*sm(d*3),y-.6*sm(d*3),l)],r,m,strands=n)
                if d<.5:sparks((x,y-.2,C_),d,70 if i<6 else 40,2.2,(0,-1,.2),i,k=1.3);light('POINT',(x,-1,C_),50*(1-d*2),(1,.6,.25),.1)
        q=random.Random(6);cr=plain('cr2',(.2,.19,.18),.95)
        for i in range(26):u=((t-50.9)*q.uniform(.5,.9)+q.random())%1;r=q.uniform(.015,.06);ball((q.uniform(-2.7,2.7),q.uniform(-2,2.5),9-u*u*17),(r,r,r),cr)
        cam(key(t,[(50.9,(-1.2,-8.2,-1.4)),(52.7,(-.6,-7.2,-.6)),(53.9,(-.2,-6.9,-.2)),(55.0,(1.5,-3.9,.0)),(56.4,(1.6,-3.6,-.2))]),key(t,[(50.9,(0,0,.6)),(53.9,(0,0,.4)),(55.0,(2.25,.4,.1)),(56.4,(2.25,.4,.3))]),31,2*wob(t,.8))
# ---------- the bottom of the shaft ----------
class pit:
    def __init__(s):
        K=SHOT=='lives'
        for q in(-1,1):
            for i in range(30):bx(q*3.1-.12,-3.2,i*1.6-1,q*3.1+.12,3.2,i*1.6+.56,conc,.03);(bx(-3.1,q*3.2-.12,i*1.6-1,3.1,q*3.2+.12,i*1.6+.56,conc,.03) if not(K and q<0) else None)
            cyl((q*2.72,.2,-1),(q*2.72,.2,48),.08,steel);bx(q*2.78,-.1,-1,q*3.0,.5,48,dark,.02)
        bx(-6,-6,-1.2,6,3.2,-1,conc,0);s.c=empty((0,0,-1));q=random.Random(8)
        for c_ in range(8 if not K else 11):
            pts=[];a=q.uniform(0,6);z=.15+c_*(.10 if not K else .155);r=q.uniform(1.0,2.0);cx,cy=q.uniform(-.4,.4),q.uniform(.4,1.0) if not K else q.uniform(-.7,.1);lim=1.75 if not K else 2.3
            for i in range(58):a+=.42;r=max(.6,min(lim,r+q.uniform(-.13,.13)));z+=.016;pts.append((cx+math.cos(a)*r,cy+math.sin(a)*r,z+q.uniform(-.05,.08)))
            rope(pts,.085,wire if c_%3 else grease,strands=5,par=s.c)
        s.e=empty();cab(s.e,style='old');world((.05,.06,.1),.4)
        if not K:
            for i in range(9):bx(-3.0,2.98,5+i*4.6,-2.1,3.08,5.2+i*4.6,glow('sl',(1,.60,.25),14),0);light('POINT',(-2.2,2.4,5.1+i*4.6),45,(1,.6,.28),.2)
            for q_ in((0,-2.5,1.4),(2.5,2.4,.9),(-2.5,-2.3,.9)):light('POINT',q_,150,(1,.80,.5),.5).parent=s.e
            for k in range(6):bx(-1.9,-1.75+k*.7,-.52,1.9,-1.62+k*.7,-.36,steel,.02,s.e)
            light('AREA',(1.6,-2.6,1.2),170,(.45,.62,1),1.4,(0,.8,0))
        else:light('AREA',(-4,-8,2),150,(.45,.60,1),3,(0,0,1));light('AREA',(3,-7,-.2),130,(1,.62,.34),2,(0,0,0));s.k=light('SPOT',(2.6,-3.6,9.5),0,(1,.90,.70),.25,(-.35,.2,2.2));s.k.data.spot_size=rad(42);s.k.data.spot_blend=.5;s.l=light('AREA',(0,-1.4,3.6),34,(1,.8,.55),1.5,(0,0,0));s.l.parent=s.e
    def frame(s,t):
        if SHOT=='rush':
            z=3.0+max(0,62.02-t)*48;s.e.location=(0,0,z);s.e.rotation_euler=(0,rad(3*wob(t,3)),0);q=random.Random(5)
            for i in range(4):x,y=q.uniform(-1.3,1.3),q.uniform(.2,1.8);rope([(x,y,-.2),(x+.6*wob(t,9,i),y+.2,2.2),(x*.6+.5*wob(t,8,i*2),y*.6,min(z-.6,5)),(x*.3,y*.4,min(z-.4,14)),(x*.2,y*.3,z-.4)],.08,wire,strands=5)
            cam((.35,-2.85,1.75),(0,1.0,5.3),16,4+6*wob(t,7))
        else:
            d=t-62.7;b=.16*math.exp(-d*1.1)*math.cos(d*7);q=t-68.0;b+=.05*math.exp(-q*3)*math.sin(q*14) if q>0 else 0;s.c.scale=(1,1,1+b*.5);s.e.location=(0,0,1.72+b);s.e.rotation_euler=(0,rad(-5+1.2*b),0);k=sm((t-62.95)/.9);s.k.data.energy=4200*k;s.l.data.energy=34+(6 if math.sin(t*23)>.2 else 0)*(1-k)
            h=sm((t-63.15)/.9);person((-.55,1.0,-1.02),(0,rad(-8),rad(-68)),s.e,longhair=True,hair=(.10,.035,.015),top=(.30,.035,.045),legs=(.035,.03,.045),shoes=(.02,.02,.022),skin=(.60,.36,.26),mouth=.5*(1-sm((t-65)/.8)),fear=1-.7*sm((t-65)/1),smile=.35*sm((t-65.2)/1),blink=1 if t<63.3 or 64.1<t<64.22 or 66.6<t<66.72 else 0,gaze=(0,.3*h),head=(0,lerp(.45,-.22,h)+.04*wob(t,1.1),.22*h),armR=((.12,-.42,1.72),(.42,-.40,1.28)),armL=((lerp(.05,.32,h),.45,lerp(1.7,2.05,h)),(lerp(.35,.62,h),.40,lerp(1.25,2.52,h))),legR=((.62,-.17,1.62),(1.0,-.22,1.16)),legL=((.68,.17,1.32),(1.28,.22,1.18)))
            cam(key(t,[(62.7,(.5,-7.4,3.6)),(64.4,(.2,-5.9,3.5)),(66.2,(-.5,-9.0,1.2)),(69.1,(.5,-8.2,.5))]),key(t,[(62.7,(-.2,0,3.3)),(64.4,(-.3,0,3.1)),(66.2,(0,0,1.1)),(69.1,(0,0,.9))]),31)
# ---------- run ----------
SH_={'hook':(cabshot,0,7.04,.25),'hoist':(hoist,7.04,13.44,1.0),'spring':(spring,13.44,16.72,1.0),'teeth':(teeth,16.72,20.39,.1),'hall':(hall,20.39,28.9,.30),'fast':(cabshot,28.9,32.3,.25),'gov':(gov,32.3,39.19,.4),'jaws':(cabshot,36.66,37.94,.35),'today':(today,39.19,45.87,.25),'tower':(tower,45.87,50.75,.0),'snap':(snap,50.75,56.37,.35),'woman':(cabshot,56.37,61.32,.35),'rush':(pit,61.32,62.05,.35),'lives':(pit,62.77,69.01,.45),'stop':(cabshot,69.01,75.8,.25)}
K_,t0,t1,ex=SH_[SHOT];X=K_();R=S.render;R.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=SPP;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=4;Y.diffuse_bounces=2;Y.glossy_bounces=2;Y.transmission_bounces=1;Y.caustics_reflective=False;Y.caustics_refractive=False;Y.sample_clamp_indirect=3;Y.use_adaptive_sampling=False;R.use_persistent_data=K_ is not cabshot  # with motion blur on, reused data leaves stray body parts behind
R.resolution_x,R.resolution_y,R.resolution_percentage=RW,RH,100;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=ex;R.image_settings.file_format='JPEG';R.image_settings.quality=95;os.makedirs(OUTD,exist_ok=True)
if K_ is cabshot:R.use_motion_blur=True;R.motion_blur_shutter=.6
SLOW=[(13.4,15.9),(18.5,20.4),(20.4,24.2),(26.6,28.0),(32.3,33.3),(37.95,39.2),(41.6,45.9),(45.9,50.7),(63.3,69.0)]  # calm stretches: half the frames, filled in by post.py
a_,b_=math.ceil(t0*FPS-1e-6),math.ceil(t1*FPS-1e-6)+1;fr=[(round(q*FPS),q) for q in ST] if ST else [(k,k/FPS) for k in range(a_,b_+1) if k in(a_,b_) or k%2==0 or not any(p<k/FPS<q for p,q in SLOW)]
if HALF:fr=[(k,(k+.5)/FPS) for k in range(math.ceil(HALF[0]*FPS),int(HALF[1]*FPS))]
for k,t in fr:
    f=f'{OUTD}/{SHOT}_{k:05d}{"h" if HALF else ""}.jpg'
    if os.path.exists(f) and not ST:continue
    q=time.time();fresh();S.frame_set(k+1)
    with live():X.frame(t)
    R.filepath=f;bpy.ops.render.render(write_still=True);print('F',SHOT,k,round(time.time()-q,1),flush=True)
