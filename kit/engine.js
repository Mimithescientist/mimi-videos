
const c=document.getElementById('c'),x=c.getContext('2d');
const INK='#1b2145',RED='#ff4d5e',YEL='#ffd23f',W='#fff',BLU='#3aa0ff';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),P=(t,s,d=.35)=>cl((t-s)/d);
const back=p=>p<=0?0:p>=1?1:1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2),ease=p=>1-Math.pow(1-p,3);
function st(w=8,s=INK){x.lineWidth=w;x.strokeStyle=s;x.stroke()}
function rr(a,b,w,h,r,f,s=8){x.beginPath();x.roundRect(a,b,w,h,r);x.fillStyle=f;x.fill();if(s)st(s)}
function el(a,b,rx,ry,f,s=8,rot=0){x.beginPath();x.ellipse(a,b,rx,ry,rot,0,7);x.fillStyle=f;x.fill();if(s)st(s)}
function T(s,a,b,z,col=W,w=700){x.font=`${w} ${z}px Poppins`;x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';x.fillText(s,a,b)}
function pop(p,cx,cy,f){const k=back(p);if(k<=0)return;x.save();x.translate(cx,cy);x.scale(k,k);x.translate(-cx,-cy);f();x.restore()}
function limb(p,w,col){x.lineCap='round';x.lineJoin='round';for(const [ww,cc] of[[w+16,INK],[w,col]]){x.beginPath();x.moveTo(p[0],p[1]);x.bezierCurveTo(p[2],p[3],p[4],p[5],p[6],p[7]);st(ww,cc)}}
let ENV=[];const mouth=t=>ENV[Math.max(0,Math.min(ENV.length-1,Math.round(t*30)))]||0;
function mimi(cx,cy,k,t,m){ // original host: orange tabby scientist, lab coat, teal goggles
 x.save();x.translate(cx,cy+Math.sin(t*3)*7);x.scale(k,k);const F='#ffab4a',D='#e07b1f',talk=mouth(t);
 limb([70,215,200,280,250,170,205+Math.sin(t*4)*22,70],40,F);
 for(const s of[-1,1])limb([s*45,240,s*48,270,s*50,285,s*62,296],38,F);
 x.beginPath();x.moveTo(-78,70);x.lineTo(-128,262);x.quadraticCurveTo(0,290,128,262);x.lineTo(78,70);x.closePath();x.fillStyle=W;x.fill();st(8);
 x.beginPath();x.moveTo(-42,80);x.lineTo(0,165);x.lineTo(42,80);x.closePath();x.fillStyle='#19b5a5';x.fill();st(7);
 x.beginPath();x.moveTo(0,165);x.lineTo(0,274);st(7);for(const y of[195,235])el(16,y,6,6,INK,0);
 rr(-88,200,54,46,8,'#eef3ff',6);x.beginPath();x.moveTo(-70,200);x.lineTo(-70,180);x.moveTo(-54,200);x.lineTo(-54,184);st(7,'#ff4d5e');
 const up=m=='wow'?-1:m=='tube'?-.2:.35,w=Math.sin(t*6)*8;
 limb([-88,120,-130,130,-160,125,-172,150+(m=='wow'?-140:20)+w],38,W);el(-172,150+(m=='wow'?-140:20)+w,25,23,F);
 const hy=m=='wow'||m=='tube'||m=='point'?20-w:165+w;const hx=m=='tube'?238:180;limb([88,120,150,140,hx-10,120,hx,hy],38,W);
 if(m=='tube'){x.save();x.translate(hx+6,hy-40);x.rotate(.12);rr(-20,-95,40,125,20,'rgba(255,255,255,.75)',7);rr(-13,-45+Math.sin(t*8)*4,26,68,13,BLU,0);rr(-27,-103,54,16,8,W,6);x.restore()}
 el(hx,hy,25,23,F);
 for(const s of[-1,1]){x.beginPath();x.moveTo(s*165,-90);x.lineTo(s*158,-232);x.quadraticCurveTo(s*150,-246,s*135,-234);x.lineTo(s*45,-165);x.closePath();x.fillStyle=F;x.fill();x.lineJoin='round';st(8);x.beginPath();x.moveTo(s*140,-125);x.lineTo(s*138,-198);x.lineTo(s*85,-158);x.closePath();x.fillStyle='#ffc0cb';x.fill()}
 el(0,-45,186,150,F);el(0,18,92,66,'#fff1dc',0);
 x.lineCap='round';for(const s of[-1,1])for(const q of[0,34]){x.beginPath();x.moveTo(s*176,-42+q);x.lineTo(s*140,-34+q*.8);st(11,D)}
 x.beginPath();x.moveTo(-178,-112);x.quadraticCurveTo(0,-176,178,-112);st(30,INK);x.beginPath();x.moveTo(-176,-112);x.quadraticCurveTo(0,-176,176,-112);st(16,'#0d7f78');
 for(const s of[-1,1]){el(s*54,-140,48,38,'#19b5a5');el(s*54,-140,32,23,'#c9fbff',6);x.beginPath();x.moveTo(s*54-14,-134);x.lineTo(s*54+2,-150);st(6,W)}
 const bl=(t%2.9)>2.78?.1:1,r=m=='wow'?36:32;
 for(const s of[-1,1]){el(s*76,-42,r,(r+5)*bl,INK,0);if(bl==1){el(s*76+10,-56,11,11,W,0);el(s*76-9,-28,5,5,W,0)}el(s*122,8,22,13,'#ff8f8f',0);for(const q of[-6,14]){x.beginPath();x.moveTo(s*118,24+q);x.lineTo(s*205,16+q*1.9);st(5)}}
 x.beginPath();x.moveTo(-13,-8);x.lineTo(13,-8);x.lineTo(0,7);x.closePath();x.fillStyle='#ff6f91';x.fill();st(5);
 if(talk>.12){x.beginPath();x.ellipse(0,30,22+talk*6,6+talk*24,0,0,7);x.fillStyle='#8d2350';x.fill();st(7)}
 else{x.beginPath();x.moveTo(-32,16);x.quadraticCurveTo(-16,36,0,14);x.quadraticCurveTo(16,36,32,16);st(7)}
 x.restore()}
function heart(cx,cy,k,col,dead){x.save();x.translate(cx,cy);x.scale(k,k);x.lineJoin='round';x.beginPath();x.moveTo(0,42);x.bezierCurveTo(-75,-8,-48,-62,0,-25);x.bezierCurveTo(48,-62,75,-8,0,42);x.fillStyle=col;x.fill();st(8);
 if(dead){x.lineCap='round';for(const s of[-18,18]){x.beginPath();x.moveTo(s-8,-18);x.lineTo(s+8,-2);x.moveTo(s+8,-18);x.lineTo(s-8,-2);st(6)}}x.restore()}
function beat(t,o=0){const b=((t+o)*1.6)%1;return 1+.22*Math.exp(-b*9)}
function octo(cx,cy,k,t,o={}){x.save();x.translate(cx,cy);x.rotate(o.rot||0);x.scale(k,k);const C=o.col||'#9b6bff';
 for(let i=0;i<8;i++){if(o.wave&&i==7){const v=Math.sin(t*9)*45;limb([80,95,210,150,290,40,265+v,-120],36,C);continue}const f=(i-3.5)/3.5,w=Math.sin(t*(o.sp||3)+i*.9)*26;
  o.swim?limb([f*85,100,f*95,190,f*60+w,270,f*75+w,370],36,C):limb([f*95,105,f*150,215,f*230+w,205,f*285+w,270-Math.abs(f)*10-Math.max(0,w)],36,C)}
 el(0,-60,190,215,C);
 if(!o.sil)for(const s of[-1,1]){const R=o.shock?40:30;el(s*62,72,R,R+4,W,7);el(s*62+(o.look||0),76+(o.lookY||0),o.shock?10:14,o.tired?6:o.shock?10:16,INK,0);if(o.tired){x.beginPath();x.moveTo(s*62-32,58);x.lineTo(s*62+32,58);st(12)}}
 if(o.tired)el(0,122,14,10,INK,0);if(o.shock)el(0,126,13,17,INK,6);
 if(o.h){pop(o.h[0],-95,-75,()=>heart(-95,-75,.95*beat(t),BLU));pop(o.h[1],95,-75,()=>heart(95,-75,.95*beat(t),BLU));pop(o.h[2],0,-150,()=>heart(0,-150,1.45*(o.dead?1:beat(t,.3)),o.dead?'#a7aec4':RED,o.dead))}
 x.restore()}
function bg(a,b,t){const g=x.createLinearGradient(0,0,0,1920);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(0,0,1080,1920);
 for(let i=0;i<24;i++){const y=1980-((t*(70+i%5*24)+i*293)%2050);x.beginPath();x.arc((i*197)%1080+Math.sin(t*1.5+i)*16,y,8+i%4*7,0,7);st(4,'rgba(255,255,255,.28)')}}
function sand(){x.fillStyle='#f3d08b';x.beginPath();x.moveTo(0,1560);x.quadraticCurveTo(300,1510,560,1555);x.quadraticCurveTo(820,1600,1080,1540);x.lineTo(1080,1920);x.lineTo(0,1920);x.fill();st(8)}
let S=[0],C=[];
const lerp=(a,b,p)=>a+(b-a)*p;
function sh(p,amp){return p<=0||p>=1?0:Math.sin(p*60)*amp*(1-p)}
function cam(z,cx,cy,dx=0,dy=0){x.translate(cx+dx,cy+dy);x.scale(z,z);x.translate(-cx,-cy)}
function pill(p,s,y,z,f,c=W,w=840){pop(p,540,y,()=>{rr(540-w/2,y-68,w,132,30,f);T(s,540,y+2,z,c)})}
function bub(p,s,cx,cy,w,t){pop(p,cx,cy,()=>{x.save();x.translate(cx,cy);x.rotate(Math.sin(t*5+cx)*.05);rr(-w/2,-42,w,84,42,W,7);T(s,0,3,44,INK);x.restore()})}
function drop(cx,cy,k){x.save();x.translate(cx,cy);x.scale(k,k);x.beginPath();x.moveTo(0,-26);x.quadraticCurveTo(22,2,0,16);x.quadraticCurveTo(-22,2,0,-26);x.fillStyle='#bfeaff';x.fill();st(5);x.restore()}
function snail(cx,cy,t){x.save();x.translate(cx,cy);limb([-70,0,-20,2,30,2,74,-6],26,'#ffd98a');limb([70,-8,82,-30,80,-40,88,-58],7,'#ffd98a');el(88,-62,8,8,INK,0);el(-8,-44,52,50,'#ff7f6b');x.beginPath();for(let a=0;a<11;a+=.2){const r=4+a*3.2;x.lineTo(-8+Math.cos(a)*r,-44+Math.sin(a)*r)}st(6);x.restore()}
function burst(cx,cy,g,c){x.save();x.translate(cx,cy);x.rotate(g*.25);x.fillStyle=c;for(let i=0;i<14;i++){x.rotate(Math.PI/7);x.beginPath();x.moveTo(0,0);x.lineTo(-150,-1700);x.lineTo(150,-1700);x.fill()}x.restore()}
function tile(p,sy,nm,cx,cy,col,t){pop(p,cx,cy,()=>{x.save();x.translate(cx,cy);x.rotate(Math.sin(t*2.4+cx)*.05);rr(-165,-185,330,370,36,col);T(sy,0,-40,170);T(nm,0,105,54);x.restore()})}
function flow(p0,p1,n,t,c){for(let i=0;i<n;i++){const q=(t*.9+i/n)%1;el(lerp(p0[0],p1[0],q),lerp(p0[1],p1[1],q)-Math.sin(q*3.14)*40,13,13,c,5)}}
function gill(cx,cy,s,t){for(let i=0;i<4;i++)limb([cx,cy-60+i*40,cx+s*30,cy-75+i*40,cx+s*60,cy-60+i*40+Math.sin(t*5+i)*8,cx+s*88,cy-70+i*40],18,'#ff9ac1')}
function avatar(){x.setTransform(1,0,0,1,0,0);const g=x.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#ff7aa8');g.addColorStop(1,'#7a3fd0');x.fillStyle=g;x.fillRect(0,0,1080,1920);const E0=ENV;ENV=[];mimi(540,580,1.75,0.52,'');ENV=E0}
function draw(t){let i=0;while(i<sc.length-1&&t>=S[i+1])i++;x.setTransform(1,0,0,1,0,0);sc[i](t-S[i],t);x.setTransform(1,0,0,1,0,0);
 const d=P(t-S[i],0,.2);if(i&&d<1){x.fillStyle=['#ffd23f','#ff4d5e','#19b5a5','#fff'][i%4];if(i%2)x.fillRect(1080*ease(d),0,1080,1920);else{x.beginPath();x.rect(0,0,1080,1920);x.arc(540,960,1150*ease(d),0,7,true);x.fill()}}}

// ---- shared extras for new episodes ----
function face(cx,cy,k,m,t,o={}){x.save();x.translate(cx,cy);x.scale(k,k);const g=o.gap||46,bl=(t%3.1)>2.98?.1:1;for(const s of[-1,1]){if(m=='sad'||m=='tired'){el(s*g,0,20,9,INK,0);x.beginPath();x.moveTo(s*g-24,-14);x.lineTo(s*g+24,-14);st(8)}else{const r=m=='shock'?26:20;if(m=='shock')el(s*g,0,34,36,W,6);el(s*g,0,m=='shock'?12:r,(m=='shock'?12:r+3)*bl,INK,0);if(bl==1&&m!='shock')el(s*g+6,-8,7,7,W,0)}}if(!o.nomouth){if(m=='shock')el(0,44,12,16,INK,0);else{x.beginPath();x.moveTo(-18,34);m=='sad'||m=='tired'?x.quadraticCurveTo(0,20,18,34):x.quadraticCurveTo(0,54,18,34);st(7)}}x.restore()}
function title(p,s,y,z,c=W,rot=0){pop(p,540,y,()=>{x.save();x.translate(540,y);x.rotate(rot);T(s,0,0,z,c);x.restore()})}
function cube(cx,cy,r,col='#8a5a34',top='#a9744a',side='#6d4426',f){x.save();x.translate(cx,cy);x.lineJoin='round';const q=(p,c)=>{x.beginPath();p.forEach(([a,b],i)=>i?x.lineTo(a*r,b*r):x.moveTo(a*r,b*r));x.closePath();x.fillStyle=c;x.fill();st(Math.max(4,r*.09))};q([[-1,-.55],[0,-1.05],[1,-.55],[0,-.05]],top);q([[-1,-.55],[0,-.05],[0,1.05],[-1,.55]],col);q([[1,-.55],[0,-.05],[0,1.05],[1,.55]],side);if(f)f(r);x.restore()}

// stretched shout: letters appear one by one and ride a wave. s = full text, t0 = start, show = letters visible at once, rate = letters per second
function yell(s,t,t0,y,z=118,rate=7,show=4,col=YEL,amp=26){if(t<t0)return;const n=Math.min(s.length,show+Math.floor((t-t0)*rate));x.save();x.font=`700 ${z}px Poppins`;x.textBaseline='middle';x.textAlign='left';x.lineJoin='round';let w=0;for(let i=0;i<n;i++)w+=x.measureText(s[i]).width;let X=540-w/2;for(let i=0;i<n;i++){const Y=y+Math.sin(t*13-i*.75)*amp;x.lineWidth=22;x.strokeStyle=INK;x.strokeText(s[i],X,Y);x.fillStyle=col;x.fillText(s[i],X,Y);X+=x.measureText(s[i]).width}x.restore()}
