// The south road about 1800 and the people there: post men and horses at Cheongpa, guards of the two tombs, guests and oxen at the lodge of Itaewon, herdsmen of the livestock office, tile makers.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {D,terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,water,LANE} from './namgyo.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],HS=[.6,1.2];
const EXT={tma:[7.2,7.4,1],tmb:[5.8,6,1],hys:[1.4,.8],mjs:[.45,.45],jmd:[.7,.7],msn:[.5,.4],msm:[.45,1.1],syg:[.4,.9],shr:[.5,.8],psk:[.8,.6],bst:[.3,.2],jjg:[7.4,10.4,1],bga:[3.2,3.2],bgb:[3.4,3.4],wy:[1.3,3],nys:[3.9,3.3],hsg:[3.3,.4],hsa:[1.7,.4],bdr:[2.4,7.6,-2],skd:[8.6,2.5,3],
  sta:R1,stb:R1,tar:R1,fod:R1,rel:[2.5,3],hdo:[2.4,1.3],gto:[2.6,3.3],ogg:[2,1.7],smh:[5,4.1],wel:[2.5,2.5],prv:[1.9,1.6],jrs:[3.3,.8],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],mwl:[2.5,.5],mws:[1.3,.5],hst:[5.2,3,.5],psn:[1.2,.9],ldd:[2.2,1],gsp:[1.6,.8],stk:[2.2,1.3],jig:[.6,.7],crt:[1,2.2],oxa:[.9,1.4],oxb:[.9,1.4],pny:HS,
  oxk:[.9,1.4],oxq:[.9,1.4],oxn:[.9,1.4],shp:[.3,.7],shl:[.3,.7],gtk:[.3,.7],pgk:[.35,.7],pgl:[.9,.9],pfn:[2.5,.2],pfs:[1.3,.2],pfg:[1.3,.3],psd:[5,2.4],pgs:[1.6,1.3],snd:[6.2,6.2],y10:[5,.5],y5:[2.5,.5],y2:[1.25,.5],
  klb:[3.4,5.4,2],kla:[3.4,5.4,2],fwd:[4.7,2.9,.4],tim:[5,1.6,.4],mbj:[6,3.4],dsd:[7,2.6],tlw:[3.1,4.1],tlv:[3.1,4.1],cpt:[5,3.9],clh:[2,2],jsb:[2.4,1.4],tls:[2.2,1],brk:[1.4,.9],ctl:[1,2.2]};
const RAD=[['t',0,50,76],['k',-40,117,20],['u',0,20,40],['c',0,0,46],['b',0,0,14],['i',0,0,40],['j',0,0,44],['n',0,0,38],['w',0,-4,78],['m',-1289,3886,8]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Sro extends Palace{
  constructor(...a){super(...a);this.file='sro';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    t('t',[[-12.4,-11,0,1.45],[-5,-13.6,1,1.4],[4,-14.4,0,1.5],[12.6,-10.6,1,1.4],[13.6,-1,0,1.3],[-13.8,1,1,1.35],[-13,13,0,1.2],[13.2,15,1,1.25],[-12.6,27,1,1.3],[12.8,31,0,1.3],[-12.6,41,0,1.25],[-20,58,1,1.35],[31,60,0,1.4],[-18,76,0,1.3],[32,98,1,1.3],[20,118,0,1.35],[10,124,1,1.25],[-10,112,1,1.3],[-19,126,0,1.35],[31,128,0,1.3],[24,110,1,1.2]]);
    t('u',[[-10,-9,0,1.35],[0,-12.4,1,1.4],[10.4,-8.6,0,1.35],[10.6,5,1,1.25],[-10.4,7,0,1.3],[-9.8,24,1,1.25],[10.4,28,0,1.25],[-9.6,40,0,1.3],[10,52,1,1.2],[-9.4,57,1,1.25]]);t('k',[[-47,111,7,1],[-32,111,6,.95]]);
    t('c',[[-5,-5,2,1.55],[24,-12,7,1],[-30,-19,6,1],[8,27,2,1.35],[-14,31,3,1.1]]);t('b',[[9.6,15,4,1.3],[-8,12,4,1.25],[9,-12,4,1.3],[-7,-11,4,1.2]]);
    t('i',[[-24,10,6,1.15],[-17,12,6,1.05],[-10,13.4,6,1.2],[17,10,6,1.1],[23.6,11,6,1.2],[24,-3,6,1.1],[6,-15,6,1.15],[-7,-15.4,6,1.05],[8.6,10,2,1.4],[-28,-14,6,1.15],[28,2,6,1.1],[-3,-19,6,1.15],[9,-19.5,6,1],[20,-19,6,1.1]]);
    t('j',[[-24.6,13,7,1.05],[-6,16.5,2,1.3],[-28,-10,6,1],[-12,-10.5,3,1.05]]);
    t('n',[[-24,-10,0,1.35],[-24.4,4,1,1.3],[-23.6,15,0,1.25],[24,-14,1,1.35],[24.4,6,0,1.3],[23.8,13,1,1.3],[-12,-24.4,0,1.35],[5.4,-24.6,1,1.3],[14,-24,0,1.3],[-13,24.4,1,1.25],[12,24.2,0,1.3]]);
    t('w',[[-35,30,2,1.25],[-56,16,7,1],[-25,20,4,1.25],[44,26,4,1.35],[58,30,4,1.25],[59,4,2,1.3],[12,33,6,1]]);
    let sd=78;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>box(h[0],h[1])||h[0]>-2200&&h[0]<200&&h[1]>2000&&h[1]<4800),free=(x,z,e)=>!inPlot(x,z,2.6)&&!onLane(x,z,1.8)&&!water(x,z,2)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.8&&Math.abs(q[1]-z)<3.8)&&Math.abs(x+1000-(z>3000?(3000-z)*.11:0))>9;
    const grove=(x0,z0,x1,z1,d,lack,pick,s0,s1)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.8,v=z+(R()-.5)*d*.8,w=R(),c=R();if(w<lack||!free(u,v,1))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.5?0:c<.93?1:3,wood=c=>c<.3?0:c<.55?1:c<.9?3:2,mix=c=>c<.3?6:c<.45?7:c<.7?2:c<.85?3:1,wil=c=>c<.85?4:3;
    grove(-640,3060,-510,3260,13,.5,pine,1.05,1.4);grove(-390,2740,-210,2960,15,.55,c=>c<.75?6:mix(c),.95,1.25);grove(-540,2190,-340,2330,15,.6,wood,.9,1.3);grove(-1420,2780,-1200,3060,22,.66,mix,.85,1.2);grove(-1330,2280,-1230,2720,22,.66,mix,.85,1.2);grove(-1180,4340,-900,4680,24,.66,mix,.9,1.25);grove(-1560,2860,-1420,3000,20,.55,pine,.95,1.3);
    // willows along the stream, in loose rows
    for(const s of D.W.streams){if(!/^만초천/.test(s.n||'')||s.p[1]<2000)continue;for(let i=12;i<s.w.length-60;i+=6+(R()*9|0)){const a=i*2,l=Math.hypot(s.p[a+2]-s.p[a],s.p[a+3]-s.p[a+1])||1,e=R()<.5?-1:1,d=s.w[i]/2+3+R()*3.4,x=s.p[a]-e*d*(s.p[a+3]-s.p[a+1])/l,z=s.p[a+1]+e*d*(s.p[a+2]-s.p[a])/l;if(R()<.3&&!inPlot(x,z,2.6)&&!onLane(x,z,2)&&!water(x,z,1.6)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+1))T.push([x,z,wil(R()),1+R()*.35])}}
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^효창묘|^이태원|^전생서|^와서/,at('t',0,60),90)}
  gone(o){if(o.br)return!!o.br.sro;if(o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return f==='c'||f==='i'||f==='w'||f==='k'||f==='b'}
  garden(x,z){return inPlot(x,z,.4)==='w'?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(tma|jjg|hsg)$/.test(S.k)?N:/^(ox.|pny)$/.test(S.k)?N*.7:/^(shp|shl|gtk|pg.|pf.|tl.|cpt|clh|jsb|brk|wy)$/.test(S.k)?N*.45:/^(ogg|wel|mwl|mws|msn|msm|syg|shr|hys|jmd|psk|y10|y5|y2|hsa)$/.test(S.k)?N*.6:/^(jig|psn|stk|jrs|gsp|ldd|bst|prv)$/.test(S.k)?N*.5:N*.75}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=2309;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(FR[f]?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,FR[f]?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const green=k=>({a:ROBE.green,g:1,k}),blue=k=>({a:ROBE.blue,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.66,.70],k:'srmaid'},kid={k:'srkid'},load={k:'srload'},see={k:'srsee'},road={k:'srroad'},tomb={k:'srtomb'},post={k:'srpost'},clerk={k:'srclerk'},inn={k:'srinn'},herd={k:'srherd'},rite={k:'srrite'},tile={k:'srtile'},clay={k:'srclay'},fire={k:'srfire'},food={k:'srfood'};
    // ---- the two tombs: guards, a servant who sweeps, a visiting official with attendants
    many([['t','guard',-3.4,129.6,0,tomb],['t','guard',3.4,129.6,0,tomb],['t','hand',-7.4,52,1.2,tomb],['t','servant',8.6,90,-2.2,tomb],['t','guard',-8.2,8.6,.5,tomb],['t','official',-1.6,98,PI,green('srvis')],['t','officialw',1.4,100.4,PI-.2,blue('srvis')],['t','servant',3.2,102.4,PI+.2,{k:'srserv'}],['t','reader',11.4,77.4,2.7,see],
      ['k','servant',-37,118.6,.5,tomb],['k','squatwife',-45.6,122.4,1,food],['k','woman',-34.2,119.8,-.6,maid],['k','boy',-38.6,123.6,2.1,kid],['u','guard',-7.4,9.4,.6,tomb],['u','elder',2.2,19,PI,see],['u','servant',3.4,20.2,PI-.2,{k:'srserv'}]].map(q=>q));
    w('t','guard',[[-10,48],[-12,24],[-11.6,10],[-11.8,24],[-9,50],[-14,70],[-12,96],[-4,116],[-7,100],[-11,74]],.2,tomb);w('m','servant',back(LANE[2][0].slice(3,9),1.1),.4,{k:'srserv'});w('m','farmer',back(LANE[2][0].slice(2,7),-1),.8,load);
    // ---- post station: horses are changed for a courier
    many([['c','guard',-3,20.6,0,post],['c','guard',3.1,20.6,0,post],['c','hand',-11.4,4.6,2.6,post],['c','farmer',-7,4.8,PI,post],['c','officialw',-3.6,7,-1.9,green('srcour')],['c','officialw',2.4,-7.4,.4,blue('srclerk')],['c','hand',13.4,4.4,.3,post],['c','boy',17,-3.4,.7,kid],['c','porter',-15.4,-7.2,2.4,load],['c','commoner',-18,-5.4,1.1,post],['c','squatter',-14,-9.6,.6,post],['c','woman',11.2,-8,2.2,maid],['c','watergirl',9.6,-6.4,-.8,maid],['c','commoner',5.8,-1.2,-.6,post]]);g(s('smh','c'),'reader',1.4,.2,0,clerk);
    w('c','hand',[[-20,10],[-20,-2],[-14,-5],[-4,-3.6],[4,1],[16,2],[19,10],[10,13],[-2,14],[-12,12.4]],.3,post);w('c','officialw',[[0,42],[0,26],[0,14],[1.4,2],[2.8,2],[2,14],[1.8,26],[1.8,42]],.6,green('srcour'));
    w('m','porter',back(LANE[0][0].slice(4,11),1.3),.1,load);w('m','merchant',back(LANE[0][0].slice(5,10),-1.2),.5,road);w('m','woman',back(LANE[0][0].slice(3,8),1),.8,maid);w('m','farmer',back(LANE[3][0].slice(0,4),1),.3,load);w('m','peddler',back(LANE[3][0].slice(2),1),.7,road);
    // ---- Baedari
    many([['b','elder',-3.9,10.4,.7,see],['b','boy',1.5,2.4,1.5,kid],['b','girl',1.5,1.2,1.3,kid],['b','squatwife',5.2,8.6,-.4,maid],['b','peddler',-3.4,-10.6,2.6,road]]);w('b','porter',[[-.9,-26],[-.8,-9],[-.8,8],[-.9,24],[.6,24],[.5,8],[.5,-9],[.4,-26]],.15,load);w('b','woman',[[-.4,25],[-.3,8],[-.3,-8],[-.4,-25],[1,-25],[.9,-8],[.9,8],[1,25]],.6,maid);
    // ---- the lodge
    g(s('hst','i'),'woman',-2.2,3.6,.4,{k:'srjumo'});many([['i','merchant',-15,1.4,2.6,inn],['i','peddler',-17.8,.9,.9,inn],['i','commoner',-9,2.4,3,inn],['i','farmer',-11.6,2.2,.4,inn],['i','yangban',12.8,1.6,2.8,inn],['i','student',15.4,1.5,-2.8,inn],['i','hand',-3.6,1,.4,inn],['i','boy',-1.4,.6,-.3,kid],['i','farmer',3.4,7,-1.7,inn],['i','woman',6,-.6,1,maid],['i','porter',11.8,5,-1.2,load],['i','squatwife',-20,-10.8,.4,food],['i','squatter',20.4,2.6,-.9,inn],['i','elder',9.6,11.4,.2,see],['i','monk',-7.4,18.6,.9,road],['i','granny',21.4,-11,-.5,food]]);g(s('smh','i'),'reader',1.4,.2,0,inn);
    w('m','merchant',back(LANE[4][0].slice(0,6),1.2),.1,road);w('m','porter',back(LANE[4][0].slice(2,7),-1.1),.45,load);w('m','farmer',back(LANE[4][0].slice(6),1),.75,load);w('m','woman',back(LANE[4][0].slice(4,9),1),.3,maid);
    // ---- the livestock office
    many([['j','guard',-18.4,23.4,0,herd],['j','officialw',-14,8,1.2,green('srjs')],['j','servant',-12.6,6.4,1.5,herd],['j','hand',-3.2,-7,.8,herd],['j','farmer',3.6,-6.8,-1.6,herd],['j','commoner',9.4,-6.4,2.6,herd],['j','boy',15.6,-3.4,2.8,kid],['j','hand',22.2,-6.4,1,herd],['j','farmer',13,10.6,.4,herd],['j','squatter',3.2,13.4,.8,herd],['j','porter',-23,10,2.2,load],['j','woman',-7.2,-1.4,-1.4,maid]]);g(s('smh','j'),'reader',1.4,.2,0,{k:'srjs'});
    w('j','hand',[[-20,13],[-10,11],[-3,2],[8,-2.4],[20,-2.2],[26,-2],[20,-1],[8,-1],[-2,3.6],[-9,13],[-17,16]],.2,herd);w('m','commoner',back(LANE[6][0],1),.5,herd);w('m','woman',back(LANE[6][0].slice(1),-1),.1,maid);
    // ---- the altar: cleaned and watched, no rite today
    many([['n','guard',-2.8,23.4,0,rite],['n','guard',2.8,23.4,0,rite],['n','hand',8,8.6,2.2,rite],['n','servant',-8.6,-7,.9,rite],['n','official',-1.2,8.8,PI,blue('srrite')],['n','officialw',.8,9.4,PI-.2,green('srrite')]]);w('m','elder',back(LANE[5][0],.9),.3,see);
    // ---- tile works
    for(const S of by('mbj')){g(S,'hand',-2.6,.6,.2,tile);g(S,'commoner',2.2,.4,-.3,tile);g(S,'porter',-4.9,3.6,.8,clay)}by('cpt').forEach((S,i)=>{g(S,'boy',-2.6,1.4,1.2,{k:'srox'});if(!i)g(S,'farmer',5.9,1,-E,clay)});by('kla').forEach((S,i)=>{g(S,'hand',-.9,7.2,PI,fire);if(!i)g(S,'commoner',1.6,7.8,PI-.4,fire);g(S,'porter',3.4,8.4,-2.4,fire)});by('klb').forEach((S,i)=>{if(i<2){g(S,'porter',1.4,7.4,PI,tile);g(S,'hand',-1.6,8.2,.6,tile)}});
    for(const S of by('jsb')){g(S,'elder',-.6,-1.9,0,{k:'srjap'});g(S,'squatter',3.2,.4,-E,{k:'srjap'})}by('clh').forEach((S,i)=>g(S,i%2?'farmer':'hand',2.4,.8,-E,clay));by('ctl').forEach((S,i)=>{g(S,'porter',-1.6,-.6,E,tile);if(!i)g(S,'hand',1.7,.8,-E,tile)});
    many([['w','hand',-16,12.4,1,tile],['w','commoner',-1.4,16,2.1,tile],['w','farmer',8.4,20.6,-1,tile],['w','officialw',28,16.4,1.9,green('srwa')],['w','servant',26.6,17.2,2.2,{k:'srserv'}],['w','merchant',40,23.6,-1.7,road],['w','squatwife',17.4,3,.6,food],['w','commoner',19.8,3.4,-2,tile],['w','porter',16.6,.4,.5,tile],['w','guard',-41.4,34.6,0,{k:'srserv'}],['w','woman',-36,22,2.8,maid],['w','squatter',50,-20.6,-1,clay],['w','boy',54,14,-1.2,kid],['w','girl',55,13,-1.6,kid]]);g(s('smh','w'),'reader',1.4,.2,0,{k:'srwa'});
    w('w','porter',[[30,-10],[20,-9],[4,-8.6],[-14,-8.6],[-30,-9],[-30,-7.2],[-14,-7],[4,-7],[20,-7.2],[30,-8.4]],.1,clay);w('w','hand',[[-46,-24],[-26,-22.4],[-10,-22.6],[6,-23],[14,-14],[16.6,4],[17,16],[19,16],[18.4,4],[16,-13],[8,-21],[-10,-20.6],[-26,-20.6],[-46,-21.6]],.45,tile);w('w','porter',[[-28,4],[-28,20],[-27,32],[-10,33.6],[10,33.4],[30,26],[30,24.4],[10,31.6],[-10,31.6],[-25,30],[-26,18],[-26,4]],.7,tile);w('m','merchant',back(LANE[8][0].slice(0,4),1),.2,road);w('m','porter',back(LANE[9][0].slice(2,9),1),.5,load);w('m','farmer',back(LANE[9][0].slice(5,9),-1),.9,load)}
}
