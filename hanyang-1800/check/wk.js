// walk test for the altars of Sajik: every way in P must be free, every way in no must be blocked. Points: [east, south] or [kind, number, x, z] in the frame of a building
(async()=>{hy.go(...hy.saj.at(2,24),30,[-1351,-624,0]);await hy.fetchArea(hy.saj);const G=hy.saj,P={},no={},F=q=>q.length===4?(S=>[S.x+q[2]*S.c+q[3]*S.sn,S.z-q[2]*S.sn+q[3]*S.c])(G.sites.filter(S=>S.k===q[0])[q[1]]):G.at(...q);
P['road through the main gate']=[[98,-52],[95,-44],[87,-44],[80,-44],[70,-45]];
P['stone way to the north gate']=[[70,-45],[40,-48.5],[8,-50.4],[0,-48],[0,-45.2],[0,-40]];
P['through the inner gate to the altars']=[[0,-40],[0,-20],[0,-15.7],[0,-10],[0,0],[0,12]];
P['up the altar of Soil from the south']=[[7,8],[7,5.6],[7,3],[7,0]];
P['up the altar of Grain from the west']=[[-14,0],[-12.4,0],[-9.6,0],[-7,0]];
P['east gate and stairs']=[[12,0],[14.6,0],[15.7,0],[22,0],[31.2,0],[33.6,0],[36,0],[40,0]];
P['up the east stairs']=[[41,0],[37,0],[33,0],[28,0]];
P['west gate and stairs up to the working yard']=[[-20,0],[-37.4,0],[-39.4,0],[-44,0],[-48.6,0],[-50,0],[-54,0]];
P['down again']=[[-54,0],[-48,0],[-44,0],[-39,0],[-34,0]];
P['south gate']=[[2,24],[0,34],[0,36.9],[0,38.6]];
P['house of the tablets']=[['sns',0,0,6.4],['sns',0,0,2.6],['sns',0,0,.6]];
P['kitchen']=[[-54,0],[-64,-1],['jsc',0,-2,6],['jsc',0,-2,3.4],['jsc',0,-2,1.4]];
P['store of vessels']=[['jgi',0,-1.3,5],['jgi',0,-1.3,2],['jgi',0,-1.3,1.3]];P['store of tools']=[['jmg',0,1.3,4.6],['jmg',0,1.3,1.8],['jmg',0,1.3,.6]];
P['mortar house']=[['jgu',0,-2,4],['jgu',0,-2,1.9],['jgu',0,-2,.6]];
P['gate north of the yard to the slaughtering place']=[[-60,-21],[-60,-24.9],[-60,-29],['jsj',0,0,5],['jsj',0,0,2.2],['jsj',0,0,-1]];
P['small south gate']=[[-60,12],[-60,25],[-56,30.6],[-54.4,31.4],[-54.4,33.5],[-54.4,37]];
P['keepers']=[[-14,-52.4],[-30,-54],['sbb',0,1.4,4.6],['sbb',0,1.4,2.6]];
P['hall of incense']=[[61,-46],['rg',0,0,5],['rg',0,0,0],['rg',0,0,-4.4],[61,-58],['ahc',0,.4,6.4],['ahc',0,.4,3],['ahc',0,.4,.6]];
P['its heated room']=[['ahc',0,-4.2,6.4],['ahc',0,-4.2,3.4],['ahc',0,-4.2,1.6]];
P['guard post']=[[78,-40],['bjs',0,0,4],['bjs',0,0,1.8],['bjs',0,0,.4]];
P['musicians']=[['agc',0,-1.5,6],['agc',0,-1.5,2.6],['agc',0,-1.5,.6]];
P['store of instruments']=[['agg',0,1.5,5],['agg',0,1.5,2],['agg',0,1.5,.8]];P['store of tents']=[['cjg',0,-1.35,5],['cjg',0,-1.35,2],['cjg',0,-1.35,.2]];
P['old pine']=[[60,-12],[58,0],[56,14],[44,18]];
no['inner wall']=[[8,-22],[8,-10]];no['outer wall north']=[[20,-52],[20,-40]];no['outer wall west']=[[-32,12],[-42,12]];no['wall of the yard']=[[-46,10],[-54,10]];no['precinct north']=[[0,-88],[0,-76]];no['precinct east']=[[92,0],[82,0]];no['precinct west']=[[-92,0],[-81,0]];no['precinct south']=[[60,38],[60,26]];no['altar without steps']=[[4.2,9],[4.2,0]];no['post of a red gate']=[[1.4,40],[1.4,32]];no['wall of the hall of incense']=[[42,-88],[50,-70]].map(q=>q).slice(0,0).concat([[36,-70],[45,-70]]);no['trunk of the old pine']=[[50,16],[50,4]];
const run=q=>{let[x,z]=F(q[0]),y=hy.city.ground(x,z,q[0].length===4?1e9:terr(x,z)+1),bad='',mx=0;if(q[0].length===4)y=hy.city.ground(x,z,terr(x,z)+2.2);for(let i=1;i<q.length&&!bad;i++){const t=F(q[i]);let k=0;while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),p={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(p,.32,y,y+1.6);hy.flora.collide?.(p,.32,y);const n=hy.city.ground(p.x,p.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2);break}if(y-n>mx)mx=y-n;x=p.x;z=p.z;y=n}if(!bad&&k>=900)bad='stuck '+Math.hypot(t[0]-x,t[1]-z).toFixed(1);if(bad)bad+=' toward '+i}return(bad||'free')+' drop '+mx.toFixed(2)+' h '+(y-terr(x,z)).toFixed(2)};
hy.S.hold=1;const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0);return n+': '+run(L)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
