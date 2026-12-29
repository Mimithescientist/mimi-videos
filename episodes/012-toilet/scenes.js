// You build a toilet. ONE cutaway house the whole time; every fix is added to it and stays, until it is the one in your bathroom.
KEY=new Set('why always hole pouring pipe pit cesspit clogs tank chain cistern smell bend trap hundred raining ball float valve floor river everybody parliament curtains tunnel sewer handle house your'.split(' '));
const GY=1200,OX=-750,OY=250;
// ---------- the world ----------
function base(now){return layer(3375,3000,g=>{g.scale(1.5,1.5);g.translate(-OX,-OY);seed(now?8:4);
 g.fillStyle=now?lg(g,0,OY,0,GY,'#6fb4e6','#a9d6ee','#e6f1ea'):lg(g,0,OY,0,GY,'#27345f','#46558c','#7d84a8');g.fillRect(OX,OY,2250,GY-OY);
 if(!now)for(let i=0;i<70;i++)oval(g,R(OX,1500),R(OY,900),R(.8,2),R(.8,2),'rgba(255,255,255,.7)',0);
 for(let i=0;i<20;i++){const a=OX+i*118+R(-20,20),h=R(150,330),c=hsl(228,now?14:20,now?R(58,68):R(17,25));poly(g,[[a-60,GY],[a-60,GY-h],[a,GY-h-R(30,80)],[a+60,GY-h],[a+60,GY]],c,1.6);for(let j=0;j<4;j++)box(g,a-34+(j%2)*42,GY-h+26+(j>>1)*54,18,26,2,now?'rgba(255,255,255,.45)':rnd()>.4?'rgba(255,200,110,.75)':'#1a1f38',1)}
 // big building across the river
 const B=now?'#c2a878':'#6d6476';box(g,-660,800,450,400,2,B,2.5);tx(g,-660,800,450,400,.5,'overlay',.3,.3);for(let i=0;i<10;i++)poly(g,[[-660+i*45,800],[-660+i*45,768],[-648+i*45,744],[-636+i*45,768],[-636+i*45,800]],B,2);box(g,-740,560,84,640,2,B,2.5);tx(g,-740,560,84,640,.5,'overlay',.3,.3);poly(g,[[-746,560],[-698,440],[-650,560]],'#3c3a4c',2.5);oval(g,-698,620,28,28,'#f6e9c0',3);strk(g,[[-698,620],[-698,602]],3,LN);strk(g,[[-698,620],[-684,626]],3,LN);
 // ground
 soil(g,OX,GY,2250,1050,2.4);if(now)for(let i=0;i<260;i++){const a=R(OX,1500);if(a>-200&&a<60)continue;strk(g,[[a,GY+2],[a+R(-4,4),GY-R(6,15)]],2.4,hsl(R(88,110),42,R(34,48)))}
 // river channel with stone banks
 g.clearRect(0,0,0,0);g.fillStyle=now?'#7a93a4':'#2b3350';g.fillRect(-190,GY-2,250,560);tx(g,-190,GY-2,250,560,.4,'overlay',.4,.4);for(const X of[-222,60])for(let r=0;r<20;r++)box(g,X-(r%2)*8,GY-6+r*28,40,27,4,hsl(228,8,R(36,48)),2);
 // house: walls, room, roof
 if(now){g.fillStyle=lg(g,640,640,640,1200,'#bfe3df','#d8efe9');g.fillRect(640,640,520,560);for(let r=0;r<9;r++)for(let q=0;q<13;q++)box(g,641+q*40,840+r*40,39,39,3,hsl(174,R(28,36),R(80,88)),.8,'rgba(60,110,110,.45)');box(g,640,828,520,13,2,'#4b9c96',1.5);box(g,690,690,130,110,6,'#fff',4);box(g,698,698,114,94,3,lg(g,698,698,812,792,'#a9dcf2','#e8f8ff'),2);
  box(g,650,905,14,90,4,'#d9b98a',1.5);box(g,652,912,58,100,6,'#ff9d7a',2)}
 else{planks(g,640,640,520,560,9,1.4,[26,34,30],1);box(g,690,700,96,96,4,'#5b3a24',4);box(g,697,707,82,82,2,'#3c4c80',2);strk(g,[[738,707],[738,789]],4,'#5b3a24')}
 box(g,612,600,30,612,2,hsl(20,now?34:22,now?56:33),2.5);box(g,1158,600,30,612,2,hsl(20,now?34:22,now?56:33),2.5);for(let r=0;r<30;r++)for(const X of[613,1159])strk(g,[[X,606+r*20],[X+28,606+r*20]],1.6,'rgba(0,0,0,.35)');
 planks(g,612,1192,576,24,1,1.4,[24,38,now?40:27]);planks(g,612,618,576,24,1,1.4,[24,38,25]);poly(g,[[575,622],[900,415],[1225,622]],now?'#b5553f':'#40272a',3);g.save();g.beginPath();g.moveTo(575,622);g.lineTo(900,415);g.lineTo(1225,622);g.clip();tx(g,575,415,650,210,.6,'overlay',.3,.3);for(let r=1;r<9;r++)strk(g,[[560,622-r*24],[1240,622-r*24]],2,'rgba(0,0,0,.3)');g.restore()})}
const OLD=base(0),NOW=base(1);
const BRK=layer(2250,420,g=>{seed(19);g.fillStyle='#2a1c1c';g.fillRect(0,0,2250,420);for(let r=0;r<21;r++)for(let q=-1;q<48;q++)if(r<4||r>16)box(g,q*48+(r%2)*24,r*20,46,19,2,hsl(14+R(-6,6),34,R(27,38)),1.2);g.fillStyle=lg(g,0,80,0,340,'#17121c','#2c2330');g.fillRect(0,80,2250,260);for(let i=0;i<24;i++){g.beginPath();g.ellipse(i*96+20,210,26,130,0,-1.57,1.57);g.lineWidth=5;g.strokeStyle='rgba(160,100,80,.35)';g.stroke()}});
// ---------- pipes ----------
const arc=(X,Y,r,a,b,n=12)=>Array.from({length:n+1},(_,i)=>{const q=a+(b-a)*i/n;return[X+Math.cos(q)*r,Y+Math.sin(q)*r]});
const PI=Math.PI,P0=[[905,1172],[905,1425]],P1=[[905,1172],[905,1272],...arc(945,1272,40,PI,0),[985,1250],...arc(1020,1250,35,PI,2*PI),[1055,1425]],FL=[[1055,784],[1055,1062],...arc(1030,1062,25,0,PI/2,6),[962,1094]],RV=[[880,1452],[60,1478]],SW=[[1055,1400],[1055,1870]],MP=[[990,1196],[990,1870]];
const len=p=>{let s=0;for(let i=1;i<p.length;i++)s+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return s};
function part(p,a,b){const L=len(p),A=a*L,B=b*L;let s=0,o=[];for(let i=1;i<p.length;i++){const d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]),q=v=>[lerp(p[i-1][0],p[i][0],v),lerp(p[i-1][1],p[i][1],v)];if(s+d>=A&&s<=B){if(!o.length)o.push(q(cl((A-s)/d)));o.push(q(cl((B-s)/d)))}s+=d}return o.length?o:[p[0],p[0]]}
const on=(p,u)=>part(p,0,cl(u)).slice(-1)[0];
function pipe(p,w=38,c='#9aa4b6',fr=1){const q=fr<1?part(p,0,fr):p;x.lineCap='butt';strk(x,q,w+6,LN);strk(x,q,w,c);strk(x,q,w-12,'#171420')}
const flowIn=(p,a,b,w=24,c='#5fc0ee')=>{if(b>a){const q=part(p,cl(a),cl(b));strk(x,q,w,c);strk(x,q,w*.35,'rgba(255,255,255,.35)')}};
function stink(p,t,n=9,max=1,k=1){for(let i=0;i<n;i++){const u=((t*.42+i/n)%1),[a,b]=on(p,u*max),s=(7+i%3*3)*k;x.globalAlpha=Math.min(1,u*5)*(max<1?cl((1-u)*4):1)*.9;oval(x,a+Math.sin(t*5+i*2)*6,b,s,s*.8,'#a6d24a',1.2);oval(x,a+Math.sin(t*5+i*2)*6-s*.3,b-s*.3,s*.3,s*.25,'rgba(255,255,255,.4)',0)}x.globalAlpha=1}
function cloud(X,Y,t,n,rx,ry,al=.8){for(let i=0;i<n;i++){const u=(t*.3+i*.137)%1,a=i*2.4;x.globalAlpha=al*Math.sin(u*PI);const px=X+Math.cos(a)*rx*(.3+.7*((i*37%10)/10)),py=Y-u*ry;oval(x,px+Math.sin(t*2+i)*8,py,13+i%4*4,10+i%4*3,'#a6d24a',1.2)}x.globalAlpha=1}
const mud=(X,Y,w,h,t)=>{x.fillStyle=lg(x,0,Y,0,Y+h,'#7a5a34','#4a331f');x.beginPath();x.moveTo(X,Y+h);for(let i=0;i<=12;i++)x.lineTo(X+w*i/12,Y+Math.sin(t*2+i)*2.5);x.lineTo(X+w,Y+h);x.fill();strk(x,Array.from({length:13},(_,i)=>[X+w*i/12,Y+Math.sin(t*2+i)*2.5]),3,'#a8824e');for(let i=0;i<5;i++){const u=(t*.6+i*.2)%1;oval(x,X+w*(.12+i*.19),Y+4-u*8,5*(1-u)+2,4*(1-u)+2,'#a8824e',1)}};
const mark=(p,X,Y,w_,h_)=>{if(p<=0)return;x.save();x.globalAlpha=sm(p);const o=(1-sm(p))*14;x.shadowColor='#ffd060';x.shadowBlur=22;x.beginPath();x.roundRect(X-o,Y-o,w_+2*o,h_+2*o,6);x.lineWidth=5/Math.max(1,CM.z*.8);x.strokeStyle='#ffd566';x.stroke();x.restore()};
const clank=(t,s,X,Y,z=.3)=>{const e=t-s;if(e<0||e>.4)return;for(let i=0;i<12;i++){const a=i/12*TAU,r=(70+e*600)*z;x.globalAlpha=1-e*2.5;strk(x,[[X+Math.cos(a)*r*.75,Y+Math.sin(a)*r*.75],[X+Math.cos(a)*r,Y+Math.sin(a)*r]],3,'#ffe08a')}x.globalAlpha=1};
// ---------- parts ----------
const PIT=()=>{box(x,862,1412,292,232,8,'#241712',3);for(let i=0;i<10;i++){box(x,852+i*31,1632,30,20,4,hsl(228,8,38+i%3*4),2)}for(let r=0;r<8;r++)for(const X of[846,1144])box(x,X,1412+r*28,24,27,4,hsl(228,8,36+(r*7)%9),2)};
function woodSeat(){planksW(828,1092,146,104);box(x,818,1080,166,16,5,'#9a6a40',3);oval(x,905,1086,34,5,'#120b08',2)}
const PW=layer(300,220,g=>{g.scale(2,2);seed(3);planks(g,0,0,150,110,4,1.2,[26,42,32],1)}),planksW=(X,Y,w_,h_)=>{x.drawImage(PW,X,Y,w_,h_);x.lineWidth=3;x.strokeStyle=LN;x.strokeRect(X,Y,w_,h_)};
function hopper(wl,t){poly(x,[[822,1084],[830,1150,884,1172],[884,1196],[926,1196],[926,1172],[968,1150,976,1084]],lg(x,822,0,976,0,'#dfe6ee','#ffffff','#aeb9c8'),3);poly(x,[[838,1090],[848,1142,892,1162],[892,1196],[918,1196],[918,1162],[952,1142,960,1090]],'#39414f',2.5);if(wl>0){x.save();x.beginPath();x.moveTo(838,1090);x.quadraticCurveTo(848,1142,892,1162);x.lineTo(892,1196);x.lineTo(918,1196);x.lineTo(918,1162);x.quadraticCurveTo(952,1142,960,1090);x.clip();x.fillStyle='#5fc0ee';x.fillRect(820,1196-wl*104,160,110);x.restore()}box(x,814,1076,170,13,6,'#8a5a34',3)}
// tank: X,Y top left. lv 0-1 water. o.ball float, o.over overflowing, o.tap 0-1, o.now porcelain
function tank(X,Y,w_,h_,lv,t,o={}){const sx=X+w_,wy=Y+h_-6-(h_-14)*Math.min(lv,1);
 strk(x,[[1160,Y+16],[sx-24,Y+16]],15,LN);strk(x,[[1160,Y+16],[sx-24,Y+16]],9,'#c08a4a');box(x,X,Y,w_,h_,5,o.now?'#f4f8fb':lg(x,X,Y,X,Y+h_,'#8d95a6','#4a5162'),3.5);box(x,X+7,Y+7,w_-14,h_-14,3,o.now?'#b9c7d4':'#1b1e2b',2);
 x.fillStyle=lg(x,0,wy,0,Y+h_,'#7fd0f5','#3a93c8');x.fillRect(X+8,wy+Math.sin(t*4)*1,w_-16,Y+h_-8-wy);strk(x,[[X+9,wy+Math.sin(t*4)],[sx-9,wy+Math.cos(t*4)]],2.5,'#dff4ff');
 box(x,sx-34,Y+9,16,18,3,'#d9a45a',2);if(o.tap)strk(x,[[sx-26,Y+27],[sx-26,Math.max(wy,Y+30)]],6*o.tap,'#9fe0fb');
 if(o.ball){const bx=X+32,by=Math.min(wy-3,Y+h_-22);strk(x,[[sx-28,Y+20],[bx,by]],4.5,LN);strk(x,[[sx-28,Y+20],[bx,by]],2.5,'#e6c070');oval(x,bx,by,14,14,rg(x,bx-4,by-5,20,'#ffb27a','#d9502e'),2.5)}
 if(o.over){for(const s of[X-2,sx+2])strk(x,[[s,Y+2],[s+(s<X?-3:3),Y+h_+12]],6,'#7fd0f5');for(let i=0;i<16;i++){const u=(t*1.3+i*.173)%1;x.globalAlpha=.9;strk(x,[[X-34+(i*41)%(w_+68),Y+h_+u*u*330],[X-34+(i*41)%(w_+68),Y+h_+12+u*u*330]],3.5,'#9fe0fb')}x.globalAlpha=1}}
const chain=(X,Y,l,sw=0)=>{for(let i=0;i<l/9;i++)oval(x,X+sw*i*.35,Y+i*9,2.6,4.6,null,1.8,0,'#d8c08a');box(x,X-5+sw*l/9*.35,Y+l,10,24,4,'#8a5a34',2)};
// today's toilet, cut open: the bend is inside the porcelain. lv: bowl water level offset
const TW=[[884,1150],...arc(918,1138,30,2.3,.5,8),[952,1132],...arc(971,1124,19,PI,2*PI,10),[990,1200]];
function modern(t,o={}){poly(x,[[814,1080],[814,1140,858,1160],[866,1198],[1016,1198],[1016,1080]],lg(x,814,0,1016,0,'#dfe8ef','#ffffff','#c6d2de'),3.5);
 poly(x,[[828,1088],[830,1136,868,1156],[892,1172,912,1160],[940,1136,944,1088]],'#cfdbe6',2.5);strk(x,TW,32,LN);strk(x,TW,26,'#aebccb');
 const wl=o.lv??1124;x.save();x.beginPath();x.rect(860,wl,102,80);x.clip();strk(x,TW,25,'#419fd2');x.restore();x.save();x.beginPath();x.moveTo(829,1088);x.quadraticCurveTo(830,1136,868,1156);x.quadraticCurveTo(892,1172,912,1160);x.quadraticCurveTo(940,1136,943,1088);x.closePath();x.clip();x.fillStyle=lg(x,0,wl,0,1172,'#8fdcfa','#3a9bd0');x.fillRect(820,wl+Math.sin(t*3)*.6,130,90);x.restore();
 strk(x,[[838,wl+Math.sin(t*3)*.6],[936,wl+Math.sin(t*3)*.6]],1.8,'#e8f9ff');
 if(o.go){strk(x,part(TW,.55,1),22,'#5fc0ee');for(const s of[832,940])strk(x,[[s,1090],[s+(s<900?14:-14),1126]],6,'#dff4ff')}
 box(x,808,1070,150,12,6,'#fff',3);if(o.lid!==0){x.save();x.translate(956,1072);x.rotate(.12);box(x,-6,-132,13,132,6,'#fff',3);x.restore()}}
// ---------- the whole house, from one state ----------
function house(t,g,s){{const I=s.now?NOW:OLD;x.drawImage(I,0,2250,3375,740,OX,2235,2250,493);x.drawImage(I,OX,OY,2250,2000)}
 // river water
 const rc=s.dirty||0;x.fillStyle=lg(x,0,1470,0,1750,rc?`rgb(${70+rc*50|0},${130-rc*20|0},${170-rc*110|0})`:'#5aa0c4','#27405a');x.fillRect(-184,1470,244,285);for(let i=0;i<5;i++)strk(x,[[-176+i*48+Math.sin(g+i)*8,1478+i%2*8],[-150+i*48+Math.sin(g+i)*8,1478+i%2*8]],3,'rgba(255,255,255,.35)');
 if(s.sewer){x.save();const p=sm(s.sewer);x.beginPath();x.rect(1500-2250*p,1840,2250*p,420);x.clip();x.drawImage(BRK,OX,1800,2250,420);x.fillStyle='#6b5230';x.fillRect(OX,2065,2250,75);for(let i=0;i<26;i++){const X=1500-((g*170+i*88)%2250);strk(x,[[X,2072+i%3*16],[X-34,2072+i%3*16]],4,'rgba(200,170,110,.5)')}x.restore();if(p<1){const X=1500-2250*p;for(let i=0;i<9;i++)oval(x,X+R(-10,50),1880+i*30,R(12,30),R(10,24),hsl(24,28,28),2)}}
 // hole in the yard
 if(s.hole){poly(x,[[330,1200],[336,1330,388,1330],[440,1330,446,1200]],'#1d110c',3);mud(345,1296,88,30,g)}
 if(s.nbr)for(const X of[-420,-540,180,320,470]){const L=X<-200;pipe([[X,1200],[X,1440],[L?-190:62,1478]],24,'#7d8697');flowIn([[X,1200],[X,1440],[L?-190:62,1478]],(g*.8+X*.01)%1-.25,(g*.8+X*.01)%1,12,'#8a6a3c')}
 if(s.sewer>=.9)for(const X of[180,320,470])pipe([[X,1200],[X,1860]],24,'#7d8697');
 if(s.river){pipe(RV,36,'#9aa4b6',s.river);if(s.river>=1){flowIn(RV,(g*.7)%1.3-.3,(g*.7)%1.3,20,'#8a6a3c');}}
 if(s.pit!=null){PIT();mud(872,1628-s.pit*212,272,s.pit*212+4,g)}
 const bend=s.bend||0;
 if(s.stage>=2&&!s.now){if(s.sewer>=.9)pipe(SW);pipe(bend?P1:P0);if(bend){x.save();x.beginPath();x.rect(880,1252,130,90);x.clip();strk(x,P1,25,'#4aa9da');x.restore();strk(x,[[893,1253+Math.sin(g*3)],[917,1253]],2.5,'#dff4ff');strk(x,[[973,1253],[997,1253+Math.sin(g*3)]],2.5,'#dff4ff')}
  if(s.clog){for(let i=0;i<7;i++)oval(x,905+Math.sin(i*2)*5,1218+i*8,13,8,'#7a5a34',1.5)}
  if(s.fl>0){const f=s.fl;flowIn(FL,f*2-1.2,f*2.6,15);flowIn(bend?P1:P0,f*2-1,f*2-.25)}}
 if(s.now){pipe(MP);if(s.go)flowIn(MP,(g*1.4)%1.2-.4,(g*1.4)%1.2,22)}
 // flush pipe and tank
 if(s.tank!=null){const d=s.down||0,k=sm(d),X=lerp(1000,962,k),Y=lerp(690,962,k)-(1-back(cl(s.tank)))*260,H=lerp(94,112,k),W_=lerp(112,98,k);if(k<.1){strk(x,FL,22,LN);strk(x,FL,16,'#9aa4b6');strk(x,FL,8,'#171420');if(s.fl>0)flowIn(FL,s.fl*2-1.2,s.fl*2.6,9)}
  tank(X,Y,W_,H,s.lv??.8,g,{ball:s.ball,over:s.over,tap:s.tap,now:s.now});if(k<.1)chain(932,Y+30,s.pull?210:180,Math.sin(g*2)*.5);if(k<.1)strk(x,[[930,Y+30],[1010,Y+20]],6,'#7b8396');if(s.now){box(x,X-4,Y-10,W_+8,13,5,'#fff',3);box(x,X-13,Y+22+(s.press?6:0),22,9,4,'#d8dee6',2.5)}}
 if(s.stage==1)woodSeat();if(s.stage>=2&&!s.now)s.stage==2&&s.wood?woodSeat():hopper(s.bowl||0,g);if(s.now)modern(g,{lv:s.wl,go:s.go});
 if(s.now&&s.cat!==0){const X=1010,Y=952,b=Math.sin(g*1.8)*1.2;oval(x,X+4,Y-15-b*.5,30,16+b,'#f39a3c',2.5);oval(x,X-24,Y-15,14,12,'#ffab4a',2.5);poly(x,[[X-36,Y-21],[X-34,Y-36],[X-26,Y-27]],'#ffab4a',2);poly(x,[[X-22,Y-27],[X-14,Y-36],[X-12,Y-21]],'#ffab4a',2);strk(x,[[X-32,Y-14],[X-28,Y-12,X-25,Y-14]],2,LN)}
 // things in the room
 if(!s.now){const L=[1125,1010];box(x,L[0]-22,L[1]+26,46,8,2,'#6b4227',2);box(x,L[0]-10,L[1]-16,20,42,5,'#ffd98a',2.5);oval(x,L[0],L[1]+6,4,9+Math.sin(g*15),'#fff',0)}
 else{box(x,790,1010,30,8,3,'#8d95a6',2);oval(x,805,1026,17,17,'#fff',2.5);oval(x,805,1026,6,6,'#c9b08a',1.5);poly(x,[[690,1196],[684,1150],[736,1150],[730,1196]],'#d9774e',2.5);for(let i=0;i<7;i++)poly(x,[[710,1152],[690+i*7-10,1110,686+i*8-8,1090+Math.abs(3-i)*9],[704+i*3,1120,712,1152]],hsl(140,38,32+i*3),1.5)}}
function lit(g,s,o={}){const f=1+Math.sin(g*13)*.02+Math.sin(g*7.7)*.03;if(s.now){lights('rgb(206,206,214)',[{x:905,y:1000,r:700,c:'rgba(255,240,210,.35)'},{x:930,y:1500,r:700,c:'rgba(255,225,190,.3)'}]);return}
 lights(o.amb||'rgb(140,146,186)',[{room:[640,640,520,560],x:1040,y:960,r:600*f,c:'rgba(255,196,120,1)',bloom:'rgba(255,170,80,.3)',br:150},{x:980,y:1420,r:460,c:'rgba(255,214,170,.6)'},...(o.L||[])]);motes(g,650,700,500,450,20)}
const you=(X,g,o={})=>man(X,GY-6,.84,g,{f:1,coat:'#3f7f86',dark:'#22474f',skin:'#c98a5e',...o});
const rain=(t,n=90)=>{x.save();x.setTransform(1,0,0,1,0,0);for(let i=0;i<n;i++){const u=(t*1.9+i*.0377)%1,X=(i*173)%1240-60-u*120;strk(x,[[X,u*1500-60],[X-9,u*1500]],3.5,'rgba(190,220,255,.5)')}x.restore()};
// label pinned to a world point
const lab=(p,X,Y,a,b,wx,wy)=>tag(p,X,Y,a,b,wx!=null?w2s(wx,wy):0);
const mv=(t,K)=>{let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const [a,b]=[K[i],K[i+1]||K[i]],p=b[0]>a[0]?sm((t-a[0])/(b[0]-a[0])):1;look(lerp(a[1],b[1],p),lerp(a[2],b[2],p),lerp(a[3],b[3],p),t)};
const sc=[
// 0 the question: today's toilet, cut open
(t,g)=>{const b=cue(1,0),s={now:1,stage:9,tank:1,down:1,lv:.86,ball:1,cat:0};mv(t,[[0,900,1108,5.0],[b,915,1112,4.1],[S[1],930,1090,2.7]]);house(t,g,s);lit(g,s);film(t,.8);const p=P(t,.12,.2)*(1-P(t,b+.2,.3));if(p>0){x.save();x.globalAlpha=.6+.4*Math.sin(t*7);mark(p,832,1118,108,50);x.restore();lab(p,540,470,'WHY?',0,886,1126)}},
// 1 a hole in the yard
(t,g)=>{const s={stage:0,hole:1};mv(t,[[0,470,1010,1.25],[cue(3,1),410,1090,1.75],[S[2]-S[1],410,1100,1.85]]);house(t,g,s);you(545,g,{f:-1,mouth:'sad',nod:.12,hand:[46,-150],item:lantern(g),lean:.05});rain(t);lights('rgb(108,120,170)',[{room:[640,640,520,560],x:1040,y:960,r:600,c:'rgba(255,196,120,.9)'},{x:500,y:1110,r:330,c:'rgba(255,190,110,1)',bloom:'rgba(255,170,80,.35)',br:130},{x:388,y:1260,r:200,c:'rgba(255,200,140,.5)'}]);film(t);lab(P(t,w(2,'hole',1)),420,420,'YOUR TOILET',0,388,1206)},
// 2 inside, pipe, pit, clog
(t,g)=>{const a=w(4,'pipe',2),b=cue(5,2),c=cue(6,2),k=w(6,'clogs',2),pit=t>a+.2?.22:0,s={stage:t<.15?0:1,pit:t>a+.35?.2:null,clog:t>k-.35};if(t>a-.1){s.stage=2;s.wood=1}
 mv(t,[[0,860,1050,1.7],[a,890,1180,1.65],[b,960,1330,1.85],[c,930,1240,2.2],[S[3]-S[2],915,1235,2.6]]);if(t>=a-.1&&t<a+.35){const q=(t-a+.1)/.45;x.save();house(t,g,{...s,stage:1});pipe(P0,38,'#9aa4b6',q);x.restore();woodSeat()}else house(t,g,s);clank(t,.15,905,1140);clank(t,a+.35,1000,1500,.5);you(735,g,{mouth:t>k?'o':0,wide:t>k,hand:[70,-160+(t<.5?Math.sin(t*20)*20:0)]});if(t>a+.4&&t<k-.3)for(let i=0;i<4;i++){const u=(t*.8+i*.25)%1;oval(x,905+i%2*4-2,1200+u*u*240,9,8,'#7a5a34',1.5)}lit(g,s,t>k?{L:[{x:905,y:1240,r:130,c:'rgba(255,60,40,.9)',bloom:'rgba(255,60,40,.35)',br:110}]}:{});film(t);
 mark(P(t,b)*(1-P(t,c-.1,.2)),842,1404,332,250);lab(P(t,b)*(1-P(t,c-.1,.2)),540,480,'CESSPIT','a pit under the house',1000,1404);lab(P(t,k-.05,.12),720,430,'CLOGGED',0,918,1246)},
// 3 tank, chain, smell
(t,g)=>{const a=w(7,'pull',3)+.25,b=cue(8,3),c=cue(9,3),m=w(9,'smell',3),f=t>a?cl((t-a)/1.5):0,s={stage:3,pit:.2+f*.12,tank:cl((t-.15)/.4),lv:t<a?.85:.85-.75*sm((t-a)/.8)+.75*sm((t-a-1.4)/1.8),fl:f<1?f:0,pull:t>a-.05&&t<a+.5,bowl:f>0&&f<1?Math.sin(f*PI)*.55:0,tap:t>a+.8?1:0,clog:t<a+.45};
 mv(t,[[0,920,1130,1.75],[a-.3,940,1000,1.75],[b,960,900,2.1],[c-.1,960,900,2.15],[m+.35,900,1230,1.75],[S[4]-S[3],880,1190,1.95]]);house(t,g,s);clank(t,.5,1056,740,.4);const sn=t>m;you(sn?728:t<a-.35?760:778,g,{hand:t<a-.35?[66,-150]:t<a+.5?[180,-338+(t>a?34:0)]:sn?[34,-292]:[66,-150],mouth:sn?'sad':0,wide:sn,lean:sn?-.12:0});if(t>m-.2){const p=[...P0].reverse();stink([...p,[905,1080],[880,1000],[840,900]],t-m,12);if(t>m+.5)cloud(880,1090,t,12,130,230)}
 lit(g,s,t>m?{L:[{x:905,y:1250,r:260,c:'rgba(180,255,90,.5)'}]}:{});film(t);mark(P(t,b)*(1-P(t,c-.1,.2)),992,682,128,110);lab(P(t,b)*(1-P(t,c-.1,.2)),540,420,'CISTERN','flush toilet, 1596',1050,686)},
// 4 the bend
(t,g)=>{const a=w(10,'bend',4)+.1,q=w(10,'stuck',4),r=w(10,'smell',4),b=cue(11,4),c=cue(12,4),h=w(12,'hundred',4),s={stage:3,pit:.32,tank:1,lv:.85,bend:t>a?1:0};
 mv(t,[[0,905,1230,2.0],[a,950,1280,2.9],[b,960,1285,3.3],[c,955,1275,3.2],[S[5]-S[4],950,1240,2.3]]);house(t,g,s);clank(t,a,980,1270,.35);you(730,g,{hand:[70,-160]});if(t<a)stink([[905,1425],[905,1080],[870,960]],t+2,12);else{const p=[...P1].reverse();stink(p,t+1,9,.62,.8)}
 lit(g,s,{L:[{x:965,y:1270,r:230,c:'rgba(255,240,210,.75)'}]});film(t);if(t>q&&t<b)lab(P(t,q),300,560,'WATER',0,912,1290);if(t>r&&t<b)lab(P(t,r),800,1180,'SMELL, STUCK',0,1050,1300);mark(P(t,b)*(1-P(t,c,.2)),884,1206,192,124);lab(P(t,b)*(1-P(t,c,.2)),540,470,'TRAP','water blocks the smell',945,1210);
 if(t>c+.2){const y=Math.round(1596+179*sm((t-c-.3)/(h-c+.5)));lab(P(t,c+.2),540,430,String(y),y>=1775?'the bend is patented':y<1610?'the first flush':'still no bend')}},
// 5 overflow, float
(t,g)=>{const rn=w(13,'raining',5),a=w(14,'ball',5),r=w(14,'rises',5),x0=w(14,'shuts',5),b=cue(15,5),dr=cue(14,5),lv=t<dr+.1?.8+.3*cl(t/1.2):t<r?.35:.35+.47*sm((t-r)/(x0-r+.25)),s={stage:3,pit:.32,tank:1,bend:1,lv,over:t>rn-.7&&t<dr+.1,ball:t>a-.05,tap:t<x0+.2?1:0};
 mv(t,[[0,1000,860,2.3],[rn-.2,930,930,1.75],[dr,950,900,1.9],[a,1050,760,3.9],[S[6]-S[5],1050,752,4.3]]);house(t,g,s);you(740,g,{wide:s.over,mouth:s.over?'o':0,hand:s.over?[46,-352]:t<a+.4?[120,-330]:[66,-160]});clank(t,a,1034,745,.18);clank(t,x0+.2,1086,714,.15);lit(g,s,{L:[{x:1050,y:740,r:190,c:'rgba(255,240,210,.8)'}]});film(t);lab(P(t,x0+.2,.12)*(1-P(t,b,.1)),540,470,'TAP: OFF',0,1086,712);mark(P(t,b),1010,700,92,72);lab(P(t,b),540,470,'FLOAT VALVE','still in your tank today',1032,735)},
// 6 pit fills, river, the stink
(t,g)=>{const fl=w(16,'floor',6),a=cue(17,6),r=w(17,'river',6),e=w(17,'everybody',6),b=cue(18,6),k=w(18,'curtains',6),pit=t<a?.35+.72*sm(t/(fl)):.4,s={stage:3,pit:pit,tank:1,bend:1,lv:.82,ball:1,river:t>a?cl((t-a-.1)/(r-a+.1)):0,nbr:t>e-.15,dirty:t>r?cl((t-r)/1.5):0,fl:t<a?(t*.9)%1.05:0};
 mv(t,[[0,970,1360,1.9],[fl-.2,930,1250,1.7],[a+.1,820,1330,1.5],[r+.1,330,1400,1.45],[e+.1,120,1330,1.05],[b-.1,40,1320,1.0],[b+.6,-400,1060,1.45],[S[7]-S[6],-430,1010,1.65]]);house(t,g,s);
 if(t>fl-.3&&t<a+.8){const q=sm((t-fl+.3)/.5);x.save();x.beginPath();x.rect(642,1140,516,60);x.clip();mud(642,1200-q*26,516,30,g);x.restore();for(let i=0;i<6;i++){const u=(t*1.2+i*.17)%1;oval(x,860+i*50,1192-Math.sin(u*PI)*50*q,6,7,'#7a5a34',1.5)}}
 if(t<a+1)you(720,g,{wide:1,mouth:'o',hand:t>fl-.3?[60,-330]:[70,-160]});
 if(t>e-.2){cloud(-60,1470,t,26,150,420);cloud(-330,1200,t+3,26,330,420,.7)}
 if(t>b-.2){for(let i=0;i<4;i++){const X=-610+i*106;box(x,X,890,70,130,4,'#ffdf9a',4);man(X+30,1096,.42,g+i,{f:i%2?1:-1,hat:i%2,coat:['#2f3550','#5a3b46','#3c4a3a','#4a4458'][i],dark:'#1a1e30',skin:['#e0ac84','#c98a5e','#e0ac84','#d3a07c'][i],hand:[34,-292],mouth:'sad',wide:1});const q=t>k-.2?1:.25;for(const d of[0,1]){const cw=8+22*sm(q);poly(x,[[X+(d?70-cw:0),890],[X+(d?70:cw),890],[X+(d?70:cw)+Math.sin(g*2+i)*2,1016],[X+(d?70-cw:0)+Math.sin(g*2+i)*2,1016]],t>k?'#dfe9d6':'#a83a3a',2);if(t>k)for(let j=0;j<2;j++){const u=(t*1.4+j*.5+i*.2)%1;oval(x,X+(d?70-cw*.5:cw*.5),1018+u*50,3,5,'#e8f6e0',1)}}box(x,X-5,1020,80,10,2,'#5a5266',2);x.fillStyle=lg(x,0,1030,0,1100,'#6d6476','#6d6476');x.fillRect(X-4,1031,78,72)}}
 lit(g,s,{amb:'rgb(128,134,160)',L:[{x:-430,y:960,r:420,c:'rgba(230,255,150,.55)'},{x:-60,y:1450,r:420,c:'rgba(210,255,140,.5)'},{x:970,y:1500,r:400,c:'rgba(255,214,170,.5)'},{x:380,y:1430,r:480,c:'rgba(255,214,170,.55)'}]});film(t);lab(P(t,fl-.05)*(1-P(t,a,.2)),640,430,'PIT: FULL',0,1000,1440);if(t>b)lab(P(t,b+.5),540,400,'LONDON, 1858','the "Great Stink"')},
// 7 the sewer
(t,g)=>{const a=w(19,'giant',7),b=cue(20,7),p=cl((t-.5)/(a+.9-.5)),s={stage:3,tank:1,bend:1,lv:.82,ball:1,sewer:p,pit:p>=.9?null:.4,river:p>=.9?0:1,nbr:p<.9,dirty:1-cl((t-a-.6)/1.6)};
 mv(t,[[0,300,1700,1.0],[a+.4,420,1660,.98],[b,700,1700,1.02],[S[8]-S[7],760,1690,1.12]]);house(t,g,s);if(t<a+1)cloud(-60,1470,t,16,150,320,1-cl(t-a));if(p>=.9){flowIn(SW,(g*1.1)%1.4-.4,(g*1.1)%1.4,20,'#8a6a3c');for(const X of[180,320,470])flowIn([[X,1200],[X,1860]],(g+X*.01)%1.4-.3,(g+X*.01)%1.4,12,'#8a6a3c')}you(735,g,{hand:[70,-160]});
 lit(g,s,{amb:'rgb(128,132,168)',L:[{x:420,y:1960,r:900,c:'rgba(255,190,120,.75)'}]});film(t);lab(P(t,b),540,420,'SEWER','under the whole city',700,1830)},
// 8 today
(t,g)=>{const d=w(21,'down',8),h=w(21,'handle',8),k=w(21,'tuck',8)+.2,b=cue(22,8),n=t>d-.55,s={now:1,stage:9,tank:1,down:n?cl((t-d+.55)/.6):0,lv:.84,ball:1,sewer:1,cat:t>b-.2?1:0,press:t>h&&t<h+.4,go:t>h+.1&&t<k-.2,wl:t>h+.1&&t<k?1124+Math.sin(cl((t-h-.1)/.8)*PI)*18:1124};if(!n){s.now=0;s.stage=3;s.bend=1}
 mv(t,[[0,930,1000,1.7],[d,960,1010,2.2],[h,970,1040,3.3],[k,940,1140,3.9],[b-.1,920,1120,3.2],[b+.7,900,960,1.75],[S[9]-S[8],900,940,1.7]]);house(t,g,s);clank(t,d+.05,1010,1070,.35);if(t>h-.5&&t<k-.1&&n){box(x,900,980+(s.press?4:0),46,13,6,'#c98a5e',2.5)}if(t>k-.15&&t<b){const q=1+.0;mark(P(t,k),868,1098,136,86);clank(t,k,950,1130,.25)}if(t>b)you(728,g,{hand:[60,-300+Math.sin(t*9)*14],coat:'#e07a4e',dark:'#33415c'});lit(g,s);film(t,.8);lab(P(t,h,.12)*(1-P(t,k-.1,.15)),330,560,'HANDLE',0,952,988);lab(P(t,k,.15)*(1-P(t,b,.15)),540,470,'THE BEND',0,962,1112);lab(P(t,b+.4),540,360,'YOUR BATHROOM')},
// 9 the answer, and back to the question
(t,g)=>{const b=w(23,"that",9),bd=w(23,'bend',9),h=cue(24,9),L=S[10]-S[9],s={now:1,stage:9,tank:1,down:1,lv:.86,ball:1,sewer:1,cat:0};mv(t,[[0,900,1090,2.6],[bd-.2,925,1135,4.4],[h+.6,945,1165,4.0],[L-.5,930,1150,4.1],[L,900,1108,5.0]]);house(t,g,s);if(t>h-.2){stink([[990,1500],[990,1140]],t+1,10,1,.75);for(let i=0;i<5;i++)oval(x,984+Math.sin(t*4+i*2)*9,1130+Math.cos(t*3+i)*6,6,5,'#a6d24a',1)}
 if(t>bd-.1&&t<h){x.save();x.globalAlpha=P(t,bd-.1,.3)*(.65+.35*Math.sin(t*9));x.shadowColor='#ffd566';x.shadowBlur=30;strk(x,part(TW,0,.62),7,'#ffd566');x.restore()}lit(g,s);film(t,.8);lab(P(t,.2)*(1-P(t,bd-.1,.15)),400,480,'WATER',0,880,1130);lab(P(t,bd,.12)*(1-P(t,h,.15)),540,440,'THE BEND',0,940,1150);lab(P(t,h+.15)*(1-P(t,L-.45,.2)),650,1230,'SMELL, STILL STUCK',0,992,1170)}];
const OVER=t=>words(t,1470);
