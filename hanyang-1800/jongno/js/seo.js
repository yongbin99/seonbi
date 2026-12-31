// The western quarter about 1800: Myeongnyegung, the envoys' guesthouse Nambyeolgung, the arsenal, Taepyeonggwan, the tax office, the interpreters' office, the Training Command, the West School, the Right Police Bureau, Bongsangsi, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,at,plan,onLane,inPlot,oldSn,box,full} from './seobu.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV_=[3.9,3.3];
const EXT={sgd:[11.4,5.3],jjd:[10.8,4.7],msr:[8.4,6.3],syc:[9.6,11],gcj:[5.3,4.8],bowm:R2,arrm:R2,fdy:R2,gunyd:[4,1],rui:[11.7,8],myd:[5,3.4],cls:[9.9,4.1],eg:[6.6,4.6],ig:[5.9,6.6],og:[2.1,1.7],ajs:[8.3,5.5],jsc:[9.5,4.7],hdc:[12.2,3.7],hma:[.7,.3],v10:[5.2,.8],v5:[2.7,.8],v2:[1.4,.8],lou:LV_,lob:LV_,loc:LV_,lof:[.8,3.3],gw:[.2,2.3],dsc:[7.5,4.1],smh:[5,4.1],pdh:[8.2,4.7],pat:R2,lot:R2,cl3:[4.5,2.6],jal:[1.5,2.1],oeh:[7.1,6.7],frg:R2,bar:R2,sta:R1,hwa:R2,
  mrh:[8.2,4.8],slp:R2,gto:[2.6,3.3],gta:[3.6,5],ogg:[2,1.7],nca:[7.8,4.1],awn:[3.9,2.9],flg:[3.7,.3],arm:[4.9,.5],tgt:[5.8,1],mag:R2,wel:[2.5,2.5],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],prv:[1.9,1.6],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wep:R2,can:R2,brl:R2,stk:R2,slg:[2.9,1.3],dry:[3.4,1.6],pow:R2,hit:[5.4,.5],wod:[2.7,.6],cmd:[10.5,8.2]};
const RAD=[['m',70],['n',73],['g',64],['t',42],['s',69],['i',44],['h',53],['w',28],['u',37],['o',42]]; // rough radius of each plot
export class Seo extends Palace{
  constructor(...a){super(...a);this.file='seo';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,full);
    this.pv=[];const pv=(k,f,R)=>{const[u,v]=at(f,0,0),S=this.site(u,terrainH(u,v),v,FR[f].r,['Se_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    for(const[f,R]of RAD)pv('y'+f,f,R);
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    t('m',[[-34,-30,0,1.1],[-28,-36,1,1.0],[3,-34,2,1.15],[37,-37,0,1.05],[-26,4,6,.85],[33,14,2,1.0],[-2,34,5,1.0],[28,38,6,.8],[-36,24.8,0,.9],[35,-14,6,.8]]);
    t('n',[[52,-14.6,0,.9],[52.4,-26,1,.95],[52.6,-44,0,1.0],[37.4,-44.6,0,1.05],[37.6,-27,6,.8],[51.6,-20,6,.85],[41,-26,8,.8],[-52,-44,0,1.0],[-21,-43,1,.95],[3,-44,2,.95],[31,-15,6,.8],[-51,-17,0,.9],[14,34,2,1.1],[-20,34,2,1.1],[33,37,5,1.0],[-38,33,0,1.0],[22,8,6,.8],[-31.4,-5,8,.75]]);
    t('g',[[12,31,2,1.1],[-14,33,2,1.05],[33,-20,0,.9],[14,-2,2,.95],[-39,-38,0,.9]]);t('t',[[-24,-20,0,1.1],[-22,-6,1,1.0],[14,-25,2,1.15],[-13,-7.4,3,.95],[16,14,2,1.0],[-26,21,0,.95],[26,-22,0,1.05]]);
    t('s',[[-31,-15,2,1.05],[33,-14,2,1.0],[0,14,2,1.1],[-20,-14,6,.8]]);t('i',[[-9,13,5,1.05],[11,12.4,2,.95],[25,-16,6,.8],[-13,-18,0,.85]]);t('h',[[-23,-23,2,1.0],[14,26,2,1.1],[-24,3,0,.9],[14,-27,0,.9]]);
    t('w',[[-8,5.6,5,.95],[8.4,6,5,.95],[-17,-10,0,.8]]);t('u',[[12,14,2,.95],[-13,1,0,.85]]);t('o',[[-12,14,2,1.0],[9,-13.4,7,.9],[-27,-15,0,.9]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(즉조당|석어당|남별궁|군기시|태평관|선혜청|사역원|훈련도감|서학|우포도청|봉상시)/,[-620,430],50)}
  gone(o){if(o.lq===15||!o.dam&&!o.wall&&!o.br&&oldSn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,1.6)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return!!inPlot(x,z,.4)}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,R]of RAD){const[x,z]=at(f,0,0);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^([wv]\d+|r\w|og|ogg|wel|gto|arm|flg|prv|lof|gw|hma|awn|jal|hit|wod|slg|dry|gunyd|myd)$/.test(S.k)?N*(/^(r\w|gto|awn|myd)$/.test(S.k)?.7:.55):/^(sta|bar|lou|lob|loc|mag|slp|can|wep|pat|lot|bowm|arrm|fdy|frg|brl|stk|pow|hwa|rui)$/.test(S.k)?N*.62:/^(cmd|sgd|msr|syc|oeh)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=83;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},clerk={k:'oclerk'},sol={k:'qsol'},pol={k:'lpol'},smith={k:'lsmith'};
    // ---- Myeongnyegung: rents come in, eunuchs keep the books, two old servants look after the empty halls
    c('m','warder',-3.4,50.8,0,{k:'qwarder'});g(by('smh','m')[0],'eunuch',1.4,.2,0,{k:'qeun'});c('m','eunuch',36,36,-E,{k:'qeun'});c('m','porter',34,33,E,man);g(by('sgd')[0],'elder',-7,7.6,.3,{k:'qold'});g(by('jjd')[0],'servant',4,6.4,PI,{k:'qold2'});const LM=by('lou','m');g(LM[0],'servant',-.8,4.6,PI,man);g(LM[2],'courtlady',1,4.8,PI,{k:'qnain'});c('m','watergirl',26.2,-29.6,-1.8,maid);c('m','woman',-17,-39,PI,maid);
    w('m','courtlady',[[-6,16],[-3,10],[2,8.6],[24,9],[29,17],[24,10],[0,9.4]],.2,{k:'qnain'});w('m','porter',[[0,42],[10,37],[34,40],[30,30],[8,29],[-2,36]],.5,man);w('m','woman',[[-34,-6],[-34,-26],[-24,-40],[-2,-40],[-24,-39],[-33,-24]],.7,maid);
    // ---- Nambyeolgung stands empty between two embassies: it is swept and aired, the interpreters keep it
    c('n','guard',56.4,33.6,E,sol);c('n','guard',56.4,42.4,E,sol);c('n','merchant',38,38,-1.2,{k:'qgroom'});g(by('smh','n')[0],'reader',1.4,.2,0,{k:'qyeok'});g(by('nca','n')[0],'eunuch',1.4,5.4,.3,{k:'qeosil'});g(by('smh','n').at(-1),'student',1,.2,0,clerk);g(by('dsc','n')[0],'official',2.6,5.6,.4,green('qrye'));
    const Y=by('syc')[0];g(Y,'official',3.0,2.6,-.9,blue('qhead'));g(Y,'student',1.7,3.4,1.9,{k:'qyeok'});g(Y,'servant',-3.2,-3.4,PI,{k:'qsweep'});c('n','servant',-28,-17,2,{k:'qsweep'});const V=by('msr')[0];g(V,'yangban',-1.4,8.2,2.9,{k:'qsee'});g(V,'student',.2,8.8,-2.7,{k:'qyeok2'});g(V,'servant',-2.0,2.0,2.2,{k:'qsweep'});g(by('gcj')[0],'elder',.8,1.9,.2,{k:'qgard'});c('n','boy',41,-28.6,-.6,{k:'qboy'});
    w('n','officialw',[[0,24],[0,19],[0,8],[1,4.6],[4,8],[0,18]],.2,blue('qhead'));w('n','servant',[[46,38],[28,38],[3,37],[1,32],[4,38],[28,39.4],[45,39.4]],.5,man);w('n','woman',[[3,-17],[2,-22],[-15,-22],[-15,-40],[-14,-24],[4,-21],[8,-19]],.7,maid);
    // ---- the arsenal
    c('g','guard',-5.4,48,0,sol);c('g','guard',5.4,48,0,sol);g(by('dsc','g')[0],'councillor',0,-1.0,0,{k:'qgung'});g(by('dsc','g')[0],'official',-2.6,5.8,.2,blue('qpan'));const Fd=by('fdy');g(Fd[0],'servant',-1.4,.9,PI-.3,{k:'qcast'});g(Fd[0],'hand',.9,2.6,PI,{k:'qcast2'});g(Fd[1],'servant',1.4,4.2,PI,{k:'qcast2'});g(by('frg','g')[0],'servant',1.2,4.2,PI,smith);g(by('frg','g')[2],'servant',-1,4.2,PI,smith);
    const Bw=by('bowm');g(Bw[0],'merchant',-1.0,.35,PI,{k:'qbow'});g(Bw[0],'elder',1.6,2.4,PI,{k:'qbow2'});g(Bw[1],'servant',.4,2.4,PI,{k:'qbow2'});const Aw=by('arrm');g(Aw[0],'merchant',-1.3,-.2,PI,{k:'qarr'});g(Aw[1],'boy',.6,2.6,PI,{k:'qarrb'});c('g','official',-24.6,23.2,PI,green('qtest'));c('g','student',-21.6,23.4,PI,clerk);g(by('smh','g')[0],'reader',1.4,.2,0,clerk);g(by('wep','g')[0],'servant',0,3.9,PI,sol);c('g','guard',-5.4,-11.8,0,{k:'qpow'});g(by('stk')[0],'servant',1.4,4.4,PI,{k:'qnit'});g(by('pow')[0],'servant',-1,4.6,PI,{k:'qpow'});
    w('g','porter',[[0,37],[3,28],[26,33],[29,20],[28,4],[24,12],[10,26]],.2,man);w('g','runner',[[-29,30],[-29,10],[-28,-8],[-10,-9],[-3,-10],[-12,-7],[-27,8]],.5,sol);w('g','officialw',[[0,14],[6,16],[26,16],[27,-4],[14,-8],[8,12]],.8,blue('qpan'));
    // ---- Taepyeonggwan
    g(by('oeh','t')[0],'reader',-1.2,.4,.5,{k:'qtae'});c('t','elder',-10.6,-21.4,.9,{k:'qruin'});c('t','boy',4.6,-9.6,PI,{k:'qkid'});c('t','boy',6.2,-9.8,-2.6,{k:'qkid'});c('t','warder',-3.4,28.4,0,{k:'qwarder'});w('t','woman',[[-16,8],[-13,2],[-14,-8],[-13.6,1],[-10,14]],.4,maid);
    // ---- the tax office: rice boats have come up the river
    c('s','guard',-5.4,32,0,sol);c('s','guard',5.4,32,0,sol);g(by('dsc','s')[0],'councillor',0,-1,0,{k:'qdang'});g(by('dsc','s')[0],'student',2.4,-.2,-.6,clerk);const Md=by('myd');for(const[i,s]of[[0,1],[1,-1]]){g(Md[i],'servant',2.3,.0,-E,{k:'qmeas'});g(Md[i],'student',-.6,2.8,PI,{k:'qtax'});g(Md[i],'merchant',.6,-2.0,0,{k:'qtrib'})}const Ls=by('loc','s');g(Ls[0],'porter',0,4.8,PI,{k:'qload'});g(Ls[2],'porter',.4,4.8,PI,{k:'qload'});
    w('s','porter',[[0,24],[-6,18],[-24,7],[-48,9],[-50,-6],[-47,8],[-24,8.4],[-4,20]],.2,{k:'qload'});w('s','porter',[[1,24],[6,18],[26,7],[49,9],[51,-10],[48,8],[24,8.4],[4,20]],.6,{k:'qload'});w('s','officialw',[[0,8],[-8,9.6],[-16,10],[-4,8.6],[12,9.6],[4,7.6]],.4,green('qtax2'));
    // ---- the interpreters
    const K=by('cls')[0];g(K,'elder',-5.4,-1.75,0,{k:'qhan'});g(K,'student',-6.2,.2,PI-.4,{k:'qpup'});g(K,'reader',5.4,-1.75,0,{k:'qmanj'});g(K,'student',5.4,.2,PI,{k:'qpup2'});g(K,'student',-1.8,.2,PI,{k:'qpup3'});g(K,'student',1.8,.2,PI,{k:'qpup4'});g(by('nca','i')[0],'official',0,5.4,.3,blue('qjeong'));c('i','merchant',6,16.6,-1.4,{k:'qyeok'});c('i','merchant',4.6,17,1.6,{k:'qyeok2'});w('i','studentw',[[.6,20],[-4,14],[-19,12],[-20,-4],[-17,10],[-2,9.6],[12,7.6],[5,15]],.3,{k:'qpup'});
    // ---- the Training Command: spearmen at drill
    c('h','guard',-5.4,40.4,0,sol);c('h','guard',5.4,40.4,0,sol);const D=by('cmd','h')[0];g(D,'councillor',0,-1.7,0,{k:'qdae'});g(D,'official',-1.8,.4,.3,blue('qcheon'));g(D,'guard',-3.6,6.2,0,sol);g(D,'guard',3.6,6.2,0,sol);for(let i=0;i<5;i++)for(let j=0;j<4;j++)c('h','guard',-9+j*2.5,6+i*2.6,E,{k:'qdrill'});c('h','official',2.6,11,-E,blue('qgyo'));const Ba=by('bar','h');g(Ba[0],'merchant',-.8,4.6,.4,sol);g(Ba[1],'squatter',1.4,4.6,.8,sol);g(Ba[4],'washer',.6,4.8,PI,sol);g(by('awn','h')[0],'student',-.95,-.65,0,clerk);
    w('h','runner',[[0,30],[14,30],[26,28],[27,4],[24,28],[12,31]],.3,sol);w('h','officialw',[[4,-3],[10,-2],[13,2],[9,-1],[3,-1.6]],.6,blue('qcheon'));
    // ---- the West School
    const H=by('mrh','w')[0];g(H,'reader',0,-1.2,0,{k:'qhun'});g(H,'student',-2.2,.8,2.6,{k:'qhak'});g(H,'student',2.0,.9,-2.6,{k:'qhak'});w('w','studentw',[[.6,10],[-4,7.6],[-10,1.6],[-4,5],[4,3.4],[9.6,.6],[4,7]],.3,{k:'qhak'});
    // ---- the Right Police Bureau
    const J=by('pdh','u')[0];g(J,'councillor',0,-1.5,0,{k:'qupo'});g(J,'reader',2.3,-.1,-.5,clerk);c('u','warder',-2,5.4,2.7,pol);c('u','warder',1.4,5.6,-2.7,pol);c('u','yangban',8,8,-2.4,{k:'qrob'});c('u','guard',-2.8,25.6,0,pol);c('u','guard',2.8,25.6,0,pol);g(by('pat','u')[0],'servant',0,3.8,PI,pol);g(by('cl3','u')[0],'warder',2.6,3.6,.4,pol);w('u','runner',[[0,17],[-9,15],[-15,4],[-14,-11],[-15,2],[-6,13]],.5,pol);
    // ---- Bongsangsi
    const O=by('jsc','o')[0];g(O,'servant',-2,5.8,PI,{k:'qcook'});g(O,'woman',2.6,5.9,PI-.4,maid);g(by('hdc','o')[0],'student',2,5,PI,{k:'qbong'});g(by('ajs','o')[0],'official',-1.2,6.6,.2,green('qsi'));const Lo=by('lou','o');g(Lo[1],'servant',-.8,4.6,PI,man);w('o','porter',[[0,18],[-6,11],[-14,-9],[-4,-15],[10,-16],[-4,-14],[-12,-8]],.3,man)}
}
