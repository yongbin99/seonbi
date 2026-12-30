// The street of ministries about 1800: where each office stands, the ground under it, and the plan of its courts.
import {D,pad,terrainH} from './core.js';
const PI=Math.PI,E=-PI/2,O=PI/2;
// middle of the plot, width along the street, depth, turn, level of the ground, usable depth, depth of the inner gate and of the great hall. Order and side are recorded; sizes and plans are conjecture
export const OFF={ui:[-457.2,-577.1,92,104,E,35.18,100,28,57],ij:[-459.2,-466.2,78,100,E,35.75,94,28,56],hs:[-459.2,-371.8,78,100,E,36.18,78,22,47],ho:[-459.2,-277.5,88,100,E,36.42,78,20,40],gr:[-461.2,-122.1,70,96,E,37.02,74,22,45],
 ye:[-619.2,-555,78,104,O,35.46,98,28,56],jc:[-619.2,-471.7,72,104,O,36.43,96,28,56],sh:[-619.2,-404.4,60,104,O,37.14,90,26,53],bj:[-619.2,-321.9,80,104,O,37.98,98,28,56],hj:[-619.2,-227.5,78,104,O,38.4,98,28,54],gj:[-619.2,-144.3,74,104,O,38.4,98,28,56]};
export const NAME={ui:'의정부',ij:'이조',hs:'한성부',ho:'호조',gr:'기로소',ye:'예조',jc:'중추부',sh:'사헌부',bj:'병조',hj:'형조',gj:'공조'},ID={ui:'uijeongbu',ij:'ijo',hs:'hanseongbu',ho:'hojo',gr:'giroso',ye:'yejo',jc:'jungchubu',sh:'saheonbu',bj:'byeongjo',hj:'hyeongjo',gj:'gongjo'},IDS=new Set(Object.values(ID));
// s runs along the street, v back from it, in metres from the middle of the street front
export const to=(k,s,v)=>{const[x,z,,d,r]=OFF[k];return[x+s*Math.cos(r)+(d/2-v)*Math.sin(r),z-s*Math.sin(r)+(d/2-v)*Math.cos(r)]};
export const of=(k,x,z)=>{const[X,Z,,d,r]=OFF[k],a=x-X,b=z-Z;return[a*Math.cos(r)-b*Math.sin(r),d/2-(a*Math.sin(r)+b*Math.cos(r))]};
export const which=(x,z,e=0)=>{for(const k in OFF){const[s,v]=of(k,x,z);if(Math.abs(s)<OFF[k][2]/2+e&&v>-e&&v<OFF[k][6]+e)return k}return null};
export const inZone=(x,z,e=0)=>x>-676-e&&x<-404+e&&z>-630-e&&z<-82+e;
export function level(){for(const k in OFF){const o=OFF[k];pad(...to(k,0,o[6]/2-2.5),o[2],o[6]+1,o[4],o[5],7)}}
// walls of the earlier version round these plots
export const oldYk=(k,x,z)=>{if(k!==1)return false;for(const q in OFF){const[s,v]=of(q,x,z);if(Math.abs(s)<OFF[q][2]/2+4&&v>-4&&v<OFF[q][3]+4)return true}return false};
const LEN={ra:7.2,rb:7.2,rc:7.2,rd:7.2,re:7.2,rg:7.2,rh:4.8};
export function plan(){const P=[],h=(x,z)=>terrainH(x,z),TG=r=>{const q=Math.round((((r%(2*PI))+2*PI)%(2*PI))/(PI/2))%4;return'abcd'[q]};
  const T_={F:0,L:-PI/2,B:PI,R:PI/2};let K,y;
  const w=(k,x,z,r,yy,o={})=>P.push({k,x,z,r,y:yy,t:TG(r),...o}),a=(k,s,v,f='F',o)=>w(k,...to(K,s,v),OFF[K][4]+T_[f],y,o);
  // a range of joined units from its left end, looking from the front; caps close both ends unless told otherwise
  const run=(s,v,f,ks,l=1,r=1)=>{const[dx,dv]={F:[1,0],B:[-1,0],L:[0,-1],R:[0,1]}[f],op={F:'B',B:'F',L:'R',R:'L'}[f];if(l)a('rf',s,v,op);let t=0;for(const k of ks){const n=LEN[k];a(k,s+dx*(t+n/2),v+dv*(t+n/2),f);t+=n}if(r)a('rf',s+dx*t,v+dv*t,f)};
  const wall=(x0,z0,x1,z1)=>{const L=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];if(L<.8)return;let l=L;while(l>.4){const n=l>6&&L>=10?10:5;q.push(n);l-=n}const o=q.length>1?(q.reduce((s,n)=>s+n,0)-L)/(q.length-1):0;let t=q.length>1?0:(L-q[0])/2;for(const n of q){const m=t+n/2;t+=n-o;w(n>6?'wla':'wlb',x0+(x1-x0)*m/L,z0+(z1-z0)*m/L,ew?0:PI/2,y)}},wl=(s0,v0,s1,v1)=>wall(...to(K,s0,v0),...to(K,s1,v1));
  const path=(v0,v1)=>{for(let v=v0+4;v<v1+2;v+=8)a('plt',0,Math.min(v,v1-4),'F')};
  // what differs from office to office
  const V={
   ui:{f:['ra','rc','ra','rc','ra','rb'],g:['rc','ra','rc','rd','ra','ra'],n:2,wing:'F',rear:[['ncb',-22,78],['ncb',20,80]],runs:[[-21.6,95,'F',['ra','ra','rc','ra','ra','ra']],[42.6,50,'L',['re','rc']]],put:[['chh',-9,13,'F'],['wel',-30,72,'F'],['jar',34,72,'L']]},
   ij:{f:['ra','rc','rc','ra','rb'],g:['rc','ra','rc','rd','ra'],n:2,fu:['fij'],rear:[['ncb',-14,76]],runs:[[-14.4,89.5,'F',['rc','ra','ra','ra']],[36.2,84,'L',['re','rc','ra']]],put:[['jar',30,60.5,'L'],['wel',24,73,'F'],['chh',12,13,'F']]},
   hs:{f:['rc','rc','ra','rc','ra'],g:['rc','rc','rb','rd','ra'],n:2,fu:['fhs'],rear:[],runs:[[-25.2,73.4,'F',['ra','ra','rc','ra','ra']],[36.2,68,'L',['re','ra']]],put:[['wel',22,62,'F'],['jar',29,57,'L']]},
   ho:{f:['rh','ra','rb','ra','ra','ra'],g:['ra','ra','rb','ra','ra','rh'],n:2,hall:'dnb',fu:['fho'],nv:30,rear:[],runs:[[-32.4,74.2,'F',['ra','ra','rb','ra','ra','ra','ra','ra','ra']],[41.2,66,'L',['re','rb','ra']],[-41.2,44.4,'R',['ra','rb','ra']]],put:[['ldg',-32,57,'R'],['wel',31,69,'F'],['jar',33,47,'L']]},
   gr:{f:['ra','rc','rc','ra'],g:['rc','rc','rd','ra'],n:1,fu:['fgr'],nca:[1],rear:[],runs:[[-7.2,69.6,'F',['rc','re','ra']]],extra:1,put:[['wel',-24,60,'F'],['jar',24,64,'F'],['chh',9,12,'F']]},
   ye:{f:['ra','rc','ra','rc','rb'],g:['rc','ra','rc','rd','ra'],n:2,fu:['fye'],rear:[['ncb',15,76]],runs:[[-18,93.5,'F',['ra','ra','rc','ra','rb']],[36.2,84,'L',['re','rc','ra']]],put:[['jar',30,60.5,'L'],['wel',-22,74,'F'],['chh',-12,13,'F']]},
   jc:{f:['ra','rc','rc','ra'],g:['rc','ra','rd','ra'],n:1,fu:['fjc'],nca:[1],rear:[['ncb',-12,76]],runs:[[-14.4,91.5,'F',['ra','rc','ra','ra']],[33.2,82,'L',['re','ra']]],put:[['jar',27,61,'L'],['wel',18,74,'F'],['chh',9,12,'F']]},
   sh:{f:['rc','rc','ra'],g:['rc','rd','ra'],n:1,fu:['fsh'],rear:[],runs:[[-14.4,85.6,'F',['ra','rc','rc','ra']],[27.2,78,'L',['re','ra']]],put:[['wel',-16,72,'F'],['jar',21,58,'L']]},
   bj:{f:['ra','rc','rc','rb','ra'],g:['rc','ra','rd','rd','ra'],n:2,fu:['fbj'],rear:[['ncb',-14,76]],runs:[[-18,93.5,'F',['ra','ra','ra','rb','ra']],[37.2,84,'L',['re','rc','ra']]],put:[['jar',31,60.5,'L'],['wel',24,73,'F']]},
   hj:{f:['rc','ra','rc','ra','ra'],g:['rc','rc','ra','rd','ra'],n:2,fu:['fhj'],rear:[],runs:[[-21.6,93.5,'F',['rc','ra','ra','rc','ra','ra']],[36.2,84,'L',['re','rc','ra']]],put:[['jst',-12.5,16,'F'],['jst',12.5,16,'F'],['wel',26,70,'F'],['jar',30,60.5,'L']]},
   gj:{f:['ra','rb','rc','ra'],g:['rc','ra','rb','ra'],n:2,fu:['fgj'],rear:[['ncb',-14,75]],runs:[[-14.4,93.5,'F',['ra','rb','rb','ra']],[34.2,84,'L',['re','ra','ra']]],put:[['jar',28,61,'L'],['wel',22,73,'F']]}};
  for(K in OFF){const o=OFF[K],[,,b,,r,Y,dep,m,hv]=o,q=V[K],H=b/2;y=Y+.02;
    a('gta',0,3.05,'F',{f:['n'+K],o:NAME[K]});
    const L=ks=>ks.reduce((t,k)=>t+LEN[k],0),l1=2.7+L(q.f),l2=2.7+L(q.g);run(l1,2.1,'B',q.f,1,0);run(-2.7,2.1,'B',q.g,0,1);if(H-l1>.4)wl(l1-2,.9,H,.9);if(H-l2>.4)wl(-H,.9,-l2+2,.9);
    // side walls with a small door to the lane, rear wall
    const dv=K==='ho'?71:64;for(const s of[-1,1]){const door=s===(K==='jc'?1:-1);if(door){wl(s*H,.6,s*H,dv-1.35);wl(s*H,dv+1.35,s*H,dep);a('ogg',s*H,dv,s>0?'R':'L')}else wl(s*H,.6,s*H,dep)}wl(-H,dep,H,dep);
    // inner gate with a range on either side
    const n=q.n*7.2;run(-3.6-n,m,'F',[...(q.n>1?['rc','ra']:['rc']),'rg',...(q.n>1?['ra','rc']:['rc'])]);wl(-H,m,-3.6-n-.4,m);wl(3.6+n+.4,m,H,m);
    a(q.hall||'dna',0,hv,'F',{f:q.fu,o:NAME[K]+' 대청'});path(7.3,m-3.2);path(m+3.2,hv-(q.hall?7.4:7));
    if(q.wing==='F'){a('nca',-27,hv+1.5,'F');a('nca',27,hv+1.5,'F')}else for(const s of q.nca||[-1,1])a('nca',s*(H-8.2),q.nv?m+11.2:hv-14,s>0?'L':'R');
    for(const[k,s,v]of q.rear)a(k,s,v,'F');for(const[s,v,f,ks]of q.runs)run(s,v,f,ks);for(const[k,s,v,f]of q.put)a(k,s,v,f);
    if(q.extra)a('ysg',-21.5,m+13.5,'R');
    // the street front: slab bridge over the drain, tethering posts and mounting stone
    {const[x,z]=to(K,0,-3.2);w('brs',x,z,PI/2,h(x,z)-.02)}{const[x,z]=to(K,9,-1.25);w('hit',x,z,r,h(x,z))}}
  K='ho';y=OFF.ho[5];a('pdq',0,58.5,'F');y+=.02;a('dji',0,50.4,'B');K='hj';y=OFF.hj[5];a('pdq',0,78,'F');y+=.02;a('dji',0,69.9,'B');a('jal',24.5,18,OFF.hj[4]>0?'R':'L');K='bj';y=OFF.bj[5]+.02;a('arm',-24,19,'L');K='gj';y=OFF.gj[5]+.02;a('tim',19,18,'R');
  for(const[k,s]of[['hs',-9],['hj',-9.5]]){K=k;let[x,z]=to(k,s,-1.0);w('ntb',x,z,OFF[k][4],h(x,z));[x,z]=to(k,s-6.5,-1.65);w('scr',x,z,OFF[k][4],h(x,z))}
  for(const x of[-512.3,-564.1])for(let z=-617;z<-72;z+=9.98){const y0=h(x,z-5),y1=h(x,z+5);w('drn',x,z,PI/2,(y0+y1)/2,{tilt:Math.atan2(y0-y1,10)})}
  return P}
