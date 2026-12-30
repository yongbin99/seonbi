// walk test for the stream and its bridges: every way in P must be free, every way in no must be blocked
(()=>{const G=hy.gae,f=(k,s,v)=>G.at(k,s,v),b=(x,q,e)=>G.bk(x,q,e),st=G.sites.filter(S=>S.k==='ems'),F=q=>q[0]==='w'?[q[1],q[2]]:q[0]==='b'?b(...q.slice(1)):q[0]==='s'?(S=>[S.x+q[2]*S.c+q[3]*S.sn,S.z-q[2]*S.sn+q[3]*S.c])(st[q[1]]):f(...q);
const K=['mojeon','gwangtong','jangtong','supyo','harang','hyogyeong','majeon'],P={},no={};
for(const k of K){const e=k==='gwangtong'?6.1:{mojeon:5.5,jangtong:8.2,supyo:11.7}[k]||12.3;P['over '+k]=[[k,0,-e-9],[k,0,-e],[k,0,0],[k,0,e],[k,0,e+9]]}
P['deck']=[['gwangtong',-3,-6],['gwangtong',-3,6]];
for(let i=0;i<st.length;i++)P['steps '+i]=[['s',i,-1.4,-1.6],['s',i,-1.7,.75],['s',i,-.2,.75],['s',i,1.5,.75],['s',i,2.6,.9]];
G.paths.forEach((L,i)=>{P['bank '+i]=L.map(p=>['w',p[0],p[1]])});
P['shops']=[['gwangtong',-9,-20],['gwangtong',-12.6,-22.9],['gwangtong',-13.2,-22.9]];
no['rail west']=[['gwangtong',-5,2.9],['gwangtong',-9.5,2.9]];no['rail east']=[['gwangtong',5,-1.4],['gwangtong',9.5,-1.4]];
const run=(q,top)=>{const L=q;let[x,z]=F(L[0]),y=hy.city.ground(x,z,top?1e9:terr(x,z)+3),bad='',mx=0;for(let i=1;i<L.length&&!bad;i++){const t=F(L[i]);let k=0;if(L.length>8&&i%4===1){hy.go(x,z,2,[x+1,z,1]);hy.city.update(hy.cam,true);for(const o of hy.city.objs)if(o.br&&!o.g&&Math.hypot(o.x-x,o.z-z)<70)o.g=o.make(0)}while(Math.hypot(t[0]-x,t[1]-z)>.3&&k++<900){const d=Math.hypot(t[0]-x,t[1]-z),q={x:x+(t[0]-x)/d*.1,z:z+(t[1]-z)/d*.1};hy.city.collide(q,.32,y,y+1.6);const n=hy.city.ground(q.x,q.z,y+.6);if(n-y>.55){bad='step '+(n-y).toFixed(2)+' at '+q.x.toFixed(1)+','+q.z.toFixed(1);break}if(y-n>mx)mx=y-n;x=q.x;z=q.z;y=n}if(!bad&&k>=900)bad='stuck at '+x.toFixed(1)+','+z.toFixed(1)}return(bad||'free')+' drop '+mx.toFixed(2)};
const R=O=>Object.entries(O).map(([n,L])=>{const[x,z]=F(L[0]);hy.go(x,z,2,[x+1,z,1]);hy.grab(1);return n+': '+run(L,1)}).join('\n');return R(P)+'\n--must stop\n'+R(no)})()
