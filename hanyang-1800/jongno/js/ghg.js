// Gyeonghuigung, the western palace, about 1800: throne hall, the king's and queen's halls, the lecture halls, the pond court, garden, offices, and the few people who kept it.
import {Palace} from './palace.js';
import {ROBE,JADE,NAVY} from './folk.js';
import {terrainH} from './core.js';
import {LOC,openings} from './garden.js';
import {G,M,L,BR,at,of,ma,plan,water,onLane,inYard,inZone,inWall,toWall} from './westpal.js';
const PI=Math.PI,E=PI/2;
const EXT={hhm:[8.3,5.4],gcg:[3.3,5.1],cul:[2.6,.4],hma:[.7,.3],hc:[4.8,3.3],ha:[6.3,3.3],ho:[4.8,3.3],gmm:[6.7,4.6],sjm:[5.3,5.8,.9],jjm:[4.2,2.9],mun:[2,1.1],ga:[6.5,3.6],gb:[6.5,3.6],go:[6.5,3.6],ge:[6.8,3.6],gf:[6.8,3.6],sjj:[14.8,13.3,4.3],jjj:[7.7,7.7,1.6],rst:[5,4.2,-1.2],rsw:[5,2.7,-2.7],trj:[9.5,5.7],sam:[8.2,5.6],sml:[6.9,4.5],hsj:[12.5,9.4,1.9],ybj:[11.5,9.2,1.9],bed:[7,2.3,-2.3],jjp:[2.9,2.7],jjt:[1.5,1.5],jlp:[4.7,5],ybr:[3.3,3.2],hjd:[9.3,7.9,1.7],jhg:[6.4,3.3],jgd:[10.5,9.1,2.2],gmj:[13.5,11.7,3.6],yct:[4.2,3.1],cht:[2.1,2.1],jang:[3.6,2.4],wel:[2.4,2.4],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5]};
const YV={yth:[0,19,60],ymn:[0,84,45],yjj:[-6,-47,22],ytr:[-50,-31,22],yhj:[67,45,28],yjg:[62,112,26],yhs:[93,-10,38],yjk:[47,-1,20],yjl:[158,11,32],ygm:[120,-67,24]};
export class Ghg extends Palace{
  constructor(...a){super(...a);this.file='ghg';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'W_');for(const S of this.sites)if(S.k==='gcg')S.isB=1;
    this.pv=[];const pv=(k,x,z,r,t,R)=>{const S=this.site(x,terrainH(x,z),z,r,['W_'+k],null,R,t,{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    for(const k in YV)pv(k,G.x,G.z,G.r,'a',190);for(const b of[142,189,236])pv('wya',...G.to(0,b),G.r,'a',24);pv('wyb',...M.to(-72.4,0),M.r,'f',32);pv('wyc',...M.to(-18.4,0),M.r,'f',14);
    // old pines on the slope behind, broad trees and willows along the stream, plums and junipers in the courts, bamboo-side planting by the small pond
    const T=[[-30,-14,8,.9],[-33,30,2,1.1],[-32,84,2,1],[32,-4,8,.8],[31,46,2,.95],[36,66,6,.8],[-30,-52,0,1],[-33,-40,1,.9],[-61,-20,8,.8],[-39,-20,6,.7],[17,-22,6,.8],[56,-22,6,.8],[20,-52,0,.9],[56,-52,1,.9],[37.2,9.4,6,.7],[57,8,8,.7],[128,-30,6,.8],[65,-6,8,.8],[127.6,8.6,6,.75],[140.6,4,8,.75],[175.4,4,8,.75],[164.6,20.6,4,.72],[151.6,8,6,.7],[55,27,6,.8],[79.6,27,8,.8],[53,122,8,.8],[72,93,6,.75],[107.4,-55,8,.75],[132.6,-55,8,.75],[-6,130,2,1.15],[7.6,152,2,1.0],[-7.6,170,2,1.1],[7.4,188,1,.95],[-7.4,220,2,1.05],[8,240,2,1.1],[-20,250,2,1],[30,250,1,1]];
    for(const[a,b,s]of[[130,86,1],[122,124,-1],[108,150,1],[105,178,-1],[90,214,1],[85,232,-1],[75,262,1]])T.push([a+s*4.4,b,4,.8+(b%7)*.04]);for(const s of[-1,1])for(const x of[-52,-66,-82,-98])T.push([...ma(x,s*7.4),x%4?2:1,.9+(x%5)*.04]);
    for(let i=0;i<150;i++){const r=(i*.618034)%1,q=(i*.7548777)%1,a=-150+r*350,b=-285+q*195;T.push([a,b,i%5===4?3:i%3?1:0,.8+((i*.5698)%1)*.5])}
    for(let i=0;i<64;i++){const r=(i*.618034)%1,q=(i*.7548777)%1;T.push([-196+r*104,-90+q*320,i%4===3?2:i%3?1:0,.8+((i*.5698)%1)*.45])}
    for(let i=0;i<46;i++){const r=(i*.618034)%1,q=(i*.7548777)%1;T.push([192+r*98,-190+q*330,i%4===3?2:i%3?1:0,.8+((i*.5698)%1)*.45])}
    this.trees=T.filter(([a,b],i)=>i<53||inWall(a,b)&&toWall(a,b)>5&&!inYard(a,b,3.5)&&!onLane(a,b,2)&&Math.hypot(a-112,b+135)>9&&Math.hypot(a-60,b+120)>7).filter(([a,b])=>!water(a,b,1.1)).map(([a,b,t,s],i)=>{const[x,z]=at(a,b);return[x,terrainH(x,z)-.05,z,t,s,(i*.618034)%1]});
    this.clear(/^(?!x)x/,at(40,20),10)}
  // paving on sloping ground lies a little higher, so that the coarser ground under it never shows
  court(pv){super.court(pv);const P=pv.near[0].children[0].geometry.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i),X=pv.x+x*pv.c+z*pv.sn,Z=pv.z-x*pv.sn+z*pv.c,h=(a,b)=>terrainH(X+a,Z+b),q=Math.abs(h(2,2)-h(-2,2)-h(2,-2)+h(-2,-2))+.5*Math.abs(h(4,0)+h(-4,0)-2*h(0,0))+.5*Math.abs(h(0,4)+h(0,-4)-2*h(0,0));P.setY(i,P.getY(i)+Math.min(.2,q*.3))}P.needsUpdate=true}
  gone(o){if(o.dam)return false;const[a,b]=of(o.x,o.z);return inWall(a,b)&&toWall(a,b)>3}
  zone(x,z,e){return inZone(x,z,e)||Math.hypot(x-M.x,z-M.z)<14+e}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const[a,b]=of(x,z);if(a<-207||a>304||b<-302||b>336)return false;if(inYard(a,b,.4)||onLane(a,b,.6))return true;    for(const S of this.sites||[])if(S.e){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){if(this.bare(x,z))return 2;const[a,b]=of(x,z);return water(a,b,.6)?2:0}
  near(p){const[x,z]=at(45,20);return Math.max(0,Math.hypot(p.x-x,p.z-z)-240)}
  update(cam){this.cp=cam.position;super.update(cam)}
  nr(S,N){return/^(w\d|mun|rs|hma|wel|jang|cul|jjp|jjt|bed|cht)/.test(S.k)?N*.55:/^(sjj|gmj)$/.test(S.k)?N*1.2:N*.85}
  set(v){super.set(v);if(!this.ready)return;openings('ghg',v);this.flora?.addGarden(this,v)}
  at(a,b){return at(a,b)}
  stand(F){let n=23;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(k,a,b,yaw,dy)=>{const[x,z]=at(a,b);X(x,z,G.r+yaw,k,dy)},by=k=>this.sites.filter(S=>S.k===k),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy);
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},keep={k:'wkeep'},gate={k:'wgate'},maid={a:JADE,b:NAVY,k:'wmaid'},serv={k:'wserv'},errand={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    // the main gate: guards, a porter let in with firewood, two officers of the guard room
    const H=by('hhm')[0];for(const s of[-1,1]){g(H,'guard',s*2.9,6.3,0,gate);g(H,'guard',s*2.9,-6.2,PI,gate)}{const q=(k,a,b,yaw,dy)=>{const[x,z]=M.to(a,b);X(x,z,M.r+yaw,k,dy)};q('official',-14.6,7.6,-.6,green);q('servant',-15.8,8.4,2.2,serv);q('porter',-25,1.4,-E,null);q('eunuch',-52,-3.6,.6,keep)}
    // forecourt and throne court lie empty but for keepers
    const K=by('gmm')[0];g(K,'guard',-2.9,5.6,.1,gate);g(K,'guard',2.9,5.6,-.1,gate);c('eunuch',-15.4,92,E,keep);c('servant',9.4,76,-1.9,serv);
    c('guard',-3.4,60.9,.05,gate);c('eunuch',7.4,47,PI-.3,keep);c('servant',8.6,46.2,-1.2,serv);c('servant',-14.6,30,1.2,serv);c('eunuch',13.8,22,-.5,keep);
    // an inspection by the bureau that looks after the king's portrait
    c('official',-47.6,-26.4,PI-.2,red);c('official',-52.4,-25.8,PI+.2,blue);c('eunuch',-50,-24.2,PI,keep);c('servant',-60,-18,.5,serv);c('elder',-41.4,-46.2,-2.2,null);c('eunuch',-1.4,-36.4,-.9,keep);
    // the halls of residence: court ladies who stayed to air the rooms
    const R=by('hsj')[0],Y=by('ybj');g(R,'lady',-7.4,8.2,.4,maid);g(R,'lady',-6.2,8.7,-2.4,maid);g(R,'eunuch',5.4,12.6,-.4,keep);g(Y[0],'lady',7,9.4,.2,maid);c('woman',104,4,-1.7,errand);c('eunuch',98.8,2.6,-2.4,keep);
    c('lady',152.2,20.6,2.5,maid);c('lady',150.8,19.8,1.4,maid);c('woman',168,31,.6,errand);g(by('trj')[1],'lady',3.4,6.6,.3,maid);
    // the king's old study: two men of the royal library sorting what is left of the books
    c('official',62.6,62.4,1.2,blue);c('official',64.2,62.8,-1.6,green);c('servant',57,62.6,2.8,serv);c('eunuch',72.4,56,-.3,keep);c('eunuch',60.4,119,.4,keep);c('servant',70,126,-1.1,serv);
    // garden, offices, kitchens
    c('servant',113,-60,2.2,serv);c('eunuch',126,-54,-.4,keep);c('servant',63.4,-116,.8,serv);c('elder',114.6,-129,.2,null);
    c('woman',-62,33,2.1,errand);c('washer',-56,31,.4,errand);c('servant',-52,40,-2.1,serv);c('porter',-61,84,.8,null);c('official',-46,148,.4,blue);c('official',-45,149.2,-2.5,green);c('servant',-52,152,1.7,serv);c('servant',36,166,.6,serv);c('woman',33,214,-.8,errand);c('servant',216,70,.6,serv);c('servant',-46,196,2.4,serv);c('boy',5.6,206,-1.2,null);
    const w=(k,p,t,dy)=>F.walker(this,k,p.map(q=>at(...q)),t,{dy});
    const m1=[-29.5,-24,-36,-48,-70,-92].map(x=>ma(x,-1.1)),m2=[-92,-70,-48,-36,-24,-29.5].map(x=>ma(x,1.1)),r1=[...m1.slice(2),[-1.2,256],[-1.2,200],[-1.2,150],[-1.2,123],[1.2,123],[1.2,150],[1.2,200],[1.2,256],...m2.slice(0,4)];w('officialw',r1,.1,green);w('eunuch',r1,.34,keep);w('porter',r1,.56);w('woman',r1,.72,errand);w('eunuch',r1,.9,keep);
    const r2=[[-15,26],[-15,46],[-8,49],[8,49],[15,46],[15,26],[13,24],[13,44],[7,47],[-7,47],[-13,44],[-13,26]];w('eunuch',r2,.1,keep);
    const r3=[[28,61.5],[33,64.6],[39,74],[40,75],[38.6,48],[37.6,21],[60,20.6],[80,20.6],[80,19.4],[60,19.4],[36.4,19.8],[37.4,48],[38,74],[32,63],[28,60.6]];w('woman',r3,.2,errand);w('eunuch',r3,.6,keep);w('woman',r3,.85,maid);
    const r4=[[-33,56],[-33,30],[-33,8],[-36,-5],[-48,-8.4],[-48,-9.8],[-35,-7],[-31.4,7],[-31.4,30],[-31.4,56]];w('eunuch',r4,.4,keep);
    const r5=[[34.9,-51],[34.9,-57.6],[41,-59.4],[59,-59.6],[64.4,-55.4],[65,-39],[90,-38.6],[118,-38.6],[118,-40],[90,-40],[66.6,-40.6],[65.8,-57],[60,-61.4],[41,-61],[36.3,-57.8],[36.3,-51]];w('woman',r5,.3,maid);w('porter',r5,.7)}
}
