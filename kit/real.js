// The "real" look: textured cutaways, real light falloff, slow camera, one-word captions, small black labels.
// Helpers take a 2D context g first, so they work on cached layers as well as on the live frame.
const LN='#140f1c',TAU=6.2832;let _sd=7;const seed=n=>{_sd=n},rnd=()=>{_sd=(_sd*16807)%2147483647;return _sd/2147483647},R=(a,b)=>a+(b-a)*rnd();
const sm=p=>{p=cl(p);return p*p*(3-2*p)};
function layer(w,h,f){const q=document.createElement('canvas');q.width=w;q.height=h;f(q.getContext('2d'));return q}
const NZ=layer(512,512,g=>{seed(11);const D=g.createImageData(512,512),O=[];for(const n of[8,16,32,64,128,256]){O.push([n,Float32Array.from({length:n*n},rnd)])}
 for(let y=0;y<512;y++)for(let X=0;X<512;X++){let v=0,a=.5;for(const [n,G] of O){const u=X*n/512,w=y*n/512,i=u|0,j=w|0,fu=u-i,fv=w-j,p=(a,b)=>G[(b%n)*n+a%n];v+=a*((p(i,j)*(1-fu)+p(i+1,j)*fu)*(1-fv)+(p(i,j+1)*(1-fu)+p(i+1,j+1)*fu)*fv);a*=.62}
  v=cl((v/1.24-.5)*2.1+.5)*255;const k=(y*512+X)*4;D.data[k]=D.data[k+1]=D.data[k+2]=v;D.data[k+3]=255}g.putImageData(D,0,0)});
const GR=[0,1,2,3].map(s=>layer(270,480,g=>{seed(90+s);const D=g.createImageData(270,480);for(let i=0;i<D.data.length;i+=4){const v=R(70,185);D.data[i]=D.data[i+1]=D.data[i+2]=v;D.data[i+3]=255}g.putImageData(D,0,0)}));
function tx(g,X,Y,w,h,al=.5,mode='overlay',sx=1,sy=1){g.save();g.globalAlpha*=al;g.globalCompositeOperation=mode;g.beginPath();g.rect(X,Y,w,h);g.clip();g.translate(X,Y);g.scale(sx,sy);g.fillStyle=g.createPattern(NZ,'repeat');g.fillRect(0,0,w/sx,h/sy);g.restore()}
function lg(g,x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>q.addColorStop(i/(s.length-1),c.replace(/[\d.]+e-\d+/g,'0')));return q}
function rg(g,X,Y,r,...s){const q=g.createRadialGradient(X,Y,0,X,Y,r);s.forEach((c,i)=>q.addColorStop(i/(s.length-1),c.replace(/[\d.]+e-\d+/g,'0')));return q}
function box(g,X,Y,w,h,r,f,l=1.4,lc=LN){g.beginPath();g.roundRect(X,Y,w,h,r);g.fillStyle=f;g.fill();if(l){g.lineWidth=l;g.strokeStyle=lc;g.stroke()}}
function poly(g,p,f,l=1.4,lc=LN){g.beginPath();p.forEach((q,i)=>q.length==2?(i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])):q.length==4?g.quadraticCurveTo(...q):g.bezierCurveTo(...q));g.closePath();if(f){g.fillStyle=f;g.fill()}if(l){g.lineWidth=l;g.lineJoin='round';g.strokeStyle=lc;g.stroke()}}
function oval(g,X,Y,a,b,f,l=1.4,ro=0,lc=LN){g.beginPath();g.ellipse(X,Y,a,b,ro,0,TAU);if(f){g.fillStyle=f;g.fill()}if(l){g.lineWidth=l;g.strokeStyle=lc;g.stroke()}}
function strk(g,p,w,c){g.beginPath();p.forEach((q,i)=>q.length==2?(i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])):g.quadraticCurveTo(...q));g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.strokeStyle=c;g.stroke()}
function tube(g,p,w,c,l=1.4){strk(g,p,w+l*2,LN);strk(g,p,w,c)}
const hsl=(h,s,l,a=1)=>`hsla(${h},${s}%,${l}%,${a})`;
function planks(g,X,Y,w,h,n,H,[a,b,c],up=0){for(let i=0;i<n;i++){const s=(up?w:h)/n,px=up?X+i*s:X,py=up?Y:Y+i*s,pw=up?s:w,ph=up?h:s;g.fillStyle=hsl(a+R(-3,3),b,c+R(-4,4));g.fillRect(px,py,pw,ph);
  for(let k=0;k<5;k++){const o=R(.1,.9)*s;g.beginPath();for(let j=0;j<=10;j++){const q=j/10,wv=Math.sin(j*1.3+k*2+i)*s*.05;up?g.lineTo(px+o+wv,py+q*ph):g.lineTo(px+q*pw,py+o+wv)}g.lineWidth=H*.5;g.strokeStyle=hsl(a,b,c-9,.45);g.stroke()}
  g.fillStyle='rgba(0,0,0,.5)';up?g.fillRect(px,py,H*.8,ph):g.fillRect(px,py,pw,H*.8);g.fillStyle='rgba(255,235,200,.10)';up?g.fillRect(px+H,py,H*.7,ph):g.fillRect(px,py+H,pw,H*.7)}tx(g,X,Y,w,h,.3,'overlay',.13*Math.max(1,H*.9),.13*Math.max(1,H*.9))}
function soil(g,X,Y,w,h,k=1){g.fillStyle=lg(g,0,Y,0,Y+h,'#6b4630','#4b3024','#33211c');g.fillRect(X,Y,w,h);tx(g,X,Y,w,h,.75,'overlay',.7,.5);tx(g,X,Y,w,h,.4,'multiply',.18,.18);
 for(let i=0;i<150*k;i++){const r=Math.pow(rnd(),3)*9+1.6,a=X+R(0,w),b=Y+R(8,h),l=R(34,58);oval(g,a,b,r,r*R(.6,.9),hsl(R(18,40),12,l),.9,R(0,3));if(r>3)oval(g,a-r*.25,b-r*.25,r*.45,r*.25,'rgba(255,255,255,.22)',0)}
 for(let i=0;i<7;i++){let a=X+R(0,w),b=Y;const p=[[a,b]];for(let j=0;j<9;j++){a+=R(-14,14);b+=R(6,18);p.push([a,b])}strk(g,p,1.6,'#8b6a4c')}}
function tree(g,X,Y,k,h=105){g.save();g.translate(X,Y);g.scale(k,k);poly(g,[[-9,0],[-5,-60,-14,-110],[14,-110],[5,-50,11,0]],lg(g,-10,0,12,0,'#6d4a35','#3c281f'),2);for(let i=0;i<9;i++){const a=i*.7,r=i?52:0;const q=[Math.cos(a)*r,-165+Math.sin(a)*r*.8];oval(g,q[0],q[1],R(42,58),R(38,50),rg(g,q[0]-14,q[1]-18,64,hsl(h,30,42),hsl(h+8,34,24)),i<8?1.2:0)}
 g.save();g.globalCompositeOperation='source-atop';g.restore();for(let i=0;i<90;i++){const a=R(0,TAU),r=Math.sqrt(rnd())*92;oval(g,Math.cos(a)*r,-168+Math.sin(a)*r*.82,R(2,5),R(1.5,3),hsl(h+R(-10,10),34,R(26,50),.6),0,a)}g.restore()}
// ---- camera: world point (cx,cy) sits in the middle of the screen ----
let CM={cx:540,cy:960,z:1};function look(cx,cy,z,t=0,hand=1){cx+=Math.sin(t*.9)*2.2*hand/z;cy+=Math.cos(t*.7)*2.6*hand/z;CM={cx,cy,z};x.setTransform(z,0,0,z,540-cx*z,960-cy*z)}
const w2s=(a,b)=>[(a-CM.cx)*CM.z+540,(b-CM.cy)*CM.z+960];
// ---- light: fn paints brightness on a small dark map; the frame is multiplied by it, then bloom is added on top ----
const LM=layer(270,480,()=>{}),LG=LM.getContext('2d');
const noExp=c=>c&&c.replace(/[\d.]+e-\d+/g,'0');
function lights(amb,L){for(const l of L){l.c=noExp(l.c);l.bloom=noExp(l.bloom)}const g=LG;g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.fillStyle=amb;g.fillRect(0,0,270,480);g.globalCompositeOperation='lighter';
 for(const l of L){g.save();if(l.room){const [a,b]=w2s(l.room[0],l.room[1]);g.beginPath();g.rect(a/4,b/4,l.room[2]*CM.z/4,l.room[3]*CM.z/4);g.clip()}if(l.poly){g.beginPath();l.poly.forEach(p=>{const [a,b]=w2s(...p);g.lineTo(a/4,b/4)});g.clip()}
  if(l.flat){g.fillStyle=l.c;g.fillRect(0,0,270,480)}else{const [a,b]=w2s(l.x,l.y),r=l.r*CM.z/4;g.fillStyle=rg(g,a/4,b/4,r,l.c,l.c.replace(/[\d.]+\)$/,m=>parseFloat(m)*.42+')'),l.c.replace(/[\d.]+\)$/,'0)'));g.fillRect(0,0,270,480)}g.restore()}
 x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='multiply';x.imageSmoothingQuality='high';x.drawImage(LM,0,0,1080,1920);x.globalCompositeOperation='screen';
 for(const l of L)if(l.bloom){const [a,b]=w2s(l.x,l.y),r=(l.br||l.r*.6)*CM.z;x.fillStyle=rg(x,a,b,r,l.bloom,l.bloom.replace(/[\d.]+\)$/,m=>parseFloat(m)*.28+')'),l.bloom.replace(/[\d.]+\)$/,'0)'));x.fillRect(a-r,b-r,r*2,r*2)}x.restore()}
function motes(t,X,Y,w,h,n,c='255,225,170'){for(let i=0;i<n;i++){const a=X+((i*97.3+t*(3+i%4)*2)%w),b=Y+((i*61.7-t*(2+i%3)*2+9999)%h),k=.25+.3*Math.sin(t*1.4+i*2);oval(x,a,b,.7+i%3*.35,.7+i%3*.35,`rgba(${c},${k})`,0)}}
function bokeh(g,n,cols,sd=5){seed(sd);for(let i=0;i<n;i++){const r=R(24,110),a=R(-40,1120),b=R(-40,1960);oval(g,a,b,r,r,rg(g,a,b,r,cols[i%cols.length].replace('A',.16),cols[i%cols.length].replace('A',.12),cols[i%cols.length].replace('A',0)),0)}}
function film(t,v=1){x.save();x.setTransform(1,0,0,1,0,0);const q=x.createRadialGradient(540,930,560,540,960,1240);q.addColorStop(0,'rgba(5,3,14,0)');q.addColorStop(1,`rgba(5,3,14,${.5*v})`);x.fillStyle=q;x.fillRect(0,0,1080,1920);x.globalCompositeOperation='overlay';x.globalAlpha=.13;const k=Math.floor(t*24);x.imageSmoothingEnabled=false;x.drawImage(GR[k%4],(k*37)%60-60,(k*53)%60-60,1140,1980);x.restore()}
// ---- 3D frames from kit/shot3d.py (30 fps). F3('hook',t) fills the screen; z zooms around (cx,cy) in 1080x1920 ----
function F3(n,t,o={}){let f=Math.max(0,Math.round(t*30)),I=window.F3I||{};if(o.loop)f%=o.loop;const k=q=>I[n+'_'+String(q).padStart(3,'0')];while(f>0&&!k(f))f--;const m=k(f);if(!m)return false;const z=o.z||1,cx=o.cx??540,cy=o.cy??960;x.save();x.setTransform(z,0,0,z,cx-cx*z+(o.dx||0),cy-cy*z+(o.dy||0));x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(m,0,0,1080,1920);x.restore();return true}

// ---- text ----
// when a word is spoken: at(11,'stole') gives seconds from the start of the video
const said=(cue,w)=>((WT[cue]||[]).find(q=>q[0].toLowerCase().replace(/[^a-z-]/g,'')==w)||[0,C[cue]])[1];
function tag(p,X,Y,a,b,side=0){if(p<=0)return;const k=sm(p);x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=k;x.font='700 44px Poppins';let w=x.measureText(a).width;x.font='500 30px Poppins';w=Math.max(w,b?x.measureText(b).width:0)+60;const h=b?122:80;x.translate(X,Y+(1-k)*22);
 if(side){x.beginPath();x.moveTo(side[0]-X,side[1]-Y);x.lineTo(0,side[1]>Y?h/2-4:-h/2+4);x.lineWidth=4;x.strokeStyle='rgba(255,255,255,.9)';x.stroke();oval(x,side[0]-X,side[1]-Y,9,9,'#fff',0)}
 x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=22;x.shadowOffsetY=8;box(x,-w/2,-h/2,w,h,16,'rgba(10,9,16,.92)',2,'rgba(255,255,255,.28)');x.shadowColor='transparent';T(a,0,b?-20:3,44);if(b)T(b,0,30,30,'#c9cbe0',500);x.restore()}
let KEY=new Set();
function words(t,Y=1392){for(let i=0;i<CT.length;i++){const e=C[i]+CD[i];if(t<C[i]-.02||t>=Math.min(e+.18,(C[i+1]??1e9)-.02))continue;const W_=CT[i].split(' '),n=W_.map(w=>w.replace(/[^a-z0-9$%]/gi,'').length+1.6+(/[.,!?]$/.test(w)?2.4:0)+(/^\d/.test(w)?5:0)),s=n.reduce((a,b)=>a+b);let q=C[i],G=[],j=0;
  const ex=WT[i]&&WT[i].length==W_.length?WT[i].map(w=>w[1]):null;
  while(j<W_.length){let k=j+1,d=n[j],s_=W_[j];const j0=j;if(k<W_.length&&s_.length<4&&!/[.,!?]$/.test(s_)&&(s_+W_[k]).length<9){s_+=' '+W_[k];d+=n[k];k++}if(ex){G.push([s_,Math.max(C[i],ex[j0]-.03),(k<W_.length?ex[k]-.03:e)]);q=ex[k]}else G.push([s_,q,q+=d/s*CD[i]]);j=k}
  const g=G.find(g=>t<g[2])||G[G.length-1],p=back(cl((t-g[1])/.1)*.5+.5),z=g[0].length>11?88:104,kw=g[0].toLowerCase().split(' ').some(w=>KEY.has(w.replace(/[^a-z0-9%]/g,'')));x.save();x.setTransform(1,0,0,1,0,0);x.translate(540,Y);x.scale(p,p);x.font=`700 ${z}px Poppins`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.shadowColor='rgba(0,0,0,.75)';x.shadowBlur=20;x.shadowOffsetY=6;x.lineWidth=14;x.strokeStyle='rgba(8,6,14,.85)';const v=g[0].replace(/[.,]$/,'');x.strokeText(v,0,0);x.shadowColor='transparent';x.fillStyle=kw?'#ffd84a':'#fff';x.fillText(v,0,0);x.restore();return}}
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abfgcd'};
function seg7(g,s,X,Y,h,c,off){const w=h*.52,k=h*.1,u={a:[k,0,w-k,0],b:[w,k,w,h/2-k*.5],c:[w,h/2+k*.5,w,h-k],d:[k,h,w-k,h],e:[0,h/2+k*.5,0,h-k],f:[0,k,0,h/2-k*.5],g:[k,h/2,w-k,h/2]};let a=X;for(const q of s){if(q=='.'||q==':'){for(const y of q=='.'?[h]:[h*.3,h*.7])oval(g,a+k*.4,Y+y,k*.75,k*.75,c,0);a+=k*2.6;continue}for(const m in u){const on=(SEG[q]||'').includes(m);if(!on&&!off)continue;const v=u[m];strk(g,[[a+v[0],Y+v[1]],[a+v[2],Y+v[3]]],k*1.25,on?c:off)}a+=w+k*3}return a-X}
function hud(min,sub,al=1){if(al<=0)return;const m=((Math.round(min)%1440)+1440)%1440,h=Math.floor(m/60),s=(h%12||12)+':'+String(m%60).padStart(2,'0');x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=al;box(x,340,150,400,sub?150:112,22,'rgba(10,9,16,.88)',2,'rgba(255,255,255,.22)');x.shadowColor='rgba(255,150,60,.9)';x.shadowBlur=16;const wd=seg7(LG,s,0,-999,60,'#000');seg7(x,s,520-wd/2+(h%12==1||h%12==11||h%12==0||h%12>9?0:0),176,60,'#ffb35c');x.shadowBlur=0;T(h<12?'AM':'PM',692,206,34,'#ffb35c');if(sub)T(sub,540,274,31,'#e6e7f5',500);x.restore()}
