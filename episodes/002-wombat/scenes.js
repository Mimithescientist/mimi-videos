function wombat(cx,cy,k,t,m='',o={}){x.save();x.translate(cx,cy+Math.sin(t*3)*5);x.scale(k,k);const F='#a98468',D='#83614a';
 for(const s of[-1,1])el(s*85,225,52,30,D);
 el(0,90,195,165,F);if(o.back){el(0,120,150,120,'#b99577',6);el(0,110,26,26,D,7);el(0,-30,22,16,D,6);for(const s of[-1,1])el(s*95,-88,38,42,F);x.restore();return}
 el(0,125,120,100,'#c4a287',0);for(const s of[-1,1]){el(s*110,-150,40,46,F);el(s*110,-146,20,25,'#e0a899',0);limb([s*140,70,s*170,100,s*165,130,s*140,150],44,F)}
 el(0,-60,168,135,F);el(0,-14,62,46,'#4a342b',8);el(-16,-26,14,9,'rgba(255,255,255,.5)',0);x.save();x.translate(0,-78);face(0,0,1,m,t,{gap:92,nomouth:1});x.restore();
 if(m=='shock')el(0,54,14,18,'#5a2330',6);else{x.beginPath();x.moveTo(-28,44);x.quadraticCurveTo(0,68,28,44);st(7)}for(const s of[-1,1])el(s*118,-30,20,12,'#e58f7b',0);x.restore()}
function sq(cx,cy,r,q,col,rot=0){x.save();x.translate(cx,cy);x.rotate(rot);const n=2+q*7;x.beginPath();for(let i=0;i<=80;i++){const a=i/80*Math.PI*2,c=Math.cos(a),s=Math.sin(a),px=Math.sign(c)*Math.pow(Math.abs(c),2/n)*r,py=Math.sign(s)*Math.pow(Math.abs(s),2/n)*r;i?x.lineTo(px,py):x.moveTo(px,py)}x.closePath();x.fillStyle=col;x.fill();st(9);x.restore()}
function gut(cx,cy,r,t,sq_=0){for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.PI/8,w=i%2?Math.sin(t*5)*14:0;x.beginPath();x.arc(cx,cy,r+w,a,a+Math.PI/4+.02);x.lineCap='butt';x.lineWidth=86;x.strokeStyle=INK;x.stroke();x.beginPath();x.arc(cx,cy,r+w,a+.03,a+Math.PI/4-.03);x.lineWidth=66;x.strokeStyle=i%2?'#ff9ac1':'#3aa0ff';x.stroke()}}
const fall=(t,s,y0,y1)=>{const p=cl((t-s)/.35);return y0+(y1-y0)*p*p-(p>=1?Math.abs(Math.sin(Math.min(1,(t-s-.35)*4)*Math.PI))*24*Math.max(0,1-(t-s-.35)*3):0)};
const sc=[
 (t,g)=>{bg('#ffb347','#e0533d',g);burst(540,1050,g,'rgba(255,255,255,.12)');const b=C[1];cam(1+P(t,b,.2)*.06,540,900,sh(P(t,b,.4),14));
  title(P(t,.1),'This animal',330,100);title(P(t,.5),'POOPS',470,170,INK);title(P(t,1.0),t>b?'ACTUAL CUBES':'CUBES',650,t>b?120:190,YEL,-.03);
  [[380,.9],[610,1.2],[495,1.5]].forEach(([X,s],i)=>{if(t>s)cube(X,fall(t,s,-150,i==2?1010:1200),112)});mimi(820,1390,.74,g,t>b?'wow':'point')},
 (t,g)=>{bg('#5fc27e','#1c6b57',g);const b=C[3]-S[1];title(P(t,.05),"IT'S A WOMBAT!",340,112);if(t>b){const n=Math.min(100,Math.round(ease(P(t,b+.3,1.5))*100));title(P(t,b+.2),n+' a night',500,130,YEL);
   for(let i=0;i<18;i++){const s=b+.35+i*.08;if(t>s)cube(110+(i%9)*108,fall(t,s,500,1610-Math.floor(i/9)*92),46)}}
  wombat(400,1090,1.15,g,t>b+.8?'shock':'');mimi(835,1290,.7,g,t>b+.8?'wow':'point')},
 (t,g)=>{const b=C[5]-S[2];bg('#7a5cff','#2a1f7a',g);burst(430,1050,g,'rgba(255,255,255,.06)');title(P(t,.05),'Is its butt square?',340,96);if(t>b)title(P(t,b),'NOPE. ROUND!',500,120,YEL,-.02);
  wombat(420,1080,1.25,g,'',{back:1});if(t<b){x.setLineDash([26,18]);x.strokeStyle=YEL;x.lineWidth=10;x.strokeRect(270,1080,300,300);x.setLineDash([]);title(P(t,.7),'?',900,150,YEL)}else{x.beginPath();x.arc(420,1232,175+Math.sin(g*8)*5,0,7);st(12,YEL)}
  mimi(850,1380,.7,g,t<b?'point':'wow')},
 (t,g)=>{const b=C[7]-S[3];bg('#ff7f9f','#8a2459',g);title(P(t,.05),t<b?'The trick is INSIDE':'Its gut is…',330,96);if(t>b){pop(P(t,b+.3),290,480,()=>{rr(80,415,420,126,30,BLU);T('STIFF',290,480,82)});pop(P(t,b+1.6),760,480,()=>{rr(530,415,470,126,30,'#ff9ac1');T('STRETCHY',765,480,82,INK)})}
  pop(P(t,.2),440,920,()=>{gut(440,940,225,g);sq(440,940,118,0,'#8a5a34',Math.sin(g*2)*.1);face(440,930,.9,'',g)});mimi(840,1390,.7,g,'point')},
 (t,g)=>{bg('#ff9a56','#a3304a',g);const q=ease(P(t,.6,1.8)),z=Math.abs(Math.sin(t*5))*(1-q);title(P(t,.05),'Every squeeze adds',330,92);title(P(t,.9),'FLAT SIDES',470,140,YEL);
  gut(440,940,225-z*26,g);if(q<1)sq(440,940,120+z*-10,q,'#8a5a34');else cube(440,940,130);face(440,935,.9,q>.8?'shock':'',g);if(q>=1)title(P(t,2.45,.25),'*pop*',1290,90,W,-.08);mimi(840,1390,.7,g,q>.8?'wow':'')},
 (t,g)=>{const b=C[9]-S[5],c=C[10]-S[5];bg('#54b7e8','#1f5f9c',g);x.fillStyle='#6fc46a';x.beginPath();x.moveTo(0,1420);x.lineTo(1080,1320);x.lineTo(1080,1920);x.lineTo(0,1920);x.fill();st(8);
  if(t<b)title(P(t,.05),'BUT WHY?',400,170,YEL);else if(t<c){title(P(t,b),'One idea: poop',330,90);title(P(t,b+.7),'marks their turf',450,104,YEL)}else{title(P(t,c),"Cubes DON'T",330,110);title(P(t,c+.5),'ROLL AWAY',470,140,YEL)}
  wombat(300,1130,.85,g,t>c?'':'');[[600,1270],[700,1262],[650,1180]].forEach(([X,Y],i)=>{if(t>.3+i*.15)cube(X,fall(t,.3+i*.15,300,Y),56)});
  if(t>b&&t<c)pop(P(t,b+1),650,900,()=>{rr(460,850,390,110,30,W);T('MY TURF',655,907,68,INK)});
  if(t>c){const q=(t-c)*430,X=900-q;sq(X,1290+q*.093,46,0,'#8a5a34',-q/46);bub(P(t,c+.3),'byeee',Math.max(180,X),1190+q*.09,190,g)}mimi(890,1520,.62,g,t>c?'wow':'point')},
 (t,g)=>{const L=S[7]-S[6],out=P(t,L-.42,.36),lift=out*out*2100;bg('#ffb347','#e0533d',g);burst(540,1050,g-S[7],'rgba(255,255,255,.12)');
  if(out<.6){title(P(t,.1)*(1-out),'If anyone says',330,92);title(P(t,.6)*(1-out),'animals are BORING',460,80,INK);title(P(t,1.75)*(1-out),'just tell them…',600,96,YEL,-.02)}
  // five-wide perfect stack, one landing per tick
  const r=78,w=r*2;for(let n=0;n<15;n++){const s=n*.14,row=Math.floor(n/5),col=n%5,X=130+col*w*.93,Y=1330-row*r*1.6,q=cl((t-s)/.3);if(t>s-.0){const land=P(t,s+.3,.18),sq=1-Math.sin(land*3.14)*.12;x.save();x.translate(X,lerp(-200,Y,q*q)-lift*(1+.12*(n%3)));x.scale(2-sq,sq);cube(0,0,r);x.restore();if(land>0&&land<1){x.beginPath();x.arc(X,Y,r*(1+land*.7),0,7);st(6*(1-land)+1,'rgba(255,255,255,'+(1-land)+')')}}}
  mimi(820,1390,.74,g,'point')}];
