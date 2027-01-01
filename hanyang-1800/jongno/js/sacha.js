// The temples outside the walls in early summer 1800: Bongwonsa under Ansan, Sinheungsa (later Heungcheonsa) on the back of Bugaksan, the nunneries Cheongnyongsa and Bomunsa beyond the East Gate, Mitasa with its old pagoda beside Bomunsa, the other Mitasa above the harbour of Dumopo, and Cheongnyangsa below Cheonjangsan, which made the bean curd for a royal tomb, with the nuns’ house beside it.
// Recorded or surviving: the places, the founding dates and name boards, the stele of 1771 and its pavilion, the words on Dongmangbong, the halls of 1738/1794 and 1692/1747, the stone triad and the ten kings, the pagoda.
// Guessed: how the buildings of each temple stand to one another, the quarters, gates and paths, the shape of the hill Dongmangbong (quarried away later). Later than 1800 and therefore missing: the Hall of Judgment and the great hall of Heungcheonsa, Manseru of Bomunsa and much of Bongwonsa, the paintings and the pagoda of Mitasa at Dumopo.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI,E=PI/2;
// frames, second axis toward the front. b Bongwonsa, h Sinheungsa, c Cheongnyongsa, d the rock on Dongmangbong, o Bomunsa, m Mitasa. The terraces of b, h, o follow the grid of the ground, 4 metres
export const F={b:fr(-3167,-244.2,0),h:fr(2213,-3163.2,E),c:fr(2973.3,-1087.7,.1745),d:fr(3066,-862,-2.75),o:fr(2917,-1631.6,E),m:fr(2925,-1690,E),
  // u Mitasa above Dumopo with two small houses of nuns v and w, l Cheongnyangsa, n the nuns' house beside it. u and l follow the grid of the ground too
  u:fr(3050,2973,0),v:fr(3004,2995,.25),w:fr(3097,2990,-.3),l:fr(5341,-2690,-E),n:fr(5312,-2492,-1.35)};
export const at=(f,a,b)=>F[f]?F[f].to(a,b):[a,b]; // other letters: plain map places
const R4=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
export const PLOT={b:[[-31,-12],[-21,-12],[-21,-23],[-11,-23],[-11,-12],[31,-12],[31,42],[-31,42]],h:R4(-31,-11,31,43),c:[[-21,-24],[25,-24],[25,24],[-9,24],[-9,12],[-21,12]],d:R4(-7,-5,7,8),o:R4(-28,-10,28,34),m:R4(-15,-12,24,20),u:R4(-27,-11,27,33),v:R4(-9,-6,9,9),w:R4(-9,-6,9,9),l:R4(-29,-13,29,43),n:R4(-19,-9,19,19)};
// levels: a wall at each edge, the ground falls away under the paving behind it
const ST={b:[[125.2,9.2],[123.4,37.2],[121.6]],h:[[106,8],[104.2,12],[102.4]],o:[[47.2,8],[45.4]],c:[[48]],m:[[45]],u:[[31.2,8],[29.4]],v:[[28.5]],w:[[30.6]],l:[[38.6,8],[36.8]],n:[[30.6]]};
export const lv=(f,b)=>{const S=ST[f];if(!S)return 0;for(const[y,e]of S)if(e===undefined||b<e-.02)return y;return S.at(-1)[0]};
const PW={},BB={};for(const f in PLOT)PW[f]=PLOT[f].map(q=>at(f,...q));for(const f in PW){const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0)=>{for(const f in PW){const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
// paths to the next road: down the valley from Bongwonsa, over the spur from Sinheungsa, to the villages before the East Gate, and up the hill
const WEST=[[-3176,-206.4],[-3176,-199],[-3170,-186],[-3153,-170],[-3144,-152],[-3149,-132],[-3162,-110],[-3200,-72],[-3250,-26],[-3302,30],[-3318,64],[-3323,150],[-3318,260],[-3322,344],[-3336,376],[-3366,404],[-3424,440],[-3446,472],[-3486,558],[-3518,632],[-3530,668],[-3560,736],[-3577,790],[-3584,830],[-3585,976],[-3640,1096]];
const NORTH=[[2255.4,-3163.2],[2259,-3158],[2261,-3138],[2270,-3104],[2298,-3040],[2322,-3010],[2348,-2980],[2364,-2946],[2350,-2906],[2322,-2856],[2290,-2786],[2274,-2764],[2260,-2732]];
const TAP=[[2948.6,-1631.6],[2954,-1628],[2955,-1616],[2944,-1600],[2912,-1594],[2876,-1600],[2840,-1598],[2812,-1588],[2788,-1576]];
export const LANE=[[WEST,2],[NORTH,2],[TAP,2.2],[[[2947.4,-1690],[2955,-1686],[2957,-1664],[2955,-1640],[2954,-1628]],1.8],[[[2964.8,-1068.3],[2968.8,-1066.2],[2977.6,-1062.6],[2990,-1062]],2.4],[[[2990,-1062],[3000,-1052],[3016,-1010],[3030,-966],[3046,-924],[3056,-900],[3059.6,-880],[3062.6,-871]],1.6],
  [[[3050,3004],[3050,3010],[3047,3034],[3040,3070],[3031,3104],[3026.9,3134.1]],2.2],[[[3005.6,3003.6],[3010,3011],[3026,3022],[3046.4,3036]],1.5],[[[3094.4,2999],[3088,3008],[3068,3024],[3047.6,3030]],1.5],
  [[[5299,-2690],[5292,-2684],[5284,-2660],[5279,-2610],[5276,-2550],[5272,-2490],[5266,-2430],[5258,-2340],[5254,-2240],[5262,-2120],[5290,-1950],[5305,-1800],[5282,-1650],[5236,-1500],[5205.4,-1443]],2.6],[[[5293.6,-2487.9],[5284,-2482],[5271.4,-2482]],1.6],[[[5292,-2684],[5290,-2720],[5286,-2790],[5284,-2870],[5292,-2950],[5310,-3040]],1.8]];
export function onLane(x,z,e=0){return LANE.some(([P,w])=>seg(P,x,z)<w/2+e)}
const NEAR=(x,z)=>x<-3040&&x>-3655&&z>-380&&z<1110||x>2160&&x<2420&&z>-3260&&z<-2700||x>2750&&x<3240&&z>-1760&&z<-680||x>2960&&x<3140&&z>2940&&z<3150||x>5180&&x<5420&&z>-3060&&z<-1430;
export const box=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,12)||onLane(x,z,3));
export const taken=(x,z)=>NEAR(x,z)&&(!!inPlot(x,z,.4)||onLane(x,z,.4));
export const lift=(x,z)=>NEAR(x,z)&&(inPlot(x,z,9)||onLane(x,z,2))?terrainH(x,z):null;
export const WOOD=[[5400,-3070],[5372,-2960],[5362,-2850],[5368,-2760],[5374,-2690],[5370,-2600],[5350,-2540],[5356,-2440],[5376,-2340],[5400,-2240],[5420,-2120],[5900,-2120],[5900,-3070]];
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9],HILL=[3076,-842,128,24];
// ground that changes without losing its trees
const keep=(x,z,R,fn)=>{const W=D.W,n=D.sN,i0=Math.max(0,((x-R-W.x0)/2|0)-2),i1=Math.min(n-1,((x+R-W.x0)/2|0)+2),j0=Math.max(0,((z-R-W.z0)/2|0)-2),j1=Math.min(n-1,((z+R-W.z0)/2|0)+2),f=[],b=[];for(let j=j0;j<=j1;j++){f.push(D.forest.slice(j*n+i0,j*n+i1+1));b.push(D.built.slice(j*n+i0,j*n+i1+1))}fn();for(let j=j0;j<=j1;j++){D.forest.set(f[j-j0],j*n+i0);D.built.set(b[j-j0],j*n+i0)}};
export function sacha(){const W=D.W,HS=D.houses.filter(h=>NEAR(h[0]/10,h[1]/10)),H0=new Map(HS.map(h=>[h,terrainH(h[0]/10,h[1]/10)]));
  {const[x,z,R,A]=HILL;keep(x,z,R,()=>pad(x,z,R*2,R*2,0,(a,b)=>{const d=Math.hypot(a,b*.9),t=clamp(d/R,0,1);return terrainH(x+a,z+b)+A*(.5+.5*Math.cos(t*PI))*(1+.10*Math.sin(a*.05+b*.03)*t)},1))}
  const p=(f,a,b,w,d,y,m)=>pad(...at(f,a,b),w,d,F[f].r,y,m),steps=f=>(a,b)=>{const S=ST[f];for(let i=0;i<S.length;i++){const[y,e]=S[i];if(e===undefined||b<=e-3.9)return y;if(b<e-.1)return lerp(y,S[i+1][0],(b-e+3.9)/3.8)}return S.at(-1)[0]};
  const level=(f,a,b,w,d,m)=>{const s=steps(f);p(f,a,b,w,d,(u,v)=>s(u+a,v+b),m)};
  level('b',0,15,62,54,10);p('b',-16,-18.6,7,5,126.3,3);level('h',0,16,62,54,10);level('c',2,0,46,48,9);level('o',0,12,56,44,9);level('m',4,4,39,32,8);level('u',0,11,54,44,10);level('v',0,1.5,18,15,7);level('w',0,1.5,18,15,7);level('l',0,15,58,56,12);level('n',0,5,38,28,9);
  {const y=terrainH(...at('d',0,3));p('d',0,1,9,7,y,7)}
  LANE.forEach(([L,w],i)=>W.roads.push({n:'',w,c:i===4?2:3,p:L.flat()}));
  const ok=(x,z,r)=>!inPlot(x,z,r*.5+.6)&&!onLane(x,z,r*.6);for(const h of HS)if(!ok(h[0]/10,h[1]/10,HR[h[3]])){h[0]=h[1]=9e5}
  for(const[h,y]of H0)if(h[0]<8e5)h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-y)*100);
  // ---- the simple buildings of the first version stand where the new ones do, for views from afar; the Hall of Judgment of Heungcheonsa was built in 1855
  W.buildings=W.buildings.filter(b=>b.n!=='흥천사 명부전');const mv=(n,f,a,b,d=0,o={})=>{const q=W.buildings.find(q=>q.n===n);if(q){const[x,z]=at(f,a,b);Object.assign(q,{x,z,r:F[f].r+d,y:lv(f,b),...o})}};
  mv('봉원사 대웅전','b',0,-1);mv('봉원사 요사','b',-19,23,E);mv('흥천사 극락전','h',0,-3,0,{n:'신흥사 법당',s:'大雄殿'});mv('청룡사 대웅전','c',0,-10);mv('보문사 대웅전','o',0,-3);
  const PL=(id,f,a,b,o)=>{const q=W.places.find(q=>q.id===id),[x,z]=at(f,a,b);if(q)Object.assign(q,{x,z,...o});else W.places.push({id,x,z,...o})};
  PL('bongwon','b',0,4,{t:'Moved to this valley in 1748 on land given by King Yeongjo, who wrote its name board the next year. People called it Saejeol, the new temple. It also cared for the soul of a royal child, Prince Uiso. Monks were barred from the capital, so the temples stand outside the walls.'});
  PL('heungcheon','h',0,4,{ko:'신흥사 (흥천사)',hj:'新興寺',en:'Sinheungsa, later Heungcheonsa',t:'Heir to a great temple that once stood inside the city and burned down. In 1800 it was called Sinheungsa. The hall was rebuilt in 1794; the one that stands today is from 1853. The old name Heungcheonsa came back only in 1865.'});
  PL('cheongnyong','c',0,2,{t:'One of four nunneries outside the walls. People said Queen Jeongsun lived here as a nun after King Danjong was deposed in 1455; historians are not convinced. In 1771 King Yeongjo set up a stele for her beside it.'});
  PL('jeongeop','c',18,18,{ko:'정업원 구기비',hj:'淨業院舊基碑',en:'The stele for Queen Jeongsun',cat:'temple',c:'S',t:'Five characters in King Yeongjo’s own hand: the old site of Jeongeobwon. Stone and pavilion are from 1771 and still stand. The board under the eaves is his too: peaks before, rocks behind, for ten million years.'});
  PL('dongmang','d',0,2,{ko:'동망봉',hj:'東望峰',en:'Dongmangbong, the hill of looking east',cat:'temple',c:'I',t:'Queen Jeongsun is said to have climbed this hill every day to look east, toward Yeongwol, where King Danjong died. King Yeongjo had its name cut in the rock in 1771. The rock was lost when the hill was quarried; its shape and place here are guesses.'});
  PL('bomun','o',0,4,{t:'A nunnery near the village of Tapgol, so people called it Tapgol Seungbang. The main hall was restored in 1692 and 1747 and is thought to be the oldest temple building still standing in Seoul.'});
  PL('mitasa','m',0,2,{ko:'미타사 (탑골승방)',hj:'彌陀寺',en:'Mitasa and its pagoda',cat:'temple',c:'D',t:'A small house of nuns beside Bomunsa. Its stone pagoda of five storeys, probably from Goryeo, gave the place its name Tapgol, pagoda valley.'});
  PL('okmita','u',0,4,{ko:'미타사 (두뭇개승방)',hj:'彌陀寺',en:'Mitasa above Dumopo',cat:'temple',c:'D',t:'The nunnery above the harbour, called Dumutgae Seungbang by the people. All 48 nuns of eighteenth-century Seoul whose names are known belonged here. The gilt Amitabha of 1707 and the Gwaneum of 1769 are recorded; the houses are a guess.'});
  PL('cheongnyang','l',0,4,{ko:'청량사',hj:'淸凉寺',en:'Cheongnyangsa, tofu for a royal tomb',cat:'temple',c:'I',t:'From 1793 this poor temple had to make the bean curd for the rites at the royal tomb Uireung. It stood here until 1897, when the ground was taken for the tomb of Queen Myeongseong. Plan and buildings are a guess.'});
  PL('dolgoji','n',0,4,{ko:'돌곶이승방',hj:'尼舍',en:'The nuns’ house of Dolgoji',cat:'temple',c:'D',t:'A map of about 1861 marks a house of nuns right beside Cheongnyangsa. Whether it was already there in 1800 is not recorded.'});
  // ---- colour of the ground and open land
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.stroke()},fl=(c,L)=>{c.beginPath();L.forEach((a,i)=>c[i?'lineTo':'moveTo']((a[0]-W.x0)/2,(a[1]-W.z0)/2));c.closePath();c.fill()},sweep=D.sweep,N=D.sN;
  for(let z=-3260;z<3150;z+=2)for(const[u,v]of[[-3655,-3040],[2160,2420],[2750,3240],[2960,3140]])for(let x=u;x<v;x+=2)if(NEAR(x,z)&&(inPlot(x,z,1.5)||onLane(x,z,1.2))){const i=(((z-W.z0)/2)|0)*N+(((x-W.x0)/2)|0);D.forest[i]=0}
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.fillStyle='rgb(255,255,0)';for(const f in PW)fl(c,PW[f]);c.strokeStyle='rgb(255,255,0)';for(const[L,w]of LANE)px(c,L,w+2.4);c.globalCompositeOperation='source-over';
    for(const[f,v]of[['b',.78],['h',.78],['c',.74],['o',.74],['m',.66],['d',.4],['u',.72],['v',.6],['w',.6]]){c.fillStyle=`rgba(255,60,0,${v})`;fl(c,PW[f])}c.strokeStyle='rgba(255,60,0,.82)';for(const[L,w]of LANE)px(c,L,w);c.restore()};
  // the same on the finer ground round Cheongnyangsa (x and z as they are), and the wood on the hill behind it
  const shore=D.shore;D.shore=(c,k)=>{shore?.(c,k);if(k!=='q'&&k!=='d')return;c.save();c.lineJoin=c.lineCap='round';if(k==='q'){c.fillStyle='rgba(0,0,255,.8)';c.filter='blur(5px)';c.beginPath();WOOD.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill();c.filter='none'}
    for(const[f,v]of k==='q'?[['l',.72],['n',.6]]:[['u',.72],['v',.6],['w',.6]]){c.fillStyle=`rgba(255,60,0,${v})`;c.beginPath();PW[f].forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.closePath();c.fill()}c.strokeStyle='rgba(255,60,0,.85)';for(const[L,w]of LANE){c.lineWidth=w;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo'](...q));c.stroke()}c.restore()};
  const open=D.open;D.open=(x,z)=>open?.(x,z)||NEAR(x,z)&&(!!inPlot(x,z,1)||onLane(x,z,.4))}
// models taken over from the older areas
const OF={};for(const[p,l]of[['I_','w10 w5 w2 wel prv wod'],['K_','jng'],['B_','vgt'],['N_','jig stk']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Tm_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='b';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  const put=(k,u,v,r,o={})=>P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f}),a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z);put(k,u,v,F[f].r+(Q[d]??d),{Y:ST[f]?lv(f,z):undefined,...o})};
  const run=(x0,z0,x1,z1,gaps=[],o={})=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if('cd'.includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const v=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-v;a('w'+(n===2.5?2:n),x0+ux*m,z0+uz*m,r,o)}}s=g+h}};
  // a retaining wall along the edge z, n pieces of 6 metres on each side of the stairs at s
  const edge=(z,half,S)=>{let x=-half;const Y=lv(f,z+.5);for(const s of[...S,null]){const e=s===null?half:s-1.5;while(e-x>.4){const w=e-x>=5.9?6:3;if(e-x<2.9)x=e-3;a('tr'+w,x+w/2,z,'S',{Y});x+=w}if(s!==null){a('trs',s,z,'S',{Y});x=s+1.5}}};
  // ---- Bongwonsa
  f='b';a('bwd',0,-1,'S',{o:'봉원사 법당'});a('ujg',20,-2,'S',{o:'의소재각'});a('sng',-16,-18.6,'S',{Y:126.3,o:'산신각'});edge(9.2,31.5,[-9,0,9].slice(1,2));a('yoa',-19,23,'E',{o:'봉원사 요사'});a('yob',19,23,'W',{o:'봉원사 공원소'});a('lrb',0,30,'S',{o:'봉원사 누'});edge(37.2,31.5,[-9]);
  a('bdo',-25,-6,'S',{o:'부도'});a('spr',-11.4,14.6,'S');a('lin',26.6,15.4,'S');a('lin',26.4,18.6,'S');a('wod',-24.2,16,'E');a('jng',-26.6,24,'S');a('jig',-24.6,31.6,.5);a('vgt',27.4,27.6,'S');
  // ---- Sinheungsa
  f='h';a('sgd',0,-3,'S',{o:'신흥사 법당'});edge(8,31.5,[0]);edge(12,31.5,[0]);a('yob',-18,26,'E',{o:'신흥사 요사'});a('yob',18,26,'W',{o:'신흥사 요사'});a('gts',0,40,'S',{o:'신흥사'});run(-24,40.6,24,40.6,[[24,2.3]]);a('spr',-9.4,17,'S');a('lin',-25.6,21,'S');a('jng',26.4,20,'S');a('wod',25,31,'S');a('vgt',-26.6,31.4,'S');
  // ---- Cheongnyongsa: hall, two wings, a pavilion in front; the stele of 1771 stands beside it
  f='c';a('cnd',0,-10,'S',{o:'청룡사 법당'});a('yob',-14.6,2.4,'E',{o:'청룡사 요사'});a('yob',14.6,-3.4,'W',{o:'청룡사 요사'});a('lru',0,13,'S',{o:'우화루'});a('sng',-11.6,-18.4,'S',{o:'산신각'});a('jgb',18,18,'S',{o:'정업원 구기비'});a('wel',9.4,8.2,'S');a('jng',20.8,-14.6,'S');a('vgt',12.6,-17.8,'S');
  f='d';a('dmr',0,0,'S',{o:'동망봉',Y:terrainH(...at('d',0,3))});
  // ---- Bomunsa and Mitasa
  f='o';a('bmd',0,-3,'S',{o:'보문사 법당'});edge(8,28.5,[0]);a('yob',-16.6,19.6,'E',{o:'보문사 요사'});a('yob',16.6,19.6,'W',{o:'보문사 요사'});a('gtb',0,31,'S',{o:'보문사'});run(-23,31.6,23,31.6,[[23,2.3]]);a('spr',-8.6,13,'S');a('lin',23.6,14,'S');a('jng',-23.6,15,'S');a('wod',-22.6,26,'E');a('vgt',-21,0,'S');a('vgt',20,-1,'S');
  f='m';a('mtd',0,-6,'S',{o:'미타사 법당'});a('tap',0,6.4,'S',{o:'미타사 오층석탑'});a('yob',16.6,4,'W',{o:'미타사 요사'});run(-11,18,21,18,[[11,1.6]]);a('wel',-9.4,8,'S');a('jng',-10.4,-4,'E');a('jig',12,13.4,2.2);a('vgt',20.4,-8.4,'S');
  // ---- Mitasa above Dumopo: the old hall of Amitabha, two long houses, and smaller houses of nuns on both sides
  f='u';a('omd',0,-3,'S',{o:'미타사 극락전'});edge(8,27.5,[0]);a('yob',-16,21,'E',{o:'미타사 요사'});a('ama',17.4,17.4,'W',{o:'미타사 요사'});a('gtm',0,30,'S',{o:'미타사'});run(-22,30.6,22,30.6,[[22,2.3]]);a('wel',-8,13,'S');a('jng',22.6,26,'E');a('wod',-24.8,12.4,'E');a('jig',-7.4,26.6,.4);a('vgt',20.6,-2.4,'S');a('lin',9,-7.6,'S');
  f='v';a('ama',0,-1.4,'S',{o:'암자'});a('vgt',-5.6,5.4,'S');a('wod',6.4,3.6,'E');f='w';a('ama',0,-1.4,'S',{o:'암자'});a('jng',5,5.4,'S');
  // ---- Cheongnyangsa: a small worn hall, one long house, and the shed where the bean curd for the royal tomb is made
  f='l';a('cld',0,-3,'S',{o:'청량사 법당'});edge(8,29.5,[0]);a('yob',-18,24,'E',{o:'청량사 요사'});a('tfh',17.4,25,'W',{o:'조포소'});a('tfo',10.4,25.4,'W');a('wel',20,34.6,'E');a('wod',26.6,18.8,'N');a('wod',26.6,24.6,'N');a('jng',-25.6,35.4,'E');a('jig',8.4,34.6,1.9);a('jig',6.4,35.6,2.3);run(-25,40.6,25,40.6,[[25,3]]);a('vgt',-18,0,'E');a('vgt',-18,-6.6,'E');a('spr',-9.4,13.4,'E');
  // ---- the nuns' house beside it
  f='n';a('yob',-4,-3.4,'S',{o:'돌곶이승방'});a('ama',13.6,5.4,-PI/2,{o:'돌곶이승방'});a('jng',-13.4,9,'E');a('wod',-16.6,1,'N');a('vgt',5.6,11,'E');run(-15,16.4,15,16.4,[[15,2.2]]);
  return P}
