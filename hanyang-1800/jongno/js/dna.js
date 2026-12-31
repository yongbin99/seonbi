// The south-east about 1800: the Military Training Office Hullyeonwon, the Lower Camp Hadogam, the saltpetre works Yeomchocheong, the South Camp Namsoyeong and the East School, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {F as FR,at,plan,onLane,onGrass,inPlot,oldEn,box} from './dongnam.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV_=[3.9,3.3];
const EXT={gto:[2.6,3.3],gta:[3.6,5],gw:[.2,2.3],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],sta:R1,wep:R2,can:R2,bar:R2,frg:R2,mig:R2,eth:R2,lye:R2,coo:R2,brl:R2,stk:R2,pow:R2,mag:R2,slp:R2,lou:LV_,lob:LV_,lof:[.8,3.3],bol:[8,4.3],sac:[10.1,4.5],tg2:[5.6,5],hay:[1,1],cab:[3.6,4.8],awn:[3.9,2.9],vat:[2.2,.9],dry:[3.4,1.6],slg:[2.9,1.3],wod:[2.7,.6],bst:[1.4,.5],rel:[2.5,3],mrh:[8.2,4.8],
  cmd:[10.5,8.2],dsc:[7.5,4.1],smh:[5,4.1],nca:[7.8,4.1],tgt:[5.8,1],arm:[4.9,.5],flg:[3.7,.3],wel:[2.5,2.5],hit:[5.4,.5],ogg:[2,1.7],prv:[1.9,1.6],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7]};
export class Dna extends Palace{
  constructor(...a){super(...a);this.file='dna';this.trees=[];this.herd=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,'I_');
    this.pv=[];const pv=(k,f,R)=>{const[u,v]=at(f,0,0),[g,h]=f==='h'?at(f,0,-42):[u,v],S=this.site(u,terrainH(g,h),v,FR[f].r,['I_'+k],null,R,'a',{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('yh','h',82);pv('yd','d',126);pv('yn','n',64);pv('yk','k',32);
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])});
    t('h',[[-31,-60,0,1.0],[29,-62,1,.95],[14,-33,2,1.0],[-30,-34,6,.8],[33,-33,2,.9],[-28,-6,2,1.2],[27.4,-7,2,1.15],[-56,30,2,1.25],[-58,52,2,1.1],[-58,140,2,1.2],[-53,190,2,1.05],[54,40,0,1.0],[50,108,1,1.05]]);
    t('d',[[-46,20,2,1.15],[-56,42,0,1.0],[-52,70,1,1.05],[40,28,2,1.1],[52,38,0,.95],[-14,-26,0,1.0],[-48,-16,2,.95],[-62,-86,6,.8],[62,-12,1,.95],[18,-12,6,.8],[60,-82,0,1.0],[-58,84,2,.95],[44,84,2,1.0]]);
    t('n',[[38,-34,2,1.05],[-40,30,6,.8],[17,18,2,1.0],[39,30,0,.95],[36.6,2,6,.75]]);t('s',[[-3,-70,0,1.1],[2,-50,1,1.05],[-24,-30,2,.95],[-22,15,0,.95],[4,-6,0,1.15],[27,-2,2,1.0],[20,-42,6,.8],[-4,14,1,.9],[24,20,0,.9]]);t('m',[[-33,57,0,1.0],[4,68,1,1.0],[-6.4,50,0,.95]]);t('k',[[-9.6,11,5,1.0],[9.6,11,5,1.0],[12,-17,0,.85],[-19,-19,6,.75]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    // horses walked up and down the riders' track before the straw figures
    this.herd=[[36,14,170,5]].map(([a,b0,b1,n])=>{const L=(b1-b0)*2+2*PI*2.4,Q=[],s=[];for(let i=0;i<=120;i++){let d=i/120*L,u,v;const l=b1-b0,q=PI*2.4;if(d<l){u=2.4;v=b0+d}else if(d<l+q){const w=(d-l)/2.4;u=2.4*Math.cos(w);v=b1+2.4*Math.sin(w)}else if(d<2*l+q){u=-2.4;v=b1-(d-l-q)}else{const w=(d-2*l-q)/2.4;u=-2.4*Math.cos(w);v=b0-2.4*Math.sin(w)}Q.push(at('h',a+u,v));s.push(i?s[i-1]+Math.hypot(Q[i][0]-Q[i-1][0],Q[i][1]-Q[i-1][1]):0)}
      const[cx,cz]=at('h',a,80);return{x:cx,z:cz,y:terrainH(cx,cz)+.05,h:(x,z)=>terrainH(x,z)+.03,Q,s,n,v:1.1,at(d){const L=s[120];d=((d%L)+L)%L;let i=1;while(s[i]<d)i++;const t=(d-s[i-1])/(s[i]-s[i-1]),p=Q[i-1],q=Q[i];return[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,Math.atan2(q[0]-p[0],q[1]-p[1])]}}});
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(하도감|남소영|훈련원|염초청|동학)/,[1950,620],50)}
  gone(o){if(o.lq===13||!o.dam&&!o.wall&&!o.br&&oldEn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,2.2)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return box(x,z)&&!!inPlot(x,z,.4)&&!onGrass(x,z)}
  garden(x,z){return box(x,z)&&inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of[['h',0,-42,60],['h',0,95,125],['d',0,0,125],['n',0,0,64],['s',0,0,84],['k',0,0,33]]){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}return Math.max(0,d)}
  nr(S,N){return/^(w\d|w10|r\w|ogg|wel|gto|gta|arm|flg|prv|lof|gw|hit|vat|dry|slg|wod|hay|awn|rel|cab|bst)$/.test(S.k)?N*(/^(r\w|gto|gta|cab|awn|dry)$/.test(S.k)?.7:.55):/^(sta|wep|can|mig|bar|frg|lou|lob|eth|lye|coo|brl|stk|pow|mag|slp)$/.test(S.k)?N*.62:/^(cmd|sac|bol)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=41;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},clerk={k:'oclerk'},sol={k:'isol'},can={k:'igeo'},tar={k:'itar'},bae={k:'ibae'},smith={k:'ismith'},pdr={k:'ipow'},byeol={k:'ibyeol'},salt={k:'isalt'},earth={k:'iearth'},nam={k:'inam'},mag={k:'imag'};
    // ---- Hullyeonwon: a practice day. The officers sit in the shooting hall, the candidates wait, men with flags stand beside the targets
    const H=by('sac')[0];g(H,'councillor',0,-1.5,0,red('idoj'));g(H,'official',-2.1,-1.4,.15,blue('iexam'));g(H,'official',2.1,-1.4,-.15,blue('iexam'));g(H,'student',3.6,.6,-2.6,clerk);g(H,'guard',-9,6,0,sol);g(H,'guard',9,6,0,sol);
    for(const[x,k,y]of[[-16.6,'porter',0],[-15,'servant',0],[-.8,'servant',0],[.8,'porter',0],[15.4,'servant',0],[17,'porter',0],[-12,'merchant',.5],[-10.6,'merchant',-.4],[11,'merchant',.3],[7,'porter',2.6],[8.2,'servant',-2.4],[-6,'elder',.2]])c('h',k==='porter'?'hand':k,x,/merchant/.test(k)?13.4:16.8,y,/elder/.test(k)?{k:'ioldar'}:can);
    const aw=by('awn','h');g(aw[0],'official',-.95,-.65,0,green('iexam'));g(aw[0],'student',1.0,-.65,0,clerk);g(aw[1],'official',0,-.65,0,green('iexam'));
    for(const x of[-16,0,16]){c('h','servant',x-4.7,163.2,PI,tar);c('h','guard',x+6.4,160.4,PI,tar)}for(const b of[31,103])c('h','guard',44.6,b,-E,sol);
    w('h','runner',[[-8,24],[-8,70],[-8,120],[-7.6,156],[-7,120],[-6.8,70],[-7,26]],.2,{k:'iboy'});w('h','runner',[[8,152],[8.2,110],[8,64],[8,22],[9.4,64],[9.4,110],[9.2,152]],.6,{k:'iboy'});w('h','officialw',[[-26,16],[-14,20],[0,19.6],[14,20],[26,15],[14,21.4],[-14,21.4]],.4,blue('iexam'));
    c('h','washer',-51.5,76,2,bae);c('h','farmer',-51.4,96,.3,bae);c('h','squatwife',-43.6,86,-2,{...maid,k:'ibaew'});c('h','farmer',-51.5,117,PI,bae);c('h','washer',-51.4,163,1.2,bae);w('h','porter',[[-33.4,70],[-33,100],[-34,124],[-32,150],[-32,120],[-31.6,84]],.3,bae);
    c('h','guard',-3.4,-14,0,sol);c('h','guard',3.4,-14,0,sol);g(by('dsc','h')[0],'reader',0,.2,0,{k:'ibook'});g(by('smh','h')[0],'reader',1.4,.2,0,clerk);g(by('wep','h')[0],'servant',-.4,3.9,PI,sol);c('h','servant',-15.4,-31,.4,man);w('h','officialw',[[.6,-26],[-4,-32],[-6,-40],[-15,-39],[-7,-37],[0,-30]],.5,green('ibook'));
    // ---- Hadogam: drill in the yard, smiths, stock makers and barrel borers on one side, the powder makers on the other
    const D=by('cmd','d')[0];g(D,'councillor',0,-1.7,0,red('ijung'));g(D,'official',-1.8,.4,.3,blue('ijong'));g(D,'guard',-3.6,6.2,0,sol);g(D,'guard',3.6,6.2,0,sol);for(let i=0;i<5;i++)for(let j=0;j<3;j++)c('d','guard',22+j*2.6,45+i*3.2,E,sol);c('d','official',31.6,42.4,E,blue('idrill'));c('d','guard',34.6,67,E,sol);
    c('d','guard',-3.6,98,0,sol);c('d','guard',3.6,98,0,sol);w('d','runner',[[.6,87],[-6,70],[-4,44],[-12,30],[-34,28],[-34,0],[-36,28],[-14,34],[-8,60]],.1,sol);w('d','porter',[[34,0],[34,20],[14,34],[4,60],[1,87],[7,58],[17,32],[37,20]],.4,man);w('d','officialw',[[-20,34],[0,30],[18,34],[10,44],[-10,46]],.7,blue('ijong'));
    const Ba=by('bar','d');for(const[i,k,a,b,r]of[[0,'merchant',-1.4,4.6,.4],[1,'merchant',.2,4.8,-.6],[3,'washer',1.4,5,PI],[5,'squatter',1.6,4.6,.8]])g(Ba[i],k,a,b,r,sol);g(by('rh','d')[1],'woman',-1,4.4,PI,maid);const V=by('wep','d');g(V[0],'servant',0,3.9,PI,sol);g(V[2],'elder',.4,4,2.6,{k:'oarm'});
    const Fr=by('frg','d');for(const[i,a,r]of[[0,1.2,PI],[1,-1,PI+.3],[3,1.2,PI],[4,-1,PI],[6,1.1,PI],[7,-1,PI-.3]])g(Fr[i],i%2?'servant':'hand',a,4.1,r,smith);const Br=by('brl');g(Br[0],'servant',-3.1,1.4,E,{k:'ibore'});g(Br[0],'hand',.9,1.6,-E,{k:'ibore'});g(Br[2],'servant',-1.2,3.9,PI,{k:'ibore'});g(Br[4],'servant',.9,1.6,-E,{k:'ibore'});
    const St=by('stk');g(St[0],'servant',-2.4,.7,PI,{k:'istock'});g(St[0],'elder',0,.8,PI,{k:'istock'});g(St[2],'hand',-2.4,.7,PI,{k:'istock'});g(by('smh','d')[0],'reader',1.4,.2,0,green('inang'));c('d','official',-38,-26,2.8,green('inang'));c('d','farmer',-61.4,-24.6,.6,{k:'icoal'});c('d','hand',-37.6,-82.6,-1.6,{k:'icoal'});
    w('d','porter',[[-64,-18],[-64,-52],[-63,-66],[-62,-88],[-60,-66],[-61.6,-40]],.2,{k:'icoal'});w('d','runner',[[-38,-10],[-38,-38],[-14,-40],[-13,-62],[-15,-41],[-40,-39]],.6,smith);w('d','porter',[[-4,-30],[4,-30],[10,-34],[33,-35],[34,-50],[35,-35.6],[10,-32]],.3,man);
    const Pw=by('pow');for(const[i,a]of[[0,-2.5],[1,2.3],[2,-2.5],[3,-2.5]])g(Pw[i],'servant',a,-1.86,0,pdr);g(Pw[1],'hand',-.1,1.9,PI,pdr);g(Pw[2],'elder',2.0,3.8,PI,{k:'ipmas'});c('d','servant',26,-54.6,PI,pdr);c('d','washer',37,-59.4,.3,pdr);g(by('smh','d')[1],'reader',1.4,.2,0,green('inang2'));c('d','official',44,-28,2.6,green('inang2'));
    c('d','guard',34,-71.4,0,byeol);c('d','guard',38.4,-71.4,0,byeol);c('d','guard',-1.8,-26.6,-E,byeol);const G=by('mig','d');g(G[0],'student',1,4.6,PI+.4,clerk);g(G[2],'servant',-.8,4.4,PI,man);g(by('coo','d')[0],'servant',0,3.9,PI,pdr);
    // ---- Yeomchocheong: earth, ash and hot water
    c('n','guard',-51.4,2.6,-E,sol);c('n','guard',-51.4,9.6,-E,sol);const Et=by('eth');g(Et[0],'farmer',-1,4.2,PI,earth);g(Et[1],'hand',.8,4.4,PI-.4,earth);g(Et[4],'servant',0,4.2,PI,earth);g(Et[6],'farmer',1,4.4,PI,earth);const Ly=by('lye');for(const[i,a,k]of[[0,1.1,'servant'],[1,-2.3,'hand'],[3,1.1,'servant'],[4,-.4,'washer'],[6,1.1,'hand'],[7,-2.3,'servant']])g(Ly[i],k,a,k==='washer'?3.9:.25,PI,salt);
    const Bo=by('bol');for(const[i,k,a,b,r,o]of[[0,'servant',.6,.3,PI,salt],[0,'squatter',-2.9,.75,PI,{k:'ifire'}],[1,'hand',3.3,.3,PI,salt],[1,'squatter',0,.8,PI,{k:'ifire'}],[2,'elder',2.2,.9,-2.4,{k:'imast'}],[3,'servant',-2.3,.3,PI,salt],[3,'squatter',.1,.8,PI,{k:'ifire'}],[4,'hand',.7,.3,PI,salt]])g(Bo[i],k,a,b,r,o);
    const Co=by('coo','n');g(Co[0],'elder',.6,3.9,PI,{k:'imast'});g(Co[1],'servant',-1,4.1,PI,salt);g(by('smh','n')[0],'reader',1.4,.2,0,green('iyeom'));c('n','official',16,-6,-2.4,green('iyeom'));c('n','farmer',21.4,26.6,PI,man);c('n','watergirl',-34,20.6,-2,maid);
    w('n','porter',[[-43,6],[-37,3.6],[-24,1],[0,0],[9,-3.4],[24,-3],[38,-2.4],[24,-4.4],[8,-5],[-22,-3],[-37,2]],.2,earth);w('n','runner',[[-36,-31.4],[-10,-31.6],[12,-31.6],[24,-31],[12,-30.8],[-10,-30.8]],.6,salt);w('n','porter',[[-38,28],[-14,20.6],[10,20.4],[16,24.6],[8,30],[-12,30.6]],.8,{k:'iwood'});
    // ---- Namsoyeong: the soldiers from the provinces, the guard of the magazine
    c('s','guard',-39.6,-23.6,-E,nam);c('s','guard',-39.6,-16.4,-E,nam);const N=by('cmd','s')[0];g(N,'councillor',0,-1.7,0,blue('icho'));g(N,'guard',-3.6,6.2,0,nam);g(N,'guard',3.6,6.2,0,nam);g(by('awn','s')[0],'student',-.95,-.65,0,clerk);g(by('awn','s')[0],'reader',.95,-.65,0,{k:'iroll'});for(let i=0;i<5;i++)c('s','porter2',-21+i*2.2,-32-(i%2)*.8,PI,can);c('s','elder',-6.6,-33,PI+.4,{k:'ioldc'});
    for(let i=0;i<4;i++)for(let j=0;j<2;j++)c('s','guard',14+i*2.2,-14+j*2.4,0,nam);c('s','official',11,-9,.6,blue('idrill'));const Bn=by('bar','s');g(Bn[0],'squatter',1.6,4.6,.8,nam);g(Bn[4],'merchant',.4,4.8,-.4,nam);g(Bn[5],'merchant',-1,4.7,.5,nam);g(by('rh','s')[1],'washer',-1,4.4,PI,maid);const Lo=by('lou','s');g(Lo[1],'servant',-1,4.6,PI,man);g(Lo[2],'student',1.2,4.8,PI,clerk);
    w('s','runner',[[-27,-20],[-18,-25],[-4,-24],[14,-24],[25,-26],[25,-50],[24,-27],[12,-23],[-6,-22.6],[-18,-22]],.3,nam);w('s','porter',[[-28,-18],[-26,-6],[-27,14],[-6,18],[2,20],[-5,16.6],[-25,13]],.7,man);
    c('m','guard',-24.6,40.6,PI,mag);c('m','guard',-19.4,40.6,PI,mag);c('m','guard',3,57.6,-E,mag);c('m','official',-9,57.4,E,blue('icho2'));w('m','runner',[[-12,57.4],[8,57],[18,60],[33,57.5],[18,55.4],[4,56]],.5,mag);
    // ---- the East School
    const M=by('mrh','k')[0];g(M,'reader',0,-1.2,0,{k:'ihun'});g(M,'student',-2.2,.8,2.6,{k:'ipup'});g(M,'student',2.0,.9,-2.6,{k:'ipup'});c('k','elder',-6,6,.6,{k:'ikeep'});c('k','boy',4.6,8,-1.2,{k:'ipup'});w('k','studentw',[[.6,16],[-4,8],[-10,3],[-4,6],[4,4],[10,2],[5,9]],.3,{k:'ipup'})}
}
