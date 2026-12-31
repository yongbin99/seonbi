// walk test for the offices between the palaces: every way in P must be free, every way in no must be blocked. Points: [plot, east, south] or [kind, number, x, z] in the frame of a building
(async()=>{hy.go(...hy.gwa.at('s',0,40),30,[...hy.gwa.at('s',0,0),0]);await hy.fetchArea(hy.gwa);const G=hy.gwa,P={},no={},F=q=>q.length===4?(S=>[S.x+q[2]*S.c+q[3]*S.sn,S.z-q[2]*S.sn+q[3]*S.c])(G.sites.filter(S=>S.k===q[0])[q[1]]):G.at(...q),u=(f,...L)=>L.map(q=>[f,...q]);
P['stables: gate to the yard and round it']=u('s',[0,40],[0,35],[0,31.4],[0,27.4],[-14.6,24],[-15,16],[0,15.8],[14.6,17],[14.6,25]);
P['stables: up to the hall']=[...u('s',[0,17],[0,13.4],[0,10]),['ych',0,0,5.6],['ych',0,0,4.2],['ych',0,0,2.6],['ych',0,-2.6,.4]];
P['stables: into the end room']=[['ych',0,-7.4,2.9],['ych',0,-6,.6]].slice(0,1);
P['stables: to the pond']=u('s',[15.8,8],[15.8,-1.4],[15.8,-4],[15.6,-6],[12.6,-8],[11,-14],[0,-14.6],[-11,-14]);
P['stables: north strip']=u('s',[8.4,-15],[8.4,-17],[8.4,-20.5],[8.4,-23.6],[14,-24]);
P['stables: east range']=u('s',[17.6,16],[17.6,10],[28.6,12],[28.6,-12]);
P['stables: palanquin store']=[['dgb',0,0,5.6],['dgb',0,0,3.4],['dgb',0,0,2.4]];
P['stables: fodder room']=[['fod',0,0,4.6],['fod',0,0,2.4],['fod',0,0,1.6]];
P['stables: west side gate']=u('s',[-28.6,-1.4],[-28.8,-3.4],[-33,-3.4],[-35.6,-3.4]);
P['council: street into the hall']=[...u('b',[0,25],[0,21],[0,18],[0,13],[0,6]),['bbh',0,0,6.6],['bbh',0,0,4.2],['bbh',0,0,2.4],['bbh',0,1.2,1.9]];
P['council: registers']=[['arc',0,0,4.6]].concat([]);
P['guards: street to the command hall']=[...u('g',[0,34],[0,28],[0,24],[0,18],[0,14],[3.6,12],[2,0]),['cmd',0,0,9.4],['cmd',0,0,6],['cmd',0,0,2.4],['cmd',0,1.6,.6]];
P['guards: armoury']=[['wep',0,0,4.6],['wep',0,0,2.4],['wep',0,0,1.4]];P['guards: guns']=[['can',0,0,4.6],['can',0,1.0,2.4]].slice(0,2);
P['physicians: street to the hall']=[...u('m',[0,26],[0,22],[0,19.4],[0,14],[0,6]),['jeh',0,0,5.8],['jeh',0,0,3.6],['jeh',0,0,1.9]];
P['physicians: pill room']=[['pil',0,2.4,4.6],['pil',0,2.4,2.4],['pil',0,2.4,1.7]];
P['physicians: students']=u('m',[13,6],[13,-6],[12,-13.6],[-12,-13.8]);
P['merit subjects: street to the hall']=[...u('c',[0,28],[0,24],[0,20.8],[0,15]),['dna',0,0,8.4],['dna',0,0,5.6],['dna',0,0,2]];
P['merit subjects: to the portraits']=[...u('c',[12.4,8],[12.4,-5.6],[2,-5.6],[0,-7.4],[0,-10]),['ggk',0,0,6.4],['ggk',0,0,4.2],['ggk',0,0,2.6],['ggk',0,2.0,1.0]];
P['school: street to the hall']=[...u('k',[0,24],[0,20],[0,17],[0,12],[0,2]),['mrh',0,0,6],['mrh',0,0,3.6],['mrh',0,0,1.6]];
P['censors: street to the hall']=[...u('n',[0,26],[0,23],[0,19.6],[0,15],[0,5]),['sgh',0,0,5.4],['sgh',0,0,3.4],['sgh',0,1.3,1.8]];
P['royal clan: street to the hall']=[...u('j',[0,33],[0,28],[0,24.6],[0,20],[0,8]),['ggd',0,0,14.6],['ggd',0,0,10],['ggd',0,0,6.4],['ggd',0,0,4],['ggd',0,0,0]];
P['royal clan: east wing']=[['ocd',0,0,7.4],['ocd',0,0,4.8],['ocd',0,0,2.6],['ocd',0,0,1]];
no['stable wall']=u('s',[-42,10],[-34.8,10]);no['stable wall north']=u('s',[0,-34],[0,-28]);no['pond of the stables']=u('s',[0,-14.6],[0,-10]);no['trough']=[['sta',4,0,4.6],['sta',4,0,.4]];no['terrace wall']=u('s',[-4.6,14],[-4.6,9]);no['guards wall']=u('g',[41,0],[34,0]);no['council wall']=u('b',[-28,0],[-21,0]);no['censors wall']=u('n',[29,0],[21.6,0]);no['clan wall']=u('j',[0,-33],[0,-25]);no['guns']=[['can',0,-1.2,4.6],['can',0,-1.2,.2]];
const run=q=>{let[x,z]=F(q[0]),y=hy.city.ground(x,z,q[0].length===4?1e9:terr(x,z)+1),bad='',mx=0;if(q[0].length===4)y=hy.city.ground(x,z,terr(x,z)+2.2);for(let i=1;i<q.length&&!bad;i++){const t=F(q[i]);let k=0;while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),p={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(p,.32,y,y+1.6);hy.flora.collide?.(p,.32,y);const n=hy.city.ground(p.x,p.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2);break}if(y-n>mx)mx=y-n;x=p.x;z=p.z;y=n}if(!bad&&k>=900)bad='stuck '+Math.hypot(t[0]-x,t[1]-z).toFixed(1);if(bad)bad+=' toward '+i}return(bad||'free')+' drop '+mx.toFixed(2)+' h '+(y-terr(x,z)).toFixed(2)};
hy.S.hold=1;const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0);return n+': '+run(L)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
