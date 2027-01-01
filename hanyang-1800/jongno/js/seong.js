// The city wall about 1800 and the gates that had not been rebuilt: ground, ways, kinds of masonry, and where everything stands.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames of the gates: first axis along the wall, second axis outwards. W half width, D half depth, h height of the base
const F_=(x,z,r,W,D_,h,o)=>Object.assign(fr(x,z,r),{W,D:D_,h,...o});
export const GT={donui:F_(-1329.4,170.4,-1.0161,10,5,5.8,{m:'dni',o:'돈의문'}),soui:F_(-986.1,842.4,-.8735,8.25,4.5,5.2,{m:'sou',o:'소의문'}),hyehwa:F_(1849.5,-1986.2,2.1124,9,4.7,5.4,{m:'hyh',o:'혜화문'}),gwanghui:F_(2385.3,640.1,1.3372,8.25,4.5,5.2,{m:'gwh',o:'광희문'}),changui:F_(-1457.1,-2509.9,-2.0539,7.75,4.3,5,{m:'chu',o:'창의문'}),sukjeong:F_(-163.7,-2836.2,2.3727,6,3,5.4,{m:'sjg',o:'숙정문'}),hongji:F_(-2320.4,-3196.5,-1.3957,7,3.75,5,{m:'hji',o:'홍지문'})};
// the water gate beside Hongjimun, and the beacons in a row inside the wall on Namsan
export const WG=F_(...GT.hongji.to(-28,0),GT.hongji.r,13.36,3.4,5.23),BC=fr(405,1969,0),BY=258.4;
const LOW=['donui','soui','hyehwa','gwanghui'];
// ways through the gates, in the frames of the gates
const WAY={hongji:[[4,-139.5],[3,-80],[1,-30],[0,-12],[0,0],[0,9],[4,13],[13,19],[27,28],[41,36.5],[51.6,46.6]],sukjeong:[[-55,45],[-36,29],[-14,17],[0,9],[0,0],[0,-9],[-6,-15],[-22,-20]]};
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const byGate=(x,z,e=0)=>{for(const k in GT){const g=GT[k];if(Math.abs(x-g.x)>70+e||Math.abs(z-g.z)>70+e)continue;const[a,b]=g.of(x,z);if(Math.abs(a)<27+e&&b>-24-e&&b<20+e||Math.abs(a)<9+e&&Math.abs(b)<36+e)return k}return null};
// in the passage of a gate, where the floor of the pavilion must not be taken for the street
export const under=(x,z)=>{for(const k in GT){const g=GT[k];if(Math.abs(x-g.x)>12||Math.abs(z-g.z)>12)continue;const[a,b]=g.of(x,z);if(Math.abs(a)<g.W&&Math.abs(b)<g.D+.5)return true}return false};
export const byFire=(x,z,e=0)=>Math.abs(x-BC.x)<30+e&&Math.abs(z-BC.z)<13+e;
export const onWay=(x,z,e=0)=>{for(const k in GT){const g=GT[k];if(Math.abs(x-g.x)>70||Math.abs(z-g.z)>70)continue;const[a,b]=g.of(x,z);if(WAY[k]?dl(WAY[k],a,b)<2.6+e:Math.abs(a)<3.6+e&&Math.abs(b)<30)return true}return false};
export const byRing=(R,x,z,e)=>{const q=R.near?.(x,z);return q!=null&&q<e};
export function seong(){const W=D.W,g=GT;
  for(const k of LOW)pad(g[k].x,g[k].z,16,g[k].D*2+12,g[k].r,terrainH(g[k].x,g[k].z),8);
  {const q=g.changui,y=terrainH(q.x,q.z);pad(q.x,q.z,15,34,q.r,(a,b)=>y-.07*b+(Math.abs(b)<6?.07*b:.42*Math.sign(b)),9);const s=g.sukjeong;pad(s.x,s.z,9,14,s.r,terrainH(s.x,s.z),6)}
  {const h=g.hongji;pad(h.x,h.z,16,30,h.r,72.15,8)}
  pad(BC.x,BC.z,54,20,0,BY,8);
  // roads: straight through the arches
  const pts=r=>{const o=[];for(let i=0;i<r.p.length;i+=2)o.push([r.p[i],r.p[i+1]]);return o},was=[],now=[];
  for(const k of[...LOW,'changui']){const f=g[k],e=f.D+8;for(const r of W.roads){let P=pts(r),i=P.findIndex(q=>Math.hypot(q[0]-f.x,q[1]-f.z)<6);if(i<0||!r.c&&r.w<5&&r.w<3)continue;was.push(P);const L=P.map(q=>f.of(...q)),out=[];L.forEach((q,j)=>{if(j!==i){if(Math.abs(q[1])<e&&Math.abs(q[0])<20)return;out.push([j,q]);return}const A=L[i-1],B=L[i+1];if(A)out.push([j,[0,Math.sign(A[1])*e]]);out.push([j,[0,0]]);if(B)out.push([j,[0,Math.sign(B[1])*e]])});const N=out.map(q=>f.to(...q[1]));r.p=N.flat();now.push([N,r.w])}
    // lanes drawn from modern streets that ran through the wall beside the gate end before it
    for(const r of W.roads){if(r.w>5)continue;const P=pts(r),L=P.map(q=>f.of(...q));let c=-1;for(let j=1;j<L.length;j++){const a=L[j-1],b=L[j];if((a[1]<0)===(b[1]<0))continue;const t=a[1]/(a[1]-b[1]),x=a[0]+(b[0]-a[0])*t;if(Math.abs(x)>5&&Math.abs(x)<110){c=j;break}}if(c<0)continue;let A=P.slice(0,c),B=P.slice(c);const far=Q=>Q.filter(q=>Math.abs(f.of(...q)[1])>13);A=far(A);B=far(B);was.push(P);const K=A.length>B.length?A:B;if(K.length<2){const m=P[0],s=f.of(...m)[1]<0?-1:1,q=f.of(...m);r.p=[...f.to(q[0],s*16),...f.to(q[0]+3,s*20)]}else r.p=K.flat();now.push([K.length<2?[[r.p[0],r.p[1]],[r.p[2],r.p[3]]]:K,r.w])}}
  {const f=g.hongji,r=W.roads.find(r=>/^창의문 밖 길/.test(r.n)&&r.p.length>40),P=pts(r),i=P.findIndex(q=>Math.hypot(q[0]+2181.1,q[1]+3195.6)<2),j=P.findIndex(q=>Math.hypot(q[0]+2357.9,q[1]+3137.3)<2);was.push(P.slice(i,j+1));const N=[P[i],...WAY.hongji.slice(1,-1).map(q=>f.to(...q)),P[j]];P.splice(i,j-i+1,...N);r.p=P.flat();now.push([N,6]);
   const s=g.sukjeong,l=W.roads.find(r=>r.p.length===22&&Math.hypot(...[0,1].map(c=>r.p[14+c]-s.to(-16,16)[c]))<3);if(l){const Q=pts(l);was.push(Q);const M=[...Q.slice(0,5),...WAY.sukjeong.map(q=>s.to(...q))];l.p=M.flat();now.push([M,3])}}
  // the stream is led straight through the five arches
  const st=W.streams.find(s=>s.n==='홍제천'&&s.p.length>400),f=g.hongji;let a=1e9,b=-1;for(let i=0;i<st.w.length;i++){const q=f.of(st.p[i*2],st.p[i*2+1]);if(Math.hypot(q[0]+28,q[1])<26){a=Math.min(a,i);b=Math.max(b,i)}}
  const old=[];for(let i=a-1;i<=b+1;i++)old.push([st.p[i*2],st.p[i*2+1]]);const A=f.of(...old[0]),B=f.of(...old[old.length-1]),P=[A,[-38.5,-18.5],[-31.5,-12.5],[-28.4,-7],[-28,0],[-28,7],[-25.6,13],[-20.5,18],B],q=[];
  for(let i=0;i<P.length-1;i++){const g_=j=>P[clamp(j,0,P.length-1)],[p0,p1,p2,p3]=[g_(i-1),g_(i),g_(i+1),g_(i+2)],n=Math.max(1,Math.round(Math.hypot(p2[0]-p1[0],p2[1]-p1[1])/3.5));for(let k=0;k<n;k++){const t=k/n;q.push([0,1].map(c=>.5*(2*p1[c]+(p2[c]-p0[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t*t+(3*p1[c]-p0[c]-3*p2[c]+p3[c])*t*t*t)))}}q.push(B);
  const wd=b_=>lerp(23.6,16,clamp((Math.abs(b_)-4.5)/14,0,1)),N=q.map(p=>f.to(...p)),y=st.g[a];st.p.splice((a-1)*2,(b-a+3)*2,...N.flat());st.g.splice(a-1,b-a+3,...N.map(()=>y));st.w.splice(a-1,b-a+3,...q.map(p=>wd(p[1])));if(st.dd)st.dd.splice(a-1,b-a+3,...N.map(()=>st.d));if(st.sl)st.sl.splice((a-1)*2,(b-a+3)*2,...N.flatMap(()=>[.97,.97]));
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},dig=D.dig,sweep=D.sweep;
  D.dig=c=>{dig?.(c);c.save();c.lineCap='butt';c.lineJoin='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';px(c,old,20);c.globalCompositeOperation='lighten';c.lineCap='round';c.strokeStyle='rgb(0,255,0)';for(let i=1;i<N.length;i++)px(c,[N[i-1],N[i]],wd(q[i][1])+2.6);c.restore()};(D.digs||(D.digs=[])).push([-2800,-3700]);
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(40,255,255)';for(const o of was)px(c,o,6);c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.88)';for(const[L,w]of now)px(c,L,Math.max(2.6,w*.8));for(const k of LOW){const f=g[k];px(c,[f.to(-9,-17),f.to(9,-17)],7);px(c,[f.to(-7,13),f.to(7,13)],7)}px(c,[[BC.x-24,BC.z+3],[BC.x+24,BC.z+3]],9);c.restore()};
  // houses that stood under the wall, in the gateways or among the beacons
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10,e=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9][h[3]]*.55;if(byGate(x,z,e-2)||byFire(x,z,e)||onWay(x,z,e)||Math.hypot(x-WG.x,z-WG.z)<34){h[0]=9e5;h[1]=9e5}}}
// ---- the ring in sections of six hundred feet, each built by the people of one district, so that the masonry changes from one to the next
const hsh=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s)};
export function masonry(q,sec){for(const k in GT)if(k!=='hongji'&&Math.hypot(q.x-GT[k].x,q.z-GT[k].z)<62)return'j';const r=hsh(sec),d=(x,z)=>Math.hypot(q.x-x,q.z-z);
  if(d(-164,-2836)<1150)return r<.62?'t':'m';                       // Baegaksan: much of the first wall
  if(d(397,1975)<820)return r<.55?'t':r<.86?'s':'m';                 // Namsan
  if(q.x>1100&&q.z>650)return r<.86?'s':'m';                         // Jangchung, down to Gwanghuimun
  if(q.x>1750&&q.z<-150)return r<.5?'j':r<.8?'m':'s';                // Naksan
  if(q.x<-1300&&q.z<0)return r<.42?'j':r<.8?'m':'s';                 // Inwangsan
  return r<.5?'m':r<.8?'s':'j'}
const TG='abcdefgh';export const tagOf=r=>TG[((Math.round(r/(PI/4))%8)+8)%8];
// one entry for every length of wall: ends A and B so that A to B runs along the model's x axis
// Where a gate leaves only a short piece over, it is shared out with its neighbours, so that no stones look squeezed
const mixP=(a,b,t)=>{const o={i:a.i};for(const k of['x','z','nx','nz','walk','out'])o[k]=a[k]+(b[k]-a[k])*t;return o};
function even(N){for(let m=0;m<N.length-1;m++){const D=j=>Math.hypot(N[j+1].x-N[j].x,N[j+1].z-N[j].z);if(D(m)>=3.7)continue;let a=m,b=m+1;for(let g=0;g<4&&b-a<3;g++){const u=a>0?D(a-1):9e9,v=b<N.length-1?D(b):9e9;if(u>1e9&&v>1e9)break;u<v||v>1e9?a--:b++}const c=[0];for(let j=a;j<b;j++)c.push(c[j-a]+D(j));const S=c[c.length-1],n=Math.max(1,Math.round(S/5)),Q=[];for(let k=1;k<n;k++){const w=S*k/n;let j=0;while(j<c.length-2&&c[j+1]<=w)j++;Q.push(mixP(N[a+j],N[a+j+1],(w-c[j])/((c[j+1]-c[j])||1)))}N.splice(a+1,b-a-1,...Q);m=a+n-1}return N}
export function lengths(R,closed){const L=[],n=R.length,C=[];let s=0,run=null;for(let i=0;i<(closed?n:n-1);i++){const p=R[i],q=R[(i+1)%n],l=Math.hypot(q.x-p.x,q.z-p.z),w=s;s+=l;if(p.cut||q.cut||p.wk||q.wk||p.op||q.op){run=null;continue}const P=(r,j,w)=>({x:r.x,z:r.z,nx:r.nx,nz:r.nz,walk:r.walk,out:r.out,i:j});if(!run)C.push(run=[P(p,i)]);run.push(P(q,(i+1)%n));run.s0=run.s0??w}
  for(const N of C){let s=N.s0;even(N);for(let j=0;j<N.length-1;j++){const p=N[j],q=N[j+1],l=Math.hypot(q.x-p.x,q.z-p.z),i=p.i;s+=l;if(l<.2)continue;const nx=p.nx+q.nx,nz=p.nz+q.nz,f=(q.x-p.x)*nz-(q.z-p.z)*nx>0,A=f?p:q,B=f?q:p,sec=Math.floor(s/187),k=closed?masonry(p,sec):'m',v=hsh((i+j)*3+7)<.5?'a':'b';L.push({A,B,l,x:(p.x+q.x)/2,z:(p.z+q.z)/2,y:(p.walk+q.walk)/2,k:'w'+k+v,t:tagOf(Math.atan2(nx,nz)),h:hsh(i+j),sl:(B.walk-A.walk)/l,i})}}return L}
export function plan(G){const P=[],Q={O:0,L:PI/2,I:PI,R:-PI/2},h=(x,z)=>terrainH(x,z);let n=0;const rnd=()=>(++n*.6180339)%1-.5;
  const raw=(k,x,z,r,y,o={})=>P.push({k,x,z,r,y:y??h(x,z)+.02,t:o.t||tagOf(r),...o});
  for(const id in GT){const f=GT[id],g=G[id],y=g.y,at=(a,b)=>[g.x+a*Math.cos(g.r)+b*Math.sin(g.r),g.z-a*Math.sin(g.r)+b*Math.cos(g.r)],a=(k,u,v,d='O',o={})=>{const[x,z]=at(u,v);raw(k,x,z,g.r+Q[d]+(o.j||0),o.y,o)};
    a(f.m,0,0,'O',{y,t:'a',o:f.o});if(id==='sukjeong')continue;const T=y+f.h;
    // steps to the wall walk, guard room, banners, board for notices
    if(id==='hongji'){a('stb',f.W+4.4,-1.55,'O',{y:T-.12});a('gdh',17,-16.6,'R');a('flg',5.4,f.D+2.6);a('ntb',-7.6,-12,'I');a('crt',-5,-24,'O',{j:.3});a('hhb',22,-24,'O');a('ogd',-28,0,'O',{y:y-.72,t:'a',o:'홍지문 오간수문'});continue}
    const st=f.h>5.5?'sta':'stb';a(st,-(f.W+4.4),-1.55,'O',{y:T-.12});a('gdh',13.4,-17.4,id==='changui'?'I':'R');a('flg',-(f.W-3),f.D+2.8);a('flg',f.W-4.4,f.D+2.8);a('ntb',-7.4,-15.6,'I');
    if(id==='donui'){a('crt',-6.4,17,'O',{j:.2});a('fwd',7,16.4,'I',{j:.25});a('hhb',-17,-20.4,'O');a('jig',6.6,-22.6,'L');a('hut',19,9.6,'O')}
    if(id==='soui'){a('sye',7.6,16.6,'O',{j:.08});a('jig',-6.6,14,'O');a('fwd',-6,-22,'L',{j:.2});a('hut',-19,9,'O');a('hut',-23,10,'O',{j:.3});a('hhb',-17,-20,'O')}
    if(id==='hyehwa'){a('fwd',6.6,15,'O',{j:-.2});a('jig',-6.4,14.6,'O');a('hhb',-17,-20.4,'O');a('psn',-6,18,'O')}
    if(id==='gwanghui'){a('sye',-7.4,17,'O',{j:-.06});a('jig',7,13.6,'O');a('hut',18,9,'O');a('hut',22.4,9.8,'O',{j:-.3});a('hhb',-17,-20,'O');a('crt',6.8,-24,'I')}
    if(id==='changui'){a('jig',6.2,13,'O');a('psn',-6,14,'O');a('fwd',-5.6,-22,'I',{j:.2})}}
  // five beacons in a row, each for one of the lines of signal fires; one burns in time of peace
  for(let i=0;i<5;i++)raw(i===4?'bsf':'bst',BC.x-18+i*9,BC.z-3.2,0,BY+.02,{t:'a',o:i===2?'목멱산 봉수대':undefined});
  raw('hha',BC.x+22,BC.z+7.6,PI,null);raw('wod',BC.x+12.6,BC.z+7.4,PI,null);raw('jar',BC.x+29,BC.z-1,-PI/2,null);raw('ntb',BC.x-24,BC.z+6,PI/4,null);
  return P}
// marks of the builders: the first stone of a section under the wall at Jangchung
export const MARK=[[2055,1130,'isa',1.5],[2010,1190,'igy',1.35]];
