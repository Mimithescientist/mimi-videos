// Side-view people and small helpers for the walkthrough videos. Turned on with "people":true in ep.json
const IR=['#8d95a6','#5a6172','#343947'],BR=['#f3cf7a','#b9853a','#6b4517'];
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
function wipe(){}
