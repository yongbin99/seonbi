// The east road about 1800 and the people there: travellers on the two bridges, vegetable growers, herdsmen of the royal pasture, raftsmen, porters and tax clerks at the landing of Ttukseom.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,WALL,HORSE,LANE} from './salgoji.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],H=[.45,1.15];
const EXT={sga:[3.3,7,-4.5],sgb:[3.3,5.3,-4.5],sge:[5.2,4.4,-4.5],hwa:[14.6,14.6],alt:[4.8,4.8],pwa:[5.1,.6,-1.5],pwb:[2.6,.6,-1.5],pgt:[3.2,.7],hga:H,hgb:H,hgc:H,hgd:H,hgf:H,hge:[1.4,1.15],vga:[3,4.5],vgb:[3,4.5],vgc:[3,4.5],hut:[1.5,1.5],
  hst:[5.2,3,.5],psn:[1.2,.9],ldd:[2.2,1],gsp:[1.6,.8],stk:[2.2,1.3],mwl:[2.5,.5],mws:[1.3,.5],oxa:[.9,1.4],oxb:[.9,1.4],pny:[.6,1.1],jig:[.6,.7],crt:[1,2.2],fer:[1.8,7.6,-.7],fsh:[1.1,4.2,-.4],rsa:[1.9,10.5,-.6],sma:[1.6,7.6,-.5],raf:[2.4,9.6,-.5],rwo:[1.9,10.5,-.6],rup:[1.9,10.5,-.6],tim:[5,1.6,.4],net:[2.7,1.1,.4],fwd:[4.7,2.9,.4],smh:[5,4.1],ogg:[2,1.7],wel:[2.5,2.5],prv:[1.9,1.6],jrs:[3.3,.8]};
const RAD=[['b',0,0,44],['y',0,0,26],['f',0,0,40],['m',0,0,44],['n',0,0,24],['',5690,2060,60],['',5480,2060,50],['',5840,2150,60],['h',0,0,40],['u',-60,-10,54],['u',50,-10,60],['u',4,-53,20]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Sal extends Palace{
  constructor(...a){super(...a);this.file='sal';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    // old zelkovas at the pavilion; pines behind the altars; willows at the water
    t('h',[[-21.5,15,2,1.95],[-21,-15,2,1.35],[20,-19,2,1.45],[24,9,2,1.4],[4,-24,2,1.3],[-36,-4,3,1.2],[36,-14,1,1.25]]);t('n',[[-15,-9,2,1.3],[20,7.6,4,1.2],[-22,4,6,1]]);t('f',[[36,4,4,1.15],[-36,-10,7,1],[37,-18,6,1]]);
    t('m',[[-36,-13,0,1.35],[-26,-14.5,1,1.3],[-15,-13,0,1.4],[-4,-15,1,1.25],[7,-13.4,0,1.3],[18,-14.6,1,1.35],[29,-13,0,1.3],[39,-11,1,1.2],[43,2,0,1.25],[-43,3,1,1.2]]);
    t(0,[[5566,1806,4,1.3],[5538,1808,4,1.2],[5508,1803,4,1.3],[5476,1806,4,1.15],[5626,1802,4,1.25],[5656,1805,4,1.2],[5692,1800,4,1.3],[5570,1914,4,1.25],[5546,1922,4,1.15],[5630,1918,4,1.3],[5668,1922,4,1.2],[5700,1916,4,1.3],[5738,1920,4,1.2],[5790,1926,4,1.25],[5500,1926,4,1.2],[5450,1932,4,1.3],[3328,-90,4,1.2],[3376,-92,4,1.15],[3330,-26,4,1.25],[3374,-24,4,1.1],[3420,-30,4,1.2],[3290,-88,4,1.1]]);
    let sd=77;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>box(h[0],h[1])||h[0]>5000||h[0]>3200&&h[0]<4000&&h[1]>-400&&h[1]<500),free=(x,z,e)=>terrainH(x,z)>3&&!inPlot(x,z,2.6)&&!onLane(x,z,1.6)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6)&&!HORSE.some(h=>Math.hypot(h[0]-x,h[1]-z)<2.6);
    const wall=(x,z)=>WALL.some(L=>L.some((q,i)=>{if(!i)return false;const[a,b]=L[i-1],u=q[0]-a,v=q[1]-b,s=Math.min(1,Math.max(0,((x-a)*u+(z-b)*v)/(u*u+v*v)));return Math.hypot(x-a-u*s,z-b-v*s)<1.9})),grove=(x0,z0,x1,z1,d,lack,pick,s0,s1)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.8,v=z+(R()-.5)*d*.8,w=R(),c=R();if(w<lack||wall(u,v)||!free(u,v,1))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.46?0:c<.9?1:3,wood=c=>c<.3?0:c<.55?1:c<.9?3:2,mix=c=>c<.3?6:c<.45?7:c<.7?2:c<.85?3:1,wil=()=>4;
    grove(5290,1480,5570,1680,12,.42,pine,1,1.4);grove(5570,1500,5700,1700,13,.5,wood,.9,1.3);grove(5340,1690,5440,1750,11,.55,mix,.85,1.15);grove(5180,1480,5290,1680,14,.62,wood,.9,1.3);grove(5760,1970,6260,2120,24,.72,wil,1.05,1.35);grove(5300,2060,5560,2240,26,.7,wood,.95,1.35);grove(6000,2160,6300,2400,26,.66,wood,.95,1.35);
    grove(7560,2440,8060,2860,26,.62,wood,.95,1.4);grove(6420,3820,6820,4020,14,.66,mix,.85,1.2);grove(6330,3560,6700,3800,20,.55,wood,.9,1.3);grove(3430,170,3780,320,13,.72,mix,.85,1.15);
    for(let a=-116;a<190;a+=8.4+R()*4){const q=at('u',a,-3.5-R()*2.4);if(a<-62||a>108){if(terrainH(...q)>2.1)T.push([...q,4,1.1+R()*.3])}} // the willows drawn on the old map along the Han
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^화양정/,at('h',0,0),60)}
  gone(o){if(o.br||o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return f==='n'||f==='u'||f==='t'||f==='f'||f==='g'}
  garden(x,z){return inPlot(x,z,.4)==='h'?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(hwa|sg.)$/.test(S.k)?N*1.05:/^hg/.test(S.k)?N*.7:/^vg/.test(S.k)?N*.35:/^(ogg|wel|mwl|mws|hut|pgt|alt)$/.test(S.k)?N*.6:/^(jig|psn|pny|stk|jrs|gsp|net|ldd|fsh)$/.test(S.k)?N*.5:N*.75}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=2203;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(f?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,f?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const green=k=>({a:ROBE.green,g:1,k}),blue=k=>({a:ROBE.blue,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.66,.70],k:'slmaid'},kid={k:'slkid'},load={k:'slload'},see={k:'slsee'},grow={k:'slgrow'},herd={k:'slherd'},raft={k:'slraft'},wood={k:'slwood'},food={k:'slfood'},tax={k:'sltax'},road={k:'slroad'};
    // ---- Yeongdogyo and the vegetable plots
    many([['y','elder',-2,3,1.2,see],['y','granny',-2.1,4.4,1.5,see],['y','peddler',2.1,-5,-1.6,road],['y','boy',2.2,-3.6,-1.3,kid],['y','commoner',3.4,-21,.5,road],['y','squatwife',-3.6,22.6,.6,food],['y','woman',-2.6,25,2.6,maid],['y','yangban',2,23,-.4,see]]);
    w('y','porter',[[-1.4,-32],[-1.2,-14],[-1.1,0],[-1.2,14],[-1.4,24],[1.2,24],[1.3,12],[1.2,0],[1.2,-14],[1.4,-32]],.1,load);w('y','woman',[[.5,-30],[.4,-12],[.3,10],[.4,26],[2,28],[1.9,12],[1.9,0],[1.9,-14],[2,-30]],.5,maid);w(0,'farmer',back(LANE[1][0].slice(0,6),1),.3,grow);w(0,'porter',back(LANE[1][0].slice(2,8),-1),.7,load);w(0,'merchant',back(LANE[0][0].slice(0,4),1),.5,road);
    many([['f','farmer',-21.6,-8,1,grow],['f','squatwife',-13.2,-9.6,2.2,grow],['f','squatwife',3.2,-4.6,-1,grow],['f','hand',11.4,3.4,2.5,grow],['f','woman',-5.2,3.3,.4,grow],['f','farmer',19.6,-9.4,-.7,grow],['f','boy',19.6,3.2,1.5,kid],['f','squatter',-29.8,-9,1.3,grow],['f','elder',27.2,-16,-1.6,grow],['f','porter',10,16.2,.4,load],['f','guard',-9,18.2,2.2,{k:'slsol'}],['f','squatwife',-20,17.3,PI,food]]);
    // ---- the bridge at Salgoji
    many([['b','yangban',-2.2,-9,1.4,see],['b','student',-2.3,-7.6,1.7,see],['b','elder',2.1,6,-1.5,see],['b','boy',2,7.3,-1.2,kid],['b','monk',1.6,-39,PI,road],['b','peddler',-3.8,44,.9,road],['b','girl',-2.1,21,1.6,kid],['b','woman',-2,22.3,1.9,maid]]);
    w('b','porter',[[-1.5,-44],[-1.3,-36],[-1.3,-10],[-1.3,20],[-1.4,37],[-1.5,48],[1.3,48],[1.3,37],[1.3,10],[1.3,-20],[1.4,-37],[1.5,-44]],.05,load);w('b','farmer',[[-.6,-46],[-.5,-36],[-.5,0],[-.5,37],[-.6,52],[.6,52],[.5,37],[.5,0],[.5,-36],[.6,-46]],.4,load);w('b','officialw',[[.2,54],[.1,37],[0,0],[0,-37],[.2,-48],[2,-48],[2,-37],[1.9,0],[2,37],[2,54]],.75,green('slherdo'));w('b','merchant',[[-2,-45],[-1.9,-30],[-1.9,30],[-2,50],[-.2,50],[-.1,30],[-.1,-30],[-.2,-45]],.6,road);
    // ---- tavern, altars
    g(s('hst'),'woman',-2.2,3.6,.4,{k:'sljumo'});many([['n','peddler',2.6,5,PI,road],['n','merchant',4.6,5.1,-2.6,road],['n','commoner',8.8,3.6,-2,road],['n','farmer',-12,3.4,.4,herd],['n','porter',5,6.2,2,load],['n','boy',-1,5.4,.8,kid],['n','guard',12,4.6,2.4,herd]]);
    many([['m','official',-30,7,PI,green('slrite')],['m','officialw',-27.6,7.4,PI-.1,blue('slrite2')],['m','servant',-32.6,7.5,PI+.2,{k:'slrite2'}],['m','hand',-5.2,2.4,.9,{k:'slrite2'}],['m','servant',20,5.8,PI-.3,{k:'slrite2'}]]);
    // ---- the pasture
    many([['g','guard',-2.7,1.2,0,herd],['g','guard',2.8,1.4,0,herd],['g','officialw',3.9,-3,-.5,green('slherdo')],[0,'hand',5668,2008,1.1,herd],[0,'farmer',5660,2030,2.4,herd],[0,'squatter',5674.6,2029,-1.4,herd],[0,'commoner',5548,2024,-.6,herd],[0,'hand',5728,2074,.8,herd],[0,'farmer',5646,2122,-2.2,herd],[0,'elder',5610,2040,2.2,herd],[0,'boy',5611.6,2041,2.5,kid],[0,'commoner',5476,2096,1.6,herd],[0,'hand',5772,1921,2.8,herd],[0,'farmer',5826,2126,.3,herd],[0,'student',5570,1930,2.9,see],[0,'student',5568.6,1931,2.5,see],[0,'yangban',5571.4,1932.4,-2.6,see]]);
    w(0,'commoner',back(LANE[3][0].slice(2,7),1.2),.2,herd);w(0,'porter',back(LANE[3][0].slice(3,8),-1.1),.6,load);w(0,'farmer',back(LANE[9][0],1),.4,herd);w(0,'officialw',[[5630,2010],[5690,2030],[5760,2040],[5720,2096],[5660,2080]],.5,green('slherdo'));
    // ---- the pavilion: a visit by officials of the stables
    const V=s('hwa');if(V){for(const[k,a,b,r,o]of[['official',-1.3,-2.6,.3,green('slherdo')],['reader',1.5,-1.2,-.6,{k:'slvisit'}],['reader',-1.8,.4,2.2,{k:'slvisit'}],['servant',4.6,2.4,-2,{k:'slserv'}],['yangban',-8.4,7.2,-.7,see],['student',-9.4,6.4,-.9,see],['guard',2.4,14,0,herd],['guard',-2.4,14,0,herd],['hand',9,-8,1.6,{k:'slserv'}]])g(V,k,a,b,r,o)}
    many([['h','hand',16.4,19,-.6,herd],['h','commoner',-14,20,.3,herd],[0,'farmer',7872,2694,1,herd],[0,'hand',7748,2566,-.8,herd],[0,'woman',7690,2742,.5,maid],[0,'elder',7706,2738,-.2,see]]);w(0,'servant',back(LANE[5][0].slice(1),1),.3,{k:'slserv'});w(0,'woman',back(LANE[11][0],-1),.5,maid);
    // ---- Ttukseom
    by('raf').forEach((S,i)=>{g(S,'porter',.5,-6.5,.3,raft);if(i%2)g(S,'hand',-.3,5.2,2.4,raft)});by('tim').forEach((S,i)=>{g(S,i%2?'porter':'hand',-3.4+i,2.6,PI-.2,wood);if(i%3===0)g(S,'officialw',i===6?3.9:2.6,2.9,PI+.3,tax);if(i%3===1)g(S,'merchant',1.6,3,PI,wood)});by('fwd').forEach((S,i)=>{g(S,'porter',2+i*.4,3.7,PI,wood);if(i===1)g(S,'merchant',-2,4,PI-.3,wood)});by('rwo').forEach(S=>g(S,'commoner',-.3,-6.3,.5,raft));by('rup').forEach(S=>g(S,'commoner',-.3,-6.3,.5,raft));by('sma').forEach(S=>g(S,'commoner',.2,-3.2,.5,raft));
    const fe=by('fer');g(fe[0],'porter',-.35,-3.7,-.5,{k:'slsagong'});for(const[k,a,b,r]of[['yangban',-.3,2.7,.2],['peddler',-.8,.8,2.4],['farmer',.6,-.8,.6],['woman',.8,1.9,-.4]])g(fe[0],k,a,b,r,{k:'slride'});g(fe[1],'commoner',.3,-3.6,.6,{k:'slsagong'});by('fsh').forEach((S,i)=>g(S,i%2?'farmer':'elder',-.25,-1.5,i%2?2.6:0,{k:'slraft'}));
    many([['u','porter',-58,-7,.3,wood],['u','hand',-37,-6.4,-.8,raft],['u','commoner',-34.6,-7,-1.4,raft],['u','porter',6,-7.4,.4,wood],['u','officialw',15,-8,.3,tax],['u','commoner',17.2,-7.6,-.6,raft],['u','merchant',24.6,-20,.5,wood],['u','porter',-56,-18.6,PI,wood],['u','hand',-54,-18.9,PI-.3,wood],['u','hand',-33,-6,2.8,raft],['u','porter',-86,-9.6,PI,wood],['u','commoner',-69,-6.2,2,raft],['u','squatter',-50.4,-7.6,.6,wood],['u','commoner',-12,-18,PI,wood],['u','officialw',-48.6,-11.6,2.9,tax],['u','farmer',-47.4,-11.2,-2.8,raft],['u','porter',55,-19,1.6,wood],['u','squatwife',-76.6,-21,0,food],['u','commoner',-79,-20.6,.9,see],['u','porter',-75.2,-20,-2.4,load],['u','squatwife',27.4,-30,0,food],['u','farmer',25,-29.4,.6,see],['u','boy',-18,-7,.4,kid],['u','boy',-16.8,-6.2,-.9,kid],['u','woman',66,-24.6,.3,maid],['u','peddler',-98,-8,.2,{k:'slride'}],['u','student',-100,-7,.1,{k:'slride'}],['u','granny',-88,-25,.4,see],['u','elder',92,-27,-.3,see],['u','farmer',-110,-5,.2,raft],
      ['t','officialw',5.8,-52.4,-.2,tax],['t','guard',2,-41.4,0,tax],['t','guard',6.6,-41.4,0,tax],['t','merchant',1.4,-50.6,2.9,wood],['t','servant',-4,-52,1.1,{k:'slserv'}],['t','porter',9.6,-46,2.2,wood]].map(q=>[q[0]==='t'?'u':q[0],...q.slice(1)]));g(s('smh'),'reader',1.4,.2,0,tax);
    w('u','porter',[[-60,-7.6],[-40,-8],[-20,-7.6],[0,-8.4],[20,-8],[40,-8.4],[52,-9],[40,-7],[20,-6.6],[0,-7],[-20,-6.4],[-40,-6.8]],.1,wood);w('u','porter',[[60,-8],[76,-7.4],[92,-7.6],[96,-18],[98,-27],[80,-28.6],[57,-25],[57,-12]],.5,wood);w('u','woman',[[-100,-29],[-60,-26.2],[-10,-26.2],[40,-27],[100,-30],[100,-31.4],[40,-28.6],[-10,-27.6],[-60,-27.6],[-100,-30.4]],.3,maid);w('u','peddler',[[100,-30],[40,-27.4],[-10,-26.6],[-60,-26.6],[-62,-28],[-10,-28],[40,-29],[100,-32]],.7,{k:'slride'});w(0,'farmer',back(LANE[4][0].slice(2),1),.2,load);w(0,'porter',back(LANE[4][0].slice(3),-1),.7,wood)}
}
