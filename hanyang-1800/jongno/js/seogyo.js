// The road to the west in early summer 1800, outside Donuimun: the office of the governor of Gyeonggi with its horse office and guest hall, the shops along the road to Uiju, the West Pond with Cheonyeonjeong and the camp, Yeongeunmun and Mohwagwan.
// Recorded or drawn: the parts of the office and how they lie to each other (screen "Gyeonggi gamyeongdo"), the two shops with writing on their walls, the size of the pond, pavilion, gate and hall. The roads, the stream and the pond stand where the plan of 1912 shows them.
// Guessed: all measures of the houses, the order of the shops, the camp's plan, the archery ground.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,E_=PI/2;
// frames, second axis toward the front. g office, b guest hall, k horse office, j clerks across the road, p West Pond and camp (long axis first), y Yeongeunmun, h Mohwagwan and its ground
export const F={g:fr(-1474,372,.7407),p:fr(-1762.4,158.5,-.875),y:fr(-2020,-222,3.858),h:fr(-2165,-330,2.157)};
F.x=F.h;F.b=fr(...F.g.to(75,25),.7407);F.k=fr(...F.g.to(72,112),.7407+PI);F.j=fr(...F.g.to(-76,-16),.7407+E_);
export const at=(f,a,b)=>F[f].to(a,b);
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
// the great road: gate, along the wall, over Gyeonggyo, past the office, over the stream twice, through Yeongeunmun
export const U=[[-1329,170],[-1342,178],[-1344,198],[-1334,230],[-1326,285],[-1342,325],[-1388,382],[-1403,386],[-1418,398],[-1455,452],[-1515,395],[-1562,335],[-1600,285],[-1645,200],[-1703,115],[-1761,31],[-1779,15],[-1800,-22],[-1842,-82],[-1890,-128],[-1904,-138],[-1960,-180],[-2020,-222],[-2060,-300],[-2123,-395]];
const OLDU=[[-1329,170],[-1340,177],[-1408,148],[-1447,132],[-1490,110],[-1537,84],[-1594,50],[-1654,11],[-1719,-32],[-1793,-84],[-1871,-140],[-1940,-197],[-2010,-263],[-2067,-325],[-2123,-395]],X_=[-1455,452];
const OLDM=[[-1329,170],[-1340,177],[-1406,271],[-1446,324],[-1491,388],[-1538,457]],MAPO=[X_,[-1538,457],[-1594,542]];
const line=P=>{const s=[0];for(let i=1;i<P.length;i++)s.push(s[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const l=s[s.length-1];return{l,s,of(x,z){let r=[0,0,1e9];for(let i=1;i<P.length;i++){const[a,b]=P[i-1],L=s[i]-s[i-1],u=(P[i][0]-a)/L,v=(P[i][1]-b)/L,t=clamp((x-a)*u+(z-b)*v,0,L),d=Math.hypot(x-a-u*t,z-b-v*t);if(d<r[2])r=[s[i-1]+t,(x-a-u*t)*-v+(z-b-v*t)*u,d]}return r},at(g,d){g=clamp(g,0,l);let i=1;while(i<P.length-1&&s[i]<=g)i++;const L=s[i]-s[i-1],u=(P[i][0]-P[i-1][0])/L,v=(P[i][1]-P[i-1][1])/L;return[P[i-1][0]+u*(g-s[i-1])-v*d,P[i-1][1]+v*(g-s[i-1])+u*d,Math.atan2(-v,u)]}}}; // third: direction out to the side of positive d
const LU=line(U),LO=line(OLDU),LM=line(OLDM),LN=line([...U.slice(0,U.indexOf(X_)>0?0:10),MAPO[1]]),SC=LU.s[9];
export const road=(s,d)=>LU.at(SC+s,d); // s: metres from the crossing before the office, toward the west. d: to the side, the office side positive
export const ofRoad=(x,z)=>{const q=LU.of(x,z);return[q[0]-SC,q[1],q[2]]};
const strip=(s0,s1,d0,d1)=>{const A=[],B=[];for(let i=0,n=Math.ceil(Math.abs(s1-s0)/8);i<=n;i++){const s=lerp(s0,s1,i/n);A.push(road(s,d0).slice(0,2));B.unshift(road(s,d1).slice(0,2))}return[...A,...B]};
export const PLOT={g:R4(-31,-56,30,54),b:R4(-23,-25,23,24.6),k:R4(-28.6,-29,28.6,29.6),j:R4(-22.4,-17,22.4,17),p:[[-65,-43],[65,-43],[65,43.6],[6,43.6],[6,86],[-65,86]],y:R4(-9,-7,9,7),h:R4(-28,-32,28,16),x:R4(34,14,150,58)};
const PW={w:strip(20,206,-6.2,-19),e:strip(131,206,6.2,17),q:strip(-78,-10,-6.2,-18),r:strip(-134,-94,-6.2,-10.6)},BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(f,...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
const L_=(f,...P)=>P.map(q=>at(f,...q));
export const LANE=[[L_('g',[-43,44],[-31,44]),6],[L_('g',[75,49],[75,60]),5],[L_('g',[72,66],[72,83]),5],[L_('g',[-59,-16],[-48,-16]),5],[L_('p',[-74,-72],[-71,-49],[-70,40],[-68,60],[-63,60]),3.6],[L_('p',[74,-68],[71,-49],[70,47],[30,48.4],[10,60],[5,60]),3.6],[L_('p',[-71,-46.6],[71,-46.6]),3.6],[L_('h',[0,68],[0,15]),6.4]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
export const box=(x,z)=>x>-2320&&x<-1290&&z>-520&&z<1060&&(!!inPlot(x,z,12)||onLane(x,z,3));
const NEAR=(x,z)=>x>-2320&&x<-1290&&z>-520&&z<1060;
// ---- the stream: from below the houses of Mohwagwan past the pond, under Gyeonggyo and south
const BED=[[-1915.9,-171.3],[-1908.2,-159.9],[-1905.2,-148.9],[-1907.6,-140.7],[-1910,-132.5],[-1905.5,-123.1],[-1896.6,-114.9],[-1883.8,-104.2],[-1867.7,-78.9],[-1851.6,-53.6],[-1835.4,-28.3],[-1803,12],[-1761,-7],[-1698,-15],[-1674,3],[-1677,80],[-1649,143],[-1600,192],[-1555,238],[-1520,276],[-1484,304],[-1446,340],[-1403,386],[-1391,418],[-1355,455],[-1332,500],[-1330,540],[-1330,610],[-1338,680],[-1350,712],[-1372,790],[-1400,870],[-1420,950]];
let RUN=null;const water=(x,z,e)=>RUN&&seg(RUN,x,z)<4.5+e;
// the ground before the main gate of the office is kept free
const fore=(x,z)=>{const[a,b]=F.g.of(x,z);return a>-46&&a<-28&&b>37&&b<52};
export const taken=(x,z)=>NEAR(x,z)&&(fore(x,z)||!!inPlot(x,z,.4)||onLane(x,z,.4)||!!water(x,z,.8));
// bridges of this district: x, z, turn along the road
export const BRI=[];
export const deck=(x,z)=>{for(const b of BRI){const c=Math.cos(b.r),s=Math.sin(b.r),u=(x-b.x)*c-(z-b.z)*s,v=(x-b.x)*s+(z-b.z)*c;if(Math.abs(u)<5.6&&Math.abs(v)<4.6)return b.y+.35*(1-(u/5.6)**2)}return null};
export const lift=(x,z)=>NEAR(x,z)?deck(x,z)??(inPlot(x,z,9)||LU.of(x,z)[2]<12?terrainH(x,z):null):null;
// what stood or walked along the older lines of the two roads goes with them. Gives [x, z, turn], false for "left out", null for "stays"
export const move=(x,z)=>{if(!NEAR(x,z)||z>470)return null;const a=LO.of(x,z),b=LM.of(x,z),ok=(q,L)=>q[2]<20&&q[0]>.5&&q[0]<L.l-.5;const A=ok(a,LO),B=ok(b,LM);if(!A&&!B)return null;if(A&&(!B||a[2]<=b[2])){const g=a[0]/LO.l*LU.l,p=LU.at(g,a[1]),o=LO.at(a[0],0);return[p[0],p[1],p[2]-o[2],0]}const g=b[0]/LM.l*LN.l,p=LN.at(g,b[1]),o=LM.at(b[0],0);return[p[0],p[1],p[2]-o[2],g<SC+14?1:0]};
export const LV={g:43.6,b:44.4,k:44.2,j:43.7,p:46.3,y:54.6,h:58.7};
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export function seogyo(){const W=D.W,R=W.roads,HS=D.houses.filter(h=>NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  // ---- the roads
  const uj=R.find(r=>/^의주로/.test(r.n||'')&&r.w===12),mp=R.find(r=>/^마포로/.test(r.n||'')),ch=R.find(r=>/^칠패길/.test(r.n||'')),cutAt=(p,q)=>{let i=0,b=1e9;for(let k=0;k<p.length;k+=2){const d=Math.hypot(p[k]-q[0],p[k+1]-q[1]);if(d<b){b=d;i=k}}return p.slice(i+2)};
  uj.p=[...U.flat(),...cutAt(uj.p,U.at(-1))];mp.p=[...MAPO.flat(),...cutAt(mp.p,MAPO.at(-1))];ch.p=[...ch.p.slice(0,-2),-1420,540,...X_];
  // ---- the stream: its bed falls evenly, the banks follow the ground
  const s=W.streams.find(s=>/^만초천/.test(s.n||'')),N=s.w.length;let j0=0,k0=0;{let b=1e9,c=1e9;for(let i=0;i<N;i++){const x=s.p[i*2],z=s.p[i*2+1],d=Math.hypot(x+1925.2,z+183.9),e=Math.hypot(x+1435,z-1045);if(d<b){b=d;j0=i}if(e<c){c=e;k0=i}}}
  const old=[];for(let i=j0-1;i<=k0+1;i++)old.push([s.p[i*2],s.p[i*2+1]]);
  const C=[[s.p[j0*2-2],s.p[j0*2-1]],[s.p[j0*2],s.p[j0*2+1]],...BED,[s.p[k0*2],s.p[k0*2+1]],[s.p[k0*2+2],s.p[k0*2+3]]],q=[],cp=i=>C[clamp(i,0,C.length-1)];for(let i=1;i<C.length-2;i++){const[a,b,c,d]=[cp(i-1),cp(i),cp(i+1),cp(i+2)],n=Math.max(1,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/4));for(let e=0;e<n;e++){const t=e/n;q.push([0,1].map(v=>.5*(2*b[v]+(c[v]-a[v])*t+(2*a[v]-5*b[v]+4*c[v]-d[v])*t*t+(3*b[v]-a[v]-3*c[v]+d[v])*t*t*t)))}}
  RUN=q;
  // ---- level ground for the plots
  for(const[f,a,b,w,d,m]of[['g',-.5,-1,62,112,7],['b',0,0,47,51,6],['k',0,0,58,60,7],['j',0,0,46,35,6],['p',0,0,134,92,15],['p',-29.5,62,74,50,13],['y',0,0,22,18,9],['h',0,-8,60,50,12]])pad(...at(f,a,b),w,d,F[f].r,LV[f],m);
  s.p.splice(j0*2,(k0-j0)*2,...q.flat());s.w.splice(j0,k0-j0,...q.map(()=>9));
  {const M=s.w.length,g=[...s.g.slice(0,j0),...q.map(p=>terrainH(...p)),...s.g.slice(k0)],bed=[];let y=1e9;for(let i=0;i<M;i++){if(i<j0){bed.push(g[i]-s.d);y=bed[i];continue}y=Math.min(y,i<j0+q.length?g[i]-1.25:g[i]-s.d);bed.push(y)}
    const sm=(A,i,r)=>{let t=0,n=0;for(let k=-r;k<=r;k++){const v=A[clamp(i+k,0,M-1)];t+=v;n++}return t/n},e=j0+q.length+140,B=bed.map((v,i)=>i<j0||i>e?v:sm(bed,i,Math.min(12,i-j0,e-i)));let low=1e9;for(let i=0;i<M;i++){low=Math.min(low,B[i]);B[i]=low}
    s.g=g.map((v,i)=>i<j0||i>=j0+q.length?v:Math.max(sm(g,i,2),B[i]+1));s.dd=s.g.map((v,i)=>v-B[i])}
  // ---- bridges: three of stone in the great road, a plain one in the road to Chilpae, planks for the lanes
  W.bridges=W.bridges.filter(b=>!(old.some(o=>Math.hypot(o[0]-b.x,o[1]-b.z)<9&&b.z<1040)||Math.hypot(b.x+1926.7,b.z+185.9)<4));
  const cross=(P)=>{const r=[],S=[];for(let i=Math.max(0,j0-60);i<j0+q.length+2;i++)S.push([s.p[i*2],s.p[i*2+1],s.g[i]]);for(let i=1;i<P.length;i++)for(let k=1;k<S.length;k++){const[a,b]=P[i-1],[c,d]=P[i],[e,f,g0]=S[k-1],[g,h]=S[k],D_=(c-a)*(h-f)-(d-b)*(g-e);if(Math.abs(D_)<1e-6)continue;const t=((e-a)*(h-f)-(f-b)*(g-e))/D_,u=((e-a)*(d-b)-(f-b)*(c-a))/D_;if(t>=0&&t<1&&u>=0&&u<1)r.push({x:a+(c-a)*t,z:b+(d-b)*t,r:Math.atan2(b-d,c-a),g:g0,i:P[i-1],k})}return r};
  BRI.length=0;for(const c of cross(U)){const y=terrainH(c.x,c.z);if(BRI.some(b=>Math.hypot(b.x-c.x,b.z-c.z)<12))continue;BRI.push({x:c.x,z:c.z,r:c.r,y:c.g+.02});W.bridges.push({n:'',ko:BRI.length===1?'경교':'',x:c.x,z:c.z,r:c.r,W:9,L:12.5,y:c.g+.05,wro:1})}
  // ---- lanes drawn from modern streets stop at the walls and, where no bridge is laid, at the water
  const was=[OLDU,OLDM];for(const r of[...R]){if(r===uj||r===mp)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);if(!P.some(a=>NEAR(...a)))continue;
    if(r!==ch){const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
      const bad=Q.map(a=>NEAR(a[0],a[1])&&(!!inPlot(a[0],a[1],r.w/2+.8)||LU.of(a[0],a[1])[2]<3));if(bad.includes(true)){const run=[];let c=null;Q.forEach((a,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(a)});let o=null;Q.forEach((a,i)=>{if(!bad[i]||LU.of(a[0],a[1])[2]<9){if(o)o.push(a);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(a)});
        const keep=run.map(L=>L.filter((a,i)=>i===0||i===L.length-1||a[2]||a.length<3).map(a=>[a[0],a[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}}}
  for(const r of[...R]){if(r===uj)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);if(!P.some(a=>NEAR(...a)))continue;for(const c of cross(P)){if(W.bridges.some(b=>Math.hypot(b.x-c.x,b.z-c.z)<(r===ch?12:7)))continue;W.bridges.push({n:'',x:c.x,z:c.z,r:c.r,W:r===ch?6.8:2.2,L:12.5,y:c.g+.05})}}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  // ---- houses: those on the roadsides go with their road, the rest make room; empty strips are filled by the ones that had to go
  const lost=[],free=(h,x,z,r,skip)=>!HS.some(o=>o!==h&&o!==skip&&o[0]<8e5&&Math.abs(o[0]/10-x)<20&&Math.abs(o[1]/10-z)<20&&Math.hypot(o[0]/10-x,o[1]/10-z)<(r+HR[o[3]])*.45),ok=(x,z,r)=>!inPlot(x,z,r*.52+.6)&&!onLane(x,z,r*.45)&&LU.of(x,z)[2]>6.4+r*.46&&seg(MAPO,x,z)>4.8+r*.46&&!water(x,z,r*.5+1.6);
  const mv=[];for(const h of HS){const x=h[0]/10,z=h[1]/10,m=move(x,z);if(m&&!m[3]){const q=LU.of(m[0],m[1]),w=6.8+HR[h[3]]*.47,d=q[2]<w?(q[1]<0?-w:w):q[1],p=LU.at(q[0],d);h[0]=p[0]*10;h[1]=p[1]*10;h[2]+=m[2]*1000;mv.push(h)}}
  for(const h of HS){const x=h[0]/10,z=h[1]/10,r=HR[h[3]];if(!ok(x,z,r)||mv.includes(h)&&!free(h,x,z,r)){lost.push(h);h[0]=h[1]=9e5}}
  for(const h of HS)if(h[0]<8e5&&!mv.includes(h)&&mv.some(o=>o[0]<8e5&&Math.hypot(o[0]-h[0],o[1]-h[1])<(HR[o[3]]+HR[h[3]])*4.2)){lost.push(h);h[0]=h[1]=9e5}
  {const spots=[],G=(L,ds)=>{for(let g=10;g<L.l-8;g+=11)for(const d of ds)spots.push([...L.at(g+(d>0?4:0),d)])};G(LO,[-13,0,13]);G(LM,[-12,0,12]);G(line(old),[0]);for(let a=-46;a<50;a+=12)for(let b=-34;b<40;b+=12)spots.push([-1429+b,411+a,(a*7+b)%2*.4]);G(LU,[-14,14,-26,26]);G(line(MAPO),[-12,12]);
    for(const[x,z,r]of spots){if(!lost.length)break;const i=lost.findIndex(h=>ok(x,z,HR[h[3]])&&free(h,x,z,HR[h[3]]));if(i<0)continue;const h=lost.splice(i,1)[0];h[0]=Math.round(x*10);h[1]=Math.round(z*10);h[2]=Math.round((r+(z*13%7>3?0:PI/2)+(x*17%5-2)*.05)*1000)}}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]=Math.round(terrainH(h[0]/10,h[1]/10)*100)+(h[4]-Math.round(y*100));
  D.left=lost.length;
  // ---- the simple buildings of the first version stand where the new ones do, for views from afar
  const mvb=(re,f,a,b,d=0)=>{const o=W.buildings.find(o=>re.test(o.n||''));if(o){const[x,z]=at(f,a,b);Object.assign(o,{x,z,r:F[f].r+d,y:LV[f]})}};
  W.buildings=W.buildings.filter(b=>!/^경기감영 (행랑|동각|서각)/.test(b.n||'')&&!(b.n==='협문'&&Math.hypot(b.x+2111.9,b.z+371.2)<3));mvb(/^경기감영$/,'g',-26.6,44,-E_);mvb(/^경기감영 대청/,'g',-4,-10);mvb(/^경기감영 내아/,'g',19.5,-28);mvb(/^경기감영 중문/,'g',-4,30);mvb(/^모화관$/,'h',0,0);
  // the walls of the first version: those of the office go with it (they are hidden when the detailed office shows), those of Mohwagwan are left out, for the screen shows none
  {const near=(d,x0,x1,z0,z1)=>{for(let i=0;i<d.p.length;i+=2)if(d.p[i]<x0||d.p[i]>x1||d.p[i+1]<z0||d.p[i+1]>z1)return false;return d.k===1};W.dams=W.dams.filter(d=>!near(d,-1475,-1384,352,470)&&!near(d,-2170,-2100,-415,-340));const p=[];for(const q of[[-28,51],[-28,-53],[28,-53],[28,51],[-28,51]])p.push(...at('g',...q));W.dams.push({k:1,h:2.3,p,wr:1})}
  const cg=(Array.isArray(W.compounds)?W.compounds:Object.values(W.compounds)).find(c=>c.id==='gyeonggi');if(cg)Object.assign(cg,{x:F.g.x,z:F.g.z,w:56,d:106,r:F.g.r});
  const P=(id,f,a,b,o={})=>{const p=W.places.find(p=>p.id===id),[x,z]=at(f,a,b);if(p)Object.assign(p,{x,z,...o});else W.places.push({id,x,z,...o})};
  P('gyeonggi','g',0,8,{t:'From here the governor runs the province round the capital. The office stood outside the west gate for most of the later dynasty. A folding screen of the nineteenth century shows it house by house, together with the road, the shops and the crowd before its gate; the buildings here follow that picture, their measures are ours.'});
  P('yeongeun','y',0,0,{t:'The gate at which the king received the envoys of the emperor of China. Two pillars of wood on tall stone feet carry one blue roof. It was built in 1537 and named in 1539; the board was written by the envoy Zhu Zhifan in 1606. It was pulled down in the 1890s; the two stones still stand beside Independence Gate, which was moved a short way in 1979.'});
  P('mohwa','h',0,6,{t:'The hall where the court met the envoys of China and saw them off. In other years it served for examinations of soldiers, for drill and for prayers for rain. Its size is not recorded in what we read; five bays are our guess.'});
  P('seoji','p',0,-44,{ko:'서지와 천연정',hj:'西池 天然亭',en:'West Pond and Cheonyeonjeong',cat:'civic',c:'S',t:'The largest lotus pond of the capital, dug early in the dynasty beside the inn Banseongbang; its first size is recorded as about 119 by 94 metres. People came at dawn to hear the lotus open. The pavilion on its bank was built in 1793. The plan of 1912 shows a narrower pond than the record; ours is 118 by 78.'});
  P('jungyeong','p',-29,66,{ko:'경기 중영',hj:'京畿 中營',en:'Camp of the governor’s troops',cat:'fort',c:'I',t:'Beside the pond lay a camp of the governor’s soldiers. The screen shows a hall on a stone base, two rows of men in blue, dark tents and small red gates. The plan here is a guess.'});
  P('gyeonggyo','g',42.6,58.4,{ko:'경교',hj:'京橋',en:'Gyeonggyo',cat:'bridge',c:'S',t:'The bridge that carries the road from the west gate over the Mancho stream to the governor’s office. Its look is not recorded; this one follows the plain stone bridges of the city.'});
  // ---- colour of the ground, and the channel on the map
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.stroke()},fl=(c,L)=>{c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.closePath();c.fill()},sweep=D.sweep,dig=D.dig;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach((o,i)=>px(c,o.map(a=>[a[0],a[1]]),i<2?13:6.4));c.globalCompositeOperation='source-over';
    for(const[f,k]of[['g',.8],['b',.66],['k',.8],['j',.78],['w',.85],['e',.8],['q',.82],['r',.7],['y',.5],['h',.42],['x',.45]]){c.fillStyle=`rgba(255,60,0,${k})`;fl(c,PW[f])}c.fillStyle='rgba(255,60,0,.72)';fl(c,L_('p',[-62,45],[3,45],[3,84],[-62,84]));c.fillStyle='rgba(255,60,0,.4)';fl(c,L_('h',[-40,12],[40,12],[36,66],[-36,66]));
    c.strokeStyle='rgba(255,60,0,.9)';px(c,U,12);px(c,MAPO,9);px(c,[[-1374,650],[-1420,540],X_],9);for(const[P,w]of LANE)px(c,P,w);c.restore()};
  const nw=[];for(let i=j0-2;i<j0+q.length+2;i++)nw.push([s.p[i*2],s.p[i*2+1]]);RUN=nw;
  D.dig=c=>{dig?.(c);c.save();c.lineCap='butt';c.lineJoin='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';px(c,old,17);c.globalCompositeOperation='lighten';c.lineCap='round';c.strokeStyle='rgb(0,255,0)';px(c,nw,11.6);c.restore()};(D.digs||(D.digs=[])).push([-2000,-200],[-1900,600]);
  const open=D.open;D.open=(x,z)=>open?.(x,z)||NEAR(x,z)&&(!!inPlot(x,z,1)||onLane(x,z,.4)||LU.of(x,z)[2]<6.6||seg(MAPO,x,z)<5||!!water(x,z,.8))}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','w10 w5 w2 ra rb rc rh rf sta gto ogg dsc nca smh wel prv cmd arm flg tgt'],['L_','lou lob lof'],['N_','hsa hsb hsc hse hst hha hhb hhc psn stk oxa oxb pny dga jig crt gsp ldd sgt'],['Na_','hsg']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Wr_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='g';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4],Y=()=>LV[f];
  const put=(k,u,v,r,o={})=>P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z);put(k,u,v,F[f].r+(Q[d]??d),{Y:Y(),...o})};
  const run=(x0,z0,x1,z1,k='w',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:7.2,row=(x,z,ux,uz,d,ks,e0=1,e1=1)=>{const fw=Math.atan2(-uz,ux);if(e0)a(two.test(ks[0])?'lof':'rf',x,z,fw+PI);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d);t+=l}if(e1)a(two.test(ks.at(-1))?'lof':'rf',x+ux*t,z+uz*t,fw)};
  const ring=(w,d,x0,x1,g=[[],[],[]],n=d)=>{run(x1,d,w,d);run(x0,d,-w,d);run(w,d,w,-n,'w',g[0]);run(w,-n,-w,-n,'w',g[1]);run(-w,-n,-w,d,'w',g[2])};
  // ---- the governor's office: main gate at the south-west corner, three gates one behind the other, the hall, the pond
  f='g';a('pjm',-26.6,44,'W',{o:'경기감영'});row(-19,49.4,1,0,'N',['rb','sta','ra','rb','rc','rh']);run(-19,52,-27,52);run(22.4,52,28,52);run(28,52,28,-54);run(28,-54,-27,-54);run(-27,-54,-27,36.6);
  run(-27,30,-9.3,30);run(1.3,30,28,30);a('sam',-4,30,'S',{o:'경기감영 중문'});run(-27,12,-9.3,12);run(1.3,12,28,12);a('sam',-4,12,'S',{o:'경기감영 내삼문'});a('dsc',-20.4,21,'E',{o:'경기감영 도사청'});a('nca',20.6,21,'W',{o:'경기감영 영리청'});a('smh',14,39.4,'S',{o:'경기감영 장교청'});
  a('shd',-4,-10,'S',{o:'선화당'});a('arm',-13,6.6,'S');a('arm',5,6.6,'S');a('flg',-9.6,-1.2,'S');a('flg',1.6,-1.2,'S');run(-18,12,-18,-54,'w',[[17,1.9],[46,1.9]]);run(11,12,11,-54,'w',[[9,1.9],[37,1.9]]);a('ogg',-18,-5,'E');a('ogg',-18,-34,'E');a('ogg',11,3,'W');a('ogg',11,-25,'W');
  a('pdo',-4,-35.6,'S');a('pvo',-4,-47,'S',{o:'경기감영 연못 정자'});row(-23.4,9,0,-1,'E',['ra','rb','rc','rb']);run(-27,-38,-18,-38,'w',[[4.5,1.9]]);a('ogg',-22.5,-38,'S');a('sau',-22.5,-46.4,'S',{o:'경기감영 신당'});
  a('gpg',19.6,-1,'S',{o:'관풍각'});run(11,-13,28,-13,'w',[[13.4,1.9]]);a('ogg',24.4,-13,'S');a('dsc',19.6,-27,'S',{o:'경기감영 내아'});a('prv',25,-35,'W');run(11,-39,28,-39,'w',[[8.5,1.9]]);a('ogg',19.5,-39,'S');a('sau',19.5,-46.4,'S',{o:'경기감영 사우'});a('wel',24.6,39,'S');a('wel',-10,20,'S');
  a('pny',-12,45,'W');a('pny',-9,45.2,'W');a('crt',2,41,.4);a('jig',-6,45.4,.6);a('stk',23,45.6,'S');
  // ---- the guest hall
  f='b';a('sam',0,22,'S',{o:'빈관'});row(5.4,22,1,0,'N',['ra','rb'],0);row(-5.4,22,-1,0,'N',['rb','rc'],0);ring(22.2,24,-20.2,20.2);a('sam',0,1.6,'S',{o:'빈관 중문'});run(-22.2,1.6,-15,1.6);run(15,1.6,22.2,1.6);a('ban',0,-12.6,'S',{o:'빈관 대청'});row(-19,17,0,-1,'E',['ra'],1,1);row(19,9.8,0,1,'W',['rb'],1,1);a('wel',-14,-19,'S');
  // ---- the horse office
  f='k';a('gto',0,26.4,'S',{o:'고마청'});row(2.1,26.4,1,0,'N',['ra','sta','sta'],0);row(-2.1,26.4,-1,0,'N',['rb','sta','sta'],0);ring(27.8,28.4,-23.9,23.9);a('dsc',0,-6,'S',{o:'고마청 대청'});row(-24.2,19,0,-1,'E',['sta','sta','sta','sta']);row(24.2,-9.8,0,1,'W',['sta','sta','sta','sta']);row(-21.6,-24.6,1,0,'S',['lou','lob','sta','sta','lob','lou']);
  a('wel',12,10,'S');a('stk',-14.6,-15,'S');a('stk',14.6,-15.4,'S');a('crt',-10,15,'E');for(const[x,z,r]of[[-17,14,'W'],[-17,9.6,'W'],[-17.2,2,'W'],[17,13,'E'],[17.2,6.4,'E'],[17,-1,'E'],[17.1,-6,'E'],[-6.4,8.6,.7],[4.6,12.4,-.5]])a('pny',x,z,r);a('jig',-9,-1,.5);
  // ---- the clerks' house across the road
  f='j';a('gto',0,14.4,'S',{o:'집사청'});row(2.1,14.4,1,0,'N',['ra','rb'],0);row(-2.1,14.4,-1,0,'N',['rc','rb'],0);ring(21.8,16.4,-16.8,16.8);a('dsc',-3,-1.4,'S',{o:'집사청 대청'});row(-18,-13,1,0,'S',['ra','rb','rc','rb','rh']);a('smh',15,-2,'W');a('wel',-15.6,-2,'S');
  // ---- the shops: along the far side of the great road, on the office side beyond the office, and on the way from the gate
  const sh=(k,s,d,o)=>{const[x,z]=road(s,d),[u,v]=road(s,0),w=Math.atan2(u-x,v-z);put(k,x,z,w+(o?.t||0),{o:o?.o,Y:o?.Y})};
  f='w';sh('hst',27,-10.6,{o:'경기감영 앞 주막'});sh('mij',40.4,-12.7,{o:'미전'});sh('hsb',52.6,-10.6);sh('awa',74.6,-8.9);sh('awb',100.4,-8.9);sh('yak',118,-13,{o:'신설약국'});sh('jsn',127.6,-10.4,{o:'짚신전'});sh('hsc',137.8,-10.6);sh('hse',149,-10.6);sh('awb',163,-8.9);sh('hha',176.6,-10.6);sh('hsa',188.4,-10.6);sh('hhc',199.8,-10.6);
  for(const[k,s,d,t]of[['psn',20.4,-8,0],['jig',34,-7.4,.5],['oxa',46.8,-7.6,PI/2],['dga',62,-7.8,.6],['crt',108.6,-9.4,PI/2],['pny',132.4,-7.4,PI/2],['jig',143.6,-7.6,-.4],['psn',171,-8,0],['jig',182.6,-7.4,.3]])sh(k,s,d,{t});
  f='e';sh('hsb',138,10.6);sh('hha',150,10.6);sh('awa',161.6,8.9);sh('hsc',173,10.6);sh('hhb',185,10.6);sh('hhc',197,10.6);sh('oxb',167.4,7.8,{t:PI/2});sh('jig',179.4,7.4,{t:.4});
  f='q';sh('hst',-17,-10.6,{o:'경교 주막'});sh('hsa',-29,-10.6);sh('hhb',-41,-10.6);sh('awa',-53,-8.9);sh('hsc',-65,-10.6);sh('psn',-22.6,-8);sh('crt',-46.6,-9,{t:PI/2});f='r';sh('awa',-101,-8.6);sh('awa',-127,-8.6);
  // ---- bridges
  f='g';BRI.forEach((b,i)=>put('kyo',b.x,b.z,'bcd'.includes(T4(b.r))&&i===0?b.r+PI:T4(b.r)==='d'?b.r+PI:b.r,{Y:b.y,o:i?undefined:'경교'}));
  // ---- the pond, the pavilion, the camp
  f='p';a('swj',0,0,'S',{o:'서지'});a('cyj',-30,40.4,'N',{o:'천연정'});run(-62,52,-62,84,'w',[[8,2.6]]);run(-62,84,4,84);run(4,84,4,52,'w',[[24,2.6]]);run(-62,52,-34.4,52);run(-25.6,52,4,52);a('hsg',-30,52,'N');a('hsg',-62,60,'W');a('hsg',4,60,'E');
  a('cmd',-30,74.4,'N',{o:'경기 중영 대청'});a('dsc',-7,77,'N',{o:'경기 중영 장교청'});for(const x of[-58.4,-52.4,-46.4])a('tnt',x,79.6,'N');a('arm',-50,56,'N');a('arm',-10,56,'N');a('flg',-36,63.6,'N');a('flg',-24,63.6,'N');a('wel',-56.6,70,'S');for(const[x,z]of[[-1,70],[-1.2,66.6]])a('pny',x,z,'E');
  // ---- the envoys' gate and hall, the archery ground
  f='y';a('yem',0,0,'S',{o:'영은문'});f='h';a('mhg',0,0,'S',{o:'모화관'});a('dsc',-1,-22,'S',{o:'모화관 후당'});row(12,-24,1,0,'S',['rb']);a('mst',16.5,11,'S');f='x';for(const b of[24,37,50]){const[u,v]=at('h',143,b);put('tgt',u,v,F.h.r-PI/2,{})}for(const b of[24.6,30.4,36.2]){const[u,v]=at('h',42.4,b);put('bow',u,v,F.h.r+PI/2,{})}
  return P}
// goods for the street scenery (js/str.js): model, x, z, turn
export function goods(){const G=[],g=(k,s,d,t=0,e=0)=>{const[x,z]=road(s,d),[u,v]=road(s,0);G.push([k,x,z,Math.atan2(u-x,v-z)+t])};
  // under the straw awnings: what one could buy at a provincial office's door
  const aw=(s,n,d,L)=>{for(let i=0;i<n;i++)g(L[i%L.length],s+(i-(n-1)/2)*5.05,d<0?d+.1:d-.1)};aw(74.6,2,-8.9,['d_veg2','d_shoe'].map(k=>k==='d_shoe'?'d_grain':k));aw(100.4,3,-8.9,['d_pot','d_grain2','d_fmat']);aw(163,3,-8.9,['d_pars','d_wood','d_rice3']);aw(161.6,2,8.9,['d_pot','d_salt']);aw(-53,2,-8.9,['d_grain2','d_veg2']);aw(-101,2,-8.6,['d_pars','d_grain']);aw(-127,2,-8.6,['d_salt','d_pot']);
  for(const[k,s,d]of[['d_candy',62.2,-7.6],['d_soup',197,8.2],['d_cake',112,7.7],['d_straw',143.6,-8.8],['d_tob',194.4,-8.6],['d_fruit',204,8.4],['d_wine',-72.5,-8.4],['d_dry',131.6,8.4],['d_hat',179,-8.6],['d_nut',-35.4,-8.2]])g(k,s,d);
  for(const[k,s,d,t]of[['s_0',36,-7.2,.3],['s_1',44.8,-7,0],['s_3',56,-7.4,.4],['s_2',122.4,-7.6,.2],['s_4',133,-7.4,0],['s_6',155,-7.4,.5],['s_7',181.6,-7.6,0],['s_5',144.4,7.6,.2],['s_0',155.6,7.6,-.3],['s_6',190.6,7.6,.4],['s_3',-23.4,-7.6,.2],['s_2',-59,-7.4,0],['x_crate',57.6,-9,0],['x_jpot',33,-7,.6],['x_jsak',46.6,-7.2,-.4],['x_jveg',110.4,-7.4,.3],['x_jbas',170,-7.2,.2],['x_ywoo',204.4,-9.4,0],['x_yjar',131.8,-9.6,0],['x_jpot',168,7.4,.4],['x_jsak',-47.4,-7.2,.3],['x_jveg',-94.6,-8,0],['x_ycar',126,8.6,1.4]])g(k,s,d,t);
  let n=0;for(let s=-140;s<560;s+=3.7){const u=(++n*.6180339)%1,w=(n*.4142136)%1;g('l_'+(n%8),s+u*2,(w<.5?-1:1)*(3.4+u*3.4),u*6)}
  return G.filter(q=>!water(q[1],q[2],.6)&&!fore(q[1],q[2])&&!onLane(q[1],q[2],.3))}
