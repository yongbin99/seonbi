// Layout of the rear garden, shared by the ground, the stream, the trees and the buildings. Positions in metres from the throne hall.
import {D,U,pad,terrainH} from './core.js';
import {POND as SP} from './nammun.js';
export const A=.1047;const HX=713.76,HZ=-1048.86,CA=Math.cos(A),SA=Math.sin(A);
export const W=(x,z)=>[HX+x*CA+z*SA,HZ-x*SA+z*CA],LOC=(x,z)=>[(x-HX)*CA-(z-HZ)*SA,(x-HX)*SA+(z-HZ)*CA];
export const fr=(x,z,r)=>{const c=Math.cos(r),s=Math.sin(r);return{x,z,r,to:(a,b)=>[x+a*c+b*s,z-a*s+b*c],of:(u,v)=>[(u-x)*c-(v-z)*s,(u-x)*s+(v-z)*c]}};
export const B=fr(183.8,-231.5,.2967); // the lotus pond and everything on its axis
export const LV={b:46.1,j:50.1,y:45.9,a:49.7,e:51,w:52.2,d:59.6,s1:56.9,s2:55,s3:53,o:72.3,t:73.4};
// trodden paths: the same lines as in blend/huwon.py
export const TRAIL={p:[[[210,-76],[197,-106],[193,-116],[196,-124],[197,-144],[212,-160],[220,-169],[220,-181],[218,-188],[216,-197],[216,-207]],[[221,-236],[233,-248],[234,-290],[234,-331]],[[234,-329],[236,-350],[240,-404],[246,-418],[258,-436],[256,-448],[248,-454],[244,-466],[240,-478],[231,-486],[226,-492],[219,-497],[212,-496.5]],[[234,-329.8],[224,-329.4],[206,-331.5],[196,-334],[192.2,-341],[191.6,-352],[191.5,-364],[198,-369.5],[216,-370.5]],[[219,-497],[219.4,-507],[217.5,-521],[207,-530],[203,-540],[206,-561]],[[219,-497],[210,-490],[203,-478],[200,-475.5]],[[206,-561],[190,-567],[172,-570.5]],[[206,-561],[210,-593],[213,-637],[217,-689],[216,-705],[214.5,-737],[211,-757],[200,-766],[190.5,-770.5],[183.5,-764]],[[217,-689],[211,-688],[198,-683],[188,-678]],[[183.5,-764],[176,-767],[166,-771],[160.5,-772.6]],[[200,-766],[196.5,-776],[196.5,-787]],[[196.5,-787],[187,-790],[176,-790]],[[166,-771],[168.5,-776],[170,-780.5]],[[172,-570.5],[150,-580],[120,-592],[60,-611],[20,-619],[-8,-622]]],bridges:[]};
// openings cut in the ground for water: x, z, turn, half width, half depth, radius, front limit
const P=[[...B.to(0,0),B.r,17.27,14.72,99,99],[210.6,-351.8,-.0997,15.52,11.77,99,99],[168.6,-357.5,-.0997,6.67,8.22,99,99],[211.8,-504.3,0,5,5,4.96,.02],[211.8,-515.8,0,3.52,3.52,99,99],[224.5,-474,0,4.52,4.52,99,99],[235.5,-459,0,5.5,5.5,5.48,99],[244.5,-441.5,0,5.02,4.52,99,99],[183,-774.6,0,1.35,2.0,99,99]];
const P2=[[221.269,-3.710,-.0472,2.62,6.42,99,99]];// the railed pond in Changgyeonggung (court.js)
const P3=[[138,232,7,5.25],[161,193,8,6.8],[103,133,4.75,4]].map(([a,b,w,d])=>{const c=Math.cos(-.4014),s=Math.sin(-.4014),x=967.85-7.4*c+a*c+b*s,z=-543.85+7.4*s-a*s+b*c;return[...LOC(x,z),-.4014-A,w+.02,d+.02,99,99]});// Jongmyo (shrine.js)
const P4=[[...fr(-530,-948,-.047).to(-131.2,-127),-.047-A,62.9,55.9,99,99]].map(q=>[...LOC(q[0],q[1]),...q.slice(2)]);// Gyeongbokgung (ruins.js)
const P5=[[-450.7,-277.5],[-645.2,-227.5]].map(p=>[...LOC(...p),-A,6.02,6.52,99,99]);// Ministries of Taxation and Justice (offices.js)
const P6=[[...LOC(SP.x,SP.z),SP.r-A,SP.w/2+.02,SP.d/2+.02,99,99]];// South Pond before the great south gate (nammun.js)
const P7=[[158,14,4.45,4.75],[96,-3,2.65,2.45]].map(([a,b,w,d])=>[...LOC(...fr(-1318.12,-158.72,.5585).to(a,b)),.5585-A,w,d,99,99]);// Gyeonghuigung (westpal.js)
const P8=[[...LOC(-26.3,-131.7),-A,5.02,4.27,99,99]];// behind the State Tribunal (jungchon.js)
const P9=[[...LOC(...fr(-284,-360,0).to(0,-10)),-A,8.52,2.52,99,99]];// behind the hall of the Royal Stables (gwana.js)
const P10=[[57.5,-206.7,7.52,6.52],[67.3,-51.6,23.02,18.02],[78.2,-14.2,3.42,2.42]].map(([a,b,w,d])=>[...LOC(...fr(1341,-94,.101).to(a,b)),.101-A,w,d,99,99]);// camp of the King's Own Guard (dongbu.js)
const P11=[[...LOC(...fr(-1762.4,158.5,-.875).to(0,0)),-.875-A,59.02,39.02,99,99],[...LOC(...fr(-1474,372,.7407).to(-4,-35.6)),.7407-A,7.52,6.27,99,99]];// the West Pond, and the pond behind the governor's hall (seogyo.js)
const P12=[[205,178,-.0472,11.02,11.02,99,99],[-91.5,-99,0,6.02,4.02,99,99]];// behind Simindang, and before Gyeongbokjeon (naegak.js)
export const PONDS={};
{const a=[],b=[],bx=Q=>{const X=[],Z=[];for(const[x,z,r,w,d,R,f]of Q){const[u,v]=W(x,z);a.push(u,v,Math.cos(A+r),Math.sin(A+r));b.push(w,d,R,f);const e=Math.max(24,w+d);X.push(u-e,u+e);Z.push(v-e,v+e)}return[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]};PONDS.won=bx(P);PONDS.cha=bx(P2);PONDS.jmy=bx(P3);PONDS.gbg=bx(P4);PONDS.yuk=bx(P5);PONDS.sun=bx(P6);PONDS.ghg=bx(P7);PONDS.jun=bx(P8);PONDS.gwa=bx(P9);PONDS.don=bx(P10);PONDS.wro=bx(P11);PONDS.cgk=bx(P12);while(a.length<112){a.push(1e6,1e6,1,0);b.push(0,0,0,0)}U.uPa={value:a};U.uPc={value:b};U.uPb={value:U.uCut.value.clone().set(0,0,0,0)}}
// water shows through the ground only where its rebuilt place is shown
export function openings(k,v){PONDS.on=PONDS.on||{};PONDS.on[k]=v;const b=['won','cha','jmy','gbg','yuk','sun','ghg','jun','gwa','don','wro','cgk'].filter(k=>PONDS.on[k]).map(k=>PONDS[k]);U.uPb.value.set(...(b.length?[0,1,2,3].map(i=>Math[i<2?'min':'max'](...b.map(q=>q[i]))):[0,0,0,0]))}
const cl=(v,a,b)=>v<a?a:v>b?b:v;
export function ground(){const p=(x,z,w,d,r,y,m)=>pad(...W(x,z),w,d,A+r,y,m);
  p(...B.to(-3,-44),64,46,B.r,(a,b)=>LV.b+cl((-24.9-(b-44))/10.1,0,1)*3.95,20);p(...B.to(-3,30.5),50,24,B.r,(a,b)=>LV.b+cl((30.5+b-23)/5,0,1)*1.55,14);p(...B.to(1,-.5),52,42,B.r,LV.b,4);p(...B.to(-26.5,-4),7,7,B.r,46.5,4);p(210.1,-251.5,14,12,1.9548,LV.y,4);
  p(212.4,-348,40,56,-.0997,LV.a,5);p(183.4,-352,10,15,-.0997,LV.e,3);p(168.6,-357.5,16,19,-.0997,LV.w,4);
  p(212,-506,15,32,0,LV.d,7);p(199.1,-481.2,11,8,.419,59.3,5);p(244.5,-441.5,12,11,0,LV.s3,3);p(224.5,-474,11,11,0,LV.s1,4);p(235.5,-459,12,12,0,LV.s2,3);
  p(...fr(169.7,-577.7,.3665).to(0,1.5),7,11,.3665,66.6,6);p(187.3,-673,9,7,.436,68.1,6);p(-9.1,-627.6,8,8,0,71.8,8);p(206.1,-745.6,9,7,-.314,70.6,6);
  p(181.5,-774.5,14,18,0,LV.o,5);p(201.8,-784.1,6,13,0,72.7,4);p(163.5,-779.8,18,12,0,LV.t,4);
  stream()}
let BED=null;// is this spot (world metres) over the water of the upper stream?
export function wet(x,z){const[p,w]=BED||[[],[]];for(let i=1;i<w.length;i++){const ax=p[i*2-2],az=p[i*2-1],dx=p[i*2]-ax,dz=p[i*2+1]-az;if(Math.abs(x-ax)+Math.abs(z-az)>14)continue;const t=Math.max(0,Math.min(1,((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz)));if(Math.hypot(x-ax-dx*t,z-az-dz*t)<w[i]/2+.25)return true}return false}
// the upper reach of the palace stream: a narrow bed between grassy banks, from the pool under the carved rock down to the eastern wall
function stream(){const S=D.W.streams,s=S.find(s=>/^옥류천/.test(s.n||''));if(!s||s.p.length<200)return;let k=0;while(k<s.w.length&&LOC(s.p[k*2],s.p[k*2+1])[1]<-335)k++;
  const q=[[183,-773.6],[181.2,-771.6],[179.3,-769.4],[178.4,-766.2],[179.6,-762.6]].map(a=>W(...a)),p=[],w=[],g=[];let i0=0;while(LOC(s.p[i0*2],s.p[i0*2+1])[1]<-759)i0++;for(const a of q)p.push(...a);
  for(let i=i0;i<=k;i++){const j=Math.min(i+1,k),h=Math.max(0,i-1),dx=s.p[j*2]-s.p[h*2],dz=s.p[j*2+1]-s.p[h*2+1],l=Math.hypot(dx,dz)||1,f=Math.min(1,(i-i0)/5,(k-i)/4),o=f*(.72*Math.sin(i*.52)+.36*Math.sin(i*1.13+1));p.push(s.p[i*2]-dz/l*o,s.p[i*2+1]+dx/l*o)}
  let y=1e9;const n=p.length/2;for(let i=0;i<n;i++){y=Math.min(y-.004,terrainH(p[i*2],p[i*2+1])-.06);g.push(y);w.push(1.7+.9*Math.min(1,i/60)+.35*Math.sin(i*.7)+(i>n-5?(i-n+5)*.5:0))}
  BED=[p,w];S.push({n:'옥류천 상류',nat:1,d:.75,p,w,g});s.p=s.p.slice(k*2);s.w=s.w.slice(k);s.g=s.g.slice(k);
  // stepping bridges where a path meets the water
  for(const L of TRAIL.p)for(let i=1;i<L.length;i++)for(let j=1;j<n;j++){const[ax,az]=LOC(p[j*2-2],p[j*2-1]),[bx,bz]=LOC(p[j*2],p[j*2+1]),[cx,cz]=L[i-1],[dx,dz]=L[i],e=(bx-ax)*(dz-cz)-(bz-az)*(dx-cx);if(Math.abs(e)<1e-6)continue;const t=((cx-ax)*(dz-cz)-(cz-az)*(dx-cx))/e,u=((cx-ax)*(bz-az)-(cz-az)*(bx-ax))/e;if(t>=0&&t<1&&u>=0&&u<1)TRAIL.bridges.push([ax+(bx-ax)*t,az+(bz-az)*t,Math.atan2(bz-az,-(bx-ax))+0,g[j]+.02])}}
