"""3D shots for a video (Blender, CPU). python3 kit/shot3d.py SHOT OUTDIR FIRST LAST [scale% samples step]
Shots: hook cycle stop slam mimi end. 30 fps. Each frame is a JPEG drawn into the 2D video by F3('name',frame)."""
import bpy,math,sys,time,os,bmesh
from mathutils import Vector
SHOT,OUT=sys.argv[1],sys.argv[2];A,B=int(sys.argv[3]),int(sys.argv[4]);PC=int(sys.argv[5]) if len(sys.argv)>5 else 60;SM=int(sys.argv[6]) if len(sys.argv)>6 else 8;STEP=int(sys.argv[7]) if len(sys.argv)>7 else 1
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data;pi=math.pi
sm=lambda p:(lambda q:q*q*(3-2*q))(max(0,min(1,p)));lerp=lambda a,b,p:a+(b-a)*p
def back(p):
    p=max(0,min(1,p));return 1+2.70158*(p-1)**3+1.70158*(p-1)**2
def mat(n,c,r=.5,sss=0,em=0,coat=0,trans=0,sheen=0,vc=False,metal=0):
    m=D.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Transmission Weight'].default_value=trans;I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.3,.12,.06);I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4
    if em:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=em
    if vc:
        v=N.nodes.new('ShaderNodeVertexColor');v.layer_name='c';N.links.new(v.outputs[0],I['Base Color'])
    return m
def add(o,m,par=None,smooth=True):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def ball(loc,sc,m,par=None,rot=(0,0,0),seg=36):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg*2//3,location=loc,rotation=rot);o=bpy.context.object;o.scale=sc;return add(o,m,par)
def rbox(loc,sz,r,m,par=None,rot=(0,0,0),seg=8):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=sz;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=seg;b.limit_method='NONE';return add(o,m,par)
def tube(pts,r,m,par=None,tip=1):
    c=D.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=1 if i<len(pts)-1 else tip
    o=D.objects.new('t',c);S.collection.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def area(l,e,c,s,t=(0,0,0)):
    L=D.lights.new('a','AREA');L.energy=e;L.color=c;L.size=s;o=D.objects.new('a',L);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);return o
W=D.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.035,.03,.09,1)
C=D.cameras.new('c');co=D.objects.new('c',C);S.collection.objects.link(co);S.camera=co;C.dof.use_dof=True
def aim(l,t,lens=50,f=1.6,foc=None):
    co.location=l;co.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();C.lens=lens;C.dof.aperture_fstop=f;C.dof.focus_distance=foc or (Vector(t)-Vector(l)).length
def bokeh(y,k=1,off=(0,0)):
    for i,(X,Z,c) in enumerate([(-2.6,3.0,(1,.42,.12)),(1.9,3.9,(.5,.2,1)),(3.0,1.0,(1,.35,.1)),(-3.2,.2,(.25,.35,1)),(.6,4.6,(1,.5,.2)),(-1.1,4.2,(.9,.2,.5)),(2.6,-1.8,(.3,.4,1)),(-2.5,-2.4,(1,.4,.3)),(3.3,2.8,(1,.6,.3)),(-3.5,1.8,(.8,.25,.9))]):ball((X*k+off[0],y,Z*k+off[1]),(.17*k,)*3,mat('bk%d'%i,c,em=4),seg=16)
FONT=None
def text(s,loc,size,m,par=None,ext=.02):
    global FONT
    FONT=FONT or D.fonts.load(os.popen("fc-list | grep -i 'Poppins-SemiBold.ttf\\|Poppins-Medium.ttf\\|Poppins-Bold.ttf' | head -1 | cut -d: -f1").read().strip());c=D.curves.new('x','FONT');c.body=s;c.font=FONT;c.size=size;c.extrude=ext;c.bevel_depth=0;c.align_x='CENTER';c.align_y='CENTER';o=D.objects.new('x',c);o.location=loc;o.rotation_euler=(pi/2,0,0);S.collection.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def puff(w,h,m,par,d=.042):
    c=D.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.006;c.bevel_depth=d;c.bevel_resolution=8;s=c.splines.new('POLY');R=min(w,h)/2-d;P=[]
    for cx,cy,a0 in((w/2-d-R,h/2-d-R,0),(-w/2+d+R,h/2-d-R,90),(-w/2+d+R,-h/2+d+R,180),(w/2-d-R,-h/2+d+R,270)):
        for i in range(11):a=math.radians(a0+i*9);P.append((cx+R*math.cos(a),cy+R*math.sin(a)))
    s.points.add(len(P)-1);s.use_cyclic_u=True
    for i,q in enumerate(P):s.points[i].co=(*q,0,1)
    o=D.objects.new('p',c);o.rotation_euler=(pi/2,0,0);S.collection.objects.link(o);c.materials.append(m);o.parent=par;return o
# ------------------------------------------------------------------ phone
def px(X,Y):return ((X-540)/700*2.1,(986-Y)/1436*4.31)
def phone(tex):
    P=D.objects.new('phone',None);S.collection.objects.link(P)
    rbox((0,.02,0),(2.3,.26,4.56),.125,mat('body',(.018,.018,.03),.25,coat=1,metal=.4),P,seg=10)
    m=D.materials.new('scr');m.use_nodes=True;N=m.node_tree;N.nodes.clear();im=N.nodes.new('ShaderNodeTexImage');im.image=D.images.load(tex);e=N.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=1.15;o_=N.nodes.new('ShaderNodeOutputMaterial');gl=N.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.12;mx=N.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.045;N.links.new(im.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],mx.inputs[1]);N.links.new(gl.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],o_.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-.1125,0),rotation=(pi/2,0,0));s=bpy.context.object;s.scale=(2.1,4.31,1);s.data.materials.append(m);s.parent=P
    sk=mat('skin',(.78,.40,.25),.5,.25,sheen=.15);nl=mat('nail',(.93,.66,.55),.25,coat=.5)
    for i in range(4):
        z=-.62-i*.43;tube([(-1.9,.6,z-.25),(-1.45,.32,z-.05),(-1.24,-.02,z),(-1.12,-.17,z+.02)],.2,sk,P,.85);ball((-1.12,-.17,z+.02),(.17,.17,.17),sk,P)
    tube([(2.3,.5,-2.7),(1.75,.1,-2.0),(1.3,-.22,-1.45),(.92,-.34,-1.12)],.29,sk,P,.8);ball((.92,-.34,-1.12),(.235,.235,.235),sk,P);ball((.86,-.53,-1.06),(.13,.05,.16),nl,P,(.35,-.7,.2))
    return P
def dots(P,Y=900):
    X,Z=px(338,Y);G=D.objects.new('bub',None);S.collection.objects.link(G);G.location=(X,-.155,Z);G.parent=P
    w=mat('bubw',(.95,.93,1),.28,em=.72,coat=.7);puff(.64,.33,w,G);ball((-.255,.0,-.135),(.062,.04,.062),w,G);ball((-.335,.0,-.215),(.032,.03,.032),w,G)
    d=mat('dot',(.32,.06,.95),.18,em=.35,coat=1);return G,[ball(((i-1)*.165,-.055,0),(.058,.058,.058),d,G) for i in range(3)]
def bounce(ds,t,fz=0):
    for i,o in enumerate(ds):
        b=0 if fz else max(0,math.sin(2*pi*t/.9-i*.9));o.location.z=.0+.06*b;o.location.y=-.055-.02*b;k=.058*(1+.14*b);o.scale=(k,k*(1-.1*b),k)
def slab(P,X0,Y0,w,h,s,white=True):
    X,Z=px(X0+w/2,Y0+h/2);G=D.objects.new('sl',None);S.collection.objects.link(G);G.location=(X,-.155,Z);G.parent=P;W_=w/700*2.1;H_=h/1436*4.31
    m=mat('sw',(.96,.95,1),.28,em=.72,coat=.7) if white else mat('sp',(.36,.1,.95),.3,em=.7,coat=.7);puff(W_,H_*1.06,m,G);sd=-1 if white else 1;ball((sd*(W_/2-.075),0,-H_/2+.035),(.06,.04,.06),m,G)
    text(s,(0,-.052,-.003),.148,mat('ink',(.01,.006,.02),.4) if white else mat('inkw',(1,1,1),.4,em=.8),G,ext=.004);return G
def room_phone():
    bokeh(5.5);area((3.4,-3.4,3.2),130,(1,.66,.36),1.4);area((-3.4,-1.6,2.2),70,(.5,.45,1),2.4);area((0,3,3.4),150,(.7,.4,1),1.6)
# ------------------------------------------------------------------ Mimi
def mimi():
    E=D.objects.new('head',None);S.collection.objects.link(E);E.location=(0,0,1.75);M={'E':E}
    def paint(o,f):
        a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT')
        for i,v in enumerate(o.data.vertices):a.data[i].color=(*f(*v.co),1)
    or_,dk,cr=Vector((.88,.29,.05)),Vector((.45,.10,.015)),Vector((.95,.76,.56));mixv=lambda a,b,k:tuple(a*(1-k)+b*k);edge=lambda d,w:sm((w-d)/.03+.5)
    def fc(X,Y,Z):
        k=0
        if Y<.35:
            for a,w,z0 in((0,.075,.30),(.2,.06,.40),(-.2,.06,.40)):
                if Z>z0:k=max(k,edge(abs(X-a*(1+.2*(Z-.5))),w*sm((Z-z0)/.3)+.004))
        for z in(-.02,-.22,-.42):
            if abs(X)>.66 and Y<.3:k=max(k,edge(abs(Z-z-.12*(abs(X)-.8)),.05*sm((abs(X)-.64)/.25)))
        c=Vector(mixv(or_,dk,k));q=sm((.62-math.hypot(X/.62,(Z+.42)/.42))/.25+.0)*(Y<0);return mixv(c,cr,q)
    fur=mat('fur',(1,1,1),.8,.12,sheen=.8,vc=True);h=ball((0,0,0),(1.02,.88,.86),fur,E,seg=200);paint(h,fc)
    OR=mat('fo',tuple(or_),.8,.12,sheen=.8);CR=mat('cr',tuple(cr),.8,.15,sheen=.6);BK=mat('bk',(.004,.003,.006),.05,coat=1);WH=mat('wh',(.93,.93,.95),.12,coat=1);PK=mat('pk',(.88,.25,.3),.4,.2,coat=.3);CO=mat('co',(.84,.87,.94),.85,sheen=.3);TE=mat('te',(.015,.47,.46),.28,coat=.7);GR=mat('gr',(.10,.60,.22),.15,em=.12);HL=mat('hl',(1,1,1),.2,em=4);MO=mat('mo',(.12,.008,.02),.5);TG=mat('tg',(.85,.2,.25),.4)
    for s in(-1,1):ball((s*.155,-.80,-.25),(.215,.15,.165),CR,E)
    ball((0,-.74,-.41),(.17,.12,.1),CR,E);ball((0,-.945,-.145),(.082,.05,.052),PK,E)
    M['mouth']=ball((0,-.865,-.385),(.085,.05,.02),MO,E);M['iris']=[];M['lid']=[];M['brow']=[]
    for s in(-1,1):
        P_=D.objects.new('eye',None);S.collection.objects.link(P_);P_.parent=E;P_.location=(s*.37,-.66,.05);P_.rotation_euler=(0,0,s*.27);ball((0,0,0),(.235,.17,.275),WH,P_);I_=D.objects.new('ir',None);S.collection.objects.link(I_);I_.parent=P_;ball((0,-.095,0),(.19,.092,.225),GR,I_);M['pup']=M.get('pup',[])+[ball((0,-.142,0),(.125,.056,.165),BK,I_)];ball((.055,-.188,.095),(.046,.018,.055),HL,I_);ball((-.05,-.186,-.08),(.022,.012,.026),HL,I_);M['iris'].append(I_)
        L=ball((0,0,0),(.262,.236,.305),OR,P_);bm=bmesh.new();bm.from_mesh(L.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.02],context='VERTS');bm.to_mesh(L.data);bm.free();M['lid'].append(L)
        M['brow'].append(tube([(s*.22,-.80,.42),(s*.38,-.79,.47),(s*.55,-.70,.42)],.03,mat('br',tuple(dk),.8),E))
        for q,m,k,y in((0,OR,1,0),(1,PK,.62,-.11)):
            bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=.37*k,radius2=.05,depth=.74*k,location=(s*.62,y,.84-.05*q),rotation=(.12,s*.42,0));o=bpy.context.object;o.scale=(1,.42,1);b=o.modifiers.new('b','BEVEL');b.width=.06;b.segments=5;add(o,m,E);M['ear']=M.get('ear',[])+[(o,s*.42)]
        for z,d in((-.2,.06),(-.28,-.05)):tube([(s*.33,-.86,z),(s*.7,-.86,z+d*.6),(s*1.12,-.74,z+d*1.6)],.008,mat('wk',(1,1,1),.4,em=.25),E,.2)
        bpy.ops.mesh.primitive_torus_add(major_radius=.25,minor_radius=.066,major_segments=48,minor_segments=20,location=(s*.29,-.60,.70),rotation=(pi/2-.75,0,s*.3));add(bpy.context.object,TE,E);ball((s*.29,-.60,.70),(.225,.225,.075),mat('ln',(.12,.55,.62),.04,coat=1,metal=.35),E,(pi/2-.75,0,s*.3))
    tube([(-.09,-.7,.72),(0,-.73,.74),(.09,-.7,.72)],.04,TE,E);bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.045,major_segments=80,location=(0,.05,.55),rotation=(.32,0,0));o=bpy.context.object;o.scale=(.84,.72,1);add(o,mat('sp',(.03,.03,.05),.6),E)
    M['body']=ball((0,.05,.32),(.74,.56,.82),CO,seg=48);ball((0,-.33,.66),(.27,.2,.36),CR)
    for s in(-1,1):
        tube([(s*.12,-.30,1.02),(s*.33,-.47,.78),(s*.2,-.60,.42),(s*.03,-.585,.22)],.055,mat('lp',(.93,.95,1),.8,sheen=.3))
        ball((s*.55,0,.66),(.25,.25,.24),CO);tube([(s*.6,-.02,.72),(s*.86,-.2,.42),(s*.74,-.5,.12)],.21,CO,None,.95);bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.055,location=(s*.73,-.54,.10),rotation=(1.0,0,s*-.35));add(bpy.context.object,mat('cf',(.93,.95,1),.8));ball((s*.68,-.66,.07),(.19,.21,.15),OR)
        for i in(-1,0,1):ball((s*.68+i*.095,-.83,.03),(.06,.07,.065),OR)
    for z in(.12,-.05):ball((0,-.60,z),(.045,.03,.045),TE)
    rbox((.36,-.50,.36),(.2,.05,.2),.024,mat('pc',(.93,.95,1),.8),None,(.12,0,.55));return M
def lid(M,k,sq=0):
    for o in M['lid']:o.rotation_euler=(lerp(-2.75,.05,k)+(0),0,0)
# ------------------------------------------------------------------ shots
T=OUT+'/tex_%s.png'
if SHOT in('hook','cycle','stop','slam','sam','end'):
    P=phone(T%('b' if SHOT in('end','sam') else 'a'));P.rotation_euler=(-.06,0,.05);room_phone();G,ds=dots(P,1010 if SHOT=='end' else 900);SL=slab(P,232,846,318,96,'who is this?') if SHOT=='slam' else slab(P,232,694,318,96,'who is this?') if SHOT in('sam','end') else None;SA=slab(P,452,826,412,96,"it's sam. from bio.",False) if SHOT in('sam','end') else None
    X,Z=px(338,1010 if SHOT=='end' else 900);SC=[o for o in P.children if o.type=='MESH']
    wide=((.55,-7.35,.55),(.02,0,.42));close=((X-.32,-2.55,Z+.16),(X+.05,-.2,Z-.10))
    def cam(p,k=0):
        q=lambda a,b:tuple(lerp(u,v,p) for u,v in zip(a,b));l=q(wide[0],close[0]);t=q(wide[1],close[1]);aim(l,t,50,lerp(.22,.5,p))
    def frame(f):
        t=f/30
        if SHOT=='hook':bounce(ds,t);cam(1-sm((t-.12)/1.05));P.rotation_euler.z=.05+.07*math.sin(t*1.3-.4)
        if SHOT=='cycle':bounce(ds,t);cam(0)
        if SHOT=='stop':bounce(ds,0,1);cam(0);k=1-sm((t-.05)/.2);G.scale=(k,k,k) if k>.02 else (.001,)*3
        if SHOT=='slam':
            G.scale=(.001,)*3;p=back(t/.2);SL.scale=(p,p,p) if p>.01 else (.001,)*3;SL.location.y=-.155-.12*(1-sm(t/.2));k=sm((t-.02)/.3);X2,Z2=px(391,894);l=tuple(lerp(u,v,k) for u,v in zip(wide[0],(X2-.25,-3.7,Z2+.12)));tt=tuple(lerp(u,v,k) for u,v in zip(wide[1],(X2+.03,-.2,Z2-.12)));aim(l,tt,50,.45);co.location.x+=.03*math.sin(f*2.1)*max(0,1-t/.35)
        if SHOT=='sam':
            G.scale=(.001,)*3;p=back((t-.02)/.2);SA.scale=(p,p,p) if p>.01 else (.001,)*3;SA.location.z=px(0,874)[1]-.35*(1-sm((t-.02)/.2));X2,Z2=px(544,800);aim((X2-.12,-5.75,Z2+.2),(X2,-.15,Z2-.2),50,.4)
        if SHOT=='end':bounce(ds,(f-B-1)/30 if 0 else (f-65)/30);p=back((t-.1)/.18);G.scale=(p,p,p) if p>.01 else (.001,)*3;k=sm((t-1.0)/1.12);cam(k);P.rotation_euler.z=lerp(.05,.05+.07*math.sin(-.4),k)
if SHOT=='mimi':
    M=mimi();bokeh(6,.62,(0,1.7));bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-.08));bpy.context.object.data.materials.append(mat('desk',(.20,.085,.04),.4,coat=.2))
    area((3.0,-3.0,3.8),330,(1,.70,.40),1.5,(0,0,1.4));area((-3.4,-2.0,2.6),110,(.5,.5,1),2.4,(0,0,1.4));area((1.2,3.2,4.0),420,(.8,.45,1),1.4,(0,0,1.6));area((0,-2.6,.35),26,(.62,.5,1),.7,(0,0,1.6))
    env=[float(q) for q in open(OUT+'/env.txt')]
    def frame(f):
        t=f/30;E=M['E'];tr=sm((t-.55)/.35);E.rotation_euler=(.05*math.sin(t*2)+.07*tr,.10*tr*1.0,-.34*(1-tr)+.03*math.sin(t*3));E.location=(0,0,1.75-.03*tr+.012*math.sin(t*5))
        for o in M['iris']:o.rotation_euler=(-.16*(1-tr)+.0,0,-.22*(1-tr))
        bl=max(0,1-abs(t-.66)/.09,1-abs(t-1.32)/.13);lid(M,max(bl,.47*tr))
        for o in M['pup']:k=lerp(1.0,.78,tr);o.scale=(.125*k,.056,.165*k)
        v=env[min(f,len(env)-1)];M['mouth'].scale=(.085+.02*v,.05,.016+.075*v);M['mouth'].location.z=-.385-.03*v
        for i,o in enumerate(M['brow']):o.location.z=.05*(1-tr);o.rotation_euler=(0,(-1 if i else 1)*.0,0)
        for i,(o,r) in enumerate(M['ear']):o.rotation_euler.y=r*(1+.55*tr*(1 if 1 else 0))
        aim((.35,lerp(-6.6,-5.7,sm(t/1.9)),1.75),(0,0,1.42),56,.3,lerp(5.75,4.85,sm(t/1.9)))
S.render.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=SM;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=4;Y.diffuse_bounces=2;Y.glossy_bounces=2;Y.caustics_reflective=Y.caustics_refractive=False;S.render.use_persistent_data=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PC;S.view_settings.view_transform='AgX' if SHOT=='mimi' else 'Standard'
if SHOT=='mimi':S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94
for f in range(A,B+1,STEP):
    p=f'{OUT}/{SHOT}_{f:03d}.jpg'
    if os.path.exists(p):continue
    frame(f);S.render.filepath=p;t=time.time();bpy.ops.render.render(write_still=True);print('TIME',SHOT,f,round(time.time()-t,1),flush=True)
