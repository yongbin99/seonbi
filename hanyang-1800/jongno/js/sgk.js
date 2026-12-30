// Seonggyungwan, the national academy, about 1800: the shrine of Confucius, the lecture hall and dormitories, the kitchens and offices, and the people of the place.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {G,L,PINE,BR,at,of,plan,water,inYard,byPine,inZone,taken} from './academy.js';
const PI=Math.PI,E=PI/2;
const EXT={dsj:[10.2,8.2,0],mru:[17.6,2.9],smg:[6.9,3],dsm:[4.5,2.3],hym:[1.5,1.1],stp:[1.5,1.8,1.7],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5],gks:[2.4,2.4],mrd:[15.4,5],dor:[23.3,2.5],jgg:[5.6,3.8],yig:[4.6,3],drm:[.6,.5],din:[13,3.2],kit:[6.8,3.2],jng:[3.6,2.6],wel:[2.4,2.4],wod:[2.6,1.6],jrc:[6.4,2.8],hgc:[6.9,3],hgw:[3.6,2.4],srr:[4.2,2.5],srb:[7.6,2.3],yhg:[4,2.5],yha:[4,2.5],sbb:[5.8,2.1],jsc:[8.8,3.7],jgi:[5.8,2.3],mpb:[2.4,2.4],tpb:[1.7,1.7],hma:[.7,.3],bsg:[2.8,3.7],cow:[3.6,1.2],bcd:[8.2,5.2],sid:[5.2,2.4]};
export class Sgk extends Palace{
  constructor(...a){super(...a);this.file='sgk';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'S_');
    for(const S of this.sites)if(S.k==='bsg')S.isB=1;
    this.pv=[];const pv=(k,a,b,y,R)=>{const[u,v]=at(a,b),S=this.site(u,y,v,G.r,['S_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    pv('ya',0,20,L.h,60);pv('yb',0,-70,L.s,75);pv('yc',60,-46,47,85);pv('yd',-50,10,48,30);pv('ye',-84,-141,L.p,28);pv('wa',0,37,L.h,22);pv('wb',-2,-43,L.s,28);pv('wc',1,72,46,12);
    // the two ginkgos of the lecture court and two by the shrine gate, junipers at the terrace, pines round the hall in the wood, willows along the water
    const T=[[-12,-42,5,1.18],[8,-42,5,1.26],[-12,46,5,1.0],[12,46,5,1.06],[-16.4,15,8,1],[16.4,15.4,8,.9],[-20,-7,8,.8],[-38.2+1.6,-100,2,.9],[33,-104,2,1],[24,-116,1,.9],[-10,-117,0,.95],[14,-117.6,1,.85],[49,-31,2,1.05],[76.5,-52,7,.95],[46,-70,6,.95],[77,-101,2,1],[47.6,-26,6,.9],[63,28,1,.8],[-57,28,2,1],[-59,5,1,.75],[-22.5,80,4,.95],[-13,92,4,.85],[22,83,4,.9],[31,103,4,1],[-34,75,4,.8],[46,116,4,.9]];
    for(let i=0;i<38;i++){const r=(i*.618034)%1,q=(i*.7548777)%1,a=-108+r*46,b=-196+q*50;T.push([a,b,i%3?1:0,.8+((i*.5698)%1)*.45])}
    for(let i=0;i<9;i++){const s=i%2?1:-1,[x,z]=PINE.to(s*(18.6+((i*.618)%1)*5),-9+i*2.9),[a,b]=of(x,z);T.push([a,b,i%3?1:0,.85+((i*.37)%1)*.35])}
    for(let i=0;i<20;i++){const a=-40+((i*.618)%1)*78,b=-131-((i*.7548)%1)*18;T.push([a,b,i%4?1:3,.75+((i*.5698)%1)*.4])}
    this.trees=T.filter(([a,b])=>!water(a,b,1.2)).map(([a,b,t,s],i)=>{const[x,z]=at(a,b);return[x,terrainH(x,z)-.05,z,t,s,(i*.618034)%1]});
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>Math.hypot(h[0]-G.x,h[1]-G.z)<240&&taken(h[0],h[1],HR[h[3]]));
    this.clear(/^(신삼문|대성전|동무|서무|명륜당|동재|서재|진사식당|존경각|비천당|향문)$/,at(0,-30),190)}
  // paving on sloping ground lies a little higher, so that the coarser ground under it never shows
  // yards without a wall end in worn, uneven patches
  court(pv){super.court(pv);const E={S_yc:[-19,20,-80,80,1],S_ye:[-20,20,-15,17]}[pv.nn[0]];const P=pv.near[0].children[0].geometry.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i),X=pv.x+x*pv.c+z*pv.sn,Z=pv.z-x*pv.sn+z*pv.c,h=(a,b)=>terrainH(X+a,Z+b),q=Math.abs(h(2,2)-h(-2,2)-h(2,-2)+h(-2,-2))+.5*Math.abs(h(4,0)+h(-4,0)-2*h(0,0))+.5*Math.abs(h(0,4)+h(0,-4)-2*h(0,0));P.setY(i,P.getY(i)+Math.min(.12,q*.16));if(E){const e=Math.min(E[1]-x,z-E[2],E[3]-z,E[4]?1e9:x-E[0]);if(e<7){const s=.5+.22*Math.sin(X*.9+Z*.35)+.18*Math.sin(Z*1.3-X*.5+1)+.1*Math.sin(X*2.3+Z*1.9);P.setY(i,P.getY(i)-.3*Math.max(0,Math.min(1,s*1.25-e/7)))}}}P.needsUpdate=true}
  gone(o){if(!o.b&&!o.name&&!o.br&&!o.dam&&!o.wall){const[a,b]=of(o.x,o.z);return inYard(a,b,2)||Math.hypot(a,b-73)<4}return false}
  zone(x,z,e){return inZone(x,z,e)}
  inside(x,z){return this.on&&inZone(x,z,0)}
  bare(x,z){const[a,b]=of(x,z);if(a<-112||a>90||b<-164||b>112)return false;if(inYard(a,b,.4)||byPine(x,z,-1)||Math.abs(a-1.5)<2.6&&b>59&&b<100)return true;
    for(const S of this.sites||[])if(S.e&&(b>59||S.k[0]==='w')){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){if(this.bare(x,z))return 2;const[a,b]=of(x,z);return water(a,b,.6)||byPine(x,z,3)?2:0}
  near(p){const[x,z]=at(0,-35);return Math.max(0,Math.hypot(p.x-x,p.z-z)-140)}
  update(cam){this.cp=cam.position;super.update(cam)}
  // long houses are measured from their walls, not from their middle
  nr(S,N){const w={dsj:[13,10,1],mrd:[16.4,7.4,.8],dor:[23.4,3,.7],mru:[17.8,3.2,.7],din:[13.2,3.4,.7],bcd:[8.4,5.4,.9]}[S.k];if(w){const p=this.cp,x=p.x-S.x,z=p.z-S.z,d=Math.hypot(Math.max(0,Math.abs(x*S.c-z*S.sn)-w[0]),Math.max(0,Math.abs(x*S.sn+z*S.c)-w[1]),Math.max(0,p.y-S.y-6));return Math.hypot(x,z,S.y+3-p.y)-S.rad+N*w[2]-d}
    return /^(smg|jsc)$/.test(S.k)?N*1.1:/^(w\d|hym|stp|gks|hma|wel|jng|wod|drm)/.test(S.k)?N*.55:N*.9}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(a,b){return at(a,b)}
  stand(F){let n=11;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(k,a,b,yaw,dy)=>{const[x,z]=at(a,b);X(x,z,G.r+yaw,k,dy)},by=k=>this.sites.filter(S=>S.k===k),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy);
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},keep={k:'keeper2'},maid={a:[.95,.95,.92],b:[.11,.26,.55],k:'jaejik'},cook={k:'cook'};
    // the lecture: a master before the screen, students on their mats, two more reading in the west wing
    const M=by('mrd')[0];g(M,'reader',0,-2.45,0,{a:[.62,.80,.84],k:'lecturer'});
    for(const s of[1,-1])for(const k of[0,1,2])for(const z of[.6,2.3]){if(k===2&&z>2||(k===1&&z<1&&s>0))continue;g(M,'reader',s*(1.5+k*1.5),z,PI)}
    g(M,'student',-4.4,6.4,.5);g(M,'student',-3.4,7.0,-2.5);g(M,'official',9.4,6.7,.3,blue);
    // dormitories: readers in the open rooms, others on the verandas and at the doors; the servant boy at the drum
    by('dor').forEach((D,w)=>{for(const i of w?[4,16]:[0,10]){const u=-22.95+2.55*(i+1);g(D,'reader',u-.6,-.42,PI);if(i!==4)g(D,'reader',u+1.2,-.5,PI)}g(D,'student',w?-13.6:-1.2,3.7,w?-1.9:2.0);g(D,'student',w?-14.9:-2.4,3.5,w?1.5:-1.3);g(D,'elder',w?14:16.4,3.6,.4)});
    c('servant',24.7,-60.8,2.4,{k:'jaejik'});
    // under the ginkgos and across the court
    c('student',-8.6,-38.7,-.9);c('student',-9.9,-37.9,2.2);c('student',4.9,-39.2,.9);c('student',5.9,-38,-2.6);c('student',6.6,-39.2,-1.3);c('boy',10.8,-38.4,.4);c('student',-19,-55,1.7);c('official',-4.4,-61.4,.4,red);c('official',-3.2,-60.6,-2.4,green);
    // library and archery room
    const J=by('jgg')[0];g(J,'student',-1.2,5,PI-.3);g(J,'servant',2.4,4.7,.2,{k:'jaejik'});g(by('yig')[0],'student',.8,4.4,PI);
    // dining hall: the roll at the door, meals under way; the kitchen behind
    const Y=by('din')[0];for(const i of[1,2,4,5,7,10,11,13,16,17])g(Y,'reader',-10.6+i*1.02,1.72,PI,{k:'diner'});for(const i of[0,3,6,8,12,15])g(Y,'reader',-10.6+i*1.02,-2.02,0,{k:'diner'});g(Y,'student',.5,4.2,PI);g(Y,'student',1.5,5.0,PI);g(Y,'student',-.4,5.5,PI+.4);g(Y,'servant',9.4,.9,E,{k:'jaejik'});
    const K=by('kit')[0];g(K,'lady',-4.1,-.7,PI,cook);g(K,'lady',.2,-.7,PI,cook);g(K,'lady',3.3,1.9,PI,cook);g(K,'washer',-1.5,5.0,.4,cook);c('lady',68.4,-51.4,PI,cook);c('porter',70,-31.6,.3);
    // offices, servants' rooms, stores
    const O=by('jrc')[0];g(O,'official',-1.4,4.2,.4,blue);g(O,'official',-.3,4.9,-2.6,green);g(O,'servant',3.2,4.4,.1,{k:'jaejik'});g(by('srr')[0],'elder',.4,3.6,.2);const Z=by('srb')[0];g(Z,'servant',-2.4,3.2,.3,{k:'jaejik'});g(Z,'lady',3.4,3.4,-.6,cook);g(Z,'boy',1.0,4.2,.9);g(by('hgc')[0],'official',.8,4.6,.2,red);g(by('yhg')[0],'servant',1.2,3.3,.4,{k:'jaejik'});
    // the shrine: quiet, with its keepers and an inspection of the hall
    const H=by('dsj')[0];g(H,'eunuch',-7.6,12.3,.3,keep);c('official',5.2,24,PI-.2,red);c('official',6.5,24.4,PI+.2,blue);c('eunuch',4.2,25.4,PI,keep);c('eunuch',-24.6,30,E,keep);c('eunuch',24.8,19,-E,keep);for(const s of[-1,1])c('servant',s*5.4,62.6,s*.1,{k:'suboki'});g(by('jgi')[0],'eunuch',1.2,3.2,.2,keep);g(by('jsc')[0],'servant',-3,5,.2,{k:'suboki'});g(by('sbb')[0],'elder',1.4,2.9,.1,{k:'suboki'});
    // the wood: an examination is being prepared
    const B=by('bcd')[0];for(const x of[-3,-1.5,1.5,3])for(const z of[.6,2.4])if(!(x===1.5&&z<1))g(B,'reader',x,z-.1,0);g(B,'official',-1.7,-1.6,.2,blue);g(B,'student',4.6,8.4,-2.4);g(B,'student',3.7,7.5,.7);const s=by('sid');g(s[0],'reader',-1.2+1.2+.4-2.2,.5,PI);g(s[1],'student',1,3.2,.2);
    // before the gate: reading the king's stone, and the beef sellers of the academy village
    c('student',10.8,79.8,PI+.1);c('student',9.3,80,PI-.2);c('elder',-3.6,77.6,-1.4);const C=by('cow')[0];g(C,'porter',-.5,-1.1,.05,{k:'banin'});g(C,'servant',2.2,1.5,2.6,{k:'banin'});g(C,'buyer',-.9,1.7,PI);g(C,'lady',.3,1.9,PI-.3);
    const w=(k,p,t,dy)=>F.walker(this,k,p.map(q=>at(...q)),t,{dy});
    const r1=[[-3.4,-24],[-3.6,-45],[-4,-62],[0,-62],[-.4,-45],[-.6,-24]];w('studentw',r1,.1);w('studentw',r1,.14);w('officialw',r1,.6,green);
    const r2=[[20,-63],[20.6,-45],[19.4,-25],[-20,-25],[-24,-45],[-23.4,-62],[-21.8,-62],[-22,-45],[-18,-27],[17.6,-27],[18.6,-45],[18,-63]];w('studentw',r2,.05);w('studentw',r2,.32);w('studentw',r2,.36);w('eunuch',r2,.7,{k:'jaejik'});
    const r3=[[43,-49],[49,-50],[49.4,-61],[49.6,-74],[62,-77],[62,-75],[51,-72.6],[50.8,-61],[50.4,-46],[43,-47]];w('studentw',r3,.2);w('woman',r3,.6,cook);w('officialw',r3,.85,blue);
    const r4=[[-8,54],[-22,52],[-24.6,40],[-24.4,18],[-23,17],[-23,40],[-20,50],[-8,52]];w('eunuch',r4,.3,keep);
    const r5=[[1.6,64],[2.4,76],[2.6,86],[3,92],[9,104],[22,130],[40,172],[42,171],[24.4,129],[11,102.6],[5,92],[4,86],[4,76],[3.4,64]];w('studentw',r5,.12);w('studentw',r5,.155);w('yangban',r5,.4);w('porter',r5,.62);w('woman',r5,.8,cook);w('porter',r5,.9)}
}
