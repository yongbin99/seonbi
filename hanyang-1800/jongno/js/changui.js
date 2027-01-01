// Changuigung in early summer 1800, the house in which King Yeongjo lived as a prince, opposite the west gate of the ruined palace.
// Recorded: a palace drawing of the whole house with the names and the bays of its halls; the numbers below are read from it in its own pixels (8.54 to the metre, a bay of 2.4 m). The lot has survived in the old addresses of Tongui-dong, and its size and shape fit the drawing.
// Guessed: how the drawing lies on the lot to within a few metres, every height, and the road on its west side: the survey used for the other roads draws that road through the lot, so it is led round it here. In 1800 the tablet of Prince Uiso stood in the western shrine; the eastern one was empty. Shrines added after 1800 are left out.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
export const F=fr(-862.5,-827,.09),A=x=>(x-17)/8.54-58.8,B=y=>(y-40)/8.54-76.2; // from the drawing to the plot, second axis to the south
export const at=(f,a,b)=>f?F.to(a,b):[a,b],px=(x,y)=>F.to(A(x),B(y));
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const PW=[[17,40],[1022,40],[1022,1137],[878,1137],[878,1342],[17,1342]].map(q=>px(...q));
export const inPlot=(x,z,e=0)=>{if(x<-940-e||x>-790+e||z<-920-e||z>-735+e)return false;const i=within(PW,x,z);return e<=0?i&&(e===0||seg(PW,x,z,1)>-e):i||seg(PW,x,z,1)<e};
// back gardens and strips along the walls, where grass grows
const GARD=[[576,44,1018,211],[246,275,343,392],[21,44,239,64],[247,44,568,54],[884,816,1018,1133],[950,219,1018,600]];export const green=(x,z)=>{const[a,b]=F.of(x,z),u=(a+58.8)*8.54+17,v=(b+76.2)*8.54+40;return GARD.some(q=>u>q[0]&&u<q[2]&&v>q[1]&&v<q[3])};
// the road on the west side: where the survey has it, and where it runs here
const line=P=>{const s=[0];for(let i=1;i<P.length;i++)s.push(s[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const l=s.at(-1);return{P,l,of(x,z){let b=[0,0,1e9];for(let i=1;i<P.length;i++){const L=s[i]-s[i-1],u=(P[i][0]-P[i-1][0])/L,v=(P[i][1]-P[i-1][1])/L,t=clamp((x-P[i-1][0])*u+(z-P[i-1][1])*v,0,L),d=Math.hypot(x-P[i-1][0]-u*t,z-P[i-1][1]-v*t);if(d<b[2])b=[s[i-1]+t,(x-P[i-1][0])*-v+(z-P[i-1][1])*u,d]}return b},at(g,q){let i=1;while(i<P.length-1&&s[i]<g)i++;const L=s[i]-s[i-1],u=(P[i][0]-P[i-1][0])/L,v=(P[i][1]-P[i-1][1])/L,t=g-s[i-1];return[P[i-1][0]+u*t-v*q,P[i-1][1]+v*t+u*q,Math.atan2(-v,u)]}}};
const LO=line([[-838.2,-577.1],[-882,-770.1],[-923.6,-939],[-1001,-1228.6]]),LU=line([[-838.2,-577.1],[-850,-618],[-873,-667],[-905,-714],[-928,-752],[-938,-800],[-943,-860],[-947,-920],[-956,-985],[-970,-1070],[-985,-1150],[-1001,-1228.6]]);
export const LANE=[[[[-925,-746],F.to(-50,83),F.to(0,82.6),F.to(40,82.4),[-800,-749.6],[-782.2,-750.4]],5]];
const NORTH=[[-972.6,-877.5],[-962.9,-884.2],[-945,-892],[-929,-902.6],[-870,-909.5],[-812,-914.6],[-800.8,-917.8]];LANE.push([NORTH,3.4]);
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const NEAR=(x,z)=>x>-1030&&x<-762&&z>-1240&&z<-570;
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.5)||onLane(x,z,.2)&&!LU.of(x,z)[2]<5);
export const lift=(x,z)=>NEAR(x,z)&&(inPlot(x,z,9)||onLane(x,z,2)||LU.of(x,z)[2]<12)?terrainH(x,z):null;
// what stood or walked along the older line goes with the road. Gives [x, z, turn, 0], null for "stays"
export const move=(x,z)=>{if(!NEAR(x,z))return null;const a=LO.of(x,z);if(a[2]>17||a[0]<.5||a[0]>LO.l-.5)return null;const g=a[0]/LO.l*LU.l,p=LU.at(g,a[1]);return[p[0],p[1],p[2]-LO.at(a[0],0)[2],0]};
const LVL=(a,b)=>39.45-.0069*a-.0064*b; // the lot falls by less than a hand's breadth in ten metres, to the south-east
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export function changui(){const W=D.W,R=W.roads,HS=D.houses.filter(h=>NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  pad(F.x,F.z,119,154,F.r,LVL,9);
  {const n=D.sN;for(let z=-920;z<-735;z+=2)for(let x=-940;x<-790;x+=2)if(green(x,z)){const k=(((z-W.z0)/2)|0)*n+(((x-W.x0)/2)|0);D.built[k]=10;D.forest[k]=60}}
  // ---- roads
  const jh=R.find(r=>/^자하문로 紫/.test(r.n||'')),n6=R.find(r=>/^자하문로6길/.test(r.n||'')),was=[LO.P];
  {let i=0,b=1e9;for(let k=0;k<jh.p.length;k+=2){const d=Math.hypot(jh.p[k]+1001,jh.p[k+1]+1228.6);if(d<b){b=d;i=k}}jh.p=[...LU.P.flat(),...jh.p.slice(i+2)]}
  if(n6){const P=[];for(let i=0;i<n6.p.length;i+=2)P.push([n6.p[i],n6.p[i+1]]);was.push(P);n6.p=NORTH.flat()}
  for(const r of R){if(r===jh||r===n6||r.p.length<4)continue;for(const k of[0,r.p.length-2]){const x=r.p[k],z=r.p[k+1],a=LO.of(x,z);if(!NEAR(x,z)||a[2]>7||a[0]<8||a[0]>LO.l-8)continue;const q=LU.at(LU.of(x,z)[0],0);r.p[k]=q[0];r.p[k+1]=q[1]}}
  R.push({n:'',w:LANE[0][1],c:3,p:LANE[0][0].flat()});
  // ---- houses: those on the roadside go with the road, the rest make room; the ones that lose their place fill the strip where the road was
  const others=R.filter(r=>r!==jh&&r.p.some((v,i)=>!(i&1)&&NEAR(v,r.p[i+1]))).map(r=>{const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);return[P,r.w/2]}),lost=[],ok=(x,z,r)=>!inPlot(x,z,r*.5+.7)&&LU.of(x,z)[2]>4.5+r*.46&&!others.some(([P,w])=>seg(P,x,z)<w+r*.42),free=(h,x,z,r)=>!HS.some(o=>o!==h&&o[0]<8e5&&Math.hypot(o[0]/10-x,o[1]/10-z)<(r+HR[o[3]])*.47);
  for(const h of HS){const x=h[0]/10,z=h[1]/10,m=move(x,z);if(m){const r=HR[h[3]],q=LU.of(m[0],m[1]),w=4.7+r*.47,d=q[2]<w?(q[1]<0?-w:w):q[1],p=LU.at(q[0],d);h[0]=p[0]*10;h[1]=p[1]*10;h[2]+=m[2]*1000;h.mv=1}}
  for(const h of HS){const x=h[0]/10,z=h[1]/10,r=HR[h[3]];if(!ok(x,z,r)||!free(h,x,z,r)){lost.push(h);h[0]=h[1]=9e5}}
  {const spots=[];for(let g=8;g<LU.l-6;g+=7)for(const d of[-9.6,9.6,-20,20,-31,31])spots.push(LU.at(g,d));for(let b=-70;b<98;b+=8)for(const a of[64.5,70]){const[x,z]=F.to(a,b);spots.push([x,z,F.r+PI/2])}for(const q of[[50,58],[52,66],[58,62],[60,70],[50,74],[-52,90],[-40,91],[-28,90],[-16,91],[16,91],[28,90],[40,91],[52,90]]){const[x,z]=F.to(...q);spots.push([x,z,F.r])}
    for(const[x,z,r]of spots){if(!lost.length)break;const i=lost.findIndex(h=>ok(x,z,HR[h[3]])&&free(h,x,z,HR[h[3]]));if(i<0)continue;const h=lost.splice(i,1)[0];h[0]=Math.round(x*10);h[1]=Math.round(z*10);h[2]=Math.round((r+(x*17%5-2)*.04)*1000)}}
  for(const[h,y]of H0){delete h.mv;if(h[0]<8e5){h[0]=Math.round(h[0]);h[1]=Math.round(h[1]);h[2]=Math.round(h[2]);h[4]=Math.round(terrainH(h[0]/10,h[1]/10)*100)+(h[4]-Math.round(y*100))}}
  D.leftcu=lost.length;
  // ---- simple walls and halls for views from afar
  const T=(...L)=>L.flatMap(q=>px(...q));W.dams.push({k:1,h:2.3,p:T(...[[17,40],[1022,40],[1022,1137],[878,1137],[878,1342],[17,1342],[17,40]]),cu:1},{k:1,h:2.3,p:T([243,40],[243,830],[521,830]),cu:1},{k:1,h:2.3,p:T([572,810],[878,810],[878,1137]),cu:1});
  const bl=(n,s,x,y,w,d,r,nb,nd,o={})=>{const[u,v]=px(x,y);W.buildings.push({n,s,x:u,z:v,w,d,r:F.r+r,nb,nd,h:2.9,b:.9,roof:'gab',st:'pal',l:'hall',y:terrainH(u,v),...o})};
  bl('창의궁 함일재','咸一齋',672,318,22.4,8,0,9,3);bl('창의궁 양성헌','養性軒',452,306,10,5.3,0,4,2,{roof:'hip2'});bl('창의궁 장보각','藏譜閣',469,566,12.2,6.3,0,5,2,{roof:'hip2',h:3.2});bl('의소묘','懿昭廟',150,174,8.2,5.6,0,3,2);bl('창의궁 옛 사당','',397,112,8.2,5.6,0,3,2);bl('창의궁','彰義宮',543,1330,3.6,4.2,0,1,1,{l:'gate',h:3.4,b:.3});
  const PL=(id,x,y,o)=>{const q=W.places.find(q=>q.id===id),[u,v]=px(x,y);if(q)Object.assign(q,{x:u,z:v,...o});else W.places.push({id,x:u,z:v,...o})};
  PL('changui',543,1250,{ko:'창의궁',hj:'彰義宮',en:'Changuigung, King Yeongjo’s house',cat:'palace',c:'S',t:'The house King Sukjong bought for his son Prince Yeoning, who lived here from 1712 until he was made heir in 1721 and later became King Yeongjo. He kept it all his life, came back often, and gave nearly every room a name. A palace drawing shows it bay by bay.'});
  PL('uiso','150',250,{ko:'의소묘',hj:'懿昭廟',en:'Uisomyo, shrine of Prince Uiso',cat:'shrine',c:'S',t:'Shrine of Yeongjo’s grandson, the elder brother of King Jeongjo, who died in 1752 before he was three. From 1776 his tablet stood in this western hall, which had been built for the crown prince Hyojang.'});
  PL('jangbo',469,640,{ko:'장보각',hj:'藏譜閣',en:'Jangbogak',cat:'palace',c:'S',t:'Named in King Yeongjo’s own hand in 1765. From 1789 his portrait was kept here. King Jeongjo ruled how often the hall was to be inspected and repaired.'});
  PL('baeksong',218,184,{x:-903,z:-883,ko:'통의동 백송',hj:'白松',en:'The white pine of Tongui-dong',cat:'palace',c:'S',t:'A lacebark pine, a tree from China. It stood on this lot until a storm felled it in 1990. People said it was six hundred years old; how large it was in 1800 is not known.'});
  // ---- colour of the ground, open land
  const pt=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.stroke()},fl=(c,L)=>{c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.closePath();c.fill()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach((o,i)=>pt(c,o,i?6:10));c.globalCompositeOperation='source-over';c.fillStyle='rgba(255,60,0,.80)';fl(c,PW);
    c.fillStyle='rgb(8,24,90)';for(const[a,b,d,e]of GARD)fl(c,[[a,b],[d,b],[d,e],[a,e]].map(q=>px(...q)));
    c.strokeStyle='rgba(255,60,0,.9)';pt(c,LU.P,8);for(const[L,w]of LANE)pt(c,L,w);c.restore()};
  const open=D.open;D.open=(x,z)=>open?.(x,z)||NEAR(x,z)&&(!!inPlot(x,z,1)&&!green(x,z)||onLane(x,z,3.4)||LU.of(x,z)[2]<4.6)}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','w10 w5 w2 ra rb rc rh rf sta gto ogg wel prv smh wod'],['L_','lou lob loc lof'],['B_','rks bsp hwg dol'],['Nb_','jrs'],['N_','stk jig crt']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'V_')+k;
// ---- what stands where, in pixels of the drawing
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2},T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4],M=8.54;let f='m'; // m men's side, i inner quarters, s service court, o outer yard, w western shrine, e eastern shrine
  const put=(k,u,v,r,o={})=>P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,y,d='S',o={})=>{const[u,v]=px(x,y);put(k,u,v,F.r+(Q[d]??d),o)};
  const run=(x0,z0,x1,z1,gaps=[])=>{const k='w',L=Math.hypot(x1-x0,z1-z0)/M,ux=(x1-x0)/M/L,uz=(z1-z0)/M/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F.r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps.map(([p,h])=>[(Math.abs(ux)>.5?(p-x0)/M/ux:(p-z0)/M/uz),h]),[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k+(n===2.5?2:n),x0+ux*m*M,z0+uz*m*M,r)}}s=g+h}};
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:k==='smd'?9.6:7.2,row=(x,z,ux,uz,d,ks,e0=1,e1=1)=>{const fw=Math.atan2(-uz,ux);if(e0)a(two.test(ks[0])?'lof':'rf',x,z,fw+PI);let t=0;for(const q of ks){const[k,o]=Array.isArray(q)?q:[q],l=len(k)*M;a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1)a(two.test(ks.at(-1))?'lof':'rf',x+ux*t,z+uz*t,fw);return t};
  const G=1.9,g3=3.35;
  // ---- outer wall; a gate to the road in the west, the main gate in the south
  f='o';run(17,40,1022,40);run(1022,40,1022,1137);run(1022,1137,878,1137);run(878,1137,878,1342);run(878,1342,718,1342);run(330,1342,17,1342);run(17,1342,17,1052);run(17,702,17,40);
  a('gto',543,1326,'S',{f:['nbg'],o:'창의궁'});a('ogg',516.6,1332,'S');row(560,1328,1,0,'N',['rb','rc','rh']);row(506,1328,-1,0,'N',['ra','sta','rh']);run(726,1332,726,1342);run(338,1332,338,1342);
  // west side: rooms and stores along the road, a small gate between them
  row(34,706,0,1,'E',['ra','rh'],1,0);a('ogg',30,819,'E');row(34,830,0,1,'E',['rc','rb','rb','rh'],0,1);run(17,1060,34,1060);run(17,702,34,702);
  row(247,868,1,0,'S',['rc'],1,1);row(247,980,1,0,'S',['rb','rc','rh']);row(254,1006,0,1,'E',['rh'],0,1);row(458,1040,0,1,'E',['lob'],1,1);row(146,1290,1,0,'N',['ra']);row(146,1230,0,1,'E',['rh'],1,1);a('wel',602,1230);a('prv',80,1302,'N');a('jig',470,1275,.4);a('stk',860,1230,'W');a('gmx',646,1262,'S');a('crt',842,1180,'S');a('wod',812,1156,'S');a('wod',300,1010,'S');a('crt',96,990,'S');a('stk',66,1180,0);
  // room of the eunuchs on guard, its little yard, the gate to the passage
  run(243,830,398,830);a('ogg',408,830,'S');row(530,824,-1,0,'S',['skp','rh']);run(448,840,448,892);run(448,892,530,892,[[489,G]]);a('ogg',489,892,'S');run(530,892,530,840);a('gto',549,822,'S');run(566,814,878,814);run(878,814,878,1137);
  // ---- western shrine
  f='w';a('usm',150,174,'S',{o:'의소묘'});a('yan',68,287,'E');a('gsm',150,370,'S');run(17,370,243,370,[[150,g3]]);run(243,40,243,243);run(243,243,243,395,[[311,G]]);a('ogg',243,311,'E');run(17,66,243,66);
  {const[u,v]=[-903,-883];put('bsp',u,v,2.1,{o:'통의동 백송'})}
  a('pnd',93,462);a('skp',68,554,'E');row(222,523,0,1,'W',['rc']);row(134,636,-1,0,'N',['skp'],0);row(166,636,1,0,'N',['rh'],0);a('gto',150,636,'S');run(207,640,243,640);run(17,640,70,640);run(243,395,243,830,[[420,0]]);
  // ---- eastern shrine: the wall behind the hall steps outward, as at a royal tomb
  f='e';a('esh',397,112,'S',{o:'창의궁 옛 사당'});a('yan',500,205,'W');run(243,66,336,66);run(336,66,348,53);run(348,53,446,53);run(446,53,458,66);run(458,66,572,66);run(243,246,572,246,[[397,g3]]);a('gsm',397,246,'S');run(572,40,572,251);
  // ---- men's quarters
  f='m';a('ysh',452,308,'S',{o:'창의궁 양성헌'});a('ymd',538,298,'S');run(243,272,366,272);run(366,272,366,326);run(366,328,401,328,[[384,G]]);a('ogg',384,328,'S');a('ihj',320,413,'N',{o:'창의궁 일한재'});run(366,336,366,346);run(243,418,266,418,[[254,1.25]]);a('ogg',254,418,'S');
  a('ogg',379,414,'S');row(392,414,1,0,'N',['ra','rh']);run(500,414,521,414);run(521,414,521,530);run(521,606,521,748);
  a('jbk',469,566,'S',{o:'창의궁 장보각'});a('pnd',310,614);a('iaw',295,673,'E',{o:'창의궁 이안와'});a('dol',436,470,'S');
  run(407,748,521,748);run(407,748,407,812,[[780,G]]);a('ogg',407,780,'W');run(521,748,521,812);
  // ---- inner quarters
  f='i';run(572,215,1022,215);a('ogg',571,263,'E');a('hmj',672,318,'S',{o:'창의궁 함일재'});a('hwg',664,250.5,'S');
  a('ogg',575,416,'E');row(578,430,0,1,'E',[['rb',{f:['nyd']}],['ra',{}]],1,0);row(602,518,1,0,'N',[['smd',{f:['nsd']}],['smd',{f:['ngs']}]],1,0);row(766,518,1,0,'N',['rh'],0,0);a('gto',823,518,'S');row(838,518,1,0,'N',['rc'],0,1);run(776,352,776,494,[[420,G]]);a('ogg',776,420,'E');
  row(938,272,-1,0,'S',[['rc',{f:['nso']}],['rb',{f:['nps']}],'rks'],1,1);row(926,304,0,1,'W',['lou',['lob',{f:['ncs']}],'loc','lou']);a('jrs',846,352,'S');a('vsl',866,466,'W');a('wel',846,420);
  // passage between the men's side and the inner quarters
  a('ogg',541,566,'S');run(521,566,529,566);run(556,552,556,566);a('ogg',584,573,'E');
  // ---- service court: rooms of those who serve at the rites, the hall where offerings are prepared, incense hall, distillery
  f='s';row(592,590,0,1,'E',['rh'],1,0);row(584,648,1,0,'S',['skp','rc','rb','ra','rh']);a('wel',623,712);a('smh',931,634,'S',{o:'창의궁 향대청'});row(906,690,0,1,'W',['rks','rks'],1,1);a('jrs',846,724,'E');a('stk',962,742,'W');a('prv',1000,1110,'W');a('stk',946,1060,0);a('vsl',716,772,'S');a('wod',836,794,'S');a('wod',944,836,'S');
  return P}
