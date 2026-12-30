// The great east gate with its curved outer wall, the two water gates, the made hills and the market at Ihyeon about 1800: where things stand and how the ground lies under them.
import {D,pad,terrainH,clamp,sst} from './core.js';
const PI=Math.PI,at=(o,a,b)=>[o.x+a*Math.cos(o.r)+b*Math.sin(o.r),o.z-a*Math.sin(o.r)+b*Math.cos(o.r)],off=(o,x,z)=>[(x-o.x)*Math.cos(o.r)-(z-o.z)*Math.sin(o.r),(x-o.x)*Math.sin(o.r)+(z-o.z)*Math.cos(o.r)];
// frames. The gates look outwards along the second axis; on the streets the first axis runs east and the second south
export const GATE={x:2344.6,z:-126.8,r:1.7356,y:27.55,h:6.6},OG={x:2332.5,z:22.5,r:1.77,y:23.09,w:33.2,h:8},IG={x:2410.6,z:192.1,r:1.843,y:25.9,w:16.4,h:7.7},MK={x:1544,z:-86.4,r:.0516},JN={x:2316,z:-127.6,r:.0558},OU={x:2368.9,z:-133.2,r:.2946},HY={x:1633,z:62,r:.05};
export const FR={g:GATE,o:OG,i:IG,m:MK,j:JN,u:OU,h:HY},P_=(k,a,b)=>at(FR[k],a,b),O_=(k,x,z)=>off(FR[k],x,z);
// the curved wall: centre and radii in the frame of the gate
const RC=[-.75,14.46];export const inOng=(x,z,e=0)=>{const[a,b]=off(GATE,x,z);return Math.hypot(a-RC[0],b-RC[1])<22.7+e};
export const HILLS=[{x:2274,z:-32,a:43,b:25,h:6.6},{x:2290,z:73,a:37,b:19,h:5.4}];
const hill=(q,x,z)=>Math.hypot((x-q.x)/q.a,(z-q.z)/q.b);export const onHill=(x,z,e=0)=>HILLS.some(q=>hill(q,x,z)<1+e/q.b);
// the way out of the curved wall, round to the road
const WAY=[[1,-9],[0,6],[6,11.5],[15.5,14.5],[25,24],[25.5,38],[17,50],[5.6,58]];export const way=()=>WAY.map(q=>at(GATE,...q));
const dl=(L,x,z)=>{let d=1e9;for(let i=1;i<L.length;i++){const[a,b]=L[i-1],u=L[i][0]-a,v=L[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
let WL=null;export const onWay=(x,z,e=0)=>dl(WL||(WL=way()),x,z)<4+e;
// the lane from the market to the horse and ox dealers by the bridge
const LANE=[at(MK,90,6),[1634.5,-40],[1635.5,32],[1633,72],[1634,94]];export const onLane=(x,z,e=0)=>dl(LANE,x,z)<3.6+e;
// the stream from Namsan, led through its two arches
const SOUTH=[[2382.1,270.1],[2384.6,252],[2383.2,232],[2385.4,213.5],[2391,201.6],at(IG,0,-10),at(IG,0,0),at(IG,0,11),[2436,186.6],[2450.1,184]];
const curve=(P,st)=>{const Q=[],g=(i)=>P[clamp(i,0,P.length-1)];for(let i=0;i<P.length-1;i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),n=Math.max(1,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/st));for(let k=0;k<n;k++){const t=k/n;Q.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t)))}}Q.push(P[P.length-1]);return Q};
export const inMarket=(x,z,e=0)=>{const[s,v]=off(MK,x,z);return s>-114-e&&s<108+e&&Math.abs(v)<43+e};
export const inYard=(x,z,e=0)=>{const[a,b]=off(HY,x,z);return Math.abs(a)<30+e&&Math.abs(b)<26+e};
export const byGate=(x,z,e=0)=>{const[a,b]=off(GATE,x,z);if(Math.abs(a)<30+e&&b>-16-e&&b<42+e||onWay(x,z,3+e))return true;const[s,v]=off(JN,x,z);if(s>-80-e&&s<14+e&&Math.abs(v)<40+e)return true;const[p,q]=off(OU,x,z);return p>18-e&&p<92+e&&Math.abs(q)<40+e};
export const byWater=(x,z,e=0)=>{let[a,b]=off(OG,x,z);if(Math.abs(a)<25+e&&Math.abs(b)<15+e)return true;[a,b]=off(IG,x,z);return Math.abs(a)<14+e&&Math.abs(b)<16+e};
// earlier houses that make room for the shops, yards, hills and roads
const HOME=[['m',-105,-79,-43,-19],['m',-58,-30,-43,-19],['m',-10,16,-43,-19],['m',44,71,-43,-19],['m',-105,-79,19,43],['m',-38,-10,19,43],['m',22,48,19,43],['m',53,80,19,43],['j',-64,-38,-40,-19],['j',-62,-36,19,39],['u',50,76,-39,-18],['u',30,56,18,38]];
export const taken=(x,z,r)=>{const e=r*.45;let[s,v]=off(MK,x,z);if(s>-114-e&&s<108+e&&Math.abs(v)<18.5+e||onLane(x,z,e)||inYard(x,z,e-2))return true;for(const[k,a,b,c,d]of HOME){const[p,q]=O_(k,x,z);if(p>a-e&&p<b+e&&q>c-e&&q<d+e)return true}
  if(inOng(x,z,r)||onWay(x,z,r*.7))return true;[s,v]=off(JN,x,z);if(s>-80-e&&s<14&&Math.abs(v)<18+e)return true;[s,v]=off(OU,x,z);if(s>8&&s<92+e&&Math.abs(v)<17+e)return true;return byWater(x,z,e-3)};
export function dongmun(){const W=D.W,w=W.wall,n=w.length/2;
  // the plan of the wall is drawn from maps; near each gate it is brought into line with the stone that is known
  for(const[id,o,i0,i1]of[['heungin',GATE,23,78],['ogan',OG,18,58],['igan',IG,10,52]]){const p=W.places.find(p=>p.id===id);p.x=o.x;p.z=o.z;let m=0,md=1e9;for(let i=0;i<n;i++){const[a,b]=off(o,w[i*2],w[i*2+1]);if(Math.abs(b)>45||Math.abs(a)>i1)continue;[w[i*2],w[i*2+1]]=at(o,a,b*sst(i0,i1,Math.abs(a)));if(Math.abs(a)<md){md=Math.abs(a);m=i}}w[m*2]=o.x;w[m*2+1]=o.z}
  pad(...at(GATE,0,11),52,52,GATE.r,GATE.y-.03,12);
  // hills made from the sand dredged out of the stream
  for(const q of HILLS){const X=W.x0,Z=W.z0;for(let j=Math.floor((q.z-q.b-Z)/4);j<=(q.z+q.b-Z)/4+1;j++)for(let i=Math.floor((q.x-q.a-X)/4);i<=(q.x+q.a-X)/4+1;i++){const x=X+i*4,z=Z+j*4,d=hill(q,x,z)*(1+.07*Math.sin(x*.21+z*.13)+.05*Math.sin(z*.37-x*.08));if(d<1)D.H[j*2048+i]+=q.h*sst(1,.30,d)}}
  // the southern stream, led to its gate
  const S=W.streams.find(s=>/^남소문동천/.test(s.n)),near=q=>{let b=0,m=1e9;for(let i=0;i<S.w.length;i++){const d=Math.hypot(S.p[i*2]-q[0],S.p[i*2+1]-q[1]);if(d<m){m=d;b=i}}return b},a=near(SOUTH[0]),b=near(SOUTH[SOUTH.length-1]),Q=curve(SOUTH,5),old=S.p.slice(a*2-4,b*2+4),cut=b-a+1,w_=q=>{const[u,v]=off(IG,...q);return 5.5+2.8*(1-sst(7,24,Math.abs(v)+Math.abs(u)*.5))};
  {const X=W.x0,Z=W.z0,y=S.g[a]-.07;for(let j=Math.floor((165-Z)/4);j<=(290-Z)/4;j++)for(let i=Math.floor((2350-X)/4);i<=(2470-X)/4;i++){const d=dl(Q,X+i*4,Z+j*4),k=j*2048+i;if(d<20&&D.H[k]>y)D.H[k]=y+(D.H[k]-y)*sst(11,20,d)}} // level ground along the new bed
  S.p.splice(a*2,cut*2,...Q.flat());S.g.splice(a,cut,...Q.map(()=>S.g[a]));S.w.splice(a,cut,...Q.map(w_));if(S.dd)S.dd.splice(a,cut,...Q.map(()=>S.dd[a]));
  const px=(x,q)=>x((q[0]-W.x0)/2,(q[1]-W.z0)/2),line=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>px((u,v)=>i?c.lineTo(u,v):c.moveTo(u,v),q));c.stroke()},dig=D.dig,sweep=D.sweep;
  D.dig=c=>{dig?.(c);c.save();c.lineJoin='round';c.lineCap='butt';const O=[];for(let i=0;i<old.length;i+=2)O.push([old[i],old[i+1]]);c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';line(c,O.slice(2,-2),16);c.globalCompositeOperation='lighter';c.strokeStyle='rgb(0,255,0)';const L=[O[0],O[1],...Q,O[O.length-2],O[O.length-1]];for(let i=1;i<L.length;i++)line(c,[L[i-1],[L[i][0]+(L[i][0]-L[i-1][0])*.1,L[i][1]+(L[i][1]-L[i-1][1])*.1]],w_(L[i])+2.6);c.restore()};
  D.digs=[[2300,140]];// where the stream has been moved, the map of open ground is read again
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.9)';line(c,way(),7);line(c,LANE,5.5);c.lineWidth=0;c.fillStyle='rgba(255,60,0,.75)';for(const[o,a,b,A,B]of[[HY,-28,-20,28,24]]){c.beginPath();for(const q of[[a,b],[A,b],[A,B],[a,B]])px((u,v)=>c.lineTo(u,v),at(o,...q));c.fill()}c.restore()};
  {const r=W.roads.find(r=>Math.hypot(r.p[0]-2220.6,r.p[1]-.7)<1);if(r)r.p=r.p.slice(0,6)}
  W.bridges=W.bridges.filter(b=>Math.hypot(b.x-2296.7,b.z-25.6)>2); // a footbridge on the line of a modern lane; the crossing was by the stones before the water gate
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10;if(x<2200||x>2460||z<-70||z>290)continue;if(onHill(x,z,4)||dl(Q,x,z)<11||byWater(x,z,3)){h[0]=9e5;h[1]=9e5}}}
// rows of the wall that lie under the root of the curved wall or behind the bastion have no parapet of their own
export function openRows(R){let b=null,d=1e9;for(const q of R){const[u,v]=off(GATE,q.x,q.z);if(u>-22.4&&u<-14.6&&Math.abs(v)<6)q.op=1;const e=Math.hypot(q.x-2453,q.z-276);if(e<d){d=e;b=q}}for(const q of R)if(Math.hypot(q.x-b.x,q.z-b.z)<4.2)q.op=1;BAST=b;
  for(const q of R){const[u,v]=off(GATE,q.x,q.z);if(Math.abs(v)<20&&u>12&&u<56||q.x>2310&&q.x<2470&&q.z>-125&&q.z<296)q.wk=1} // behind the rebuilt lengths the old wall is darker, so that it does not show in the joints
  FR.b={x:b.x,z:b.z,r:Math.atan2(b.nx,b.nz)}}
let BAST=null;export const bastion=()=>({x:BAST.x,z:BAST.z,y:BAST.walk,r:Math.atan2(BAST.nx,BAST.nz)});
export function plan(ring){const P=[],h=(x,z)=>terrainH(x,z),T_={F:0,B:PI,R:PI/2,L:-PI/2},TG={F:'a',B:'c',R:'b',L:'d'};let n=0;const rnd=()=>(++n*.6180339)%1-.5,J=o=>({j:rnd()*.05,...o});
  const w=(k,x,z,r,y,t,o={})=>P.push({k,x,z,r,y,t,...o}),a=(F,k,s,v,f='F',o={})=>{const[x,z]=P_(F,s,v);w(k,x,z,FR[F].r+T_[f]+(o.j||0),o.y??null,o.t||TG[f],o)};
  const g=(k,u,v,r=0,o={})=>{const[x,z]=at(GATE,u,v);w(k,x,z,GATE.r+r,o.y??h(x,z)+.02,o.t||'g',o)};
  g('gat',0,0,0,{y:GATE.y,o:'흥인지문'});g('ong',0,0,0,{y:GATE.y});for(const u of[-18.4,18.2])g('stp',u,-1.62,0,{y:GATE.y+GATE.h+.01});g('gdh',-17,-18.6,PI/2,{t:'h'});g('flg',6.4,8.6);g('flg',-8.6,8.6);g('ntb',-9.5,-13,PI,{t:'a'});
  w('oga',OG.x,OG.z,OG.r,OG.y,'g');w('iga',IG.x,IG.z,IG.r,IG.y,'g');for(const u of[-19.4,19.4]){const[x,z]=at(OG,u,-6.6);w('tor',x,z,OG.r+PI+(u>0?.25:-.2),null,'g')}
  // the wall between and beside the gates, one length after another along the wall walk
  const B=bastion();w('chi',B.x,B.z,B.r,B.y,'g');
  const seg=(o,u0,o1,u1,N)=>{const Q=[];let on=false;const n=ring.length;let i0=0;for(let i=0;i<n;i++)if(Math.hypot(ring[i].x-o.x,ring[i].z-o.z)<Math.hypot(ring[i0].x-o.x,ring[i0].z-o.z))i0=i;for(let k=-60;k<140;k++){const q=ring[(i0+k+n)%n],[u,v]=off(o,q.x,q.z);if(Math.abs(v)<30&&Math.abs(u)<60)on=on||u<u0;if(!on||q.cut)continue;if(o1){const[s,t]=off(o1,q.x,q.z);if(Math.abs(t)<20&&s<u1)break}else if(Math.hypot(q.x-Q[0]?.x,q.z-Q[0]?.z)>N)break;Q.push(q)}
    // the first and the last length reach to the stone of the gates
    const ext=(a,b,m)=>{const l=Math.hypot(a.x-b.x,a.z-b.z);return{...a,x:a.x+(a.x-b.x)/l*m,z:a.z+(a.z-b.z)/l*m}};let d=off(o,Q[0].x,Q[0].z)[0]-u0;d=Math.abs(d);if(d>.1&&d<6)Q.unshift(ext(Q[0],Q[1],d));if(o1){const e=Q.length-1;d=Math.abs(off(o1,Q[e].x,Q[e].z)[0]-u1);if(d>.1&&d<6)Q.push(ext(Q[e],Q[e-1],d))}lay(Q)};
  const lay=Q=>{const D_=[0];for(let i=1;i<Q.length;i++)D_.push(D_[i-1]+Math.hypot(Q[i].x-Q[i-1].x,Q[i].z-Q[i-1].z));const L=D_[D_.length-1],c=Math.ceil(L/4.42),S=d=>{let i=0;while(i<Q.length-2&&D_[i+1]<d)i++;const t=(d-D_[i])/(D_[i+1]-D_[i]),m=k=>Q[i][k]+(Q[i+1][k]-Q[i][k])*t;return{x:m('x'),z:m('z'),y:m('walk'),r:Math.atan2(m('nx'),m('nz'))}};for(let i=0;i<c;i++){const q=S((i+.5)*L/c);w(['wka','wkb','wkc'][i%3],q.x,q.z,q.r,q.y+.015,'g')}};
  seg(GATE,-22.3,OG,OG.w/2-.2);seg(OG,-OG.w/2+.2,IG,IG.w/2-.2);seg(IG,-IG.w/2+.2,B,4.4);seg(B,-4.4,null,0,20);
  {const Q=ring.filter(q=>{const[u,v]=off(GATE,q.x,q.z);return!q.cut&&u>14&&u<58&&Math.abs(v)<20});lay(Q)}
  // Ihyeon: tiled shops with a licence on the north side of Jongno, thatched ones on the south, stalls in the road
  const row=(s,ks)=>{a('m','rf',s,-14.6,'B',{t:'c'});for(const k of ks){a('m',k,s+3.6,-14.6,'F');s+=7.2}a('m','rf',s,-14.6,'F')};
  row(-110,['tga','tga','tgb']);row(-85,['tgb','tgc','tga']);row(-60,['tga','tga','tgc','tgb']);row(-12,['tga','tgb','tga']);row(13.4,['tgc','tgc','tga','tga']);row(45.6,['tgb','tga','tgb']);row(70.6,['tga','tgc']);
  for(const[k,s]of[['vga',-106],['hsc',-94.6],['vga',-83.4],['hsd',-72],['hse',-61],['smi',-51],['vga',-35.6],['hst',-24.2],['hsc',-13],['vga',-1.4],['hsd',22.6],['vga',34],['hse',45.4],['vga',56.8],['hst',68.4],['hsc',79.6]])a('m',k,s,14.4+rnd()*.7,'B',J());
  for(const[k,s]of[['vgs',-104],['vgt',-98.6],['tof',-91],['vgs',-79],['bsk',-72.4],['vgs',-66],['vgt',-54],['vgs',-48.4],['stf',-41],['vgs',-33],['bsk',-9],['vgs',-3],['tof',3],['vgt',9.6],['vgs',18],['ste',24],['vgs',31],['bsk',38],['vgs',49],['vgt',55],['std',61.6],['vgs',74],['tof',80.4]])a('m',k,s,-7+rnd()*.5,'F',J());
  for(const[k,s]of[['vgs',-101],['bsk',-95],['vgt',-87],['vgs',-81],['stg',-69],['vgs',-63.6],['tof',-56],['vgs',-37],['vgt',-31.4],['sth',-20],['vgs',-8],['vgs',-2],['bsk',4],['vgs',19.6],['vgt',26],['vgs',32],['tof',40],['vgs',47],['stc',53],['vgs',60],['vgt',74],['vgs',80.4]])a('m',k,s,7+rnd()*.5,'B',J());
  for(const[k,s,v,f]of[['vgg',-107,-3.6,'F'],['vgg',-90.6,3.7,'B'],['vgg',-74,-3.8,'F'],['vgg',-60,-3.6,'F'],['vgg',-43.6,3.8,'B'],['vgg',-25,-4.2,'F'],['vgg',-14.6,3.8,'B'],['vgg',12.4,3.7,'B'],['vgg',36.6,-3.7,'F'],['vgg',66.6,3.7,'B'],['vgg',68,-3.8,'F'],['vgg',87,-5.4,'F'],['fwd',-15.6,-7,'L'],['fwd',-20.6,-8.6,'L'],['brw',-25.6,-9.2,'F'],['oxa',92,6.6,'R'],['crt',13.4,-8.2,'R'],['crt',-48,5.6,'F'],['coo',-27.4,6.4,'B'],['coo',66,8.2,'B'],['jig',-84.4,-7.6,'F'],['jig',43.6,-7.4,'F'],['jig',11.4,7.4,'B'],['jig',-50,8.2,'B'],['pny',86.6,9.4,'L'],['dga',-44.6,9.6,'F'],['dga',42.6,-10,'F'],['psn',-46,-10.2,'F'],['ldd',95.4,-13.4,'F'],['ntb',-22,-12.6,'F']])a('m',k,s,v,f,J());
  // dwellings behind the shops: a thatched house or two, a yard, a wall with a brushwood gate
  const home=(F,s0,s1,v0,v1,q,ks)=>{const wall=(a0,b0,a1,b1)=>{const L=Math.hypot(a1-a0,b1-b0);if(L<1.6)return;const q=[];let l=L;while(l>.5){const n=l>3?5:2.5;q.push(n);l-=n}const o=q.length>1?(q.reduce((s,n)=>s+n,0)-L)/(q.length-1):0;let t=q.length>1?0:(L-q[0])/2;for(const n of q){const m=t+n/2;t+=n-o;a(F,n>3?'mwl':'mws',a0+(a1-a0)*m/L,b0+(b1-b0)*m/L,Math.abs(a1-a0)>Math.abs(b1-b0)?'F':'R')}};
    const N=Math.abs(v0)<Math.abs(v1)?v0:v1,X=N===v0?v1:v0;wall(s0,X,s1,X);wall(s0,v0,s0,v1);wall(s1,v0,s1,v1);wall(s0,N,q-1.1,N);wall(q+1.1,N,s1,N);a(F,'sgt',q,N,'F');for(const[k,s,v,f]of ks)a(F,k,s,v,f,J())};
  home('m',-104,-80,-41,-21,-90,[['hha',-95,-35.6,'F'],['hhb',-84.4,-32,'L'],['stk',-100.6,-26,'F'],['jar',-90,-28.6,'F'],['hns',-87,-24.6,'F'],['wel',-83.4,-24.4,'F']]);
  home('m',-57,-31,-41,-21,-40,[['hhc',-46,-35.4,'F'],['hhb',-35.4,-30.6,'L'],['stk',-53,-27,'F'],['jar',-41,-28.8,'F'],['dga',-45,-25,'F']]);
  home('m',-9,15,-41,-21,-1,[['hha',1,-35.6,'F'],['stk',-5,-27.4,'F'],['jar',10.4,-29,'F'],['hns',2,-26,'F'],['brw',8.6,-24,'F']]);
  home('m',45,70,-41,-21,60,[['hhc',54,-35.4,'F'],['hhb',65.6,-31,'L'],['wel',49,-25.2,'F'],['jar',58,-29,'F'],['stk',65,-24.4,'F']]);
  home('m',-104,-80,21,41,-88,[['hha',-95,26.6,'F'],['hhb',-84.4,33,'L'],['jar',-94,33.4,'F'],['stk',-100,37.6,'F'],['hns',-89,37,'F']]);
  home('m',-37,-11,21,41,-20,[['hhc',-28,26.6,'F'],['hhb',-15.6,32,'L'],['wel',-32.4,36.4,'F'],['stk',-24.4,37.4,'F'],['dga',-22,32,'F']]);
  home('m',23,47,21,41,38,[['hha',31,26.6,'F'],['jar',42.4,28,'F'],['stk',27.6,36.4,'F'],['jig',35,31.6,'F'],['hns',39,36,'F']]);
  home('m',54,79,21,41,69,[['hhc',62.6,26.4,'F'],['hhb',74.6,33,'L'],['jar',60,34,'F'],['stk',67,37.4,'F']]);
  // the dealers in oxen and horses, on the open ground at the end of Majeongyo
  for(const[k,x,z,f]of[['rai',-16,-12,'F'],['rai',-8.4,-12,'F'],['rai',-16,1,'F'],['rai',-8.4,1,'F'],['rai',15.4,-10,'F'],['rai',15.4,4,'F'],['cow',-17.6,-10.4,'B'],['cow',-15,-10.4,'B'],['cow',-10,-10.5,'B'],['cow',-7.4,-10.4,'B'],['cow',-17.4,2.6,'B'],['cow',-14.6,2.6,'B'],['cow',-9.6,2.5,'B'],['hrs',-6.9,2.4,'B'],['hrs',13.6,-8.5,'B'],['hrs',15.6,-8.5,'B'],['hrs',17.4,-8.4,'B'],['hrs',13.8,5.5,'B'],['hrs',16.4,5.4,'B'],['cow',6.6,8.4,'R'],['hrs',7.4,-3.4,'L'],['stk',-22.4,-5.6,'R'],['stk',22,-17,'F'],['hst',-15,-20,'F'],['smi',17.6,-19.6,'F'],['hsd',-22,14.6,'R'],['oxa',8.2,14,'F'],['brw',17,13.4,'F'],['pny',-5.4,11.8,'R'],['dga',9.6,-13,'F'],['jig',-7.6,-17.4,'F']])a('h',k,x,z,f,J());
  // inside the gate, along Jongno
  for(const[k,s,v,f]of[['hsd',-15.6,-14.2,'F'],['hst',-27.4,-14.4,'F'],['hsc',-39,-14.2,'F'],['vga',-50.6,-14.4,'F'],['hse',-62,-14.2,'F'],['hsc',-73,-14.3,'F'],['hst',-22.6,14.4,'B'],['hse',-34.4,14.2,'B'],['smi',-45.6,14.4,'B'],['hsd',-56.6,14.3,'B'],['hsc',-67.6,14.2,'B'],['stc',-18,-7.4,'F'],['vgs',-32,-7.3,'F'],['stf',-44.6,-7.3,'F'],['tof',-56,-7.2,'F'],['vgt',-26,7.3,'B'],['bsk',-39.6,7.2,'B'],['sth',-51,7.3,'B'],['vgs',-62,7.3,'B'],['jig',-9,-10.4,'F'],['jig',-12,9.4,'B'],['fwd',-8.4,7.2,'L'],['pny',-69,-7,'R'],['crt',-29,-8.6,'R'],['gsp',-66,8.2,'B'],['psn',-15.6,9,'B'],['ldd',-3.4,-14,'F'],['dga',-48,-9,'F']])a('j',k,s,v,f,J());
  home('j',-63,-39,-38.6,-20.6,-50,[['hha',-54,-33.4,'F'],['hhb',-43.4,-29.4,'L'],['stk',-59.4,-25,'F'],['jar',-49,-27,'F']]);home('j',-61,-37,20.6,37.6,-48,[['hhc',-53,26,'F'],['hhb',-41.4,31,'L'],['wel',-57,33,'F'],['stk',-49,34,'F']]);
  // outside, where the road from the eastern fields comes in
  for(const[k,s,v,f]of[['hst',49,-12.6,'F'],['hsd',60.6,-12.4,'F'],['hsc',72,-12.5,'F'],['hse',83.4,-12.4,'F'],['hsd',27.6,12.6,'B'],['hst',39,12.6,'B'],['smi',50.4,12.5,'B'],['hsc',61.4,12.4,'B'],['vga',73,12.6,'B'],['hse',84.6,12.4,'B'],['stc',55,-6.4,'F'],['vgs',66.4,-6.3,'F'],['stf',78.4,-6.2,'F'],['vgt',34,6.4,'B'],['vgs',45,6.3,'B'],['sth',56.4,6.3,'B'],['vgs',68,6.3,'B'],['fwd',88,5,'L'],['oxa',30,-7.4,'L'],['fwd',24.6,-8.8,'L'],['jig',42.6,-7.2,'F'],['jig',22.4,7.8,'B'],['crt',79,6.4,'R'],['pny',60,-7.4,'R'],['brw',90,-12,'F'],['dga',47,-8.4,'F'],['psn',33.4,8.6,'B']])a('u',k,s,v,f,J());
  home('u',51,75,-37.6,-19.4,62,[['hha',60,-32.4,'F'],['hhb',70.4,-28,'L'],['stk',55,-24.6,'F'],['jar',64.6,-26.4,'F']]);home('u',31,55,19.4,36.6,44,[['hhc',39,25,'F'],['hhb',50.6,30.6,'L'],['wel',35,32.4,'F'],['stk',43,33.4,'F']]);
  // shelters of the homeless at the foot of the made hills
  for(const[i,t]of[[0,2.72],[0,3.05],[0,3.42],[0,2.3],[0,1.85],[1,3.3],[1,3.65],[1,4.1],[1,2.75]]){const q=HILLS[i],c=Math.cos(t),s=Math.sin(t),e=.93,x=q.x+c*q.a*e,z=q.z-s*q.b*e;w('hut',x,z,Math.atan2(c/q.a,-s/q.b)+rnd()*.5,h(x,z)-.12,'a')}
  return P}
