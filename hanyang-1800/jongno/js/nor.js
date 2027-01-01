// Noryang about 1800 and the people there: boatmen, guards and workmen on the bridge in the days before the king's crossing, the keepers of the temporary palace, scholars of the two academies, people of the ferry village.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,deck,BR,BOATS,SHORE,SOUTH,NORTH} from './noryang.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],V=[3.8,3.3],N0=BR.b0+BR.L;
const EXT={brd:[4.9,4.8],bsb:[3.8,13.5,-2.1],bsm:[3.5,12.6,-2.1],bss:[3.2,11.5,-2.1],gbt:[3.1,10.4,.8],emp:[3.1,10.6,-1.6],fa:[1.7,.5,0],fb:[1.7,.5,0],fc:[1.7,.5,0],fd:[1.7,.5,0],fe:[1.7,.5,0],hsm:[4.5,1.3],ldg:[5.3,7.7,5.4],ybj:[8.9,4.8],sto:[6.7,3.3],tnt:[2.1,2.1],scr:[2.6,.2],sod:[1.6,1,-.4],tma:[1.9,2.4],tmb:[1.9,2.4],tmc:[1.9,2.4],tmd:[1.9,2.4],tme:[1.9,2.2],sdb:[1.2,.9],mjs:[4.6,3.8],scs:[4.6,3.8],gda:[8.3,4.5],gdb:[8.3,4.5],
  hst:[5.2,3,.5],psn:[1.2,.9],ldd:[2.2,1],gsp:[1.6,.8],stk:[2.2,1.3],mwl:[2.5,.5],mws:[1.3,.5],sgt:[1.1,.5],oxa:[.9,1.4],oxb:[.9,1.4],pny:[.6,1.1],jig:[.6,.7],crt:[1,2.2],fer:[1.8,7.6,-.7],fsh:[1.1,4.2,-.4],rsa:[1.9,10.5,-.6],sma:[1.6,7.6,-.5],rmp:[1.1,6.6],net:[2.7,1.1,.4],fwd:[4.7,2.9,.4],
  lou:V,lob:V,loc:V,lof:[.8,3.3],smh:[5,4.1],awn:[5.8,4.3],gto:[2.6,3.3],ogg:[2,1.7],ra:R1,rb:R1,rc:[3.7,3.2],rh:[2.6,3],rf:[.7,2.9],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wel:[2.5,2.5],prv:[1.9,1.6],ta:[5.1,2.5,-2.3],tb:[2.6,2.5,-2.3],tc:[1.3,2.5,-2.3],tst:[2.1,2.6,2.3],jrs:[3.3,.8],rka:[4.3,3.1,1],rkb:[4.4,2.9,1.4]};
const RAD=[['b',0,20,40],['b',0,90,46],['b',0,170,46],['b',0,250,46],['b',0,N0+14,60],['b',60,N0+14,50],['p',-6,30,46],['p',62,100,40],['p',-60,136,50],['t',0,6,30],['m',-53,8,34],['s',0,8,36]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Nor extends Palace{
  constructor(...a){super(...a);this.file='nor';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    // the palace: old pines behind the hall, blossoming trees in the yards; the row of old willows on the bank
    t('p',[[-12,-13,0,1.35],[-4,-15,1,1.3],[6,-14.6,0,1.4],[14,-13,1,1.2],[21,-6,0,1.3],[-22,-4,1,1.25],[-28,2,0,1.3],[27,8,1,1.2],[28,24,0,1.15],[-39,14,0,1.25],[-38,30,1,1.15],[-28.4,13,6,1],[12,13,6,.9],[-16.4,27,6,1],[11.6,26,7,.95],[-18,60,6,.9],[14,61,7,.9],[-2,45,2,1.1],[27,44,6,1],[28,60,1,1.1],[-39,50,1,1.2],[-38.6,64,6,.95]]);
    t('p',[[-176,129,4,1.3],[-158,126,4,1.25],[-141,125,4,1.35],[-121,126,4,1.2],[-104,127,4,1.35],[-92,126,4,1.25],[-61,128,4,1.3],[-24,131,4,1.2],[8,130,4,1.3],[24,127,4,1.25],[40,126,4,1.35],[56,124,4,1.2],[72,124,4,1.3],[88,123,4,1.25],[106,123,4,1.3],[122,122,4,1.2],[-54,139,4,1.15]]);
    t('b',[[40,N0+46,4,1.15],[-40,N0+56,4,1.1],[18,N0+70,4,1.2]]);
    // graves and academies: pines round the graves, ginkgo and zelkova in the yards
    t('t',[[-15,-13,0,1.3],[-7,-17,1,1.35],[3,-18,0,1.4],[13,-15,1,1.3],[20,-4,0,1.25],[22,8,1,1.2],[19,20,0,1.2],[-24,4,0,1.25],[-25,-10,1,1.3],[8,26,1,1.15],[-8,30,0,1.2],[30,16,0,1.3],[30,-18,1,1.3],[-66,-10,0,1.25],[-40,-12,1,1.2],[-79,4,1,1.25],[-80,26,0,1.2],[-43,31,5,1.15],[-63,33,2,1.1],[-53,-31,0,1.35],[-62,-30,1,1.3],[-44,-30,0,1.3],[-27,40,2,1.1]]);
    t('s',[[10,31,5,1.2],[-10,33,2,1.15],[-13,-10,0,1.2],[14,-12,1,1.2],[0,-30,0,1.3],[10,-30,1,1.3],[-10,-31,0,1.25],[27,10,2,1.2],[-27,0,3,1.15],[-27,30,2,1.1],[28,-14,0,1.25]]);
    let sd=61;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>-3960&&h[0]<-2150&&h[1]>6050&&h[1]<7300),free=(x,z,e)=>terrainH(x,z)>4.2&&!inPlot(x,z,2)&&!onLane(x,z,1.5)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6);
    const grove=(x0,z0,x1,z1,d,lack,pick,s0,s1)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.8,v=z+(R()-.5)*d*.8,w=R(),c=R();if(w<lack||!free(u,v,1))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.46?0:c<.9?1:3,wood=c=>c<.3?0:c<.55?1:c<.9?3:2,mix=c=>c<.3?6:c<.45?7:c<.7?2:c<.85?3:1;
    grove(-2560,6330,-2330,6440,9,.34,pine,.95,1.35);grove(-2380,6200,-2240,6320,15,.45,mix,.85,1.15);grove(-2640,6180,-2510,6340,15,.5,mix,.85,1.15);grove(-3100,6290,-2900,6400,10,.42,pine,.95,1.35);grove(-3140,6120,-2860,6250,11,.5,wood,.9,1.3);grove(-2860,6140,-2700,6260,13,.5,wood,.9,1.25);grove(-3540,6060,-3260,6420,16,.55,mix,.85,1.2);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^(용양봉저정|민절|사충)/,[-2900,6250],700)}
  gone(o){if(o.br||o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);if(f==='p'){const[a,b]=FR.p.of(x,z);return b>-8&&!(Math.abs(a)>16&&b<9)}if(f==='t')return false;return!!f}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f==='m'?'t':f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(ybj|hsm|brd|bs.)$/.test(S.k)?N*1.05:/^(f[a-e]|gbt|emp|gda|gdb|mjs|scs)$/.test(S.k)?N*.85:/^(w\d+|r.|ogg|gto|wel|mwl|mws|sgt|t[abc]|tst|lof|scr)$/.test(S.k)?N*.6:/^(jig|psn|pny|stk|jrs|gsp|net|ldd|rmp|fsh)$/.test(S.k)?N*.5:N*.75}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=1409;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,f?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0];
    const pale={a:[.70,.78,.84],b:[.90,.89,.85],k:'nycrew'},blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.66,.70],k:'nymaid'},kid={k:'nykid'},work={k:'nywork'},gd={k:'nyguard'},see={k:'nysee'},serv={k:'nyserv'};
    // ---- the boats of the bridge: two or three men to each, by turns at the windlass, at the lashings, resting
    BOATS.forEach(([k,b,q],i)=>{const L=k==='bss'?7.7:k==='bsm'?8.5:9.2;if(i%3!==2)c('b',i%2?'porter':'commoner',q*(L-3.3),b-.5,i%4<2?q*E:-q*E,pale);if(i%3!==1)c('b',i%4?'commoner':'hand',-q*(L-2.3),b+.6,i%4<2?-q*E:q*E*.6,pale)});
    by('gbt').forEach((S,i)=>{g(S,'guard',.2,3.2,i%2?.5:-.6,{k:'nygb'});g(S,'commoner',-.6,-5.6,.4,pale);if(i%2)g(S,'porter',.7,-5.2,-.3,pale)});
    // on the bridge: guards at the rails, officers who look over the work, men who bring and lay turf on the far half
    for(let i=0;i<16;i++){const b=BR.b0+14+i*20.9,q=i%2?1:-1;if(Math.abs(b-BR.m)<4)continue;c('b','guard',q*3.15,b,-q*E,gd)}
    for(const[k,a,b,r,o]of[['official',-.6,BR.m-5,.2,green('nyju')],['officialw',.9,BR.m-4.2,-.5,blue('nyju')],['officialw',-1.7,BR.m-6.2,.6,blue('nyju2')],['servant',-2.4,BR.m-7.6,.3,serv],['hand',1.6,BR.b0+276.6,.2,{k:'nysod'}],['squatter',-1.1,BR.b0+281,1.2,{k:'nysod'}],['hand',-.1,BR.b0+283.4,2.8,{k:'nysod'}],['porter',2.3,BR.b0+288,PI+.3,{k:'nysod'}],['officialw',-2.3,BR.b0+274,.4,blue('nyju2')],['elder',.2,BR.b0+290,PI,{k:'nymok'}]])c('b',k,a,b,r,o);
    w('b','porter',[[1.4,BR.b0+282],[1.7,BR.b0+310],[1.6,N0-4],[2,N0+12],[5,N0+19],[2.6,N0+13],[.4,N0-4],[.2,BR.b0+310],[.2,BR.b0+290]],.1,{k:'nysod'});w('b','porter',[[1.4,BR.b0+286],[1.7,BR.b0+312],[1.6,N0-2],[2,N0+12],[5,N0+18],[2.6,N0+13],[.4,N0-4],[.2,BR.b0+310],[.2,BR.b0+292]],.6,{k:'nysod'});
    w('b','officialw',[[-.9,6],[-1.1,50],[-1,110],[-.9,160],[1.2,160],[1.3,110],[1.2,50],[1,6]],.2,blue('nyju'));w('b','servant',[[-1.7,4],[-1.9,48],[-1.8,108],[-1.7,158],[2,161],[2.1,112],[2,52],[1.8,8]],.19,serv);w('b','commoner',[[-2.2,-8],[-2.3,60],[-2.2,130],[-2.2,190],[-2.3,240],[2.4,240],[2.4,190],[2.3,130],[2.4,60],[2.2,-8]],.7,pale);
    // ---- the gates at both ends
    for(const[b,q]of[[BR.b0-5.6,-1],[N0+5.6,1]])for(const e of[1,-1]){c('b','guard',e*3.3,b,q<0?PI:0,gd);c('b','guard',e*2.1,b+q*.4,q<0?PI:0,gd)}
    // ---- the north sand: officials in their tents, men at the boats, food sellers, people from the city who came to look
    by('tnt').forEach((S,i)=>{g(S,i%2?'merchant':'reader',-.4,-.2,0,i%3===0?green('nytent'):{k:'nytent2'});g(S,'servant',1.6,2.6,-.4,serv)});by('emp').forEach((S,i)=>{if(i%2)g(S,'commoner',.2,-3.4,.6,pale);if(i%3===1)g(S,'porter',-.5,3.6,2.2,pale)});
    for(const[k,a,b,r,o]of[['squatwife',52.2,N0+40.4,PI-.2,{k:'nyfood'}],['commoner',51,N0+36.8,.3,see],['commoner',53.3,N0+36.6,-.3,see],['squatwife',61,N0+39.9,PI,{k:'nyfood'}],['porter',60,N0+36.4,.3,work],['boy',62.4,N0+36.5,-.4,kid],['squatwife',-46,N0+45.4,PI,{k:'nyfood'}],['farmer',-46.8,N0+41.8,.4,see],['yangban',-14,N0+44,PI+.1,see],['yangban',-12.6,N0+45,PI-.1,see],['student',-10.9,N0+44.3,PI,see],['elder',14,N0+43,PI-.2,see],['woman',16.2,N0+43.6,PI,maid],['girl',17.2,N0+43,PI-.2,kid],['boy',15.3,N0+42.4,PI+.2,kid],['granny',18.6,N0+44,PI-.3,see],['peddler',23,N0+42,PI+.3,see],['farmer',27,N0+43,PI,see],['woman',28.4,N0+43.8,PI-.1,maid],['commoner',-27,N0+46,PI+.2,see],['merchant',-28.6,N0+46.8,PI,see],['hand',7.4,N0+19,-1.8,{k:'nysod'}],['squatter',5.3,N0+20.4,1,{k:'nysod'}],['porter',-5.2,N0+20.6,1.9,{k:'nysod'}],['hand',-53.6,N0+37,1.4,serv],['porter',34,N0+39,1.4,work]])c('b',k,a,b,r,o);
    w(0,'porter',[...NORTH.slice(2,6),...NORTH.slice(2,6).reverse().map(([x,z])=>[x+1.4,z+1])],.1,work);w(0,'yangban',[...NORTH.slice(1,6),...NORTH.slice(1,6).reverse().map(([x,z])=>[x-1.5,z-1])],.5,see);w(0,'merchant',[...NORTH.slice(2,5),...NORTH.slice(2,5).reverse().map(([x,z])=>[x-1.2,z-1.4])],.8,see);
    // ---- the temporary palace is made ready: the hall is swept and aired, the kitchen, the office of the bridge
    const Y=s('ybj');g(Y,'servant',-1.1,1.5,2.6,serv);g(Y,'woman',5.4,.6,-1.4,{a:[.42,.55,.48],b:[.30,.36,.52],k:'nygung'});g(Y,'official',-2.9,6.0,.3,green('nyhaeng'));g(Y,'officialw',-1.7,6.4,-.4,blue('nyhaeng'));
    for(const[k,a,b,r,o]of[['guard',-2.3,11.4,0,gd],['guard',2.3,11.4,0,gd],['guard',-8.2,41,0,gd],['guard',-3.8,41,0,gd],['guard',-3.4,68.4,0,gd],['guard',3.4,68.4,0,gd],['hand',6.4,21.5,1.2,work],['servant',-5,23,.6,serv],['woman',-27.5,30.5,-1.2,maid],['squatwife',-12.4,17.4,PI,{k:'nyfood'}],['officialw',-22,27,.2,blue('nyju2')],['student',-20.6,27.6,-.9,{k:'nyseo'}],['porter',8.2,47.6,.8,work],['hand',8.5,52.6,1.5,work],['commoner',7.2,56.6,2.2,{k:'nyox'}],['woman',-15.6,48.6,.3,{k:'nysura'}],['squatwife',-13,49.6,-.6,{k:'nysura'}],['commoner',-11.4,51.6,-1.6,{k:'nysura'}],['porter',-20.4,48.4,-.3,work]])c('p',k,a,b,r,o);
    g(s('smh','p'),'reader',1.4,.2,0,{k:'nyseo'});w('p','servant',[[0,62],[0,54],[-6,44],[-6,34],[-2,26],[0,16],[2,26],[-5,34],[-5,45],[1,55]],.3,serv);w('p','officialw',[[-16,24],[-8,20],[4,20],[8,28],[0,33],[-12,31]],.6,blue('nyhaeng'));
    // ---- the sheds: beams are carried down to the bridge
    by('sto').forEach((S,i)=>{g(S,i%2?'porter':'hand',-3.5+i*1.3,2.5,PI-.2,work);if(i%2)g(S,'officialw',3,4.6,PI,blue('nyju2'))});w(0,'porter',[at('p',60,108),at('p',44,113),at('p',22,118),at('p',-8,125),at('b',1,-18),at('b',1.2,-8),at('b',-.6,-9),at('b',-.8,-19),at('p',-10,126.5),at('p',22,120),at('p',44,115),at('p',58,111)],.15,work);w(0,'porter',[at('p',88,109.6),at('p',60,110),at('p',40,114),at('p',16,120),at('p',40,116),at('p',62,112.6)],.6,work);
    // ---- the shore: inn, ferry, fishermen
    const fe=by('fer');g(fe[0],'porter',-.35,-3.7,-.5,{k:'nysagong'});for(const[k,a,b,r]of[['yangban',-.3,2.7,.2],['woman',.8,1.9,-.4],['peddler',-.8,.8,2.4],['farmer',.6,-.8,.6],['boy',-.3,-1.7,1.2]])g(fe[0],k,a,b,r,{k:'nyride'});g(fe[1],'commoner',.3,-3.6,.6,{k:'nysagong'});by('fsh').forEach((S,i)=>g(S,i%2?'farmer':'elder',-.25,-1.5,i%2?2.6:0,{k:'nyeobu'}));g(s('rsa'),'porter',-.3,-6.3,.5,{k:'nysagong'});by('sma').forEach(S=>g(S,'commoner',.2,-3.2,.5,{k:'nysagong'}));
    const J=s('hst');g(J,'woman',-2.2,3.6,.4,{k:'nyjumo'});for(const[k,a,b,r,o]of[['commoner',-32.6,139.6,PI,see],['peddler',-34.2,139.7,PI-.5,see],['merchant',-45,139,.2,see],['porter',-37.4,140.4,2.4,work],['woman',-72,146,.4,maid],['elder',-74,147.4,.2,see],['peddler',-79.4,149,0,{k:'nyride'}],['farmer',-64.4,137.4,2,{k:'nyox'}],['farmer',-102,145,PI,{k:'nyeobu'}],['farmer',63.6,148,PI,{k:'nyeobu'}],['boy',-58,141,.9,kid],['girl',-57,142.2,-2.4,kid],['squatwife',-64,128,PI,{k:'nyfood'}],['commoner',-63,124.6,.3,see],['granny',-22,140,.3,see],['boy',-21,141.2,.1,kid],['woman',10,136,.5,maid],['elder',12,137,.2,see],['yangban',-27,146,.4,see],['student',-25.6,146.8,.3,see],['porter',87,147,.4,work]])c('p',k,a,b,r,o);
    const back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])];w(0,'porter',back(SHORE.slice(1,9),1.1),.1,work);w(0,'woman',back(SHORE.slice(1,7),-1.1),.4,maid);w(0,'peddler',back(SHORE.slice(3,11),1.2),.7,{k:'nyride'});w(0,'yangban',back(SOUTH.slice(0,6),1.1),.3,see);w(0,'farmer',back(SOUTH.slice(0,7),-1),.8,{k:'nyeobu'});
    // ---- the graves and the two academies
    for(const[k,a,b,r,o]of[['yangban',-3.4,5.4,PI,{k:'nytomb'}],['student',-1.8,6,PI+.1,{k:'nytomb'}],['student',-5,6.2,PI-.2,{k:'nytomb'}],['elder',-20.8,20.6,PI+.5,{k:'nytomb'}],['boy',-22.2,21.4,PI,kid],['hand',9,5.5,2.4,work]])c('t',k,a,b,r,o);
    for(const[f,x,hall,shr]of[['t',-53,'gda','mjs'],['s',0,'gdb','scs']]){const G=s(hall),C=s(shr);g(G,'reader',0,-1.55,0,{k:'nymaster'});for(const[a,b]of[[-2.4,-.5],[-2.4,.7],[2.4,-.5],[2.4,.7],[-1,1.6]])g(G,'reader',a,b,a<-2?E:a>2?-E:PI,{k:'nypupil'});g(C,'yangban',0,3.4,PI,{k:'nyrite'});c(f,'student',x+6,24,-1.2,{k:'nypupil'});c(f,'student',x+4.6,24.6,1.9,{k:'nypupil'});c(f,'hand',x-6,30,.8,serv);c(f,'woman',x+13.4,3.6,1.9,maid);c(f,'squatwife',x-15.6,-1.6,PI,{k:'nyfood'});w(f,'student',[[x,38],[x+1,30],[x+2,20],[x,18],[x-2,20],[x-1,31]],.4,{k:'nypupil'})}}
}
