// The valley outside Changuimun in early summer 1800: Segeomjeong on its boulder, the awning rock, the carved rock and the hill Tangchundae, the camp Chongyungcheong, the paper works Jojiseo, the granaries of Pyeongchang, the white Buddha downstream.
// Recorded or surviving: the pavilion's plan and its rock, the order of things along the stream on old maps, the two flagpole stones in the yard of the camp, the carved words, the figure on its boulder. The stream follows its old bed, which fits an air photograph of the site.
// Guessed: every plan of the camp, the paper works and the granaries, the shooting pavilion, the bridges, the fall, where the houses and orchards lie. The Buddha's place is right to within a few dozen metres only.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames, second axis toward the front. s pavilion, r awning rock, y carved rock, t hill, c camp, a shooting pavilion, j paper works, p granaries, w fall, o Buddha
export const F={s:fr(-2048,-3429.6,-.24),r:fr(-2012,-3415.6,-.20),y:fr(-2012,-3468,.06),t:fr(-1890,-3424,0),c:fr(-1932,-3664,0),a:fr(-1950,-3748,-2.90),j:fr(-1872,-3762,0),p:fr(-1600,-3850,0),w:fr(-1704,-3294,-2.29),o:fr(-2576.7,-2978.4,-.477)};
export const at=(f,a,b)=>F[f]?F[f].to(a,b):[a,b]; // other letters: plain map places
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const PLOT={s:R4(-9,-17,9,9),r:R4(-12.5,-6,12.5,7.4),y:R4(-4.4,-3.6,4.4,2),t:R4(-25,-27,25,27),c:R4(-28,-51,28,51),a:R4(-7,-5,7,8),j:R4(-29,-31,29,31),p:R4(-46,-31,46,31),w:R4(-7.6,-8,7.6,6),o:R4(-8,-6,8,3.4),x:R4(-10,8,10,150)};
const PW={},BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(f==='x'?'a':f,...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
// the road from the gate's road over the stream, behind the pavilion and up to the camp and the paper works; then the lanes that leave it
export const MAIN=[[-2050,-3219.5],[-2078,-3262],[-2086,-3310],[-2085,-3395],[-2083,-3424],[-2079,-3444],[-2060,-3452],[-2020,-3458],[-1985,-3463],[-1955,-3479],[-1932,-3530],[-1920,-3575],[-1906,-3594],[-1898.6,-3613],[-1897,-3640],[-1893,-3680],[-1890,-3716],[-1889,-3723]];
const EAST=[[-1889,-3723],[-1852,-3722],[-1840,-3711.4],[-1827,-3700],[-1795,-3714],[-1755,-3748],[-1700,-3778],[-1645,-3783],[-1607,-3787],[-1602,-3806],[-1600,-3819]];
export const LANE=[[MAIN,4.4],[EAST,3.2],[[[-1932,-3612],[-1929,-3598],[-1913,-3586]],4],[[[-1889,-3723],[-1925,-3722],[-1942,-3735],[-1946,-3741]],2.4],[[[-1872,-3722.5],[-1872,-3731]],3.6],[[[-2044,-3447],[-2044,-3454]],2],[[[-2078,-3262],[-2030,-3312],[-1960,-3336],[-1900,-3333],[-1840,-3322],[-1790,-3340],[-1745,-3313],[-1722,-3305]],1.8],[[[-2460,-3101],[-2505,-3042],[-2544,-2990],[-2568,-2973]],1.8],[[[-1955,-3479],[-1936,-3452],[-1921,-3437]],1.6]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const NEAR=(x,z)=>x>-2640&&x<-1380&&z>-4220&&z<-2930;
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
// the streams that are not in the survey: down the valley of Gugi, along the foot of Pyeongchang, and from the fall. Place and width
const GUGI=[[-2035,-4200,3],[-2026,-4120,3.4],[-2010,-4050,3.8],[-1998,-3990,4.2],[-1981,-3940,4.6],[-1938,-3884,5],[-1885,-3838,5.6],[-1832,-3803,6],[-1812,-3783,6.4],[-1799,-3756,6.8]],PYEO=[[-1400,-3866,3.4],[-1460,-3846,4],[-1520,-3822,4.6],[-1580,-3806,5],[-1640,-3801,5.6],[-1700,-3796,6.2],[-1735,-3784,6.8]],FALL=[[-1706,-3296,3],[-1717,-3306,3.4],[-1733,-3321,3],[-1754,-3338,3.2],[-1776,-3356,3.6],[-1799,-3374,4]];
let RUN=[];export const water=(x,z,e=0)=>{if(!NEAR(x,z))return false;for(const{b,p,w}of RUN){if(x<b[0]-12||x>b[2]+12||z<b[1]-12||z>b[3]+12)continue;for(let i=1;i<w.length;i++){const a=i*2;if(Math.abs(p[a]-x)>24||Math.abs(p[a+1]-z)>24)continue;if(seg([[p[a-2],p[a-1]],[p[a],p[a+1]]],x,z)<w[i]/2+e)return true}}return false};
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.4)||onLane(x,z,.4)||water(x,z,.8));
export const BRI=[],WASH=[];
export const deck=(x,z)=>{for(const b of BRI){const c=Math.cos(b.r),s=Math.sin(b.r),u=(x-b.x)*c-(z-b.z)*s,v=(x-b.x)*s+(z-b.z)*c;if(Math.abs(u)<8.4&&Math.abs(v)<1.9)return b.y}return null};
export const lift=(x,z)=>NEAR(x,z)?deck(x,z)??(inPlot(x,z,9)||onLane(x,z,2)?terrainH(x,z):null):null;
export const LV={s:78.4,r:76.8,t:85.6,c:86,a:88.1,j:86.9,p:97.4,w:84.6,o:64.9};
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
// where the people of the valley live: papermakers, soldiers of the camp, orchard keepers. Corners and number
const VILL=[[-1872,-3606,-1796,-3470,13],[-2004,-3566,-1942,-3486,8],[-2178,-3338,-2096,-3240,9],[-2062,-3348,-1905,-3250,13],[-1730,-3772,-1652,-3722,6],[-1560,-3800,-1440,-3700,10],[-1560,-3905,-1500,-3845,4],[-1908,-3898,-1856,-3858,3]];
export function jaha(){const W=D.W,HS=D.houses.filter(h=>NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  // the hill inside the bend, the ground under courts and sheds
  p('t',0,0,42,46,(a,b)=>LV.t+.5*Math.cos(clamp(Math.hypot(a,b)/34,0,1)*PI/2)+.16*Math.sin(a*.31)*Math.cos(b*.27),22);p('s',0,-10,13,9,LV.s,5);p('c',0,0,56,102,LV.c,11);p('a',0,1,14,13,LV.a,7);p('j',0,0,58,62,LV.j,9);p('p',0,0,92,62,LV.p,12);p('o',0,-1.4,15,8,LV.o,5);p('w',0,-.5,11,5,LV.w,5);
  {const y=terrainH(...at('y',0,1.6));p('y',0,1,7,3,y,4)}
  // ---- streams
  const s=W.streams.find(s=>s.n==='홍제천'&&s.p.length>400),q0=[s.p[0],s.p[1]],mk=(C,end,y1)=>{const q=[],cp=i=>C[clamp(i,0,C.length-1)];for(let i=0;i<C.length-1;i++){const[a,b,c,d]=[cp(i-1),cp(i),cp(i+1),cp(i+2)],n=Math.max(1,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/4));for(let e=0;e<n;e++){const t=e/n;q.push([0,1,2].map(v=>.5*(2*b[v]+(c[v]-a[v])*t+(2*a[v]-5*b[v]+4*c[v]-d[v])*t*t+(3*b[v]-a[v]-3*c[v]+d[v])*t*t*t)))}}q.push(C.at(-1));return q};
  const sm=(A,r)=>A.map((_,i)=>{let t=0,n=0;for(let k=-r;k<=r;k++){t+=A[clamp(i+k,0,A.length-1)];n++}return t/n});
  const bed=(q,d0,d1,lim,ye)=>{ // bank heights from the ground, a bed that only falls
    const g=sm(q.map(a=>terrainH(a[0],a[1])),1).map(v=>v-.05),o=[];let y=1e9;g.forEach((v,i)=>{y=Math.min(y-.004,v-lerp(d0,d1,i/g.length));if(ye!==undefined)y=Math.max(y,ye);o.push(y)});return{g,dd:g.map((v,i)=>clamp(v-o[i],.45,lim))}};
  // the survey begins where the two valleys meet: above that the stream of Pyeongchang is added to it, and the upper course runs between natural banks
  let k=0;while(s.p[k*2]>-2128||k<60)k++;const P=[],w=[],g=[];for(let i=0;i<=k;i++){P.push([s.p[i*2],s.p[i*2+1]]);g.push(s.g[i])}const wide=(x,z)=>{const n=(a,b,r)=>Math.exp(-(((x-a)**2+(z-b)**2)/(r*r)));return 13+2.5*Math.sin(x*.07+z*.05)*.6-1.2*n(-2048,-3420,16)+7*n(-2010,-3412,17)};
  const E=mk([...PYEO,[...q0,8]]),e=bed(E,.8,1.4,2.2);E.pop();
  const up=E.map((a,i)=>[a[0],a[1],a[2],e.g[i],e.dd[i]]),lo=P.map((a,i)=>[...a,lerp(8,i>k-10?lerp(wide(...a),16,(i-k+10)/10):wide(...a),clamp(i/16,0,1)),g[i],lerp(lerp(1.4,1.75,clamp(i/40,0,1)),s.d,clamp((i-k+14)/14,0,1))]),all=[...up,...lo];
  {const j=up.length;for(let i=1;i<=6;i++){const t=i/7;all[j-i][3]=lerp(lo[0][3],all[j-i][3],t)}} // the two courses meet at one height
  const foot=(x,z,q)=>.56+.11*Math.sin(x*.083+z*.061+q*2.1)+.07*Math.sin(x*.21-z*.17+q*4.7),feet=L=>L.flatMap(a=>[0,1].map(q=>foot(a[0],a[1],q)));
  const add=(n,L)=>{W.streams.push({n,nat:1,sl:feet(L),cor:null,d:1.5,dd:L.map(a=>a[4]),p:L.flatMap(a=>[a[0],a[1]]),w:L.map(a=>a[2]),g:L.map(a=>a[3])})};
  s.p=s.p.slice(k*2);s.w=s.w.slice(k);s.g=s.g.slice(k);add('홍제천 상류',all);
  {const u=W.streams.at(-1),Q=s.w.map((_,i)=>[s.p[i*2],s.p[i*2+1]]),gate=(W.places.find(q=>q.id==='hongji')||{x:-2214,z:-3359}); // the two parts are one stream; only at the five arches it has walls
    Object.assign(s,{nat:1,cor:null,dd:s.w.map(()=>s.d),sl:Q.flatMap(a=>{const t=clamp((Math.hypot(a[0]-gate.x,a[1]-gate.z)-46)/24,0,1);return[0,1].map(q=>lerp(.97,foot(a[0],a[1],q),t))}),pre:P[k-1],co:W.streams.length-1});Object.assign(u,{post:Q[1],co:W.streams.indexOf(s)})}
  for(const[n,C,a,b]of[['구기천',GUGI,.7,1.3],['백사실천',FALL,.6,1.3]]){const q=mk(C),e=bed(q,a,b,2.2);add(n,q.map((v,i)=>[v[0]+.5*Math.sin(i*.8)*Math.min(1,i/4,(q.length-1-i)/4),v[1]+.5*Math.sin(i*.63+1)*Math.min(1,i/4,(q.length-1-i)/4),v[2]+.35*Math.sin(i*1.3),e.g[i],e.dd[i]]))}
  const S3=W.streams.slice(-3);RUN=S3.map(o=>{const X=o.p.filter((_,i)=>!(i&1)),Z=o.p.filter((_,i)=>i&1);return{o,p:o.p,w:o.w,b:[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}});
  WASH.length=0;for(const[x,z]of[[-1829,-3744],[-1868,-3694]]){const o=S3[0];let i=0,m=1e9;for(let j=0;j<o.w.length;j++){const d=Math.hypot(o.p[j*2]-x,o.p[j*2+1]-z);if(d<m){m=d;i=j}}const dx=x-o.p[i*2],dz=z-o.p[i*2+1],l=Math.hypot(dx,dz),t=o.w[i]/2*.34+2.3;WASH.push([o.p[i*2]+dx/l*t,o.p[i*2+1]+dz/l*t,Math.atan2(-dx,-dz),o.g[i]-o.dd[i]+.5])}
  // ---- road and lanes; where the road meets the water it goes over on trunks covered with earth
  LANE.forEach(([L,w],i)=>W.roads.push({n:i?'':'조지서 길',w,c:i?3:2,p:L.flat()}));
  BRI.length=0;for(const[L]of LANE)for(let i=1;i<L.length;i++)for(const o of S3)for(let j=1;j<o.w.length;j++){const[a,b]=L[i-1],[c,d]=L[i],e=o.p[j*2-2],f=o.p[j*2-1],g=o.p[j*2],h=o.p[j*2+1],D_=(c-a)*(h-f)-(d-b)*(g-e);if(Math.abs(D_)<1e-6)continue;const t=((e-a)*(h-f)-(f-b)*(g-e))/D_,u=((e-a)*(d-b)-(f-b)*(c-a))/D_;if(t<0||t>=1||u<0||u>=1)continue;const x=a+(c-a)*t,z=b+(d-b)*t;if(BRI.some(q=>Math.hypot(q.x-x,q.z-z)<12))continue;BRI.push({x,z,r:Math.atan2(b-d,c-a),y:o.g[j]+.36,w:o.w[j]})}
  for(const b of BRI){for(const e of[-1,1]){const u=e*9.6;pad(b.x+u*Math.cos(b.r),b.z-u*Math.sin(b.r),2.2,2.6,b.r,b.y-.03,3.2)}W.bridges.push({n:'',x:b.x,z:b.z,r:b.r,W:3.8,L:17,y:b.y,jah:1})}
  // ---- houses: room for plots, lanes and water; then the villages of the valley
  const ok=(x,z,r)=>!inPlot(x,z,r*.5+.6)&&!onLane(x,z,r*.64)&&!water(x,z,r*.5+2);for(const h of HS)if(!ok(h[0]/10,h[1]/10,HR[h[3]])){h[0]=h[1]=9e5}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-y)*100);
  let sd=1747;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},old=HS.filter(h=>h[0]<8e5).map(h=>[h[0]/10,h[1]/10,HR[h[3]]]);let n=0;
  for(const[x0,z0,x1,z1,m]of VILL){let c=0;for(let t=0;t<m*40&&c<m;t++){const x=x0+R()*(x1-x0),z=z0+R()*(z1-z0),u=R(),ty=u<.34?0:u<.64?1:u<.78?10:u<.9?11:2,r=HR[ty],yaw=(R()-.5)*.8,v=Math.sin(yaw),q=Math.cos(yaw);if(!ok(x,z,r+1.5)||old.some(o=>Math.hypot(o[0]-x,o[1]-z)<(o[2]+r)*.66+1.5))continue;const e=[[5,0],[-5,0],[0,5],[0,-5]].map(([i,j])=>terrainH(x+i*q+j*v,z-i*v+j*q));if(Math.max(...e)-Math.min(...e)>1.9)continue;
      old.push([x,z,r]);D.houses.push([Math.round(x*10),Math.round(z*10),Math.round(yaw*1000),ty,Math.round(terrainH(x,z)*100)]);c++;n++}}
  D.vilj=n;
  // ---- the simple buildings of the first version stand where the new ones do, for views from afar
  const mv=(re,f,a,b,d=0)=>{const o=W.buildings.find(o=>re.test(o.n||''));if(o){const[x,z]=at(f,a,b);Object.assign(o,{x,z,r:F[f].r+d,y:LV[f]})}};
  W.buildings=W.buildings.filter(b=>!/^(조지서|총융청) (행랑|동각|서각)/.test(b.n||''));mv(/^세검정$/,'s',0,1.4);mv(/^조지서$/,'j',0,27.4);mv(/^조지서 대청/,'j',0,-22);mv(/^총융청$/,'c',0,47);mv(/^총융청 대청/,'c',0,-20);
  {const near=(d,x0,x1,z0,z1)=>{for(let i=0;i<d.p.length;i+=2)if(d.p[i]<x0||d.p[i]>x1||d.p[i+1]<z0||d.p[i+1]>z1)return false;return d.k===1};W.dams=W.dams.filter(d=>!near(d,-1940,-1890,-3420,-3372)&&!near(d,-1858,-1760,-3563,-3496));for(const[f,a,b]of[['c',27,50],['j',28,30],['p',45,30]])W.dams.push({k:1,h:2.2,p:[[-a,b],[-a,-b],[a,-b],[a,b],[-a,b]].flatMap(q=>at(f,...q)),jh:1})}
  const C=Array.isArray(W.compounds)?W.compounds:Object.values(W.compounds);for(const[id,f,w,d]of[['jojiseo','j',56,60],['chongyung','c',54,100]]){const c=C.find(c=>c.id===id);if(c)Object.assign(c,{x:F[f].x,z:F[f].z,w,d,r:F[f].r})}
  const PL=(id,f,a,b,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at(f,a,b);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('segeom','s',0,1.4,{t:'The pavilion over the stream, its name means washing swords. Three traditions tell how it began; the one most often repeated ties it to the camp that moved here in 1747. It burned down in 1941 and was built again in 1977 after a fan painting by Jeong Seon.'});
  PL('chail','r',0,0,{ko:'차일암',hj:'遮日巖',en:'Chail-am, the awning rock',cat:'civic',c:'S',t:'The broad rock on which awnings were pitched when the drafts of the royal annals had been washed. In ordinary years boys practised writing on it, and the stone was never free of ink.'});
  PL('yeonyung','y',0,0,{ko:'연융대',hj:'鍊戎臺',en:'Yeonyungdae, the carved rock',cat:'civic',c:'I',t:'In 1754 King Yeongjo gave the hill Tangchundae a new name, Yeonyungdae, the terrace where soldiers are trained, and had it cut in the rock. The rock was lost when the road was widened in 1972; its exact place here is a guess.'});
  PL('tangchun','t',0,0,{ko:'탕춘대',hj:'蕩春臺',en:'Tangchundae hill',cat:'civic',c:'I',t:'The low hill inside the bend of the stream, where Yeonsangun built a pleasure house in 1506. Later it was a place for examinations of soldiers and for looking at blossoms.'});
  PL('jojiseo','j',0,0,{en:'Jojiseo, the state paper works',t:'Made the paper for state letters, for the examinations and for the king. Founded as Jojiso in 1415, renamed in 1466, closed in 1882. About 1800 it was in decline: the law book lists 81 papermakers, but a report of 1753 found only seven or eight left.'});
  PL('chongyung','c',0,0,{en:'Chongyungcheong, the camp',t:'Headquarters of the troops that held the mountains north of the capital. Founded in 1624, moved into this valley in 1747. The plan is not known to us; the two stones in its yard are older than the camp and still stand.'});
  PL('pyeongchang','p',0,0,{ko:'평창',hj:'平倉',en:'Pyeongchang, the granaries',cat:'office',c:'D',t:'Stores of grain for the camp and the fortress behind it. The valley still bears their name. A map of the nineteenth century draws about ten buildings north of the stream; their plan is a guess.'});
  PL('okcheon','o',0,0,{ko:'옥천암 백불',hj:'玉泉庵 白佛',en:'The white Buddha of Okcheonam',cat:'temple',c:'S',t:'A seated Bodhisattva, 4.83 metres high, cut in the side of a great boulder by the stream, most likely late in Goryeo, and white all over. People came to it with their wishes. The pavilion over it is later than 1800.'});
  PL('dongnyeong','w',0,0,{ko:'동령폭포',hj:'東嶺瀑布',en:'Dongnyeong Falls',cat:'civic',c:'D',t:'Guides to the sights of the capital name a fall in this valley. Its place and its look here are a guess: a stream drops over ledges on its way down from the east.'});
  // ---- colour of the ground, woods and open land, channels
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.stroke()},fl=(c,L)=>{c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.closePath();c.fill()},sweep=D.sweep,dig=D.dig;
  const clr=(x,z)=>!!inPlot(x,z,2)||onLane(x,z,1.5);{const N=D.sN;for(let z=-4210;z<-2930;z+=2)for(let x=-2640;x<-1380;x+=2)if(clr(x,z)){const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);D.forest[i]=0}}
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.fillStyle='rgb(255,255,0)';for(const f in PW)if(f!=='t')fl(c,PW[f]);c.strokeStyle='rgb(255,255,0)';for(const[L,w]of LANE)px(c,L,w+3);c.globalCompositeOperation='source-over';
    for(const[f,v]of[['s',.5],['c',.74],['a',.5],['j',.8],['p',.72],['o',.5]]){c.fillStyle=`rgba(255,60,0,${v})`;fl(c,PW[f])}c.fillStyle='rgba(255,60,0,.22)';fl(c,PW.x);c.strokeStyle='rgba(255,60,0,.88)';for(const[L,w]of LANE)px(c,L,w);
    c.fillStyle='rgba(60,255,0,.5)';for(let i=D.houses.length-n;i<D.houses.length;i++){const h=D.houses[i],u=h[5]===undefined?.1:1;c.beginPath();c.arc((h[0]*u-W.x0)/2,(h[1]*u-W.z0)/2,HR[h[3]]*.36,0,7);c.fill()}c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.lineCap='round';c.lineJoin='round';const L=S3.map(o=>o.w.map((_,i)=>[o.p[i*2],o.p[i*2+1]]));c.globalCompositeOperation='multiply';c.strokeStyle='rgb(255,0,255)';px(c,L[0].slice(up.length+2,-2),21);c.globalCompositeOperation='lighten';c.strokeStyle='rgb(0,255,0)';S3.forEach((o,k)=>{for(let i=1;i<o.w.length;i++)px(c,[L[k][i-1],L[k][i]],(o.w[i]+o.w[i-1])/2+2)});c.restore()};(D.digs||(D.digs=[])).push([-2400,-4250],[-1420,-4250]);
  const open=D.open;D.open=(x,z)=>open?.(x,z)||NEAR(x,z)&&(!!inPlot(x,z,1)||onLane(x,z,.4)||water(x,z,.8))}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','w10 w5 w2 ra rb rc rh rf sta gto gta ogg dsc nca smh cmd arm flg tgt wel prv'],['L_','lou lob loc lof'],['N_','jig crt oxb pny psn stk hhb dga']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Jh_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='c';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const put=(k,u,v,r,o={})=>P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z);put(k,u,v,F[f].r+(Q[d]??d),{Y:LV[f],...o})};
  const run=(x0,z0,x1,z1,gaps=[],o={})=>{const k='w',L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:7.2,row=(x,z,ux,uz,d,ks,e0=1,e1=1)=>{const fw=Math.atan2(-uz,ux);if(e0)a(two.test(ks[0])?'lof':'rf',x,z,fw+PI);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d);t+=l}if(e1)a(two.test(ks.at(-1))?'lof':'rf',x+ux*t,z+uz*t,fw)};
  // ---- the pavilion and its little court: a gate to the road behind, a smaller one upstream, down to the rocks
  f='s';a('sgj',0,0,'S',{o:'세검정'});run(-7.6,-15.2,7.6,-15.2,[[7.6,1.9]]);a('ogg',0,-15.2,'S');run(-7.6,-15.2,-7.6,-4.6);run(7.6,-15.2,7.6,-4.6,[[6.4,1.9]]);a('ogg',7.6,-8.8,'E');
  f='r';a('chl',0,0,'S',{o:'차일암'});f='y';a('yyd',0,0,'S',{o:'연융대',Y:terrainH(...at('y',0,1))});
  // boulders in the bed and along the banks
  f='m';const along=(o,i,q,t)=>{const a=Math.max(0,i-1),b=Math.min(o.w.length-1,i+1),dx=o.p[b*2]-o.p[a*2],dz=o.p[b*2+1]-o.p[a*2+1],l=Math.hypot(dx,dz)||1;return[o.p[i*2]+dz/l*q*t,o.p[i*2+1]-dx/l*q*t,Math.atan2(-dz*q,dx*q)]},shy=(x,z,e)=>BRI.some(b=>Math.hypot(b.x-x,b.z-z)<11)||WASH.some(w=>Math.hypot(w[0]-x,w[1]-z)<10.5)||['s','r'].some(k=>{const[a,b]=F[k].of(x,z);return Math.abs(a)<(k==='s'?11:15)&&Math.abs(b)<11});
  {let sd=53;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};RUN.forEach(({o},n)=>{let d=6+R()*6;for(let i=2;i<o.w.length-2;i++){d-=Math.hypot(o.p[i*2]-o.p[i*2-2],o.p[i*2+1]-o.p[i*2-1]);if(d>0)continue;d=(n?13:10)+R()*R()*34;const q=R()<.5?1:-1,w=o.w[i]/2,[x,z]=along(o,i,q,w*(.34+R()*.56));if(x<-2150||shy(x,z))continue;put(R()<.45?'rka':'rkb',x,z,R()*6.28,{Y:o.g[i]-o.dd[i]*(.55+R()*.55)})}})}
  // ---- the hill: slabs of rock between the pines
  f='t';for(const[k,x,z,r]of[['rka',-12,14,.4],['rkb',15,-13,2],['rkb',9,20,-1.1]])a(k,x,z,r,{Y:terrainH(...at('t',x,z))-.35});
  // ---- the camp
  f='c';a('gta',0,47,'S',{f:['bdc'],o:'총융청'});row(4.4,47,1,0,'N',['rb','ra','rh'],0);row(-4.4,47,-1,0,'N',['rc','rb','rh'],0);run(24.2,49.4,26.8,49.4);run(-24.2,49.4,-26.8,49.4);run(26.8,49.4,26.8,-49.4,[[35.4,1.9]]);run(26.8,-49.4,-26.8,-49.4);run(-26.8,-49.4,-26.8,49.4);a('ogg',26.8,14,'E');
  a('dgj',0,19,'S',{o:'장의사 당간지주'});a('cmd',0,-20,'S',{o:'총융청 대청'});a('arm',-12.4,-4,'S');a('arm',12.4,-4,'S');a('flg',-7,-7.4,'S');a('flg',7,-7.4,'S');a('dsc',-19.6,-6,'E',{o:'총융청 장교청'});a('nca',19.6,-6,'W',{o:'총융청 군관청'});
  row(-24,8,0,1,'E',['rb','ra','rb','rc']);row(24,37,0,-1,'W',['rb','rc']);row(-23,-46,1,0,'S',['lou','lob','lou']);row(23,-46,-1,0,'S',['lob','lou','lob']);a('smh',-18,-30,'S',{o:'총융청 서리청'});a('wel',18,-31,'S');a('wel',-10,31,'S');a('prv',24.4,-36,'W');
  row(24,17,0,1,'W',['sta'],1,0);a('stk',17.6,12.8,'W');a('pny',18.6,18.4,'E');a('pny',18.8,22,'E');a('crt',10,37.6,.4);
  // ---- the shooting pavilion, looking up the valley
  f='a';a('sjp',0,0,'S',{o:'사정'});for(const x of[-5,2.6]){const[u,v]=at('a',x,140);put('tgt',u,v,F.a.r+PI,{})}
  // ---- the paper works
  f='j';a('gto',0,27.4,'S',{f:['bdj'],o:'조지서'});row(2.1,27.4,1,0,'N',['ra','rb','rh'],0);row(-2.1,27.4,-1,0,'N',['rb','rc','rh'],0);run(21.6,29.4,27.8,29.4);run(-21.6,29.4,-27.8,29.4);run(27.8,29.4,27.8,-29.4,[[22,1.9]]);run(27.8,-29.4,-27.8,-29.4,[[20,1.9]]);run(-27.8,-29.4,-27.8,29.4);a('ogg',27.8,7.4,'E');a('ogg',7.8,-29.4,'S');
  a('dsc',-3.6,-23,'S',{o:'조지서 대청'});a('bsk',-24.2,-14.6,'E',{o:'조지서 삶는 곳'});a('bts',-24.4,-1.6,'E',{o:'조지서 두드리는 곳'});a('dch',-24.2,11.6,'E',{o:'조지서 도침간'});a('jtg',23.8,-13.6,'W',{o:'조지서 지통간'});a('jst',23.6,15,'W',{o:'조지서 다듬는 방'});
  a('jgw',-11.4,-6.4,'E');a('jgw',-13.4,11,'E');a('mok',-14.6,-16.4,0);for(const[x,z]of[[4.6,-10.4],[4.6,-4.2],[4.6,2],[4.6,8.2]])a('gjb',x,z,'S');a('wel',15.4,-24.4,'S');a('stk',18.4,24,'N');a('jig',12.4,20.6,.6);a('crt',-8.4,20.8,.3);
  // washing places, two flat slabs at the edge of the great stream
  f='u';for(const[x,z,r,y]of WASH)put('swb',x,z,r,{Y:y});put('gjb',-1846,-3727.6,.3,{});put('jgw',-1864,-3803,-.5,{})
  // ---- the granaries
  f='p';a('gto',0,28.4,'S',{f:['bdp'],o:'평창'});row(2.1,28.4,1,0,'N',['ra','rb','rh'],0);row(-2.1,28.4,-1,0,'N',['rb','rc','rh'],0);run(21.6,30.4,44.8,30.4);run(-21.6,30.4,-44.8,30.4);run(44.8,30.4,44.8,-30.4,[[30.4,1.9]]);run(44.8,-30.4,-44.8,-30.4);run(-44.8,-30.4,-44.8,30.4);a('ogg',44.8,0,'E');
  for(const[z,K]of[[-25,['lou','loc','lou','lob']],[-8,['loc','lou','lob','lou']]])[-41,-19,4.6,26.6].forEach((x,i)=>row(x,z,1,0,'S',[K[i],i%2?'loc':'lou']));row(-40,8,0,1,'E',['lou','loc']);row(40,22.4,0,-1,'W',['lob','lou']);a('smh',-20,11.6,'S',{o:'평창 관리청'});a('wel',22,12,'S');a('crt',4,6,.5);a('crt',-5,3.6,-.8);a('oxb',8,7.6,1.1);a('jig',-28,2.6,.4);a('jig',14,1.8,-.3);
  // ---- fall, Buddha, bridges
  f='w';a('dnp',0,0,'S',{o:'동령폭포'});f='o';a('okb',0,0,'S',{o:'옥천암 백불'});
  f='b';for(const b of BRI)put('skd',b.x,b.z,'cd'.includes(T4(b.r))?b.r+PI:b.r,{Y:b.y});
  return P}
