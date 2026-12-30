// Seonggyungwan, the national academy, with the two streams that ran round it, about 1800: levels, water, lanes and where everything stands.
import {D,pad,terrainH,clamp,sst,lerp} from './core.js';
import {fr} from './garden.js';
const PI=Math.PI;
// frame of the academy: origin in the middle of the shrine hall, first axis to the east, second to the south
export const G=fr(1144.31,-1717.02,.2094);
export const at=(a,b)=>G.to(a,b),of=(x,z)=>G.of(x,z);
// levels: shrine court, school court, hall in the pines
export const L={h:47.2,s:49,p:55.3};
export const PINE=(()=>{const[x,z]=G.to(-84.2,-142.7);return fr(x,z,G.r+.157)})();
export const BR=[3,86.4];// Bansugyo
const east=b=>b<-46?lerp(49.2,48,clamp((b+126)/80,0,1)):lerp(48,46.4,clamp((b+46)/80,0,1));
// the streams: the western one runs on past the bridge, the eastern one joins it
export const WS=[[-60,-214,2.6],[-58,-190,2.6],[-60,-160,2.8],[-58.5,-130,2.8],[-60,-100,3],[-59,-70,3],[-62,-44,3],[-68,-18,3],[-66,10,3],[-68,40,3.2],[-60,64,3.4],[-45,80,3.8],[-26,86,4.4],[-8,86.4,5],[14,86.4,5],[24,88,4.4],[38,96,3.8],[52,108,3.6],[65,124,3.6],[75,144,3.8],[86,164,4],[100,180,4.6],[122,195,5],[150,205,5],[180,212,5],[206,224,5],[236,232,5],[270,246,5],[300,254,5.2],[332,262,5.2],[366,276,5.4],[400,284,5.4],[424,292,5.6],[441.6,300,5.6]];
export const ES=[[86,-214,2.4],[88,-180,2.4],[86,-140,2.6],[89,-100,2.6],[87,-60,2.8],[90,-20,2.8],[88,20,3],[91,60,3],[92,95,3.2],[95,125,3.2],[95,155,3.4],[100,180,3.6]];
// small bridges: place, direction walked, width; the last one carries the road to the north-east gate
const SB=[[-59.2,-118,-88,-118,2.9],[70,137,101,128,2.9],[95,130,101,128,2.9],[88,-40,100,-40,2.9],[89.5,37,100,37,2.9],[131,198,129,208,3],[255,239.4,248,227,3],[360,273.5,366,262,9],[415,289,404,290,3]];
const LANE=[[[96,-203],[96,-160],[95,-119],[97,-60],[98,-17],[97,37],[99,79],[101,98],[104,128]],[[41.5,-48],[47,-40],[47,-6],[43,6],[45,40],[34,70],[8,76]],[[-44.5,-118],[-59,-118],[-67,-122],[-76,-131]],[[78,-40],[88,-40],[97,-40]]];
const dl=(P,x,z)=>{let d=1e9;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],u=P[i][0]-a,v=P[i][1]-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1);d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
export const water=(a,b,e=0)=>{for(const P of[WS,ES])for(let i=1;i<P.length;i++){const w=Math.max(P[i][2],P[i-1][2])/2;if(a>Math.min(P[i][0],P[i-1][0])-w-e&&a<Math.max(P[i][0],P[i-1][0])+w+e&&b>Math.min(P[i][1],P[i-1][1])-w-e&&b<Math.max(P[i][1],P[i-1][1])+w+e&&dl([P[i-1],P[i]],a,b)<w+e)return true}return false};
export const onLane=(a,b,e=0)=>LANE.some(P=>dl(P,a,b)<1.7+e);
// yards [a0,b0,a1,b1]
export const YARD=[[-37,-17,37,59],[-44,-125,40,-17],[41,-126,80,34],[-62,-14,-37,36]];
export const inYard=(a,b,e=0)=>YARD.some(([p,q,r,s])=>a>p-e&&a<r+e&&b>q-e&&b<s+e);
export const byPine=(x,z,e=0)=>{const[a,b]=PINE.of(x,z);return Math.abs(a)<20+e&&b>-9-e&&b<15+e};
export const inZone=(x,z,e=0)=>{const[a,b]=G.of(x,z);return a>-108-e&&a<84+e&&b>-160-e&&b<-122+e||a>-64-e&&a<84+e&&b>-126-e&&b<62+e||a>-40-e&&a<44+e&&b>-20-e&&b<112+e};
// the plain walls of the earlier version
export const oldSg=(k,x,z)=>{const[a,b]=G.of(x,z);return a>-50&&a<48&&b>-134&&b<66};
// earlier houses that make room
export const taken=(x,z,r)=>{const[a,b]=G.of(x,z),e=r*.5;return inYard(a,b,e)||byPine(x,z,e)||a>-16-e&&a<26+e&&b>55&&b<108+e||a>-104-e&&a<-44&&b>-160-e&&b<-106+e};
export function academy(){const W=D.W,n=D.sN,p=(a,b,w,d,y,m)=>pad(...G.to(a,b),w,d,G.r,y,m);
  p(60.5,-46,34,156,(a,b)=>east(b-46),8);p(-50,11,20,48,(a,b)=>lerp(48.4,47.5,clamp((a+6)/16,0,1)),7);
  p(-2,-70.5,82,107,L.s,7);p(0,21,72,74,(a,b)=>lerp(L.s,L.h,clamp((b+38.6)/4,0,1)),7);
  for(const[a,b,w,d,y]of[[56,-49,6,26,east(-49)],[66,-42,6,13,east(-42)],[58,-114,24,16,east(-114)],[55,-84,14,7,east(-84)],[72,-86,5,8,east(-86)],[74,-66,5,15,east(-66)],[57,-12,5,17,east(-12)],[50,20,5,12,46.7],[-50.5,-4,18,8,48.4],[-57,14,5,12,48.4]])p(a,b,w-3,d-3,y,3);
  p(1,72,22,16,(a,b)=>lerp(47.17,45.6,clamp((b+7)/14,0,1)),5);pad(...PINE.to(0,3),32,20,PINE.r,L.p,7);
  // streams
  const R=W.roads,rd=q=>R.find(r=>r.p.length>=4&&q.every((v,i)=>Math.abs(r.p[i]-v)<3)),find=(...L)=>{const q=L.flatMap(p=>G.to(...p));return rd(q)};
  const mk=(P,nm,d0,d1)=>{const q=[],p=[],w=[],g=[],dd=[];for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],k=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/4));for(let j=0;j<k;j++)q.push(a.map((v,c)=>lerp(v,b[c],j/k)))}q.push(P.at(-1));
    // round the corners of the drawn line and let it wander a little
    for(let t=0;t<3;t++)for(let i=1;i<q.length-1;i++)for(const c of[0,1])q[i][c]=q[i][c]*.5+(q[i-1][c]+q[i+1][c])*.25;
    let y=1e9;q.forEach(([a,b,v],i)=>{const e=Math.min(1,i/4,(q.length-1-i)/4),s=nm&&Math.abs(b-BR[1])<3&&Math.abs(a-BR[0])<16?0:1,o=e*s*(.55*Math.sin(i*.83)+.3*Math.sin(i*1.9+1)),u=G.to(a+(Math.abs(b)>210?0:o),b+(Math.abs(b)>210?o:0)),t=terrainH(...u)-.05,d=lerp(d0,d1,i/q.length);y=Math.min(y-.006,t-d);p.push(...u);w.push(v+.3*Math.sin(i*1.3)*e*s);g.push(t);dd.push(Math.max(.4,t-y+.1))});
    if(nm){const n=g.length,e=G.to(441.6,300);let m=null,D=1e9;for(const r of W.streams)if(!r.nat)for(let i=0;i<r.g.length;i++){const l=Math.hypot(r.p[i*2]-e[0],r.p[i*2+1]-e[1]);if(l<D){D=l;m=[r.g[i],r.d]}}for(let i=0;i<8;i++){const t=(1-i/8)**2;dd[n-1-i]=lerp(dd[n-1-i],g[n-1-i]-(m[0]-m[1]-.02),t)}} // comes down to the water of the stream it joins
    W.streams.push({n:nm,nat:1,cor:nm?[[439.35,302.35],[439.35,295.9]].map(q=>[...G.to(...q),G.r,q[1]>299?[-.75,-.75,.95,.75]:[-.75,-.6,.95,.6]]):null,d:d0,dd,p,w,g});return{p,w}};
  const A=mk(WS,'반수 泮水',1.0,1.6),B=mk(ES,'',.9,1.3);
  // lanes: the modern street runs over the covered eastern stream, so the lane goes along its bank instead
  const old=[find([85,-119],[88,-186]),find([89,37],[86,12]),find([101,128],[98,98]),find([-43,78],[-29,94]),find([114,174],[90,183]),find([138,423],[96,310])];
  const set=(r,L)=>{if(r)r.p=L.flatMap(p=>G.to(...p))};set(old[0],LANE[0].slice(0,3).reverse());set(old[1],[[97,37],[98,-17],[97,-60],[95,-119]]);set(old[2],[[104,128],[101,98],[99,79],[97,37]]);set(old[3],[[-29,94],[-36,98]]);set(old[4],[[114,174],[108,176]]);set(old[5],[[138,423],[96,310],[76,259],[60,221],[9,103],[3,92],[3,76],[1,64]]);
  for(const r of R)for(const i of[0,r.p.length-2]){const[a,b]=G.of(r.p[i],r.p[i+1]);if(Math.hypot(a-89,b+17)<2||Math.hypot(a-89,b-37)<2)[r.p[i],r.p[i+1]]=G.to(97,b)}
  for(const P of LANE.slice(1))R.push({n:'',w:2.6,c:4,p:P.flatMap(p=>G.to(...p))});
  for(const[a,b,c,d,w]of SB){const[x,z]=G.to(a,b),[u,v]=G.to(c,d),r=Math.atan2(-(v-z),u-x);W.bridges.push({n:'',x,z,r,W:w,L:w>6?7:4.6,y:terrainH(x,z)+.02})}
  // houses that would stand in the water or on the lanes
  for(const h of D.houses){const x=h[0]/10,z=h[1]/10,[a,b]=G.of(x,z);if(a<-90||a>470||b<-230||b>330)continue;const e=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9][h[3]]*.62;if(water(a,b,e+1)||onLane(a,b,e-.6)){h[0]=9e5;h[1]=9e5}}
  const px=(c,L,wd)=>{c.lineWidth=wd/2;c.beginPath();L.forEach((q,i)=>c[i?'lineTo':'moveTo']((q[0]-W.x0)/2,(q[1]-W.z0)/2));c.stroke()},sweep=D.sweep,dig=D.dig;
  D.sweep=c=>{sweep?.(c);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle='rgba(255,60,0,.8)';for(const P of LANE)px(c,P.map(p=>G.to(...p)),3.6);c.strokeStyle='rgba(255,60,0,.9)';px(c,[[9,103],[3,92],[3,76],[1,64]].map(p=>G.to(...p)),7);c.restore()};
  D.dig=c=>{dig?.(c);c.save();c.strokeStyle='rgb(0,255,0)';c.globalCompositeOperation='lighter';c.lineCap='butt';for(const{p,w}of[A,B])for(let i=2;i<w.length;i++){const q=(j,t)=>[p[j*2]+(p[i*2]-p[i*2-2])*t,p[j*2+1]+(p[i*2+1]-p[i*2-1])*t];px(c,[q(i-1,-.12),q(i,.12)],w[i]/2+w[i-1]/2+2.3)}c.restore()};
  (D.digs||(D.digs=[])).push([900,-2000])}
// what stands where
export function plan(){const P=[],Q_={S:0,E:PI/2,N:PI,W:-PI/2},TG={S:'a',E:'b',N:'c',W:'d'},h=(a,b)=>terrainH(...G.to(a,b));
  const a=(k,x,z,f,y,o,t)=>{const[u,v]=G.to(x,z);P.push({k,x:u,z:v,r:G.r+Q_[f],t:t||TG[f],y:y??h(x,z)+.02,o})};
  const run=(x0,z0,x1,z1,yy)=>{const D_=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=D_;while(l>.3){const n=l>7.5?10:l>2.5?5:2.5;q.push(n);l-=n}const over=(q.reduce((s,n)=>s+n,0)-D_)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(D_-n/2+.02,t+n/2),x=x0+(x1-x0)*m/D_,z=z0+(z1-z0)*m/D_;t+=n-over;a('w'+(n===2.5?2:n),x,z,ew?'S':'E',yy??h(x,z)+.02,null,ew?'a':'b')}};
  // the shrine: hall, side halls, gates, walls; stairs down from the school
  a('dsj',0,0,'S',L.h,'대성전');a('mru',30,32,'W',L.h,'동무');a('mru',-30,32,'E',L.h,'서무');a('smg',0,59,'S',L.h-.02,'신삼문');a('dsm',37,6,'E',L.h);a('hym',-37,6,'E',L.h);
  for(const s of[-1,1]){a('hym',s*22,-17,'S',L.s);a('stp',s*22,-15.9,'S',L.s);run(s*6.45,59,s*37,59,L.h);a('gks',s*12,46,'S',L.h)}
  run(37,-17,37,2);run(37,10,37,59);run(-37,-17,-37,4.7);run(-37,7.3,-37,59);run(-44,-17,-23.3,-17,L.s);run(-20.7,-17,20.7,-17,L.s);run(23.3,-17,40,-17,L.s);
  // the school: lecture hall, dormitories, library, archery room, two old ginkgos
  a('mrd',-2,-76,'S',L.s,'명륜당');a('dor',29,-43,'E',L.s,'동재');a('dor',-33,-43,'W',L.s,'서재');a('jgg',2,-104,'S',L.s,'존경각');a('yig',-24,-107,'S',L.s);a('drm',25.4,-61.6,'S',L.s);a('gks',-12,-42,'S',L.s);a('gks',8,-42,'S',L.s);
  a('hym',40,-48,'E',L.s,'향문');a('hym',40,-90,'E',L.s);a('hym',-44,-118,'E',L.s);run(40,-125,40,-91.3,L.s);run(40,-88.7,40,-49.3,L.s);run(40,-46.7,40,-17,L.s);run(-44,-125,-44,-119.3,L.s);run(-44,-116.7,-44,-17,L.s);run(-44,-125,40,-125,L.s);
  // the working side in the east: dining hall, kitchen, officials, clerks, servants, stores
  a('din',56,-49,'W',null,'진사식당');a('kit',67,-41,'W');a('jng',63.5,-55.5,'W');a('wel',68,-54.5,'S');a('wod',70,-28,'W');a('jrc',55,-84,'S');a('hgc',58,-118.5,'S');a('hgw',48.6,-109.5,'E');a('hgw',67.4,-109.5,'W');a('srr',72.5,-87,'W');a('srb',74.5,-68,'W');a('yhg',57,-17,'W');a('yha',57,-8.5,'W');a('sbb',51,20,'W');
  a('jsc',-50.5,-4,'S');a('jgi',-57.6,14,'E');a('wel',-45,12,'S');a('jng',-44.5,22,'S');
  // before the gate: stele of the shrine, stone for dismounting, bridge, the king's stele of 1742, a butcher of the academy village
  a('mpb',15,67.4,'S');a('tpb',10,77,'S');a('hma',-6.2,77.4,'S');a('bsg',BR[0],BR[1],'S',(h(BR[0],BR[1]-6)+h(BR[0],BR[1]+6))/2+.05);a('cow',19.5,103,'W');
  const p=(k,x,z,r,t,o)=>{const[u,v]=PINE.to(x,z);P.push({k,x:u,z:v,r:PINE.r+r,t,y:L.p,o})};p('bcd',0,0,0,'e','비천당');p('sid',14.4,6.4,-PI/2,'g');p('sid',-14.4,6.4,PI/2,'f');
  return P}
