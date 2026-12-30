// Bukchon about 1800: a princess's mansion, a minister's house, the brick house of Park Ji-won, small houses, the royal observatory, and the households that lived in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,PLOT,at,plan,water,onLane,inPlot,inYard} from './bukchon.js';
const PI=Math.PI,E=PI/2;
const EXT={hgt:[2.2,2.5],rks:[3.6,2.5],rgs:[3.6,2.5],ra:[3.6,2.5],rb:[3.6,2.5],rc:[3.6,2.5],rd:[3.6,2.5],rg:[3.6,2.5],rf:[.6,2.5],srm:[8.9,6.8,2.7],anm:[9.4,9.4,5.2],byd:[6,3.2],sdg:[4.8,3.8],bbk:[7.3,3.8],hwg:[7.8,1.9,-1.8],dol:[2.9,.8],srs:[7.5,3.8],anl:[8,7.4,4],brk:[5.9,3.6],gcd:[1.6,3.8,-2.4],gsh:[8,4],gis:[4,.7],hsm:[7.2,7.2],hct:[4.4,2.2],hcs:[3.2,2.2],fnc:[2.5,.15],vgt:[3.9,3.1],bsp:[.8,.8],cng:[.9,4],smg:[3.4,2.1],hym:[1.6,1.1],wel:[2.4,2.4],jng:[3.6,2.6],wod:[2.6,.6],hit:[3.1,.4],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5]};
const R_=[9,14,22,34];
export class Buk extends Palace{
  constructor(...a){super(...a);this.file='buk';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'B_');
    this.pv=[];const pv=(k,f,a,b,R,t)=>{const[u,v]=at(f,a,b),S=this.site(u,terrainH(u,v),v,FR[f].r,['B_'+k],null,R,t,{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('ya','m',0,-5,80,'a');pv('yc','y',0,0,60,'e');pv('yd','p',0,0,36,'e');pv('ye','c',0,0,38,'e');pv('yf','o',0,0,34,'e');
    // garden trees: pines, zelkovas, a ginkgo, plums and pomegranates in the courts, persimmons by the kitchens, willows along the stream
    const T=[];const t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])});
    t('m',[[-22,14,6,.95],[-23.6,24,6,.8],[-3.6,22,6,.75],[4.4,36,0,.9],[-20,38,2,.95],[-9,41,1,.8],[-24.6,41,0,.95],[12.6,8,2,1.05],[12,18,6,.8],[-39,24,6,.95],[-32,30,6,.9],[-38.6,33,6,1],[-32.4,39,6,.85],[-39,41,2,.9],[-16,-29.6,6,.8],[-39.4,-10,6,.85],[-15,-10,6,.7],[-7,-14,2,1],[3.4,-24,1,.95],[-6.4,-29,6,.8],[4.6,-36,3,.9],[11.2,-36,6,.7],[33,-20.4,6,.7],[45,-45.6,2,1.05],[-3,-47,1,1.05],[8,-52,0,1.15],[14.6,-62,1,1.1],[3,-64,0,1.05],[-20,-63.6,2,1.2],[-27,-55,0,1.05],[-34,-63,1,1.1],[-37,-50,3,1],[-24,-42,6,.95],[-32,-40,6,.85],[-12,-39,3,.8],[19.4,-52,8,.85],[19,-61,1,1],[44,-60,0,1.05],[44.4,-52,1,.95],[25.4,-51,8,.62],[38.6,-51,8,.62]]);
    t('y',[[37,20,0,.95],[34,24.6,6,.8],[17,22,6,.85],[38,10,6,.75],[16,-4,8,.7],[37.6,-4,1,.95],[-36,20,2,1],[-21,14,6,.85],[8,14,2,1],[-37,-19,6,.9],[-2,-22,6,.95],[4,-14,3,.95],[9,-4,6,.8],[-36,-39,6,1],[-33,-31,2,1.05],[-13,-30,6,.9],[8,-38,1,1],[38,-24,2,1.1],[37.4,-36,0,1.05],[10,-26,6,.85],[17,-23,8,.6],[31,-23,8,.6]]);
    t('p',[[-19,-2,2,1.0],[-16,17,6,.85],[-8,18,4,.7],[20.6,1.6,6,.9],[9.6,-16,1,.95],[-3,-16.4,0,.95],[-17,9,6,.7],[21,-17.6,6,.8]]);
    t('c',[[-10.4,-4,6,.9],[9,-3.6,6,.85],[24,-19.6,2,1.05],[-25.6,-5,6,.9],[13,16.4,6,.8],[-26,-19,3,.95],[-9.8,16.6,6,.75]]);
    t('o',[[-19,-13.6,1,1.05],[-19.6,-6,0,.95],[-19.6,17,2,1],[20.6,-13.8,1,1.1],[16,16.6,8,.8],[-6.5,17.4,8,.75],[-8.6,-14,5,.95]]);
    for(let i=0;i<17;i++){const b=-74+i*8.4+((i*.618)%1)*4;if(Math.abs(b-22)<5)continue;const[x,z]=at('m',54.1+(i%3)*.2,b);if(i%2||b>52)T.push([x,z,4,.62+((i*.37)%1)*.2])}
    this.trees=T.filter(([x,z])=>!water(x,z,.5)).map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>h[0]>60&&h[0]<520&&h[1]>-1060&&h[1]<-780&&inPlot(h[0],h[1],HR[h[3]]*.5-.4));
    this.clear(/^(관상감 행랑|관상감 동각|관상감 서각)$/,[441,-855],60)}
  // earth without a wall round it ends in worn, uneven patches
  court(pv){super.court(pv);const w=pv.f==='c'||pv.f==='p',P=pv.near[0].children[0].geometry.attributes.position,q=PLOT[pv.f];for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i),X=pv.x+x*pv.c+z*pv.sn,Z=pv.z-x*pv.sn+z*pv.c,h=(a,b)=>terrainH(X+a,Z+b),c=.5*Math.abs(h(4,0)+h(-4,0)-2*h(0,0))+.5*Math.abs(h(0,4)+h(0,-4)-2*h(0,0));P.setY(i,P.getY(i)+Math.min(.12,c*.16));if(w){const e=pv.f==='c'?Math.min(x-q[0],z-q[1],q[2]-x,q[3]-z):z>2&&x>4?8-x:9;if(e<5){const s=.5+.22*Math.sin(X*.9+Z*.35)+.18*Math.sin(Z*1.3-X*.5+1)+.1*Math.sin(X*2.3+Z*1.9);P.setY(i,P.getY(i)-.3*Math.max(0,Math.min(1,s*1.25-e/5)))}}}P.needsUpdate=true}
  gone(o){if(o.lq===8)return true;if(!o.b&&!o.name&&!o.br&&!o.dam&&!o.wall)return!!inPlot(o.x,o.z,1);return false}
  zone(x,z,e){return!!inPlot(x,z,e)||x>196-e&&x<250+e&&z>-990-e&&z<-862+e&&onLane(x,z,6+e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){if(x<90||x>475||z<-1000||z>-825)return false;const f=inYard(x,z,.4);if(f&&f!=='c'&&f!=='p')return true;if(f){const[a,b]=FR[f].of(x,z);if(f==='c'?Math.min(a+28,b+22,28-a,16-b)>2.5:!(b>2&&a>5))return true}
    for(const S of this.sites||[])if(S.e&&S.k!=='bsp'){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){if(this.bare(x,z))return 2;return water(x,z,.6)?2:0}
  near(p){let d=1e9;for(const f in FR)d=Math.min(d,Math.hypot(p.x-FR[f].x,p.z-FR[f].z)-(f==='m'?75:f==='y'?55:35));return Math.max(0,d)}
  update(cam){this.cp=cam.position;super.update(cam)}
  nr(S,N){return/^(w\d|r\w|hym|fnc|wel|jng|wod|hit|vgt|cng|dol|gis|smg|hgt)$/.test(S.k)?N*(/^(r\w|hgt|smg)$/.test(S.k)?.7:.5):/^(srm|anm|anl|bsp)$/.test(S.k)?N*1.05:/^h/.test(S.k)?N*.65:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  stand(F){let n=5;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=k=>this.sites.filter(S=>S.k===k),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy);
    const lord={k:'bmaster'},son={a:[.72,.86,.90],k:'bson'},dame={a:[.93,.80,.62],b:[.20,.42,.85],k:'bdame'},bride={a:[.86,.92,.55],b:[2.4,.38,.40],k:'bbride'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},man={k:'bman'},old={k:'bold'},guest={k:'yangban2'},nurse={a:[.95,.92,.82],b:[1.1,.85,.6],k:'bnurse'},blue={a:ROBE.blue,g:1,k:'bstar'},green={a:ROBE.green,g:1,k:'bstar'},boy={k:'bpage'};
    // the high gate: doorman, a porter with firewood, chair bearers waiting for a visitor
    c('m','servant',43.2,19.6,E,old);c('m','servant',38.6,16.4,-1.2,{k:'bbear'});c('m','servant',37.4,17.4,2.2,{k:'bbear'});c('m','porter',30,38.6,1.2);c('m','washer',18.6,32.2,-2.0,maid);c('m','woman',14.8,33.6,1.6,maid);c('m','boy',24,22,-.6);c('m','boy',25.2,22.6,-2.4);c('m','servant',12.4,37.6,-1.3,man);c('m','lady',28.6,35.8,.2,maid);
    // men's side: the master at his desk, two guests over a game of go, a son at his books
    const S=by('srm')[0];g(S,'reader',-5.2,-1.98,0,lord);g(S,'reader',-1.4,-.4,E,guest);g(S,'reader',.25,-.4,-E,guest);g(S,'reader',3.9,-2.42,0,son);g(S,'reader',6.0,7.75,PI,{k:'scholars'});g(S,'boy',-3.2,5.7,PI-.3,boy);c('m','yangban',-11,17.4,.8,guest);c('m','elder',-9.9,18.3,-2.2,guest);c('m','servant',4.8,26,-1.3,man);
    // women's side: the lady of the house in the inner room, the bride at her loom, the kitchen before a meal
    const A=by('anm')[0];g(A,'washer',-5.9,-1.72,0,dame);g(A,'washer',-4.2,.9,PI,nurse);g(A,'lady',.9,.9,-2.6,bride);g(A,'lady',-.4,1.4,1.9,dame);g(A,'washer',-6.0,6.2,E*-1,maid);g(A,'lady',-4.9,9.2,-E,maid);g(A,'lady',.2,8.2,2.9,maid);g(A,'girl',1,9,0,null);g(A,'boy',-1.2,9.8,1.1);
    const B=by('bbk')[0];g(B,'lady',-4.1,-.7,PI,maid);g(B,'lady',.2,-.7,PI,maid);g(B,'washer',3.2,5.2,.4,maid);const J=by('jng');g(J[0],'lady',.4,3.6,PI,maid);c('m','woman',38.6,-9.6,1.4,maid);
    const D=by('byd')[0];g(D,'washer',-2.9,-1.2,0,bride);g(D,'lady',1.5,4.4,.4,nurse);
    // the shrine, the garden
    c('m','servant',36.6,-51.5,-2,man);c('m','elder',-6,-50.6,-2.6,guest);c('m','boy',-15.6,-49.6,2.4,boy);
    // the lane: water, wood, a veiled lady, neighbours talking on the bridge
    {const q=(x,z,yaw,k,dy)=>X(x,z,yaw,k,dy);const p=(b,o)=>at('m',58.6+(o||0),b);q(...p(14,1),2.2,'yangban',null);q(...p(15,1.9),-1.0,'elder',null);q(...p(31,-1),.5,'porter',null);q(...p(-30,1),-.3,'boy',null);q(...p(-31.2,.2),1.6,'boy',null)}
    // the minister's house
    c('y','servant',-15.6,22,.2,old);c('y','servant',-6,18,-1.1,man);c('y','porter',4,18.6,-2.3);c('y','boy',-22,12,.9);c('y','lady',-30.6,-5.2,-.6,maid);c('y','washer',-34.6,-5.0,.2,maid);const Y=by('srs')[0];g(Y,'reader',1.1,-1.55,0,{k:'bminister'});g(Y,'reader',.9,.75,PI,guest);g(Y,'official',-5.6,6.2,2.6,{a:ROBE.red,g:0,k:'officialR'});g(Y,'official',-4.4,6.9,-2.0,{a:ROBE.blue,g:1,k:'officialB'});g(Y,'reader',-5.3,-.62,0,son);g(Y,'boy',4,5.4,PI,boy);
    const L=by('anl')[0];g(L,'washer',-4.1,-1.5,0,dame);g(L,'lady',.6,1,-2.4,bride);g(L,'lady',-3.6,7.2,-E,maid);g(L,'washer',1.4,6.6,.8,maid);c('y','lady',-29,-20.6,PI,maid);c('y','servant',-14,-31,.4,man);c('y','woman',-22,-31.4,-1.2,maid);
    // the brick house: the master is away in the provinces, a son and two of his father's pupils read here
    const K=by('brk')[0];g(K,'reader',3.3,-1.82,0,{a:[.86,.93,.90],k:'bpark'});g(K,'reader',3.3,.6,PI,{k:'bpupil'});g(K,'reader',-3.3,-.62,PI,{k:'bpupil'});g(K,'servant',-3.4,6.4,1.3,man);g(K,'yangban',5.4,7.6,-2.4,{k:'bpupil'});g(K,'elder',4.3,8.7,.9,guest);c('p','washer',-16,-9.4,.6,maid);
    // small houses: an interpreter's household, potters and hemp
    c('c','elder',-19,3,.3,{k:'binter'});c('c','lady',-1,3.4,.6,maid);c('c','porter',10.4,3.4,-1.2);c('c','boy',10,-5.4,2.4);c('c','boy',11.2,-6,-1);c('c','washer',5,-12.2,.5);c('c','woman',18.6,13.8,-.4);c('c','lady',2.6,-12.4,-1.4,nurse);
    // the observatory: officials before the chart, the watch at the platform
    const O=by('gsh')[0];g(O,'reader',0,-.62,0,blue);g(O,'reader',-1.3,.4,E,green);g(O,'reader',1.3,.4,-E,blue);g(O,'official',-1.6,6,.8,blue);g(O,'official',-.5,6.6,-2.3,green);c('o','official',8.4,11.2,PI,green);c('o','servant',10.4,12,-2.4,{k:'bkeep'});c('o','official',-11,9,-2.0,blue);c('o','servant',-14,-1.6,.1,{k:'bkeep'});c('o','clerk',17,3,-E);
    const w=(k,p,t,dy)=>F.walker(this,k,p,t,{dy}),m=L=>L.map(q=>at('m',...q)),y=L=>L.map(q=>at('y',...q));
    const lane=[[57.8,-62],[57.6,-30],[57.6,0],[57.6,30],[57.8,46],[59.4,46],[59.4,30],[59.4,0],[59.4,-30],[59.4,-62]];w('yangban',m(lane),.08);w('woman',m(lane),.2);w('porter',m(lane),.33);w('lady',m(lane),.46);w('servant',m(lane),.62,man);w('student',m(lane),.7);w('porter',m(lane),.84);w('woman',m(lane),.93,maid);
    const gate=[[40,21.4],[30,21.8],[18,23.4],[6,23.8],[-4,18],[-4,19.6],[6,25],[18,24.8],[30,23.4],[40,22.8]];w('servant',m(gate),.3,man);w('yangban',m(gate),.7,guest);
    const wtr=[[18,28],[24,18],[28.8,2],[29.2,-6.6],[28.8,-11],[24,-11.6],[22,-14.4],[24.6,-12.6],[29.6,-10.8],[29.8,-6.6],[30,2],[26,18],[20,28.6]];w('woman',m(wtr),.2,maid);w('woman',m(wtr),.7,maid);
    const yy=[[-13.6,22],[-13.6,12],[-4.6,8],[-4.4,2.5],[-6.6,-2.4],[-10,-4],[-6,-3.4],[-3.4,2.5],[-3.4,9],[-12,13.4],[-12.4,22]];w('woman',y(yy),.4,maid);w('porter',y(yy),.85);
    const vis=[[-12.6,20],[-6,14.6],[13,14.4],[19,9.6],[20,11],[13,13.6],[-6,13.2],[-13.6,18.6]];w('officialw',y(vis),.2,{a:ROBE.blue,g:1,k:'officialB'});w('servant',y(vis),.6,man)}
}
