"""3D Mimi with a mouth that really opens (carved out of her head), for yawns and big reactions.
python3 kit/yawn3d.py SHOT OUTDIR FIRST LAST [scale% samples step]   Shots: open stare yawn end. 30 fps, JPEGs used by F3('name',t).
Needs OUTDIR/yawn.json: {"open":{"n":frames,"env":[...]}, "yawn":{..., "y0":s,"y1":s}, "end":{..., "ask2":s}} (made by the episode's tex3d.py)."""
import sys,os,json,math
SHOT_,OUT_=sys.argv[1],sys.argv[2]
# reuse the scene, materials and Mimi builder from shot3d.py without running its shots
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shot3d.py')).read()
exec(src.split('# ------------------------------------------------------------------ shots')[0])
import time
J=json.load(open(OUT+'/yawn.json'))[SHOT];env=J['env']
M=mimi();E=M['E'];bokeh(6,.62,(0,1.7))
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-.08));bpy.context.object.data.materials.append(mat('desk',(.20,.085,.04),.4,coat=.2))
area((3.0,-3.0,3.8),330,(1,.70,.40),1.5,(0,0,1.4));area((-3.4,-2.0,2.6),110,(.5,.5,1),2.4,(0,0,1.4));area((1.2,3.2,4.0),420,(.8,.45,1),1.4,(0,0,1.6));area((0,-2.6,.35),26,(.62,.5,1),.7,(0,0,1.6))
# ---- carved mouth
INM=mat('inm',(.17,.008,.025),.6,0,coat=.15);TON=mat('ton',(.86,.22,.27),.35,.25,coat=.5);TTH=mat('tth',(.97,.95,.9),.2,coat=1);TEAR=mat('tear',(.55,.8,1),.05,em=.35,coat=1)
CUT=ball((0,-.80,-.40),(.1,.1,.1),INM,E,seg=64);CUT.hide_render=True;_a=CUT.data.color_attributes.new('c','FLOAT_COLOR','POINT');[setattr(q,'color',(.88,.29,.05,1)) for q in _a.data];CUT.display_type='WIRE'
heads=[o for o in E.children if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in('fur','cr') and o is not CUT]
chin=[o for o in heads if abs(o.location.z+.41)<.02][0];muz=[o for o in heads if abs(o.location.z+.25)<.02]
for o in heads:
    b=o.modifiers.new('cut','BOOLEAN');b.object=CUT;b.operation='DIFFERENCE';b.solver='EXACT'
    try:b.material_mode='TRANSFER'
    except Exception:pass
    e=o.modifiers.new('edge','EDGE_SPLIT');e.split_angle=math.radians(38);e.use_edge_sharp=False
tong=ball((0,-.62,-.6),(.2,.22,.1),TON,E,seg=48);fang=[]
for s in(-1,1):
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.045,radius2=.008,depth=.15,location=(0,0,0),rotation=(pi,0,0));o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.012;b.segments=3;fang.append((add(o,TTH,E),s))
EY=[];LK=mat('lk',(.10,.018,.006),.7)
for P_ in [o.parent for o in M['iris']]:EY.append(tube([(-.19,-.17,.03),(-.10,-.262,-.055),(0,-.285,-.08),(.10,-.262,-.055),(.19,-.17,.03)],.022,LK,P_))
tears=[ball((s*.60,-.70,-.03),(.045,.04,.06),TEAR,E) for s in(-1,1)]
NL=44;RING=tube([(0,0,0)]*NL,.030,mat('lip',(.80,.30,.10),.7,.12,sheen=.5),E);RING.data.splines[0].use_cyclic_u=True
def ring(a,b,c,yc,zc):  # where the mouth meets the face
    for i,q in enumerate(RING.data.splines[0].points):
        th=2*pi*i/NL;k=.8
        for _ in range(12):
            X,Z=a*math.cos(th)*k,zc+c*math.sin(th)*k;Yh=-.88*math.sqrt(max(0,1-(X/1.02)**2-(Z/.86)**2));Yh=min(Yh,-.5);k=math.sqrt(max(.01,1-((Yh-yc)/b)**2))
        q.co=(X,Yh-.004,Z,1)
base={o:(o.location.copy(),o.scale.copy()) for o in muz+[chin]}
def mouth(y,v):
    """y: how far the yawn is open (0-1). v: talking loudness (0-1)."""
    tk=y<.06
    M['mouth'].hide_render=not tk;CUT.scale=(.001,)*3 if tk else (lerp(.10,.36,sm(y*1.1)),.62,lerp(.03,.42,y));zc=lerp(-.36,-.55,y);CUT.location=(0,-.86,zc)
    for o in heads:o.modifiers['cut'].show_render=not tk
    RING.hide_render=tk;RING.data.bevel_depth=.030*sm(y*4)
    if not tk:ring(*CUT.scale,-.86,zc)
    M['mouth'].scale=(.085+.02*v,.05,.016+.075*v);M['mouth'].location.z=-.385-.03*v
    chin.location=base[chin][0]+Vector((0,.05*y,-.43*y));chin.scale=(.17+.25*y,.12+.17*y,.1+.12*y)
    for o in muz:
        s=1 if o.location.x>0 else -1;o.location=base[o][0]+Vector((s*.10*y,.02*y,.07*y));o.scale=(.215+.03*y,.15,.165-.015*y)
    tong.hide_render=tk;tong.location=(0,lerp(-.70,-.70,y),zc-CUT.scale[2]*.62);tong.scale=(.05+.17*y,.12+.13*y,.03+.10*y)
    for o,s in fang:o.hide_render=y<.35;o.location=(s*.17*sm(y*1.1),-.80,zc+CUT.scale[2]*.80);k=sm((y-.35)/.3);o.scale=(k,k,k) if k>.02 else (.001,)*3
def face(t,y,v,smirk=0,look=(0,0),lids=0,brow=0,back_=0,tilt=0,turn=0,nod=0,tear=0,zz=0):
    E.rotation_euler=(nod-.30*back_*1.0,tilt,turn);E.location=(0,.10*back_,1.75+.10*y+zz+.012*math.sin(t*4));E.scale=(1-.05*y,1,1+.07*y)
    for o in M['iris']:o.rotation_euler=(look[1],0,look[0])
    bl=max(0,1-abs((t%2.7)-2.2)/.09);lid(M,max(lids,bl if lids<.9 else 0))
    for i,o in enumerate(M['brow']):o.location.z=-.05+brow*.06+.03*y;o.rotation_euler=(0,(.0+.16*smirk)*(1 if i else 0)-(.0),0)
    for i,(o,r) in enumerate(M['ear']):o.rotation_euler.y=r*(1+.75*y);o.rotation_euler.x=.12+.35*y
    for i,o in enumerate(tears):
        k=max(.001,tear);o.scale=(.045*k,.04*k,.06*k);o.location.z=-.03-.10*tear
    for o in EY:o.hide_render=max(lids,bl if lids<.9 else 0)<.86
    M['body'].scale=(.74*(1+.05*y),.56*(1+.07*y),.82*(1+.05*y));mouth(y,v)
def frame(f):
    t=f/30;v=env[min(f,len(env)-1)]
    if SHOT=='open':   # first frame is already mid-yawn; she snaps it shut and turns smug
        y=(1-sm((t-.03)/.27))*.92;k=sm((t-.25)/.35);face(t,y,v,smirk=k,look=(.10*k*math.sin(t*1.3),-.05),lids=max(1.04*sm(y*3.4),.30*k),brow=.4*k,back_=y,tilt=.10*k+.03*math.sin(t*3),turn=.20*k*math.sin(t*1.6-.3),nod=.03*v)
        aim((.25,lerp(-4.7,-6.1,sm((t-.03)/.55))+.12*t,1.78),(0,0,lerp(1.42,1.36,k)),54,.35,lerp(3.9,5.25,sm((t-.03)/.55)))
    if SHOT=='yawn':   # stare, wobble, fight it, lose
        a,b=J['y0'],J['y1'];q=(t-a)/(b-a);up=sm(q/.34);dn=sm((q-.80)/.20);y=(up*(1-dn)) if q>0 else 0;st=sm((t-.25)/.5)*(1-sm(q/.1));fl=math.sin(t*44)*st
        y=min(1,y*(1+.035*math.sin(t*23)*(q>.34)));pre=.10*st*max(0,math.sin(t*15))
        face(t,max(y,pre if t>a-.35 else 0),v*(q<0),lids=max(1.04*sm(y*3),.34*st+.05*fl,.42*dn),brow=1.0*st+.9*y,back_=.95*up*(1-dn)+.10*st,tilt=.012*fl+.09*dn+.06*math.sin(max(0,q)*9)*y,turn=.06*math.sin(max(0,q)*6)*y,look=(0,0),tear=sm((q-.45)/.3),nod=.05*dn)
        p=sm(q/.45)*(1-.75*dn);aim((.22*(1-p),lerp(-5.9,-4.05,p)+.25*sm(t/a)*(1-p)*-1,lerp(1.8,1.40,p)),(0,0,lerp(1.42,1.50,p)),lerp(56,47,p),.42,lerp(5.05,3.2,p));co.location.x+=.012*math.sin(f*2.3)*p*(1-dn)
    if SHOT=='stare':  # deadpan, much too close
        L=J['n']/30;face(t+.6,0,v,lids=.34+.05*sm(t/.8),brow=.1,look=(0,-.03),tilt=.05*sm(t/L),nod=.03*v)
        aim((0,lerp(-3.75,-3.35,t/L),1.80),(0,0,1.70),50,.4,lerp(2.95,2.55,t/L))
    if SHOT=='end':    # asks, gets caught by another one, bargains
        d=J['ask2'];w=sm((t-d+.80)/.28)*(1-sm((t-d+.30)/.26));k=sm((t-d+.1)/.3);L=J['n']/30-2/30;m=sm((t-L+.50)/.50);u=1-m;yy=.50*w+.92*m;face(t,yy,v*u,smirk=(1-k)*u,look=(-.16*k*u,-.02),lids=max(1.04*w,1.04*sm(m*3),(.18+.05*k)*u),brow=(.3+.9*k)*u,back_=.5*w+.92*m,tilt=(-.08+.16*k+.02*math.sin(t*3))*u,turn=(.14*math.sin(t*1.4)*(1-k)-.12*k)*u,nod=.04*v*u)
        aim((lerp(-.25,.25,m),lerp(-6.2+.22*t,-4.7,m),1.78),(0,0,lerp(1.36,1.42,m)),54,.35,lerp(5.3,3.9,m))
S.render.engine='CYCLES';Y=S.cycles;Y.device='CPU';Y.samples=SM;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=4;Y.diffuse_bounces=2;Y.glossy_bounces=2;Y.caustics_reflective=Y.caustics_refractive=False;S.render.use_persistent_data=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PC;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=94
for f in ([int(q) for q in os.environ['FR'].split(',')] if 'FR' in os.environ else range(A,B+1,STEP)):
    p=f'{OUT}/{SHOT}_{f:03d}.jpg'
    if os.path.exists(p):continue
    frame(f);S.render.filepath=p;t0=time.time();bpy.ops.render.render(write_still=True);print('TIME',SHOT,f,round(time.time()-t0,1),flush=True)
