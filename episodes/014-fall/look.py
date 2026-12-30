"""Look test pictures for "You're on the 75th floor". python3 look.py SHOT OUT.jpg [w h spp]"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../kit'))
from b3 import *
SH,OUT=sys.argv[1:3];w,h,spp=(int(q) for q in (sys.argv[3:6] or (1080,1920,40)))
steel=plain('steel',(.33,.34,.36),.32,1,nb=.12,ns=30,var=.25);dark=plain('dark',(.07,.075,.085),.5,.9,nb=.3,ns=14,var=.5);wire=plain('wire',(.42,.42,.43),.35,1,var=.3);brass=plain('brass',(.62,.38,.13),.3,1,nb=.1,var=.3);conc=plain('conc',(.23,.225,.215),.92,nb=.7,ns=8,var=.35);grease=plain('gr',(.05,.05,.055),.25,.9,nb=.2,ns=20)
oak=wood('oak',(.055,.028,.014),(.24,.13,.06));oakh=wood('oakh',(.07,.036,.018),(.28,.16,.08),False);walnut=wood('wal',(.10,.045,.02),(.30,.15,.07));rp=plain('rope',(.42,.31,.17),.9,nb=.7,ns=30)
YOU=dict(top=(.62,.42,.05),legs=(.035,.05,.11),shoes=(.75,.74,.70),hair=(.035,.018,.010),skin=(.50,.27,.17))
def cab(e,inside=True,style='now'):
    W,Dp,H=2.1,2.0,4.5;pan=walnut if style!='now' else plain('pan',(.50,.51,.53),.28,1,nb=.05,ns=60,var=.12)
    bx(-W,-Dp,-.16,W,Dp,0,plain('flr',(.10,.10,.11),.35,nb=.1,var=.5),.02,e);bx(-W-.1,-Dp-.06,-.34,W+.1,Dp,-.16,dark,.03,e);bx(-W,-Dp,H,W,Dp,H+.12,dark,.02,e)
    for i in range(5):bx(-W+i*W*2/5+.015,Dp-.08,.12,-W+(i+1)*W*2/5-.015,Dp,H,pan,.02,e)
    for s in(-1,1):
        for i in range(4):bx(s*W-.04,-Dp+i*Dp*2/4+.015,.12,s*W+.04,-Dp+(i+1)*Dp*2/4-.015,H,pan,.02,e)
    rail=brass if style!='now' else steel
    cyl((-W+.25,Dp-.24,1.5),(W-.25,Dp-.24,1.5),.045,rail,e)
    for s in(-1,1):cyl((s*(W-.24),-Dp+.4,1.5),(s*(W-.24),Dp-.25,1.5),.045,rail,e)
    lamp=glow('lp',(1,.86,.66) if style!='now' else (.92,.96,1),5 if style=='now' else 7)
    for i in(-1,1):
        bx(i*1.0-.62,-1.1,H-.06,i*1.0+.62,1.1,H-.01,lamp,0,e);[bx(i*1.0-.66,y-.02,H-.13,i*1.0+.66,y+.02,H-.05,steel,0,e) for y in(-1.12,-.74,-.37,0,.37,.74,1.12)];[bx(i*1.0+x-.02,-1.12,H-.13,i*1.0+x+.02,1.12,H-.05,steel,0,e) for x in(-.66,0,.66)]
    bx(W-.12,-1.35,1.45,W-.04,-.75,2.75,steel if style=='now' else brass,.02,e)
    for r in range(5):
        for c_ in range(2):o=cyl((W-.13,-1.2+c_*.3,1.65+r*.2),(W-.17,-1.2+c_*.3,1.65+r*.2),.055,glow('bt',(1,.55,.15),3) if (r,c_)==(4,1) else plain('btn',(.8,.8,.78),.3),e)
    for s in(-1,1):bx(s*(W+.12)-.09,-.16,-.6,s*(W+.12)+.09,.16,H+.75,dark,.03,e)
    bx(-W-.21,-.2,H+.55,W+.21,.2,H+.85,dark,.03,e);bx(-W-.21,-.2,-.75,W+.21,.2,-.45,dark,.03,e)
    return H
def fray(p,d,n,m,L=.7,par=None,sd=1):
    q=random.Random(sd)
    for i in range(n):a=Vector(p);b=a+Vector(d)*L*q.uniform(.5,1)+Vector((q.uniform(-.35,.35),q.uniform(-.35,.35),q.uniform(-.2,.2)))*L;tube([a,(a+b)/2+Vector((q.uniform(-.08,.08),0,q.uniform(-.05,.1))),b],[.016,.012,.006],m)
if SH=='hook':   # falling
    S.frame_set(1);mv=empty();
    for s in(-1,1):
        for i in range(40):bx(s*3.0-.12*(s<0),-3,-30+i*1.5,s*3.0+.12*(s>0),3.2,-30+i*1.5+1.46,conc,.03,mv)
        cyl((s*2.62,0,-32),(s*2.62,0,34),.075,steel,mv);bx(s*2.62+.05*s,-.25,-32,s*2.95,.25,34,dark,.02,mv)
    for i in range(26):bx(-3,3.1,-30+i*2.4,3,3.3,-30+i*2.4+2.34,conc,.03,mv)
    red=glow('red',(1,.12,.05),24)
    for i in range(7):bx(-2.95,2.95,-26+i*9,-2.2,3.05,-26+i*9+.18,red,0,mv);bx(2.2,2.95,-26+i*9,2.95,3.05,-26+i*9+.18,red,0,mv);light('POINT',(0,2.2,-26+i*9),160,(1,.16,.07),.4).parent=mv
    mv.location=(0,0,0);mv.keyframe_insert('location',frame=1);mv.location=(0,0,2.4);mv.keyframe_insert('location',frame=2)
    for f in (mv.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(mv.animation_data.action,'layers') else mv.animation_data.action.fcurves):
        for k in f.keyframe_points:k.interpolation='LINEAR'
    e=empty((0,0,0),(0,math.radians(5),0));H=cab(e)
    p=person((-.15,-.5,1.05),(math.radians(8),math.radians(-24),math.radians(-68)),e,mouth=1,head=(0,-.25,0),armR=((.10,-.62,2.45),(.28,-.80,2.95)),armL=((-.10,.66,2.30),(.10,.98,2.72)),legR=((.42,-.16,1.05),(.18,-.24,.45)),legL=((.16,.18,.82),(-.28,.28,.38)),**YOU)
    ph=bx(.92,-1.0,2.95,1.14,-.96,3.36,plain('ph',(.02,.02,.025),.2),.03,e,(.3,.5,.2));bx(.935,-1.02,2.98,1.125,-1.0,3.33,glow('sc',(.35,.6,1),3),.0,e,(.3,.5,.2))
    cp=empty((-1.25,-.9,2.75),(.4,1.0,.2),e);cyl((0,0,0),(0,0,.42),.11,plain('cup',(.85,.83,.78),.5),cp,r2=.145);cyl((0,0,.42),(0,0,.47),.155,plain('lid',(.05,.03,.02),.4),cp)
    cf=plain('cof',(.13,.055,.02),.08);q=random.Random(4)
    for i in range(22):r=q.uniform(.015,.06);ball((-1.15+q.uniform(-.1,.75),-.9+q.uniform(-.25,.25),3.2+q.uniform(-.1,.75)),(r,r,r*1.3),cf).parent=e
    for i in range(4):rope([(-.24+i*.16,0,5.3),(-.3+i*.2,0,6.2),(-.9+i*.55,-.4,7.3),(-.7+i*.7,-.9+i*.3,8.4+i*.2)],.055,wire,par=e)
    light('AREA',(0,-1.6,3.9),70,(.92,.96,1),1.6,(0,0,1.4));light('AREA',(-3,-8,1),190,(.5,.65,1),3,(0,0,2));light('POINT',(0,-.5,-1.6),60,(1,.35,.15),.4)
    shoot(OUT,(1.15,-8.0,-1.15),(-.02,0,2.72),31,w,h,spp,.25,roll=math.radians(-5),mblur=.75)
if SH=='axe':   # the great hall, a rope and an axe
    fr=plain('fr',(.12,.17,.17),.45,.7,nb=.1);gl=glow('sky',(1,.60,.27),.30);bx(-26,24,-6,26,24.2,30,gl,0);bx(-26,-20,26,26,26,26.2,gl,0)
    for i in range(14):bx(-20+i*3-.07,22,-4,-20+i*3+.07,22.3,30,fr,.02)
    for i in range(12):bx(-26,22,-2+i*2.4,26,22.3,-1.86+i*2.4,fr,.02)
    for d in(6,13,20):
        for s in(-1,1):bx(s*8.5-.28,d-.28,-4,s*8.5+.28,d+.28,12,fr,.05)
        tube([(8.5*math.cos(a),d,11.5+7.5*math.sin(a)) for a in [pi*i/16 for i in range(17)]],.26,fr);tube([(7.4*math.cos(a),d,11.5+6.4*math.sin(a)) for a in [pi*i/16 for i in range(17)]],.12,fr)
        for i in range(1,16):a=pi*i/16;tube([(8.5*math.cos(a),d,11.5+7.5*math.sin(a)),(7.4*math.cos(a+.06),d,11.5+6.4*math.sin(a+.06))],.05,fr)
        for s in(-1,1):bx(s*8.5-3,d-.4,4.6,s*8.5+3,d+.4,4.9,fr,.03)
    for i,c in enumerate([(.45,.06,.05),(.62,.45,.10),(.07,.16,.32),(.45,.06,.05)]):bx(-6.6+i*3.9,14,8.2,-5.2+i*3.9,14.05,12,plain(f'bn{i}',c,.9,nb=.3),.02)
    # the hoist: two notched oak posts, a platform, a beam on top
    for s in(-1,1):
        bx(s*2.2-.2,-.2,-4,s*2.2+.2,.2,13,oak,.03);bx(s*2.0-.05,-.12,-4,s*2.0+.05,.12,13,dark,.01)
        for i in range(56):bx(s*1.92-.06,-.12,-3.9+i*.3,s*1.92+.06,.12,-3.77+i*.3,dark,.012)
    bx(-3,-.35,12.7,3,.35,13.2,oakh,.04);cyl((0,-.25,12.4),(0,.25,12.4),.42,dark)
    bx(-1.75,-1.3,5.4,1.75,1.3,5.6,oakh,.03)
    for i in range(7):bx(-1.75,-1.3+i*.372,5.6,1.75,-1.3+i*.372+.35,5.68,oakh,.012)
    for s in(-1,1):bx(s*1.66-.09,-.12,5.4,s*1.66+.09,.12,9.7,oak,.02)
    bx(-1.75,-.14,9.5,1.75,.14,9.75,oakh,.03);tube([(-1.6,0,9.95),(-.8,0,10.12),(0,0,10.3),(.8,0,10.12),(1.6,0,9.95)],[.05,.07,.09,.07,.05],dark)
    rope([(0,0,10.35),(0,0,11.2),(0,0,12.3)],.075,rp)
    person((0,-.25,5.7),(0,0,math.radians(-90)),None,long=True,top=(.035,.035,.045),hat=(.018,.018,.02),armR=((.10,-.62,2.30),(.18,-1.10,2.52)),armL=((.10,.62,2.30),(.18,1.10,2.52)),head=(0,.12,0),scarf=(.35,.06,.05))
    # the man with the axe on a side scaffold
    bx(2.35,-1.0,8.55,4.6,.3,8.65,oakh,.02);bx(4.35,-.9,-4,4.55,-.7,8.6,oak,.02);bx(4.35,0,-4,4.55,.2,8.6,oak,.02);a=person((2.95,-.82,8.65),(0,0,math.radians(168)),None,top=(.52,.47,.36),legs=(.10,.075,.05),armR=((.30,-.34,2.55),(.52,-.14,3.02)),armL=((.30,.34,2.50),(.62,.10,2.90)),head=(0,-.1,0));ax=empty((.6,0,2.98),(0,math.radians(-28),0),a);cyl((-.1,0,-.35),(.1,0,1.05),.035,walnut,ax);shp=bx(.05,-.03,.85,.52,.03,1.2,steel,.02,ax)
    q=random.Random(5)
    for r in range(6):
        for i in range(13):
            x=-6.6+i*1.1+q.uniform(-.25,.25);y=-6.8+r*1.35+q.uniform(-.2,.2)
            if y>-1.6 and abs(x)<2.9:continue
            c=q.choice([(.03,.03,.04),(.07,.05,.04),(.05,.07,.10),(.12,.05,.05),(.10,.09,.06)]);t=math.atan2(0-y,0-x);z=-4+q.uniform(-.12,.12);m=plain('cr',c,.9,nb=.3,ns=30);tube([(x,y,z),(x,y,z+1.3),(x,y,z+2.15),(x,y,z+2.4)],[.42,.34,.33,.10],m);ball((x,y,z+2.66),(.17,.17,.21),plain('hs',q.choice([(.5,.28,.18),(.42,.22,.14),(.55,.33,.22)]),.6));ball((x-.03,y-.05,z+2.72),(.175,.18,.19),plain('hh',q.choice([(.03,.018,.01),(.12,.06,.02),(.25,.22,.2)]),.7))
            if q.random()<.62:f=plain('ht',(.02,.02,.022),.9);cyl((x,y,z+2.76),(x,y,z+2.785),.28,f);cyl((x,y,z+2.77),(x,y,z+3.12),.165,f)
    bx(-30,-20,-4.2,30,30,-4,plain('fl',(.16,.12,.09),.6,nb=.3),0)
    light('SUN',(9,14,26),4.2,(1,.82,.55),to=(0,0,4),ang=.03);light('AREA',(-6,-9,9),1300,(1,.80,.56),5,(0,0,8));light('AREA',(0,-7,1),220,(1,.7,.42),4,(0,0,6));light('SPOT',(-9,14,22),0,(1,1,1),1)
    shoot(OUT,(-1.0,-13.6,-1.0),(.45,0,6.0),29,w,h,spp,.35,world=((.50,.50,.62),.16))
if SH=='teeth':   # the moment it bites
    for y in(-.42,):pass
    bx(.35,-.45,-6,1.7,.6,8,oak,.04);bx(.10,-.32,-6,.36,.34,8,grease,.015)
    for i in range(24):
        z=-5+i*.62;me=D.meshes.new('t');V=[(-.38,-.3,z),(.12,-.3,z),(.12,-.3,z+.50),(-.38,.32,z),(.12,.32,z),(.12,.32,z+.50)];me.from_pydata(V,[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);me.materials.append(grease);o=link(D.objects.new('t',me));k=o.modifiers.new('b','BEVEL');k.width=.02;k.segments=2
    e=empty((0,0,.36));bx(-5,-.5,-.95,-.62,.7,-.45,oakh,.04,e);bx(-1.0,-.34,-1.0,-.60,.4,1.7,oak,.03,e)
    for y in(-.40,.36):bx(-1.15,y,-.35,-.45,y+.05,.35,dark,.02,e)
    pv=empty((-.82,0,0),(0,math.radians(3),0),e);bx(-.35,-.2,-.13,.66,.22,.13,steel,.03,pv);cyl((0,-.48,0),(0,.48,0),.14,brass,pv);ti=D.meshes.new('p');ti.from_pydata([(.6,-.2,-.13),(1.0,-.2,-.10),(.6,-.2,.22),(.6,.22,-.13),(1.0,.22,-.10),(.6,.22,.22)],[],[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]);ti.materials.append(steel);o=link(D.objects.new('p',ti));o.parent=pv
    for k in range(4):tube([(-5,0,1.75+k*.13-.0),(-3.2+k*.25,0,1.9+k*.12),(-1.5+k*.12,0,1.35+k*.11),(-1.02,0,.85+k*.09)],[.075,.075,.075,.07],steel).parent=e
    cyl((-1.05,-.2,.86),(-1.05,.2,.86),.10,brass,e);cyl((-1.05,0,.86),(-1.1,0,.1),.055,steel,e)
    q=random.Random(3);sp=glow('sp',(1,.50,.12),60);sp2=glow('sp2',(1,.85,.5),110)
    for i in range(150):
        a=q.uniform(-.3,pi*1.05);r=q.uniform(.1,2.6)*q.random()**.6+.05;L=q.uniform(.05,.34);y=q.uniform(-1.3,.2)*min(1,r);c=Vector((-.02-math.cos(a)*r*.8,y-.25,.42+math.sin(a)*r));d=Vector((-math.cos(a),y*.5,math.sin(a)-.25*r)).normalized();tube([c,c+d*L],[.011,.004],sp2 if q.random()<.35 else sp)
    ball((-.02,-.3,.40),(.06,.05,.05),sp2);light('POINT',(-.1,-.8,.5),75,(1,.55,.2),.1);light('AREA',(-4,-5,5),260,(1,.74,.48),2.5,(-.5,0,.4));light('AREA',(4,-4,-2),130,(.45,.62,1),2,(0,0,.4));light('AREA',(-2,4,3),150,(.6,.75,1),2,(0,0,.5))
    for i in range(12):ball((-8+i*1.5,19,-6+i*3.7%13),(.32,.32,.32),glow(f'bk{i}',(1,.52,.2),1.1))
    shoot(OUT,(-2.4,-6.4,1.3),(-.45,0,.50),42,w,h,spp,.1,fstop=1.6,focus=6.5,roll=math.radians(4),world=((.05,.06,.09),.6))
if SH=='today':   # the whole machine, cut open
    wl=plain('wl',(.62,.60,.56),.9,nb=.3,ns=10,var=.12);slab=plain('sl',(.40,.40,.40),.9,nb=.4);dr=plain('dr',(.55,.56,.58),.3,1,nb=.04,var=.12);sky=glow('sk',(.012,.022,.062),1.0);bx(-60,40,-40,60,40.2,70,sky,0)
    for f in range(-2,6):
        z=f*6.2;bx(-9,-1.6,z-.35,-3.5,6,z,slab,.03);bx(3.5+1.5,-1.6,z-.35,11,6,z,slab,.03);bx(-9,5.8,z,-3.5,6,z+5.85,wl,.01);bx(5,5.8,z,11,6,z+5.85,wl,.01)
        for i in range(2):bx(-3.62,-.95+i*1.0,z,-3.5,.03+i*1.0,z+4.4,dr,.02)
        bx(-3.7,-1.2,z+4.4,-3.45,1.3,z+4.75,dark,.02);bx(-6.6,5.6,z+1.8,-4.8,5.8,z+4.6,sky,0);bx(-7.9,1.0,z,-6.9,2,z+.75,plain(f'pt{f}',(.6,.3,.17),.7),.05)
        for k in range(9):a=k*.7;tube([(-7.4,1.5,z+.7),(-7.4+math.cos(a)*.4,1.5+math.sin(a)*.4,z+1.7),(-7.4+math.cos(a)*.95,1.5+math.sin(a)*.8,z+1.6+.1*(k%3))],[.02,.12,.01],plain('lf',(.05,.18,.06),.5,var=.5))
        light('AREA',(-6,1,z+5.6),420,(1,.66,.34),2.4,(-6,1,z));light('AREA',(8,1,z+5.6),300,(1,.66,.34),2.4,(8,1,z));light('POINT',(3.9,1.2,z+3),90,(.55,.72,1),.4);light('POINT',(-3.0,1.6,z+3),70,(.55,.72,1),.4)
    bx(-3.5,3.0,-14,5,3.2,37,conc,0)
    for s in(-3.45,4.95):bx(s-.08,-1.6,-14,s+.08,3.1,37,slab,.01) if s>0 else None
    e=empty((-.7,0,6.2));H=cab(e);person((-.3,.1,0),(0,0,math.radians(-60)),e,armR=((.10,-.32,1.80),(.42,-.16,2.02)),head=(0,.32,0),**YOU);bx(-.20,-.60,2.04,-.13,-.48,2.28,glow('ps',(.5,.7,1),2),.01,e)
    for s in(-1,1):cyl((-.7+s*2.62,0,-13),(-.7+s*2.62,0,33),.08,steel);bx(-.7+s*2.62-.2,-.22,6.2-.78,-.7+s*2.62+.2,.22,6.2-.36,glow('sf',(1,.42,.08),1.6),.03)
    zt=31.5
    for i in range(6):x=-.95+i*.10;rope([(x,-.05,6.2+H+.8),(x,-.05,zt)],.034,wire,strands=4)
    cyl((.55,-.45,zt),(.55,.35,zt),1.5,dark);cyl((.55,-.55,zt),(.55,-.45,zt),1.62,steel);bx(1.6,-.9,zt-1.1,4.4,1.2,zt+.9,plain('mot',(.05,.20,.24),.4,.3),.15);bx(-3.3,-1.3,zt-2.0,4.9,2.9,zt-1.75,slab,.03)
    for i in range(6):x=3.15+i*.10;rope([(x-1.1,-.05,zt),(x,-.05,zt-2),(x,-.05,17.6)],.034,wire,strands=4)
    for k in range(9):bx(2.75,-.7,13.2+k*.46,4.2,.7,13.62+k*.46,dark,.03)
    for s in(2.68,4.27):bx(s-.07,-.5,13.0,s+.07,.5,17.6,steel,.02);cyl((s,0,-13),(s,0,30),.045,steel)
    cyl((-3.1,-.35,zt+.2),(-3.1,-.2,zt+.2),.62,brass);rope([(-3.35,-.27,zt),(-3.35,-.27,-10)],.03,wire,strands=3);rope([(-2.95,-.27,zt),(-2.95,-.27,-10)],.03,wire,strands=3)
    for x in(-1.6,.2,3.45):
        q=[(x+math.cos(a)*.42,math.sin(a)*.42,-12.6+a*.115) for a in [i*.35 for i in range(110)]];tube(q,.085,plain('spr',(.75,.28,.05),.4,.4));cyl((x,0,-12.9),(x,0,-12.55),.62,dark)
    bx(-3.5,-1.6,-13.2,5,3.1,-12.9,slab,.02);light('SUN',(-10,-20,26),.55,(.6,.72,1),to=(0,0,8),ang=.1);light('AREA',(-.7,-1.5,10.4),260,(1,.97,.9),2,(-.7,0,7));light('AREA',(1,-14,31),700,(1,.8,.55),4,(1,0,31));light('AREA',(1,-14,-9),500,(1,.6,.35),4,(1,0,-12))
    shoot(OUT,(2.2,-46,11),(.75,0,9.7),30.5,w,h,spp,.25,world=((.25,.36,.7),.35))
if SH=='pit':   # the bottom of the shaft, looking up
    for s in(-1,1):
        for i in range(30):bx(s*3.1-.12,-3.2,i*1.6-1,s*3.1+.12,3.2,i*1.6+.56,conc,.04)
    for s in(-1,1):
        for i in range(30):bx(-3.1,s*3.2-.12,i*1.6-1,3.1,s*3.2+.12,i*1.6+.56,conc,.04)
    for s in(-1,1):cyl((s*2.72,.2,-1),(s*2.72,.2,48),.08,steel);bx(s*2.78,-.1,-1,s*3.0,.5,48,dark,.02)
    for i in range(9):bx(-3.0,2.98,5+i*4.6,-2.1,3.08,5.2+i*4.6,glow('sl',(1,.60,.25),14),0);light('POINT',(-2.2,2.4,5.1+i*4.6),45,(1,.6,.28),.2)
    e=empty((0,0,9.6),(0,math.radians(3),0));cab(e,style='old');bx(-1.9,-1.8,-.40,1.9,1.8,-.33,dark,.02,e)
    for k in range(6):bx(-1.9,-1.75+k*.7,-.52,1.9,-1.62+k*.7,-.36,steel,.02,e)
    light('POINT',(0,-2.5,11.2),260,(1,.80,.5),.5);light('POINT',(2.5,2.4,10.6),120,(1,.75,.45),.4);light('POINT',(-2.5,-2.3,10.6),140,(1,.75,.45),.4)
    q=random.Random(8);bx(-3,-3,-1.2,3,3,-1,conc,0)
    for c_ in range(7):
        pts=[];a=q.uniform(0,6);z=-.85+c_*.10;r=q.uniform(1.0,2.2);cx,cy=q.uniform(-.5,.5),q.uniform(.5,1.1)
        for i in range(58):a+=.42;r=max(.5,min(1.75,r+q.uniform(-.13,.13)));z+=.022;pts.append((cx+math.cos(a)*r,cy+math.sin(a)*r,z+q.uniform(-.05,.08)+.25*max(0,1.5-r)))
        rope(pts,.075,wire if c_%3 else grease,strands=5)
    for c_ in range(5):x,y=q.uniform(-1.6,1.6),q.uniform(-.9,1.8);rope([(x,y,.6),(x+q.uniform(-.8,.8),y+.2,2.2),(x*.6+q.uniform(-.6,.6),y*.6,4.4),(x*.3,y*.4,7),(x*.25,y*.3,9.0)],.07,wire,strands=5)
    for i in range(170):r=q.uniform(.01,.035);ball((q.uniform(-2.7,2.7),q.uniform(-2.7,2.7),q.uniform(.8,8.5)),(r,r,r*q.uniform(1,3)),conc)
    light('AREA',(1.6,-2.6,1.2),170,(.45,.62,1),1.4,(0,.8,0));light('AREA',(-2,-2.5,2.6),60,(1,.62,.32),1.2,(0,.8,0))
    shoot(OUT,(.35,-2.85,1.75),(0,1.0,5.3),16,w,h,spp,.35,roll=math.radians(4),world=((.05,.06,.1),.4))
