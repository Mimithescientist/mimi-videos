"""Chat screens for the 3D phone, plus Mimi's mouth movement for the 3D reaction shot. Run after voice.py."""
from PIL import Image,ImageDraw,ImageFont;import json,os,numpy as np,soundfile as sf
B=os.path.dirname(os.path.abspath(__file__));O=B+'/work/f3/';os.makedirs(O,exist_ok=True);K=1.5
def tex(name,msgs):
    W,H=int(700*K),int(1436*K);a=np.linspace(0,1,H)[:,None,None];c=[np.array(q) for q in((74,60,152),(51,41,111),(30,23,70))];g=np.where(a<.5,c[0]*(1-a*2)+c[1]*a*2,c[1]*(2-a*2)+c[2]*(a*2-1));im=Image.fromarray(np.broadcast_to(g,(H,W,3)).astype(np.uint8).copy());d=ImageDraw.Draw(im);m=lambda X,Y:((X-190)*K,(Y-268)*K);ft=lambda w,s:ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{w}.ttf',int(s*K))
    d.rounded_rectangle((*m(430,290),*m(650,330)),20*K,fill=(5,5,9));d.ellipse((*m(494,346),*m(586,438)),fill=(224,96,210));X,Y=540,390
    d.polygon([m(X+16*np.sin(t)**3*1.5,Y-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))*1.5) for t in np.linspace(0,6.28,60)],fill='white');d.text(m(540,460),'crush',font=ft('Bold',34),fill='white',anchor='mm')
    for s,Y,me in msgs:
        L=s.split('\n');f=ft('Medium',40);w=max(d.textlength(q,font=f) for q in L)/K+64;h=len(L)*54+42;X=868-w if me else 212;col=(150,82,255) if me else (109,96,184)
        d.polygon([m(X+w-40,Y+h-26),m(X+w+16,Y+h+8),m(X+w-6,Y+h-44)] if me else [m(X+40,Y+h-26),m(X-16,Y+h+8),m(X+6,Y+h-44)],fill=col);d.rounded_rectangle((*m(X,Y),*m(X+w,Y+h)),38*K,fill=col)
        for i,q in enumerate(L):d.text(m(X+32,Y+48+i*54),q,font=f,fill='white',anchor='lm')
        if me and '?' in s and name=='a':d.text(m(866,Y+h+26),'Delivered',font=ft('Medium',25),fill=(190,180,225),anchor='rm')
    for i in range(3):
        for j in range(7 if i==2 else 10-i):
            q=m(214+i*32+j*66,1480+i*70);d.rounded_rectangle((*q,q[0]+56*K,q[1]+58*K),10*K,fill=(62,52,112))
    im.save(O+f'tex_{name}.png')
H='hey! are you\ngoing on friday?'
tex('a',[('haha yeah same',506,0),(H,630,1)]);tex('b',[(H,506,1),('who is this?',700,0),("it's sam. from bio.",832,1)])
J=json.load(open(B+'/work/t.json'));a,r=sf.read(B+'/work/voice.wav');s0=J['S'][8]
e=[float(np.sqrt((a[int((s0+f/30)*r):int((s0+f/30+.05)*r)]**2).mean())) for f in range(64)];M=max(e);open(O+'env.txt','w').write('\n'.join(str(round(min(1,q/M*1.1),3)) for q in e))
