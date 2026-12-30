// Layout of Jongmyo about 1800, shared by the ground and the buildings. x runs east from the middle of the main hall, z south, in metres.
import {D,pad,terrainH} from './core.js';
import {fr} from './garden.js';
const J=967.85,K=-543.85,R=-.4014;
export const G=fr(J-7.4*Math.cos(R),K+7.4*Math.sin(R),R); // the hall was four chambers shorter than today, at its east end
export const V=fr(...G.to(-136.8,-64.2),R-.105);          // second hall, turned a little
export const H=fr(...G.to(169.1,148.4),R-.96);            // incense house
export const M=fr(...G.to(181.2,262.6),R+.6283);          // main gate
export const F_={G,V,H,M},LOCAL=G.of,at=G.to;
// ground levels: main court, second hall's court, kitchen side, preparation yard, incense house, main gate
export const LJ={c:33.4,v:37.7,k:32.9,r:30.2,h:28.75,m:26.95,g:32.0,vg:37.0},CX=58.2,VX=37.5;
// ponds: x, z, width, depth, level
export const POND=[['pa',138,232,14,10.5,28.75],['pb',161,193,16,13.6,28.75],['pc',103,133,9.5,8,30.25]];
// bare yards [x0,z0,x1,z1] in the shrine frame, and the lines of the paved ways (the same as in blend/jongmyo.py)
export const YARD=[[-58,-19,58,80],[59,-42,95,-3],[96,-31,106,-21],[58,-3,78,46],[85,66,122,94]];
export const WAYS=[[2.4,[178.1,258.3],[171,243],[160,226],[152,211],[147,196],[146,180],[143.5,165],[141,154],[134,141],[126,130],[117,121],[108,115.5]],[1.2,[108,115.6],[92,110],[74,106],[50,103],[25,102],[9,99.5],[1.5,94],[0,86]],[1.2,[141,154],[139,138],[136,122],[134,104],[132.5,90],[129.5,81.5],[125,79.5]],[1.2,[83.4,77],[77,71],[71,60],[68,50],[65.5,42.5],[62,39.2]],[1.2,[146,180],[152,176],[160,171],[167.5,168]],[1.2,[8,99.4],[-10,103],[-34,104],[-58,99],[-80,86],[-101,68],[-118,48],[-129,27],[-138,8],[-142.3,-10.6]]];
const cl=(v,a,b)=>v<a?a:v>b?b:v,ss=t=>t*t*(3-2*t);
export function shrine(){const W=D.W,B=n=>W.buildings.find(b=>b.n===n||b.s===n),p=(f,x,z,w,d,y,m)=>pad(...f.to(x,z),w,d,f.r,typeof y==='function'?(a,b)=>y(x+a,z+b):y,m),L=LJ;
  p(G,0,30,122,106,(x,z)=>L.c+ss(cl((-9-z)/6,0,1))*1.5-cl((z-54)/24,0,1)*1.35,8);
  p(V,0,17,78,74,(x,z)=>L.v+ss(cl((-9-z)/6,0,1))*1.1-cl((z-37)/12,0,1)*.65,8);
  p(G,79,-20,38,48,L.k,6);p(G,101,-26,12,12,L.k-.5,4);p(G,68,22,16,46,L.k,4);p(G,103.5,80,38,30,L.r,6);p(H,2,3,42,20,L.h,5);p(M,0,0,15,10,L.m,5);p(G,-24,91,18,9,terrainH(...G.to(-24,91)),4);p(V,-20,58,17,8,terrainH(...V.to(-20,58)),4);
  for(const[,x,z,w,d,y]of POND)p(G,x,z,w+4,d+4,y,5);
  // the earlier version stands on the same ground
  const o=B('종묘 정전');o.y=L.c+.1;const v=B('영녕전');v.y=L.v+.4;for(const n of['공신당','정전 남신문','영녕전 남신문','전사청','재실','재실 문','향대청','공민왕 신당','종묘 외대문']){const b=B(n);if(b)b.y=terrainH(b.x,b.z)+.1}}
// boundary walls of the earlier version that the rebuilt ones replace
export const oldJm=(X,Z)=>{const[x,z]=G.of(X,Z);if(x>-64&&x<96&&z>-47&&z<87||x>83&&x<125&&z>63&&z<96)return true;return x<-97&&x>-183&&z>-87&&z<-2};
