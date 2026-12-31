// The offices between the palaces, about 1800: Royal Stables, Office of the Royal Clan, Office of Merit Subjects, Border Defence Council, Royal Guards,
// Palace Medical Office, Central School and Office of the Censors. Where each stood is recorded; only the stables have a picture of their own (1843), the other plans are conjecture.
import {D,pad,terrainH} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the gate. s stables, b defence council, g guards, m physicians, c merit subjects, k school, n censors, j royal clan
export const F={s:fr(-284,-360,0),b:fr(607.3,-765.4,1.806),g:fr(619.4,-627.1,1.806),m:fr(-35.3,-488.4,PI/2),c:fr(176.5,-444,0),k:fr(-300,-532.8,0),n:fr(-247,-832.4,-PI/2),j:fr(-211.7,-1032.2,0)};
export const at=(f,a,b)=>F[f].to(a,b);
// plots [a0,b0,a1,b1]
export const PLOT={s:[-37,-30,37,36],b:[-23,-21,23,21],g:[-36,-31,36,29],m:[-24,-22.5,24,22.5],c:[-26,-24,26,24],k:[-23,-21,23,20],n:[-25,-23,25,23],j:[-31,-28,31,28]};
const LEV={s:36.92,b:36.93,g:34.62,m:36.8,c:34.2,k:36.3,n:40.55,j:44.4};
// ways from the gates to the streets [points, width]
const LANE=[[[at('s',0,34),[-284,-315],[-267.5,-313]],4.2],[[at('b',0,19),[639,-773]],4.6],[[at('g',0,27),[669,-639.5]],5],[[at('m',0,21),[-6,-488.6]],4],[[at('c',0,22),[176.6,-414],[199,-416.6]],4],[[at('k',0,18),[-299,-508],[-289,-503]],3.4],[[at('n',0,21),[-273,-832.4]],4],[[at('j',0,26),[-212.6,-998],[-232,-996.6],[-250.6,-1004]],4]];
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=Math.min(1,Math.max(0,((x-a)*u+(z-b)*v)/(u*u+v*v||1)));d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>dl(P,x,z)<w/2+e);
export const box=(x,z)=>x>-335&&x<680&&z>-1070&&z<-300;
export const inPlot=(x,z,e=0)=>{for(const f in F){const q=F[f];if(Math.abs(x-q.x)>52||Math.abs(z-q.z)>52)continue;const[a,b]=q.of(x,z),p=PLOT[f];if(a>p[0]-e&&a<p[2]+e&&b>p[1]-e&&b<p[3]+e)return f}return null};
export const taken=(x,z)=>box(x,z)&&!!inPlot(x,z,.4);
export function gwana(){const W=D.W;
  for(const f in F){const[a0,b0,a1,b1]=PLOT[f],a=(a0+a1)/2,b=(b0+b1)/2;pad(...F[f].to(a,b),a1-a0-2,b1-b0-2,F[f].r,()=>LEV[f],4)}
  // the lane that ended inside the stables stops at their wall
  const R=W.roads,r=R.find(r=>Math.abs(r.p[0]+262)<2&&Math.abs(r.p[1]+288)<2&&Math.abs(r.p[r.p.length-1]+333)<3);if(r){const p=r.p,n=p.length;p[n-2]=-267.4;p[n-1]=-315}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    c.fillStyle='rgba(255,60,0,.7)';for(const f in F){const[a,b,d,e]=PLOT[f];c.beginPath();[[a+2,b+2],[d-2,b+2],[d-2,e-2],[a+2,e-2]].forEach((q,i)=>{const[x,z]=F[f].to(...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}c.restore()}}
// the plain offices of the earlier version, and the walls of their outlines
export const oldGn=o=>/^(비변사|금위영|사복시|전의감|충훈부|중학|사간원|종친부)/.test(o.name||'')&&!!inPlot(o.x,o.z,9);
export const oldGw=(x,z)=>box(x,z)&&(!!inPlot(x,z,4.5)||onLane(x,z,0));
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='s';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+Q[d];P.push({k,x:u,z:v,r,t:T4(r),y:terrainH(u,v)+.02+(o.y||0),o:o.o,f:o.f,pl:f})};
  const run=(x0,z0,x1,z1)=>{const L=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=L;if(L<.5)return;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-L)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(L-n/2+.02,t+n/2);t+=n-o;a('w'+(n===2.5?2:n),x0+(x1-x0)*m/L,z0+(z1-z0)*m/L,ew?'S':'E')}};
  // a row of 7.2 m ranges from a point, running along the first or the second axis, with its ends
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1)=>{const n=dx?(dx>0?['N','S']:['S','N']):(dz>0?['E','W']:['W','E']);if(e0)a('rf',x,z,n[0]);else if({S:dx,N:-dx,E:-dz,W:dz}[d]<0)a('gw',x,z,n[0]);let t=0;for(const k of ks){const l=k==='rh'?4.8:7.2;a(k,x+dx*(t+l/2),z+dz*(t+l/2),d);t+=l}if(e1)a('rf',x+dx*t,z+dz*t,n[1])};
  // a gate with its rows of rooms toward the street, and the wall round the plot
  const front=(b,k,o,e,w,B)=>{const[a0,b0,a1,b1]=PLOT[f],L=q=>q.reduce((s,n)=>s+(n==='rh'?4.8:7.2),0),A0=a0+.4,A1=a1-.4,B0=b0+.6,B1=b1-1.2;a('gto',0,b,'S',o);if(B)a(B,0,b,'S');row(2.1,b,1,0,'N',e,0);row(-2.1,b,-1,0,'N',w,0);run(2.8+L(e),B1,A1,B1);run(-2.8-L(w),B1,A0,B1);run(A1,B1,A1,B0);run(A1,B0,A0,B0);run(A0,B0,A0,B1)};
  // ---- the Royal Stables, after the picture of 1843: a ring of stalls and stores inside the outer wall, yard, hall on its terrace, lotus pond behind, the red shrine in the north-west corner
  {const q=36.6;run(-q,35.4,-2.1,35.4);run(2.1,35.4,q,35.4);run(q,35.4,q,-29.6);run(q,-29.6,-q,-29.6);run(-q,-29.6,-q,35.4)}
  a('gto',0,31.4,'S',{f:['bs'],o:'사복시'});row(2.1,31.4,1,0,'N',['ra','rb','sta','stb'],0);row(-2.1,31.4,-1,0,'N',['rb','rc','sta','fod'],0);
  row(33,27.6,0,-1,'W',['sta','stb','sta','sta','stb','sta','rh']);row(-33,27.6,0,-1,'E',['fod','tar','sta','stb']);a('ogg',-33,-3.4,'E');row(-33,-5.6,0,-1,'E',['rc','ra']);
  row(-29.8,-20.5,1,0,'S',['sta','stb','sta','stb','sta']);a('ogg',8.4,-20.5,'S');row(10.6,-20.5,1,0,'S',['sta','ra','rh']);
  a('ych',0,3,'S',{o:'열청헌'});a('crn',6.6,9.8,'S',{y:.46});a('crn',4.4,9.0,'W',{y:.46});a('pnd',0,-10,'S');run(-18,-4,-13.7,-4);a('ogg',15.8,-4,'S');run(-18,-4,-18,-17.4);run(18,-4,18,-17.4);
  a('dgb',23.6,3,'W');row(-27.6,-9.6,1,0,'S',['rb']);row(-20.4,3.4,-1,0,'N',['rh']);a('hdo',-21,14,'E');a('wel',-23.4,23.4,'S');row(-14,-26.7,1,0,'S',['ra','rb']);a('bgd',-33.4,-26,'S');a('wel',24,-26.6,'S');
  // ---- the Border Defence Council: hall of the ministers, stores of the registers, horses of the relay at the rail
  f='b';front(18,'gto',{f:['bb'],o:'비변사'},['rb','ra'],['rc','ra']);a('bbh',0,-4.6,'S',{o:'비변사 대청'});row(-10.8,-17.2,1,0,'S',['arc','arc','rb']);row(-19.9,10.6,0,-1,'E',['ra','arc']);row(19.9,-10.6,0,1,'W',['rb','ra']);a('rel',16.4,9.6,'E');a('wel',-11.6,8.6,'S');
  // ---- the Royal Guards: high gate, command hall over the drill yard, arms at both sides
  f='g';{const q=35.6;a('gta',0,24.4,'S',{f:['bg'],o:'금위영'});row(4.4,24.4,1,0,'N',['rb','ra','rc','ra'],0);row(-4.4,24.4,-1,0,'N',['ra','rc','rb','ra'],0);for(const s of[1,-1]){run(s*33.6,26.2,s*q,26.2);run(s*q,26.2,s*q,-30.4)}run(q,-30.4,-q,-30.4)}
  a('cmd',0,-11,'S',{o:'금위영 대청'});row(-32,15,0,-1,'E',['wep','wep','can']);row(32,-6.6,0,1,'W',['can','wep','rb']);row(-18,-26.4,1,0,'S',['rb','ra','rc','ra','rb']);a('arm',-15.4,-6,'S');a('arm',15.4,-6,'S');a('flg',-4.4,-1.2,'S');a('flg',4.4,-1.2,'S');a('tgt',22,6,'W');a('wel',-24,-18.6,'S');a('nca',24,-17,'W');
  // ---- the Palace Medical Office: hall of the examinations, pill rooms, stoves, herb beds, rooms of the students
  f='m';front(19.4,'gto',{f:['bm'],o:'전의감'},['rc','ra'],['pil','ra']);a('jeh',0,-2,'S',{o:'전의감 대청'});row(-20.6,11.4,0,-1,'E',['hrb','hrb']);row(20.6,-9,0,1,'W',['pil','rb']);row(-14.4,-18.6,1,0,'S',['slp','rb','slp','ra']);a('boi',-11.4,9.6,'S');a('drh',10.4,10.4,'S');a('hbd',-5,-10.6,'S');a('hbd',5,-10.6,'S');a('wel',14.6,-10.4,'S');
  // ---- the Office of Merit Subjects: hall in front, the pavilion of the portraits in a yard of its own behind
  f='c';front(20.8,'gto',{f:['bc'],o:'충훈부'},['rb','ra'],['rc','ra']);a('dna',0,1.4,'S',{o:'충훈부 대청'});a('ggk',0,-16.6,'S',{o:'기공각'});run(-14,-7.4,-2,-7.4);a('ogg',0,-7.4,'S');run(2,-7.4,14,-7.4);run(-14,-7.4,-14,-23.2);run(14,-7.4,14,-23.2);a('nca',20.6,0,'W');row(-21.6,9.4,0,-1,'E',['rb','arc']);a('wel',-20,-14,'S');
  // ---- the Central School: lecture hall between the two dormitories
  f='k';front(17,'gto',{f:['bk'],o:'중학'},['ra','rb'],['rh','rc']);a('mrh',0,-7,'S',{o:'중학 명륜당'});row(-17.6,7.4,0,-1,'E',['slp','slp']);row(17.6,-7,0,1,'W',['slp','slp']);row(-6,-17,1,0,'S',['rh','ra']);a('wel',-15,-14.6,'S');
  // ---- the Office of the Censors
  f='n';front(19.6,'gto',{f:['bn'],o:'사간원'},['rb','ra'],['ra','rh']);a('sgh',0,-3,'S',{o:'사간원 대청'});a('nca',-18.4,-2,'E');row(20.6,-9.6,0,1,'W',['rb','arc']);row(-9.6,-19,1,0,'S',['ra','rc','rh']);a('wel',-16.4,-16,'S');
  // ---- the Office of the Royal Clan: Gyeonggeundang between its two wings
  f='j';front(24.6,'gto',{f:['bj'],o:'종친부'},['ra','rb','rc'],['ra','arc','rc']);a('ggd',0,-9,'S',{o:'경근당'});a('ocd',21.7,-9,'S',{o:'옥첩당'});a('ocd',-21.7,-9,'S');row(-27.6,17.4,0,-1,'E',['rb','ra']);row(27.6,3,0,1,'W',['rc','rb']);row(-14.4,-24,1,0,'S',['rb','ra','rc','ra']);a('wel',22.6,-22.6,'S');
  return P}
