"""Painted faces for the toy people (kit/toy.py). face(F, **pose) -> RGBA float array, drawn as if you look at the character (their left is on your right)."""
import skia,numpy as np,math
Z=1000
def col(c,a=1.):return skia.Color4f(c[0],c[1],c[2],a)
def P(c,a=1.,w=0,blur=0,cap=True):
    p=skia.Paint(AntiAlias=True,Color4f=col(c,a))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def taper(c,pts,w0,w1,w2,paint,n=26):
    """brush stroke through 3 control points, width w0 -> w1 (middle) -> w2"""
    (x0,y0),(x1,y1),(x2,y2)=pts;L,R=[],[]
    for i in range(n+1):
        t=i/n;x=(1-t)**2*x0+2*t*(1-t)*x1+t*t*x2;y=(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2;dx=2*(1-t)*(x1-x0)+2*t*(x2-x1);dy=2*(1-t)*(y1-y0)+2*t*(y2-y1);l=math.hypot(dx,dy)+1e-6;w=((w0+(w1-w0)*min(1,t*2)) if t<.5 else (w1+(w2-w1)*(t-.5)*2))/2;L.append((x-dy/l*w,y+dx/l*w));R.append((x+dy/l*w,y-dx/l*w))
    p=skia.Path();p.moveTo(*L[0]);[p.lineTo(*q) for q in L[1:]+R[::-1]];p.close();c.drawPath(p,paint)
def face(F,open_=1.,blink=0.,happy=0.,gaze=(0,0),brow=0.,sad=0.,mad=0.,smile=0.,mouth=0.,wet=0.,tear=0.,blush=1.,teeth=1.,shake=0.):
    """F: iris, ew/eh (eye size), ex/ey (place), lash, brows, fem, old, stache"""
    su=skia.Surface(Z,Z);c=su.getCanvas();c.clear(0);ink=(.075,.040,.030);cx=500
    ew,eh=F.get('ew',150),F.get('eh',205);ex,ey=F.get('ex',215),F.get('ey',560);iris=F.get('iris',(.36,.17,.06));fem=F.get('fem')
    # warmth in the cheeks and a little shape around the eyes
    for s in(-1,1):
        c.drawOval(skia.Rect.MakeXYWH(cx+s*(ex+40)-105,ey+105,210,105),P((.93,.33,.24),.26*blush,0,34))
        c.drawOval(skia.Rect.MakeXYWH(cx+s*ex-ew*.62,ey-eh*.60,ew*1.24,eh*1.05),P((.45,.17,.09),.13,0,24))
        if blush>1:[c.drawLine(cx+s*(ex+40)-30+i*24,ey+135,cx+s*(ex+40)-42+i*24,ey+162,P((.80,.24,.18),.5*(blush-1),7)) for i in range(3)]
    o=max(0,min(1.3,open_*(1-blink)))
    for s in(-1,1):   # s=1: their left eye, on our right
        X=cx+s*ex;Y=ey
        if o<.13:   # closed: happy arc up, tired arc down
            u=happy;b=eh*.17*(1 if u<.5 else -1.25);y=Y+(eh*.12 if u<.5 else eh*.10);x0,x1=X-s*ew*.50,X+s*ew*.56
            taper(c,[(x0,y),(X,y+b*2),(x1,y-(4 if u<.5 else -6))],7,21,9,P(ink))
            if fem or u<.5:taper(c,[(x1-s*8,y-1),(x1+s*8,y+4),(x1+s*24,y-(8 if fem else -7))],11,8,2,P(ink))
        else:
            h=eh*(.55+.45*min(1,o)) if o<1 else eh*(1+(o-1)*.45);h=eh*min(1,o)*(1 if o<=1 else 1)+(eh*(o-1)*.5 if o>1 else 0);top=Y+eh*.5-h;bot=Y+eh*.5-(10*smile if smile>0 else 0);xi,xo=X-s*ew*.5,X+s*ew*.5   # inner, outer
            ti=top+h*(.20-.16*sad+.26*mad);to=top+h*(.14+.22*sad-.05*mad)
            sh=skia.Path();sh.moveTo(xi,ti+h*.10);sh.cubicTo(xi+s*ew*.10,top-h*.035+h*.16*mad,xo-s*ew*.22,top-h*.05+h*.13*sad,xo,to+h*.06);sh.cubicTo(xo+s*2,bot-h*.32,xo-s*ew*.10,bot-h*.02,xo-s*ew*.30,bot);sh.cubicTo(X,bot+7,xi+s*ew*.24,bot+3,xi+s*ew*.12,bot-h*.10);sh.cubicTo(xi-s*2,bot-h*.32,xi-s*4,ti+h*.34,xi,ti+h*.10);sh.close()
            c.save();c.clipPath(sh,True);c.drawPaint(P((.985,.965,.945)));c.drawRect(skia.Rect.MakeXYWH(X-ew,top-20,ew*2,h*.30+20),P((.42,.36,.44),.42,0,16))
            iw,ih=ew*.64,eh*.80;ix=X+gaze[0]*ew*.20-s*ew*.02;iy=Y+eh*.02-gaze[1]*eh*.15;iw*=1-.10*max(0,o-1);ih*=1-.10*max(0,o-1)
            R_=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(ix-iw/2,iy-ih/2,iw,ih),iw*.5,ih*.46);k=iris
            g=skia.GradientShader.MakeLinear([(ix,iy-ih/2),(ix,iy+ih/2)],[skia.Color4f(k[0]*.18,k[1]*.16,k[2]*.22,1).toColor(),skia.Color4f(k[0]*.62,k[1]*.55,k[2]*.55,1).toColor(),skia.Color4f(min(1,k[0]*1.95),min(1,k[1]*2.0),min(1,k[2]*1.9),1).toColor()],[0,.48,1]);p=P((0,0,0));p.setShader(g);c.drawRRect(R_,p)
            c.save();c.clipRRect(R_,True);c.drawOval(skia.Rect.MakeXYWH(ix-iw*.36,iy+ih*.14,iw*.72,ih*.42),P((min(1,k[0]*2.7),min(1,k[1]*3.0),min(1,k[2]*2.8)),.50,0,9));c.restore()
            c.drawRRect(R_,P(tuple(q*.16 for q in k),1,7));c.drawOval(skia.Rect.MakeXYWH(ix-iw*.20,iy-ih*.20,iw*.40,ih*.42),P((.030,.014,.012)))
            sx=shake*6;c.drawOval(skia.Rect.MakeXYWH(ix-iw*.36+sx,iy-ih*.37,iw*.38,ih*.30),P((1,1,1)));c.drawOval(skia.Rect.MakeXYWH(ix+iw*.13-sx,iy+ih*.13,iw*.20,ih*.15),P((1,1,1),.92))
            if wet>0:c.drawOval(skia.Rect.MakeXYWH(ix-iw*.10,iy+ih*.30,iw*.13,ih*.09),P((1,1,1),min(1,wet)));c.drawRect(skia.Rect.MakeXYWH(X-ew*.7,bot-h*.13*wet,ew*1.4,h*.3),P((.72,.86,1),.55*min(1,wet),0,3));c.drawLine(X-ew*.42,bot-h*.10*wet,X+ew*.42,bot-h*.10*wet,P((1,1,1),.85*min(1,wet),5,1))
            c.restore()
            # upper lash: one thick brush stroke with a flick, thin lower lash, crease
            up=skia.Path();lw=23 if not F.get('old') else 17
            taper(c,[(xi-s*3,ti+h*.13),(X-s*ew*.02,top-h*.17+h*.30*(mad*.6+sad*.45)),(xo+s*3,to+h*.10)],9,lw,lw*.95,P(ink));taper(c,[(xo-s*6,to+h*.03),(xo+s*10,to+h*.07),(xo+s*(25 if fem else 17),to+h*(.0 if fem else .13))],lw*.8,lw*.5,2,P(ink))
            if fem:taper(c,[(xo-s*22,to-h*.05),(xo-s*4,to-h*.08),(xo+s*14,to-h*.17)],11,8,2,P(ink))
            taper(c,[(X-s*ew*.12,bot+3),(X+s*ew*.16,bot+7),(xo-s*ew*.10,bot-h*.10)],2,8,3,P((.28,.13,.09)))
            taper(c,[(xi+s*ew*.14,ti-h*.02-20),(X+s*4,top-h*.13-24+h*.22*(mad*.6+sad*.4)),(xo-s*4,to-h*.02-18)],2,6,2,P((.40,.19,.12),.75))
        # brow
        by=ey-eh*.5-52-brow*34-max(0,open_-1)*40+(18 if blink>.5 and happy<.5 else 0);bi,bo=by-sad*44+mad*34,by+sad*20-mad*16;bw=F.get('bw',22);bc=F.get('browc',(.085,.045,.032));taper(c,[(X-s*ew*.50,bi+4),(X+s*ew*.06,(bi+bo)/2-20+6*abs(sad)),(X+s*ew*.60,bo+14)],bw*.62,bw,bw*.18,P(bc))
        if tear>0:   # a drop runs down the cheek
            t=tear%1.0001;y0=ey+eh*.5-4;y1=y0+(Z-y0+20)*min(1,tear);xx=X+s*ew*.14
            tr=skia.Path();tr.moveTo(xx-8,y0);tr.cubicTo(xx-15,(y0+y1)/2,xx-8+s*5,(y0+y1)/2,xx-10+s*7,y1);tr.lineTo(xx+10+s*7,y1);tr.cubicTo(xx+9+s*5,(y0+y1)/2,xx+4,(y0+y1)/2,xx+9,y0);tr.close();c.drawPath(tr,P((.80,.90,1),.55));c.drawLine(xx+3+s*2,y0+8,xx+3+s*7,y1-8,P((1,1,1),.75,4))
            if tear<1:c.drawOval(skia.Rect.MakeXYWH(xx-15+s*7,y1-20,30,38),P((.86,.94,1),.85));c.drawOval(skia.Rect.MakeXYWH(xx-7+s*7,y1-12,9,13),P((1,1,1)))
    # nose: a soft shadow and one light
    ny=ey+eh*.5+42;taper(c,[(cx-15,ny),(cx+1,ny+12),(cx+17,ny-1)],3,9,3,P((.45,.20,.12),.70));c.drawOval(skia.Rect.MakeXYWH(cx-8,ny-20,17,13),P((1,.86,.74),.42,0,4))
    if F.get('stache'):
        for s in(-1,1):taper(c,[(cx+s*5,ny+38),(cx+s*46,ny+28),(cx+s*92,ny+60)],16,20,3,P(F.get('browc',ink)))
    # mouth
    my=F.get('my',ny+88);w=(54+34*max(0,smile)-10*max(0,-smile))*F.get('mw',1)
    if mouth>.06:
        H=22+96*mouth;ww=w*(1.0 if smile>.2 else .74-.12*mouth);cu=smile*16;m=skia.Path();m.moveTo(cx-ww,my-cu);m.cubicTo(cx-ww*.4,my+6*(smile>0)-(10 if smile<=0 else 0),cx+ww*.4,my+6*(smile>0)-(10 if smile<=0 else 0),cx+ww,my-cu);m.cubicTo(cx+ww*(.96 if smile>.2 else 1.0),my+H*.75,cx+ww*.5,my+H,cx,my+H);m.cubicTo(cx-ww*.5,my+H,cx-ww*(.96 if smile>.2 else 1.0),my+H*.75,cx-ww,my-cu);m.close()
        c.save();c.clipPath(m,True);c.drawPaint(P((.26,.045,.050)));c.drawOval(skia.Rect.MakeXYWH(cx-ww*.62,my+H*.52,ww*1.24,H*.8),P((.82,.28,.27)))
        if teeth and H>34:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx-ww*.80,my-26,ww*1.6,26+H*.20),10,10),P((.98,.96,.93)))
        c.restore();c.drawPath(m,P(ink,1,9))
    else:
        b=smile*30-sad*10;taper(c,[(cx-w,my-b*.5),(cx,my+b*1.05+(0 if smile>=0 else 4)),(cx+w,my-b*.5)],5,12,5,P(ink))
        if smile>.3:[taper(c,[(cx+s*w-s*7,my-b*.5-10),(cx+s*w+s*4,my-b*.5),(cx+s*w,my-b*.5+11)],3,8,3,P(ink)) for s in(-1,1)]
        if smile<=0 or sad>.4:c.drawLine(cx-16,my+31,cx+16,my+31,P((.45,.20,.12),.40,7))
    if F.get('old'):
        for s in(-1,1):
            taper(c,[(cx+s*70,ny+8),(cx+s*112,ny+40),(cx+s*108,ny+100)],2,8,2,P((.36,.15,.09),.75));X=cx+s*(ex+ew*.55)
            for a,b in((-26,-16),(0,6),(26,30)):taper(c,[(X+s*14,ey+a*.7),(X+s*36,ey+a),(X+s*58,ey+a+b*.5)],5,5,1,P((.36,.15,.09),.7))
            taper(c,[(cx+s*(ex-60),ey+eh*.5+16),(cx+s*ex,ey+eh*.5+34),(cx+s*(ex+66),ey+eh*.5+12)],2,6,2,P((.36,.15,.09),.6))
        for i,y in enumerate((150,192,234)):taper(c,[(cx-190+i*26,y+10),(cx,y-8),(cx+190-i*26,y+10)],2,7,2,P((.36,.15,.09),.55))
    a=np.array(su.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType),np.float32)/255;return a
if __name__=='__main__':
    from PIL import Image
    D=dict(iris=(.42,.20,.06),ew=172,eh=232,ex=218,ey=560,bw=22);PA=dict(iris=(.30,.15,.07),ew=138,eh=158,ex=205,ey=520,bw=30,stache=1);O=dict(iris=(.40,.20,.08),ew=140,eh=150,ex=205,ey=530,bw=26,old=1,browc=(.72,.70,.68));GI=dict(iris=(.20,.24,.12),ew=170,eh=226,ex=218,ey=560,bw=18,fem=1)
    T=[(D,dict(smile=.3)),(D,dict(smile=1,mouth=.6,blink=1,happy=1)),(D,dict(open_=1.25,mouth=.25,brow=.6,sad=.4)),(D,dict(sad=1,wet=1,smile=-.5,tear=.6)),(D,dict(sad=.4,smile=-.5,gaze=(.8,.2))),(PA,dict(smile=.6)),(PA,dict(smile=.4,blink=1)),(PA,dict(sad=.7,mouth=.2,open_=1.1)),(O,dict(smile=.4,wet=.6)),(GI,dict(smile=-.1,open_=1.1)),(D,dict(mad=.8,smile=-.3)),(GI,dict(smile=.8,mouth=.4,blush=1.6))]
    W=Image.new('RGB',(6*330,2*330))
    for i,(F,k) in enumerate(T):
        a=face(F,**k);b=np.ones((Z,Z,3))*np.array((.80,.56,.40));al=a[...,3:];r=a[...,:3]*(1)+b*(1-al) if a[...,:3].max()<=1.01 and False else a[...,:3]*al+b*(1-al);W.paste(Image.fromarray((np.clip(r,0,1)*255).astype(np.uint8)).resize((324,324),3),(i%6*330,i//6*330))
    W.save('/tmp/toy/faces.png')
