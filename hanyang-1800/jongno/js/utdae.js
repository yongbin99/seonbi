// The valleys under Inwangsan, called Utdae, in early summer 1800: Cheongpunggye, garden of the Kim family; Sesimdae; Ongnyudong with Cheonghwigak and Jang Hon's house; Songseogwon, the poets' place; the gorge Suseongdong; the cliff Pirundae.
// Recorded (an account of 1766, after Lee and Lee 2011): what stood in Cheongpunggye, and what lay beside what. Surviving: the carved rocks of Cheongpunggye and Pirundae, the gorge and its bridge. Their places and two pieces of stream bed are taken from the map of today.
// Guessed: all distances and heights, the walls and the dwelling of the Kim family, the place of the small hermitage, the course of the Ongnyudong stream, the exact places of Songseogwon, Cheonghwigak and Jang Hon's house (the ward is recorded, not the spot), the paths, where the houses and orchards lie.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,E=PI/2;
// frames, second axis toward the front. c Cheongpunggye (front east, first axis north), s Songseogwon, o Cheonghwigak, i Jang Hon's house, w the gorge (first axis down the stream), p Pirundae, q Sesimdae
export const F={c:fr(-1440,-1864,E),s:fr(-1446,-1300,-.395),o:fr(-1425.5,-1459.2,-.56),i:fr(-1450,-1416,-.35),w:fr(-1765.5,-1357.2,-.417),p:fr(-1482,-914,1.2),q:fr(-1410,-1662,1.2)};
export const at=(f,a,b)=>F[f]?F[f].to(a,b):[a,b]; // other letters: plain map places
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const PLOT={c:[[-18.6,37],[28,37],[28,-50],[-18.6,-50]],s:R4(-19,-14,19,57),o:R4(-7,-5,7.4,4.6),i:R4(-10.6,-6,10.6,13),w:R4(-88,-10,66,10),p:R4(-14,-7,14,11),q:R4(-25,-17,25,17)};
export const PW={};const BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(f,...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
// ---- paths. The first is the road up the valley, kept on one bank and then the other; today a street covers the stream
const A=(f,...L)=>L.map(q=>at(f,...q));
export const MAIN=[[-1388,-1197],[-1400,-1204],[-1414,-1209.5],[-1450,-1223.5],[-1480,-1235],[-1496,-1241],[-1501.6,-1247.8],[-1494.8,-1264.2],[-1500,-1267.5],[-1516,-1271],[-1536,-1281.5],[-1575,-1299],[-1596,-1311],[-1614,-1325],[-1661,-1337],[-1683,-1346],[-1700,-1345]];
export const LANE=[[MAIN,4],[[[-1700,-1345],...A('w',[65.4,-4.8],[65.4,4.8]),[-1706,-1317],[-1722,-1316],[-1742,-1326],[-1764,-1338],[-1786,-1347]],1.8], // over the bridge and along the south side of the gorge
 [A('c',[-4.4,42],[-4.4,36],[-4.4,30],[-7,22],[-10,16.6]),2.6],[A('c',[-10,8.4],[-8.3,5],[-8.3,-4],[-5,-12],[3,-13.2]),1.5],[A('c',[3,-17.4],[3,-22],[2,-26]),1.5],[A('c',[2,-24],[-4,-34],[-6,-40],[-6,-44]),1.4],[A('c',[3,-21],[9,-20],[14,-22.5],[15.6,-29],[17,-36]),1.4],[A('c',[-9,9.8],[-6,10.8],[-1,10.8],[4,9.4],[11,8.9],[16,8.6]),1.6],
 [[[-1454,-1899],[-1428,-1899],[-1404,-1894],[-1394,-1880],[-1396,-1862]],2],[[[-1396,-1860],[-1397,-1848],[-1398,-1835],[-1410,-1823],[-1436,-1815]],2],[[[-1425,-1712],[-1419,-1696],[-1411,-1680],[-1405,-1668]],1.6],[[[-1405,-1668],[-1385,-1665],[-1362,-1663],[-1344,-1668],[-1325,-1674]],1.8],
 [[[-1461,-1373],[-1452,-1350],[-1443,-1328],...A('s',[0,-15],[0,-11])],1.8],[[[-1500,-1267.5],[-1488,-1264],...A('s',[-14,48])],1.8],[A('s',[-14,47],[-17.2,42],[-17.8,34],[-15,26],[-8,19]),1.5],
 [[[-1479,-1499],[-1466,-1484],...A('o',[-22,1.8],[-15,2.4],[-6,4.2],[-1.3,4.6])],1.5],[[[-1411,-1251],[-1414,-1243],[-1415,-1235.4]],2],[[[-1471,-1420],...A('i',[-14,8.6],[-8,8])],1.5],[[[-1388,-930],[-1420,-923],[-1452,-912],...A('p',[0,9])],2.2]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const NEAR=(x,z)=>x>-1880&&x<-1255&&z>-1990&&z<-830;
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
// streams: down from the fall through the gorge to the old bed in the town; Ongnyudong; Cheongpunggye. Place and width
const GORG=[[-1848,-1396,4.4],[-1836,-1389,6],[-1815,-1379.2,7],[-1780,-1363.7,7.2],[-1746,-1348.6,7],[-1726,-1339.7,6],[-1714,-1334.4,4.2],[-1706,-1330.9,3.6],[-1696,-1326.5,3.8],[-1683,-1320.8,3.6],[-1660,-1311.6,4.2],[-1630,-1303,4.2],[-1595,-1292.6,4.2],[-1560,-1279.6,4.4],[-1530,-1268,4.4],[-1498.3,-1256,4.2],[-1470,-1244.6,4.4],[-1440,-1231.6,4.4],[-1410,-1219.4,4]],
 ONG=[[-1566,-1538,1.6],[-1544,-1526,1.8],[-1520,-1512,2],[-1490,-1490,2.2],[-1455,-1468,2.5],[-1420,-1446,2.7],[-1392,-1415,2.8],[-1370,-1375,3],[-1350,-1325,3],[-1332,-1270,3.2],[-1322,-1215,3.2],[-1318.4,-1180,3.4]],
 CHE=[[-1600,-1846,1.6],[-1562,-1838,2],[-1520,-1841,2.2],[-1480,-1841,2.4],[-1440,-1841,2.6],[-1400,-1841.6,2.8],[-1360,-1838,3],[-1320,-1836,3],[-1279,-1837.5,3.2]];
let RUN=[];export const water=(x,z,e=0)=>{if(!NEAR(x,z))return false;for(const{b,p,w}of RUN){if(x<b[0]-9||x>b[2]+9||z<b[1]-9||z>b[3]+9)continue;for(let i=1;i<w.length;i++){const a=i*2;if(Math.abs(p[a]-x)>18||Math.abs(p[a+1]-z)>18)continue;if(seg([[p[a-2],p[a-1]],[p[a],p[a+1]]],x,z)<w[i]/2+e)return true}}return false};
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.4)||onLane(x,z,.4)||water(x,z,.8));
export const BRI=[];
export const deck=(x,z)=>{for(const b of BRI){const c=Math.cos(b.r),s=Math.sin(b.r),u=(x-b.x)*c-(z-b.z)*s,v=(x-b.x)*s+(z-b.z)*c;if(Math.abs(u)<b.hl&&Math.abs(v)<b.hw)return b.y}return null};
export const lift=(x,z)=>NEAR(x,z)?deck(x,z)??(inPlot(x,z,9)||onLane(x,z,2)?terrainH(x,z):null):null;
export const LV={y:76.2,u:78.6,h:80.3,n:83.2,a:85.8,b:84.5,s:62.7,g:57.75,i:63.7,o:64.1,p:71.7};
const upper=(a,b)=>LV.u-.075*clamp(b,-9,9)*clamp((8-a)/2,0,1);
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9],G=[-1706,-1330.9]; // G: the stone bridge
const VILL=[[-1396,-1832,-1300,-1770,7],[-1396,-1925,-1318,-1875,5],[-1572,-1412,-1482,-1345,8],[-1590,-1262,-1500,-1190,7],[-1420,-1400,-1345,-1300,6],[-1440,-1225,-1330,-1185,5],[-1440,-1000,-1395,-850,6]];
export function utdae(){const W=D.W,HS=D.houses.filter(h=>NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)])),R=W.roads,was=[];
  // ---- roads: the one up the valley is laid anew, the others stop at the edge of the plots
  for(const r of[...R])if(r.n==='옥인길'&&r.p[0]<-1400&&r.p.at(-2)<-1400){const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);was.push(P);R.splice(R.indexOf(r),1)}
  {const r=R.find(r=>r.n==='옥인길');if(r){const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);const k=P.findIndex(q=>q[0]<-1390);if(k>0){was.push(P.slice(k-1));r.p=[...P.slice(0,k),MAIN[0]].flat()}}}
  for(const r of[...R]){if(r.w>8||!r.p.some((v,i)=>!(i&1)&&NEAR(v,r.p[i+1])))continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);const Q=[P[0]];for(let i=1;i<P.length;i++){const n=Math.max(1,Math.ceil(Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1])/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    const bad=Q.map(q=>{const f=inPlot(q[0],q[1],r.w/2+.6);return!!f&&f!=='q'||q[0]>-1462&&q[0]<-1428&&q[1]>-1852&&q[1]<-1816});if(!bad.includes(true))continue;const run=[];let c=null,o=null;Q.forEach((q,i)=>{if(bad[i]){c=null;if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q);return}if(o)o.push(q);o=null;if(!c)run.push(c=[]);c.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>7).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  LANE.forEach(([L,w],i)=>R.push({n:i?'':'옥류동 길',w,c:3,p:L.flat()}));
  // ---- ground: terraces, the raised yard of Songseogwon and the broad rock below it, level places for the houses
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('c',18,-42,11,9,LV.a,4);p('c',-6,-44,18,3,LV.b,3);p('c',2,-31,11,13,LV.n,4);p('c',4.7,12.5,43,45,(a,b)=>b+12.5>12.4?LV.y:upper(a+4.7,b+12.5),7);p('c',-12,-19.4,9,6,LV.h,3);
  p('s',0,11,34,46,LV.s,9);p('s',0,50.5,29,10,LV.g,3.4);p('i',0,3,17,15,LV.i,5);p('o',0,0,8,5,LV.o,3);p('p',0,-12,19,10,LV.p+4.3,8);p('p',0,5.4,21,8,LV.p,6);
  {const[x,z]=G,y=(terrainH(x+2,z-5)+terrainH(x-2,z+5))/2;LV.w=y;for(const q of[1,-1])pad(x-q*Math.sin(.417)*6,z+q*Math.cos(.417)*6,5,4,-.417,y,5)}
  // ---- streams
  const old=W.streams.find(s=>Math.abs(s.p[0]+1941)<3&&Math.abs(s.p[1]+1421)<3),mk=C=>{const q=[],cp=i=>C[clamp(i,0,C.length-1)];for(let i=0;i<C.length-1;i++){const[a,b,c,d]=[cp(i-1),cp(i),cp(i+1),cp(i+2)],n=Math.max(1,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/4));for(let e=0;e<n;e++){const t=e/n;q.push([0,1,2].map(v=>.5*(2*b[v]+(c[v]-a[v])*t+(2*a[v]-5*b[v]+4*c[v]-d[v])*t*t+(3*b[v]-a[v]-3*c[v]+d[v])*t*t*t)))}}q.push(C.at(-1));return q};
  const sm=(A,r)=>A.map((_,i)=>{let t=0,n=0;for(let k=-r;k<=r;k++){t+=A[clamp(i+k,0,A.length-1)];n++}return t/n}),bed=(q,dp,lim,ye)=>{const g=sm(q.map(a=>terrainH(a[0],a[1])),1).map(v=>v-.05),o=[];let y=1e9;g.forEach((v,i)=>{y=Math.min(y-.004,v-dp(q[i],i/q.length));if(ye!==undefined)y=Math.max(y,ye);o.push(y)});return{g,dd:g.map((v,i)=>clamp(v-o[i],.4,lim))}}; // bank heights from the ground, a bed that only falls
  const foot=(x,z,q)=>.56+.11*Math.sin(x*.083+z*.061+q*2.1)+.07*Math.sin(x*.21-z*.17+q*4.7),feet=L=>L.flatMap(a=>[0,1].map(q=>foot(a[0],a[1],q)));
  const add=(n,L)=>{W.streams.push({n,nat:1,sl:feet(L),cor:null,d:1.4,dd:L.map(a=>a[4]),p:L.flatMap(a=>[a[0],a[1]]),w:L.map(a=>a[2]),g:L.map(a=>a[3])})};
  let k=0;while(old.p[k*2]<-1404)k++;const Q0=[old.p[k*2],old.p[k*2+1]],gorge=a=>clamp((-1684-a[0])/16,0,1),wob=(q,i,e)=>{const t=Math.min(1,i/4,(q.length-1-i)/4)*e;return[q[i][0]+.5*t*Math.sin(i*.8),q[i][1]+.5*t*Math.sin(i*.63+1),q[i][2]+.35*t*Math.sin(i*1.3)]};
  {const q=mk([...GORG,[...Q0,old.w[k]]]),e=bed(q,a=>lerp(1.1,2.7,gorge(a)),3.1),L=q.map((v,i)=>{const t=clamp((i-q.length+9)/8,0,1);return[...wob(q,i,1-gorge(v)),lerp(e.g[i],old.g[k],t),lerp(e.dd[i],old.d,t)]});old.p=old.p.slice(k*2);old.w=old.w.slice(k);old.g=old.g.slice(k);add('옥류동천 상류',L);const u=W.streams.at(-1),j=W.streams.indexOf(old);u.post=[old.p[2],old.p[3]];u.co=j;u.rk=L.map(a=>a[0]<-1690?1:0);old.pre=u.p.slice(-4,-2);old.co=W.streams.length-1}
  for(const[n,C]of[['옥류동 지류',ONG],['청풍계천',CHE]]){const q=mk(C),e=bed(q,(a,t)=>lerp(.6,1.15,t),1.7);add(n,q.map((v,i)=>[...wob(q,i,1),e.g[i],e.dd[i]]))}
  const S3=W.streams.slice(-3);RUN=S3.map(o=>{const X=o.p.filter((_,i)=>!(i&1)),Z=o.p.filter((_,i)=>i&1);return{o,p:o.p,w:o.w,b:[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}});
  // ---- bridges: the stone one, and trunks covered with earth wherever else a path meets the new streams
  W.bridges=W.bridges.filter(b=>!(b.x<-1396&&NEAR(b.x,b.z)&&Math.abs((b.z+1421)-(b.x+1941)*.364)<22));
  BRI.length=0;BRI.push({x:G[0],z:G[1],r:E-.417,y:LV.w+.12,w:3,hl:5.6,hw:1.0,k:'grg'});
  for(const r of R){if(!r.p.some((v,i)=>!(i&1)&&NEAR(v,r.p[i+1])))continue;for(let i=2;i<r.p.length;i+=2)for(const o of S3)for(let j=1;j<o.w.length;j++){const a=r.p[i-2],b=r.p[i-1],c=r.p[i],d=r.p[i+1],e=o.p[j*2-2],f=o.p[j*2-1],g=o.p[j*2],h=o.p[j*2+1],D_=(c-a)*(h-f)-(d-b)*(g-e);if(Math.abs(D_)<1e-6)continue;const t=((e-a)*(h-f)-(f-b)*(g-e))/D_,u=((e-a)*(d-b)-(f-b)*(c-a))/D_;if(t<0||t>=1||u<0||u>=1)continue;const x=a+(c-a)*t,z=b+(d-b)*t;if(BRI.some(q=>Math.hypot(q.x-x,q.z-z)<14))continue;BRI.push({x,z,r:Math.atan2(b-d,c-a),y:o.g[j]+.36,w:o.w[j],hl:8.4,hw:1.9,k:'skd'})}}
  for(const b of BRI){if(b.k==='skd')for(const e of[-1,1]){const u=e*9.6;pad(b.x+u*Math.cos(b.r),b.z-u*Math.sin(b.r),2.2,2.6,b.r,b.y-.03,3.2)}W.bridges.push({n:b.k==='grg'?'기린교':'',x:b.x,z:b.z,r:b.r,W:b.hw*2,L:b.k==='grg'?6:17,y:b.y,ut:1})}
  // ---- houses: room for plots, paths and water; then the villages under the hill
  const ok=(x,z,r)=>{const f=inPlot(x,z,r*.5+.6);return!f&&!onLane(x,z,r*.64)&&!water(x,z,r*.5+1.6)};let lost=0;for(const h of HS)if(!ok(h[0]/10,h[1]/10,HR[h[3]])){h[0]=h[1]=9e5;lost++}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-y)*100);
  let sd=2741;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},has=HS.filter(h=>h[0]<8e5).map(h=>[h[0]/10,h[1]/10,HR[h[3]]]),RD=R.filter(r=>r.p.some((v,i)=>!(i&1)&&NEAR(v,r.p[i+1]))).map(r=>{const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);return[P,r.w/2]}),stm=W.streams.filter(s=>s===old||s===W.streams[1]).map(s=>{const P=[];for(let i=0;i<s.p.length;i+=2)P.push([s.p[i],s.p[i+1]]);return[P,s.w[0]/2]});let n=0;
  for(const[x0,z0,x1,z1,m]of VILL){let c=0;for(let t=0;t<m*40&&c<m;t++){const x=x0+rnd()*(x1-x0),z=z0+rnd()*(z1-z0),u=rnd(),ty=u<.36?0:u<.62?1:u<.78?10:u<.9?11:2,r=HR[ty],yaw=(rnd()-.5)*.8,v=Math.sin(yaw),q=Math.cos(yaw);if(!ok(x,z,r+1.5)||has.some(o=>Math.hypot(o[0]-x,o[1]-z)<(o[2]+r)*.66+1.5)||RD.some(([P,w])=>seg(P,x,z)<w+r*.6)||stm.some(([P,w])=>seg(P,x,z)<w+r*.6+2))continue;const e=[[5,0],[-5,0],[0,5],[0,-5]].map(([i,j])=>terrainH(x+i*q+j*v,z-i*v+j*q));if(Math.max(...e)-Math.min(...e)>2.3)continue;
      has.push([x,z,r]);D.houses.push([Math.round(x*10),Math.round(z*10),Math.round(yaw*1000),ty,Math.round(terrainH(x,z)*100)]);c++;n++}}
  D.utd=[lost,n];
  // ---- simple halls for views from afar
  const bl=(nm,s,f,a,b,w,d,r,nb,nd,y,o={})=>{const[u,v]=at(f,a,b);W.buildings.push({n:nm,s,x:u,z:v,w,d,r,nb,nd,h:2.9,b:.9,roof:'hip2',st:'pal',l:'hall',y,...o})};bl('청풍지각','靑楓池閣','c',18,2,7.8,5,0,3,2,LV.u,{b:1.5});bl('늠연사','凜然祠','c',2,-31,6,3.6,E,3,1,LV.n,{roof:'gab'});bl('청휘각','淸暉閣','o',0,0,5,3,F.o.r,2,1,LV.o,{b:.6});
  const PL=(id,f,a,b,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at(f,a,b);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('cheongpung','c',-13,0,{ko:'청풍계',hj:'淸風溪',en:'Cheongpunggye, garden of the Kim family',cat:'civic',c:'S',t:'House and garden of the minister Kim Sang-yong from about 1608, kept by his descendants. An account of 1766 walks through it: the straw-roofed pavilion Taegojeong, three square ponds, a rock for the zither, a raised study, a shrine, and words cut in the cliffs. King Jeongjo rested here in 1790 and had it repaired.'});
  PL('sesim','q',0,0,{ko:'세심대',hj:'洗心臺',en:'Sesimdae, the apricot hill',cat:'civic',c:'S',t:'The hill behind the shrine Seonhuigung. In spring about a thousand wild apricots flowered here, like one white tent, and King Jeongjo came with his officials to look and write verses. In early summer the fruit is ripe.'});
  PL('songseok','s',0,4,{ko:'송석원',hj:'松石園',en:'Songseogwon, house of the poets',cat:'civic',c:'D',t:'House of Cheon Su-gyeong, a poet of the middle people, clerks and interpreters who could never hold high office. He taught boys here. From 1786 his friends met as a poets’ club, and two court painters drew their gathering of 1791: by day on the broad rock, by night in the yard under the moon.'});
  PL('cheonghwi','o',0,0,{ko:'청휘각',hj:'淸暉閣',en:'Cheonghwigak in Ongnyudong',cat:'civic',c:'D',t:'Pavilion built in 1685 by the minister Kim Su-hang on a flat rock beside the stream, with a pond before it. The name of the valley, Ongnyudong, was cut in the rock. Its shape here is a guess.'});
  PL('ieom','i',0,0,{ko:'이이엄',hj:'而已广',en:'Jang Hon’s house of three rooms',cat:'civic',c:'D',t:'Jang Hon read proofs in the royal printing office. He had long wished for a small house here, and wrote down all he would do in it, and that it would cost three hundred strings of cash he did not have. He called it Iieom: this, and no more.'});
  PL('suseong','w',0,0,{x:G[0],z:G[1],ko:'수성동 기린교',hj:'水聲洞 麒麟橋',en:'Suseongdong gorge and the bridge Giringyo',cat:'civic',c:'S',t:'The valley of the sound of water. Whole slabs of granite lie across the narrowest place, as Jeong Seon painted them. It is the only old stone bridge inside the walls that still lies where it was laid.'});
  PL('pirun','p',0,0,{ko:'필운대',hj:'弼雲臺',en:'Pirundae cliff',cat:'civic',c:'S',t:'Cliff behind the old house of the minister Yi Hang-bok (1556–1618); the three large letters are said to be his. The houses around grew so many flowering trees that in spring the whole town came up here to see them.'});
  // ---- colour of the ground, woods and open land, channels
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.stroke()},fl=(c,L)=>{c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.closePath();c.fill()},sweep=D.sweep,dig=D.dig;
  const clr=(x,z)=>{const f=inPlot(x,z,1);return!!f&&f!=='q'||onLane(x,z,1.2)};{const N=D.sN;for(let z=-1990;z<-830;z+=2)for(let x=-1880;x<-1255;x+=2)if(clr(x,z)){const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);D.forest[i]=0}}
  const YD=[['c',R4(-17,13,26,36),.8],['c',R4(-17,-11,26,12),.42],['c',R4(-4,-37,8,-24),.6],['c',R4(12,-47,24,-37),.5],['s',R4(-16,-11,16,22),.78],['s',R4(-14,43,14,56),.3],['i',R4(-9,-5,9,12),.74],['p',R4(-12,2,12,10),.4]].map(([f,L,v])=>[L.map(q=>at(f,...q)),v]);
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,7));c.globalCompositeOperation='source-over';for(const[L,v]of YD){c.fillStyle=`rgba(255,60,0,${v})`;fl(c,L)}c.strokeStyle='rgba(255,60,0,.86)';for(const[L,w]of LANE)px(c,L,w);
    c.fillStyle='rgba(60,255,0,.5)';for(let i=D.houses.length-n;i<D.houses.length;i++){const h=D.houses[i],u=h[5]===undefined?.1:1;c.beginPath();c.arc((h[0]*u-W.x0)/2,(h[1]*u-W.z0)/2,HR[h[3]]*.36,0,7);c.fill()}c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.lineCap='round';c.lineJoin='round';const L=S3.map(o=>o.w.map((_,i)=>[o.p[i*2],o.p[i*2+1]]));c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';L.forEach(l=>px(c,l.slice(0,-2),13));px(c,[[-1950,-1424],[-1743,-1349],[-1546,-1274],[-1416,-1222]],14);c.globalCompositeOperation='lighten';c.strokeStyle='rgb(0,255,0)';S3.forEach((o,k)=>{for(let i=1;i<o.w.length;i++)px(c,[L[k][i-1],L[k][i]],(o.w[i]+o.w[i-1])/2+2)});c.restore()};(D.digs||(D.digs=[])).push([-2010,-2060]);
  const open=D.open;D.open=(x,z)=>{if(open?.(x,z))return true;if(!NEAR(x,z))return false;const f=inPlot(x,z,.6);return!!f&&f!=='q'||onLane(x,z,.4)||water(x,z,.8)}}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','ra rb rc rh rf ogg gto wel prv w10 w5 w2'],['Nb_','tst jrs'],['N_','mwl mws sgt jig stk psn pny'],['Jh_','rka rkb skd'],['V_','pnd']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Ut_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='c';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const put=(k,u,v,r,o={})=>P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z);put(k,u,v,F[f].r+(Q[d]??d),o)};
  const run=(x0,z0,x1,z1,k='m',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if(k!=='t'&&'cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6&&k!=='m'?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k==='m'?(n===2.5?'mws':'mwl'):k+(n===2.5?'c':n===5?'b':'a'),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const row=(x,z,ux,uz,d,ks,e0=1,e1=1,o={})=>{const fw=Math.atan2(-uz,ux);if(e0)a('rf',x,z,fw+PI,o);let t=0;for(const k of ks){const l=k==='rh'?4.8:7.2;a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1)a('rf',x+ux*t,z+uz*t,fw,o)};
  // ---- Cheongpunggye. In this frame S looks east, W south. The lower yard: gate, rooms of the household, well
  const Y={Y:LV.y},U={Y:LV.u},U1={Y:upper(0,12)};a('gto',-4.4,34.6,'S',Y);row(-6.5,34.6,-1,0,'N',['rh'],0,1,Y);row(-2.3,34.6,1,0,'N',['ra','rb','rc'],0,1,Y);run(-11.3,35.4,-17.5,35.4);run(19.6,35.4,26.4,35.4);run(-17.5,35.4,-17.5,-11);run(26.4,35.4,26.4,-5);
  row(24,14.4,0,1,'W',['rh','rb','ra'],1,1,Y);a('wel',16,28.6,'S',Y);a('jrs',10.4,27.6,'W',Y);a('stk',-14.2,30,'E',Y);a('pny',-14.6,24.6,'E',Y);a('psn',-12.8,20,'E',Y);a('jig',20.2,25.4,'W',Y);a('prv',-15.4,15.6,'E',Y);
  // the terrace: wall with steps, pavilion, ponds, the zither rock, the raised study and the terrace of two pines beside it
  run(-17.4,12.4,-11.6,12.4,'t',[],{...U1,y:-.03});run(-8.4,12.4,7,12.4,'t',[],{...U1,y:-.03});run(7,12.4,26.4,12.4,'t',[],{...U,y:-.03});a('tst',-10,12.5,'S',{Y:U1.Y});
  a('tgj',-13.2,0,'S',{Y:upper(-13,0),o:'청풍계 태고정'});a('pds',-4,0,'S',{Y:LV.u,o:'청풍계 세 못'});a('rkb',-4,-15.4,.6,{y:-.5});a('tgs',3.9,-1,'S',{Y:LV.u-.05,o:'청풍계 탄금석'});a('cpg',18.6,2,'W',{...U,o:'청풍계 청풍지각'});a('rka',24.6,-9.6,2.2,{y:-.4});a('rkb',17.4,-10.6,1,{y:-.5});
  a('hsd',-12,-19,'S',{Y:LV.h-.05,o:'청풍계 회심대'});a('tst',3,-13,'S',{Y:81.0});a('nys',2,-31,'S',{Y:LV.n,o:'청풍계 늠연사'});a('dmr',9.4,-26.6,'S',{Y:terrainH(...at('c',9.4,-25.6))-.1,o:'청풍계 대명일월'});a('bsr',-6,-47.6,'S',{Y:LV.b,o:'청풍계 백세청풍'});a('iie',18,-42,'S',{Y:LV.a,o:'청풍계 원심암'});
  // ---- Songseogwon: wall round the yard, house, cliff and broad rock by the stream
  f='s';const S={Y:LV.s};run(-15.6,-11,15.6,-11,'m',[[15.6,1.2]],S);a('sgt',0,-11,'S',S);run(-15.6,-11,-15.6,16,'m',[],S);run(15.6,-11,15.6,16,'m',[],S);a('ssw',0,0,'S',{...S,o:'송석원'});a('jrs',-9.4,-3,'E',S);a('wel',10.6,6,'S',S);a('stk',11.4,-5.6,'W',S);a('jig',-8,5.4,.5,S);a('rkb',-1,24.5,.8,{Y:LV.s-.5});a('rkb',9.6,23,2.6,{Y:LV.s-.6});
  a('grk',0,46.6,'S',{Y:LV.g+.25,o:'송석원 시사'});
  // ---- Ongnyudong: pavilion on its rock, pond, the rock with the name; Jang Hon's house
  f='o';a('chw',0,0,'S',{Y:LV.o+.12,o:'청휘각'});a('pnd',9.4,-.4,'S');a('okr',-15,-2.6,'S',{y:-.25,o:'옥류동 바위'});
  f='i';const I={Y:LV.i};a('iie',0,0,'S',{...I,o:'이이엄'});run(-9.4,-5,9.4,-5,'m',[],I);run(9.4,-5,9.4,12,'m',[],I);run(-9.4,-5,-9.4,12,'m',[[13,1.2]],I);a('sgt',-9.4,8,'E',I);run(-9.4,12,9.4,12,'m',[],I);a('wel',5.8,8.2,'S',I);a('jrs',-6,-2.8,'S',I);a('stk',7,.6,'W',I);
  // ---- the gorge: a fall at its head, rocks on both sides, the bridge
  f='w';{const o=RUN[0].o,near=(x,z)=>{let i=0,m=1e9;for(let j=0;j<o.w.length;j++){const d=Math.hypot(o.p[j*2]-x,o.p[j*2+1]-z);if(d<m){m=d;i=j}}return i},bedY=(x,z)=>{const i=near(x,z);return o.g[i]-o.dd[i]};{const[x,z]=[-1852,-1399];put('sgf',x,z,.95,{Y:bedY(-1846,-1395)+.05,o:'수성동'})}
    let j=0;for(const[x,q]of[[-71,1],[-64,-1],[-55,1],[-49,-1],[-40,1],[-33,-1],[-24,1],[-18,-1],[-8,1],[-1,-1],[8,1],[15,-1],[24,1],[31,-1],[40,1],[45,-1]]){const[u,v]=at('w',x,-q*3.3);put(j%3===1?'sgb':j%3===2&&q<0?'sgb':'sga',u,v,q>0?-.417:PI-.417,{Y:bedY(u,v)+.1});j++}
    for(const[k,x,z,r]of[['rkb',53,-3.9,.4],['rka',55,4.1,2.4],['rka',74.5,-3.8,1.2],['rkb',76,3.6,3.3],['rkb',85,-3.6,5]]){const[u,v]=at('w',x,z);put(k,u,v,r,{Y:terrainH(u,v)-.55})}}
  // ---- Pirundae and Sesimdae
  f='p';a('prd',0,0,'S',{Y:LV.p-.05,o:'필운대'});a('rkb',-12.6,-3.4,1.1,{y:-.5});f='q';const[x1,z1]=at('q',-3,2);put('pic',x1,z1,1.2,{o:'세심대'});a('apb',8,-4,.2);a('apb',-13,-7,-.5);f='p';{const[u,v]=at('p',8.6,7.2);put('pic',u,v,.3,{Y:LV.p})}
  // ---- boulders in the beds, bridges
  f='m';const along=(o,i,q,t)=>{const a=Math.max(0,i-1),b=Math.min(o.w.length-1,i+1),dx=o.p[b*2]-o.p[a*2],dz=o.p[b*2+1]-o.p[a*2+1],l=Math.hypot(dx,dz)||1;return[o.p[i*2]+dz/l*q*t,o.p[i*2+1]-dx/l*q*t]},shy=(x,z)=>BRI.some(b=>Math.hypot(b.x-x,b.z-z)<11)||onLane(x,z,3)||['c','s','o','i'].some(k=>inPlot(x,z,k==='o'?3:0)===k);
  {let sd=83;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};RUN.forEach(({o},n)=>{let d=6+R()*6;for(let i=2;i<o.w.length-3;i++){d-=Math.hypot(o.p[i*2]-o.p[i*2-2],o.p[i*2+1]-o.p[i*2-1]);if(d>0)continue;d=13+R()*R()*40;const q=R()<.5?1:-1,w=o.w[i]/2,[x,z]=along(o,i,q,w*(.8+R()*.9));if(!n&&x<-1690||shy(x,z))continue;put(R()<.45?'rka':'rkb',x,z,R()*6.28,{Y:o.g[i]-o.dd[i]*(.5+R()*.4)-.35})}})}
  f='b';for(const b of BRI)put(b.k,b.x,b.z,b.k==='skd'&&'cd'.includes(T4(b.r))?b.r+PI:b.r,{Y:b.y,o:b.k==='grg'?'수성동 기린교':undefined});
  return P}
