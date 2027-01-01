// Noryang on the south bank of the Han River, and the sands across from it, about 1800: King Jeongjo's bridge of boats with its landings; the temporary palace with the pavilion Yongyangbongjeojeong; the stores of the bridge office; the graves of the six loyal ministers with the academy Minjeolseowon; the academy Sachungseowon; the ferry village.
// Recorded: the places of the pavilion and of the graves (both are still there); the river measured as 190 fathoms, 36 large boats side by side, a road 24 feet wide, three red gates, twelve guard boats (rules of the bridge office, 1793); what stood in the temporary palace and that the ground rises from its gate to the hall; four graves with small stones, a fifth behind them, the academy beside them, the stone of 1782. Seen on the painting of 1795: boats, flags, rails, empty boats and tents on the north sand, the yards below the hall, willows and thatched houses on the bank.
// The bridge stood only for royal journeys, at the start of the year as a rule. It is shown standing, as on the days before a crossing, although by early summer it had been taken down.
// Guessed: the line of the bridge, the old shore and the sands, every distance inside the yards, the plans of the two academies and the place of Sachungseowon (it lay on what is now railway land), the village, the roads.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,WL=1.9;
// frames. b the bridge: zero at the south shore, second axis north along it; p the palace, second axis toward the river; t the graves; s Sachungseowon
export const F={b:fr(-2385,6170,2.757),p:fr(-2446,6316,2.86),t:fr(-3002,6271,2.9),s:fr(-3400,6150,2.9)};
export const at=(f,a,b)=>F[f]?F[f].to(a,b):[a,b]; // other letters: plain map places
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const BR={n:36,l:9.36,b0:5,e:4.15,s:.0085};BR.L=BR.n*BR.l;BR.m=BR.b0+BR.L/2;BR.y=BR.e+BR.s*BR.L/2; // the bridge: boats, share of each, first share, heights of the landings, slope
const N0=BR.b0+BR.L; // where the last share ends
export const deckY=b=>BR.y-BR.s*Math.abs(b-BR.m);
export const PLOT={b:R4(-5,-10,5,N0+14),p:[[-35,68.5],[23,68.5],[23,-11],[-35,-11]],q:R4(33,92,96,108),t:R4(-16,-15,16,12),m:R4(-76,-27,-30,41),s:R4(-24,-27,24,41),i:R4(-52,126,-28,141)};
const FR={q:'p',m:'t',i:'p'},fo=f=>FR[f]||f;
export const PW={};const BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(fo(f),...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
// ---- roads: along the south shore, up to the gate, over the hill toward Siheung and Suwon; on the north side the king's road from the Cheongpa relay station
const A=(f,...L)=>L.map(q=>at(f,...q));
export const SHORE=A('p',[-250,136],[-190,122],[-130,117],[-80,119],[-40,122],[-12,124],[20,119],[50,116],[95,115],[130,114],[160,105]);
export const SOUTH=[...A('p',[160,105]),[-2640,6262],[-2712,6305],[-2780,6372],[-2880,6424],[-3010,6430],[-3150,6412],[-3300,6400],[-3460,6450],[-3610,6560],[-3770,6700],[-3845,6950],[-3885,7237]];
export const NORTH=[...A('b',[0,N0+13],[0,N0+36],[3,N0+80]),[-2150,5640],[-2036,5440],[-1870,5230],[-1640,4990],[-1420,4640],[-1240,4300],[-1147,3996]];
export const LANE=[[SHORE,4.6],[SOUTH,4.4],[NORTH,6],[A('p',[0,66],[0,76],[6,84],[17,92],[20,102],[10,114],[-4,122]),4.2],[[...A('p',[-12,124],[-16,130]),...A('b',[0,-22],[0,-10])],5.4],[A('p',[-70,118],[-76,130],[-78,148]),3.2],
 [[[-2712,6305],[-2800,6276],[-2872,6258],...A('t',[-86,47],[-53,47],[-53,40])],2.6],[A('t',[-53,47],[-30,44],[-22,30],[-8,16],[0,8]),2],[[[-3300,6400],[-3352,6290],[-3380,6216],...A('s',[26,47],[0,47],[0,40])],2.6],[A('p',[20,102],[34,111],[60,112],[90,112]),3.2],[A('p',[-30,124],[-34,138]),2.4],
 [A('b',[3,N0+40],[30,N0+36],[60,N0+34],[96,N0+32]),3],[A('b',[3,N0+40],[-30,N0+40],[-60,N0+38]),3],[A('p',[95,115],[120,96],[132,78],[140,60]),2.2],[A('p',[-130,117],[-118,98],[-104,82]),2.2]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const NEAR=(x,z)=>x>-3960&&x<-1500&&z>4900&&z<7300;
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const deck=(x,z)=>{const[a,b]=F.b.of(x,z);return Math.abs(a)<3.75&&b>BR.b0-2&&b<N0+2?deckY(b):null};
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.4)||onLane(x,z,.4));
export const lift=(x,z)=>NEAR(x,z)?deck(x,z)??(inPlot(x,z,9)||onLane(x,z,2)?terrainH(x,z):null):null;
export const LV={h:20.7,m:18.3,l:15.9,q:8.9,i:4.6,a:24.5,b:26.9,s:16.8,u:19.2}; // terraces of the palace, sheds, inn, the yards of the academies
// thatched houses of the ferry village: plain map places x from, z from, x to, z to, number (guessed; the painting shows them on both sides of the palace)
const VILL=[[-2370,6205,-2262,6300,14],[-2310,6290,-2240,6360,6],[-2618,6190,-2520,6262,11],[-2660,6262,-2560,6330,8],[-2780,6210,-2700,6282,5],[-3340,6250,-3240,6380,7],[-3520,6180,-3440,6330,7],[-3640,6480,-3540,6620,7]];
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export function noryang(){const W=D.W,HS=D.houses.filter(h=>h[0]<8e5&&NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  LANE.forEach(([L,w],i)=>W.roads.push({n:['노량 강변길','시흥로','노량 어로'][i]||'',w,c:3,p:L.flat()}));
  // ---- ground: three terraces of the palace, level places for the sheds and the inn, the yards of the academies, ramps up to the landings
  const acd=(a,b,y,u)=>b>-7.1?y:Math.abs(a)<12?u:y+(-7.1-b)*.3; // the yard, and the shrine above its wall
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m);
  p('p',0,-1,34,20,LV.h,7);p('p',-6,37.9,58,75.8,(a,b)=>{b+=37.9;a-=6;const q=Math.abs(a);return b<7.9?(q<17?LV.h:LV.m+(7.9-b)*.27):b<37.2?LV.m:LV.l},6);p('p',64.5,100,64,15,LV.q,5);p('p',-40,133.5,24,14,LV.i,5);
  p('t',-53,-16,46,20,LV.b,6);p('t',-53,13.75,46,55.5,(a,b)=>acd(a,b+13.75,LV.a,LV.b),7);p('s',0,-16,48,20,LV.u,6);p('s',0,13.75,48,55.5,(a,b)=>acd(a,b+13.75,LV.s,LV.u),7);
  p('b',0,-16,9.5,17,BR.e-.02,6);p('b',0,N0+20,9.5,16,BR.e-.02,11);
  let lost=0;const ok=(x,z,r)=>!inPlot(x,z,r*.5+.6)&&!onLane(x,z,r*.64);for(const h of HS)if(!ok(h[0]/10,h[1]/10,HR[h[3]])){h[0]=h[1]=9e5;lost++}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-y)*100);
  // ---- the village
  let sd=1793;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},has=HS.filter(h=>h[0]<8e5).map(h=>[h[0]/10,h[1]/10,HR[h[3]]]);let n=0;
  for(const[x0,z0,x1,z1,m]of VILL){let c=0;for(let t=0;t<m*60&&c<m;t++){const x=x0+rnd()*(x1-x0),z=z0+rnd()*(z1-z0),u=rnd(),ty=u<.46?0:u<.78?1:u<.94?11:2,r=HR[ty],yaw=F.p.r+(rnd()-.5)*.9,v=Math.sin(yaw),q=Math.cos(yaw),h=terrainH(x,z);if(h<3.6||!ok(x,z,r+1)||has.some(o=>Math.hypot(o[0]-x,o[1]-z)<(o[2]+r)*.66+1.5))continue;const e=[[5,0],[-5,0],[0,5],[0,-5]].map(([i,j])=>terrainH(x+i*q+j*v,z-i*v+j*q));if(Math.max(...e)-Math.min(...e)>2.4)continue;
      has.push([x,z,r]);D.houses.push([Math.round(x*10),Math.round(z*10),Math.round(yaw*1000),ty,Math.round(h*100)]);c++;n++}}
  D.nor=[lost,n];
  // ---- simple shapes for views from afar: halls, and the bridge as a long low slab
  const bl=(nm,s,f,a,b,w,d,r,nb,nd,y,o={})=>{const[u,v]=at(f,a,b);W.buildings.push({n:nm,s,x:u,z:v,w,d,r,nb,nd,h:2.9,b:.9,roof:'hip2',st:'pal',l:'hall',y,...o})};bl('용양봉저정','龍驤鳳翥亭','p',0,0,13.8,5.4,F.p.r,6,2,LV.h);bl('민절서원','愍節書院','t',-53,12,13,5.2,F.t.r,5,2,LV.a,{b:1});bl('민절사','愍節祠','t',-53,-16,7.2,4.6,F.t.r,3,2,LV.b,{roof:'gab'});bl('사충서원','四忠書院','s',0,12,13,5.2,F.s.r,5,2,LV.s,{b:1});bl('사충사','四忠祠','s',0,-16,7.2,4.6,F.s.r,3,2,LV.u,{roof:'gab'});
  const PL=(id,f,a,b,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at(f,a,b);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('jugyo','b',0,BR.m,{ko:'노량 주교',hj:'鷺梁舟橋',en:'Bridge of boats at Noryang',cat:'civic',c:'D',t:'King Jeongjo’s bridge for his journeys to his father’s tomb at Suwon: thirty-six large river boats side by side, beams, planks and turf laid over them, red rails and three red gates. It stood for a few weeks at a time. It is shown here as on the days before a crossing; by early summer 1800 it had been taken down.'});
  PL('yongyang','p',0,0,{ko:'용양봉저정',hj:'龍驤鳳翥亭',en:'Yongyangbongjeojeong and the temporary palace at Noryang',cat:'palace',c:'S',t:'Here the king rested and ate at midday after crossing the river. The hall still stands: six bays by two, a warm room in the middle and floors at both sides. Its name means: the dragon tosses its head, the phoenix soars. The bridge office kept its timber in the sheds below.'});
  PL('sayuk','t',0,0,{ko:'사육신묘',hj:'死六臣墓',en:'Graves of the six loyal ministers',cat:'civic',c:'S',t:'Four small stones say only: grave of Pak, of Yu, of Yi, of Seong. They were put to death in 1456 for trying to bring back the boy king Danjong. Their names were cleared in 1691; the academy Minjeolseowon beside the graves honours all six.'});
  PL('minjeol','t',-53,14,{ko:'민절서원',hj:'愍節書院',en:'Minjeolseowon',cat:'civic',c:'D',t:'Academy and shrine of the six ministers, founded in 1681; the king gave its name board in 1692. Its plan here is a guess.'});
  PL('sachung','s',0,14,{ko:'사충서원',hj:'四忠書院',en:'Sachungseowon',cat:'civic',c:'D',t:'Academy of four ministers of the Old Doctrine faction who died in the purge of 1721–22: founded in 1725, pulled down in 1727, built again in 1756. It stood on what later became railway land at Noryangjin; spot and plan are guesses.'});
  // ---- colour of the ground on the old map and on the finer one of the river banks
  const lay=(c,P)=>{c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill()},line=(c,P,w)=>{c.lineWidth=w;c.beginPath();P.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.stroke()},YD=[['p',R4(-33,10,21,67),.7],['p',R4(-15,-9,15,9),.6],['p',R4(34,93,95,107),.6],['t',R4(-74,-25,-32,40),.55],['s',R4(-22,-25,22,40),.55],['p',R4(-51,127,-29,140),.7],['b',R4(-4.6,-26,4.6,-9),.8],['b',R4(-4.6,N0+12,4.6,N0+30),.8],['t',R4(-15,2,15,11),.25]].map(([f,L,v])=>[L.map(q=>at(f,...q)),v]);
  const paint=c=>{c.save();c.lineJoin=c.lineCap='round';for(const[L,v]of YD){c.fillStyle=`rgba(255,60,0,${v})`;lay(c,L)}c.strokeStyle='rgba(255,60,0,.85)';for(const[L,w]of LANE)line(c,L,w);c.fillStyle='rgba(60,255,0,.5)';for(let i=D.houses.length-n;i<D.houses.length;i++){const h=D.houses[i],u=h[5]===undefined?.1:1;c.beginPath();c.arc(h[0]*u,h[1]*u,HR[h[3]]*.72,0,7);c.fill()}c.restore()},sweep=D.sweep,shore=D.shore;
  const N=D.sN;for(let z=6100;z<7300;z+=2)for(let x=-3960;x<-2150;x+=2){const f=inPlot(x,z,1.5);if(f||onLane(x,z,1.2)){const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);if(i>=0&&i<D.forest.length)D.forest[i]=0}}
  D.sweep=c=>{sweep?.(c);c.save();c.scale(.5,.5);c.translate(-W.x0,-W.z0);paint(c);c.restore()};D.shore=(c,k)=>{shore?.(c,k);paint(c)};
  const open=D.open;D.open=(x,z)=>open?.(x,z)||NEAR(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,.6))}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','ra rb rc rh rf ogg gto wel prv smh awn w10 w5 w2'],['N_','mwl mws sgt jig stk psn pny gsp hst oxa oxb crt ldd'],['L_','lou lob loc lof'],['Ga_','fer fsh rmp sma rsa net fwd'],['Nb_','tst jrs'],['Jh_','rka rkb'],['Ut_','ta tb tc']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'No_')+k;
export const BOATS=[]; // k, a (0), b, turn, height of its floor
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='b';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const LIE=new Set('ldd fwd net gsp stk jig crt emp tnt'.split(' ')),lie=(k,x,z,r)=>{if(!LIE.has(k))return;const c=Math.cos(r),s=Math.sin(r),h=terrainH,X=(h(x+c*1.4,z-s*1.4)-h(x-c*1.4,z+s*1.4))/2.8,Z=(h(x+s*1.4,z+c*1.4)-h(x-s*1.4,z-c*1.4))/2.8;return[-Math.atan(Z),Math.atan(X)]};
  const put=(k,u,v,r,o={})=>P.push({tl:o.Y===undefined?lie(k,u,v,r):undefined,k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(fo(f),x,z);put(k,u,v,F[fo(f)].r+(Q[d]??d),o)},w=(k,x,z,d='S',y=0)=>a(k,x,z,d,{Y:WL-.02+y});
  const run=(x0,z0,x1,z1,k='m',gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if(k!=='t'&&'cd'.includes(T4(F[fo(f)].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6&&k!=='m'?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a(k==='m'?(n===2.5?'mws':'mwl'):k==='w'?'w'+(n===2.5?2:n):k+(n===2.5?'c':n===5?'b':'a'),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  const row=(x,z,ux,uz,d,ks,e0=1,e1=1,o={},rf='rf')=>{const fw=Math.atan2(-uz,ux);if(e0)a(rf,x,z,fw+PI,o);let t=0;for(const k of ks){const l=k==='rh'?4.8:7.2;a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1)a(rf,x+ux*t,z+uz*t,fw,o)};
  // ---- the bridge: 36 shares of road, each on its boat; larger boats in the middle; every second one turned about; two flags on each
  f='b';BOATS.length=0;const TOP={bss:1.42,bsm:1.90,bsb:2.38},FL=['fa','fb','fc','fd','fe'];
  for(let i=0;i<BR.n;i++){const b=BR.b0+(i+.5)*BR.l,y=deckY(b),k=y<4.67?'bss':y<5.15?'bsm':'bsb',dy=y-1.11-TOP[k]-WL,d=i%2?'E':'W',q=i%2?1:-1;a('brd',0,b,b<BR.m?'S':'N',{Y:y-.02,o:'노량 주교'});w(k,0,b,d,dy);BOATS.push([k,b,q,WL+dy+.35]);const L=k==='bss'?15.4:k==='bsm'?17:18.4,Y=WL+dy+.35;
    P.push({k:FL[i%5],...(([x,z])=>({x,z}))(at('b',q*(L/2-2.4),b+1.15)),r:.3,t:'a',y:Y+.6,pl:f},{k:FL[(i+2+(i>>2))%5],...(([x,z])=>({x,z}))(at('b',-q*(L/2-2.9),b-1.1)),r:.3,t:'a',y:Y+.5,pl:f})}
  a('ldg',0,BR.b0-2,'S',{Y:BR.e,o:'노량 주교 선창'});a('ldg',0,N0+2,'N',{Y:BR.e,o:'노량 주교 선창'});a('hsm',0,BR.b0-4.2,'S',{Y:BR.e,o:'노량 주교 홍살문'});a('hsm',0,N0+4.2,'S',{Y:BR.e});a('hsm',0,BR.m,'S',{Y:BR.y});
  for(const q of[1,-1])for(let i=0;i<6;i++)w('gbt',q*(36+6*((i*7)%3)),34+i*54,i%2?'E':'W'); // twelve boats keep guard above and below
  // the north sand: boats that were not needed, tents, turf and planks for the last stretch, people with food
  for(let i=0;i<10;i++){const[x,z]=at('b',30+i*7.9,N0+5+(i%3)*1.2);put('emp',x,z,F.b.r+PI+.05*((i*5)%3-1),{y:.36,o:'주교 여분 배'})}
  for(const[x,z,d]of[[-16,N0+26,'N'],[-23,N0+27,'N'],[18,N0+25,'N'],[25,N0+26,'N'],[-38,N0+29,'N'],[44,N0+27.4,'N']])a('tnt',x,z,d);for(const[k,x,z,d]of[['sod',6.6,N0+17,.3],['sod',-7,N0+19,-.3],['sod',7.4,N0+22.4,PI+.2],['crt',-9.4,N0+34,.4],['oxa',-6.6,N0+35,.2],['psn',52,N0+38.4,'N'],['psn',61,N0+38,'N'],['jig',56,N0+38.8,.6],['gsp',66,N0+37.6,'N'],['psn',-46,N0+43.6,'N'],['pny',-52,N0+35.4,1.3],['pny',-55,N0+35.8,1.6],['stk',74,N0+38,'N'],['net',96,N0+14,.4],['crt',36,N0+40,-1.2],['oxb',39,N0+40.6,-1.1],['jig',-24,N0+44,-.4],['ldd',12.6,N0+37,.5]])a(k,x,z,d);
  // ---- the palace. South wall and sides, terrace by terrace
  f='p';const H={Y:LV.h},M={Y:LV.m},L={Y:LV.l};run(-15.6,-9.6,15.6,-9.6,'w',[],H);run(-15.6,-9.6,-15.6,8.6,'w',[],H);run(15.6,-9.6,15.6,8.6,'w',[],H);a('ybj',0,-.4,'S',{...H,o:'용양봉저정'});for(const s of[1,-1])a('scr',s*12.4,7.2,'S',H);
  run(-16.25,9,16.25,9,'t',[],H);a('tst',0,9.1,'S',H);run(-34,10,-16.4,10,'w',[],M);run(16.4,10,22,10,'w',[],M);run(-34,10,-34,38,'w',[],M);run(22,10,22,38,'w',[],M);run(-34.75,38.4,22.75,38.4,'t',[],M);a('tst',-6,38.5,'S',M);
  a('smh',-24.4,20.4,'S',{...M,o:'주교사'});row(18.2,14.6,0,1,'W',['ra','rb','rh'],1,1,M);a('scr',-11,13.4,'S',M);a('scr',11,13.4,'S',M);a('wel',-30,33,'S',M);a('jrs',-12.5,15.6,'S',M);a('sod',9,31,.4,M);
  run(-34,38.6,-34,67,'w',[],L);run(22,38.6,22,67,'w',[],L);a('gto',0,64.6,'S',{...L,o:'노량행궁 정문'});row(-2.1,64.6,-1,0,'N',['ra','rb','rc','rh'],0,1,L);row(2.1,64.6,1,0,'N',['rc','ra'],0,1,L);run(-28.9,66.4,-34,66.4,'w',[],L);run(17,66.4,22,66.4,'w',[],L);row(18,43.6,0,1,'W',['lou','loc'],1,1,L,'lof');row(-30,43.6,0,1,'E',['rb','ra'],1,1,L);
  a('awn',-14,50,'S',{...L,o:'노량행궁 수라간'});a('fwd',-21,45,'S',L);a('ldd',11.6,45,'S',L);a('ldd',11.8,55.4,'S',L);a('oxa',8.6,58,-.8,L);a('crt',5.4,46.4,.5,L);a('jig',-7.6,56.4,.9,L);a('hsm',0,73.4,'S',{Y:LV.l-.12,o:'노량행궁 홍살문'});
  // the sheds of the bridge office in a row outside the wall
  f='q';for(let i=0;i<4;i++)a('sto',41.6+i*14.6,100,'S',{Y:LV.q,o:'주교사 고사'});a('sod',56.4,106,.2);a('crt',86,109.4,.3);
  // the inn at the landing, the ferry, fishing boats, willows follow in nor.js
  f='i';const I={Y:LV.i};a('hst',-40,132,'S',{...I,o:'노량 주막'});a('psn',-33,138,'S',I);a('stk',-48.6,138.4,'E',I);a('jig',-36,139.6,.4,I);f='p';w('fer',-77,163,'N');w('fer',-85,163.4,3.0);w('sma',-100,162,'N');w('fsh',-112,160,2.9);w('fsh',-118,160.6,3.3);w('fsh',66,169,3.0);w('sma',76,170,'N');w('rsa',100,173,3.05);a('net',-104,147,'S');a('net',62,150,.2);a('ldd',-70,145,.4);a('gsp',-86,141,'S');a('jig',-73,150,.8);a('oxb',-66,137,.6);a('crt',-62,134,.3);a('fwd',90,144,.2);a('fwd',102,142,-.1);a('psn',-64,126,'S');
  for(const[x,z,r,y]of[[-236,150,.4,-1],[-228,158,1.9,-1.4],[-250,146,3,-.8],[-262,152,5,-1.2],[-214,160,2.4,-1.6]]){const[u,v]=at('p',x,z);put(x%4?'rkb':'rka',u,v,r,{Y:Math.max(1.2,terrainH(u,v))+y*.5})}
  // ---- the graves: four in a row, one behind, nothing else but the small stones
  f='t';[['tma',-10.5],['tmb',-3.5],['tmc',3.5],['tmd',10.5]].forEach(([k,x])=>a(k,x,0,'S',{y:-.12,o:'사육신묘'}));a('tme',.4,-9,'S',{y:-.12,o:'사육신묘'});a('sdb',-22,18,'S',{o:'육신묘비'});a('rkb',26,-8,1.2,{y:-.8});
  // ---- the two academies: gate, yard with the lecture hall between rooms for the students, above it the shrine in its own wall
  const acad=(g,x,Y,U,hall,shr,n1,n2)=>{f=g;const A_={Y},B={Y:U};run(x-22,40,x-2.2,40,'m',[],A_);run(x+2.2,40,x+22,40,'m',[],A_);a('ogg',x,40,'S',A_);for(const q of[1,-1]){run(x+q*22,-5.4,x+q*22,40,'m',[],A_);run(x+q*11,-25.6,x+q*11,-6,'m',[],B);run(x+q*22,-5.4,x+q*11,-5.4,'m',[],A_)}run(x-11,-25.6,x+11,-25.6,'m',[],B);
    run(x-11.25,-6,x+11.25,-6,'t',[],B);a(hall,x,12.6,'S',{...A_,o:n1});row(x-17.4,19,0,1,'E',['ra','rb'],1,1,A_);row(x+17.4,19,0,1,'W',['ra','rb'],1,1,A_);a(shr,x,-17,'S',{...B,o:n2});a('wel',x+15.6,2,'S',A_);a('jrs',x-16,-3.4,'S',A_);a('stk',x-18.4,8,'E',A_);a('sgt',x,-7.4,'S',B);a('tst',x,-5.9,'S',B)};
  acad('m',-53,LV.a,LV.b,'gda','mjs','민절서원','민절사');acad('s',0,LV.s,LV.u,'gdb','scs','사충서원','사충사');
  return P}
