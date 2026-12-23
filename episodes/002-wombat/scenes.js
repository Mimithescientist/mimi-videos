// ---------- characters and props ----------
const PAN={2:'left',4:'left',5:'up',6:'left'};
function wombat(cx,cy,k,t,m='',o={}){const br=Math.sin(t*2.8)*.014;x.save();x.translate(cx,cy);x.scale(k*(o.sx||1)*(1-br),k*(o.sy||1)*(1+br));x.rotate(o.rot||0);const F=o.F||'#a98468',D=o.D||'#83614a',B=o.B||'#c4a287';
 for(const s of[-1,1]){const tap=o.tap&&s>0?Math.max(0,Math.sin(t*9))*-16:0;el(s*85,225+tap,54,31,D);for(let i=-1;i<2;i++){x.beginPath();x.moveTo(s*85+i*18,228+tap);x.lineTo(s*85+i*18,244+tap);st(5)}}
 el(0,90,195,165,F);x.save();x.beginPath();x.ellipse(0,90,191,161,0,0,7);x.clip();el(-60,250,230,90,'rgba(70,40,25,.18)',0);x.restore();
 if(o.back){const j=o.jig||0;for(const s of[-1,1])el(s*95,-88,38,42,F);el(0,-40,150,110,F,0);const C=o.C||'#c4a287';el(-66,140+j,92,84,C,0);el(66,140-j,92,84,C,0);el(0,140,40,70,C,0);x.lineCap='round';x.beginPath();x.moveTo(0,84);x.quadraticCurveTo(6,150,0,206);st(9);for(const s of[-1,1]){x.beginPath();x.arc(s*66,140+s*-j,84,s>0?.35:2.1,s>0?1.05:2.8);st(6,'rgba(90,60,45,.45)')}x.save();x.translate(0,66);x.rotate(Math.sin(t*13)*.22);el(0,0,27,21,D,7);x.restore();x.restore();return}
 el(0,125,120,100,B,0);const g=o.up?1:0;for(const s of[-1,1]){const w=g*Math.sin(t*15+s)*22,hx=s*(g?232:142),hy=g?-62+w:150+Math.sin(t*2.8+s)*4;limb([s*140,70,s*(g?214:172),g?96:95,s*(g?238:178),g?20:125,hx,hy],44,F);for(let i=-1;i<2;i++){x.beginPath();x.moveTo(hx+i*11,hy-(g?20:-10));x.lineTo(hx+i*11,hy-(g?9:-20));st(4)}}
 const lk=o.look||[0,0],hr=(o.tilt||0)+Math.sin(t*1.7)*.022,hb=Math.sin(t*2.8+.7)*4;x.save();x.translate(0,40);x.rotate(hr);x.translate(lk[0]*7,-40+hb);
 for(const s of[-1,1]){const f=Math.max(0,Math.sin(t*2.3+s*1.7)-.9)*4*s;x.save();x.translate(s*100,-125);x.rotate(f);el(s*10,-25,40,46,F);el(s*10,-21,20,25,'#e0a899',0);x.restore()}
 el(0,-60,168,135,F);for(let i=-1;i<2;i++)limb([i*12,-186,i*16,-200,i*22+hr*60,-208,i*30+hr*140+Math.sin(t*4+i)*4,-214],8,D);const nx=lk[0]*16,ny=lk[1]*8;el(nx,-14+ny,62,46,'#4a342b',8);el(nx-16,-26+ny,14,9,'rgba(255,255,255,.5)',0);
 if(o.smug){for(const s of[-1,1]){el(s*92+nx*.7,-78,20,23,INK,0);el(s*92+6+nx*.7,-86,7,7,W,0);x.beginPath();x.rect(s*92-28+nx*.7,-108,56,22);x.fillStyle=F;x.fill();x.beginPath();x.moveTo(s*92-28+nx*.7,-86);x.lineTo(s*92+28+nx*.7,-86);st(8)}const e=Math.max(0,Math.sin(t*6))*10;x.beginPath();x.moveTo(64+nx*.7,-122-e);x.lineTo(118+nx*.7,-128-e);st(9,D)}else{x.save();x.translate(nx*.8,-78+ny);face(0,0,1,m,t,{gap:92,nomouth:1});x.restore()}
 if(m=='shock')el(nx,54,16,20,'#5a2330',6);else if(o.smug){x.beginPath();x.moveTo(nx-20,50);x.quadraticCurveTo(nx+14,62,nx+34,38);st(7)}else{x.beginPath();x.moveTo(nx-28,44);x.quadraticCurveTo(nx,68,nx+28,44);st(7)}
 for(const s of[-1,1])el(s*122+nx*.5,-30,20,12,'#e58f7b',0);x.restore();x.restore()}
// little leaves that burst out when something shoots from the bush
function leaves(t,s,cx,cy){const e=t-s;if(e<0||e>.9)return;for(let i=0;i<11;i++){const a=-2.6+i*.21,v=420+((i*53)%200);x.save();x.translate(cx+Math.cos(a)*v*e+Math.sin(e*12+i)*16,cy+Math.sin(a)*v*e+760*e*e);x.rotate(e*7+i);x.globalAlpha=cl((.9-e)*3);el(0,0,17,8,i%2?'#3fa35d':'#6cc983',4);x.restore()}}
function flies(g){for(let i=0;i<13;i++){const a=.25+.75*Math.pow(Math.abs(Math.sin(g*1.6+i*1.9)),3),X=((i*173)%1080)+Math.sin(g*.8+i)*46,Y=930+((i*97)%470)+Math.cos(g*.9+i*2)*34;el(X,Y,17,17,'rgba(255,240,130,'+a*.22+')',0);el(X,Y,6,6,'rgba(255,246,170,'+a+')',0)}}
// soft out-of-focus grass in front, drifting against the camera for depth
function fore(g,c,sh=0){for(let i=0;i<17;i++){const X=i*70-30+Math.sin(g*1.5+i)*7+sh,h=95+((i*47)%80);x.beginPath();x.moveTo(X-24,1935);x.quadraticCurveTo(X-6,1935-h*.6,X+Math.sin(g*1.8+i*.7)*16,1935-h);x.quadraticCurveTo(X+16,1935-h*.5,X+28,1935);x.fillStyle=c;x.fill()}}
function sq(cx,cy,r,q,col,rot=0,sx=1,sy=1){x.save();x.translate(cx,cy);x.scale(sx,sy);x.rotate(rot);const n=2+q*7;x.beginPath();for(let i=0;i<=80;i++){const a=i/80*Math.PI*2,c=Math.cos(a),s=Math.sin(a);x.lineTo(Math.sign(c)*Math.pow(Math.abs(c),2/n)*r,Math.sign(s)*Math.pow(Math.abs(s),2/n)*r)}x.closePath();x.fillStyle=col;x.fill();st(9);el(-r*.42,-r*.45,r*.16,r*.1,'rgba(255,255,255,.35)',0,-.6);x.restore()}
function gut(cx,cy,r,t,o={}){const kick=o.stretch||0;for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.PI/8,w=i%2?Math.sin(t*5)*(10+kick*26):0,hot=i%2?kick:(o.stiff||0);x.beginPath();x.arc(cx,cy,r+w,a,a+Math.PI/4+.02);x.lineCap='butt';x.lineWidth=88+hot*16;x.strokeStyle=INK;x.stroke();x.beginPath();x.arc(cx,cy,r+w,a+.03,a+Math.PI/4-.03);x.lineWidth=68+hot*16;x.strokeStyle=i%2?(hot>.2?'#ffc2da':'#ff9ac1'):(hot>.2?'#7cc4ff':'#3aa0ff');x.stroke()}
 for(let i=0;i<8;i+=2){const a=i*Math.PI/4+Math.PI/4;for(const d of[-.12,.12])el(cx+Math.cos(a+d)*r,cy+Math.sin(a+d)*r,7,7,INK,0)}}
// a cube thrown on an arc, with spin and a squashy landing
function toss(t,s,x0,y0,x1,y1,h,d,r,spin=3){const p=cl((t-s)/d);if(t<s)return;const X=lerp(x0,x1,p),Y=lerp(y0,y1,p)-Math.sin(p*Math.PI)*h,l=P(t,s+d,.2),q=1-Math.sin(l*Math.PI)*.2;x.save();x.translate(X,Y+r*(1-q));x.rotate((1-p)*spin);x.scale(2-q,q);cube(0,0,r);x.restore();if(l>0&&l<1)for(const v of[-1,1])el(X+v*(r+l*70),Y+r*.8-l*18,20*(1-l)+2,14*(1-l)+2,'rgba(255,240,215,.8)',0)}
function bushes(cx,cy,k,t,sh=0){const B=[[-190,40,95],[-105,-45,110],[0,-85,125],[110,-50,112],[195,38,95],[-80,60,110],[80,60,112],[0,45,120]];x.save();x.translate(cx+Math.sin(t*42)*sh*9,cy);x.scale(k*(1+sh*.05),k*(1-sh*.06+Math.sin(t*2)*.008));for(const [a,b,r] of B)el(a,b,r+7,r+7,INK,0);for(const [a,b,r] of B)el(a,b,r-1,r-1,'#3fa35d',0);for(const [a,b] of[[-150,0],[-60,-85],[55,-110],[140,-20],[-20,20],[75,45],[-95,50]]){x.beginPath();x.arc(a,b,26,3.5,5.9);st(8,'#2c7d47')}x.restore()}
function ground(y,c='#b9502f'){x.fillStyle=c;x.beginPath();x.moveTo(0,y);x.quadraticCurveTo(280,y-34,560,y);x.quadraticCurveTo(820,y+30,1080,y-14);x.lineTo(1080,1920);x.lineTo(0,1920);x.fill();st(8)}
function gum(cx,cy,k,c){x.save();x.translate(cx,cy);x.scale(k,k);x.lineCap='round';x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(18,-190,-10,-330);x.moveTo(4,-190);x.quadraticCurveTo(70,-250,95,-330);st(30,c);for(const [a,b,r] of[[-60,-370,85],[25,-410,95],[110,-360,80]])el(a,b,r,r*.62,c,0);x.restore()}
function sky(a,b){const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,a);G.addColorStop(1,b);x.fillStyle=G;x.fillRect(0,0,1080,1920)}
function dusk(g){sky('#ffb347','#e0533d');x.save();x.globalAlpha=.9;el(850,900,150,150,'#ffe08a',0);x.restore();gum(130,1330,1,'#b04a35');gum(985,1340,.8,'#b04a35');ground(1400,'#c8613a')}
function night(g){const G=x.createLinearGradient(0,0,0,1920);G.addColorStop(0,'#141a4a');G.addColorStop(1,'#4a4fa8');x.fillStyle=G;x.fillRect(0,0,1080,1920);for(let i=0;i<46;i++){const a=.35+.6*Math.abs(Math.sin(g*1.7+i));el((i*211)%1080,(i*137)%1150,3+i%3,3+i%3,'rgba(255,255,255,'+a+')',0)}el(890,745,92,92,'#fff1c4',0);el(925,722,80,80,'#20285f',0);gum(90,1370,1.15,'#0f1338');gum(1010,1370,.95,'#0f1338');ground(1400,'#39406f')}
function confetti(t,cx,cy,n=26,v=900){if(t<0||t>1.6)return;for(let i=0;i<n;i++){const a=i*2.399,s=v*(.45+((i*37)%50)/90),X=cx+Math.cos(a)*s*t,Y=cy+Math.sin(a)*s*t+900*t*t;x.save();x.translate(X,Y);x.rotate(t*9+i);x.globalAlpha=cl(1.6-t);x.fillStyle=[YEL,'#ff9ac1','#7cf0c4','#fff','#3aa0ff'][i%5];x.fillRect(-13,-8,26,16);x.restore()}}
function shades(cx,cy,k){x.save();x.translate(cx,cy);x.scale(k,k);x.lineCap='round';x.beginPath();x.moveTo(-14,-12);x.lineTo(14,-12);st(18,INK);x.beginPath();x.moveTo(-14,-12);x.lineTo(14,-12);st(8,W);for(const X of[-88,12]){rr(X-5,-37,86,68,24,INK,0);rr(X,-32,76,58,20,W,0);rr(X+8,-24,60,42,14,'#ff4d8d',0);x.beginPath();x.moveTo(X+20,4);x.lineTo(X+36,-14);x.moveTo(X+36,8);x.lineTo(X+50,-8);st(7,'rgba(255,255,255,.75)')}x.restore()}
// startled hop: Mimi jumps when something happens at time s
const hop=(t,...S)=>-S.reduce((a,s)=>a+Math.sin(cl((t-s)/.34)*Math.PI)*78,0);
// opening tableau; the last frame of the video returns to exactly this
function tableau(g,sh=0,eyes=0){dusk(g);bushes(360,1290,1.12,sh?g:0,sh);if(eyes>0){const bl=(g%1.3)>1.18?.15:1;for(const s of[-1,1]){el(360+s*46,1262,30,30*eyes*bl,W,6);el(366+s*46,1264,12,14*eyes*bl,INK,0)}}}
const HEAP=(()=>{const a=[];for(let r=0;r<11;r++)for(let j=0;j<10;j++){const X=j*128+(r%2)*64-30,Y=1880-r*84,top=1600-430*Math.exp(-Math.pow((X-800)/300,2));if(Y>top)a.push([X,Y,r,(j*7+r*3)%5])}return a})();
const sc=[
 // 0 — something in the bush poops cubes
 (t,g)=>{const b=C[1];cam(1+P(t,b,.18)*.05,480,1200,sh(P(t,b,.4),16));const pops=[1.5,1.8,2.05,b+.14,b+.39,b+.64],near=pops.some(s=>t>s-.22&&t<s+.1);tableau(g,near||(t>.3&&t<.55)?1:0,P(t,.55,.1)*(1-P(t,1.28,.08)));pops.forEach(q=>leaves(t,q,360,1210));
  title(P(t,.03,.2),'This animal',330,100);title(P(t,1.2,.22),'POOPS',470,180,INK);if(t>1.6)title(P(t,t>b?b+.3:1.6,.25),t>b+.3?'ACTUAL CUBES':'CUBES',645,t>b+.3?120:190,YEL,-.03);
  [[190,1480,150],[470,1500,220],[330,1530,190]].forEach(([X,Y,h],i)=>toss(t,pops[i],360,1240,X,Y,h+240,.5,72,4));[[610,1590,300],[120,1620,280],[480,1650,330]].forEach(([X,Y,h],i)=>toss(t,pops[i+3],360,1240,X,Y,h+260,.5,72,-5));
  mimi(820,1390+hop(t,1.5,b+.02,b+.5),.74,g,t>b?'cheer':t>1.5?'wow':'secret',{look:[-1,0]});fore(g,'#8f3a26')},
 // 1 — reveal, the hundred-a-night avalanche
 (t,g)=>{const b=C[3]-S[1],u=C[4]-S[1],a=C[5]-S[1],ok=C[6]-S[1],fell=a+1.25,q=P(t,a,.95),rum=t>u&&t<a?P(t,u,a-u)*7:t<fell+.1&&t>=a?20*(1-P(t,a+.7,.6)):0;
  x.save();cam(1+ease(P(t,u,.5))*.12-ease(P(t,a+.1,.4))*.12,800,1250,Math.sin(t*70)*rum,Math.cos(t*83)*rum);
  night(g);flies(g);
  if(t<b)title(P(t,.05),"IT'S A WOMBAT!",340,112);else if(t<a){const n=Math.min(100,Math.round(ease(P(t,b+.25,1.35))*100));title(P(t,b),'up to',300,72);title(1,String(n),450,230+Math.sin(t*30)*(n<100?4:0),n>99?YEL:W);title(P(t,b+.2),'CUBES A NIGHT',610,86)}
  const jump=t<.55?Math.sin(P(t,.05,.5)*Math.PI)*170:0;if(t<.5)bushes(330,1330,1,g,1-P(t,0,.4));
  wombat(330,1110-jump,1.02,g,t>a&&t<fell?'shock':'',{sx:t<.5?.94:1,sy:t<.5?1.07:1,up:t<b-.1,look:t>u&&t<a?[.9,0]:t>fell?[.8,.4]:[0,0],tilt:t>fell&&t<ok?.09:0,smug:t>b+.9&&t<a||t>ok-.2});
  if(t>b&&t<a)for(let i=0;i<12;i++){const s=b+.25+i*.115;toss(t,s,330,1280,90+(i%6)*92,1560+Math.floor(i/6)*96+(i%3)*10,330,.42,42,5)}
  const buried=t>a+.55,up=back(P(t,ok-.1,.35));
  if(t>u&&!buried){const w=P(t,u,a-u);x.save();x.globalAlpha=.42*w;el(815,1600,90+190*w,30+44*w,'#05081f',0);x.restore()}
  if(!buried)mimi(815,1390+hop(t,.12,.5,b+.05),.78,g,t>u?'scared':t>b?'wow':'cheer',{look:t>u?[0,-1]:[-.8,-.2]});else if(t>ok-.1)mimi(800,1330-200*up,.78,g,'wave');
  if(t>a&&t<a+1.05){x.lineCap='round';for(let i=0;i<22;i++){const X=(i*197)%1080,Y=((i*311+t*4200)%2500)-300;x.beginPath();x.moveTo(X,Y);x.lineTo(X,Y+230);st(7,'rgba(255,255,255,.2)')}}
  for(const [X,Y,r,j] of HEAP){const s=a+.05+r*.055+j*.03,p=cl((t-s)/.38);if(t<s)continue;const l=P(t,s+.38,.16),k=1-Math.sin(l*3.14)*.16;x.save();x.translate(X+(1-p)*(j-2)*60,lerp(-260-j*90,Y,p*p));x.rotate((1-p)*(j-2)*1.2);x.scale(2-k,k);cube(0,0,76);x.restore()}
  if(t>fell&&t<ok+.1)for(let i=0;i<7;i++){const z=P(t,fell,.9);el(500+i*95,1230-z*90-(i%3)*40,(46-z*30),(36-z*24),'rgba(230,225,255,'+.5*(1-z)+')',0)}
  if(t>fell+.35){const p=cl((t-fell-.35)/.3),hy=t>ok-.1?1330-200*up-215+Math.sin(g*3)*7:1100;x.save();x.translate(800,lerp(-150,hy,p*p));x.rotate(t>ok?Math.sin(t*9)*.12:0);cube(0,0,56);x.restore()}
  fore(g,'#161a45');x.restore();
  if(t>a&&t<fell+.1)yell('WAAAAAAAAH!',t,a,400,124,7,4,YEL,34);
  if(t>ok)bub(P(t,ok,.2),"i'm okay!",640,860,300,g)},
 // 2 — the big question
 (t,g)=>{const b=C[8]-S[2],lit=t>b;bg(lit?'#ff9d5c':'#231a56',lit?'#d8436c':'#0d0a2b',g);if(lit)burst(430,1080,g,'rgba(255,255,255,.12)');else{x.beginPath();x.moveTo(430,-50);x.lineTo(90+Math.sin(t*3)*12,1420);x.lineTo(770+Math.sin(t*3)*12,1420);x.closePath();x.fillStyle='rgba(255,240,190,.17)';x.fill();el(430,1420,345,58,'rgba(255,240,190,.2)',0)}
  cam(lit?1+.05*(1-P(t,b,.4)):1+t*.022,430,1080,sh(P(t,b,.4),18));
  if(!lit){title(P(t,.05),'Is its butt',320,110);title(P(t,.65),'SQUARE?',470,170,YEL,Math.sin(t*5)*.02)}else{title(P(t,b,.2),'NOPE.',320,150);title(P(t,b+.45,.2),'ROUND!',480,190,YEL,-.03)}
  const dt=t-b,j=lit?Math.sin(dt*26)*26*Math.exp(-dt*3.4):0,z=lit?Math.exp(-dt*4)*Math.sin(dt*24)*.09:0;
  wombat(430,1070,1.34,lit?g:0,'',{back:1,jig:j,sx:1+z,sy:1-z,...(lit?{}:{F:'#4a3c5e',D:'#332a48',C:'#574768'})});
  if(!lit){x.save();x.translate(430,1235);x.rotate(Math.sin(t*2.4)*.05);const s=205+Math.sin(t*7)*8;x.setLineDash([34,22]);x.lineDashOffset=-t*80;x.strokeStyle=YEL;x.lineWidth=12;x.strokeRect(-s,-s,s*2,s*2);x.restore();[[840,800],[95,860],[930,1010]].forEach(([X,Y],i)=>pop(P(t,.8+i*.2),X,Y,()=>{x.save();x.translate(X,Y+Math.sin(t*4+i)*14);x.rotate(Math.sin(t*3+i)*.2);T('?',0,0,130-i*18,YEL);x.restore()}))}
  else{if(dt<.6)for(let i=0;i<4;i++){const a=i*1.571;x.save();x.translate(430+Math.cos(a)*(205+dt*1300),1235+Math.sin(a)*(205+dt*1300)+dt*dt*900);x.rotate(a+1.571+dt*8);x.beginPath();x.moveTo(-150,0);x.lineTo(150,0);x.setLineDash([34,22]);st(12,YEL);x.restore()}x.save();x.beginPath();x.arc(430,1248,232+Math.sin(g*8)*6,-1.57,-1.57+6.283*ease(P(t,b+.2,.45)));st(14,W);x.restore();pop(P(t,b+.7),690,1060,()=>{el(690,1060,62,62,'#2fbf71');x.beginPath();x.moveTo(662,1062);x.lineTo(682,1084);x.lineTo(720,1038);x.lineCap='round';x.lineJoin='round';st(16,W)});confetti(dt-.05,430,1050)}
  mimi(870,1420+hop(t,b,b+.72),.68,g,lit?(dt>.75?'cheer':'wow'):'think',{look:lit?[-.9,-.2]:[-1,-.3]})},
 // 3 — zoom into the belly
 (t,g)=>{const b=C[10]-S[3],z=ease(P(t,.25,.75)),open=ease(P(t,.62,.5));night(g);x.save();cam(1+z*z*7,430,1230);wombat(430,1080,1.1,g,'shock');x.restore();
  if(open>0){x.save();x.beginPath();x.arc(430,1000,open*1500,0,7);x.clip();bg('#ff7f9f','#8a2459',g);for(let i=0;i<5;i++){x.beginPath();x.arc(430,970,380+i*150+((g*60)%150),0,7);st(26,'rgba(255,255,255,.07)')}
   const s1=P(t,b+.35,.2)*(1-P(t,b+1.05,.3)),s2=P(t,b+1.5,.2);gut(430,970,240,g,{stiff:s1,stretch:s2});sq(430,970,120,0,'#8a5a34',Math.sin(g*2)*.12,1+Math.sin(g*5)*.05,1-Math.sin(g*5)*.05);face(430,962,.95,t>b+1.4?'shock':'',g);x.restore()}
  title(P(t,.05)*(1-0),t<b?'The trick is':'Its gut is…',310,96);if(t<b)title(P(t,.55),'INSIDE',450,170,YEL);
  if(t>b){pop(P(t,b+.3,.22),280,460,()=>{x.save();x.translate(280,460);x.rotate(-.03);rr(-205,-66,410,132,30,BLU);T('STIFF',0,3,88);x.restore()});pop(P(t,b+1.45,.22),765,460,()=>{const w=1+Math.sin(g*9)*.06*s2_(t,b);x.save();x.translate(765,460);x.scale(w,2-w);rr(-240,-66,480,132,30,'#ff9ac1');T('STRETCHY',0,3,82,INK);x.restore()})}
  if(open>.9)mimi(850,1400+(1-back(P(t,1.12,.4)))*600,.7,g,t>b+1.4?'wow':t>b?'point':'secret',{look:[-1,-.5]})},
 // 4 — squeeze, squeeze, squeeze… pop
 (t,g)=>{bg('#ff9a56','#a3304a',g);const N=4,per=.628,fin=2.62,i=Math.min(N-1,Math.floor(t/per)),ph=(t%per)/per,q=t<fin?Math.min(1,(i+ease(cl(ph*1.6)))/N):1,z=t<fin?Math.pow(Math.sin(ph*Math.PI),2):0;for(let k=0;k<5;k++){x.beginPath();x.arc(430,970,380+k*150+((g*60)%150),0,7);st(26,'rgba(255,255,255,.08)')}
  cam(1+z*.02,430,970,sh(P(t,fin,.45),22));title(P(t,.05),'Every squeeze adds',320,92);title(P(t,1.45),'FLAT SIDES',455,140,YEL);
  gut(430,970,244-z*42+(t>fin?ease(P(t,fin,.25))*34:0),g*(t<fin?1:.2),{stretch:z*.6});
  for(let k=0;k<4;k++){const a=k*1.571+.785,d=176-z*26;if(t<fin){x.save();x.translate(430+Math.cos(a)*(d+215),970+Math.sin(a)*(d+215));x.rotate(a+Math.PI);x.globalAlpha=.35+z*.65;x.beginPath();x.moveTo(-34,-34);x.lineTo(18,0);x.lineTo(-34,34);x.lineJoin='round';x.lineCap='round';st(26,INK);x.beginPath();x.moveTo(-34,-34);x.lineTo(18,0);x.lineTo(-34,34);st(13,W);x.restore()}}
  if(t<fin){sq(430,970,126-z*12,q,'#8a5a34',0,1+z*.07,1-z*.07);face(430,964,.95,z>.45?'shock':q>.6?'tired':'',g);if(z>.3)for(const s of[-1,1])drop(430+s*(120+z*40),860-z*40,z)}
  else{const e=t-fin,k=1+back(P(t,fin,.3))*.55,Y=970-Math.sin(cl(e/.6)*Math.PI)*150;x.save();x.translate(430,Y);x.rotate(ease(cl(e/.6))*6.283);x.scale(k,k);cube(0,0,125);if(e>.55){face(-2,14,.75,'',g);}x.restore();confetti(e,430,960,30,1000);pop(P(t,fin,.16),760,720,()=>{x.save();x.translate(760,720);x.rotate(.12);T('POP!',0,0,150,W);x.restore()})}
  mimi(850,1410+hop(t,fin),.7,g,t>fin?'cheer':'lean',{look:[-1,-.5],sq:t<fin?-z*.07:0})},
 // 5 — why? turf, and rolling away
 (t,g)=>{const b=C[13]-S[5],c=C[14]-S[5],d=t-b;
  if(t<c-.12){night(g);flies(g);if(t<b)title(P(t,.03,.18),'BUT WHY?',420,190,YEL,Math.sin(t*20)*.02);else{title(P(t,b),'One idea:',300,84);title(P(t,b+.55),'POOP = MY TURF',430,108,YEL)}
   wombat(250,1130,.86,g,'',{smug:d>.9,look:d>1.2&&d<3.3?[1,0]:[.4,0],tap:d>1.2&&d<3});[[455,1390],[575,1405],[515,1312]].forEach(([X,Y],i)=>toss(t,.35+i*.22,250,1200,X,Y,260,.42,58,4));
   if(d>.75)pop(P(t,b+.75),515,1130,()=>{limb([515,1255,515,1230,515,1190,515,1160],18,'#b98a5a');x.save();x.translate(515,1110);x.rotate(-.05+Math.sin(g*3)*.02);rr(-150,-58,300,112,16,'#ffe6b0');T('MY TURF',0,2,62,INK);x.restore()});
   const inn=ease(P(t,b+1.25,.45)),out=P(t,b+2.85,.6);if(d>1.25){const X=lerp(1300,850,inn)+out*out*620;wombat(X,1150-Math.abs(Math.sin(t*14))*(inn<1||out>0?22:0),.8,g,d>1.75?'shock':'',{F:'#8f97ab',D:'#6b7288',B:'#b7bfd0'});if(d>1.85&&out<.6)bub(P(t,b+1.85,.18),'oh. sorry!',800,840,310,g)}mimi(870,1610+hop(t,.03,b+1.8),.6,g,t<b?'shrug':d>1.7&&d<2.9?'wow':d>2.9?'shrug':'point',{look:[-.7,-.8]});fore(g,'#161a45')}
  else{const e=t-c+.12;sky('#54b7e8','#bfe6f5');el(170,770,95,95,'#ffe08a',0);for(let i=0;i<3;i++){const X=((i*430+g*26)%1400)-160;for(const [a,r] of[[-60,46],[0,64],[62,48]])el(X+a,780+i*50,r,r*.7,'rgba(255,255,255,.75)',0)}
   x.fillStyle='#6fc46a';x.beginPath();x.moveTo(0,1230);x.lineTo(1080,1560);x.lineTo(1080,1920);x.lineTo(0,1920);x.fill();st(8);for(let i=0;i<9;i++){const X=60+i*125,Y=1262+X*.3056+60;x.beginPath();x.moveTo(X-12,Y);x.lineTo(X-6,Y-26);x.moveTo(X,Y);x.lineTo(X+4,Y-32);x.lineCap='round';st(8,'#4a9a4e')}
   title(P(t,c),"Cubes DON'T",310,110);title(P(t,c+.55),'ROLL AWAY',450,140,YEL);const y=X=>1230+X*.3056;
   const cx_=420;x.save();x.translate(cx_,y(cx_)-104);x.rotate(.297);cube(0,-10,128,'#9a6640','#bd865a','#7d5230');face(0,34,.8,'',g);const sd=P(t,c+.95,.28);if(sd>0)shades(0,lerp(-420,36,ease(sd)),1.12);x.restore();if(sd>=1)for(let i=0;i<4;i++){const a=i*1.571+.4,l=20+Math.abs(Math.sin(g*8))*16;x.beginPath();x.moveTo(cx_+Math.cos(a)*185,y(cx_)-110+Math.sin(a)*185);x.lineTo(cx_+Math.cos(a)*(185+l),y(cx_)-110+Math.sin(a)*(185+l));st(9,W)}
   const p=Math.max(0,e-.15),D0=p*p*520,X=640+D0;if(X<1250){sq(X,y(X)-84,80,0,'#9a6640',D0/80);face(X,y(X)-90,.66,'shock',g)}if(X<1000&&e>.35)bub(P(t,c+.25,.18),'nooooo',Math.min(850,X+60),y(X)-250,240,g);
   mimi(190,1660+hop(t,c+1.24),.62,g,e>1.1?'cheer':'scared',{look:[1,-.8]});fore(g,'#3f8f45')}},
 // 6 — perfect stack, then back to the opening frame
 (t,g)=>{const L=S[7]-S[6],out=P(t,L-.42,.38),lift=out*out*2300;tableau(0,0,0);
  const r=78;for(let n=0;n<20;n++){const s=.02+n*.11,row=Math.floor(n/5),X=80+(n%5)*145,Y=1560-row*125,q=cl((t-s)/.28);if(t<s)continue;const l=P(t,s+.28,.16),k=1-Math.sin(l*3.14)*.14;x.save();x.translate(X,lerp(-200,Y,q*q)-lift*(1+.1*(n%4)));x.rotate(out*(n%2?1:-1)*1.2);x.scale(2-k,k);cube(0,0,r);x.restore();if(l>0&&l<1){x.beginPath();x.arc(X,Y,r*(1+l*.7),0,7);st(6*(1-l)+1,'rgba(255,255,255,'+(1-l)+')')}}
  if(t>2.45&&out<=0){const w=(t-2.45)*2900;x.save();x.beginPath();x.rect(0,1090,740,560);x.clip();x.beginPath();x.moveTo(w-200,1090);x.lineTo(w-60,1090);x.lineTo(w-260,1650);x.lineTo(w-400,1650);x.fillStyle='rgba(255,255,255,.35)';x.fill();x.restore()}
  if(out<.5){const f=1-P(t,L-.42,.14);title(P(t,.05)*f,'If anyone says',330,92);title(P(t,.55)*f,'animals are BORING',460,80,INK);title(P(t,2.15)*f,'just tell them…',595,96,YEL,-.02)}
  mimi(820,1390+hop(t,.75),.74,g,t>L-.75?'secret':t>1.9?'proud':'shrug',{look:[-1,0]});fore(g,'#8f3a26')}];
function s2_(t,b){return P(t,b+1.5,.2)}
