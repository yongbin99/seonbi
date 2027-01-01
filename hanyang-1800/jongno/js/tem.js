// The temples outside the walls about 1800 and the people in them: monks, novices and nuns, women with their wishes, scholars who came for the view.
import {Palace} from './palace.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,within,box,full,LANE,WOOD} from './sacha.js';
const PI=Math.PI,E=PI/2;
const EXT={bwd:[8.6,7.2,1],sgd:[8.2,7.1,1],bmd:[6.2,5.5,1],cnd:[4.9,4.3],mtd:[4.9,4.3],omd:[7.1,6,1],cld:[5.9,5.2],tfh:[6.1,3.6],tfo:[2.7,1.3],ama:[5.4,2.9],gtm:[2.4,1.9],ujg:[5,4.5],sng:[2.4,2.2],lru:[5.9,3.9],lrb:[5.9,3.9],yoa:[9.5,3.7],yob:[9.5,3.7],jgb:[2.9,2.9],dmr:[5.4,4.2,1.5],tap:[1.1,1.1],bdo:[2.5,1.1],spr:[1.3,3.3],lin:[2.5,.3],tr6:[3.1,4.6],tr3:[1.6,4.6],trs:[1.6,4.6],gts:[2.6,1.9],gtb:[2.6,1.9],
  w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wel:[2.5,2.5],wod:[2.7,.6],jng:[3.7,2.9],vgt:[3.9,3.1],jig:[.6,.7]};
const RAD=[['b',0,14,40],['h',0,16,38],['c',2,0,32],['d',0,1,10],['o',0,12,34],['m',4,4,22],['u',0,11,34],['v',0,1,10],['w',0,1,10],['l',0,15,36],['n',0,5,22]];
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Tem extends Palace{
  constructor(...a){super(...a);this.file='tem';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.monks()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube
    t('b',[[-13,0.6,5,1.25],[13.4,20.6,2,1.1],[11,-8.6,0,1.15],[-9.6,-15.8,0,1.2],[-22,-14.6,1,1.25],[3,-15,1,1.3],[14,-15,0,1.25],[26,-14.6,3,1.2],[-29,3.4,1,1.2],[28.6,2.6,0,1.15],[-10.4,27.8,6,.9],[-16,39.8,2,1.25],[12.6,40,2,1.15],[24,40.4,0,1.2],[-28.4,39.6,1,1.15],[-34,20,3,1.1],[34,22,1,1.2],[-34.6,-4,0,1.25],[35,6,3,1.15],[-2,47,1,1.1],[6,49,0,1.2],[-18,48,2,1.1]]);
    t('h',[[-12.4,0,2,1.25],[13,-.6,0,1.2],[-20,-5,1,1.25],[21,-6,0,1.25],[3,-14,1,1.3],[-9,-14.6,0,1.2],[12,-15,3,1.2],[9.6,29.6,5,1.1],[-7.6,31.4,6,.95],[-30,8.6,1,1.15],[30,13.6,3,1.1],[9,46,0,1.25],[-9,47,1,1.2],[22,47,2,1.05],[-22,46.6,3,1.1],[34,26,1,1.2],[-34,26,0,1.15]]);
    t('c',[[-8.6,-12,2,1.1],[8.6,-14,0,1.1],[1,-21,1,1.25],[-17.6,-20,0,1.2],[21.4,-21,1,1.2],[-7,7.4,6,.9],[22.4,11.4,0,1.1],[22.8,22.4,1,1.15],[12.6,21.6,2,.95],[-19.4,9.8,7,.95],[-24,-8,3,1.1],[28,0,1,1.15],[28,-12,0,1.2]]);
    t('o',[[-10.4,-2.6,2,1.1],[10.8,-4,5,1.05],[1,-13,0,1.2],[-14,-9,1,1.15],[14,-9,1,1.2],[8.4,26,6,.95],[-7.4,27,7,.9],[-26.6,10,0,1.1],[27,8,3,1.1],[9,36.6,2,1.15],[-9.4,36,1,1.1],[-26,32.6,0,1.15]]);
    t('m',[[-8.4,-9.4,0,1.15],[8,-10.4,1,1.15],[-13.4,3,2,1.05],[5.4,11.6,6,.9],[-11.6,15.6,7,.9],[13,-15,0,1.2],[24.4,14,3,1.05]]);
    t('u',[[-11.6,-4,2,1.15],[11.4,-5.4,0,1.15],[-3,-13.6,1,1.25],[7,-14,0,1.2],[-15,-9.6,0,1.2],[16,-9,1,1.15],[7.4,24.4,6,.95],[-7,19.6,7,.9],[-29.6,4,3,1.1],[30,8,1,1.15],[6.4,36.6,2,1.25],[-7,37,0,1.15],[-22,35.4,1,1.1],[23,35,3,1.1],[0,46,4,1.05]]);t('v',[[-7.6,-4.6,6,.95],[8,-4,0,1.05],[-9.6,8.6,2,.95]]);t('w',[[7.6,-4.4,1,1.05],[-8,-4,7,.9],[9,7,6,.95]]);
    t('l',[[-11.4,-4,5,1.25],[11.6,-5,0,1.2],[20,-3,1,1.15],[2,-15.6,1,1.25],[-8,-16,0,1.2],[13,-16,0,1.2],[25.6,5,3,1.1],[-26.6,8,6,.95],[-7.4,29,7,.95],[7,45,2,1.3],[-9,45.6,1,1.2],[-22,44.6,0,1.1],[22,45,3,1.1],[-32,24,0,1.15],[32.6,28,1,1.1]]);t('n',[[8.6,-5.4,0,1.1],[-16,-7,1,1.15],[2,-12,0,1.15],[-9,13,6,.95],[16.4,14.6,2,1],[7,21,2,1.05],[-20,8,3,1.05]]);
    // the old pines of Dongmangbong, and thicker woods round the temples in the hills
    let sd=91;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};for(const[X,Z,r0,r1,n]of[[3076,-842,14,110,70],[...at('b',0,2),30,78,90],[...at('h',0,4),30,78,90],[...at('c',0,-4),26,56,26],[...at('o',0,4),32,60,24],[...at('u',0,2),36,62,26]])for(let i=0;i<n;i++){const r=r0+R()*(r1-r0),w=R()*6.283,x=X+r*Math.cos(w),z=Z+r*Math.sin(w);if(onLane(x,z,2.4)||inPlot(x,z,3)||T.some(q=>Math.hypot(q[0]-x,q[1]-z)<6.5)||this.city.hd.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.7+3))continue;T.push([x,z,R()<.84?i&1:3,.95+R()*.4])}
    // the wood on Cheonjangsan, thinner toward the plain
    for(let i=0;i<1300;i++){const x=5352+R()*560,z=-3060+R()*900;if(R()<(5470-x)/240||!within(WOOD,x+6,z)||onLane(x,z,3)||inPlot(x,z,4)||T.some(q=>Math.abs(q[0]-x)<6.5&&Math.hypot(q[0]-x,q[1]-z)<6.5))continue;T.push([x,z,R()<.86?i&1:3,.95+R()*.45])}
    for(let i=0;i<26;i++){const x=5190+R()*150,z=-2960+R()*760;if(onLane(x,z,3)||inPlot(x,z,5)||T.some(q=>Math.hypot(q[0]-x,q[1]-z)<9))continue;T.push([x,z,[0,3,2,6][i%4],.85+R()*.35])}
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    for(const[f,r]of[['b',70],['h',70],['c',50],['o',60]])this.clear(/^(봉원사|신흥사|청룡사|보문사)/,at(f,0,10),r)}
  gone(o){if(o.br||o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);if(!f||f==='d')return false;const[,b]=FR[f].of(x,z);if(f==='b')return b>-9&&b<37;if(f==='h')return b>-9&&b<40;if(f==='c')return b>-16;if(f==='o')return b>-8&&b<31;if(f==='u')return b>-7&&b<30.6;if(f==='l')return b>-8&&b<40.6;return b>-10&&b<18}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(bwd|sgd|bmd|cnd|mtd|ujg|omd|cld|tfh)$/.test(S.k)?N*1.1:/^(w\d+|tr.|lin|spr|wel|wod|jng|vgt)$/.test(S.k)?N*.6:/^jig$/.test(S.k)?N*.5:N*.8}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=911;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,f?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0];
    const mk=k=>({k}),wid={a:[.95,.94,.90],b:[.34,.42,.52],k:'tvlady'},maid={a:[.96,.95,.90],b:[.58,.66,.62],k:'tvmaid'},kid=mk('tvkid'),sch=mk('tvsch'),serv=mk('tvserv');
    // ---- Bongwonsa: the service in the hall, monks at their books, guests below the pavilion
    const B=s('bwd');g(B,'monkp',-.5,2.95,PI,mk('tvpray'));g(B,'monkp',-1.9,1.9,PI+.2,mk('tvpray'));g(B,'monkr',1.9,1.5,PI-.3,mk('tvsit'));g(B,'monkr',1.9,2.55,PI-.2,mk('tvsit'));g(B,'lady',3.4,2.9,PI,wid);c('b','abbot',-4.4,8.2,.5,mk('tvabbot'));c('b','official',-3.2,7.2,-1.9,mk('tvking'));
    const U=s('ujg');g(U,'monkp',-.42,1.75,PI,mk('tvroyal'));const Y=s('yoa','b');g(Y,'monkr',-2.5,.1,PI,mk('tvsit'));g(Y,'monkr',-.2,.1,PI,mk('tvsit'));g(Y,'monkr',.95,1.3,PI+.4,mk('tvsit'));g(Y,'novice',-7.2,.4,2.4,mk('tvkit'));const Y2=s('yob','b');g(Y2,'monkr',2.9,.2,0,mk('tvdisc'));g(Y2,'monk',.6,4.4,.3,mk('tvdisc'));
    c('b','novice',-9.2,15.4,-2.3,mk('tvwater'));c('b','woodmonk',-22.4,18.8,-.9,mk('tvwood'));c('b','novice',5.6,16.8,2.8,mk('tvsweep'));c('b','yangban',-2.4,24.6,.3,sch);c('b','student',-.8,25.4,-.7,sch);c('b','boy',-4.0,25.6,1.3,serv);c('b','granny',2.6,11.9,PI,mk('tvold'));c('b','woman',3.8,12.4,PI+.2,maid);c('b','mother',-26.4,-3.6,PI,mk('tvold'));c('b','monkh',-25,-2.8,PI+.2,mk('tvstup'));
    w('b','monk',[[-9,40.5],[-9,34],[-8,22],[0,13],[0,7.4],[-10,7.2],[-20,7],[-10,7.2],[0,7.4],[0,13],[8,22],[8,34],[-9,34]],.2,mk('tvmonk'));w('b','monk',[[13.6,22],[6,14],[0,13],[0,7.4],[12,6.8],[17,5.2],[12,6.8],[0,7.4],[0,13],[6,14]],.6,mk('tvmonk2'));w('b','novice',[[-14,30],[-4,24],[6,26],[13,31],[6,36],[-6,36],[-14,34]],.4,mk('tvnov'));
    // ---- Sinheungsa: the hall with the thousand hands, guests from the city
    const H=s('sgd');g(H,'monkp',-.5,2.45,PI,mk('tvthou'));g(H,'monkr',1.7,1.35,PI-.3,mk('tvsit'));g(H,'granny',-1.7,2.5,PI,mk('tvold'));g(H,'mother',-2.6,2.9,PI-.1,mk('tvmoth'));c('h','abbot',4.4,6.6,-.4,mk('tvhall'));c('h','merchant',3.0,7.2,1.7,mk('tvgive'));const hy=by('yob','h');g(hy[0],'monkr',-2.5,.1,PI,mk('tvsit'));g(hy[0],'monkr',.95,1.3,PI+.4,mk('tvsit'));g(hy[1],'monkr',2.9,.2,0,mk('tvsit'));g(hy[1],'novice',-7.2,.4,2.4,mk('tvkit'));
    c('h','novice',-7.2,18,-2.3,mk('tvwater'));c('h','woodmonk',22.6,29,2.2,mk('tvwood'));c('h','lady',-3.2,19,PI-.2,wid);c('h','servant',-4.4,20.2,PI,serv);c('h','girl',-2.2,19.8,PI,kid);c('h','yangban',3.4,31,2.8,sch);c('h','student',4.6,30.2,-2.4,sch);c('h','monkh',1.9,43.2,-.6,mk('tvbeg'));
    w('h','monk',[[0,44],[0,36],[-6,26],[0,16],[0,5.6],[-10,4.4],[0,5.6],[0,16],[7,24],[0,36]],.3,mk('tvmonk'));w('h','monk',[[12,20],[3,20],[-10,24],[-10,33],[6,36],[11,32]],.7,mk('tvmonk2'));
    // ---- Cheongnyongsa: nuns; visitors before the king's stele
    const C=s('cnd');g(C,'nunp',-.42,1.95,PI,mk('tvnunp'));g(C,'nuns',1.2,1.0,PI-.3,mk('tvnuns'));g(C,'nuns',-1.2,1.0,PI+.3,mk('tvnuns'));const cy=by('yob','c');g(cy[0],'nuns',-2.5,.1,PI,mk('tvnuns'));g(cy[0],'nuns',-.2,.1,PI,mk('tvnuns'));g(cy[0],'nuns',.95,1.3,PI+.4,mk('tvnuns'));g(cy[0],'nunw',-7.3,.5,2.4,mk('tvcook'));g(cy[1],'nuns',2.9,.2,0,mk('tvold2'));g(cy[1],'nunw',5.6,4.8,.4,mk('tvgak'));
    c('c','nunw',7.4,7.0,1.0,mk('tvsuin'));c('c','lady',-2.6,2.8,PI-.2,wid);c('c','woman',-3.8,3.8,PI,maid);c('c','yangban',17.0,21.9,PI-.1,mk('tvstele'));c('c','student',19.6,22.1,PI+.2,mk('tvstele2'));c('c','boy',21.4,20.6,-2.0,serv);c('c','nunp',18.0,14.6,0,mk('tvbow'));
    w('c','nun',[[0,20],[7.6,18.4],[7.6,6],[0,2],[0,-3.4],[-7,0],[-7,9],[-7.6,18.4]],.2,mk('tvnun'));w('c','nun',[[8.6,-2],[2,4],[-7,2],[-7,-6],[0,-4],[7.4,-6]],.6,mk('tvnun'));
    c('d','elder',-3.1,4.3,PI-.6,mk('tvhill'));c('d','student',2.7,4.9,PI+.5,mk('tvhill2'));c('d','lady',3.8,4.1,PI+.8,mk('tvhill3'));
    // ---- Bomunsa and Mitasa
    const O=s('bmd');g(O,'nunp',-.5,2.45,PI,mk('tvnunp'));g(O,'nuns',1.3,1.25,PI-.3,mk('tvnuns'));g(O,'granny',-1.4,1.9,PI,mk('tvold'));const oy=by('yob','o');g(oy[0],'nuns',-2.5,.1,PI,mk('tvnuns'));g(oy[0],'nuns',.95,1.3,PI+.4,mk('tvnuns'));g(oy[0],'nunw',-7.3,.5,2.4,mk('tvcook'));g(oy[1],'nuns',2.9,.2,0,mk('tvold2'));g(oy[1],'nuns',-.2,.1,PI,mk('tvnuns'));
    c('o','nunw',-6.4,13.8,-2.3,mk('tvwash'));c('o','nunw',21.6,12.4,.6,mk('tvwash'));c('o','nunw',-19.4,2.2,-2.6,mk('tvgard'));c('o','mother',2.4,17,PI,mk('tvmoth'));c('o','girl',3.4,17.6,PI-.3,kid);c('o','lady',-2.4,20.6,PI-.2,wid);c('o','servant',-3.6,22,PI,serv);c('o','peddler',3.4,33.6,-2.8,mk('tvped'));c('o','nunw',2.2,34.8,.8,mk('tvgate'));
    w('o','nun',[[0,34],[0,26],[-6.6,20],[0,13],[0,5.6],[8.8,4],[0,5.6],[0,13],[7,20],[0,26]],.25,mk('tvnun'));w('o','nun',[[8.6,14],[-3,14],[-9,23],[4,28],[9.6,24]],.7,mk('tvnun'));
    const M=s('mtd');g(M,'nunp',-.42,1.95,PI,mk('tvnunp'));const my=s('yob','m');g(my,'nuns',-2.5,.1,PI,mk('tvnuns'));g(my,'nuns',2.9,.2,0,mk('tvold2'));c('m','woman',1.9,8.6,-2.5,mk('tvpag'));c('m','granny',-1.9,8.2,2.5,mk('tvpag'));c('m','nunw',-6.9,8.6,-1.7,mk('tvwash'));w('m','nun',[[2.4,6.4],[1.7,8.1],[0,8.8],[-1.7,8.1],[-2.4,6.4],[-1.7,4.7],[0,4],[1.7,4.7]],.1,mk('tvround'));
    // ---- Mitasa above Dumopo: nuns at the service, one of the palace women who gave for the statues, work in the yard
    const gr={a:[.60,.59,.56],b:[.66,.64,.60]},D=s('omd');g(D,'nunp',-.5,2.05,PI,mk('tvnunp'));g(D,'nuns',1.5,1.25,PI-.3,mk('tvnuns'));g(D,'nuns',-1.5,1.25,PI+.3,mk('tvnuns'));g(D,'lady',1.6,2.35,PI-.1,{a:[.80,.86,.78],b:[.30,.36,.50],k:'tvpal'});const uy=s('yob','u');g(uy,'nuns',-2.5,.1,PI,mk('tvnuns'));g(uy,'nuns',-.2,.1,PI,mk('tvnuns'));g(uy,'nuns',.95,1.3,PI+.4,mk('tvnuns'));g(uy,'nunw',-7.3,.5,2.4,mk('tvcook'));g(uy,'nuns',2.9,.2,0,mk('tvold2'));
    for(const q of['u','v','w']){const A=s('ama',q);g(A,'nuns',3.5,.95,PI,mk('tvnuns'));if(q!=='v')g(A,'nunw',1.6,.9,.2,mk('tvami'));if(q==='w')g(A,'nunp',-.65,1.0,PI,mk('tvnunp'))}
    c('u','nunw',-6.2,13.8,-1.9,mk('tvwash'));c('u','nunw',18,-.6,2.4,mk('tvgard'));c('u','mother',2.2,13.4,PI,mk('tvmoth'));c('u','girl',3.2,13.9,PI-.3,kid);c('u','woman',-3.0,20.4,2.0,mk('tvpalm'));c('u','nun',-1.8,19.7,-1.2,mk('tvpaln'));c('u','peddler',3.2,33.4,-2.8,mk('tvfish'));c('u','nunw',1.9,34.2,1.5,mk('tvfishn'));c('v','nunw',-3.0,4.6,-1.9,mk('tvgard'));c('w','granny',-1.9,4.5,1.2,mk('tvold'));c('w','nunw',-.9,5.1,-1.9,mk('tvami'));
    w('u','nun',[[0,35],[0,27],[-5,21],[0,12],[0,4.6],[9,3.4],[0,4.6],[0,12],[6,20],[0,27]],.25,mk('tvnun3'));w('u','nun',[[8,12],[-3,12],[-9,18],[-6,27],[5,25],[9.4,17]],.7,mk('tvnun3'));
    // ---- Cheongnyangsa: bean curd for the tomb. Who lived here in 1800 is not recorded; monks, since the later map tells the temple and the house of nuns apart
    const K=s('cld');g(K,'monkp',-.4,1.95,PI,mk('tvpray'));g(K,'monkr',1.3,1.15,PI-.3,mk('tvsit'));const V=s('tfh');g(V,'squatter',-3.02,.95,-E,{...gr,k:'tvmill'});g(V,'squatter',-3.1,-1.2,-E,{...gr,k:'tvmill'});g(V,'hand',-.15,-.06,PI,{...gr,k:'tvcurd'});g(V,'novice',-1.5,1.84,PI,mk('tvcut'));g(V,'novice',3.5,-.68,PI,mk('tvpress'));g(V,'monk',1.05,1.75,2.6,mk('tvtofu'));
    const Z=s('tfo');g(Z,'squatter',-1.35,1.62,PI,{...gr,k:'tvbean'});g(Z,'porter',2.9,-.3,-E,mk('tvcarry'));c('l','official',4.9,26.2,1.9,mk('tvtomb'));c('l','servant',4.2,27.5,1.4,mk('tvcarry'));const ly=s('yob','l');g(ly,'monkr',-2.5,.1,PI,mk('tvsit'));g(ly,'monkr',2.9,.2,0,mk('tvpoor'));g(ly,'novice',-7.2,.4,2.4,mk('tvkit'));
    c('l','abbot',-2.6,13.4,.6,mk('tvhard'));c('l','woodmonk',22.4,20.8,1.2,mk('tvwood'));c('l','novice',17.6,35.6,-.9,mk('tvpail'));c('l','monkh',2.1,44.4,-.5,mk('tvbeg'));w('l','monk',[[0,45],[0,34],[-6,26],[0,14],[0,4.6],[-9,3],[0,4.6],[0,14],[4,20],[3,32]],.3,mk('tvtofu'));
    // ---- the nuns' house beside it
    const ny=s('yob','n');g(ny,'nuns',-2.5,.1,PI,mk('tvnuns'));g(ny,'nuns',.95,1.3,PI+.4,mk('tvnuns'));g(ny,'nunw',-7.3,.5,2.4,mk('tvcook'));g(s('ama','n'),'nuns',3.5,.95,PI,mk('tvold2'));c('n','nunw',-9.8,8.2,-2.0,mk('tvsoy'));c('n','nunw',2.2,10.4,1.7,mk('tvgard'));w('n','nun',[[0,20],[0,13],[-6,7],[-1,2.6],[6,4],[4,9]],.4,mk('tvnun4'));
    // ---- on the paths
    const r=(L,d,q)=>{let l=0;for(let i=1;i<L.length;i++){const[a,b]=L[i-1],D=Math.hypot(L[i][0]-a,L[i][1]-b);if(l+D>=d||i===L.length-1){const t=Math.min(1,(d-l)/D),u=(L[i][0]-a)/D,v=(L[i][1]-b)/D;return[a+u*D*t-v*q,b+v*D*t+u*q]}l+=D}},back=(i,d0,d1,q)=>{const P=LANE[i][0],L=[];for(let d=d0;d<d1;d+=12)L.push(r(P,d,q));for(let d=d1;d>d0;d-=12)L.push(r(P,d,-q));return L};
    w(0,'monkh',back(0,16,260,.5),.1,mk('tvbeg'));w(0,'woman',back(0,10,180,.55),.5,maid);w(0,'yangban',back(0,30,330,.5),.8,sch);w(0,'monkh',back(1,12,240,.5),.3,mk('tvbeg'));w(0,'porter',back(1,20,300,.55),.7,mk('tvrice'));w(0,'nun',back(2,10,150,.55),.2,mk('tvnun'));w(0,'woman',back(2,6,160,.6),.6,maid);w(0,'student',back(5,4,150,.4),.4,mk('tvhill2'));
    w(0,'nun',back(6,8,124,.5),.3,mk('tvnun3'));w(0,'woman',back(6,4,110,.55),.7,maid);w(0,'porter',back(6,10,126,.5),.95,mk('tvrice'));w(0,'porter',back(11,10,330,.45),.15,mk('tvcarry'));w(0,'porter',back(11,10,330,.45),.2,mk('tvcarry'));w(0,'monkh',back(9,16,420,.6),.5,mk('tvbeg'));w(0,'porter',back(9,20,380,.6),.75,mk('tvbeans'));w(0,'nun',back(9,10,240,.6),.1,mk('tvnun4'))}
}
