// The valley outside Changuimun about 1800 and the people in it: poets and boys at Segeomjeong, soldiers of the Chongyungcheong, the workers of the paper office, orchard keepers.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,deck,MAIN} from './jaha.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],V=[3.8,3.3];
const EXT={sgj:[9.8,9.9,4],yyd:[4.4,4,1],chl:[13.6,8.2,2],dnp:[9.3,7.8,2.2],skd:[8.6,2.5,3],dgj:[1.2,.7],sjp:[5.4,3.5],jtg:[6.9,3.6],bsk:[5.9,3.7],bts:[5.4,3.4],dch:[6.1,3.5],jst:[6.9,3.4],gjb:[3.9,.7],jgw:[3.1,2.6],mok:[4.2,2.6],swb:[5.9,2.4,1.3],okb:[8.1,6.2,1.8],rka:[4.3,3.1,1],rkb:[4.4,2.9,1.4],
  dsc:[7.5,4.1],nca:[7.8,4.1],smh:[5,4.1],cmd:[10.5,8.2],gto:[2.6,3.3],gta:[3.6,5],ogg:[2,1.7],ra:R1,rb:R1,rc:[3.7,3.2],rh:[2.6,3],rf:[.7,2.9],sta:R1,w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wel:[2.5,2.5],prv:[1.9,1.6],arm:[4.9,.5],flg:[3.7,.3],tgt:[5.8,1],lou:V,lob:V,loc:V,lof:[.8,3.3],
  psn:[1.2,.9],stk:[2.2,1.3],oxb:[.9,1.4],pny:[.6,1.1],dga:[.3,.4],jig:[.6,.7],crt:[1,2.2],hhb:[3.6,2.4]};
const RAD=[['s',0,0,15],['r',0,0,16],['y',0,0,6],['t',0,0,30],['c',0,0,58],['j',0,0,44],['p',0,0,56],['a',0,0,10],['w',0,0,11],['o',0,0,10]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Jah extends Palace{
  constructor(...a){super(...a);this.file='jah';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube
    t('s',[[-5.2,-12.4,0,1.05],[4.6,-12.6,1,.95],[-10.4,-8,0,1.2],[11.6,-14,1,1.1],[-11,-15,2,1.0]]);t('y',[[-5.8,-4.6,0,1.15],[6.2,-5,1,1.05],[-7,-.6,1,.9]]);
    t('t',[[-17,-15,0,1.3],[-9,-20,1,1.25],[1,-22,0,1.35],[11,-20,1,1.2],[20,-16,0,1.3],[22,-5,1,1.25],[21,8,0,1.3],[15,20,1,1.25],[-3,23,0,1.2],[-19,20,1,1.3],[-22,8,0,1.25],[-22,-4,1,1.2],[-10,-9,0,1.15],[10,3,1,1.2],[-14,2,6,.9],[4,-12,6,.95],[17,-8,6,.9]]);
    t('c',[[-18,26,2,1.1],[17,-44,0,.9],[-8,43,2,1.05],[11,43,2,1.0],[-24.6,-25,1,.95]]);t('a',[[-8.6,-2,0,1.15],[8.8,-3,1,1.1]]);t('j',[[-11,2.2,2,1.05],[14.4,-8,6,.85],[11,26,2,.95],[-25,24.4,0,.85],[25.6,3.4,7,.9]]);t('p',[[-32,17,2,1.1],[10,20,2,1.0],[32,16.6,7,.9],[-12,-16.4,2,.95],[1,-26,0,1.0]]);
    t('o',[[-9.6,-1,1,1.15],[9.8,-2.4,0,1.2],[-11,-7,0,1.1],[11.6,-8,1,1.15],[6,-9.8,0,1.1]]);t('w',[[-10,-2,3,1.1],[9.6,-4,3,1.15],[-8.6,4,1,1.0],[10.4,3.6,0,1.05],[-3,-9.6,1,1.1],[4,-10.4,3,1.2]]);
    // willows and zelkovas at the water, orchards of wild apple, plum and apricot round the houses, paper mulberry cut low beside the works
    t(0,[[-2070,-3437,2,1.2],[-2098,-3410,4,1.15],[-2100,-3434,0,1.15],[-2035,-3399,4,1.1],[-1995,-3390,4,1.2],[-1968,-3412,2,1.05],[-1940,-3372,4,1.1],[-1880,-3344,4,1.15],[-1814,-3344,3,1.1],[-1908,-3494,4,1.1],[-1884,-3540,4,1.15],[-1878,-3590,2,1.1],[-1866,-3650,4,1.1],[-1846,-3690,4,1.05],[-1812,-3714,2,1.1],[-1776,-3742,4,1.15],[-2092,-3302,2,1.15],[-2066,-3264,2,1.0],[-1936,-3562,2,1.1],[-1972,-3474,0,1.2],[-2034,-3466,1,1.15],[-2046,-3470,0,1.2],[-1994,-3474,1,1.1]]);
    let sd=77;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>-2250&&h[0]<-1380&&h[1]>-3960&&h[1]<-3200),free=(x,z,e)=>!inPlot(x,z,1.5)&&!onLane(x,z,1.6)&&!this.city.land.wet(x,z)&&(this.city.land.water(x,z)??99)>10&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e);
    for(const[x0,z0,x1,z1,d,k]of[[-1868,-3600,-1796,-3470,7.4,6],[-2172,-3336,-2098,-3244,7.8,6],[-2010,-3342,-1910,-3256,8.2,6],[-1724,-3768,-1660,-3718,7.4,6],[-1552,-3796,-1446,-3706,7.6,6],[-1998,-3560,-1944,-3490,7.8,6],[-1842,-3866,-1790,-3822,4.4,9],[-1924,-3862,-1904,-3800,4.4,9]])for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*1.6,v=z+(R()-.5)*1.6,w=R();if(w<.14||!free(u,v,1.2))continue;T.push([u,v,k===6&&w>.93?7:k,k===9?1.1+R()*.5:.72+R()*.34])}
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^(세검정|조지서|총융청)/,[-1900,-3600],900)}
  gone(o){if(o.lq===19)return true;if(o.br)return!!o.br.jah;if(o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)||deck(x,z)!==null}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);if(!f||f==='x'||f==='t'||f==='w'||f==='y'||f==='o')return false;if(f==='s'){const[a,b]=FR.s.of(x,z);return b>-4.6}if(f==='p'){const[,b]=FR.p.of(x,z);return b<-3||b>25}return true}
  garden(x,z){return inPlot(x,z,.4)?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}if(p.x>-2110&&p.x<-1790&&p.z>-3730&&p.z<-3340)d=Math.min(d,60);return Math.max(0,d)}
  nr(S,N){return/^(sgj|chl|okb|dnp)$/.test(S.k)?N*1.1:/^(w\d+|r.|sta|lo.|ogg|gto|gta|arm|flg|prv|wel|tgt|crt)$/.test(S.k)?N*.6:/^(psn|jig|dga|pny|ox.|stk)$/.test(S.k)?N*.5:N*.8}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=811;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,f?L.map(q=>at(f,...q)):L,t,{dy}),s=(k)=>by(k)[0];
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),sol={a:[.10,.17,.34],k:'jvsol'},naj={k:'jvnaj'},cl={k:'jvari'},pap={a:[.84,.79,.68],b:[.80,.75,.63],k:'jvpap'},pap2={...pap,k:'jvpap2'},maid={a:[.96,.95,.90],b:[.58,.66,.62],k:'jvmaid'},monk={a:[.55,.55,.53],b:[.62,.61,.58],k:'jvmonk'},kid={k:'jvkid'},poet={k:'jvpoet'};
    // ---- the pavilion: friends with wine and rhymes, a boy with the ink, one at the railing over the water
    const P=s('sgj');g(P,'reader',-2.2,.5,1.2,poet);g(P,'reader',-2.2,-.5,.9,{k:'jvpoet2'});g(P,'elder',0,.2,-1.3,{k:'jvpoet2'});g(P,'student',.9,3.1,.3,{k:'jvpoet3'});g(P,'yangban',2.9,.5,-.6,{k:'jvpoet3'});g(P,'boy',-.8,-.9,.8,{k:'jvtong'});c('s','servant',3.2,-10.4,.6,{k:'jvserv'});c('s','hand',-4.6,-9.4,1.4,{k:'jvserv'});
    // ---- the awning rock: boys who write on the stone, their teacher, a family under the awning, women washing at the edge
    c('r','boy',-4.0,.9,-2.3,kid);c('r','boy',-2.6,.2,-1.2,{k:'jvkid2'});c('r','squatter',-5.6,.4,1.9,{k:'jvkid2'});c('r','girl',-6.9,1.0,1.3,kid);c('r','elder',-1.3,1.3,-1.5,{k:'jvteach'});c('r','lady',2.6,-.5,.4,{k:'jvfam'});c('r','mother',4.5,-.2,-.6,{k:'jvfam'});c('r','yangban',3.6,-1.3,.1,{k:'jvfam'});c('r','squatwife',1.6,5.4,.2,maid);c('r','squatwife',-.6,5.6,-.3,maid);c('r','squatwife',6.9,3.1,.4,maid);
    // ---- the carved rock: one explains it to another
    c('y','yangban',-1.6,4.2,2.8,{k:'jvyyd'});c('y','student',.4,4.6,-2.9,{k:'jvyyd2'});
    // ---- the hill: an outing under the pines
    for(const[k,a,b,r,o]of[['elder',-1,2.4,.2,{k:'jvhill'}],['reader',1.2,2.0,-.5,{k:'jvhill'}],['yangban',-2.6,.6,1.2,{k:'jvhill2'}],['yangban',1.8,-.6,-1.7,{k:'jvhill2'}],['boy',3.4,1.4,-1.3,{k:'jvtong'}],['lady',-9,9,.6,{k:'jvfam'}],['girl',-7.8,9.8,-.6,kid],['woman',-9.8,10.2,.9,maid],['student',14,11,.4,{k:'jvhill'}],['yangban',16,-1,1.6,{k:'jvhill2'}]])c('t',k,a,b,r,o);w('t','boy',[[-4,8],[4,10],[9,6],[6,-4],[-2,-8],[-8,-2]],.3,kid);
    // ---- the camp: a drill before the two old stones, officers on the terrace, guards
    for(const q of[1,-1]){c('c','guard',q*4.4,52.6,0,sol);c('c','warder',q*2.6,43.4,0,naj)}for(let i=0;i<8;i++)for(let j=0;j<4;j++)c('c','guard',-8.4+i*2.4,1.4+j*2.4,PI,sol);c('c','officialw',0,-3.4,0,blue('jvbi'));c('c','warder',-3.4,-5.4,0,naj);c('c','warder',3.4,-5.4,0,naj);
    const H=s('cmd');g(H,'councillor',0,-1.7,0,red('jvchong'));g(H,'official',-2.4,.4,.3,green('jvbi'));g(H,'student',2.6,.4,-.3,cl);g(by('dsc','c')[0],'official',1.6,.2,-.1,green('jvbi'));g(by('nca','c')[0],'student',-1.2,.2,.1,cl);c('c','hand',16,20,1.2,{k:'jvmabu'});c('c','servant',18.6,-27.6,PI,{k:'jvserv'});c('c','porter',-4,38,.4,{k:'jvserv'});c('c','elder',2.6,23.6,PI+.5,{k:'jvold'});c('c','boy',1.4,24.2,PI,kid);
    w('c','guard',[[-22,45],[0,44],[22,42],[20,5],[20,-12],[13,-28],[0,-34],[-13,-26],[-21,2],[-20,26]],.2,sol);w('c','runner',[[0,54],[0,44],[-4,30],[-12,10],[-6,-3],[-12,10],[-3,32]],.6,{k:'jvserv'});
    // ---- the shooting pavilion: a row of archers, one who watches the arrows
    const A=s('sjp');g(A,'officialw',-.8,.2,0,blue('jvbow2'));g(A,'student',1.4,-.2,.2,cl);for(let i=0;i<5;i++)c('a','guard',-4.4+i*2.1,5.4,0,{...sol,k:'jvbow'});c('a','servant',6.2,4.6,-.4,{k:'jvserv'});c('a','commoner',-9,136,PI,{k:'jvbow3'});
    // ---- the paper works, step by step
    for(const S of by('jtg'))for(const[i,x]of[[0,-4.5],[1,-1.5],[2,1.5],[3,4.5]])g(S,'hand',x,1.62,PI,i%2?pap:pap2);g(s('jtg'),'commoner',0,-1.0,0,{...pap,k:'jvlay'});
    const B=s('bsk');g(B,'servant',-3.0,.5,PI,{...pap,k:'jvboil'});g(B,'hand',.6,.4,PI-.3,{...pap,k:'jvboil'});g(B,'squatter',3.5,2.3,PI,{...pap,k:'jvlye'});const C=s('bts');for(const[x,z,r,o]of[[-3,1.0,PI,pap],[0,1.0,PI,pap2],[3,1.0,PI,pap],[0,-1.2,0,pap2]])g(C,'squatter',x,z,r,{...o,k:'jvbeat'});
    const DC=s('dch');for(const[x,o]of[[-3.9,monk],[-1.3,{k:'jvconv',a:[.70,.63,.52]}],[1.3,monk],[3.9,{k:'jvconv',a:[.72,.66,.55]}]])g(DC,'commoner',x,-1.45,0,o);g(DC,'warder',4.4,3.8,-.6,{k:'jvconv2'});const J=s('jst');g(J,'reader',-4.4,.2,PI,cl);g(J,'hand',-1.7,1.75,PI,{...pap,k:'jvcut'});g(J,'merchant',-3,-.7,0,{...pap,k:'jvcount'});
    const O=by('dsc','j')[0];g(O,'official',.4,.2,0,green('jvgam'));g(O,'student',2.4,.4,-.5,cl);
    for(const[k,a,b,r,o]of[['hand',5.6,-9,PI,{...pap,k:'jvdry'}],['woman',2.6,-2.8,PI,{...maid,k:'jvdry'}],['commoner',6,3.4,PI+.2,{...pap,k:'jvdry'}],['squatwife',-8.8,-6.8,-E,{...maid,k:'jvscrape'}],['squatter',-8.9,-5.2,-E,{...pap,k:'jvscrape'}],['squatwife',-10.8,11.6,-E,{...maid,k:'jvscrape'}],['hand',-12.4,-13.4,2.4,{...pap,k:'jvsteam'}],['servant',14,-20.6,PI,{k:'jvserv'}],['runner',3,24,PI,{k:'jvsaryeong'}],['porter',11,18.8,-.6,{k:'jvwood'}],['merchant',-5.6,17.4,2.4,{k:'jvsup'}],['officialw',-4.2,15.8,-.6,cl],['guard',2.9,31.6,0,naj]])c('j',k,a,b,r,o);
    w('j','porter',[[0,34],[0,22],[-4,14],[-4,2],[-2,-12],[8,-26.4],[8,-33],[8,-26.4],[0,-13],[-3,4],[-2,22]],.3,pap);w('j','woman',[[10,6],[10,-11],[0,-13],[-5,-3],[-5,14],[8,13]],.5,maid);
    by('swb').forEach((S,i)=>{g(S,'squatwife',-.9,1.0,PI,{...maid,k:'jvwash'});g(S,'squatter',1.3,.9,PI+.3,{...pap,k:'jvwash'});g(S,'woman',3.3,.3,-E,{...maid,k:'jvwash'})});
    // ---- the granaries: soldiers fetch their rice
    for(const q of[1,-1])c('p','guard',q*3.2,33.4,0,sol);c('p','student',4.4,1.6,.4,cl);c('p','officialw',2.6,2.4,-.4,green('jvchang'));for(const[k,a,b,r,o]of[['guard',5.4,4.4,PI,{...sol,k:'jvrice'}],['guard',7,5,PI,{...sol,k:'jvrice'}],['guard',8.6,5.4,PI+.2,{...sol,k:'jvrice'}],['porter',-6,1.4,2.2,{k:'jvserv'}],['hand',-27,1.4,.4,{k:'jvserv'}],['servant',20,8.6,.4,{k:'jvserv'}],['granny',12,13,2.4,{k:'jvold'}]])c('p',k,a,b,r,o);g(by('smh','p')[0],'reader',-.6,.2,.2,cl);w('p','porter',[[0,34],[0,20],[4,6],[14,-3],[30,-3],[14,-3],[3,8],[0,22]],.2,{k:'jvserv'});
    // ---- at the Buddha and by the fall
    c('o','woman',-1.9,4.0,PI,{k:'jvpray'});c('o','granny',.3,3.9,PI,{k:'jvpray'});c('o','mother',1.9,4.2,PI-.2,{k:'jvpray2'});c('o','commoner',-3.0,3.2,2.4,{...monk,k:'jvmonk2'});c('w','yangban',-3.4,5.4,2.7,{k:'jvfall'});c('w','student',-1.9,6.2,PI,{k:'jvfall'});c('w','boy',3.9,5.7,-2.6,kid);
    // ---- on the road
    const r=(d,q)=>{let l=0;for(let i=1;i<MAIN.length;i++){const[a,b]=MAIN[i-1],L=Math.hypot(MAIN[i][0]-a,MAIN[i][1]-b);if(l+L>=d||i===MAIN.length-1){const t=Math.min(1,(d-l)/L),u=(MAIN[i][0]-a)/L,v=(MAIN[i][1]-b)/L;return[a+u*L*t-v*q,b+v*L*t+u*q]}l+=L}},back=(d0,d1,q)=>{const L=[];for(let d=d0;d<d1;d+=14)L.push(r(d,q));for(let d=d1;d>d0;d-=14)L.push(r(d,-q));return L};
    w(0,'porter',back(6,300,1.0),.1,{k:'jvwood'});w(0,'yangban',back(40,330,.7),.45,{k:'jvhill2'});w(0,'servant',back(44,334,.9),.455,{k:'jvserv'});w(0,'farmer',back(150,560,1.1),.3,{k:'jvfruit'});w(0,'woman',back(220,580,1.0),.7,maid);w(0,'officialw',back(300,600,.6),.2,blue('jvbi'));w(0,'guard',back(304,604,1.1),.205,sol);w(0,'merchant',back(20,420,1.2),.8,{k:'jvsup'});w(0,'studentw',back(8,260,.8),.6,poet);
    for(const[k,d,q,o]of[['squatter',96,3.2,{k:'jvfruit'}],['granny',99,3.3,{k:'jvfruit'}],['peddler',246,3.0,{k:'jvsup'}],['elder',352,-3.0,{k:'jvold'}],['squatwife',470,3.1,{k:'jvfruit'}]]){const[x,z]=r(d,q),[u,v]=r(d,0);X(x,z,Math.atan2(u-x,v-z),k,o)}}
}
