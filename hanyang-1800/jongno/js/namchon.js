// Namchon, the quarter under Namsan, in early summer 1800: Yeonghuijeon, the hall of the royal portraits; Jeogyeonggung, the shrine of Lady Kim; the South Branch of the Royal Guards with its pavilion over the stream and two grain stores;
// the South School; the garden of Jeong Yak-yong; the cottage of the scholar Heo from Park Ji-won's tale; the mountain shrine on Namsan; the wrestling ground of Yejang.
// Known are the places (some only as a neighbourhood), what the buildings held, and for the camp their sizes in bays. No plan of any of them was at hand: the ground plans are guessed.
import {D,pad,terrainH,clamp,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frames: second axis toward the south, where every front looks. y Yeonghuijeon, j Jeogyeonggung, c the camp, n its northern and s its southern store, w its powder magazine, a the South School, d Jeong Yak-yong, o Heosaeng, g the mountain shrine, k the wrestling ground
export const F={y:fr(584,752,0),j:fr(-160,1030,0),c:fr(1026,1224,0),n:fr(1060,1105,0),s:fr(1050,1312,0),w:fr(925,1215,0),a:fr(988,1031,0),d:fr(284,735,0),o:fr(1395,962,0),g:fr(432,2022,0),k:fr(441,1387,0)};
export const at=(f,a,b)=>F[f].to(a,b);
const R4=(a,b,c=b)=>[[-a,-b],[a,-b],[a,c],[-a,c]];
export const PLOT={y:R4(42,42),j:R4(26,30),c:R4(60,36),n:R4(30,20),s:R4(34,20),w:R4(15,13),a:R4(25,19.5),d:R4(22,19),o:R4(12,10),g:[[-13,-10],[13,-10],[13,12],[-13,12]],k:R4(20,16)};
const PW={},BB={};for(const f in F){PW[f]=PLOT[f].map(q=>at(f,...q));const X=PW[f].map(q=>q[0]),Z=PW[f].map(q=>q[1]);BB[f]=[Math.min(...X),Math.min(...Z),Math.max(...X),Math.max(...Z)]}
const seg=(P,x,z,shut)=>{let d=1e9;for(let i=shut?0:1;i<P.length;i++){const[a,b]=P[i?i-1:P.length-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
const within=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[u,v]=P[j];if((b>z)!==(v>z)&&x<(u-a)*(z-b)/(v-b)+a)c=!c}return c};
export const inPlot=(x,z,e=0,no='')=>{for(const f in F){if(f===no)continue;const q=BB[f];if(x<q[0]-e||x>q[2]+e||z<q[1]-e||z>q[3]+e)continue;const i=within(PW[f],x,z);if(e<=0?i&&(e===0||seg(PW[f],x,z,1)>-e):i||seg(PW[f],x,z,1)<e)return f}return null};
export const box=(x,z)=>x>530&&x<650&&z>698&&z<808||x>-196&&x<-124&&z>990&&z<1118||x>900&&x<1096&&z>1000&&z<1342||x>250&&x<316&&z>706&&z<766||x>1374&&x<1416&&z>942&&z<1004||x>392&&x<452&&z>1970&&z<2042||x>358&&x<468&&z>1360&&z<1412;
// the stream of Pil-dong runs through the camp: its middle at a place in the camp's frame
export const brook=b=>-36.2-.165*b;const inBrook=(x,z,e=0)=>{const[a,b]=F.c.of(x,z);return Math.abs(b)<48&&Math.abs(a-brook(b))<2.3+e};
// ways to the gates
const LANE=[[[[642,800],[584,801.5],[540,800]],5],[[[584,801],[584,781]],8],[[[-160,1058],[-160,1113]],5],[[[1038,1257],[1037,1275]],5],[[[1050,1294],[1050,1276]],4.6],[[[938,1219],[966,1214]],3.4],[[[1060,1122],[1061,1146]],4.6],[[[988,1048],[987,1068]],4.4],[[[276,751],[275,760],[234,775]],4],[[[1395,971],[1398,984],[1395,1003]],3.2],[[[362,1390],[400,1392],[423,1388]],3],[[[430,2012],[418,1996],[400,1982]],2.4]];
export const onLane=(x,z,e=0)=>LANE.some(([P,w])=>seg(P,x,z)<w/2+e);
export const taken=(x,z)=>box(x,z)&&!!inPlot(x,z,.4);
export const lift=(x,z)=>box(x,z)&&inPlot(x,z,9)?terrainH(x,z):null;
const levC=(a,b)=>46.1+b*.0349;
export function namchon(){const W=D.W,H0=D.houses.map(h=>box(h[0]/10,h[1]/10)?terrainH(h[0]/10,h[1]/10):null);
  // lanes drawn from modern streets stop at the walls and at the edge of the training ground
  const R=W.roads,was=[];for(const r of[...R]){if(r.w>8)continue;const P=[];for(let i=0;i<r.p.length;i+=2)P.push([r.p[i],r.p[i+1]]);
    const Q=[P[0]];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]),n=Math.max(1,Math.ceil(l/2));for(let k=1;k<=n;k++)Q.push([lerp(P[i-1][0],P[i][0],k/n),lerp(P[i-1][1],P[i][1],k/n),k===n])}
    if(!Q.some(q=>box(...q)))continue;const bad=Q.map(q=>!!inPlot(q[0],q[1],r.w/2+.8));if(!bad.includes(true))continue;const run=[];let c=null;Q.forEach((q,i)=>{if(bad[i]){c=null;return}if(!c)run.push(c=[]);c.push(q)});let o=null;Q.forEach((q,i)=>{if(!bad[i]){if(o)o.push(q);o=null;return}if(!o)was.push(o=[Q[Math.max(0,i-1)]]);o.push(q)});
    const keep=run.map(L=>L.filter((q,i)=>i===0||i===L.length-1||q[2]||q.length<3).map(q=>[q[0],q[1]])).filter(L=>L.length>1&&Math.hypot(L[0][0]-L.at(-1)[0],L[0][1]-L.at(-1)[1])>9).sort((a,b)=>b.length-a.length);r.p=keep.length?keep[0].flat():[P[0][0],P[0][1],P[0][0]+.5,P[0][1]];for(const L of keep.slice(1))R.push({...r,p:L.flat()})}
  for(const[P,w]of LANE)R.push({n:'',w,c:3,p:P.flat()});
  const open=D.open;D.open=(x,z)=>open?.(x,z)||box(x,z)&&(onLane(x,z,.4)||!!inPlot(x,z,1));
  // level ground
  pad(...at('y',0,0),84,84,0,()=>44.9,6);pad(...at('j',0,0),52,60,0,()=>45.3,4);pad(...at('c',0,0),120,72,0,levC,5);pad(...at('n',0,0),60,40,0,()=>43.2,4);pad(...at('s',0,0),68,40,0,(a,b)=>50.2+b*.03,5);pad(...at('w',0,0),30,26,0,()=>47.6,5);
  pad(...at('a',0,0),50,39,0,()=>42.85,4);pad(...at('d',0,0),44,38,0,()=>47.1,4);pad(...at('o',0,0),24,20,0,(a,b)=>43.1+b*.032+a*.02,3);pad(...at('g',0,0),24,18,0,()=>253.5,7);pad(...at('k',0,0),30,26,0,()=>90.4,14);
  // the upper slopes of Namsan were protected pine wood: no houses there but one hut near the beacons
  const wood=[];let hut=null,hd=1e9;D.houses.forEach(h=>{const x=h[0]/10,z=h[1]/10,d=Math.hypot(x-397,z-1975);if(h[3]<2&&d<hd&&d<140&&!inPlot(x,z,8)){hd=d;hut=h}});
  D.houses.forEach(h=>{const x=h[0]/10,z=h[1]/10;if(h===hut||x<-900||x>1700||z<1250||z>2400||terrainH(x,z)<104)return;wood.push([x,z]);h[0]=9e5;h[1]=9e5});
  D.houses.forEach((h,i)=>{if(H0[i]===null||h[0]>8e5)return;h[4]+=Math.round((terrainH(h[0]/10,h[1]/10)-H0[i])*100)});
  {const[x,z]=at('c',brook(11),11);W.bridges.push({x,z,r:-.1635,L:6.4,W:2.2,y:terrainH(x,z)-.05,n:'',dp:1.5})}
  for(const[id,f,a,b,t]of[['namhak','a',0,6,'Namhak, the South School, one of the Four Schools of the capital. By 1800 little teaching is left.'],['guksadang','g',0,0,'The shrine of Mongmyeok, the god of Namsan, whom King Taejo made a great lord in 1395. Officials pray for rain here, shamans for everything else. In 1925 the shrine had to leave the mountain for Inwangsan.']]){const p=W.places.find(p=>p.id===id);if(!p)continue;[p.x,p.z]=at(f,a,b);if(t)p.t=t}
  for(const o of[{id:'yeonghui',f:'y',a:0,b:-4,ko:'영희전',hj:'永禧殿',en:'Yeonghuijeon, the hall of royal portraits',cat:'shrine',c:'S',t:'Portraits of five kings are kept here, each in a room of its own: Taejo, Sejo, Wonjong, Sukjong and Yeongjo. Six times a year rites are held before them.'},
    {id:'jeogyeong',f:'j',a:0,b:-4,ko:'저경궁',hj:'儲慶宮',en:'Jeogyeonggung, the shrine of Lady Kim',cat:'shrine',c:'D',t:'Shrine of Lady Kim Inbin, mother of Prince Jeongwon, from whom all later kings descend. The house was the prince’s own; his son grew up in it and became King Injo.'},
    {id:'nambyeolyeong',f:'c',a:8,b:0,ko:'남별영',hj:'南別營',en:'Nambyeolyeong, the Royal Guards’ South Branch',cat:'fort',c:'S',t:'Branch camp of the Geumwiyeong army, 139 bays, built in 1730. The stream of Pil-dong runs through it, and over the stream stands the pavilion Cheonugak, where the city comes to escape the heat.'},
    {id:'dasan',f:'d',a:-6,b:4,ko:'정약용의 집',hj:'竹欄',en:'The garden of Jeong Yak-yong',cat:'civic',c:'D',t:'Half of the yard belongs to flower pots behind a rail of bamboo. The scholar wrote down every one of them. The quarter is known, the exact place is not.'},
    {id:'heosaeng',f:'o',a:0,b:0,ko:'허생의 집',hj:'許生',en:'The cottage of Heosaeng',cat:'civic',c:'D',t:'A house out of a tale. Park Ji-won wrote in 1780 of a poor scholar under Namsan, who read for seven years while the rain came through the roof.'},
    {id:'waejang',f:'k',a:0,b:0,ko:'예장동 씨름판',hj:'倭場',en:'The wrestling ground of Yejang',cat:'civic',c:'D',t:'At the Dano feast, on the fifth day of the fifth month, the young men of the city wrestle on this level place under Namsan.'}])if(!W.places.some(p=>p.id===o.id)){const[x,z]=at(o.f,o.a,o.b),{f,a,b,...p}=o;W.places.push({...p,x,z})}
  const px=(c,L,w)=>{c.lineWidth=w/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.globalCompositeOperation='multiply';c.strokeStyle='rgb(30,255,255)';was.forEach(o=>px(c,o,6.4));c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,60,0,.85)';LANE.forEach(([P,w])=>px(c,P,w));
    for(const[op,st,R]of[['multiply','rgb(255,0,255)',17],['lighten','rgb(0,0,205)',15]]){c.globalCompositeOperation=op;c.fillStyle=st;c.beginPath();for(const[x,z]of wood){const u=(x-W.x0)/2,v=(z-W.z0)/2;c.moveTo(u+R/2,v);c.arc(u,v,R/2,0,2*PI)}c.fill()}c.globalCompositeOperation='source-over';
    for(const f in F){c.fillStyle=f==='k'?'rgba(255,60,0,.85)':f==='d'||f==='o'||f==='g'?'rgba(255,60,0,.55)':'rgba(255,60,0,.7)';c.beginPath();const o=F[f],m=PLOT[f].reduce((s,q)=>[s[0]+q[0]/PLOT[f].length,s[1]+q[1]/PLOT[f].length],[0,0]);PLOT[f].forEach((q,i)=>{const l=Math.hypot(q[0]-m[0],q[1]-m[1]),t=1-2.4/l,[x,z]=o.to(m[0]+(q[0]-m[0])*t,m[1]+(q[1]-m[1])*t);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}
    c.restore()}}
// the simple buildings and walls of the earlier version
export const oldNn=o=>/^(남학|국사당)/.test(o.name||'');
export const oldNw=(x,z)=>x>960&&x<1050&&z>985&&z<1056||box(x,z)&&!!inPlot(x,z,3)||Math.hypot(x-432,z-2064)<20;
// models taken over from the older areas
const OF={};for(const[p,l]of[['L_','eg ig ia jsc hdc ajs og hma v10 v5 v2 lou lob lof'],['B_','anl srs fnc'],['I_','mrh slp cmd gto ogg sta bar smh nca awn flg arm tgt mag wel ra rb rc rh rf gw prv w10 w5 w2 wep']])for(const k of l.split(' '))OF[k]=p;
export const full=k=>(OF[k]||'Na_')+k;
// ---- what stands where
export function plan(){const P=[],Q={S:0,E:PI/2,N:PI,W:-PI/2};let f='y';const T4=r=>'abcd'[Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4];
  // d: facing, a letter or an angle. y: height above the ground, Y: height itself
  const a=(k,x,z,d='S',o={})=>{const[u,v]=at(f,x,z),r=F[f].r+(Q[d]??d);P.push({k,x:u,z:v,r,t:T4(r),y:(o.Y??terrainH(u,v))+.02+(o.y||0),o:o.o,f:o.f?.map(full),pl:f})};
  // a wall from one point to another in lengths of 10, 5 and 2.5 m; gaps [distance, half width] stay open
  const run=(x0,z0,x1,z1,k='w',gaps=[])=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L;let r=Math.atan2(-uz,ux);if((k==='v'?'ad':'cd').includes(T4(F[f].r+r)))r+=PI;
    let s=0;for(const[g,h]of[...gaps,[L,0]]){const e=g-h,D=e-s;if(D>.5){const q=[];let l=D;while(l>.3){const n=l>9.6?10:l>4.8?5:2.5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=s+Math.min(D-n/2+.02,t+n/2);t+=n-o;a(k+(n===2.5?2:n),x0+ux*m,z0+uz*m,r)}}s=g+h}};
  // a row of ranges between two points; right: they open to the right of the way along it. Ends: gable (1), partition (0), nothing (2)
  const two=/^(lou|lob)$/,len=k=>k==='rh'?4.8:7.2;
  const line=(x,z,ux,uz,right,ks,e0=1,e1=1,o={})=>{const nx=right?-uz:uz,nz=right?ux:-ux,d=Math.atan2(nx,nz),lf=two.test(ks[0])?'lof':'rf',fw=Math.atan2(-uz,ux),bw=fw+PI;if(e0===1)a(lf,x,z,bw,o);else if(e0===0&&right===false)a('gw',x,z,bw,o);let t=0;for(const k of ks){const l=len(k);a(k,x+ux*(t+l/2),z+uz*(t+l/2),d,o);t+=l}if(e1===1)a(two.test(ks[ks.length-1])?'lof':'rf',x+ux*t,z+uz*t,fw,o);else if(e1===0&&right)a('gw',x+ux*t,z+uz*t,fw,o);return[x+ux*t,z+uz*t]};
  const row=(x,z,dx,dz,d,ks,e0=1,e1=1,o)=>line(x,z,dx,dz,Math.abs(Math.sin(Q[d])*-dz+Math.cos(Q[d])*dx-1)<.01,ks,e0,e1,o);
  // ---- Yeonghuijeon: a red arrow gate, the outer gate between ranges, the walled inner court with the portrait hall
  f='y';a('hsg',0,38.4,'S');a('hma',-6.4,37,'E');a('eg',0,29.6,'S');row(6.6,28,1,0,'N',['ra','rb','sta','rc'],0);row(-6.6,28,-1,0,'N',['rb','ra','sta','rh'],0);
  run(35.4,30.4,41.4,30.4,'v');run(-33,30.4,-41.4,30.4,'v');for(const s of[1,-1])run(s*41.4,30.4,s*41.4,-41.4,'v');run(41.4,-41.4,-41.4,-41.4,'v');
  a('ig',0,8,'S',{y:-1.2});for(const s of[1,-1]){run(s*5,8,s*23,8,'v');run(s*23,8,s*23,-34,'v',[[s>0?22:20,1.9]])}run(23,-34,-23,-34,'v');a('og',-23,-12,'E');a('og',23,-14,'E');
  a('yhj',0,-17.4,'S',{o:'영희전'});a('ia',-17,1.4,'E',{o:'영희전 재실'});a('jsc',-32.4,-22,'E',{o:'영희전 전사청'});a('hdc',32.4,-20,'W',{o:'영희전 향대청'});a('ajs',-25,17.4,'S',{o:'영희전 안향청'});a('smh',25,18,'S');a('wel',-33,-2,'S');a('prv',38.6,23,'N');row(34,-36.6,-1,0,'S',['ra','rb']);row(-34,-36.6,1,0,'S',['rc']);
  // ---- Jeogyeonggung
  f='j';a('eg',0,27.6,'S',{f:['bj'],o:'저경궁'});row(6.6,26,1,0,'N',['ra','rh'],0);row(-6.6,26,-1,0,'N',['rb','rh'],0);for(const s of[1,-1]){run(s*18.6,28.4,s*25.4,28.4,'v');run(s*25.4,28.4,s*25.4,-29.4,'v')}run(25.4,-29.4,-25.4,-29.4,'v');
  a('ig',0,3,'S',{y:-1.2});for(const s of[1,-1]){run(s*5,3,s*13.6,3,'v');run(s*13.6,3,s*13.6,-26,'v',[[11,1.9]]);a('og',s*13.6,-8,'E')}run(13.6,-26,-13.6,-26,'v');a('jgh',0,-16.4,'S',{o:'저경궁 정당'});a('jsc',-19.8,-15,'E');a('hdc',19.8,-13.6,'W');a('smh',-17,16,'S');a('wel',17,14,'S');
  // ---- the South Branch: barracks along the road, hall and drill ground, granaries on the east side; across the stream a garden with a gate to the powder magazine
  f='c';a('gto',12,32.8,'S',{f:['bn'],o:'남별영'});row(14.1,32.8,1,0,'N',['ra','sta','sta','rc','bar','rh'],0);row(9.9,32.8,-1,0,'N',['rb','bar','bar','bar','rh'],0);run(54.4,35.4,59.4,35.4);run(-23.4,35.4,-59.4,35.4,'w',[[18.65,2.75]]);a('wtg',brook(35.4),35.4,'S');
  run(59.4,35.4,59.4,-35.4);run(59.4,-35.4,-59.4,-35.4,'w',[[89.8,2.75]]);a('wtg',brook(-35.4),-35.4,'S');run(-59.4,-35.4,-59.4,35.4,'w',[[25.4,1.9]]);a('ogg',-59.4,-10,'E');
  a('cmd',14,-18,'S',{o:'남별영 대청'});a('nca',38,-18,'S');a('smh',-10,-19,'S');a('arm',2.4,-7,'S');a('flg',9.4,-6.6,'S');a('flg',18.6,-6.6,'S');a('awn',30,0,'S');row(-22,-31.6,1,0,'S',['bar','bar','rh']);row(55.8,-32,0,1,'W',['lou','lob','lob','lou','lob','lou']);a('tgt',50.6,17,'W');a('tgt',50.6,23,'W');a('wel',-15,17,'S');a('wel',28,-9,'S');a('prv',-20,24.6,'E');
  a('chg',brook(-13),-13,-.1635,{o:'천우각'});row(-55.8,26,0,-1,'E',['rb','ra','rh']);
  // the stores: a house of two floors' height on every side of the yard
  f='n';a('gto',0,16.8,'S',{f:['bt'],o:'하남창'});row(2.1,16.8,1,0,'N',['lou','lob','lou'],0);row(-2.1,16.8,-1,0,'N',['ra','lob','lou'],0);run(23.6,19.4,29.4,19.4);run(-23.6,19.4,-29.4,19.4);for(const s of[1,-1])run(s*29.4,19.4,s*29.4,-19.4);run(29.4,-19.4,-29.4,-19.4);row(-18,-15.6,1,0,'S',['lou','lob','lob','lob','lou']);row(-25.8,9,0,-1,'E',['lou','lob','lou']);row(25.8,-12.6,0,1,'W',['lou','lob','lou']);a('smh',-9,-3,'S');a('wel',10,4,'S');
  f='s';a('gto',0,-16.8,'N',{f:['bs'],o:'남창'});row(-2.1,-16.8,-1,0,'S',['ra','lob','lob','lou'],0);row(2.1,-16.8,1,0,'S',['lou','lob','lob','lou'],0);for(const s of[1,-1]){run(s*30.8,-19.4,s*33.4,-19.4);run(s*33.4,-19.4,s*33.4,19.4)}run(33.4,19.4,-33.4,19.4);row(-21.6,15.6,1,0,'N',['lou','lob','lob','lob','lob','lou']);row(-29.8,9,0,-1,'E',['lou','lob']);row(29.8,-5.4,0,1,'W',['lob','lou']);a('smh',7,1,'S');a('wel',-10,3,'S');
  f='w';run(14.4,-12.4,14.4,12.4,'w',[[16.4,1.9]]);a('ogg',14.4,4,'E');run(14.4,12.4,-14.4,12.4);run(-14.4,12.4,-14.4,-12.4);run(-14.4,-12.4,14.4,-12.4);row(-11,-7.4,1,0,'S',['mag','mag']);row(-11,8,1,0,'N',['mag','mag']);
  // ---- the South School, like the other schools: lecture hall between two dormitories
  f='a';a('gto',0,15.9,'S',{f:['bk'],o:'남학'});row(2.1,15.9,1,0,'N',['ra','rb'],0);row(-2.1,15.9,-1,0,'N',['rh','rc'],0);run(16.6,18.6,24.4,18.6);run(-14.2,18.6,-24.4,18.6);for(const s of[1,-1])run(s*24.4,18.6,s*24.4,-18.9);run(24.4,-18.9,-24.4,-18.9);a('mrh',0,-8,'S',{o:'남학 명륜당'});row(-19.4,8.6,0,-1,'E',['slp','slp']);row(19.4,-5.8,0,1,'W',['slp','slp']);row(-22,-15.2,1,0,'S',['rh']);a('wel',14,-14,'S');
  // ---- the house of Jeong Yak-yong: study on the left with the garden before it, the women's house behind a wall on the right
  f='d';a('gto',-8,15.6,'S');row(-5.9,15.6,1,0,'N',['rb','sta','rh'],0);row(-10.1,15.6,-1,0,'N',['ra'],0);run(13,18.2,21.4,18.2);run(-17,18.2,-21.4,18.2);for(const s of[1,-1])run(s*21.4,18.2,s*21.4,-18.4);run(21.4,-18.4,-21.4,-18.4);
  a('srs',-11.4,-5,'S',{o:'정약용의 사랑채'});a('jkr',-14.4,5.2,'S');a('anl',11,-13,'S',{o:'정약용의 안채'});run(.8,-18.4,.8,2.6);run(.8,2.6,21.4,2.6,'w',[[5,1.9]]);a('ogg',5.8,2.6,'S');a('wel',17,8.4,'S');
  // ---- the scholar Heo: brushwood fence, the gate looks at an old ginkgo beside the well
  f='o';a('heo',-3,-4,'S',{o:'허생의 집'});a('smn',0,9.4,'S');const fen=(x0,z0,x1,z1,n)=>{for(let i=0;i<n;i++)a('fnc',x0+(x1-x0)*(i+.5)/n,z0+(z1-z0)*(i+.5)/n,x0===x1?'E':'S')};fen(-11,9.4,-1,9.4,2);fen(1,9.4,11,9.4,2);fen(-11,-9.4,-11,9.4,4);fen(11,-9.4,11,9.4,4);fen(-11,-9.4,11,-9.4,5);a('wel',9,17,'S');
  // ---- the mountain shrine and its cairn; the ring
  f='g';a('gsd',-2,-2,'S',{o:'국사당'});a('stb',7.6,6,-.3);f='k';a('srg',0,0,'S');
  return P}
