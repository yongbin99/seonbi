// Gaecheon, the stream through the city, with its bridges, about 1800: where the banks, bridges, steps and shops stand.
import {D,terrainH,clamp,sst,lerp} from './core.js';
const PI=Math.PI,at=(o,a,b)=>[o.x+a*Math.cos(o.r)+b*Math.sin(o.r),o.z-a*Math.sin(o.r)+b*Math.cos(o.r)],off=(o,x,z)=>[(x-o.x)*Math.cos(o.r)-(z-o.z)*Math.sin(o.r),(x-o.x)*Math.sin(o.r)+(z-o.z)*Math.cos(o.r)];
// the bridges known by name: place, turn, half width of the deck, width of the channel between the abutments, height of the bank, model. The second axis runs across the stream, to the south
const BR=[['mojeon','bra',8,10.9,.117],['gwangtong','gwt',15.4,12.24,.092],['jangtong','brb',7,16.4,.1],['supyo','sup',7.5,23.4,0],['harang','brc',7,24.6,-.096],['hyogyeong','brc',7,24.6,-.083],['majeon','brc',7,24.6,-.088]];
export const FR={};export const P_=(k,a,b)=>at(FR[k],a,b),O_=(k,x,z)=>off(FR[k],x,z);
export const X0=-352,X1=1664;
// the middle line of the stream at a place given by x: point, half width, height of the bank, direction
let ST=null;
export function mid(x){const s=ST||(ST=D.W.streams[0]),p=s.p;let lo=0,hi=s.w.length-1;while(hi-lo>1){const m=(lo+hi)>>1;p[m*2]<=x?lo=m:hi=m}const t=clamp((x-p[lo*2])/(p[hi*2]-p[lo*2]),0,1),m=(a,b)=>lerp(a,b,t),i=clamp(lo,3,s.w.length-5);return{x,z:m(p[lo*2+1],p[hi*2+1]),w:m(s.w[lo],s.w[hi])/2,g:m(s.g[lo],s.g[hi]),r:Math.atan2(-(p[i*2+7]-p[i*2-5]),p[i*2+6]-p[i*2-6])}}
// a point on a bank: q=1 the south side, -1 the north side; e metres back from the edge of the water wall
export function bank(x,q,e=0){const m=mid(x),d=q*(m.w+e);return{x:x+Math.sin(m.r)*d,z:m.z+Math.cos(m.r)*d,g:m.g,r:q>0?m.r+PI:m.r}}
// the value of x to give to bank() for a spot on the edge whose own x is known
export const edge=(x,q)=>{const m=mid(x);return x-q*Math.sin(m.r)*m.w};
export const along=(x,z)=>{if(x<X0-30||x>X1+30)return 1e9;const m=mid(x);return Math.abs(z-m.z)*Math.cos(m.r)-m.w};// metres from the edge of the channel, negative over the water
// where the sand by the wall is wider and higher, with room for a shelter
const HUT=[['supyo',7.4,-1],['supyo',-7.6,1],['harang',7.4,1],['hyogyeong',-7.4,-1],['majeon',-7.6,1]];
export const bar=(x,q)=>{let b=0;for(const[k,a,e]of HUT){const f=FR[k];if(f&&e===q&&Math.abs(x-f.x-a)<15)b=Math.max(b,1-sst(6,14,Math.abs(x-f.x-a)))}return b};
// behind the abutments of the bridges the plain wall of the channel stands back
export const back=x=>Object.values(FR).some(f=>Math.abs(x-f.x)<f.hw+7)?.5:0;
export const MOUTH=[];export const PATH=[];// where smaller streams come in; the trodden way along the banks
const dl=(L,x,z)=>{let d=1e9;for(let i=1;i<L.length;i++){const[a,b]=L[i-1],u=L[i][0]-a,v=L[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const onPath=(x,z,e=0)=>{for(const L of PATH)if(x>L.x0-6&&x<L.x1+6&&dl(L,x,z)<1.8+e)return true;return false};
export const byBridge=(x,z,e=0)=>{for(const k in FR){const f=FR[k];if(Math.abs(x-f.x)+Math.abs(z-f.z)>70+e)continue;const[a,b]=off(f,x,z);if(Math.abs(a)<f.hw+7+e&&Math.abs(b)<f.c/2+9+e)return true}return false};
export const byShops=(x,z,e=0)=>{const[a,b]=off(FR.gwangtong,x,z);return Math.abs(a)<17.5+e&&Math.abs(b)<43+e};
export const inZone=(x,z,e=0)=>x>X0-e&&x<X1+e&&along(x,z)<7.5+e||byShops(x,z,e)||byBridge(x,z,e);
// earlier houses that give way to the shops, the way along the water and the ends of the bridges
export const taken=(x,z,r)=>{const e=r*.55;if(x<X0-20||x>X1+20)return false;if(along(x,z)<2.6+e||onPath(x,z,e-.4))return true;const[a,b]=off(FR.gwangtong,x,z);if(Math.abs(a)<17+e&&Math.abs(b)<36+e*.6)return true;for(const k in FR){const[a,b]=off(FR[k],x,z);if(Math.abs(a)<3+e&&Math.abs(b)<FR[k].c/2+10+e)return true}return false};
export function gaecheon(){const W=D.W,s=ST=W.streams[0],n=s.w.length;
  for(const[k,m,w,c,r]of BR){const b=W.bridges.find(b=>b.n===k),q=mid(b.x);FR[k]={x:b.x,z:q.z,r:-r,y:b.y,hw:w/2,c,m};b.z=q.z;const p=W.places.find(p=>p.id===k);if(p){p.x=b.x;p.z=q.z}
    for(let i=0;i<n;i++){const d=Math.abs(s.p[i*2]-b.x),t=1-sst(w/2+4,w/2+30,d);if(t>0)s.w[i]=lerp(s.w[i],c+.06,t);if(d<w/2+12)s.g[i]=lerp(s.g[i],b.y,1-sst(w/2+3,w/2+12,d))}}
  // the smaller streams that join on the way
  W.streams.forEach((o,k)=>{if(!k||o.dd&&o.p.length<8)return;const e=o.w.length;for(const[i,j]of[[0,Math.min(3,e-1)],[e-1,Math.max(0,e-4)]]){const x=o.p[i*2],z=o.p[i*2+1];if(x<X0||x>X1||along(x,z)>4)continue;const q=o.p[j*2+1]>mid(x).z?1:-1,dx=o.p[j*2]-x,dz=o.p[j*2+1]-z,l=Math.hypot(dx,dz)||1;
    // where its middle line cuts the edge of the bank and the way along it
    const cut=f=>{let t=-8;for(let v=-8;v<14;v+=.25){if(along(x+dx/l*v,z+dz/l*v)*1<f)t=v}return[x+dx/l*(t+.12),z+dz/l*(t+.12)]};const A=cut(0),B=cut(5.6);MOUTH.push({x:A[0],z:A[1],q,w:o.w[i],b:B,dx:dx/l,dz:dz/l})}});
  // lanes: the ones drawn from modern streets are led to the old bridges, and people walk along both banks from bridge to bridge
  const R=W.roads,F=k=>FR[k],N=(k,q,e=5.6)=>at(F(k),0,q*(F(k).c/2+e)),rd=(i,x,z)=>Math.hypot(R[i].p[0]-x,R[i].p[1]-z)<2?R[i]:R.find(r=>Math.hypot(r.p[0]-x,r.p[1]-z)<2);
  const way=(a,b,q)=>{const L=[];for(let x=a;x<=b+.01;x+=(b-a)/Math.max(1,Math.round((b-a)/9))){const p=bank(x,q,5.4+.7*Math.sin(x*.07+q)*Math.min(1,...MOUTH.map(m=>m.q===q?sst(5,16,Math.abs(m.x-x)):1)));L.push([x===a||x>b-.1?p.x:p.x,p.z])}return L};
  let r=rd(1140,241.4,127.4);if(r)r.p=[241.4,127.4,241.4,142,250,150.6,...N('jangtong',-1)];R.push({n:'',w:3.6,c:3,p:[...N('jangtong',1),...at(F('jangtong'),1,24),266.5,207.2]});
  r=rd(1856,1102.7,143.7);if(r)r.p=[1102.7,143.7,1103.6,bank(1103.6,-1,5.4).z];
  r=rd(1876,827.2,160.5);if(r)r.p=[827.2,160.5,828,bank(828,-1,5.4).z];
  r=R.find(r=>r.p.some((v,i)=>!(i&1)&&Math.abs(v-1221.9)<.2&&Math.abs(r.p[i+1]-135.8)<.2));if(r){const i=r.p.findIndex(v=>Math.abs(v-1221.9)<.2),b=r.p.slice(i+4);r.p=r.p.slice(0,i+2);R.push({n:r.n,w:r.w,c:r.c,p:[1217.6,bank(1217.6,1,5.4).z,...b]})}
  W.bridges=W.bridges.filter(b=>![829.8,1100.9,1220.2].some(x=>Math.abs(b.x-x)<.6&&Math.abs(b.z-mid(x).z)<14));
  const K=Object.keys(FR).map(k=>[k,F(k).x]);for(const q of[-1,1])for(let i=0;i<K.length-1;i++){const L=way(K[i][1],K[i+1][1],q);L[0]=N(K[i][0],q);L[L.length-1]=N(K[i+1][0],q);PATH.push(L);R.push({n:'',w:3,c:4,p:L.flat()})}
  for(const k of['harang','hyogyeong','jangtong'])R.push({n:'',w:4,c:3,p:[...N(k,-1),...at(F(k),0,0),...N(k,1)]});
  for(const L of PATH){L.x0=Math.min(...L.map(p=>p[0]));L.x1=Math.max(...L.map(p=>p[0]))}
  // logs across the mouths of the smaller streams, for the people on the bank
  for(const m of MOUTH){const p=bank(edge(m.b[0],m.q),m.q,5.4);const o={x:p.x,z:p.z,y:p.g+.03,r:mid(m.b[0]).r,L:m.w/Math.max(.55,Math.abs(m.dz))+1.2,W:2.9,lg:1},b=W.bridges.find(b=>!b.n&&b.W<3.3&&Math.hypot(b.x-p.x,b.z-p.z)<8);if(b)Object.assign(b,o);else W.bridges.push(o)}
  // houses that would stand on the way itself
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10;if(x<X0||x>X1||Math.abs(z-150)>90)continue;if(along(x,z)<6||onPath(x,z,3)){h[0]=9e5;h[1]=9e5}}
  const sweep=D.sweep,px=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()};
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.8)';for(const L of PATH)px(c,L,3.6);for(const k in FR){const f=F(k),e=f.c/2;c.strokeStyle='rgba(255,60,0,.9)';px(c,[at(f,0,-e-14),at(f,0,-e)],f.hw*1.7);px(c,[at(f,0,e),at(f,0,e+14)],f.hw*1.7)}
    px(c,[at(F('jangtong'),0,8),at(F('jangtong'),1,24),[266.5,207.2]],4);px(c,[[241.4,127.4],[241.4,142],[250,150.6],N('jangtong',-1)],4);c.lineCap='butt';px(c,[P_('gwangtong',0,-44),P_('gwangtong',0,44)],21);c.restore()}}
// what stands where
export function plan(){const P=[],T_={F:0,B:PI,R:PI/2,L:-PI/2},TG={F:'a',B:'c',R:'b',L:'d'};let n=0;const rnd=()=>(++n*.6180339)%1-.5,h=(x,z)=>terrainH(x,z);
  const w=(k,x,z,r,y,t,o={})=>P.push({k,x,z,r,y,t,...o}),a=(F,k,s,v,f='F',y=null,j=0)=>{const[x,z]=P_(F,s,v);w(k,x,z,FR[F].r+T_[f]+j,y,TG[f])};
  for(const k in FR){const f=FR[k];w(f.m,f.x,f.z,f.r,f.y,'a',{br:1})}
  {const f=FR.supyo,[x,z]=at(f,-9.4,-1.4);w('gau',x,z,f.r+.0,f.y,'a')}
  // walls along both banks, in runs between the bridges and the mouths of the smaller streams
  const gap=q=>[...Object.values(FR).map(f=>{const h=(f.m==='gwt'?7.35:f.hw)+.04,A=at(f,-h,q*f.c/2),B=at(f,h,q*f.c/2);return[edge(A[0],q),edge(B[0],q)]}),...MOUTH.filter(m=>m.q===q).map(m=>{const e=m.w/2/Math.max(.55,Math.abs(m.dz))+.1;return[edge(m.x-e,q),edge(m.x+e,q)]}),[-1e9,X0],[X1,1e9]].sort((a,b)=>a[0]-b[0]);
  const stairs=[[-52,1],[-101,-1],[22,1],[150,-1],[243,1],[292,-1],[430,1],[560,-1],[611,1],[652,-1],[770,1],[930,-1],[1010,1],[1190,1],[1330,-1],[1480,1],[1598,-1]];
  for(const q of[-1,1]){const G=gap(q);for(let i=1;i<G.length;i++){const a0=G[i-1][1],a1=G[i][0];if(a1-a0<1.2)continue;const L=(a1-a0)*1.004,c=Math.max(1,Math.ceil(L/6.06));for(let j=0;j<c;j++){let u=c===1?(a0+a1)/2:a0+3.03+(a1-a0-6.06)*j/(c-1);const e=-.05-.012*(j%2),A=bank(u-2.6,q,e),B=bank(u+2.6,q,e),x=(A.x+B.x)/2,z=(A.z+B.z)/2,r=Math.atan2(-(B.z-A.z),B.x-A.x)+(q>0?PI:0);if(a1-a0<6)u=(a0+a1)/2;
      w(['ema','emb','ema','emc','emb'][(i+j*3+(q>0))%5],x,z,r,mid(u).g,q>0?'c':'a',{sl:Math.atan2(B.g-A.g,5.2)*(q>0?-1:1)})}}}
  const free=(x,q,e)=>gap(q).every(([u,v])=>x+e<u||x-e>v),bed=(k,x,q,e=0,y=-2.96,j=0)=>{const p=bank(x,q,-e-.06);w(k,p.x,p.z,p.r+j,p.g+y,q>0?'c':'a',{bed:1})};
  for(const[x,q]of stairs)if(free(x,q,3)){const p=bank(x,q,-.1);w('ems',p.x,p.z,p.r,p.g,q>0?'c':'a',{bed:1});}
  // sand and pebbles at the foot of the walls, washing places by some of the steps
  const wash=[[-46.4,1],[-107,-1],[27.6,1],[144.6,-1],[436,1],[554,-1],[616.6,1],[776,1],[924,-1],[1016,1],[1196,1],[1486,1]];
  for(let x=X0+14,i=0;x<X1-8;x+=11.5+((i*.618)%1)*13,i++){const q=i%5===2||i%5===4?1:-1;if(free(x,q,5)&&![...stairs,...wash].some(s=>s[1]===q&&Math.abs(s[0]-x)<9.5))bed(i%3?'gba':'gbb',x,q,0,-3.0-.05*((i*.37)%1))}
  for(const[x,q]of wash)if(free(x,q,3.6))bed('wsh',x,q,.05,-2.94);
  const top=(k,x,q,e,r=0,y=0)=>{const p=bank(x,q,e);w(k,p.x,p.z,p.r+r,h(p.x,p.z)+y,q>0?'c':'a')};
  for(const[x,q]of[[-60,1],[-114,-1],[36,1],[136,-1],[444,1],[622,1],[784,1],[916,-1],[1024,1],[1204,1]])if(free(x,q,4))top('dry',x,q,9.2+rnd(),.06*rnd());
  // men of the dredging office at work below Supyogyo
  for(const[x,q]of[[684,1],[699,1],[713,1]])top('dre',x,q,2.7,PI+.2*rnd(),-.02);
  // people without a house, under the bridges and at the foot of the walls
  for(const[k,s,q]of HUT){const f=FR[k],[x,z]=at(f,s,q*(f.c/2-2.1));w('hut',x,z,f.r+(q>0?PI:0)+.12*rnd(),f.y-2.74,q>0?'c':'a',{bed:1})}
  // Gwangtonggyo: pictures on both rails, folding screens, sheets on mats
  const G='gwangtong',y=FR[G].y+.3,g=(k,s,v,f,j=0,y_=y)=>a(G,k,s,v,f,y_,j);
  for(const[k,v]of[['pca',-4.82],['pcb',-.96],['pcc',4.82]])g(k,-6.98,v,'R');for(const[k,v]of[['pcb',-4.82],['pcc',.97],['pca',4.82]])g(k,6.98,v,'L');
  g('msh',-5.4,2.0,'R',.05);g('msh',5.3,-1.9,'L',-.06);g('sca',-9.6,-9.4,'R',.28,null);g('scb',9.4,-10.2,'L',-.22,null);g('sca',9.5,9.9,'L',.2,null);g('msh',-9.2,10.2,'R',.1,null);g('msh',9.2,-13.6,'L',-.1,null);g('scb',-9.6,14,'R',-.2,null);
  const row=(s,f,v0,ks)=>{for(let i=0;i<ks.length;i++)a(G,ks[i],s,v0+3.6+i*7.2,f);a(G,'rf',s,v0,'R');a(G,'rf',s,v0+ks.length*7.2,'L')};
  row(-14.05,'R',-41.6,['pbc','pbb','pba']);row(14.05,'L',-41.6,['pbd','pbe','pba']);row(-14.05,'R',18.4,['pba','pbd','pbc']);row(14.05,'L',18.4,['pbb','pba','pbe']);
  // the storyteller by Supyogyo
  a('supyo','stm',-10.5,-17.6,'R',null,.3);
  return P}
