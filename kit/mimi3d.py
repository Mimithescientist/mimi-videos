import bpy,math,sys,time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
def mat(n,c,r=.5,sss=0,metal=0,em=0,coat=0,trans=0):
    m=D.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Transmission Weight'].default_value=trans
    I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.3,.12,.06)
    if em:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=em
    return m
def ball(n,loc,sc,m,par=None,rot=(0,0,0),sub=3):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=loc,rotation=rot);o=bpy.context.object;o.name=n;o.scale=sc;o.data.materials.append(m);bpy.ops.object.shade_smooth()
    if par:o.parent=par
    return o
OR=mat('fur',(.86,.27,.045),.75,.15);CR=mat('cream',(.93,.72,.5),.75,.15);DK=mat('stripe',(.42,.09,.015),.8);BK=mat('black',(.006,.004,.008),.08,coat=1);WH=mat('white',(.95,.95,.95),.15,coat=1);PK=mat('pink',(.86,.27,.3),.45,.2);CO=mat('coat',(.86,.88,.93),.8);TE=mat('teal',(.02,.5,.48),.3,coat=.6);GL=mat('lens',(.25,.85,.9),.05,trans=.75,coat=1);GR=mat('green',(.12,.55,.2),.2)
E=D.objects.new('head',None);S.collection.objects.link(E);E.location=(0,0,1.75)
h=ball('skull',(0,0,0),(1.02,.88,.86),OR,E);muz=[ball('muz',(s*.17,-.77,-.24),(.24,.17,.18),CR,E) for s in(-1,1)];ball('chin',(0,-.7,-.4),(.2,.15,.12),CR,E);ball('nose',(0,-.93,-.14),(.085,.06,.055),PK,E)
for s in(-1,1):
    ball('eye',(s*.38,-.665,.04),(.235,.17,.27),WH,E,(0,0,s*.25));ball('iris',(s*.375,-.765,.03),(.175,.085,.215),GR,E,(0,0,s*.25));ball('pup',(s*.37,-.815,.03),(.12,.05,.165),BK,E,(0,0,s*.25));ball('hl',(s*.37+.05,-.865,.12),(.042,.02,.05),mat('hl',(1,1,1),.2,em=3),E)
    for q,m,k,y in((0,OR,1,0),(1,PK,.62,-.09)):
        bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=.36*k,radius2=.05,depth=.72*k,location=(s*.62,y,.82-.05*q),rotation=(.1,s*.42,0));o=bpy.context.object;o.scale=(1,.45,1);o.data.materials.append(m);o.parent=E;bpy.ops.object.shade_smooth();b=o.modifiers.new('b','BEVEL');b.width=.06;b.segments=4
    for i,z in enumerate((.05,-.12)):ball('ch',(s*.80,-.36,z-.1),(.05,.12,.03),DK,E,(0,0,s*.42))
ball('mouth',(0,-.875,-.33),(.09,.05,.05),mat('mth',(.25,.02,.04),.4),E)
for a,l in((0,.2),(.17,.14),(-.17,.14)):ball('st',(a,.02-.05*abs(a),.83-.35*abs(a)),(.05,l,.05),DK,E)
bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.05,location=(0,.03,.5),rotation=(.3,0,0));o=bpy.context.object;o.scale=(.86,.75,1);o.data.materials.append(BK);o.parent=E
for s in(-1,1):
    bpy.ops.mesh.primitive_torus_add(major_radius=.25,minor_radius=.07,major_segments=40,location=(s*.3,-.66,.62),rotation=(math.pi/2-.65,0,s*.32));o=bpy.context.object;o.data.materials.append(TE);o.parent=E;bpy.ops.object.shade_smooth();ball('lens',(s*.3,-.66,.62),(.23,.23,.06),GL,E,(math.pi/2-.65,0,s*.32))
ball('body',(0,.05,.35),(.72,.56,.8),CO);ball('chest',(0,-.36,.62),(.3,.2,.36),CR)
for s in(-1,1):ball('arm',(s*.68,-.22,.42),(.2,.24,.46),CO,None,(.5,s*-.35,0));ball('paw',(s*.62,-.55,.12),(.18,.18,.16),OR);ball('lap',(s*.24,-.5,.62),(.13,.07,.36),CO,None,(.1,s*.35,0))
for z in(.25,.02):ball('btn',(0,-.55,z),(.045,.03,.045),TE)
# short fur
def fur(o,c,n,l):
    o.modifiers.new('f','PARTICLE_SYSTEM');p=o.particle_systems[0].settings;p.type='HAIR';p.count=n;p.hair_length=l;p.child_type='INTERPOLATED';p.rendered_child_count=12;p.child_percent=1;p.root_radius=.5;p.tip_radius=.05;p.radius_scale=.012;p.roughness_2=.03;p.clump_factor=.3;p.normal_factor=.012;p.tangent_factor=0
if '-fur' in sys.argv:
    fur(h,None,5000,.085)
    for o in muz:fur(o,None,900,.06)
# room
fl=mat('wood',(.22,.09,.035),.35);bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-.02));bpy.context.object.data.materials.append(fl)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,6,5),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('wall',(.05,.05,.13),.9))
for i,(X,Z,c) in enumerate([(-3.4,4.2,(1,.45,.12)),(2.8,5,(.5,.2,1)),(3.8,2.6,(1,.35,.1)),(-2.4,1.6,(.2,.4,1)),(1.2,6.2,(1,.5,.2)),(-1.4,5.8,(.9,.2,.5))]):ball('bk',(X,5,Z),(.13,.13,.13),mat('b%d'%i,c,em=22))
def area(l,e,c,s,t=(0,0,1.4)):
    L=D.lights.new('a','AREA');L.energy=e;L.color=c;L.size=s;o=D.objects.new('a',L);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((3.2,-3.2,4.2),420,(1,.72,.42),1.6);area((-3.6,-2.2,2.4),130,(.45,.5,1),2.5);area((-1.6,3.4,4.2),420,(.75,.45,1),1.4)
W=D.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.03,.03,.08,1)
C=D.cameras.new('c');co=D.objects.new('c',C);S.collection.objects.link(co);S.camera=co;C.lens=62;co.location=(.55,-7.4,2.0);co.rotation_euler=(Vector((0,0,1.38))-co.location).to_track_quat('-Z','Y').to_euler();C.dof.use_dof=True;C.dof.focus_distance=6.6;C.dof.aperture_fstop=.9
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.max_bounces=5;S.render.use_persistent_data=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=int(sys.argv[3]);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'

eyes=[o for o in D.objects if o.name.split('.')[0] in('eye','iris','pup','hl')];ears=[o for o in D.objects if o.name.startswith('Cone')];mth=D.objects['mouth'];body=D.objects['body'];paws=[o for o in D.objects if o.name.startswith('paw')]
b0={o.name:(o.scale.copy(),o.location.copy(),o.rotation_euler.copy()) for o in eyes+ears+[mth,body]+paws}
lids=[ball('lid',(s_*.38,-.655,.04),(.25,.19,.285),OR,E,(0,0,s_*.25)) for s_ in(-1,1)]
def pose(f,N):
    a=2*math.pi*f/N;E.rotation_euler=(.03+.05*math.sin(a),.13*math.sin(a),-.06+.24*math.sin(a+.5));E.location=(0,0,1.75+.035*math.sin(2*a))
    bl=max(0,1-abs(f-N*.62)/3.2)
    for o in lids:o.scale=(.25,.19,.285) if bl>.05 else (.01,.01,.01);o.location.y=-.655-.13*bl;o.hide_render=bl<=.4
    for i,o in enumerate(ears):o.rotation_euler.y=b0[o.name][2].y+(.16*math.sin(a*4)*(1 if N*.15<f<N*.45 else 0) if i>1 else 0)
    k=1+.9*max(0,math.sin(a*5))*(f<N*.55);mth.scale=(.09,.05,.045*k)
    body.scale=b0['body'][0]*1;body.scale.z=.8*(1+.02*math.sin(2*a))
    p=paws[1];w=max(0,math.sin(a-.3));p.location=b0[p.name][1]+Vector((.18*w+.1*w*math.sin(a*6),-.12*w,.85*w));ar=[o for o in D.objects if o.name.startswith('arm')][1];ar.location=(.68+.06*w,-.22-.08*w,.42+.32*w);ar.rotation_euler=(.5+.9*w,-.35+.2*w,0)
if sys.argv[1]=='anim':
    N=int(sys.argv[4])
    for f in range(int(sys.argv[5]),N,int(sys.argv[6])):
        pose(f,N);S.render.filepath='/tmp/b3/s%03d.png'%f;t=time.time();bpy.ops.render.render(write_still=True);print('TIME',f,round(time.time()-t,1),flush=True)
else:
    pose(int(sys.argv[4]),60);S.render.filepath=sys.argv[1];t=time.time();bpy.ops.render.render(write_still=True);print('TIME',round(time.time()-t,1))
