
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
// ---- Mimi rig: every pose is a set of targets, and the body eases between them with a little overshoot ----
// moods: '' idle, point, wow, tube, think, shrug, cheer, proud, scared, lean, secret, wave.  opts: look [-1..1, -1..1], tilt, hop, sq
const POSE={'':{l:[-172,160],r:[172,160],brow:0,eye:1,tilt:0},point:{l:[-150,168],r:[228,-14],brow:.4,eye:1,tilt:.05,look:[-.5,-.4]},wow:{l:[-214,-10],r:[214,-10],brow:1,eye:1.16,tilt:0},tube:{l:[-150,165],r:[238,20],brow:.4,eye:1,tilt:-.04},
think:{l:[-140,172],r:[74,92],brow:.7,eye:.95,tilt:.11,look:[-.5,-.9]},shrug:{l:[-205,92],r:[205,92],brow:.8,eye:1,tilt:.09},cheer:{l:[-222,-62],r:[222,-62],brow:.9,eye:1.05,tilt:0,happy:1},proud:{l:[-104,190],r:[104,190],brow:-.1,eye:.92,tilt:-.07,look:[-.2,-.3]},
scared:{l:[-92,64],r:[92,64],brow:1.1,eye:1.22,tilt:0,shake:1},lean:{l:[-196,120],r:[150,175],brow:.5,eye:1.05,tilt:-.14,look:[-1,0],lean:-46},secret:{l:[-150,178],r:[62,70],brow:-.3,eye:.86,tilt:-.1,look:[-.7,.1],lean:-26},wave:{l:[-160,170],r:[232,-40],brow:.5,eye:1,tilt:.08}};
let MS=null;
function mimi(cx,cy,k,t,m,o={}){const p=POSE[m]||POSE[''],talk=mouth(t),lk=o.look||p.look||[0,0];
 const T0={lx:p.l[0],ly:p.l[1],rx:p.r[0],ry:p.r[1],brow:p.brow,eye:p.eye,tilt:p.tilt+(o.tilt||0),lean:p.lean||0,kx:lk[0],ky:lk[1],env:talk};
 if(!MS||t<MS.t||t-MS.t>.12){MS={t,v:{}};for(const q in T0)MS[q]=T0[q],MS.v[q]=0}else{let dt=t-MS.t;for(let n=0;n<3;n++)for(const q in T0){const kk=q=='env'?900:q[0]=='k'?420:300,dd=q=='env'?52:q[0]=='k'?38:23;MS.v[q]+=((T0[q]-MS[q])*kk-MS.v[q]*dd)*dt/3;MS[q]+=MS.v[q]*dt/3}MS.t=t}
 const Z=MS,beat=Math.sin(t*7.3)*Math.min(1,Z.env*1.6),beat2=Math.sin(t*5.1+1)*Math.min(1,Z.env*1.6),F='#ffab4a',D='#e07b1f',br=Math.sin(t*2.6)*.012,sq=(o.sq||0)+Math.max(-.12,Math.min(.12,-Z.v.ry*.00005)),shk=p.shake?Math.sin(t*46)*3.5:0;
 x.save();x.translate(cx+Z.lean+shk,cy+(o.hop||0)+Math.sin(t*3)*4);x.scale(k*(1-sq-br),k*(1+sq+br));x.rotate(Z.tilt*.35);
 // tail with follow-through
 const tw=Math.sin(t*3.4)*26,tv=Z.v.tilt*18;limb([70,215,205,285+tw*.2,255+tw*.4+tv,175,212+tw+tv,62-Math.abs(tw)*.4],40,F);limb([240+tw*.75+tv,120,238+tw*.8+tv,100,226+tw*.9+tv,82,213+tw+tv,64-Math.abs(tw)*.4],38,'#fff1dc');
 for(const s of[-1,1])limb([s*45,240,s*48,270,s*50,285,s*62,296],38,F);
 // coat, with a hem that swings
 const hem=Z.v.lean*.05+Math.sin(t*3.4)*3;x.beginPath();x.moveTo(-78,70);x.lineTo(-128+hem,262);x.quadraticCurveTo(hem,292,128+hem,262);x.lineTo(78,70);x.closePath();x.fillStyle=W;x.fill();st(8);x.beginPath();x.moveTo(66,110);x.lineTo(84+hem,262);x.lineTo(124+hem,258);x.lineTo(80,90);x.closePath();x.fillStyle='rgba(130,150,205,.22)';x.fill();
 x.beginPath();x.moveTo(-42,80);x.lineTo(0,165);x.lineTo(42,80);x.closePath();x.fillStyle='#19b5a5';x.fill();st(7);for(const s of[-1,1]){x.beginPath();x.moveTo(s*60,74);x.lineTo(s*12,160);x.lineTo(s*50,142);x.closePath();x.fillStyle='#eef3ff';x.fill();st(6)}
 x.beginPath();x.moveTo(0,165);x.lineTo(hem*.6,276);st(7);for(const y of[195,235])el(16,y,6,6,INK,0);rr(-88,200,54,46,8,'#eef3ff',6);x.beginPath();x.moveTo(-70,200);x.lineTo(-70,180);x.moveTo(-54,200);x.lineTo(-54,184);st(7,'#ff4d5e');
 // arms: hands ease to the pose and beat along with speech
 const Hx=[Z.lx+beat2*9,Z.rx+beat*8],Hy=[Z.ly-Math.abs(beat2)*20,Z.ry-Math.abs(beat)*24],front=[];
 [0,1].forEach(i=>{const s=i?1:-1,hx=Hx[i],hy=Hy[i],ex=(s*88+hx)/2+s*(34-Math.min(30,Math.abs(hx-s*88)*.18)),ey=(120+hy)/2+34;const draw=()=>{limb([s*84,116,ex,ey,ex,ey,hx,hy],38,W);if(i&&m=='tube'){x.save();x.translate(hx+6,hy-40);x.rotate(.12+Z.v.rx*.0004);rr(-20,-95,40,125,20,'rgba(255,255,255,.75)',7);rr(-13,-45+Math.sin(t*8)*4,26,68,13,BLU,0);rr(-27,-103,54,16,8,W,6);x.restore()}el(hx,hy,26,24,F);for(const q of[-9,0,9]){x.beginPath();x.moveTo(hx+q,hy-18);x.lineTo(hx+q,hy-9);st(4)}};Math.abs(hx)<120&&hy<130?front.push(draw):draw()});
 // head: turns, tilts, nods with speech
 x.save();x.translate(0,70);x.rotate(Z.tilt+beat*.018);x.translate(0,-70-Z.env*7);const tx=Z.kx*15,ty=Z.ky*8;
 for(const s of[-1,1]){const tw2=Math.max(0,Math.sin(t*1.9+s*1.3)-.94)*3.2*s,dr=-Z.v.tilt*.03-(Z.brow-.3)*.05*s;x.save();x.translate(s*105-tx*.35,-130);x.rotate(tw2+dr);x.translate(-s*105,130);x.beginPath();x.moveTo(s*165,-90);x.lineTo(s*158,-232);x.quadraticCurveTo(s*150,-246,s*135,-234);x.lineTo(s*45,-165);x.closePath();x.fillStyle=F;x.fill();x.lineJoin='round';st(8);x.beginPath();x.moveTo(s*140,-125);x.lineTo(s*138,-198);x.lineTo(s*85,-158);x.closePath();x.fillStyle='#ffc0cb';x.fill();x.restore()}
 el(0,-45,186,150,F);x.save();x.beginPath();x.ellipse(0,-45,182,146,0,0,7);x.clip();el(tx*1.3,18+ty,94,68,'#fff1dc',0);el(-40,120,240,70,'rgba(200,90,20,.16)',0);x.restore();
 x.lineCap='round';for(const s of[-1,1])for(const q of[0,34]){x.beginPath();x.moveTo(s*176,-42+q);x.lineTo(s*140+tx*.5,-34+q*.8);st(11,D)}
 x.beginPath();x.moveTo(-178,-112);x.quadraticCurveTo(tx,-176,178,-112);st(30,INK);x.beginPath();x.moveTo(-176,-112);x.quadraticCurveTo(tx,-176,176,-112);st(16,'#0d7f78');
 for(const s of[-1,1]){const gx=s*54+tx*.8;el(gx,-140+ty*.4,48,38,'#19b5a5');el(gx,-140+ty*.4,32,23,'#c9fbff',6);const gl=((t*.7+s*.1)%2.4)*60-60;x.save();x.beginPath();x.ellipse(gx,-140+ty*.4,29,20,0,0,7);x.clip();x.beginPath();x.moveTo(gx+gl-10,-112);x.lineTo(gx+gl+12,-168);st(9,'rgba(255,255,255,.85)');x.restore()}
 const bp=t%2.9,bl=bp>2.72?Math.max(.08,Math.abs(bp-2.81)/.09):1,R=32*Z.eye;
 for(const s of[-1,1]){const ex=s*76+tx*1.25,ey=-42+ty,far=1-.1*Math.max(0,s*Z.kx);
  if(p.happy&&Z.env<.25){x.beginPath();x.moveTo(ex-28,ey+10);x.quadraticCurveTo(ex,ey-34,ex+28,ey+10);st(12)}else{el(ex,ey,R*far,(R+5)*bl,INK,0);if(bl>.6){el(ex+10+Z.kx*5,ey-14+Z.ky*4,11,11,W,0);el(ex-9+Z.kx*5,ey+14,5.5,5.5,W,0);x.beginPath();x.arc(ex,ey+5,R*.62,.5,2.6);st(5,'rgba(120,150,255,.55)')}}
  const by=ey-R-11-Z.brow*9;x.beginPath();x.moveTo(ex-s*-20,by+(Z.brow<0?-9:3));x.quadraticCurveTo(ex,by-9-Z.brow*4,ex-s*22,by+(Z.brow<0?9:3-Math.max(0,Z.brow-.9)*70*0));st(8,D);
  el(s*122+tx*.8,8+ty,22,13,'#ff8f8f',0);const wv=Math.sin(t*2.2+s)*4+Z.env*5;for(const q of[-6,14]){x.beginPath();x.moveTo(s*118+tx*.7,24+q);x.quadraticCurveTo(s*160+tx*.4,18+q*1.4,s*207,14+q*1.9-wv);st(5)}}
 const nx=tx*1.55;x.beginPath();x.moveTo(nx-13,-8+ty);x.lineTo(nx+13,-8+ty);x.lineTo(nx,7+ty);x.closePath();x.fillStyle='#ff6f91';x.fill();st(5);
 // mouth: opens with loudness, and alternates between wide and round shapes
 const e=talk;if(e>.1){const rd=.5+.5*Math.sin(t*17+Math.sin(t*5)*2),mw=17+rd*17+e*4,mh=5+e*(29-rd*9);x.save();x.beginPath();x.moveTo(nx-mw,24+ty);x.quadraticCurveTo(nx,18+ty,nx+mw,24+ty);x.bezierCurveTo(nx+mw,24+ty+mh*1.5,nx-mw,24+ty+mh*1.5,nx-mw,24+ty);x.closePath();x.fillStyle='#8d2350';x.fill();x.save();x.clip();el(nx,28+ty+mh*1.15,mw*.7,mh*.6,'#ff8fae',0);if(rd>.45&&e>.3){x.fillStyle=W;x.fillRect(nx-mw*.7,17+ty,mw*1.4,8)}x.restore();x.beginPath();x.moveTo(nx-mw,24+ty);x.quadraticCurveTo(nx,18+ty,nx+mw,24+ty);x.bezierCurveTo(nx+mw,24+ty+mh*1.5,nx-mw,24+ty+mh*1.5,nx-mw,24+ty);x.closePath();x.lineJoin='round';st(7);x.restore()}
 else if(m=='wow'||m=='scared'){el(nx,34+ty,11,13,'#8d2350',7)}
 else if(m=='secret'||m=='think'){x.beginPath();x.moveTo(nx-20,24+ty);x.quadraticCurveTo(nx+4,32+ty,nx+22,18+ty);st(7)}
 else{x.beginPath();x.moveTo(nx-32,16+ty);x.quadraticCurveTo(nx-16,36+ty,nx,14+ty);x.quadraticCurveTo(nx+16,36+ty,nx+32,16+ty);st(7)}
 x.restore();front.forEach(f=>f());x.restore()}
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
function wipe(t,i){const d=P(t-S[i],0,.2);if(i&&d<1){x.fillStyle=['#ffd23f','#ff4d5e','#19b5a5','#fff'][i%4];if(i%2)x.fillRect(1080*ease(d),0,1080,1920);else{x.beginPath();x.rect(0,0,1080,1920);x.arc(540,960,1150*ease(d),0,7,true);x.fill()}}}
function draw(t){let i=0;while(i<sc.length-1&&t>=S[i+1])i++;x.setTransform(1,0,0,1,0,0);const lt=t-S[i],pan=typeof PAN!='undefined'&&PAN[i],D0=.3;
 if(pan&&i&&lt<D0){const p=lt/D0,e=1-Math.pow(1-p,3)*(1),v=pan=='up'||pan=='down',s=pan=='left'||pan=='up'?1:-1,L=v?1920:1080,off=(1-e)*L,sv=MS;x.save();x.translate(v?0:s*(off-L),v?s*(off-L):0);x.beginPath();x.rect(0,0,1080,1920);x.clip();MS=null;sc[i-1](S[i]-S[i-1]-.02,t);x.restore();MS=sv;x.save();x.translate(v?0:s*off,v?s*off:0);x.beginPath();x.rect(0,0,1080,1920);x.clip();sc[i](lt,t);x.restore();
  x.setTransform(1,0,0,1,0,0);x.lineCap='butt';for(let q=0;q<16;q++){const z=(q*137)%(v?1080:1920);x.beginPath();v?(x.moveTo(z,0),x.lineTo(z,1920)):(x.moveTo(0,z),x.lineTo(1080,z));st(4+q%4*5,'rgba(255,255,255,'+.16*(1-p)+')')}}
 else{sc[i](lt,t);x.setTransform(1,0,0,1,0,0);if(!pan)wipe(t,i)}x.setTransform(1,0,0,1,0,0);if(typeof CAPS!='undefined')captions(t);if(typeof OVER!='undefined')OVER(t,i,lt)}

// ---- shared extras for new episodes ----
function face(cx,cy,k,m,t,o={}){x.save();x.translate(cx,cy);x.scale(k,k);const g=o.gap||46,bl=(t%3.1)>2.98?.1:1;for(const s of[-1,1]){if(m=='sad'||m=='tired'){el(s*g,0,20,9,INK,0);x.beginPath();x.moveTo(s*g-24,-14);x.lineTo(s*g+24,-14);st(8)}else{const r=m=='shock'?26:20;if(m=='shock')el(s*g,0,34,36,W,6);el(s*g,0,m=='shock'?12:r,(m=='shock'?12:r+3)*bl,INK,0);if(bl==1&&m!='shock')el(s*g+6,-8,7,7,W,0)}}if(!o.nomouth){if(m=='shock')el(0,44,12,16,INK,0);else{x.beginPath();x.moveTo(-18,34);m=='sad'||m=='tired'?x.quadraticCurveTo(0,20,18,34):x.quadraticCurveTo(0,54,18,34);st(7)}}x.restore()}
function title(p,s,y,z,c=W,rot=0){pop(p,540,y,()=>{x.save();x.translate(540,y);x.rotate(rot);T(s,0,0,z,c);x.restore()})}
function cube(cx,cy,r,col='#8a5a34',top='#a9744a',side='#6d4426',f){x.save();x.translate(cx,cy);x.lineJoin='round';const q=(p,c)=>{x.beginPath();p.forEach(([a,b],i)=>i?x.lineTo(a*r,b*r):x.moveTo(a*r,b*r));x.closePath();x.fillStyle=c;x.fill();st(Math.max(4,r*.09))};q([[-1,-.55],[0,-1.05],[1,-.55],[0,-.05]],top);q([[-1,-.55],[0,-.05],[0,1.05],[-1,.55]],col);q([[1,-.55],[0,-.05],[0,1.05],[1,.55]],side);if(f)f(r);x.restore()}

// stretched shout: letters appear one by one and ride a wave. s = full text, t0 = start, show = letters visible at once, rate = letters per second
function yell(s,t,t0,y,z=118,rate=7,show=4,col=YEL,amp=26){if(t<t0)return;const n=Math.min(s.length,show+Math.floor((t-t0)*rate));x.save();x.font=`700 ${z}px Poppins`;x.textBaseline='middle';x.textAlign='left';x.lineJoin='round';let w=0;for(let i=0;i<n;i++)w+=x.measureText(s[i]).width;let X=540-w/2;for(let i=0;i<n;i++){const Y=y+Math.sin(t*13-i*.75)*amp;x.lineWidth=22;x.strokeStyle=INK;x.strokeText(s[i],X,Y);x.fillStyle=col;x.fillText(s[i],X,Y);X+=x.measureText(s[i]).width}x.restore()}

// ---- word-by-word captions. Turn on in scenes.js with  const CAPS={y:360}  (optional skip:[cue numbers]) ----
let CD=[],CT=[],WT=[];
function capAt(t){for(let i=0;i<CT.length;i++){if(typeof CAPS!='undefined'&&(CAPS.skip||[]).includes(i))continue;const e=C[i]+CD[i];if(t>=C[i]-.03&&t<Math.min(e+.22,(C[i+1]||1e9)-.04)){const w=CT[i].split(' '),z=w.map(q=>q.replace(/[^\w]/g,'').length+1.6+(/[.,!?]$/.test(q)?1.2:0)),tot=z.reduce((a,b)=>a+b,0);let acc=0,k=w.length-1,ts=0;for(let j=0;j<w.length;j++){const d=z[j]/tot*CD[i];if(t<C[i]+acc+d){k=j;ts=C[i]+acc;break}acc+=d;if(j==w.length-1)ts=C[i]+acc-d}
 const G=[];let g=[];w.forEach((q,j)=>{const L=g.map(a=>w[a]).join(' ').length;if(g.length&&(g.length>=3||L+q.length>15||/[.,!?]$/.test(w[g[g.length-1]]))){G.push(g);g=[]}g.push(j)});G.push(g);const cur=G.find(a=>a.includes(k));return{w:cur.map(j=>w[j]),k:cur.indexOf(k),age:t-ts}}}return null}
function captions(t){const c=capAt(t);if(!c)return;const y=CAPS.y||360;x.save();x.textBaseline='middle';x.textAlign='left';x.lineJoin='round';let z=104;x.font=`700 ${z}px Poppins`;const line=c.w.join(' ').toUpperCase();let w=x.measureText(line).width;if(w>900){z=Math.floor(z*900/w);x.font=`700 ${z}px Poppins`;w=x.measureText(line).width}let X=540-w/2;const sp=x.measureText(' ').width;c.w.forEach((q,j)=>{const u=q.toUpperCase(),W0=x.measureText(u).width,on=j==c.k,k=on?1+.13*Math.max(0,1-c.age/.13):1;x.save();x.translate(X+W0/2,y);x.scale(k,k);x.lineWidth=24;x.strokeStyle=INK;x.strokeText(u,-W0/2,0);x.fillStyle=on?YEL:W;x.fillText(u,-W0/2,0);x.restore();X+=W0+sp});x.restore()}
// draw something with n bite marks taken out, working in from the right (dir 1) or left (-1). size = [w,h] around the current origin
function bitten(n,w,h,f,dir=1){if(n<=0){f();return}x.save();x.beginPath();x.rect(-w,-h*1.5,w*2,h*3);const cols=Math.ceil(n/2);for(let i=0;i<n;i++){const c=Math.floor(i/2),X=dir*(w/2-c*w*.26),Y=(i%2?1:-1)*h*.24,r=w*.23;for(let j=0;j<5;j++){const a=j*1.257+i;x.moveTo(X+Math.cos(a)*r*.5+r*.62,Y+Math.sin(a)*r*.5);x.arc(X+Math.cos(a)*r*.5,Y+Math.sin(a)*r*.5,r*.62,0,6.283)}}x.clip('evenodd');f();x.restore()}
function crumbs(t,s,cx,cy,n=9,col='#e8b36b'){const e=t-s;if(e<0||e>.7)return;for(let i=0;i<n;i++){const a=i*2.4,v=170+((i*61)%200);x.save();x.globalAlpha=cl((.7-e)*4);x.translate(cx+Math.cos(a)*v*e,cy+Math.sin(a)*v*e-190*e+900*e*e);x.rotate(e*9+i);x.fillStyle=col;x.fillRect(-8,-7,16,13);x.restore()}}
