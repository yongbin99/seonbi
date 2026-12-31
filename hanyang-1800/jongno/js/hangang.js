// The harbours on the Han River in early summer 1800: Mapo for salt, fish and rice; Yongsan and Seogang for the grain ships of the state, with the river store of the Gunjagam and the store Gwangheungchang; Seobinggo with the ice; Dumopo with firewood and timber.
// Recorded: what each place sold, the two granaries and what they were for, the eight ice stores, the ships. Guessed: the exact places on the banks, the plans of granaries, shops and yards, the villages, how many boats lay there.
import {D,pad,terrainH,clamp,rng} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,WL=1.9;
// frames: second axis toward the water, zero at the water's edge (granaries and ice stores: middle of the court, axis toward the gate). m Mapo, y Yongsan, k its granary, s Seogang, g Gwangheungchang, b Seobinggo, i the ice stores, d Dumopo
export const F={m:fr(-3745,3506,-1.05),y:fr(-2860,4364,-.87),s:fr(-4595,3062,-.46),g:fr(-4400,2640,-.433),b:fr(1116,5620,.585),d:fr(3158,3348,.63)};
F.k=fr(...F.y.to(0,-150),-.87);F.i=fr(...F.b.to(0,-135),.585);
export const at=(f,a,b)=>F[f].to(a,b);
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const PLOT={m:R4(-108,-96,112,4),y:R4(-84,-63,84,4),k:R4(-44,-31,44,33),s:R4(-76,-63,76,4),g:R4(-44,-31,44,33),b:R4(-56,-63,56,4),i:R4(-46,-26,72,30),d:R4(-80,-63,84,4)};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in F){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
const L_=(f,...P)=>P.map(q=>at(f,...q));
export const LANE=[[L_('m',[-150,-55],[-100,-57.5],[0,-58],[104,-58],[150,-56]),5.4],[L_('m',[235,-317],[150,-215],[95,-130],[44,-90],[24,-70],[14,-56],[9,-34],[6,-5]),5],
  [L_('y',[-120,-42],[-60,-43.5],[60,-43.5],[120,-42]),5],[L_('y',[0,-5],[0,-46],[-10,-64],[-26,-82],[-20,-98],[0,-112],[0,-118]),4.4],[L_('y',[-20,-98],[-54,-104],[-60,-140],[-58,-200],[-40,-250]),3.4],
  [L_('s',[-110,-42],[-50,-43.5],[50,-43.5],[110,-42]),5],[L_('s',[0,-5],[0,-46],[12,-64],[26,-82],[18,-104],[0,-150],[-6,-300],[-11,-424]),4.4],[L_('g',[-11,40],[0,35],[0,30]),4.4],[L_('g',[0,35],[-30,38],[-52,30],[-54,-20],[-40,-70]),3.4],
  [L_('b',[-90,-42],[-40,-43.5],[40,-43.5],[90,-42]),4.6],[L_('b',[0,-5],[0,-46],[-14,-64],[-30,-82],[-22,-98],[0,-107.6]),4.4],[L_('b',[-44,-108],[50,-108]),5],[L_('b',[50,-108],[51,-124],[48,-138],[-40,-138.4]),4.4],
  [L_('d',[-120,-42],[-60,-43.5],[60,-43.5],[120,-42]),5],[L_('d',[0,-5],[0,-46],[-14,-64],[-30,-82],[-20,-106],[6,-140],[4,-190],[20,-250]),4]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const AR=[['m',20,-150,330],['y',0,-110,260],['s',0,-230,420],['b',0,-90,240],['d',0,-110,270]].map(([f,a,b,r])=>[...at(f,a,b),r]);
export const box=(x,z)=>AR.some(([a,b,r])=>Math.abs(x-a)<r&&Math.abs(z-b)<r)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const taken=(x,z)=>!!inPlot(x,z,.4)||onLane(x,z,2);
export const lift=(x,z)=>inPlot(x,z,9)?terrainH(x,z):null;
export const LV={m:6.0,y:5.2,s:5.2,b:5.2,d:5.2,k:14.0,g:16.6,i:17.6,j:19.9};
// thatched houses of the villages: frame, a from-to, b from-to, number (guessed)
const VILL=[['m',-160,10,-220,-104,34],['m',60,150,-190,-104,12],['y',-170,-62,-230,-96,20],['y',50,160,-230,-92,24],['s',-140,-18,-260,-96,26],['s',18,140,-260,-96,26],['g',-140,-62,-60,60,9],['b',-150,-60,-190,-66,18],['b',80,170,-180,-70,12],['d',-130,-10,-230,-92,22],['d',14,130,-230,-92,22]];
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export function hangang(){const W=D.W,H0=D.houses.map(h=>h[1]>21e3&&inPlot(h[0]/10,h[1]/10,14)?terrainH(h[0]/10,h[1]/10):null);
  for(const[P,w]of LANE)W.roads.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,1));
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('m',0,-74,222,30,LV.m,9);for(const f of'ysbd')p(f,0,-52.5,f==='b'?116:f==='s'?156:172,17,LV[f],7);p('k',0,1,88,66,LV.k,9);p('g',0,1,88,66,LV.g,9);p('i',10,16,108,24,LV.i,8);p('i',2,-13,100,24,LV.j,6);
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  // the villages
  const R=rng(1800),old=D.houses.filter(h=>h[1]>21e3&&h[0]<8e5).map(h=>[h[0]/10,h[1]/10,HR[h[3]]]);let n=0;
  for(const[f,a0,a1,b0,b1,k]of VILL){let c=0;for(let t=0;t<k*30&&c<k;t++){const a=a0+R()*(a1-a0),b=b0+R()*(b1-b0),u=R(),ty=u<.42?0:u<.74?1:u<.92?11:2,[x,z]=at(f,a,b),r=HR[ty],yaw=F[f].r+(R()-.5)*.7,s=Math.sin(yaw),q=Math.cos(yaw),h=terrainH(x,z);
      if(h<6.2||inPlot(x,z,r*.7+1)||onLane(x,z,r*.62)||old.some(o=>Math.hypot(o[0]-x,o[1]-z)<(o[2]+r)*.66+1.5))continue;const e=[[5,0],[-5,0],[0,5],[0,-5]].map(([i,j])=>terrainH(x+i*q+j*s,z-i*s+j*q));if(Math.max(...e)-Math.min(...e)>1.5)continue;
      old.push([x,z,r]);D.houses.push([Math.round(x*10),Math.round(z*10),Math.round(yaw*1000),ty,Math.round(h*100)]);c++;n++}}
  D.vill=n;
  for(const[id,ko,hj,en,f,a,b,t]of[['mapo','마포','麻浦','Mapo harbour','m',0,-48,'The river harbour nearest to the Great South Gate. Boats from the west coast bring salt, salted shrimp and fish; brokers store the loads and sell them on. Shops here held licences for salt, rice, timber and straw.'],
    ['yongsan','용산강','龍山江','Yongsan harbour','y',0,-40,'One of the ends of the voyage for the grain ships of the state. Shops held licences for salt, firewood and the lime-ash of the potters’ village.'],['gangchang','군자감 강창','軍資監 江倉','River store of the Gunjagam','k',0,0,'The great grain store of the state on the river, some 300,000 seok from six provinces. It stood at Yongsan; the exact spot and the plan are not known to us.'],
    ['seogang','서강','西江','Seogang harbour','s',0,-40,'Rice came ashore here for the salaries of the officials. Its shops sold rice and firewood.'],['gwangheung','광흥창','廣興倉','Gwangheungchang','g',0,0,'The store that paid the officials in grain. It stood in what is now Changjeon-dong; the plan here is a guess.'],
    ['seobinggo','서빙고','西氷庫','Seobinggo, the western ice store','i',10,14,'Eight stores of wood and reeds at the foot of Dunjisan. The ice was cut on the river in the twelfth month; from the third month it went out to the palace, to ministers and to the sick.'],['dumopo','두모포','豆毛浦','Dumopo harbour','d',0,-40,'Where the Jungnangcheon meets the Han. Firewood and timber from the upper river came ashore here.']]){if(W.places.some(p=>p.id===id))continue;const[x,z]=at(f,a,b);W.places.push({id,ko,hj,en,x,z,cat:'market',c:id==='gwangheung'||id==='seobinggo'?'S':'I',t})}
  // colour of the ground: roads and trodden earth on the old map and on the finer one of the river banks
  const lay=(c,P)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill()},paint=(c,g)=>{c.save();c.lineJoin=c.lineCap='round';
    for(const f in F){c.fillStyle=`rgba(255,60,0,${'kg'.includes(f)?.62:f==='i'?.5:.4})`;const q=PLOT[f];lay(c,(f==='k'||f==='g'||f==='i'?q:[[q[0][0],q[0][1]],[q[1][0],q[1][1]],[q[1][0],-30],[q[0][0],-30]]).map(q=>at(f,...q)))}
    c.strokeStyle='rgba(255,60,0,.85)';for(const[P,w]of LANE){c.lineWidth=w;c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.stroke()}
    if(g){c.fillStyle='rgba(60,255,0,.5)';for(let i=D.houses.length-n;i<D.houses.length;i++){const h=D.houses[i];c.beginPath();c.arc(h[5]===undefined?h[0]/10:h[0],h[5]===undefined?h[1]/10:h[1],HR[h[3]]*.75,0,7);c.fill()}}
    c.restore()},sweep=D.sweep,shore=D.shore;
  D.sweep=c=>{sweep?.(c);c.save();c.scale(.5,.5);c.translate(-W.x0,-W.z0);paint(c,1);c.restore()};
  D.shore=(c,k)=>{shore?.(c,k);paint(c,1)}}
// models taken over from the older areas
const OF={};for(const[p,l]of[['N_','hsa hsb hsc hse hst psn hha hhb hhc ldd drk gsp stk mwl mws sgt oxa oxb pny dga jig crt'],['L_','lou lob loc lof smh hma og'],['I_','gto wel w10 w5 w2 can'],['Se_','myd'],['Na_','heo']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Ga_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='m';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // goods lie on the slope of the sand: turned about their own x and z
  const LIE=new Set('jry ldd fwd tim net gsp stk drk crt jig shl icl'.split(' ')),lie=(k,x,z,r)=>{if(!LIE.has(k))return;const c=Math.cos(r),s=Math.sin(r),h=terrainH,X=(h(x+c*1.4,z-s*1.4)-h(x-c*1.4,z+s*1.4))/2.8,Z=(h(x+s*1.4,z+c*1.4)-h(x-s*1.4,z-c*1.4))/2.8;return[-Math.atan(Z),Math.atan(X)]};
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({tl:o.Y===undefined?lie(k,u,v,r):undefined,k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})},w=(k,x,z,d='N')=>a(k,x,z,d,{Y:WL-.02}); // w: on the water
  const run=(x0,z0,x1,z1,k='w',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6&&k==='w'?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k==='m'?(n===2.5?'mws':'mwl'):k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const row=(x,z,ux,uz,d,ks,o={})=>{const fw=Math.atan2(-uz,ux);a('lof',x,z,fw+PI,o);let t=0;for(const k of ks){a(k,x+ux*(t+3.6),z+uz*(t+3.6),d,o);t+=7.2}a('lof',x+ux*t,z+uz*t,fw,o)};
  // ---- Mapo
  {const S=-68.6,q=(k,x,d='S',o)=>a(k,x,S,d,{Y:LV.m,o});q('slt',-96,'S','마포 염전');q('slt',-83);q('hsb',-69.6);q('hsa',-57.6,'S','마포 어물전');q('hha',-45.6);q('hsc',-33.4,'S','마포 미전');q('hst',-20.6,'S','마포 주막');q('hhc',-7.6);q('hse',51,'S');q('hsc',63);q('hha',75);q('slt',88);q('hsb',101);
    const M={Y:LV.m};a('psn',-23.6,-63.2,'S',M);a('psn',-17.4,-63,'S',M);
    // two brokers' yards behind the shops
    for(const[x,h]of[[-62,'hhc'],[-22,'hha']]){run(x-14,-94,x+14,-94,'m',[],M);run(x-14,-94,x-14,-75,'m',[],M);run(x+14,-94,x+14,-75,'m',[[4,1.3]],M);run(x-14,-75,x+14,-75,'m',[[14,1.3]],M);a('sgt',x,-75,'S',M);a(h,x-7,-89.6,'S',M);a('jry',x+6,-87.4,'S',M);a('jry',x-6.4,-81,'S',M);a('ldd',x+10,-79.4,'S',M);a('ldd',x-1,-88.6,.5,M);a('gsp',x+1.4,-83.6,-.6,M);a('jig',x-1.6,-84.4,.8,M)}
    for(let i=0;i<8;i++)a('drk',-101+(i%4)*7,-47.4+(i>>2)*5.2,'S');a('net',-70,-46,'S');a('net',-62,-39,'S');a('jry',-52,-48.6,'S');a('jry',-41,-48.4,'S');a('gsp',-31,-53,'S');a('gsp',-26.6,-52.8,'S');a('ldd',-12,-52.4,'S');a('ldd',-5.6,-52.6,'S');a('ldd',20.6,-50,'S');a('gsp',28,-53,'S');a('fwd',40,-48.6,'S');a('fwd',53,-48.4,'S');a('tim',70,-48,'S');a('tim',86,-48,'S');a('stk',100,-48,'S');
    a('oxa',17.4,-46,'S');a('oxb',-15.6,-46.6,'N');a('crt',31.6,-63,'N');a('jig',2.6,-49,'S');a('jig',-34,-50,'S');a('dga',-28.4,-63.4,'S');a('pny',13.6,-64.6,'S',M);
    w('fsh',-101,2.4,'N');w('fsh',-95.4,3.2,2.9);w('rja',-80,10);w('gpk',-76.9,3);w('rsa',-69,10.4,3.06);w('rja',-56,10);w('gpk',-52.9,3);w('rsa',-42,10.2);w('gpk',-38.9,3);w('rja',-28,10.4,3.2);w('sma',-15,3.4,3.0);w('fer',4,6.4,'N');w('fer',12.6,7,3.0);w('rwo',34,10);w('gpk',37.1,3);w('rwo',47,10.3,3.06);w('rsa',62,10);w('sma',76,3.4);w('fsh',86,2.6);w('fsh',91,3,3.3);
    w('rup',-70,64,1.2);w('rup',28,92,-1.35);w('rup',130,150,1.45);w('sma',70,46,1.7);w('fsh',-30,52,.6)
    for(const[k,x,z,d]of[['ldd',1,-31,.3],['gsp',-3,-36.4,-.4],['jig',4.6,-33.6,1.1],['jry',-10,-39.6,'S'],['ldd',-19,-24.6,-.2],['fwd',-24,-33,.4],['jig',-13.6,-23.4,-.6],['ldd',-27,-22,.2],['gsp',9,-3.6,.5],['jig',6.4,-2.6,-.9],['ldd',.6,-2.6,.2],['gsp',-90,-62.2,.4],['jig',-86.4,-62.8,-.4],['ldd',-97.6,-61,'S'],['ldd',-88,-24,'S'],['ldd',-72,-20,'S'],['ldd',-64.6,-26,'S'],['jry',-50,-28,'S'],['jry',-31,-26,'S'],['ldd',-37.4,-17,'S'],['ldd',-46.6,-17,'S'],['jig',-59.6,-18,.8],['jig',-26,-16,-.5],['net',-108,-26,'S'],['net',-100,-31,'S'],['stk',-14,-30,'S'],['gsp',-9.6,-20,'S'],['gsp',-4.6,-23,'S'],['ldd',18,-26,'S'],['fwd',30,-26,'S'],['fwd',44,-25,'S'],['tim',60,-27,'S'],['ldd',72,-20,'S'],['drk',80,-28,'S'],['drk',87,-28,'S'],['drk',80,-22,'S'],['net',94,-24,'S'],['oxa',53,-20,'N'],['crt',24.6,-34,'S'],['pny',-20,-38,'S'],['jry',-88,-34,'S']])a(k,x,z,d)}
  // the two granaries: store rooms on three sides, the house of the clerks, the place where the rice is measured
  const gran=(g,Y,o)=>{f=g;const M={Y};a('gto',0,29.6,'S',{...M,o});for(const s of[1,-1])run(s>0?2.8:-42,30,s>0?42:-2.8,30,'w',[],M);run(-42,-29,42,-29,'w',[],M);run(-42,30,-42,-29,'w',[],M);run(42,30,42,-29,'w',[],M);
    row(-25.2,-23,1,0,'S',['lou','lob','lou','loc','lob','lou','lob'],M);row(36.4,-15,0,1,'W',['lob','lou','loc','lob','lou'],M);row(-36.4,-15,0,1,'E',['lou','lob','lob','lou'],M);a('smh',-20,21,'S',{...M,o:o+' 관사'});a('wel',-32,22.6,'S',M);a('myd',6,2,'S',M);a('hma',5.6,33.6,'S',M);
    for(const[x,z,r]of[[-14,-15.4,'S'],[13,-15.6,'S'],[-8,-15.2,'S'],[26.4,2,'S'],[-26,6,'S']])a('ldd',x,z,r,M);a('oxa',14.4,18.6,-.7,M);a('oxa',17.8,17,-.5,M);a('crt',22,23.4,'W',M);a('jig',10.4,12,.6,M);a('jig',-9.4,-3,2.6,M)};
  // ---- Yongsan
  f='y';{const M={Y:LV.y},S=-53.6,q=(k,x,o)=>a(k,x,S,'S',{...M,o});q('slt',-74,'용산 염전');q('hsc',-61);q('hha',-49);q('hst',-36,'용산 주막');q('hhb',-24.6);q('shl',15.4,'옹리합회전');q('hse',27.4);q('hhc',39.4);q('slt',52.4);q('fwd',68,'용산 시목전');a('psn',-39,-48.4,'S',M);a('jry',-13.6,-54,'S',M);
    for(const[k,x,z,d]of[['ldd',-22,-34,'S'],['ldd',-15.4,-33.6,'S'],['ldd',10,-34,'S'],['ldd',17,-34,'S'],['oxa',38,-39,'N'],['oxb',-34,-38,'N'],['jig',1,-19.6,.8],['gsp',-2.4,-17.6,-.4],['ldd',-10.6,-14,.2],['crt',-9.6,-37,'N'],['fwd',44,-35,'S'],['fwd',58,-35,'S'],['stk',72,-35,'S'],['net',-52,-32,'S'],['net',-60,-28,'S'],['ldd',-38,-20,'S'],['ldd',-30,-24,'S'],['ldd',-23,-20,'S'],['ldd',4,-16,'S'],['ldd',22,-22,'S'],['ldd',29,-18,'S'],['jry',36,-26,'S'],['drk',-70,-34,'S'],['drk',-77,-34,'S'],['jig',-6.6,-20,.7],['crt',50,-24,'S'],['fwd',64,-22,'S'],['jig',24,-36,.5],['dga',-30.4,-48.4,'S']])a(k,x,z,d);
    w('jos',-14,17.4);w('rmp',-16.9,2.6,'N');w('jos',14,17.6);w('rmp',11.1,2.6,'N');w('rsa',-34,10);w('gpk',-30.9,3);w('rsa',-46,10.2,3.06);w('rja',32,10);w('gpk',35.1,3);w('rwo',47,10.2);w('rwo',59,10,3.08);w('sma',-60,3.4);w('fsh',-68,2.6);w('fsh',70,2.8,3.0);w('jos',-20,64,1.75);w('rup',60,86,-1.4);w('rup',-80,120,1.3)}
  gran('k',LV.k,'군자감 강창');
  // ---- Seogang
  f='s';{const M={Y:LV.s},S=-53.6,q=(k,x,o)=>a(k,x,S,'S',{...M,o});q('hsc',-64,'서강 미전');q('hsc',-52);q('hha',-40);q('fwd',-27,'서강 시목전');q('hhc',-14.6);q('hst',18,'서강 주막');q('hsa',30.4);q('hhb',41.4);q('hse',52.4);q('hha',64.6);a('psn',15,-48.2,'S',M);
    for(const[k,x,z,d]of[['ldd',-20,-34,'S'],['ldd',-13,-34.4,'S'],['ldd',7.4,-34,'S'],['oxa',34,-39,'N'],['oxa',-30,-38,'N'],['ldd',5.6,-21,.3],['jig',2.4,-19.4,.8],['gsp',8.4,-19,-.4],['stk',-4,-16,.3],['crt',12.6,-37,'N'],['drk',30,-34,'S'],['drk',37,-34,'S'],['drk',30,-29,'S'],['net',46,-32,'S'],['fwd',-38,-35,'S'],['ldd',-24,-20,'S'],['ldd',-8,-22,'S'],['ldd',3,-17,'S'],['ldd',16,-20,'S'],['ldd',24,-24,'S'],['fwd',-46,-22,'S'],['fwd',-60,-34,'S'],['net',62,-24,'S'],['jig',28,-18,.6],['stk',-14,-26,'S'],['jig',-24.6,-36,.3],['jry',56,-35,'S']])a(k,x,z,d);
    w('jos',-15,17.4);w('rmp',-17.9,2.6,'N');w('rsa',8,10);w('gpk',11.1,3);w('rsa',20,10.3,3.2);w('rwo',-36,10);w('gpk',-32.9,3);w('sma',34,3.4);w('fsh',44,2.6);w('fsh',50,3,3.0);w('jos',30,58,1.5);w('rup',-50,80,1.3);w('rup',90,110,-1.5)}
  gran('g',LV.g,'광흥창');
  // ---- Seobinggo: the bank, and above it the eight stores in two rows
  f='b';{const M={Y:LV.b},S=-53.6,q=(k,x,o)=>a(k,x,S,'S',{...M,o});q('hhb',-38);q('hst',-25.6,'서빙고 주막');q('hha',18);q('hhc',30.4);q('stk',42);a('psn',-28.6,-48.2,'S',M);for(const[k,x,z,d]of[['net',14,-33,'S'],['net',22,-29,'S'],['drk',32,-34,'S'],['ldd',-10,-34,'S'],['net',40,-26,'S'],['ldd',4,-20,'S'],['fwd',12,-22,'S'],['jry',-32,-34,'S'],['drk',-42,-30,'S'],['oxa',-6,-28,'N'],['jig',6,-36,.4],['stk',-20,-34,'S']])a(k,x,z,d);
    w('sma',-14,3.4);w('sma',-24,3.6,3.0);w('rwo',10,10);w('gpk',13.1,3);w('fsh',22,2.6);w('fsh',28,2.8,3.3);w('fer',-2,6.6,3.1);w('rup',-40,86,1.4);w('rup',70,120,-1.4)}
  f='i';for(let i=0;i<4;i++){const x=-32+i*20;a('ich',x,16.4,'S',{Y:LV.i,o:i?undefined:'서빙고 빙고'});a('ich',x,-15.4,'S',{Y:LV.j})}{const M={Y:LV.i},N={Y:LV.j};a('icl',-29,24.4,'S',M);a('icl',11.4,24.4,'S',M);a('icl',-9,-7.6,'S',N);a('crt',-24.6,25.4,'W',M);a('icl',-1.6,24.6,.12,M);a('jig',1.2,23.2,.7,M);a('oxa',33,26,'E',M);a('oxb',15.8,25.6,.7,M);a('crt',-3.4,-6,'E',N);a('jig',-26,23.2,.4,M);a('jig',14.4,23.4,-.4,M);a('smh',61,14,'W',{...M,o:'서빙고 관사'});a('wel',62,24.8,'S',M);a('stk',55,-8,'S');a('stk',60,-9,'S')}
  // ---- Dumopo
  f='d';{const M={Y:LV.d},S=-53.6,q=(k,x,o)=>a(k,x,S,'S',{...M,o});q('fwd',-70,'두모포 시목전');q('fwd',-58);q('tim',-42);q('hst',-26,'두모포 주막');q('hha',16.4);q('tim',31);q('fwd',47);q('hhc',59.4);q('hhb',70.6);a('psn',-29,-48.2,'S',M);
    for(const[k,x,z,d]of[['fwd',-62,-34,'S'],['fwd',-48,-34.4,'S'],['tim',-28,-34,'S'],['tim',20,-34,'S'],['fwd',40,-34,'S'],['stk',56,-34,'S'],['ldd',9,-35,'S'],['oxa',-36,-39,'N'],['crt',-10.4,-37,'N'],['tim',29,-7.4,.3],['ldd',24.6,-3.6,.5],['jig',26.6,-15.6,.9],['stk',21.4,-14.6,-.5],['fwd',10,-14,.2],['fwd',-70,-22,'S'],['fwd',-56,-20,'S'],['fwd',-40,-21,'S'],['tim',-20,-22,'S'],['tim',24,-20,'S'],['tim',44,-20,'S'],['fwd',62,-24,'S'],['stk',72,-32,'S'],['net',78,-24,'S'],['ldd',12,-25,'S'],['jig',34,-37,.5],['jig',-41,-37,-.4],['oxb',5.4,-28,'S']])a(k,x,z,d);
    w('rwo',-66,10);w('gpk',-62.9,3);w('rwo',-54,10.2,3.06);w('rwo',-42,10);w('gpk',-38.9,3);w('rja',-27,10.2);w('fer',4,6.4);w('sma',-9,3.4,3.0);w('raf',36,8,'E');w('raf',34,14,1.62);w('raf',70,9,1.5);w('rwo',54,32,1.7);w('raf',-30,56,-1.45);w('rup',10,90,1.4);w('fsh',16,2.8);w('fsh',90,24,1)}
  return P}
