// The great south gate and the market outside it about 1800: where things stand and how the ground lies under them.
import {D,pad,terrainH,clamp} from './core.js';
const PI=Math.PI;
// the gate has never moved: centre and direction are those of the surviving stone base. x runs along the wall, z outwards
export const GATE={x:-677,z:1116,r:-.7453,y:45.3},POND={x:-746,z:1141.5,r:-.187,w:44,d:30,y:44.05};
const at=(o,a,b)=>[o.x+a*Math.cos(o.r)+b*Math.sin(o.r),o.z-a*Math.sin(o.r)+b*Math.cos(o.r)],off=(o,x,z)=>[(x-o.x)*Math.cos(o.r)-(z-o.z)*Math.sin(o.r),(x-o.x)*Math.sin(o.r)+(z-o.z)*Math.cos(o.r)];
export const gt=(a,b)=>at(GATE,a,b),gof=(x,z)=>off(GATE,x,z),pt=(a,b)=>at(POND,a,b),pof=(x,z)=>off(POND,x,z);
// the market road, from the gate towards Seosomun. s runs west along it, v to its north side
const RD=[[-700,1177.6],[-806,1157.6],[-858.4,1145],[-910.1,1129.4],[-966.6,1109.3],[-1022,1086.5]],SG=[];{let s=-Math.hypot(106,20);for(let i=1;i<RD.length;i++){const[a,b]=RD[i-1],dx=RD[i][0]-a,dz=RD[i][1]-b,l=Math.hypot(dx,dz);SG.push({a,b,ux:dx/l,uz:dz/l,s,l});s+=l}}
export const road=s=>{let i=0;while(i<SG.length-1&&s>SG[i].s+SG[i].l)i++;const g=SG[i],t=s-g.s;// a gentle bend instead of a corner
  let ux=g.ux,uz=g.uz;const q=t<8&&i?SG[i-1]:g.l-t<8&&i<SG.length-1?SG[i+1]:null;if(q){const k=.5-Math.min(t,g.l-t)/16;ux=ux*(1-k)+q.ux*k;uz=uz*(1-k)+q.uz*k}const l=Math.hypot(ux,uz);return{x:g.a+g.ux*t,z:g.b+g.uz*t,ux:ux/l,uz:uz/l,r:Math.atan2(uz,-ux)}};
export const to=(s,v)=>{const g=road(s);return[g.x-g.uz*v,g.z+g.ux*v]};
export const of=(x,z)=>{let b=[0,1e9],q=1e9;for(const g of SG){const t=(x-g.a)*g.ux+(z-g.b)*g.uz,c=clamp(t,0,g.l),d=Math.hypot(x-g.a-g.ux*c,z-g.b-g.uz*c);if(d<q){q=d;b=[g.s+t,(z-g.b)*g.ux-(x-g.a)*g.uz]}}return b};
export const S0=-32,S1=156,YARD={s:62,v:22.5,w:30,d:27};
export const inMarket=(x,z,e=0)=>{const[s,v]=of(x,z);return s>S0-e&&s<S1+e&&Math.abs(v)<39+e};
export const inPond=(x,z,e=0)=>{const[a,b]=pof(x,z);return Math.abs(a)<23.5+e&&Math.abs(b)<16.5+e};
export const byGate=(x,z,e=0)=>{const[a,b]=gof(x,z);return Math.abs(a)<24+e&&b>-20-e&&b<34+e};
// earlier houses that make room: in the market street, round the pond, on the square before the gate and beside its steps
export const taken=(x,z,r)=>{if(Math.hypot(x+690.6,z-1159.5)<4)return true;const[a,b]=gof(x,z),[s,v]=of(x,z);if(b<4)return Math.abs(a)<26&&b>-21&&!(Math.abs(a)<11&&b<-13);return s>S0-4&&s<S1+6&&Math.abs(v)<39||inPond(x,z,r-1)||b<62&&Math.abs(a+b*.16)<17+r*.5||s>-108&&s<0&&Math.abs(v)<12+r*.5};
const TOP=()=>{const[x,z]=to(YARD.s,YARD.v);return terrainH(x,z)};let yy=null;export const yardY=()=>yy;
export function nammun(){const W=D.W,p=W.places.find(p=>p.id==='sungnye'),w=W.wall,n=w.length/2;p.x=GATE.x;p.z=GATE.z;
  // the plan of the wall is drawn from maps; near the gate it is brought into line with the stone base
  let m=0,md=1e9;for(let i=0;i<n;i++){const[a,b]=gof(w[i*2],w[i*2+1]);if(Math.abs(b)>45||Math.abs(a)>75)continue;const t=clamp((Math.abs(a)-20)/55,0,1),k=t*t*(3-2*t);[w[i*2],w[i*2+1]]=gt(a,b*k);if(Math.abs(a)<md){md=Math.abs(a);m=i}}
  const px=w[m*2],pz=w[m*2+1];for(let i=0;i<n;i++)if(Math.hypot(w[i*2]-px,w[i*2+1]-pz)<.01){w[i*2]=GATE.x;w[i*2+1]=GATE.z}
  pad(GATE.x,GATE.z,16,34,GATE.r,GATE.y-.02,9);pad(POND.x,POND.z,48,34,POND.r,POND.y,7);const[x,z]=to(YARD.s,YARD.v);yy=TOP();pad(x,z,YARD.w,YARD.d,road(YARD.s).r,yy,4)}
const LEN={ra:7.2,rb:7.2,rc:7.2,rg:7.2};
export function plan(){const P=[],h=(x,z)=>terrainH(x,z),T_={F:0,B:PI,R:PI/2,L:-PI/2},TG={F:'a',B:'c',R:'b',L:'d'};let n=0;const rnd=()=>(++n*.6180339)%1-.5;
  const w=(k,x,z,r,y,t,o={})=>P.push({k,x,z,r,y,t,...o});
  const a=(k,s,v,f='F',o={})=>{const[x,z]=to(s,v),r=road(s).r+T_[f]+(o.j||0);w(k,x,z,r,o.y??null,TG[f],o)};
  const g=(k,u,v,r=0,o={})=>{const[x,z]=gt(u,v);w(k,x,z,GATE.r+r,o.y??h(x,z)+.02,o.t||'a',o)};
  g('gat',0,0,0,{y:GATE.y,o:'숭례문'});g('gdh',-16,-18.4,PI/2,{t:'b'});g('flg',7,9.4);g('flg',-9.5,9.4);g('ntb',-13.5,13);
  // before the gate and along the road by the pond
  {const S=(k,x,z,r,t)=>w(k,x,z,r,null,t);for(const[k,u,v]of[['stc',-14,22],['sta',-15.4,28.4],['stf',-16.8,35],['sth',9.5,19.5]]){const l=u<0;g(k,u,v,l?PI/2:-PI/2,{t:l?'b':'d',y:'s'})}g('jig',-11,18.5,.6);g('hha',21,41,-PI/2,{t:'d'});g('stk',28.4,45,0);g('jar',30,38.4,0);g('hns',25,50.5,.4);g('crt',13,27,.4);
   for(const[k,s,v,f]of[['ste',-93,6.2,'F'],['stg',-84,6.4,'F'],['stb',-66,6.2,'F'],['sta',-57,6.3,'F'],['std',-48.5,6.2,'F'],['hsd',-86,-11.4,'B'],['hse',-74.5,-11.3,'B'],['hsb',-63,-11.4,'B'],['hsc',-51.5,-11.2,'B'],['stk',-40,-12,'B']])a(k,s,v,f,{j:rnd()*.07})}
  const[px,pz]=[POND.x,POND.z];w('pnl',px,pz,POND.r,POND.y,'a');
  // the market street: shops behind, stalls in front, a clear way in the middle
  const J=o=>({j:rnd()*.06,...o});
  for(const[k,s]of[['hsd',-24],['hst',-13],['hsa',-2],['wpo',7.6],['hsa',17.5],['hsb',28.5],['hsc',39.5],['hst',85.5],['hsa',96.5],['hse',107.5],['hsd',118.5],['hsb',129.5],['hsa',140.5],['hsc',151]])a(k,s,11.2+rnd()*.7,'F',J());
  for(const[k,s]of[['hsb',-28],['hsa',-17],['hsd',-6],['hse',5],['hsa',16],['hsc',27],['hsb',38],['hst',49],['hsa',60],['hsd',71],['hsc',82],['hsa',93],['hse',104],['hsb',115],['hsa',126],['hsd',137],['hst',148]])a(k,s,-11.2+rnd()*.7,'B',J());
  for(const[k,s]of[['stc',-20.5],['sta',-3],['sth',2],['sta',14],['stb',21.5],['std',27.5],['stc',37],['ste',44.5],['sta',80],['stf',92],['sta',97.5],['stb',103.5],['stg',112],['sta',121.5],['stc',128],['std',136],['sta',144]])a(k,s,5.35+rnd()*.5,'F',J());
  for(const[k,s]of[['sta',-26],['stf',-12],['stc',-5],['sta',2],['stb',11.5],['sta',18.5],['sth',30.5],['std',36.5],['stg',43],['stc',57],['sta',63.5],['ste',70],['stb',76.5],['sta',86],['stf',95.5],['sta',101],['stc',110],['sth',117],['sta',124],['std',131],['ste',141]])a(k,s,-5.35+rnd()*.5,'B',J());
  for(const[k,s,v,f]of[['ntb',11.4,8.6,'F'],['gsp',-9,5.4,'F'],['gsp',33,5.2,'F'],['gsp',50,-5.2,'B'],['gsp',90,-5.3,'B'],['cut',8.6,4.6,'F'],['cut',24.5,-4.8,'B'],['cut',116.6,4.7,'F'],['jig',-31,4.2,'F'],['jig',53,-5.6,'B'],['jig',106.4,-6.2,'B'],['jig',88,6.6,'F'],['crt',72.5,6.3,'F'],['crt',148,4.6,'F'],['oxa',50.5,6.4,'F'],['oxb',-36.5,5.6,'F'],['pny',134,-7.6,'B'],['dga',81.6,7.2,'F'],['dga',46.4,-7.8,'B'],['psn',84,7.2,'F'],['psn',-8,7.2,'F'],['psn',54.6,-8.4,'B'],['ldd',154.5,-5.4,'B']])a(k,s,v,f,J());
  // the wholesaler: tiled ranges round a yard (its plan is ours; no such house survives here)
  {const C=YARD,y=yy+.02,A=(k,x,z,f)=>a(k,C.s-x,C.v-z,f,{y}),run=(x,z,f,ks)=>{const[dx,dz]={F:[1,0],L:[0,1],R:[0,-1]}[f],op={F:'B',L:'R',R:'L'}[f];A('rf',x,z,op);let t=0;for(const k of ks){const l=LEN[k];A(k,x+dx*(t+l/2),z+dz*(t+l/2),f);t+=l}A('rf',x+dx*t,z+dz*t,f)};
   run(-14.4,10.6,'F',['rb','rg','rc','rb']);run(-14.4,-10.6,'F',['rb','rc','rc','ra']);run(-12.2,6.6,'R',['rb','ra']);run(12.2,-7.8,'L',['ra','rb']);
   for(const[k,x,z,f]of[['ldd',-4.6,-5.6,'F'],['ldd',4.6,-6.2,'F'],['ldd',7.4,4.2,'L'],['oxa',-3.6,1.2,'L'],['jar',6.4,-1.5,'L'],['crt',2.6,3.4,'F'],['dga',-6.6,5.4,'F']])A(k,x,z,f)}
  // dwellings behind the shops: a thatched house or two, a yard, a wall with a brushwood gate
  const wall=(s0,v0,s1,v1)=>{const L=Math.hypot(s1-s0,v1-v0);if(L<1.6)return;const q=[];let l=L;while(l>.5){const n=l>3?5:2.5;q.push(n);l-=n}const o=q.length>1?(q.reduce((s,n)=>s+n,0)-L)/(q.length-1):0;let t=q.length>1?0:(L-q[0])/2;for(const n of q){const m=t+n/2;t+=n-o;a(n>3?'mwl':'mws',s0+(s1-s0)*m/L,v0+(v1-v0)*m/L,Math.abs(s1-s0)>Math.abs(v1-v0)?'F':'R')}};
  const home=(s0,s1,v0,v1,q,ks)=>{const m=q.g;wall(s0,v1,s1,v1);wall(s0,v0,s0,v1);wall(s1,v0,s1,v1);wall(s0,v0,m-1.1,v0);wall(m+1.1,v0,s1,v0);a('sgt',m,v0,'F');for(const[k,s,v,f]of ks)a(k,s,v,f,J())};
  home(4,31,18.6,37.5,{g:21},[['hha',14,32.6,'F'],['hhb',25.6,29.6,'R'],['stk',7.6,24,'F'],['jar',13.2,25.4,'F'],['hns',18.8,24,'F'],['wel',26.4,22.2,'F']]);
  home(-28,-3,18.6,37,{g:-20},[['hhc',-14.5,32,'F'],['stk',-25,27.5,'F'],['hns',-20,24.4,'F'],['jar',-7.4,24.6,'F']]);
  home(82,109,18.6,37.5,{g:98},[['hhc',94,32.4,'F'],['hhb',105,28.8,'R'],['jar',85.9,30.5,'F'],['stk',86.4,22.6,'F'],['dga',99.6,22,'F'],['jig',97,27.8,'F']]);
  home(114,142,18.6,37.5,{g:123},[['hha',127,32.2,'F'],['hhb',138,28,'R'],['stk',118.2,30.5,'F'],['hns',126,24.6,'F'],['wel',119.4,23.4,'F']]);
  home(-24,3,-37.5,-17.6,{g:-14},[['hha',-9,-23.4,'F'],['hhb',-20.4,-28.4,'L'],['jar',-1.6,-32.8,'F'],['stk',.6,-23,'B'],['hns',-12,-31.6,'F']]);
  home(12,40,-37.5,-17.6,{g:29},[['hhc',22,-23.6,'F'],['hhb',36.2,-27.4,'L'],['stk',15.4,-33,'F'],['wel',24.6,-32.4,'F'],['dga',30.8,-31,'F']]);
  home(106,134,-37.5,-17.6,{g:115},[['hhb',117,-23.4,'F'],['hha',129.8,-27.2,'L'],['jar',110,-32.4,'F'],['stk',122.4,-33.4,'F'],['jig',119,-28.6,'F']]);
  // the drying ground behind the southern shops
  for(let i=0;i<8;i++)a('drk',58+(i%4)*8.4,-20.4-(i>>2)*6.4,'F',J());for(const[k,s,v,f]of[['gsp',56,-33,'F'],['gsp',61,-33.4,'F'],['cut',67,-32,'F'],['stk',84,-34,'F'],['ldd',74,-33.4,'B'],['oxb',90.5,-28,'B'],['jig',80,-18.4,'F']])a(k,s,v,f,J());
  return P}
