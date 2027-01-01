"""Toy people: chunky soft-edged figures with painted anime faces (toyface.py), sculpted hair and real fabric. Our own design.
from toy import *;  toy('dara',loc,yaw,handR=(x,y,z),handL=..,head_=(roll,pitch,yaw),face=dict(smile=1,...),**sit('dara'))   front +x, left +y. A man is about 2.1 tall."""
import b3,numpy as np
from b3 import *
from toyface import face as paint
SKA,SKB,SKC=(.50,.245,.125),(.43,.200,.100),(.55,.285,.155);INK=(.040,.022,.016)
TOY={
 'dara':dict(H=(.60,.64,.57),n=4.2,leg=.44,lw=.150,tor=(.25,.36,.40),arm=(.24,.24),aw=.125,skin=SKA,hair='dara',hc=(.050,.027,.018),top=(.78,.44,.085),low=(.075,.115,.21),short=1,F=dict(iris=(.46,.215,.06),ew=204,eh=272,ex=208,ey=572,bw=24)),
 'papa':dict(H=(.60,.62,.62),n=4.2,leg=.84,lw=.205,tor=(.31,.50,.66),arm=(.37,.36),aw=.165,skin=SKB,hair='papa',hc=(.034,.020,.015),top=(.80,.76,.68),low=(.115,.080,.055),scarf=1,F=dict(iris=(.34,.165,.07),ew=170,eh=200,ex=200,ey=545,bw=34,stache=1)),
 'soldier':dict(H=(.58,.60,.60),n=4.4,leg=.86,lw=.20,tor=(.29,.48,.66),arm=(.37,.36),aw=.16,skin=SKB,hair='cap',hc=(.020,.014,.012),top=(.016,.015,.017),low=(.016,.015,.017),scarf=1,sc=((.36,.018,.018),(.66,.58,.52)),F=dict(iris=(.10,.055,.035),ew=158,eh=140,ex=196,ey=540,bw=34)),
}
# ---------------------------------------------------------------- meshes
def _me(V,F,m,uv=None,smooth=True):
    me=D.meshes.new('t');me.from_pydata([tuple(v) for v in V],[],F)
    for q in(m if isinstance(m,(list,tuple)) else [m]):me.materials.append(q)
    me.polygons.foreach_set('use_smooth',[smooth]*len(F))
    if uv is not None:
        l=me.uv_layers.new(name='uv');li=np.zeros(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);l.data.foreach_set('uv',np.asarray(uv,np.float32)[li].ravel())
    return me
def ob(me,par=None,loc=(0,0,0),rot=None,mat=None):
    o=link(D.objects.new('t',me));o.parent=par
    if mat is not None:o.matrix_local=mat
    else:
        o.location=loc
        if rot:o.rotation_euler=rot
    return o
def _cube(n):
    """a cube's surface as a grid, corners shared"""
    V,F,ix=[],[],{}
    def v(p):
        k=tuple(round(q,5) for q in p)
        if k not in ix:ix[k]=len(V);V.append(p)
        return ix[k]
    for ax in range(3):
        for s in(-1,1):
            for i in range(n):
                for j in range(n):
                    q=[]
                    for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
                        p=[0,0,0];p[ax]=s;p[(ax+1)%3]=math.tan((a/n*2-1)*pi/4);p[(ax+2)%3]=math.tan((b/n*2-1)*pi/4);q.append(v(tuple(p)))
                    F.append(q if s>0 else q[::-1])
    return np.array(V),F
CB={}
def soft(a,b,c,n=4.,g=14,shape=None):
    """soft cube with half sizes a b c; n: 2 is a ball, 6 is nearly a box"""
    if g not in CB:CB[g]=_cube(g)
    V,F=CB[g];d=V/np.linalg.norm(V,axis=1)[:,None];s=np.array((a,b,c));r=(np.abs(d/s)**n).sum(1)**(-1/n);V=d*r[:,None]
    if shape is not None:V=shape(V.copy())
    return V,F
LIB={}
def lib(k,f):
    if k not in LIB:LIB[k]=f();LIB[k].use_fake_user=True
    return LIB[k]
def sweep(P_,W_,T_,up,m,par,n=4.5,seg=28,cap=.35,cap0=None,uvk=1.):
    """a rounded-square tube along points, widths W_, thicknesses T_. up: which way the thickness faces"""
    P_=[Vector(p) for p in P_];N_=len(P_);L_=[0]
    for a,b in zip(P_,P_[1:]):L_.append(L_[-1]+(b-a).length)
    tg=[(P_[min(N_-1,i+1)]-P_[max(0,i-1)]).normalized() for i in range(N_)];u=Vector(up);u=(u-tg[0]*u.dot(tg[0])).normalized();V,F,U=[],[],[];rings=[]
    fr=[]
    for t in tg:u=(u-t*u.dot(t));u=u.normalized() if u.length>1e-5 else t.orthogonal().normalized();fr.append((u.copy(),t.cross(u)))
    def ring(p,q,w,h,s,l):rings.append((p,q,w*s,h*s,l))
    r=cap*min(W_[-1],T_[-1]);r0=(cap if cap0 is None else cap0)*min(W_[0],T_[0])
    for j in range(5):a=j/5*pi/2;ring(P_[0]-tg[0]*0+tg[0]*(r0*(1-math.sin(a))),fr[0],W_[0],T_[0],1-(1-math.cos(pi/2-a))*2*r0/min(W_[0],T_[0]) if r0 else 1,r0*(1-math.sin(a)))
    rings.reverse();rings=rings[::-1]
    A=[]
    for j in range(6):a=j/6*pi/2;A.append((P_[0]+tg[0]*r0*(1-math.sin(a)),fr[0],W_[0]-2*r0*(1-math.cos(a)) ,T_[0]-2*r0*(1-math.cos(a)),r0*(1-math.sin(a))))
    rings=[(p,q,w,h,l) for p,q,w,h,l in A[::-1]]
    for i in range(N_):
        if L_[i]<=r0 or L_[-1]-L_[i]<=r:continue
        rings.append((P_[i],fr[i],W_[i],T_[i],L_[i]))
    for j in range(6):a=j/6*pi/2;rings.append((P_[-1]-tg[-1]*r*(1-math.sin(a)),fr[-1],W_[-1]-2*r*(1-math.cos(a)),T_[-1]-2*r*(1-math.cos(a)),L_[-1]-r*(1-math.sin(a))))
    for p,(uu,vv),w,h,l in rings:
        for k in range(seg+1):
            t=2*pi*k/seg;c,s=math.cos(t),math.sin(t);q=(abs(c)**n+abs(s)**n)**(-1/n);V.append(p+vv*(c*q*w/2)+uu*(s*q*h/2));U.append((k/seg*(w+h)*2*uvk,l*uvk))
    R_=len(rings);S1=seg+1
    for i in range(R_-1):
        for k in range(seg):a=i*S1+k;F.append((a,a+1,a+S1+1,a+S1))
    F.append(tuple(range(seg-1,-1,-1)));F.append(tuple((R_-1)*S1+k for k in range(seg)));return ob(_me(V,F,m,U),par)
def bend(a,e,b,k=.42,n=7):
    """shoulder, elbow, hand -> a smooth line"""
    a,e,b=map(Vector,(a,e,b));p,q=e+(a-e)*k,e+(b-e)*k;return [a,a.lerp(p,.5)]+[(p*(1-t)**2+e*2*t*(1-t)+q*t*t) for t in [i/n for i in range(n+1)]]+[q.lerp(b,.5),b]
def ik(a,b,l1,l2,pole):
    a,b=Vector(a),Vector(b);d=b-a;Lg=min(d.length,(l1+l2)*.985);u=d.normalized() if d.length>1e-5 else Vector((0,0,-1));b=a+u*Lg;x=(l1*l1-l2*l2+Lg*Lg)/(2*Lg+1e-6);h=math.sqrt(max(0,l1*l1-x*x));p=Vector(pole);p=p-u*p.dot(u);p=p.normalized() if p.length>1e-4 else u.orthogonal().normalized();return a+u*x+p*h,b
# ---------------------------------------------------------------- materials
MT={}
def fabric(c,kind='weave',c2=None):
    k=('f',c,kind,c2)
    if k in MT:return MT[k]
    m,t,b=nodes('fab%d'%len(MT));MT[k]=m;b.inputs['Roughness'].default_value=.88;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Sheen Tint'].default_value=(*[min(1,q*1.6+.1) for q in c],1)
    uv=N(t,'UVMap');sp=N(t,'SeparateXYZ');t.links.new(uv.outputs[0],sp.inputs[0])
    def wave(o,f):
        q=N(t,'Math',operation='MULTIPLY');q.inputs[1].default_value=f*2*pi;t.links.new(sp.outputs[o],q.inputs[0]);s=N(t,'Math',operation='SINE');t.links.new(q.outputs[0],s.inputs[0]);return s.outputs[0]
    tc=N(t,'TexCoord');no=N(t,'TexNoise',Scale=5,Detail=6);t.links.new(tc.outputs['Object'],no.inputs['Vector'])
    if kind=='krama':   # the checked Cambodian scarf
        g=[]
        for o in(0,1):q=N(t,'Math',operation='GREATER_THAN');q.inputs[1].default_value=0;t.links.new(wave(o,14),q.inputs[0]);g.append(q.outputs[0])
        a=N(t,'Math',operation='ADD');[t.links.new(q,a.inputs[i]) for i,q in enumerate(g)];h=N(t,'Math',operation='MULTIPLY');h.inputs[1].default_value=.5;t.links.new(a.outputs[0],h.inputs[0]);r=ramp(t,h.outputs[0],[(.10,c),(.5,tuple((p+q)/2 for p,q in zip(c,c2))),(.9,c2)]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    else:
        r=ramp(t,no.outputs[0],[(.3,tuple(q*.80 for q in c)),(.7,tuple(min(1,q*1.10) for q in c))]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    f=dict(weave=150,krama=130,rib=30,denim=150)[kind];a=N(t,'Math',operation='MULTIPLY' if kind!='rib' else 'ADD');t.links.new(wave(0,f),a.inputs[0])
    if kind!='rib':t.links.new(wave(1,f),a.inputs[1])
    else:a.inputs[1].default_value=0
    n2=N(t,'TexNoise',Scale=9,Detail=4,Distortion=.6);t.links.new(tc.outputs['Object'],n2.inputs['Vector']);b1=N(t,'Bump',Strength=.34 if kind!='rib' else .6,Distance=.003);t.links.new(a.outputs[0],b1.inputs['Height']);b2=N(t,'Bump',Strength=.30,Distance=.035);t.links.new(n2.outputs[0],b2.inputs['Height']);t.links.new(b1.outputs[0],b2.inputs['Normal']);t.links.new(b2.outputs[0],b.inputs['Normal']);return m
def skin(c):
    k=('s',c)
    if k in MT:return MT[k]
    m,t,b=nodes('skn%d'%len(MT));MT[k]=m;b.inputs['Roughness'].default_value=.46;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.06,.02,.01);b.inputs['Sheen Weight'].default_value=.12;b.inputs['Base Color'].default_value=(*c,1);tc=N(t,'TexCoord');n2=N(t,'TexNoise',Scale=60,Detail=3);t.links.new(tc.outputs['Object'],n2.inputs['Vector']);bump(t,b,n2.outputs[0],.05,.01);return m
def hairm(c):
    k=('h',c)
    if k in MT:return MT[k]
    m,t,b=nodes('hr%d'%len(MT));MT[k]=m;b.inputs['Roughness'].default_value=.40;b.inputs['Specular IOR Level'].default_value=.55;uv=N(t,'UVMap');sp=N(t,'SeparateXYZ');t.links.new(uv.outputs[0],sp.inputs[0]);r=ramp(t,sp.outputs[1],[(0,tuple(q*.55 for q in c)),(.55,c),(1,tuple(min(1,q*2.1+.006) for q in c))]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    mp=N(t,'Mapping');mp.inputs['Scale'].default_value=(26,1.3,1);t.links.new(uv.outputs[0],mp.inputs[0]);no=N(t,'TexNoise',Scale=1.0,Detail=5);t.links.new(mp.outputs[0],no.inputs['Vector']);bump(t,b,no.outputs[0],.55,.012);return m
def facem(c,img):   # skin with the painted face laid on the front
    m,t,b=nodes('face');b.inputs['Roughness'].default_value=.44;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.06,.02,.01);b.inputs['Sheen Weight'].default_value=.12
    uv=N(t,'UVMap');im=N(t,'TexImage');im.image=img;im.extension='CLIP';im.interpolation='Cubic';t.links.new(uv.outputs[0],im.inputs[0]);mx=N(t,'MixRGB');mx.inputs[1].default_value=(*c,1);t.links.new(im.outputs[0],mx.inputs[2]);t.links.new(im.outputs[1],mx.inputs[0]);t.links.new(mx.outputs[0],b.inputs['Base Color'])
    # painted eyes stay readable in the dark
    e=N(t,'Math',operation='MULTIPLY');e.inputs[1].default_value=.10;t.links.new(im.outputs[1],e.inputs[0]);t.links.new(im.outputs[0],b.inputs['Emission Color']);t.links.new(e.outputs[0],b.inputs['Emission Strength']);return m
# ---------------------------------------------------------------- hair
def _surf(H,n,d,off):
    d=Vector(d).normalized();s=(H[0]/2,H[1]/2,H[2]/2);r=sum(abs(d[i]/s[i])**n for i in range(3))**(-1/n);return d*r*off
def lock(G,pts,w,th,rough=.10,seg=14,rows=14,tip=.04,face_=None,seed=0):
    """one sculpted clump along points: wide in the middle, pointed at the end, with strand ridges"""
    q=random.Random(seed);P_=[Vector(p) for p in pts];m=len(P_)-1
    def at(t):   # Catmull-Rom
        x=t*m;i=min(m-1,int(x));f=x-i;a,b,c,d=P_[max(0,i-1)],P_[i],P_[i+1],P_[min(m,i+2)];return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
    V,F,U=G;b0=len(V);S1=seg+1;ph=q.uniform(0,6)
    for i in range(rows+1):
        t=i/rows;p=at(t);tg=(at(min(1,t+.03))-at(max(0,t-.03))).normalized();o=(p if face_ is None else Vector(face_));o=o-tg*o.dot(tg);o=o.normalized() if o.length>1e-5 else tg.orthogonal().normalized();sd=tg.cross(o)
        k=(min(1,.55+t*2.2) if t<.25 else 1)*(1 if t<.45 else max(tip,1-((t-.45)/.55)**1.7));ww=w*k;hh=th*(.45+.55*k)*(1 if t<.8 else max(.10,k))
        for j in range(S1):
            a=2*pi*j/seg;c,s=math.cos(a),math.sin(a);r=1+rough*math.sin(a*5+ph+t*1.5)*(1 if s>0 else .2);V.append(p+sd*(c*ww/2*r)+o*(s*hh/2*r*(1.25 if s>0 else .7)*(1-abs(c)**3*.35)));U.append((j/seg+seed*.37,t))
    for i in range(rows):
        for j in range(seg):a=b0+i*S1+j;F.append((a,a+1,a+S1+1,a+S1))
    F.append(tuple(b0+rows*S1+j for j in range(seg)))
def scalp(K):
    H,n=K['H'],K['n'];st=K['hair']
    def flow(az,l,off0=1.05,off1=1.12,crown=(-.10,.02),th0=.05,curl=0,m=6,drop=0):
        """from the crown over the head in direction az (0 is the face) by the angle l"""
        o=[]
        for i in range(m+1):
            t=i/m;th=th0+(l-th0)*t;a=az+curl*t*t;d=(math.sin(th)*math.cos(a)+crown[0]*(1-t),math.sin(th)*math.sin(a)+crown[1]*(1-t),math.cos(th));p=_surf(H,n,d,off0+(off1-off0)*t);p.z-=drop*t*t;o.append(p)
        return o
    def cap(vis):
        V,F=soft(H[0]/2*1.045,H[1]/2*1.045,H[2]/2*1.045,n,26);F=[f for f in F if vis(V[list(f)].mean(0))];return _me(V,F,hairm(K['hc']),[(v[1]*2,.12) for v in V])
    G=([],[],[]);q=random.Random(4);h=H[2]/2;a_=H[0]/2
    if st=='dara':
        me=[cap(lambda c:c[2]>h*.80 or (c[0]<.05 and c[2]>-h*.30) or (c[0]<-a_*.55 and c[2]>-h*.62))]
        N1=17   # back and sides
        for i in range(N1):
            az=.92+(2*pi-1.84)*i/(N1-1);s=abs(az-pi);l=(2.02 if s<1.3 else 1.72)+q.uniform(-.10,.10);lock(G,flow(az,l,1.06,1.10,curl=q.uniform(-.12,.12)),.185,.085,seed=i)
        for i in range(12):az=1.1+(2*pi-2.2)*i/11+q.uniform(-.1,.1);lock(G,flow(az,1.32+q.uniform(-.2,.15),1.12,1.19,curl=q.uniform(-.25,.25)),.17,.075,seed=40+i)
        # fringe: big sweeping pieces, parted a little off centre
        for i in range(9):az=-1.0+i*.25;lock(G,flow(az,1.22+.10*abs(az)+.05*(i%2),1.055,1.075,curl=.05*(-1)**i,m=7),.20,.06,seed=60+i,tip=.10)   # underneath, so no skin shows through
        for i,(az,l,cu,w) in enumerate(((-1.08,1.74,-.06,.17),(-.80,1.60,-.12,.20),(-.50,1.47,-.17,.21),(-.20,1.38,-.20,.21),(.10,1.34,-.16,.19),(.34,1.42,.14,.20),(.62,1.52,.18,.21),(.90,1.66,.10,.19),(1.12,1.78,.05,.16))):lock(G,flow(az,l,1.09,1.14,curl=cu,m=7),w,.085,seed=70+i)
        for i,(az,l,cu,w) in enumerate(((-.62,1.30,.26,.14),(.02,1.20,-.40,.16),(.52,1.28,-.22,.15),(-.28,1.12,.22,.14),(.86,1.36,-.10,.14),(-.95,1.42,.10,.13))):lock(G,flow(az,l,1.16,1.215,curl=cu,m=7),w,.07,seed=90+i)
        # his cowlick, the thing you know him by
        top=Vector((-.09,.02,h*1.05))
        for i,(x,y,z) in enumerate(((.05,.10,.13),(-.02,.03,.16),(-.10,-.05,.13),(-.13,.09,.09))):lock(G,[top+Vector((0,0,-.05)),top+Vector((x*.25,y*.25,z*.55)),top+Vector((x*.75,y*.75,z*.95)),top+Vector((x*1.5,y*1.5,z*.92))],.095,.06,seed=110+i,face_=(-1,.2,.6),rows=10)
    elif st=='cap':   # a soft black cap pulled low, short hair under it
        me=[cap(lambda c:(c[0]<.04 and c[2]>-h*.25) or (c[0]<-a_*.5 and c[2]>-h*.45))];ck=fabric((.020,.019,.021))
        def sh(V):V[:,0]=V[:,0]*1.03;V[:,2]=np.maximum(V[:,2],-.10)+h*.80;return V
        V,F=soft(H[0]/2*1.10,H[1]/2*1.09,.165,3.6,16,sh);me.append(_me(V,F,ck,[(v[1],v[0]) for v in V]))
        P_=[];F2=[];n_=18
        for i in range(n_+1):
            a=-1.15+2.3*i/n_
            for r_,dz in((.94,.0),(1.0,.0),(1.0,-.028),(.94,-.028)):e=.15*math.cos(a*1.05) if r_==1.0 else 0;P_.append((math.cos(a*.9)*H[0]/2*1.02*r_+e,math.sin(a)*H[1]/2*1.06*r_,h*.62+dz-e*.32))
        for i in range(n_):
            for j in range(4):a=i*4+j;b=i*4+(j+1)%4;F2.append((a,b,b+4,a+4))
        me.append(_me(P_,F2,ck,[(p[1],p[0]) for p in P_]));return me
    else:   # papa: short, swept back and to the side
        me=[cap(lambda c:c[2]>h*.86 or (c[0]<.10 and c[2]>-h*.06) or (c[0]<-a_*.5 and c[2]>-h*.48))]
        for i in range(17):az=1.12+(2*pi-2.24)*i/16;s=abs(az-pi);lock(G,flow(az,(1.88 if s<1.2 else 1.52)+q.uniform(-.06,.06),1.045,1.06),.17,.06,seed=i)
        for i in range(11):   # from the hairline, up and over
            y=-.27+i*.054;x0=a_*.985-abs(y)*.10;z0=h*(.60-.9*abs(y)**1.8);P_=[(x0,y,z0),(x0*.99+.026,y+.018,z0+.085),(x0*.70,y+.045,h*1.085-abs(y)*.10),(x0*.10,y+.075,h*1.11-abs(y)*.12),(-x0*.50,y+.05,h*1.08-abs(y)*.10)];lock(G,P_,.105,.085,seed=30+i,rough=.13,rows=16)
        for i,(y,dy,z) in enumerate(((-.13,-.05,.30),(-.07,-.10,.36),(.10,.06,.34))):lock(G,[(a_*.55,y+.02,h*1.12),(a_*.98,y+.01,h*1.02),(a_*1.09,y+dy*.4,h*.70),(a_*1.045,y+dy,h*z)],.085,.045,seed=80+i,rough=.12)
        for sd_ in(-1,1):lock(G,[(.06,sd_*H[1]*.50,h*.55),(.10,sd_*H[1]*.525,h*.20),(.085,sd_*H[1]*.515,-h*.16)],.11,.045,seed=90+sd_,face_=(0,sd_,0))
        for i,(y,k) in enumerate(((-.17,1),(.02,1.12),(.18,.95))):P_=[(a_*.95,y,h*.74),(a_*1.04,y+.02,h*.95),(a_*.74,y+.07,h*1.14*k),(a_*.1,y+.13,h*1.16*k),(-a_*.4,y+.13,h*1.12)];lock(G,P_,.12,.07,seed=60+i,rough=.13,rows=16)
    me.append(_me(G[0],G[1],hairm(K['hc']),G[2]));return me
# ---------------------------------------------------------------- the person
_IM=[0]
def fimg(K,f):
    a=paint(K['F'],**f);w=a.shape[0];_IM[0]+=1;im=D.images.new('fc%d'%_IM[0],w,w,alpha=True);im.colorspace_settings.name='sRGB';im.alpha_mode='STRAIGHT';im.pixels.foreach_set(a[::-1].ravel());im.update();return im
def hand(R_,p,d,pn,k,m,grip=.5,side=1,point=0):
    """palm block, a slab of fingers that folds, and a thumb. d: where the hand points, pn: where the palm faces"""
    d=Vector(d).normalized();pn=Vector(pn);pn=(pn-d*pn.dot(d)).normalized();w=d.cross(pn)*side;s=k;M=Matrix((d,w,pn)).transposed().to_4x4();M.translation=Vector(p)
    pm=lib(('palm',round(s,3)),lambda:_me(*soft(.066*s,.078*s,.040*s,3.4,10),m));o=ob(pm,R_,mat=M@Matrix.Translation((.052*s,0,0)));a=grip*1.75
    kn=Vector((.105*s,0,-.004*s));fl=lib(('fing',round(s,3)),lambda:_me(*soft(.050*s,.074*s,.033*s,3.2,10),m));A=M@Matrix.Translation(kn)@Matrix.Rotation(-a*.55,4,'Y');ob(fl,R_,mat=A@Matrix.Translation((.030*s,0,0)));B=A@Matrix.Translation((.062*s,0,0))@Matrix.Rotation(-a*.62,4,'Y');ob(fl,R_,mat=B@Matrix.Translation((.026*s,0,0)))
    if point:q=lambda v:M@Vector(v);sweep([q((.07*s,-.040*s,-.002*s)),q((.14*s,-.042*s,0)),q((.205*s,-.042*s,.004*s))],[.050*s]*3,[.048*s]*3,pn,m,R_,2.6,14,.48)
    q=lambda v:M@Vector(v);sweep([q((.012*s,-.058*s,.012*s)),q((.048*s,-.098*s,(.022+.02*grip)*s)),q((.090*s,(-.100+.03*grip)*s,(.034+.045*grip)*s))],[.056*s]*3,[.052*s]*3,pn,m,R_,2.6,14,.48)
def hmat(K,p,lean=0,side=0,twist=0,head_=(0,0,0),neck=(0,0,0)):
    Ms=Matrix.Rotation(lean,3,'Y')@Matrix.Rotation(side,3,'X')@Matrix.Rotation(twist,3,'Z');top=Vector(p)+Ms@Vector((0,0,K['tor'][2]-.02));M=(Matrix.Rotation(head_[2],3,'Z')@Matrix.Rotation(head_[1],3,'Y')@Matrix.Rotation(head_[0],3,'X')).to_4x4();return Matrix.Translation(top+Vector((lean*.05,0,.035))+Vector(neck))@M@Matrix.Translation((.02,0,K['H'][2]/2))
def onhead(kind,q,pelvis,lean=0,side=0,twist=0,head_=(0,0,0),neck=(0,0,0),**_):
    """a point on the head (fractions of half its size: x front, y left, z up) in the person's own space"""
    K=TOY[kind];H=K['H'];return hmat(K,pelvis,lean,side,twist,head_,neck)@Vector((q[0]*H[0]/2,q[1]*H[1]/2,q[2]*H[2]/2))
def toy(kind,loc=(0,0,0),yaw=0,par=None,pelvis=None,lean=0,side=0,twist=0,handR=None,handL=None,dirR=None,dirL=None,palmR=None,palmL=None,gripR=.16,gripL=.16,elbR=(-.3,-.6,-.8),elbL=(-.3,.6,-.8),footR=None,footL=None,knR=(1,-.1,.1),knL=(1,.1,.1),toeR=None,toeL=None,head_=(0,0,0),neck=(0,0,0),over=None,face=None,scarf=None,pointR=0,bare=True):
    K=dict(TOY[kind],**(over or {}));R_=empty(loc,(0,0,yaw),par);sk=skin(K['skin']);tx,ty,tz=K['tor'];aw,lw=K['aw'],K['lw'];tp,lo=fabric(K['top'],K.get('wv','weave')),fabric(K['low'],'denim');ad=K['leg']>.7;fh=.085 if not ad else .10
    p=Vector(pelvis or (0,0,K['leg']+fh));Ms=Matrix.Rotation(lean,3,'Y')@Matrix.Rotation(side,3,'X')@Matrix.Rotation(twist,3,'Z');U=lambda *v:p+Ms@Vector(v)
    # body: a soft block, a little narrower at the shoulders; shirt hem hangs over the trousers
    def body():
        def sh(V):t=(V[:,2]/tz+.5);V[:,1]*=1.03-.10*t;V[:,0]*=1.05-.12*t;return V
        V,F=soft(tx/2,ty/2,tz/2,5,14,sh);return _me(V,F,tp,[(v[1]+v[0]*.8,v[2]) for v in V])
    M=Ms.to_4x4();M.translation=U(0,0,tz/2-.02);ob(lib((kind,'body',K['top']),body),R_,mat=M);bt=plain('btn',(.62,.52,.36),r=.35)
    hip=lib((kind,'hip',K['low']),lambda:_me(*soft(tx/2*.94,ty/2*.94,lw*.62,4.5,10),lo));M2=Ms.to_4x4();M2.translation=U(0,0,-lw*.18);ob(hip,R_,mat=M2)
    f=lambda z:tx/2*(1.05-.12*(z/tz+.02))
    for i in range(3 if not ad else 4):z=tz*(.16+i*(.22 if not ad else .19));o=b3.ball(tuple(U(f(z)+.004,0,z)),(.008,.015 if ad else .013,.015 if ad else .013),bt,(0,lean,0));o.parent=R_
    # placket seam and collar
    c=tz*.965
    for s in(-1,1):
        q=[U(tx*.20,s*.012,c+.015),U(tx*.44,s*ty*.10,c-.045),U(tx*.40,s*ty*.215,c+.004),U(0,s*ty*.25,c+.028),U(-tx*.30,s*ty*.12,c+.03)]
        sweep([U(tx*.475,s*.010,c-.10),U(tx*.42,s*ty*.13,c-.012),U(tx*.12,s*ty*.235,c+.022),U(-tx*.24,s*ty*.17,c+.028),U(-tx*.33,0,c+.03)],[.03,.085,.07,.06,.06],[.022]*5,Ms@Vector((.7,s*.5,.6)),tp,R_,3,12,.4)
    # legs
    for s,ft,kn,toe in((-1,footR,knR,toeR),(1,footL,knL,toeL)):
        h=U(0,s*ty*.245,-.02);ft=Vector(ft) if ft is not None else Vector((0,s*ty*.25,fh*.8));e,b=ik(h,ft,K['leg']*.52,K['leg']*.52,kn);ln=bend(h,e,b);cut=.62 if K.get('short') else .90
        n_=len(ln);d=(b-e).normalized();tdir=Vector(toe) if toe is not None else (Vector((1,s*.10,0)));tdir=(tdir-d*tdir.dot(d)*(.0));tdir.normalize()
        sweep(ln[2:],[lw*.70]*(n_-2),[lw*.70]*(n_-2),(0,1,.01),sk,R_,3.2,16,.3)
        ln2=[h]+[q for q in ln[1:] ];acc=[0]
        for a_,b_ in zip(ln,ln[1:]):acc.append(acc[-1]+(b_-a_).length)
        tot=acc[-1]*cut;pt=[q for q,a_ in zip(ln,acc) if a_<tot-.01];i=len(pt);pt.append(ln[i-1].lerp(ln[i],(tot-acc[i-1])/(acc[i]-acc[i-1]+1e-6)));wd=[lw*(1.10-.02*j/len(pt)) for j in range(len(pt))];sweep(pt,wd,wd,(0,1,.01),lo,R_,4.2,24,.16,.35)
        dd=(pt[-1]-pt[-2]).normalized();sweep([pt[-1]-dd*.030,pt[-1]+dd*.006],[lw*1.16]*2,[lw*1.16]*2,(0,1,.01),lo,R_,4.2,24,.10)
        fm=lib(('foot',kind),lambda:_me(*soft(lw*.68,lw*.42,lw*.30,3.2,10),sk));zz=-d;xx=(tdir-zz*tdir.dot(zz));xx=xx.normalized() if xx.length>.05 else zz.orthogonal().normalized();MF=Matrix((xx,zz.cross(xx),zz)).transposed().to_4x4();MF.translation=b+xx*lw*.30+d*lw*.10;ob(fm,R_,mat=MF)
    # arms
    for s,hd,el_,pn,g,dr in((-1,handR,elbR,palmR,gripR,dirR),(1,handL,elbL,palmL,gripL,dirL)):
        S_=U(0,s*(ty*.5-aw*.10),tz-aw*.60);hd=Vector(hd) if hd is not None else Vector((.06,s*(ty*.5+aw*.7),p.z+.02));hk=1.0 if ad else .80;e,b=ik(S_,hd,K['arm'][0],K['arm'][1],el_);ln=bend(S_,e,b);acc=[0]
        for a_,b_ in zip(ln,ln[1:]):acc.append(acc[-1]+(b_-a_).length)
        tot=acc[-1]*K.get('slv',.80);pt=[q for q,a_ in zip(ln,acc) if a_<tot-.01];i=len(pt);pt.append(ln[i-1].lerp(ln[i],(tot-acc[i-1])/(acc[i]-acc[i-1]+1e-6)));n_=len(ln);up=(e-S_).cross(b-e);up=up if up.length>1e-4 else Vector((0,1,0));dd=(pt[-1]-pt[-2]).normalized()
        sweep(ln[2:],[aw*.66]*(n_-2),[aw*.62]*(n_-2),up,sk,R_,3.2,16,.25);wd=[aw*(1.12-.06*j/len(pt)) for j in range(len(pt))];sweep(pt,wd,wd,up,tp,R_,4.2,24,.12,.42);sweep([pt[-1]-dd*.034,pt[-1]+dd*.008],[aw*1.17]*2,[aw*1.17]*2,up,tp,R_,4.2,24,.12)
        d=Vector(dr) if dr is not None else (b-e);hand(R_,b-d.normalized()*.012,d,pn if pn is not None else (0,-s,0),hk*1.12,sk,g,s,pointR if s<0 else 0)
    # head
    H=K['H'];top=U(0,0,tz-.02);nb=top+Vector((0,0,.0));sweep([U(0,0,tz-.10),nb+Vector((0,0,.10))],[.17 if ad else .13]*2,[.17 if ad else .13]*2,(1,0,0),sk,R_,2.6,18,.1)
    HM=hmat(K,p,lean,side,twist,head_,neck);hh=empty();hh.parent=R_;hh.matrix_local=HM
    if kind not in _HG:
        def sh(V):t=V[:,2]/H[2]+.5;q=np.clip(1-t/.55,0,1);V[:,1]*=1-.10*q**1.5;V[:,0]*=1-.05*q**1.5;return V
        V,F=soft(H[0]/2,H[1]/2,H[2]/2,K['n'],30,sh);uv=[(v[1]/H[1]*1.0+.5,v[2]/H[2]*1.0+.5) if v[0]>-.02 else (5,5) for v in V];_HG[kind]=(V,F,uv,scalp(K))
    V,F,uv,hr=_HG[kind];me=_me(V,F,facem(K['skin'],fimg(K,dict(face or {}))),uv);ob(me,hh)
    if hair_on[0]:
        for q in hr:q.use_fake_user=True;ob(q,hh)
    for s in(-1,1):
        er=lib(('ear',kind),lambda:_me(*soft(.055,.032,.075,2.6,8),sk));ob(er,hh,(-.03,s*(H[1]/2*.985),-H[2]*.09),(0,-.15,s*.25))
    if (K.get('scarf') if scarf is None else scarf):
        kr=fabric(*[(q[0],'krama',q[1]) for q in [K.get('sc',((.045,.105,.28),(.72,.72,.70)))]][0]);z=tz+.005;L_=[]
        for i in range(17):a=-pi*.30+2*pi*i/16*.93+pi*.0;L_.append(U(.005+math.cos(a)*tx*.60,math.sin(a)*ty*.36,z+.028*math.sin(a*2+1)-.035*math.cos(a)))
        sweep(L_,[.115]*17,[.062]*17,(0,0,1),kr,R_,2.8,18,.4);sweep([U(tx*.50,-ty*.10,z-.02),U(tx*.60,-ty*.14,z-.14),U(tx*.575,-ty*.16,z-.34)],[.10,.125,.14],[.05,.035,.022],Ms@Vector((1,0,0)),kr,R_,2.8,18,.3)
    return R_
_HG={};hair_on=[1]
def sit(k):   # cross-legged on the floor
    K=TOY[k];l,w,ty=K['leg'],K['lw'],K['tor'][1];z=w*.62
    return dict(pelvis=(0,0,z),footR=(l*.40,.10*l+.02,w*.42),footL=(l*.27,-.14*l,w*.40),knR=(.45,-1,.12),knL=(.45,1,.12),toeR=(.1,1,0),toeL=(.1,-1,0))
def flute(par,a,b,r=.022,wrap=True):
    a,b=Vector(a),Vector(b);d=b-a;m=plain('bam',(.62,.40,.16),r=.38,coat=.35,var=.25,nb=.06,ns=30);dk=plain('hole',(.03,.018,.01),r=.8);cyl_=lambda f,g,k,mt:b3.cyl(a+d*f,a+d*g,r*k,mt,par);cyl_(0,1,1,m);bd=plain('bnd',(.30,.14,.05),r=.5);[cyl_(f-.012,f+.012,1.16,bd) for f in(.02,.98)];n=d.normalized();u=n.cross(Vector((0,1,0)));u=u.normalized() if u.length>.1 else n.orthogonal()
    for i in range(6):p=a+d*(.45+i*.075);o=b3.ball(p+u*r*.86,(r*.34,)*3,dk);o.parent=par
    if wrap:   # a strip of his father's scarf
        kr=fabric((.045,.105,.28),'krama',(.72,.72,.70));sweep([a+d*.27,a+d*.30,a+d*.35,a+d*.38],[r*2.5,r*2.9,r*2.9,r*2.5],[r*2.5,r*2.9,r*2.9,r*2.5],u,kr,par,2.2,18,.2)
from mathutils import Euler
