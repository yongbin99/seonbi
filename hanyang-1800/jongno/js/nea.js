// The north-east of the wall in early summer 1800 and the people there: women bleaching cloth, families who boil beans for the palace, peach growers and their customers, the soldiers of Bukdun, keepers of the two royal tombs, the monks of Bongguksa.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {D,terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,water,LANE,PEACH} from './northeast.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={tma:[7.3,7.4,-1],tmk:[9.3,8.1,-1.9],tmq:[9.2,6.5],msn:[.7,.6],msm:[.6,1.3],mmo:[.7,.6],syg:[.6,1],shr:[.6,1],shu:[.6,1],mjs:[.5,.5],hys:[1.6,1],jmd:[.9,.9],jjg:[5.4,7,2.4],jjw:[8.6,7.9,3.7],bgj:[3,3],bgu:[3,3],wy:[1.2,3.1],bwi:[1.1,1.1],gcb:[1.9,3.2],hsa:[2.6,.8],
  bkg:[4.8,2.4],blc:[4.2,6.2],bld:[4.2,4.7],bll:[4.6,1.2],mej:[6.2,3.5],mjb:[5.9,3.7],mjm:[2.8,1.5],flr:[6.2,5.2],fls:[4.6,4.1],pfr:[2.3,2.3],pbk:[1.4,1],wsp:[3.7,1.4,1.1],bsk:[5.9,3.7],skd:[8.6,2.1],rka:[1.5,1.5],rkb:[1.5,1.5],
  sgd:[8.3,6.6,.4],yob:[9.5,3.6],gts:[2.5,1.9],spr:[1.4,3.3],lin:[.7,.7],jng:[3.7,2.9],vgt:[3.9,3.1],fwd:[4.7,2.9,.4],tim:[5.2,1.8,.4],clc:[4.2,2.2],
  flg:[1.2,.9],psn:[1.2,.9],hst:[5.2,3,.5],hhb:[3.6,2.4],hhc:[4.6,2.4],hha:[4.7,2.4],ldd:[2.2,1],jig:[.6,.7],oxb:[.9,1.4],crt:[1,2.2],pny:[.6,1.1],gsp:[1.6,.8],stk:[2.2,1.3],jrs:[3.3,.8],mwl:[2.5,.5],mws:[1.3,.5],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],
  smh:[5,4.1],sta:[3.9,3],rf:[.7,2.9],ra:R1,rb:R1,rc:R2,rh:[2.6,3],wel:[2.5,2.5],prv:[1.9,1.6],ogg:[2,1.7]};
const RAD=[['n',0,-2,38],['b',0,0,80],['j',0,0,38],['',1010,-2738,70],['',1130,-2850,90],['',850,-2860,90],['t',-10,46,70],['k',0,0,20],['g',0,16,44],['u',0,60,110],['v',0,0,20]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Nea extends Palace{
  constructor(...a){super(...a);this.file='nea';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    for(const[x,z]of PEACH)T.push([x,z,6,1]); // first in the list: their turn must fit the peaches (PEACH)
    t('n',[[-24,5,2,1.3],[28,14,7,1],[-36,-10,4,1.25],[37,8,4,1.2],[-20,24,2,1.45]]);t('j',[[-35,-8,2,1.35],[35,2,7,1.05],[-14,20,6,1.1],[20,20.6,6,1]]);t('b',[[-71,-16,4,1.3],[-46,30,4,1.35],[1,31,4,1.3],[26,33,4,1.35],[48,20,4,1.25],[72,-14,2,1.3],[62,26,4,1.3],[-60,20,4,1.2]]);
    t('t',[[-13,-8,0,1.45],[-6,-13,1,1.4],[3,-13.6,0,1.5],[11.6,-12.6,1,1.45],[14,-2,0,1.35],[-14,3,1,1.4],[-14.4,16,0,1.3],[14.6,18,1,1.3],[-15.6,30,1,1.35],[16,33,0,1.3],[-18.6,46,0,1.3],[19.6,50,1,1.3],[24,68,0,1.4],[24,84,1,1.35],[22,101,0,1.3],[-27,64,1,1.35],[-38,70,0,1.3],[-50.6,76,1,1.3],[-24,101,0,1.35],[-36,102,1,1.3],[2,104,0,1.3]]);
    t('k',[[-16.4,4,7,1],[17,-4,6,1.05],[6,-14.6,1,1.3],[-7,-15,0,1.3]]);t('g',[[-26,-9.6,0,1.5],[-15,-14,1,1.45],[-5,-16,0,1.5],[8,-15,1,1.5],[19,-13.6,0,1.45],[29,-9,1,1.4],[28.6,20,2,1.5],[-28.6,18,5,1.4],[14,47,2,1.45],[-14,47,3,1.35],[34,36,1,1.4],[-34,34,0,1.4]]);
    t('u',[[-14,-10,0,1.5],[-5,-15,1,1.45],[5,-15.4,0,1.5],[14,-10,1,1.45],[15,6,0,1.35],[-15,8,1,1.4],[-15,22,0,1.35],[15.4,26,1,1.35],[-16,40,1,1.35],[16,46,0,1.35],[-20,60,0,1.4],[20,64,1,1.35],[-25.6,84,1,1.4],[26,90,0,1.4],[28,108,1,1.3],[-28,112,0,1.35],[27,130,0,1.3],[-27,136,1,1.3],[-25,153,4,1.3],[25,156,2,1.35]]);t('v',[[-17,2,7,1],[17,-6,2,1.35],[17,8,6,1]]);
    t('',[[1188,-2676,2,1.5],[1092,-2721,2,1.45],[1416,-2566,2,1.4],[1020,-2702,1,1.25],[980,-2716,0,1.3],[962,-2724,1,1.2],[1062,-2706,4,1.3],[6690,-3466,2,1.6],[6646,-3478,7,1.1]]);
    let sd=1767;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>180&&h[0]<2800&&h[1]>-4240&&h[1]<-1950||h[0]>6000&&h[1]<-2880&&h[1]>-4000),SEE=[[1262,-2560,13],[1000,-2740,26],[1030,-2750,9],[1411,-2565,7],[6557,-3712,11]],free=(x,z,e)=>!SEE.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2])&&!inPlot(x,z,2.6)&&!onLane(x,z,1.9)&&!water(x,z,1.6)&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6);
    const grove=(f,x0,z0,x1,z1,d,lack,pick,s0,s1,rows)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const j=rows?.28:.8,[u,v]=at(f,x+(R()-.5)*d*j,z+(R()-.5)*d*j),w=R(),c=R();if(w<lack||!free(u,v,.6))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.5?0:c<.93?1:3,pea=c=>c<.95?6:c<.975?7:2,mix=c=>c<.55?6:c<.65?7:c<.82?2:c<.92?3:1,wil=c=>c<.85?4:3;
    // orchards: loose rows on the slopes between the villages
    for(const[a,b,c,d]of[[1044,-2950,1108,-2800],[1130,-2870,1250,-2790],[930,-2905,1030,-2810],[690,-2900,790,-2804],[806,-2930,900,-2820],[1180,-2800,1330,-2690],[560,-2830,690,-2740],[1352,-2790,1400,-2660],[1416,-2850,1470,-2690],[1290,-2930,1390,-2860],[430,-2960,540,-2890],[880,-3040,960,-2930]])grove('',a,b,c,d,7.4,.22,pea,.9,1.15,1);
    // the king's woods on Cheonjangsan and round both tombs: pines, oaks higher up
    const wood=c=>c<.42?0:c<.84?1:3,hill=(x0,z0,x1,z1,d,lack,ok)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.85,v=z+(R()-.5)*d*.85,w=R(),c=R();if(w<lack||!ok(u,v)||!free(u,v,1))continue;T.push([u,v,wood(c),.95+R()*.5])}},off=(f,a0,b0,b1)=>(x,z)=>{const[a,b]=FR[f].of(x,z);return!(Math.abs(a)<a0&&b>b0&&b<b1)&&(f!=='u'||terrainH(x,z)>31)};
    hill(6250,-3830,6480,-3600,11.5,.12,off('u',22,-14,104));hill(6130,-4060,6480,-3830,19,.2,off('u',22,-14,104));hill(6130,-3600,6470,-3330,19,.2,off('u',22,-14,104));hill(6080,-3830,6250,-3600,19,.2,off('u',22,-14,104));hill(6480,-3900,6545,-3745,13,.35,()=>true);
    hill(2090,-3680,2260,-3470,11.5,.2,off('t',22,-13,100));
    grove('',560,-3080,1480,-2960,26,.55,mix,.85,1.25);grove('',6640,-3820,6820,-3360,24,.55,mix,.85,1.3);grove('',2280,-3620,2460,-3330,20,.5,mix,.85,1.25);grove('',2460,-3920,2660,-3620,24,.55,mix,.9,1.3);grove('',5330,-3020,6560,-2900,36,.6,mix,.9,1.3);
    for(const s of D.W.streams){const p=/^성북천 상류/.test(s.n||'')?.34:/^(정릉|의릉) 앞/.test(s.n||'')?.6:0;if(!p)continue;for(let i=6;i<s.w.length-3;i+=2+(R()*4|0)){const a=i*2,l=Math.hypot(s.p[a+2]-s.p[a],s.p[a+3]-s.p[a+1])||1,e=R()<.5?-1:1,d=s.w[i]/2+2.2+R()*2.6,x=s.p[a]-e*d*(s.p[a+3]-s.p[a+1])/l,z=s.p[a+1]+e*d*(s.p[a+2]-s.p[a])/l;if(R()>p&&free(x,z,1))T.push([x,z,wil(R()),1+R()*.35])}}
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^정릉|^봉국사/,at('t',0,60),90);this.clear(/^봉국사/,at('g',0,0),60);this.clear(/^의릉/,at('u',0,80),120)}
  gone(o){if(o.br)return!!o.br.jah&&box(o.x,o.z);if(o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);return f==='n'||f==='j'||f==='k'||f==='g'||f==='v'}
  garden(x,z){return 0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(tm.|jj.|bg.|sgd)$/.test(S.k)?N:/^(r..|me.|mjb|bsk|h...|smh|sta|yob|fl.|blc|bld)$/.test(S.k)?N*.8:/^(w\d+|mw.|rf|gsp|psn|jig|ldd|pny|flg|jrs|prv|stk|clc|ogg|wel|wy|pbk|bwi|rk.|mjs)$/.test(S.k)?N*.5:N*.62}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f]?FR[f].of(x,z):[x,z]}
  stand(F){let n=5113;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,(FR[f]?FR[f].r:0)+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,FR[f]?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0],back=(P,e)=>[...P,...P.slice().reverse().map(([x,z])=>[x+e,z+e])],many=L=>L.forEach(q=>c(...q));
    const green=k=>({a:ROBE.green,g:1,k}),blue=k=>({a:ROBE.blue,g:1,k}),maid={a:[.96,.95,.90],b:[.60,.66,.70],k:'nemaid'},wife={a:[.93,.92,.86],b:[.50,.55,.52],k:'newash'},bea={a:[.90,.86,.76],b:[.46,.42,.38],k:'nebean'},kid={k:'nekid'},sol={k:'nesol'},load={k:'neload'},pea={k:'nepeach'},eat={k:'neeat'},road={k:'neroad'},tomb={k:'netomb'},clo={k:'necloth'},shop={k:'nebuy'},monk={k:'nemonk'},inn={k:'neinn'},boil={k:'neboil'},queen={k:'nequeen'};
    // ---- Bukdun
    many([['n','guard',-3.2,21,0,sol],['n','guard',3.2,21,0,sol],['n','officialw',-8.6,-3.6,.2,blue('neoff')],['n','hand',13.4,-8.6,PI,load],['n','porter',19,-.6,E,load],['n','servant',8.6,-2,-.6,load],['n','guard',-1.4,1.8,-.8,sol],['n','guard',.4,2.6,-2.3,sol],['n','farmer',-5.6,2.4,PI,{k:'nesettle'}],['n','squatter',-20.6,7,1.2,sol]]);g(s('smh','n'),'reader',1.4,.2,0,{k:'neclerk'});w('n','guard',[[0,25],[0,14],[-2,8],[6,0],[18,8],[20,12],[6,12],[1.2,14],[1.2,25]],.3,sol);
    // ---- the bleaching ground and the stream
    const K=s('bsk','b');g(K,'woman',-1.2,4.4,PI,boil);g(K,'porter',1.6,4.8,PI+.3,clo);g(K,'squatwife',3.2,5,-2.4,boil);by('blc').forEach((S,i)=>{if(i%2)g(S,i%4===1?'squatwife':'woman',-1.9,i%3?2.6:-3.2,i%3?E:.8,i%4===1?wife:clo);if(i%3===0)g(S,'watergirl',2.3,1.2,-E,clo)});by('bld').forEach((S,i)=>{i%2||g(S,'squatwife',-1.9,1.4,E,wife)});by('bll').forEach((S,i)=>g(S,i%2?'hand':'woman',i%2?1.6:-1.2,1.5,PI,clo));
    many([['b','merchant',-31,-11.6,.4,{k:'nebuyer'}],['b','servant',-32.6,-10.4,1.9,load],['b','boy',-9,19,.6,kid],['b','girl',-8,18.2,-1.2,kid],['b','granny',-41,-9.4,.6,wife],['b','porter',-44,6,2.3,load],['b','farmer',61.4,-13.6,-2.2,{k:'nesettle'}]]);
    by('wsp').forEach((S,i)=>{g(S,'squatwife',-1.7,1.2,0,wife);g(S,i%2?'squatwife':'woman',-.35,1.35,.1,wife);g(S,'squatwife',1.15,1.2,-.1,wife);g(S,i%2?'watergirl':'girl',3,-.3,2.6,i%2?clo:kid)});
    w('b','porter',back([[-60,-2],[-48,2],[-43,14],[-33,15.6],[-10,16],[12,16],[26,15]],.9),.2,clo);w('b','watergirl',back([[56,0],[40,1],[24,1.4],[8,1],[-8,1.2],[-28,2]],.8),.6,clo);
    // ---- the bean sheds
    by('mjb').forEach((S,i)=>{g(S,'woman',-3.2,2.6,PI,bea);g(S,'hand',.2,2.7,PI,bea);i||g(S,'squatwife',3.2,3,PI,bea)});by('mjm').forEach((S,i)=>{g(S,'squatwife',-.9,2,PI,bea);i%2||g(S,i%4?'woman':'squatwife',1.3,2.1,PI-.3,bea)});by('mej').forEach((S,i)=>g(S,i%2?'hand':'woman',i%2?2.2:-2.4,4.2,PI,bea));
    many([['j','officialw',-2.6,7.4,2.9,green('neinsp')],['j','servant',-1.2,8,PI,load],['j','porter',-8,12,.6,load],['j','boy',8,6.4,1.2,kid],['j','granny',17,8.6,-.6,bea]]);w('j','porter',[[0,21],[0,14],[1,5],[13,5],[17,-1],[14,-8],[2,-7.4],[-14,-7],[-17,1],[-3,5],[-1,14],[-1,21]],.3,load);
    // ---- the rocks where guests sit by the water, the peach sellers, the tavern
    by('flr').forEach((S,i)=>{const o=i%2;g(S,o?'merchant':'yangban',-1.2,.6,E,eat);g(S,'merchant',1.1,.9,-E,eat);if(!o)g(S,'boy',.2,-1.6,.2,pea)});by('fls').forEach((S,i)=>{g(S,i%2?'squatter':'merchant',-.6,.3,.6,eat);i===1&&g(S,'student',1,.4,-.8,eat)});
    by('pbk').forEach((S,i)=>{g(S,i%2?'squatter':'squatwife',0,-1.3,0,pea);g(S,i%2?'woman':'merchant',-.6,1.9,PI,shop);i===0&&g(S,'servant',.6,2.1,PI-.2,shop)});g(s('hst',''),'woman',-2.2,3.6,.4,{k:'nejumo'});by('psn','').forEach((S,i)=>{g(S,i%2?'porter':'merchant',-.9,1.4,PI-.4,inn);if(i%2)g(S,'squatter',1.7,.2,-E,inn)});
    by('pfr').forEach((S,i)=>{if(i%7===2)g(S,'hand',.9,1.9,PI,pea);if(i%7===5)g(S,i%2?'boy':'girl',-1,1.8,PI,kid);if(i%11===3)g(S,'squatwife',1.9,-.6,-E,pea)});
    w('_','porter',back(LANE[0][0].slice(4,10),1.2),.1,pea);w('_','merchant',back(LANE[0][0].slice(9,16),1),.4,eat);w('_','woman',back(LANE[0][0].slice(12,18),-1),.7,maid);w('_','yangban',back(LANE[0][0].slice(1,8),-1.1),.55,eat);w('_','farmer',back(LANE[0][0].slice(17,24),.9),.3,{k:'nesettle'});w('_','watergirl',back(LANE[4][0],.7),.2,maid);w('_','farmer',back(LANE[5][0],.7),.6,pea);w('_','porter',back(LANE[2][0].slice(0,6),.8),.35,load);w('_','hand',back(LANE[7][0],.7),.5,pea);
    // ---- Jeongneung
    many([['t','guard',-6,55,.2,tomb],['t','hand',8.4,82.6,.6,tomb],['t','servant',-14.6,78.6,1.2,tomb],['t','official',-.8,84.8,PI,green('nevis')],['t','servant',.9,87.2,PI,{k:'neserv'}],['t','elder',-38,89.4,1.2,queen],['t','boy',-37,90.4,1.9,kid],['t','guard',-47.4,90,-E,tomb],['k','servant',-2,5,.5,tomb],['k','squatwife',-10.6,1.4,1,maid],['k','woman',5,3,-.6,maid]]);g(s('smh','k'),'reader',1.4,.2,0,tomb);
    w('t','guard',[[-10,56],[-9,40],[-8.6,20],[-9.4,40],[-12,56],[-10,68],[-12,84],[-20,88],[-11,84]],.2,tomb);w('_','peddler',back(LANE[8][0].slice(2,9),.9),.4,road);w('_','monk',back(LANE[10][0].slice(3,10),.7),.6,monk);
    // ---- Bongguksa
    const B=s('sgd');g(B,'monk',-.6,.9,PI,monk);g(B,'granny',.9,1.6,PI,{k:'nepray'});many([['g','monk',-7,12,.4,monk],['g','monk',9,26,-.8,monk],['g','woman',4,7.2,PI,{k:'nepray'}],['g','hand',22.6,31.6,1.2,monk],['g','boy',-20,31,.8,{k:'nenovice'}]]);w('g','monk',[[0,45],[0,34],[-6,24],[-8,8],[6,7],[10,18],[2,32],[1,45]],.3,monk);
    // ---- Uireung
    many([['u','guard',-3.6,153.4,0,tomb],['u','guard',3.6,153.4,0,tomb],['u','servant',-12.6,124,1.2,tomb],['u','hand',12.6,104,.8,tomb],['u','official',-1.2,112,PI,green('nevis')],['u','officialw',.6,112.6,PI,blue('nevis')],['u','servant',2.4,116,PI,{k:'neserv'}],['u','guard',-9,92,.3,tomb],['v','servant',3,5,.5,tomb],['v','woman',-4,3,-.6,maid],['v','squatwife',9.8,1.6,-1,maid],['','elder',6652,-3470,.6,{k:'nevill'}],['','farmer',6646,-3430,1.2,{k:'nevill'}],['','boy',6654,-3462,2,kid],['','girl',6655,-3460.6,-1,kid],['','woman',6648,-3398,-1.4,maid]]);g(s('smh','v'),'reader',1.4,.2,0,tomb);
    w('u','guard',[[-13,112],[-12,92],[-9.4,60],[-9.8,20],[-10.6,60],[-13,92],[-14,112],[-10,140],[-9,146],[-11,136]],.2,tomb);w('_','farmer',back(LANE[11][0].slice(7,13),.9),.3,load);w('_','peddler',back(LANE[11][0].slice(1,6),-.9),.6,road)}
}
