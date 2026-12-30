// Bukchon, the quarter of the great houses, about 1800: levels, the stream and lanes of Jae-dong and Gye-dong, and where everything stands.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames, first axis east, second south: m the princess's mansion, y the minister's house, p the brick house of Park Ji-won, c small houses, o the royal observatory
export const F={m:fr(168,-900,.32),y:fr(280,-938,.06),p:fr(364.5,-961,.06),c:fr(367,-902,.06),o:fr(441,-855,.06)};
export const at=(f,a,b)=>F[f].to(a,b);
// plots [a0,b0,a1,b1] and, inside them, the trodden yards
export const PLOT={m:[-43,-69,48.6,46.6],y:[-41,-43,42,28.4],p:[-25,-21,25,23],c:[-28.5,-23,28.5,17],o:[-23,-18,25,21]};
export const YARD={m:[[-28,-6.6,47,45],[8.7,-43,47,-6.6],[-42,-33,-12,-6.6],[23,-65,41,-43]],y:[[-40,-22,41,27],[14.5,-36,33.5,-19.5]],p:[[-24,-20,8,22],[8,-20,24,2]],c:[[-28,-22,28,16]],o:[[-22,-17,24,20]]};
const lev={m:b=>b<-12?lerp(42.25,41.45,clamp((b+50)/6,0,1)):lerp(41.45,40.55,clamp((b+8)/30,0,1)),y:b=>lerp(40.75,40.3,clamp((b+13)/18,0,1)),p:()=>40.8,c:b=>lerp(40.35,40.05,clamp((b+20)/34,0,1)),o:()=>39.6};
// the stream of Jae-dong: the wide modern street runs over its covered bed; here it flows beside the lane again [x, z, width]
const BED=[[141,-1088,2],[150,-1060,2.1],[160,-1032,2.2],[172,-1015,2.2],[184,-997,2.2],...[-66,-40,-10,20,50].map(b=>[...F.m.to(51.9,b),2.2]),[243,-838,2.4],[252,-806,2.6],[248,-784,2.7],[238,-764,2.8],[228,-745,2.9],[221,-729,3],[211,-708,3.1],[199,-684,3.2]];
const LANE=[[[176,-1028],[187,-1016],[196,-1002],[201.5,-985],[223.5,-918.4],[239.3,-871],[256,-826],[276,-769],[282,-759]],[[201.5,-985],[194.6,-984.4],[178,-981],[150,-979],[134,-979],[131,-984],[132,-992]],[[81,-830],[84,-854],[84,-878],[86,-902],[92,-925],[100,-945],[110,-968],[114,-986]]];
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
let RUN=null;
export const water=(x,z,e=0)=>{const[p,w]=RUN||[[],[]];for(let i=1;i<w.length;i++){if(Math.abs(p[i*2]-x)+Math.abs(p[i*2+1]-z)>16+e)continue;if(dl([[p[i*2-2],p[i*2-1]],[p[i*2],p[i*2+1]]],x,z)<w[i]/2+e)return true}return false};
export const onLane=(x,z,e=0)=>LANE.some((P,i)=>dl(P,x,z)<(i?1.6:2.4)+e);
const box=(T,x,z,e)=>{for(const f in T){const[a,b]=F[f].of(x,z);for(const q of f&&Array.isArray(T[f][0])?T[f]:[T[f]])if(a>q[0]-e&&a<q[2]+e&&b>q[1]-e&&b<q[3]+e)return f}return null};
export const inPlot=(x,z,e=0)=>box(PLOT,x,z,e),inYard=(x,z,e=0)=>box(YARD,x,z,e);
// the plain observatory of the earlier version
export const oldBk=(k,x,z)=>x>417&&x<466&&z>-879&&z<-831;
export function bukchon(){const W=D.W;
  // names on the map; the quarter's own label moves to its rebuilt part
  {const p=W.places.find(p=>p.id==='bukchon');if(p){p.x=250;p.z=-925;p.t+=' Rebuilt here: a princess’s mansion, a minister’s house, a scholar’s brick house, cottages and the star-watching platform.'}
   for(const[id,f,a,b,ko,hj,en,c,t]of[['neungseong','m',5,-12,'능성위궁','綾城尉宮','Neungseongwi-gung, a princess’s mansion','D','The house of Princess Hwagil (1754 to 1772), daughter of King Yeongjo, and her husband Gu Min-hwa. Footings of six buildings were found in 2016; the plan shown here is a reconstruction.'],['baeksong','m',-11,-56,'재동 백송','齋洞 白松','The white pine of Jae-dong','S','A lacebark pine about six hundred years old. It still stands today.'],['gyesan','p',2,-6,'계산초당','桂山草堂','Park Ji-won’s brick house','C','Built in 1796 by the writer Park Ji-won, who had seen brick building in China. He died here in 1805. The exact spot is not known.']]){const[x,z]=F[f].to(a,b);if(!W.places.some(p=>p.id===id))W.places.push({id,ko,hj,en,x,z,cat:'civic',c,t})}}
  for(const f in F){const[a0,b0,a1,b1]=PLOT[f],b=(b0+b1)/2;pad(...F[f].to((a0+a1)/2,b),a1-a0-4,b1-b0-4,F[f].r,(u,v)=>lev[f](v+b),f==='m'?4:6)}
  // the stream in its new bed; the lower reach keeps its stone banks and takes over south of the main street
  const s=W.streams.find(s=>/^안국동천/.test(s.n));let j=0,k=0;while(s.p[j*2+1]<-1112)j++;while(s.p[k*2+1]<-664)k++;const old=[];for(let i=0;i<=k;i++)old.push([s.p[i*2],s.p[i*2+1]]);
  const q=[];for(let i=0;i<=j;i++)q.push([s.p[i*2],s.p[i*2+1],Math.min(2,s.w[i])]);const P=[q.at(-1),...BED,[s.p[k*2],s.p[k*2+1],s.w[k]]],n0=q.length;
  for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],m=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/4));for(let t=1;t<=m;t++)q.push(a.map((v,c)=>lerp(v,b[c],t/m)))}
  for(let t=0;t<4;t++)for(let i=n0-6;i<q.length-1;i++)for(const c of[0,1])q[i][c]=q[i][c]*.5+(q[i-1][c]+q[i+1][c])*.25;
  const p=[],w=[],g=[],dd=[];let y=1e9;q.forEach(([a,b,v],i)=>{const u=F.m.of(a,b),e=Math.min(1,i/4,(q.length-1-i)/6)*(u[1]>-76&&u[1]<54?0:b>-762&&b<-722?0:1),h=i+1<q.length?q[i+1]:q[i],l=q[Math.max(0,i-1)],dx=h[0]-l[0],dz=h[1]-l[1],L=Math.hypot(dx,dz)||1,o=e*(.6*Math.sin(i*.83)+.35*Math.sin(i*1.9+1)),X=a-dz/L*o,Z=b+dx/L*o,t=terrainH(X,Z)-.05;y=Math.min(y-.006,t-lerp(.85,1.25,i/q.length));p.push(X,Z);w.push(v+.22*Math.sin(i*1.3)*e);g.push(t+.09);dd.push(Math.max(.4,t-y+.1)+.09)});
  {const n=g.length,h=s.g[k]-s.d-.02;for(let i=0;i<8;i++)dd[n-1-i]=lerp(dd[n-1-i],g[n-1-i]-h,(1-i/8)**2)}
  s.p=s.p.slice(k*2);s.w=s.w.slice(k);s.g=s.g.slice(k);W.streams.push({n:'재동천 齋洞川',nat:1,cor:null,d:.9,dd,p,w,g});RUN=[p,w];
  // lanes
  const R=W.roads,rd=(...L)=>{const f=L.flat();return R.find(r=>r.p.length>=4&&f.every((v,i)=>Math.abs(r.p[i]-v)<3))},was=[],set=(r,L)=>{if(!r)return;const o=[];for(let i=0;i<r.p.length;i+=2)o.push([r.p[i],r.p[i+1]]);was.push(o);r.p=L.flat()};
  set(rd([282,-759],[276,-769]),LANE[0].slice(3).reverse());set(rd([201,-976],[192,-1006]),LANE[0].slice(2,4).reverse());set(rd([192,-1006],[185,-1021]),LANE[0].slice(0,3).reverse());set(rd([201,-976],[190,-972]),LANE[1]);set(rd([81,-830],[84,-854]),LANE[2]);
  {const r=rd([328,-1037],[305,-1037]);if(r){r.p.splice(-2,2,196,-1002)}const a=rd([235,-875],[265,-874]);if(a)a.p.splice(0,2,238.2,-875);const b=rd([225,-903],[266,-902]);if(b)b.p.splice(0,2,229,-903);const c=rd([267,-912],[267,-874]);if(c)c.p.splice(0,2,267.6,-909)}
  // bridges: moved with the stream, and a new one before the mansion's gate
  const near=(x,z)=>{let i=0,d=1e9;for(let a=0;a<w.length;a++){const l=Math.hypot(p[a*2]-x,p[a*2+1]-z);if(l<d){d=l;i=a}}return i},cross=(A,B)=>{let b=null,d=1e9;for(let t=0;t<=1;t+=.01){const x=lerp(A[0],B[0],t),z=lerp(A[1],B[1],t),i=near(x,z),l=Math.hypot(p[i*2]-x,p[i*2+1]-z);if(l<d){d=l;b=[x,z,i]}}return b};
  const br=(o,A,B,Wd)=>{const[x,z]=cross(A,B),q=o||{n:''};Object.assign(q,{x,z,r:Math.atan2(-(B[1]-A[1]),B[0]-A[0]),W:Wd??q.W,L:o?Math.min(o.L,5):4.8,y:terrainH(x,z)+.02});if(!o)W.bridges.push(q);return q},fb=(x,z)=>W.bridges.find(b=>Math.hypot(b.x-x,b.z-z)<4);
  br(fb(177.1,-725.5),[185,-728],[262,-750]);br(fb(135,-1035.5),[92,-1043],[176,-1028]);br(fb(141.6,-966.8),[178,-981],[201.5,-985],2.7);br(null,F.m.to(48,22),F.m.to(58,22),3.6);
  // houses that would stand in the water or on the lanes
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10;if(x<60||x>300||z<-1130||z>-660)continue;const e=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9][h[3]]*.6;if(water(x,z,e+.6)||onLane(x,z,e-.6)){h[0]=9e5;h[1]=9e5}}
  const px=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep,dig=D.dig;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';for(const o of was)px(c,o,7);c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach((P,i)=>px(c,P,i?3.6:5.4));px(c,[F.m.to(49,22),F.m.to(58,22)],4);
    c.fillStyle='rgba(255,60,0,.7)';for(const f in YARD)for(const[a,b,d,e]of YARD[f]){c.beginPath();[[a+3,b+3],[d-3,b+3],[d-3,e-3],[a+3,e-3]].forEach((q,i)=>{const[x,z]=F[f].to(...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.lineCap='butt';c.lineJoin='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';px(c,old,12);c.strokeStyle='rgb(0,255,0)';c.globalCompositeOperation='lighter';for(let i=2;i<w.length;i++){const q=(j,t)=>[p[j*2]+(p[i*2]-p[i*2-2])*t,p[j*2+1]+(p[i*2+1]-p[i*2-1])*t];px(c,[q(i-1,-.12),q(i,.12)],w[i]/2+w[i-1]/2+2.1)}c.restore()};
  (D.digs||(D.digs=[])).push([60,-1600])}
// what stands where
export const hP=(k,i=0)=>{const p=plan().filter(p=>p.k===k)[i];return[p.x,p.z,p.r]};
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='m';const h=(a,b)=>terrainH(...at(f,a,b));
  const a=(k,x,z,d,y,o)=>{const[u,v]=at(f,x,z);P.push({k,x:u,z:v,r:F[f].r+Q[d],t:(f==='m'?'abcd':'efgh')['SENW'.indexOf(d)],y:y??h(x,z)+.02,o,pl:f})};
  const run=(x0,z0,x1,z1,n0='w')=>{const D_=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=D_;while(l>.3){const n=n0==='w'?l>7.5?10:l>2.6?5:2.5:5;q.push(n);l-=n}const over=(q.reduce((s,n)=>s+n,0)-D_)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(D_-n/2+.02,t+n/2);t+=n-over;a(n0==='w'?'w'+(n===2.5?2:n):n0,x0+(x1-x0)*m/D_,z0+(z1-z0)*m/D_,ew?'S':'E')}};
  // a row of 7.2 m ranges from a point, running along the first or the second axis, with its ends
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1)=>{const n=dx?(dx>0?['N','S']:['S','N']):(dz>0?['E','W']:['W','E']);if(e0)a('rf',x,z,n[0]);ks.forEach((k,i)=>a(k,x+dx*(3.6+i*7.2),z+dz*(3.6+i*7.2),d));if(e1)a('rf',x+dx*7.2*ks.length,z+dz*7.2*ks.length,n[1])};
  // ---- the princess's mansion. Outer ranges with the high gate
  a('hgt',45.6,22,'E');row(45.6,20.05,0,-1,'W',['rgs','rd','rks'],0);row(45.6,23.95,0,1,'W',['rks','rb'],0);a('w2',47.2,39.9,'E');row(47.6,43.4,-1,0,'N',['ra','rks','rb','rks']);
  run(47.2,-1.8,47.2,-68);run(47.2,-68,-42,-68);run(-42,-68,-42,45.4);run(-42,45.4,18.4,45.4);
  a('hit',41.6,25.4,'W');a('wel',16,31,'S');a('wod',10.3,38.6,'E');
  // men's side
  run(8.7,-6.6,8.7,22.7);a('hym',8.7,24,'E');run(8.7,25.3,8.7,45.4);run(-28,-6.6,-28,28.7);a('hym',-28,30,'E');run(-28,31.3,-28,45.4);a('srm',-6,5,'S');a('dol',-15,21.5,'S');a('cng',-7.3,14.7,'S');
  run(8.7,-6.6,3.3,-6.6);a('hym',2,-6.6,'S');run(.7,-6.6,-42,-6.6);for(const z of[1,9,17])a('vgt',-35,z,'S');
  // women's side
  a('w2',9.95,-6.6,'S');row(11.2,-6.6,1,0,'S',['ra','rks','rg']);a('w2',34.05,-6.6,'S');run(35.3,-6.6,39.7,-6.6);a('hym',41,-6.6,'S');run(42.3,-6.6,47.2,-6.6);
  a('anm',22,-27.2,'S');a('hwg',22,-38.6,'S');run(35.3,-6.6,35.3,-13.7);a('hym',35.3,-15,'E');run(35.3,-16.3,35.3,-43);run(8.7,-6.6,8.7,-17.7);a('hym',8.7,-19,'E');run(8.7,-20.3,8.7,-43);
  run(8.7,-43,10.7,-43);a('hym',12,-43,'S');run(13.3,-43,30.7,-43);a('hym',32,-43,'S');run(33.3,-43,47.2,-43);
  a('bbk',42.8,-25,'W');a('jng',41.3,-38.4,'S');a('wel',40.8,-11.6,'S');a('wod',46,-12,'E');
  // the separate house, the shrine, the white pine
  run(-12,-6.6,-12,-12.7);a('hym',-12,-14,'E');run(-12,-15.3,-12,-33);run(-12,-33,-42,-33);a('byd',-27,-22,'S');
  a('sdg',32,-58.5,'S');a('smg',32,-48,'S');run(23,-48,28.9,-48);run(35.1,-48,41,-48);run(23,-48,23,-65);run(41,-48,41,-65);run(23,-65,41,-65);a('bsp',-11,-56,'S');
  // ---- the minister's house
  f='y';a('rg',-13,25.4,'S');row(-9.4,25.4,1,0,'N',['rks','rd','rb'],0);row(-16.6,25.4,-1,0,'N',['rgs','ra'],0);run(12.4,27.3,41,27.3);run(-31.2,27.3,-40,27.3);run(41,27.3,41,-42);run(41,-42,-40,-42);run(-40,-42,-40,27.3);
  run(13,27.3,13,15.3);a('hym',13,14,'E');run(13,12.7,13,-8);run(13,-8,16.7,-8);a('hym',18,-8,'S');run(19.3,-8,41,-8);a('srs',25,-1,'S');
  run(-40,2.5,-5.3,2.5);a('hym',-4,2.5,'S');run(-2.7,2.5,13,2.5);a('w2',-4,-1.4,'S');a('anl',-16,-15,'S');a('jng',-32,-25,'S');a('wel',-33.5,-8,'S');a('wod',-38.6,-14.5,'E');for(const x of[-28,-18,-8,2])a('vgt',x,-36,'S');
  a('sdg',24,-29.6,'S');a('smg',24,-19.5,'S');run(14.5,-19.5,20.9,-19.5);run(27.1,-19.5,33.5,-19.5);run(14.5,-19.5,14.5,-36);run(33.5,-19.5,33.5,-36);run(14.5,-36,33.5,-36);
  // ---- the brick house
  f='p';a('brk',2,-6,'S');a('cng',3.6,3,'S');run(-24,-20,-24,4.7);a('hym',-24,6,'W');run(-24,7.3,-24,22);run(-24,22,24,22,'fnc');run(24,22,24,-20,'fnc');run(24,-20,-24,-20,'fnc');a('hcs',-14,-13,'S');a('jng',16,-12,'S');a('vgt',15,12,'S');a('vgt',5.8,15,'S');
  // ---- small houses of Gye-dong
  f='c';a('hsm',-19.5,7,'S');a('hsm',-1,7,'S');a('hct',18,9,'S');a('hct',-16,-13,'N');a('hct',6,-16,'S');a('hcs',20,-15,'S');for(const x of[0,12])a('fnc',x,-10,'S');for(const z of[-12.6,-17.6])a('fnc',14.6,z,'E');for(const z of[4,9,14])a('fnc',26.4,z,'E');a('vgt',-4.6,-16,'S');
  // ---- the royal observatory
  f='o';a('gsh',3,-9,'S',null,'관상감 대청');a('gcd',-14,6,'S',null,'관천대');a('gis',8,8.6,'S');a('smg',0,20,'S',null,'관상감');row(21,-3,0,1,'W',['rc']);run(-22,20,-3.1,20);run(3.1,20,24,20);run(24,20,24,-17);run(24,-17,-22,-17);run(-22,-17,-22,20);
  return P}
