// The northern sites in early summer 1800: Daebodan, the altar for the Ming emperors behind the palace; Yuksanggung and Seonhuigung, shrines of two mothers of kings; the offices Naejasi and Naesusa; Sujingung with its fifteen tablets;
// Banchon, the village of the academy's servants; and the valley Samcheong-dong. Daebodan follows its book of rites, the measurements of the archaeologists and the painting of the eastern palaces.
// Of the shrines the halls are known, not the courts; of the offices, the village and the valley only the places and what was there. Their ground plans are guessed.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the south, where the fronts look. d Daebodan, with e its house of fasting, q the kitchens on the western slope, c the guards' room; y Yuksanggung, s Seonhuigung, j Naejasi, n Naesusa, g Sujingung, b Banchon, v Samcheong-dong
export const F={d:fr(500,-1648,0),e:fr(567,-1575,-.45),q:fr(448,-1637,0),c:fr(538,-1563.6,0),y:fr(-830,-1730,-.2),s:fr(-1235,-1498,-.2),j:fr(-1006,-655,-.16),n:fr(-985,-403,0),g:fr(-214,-432,0),b:fr(1222,-1392,0),v:fr(-160,-2075,0)};
export const at=(f,a,b)=>F[f].to(a,b);
const R4=(a,b,c=b)=>[[-a,-b],[a,-b],[a,c],[-a,c]];
export const PLOT={d:[[-31,-28],[37.6,-28],[51,2],[42,27],[34,51],[28.4,60],[28.4,86],[-37,86],[-37,50],[-31,50]],e:R4(13,13),q:R4(12,26),c:R4(6,4.4),y:R4(33,52),s:R4(26,30),j:R4(31,28),n:R4(31,20),g:R4(30,28),b:R4(31,23,36),v:[[-14,-30],[9,-30],[11,0],[14,30],[-11,30]]};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0,no='')=>{for(const f in F){if(no.includes(f)&&no)continue;const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
export const box=(x,z)=>x>-1290&&x<1290&&z>-2120&&z<-360&&(!!inPlot(x,z,12)||onLane(x,z,3));
const LANE=[[[[531,-1571],[545,-1572],[557,-1562]],3],[[[580,-1568],[600,-1559],[626,-1553]],2.6],[[[-840.3,-1679],[-838,-1666]],4.6],[[[-1241,-1468.6],[-1239.4,-1460]],4.2],[[[-1010.5,-627.4],[-1012,-616]],5],[[[-985,-383],[-987,-376],[-1025,-377]],3.8],[[[-214,-404],[-217,-395],[-240,-390]],4],[[[-217,-395],[-190,-394],[-166,-399]],3.4],[[[1194,-1391.6],[1222,-1390],[1250,-1389.4],[1267,-1393],[1284,-1398]],4],[[[-149,-2050],[-137,-2051],[-122,-2050],[-108,-2046]],2.4]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
// the stream of Daebodan, from the slope in the north under the walls to the beginning of the palace stream: east, south, width
const WS=[[33,-44,1.5],[33,-34,1.7],[33.4,-20,1.8],[39.4,0,2],[35,26,2.2],[27.6,43,2.3],[27,58,2.4],[19.6,68,2.5],[18,77,2.6],[17,90,2.8],[12,99,3.2],[1,110,3.8],[-6,116.4,4.6]];
let RUN=null;export const water=(x,z,e=0)=>{if(!RUN||x<470||x>560||z<-1700||z>-1520)return false;const[p,w]=RUN;for(let i=1;i<w.length;i++)if(seg([[p[i*2-2],p[i*2-1]],[p[i*2],p[i*2+1]]],x,z)<w[i]/2+e)return true;return false};
export const taken=(x,z)=>!!inPlot(x,z,.4)||water(x,z,.6);
export const lift=(x,z)=>inPlot(x,z,9)?terrainH(x,z):null;
// levels: at Daebodan the court of the altar, three drops of .75 m to the court of the gate, the outer court 1.35 m below; at Yuksanggung three terraces
export const LV={d:66.2,k:63.95,o:62.6,y:58.9,s:52.9};
const dy=b=>b<-15?LV.d-.1+clamp((-15-b)/12,0,1)*.9:b<14.5?LV.d-.1:b<24.5?LV.d-.85:b<33.5?LV.d-1.6:LV.k-.08;
export function bukbu(){const W=D.W,H0=D.houses.map(h=>inPlot(h[0]/10,h[1]/10,14)?terrainH(h[0]/10,h[1]/10):null);
  const R=W.roads,was=[];for(const r of[...R]){if(r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8,'v'));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,1))||water(x,z,.7);
  // level ground, the lower courts first
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('d',-4.5,69,61,34,(a,b)=>lerp(LV.o,60.3,clamp((b+69-57)/28,0,1)),6);p('d',-1,11.5,58,75,(a,b)=>dy(b+11.5),6);
  p('q',0,-13,20,18,65,5);p('q',0,13,20,20,63.5,5);p('e',0,0,24,24,(a,b)=>63.3-b*.03,6);p('c',0,0,10,7,61.9,4);
  p('y',0,36,62,30,LV.y-.05,8);p('y',0,-1.5,62,29,(a,b)=>b-1.5>14.5?LV.y-.05:LV.y+2.35,7);p('y',0,-37,62,30,(a,b)=>b-37>-23.5?LV.y+2.35:LV.y+4.75,8);
  p('s',0,0,50,58,LV.s,7);p('j',0,0,60,54,42.1,6);p('n',0,0,60,38,(a,b)=>42.45-a*.008,5);p('g',0,0,58,54,36.9,5);
  {const y=terrainH(...at('v',2.6,17));p('v',2.6,17,4,4,y,3)}
  // the stream
  {const q=[],pp=[],w=[],g=[],dd=[];for(let i=1;i<WS.length;i++){const a=WS[i-1],b=WS[i],k=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/4));for(let j=0;j<k;j++)q.push(a.map((v,c)=>lerp(v,b[c],j/k)))}q.push(WS.at(-1));
    for(let t=0;t<2;t++)for(let i=1;i<q.length-1;i++)for(const c of[0,1])q[i][c]=q[i][c]*.5+(q[i-1][c]+q[i+1][c])*.25;
    const gate=b=>Math.min(1,Math.min(Math.abs(b+27.4),Math.abs(b-51),Math.abs(b-77),Math.abs(b-85.4))/9);let y=1e9;q.forEach(([a,b,v],i)=>{const e=Math.min(1,i/4,(q.length-1-i)/4)*gate(b),u=at('d',a+e*(.5*Math.sin(i*.83)+.25*Math.sin(i*1.9+1)),b),t=terrainH(...u)-.05,d=lerp(.7,1.6,i/q.length);y=Math.min(y-.006,t-d);pp.push(...u);w.push(v+.2*Math.sin(i*1.3)*e);g.push(t);dd.push(Math.max(.4,t-y+.1))});
    W.streams.push({n:'대보단 어구',nat:1,cor:null,d:.7,dd,p:pp,w,g});RUN=[pp,w]}
  // the stream of Samcheong-dong runs between natural banks down to the last bend, only below that between walls
  {const s=W.streams.find(s=>s.n.includes('三淸洞川')),m=s.w.length;let k=0;while(k<m&&s.p[k*2+1]<-1990)k++;const w=s.w.slice(0,k+1).map((v,i)=>v-.5+.5*Math.sin(i*.7)*Math.min(1,(k-i)/6)*Math.min(1,i/6)),n={n:'삼청동천',nat:1,cor:null,d:s.d,dd:w.map((_,i)=>lerp(.8,s.d,clamp(1-(k-i)/12,0,1))),p:s.p.slice(0,k*2+2),w,g:s.g.slice(0,k+1)};s.p=s.p.slice(k*2);s.w=s.w.slice(k);s.g=s.g.slice(k);W.streams.push(n);
    const N=D.sN,hs=D.houses.filter(h=>Math.hypot(h[0]/10+165,h[1]/10+2075)<90);for(let z=-2140;z<-2010;z+=2)for(let x=-225;x<-149;x+=2){if(((x+175)/50)**2+((z+2075)/62)**2>1||hs.some(h=>Math.hypot(h[0]/10-x,h[1]/10-z)<10))continue;const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);D.built[i]=0;if(!inPlot(x,z,1))D.forest[i]=Math.max(D.forest[i],130)}}
  W.bridges.push({n:'',x:-142.6,z:-2050.6,r:0,W:1.7,L:8.4,y:terrainH(-142.6,-2050.6)+.02});
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;if(water(h[0]/10,h[1]/10,5)){h[0]=h[1]=9e5;return}h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  if(!W.places.some(p=>p.id==='samcheong'))W.places.push({id:'samcheong',ko:'삼청동',hj:'三淸洞',en:'Samcheong-dong, the valley of the Three Clarities',x:0,z:0,cat:'natural',c:'S',t:''});
  for(const[id,f,a,b,t]of[['daebodan','d',0,2,'Altar for three emperors of Ming, built in 1704, sixty years after that house fell, and enlarged in 1749. The Qing court was not meant to know of it. Descendants of Ming soldiers and Korean loyalists attend its rites. It was given up in 1908.'],['yuksang','y',0,-32,'Shrine of Royal Consort Choe, who had come into the palace as a servant and bore King Yeongjo. He built it in 1725 and visited it hundreds of times. The shrines of six other mothers of kings were moved here only from 1870 on.'],['seonhui','s',0,-8,'Shrine of Lady Yi, mother of Crown Prince Sado and grandmother of King Jeongjo, built in 1764. Its side walls are of brick up to the roof.'],
    ['naeja','j',0,0,'Supplies the palace with rice, flour, wine, soy sauce, oil, honey and fruit. Here too were kept the straw mats on which the royal children had been born.'],['naesu','n',0,0,'Manages the king’s own land, cloth, rice and slaves. Most of its officers are eunuchs.'],['sujin','g',0,0,'Shrine and purse office for royal children who died without heirs. In 1798 fifteen tablets stood here in five rooms.'],['banchon','b',10,2,'Village of the hereditary servants of the Seonggyungwan. They descend from slaves given to the school by An Hyang, speak with the accent of Gaeseong, run the beef shops of the capital, and lodge the students. The police may not enter.'],['samcheong','v',4,4,'Rocky valley under Bugaksan, one of the five the people of the capital loved best. The name is cut into a rock above the stream.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);p.t=t}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep,dig=D.dig;
  const FILL={d:[[[-30,52],[27,54],[27,85],[-35,85],[-35,54]],.62],e:[R4(11,11),.6],q:[[[-9,-22],[9,-22],[9,23],[-9,23]],.45],y:[R4(30,50),.7],s:[R4(23,27),.7],j:[R4(28,25),.7],n:[R4(28,17),.7],g:[R4(27,25),.7],b:[[[-27,-17],[26,-17],[28,14],[-27,13]],.62],v:[[[0,12],[7,12],[8,26],[1,25]],.4]};
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,6.4));c.globalCompositeOperation='source-over';c.fillStyle='rgba(8,6,130,.62)';for(const[u,v]of[[24,38],[20,32],[16,26]]){c.beginPath();c.ellipse((-172-W.x0)/2,(-2078-W.z0)/2,u,v,0,0,7);c.fill()}c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    c.strokeStyle='rgba(255,60,0,.6)';px(c,[[-30,4],[-36,5],[-42,2]].map(q=>at('d',...q)),2.6);px(c,[[-42,2],[-42,40]].map(q=>at('d',...q)),3.4);
    for(const f in FILL){c.fillStyle=`rgba(255,60,0,${FILL[f][1]})`;c.beginPath();FILL[f][0].forEach((q,i)=>{const[x,z]=at(f,...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    c.restore()};
  D.dig=c=>{dig?.(c);const[p,w]=RUN;c.save();c.strokeStyle='rgb(0,255,0)';c.globalCompositeOperation='lighter';c.lineCap='butt';for(let i=1;i<w.length;i++){const q=(j,t)=>[p[j*2]+(p[i*2]-p[i*2-2])*t,p[j*2+1]+(p[i*2+1]-p[i*2-1])*t];px(c,[q(i-1,-.12),q(i,.12)],w[i]/2+w[i-1]/2+2.1)}c.restore()};
  (D.digs||(D.digs=[])).push([500,-1600])}
// the simple buildings and walls of the earlier version
export const oldBn=o=>/^(대보단|육상궁|선희궁|내자시|내수사|수진궁|협문)/.test(o.name||'')&&!!inPlot(o.x,o.z,60);
export const oldNb=(x,z,k)=>x>-858&&x<-762&&z>-1742&&z<-1612||k!==2&&(!!inPlot(x,z,3,'dqecbv')||[[-1262,-1520,-1208,-1466],[-1018,-650,-958,-593],[-1028,-472,-966,-416]].some(q=>x>q[0]&&z>q[1]&&x<q[2]&&z<q[3]));
// models taken over from the older areas
const OF={};for(const[p,l]of[['L_','ig og ia dsc lou lob loc lof v10 v5 v2 gw hma pn3'],['I_','sta smh gto ogg wel ra rb rc rh rf prv w10 w5 w2 stk'],['Na_','jgh wtg heo'],['J_','hsa pwi'],['B_','fnc']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Nb_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='d';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,k='w',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if(k!=='t'&&(k==='v'?'ad':'cd').includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const w=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-w;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const two=/^(lou|lob|loc)$/,len=k=>k==='rh'?4.8:k==='dak'?9.6:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw,o);else if(e0===0&&right===false)a('gw',x,z,bw,o);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1===1)a(two.test(ks[ks.length-1])?'lof':'rf',x+ux*t,z+uz*t,fw,o);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw,o);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  const ring=(w,d,x0,x1,g=[[],[],[]],n=d)=>{run(x1,d,w,d);run(x0,d,-w,d);run(w,d,w,-n,'w',g[0]);run(w,-n,-w,-n,'w',g[1]);run(-w,-n,-w,d,'w',g[2])};
  // ---- Daebodan: the altar on its square, three terraces, the gate Yeolcheonmun; round it the wall, under which the stream runs in and out
  {const A={Y:LV.d},B={Y:LV.d+.5},C={Y:LV.k};a('dtf',0,0,'S',A);a('dbt',0,0,'S',A);a('dbw',0,0,'S',A);a('hsa',0,16.63,'S',B);a('hsa',0,-11.68,'N',B);a('hsa',15.53,0,'E',B);a('hsa',-15.53,0,'W',B);a('pwi',11,44,'S',C);
    a('dbo',22.6,-6,'W',{...A,o:'대보단 봉실'});a('dkg',-23.2,-6,'E',{...A,o:'경봉각'});a('dgt',0,51,'S',{Y:LV.o,o:'대보단 열천문'});
    run(-30,51.5,-5.2,51.5,'t',[],{Y:LV.k-.04});run(5.2,51.5,24.2,51.5,'t',[],{Y:LV.k-.04});run(-30,51,-5.8,51,'v',[],C);run(5.8,51,24.2,51,'v',[],C);run(29.8,51,33,51,'v');a('wtg',27,51,'S');
    run(33.6,-27,37,-27,'w',[],{y:-.1});a('wtg',33.2,-27,'S');run(30.3,-27,-30,-27);run(-30,-27,-30,51,'w',[[31,1.9]]);a('ogg',-30,4,'E',{Y:LV.d-.1});run(37,-27,50,2);run(50,2,41,27);run(41,27,33,51)}
  // the outer court: the house where the incense waits, the keepers, the well; gates to the south and the east
  run(33,51,27.4,60);run(27.4,60,27.4,85,'w',[[17,4.2]]);a('dcj',27.4,77,'E',{o:'대보단 조종문'});a('dbr',18,77,'S');run(-30,51,-36,51);run(-36,51,-36,85);run(-36,85,-20,85);run(12.8,85,27.4,85,'w',[[4.3,2.75]]);a('wtg',17.1,85,'S');
  {const Y=terrainH(...at('d',0,85));a('dgb',0,85,'S',{Y,o:'대보단 공북문'});row(-5,85,-1,0,'N',['lou','lou'],0,1,{Y});row(5,85,1,0,'N',['lou'],0,1,{Y})}
  a('djj',-28,58.6,'S',{o:'대보단 향실'});run(-20.4,52,-20.4,66.4,'v');run(-20.4,66.4,-36,66.4,'v',[[7.6,1.9]]);a('og',-28,66.4,'S');row(-34.4,74,1,0,'S',['ra','rh'],1,1,{Y:terrainH(...at('d',-28,74))});a('pln',-25,80.6,'S');a('dwl',8,70,'S');
  // the western slope: kitchen of the rites, the shed for the ox, the musicians
  f='q';row(-3.4,-21,0,1,'E',['ra','rb'],1,1,{Y:65});row(-3.4,1,0,1,'E',['sta'],1,1,{Y:63.5});row(-3.4,12.4,0,1,'E',['dak'],1,1,{Y:63.5});a('oxt',4.6,3.6,-2.2);a('wel',7,14,'S');
  // the house of fasting with gates to the south and the east, below it a pond; the guards whose forefathers came from Ming
  f='e';a('djj',0,-2.4,'S',{o:'대보단 재전'});run(12.2,12.2,-12.2,12.2,'v',[[12.2,1.9]]);run(12.2,-12.2,12.2,12.2,'v',[[12.2,1.9]]);run(12.2,-12.2,-12.2,-12.2,'v');run(-12.2,-12.2,-12.2,12.2,'v');a('og',0,12.2,'S');a('og',12.2,0,'E');a('pn3',31,10,'S');
  f='c';a('dhr',0,0,'S',{o:'한려청'});
  // ---- Yuksanggung on three terraces
  f='y';{const Y=LV.y,M={Y:Y+2.4},T={Y:Y+4.8},O={Y};a('gto',0,49.4,'S',{f:['by'],o:'육상궁 외삼문',Y});row(2.1,49.4,1,0,'N',['ra','sta','rh'],0,1,O);row(-2.1,49.4,-1,0,'N',['rb','rc','rh'],0,1,O);
    run(22,51.4,32.4,51.4,'w',[],O);run(-22,51.4,-32.4,51.4,'w',[],O);for(const s of[1,-1]){run(s*32.4,51.4,s*32.4,19,'w',[],O);run(s*32.4,19,s*32.4,-19,'w',[],M);run(s*32.4,-19,s*32.4,-51.4,'w',[],T)}run(32.4,-51.4,-32.4,-51.4,'w',[],T);
    a('smh',-20,31,'S',{...O,o:'육상궁 재실'});row(28.6,26,0,1,'W',['rb','rh'],1,1,O);a('wel',18,36,'S',O);
    run(-32.4,19,32.4,19,'t',[],{Y:Y+2.38});a('tst',0,19.1,'S',M);run(-32.4,10.6,-5.8,10.6,'v',[],M);run(5.8,10.6,32.4,10.6,'v',[],M);a('ig',0,10.6,'S',{y:-1.2,...M,o:'육상궁 중문'});a('ync',-21,0,'S',{...M,o:'냉천정'});a('yss',-20,-12,'S',M);a('smh',21,-3,'S',{...M,o:'육상궁 재실'});
    run(-32.4,-19,32.4,-19,'t',[],{Y:Y+4.78});a('tst',0,-18.9,'S',T);run(-23,-26,23,-26,'v',[[23,1.9]],T);run(23,-26,23,-51.4,'v',[],T);run(-23,-26,-23,-51.4,'v',[],T);a('og',0,-26,'S',{...T,o:'육상궁 신문'});a('jgh',0,-40.6,'S',{...T,o:'육상궁'});a('ia',-16.4,-38,'E',{...T,o:'육상궁 이안청'});a('ia',16.4,-38,'W',{...T,o:'육상궁 이안청'})}
  // ---- Seonhuigung
  f='s';a('gto',0,27.4,'S',{f:['bs'],o:'선희궁 외삼문'});row(2.1,27.4,1,0,'N',['ra','rh'],0);row(-2.1,27.4,-1,0,'N',['rb','rh'],0);ring(25.4,29.4,-14.8,14.8);a('smh',-15.6,16,'S',{o:'선희궁 재실'});a('wel',16,17,'S');
  run(-25.4,7,-5.8,7,'v');run(5.8,7,25.4,7,'v');a('ig',0,7,'S',{y:-1.2,o:'선희궁 중문'});a('shs',0,-15.6,'S',{o:'선희궁'});a('ia',-18,-11,'E');a('ia',18,-11,'W');
  // ---- Naejasi: the drink rooms and jars on the west side, stores on the east, the house of the birth mats in a court of its own
  f='j';a('gto',0,24.4,'S',{f:['bj'],o:'내자시'});row(2.1,24.4,1,0,'N',['ra','sta','rb'],0);row(-2.1,24.4,-1,0,'N',['rc','rb','rh'],0);ring(30.4,27.4,-22,24.4);a('dsc',1,1,'S',{o:'내자시 대청'});
  row(-26.8,14,0,-1,'E',['njj','njj','rb']);a('jrs',-18.6,4,'E');a('jrs',-16.6,4,'E');a('jrs',-18.6,-4,'E');a('wel',-15,13,'S');row(26.8,-9,0,1,'W',['loc','lob','lou']);a('smh',14.6,12.6,'S',{o:'내자시 서리방'});
  run(30.4,-11.6,-30.4,-11.6,'v',[[16.4,1.9]]);a('og',14,-11.6,'S');run(3,-11.6,3,-27.4,'v');a('njg',15,-20.4,'S',{o:'내자시 권초각'});row(-26,-23.6,1,0,'S',['lob','lou','loc'],1,1);
  // ---- Naesusa
  f='n';a('gto',0,16.4,'S',{f:['bn'],o:'내수사'});row(2.1,16.4,1,0,'N',['ra','rb','rh'],0);row(-2.1,16.4,-1,0,'N',['sta','rc','rh'],0);ring(30.4,19.4,-22,22);a('dsc',2,-3,'S',{o:'내수사 대청'});a('smh',-14.6,-.6,'S',{o:'내수사 서제방'});row(-26.8,8,0,-1,'E',['lou','lob']);row(26.8,-6.4,0,1,'W',['lob','loc']);row(-18,-15.6,1,0,'S',['loc','lou','lob','lou','rb']);a('wel',14,5,'S');
  // ---- Sujingung
  f='g';a('gto',0,24.4,'S',{f:['bg'],o:'수진궁'});row(2.1,24.4,1,0,'N',['ra','sta','rh'],0);row(-2.1,24.4,-1,0,'N',['rb','rc','rh'],0);ring(29.4,27.4,-22,22);a('dsc',-12,8,'S',{o:'수진궁 대청'});a('smh',13,9.4,'S',{o:'수진궁 책방'});row(-25.8,14,0,-1,'E',['rb','rh']);row(25.8,2.6,0,1,'W',['ra','rh']);a('wel',2,14,'S');
  run(-29.4,-2.4,4.2,-2.4,'v',[[14.4,1.9]]);run(15.8,-2.4,29.4,-2.4,'v');a('ig',10,-2.4,'S',{y:-1.2,o:'수진궁 신문'});a('og',-15,-2.4,'S');run(-3.4,-2.4,-3.4,-27.4,'v');a('sjm',12,-18.6,'S',{o:'수진궁 사당'});row(-25.4,-23.4,1,0,'S',['lob','lou']);row(-25.8,-7,0,-1,'E',['loc']);
  // ---- Banchon: the beef shop at the lane, behind it the houses where students lodge, the school, the altar of An Hyang
  f='b';const fence=(...L)=>{for(let i=1;i<L.length;i++){const[x,z]=L[i-1],[u,v]=L[i],l=Math.hypot(u-x,v-z),n=Math.max(1,Math.round(l/4.9));for(let k=0;k<n;k++){let r=Math.atan2(-(v-z),u-x);if('cd'.includes(T4(r)))r+=PI;a('fnc',x+(u-x)*(k+.5)/n,z+(v-z)*(k+.5)/n,r)}}};
  a('bch',24,-7,'E',{o:'반촌 현방'});a('bcl',10,-9,'S',{o:'반촌 하숙집'});a('bcs',-10,-10,'S',{o:'반촌 서당'});a('ahd',-1,-19,'S',{o:'안향 제단'});a('hma',28,6.4,'E',{o:'하마비'});a('heo',-22,-12,'S');a('heo',-20,11,'S');a('heo',-6,12,'S');a('heo',10,11.6,'S');a('bcl',22.4,12.4,'S');a('heo',-22,25,'S');a('bcl',-7.4,25.4,'S');a('heo',7.6,25,'S');a('heo',21,25.4,'S');for(const[u,v]of[[-27.8,-9.6],[-12.2,12.6],[3.8,11.4],[-28.2,26],[-14.6,26.4],[14.2,26.2],[1.4,26],[29.2,-15]])a('jrs',u,v,'E');a('prv',-27,20,'S');a('prv',15.4,20.4,'S');a('oxt',18.6,-3.4,2.6);a('prv',-15.4,-16.6,'S');
  fence([-17,-15],[-17,-4.6]);fence([-4,-15],[-4,-5]);fence([3.6,-14],[3.6,-4.4]);fence([17,-15],[3.6,-15]);fence([-28,17],[30,17]);fence([-1,30],[-1,20]);fence([-16.4,30],[-16.4,20]);fence([16,30],[16,22]);fence([-30,30],[-30,17]);fence([-13,17],[-13,7]);fence([2,17],[2,7]);fence([-29,-17],[-29,-5]);
  // ---- Samcheong-dong
  f='v';a('scr',2.4,-3,'E',{o:'삼청동문 바위'});a('scb',5,-18,'E');a('scb',7.4,28,'S');for(const[u,v,d,h]of[[11.6,-9.5,'S',-.9],[18.6,-15,'E',-1.1],[12.6,6,'E',-1.1],[19.6,10,'S',-1],[9.4,-30,'S',-.9],[13.6,36,'E',-.9],[8,-46,'E',-.8],[17.4,-34,'S',-1]])a('scb',u,v,d,{y:h});a('sct',2.6,17,'E',{o:'삼청동 모정'});
  return P}
