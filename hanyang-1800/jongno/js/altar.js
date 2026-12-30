// Sajikdan, the altars of Soil and Grain, about 1800: levels, ways, walls and where everything stands.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frame of the altars, from the surveyed walls that stand today: origin in the middle of the court, first axis east, second south
export const G=fr(-1351.6,-624.5,-.478);
export const at=(a,b)=>G.to(a,b),of=(x,z)=>G.of(x,z);
export const L={a:52.4,k:56,y:49.3,g:48.35};
// the wall of the precinct; its course is a guess
export const RING=[[87,-82],[-86,-82],[-86,33.5],[-41,33.5],[-41,40.2],[36,40.2],[36,32],[87,32],[87,-82]];
export const inWall=(a,b)=>{let c=false;for(let i=0,j=RING.length-1;i<RING.length;j=i++){const[p,q]=RING[i],[r,s]=RING[j];if((q>b)!==(s>b)&&a<(r-p)*(b-q)/(s-q)+p)c=!c}return c};
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const toWall=(a,b)=>dl(RING,a,b);
export const inZone=(x,z,e=0)=>{const[a,b]=of(x,z);if(Math.abs(a)>90+e||b<-85-e||b>43+e)return false;return inWall(a,b)||toWall(a,b)<e};
// swept yards [a0,b0,a1,b1]
export const YARD=[[-15.4,-15.4,15.4,15.4],[-85,-24.4,-50.6,33],[42.6,-77.4,79.4,-52.6],[60,-46,86,-37],[48,-30,70,-8],[-73,-36,-59,-27]];
export const WAY=[[87,-44],[70,-45],[56,-46.5],[40,-48.5],[22,-50],[8,-50.4],[2.4,-49.4],[0,-46.6]];
export const LANE=[[[66,-44],[61,-36],[50,-30],[44,-10],[42,-1],[38,0],[31,0],[17,0]],[[78,-44],[78,-38]],[[61,-46],[61,-50]],[[24,-50],[24,-59]],[[8,-50.6],[-14,-52.4],[-30,-54]],[[-30,-55],[-45,-50],[-60,-46.5],[-66,-48],[-66,-34]],[[-60,-46.5],[-60,-25]],[[-17,0],[-36,0],[-48,0],[-56,0]],[[0,17],[0,36]],[[-56,5],[-60,12],[-60,25],[-56,31],[-54.4,37]],[[-28,17],[-28,2]],[[2,-46],[4,-30],[1,-17]]];
export const onLane=(a,b,e=0)=>LANE.some(P=>dl(P,a,b)<1.2+e);
export const inYard=(a,b,e=0)=>YARD.some(([p,q,r,s])=>a>p-e&&a<r+e&&b>q-e&&b<s+e);
export const oldSj=(k,x,z)=>{if(k!==1)return false;const[a,b]=of(x,z);return Math.abs(a)<95&&b>-90&&b<48};
// ground under single houses [a,b,half length,half depth]; the level is that of the hill there
const PAD=[[24,-62,6.4,3.4],[78,-31,5,3.4],[60,-22,7,4],[46,-26,3,6.4],[-30,-60,6.4,3],[-66,-40,5.6,4]];
export function altar(){const W=D.W;
  {const p=W.places.find(p=>p.id==='sajik');[p.x,p.z]=at(0,0);p.t='Twin square altars, to the gods of earth and harvest. "Jongmyo and Sajik" together meant the state itself. The two altars and their walls stand where they are shown; the houses round them are placed after descriptions of a drawing of 1783.';
   const g=W.buildings.find(b=>b.n==='삼문'&&Math.hypot(b.x+1328,b.z+601)<9);if(g){[g.x,g.z]=at(87,-44);g.r=G.r+PI/2;g.y=null}}
  const m=(a,b,hw,hd)=>{let s=0;for(const u of[-1,0,1])for(const v of[-1,0,1])s+=terrainH(...at(a+u*hw,b+v*hd));return s/9},p=(a,b,hw,hd,y,e)=>pad(...at(a,b),hw*2,hd*2,G.r,y,e);
  const lv=PAD.map(q=>m(...q));
  p(-3,-4.5,35.5,42.5,L.a,6);p(-66.5,2,16.5,28,L.k,7);p(61,-65,20,14,L.y,7);p(87,-44,5,7,L.g,8);p(101,-46,4,8,L.g-.3,8);PAD.forEach((q,i)=>p(...q,lv[i],4));p(39.7,0,1.6,4.4,50.85,2);
  // the main road ends in front of the gate
  const r=W.roads.find(r=>/^사직로 /.test(r.n));if(r)r.p.push(...at(98,-53),...at(94.6,-45));
  const d=W.dams.find(d=>{if(d.k!==1)return false;let x=0,z=0,n=d.p.length/2;for(let i=0;i<n;i++){x+=d.p[i*2]/n;z+=d.p[i*2+1]/n}return Math.hypot(x+1352,z+625)<60});if(d){d.h=2.1;d.p=[[87,-39],...[...RING.slice(0,-1)].reverse(),[87,-49]].flatMap(q=>at(...q))}
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10;if(Math.abs(x-G.x)<150&&Math.abs(z-G.z)<150&&inZone(x,z,[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9][h[3]]*.55)){h[0]=9e5;h[1]=9e5}}
  const px=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  // inside the precinct the ground is grass under old pines, swept bare only where people work and walk
  const n=D.sN,i0=((G.x-W.x0)/2)|0,j0=((G.z-W.z0)/2)|0;for(let j=j0-70;j<=j0+70;j++)for(let i=i0-70;i<=i0+70;i++){const[a,b]=of(W.x0+i*2+1,W.z0+j*2+1);if(inWall(a,b))D.built[j*n+i]=inYard(a,b)?200:12}
  D.turf=(x,z)=>{if(Math.abs(x-G.x)>125||Math.abs(z-G.z)>125)return false;const[a,b]=of(x,z);return inWall(a,b)&&!inYard(a,b,.3)&&!onLane(a,b)};
  const area=(c,P)=>{c.beginPath();P.forEach((q,i)=>{const[x,z]=at(...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()};
  D.sweep=c=>{sweep?.(c);c.save();c.globalCompositeOperation='multiply';c.fillStyle='rgb(120,14,255)';area(c,RING);c.globalCompositeOperation='lighter';c.fillStyle='rgb(0,0,92)';area(c,RING);c.globalCompositeOperation='source-over';c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.8)';for(const P of LANE)px(c,P.map(q=>at(...q)),2.6);px(c,WAY.map(q=>at(...q)),5);c.strokeStyle='rgba(255,60,0,.9)';px(c,[[89,-44],[99,-45]].map(q=>at(...q)),11);
    c.fillStyle='rgba(255,60,0,.75)';for(const[a,b,u,v]of YARD)area(c,[[a+2,b+2],[u-2,b+2],[u-2,v-2],[a+2,v-2]]);c.restore()}}
export const sP=(k,i=0)=>{const p=plan().filter(p=>p.k===k)[i];return[p.x,p.z,p.r]};
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2},TG={S:'a',E:'b',N:'c',W:'d'},h=(a,b)=>terrainH(...at(a,b));
  const a=(k,x,z,f,y,o)=>{const[u,v]=at(x,z);P.push({k,x:u,z:v,r:G.r+Q[f],t:TG[f],y:y??h(x,z)+.02,o})};
  // walls: long pieces on level ground, short ones on the slope
  const run=(x0,z0,x1,z1,w='w',yy)=>{const D_=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];if(D_<.5)return;const st=yy==null&&(()=>{let s=0;for(let t=0;t<D_;t+=5){const g=e=>h(x0+(x1-x0)*Math.min(1,e/D_),z0+(z1-z0)*Math.min(1,e/D_));s=Math.max(s,Math.abs(g(t+5)-g(t)))}return s>.28})();let l=D_;while(l>.3){const n=l>7.5&&!st?10:l>2.6?5:2.5;q.push(n);l-=n}const over=(q.reduce((s,n)=>s+n,0)-D_)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=q.length>1?Math.min(D_-n/2+.02,t+n/2):D_/2;t+=n-over;const x=x0+(x1-x0)*m/D_,z=z0+(z1-z0)*m/D_;a(w+(n===2.5?2:n),x,z,ew?'S':'E',yy)}};
  const row=(x,z,ks,e0=1,e1=1)=>{if(e0)a('rf',x,z,'W');ks.forEach((k,i)=>a(k,x+3.6+i*7.2,z,k==='rg'?'S':'N',L.y));if(e1)a('rf',x+7.2*ks.length,z,'E',L.y)};
  // the two altars, Soil to the east and Grain to the west
  const A=L.a+.02;a('als',7,0,'S',A,'사직단');a('alg',-7,0,'S',A);
  // low inner wall with four red gates
  const I=15.7;for(const s of[-1,1]){a('hsa',0,s*I,s<0?'N':'S',A);a('hsa',s*I,0,s<0?'W':'E',A);for(const t of[-1,1]){run(t*1.6,s*I,t*(I+.2),s*I,'v',A);run(s*I,t*1.6,s*I,t*(I+.2),'v',A)}}
  // outer wall; the north gate, by which the spirits come in, has three bays
  a('hsc',0,-45.2,'N',A);a('hsb',0,36.9,'S',A);a('hsb',31.2,0,'E',A);a('hsb',-37.4,0,'W',A);
  run(-4.3,-45.2,-37.4,-45.2,'w',A);run(4.3,-45.2,31.2,-45.2,'w',A);run(-1.65,36.9,-37.4,36.9,'w',A);run(1.65,36.9,31.2,36.9,'w',A);for(const x of[-37.4,31.2]){run(x,-1.65,x,-45.2,'w',A);run(x,1.65,x,36.9,'w',A)}
  a('est',34.4,0,'E',A);a('wst',-47.9,0,'E',L.k+.02);
  a('pwi',5,-29,'S',A);a('yeg',-21,-28,'S',A);a('sgd',-21,-23,'S',A);a('sns',-28,24,'N',A);
  // west yard: where the offerings were made ready
  const K=L.k+.02;run(-50,-24.9,-50,-1.65,'w',K);a('hym',-50,0,'E',K);run(-50,1.35,-50,33.5,'w');run(-86,-24.9,-61.4,-24.9);a('hym',-60,-24.9,'S');run(-58.6,-24.9,-50,-24.9);
  a('jsc',-76.4,3,'E',K);a('jgi',-68,-18,'S',K);a('jmg',-68,24,'N',K);a('jgu',-55.4,20,'W',K);a('wel',-56,-14.6,'S',K);a('cmd',-59.4,8,'E',K);a('jng',-80.4,-17,'S',K);a('wod',-79,16.6,'S',K);
  a('jsj',-66,-40,'S');a('sbb',-30,-60,'S');
  // north-east: the hall of incense and the rooms of the officers
  const Y=L.y+.02;a('ahc',61,-67,'S',Y);a('jce',76,-64.6,'W',Y);a('jce',46,-64.6,'E',Y);run(42,-78,80,-78,'w',Y);run(42,-78,42,-52.6,'w',Y);run(80,-78,80,-52.6,'w',Y);row(46.6,-50.5,['rb','rg','rc','rb']);a('w5',44.1,-52.4,'S',Y);a('w5',77.9,-52.4,'S',Y);
  a('cjg',24,-62,'S');
  // by the main gate
  a('mng',87,-44,'E',L.g+.02,'삼문');a('hma',95.4,-37.6,'E');a('bjs',78,-31,'N');a('agc',60,-22,'N');a('agg',46,-26,'E');
  // the precinct wall
  run(87,-49.7,87,-82);run(87,-38.3,87,32);run(87,-82,-86,-82);run(-86,-82,-86,33.5);run(-86,33.5,-55.8,33.5);a('hym',-54.4,33.5,'S');run(-53,33.5,-41,33.5);run(-41,33.5,-41,40.2);run(-41,40.2,36,40.2);run(36,40.2,36,32);run(36,32,87,32);
  a('opn',50,10,'S');return P}
