// The Han River between Seobinggo and Dumopo about 1800 and the people there: travellers waiting for the ferry, guards who look at their papers, boatmen; scholars at Cheoniljeong, on the ruin of Jecheonjeong and at Apgujeong; the south landing.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {D,terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,LANE} from './hangangjin.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={apj:[10.6,9.2,1.6],cla:[16,6,-4],clb:[12,5,-3],clc:[4.2,2.2],cij:[6.4,5.6,2],jcr:[8.8,6.8],hjg:[4.4,1.8],lgt:[2,1.5],chk:[2.6,1.7],plb:[1.5,7,-.6],
  fer:[1.8,7.6,-.7],gpk:[1.7,5.2],sma:[1.6,7.6,-.5],fsh:[1.1,4.2,-.4],rsa:[1.9,10.5,-.6],rja:[1.9,10.5,-.6],rwo:[1.9,10.5,-.6],rup:[1.9,10.5,-.6],raf:[2.1,14.4],net:[2.7,1.1,.4],fwd:[4.7,2.9,.4],tim:[6.2,3.5,-.3],
  flg:[1.2,.9],psn:[1.2,.9],hst:[5.2,3,.5],hhb:[3.6,2.4],hhc:[4.6,2.4],hha:[4.7,2.4],hsb:[4.9,2.5],ldd:[2.2,1],jig:[.6,.7],oxa:[.9,1.4],oxb:[.9,1.4],crt:[1,2.2],pny:[.6,1.1],gsp:[1.6,.8],drk:[2.9,.8],stk:[2.2,1.3],jrs:[3.3,.8],dga:[.3,.4],mwl:[2.5,.5],mws:[1.3,.5],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],
  smh:[5,4.1],rf:[.7,2.9],ra:R1,rb:R1,rc:R2,rh:[2.6,3],wel:[2.5,2.5],prv:[1.9,1.6],hma:[.7,.3],ogg:[2,1.7]};
const RAD=[['h',-4,-10,90],['g',0,0,34],['j',0,0,24],['t',0,0,40],['s',0,-16,70],['p',0,8,40],['q',0,0,26],['m',3800,4390,80]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Upr extends Palace{
  constructor(...a){super(...a);this.file='upr';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    t('h',[[-17.6,-33.6,4,1.3],[16,-35,2,1.4],[-34,-36,7,1],[-82,-24,4,1.3],[74,-18,4,1.25],[60,-38,4,1.2],[-48,-37,6,1]]);t('g',[[-18,-22.6,2,1.3],[30,6,3,1.15],[20,11,7,1],[-30,2,6,1.1]]);
    t('j',[[-10.6,-8,0,1.5],[-11.4,3.6,1,1.45],[-4,-9.2,1,1.4],[6,-9.6,0,1.55],[11.6,-4,1,1.4],[11.2,5.6,0,1.35],[-15,9,1,1.3],[16,-10,3,1.2],[-20,-4,0,1.4],[-9.6,15.4,0,1.2],[19,4,1,1.3]]);
    t('t',[[-25.4,-13,5,1.25],[-3,-24,1,1.3],[-17,8,0,1.3],[9,16.6,6,1.05],[22.6,9,6,1],[-21.6,16,8,1.1],[14,-10.4,7,.95],[-33,-20,0,1.4],[-34,2,1,1.35],[32,-16,0,1.4],[32,6,1,1.35],[-10,-31,0,1.45],[6,-32,1,1.4],[22,-31,0,1.35],[-31,15,1,1.3],[10,24,4,1.1]]);
    t('s',[[-3.6,-33,4,1.35],[26,-38,2,1.3],[-25,-38,4,1.2],[56,-28,4,1.2],[-56,-26,4,1.25],[2,-50,2,1.25],[40,-44,6,1]]);
    t('p',[[-13.4,-9.4,0,1.5],[-12.6,1.8,1,1.6],[12.6,-12.4,1,1.5],[13.4,8.6,0,1.35],[-8,-12.6,1,1.45],[3,-13,0,1.4],[-16.6,11,1,1.3],[-24,2,0,1.4],[-22,-12,1,1.35],[-30,14,0,1.25],[20,-20,0,1.4],[6,-22,1,1.35],[-12,-24,0,1.3],[30,10,1,1.25],[25,14,0,1.2],[-34,-6,1,1.3],[-4,-32,3,1.15]]);
    t('q',[[-20,2,8,1.35],[-21,-8,8,1.25],[20,6,8,1.3],[9,17.6,4,1.3],[-9,18,4,1.25],[24,20,4,1.2],[-26,20,4,1.35],[12,-9,6,1],[28,-6,0,1.3],[36,8,4,1.25]]);
    let sd=91;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>1600&&h[0]<4600&&h[1]>2800&&h[1]<6000),free=(x,z,e)=>!inPlot(x,z,2.6)&&!onLane(x,z,1.8)&&terrainH(x,z)>3.2&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.8&&Math.abs(q[1]-z)<3.8);
    const grove=(x0,z0,x1,z1,d,lack,pick,s0,s1,h0=-9,h1=999)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.8,v=z+(R()-.5)*d*.8,w=R(),c=R(),h=terrainH(u,v);if(w<lack||h<h0||h>h1||!free(u,v,1))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.5?0:c<.93?1:3,wood=c=>c<.3?0:c<.55?1:c<.9?3:2,mix=c=>c<.3?6:c<.45?7:c<.7?2:c<.85?3:1,wil=c=>c<.85?4:3;
    grove(1700,4060,2110,4700,19,.34,pine,1.05,1.5,18);grove(2230,3920,2640,4330,19,.34,wood,1,1.5,18);grove(1660,3540,1800,3960,23,.5,wood,1,1.4,24);grove(1960,3560,2200,3940,23,.5,wood,1,1.4,26);grove(1660,2880,2000,3540,25,.5,pine,1,1.4);
    grove(2040,4150,2340,4530,24,.62,mix,.85,1.25,5,18);grove(1850,3740,2070,4090,26,.62,mix,.85,1.2,5,26);grove(1760,4700,2040,4880,18,.45,pine,1,1.4,5);
    grove(2660,5190,2920,5440,24,.62,mix,.85,1.25);grove(3800,4460,4200,4650,24,.6,mix,.85,1.25);grove(2500,5180,3440,5380,46,.55,wil,1,1.35,3.6,6.5);grove(3440,4420,3800,4560,34,.5,wil,1,1.35,3.4,7);
    grove(4060,3715,4300,3800,13,.45,c=>c<.55?6:c<.8?4:7,.7,1.15,3.2); // the island: low broad crowns stand for paper mulberries, willows between them
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^압구정|^천일정/,at('p',0,0),90)}
  gone(o){if(o.br||o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return!!f&&f!=='j'&&f!=='p'}
  garden(x,z){const f=inPlot(x,z,.4);return f==='h'||f==='s'?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(apj|cij|cla|clb|hjg|lgt)$/.test(S.k)?N:/^(r..|fer|sma|plb|hs.|smh)$/.test(S.k)?N*.8:/^(w\d+|mw.|rf|hma|dga|gsp|psn|jig|gpk|fsh|net|ldd|pny|flg|jrs|prv|stk|drk|clc|ogg|wel)$/.test(S.k)?N*.5:N*.65}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=2711;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(FR[f]?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,FR[f]?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.68,.72],k:'upmaid'},kid={k:'upkid'},gun={k:'upgun'},crew={k:'upsagong'},ride={k:'upride'},wait={k:'upwait'},load={k:'upload'},inn={k:'upinn'},fish={k:'upfish'},road={k:'uproad'},poet={k:'uppoet'},serv={k:'upserv'};
    // ---- the ferries: people standing close, a boatman at the oar
    const fer=(S,L,q)=>{if(!S)return;g(S,'porter',-.35,-3.7,-.5,crew);if(q)g(S,'commoner',.4,-3.9,.5,crew);for(const[k,a,b,r,d]of L)g(S,k,a,b,r,d||ride)},B=by('fer','h'),U=by('fer','s');
    fer(B[0],[['yangban',-.3,2.7,.2],['boy',.8,2.2,-.4,kid],['woman',-.9,1.2,.5,maid],['peddler',.5,.8,2.6],['elder',-.5,-.3,1.2],['porter',.9,-.8,-2.4,load],['farmer',-.6,-1.9,.3]],1);fer(B[1],[['commoner',.3,2.2,PI],['porter',-.8,.4,2.8,load]]);
    fer(B[8],[['farmer',-.6,2.6,.3],['student',.6,1.9,-.3],['woman',-.4,.4,.8,maid],['peddler',.8,-.6,2.4],['commoner',-.7,-1.6,.2],['yangban',.2,3.1,-.1]],1);fer(B[9],[['yangban',.4,1.8,.4],['farmer',-.6,.2,2.4],['elder',.7,-1.4,-.8],['porter',-.5,2.9,.4,load],['granny',.1,-.5,1,maid]],1);fer(U[0],[['farmer',-.5,2.4,.2],['woman',.7,1.6,-.5,maid],['porter',-.7,.3,2.2,load],['boy',.5,-.8,.7,kid]],1);
    [2,4,6].forEach(i=>g(B[i],'commoner',.2,i-4,i,crew));by('fsh').forEach((S,i)=>g(S,i%2?'farmer':'elder',-.25,-1.5,i%2?2.6:0,fish));by('sma').forEach((S,i)=>i%2||g(S,'commoner',.2,-3.2,.5,crew));for(const k of['rsa','rwo','rja'])by(k).forEach((S,i)=>{g(S,i%2?'porter':'commoner',-.3,-6.3,.4,crew);i%2||g(S,'porter',-.2,5.9,PI*.9,load)});by('rup').forEach(S=>{g(S,'commoner',.2,-6.6,0,crew);g(S,'porter',-.35,5.6,.3,crew)});by('raf').forEach(S=>{g(S,'porter',0,-7.4,0,crew);g(S,'farmer',.1,7.6,.2,crew)});
    // ---- the landing: papers, the queue, an argument about an ox, the taverns
    const K=s('chk');g(K,'reader',-.4,-.45,0,{k:'upclerk'});g(K,'guard',1.1,1.9,.2,gun);g(K,'guard',-2.3,2.1,.4,gun);g(K,'peddler',-.6,2.8,PI,{k:'uppass'});g(K,'farmer',.1,3.3,PI,wait);g(K,'woman',-.9,4.1,PI-.3,maid);
    many([['h','yangban',5.2,-10,.2,wait],['h','servant',6.4,-11.2,.1,serv],['h','elder',-1.6,-8.6,.3,wait],['h','commoner',-3.2,-11.4,-.6,wait],['h','farmer',12.8,-10.2,1.3,{k:'upox'}],['h','commoner',12.3,-12.4,.6,crew],['h','hand',-5.9,-10.1,-.5,serv],['h','boy',8.4,-14.6,-.8,kid],['h','girl',9.4,-14,-2,kid],['h','monk',0,-14.8,.1,road],['h','squatter',16.8,-12.4,-.3,wait],['h','granny',-14.8,-11.6,.6,wait],['h','squatwife',-25.6,-26.2,.2,fish],['h','merchant',-27.4,-25.8,.1,fish],['h','woman',-29.4,-24.4,2.9,maid],['h','porter',-20.8,-12.2,2.4,load],['h','squatwife',-46,-18.6,1.8,fish],['h','farmer',-70.2,-11.6,2.6,fish],['h','commoner',56,-10.6,2.8,fish],['h','guard',3.6,-32.6,0,gun],['h','dummy',0,0,0]].filter(q=>q[1]!=='dummy'));
    const J=by('hst','h');J.forEach((S,i)=>g(S,'woman',-2.2,3.6,.4,{k:'upjumo'}));by('psn','h').forEach((S,i)=>{if(!i){g(S,'guard',-1.6,.4,1.2,gun);return}g(S,i%2?'commoner':'peddler',-.9,1.4,PI-.4,inn);if(i%3!==1)g(S,i%2?'merchant':'squatter',1.7,.2,-E,inn)});
    w('m','porter',back(LANE[0][0].slice(13,21),1.3),.1,load);w('m','farmer',back(LANE[0][0].slice(14,20),-1.2),.5,load);w('m','yangban',back(LANE[0][0].slice(12,20),1),.75,road);w('m','woman',back(LANE[0][0].slice(15,20),-.8),.3,maid);w('m','peddler',back(LANE[0][0].slice(6,13),1),.6,road);w('m','porter',back(LANE[1][0].slice(0,5),1.1),.2,load);w('m','watergirl',back(LANE[1][0].slice(2,8),-1),.7,maid);w('h','hand',[[-44,-12],[-24,-10],[-12,-7],[2,-7],[20,-8],[40,-9],[40,-11],[20,-11.6],[4,-12.6],[-12,-13],[-26,-12.4]],.4,load);
    // ---- the garrison
    many([['g','guard',-2.6,16.9,0,gun],['g','guard',2.6,16.9,0,gun],['g','officialw',1.8,-4.6,.2,blue('upoff2')],['g','guard',-1.4,-2.2,2.9,gun],['g','guard',-.2,-1.6,3.1,gun],['g','guard',1,-2,-3,gun],['g','hand',-10,4.2,.3,crew],['g','commoner',-12.6,5.2,1,crew],['g','servant',13.2,-10.2,2.8,serv],['g','squatter',14.2,4.4,-1,gun],['g','porter',9.4,9.6,-.7,load]]);g(s('smh','g'),'reader',1.4,.2,0,{...blue('upbyeol')});w('g','guard',[[0,20],[0,12],[-8,0],[-14,-6],[-8,-8],[6,-7],[14,-4],[8,6],[1,12],[1,20]],.3,gun);
    // ---- the ruin: an old man tells a student of the kings
    const Z=s('jcr');g(Z,'elder',2.2,1.2,.3,{k:'upold'});g(Z,'student',3.5,1.6,-.9,poet);g(Z,'boy',-4.4,3.6,.4,kid);many([['j','woman',9.6,9.8,.3,maid],['j','commoner',-11,10.8,.2,road]]);
    // ---- Cheoniljeong
    const C=s('cij');g(C,'merchant',1.5,6.2,.2,{k:'uphost'});g(C,'merchant',3.9,5.3,-1.2,poet);g(C,'reader',-2.4,-.4,.1,poet);g(C,'servant',2.2,1.7,.2,serv);g(s('smh','t'),'reader',1.4,.2,0,{k:'uphost'});
    many([['t','hand',-19,-8,.9,serv],['t','woman',20.4,-12.8,2.4,maid],['t','squatwife',22.4,-8,1,maid],['t','granny',13,-16.4,.3,{k:'upinner'}],['t','girl',16.4,-14.8,-.6,kid],['t','boy',18,-14.2,-1.4,kid],['t','servant',8,13,-.4,serv],['t','hand',-27.2,-6,-1.3,serv]]);
    // ---- the south landing
    by('hst','s').forEach(S=>g(S,'woman',-2.2,3.6,.4,{k:'upjumo'}));by('psn','s').forEach((S,i)=>{g(S,i%2?'porter':'commoner',-.9,1.4,PI-.4,inn);if(i%2)g(S,'merchant',1.7,.2,-E,inn)});
    many([['s','yangban',-1,-9,.1,wait],['s','hand',.4,-10.4,0,serv],['s','elder',3.2,-8.4,-.2,wait],['s','woman',4.4,-9.6,-.3,maid],['s','girl',5.3,-9.2,-.5,kid],['s','farmer',-6.2,-16.6,-1.3,{k:'upox'}],['s','porter',-4.4,-9.4,.3,load],['s','commoner',8.6,-10.8,1.6,wait],['s','peddler',12.4,-16.2,-.4,road],['s','squatwife',43,-12,.4,fish],['s','farmer',-48,-12.6,2.9,fish]]);w('m','porter',back(LANE[4][0].slice(1,7),1.1),.2,load);w('m','farmer',back(LANE[4][0].slice(2,8),-1),.6,load);w('m','merchant',back(LANE[4][0].slice(1,6),.9),.8,road);w('m','peddler',back(LANE[5][0].slice(8,14),1),.4,road);w('m','woman',back(LANE[5][0].slice(1,6),-.9),.1,maid);
    // ---- Apgujeong: a party on the floor, guests at the railing; servants in the lower house; the boat with the awning
    const O=s('apj');g(O,'merchant',-4.4,1.9,2.9,poet);g(O,'merchant',-4.4,.55,.1,{k:'uphan'});g(O,'merchant',-5.15,1.25,E,poet);g(O,'yangban',4.4,2.7,.2,poet);g(O,'student',3.2,2.8,-.1,poet);g(O,'servant',-2.2,.3,-1.4,serv);g(O,'reader',0,-2.3,0,poet);g(O,'yangban',-2.6,6.4,.1,poet);g(O,'elder',-4,6.6,.3,poet);g(O,'boy',5.6,6,-.3,serv);
    many([['q','hand',-6,2,.6,serv],['q','woman',-9.4,6.4,2.2,maid],['q','squatwife',6.4,-9.6,.2,maid],['q','porter',2,8,PI,load],['q','commoner',3.6,16,.2,serv],['q','boy',8,2,-1,kid]]);g(s('smh','q'),'elder',1.4,3.2,0,{k:'upstew'});
    const V=s('plb');g(V,'merchant',-.5,.55,2.6,poet);g(V,'merchant',.5,-.7,-.5,poet);g(V,'merchant',-.45,-1.2,.6,poet);g(V,'commoner',.25,-3.75,0,crew);g(V,'boy',-.3,2.9,2.9,serv);
    many([['m','farmer',3812,4411.4,.2,fish],['m','squatwife',3830,4407.4,2.6,fish],['m','commoner',3858,4392,1.9,load],['m','porter',3868,4389,-2.6,load],['m','porter',3884,4386,-2.8,load],['m','woman',3758,4420.6,.3,maid],['m','boy',3790,4396,-2.7,kid],['m','girl',3788.6,4395.4,2.8,kid],['m','peddler',3741.2,4417,.2,inn]]);g(s('hst','m'),'woman',-2.2,3.6,.4,{k:'upjumo'});
    w('m','porter',back([[3884,4390],[3850,4404],[3812,4420],[3770,4434],[3720,4448]],1),.3,load);w('m','servant',back(LANE[7][0].slice(0,5),.7),.5,serv);w('m','farmer',back(LANE[8][0].slice(1),1),.2,load)}
}
