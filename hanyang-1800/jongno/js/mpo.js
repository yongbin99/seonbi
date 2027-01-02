// The Mapo road and the islands in early summer 1800 and the people there: keepers of two tombs, the sick and those who cook for them, jar makers, distillers and their customers, the boat carpenters of Bamseom, herdsmen on Yeouido.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {D,terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,LANE,MUL} from './mapo.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={tma:[7.3,7.4,-1],tmb:[3.4,3.4],msn:[.7,.6],msm:[.6,1.3],syg:[.6,1],shr:[.6,1],mjs:[.5,.5],hys:[1.6,1],jmd:[.9,.9],jjg:[5.4,7,2.4],psu:[.6,.5],bgy:[3,3],wy:[1.2,3.1],hsa:[2.6,.8],
  okl:[3.5,11.9,.5],okm:[3.5,11.4,.5],jfa:[3.6,2.8],jfb:[3.4,1.6],ptw:[6.3,3.6],smj:[4,2.6],smk:[2.5,2.1],sjg:[6.5,3.6],stb:[5.2,3.4],nrk:[2.3,.7],sob:[1.6,.8],hwg:[4.8,2.4],bym:[1.6,1.7],byn:[1.6,1.9],gru:[4.8,3.3],
  bfa:[2.7,6.6],bfb:[3.9,7.6],bfc:[4.1,8],swp:[2.9,1],plk:[2.7,3.1],wks:[5.3,3.9],brc:[23.2,9,-3],brd:[15.2,7,-3],clc:[4.2,2.2],rka:[1.5,1.5],rkb:[1.5,1.5],bgd:[2.9,2.9],hay:[1.6,1.6],wht:[1.9,2.3],mlb:[1.5,.9],
  psd:[5,2.4],shp:[.3,.7],shl:[.3,.7],gtk:[.3,.7],pfn:[2.5,.2],pfs:[1.3,.2],pfg:[1.3,.3],oxk:[.9,1.4],vgt:[3.9,3.1],fwd:[4.7,2.9,.4],tim:[5.2,1.8,.4],
  fer:[1.8,7.6,-.7],gpk:[1.7,5.2],sma:[1.6,7.6,-.5],fsh:[1.1,4.2,-.4],rup:[1.9,10.5,-.6],raf:[2.1,14.4],net:[2.7,1.1,.4],drk:[2.9,.8],
  flg:[1.2,.9],psn:[1.2,.9],hst:[5.2,3,.5],hhb:[3.6,2.4],hhc:[4.6,2.4],hha:[4.7,2.4],ldd:[2.2,1],jig:[.6,.7],oxa:[.9,1.4],oxb:[.9,1.4],crt:[1,2.2],pny:[.6,1.1],gsp:[1.6,.8],stk:[2.2,1.3],jrs:[3.3,.8],mwl:[2.5,.5],mws:[1.3,.5],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],
  smh:[5,4.1],sta:[3.9,3],rf:[.7,2.9],ra:R1,rb:R1,rc:R2,rh:[2.6,3],wel:[2.5,2.5],prv:[1.9,1.6],ogg:[2,1.7]};
const RAD=[['u',0,46,66],['k',0,0,20],['i',0,0,40],['s',0,46,66],['h',0,0,20],['o',0,14,42],['b',0,0,38],['',-4180,400,80],['l',0,-10,50],['y',0,0,72],['',-4880,3360,160],['',-5200,3370,90],['c',0,0,50],['p',0,0,50],['e',0,-10,30],['',-5700,4160,150],['',-6040,4200,60],['',-5420,4320,40]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Mpo extends Palace{
  constructor(...a){super(...a);this.file='mpo';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    for(const[x,z,s]of MUL)T.push([x,z,6,s]);
    const tomb=[[-13,-8,0,1.45],[-6,-13,1,1.4],[3,-13.6,0,1.5],[11.6,-12.6,1,1.45],[14,-2,0,1.35],[-14,3,1,1.4],[-14.4,16,0,1.3],[14.6,18,1,1.3],[-15.6,30,1,1.35],[16,33,0,1.3],[-18.6,46,0,1.3],[19.6,50,1,1.3],[24,68,0,1.4],[24,84,1,1.35],[-24,70,1,1.35],[-25,86,0,1.3],[15,96,0,1.35],[-20,101,1,1.3]];t('u',tomb);t('s',tomb.map(([a,b,k,s])=>[-a,b+.8,1-k,s]));
    t('k',[[16.8,4,7,1],[-17,-5,6,1.05],[6,-14.6,1,1.3],[-7,-15,0,1.3]]);t('h',[[-16.8,3,7,1],[17,-3,2,1.3],[-6,-15,1,1.3]]);t('i',[[-33.6,10,2,1.4],[33.6,-8,4,1.25],[-10,20,7,1.05],[-33,-16,3,1.25],[13,33,2,1.45],[33.8,18,6,1]]);
    t('o',[[-39,30,4,1.3],[39,18,2,1.4],[38.6,36,7,1],[-38,2,3,1.25],[30,-4,1,1.3],[-30,-10,0,1.25],[0,-17,1,1.3],[9,44,4,1.3]]);t('b',[[-34,10,2,1.45],[-33.6,-14,7,1],[34,-10,4,1.3],[10,29,4,1.35],[-12,28.4,2,1.3],[20,20,6,1]]);
    // Bamseom: willows along the landing and the edge of the sand, old trees by the shrine and in the village
    t('l',[[-46,-20,4,1.4],[-38,-33,4,1.3],[45,-12,4,1.35],[38,-30,4,1.4],[26,-34,2,1.35],[-22,-36,4,1.25]]);t('y',[[-69,-20,4,1.4],[-70,4,4,1.3],[69,-16,4,1.35],[70,10,4,1.25],[2,-36,2,1.45],[-30,-37,4,1.3],[34,-37,4,1.35]]);t('c',[[-14,-26,0,1.2],[12,-20,1,1.15],[20,-2,0,1.05],[-22,2,1,1.1],[4,8,0,1],[-34,-14,2,1.2],[24,-26,3,1.1],[-6,14,1,.95]]);t('g',[[-9,3,2,1.7],[8.4,-4,1,1.3]]);
    t('e',[[-28,-16,4,1.35],[29,-10,4,1.4],[36,-30,4,1.3],[-36,-34,4,1.3]]);t('p',[[-38,10,2,1.3],[38,-12,4,1.3],[38.4,14,3,1.2],[-12,25,4,1.25]]);t('',[[-6050,4214,1,1.15],[-6070,4190,0,1.2],[-6010,4226,0,1.1],[-6000,4172,1,1.15],[-3492,478,2,1.45],[-4192,438,2,1.35]]);
    let sd=1764;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>-6200&&h[0]<-1900&&h[1]>200&&h[1]<4400),SEE=[[-4980,3240,14],[-4590,3372,9],[-6020,4185,9],...[16,30,46,64,84,104].map((d,i)=>[-6028.6+d*.995,4195.4+d*.094,7+i*2.2])],free=(x,z,e)=>!SEE.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2])&&!inPlot(x,z,2.6)&&!onLane(x,z,1.9)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6);
    const grove=(x0,z0,x1,z1,d,lack,pick,s0,s1,lo=3.4,hi=1e9)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.85,v=z+(R()-.5)*d*.85,w=R(),c=R();if(w<lack||!free(u,v,.8))continue;const h=terrainH(u,v);if(h<lo||h>hi)continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},wood=c=>c<.42?0:c<.84?1:3,mix=c=>c<.4?6:c<.55?7:c<.75?2:c<.9?3:1,wil=c=>c<.9?4:3,ill=c=>c<.6?4:c<.8?6:c<.92?2:7;
    grove(-2640,565,-2440,742,11.5,.2,wood,.95,1.4);grove(-4036,215,-3830,415,11.5,.2,wood,.95,1.4);
    grove(-5330,3225,-4480,3290,19,.45,wil,1,1.35,3.2,5.6);grove(-5330,3420,-4800,3540,21,.5,wil,1,1.4,3.2,5.4);grove(-5190,3290,-4690,3470,21,.5,ill,.85,1.25);
    grove(-6400,3900,-4700,4320,46,.6,wil,1,1.4,3.2);grove(-6130,4110,-5950,4290,20,.55,wood,.9,1.25,11);grove(-5880,3990,-5690,4160,20,.5,ill,.85,1.25);
    grove(-2480,810,-2360,940,20,.5,mix,.85,1.25);grove(-2390,1470,-2170,1620,22,.5,mix,.85,1.25);grove(-3150,2690,-2930,3050,22,.5,mix,.85,1.25);grove(-2930,2690,-2800,3020,22,.5,mix,.85,1.25);grove(-3830,515,-3700,630,20,.5,mix,.85,1.25);grove(-4260,440,-3920,650,24,.5,mix,.85,1.25);grove(-4430,1100,-3660,2540,46,.55,mix,.9,1.35);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^의소묘/,at('u',0,60),90);this.clear(/^선희묘/,at('s',0,60),90)}
  gone(o){if(o.br)return!!o.br.jah&&box(o.x,o.z);if(o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return f==='o'||f==='k'||f==='b'||f==='i'||f==='h'||f==='g'}
  garden(x,z){return 0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(tm.|jj.|bg.|hwg|okl|okm|bf.|br.)$/.test(S.k)?N:/^(r..|ptw|sjg|stb|gru|wks|h...|smh|sta|psd|wht|hay|fer|sma|rup)$/.test(S.k)?N*.8:/^(w\d+|mw.|pf.|rf|gsp|psn|jig|ldd|pny|flg|jrs|prv|stk|clc|ogg|wel|wy|rk.|mjs|shp|shl|gtk|mlb|nrk|sob)$/.test(S.k)?N*.5:N*.62}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f]?FR[f].of(x,z):[x,z]}
  stand(F){let n=7213;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(FR[f]?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(f===undefined||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,FR[f]?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f,i=0)=>by(k,f)[i],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const green=k=>({a:ROBE.green,g:1,k}),blue=k=>({a:ROBE.blue,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.66,.70],k:'mpmaid'},wife={a:[.93,.92,.86],b:[.50,.55,.52],k:'mpwife'},sick={a:[.84,.82,.74],b:[.62,.58,.50],k:'mpsick'},kid={k:'mpkid'},tomb={k:'mptomb'},load={k:'mpload'},clay={a:[.72,.62,.50],b:[.56,.47,.38],k:'mpclay'},still={a:[.90,.86,.76],b:[.46,.42,.38],k:'mpstill'},shop={k:'mpbuy'},carp={k:'mpcarp'},saw={k:'mpsaw'},herd={k:'mpherd'},boat={k:'mpboat'},road={k:'mproad'},cook={k:'mpcook'},vill={k:'mpvill'},eat={k:'mpeat'};
    // ---- the two tombs
    many([['u','guard',-4.2,97,.2,tomb],['u','hand',9,79,-.6,tomb],['u','official',-.8,84.4,PI,green('mpvis')],['u','servant',.9,87.2,PI,{k:'mpserv'}],['u','guard',-9,55,.2,tomb],['k','servant',-2,5,.5,tomb],['k','squatwife',-10.6,1.4,1,maid],['k','woman',5,3,-.6,maid],['s','guard',4.2,97.6,-.2,tomb],['s','hand',-9.6,78,.6,tomb],['s','officialw',-.8,84.4,PI,blue('mpvis')],['s','boy',.8,87.2,PI,kid],['h','servant',3,5,.5,tomb],['h','woman',-4,3,-.6,maid],['h','squatwife',9.8,1.6,-1,maid]]);g(s('smh','k'),'reader',1.4,.2,0,tomb);g(s('smh','h'),'reader',1.4,.2,0,tomb);
    w('u','guard',[[-10,56],[-9,40],[-8.6,20],[-9.4,40],[-12,56],[-10,68],[-10,84],[-8,98],[-9.4,84]],.2,tomb);w('s','guard',[[10,56],[9,40],[8.6,20],[9.4,40],[12,56],[10,66],[11,62]],.5,tomb);
    // ---- the infirmary
    many([['i','guard',-3.2,27,0,tomb],['i','officialw',-4,10.6,.4,green('mpdoc')],['i','servant',-2.4,11.4,-2.3,sick],['i','woman',-1,12.4,-2.6,sick],['i','porter',20,12,2,load],['i','granny',9,9.6,2.4,sick],['i','squatter',7.4,9.4,.6,sick],['i','boy',10.4,8.6,-1.2,sick],['i','servant',-6,-9.4,2.9,cook],['i','squatter',-23,-16.6,-.6,sick],['i','elder',-2,-17.4,.8,sick],['i','hand',12,-17,2.6,load]]);g(s('smh','i'),'reader',1.4,.2,0,{k:'mpclerk'});
    {const G=s('gru');g(G,'woman',-2.3,1.0,PI,cook);g(G,'hand',.2,.9,PI,cook);g(G,'squatwife',2.2,0,PI,cook);g(G,'servant',-3.9,2.1,1.9,sick)}by('bym').concat(by('byn')).forEach((S,i)=>{if(i%3===0)g(S,i%2?'squatwife':'squatter',.3,2.3,i%2?PI:.3,i%2?cook:sick);if(i%4===1)g(S,'woman',-.3,2.5,PI,cook)});
    w('i','servant',[[0,28],[0,20],[1,10],[14,8],[1,10],[-5,-2.6],[-5,-8],[-17,-9.4],[-4,-9],[-5,-2],[0,10],[0,20],[.8,28]],.4,cook);
    // ---- the jar makers
    {const O=s('okl');g(O,'squatter',-1.4,13.1,2.6,clay);g(O,'hand',1.6,13.2,-2.4,clay);g(O,'elder',3,14.6,-2.3,clay)}by('ptw').forEach((S,i)=>{g(S,'squatter',-3.4,.5,PI,clay);if(i)g(S,'squatter',2.2,.5,PI,clay);g(S,'squatter',-.6,.5,PI,clay);g(S,i?'boy':'hand',3.0,2.2,.3,clay)});
    by('jfa').forEach((S,i)=>{g(S,i%2?'hand':'porter',4.3,.3,-E,clay);i===1&&g(S,'squatwife',0,3.3,PI,clay)});by('jfb').forEach((S,i)=>{i<2&&g(S,i?'merchant':'hand',i?1:-1,2.3,PI,i?shop:clay)});many([['o','merchant',12,24.4,.4,shop],['o','porter',16,25.6,-1.9,load],['o','servant',7.6,29,2.2,load],['o','boy',0,26.6,.8,kid],['o','girl',1,25.8,-1.4,kid]]);by('psn','o').forEach(S=>{g(S,'squatter',-1.7,0,E,eat);g(S,'merchant',.9,1.4,PI-.3,eat)});
    w('o','porter',[[36,39],[26,35.8],[17,34.8],[9,32.2],[4,28.6],[3,20],[4.4,28.2],[9.4,31.6],[17,35.4],[26,36.4],[36,39.6]],.2,load);w('o','hand',[[-20,30],[-20,23],[-19,15],[-18.6,13.4],[-19,16],[-19.6,23],[-19,30]],.6,clay);
    // ---- the distillers
    {const J=s('sjg');g(J,'woman',-3.9,.35,PI,still);g(J,'hand',-1.1,.3,PI,still);g(J,'squatter',3.9,.45,PI,still)}{const B=s('stb');g(B,'woman',-2.4,.2,PI,still);g(B,'squatwife',-2.6,2.5,PI,still);g(B,'squatwife',.4,2.5,PI,still);g(B,'hand',-.2,.25,PI,still)}by('nrk').forEach((S,i)=>g(S,i?'woman':'elder',.6,1.4,PI,still));
    by('sob').forEach((S,i)=>{g(S,i?'squatwife':'squatter',0,-1.1,0,shop);g(S,i?'yangban':'merchant',-.6,1.9,PI,shop);i||g(S,'farmer',.7,2.1,PI-.2,shop)});by('psn','b').forEach((S,i)=>{g(S,i?'squatter':'merchant',-1.7,0,E,eat);g(S,'merchant',1.7,.1,-E,eat)});many([['b','porter',2,20,.5,load],['b','servant',19.4,8,-E,load],['b','merchant',-3,25.6,.3,road],['b','boy',-14,11,1.3,kid],['b','servant',-11,-9.2,-.5,still],['b','squatwife',2.4,2.6,2.2,still],['b','squatwife',4.0,3.4,-2.4,still],['b','girl',5.2,1.6,-.6,kid],['b','farmer',-12.6,15.6,.9,load]]);by('smj').forEach((S,i)=>g(S,i%2?'woman':'hand',-4.7,i-1,E,still));
    w('b','hand',[[0,27],[0,18],[-1,8],[-13,0],[-12,-9],[2,-9.4],[6,-3],[6,6],[1,12],[.6,27]],.3,load);
    w('_','porter',back(LANE[9][0],1),.3,load);w('_','farmer',back(LANE[10][0],.9),.5,road);w('_','merchant',back(LANE[12][0].slice(0,5),.3),.2,road);w('_','yangban',back(LANE[0][0].slice(0,6),.9),.4,road);w('_','woman',back(LANE[0][0].slice(2,8),-.9),.7,maid);w('_','farmer',back(LANE[4][0].slice(0,6),.5),.3,road);w('_','girl',back(LANE[7][0].slice(0,5),.7),.6,maid);w('_','peddler',back(LANE[8][0].slice(0,5),1),.2,road);w('_','farmer',back(LANE[8][0].slice(5,10),-1),.6,load);
    // ---- mulberries of Yeonhui, and the tavern on the way
    by('mlb').forEach((S,i)=>{g(S,i%2?'woman':'squatwife',-.6,1.1,PI,maid);i%2||g(S,'girl',.8,1.4,PI-.5,kid)});many([['','woman',-4230,388,.9,maid],['','squatwife',-4262,404,2,maid],['','elder',-4196,434,-.4,vill]]);by('hst','').forEach(S=>g(S,'woman',-2.2,3.6,.4,{k:'mpjumo'}));by('psn','').forEach((S,i)=>{g(S,'merchant',-1.7,0,E,eat);i&&g(S,'squatter',1.7,.1,-E,eat)});
    // ---- Bamseom
    many([['l','hand',-2.6,-1.4,2.6,boat],['l','merchant',2.8,-4,-.5,boat],['l','yangban',3.8,-5.4,-.2,boat],['l','servant',4.9,-4.4,-.4,load],['l','farmer',21,-3.4,.3,boat],['l','girl',-10,-16,1.2,kid],['l','boy',-9,-17,-1.3,kid],['l','dog',-11,-15,.4,kid]].filter(q=>q[1]!=='dog'));by('net').forEach((S,i)=>g(S,i%2?'squatter':'squatwife',-1.4,1.5,PI,boat));by('hst','l').forEach(S=>g(S,'woman',-2.2,3.6,.4,{k:'mpjumo'}));by('psn','l').forEach(S=>{g(S,'squatter',-1.7,0,E,eat);g(S,'farmer',.8,1.5,PI-.3,eat)});
    by('bfa').forEach(S=>{g(S,'hand',-2.2,-1.5,E,carp);g(S,'hand',2.2,1.8,-E,carp);g(S,'squatter',2.1,-3.6,-E,carp);g(S,'squatter',-2.2,3.6,E,carp)});by('bfb').forEach((S,i)=>{g(S,'hand',2.75,-1.4,-E,carp);g(S,'hand',-2.55,4.6,E,carp);i||g(S,'elder',4.6,4.9,-2,carp);g(S,'squatter',4.5,-5.2,-E,carp)});by('bfc').forEach(S=>{g(S,'squatter',-2.5,-2.6,E,carp);g(S,'hand',2.5,.8,-E,carp);g(S,'squatwife',2.6,5.4,-E,{k:'mpcaulk'});g(S,'yangban',-5.2,3.4,E,shop);g(S,'merchant',-5,4.7,E,shop)});
    by('swp').forEach(S=>{g(S,'hand',-.58,-.95,0,saw);g(S,'hand',-.58,.95,PI,saw)});by('wks').forEach((S,i)=>{g(S,'squatter',-2.7,1.05,PI,carp);g(S,'squatter',-.4,1.05,PI,carp);g(S,'hand',1.3,3.9,PI,carp);i||g(S,'squatter',3.2,-.3,-2.6,carp)});by('plk').forEach((S,i)=>i%2&&g(S,'porter',-1.7,1,E,load));many([['y','boy',14,-4,2.5,kid],['y','woman',3.4,-12.6,.4,wife],['y','porter',-26,-8,.9,load]]);
    w('y','porter',[[-50,-10],[-34,-4],[-27,16],[-10,24],[12,24],[22,13],[38,13],[22,14],[11,25],[-11,25],[-28,17],[-36,-3],[-51,-9]],.2,load);w('_','watergirl',back([...LANE[13][0].slice(1,6)],.8),.3,maid);w('_','woman',back(LANE[13][0].slice(3,9),-.8),.6,wife);w('_','farmer',back(LANE[14][0],.7),.4,vill);w('_','hand',back(LANE[15][0],.7),.5,carp);
    g(s('bgd'),'granny',-.3,2.9,PI,{k:'mppray'});g(s('bgd'),'woman',.7,3.1,PI,{k:'mppray'});many([['','farmer',-5056,3302,2.6,vill],['','squatwife',-5116,3324,1,vill],['','squatwife',-4876,3326,-2,vill],['','boy',-5230,3430,-.5,herd],['','elder',-4948,3356,.9,vill],['','girl',-4866,3377,1,kid],['','boy',-4865,3378.4,2.6,kid]]);
    // ---- Yeouido
    many([['p','hand',-20,-3,2.4,herd],['p','officialw',-3.2,7,-.6,green('mpinsp')],['p','servant',-4.6,8.4,2.5,herd],['p','hand',17,-3,2.8,herd],['p','boy',9,5,1,herd],['p','woman',-9.6,16,.6,wife],['p','porter',26,8.6,.9,load],['e','hand',.9,-1.4,2.8,boat],['e','farmer',4,-5,-.4,boat],['','boy',-5691,4184,.6,herd],['','hand',-5724,4200,1.4,herd],['','elder',-5733,4188,.9,herd],['','boy',-5554,4071,-1,herd],['','hand',-5410,4312,2.2,herd],['','boy',-5969,4322,.4,herd],['','boy',-6030,4196,1.2,herd]]);
    w('_','farmer',back(LANE[16][0].slice(1,6),.8),.3,herd);w('_','porter',back(LANE[18][0].slice(0,4),.9),.5,load)}
}
