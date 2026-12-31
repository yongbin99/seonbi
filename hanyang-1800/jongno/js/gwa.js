// The offices between the palaces about 1800: the stables, the royal clan, the merit subjects, the defence council, the guards, the palace physicians, the school, the censors, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC,openings} from './garden.js';
import {F as FR,PLOT,at,plan,onLane,inPlot,oldGn,box} from './gwana.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2];
const EXT={gto:[2.1,3.1],gta:[3.4,4.8],gw:[.2,2.2],ra:R1,rb:R1,rc:R2,rh:[2.6,2.9],rf:[.7,2.9],sta:R1,stb:R1,tar:R1,fod:R1,wep:R2,can:R2,arc:R1,pil:R2,slp:R2,hrb:R1,dgb:[8,3.8],hdo:[2.4,1.3],ych:[13.4,9.7],crn:[.5,.5],pnd:[9,3],cmd:[10.5,8.2],tgt:[5.8,1],arm:[3.8,.5],flg:[2,.3],bbh:[11.1,5.3],sgh:[7.9,4.3],ggd:[12.7,15],ocd:[8.6,5.6],ggk:[7.7,5.4],jeh:[9.8,4.6],mrh:[8.2,4.8],rel:[2.5,3],nca:[7.7,3.9],dna:[10.4,6.2],bgd:[2.5,2.5],boi:[3,1.4],drh:[3.1,.7],hbd:[3.8,3],ogg:[1.9,1.6],wel:[2.4,2.4],w10:[5,.6],w5:[2.5,.6],w2:[1.25,.6]};
export class Gwa extends Palace{
  constructor(...a){super(...a);this.file='gwa';this.trees=[];this.herd=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,'O_');
    this.pv=[];const pv=(k,f,R,t)=>{const[u,v]=at(f,0,0),S=this.site(u,terrainH(u,v),v,FR[f].r,['O_'+k],null,R,t,{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('ys','s',54,'a');pv('yb','b',34,'b');pv('yg','g',50,'b');pv('ym','m',35,'b');pv('yc','c',38,'a');pv('yk','k',34,'a');pv('yn','n',37,'d');pv('yj','j',45,'a');
    // trees: at the stables the willows, pines and the huge old tree of the picture; elsewhere guessed
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])});
    t('s',[[-27.4,17.4,2,1.5],[-11.6,-13.6,4,1.05],[-12.4,-6.6,4,.9],[12.6,-13.4,4,1.1],[14.8,-7.6,4,.9],[-15.6,-10.4,1,.85],[16.4,-12.2,0,.8],[-4.6,-15.6,6,.75],[5.4,-15.8,6,.8],[-15.2,-5.6,6,.65],[18.6,-27,4,.95],[29.6,-26.4,4,1.0],[33.6,-26.4,4,.9],[-27,-26.2,0,.85],[-22.6,-1.6,6,.7],[26.6,15.6,6,.85]]);
    t('b',[[-14.4,2.6,2,.95],[14.6,-13,0,.85],[-14.6,-12.6,6,.8],[13.6,3.6,6,.75],[-20.4,-18.4,1,.8],[20.6,-18,4,.85]]);
    t('g',[[-31.6,20,2,1.1],[31.8,19.4,2,1.05],[-32.6,-14,0,1.0],[33,-24,1,.95],[-30,-24,4,.95],[14.6,-20.6,6,.8],[-14.4,-20.4,6,.8]]);
    t('m',[[-14.6,13,2,.9],[15,4.6,6,.8],[-15,-5,6,.75],[20.6,-14.6,1,.85],[-20.6,-14,6,.8],[12.4,-15,8,.7]]);
    t('c',[[-13.4,13.4,2,1.1],[13.6,13.2,2,1.0],[-10.4,-11,0,.85],[10.6,-11,0,.9],[20.6,-16,1,1.0],[-21,-19.6,6,.8],[21,13.4,6,.8]]);
    t('k',[[-11.4,9.4,5,1.0],[11.4,9.2,5,.95],[13.4,-15.4,0,.85],[-19.6,-17.4,6,.75],[19.8,13,6,.75]]);
    t('n',[[-12.4,10.4,2,1.05],[13,10.6,6,.85],[14.4,-15,0,.9],[-22,-19,6,.8],[21,-18.6,1,.85]]);
    t('j',[[-18.6,14.6,2,1.15],[18.8,14.4,2,1.1],[-24.4,-20.6,0,.95],[27,-17,1,.95],[-26.4,-1.4,6,.8],[26.6,-1.2,6,.8],[-4.6,18.4,6,.7]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    // the horses led round in the front yard of the stables
    this.herd=[[0,20.6,10.6,5.0,13]].map(([a,b,rx,rz,n])=>{const Q=[],s=[0];for(let i=0;i<=120;i++){const u=i/120*2*PI,[x,z]=at('s',a+rx*Math.cos(u),b+rz*Math.sin(u));Q.push([x,z]);if(i)s.push(s[i-1]+Math.hypot(x-Q[i-1][0],z-Q[i-1][1]))}const[cx,cz]=at('s',a,b);return{x:cx,z:cz,y:terrainH(cx,cz)+.05,Q,s,n,v:.92,at(d){const L=s[120];d=((d%L)+L)%L;let i=1;while(s[i]<d)i++;const t=(d-s[i-1])/(s[i]-s[i-1]),p=Q[i-1],q=Q[i];return[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,Math.atan2(q[0]-p[0],q[1]-p[1])]}}});
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(비변사|금위영|사복시|전의감|충훈부|중학|사간원|종친부)/,[-284,-360],50)}
  gone(o){if(o.lq===11||oldGn(o))return true;if(o.dam||o.wall)return false;return !!inPlot(o.x,o.z,2.2)&&!o.br}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return box(x,z)&&!!inPlot(x,z,.4)}
  garden(x,z){return this.bare(x,z)?2:0}
  near(p){let d=1e9;for(const f in FR)d=Math.min(d,Math.hypot(p.x-FR[f].x,p.z-FR[f].z)-PLOT[f][2]*1.2);return Math.max(0,d)}
  nr(S,N){return/^(w\d|r\w|ogg|wel|gto|gta|drh|boi|hbd|arm|flg|crn|bgd)$/.test(S.k)?N*(/^(r\w|gto|gta|bgd)$/.test(S.k)?.7:.55):/^(sta|stb|tar|fod|wep|can|arc|pil|slp|hrb)$/.test(S.k)?N*.62:/^(ych|cmd|bbh|ggd|ocd|dna|ggk)$/.test(S.k)?N*1.05:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;openings('gwa',v);this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  stand(F){let n=11;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),groom={a:[.92,.88,.76],k:'ogroom'},clerk={k:'oclerk'},man={k:'bman'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},run={k:'orun'},sol={k:'osol'},med={k:'omed'},stu={a:[.86,.93,.90],k:'ostu'},pup={k:'opup'},cen=green('ocens'),bou={k:'obol'},clan={k:'oclan'};
    // ---- the stables: officials on the terrace, grooms in every range, the horse doctor, the milkers
    const Y=by('ych')[0];g(Y,'councillor',0,-2.1,0,{k:'ostab'});g(Y,'official',-3.2,7.4,.2,green('ostab'));g(Y,'official',2.6,7.6,-.2,blue('ostab'));g(Y,'reader',-3.5,.1,E*.3,clerk);
    c('s','servant',-14.6,20.6,E,groom);c('s','servant',13.8,18.4,-E,groom);c('s','servant',-19.4,16.6,PI-.4,{k:'ovet'});c('s','elder',-17.8,12.8,-E,{k:'ovet'});c('s','servant',-21.6,17.2,2.8,groom);
    for(const[a,b,r]of[[28.8,22,E],[28.8,8.6,E],[28.8,-7,E],[-28.8,8.4,-E],[-28.8,22.4,-E],[-22,-15.9,PI],[-6,-15.8,PI],[20,27.2,0]])c('s','servant',a,b,r+.2,groom);
    g(by('tar')[0],'washer',-1.6,.2,-E,{k:'omilk'});g(by('tar')[0],'woman',2.2,3.4,PI,maid);g(by('fod')[0],'servant',1.5,3.5,PI,groom);g(by('dgb')[0],'servant',2.4,4.5,PI,man);c('s','washer',-21.8,22.6,-1.2,maid);
    c('s','warder',-2.8,34.6,.1,run);c('s','warder',2.8,34.6,-.1,run);c('s','eunuch',9.6,16.2,-2.7,{k:'oeun'});
    w('s','runner',[[-26,26],[-25.6,2],[-17,2],[-16,14],[-14,26.6]],.2,groom);w('s','porter',[[27.4,25],[17.6,17],[17,-2.4],[17,13],[26,18]],.6,groom);
    // ---- the Defence Council in session, the relay ready to ride
    const B=by('bbh')[0];[[0,-2.2,0,red],[-1.5,-2.0,.2,red],[1.5,-2.0,-.2,red]].forEach(([a,b,r])=>g(B,'councillor',a,b,r,{k:'omin'}));for(const[a,b,r]of[[-3.4,-1,E],[-3.4,.3,E],[3.4,-1,-E]])g(B,'councillor',a,b,r,{k:'omin'});g(B,'reader',-1.9,1.9,PI-.5,clerk);g(B,'reader',6,-.1,PI,clerk);g(B,'official',-1.6,4.6,.2,blue('onang'));g(B,'official',5.4,4.4,PI,green('onang'));
    c('b','servant',12.6,6.6,E,{k:'orel'});c('b','servant',11.6,11.6,2.0,{k:'orel'});c('b','warder',-2.7,21,0,run);c('b','warder',2.7,21,0,run);c('b','woman',-9.4,10.4,-.9,maid);g(by('arc','b')[0],'student',0,3.6,PI,clerk);w('b','officialw',[[0,14],[0,4.4],[-7,3.8],[-13,-1],[-12.6,-10.6],[-13.6,0],[-8,6]],.3,blue('onang'));w('b','runner',[[4,13.6],[9.6,12.6],[10.6,3.4],[7,3.6]],.7,run);
    // ---- the guards at drill
    const M=by('cmd')[0];g(M,'councillor',0,-1.7,0,{k:'ogen'});g(M,'official',-1.7,.4,.3,blue('oadj'));g(M,'official',1.7,.4,-.3,blue('oadj'));g(M,'guard',-3.6,6.2,0,sol);g(M,'guard',3.6,6.2,0,sol);
    for(let i=0;i<5;i++)for(let j=0;j<3;j++)c('g','guard',-11+i*2.0,4.5+j*2.3,PI,sol);c('g','official',-7,1.2,0,blue('oadj'));for(let i=0;i<3;i++)c('g','guard',10.6,.6+i*2.6+2.6,E,sol);c('g','guard',9.4,10.4,2.2,sol);
    c('g','guard',-3.2,29.6,0,sol);c('g','guard',3.2,29.6,0,sol);const W_=by('wep','g');g(W_[0],'servant',0,3.8,PI,sol);g(W_[1],'elder',.4,4.0,2.6,{k:'oarm'});g(by('can','g')[0],'servant',0,3.8,PI,sol);w('g','runner',[[-24,18],[-14,18.6],[0,19],[14,18.4],[25,16],[14,16.4],[0,17],[-14,16.4]],.1,sol);w('g','runner',[[-24,-10],[-16,-19.6],[0,-20.4],[15,-19.8],[0,-21.4],[-17,-21]],.5,run);
    // ---- the palace physicians: a candidate before three professors
    const J=by('jeh')[0];g(J,'councillor',0,-1.85,0,{k:'oprof'});g(J,'councillor',-1.35,-1.85,.1,{k:'oprof'});g(J,'councillor',1.35,-1.85,-.1,{k:'oprof'});g(J,'reader',0,.15,PI,{k:'ocand'});g(J,'reader',-3.2,.4,E,med);g(J,'reader',3.2,.4,-E,med);[[-3,5.9],[-1.9,6.3],[2.2,6.0],[3.3,6.5]].forEach(([a,b],i)=>g(J,'student',a,b,PI+.3*Math.sin(i*4),{k:'ocand'}));
    const L=by('pil','m');g(L[0],'merchant',-.6,1.05,PI,med);g(L[0],'reader',.7,1.05,PI,med);g(L[1],'merchant',.6,1.05,PI,med);g(by('drh')[0],'servant',-1,1.5,PI,med);g(by('boi')[0],'squatter',-1.4,2.1,PI,{k:'jboil'});c('m','servant',2.6,24.2,.2,man);c('m','elder',-6.4,12.6,.6,{k:'ominist'});w('m','porter',[[0,24],[0,15.4],[8,14],[15.4,10],[14.6,2],[13.6,9],[5,13]],.4,{k:'jherb'});
    // ---- the merit subjects: a family looks at the portraits
    const K=by('ggk')[0];g(K,'yangban',-1.4,-.4,PI+.2,{k:'odesc'});g(K,'elder',.2,-.2,PI,{k:'odesc'});g(K,'boy',1.1,.2,PI-.1,{k:'opup'});g(K,'official',3.2,.6,-2.4,green('okeep'));const D=by('dna','c')[0];g(D,'councillor',0,-1.6,0,{k:'omerit'});g(D,'reader',-3,-.4,E,clerk);c('c','warder',2.8,23.6,0,run);c('c','servant',8,12.6,-.6,man);w('c','officialw',[[0,17],[-1,10.6],[-12,9],[-13,-2],[-12.6,8],[-6,12]],.3,green('okeep'));
    // ---- the school
    const S=by('mrh')[0];g(S,'reader',0,-1.6,0,{k:'oteach'});for(const s of[1,-1])for(const[x,z]of[[.8,1.0],[2.2,1.0],[3.5,1.0],[2.2,2.6]])g(S,'reader',s*x,z,PI,stu);c('k','boy',-5.6,8.4,1.2,pup);c('k','boy',-4.2,8.8,-1.6,pup);c('k','boy',6.4,6.6,2.4,pup);c('k','student',9.4,3.4,-2,stu);c('k','elder',2.8,19.4,.2,{k:'oserv'});c('k','woman',-13.2,-11.6,.4,maid);
    // ---- the censors with their wine
    const H=by('sgh')[0];g(H,'councillor',0,-1.55,0,{k:'ocen1'});g(H,'councillor',-2.2,-.9,E,{k:'ocen1'});g(H,'councillor',2.2,-.9,-E,{k:'ocen1'});g(H,'official',-1.8,4.6,.4,cen);g(H,'official',-.6,5.0,-1.4,cen);c('n','warder',-2.8,22.2,0,run);c('n','servant',7.4,6,-1,{k:'owine'});c('n','student',10.4,-2,2,clerk);w('n','runner',[[1,15.6],[7,12],[9.6,4],[9.4,-8],[10.4,3],[8,10]],.4,run);
    // ---- the royal clan and its genealogies
    const G=by('ggd')[0];g(G,'councillor',0,-4.0,0,{k:'oclan'});g(G,'reader',-1.75,-2.35,-E,clerk);g(G,'reader',1.75,-.8,E,clerk);g(G,'reader',3.45,-1.6,-E,clerk);g(G,'official',-3.4,9.6,.4,red('oclan'));g(G,'yangban',-2.2,9.9,-1.4,clan);g(G,'yangban',4,11.4,.2,clan);const O=by('ocd');g(O[0],'councillor',0,-2.2,0,{k:'oclan'});g(O[0],'reader',-1.6,-.3,.6,clerk);c('j','warder',2.8,27.4,0,run);c('j','warder',-2.8,27.4,0,run);c('j','boy',10.6,12,-1.4,{k:'opup'});c('j','lady',-14,9.6,.8,maid);w('j','officialw',[[0,20.4],[8,17],[18,9],[20,2.4],[17,8.6],[7,14.6],[-6,14]],.2,green('oclan'))}
}
