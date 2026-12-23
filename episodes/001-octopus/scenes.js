const sc=[
 (t,g)=>{bg('#3a2f8f','#120f3d',g);burst(540,1000,g,'rgba(255,255,255,.05)');cam(1+t*.02,540,900);
  const R=[[.0,'3 HEARTS',RED],[.75,'BLUE BLOOD',BLU],[1.55,'HATES SWIMMING',YEL]];
  R.forEach(([d,s,c],i)=>pop(P(t,.2+d,.28),540,330+i*150,()=>{x.save();x.translate(540,330+i*150);x.rotate([-.03,.025,-.02][i]);rr(-430,-64,860,128,28,c);T(s,0,3,88,i==2?INK:W);x.restore()}));
  octo(400,1130+Math.sin(g*3)*10,.88,g,{sil:1,col:'#6a5fd0'});T('?',400,1090,260+Math.sin(g*6)*14,YEL);mimi(800,1330,.8,g,t>1.5?'wow':'point')},
 (t,g)=>{bg('#ff9d4d','#e8437f',g);burst(480,1050,g,'rgba(255,255,255,.13)');const z=ease(P(t,C[4]?1.0:1,1.1));
  cam(1+z*.55,480,1000,sh(P(t,0,.5),16));
  if(z<.5)pop(P(t,.1),540,380,()=>T('OCTOPUS!',540,400,170,W));
  octo(470,1080,back(P(t,0,.4))*1.0+.001,g,{h:z>.3?[P(t,1.25),P(t,1.35),P(t,1.5)]:0,shock:t<.7});
  mimi(850,1360,.72,g,'point')},
 (t,g)=>{bg('#17a2b8','#0b3f77',g);const a=C[4]-S[2],b=C[5]-S[2];
  pill(P(t,a),'2 pump to the gills',330,74,BLU);pill(P(t,b),'1 pumps to the body',490,74,RED);
  const cx=440,cy=970;if(t>a)for(const s of[-1,1])pop(P(t,a+.2),cx+s*250,cy-90,()=>gill(cx+s*215,cy-70,s,g));
  octo(cx,cy,1,g,{h:[1,1,1],look:t>b?0:12*Math.sin(g*3)});
  if(t>a+.4&&t<b)for(const s of[-1,1])flow([cx+s*100,cy-75],[cx+s*265,cy-75],3,g,BLU);
  if(t>b)for(const e of[[-250,235],[-90,265],[90,265],[250,235]])flow([cx,cy-130],[cx+e[0],cy+e[1]],4,g,RED);
  mimi(835,1390,.68,g,'point')},
 (t,g)=>{bg('#2b6fe0','#142a7a',g);const w=C[7]-S[3],go=t>w-.12,L=S[4]-S[3]-w,u=cl((t-w+.12)/(L+.12)),wind=P(t,w-.75,.55)*(go?0:1);
  if(go){x.lineCap='round';for(let i=0;i<30;i++){const y=(i*173+g*2900)%2300-200,X=(i*131)%1080;x.beginPath();x.moveTo(X,y);x.lineTo(X,y+210);st(8,'rgba(255,255,255,.32)')}}
  if(!go)title(P(t,.15),'When it swims…',340,100);
  const pos=v=>{if(v<=0)return[430,1110,0];const e=v<.12?v/.12:1;if(v<.12)return[430,1110-e*150,0];const q=cl((v-.12)/.7),a=q*6.283;return[430+230-230*Math.cos(a),960-230*Math.sin(a),a>6.28?0:a,q>=1?(v-.82)/.18:0]};
  const put=v=>{const p=pos(v);return[p[0],p[1]-(p[3]||0)*260,p[2]]};
  if(go){x.save();for(let i=1;i<16;i++){const p=put(u-i*.018);if(u-i*.018>0){x.globalAlpha=.5*(1-i/16);el(p[0],p[1],34-i*1.6,34-i*1.6,'#bfe6ff',0)}}x.restore()}
  const m=put(u-.13),o=put(u);
  if(go){x.save();x.translate(m[0],m[1]+(u<.13?250:60));x.rotate(m[2]*.98+Math.sin(g*16)*.1);mimi(0,0,.56,0,'wow');x.restore();
    // open-mouthed scream drawn over the riding cat
    x.save();x.translate(m[0],m[1]+(u<.13?250:60));x.rotate(m[2]*.98+Math.sin(g*16)*.1);x.scale(.56,.56);el(0,32,34,36+Math.sin(g*22)*5,'#8d2350',7);el(0,50,20,13,'#ff8fae',0);x.restore()}else mimi(200,1400,.62,g,'');
  x.save();x.translate(o[0],o[1]+wind*60);x.rotate(o[2]);x.scale(1+wind*.12,1-wind*.14);octo(0,0,.74,g,{swim:1,sp:go?16:4,h:[1,1,1],shock:go,lookY:-6});x.restore();
  if(go){const s='WHEEEEEEEE!',n=Math.min(s.length,4+Math.floor((t-w)*7));x.save();x.font='700 118px Poppins';x.textBaseline='middle';x.textAlign='left';let W0=0;for(let i=0;i<n;i++)W0+=x.measureText(s[i]).width;let X=540-W0/2;for(let i=0;i<n;i++){const y=400+Math.sin(g*13-i*.75)*26;x.lineJoin='round';x.lineWidth=22;x.strokeStyle=INK;x.strokeText(s[i],X,y);x.fillStyle=YEL;x.fillText(s[i],X,y);X+=x.measureText(s[i]).width}x.restore()}},
 (t,g)=>{const w=C[9]-S[4],k=P(t,w,.5);bg('#46507e','#14162f',g);if(k>0){x.fillStyle=`rgba(255,40,60,${.28*Math.max(0,Math.sin((t-w)*9))})`;x.fillRect(0,0,1080,1920)}
  cam(1+ease(k)*.04,540,900,sh(k,22),sh(k,14));
  if(t<w)pop(P(t,.1,.2),540,350,()=>T('UH OH.',540,360,190,YEL));else{pop(P(t,w,.2),540,340,()=>T('Big heart:',540,310,90));pop(P(t,w+.45,.2),540,460,()=>T('STOPPED',540,450,180,RED))}
  rr(110,580,860,220,32,'#07131f');x.beginPath();x.save();x.beginPath();x.roundRect(114,584,852,212,28);x.clip();x.beginPath();
  for(let X=120;X<=960;X+=4){const T0=t-(960-X)/330,ph=((T0*2.2)%1+1)%1;let y=695;if(T0<w-.1)y-=ph<.08?ph/.08*85:ph<.16?85-(ph-.08)/.08*140:ph<.22?-55+(ph-.16)/.06*55:0;X==120?x.moveTo(X,y):x.lineTo(X,y)}
  x.lineJoin='round';st(10,t<w?'#4dff9a':RED);x.restore();
  octo(390,1120+Math.max(0,t-w)*45,.8,g,{swim:1,sp:t<w?4:1.2,h:[1,1,1],dead:t>w-.1,shock:1});mimi(790,1390,.74,g,'wow')},
 (t,g)=>{const b=C[11]-S[5];bg('#19b5a5','#0e5a86',g);sand();
  if(t<b){pop(P(t,.1),540,340,()=>T('Swimming =',540,340,96));pop(P(t,.7),540,500,()=>T('EXHAUSTING',540,500,136,YEL))}else{pop(P(t,b),540,340,()=>T('It would rather',540,340,96));pop(P(t,b+.75),540,510,()=>T('CRAWL',540,510,210,YEL))}
  const X=310+t*45;octo(X,1360+Math.abs(Math.sin(t*5))*-16,.76,g,{sp:6,tired:1});for(let i=0;i<4;i++){const q=(t*1.3+i/4)%1;drop(X+(i%2?1:-1)*(150+q*70),1230-Math.sin(q*3)*80+q*40,1-q*.4)}
  mimi(840,1290,.68,g,'');snail(-120+t*340,1660,g);if(t>1.2)bub(P(t,1.3),'on your left!',-120+t*340<560?100+t*340:-380+t*340,1585,300,g)},
 (t,g)=>{const b=C[13]-S[6];bg('#6a4bd8','#1d1450',g);burst(540,1000,g,'rgba(255,255,255,.05)');
  pop(P(t,.1),540,340,()=>T(t<b?'Its blood is blue…':'Ours is red…',540,340,96));
  tile(P(t,.85),'Cu','copper',310,650,BLU,g);tile(P(t,b+.55),'Fe','iron',770,650,RED,g);
  for(let i=0;i<9;i++){const q=(g*.7+i/9)%1;if(t>.9)drop(310+Math.sin(i*4)*110,860+q*240,1-q);}
  mimi(520,1230,1.05,g,'tube')},
 (t,g)=>{const b=C[15]-S[7];bg('#ff5f8f','#5b2bbd',g);burst(480,1000,g,'rgba(255,255,255,.08)');cam(1+t*.012,540,1000);
  if(t<b)pop(P(t,.1),540,400,()=>{x.save();x.translate(540,400);x.rotate(Math.sin(t*20)*.015);T('The WEIRDEST part',0,0,102,YEL);x.restore()});
  else{pop(P(t,b),540,330,()=>T('Most of its brain cells',540,320,80));pop(P(t,b+1.1),540,470,()=>T('are in its ARMS',540,450,118,YEL))}
  const X=480,Y=1000;octo(X,Y,.98,g,{sp:7,shock:t>b+1,lookY:t>b+1?14:0});
  if(t>b){[[-275,268],[-190,235],[-110,250],[-35,262],[40,262],[115,250],[195,235],[280,268]].forEach(([a,c],i)=>{const q=P(t,b+.3+i*.08);pop(q,X+a,Y+c,()=>{x.save();x.translate(X+a,Y+c);const r=20+Math.sin(g*12+i*2)*7;x.beginPath();for(let j=0;j<8;j++){const A=j*Math.PI/4+g,rr2=j%2?r*.45:r*1.5;x.lineTo(Math.cos(A)*rr2,Math.sin(A)*rr2)}x.closePath();x.fillStyle=YEL;x.fill();st(6);x.restore()})});
   bub(P(t,b+1.3),'go left!',230,1390,230,g);bub(P(t,b+1.6),'no, right!',560,1420,270,g);bub(P(t,b+1.9),'snack?',350,1520,210,g)}
  mimi(860,1400,.62,g,t>b+1?'wow':'point')},
 (t,g)=>{const b=C[17]-S[8];bg('#2bb6f0','#1a3fae',g);burst(400,1050,g,'rgba(255,255,255,.07)');
  pop(P(t,.1),540,340,()=>T('If an octopus waves…',540,340,88));
  pop(P(t,b),540,500,()=>{rr(90,425,900,150,34,YEL);T('it might be the ARM’S idea',540,502,60,INK)});
  octo(370,1090,.92,g,{wave:1,look:t>b?14:0,lookY:t>b?-10:0,shock:t>b+.2});bub(P(t,b+.7),'hi!',650,800,150,g);mimi(805,1390,.74,g,t>b?'wow':'point')}];
