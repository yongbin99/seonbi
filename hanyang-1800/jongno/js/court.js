// Layout of Changgyeonggung, shared by the ground and the buildings. x runs east from its throne hall, z south, in metres.
import {D,pad,terrainH} from './core.js';
import {A,W,fr} from './garden.js';
export const G=fr(329,110.5,-.0472),GR=A-.0472;
export const at=(x,z)=>W(...G.to(x,z));
// levels: throne court, back lane, reception court, residence court, upper court, hill
export const LC={gate:32.7,c:33.9,b:35.5,h:37.4,r:38.5,r2:39.6,t:41,j:45,y:36.9,i:37.8,m:35.5,s:41.2,p:45.1};
// partition walls of the earlier version that would cross a rebuilt court
export const oldWall=(X,Z,m)=>{const[x,z]=LOCAL(X,Z);return[...YARD,[56,-24,63,24],[-117,-134,-52,-121],[-109,-187,-99,-179],[126,-24,130,24]].some(([a,b,c,d])=>x>a-m&&x<c+m&&z>b-m&&z<d+m)};
const cl=(v,a,b)=>v<a?a:v>b?b:v;
// paved and earthen courts [x0,z0,x1,z1], also kept clear of trees
export const YARD=[[62.6,-24.2,71.7,24.2],[82.1,-24.2,126,24.2],[-17,-17.1,56,17.1],[-37.6,-22,-18,24.5],[-60.8,-33,-38,7.6],[-93,-68,-38.4,-34],[-117,-121.3,-52,-81],[-114,-169.6,-67,-133.8],[-43,-117.8,-1.6,-88.4],[-20.8,24.3,8,60],[-103.2,12.2,-81,45]];
export function courts(){const p=(x,z,w,d,y,m)=>pad(...at(x,z),w,d,GR,typeof y==='function'?(a,b)=>y(x+a,z+b):y,m),B=D.W.buildings,L=LC;
  p(127.5,-2.5,10,18,33.6,4);p(65.5,0,7,50,L.gate,3);p(20.5,0,70,47,L.c,3);
  p(-52.5,-10.5,17,41,L.h,4);p(-28,.5,18,45,L.b,2);p(-5,41.5,30,32,L.m,5);
  p(-66,-51,53,33,x=>x>-64?L.r:L.r+cl((-64-x)/11,0,1)*(L.r2-L.r),5);
  p(-12.7,-103,18,26,L.y,4);p(-34,-103,14,27,L.i,3.5);
  p(-85,-150,58,37,(x,z)=>L.j-cl((z+139)/8,0,1)*.65,14);p(-84.5,-100,65,42,L.t,4);p(-83,-125.6,58,4.6,(x,z)=>L.t-.2+cl((-121-z)/8.4,0,1)*3.45,3);
  p(-92.2,28,20,30,L.s,5);p(-104,-183,8,7,L.p,6);
  // the earlier version stands on the same ground
  for(const[n,y]of[['明政殿',L.c+.1],['文政殿',L.m+.1],['崇文堂',L.b+.1],['涵仁亭',L.h+.1],['歡慶殿',L.r+.1],['景春殿',L.r2+.1],['通明殿',L.t+.1],['養和堂',L.t+.1],['慈慶殿',L.j+.1],['壽康齋',L.s+.1]]){const o=B.find(b=>b.s===n);if(o)o.y=y}
  for(const o of B){if(o.n==='명정전 행각')o.y=L.c+.1;else if(o.n==='전각(추정)'||o.s==='迎春軒'){const[x,z]=LOCAL(o.x,o.z);if(x>-122&&x<8&&z>-192&&z<62)o.y=terrainH(o.x,o.z)+.12}}}
const[ox,oz]=at(0,0),ca=Math.cos(GR),sa=Math.sin(GR);
export const LOCAL=(x,z)=>[(x-ox)*ca-(z-oz)*sa,(x-ox)*sa+(z-oz)*ca];
