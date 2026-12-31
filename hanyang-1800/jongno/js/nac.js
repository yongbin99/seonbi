// Namchon about 1800: Yeonghuijeon, Jeogyeonggung, the Royal Guards' South Branch with Cheonugak, the South School, Jeong Yak-yong's garden, Heosaeng's cottage, the mountain shrine and the wrestling ground, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,at,plan,onLane,inPlot,oldNn,box,full,brook} from './namchon.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV_=[3.9,3.3];
const EXT={yhj:[13.6,9],hsg:[3.3,.4],jgh:[6.5,6.4],chg:[7.4,4.9],wtg:[3,.4],jkr:[5,3.2],heo:[4.6,2.4],smn:[1.1,.4],gsd:[5.2,3.8],stb:[2.2,1.4],srg:[8,8],eg:[6.6,4.6],ig:[5.9,6.6],ia:[5.2,4],jsc:[9.5,4.7],hdc:[12.2,3.7],ajs:[8.3,5.5],og:[2.1,1.7],hma:[.7,.3],v10:[5.2,.8],v5:[2.7,.8],v2:[1.4,.8],lou:LV_,lob:LV_,lof:[.8,3.3],anl:[8,11.5],srs:[7.4,4],fnc:[2.5,.2],
  mrh:[8.2,4.8],slp:R2,cmd:[10.5,8.2],gto:[2.6,3.3],ogg:[2,1.7],sta:R1,bar:R2,smh:[5,4.1],nca:[7.8,4.1],awn:[3.9,2.9],flg:[3.7,.3],arm:[4.9,.5],tgt:[5.8,1],mag:R2,wel:[2.5,2.5],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],gw:[.2,2.3],prv:[1.9,1.6],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7]};
export class Nac extends Palace{
  constructor(...a){super(...a);this.file='nac';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,full);
    this.pv=[];const pv=(k,f,R)=>{const[u,v]=at(f,0,0),S=this.site(u,terrainH(u,v),v,FR[f].r,['Na_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    for(const[k,f,R]of[['yy','y',58],['yj','j',38],['yc','c',70],['yn','n',36],['ym','s',39],['yw','w',20],['ya','a',32],['yd','d',29],['yo','o',16],['yg','g',18],['yr','k',22]])pv(k,f,R);
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 4 willow, 5 ginkgo, 6 fruit trees
    t('y',[[-37,37,0,1.1],[-24,36.6,1,1.0],[-14,37.6,0,.95],[14,37.4,1,1.05],[25,36.4,0,1.0],[37,37,0,1.1],[-38,6,0,.95],[38,2,1,1.0],[38.6,-35,0,1.05],[19,-36.6,0,.9],[-17,-37.4,1,1.0],[-38.4,-35,0,1.05],[12,18,2,1.0]]);
    t('j',[[-22,-26,0,1.0],[20,-27,1,.95],[-7.6,-23.6,0,.8],[8,-24,1,.8],[-9,17,2,1.0],[10,18,6,.8]]);t('c',[[-26.6,8,4,1.1],[-46,4,4,1.0],[-26,-24,2,1.15],[-48,-28,2,1.1],[-50,12,0,1.0],[-51,31,0,1.05],[-40.5,24,2,.95],[-5,8,2,1.0],[48,-27,2,.95],[24,-27,0,.9]]);
    t('n',[[3,-6,2,1.0],[-14,7,6,.8]]);t('s',[[-3,-6,2,.95],[18,2,6,.8]]);t('w',[[9.6,9.4,0,.9],[9.6,-9.6,1,.9]]);t('a',[[-8,5.6,5,1.0],[8.4,6,5,1.0],[21,-15,0,.85]]);t('d',[[-19,-14.6,0,.85],[-4,-14,6,.8],[18.6,-2,6,.7],[17,13,7,.9]]);
    t('o',[[4,17.4,5,1.35],[7,-6,6,.7],[-9,3.4,7,.8]]);t('g',[[-10,8,0,.85],[11,-7,1,.85],[-11,-7,0,.8],[10.6,10,0,.75]]);t('k',[[-17,-12.6,0,1.0],[17,-13,1,1.05],[18,10,0,.95],[-18,11.4,0,.9],[6,-14.6,0,1.0]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(남학|국사당)/,[700,1300],50)}
  gone(o){if(o.lq===14||!o.dam&&!o.wall&&!o.br&&oldNn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,1.6)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return box(x,z)&&!!inPlot(x,z,.4)}
  garden(x,z){return box(x,z)&&inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,R]of[['y',59],['j',40],['c',70],['n',36],['s',39],['w',20],['a',32],['d',29],['o',16],['g',18],['k',24]]){const[x,z]=at(f,0,0);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^([wv]\d+|r\w|og|ogg|wel|gto|arm|flg|prv|lof|gw|hma|awn|wtg|fnc|smn|hsg|stb)$/.test(S.k)?N*(/^(r\w|gto|awn|hsg)$/.test(S.k)?.7:.55):/^(sta|bar|lou|lob|mag|slp|jkr|srg)$/.test(S.k)?N*.62:/^(cmd|yhj|jgh)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=57;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},clerk={k:'oclerk'},sol={k:'nsol'},keep={k:'nkeep'},cam={k:'ncam'};
    // ---- Yeonghuijeon: the day before a rite. Two keepers look after the hall, the utensils are counted
    c('y','warder',-3.6,33.4,0,keep);c('y','warder',3.6,33.4,0,keep);const Y=by('yhj')[0];g(Y,'official',-3.4,10.6,.2,red('ncham'));g(Y,'official',-2,11,-1.2,green('ncham2'));g(Y,'servant',7.6,10.8,PI,man);g(by('ia','y')[0],'reader',0,.2,0,green('ncham2'));g(by('ajs')[0],'reader',1.4,.4,0,clerk);const J=by('jsc','y')[0];g(J,'servant',-2,5.8,PI,man);g(J,'woman',2.6,5.9,PI-.4,maid);g(by('hdc','y')[0],'student',2,5,PI,clerk);c('y','watergirl',-30.4,-1.2,-1.8,maid);
    w('y','officialw',[[.6,24],[-1,17],[-14,12],[-28,10.6],[-13,11.4],[0,14.6],[3,20]],.2,green('ncham2'));w('y','porter',[[-26,4],[-26,-10],[-26,-26],[-26,-12],[-25.4,2]],.5,man);w('y','officialw',[[-6,-2],[0,.6],[6,-2],[12,-4],[5,-.6],[-5,-.4]],.7,blue('nheon'));
    // ---- Jeogyeonggung
    c('j','warder',-3.4,31.6,0,keep);const K=by('jgh')[0];g(K,'official',-2.6,8,.4,green('njeo'));g(K,'elder',-1.2,8.4,-1.6,{k:'nold'});g(by('jsc','j')[0],'woman',1.4,5.8,PI,maid);g(by('smh','j')[0],'reader',1.4,.2,0,clerk);w('j','lady',[[.4,20],[-1,13],[1.6,12.6],[3,18]],.3,{a:[.55,.72,.60],b:[.14,.20,.42],k:'nnain'});
    // ---- Nambyeolyeong: drill with muskets in the cool of the morning, guests in the pavilion
    c('c','guard',8.2,37.4,0,cam);c('c','guard',15.8,37.4,0,cam);const M=by('cmd','c')[0];g(M,'councillor',0,-1.7,0,blue('nchogwan'));g(M,'guard',-3.6,6.2,0,cam);g(M,'guard',3.6,6.2,0,cam);g(by('awn','c')[0],'student',-.95,-.65,0,clerk);for(let i=0;i<5;i++)for(let j=0;j<3;j++)c('c','guard',22+j*2.4,9.5+i*2.6,E,{k:'ngun'});c('c','official',31,11,E,blue('ndrill'));
    const Ba=by('bar','c');g(Ba[0],'merchant',-.6,4.6,.4,cam);g(Ba[1],'merchant',.4,4.8,-.6,cam);g(Ba[2],'squatter',1.4,4.6,.8,cam);g(Ba[4],'washer',.6,4.8,PI,cam);g(by('smh','c')[0],'reader',1.4,.2,0,clerk);const Lo=by('lou','c');g(Lo[1],'servant',-.8,4.6,PI,man);g(Lo[2],'student',1.2,4.8,PI,clerk);
    const V=by('chg')[0];g(V,'reader',-2.9,.7,E,{k:'npoet'});g(V,'merchant',-1.9,-2.0,.5,{k:'npoet2'});g(V,'elder',2.4,1.4,-1.8,{k:'nangler'});g(V,'boy',3.4,-1.4,-1.2,{k:'npage'});g(V,'merchant',-.7,2.2,2.7,{k:'npoet2'});c('c','washer',brook(4)+3.4,4,-E,maid);c('c','squatwife',brook(6.4)+3.5,6.4,-E+.3,{...maid,k:'nwash'});
    w('c','runner',[[12,26],[4,12],[0,0],[-6,-6],[-20,-4],[-26,-10],[-19,-2],[-2,4],[8,18]],.2,cam);w('c','porter',[[13,27],[36,26],[46,8],[48,-14],[46,10],[34,28]],.5,man);w('c','officialw',[[6,-3],[13,-2],[22,-3],[14,-1],[7,-1.6]],.7,blue('nbyeol'));w('c','yangban',[[-24,4],[brook(11)+5,11],[brook(11),11.2],[brook(11)-5,11],[-49,6],[-48,-2],[-49,7.6],[brook(11)-5,11.6],[brook(11),11.6],[brook(11)+5,11.6]],.4,{k:'nguest'});
    // ---- the stores and the magazine
    for(const f of['n','s']){const s=f==='n'?1:-1;c(f,'guard',-3.4,s*20.4,f==='n'?0:PI,cam);const L=by('lou',f);g(L[2],'servant',-.8,4.6,PI,man);g(by('smh',f)[0],'reader',1.4,.2,0,clerk);g(L[3],'student',1.2,4.8,PI-.3,{k:'nstore'});w(f,'porter',f==='n'?[[0,11],[5,7],[16,2],[18,-6],[8,-10],[3,-1],[-1,8]]:[[0,-11],[-5,-7],[-18,-2],[-18,8],[-4,9.6],[2,8.6],[-1,-8]],.3,man)}
    c('w','guard',17,1.6,E,{k:'nmag'});c('w','guard',17,6.4,E,{k:'nmag'});w('w','runner',[[9,3],[4,1],[-10,1],[-11,-1],[4,-.6],[9.6,0]],.4,{k:'nmag'});
    // ---- the South School
    const H=by('mrh','a')[0];g(H,'reader',0,-1.2,0,{k:'nhun'});g(H,'student',-2.2,.8,2.6,{k:'npup'});g(H,'student',2.0,.9,-2.6,{k:'npup'});c('a','boy',3.6,8.4,-1.2,{k:'npup'});w('a','studentw',[[.6,11.6],[-5,8.6],[-12,2],[-5,6],[4,4],[11,1],[5,8]],.3,{k:'npup'});
    // ---- Jeong Yak-yong among his flowers. In the summer of 1800 he had given up his office
    c('d','yangban',-9.6,9.6,-2.2,{k:'ndasan'});g(by('srs')[0],'merchant',-1.2,.4,.3,{k:'nclub'});g(by('srs')[0],'reader',1.6,.2,0,{k:'nclub'});c('d','boy',-8.6,5.4,-E,{k:'nboy'});g(by('sta','d')[0],'servant',0,4,PI,man);c('d','watergirl',14.6,8.2,1.6,maid);w('d','woman',[[5.8,6],[4,9],[9,10.6],[13,6],[8,6.4]],.4,maid);g(by('anl')[0],'lady',.6,6.6,.3,{k:'nlady'});
    // ---- the tale of the scholar Heo
    const O=by('heo')[0];g(O,'reader',2.0,-.6,0,{k:'nheo'});c('o','woman',-1.2,1.6,2.6,{a:[.80,.78,.70],b:[.50,.52,.50],k:'nheow'});c('o','granny',7.6,14.4,.8,{k:'ngran'});c('o','watergirl',11.8,17.4,-E,maid);
    // ---- the mountain shrine: a shaman's offering, a man of the beacon watch
    const G=by('gsd')[0];g(G,'lady',.2,.6,PI,{a:[.66,.10,.12],b:[.12,.22,.52],k:'nmudang'});g(G,'merchant',-2.0,1.5,2.6,{k:'njaebi'});c('g','woman',-3.4,4.4,PI,{k:'npray'});c('g','elder',-.8,4.8,PI,{k:'npray'});c('g','porter',5.4,8.6,-.6,{k:'nbeacon'});
    // ---- the ring: between two bouts
    const Z=[['merchant',.75],['merchant',1.05],['boy',1.32],['merchant',1.6],['elder',1.9],['merchant',2.2],['squatter',2.5],['merchant',2.8],['yangban',3.1],['merchant',3.5],['boy',3.75],['merchant',4.0],['farmer',4.3],['merchant',4.6],['squatter',4.9],['merchant',5.2],['porter',5.5]];Z.forEach(([k,q],i)=>{const r=(i%2?7.5:6.1)+(/merchant|squatter/.test(k)?0:.9);c('k',k,r*Math.sin(q),r*Math.cos(q),q+PI,{k:k==='yangban'?'nbet':k==='boy'?'nkid':'nfan'})});
    c('k','hand',-1.5,.3,E,{k:'nssi'});c('k','servant',1.4,-.2,-E,{k:'nssi2'});c('k','elder',.2,-3.1,0,{k:'njudge'});c('k','boy',-7.9,5.4,2.4,{k:'nyeot'});c('k','woman',7.6,5.6,-2.2,{k:'nsul'})}
}
