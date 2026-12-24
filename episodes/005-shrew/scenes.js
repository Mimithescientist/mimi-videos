const CAPS={y:360,skip:[]};const PAN={2:'left',3:'up',4:'left',5:'left',7:'left'};
const fade=(t,s,d=.3)=>P(t,s,d);
// ---------- the shrew ----------
// side view, facing right. run: 0..1 leg speed, chew: munching, eat: cheeks full
function shrew(cx,cy,k,t,o={}){x.save();x.translate(cx,cy+(o.run?Math.abs(Math.sin(t*26))*-9:0));x.scale(k*(o.flip?-1:1),k);x.rotate(o.rot||0);const F='#8a6a55',D='#5f463a',B='#d9c2a8',ch=o.chew?Math.sin(t*30)*.5+.5:0,ph=t*(o.run?30:3);
 limb([-118,18,-170,30,-205,-6+Math.sin(t*5)*18,-262,16+Math.sin(t*5+1)*26],13,D);
 for(const [X,q] of[[-66,0],[-38,2],[52,1],[80,3]]){const a=o.run?Math.sin(ph+q*1.57)*24:0;limb([X,56,X+a*.4,72,X+a,84,X+a+16,90-(o.run?Math.max(0,Math.cos(ph+q*1.57))*16:0)],12,'#e6a894')}
 el(-14,6,128,74,F);x.save();x.beginPath();x.ellipse(-14,6,124,70,0,0,7);x.clip();el(0,64,124,44,B,0);for(let i=0;i<9;i++){x.beginPath();x.moveTo(-104+i*22,-34+((i*17)%30));x.lineTo(-116+i*22,-26+((i*17)%30));x.lineCap='round';st(5,D)}x.restore();
 const nod=ch*7;x.save();x.translate(96,-6+nod);x.rotate(ch*.07);
 el(-26,-54,24,25,F,8);el(-25,-52,12,13,'#e6a894',0);
 x.beginPath();x.moveTo(-46,-42);x.quadraticCurveTo(24,-62,74,-22);x.quadraticCurveTo(112,-4+Math.sin(t*9)*5,142,2+Math.sin(t*9)*7);x.quadraticCurveTo(108,22,66,28);x.quadraticCurveTo(10,60,-46,46);x.closePath();x.fillStyle=F;x.fill();x.lineJoin='round';st(8);el(-34,2,26,40,F,0);
 if(o.chew||o.full)el(26,20+ch*5,30,24+ch*6,'#9c7a63',6);
 el(142,3+Math.sin(t*9)*7,14,12,'#ff8fae',6);const bl=(t%2.7)>2.58?.15:1;el(38,-20,13,15*bl,INK,0);if(bl==1)el(43,-26,5,5,W,0);
 for(const q of[-8,4,16]){x.beginPath();x.moveTo(92,4+q*.4);x.quadraticCurveTo(100,18+q,78+Math.abs(q),46+q);st(3.5)}
 if(o.open){x.beginPath();x.moveTo(66,20);x.lineTo(108,14);x.lineTo(74,44+ch*12);x.closePath();x.fillStyle='#7c2140';x.fill();st(6);x.fillStyle=W;x.beginPath();x.moveTo(92,16);x.lineTo(98,27);x.lineTo(103,15);x.fill()}
 x.restore();x.restore()}
// front view, for staring at the camera
function shrewF(cx,cy,k,t,o={}){x.save();x.translate(cx,cy);x.scale(k,k);const F='#8a6a55',D='#5f463a',ch=o.chew?Math.sin(t*28)*.5+.5:0,sn=Math.sin(t*8)*5,op=o.open||0;
 for(const s of[-1,1]){el(s*84,-112,34,38,F,9);el(s*84,-108,18,21,'#e6a894',0)}
 x.beginPath();x.moveTo(0,-160);x.bezierCurveTo(120,-160,158,-60,150,20);x.bezierCurveTo(146,96,96,150,0,152);x.bezierCurveTo(-96,150,-146,96,-150,20);x.bezierCurveTo(-158,-60,-120,-160,0,-160);x.closePath();x.fillStyle=F;x.fill();x.lineJoin='round';st(9);
 for(let i=-1;i<2;i++)limb([i*14,-158,i*18,-172,i*26,-180,i*34,-186],7,D);
 if(o.full||o.chew)for(const s of[-1,1])el(s*92,70+ch*8,54,46+ch*8,'#9c7a63',7);
 el(0,98,72,46,'#d9c2a8',0);
 if(op){el(0,122+op*20,58*op,56*op+4,'#7c2140',8);x.fillStyle=W;for(const s of[-1,1]){x.beginPath();x.moveTo(s*3,120-28*op);x.lineTo(s*25,122-22*op);x.lineTo(s*13,126+12*op);x.closePath();x.fill();st(5)}}else{x.beginPath();x.moveTo(-26,112);x.quadraticCurveTo(-12,130+ch*9,0,112);x.quadraticCurveTo(12,130+ch*9,26,112);st(7)}
 const bl=(t%2.4)>2.28?.12:1;for(const s of[-1,1]){el(s*58,-44,o.big?23:17,(o.big?26:20)*bl,INK,0);if(bl==1)el(s*58+6,-52,7,7,W,0);for(const q of[-10,6,22]){x.beginPath();x.moveTo(s*30,54+q);x.quadraticCurveTo(s*110,40+q*1.4,s*190,34+q*2.2+sn);st(4.5)}}
 // the long snout, pointing at you and always sniffing
 x.beginPath();x.moveTo(-46,-26);x.quadraticCurveTo(0,-62,46,-26);x.bezierCurveTo(50,16,34+sn*.3,56,24+sn,84);x.quadraticCurveTo(sn,104,-24+sn,84);x.bezierCurveTo(-34+sn*.3,56,-50,16,-46,-26);x.closePath();x.fillStyle='#a5826b';x.fill();st(7);el(0,-30,40,22,F,0);for(const y of[8,28,47]){x.beginPath();x.moveTo(-20+y*.12,y);x.quadraticCurveTo(0,y+7,20-y*.12,y);st(4,'rgba(95,70,58,.6)')}
 el(sn,84,31,24,'#ff8fae',8);el(sn-9,76,8,5,W,0);x.restore()}
// ---------- props ----------
function sandwich(){x.lineJoin='round';rr(-120,26,240,46,20,'#e8b36b');rr(-126,4,252,24,10,'#ff7a6b',7);x.beginPath();x.moveTo(-134,4);for(let i=0;i<9;i++)x.quadraticCurveTo(-134+i*30+15,26,-134+i*30+30,2);x.lineTo(134,-10);x.lineTo(-134,-10);x.closePath();x.fillStyle='#6cc66a';x.fill();st(7);rr(-126,-28,252,20,8,YEL,7);x.beginPath();x.moveTo(-122,-26);x.quadraticCurveTo(-120,-96,0,-98);x.quadraticCurveTo(120,-96,122,-26);x.closePath();x.fillStyle='#e8b36b';x.fill();st(8);for(const [a,b] of[[-60,-62],[-10,-78],[46,-64],[84,-44],[-90,-42]])el(a,b,7,5,'#fff1dc',0)}
function chair(){x.lineCap='round';for(const X of[-66,66]){x.beginPath();x.moveTo(X,10);x.lineTo(X*1.12,130);st(26);x.beginPath();x.moveTo(X,10);x.lineTo(X*1.12,130);st(12,'#8a5cff')}rr(-92,-16,184,36,14,'#a47bff');rr(-84,-170,30,160,14,'#8a5cff');rr(54,-170,30,160,14,'#8a5cff');rr(-84,-168,168,62,18,'#a47bff')}
function scope(){rr(-86,80,172,30,12,'#5d6b9e');x.beginPath();x.moveTo(44,86);x.quadraticCurveTo(118,0,38,-72);x.lineWidth=40;x.strokeStyle=INK;x.stroke();x.lineWidth=24;x.strokeStyle='#8a99cf';x.stroke();x.save();x.translate(-6,-40);x.rotate(.5);rr(-26,-96,52,150,14,'#cfd8f5');rr(-20,-120,40,30,8,INK);rr(-15,50,30,30,6,'#8a99cf');x.restore();rr(-72,40,110,18,7,'#8a99cf',7)}
function plant(){for(const [a,b,c] of[[-60,-90,-.6],[0,-128,0],[60,-90,.6],[-34,-60,-1],[34,-60,1]]){x.save();x.translate(a*.5,b*.55);x.rotate(c);el(0,-20,24,56,'#4fb860',7);x.restore()}x.beginPath();x.moveTo(-56,0);x.lineTo(56,0);x.lineTo(40,92);x.lineTo(-40,92);x.closePath();x.fillStyle='#ff8a5c';x.fill();x.lineJoin='round';st(8)}
function clock(t){el(0,0,72,72,W,9);for(let i=0;i<12;i+=3){const a=i*.5236;el(Math.cos(a)*54,Math.sin(a)*54,5,5,INK,0)}for(const [l,s] of[[34,.6],[50,5]]){x.beginPath();x.moveTo(0,0);x.lineTo(Math.cos(t*s)*l,Math.sin(t*s)*l);x.lineCap='round';st(8)}}
function flask(c,t){x.beginPath();x.moveTo(-20,-88);x.lineTo(-20,-30);x.lineTo(-68,62);x.quadraticCurveTo(-72,84,-50,84);x.lineTo(50,84);x.quadraticCurveTo(72,84,68,62);x.lineTo(20,-30);x.lineTo(20,-88);x.closePath();x.fillStyle='rgba(255,255,255,.75)';x.fill();x.save();x.clip();x.fillStyle=c;x.fillRect(-80,16+Math.sin(t*4)*4,160,80);for(let i=0;i<4;i++){const q=(t*.8+i/4)%1;el(-30+i*20,80-q*60,7,7,'rgba(255,255,255,.7)',0)}x.restore();x.beginPath();x.moveTo(-20,-88);x.lineTo(-20,-30);x.lineTo(-68,62);x.quadraticCurveTo(-72,84,-50,84);x.lineTo(50,84);x.quadraticCurveTo(72,84,68,62);x.lineTo(20,-30);x.lineTo(20,-88);x.closePath();x.lineJoin='round';st(8);rr(-30,-98,60,18,8,W,7)}
const IT=(X,Y,k,f)=>{x.save();x.translate(X,Y);x.scale(k,k);f();x.restore()};
// the lab. e = {thing: bites taken}. 6 bites = gone
function lab(g,e={}){const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#5a63c9');G.addColorStop(1,'#8f7be0');x.fillStyle=G;x.fillRect(0,0,1080,1920);for(let i=0;i<6;i++)for(let j=0;j<7;j++)rr(i*200-60+(j%2)*100,j*215-40,186,200,16,'rgba(255,255,255,.05)',0);
 x.fillStyle='#e9a868';x.beginPath();x.rect(-10,1490,1100,440);x.fill();st(8);for(let i=0;i<7;i++){x.beginPath();x.moveTo(i*190-40,1494);x.lineTo(i*250-240,1920);st(5,'rgba(120,70,30,.35)')}
 const B=(n,w,h,f,d)=>{if((e[n]||0)<6)bitten(e[n]||0,w,h,f,d)};
 IT(880,640,1,()=>B('clock',150,150,()=>clock(g)));
 IT(270,800,1,()=>B('shelf',440,40,()=>rr(-215,0,430,34,10,'#c98146')));if((e.shelf||0)<4){IT(130,706,1,()=>B('f1',150,180,()=>flask('#3aa0ff',g)));IT(285,706,1,()=>B('f2',150,180,()=>flask('#ff6f91',g+1)));IT(430,728,.86,()=>B('plant',150,200,plant))}
 }
function count(n,p=1){pop(p,540,232,()=>{rr(330,186,420,92,46,INK,0);T('SNACKS EATEN: '+n,540,234,38,YEL)})}
function snow(g,n=40){for(let i=0;i<n;i++){const y=((i*149+g*(90+i%5*30))%900);el((i*211+Math.sin(g+i)*40)%1080,y+100,5+i%4*2,5+i%4*2,'rgba(255,255,255,.85)',0)}}
// first frame of the video, reused by the ending so it loops
function opening(t,g){lab(g,{clock:t>.95?6:t>.75?3:0,f1:t>.55?6:0,f2:t>.35?6:t>.2?3:0});
 const bite=Math.floor(t*7);IT(330,1330,1.75,()=>bitten(Math.min(6,1+bite),252,170,sandwich,1));for(let i=0;i<7;i++)crumbs(t,i*.14,470-i*24,1290,8);
 shrew(700-Math.min(1,t/.9)*190,1330,1.12,g,{flip:0,chew:1,full:1,open:1,rot:0});}
function tears(X,Y,t,n=4){for(let i=0;i<n;i++)for(const d of[-1,1]){const q=(t*1.5+i/n+(d>0?.12:0))%1;x.save();x.globalAlpha=cl((1-q)*3);drop(X+d*(95+q*150),Y-60-Math.sin(q*3.14)*90+q*150,1.15);x.restore()}}
const sc=[
 // 0 — cold open, already a disaster
 (t,g)=>{cam(1.03+t*.035,480,1250,Math.sin(t*50)*5,Math.cos(t*43)*4);lab(g,{clock:t>1.9?6:t>1.65?3:0,f1:t>1.35?6:t>1.1?3:0,f2:t>.7?6:t>.45?3:0});IT(300,1390,1.7,()=>bitten(Math.min(6,1+Math.floor(t*2.7)),252,170,sandwich,1));
  shrew(lerp(560,340,ease(P(t,0,2.1))),1385,1.15,g,{flip:1,chew:1,full:1,open:1});for(let i=0;i<17;i++)crumbs(t,i*.13-.1,440-i*20,1370,8);const no=t<.95?Math.sin(t*19):0;mimi(845,1400,.86,g,t<.95?'wow':'scared',{look:[-1,.1],tilt:no*.25,hop:-Math.abs(Math.sin(t*16))*22});if(t>.02)tears(845,1400,g,3)},
 // 1 — who is this guy
 (t,g)=>{bg('#ff9d4d','#e8437f',0);burst(540,1080,g,'rgba(255,255,255,.14)');const yr=1938+Math.min(88,Math.round(ease(P(t,1.0,2.4))*88));
  pop(P(t,.05,.35),430,1010,()=>{x.save();x.translate(430,1010);x.rotate(-.05+Math.sin(t*2)*.012);rr(-330,-330,660,690,14,'#fff7e6');rr(-296,-296,592,96,6,INK,0);T('NEW ANIMAL!',0,-246,72,W);x.save();x.beginPath();x.rect(-296,-180,592,330);x.clip();x.fillStyle='#bfe3ff';x.fillRect(-296,-180,592,330);shrewF(0,30,1.05,g,{big:1});x.restore();x.beginPath();x.rect(-296,-180,592,330);st(8);for(let i=0;i<4;i++)rr(-296,176+i*42,i==3?380:592,20,8,'#d8cdb8',0);x.restore()});
  if(t>.9)pop(P(t,.95,.25),560,1480,()=>{x.save();x.translate(560,1480);x.rotate(.03);rr(-250,-92,500,184,34,W);T(String(yr),0,6,150,yr>2020?RED:INK);x.restore()});
  mimi(860,1230,.8,g,t>3.4?'cheer':'point',{look:[-1,-.1]})},
 // 2 — lighter than a nickel
 (t,g)=>{bg('#2bb6c9','#12507f',g);burst(480,1200,g,'rgba(255,255,255,.07)');const L=.9,q=cl((t-L)/.16),tilt=lerp(-.19,.23,q),fly=t-L-.1;
  x.beginPath();x.moveTo(400,1480);x.lineTo(480,1330);x.lineTo(560,1480);x.closePath();x.fillStyle='#ffd23f';x.fill();x.lineJoin='round';st(9);x.save();x.translate(480,1330);x.rotate(tilt);rr(-390,-16,780,32,14,'#c98146');x.restore();
  const ex=480-300*Math.cos(tilt),ey=1330-300*Math.sin(tilt);if(fly<=0)shrew(ex+6,ey-106,.95,g,{});else{const p=fly;shrew(ex+p*210,ey-106-1700*p+1250*p*p,.95,g,{rot:-p*9,run:1})}
  const nx=480+300*Math.cos(tilt),ny=1330+300*Math.sin(tilt),dy=t<L?lerp(-900,0,Math.pow(cl((t-L+.35)/.35),2)):0;x.save();x.translate(nx,ny-90+dy);x.rotate(tilt);el(0,0,86,86,'#c7ccd6',9);x.beginPath();x.arc(0,0,66,0,7);st(5,'#8b93a5');T('5¢',0,4,64,'#5b6478');x.restore();
  mimi(890,1480+hop(t,L+.02),.7,g,t>L?'wow':'secret',{look:[-1,t>L?-1:.1]})},
 // 3 — the bug trap, seen from the side
 (t,g)=>{const b=C[4]-S[3],z=ease(P(t,b-.12,.3));cam(1+z*1.15,430,1330);const G=x.createLinearGradient(0,0,0,1100);G.addColorStop(0,'#6db7ea');G.addColorStop(1,'#e8f3dc');x.fillStyle=G;x.fillRect(0,0,1080,1920);for(const [X,h,c] of[[180,420,'#7f8fb8'],[620,520,'#6c7ca8'],[960,390,'#8797be']]){x.beginPath();x.moveTo(X-420,1160);x.lineTo(X,1160-h);x.lineTo(X+420,1160);x.closePath();x.fillStyle=c;x.fill();st(7);x.beginPath();x.moveTo(X-84,1160-h*.8);x.lineTo(X,1160-h);x.lineTo(X+84,1160-h*.8);x.lineTo(X+30,1160-h*.84);x.lineTo(X,1160-h*.76);x.lineTo(X-34,1160-h*.84);x.closePath();x.fillStyle=W;x.fill()}
  x.fillStyle='#5fb561';x.fillRect(-20,1130,1120,60);x.fillStyle='#8a5b3c';x.beginPath();x.rect(-20,1180,1120,760);x.fill();st(8);for(let i=0;i<22;i++)el((i*173)%1080,1240+(i*97)%620,12+i%3*6,9+i%3*4,'#a8744f',0);
  rr(290,1150,280,330,26,'rgba(255,255,255,.55)',9);
  for(let i=0;i<4;i++){const X=340+i*60,gone=t>.5+i*.32;if(!gone||i==3&&0){el(X,1440-Math.abs(Math.sin(t*7+i))*9,20,15,['#3b4270','#c9283b','#2f7d4a','#7a4fc0'][i],6);el(X+14,1432-Math.abs(Math.sin(t*7+i))*9,8,8,INK,0)}else crumbs(t,.5+i*.32,X,1430,6,'#3b4270')}
  if(t<b-.12)shrew(lerp(350,480,(Math.sin(t*4)+1)/2),1390,.5,g,{chew:1,full:1,run:1,flip:Math.cos(t*4)<0});else shrewF(430,1360,.62,g,{big:1,full:t<b+.9,chew:t<b+.75});
  mimi(780,980,.78,g,t<b-.3?'lean':'wow',{look:[-1,1],tilt:-.05});
  pop(P(t,.1),200,1040,()=>{limb([200,1140,200,1120,200,1090,200,1060],16,'#b98a5a');rr(80,960,240,100,14,'#ffe6b0');T('BUGS ONLY',200,1012,38,INK)})},
 // 4 — ten years of checking
 (t,g)=>{bg('#4a3ab0','#1a1550',g);burst(540,1000,g,'rgba(255,255,255,.05)');const q=ease(P(t,.15,1.85)),yr=2012+Math.floor(q*14),b=q;
  for(let i=0;i<14;i++){const s=.2+i*.1,e=t-s;if(e>0&&e<1)x.save(),x.translate(300+e*520,1010-e*330+e*e*900),x.rotate(e*5),rr(-100,-110,200,220,12,W),T(String(2012+i),0,10,70,INK),x.restore()}
  x.save();x.translate(300,1040);rr(-170,-190,340,380,22,W);rr(-170,-190,340,90,22,RED);T(String(yr),0,40,128,INK);x.restore();
  for(let i=0;i<2;i++)shrew(300+(i?0:0),1330,.8,g,{chew:1,full:1});
  // Mimi waits. A beard happens.
  mimi(770,1230,1.05,g,q<.99?'think':'cheer',{look:[-.6,0]});const by=1230+40+(MS?-MS.env*7:0),bl=b*320;if(b>.08){x.save();x.translate(770,by);x.rotate(Math.sin(t*4)*.03);x.beginPath();x.moveTo(-92,-8);x.quadraticCurveTo(-120,bl*.6,-40,bl*.85);x.quadraticCurveTo(-10,bl*1.04,0,bl);x.quadraticCurveTo(20,bl*1.06,46,bl*.84);x.quadraticCurveTo(120,bl*.55,92,-8);x.quadraticCurveTo(40,26,0,22);x.quadraticCurveTo(-40,26,-92,-8);x.closePath();x.fillStyle='#f4f6ff';x.fill();x.lineJoin='round';st(8);for(const X of[-44,0,44]){x.beginPath();x.moveTo(X,44);x.quadraticCurveTo(X*.9,bl*.5,X*.4,bl*.8);st(5,'#c3cae6')}x.restore();if(t<4)limb([750,by+2,762,by+12,778,by+12,790,by+2],5,'#8d2350')}
  if(t>2.05)pop(P(t,2.05,.2),320,820,()=>{x.save();x.translate(320,820);x.rotate(-.12);rr(-215,-70,430,140,20,'#2fbf71');T('IT’S NEW!',0,4,84);x.restore()});confetti2(t-2.05,320,830)},
 // 5 — everything goes
 (t,g)=>{const n=C[7]-S[5],a=C[8]-S[5],b=C[9]-S[5],w=C[10]-S[5],d=w+CD[10]+.12,fell=d+.42,sh_=t>fell?Math.exp(-(t-fell)*5)*26:0;cam(1+sh_*.0022,540,960,Math.sin(t*70)*sh_,Math.cos(t*80)*sh_);
  const by=s=>Math.max(0,Math.min(6,Math.floor((t-s)*11)));lab(g,{clock:by(n+.1),f1:by(n+.55),f2:by(n+.85),plant:by(n+1.2),shelf:by(n+1.5)});
  const T1=[[n-.2,1250,1200],[n+.05,880,650],[n+.5,150,720],[n+.8,300,720],[n+1.15,440,730],[n+1.45,330,820],[a+.05,300,1260],[a+.75,520,1420],[b+.15,740,1400],[b+.45,860,1440],[b+.72,330,1450]];let i=0;while(i<T1.length-1&&t>=T1[i+1][0])i++;const A=T1[i],Bn=T1[Math.min(i+1,T1.length-1)],u=ease(cl((t-Bn[0]+.2)/.2)),X=lerp(A[1],Bn[1],u),Y=lerp(A[2],Bn[2],u);
  // table + sandwich
  if(by(a+.75)<6)IT(300,1430,1,()=>bitten(by(a+.6),460,120,()=>{rr(-215,-70,430,36,12,'#c98146');for(const X of[-180,150])rr(X,-34,32,100,8,'#a86632')},1));if(by(a)<6)IT(300,1290,1,()=>bitten(by(a),252,170,sandwich,-1));
  const sit=t<d,dr=t<d?0:Math.pow(cl((t-d)/.42),2);if(by(b)<6)IT(800,1300,1.62,()=>bitten(by(b),180,300,chair,-1));
  if(t>b&&t<fell+.3)el(800,1640,lerp(110,190,dr),lerp(15,28,dr),'rgba(80,40,20,.28)',0);const my=sit?1085+(t>w?Math.sin((t-w)*9)*5:0):lerp(1085,1440,dr)+hop(t,fell)*.4;x.save();x.translate(800,my);x.rotate(sit?0:dr*.12);mimi(0,0,.9,g,t<n-.1?'shrug':t<a?'wow':t<w-.05?'scared':t<d?'':t<fell+.9?'wow':'proud',{look:t>w-.05&&t<d?[0,t>w+CD[10]*.5?0:1]:[t<a?-.6:-1,t<a?-.6:.2],sq:t>fell&&t<fell+.25?-.22*Math.sin((t-fell)/.25*Math.PI):0});if(t>a&&t<w-.1)tears(0,0,g,4);x.restore();
  if(t>n-.4&&t<d+1.4){shrew(X,Y,.62,g,{flip:Bn[1]<A[1]?1:0,run:u>0&&u<1,chew:1,full:1,open:1});if(u>0&&u<1)for(let q=1;q<5;q++){x.beginPath();x.moveTo(lerp(X,A[1],q*.16),lerp(Y,A[2],q*.16)-20+q*9);x.lineTo(lerp(X,A[1],q*.16+.12),lerp(Y,A[2],q*.16+.12)-20+q*9);st(7,'rgba(255,255,255,.6)')}}
  for(const [s,X0,Y0,c] of[[n+.15,880,640,W],[n+.35,880,640,W],[n+.65,130,700,'#3aa0ff'],[n+.95,285,700,'#ff6f91'],[n+1.3,430,720,'#4fb860'],[n+1.6,300,810,'#c98146'],[a+.15,300,1270,'#e8b36b'],[a+.4,300,1270,'#6cc66a'],[a+.8,300,1390,'#c98146'],[b+.15,790,1330,'#8a5cff'],[b+.4,790,1330,'#a47bff']])crumbs(t,s,X0,Y0,10,c);
  if(t>fell)for(let i=0;i<6;i++){const z=P(t,fell,.6);el(800+(i-2.5)*62*(1+z),1590-z*30,40*(1-z)+2,30*(1-z)+2,'rgba(255,240,215,.85)',0)}
  if(t>fell+.95){bub(P(t,fell+.95,.18),'*burp*',330,1240,230,g)}},
 // 6 — winter, cut in half
 (t,g)=>{const G=x.createLinearGradient(0,0,0,1050);G.addColorStop(0,'#2a3a7a');G.addColorStop(1,'#9fc3ee');x.fillStyle=G;x.fillRect(0,0,1080,1920);snow(g,60);for(const [X,k] of[[120,1],[960,.85],[610,.6]]){x.save();x.translate(X,1040);x.scale(k,k);for(let i=0;i<3;i++){x.beginPath();x.moveTo(-120+i*24,-i*100);x.lineTo(0,-170-i*100);x.lineTo(120-i*24,-i*100);x.closePath();x.fillStyle='#2f7d5a';x.fill();x.lineJoin='round';st(8);x.beginPath();x.moveTo(-44+i*4,-108-i*100);x.lineTo(0,-170-i*100);x.lineTo(44-i*4,-108-i*100);x.closePath();x.fillStyle=W;x.fill()}x.restore()}
  x.fillStyle='#f3f8ff';x.beginPath();x.moveTo(-20,1040);for(let i=0;i<8;i++)x.quadraticCurveTo(i*160+60,1040-30*((i%2)*2-1),i*160+140,1040);x.lineTo(1100,1930);x.lineTo(-20,1930);x.fill();st(8);x.fillStyle='#8a5b3c';x.fillRect(-20,1660,1120,300);x.beginPath();x.moveTo(-20,1660);x.lineTo(1100,1660);st(8);
  const X=lerp(-60,900,cl(t/2.55)),yy=v=>1370+Math.sin(v*.011)*90;x.lineCap='round';x.lineJoin='round';for(const [w,c] of[[172,INK],[156,'#b9cdea']]){x.beginPath();x.moveTo(-90,yy(-90));for(let v=-80;v<=X+20;v+=14)x.lineTo(v,yy(v));st(w,c)}
  for(let i=0;i<7;i++){const bx=170+i*140;if(bx>X+120){el(bx,yy(bx),20,15,'#c9283b',6);el(bx+14,yy(bx)-6,8,8,INK,0)}else crumbs(t,(bx-60)/960*2.55,bx,yy(bx),6,'#c9283b')}
  shrew(X,yy(X)+4,.72,g,{run:1,chew:1,full:1,open:1,rot:Math.cos(X*.011)*.28});
  mimi(560,900,.74,g,'scared',{look:[0,1]});x.save();x.translate(560,900);rr(-70,46,140,34,16,RED,7);rr(20,60,34,80,12,RED,7);x.restore();for(let i=0;i<3;i++)title(1,'',0,1)},
 // 7 — a tiny name for a big appetite
 (t,g)=>{const b=C[13]-S[7];bg('#ff7f9f','#7d2a78',g);burst(480,1080,g,'rgba(255,255,255,.1)');const gr=1+ease(P(t,b,1.7))*.42;
  pop(P(t,.05,.3),430,760,()=>{x.save();x.translate(430,740);x.rotate(-.03+Math.sin(t*3)*.012);rr(-310,-150,620,300,28,W);rr(-310,-150,620,96,28,'#3aa0ff');x.fillStyle='#3aa0ff';x.fillRect(-306,-90,612,40);T('HELLO my name is',0,-94,50);T('Miipʉvʉchi',0,22,98,INK);T('say: me-poo-vooch',0,104,42,'#6b7391',500);x.restore()});
  x.save();x.translate(430,1330);x.scale(gr,1/Math.sqrt(gr)*1.06);shrewF(0,0,1.02,g,{chew:t<b+1.6,full:1,big:1});x.restore();if(t>b)for(let i=0;i<5;i++)crumbs(t,b+.15+i*.3,430,1420,9);
  mimi(880,1440,.7,g,t>b?'shrug':'point',{look:[-1,-.2]})},
 // 8 — he found the camera. The bites reveal the opening shot.
 (t,g)=>{const w=C[14]-S[8],L=S[9]-S[8],s0=L-.92;const big=ease(P(t,.35,s0-.3));bg('#5a63c9','#2a2468',0);burst(540,1000,g,'rgba(255,255,255,.06)');shrewF(540,1060+big*60,.9+big*2.1,g,{big:1,open:t>s0-.25?.55+.45*Math.sin((t-s0)*24):0});
  if(t<s0+.1){mimi(860,1480+big*300,.74,g,t<1?'lean':'wow',{look:[-1,-1],tilt:t>.5?Math.sin(t*20)*.2:0});if(t>.6)tears(860,1480+big*300,g,3)}
  if(t>s0){const n=Math.floor((t-s0)/.8*15)+1,B=[[1040,300],[60,1700],[980,1500],[90,260],[540,1820],[1000,900],[60,980],[560,140],[800,520],[260,1380],[820,1240],[260,620],[560,980],[430,1500],[640,700]];x.save();x.beginPath();for(let i=0;i<Math.min(n,15);i++){const [X,Y]=B[i],r=(t-s0)>.8?1600:300;for(let j=0;j<7;j++){const a=j*.898+i;x.moveTo(X+Math.cos(a)*r*.62+r*.42,Y+Math.sin(a)*r*.62);x.arc(X+Math.cos(a)*r*.62,Y+Math.sin(a)*r*.62,r*.42,0,6.283)}x.moveTo(X+r*.7,Y);x.arc(X,Y,r*.7,0,6.283)}x.clip();const sv=MS;MS=null;sc[0](0,g-S[9]);MS=sv;x.restore()}}];
const hop=(t,...S)=>-S.reduce((a,s)=>a+Math.sin(cl((t-s)/.34)*Math.PI)*78,0);
function confetti2(t,cx,cy,n=26,v=900){if(t<0||t>1.6)return;for(let i=0;i<n;i++){const a=i*2.399,s=v*(.45+((i*37)%50)/90);x.save();x.translate(cx+Math.cos(a)*s*t,cy+Math.sin(a)*s*t+900*t*t);x.rotate(t*9+i);x.globalAlpha=cl(1.6-t);x.fillStyle=[YEL,'#ff9ac1','#7cf0c4','#fff','#3aa0ff'][i%5];x.fillRect(-13,-8,26,16);x.restore()}}
// the snack counter climbs through the whole video
function OVER(t,i,lt){const K=[[0,1],[2.1,19],[15.4,88],[17.5,97],[21.2,240],[S[6]+.2,241],[S[7]+.3,512],[S[8]+.1,733],[S[9]-.6,998],[S[9],999]];let j=0;while(j<K.length-2&&t>=K[j+1][0])j++;const n=Math.round(lerp(K[j][1],K[j+1][1],cl((t-K[j][0])/(K[j+1][0]-K[j][0])))),end=S[9]-t;if(end>.5)count(n)}
