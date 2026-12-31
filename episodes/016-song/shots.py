SHOT={}
def shot(n,setup):
    def d(f):SHOT[n]=(setup,f);return f
    return d
def loc2(loc,yaw,p):return Matrix.Rotation(-yaw,3,'Z')@(Vector(p)-Vector(loc))
kneel=lambda k,**f:dict(dict(pelvis=(0,0,KIND[k]['leg']*.5+.03),footR=(-KIND[k]['leg']*.46,-.12,.07),footL=(-KIND[k]['leg']*.46,.12,.07),knR=(.5,-.1,-1),knL=(.5,.1,-1)),**f)
def day(e=1,c=(1,.80,.52)):lamp('AREA',(2.9,7.2,5.6),1500*e,c,.7,(-.2,1.1,.3));lamp('AREA',(.7,3.0,1.45),45*e,(1,.86,.66),1.3,(.2,0,.8));lamp('AREA',(-1.5,-3.6,3.0),150*e,(1,.80,.60),3,(0,1.2,.8));lamp('AREA',(2.6,-2.5,1.6),50*e,(.70,.80,1),2.5,(0,1.2,.8))
def gold_light(p,e):lamp('POINT',p,e,(1,.58,.18),.18)
# ---------- 1975, the hiding
def s_dusk():room('home');outside((1.0,.30,.08),(.30,.10,.10),1.3);EX(.35);sky((1,.34,.10),(.7,.18,.07),-0,-3,6,12,1.6) if 0 else None;bx(-9.1,-3,-2,-9,6,6,glow('fire_bg',(1,.20,.035),1.1),0);world((.02,.01,.01),(.10,.04,.03),(.05,.03,.05),1)
@shot('hide',s_dusk)
def f(u):
    fl=1+.14*wob(u,5);lamp('AREA',(1.0,5.4,3.0),620*fl,(1,.36,.12),1.0,(.1,1.1,.9));lamp('AREA',(-2.9,1.1,1.5),70*fl,(1,.36,.13),1.4,(.2,1.2,1.1));lamp('AREA',(-.6,-2.6,2.3),58,(1,.74,.52),1.6,(.1,1.2,1.1))
    P0,py=(-.50,1.12,0),rad(6);D0,dy=(.34,1.22,0),rad(192);k=ss(.55,1.35,u);c=Vector(mix((-.02,1.02,1.02),(.215,1.16,.93),k));tr=.006*math.sin(u*31)
    a=c+Vector((-.03,-.20,.12));b=c+Vector((.03,.22,-.10));hR=loc2(P0,py,c+Vector((-.05,-.10,.03)));hL=loc2(P0,py,c+Vector((-.05,.12,-.04)));g=ss(1.0,1.7,u)
    doll('papa',P0,py,lean=.12+.05*k,handR=hR,handL=hL,palmR=(.8,.6,0),palmL=(.8,-.6,0),gripR=.5,gripL=.5,head_=(0,.04,-.05),sad=.75,open_=1.02,brow=.2,mouth=.22*max(0,math.sin(u*9))*(1 if .3<u<1.9 else 0),gaze=(.05,-.12),blink=bl(u,2.3),wet=.5,**kneel('papa'))
    doll('dara',(D0[0]+tr,D0[1],0),dy,handR=loc2(D0,dy,mix((.36,1.42,.70),c+Vector((.02,.10,.0)),g)),handL=loc2(D0,dy,mix((.40,1.02,.70),c+Vector((.02,-.10,.05)),g)),palmR=(-1,-.2,0),palmL=(-1,.2,0),gripR=.5,gripL=.5,head_=(0,.02+.16*ss(1.2,1.6,u)-.20*ss(2.0,2.5,u),.32-.5*ss(2.5,2.8,u)),sad=.95,open_=1.18+.12*ss(2.4,2.7,u),gaze=(-.1*0+.5*ss(2.4,2.6,u),.25-.6*ss(1.1,1.5,u)+.6*ss(1.9,2.3,u)),mouth=.10+.12*ss(2.4,2.7,u),blink=bl(u,1.0),wet=.8)
    flute(None,a,b,.020);G=([],[]);d=(b-a);tb(G,[a+d*.22,a+d*.4+Vector((0,0,.01)),a+d*.6,a+d*.80],[.036,.046,.045,.034],5,12);DL._mesh(G,krama(),None)
    cam(key(u,[(0,(-.52,-1.25,1.50)),(3.4,(-.40,-.98,1.46))]),key(u,[(0,(.10,1.15,1.20)),(3.4,(.16,1.18,1.26))]),40,(.22,1.1,1.35),2.4,shake=.006,t=u);dust(u,(0,.6,1.2),(1,.8,.9),30,(1,.40,.14),1.5)
@shot('door',s_dusk)
def f(u):
    fl=1+.12*wob(u,6);lamp('AREA',(-6.4,1.1,2.3),1500*fl,(1,.34,.10),1.2,(-.2,1.1,.4));lamp('AREA',(1.6,-1.4,2.6),34,(1,.62,.42),1.4,(-.8,1,.9));k=ss(.35,1.5,u)
    p=stepper('soldier',2.6*u if u<1.5 else 3.9,1-ss(1.2,1.5,u));z=p['pelvis'][2]+.72;p.update(handR=(.16,-.30,z-.42),handL=(.30,.05,z-.30),elbL=(-.4,1,-.6));R_=doll('soldier',(L(-4.6,-3.35,k),1.12,0),0,mad=.9,open_=.7,**p)
    pw=wood('porch',(.16,.085,.045),(.34,.20,.11),False,.5);[bx(-6.2,-1.0+i*.24,-.06,-3.42,-1.0+i*.24+.232,-.002,pw,.008) for i in range(18)];[cyl((-6.1,y_,0),(-6.1,y_,.95),.05,pw) for y_ in(-.4,.8,2.0)];cyl((-6.1,-1,.95),(-6.1,3.2,.95),.04,pw)
    bk=plain('gun',(.03,.028,.026),r=.45);wd_=wood('gwd',(.10,.05,.025),(.2,.11,.06),False);o=cyl((.05,-.26,z-.52),(.62,.24,z-.12),.020,bk);o.parent=R_;o=cyl((-.10,-.38,z-.62),(.26,-.08,z-.38),.034,wd_);o.parent=R_
    P0,py=(-.70,1.62,0),rad(186);doll('papa',P0,py,handR=(.10,-.42,.70),handL=(-.36,-.12,.95),elbR=(.2,-1,-.4),elbL=(-.6,1,-.4),head_=(0,0,.05),sad=.4,mad=.2,open_=1.1,**kneel('papa'))
    D0=(-.22,1.50,0);doll('dara',D0,rad(184),handR=(.17,-.02,.92),handL=(.17,.05,.86),palmR=(-1,.3,0),palmL=(-1,-.3,0),head_=(0,.10,.05),sad=1,open_=1.3,gaze=(0,.1))
    cam(key(u,[(0,(1.35,-.62,1.22)),(3.2,(1.12,-.42,1.20))]),(-2.3,1.30,1.18),46,(-.5,.7,1.3) if u<.5 else mix((-.5,.7,1.3),(-3.3,1.1,1.6),ss(.5,1.1,u)),1.8,shake=.008,t=u);dust(u,(-1.4,.8,1.2),(1.6,.8,1),36,(1,.42,.14),1.6)
# ---------- a month earlier: the lesson
def s_day():room('home');outside((1.0,.86,.60),(.36,.66,.92),1.15);EX(.55);world((.05,.04,.03),(.12,.10,.08),(.10,.11,.12),1)
DP,DY=(-.52,1.10,.02),rad(-28);PP,PY=(.55,1.38,.02),rad(-140)
@shot('play',s_day)
def f(u):
    day();e,m=play('papa',PP,PY,u,1,blink=1 if u<3.4 else bl(u,3.6),smile=.25,head_=(.03*wob(u,.8),.10+.03*math.sin(u*2.2),.05*wob(u,.7)),brow=.2)
    ns=[(i*.40-1.6,i) for i in range(16)]
    for t0,i in ns:note_(e,u-t0,i,3.4,way=(-.12,-.05,.02))
    lk=.35*wob(u,1.1)
    doll('dara',DP,DY,lean=.10,handR=(.27,-.10,.24),handL=(.27,.12,.24),head_=(.05*wob(u,.9),-.18+.06*wob(u,1.3),.08+.18*lk),gaze=(-.12+.6*lk,.55),open_=1.16,smile=.75,mouth=.20+.12*ss(1.5,2.2,u),blink=bl(u,1.3,3.9),brow=.5,**seat('dara'))
    gold_light((.1,1.1,1.15),9+2*wob(u,3));dust(u,(.1,1.2,1.2),(1.5,1,1.1),60)
    cam(key(u,[(0,(.25,-3.05,1.30)),(5,(.10,-2.35,1.20))]),(.02,1.2,.86),39,(0,1.15,.9),2.6)
@shot('catch',s_day)
def f(u):
    day();P=lambda t:Vector((.16+.07*math.sin(t*1.5)-.05*ss(1.6,2.4,t),.66+.04*math.cos(t*1.7),.90+.07*math.sin(t*2.0)+.05*t-.05*ss(1.8,2.4,t)));s=P(u);rc=ss(.7,1.9,u)*(1-ss(2.45,2.6,u)*.0);h=loc2(DP,DY,s+Vector((-.045,.02,-.085)));pop=u>2.5
    hd=loc2(DP,DY,s)-Vector((.05,0,.92));yw=math.atan2(hd.y,hd.x)
    if not pop:
        ball(s,(.026+.003*math.sin(u*13),)*3,GOLD);[ball(P(u-j*.06),(.018-.0035*j,)*3,GOLD2) for j in(1,2,3,4)];gold_light(s+Vector((0,-.05,0)),3.2)
    else:
        a=u-2.5;q=random.Random(5);[ball(s+Vector((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.6,1.2)))*(.28*(1-math.exp(-a*3)))-Vector((0,0,.10*a*a)),(.012*max(0,1-a/1.4),)*3,GOLD) for _ in range(22) if a<1.4];gold_light(s,5*math.exp(-a*2))
    doll('dara',DP,DY,lean=.12+.06*rc,handR=(.27,-.10,.24),handL=mix((.27,.12,.24),h,rc),palmL=(.4,-.5,-.8),gripL=.10 if not pop else .5,elbL=(-.1,1,-.6),head_=(.06*wob(u,.8),-.12-.05*rc,yw*.55),gaze=(max(-1,min(1,yw*.9)),.35),open_=1.2+.12*rc,smile=.55+.4*(1 if pop else 0),mouth=.12+.12*rc+.16*ss(2.5,2.65,u),blink=bl(u,.5) if not pop else .0+.45*ss(2.6,2.9,u),brow=.6,**seat('dara'))
    for i in range(6):note_((.45,1.0,.55),u+1.1-i*.5,i+40,3.2,way=(-.15,-.05,.05))
    dust(u,(-.2,.9,1.0),(.8,.6,.7),40);cam(key(u,[(0,(.42,-1.15,1.04)),(4,(.34,-.95,1.02))]),(-.14,1.0,.86),41,(-.40,.92,.95),2.2)
@shot('miss',s_day)
def f(u):
    day();amt=1-ss(3.15,3.7,u);up=ss(3.7,4.1,u);e,m=play('dara',DP,DY,u,amt,head_=(0,.12*amt-.02+.13*ss(3.2,3.6,u)*(1-up),.06+.20*up),blink=1*amt if u<2.6 else bl(u,4.5),sad=.35+.5*ss(2.8,3.3,u),smile=-.35*ss(3,3.4,u),brow=.1,gaze=(-.10+.10*up,-.5*ss(3.1,3.4,u)*(1-up)+.35*up),mouth=.16*(1 if 3.9<u<4.9 and math.sin(u*17)>0 else 0),open_=1.05)
    for i,t0 in enumerate((-.6,-.1,.4,.9,1.4,1.9)):note_(e,u-t0,i+20,2.6,way=(.10,-.10,.02),r=.022)
    a=u-2.45
    if a>0:   # the last note: grey, falls, bounces
        x=e+Vector((.06,-.05,0)) if 0 else Vector((-.20,.72,.40));z=x.z-2.6*a*a;b=0
        if a<.38:p=Vector((x.x+.10*a,x.y,max(.045,.42-2.6*a*a)))
        elif a<.70:c=(a-.38)/.32;p=Vector((x.x+.04+.10*(a-.38),x.y-.02*c,.045+.10*4*c*(1-c)))
        elif a<.92:c=(a-.70)/.22;p=Vector((x.x+.072+.10*(a-.70),x.y-.02,.045+.035*4*c*(1-c)))
        else:p=Vector((x.x+.094+.12*(1-math.exp(-(a-.92)*2)),x.y-.03,.045))
        ball(p,(.030,)*3,GREY if a>.10 else GOLD2)
    doll('papa',PP,PY,lean=.10,handR=(.30,-.12,.34),handL=(.30,.14,.34),head_=(0,.06,.10),gaze=(.25,-.1),smile=.35+.35*ss(3.3,3.9,u),open_=.9,blink=bl(u,1.8,4.2),brow=.3,**seat('papa'))
    dust(u,(.1,1.2,1.0),(1.4,.9,1.0),46);cam(key(u,[(0,(.55,-1.75,1.02)),(5.2,(.34,-1.42,.96))]),key(u,[(0,(-.08,1.1,.80)),(5.2,(-.04,1.1,.82))]),45,(-.40,.95,.8),2.4)
@shot('again',s_day)
def f(u):
    day();hw=Vector((-.46,1.06,1.10));r_=ss(.9,1.6,u);sw=.055*math.sin(u*8)*ss(1.6,1.8,u)*(1-ss(3.2,3.6,u));pt=Vector(PP)
    h=loc2(PP,PY,hw+Vector((.02+sw,-.02,.14)))
    doll('papa',PP,PY,lean=.10+.16*r_,**{**seat('papa'),'handR':mix((.30,-.12,.34),h,r_),'handL':(.30,.14,.34)},palmR=(-.2,.2,-1),gripR=.10,elbR=(-.1,-1,.1),head_=(0,.08+.05*r_,.06),gaze=(.2,-.15),smile=.50+.55*ss(3.2,3.9,u),mouth=(.10+.24*max(0,math.sin(u*7)))*(ss(.8,1.0,u)-ss(3.3,3.5,u)),open_=1.0,blink=max(bl(u,.6,4.3),.06),brow=.65,sad=.25)
    pl=ss(.4,1.0,u);amt=0
    play('dara',DP,DY,u,0,head_=(sw*1.6,.05-.14*ss(1.6,2.4,u),.20+sw*.8),gaze=(-.05,.45),sad=.5*(1-ss(1.8,2.8,u)),smile=-.2+.95*ss(1.9,3.0,u),mouth=.18*ss(2.6,3.2,u),blink=max(bl(u,1.2,4.1),.5*ss(1.6,1.75,u)*(1-ss(2.2,2.5,u))),open_=1.1,brow=.2,wet=0)
    dust(u,(.1,1.2,1.1),(1.3,.9,1.0),50);cam(key(u,[(0,(-.30,-1.78,1.22)),(5,(-.16,-1.42,1.16))]),(-.06,1.2,.94),44,(0,1.1,1.0),2.4)
# ---------- April 17, 1975
def s_street():street();EX(-.05);world((.30,.22,.14),(.62,.50,.34),(.40,.44,.46),.55);lamp('SUN',(6,-9,14),3.1,(1,.80,.54),.02,(0,6,0))
def crowd(u,n,x0,x1,y0,y1,sp=.75,seed=1,skip=None):   # everybody walks toward the camera
    q=random.Random(seed);Lh=y1-y0
    for i in range(n):
        x=q.uniform(x0,x1);y=q.uniform(0,Lh);v=sp*q.uniform(.85,1.12);yy=y0+(y-v*u)%Lh;ph=u*v*5.0+q.uniform(0,6.28)
        if skip and skip(x,yy):continue
        walker(i,ph,x,yy)
@shot('street',s_street)
def f(u):
    truck(1.75,5.2,rad(-101));p=stepper('soldier',0,0);z=p['pelvis'][2]+.72;ml=max(0,math.sin(u*10))*(1 if (u%2.6)<1.9 else 0);T_=(1.45,5.0,.80);y_=rad(-112+10*wob(u,.6))
    p.update(handR=(.36,-.03,z+.30),elbR=(.2,-1,-.4),handL=(.10+.25*ml,.60,z+.02+.25*ml),elbL=(-.2,1,-.2));R_=doll('soldier',T_,y_,mad=.9,mouth=.5*ml+.1,open_=.8,**p);o=cyl((.30,-.02,z+.30),(.66,-.02,z+.36),.055,plain('meg',(.72,.70,.64),r=.4),None,.17);o.parent=R_
    p=stepper('soldier',0,0);z=p['pelvis'][2]+.72;p.update(handR=(.18,-.24,z-.36),handL=(.30,.10,z-.24));R2=doll('soldier',(-3.2,2.6,0),rad(-50),mad=.7,open_=.75,**p);o=cyl((-.05,-.30,z-.52),(.55,.26,z-.06),.022,plain('gun',(.03,.028,.026),r=.45));o.parent=R2
    crowd(u,16,-2.2,.55,-.6,7,.80,3);crowd(u,18,-2.4,.3,6.4,24,.80,4);cam(key(u,[(0,(-.85,-4.4,3.1)),(5.4,(-.45,-3.6,2.3))]),key(u,[(0,(.35,5,2.0)),(5.4,(.45,5,1.95))]),48,(1.2,5,1.6),5,shake=.012,t=u);dust(u,(0,0,1.6),(2.4,2.6,1.4),50,(1,.80,.55),.9,.010)
def pair(u,y,sp=.75,xo=0,**e):   # father and son, hand in hand, walking toward the camera
    ph=u*sp*5.0;P=stepper('papa',ph,.75);d=stepper('dara',ph*1.25+1,.85);hp=Vector((xo-.05,y-.17,.84+.02*math.sin(ph*2)));yw=-pi/2;pl=(xo-.36,y,0);dl=(xo+.30,y-.05,0)
    P['handL']=loc2(pl,yw,hp+Vector((-.0,0,.05)));d['handR']=loc2(dl,yw,hp+Vector((.02,0,-.02)));z=P['pelvis'][2]+.72;P['handR']=(.10,-.24,z+.42);P['elbR']=(.4,-1,.1)
    R_=doll('papa',pl,yw,**{**P,'gripL':.6,'palmL':(.1,1,.1),'sad':.6,'open_':1.0,'brow':.1,'head_':(0,.02,.12*wob(u,.7)),'gaze':(.3*wob(u,.9),.1),'blink':bl(u,1.7),**e.get('p',{})});bundle(R_,(.02,-.10,z+.70),.26,(.44,.33,.20))
    zz=d['pelvis'][2]+.47;d['handL']=(.17,.03,zz-.15);d['elbL']=(-.3,1,-.6);doll('dara',dl,yw,**{**d,'palmL':(-1,-.2,0),'gripR':.6,'palmR':(.1,-1,-.1),'gripL':.4,'sad':.8,'open_':1.18,'wet':.3,'head_':(0,-.08,.25*wob(u,.8,1)),'gaze':(.5*wob(u,1.1),.3),'blink':bl(u,.9,3.1),'mouth':.08,**e.get('d',{})})
@shot('leave',s_street)
def f(u):
    y=1.9-.62*u;pair(u,y,.62);crowd(u,26,-2.4,2.4,-.6,17,.66,8,skip=lambda x,yy:abs(x)<.95 and yy<y+1.2 or (abs(x)<.8 and yy<3.6));cam(key(u,[(0,(.42,-3.6,1.05)),(4.2,(.36,-3.9,1.12))]),(-.02,y*.5,1.18),40,(.05,y,1.4),2.2,shake=.012,t=u);dust(u,(0,-1,1.4),(1.4,1.4,1.1),40,(1,.80,.55),.9,.008)
# ---------- the road
def s_road(m,sun=True):
    def g():
        country(m)
        if m=='sun':EX(.42);world((.10,.06,.05),(.75,.34,.16),(.26,.20,.28),.60);lamp('SUN',(-9,40,8),3.4,(1,.50,.20),.03,(0,0,0));lamp('AREA',(3,-9,5),720,(1,.72,.54),6,(0,2,1))
        elif m=='night':EX(1.15);world((.004,.007,.018),(.020,.034,.080),(.006,.010,.026),.9);lamp('SUN',(-8,20,13),.75,(.46,.62,1),.02,(0,0,0));lamp('AREA',(2.4,-4,3),95,(.45,.58,1),4,(0,2,.6))
        else:EX(.10);world((.12,.10,.09),(.72,.54,.40),(.30,.38,.50),.6);lamp('SUN',(9,38,8),2.9,(1,.72,.46),.03,(0,0,0));lamp('AREA',(-3,-9,5),720,(.92,.90,1),6,(0,2,1))
    return g
@shot('road',s_road('sun'))
def f(u):
    crowd(u,64,-1.45,1.45,2.0,46,.62,6);y=1.7-.35*u;pair(u+3,y,.5,-.1);cam(key(u,[(0,(1.7,-5.6,4.4)),(5.4,(1.0,-5.2,2.3))]),key(u,[(0,(-.2,9,.6)),(5.4,(-.1,6,1.5))]),46,(0,5,1),6);dust(u,(0,0,1.8),(2.4,3,1.6),46,(1,.60,.30),1.2,.010)
@shot('hands',s_road('sun'))
def f(u):
    slip=ss(1.9,2.9,u);push=ss(1.0,2.0,u)*.10;gone=ss(2.9,3.7,u);y=.2;ph=u*3.4;hp=Vector((0,y-.12,.86+.012*math.sin(ph*2)))
    P=stepper('papa',ph,.4);d=stepper('dara',ph*1.2+1,.4);yw=-pi/2;pl=(-.42-push-.10*slip-.35*gone,y+.10*slip+.4*gone,0);dl=(.34+push+.04*slip+.10*gone,y-.02,0)
    a=hp+Vector((-.03-.125*slip-.30*gone,.02+.3*gone,.04+.05*slip+.05*gone));b=hp+Vector((.03+.105*slip+.05*gone,0,-.02-.02*slip+.02*gone));P['handL']=loc2(pl,yw,a);d['handR']=loc2(dl,yw,b)
    doll('papa',pl,yw,**{**P,'palmL':(.15,1,.1),'gripL':.75 if slip<.35 else .25,'elbL':(-.3,.6,-1)});doll('dara',dl,yw,**{**d,'palmR':(.15,-1,-.1),'gripR':.75 if slip<.35 else .0,'elbR':(-.3,-.6,-1),'sad':1,'open_':1.3,'mouth':.4})
    for i,(x,t0) in enumerate(((.02,1.5),(-1.0,.2),(1.15,.6),(-.15,2.6),(.9,2.9),(-1.1,2.4))):
        yy=3.2-(u-t0+.6)*1.25
        if -1.0<yy<5 and (yy>.55 or i in(1,2,4,5) or u>2.9):walker(i+2,u*5+i,x+.0,yy)
        if i in(0,3) and yy<5:   # they carry everything they own in cloth bundles
            bo=.015*math.sin((u*5+i)*2);sk=plain('sack%d'%i,(.16,.21,.30) if i==0 else (.30,.12,.11),r=.95,nb=.10);ball((x,yy-.24,.80+bo),(.31,.20,.25),sk);ball((x+.02,yy-.27,1.045+bo),(.055,.05,.05),sk);[cyl((x+.02,yy-.27,1.05+bo),(x+.02+s_*.13,yy-.30,1.10+bo-.03*(s_>0)),.030,sk,None,.012) for s_ in(-1,1)]
    crowd(u,16,-1.5,1.5,4,18,.6,12);cam(key(u,[(0,(.03,-1.32,.98)),(4.2,(.10,-1.22,.96))]),key(u,[(0,(0,.1,.86)),(2.4,(0,.1,.86)),(4.2,(.12,.1,.88))]),36,(0,.02,.86),1.8,shake=.010+.014*push*6,t=u)
@shot('lost',s_road('sun'))
def f(u):
    if u<2.6:
        t=ss(.2,.9,u)-2*ss(1.2,1.9,u);p=stepper('dara',0,0);z=p['pelvis'][2]+.47;p.update(handL=(.17,.03,z-.15),elbL=(-.3,1,-.6),handR=(.18,-.26,z-.20+.03*wob(u,3)));ml=1 if (.35<u<.95 or 1.3<u<2.1) else 0
        doll('dara',(0,.2,0),rad(-90)+.30*t,**p,palmL=(-1,-.2,0),gripL=.4,twist=.12*t,head_=(0,-.14,.50*t),gaze=(.55*t,.25),sad=1,open_=1.34,brow=.5,mouth=.12+.62*ml*abs(math.sin(u*6)),wet=1.0,blink=bl(u,1.1))
        for i in range(9):
            q=random.Random(i+3);x=q.choice((-1,1))*q.uniform(.50,1.25);yy=3.0-((u+q.uniform(0,3))*1.15)%4.4
            if abs(yy-.2)>.35 or abs(x)>.62:walker(i,u*5.5+i,x,yy)
        crowd(u,20,-1.5,1.5,3.6,20,.6,14);cam(key(u,[(0,(.08,-1.75,1.20)),(2.6,(.03,-1.38,1.22))]),(0,.2,1.26),39,(0,.0,1.32),2.0,shake=.016,t=u)
    else:   # what he sees
        v=u-2.6;y=7.4+.9*v;p=stepper('papa',v*3,.4);z=p['pelvis'][2]+.72;p.update(handR=(.20,-.14,z+.86),elbR=(.1,-1,.4),handL=(.35,.30,z+.05));doll('papa',(-.12,y,0),rad(-90),**p,gripR=0,palmR=(1,0,0),sad=1,open_=1.25,mouth=.7*abs(math.sin(v*7)),head_=(0,-.06,0))
        q=random.Random(2)
        for i in range(22):
            x=q.uniform(-1.4,1.4);yy=1.6+((q.uniform(0,12))-v*.55)%12;cl_=ss(1.0,2.4,v)
            if abs(x+.10)<.42*(1-cl_) and yy<y+.5:x+=math.copysign(.45,x)
            walker(i,v*4+i,x,yy)
        crowd(u,22,-1.5,1.5,13,30,.5,15);cam((.10,-.3,1.34+.012*math.sin(v*5)),key(v,[(0,(-.05,6,1.62)),(2.8,(-.05,6,1.55))]),24,(-.1,y,1.9) if v<1.6 else mix((-.1,y,1.9),(0,3.5,1.6),ss(1.6,2.4,v)),1.6,shake=.012,t=u)
@shot('alone',s_road('night'))
def f(u):
    p=dict(pelvis=(0,0,.13),footR=(.36,-.10,.07),footL=(.36,.10,.07),knR=(.5,-.12,1),knL=(.5,.12,1),handR=(.27,-.09,.42),handL=(.27,.09,.46));br=math.sin(u*2.4)
    doll('dara',(.0,.6,0),rad(-80),lean=.20,breath=br,**p,palmR=(-1,.3,0),palmL=(-1,-.3,0),gripR=.75,gripL=.75,head_=(0,.12-.26*ss(1.8,2.6,u),.10+.25*ss(1.8,2.8,u)),gaze=(0,-.35+.7*ss(1.8,2.6,u)),sad=1,open_=.92,wet=1.05+.9*cl((u-1.6)/2.6),blink=bl(u,1.0,3.3),smile=-.3)
    a=Vector((.30,.38,.62));b=Vector((-.20,.36,.36));flute(None,a+Vector((-.10,0,0)),b+Vector((-.04,0,0)),.020);bundle(None,(.55,.75,.16),.17,(.30,.34,.36));cam(key(u,[(0,(.55,-3.1,1.0)),(4.2,(.36,-2.5,.92))]),(0,.7,.74),40,(0,.5,.8),2.6);dust(u,(0,.6,1.0),(1.6,1.2,1),26,(.50,.66,1),.8)
# ---------- the camp
def s_camp():camp();EX(.55);lamp('AREA',(-2.5,-4.5,4),420,(1,.88,.72),4,(0,2,1));world((.20,.17,.13),(.55,.46,.34),(.40,.40,.38),.62);lamp('SUN',(5,14,13),2.3,(1,.84,.62),.05,(0,4,0))
@shot('camp',s_camp)
def f(u):
    for i in range(13):x=-9.2+(i*1.42+u*.52)%18.4;carrier(i,u*2.9+i*1.7,x,4.6+.25*math.sin(i*2.2),0)
    for i in range(11):x=9.0-(i*1.7+u*.46)%18.6;carrier(i+20,u*2.7+i*2.1,x,7.0,pi,.55 if 0 else 0,False)
    x=-.55+u*.20;p=stepper('dara2',u*2.6,.62,);zz=p['pelvis'][2]+.54;p.update(handR=(.20,-.06,zz-.02),elbR=(.3,-1,-.7),lean=.20,handL=(.12,.24,zz-.45));R_=doll('dara2',(x,2.0,0),rad(-14),**p,head_=(0,.10,-.25-.25*ss(2.4,3.2,u)),sad=.9,open_=.86,smile=-.25,gaze=(-.3*ss(2.4,3.2,u),-.1),blink=bl(u,1.5,4.4),scale=.93)
    pl=wood('pol',(.12,.08,.05),(.26,.18,.11));bk=plain('bsk',(.34,.24,.12),r=.9,nb=.4,ns=40);o=cyl((-.70,-.17,zz+.03),(.72,-.17,zz-.03),.020,pl);o.parent=R_
    for a in(-.66,.68):
        sw=.03*math.sin(u*5.2+a)
        for b in(-.12,.12):o=cyl((a,-.17,zz),(a+b+sw,-.17,zz-.50),.007,pl);o.parent=R_
        o=cyl((a+sw,-.17,zz-.70),(a+sw,-.17,zz-.50),.11,bk,None,.19);o.parent=R_;o=ball((a+sw,-.17,zz-.49),(.17,.17,.08),dirt('erb',1.3));o.parent=R_
    p=stepper('soldier',0,0);z=p['pelvis'][2]+.72;p.update(handR=(.18,-.24,z-.36),handL=(.30,.10,z-.24));R2=doll('soldier',(1.75,3.5,0),rad(-150),mad=.8,open_=.7,**p,head_=(0,0,.2*wob(u,.6)));o=cyl((-.05,-.30,z-.52),(.55,.26,z-.06),.022,plain('gun',(.03,.028,.026),r=.45));o.parent=R2
    cam(key(u,[(0,(.65,-3.6,2.5)),(5.6,(.35,-2.35,1.25))]),key(u,[(0,(.15,4,1.0)),(5.6,(.12,2.2,1.12))]),43,(0,2.0,1.3),3.2,shake=.006,t=u);dust(u,(0,1,1.4),(2.2,2,1.3),60,(1,.84,.62),.8,.010)
def flames(u,c,s_=1,sd=0):
    q=random.Random(sd)
    if 'flame' not in D.materials:
        m=D.materials.new('flame');m.use_nodes=True;t=m.node_tree;t.nodes.clear();at=N(t,'Attribute');at.attribute_name='h';r=ramp(t,at.outputs['Fac'],[(0,(1,.50,.10)),(.35,(1,.30,.035)),(.8,(.75,.09,.008))]);r2=ramp(t,at.outputs['Fac'],[(0,(1,1,1)),(.5,(.55,)*3),(1,(.16,)*3)]);mu=N(t,'Math',operation='MULTIPLY');mu.inputs[1].default_value=1.7;t.links.new(r2.outputs[0],mu.inputs[0]);e=N(t,'Emission');t.links.new(r.outputs[0],e.inputs[0]);t.links.new(mu.outputs[0],e.inputs[1]);lw=N(t,'LayerWeight',Blend=.32);tr=N(t,'BsdfTransparent');mx=N(t,'MixShader');t.links.new(lw.outputs['Facing'],mx.inputs[0]);t.links.new(e.outputs[0],mx.inputs[1]);t.links.new(tr.outputs[0],mx.inputs[2]);o=N(t,'OutputMaterial');t.links.new(mx.outputs[0],o.inputs[0]);C.transparent_max_bounces=16
    G=([],[]);H=[]
    for i in range(26):
        a=q.uniform(0,6.28);r=q.uniform(.02,.24)*s_;v=q.uniform(1.0,1.9);k=(u*v+q.random())%1;ht=q.uniform(.45,.95)*s_*(1-.55*r/(.24*s_))*(.55+.45*math.sin(pi*k));w=q.uniform(.045,.085)*s_;x,y=c[0]+math.cos(a)*r,c[1]+math.sin(a)*r;b=.05*s_;n0=len(G[0]);wv=lambda z:.05*s_*math.sin(u*9+i*2-z*6)*z
        z0=k*.18*s_;tb(G,[(x,y,c[2]+z0),(x*.9+c[0]*.1+wv(.3),y,c[2]+z0+ht*.30),(x*.7+c[0]*.3+wv(.65),y,c[2]+z0+ht*.65),(x*.5+c[0]*.5+wv(1),y,c[2]+z0+ht)],[w*.7,w*1.15,w*.65,w*.08],6,9);H.extend(cl((p[2]-c[2])/(.95*s_)) for p in G[0][n0:])
    o=DL._mesh(G,D.materials['flame'],None);at=o.data.attributes.new('h','FLOAT','POINT');at.data.foreach_set('value',H);o.visible_shadow=False
    for i in range(16):k=(u*.45*q.uniform(.7,1.3)+q.random())%1;ball((c[0]+q.uniform(-.3,.3)*s_+.2*math.sin(u*2+i)*k,c[1]+q.uniform(-.3,.3)*s_,c[2]+.4*s_+2.2*k*s_),(.009*(1-k),)*3,glow('emb',(1,.30,.04),12))
def s_dark():camp2();EX(.35);world((.006,.006,.012),(.035,.030,.050),(.010,.012,.028),1)
def camp2():
    sky((.16,.075,.060),(.020,.026,.060),60,-3,34,120,1.0);bx(-60,-14,-.5,60,62,0,dirt('erc',1.3),0);th=wood('tha',(.16,.12,.06),(.34,.27,.15),True,.95);pl=wood('pol',(.12,.08,.05),(.26,.18,.11));[palm(x,y,h,1.1,seed=i) for i,(x,y,h) in enumerate(((-6,17,6.5),(6,20,7)))]
    for x,y in((-3.4,9.5),(3.6,10.5)):
        for s in(-1,1):o=bx(-2.2,-.06,-1.3,2.2,.06,1.3,th,.04);o.location=(x,y+s*.9,2.7);o.rotation_euler=(s*-.85,0,0)
        [cyl((x+a,y+b,0),(x+a,y+b,2.4),.06,pl) for a in(-1.9,1.9) for b in(-1.2,1.2)]
    lg=wood('log',(.05,.03,.02),(.12,.07,.04),False);[cyl((.05+math.cos(a)*.42,1.5+math.sin(a)*.42,.05),(.05-math.cos(a)*.10,1.5-math.sin(a)*.10,.16),.055,lg) for a in(.3,1.4,2.6,3.7,4.9)]
@shot('fire',s_dark)
def f(u):
    F0=(.05,1.5,.10);fk=1+.18*wob(u,8);bo=ss(1.75,2.0,u);lamp('POINT',(.05,1.45,.75),150*fk*(1+.8*bo*math.exp(-(u-1.9)*1.2) if u>1.75 else 1),(1,.42,.12),.22);lamp('AREA',(-3,6,6),90,(.40,.52,1),4,(0,2,1))
    if u<3.0:
        flames(u,F0,1+.35*bo);p=stepper('soldier',0,0);z=p['pelvis'][2]+.72;th_=ss(1.0,1.45,u);hd=mix((.34,-.16,z+.02),(.52,-.05,z-.02),th_);S0,sy=(-.86,1.62,0),rad(-12);p.update(handR=hd,elbR=(-.1,-1,-.5),handL=(.02,.30,z-.50),lean=.08*th_);doll('soldier',S0,sy,**p,mad=.8,open_=.72,gripR=.75 if u<1.35 else .1,head_=(0,.16,-.05),gaze=(0,-.3))
        M=Matrix.Rotation(sy,3,'Z');h=Vector(S0)+M@Vector(hd)+Vector((.05,0,-.02));k=cl((u-1.38)/.40);c=h.lerp(Vector(F0)+Vector((0,0,.30)),k)+Vector((0,0,.10*math.sin(pi*k)));a=.4+2.8*k
        if u<2.9:d=Vector((math.cos(a),.25,math.sin(a))).normalized()*.25;flute(None,c-d,c+d,.021)
        for i in range(5):x=.60+i*.50;kd=('dara2','girl','camp','camp','girl')[i];doll(kd,(x,2.35+.16*i,0),rad(-160 if i else -165),**stepper(kd,0,0),sad=1,open_=1.0 if i else 1.2,smile=-.4,gaze=(0,-.2),head_=(0,.08,0),blink=bl(u,1.1+i*.3),vox=.0155 if i<2 else .02,scale=.93 if kd=='dara2' else 1)
        cam(key(u,[(0,(.18,-3.0,1.42)),(3,(.20,-2.65,1.32))]),(.0,1.7,1.10),50,(.3,1.7,1.0),2.8,shake=.005,t=u)
    else:
        v=u-3.0;p=stepper('dara2',0,0);lamp('AREA',(-.35,-1.0,.55),26*fk,(1,.40,.12),.5,(0,.5,1.3))
        doll('dara2',(0,.6,0),rad(-90),**p,sad=1,open_=1.12-.10*ss(2.4,3.2,v),gaze=(-.15,-.45),head_=(0,.10,-.06),smile=-.35,mouth=.05,wet=1.02+.97*cl((v-.7)/2.3),blink=bl(v,.45,2.9),breath=math.sin(v*3),scale=.93)
        flames(u,(-.62,-.72,.28),.62,3)
        for i,x in enumerate((-.75,.72,1.35)):doll(('camp','girl','camp')[i],(x,1.35+.2*i,0),rad(-90),**stepper(('camp','girl','camp')[i],0,0),sad=1,open_=.8,smile=-.3,gaze=(0,-.3),vox=.022)
        for i in range(5):note_((-.55,-.55,.85),v-.5-i*.42,i+60,2.3,way=(.10,.05,.10),r=.012)
        cam(key(v,[(0,(-.10,-1.35,1.28)),(3.6,(-.06,-.98,1.33))]),(0,.6,1.42),33,(0,.42,1.42),1.8)
def moon(k=1):lamp('AREA',(1.9,5.6,4.2),900*k,(.42,.60,1),.7,(-.1,.6,.5));lamp('AREA',(-1.4,-2.6,2.4),78*k,(.45,.58,1),2,(0,.9,.8));lamp('AREA',(-2.8,4.8,2.6),150*k,(.42,.58,1),.6,(-.5,1,.5))
def s_hut():hut();EX(.95);world((.002,.004,.010),(.030,.055,.13),(.008,.014,.040),1.0);sky((.05,.085,.19),(.012,.022,.065),30,-4,20,60,1.0);ball((2.6,28,8.4),(1.0,.1,1.0),glow('moon',(.80,.88,1),3.2))
HP,HY=(-.36,.25,.485),rad(-68)
@shot('stick',s_hut)
def f(u):
    moon();[sleeper(i,x) for i,x in enumerate((-2.6,-1.85,-1.1,.55,1.25,2.0,2.7))];gr=ss(1.2,1.9,u);li=ss(2.1,3.1,u);st=Vector((.10,-.10,.50))
    if u<2.0:
        d=seat('dara2');h=loc2(HP,HY,st+Vector((-.02,0,.03)));doll('dara2',HP,HY,**{**d,'handL':mix((.28,.14,.30),h,gr),'handR':(.28,-.12,.30)},lean=.14+.10*gr,gripL=.35+.4*gr,palmL=(0,0,-1),head_=(0,.14+.10*gr,.10+.30*gr),gaze=(.3*gr,-.5),sad=.9,open_=.95,smile=-.2,blink=bl(u,.7),wet=.5);G=([],[]);tb(G,[st+Vector((-.24,.02,0)),st+Vector((0,-.01,.012)),st+Vector((.26,.0,0))],[.012,.015,.011],6,8);DL._mesh(G,wood('stk',(.10,.055,.03),(.24,.14,.08)),None)
    else:play('dara2',HP,HY,u,li,True,.50,head_=(0,.12*li+.05*(1-li),.05),sad=.7,open_=.95,blink=max(bl(u,2.9),1*ss(3.5,3.9,u)),wet=.5)
    dust(u,(0,.7,1.3),(1.4,1,1),40,(.50,.68,1),1.0);cam(key(u,[(0,(.55,-2.35,1.55)),(5.2,(.28,-1.85,1.36))]),(-.20,.5,1.0),42,(-.35,.2,1.1),2.4)
GP,GY=(.40,.30,.485),rad(-118)
@shot('girl',s_hut)
def f(u):
    moon();[sleeper(i,x) for i,x in enumerate((-2.6,-1.85,-1.1,1.25,2.0,2.7))];tk=lambda a,b:(.14+.14*abs(math.sin(u*8.5))) if a<u<b else 0;pl=1-ss(2.2,2.6,u)+ss(7.0,7.6,u);lk=ss(2.2,2.6,u)*(1-ss(6.9,7.4,u))
    e,m=play('dara2',HP,HY,u,pl,True,.50,head_=(0,.12*pl,.05+.55*lk),gaze=(.65*lk,.0),sad=.55*(1-ss(6.2,6.9,u))+.1,open_=1.0,smile=.55*ss(6.2,6.9,u),mouth=tk(2.7,3.5) or tk(6.5,7.0),blink=max(bl(u,1.4,3.9,5.7),1*ss(7.5,7.9,u)),wet=.3)
    lk2=ss(7.8,8.6,u);d=seat('girl');sp=(-.10+.10*wob(u,.7),.1,1.35)
    doll('girl',GP,GY,**{**d,'handR':(.24,-.10,.24),'handL':(.24,.10,.24)},lean=.12,head_=(.10+.05*wob(u,.6),-.02-.16*lk2,-.40+.25*lk2),gaze=(-.55+.3*lk2,.05+.5*lk2),open_=1.08+.20*lk2,brow=.4,sad=.35*(1-lk2),smile=.5*lk2,mouth=tk(.6,1.8) or tk(4.5,5.7) or .16*lk2,blink=bl(u,2.2,4.1,6.4))
    k=ss(7.4,9.0,u)
    for i in range(12):
        note_(e,u-7.2-i*.21,i+80,2.6,way=(.05,-.02,.05),r=.017)
    if k:gold_light((.05,-.05,1.15),5*k)
    dust(u,(0,.6,1.3),(1.4,1,1),36,(.50,.68,1),1.0);cam(key(u,[(0,(.10,-2.45,1.36)),(9.6,(.03,-2.05,1.30))]),(.02,.4,1.0),47,(0,.25,1.1),2.4)
@shot('years',s_hut)
def f(u):
    n=min(2,int(u/3.8));v=u-n*3.8;moon((1,.62,1.15)[n]);xs=[(-2.6,-1.9,-1.2,.62,1.3,2.0,2.7),(-1.9,-1.2,.62,2.0),(.62,)][n]
    for i,x in enumerate(xs):sleeper({.62:1}.get(x,i*3 if i*3%7!=1 else 2),x)
    sc=(.93,1.0,1.08)[n];ov=dict(w=(.74,.70,.68)[n],sh=.160+.008*n);e,m=play('dara2',(-.28,.25,.485),rad(-82),u,1,True,.50,head_=(.03*wob(u,.6),.12,.06*wob(u,.5)),blink=1,sad=.35,over=ov,scale=sc)
    cy=plain('strw',(.36,.29,.16),r=.95)
    for i in range((0,3,6)[n]):x=(2.7,1.3,-2.6,-1.9,-1.2,2.0)[i];bx(x-.30,.55,.49,x+.30,2.3,.505,brick('matp',(.36,.28,.16),(.28,.21,.12),(.14,.09,.05),.11,.028,.9,0,.003),.004)
    if n==1:
        q=random.Random(1);rm=glow('rain',(.45,.60,.95),.9)
        for i in range(90):x=q.uniform(.8,2.1);y=q.uniform(3.0,5.0);z=2.6-((u*7+q.uniform(0,3))%3.0);cyl((x,y,z),(x+.01,y,z+.20),.0028,rm)
    for i in range(4):note_(e,(v*1.0+i*.9)%3.6,i+90+n*7,2.8,r=.011+.002*n,way=(0,-.03,.04))
    gold_light((-.2,-.1,1.1),1.6);dust(u,(0,.6,1.3),(1.4,1,1),30,(.50,.68,1),.9);z=v/3.8;cam((.22,L(-3.5,-3.1,z),2.55),(.05,.85,.86),50,(-.2,.3,1.1),3.2)
# ---------- 1979
def s_free():camp();EX(.45);world((.14,.11,.09),(.70,.52,.38),(.34,.40,.48),.62);lamp('SUN',(-8,22,9),2.8,(1,.70,.42),.04,(0,4,0));lamp('AREA',(2.5,-6,4),420,(.90,.90,1),5,(0,1,1));bk=plain('bsk',(.34,.24,.12),r=.9,nb=.4,ns=40);[setattr(cyl((x,y,.0),(x+.02,y,.22),.12,bk,None,.20),'rotation_euler',(1.45,0,q)) if 0 else cyl((x,y,.12),(x+.22,y+.05,.13),.12,bk,None,.19) for x,y,q in((-1.3,3.2,0),(1.4,4.6,1),(.9,2.6,2),(-2.4,5.4,1),(2.5,6.2,0))];pl=wood('pol',(.12,.08,.05),(.26,.18,.11));cyl((-1.6,3.6,.03),(-.3,3.9,.03),.02,pl);cyl((1.0,5.2,.03),(2.2,4.8,.03),.02,pl)
def two(u,y,yaw,sp=.0,**f):
    ph=u*sp*5.4;D=stepper('dara2',ph,.8 if sp else 0);g=stepper('girl',ph*1.2+1,.8 if sp else 0);c_=math.cos(yaw+pi/2);dl=(-.37*c_,y,0);gl_=(.34*c_,y,0);h=Vector((0,y+.02*math.sin(yaw),.80));D['handL']=loc2(dl,yaw,h+Vector((-.03*c_,-.10*c_,.02)))/1.06;g['handR']=loc2(gl_,yaw,h+Vector((.03*c_,-.10*c_,-.02)))/1.12;fd,fg=f.get('d',{}),f.get('g',{})
    doll('dara2',dl,yaw,**{**D,'gripL':.6,'palmL':(.1,1,0),'scale':1.06,**fd});doll('girl',gl_,yaw,**{**g,'gripR':.6,'palmR':(.1,-1,0),'scale':1.12,**fg})
@shot('free',s_free)
def f(u):
    lk=.6*ss(1.0,1.8,u)-1.1*ss(2.2,3.0,u)+.5*ss(3.6,4.2,u);two(u,1.0,rad(-90),0,d=dict(head_=(0,-.06,.5*lk),gaze=(.4*lk,.1),open_=1.2,sad=.6,mouth=.10,blink=bl(u,.7,3.3)),g=dict(head_=(0,-.12,-.45*ss(1.4,2.2,u)*(1-ss(3.4,4.0,u))+.1),gaze=(-.4*ss(1.4,2.2,u),.25),open_=1.15,sad=.6,blink=bl(u,1.9)))
    dust(u,(0,1,1.4),(2.2,2,1.3),60,(1,.80,.55),.9,.009);cam(key(u,[(0,(.10,-1.6,1.32)),(5,(.0,-3.6,1.75))]),key(u,[(0,(0,1.0,1.28)),(5,(0,3,1.25))]),43,(0,1,1.4),3)
@shot('home',s_road('dawn'))
def f(u):
    y=.6+.42*u;two(u,y,rad(90),.42);cam(key(u,[(0,(1.0,-3.6,1.9)),(5.4,(.7,-3.4,2.9))]),key(u,[(0,(0,3,1.2)),(5.4,(0,8,1.6))]),46,(0,y,1.1),4);dust(u,(0,1,1.6),(2.4,2.4,1.5),50,(1,.78,.52),1.0,.010)
def s_ruin():room('ruin');outside((.90,.86,.76),(.56,.62,.64),1.3);EX(.72);world((.03,.03,.03),(.09,.09,.09),(.09,.10,.11),1);bx(-9.1,-3,-2,-9,6,6,glow('dbg',(.80,.76,.66),1.6),0)
def grey(k=1,c=(.96,.92,.84)):lamp('AREA',(2.6,7.0,5.4),1050*k,c,.8,(-.2,1.1,.3));lamp('AREA',(.7,3.0,1.45),40*k,(.92,.92,.90),1.3,(.2,0,.8));lamp('AREA',(-6.2,1.1,2.2),260*k,(.95,.90,.82),1.2,(-1.6,1.1,.6));lamp('AREA',(-1.2,-3.4,2.8),150*k,(.88,.88,.94),3,(0,1.2,.8))
@shot('ruin',s_ruin)
def f(u):
    grey();k=ss(.2,3.2,u);x=L(-3.7,-1.35,k);p=stepper('dara2',u*4.2,.8*(1-ss(2.9,3.3,u)));lk=ss(3.2,4.0,u)
    doll('dara2',(x,1.15,0),rad(L(0,-22,lk)),**p,scale=1.06,sad=.85,open_=1.12,gaze=(-.2,.1-.3*lk),head_=(0,-.03+.10*lk,.20*wob(u,.6)-.10*lk),mouth=.08,blink=bl(u,2.0,4.4),wet=.6+.5*lk)
    if u>1.5:p=stepper('girl',0,0);doll('girl',(L(-4.4,-3.25,ss(1.5,2.8,u)),1.25,0),rad(-8),**p,scale=1.12,sad=.7,open_=1.05,gaze=(.0,.0))
    dust(u,(-.6,1.1,1.2),(2,1,1.1),90,(1,.94,.82),1.1);cam(key(u,[(0,(1.7,-2.7,1.45)),(5.4,(1.15,-2.35,1.30))]),key(u,[(0,(-1.0,1.4,1.1)),(5.4,(-.80,1.4,1.0))]),46,(-1.3,1.15,1.2),3)
@shot('wait',s_ruin)
def f(u):   # days and nights pass in the window
    c=u/2.4;d=.5+.5*math.cos(2*pi*c) if u<7.0 else .5+.5*math.cos(2*pi*7.0/2.4);d=sm(d);sx=L(3.6,-2.2,(c+.5)%1);lamp('AREA',(sx,7.0,5.0),1000*d,(1,L(.62,.90,d),L(.34,.80,d)),.7,(.3,1.0,.3));lamp('AREA',(1.6,6.8,5.0),200*(1-d),(.40,.58,1),.6,(.2,1.0,.3));lamp('AREA',(-1.2,-3.4,2.8),40*d+10,(.70,.80,1),3,(0,1.2,.8))
    tint(mix((.020,.040,.115),(1,1,1),d));D.materials['dbg'].node_tree.nodes['Emission'].inputs[1].default_value=L(.05,1.6,d)
    s=seat('dara2');sl=ss(3.0,5.5,u);doll('dara2',(.35,1.85,0),rad(78),**{**s,'handR':(.26,-.12,.26),'handL':(.26,.12,.26)},lean=.10+.12*sl,scale=1.06,head_=(0,-.10+.30*sl,0),sad=1,open_=.9)
    g=ss(5.4,6.8,u)
    if u>5.3:q=seat('girl');doll('girl',(.98,1.80,0),rad(L(150,96,g)),**{**q,'handR':(.24,-.10,.24),'handL':(.24,.12,.24)},side=.0+.10*g,lean=.08,scale=1.12,head_=(-.42*g,.05,0),blink=.8*g)
    dust(u,(.3,1.4,1.2),(1.4,1,1),60,(1,.94,.82),.3+.9*d);cam(key(u,[(0,(-.55,-2.35,1.45)),(8,(-.10,-1.55,1.30))]),(.62,2.2,1.02),43,(.4,1.9,1.0),3)
@shot('mat',s_ruin)
def f(u):
    grey(.9,(1,.80,.56));h=ss(.9,1.7,u);tk=ss(1.9,2.5,u);pl=ss(2.7,3.5,u);D0,dy=(-.30,1.25,.02),rad(-58);G0,gy=(.62,1.30,.02),rad(-142);st=Vector((.16,1.02,.62));ho=ss(.4,1.1,u)
    if tk<.95:
        s=seat('dara2');q=loc2(D0,dy,st+Vector((-.13,.0,0)));doll('dara2',D0,dy,**{**s,'handL':mix((.30,.10,.05),tuple(q/1.06),h),'handR':(.30,-.12,.24)},scale=1.06,lean=.16,palmL=(.3,-.6,-.6),gripL=.25+.5*tk,head_=(0,.20-.18*ss(.6,1.2,u),.10+.34*ss(.6,1.2,u)),gaze=(.4*ss(.6,1.2,u),-.4+.4*ss(.6,1.2,u)),sad=1,open_=.98,wet=1.05+.8*cl(u/2.6),smile=-.3,blink=bl(u,.5,1.6))
    else:play('dara2',D0,dy,u,pl,True,.50,scale=1.06,head_=(0,.12*pl+.05,.05),sad=.75,blink=max(bl(u,2.7),1*ss(3.3,3.7,u)),wet=1.9 if u<3.3 else 1.0,smile=.18*ss(3.6,4.4,u))
    s=seat('girl');q=loc2(G0,gy,st+Vector((.14,0,0)));back=ss(2.5,3.1,u);doll('girl',G0,gy,**{**s,'handR':mix(mix((.24,-.10,.22),tuple(q/1.12),ho),(.24,-.10,.22),back),'handL':(.24,.10,.22)},scale=1.12,lean=.12,palmR=(0,0,1),gripR=.6*(1-back),head_=(.08,.02,-.10),gaze=(-.25,.05),sad=.45,open_=1.02,smile=.30,blink=bl(u,1.2,3.4),wet=.5)
    if tk<.95:G=([],[]);tb(G,[st+Vector((-.24,.02,0)),st+Vector((0,-.01,.012)),st+Vector((.24,0,0))],[.012,.015,.011],6,8);o=DL._mesh(G,wood('stk',(.10,.055,.03),(.24,.14,.08)),None,(0,0,-.30*(1-ho)))
    dust(u,(.1,1.1,1.0),(1.2,.8,.9),60,(1,.88,.66),1.2);cam(key(u,[(0,(.10,-1.55,1.12)),(5,(.0,-1.20,1.04))]),(.10,1.2,.80),42,(0,1.1,.9),2.4)
# ---------- today
def s_now():room('now');outside((1.0,.84,.56),(.34,.64,.92),1.15);EX(.55);world((.05,.04,.03),(.13,.10,.08),(.10,.11,.12),1)
OP,OY=(.50,1.38,.02),rad(-138);KP,KY=(-.50,1.10,.02),rad(-30)
@shot('today',s_now)
def f(u):
    day();s=seat('old');cv=math.sin(u*5.5)*ss(0,.1,u)*(1-ss(2.6,2.8,u));lo=ss(2.7,3.3,u);c=Vector((.36,.0,.50));a=c+Vector((-.02,-.27,.08+.10*lo));b=c+Vector((.05,.27,-.05+.02*lo));hr=c+Vector((-.06+.02*lo,-.10+.055*cv*(1-lo),.05+.06*lo))
    R_=doll('old',OP,OY,**{**s,'handR':hr+Vector((-.02,0,.04)),'handL':b+Vector((-.09,-.10,.04))},palmR=(.3,.4,-.8),palmL=(.4,-.8,0),gripR=.75,gripL=.75,lean=.20,head_=(0,.24-.18*ss(3.4,4.1,u),.04+.30*ss(3.6,4.2,u)),gaze=(.35*ss(3.6,4.2,u),-.45+.4*ss(3.5,4.1,u)),open_=.80,smile=.15+.6*ss(3.9,4.6,u),blink=bl(u,1.5,3.5),brow=.15)
    flute(R_,a,b,.022)
    if u<2.8:o=cyl(hr+Vector((.02,-.02,-.02)),hr+Vector((.09,.06,-.055)),.010,plain('kni',(.60,.62,.64),r=.2,metal=1),None,.003);o.parent=R_
    q=random.Random(3)
    for i in range(10):
        t=(u*1.6+i*.31)%1.6
        if u<2.9:p=Vector((.36+.10*t*q.uniform(-1,1),.05+.12*t*q.uniform(-1,1),.46-.9*t*t));o=bx(-.012,-.004,-.002,.012,.004,.002,plain('shv',(.66,.46,.22),r=.7),0,None);o.parent=R_;o.location=p;o.rotation_euler=(t*9,t*7,i)
    k=ss(3.2,4.6,u);kp=stepper('kid',u*6,.6*(1-ss(4.4,4.7,u)));doll('kid',(L(-2.1,-.98,k),1.55,0),rad(-12),**kp,smile=.9,mouth=.35,open_=1.15,brow=.4,head_=(0,.02,-.05)) if u>3.1 else None
    dust(u,(.2,1.2,1.1),(1.5,1,1),60);cam(key(u,[(0,(.30,-.75,.98)),(2.6,(.26,-1.05,1.02)),(5.4,(-.15,-2.75,1.30))]),key(u,[(0,(.36,1.1,.62)),(2.6,(.36,1.2,.76)),(5.4,(-.22,1.3,.92))]),42,(.35,1.1,.8),2.2)
@shot('kid',s_now)
def f(u):
    day();amt=1-ss(3.05,3.6,u);up=ss(3.6,4.0,u);e,m=play('kid',KP,KY,u,amt,head_=(0,.12*amt+.12*ss(3.1,3.5,u)*(1-up),.06+.20*up),blink=1*amt if u<2.5 else bl(u,4.7),sad=.3+.5*ss(2.7,3.2,u),smile=-.35*ss(2.9,3.3,u),gaze=(-.10+.10*up,-.5*ss(3.0,3.3,u)*(1-up)+.35*up),mouth=.16*(1 if 3.9<u<5.2 and math.sin(u*17)>0 else 0),open_=1.08)
    for i,t0 in enumerate((-.7,-.2,.3,.8,1.3,1.8)):note_(e,u-t0,i+120,2.6,way=(.10,-.10,.02),r=.022)
    a=u-2.35
    if a>0:
        x=Vector((-.18,.72,.40))
        if a<.38:p=Vector((x.x+.10*a,x.y,max(.045,.42-2.6*a*a)))
        elif a<.70:c=(a-.38)/.32;p=Vector((x.x+.04+.10*(a-.38),x.y-.02*c,.045+.40*c*(1-c)))
        elif a<.92:c=(a-.70)/.22;p=Vector((x.x+.072+.10*(a-.70),x.y-.02,.045+.14*c*(1-c)))
        else:p=Vector((x.x+.094+.12*(1-math.exp(-(a-.92)*2)),x.y-.03,.045))
        ball(p,(.030,)*3,GREY if a>.10 else GOLD2)
    st=ss(4.3,5.0,u);doll('old',OP,OY,**{**seat('old'),'handR':(.30,-.12,.34),'handL':(.30,.14,.34)},lean=.10,head_=(0,.06,.10),gaze=(.25,-.1),smile=.35*(1-st)+.05,open_=.82+.25*st,sad=.45*st,blink=bl(u,1.7,4.2),brow=.2+.3*st,wet=.7*st)
    dust(u,(.1,1.2,1.0),(1.4,.9,1.0),46);cam(key(u,[(0,(.55,-1.75,1.02)),(5.6,(.34,-1.42,.98))]),key(u,[(0,(-.08,1.1,.80)),(3.6,(-.05,1.1,.82)),(5.6,(.06,1.15,.88))]),45,(-.38,.95,.8) if u<4 else mix((-.38,.95,.8),(.35,1.15,1.1),ss(4.1,4.7,u)),2.4)
@shot('teach',s_now)
def f(u):
    day();hw=Vector((-.43,1.06,1.07));r_=ss(1.4,2.2,u);sw=.05*math.sin(u*8)*ss(2.2,2.4,u)*(1-ss(3.8,4.2,u));h=loc2(OP,OY,hw+Vector((.02+sw,-.02,.14)))
    doll('old',OP,OY,**{**seat('old'),'handR':mix((.30,-.12,.34),h,r_),'handL':(.30,.14,.34)},palmR=(-.2,.2,-1),gripR=.10,elbR=(-.1,-1,.1),lean=.10+.17*r_,head_=(0,.06+.06*r_,.06),gaze=(.2,-.15),smile=.20+.60*ss(.8,2.0,u),mouth=.13+.12*abs(math.sin(u*7.5)) if 1.2<u<3.6 else 0,open_=.90,sad=.45*(1-ss(1,2.4,u)),wet=.8+1.15*cl((u-1.0)/3.6),blink=bl(u,.9,4.4),brow=.3)
    play('kid',KP,KY,u,0,head_=(sw*1.6,.05-.14*ss(2.2,3.0,u),.20+sw*.8),gaze=(-.05,.45),sad=.5*(1-ss(2.4,3.2,u)),smile=-.2+1.0*ss(2.4,3.3,u),mouth=.25*ss(3.0,3.6,u),blink=max(bl(u,1.2,4.6),.5*ss(2.2,2.35,u)*(1-ss(2.8,3.0,u))),open_=1.1)
    dust(u,(.1,1.2,1.1),(1.3,.9,1.0),50);cam(key(u,[(0,(-.30,-1.70,1.22)),(5.4,(-.10,-1.25,1.16))]),(-.02,1.2,.95),44,(.2,1.1,1.0),2.4)
def ghost(k,u,loc,yaw):   # his father, made of the same light as the music
    def mk():doll('papa',**{**seat('papa'),'handR':(.30,-.12,.34),'handL':(.30,.14,.34)},lean=.08,head_=(0,.06,-.22),gaze=(-.3,-.1),smile=.75,open_=.8,vox=.02)
    me=fuse('ghostp',mk)
    if 'gpts' not in _C:
        q=random.Random(4);dk={i for i,m in enumerate(me.materials) if m.name.startswith(('ew3','ir3','pu3','hl3'))};ln={i for i,m in enumerate(me.materials) if m.name.startswith(('ln3','li','hr'))};P=[];V=me.vertices
        A=[(p,p.area*(0 if p.material_index in dk else 7.0 if p.material_index in ln and not me.materials[p.material_index].name.startswith('hr') else 1.5 if p.material_index in ln else 1.6)) for p in me.polygons];T_=sum(a for _,a in A);acc=0;n=5200;nx=q.random()*T_/n
        for p,a in A:
            acc+=a
            while nx<acc:c=V[p.vertices[0]].co.lerp(V[p.vertices[len(p.vertices)//2]].co,q.random());P.append((tuple(c),q.random(),q.uniform(0,6.28),tuple(p.normal)));nx+=T_/n
        _C['gpts']=P
    G=([],[]);M=Matrix.Rotation(yaw,3,'Z')
    for (c,r,f,nn) in _C['gpts']:
        if r>k*1.02 or r<.62*sm((k-.6)/.4) or (M@Vector(nn)).dot((Vector(CAM.location)-Vector(loc)).normalized())<.12:continue
        a=sm((k-r*.8)/.2);p=Vector(loc)+M@Vector(c);p+=Vector((math.sin(f)*.5,math.cos(f)*.3,-.5+math.sin(f*3)*.4))*(1-a)+Vector((math.sin(u*1.3+f),0,math.cos(u*1.1+f*2)))*.004;s_=(.0050+.0030*math.sin(u*2.6+f*3))*(.6+.5*r);b=len(G[0]);G[0].extend(p+Vector(d)*s_ for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)));G[1].extend((b+x,b+y,b+z) for x,y,z in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)))
    if 'gm' not in _C:
        gm=me.copy();gm.use_fake_user=True
        for i,m in enumerate(me.materials):
            n=m.name;lum=1.15 if n.startswith('ew3') else .10 if n.startswith('ir3') else .01 if n.startswith('pu3') else 2.4 if n.startswith('hl3') else .035 if n.startswith(('hr','ln')) else .15 if n.startswith('li') else .40 if n.startswith('sk') else .16 if n.startswith('cl') and 'b' in n[2:] else .30 if n.startswith('btn') else .62
            g=D.materials.new('gm_%d'%i);g.use_nodes=True;t=g.node_tree;t.nodes.clear();lw=N(t,'LayerWeight',Blend=.30);mp=N(t,'MapRange');mp.inputs['To Min'].default_value=lum;mp.inputs['To Max'].default_value=lum*.55+.95 if lum<1 else lum;t.links.new(lw.outputs['Facing'],mp.inputs[0]);e=N(t,'Emission');e.inputs[0].default_value=(1,.47,.12,1) if lum<1 else (1,.70,.34,1);geo=N(t,'NewGeometry');dt=N(t,'VectorMath',operation='DOT_PRODUCT');dt.inputs[1].default_value=(-.35,-.75,.55);t.links.new(geo.outputs['Normal'],dt.inputs[0]);sh_=N(t,'MapRange');sh_.inputs['From Min'].default_value=-.8;sh_.inputs['To Min'].default_value=.45;sh_.inputs['To Max'].default_value=1.12;t.links.new(dt.outputs['Value'],sh_.inputs[0]);mu=N(t,'Math',operation='MULTIPLY');t.links.new(mp.outputs[0],mu.inputs[0]);t.links.new(sh_.outputs[0],mu.inputs[1]);t.links.new(mu.outputs[0],e.inputs[1]);tr=N(t,'BsdfTransparent');mx=N(t,'MixShader');mx.name='amt';t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);o=N(t,'OutputMaterial');t.links.new(mx.outputs[0],o.inputs[0]);gm.materials[i]=g
        _C['gm']=gm;C.transparent_max_bounces=24
    for m in D.materials:
        if m.name.startswith('gm_'):m.node_tree.nodes['amt'].inputs[0].default_value=sm((k-.45)/.5)
    if k>.45:o=link(D.objects.new('gm',_C['gm']));o.location=loc;o.rotation_euler=(0,0,yaw);o.visible_shadow=False
    if G[0]:DL._mesh(G,glow('ghostg',(1,.42,.05),2.3),None)
@shot('song',s_now)
def f(u):
    dm=1-.62*ss(.8,3.6,u);day(dm);tint(mix((.10,.12,.20),(1,1,1),(dm-.38)/.62));G_=ss(2.4,4.6,u)
    if u<6.6 or u>=9.4:
        e,m=play('old',OP,OY,u,1,head_=(.03*wob(u,.7),.10+.03*math.sin(u*2),.05*wob(u,.6)),blink=1,smile=.30,sad=.25,wet=1.0 if u<4 else 1.0+.97*cl((u-4)/2.6),brow=.25)
        rt=.17
        for i in range(int((min(u,10.6)+.5)/rt)+1):
            t0=i*rt-.5
            if t0<=min(u,10.55):note_(e,u-t0,i+150,3.6,way=(-.13+.10*((i%3)-1),-.05,.03),swirl=1+.4*(i%4==0)+.7*ss(2,5,u),r=.022)
        if u>10.6:   # the last note
            a=u-10.6;p=e+Vector((-.10*a,.25*a,.10+.75*a+.25*a*a));ball(p,(.050,)*3,GOLD);[ball(p-Vector((-.10,.25,.75))*.05*j,(.040-.005*j,)*3,GOLD2) for j in range(1,7)];gold_light(p,14)
        lk=.4*wob(u,.9);doll('kid',KP,KY,lean=.10,**{**seat('kid'),'handR':(.24,-.10,.22),'handL':(.24,.10,.22)},head_=(.05*wob(u,.9),-.16-.14*ss(10.6,11.2,u),.10+.2*lk),gaze=(-.10+.3*lk,.55),open_=1.24,smile=.85,mouth=.30,blink=bl(u,1.4,3.6,5.2,9.9),brow=.6)
        gold_light((.05,.95,1.2),12+12*ss(1,5,u));dust(u,(.1,1.2,1.2),(1.5,1,1.1),70,(1,.66,.28),2.4)
        if u<6.6:cam(key(u,[(0,(.05,-1.75,1.16)),(3.6,(.45,-3.25,1.26)),(6.6,(.47,-3.0,1.24))]),key(u,[(0,(.15,1.2,.90)),(3.6,(.52,1.4,.95)),(6.6,(.55,1.4,.97))]),47,(.2,1.2,1.0),2.6)
        else:cam(key(u,[(9.4,(.45,-3.2,1.35)),(12,(.45,-3.1,1.45))]),key(u,[(9.4,(.52,1.4,1.0)),(12,(.50,1.6,1.22))]),48,(.2,1.3,1.0),3)
        if G_>.01:   # his father, listening
            ghost(G_,u,(1.28,1.72,.02),rad(-138))
            gold_light((1.2,1.6,1.1),7*G_)
    else:   # she can hear it now
        v=u-6.6;p=stepper('gran',0,0);z=p['pelvis'][2]+.62;p.update(handR=(.20,-.03,z-.10),handL=(.20,.05,z-.16),elbR=(-.2,-1,-.6),elbL=(-.2,1,-.6));doll('gran',(-2.62,1.35,0),rad(-28),**p,palmR=(-1,.2,0),palmL=(-1,-.2,0),head_=(.10,.02,.12),gaze=(.35,.15),open_=1.05-.25*ss(1.4,2.2,v),sad=.55,smile=.35+.35*ss(1.0,2.0,v),mouth=.13*(1 if .9<v<1.9 and math.sin(v*15)>0 else 0),wet=1.0+.97*cl(v/2.6),blink=bl(v,.5))
        for i in range(9):note_((-1.7,.9,.75),v+1.4-i*.36,i+230,3.2,way=(-.16,.02,.05),r=.018)
        gold_light((-1.9,.5,1.5),9);bx(-9.1,-3,-2,-9,6,6,glow('dbn',(1,.80,.50),1.2),0);dust(v,(-2.4,1,1.5),(.8,.6,.8),40,(1,.66,.28),2.0);cam(key(v,[(0,(-1.35,-.95,1.62)),(2.8,(-1.50,-.65,1.64))]),(-2.58,1.3,1.62),34,(-2.5,1.1,1.65),2)
def s_sky():
    EX(.25);world((.004,.006,.014),(.030,.045,.095),(.008,.012,.034),1);sky((.20,.13,.14),(.010,.016,.050),70,-6,90,170,.8);bx(-60,-10,-.6,60,70,-.35,plain('grn',(.05,.07,.03),r=.95,nb=.5,ns=5,var=.5),0);bx(-60,16,-.42,60,40,-.30,plain('wat',(.05,.06,.06),r=.06,coat=1,nb=.03,ns=8),0);wl=wood('hw',(.10,.06,.035),(.22,.13,.08));rf=wood('hr',(.10,.045,.03),(.22,.10,.06),True,.8);pl=wood('pol',(.12,.08,.05),(.26,.18,.11));gw=glow('hwn',(1,.62,.24),6)
    e=empty((.2,9,0),(0,0,rad(-14)));B=lambda *a:bx(*a,.02,e);B(-2.3,-1.7,1.5,2.3,1.7,1.65,wl);B(-2.2,-1.6,1.65,-.75,-1.5,3.6,wl);B(.55,-1.6,1.65,2.2,-1.5,3.6,wl);B(-.75,-1.6,1.65,.55,-1.5,2.25,wl);B(-.75,-1.6,3.2,.55,-1.5,3.6,wl);B(-2.2,-1.5,1.65,-2.1,1.6,3.6,wl);B(2.1,-1.5,1.65,2.2,1.6,3.6,wl);B(-.75,-1.45,2.25,.55,-1.40,3.2,gw)
    for x in(-2,0,2):
        for y in(-1.4,1.4):o=cyl((x,y,-.4),(x,y,1.5),.08,pl);o.parent=e
    for s in(-1,1):o=bx(-2.7,-.05,-1.35,2.7,.05,1.35,rf,.03,e);o.location=(0,s*1.05,4.15);o.rotation_euler=(s*-.92,0,0)
    for i in range(6):o=bx(.95,-2.4+i*.13,-.35+i*.32,1.65,-2.25+i*.13,-.30+i*.32,pl,.01,e)
    lamp('AREA',(-.1,6.6,2.7),60,(1,.58,.22),1.1,(-.6,3,0));lamp('SUN',(-9,-6,14),.42,(.46,.62,1),.02,(0,9,0));[palm(x,y,h,1.15,seed=i) for i,(x,y,h) in enumerate(((-4.6,11,6.2),(4.4,13,7),(-8,20,7.4),(7.5,24,7.5)))]
    q=random.Random(6);sm_=glow('st1',(.75,.84,1),2.6)
    for i in range(420):a=q.uniform(-1,1);z=q.uniform(4,78);r=q.uniform(.035,.12);ball((a*38,66,z),(r,.02,r),sm_)
@shot('sky',s_sky)
def f(u):
    q=random.Random(12);hw=Vector((-.45,7.45,2.75));n=150
    for i in range(n):   # every song that was carried out of the dark
        t0=-2.5+i*.085;a=u-t0;x,z=q.uniform(-13,13),q.uniform(14,46);sp=q.uniform(5.0,8.0);r=q.uniform(.9,1.3)
        if a<0:continue
        k=sm(a/sp);e_=Vector((x,40,z));p=hw.lerp(e_,k**1.35)+Vector((math.sin(a*1.4+i)*(.35+1.5*k)*(1-k),0,math.sin(k*pi)*1.8));tw=1+.18*math.sin(u*3+i);s=(.028+.135*k)*r*tw;ball(p,(s,s,s),GOLD if k<.98 else glow('stg',(1,.70,.32),7))
        if k<.9:[ball(hw.lerp(e_,sm((a-j*.09)/sp)**1.35)+Vector((math.sin((a-j*.09)*1.4+i)*(.35+1.5*k)*(1-k),0,math.sin(sm((a-j*.09)/sp)*pi)*1.8)),(s*(.6-.14*j),)*3,GOLD2) for j in(1,2,3) if a>j*.09]
    gold_light((-.45,6.6,3.2),14);cam(key(u,[(0,(-.55,-4.2,1.5)),(6,(-.4,-5.2,1.7)),(15,(-.3,-5.6,1.8))]),key(u,[(0,(-.1,9,2.9)),(1.5,(-.1,9,3.1)),(7.5,(0,20,13.5)),(15,(0,20,15.0))]),46,(0,9,3) if u<3 else (0,30,20),8)
