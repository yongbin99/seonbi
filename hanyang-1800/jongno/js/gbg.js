// Gyeongbokgung about 1800: the ruined first palace, its pond and pillars, and the few people who looked after it.
import * as T from 'three';
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {rng,terrainH} from './core.js';
import {G} from './kit.js';
import {dam} from './hall.js';
import {openings,LOC} from './garden.js';
import {R,K,REEDS,at,LOCAL,GL,POND,TOWER,BED,WALL,GATES,marks} from './ruins.js';
const PI=Math.PI,Q_={S:0,E:PI/2,N:PI,W:-PI/2},TG={S:'a',E:'b',N:'c',W:'d'};
const EXT={gwh:[17.4,7.3],gcm:[7,4.8],smd:[2.5,.9],wa:[5,.9],wb:[5,.9],wc:[5,.9],we:[2.5,.9],ter:[29.5,30,2],cra:[5,3],crb:[5,3.4],gjm:[8.9,6.8],pla:[10.4,6.7,.8],plb:[15.9,7.8,.8],pnd:[63.6,56.6],twr:[25,19.3,0],egr:null,yjg:[5.4,7.5],rva:[4,1.2,-.9],rvb:[4,1.2,-.9],rvc:[4,1.2,-.9],rvd:[4,1.2,-.9],gan:[8.4,6.7,-2.2],iyd:[1.9,3.2,1.1],stl:[2.9,2.9],stm:[2.9,2.9],chd:[3.2,3.2],wjs:[7.7,3.3],sgg:[6.1,3.1],shd:[4.4,2.5],rwl:[2,2],ogg:[1.8,1.5],jar:[3.6,2.6],gwa:[5,.6],gwb:[2.5,.6],fen:[3,.2],vga:[6,4],vgb:[6,4],rba:[6.2,5.4],rbb:[5.5,4.4],rod:[.8,1.3,.3],tgt:[1.1,.5]};
export class Gbg extends Palace{
  constructor(...a){super(...a);this.file='gbg';this.trees=[];this.mk=()=>0}
  plan(){const P=[],h=(x,z)=>terrainH(...K.to(x,z)),a=(k,x,z,f='S',y,o,t)=>{const[u,v]=K.to(x,z);P.push({k,x:u,z:v,r:R+(typeof f==='string'?Q_[f]:f),t:t||TG[f],y:y??h(x,z)+.02,o})};
    // the axis: main gate, middle gate, bridge, gate of the court, throne hall, council hall, living quarters
    a('gwh',-2.4,290,'S',GL.g,'광화문 터');a('gjm',0,176,'S',GL.h);a('gjm',0,90,'S',GL.m);a('ter',0,0,'S',GL.t,'근정전 터');a('pla',0,-58,'S',GL.s);
    a('plb',3,-110,'S',h(3,-104));a('plb',6,-153,'S',h(6,-147));a('pla',-34,-112,'S',h(-34,-106));a('pla',38,-106,'S',h(38,-100));a('pla',-30,-58,'S',h(-30,-52));a('pla',34,-60,'S',h(34,-54));
    for(const s of[-1,1])for(let i=0;i<13;i++){const z=-39+10*i;if(Math.abs(z-1)>40||i%5!==3)a(i%3===1?'crb':'cra',s*48,z,'E',null)}
    for(const s of[-1,1]){for(let i=0;i<4;i++)a(i%2?'crb':'cra',s*(14.4+10*i),90,'S',null);for(let i=0;i<3;i++)a(i%2?'cra':'crb',s*(43-10*i),-43,'S',null);for(let i=0;i<3;i++)a(i%2?'cra':'crb',s*(14.4+10*i),176,'S',null)}
    // the old bridge; stone beasts on the banks, two on the east side, one on the west, one gone
    const b=GL.b=h(0,146)+.06;a('yjg',0,137,'S',b);const w=4.86;a('rva',9.6,137-w,'S',b-.05);a('rvb',9.6,137+w,'N',b-.05);a('rvc',-9.6,137+w,'N',b-.05);a('rvb',-9.6,137-w,'S',b-.05);
    a('pnd',POND[0],POND[1],'S',GL.p);a('twr',...TOWER,'S',GL.p,'경회루 터');a('egr',POND[0]-22,POND[1]+30,'S',GL.p);
    a('iyd',24,-78,'S',40.35);a('gan',-128,-280,'S',GL.o);a('stl',92,-150,'S',GL.n);a('chd',92,-141,'S',h(92,-141));a('stm',130,-232,'S',null);
    // keepers' compound just inside the small door
    const c=GL.w;a('wjs',55,236,'S',c);a('sgg',72,248,'W',c);a('shd',39,262,'S',c);a('rwl',62,258.5,'S',c);a('jar',72.5,261,'S',c);a('ogg',34.2,268,'S',c);
    const run=(x0,z0,x1,z1)=>{const D=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=D;while(l>.4){const n=l>7?10:5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=t+n/2;t+=n-o;a(n>6?'gwa':'gwb',x0+(x1-x0)*m/D,z0+(z1-z0)*m/D,ew?'S':'E',c)}};
    run(31,229,78,229);run(78,229,78,268);run(35.9,268,78,268);run(31,229,31,268);
    // vegetable ground for the royal kitchen
    for(let i=0;i<3;i++)for(let j=0;j<4;j++)a((i+j)%2?'vgb':'vga',92+13*i+(i?1.5:0),156+9.4*j,'S',h(92+13*i,156+9.4*j)+.05);for(let i=0;i<6;i++)a('fen',88+6*i+3,150.4,'S');for(let i=0;i<6;i++)a('fen',88+6*i+3,190,'S');for(let i=0;i<6;i++)a('fen',125.6,153.4+6*i,'E');
    a('rba',-24,-26,'S');a('rbb',34,40,'S');a('rba',-58,52,'E');a('rbb',60,-86,'S');a('rba',-20,-96,'E');a('rbb',52,120,'E');a('rba',-52,150,'S');a('rbb',18,214,'S');a('rba',70,-40,'E');a('rbb',-40,-176,'S');a('rba',28,-196,'S');a('rbb',-22,-230,'E');
    const e=POND[0]+64.35;for(const z of[-103,-95.5,-150.5])a('rod',e,z,'W',GL.p);a('tgt',-242,-100,'E');
    // the outer wall
    const rg=rng(1592);this.ch=[];for(const L of WALL){let n=0,c=null;for(let i=1;i<L.length;i++){const[x0,z0]=L[i-1],[x1,z1]=L[i],D=Math.hypot(x1-x0,z1-z0),q=[];let l=D;while(l>.5){const n=l>6?10:5;q.push(n);l-=n}const o=(q.reduce((s,n)=>s+n,0)-D)/Math.max(1,q.length-1);let t=0,r=Math.atan2(-(z1-z0),x1-x0);while(r<=-PI/4)r+=PI;while(r>PI*.75)r-=PI;const tg=r<PI/4?'a':'b';
      for(const n_ of q){const put=(m,k)=>{const x=x0+(x1-x0)*m/D,z=z0+(z1-z0)*m/D,s=k==='we'?2.3:4.6,ux=(x1-x0)/D*s,uz=(z1-z0)/D*s,ya=terrainH(x-ux,z-uz),yb=terrainH(x+ux,z+uz);if(!c||n++%9===0)this.ch.push(c={x,z,p:[]});c.p.push([x-ux*1.08,z-uz*1.08,x+ux*1.08,z+uz*1.08,ya,yb]);P.push({k,x,z,r:tg==='a'?r:r,t:tg,y:(ya+yb)/2+.02,c})},m=n_>=D?D/2:t+n_/2,s=n_/2,f=v=>terrainH(x0+(x1-x0)*v/D,z0+(z1-z0)*v/D);t+=n_-o;
        if(n_===10&&Math.abs(f(m-s)-f(m+s))>.75){put(m-2.5,'we');put(m+2.5,'we')}else{const u=rg(),north=z0<-1150;put(m,n_===5?'we':u<(north?.62:.74)?'wa':u<(north?.90:.965)?'wb':'wc')}}}}
    for(const[x,z,r,o]of GATES)P.push({k:'gcm',x,z,r,t:o[0]==='영'?'d':o[0]==='신'?'c':'b',y:terrainH(x,z)+.04});{const[x,z]=K.to(25.6,290);P.push({k:'smd',x,z,r:R,t:'a',y:terrainH(x,z)+.04})}
    for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'X_');
    for(const S of this.sites){if(/^(egr|rod)$/.test(S.k))S.cr=S.k==='egr'?0:2;if(S.k==='pnd')S.cr=125;if(S.P.c){S.c_=S.P.c;(S.c_.s||(S.c_.s=[])).push(S)}}
    // a plain wall for the distance, one piece for about ninety metres
    for(const c of this.ch){const g=new G(),y=terrainH(c.x,c.z);for(const[x0,z0,x1,z1,a,b]of c.p)dam(g,x0-c.x,z0-c.z,x1-c.x,z1-c.z,3.75,'stone',1,a-y,b-y,'tile');const m=new T.Mesh(g.geo(),this.city.m);m.position.set(c.x,y,c.z);m.castShadow=m.receiveShadow=true;m.customDepthMaterial=this.city.d;m.visible=false;this.s.add(m);m.updateMatrixWorld(true);c.m=m;c.r=0;for(const q of c.p)c.r=Math.max(c.r,Math.hypot(q[0]-c.x,q[1]-c.z),Math.hypot(q[2]-c.x,q[3]-c.z))}
    this.mk=marks(this.sites);
    this.pv=[];for(const[k,x,z,r]of[['ca',0,58,55],['oa',0,58,30],['ob',0,135,40],['oc',0,232,55],['t1',10,220,130],['t2',-35,-30,100],['t3',-60,-230,140],['t4',95,150,140]]){const[u,v]=at(x,z),S=this.site(u,37,v,R,['X_'+k],null,r,'a',{});S.k='pave';S.e=null;S.cr=k==='ca'?110:0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)}
    // trees set by hand: pines among the stones and on the islets, mulberries by the silkworm altar, old zelkovas at the keepers' yard
    const y=(x,z)=>terrainH(...at(x,z))-.05,p=GL.p;this.trees=[[-8.2,-6.2,1,.3,.72,42.4],[11.3,3.4,0,.8,.62,42.4],[-13.2,8.4,1,.1,.5,42.4],[20.1,-17.5,1,.6,.8,42.0],[-19.6,17.2,0,.2,.7,42.0],[25,-23.6,0,.4,.8,40.8],
      ...[[-41,-25.5,1,.95],[-33,-20.5,0,.8],[-35.8,-26.3,1,.7],[-40.6,19,0,.9],[-34,23.4,1,1],[-31.4,18.6,1,.7]].map(([a,b,t,s],i)=>[POND[0]+a,POND[1]+b,t,i*.17,s,p+.35]),[-79,-114.2,4,.4,.75,p+.05],[-61,-176,4,.7,1],[-203,-86,2,.2,1],[-60,-62,3,.6,1],
      ...[[82,-150],[82,-143],[102,-151],[102,-143],[98,-134],[86,-133]].map(([a,b],i)=>[a,b,6,i*.31%1,1.05]),[44,226,2,.3,1.1],[82,257,2,.8,1.2],[28,246,2,.5,.95],[66,262.5,7,.4,.9],[46,264.6,6,.2,.9],
      [-15,72,1,.4,.7],[31,66,0,.7,.75],[-39,30,1,.2,.8],[40,-6,0,.5,.9],[-9,118,1,.3,.8],[15,196,0,.6,.9],[-12,232,1,.8,.95],[13,262,1,.1,.85],[-29,-107,1,.3,.85],[-5,-111,0,.9,.8,42.0],[9,-150,1,.5,.8,42.6],[-60,152,4,.2,.9],[66,154,4,.5,.95],[43,152,4,.8,.75],[-29,130,4,.6,.85]].map(([u,v,t,q,s,h])=>{const[x,z]=at(u,v);return[x,h??y(u,v),z,t,s,q]}).concat(REEDS.map(([u,v,t,q,s])=>{const[x,z]=at(u,v);return[x,this.city.land.ground(x,z)-.05,z,t,s,q]}));
    this.clear(/^(근정전|경회루|광화문) 터$/,at(0,-120),30)}
  gone(o){return false}
  // the paths and paved ways do not cross the water or climb the terraces
  court(pv){super.court(pv)}
  zone(x,z,e){const[u,v]=LOCAL(x,z);return u>-286-e&&u<272+e&&v>-585-e&&v<296+e}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return this.mk(x,z)===2}
  lawn(x,z){return this.mk(x,z)>0}
  garden(x,z){return this.mk(x,z)?2:0}
  near(p){const[x,z]=at(-20,-120);return Math.max(0,Math.hypot(p.x-x,p.z-z)-430)}
  nr(S,N){return/^w[a-e]$/.test(S.k)?N*1.3:/^(ter|twr|pnd|gwh)$/.test(S.k)?N*1.6:/^(g[jw]|pl|yjg|rv|gan|gcm)/.test(S.k)?N*1.15:/^(cr|rb|fen|rod|vg)/.test(S.k)?N*.8:N}
  set(v){super.set(v);if(!this.ready)return;if(!v)for(const c of this.ch)c.m.visible=false;openings('gbg',v);this.flora?.addGarden(this,v)}
  wipe(){super.wipe();for(const c of this.ch||[])this.toss(c.m);this.ch=[]}
  update(cam){super.update(cam);if(!this.ready||!this.on)return;const p=cam.position,k=(this.Qk??1)*230,far=this.fw;for(const c of this.ch){const d=Math.hypot(c.x-p.x,c.z-p.z)-c.r,n=!far&&d<k;c.m.visible=!far&&!n;if(!n)for(const S of c.s||[]){S.far.visible=S.cast.visible=false;S.near.forEach(o=>o.visible=false);S.isN=false}}}
  at(x,z){return at(x,z)}
  stand(F){let n=9;const c=(k,x,z,yaw,dy)=>{const[a,b]=at(x,z);F.A.push([k,a,null,b,R+yaw,(++n*.6180339)%1,this,dy])},E=PI/2;
    const keep={k:'keeper'},mus={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},red={a:ROBE.red,g:0,k:'officialR'};
    c('guard',23.2,293.2,.15);c('guard',28.1,293.2,-.1);c('guard',22.9,286.3,PI);
    // the officer of the guard, the two old caretakers, the gardeners
    c('official',51.6,243.4,.5,blue);c('eunuch',52.7,244.4,-2.5,keep);c('eunuch',68.6,250.2,-1.7,keep);c('lady',60.1,257.6,1.4,mus);c('servant',42.2,265.8,.9);c('servant',98.6,160.4,2.2);c('lady',111.8,169.8,-1.2,mus);c('elder',98.9,178.9,.4);
    // visitors: by the stone dogs, on the terrace, among the pillars
    c('buyer',23.4,36.2,-2.0);c('elder',22,34.8,.9);c('servant',24.6,38.4,-2.4);c('buyer',-4.6,18.9,.3);c('elder',-3.4,20.1,-2.7);c('buyer',2.2,2.8,2.5);
    c('elder',-93.4,-126.5,-1.1);c('buyer',-95,-125.9,1.9);c('servant',-90,-127.2,-1.9);c('buyer',-103.6,-133.8,.6);
    const e=POND[0]+64.75;for(const[z,s]of[[-103,.05],[-95.5,-.1],[-150.5,.08]])c('merchant',e,z,-E+s);c('servant',e+1.7,-99.6,-E);c('elder',e+1.4,-147.7,-2.1);
    c('eunuch',-205,-100.6,-E+.05,keep);c('servant',-203.4,-98.6,-2.0);c('eunuch',-126,-271,2.9,keep);c('buyer',-122.4,-270.2,-2.6);c('official',93.6,-145.4,-2.9,red);c('eunuch',94.8,-146,-2.5,keep);c('buyer',2.7,133.6,-2.2);c('elder',1.6,132.7,.9);
    const w=(k,p,t,dy)=>F.walker(this,k,p.map(q=>at(...q)),t,{dy});
    const r=[[24.6,284],[19,268],[7,240],[2,205],[.6,186],[13,177],[13,168],[1,160],[.4,146],[.4,128],[-.8,110],[-10.8,97],[-10.8,84],[-1.6,76],[-2,55],[-1,42],[1,42],[1.2,55],[.6,76],[-9.4,85],[-9.4,96],[1.4,110],[1.8,128],[1.8,146],[2.4,160],[14.4,167],[14.4,178],[2.6,187],[4,205],[9,240],[21,268],[26.4,284]];
    w('yangban',r,.08);w('yangban',r,.11);w('officialw',r,.42,green);w('eunuch',r,.46,keep);w('porter',r,.75);w('yangban',r,.9);
    const s=[[-22,36],[-31.8,27],[-33.8,0],[-40.8,-40],[-52.8,-90],[-61.6,-119],[-60.2,-119],[-51.2,-90],[-39.2,-40],[-32.2,0],[-30.2,26],[-21,34.4]];w('yangban',s,.2);w('yangban',s,.235);w('porter',s,.7);w('eunuch',s,.5,keep);
    const v=[[47,266],[62,261],[86,239],[104,213],[112.8,196],[111.4,196],[103,212],[85,238],[62,259.6],[47,264.4]];w('woman',v,.1,mus);w('porter',v,.55);
    const q=[[-62.8,-160],[-70.8,-195],[-88.8,-225],[-112,-252.8],[-124,-270],[-123,-271],[-111.4,-251.2],[-87.2,-224],[-69.2,-194.6],[-61.2,-160]];w('yangban',q,.3);w('eunuch',q,.8,keep)}
}
