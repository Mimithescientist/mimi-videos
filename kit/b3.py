"""Shared Blender helpers for realistic scenes: materials, shapes, lights, people. from b3 import *"""
import bpy,math,sys,random,os
from mathutils import Vector,Matrix
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
OXc=375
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
MEMO={}
def memo(f):   # the same material asked for twice is made once (animation rebuilds people every frame)
    def g(*a,**k):
        q=(f.__name__,repr(a),repr(sorted(k.items())))
        if q not in MEMO:MEMO[q]=f(*a,**k)
        return MEMO[q]
    return g
plain,wood,brick,glow,dirt=map(memo,(plain,wood,brick,glow,dirt))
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

def bx(x0,y0,z0,x1,y1,z1,m,bev=.015,par=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(abs(x1-x0),abs(y1-y0),abs(z1-z0));bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler=rot
    if bev:k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=3;k.limit_method='ANGLE'
    o.data.materials.append(m)
    if par:o.parent=par
    return o
def cyl(p,q,r,m,par=None,r2=None,seg=40):
    p,q=Vector(p),Vector(q);d=q-p;bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(p+q)/2);o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    k=o.modifiers.new('b','BEVEL');k.width=min(.012,r*.2);k.segments=2;k.limit_method='ANGLE'
    if par:o.parent=par
    return o
def torus(R_,r_,loc,rot,m,par=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,location=loc,rotation=rot);o=bpy.context.object;o.data.materials.append(m);return o
def empty(loc=(0,0,0),rot=(0,0,0),par=None):
    o=link(D.objects.new('e',None));o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
def rope(pts,r,m,strands=6,twist=9,par=None):
    """a real twisted wire or rope along pts"""
    P_=[Vector(p) for p in pts];n=max(24,int(sum((b-a).length for a,b in zip(P_,P_[1:]))*14));c=D.curves.new('g','CURVE');c.dimensions='3D';s=c.splines.new('NURBS');s.points.add(len(P_)-1);s.use_endpoint_u=True;s.order_u=min(4,len(P_))
    for i,p in enumerate(P_):s.points[i].co=(*p,1)
    c.resolution_u=max(4,n//max(1,len(P_)-1));o=D.objects.new('g',c);S.collection.objects.link(o);me=o.to_mesh();V=[v.co.copy() for v in me.vertices];o.to_mesh_clear();D.objects.remove(o);L=0;out=[[] for _ in range(strands)];up=Vector((0.01,1,.02))
    for i,v in enumerate(V):
        t=(V[min(i+1,len(V)-1)]-V[max(i-1,0)]).normalized();u=t.cross(up).normalized();w=t.cross(u);L+=(v-V[i-1]).length if i else 0
        for k in range(strands):a=L*twist/ (r*14)*.35+k*2*pi/strands;out[k].append(v+(u*math.cos(a)+w*math.sin(a))*r*.62)
    c=D.curves.new('rp','CURVE');c.dimensions='3D';c.bevel_depth=r*.45;c.bevel_resolution=2
    for q in out:
        s=c.splines.new('POLY');s.points.add(len(q)-1)
        for i,v in enumerate(q):s.points[i].co=(*v,1)
    o=link(D.objects.new('rp',c));c.materials.append(m)
    if par:o.parent=par
    return o
def person(loc=(0,0,0),rot=(0,0,0),par=None,top=(.045,.075,.085),legs=(.03,.028,.032),skin=(.50,.27,.17),hair=(.03,.017,.010),shoes=(.045,.025,.016),long=False,hat=None,head=(0,0,0),lean=0,armR=((-.10,-.31,1.78),(.06,-.32,1.38)),armL=((-.08,.31,1.78),(.02,.30,1.38)),legR=((.05,-.11,.78),(0,-.11,.13)),legL=((.05,.11,.78),(-.02,.11,.13)),mouth=0,longhair=False,scarf=None):
    """about 3 units tall, faces +x. arms: (elbow, hand), legs: (knee, ankle)"""
    R_=empty(loc,rot,par);c=lambda n,q,**k:plain(n,q,**k);A_=c('top',top,r=.9,nb=.45,ns=42,var=.3);B_=c('leg',legs,r=.95,nb=.4,ns=40);K=c('sk',skin,r=.5,sss=.15,var=.1);H_=c('hr',hair,r=.6,nb=.7,ns=60);Z=c('sh',shoes,r=.45,nb=.2)
    def j(o):o.parent=R_;return o
    up=lambda x,y,z:Vector((x+lean*max(0,z-1.0),y,z))
    for s,(k,a) in((-1,legR),(1,legL)):
        k,a=Vector(k),Vector(a);d=(a-k).normalized();j(tube([Vector((0,s*.10,1.46)),(Vector((0,s*.10,1.46))+k)/2,k,(k+a)/2,a],[.145,.132,.10,.092,.072],B_));f=Vector((-d.z,0,d.x));f=f if f.x>0 else -f;j(tube([a+d*.02-f*.06,a+d*.07+f*.02,a+d*.085+f*.16,a+d*.08+f*.24],[.07,.082,.075,.045],Z))
    j(ball((.0,0,1.47),(.192,.222,.20),B_))  # hips, so the clothes are closed from below
    pr=[(.80,.30,.29,-.02),(1.05,.265,.27,-.01),(1.32,.225,.245,0)] if long else [(1.30,.20,.235,0),(1.36,.212,.245,0)];pr=pr+[(1.52,.205,.235,.01),(1.75,.215,.25,.02),(2.0,.225,.275,.02),(2.18,.20,.28,.01),(2.30,.145,.235,0),(2.38,.085,.12,.01)];V=[];F=[];n=72
    for k,(z,rx,ry,ox) in enumerate(pr):
        for i in range(n):a=2*pi*i/n;f=1+max(0,(1.6-z))*(.075 if long else .02)*math.sin(a*8+z*2.2)+.014*math.sin(a*5+z*9);V.append(up(ox+math.cos(a)*rx*f,math.sin(a)*ry*f,z))
    for k in range(len(pr)-1):
        for i in range(n):F.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    me=D.meshes.new('c');me.from_pydata(V,[],F);me.materials.append(A_);o=j(link(D.objects.new('c',me)));o.modifiers.new('s','SUBSURF').render_levels=2;q=o.modifiers.new('so','SOLIDIFY');q.thickness=.02
    for p in me.polygons:p.use_smooth=True
    j(tube([up(.01,0,2.30),up(.03,0,2.55)],[.085,.075],K))
    if scarf:
        for i,r in enumerate((.115,.10)):
            j(torus(r,.052,up(.015,0,2.37+i*.055),(.1,.12,0),c('sf',scarf,r=.95,nb=.6,ns=40)))
    else:
        j(torus(.098,.03,up(.012,0,2.375),(0,.12,0),A_))
    he=empty(up(.03,0,2.47),head,R_)
    def h(o):o.parent=he;return o
    h(ball((.02,0,.17),(.158,.132,.185),K));h(ball((.055,0,.075),(.115,.10,.11),K));h(ball((.178,0,.135),(.045,.026,.034),K));h(ball((.165,0,.165),(.028,.02,.05),K));h(ball((-.045,0,.20),(.150,.146,.172),H_));h(ball((.01,0,.285),(.158,.136,.085),H_))
    if longhair:h(ball((-.10,0,.03),(.10,.145,.24),H_))
    ew=c('ew',(.8,.78,.74),r=.2);eb=c('eb',(.012,.008,.006),r=.1)
    for s in(-1,1):
        h(ball((-.005,s*.128,.125),(.028,.018,.042),K));h(ball((.138,s*.062,.178),(.022,.022,.016+.006*mouth),ew));h(ball((.154,s*.066,.178),(.010,.012,.012),eb));h(ball((.140,s*.066,.215+.012*mouth),(.034,.022,.009),H_))
    h(ball((.160,0,.062),(.018,.032,.007+.022*mouth),c('lip',(.22,.06,.05),r=.5)))
    if hat:
        f=c('felt',hat,r=.95,nb=.3,ns=50);h(cyl((0,0,.252),(0,0,.270),.262,f));h(cyl((0,0,.26),(-.012,0,.52),.160,f,r2=.168))
    for s,(e,q) in((-1,armR),(1,armL)):
        a=up(0,s*.235,2.22);e,q=up(*e),up(*q);j(tube([a,a+(e-a)*.5,e,e+(q-e)*.5,q],[.105,.098,.088,.076,.064],A_));d=(q-e).normalized();j(ball(q+d*.045,(.058,.05,.055),K))
        for i in range(4):
            o=Vector((0,(i-1.5)*.026,0));j(tube([q+d*.06+o,q+d*.12+o*1.2,q+d*.165+o*1.3+Vector((0,0,-.012))],[.017,.015,.011],K))
        j(tube([q+d*.04+Vector((0,-s*.04,0)),q+d*.10+Vector((.02,-s*.07,.02))],[.018,.013],K))
    return R_
def shoot(out,loc,to,lens=35,w=1080,h=1920,spp=40,exp=0,fstop=None,focus=None,roll=0,mblur=0,world=((.05,.07,.12),.5)):
    W=D.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(*world[0],1);bg.inputs[1].default_value=world[1]
    C=D.cameras.new('c');co=link(D.objects.new('c',C));S.camera=co;co.location=loc;q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y');co.rotation_euler=(q@Matrix.Rotation(roll,3,'Z').to_quaternion()).to_euler();C.sensor_fit='VERTICAL';C.sensor_height=36;C.lens=lens;C.clip_end=500
    if fstop:C.dof.use_dof=True;C.dof.aperture_fstop=fstop;C.dof.focus_distance=focus or (Vector(to)-Vector(loc)).length
    R=S.render;R.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=spp;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=6;Y.diffuse_bounces=3;Y.glossy_bounces=3;Y.transmission_bounces=3;Y.caustics_reflective=False;Y.caustics_refractive=False;Y.sample_clamp_indirect=4;Y.use_adaptive_sampling=True;Y.adaptive_threshold=.03
    if mblur:R.use_motion_blur=True;R.motion_blur_shutter=mblur
    R.resolution_x=w;R.resolution_y=h;R.resolution_percentage=100;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=exp;R.image_settings.file_format='JPEG';R.image_settings.quality=94;R.filepath=out
    import time;q=time.time();bpy.ops.render.render(write_still=True);print('DONE',out,round(time.time()-q))
