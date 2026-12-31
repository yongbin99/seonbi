// walk test for Jungchon: every way in P must be free, every way in no must be blocked. Points: [plot, east, south] or [kind, number, x, z] in the frame of a building
(async()=>{hy.go(...hy.jun.at('u',0,34),30,[...hy.jun.at('u',0,0),0]);await hy.fetchArea(hy.jun);const G=hy.jun,P={},no={},F=q=>q.length===4?(S=>[S.x+q[2]*S.c+q[3]*S.sn,S.z-q[2]*S.sn+q[3]*S.c])(G.sites.filter(S=>S.k===q[0])[q[1]]):G.at(...q),u=(f,...L)=>L.map(q=>[f,...q]);
P['tribunal: outer gate to the porch']=u('u',[0,34],[0,29],[0,25],[0,21.5],[0,18],[0,14.6],[0,12.4],[0,10.4],[0,8],[-3,6]);
P['tribunal: round the small gate']=u('u',[0,14.4],[-10.6,14.4],[-10.8,9],[-7,7]);
P['tribunal: up into the hall']=[...u('u',[-9,3]),['hdg',0,-6.6,7],['hdg',0,-6.6,3.9],['hdg',0,-5.9,2.9],['hdg',0,-5.8,1]];
P['tribunal: to the pond and pavilion']=u('u',[11,2],[16,-6],[16,-14.6],[11.4,-15],[-1,-15.1],[-9,-18]);
P['tribunal: shrine yard']=u('u',[-13.6,-2],[-14.6,-12.4],[-24,-13]);
P['prison: street to the round wall']=u('j',[0,27],[0,21],[0,17],[0,12],[1.4,9.6],[1.4,7.6]);
P['prison: office']=[...u('j',[0,12]),...u('j',[-6,12]),['jof',0,0,5.6],['jof',0,0,3.4],['jof',0,0,1]];
P['painters: lane to the yard']=u('d',[-24,5],[-20,5],[-17.6,5],[-14,5],[-8,3.4]);
P['painters: into the hall']=[['sto',0,0,6.4],['sto',0,0,4],['sto',0,0,1.6]];
P['painters: mounting room']=[...u('d',[6,8]),['mnt',0,0,4.6],['mnt',0,0,2.4],['mnt',0,0,1.6]];
P['clinic: street to the hall']=u('h',[0,27],[0,22],[0,18.6],[0,14],[0,9]);
P['clinic: into the hall']=[['cln',0,0,6.2],['cln',0,0,3.6],['cln',0,0,1.4]];
P['clinic: to the school']=u('h',[-10.9,8.4],[-11,-2],[-6.2,-2.6],[-6.2,-6],[-6.2,-9.6],[2,-9.8],[8,-10]);
P['music: gate, round the awning, into the hall']=[...u('g',[0,35],[0,30],[0,26.6],[0,22.6],[9.6,19],[10,2],[2,1]),['dna',0,0,8.4],['dna',0,0,5.6],['dna',0,0,2]];
P['music: practice hall and store']=[['prh',0,0,6.6],['prh',0,0,3.6],['prh',0,0,1.6]];P['music: robes']=[['msk',1,0,4.6],['msk',1,0,1.6],['msk',1,0,.4]];
P['pagoda: all round']=u('w',[-5,5],[-5,-5],[5,-5],[4.6,.6],[2,8.4],[-5,5]);
P['interpreter: street to the study']=[...u('i',[5,22],[5,18.6],[5,16.6],[5,13],[-1,9]),['isr',0,0,5.6],['isr',0,0,3.4],['isr',0,0,1.6],['isr',0,0,.6]];
P['interpreter: to the women']=u('i',[5,12],[6.2,2.4],[6.2,-.9],[5.8,-5],[5.4,-9.6],[0,-10]);
for(let i=0;i<G.sites.filter(S=>S.k==='yak').length;i++)P['druggist '+i]=[['yak',i,-1.3,5.6],['yak',i,-1.3,3.4],['yak',i,-1.3,2]];
no['tribunal wall']=u('u',[-20,31],[-20,21]);no['tribunal wall east']=u('u',[34,0],[27.4,0]);no['pond']=u('u',[14,-20.7],[4,-20.7]);no['round wall']=u('j',[-17,-2],[-11,-2]);no['prison wall']=u('j',[26,0],[19,0]);no['pagoda']=u('w',[0,6],[0,0]);no['great drum']=u('g',[-13.2,7],[-13.2,0]);no['music wall']=u('g',[42,10],[33,10]);
const run=q=>{let[x,z]=F(q[0]),y=hy.city.ground(x,z,q[0].length===4?1e9:terr(x,z)+1),bad='',mx=0;if(q[0].length===4)y=hy.city.ground(x,z,terr(x,z)+2.2);for(let i=1;i<q.length&&!bad;i++){const t=F(q[i]);let k=0;while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),p={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(p,.32,y,y+1.6);hy.flora.collide?.(p,.32,y);const n=hy.city.ground(p.x,p.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2);break}if(y-n>mx)mx=y-n;x=p.x;z=p.z;y=n}if(!bad&&k>=900)bad='stuck '+Math.hypot(t[0]-x,t[1]-z).toFixed(1);if(bad)bad+=' toward '+i}return(bad||'free')+' drop '+mx.toFixed(2)+' h '+(y-terr(x,z)).toFixed(2)};
hy.S.hold=1;const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0);return n+': '+run(L)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
