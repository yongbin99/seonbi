// The south-east in early summer 1800: Hullyeonwon, the Military Training Office, with its shooting hall and wide ground; Hadogam, the Lower Camp, with its musket and powder workshops;
// Yeomchocheong, the saltpetre works by Majeon bridge; Namsoyeong, the South Camp below the wall; the East School. Their places, duties and sizes in bays are recorded, but no plan of any of them:
// the ground plans here are guessed from the recorded parts and from the plans of the King's Own Guard and the academy.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the front. h Hullyeonwon, d Hadogam, n saltpetre works (its gate looks west), s Namsoyeong, k East School
const FH=fr(1890,196,-.28),FS=fr(1900,1255,-.25);
export const F={h:FH,q:FH,d:fr(2232,390,0),n:fr(1695,170,0),s:FS,m:FS,k:fr(1590,-200,0)};
export const at=(f,a,b)=>F[f].to(a,b);
// walled plots; q is the open training ground of Hullyeonwon, m the powder magazine of the South Camp
export const PLOT={h:[[-44,-70],[44,-70],[44,-14],[-44,-14]],q:[[-62,-13],[62,-13],[56,60],[46,150],[40,194],[-62,212]],d:[[-76,-100],[76,-100],[76,50],[50.6,98],[-76,98]],n:[[-50,-41],[50,-41],[50,41],[-50,41]],
  s:[[-38,-78],[38,-78],[38,30],[-38,30]],m:[[-36,42],[36,42],[36,72],[-36,72]],k:[[-22,-24],[22,-24],[22,24],[-22,24]]};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0,no='')=>{for(const f in F){if(f===no)continue;const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
export const box=(x,z)=>x>1560&&x<2330&&z>100&&z<510||x>1800&&x<1990&&z>1150&&z<1360||x>1545&&x<1635&&z>-240&&z<-50;
// ways: the road to the south gate runs on past the camp, short ones lead to the gates
const LANE=[[[[1854,1250],[1849,1272],[1842,1302]],6],[[at('s',-39,-20),[1858,1223]],5],[[[1842.5,1300],at('s',-24,36),at('s',34,36)],4],[[at('d',0,97),[2229,512],[2214,536],[2203,549]],6],[[at('n',-49,6),[1637,176]],5],[[at('k',0,23),[1588,-152],[1575,-110],[1557,-66]],4.4],[[at('h',-30,214),at('h',-26,186)],6]];
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>seg(P,x,z)<w/2+e);
// grass on the training ground: not where the archers stand, nor on the riders' track, nor in the fields
export const onGrass=(x,z)=>{if(inPlot(x,z,-1)!=='q')return false;const[a,b]=F.h.of(x,z);return b>20&&Math.abs(a-36)>3.4&&!(a<-34&&b>63&&b<178)};
export const taken=(x,z)=>box(x,z)&&!!inPlot(x,z,.4);
// round the plots the ground was levelled after the streets had been filled: the height things stand at there, or null
export const lift=(x,z)=>box(x,z)&&inPlot(x,z,9)?terrainH(x,z):null;
const levS=(a,b)=>{const y=48.2+b*.0185,w=Math.abs(b+24)<3.4;return y-2.8*clamp(w?(a+7)/20:(a+1)/6,0,1)},LN=26.95;
export function dongnam(){const W=D.W,H0=D.houses.map(h=>box(h[0]/10,h[1]/10)?terrainH(h[0]/10,h[1]/10):null);
  // lanes drawn from modern streets stop at the walls and at the edge of the training ground
  const R=W.roads,was=[];for(const r of[...R]){if(r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    if(!Q.some(q=>box(...q)))continue;const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||inPlot(x,z,1)==='q'&&!onGrass(x,z));const turf=D.turf;D.turf=(x,z)=>turf?.(x,z)||box(x,z)&&onGrass(x,z);
  // level ground
  pad(...at('h',0,-42),88,56,-.28,()=>27.0,5);pad(...at('h',0,5),64,26,-.28,()=>26.8,7);pad(...at('d',0,-1),152,198,0,()=>28.0,5);pad(...at('n',0,0),100,82,0,()=>LN,6);
  pad(...at('s',0,-3),76,152,-.25,(a,b)=>levS(a,b-3),7);{const y=terrainH(1590,-200);pad(...at('k',0,0),44,48,0,()=>y,4)}
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  for(const[id,f,a,b,t]of[['hullyeon','q',0,14,'The Military Training Office, where the soldiers’ examinations were held. Its hall looks down a shooting range of 120 paces. The wide ground beside it is known in town for its cabbages.'],['hadogam','d',0,20,'The Lower Camp, largest branch of the Military Training Command: 390 bays of barracks, stores and workshops for muskets and gunpowder.'],['namso','s',-14,-30,'The South Camp of the Royal Guards, 194 bays, with a powder magazine beside it. In March 1800 more than fourteen thousand men sat the military examination here.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);if(t)p.t=t}
  for(const o of[{id:'yeomcho',f:'n',a:0,b:0,ko:'염초청',hj:'焰硝廳',en:'Yeomchocheong, the saltpetre works',cat:'office',c:'S',t:'Here saltpetre for gunpowder is boiled out of earth scraped from under old houses. 211 bays beside Majeon bridge, belonging to the Military Training Command.'},{id:'donghak',f:'k',a:0,b:6,ko:'동학',hj:'東學',en:'Donghak, the East School',cat:'school',c:'D',t:'One of the Four Schools of the capital. By 1800 little teaching is left; the exact place is uncertain.'}])if(!W.places.some(p=>p.id===o.id)){const[x,z]=at(o.f,o.a,o.b),{f,a,b,...p}=o;W.places.push({...p,x,z})}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,6.4));c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    for(const f in F){c.fillStyle=f==='q'?'rgba(255,60,0,.5)':'rgba(255,60,0,.7)';c.beginPath();const o=F[f],m=PLOT[f].reduce((s,q)=>[s[0]+q[0]/PLOT[f].length,s[1]+q[1]/PLOT[f].length],[0,0]);PLOT[f].forEach((q,i)=>{const l=Math.hypot(q[0]-m[0],q[1]-m[1]),t=1-2.4/l,[x,z]=o.to(m[0]+(q[0]-m[0])*t,m[1]+(q[1]-m[1])*t);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    // worn lines: before the shooting hall, the track of the riders, the path of the arrow boys
    c.strokeStyle='rgba(255,60,0,.8)';px(c,[at('h',-26,16),at('h',26,16)],9);px(c,[at('h',36,4),at('h',37,90),at('h',34,176)],5);px(c,[at('h',-24,20),at('h',-22,100),at('h',-10,152)],2.4);c.restore()}}
// the simple buildings and walls of the earlier version
export const oldEn=o=>/^(하도감|남소영|훈련원|염초청|동학)/.test(o.name||'');
export const oldEw=(x,z)=>box(x,z)&&(!!inPlot(x,z,3)||x>1800&&x<1885&&z>1240&&z<1310||x>2170&&x<2312&&z>370&&z<475);
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='h';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f,pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,k='w',gaps=[])=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-o;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r)}}s=g+h}};
  // a row of ranges between two points; right: they open to the right of the way along it. Ends: gable (1), partition (0), nothing (2)
  const two=/^(lou|lob)$/,len=k=>k==='rh'?4.8:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw,o);else if(e0===0&&right===false)a('gw',x,z,bw,o);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1===1)a(two.test(ks[ks.length-1])?'lof':'rf',x+ux*t,z+uz*t,fw,o);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw,o);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  // ---- Hullyeonwon: the office behind, the shooting hall before it, three ranges of 120 paces
  f='h';a('gta',0,-19.6,'S',{f:['bh'],o:'훈련원'});row(4.4,-19.6,1,0,'N',['rb','wep','ra','sta','sta'],0);row(-4.4,-19.6,-1,0,'N',['ra','wep','rc','rb','ra'],0);for(const s of[1,-1]){run(s*41.4,-17.6,s*43.6,-17.6);run(s*43.6,-17.6,s*43.6,-69.6)}run(43.6,-69.6,-43.6,-69.6);
  a('dsc',0,-47,'S',{o:'훈련원 대청'});a('smh',-24,-45,'S');a('nca',25,-45,'S');row(-40,-28,0,-1,'E',['rb','ra','rc','ra']);row(40,-56.8,0,1,'W',['ra','rb','rc','ra']);row(-18,-65,1,0,'S',['rb','ra','rc','ra','rb']);a('wel',-13,-33,'S');a('prv',35,-66,'S');
  a('sac',0,5,'S',{o:'훈련원 사청'});a('awn',-19,7,'S');a('awn',19,7,'S');for(const x of[-16,0,16]){a('tg2',x,161,'N');a('bst',x+2.6,15.4,'S')}for(const z of[16,52,88,124,160])a('hay',42,z,'W');a('rel',35,-5.6,'S');
  for(const x of[-55.4,-47.6,-39.8])for(const z of[70,80.4,90.8,101.2,111.6,122])if(!(x>-41&&z>115))a('cab',x,z,'S');for(const x of[-55.4,-47.6])for(const z of[150,160.4,170.8])a('cab',x,z,'S');
  // ---- Hadogam: barracks and stores round the drill yard, the musket department behind on the left, the powder department on the right
  f='d';a('gta',0,92.4,'S',{f:['bd'],o:'하도감'});row(4.4,92.4,1,0,'N',['rb','ra','sta','sta','rc','ra'],0);row(-4.4,92.4,-1,0,'N',['ra','rc','rb','sta','sta','ra','rc','rh','rb'],0);run(48,94.4,50.4,94.4);run(50.4,94.4,75.4,50);run(75.4,50,75.4,-99.4);run(75.4,-99.4,-75.4,-99.4);run(-75.4,-99.4,-75.4,94.4);run(-75.4,94.4,-67.8,94.4);
  row(-71.6,84,0,-1,'E',['bar','bar','rh','bar','bar','rb','bar','bar','ra']);row(71.6,4,0,1,'W',['wep','wep','can','wep','can','wep']);
  a('cmd',0,11,'S',{o:'하도감 대청'});a('dsc',-29,6,'S');a('dsc',29,6,'S');a('arm',-15.4,19,'S');a('arm',15.4,19,'S');a('flg',-4.6,23.4,'S');a('flg',4.6,23.4,'S');a('tgt',61,46,'W');a('tgt',57,60,'W');a('wel',-58,8,'S');a('wel',50,18,'S');a('prv',-71.6,8,'E');
  run(-75.4,-6,75.4,-6,'w',[[37.4,1.9],[113.4,1.9]]);a('ogg',-38,-6,'S');a('ogg',38,-6,'S');run(0,-6,0,-99.4,'w',[[24,1.9]]);a('ogg',0,-30,'E');
  a('smh',-27,-17,'S',{o:'하도감 조총색'});row(-71.6,-13,0,-1,'E',['frg','frg','frg','frg','frg','frg','ra']);row(-61,-95.4,1,0,'S',['frg','frg','brl','brl','stk','stk','rb','rh']);row(-54,-46,1,0,'S',['brl','stk','wep','wep','stk']);row(-54,-71,1,0,'S',['brl','stk','brl','rc','wep']);
  row(-5,-90,0,1,'W',['lou','lob','lob','lou','lob','lou']);a('slg',-59,-22,'S');a('slg',-59.4,-58,'S');a('slg',-40,-84.6,'S');a('wel',-34,-58,'S');a('wel',-52,-31,'S');a('vat',-22,-58,'S');a('vat',-54,-84.6,'S');a('wod',-24,-85,'S');
  a('smh',27,-17,'S',{o:'하도감 화약색'});row(15,-42,1,0,'S',['pow','pow']);row(37,-42,1,0,'S',['pow','pow']);for(const x of[20,31,42])a('dry',x,-57,'S');row(71.6,-68,0,1,'W',['coo','rb','rh','mig','mig','mig','mig']);a('wel',56,-24,'S');a('vat',52.4,-57,'S');a('vat',14,-31,'S');a('vat',52.4,-66,'S');
  run(9,-74,63,-74,'w',[[27,1.9]]);a('ogg',36,-74,'S');run(9,-74,9,-99,'w');run(63,-74,63,-99,'w');for(const x of[16,26.4,42.4,52.8])row(x-3.6,-88,1,0,'S',['mag']);
  // ---- Yeomchocheong: sheds of earth round the yard, the washing jars along the stream, five boiling houses standing free of each other
  f='n';a('gto',-46.4,6,'W',{f:['bx'],o:'염초청'});row(-46.4,8.1,0,1,'E',['rb','eth','eth','rh'],0);row(-46.4,3.9,0,-1,'E',['ra','eth','eth','eth','rc'],0);row(-38,37,1,0,'N',['eth','eth','eth','ra','rb','eth','eth','eth','rc','rh']);row(-38,-37,1,0,'S',['lye','lye','lye','lye','lye','lye','lye','lye','rb','ra']);row(46.4,-30,0,1,'W',['coo','coo','coo','rb','rc','mig','ra','rh']);
  run(-48.4,34.8,-48.4,40.4);run(-48.4,-32.4,-48.4,-40.4);run(-49,-40.4,49.4,-40.4);run(49.4,-40.4,49.4,40.4);run(49.4,40.4,-49,40.4);
  for(const[x,z]of[[-26,-15],[-7,-15],[12,-15],[-22,11],[-3,11]])a('bol',x,z,'S',{o:'염초청 자초간'});a('smh',28,14,'S',{o:'염초청 대청'});for(const[x,z]of[[-16.6,-27.4],[2.4,-27.4],[14,3],[-34,-1]])a('vat',x,z,'S');for(const[x,z]of[[30,-26],[30,-23.6],[36.6,-26],[16,28.4],[23,28.4],[-30,24.6]])a('wod',x,z,'S');a('wel',-37,20,'S');a('wel',30,-8,'S');a('prv',41,37,'N');
  // ---- Namsoyeong: hall and quarters on the upper terrace by the road, the eighteen stores below them; beyond a way the powder magazine in a wall of its own
  f='s';a('gta',-33.6,-20,'W',{f:['bn'],o:'남소영'});row(-33.6,-15.6,0,1,'E',['rb','ra','sta','rc','rb','rh'],0);row(-33.6,-24.4,0,-1,'E',['ra','wep','wep','rb','bar','rc','bar'],0);run(-35.6,26,-35.6,29.4);run(-37.4,29.4,37.4,29.4);run(37.4,29.4,37.4,-77.4);run(37.4,-77.4,-37.4,-77.4);run(-35.6,-75.6,-35.6,-77.4);
  a('cmd',-16,-62,'S',{o:'남소영 대청'});a('arm',-27,-49,'E');a('flg',-20.6,-50.4,'S');a('flg',-11.4,-50.4,'S');a('awn',-16,-38,'S');row(-28,25.6,1,0,'N',['bar','bar','bar','rh']);a('smh',-14,6,'S');a('wel',-24,8,'S');a('hit',-9,-8,'S');
  row(33.6,-72,0,1,'W',['lou','lob','lob','lou','lob','lob','lou','lob','lou']);row(33.6,-4,0,1,'W',['mig','mig','rh','mig']);row(9,-73,1,0,'S',['bar','bar','rh']);row(8.4,25.6,1,0,'N',['can','can']);a('wel',14,-56,'S');a('tgt',17,16,'N');a('prv',9,-62,'E');
  f='m';run(-35.4,42.6,35.4,42.6,'w',[[13.4,1.9]]);a('ogg',-22,42.6,'S');run(35.4,42.6,35.4,71.4);run(35.4,71.4,-35.4,71.4);run(-35.4,71.4,-35.4,42.6);for(const x of[-28.6,-17.4,12,21.4,30.6]){row(x-3.6,49.6,1,0,'S',['mag']);row(x-3.6,65.4,1,0,'N',['mag'])}a('vat',-22,57.6,'S');a('vat',21,57.6,'S');
  // ---- the East School: lecture hall between two dormitories, like the Central School
  f='k';a('gto',0,20.2,'S',{f:['bk'],o:'동학'});row(2.1,20.2,1,0,'N',['ra','rb'],0);row(-2.1,20.2,-1,0,'N',['rh','rc'],0);run(17.4,22.8,21.4,22.8);run(-15,22.8,-21.4,22.8);for(const s of[1,-1])run(s*21.4,22.8,s*21.4,-23.4);run(21.4,-23.4,-21.4,-23.4);
  a('mrh',0,-6.6,'S',{o:'동학 명륜당'});row(-17.4,10,0,-1,'E',['slp','slp']);row(17.4,-4.4,0,1,'W',['slp','slp']);row(-6,-19,1,0,'S',['rh','ra']);a('wel',-15,-14,'S');
  return P}
