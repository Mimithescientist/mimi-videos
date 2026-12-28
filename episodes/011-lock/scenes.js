// You build a lock. One door, one thief, better and better locks. Mimi is only a tiny cat asleep on the shelf.
KEY=new Set('thief lock pins key breaks iron walls wrong files slips trap jams freedom locksmith twenty-five minutes one eighteen perfect sixty-one prize nobody thirty alone ten fifty unbeatable open better'.split(' '));
const IR=['#8d95a6','#5a6172','#343947'],BR=['#f3cf7a','#b9853a','#6b4517'],WD=[28,42,34],G9='#ffd06a';
const metal=(g,x0,y0,x1,y1,c=IR)=>lg(g,x0,y0,x1,y1,c[1],c[0],c[1],c[2]);
const at=(X,Y,k,f,r=0)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(k,k);f();x.restore()};
const cue=(i,s)=>C[i]-S[s];                       // cue time inside scene s
const w=(i,q,s)=>said(i,q)-S[s];
// ---------- people ----------
// f: facing 1 right, -1 left. hand: where the front hand is, relative to the feet (body is about 330 tall)
function man(X,Y,k,t,o={}){const f=o.f||1,sk=o.skin||'#d99a6c',co=o.coat||'#3c4a63',cd=o.dark||'#222b3d',b=Math.sin(t*2.3)*2,H=o.hand||[70,-150],ln=o.lean||0,sit=o.sit;x.save();x.translate(X,Y);x.scale(k*f,k);
 if(sit){tube(x,[[-10,-120],[62,-118],[66,-2]],30,cd,3);poly(x,[[50,0],[104,0],[98,-20],[56,-22]],'#241a17',3)}else for(const s of[-1,1]){const st_=(o.walk?Math.sin(t*8+(s>0?3.14:0))*30:s*16);tube(x,[[s*8,-120],[s*8+st_*.5,-60],[st_,-8]],28,s<0?cd:cd,3);poly(x,[[st_-16,0],[st_+34,0],[st_+28,-20],[st_-14,-22]],'#241a17',3)}
 x.rotate(ln);tube(x,[[-14,-228+b],[ (H[0]-20)*.4-20,-180],[H[0]*.6-14,H[1]+14]],24,cd,3);
 poly(x,[[-46,-92],[-40,-232+b,-20,-256+b],[24,-258+b],[50,-232+b,50,-92]],lg(x,-50,0,54,0,cd,co,cd),3);tx(x,-46,-256,96,164,.35,'overlay',.3,.3);
 if(o.apron){poly(x,[[-8,-222+b],[44,-222+b],[48,-86],[-14,-86]],lg(x,0,-220,0,-90,'#a8703e','#7a4a26'),3)}
 // head
 x.save();x.translate(8,-300+b);x.rotate(o.nod||0);oval(x,0,0,46,50,rg(x,14,-14,76,sk,'#7c4a30'),3);
 if(o.hood){poly(x,[[30,-48],[-10,-78,-52,-40],[-72,30,-40,56],[10,62,30,44],[4,20,8,-10],[12,-34,30,-48]],lg(x,-60,0,30,0,cd,co),3);box(x,6,-14,42,20,8,'#17141c',2)}
 else{const hc=o.hair||'#3a241a';poly(x,[[40,-22],[30,-62,-8,-58],[-58,-52,-48,16],[-34,24],[-26,-14,6,-26],[24,-20,40,-22]],hc,3)}
 if(o.beard)poly(x,[[-20,14],[14,24,44,12],[42,60,10,66],[-18,54,-20,14]],o.beard,3);
 const bl=t%3.3>3.18?.15:1;for(const e of[16,36]){oval(x,e,-4,7,(o.wide?10:7.5)*bl,'#fff',1.4);oval(x,e+2.5+(o.lx||0),-4+(o.ly||0),3.6,4*bl,'#140f1c',0)}if(!o.hood){strk(x,[[8,-20-(o.wide?6:0)],[21,-19-(o.wide?5:0)]],4,LN);strk(x,[[30,-19-(o.wide?5:0)],[42,-18-(o.wide?6:0)]],4,LN)}
 {o.mouth=='o'?oval(x,28,25,6,8,'#4a1620',2):strk(x,o.mouth=='sad'?[[18,28],[28,22,38,28]]:[[18,23],[28,30,38,22]],3.5,LN)}
 if(o.hat){box(x,-46,-52,96,12,6,'#17141c',3);poly(x,[[-34,-50],[-38,-128],[42,-128],[38,-50]],lg(x,-38,0,42,0,'#17141c','#3a3646','#17141c'),3);x.fillStyle='#7d2f38';x.fillRect(-35,-68,73,14)}
 x.restore();
 // front arm
 tube(x,[[10,-226+b],[H[0]*.45-6,Math.max(H[1],-226)*.55-80],[H[0],H[1]]],26,co,3);oval(x,H[0]+4,H[1],14,13,sk,3);if(o.item){x.save();x.translate(H[0]+6,H[1]);o.item();x.restore()}x.restore()}
const lantern=(t)=>()=>{strk(x,[[0,4],[0,26]],4,LN);box(x,-17,26,34,44,7,'rgba(255,205,110,.95)',4);box(x,-21,20,42,9,3,'#2b2b34',2);box(x,-21,68,42,9,3,'#2b2b34',2);oval(x,0,50,6,11+Math.sin(t*17)*2,'#fff6d0',0)};
const axe=()=>{tube(x,[[-8,30],[14,-92]],11,'#8a5a34',3);poly(x,[[4,-104],[50,-122],[64,-88,54,-58],[8,-70]],metal(x,0,-110,60,-60),3)};
// ---------- the world: a cutaway workshop, night outside on the left ----------
const GY=1330;
const WORLD=layer(2160,3840,g=>{g.scale(2,2);seed(23);
 g.fillStyle=lg(g,0,0,0,GY,'#2c3f6e','#51649a','#8a8fb0');g.fillRect(0,0,1080,GY);for(let i=0;i<60;i++)oval(g,R(0,500),R(120,800),R(.8,2.2),R(.8,2.2),'rgba(255,255,255,.8)',0);oval(g,150,520,58,58,rg(g,150,520,58,'#fffbe6','#f0e3b5'),0);
 for(const [a,h,l]of[[20,110,20],[150,150,25],[290,90,18],[400,130,23]])poly(g,[[a-90,GY],[a-70,GY-h*3],[a-20,GY-h*3-90],[a+40,GY-h*3],[a+60,GY]],hsl(228,20,l),2);for(let i=0;i<12;i++)box(g,R(0,440),R(960,1200),15,22,3,'rgba(255,200,110,.8)',1.4);
 soil(g,0,GY,1080,590,1.4);for(let i=0;i<14;i++)box(g,i*40-6,GY-10,42,24,8,hsl(228,8,R(36,46)),2);
 // room
 planks(g,560,640,520,GY-640,9,1.6,[26,36,31],1);planks(g,540,GY-14,540,34,1,1.6,[24,38,26]);
 // roof
 poly(g,[[440,650],[800,400],[1080,540],[1080,650]],'#40272a',3);g.save();g.beginPath();g.moveTo(440,650);g.lineTo(800,400);g.lineTo(1080,540);g.lineTo(1080,650);g.clip();tx(g,440,400,640,250,.6,'overlay',.4,.3);g.restore();for(let r=0;r<8;r++)strk(g,[[470+r*5,630-r*30],[1080,630-r*30]],2,'rgba(0,0,0,.35)');planks(g,470,622,610,34,1,1.6,[24,40,24]);
 // stone wall with the door opening in it
 for(let r=0;r<22;r++)for(let q=0;q<2;q++){const y=650+r*31;if(y>930)break;box(g,484+q*42-(r%2)*14+(q?0:0),y,q&&r%2?56:44,30,5,hsl(225+R(-8,8),7,R(38,50)),2)}tx(g,470,650,100,300,.5,'multiply',.3,.3);
 // shelf, tools, bench
 box(g,690,900,330,16,3,'#6b4227',2);for(const [a,c,h]of[[715,'#7d3b34',46],[738,'#3e5a5e',56],[762,'#8a6a34',50]])box(g,a,900-h,19,h,2,c,2);for(let i=0;i<4;i++){strk(g,[[860+i*42,690],[860+i*42,760+i%2*26]],7,'#6a4a30');box(g,848+i*42,755+i%2*26,24,34,4,metal(g,848+i*42,0,872+i*42,0),2)}strk(g,[[840,690],[1010,690]],8,'#3a2618');
 planks(g,770,1130,300,34,1,1.6,[26,44,38]);for(const a of[790,1030])box(g,a,1164,24,GY-1164-10,3,'#54331f',2)});
const DW=layer(120,800,g=>{g.scale(2,2);seed(5);planks(g,0,0,60,400,3,1.2,[26,42,33],1)}),DI=layer(120,800,g=>{g.scale(2,2);seed(6);g.fillStyle=metal(g,0,0,60,0);g.fillRect(0,0,60,400);tx(g,0,0,60,400,.5,'overlay',.3,.3);for(let i=0;i<9;i++)for(const a of[9,51])oval(g,a,22+i*44,5,5,'#aab0c0',1.4)});
const planks_c={wood(){x.drawImage(DW,498,930,60,GY-930-12)},iron(){x.drawImage(DI,498,930,60,GY-930-12)}};
const lockBox=(kind,t)=>{const y=1130,c=[['#a8703e','#5b3820'],['#8d95a6','#343947'],['#c8a24e','#5e4118'],['#f3cf7a','#6b4517']][kind];box(x,488,y-34,80,68,10,lg(x,0,y-34,0,y+34,c[0],c[1]),3);oval(x,494,y-4,7,7,'#0c0910',2);poly(x,[[490,y],[498,y],[501,y+17],[487,y+17]],'#0c0910',0)};
function world(t,g,o){x.drawImage(WORLD,0,0,1080,1920);
 // the mascot, asleep on the shelf
 if(o.cat!==0){const X=950,Y=898,b=Math.sin(g*1.8)*1.5;oval(x,X,Y-17-b*.5,34,18+b,'#f39a3c',2.5);oval(x,X-28,Y-17,16,14,'#ffab4a',2.5);poly(x,[[X-42,Y-24],[X-40,Y-42],[X-30,Y-31]],'#ffab4a',2);poly(x,[[X-26,Y-31],[X-17,Y-41],[X-15,Y-24]],'#ffab4a',2);strk(x,[[X-37,Y-16],[X-33,Y-14,X-30,Y-16]],2,LN);strk(x,[[X+28,Y-12],[X+48,Y-4,X+44,Y+14+Math.sin(g*2)*4]],8,'#f39a3c')}
 planks_c[o.door?'iron':'wood']();if(o.lock!=null)lockBox(o.lock,t);if(o.after)o.after();
 // bench lamp
 const L=[860,1096];box(x,L[0]-17,L[1]-22,34,54,7,'#ffd98a',3);oval(x,L[0],L[1]+6,6,13+Math.sin(g*15)*2,'#fff',0);}
function wlight(g,o={}){const f=1+Math.sin(g*13)*.03+Math.sin(g*7.7)*.03;lights(o.amb||'rgb(112,118,168)',[{room:[558,652,522,GY-652],x:860,y:1090,r:760*f,c:'rgba(255,196,120,1)',bloom:'rgba(255,170,80,.42)',br:210},...(o.thief?[{x:o.thief[0],y:o.thief[1],r:270*f,c:'rgba(255,170,90,.85)',bloom:'rgba(255,170,80,.36)',br:100}]:[]),...(o.extra||[])]);motes(g,600,700,450,560,26)}
const you=(X,g,o={})=>man(X,GY-12,.86,g,{f:-1,coat:'#3f7f86',dark:'#22474f',apron:1,skin:'#c98a5e',...o});
const thief=(X,g,o={})=>man(X,GY-8,.88,g,{f:1,hood:1,coat:'#5a4668',dark:'#2e2338',skin:'#c99a78',...o});
// ---------- macro shots ----------
const BW=layer(1080,1920,g=>{seed(9);planks(g,0,0,1080,1920,6,5,[26,38,25],1)}),BS=layer(1080,1920,g=>{seed(31);g.fillStyle=lg(g,0,0,1080,1920,'#4d566b','#2c3242','#1b1f2b');g.fillRect(0,0,1080,1920);tx(g,0,0,1080,1920,.7,'overlay',1.1,.5);for(let i=0;i<9;i++)for(const a of[60,1020])oval(g,a,120+i*210,22,22,rg(g,a-6,112+i*210,34,'#a7afc2','#2b303d'),3)});
const VEL=layer(1080,1920,g=>{seed(14);g.fillStyle=rg(g,540,860,1200,'#4a2232','#26101d','#0d0610');g.fillRect(0,0,1080,1920);tx(g,0,0,1080,1920,.4,'overlay',.6,.6)});
function mac(b,t,z=1,cx=540,cy=900){look(cx,cy,z,t);x.drawImage(b,-80,-120,1240,2160)}
function shake(t,s,a=16){const p=(t-s)/.35;if(p>0&&p<1)x.translate(Math.sin(p*50)*a*(1-p),Math.cos(p*43)*a*.6*(1-p))}
const blow=(t,s,c='#ffd06a',X=540,Y=900,n=14,z=1)=>{const e=t-s;if(e<0||e>.5)return;for(let i=0;i<n;i++){const a=i/n*TAU+i,r=(60+e*700*(.6+i%3*.3))*z;x.globalAlpha=1-e*2;strk(x,[[X+Math.cos(a)*r*.7,Y+Math.sin(a)*r*.7],[X+Math.cos(a)*r,Y+Math.sin(a)*r]],7*Math.max(z,.5),c)}x.globalAlpha=1};
// wooden pin lock. d: pins dropped 0-1, k: key 0 away, 1 in, 2 lifted. sl: bolt slides
const PN=[380,540,700];
function pinlock(t,d,k,sl,tug){const lift=sm(k-1)*98,kx=(1-sm(k))*900,by=940;
 // bolt with a hollow in it, so the key can go inside
 x.save();x.translate(sl*300+tug,0);box(x,60,by,960,210,12,lg(x,0,by,0,by+210,'#b98350','#855630'),6);tx(x,60,by,960,210,.6,'overlay',1.2,.14);box(x,240,by+92,800,80,6,'#1d110b',4);for(const p of PN)box(x,p-31,by-3,62,98,3,'#1d110b',4);x.restore();
 // housing with the pin shafts
 box(x,200,510,680,424,20,lg(x,0,510,0,934,'#8f6039','#5d3a20'),7);tx(x,200,510,680,424,.6,'overlay',.2,1.1);for(const p of PN)box(x,p-33,560,66,376,6,'#1d110b',5);
 // key
 x.save();x.translate(kx,-lift+(k>1?0:0));box(x,250,by+118,1000,44,8,lg(x,0,by+118,0,by+162,'#e8c48c','#a87c48'),5);for(const p of PN)box(x,p-20,by+97,40,28,4,'#d8b078',4);x.restore();
 PN.forEach((p,i)=>{const q=cl((d-i*.22)/.56),y=lerp(604,734,q*q)-lift;box(x,p-26,y,52,300,8,lg(x,p-26,0,p+26,0,'#d9a66e','#f0c890','#9a6b3c'),5)})}
// iron warded lock, side view: the key bit swings up between walls to push the bolt
function warded(t,o){const u=o.up;box(x,170,470,740,860,26,metal(x,170,470,910,1330),8);tx(x,170,470,740,860,.5,'overlay',.6,.6);box(x,270,640,540,590,10,'#0f1118',6);
 const wl=(X,Y,W_)=>{box(x,X,Y,W_,30,5,o.hot&&t%.24<.14?'#ff5b4a':metal(x,X,Y,X,Y+30),5)};
 // bolt
 x.save();x.translate(o.bolt*230,0);box(x,300,500,560,100,10,lg(x,0,500,0,600,'#dfe4ee','#8d95a6','#4a5060'),6);box(x,480,590,120,62,6,'#7b8396',5);x.restore();
 wl(270,860,150);wl(660,860,150);wl(270,980,190);wl(620,980,190);wl(270,760,110);wl(700,760,110);
 // key: shaft across the bottom, bit pointing up
 x.save();x.translate((1-sm(o.in))*-900,0);const y=1180,k=o.bit;box(x,-700,y-28,1420,56,18,lg(x,0,y-28,0,y+28,'#ffe2a0','#c8923e','#6b4517'),6);
 x.save();const h=lerp(60,o.top||430,u);poly(x,k=='fat'?[[330,y-20],[330,y-h],[750,y-h],[750,y-20]]:k=='thin'?[[505,y-20],[505,y-h+58],[470,y-h+58],[470,y-h],[610,y-h],[610,y-h+58],[575,y-h+58],[575,y-20]]:[[330,y-20],[330,y-h]],lg(x,330,0,750,0,'#f3cf7a','#c8923e','#8a5d24'),6);x.restore();x.restore();
 if(o.dust)for(let i=0;i<26;i++){const e=(t*1.4+i*.139)%1;x.globalAlpha=1-e;oval(x,(i%2?500:580)+(i%2?-1:1)*e*(60+i*7),y-250+(i*23)%200+e*e*260,5,4,'#ffe2a0',0)}x.globalAlpha=1}
// lever lock: every lever's gap must line up with the post. one lifted too far trips the spring
function levers(t,l,jam,pk,open=0){box(x,130,500,820,800,30,metal(x,130,500,950,1300,BR),8);tx(x,130,500,820,800,.5,'overlay',.6,.6);box(x,190,560,700,660,14,'#140d08',6);
 const post=sm(open);l.forEach((v,i)=>{const Y=690+i*128;x.save();x.translate(250,Y);x.rotate(-v*.13);const bad=jam&&i==1;poly(x,[[-28,-40],[500,-40],[500,-13],[430,-13],[430,13],[500,13],[500,40],[-28,40]],bad?lg(x,0,-40,0,40,'#ff8a70','#c23328'):lg(x,0,-40,0,40,'#f7dc98','#b9853a','#7a5220'),5);oval(x,0,0,17,17,'#4a5060',4);x.restore()});
 const px=812-post*62;box(x,px,640,56,520,8,lg(x,px,0,px+56,0,'#dfe4ee','#7b8396'),5);for(let i=0;i<4;i++)box(x,px-50,678+i*128,60,24,4,open>.5?'#8df0a8':'#c3cad8',4);
 // detector spring
 const sp=jam?1:0;strk(x,[[640,585],[700,600+sp*40,760-sp*20,590+sp*150]],16,LN);strk(x,[[640,585],[700,600+sp*40,760-sp*20,590+sp*150]],9,jam?'#ff5b4a':'#aab0c0');
 if(pk)tube(x,[[-60,1330],[pk[0]-90,1290,pk[0],pk[1]+90],[pk[0],pk[1]]],15,'#aab0c0',4)}
// the challenge lock, seen from the front: 18 sliders in a ring
const DP=(()=>{seed(77);return Array.from({length:18},()=>R(-1,1))})();
function ring(t,n,o={}){const X=540,Y=900,rot=(o.rot||0);oval(x,X,Y+20,452,452,'rgba(0,0,0,.45)',0);oval(x,X,Y,440,440,lg(x,150,500,930,1300,'#ffe6a6','#c8923e','#6b4517','#c8923e'),9);oval(x,X,Y,392,392,lg(x,930,500,150,1300,'#e9b95e','#7a5220'),5);
 x.save();x.translate(X,Y);x.rotate(rot);oval(x,0,0,360,360,rg(x,-90,-110,560,'#f3cf7a','#a8752c','#5e3c14'),7);oval(x,0,0,232,232,null,16,0,o.glow?'#fff3b8':'rgba(255,240,190,.35)');
 for(let i=0;i<18;i++){const ok=i<n,on=cl(n-i),wig=ok?0:Math.sin(t*2.2+i*1.9)*.12,off=(1-sm(on))*(DP[i]+wig)*62+(on>0&&on<1?Math.sin(on*30)*8:0);x.save();x.rotate(i/18*TAU);box(x,-23,-346,46,232,7,'#170d06',4);
  x.save();x.translate(0,off);box(x,-16,-316,32,172,6,ok?lg(x,-16,0,16,0,'#fff0b8','#ffc84a','#c08420'):lg(x,-16,0,16,0,'#cfd6e4','#8d95a6','#565d6e'),4);box(x,-20,-240,40,16,2,ok?'#fff':'#2a2f3c',2);x.restore();x.restore()}
 oval(x,0,0,104,104,rg(x,-26,-30,150,'#ffe6a6','#8a5d24'),7);oval(x,0,0,54,54,'#0d0804',6);box(x,-13,-86,26,50,4,'#0d0804',3);x.restore()}
function clockHud(a,b,col='#ffb35c'){x.save();x.setTransform(1,0,0,1,0,0);box(x,310,150,460,150,22,'rgba(10,9,16,.9)',2,'rgba(255,255,255,.22)');const wd=seg7(LG,a,0,-999,62,'#000');x.shadowColor=col;x.shadowBlur=16;seg7(x,a,540-wd/2,170,62,col);x.shadowBlur=0;T(b,540,272,31,'#e6e7f5',500);x.restore()}
// ---------- London shop window ----------
const SHOP=layer(1080,1920,g=>{seed(41);g.fillStyle='#4a4f63';g.fillRect(0,0,1080,1920);for(let r=0;r<50;r++)for(let q=-1;q<12;q++)box(g,q*96+(r%2)*48,r*34,94,32,3,hsl(14+R(-6,6),26,R(28,37)),1.4);
 box(g,70,430,940,1000,8,'#1d3b36',7);box(g,70,430,940,150,6,'#163029',6);box(g,120,610,840,690,4,'#e9c88a',6);g.fillStyle=lg(g,0,610,0,1300,'#8a6236','#d9a860');g.fillRect(124,614,832,682);tx(g,124,614,832,682,.35,'overlay',.7,.7);box(g,70,1300,940,130,6,'#1a332e',6);
 box(g,200,1180,680,120,8,'#5e1f2c',5);tx(g,200,1180,680,120,.4,'overlay',.3,.3);for(let i=0;i<13;i++)box(g,i*92-20,1500+((i%2)*4),90,46,8,hsl(228,8,R(34,44)),2);g.fillStyle='#2b2e3b';g.fillRect(0,1546,1080,400);tx(g,0,1546,1080,400,.6,'overlay',.8,.3);});
function padlock(X,Y,k,o=0){at(X,Y,k,()=>{x.save();x.translate(-62,-60);x.rotate(-o*.9);x.translate(62,60);strk(x,[[-62,-50],[-62,-150],[0,-226,62,-150],[62,-50]],42,LN);strk(x,[[-62,-50],[-62,-150],[0,-226,62,-150],[62,-50]],30,'#c3cad8');x.restore();oval(x,0,40,132,122,rg(x,-40,0,220,'#ffe6a6','#c8923e','#6b4517'),7);oval(x,0,40,52,52,rg(x,-12,28,70,'#ffe6a6','#8a5d24'),5);oval(x,0,40,20,20,'#0d0804',3)})}
const passer=(X,t,c,h)=>man(X,1560,1.02,t,{f:X>-999&&c.f||1,walk:1,coat:c.c,dark:c.d,skin:c.s,hat:h,hand:[40,-130]});
const PAS=[{c:'#6a3b3b',d:'#3a2020',s:'#e0ac84'},{c:'#3f5a78',d:'#22334a',s:'#8d5a3c'},{c:'#5a6b45',d:'#303a24',s:'#d99a6c'},{c:'#7a6248',d:'#443524',s:'#b57b52'}];
// ---------- room above the shop ----------
const ROOM=layer(1080,1920,g=>{seed(51);planks(g,0,0,1080,1420,9,3,[222,16,27],1);planks(g,0,1420,1080,500,6,3,[24,34,24]);box(g,640,520,290,430,8,'#5b3a24',7);box(g,664,544,242,382,4,'#cfe0ff',4);planks(g,110,1180,860,46,1,3,[26,44,36]);for(const a of[150,880])box(g,a,1226,42,330,4,'#54331f',4)});
const sc=[
// 0: an eye at the keyhole, then pull back: him outside, you inside
(t,g)=>{const c=.95,b=cue(1,0);if(t<c){const p=t/c;mac(BW,t,1.05+p*.12);box(x,330,500,420,820,40,metal(x,330,500,750,1320),9);tx(x,330,500,420,820,.6,'overlay',.6,.6);for(const [a,q]of[[372,545],[708,545],[372,1275],[708,1275]])oval(x,a,q,17,17,'#aab0c0',4);
  const kh=()=>{x.beginPath();x.arc(540,830,120,2.05,1.09);x.lineTo(640,1140);x.lineTo(440,1140);x.closePath()};kh();x.save();x.clip();x.fillStyle=lg(x,400,700,680,1140,'#8a5f48','#4a2e2a');x.fillRect(380,690,320,470);const bl=p>.62&&p<.76?.08:1,ex=Math.sin(t*9)>.2?22:-20;oval(x,540,850,108,62*bl,'#f6efe2',7);if(bl==1){oval(x,540+ex,850,42,42,rg(x,540+ex,850,44,'#c98a3a','#5e3410'),4);oval(x,540+ex,850,19,19,'#0a0608',0);oval(x,552+ex,836,9,9,'#fff',0)}x.lineCap='round';strk(x,[[425,770],[540,730,660,790]],22,'#2a1914');x.restore();kh();x.lineWidth=16;x.lineJoin='round';x.strokeStyle='#0c0910';x.stroke();
  lights('rgb(96,92,120)',[{x:540,y:850,r:620,c:'rgba(255,190,120,1)',bloom:'rgba(255,170,90,.25)',br:240}]);film(t,1.2);return}
 const p=sm((t-c)/1.1),q=sm((t-b)/(S[1]-b));look(lerp(500,560,p)+q*90,lerp(1130,1090,p),lerp(3.1,1.28,p)+q*.55,t);world(t,g,{lock:null});
 thief(300+Math.sin(g*1.6)*6,g,{hand:[86,-150],item:lantern(g),lean:.04,lx:1});you(740-q*40,g,{hand:t<b?[62,-170]:[70+Math.sin(t*14)*8,-176],wide:t<b,mouth:t<b?'o':0,lx:1,item:t>b?()=>{box(x,-10,-20,52,40,6,'#a8703e',3)}:0});
 wlight(g,{thief:[376,1230]});film(t);if(t>c+.5&&t<b+.3){tag(P(t,c+.5,.25),270,560,'THIEF',0,[...w2s(300,1040)]);tag(P(t,c+.85,.25),800,560,'YOU',0,[...w2s(735,1040)])}},
// 1: wood
(t,g)=>{const a=cue(3,1),k=w(3,'key',1),z=cue(4,1);if(t<z-.05){const d=cl((t-w(2,'drop',1)+.1)/.85),kk=t<k-.5?0:t<k+.15?(t-k+.5)/.65:1+cl((t-k-.2)/.45),tug=t>a&&t<k-.4?Math.sin((t-a)*34)*9*cl((t-a)*3):0;
  mac(BW,t,1.0+t*.02);pinlock(t,d,kk,sm((t-k-.75)/.4),tug);lights('rgb(120,110,120)',[{x:540,y:860,r:1000,c:'rgba(255,205,140,1)'}]);film(t);tag(P(t,.25)*(1-P(t,a-.1,.2)),540,300,'WOODEN LOCK','about 4,000 years old');if(t>k-.1)tag(P(t,k-.1),540,300,'KEY LIFTS THE PINS')}
 else{const h=w(4,'breaks',1)+.1,e=t-h;look(470,1120,1.75,t);shake(t,h,14);world(t,g,{lock:e<0?0:null});const sw=e<0?-1.1+Math.sin(cl((h-t)*3)*1.5)*-.3:.75*Math.exp(-e*1.2);
  if(e>0){x.save();x.fillStyle='#100b14';poly(x,[[494,1060],[530,1075],[562,1056],[562,1200],[532,1180],[494,1205]],'#100b14',3);x.restore();for(let i=0;i<16;i++){const v=140+i*37%260,A=i*2.4;at(528+Math.cos(A)*v*e,1130+Math.sin(A)*v*e-120*e+700*e*e,1,()=>box(x,-16,-5,32,10,2,i%2?'#b98350':'#7a4a26',2),e*9+i)}}
  man(370,GY-8,.88,g,{hood:1,coat:'#5a4668',dark:'#2e2338',skin:'#c99a78',hand:e<0?[20,-330]:[104,-206],item:()=>{x.rotate(sw);axe()}});you(720+cl(e*5)*30,g,{hand:[50,-290],wide:1,mouth:'o'});wlight(g,{thief:[300,1130]});film(t)}},
// 2: iron with walls inside
(t,g)=>{const a=cue(6,2),h=w(6,'hits',2),f=cue(7,2),s=w(7,'slips',2);if(t<w(5,'hide',2)-.1){look(560+t*20,1110,1.5+t*.12,t);world(t,g,{door:1,lock:1});thief(300,g,{hand:[70,-120],nod:-.1});you(720,g,{hand:[64,-190+Math.sin(t*12)*22],item:()=>{x.rotate(-.5);box(x,-7,-62,14,72,3,'#7a4a26',3);box(x,-28,-86,56,30,5,metal(x,0,-86,0,-56),3)}});blow(t%.55,.05,'#ffd06a',566,1130,9,.26);wlight(g);film(t);return}
 mac(BS,t,1+t*.012);let o={up:.3,bolt:0,in:0,bit:'fat'};
 if(t<a-.05){}else if(t<f-.05){o.in=cl((t-a+.05)/.4);o.up=t<h-.15?.35*sm((t-a-.35)/.4):.35+.12*Math.abs(Math.sin((t-h)*13))*Math.exp(-(t-h)*1.4);o.hot=t>h&&t<h+.8;shake(t,h,14)}
 else{o.bit=t<w(7,'files',2)+.55?'fat':'thin';o.in=1;const fl=t<s-.12;o.dust=t>w(7,'files',2)-.1&&fl;o.up=fl?.4+(o.dust?Math.sin(t*40)*.01:0):.4+.6*sm((t-s+.12)/.55);o.top=545;o.bolt=sm((t-s-.35)/.35)}
 warded(t,o);lights('rgb(104,110,140)',[{x:540,y:900,r:1000,c:'rgba(255,215,165,1)'},...(o.hot?[{x:540,y:930,r:420,c:'rgba(255,60,40,.8)',bloom:'rgba(255,60,40,.3)',br:300}]:[])]);film(t);
 if(t<a)tag(P(t,w(5,'hide',2)+.1),540,310,'IRON LOCK','used since Roman times');if(t>w(5,'walls',2)&&t<a)tag(P(t,w(5,'walls',2),.2),540,1140,'WALLS',0,[690,995]);if(t>h&&t<f)tag(P(t,h,.12),540,310,'BLOCKED');if(t>s+.3)tag(P(t,s+.3,.15),540,310,'OPEN','skeleton key')},
// 3: the trap
(t,g)=>{const a=cue(9,3),j=w(9,'jams',3),b=cue(10,3),n=cue(11,3);if(t<b-.05){mac(BS,t,1+t*.014);shake(t,j,24);const jam=t>j,q=cl((t-a)/.9),l=[.12,.05,.2,.1].map((v,i)=>i==1?v+(jam?1.1:q*.75):v+Math.sin(t*3+i)*.02);const p=t>a-.1?[520-(1-sm((t-a+.1)/.4))*500,868-(jam?75:q*48)]:0;levers(t,l,jam,p);lights('rgb(112,104,116)',[{x:540,y:900,r:1000,c:'rgba(255,215,150,1)'},...(jam?[{x:600,y:800,r:640,c:'rgba(255,40,30,.75)',bloom:'rgba(255,40,30,.35)',br:420}]:[])]);film(t);if(t<a-.1)tag(P(t,.2),540,310,'TRAP LOCK','invented in 1818');if(jam)tag(P(t,j,.1),540,310,'JAMMED','and it tells you someone tried')}
 else{look(540,985,1.05+(t-b)*.03,t);x.drawImage(CELL,0,0);const no=t>n;man(520,1430,1.55,g,{sit:1,f:1,coat:'#8d8a80',dark:'#5a584f',skin:'#d3a07c',hair:'#6b5a4a',beard:'#6b5a4a',hand:no?[92,-104]:[104+Math.sin(t*16)*4,-168],nod:no?.28:.08,ly:2,lx:1});box(x,672,1112+(no?60:0),110,110,12,metal(x,672,1112,782,1222,BR),5);oval(x,727,1160+(no?60:0),12,12,'#0c0910',2);if(!no)strk(x,[[690,1172],[727,1160]],7,'#c3cad8');
  lights('rgb(104,114,150)',[{poly:[[700,300],[900,300],[760,1500],[160,1500]],flat:1,c:'rgba(190,210,255,.55)'},{x:760,y:1240,r:520,c:'rgba(255,190,110,.9)',bloom:'rgba(255,170,80,.2)',br:120}]);film(t,1.1);tag(P(t,b+.2),340,310,no?'STILL LOCKED':'PRIZE: FREEDOM')}},
// 4: 25 minutes
(t,g)=>{const a=w(13,'later',4)-.65,q=cl((t-.9)/(a+.65-.9)),m=25*Math.pow(q,1.15),op=q>=1;look(540,980,1.05+t*.03,t);if(!op||t<a+.95){x.drawImage(HALL,0,0);for(let i=0;i<5;i++)man(90+i*225,1290,.92,g+i*2,{f:i<2?1:-1,coat:PAS[i%4].c,dark:PAS[i%4].d,skin:PAS[i%4].s,hat:i%2==0,hand:[40,-130],wide:op,mouth:op?'o':0});
  planksB();man(400,1560,1.45,g,{sit:1,coat:'#2f3550',dark:'#1a1e30',skin:'#e0ac84',hair:'#2a1a12',hand:[118+Math.sin(t*15)*(op?0:4),-196],nod:.1,ly:1});box(x,560,1200,170,150,14,metal(x,560,1200,730,1350,BR),6);oval(x,645,1266,16,16,'#0c0910',3);strk(x,[[590,1284],[645,1266]],9,'#c3cad8');if(op)blow(t,a+.65,'#ffd06a',645,1270);
  lights('rgb(150,150,170)',[{x:560,y:1100,r:900,c:'rgba(255,225,180,.8)'}]);film(t)}
 else{const e=t-a-.95;mac(BS,t,1.02);levers(t,[0,0,0,0],0,[520,850],cl(e/.15));lights('rgb(125,115,116)',[{x:540,y:900,r:1000,c:'rgba(255,215,150,1)',bloom:'rgba(255,210,110,.2)',br:500}]);film(t)}
 if(t>.2)clockHud(op?'25:00':String(Math.floor(m)).padStart(2,'0')+':'+String(Math.floor(m*60)%60).padStart(2,'0'),op?'open. London, 1851':'London, 1851',op?'#ff6a55':'#ffb35c')},
// 5: the last lock
(t,g)=>{const a=cue(15,5),p=w(16,'perfect',5),z=1.5-.5*sm(t/1.3);mac(VEL,t,z+Math.max(0,t-a)*.03,540,900);const n=t>p-.2?cl((t-p+.2)/.4):0;ring(t,n,{rot:-.12+t*.012});lights(`rgb(${40+sm(t/1.2)*80|0},${36+sm(t/1.2)*72|0},${60+sm(t/1.2)*50|0})`,[{x:400+t*50,y:700,r:900,c:'rgba(255,214,140,1)',bloom:'rgba(255,200,110,.16)',br:480}]);film(t,1.1);
 if(t>w(14,'one',5)&&t<a-.1)tag(P(t,w(14,'one',5)),540,300,'THE LAST LOCK');if(t>=a-.1)tag(P(t,a-.1,.15),540,300,'18 SLIDERS',t>p-.2?'1 set, 17 to go':0)},
// 6: 61 years in a window
(t,g)=>{const s=w(17,'sixty-one',6),n=cue(18,6),q=cl((t-.35)/(n-.1)),yr=Math.round(1790+61*sm(q)),dn=.5+.5*Math.cos(q*TAU*5);look(540,1010,1.07+t*.012,t);x.drawImage(SHOP,0,0);box(x,215,640,650,190,10,'#f4e7c8',6);T('OPEN THIS LOCK',540,702,58,'#3a1f16');T('WIN 200 GUINEAS',540,770,48,'#8a2a2a');T('LOCKS',540,508,84,'#e9c88a');padlock(540,1090,1.0);
 for(let i=0;i<9;i++){const d=i%2?-1:1,X=((t*430+i*331)%1900)-400,Z=d>0?X:1080-X;if(t<n-.1||1){x.save();x.globalAlpha=1;man(Z,1600+(i%3)*50,1.25,g*1.5+i,{f:d,walk:1,coat:PAS[i%4].c,dark:PAS[i%4].d,skin:PAS[i%4].s,hat:i%3==0,hand:[40,-130]});x.restore()}}
 const k=112+dn*70|0;lights(`rgb(${k},${k+4},${k+34})`,[{room:[124,614,832,682],x:540,y:980,r:760,c:'rgba(255,205,130,1)'},{x:540,y:1000,r:600,c:'rgba(255,190,110,.35)',bloom:'rgba(255,190,100,.14)',br:420}]);film(t);clockHud(String(yr),t>n?'nobody has won':'year')},
// 7: thirty days alone
(t,g)=>{const c1=cue(20,7),c2=cue(21,7),c3=cue(22,7),v=[[0,0],[c1,8],[c1+.7,10],[c2,28],[c2+.8,30],[c3,48],[c3+.7,50],[S[8]-S[7]-.25,50.8]];let h=0;for(let i=1;i<v.length;i++)if(t>=v[i-1][0])h=lerp(v[i-1][1],v[i][1],cl((t-v[i-1][0])/(v[i][0]-v[i-1][0])));
 const room=t<c1+.75||(t>c2-.05&&t<c2+.6);if(room){look(540,1000,1.06+t*.02,t);x.drawImage(ROOM,0,0);const sky=.5+.5*Math.cos(h*1.3);box(x,664,544,242,382,4,`rgb(${40+sky*150|0},${55+sky*150|0},${110+sky*130|0})`,4);strk(x,[[785,544],[785,926]],9,'#5b3a24');strk(x,[[664,735],[906,735]],9,'#5b3a24');
  const tired=t>c2-.1;man(330,1540,1.5,g,{sit:1,coat:tired?'#d8d2c4':'#2f3550',dark:tired?'#9a9486':'#1a1e30',skin:'#e0ac84',hair:'#2a1a12',hand:[150+Math.sin(t*13)*5,-270],nod:tired?.2:.08,ly:1});padlock(600,1098,.62);strk(x,[[520,1130],[600,1122]],8,'#c3cad8');box(x,770,1100,50,80,6,'#f4e7c8',4);oval(x,795,1072,9,22+Math.sin(g*16)*3,'#fff1b0',0);
  lights(`rgb(${100+sky*50|0},${104+sky*50|0},${138+sky*40|0})`,[{x:795,y:1080,r:760,c:'rgba(255,190,110,1)',bloom:'rgba(255,170,80,.4)',br:170}]);film(t)}
 else{const n=h<20?cl((h-6)/6)*4:h<40?4+cl((h-28)/3)*5:9+cl((h-46)/5)*8.0;const dr=t>c3?(t-c3):0;mac(VEL,t,1.02+dr*.16);ring(t,Math.min(17,n),{rot:-.12+Math.sin(t*2)*.01});strk(x,[[540+30,1920],[560,1300,540,960]],22,LN);strk(x,[[540+30,1920],[560,1300,540,960]],13,'#c3cad8');lights('rgb(98,88,104)',[{x:540,y:900,r:900-dr*120,c:'rgba(255,214,140,1)'}]);film(t,1.1+dr*.4)}
 if(t>=c1-.1){const H=Math.floor(h);clockHud(String(H).padStart(2,'0')+':'+String(Math.floor(h*60)%60).padStart(2,'0'),'hours of picking')}else tag(P(t,.3),540,300,'30 DAYS','just him and the lock')},
// 8: click
(t,g)=>{const o=w(24,'open',8),e=sm(t/.28);if(t<cue(24,8)-.02||0){mac(VEL,t,1.35-.3*sm(t/.5));shake(t,.02,20);ring(t,18,{rot:-.12+e*.9,glow:1});lights('rgb(150,130,110)',[{x:540,y:900,r:1100,c:'rgba(255,225,150,1)',bloom:'rgba(255,215,120,.5)',br:700}]);blow(t,.02,'#fff3b8');film(t,.8)}
 else{const q=t-cue(24,8);mac(VEL,t,1.0+q*.03);x.save();x.translate(540,900);for(let i=0;i<16;i++){x.rotate(TAU/16);x.fillStyle='rgba(255,205,110,.10)';poly(x,[[0,0],[-90,-1300],[90,-1300]],'rgba(255,205,110,.10)',0)}x.restore();padlock(540,900,2.3,back(cl((t-o+.05)/.3)));lights('rgb(135,118,116)',[{x:540,y:860,r:1000,c:'rgba(255,220,150,1)',bloom:'rgba(255,205,110,.22)',br:640}]);film(t)}
 clockHud('51:00','hours, over 16 days','#8df0a8')},
// 9: back to the bench, and he is already outside
(t,g)=>{const L=S[10]-S[9],p=sm((t-L+.75)/.75);look(lerp(620,496,p),lerp(1090,1137,p),1.35+t*.05+p*p*5.5,t);world(t,g,{door:1,lock:3});thief(300,g,{hand:[86,-150],item:lantern(g),lx:1});you(730,g,{hand:[60+Math.sin(t*12)*5,-190+Math.sin(t*12)*20],item:()=>{x.rotate(-.5);box(x,-7,-62,14,72,3,'#7a4a26',3);box(x,-28,-86,56,30,5,metal(x,0,-86,0,-56),3)}});blow(t%.52,.05,'#ffd06a',566,1130,9,.26);wlight(g,{thief:[376,1230]});film(t)}];
const CELL=layer(1080,1920,g=>{seed(61);for(let r=0;r<26;r++)for(let q=-1;q<8;q++)box(g,q*150+(r%2)*75,r*60,148,58,8,hsl(222+R(-8,8),9,R(30,41)),2.4);tx(g,0,0,1080,1500,.6,'multiply',.7,.7);planks(g,0,1430,1080,490,5,3,[28,18,26]);box(g,690,380,220,250,8,'#a9c0ee',8);for(let i=0;i<4;i++)box(g,722+i*46,380,15,250,3,'#23262f',3);box(g,300,1290,330,34,6,'#5b3a24',5);for(const a of[325,580])box(g,a,1324,26,110,3,'#47301f',4)});
const HALL=layer(1080,1920,g=>{seed(71);g.fillStyle=lg(g,0,0,0,1300,'#8fb6d8','#d6e6ee');g.fillRect(0,0,1080,1920);for(let i=0;i<13;i++)strk(g,[[i*90,0],[i*90,1100]],i%3?4:12,i%3?'rgba(60,90,120,.5)':'#3f6a86');for(let r=0;r<7;r++){g.beginPath();g.arc(540,760,760-r*92,Math.PI,0);g.lineWidth=r?5:16;g.strokeStyle=r?'rgba(60,90,120,.55)':'#3f6a86';g.stroke()}for(let r=0;r<8;r++)strk(g,[[0,300+r*110],[1080,300+r*110]],3,'rgba(60,90,120,.45)');for(let i=0;i<4;i++){const c=['#a83a3a','#e0b64a','#3f6a86','#5a7a45'][i];poly(g,[[90+i*250,380],[230+i*250,380],[230+i*250,560],[160+i*250,610],[90+i*250,560]],c,3)}planks(g,0,1290,1080,630,7,3,[28,32,38])});
const TB=layer(1080,120,g=>{seed(12);planks(g,0,0,640,60,1,3,[26,46,36])});const planksB=()=>{x.drawImage(TB,360,1350);for(const a of[380,900])box(x,a,1408,42,260,4,'#54331f',4)};
const OVER=(t)=>words(t,1440);
function wipe(){}
