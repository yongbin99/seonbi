// The harbours on the Han River about 1800 and the people in them: Mapo, Yongsan with the store of the Gunjagam, Seogang with Gwangheungchang, Seobinggo, Dumopo.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,at,plan,onLane,inPlot,box,full} from './hangang.js';
const PI=Math.PI,E=PI/2,H=[4.9,2.5],V=[3.8,3.3];
const EXT={jos:[3.2,12.6,-1.4],rsa:[1.9,10.5,-.6],rja:[1.9,10.5,-.6],rwo:[1.9,10.5,-.6],rup:[1.9,10.5,-.6],sma:[1.6,7.6,-.5],fer:[1.8,7.6,-.7],fsh:[1.1,4.2,-.4],raf:[2.1,14.4],gpk:[1.7,5.2],rmp:[1.1,6.6],net:[2.7,1.1,.4],slt:[5.1,3.5],jry:[4,2.4],fwd:[4.7,2.9,.4],tim:[6.2,3.5,-.3],shl:[4,1.5],ich:[8.6,5.5],icl:[2.6,1.2],
  hsa:H,hsb:H,hsc:H,hse:H,hst:[5.2,3,.5],psn:[1.2,.9],hha:[4.7,2.4],hhb:[3.6,2.4],hhc:[4.6,2.4],ldd:[2.2,1],drk:[2.9,.8],gsp:[1.6,.8],stk:[2.2,1.3],mwl:[2.5,.5],mws:[1.3,.5],sgt:[1.1,.5],oxa:[.9,1.4],oxb:[.9,1.4],pny:[.6,1.1],dga:[.3,.4],jig:[.6,.7],crt:[1,2.2],
  lou:V,lob:V,loc:V,lof:[.8,3.3],smh:[5,4.1],hma:[.7,.3],og:[2.1,1.7],gto:[2.6,3.2],wel:[2.5,2.5],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],can:V,myd:[5,3.4],heo:[4.7,2.5]};
const RAD=[['m',2,-40,120],['y',0,-20,90],['k',0,0,55],['s',0,-20,84],['g',0,0,55],['b',0,-20,66],['i',10,4,64],['d',0,-20,90]]; // middle and rough radius of each site
export class Han extends Palace{
  constructor(...a){super(...a);this.file='han';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube
    t('m',[[30,-52.6,4,1.2],[-104,-60,4,1.1],[108,-60,4,1.15],[14,-78,2,1.35],[-41.6,-91,6,.8],[-2,-90,7,.9],[62,-84,6,.85],[84,-88,2,1.05],[-88,-86,3,1.0]]);
    t('y',[[-8,-48.6,4,1.15],[80,-50,4,1.2],[-80,-47,4,1.1],[6,-58,2,1.2]]);t('s',[[-3.6,-50.4,4,1.2],[72,-48,4,1.1],[-71,-47.6,4,1.15],[6.6,-58,2,1.15]]);t('b',[[-10,-52,4,1.2],[8,-54,2,1.3],[52,-48,4,1.1],[-50,-48,4,1.05]]);t('d',[[-4,-52,4,1.15],[6.6,-55,2,1.25],[80,-49,4,1.1],[-78,-49,4,1.2]]);
    for(const f of'kg')t(f,[[-33,16,2,1.15],[30,24.4,2,1.2],[-8,20,5,1.0],[12,37,2,1.2],[-12,37.4,0,1.0]]);t('i',[[-42,27,0,1.05],[68,3,1,1.1],[52,24,2,1.2],[66,-14,0,1.0]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/(?!)/,[-3000,4000],50)}
  gone(o){if(o.dam||o.wall||o.br)return false;return !!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return!!inPlot(x,z,.4)}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return /^(jos|ich|rup)$/.test(S.k)?N*.95:/^(r..|fer|sma|slt|jry|fwd|tim|hs.|gto)$/.test(S.k)?N*.8:/^(w\d+|mw.|lof|sgt|hma|dga|gsp|psn|jig|gpk|rmp|fsh|net|ldd|pny)$/.test(S.k)?N*.5:N*.65}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=311;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},crew={k:'hgsagong'},car={k:'hgjim'},brk={k:'hggaek'},buy={k:'hgson'};
    // the ferries: people standing close, the ferrymen at their oars
    const fer=(S,L,q)=>{if(!S)return;g(S,'porter',-.35,-3.7,-.5,{k:'hgferry'});if(q)g(S,'commoner',.4,-3.9,.5,{k:'hgferry'});for(const[k,a,b,r,d]of L)g(S,k,a,b,r,d||{k:'hgride'})};
    const M=by('fer','m');fer(M[0],[['yangban',-.3,2.7,.2],['boy',.8,2.2,-.4],['woman',-.9,1.2,.5,maid],['peddler',.5,.8,2.6],['elder',-.5,-.3,1.2],['merchant',.9,-.8,-2.4],['farmer',-.6,-1.9,.3],['woman',.7,-2.3,-.6,maid]],1);fer(M[1],[['commoner',.3,2.2,PI],['porter',-.8,.4,2.8]]);
    fer(by('fer','d')[0],[['farmer',-.6,2.6,.3],['student',.6,1.9,-.3],['woman',-.4,.4,.8,maid],['peddler',.8,-.6,2.4],['commoner',-.7,-1.6,.2]],1);fer(by('fer','b')[0],[['merchant',.4,1.8,.4],['farmer',-.6,.2,2.4],['elder',.7,-1.4,-.8]],1);
    // crews on the boats
    for(const k of['rsa','rja','rwo'])by(k).forEach((S,i)=>{g(S,i%2?'porter':'commoner',i%2?.35:-.3,-6.3,i%2?2.2:.4,crew);if(i%2===0)g(S,'porter',-.2,5.9,PI*.9,car)});by('rup').forEach(S=>{g(S,'commoner',.2,-6.6,0,crew);g(S,'porter',-.35,5.6,.3,crew)});by('jos').forEach((S,i)=>{g(S,'guard',.9,5.0,-2.4,{k:'hggun'});g(S,'porter',-.8,.4,1.4,car);g(S,'porter',.9,-1.4,-1.2,car);g(S,'commoner',.2,-7.4,.6,crew)});
    by('sma').forEach(S=>g(S,'commoner',.2,-3.2,.5,crew));by('fsh').forEach((S,i)=>g(S,i%2?'farmer':'elder',-.25,-1.5,i%3?0:2.6,{k:'hgeobu'}));by('raf').forEach(S=>{g(S,'porter',0,-7.4,0,{k:'hgtte'});g(S,'farmer',.1,7.6,.2,{k:'hgtte'})});
    // ---- Mapo
    c('m','merchant',-90,-63.4,.3,brk);c('m','porter',-85.4,-63.2,-1.2,car);c('m','woman',-66,-63.2,PI,maid);c('m','merchant',-58,-63.8,.1,brk);c('m','commoner',-55,-62.8,PI,buy);c('m','woman',-36,-62.6,PI-.2,maid);c('m','merchant',-32,-63.6,.2,brk);g(by('psn','m')[0],'commoner',-.9,1.4,PI-.4,buy);g(by('psn','m')[1],'merchant',1.7,.2,-E,buy);c('m','woman',-20.6,-63.8,.2,{k:'hgjumo'});c('m','woman',52,-63.2,PI,maid);c('m','merchant',64,-63.6,.1,brk);c('m','peddler',91,-63,PI,buy);
    c('m','merchant',-20.9,-85.4,-.35,brk);c('m','commoner',-19.2,-84.2,-2.4,buy);c('m','porter',-20.9,-88.3,.9,car);c('m','woman',-15.6,-89.4,-1.9,{k:'hgjeot'});c('m','porter',-94.6,-66.2,-2.7,car);c('m','commoner',-97.6,-65.4,2.4,buy);c('m','merchant',-98.9,-67.2,.8,brk); // in the broker's yard and at the salt
    c('m','woman',-52.4,-45,PI,maid);c('m','merchant',-47,-46.4,-1.3,brk);c('m','woman',-40,-45.2,PI-.3,{k:'hgjeot'});c('m','farmer',-87,-44.7,.4,{k:'hgeobu'});c('m','farmer',-65.4,-42.4,PI,{k:'hgeobu'});c('m','porter',46.4,-45.4,2.6,car);c('m','farmer',69.6,-44.6,PI,{k:'hgmok'});c('m','commoner',84.4,-44.8,2.8,{k:'hgmok'});c('m','officialw',2,-40,.4,blue('hgseo'));c('m','servant',.6,-41,.9,{k:'hgseo2'});c('m','boy',20,-40,2,{k:'hgai'});c('m','girl',21,-39.4,-1.6,{k:'hgai2'});c('m','elder',15.6,-52.8,.6,{k:'hgold'});
    // on the sand: buyers bend over the goods, children, people waiting for the ferry
    for(const[f,k,x,z,r,o]of[['m','woman',1.6,-29.2,PI,maid],['m','merchant',-1,-32.4,1.2,brk],['m','farmer',-4.6,-34.6,1.4,{k:'hgeobu'}],['m','porter',-9.6,-28,2.2,car],['m','yangban',-15,-27,.8,{k:'hgyang'}],['m','servant',-16.2,-27.8,.8,{k:'hgseo2'}],['m','woman',-9,-41.4,.2,{k:'hgjeot'}],['m','elder',11.4,-5.4,-1.9,{k:'hgold'}],['m','peddler',7.6,-1,.3,{k:'hgride'}],['m','boy',-.8,-1.4,1.6,{k:'hgai'}],['m','woman',-88.6,-61,-2.6,maid],
      ['y','woman',-8.8,-15.4,2.8,maid],['y','porter',2.4,-18.4,-2.2,car],['y','merchant',-1,-15.8,-2.5,brk],['s','woman',4.2,-18.6,2.6,maid],['s','merchant',9.8,-17.4,-2.6,brk],['s','porter',1,-20.6,.6,car],['s','boy',-1.6,-14.4,2,{k:'hgai'}],['d','farmer',30.6,-9.6,-.6,{k:'hgmok'}],['d','porter',25.4,-14,.9,car],['d','merchant',22.4,-5,.8,brk],['d','woman',14,-24,PI,maid],['b','woman',5.4,-18,PI,maid],['b','porter',-3,-22,.4,car]])c(f,k,x,z,r,o);
    for(const S of by('hhc','m').concat(by('hha','m')).filter(S=>FR.m.of(S.x,S.z)[1]<-80))g(S,'merchant',2.2,3.6,.4,brk);w('m','porter',[[-79,-4],[-77,-24],[-70,-52],[-60,-60.6],[-58,-73],[-60,-78],[-58,-61],[-68,-52],[-76,-26],[-78,-5]],.1,car);w('m','porter',[[-40.6,-4],[-38,-26],[-24,-46],[-18,-59],[-18,-73],[-20,-78],[-18,-60],[-23,-47],[-37,-28],[-40,-5]],.4,car);
    w('m','yangban',[[140,-55.6],[60,-58.4],[24,-59.6],[-60,-58.6],[-140,-55.4]],.2,{k:'hgyang'});w('m','merchant',[[-140,-54.6],[-60,-56.6],[10,-57],[60,-56.8],[140,-54.4]],.6,brk);w('m','woman',[[92,-128],[44,-89],[24,-69],[14,-55],[9,-34],[7,-8],[9,-33],[15,-56],[25,-71],[45,-91]],.35,maid);w('m','peddler',[[148,-213],[94,-129],[43,-88],[22,-66],[-30,-59.4],[-90,-58.8]],.7,buy);w('m','commoner',[[-120,-57],[-20,-59.2],[50,-59.6],[130,-57.6]],.9,man);
    // ---- the granaries: clerks measure, porters carry
    for(const[f,o]of[['k','hggunja'],['g','hggwang']]){c(f,'guard',-3.6,33,0,{k:o+'g'});c(f,'guard',3.7,33,-.1,{k:o+'g'});const Y=by('myd',f)[0];g(Y,'porter',-1.4,2.9,PI,car);g(Y,'commoner',1.2,2.8,PI-.3,car);c(f,'official',11.4,8.4,-2.4,green(o));c(f,'officialw',12.8,6.4,-2,blue(o));c(f,'student',10,4.6,-1.6,{k:o+'s'});g(by('smh',f)[0],'reader',1.4,.2,0,{k:o+'r'});c(f,'porter',15.6,16.4,2,car);c(f,'farmer',20,19.6,-2.2,{k:o+'n'});
      w(f,'porter',[[0,37],[0,30],[0,22],[2,10],[-8,-8],[-12,-17],[-7,-8],[1,12],[0,26]],.1,car);w(f,'porter',[[0,37],[.6,30],[1.4,20],[20,6],[30,-2],[19,8],[2,21]],.55,car);w(f,'officialw',[[-14,14],[-4,14],[-12,-2],[-26,-6],[-28,10],[-24,15]],.3,blue(o));if(f==='g')for(const[k,a,b,r]of[['servant',-2.8,12,PI],['servant',-4.2,13.4,PI],['yangban',-6.4,11.6,2.4]])c(f,k,a,b,r,{k:'hgnok'})}
    // ---- Yongsan and Seogang
    for(const f of'ys'){c(f,'merchant',-58,-48.6,PI,buy);c(f,'woman',f==='y'?-36:18,-48.4,.2,{k:'hgjumo'});g(by('psn',f)[0],'commoner',-1.7,.1,E,buy);c(f,'officialw',-3.6,-36,.3,blue('hgjo'));c(f,'official',-5,-35,.7,green('hgjo'));c(f,'servant',-2.2,-35.4,-.6,{k:'hgseo2'});c(f,'guard',2.6,-34,.1,{k:'hggun'});c(f,'boy',24,-31,1,{k:'hgai'});c(f,'woman',30,-46.4,PI,maid);
      w(f,'porter',[[-18,-9],[-15,-24],[-4,-34],[0,-46],[-3,-33],[-14,-23]],.1,car);w(f,'merchant',[[-112,-42],[-60,-43.2],[60,-43.2],[112,-42]],.3,brk);w(f,'woman',[[110,-44],[56,-45],[-56,-45],[-110,-44]],.7,maid)}
    w('y','porter',[[0,-112],[-19,-98],[-25,-82],[-9,-64],[0,-47],[0,-30],[1,-47],[-8,-65],[-24,-83],[-18,-99]],.5,car);w('s','porter',[[0,-150],[17,-104],[25,-82],[11,-64],[0,-47],[0,-30],[1,-47],[12,-65],[26,-83],[18,-105]],.5,car);c('y','woman',28,-48.6,PI,maid);c('y','farmer',14.6,-51,PI,{k:'hgong'});
    // ---- Seobinggo: ice goes out on tickets
    const I=by('icl');g(I[0],'servant',-1,1.9,PI,{k:'hgbing'});g(I[0],'porter',2.4,1.3,-2.6,{k:'hgbing'});g(I[1],'servant',.8,1.9,PI,{k:'hgbing'});g(I[2],'porter',-.6,1.9,PI,{k:'hgbing'});c('i','official',-12,25,-1.2,green('hgbg'));c('i','servant',-13.4,25.4,1.4,{k:'hgbok'});c('i','servant',-14.4,24.4,1.2,{k:'hgbok'});c('i','guard',22,25,.2,{k:'hggun'});by('ich').forEach((S,i)=>i%3===0&&g(S,'porter',.3,1.2,i?PI:0,{k:'hgbing'}));g(by('smh','i')[0],'reader',1.4,.2,0,{k:'hgbgr'});
    w('i','porter',[[-42,27],[-20,27.4],[20,27.2],[40,26.8]],.2,{k:'hgbing'});w('b','porter',[[0,-107],[-21,-98],[-29,-82],[-13,-64],[0,-47],[0,-28],[1,-47],[-12,-65],[-28,-83],[-20,-99]],.4,car);w('b','woman',[[-80,-42.4],[-40,-43.6],[40,-43.4],[80,-42.4]],.3,maid);w('b','peddler',[[84,-41.8],[40,-42.6],[-40,-42.8],[-84,-41.8]],.8,buy);c('b','woman',-26,-48.6,.2,{k:'hgjumo'});g(by('psn','b')[0],'farmer',1.7,.1,-E,buy);c('b','farmer',17.6,-29.4,PI,{k:'hgeobu'});
    // ---- Dumopo
    c('d','merchant',-64,-48.8,.3,brk);c('d','porter',-52.6,-48.6,2.2,car);c('d','farmer',-42.4,-50.2,PI,{k:'hgmok'});c('d','farmer',30.6,-50.2,PI,{k:'hgmok'});c('d','commoner',19.4,-30.6,PI,{k:'hgmok'});c('d','woman',-26,-48.4,.2,{k:'hgjumo'});g(by('psn','d')[0],'porter',-1.7,.1,E,buy);c('d','merchant',12.4,-39,-.8,brk);c('d','elder',7.4,-49.6,.4,{k:'hgold'});c('d','woman',58,-48.6,.4,maid);
    w('d','porter',[[-64,-9],[-60,-26],[-55,-40],[-24,-43],[0,-46],[-13,-64],[-29,-82],[-12,-65],[1,-46],[-22,-42],[-54,-39],[-61,-25]],.2,car);w('d','merchant',[[-112,-42.4],[-60,-43.6],[60,-43.6],[112,-42.4]],.5,brk);w('d','woman',[[4,-190],[6,-140],[-19,-106],[-29,-82],[-13,-64],[0,-47],[1,-20],[1,-46],[-12,-65],[-28,-83],[-18,-107]],.7,maid)}
}
