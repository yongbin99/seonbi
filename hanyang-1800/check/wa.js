// walk test for the academy: every way in P must be free, every way in no must be blocked. Positions in metres from the middle of the shrine hall, east and south
(()=>{const G=hy.sgk,P={},no={},F=q=>typeof q[0]==='string'?(S=>[S.x+q[2]*S.c+q[3]*S.sn,S.z-q[2]*S.sn+q[3]*S.c])(G.sites.filter(S=>S.k===q[0])[q[1]]):G.at(q[0],q[1]);
P['village to shrine gate']=[[9,106],[3,92],[3,80],[2,66],[1.6,62.5],[1.6,55],[2.4,30],[2.4,20]];
P['up to the hall']=[['dsj',0,-6.4,21],['dsj',0,-6.4,15],['dsj',0,-4,9],['dsj',0,0,8],['dsj',0,0,3]];
for(const s of[0,1])P['side hall '+s]=[['mru',s,0,6],['mru',s,0,2],['mru',s,6,2]];
P['east gate of the shrine']=[[30,6],[37,6],[42,6]];P['west gate of the shrine']=[[-30,6],[-37,6],[-41,6]];
for(const s of[-1,1])P['stairs to the school '+s]=[[s*22,-9],[s*22,-13],[s*22,-17],[s*22,-21]];
P['court to lecture hall']=[[-2,-24],[-4,-62],['mrd',0,0,12],['mrd',0,0,7],['mrd',0,0,3.4],['mrd',0,0,0]];
P['through the lecture hall']=[['mrd',0,0,-1],['mrd',0,-1.8,-2.2],['mrd',0,-1.75,-3.6],['mrd',0,-1.2,-4.8],['mrd',0,0,-5.4],['mrd',0,0,-9]];
for(const s of[0,1]){P['dormitory room '+s]=[['dor',s,-21.67,5],['dor',s,-21.67,1.6],['dor',s,-21.67,.6]];P['veranda '+s]=[['dor',s,-21.67,5],['dor',s,-21.67,1.6],['dor',s,20,1.6]]}
P['library']=[['jgg',0,0,8],['jgg',0,0,0]];P['archery room']=[['yig',0,0,7],['yig',0,0,1.4]];
P['east door']=[[36,-48],[40,-48],[45,-48]];P['north-east door']=[[36,-90],[40,-90],[45,-90]];P['west door to the hall in the pines']=[[-40,-118],[-44,-118],[-49,-118],[-56,-118],[-63,-118],[-68,-122],[-76,-131]];
P['dining hall']=[['din',0,-.9,7],['din',0,-.9,2],['din',0,-9,0]];P['kitchen']=[['kit',0,0,7],['kit',0,0,1.6]];P['guest office']=[['hgc',0,0,7],['hgc',0,0,1]];P['officials']=[['jrc',0,0,6],['jrc',0,0,1]];
P['hall in the pines']=[['bcd',0,-1,9],['bcd',0,-1,4]];for(const s of[0,1])P['study '+s]=[['sid',s,.8,5],['sid',s,.8,1]];
P['servants']=[['srb',0,-6,5],['srb',0,-3.6,3.2],['srb',0,-3.6,1]];P['sacrifice kitchen']=[['jsc',0,2.4,7],['jsc',0,2.4,1.4]];P['eastern lane']=[[97,-60],[98,-17],[97,37],[99,79]];P['bridge in the east']=[[80,-40],[84,-40],[88,-40],[93,-40],[97,-40]];
no['wall south']=[[25,64],[25,54]];no['wall between']=[[5,-13],[5,-21]];no['wall east']=[[45,-60],[34,-60]];no['shrine wall west']=[[-41,30],[-33,30]];no['back of the hall']=[[0,-12],[0,-5]];
const run=q=>{let[x,z]=F(q[0]),y=hy.city.ground(x,z,1e9),bad='',mx=0;for(let i=1;i<q.length&&!bad;i++){const t=F(q[i]);let k=0;while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),p={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(p,.32,y,y+1.6);hy.flora.collide?.(p,.32,y);const n=hy.city.ground(p.x,p.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2);break}if(y-n>mx)mx=y-n;x=p.x;z=p.z;y=n}if(!bad&&k>=900){bad='stuck'}if(bad){const[a,b]=[(x-1144.31)*Math.cos(.2094)-(z+1717.02)*Math.sin(.2094),(x-1144.31)*Math.sin(.2094)+(z+1717.02)*Math.cos(.2094)];bad+=' at '+a.toFixed(1)+','+b.toFixed(1)+' toward '+i}}return(bad||'free')+' drop '+mx.toFixed(2)};
hy.S.hold=1;const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0);return n+': '+run(L)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
