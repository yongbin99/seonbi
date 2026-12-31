// The shrines and altars outside the walls in early summer 1800: Dongmyo and Nammyo, shrines of the Chinese general Guan Yu east and south of the city; Seonnongdan, the altar of the first farmers, with the king's own field beside it; Seonjamdan, the altar of silk.
// The halls of both shrines with their statues, the side halls, the tents' platforms and the measures of the altars are recorded. The size of the courts, the gates' distances, the platforms at the field and everything about the keepers' houses are guessed.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the south. m Dongmyo, s Nammyo, n Seonnongdan with the field, j Seonjamdan
export const F={m:fr(3111.8,-351.8,.41),s:fr(-776.4,1520.6,.10),n:fr(4314.3,-1243.1,0),j:fr(1438.1,-2608.3,0)};
export const at=(f,a,b)=>F[f].to(a,b);
export const PLOT={m:[[-31,-38],[31,-38],[31,64],[17,64],[17,84],[-17,84],[-17,64],[-31,64]],s:[[-49,-24],[50,-24],[50,33],[46,40],[22,40],[21,24],[-49,24]],n:[[-24.4,-24.4],[24.4,-24.4],[24.4,20],[112,20],[112,85],[33,85],[33,24.4],[-24,24.4],[-24,26],[-46,26],[-46,3],[-24.4,3]],j:[[-17,-15],[17,-15],[17,29],[-17,29]]};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in F){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
const L_=(f,...P)=>P.map(q=>at(f,...q));
const LANE=[[L_('m',[0,85],[-2,88],[-24,90],[-39,80],[-41,40],[-40,-10],[-41,-42]),4],[L_('s',[34,40],[31,45],[8,46],[-14,38],[-40,33],[-62,30],[-86,28],[-106,26]),4],[[[-819.4,1514.6],[-831,1523],[-833,1540],[-826,1551.5]],3],[L_('n',[0,24],[0,31],[14,34],[24,60],[25,92],[20,130],[27,172]),4],[L_('n',[14,34],[60,33.4],[110,33.4]),3],[[[1449.1,-2579.3],[1457,-2581],[1460,-2590],[1460,-2622],[1448,-2634],[1432.1,-2644.3]],3],[L_('j',[0,29],[2,33],[9,31.6]),3]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
export const box=(x,z)=>(x>2990&&x<3240&&z>-470&&z<-230||x>-910&&x<-690&&z>1470&&z<1590||x>4250&&x<4450&&z>-1290&&z<-1050||x>1400&&x<1480&&z>-2660&&z<-2560)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const taken=(x,z)=>!!inPlot(x,z,.4)||onLane(x,z,2);
export const lift=(x,z)=>inPlot(x,z,9)?terrainH(x,z):null;
export const LV={m:24.3,s:49.6,w:48.6,n:25.05,f:24.35,j:60.6,t:59.6};
export function oegwak(){const W=D.W,H0=D.houses.map(h=>inPlot(h[0]/10,h[1]/10,14)?terrainH(h[0]/10,h[1]/10):null);
  const R=W.roads,was=[];for(const r of[...R]){if(r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);if(!P.some((q,i)=>i&&['m','s','n','j'].some(f=>{const b=BB[f],[x,z]=q,[u,v]=P[i-1];return Math.max(x,u)>b[0]-3&&Math.min(x,u)<b[2]+3&&Math.max(z,v)>b[1]-3&&Math.min(z,v)<b[3]+3})))continue;
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,1));
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('m',0,73,34,24,LV.m-.25,6);p('m',0,13,62,104,LV.m,6);
  p('s',-44,0,12,50,LV.w,10);p('s',34,30,26,22,LV.s-.1,7);p('s',6,0,89,49,LV.s,7);
  p('n',72,53,80,66,LV.f,10);p('n',-35,14.5,24,24,LV.n-.1,7);p('n',0,0,50,50,LV.n,8);
  p('j',0,21.4,35,15.4,LV.t,7);p('j',0,-1.4,35,28.4,LV.j,8);
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  if(!W.places.some(p=>p.id==='jeokjeon'))W.places.push({id:'jeokjeon',ko:'동적전',hj:'東籍田',en:'The king’s own field',x:0,z:0,cat:'natural',c:'S',t:''});
  for(const[id,f,a,b,t]of[['dongmyo','m',0,-20,'Shrine of the Chinese general Guan Yu, built from 1599 to 1601 with money from the Wanli emperor of Ming, whose officers believed that he had helped them in the war against Japan. Two roofs meet over one hall. Inside sits his statue of gilt bronze, two and a half metres high.'],['nammyo','s',-24,0,'The older shrine of Guan Yu, begun in 1598 by a Ming general at his own camp. The hall looks east and has blue tiles. People say that the painted statue here shows him alive, and the gilt one at Dongmyo after his death.'],
    ['seonnong','n',0,0,'Altar of the two who taught mankind to farm, Sinnong and Hujik. The rite is held in the second month. Afterwards the king may plough five furrows with his own hands in the field below.'],['jeokjeon','n',72,57,'Field of the state beside the altar, some hundred gyeol in all. Its grain goes to the great rites. In 1767 King Yeongjo ploughed five furrows here, his grandson seven and the ministers nine.'],['seonjam','j',0,0,'Altar of Lady Seoreung, who is said to have raised the first silkworms. Mulberries grow on the terrace in front.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);p.t=t}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  const FILL=[['m',[[-29,-36],[29,-36],[29,62],[-29,62]],.68],['m',[[-15,64],[15,64],[15,82],[-15,82]],.6],['s',[[-37,-21],[47,-21],[47,30],[24,30],[24,21],[-37,21]],.68],['s',[[-48,-21],[-40,-21],[-40,21],[-48,21]],.5],['n',[[-22,-22],[22,-22],[22,22],[-22,22]],.6],['n',[[-44,5],[-26,5],[-26,24],[-44,24]],.55],['n',[[35,22],[110,22],[110,83],[35,83]],.82],['j',[[-15,-13],[15,-13],[15,12],[-15,12]],.55],['j',[[-15,14],[15,14],[15,27],[-15,27]],.5]];
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,6.4));c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    for(const[f,P,q]of FILL){c.fillStyle=`rgba(255,60,0,${q})`;c.beginPath();P.forEach((q,i)=>{const[x,z]=at(f,...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    c.restore()}}
// the simple buildings and walls of the earlier version
export const oldBn=o=>/^(동묘|남묘|삼문|협문|선농단|선잠단)/.test(o.name||'')&&!!inPlot(o.x,o.z,45);
export const oldNb=(x,z)=>!!inPlot(x,z,8);
// models taken over from the older areas
const OF={};for(const[p,l]of[['L_','og hma v10 v5 v2 stp'],['I_','smh wel ra rb rc rh rf prv w10 w5 w2'],['Na_','heo'],['Nb_','t10 t5 t2'],['J_','hsa pwi yeg'],['B_','fnc']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Oe_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='m';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})};
  const run=(x0,z0,x1,z1,k='w',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if(k!=='t'&&(k==='v'?'ad':'cd').includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const w=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-w;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0)a('rf',x,z,bw,o);let t=0;for(const k of ks){const l=k==='rh'?4.8:7.2;a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1)a('rf',x+ux*t,z+uz*t,fw,o)};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  // ---- Dongmyo: the hall behind its terrace, the painted side halls, the inner gate; south of it the outer court with the platform for the king's tent and the house of those who serve the rites
  {const M={Y:LV.m};a('dgh',0,-22,'S',{Y:LV.m+.36,o:'동묘 정전'});a('dwt',0,-8,'S',M);a('hdg',7.3,-3.8,'S',{Y:LV.m+.98});a('hdg',-8.8,-5.5,'W',{Y:LV.m+.98});a('dsh',21.4,8.6,'W',{...M,o:'동묘 동무'});a('dsh',-21.4,8.6,'E',{...M,o:'동묘 서무'});
    a('nig',0,25,'S',{...M,o:'동묘 내삼문'});run(5.2,25,29.4,25,'v',[],M);run(-29.4,25,-5.2,25,'v',[[7,1.9]],M);a('og',-22.4,25,'S',M);
    run(29.4,-36.4,-29.4,-36.4,'w',[],M);run(-29.4,-36.4,-29.4,62.4,'w',[],M);run(29.4,62.4,29.4,-36.4,'w',[],M);a('dog',0,62.4,'S',{...M,o:'동묘 외삼문'});for(const s of[1,-1]){a('og',s*9.4,62.4,'S',M);run(s*7.4,62.4,s*5.0,62.4,'w',[],M)}run(11.4,62.4,29.4,62.4,'w',[],M);run(-29.4,62.4,-11.4,62.4,'w',[],M);
    a('eom',20,43.6,'W',{...M,o:'동묘 어막대'});a('smh',-19.6,40.6,'S',{...M,o:'동묘 재실'});run(-29.4,34.4,-9.6,34.4,'v',[],M);run(-9.6,34.4,-9.6,53,'v',[[9.6,2.2]],M);run(-9.6,53,-29.4,53,'v',[],M);a('wel',-24,57.6,'S',M);
    a('hma',5.4,69,'E');row(-13.6,79,1,0,'N',['rb','rh'],1,1);row(5,79,1,0,'N',['ra'],1,1);a('prv',14.6,70,'S')}
  // ---- Nammyo: the hall looks east down its court; the way in from the south turns twice
  f='s';{const M={Y:LV.s},w={Y:LV.w};a('nhl',-27.4,0,'E',{...M,o:'남묘 정전'});a('npa',-2.2,-15.6,'S',{...M,o:'남묘 북무'});a('npb',-2.2,15.6,'N',{...M,o:'남묘 남무'});a('nst',-11.8,-15.6,'S',{...M,o:'남묘 비각'});a('nst',-11.8,15.6,'N',{...M,o:'남묘 비각'});a('lan',-13,-3.4,'E',M);a('lan',-13,3.4,'E',M);
    a('nig',11,0,'E',{...M,o:'남묘 내삼문'});run(11,-5.2,11,-22,'v',[],M);run(11,22,11,5.2,'v',[],M);a('nbp',18,-16.4,'S',M);a('smh',19.4,13.8,'S',{...M,o:'남묘 재실'});run(12,9.2,27,9.2,'v',[],M);run(27,9.2,27,21,'v',[[5.4,2.2]],M);
    a('fla',15.4,-6.6,'E',M);a('flb',15.4,6.6,'E',M);a('eom',38,-14,'S',{...M,o:'남묘 어막대'});a('stl',29,-15,'S',M);row(46.2,2,0,1,'W',['ra','rh'],1,1,M);a('wel',42.6,18.6,'S',M);
    run(48.4,-22,-38.4,-22,'w',[],M);run(48.4,32,48.4,-22,'w',[],M);run(25.4,22,25.4,32,'w',[],M);run(-38.4,22,25.4,22,'w',[],M);run(-38.4,-22,-38.4,22,'w',[[31,1.9]],M);a('og',-38.4,9,'E',M);
    a('dog',35,32,'S',{...M,o:'남묘 외문'});for(const s of[1,-1])a('sid',35+s*7.6,31.4,'S',M);run(48.4,32,44.6,32,'w',[],M);
    run(-39.2,-22,-39.2,22,'t',[],{Y:LV.s-.03});a('stp',-39.3,9,'W',w);a('smh',-44.2,-12,'S',{...w,o:'남묘 수복방'});a('heo',-44.4,17,'S',w);a('hma',28,37,'E')}
  // ---- Seonnongdan: the altar in two low walls with a red gate on every side, the pit in the north, the keepers' yard; the royal field with its two platforms
  f='n';{const N={Y:LV.n},G={Y:LV.f};a('snd',0,0,'S',{...N,o:'선농단'});a('snt',0,0,'S',N);for(const r of[11.6,23]){for(const d of'SENW'){const q=Q[d];a('hsa',Math.sin(q)*r,Math.cos(q)*r,d,N)}run(r,r,-r,r,'y',[[r,1.9]],N);run(r,-r,r,r,'y',[[r,1.9]],N);run(-r,-r,r,-r,'y',[[r,1.9]],N);run(-r,r,-r,-r,'y',[[r,1.9]],N)}
    a('yeg',-8,-17.6,'S',N);a('pwi',7.4,17,'S',N);a('smh',-35,10,'S',{o:'선농단 재실'});row(-43,20,1,0,'N',['rb','rh'],1,1);a('wel',-28.4,17,'S');a('hma',4,29.5,'E');
    a('cgd',56,26.6,'S',{...G,o:'친경대'});a('cgd',86,26.6,'S',{...G,o:'관경대'});for(let i=0;i<6;i++)for(let j=0;j<5;j++)a(j<2&&i>0?'fua':'fub',42+i*12,41.4+j*9.2,'S',{Y:LV.f+.02});a('plw',64,46,'E',{Y:LV.f+.05});a('plw',80,55.2,'E',{Y:LV.f+.05});a('sbx',50,33.2,'S',G);a('sbx',72,31,'S',G)}
  // ---- Seonjamdan: the altar, one step lower the terrace with the mulberries
  f='j';{const J={Y:LV.j},T={Y:LV.t};a('snd',0,0,'S',{...J,o:'선잠단'});a('snj',0,0,'S',J);const r=10.4;for(const d of'SENW'){const q=Q[d];a('hsa',Math.sin(q)*r,Math.cos(q)*r,d,J)}run(r,r,-r,r,'y',[[r,1.9]],J);run(r,-r,r,r,'y',[[r,1.9]],J);run(-r,-r,r,-r,'y',[[r,1.9]],J);run(-r,r,-r,-r,'y',[[r,1.9]],J);a('yeg',-12.4,-9,'S',J);
    run(-15.6,12.9,-1.2,12.9,'t',[],{Y:LV.j-.03});run(1.2,12.9,15.6,12.9,'t',[],{Y:LV.j-.03});a('stp',0,12.7,'S',T);run(15.6,-13.6,-15.6,-13.6,'y',[],J);run(-15.6,-13.6,-15.6,12.6,'y',[],J);run(15.6,12.6,15.6,-13.6,'y',[],J);run(-15.6,13,-15.6,27.6,'y',[],T);run(15.6,27.6,15.6,13,'y',[],T);run(-15.6,27.6,15.6,27.6,'y',[[15.6,1.9]],T);a('hsa',0,27.6,'S',T);
    a('sil',-10,17.6,'S',{...T,o:'잠박 시렁'});a('hma',4.4,24.6,'E',T)}
  return P}
