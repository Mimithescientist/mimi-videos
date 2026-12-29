"""Realistic stills for the mystery box video (Blender Cycles, CPU). Pieces line up exactly with the canvas coordinates in scenes.js.
python3 build3d.py TARGET OUT.png|jpg x0 y0 x1 y1 pixels_per_unit samples
TARGET: old new pit sewer | see-through pieces: tank fl box p0 p1 rv vpipe man:POSE"""
import bpy,math,sys,random,os
from mathutils import Vector
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
A=sys.argv;TG,OUT=A[1],A[2];X0,Y0,X1,Y1=map(float,A[3:7]);PX=float(A[7]);SM=int(A[8])
FX,FY,FW,FH,OXc=-750,250,2250,2450,375
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data;pi=math.pi;RN=random.Random(7)
def P(X,Y,d=0):return Vector(((X-OXc)/100,d,(1200-Y)/100))
def link(o):S.collection.objects.link(o);return o
# ---------- materials ----------
def nodes(n):
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;return m,t,t.nodes['Principled BSDF']
def N(t,k,**v):
    n=t.nodes.new('ShaderNode'+k)
    for a,b in v.items():
        if a in n.inputs:n.inputs[a].default_value=b
        else:setattr(n,a,b)
    return n
def ramp(t,f,cs):
    r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(cs):e.new(.5)
    for q,(p,c) in zip(e,cs):q.position=p;q.color=(*c,1)
    t.links.new(f,r.inputs[0]);return r
def bump(t,b,h,s,d=.05):
    n=N(t,'Bump',Strength=s,Distance=d);t.links.new(h,n.inputs['Height']);t.links.new(n.outputs[0],b.inputs['Normal'])
def plain(n,c,r=.5,metal=0,coat=0,em=0,nb=0,ns=20,var=.25,sss=0):
    m,t,b=nodes(n);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sss
    tc=N(t,'TexCoord');no=N(t,'TexNoise',Scale=ns*.25,Detail=8);t.links.new(tc.outputs['Object'],no.inputs['Vector']);rp=ramp(t,no.outputs[0],[(.3,tuple(q*(1-var) for q in c)),(.7,tuple(min(1,q*(1+var*.6)) for q in c))]);t.links.new(rp.outputs[0],b.inputs['Base Color'])
    if nb:n2=N(t,'TexNoise',Scale=ns,Detail=6);t.links.new(tc.outputs['Object'],n2.inputs['Vector']);bump(t,b,n2.outputs[0],nb)
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return m
def wood(n,a,c,vert=True,r=.62):
    m,t,b=nodes(n);b.inputs['Roughness'].default_value=r;tc=N(t,'TexCoord');oi=N(t,'ObjectInfo');mp=N(t,'Mapping');mp.inputs['Scale'].default_value=(9,9,.8) if vert else (.8,9,9);t.links.new(tc.outputs['Object'],mp.inputs['Vector'])
    ad=N(t,'VectorMath',operation='ADD');mu=N(t,'VectorMath',operation='SCALE');mu.inputs['Scale'].default_value=40;cb=N(t,'CombineXYZ');[t.links.new(oi.outputs['Random'],cb.inputs[i]) for i in range(3)];t.links.new(cb.outputs[0],mu.inputs[0]);t.links.new(mp.outputs[0],ad.inputs[0]);t.links.new(mu.outputs[0],ad.inputs[1])
    no=N(t,'TexNoise',Scale=1.6,Detail=10,Roughness=.65,Distortion=1.4);t.links.new(ad.outputs[0],no.inputs['Vector']);rp=ramp(t,no.outputs[0],[(.28,a),(.5,tuple((p+q)/2 for p,q in zip(a,c))),(.72,c)])
    hv=N(t,'HueSaturation');ma=N(t,'MapRange');ma.inputs['To Min'].default_value=.6;ma.inputs['To Max'].default_value=1.2;t.links.new(oi.outputs['Random'],ma.inputs[0]);t.links.new(ma.outputs[0],hv.inputs['Value']);t.links.new(rp.outputs[0],hv.inputs['Color']);t.links.new(hv.outputs[0],b.inputs['Base Color']);bump(t,b,no.outputs[0],.5,.03);return m
def dirt(n,k=1):
    m,t,b=nodes(n);b.inputs['Roughness'].default_value=.95;tc=N(t,'TexCoord');a=N(t,'TexNoise',Scale=.55,Detail=12,Roughness=.68);c=N(t,'TexNoise',Scale=5,Detail=10,Roughness=.72);v=N(t,'TexVoronoi',Scale=7);g=N(t,'Mapping');g.inputs['Scale'].default_value=(.35,.35,1.6)
    t.links.new(tc.outputs['Object'],g.inputs[0]);t.links.new(g.outputs[0],a.inputs['Vector']);t.links.new(tc.outputs['Object'],c.inputs['Vector']);t.links.new(tc.outputs['Object'],v.inputs['Vector'])
    r1=ramp(t,a.outputs[0],[(.32,(.055*k,.030*k,.018*k)),(.5,(.13*k,.072*k,.040*k)),(.68,(.23*k,.135*k,.075*k))]);r2=ramp(t,c.outputs[0],[(.3,(.35,.33,.32)),(.65,(1.15,1.1,1.05))]);mx=N(t,'MixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(r1.outputs[0],mx.inputs[1]);t.links.new(r2.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],b.inputs['Base Color'])
    h=N(t,'Math',operation='ADD');t.links.new(c.outputs[0],h.inputs[0]);t.links.new(v.outputs[0],h.inputs[1]);bump(t,b,h.outputs[0],1,.16);return m
def brick(n,a,c,mo,w=.3,h=.1,r=.85,coat=0,ms=.012,rows=True,off=.5):
    m,t,b=nodes(n);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;tc=N(t,'TexCoord');sp=N(t,'SeparateXYZ');cb=N(t,'CombineXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0]);ad=N(t,'Math',operation='ADD');t.links.new(sp.outputs[0],ad.inputs[0]);t.links.new(sp.outputs[1],ad.inputs[1]);t.links.new(ad.outputs[0],cb.inputs[0]);t.links.new(sp.outputs[2],cb.inputs[1])
    bt=N(t,'TexBrick',Scale=1);bt.offset=off;bt.inputs['Brick Width'].default_value=w;bt.inputs['Row Height'].default_value=h;bt.inputs['Mortar Size'].default_value=ms;bt.inputs['Mortar Smooth'].default_value=.3;bt.inputs['Color1'].default_value=(*a,1);bt.inputs['Color2'].default_value=(*c,1);bt.inputs['Mortar'].default_value=(*mo,1);t.links.new(cb.outputs[0],bt.inputs['Vector'])
    no=N(t,'TexNoise',Scale=6,Detail=8);t.links.new(tc.outputs['Object'],no.inputs['Vector']);r2=ramp(t,no.outputs[0],[(.3,(.72,.72,.72) if coat==0 else (.95,.95,.95)),(.7,(1.1,1.1,1.1))]);mx=N(t,'MixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(bt.outputs[0],mx.inputs[1]);t.links.new(r2.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],b.inputs['Base Color'])
    iv=N(t,'Math',operation='SUBTRACT');iv.inputs[0].default_value=1;t.links.new(bt.outputs['Fac'],iv.inputs[1]);bump(t,b,iv.outputs[0],.7,.02);return m
def glow(n,c,e):
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();q=N(t,'Emission',Strength=e);q.inputs[0].default_value=(*c,1);o=N(t,'OutputMaterial');t.links.new(q.outputs[0],o.inputs[0]);return m
# ---------- shapes ----------
def box(X,Y,X2,Y2,d0,d1,m,bev=.015,rot=0):
    a,b=P(X,Y2,d0),P(X2,Y,d1);bpy.ops.mesh.primitive_cube_add(size=1,location=(a+b)/2,rotation=(0,rot,0));o=bpy.context.object;o.scale=[max(.004,abs(q)) for q in b-a];bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=3
    o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    k=o.modifiers.new('n','WEIGHTED_NORMAL') if bev else None;return o
def shape(poly,d0,d1,m,bev=.0):
    c=D.curves.new('s','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=(d1-d0)/2-bev;c.bevel_depth=bev;c.bevel_resolution=3
    for q in (poly.geoms if hasattr(poly,'geoms') else [poly]):
        for r in [q.exterior,*q.interiors]:
            z=list(r.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(z)-1);s.use_cyclic_u=True
            for i,(X,Y) in enumerate(z):v=P(X,Y);s.points[i].co=(v.x,v.z,0,1)
    o=link(D.objects.new('s',c));o.rotation_euler=(pi/2,0,0);o.location=(0,(d0+d1)/2,0);c.materials.append(m);return o
def arcp(X,Y,r,a,b,n=20):return [(X+math.cos(a+(b-a)*i/n)*r,Y+math.sin(a+(b-a)*i/n)*r) for i in range(n+1)]
def quad(p,c,q,n=14):return [((1-t)**2*p[0]+2*t*(1-t)*c[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*c[1]+t*t*q[1]) for t in [i/n for i in range(n+1)]]
def halfpipe(pts,ro,ri,mo,mi,d=0,bands=()):
    """a pipe cut open toward the camera"""
    V,F,M=[],[],[];n=14;v=[P(*p,d) for p in pts]
    for i,p in enumerate(v):
        t=(v[min(i+1,len(v)-1)]-v[max(i-1,0)]).normalized();u=Vector((-t.z,0,t.x))
        for r in(ro,ri):
            for j in range(n+1):a=pi*j/n;V.append(p+u*math.cos(a)*r+Vector((0,1,0))*math.sin(a)*r)
    w=2*(n+1)
    for i in range(len(v)-1):
        for j in range(n):
            a=i*w+j;F.append((a,a+1,a+w+1,a+w));M.append(0);b=i*w+n+1+j;F.append((b,b+w,b+w+1,b+1));M.append(1)
        for a,b in((0,n+1),(n,2*n+1)):F.append((i*w+a,i*w+b,(i+1)*w+b,(i+1)*w+a));M.append(0)
    me=D.meshes.new('hp');me.from_pydata(V,[],F);me.materials.append(mo);me.materials.append(mi)
    for p,k in zip(me.polygons,M):p.material_index=k;p.use_smooth=True
    o=link(D.objects.new('hp',me));k=o.modifiers.new('e','EDGE_SPLIT');k.split_angle=.8
    for X,Y in bands: # flanges with bolts
        for s in(-1,1):
            q=(X+s*(ro*100+3),Y);box(q[0]-7,q[1]-5,q[0]+7,q[1]+5,-.03,.2,mo,.02);bpy.ops.mesh.primitive_uv_sphere_add(radius=.03,location=P(*q,-.04));bpy.context.object.data.materials.append(mo)
    return o
def tube(pts,r,m,tip=None,smooth=True):
    c=D.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=3 if len(pts)>2 else 2
    R=r if isinstance(r,(list,tuple)) else [r]*len(pts)
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=R[i]
    o=link(D.objects.new('t',c));c.materials.append(m);return o
def ball(p,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,location=p,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m)
    for q in o.data.polygons:q.use_smooth=True
    return o
def light(kind,loc,e,c,size=1,to=None,ang=.05):
    L=D.lights.new('l',kind);L.energy=e;L.color=c
    if kind=='AREA':L.size=size
    elif kind=='SUN':L.angle=ang
    else:L.shadow_soft_size=size
    o=link(D.objects.new('l',L));o.location=loc
    if to is not None:o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
NOW=TG=='new';SPR=TG.split(':')[0] in('tank','fl','box','p0','p1','rv','vpipe','man')
iron=plain('iron',(.20,.215,.24),.42,.85,nb=.35,ns=14,var=.5);wet=plain('wet',(.018,.017,.02),.22,.2,nb=.3,ns=10);brass=plain('brass',(.62,.38,.13),.3,1,nb=.1,var=.3);copper=plain('copper',(.60,.27,.13),.32,1,nb=.1,var=.35)
oak=wood('oak',(.055,.028,.014),(.21,.115,.055));oakh=wood('oakh',(.07,.036,.018),(.25,.14,.07),False);stone=[plain(f'st{i}',(.105+.035*i,.10+.034*i,.10+.033*i),.9,nb=.8,ns=9,var=.35) for i in range(3)]
# ---------- the set ----------
def blocks(X,Y,X2,Y2,h,d0,d1,vertical=True):
    y=Y;i=0
    while y<Y2-2:
        j=RN.uniform(-3,3);box(X+j,y+1,X2+j,min(y+h-1,Y2),d0+RN.uniform(-.05,.03),d1,stone[i%3 if RN.random()>.4 else RN.randrange(3)],.035);y+=h;i+=1
def ground(holes,k=1):
    base=Polygon([(-1500,1200),(2300,1200),(2300,3400),(-1500,3400)]);R=RN
    def wob(p,a=5):
        e=LineString(p.exterior.coords);n=int(e.length/14);return Polygon([(q.x+R.uniform(-a,a),q.y+R.uniform(-a,a)) for q in(e.interpolate(i/n,normalized=True) for i in range(n))]).buffer(0)
    dm=dirt('dirt',k);g=base.difference(unary_union([wob(h) for h in holes])) if holes else base;shape(g,0,3.2,dm);box(-1500,1200.5,2300,3400,3.2,3.3,dirt('dback',k*.35),0)
    box(-1500,1200,2300,1206,3.2,60,dm,0)
    peb=[plain(f'pb{i}',c,.95,nb=.9,ns=12,var=.5) for i,c in enumerate([(.10,.08,.065),(.15,.125,.105),(.075,.06,.052)])]
    for i in range(420): # stones and pebbles sitting in the cut earth
        X,Y=R.uniform(-740,1500),R.uniform(1215,2690);r=R.choice([.03,.04,.05,.07,.1,.15])*R.uniform(.7,1.2)
        if holes and any(h.buffer(16).contains(__import__('shapely').geometry.Point(X,Y)) for h in holes):continue
        o=ball(P(X,Y,.05),(r*R.uniform(.8,1.4),r*.8,r*R.uniform(.6,1)),peb[R.randrange(3)],(0,R.uniform(0,3),0))
def houseshell():
    m=brick('hb',(.20,.075,.045),(.29,.12,.07),(.12,.10,.09),.2,.075) if not NOW else brick('hb',(.42,.17,.11),(.52,.24,.16),(.5,.47,.43),.2,.075)
    for a,b in((608,640),(1160,1192)):box(a,622,b,1200,-.12,4,m,.01)
    fl=oakh if not NOW else wood('fl',(.20,.11,.055),(.42,.26,.14),False)
    for i in range(3):box(606+i*196,1194,606+(i+1)*196-1,1216,-.14,4,fl,.02)
    for i in range(3):box(596+i*203,604,596+(i+1)*203-1,628,-.2,4,fl,.02)
    for i in range(6):box(640,628,1160,644,.35+i*.7,.55+i*.7,fl,.02)
    # roof: attic wall and two tiled slopes
    sh=plain('shin',(.05,.04,.045) if not NOW else (.20,.075,.05),.8,nb=.5,ns=6,var=.5);shape(Polygon([(600,606),(900,428),(1200,606)]),1.2,4,oak);L=math.hypot(330,196)
    for s in(-1,1):
        n=11
        for i in range(n):
            t=(i+.5)/n;cx,cy=900+s*330*t,410+196*t;w=L/n*.62
            for k in range(7):box(cx-w,cy-6,cx+w,cy+6,-.4+k*.68,.26+k*.68,sh,.02,s*math.atan2(196,330)-s*.05)
    for X in(700,800,900,1000,1100):box(X-6,606-(178-abs(X-900)*.593),X+6,606,.9,1.1,oak,.01)
if not SPR:
    HO=[Polygon([(332,1190),(342,1334),(436,1330),(446,1190)]),Polygon([(-190,1100),(60,1100),(60,1752),(-190,1752)])] if not NOW else [Polygon([(966,1150),(1014,1150),(1014,3300),(966,3300)])]
    if TG in('pit','sewer'):HO.append(Polygon([(862,1412),(1154,1412),(1154,1644),(862,1644)]) if TG=='pit' else Polygon([(-1500,1846),(2300,1846),(2300,2140),(-1500,2140)]))
    ground(HO,1.0 if not NOW else 1.35);houseshell()
    for i in range(46): # wet cobbles beside the house
        X=-740+i*48
        if -230<X<75 or 300<X<470 or 590<X<1200:continue
        box(X,1194,X+45,1206,-.05,.5,stone[i%3],.04)
        for d in range(1,7):box(X+(d%2)*22,1195,X+45+(d%2)*22,1204,.55*d,.55*d+.5,stone[(i+d)%3],.04)
if TG in('old','pit','sewer'):
    # back wall: separate boards
    for i in range(13):
        a=640+i*40;box(a,640,a+39,1196,3.9+RN.uniform(-.03,.03),4.05,oak,.012)
    for Y in(700,1150):box(640,Y,1160,Y+13,3.78,3.9,oakh,.015)
    for a,b,c,d in((686,694,786,702),(686,790,786,800),(686,694,694,800),(778,694,786,800),(730,694,737,800),(686,744,786,750)):box(a,b,c,d,3.6,3.85,oakh,.01)
    box(690,698,782,796,3.8,3.86,glow('nite',(.05,.09,.24),1.0),0)
    box(1096,1034,1158,1041,2.6,3.6,oakh,.02);lm=glow('lamp',(1,.60,.22),16);ball(P(1126,1010,3),(.045,.045,.10),lm);box(1114,986,1138,990,2.88,3.12,brass,.01);box(1114,1029,1138,1034,2.88,3.12,brass,.01)
    for a in(1115,1136):tube([P(a,988,2.9),P(a,1031,2.9)],.008,brass)
    # bucket, broom, hooks with rope
    tube([P(676,1194,3),P(674,1140,3)],[.17,.21],oakh);tube([P(1146,1192,3.2),P(1130,960,3.7)],.022,oakh);tube([P(1147,1194,3.2),P(1143,1150,3.3)],[.12,.05],plain('straw',(.42,.30,.12),.9,nb=.8,ns=30))
    # night city: rows of houses fading into fog
    for row,(d,n,zz) in enumerate([(9,20,1),(17,26,1.5),(30,30,2.3)]):
        k=(.030+.022*row);hm=[plain(f'h{row}{i}',(k*(1+.5*i),k*(1.05+.35*i),k*(1.5+.3*i)),.95,nb=.4,ns=3) for i in range(3)];wn=glow(f'w{row}',(1,.52,.18),2.6-.6*row)
        for i in range(n):
            a=-1100+i*2900/n+RN.uniform(-14,14);w=2900/n*.96;h=RN.uniform(170,300)*zz*.72;q=RN.choice(hm);box(a,1200-h,a+w,1200,d,d+4,q,0);shape(Polygon([(a-5,1200-h),(a+w/2,1200-h-w*.62),(a+w+5,1200-h)]),d-.1,d+4,q);box(a+w*.68,1200-h-w*.62,a+w*.8,1200-h,d+1,d+1.5,q,0)
            for u in range(2):
                for v in range(3):
                    if RN.random()<.36:X=a+w*(.2+.42*u);Y=1200-h+22+v*52;box(X,Y,X+w*.17,Y+24,d-.04,d,wn,0)
    # the grand building across the river
    pm=plain('pm',(.33,.27,.19),.88,nb=.7,ns=7,var=.4);pd=plain('pd',(.05,.05,.065),.7,nb=.3)
    W_=[Polygon([(-610+i*106,1030),(-610+i*106,906),(-575+i*106,884),(-540+i*106,906),(-540+i*106,1030)]) for i in range(4)];shape(Polygon([(-660,800),(-210,800),(-210,1200),(-660,1200)]).difference(unary_union(W_)),.3,.9,pm,.01);box(-660,800,-210,1200,2.2,3,pm,0);box(-656,860,-214,1060,2.1,2.2,glow('pw',(1,.55,.2),.55),0)
    for i in range(5):
        X=-664+i*113;box(X-9,770,X+9,1200,.02,.4,pm,.03);tube([P(X,772,.2),P(X,728,.2)],[.12,.005],pm)
    for i in range(23):box(-658+i*19.8,786,-648+i*19.8,801,.25,.5,pm,.01)
    for Y in(850,1052,1120):box(-664,Y,-206,Y+8,.15,.4,pm,.02)
    box(-744,560,-658,1200,.0,1.1,pm,.03)
    for Y in(560,700,860,1020):box(-750,Y,-652,Y+10,-.06,1.1,pm,.02)
    bpy.ops.mesh.primitive_cylinder_add(radius=.31,depth=.05,location=P(-701,630,-.03),rotation=(pi/2,0,0));bpy.context.object.data.materials.append(glow('cl',(1,.86,.55),1.3))
    for q in((0,-22),(15,8)):tube([P(-701,630,-.07),P(-701+q[0],630+q[1],-.07)],.017,pd)
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.66,radius2=.02,depth=1.5,location=P(-701,485,.5),rotation=(0,0,pi/4));bpy.context.object.data.materials.append(pd)
    # river: stone banks and dark water
    for X in(-226,60):blocks(X,1192,X+40,1766,29,-.12,1.4)
    wm,t,b=nodes('water');b.inputs['Base Color'].default_value=(.03,.065,.075,1);b.inputs['Roughness'].default_value=.12;tc=N(t,'TexCoord');no=N(t,'TexNoise',Scale=3,Detail=5);t.links.new(tc.outputs['Object'],no.inputs['Vector']);bump(t,b,no.outputs[0],.35,.05);box(-190,1470,62,1756,.1,3.1,wm,0)
    if TG=='pit':
        blocks(840,1406,864,1650,30,-.08,1.8);blocks(1152,1406,1176,1650,30,-.08,1.8)
        for i in range(10):box(844+i*33,1642,876+i*33,1664,-.08+RN.uniform(-.03,.03),1.8,stone[i%3],.03)
        for r in range(8):
            for q in range(10):box(850+q*32+(r%2)*14,1412+r*29,881+q*32+(r%2)*14,1440+r*29,1.6+RN.uniform(-.04,.04),1.9,stone[RN.randrange(3)],.03)
    if TG=='sewer':
        br=brick('sb',(.10,.042,.030),(.16,.075,.052),(.10,.085,.075),.26,.085)
        for i in range(90):
            X=-900+i*30
            for Y in(1822,1832+0):pass
        for r in range(3):
            for i in range(96):
                X=-780+i*24+(r%2)*12;c=[(.12,.05,.036),(.16,.07,.05),(.085,.038,.03)][RN.randrange(3)];m_=D.materials.get(f'sq{c[0]}') or plain(f'sq{c[0]}',c,.88,nb=.6,ns=12)
                box(X,1812+r*12,X+23,1823+r*12,-.08+RN.uniform(-.02,.02),.5,m_,.012);box(X,2138+r*12,X+23,2149+r*12,-.08+RN.uniform(-.02,.02),.5,m_,.012)
        # curved back wall of the tunnel
        V=[];F=[]
        for j in range(17):
            a=-pi/2+pi*j/16
            for X in(-900,1700):v=P(X,1993+math.sin(a)*150,.3+math.cos(a)*2.4);V.append(v)
        for j in range(16):F.append((2*j,2*j+1,2*j+3,2*j+2))
        me=D.meshes.new('tn');me.from_pydata(V,[],F);me.materials.append(br);o=link(D.objects.new('tn',me))
        for p in me.polygons:p.use_smooth=True
        for i in range(6):light('POINT',P(-560+i*400,1890,.9),26,(1,.62,.3),.12)
    # sky
    sk=D.materials.new('sky');sk.use_nodes=True;t=sk.node_tree;t.nodes.clear();tc=N(t,'TexCoord');mp=N(t,'Mapping');mp.inputs['Scale'].default_value=(.045,.045,.12);no=N(t,'TexNoise',Scale=1.3,Detail=9,Roughness=.6);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],no.inputs['Vector']);c=ramp(t,no.outputs[0],[(.36,(.008,.014,.045)),(.55,(.025,.042,.10)),(.74,(.10,.13,.21))]);e=N(t,'Emission',Strength=1.15);t.links.new(c.outputs[0],e.inputs[0]);o=N(t,'OutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);box(-3500,-1800,4200,1200,58,58.2,sk,0)
    fog=D.materials.new('fog');fog.use_nodes=True;t=fog.node_tree;t.nodes.clear()
if NOW:
    tl=brick('tile',(.80,.83,.82),(.86,.88,.87),(.52,.55,.55),.42,.21,.12,.6,.008);box(640,842,1160,1196,3.9,4.05,tl,0);box(640,640,1160,842,3.9,4.05,plain('pl',(.44,.56,.53),.8,nb=.1),0);box(640,834,1160,846,3.82,3.95,plain('tr',(.85,.86,.84),.35),.02)
    for i in range(14):box(641+i*37,1190,677+i*37,1195.5,0,4,plain(f'ft{i%2}',(.62,.62,.6) if i%2 else (.17,.19,.2),.25,coat=.4),.01)
    box(686,690,800,812,3.86,3.9,glow('day',(.75,.88,1),3.2),0);wh=plain('wh',(.86,.86,.84),.35)
    for a,b,c,d in((680,684,806,693),(676,808,810,820),(680,684,689,812),(797,684,806,812),(740,684,746,812),(686,746,800,751)):box(a,b,c,d,3.6,3.86,wh,.015)
    tube([P(664,905,3.7),P(742,905,3.7)],.02,brass);tw=plain('tw',(.50,.17,.10),.95,nb=.7,ns=40)
    box(672,903,734,1030,3.6,3.74,tw,.04)
    box(858,700,960,812,3.8,3.88,oakh,.03);box(866,708,952,804,3.76,3.8,plain('art',(.30,.40,.42),.7,var=.7,ns=8),.0)
    pot=plain('pot',(.62,.30,.17),.7,nb=.2);tube([P(706,1192,1.6),P(706,1146,1.6)],[.18,.24],pot);lf=plain('lf',(.05,.17,.06),.45,var=.5)
    for i in range(16):
        a=i*2.4;r=.35+.03*i;p=P(706,1150,1.6);q=p+Vector((math.cos(a)*r*.5,math.sin(a)*r*.4,.45+.05*i));tube([p,p+(q-p)*.6+Vector((0,0,.16)),q+Vector((math.cos(a)*.16,math.sin(a)*.1,-.10))],[.012,.075,.004],lf)
    # today's version, cut open. the bend is inside the porcelain
    por=plain('por',(.88,.89,.89),.10,coat=1,var=.02);sec=plain('sec',(.80,.81,.80),.35,var=.05);TW=[(884,1150),*arcp(918,1138,30,2.3,.5,14),(952,1132),*arcp(971,1124,19,pi,2*pi,16),(990,1200)]
    outer=Polygon([(814,1080),*quad((814,1080),(814,1140),(858,1160)),(866,1194),(1016,1194),(1016,1080)]).buffer(0);bowl=Polygon([(828,1060),*quad((828,1088),(830,1136),(868,1156)),*quad((868,1156),(892,1172),(912,1160)),*quad((912,1160),(940,1136),(944,1088)),(944,1060)]).buffer(0);cav=bowl.union(LineString(TW).buffer(13,cap_style=2)).union(Polygon([(977,1150),(1003,1150),(1003,1210),(977,1210)]))
    shape(outer.difference(cav),0,.55,sec,.014);shape(outer.buffer(-1),.55,1.35,por,.02)
    for a,b in((808,832),(940,960)):box(a,1070,b,1082,-.03,.55,por,.04)
    box(808,1070,960,1082,.55,1.3,por,.05);o=box(944,940,955,1072,.1,1.25,por,.05,-.12)
    for a,b,c,d in((962,962,969,1071),(1053,962,1060,1071),(962,1071,1060,1080)):box(a,b,c,d,0,.8,por,.012)
    box(964,964,1058,1078,.6,.8,por,.01);box(956,951,1066,964,-.04,.86,por,.035)
    ch=plain('ch',(.8,.82,.84),.12,1);tube([P(962,986,.2),P(950,986,.1)],.035,ch);tube([P(951,986,.08),P(938,996,-.02)],.026,ch)
    tube([P(1160,978,.3),P(1030,978,.3)],.045,copper);box(1026,971,1042,990,.18,.42,brass,.02);halfpipe([(990,1196),(990,2700)],.22,.16,iron,wet)
# ---------- see-through pieces ----------
PIPE0=[(905,1186),(905,1425)];PIPE1=[(905,1186),(905,1272),*arcp(945,1272,40,pi,0),(985,1250),*arcp(1020,1250,35,pi,2*pi),(1055,1425)]
if TG=='p0':halfpipe(PIPE0,.22,.16,iron,wet,bands=[(905,1224),(905,1396)])
if TG=='p1':halfpipe(PIPE1,.22,.16,iron,wet,bands=[(905,1224),(1055,1396)])
if TG=='rv':halfpipe([(880,1452),(56,1478)],.21,.15,iron,wet)
if TG=='vpipe':halfpipe([(1055,1370),(1055,1870)],.22,.16,iron,wet,bands=[(1055,1500),(1055,1720)])
if TG=='fl':halfpipe([(1055,776),(1055,1062),*arcp(1030,1062,25,0,pi/2),(975,1092)],.105,.065,copper,wet)
if TG=='tank':
    for a,b,c,d in((1000,690,1008,776),(1104,690,1112,776),(1000,776,1112,784)):box(a,b,c,d,0,.95,iron,.012)
    box(1002,692,1110,782,.8,.95,plain('tin',(.045,.05,.06),.5,.5,nb=.3),.01)
    for a in(1004,1108):
        for i in range(4):ball(P(a,702+i*24,-.02),(.022,.022,.022),iron)
    box(996,784,1012,792,0,.9,brass,.02);box(1100,784,1116,792,0,.9,brass,.02)
    tube([P(1165,706,.3),P(1090,706,.3)],.05,copper);box(1078,698,1096,722,.16,.44,brass,.02);tube([P(1087,712,.12),P(1087,728,.12)],.03,brass)
    tube([P(1012,708,-.08),P(930,722,-.08)],.022,iron)
if TG=='box':
    dk=wood('dk',(.03,.014,.008),(.13,.062,.03));dh=wood('dh',(.04,.018,.010),(.15,.07,.035),False)
    for i in range(6):box(824+i*26.6,1090,824+(i+1)*26.6-.8,1196,-.25,1.1,dk,.014)
    for Y in(1096,1180):box(820,Y,988,Y+12,-.31,1.1,dh,.02)
    box(816,1073,992,1090,-.33,1.15,dh,.035)
    for X in(842,956):box(X,1070,X+11,1196,-.345,1.17,iron,.01)
    box(893,1080,917,1112,-.39,-.3,brass,.015);bpy.ops.mesh.primitive_torus_add(major_radius=.055,minor_radius=.014,location=P(905,1112,-.42),rotation=(pi/2,0,0));bpy.context.object.data.materials.append(brass)
if TG.startswith('man'):
    po=TG[4:];O=P(375,1200,0);coat=plain('coat',(.045,.075,.085),.92,nb=.45,ns=42,var=.35);dkc=plain('trs',(.03,.028,.032),.95,nb=.4,ns=40);skin=plain('skin',(.50,.27,.17),.55,sss=.15,var=.1);lea=plain('lea',(.045,.025,.016),.45,nb=.25);felt=plain('felt',(.028,.025,.027),.95,nb=.3,ns=50);sc_=plain('scarf',(.30,.075,.05),.95,nb=.6,ns=40)
    V3=lambda x,y,z:O+Vector((x,y,z));lean={'nose':-.10,'lantern':.10,'reach':.05,'shield':-.04}.get(po,.02)
    def up(x,y,z):return V3(x+lean*max(0,z-1.0),y,z)
    for s,dx in((-1,.13),(1,-.10)):
        tube([V3(dx*.2,s*.10,1.42),V3(dx+.05,s*.11,.78),V3(dx,s*.11,.13)],[.135,.095,.075],dkc);ball(V3(dx+.085,s*.11,.07),(.17,.075,.07),lea);tube([V3(dx,s*.11,.08),V3(dx-.005,s*.11,.42)],[.088,.093],lea)
    prof=[(.80,.30,.29,-.02),(1.05,.265,.27,-.01),(1.32,.225,.245,0),(1.52,.205,.23,.01),(1.75,.215,.25,.02),(2.0,.225,.275,.02),(2.18,.20,.28,.01),(2.30,.145,.235,0),(2.38,.085,.12,.01)];V=[];F=[];n=72
    for k,(z,rx,ry,ox) in enumerate(prof):
        for i in range(n):
            a=2*pi*i/n;f=1+max(0,(1.6-z))*.075*math.sin(a*8+z*2.2)+.012*math.sin(a*5+z*9);V.append(up(ox+math.cos(a)*rx*f,math.sin(a)*ry*f,z+(.02*math.sin(a*8) if k==0 else 0)))
    for k in range(len(prof)-1):
        for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    me=D.meshes.new('c');me.from_pydata(V,[],F);me.materials.append(coat);o=link(D.objects.new('c',me));o.modifiers.new('s','SUBSURF').render_levels=2;q=o.modifiers.new('so','SOLIDIFY');q.thickness=.02
    for p in me.polygons:p.use_smooth=True
    bpy.ops.mesh.primitive_torus_add(major_radius=.205,minor_radius=.022,location=up(.01,0,1.52));o=bpy.context.object;o.scale=(1,1.12,1.6);o.data.materials.append(lea)
    for i,r in enumerate((.115,.10)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.052,location=up(.015,0,2.37+i*.055),rotation=(.1,.12,0));bpy.context.object.data.materials.append(sc_)
    hd={'nose':-.10,'shield':-.32,'lantern':.22,'reach':-.30}.get(po,.10);bx=D.objects.new('hd',None);link(bx);bx.location=up(.03,0,2.47)
    def H(o):o.parent=bx;return o
    H(ball((.02,0,.17),(.158,.132,.185),skin));H(ball((.055,0,.075),(.115,.10,.11),skin));o=H(ball((.178,0,.135),(.045,.026,.034),skin));H(ball((.165,0,.165),(.028,.02,.05),skin))
    hair=plain('hair',(.03,.017,.010),.7,nb=.6,ns=50);H(ball((-.045,0,.19),(.142,.140,.165),hair));H(ball((-.005,-.128,.125),(.028,.018,.042),skin));H(ball((.035,-.115,.10),(.035,.03,.07),hair))
    ew=plain('ew',(.8,.78,.74),.2);eb=plain('eb',(.012,.008,.006),.1);H(ball((.138,-.062,.178),(.022,.02,.016),ew));H(ball((.152,-.068,.178),(.011,.012,.012),eb));H(ball((.140,-.066,.213),(.034,.02,.009),hair));H(ball((.158,-.03,.062),(.022,.032,.007),plain('lip',(.33,.13,.10),.5)))
    bpy.ops.mesh.primitive_cylinder_add(radius=.265,depth=.016,location=(.0,0,.262),rotation=(0,.06,0));o=H(bpy.context.object);o.data.materials.append(felt);k=o.modifiers.new('b','BEVEL');k.width=.007;tube_=tube([Vector((0,0,.262)),Vector((-.005,0,.36)),Vector((-.012,0,.43))],[.158,.152,.128],felt);H(tube_);b2=tube([Vector((0,0,.268)),Vector((0,0,.305))],[.161,.160],sc_);H(b2);bx.rotation_euler=(0,hd,0)
    def arm(s,e,h,glove=True):
        a=up(.0,s*.235,2.22);e_=up(*e);h_=up(*h);tube([a,a+(e_-a)*.5,e_,e_+(h_-e_)*.5,h_],[.105,.098,.088,.076,.066],coat);d=(h_-e_).normalized();ball(h_+d*.045,(.06,.05,.055),skin);tube([h_+d*.05,h_+d*.12+Vector((0,-.01,0)),h_+d*.155+Vector((0,-.01,-.02))],[.042,.036,.02],skin);tube([h_+d*.04+Vector((0,-.03,0)),h_+d*.10+Vector((.01,-.055,.03))],[.022,.015],skin);tube([h_-d*.05,h_-d*.01],[.074,.074],lea);return h_+d*.09
    if po=='idle':arm(1,(-.10,.31,1.78),(-.02,.30,1.38));arm(-1,(-.08,-.31,1.78),(.06,-.32,1.38))
    if po=='reach':arm(1,(-.05,.31,1.80),(.12,.28,1.42));arm(-1,(.33,-.28,2.40),(.68,-.20,2.74))
    if po=='nose':arm(1,(-.02,.31,1.78),(.16,.28,1.45));h=arm(-1,(.30,-.30,1.98),(.27,-.12,2.42));ball(h+Vector((-.03,.03,.02)),(.07,.07,.10),plain('hk',(.8,.78,.72),.9,nb=.5,ns=30))
    if po=='shield':arm(1,(.18,.32,2.50),(.12,.20,2.98));arm(-1,(.32,-.32,2.44),(.20,-.18,2.92))
    if po=='lantern':
        arm(1,(-.08,.31,1.78),(.10,.25,1.42));h=arm(-1,(.12,-.31,1.86),(.46,-.26,1.72));gl=glow('gl',(1,.55,.18),22);ball(h+Vector((0,0,-.36)),(.035,.035,.075),gl)
        for z in(-.20,-.50):tube([h+Vector((0,0,z)),h+Vector((0,0,z-.03))],[.105,.105],brass)
        for a in range(4):tube([h+Vector((math.cos(a*pi/2+.6)*.085,math.sin(a*pi/2+.6)*.085,-.21)),h+Vector((math.cos(a*pi/2+.6)*.085,math.sin(a*pi/2+.6)*.085,-.5))],.009,brass)
        tube([h+Vector((-.07,0,-.2)),h+Vector((0,0,0)),h+Vector((.07,0,-.2))],.008,brass);light('POINT',h+Vector((.02,-.28,-.34)),26,(1,.55,.2),.08)
# ---------- light ----------
W=D.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background']
if NOW:
    bg.inputs[0].default_value=(.75,.85,1,1);bg.inputs[1].default_value=.55;light('AREA',(-3,-14,9),1500,(1,.95,.88),6,P(900,1000,1));light('AREA',P(760,740,3.2),130,(.85,.93,1),1.2,P(930,1150,.5));light('AREA',(9,-10,-4),380,(1,.9,.8),5,P(930,1300,0))
else:
    bg.inputs[0].default_value=(.10,.15,.32,1);bg.inputs[1].default_value=.55;light('SUN',(-10,-20,18),1.15 if not SPR else .9,(.55,.68,1),to=(4,2,-2),ang=.12)
    light('AREA',(5,-16,-7),900 if TG!='sewer' else 1500,(1,.80,.62),9,(4,0,-6))   # soft front light so the cut earth reads
    if not SPR:light('POINT',P(1126,1005,2.6),115,(1,.55,.22),.10);light('AREA',P(900,660,1.6),75,(1,.62,.32),2.2,P(900,1200,1.6));light('AREA',P(900,900,-6),150,(1,.72,.45),2.5,P(900,950,2))
    elif TG.startswith('man'):
        if 'lantern' not in TG:light('AREA',P(375,1000,0)+Vector((4,-2.2,1.2)),190,(1,.60,.28),1.6,P(375,1020,0));light('AREA',P(375,1000,0)+Vector((-1,-6,1)),120,(1,.75,.5),2.5,P(375,1040,0))
        else:light('AREA',P(375,1000,0)+Vector((-3,-3,3)),90,(.55,.7,1),2,P(375,1040,0))
        light('AREA',P(375,1000,0)+Vector((-2.5,2.5,2.2)),150,(.5,.66,1),1.4,P(375,1000,0))
    else:light('AREA',P((X0+X1)/2,Y0,0)+Vector((1.5,-5,2)),160,(1,.68,.40),2,P((X0+X1)/2,(Y0+Y1)/2,0))
# ---------- camera: every piece shares it ----------
C=D.cameras.new('c');co=link(D.objects.new('c',C));S.camera=co;co.location=(0,-60,6);co.rotation_euler=(pi/2,0,0);C.sensor_fit='HORIZONTAL';C.sensor_width=36;C.lens=36*60/(FW/100);C.shift_y=((1200-(FY+FH/2))/100-6)/(FW/100);C.clip_end=300
R=S.render;R.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=SM;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=5;Y.diffuse_bounces=3;Y.glossy_bounces=3;Y.transmission_bounces=2;Y.caustics_reflective=False;Y.caustics_refractive=False;Y.sample_clamp_indirect=4;Y.use_adaptive_sampling=True;Y.adaptive_threshold=.03
R.resolution_x=round(FW*PX);R.resolution_y=round(FH*PX);R.resolution_percentage=100;R.use_border=True;R.use_crop_to_border=True;R.border_min_x=(X0-FX)/FW;R.border_max_x=(X1-FX)/FW;R.border_max_y=1-(Y0-FY)/FH;R.border_min_y=1-(Y1-FY)/FH
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.55 if not NOW else 0
R.film_transparent=SPR;I=R.image_settings;I.file_format='PNG' if OUT.endswith('png') else 'JPEG';I.color_mode='RGBA' if SPR else 'RGB';I.quality=93;R.filepath=OUT
import time;q=time.time();bpy.ops.render.render(write_still=True);print('DONE',TG,round(time.time()-q))
