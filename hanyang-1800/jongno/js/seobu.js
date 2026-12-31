// The western quarter in early summer 1800: Myeongnyegung with the two halls left of the palace of 1593; Nambyeolgung, the guesthouse of the Qing envoys; the arsenal Gungisi; what was left of the older guesthouse Taepyeonggwan;
// Seonhyecheong, the office of the rice tax; Sayeogwon, the interpreters' office; the new headquarters of the Training Command; the West School; the Right Police Bureau; Bongsangsi, which cooked for the royal rites.
// Known is the order of courts, gates and houses of Nambyeolgung (written down in 1819). Of the others the places are known and what they were for; their ground plans are guessed.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the south, where every front looks; the tax office opens to the north, the school to the east. m Myeongnyegung, n Nambyeolgung, g arsenal, t Taepyeonggwan, s tax office, i interpreters, h Training Command, w West School, u police, o Bongsangsi
export const F={m:fr(-700,428,-.18),n:fr(-251,547,0),g:fr(-478,428,0),t:fr(-788,808,0),s:fr(-484,1127,PI),i:fr(-802,-277,0),h:fr(-1008,-68,0),w:fr(-582,178,PI/2),u:fr(-330,-64,0),o:fr(-917,-177,0)};
export const at=(f,a,b)=>F[f].to(a,b);
const R4=(a,b,c=b)=>[[-a,-b],[a,-b],[a,c],[-a,c]];
export const PLOT={m:R4(48,50),n:R4(55,47),g:R4(44,46),t:R4(30,28),s:R4(62,30),i:R4(31,30),h:R4(37,38),w:R4(21,18),u:R4(26,25),o:R4(31,27)};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0,no='')=>{for(const f in F){if(f===no)continue;const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
export const box=(x,z)=>x>-1062&&x<-176&&z>-320&&z<1172&&(!!inPlot(x,z,12)||onLane(x,z,3));
// ways to the gates. The lane along the east side of Nambyeolgung goes round its wall
const LANE=[[[[-709,478],[-706,520],[-703,573]],5],[[[-206,484],[-191,498],[-189,520],[-189,594]],4.6],[[[-198,585],[-189,585]],6],[[[-306,585],[-313,590],[-314,610]],4.4],[[[-478,474],[-477,492]],6],[[[-788,836],[-797,846],[-814,848]],4.4],[[[-484,1097],[-484,1066]],7],[[[-802,-247],[-812,-238],[-837,-231]],4.4],[[[-1008,-30],[-1006,-20]],6],[[[-564,178],[-546,172],[-526,154]],3.8],[[[-330,-39],[-330,-26]],5],[[[-917,-150],[-919,-144]],5]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
export const taken=(x,z)=>!!inPlot(x,z,.4);
export const lift=(x,z)=>inPlot(x,z,9)?terrainH(x,z):null;
export function seobu(){const W=D.W,H0=D.houses.map(h=>inPlot(h[0]/10,h[1]/10,14)?terrainH(h[0]/10,h[1]/10):null);
  // lanes drawn from modern streets stop at the walls
  const R=W.roads,was=[];for(const r of[...R]){if(r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,1));
  // level ground
  const L={m:(a,b)=>41.5-b*.011-a*.004,n:()=>44.3,g:(a,b)=>40.15-b*.004,t:()=>44.1,s:(a,b)=>45.9-a*.01-b*.006,i:()=>41.2,h:a=>45.4-a*.014,w:(a,b)=>41.7-b*.022,u:()=>38.4,o:()=>43.45},M={n:4,t:3,u:4,w:4};
  for(const f in F){const[a,b]=PLOT[f][2];pad(F[f].x,F[f].z,a*2,b*2,F[f].r,L[f],M[f]||5)}
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  for(const[id,f,a,b,t]of[['myeongnye','m',0,4,'The purse of the queens is managed here. Two old halls stand inside, left from the palace in which King Seonjo lived after the war: the two-storeyed Seogeodang and Jeukjodang, where Injo took the throne in 1623. Later the place became Deoksugung.'],['nambyeol','n',0,-6,'Guesthouse of the envoys of the Qing court. Their chief lives below the hall Myeongseolru, its name board was written by one of them. In 1897 the altar of Heaven took its place.'],['gungi','g',0,0,'Arsenal of the state: bows, arrows, armour, cannon, gunpowder. In 2009 its ground came to light under the new City Hall, with guns, shot and arrowheads.'],['taepyeong','t',0,0,'Guesthouse of the Ming envoys, burnt in 1592 and never rebuilt whole. About 1800 a few buildings stand between old foundations.'],['seonhye','s',0,0,'The tax of the whole country comes in here as rice, cloth and coin, after the law of uniform tax.'],['sayeok','i',0,0,'School and office of the interpreters: Chinese, Mongolian, Japanese and Manchu.'],['hundo','h',0,0,'New headquarters of the Training Command, the standing army of musketeers, archers and swordsmen raised in 1593.'],['seohak','w',0,0,'The West School, one of the Four Schools of the capital.'],['upo','u',0,0,'Police of the western half of the city.'],['bongsang','o',0,0,'Prepares the food for the royal rites and proposes the names of dead kings and ministers.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);p.t=t}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,6.4));c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    for(const f in F){c.fillStyle=f==='t'?'rgba(255,60,0,.5)':'rgba(255,60,0,.7)';c.beginPath();PLOT[f].forEach((q,i)=>{const l=Math.hypot(...q),t=1-2.4/l,[x,z]=at(f,q[0]*t,q[1]*t);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    c.restore()}}
// the simple buildings and walls of the earlier version
export const oldSn=o=>/^(즉조당|석어당|남별궁|군기시|태평관|선혜청|사역원|훈련도감|서학|우포도청|봉상시)/.test(o.name||'')&&!!inPlot(o.x,o.z,60);
export const oldSw=(x,z)=>!!inPlot(x,z,3)||x>-316&&x<-230&&z>558&&z<640;
// models taken over from the older areas
const OF={};for(const[p,l]of[['L_','eg ig og ajs jsc hdc hma v10 v5 v2 lou lob lof loc gw dsc smh pdh pat lot cl3 jal oeh frg bar sta hwa'],['I_','mrh slp gto gta ogg nca awn flg arm tgt mag wel ra rb rc rh rf prv w10 w5 w2 wep can brl stk slg dry pow hit wod cmd']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Se_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='m';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,k='w',gaps=[])=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if((k==='v'?'ad':'cd').includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-o;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r)}}s=g+h}};
  // a row of ranges between two points; right: they open to the right of the way along it. Ends: gable (1), partition (0), nothing (2)
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw,o);else if(e0===0&&right===false)a('gw',x,z,bw,o);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1===1)a(two.test(ks[ks.length-1])?'lof':'rf',x+ux*t,z+uz*t,fw,o);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw,o);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  // the wall round a plot, with the front left out between two distances from the axis
  const ring=(w,d,x0,x1,g=[[],[],[]],n=d)=>{run(x1,d,w,d);run(x0,d,-w,d);run(w,d,w,-n,'w',g[0]);run(w,-n,-w,-n,'w',g[1]);run(-w,-n,-w,d,'w',g[2])};
  // ---- Myeongnyegung: in front the office of the purse with stores, behind the middle row the two old halls
  f='m';a('gto',0,46.8,'S',{f:['bm'],o:'명례궁'});row(2.1,46.8,1,0,'N',['ra','sta','rc','rh'],0);row(-2.1,46.8,-1,0,'N',['rb','ra','rb','rh'],0);ring(47.4,49.4,-29.2,29.2);
  a('gto',-6,20,'S');row(-3.9,20,1,0,'S',['rb','rh'],0);row(-8.1,20,-1,0,'S',['ra','rc'],0);run(9,22.6,47.4,22.6,'w',[[20,1.9]]);run(-23.4,22.6,-47.4,22.6);a('ogg',29,22.6,'S');
  a('smh',-30,34,'S',{o:'명례궁 회계방'});row(44,42,0,-1,'W',['lou','lob']);row(-44,44,0,-1,'E',['lou','rb']);a('wel',18,32,'S');
  a('jjd',-13,-17,'S',{o:'즉조당'});a('sgd',12.5,-1,'S',{o:'석어당'});row(-43.6,12,0,-1,'E',['lou','lob','lou','ra','rb']);row(43.6,-26,0,1,'W',['lob','lou','rc','ra','rb']);row(-26,-45.4,1,0,'S',['ra','rb','rc','rb','rh']);a('wel',29,-32,'S');a('prv',-40,-40,'E');a('smh',19,-29,'S');
  // ---- Nambyeolgung, four zones one behind the other. No gate to the south: the envoys come through the east gate
  f='n';run(54.4,46.4,54.4,-46.4,'w',[[8.4,4.4]]);run(54.4,-46.4,-54.4,-46.4);run(-54.4,-46.4,-54.4,46.4,'w',[[84.4,2.2],[56.4,1.9]].reverse());run(-54.4,46.4,54.4,46.4);a('gta',52.6,38,'E',{f:['bn'],o:'남별궁 동문'});a('gto',-53.4,38,'W',{o:'남별궁 서문'});a('ogg',-54.4,10,'E',{o:'남별궁 서장문'});
  row(-46,43.2,1,0,'N',['sta','sta','rb','rh','ra']);row(8,43.2,1,0,'N',['rc','ra','rb','sta']);
  run(54.4,28,5,28,'v');run(-5,28,-54.4,28,'v');a('ig',0,28,'S',{y:-1.2,o:'남별궁 외남중문'});a('smh',-28,20,'S',{o:'남별궁 역관방'});a('smh',28,20,'S');a('wel',42,21,'S');a('prv',-50,22,'E');
  run(54.4,13,32,13,'v');run(28.2,13,5,13,'v');run(-5,13,-36.1,13,'v');run(-39.9,13,-54.4,13,'v');a('ig',0,13,'S',{y:-1.2,o:'남별궁 내정문'});a('og',30.1,13,'S',{o:'남별궁 소문'});a('og',-38,13,'S',{o:'남별궁 어실중문'});
  a('nca',-41,-1.4,'S',{o:'남별궁 어실'});run(-28,13,-28,-12,'v',[[9,1.9]]);a('og',-28,4,'E');a('smh',-17,-1,'S',{o:'남별궁 사랑'});a('dsc',12.4,-1.4,'S',{o:'남별궁 남루'});row(50.6,-9,0,1,'W',['ra','rb']);
  run(54.4,-12,48.9,-12,'v');run(45.1,-12,5,-12,'v');run(-5,-12,-34.1,-12,'v');run(-37.9,-12,-54.4,-12,'v');a('ig',0,-12,'S',{y:-1.2,o:'남별궁 내남중문'});a('og',47,-12,'S');a('og',-36,-12,'S',{o:'남별궁 서연청 중문'});
  a('syc',-36,-30,'S',{o:'남별궁 서연청'});run(-18.6,-12,-18.6,-46.4,'v',[[12,1.9]]);a('og',-18.6,-24,'E');a('dsc',-8,-32,'S',{o:'남별궁 부사 처소'});a('msr',18.4,-31,'S',{o:'남별궁 명설루'});run(35,-12,35,-46.4,'v',[[9,1.9]]);a('og',35,-21,'E');a('gcj',45.4,-36,'S',{o:'남별궁 개춘정'});
  // ---- the arsenal: founders and smiths on the west side, bows and arrows on the east, powder and saltpetre in the north
  f='g';a('gta',0,43.2,'S',{f:['bg'],o:'군기시'});row(4.4,43.2,1,0,'N',['ra','rb','sta','rh'],0);row(-4.4,43.2,-1,0,'N',['rb','sta','rc','rh'],0);ring(43.4,45.4,-32,32);
  a('dsc',0,6,'S',{o:'군기시 대청'});row(-39.8,36,0,-1,'E',['fdy','fdy','frg','frg','frg']);a('gunyd',-24,20,'S');row(-39.8,-6,0,-1,'E',['wep','wep','can']);row(39.8,-34,0,1,'W',['can','can','hwa','hwa','arrm','arrm','bowm','bowm']);a('hit',-22,2,'S');a('smh',24,24,'S',{o:'군기시 감관방'});
  run(-32,-14.4,26,-14.4,'w',[[29,1.9]]);run(-32,-14.4,-32,-45.4);run(26,-14.4,26,-45.4);a('ogg',-3,-14.4,'S');row(-22,-24,1,0,'S',['stk']);row(-6,-24,1,0,'S',['brl']);row(9,-24,1,0,'S',['pow']);row(-22,-41,1,0,'S',['mag','mag']);row(4,-41,1,0,'S',['mag','mag']);a('dry',-9,-34,'S');a('slg',21,-29,'S');a('wel',-25,-19.4,'S');a('wel',14,19,'S');a('wod',30.4,-39,'S');a('prv',30.4,-24,'E');
  // ---- Taepyeonggwan
  f='t';a('gto',0,24.4,'S',{f:['bt'],o:'태평관'});row(2.1,24.4,1,0,'N',['ra','rh'],0);row(-2.1,24.4,-1,0,'N',['rb'],0);ring(29.4,27.4,-10,14.8);a('oeh',0,3.6,'S',{o:'태평관 대청'});a('rui',0,-17.4,'S');row(25.8,-6,0,1,'W',['rb','rc']);a('wel',-19,10,'S');
  // ---- the tax office: the frame is turned round, its front looks north
  f='s';a('gta',0,27.2,'S',{f:['bs'],o:'선혜청'});row(4.4,27.2,1,0,'N',['ra','sta','rb','rh'],0);row(-4.4,27.2,-1,0,'N',['rb','sta','rc','rh'],0);ring(61.4,29.4,-32,32);a('dsc',0,-2,'S',{o:'선혜청 대청'});
  row(-57.8,22,0,-1,'E',['lou','lob','loc','lob','lou','loc']);row(57.8,-21.2,0,1,'W',['loc','lou','lob','loc','lob','lou']);row(-46.8,-25.6,1,0,'S',['lob','lou','loc','lob','lou','lob','loc','lob','lou','lob','loc','lou','lob']);
  for(const s of[1,-1]){run(s*8.6,4,s*24,4,'w');run(s*24,4,s*24,-18.6,'w',[[10,1.9]]);a('ogg',s*24,-6,'W');row(s>0?28:-42.4,10,1,0,'S',['loc','lob'])}a('myd',-15.5,14.6,'S');a('myd',15,14.6,'S');a('wel',14,-15,'N');
  // ---- the interpreters
  f='i';a('gto',0,26.4,'S',{f:['bi'],o:'사역원'});row(2.1,26.4,1,0,'N',['ra','sta','rh'],0);row(-2.1,26.4,-1,0,'N',['rb','rc','rh'],0);ring(30.4,29.4,-22,22);a('cls',0,4,'S',{o:'사역원 강당'});row(-26.8,16,0,-1,'E',['slp','slp','rb','slp']);row(26.8,-12.8,0,1,'W',['slp','ra','slp','slp']);
  run(-30.4,-12.6,-5,-12.6,'v');run(5,-12.6,30.4,-12.6,'v');a('ig',0,-12.6,'S',{y:-1.2});a('nca',0,-24,'S',{o:'사역원 대청'});row(-22,-25.4,1,0,'S',['rb']);row(12.6,-25.4,1,0,'S',['ra','rh']);a('wel',-19,-16,'S');
  // ---- the Training Command
  f='h';a('gta',0,35.2,'S',{f:['bh'],o:'훈련도감 신영'});row(4.4,35.2,1,0,'N',['ra','sta','rh'],0);row(-4.4,35.2,-1,0,'N',['rb','sta','rh'],0);ring(36.4,37.4,-24.6,24.6);a('cmd',0,-14,'S',{o:'훈련도감 신영 대청'});row(-32.8,28,0,-1,'E',['bar','bar','bar','wep','wep','bar']);row(32.8,-15.2,0,1,'W',['wep','can','bar','bar','bar','bar']);row(-21.6,-33.4,1,0,'S',['wep','rb','rc','ra','wep','wep']);
  for(const s of[1,-1]){a('arm',s*15.6,-6,'S');a('flg',s*5.4,-2.6,'S')}for(const b of[8,14,20])a('tgt',24,b,'W');a('awn',-14,-2,'S');a('wel',24,-24,'S');a('hit',-18,25,'S');
  // ---- the West School
  f='w';a('gto',0,14.4,'S',{f:['bw'],o:'서학'});row(2.1,14.4,1,0,'N',['ra'],0);row(-2.1,14.4,-1,0,'N',['rb'],0);ring(20.4,17.4,-10,10);a('mrh',0,-8,'S',{o:'서학 명륜당'});row(-16.4,8,0,-1,'E',['slp','slp']);row(16.4,-6.4,0,1,'W',['slp','slp']);row(-19,-13.8,1,0,'S',['rh']);a('wel',14.6,-12.6,'W');
  // ---- the Right Police Bureau, the same in plan as the Left one
  f='u';a('gto',0,21.4,'S',{f:['bu'],o:'우포도청'});row(2.1,21.4,1,0,'N',['pat','ra'],0);row(-2.1,21.4,-1,0,'N',['rb','rh'],0);ring(25.4,24.4,-14.9,17.3);a('pdh',0,-5,'S',{o:'우포도청 대청'});row(-21.8,13,0,-1,'E',['lot','rb']);a('cl3',22,9,'W');row(21.8,-17,0,1,'W',['ra','rh']);row(-14.4,-20.6,1,0,'S',['rc','ra','rb']);a('jal',5.4,5.6,'S');a('jal',-6.4,6.4,'S');a('wel',-20,-10,'S');
  // ---- Bongsangsi: kitchens, stores, a hall where the utensils are kept
  f='o';a('gto',0,23.4,'S',{f:['bo'],o:'봉상시'});row(2.1,23.4,1,0,'N',['ra','sta','rb'],0);row(-2.1,23.4,-1,0,'N',['rb','rc','rh'],0);ring(30.4,26.4,-22,24.4);a('ajs',0,0,'S',{o:'봉상시 대청'});a('jsc',-22,2,'E',{o:'봉상시 전사청'});a('hdc',22,0,'W',{o:'봉상시 향대청'});row(-18,-22.6,1,0,'S',['lou','lob','lou','lob','lou']);a('wel',-11,-12,'S');a('wel',12,13,'S');
  return P}
