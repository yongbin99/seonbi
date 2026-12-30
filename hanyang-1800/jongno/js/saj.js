// Sajikdan about 1800: the two altars, their walls and red gates, the houses of the altar office, and the people who looked after them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {G,L,at,of,plan,inYard,onLane,inZone,inWall,toWall} from './altar.js';
const PI=Math.PI,E=PI/2;
const EXT={als:[3.9,3.9],alg:[3.9,3.9],hsa:[1.7,.4],hsb:[1.8,.4],hsc:[4.4,.4],est:[1.7,1.6,1.5],wst:[1.8,3.9,3.8],pwi:[1.3,1.3],yeg:[1.4,1.4],sgd:[1.4,1.2],sns:[5,3.5],jsc:[8.8,3.7],jgi:[5.8,2.3],jmg:[5.6,2.2],jgu:[3.2,2.3],wel:[2.4,2.4],cmd:[2.6,2.2],jng:[3.6,2.6],wod:[2.6,.6],jsj:[4.7,2.6],sbb:[5.8,2.1],ahc:[6.3,4],jce:[5.7,2.4],rb:[3.6,2.5],rc:[3.6,2.5],rg:[3.6,2.5],rf:[.6,2.5],cjg:[5.8,2.3],mng:[5.9,3.2],hma:[.7,.3],bjs:[4,2.3],agc:[6.3,2.8],agg:[6.4,2.4],hym:[1.5,1.1],opn:[.8,.8],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5],v10:[5,.5],v5:[2.5,.5],v2:[1.25,.5]};
export class Saj extends Palace{
  constructor(...a){super(...a);this.file='saj';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'J_');
    this.pv=[];const pv=(k,a,b,R)=>{const[u,v]=at(a,b),S=this.site(u,terrainH(u,v),v,G.r,['J_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    pv('ya',0,0,22);pv('yk',-68,4,36);pv('yy',61,-65,25);pv('yg',62,-29,34);pv('ys',-66,-38,18);pv('wa',41,-48,45);pv('wb',0,-30,16);pv('wc',0,-10,8);
    // old pines all round the altars, thin inside the court, thicker on the slopes
    const T=[[-30,-40,0,1.05],[-34,-12,1,1.1],[-33.4,12,0,1],[26,-39,1,1.1],[27.6,-20,0,1],[26.4,18,1,1.1],[25,33,0,1.05],[-12,32.6,1,.95],[12.6,31.6,0,.9],[-35,33.6,1,1.05],[-83,29.6,2,1],[-52.6,29,6,.8],[-53,-20.6,6,.75],[44,-75.6,2,.9],[78,-75.6,0,.95],[52.4,-56.4,6,.75],[70.4,-57,8,.8],[69,-9,2,1.05],[84,-52.6,1,1.05],[84,-35.6,0,.95]];
    const ok=(a,b)=>inWall(a,b)&&toWall(a,b)>2.6&&!inYard(a,b,2)&&!onLane(a,b,1.6)&&!(a>-41&&a<35&&b>-48.5&&b<40)&&!(a>-50&&a<-37&&Math.abs(b)<4)&&!(Math.hypot(a-50,b-10)<11)&&!(a>14&&a<34&&b<-55&&b>-69)&&!(a>-39&&a<-21&&b<-54&&b>-67)&&!(b>-56&&b<-43&&a>0)&&!(a>72&&a<86&&b>-37&&b<-26)&&!(a>40&&a<52&&b>-36&&b<-16)&&!(a>-74&&a<-58&&b<-33&&b>-47);
    for(let i=0;i<190;i++){const a=-84+((i*.7548777)%1)*169,b=-80+((i*.5698403)%1)*118;if(ok(a,b)&&!T.some(q=>Math.hypot(q[0]-a,q[1]-b)<4.6))T.push([a,b,i%9===4?2:i%3?1:0,.8+((i*.618034)%1)*.45])}
    this.trees=T.map(([a,b,t,s],i)=>{const[x,z]=at(a,b);return[x,terrainH(x,z)-.05,z,t,s,(i*.618034)%1]});
    this.hs=this.city.hd.filter(h=>Math.hypot(h[0]-G.x,h[1]-G.z)<150&&inZone(h[0],h[1],3));
    this.clear(/^(사직단|삼문)$/,at(0,-20),130)}
  // yards without a wall end in worn, uneven patches
  court(pv){super.court(pv);const P=pv.near[0].children[0].geometry.attributes.position,k=pv.nn[0],q={J_yg:[-23.6,-16.6,23.6,16.6],J_ys:[-9.6,-11.6,9.6,11.6]}[k];for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i),X=pv.x+x*pv.c+z*pv.sn,Z=pv.z-x*pv.sn+z*pv.c,h=(a,b)=>terrainH(X+a,Z+b),c=.5*Math.abs(h(4,0)+h(-4,0)-2*h(0,0))+.5*Math.abs(h(0,4)+h(0,-4)-2*h(0,0));P.setY(i,P.getY(i)+(k==='J_ys'?Math.min(.2,c*.3)+.04:Math.min(.12,c*.16)));if(q){const e=Math.min(x-q[0],z-q[1],q[2]-x,q[3]-z);if(e<6){const s=.5+.22*Math.sin(X*.9+Z*.35)+.18*Math.sin(Z*1.3-X*.5+1)+.1*Math.sin(X*2.3+Z*1.9);P.setY(i,P.getY(i)-.3*Math.max(0,Math.min(1,s*1.25-e/6)))}}}P.needsUpdate=true}
  gone(o){if(o.lq===9)return true;if(!o.b&&!o.name&&!o.br&&!o.dam&&!o.wall){const[a,b]=of(o.x,o.z);return inWall(a,b)}return false}
  zone(x,z,e){return inZone(x,z,e)}
  inside(x,z){return this.on&&inZone(x,z,0)}
  bare(x,z){const[a,b]=of(x,z);if(a>87&&a<101&&b>-53&&b<-37)return true;if(Math.abs(a)>92||b<-86||b>44)return false;if(inYard(a,b,.3)||onLane(a,b,-.1)||a>-1&&a<88&&b<-42&&b>-53&&Math.abs(b+(a<8?48:44.2+(87-a)*.075))<2.6||Math.abs(a)<1.1&&b<-5&&b>-46)return true;
    for(const S of this.sites||[])if(S.e&&S.k!=='opn'){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.6&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.6)return true}return false}
  // short grass in the court of the altars, no bushes
  garden(x,z){if(this.bare(x,z))return 2;const[a,b]=of(x,z);return inWall(a,b)?3:0}
  near(p){const[x,z]=at(0,-20);return Math.max(0,Math.hypot(p.x-x,p.z-z)-95)}
  update(cam){this.cp=cam.position;super.update(cam)}
  nr(S,N){return/^(al.|hs.|opn|yeg)$/.test(S.k)?N*1.3:/^([wv]\d|r\w|hym|wel|jng|wod|hma|pwi|sgd|cmd|est|wst)/.test(S.k)?N*.55:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(a,b){return at(a,b)}
  stand(F){let n=3;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(k,a,b,yaw,dy)=>{const[x,z]=at(a,b);X(x,z,G.r+yaw,k,dy)},by=k=>this.sites.filter(S=>S.k===k),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy);
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},keep={k:'sjkeep'},cook={k:'sjcook'},mus={a:[.62,.10,.09],k:'musician'},dan={a:[.60,.09,.10],k:'dancer'},maid={a:[.95,.95,.92],b:[.55,.66,.70],k:'sjmaid'};
    // the altars lie empty between the rites: two keepers sweep, an officer of the altar office inspects
    c('servant',3.6,9.4,.5,keep);c('servant',-11.6,8.6,-.7,keep);c('official',12.4,7.6,-E,green);c('eunuch',13.2,8.8,-1.9,keep);c('official',-1.4,-21,.2,blue);c('official',-.2,-21.6,-2.2,red);c('servant',-24,-31,1.1,keep);c('servant',24,28,-1.9,keep);
    // tablet house
    const S=by('sns')[0];g(S,'eunuch',1.9,4.6,PI-.2,keep);
    // main gate and guard post
    for(const s of[-1,1]){c('guard',90.6,-44+s*3.6,E);c('guard',83.6,-44+s*1.9,-E)}const B=by('bjs')[0];g(B,'guard',-1.4,3.6,.1);g(B,'official',1.0,3.9,-.4,red);g(B,'guard',2.5,3.4,.2);
    // hall of incense: an official writes out the prayer for the next offering, others wait on the steps
    const A=by('ahc')[0];g(A,'reader',4.2,-1.32,0,blue);g(A,'reader',.4,.9,PI,green);g(A,'reader',-1.4,2.1,PI,red);g(A,'official',-1.0,6.0,.7,red);g(A,'official',.2,6.7,-2.2,blue);const J=by('jce');g(J[0],'official',-1.6,3.6,.2,green);g(J[1],'elder',1.8,3.6,-.2);g(J[1],'servant',-1.6,4.6,.3,keep);
    const R=by('rc')[0];g(R,'clerk',1.2,4.2,.2);
    // the musicians practise before their hall, with a file of dancers
    const M=by('agc')[0];for(const i of[0,1,2])g(M,'reader',-4.6+i*1.32,.7,0,mus);g(M,'official',-3.4,5.4,PI,mus);g(M,'official',-1.6,5.7,PI,mus);g(M,'official',.4,5.5,PI,mus);for(let i=0;i<4;i++)for(const j of[0,1])g(M,'official',-3.2+i*1.7,9+j*1.7,PI,dan);g(M,'elder',4.4,6.4,-1.8,{k:'sjmast'});
    g(by('agg')[0],'servant',1.5,3.6,.2,keep);g(by('cjg')[0],'servant',-2.2,3.6,.4,keep);g(by('cjg')[0],'servant',.4,4.2,-1.4,keep);
    // west yard: kitchen, mortar, well and vessels
    const K=by('jsc')[0];g(K,'lady',-3.0,-.2,PI,cook);g(K,'lady',1.4,-.2,PI,cook);g(K,'servant',-3.2,5.2,.3,keep);g(K,'washer',2.4,5.6,.5,cook);c('lady',-53.4,-14.4,-E,maid);const U=by('jgu')[0];g(U,'servant',-1.25,-.2,E,keep);g(U,'washer',1.5,.85,PI,maid);g(by('jgi')[0],'eunuch',1.4,3.2,.2,keep);g(by('jmg')[0],'porter',-1.2,3.6,.4);const C=by('cmd')[0];g(C,'official',0,2.9,PI,green);g(C,'eunuch',1.4,3.1,PI+.3,keep);g(by('jsj')[0],'servant',2.2,3.6,.4,keep);
    const Z=by('sbb')[0];g(Z,'elder',1.4,2.9,.1,keep);g(Z,'boy',-1.4,4.0,.9);g(Z,'lady',3.0,3.6,-.8,maid);
    // under the old pine: a painter's subject
    c('yangban',57.4,16.4,-2.4,{k:'sjpaint'});c('elder',58.8,15.4,-2.0);c('boy',44.6,17.6,2.6);
    // outside the gate
    c('porter',99,-50,.6);c('yangban',98.6,-38.6,-1.7);c('servant',97.4,-39.4,.9);
    const w=(k,p,t,dy)=>F.walker(this,k,p.map(q=>at(...q)),t,{dy});
    const r1=[[92,-45.4],[83,-45.2],[70,-46.8],[62,-47],[61.4,-51],[61.4,-56],[60.4,-56],[60.2,-50],[60.4,-46.2],[70,-43.4],[83,-42.8],[92,-42.6]];w('officialw',r1,.1,blue);w('servant',r1,.14,keep);w('officialw',r1,.62,green);
    const r2=[[56,-48.4],[40,-50.4],[22,-52.2],[8,-52.4],[-14,-53.4],[-30,-55],[-30,-56.2],[-14,-54.6],[8,-53.6],[22,-53.2],[40,-51.6],[56,-49.4]];w('servant',r2,.2,keep);w('porter',r2,.66);
    const r3=[[-60,-46],[-60,-25],[-60,-12],[-63,-4],[-66,6],[-62,14],[-60.6,14],[-63.4,6],[-61.6,-4],[-59.4,-12],[-59.6,-25],[-59.4,-46]];w('woman',r3,.3,maid);w('eunuch',r3,.8,keep);
    const r4=[[-22,14.0],[-22,-10],[-18.8,-24],[12,-24.4],[20,-12],[20,16],[12,20.6],[-14,20.6]];w('eunuch',r4,.4,keep);
    const r5=[[104,-56],[98,-50],[95,-46],[94,-36],[97,-33],[97,-37],[97.4,-46],[100,-50.4],[106,-56]];w('yangban',r5,.2);w('woman',r5,.7,maid)}
}
