const CAPS={y:372,skip:[9]};const PAN={1:'left',3:'up',4:'left',6:'left',8:'right'};
const at=(X,Y,k,f,r=0)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(k,k);f();x.restore()};
const hop=(t,...S)=>-S.reduce((a,s)=>a+Math.sin(cl((t-s)/.34)*Math.PI)*78,0);
const ZZ=[[0,-190],[26,-120],[-24,-62],[22,4],[-26,70],[18,124],[0,190]];
// ---------- the chip. h: 0 whole, -1 left half, 1 right half. m: face mood ----------
function chip(t,h=0,m='happy',o={}){x.save();if(h){x.beginPath();x.moveTo(h*260,-240);ZZ.forEach(([a,b],i)=>x.lineTo(a,i==0?-240:i==6?240:b));x.lineTo(h*260,240);x.closePath();x.clip()}
 for(let i=0;i<9;i++)for(const s of[-1,1]){rr(-152+i*34,s*170-14,20,28,4,'#ffc93c',5);rr(s*170-14,-152+i*34,28,20,4,'#ffc93c',5)}
 rr(-160,-160,320,320,26,'#1f8a6b');x.lineCap='round';for(let i=0;i<4;i++)for(const s of[-1,1]){const p=-120+i*80;for(const r of[0,1]){x.beginPath();r?(x.moveTo(p,s*150),x.lineTo(p+10,s*126)):(x.moveTo(s*150,p),x.lineTo(s*126,p+10));st(6,'#5fe0b0')}}
 rr(-112,-112,224,224,20,'#cfd8f0');rr(-96,-96,192,70,14,'rgba(255,255,255,.45)',0);
 const g=o.glow||0;if(g){x.save();x.globalAlpha=g;rr(-112,-112,224,224,20,'#ffe98a');x.restore()}
 const bl=t%2.6>2.48?.12:1;for(const s of[-1,1]){if(m=='x'){for(const d of[-1,1]){x.beginPath();x.moveTo(s*50-15,-12-15*d);x.lineTo(s*50+15,-12+15*d);st(9)}}else if(m=='wow'){el(s*50,-14,26,30,W,7);el(s*50,-12,11,13,INK,0)}else{el(s*50,-14,17,21*bl,INK,0);if(bl==1)el(s*50+6,-21,6,6,W,0)}el(s*82,24,14,8,'#ff9fb4',0)}
 if(m=='x'){x.beginPath();x.moveTo(-26,52);x.quadraticCurveTo(0,28,26,52);st(8)}else if(m=='wow')el(0,42,12,16,INK,0);else{x.beginPath();x.moveTo(-24,28);x.quadraticCurveTo(0,54,24,28);st(8)}
 x.restore();if(h){x.beginPath();ZZ.forEach(([a,b],i)=>{const B=i==0?-176:i==6?176:b;i?x.lineTo(a,B):x.moveTo(a,B)});x.lineJoin='round';st(9)}}
function zap(X,Y,r,t,c='#fff27a',n=5){for(let i=0;i<n;i++){const a=i/n*6.283+Math.floor(t*18)*1.7;x.beginPath();x.moveTo(X,Y);for(let j=1;j<4;j++)x.lineTo(X+Math.cos(a+(j%2?.3:-.3))*r*j/3,Y+Math.sin(a+(j%2?.3:-.3))*r*j/3);x.lineJoin='round';st(16);st(7,c)}}
function star(X,Y,r1,r2,n,rot,c,s=9){x.beginPath();for(let i=0;i<n*2;i++){const r=i%2?r2:r1,a=i*Math.PI/n+rot;x.lineTo(X+Math.cos(a)*r,Y+Math.sin(a)*r)}x.closePath();x.fillStyle=c;x.fill();x.lineJoin='round';if(s)st(s)}
function smoke(t,s,X,Y,n=7,c='rgba(230,232,250,.9)'){for(let i=0;i<n;i++){const q=t-s-i*.09;if(q>0&&q<1.3)el(X+Math.sin(i*2.1)*60*q+(i%3-1)*22,Y-q*190,20+q*42,18+q*38,c.replace('.9',String(.8*(1-q/1.3))),0)}}
function lab(g,al=0){const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,al?'#d8405f':'#3f6fd0');G.addColorStop(1,al?'#7a2a68':'#7a62d8');x.fillStyle=G;x.fillRect(0,0,1080,1920);for(let i=0;i<6;i++)for(let j=0;j<7;j++)rr(i*200-60+(j%2)*100,j*215-40,186,200,16,'rgba(255,255,255,.05)',0);
 rr(80,610,340,250,24,'#152050');x.save();x.beginPath();x.rect(90,620,320,230);x.clip();x.beginPath();for(let i=0;i<=32;i++)x.lineTo(90+i*10,740+Math.sin(i*.6+g*9)*(al?60:26)*Math.sin(i*.21+g));st(9,al?'#ff5d6e':'#58f0c0');x.restore();
 for(let i=0;i<4;i++)el(480,650+i*52,15,15,(Math.floor(g*5)+i)%4==0?YEL:'#23306e',6);
 rr(640,790,380,32,10,'#c98146');for(const [a,c] of[[700,'#ff6f91'],[800,'#58d6ff'],[900,'#9cf06c']]){rr(a-26,690,64,100,14,'rgba(255,255,255,.7)',7);rr(a-18,730+Math.sin(g*3+a)*4,48,52,9,c,0);rr(a-32,676,76,20,8,W,6)}
 x.fillStyle='#e9a868';x.beginPath();x.rect(-10,1490,1100,440);x.fill();st(8);for(let i=0;i<7;i++){x.beginPath();x.moveTo(i*190-40,1494);x.lineTo(i*250-240,1920);st(5,'rgba(120,70,30,.35)')}}
// ---- the bill ----
const usd=n=>'$'+Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
function bill(s,col=YEL,k=1){x.save();x.translate(540,212);x.scale(k,k);x.font='700 50px Poppins';const w=x.measureText(s).width,W2=w+300;rr(-W2/2,-46,W2,92,46,INK,0);T('COST TO FIX:',-W2/2+142,3,30,W);T(s,W2/2-w/2-32,3,50,col);x.restore()}
// ---- shared opening, also what the ending snaps back to ----
function opening(t,g){const e=1-Math.exp(-t*5),sk=Math.exp(-t*4)*22;cam(1.03+t*.03,430,1240,Math.sin(t*70)*sk,Math.cos(t*83)*sk);lab(g,Math.sin(g*9)>0?1:0);
 burst(400,1180,g,'rgba(255,255,255,.09)');const b=Math.abs(Math.sin(t*5))*Math.exp(-t*1.4)*60;
 el(400,1500,330,34,'rgba(60,30,20,.25)',0);
 at(400-70-e*70,1240-b,1.35,()=>chip(g,-1,'x'),-.05-e*.17+Math.sin(g*30)*.008);at(400+70+e*70,1240-b*.7,1.35,()=>chip(g,1,'x'),.05+e*.17+Math.sin(g*27)*.008);
 if(t<2.4&&(t<.7||Math.sin(t*22)>.2))zap(400,1210+Math.sin(t*9)*70,t<.4?250:120,g);if(t<.3)star(400,1230,420*(1-t/.3)+80,190*(1-t/.3)+30,11,t*4,'#fff6b8');
 smoke(t,.15,330,1090,9);smoke(t,.9,480,1100,9);for(let i=0;i<4;i++)crumbs(t,i*.12-.05,400,1200,10,['#ffc93c','#5fe0b0','#cfd8f0','#ffc93c'][i]);
 const no=t<1.15?Math.sin(t*19):0;mimi(858,1400,.88,g,t<1.15?'scared':t<2.7?'wow':'scared',{look:[t<1.15?no:-1,-.1],tilt:no*.3,hop:-Math.abs(Math.sin(t*15))*18*(t<1.8?1:.2)});tears(858,1400,g,t<1.4?4:3)}
// a light switch, the friendly kind
function sw(X,Y,k,on,t=0){at(X,Y,k,()=>{rr(-46,-66,92,132,20,on?'#fff3b0':'#c5cdec');rr(-22,-40,44,80,12,on?'#ffb300':'#6f7cb5',6);rr(-17,on?-35:3,34,32,8,W,5)})}
function virus(X,Y,k,t){at(X,Y,k,()=>{for(let i=0;i<10;i++){const a=i*.628+t*.6;limb([Math.cos(a)*80,Math.sin(a)*80,Math.cos(a)*95,Math.sin(a)*95,Math.cos(a)*105,Math.sin(a)*105,Math.cos(a)*118,Math.sin(a)*118],10,'#58c96a');el(Math.cos(a)*124,Math.sin(a)*124,15,15,'#ff7fa5',6)}el(0,0,92,92,'#7be08a');face(0,-12,.95,'happy',t);})}
function droplet(X,Y,k,t){at(X,Y,k,()=>{const w=Math.sin(t*14)*.05;x.scale(1+w,1-w);el(0,0,60,60,'#c9d3ea');el(-20,-22,18,12,W,0,-.6);x.beginPath();x.arc(0,0,44,.5,1.9);st(7,'#8f9cc4')})}
// feelings drawn around Mimi: tears flying off a shaking head, nervous sweat
function tears(X,Y,t,n=4){for(let i=0;i<n;i++)for(const d of[-1,1]){const q=(t*1.5+i/n+(d>0?.12:0))%1;x.save();x.globalAlpha=cl((1-q)*3);drop(X+d*(95+q*150),Y-60-Math.sin(q*3.14)*90+q*150,1.15);x.restore()}}
function sweat(X,Y,t,n=3){for(let i=0;i<n;i++){const q=(t*.9+i/n)%1;x.save();x.globalAlpha=cl((1-q)*3)*cl(q*8);drop(X+(i%2?1:-1)*(120+i*14),Y-120+q*130,1.1);x.restore()}}
const sc=[
 (t,g)=>opening(t,g),
 // 1 — the overconfident plan
 (t,g)=>{bg('#ffb03a','#ff5f7e',0);burst(540,1100,g,'rgba(255,255,255,.14)');const u=ease(P(t,.12,.4));
  x.save();x.translate(360,960);x.rotate(-.04+Math.sin(t*3)*.012);const H=560*u;rr(-280,-280,560,H,16,'#2b62d9');x.save();x.beginPath();x.rect(-276,-276,552,Math.max(0,H-8));x.clip();for(let i=-6;i<7;i++){x.beginPath();x.moveTo(i*46,-280);x.lineTo(i*46,290);x.moveTo(-280,i*46);x.lineTo(280,i*46);st(2,'rgba(255,255,255,.22)')}T('MY PLAN',0,-218,70);
  const L=[['1. GET SQUARE',-110],['2. ADD LIGHTNING',-10],['3. DONE!',90]];L.forEach(([s,y],i)=>{const q=P(t,.4+i*.32,.2);pop(q,0,y,()=>T(s,0,y,50,i==2?YEL:W))});at(0,200,.34,()=>chip(g));x.restore();rr(-300,-296+H,600,34,17,W);x.restore();
  mimi(790,1270+hop(t,1.45),1.02,g,t<1.35?'point':'proud',{look:[t>.75?Math.sin(t*7):-.8,-.2]});sweat(790,1270,g);
  const hz=Math.sin(t*9)*.35;at(240,1450,1.1,()=>{rr(-14,-20,28,190,12,'#c98146');rr(-80,-70,160,70,16,'#8a99cf')},hz);at(470,1500,1,()=>{rr(-46,-60,92,130,16,W);rr(-46,-20,92,44,4,RED,6);T('GLUE',0,3,32);rr(-14,-96,28,40,8,YEL,6)},-.08)},
 // 2 — inside: a city of switches, then a neighbour the same size
 (t,g)=>{const b=C[4]-S[2],z=ease(P(t,0,.85));
  if(t<b){const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#0c1440');G.addColorStop(1,'#3a2f9a');x.fillStyle=G;x.fillRect(0,0,1080,1920);
   // rows of switches racing towards us
   const n=13,sp=t*1.5;for(let r=n;r>=0;r--){const d=(r+1-(sp%1))*.62+.42,k=1/d,Y=690+430*k,row=r+Math.floor(sp);if(Y>2100)continue;const al=cl((7.2-d)/3);x.globalAlpha=al;for(let c=-7;c<=7;c++){const X=540+(c+(row%2)*.5)*235*k;if(X<-120||X>1200)continue;if(Math.abs(c+(row%2)*.5)<.9&&d<1.3)continue;sw(X,Y,k*.92,Math.sin(row*7.3+c*3.1+Math.floor(g*7+c)*2.4)>0)}x.globalAlpha=1}
   for(let i=0;i<10;i++){const q=(t*1.3+i*.37)%1,sd=i%2?1:-1;x.beginPath();x.moveTo(540+sd*(60+q*q*500),720+q*q*900);x.lineTo(540+sd*(80+q*q*640),740+q*q*1100);st(4+q*8,'rgba(88,240,192,.8)')}
   const cnt=208e9*Math.pow(ease(P(t,.95,1.35)),2);if(t>.92){const s=Math.round(cnt).toString().replace(/\B(?=(\d{3})+$)/g,',');pop(P(t,.92,.2),540,560,()=>{x.save();x.translate(540,560);const k=t>2.3?1+.12*Math.exp(-(t-2.3)*8):1;x.scale(k,k);rr(-455,-78,910,156,40,W);T(s,0,6,104,t>2.3?RED:INK);x.restore()})}
   at(540,1500,1,()=>mimi(0,hop(t,1,1.7)*.5,.82,g,t<1?'lean':'wow',{look:[Math.sin(t*3),-.6]}));
   if(t<.55){const k=1+Math.pow(t/.55,2)*9;x.save();x.globalAlpha=cl((.55-t)*6);at(540,1100,k*1.5,()=>chip(g));x.restore()}
  }else{const q=t-b;bg('#38c7b4','#0f6a86',g);burst(540,1120,g,'rgba(255,255,255,.09)');const a=back(P(q,.05,.35));at(300,1010,2.1*a,()=>{x.rotate(Math.sin(q*5)*.04);sw(0,0,1,Math.sin(q*9)>0)});const v=back(P(q,.62,.35));at(760,1010+hop(q,1.35)*.5,1.12*v,()=>virus(0,0,1,g));
   if(q>1.05)pop(P(q,1.05,.2),540,760,()=>{x.save();x.translate(540,740);x.rotate(-.04);rr(-250,-60,500,120,30,YEL);T('SAME SIZE!',0,5,78,INK);x.restore()});
   T('SWITCH PART',300,1205,40,W);if(q>.8)T('TINY VIRUS',760,1205,40,W);
   mimi(540,1500,.86,g,q<.65?'point':'scared',{look:[q<.65?-.7:.8,-1]})}},
 // 3 — fishing for light in space
 (t,g)=>{const b=C[6]-S[3];const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#070a2a');G.addColorStop(.6,'#2b1a6e');G.addColorStop(1,'#7a2f9a');x.fillStyle=G;x.fillRect(0,0,1080,1920);
  for(let i=0;i<70;i++){const y=(i*211+g*(20+i%3*30))%1920,r=2+i%4+Math.sin(g*5+i)*1.4;el((i*379)%1080,y,Math.max(1,r),Math.max(1,r),'#fff',0)}
  if(t<b){// too-fat pencil versus the tiny square
   at(430,1180,1.5,()=>chip(g,0,t>1.05?'wow':'happy'));const pq=ease(P(t,.15,.5)),wob=Math.sin(t*24)*8*(t>.7&&t<1.6?1:0),br=t>1.75;at(lerp(1200,500,pq)+wob,lerp(500,1130,pq),1,()=>{x.rotate(.72);if(br){x.rotate(P(t,1.75,.4)*1.6);x.translate(P(t,1.75,.6)*240,-P(t,1.75,.6)*160)}rr(-46,-620,92,480,8,YEL);rr(-46,-690,92,80,20,'#ff8fae');x.beginPath();x.moveTo(-46,-140);x.lineTo(0,0);x.lineTo(46,-140);x.closePath();x.fillStyle='#ffe3b8';x.fill();x.lineJoin='round';st(8);x.beginPath();x.moveTo(-15,-46);x.lineTo(0,0);x.lineTo(15,-46);x.closePath();x.fillStyle=INK;x.fill()});
   if(t>.7){x.beginPath();for(let i=0;i<=Math.min(40,(t-.7)*42);i++)x.lineTo(500+Math.sin(i*1.3)*90-i*3,1130+Math.cos(i*.9)*90);st(26,INK)}
   if(br){crumbs(t,1.75,520,1100,14,YEL);pop(P(t,1.75,.18),430,760,()=>{x.save();x.translate(430,760);x.rotate(-.08);rr(-250,-64,500,128,30,RED);T('TOO BIG!',0,5,92);x.restore()})}
   mimi(880,1500,.8,g,t<1.75?'think':'shrug',{look:[-.9,-.5]})
  }else{const q=t-b;el(140,1720,520,360,'#5e4bd0');for(const [a,c,r] of[[60,1520,50],[300,1560,34],[-20,1640,40]])el(a,c,r,r*.6,'#4936b4',6);
   // rays from a star, one gets netted
   const SX=860,SY=700;el(SX,SY,190+Math.sin(g*8)*10,190+Math.sin(g*8)*10,'rgba(190,120,255,.25)',0);star(SX,SY,150,112,14,g*.6,'#d9a8ff');el(SX,SY,92,92,'#f6e6ff',0);face(SX,SY-10,.85,'happy',g);
   for(let i=0;i<6;i++){const a=2.0+i*.22,ph=(q*1.4+i*.31)%1;x.beginPath();for(let j=0;j<16;j++){const d=170+ph*620+j*9,w=Math.sin(j*1.1)*16;x.lineTo(SX+Math.cos(a)*d-Math.sin(a)*w,SY+Math.sin(a)*d+Math.cos(a)*w)}x.lineCap='round';st(18);st(8,'#e2a6ff')}
   const fx_=lerp(-120,390,ease(P(q,0,.5))),fy=1240+Math.sin(q*3)*30,sg=Math.sin(cl(q/.9)*3.14);at(fx_+130,fy-110,1,()=>{x.rotate(-.7+sg*1.1);limb([0,60,0,0,0,-100,0,-190],16,'#c98146');const c=q>.85;x.beginPath();x.moveTo(-84,-270);x.quadraticCurveTo(-60,-440,20,-430);x.quadraticCurveTo(80,-400,84,-270);x.closePath();x.fillStyle=c?'rgba(226,166,255,.75)':'rgba(255,255,255,.35)';x.fill();st(7);el(0,-270,88,26,'rgba(255,255,255,.25)',9);if(c)star(4,-345,46+Math.sin(g*20)*8,24,8,g*3,'#fff',6)});
   mimi(fx_,fy,.92,g,q<.8?'lean':'cheer',{look:[.8,-.8],tilt:Math.sin(q*2)*.2});at(fx_,fy-50,.92,()=>{el(0,-20,250,262,'rgba(190,230,255,.16)',9);x.beginPath();x.arc(0,-20,215,3.6,4.4);st(14,'rgba(255,255,255,.75)')})}},
 // 4 — the tin and the laser
 (t,g)=>{const f=C[8]-S[4],w=C[9]-S[4]-.36,q=t-w,sk=t>w?16*Math.exp(-q*2)+5:t>f?5:0;cam(t>w?1.05:1,540,1000,Math.sin(t*91)*sk,Math.cos(t*77)*sk);const G=x.createLinearGradient(0,0,1080,1920);G.addColorStop(0,'#26305f');G.addColorStop(1,'#141a3c');x.fillStyle=G;x.fillRect(0,0,1080,1920);
  for(let i=0;i<8;i++){rr(-20,470+i*190,1120,150,18,'rgba(255,255,255,.04)',0);el(36,545+i*190,9,9,'#4a578f',4);el(1044,545+i*190,9,9,'#4a578f',4)}
  const HX=470,HY=1130;rr(HX-110,470,220,130,26,'#8a99cf');rr(HX-44,590,88,54,10,'#5d6b9e');T('MELTED TIN',HX,535,32,INK);
  // laser cannon
  const kick=t>f?Math.sin(t*60)*8:0;at(925+kick,HY,1,()=>{rr(-60,-90,230,180,30,RED);rr(-130,-46,90,92,14,'#ffb3bb');rr(-160,-30,44,60,8,W);T('LASER',62,0,38)});
  const hit=(s,big)=>{const e=t-s;if(e<0||e>.42)return;x.beginPath();x.moveTo(820,HY);x.lineTo(HX,HY);x.lineCap='round';st(44*(1-e/.42),'rgba(255,90,110,.6)');st(18*(1-e/.42),W);star(HX,HY,big*(.5+e*2),big*.5*(.5+e*2),12,e*5,e<.1?W:'#d58bff',8);for(let i=0;i<8;i++){const a=i*.785;el(HX+Math.cos(a)*e*900,HY+Math.sin(a)*e*900,12*(1-e*2)+4,12*(1-e*2)+4,'#e2a6ff',5)}};
  if(t<f){for(const s of[.35,1.25,2.2]){const e=t-s;if(e>-.1&&e<.5)droplet(HX,lerp(640,HY,Math.pow(cl(e/.5),1.6)),1.05,g);hit(s+.5,150)}
   mimi(230,1500+hop(t,.86,1.76,2.71),.86,g,t<.85?'lean':t<2.2?'wow':'cheer',{look:[.8,-.7]})
  }else{const r=t-f;if(t<w+.3)for(let i=0;i<9;i++){const p=(r*4+i/9)%1;droplet(HX,640+p*(HY-640),.5+.2*(i%2),g+i)}
   x.beginPath();x.moveTo(820,HY);x.lineTo(HX,HY);x.lineCap='round';st((50+Math.sin(t*90)*16)*(t>w+.5?0.001:1),'rgba(255,90,110,.6)');if(t<w+.5)st(20,W);const R=(170+Math.sin(t*70)*34+(t>w?q*1500:0))*(t>w?Math.pow(1-cl(q/.5),.6)+.001:1);star(HX,HY,R,R*.6,14,t*9,'#b45cff');star(HX,HY,R*.66,R*.4,12,-t*11,'#f3d8ff',0);el(HX,HY,R*.3,R*.3,W,0);
   if(t<w){mimi(230,1500,.86,g,'scared',{look:[.8,-.7]});const n=Math.floor(50000*ease(P(r,.05,.9)));pop(P(r,.02,.2),620,1420,()=>{rr(390,1350,640,130,36,YEL);T(n.toString().replace(/\B(?=(\d{3})+$)/g,',')+' / SECOND',710,1418,58,INK)})}
   else{// blasted out through the roof, getting smaller and smaller
    const hx=730,hy=850;if(q>.1){const hr=back(P(q,.1,.2));star(hx,hy,270*hr,190*hr,11,.3,'#0b1030',11);for(let i=0;i<16;i++)el(hx+Math.sin(i*2.3)*140*hr,hy+Math.cos(i*1.7)*130*hr,4,4,W,0)}
    const u=ease(cl(q/.4)),far=cl((q-.3)/1.15),k=lerp(.9,.62,u)*(1-far*.86),X=lerp(230,hx,u)+Math.sin(q*5)*18*far,Y=lerp(1420,hy+20,u)-far*22;if(q<.45)for(let i=1;i<7;i++){const v=ease(cl((q-i*.03)/.4));el(lerp(230,hx,v),lerp(1420,hy+20,v),44-i*5,40-i*5,'rgba(230,232,250,.4)',0)}
    if(far<.97){x.save();x.translate(X,Y);x.rotate(q*9);x.scale(k,k);mimi(0,60,1,g,'wow',{look:[0,0]});x.restore()}else star(hx,hy-22,86*(1-cl((q-1.42)/.5))+.01,20*(1-cl((q-1.42)/.5))+.01,4,q*3,'#fff',0);
    crumbs(t,w+.1,hx,hy,14,'#4a578f');if(t>w+.36&&far<.97)at(300,hy-10+Math.sin(t*9)*6,1-far*.4,()=>T('aaaaaah!',0,0,92),-.12)}}},
 // 5 — hotter than the sun, then the price tag
 (t,g)=>{const b=C[11]-S[5];if(t<b-.08){bg('#ff9b3d','#c22a5a',g);const Y=1050;burst(330,Y,g,'rgba(255,255,255,.1)');
   at(320,Y,1,()=>{star(0,0,250,196,16,g*.5,'#ffb92e');el(0,0,186,186,'#ffd95a');face(0,-30,1.7,t<.75?'happy':'shock',g);const fn=Math.sin(t*22)*.5;if(t>.9)at(210,90,1,()=>{x.rotate(fn);x.beginPath();x.moveTo(0,60);x.arc(0,60,150,-2.3,-.85);x.closePath();x.fillStyle='#7fe0ff';x.fill();x.lineJoin='round';st(8);limb([0,60,0,80,0,110,0,130],14,'#c98146')});if(t>.7)for(let i=0;i<3;i++){const q=(t*1.3+i*.33)%1;drop(-110+i*100,-120+q*150,1.1)}});
   const k=ease(P(t,.3,1.2));at(810,Y-40,.7+k*.75,()=>{star(0,0,150+Math.sin(t*50)*14,92,14,t*7,'#b45cff');star(0,0,104,62,12,-t*9,'#f3d8ff',0);el(0,0,44,44,W,0)});
   T('SUN’S SURFACE',320,1370,42);T('about 5,500°C',320,1424,46,'#ffe98a');T('TIN SPARK',810,1370,42);T('about 500,000°C',810,1424,46,'#ffe98a');
   const fl=Math.pow(cl((t-.14)/.2),2),my5=lerp(-300,1660,fl);mimi(560,my5,.7,g,t<.34?'wow':t<.9?'scared':'shrug',{look:[t<.9?-.6:.7,-1],sq:t>.34&&t<.62?.3*-Math.sin((t-.34)/.28*Math.PI):0});if(t<.34)return;if(t<.8)for(let i=0;i<6;i++){const z=(t-.34)/.46;el(560+(i-2.5)*60*(1+z),1850-z*26,(1-z)*34+1,(1-z)*26+1,'rgba(255,240,215,.85)',0)}for(const [a,c,r] of[[-90,-60,30],[70,-90,24],[30,60,20],[-40,150,26]])el(560+a*.7,1660+c*.7,r,r*.7,'rgba(45,35,50,.55)',0);smoke(t%1.2,0,520,1500,4);smoke(t%1.2,.2,600,1500,4)
  }else{const q=t-b+.08;const mz=q>1.55?.16*Math.exp(-(q-1.55)*1.1):0;cam(1+mz,540,1450,Math.sin(q*80)*mz*70,0);bg('#3b56c9','#1d1d63',g);burst(540,1050,g,'rgba(255,255,255,.07)');const d=(1-back(P(q,0,.35)))*-900;x.save();x.translate(0,d);
   rr(70,760,880,520,40,'#eef2ff');rr(70,1180,880,100,24,'#3a55b8');rr(120,820,300,300,30,'#1a2352');at(270,970,.8,()=>{star(0,0,140,92,12,g*6,'#b45cff');el(0,0,50,50,W,0)});rr(460,820,440,130,20,'#cbd6f7');for(let i=0;i<6;i++)el(500+i*72,885,20,20,(Math.floor(g*8)+i)%3?'#8a99cf':[RED,YEL,'#58f0c0'][i%3],6);for(let i=0;i<3;i++)rr(460+i*152,980,136,140,16,'#a9b8e8');for(const X of[170,400,640,850])el(X,1296,44,44,INK,0),el(X,1296,17,17,'#8a99cf',0);limb([950,900,1040,900,1040,1100,1010,1180],24,'#8a99cf');x.restore();
   if(q>.35)smoke(q%1.3,0,820,760,5);
   const s=1.2,p=back(P(q,s-.2,.3)),sw_=Math.sin((q-s)*7)*.16*Math.exp(-(q-s)*1.2);if(p>0)at(590,1010,p,()=>{x.rotate(sw_-.05);x.beginPath();x.moveTo(0,-140);x.lineTo(0,-30);st(10,'#ffe6b0');x.beginPath();x.moveTo(-60,-30);x.lineTo(60,-30);x.lineTo(400,50);x.lineTo(400,230);x.lineTo(-400,230);x.lineTo(-400,50);x.closePath();x.fillStyle=RED;x.fill();x.lineJoin='round';st(10);T('$250,000,000',0,140,106)});
   mimi(540,1560+hop(q,s,1.6),.86,g,q<s?'think':q<2.1?'wow':'scared',{look:[0,-1],tilt:q>1.6?Math.sin(q*22)*.12:0});if(q>1.5)tears(540,1560,g,4)}},
 // 6 — one shop, one island
 (t,g)=>{const b=C[13]-S[6];if(t<b-.06){bg('#ff86b0','#7a3bc4',g);burst(540,1150,g,'rgba(255,255,255,.1)');at(560,1590,1,()=>{const R=560;el(0,0,R,R,'#4fb0ff',10);x.save();x.beginPath();x.arc(0,0,R-5,0,7);x.clip();for(const [a,c,r1,r2] of[[-330,-250,190,120],[260,-330,240,110],[60,130,260,180],[-420,130,120,140]])el(a+Math.sin(g*.6)*30,c,r1,r2,'#6fd07a',7,.3);x.restore()});
   const k=back(P(t,.08,.3));at(600,1080,k,()=>{rr(-210,-190,420,240,14,'#fff1dc');rr(-60,-90,120,140,12,'#8a5b3c');for(const s of[-1,1])rr(s*140-42,-90,84,80,10,'#8fdcff',7);for(let i=0;i<6;i++){x.beginPath();x.moveTo(-228+i*76,-250);x.lineTo(-152+i*76,-250);x.lineTo(-152+i*76,-180);x.arc(-190+i*76,-180,38,0,3.1416);x.closePath();x.fillStyle=i%2?W:RED;x.fill();st(7)}rr(-250,-370,500,112,24,YEL);T('EUV MACHINES',0,-312,58,INK)});
   if(t>.75)pop(P(t,.75,.2),900,960,()=>{star(900,960,122,98,14,.1,RED);T('ONLY',900,938,42);T('ONE',900,984,54)});
   // the queue, all of them wanting in
   for(let i=0;i<4;i++){const X=60+i*100,h=Math.abs(Math.sin(t*8+i*1.3))*16;at(X,1120+(3-i)*22-h,.62,()=>{el(0,60,52,70,['#58d6ff','#9cf06c','#ffb03a','#d9a8ff'][i]);el(0,-40,56,54,['#58d6ff','#9cf06c','#ffb03a','#d9a8ff'][i]);face(0,-48,.7,i%2?'happy':'sad',g+i)})}
   mimi(230,1560,.78,g,'point',{look:[.8,-.8]})
  }else{const q=t-b+.06;const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#5cc8ff');G.addColorStop(.55,'#c9f1ff');G.addColorStop(.56,'#1f86d6');G.addColorStop(1,'#0d4a9a');x.fillStyle=G;x.fillRect(0,0,1080,1920);for(let i=0;i<9;i++){const Y=1140+i*86;x.beginPath();for(let j=0;j<=12;j++)x.lineTo(j*96-20,Y+Math.sin(j*1.2+g*3+i)*12);st(6,'rgba(255,255,255,.35)')}for(const [a,c,s] of[[180,640,1],[840,560,.8]])for(const [u,v,r] of[[-60,10,46],[0,-14,62],[64,8,48]])el(((a+g*14)%1200)+u*s,c+v*s,r*s,r*.75*s,W,0);
   el(500,1310,410,120,'#f3d08b');el(500,1286,380,100,'#5fc46b');for(const [X,h] of[[250,200],[340,270]]){x.beginPath();x.moveTo(X-120,1270);x.lineTo(X,1270-h);x.lineTo(X+120,1270);x.closePath();x.fillStyle='#3f9a56';x.fill();x.lineJoin='round';st(8)}
   rr(440,1080,330,200,14,'#eef2ff');for(let i=0;i<3;i++){rr(464+i*100,1020,64,70,8,'#8a99cf');smoke((g+i*.4)%1.2,0,496+i*100,1000,4)}rr(470,1130,270,64,12,INK,0);T('TAIWAN',605,1164,48,YEL);
   // ten chips fly out, nine land in one pile
   for(let i=0;i<10;i++){const s=.35+i*.13,e=cl((q-s)/.4);if(e<=0)continue;const one=i==9,X1=one?930:150+(i%5)*150,Y1=one?800:640+Math.floor(i/5)*180;at(lerp(605,X1,e),lerp(1080,Y1,e)-Math.sin(e*3.14)*160,.36*(1+.2*Math.sin(e*3.14)),()=>{x.rotate((1-e)*9);chip(g+i,0,one?'wow':'happy',{glow:one?0:.65})})}
   if(q>1.9)pop(P(q,1.9,.2),450,960,()=>{rr(130,905,660,104,30,YEL);T('MORE THAN 9 OUT OF 10',460,960,50,INK)});
   mimi(850,1530,.84,g,q<1.9?'wow':'cheer',{look:[-.8,-.8]})}},
 // 7 — everything is plugged into this square
 (t,g)=>{bg('#2b2f9e','#0d0f3f',g);burst(540,1060,g,'rgba(255,233,138,.12)');const IC=[[200,680,'phone'],[540,590,'rocket'],[880,680,'game'],[165,1060,'car'],[915,1060,'robot'],[220,1420,'tv'],[860,1420,'med']];
  IC.forEach(([X,Y,n],i)=>{const s=.12+i*.17,on=t>s+.12,q=P(t,s,.2);x.beginPath();x.moveTo(540,1060);x.quadraticCurveTo((540+X)/2+(i%2?70:-70),(1060+Y)/2,lerp(540,X,q),lerp(1060,Y,q));x.lineCap='round';st(24);st(11,on?YEL:'#6b7391');if(on)for(let j=0;j<2;j++){const u=(g*1.5+j*.5+i*.2)%1,mx=(540+X)/2+(i%2?70:-70),my=(1060+Y)/2;el((1-u)*(1-u)*540+2*u*(1-u)*mx+u*u*X,(1-u)*(1-u)*1060+2*u*(1-u)*my+u*u*Y,12,12,W,4)}
   pop(P(t,s,.25),X,Y,()=>{x.save();x.translate(X,Y+Math.sin(g*3+i)*8);el(0,0,122,122,on?'#fff3b0':'#8a93c9',9);
   if(n=='phone'){rr(-42,-76,84,152,18,INK,0);rr(-33,-58,66,108,6,'#58d6ff',0);el(0,62,7,7,W,0)}
   if(n=='rocket'){x.beginPath();x.moveTo(-30,40);x.lineTo(-66,72);x.lineTo(-30,64);x.moveTo(30,40);x.lineTo(66,72);x.lineTo(30,64);x.fillStyle=RED;x.fill();st(6);x.beginPath();x.moveTo(0,-92);x.quadraticCurveTo(50,-30,32,62);x.lineTo(-32,62);x.quadraticCurveTo(-50,-30,0,-92);x.closePath();x.fillStyle=W;x.fill();st(8);el(0,-16,17,17,BLU,6);x.beginPath();x.moveTo(-18,68);x.lineTo(0,96+Math.sin(g*40)*8);x.lineTo(18,68);x.closePath();x.fillStyle='#ffb300';x.fill();st(5)}
   if(n=='game'){rr(-84,-42,168,88,42,'#8a5cff');rr(-58,-8,40,14,3,W,0);rr(-45,-21,14,40,3,W,0);el(34,8,11,11,RED,0);el(56,-12,11,11,YEL,0)}
   if(n=='car'){x.beginPath();x.moveTo(-46,-4);x.lineTo(-26,-46);x.lineTo(30,-46);x.lineTo(54,-4);x.closePath();x.fillStyle='#bfeaff';x.fill();st(8);rr(-86,-8,172,50,18,RED);for(const s of[-46,46])el(s,42,21,21,INK,0),el(s,42,8,8,W,0)}
   if(n=='robot'){limb([0,-58,0,-66,0,-74,0,-84],6,'#8a99cf');el(0,-88,9,9,RED,5);rr(-60,-56,120,100,22,'#8fdcff');face(0,-14,.8,'happy',g,{gap:30});rr(-34,50,68,24,8,'#8a99cf',6)}
   if(n=='tv'){rr(-82,-58,164,104,14,INK,0);rr(-70,-46,140,80,6,'#58f0c0',0);x.beginPath();x.moveTo(-18,-26);x.lineTo(26,-6);x.lineTo(-18,14);x.closePath();x.fillStyle=W;x.fill();rr(-40,54,80,14,6,INK,0)}
   if(n=='med'){rr(-60,-50,120,104,20,W);rr(-14,-36,28,76,4,RED,0);rr(-38,-12,76,28,4,RED,0)}
   x.restore()})});
  const pu=1+.05*Math.sin(t*12);el(540,1060,250*pu,250*pu,'rgba(255,233,138,.25)',0);at(540,1060,.95*pu,()=>chip(g,0,t>1.4?'wow':'happy',{glow:.25+.2*Math.sin(t*12)}));mimi(540,1560,.86,g,t<1?'think':'cheer',{look:[0,-1]})},
 // 8 — tape. Then the tape gives up and we are back at the start
 (t,g)=>{const L=S[9]-S[8],sn=L-.12;if(t>=sn){const sv=MS;MS=null;opening(0.001,g);MS=sv;return}const str=P(t,C[15]+CD[15]-S[8]+.05,.55);cam(1+ease(P(t,1.9,.8))*.12,430,1240,Math.sin(t*80)*str*7,0);lab(g);el(400,1500,330,34,'rgba(60,30,20,.25)',0);
  const cl_=ease(P(t,.1,.35)),gp=lerp(150,16,cl_)+str*26,sh2=Math.sin(t*90)*str*5;at(400-gp+sh2,1240,1.35,()=>chip(g,-1,t<.45?'x':str>0?'wow':'happy'),-.16*(1-cl_)-.04*str);at(400+gp-sh2,1240,1.35,()=>chip(g,1,t<.45?'x':str>0?'wow':'happy'),.16*(1-cl_)+.04*str);
  [[-120,.55,-.09],[105,.95,.12],[0,1.35,-.05]].forEach(([dy,s,r],i)=>{const p=ease(P(t,s,.22));if(p<=0)return;at(400,1240+dy,1,()=>{x.rotate(r);const w=520*p;x.beginPath();x.moveTo(-260,-34);x.lineTo(-260+w,-34);for(let j=0;j<4;j++)x.lineTo(-260+w+(j%2?0:12),-34+j*22.6);x.lineTo(-260,34);for(let j=3;j>=0;j--)x.lineTo(-260+(j%2?0:-12),-34+j*22.6);x.closePath();x.fillStyle='rgba(255,214,120,.92)';x.fill();x.lineJoin='round';st(8);if(str>0&&i<2)for(let j=0;j<4;j++){x.beginPath();x.moveTo(-14+j*8,-34+j*18);x.lineTo(-6+j*8-(j%2?16:0),-22+j*18);st(5)}})});
  mimi(858,1400,.88,g,t<.85?'':str>0?'scared':'proud',{look:[-1,-.1]});if(t<1.7)at(720,1430+Math.sin(t*16)*20,1,()=>{el(0,0,56,56,'#ffd678');el(0,0,25,25,W,8)});
  if(str>0)pop(P(str,0,.3),400,860,()=>{x.save();x.translate(400,880);x.rotate(-.06+Math.sin(t*60)*.02);T('creeeak',0,0,84,W);x.restore()})}];
function OVER(t,i,lt){const m=C[11]+.95;let n=30000,s,k=1;if(i==8&&S[9]-t>.12){const q=lt-1.35;s=q>0?'$2 (TAPE)':usd(250030000);k=q>0?1+.25*Math.exp(-q*8):1;return bill(s,q>0?'#7cf0a4':'#ff8a95',k)}if(t>m&&i<8){n=lerp(30000,250030000,ease(cl((t-m)/1)));k=1+.06*Math.abs(Math.sin((t-m)*20))*(t-m<1?1:0)}if(i==0)k=1+.35*Math.exp(-lt*7);bill(usd(n),n>30000?'#ff8a95':YEL,k)}
