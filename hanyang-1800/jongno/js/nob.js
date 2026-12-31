// The northern sites about 1800: Daebodan, the shrines Yuksanggung and Seonhuigung, the offices Naejasi and Naesusa, Sujingung, the academy village Banchon, the valley Samcheong-dong, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,LV,at,plan,onLane,inPlot,oldBn,box,full,water} from './bukbu.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV_=[3.9,3.3];
const EXT={dbt:[16.7,15.3,2.5],dbw:[16.4,15,2.5],dtf:[29.4,31,17.4],dbo:[4.4,2.9],dkg:[5.6,4.3],djj:[5.1,3.5],dhr:[4.8,3.4],dwl:[3,3],dbr:[4.8,3.1,1.4],pln:[2.1,2.1],ync:[6,4.1],yss:[4.1,3.1],shs:[6.5,5.4],sjm:[8.1,4.5],njg:[5.1,3.3],njj:R1,bch:[5,3.1],bcl:[5.9,2.6],bcs:[4.7,2.7],ahd:[1.7,2.1],scr:[8.3,5.3],scb:[4.6,3.1],sct:[2.9,2.9],dgt:[5.9,6.8],dcj:[5.1,3.5],dgb:[5.9,4.2],dak:[5,3],jrs:[3.3,.8],oxt:[.4,1.5],t10:[5,3],t5:[2.5,3],t2:[1.3,3],tst:[1.9,2.6,2.4],
  jgh:[6.6,6.5],ig:[5.9,6.6],og:[2.1,1.7],ia:[5.1,4],dsc:[7.5,4.1],smh:[5,4.1],lou:LV_,lob:LV_,loc:LV_,lof:[.8,3.3],gw:[.2,2.3],hma:[.7,.3],pn3:[4,3],heo:[4.7,2.5],fnc:[2.5,.25],wtg:[3,.4],hsa:[1.6,.3],pwi:[1.3,1.3],v10:[5.2,.8],v5:[2.7,.8],v2:[1.4,.8],sta:R1,gto:[2.6,3.3],ogg:[2,1.7],wel:[2.5,2.5],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],prv:[1.9,1.6],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7]};
const RAD=[['d',96],['e',19],['q',29],['y',62],['s',40],['j',42],['n',37],['g',42],['b',50],['v',34]]; // rough radius of each plot
export class Nob extends Palace{
  constructor(...a){super(...a);this.file='nob';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,full);
    this.pv=[];const pv=(k,f,b,R,Y)=>{const[u,v]=at(f,0,b),S=this.site(u,Y??terrainH(u,v),v,FR[f].r,['Nb_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('yyo','y',36,36,LV.y);pv('yyo','y',2.4,36,LV.y+2.4);pv('yyi','y',-35.6,36,LV.y+4.8);pv('ysh','s',0,40);pv('yjn','j',0,42);pv('yns','n',0,37);pv('ysj','g',0,42);
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    t('d',[[-25,-20,0,1.1],[-17,-22,1,1.0],[-9,-19.6,0,1.05],[1,-22.4,1,1.15],[10,-20,0,1.0],[19,-22,0,1.1],[26,-18,1,.95],[-27,14,8,.9],[41,-14,3,1.0],[44.6,-4,0,1.0],[33,8,0,.95],[31.4,16,8,.85],[-25,33,0,1.05],[-20,43,1,.95],[-26,45,0,.9],[23.4,32,0,1.0],[22.6,43,1,1.05],[-25,80.6,1,.95],[-12,57,0,1.05],[12,56,0,1.0],[-10,71,1,1.0],[4,62,1,.9],[23.8,62,3,.95],[-33,70.4,0,.9],[23.6,82,2,.9],[-41,-20,0,1.1],[-38,-8,1,1.05],[-37,20,0,1.0],[-38,33,3,1.1],[-42,56,0,1.1],[-41,70,1,1.05],[38,40,0,1.1],[40,52,3,1.05],[46,12,1,1.1],[52,18,0,1.1],[32,64,0,1.0],[-24,92,0,1.05],[20,93,4,.95],[-14,95,1,1.0]]);
    t('e',[[-9.6,-9,0,1.0],[-3,-10.4,1,1.05],[8.6,-9.4,3,.9],[-9,8,3,.85],[17,-13,0,1.1],[-17,-8,1,1.0],[18,12,3,1.0],[24,1,2,1.0],[-16,16,0,1.0],[39,16,4,1.0]]);
    t('q',[[-10,-24,0,1.1],[9,-8,2,1.0],[-10.6,3,0,1.05],[9.6,20,3,1.0],[-9.6,24.6,1,1.0]]);
    t('y',[[-28,-46,0,1.1],[-12,-48.6,1,1.05],[0,-49,0,1.1],[12,-48.8,0,1.0],[28,-45,1,1.1],[-27.6,-30,0,1.0],[28,-31,3,.95],[-29,-13.6,0,1.1],[-12,-14,6,.85],[-29.4,6,1,.95],[8,-14.4,8,.9],[29.4,5,0,1.0],[10,2,6,.8],[-27,41,2,1.1],[9,28,5,1.0],[-8,40,0,.95]]);
    t('s',[[-19,-25,0,1.05],[-8,-26.4,1,1.0],[8,-26,0,1.1],[20,-24.6,1,1.0],[-10,1,8,.85],[10,1.4,8,.85],[10,20,2,1.0],[-22,24,6,.8]]);t('j',[[-12,20,2,1.05],[9,17,5,1.0],[25,-24,0,1.0],[6,-24,6,.85],[25,-14.4,6,.8],[-8,-7,2,.95]]);
    t('n',[[-6,8,2,1.0],[21,-15,6,.85],[-27,-15,0,.9],[10,-15.6,0,.95]]);t('g',[[-6,19,2,1.0],[18,18,6,.8],[0,-24,0,1.0],[25.6,-24,1,1.05],[-1,-8,8,.8],[26,-6,0,.95],[-8,-11,7,.9]]);
    t('b',[[-3.6,-20,2,1.25],[17,16.4,7,.9],[-13.4,-13.6,6,.85],[1,7,6,.8],[-26.6,3.6,2,1.05],[14.4,-17.8,7,.85],[-14.4,21.4,6,.85],[28,33,2,1.0],[-29,33,7,.9],[1,21.6,7,.8]]);t('v',[[-9,8,0,1.2],[-10,20,1,1.1],[-8,-14,0,1.15],[-10,-24,3,1.1],[-1,-13,1,1.0],[-4,26,0,1.05],[-9,-4,1,1.1],[1,-26,3,.95],[-2,10,0,1.0]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);{const y=(f,a,b,h)=>{const[x,z]=at(f,a,b),q=this.trees.find(q=>Math.hypot(q[0]-x,q[2]-z)<.1);if(q)q[1]+=h};y('d',-25,80.6,.34)}
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(대보단|육상궁|선희궁|내자시|내수사|수진궁|협문)/,[-300,-1000],50)}
  gone(o){if(o.lq===16||!o.dam&&!o.wall&&!o.br&&oldBn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,1.6)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return!!inPlot(x,z,.4)&&inPlot(x,z,.4)!=='v'||water(x,z,.6)}
  garden(x,z){const f=inPlot(x,z,.4);return f==='v'||f==='q'?0:f||water(x,z,.6)?2:0}
  near(p){let d=1e9;for(const[f,R]of RAD){const[x,z]=at(f,0,f==='d'?28:0);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^([wvt]\d+|r\w|og|ogg|wel|gto|prv|lof|gw|hma|fnc|wtg|hsa|pwi|pln|oxt|jrs|ahd|tst|dbr|dwl|scb|sct)$/.test(S.k)?N*(/^(r\w|gto)$/.test(S.k)?.7:.55):/^(sta|lou|lob|loc|njj|dak|heo|bcl|bcs)$/.test(S.k)?N*.62:/^(dbt|dbw|dtf|jgh)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=131;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},clerk={k:'oclerk'};
    // ---- Daebodan on an ordinary day: the keepers sweep, an officer looks at the walls, a guard of the Ming descendants stands watch
    c('d','servant',-7,24,-.7,{k:'zsweep'});c('d','servant',4.4,32,2.4,{k:'zsweep'});c('d','official',6.6,40.4,PI-.3,green('zjo'));c('d','student',8,41,-2.6,{k:'zjo2'});g(by('dhr')[0],'guard',-1.6,4.4,0,{k:'zhan'});g(by('dhr')[0],'guard',1.9,4.6,-.4,{k:'zhan2'});g(by('dkg')[0],'eunuch',1.6,5.2,PI,{k:'zgyeong'});g(by('dbo')[0],'servant',-1.4,3.9,PI,{k:'zbong'});c('d','guard',-3.6,89.6,0,{k:'zhan2'});g(by('dwl')[0],'watergirl',.9,-1.9,.6,{k:'zwell'});g(by('djj','d')[0],'eunuch',1.6,4.6,.2,{k:'zhyang'});c('d','elder',-20.6,79,-1.2,{k:'zkeep'});
    g(by('dak')[0],'reader',-1.6,-.1,0,{a:[.62,.10,.09],k:'zak'});g(by('dak')[0],'reader',.9,.2,-.2,{a:[.62,.10,.09],k:'zak'});c('q','servant',2.6,5.6,2.5,{k:'zox'});c('q','woman',2.4,-14,-E,maid);g(by('djj','e')[0],'courtlady',2,4.8,.2,{k:'znain'});c('e','servant',-6,6,2,{k:'zsweep'});
    w('d','officialw',[[0,82],[0,66],[1.4,57],[0,49],[0,40],[0,31],[0,23],[7,20],[0,24],[0,48],[0,60]],.2,blue('zjo'));w('d','servant',[[10,66],[14,76],[22,77],[14,77],[-6,76],[-14,66],[2,67]],.6,{k:'zkeep'});
    // ---- Yuksanggung and Seonhuigung
    c('y','warder',-3.4,54,0,{k:'zmyo'});const J=by('jgh')[0];g(J,'eunuch',-2.6,8.2,.3,{k:'zchim'});g(by('smh','y')[0],'reader',1.4,.2,0,{k:'zcham'});const N=by('ync')[0];g(N,'reader',3.4,.2,-.2,{k:'zdok'});g(N,'servant',-3.2,5.0,PI,{k:'zsweep2'});g(by('yss')[0],'watergirl',1.4,3.7,PI,{k:'zspring'});c('y','servant',12,30,-1,{k:'zsweep2'});c('y','servant',10,-6,.6,{k:'zsweep2'});
    w('y','officialw',[[0,44],[0,27],[0,21.6],[0,15],[0,6],[-10,8],[0,4],[0,18],[0,30]],.3,green('zcham'));
    c('s','warder',-3.4,32,0,{k:'zmyo'});g(by('shs')[0],'eunuch',-3,7.6,.3,{k:'zseon'});g(by('smh','s')[0],'elder',1.4,.2,0,{k:'zseon2'});c('s','servant',15,-6,.9,{k:'zsweep2'});w('s','woman',[[16,20],[4,14],[-6,20],[-15,22],[-6,18],[8,13]],.4,maid);
    // ---- Naejasi: mash, jars, oil
    const D=by('njj');g(D[0],'woman',-.8,4.4,PI,{k:'zsul'});g(D[0],'servant',1.4,4.5,PI-.3,{k:'zsul2'});g(D[1],'woman',.4,4.4,PI,{k:'zsul3'});c('j','woman',-15.4,1.4,-E,{k:'zjang'});c('j','woman',-15.4,-5,-E,{k:'zjang'});g(by('dsc','j')[0],'official',-2.6,5.6,.2,blue('znaeja'));g(by('smh','j')[0],'reader',1.4,.2,0,{k:'znaejac'});g(by('njg')[0],'courtlady',1.2,4.6,.1,{k:'zgwon'});const Lj=by('lob','j');g(Lj[0],'porter',0,4.7,PI,man);c('j','warder',-3.4,30.6,0,{k:'zmyo2'});
    w('j','porter',[[0,20],[6,8],[20,4],[21,-6],[20,6],[2,12]],.2,man);w('j','watergirl',[[-14,16],[-20,13],[-21.6,1],[-21.4,12],[-13,9]],.5,maid);
    // ---- Naesusa
    g(by('dsc','n')[0],'eunuch',0,-1.0,0,{k:'znaesu'});g(by('dsc','n')[0],'eunuch',-3,5.6,.4,{k:'znaesu2'});g(by('smh','n')[0],'reader',1.4,.2,0,{k:'zseoje'});c('n','servant',6.4,6.6,-2.2,{k:'znobi'});c('n','servant',7.8,7.4,-2.5,{k:'znobi2'});c('n','student',4.6,5,1.0,{k:'zseoje2'});g(by('lou','n')[0],'porter',0,4.8,PI,man);w('n','porter',[[0,13],[-5,4],[-20,6],[-21,-6],[-8,-9.6],[-20,-8],[-19,5]],.3,man);
    // ---- Sujingung
    c('g','warder',-3.4,30.6,0,{k:'zmyo2'});g(by('sjm')[0],'eunuch',-2.6,6.4,.3,{k:'zsujin'});g(by('dsc','g')[0],'eunuch',-2.4,5.6,.3,{k:'zsujin2'});g(by('smh','g')[0],'reader',1.4,.2,0,{k:'zchaek'});w('g','courtlady',[[14,2],[8,3.4],[0,4.6],[-2,10],[2,18],[-1,9],[6,3.6]],.3,{k:'zsnain'});c('g','porter',-18,-16,.8,man);
    // ---- Banchon
    const B=by('bch')[0];g(B,'merchant',-1.6,1.6,.1,{k:'zban'});g(B,'servant',2.8,-.4,-.4,{k:'zban2'});g(B,'commoner',-1.2,4.8,PI,{k:'zcust'});g(B,'servant',.6,4.9,PI+.2,{k:'zcust2'});const L=by('bcl')[0];g(L,'student',-2.2,3.6,.2,{k:'zyu'});g(L,'student',-3.6,3.9,1.0,{k:'zyu2'});g(L,'woman',3.4,3.8,PI,{k:'zjuin'});const Sc=by('bcs')[0];g(Sc,'reader',2.6,.3,-.6,{k:'zan'});g(Sc,'boy',-1.6,.8,.5,{k:'zboy'});g(Sc,'boy',-.4,1.0,.3,{k:'zboy'});g(Sc,'boy',-2.4,-.2,.8,{k:'zboy'});c('b','elder',1.4,-15.4,PI-.4,{k:'zold'});c('b','woman',-12,8,PI,maid);c('b','woman',-13.6,29.4,.5,{k:'zbanw'});c('b','woman',-12.4,30.2,-2.4,maid);c('b','boy',2,31,1.2,{k:'zkid'});c('b','boy',3.2,31.6,-1.6,{k:'zkid'});c('b','merchant',14,30.4,PI,{k:'zban3'});c('b','elder',-20.6,30,.3,{k:'zold'});c('b','boy',-24,6,.4,{k:'zkid'});c('b','boy',-22.8,6.6,-1.4,{k:'zkid'});c('b','merchant',30.6,2.6,-1.2,{k:'zban3'});c('b','woman',8,7.4,.4,{k:'zbanw'});
    w('b','studentw',[[27,2.2],[10,1.4],[-6,1.6],[-12,-3],[-6,1],[12,2]],.2,{k:'zyu2'});w('b','porter',[[29,1],[14,2.6],[-10,2],[-25,1.6],[-9,2.4],[16,1.6]],.6,{k:'zban3'});w('b','watergirl',[[-24,2],[-12,2],[4,1.4],[20,2.4],[3,2]],.4,maid);
    // ---- Samcheong-dong: a party of poets
    const T=by('sct')[0];g(T,'reader',-.8,-.6,.4,{k:'zpoet'});g(T,'yangban',.9,.9,PI+.9,{k:'zpoet2'});g(T,'boy',2.6,2.6,-2.3,{k:'zbeg'});c('v','yangban',9.0,-7,-E,{k:'zpoet3'});c('v','student',9.4,-5.2,-1.9,{k:'zpoet4'});c('v','woman',10,22,E,{k:'zwash'});w('v','elder',[[9,14],[9,6],[9.6,-1],[8.6,9],[7,22],[8.6,24]],.4,{k:'zpoet3'})}
}
