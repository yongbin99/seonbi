// The government offices inside Changdeokgung, the residences of the dowagers and of the king's consorts, and what was left of the old Crown Prince's court, in early summer 1800.
// Known: that these offices stood here, their names and their order (the great palace painting of 1824-30 has the names written on; the histories of the palace; Yu Deuk-gong's poems on the office of the royal library); the plan of Gyeongbokjeon and Seonwonjeon.
// Guessed: the exact line of every wall, the stores and side ranges, and what fills the yards. All distances are metres east (u) and south (v) of the throne hall.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,A=.1047;
export const F={g:fr(713.76,-1048.86,A)};F.s=fr(...F.g.to(236,176),A-.0472); // s: the platform of Simindang, in the axis of Changgyeonggung
export const at=(f,a,b)=>F[f||'g'].to(a,b),of=(x,z)=>F.g.of(x,z);
// yards: u0, v0, u1, v1, height in the middle, slope to the east, slope to the south
const Y={i:[-151,-9,-125.5,61,41.45,.012,-.014],o:[-104.5,50,-82,86,41.45,.022,-.016],m:[-112,8,-73,49,42.3,.022,-.014],y:[-66,20,-34.4,46,44,.02,-.008],s:[-100,-50,-58,-7,43.85,.016,-.008],j:[-53,-26,-34.4,2,44.65,.014,-.006],g:[-104,-160,-38,-84,45.1,.010,-.010],z:[-18,-150,52,-93,46.55,.006,-.005],t:[-32,-84,-2,-56,45.8,.012,-.006],d:[-32,-54,-2,-24,45.5,.012,-.008],b:[4,-60,41.5,-24,46.1,.008,-.008],k:[4,-88,41.5,-63,46.4,.008,-.005],n:[46,-88,79,-44,46.6,0,-.004],x:[34.6,24,46,62,45.3,.012,-.014],h:[48,24,84,60,45.7,.006,-.014],c:[90,22,114,46,45.95,0,-.014],e:[117,22,131,45.4,45.82,-.006,-.016],q:[52,64,84,86,45.2,.006,-.014],r:[90,50,128,86,45.4,-.004,-.014],u:[-58,116,-14,172,42,.016,-.022],l:[-10,116,28,148,43.35,.012,-.018],w:[-144,118,-130,161,39.5,.016,-.012],v:[-104,136,-95.5,154,40.3,0,-.01],p:[134,47,166,66,45.05,-.012,-.012],f:[106,104,201,201,0,0,0],S:[226,166,246,187,40.9,0,0],P:[191,164,219,192,41.55,0,0],C:[250,158,284,194,39.4,-.022,0]};
export const YARD=Object.keys(Y);
const inside=(u,v,e,no)=>{for(const f of YARD){if(f===no)continue;const q=Y[f];if(u>q[0]-e&&u<q[2]+e&&v>q[1]-e&&v<q[3]+e)return f}return null};
export const inPlot=(x,z,e=0,no='')=>x<480||x>1080||z<-1290||z>-780?null:inside(...of(x,z),e,no);
// the ways between them: points, width
export const LANE=[[[[-117,154],[-118,126],[-117,112]],7],[[[-119,122],[-136,112],[-152,108]],4.6],[[[-124,112],[-134,92],[-138,76],[-138.2,61]],4],[[[-97,102],[-84,100],[-77.5,90],[-77,70],[-77,55],[-70.2,52],[-69.5,44],[-69.5,20],[-69.5,0],[-79,-3.4]],4.4],[[[-69.5,2],[-58,7],[-44,6.4]],4],[[[-69.5,10],[-66,12],[-37,12]],4],[[[-62,2],[-55.5,-4],[-55.4,-30],[-56,-54],[-66,-68],[-71,-82]],3.8],[[[-66,-68],[-50,-78],[-35,-80.6],[-35,-87.6],[-10,-88.6],[17,-89.6],[44,-90.4],[60,-91.4],[80,-91]],3.6],[[[1,-88],[1,-54],[1,-22]],3.6],[[[-33,-21],[1,-21.4],[42,-21]],3],[[[43.6,-90],[43.8,-60],[43.4,-36]],2.6],
 [[[56.5,13.6],[56.5,19],[40,20.5]],4.4],[[[50,19.4],[87,19.6],[115.5,19.2],[115.5,48]],3.4],[[[87,20],[87,48],[87,88]],4],[[[88,48.2],[116,48.2],[132,48.2]],2.6],[[[46,91.6],[66,92],[88,92],[130,95],[170,97],[204,98]],5.4],[[[132,50],[131,70],[131,94]],3.4],[[[150,67],[150,82],[151,96]],3],[[[151,97],[153,120],[150,140],[140,164],[136,190]],2.6],[[[150,140],[166,148],[178,162],[186,178]],2.2],[[[-34.6,191],[-36,181],[-36,172]],4.4],[[[-38,182],[-62,176],[-70,152],[-76,126],[-82,108]],4],[[[-30,180],[-12,164],[9,155],[9,149.4]],3.6],[[[-66,112],[-40,112.6],[10,112.6],[34,113],[40,111]],2.4]].map(([P,w])=>[P.map(q=>at('g',...q)),w]);
const seg=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>seg(P,x,z)<w/2+e);
// the whole ground these offices lie on; further east Changgyeonggung begins
export const box=(x,z)=>{const[u,v]=of(x,z);return u>-158&&u<290&&v>-165&&v<226};
const OLD=/^(전각\(추정\)|협문|금호문|단봉문|이문원|검서청|예문관|선원전|양지당)$/,east=(u,v)=>u>204&&!(inside(u,v,7)&&'SPC'.includes(inside(u,v,7)));
export const oldNg=o=>{if(!OLD.test(o.name||''))return false;const[u,v]=of(o.x,o.z);return box(o.x,o.z)&&!east(u,v)};
export const taken=(x,z)=>!!inPlot(x,z,.4);
export const lift=(x,z)=>inPlot(x,z,8)?terrainH(x,z):null;
export function naegak(){const W=D.W;
  for(const f of YARD){if(f==='f')continue;const[a,b,c,d,y,su,sv]=Y[f],M=(a+c)/2,N=(b+d)/2,q=at('g',M,N);pad(...q,c-a,d-b,A,(s,t)=>y+s*su+t*sv,{i:2,o:1.8,m:1.8,w:2.2,v:1.4,P:5,S:4,C:6}[f]||2.6)}
  pad(...at('g',-76,97.9),8,13,A,s=>42.2+s*.137,2.5); // up to the steps of Jinseonmun, which hung .7 m above the ground of the first court
  // the walls drawn round every invented yard go
  let n=0;W.dams=W.dams.filter(d=>{if(d.h>2.6)return true;for(let i=0;i<d.p.length;i+=2)if('SPC'.includes(inside(...of(d.p[i],d.p[i+1]),5)||'-')){n++;return false}for(let i=0;i<d.p.length;i+=2){const[u,v]=of(d.p[i],d.p[i+1]);if(!(u>-158&&u<290&&v>-165&&v<226)||east(u,v))return true}n++;return false});D.cgk=n;
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||(f=>f&&f!=='f')(inPlot(x,z,.6)));
  const PL=(id,u,v,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at('g',u,v);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('naegak',-138,30,{ko:'규장각 내각 (이문원)',hj:'內閣 摛文院',en:'Office of the royal library (Imunwon)',cat:'civic',c:'D',t:'King Jeongjo moved the staff of his library here in 1781, into the largest and roomiest office of the palace, until then the headquarters of the five guards. The board he wrote reads 摛文之院. Books, royal seals and jade books lay in its stores and were aired on fixed days. On the night before a rite the king slept in Daeyujae, built out on posts to the middle of the stream. Yu Deuk-gong, who worked here, tells of an old fir whose shade had room for a hundred people.'});
  PL('okdang',-93,68,{ko:'옥당 (홍문관)과 약방 (내의원)',hj:'玉堂 弘文館 · 藥房 內醫院',en:'Okdang and the Royal Pharmacy',cat:'civic',c:'D',t:'In Okdang sat the scholars who read the classics with the king. East and north of it lay the Royal Pharmacy: physicians, women physicians, herbs and silver kettles. Every fifth day its directors asked after the king’s health.'});
  PL('seonwon',-79,-31,{ko:'선원전',hj:'璿源殿',en:'Seonwonjeon, hall of royal portraits',cat:'shrine',c:'D',t:'Portrait hall of the kings inside the palace since 1695, nine bays wide and four deep. About 1800 the portraits of Sukjong and Yeongjo hung here. In Yangjidang next to it the king made himself ready.'});
  PL('gyeongbokjeon',-71,-122,{ko:'경복전',hj:'景福殿',en:'Gyeongbokjeon, residence of the dowagers',cat:'palace',c:'D',t:'Built in 1722 for a widowed queen (not the palace Gyeongbokgung, which is written differently), burnt in 1824 and never rebuilt. The great palace painting shows its foundations: nine bays by three, an arm of two bays to the front at either end, a long terrace, a pond with a pavilion. What stood on them here is our reconstruction.'});
  PL('sujeong',17,-122,{ko:'수정전',hj:'壽靜殿',en:'Sujeongjeon',cat:'palace',c:'I',t:'Another house for dowager queens, in a court enclosed on all sides, with the gate Yeonghunmun. Queen Dowager Jeongsun lived here about 1800. Recorded are six bays by three on a stone terrace; the hall shown is modelled on a neighbour of the same rank, and the place is approximate.'});
  PL('bogyeong',22,-42,{ko:'보경당과 궁녀 처소',hj:'寶慶堂 · 泰和堂 · 在德堂',en:'Bogyeongdang and the women’s quarters',cat:'palace',c:'I',t:'Houses of the king’s consorts behind the council hall. King Yeongjo was born in Bogyeongdang in 1694. Among them lay the terrace of the palace’s soy and bean-paste jars. Plans and furnishing are guessed.'});
  PL('seungjeong',66,42,{ko:'승정원과 빈청',hj:'承政院 · 賓廳',en:'Royal Secretariat and the ministers’ hall',cat:'civic',c:'D',t:'Six secretaries passed on every paper that went to the king or came from him, and two recorders wrote down each day what was said and done: the Daily Record, kept until 1910. In the hall to the south the ministers waited and met before an audience.'});
  PL('saongwon',108,68,{ko:'사옹원 (주원)',hj:'司饔院',en:'Royal Kitchen office',cat:'civic',c:'I',t:'Provided the king’s meals and the white porcelain from the kilns at Bunwon. Beside it the eunuchs’ office and the duty hall of the censors.'});
  PL('sanguiwon',-36,146,{ko:'상의원',hj:'尙衣院',en:'Office of Royal Clothing',cat:'civic',c:'I',t:'Robes, gold, jewels and ornaments for the royal house. Its sewing women were chosen from the gisaeng of the provinces. Next to it stood the sheds of the palace chairs. It lay inside the gate Danbongmun; the plan is a guess.'});
  PL('changsun',150,56,{ko:'창순루와 과원',hj:'蒼筍樓',en:'The king’s plant house and the orchard',cat:'garden',c:'I',t:'A thatched house in which Jeongjo kept flowers in pots. To the south the painting shows plum, apricot and peach trees between two springs and two straw-roofed guard huts.'});
  PL('simin',236,176,{ko:'시민당 터',hj:'時敏堂',en:'Site of Simindang, the old Crown Prince’s court',cat:'ruin',c:'D',t:'Hall in which the crown princes studied and received. Founded in 1485, burnt down in 1780; the rebuilding was ordered and called off. The painting shows its platform and base stones, three bays by three, facing east, with a large square pond behind. Jeoseungjeon, where Prince Sado grew up, had burnt in 1764; its place is not known exactly.'});
  const lay=(c,P)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill()},line=(c,P,w)=>{c.lineWidth=w;c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](q[0],q[1]));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.scale(.5,.5);c.translate(-W.x0,-W.z0);c.lineJoin=c.lineCap='round';c.fillStyle='rgba(255,60,0,.6)';for(const[a,b,d,e]of[[-113,-92,86,113],[86,16,134,101],[-146,62,-118,166]])lay(c,[[a,b],[d,b],[d,e],[a,e]].map(q=>at('g',...q)));for(const f of YARD){if(f==='P')continue;c.fillStyle=f==='f'?'rgba(60,255,0,.35)':f==='S'?'rgba(255,60,0,.35)':'rgba(255,60,0,.72)';const[a,b,d,e]=Y[f];lay(c,[[a+1,b+1],[d-1,b+1],[d-1,e-1],[a+1,e-1]].map(q=>at('g',...q)))}c.strokeStyle='rgba(255,60,0,.85)';for(const[P,w]of LANE)line(c,P,w);c.restore()}}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','gto wel prv ra rb rc rh rf wep awn arm flg wod'],['O_','sgh bbh jeh pil arc'],['K_','hrb drh boi cl3 hbd'],['U_','nca ntb chh'],['L_','smh oeh lou lob loc lof gw dsc sta'],['Q_','jip'],['Y_','hgb hg3b pgate w10 w5 w2'],['V_','iaw vsl gmx'],['N_','jig'],['Nb_','jrs']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Cg_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='i';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const a=(k,x,z,d='S',o={})=>{const g=o.g||'g',[u,v]=at(g,x,z),r=F[g].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,gaps=[])=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(A+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-o;a('w'+(n===2.5?2:n),x0+ux*m,z0+uz*m,r)}}s=g+h}};
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:k==='hgb'?12:k==='hg3b'?9.4:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1)=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw);else if(e0===0&&right===false)a('gw',x,z,bw);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d);t+=l}if(e1===1)a(two.test(ks.at(-1))?'lof':'rf',x+ux*t,z+uz*t,fw);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1);
  // wall round a yard with gates: side letter, distance from the left or upper corner, kind, half width of the gap, name board, name
  const ring=(G,skip='')=>{const[u0,v0,u1,v1]=Y[f],S={S:[u0,v1,u1,v1],N:[u0,v0,u1,v0],W:[u0,v0,u0,v1],E:[u1,v0,u1,v1]};for(const s in S){if(skip.includes(s))continue;const[a0,b0,a1,b1]=S[s],g=G.filter(q=>q[0]===s).sort((p,q)=>p[1]-q[1]);run(a0,b0,a1,b1,g.map(q=>[q[1],q[3]]));const L=Math.hypot(a1-a0,b1-b0);for(const q of g)a(q[2],lerp(a0,a1,q[1]/L),lerp(b0,b1,q[1]/L),q[2]==='pgate'?(/[SN]/.test(s)?'S':'E'):s,{o:q[5],f:q[4]&&[q[4]]})}};
  // ---- the two gates in the palace wall
  f='w';{const g=(k,n,x,z,r)=>{const X=terrainH(x,z);P.push({k,x,z,r,t:T4(r),y:X+.02,o:n,pl:f})},W_=D.W.buildings,p=W_.find(b=>b.n==='금호문'),q=W_.find(b=>b.n==='단봉문');g('gmh','금호문',p.x,p.z,p.r);g('dbm','단봉문',q.x,q.z,q.r)}
  // ---- first court: the long range of the guards along the west wall, the gate officers
  row(-140.6,121,0,1,'E',['wep','ra','rb','wep','rc'],1,1);a('bhw',-136.6,139,'E',{y:-.66});a('arm',-134,128.5,'S');f='v';row(-98.8,138.4,0,1,'W',['ra','rc'],1,1);a('ntb',-106,160,'W');f='w';a('gdh',-126,118,'S');a('chh',-131.5,149,'E');
  // ---- office of the royal library
  f='i';ring([['S',12.8,'gto',2.1,'bna','내각 문']],'E');run(-125.5,61,-125.5,41,[]);run(-125.5,-9,-125.5,-1.5);a('imw',-136,27,'S',{o:'이문원'});a('dyj',-122.3,7.8,'S',{o:'대유재'});a('smh',-131.2,47.6,'W',{o:'소유재'});row(-148,57,0,-1,'E',['lou','loc','lou'],1,1);row(-148,13.6,0,-1,'E',['rc','ra'],1,1);row(-144,-5.4,1,0,'S',['rc','rh'],1,1);a('chb',-128.6,38.2,'S');a('wel',-140.4,6.4,'S');a('wod',-145.2,33.6,'E');a('chb',-136.5,15.6,'S');
  // ---- Okdang
  f='o';ring([['S',11,'gto',2.1,'bok','옥당 문'],['E',8,'pgate',1.9]]);a('sgh',-93.4,61.4,'S',{o:'옥당 (홍문관)'});row(-101.2,83,0,-1,'E',['rb'],1,1);row(-85.4,74.6,0,1,'W',['rh'],1,1);a('wel',-96.6,78,'S');a('chb',-91,53,'S');
  // ---- the Royal Pharmacy
  f='m';ring([['S',34.5,'gto',2.1,'byb','약방 (내의원) 문'],['E',8,'pgate',1.9]]);a('jeh',-90,22.6,'S',{o:'내의원 대청'});row(-109,42,0,-1,'E',['ra','hrb','hrb'],1,1);row(-76.4,18.6,0,1,'W',['pil','rb'],1,1);a('hbd',-91.5,43,'N');a('boi',-101.4,35.5,'E');a('boi',-101.4,29.6,'E');a('drh',-84,33.6,'N');a('drh',-84,37.2,'N');a('drh',-94,34.2,'N');a('wel',-99,42.6,'S');a('jrs',-88,10.6,'S');a('wod',-105.8,12.4,'S');
  // ---- office of the king's drafters, against the west gallery of the throne hall
  f='y';ring([['S',16,'gto',2.1,'bbk','예문관 문'],['N',24,'pgate',1.9]],'E');a('nca',-48.4,29,'S',{o:'예문관'});row(-63.2,42,0,-1,'E',['arc','rh'],1,1);row(-44,43,1,0,'N',['rh'],1,1);a('wel',-57,40,'S');
  // ---- hall of the portraits, and the hall in which the king made ready
  f='s';ring([['S',21,'pgate',1.9,null,'선원전 문'],['E',30,'pgate',1.9]]);a('swj',-79,-32.5,'S',{o:'선원전'});row(-97,-14,0,-1,'E',['rb'],1,1);row(-61,-22,0,1,'W',['rh'],1,1);for(const s of[1,-1])a('chb',-79+s*9,-9.6,'S');
  f='j';ring([['S',9,'pgate',1.9,null,'만복문'],['W',14,'pgate',1.9,null,'보춘문']],'E');a('dsc',-43.6,-14,'S',{o:'양지당'});a('chb',-39,-2.4,'S');
  // ---- Gyeongbokjeon with its pond
  f='g';ring([['S',33,'pgate',1.9,null,'경복전 문'],['E',62,'pgate',1.9],['N',33,'pgate',1.9]]);a('gbj',-69,-126,'S',{o:'경복전'});a('pnb',-91.5,-99,'S');a('iaw',-100.2,-99,'E');for(const z of[-152,-142.4,-132.8])a('hg3b',-99.6,z,'E');for(const z of[-150,-140,-130,-120])a('hg3b',-42.6,z,'W');for(const[x,z]of[[-46,-98.4],[-46,-95.8],[-43,-92.6]])a('jrs',x,z,'S');a('wel',-50,-90,'S');row(-90,-156,1,0,'S',['rb','rh'],1,1);row(-60,-156,1,0,'S',['loc','rh'],1,1);a('chb',-80.5,-89.4,'S');a('chb',-61.5,-89.4,'S');a('chb',-75.4,-89.4,'S');a('vsl',-54.4,-104,'S');
  // ---- Sujeongjeon in its closed court
  f='z';ring([['S',35,'pgate',1.9,null,'영훈문'],['E',44,'pgate',1.9]]);a('jip',17,-127,'S',{o:'수정전'});for(const s of[1,-1])for(let i=0;i<4;i++)a('hgb',17+s*31.2,-142.4+12.3*i,s>0?'W':'E');for(const s of[1,-1])a('hgb',17+s*14.6,-146.2,'S');a('wel',33,-102,'S');a('chb',8,-97.6,'S');a('chb',26,-97.6,'S');a('vsl',29,-112,'S');
  // ---- houses of the consorts, the jar terrace, the women of the palace
  f='t';ring([['E',20,'pgate',1.9,null,'태화당 문'],['S',8,'pgate',1.9]]);a('dsc',-17,-72,'S',{o:'태화당'});row(-29,-60,0,-1,'E',['rb'],1,1);a('wel',-10,-60.6,'S');a('jrs',-25,-80,'S');
  f='d';ring([['E',20,'pgate',1.9,null,'재덕당 문'],['S',15,'pgate',1.9]]);a('dsc',-17,-42,'S',{o:'재덕당'});row(-29,-30,0,-1,'E',['rh'],1,1);a('chb',-9,-30,'S');
  f='b';ring([['W',27,'pgate',1.9,null,'보경당 문'],['S',19,'pgate',1.9]]);a('nca',23,-46,'S',{o:'보경당'});row(8,-37.6,0,-1,'E',['rb','ra'],1,1);row(38,-44,0,1,'W',['rh','rb'],1,1);a('wel',31,-31,'S');a('chb',17,-29,'S');a('gmx',27.5,-37,'S');
  f='k';ring([['W',13,'pgate',1.9,null,'장고 문']]);for(const x of[11.4,18.8,26.2])for(const z of[-83.4,-81.4,-77.4,-75.4,-71.4])if(z>-80||x>12)a('jrs',x,z,'S');row(26,-66.6,1,0,'N',['rh'],1,1);a('wel',36,-76,'S');
  f='n';ring([['W',32,'pgate',1.9],['N',20,'pgate',1.9]]);for(const z of[-82.6,-72.6])a('hg3b',50.4,z,'E');a('hg3b',50.4,-50,'E');for(const z of[-82,-69.6,-55])a('hgb',74.6,z,'W');a('wel',61,-62,'S');a('drh',61,-76,'N');a('wod',66,-46.4,'S');a('jrs',58,-46.6,'S');
  // ---- orders to the army; the secretariat
  f='x';ring([['N',5.6,'gto',2.1,'bsg','선전관청 문']],'W');row(42.6,31,0,1,'W',['ra','wep','rh'],1,1);a('cl3',39.4,56,'S',{o:'선전관청'});a('arm',38.6,42,'E');
  f='h';ring([['S',18,'gto',2.1,'bsj','승정원 연영문'],['N',28,'pgate',1.9]]);a('sjw',66,37.4,'S',{o:'승정원'});row(51,56.6,0,-1,'E',['ra','arc'],1,1);row(81,42.4,0,1,'W',['arc','rb'],1,1);a('wel',57,29.4,'S');a('ntb',61.6,56,'W');a('chb',74.6,56.4,'S');
  f='q';ring([['S',16,'gto',2.1,'bbc','빈청 문']]);a('bbh',68,73,'S',{o:'빈청'});a('gmx',57.4,83,'S');
  f='c';ring([['W',16,'pgate',1.9]]);a('sgh',102,33,'S',{o:'대청'});a('wel',110,42,'S');
  f='e';ring([['S',7,'gto',2.1,'bnb','내반원 문']]);a('smh',124,32,'S',{o:'내반원'});a('jrs',120.5,42.4,'S');
  // ---- kitchens
  f='r';ring([['S',19,'gto',2.1,null,'사옹원 문'],['W',13,'pgate',1.9]]);a('oeh',106,62,'S',{o:'사옹원'});row(93.4,83,0,-1,'E',['lou','lob'],1,1);row(124.6,55,0,1,'W',['rc','rb','lob'],1,1);a('wel',117.4,62,'S');a('jrs',117.4,55,'S');a('jrs',101,79.6,'S');a('wod',116,81,'S');a('jig',112.4,75,'S');a('jig',113.9,75.4,'S');a('vsl',108.6,74,'S');
  // ---- clothing and chairs
  f='u';ring([['S',22,'gto',2.1,'bsu','상의원 문']]);a('nca',-36,133,'S',{o:'상의원'});row(-54,140,0,1,'E',['rb','rc','rh'],1,1);a('sgw',-45.6,154.4,'S');a('sgw',-26.6,154.4,'S');row(-18,123,0,1,'W',['loc','lou','lob'],1,1);a('wel',-27,166,'S');a('drh',-33.6,163,'N');a('chb',-36.2,121,'S');a('wod',-50.6,121,'S');
  f='l';ring([['S',19,'gto',2.1,null,'교자고 문']]);a('gyg',-1,127,'S',{o:'교자고'});a('gyg',18.6,127,'S');row(-6.6,135,0,1,'E',['ra'],1,1);a('gmx',9,136,'S');row(24.4,134,0,1,'W',['sta'],1,1);
  // ---- plant house and orchard, posts of the guards on the way to the eastern palace
  f='p';a('csr',150,52.6,'S',{o:'창순루'});for(const x of[138.2,143.4,156.6,161.8])a('chb',x,65.4,'S');a('wel',161.4,57,'S');
  f='f';a('spr',148,148,'S');a('spr',178,170,'S');a('gds',157,129,'S');a('gds',171.6,158,'S');a('gdh',141,104.6,'N');a('gdh',185,104.6,'N');row(112,105.6,1,0,'N',['ra','wep'],1,1);
  run(204,69,204,94.4);run(204,101.6,204,128);a('gto',204,98,'E',{o:'건양문'});
  // ---- the old Crown Prince's court
  f='S';a('smt',0,0,'E',{g:'s',o:'시민당 터'});f='P';a('pna',205,178,-.0472);for(const[x,z]of[[200,196],[210,196.4]])a('chb',x,z,-.0472);
  f='C';ring([['W',18,'gto',2.1,'bjy','집영문']]);a('cl3',274,166,'S',{o:'계방'});a('smh',259.6,166.4,'S',{o:'춘방 (시강원)'});row(280.6,176,0,1,'W',['arc'],1,1);a('wel',272,186,'S');
  return P}
