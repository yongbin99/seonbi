// The eastern quarter about 1800: the shrine Gyeongmogung and the garden Hamchunwon, the camp of the King's Own Guard, the Royal Guards Command, the Left Police Bureau and Eouigung, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC,openings} from './garden.js';
import {F as FR,at,plan,onLane,inPlot,water,oldDn,box} from './dongbu.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV_=[3.9,3.3];
const EXT={mh:[9.5,7.1],te:[23.7,48],ia:[5.2,4],ig:[5.9,6.6],eg:[6.6,4.6],pan:[1.6,1.6],alt:[2.2,1.8],tnt:[1.4,1.4],pit:[1.4,1.4],wpa:[8,3.4],wpb:[8,3.4],scr:[6,2.8],ilm:[2.1,1.7],tnr:[2.7,3.1],clp:[2.7,3.1],cor:R1,bat:R2,g3:R2,ajs:[8.3,5.5],mml:[5.4,4.4],hdc:[12.2,3.7],jsc:[9.5,4.7],wga:[6.1,3],agc:[8.4,3.6],ins:[8.2,3.6],wel:[2.5,2.5],hma:[.7,.3],og:[2.1,1.7],
  pdh:[8.2,4.7],pat:R2,lot:R2,cl3:[4.5,2.6],jal:[1.5,2.1],frg:R2,bar:R2,wep:R2,can:R2,sta:R1,ra:R1,rb:R1,rc:R2,re:R2,rh:[2.6,3],rf:[.7,2.9],gw:[.2,2.3],mig:R2,hwa:R2,opn:R2,cmd:[10.5,8.2],tgt:[5.8,1],arm:[4.9,.5],flg:[3.7,.3],gto:[2.6,3.3],gtc:[2.6,3.3],gta:[3.6,5],nca:[7.8,4.1],bgd:[2.5,2.5],hit:[5.4,.5],ogg:[2,1.7],
  lou:LV_,lob:LV_,loc:LV_,lof:[.8,3.3],nih:[11.7,7.9],oeh:[7.1,6.7],dsc:[7.5,4.1],smh:[5,4.1],hxp:[2.5,5.4],gkt:[7.5,8.7],sam:[5.2,3],pn1:[8,7],pn2:[23.7,18.7],pn3:[4,3],jrs:[2.4,.8],prv:[1.9,1.6],jyr:[5.1,4.6],jb:[5.1,4.6],wed:[7.7,4.6],uhg:[6.1,3.6],gyh:[5.4,4.5],
  w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],v10:[5.1,.8],v5:[2.6,.8],v2:[1.3,.8],l10:[5.1,.7],l5:[2.6,.7],l2:[1.3,.7]};
export class Don extends Palace{
  constructor(...a){super(...a);this.file='don';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,'L_');
    this.pv=[];const pv=(k,f,R,t)=>{const[u,v]=at(f,0,0),S=this.site(u,terrainH(u,v),v,FR[f].r,['L_'+k],null,R,t,{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('yg','g',72,'b');pv('yh','g',92,'b');pv('ym','g',118,'b');pv('yi','g',124,'b');pv('yo','g',172,'b');pv('yp','p',34,'a');pv('ye','e',56,'a');
    // trees: at the camp and at Eouigung after the pictures, as far as they can be told apart; pines round the shrine and in the garden
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])});
    t('g',[[-48,-20,0,1.1],[-41,6,0,1.2],[-50,31,1,1.05],[-40,52,0,1.0],[-51,58,0,1.15],[-37,29,3,.8],[63,-20,0,1.05],[46,-14,0,1.2],[44,10,1,1.1],[62,16,0,1.15],[45,27,0,.95],[63,40,3,.85],[-20,-28,0,1.0],[4,-28.4,0,1.1],[24,-28,1,.95],[-49,116,3,1.0],[-49,150,0,1.1],[-22,152,2,1.05],[14,128,3,.9],[14,152,2,1.0],[46,152,0,1.0],[62,140,1,1.0],[62.6,116,6,.8],[-37,130,6,.8],[37,57,6,.7],[63.6,90,0,.9]]);
    t('y',[[40.1,-139.1,3,1.55],[59.7,-147,3,1.15],[48.6,-215,2,.9],[67,-199,2,.85],[41.8,-69,2,1.05],[41.6,-34.4,2,1.0],[93.2,-34,2,.95],[66,-74,2,1.1],[84,-74,2,.95],[24.6,-90,3,.95],[24,-52,0,.95],[14,-30,3,1.05],[25.6,-22,6,.85],[47,-90,4,1.0],[52,-83,6,.8],[70.8,-19.6,6,.65],[86.4,-10,6,.7],[107,-166,3,.95],[118,-136,6,.8],[89,-218,3,.85],[84,-184,6,.75],[36,-215,6,.75]]);
    t('u',[[-30,-14,0,1.0],[-42,-20,0,1.15],[-20,-22,1,.95],[-44,-36,1,1.0],[-28,-38,3,1.0],[-12,-14,6,.8],[-40,4,4,1.0],[-32,12,6,.85],[-44,18,2,1.05],[-28,24,6,.7],[6,-40,6,.85],[24,-39.6,0,1.0],[34,-38,3,.95],[40,-20,6,.75],[21.6,-20,6,.65],[-20,37,4,.85],[-47,-41,9,1.2],[-39,-41.4,10,1.0],[-24,-41,9,1.1],[-14,-41,10,1.1],[-6,-39,9,1.2],[-46,-26,10,1.0],[-36,-28,8,.8],[-46.6,-10,9,1.1],[-24,-9,10,1.0],[-20,-9,9,.9],[-8,-9,10,1.1],[-6,-20,9,1.0],[-13,-30,8,.7],[-34,-33,10,.9],[-46,8,9,1.1],[-45.6,24,10,1.0],[-34,25.6,9,1.0]]);
    t('e',[[-33,8.6,2,1.05],[34,12,2,1.0],[-20,-20,0,.95],[20,-22,1,.95],[38,-31,3,.9],[-39,-31,6,.8],[13,-27,6,.7]]);t('p',[[-12,12,2,.95],[14.6,-9.6,6,.8],[21.4,20.4,6,.7],[-11.6,-14.6,1,.8]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);this.trees[26][1]+=1.0; // the old ginkgo of the camp stands on its terrace
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(경모궁|좌포도청|어영청|장용영|어의궁)/,[1420,-600],50)}
  gone(o){if(o.lq===12||!o.dam&&!o.wall&&!o.br&&oldDn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,2.2)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return box(x,z)&&!!inPlot(x,z,.4,'h')}
  // the garden wood: thick with pines and oaks, but for its paths
  garden(x,z){if(!box(x,z))return 0;if(this.bare(x,z)||water(x,z,.6))return 2;if(inPlot(x,z,-1.6)!=='h')return 0;const[a,b]=FR.h.of(x,z);return Math.abs(a-4)<2.4||Math.abs(b+75+(a+12)*-.3)<3&&a<4||Math.abs(b+90)<2.6&&a>2?2:1}
  near(p){let d=1e9;for(const[f,a,b,R]of[['g',6,64,110],['y',50,-119,130],['u',0,0,60],['e',0,0,52],['p',0,0,32],['h',0,0,150]]){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^([wvl]\d|l\d+|v\d+|r\w|ogg|og|wel|gto|gtc|gta|hma|arm|flg|pan|alt|tnt|pit|jrs|prv|jal|bgd|lof|gw|cor|hit)$/.test(S.k)?N*(/^(r\w|gto|gta|bgd|cor)$/.test(S.k)?.7:.55):/^(sta|wep|can|mig|hwa|opn|bar|frg|lou|lob|loc|pat|lot|tnr|clp|bat|g3)$/.test(S.k)?N*.62:/^(mh|te|ig|nih|cmd|jyr|jb|oeh)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;openings('don',v);this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  stand(F){let n=23;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),white=k=>({a:[.93,.91,.85],k}),keep={a:[.92,.90,.82],k:'lkeep'},clerk={k:'oclerk'},man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},run={k:'orun'},own={k:'lown'},eo={k:'leo'},pol={k:'lpol'},kit={a:[.95,.93,.86],b:[.45,.55,.62],k:'lkit'},crt={a:[.80,.86,.62],b:[.16,.24,.42],k:'lcrt'};
    // ---- the shrine on the eve of a visit: the officer of the rites, the keepers, the square made ready for the king
    const M=by('mh')[0];g(M,'official',-2.2,8.9,PI,red('lrite'));g(M,'official',2.0,9.4,PI,blue('lrite'));c('g','servant',-9,18,.7,keep);c('g','servant',12.6,24,-1,keep);c('g','servant',-7,52,PI,keep);c('g','eunuch',7,46,-2.6,{k:'leun'});c('g','servant',-24.6,8.6,E,keep);
    c('g','warder',-3.2,73.8,0,keep);c('g','servant',6.8,78.6,-2.4,keep);c('g','official',18.6,85,PI,green('lrite'));c('g','servant',21.4,81.4,-1.3,keep);g(by('jsc')[0],'servant',-1.4,5.6,PI,kit);c('g','washer',-27,97.4,1,kit);c('g','elder',-20,80,-.6,keep);g(by('bat')[0],'servant',-1,4,PI,man);
    g(by('ajs')[0],'eunuch',-1.2,6.2,.2,{k:'leun'});c('g','servant',41,58,E,keep);g(by('clp')[0],'elder',0,3.8,PI,{k:'lclock'});g(by('agc')[0],'reader',-2,-.2,0,{k:'lmus'});c('g','merchant',-33,136,-.8,{k:'lmus'});c('g','merchant',-33.6,139.6,-1.4,{k:'lmus'});
    c('g','guard',-3.6,163,0,own);c('g','guard',3.6,163,0,own);g(by('g3')[0],'guard',1.8,3.9,.4,own);c('g','guard',-4.4,111,0,own);c('g','guard',4.4,111,0,own);
    w('g','officialw',[[.8,152],[.6,113],[6,118],[30,122],[44,132],[30,140],[8,150]],.2,blue('lrite'));w('g','runner',[[-28,102],[-10,101],[8,100],[24,99],[8,97],[-12,94]],.6,keep);w('g','porter',[[-14,152],[-20,126],[-34,125],[-50,122],[-36,127],[-16,148]],.4,man);
    // ---- the garden: a keeper and a wood gatherer who should not be there
    c('h','servant',-44.6,-60,-E,{k:'lgard'});w('h','porter',[[2,-98],[4,-60],[1,-20],[6,40],[4,90],[-2,140],[5,60],[4,0]],.3,{k:'lgard'});
    // ---- the camp: the general in the inner hall, the officers, the quarters, the stores, the ponds
    const N=by('nih')[0];g(N,'councillor',0,-2.2,0,{k:'lgen'});g(N,'official',-3.2,.2,E,blue('ladj'));g(N,'official',3.2,.2,-E,blue('ladj'));g(N,'guard',-3,9.6,0,own);g(N,'guard',3,9.6,0,own);g(N,'student',6.4,9.4,-2.4,clerk);const O=by('oeh')[0];g(O,'councillor',0,-1.2,0,{k:'ladj'});g(O,'reader',-1.6,.6,.8,clerk);
    c('y','elder',36.6,-130.2,2.6,own);c('y','merchant',44.6,-129.6,-2.4,own);const Hx=by('hxp')[0];g(Hx,'yangban',.3,.2,0,{k:'ladj'});g(by('dsc')[0],'reader',0,.2,0,clerk);g(by('smh')[0],'reader',1.4,.2,0,clerk);
    c('y','guard',W(63.3,8.4)[0],W(63.3,8.4)[1],-1.9,own);c('y','guard',W(66.6,8)[0],W(66.6,8)[1],-1.9,own);const G=by('mig');g(G[2],'porter',.6,5.2,PI,man);g(G[2],'servant',-1.4,4.4,.6,man);g(G[4],'student',1,4.6,PI+.4,clerk);g(G[6],'servant',-.8,4.4,PI,man);
    const L=by('lou');g(L[1],'servant',-1,4.6,PI,man);g(L[3],'official',1.2,5,PI,green('lstore'));const A=by('lob','y');g(A[A.length-1],'servant',.4,4.6,PI,own);g(A[A.length-3],'guard',0,4.8,.3,own);const Hw=by('hwa');g(Hw[1],'servant',-1.4,4.2,PI,own);g(Hw[1],'elder',1.6,4.6,PI-.5,{k:'lgun'});g(Hw[3],'guard',0,4.4,PI,own);
    const Ba=by('bar','y');for(const[i,k,a,b,r]of[[0,'merchant',-1.4,4.6,.4],[1,'merchant',.2,4.8,-.6],[2,'washer',1.4,5,PI],[4,'servant',-.4,4.4,PI],[5,'squatter',1.6,4.6,.8]])g(Ba[i],k,a,b,r,i===2?own:{k:'lprov'});g(by('re','y')[0],'woman',-1.2,4.4,PI,maid);g(by('jrs')[4],'woman',.6,-1.6,0,maid);c('y','watergirl',29.6,-114.6,2.4,maid);const Fy=by('frg','y');g(Fy[0],'servant',1.2,4.2,PI,{k:'lsmith'});g(Fy[3],'servant',-1,4.2,PI,{k:'lsmith'});
    c('y','guard',95.2,-77,E,own);c('y','guard',95.2,-82,E,own);for(let i=0;i<4;i++)for(let j=0;j<3;j++)c('y','guard',17+i*2.2+j*.3,-93+j*2.4,0,own);c('y','official',21.4,-83.6,PI,blue('ladj'));
    w('y','runner',[W(66,9),W(100,11),W(140,11),W(186,12),W(140,13),W(96,14)],.1,own);w('y','porter',[W(63,11),W(40,10.6),W(12,11),W(30,14),W(56,14)],.5,man);w('y','officialw',[[33,-168],[31.4,-150],[31,-128],[52,-108],[33,-107],[29.6,-126]],.3,blue('ladj'));w('y','runner',[[86,-80],[62,-80],[38,-78],[36,-48],[36,-18],[38,-46],[42,-76],[66,-82]],.7,own);w('y','runner',[[100,-205],[112,-168],[116,-140],[106,-131],[111,-150],[108,-172]],.4,{k:'lprov'});
    // ---- the Royal Guards: musketeers at the targets
    const Q=by('cmd')[0];g(Q,'councillor',0,-1.7,0,{k:'legen'});g(Q,'official',-1.8,.4,.3,blue('ldrill'));g(Q,'guard',-3.6,6.2,0,eo);g(Q,'guard',3.6,6.2,0,eo);for(let i=0;i<4;i++)for(let j=0;j<2;j++)c('e','guard',-16+j*2.4,2.6+i*2.7,E,eo);c('e','official',-10.6,6.4,E,blue('ldrill'));c('e','guard',-3.2,34.6,0,eo);c('e','guard',3.2,34.6,0,eo);
    const V=by('wep','e');g(V[0],'servant',0,3.9,PI,eo);g(V[V.length-1],'elder',.4,4,2.6,{k:'oarm'});g(by('frg','e')[0],'servant',1.2,4.2,PI,{k:'lsmith'});w('e','runner',[[-30,22],[-10,20.6],[10,19],[30,21],[12,18],[-12,18.4]],.2,eo);w('e','officialw',[[0,24],[2,14],[-3,8],[-26,-2],[-24,14]],.6,green('ldrill'));g(by('bar','e')[1],'squatter',1.4,4.6,.6,eo);
    // ---- the Left Police Bureau: a thief brought in with his loot
    const J=by('pdh')[0];g(J,'councillor',0,-1.5,0,{k:'lcap'});g(J,'reader',2.3,-.1,-.5,clerk);c('p','merchant',-.4,4.6,PI,{a:[.90,.88,.82],k:'lthief'});c('p','warder',-2,5.4,2.7,pol);c('p','warder',1.4,5.6,-2.7,pol);c('p','yangban',7.4,7.4,-2.4,{k:'lrob'});c('p','servant',8.8,7,-2.2,man);c('p','guard',-2.6,24,0,pol);c('p','guard',2.6,24,0,pol);
    g(by('pat')[0],'servant',0,3.8,PI,pol);g(by('lot')[0],'student',-.4,4,PI,clerk);g(by('cl3')[0],'warder',2.6,3.6,.4,pol);w('p','runner',[[0,16],[-9,14],[-15,3],[-14,-11],[-15,2],[-6,12]],.5,pol);
    // ---- Eouigung in the weeks before a wedding: ladies sent from the palace, the goose, the bride's chair
    const Wd=by('wed')[0];g(Wd,'courtlady',-1.6,5.4,PI+.2,crt);g(Wd,'courtlady',1.2,5.6,PI-.2,crt);g(Wd,'official',4.2,6.4,-2.4,red('lwed'));const U=by('uhg')[0];g(U,'servant',-1.6,4.2,PI,man);g(U,'eunuch',1.8,4.6,-2.6,{k:'leun'});const Jy=by('jyr')[0];g(Jy,'student',-1.4,6.4,PI+.3,clerk);
    c('u','courtlady',24.6,1.4,-1.2,crt);c('u','eunuch',10.6,10.6,.5,{k:'leun'});c('u','washer',28.4,25,1,maid);c('u','woman',-8,12.6,.8,maid);c('u','servant',-15,26.8,PI,man);c('u','warder',-1.4,46.4,0,run);c('u','warder',3.2,46.4,0,run);c('u','elder',-30,33.6,.4,{k:'lold'});c('u','servant',-26,-30,2,{k:'lgard'});
    w('u','officialw',[[.8,39],[-3.6,34],[-4,26],[-6,20],[-10.6,23],[-4.4,27],[-3,35]],.2,blue('lwed'));w('u','porter',[[1,38.4],[8,33.6],[18,33.4],[38,33.6],[16,33.2],[3,35]],.6,man);w('u','runner',[[8,12],[7,8],[6.4,-8],[10,-12],[20,-14],[8,-10],[7.4,4]],.4,run)}
}
const W=(t,o)=>[.1267*t+.9919*o,-.9919*t+.1267*o];
