// The eastern quarter in early summer 1800: Gyeongmogung, the shrine of Crown Prince Sado, and the garden Hamchunwon; the camp of the King's Own Guard at Ihyeon;
// the Royal Guards Command; the Left Police Bureau; and Eouigung, the palace of royal weddings. The shrine follows the plan printed in 1783, the camp a coloured view of 1799
// and a measured plan of 1801, Eouigung a painting of 1792. The Royal Guards Command and the Police Bureau have no plan of their own: only where they stood is recorded.
import {D,pad,terrainH,clamp,lerp,rng} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the front. g shrine (it faces east), y King's Own Guard, u Eouigung (faces east), e Royal Guards, p police, h garden
export const F={g:fr(1368.3,-1131,PI/2),y:fr(1341,-94,.101),u:fr(1640,-499,PI/2),e:fr(1499.9,-356,0),p:fr(881,-90,0),h:fr(1290,-1080,0)};
export const at=(f,a,b)=>F[f].to(a,b);
// the camp as drawn: corners in metres from its south-west corner
export const PLOT={g:[[-57,-33.2],[69.1,-33.2],[69.1,161.4],[-57,161.4]],y:[[-.4,.4],[30.2,-238.6],[87,-237.2],[113.7,-178.4],[131.8,-127.4],[99.2,-127.4],[99.2,-75],[94.2,-75],[94.2,-60.8],[99.2,.4]],
  u:[[-50,-44],[46.4,-44],[46.4,46],[-50,46]],e:[[-45,-35],[45,-35],[45,35],[-45,35]],p:[[-25,-24],[25,-24],[25,24],[-25,24]],h:[[-50,-156],[45,-156],[45,155],[-47,155],[-52,20]]};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0,no='')=>{for(const f in F){if(f===no)continue;const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
export const box=(x,z)=>x>1165&&x<1730&&z>-1720&&z<30||x>840&&x<925&&z>-130&&z<-50;
// the main road to Hyehwamun: it ran between the palace and the garden, west of the shrine. The first version of this map led it straight through the shrine
export const OLD=[[1345.2,-467.8],[1351.3,-551.6],[1357.6,-617.3],[1365.9,-688.8],[1377.6,-778.0],[1390.7,-867.1],[1406.8,-967.8],[1425.0,-1062.0],[1446.3,-1155.6],[1472.0,-1254.3],[1528.4,-1444.1],[1597.8,-1667.5]];
export const NEW=[[1345.2,-467.8],[1343.9,-477.7],[1342.2,-491.7],[1339.7,-508.1],[1336.0,-525.0],[1332.8,-536.2],[1329.1,-547.8],[1324.9,-559.8],[1320.3,-572.5],[1315.3,-585.8],[1310.0,-600.0],[1305.5,-611.4],[1300.5,-623.5],[1295.2,-636.1],[1289.7,-649.1],[1284.2,-662.1],[1279.0,-675.1],[1274.2,-687.8],[1270.0,-700.0],[1266.0,-713.6],[1262.5,-727.0],[1259.5,-740.3],[1256.7,-753.4],[1254.2,-766.0],[1251.6,-778.3],[1249.0,-790.0],[1245.3,-805.0],[1241.7,-818.5],[1238.2,-831.5],[1235.0,-845.0],[1232.0,-860.0],[1229.6,-873.7],[1227.3,-888.1],[1225.2,-903.1],[1223.2,-918.5],[1221.5,-934.2],[1220.0,-950.0],[1219.0,-963.8],[1218.2,-977.8],[1217.6,-992.2],[1217.2,-1006.6],[1216.8,-1021.1],[1216.4,-1035.6],[1216.0,-1050.0],[1215.5,-1064.2],[1214.9,-1078.2],[1214.3,-1092.2],[1213.8,-1106.3],[1213.5,-1120.6],[1213.5,-1135.1],[1214.0,-1150.0],[1214.7,-1163.7],[1215.5,-1178.0],[1216.4,-1192.7],[1217.6,-1207.5],[1219.1,-1222.1],[1221.0,-1236.2],[1223.3,-1249.6],[1226.0,-1262.0],[1230.2,-1276.7],[1235.0,-1289.7],[1240.5,-1301.8],[1246.7,-1313.4],[1253.9,-1325.3],[1262.0,-1338.0],[1268.7,-1348.0],[1275.8,-1357.9],[1283.3,-1367.9],[1291.4,-1378.0],[1300.0,-1388.4],[1309.3,-1399.1],[1319.3,-1410.3],[1330.0,-1422.0],[1338.5,-1431.0],[1347.7,-1440.5],[1357.5,-1450.4],[1367.7,-1460.6],[1378.3,-1470.9],[1389.0,-1481.3],[1399.7,-1491.6],[1410.3,-1501.8],[1420.6,-1511.6],[1430.6,-1521.1],[1440.0,-1530.0],[1451.0,-1540.4],[1461.8,-1550.5],[1472.3,-1560.2],[1482.6,-1569.7],[1492.6,-1578.8],[1502.4,-1587.6],[1511.9,-1596.1],[1521.1,-1604.2],[1530.0,-1612.0],[1543.4,-1623.4],[1556.8,-1634.5],[1569.5,-1644.9],[1581.0,-1654.1],[1590.7,-1661.8],[1597.8,-1667.5]];
// lanes: what is left of the old line, round the front of the shrine; the way along the camp; the bank of the stream before Eouigung; the ways to the gates
const SIDE=[...OLD.slice(0,7),[1430,-1026],[1478,-1057],[1531,-1062],[1541.5,-1084],[1542.5,-1178],[1534,-1207],[1492,-1217],[1470,-1240],...OLD.slice(9)];
const LANE=[[SIDE,4.6],[[[1399,-355],[1417,-335],[1430,-311],[1446,-280],[1464,-243],[1482,-199]],3.6],[[[1563,-539],[1578,-494],[1589,-472],[1592.5,-444],[1640,-442.5],[1664,-428],[1681,-406]],4.4],
  [[[1681,-406],[1688.6,-440],[1692,-470],[1691.4,-520],[1688.4,-571]],4.6],[[at('u',-3,44),[1697,-487],[1716,-488]],4.4],[[at('g',0,158),[1542,-1131]],7],[[at('e',0,33),[1500,-306],[1521,-309],[1531,-299]],5.2],[[at('p',0,22),[881,-58]],4.6],
  [[at('y',2,-62.4),[1334,-156]],6],[[at('y',98,-79.4),[1452,-182],[1480,-196]],3.8],[[at('h',-50,-60),[1214,-1140]],4.4]];
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>seg(P,x,z)<w/2+e);
// the stream from the palace: it kept west of the main road and passed under Jongno by the bridge of Ihyeon
const BED=[[1313.6,-318],[1314.2,-298],[1312.6,-266],[1311,-200],[1311,-130],[1312.6,-100],[1314.4,-77],[1318.5,-57],[1330,-41],[1350,-26],[1367,-12],[1377.6,3]];
let RUN=null;export const water=(x,z,e=0)=>{if(!RUN||x<1300||x>1395||z<-345||z>40)return false;const[p,w]=RUN;for(let i=1;i<w.length;i++){const a=p[i*2-2],b=p[i*2-1],u=p[i*2]-a,v=p[i*2+1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);if(Math.hypot(x-a-u*t,z-b-v*t)<w[i]/2+e)return true}return false};
export const taken=(x,z)=>box(x,z)&&(!!inPlot(x,z,.4)||water(x,z,.6));
// levels: the shrine steps down from the court of the hall to the outer yard
const G0=40.8,G1=39.8,G2=39.05,ramp=(b,b0,b1,y0,y1)=>lerp(y0,y1,clamp((b-b0)/(b1-b0),0,1)),levG=(a,b)=>b>100?ramp(b,109.4,113.4,G1,G2):ramp(b,a>33?71.4:64.4,a>33?75.4:68.4,G0,G1);
const levY=(a,b)=>28.62-b*.0034;
export function dongbu(){const W=D.W,H0=D.houses.map(h=>box(h[0]/10,h[1]/10)?terrainH(h[0]/10,h[1]/10):null);
  // ---- the main road and what stands along it
  const line=P=>{const s=[0];for(let i=1;i<P.length;i++)s.push(s[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const l=s[s.length-1];return{of(x,z){let r=[0,0,1e9];for(let i=1;i<P.length;i++){const[a,b]=P[i-1],L=s[i]-s[i-1],u=(P[i][0]-a)/L,v=(P[i][1]-b)/L,t=clamp((x-a)*u+(z-b)*v,0,L),d=Math.hypot(x-a-u*t,z-b-v*t);if(d<r[2])r=[(s[i-1]+t)/l,(x-a)*-v+(z-b)*u,d]}return r},at(q,d){const g=clamp(q,0,1)*l;let i=1;while(i<P.length-1&&s[i]<=g)i++;const L=s[i]-s[i-1],u=(P[i][0]-P[i-1][0])/L,v=(P[i][1]-P[i-1][1])/L;return[P[i-1][0]+u*(g-s[i-1])-v*d,P[i-1][1]+v*(g-s[i-1])+u*d,Math.atan2(u,v)]}}};
  const LO=line(OLD),LN=line(NEW),HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9],mv=[];
  D.houses.forEach((h,i)=>{const x=h[0]/10,z=h[1]/10;if(x<1180||x>1640||z<-1700||z>-440)return;const a=LO.of(x,z),b=LN.of(x,z);if(Math.min(a[2],b[2])>20||!(a[0]>0&&a[0]<1&&b[0]>0&&b[0]<1))return;const A=a[2]<=b[2],q=A?a:b,to=A?LN:LO,m=2.9+HR[h[3]]*.5,d=A||Math.abs(q[1])>m?q[1]:(q[1]<0?-1:1)*m,p=to.at(q[0],d),o=(A?LO:LN).at(q[0],0);h[4]+=(terrainH(p[0],p[1])-terrainH(x,z))*100;h[0]=p[0]*10;h[1]=p[1]*10;h[2]+=(p[2]-o[2])*1000;H0[i]=terrainH(p[0],p[1]);mv.push(h)});
  // no house reaches into the new road: those that do step back to its edge, by the size of their own walls
  const EX=[[3.4,2.7],[6.1,5.6],[7.1,6.6],[7.1,7.1],[8.5,7.9],[10,9.9],[16.9,15.9],[4.3,2.8],[4.5,2.9],[6.6,3.2],[6.8,5.4],[6.6,5.1]],reach=(h,q)=>{const v=LN.at(q[0],0)[2],nx=-Math.cos(v),nz=Math.sin(v),r=h[2]/1000,c=Math.cos(r),n=Math.sin(r),e=EX[h[3]];return Math.abs(nx*c-nz*n)*e[0]+Math.abs(nx*n+nz*c)*e[1]};
  D.houses.forEach((h,i)=>{const x=h[0]/10,z=h[1]/10;if(x<1180||x>1640||z<-1700||z>-440)return;const q=LN.of(x,z);if(!(q[0]>0&&q[0]<1)||q[2]>22)return;const w=reach(h,q)+3.9;if(q[2]>=w)return;const p=LN.at(q[0],(q[1]<0?-1:1)*w);h[4]+=(terrainH(p[0],p[1])-terrainH(x,z))*100;h[0]=p[0]*10;h[1]=p[1]*10;H0[i]=terrainH(p[0],p[1]);if(!mv.includes(h))mv.push(h)});
  const M=new Set(mv);for(const h of mv){const r=HR[h[3]]*.42;for(const o of D.houses){if(o===h||o[0]>8e5)continue;const e=(r+HR[o[3]]*.42)*10;if(Math.abs(o[0]-h[0])<e&&Math.abs(o[1]-h[1])<e&&Math.hypot(o[0]-h[0],o[1]-h[1])<e&&!(M.has(o)&&HR[o[3]]>HR[h[3]])){h[0]=h[1]=9e5;break}}}
  const R=W.roads,main=R.find(r=>/^동소문로/.test(r.n||'')&&r.w===12),was=[OLD];{const p=main.p,n=p.length;let i=0,j=0;while(Math.hypot(p[i]-OLD[0][0],p[i+1]-OLD[0][1])>1)i+=2;while(Math.hypot(p[j]-OLD.at(-1)[0],p[j+1]-OLD.at(-1)[1])>1)j+=2;main.p=[...p.slice(0,i),...NEW.flat(),...p.slice(j+2,n)]}
  // lanes drawn from modern streets stop at the walls
  for(const r of[...R]){if(r===main||r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);if(!P.some(q=>box(...q)))continue;const same=(x,z)=>Math.hypot(P[0][0]-x,P[0][1]-z)<2;if(same(1563,-539)&&P.length===5||same(1603,-504)){was.push(P);r.p=[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];continue}
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  // ---- the stream
  const s=W.streams.find(s=>/^옥류천/.test(s.n)),N=s.w.length;let j=0,k=0;while(s.p[j*2+1]<-323)j++;while(s.p[k*2+1]<18)k++;const old=[];for(let i=j-1;i<=k+1;i++)old.push([s.p[i*2],s.p[i*2+1]]);
  const C=[[s.p[j*2-2],s.p[j*2-1]],...BED,[s.p[k*2],s.p[k*2+1]]],q=[],cp=i=>C[clamp(i,0,C.length-1)];for(let i=0;i<C.length-1;i++){const[a,b,c,d]=[cp(i-1),cp(i),cp(i+1),cp(i+2)],n=Math.max(1,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/4));for(let e=0;e<n;e++){const t=e/n;q.push([0,1].map(v=>.5*(2*b[v]+(c[v]-a[v])*t+(2*a[v]-5*b[v]+4*c[v]-d[v])*t*t+(3*b[v]-a[v]-3*c[v]+d[v])*t*t*t)))}}
  const g0=s.g[j-1],g1=s.g[k],gg=[],dd=[];q.forEach((p,i)=>{const t=i/q.length,bed=lerp(g0,g1,t)-s.d,e=Math.min(1,i/5,(q.length-i)/5),y=lerp(lerp(g0,g1,t),terrainH(p[0],p[1])+.06,e);gg.push(Math.max(y,bed+.85));dd.push(gg[i]-bed)});
  s.dd=[...Array(j-1).fill(s.d),...dd,...Array(N-k).fill(s.d)];s.p.splice((j-1)*2,(k-j+1)*2,...q.flat());s.g.splice(j-1,k-j+1,...gg);s.w.splice(j-1,k-j+1,...q.map(()=>5));const nw=[];for(let i=j-2;i<j+q.length;i++)nw.push([s.p[i*2],s.p[i*2+1]]);RUN=[nw.flat(),nw.map(()=>5)];
  W.bridges=W.bridges.filter(b=>Math.hypot(b.x-1336.3,b.z+242.1)>4&&Math.hypot(b.x-1361.3,b.z+129.5)>4);{const b=W.bridges.find(b=>Math.hypot(b.x-1370.3,b.z+77.8)<4),z=-75.6;Object.assign(b,{x:1314.6,z,y:terrainH(1314.6,z)-.18,ko:'이현교'})}
  D.open=(x,z)=>box(x,z)&&(seg(NEW,x,z)<5.6||onLane(x,z,.4)||water(x,z,.7)); // no tree of the first version stands here
  // ---- level ground
  pad(...at('g',6,64),123,191,PI/2,(a,b)=>levG(a+6,b+64),7);pad(...at('y',50,-119),94,234,.101,(a,b)=>levY(a+50,b-119),5);pad(...at('y',111,-165),24,64,.101,(a,b)=>levY(a+111,b-165),4);
  pad(...at('u',-1.8,1),94,88,PI/2,(a,b)=>28.62-(b+44)*.006,4);pad(...at('e',0,0),88,68,0,()=>30.24,4);pad(...at('p',0,0),48,46,0,()=>28.92,4);
  // houses: none in the water; the others keep their feet on the ground
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;const x=h[0]/10,z=h[1]/10;if(water(x,z,HR[h[3]]*.42+.5)){h[0]=h[1]=9e5;return}h[4]+=Math.round((terrainH(x,z)-H0[i])*100)});
  for(const[id,f,a,b,t]of[['gyeongmo','g',0,60,'The shrine of Crown Prince Sado, who died in a rice chest in 1762 on the order of his father. His son King Jeongjo raised it to a shrine of state in 1776 and came here month after month, by a gate he had cut in the palace wall for it.'],['jwapo','p',0,0],['eoyeong','e',0,0],['jangyong','y',52,-120,'The camp of the guard that King Jeongjo raised for himself in the 1780s. The boy who followed him had it dissolved in 1802.'],['eoui','u',0,0,'King Hyojong’s house before he came to the throne. By this time it is the palace where royal weddings are prepared.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);if(t)p.t=t}
  if(!W.places.some(p=>p.id==='hamchun')){const[x,z]=at('h',0,20);W.places.push({id:'hamchun',ko:'함춘원',hj:'含春苑',en:'Hamchunwon, the royal garden before the palace',x,z,cat:'civic',c:'D',t:'A walled wood of the king, opposite the east wall of Changgyeonggung. The shrine Gyeongmogung was built on part of it.'})}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep,dig=D.dig;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach((o,i)=>px(c,o,i?6.4:15));c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.95)';px(c,NEW,11.6);c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    c.fillStyle='rgba(255,60,0,.7)';for(const f of'gyuep'){c.beginPath();const o=F[f],m=PLOT[f].reduce((s,q)=>[s[0]+q[0]/PLOT[f].length,s[1]+q[1]/PLOT[f].length],[0,0]);PLOT[f].forEach((q,i)=>{const l=Math.hypot(q[0]-m[0],q[1]-m[1]),t=1-2.4/l,[x,z]=o.to(m[0]+(q[0]-m[0])*t,m[1]+(q[1]-m[1])*t);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    c.strokeStyle='rgba(255,60,0,.55)';px(c,[at('h',-49,-60),at('h',-30,-66),at('h',4,-88),at('h',43,-90.8)],3.4);px(c,[at('h',0,-154),at('h',6,-120),at('h',4,-88)],2.4);px(c,[at('h',4,-88),at('h',-4,-20),at('h',6,60),at('h',-6,152)],2.4);c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.lineCap='butt';c.lineJoin='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';px(c,old,14);c.globalCompositeOperation='lighten';c.lineCap='round';c.strokeStyle='rgb(0,255,0)';px(c,nw,7.2);c.restore()};(D.digs||(D.digs=[])).push([1160,-620])}
// the simple buildings and walls of the earlier version
const oldShrine=(x,z)=>x>1355&&x<1475&&z>-1128&&z<-1000;
export const oldDn=o=>/^(경모궁|좌포도청|어영청|장용영|어의궁)/.test(o.name||'')||!o.dam&&!o.wall&&!o.br&&oldShrine(o.x,o.z);
export const oldDw=(x,z)=>box(x,z)&&(!!inPlot(x,z,4.5,'h')||oldShrine(x,z)||x>815&&x<875&&z>-125&&z<-68||x>1615&&x<1700&&z>-540&&z<-460);
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='g';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f,pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,k='w',gaps=[])=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if((k==='w'?'cd':'ad').includes(T4(F[f].r+r)))r+=PI; // a wall is the same from both sides: it is lit for two directions
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-o;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r)}}s=g+h}};
  // a row of ranges between two points; right: they open to the right of the way along it. Ends: gable (1), partition (0), nothing (2)
  const two=/^(lou|lob|loc)$/,len=k=>/^(rh|tnr|clp)$/.test(k)?4.8:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw,o);else if(e0===0&&right===false)a('gw',x,z,bw,o);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1===1)a(two.test(ks[ks.length-1])?'lof':'rf',x+ux*t,z+uz*t,fw,o);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw,o);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  // ---- Gyeongmogung, after the plan in its own record of 1783. All around, the wall with the king's gate Ilcheommun at the back
  f='g';const v=(...q)=>run(...q);
  v(-56.4,-32.6,68.5,-32.6,'v',[[96.3,2]]);a('ilm',39.9,-32.6,'N',{o:'일첨문'});v(68.5,-32.6,68.5,160.7,'v',[[9,2]]);a('og',68.5,-23.6,'E');v(-56.4,-32.6,-56.4,160.7,'v',[[9,2]]);a('og',-56.4,-23.6,'E');v(-56.4,160.7,-6,160.7,'v');v(6,160.7,68.5,160.7,'v');a('hma',34.6,-35,'N');a('hma',9.4,164,'S');
  // the court of the hall
  a('te',0,0,'S',{Y:G0-.02});a('mh',0,0,'S',{o:'경모궁 정당',Y:G0+1.35-.02});a('wpa',-17.4,9,'E',{Y:G0+1.35-.02});a('wpb',17.4,9,'W',{Y:G0+1.35-.02});a('ia',0,-16,'S');a('pit',-11.6,-14,'S');a('wel',-23.6,-1.4,'S');
  v(-30,-22.5,34,-22.5,'v');v(-30,-22.5,-30,65.7,'v');v(34,-22.5,34,72.6,'v',[[69.1,2],[90.6,2]]);a('og',34,46.6,'E');a('og',34,68.1,'E');
  a('ig',0,65.7,'S',{o:'경모궁 내삼문',Y:G1-.02});row(5.9,65.7,1,0,'N',['cor','cor'],2,1,{Y:G0-.02});row(-5.9,65.7,-1,0,'N',['cor','cor'],2,1,{Y:G0-.02});v(21,65.7,34,65.7,'v');v(-30,65.7,-21,65.7,'v');
  // the fasting house beside it, with its tower, and the house where the king fasted
  v(34,36.4,55.6,36.4,'v',[[7.4,2]]);a('og',41.4,36.4,'S');v(55.6,36.4,55.6,72.6,'v');a('ajs',46.8,49.6,'W',{o:'경모궁 재실'});a('mml',44.4,64.4,'W');
  v(29.7,72.6,59.8,72.6,'v',[[14,2],[23.6,2]]);a('og',43.7,72.6,'S');a('og',53.3,72.6,'S');v(29.7,72.6,29.7,105,'v',[[19.4,2]]);a('og',29.7,92,'E');v(59.8,72.6,59.8,107.8,'v',[[28.4,2]]);a('og',59.8,101,'E');a('ajs',47.6,90.2,'W');v(59.8,80.6,68.5,80.6,'l',[[4.3,2]]);a('og',64.1,80.6,'S');
  // the middle yard: the square where the king stood, the place where the animals were shown, the tent, the yards of incense and kitchen
  a('pan',3.7,76,'S');a('alt',19.4,82.3,'S');run(15.6,78.4,24,78.4,'l');run(24,78.4,24,86.4,'l');a('tnt',-12,72.6,'S');a('scr',-13,86.4,'E');
  v(-46.5,73.4,-20,73.4,'v',[[21.7,2]]);a('og',-24.8,73.4,'S');v(-20,65.7,-20,73.4,'v');v(-46.5,73.4,-46.5,107.8,'v');a('hdc',-23.5,88.4,'E');a('jsc',-37,84.6,'S');a('wga',-42.4,98.4,'E');a('bgd',-51.6,70,'W');
  // the row of the middle gate: rooms of those who serve, the water clock, bath and royal kitchen
  const mid={Y:G1-.02};a('og',0,107.8,'S',mid);row(-2.9,107.8,-1,0,'N',['ra','rh'],1,1,mid);row(2.9,107.8,1,0,'N',['rc','ra','rb','clp'],1,1,mid);a('og',33.2,107.8,'S',mid);row(37.4,107.8,1,0,'N',['bat','re','rh'],1,1,mid);
  v(57.4,107.8,68.5,107.8,'v');v(-37.6,107.8,-15.8,107.8,'v');row(-38.4,107.8,-1,0,'N',['rh'],1,1,mid);v(-56.4,107.8,-44.2,107.8,'v',[[5.4,2]]);a('og',-51,107.8,'S',mid);
  // the outer yard: instruments, musicians, guards of the gate, tents, the officials' lodging
  a('eg',0,157.4,'S',{o:'경모궁 외문'});a('ins',-39.6,117,'S');a('wel',-26,118.8,'S');a('agc',-41,140,'E');a('g3',-12,142.5,'E');row(25.6,149.6,1,0,'S',['tnr']);a('scr',36.6,136,'W');row(52.6,121.6,0,1,'W',['re','rc','ra']);
  // ---- Hamchunwon: the garden wall with its gates
  f='h';run(-50,-156,45,-156,'w',[[50,2]]);a('ogg',0,-156,'S');run(45.4,-156,45.4,-120,'w');run(45.4,7.4,45.4,155,'w');run(45,155,-47,155,'w');run(-47,155,-52,20,'w',[[60,2]]);a('ogg',-49.2,95.1,PI/2);run(-52,20,-50,-156,'w',[[80,2.1]]);a('ogg',-50.9,-60,'E');row(-46,-50,0,1,'E',['rb','rh']);
  // ---- the King's Own Guard, after the view of 1799 and the plan of 1801: stores along the main road
  f='y';const W0=(t,o)=>[.1267*t+.9919*o,-.9919*t+.1267*o],west=(t,ks,o=3.3,e0=1,e1=1)=>line(...W0(t,o),.1267,-.9919,true,ks,e0,e1),wd=Math.atan2(.9919,.1267);
  west(1.4,['mig','mig','mig','mig','mig','mig','mig','mig']);a('gta',...W0(63.3,3.4),wd+PI,{f:['by'],o:'장용영'});west(67.4,['rb','wep','can','wep','opn','opn','mig','mig','ra']);west(133.8,['lou','lou','lob','lob','lou','lou','loc','lob'],3.5);
  run(...W0(192,.6),...W0(211.4,.6),'w');west(212,['wep','can'],3.3);run(...W0(227,.6),...W0(239.8,.6),'w');
  // the north wall, the armoury, the pond with its pavilion of straw, the jars, the clerks
  run(31.2,-237.6,87,-236.6,'w',[[4.2,1.9]]);a('ogg',35.4,-237.5,'S');row(37,-230.6,1,0,'S',['lob','lob','loc','lob','lob']);a('pn1',57.5,-206.7,'S',{Y:levY(57,-206)});a('hxp',55,-208.4,'N',{Y:levY(57,-206)});
  run(34.4,-201.6,48.6,-201.6,'w');run(34.4,-201.6,34.4,-190.6,'w');run(48.6,-201.6,48.6,-190.6,'w');for(const[x,z]of[[38.2,-199.2],[44.4,-199.2],[38.2,-196.4],[44.4,-196.4],[41.4,-193.4]])a('jrs',x,z,'S');row(34.4,-186.6,1,0,'S',['rc','rh']);row(51,-191.4,1,0,'S',['rb','ra','rc']);
  // the inner great hall and the officers around it
  a('nih',56.4,-173.4,'S',{o:'장용영 내대청'});a('dsc',76.4,-199,'S');a('smh',75.4,-169,'S');a('wel',32.6,-160,'S');a('wel',63.4,-141.4,'S');row(84.6,-161.6,0,1,'W',['mig','mig','mig','mig']);
  a('gkt',40.2,-139.4,'S');a('sam',54.6,-131.4,'S');run(47.8,-131.4,49.6,-131.4,'w');row(60.6,-128.2,1,0,'N',['lou','loc','lou'],1,1);a('oeh',39.6,-118.6,'S',{o:'장용영 대청'});a('wel',28.6,-118,'S');
  row(60.4,-117.4,1,0,'S',['rc','ra']);row(66,-109.4,1,0,'N',['sta','sta']);run(60.6,-105.4,81.4,-105.4,'w');row(94.6,-126.6,0,1,'W',['ra','rb','rc']);a('prv',95,-101.6,'W');row(95.6,-98.8,0,1,'W',['sta','ra']);
  a('smh',84.4,-96.4,'S');run(76.6,-105.4,76.6,-88.4,'w');run(82,-105.4,91.8,-105.4,'w',[[6.6,1.9]]);a('ogg',88.6,-105.4,'S');
  // the edge toward the north-east: quarters of the soldiers from the provinces, open stores
  line(...[87.2+.409*1.2-.912*3.3,-236.2+.912*1.2+.409*3.3],.4093,.9124,true,['bar','bar','bar','rb','bar','bar','bar','rh']);line(...[113.1+.3375*1.4-.941*3.3,-178.2+.941*1.4+.3375*3.3],.3375,.9413,true,['opn','wep','opn','opn','can','opn']);
  run(78,-236.4,101.4,-127.8,'w',[[48.6,1.9]]);a('ogg',88.2,-188.9,Math.atan2(.9775,-.2106));a('prv',101.6,-146,'W');run(98.6,-127.4,130.4,-127.4,'w',[[10,1.9]]);a('ogg',108.6,-127.4,'S');run(128.2,-133.4,130.6,-127.4,'w');
  // the east gate, the great pond, the fire carts, the workshops
  run(98.6,-127.4,98.6,-75.4,'w',[[48,2.2]]);a('gto',98.2,-79.4,'E');run(98.6,-75.4,93.6,-75.4,'w');run(93.6,-75.4,93.6,-60.6,'w');run(93.6,-60.6,98.6,0,'w',[[39.3,1.9]]);a('ogg',96.8,-21.4,Math.atan2(.9966,-.0822));run(98.6,0,.4,0,'w');
  a('pn2',67.3,-51.6,'S',{Y:levY(67,-52)});row(51.6,-29.8,0,1,'W',['hwa','hwa','hwa']);row(39,-4.2,1,0,'N',['hwa','hwa']);a('prv',58.2,-5,'W');row(15.4,-3.8,1,0,'N',['re']);run(18,-67.4,18,-51.6,'w');
  row(61.4,-25.6,1,0,'S',['rb','rh']);a('smh',79.6,-25.8,'S');row(85.4,-25.6,1,0,'S',['rc']);row(64.2,-21.8,0,1,'E',['frg','frg']);row(91.6,-21.8,0,1,'W',['frg','opn']);row(62.4,-3.8,1,0,'N',['frg','frg','opn','frg']);a('pn3',78.2,-14.2,'S',{Y:levY(78,-14)});a('wel',24,-76,'S');
  // ---- the Royal Guards Command: no plan of it is known; gate, drill yard, hall and stores as at the other commands
  f='e';a('gta',0,29.4,'S',{f:['be'],o:'어영청'});row(4.4,29.4,1,0,'N',['rb','ra','sta','sta','frg'],0);row(-4.4,29.4,-1,0,'N',['ra','rc','frg','frg','rb'],0);for(const s of[1,-1]){run(s*41.4,31.4,s*44.4,31.4,'w');run(s*44.4,31.4,s*44.4,-34.4,'w')}run(44.4,-34.4,-44.4,-34.4,'w');
  a('cmd',0,-13,'S',{o:'어영청 대청'});row(-41,20.6,0,-1,'E',['wep','wep','can','bar','bar']);row(41,-18.6,0,1,'W',['can','wep','bar','bar','wep']);row(-18,-30.4,1,0,'S',['rb','ra','rc','ra','rb']);a('nca',29,-21,'W');a('nca',-29,-21,'E');a('arm',-15.4,-7,'S');a('arm',15.4,-7,'S');a('flg',-4.6,-2.6,'S');a('flg',4.6,-2.6,'S');for(const s of[1.6,11.4])a('tgt',29,s,'W');a('wel',-30,-31,'S');a('hit',18,22.6,'S');
  // ---- the Left Police Bureau: no plan of it is known
  f='p';{const B1=22.8;a('gto',0,20.2,'S',{f:['bp'],o:'좌포도청'});row(2.1,20.2,1,0,'N',['pat','ra'],0);row(-2.1,20.2,-1,0,'N',['rb','rh'],0);run(17.3,B1,24.4,B1,'w');run(-14.9,B1,-24.4,B1,'w');for(const s of[1,-1])run(s*24.4,B1,s*24.4,-23.4,'w');run(24.4,-23.4,-24.4,-23.4,'w')}
  a('pdh',0,-5,'S',{o:'좌포도청 대청'});row(-20.8,12,0,-1,'E',['lot','rb']);a('cl3',21,8,'W');row(20.8,-17,0,1,'W',['ra','rh']);row(-14.4,-19.2,1,0,'S',['rc','ra','rb']);a('jal',5.4,5.6,'S');a('jal',-6.4,6.4,'S');a('wel',-19.6,-9,'S');
  // ---- Eouigung, after the painting of 1792, which looks at it from the road: the outer row with the closed great gate and the plain one beside it
  f='u';a('gtc',-4.2,42,'S',{o:'어의궁'});a('gto',.9,42,'S');row(3.2,42,1,0,'N',['ra','rh'],0);row(-6.4,42,-1,0,'N',['rb','ra','sta','rh'],0);run(16,44.6,46,44.6,'w');run(-33.8,44.6,-49.4,44.6,'w');run(46,44.6,46,-43.4,'w');run(46,-43.4,-49.4,-43.4,'w');run(-49.4,-43.4,-49.4,44.6,'w');
  row(20,37.6,1,0,'N',['re','rh'],1,1);row(34.6,37.6,1,0,'N',['rh','rh'],1,1);a('bgd',-45,36,'W');
  // the middle row with its two gates, small stores behind it
  row(-39.4,30,1,0,'S',['rb','ra'],1,0);a('gto',-22.8,30,'S');row(-20.6,30,1,0,'S',['rc','ra'],0,0);a('gto',-4,30,'S');row(-1.8,30,1,0,'S',['rb'],0,1);run(6.2,30,46,30,'w',[[5.4,1.9]]);a('ogg',11.6,30,'S');run(-49.4,30,-40.2,30,'w');
  row(17.4,20.6,1,0,'S',['re','ra','rh','rh'],1,1);
  // Joyangnu and the hall made ready for a wedding
  a('jyr',14.6,1.6,'S',{o:'조양루'});a('jb',14.6,1.6,'S');row(1.6,27,0,-1,'E',['ra','rb','rc','rh'],1,1);a('uhg',4.4,-17.6,'S',{o:'어의궁 대청'});a('wed',29.6,-7.4,'S',{o:'어의궁 내대청'});row(22.4,9.6,1,0,'S',['rc','ra'],1,1);row(41.4,8,0,-1,'W',['rb','rh','rh'],1,1);row(14.6,-28.4,1,0,'S',['ra','rh','rb','re'],1,1);
  a('gyh',-19.4,14,'S',{o:'계헌'});run(-25.4,22,-25.4,4,'w');run(-13.2,18,-2.6,18,'w',[[5,1.9]]);a('ogg',-8.2,18,'S');row(-13.6,7.6,1,0,'S',['re','rh'],1,1);
  a('smh',12,-37.4,'S');run(-49.4,-6,-2.6,-6,'w',[[14,1.9],[36,1.9]]);a('ogg',-35.4,-6,'S');a('ogg',-13.4,-6,'S');a('ogg',-2.6,-24.4,'W');run(-2.6,-6,-2.6,-43.4,'w',[[18.4,1.9]]);a('wel',-7.6,-34,'S');a('wel',30,26.2,'S');a('bgd',43,-37,'W');
  return P}
