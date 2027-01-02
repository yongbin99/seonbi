// The shrines and altars outside the walls about 1800: Dongmyo, Nammyo, Seonnongdan with the royal field, Seonjamdan, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,LV,at,plan,onLane,inPlot,oldBn,box,full} from './oegwak.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={dgh:[8.9,9.5],dwt:[9.7,6.7,1],hdg:[2.3,3],dsh:[7.9,4.2],dog:[6,4],nig:[5.7,4.2],sid:[2.4,2.6],eom:[6.4,6.7,1.6],stl:[.8,.5],nhl:[6.8,8.2],npa:[7.8,3.2],npb:[7.8,3.2],nst:[3.4,3.4],nbp:[3,3],fla:[1.6,.4],flb:[1.6,.4],lan:[.4,.4],snd:[4.8,4.8,1],snt:[3.7,3.7],snj:[3.7,3.7],y10:[5.1,.7],y5:[2.6,.7],y2:[1.4,.7],cgd:[4.7,5.3,1.3],fua:[6,4.5,.2],fub:[6,4.5,.5],plw:[1,2.7],sbx:[.9,.5],sil:[3.3,2.3],
  og:[2.1,1.7],hma:[.7,.3],v10:[5.2,.8],v5:[2.7,.8],v2:[1.4,.8],stp:[1.4,1.8,1],smh:[5,4.1],wel:[2.5,2.5],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],prv:[1.9,1.6],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],heo:[4.7,2.5],t10:[5,3],t5:[2.5,3],t2:[1.3,3],hsa:[1.6,.3],pwi:[1.3,1.3],yeg:[1.4,1.4],fnc:[2.5,.25]};
const RAD=[['m',0,22,70],['s',0,6,60],['n',36,26,92],['j',0,6,28]]; // middle and rough radius of each site
export class Oeg extends Palace{
  constructor(...a){super(...a);this.file='oes';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,full);
    this.pv=[];const pv=(k,f,a,b,R,Y)=>{const[u,v]=at(f,a,b),S=this.site(u,Y,v,FR[f].r,['Oe_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('ymh','m',0,-6,42,LV.m);pv('ymo','m',0,44,36,LV.m);pv('ysh','s',-13,0,34,LV.s);pv('ysg','s',30,4,32,LV.s);pv('yna','n',0,0,33,LV.n);pv('yja','j',0,0,20,LV.j);pv('yjt','j',0,20.4,17,LV.t);
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees (here mulberries), 7 jujube, 8 juniper
    t('m',[[7.8,-6.4,8,.62],[-8,-6.6,8,.6],[-23,-30,0,1.0],[24,-31,1,1.05],[-24,-14,8,.9],[24.6,-12,0,.95],[14,-33.6,1,.9],[-14,-33.4,0,.95],[-24.6,21,2,.95],[25,21.4,0,.9],[13,54,2,1.15],[24.6,56,5,1.0],[-13.6,58.6,2,1.0],[-26,37.4,6,.8],[26,30,8,.85],[-34.6,10,0,1.0],[35.6,30,3,1.0],[-24,69,2,1.15],[24,70,2,1.05],[-34,-30,1,1.0],[36,-8,0,1.0]]);
    t('s',[[-34,-18,0,1.0],[-34.6,17.4,1,1.0],[-22,-18.6,0,.95],[-21.6,18.4,8,.85],[3.6,-19.4,8,.8],[6.6,18.8,0,.9],[45.4,-19,0,1.0],[28,-19,8,.8],[15.6,18.8,6,.8],[31,8.6,2,1.05],[44,26.4,5,.95],[-46.6,-20,3,1.0],[-46.4,3,2,.95],[-20,-27,1,1.1],[8,-28,0,1.05],[32,-28,1,1.1],[53,-10,0,1.1],[54,10,1,1.0],[-10,28.4,3,1.0],[12,30,0,1.0],[20,36,2,1.05]]);
    t('n',[[-17,-28,0,1.1],[-9,-30,1,1.15],[0,-28.6,0,1.1],[8,-30.4,1,1.0],[16,-28,0,1.15],[24,-31,1,1.1],[-25,-31.6,1,1.05],[-4,-36,0,1.1],[12,-37,1,1.05],[28,-22,0,1.0],[29,-10,1,1.05],[-29,-14,0,1.0],[-29,-4,1,1.0],[17,17,8,1.15],[-17.4,18,8,.85],[-26,22.6,2,1.1],[-44,6,7,.9],[-37,28,2,1.0],[31,46,4,1.0],[31,72,4,1.05],[115,40,4,.95],[24,37,2,1.1]]);
    t('j',[...[-13.4,-10.2,-7,-3.8,3.8,7,10.2,13.4].map((x,i)=>[x,25.4-(i%2)*.5,6,.62+.05*(i%3)]),[13.2,20.6,6,.7],[4.6,21.2,6,.64],[-13,-11.6,0,.85],[13,-11.4,1,.85],[-20,-10,0,1.05],[-20,4,1,1.1],[-19.6,20,3,1.0],[26.6,-6,0,1.1],[27,14,1,1.0],[4,-19,0,1.1],[-8,-20,1,1.05]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);{const y=(f,a,b,h)=>{const[x,z]=at(f,a,b),q=this.trees.find(q=>Math.hypot(q[0]-x,q[2]-z)<.1);if(q)q[1]+=h};y('m',7.8,-6.4,.96);y('m',-8,-6.6,.96)}
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(동묘|남묘|삼문|협문|선농단|선잠단)/,[1700,-600],50)}
  gone(o){if(o.lq===17||!o.dam&&!o.wall&&!o.br&&oldBn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,1.6)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return!!inPlot(x,z,.4)}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return S.k==='hdg'?N*1.5:/^([wvty]\d+|r\w|og|wel|prv|hma|fnc|hsa|pwi|yeg|stp|lan|stl|sbx|fu.|sid)$/.test(S.k)?N*(/^r\w$/.test(S.k)?.7:.5):/^(heo|cgd|plw|nbp|sil)$/.test(S.k)?N*.62:/^(dgh|nhl)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=173;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'};
    // ---- Dongmyo: keepers, an officer who shows the hall to guests, a soldier who prays, travellers at the gate
    c('m','warder',-3.6,67,0,{k:'vgmun'});c('m','warder',3.6,67,-.1,{k:'vgmun'});c('m','merchant',7,72.4,-2.7,{k:'vgson'});c('m','porter',9,73.6,-2.2,{k:'vgson'});c('m','servant',-12,20,1,{k:'vgkeep'});c('m','servant',12.6,-1,-2.2,{k:'vgkeep'});const H=by('dgh')[0];g(H,'guard',.9,5.6,PI,{k:'vggun'});g(H,'official',-1.4,4.6,PI-.5,green('vggwan'));g(H,'student',-3.2,1.2,PI-.6,{k:'vgdok'});g(H,'elder',2.5,.3,PI+.5,{k:'vgbil'});
    const D=by('dsh');g(D[0],'student',-1.4,.6,PI+.2,{k:'vgdok'});g(D[0],'boy',0,.9,PI-.2,{k:'vgai'});g(D[1],'servant',1.6,.8,PI,{k:'vgkeep'});g(by('smh','m')[0],'reader',1.4,.2,0,{k:'vgcham'});g(by('eom','m')[0],'servant',3.4,1.6,-2.4,{k:'vgdae'});c('m','woman',-22,55.4,.4,maid);c('m','watergirl',-22.4,58.8,-1.6,maid);
    w('m','officialw',[[0,58],[0,46],[2,30],[0,25],[0,20],[0,12],[9,10],[14,8.6],[9,11],[0,14],[0,30]],.2,blue('vggwan'));w('m','yangban',[[0,72],[0,66],[0,57],[0,34],[-1,22],[-6,13],[-13,9],[-6,14],[-1,30],[0,54]],.6,{k:'vgyang'});w('m','commoner',[[0,86],[-20,89.4],[-39,80],[-40.6,40],[-39,78],[-21,89]],.4,man);
    // ---- Nammyo: officers of the Training Command keep it, soldiers come to pray
    c('s','guard',31.6,36.6,.1,{k:'vghun'});c('s','guard',38.4,36.6,-.1,{k:'vghun'});const N=by('nhl')[0];g(N,'guard',1.0,4.9,PI,{k:'vggun'});g(N,'official',-1.9,4.7,PI-.5,blue('vghun2'));g(N,'elder',1.9,.2,PI+.5,{k:'vgbil'});g(by('npa')[0],'student',1.2,.5,PI,{k:'vgdok2'});g(by('npb')[0],'servant',-1,.6,PI,{k:'vgkeep2'});g(by('smh','s')[0],'reader',1.4,.2,0,{k:'vgcham2'});c('s','servant',-8,8,.8,{k:'vgkeep2'});c('s','servant',24,-7,-.8,{k:'vgkeep2'});c('s','commoner',23.4,3.4,-E,{k:'vgson'});c('s','woman',44,15.8,.3,maid);c('s','woman',-43,-5.6,.2,maid);
    w('s','officialw',[[35,40],[35,31],[35,20],[34,3],[26,0],[15,0],[11,0],[6,0],[-8,1],[-14,1],[-6,0],[20,0],[33,3],[35,22]],.3,blue('vghun2'));w('s','commoner',[[34,41],[31,45],[8,46],[-14,40.4],[-23,39.6],[-38,33.6],[-23.4,39],[-14,39.8],[8,45.6]],.5,man);
    // ---- Seonnongdan and the field
    const S=by('snt')[0];c('n','official',-1.7,20,0,blue('vgje'));g(S,'official',-1.7,1.3,PI,{a:ROBE.red,g:1,k:'vgje'});g(S,'official',1.9,2.3,PI+.3,{a:ROBE.red,g:1,k:'vgje'});c('n','servant',12.6,14.6,-.8,{k:'vgdan'});c('n','servant',-14.6,-13.4,2.4,{k:'vgdan'});g(by('smh','n')[0],'elder',1.4,.2,0,{k:'vgdan2'});c('n','woman',-31,18.6,.6,maid);
    const Pw=by('plw');g(Pw[0],'farmer',0,-2.6,0,{k:'vgnong'});g(Pw[0],'farmer',-1.9,1.7,.3,{k:'vgnong2'});g(Pw[1],'farmer',0,-2.6,0,{k:'vgnong'});g(Pw[1],'boy',1.7,2.6,-2.6,{k:'vgnong2'});for(const[a,b,r]of[[41,45,.4],[43.4,54.6,2.2],[50,63.8,-.6],[67,64.4,.8],[79,72.6,-2.4],[92,63.4,1.4],[98,80.4,-1]])c('n',(a|0)%3?'farmer':'woman',a,b,r,(a|0)%3?{k:'vgnong3'}:{k:'vgnongw'});c('n','official',59,33,.2,green('vgjeon'));c('n','elder',50.6,34.6,PI,{k:'vgold'});c('n','elder',52.4,34.8,PI+.3,{k:'vgold'});c('n','elder',48.6,35,2.8,{k:'vgold'});c('n','officialw',74.6,33.2,.3,blue('vgjeon'));
    w('n','porter',[[27,170],[20,130],[25,92],[24,60],[14,35],[40,33.6],[66,33.6],[40,33.4],[14,34],[24.6,62],[24.6,94],[20.6,132]],.2,man);
    // ---- Seonjamdan: mulberry leaves for the silkworms
    const J=by('snj')[0];g(J,'official',-1.7,1.6,PI,{a:ROBE.red,g:1,k:'vgjam'});c('j','official',2.6,8.4,PI,blue('vgjam'));const Z=by('sil')[0];g(Z,'woman',-.9,1.0,PI,{k:'vgnue'});g(Z,'woman',.8,1.1,PI+.2,{k:'vgnue2'});c('j','woman',8.2,23.6,.3,{k:'vgppong'});c('j','boy',11.4,23.2,.4,{k:'vgppong2'});c('j','servant',-8.4,8,1.2,{k:'vgdan'});
    w('j','watergirl',[[3,33],[0,29.6],[0,24],[-4,21.6],[-7,21],[0,23.6],[1,30]],.3,{k:'vgppong'})}
}
