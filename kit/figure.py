"""People, second version: one seamless body, real hands, shaped hair, eyes that can look and be scared.
Same call as b3.person, plus fear 0-1, smile 0-1, blink 0-1, gaze (side, up), skirt, sleeve ends in a cuff. from figure import person"""
import b3
from b3 import *
from mathutils import Euler
_C={}
def cr(P_,R,n=7):  # smooth curve through points, with radii
    Q=[Vector(p) for p in P_];o=[];L=len(Q)
    for i in range(L-1):
        a,b,c,d=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(L-1,i+2)]
        for k in range(n):t=k/n;o.append((.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3),R[i]+(R[i+1]-R[i])*t))
    o.append((Q[-1],R[-1]));return o
def tb(G,P_,R,n=7,seg=14,flat=1):  # add a closed round-ended tube to geometry G
    V,F=G;S_=cr(P_,R,n);u=None;b0=len(V)
    d=(S_[1][0]-S_[0][0]).normalized();e=(S_[-1][0]-S_[-2][0]).normalized();p,r=S_[0];q,s=S_[-1]
    S_=[(p-d*r*.85,r*.45),(p-d*r*.5,r*.85)]+S_+[(q+e*s*.5,s*.85),(q+e*s*.85,s*.45)]
    for i,(p,r) in enumerate(S_):
        t=(S_[min(i+1,len(S_)-1)][0]-S_[max(i-1,0)][0]).normalized()
        u=(u-t*u.dot(t)).normalized() if u is not None else t.orthogonal().normalized();w=t.cross(u)
        for k in range(seg):a=2*pi*k/seg;V.append(p+(u*math.cos(a)+w*math.sin(a)*flat)*r)
    for i in range(len(S_)-1):
        for k in range(seg):F.append((b0+i*seg+k,b0+i*seg+(k+1)%seg,b0+(i+1)*seg+(k+1)%seg,b0+(i+1)*seg+k))
    F.append(tuple(range(b0,b0+seg))[::-1]);F.append(tuple(range(len(V)-seg,len(V))))
def el(G,p,s,rot=(0,0,0),n=22,m=14):  # add an ellipsoid
    V,F=G;b=len(V);E=Euler(rot).to_matrix();p=Vector(p);f=lambda x,y,z:p+E@Vector((x*s[0],y*s[1],z*s[2]))
    V.append(f(0,0,1));V.extend(f(math.sin(pi*i/m)*math.cos(2*pi*j/n),math.sin(pi*i/m)*math.sin(2*pi*j/n),math.cos(pi*i/m)) for i in range(1,m) for j in range(n));V.append(f(0,0,-1));e=len(V)-1
    F.extend((b,b+1+j,b+1+(j+1)%n) for j in range(n));F.extend((b+1+(i-1)*n+j,b+1+i*n+j,b+1+i*n+(j+1)%n,b+1+(i-1)*n+(j+1)%n) for i in range(1,m-1) for j in range(n));F.extend((b+1+(m-2)*n+j,e,b+1+(m-2)*n+(j+1)%n) for j in range(n))
def melt(G,mat,vox,it=6,k=.5):  # weld the overlapping pieces into one skin
    me=D.meshes.new('w');me.from_pydata([tuple(v) for v in G[0]],[],G[1]);me.materials.append(mat);o=link(D.objects.new('w',me))
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=k;s.iterations=it;return o
def baked(key,make):  # heads, hair and hands never change shape: melt once, reuse
    if key not in _C:
        o=make();dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(o.evaluated_get(dg));me.use_fake_user=True;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));_C[key]=me;old=o.data;D.objects.remove(o,do_unlink=True);D.meshes.remove(old)
    return link(D.objects.new('k',_C[key]))
def face(K,op):
    G=([],[]);el(G,(-.01,0,.215),(.150,.128,.150));el(G,(.045,0,.13),(.108,.104,.135));el(G,(.072,0,.03-.03*op),(.075,.062,.05));el(G,(.02,0,.06-.02*op),(.10,.092,.075))
    for s in(-1,1):el(G,(.092,s*.055,.115),(.05,.042,.04));el(G,(-.012,s*.132,.135),(.030,.016,.045),(0,0,s*.35))
    el(G,(.128,0,.205),(.03,.085,.018));tb(G,[(.140,0,.185),(.160,0,.145),(.172,0,.112)],[.014,.018,.024]);[el(G,(.150,s*.020,.105),(.018,.014,.012)) for s in(-1,1)]
    tb(G,[(-.03,0,-.17),(-.015,0,-.03),(.0,0,.08)],[.082,.072,.070])
    return melt(G,K,.0085,5,.5)
def hairdo(H_,kind,sd=3):
    q=random.Random(sd);G=([],[]);el(G,(-.045,0,.215 if kind=='hat' else .225),(.140,.140,.120 if kind=='hat' else .140));el(G,(-.075,0,.15),(.105,.130,.12))
    def lock(az,l,dr,r=.026,f=0):   # from the crown down over the skull
        P_=[]
        for k in range(5):
            u=k/4;th=.12+u*l;x=-.02+math.cos(az)*math.sin(th)*.168-.02;y=math.sin(az)*math.sin(th)*.150;z=.215+math.cos(th)*.162;P_.append((x+f*u*u*.03,y,z-dr*u*u))
        tb(G,P_,[r*.7,r,r*1.05,r*.9,r*.35],4,8,.7)
    if kind!='long':
        for i in range(34):
            a=-pi+2*pi*i/34+q.uniform(-.06,.06);front=abs(a)<.95;lock(a+(.25 if front else 0),(1.02 if front else 1.75 if abs(a)>1.7 else 1.35)+q.uniform(-.06,.08),0,.030)
        for i in range(0 if kind=='hat' else 8):y=-.085+i*.024;tb(G,[(.02,y-.02,.355),(.085,y,.372+q.uniform(-.006,.012)),(.128,y+.030,.335+q.uniform(-.008,.008)),(.142,y+.052,.300)],[.020,.030,.026,.008],4,8)
    else:   # side part, waves to the shoulders
        el(G,(-.02,0,.245),(.155,.150,.140))
        for i in range(40):
            a=-pi+2*pi*i/40
            if abs(a)<.62:continue
            lock(a,1.5,.0,.030)
        for i in range(26):
            a=.92+(2*pi-1.84)*i/25;c,s=math.cos(a),math.sin(a);w=q.uniform(-.008,.008);tb(G,[(-.03+c*.150,s*.146,.24),(-.035+c*.152,s*.158,.13),(-.045+c*.150+w,s*.170,.02),(-.05+c*.150,s*.176+w,-.08),(-.045+c*.128,s*.160,-.15)],[.026,.034,.036,.036,.016],5,8,.8)
        for s_,n in((1,9),(-1,5)):
            for i in range(n):x=.10-i*.018;tb(G,[(x-.02,.045,.372-.004*i),(x+.025,.045+s_*.05,.362),(x+.03,.045+s_*(.088 if s_>0 else .15),.300),(x-.03,s_*.150,.200)],[.014,.024,.026,.018],5,8)
    return melt(G,H_,.0095,2,.4)
def hand(K,grip):   # palm at the origin, fingers along +x, thumb side +z
    G=([],[]);el(G,(.045,0,0),(.062,.024,.050));tb(G,[(-.05,0,0),(.02,0,0)],[.036,.034])
    for i in range(4):
        z=.036-i*.0245;l=(.074,.086,.080,.062)[i];c=grip;p=Vector((.092-.004*abs(i-1.2),0,z));P_=[p-Vector((.03,0,0)),p];a=.25*c
        for s in(.44,.32,.26):a+=c*.95;p=p+Vector((math.cos(a),-math.sin(a),0))*l*s*1.15;P_.append(p)
        tb(G,P_,[.0125,.0135,.0125,.0115,.0095],3,8)
    tb(G,[(.0,-.004,.03),(.035,-.014-.012*grip,.066),(.072,-.02-.03*grip,.080),(.098,-.022-.05*grip,.080)],[.018,.017,.0145,.011],4,8);return melt(G,K,.0052,3,.45)
def person(loc=(0,0,0),rot=(0,0,0),par=None,top=(.045,.075,.085),legs=(.03,.028,.032),skin=(.50,.27,.17),hair=(.03,.017,.010),shoes=(.045,.025,.016),long=False,hat=None,head=(0,0,0),lean=0,armR=((-.10,-.31,1.78),(.06,-.32,1.38)),armL=((-.08,.31,1.78),(.02,.30,1.38)),legR=((.05,-.11,.78),(0,-.11,.13)),legL=((.05,.11,.78),(-.02,.11,.13)),mouth=0,longhair=False,scarf=None,fear=0,smile=0,blink=0,gaze=(0,0),skirt=None,gripR=.35,gripL=.35,flare=0,collar=None,detail=1):
    ball,cyl,torus=b3.ball,b3.cyl,b3.torus;R_=empty(loc,rot,par);c=lambda n,q,**k:plain(n,q,**k);A_=c('top2',top,r=.92,nb=.16,ns=95,var=.10);B_=c('leg2',legs,r=.93,nb=.14,ns=90,var=.12);K=c('sk2',skin,r=.46,sss=.12,var=.05);H_=c('hr2',hair,r=.42,nb=.35,ns=70,var=.3);Z=c('sh2',shoes,r=.4,nb=.08)
    def j(o):o.parent=R_;return o
    up=lambda x,y,z:Vector((x+lean*max(0,z-1.0),y,z));vx=.021 if detail else .034
    # legs, hips
    G=([],[])
    if not skirt:el(G,(0,0,1.44),(.178,.205,.16))
    for s,(k,a) in((-1,legR),(1,legL)):
        k,a=Vector(k),Vector(a);h=Vector((0,s*.10,1.42 if not skirt else 1.22));d=(a-k).normalized()
        tb(G if not skirt else (LG:=([],[])),[h,h.lerp(k,.5)+Vector((.02,s*.012,0)),k,k.lerp(a,.45)-Vector((d.z*0+.012,0,0)),a+d*.01],[.140,.122,.092,.086,.066])
        if skirt:
            j(melt(LG,c('st2',tuple(q*.8 for q in skin),r=.5,var=.05),vx,3))
        f=Vector((-d.z,0,d.x));f=(f if f.x>0 else -f);T=([],[]);tb(T,[a+d*.055-f*.045,a+d*.075+f*.05,a+d*.088+f*.15,a+d*.088+f*.215],[.060,.066,.064,.044],5,12);tb(T,[a-d*.02,a+d*.06],[.068,.062]);j(melt(T,Z,.0135,3));so=([],[]);tb(so,[a+d*.118-f*.055,a+d*.125+f*.05,a+d*.130+f*.205],[.050,.060,.050],5,12,.4)
    if not skirt:j(melt(G,B_,vx,7))
    else:
        n=64;V,F=[],[];kn=(Vector(legR[0])+Vector(legL[0]))/2;ks=[(1.60,.186,.206,0),(1.40,.212,.238,.10),(1.16,.215,.255,.45),(.96,.225,.285,.8),(.80,.225,.31,1.05)]
        for z,rx,ry,u in ks:
            for i in range(n):a=2*pi*i/n;w=1+(.05*u)*math.sin(a*9);b=Vector((0,0,1.46)).lerp(Vector((kn.x,0,kn.z)),u*.93);V.append((b.x+math.cos(a)*rx*w,b.y+math.sin(a)*ry*w,b.z+(0 if u<1 else .02)))
        for k in range(len(ks)-1):F.extend((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n))
        me=D.meshes.new('sk');me.from_pydata(V,[],F);me.materials.append(c('skt',skirt,r=.92,nb=.15,ns=80,var=.1));me.polygons.foreach_set('use_smooth',[True]*len(F));o=j(link(D.objects.new('sk',me)));o.modifiers.new('s','SUBSURF').render_levels=1;o.modifiers.new('so','SOLIDIFY').thickness=.02
    # chest, shoulders and sleeves as one garment
    G=([],[]);w=.92 if longhair else 1
    pr=([(1.60,.185,.215),(1.40,.196,.226)] if long else [(1.62,.176,.206*w),(1.42,.192,.222*w),(1.33,.186,.218*w)])[::-1]+[(1.85,.188,.222*w),(2.02,.184,.236*w),(2.16,.150,.215*w),(2.25,.105,.140),(2.33,.080,.088)];n=36;V,F=G
    for z,rx,ry in pr:
        for i in range(n):a=2*pi*i/n;V.append(up(.008+math.cos(a)*rx,math.sin(a)*ry,z))
    for k in range(len(pr)-1):F.extend((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n))
    F.append(tuple(range(n))[::-1]);F.append(tuple(range(len(V)-n,len(V))))
    if longhair:el(G,up(.078,0,1.96),(.130,.175,.13))
    tb(G,[up(0,-.205*w,2.185),up(0,-.10,2.235),up(0,.10,2.235),up(0,.205*w,2.185)],[.085,.098,.098,.085])
    H=[]
    for s,(e,q) in((-1,armR),(1,armL)):
        a=up(0,s*.225*w,2.165);e,q=up(*e),up(*q);d=(q-e).normalized();o_=(e-a).normalized();sag=Vector((0,0,-.010))
        tb(G,[a-o_*.03,a.lerp(e,.5)+sag,e,e.lerp(q,.5)+sag,q],[.098,.084,.073,.066,.055]);H.append((s,e,q,d,a))
    j(melt(G,A_,vx,7))
    j(torus(.088,.024,up(.006,0,2.325),(0,.12,0),A_ if not collar else c('col',collar,r=.8)))
    for s,e,q,d,a in H:
        cf=j(torus(.050,.016,tuple(q-d*.012),(0,0,0),A_));cf.rotation_mode='QUATERNION';cf.rotation_quaternion=d.to_track_quat('Z','Y')
        gp=round((gripR if s<0 else gripL)*4)/4;o=j(baked(('hand',skin,gp),lambda:hand(K,gp)));up_=(a-e).normalized();ax=d;inn=Vector((0,-s,0));inn=(inn-ax*inn.dot(ax));inn=inn.normalized() if inn.length>.05 else ax.orthogonal();th=ax.cross(inn);M=Matrix((ax,-inn if False else -inn,th)).transposed()
        if M.determinant()<0:M=Matrix((ax,-inn,-th)).transposed()
        o.rotation_mode='QUATERNION';o.rotation_quaternion=M.to_quaternion();o.location=q+d*.035;o.scale=(1.12,1.12,1.12)
    if long:   # coat skirts
        n=72;V,F=[],[];ks=[(1.66,.190,.222),(1.60,.200,.234),(1.34,.222,.252),(1.06,.255,.275),(.78,.30,.31)]
        for z,rx,ry in ks:
            for i in range(n):a=2*pi*i/n;f=1+max(0,(1.5-z))*(.06+.10*flare)*math.sin(a*8+z*2.2)+flare*max(0,1.5-z)*.5;V.append(up(math.cos(a)*rx*f,math.sin(a)*ry*f,z+flare*max(0,1.5-z)*.45))
        for k in range(len(ks)-1):F.extend((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n))
        me=D.meshes.new('c');me.from_pydata(V,[],F);me.materials.append(A_);me.polygons.foreach_set('use_smooth',[True]*len(F));o=j(link(D.objects.new('c',me)));o.modifiers.new('s','SUBSURF').render_levels=1;o.modifiers.new('so','SOLIDIFY').thickness=.022
        bt=c('bt',(.5,.36,.12),r=.3,metal=1)
        for i in range(4):j(ball(up(.205+.012*i,.05,1.98-i*.19),(.012,.016,.016),bt))
    if scarf:
        for i,r in enumerate((.108,.094)):j(torus(r,.046,up(.012,0,2.345+i*.055),(.1,.12,0),c('sf2',scarf,r=.95,nb=.2,ns=80)))
        tb(T:=([],[]),[up(.12,.05,2.33),up(.215,.06,2.20),up(.232,.05,2.0)],[.036,.044,.040],5,12,.45);j(melt(T,c('sf2',scarf,r=.95,nb=.2,ns=80),.012,3))
    # head
    he=empty(up(.03,0,2.455),head,R_);he.scale=(1.13,)*3
    def h(o):o.parent=he;return o
    op=round(max(0,min(1,mouth))*4)/4;h(baked(('face',skin,op),lambda:face(K,op)));h(baked(('hair',hair,longhair,bool(hat)),lambda:hairdo(H_,'long' if longhair else 'hat' if hat else 'short')))
    ew=c('ew2',(.86,.85,.82),r=.12,coat=.6);ir=c('ir2',(.10,.05,.02),r=.15,coat=1);pu=c('pu2',(.004,.004,.004),r=.05,coat=1);lp=c('lp2',tuple(q*k for q,k in zip(skin,(.80,.46,.48))) if not longhair else (.38,.05,.05),r=.38);wide=max(fear,mouth*.7);gz=Vector((1,gaze[0]*.5,gaze[1]*.5)).normalized()
    for s in(-1,1):
        E=Vector((.106,s*.052,.172));h(ball(E,(.036,.036,.031+.006*wide),ew));n=(gz+Vector((0,s*.02,-.05))).normalized();h(ball(E+n*.0255,(.0135,.0165,.0165),ir,(0,0,math.atan2(n.y,n.x))));h(ball(E+n*.0345,(.0055,.0085,.0085),pu));h(ball(E+n*.0385+Vector((0,.006,.007)),(.0022,.0034,.0034),glow('hl',(1,1,1),2.5)))
        cl_=blink+(1-blink)*max(0,.34-.40*wide)
        T=([],[]);el(T,(0,0,0),(.0395,.0395,.036+.006*wide));V,F=T;V2=[v for v in V];cut=.036*(1-2*cl_);F2=[f for f in F if all(V2[i].z>cut for i in f)]
        if F2:
            me=D.meshes.new('l');me.from_pydata([tuple(v) for v in V2],[],F2);me.materials.append(K);me.polygons.foreach_set('use_smooth',[True]*len(F2));o=h(link(D.objects.new('l',me)));o.location=E
        y=lambda u:s*(.022+.062*u);lift=.018*fear;P_=[(.150-.012*u,y(u),.222+.010*wide+lift*(1-u)*1.1-.008*fear*u+.010*math.sin(pi*min(1,u*1.2))*(1-fear)) for u in(0,.35,.7,1)];tb(B:=([],[]),P_,[.0085,.0105,.009,.004],4,8,.7);me=D.meshes.new('b');me.from_pydata([tuple(v) for v in B[0]],[],B[1]);me.materials.append(H_);me.polygons.foreach_set('use_smooth',[True]*len(B[1]));h(link(D.objects.new('b',me)))
    mz=.052-.022*op;wd=.036+.012*smile-.008*op
    if op>0:
        h(ball((.133-.012*op,0,mz),(.024,wd*.92,.010+.030*op),c('mo2',(.05,.008,.008),r=.6)));h(ball((.146-.012*op,0,mz+.016*op+.004),(.009,wd*.72,.007),ew))
    for q in((1,-1) if op>0 else (0,)):
        P_=[];n=7
        for i in range(n):u=-1+2*i/(n-1);P_.append((.150-.012*op-.020*u*u,u*wd,mz+q*(.010+.030*op)*math.sqrt(max(0,1-u*u))*.95+(.018*smile-.008*fear)*u*u))
        tb(B:=([],[]),P_,[.004,.0085,.010,.0095,.010,.0085,.004] if longhair or op>0 else [.0025,.005,.0062,.0058,.0062,.005,.0025],3,8);me=D.meshes.new('lp');me.from_pydata([tuple(v) for v in B[0]],[],B[1]);me.materials.append(lp);me.polygons.foreach_set('use_smooth',[True]*len(B[1]));h(link(D.objects.new('lp',me)))
    if hat:f=c('felt',hat,r=.9,nb=.15,ns=90);h(cyl((-.01,0,.300),(-.01,0,.315),.245,f));h(cyl((-.01,0,.305),(-.022,0,.56),.166,f,r2=.176));h(cyl((-.01,0,.315),(-.013,0,.355),.1735,c('band',(.10,.02,.02),r=.5)))
    return R_
b3.person=person
