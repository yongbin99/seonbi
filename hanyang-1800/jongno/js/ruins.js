// Gyeongbokgung about 1800, two centuries after the fire: where the stones lie, the ground under them, the stream and the outer wall.
import {D,pad,splat,terrainH} from './core.js';
import {fr} from './garden.js';
export const R=-.047,K=fr(-530,-948,R); // the middle of the throne hall; x runs east, z south, in metres. Surveyed position
export const at=K.to,LOCAL=K.of,POND=[-131.2,-127,63,56],TOWER=[-97.3,-129.7];
export const GL={t:39.6,p:39.6,m:38.05,h:36.5,g:34.95,s:39.9,o:43.9,w:35.6,n:41.7};
const cl=(v,a,b)=>v<a?a:v>b?b:v,ss=t=>t*t*(3-2*t);
// the old palace stream: x, z, width, depth of the water under the bank. Only the spot of the bridge is known
export const BED=[[-132,-69,.8,.35],[-129,-64,2.0,.5],[-121,-48,2.4,.6],[-112,-24,2.2,.65],[-103,4,2.5,.7],[-95,34,2.3,.7],[-86,62,2.6,.75],[-74,90,2.8,.8],[-60,112,3.2,.95],[-46,126,3.8,1.2],[-32,133.5,5,1.45],[-20,136.6,7.4,1.7],[-14,137,9.7,1.8],[0,137,9.7,1.85],[14,137,9.7,1.85],[20,137.6,8.4,1.6],[28,139,6.8,1.1],[36,141,7.4,.6],[44,143,10,.5],[52,145.5,12,.45],[60,147.5,9,.45],[66,149,3,.42],[69,150,.6,.4]];
// trodden paths, the same lines as in blend/gyeongbok.py
export const WAYS=[[[25.5,302],[25.5,284],[20,268],[8,240],[3,205],[1.5,176],[1,146]],[[25.5,284],[36,276],[46,268]],[[1,130],[0,110],[0,96],[0,82],[-1,55],[0,34]],[[-2,33],[-22,34],[-31,26],[-33,0],[-40,-40],[-52,-90],[-62,-120],[-66,-129.7]],[[-52,-90],[-20,-84],[20,-88],[24.5,-84]],[[-33,0],[-55,-30],[-62,-62]],[[-62,-122],[-62,-160],[-70,-195],[-88,-225],[-112,-252],[-128,-276]],[[-62,-170],[-20,-190],[30,-178],[70,-160],[92,-150]],[[46,268],[62,262],[86,240],[104,214],[112,196]],[[112,196],[112,150],[96,60],[60,20],[34,2]]];
// the outer wall as surveyed, in world metres. Gaps are the gates
export const WALL=[[[-563.2,-659.2],[-600.2,-659.4],[-741.8,-666.6],[-754.7,-675.7],[-784.3,-893.9],[-786.2,-920.4]],[[-787.4,-937.6],[-790.9,-964.4],[-792.1,-980],[-802,-1089.5],[-808.7,-1194.3],[-815.7,-1433.1],[-799.7,-1442.9],[-798.9,-1468],[-783.6,-1473.6],[-668.4,-1500.8]],[[-652.4,-1504.6],[-573.5,-1520.6],[-317.6,-1476.2],[-260.3,-1354.1],[-263.2,-1224.9],[-292.1,-1107.6],[-312.2,-1108.4],[-313.8,-1075.7],[-324.4,-1075.1],[-323.9,-1054.2],[-315.4,-1054.1],[-316.7,-1000.4],[-321.4,-910.1]],[[-322.2,-895.7],[-321.7,-880.8],[-323.9,-751.5],[-329.3,-740],[-325.1,-728.5],[-324.9,-716.8],[-341.8,-698.7],[-365.2,-666.8],[-411.2,-659.2],[-425.9,-658.2],[-515.7,-656.8]],[[-520.6,-657.1],[-528.6,-657.9]]];
export const GATES=[[-786.8,-929,-Math.PI/2-.075,'영추문 터'],[-660.4,-1502.7,Math.PI-.232,'신무문 터'],[-321.8,-902.9,Math.PI/2-.05,'건춘문 터']];
// cleared ground: [x0,z0,x1,z1,kind]; 1 grass without trees, 2 bare or built over
export const OPEN=[[-52,-46,52,96,1],[-11,90,11,284,1],[-26,226,86,287,1],[-44,-262,-28,-250,0],[-203,-192,-56,-62,1],[-62,-74,34,-44,1],[10,-94,36,-70,1],[-146,-300,-108,-262,1],[80,-164,106,-136,1],[82,148,128,206,1],[-24,120,24,154,1],[24,130,72,160,1],[-262,-140,-196,-92,1],
 [-30,-29,30,33,2],[-195.4,-184.2,-67.2,-69.8,2],[31,229,78,268,2]];
const near=(L,x,z,w)=>{for(let i=1;i<L.length;i++){const[ax,az]=L[i-1],dx=L[i][0]-ax,dz=L[i][1]-az,t=cl(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz),0,1);if(Math.hypot(x-ax-dx*t,z-az-dz*t)<w)return true}return false};
export const REEDS=(()=>{const o=[];for(let i=0;i<150;i++){const t=(i*.618034)%1,k=17+t*5.4,j=Math.floor(k),f=k-j,a=BED[j],b=BED[Math.min(j+1,BED.length-1)],h=(i*.7548777)%1,w=(a[2]+(b[2]-a[2])*f)/2+.5,s=h<.5?-1:1,v=(h*2)%1;o.push([a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f+s*w*(k>19.4?v:1-.5*v*v),14,(i*.5698)%1,.8+.5*((i*.417)%1)])}return o})();
export const onWay=(x,z,w=1.3)=>WAYS.some(L=>near(L,x,z,w)),inBed=(x,z,e=0)=>{for(let i=1;i<BED.length;i++)if(near([BED[i-1],BED[i]],x,z,(BED[i][2]+BED[i-1][2])/4+e))return true;return false};
export function ruins(){const p=(x,z,w,d,y,m)=>pad(...K.to(x,z),w,d,R,y,m),n=D.sN,W=D.W;
  p(0,2,58,62,GL.t,14);p(-131.2,-127,132,118,GL.p,9);p(0,90,20,15,GL.m,8);p(0,176,20,15,GL.h,8);p(-2.4,290,56,22,GL.g,10);p(0,-57,34,18,GL.s,7);p(24,-78,8,9,40.35,5);p(-128,-280,20,16,GL.o,9);p(92,-150,9,9,GL.n,5);p(54,248,52,40,GL.w,7);
  const[mx,mz]=[53,145.6];p(mx,mz,24,8,35.62,12);const[cx,cz]=K.to(mx,mz);for(let j=-12;j<=12;j++)for(let i=-14;i<=14;i++)D.built[(Math.floor((cz-W.z0)/2)+j)*n+Math.floor((cx-W.x0)/2)+i]=0;
  // stream: levels fall from the pond to the marsh below the bridge
  const q=[],P=[],w=[],g=[],dd=[];for(let i=1;i<BED.length;i++){const a=BED[i-1],b=BED[i],k=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/4));for(let j=0;j<k;j++)q.push(a.map((v,c)=>v+(b[c]-v)*j/k))}q.push(BED.at(-1));
  let y=1e9;q.forEach(([x,z,b,d],i)=>{const u=K.to(x,z),f=x>-90?0:1,o=f*(.7*Math.sin(i*.9)+.35*Math.sin(i*2.1+1))*Math.min(1,i/4);u[0]+=o;const t=terrainH(...u)-.06;y=Math.min(y-.006,t-d);P.push(...u);w.push(b+(f?.4*Math.sin(i*1.3):0)*Math.min(1,i/4));g.push(t);dd.push(Math.max(.3,t-y+.1))});
  W.streams.push({n:'경복궁 금천',nat:1,d:.8,dd,p:P,w,g});D.sweep=x=>{const f=(a,b,c,d,k)=>{x.fillStyle=`rgba(255,60,0,${k})`;x.beginPath();for(const q of[[a,b],[c,b],[c,d],[a,d]]){const u=K.to(...q);x.lineTo((u[0]-W.x0)/2,(u[1]-W.z0)/2)}x.fill()};f(31.5,229.5,77.5,267.5,.9);f(30,269,50,287,.35)};
  D.dig=x=>{x.strokeStyle='rgb(0,255,0)';x.globalCompositeOperation='lighter';x.lineCap='butt';for(let i=2;i<w.length-1;i++){x.lineWidth=(w[i]/2+w[i-1]/2+2.3)/2;x.beginPath();x.moveTo(...[0,1].map(c=>(P[i*2-2+c]-(P[i*2+c]-P[i*2-2+c])*.12-(c?W.z0:W.x0))/2));x.lineTo(...[0,1].map(c=>(P[i*2+c]+(P[i*2+c]-P[i*2-2+c])*.12-(c?W.z0:W.x0))/2));x.stroke()}x.globalCompositeOperation='source-over'}}
// the broken outer wall of the earlier version
export const oldGb=(k,cx,cz)=>k===3&&cx>-850&&cx<-240&&cz>-1540&&cz<-640;
// marks on a grid of one metre: 0 wild, 1 grass only, 2 clear
export function marks(sites){const x0=-292,z0=-590,w=580,h=920,M=new Uint8Array(w*h),set=(x,z,v)=>{const i=Math.floor(x-x0),j=Math.floor(z-z0);if(i>=0&&j>=0&&i<w&&j<h&&M[j*w+i]<v)M[j*w+i]=v};
  for(const[a,b,c,d,v]of OPEN)for(let x=a+.5;x<c;x++)for(let z=b+.5;z<d;z++)set(x,z,v);
  const line=(L,r,v)=>{for(let i=1;i<L.length;i++){const[ax,az]=L[i-1],l=Math.hypot(L[i][0]-ax,L[i][1]-az);for(let t=0;t<=l;t+=.7){const x=ax+(L[i][0]-ax)*t/l,z=az+(L[i][1]-az)*t/l;for(let a=-r;a<=r;a+=.7)for(let b=-r;b<=r;b+=.7)if(a*a+b*b<=r*r)set(x+a,z+b,v)}}};
  for(const L of WAYS){line(L,2.6,1);line(L,.8,2)}for(let i=1;i<BED.length;i++){line([BED[i-1],BED[i]],BED[i][2]/2+3,1);if(i<17)line([BED[i-1],BED[i]],BED[i][2]/2+.3,2)}
  for(const S of sites){if(!S.e)continue;const wl=/^w[a-e]$/.test(S.k),m=wl?3.5:2.2;for(const[e,v]of[[m,1],[wl?.2:.4,2]])for(let a=-S.e[0]-e;a<=S.e[0]+e;a+=.7)for(let b=-S.e[1]-e;b<=S.e[1]+e;b+=.7){const c=b+(S.e[2]||0);set(...LOCAL(S.x+a*S.c+c*S.sn,S.z-a*S.sn+c*S.c),v)}}
  return(x,z)=>{const[a,b]=LOCAL(x,z),i=Math.floor(a-x0),j=Math.floor(b-z0);return i>=0&&j>=0&&i<w&&j<h?M[j*w+i]:0}}
