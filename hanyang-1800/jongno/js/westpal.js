// Gyeonghuigung, the western palace, about 1800: levels, the stream behind the main gate, ways, lanes and where everything stands.
import {D,pad,terrainH,clamp,sst,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frame of the palace: origin in the middle of the throne hall, first axis to the east, second to the south; the main gate has a frame of its own
export const G=fr(-1318.12,-158.72,.5585),M=fr(-1076.4,44.4,.1745);
export const at=(a,b)=>G.to(a,b),of=(x,z)=>G.of(x,z),ma=(a,b)=>of(...M.to(a,b));
export const L={c:53,g:51.55,f:50.75,j:55,t:55.2,s:55.95,k:52.1,r:51.3,h:50.6,b:49.8,l:49.9,m:51.3,d:53.3};
export const BR=ma(-36,0);
// the stream: rises from the drains of the eastern courts, runs under the bridge and leaves below the south wall
export const WS=[[134,60,1.8],[128,110,2],[112,160,2.4],[96,200,2.8],[78,245,3.2],[...ma(-36,-18.5),3.6],[...ma(-36,-7),4],[...ma(-36,7),4],[...ma(-35.4,18),3.6],[...ma(-34,28.4),3.2]];
const LANE=[[[27,61.5],[33,64],[40,75],[54,80],[70.6,79],[70.6,73]],[[40,75],[39,48],[38,20],[47,15.5]],[[38,20],[66,20],[92,20],[93,54],[126,55],[145,50],[145,46]],[[81.6,20],[81.6,18]],[[38,20],[31,8],[31,-13],[31,-18],[35.6,-30],[35.6,-56],[41,-60],[60,-60],[64.4,-55],[66,-39.5],[92,-39.3],[120,-39.3],[120,-42]],[[60,-60],[62,-92],[60,-113]],[[62,-92],[92,-104],[111,-130]],[[40,75],[41,100],[41,138],[62,138.5],[62,136]],[[3,138],[22,138.4],[41,138]],[[-27,61.5],[-32,56],[-32,6],[-35,-6],[-48,-9],[-50,-12.6]],[[-32,56],[-33,112],[-22,121],[-4,122]],[[-6,-22],[-1,-20.6]],[[97,196],[86,182],[62,186],[44,184.5],[3,184]],[[99,205],[150,196],[190,150],[210,96],[214,90]]];
// small bridges over the stream: place, direction walked, width
const SB=[[97,197.4,86,190,2.4]];
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const water=(a,b,e=0)=>{for(let i=1;i<WS.length;i++){const w=Math.max(WS[i][2],WS[i-1][2])/2;if(dl([WS[i-1],WS[i]],a,b)<w+e)return true}return false};
export const onLane=(a,b,e=0)=>LANE.some(P=>dl(P,a,b)<1.7+e)||Math.abs(a)<2.4+e&&b>117&&b<264||dl([ma(-105,0),ma(8,0)],a,b)<2.4+e;
// paved or swept yards [a0,b0,a1,b1]
export const YARD=[[-26,-21,26,117],[-24,-62.5,12,-29],[-64,-60,-36,-14],[61,-36,131,18],[35,-14,60,12.4],[45.5,22,88.6,74],[48.2,88,82.4,136],[131,-22,187,53],[100,-88,140,-42],[12,-56,60,-15.6]];
// offices and stores: a courtyard each [a0,b0,a1,b1,level]
export const OFF=[[-74,126,-14,164,49.9],[-70,176,-14,212,49.5],[14,146,68,180,49.5],[14,194,62,230,48.9],[-84,8,-38,50,54.0],[-86,64,-40,102,52.7],[196,46,244,88,48.6],[196,-34,244,8,49.0]];
export const inYard=(a,b,e=0)=>YARD.some(([p,q,r,s])=>a>p-e&&a<r+e&&b>q-e&&b<s+e)||OFF.some(([p,q,r,s])=>a>p-e&&a<r+e&&b>q-e&&b<s+e);
// the outer wall
export const RING=[[-5.6,-300.6],[221.5,-198],[302.2,22.6],[131.4,295.9],[100.2,293.5],[94.6,307.3],[108.6,332.4],[108.1,333.2],[-72.6,272.7],[-177.9,141.5],[-205.1,-98.1],[-153.7,-196.9],[-5.6,-300.6]];
export const inWall=(a,b)=>{let c=false;for(let i=0,j=RING.length-1;i<RING.length;j=i++){const[p,q]=RING[i],[r,s]=RING[j];if((q>b)!==(s>b)&&a<(r-p)*(b-q)/(s-q)+p)c=!c}return c};
export const toWall=(a,b)=>dl(RING,a,b);
export const inZone=(x,z,e=0)=>{const[a,b]=of(x,z);if(a<-206-e||a>303+e||b<-301-e||b>334+e)return false;return inWall(a,b)||e>0&&toWall(a,b)<e};
// the plain inner walls of the earlier version
export const oldGh=(k,x,z)=>{const[a,b]=of(x,z);return inWall(a,b)&&toWall(a,b)>6};
export function westpal(){const W=D.W,p=(a0,b0,a1,b1,y,m)=>{const cb=(b0+b1)/2,ca=(a0+a1)/2;pad(...G.to(ca,cb),a1-a0,b1-b0,G.r,typeof y==='function'?(a,b)=>y(a+ca,b+cb):y,m)};
  // from the hill downward: rock and portrait hall, king's hall, garden, halls of residence, offices
  p(-61,-58,-43,-47.6,L.s,5);p(-64,-47,-36,-12,L.t,6);p(-24,-62.5,12,-25.4,L.j,5);p(12,-56,60,-15,L.d,6);p(103,-86,137,-43,L.m,7);
  p(131,-22,187,53,L.l,7);p(46,24,88.6,74,L.h,7);p(62,-31,131,19.4,L.r,3);p(35,-14,60.4,16.4,L.k,3.4);p(49,90,82,136,L.b,7);
  p(55,-124,65,-116,54.2,4);p(106,-140,118,-130,52.7,5);
  for(const[a0,b0,a1,b1,y]of OFF)p(a0+1,b0+1,a1-1,b1-1,y,8);
  // throne court and the forecourt one step lower
  p(-26,56,26,118,(a,b)=>lerp(L.g,L.f,clamp((b-60)/50,0,1)),7);p(-25.6,-20.6,25.6,57.6,(a,b)=>lerp(L.c,L.g,clamp((b-55)/1.6,0,1)),4);
  {const y0=terrainH(...M.to(0,8)),q=(a,b,w,d,y,m)=>pad(...M.to(a,b),w,d,M.r,y,m);q(-18,0,24,9,y0,6);q(0,0,10,18,y0,5)}
  // the stream
  const mk=(P,nm,d0,d1)=>{const q=[],p=[],w=[],g=[],dd=[];for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],k=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/4));for(let j=0;j<k;j++)q.push(a.map((v,c)=>lerp(v,b[c],j/k)))}q.push(P.at(-1));
    for(let t=0;t<3;t++)for(let i=1;i<q.length-1;i++)for(const c of[0,1])q[i][c]=q[i][c]*.5+(q[i-1][c]+q[i+1][c])*.25;
    let y=1e9;q.forEach(([a,b,v],i)=>{const e=Math.min(1,i/4,(q.length-1-i)/4)*Math.min(1,Math.max(0,(Math.hypot(a-BR[0],b-BR[1])-10)/10)),o=e*(.7*Math.sin(i*.83)+.35*Math.sin(i*1.9+1)),u=G.to(a+o,b+o*.35),t=terrainH(...u)-.05,d=lerp(d0,d1,Math.min(1,i/q.length*1.15));y=Math.min(y-.006,t-d);p.push(...u);w.push(v+.25*Math.sin(i*1.3)*e);g.push(t);dd.push(Math.max(.4,t-y+.1))});
    W.streams.push({n:nm,nat:1,cor:null,d:d0,dd,p,w,g});return{p,w}};
  const A=mk(WS,'금천 禁川',.8,1.75);
  for(const P of LANE)W.roads.push({n:'',w:2.6,c:4,p:P.flatMap(p=>G.to(...p))});
  for(const[a,b,c,d,w]of SB){const[x,z]=G.to(a,b),[u,v]=G.to(c,d),r=Math.atan2(-(v-z),u-x);W.bridges.push({n:'',x,z,r,W:w,L:4.8,y:terrainH(x,z)+.02})}
  const px=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep,dig=D.dig;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.8)';for(const P of LANE)px(c,P.map(p=>G.to(...p)),3.4);c.strokeStyle='rgba(255,60,0,.9)';px(c,[[0,118],[0,262]].map(p=>G.to(...p)),9);px(c,[[-104,0],[14,0]].map(p=>M.to(...p)),9);
    c.fillStyle='rgba(255,60,0,.75)';for(const[a,b,d,e]of[...OFF,...YARD.slice(0,9)]){c.beginPath();[[a+3,b+3],[d-3,b+3],[d-3,e-3],[a+3,e-3]].forEach((q,i)=>{const[x,z]=G.to(...q);c[i?'lineTo':'moveTo']((x-W.x0)/2,(z-W.z0)/2)});c.fill()}c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.strokeStyle='rgb(0,255,0)';c.globalCompositeOperation='lighter';c.lineCap='butt';for(const{p,w}of[A])for(let i=2;i<w.length;i++){const q=(j,t)=>[p[j*2]+(p[i*2]-p[i*2-2])*t,p[j*2+1]+(p[i*2+1]-p[i*2-1])*t];px(c,[q(i-1,-.12),q(i,.12)],w[i]/2+w[i-1]/2+2.1)}c.restore()};
  (D.digs||(D.digs=[])).push([-1700,-600])}
// what stands where
export function plan(){const P=[],Q_={S:0,E:PI/2,N:PI,W:-PI/2},TG={S:'a',E:'b',N:'c',W:'d'},h=(a,b)=>terrainH(...G.to(a,b));
  const a=(k,x,z,f,y,o,b,t)=>{const[u,v]=G.to(x,z);P.push({k,x:u,z:v,r:G.r+Q_[f],t:t||TG[f],y:y??h(x,z)+.02,o,f:b?[b]:null})};
  const run=(x0,z0,x1,z1,yy)=>{const D_=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=D_;if(l<.6)return;while(l>.3){const n=l>7.5?10:l>2.5?5:2.5;q.push(n);l-=n}const over=(q.reduce((s,n)=>s+n,0)-D_)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(D_-n/2+.02,t+n/2),x=x0+(x1-x0)*m/D_,z=z0+(z1-z0)*m/D_;t+=n-over;a('w'+(n===2.5?2:n),x,z,ew?'S':'E',yy??h(x,z)+.02,null,null,ew?'a':'b')}};
  const c=(k,x,z,r,t,y,o)=>{const[u,v]=M.to(x,z);P.push({k,x:u,z:v,r:M.r+r,t,y:y??terrainH(u,v)+.02,o})};
  // main gate, bridge over the forbidden stream, the way in
  c('hhm',0,0,PI/2,'e',null,'흥화문');c('gcg',-36,0,PI/2,'e');c('cul',-34,29,0,'f',terrainH(...M.to(-34,27))+.1);c('hma',9.6,8.6,PI/2,'e');for(const s of[-1,1])c('hc',-14,s*13.4,s<0?0:PI,s<0?'f':'g');
  // forecourt: Geonmyeongmun and its galleries, stepping down with the ground
  a('gmm',0,113.2,'S',L.f,'건명문');a('ge',-13.4,113.2,'N',L.f);for(const s of[-1,1])a('w2',s*6.2,113.2,'S',L.f);a('gf',13.4,113.2,'N',L.f);
  for(const s of[-1,1])for(let i=0;i<4;i++){const z=71.1+12.95*i;a(s<0?(i?i===3?'ge':'gb':'gf'):(i?i===3?'gf':'ga':'ge'),s*22.4,z,s<0?'E':'W',h(s*18,z)+.02)}
  for(const s of[-1,1]){a('mun',s*22.4,61.3,'E',L.g);a('w2',s*22.4,58.7,'E',L.g,null,null,'b');a('w2',s*22.4,63.9,'E',L.g,null,null,'b')}
  // throne court
  a('sjm',0,55.2,'S',L.g,'숭정문');a('ge',-12.2,55.2,'N',L.c);a('gf',12.2,55.2,'N',L.c);a('sjj',0,0,'S',L.c,'숭정전');
  a('ga',-12.95,-17,'S',L.c);a('go',0,-17,'S',L.c);a('gb',12.95,-17,'S',L.c);
  for(const s of[-1,1])for(let i=0;i<6;i++)a(s<0?['gf','ga','gb','go','ga','ge'][i]:['ge','gb','go','ga','gb','gf'][i],s*22.4,-13.27+12.95*i,s<0?'E':'W',L.c);
  // the king's hall on its terrace
  a('rst',-6,-25.2,'S',L.c);for(const x of[-16,4])a('rsw',x,-25.2,'S',L.c);a('jjm',-6,-30,'S',L.j,'자정문');run(-10.1,-30,-24,-30,L.j);run(-1.9,-30,12,-30,L.j);a('jjj',-6,-50,'S',L.j-.06,'자정전');
  for(const s of[-1,1]){const x=-6+s*14.6;for(const z of[-39.4,-51.8])a('ha',x,z,s<0?'E':'W',L.j);run(x,-33.2,x,-30.2,L.j);run(x,-58,x,-62.3,L.j)}run(-20.6,-62.3,8.6,-62.3,L.j);
  // Taeryeongjeon with the portrait, and the lucky rock behind it
  a('mun',-50,-14,'S',L.t,null,'b_tr');run(-64,-14,-51.5,-14,L.t);run(-48.5,-14,-36,-14,L.t);for(const x of[-64,-36]){run(x,-14,x,-46,L.t);run(x,-46,x,-60)}run(-64,-60,-36,-60);a('trj',-50,-36,'S',L.t,'태령전','b_tn');a('sam',-52,-52.3,'S',L.s);
  // small houses beside the king's hall: Samulheon and Deogyudang
  a('sml',26,-42,'S',L.d,null,'b_sm');a('sml',49,-33,'S',L.d,null,'b_dy');run(14,-56,34.1,-56);a('mun',35.6,-56,'S',L.d);run(37.1,-56,60.6,-56);run(14,-56,14,-20.9,L.d);run(26.3,-15.6,29.4,-15.6);a('mun',31,-15.6,'S');run(32.6,-15.6,60.6,-15.6);run(60.6,-56,60.6,-15.6);run(39.4,-26,39.4,-15.8,L.d);run(39.4,-56,39.4,-31.5,L.d);
  // Jipgyeongdang
  a('trj',47,-4.6,'S',L.k,'집경당','b_jk');run(34.8,-13.8,34.8,12.4,L.k);run(34.8,12.4,45.5,12.4,L.k);a('mun',47,12.4,'S',L.k);run(48.5,12.4,60.6,12.4,L.k);run(60.6,-15.4,60.6,12.2,L.k);
  // the king's and the queen's hall side by side, a planted slope behind each, a small pond and a bamboo pavilion
  a('hsj',81.6,-17.3,'S',L.r,'회상전');a('ybj',113,-17.3,'S',L.r,'융복전','b_yb');for(const x of[74.6,88.6,106,120])a('bed',x,-29.6,'S',L.r);a('jjp',96,-3,'S',L.r);a('jjt',100.8,-2.4,'S',L.r);
  run(61,-36,130.8,-36);run(61,-36,61,-15.4);run(61,-15.4,61,14.6);
  a('ha',67.7,14.8,'N',L.r);a('ho',78.6,14.8,'N',L.r);a('ha',89.5,14.8,'N',L.r);a('ha',102.1,14.8,'N',L.r);a('ho',113,14.8,'N',L.r);a('ha',123.9,14.8,'N',L.r);run(130.8,-36,130.8,-22);
  // Jangnakjeon: the queen dowager's court with its square pond and two towers
  a('ybj',158,-9.4,'S',L.l,'장락전','b_jl');a('jlp',158,14,'S',L.l);a('ybr',144.4,14,'S',L.l,null,'b_yr');a('ybr',171.6,14,'S',L.l,null,'b_bs');a('sml',158,48.2,'N',L.l,null,'b_ej');
  for(const s of[-1,1]){const x=158+s*24.1;for(let i=0;i<5;i++)a('ha',x,-14.8+i*12.5,s<0?'E':'W',L.l);run(x,-21.2,x,-24,L.l)}run(133.9,-24,182.1,-24,L.l);run(137.1,44,143.4,44,L.l);a('mun',145,44,'S',L.l);run(146.6,44,151,44,L.l);run(165,44,178.9,44,L.l);
  // Heungjeongdang, where the king met his lecturers; Jonhyeongak in the gallery before it
  a('hjd',70.6,41.4,'S',L.h,'흥정당');a('jhg',58.6,70.3,'S',L.h);a('mun',70.6,69,'S',L.h,null,'b_sy');run(65,69,69.1,69,L.h);run(72.1,69,85.3,69,L.h);for(const s of[-1,1]){const x=67+s*18.4;for(const z of[32,44.5,57])a('ha',x,z,s<0?'E':'W',L.h);run(x,63.2,x,69,L.h);run(x,25.8,x,22.6)}run(48.6,69,52.2,69,L.h);run(48.6,22.6,85.4,22.6);
  // Gyeonghyeondang, the banquet hall
  a('jgd',62,104,'S',L.b,'경현당');run(48.3,90,48.3,134.6,L.b);run(48.3,90,79,90,L.b);for(let i=0;i<3;i++)a('ha',79,97+i*12.5,'W',L.b);run(79,128.4,79,134.6,L.b);a('ho',62,133,'N',L.b);run(48.3,134.6,57.2,134.6,L.b);run(66.8,134.6,79,134.6,L.b);
  // Gwangmyeongjeon, for weddings and feasts
  a('gmj',120,-72,'S',L.m,'광명전');for(const s of[-1,1]){const x=120+s*18.6;for(let i=0;i<3;i++)a('ha',x,-77+i*12.5,s<0?'E':'W',L.m);run(x,-83.4,x,-87.6,L.m)}run(101.4,-87.6,138.6,-87.6,L.m);a('ha',109.2,-46,'N',L.m);a('ho',120,-46,'N',L.m);a('ha',130.8,-46,'N',L.m);
  // garden pavilions on the hill
  a('yct',112,-135,'S');a('cht',60,-120,'S');
  // offices, kitchens and stores: a guess
  OFF.forEach(([x0,y0,x1,y1,y],i)=>{const m=(x0+x1)/2,w=x1-x0,big=w>50;run(x0,y0,x1,y0,y);run(x0,y0,x0,y1,y);run(x1,y0,x1,y1,y);run(x0,y1,m-4.9,y1,y);run(m+4.9,y1,x1,y1,y);a('ho',m,y1-1.6,'N',y);
    a('sml',m+(i%2?5:-4),y0+9,'S',y);a('ha',x0+4.4,y0+12,'E',y);a(i%3?'ha':'hc',x1-4.4,y0+(i%3?13:20),'W',y);if(big)a(i%2?'hc':'ha',x0+4.4,y0+25,'E',y);a('hc',m+(i%2?-1:1)*(big?14:14.4),y1-4.6,'N',y);
    if(i===1||i>=4)a('jang',m+(i%2?-8:9),y0+5.4,'S',y);if(i!==2&&i!==6)a('wel',m+(i%2?-7:7),y0+(big?20:21),'S',y)});
  a('wel',88,84,'S');
  return P}
