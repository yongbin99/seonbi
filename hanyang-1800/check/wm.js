// walk test for the city wall: every way in P must be free, every way in no must be blocked. Points: [gate, right, outwards, 1 = start on top] in the frame of a gate, ['w', x, z, metres along the wall, outwards] on the wall walk, or ['p', x, z]
(async()=>{hy.go(...hy.wal.at('donui',0,30),30,[...hy.wal.at('donui',0,0),0]);await hy.fetchArea(hy.wal);const G=hy.wal,P={},no={},F=q=>q[0]==='w'?(w=>[w.x,w.z])(G.walk(q[1],q[2],q[4],q[5])):q[0]==='p'?[q[1],q[2]]:G.at(q[0],q[1],q[2]);
for(const[k,x]of[['donui',-14.4],['soui',-12.7],['hyehwa',-13.4],['gwanghui',-12.7],['changui',-12.2],['hongji',11.4]]){
 P[k+': through the arch']=[...(k==='hongji'?[[k,12,19],[k,1,10]]:[[k,.6,26],[k,.6,12]]),[k,.6,0],[k,.6,-12],[k,.6,-24]];
 P[k+': up the stairs to the wall walk']=[[k,x,-13.6],[k,x,-10],[k,x,-5],[k,x,-.6]];
 P[k+': into the pavilion']=k==='hongji'?[[k,x,-.6,1],[k,x*.78,-.2],[k,5.6,-.2],[k,5.8,1.2],[k,5.4,2.6],[k,.2,2.6],[k,.2,0]]:[[k,x,-.6,1],[k,x*.78,-.2],[k,x*.68,-.2],[k,x*.52,-1.1],[k,0,-1.1]];
 {const c=G.at(k,0,0),d=k==='hongji'?0:25;if(d)no[k+': over the parapet']=[['w',...c,1,d,0],['w',...c,0,d,4]].map(q=>[q[0],q[1],q[2],q[3],q[4],q[5]])}
 no[k+': wall beside the arch']=[[k,6,12],[k,6,0]]}
P['sukjeong: up to the closed doors']=[['sukjeong',0,-14],['sukjeong',0,-6],['sukjeong',0,-1.6]];no['sukjeong: closed doors']=[['sukjeong',0,-6],['sukjeong',0,8]];P['sukjeong: outside']=[['sukjeong',0,14],['sukjeong',0,4],['sukjeong',0,2]];
P['sukjeong: along the top']=[['w',-164,-2836,,-40,0],['w',-164,-2836,,-12,0],['sukjeong',0,0],['w',-164,-2836,,12,0],['w',-164,-2836,,40,0]].map((q,i)=>{q[3]=i?0:1;return q});
const W=(n,x,z,a,b,s=5)=>{const L=[];for(let d=a;d<=b;d+=s)L.push(['w',x,z,d===a?1:0,d,-.3]);P[n]=L};
W('walk at Naksan',2150,-900,-150,150);W('walk on Inwangsan',-1560,-1200,-100,120);W('walk on Namsan',620,1950,-80,80);W('walk at Jangchung',2030,1160,-100,100);W('walk on Baegaksan',-700,-2900,-80,80);W('Tangchundae side of Changuimun',-1457,-2510,20,120);
P['beacons']=[['p',411,1982],['p',409,1972],['p',400,1970],['p',384,1970]];no['a beacon']=[['p',405,1974],['p',405,1963]];
P['Hongjimun: over the water gate']=[['hongji',-12,0,1],['hongji',-15,-.2],['hongji',-28,-.2],['hongji',-41,-.2],['hongji',-46,0]];no['bier']=[['gwanghui',-7.4,22],['gwanghui',-7.4,13]];
const run=q=>{let[x,z]=F(q[0]),y=hy.city.ground(x,z,q[0][3]?1e9:terr(x,z)+1),bad='',mx=0;for(let i=1;i<q.length&&!bad;i++){const t=F(q[i]);let k=0;while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),p={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(p,.32,y,y+1.6);hy.flora.collide?.(p,.32,y);const n=hy.city.ground(p.x,p.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2);break}if(y-n>mx)mx=y-n;x=p.x;z=p.z;y=n}if(!bad&&k>=900)bad='stuck '+Math.hypot(t[0]-x,t[1]-z).toFixed(1);if(bad)bad+=' toward '+i}return(bad||'free')+' drop '+mx.toFixed(2)+' h '+(y-terr(x,z)).toFixed(2)};
hy.S.hold=1;const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0);return n+': '+run(L)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
