// The Han River below Seogang about 1800 and the people there: travellers to Ganghwa and the guards of Yanghwajin, the villa beside Jamdubong, guests at Mangwonjeong, the fishing families under Seonyubong, a gentleman on the far sand who calls for the boat.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {D,terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,LANE} from './yanghwa.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={pek:[66,50,-2],jju:[10.5,6,-4],jca:[18.5,7,-5],jcb:[13.5,6,-4],mwj:[5.2,4,.4],syj:[6.2,3.2],yjg:[4.4,1.8],pol:[.6,.5],clb:[12,5,-3],clc:[4.2,2.2],lgt:[2,1.5],chk:[2.6,1.7],plb:[1.5,7,-.6],ich:[7,4.6],icl:[1.4,2.6],
  fer:[1.8,7.6,-.7],gpk:[1.7,5.2],sma:[1.6,7.6,-.5],fsh:[1.1,4.2,-.4],rsa:[1.9,10.5,-.6],rja:[1.9,10.5,-.6],rwo:[1.9,10.5,-.6],rup:[1.9,10.5,-.6],raf:[2.1,14.4],net:[2.7,1.1,.4],fwd:[4.7,2.9,.4],tim:[6.2,3.5,-.3],
  flg:[1.2,.9],psn:[1.2,.9],hst:[5.2,3,.5],hhb:[3.6,2.4],hhc:[4.6,2.4],hha:[4.7,2.4],hsb:[4.9,2.5],ldd:[2.2,1],jig:[.6,.7],oxa:[.9,1.4],oxb:[.9,1.4],crt:[1,2.2],pny:[.6,1.1],gsp:[1.6,.8],drk:[2.9,.8],stk:[2.2,1.3],jrs:[3.3,.8],dga:[.3,.4],mwl:[2.5,.5],mws:[1.3,.5],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],
  smh:[5,4.1],rf:[.7,2.9],ra:R1,rb:R1,rc:R2,rh:[2.6,3],wel:[2.5,2.5],prv:[1.9,1.6],hma:[.7,.3],ogg:[2,1.7]};
const RAD=[['h',0,-10,90],['g',0,0,34],['c',0,0,34],['j',0,10,60],['v',0,0,34],['m',0,0,40],['p',0,10,90],['p',10,120,60],['s',0,-10,50]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Lwr extends Palace{
  constructor(...a){super(...a);this.file='lwr';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    t('h',[[-15.6,-33.6,4,1.4],[15,-36,2,1.3],[-32,-36,7,1],[-70,-23,4,1.35],[70,-18,4,1.3],[70,-30,4,1.2],[-46,-36,4,1.2],[-71,-9,4,1.2]]);t('g',[[-18,-22.6,2,1.3],[30,6,4,1.25],[20,11,7,1],[-30,2,4,1.2]]);t('c',[[-29,-8,2,1.3],[29,8,4,1.3],[-10,-17,3,1.2],[12,-17,2,1.2]]);
    t('v',[[-27.6,24,4,1.35],[-20,29,4,1.3],[-13,33,4,1.4],[-7.6,28,4,1.25],[5,31,4,1.35],[12,28,4,1.3],[18.6,33,4,1.4],[-32,18,4,1.35],[-36,8,4,1.3],[-30,36,4,1.25],[-3,38,4,1.3],[9,39,4,1.2],[-28.6,-10,3,1.3],[-10,-24,2,1.35],[6,-24.6,3,1.3],[17,-25,1,1.4],[-20.6,8.6,6,1.05],[20.2,0,7,1],[-13,-15.6,5,1.1]]); // willows before the wall, as in the picture
    t('j',[[-1,-1,1,1.7],[5,4,0,1.6],[-8,2,1,1.55],[2,-9,0,1.5],[11,-3,1,1.5],[-13,-14,1,1.4],[9,8.6,1,1.3],[-4.6,8,0,1.25]]);
    t('m',[[-10,-9,0,1.5],[-10.6,2,1,1.45],[9.6,-10,1,1.5],[10.4,1.6,0,1.35],[-19,-2,4,1.35],[-26,6,4,1.3],[21,-4,4,1.35],[28,4,4,1.3],[-16,-16,1,1.35],[16,-18,0,1.4],[5,-20,0,1.3]]);
    t('p',[[0,.6,1,1.35],[3.4,3,0,.95],[5.6,1,0,1.05],[-4,-2.6,1,.8],[-44,14,0,.8],[-35,10,1,.75],[-40,-6,0,.8],[21,-14,0,.7],[30,-9,1,.8],[-18,-12,1,.65],[14,12,0,.6],[-22,19,0,.6]]);
    t('p',[[-46,66,1,1.25],[-40,69,0,1.2],[-35,66.5,1,1.3],[-28,69,1,1.2],[-22,67,0,1.3],[-16,70,1,1.25],[-9,68,1,1.2],[104,20,1,1.5],[97,15,1,1.4],[110,25,0,1.35],[101,28,1,1.3],[114,13,0,1.3],[90,24,0,1.2],[82,62,2,1.15],[88,54,3,1.2],[52,76,2,1.05],[50,40,2,1.0]]);
    t('p',[[-98,70,4,1.3],[-90,77,4,1.35],[-82,82,4,1.25],[-74,79,4,1.3],[-88,90,4,1.2],[-103,58,4,1.3],[-68,90,4,1.2],[46,104,4,1.2],[60,104,4,1.25],[74,100,4,1.2],[-14,98,4,1.2]]);
    let sd=197;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>-7700&&h[0]<-4900&&h[1]>1500&&h[1]<3600),free=(x,z,e)=>!inPlot(x,z,2.6)&&!onLane(x,z,1.8)&&terrainH(x,z)>3&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6);
    const grove=(f,x0,z0,x1,z1,d,lack,pick,s0,s1,h0=-9,h1=999)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const[u,v]=at(f,x+(R()-.5)*d*.8,z+(R()-.5)*d*.8),w=R(),c=R(),h=terrainH(u,v);if(w<lack||h<h0||h>h1||!free(u,v,1))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.5?0:c<.93?1:3,wood=c=>c<.16?0:c<.34?1:c<.8?3:2,mix=c=>c<.3?6:c<.45?7:c<.7?2:c<.85?3:1,wil=c=>c<.85?4:3;
    grove('j',-34,-84,84,24,8.4,.16,wood,.95,1.4,7);grove('j',-90,-90,-34,-30,11,.4,wood,1,1.35,7);
    grove('',-6000,1980,-5360,2380,24,.42,pine,1,1.45,21);grove('',-6300,2160,-5900,2560,30,.6,wood,1,1.4,14);
    grove('h',-100,-300,100,-90,24,.62,mix,.85,1.25);grove('m',-80,-130,140,-22,24,.62,mix,.85,1.25);grove('',-7500,3200,-7220,3460,26,.62,mix,.85,1.2);
    grove('m',-150,-14,-24,14,15,.45,wil,1,1.35,3);grove('m',34,-22,250,24,16,.5,wil,1,1.35,3,7);grove('p',-150,60,-104,120,15,.45,wil,1,1.3,2.8);grove('p',70,96,130,118,14,.5,wil,.95,1.25,2.8);grove('',-7560,3130,-7150,3250,22,.55,wil,.95,1.3,2.6,5);
    grove('p',72,-20,150,60,13,.5,pine,.8,1.3,7);grove('p',-104,-4,-60,54,13,.6,wood,.7,1.05,6);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^망원정/,at('m',0,0),60)}
  gone(o){if(o.br||o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return!!f&&f!=='j'&&f!=='m'}
  garden(x,z){const f=inPlot(x,z,.4);return f==='h'?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(mwj|syj|jca|jcb|jju|pek|clb|yjg|lgt)$/.test(S.k)?N:/^(r..|fer|sma|plb|hs.|smh|ich|pol)$/.test(S.k)?N*.8:/^(w\d+|mw.|rf|hma|dga|gsp|psn|jig|gpk|fsh|net|ldd|pny|flg|jrs|prv|stk|drk|clc|ogg|wel)$/.test(S.k)?N*.5:N*.65}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=3391;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(FR[f]?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,FR[f]?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const blue=k=>({a:ROBE.blue,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.68,.72],k:'yhmaid'},kid={k:'yhkid'},gun={k:'yhgun'},crew={k:'yhsagong'},ride={k:'yhride'},wait={k:'yhwait'},load={k:'yhload'},inn={k:'yhinn'},fish={k:'yhfish'},road={k:'yhroad'},poet={k:'yhpoet'},serv={k:'yhserv'},wife={a:[.93,.92,.86],b:[.50,.55,.52],k:'yhwife'};
    // ---- the ferries
    const fer=(S,L,q)=>{if(!S)return;g(S,'porter',-.35,-3.7,-.5,crew);if(q)g(S,'commoner',.4,-3.9,.5,crew);for(const[k,a,b,r,d]of L)g(S,k,a,b,r,d||ride)},B=by('fer','h'),U=by('fer','s');
    fer(B[0],[['official',-.3,2.7,.2,blue('yhganghwa')],['hand',.8,2.2,-.4,serv],['woman',-.9,1.2,.5,maid],['peddler',.5,.8,2.6],['elder',-.5,-.3,1.2],['porter',.9,-.8,-2.4,load],['farmer',-.6,-1.9,.3]],1);fer(B[1],[['commoner',.3,2.2,PI],['porter',-.8,.4,2.8,load]]);
    fer(B[8],[['farmer',-.6,2.6,.3],['student',.6,1.9,-.3],['woman',-.4,.4,.8,maid],['peddler',.8,-.6,2.4],['commoner',-.7,-1.6,.2],['yangban',.2,3.1,-.1]],1);fer(B[9],[['yangban',.4,1.8,.4],['farmer',-.6,.2,2.4],['elder',.7,-1.4,-.8],['porter',-.5,2.9,.4,load],['granny',.1,-.5,1,maid]],1);fer(U[0],[['farmer',-.5,2.4,.2],['porter',-.7,.3,2.2,load]],1);
    [2,4,6].forEach(i=>g(B[i],'guard',.2,i-4,i,{k:'yhpatrol'}));by('fsh').forEach((S,i)=>g(S,i%2?'farmer':'elder',-.25,-1.5,i%2?2.6:0,fish));by('sma').forEach((S,i)=>i%2||g(S,'commoner',.2,-3.2,.5,crew));for(const k of['rsa','rja'])by(k).forEach((S,i)=>{g(S,i%2?'porter':'commoner',-.3,-6.3,.4,crew);i%2||g(S,'porter',-.2,5.9,PI*.9,load)});by('rup').forEach(S=>{g(S,'commoner',.2,-6.6,0,crew);g(S,'porter',-.35,5.6,.3,crew)});by('raf').forEach(S=>{g(S,'porter',0,-7.4,0,crew);g(S,'farmer',.1,7.6,.2,crew)});
    // ---- the landing
    const K=s('chk');g(K,'reader',-.4,-.45,0,{k:'yhclerk'});g(K,'guard',1.1,1.9,.2,gun);g(K,'guard',-2.3,2.1,.4,gun);g(K,'peddler',-.6,2.8,PI,{k:'yhpass'});g(K,'farmer',.1,3.3,PI,wait);g(K,'woman',-.9,4.1,PI-.3,maid);
    many([['h','yangban',5.2,-10,.2,wait],['h','servant',6.4,-11.2,.1,serv],['h','elder',-1.6,-8.6,.3,wait],['h','commoner',-3.2,-11.4,-.6,wait],['h','farmer',11.8,-10.2,1.3,{k:'yhox'}],['h','hand',-5.9,-10.1,-.5,serv],['h','boy',8.4,-14.6,-.8,kid],['h','girl',9.4,-14,-2,kid],['h','monk',0,-14.8,.1,road],['h','squatter',15.8,-12.4,-.3,wait],['h','granny',-13.8,-11.6,.6,wait],['h','squatwife',-23.6,-26.2,.2,wife],['h','merchant',-25.4,-25.8,.1,wife],['h','woman',-27.4,-24.4,2.9,maid],['h','porter',-19.8,-12.2,2.4,load],['h','squatwife',-44,-18.6,1.8,wife],['h','farmer',-68.2,-11.6,2.6,fish],['h','commoner',56,-10.6,2.8,fish],['h','guard',7,-31,.3,gun]]);
    by('hst','h').forEach(S=>g(S,'woman',-2.2,3.6,.4,{k:'yhjumo'}));by('psn','h').forEach((S,i)=>{if(!i){g(S,'guard',-1.6,.4,1.2,gun);return}g(S,i%2?'commoner':'peddler',-.9,1.4,PI-.4,inn);if(i%3!==1)g(S,i%2?'merchant':'squatter',1.7,.2,-E,inn)});
    w('m_','porter',back(LANE[0][0].slice(9,16),1.3),.1,load);w('m_','farmer',back(LANE[0][0].slice(10,15),-1.2),.5,load);w('m_','official',back(LANE[0][0].slice(8,15),1),.75,blue('yhganghwa'));w('m_','guard',back(LANE[0][0].slice(8,15),-.3),.72,gun);w('m_','woman',back(LANE[0][0].slice(11,16),-.8),.3,maid);w('m_','peddler',back(LANE[0][0].slice(3,10),1),.6,road);w('m_','porter',back(LANE[1][0].slice(1,7),1),.2,load);w('m_','watergirl',back(LANE[1][0].slice(2,8),-1),.7,maid);w('m_','hand',back(LANE[2][0].slice(0,4),.8),.4,serv);w('h','hand',[[-44,-12],[-24,-10],[-12,-7],[2,-7],[20,-8],[40,-9],[40,-11],[20,-11.6],[4,-12.6],[-12,-13],[-26,-12.4]],.4,load);
    // ---- the garrison, the ice stores
    many([['g','guard',-2.6,16.9,0,gun],['g','guard',2.6,16.9,0,gun],['g','officialw',1.8,-4.6,.2,blue('yhoff')],['g','guard',-1.4,-2.2,2.9,gun],['g','guard',-.2,-1.6,3.1,gun],['g','guard',1,-2,-3,gun],['g','guard',2.2,-1.7,-2.9,gun],['g','hand',-10,4.2,.3,crew],['g','commoner',-12.6,5.2,1,crew],['g','servant',13.2,-10.2,2.8,serv],['g','squatter',14.2,4.4,-1,gun],['g','porter',9.4,9.6,-.7,load]]);g(s('smh','g'),'reader',1.4,.2,0,blue('yhbyeol'));w('g','guard',[[0,20],[0,12],[-8,0],[-14,-6],[-8,-8],[6,-7],[14,-4],[8,6],[1,12],[1,20]],.3,gun);
    const ice={k:'yhice'};many([['c','porter',7,7.4,-1.2,ice],['c','porter',3.4,7.2,1,ice],['c','commoner',0,3.6,2.9,ice],['c','officialw',-3.4,6,.9,blue('yhicer')],['c','guard',3.6,15,.2,gun]]);w('c','porter',[[0,3],[2,8],[3,14],[14,25],[30,26],[14,26.6],[2,15],[1,8]],.3,ice);
    // ---- the villa and the hill
    const V0=s('smh','v');g(V0,'reader',1.4,.2,0,{k:'yhhost'});g(V0,'merchant',-1.6,1.6,.5,poet);many([['v','hand',-6,11,.4,serv],['v','woman',15,-7,2.4,maid],['v','squatwife',16,-1.4,1,maid],['v','granny',10,-9.6,.3,{k:'yhinner'}],['v','girl',13.4,-8.2,-.6,kid],['v','boy',7,22,-.4,kid],['v','servant',1.6,20.4,.3,serv],['j','merchant',-5.6,-3.9,.4,poet],['j','merchant',-4.3,-4.6,-.6,poet],['j','yangban',1.5,9.5,.1,poet],['j','student',-1.2,8.6,.3,poet],['j','boy',-7.4,-5.4,.9,serv]]);
    // ---- Mangwonjeong
    const M=s('mwj');g(M,'merchant',-2.6,.9,2.9,poet);g(M,'merchant',-2.6,-.5,.1,{k:'yhmang'});g(M,'merchant',-3.3,.2,E,poet);g(M,'merchant',2.4,1.3,2.7,poet);g(M,'reader',.1,-.1,0,poet);g(M,'yangban',-.6,1.9,.2,poet);g(M,'servant',1.2,-1.5,.9,serv);many([['m','hand',3.4,-10.6,.5,serv],['m','elder',-3.4,-12.4,-.3,{k:'yhold'}],['m','boy',-2.2,-12.8,-.9,kid]]);
    // ---- the far side: the sand, a gentleman and his men who call, the letters, the village, Samyujeong
    many([['s','yangban',5,-13,.1,{k:'yhcall'}],['s','hand',3.4,-9,.1,{k:'yhcaller'}],['s','servant',8.6,-14,-.3,serv],['s','peddler',-1.6,-10,.3,wait],['s','farmer',-7.4,-8.6,.2,wait],['s','woman',-3,-11,-.2,maid],['s','girl',-2.1,-10.6,.3,kid],['s','commoner',16.4,-14.8,.4,wait],['s','squatter',14.6,-16.4,1,wait],['s','farmer',27,-15,2.6,fish]]);
    const L=s('jju');g(L,'student',1.4,7.6,PI,poet);g(L,'yangban',-.4,8.4,PI,poet);g(L,'boy',3,8.6,-2.7,serv);
    many([['p','farmer',-20,119.6,.1,fish],['p','squatwife',-32,121.4,.6,wife],['p','elder',-46,118.6,-.3,fish],['p','squatwife',-61,115,1.4,wife],['p','woman',-58.6,120.4,-1.6,wife],['p','commoner',58,119.4,2.9,fish],['p','boy',-8,112,.4,kid],['p','girl',-6.8,112.6,-.9,kid],['p','boy',-9.2,113.4,1.3,kid],['p','commoner',-21,140.6,-1.2,fish],['p','porter',17,128,PI,load],['p','farmer',12.6,145.6,0,{k:'yhford'}],['p','yangban',9.6,166,PI,road],['p','servant',8.4,168,PI,serv],['p','watergirl',-26,62,1.4,wife],['p','granny',-12,57.6,.4,wife],['p','woman',22,59.6,-1.2,wife],['p','squatwife',-62,54.6,2,wife]]);
    by('hst','p').forEach(S=>g(S,'woman',-2.2,3.6,.4,{k:'yhjumo'}));by('psn','p').forEach((S,i)=>{g(S,i%2?'porter':'commoner',-.9,1.4,PI-.4,inn);if(i%2)g(S,'merchant',1.7,.2,-E,inn)});
    const Y=s('syj');g(Y,'reader',-2.2,-.5,0,{k:'yhsam'});g(Y,'merchant',3.1,.3,.9,poet);g(Y,'merchant',4.1,-.4,-.9,poet);many([['u','hand',7,4.8,-.6,serv],['u','woman',5,10.2,.4,maid]]);
    w('p','porter',back([[52,14],[47,36],[43,58],[32,88],[20,118]],1),.2,load);w('p','farmer',back([[-58,57],[-30,60],[6,61],[43,58]],.9),.6,fish);w('p','watergirl',back([[-30,60],[6,61],[43,58],[32,88],[24,110]],-.9),.4,wife);w('m_','farmer',back(LANE[4][0].slice(11,15),1),.3,load);w('m_','peddler',back(LANE[4][0].slice(10,14),-1),.8,road);
    const W=s('plb');g(W,'merchant',-.5,.55,2.6,poet);g(W,'merchant',.5,-.7,-.5,poet);g(W,'merchant',-.45,-1.2,.6,poet);g(W,'commoner',.25,-3.75,0,crew);g(W,'boy',-.3,2.9,2.9,serv)}
}
