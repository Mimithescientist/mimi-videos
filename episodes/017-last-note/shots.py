SHOT={}
def shot(n,setup):
    def d(f):SHOT[n]=(setup,f);return f
    return d
def loc2(loc,yaw,p):return Matrix.Rotation(-yaw,3,'Z')@(Vector(p)-Vector(loc))
def wld(loc,yaw,p):return Matrix.Rotation(yaw,3,'Z')@Vector(p)+Vector(loc)
# ---------- his father's house at night, one oil lamp
LP=(.98,.62,.0)   # the lamp on the floor
def oil(p):
    br=plain('brass',(.50,.32,.10),r=.28,metal=1);gl_=D.materials.get('lampglass')
    if not gl_:gl_=D.materials.new('lampglass');gl_.use_nodes=True;t=gl_.node_tree;t.nodes.clear();a=N(t,'BsdfTransparent');b=N(t,'BsdfGlossy',Roughness=.05);m=N(t,'MixShader');m.inputs[0].default_value=.10;o=N(t,'OutputMaterial');t.links.new(a.outputs[0],m.inputs[1]);t.links.new(b.outputs[0],m.inputs[2]);t.links.new(m.outputs[0],o.inputs[0])
    x,y,z=p;cyl((x,y,z),(x,y,z+.03),.095,br,None,.085);cyl((x,y,z+.03),(x,y,z+.10),.075,br,None,.06);cyl((x,y,z+.10),(x,y,z+.125),.045,br);g=cyl((x,y,z+.125),(x,y,z+.33),.055,gl_,None,.038);g.visible_shadow=False
def s_night():
    room('home');oil(LP);EX(.42);world((.010,.012,.022),(.022,.032,.065),(.03,.045,.10),1);sky((.10,.17,.36),(.02,.04,.12),18,-4,16,40,1.1);[palm(x,y,h,1.0,seed=i) for i,(x,y,h) in enumerate(((-.6,9,3.4),(1.9,12,4.4),(3.6,10,3.0)))]
    q=random.Random(6)   # lanterns far away, soft circles through the window
    for i in range(26):ball((q.uniform(-7,7),q.uniform(13,17),q.uniform(-1.0,4.2)),(.05*q.uniform(.7,1.5),)*3,glow('lan%d'%(i%3),((1,.50,.16),(1,.66,.30),(1,.36,.14))[i%3],9))
def night(u,k=1):
    fl=1+.035*wob(u,7)+.02*wob(u,17,2);x,y,z=LP;o=ball((x,y,z+.185+.004*wob(u,9)),(.014,.014,.036*fl),glow('flame',(1,.55,.16),26));o.visible_shadow=False
    lamp('POINT',(x,y,z+.22),26*fl*k,(1,.56,.22),.05);lamp('AREA',(1.5,-1.3,1.25),46*fl*k,(1,.62,.32),.9,(0,1.2,.75));lamp('AREA',(-2.6,-1.6,1.9),17*k,(.42,.58,1),1.8,(0,1.2,.7));lamp('AREA',(.6,3.0,1.75),130,(.34,.52,1),1.1,(0,.9,.6));lamp('AREA',(-1.6,2.8,2.6),80*k,(1,.60,.30),.7,(-.2,1.1,.9))
def gold_light(p,e):lamp('POINT',p,e,(1,.58,.18),.18)
DP,DY=(-.44,1.02,.02),rad(-46);PP,PY=(.42,1.30,.02),rad(-128)
def fl_pose(kind,b,u,amp=1,tilt=.60,ln=.60,lift=(0,0,0)):
    """hands and flute for someone playing; b: the body pose"""
    a=T.onhead(kind,(1.06,0,-.60),**b)+Vector(lift);d=Vector((tilt,0,-math.sqrt(1-tilt*tilt)));e=a+d*ln;p=lambda f:a+d*(ln*f);side=Vector((0,1,0));f=lambda i:.012*max(0,math.sin(u*5.2+i))*amp
    return a,e,dict(handR=p(.40)+Vector((-.035,-.045,0)),handL=p(.70)+Vector((-.035,.045,0)),dirR=(.55,.75,.10+f(0)),dirL=(.55,-.75,.10+f(2)),palmR=(.6,-.1,-.35),palmL=(.6,.1,-.35),gripR=.62+.10*math.sin(u*5.2)*amp,gripL=.62+.10*math.sin(u*5.2+2)*amp,elbR=(-.1,-1,-.35),elbL=(-.1,1,-.35))
def papa(u,face,head_=(0,0,0),playing=1,lean=.05,loc=PP,yaw=PY,lift=(0,0,0),**kw):
    b=dict(T.sit('papa'),lean=lean+.012*math.sin(u*1.7),head_=head_);a,e,h=fl_pose('papa',b,u,playing,lift=lift);h.update(kw);R_=T.toy('papa',loc,yaw,face=face,**b,**h);T.flute(R_,a,e,.021);return wld(loc,yaw,e),wld(loc,yaw,a)
def dara(u,face,head_=(0,0,0),lean=.10,loc=DP,yaw=DY,**kw):
    b=dict(T.sit('dara'),lean=lean+.014*math.sin(u*1.9+1),head_=head_);h=dict(handR=(.27,-.09,.17),handL=(.27,.09,.17),palmR=(0,.3,-1),palmL=(0,-.3,-1),gripR=.3,gripL=.3,dirR=(1,.5,-.1),dirL=(1,-.5,-.1),elbR=(-.3,-1,-.2),elbL=(-.3,1,-.2));h.update(kw);return T.toy('dara',loc,yaw,face=face,**b,**h)
def notes(e,u,n=14,gap=.38,t0=-3.0,stop=99,way=(-.14,-.10,.02)):
    for i in range(n):
        s=t0+i*gap
        if s<stop:note_(e,u-s,i,3.2,way=way,r=.021)
@shot('lesson',s_night)
def f(u):
    night(u);sw=wob(u,.75);e,a=papa(u,dict(blush=.6,blink=1,smile=.35,brow=.35),head_=(.05*sw,.10+.03*math.sin(u*2.2),.10+.05*sw));notes(e,u)
    dara(u,dict(open_=1.12,smile=.7,mouth=.22+.12*ss(1,1.8,u),brow=.5,gaze=(.45+.25*wob(u,.8),.35),blink=bl(u,1.5,3.3)),head_=(.06*wob(u,.7,1),-.12,.20+.08*wob(u,.8)))
    dust(u,(0,1.0,1.0),(1.3,.8,.9),44,(1,.62,.28),1.2);cam(key(u,[(0,(.12,-2.75,1.12)),(4,(.06,-2.30,1.02))]),(.02,1.15,.68),41,(-.1,.98,.8),1.5)

@shot('awe',s_night)
def f(u):   # the song through his eyes
    night(u);e,a=papa(u,dict(blush=.6,blink=1,smile=.3),head_=(0,.1,.1));e2=Vector((-.10,.62,.52))
    for i in range(15):note_(e2,u+2.6-i*.36,i,3.2,way=(-.05,-.02,.03),r=.022)
    k=ss(.2,1.8,u);dara(u,dict(open_=1.12+.12*k,smile=.75,mouth=.16+.22*k,brow=.5+.3*k,gaze=(.30-.5*k+.2*wob(u,.9),.35+.45*k),blink=bl(u,.5),blush=1.1,wet=.25),head_=(.05*wob(u,.7,1),-.10-.12*k,.02-.10*k),yaw=rad(-70))
    gold_light((-.16,.50,.70),7+2*wob(u,3));dust(u,(-.4,.9,.9),(.7,.6,.6),40,(1,.62,.28),1.3);cam(key(u,[(0,(-.10,-.62,.70)),(2.6,(-.14,-.40,.72))]),(-.42,1.0,.80),40,(-.42,.72,.8),1.5)
@shot('stop',s_night)
def f(u):   # he stops, one eye opens
    night(u);st=1.15;k=ss(st,st+.35,u);op=ss(st+.55,st+.8,u);lo=ss(st+.9,st+1.7,u);sw=wob(u,.75)*(1-k)
    e,a=papa(u,dict(blush=.6,blink=1-op,happy=0,open_=.95,gaze=(-.75,-.35),smile=.35+.55*lo,brow=.1+.5*op),head_=(.05*sw,.10-.10*lo,.10-.12*lo),playing=1-k,lift=(.02*lo+.012*k,0,-.13*lo));notes(e,u,16,.34,-3.2,stop=st)
    dara(u,dict(open_=1.1,smile=.7*(1-k),mouth=.25*(1-k)+.12*k,brow=.6,gaze=(.6,.3),blink=bl(u,st+.45)),head_=(0,-.12,.25),yaw=rad(-20),loc=(-.56,.86,.02))
    dust(u,(0,1.0,1.0),(1.3,.8,.9),40,(1,.62,.28),1.2);cam(key(u,[(0,(-.22,-1.05,1.02)),(3.6,(-.14,-.82,1.02))]),(.36,1.20,.93),36,(.36,1.05,1.0),1.5)
@shot('what',s_night)
def f(u):   # the face every child makes
    night(u);papa(u,dict(blush=.6,smile=.6),head_=(0,0,.1),playing=0,lift=(0,0,-.13));tk=1 if .55<u<1.75 else 0;pu=ss(1.8,2.1,u)
    dara(u,dict(open_=1.08-.12*pu,smile=.05-.45*pu,mouth=tk*(.10+.34*abs(math.sin(u*8.5))),brow=.55-.5*pu,sad=.35*(1-pu),mad=.55*pu,gaze=(.62,.42),blink=bl(u,.35,2.25),blush=1+.5*pu),head_=(.10*ss(.3,.7,u)-.16*pu,-.16+.04*tk*math.sin(u*8),.14),yaw=rad(-62),handR=mix((.27,-.09,.17),(.20,-.20,.20),pu),handL=mix((.27,.09,.17),(.20,.20,.20),pu))
    dust(u,(-.4,.9,.9),(.7,.6,.6),34,(1,.62,.28),1.2);cam(key(u,[(0,(-.06,-.66,.72)),(2.6,(-.10,-.50,.73))]),(-.42,1.0,.78),40,(-.42,.72,.8),1.5)
@shot('ready',s_night)
def f(u):   # "when you're ready", a tap on the nose
    night(u);re=ss(.9,1.5,u)*(1-ss(2.35,2.9,u));tap=ss(1.75,1.9,u)-ss(1.9,2.1,u)*.6;tk=1 if (.25<u<1.75) else 0;gig=ss(1.9,2.15,u);b=dict(T.sit('dara'),lean=.10,head_=(.04-.08*gig,-.14+.10*tap,.10))
    n=wld(DP,rad(-34),T.onhead('dara',(1.0,.05,-.27),**b));h=loc2(PP,rad(-124),n+Vector((.30-.035*tap,.02,-.005)))
    papa(u,dict(blush=.6,smile=.75,mouth=tk*(.06+.20*abs(math.sin(u*7.5))),open_=.96,gaze=(-.55,-.35),brow=.45,blink=bl(u,2.6)),head_=(-.05,.12+.02*math.sin(u*7)*tk,-.16),playing=0,lean=.08+.06*re,yaw=rad(-124),lift=(0,0,-.13),handR=mix((.30,-.16,.40),h,re),pointR=1 if re>.02 else 0,dirR=mix((.6,.5,-.2),(1,.1,-.05),re),palmR=mix((0,.3,-1),(0,.2,-1),re),gripR=.45+.5*re)
    dara(u,dict(open_=1.12-.1*gig,smile=.15+.85*gig,mouth=.42*gig,blink=max(bl(u,.7),gig),happy=1,brow=.5,gaze=(.55,.45-.5*re),blush=1+.6*gig),head_=b['head_'],yaw=rad(-34))
    dust(u,(0,1.0,1.0),(1.2,.8,.8),40,(1,.62,.28),1.2);cam(key(u,[(0,(.10,-1.98,1.02)),(3.8,(.06,-1.66,.97))]),(.02,1.1,.78),40,(-.2,.85,.82),1.7)
# ---------- the morning they came
def fireglow():   # a burning-red morning sky, brighter near the ground
    m=D.materials.new('fireg');m.use_nodes=True;t=m.node_tree;t.nodes.clear();g=N(t,'NewGeometry');sp=N(t,'SeparateXYZ');t.links.new(g.outputs['Position'],sp.inputs[0]);mr=N(t,'MapRange');mr.inputs['From Min'].default_value=-.4;mr.inputs['From Max'].default_value=4.6;t.links.new(sp.outputs['Z'],mr.inputs[0]);r=ramp(t,mr.outputs[0],[(0,(1,.30,.045)),(.35,(.95,.13,.018)),(1,(.34,.022,.010))]);e=N(t,'Emission',Strength=.85);t.links.new(r.outputs[0],e.inputs[0]);o=N(t,'OutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
def s_red():room('home');bx(-9.1,-6,-2,-9,9,6,fireglow(),0);EX(.42);world((.02,.01,.01),(.09,.035,.03),(.05,.03,.05),1);sky((1.0,.30,.10),(.28,.08,.08),18,-4,16,40,.9);pw=wood('porch',(.16,.085,.045),(.34,.20,.11),False,.5);[bx(-6.2,-1.0+i*.24,-.06,-3.42,-1.0+i*.24+.232,-.002,pw,.008) for i in range(18)];bx(-.09,.70,.001,.11,1.42,.004,plain('slot',(.004,.003,.003),r=1),0);o=bx(-.40,-.105,-.02,.38,.105,.02,wood('flohome',(.16,.085,.045),(.34,.20,.11),False,.42),.008);o.location=(-.36,1.05,.05);o.rotation_euler=(.35,0,pi/2+.08)
def red(u,k=1):fl=1+.13*wob(u,6);lamp('AREA',(-6.2,1.1,2.1),1500*fl*k,(1,.34,.10),1.2,(.2,1.1,.3));lamp('AREA',(.9,-1.5,1.7),46,(1,.66,.46),1.1,(0,1.1,.4));lamp('AREA',(1.7,2.6,1.9),40,(.45,.50,1),1.4,(0,1.1,.4))
def soldier(u,x,y,t0,sp=.55,yaw=0):
    v=(u-t0)*sp;ph=(u-t0)*5.2;s=math.sin(ph);z=T.TOY['soldier']['leg']+.10-.02*abs(s);f=lambda q:(.24*math.sin(q),0,.09+.10*max(0,math.cos(q)));K=T.TOY['soldier']['tor'][1]*.25;a,b=f(ph),f(ph+pi)
    R_=T.toy('soldier',(x+v,y,0),yaw,pelvis=(0,0,z),footR=(a[0],-K,a[2]),footL=(b[0],K,b[2]),face=dict(mad=.55,smile=-.35,open_=.80,blush=0),handR=(.22,-.16,z+.16),handL=(.26,.10,z+.34),gripR=.7,gripL=.7);cyl((.10,-.30,z+.02),(.34,.34,z+.52),.020,plain('gun',(.03,.028,.026),r=.45)).parent=R_;return R_
@shot('hook',s_red)
def f(u):   # hands, the flute, the hole in the floor, boots at the door
    red(u);k=ss(.35,1.8,u);sh_=.003*math.sin(u*34)*(1-k);z=L(.30,-.03,k);c=Vector((.01+sh_,1.06,z));a=c+Vector((0,-.30,.02*(1-k)));b=c+Vector((0,.30,-.02*(1-k)));up=ss(1.75,2.3,u)
    T.flute(None,a,b,.021);zz=max(z,.02)
    P0,py=(.02,1.86,0),rad(-90);T.toy('papa',P0,py,pelvis=(-.18,0,.30),lean=.42,footR=(-.62,-.14,.10),footL=(-.62,.14,.10),knR=(1,0,-1),knL=(1,0,-1),handR=loc2(P0,py,(-.10,1.24,zz+.07+.06*up)),handL=loc2(P0,py,(.10,1.36,zz+.07+.05*up)),dirR=(.75,.15,-.45),dirL=(.75,-.2,-.45),palmR=(-.4,0,-.9),palmL=(-.4,0,-.9),gripR=.60-.45*up,gripL=.60-.45*up,face=dict(sad=.6),scarf=False)
    D0,dy=(.02,.42,0),rad(90);T.toy('dara',D0,dy,**{**T.sit('dara'),'lean':.24},neck=(-.10,0,0),handR=loc2(D0,dy,(.09,.84,zz+.06+.06*up)),handL=loc2(D0,dy,(-.09,.92,zz+.06+.05*up)),dirR=(.8,.2,-.4),dirL=(.8,-.2,-.4),palmR=(-.4,0,-.9),palmL=(-.4,0,-.9),gripR=.60-.4*up,gripL=.60-.4*up,face=dict(sad=.6))
    soldier(u,-5.7,.80,-.6,.6);soldier(u,-6.5,1.52,-1.1,.55);dust(u,(-.6,1.0,.35),(1.6,.8,.4),40,(1,.42,.14),1.8,rise=.03)
    st=max(0,1-((u%.9)/.12)) if u>.1 else 0;cam(key(u,[(0,(1.42,1.05,.34+.006*st)),(2.7,(1.18,1.06,.27+.006*st))]),(-.6,1.07,.26),42,(.02,1.06,.12),1.7,shake=.003+.004*st,t=u)
@shot('fear',s_red)
def f(u):   # his hand on the boy's cheek: not a sound
    red(u);D0,dy=(-.26,1.02,0),rad(-48);tr=.004*math.sin(u*30);b=dict(T.sit('dara'),lean=.04,head_=(.03,.02-.10*ss(1.3,1.7,u),.16-.42*ss(1.35,1.75,u)+.36*ss(2.1,2.4,u)))
    ck=wld(D0,dy,T.onhead('dara',(.55,1.02,-.40),**b));P0,py=(.50,1.24,.02),rad(-138);h=loc2(P0,py,ck+Vector((.05,.015,-.02)))
    T.toy('dara',(D0[0]+tr,D0[1],0),dy,face=dict(open_=1.28,sad=.85,smile=-.45,mouth=.10+.05*math.sin(u*9),gaze=(.55-1.15*ss(1.25,1.6,u)+1.1*ss(2.05,2.35,u),.25),brow=.5,wet=.9,blink=bl(u,.7,2.0),shake=math.sin(u*40),blush=.7),handR=(.20,-.10,.24),handL=(.20,.10,.26),dirR=(.3,.7,.5),dirL=(.3,-.7,.5),palmR=(-1,0,0),palmL=(-1,0,0),gripR=.7,gripL=.7,**b)
    b2=dict(T.sit('papa'),lean=.12,head_=(-.06,.10,.12));T.toy('papa',P0,py,face=dict(sad=.75,open_=1.0,smile=-.05,mouth=.14*max(0,math.sin(u*8)) if .3<u<1.2 else 0,gaze=(-.55,-.35),wet=.6,brow=.2,blink=bl(u,1.0)),handR=h,dirR=(.7,.55,.35),palmR=(.3,-1,0) if 0 else (.2,.9,0),gripR=.12,handL=(.36,.14,.30),scarf=False,**b2)
    dust(u,(-.2,1.0,.9),(1.0,.6,.6),34,(1,.42,.14),1.6);cam(key(u,[(0,(.10,-1.28,.94)),(2.7,(.06,-1.02,.90))]),(.08,1.1,.80),39,(-.26,.75,.75),1.6,shake=.006,t=u)
@shot('boots',s_red)
def f(u):   # the doorway fills up
    red(u);soldier(u,-5.3,1.06,0,.62 if u<2.4 else .62*2.4/u);dust(u,(-1.4,1.0,.8),(1.6,.8,.8),40,(1,.42,.14),1.6);b=dict(T.sit('dara'),lean=.06,head_=(0,-.10,.0));T.toy('dara',(-1.30,.62,0),rad(170),face=dict(),**b)
    cam(key(u,[(0,(.62,1.22,.66)),(3.2,(.34,1.20,.64))]),(-3.0,1.10,.92),40,(-3.4,1.06,.9),1.9,shake=.006,t=u)
