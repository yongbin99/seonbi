// The east road about 1800: Yeongdogyo over the city's stream, the vegetable plots of Wangsimni, the stone bridge at Salgoji with its tavern, the altars of the horse spirits, the royal horse pasture with its wall and the pavilion Hwayangjeong, and the landing of Ttukseom, where timber and firewood came down the Han.
// Recorded: the bridge of 1483 (76 m by 6 m, 21 rows of four pillars, no railing) and its place; Yeongdogyo, a stone bridge since King Seongjong; radish and water dropwort from Wangsimni; the pasture with stone walls, gates, villages and willows on the map made between 1789 and 1802; the altars, 21 feet square, inside the pasture; the pavilion of 1432, square and very large; timber of Gangwon, rafts and a tax office at Ttukseom. The course of the lower stream is that of today, which was straightened above the bridge.
// Guessed: the bends of both streams above the bridge, the line of the roads, wall and gate, where each altar stood, the tavern, the villages, the whole landing of Ttukseom.
import {D,pad,terrainH,bankAt,clamp,lerp,sst} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,WL=1.9;
// frames. b the bridge at Salgoji and y Yeongdogyo, second axis across the water to the south; f vegetable plots; m altars; n tavern; g gate of the pasture, second axis out toward the bridge; h pavilion; u shore of Ttukseom, second axis out over the river
export const F={b:fr(5594,1856,0),y:fr(3351.8,-58.3,0),f:fr(3606,112,0),m:fr(5430,1600,0),n:fr(5524,1766,0),g:fr(5605,1964,PI-.2),h:fr(7808,2630,0),u:fr(6550,4072,-.5)};
export const at=(f,a,b)=>F[f]?F[f].to(a,b):[a,b]; // other letters: plain map places
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const BAY=76/22,HL={b:38,y:4.5*BAY};
export const deckY=(f,b)=>f==='b'?4.28+.22*(1-Math.min(1,Math.abs(b)/38)**2):23.66;
export const PLOT={b:R4(-3.1,-43,3.1,43),y:R4(-3.1,-20,3.1,20),f:R4(-33,-22,33,20),m:R4(-39,-8,39,9),n:R4(-17,-8,19,8),g:R4(-5,-8,7,8),h:R4(-17.5,-17.5,17.5,17.5),u:R4(-84,-34,104,-1),t:R4(-8,-64,16,-42)};
const FR={t:'u'},fo=f=>FR[f]||f;
export const PW={};const BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(fo(f),...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
// ---- roads
export const RYN=[[3200,-441],[3262,-330],[3318,-206],[3350,-116],[3351.8,-78]],RYS=[[3351.8,-38],[3356,24],[3384,84],[3446,138],[3524,160],[3600,166],[3700,214],[3820,296],[3980,360],[4130,470],[4250,640],[4340,840],[4410,1046]];
export const HILL=[[5205,1443,0],[5208,1560,0],[5224,1660,24.3],[5290,1744,16.4],[5380,1780,9.4],[5480,1786,6.3],[5560,1788,5.0],[5588,1797,4.5],[5594,1812,4.22]];// down to the bridge; third: height of the graded road, 0: as the ground lies
export const PAST=[[5594,1900,4.22],[5594,1916,4.5],[5598,1940,5.1],[5605,1964,6.2],[5640,2040,0],[5720,2140,0],[5836,2252,0],[5960,2340,0]];
export const TTUK=[[6250,3440],[6330,3600],[6420,3740],[6500,3880],[6545,3955],at('u',-26,-74),at('u',-20,-48),at('u',-14,-28)],HWA=[[7340,2540],[7500,2590],[7640,2650],[7760,2662],[7808,2652]];
const xz=L=>L.map(q=>[q[0],q[1]]),A=(f,...L)=>L.map(q=>at(f,...q));
export const LANE=[[RYN,4.6],[RYS,4.6],[xz(HILL),5],[xz(PAST),4.6],[TTUK,4],[HWA,3],[A('u',[-110,-30],[-60,-27],[-10,-27],[40,-28],[100,-31],[140,-36]),4],[[[5480,1786],[5470,1752],[5440,1700],[5430,1640],[5430,1614]],2],[[[5224,1660],[5300,1640],[5390,1612]],2],[[[5605,1964],[5540,1990],[5440,2010],[5330,2040]],2],[[[3524,160],[3560,180],[3640,180]],2.2],[[[7760,2662],[7740,2720],[7690,2780]],2.4]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const BOX=[[3120,-480,4460,1100],[5080,1380,6500,2420],[6080,3380,7130,4430],[7300,2120,8330,3150]],NEAR=(x,z)=>BOX.some(q=>x>q[0]&&x<q[2]&&z>q[1]&&z<q[3]);
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const deck=(x,z)=>{for(const f of'by'){const[a,b]=F[f].of(x,z);if(Math.abs(a)<3&&Math.abs(b)<HL[f]+4.1)return deckY(f,b)}return null};
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.4)||onLane(x,z,.4));
export const lift=(x,z)=>NEAR(x,z)?deck(x,z)??(inPlot(x,z,9)||onLane(x,z,2)?terrainH(x,z):null):null;
export const LV={m:32.2,n:7.0,h:21.5,t:0};
// the wall of the pasture, on both sides of its gate
export const WALL=[[[5599.6,1965.1],[5548,1968],[5480,1972],[5400,1980],[5320,1998],[5240,2030],[5160,2076],[5100,2120]],[[5610.4,1962.9],[5680,1960],[5760,1964],[5850,1980],[5940,2016],[6040,2076],[6140,2116],[6230,2122]]];
export const HORSE=[];
// thatched houses: plain map places x from, z from, x to, z to, number (guessed; the map of the pasture shows three villages inside it)
const VILL=[[5400,1740,5500,1772,4],[5560,1752,5650,1778,3],[6440,3830,6690,3985,34],[6690,3900,6800,4060,10],[7590,2670,7720,2790,9],[3440,175,3560,290,8],[3640,190,3760,300,7]];
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export function salgoji(){const W=D.W,HS=D.houses.filter(h=>h[0]<8e5&&NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  LANE.forEach(([L,w],i)=>W.roads.push({n:['영도교길','왕십리길','살곶이길','목장길','뚝섬길'][i]||'',w,c:3,p:xz(L).flat()}));
  // ---- the surveyed line of the lower stream gives way to the river in the finer ground
  const J=W.streams.find(s=>/^중랑천/.test(s.n||''));if(J){const P=J.p.slice(),cl=x=>{x.save();x.globalCompositeOperation='multiply';x.strokeStyle='rgb(255,0,255)';x.lineWidth=52;x.lineCap='round';x.beginPath();for(let i=0;i<P.length;i+=2)x[i?'lineTo':'moveTo']((P[i]-W.x0)/2,(P[i+1]-W.z0)/2);x.stroke();x.restore()},dig=D.dig;D.dig=x=>{dig?.(x);cl(x)};
    const n=D.sN;for(let i=0;i<P.length;i+=2)for(let j=-26;j<27;j++)for(let k=-26;k<27;k++){const u=((P[i]-W.x0)/2|0)+k,v=((P[i+1]-W.z0)/2|0)+j;if(u>=0&&v>=0&&u<n&&v<n){D.chan[v*n+u]=0;D.forest[v*n+u]=0}}Object.assign(J,{p:[-15000,-15000,-14999,-15000],w:[.1,.1],g:[-40,-40],d:1})}
  W.bridges=W.bridges.filter(b=>b.n!=='yeongdo');
  // ---- ground: graded roads, level places
  const grade=(L,w,m)=>{let Y=L.map(q=>q[2]||terrainH(q[0],q[1]));for(let i=1;i<L.length;i++){const[x0,z0,a]=L[i-1],[x1,z1,b]=L[i];if(!a&&!b)continue;const l=Math.hypot(x1-x0,z1-z0),n=Math.ceil(l/5),r=Math.atan2(x1-x0,z1-z0);for(let k=0;k<=n;k++){const t=k/n,x=lerp(x0,x1,t),z=lerp(z0,z1,t);pad(x,z,w,3,r,lerp(Y[i-1],Y[i],t),m)}}};
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('n',1,0,34,13,LV.n,7);grade(HILL,5,9);grade(PAST,5,8);p('m',0,0,76,15,LV.m,9);p('h',0,0,31,31,LV.h,14);for(const q of[1,-1])p('b',0,q*41,8,5,4.20,7),p('y',0,q*(HL.y+5),6,4,23.58,5);LV.t=terrainH(...at('u',4,-53));p('u',4,-53,24,22,LV.t,7);
  let lost=0;const ok=(x,z,r)=>!inPlot(x,z,r*.5+.6)&&!onLane(x,z,r*.64);for(const h of HS)if(!ok(h[0]/10,h[1]/10,HR[h[3]])){h[0]=h[1]=9e5;lost++}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-y)*100);
  // ---- villages
  let sd=1789;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},has=HS.filter(h=>h[0]<8e5).map(h=>[h[0]/10,h[1]/10,HR[h[3]]]);let n=0;
  for(const[x0,z0,x1,z1,m]of VILL){let c=0;for(let t=0;t<m*60&&c<m;t++){const x=x0+rnd()*(x1-x0),z=z0+rnd()*(z1-z0),u=rnd(),ty=u<.5?0:u<.82?1:u<.95?11:2,r=HR[ty],yaw=(rnd()-.5)*.9-(z>3000?.3:0),v=Math.sin(yaw),q=Math.cos(yaw),h=terrainH(x,z);if(h<4.6||!ok(x,z,r+1)||has.some(o=>Math.hypot(o[0]-x,o[1]-z)<(o[2]+r)*.66+1.5))continue;const e=[[5,0],[-5,0],[0,5],[0,-5]].map(([i,j])=>terrainH(x+i*q+j*v,z-i*v+j*q));if(Math.max(...e)-Math.min(...e)>2)continue;pad(x,z,r*1.5,r*1.5,yaw,h,4.5);
      has.push([x,z,r]);D.houses.push([Math.round(x*10),Math.round(z*10),Math.round(yaw*1000),ty,Math.round(h*100)]);c++;n++}}
  D.sal=[lost,n];
  // ---- horses at grass: small bands on both sides of the track, some at the water
  HORSE.length=0;for(const[x,z,m,R]of[[5662,2002,6,17],[5540,2030,7,20],[5730,2068,7,22],[5480,2090,6,20],[5640,2130,8,24],[5820,2120,7,24],[5900,2230,6,24],[5390,2062,5,18],[5770,1915,4,12],[7880,2700,6,22],[7740,2560,6,20],[7900,2560,5,20]])for(let i=0,t=0;i<m&&t<200;t++){const a=rnd()*6.28,d=Math.sqrt(rnd())*R,u=x+d*Math.cos(a),v=z+d*Math.sin(a);if(onLane(u,v,1.6)||inPlot(u,v,2)||terrainH(u,v)<2.3||WALL.some(w=>seg(w,u,v)<2.2)||HORSE.some(h=>Math.hypot(h[0]-u,h[1]-v)<3.4))continue;HORSE.push([u,v,rnd()*6.28,rnd()]);i++}
  // ---- simple shapes for views from afar
  const[hx,hz]=at('h',0,0);W.buildings.push({n:'화양정',s:'華陽亭',x:hx,z:hz,w:23.8,d:23.8,r:0,nb:7,nd:7,h:4.1,b:1.05,roof:'hip2',st:'pal',l:'hall',y:LV.h});
  const PL=(id,f,a,b,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at(f,a,b);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('yeongdo','y',0,0,{t:'Stone bridge on the road to the east since the time of King Seongjong, who had monks build it. People called it the bridge of eternal parting: here, they said, Queen Jeongsun saw the exiled boy king Danjong for the last time in 1457. In the 1860s its stones went into the rebuilt Gyeongbokgung. Its size here follows the width of the stream.'});
  PL('wangsim','f',0,0,{ko:'왕십리 채소밭',hj:'往十里',en:'Vegetable plots of Wangsimni',cat:'district',c:'D',t:'The fields that fed the city: radish and water dropwort from Wangsimni were known by name, as was the cabbage grown near Hullyeonwon. Many soldiers of the capital lived out here.'});
  PL('salgoji','b',0,0,{ko:'살곶이다리 (제반교)',hj:'箭串橋 濟盤橋',en:'Salgoji bridge',cat:'bridge',c:'S',t:'The longest stone bridge of its time in Korea: 76 metres on 21 rows of four pillars. Begun in 1420, given up, and finished in 1483. It has no railing. It still stands beside Hanyang University, with concrete in some places. Pillars, beams and slabs follow the original; their exact sizes are estimated.'});
  PL('majodan','m',0,0,{ko:'마조단과 말 제단',hj:'馬祖壇 先牧壇 馬社壇 馬步壇',en:'Altars of the horse spirits',cat:'shrine',c:'I',t:'Here the state made offerings to the ancestor of horses, the first herdsman, the first rider, and the spirit that harms horses. Altars of this rank measured 21 feet square and 2.5 feet high, with steps on all four sides. Where each of the four stood in the pasture is not known; in the 20th century a stone of the first was found on the hill of Hanyang University.'});
  PL('jeongot','g',0,0,{ko:'살곶이 목장',hj:'箭串牧場',en:'Royal horse pasture at Salgoji',cat:'district',c:'D',t:'The court kept its horses on this plain from the first years of the dynasty. A map drawn for the Royal Stables between 1789 and 1802 shows stone walls, gates, three villages, ponds and rows of willows; the whole was some 20 kilometres around. Line of the wall and form of the gate are guesses.'});
  PL('hwayang','h',0,0,{ko:'화양정',hj:'華陽亭',en:'Hwayangjeong',cat:'civic',c:'D',t:'King Sejong built this pavilion in 1432 to look over his horses. It was square, of more than a hundred kan, with a hip-and-gable roof and columns thicker than a man can put his arms around. Lightning destroyed it in 1911. Height, number of columns and details are our guess.'});
  PL('ttukseom','u',20,-16,{ko:'뚝섬나루',hj:'纛島',en:'Ttukseom landing',cat:'market',c:'I',t:'Timber and firewood from Gangwon came down the Han in rafts and boats and were landed here; a tax office took one log in ten. Yards, office and village are a free reconstruction.'});
  // ---- colour of the ground
  const lay=(c,P)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill()},line=(c,P,w)=>{c.lineWidth=w;c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](q[0],q[1]));c.stroke()},YD=[['n',R4(-15,-6,17,7),.7],['u',R4(-80,-33,100,-6),.45],['u',R4(-7,-63,15,-43),.7],['b',R4(-4,-60,4,-38),.7],['b',R4(-4,38,4,60),.7],['h',R4(-16.5,-16.5,16.5,18),.35],['m',R4(-36,-6,36,8),.3],['f',R4(-31,-20,31,18),.6],['g',R4(-5,-7,5,7),.6]].map(([f,L,v])=>[L.map(q=>at(f,...q)),v]);
  const paint=c=>{c.save();c.lineJoin=c.lineCap='round';for(const[L,v]of YD){c.fillStyle=`rgba(255,60,0,${v})`;lay(c,L)}c.strokeStyle='rgba(255,60,0,.85)';for(const[L,w]of LANE)line(c,L,w);c.fillStyle='rgba(60,255,0,.5)';for(let i=D.houses.length-n;i<D.houses.length;i++){const h=D.houses[i],u=h[5]===undefined?.1:1;c.beginPath();c.arc(h[0]*u,h[1]*u,HR[h[3]]*.72,0,7);c.fill()}c.restore()},sweep=D.sweep,shore=D.shore;
  const N=D.sN;for(const q of BOX)for(let z=q[1];z<q[3];z+=2)for(let x=q[0];x<q[2];x+=2){if(x>W.x0+8190||z>W.z0+8190)break;const f=inPlot(x,z,1.5);if(f||onLane(x,z,1.2)){const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);if(i>=0&&i<D.forest.length)D.forest[i]=0}}
  D.sweep=c=>{sweep?.(c);c.save();c.scale(.5,.5);c.translate(-W.x0,-W.z0);paint(c);c.restore()};D.shore=(c,k)=>{shore?.(c,k);if('ghiju'.includes(k)||k==='v')paint(c)};
  const open=D.open;D.open=(x,z)=>open?.(x,z)||!!bankAt(x,z)&&terrainH(x,z)<1.78||NEAR(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,.6))}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','smh ogg wel prv'],['N_','mwl mws jig stk psn pny gsp hst oxa oxb crt ldd sgt'],['Ga_','raf tim fwd rwo rup fer fsh sma net gpk'],['Nb_','jrs'],['Jh_','rka rkb']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Sg_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='b';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const LIE=new Set('ldd fwd net gsp stk jig crt tim vga vgb vgc'.split(' ')),lie=(k,x,z,r)=>{if(!LIE.has(k)&&!/^hg/.test(k))return;const c=Math.cos(r),s=Math.sin(r),h=terrainH,X=(h(x+c*1.4,z-s*1.4)-h(x-c*1.4,z+s*1.4))/2.8,Z=(h(x+s*1.4,z+c*1.4)-h(x-s*1.4,z-c*1.4))/2.8;return[-Math.atan(Z),Math.atan(X)]};
  const put=(k,u,v,r,o={})=>P.push({tl:o.tl||(o.Y===undefined?lie(k,u,v,r):undefined),k,x:u,z:v,r,t:/^(hg|vg|hut)/.test(k)?'a':T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(fo(f),x,z);put(k,u,v,F[fo(f)].r+(Q[d]??d),o)},w=(k,x,z,d='S',y=0)=>a(k,x,z,d,{Y:WL-.02+y});
  // ---- the two bridges: units of four and of three bays, each laid along the slight rise
  for(const[g,L,nm]of[['b','abababa','살곶이다리'],['y','bbb','영도교']]){f=g;const U=[...(g==='b'?'abababa'.slice(0,5)+'a':L)];let b=-HL[g];for(const k of U){const l=(k==='a'?4:3)*BAY,c=b+l/2,y0=deckY(g,b),y1=deckY(g,b+l);a('sg'+k,0,c,'S',{Y:(y0+y1)/2-.02,tl:[-Math.atan((y1-y0)/l),0],o:nm});b+=l}for(const q of[1,-1])a('sge',0,q*HL[g],q>0?'S':'N',{Y:deckY(g,HL[g])-.02,o:nm})}
  // ---- vegetable plots: radish, cabbage, water dropwort in the wettest ground
  f='f';for(let j=0;j<3;j++)for(let i=0;i<7;i++)a(['vga','vgc','vgb','vga','vgc'][(i*2+j*3)%5],-25.5+i*8.2,-14.4+j*12,(i+j)%2?'S':'N',{y:-.07});a('hut',29,-14,-.6);a('jig',-31,5,.6);a('gsp',-31,-3,'S');a('crt',12,19.4,1.4);a('oxa',15.6,19.8,1.5);
  // ---- altars in a row, looking south
  f='m';['마조단','선목단','마사단','마보단'].forEach((n,i)=>a('alt',-30+i*20,0,'S',{Y:LV.m,o:n}));
  // ---- tavern before the bridge
  f='n';const I={Y:LV.n};a('hst',-5,-1,'S',{...I,o:'살곶이 주막'});a('psn',3.4,3.6,'S',I);a('psn',7.4,2.4,.3,I);a('stk',-13.4,3,'S',I);a('jrs',10.4,-4.6,'S',I);a('jig',6,4.8,.5,I);a('pny',13.4,2,2.6,I);a('pny',15.2,.6,2.3,I);a('prv',16.4,-5.6,'S',I);
  // ---- the pasture: gate, wall of field stones, a lookout, bands of horses
  f='g';a('pgt',0,0,'S',{o:'살곶이 목장 문'});for(const L of WALL){let i=0,s=0,x=L[0][0],z=L[0][1];const at_=d=>{let q=d;for(let j=1;j<L.length;j++){const l=Math.hypot(L[j][0]-L[j-1][0],L[j][1]-L[j-1][1]);if(q<=l)return[lerp(L[j-1][0],L[j][0],q/l),lerp(L[j-1][1],L[j][1],q/l)];q-=l}return null};for(let d=0;;){const k=d<30?5:10,q=at_(d),e=at_(d+k);if(!q||!e)break;const r=Math.atan2(-(e[1]-q[1]),e[0]-q[0]),y0=terrainH(...q),y1=terrainH(...e),c=Math.cos(r)<0?PI:0;put(k===5?'pwb':'pwa',(q[0]+e[0])/2,(q[1]+e[1])/2,r+c,{Y:(y0+y1)/2-.06,tl:[0,Math.atan((y1-y0)/k)*(c?-1:1)],o:'목장 담'});d+=k-.06}}
  put('hut',5672,2026,-2.6);HORSE.forEach(([x,z,r,q])=>put('hg'+(q<.24?'a':q<.46?'b':q<.56?'c':q<.72?'d':q<.86?'e':'f'),x,z,r));
  // ---- the pavilion
  f='h';a('hwa',0,0,'S',{Y:LV.h,o:'화양정'});
  // ---- Ttukseom: rafts at the edge of the water, boats with firewood, timber stacked on the sand
  f='u';for(const[x,z,d]of[[-52,13,'E'],[-26,14.6,1.5],[2,12.6,'E'],[-38,21,1.62],[30,14,1.5],[58,12.4,'E'],[46,20,1.6],[-14,19.4,1.5],[-62,18.6,1.6],[12,20,1.55],[-88,14.6,1.5]])w('raf',x,z,d);w('rwo',78,15,'S');w('rwo',88,15.6,3.05);w('rup',-76,14.6,.06);w('sma',98,13,'N');w('fer',-96,13,'N');w('fer',-104,13.6,3.0);w('fsh',-116,13,3.2);w('fsh',-122,12.4,2.9);
  for(const[k,x,z,d]of[['tim',-66,-13,'S'],['tim',-46,-15,'S'],['tim',-24,-12,'S'],['tim',-2,-16,'S'],['tim',20,-13,'S'],['tim',42,-16,'S'],['tim',-88,-13,'S'],['tim',-56,-22,'S'],['tim',-13,-21.6,'S'],['tim',31,-22.4,'S'],['tim',-34,-9.6,'S'],['fwd',-100,-14,'S'],['gsp',-71,-8,'S'],['gsp',5,-9.6,'S'],['jig',-52,-9,'S'],['jig',-27,-16,.4],['jig',24,-8,.6],['fwd',62,-14,'S'],['fwd',74,-16,'S'],['fwd',88,-14.4,'N'],['crt',-35,-21,1.5],['oxa',-31.4,-21.2,1.55],['crt',50,-22,1.5],['oxb',53.4,-22.2,1.55],['oxa',10,-22,1.3],['jig',69,-9,.5],['jig',80,-9,1.2],['jig',-12,-9,.2],['ldd',34,-8,'S'],['gsp',96,-10,'S'],['psn',-78,-24,'N'],['psn',26,-33,'N'],['stk',-82,-15,'S'],['net',-112,-4,'S'],['ldd',-90,-10,.4]])a(k,x,z,d);
  f='t';const X={Y:LV.t};const run=(x0,z0,x1,z1)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.round(L/5);for(let i=0;i<n;i++){const t=(i+.5)/n;let r=Math.atan2(-(z1-z0),x1-x0);if('cd'.includes(T4(F.u.r+r)))r+=PI;a('mwl',lerp(x0,x1,t),lerp(z0,z1,t),r,X)}};run(-7,-43,2,-43);run(6,-43,15,-43);run(-7,-63,15,-63);run(-7,-63,-7,-43);run(15,-63,15,-43);a('ogg',4,-43,'S',{...X,o:'뚝섬 수세소'});a('smh',4,-56,'S',{...X,o:'뚝섬 수세소'});a('wel',11,-48,'S',X);a('jrs',-3,-61,'S',X);a('gsp',-3.6,-46,'S',X);
  return P}
