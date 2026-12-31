// Jungchon, the middle quarter, about 1800: the State Tribunal, the prison, the Bureau of Painting, the People's Clinic, the Music Institute, the pagoda of Wongaksa,
// an interpreter's house and the druggists of Gurigae. Where each stands is recorded; sizes and plans are conjecture except where the notes say otherwise.
import {D,pad,terrainH,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the gate. u tribunal, j prison, d painters, h clinic, g music, w pagoda, i interpreter's house
export const F={u:fr(-30.9,-111,0),j:fr(-97.1,49.9,PI),d:fr(273.5,310.8,0),h:fr(591.1,455.1,PI),g:fr(176.5,488.4,PI),w:fr(467.6,-166.5,0),i:fr(272,262,-PI/2)};
export const at=(f,a,b)=>F[f].to(a,b);
// plots [a0,b0,a1,b1]
export const PLOT={u:[-30,-27,29.6,26.5],j:[-22,-20,22,20],d:[-20.4,-19.4,20.4,19.4],h:[-24.4,-22,24.4,21.6],g:[-36.4,-30,36.4,30],w:[-9,-8,16,19],i:[-19.4,-19,19.4,18.4]};
const LEV={d:()=>36.9,i:a=>lerp(35.75,36.55,(a+19)/38)};
// the road of Gurigae (Donghyeon-ro) with its druggists: distance along x, distance from the middle of the road, kind
const GZ=x=>444-44*(x+35)/1054,GR=Math.atan2(44,1054);
export const DRUG=[[84.3,8,'yak',1],[106.3,8,'yk2',1],[134,8,'yak',1],[147,7.7,'yk2',1],[186,7.4,'yk2',1],[79.9,-11.8,'yk2',0],[108.1,-12,'yak',0],[139.9,-12.8,'yk2',0],[183.6,-12.6,'yak',0]].map(([x,o,k,s])=>[x,GZ(x)+o,k,GR+(s?PI:0)]);
export const inShop=(x,z,e=0)=>DRUG.some(([a,b,k,r])=>{const u=x-a,v=z-b,c=Math.cos(r),s=Math.sin(r),w=k==='yak'?[5.7,3.1]:[4.9,2.5];return Math.abs(u*c-v*s)<w[0]+e&&Math.abs(u*s+v*c)<w[1]+e});
// ways to the gates [points, width]: past the tribunal, to the prison, the painters, the clinic, the musicians and the interpreter
const LANE=[[[[3,-106],[2.4,-92],[1,-77]],5.2],[[at('u',0,26),[-30.6,-78],[-30,-70],[-26,-58],[-24,-34],[-24,-26]],4],[[at('j',0,20),[-97.1,22],[-97.4,0]],3.6],[[at('d',-20,5),[246,315.8]],3.6],[[at('h',0,21.6),[591.1,418]],3.8],[[at('g',0,30),[176.5,436]],4],[[at('i',5,18.4),[246,267]],2.8]];
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=Math.min(1,Math.max(0,((x-a)*u+(z-b)*v)/(u*u+v*v||1)));d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>dl(P,x,z)<w/2+e);
export const inPlot=(x,z,e=0)=>{for(const f in F){const[a,b]=F[f].of(x,z),q=PLOT[f];if(a>q[0]-e&&a<q[2]+e&&b>q[1]-e&&b<q[3]+e)return f}return null};
// what of the street's goods and people would stand inside the new walls
export const taken=(x,z)=>x>-125&&x<620&&!!(inPlot(x,z,.4)||inShop(x,z,.1));
export function jungchon(){const W=D.W,c=(id,f,a,b,ko,hj,en,t,s)=>{const[x,z]=F[f].to(a,b);if(!W.places.some(p=>p.id===id))W.places.push({id,ko,hj,en,x,z,cat:'civic',c:s,t})};
  c('hodugak','u',0,-5,'호두각','虎頭閣','Hodugak, the hall of questioning','D','The projecting middle of the State Tribunal’s hall, where the accused were questioned. It is named in the records and drawn in pictures of the office made in the 1700s and about 1815.');
  c('yeokgwan','i',0,0,'역관 집','譯官家','An interpreter’s house','C','Interpreters, physicians, painters and other hereditary experts lived around the middle reach of the stream. This house is a reconstruction of the type, not of one person’s home.');
  if(!W.places.some(p=>p.id==='gurigae'))W.places.push({id:'gurigae',ko:'구리개 약방',hj:'銅峴 藥房',en:'The druggists of Gurigae',x:134,z:GZ(134),cat:'market',c:'S',t:'The low yellow hill road where the city’s druggists gathered, near the People’s Clinic. That they stood here is recorded; which house was whose is not.'});
  for(const f of['d','i']){const[a0,b0,a1,b1]=PLOT[f],a=(a0+a1)/2,b=(b0+b1)/2;pad(...F[f].to(a,b),a1-a0-2,b1-b0-2,F[f].r,(u,v)=>LEV[f](u+a,v+b),4)}
  // the lane north of the tribunal runs outside its wall
  const R=W.roads,r=R.find(r=>Math.abs(r.p[0]-4.6)<2&&Math.abs(r.p[1]+130)<2&&r.p[2]<0);let old=null;if(r){const p=r.p;let i=0;while(p[i]>-60)i+=2;old=[];for(let k=0;k<=i;k+=2)old.push([p[k],p[k+1]]);p.splice(0,i,3.4,-142,-20,-142.4,-43,-142)}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';if(old){c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';px(c,old,7);c.globalCompositeOperation='source-over'}c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));px(c,[[4,-142],[-20,-142.4],[-43,-142],[-67,-140]],3.2);
    c.fillStyle='rgba(255,60,0,.7)';for(const f in F){const[a,b,d,e]=PLOT[f];c.beginPath();[[a+2,b+2],[d-2,b+2],[d-2,e-2],[a+2,e-2]].forEach((q,i)=>{const[x,z]=F[f].to(...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}c.restore()}}
// the plain offices and the pagoda of the earlier version
export const oldJn=(o)=>/^(의금부|전옥서|장악원|혜민서|도화서|원각사)/.test(o.name||'')&&!!inPlot(o.x,o.z,9);
// walls of the older outlines round the new plots, across the lanes and shops
export const oldJw=(x,z)=>{const f=inPlot(x,z,4.5);return f&&f!=='w'||onLane(x,z,0)||inShop(x,z,.5)||f==='w'&&!!inPlot(x,z,-2)};
export const hP=(k,i=0)=>{const p=plan().filter(p=>p.k===k)[i];return[p.x,p.z,p.r]};
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='u';const h=(a,b)=>terrainH(...at(f,a,b)),T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+Q[d];P.push({k,x:u,z:v,r,t:T4(r),y:o.y??h(x,z)+.02,o:o.o,f:o.f,pl:f})};
  const run=(x0,z0,x1,z1)=>{const L=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=L;if(L<.5)return;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-L)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(L-n/2+.02,t+n/2);t+=n-o;a('w'+(n===2.5?2:n),x0+(x1-x0)*m/L,z0+(z1-z0)*m/L,ew?'S':'E')}};
  // a row of 7.2 m ranges from a point, running along the first or the second axis, with its ends
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1)=>{const n=dx?(dx>0?['N','S']:['S','N']):(dz>0?['E','W']:['W','E']);if(e0)a('rf',x,z,n[0]);else if({S:dx,N:-dx,E:-dz,W:dz}[d]<0)a('gw',x,z,n[0]);let t=0;for(const k of ks){const l=k==='rh'?4.8:7.2;a(k,x+dx*(t+l/2),z+dz*(t+l/2),d);t+=l}if(e1)a('rf',x+dx*t,z+dz*t,n[1])};
  // ---- the State Tribunal, after its pictures: outer gate, a gate in the southern row of cells, the chiefs' gate, the hall with Hodugak, cells on two sides, a pond behind
  a('mgm',0,25.2,'S');run(-29.6,25.4,-4.3,25.4);run(4.3,25.4,29.2,25.4);run(29.2,25.4,29.2,-26.4);run(29.2,-26.4,-29.6,-26.4);run(-29.6,-26.4,-29.6,25.4);
  a('gto',0,18,'S',{f:['nu'],o:'의금부'});row(2.1,18,1,0,'N',['cla','cla','ra'],0);row(-2.1,18,-1,0,'N',['cla','cla','cla'],0);
  a('jmn',0,10.4,'S');run(-9.4,10.4,-3.5,10.4);run(3.5,10.4,9.4,10.4);a('hdg',0,-10.4,'S',{o:'의금부 대청'});a('chu',0,3.7,'S');
  row(-18.6,13.6,0,-1,'E',['cla','cla','cla']);row(25.6,-10.6,0,1,'W',['cla','cla','cla']);
  a('bgd',-26,-4.4,'S');a('ogg',-26,5,'S');run(-29.6,5,-27.9,5);run(-24.1,5,-22.4,5);run(-22.4,5,-22.4,-10);run(-22.4,-10,-29.6,-10);
  a('pnd',4.6,-20.7,'S');a('yjg',-4.6,-20.9,'E');row(-28.4,-22.6,1,0,'S',['rb','ra']);row(14,-22.6,1,0,'S',['rc','rh'],1,1);a('wel',19,-13.6,'S');
  // ---- the prison: office and guards' rooms along the street, the round wall behind
  f='j';a('gto',0,17.2,'S',{f:['nj'],o:'전옥서'});row(2.1,17.2,1,0,'N',['rb','ra'],0);row(-2.1,17.2,-1,0,'N',['rh','ra'],0);run(16.9,18.8,21.8,18.8);run(-14.6,18.8,-21.8,18.8);run(21.8,18.8,21.8,-19.6);run(21.8,-19.6,-21.8,-19.6);run(-21.8,-19.6,-21.8,18.8);
  a('rws',0,-6,'S');const A=(k,x,z,d)=>a(k,x,z-6,d);A('cl3',-8.4,-.6,'E');A('cl3',-2.6,7.4,'N');A('cl3',-.2,-3.4,'W');A('cl3',8.4,1.4,'W');A('cl2',5.2,-6.7,'S');run(4.2,5.9,4.2,3.7);run(4.2,2.1,4.2,-9.6);
  a('jof',-14.6,8.5,'E');a('bgd',17.6,-15,'S');a('wel',17.4,8.6,'S');
  // ---- the Bureau of Painting: gate to the lane on the west, the painters' hall, mounters and colour grinders round the yard
  f='d';a('gto',-17.6,5,'W',{f:['nd'],o:'도화서'});row(-17.6,2.9,0,-1,'E',['ra','rb'],0);row(-17.6,7.1,0,1,'E',['rc'],0);run(-19.6,15.4,-19.6,19);run(-19.6,-12.4,-19.6,-19);run(-19.6,19,19.8,19);run(19.8,19,19.8,-19);run(19.8,-19,-19.6,-19);
  a('sto',2.6,-5.6,'S',{o:'도화서 대청'});row(-11,-15.4,1,0,'S',['clr','rb','ra']);row(15.9,.2,0,1,'W',['mnt','mnt']);a('nca',4,13.6,'N');a('fra',-3.2,5.2,'S');a('wel',-9.6,14.6,'S');
  // ---- the People's Clinic: outpatients under the eaves of the hall, drug stores, herb beds, and the school of the women physicians behind
  f='h';a('gto',0,18.6,'S',{f:['nh'],o:'혜민서'});row(2.1,18.6,1,0,'N',['rc','ra'],0);row(-2.1,18.6,-1,0,'N',['ra','rb'],0);for(const s of[1,-1]){run(s*16.8,20.4,s*23.8,20.4);run(s*23.8,20.4,s*23.8,-21.4)}run(23.8,-21.4,-23.8,-21.4);
  a('cln',0,2,'S',{o:'혜민서 대청'});row(20,-10.4,0,1,'W',['hrb','hrb','rb']);row(-20,11.2,0,-1,'E',['hrb','ra']);a('boi',-11.6,10.6,'S');a('drh',10.4,11,'S');a('sch',8,-15,'S');a('hbd',-4.6,-14.6,'S');a('hbd',-14.6,-14.6,'S');run(-13.6,-6,-8.4,-6);a('ogg',-6.2,-6,'S');run(-4,-6,14.8,-6);a('wel',-13.6,3.4,'S');
  // ---- the Music Institute: a wide yard for rehearsals before the hall, practice hall and instrument stores at its sides
  f='g';a('gto',0,26.6,'S',{f:['ng'],o:'장악원'});row(2.1,26.6,1,0,'N',['msk','ra','rb'],0);row(-2.1,26.6,-1,0,'N',['rc','ra','msk'],0);for(const s of[1,-1]){run(s*24,28.4,s*36,28.4);run(s*36,28.4,s*36,-29.6)}run(36,-29.6,-36,-29.6);
  a('dna',0,-9,'S',{o:'장악원 대청'});a('awn',0,10,'S');a('orc',0,8.8,'S');a('geg',-13.2,3.4,'S');a('plt',0,20,'S');a('prh',-28,6,'E');a('ins',29,6,'W');a('nca',-24,-13,'S');a('nca',24,-13,'S');
  row(-18,-25,1,0,'S',['msk','ra','rc','rb','ra']);a('wel',28.6,-23,'S');a('smg',-28.6,-21.4,'S');a('jng',12,-19.2,'S');
  // ---- the pagoda, with its three uppermost storeys on the ground, and the stele of the temple
  f='w';a('pgd',0,0,'S',{o:'원각사지 십층석탑'});a('ptp',5.8,4.6,'S');a('stl',11.6,14,'S');
  // ---- an interpreter's house: men's rooms with things from Peking, women's rooms behind
  f='i';a('ogg',5,16.6,'S');row(7.1,16.6,1,0,'N',['rks'],0);run(14.9,18,19,18);run(3,18,-19,18);run(-19,18,-19,-18.6);run(-19,-18.6,19,-18.6);run(19,-18.6,19,18);a('isr',-8.6,7.6,'E');row(15.7,12.6,0,-1,'W',['ra','rc','rks']);
  a('anl',-6.6,-10,'E');run(-19,-.9,-15.4,-.9);run(-3,-.9,4,-.9);a('ogg',6.2,-.9,'S');run(8.3,-.9,13,-.9);a('jng',-15.4,-11,'E');a('wel',9.6,-14.6,'S');a('vgt',9.5,-8,'S');a('wod',9,2.4,'S');
  // ---- the druggists
  for(const[x,z,k,r]of DRUG)P.push({k,x,z,r,t:r<1?'e':'f',y:Math.max(terrainH(x,z),terrainH(x-4,z+2),terrainH(x+4,z-2))+.02,pl:'y'});
  return P}
