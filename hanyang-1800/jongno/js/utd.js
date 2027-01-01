// The valleys under Inwangsan about 1800 and the people in them: the Kim family and their guests in Cheongpunggye, the poets of Songseogwon on their broad rock, a proof-reader at home, schoolboys, washers, those who come to see the gorge and to pick apricots.
import {Palace} from './palace.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,plan,onLane,inPlot,box,full,deck,MAIN} from './utdae.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9];
const EXT={tgj:[2.9,2.9],cpg:[5.6,4.3],pds:[2.9,11.7,-2],tgs:[4,1.8],nys:[3.9,3.3],hsd:[4.7,3.6],dmr:[3.3,1.8,-1.4],bsr:[11.4,4.3,-2.3],ssw:[6.1,2.8],iie:[4.5,2.5],grk:[14.3,8.4,-2],chw:[6.5,3.4],okr:[5.6,2.3,-2],grg:[6.5,4.9],sga:[8.1,4.4,-2.7],sgb:[8.3,4,-2.3],sgf:[10.7,6.7,-1.3],prd:[11.2,4,-1.9],pic:[2.5,1.9],apb:[1.8,1.1,.3],
  ta:[5.1,2.5,-2.3],tb:[2.6,2.5,-2.3],tc:[1.3,2.5,-2.3],tst:[2.1,2.6,2.3],jrs:[3.3,.8],mwl:[2.5,.5],mws:[1.3,.5],sgt:[1.1,.5],jig:[.6,.7],stk:[2.2,1.3],psn:[1.2,.9],pny:[.6,1.1],rka:[4.3,3.1,1],rkb:[4.4,2.9,1.4],skd:[8.6,2.5,3],pnd:[2.6,3.2],
  gto:[2.6,3.3],ogg:[2,1.7],ra:R1,rb:R1,rc:[3.7,3.2],rh:[2.6,3],rf:[.7,2.9],w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wel:[2.5,2.5],prv:[1.9,1.6]};
const RAD=[['c',4,-6,46],['s',0,22,40],['o',0,0,18],['i',0,3,15],['w',-10,0,76],['p',0,0,18],['q',0,0,26]]; // middle and rough radius of each site
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Utd extends Palace{
  constructor(...a){super(...a);this.file='utd';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=f?at(f,a,b):[a,b];T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    // Cheongpunggye: the giant fir and the zelkova before the study, two pines on the terrace beside it, three behind, old trees round the pavilion, willows outside the wall
    t('c',[[10.6,5.4,0,1.8],[10,-7.4,2,1.25],[21.6,-8.4,1,1.2],[15.4,-7.2,0,1.15],[30.4,-5,1,1.25],[31,1,0,1.3],[30.2,7.4,1,1.2],[-17,-6.4,0,1.5],[-16.8,6.4,1,1.35],[-7.4,-10,0,1.4],[-19.6,-15,1,1.4],[-9,41,4,1.15],[1.6,42,4,1.2],[-16.6,40.6,4,1.1],[13,40.4,4,1.05],[-15.6,11,8,.9],[3,24.6,2,1.05],[21,31.4,7,.9],[-3.6,20,6,.85],[8.6,-36,0,1.25],[-4.4,-35.4,1,1.2],[20,-26.5,1,1.15],[26,-34,0,1.3],[11.4,-47,1,1.25],[-17,-41,0,1.3],[-15,-29,1,1.25],[24,-20,0,1.3],[9.6,-52,0,1.3],[-20,-50,1,1.3]]);
    t('s',[[-12.6,13.6,0,1.1],[12.8,12.6,2,1.1],[-12.5,27,1,1.3],[13.2,28.6,0,1.35],[5.4,32.6,1,1.25],[-4.4,33,0,1.2],[-16.6,47,1,1.25],[17.4,49,0,1.3],[20,38,1,1.2],[-20,20,0,1.2],[-12.4,-7.4,7,.9],[12.6,-8,6,.9],[-6.4,11,6,.95],[7.6,-2.6,7,.85],[-13.4,5,6,.9]]);
    t('o',[[-6,-5,0,1.25],[6.2,-5.4,1,1.2],[-10,-6,3,1.15],[13,-4.4,0,1.15],[-20,-4,1,1.2],[1,-8,0,1.3],[14,3.4,4,1.05]]);t('i',[[-6.8,2.2,7,.85],[7,-3,6,.85],[-11.6,14,2,1.15],[3,14.2,4,1.1],[-3.6,9.6,6,.8]]);
    t('p',[[-13,4,6,1],[13,1,6,1.05],[-9,-8,0,1.1],[2,-9.4,1,1.2],[9,-8.6,0,1.15],[-14.6,10,6,.95],[4.6,11,6,.9],[14.6,10.4,6,1]]);
    let sd=97;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},hs=this.city.hd.filter(h=>h[0]>-1880&&h[0]<-1255&&h[1]>-1990&&h[1]<-830),free=(x,z,e)=>!inPlot(x,z,1.5)&&!onLane(x,z,1.5)&&!this.city.land.wet(x,z)&&(this.city.land.water(x,z)??99)>6&&!hs.some(h=>Math.hypot(h[0]-x,h[1]-z)<HR[h[3]]*.62+e)&&!T.some(q=>Math.abs(q[0]-x)<3.6&&Math.abs(q[1]-z)<3.6);
    const grove=(x0,z0,x1,z1,d,lack,pick,s0,s1,plot)=>{for(let x=x0;x<x1;x+=d)for(let z=z0;z<z1;z+=d){const u=x+(R()-.5)*d*.8,v=z+(R()-.5)*d*.8,w=R(),c=R();if(w<lack||!(plot&&inPlot(u,v)===plot?!onLane(u,v,1.5)&&!this.sites.some(S=>Math.hypot(S.x-u,S.z-v)<3.4):free(u,v,1)))continue;T.push([u,v,pick(c),s0+R()*(s1-s0)])}},pine=c=>c<.46?0:c<.9?1:3,wood=c=>c<.3?0:c<.55?1:3,apr=c=>c<.95?6:7;
    grove(-1476,-1700,-1372,-1612,7,.16,apr,.8,1.15,'q');grove(-1478,-1002,-1402,-862,8.4,.3,apr,.75,1.05);grove(-1560,-990,-1492,-850,9,.45,apr,.8,1.05); // the apricots of Sesimdae and round Pirundae
    grove(-1470,-1826,-1404,-1786,7.4,.2,pine,1,1.35);grove(-1560,-1920,-1470,-1900,8,.2,pine,1,1.35);grove(-1560,-1828,-1476,-1796,8,.2,pine,1,1.35); // pines round Cheongpunggye, on the hill across its stream too
    grove(-1850,-1420,-1690,-1362,8.6,.3,wood,.95,1.3);grove(-1800,-1342,-1690,-1290,8.6,.3,wood,.95,1.3);grove(-1560,-1560,-1480,-1500,9,.35,wood,.95,1.25);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^(청풍지각|늠연사|청휘각)/,[-1440,-1660],300)}
  gone(o){if(o.lq===21)return true;if(o.br)return!!o.br.ut;if(o.dam||o.wall)return false;return box(o.x,o.z)&&!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)||deck(x,z)!==null}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,.4);if(f==='c'){const[a,b]=FR.c.of(x,z);return b>13||b>-11&&a>-17&&a<6&&Math.abs(a+4)>2||Math.abs(a-2)<5&&b<-24&&b>-37}if(f==='s'){const[,b]=FR.s.of(x,z);return b<21||b>42&&b<52}if(f==='i')return true;if(f==='p'){const[,b]=FR.p.of(x,z);return b>1}return false}
  garden(x,z){const f=inPlot(x,z,.4);return f&&f!=='q'?2:0}
  near(p){let d=1e9;for(const[f,a,b,R]of RAD){const[x,z]=at(f,a,b);d=Math.min(d,Math.hypot(p.x-x,p.z-z)-R)}if(p.x>-1700&&p.x<-1390&&p.z>-1480&&p.z<-1200)d=Math.min(d,50);return Math.max(0,d)}
  nr(S,N){return/^(cpg|tgj|bsr|grk|ssw|grg)$/.test(S.k)?N*1.05:/^(w\d+|r.|ogg|gto|prv|wel|mwl|mws|sgt|t[abc]|tst)$/.test(S.k)?N*.6:/^(jig|psn|pny|stk|jrs|apb)$/.test(S.k)?N*.5:N*.8}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  of(f,x,z){return FR[f].of(x,z)}
  stand(F){let n=1013;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,f?L.map(q=>at(f,...q)):L,t,{dy}),s=(k,f)=>by(k,f)[0];
    const maid={a:[.96,.95,.90],b:[.58,.66,.62],k:'utmaid'},kid={k:'utkid'},po=i=>({k:'utpoet'+(i||'')}),serv={k:'utserv'};
    // ---- Cheongpunggye: the head of the house and two guests in the old pavilion, one who plays, one at the brush, a tea fire
    const P=s('tgj');g(P,'merchant',-.75,-.6,.5,{k:'utkim'});g(P,'merchant',.75,-.62,-.5,{k:'utguest'});g(P,'reader',-.72,.6,1.2,{k:'utguest'});c('c','boy',-9.4,-1.8,-E,{k:'utboy'});c('c','girl',-8.6,6.2,1.2,kid);
    g(s('tgs'),'reader',-.1,-.48,0,{k:'utgeum'});g(s('tgs'),'merchant',-1.9,.4,.9,{k:'utguest2'});const C=s('cpg');g(C,'merchant',-2.9,-.2,1.6,{k:'utgo'});g(C,'merchant',-1.7,-.2,-1.5,{k:'utgo'});g(C,'reader',2.6,-1.72,0,{k:'utread'});g(C,'servant',-.5,1.6,-.3,serv);
    for(const[k,a,b,r,o]of[['commoner',-7.4,38.8,.2,{k:'utgate'}],['porter',-12.6,17.8,1.4,{k:'utsedan'}],['porter',-11.2,18.6,-1.9,{k:'utsedan'}],['hand',-12.6,25.6,-E,{k:'utstab'}],['woman',14.2,26.4,1.3,maid],['squatwife',17.6,26.2,-.4,maid],['squatwife',8.8,25.8,E,{k:'utjang',a:[.93,.90,.82]}],['granny',20,18.6,-E,{k:'utold'}],['boy',16,20.4,2.2,kid],['girl',17.3,20.8,-2.2,kid],['elder',3.4,20,.3,{k:'utsteward'}],['servant',1.8,20.9,1.8,serv],['hand',-1.4,-14.6,.4,{k:'utpond'}]])c('c',k,a,b,r,o);
    // the three steps, the shrine, the letters on the cliff, the small hermitage
    const H=s('hsd');g(H,'student',-1.6,-1.9,.1,{k:'uthoe'});g(H,'yangban',.3,-1.7,-.3,{k:'uthoe'});c('c','yangban',2,-24.2,PI,{k:'utsin'});c('c','student',.2,-23.6,PI-.1,{k:'utsin'});c('c','elder',7.6,-22.8,2.7,{k:'utmyeong'});c('c','yangban',-5,-41,PI-.1,{k:'utcliff'});c('c','student',-7.4,-41.6,PI+.2,{k:'utcliff'});c('c','boy',-3.2,-41.8,2.9,kid);
    const I=by('iie','c')[0];c('c','commoner',20.4,-36.6,.4,{a:[.55,.55,.53],b:[.62,.61,.58],k:'utmonk'});c('c','granny',15.6,-36.4,PI-.3,{k:'utpray'});g(I,'reader',-2.2,-.85,0,{a:[.55,.55,.53],b:[.62,.61,.58],k:'utmonk'});
    // ---- Songseogwon: the poets on the broad rock. Thirteen belonged to the club in 1786; a boy grinds ink, another minds the wine
    const G=s('grk'),on=(k,a,b,r,o)=>{const[x,z]=[G.x+a*G.c+b*G.sn,G.z-a*G.sn+b*G.c];X(x,z,G.r+r,k,o)};
    for(const[k,a,b,r,o]of[['reader',-2.9,-.75,.15,po()],['merchant',-1.9,-1.4,.3,po(2)],['merchant',-3.3,.3,1.2,po(3)],['reader',-.95,-.5,-1.3,po(2)],['merchant',.15,-1.0,.6,po()],['reader',.5,.35,PI-.2,po(3)],['merchant',2.3,-.3,-1.4,po(2)],['merchant',1.8,-1.15,-.5,{k:'utcheon'}],['reader',3.8,-1.15,.3,{k:'utgeum'}],['yangban',-5.2,-.2,1.3,po(3)],['student',-4.5,1.3,2.6,po()],['yangban',6.4,1.6,-.4,po(2)],['elder',7.5,2.1,-.7,po(3)],['boy',3.7,1.5,-2.4,{k:'utink'}],['boy',-.2,1.6,PI,{k:'utink'}]])on(k,a,b,r,o);
    // the school in the open hall, lessons by turns, the kitchen, the yard
    const S=s('ssw');for(let i=0;i<4;i++)for(let j=0;j<2;j++)if(i!==2||j)g(S,'reader',2.95+i*.37,-.97+j*1.05,0,{k:'utpupil'});g(S,'reader',1.15,.2,1.55,{k:'utmaster'});g(S,'woman',-3.9,.3,PI,maid);
    for(const[k,a,b,r,o]of[['boy',-3,9,.8,kid],['boy',-1.8,10,-2.2,kid],['boy',4,12.6,.3,kid],['squatwife',-8.1,-2.4,-E,{k:'utjang',a:[.93,.90,.82]}],['servant',9.2,8.6,1.9,serv],['granny',-6.2,3.4,.2,{k:'utold'}],['student',1.4,-13.2,PI,{k:'utlate'}]])c('s',k,a,b,r,o);
    // ---- Cheonghwigak and the name on the rock
    const O=s('chw');g(O,'merchant',-1.5,-.95,.2,{k:'utcheong'});g(O,'merchant',-.55,.55,-2.2,{k:'utcheong'});g(O,'reader',1.3,-.15,0,{k:'utread'});c('o','student',-13.6,3,PI-.2,{k:'utok'});c('o','boy',-15,3.4,PI,kid);
    // ---- Jang Hon reads proofs; his wife sews, a son at the well, a boy brings sheets from the printing office
    const J=by('iie','i')[0];g(J,'reader',-2.2,-.88,0,{k:'utjanghon'});g(J,'squatwife',.25,.1,.3,{k:'utwife'});c('i','runner',-5.4,6.6,2.4,{k:'utsheet'});c('i','student',3.4,8.6,1.6,{k:'utson'});c('i','girl',-.6,5.2,.4,kid);
    // ---- the gorge: visitors at the bridge, a painter with a pupil
    const q=(k,x,z,tx,tz,o)=>X(x,z,Math.atan2(tx-x,tz-z),k,o);q('yangban',-1699,-1342.6,-1706,-1331,{k:'utbridge'});q('elder',-1700.8,-1343.8,-1706,-1331,{k:'utbridge'});q('reader',-1716.5,-1318.5,-1712,-1330,{k:'utpaint'});q('boy',-1718,-1317.6,-1714,-1324,{k:'utink'});q('student',-1741,-1328.4,-1746,-1347,{k:'utsound'});q('yangban',-1763,-1339.8,-1768,-1352,{k:'utsound'});q('porter',-1690,-1349,-1676,-1343,{k:'utwood'});
    // ---- Pirundae: under the letters, an outing beside them, fruit pickers
    c('p','elder',-1.8,4.4,PI,{k:'utpir'});c('p','yangban',-.3,5,PI-.2,{k:'utpir'});c('p','boy',-3.2,5.2,2.8,kid);const V=by('pic');g(V[1],'merchant',-1,-.55,.4,{k:'utouting'});g(V[1],'merchant',.3,-.6,-.2,{k:'utouting'});g(V[1],'reader',1.1,-.5,0,{k:'utgeum'});g(V[1],'servant',-1.9,2.5,2.4,serv);
    // ---- Sesimdae: the harvest
    g(V[0],'squatwife',-.9,-.5,.3,{k:'utfam'});g(V[0],'squatwife',.4,-.5,-.3,{k:'utfam'});g(V[0],'girl',-.2,.75,PI,kid);g(V[0],'granny',1.5,.5,-1.3,{k:'utold'});by('apb').forEach((A,i)=>{g(A,'hand',-.1,1.55,PI,{k:'utapr'});g(A,i?'woman':'squatwife',1.55,1.1,-2.6,{...maid,k:'utapr'});g(A,'boy',-1.5,1.3,1.9,{k:'utapr'})});
    // ---- on the road up the valley
    const r=(d,e)=>{let l=0;for(let i=1;i<MAIN.length;i++){const[a,b]=MAIN[i-1],L=Math.hypot(MAIN[i][0]-a,MAIN[i][1]-b);if(l+L>=d||i===MAIN.length-1){const t=Math.min(1,(d-l)/L),u=(MAIN[i][0]-a)/L,v=(MAIN[i][1]-b)/L;return[a+u*L*t-v*e,b+v*L*t+u*e]}l+=L}},back=(d0,d1,e)=>{const L=[];for(let d=d0;d<d1;d+=12)L.push(r(d,e));for(let d=d1;d>d0;d-=12)L.push(r(d,-e));return L};
    w(0,'porter',back(6,300,.8),.1,{k:'utwood'});w(0,'yangban',back(30,330,.6),.5,{k:'utbridge'});w(0,'servant',back(34,334,.8),.506,serv);w(0,'woman',back(10,210,.9),.3,maid);w(0,'studentw',back(20,160,.7),.7,{k:'utlate'});w(0,'farmer',back(60,320,.9),.8,{k:'utapr'});
    w('c','servant',[[-4.4,31],[-7,22],[-5,18],[6,17],[12,22],[13,24],[6,18],[-5,19]],.2,serv);w('c','boy',[[-8.6,7],[-8.3,-3],[-7.6,-10.4],[-8.3,-3]],.6,kid);w('s','boy',[[-4,7],[4,8],[7,13],[0,17],[-5,13]],.4,kid);
    for(const[k,d,e,o]of[['squatter',62,2.9,{k:'utapr'}],['granny',65,3.0,{k:'utapr'}],['elder',196,-2.9,{k:'utold'}]]){const[x,z]=r(d,e),[u,v]=r(d,0);X(x,z,Math.atan2(u-x,v-z),k,o)}}
}
