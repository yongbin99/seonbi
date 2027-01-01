// The offices inside Changdeokgung about 1800 and the people in them: librarians of the king, royal secretaries and their scribes, physicians, ministers, eunuchs, palace women, seamstresses, cooks, chair bearers, guards.
import {Palace} from './palace.js';
import {ROBE,JADE,NAVY} from './folk.js';
import {LOC,openings} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,at,of,plan,onLane,inPlot,box,full,oldNg,YARD} from './naegak.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],R2=[3.7,3.2],LV=[3.9,3.3];
const EXT={gbj:[13.6,11.6,.9],swj:[12.9,7.6,.4],imw:[8.9,5.1],dyj:[4.6,3],sjw:[9.4,4.4],sgw:[3.7,2.9],gyg:[3.7,2.9],csr:[4.9,2.9],gdh:[1.1,1.1],gds:[1.1,1.1],chb:[2.6,.4],smt:[7,6.9,.5],spr:[1.9,1.4,.5],gmh:[3.3,1.9],dbm:[3.3,1.9],pna:[11.5,11.5],pnb:[6.5,4.5],
  gto:[2.6,3.3],wel:[2.5,2.5],ogg:[2,1.7],prv:[1.9,1.6],ra:R1,rb:R1,rc:R2,rh:[2.6,3],rf:[.7,2.9],wep:R2,arm:[4.9,.5],flg:[3.7,.3],wod:[2.7,.6],sgh:[7.9,4.3],bbh:[11.1,5.3],jeh:[9.8,4.6],pil:R2,arc:R1,hrb:[3.7,2.9],drh:[3.1,.7],boi:[3,1.4],cl3:[4.4,2.5],hbd:[3.8,3],nca:[7.6,3.7],ntb:[1.4,.5],chh:[1.4,1.8],
  smh:[5,4.1],oeh:[7.1,6.7],lou:LV,lob:LV,loc:LV,lof:[.8,3.3],gw:[.2,2.3],dsc:[7.5,4.1],sta:R1,jip:[11,8,2.5],hgb:[6.6,3.3],hg3b:[5.2,3.3],pgate:[1.9,1.1],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5],iaw:[3.4,2.3],vsl:[2,1,.4],gmx:[2.3,1.1,1],jig:[.6,.7],jrs:[3.3,.8]};
export class Cgk extends Palace{
  constructor(...a){super(...a);this.file='cgk';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    const T=[],t=L=>L.forEach(([a,b,k,s])=>{const[x,z]=at('g',a,b);T.push([x,z,k,s])}); // 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    // the old fir of the library, willows on the stream, garden trees in the yards
    t([[-142.4,43.4,1,1.95],[-127.6,-3.4,0,1.1],[-129.6,57.6,6,.8],[-145,18,6,.8],[-120.6,70,4,1.15],[-108.4,92,4,1.1],[-103.6,118,4,1.15],[-127,84,2,1.2],[-144,84,0,1.1],[-148,72,1,1],[-87,142,4,1.2],[-76,186,0,1.1],[-122,132,2,1],[-106.4,146,2,.95],[-103,54,5,1.05],[-87.4,80.6,6,.8],[-102,11.6,6,.85],[-79,45,7,.9],[-80,14,0,.9],[-37.4,23.6,0,.85],[-64,23,6,.8],
      [-97.6,-46,0,1.05],[-60.4,-46,1,1],[-97,-29,0,.95],[-61,-11,8,.8],[-51,-4,0,.85],[-36.6,-23.6,0,.9],[-85,-62,0,1.2],[-93,-70,1,1.15],[-78,-74,0,1.1],[-46,-64,2,1.2],[-42,-44,1,1.05],[-44,-34,0,.95],[-100,-78,1,1.2],[-51,-76,0,1.15],[-100.6,-90,6,.9],[-83,-105.6,6,.85],[-81,-92,4,.95],[-52,-86.6,6,.85],[-48,-156.6,0,1.1],[-75,-157.6,1,1.05],[-40,-112,0,1]]);
    t([[-4,-99,6,.85],[38,-99,6,.85],[2,-108,0,.95],[32,-122,0,.9],[-28.6,-70,6,.8],[-5,-81,0,.9],[-5,-51,6,.8],[-28,-50,0,.85],[6.6,-27,6,.8],[38.8,-27.4,0,.9],[20,-57,0,.85],[63,-54,2,1.05],[56,-66,6,.85],[67,-78,6,.85],[36.8,49,0,.8],[50.6,27,0,.9],[82,57,2,.9],[92.6,25,0,.9],[111.6,25,6,.8],[119,25,6,.8],[54.6,67,0,.8],[82,83.4,6,.8],[126,52.6,6,.85],[112,82.6,2,1],[97,52.6,0,.85],[44,16.6,0,.8],[74,15.4,1,.85],
      [-48,121,2,1.05],[-17,169.6,0,1],[-56,168.6,0,1],[-37.6,140,6,.8],[-52,178,1,1.1],[5,143,2,1],[22,119,0,.85],[40,120,0,1.1],[52,114,1,1.1],[62,104,0,1.05],[74,103,2,1],[30,112,6,.8],[-66,128,1,1.15],[-73,140,0,1.1],[-64,160,2,1.1],[-20,186,0,1]]);
    t([[139,52,6,.9],[161,51.6,0,.9],[166,76,0,1.1],[140,78,1,1.05],[176,72,0,1.1],[190,64,1,1.1],[196,84,0,1.1],[118,72,2,1.15],[112,92,0,1],[138,88,6,.85],[162,88,6,.85],[224,163,2,1.2],[222,190,0,1.15],[246,162,1,1.05],[190,160,4,1.1],[189,195,4,1.15],[218,195.6,4,1.1],[206,161.6,6,.9],[252,189.6,0,.9],[266,190,6,.85],[267,174,2,.9],[232,201,1,1.1],[246,204,0,1.1],[215,212,0,1.15],[202,214,1,1.1],[228,220,0,1.05]]);
    let sd=1801;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},free=(x,z,e)=>!inPlot(x,z,e)&&!onLane(x,z,1.5)&&!T.some(q=>Math.hypot(q[0]-x,q[1]-z)<4.4),busy=(x,z,e)=>this.sites.some(S=>S.e&&Math.hypot(S.x-x,S.z-z)<Math.hypot(S.e[0],S.e[1])*.8+e);
    for(let u=112;u<200;u+=6.6)for(let v=112;v<198;v+=6.6){const[x,z]=at('g',u+(R()-.5)*2.4,v+(R()-.5)*2.4),[a,b]=of(x,z);if(a<90+(b-114)*.335+5||b>205||onLane(x,z,1.5)||busy(x,z,1)||R()<.12||T.some(q=>Math.hypot(q[0]-x,q[1]-z)<4.4))continue;T.push([x,z,v>176?(R()<.5?0:1):6,v>176?.95+R()*.3:.72+R()*.34])} // plum, apricot and peach, pines to the south
    for(let u=-106;u<92;u+=8.5)for(let v=-226;v<-158;v+=8.5){const[x,z]=at('g',u+(R()-.5)*6,v+(R()-.5)*6);if(R()<.3||!free(x,z,3))continue;T.push([x,z,R()<.72?(R()<.5?0:1):3,.95+R()*.45])} // the pine hill behind
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.clear(/^(이문원|검서청|예문관|선원전|양지당)$/,at('g',20,20),260)}
  gone(o){return !o.wall&&!o.br&&oldNg(o)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const f=inPlot(x,z,-.2);return!!f&&f!=='f'&&f!=='S'}
  garden(x,z){const f=inPlot(x,z,-.2);return f==='f'||f==='S'?2:0}
  near(p){const[u,v]=of(p.x,p.z);return Math.hypot(Math.max(0,-150-u,u-284),Math.max(0,-160-v,v-200))}
  nr(S,N){return/^(w\d+|pgate|r.|ogg|wel|arm|ntb|chh|gdh|gds|prv|lof|gw|wod|spr)$/.test(S.k)?N*.55:/^(jig|jrs|vsl|gmx|drh|boi|chb)$/.test(S.k)?N*.5:/^(gbj|swj|jip|bbh|imw)$/.test(S.k)?N*1.0:/^(lou|lob|loc|pil|hrb|arc|wep|sta|gyg|sgw|hgb|hg3b)$/.test(S.k)?N*.62:N*.8}
  set(v){super.set(v);if(!this.ready)return;openings('cgk',v);this.flora?.addGarden(this,v)}
  at(f,a,b){return at(f||'g',a,b)}
  of(f,x,z){return FR[f||'g'].of(x,z)}
  stand(F){let n=2609;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(k,a,b,yaw,dy)=>{const[x,z]=at('g',a,b);X(x,z,FR.g.r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(k,L,t,dy)=>F.walker(this,k,L.map(q=>at('g',...q)),t,{dy}),many=L=>L.forEach(q=>c(...q));
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),nain={a:JADE,b:NAVY,k:'cgnain'},sang={a:[.25,.42,.30],b:NAVY,k:'cgsang'},maid={a:[.95,.95,.92],b:[.11,.26,.55],k:'cgmaid'},eun={k:'cgeun'},sol={k:'cgsol'},scr={k:'cgscr'},load={k:'cgload'};
    // ---- gates and the first court
    for(const[k,o]of[['gmh',0],['dbm',0]])for(const s of[1,-1])g(by(k)[0],'guard',s*2.6,2.6,0,sol);many([['guard',-134,126,E,sol],['guard',-134,131,E,sol],['warder',-136,139,E,{k:'cgwi'}],['guard',-134.6,153,E,sol],['official',-106.4,141.4,-E,blue('cgsu')],['student',-107.4,159.2,1.5,scr],['guard',-124,118.6,.4,sol],['porter',-128.6,146,-1,{k:'cgchair'}],['porter',-129,151.4,-1.4,{k:'cgchair'}]]);
    w('officialw',[[-150,108],[-136,112],[-119,121.6],[-112,112],[-100,102.6],[-80,99],[-77,88],[-77,56],[-77,88],[-80,99],[-100,104],[-112,113.6],[-119,123],[-136,113.6]],.1,green('cghak'));w('officialw',[[-117,148],[-118,128],[-124,112],[-133,92],[-138,76],[-138.2,64],[-138.2,57],[-138,66],[-136.8,78],[-131.6,93],[-122,113],[-116,128],[-115,148]],.5,blue('cggak'));w('woman',[[-32,-20.8],[1,-21.6],[1,-54],[1,-86],[2.2,-86],[2.2,-54],[2.4,-20.8]],.2,maid);
    // ---- the library
    const I=by('imw')[0];g(I,'reader',5.6,-.1,0,{k:'cggeo'});g(I,'reader',-5.6,-.1,0,{k:'cggeo2'});g(I,'student',2.9,.5,-E,{k:'cggeo2'});g(I,'official',-1.2,2.6,.3,blue('cggak'));g(I,'official',.4,2.7,-.6,green('cggak2'));g(I,'servant',-5.2,7,PI,{k:'cgserv'});g(by('smh','i')[0],'reader',1.4,.2,0,{k:'cggeo'});g(by('dyj')[0],'eunuch',-2.2,3.9,.2,eun);g(by('dyj')[0],'official',1.4,-.2,1.2,blue('cggak'));
    many([['student',-140.6,46.6,2.2,{k:'cggeo2'}],['student',-139.4,45.4,-1,{k:'cggeo'}],['servant',-143,10.6,1.2,{k:'cgserv'}],['porter',-143.6,52,-E,load]]);w('servant',[[-143.8,55],[-143.6,38],[-137,35],[-129.4,35.4],[-128.6,12],[-135.4,10],[-129.4,13],[-130.4,35],[-142.4,37]],.3,{k:'cgserv'});
    // ---- Okdang and the pharmacy
    const O_=by('sgh','o')[0];g(O_,'reader',-5.4,-.4,0,{k:'cghak'});g(O_,'official',1.2,2.1,.2,green('cghak'));g(O_,'student',-1.4,2.1,2.4,scr);c('servant',-98.6,77.6,1,{k:'cgserv'});
    const J=by('jeh')[0];g(J,'merchant',-.9,1.6,1.1,{k:'cgdoc'});g(J,'merchant',1.1,1.7,-1,{k:'cgdoc2'});g(J,'uinyeo',-3.2,5.6,.2,{k:'cguin'});g(J,'official',4.2,5.8,-.3,red('cgjejo'));const B=by('boi');g(B[0],'squatter',-1.0,2.1,PI,{k:'cgboil'});g(B[1],'uinyeo',.8,2.3,PI,{k:'cguin'});g(by('drh','m')[0],'uinyeo',-1.2,1.5,PI,{k:'cguin'});g(by('drh','m')[2],'woman',.8,1.5,PI,maid);g(by('pil')[0],'servant',-.6,4.2,PI,{k:'cgboil'});g(by('hrb')[0],'servant',.8,4.2,PI,{k:'cgboil'});
    w('uinyeo',[[-95,39],[-95,30],[-83,30.6],[-81.4,20],[-81.6,31],[-88,39.4]],.2,{k:'cguin'});
    // ---- drafters, the portrait hall, the dressing hall
    g(by('nca','y')[0],'reader',0,-.4,0,{k:'cgye'});g(by('nca','y')[0],'student',-2.6,5.2,.5,scr);c('official',-54,36,2,blue('cgye'));
    const S_=by('swj')[0];g(S_,'eunuch',-3.9,9.9,.2,{k:'cgkeep'});g(S_,'eunuch',3.9,9.9,-.2,{k:'cgkeep'});g(S_,'guard',-9,12,0,sol);c('servant',-90,-17,1.4,{k:'cgsweep'});g(by('dsc','j')[0],'eunuch',-2,5.6,.3,eun);g(by('dsc','j')[0],'eunuch',2.6,5.8,-.5,eun);
    // ---- the dowagers
    const G=by('gbj')[0];g(G,'courtlady',-2.2,8.2,.3,sang);g(G,'courtlady',2.0,8.6,-.4,nain);g(G,'courtlady',4.4,7.6,-1.6,nain);g(G,'eunuch',-4.6,13.6,.4,eun);g(G,'eunuch',4.4,13.8,-.3,eun);g(by('pnb')[0],'lady',7.6,1,-E,nain);g(by('pnb')[0],'courtlady',7.8,2.4,-1.9,nain);many([['watergirl',-51.6,-92.8,1.2,maid],['woman',-45.6,-100.4,2,maid],['woman',-58,-106,.8,maid],['guard',-73.4,-81.6,0,sol],['guard',-68.6,-81.6,0,sol]]);
    w('courtlady',[[-71,-87],[-71,-106],[-62,-108],[-50,-108],[-49,-120],[-51,-107],[-62,-106.4],[-69.6,-104]],.4,nain);
    const Z=by('jip')[0];g(Z,'courtlady',-2.6,11.6,.3,sang);g(Z,'courtlady',2.2,11.8,-.3,nain);g(Z,'eunuch',6,12,-.2,eun);many([['watergirl',31,-104.4,.7,maid],['courtlady',-3,-122,1.4,nain],['courtlady',-3.2,-120.8,1.8,nain],['woman',40,-112,-1.2,maid]]);w('woman',[[17,-96],[17,-106],[2,-114],[-4,-130],[1,-113],[18.6,-104.6]],.6,maid);
    // ---- the women of the palace
    many([['courtlady',-16,-64.6,.3,sang],['courtlady',-14.8,-64.4,-.5,nain],['watergirl',-12,-61.8,1.4,maid],['courtlady',-15,-35,.3,nain],['lady',24,-39.6,.2,sang],['courtlady',21.6,-39.4,.5,nain],['watergirl',29.4,-32.4,.8,maid],['porter',25.4,-35,2.2,{k:'cgchair'}],['woman',13.6,-78.6,2.8,{k:'cgjar'}],['woman',20.4,-73.4,1,maid],['squatwife',30.8,-73.4,-2,{k:'cgjar'}],['watergirl',34.4,-74,1.4,maid],['watergirl',59.4,-63.4,.8,maid],['squatwife',62.6,-59.6,-2.2,maid],['woman',60,-74.4,PI,nain],['courtlady',62.4,-70,-.8,nain],['girl',64,-69,2.2,{k:'cgsaeng'}],['girl',56.6,-60,1.3,{k:'cgsaeng'}]]);w('courtlady',[[60,-90.6],[44,-91],[18,-90.4],[-10,-89.4],[-40,-87.6],[-10,-87.6],[18,-88.4],[44,-89.4]],.3,sang);w('courtlady',[[60,-90.6],[44,-91],[18,-90.4],[-10,-89.4],[-40,-87.6],[-10,-87.6],[18,-88.4],[44,-89.4]],.32,nain);
    // ---- the secretariat: papers go in and out
    const H=by('sjw')[0];g(H,'councillor',.9,-2.0,0,{k:'cgsec'});g(H,'councillor',-.9,-2.0,0,{k:'cgsec2'});g(H,'councillor',2.7,-1.1,-E,{k:'cgsec3'});g(H,'councillor',-2.7,-1.1,E,{k:'cgsec3'});g(H,'reader',5.1,1.05,PI,{k:'cgju'});g(H,'reader',-5.1,1.05,PI,{k:'cgju2'});g(H,'official',1.4,2.2,2.6,green('cgju'));g(H,'student',-3.2,5.6,2.9,scr);g(by('arc','h')[0],'student',0,4,PI,scr);many([['student',60,54.4,1,scr],['official',70.6,52,-.7,blue('cgsec3')],['student',69.4,52.6,2.2,scr]]);
    w('runner',[[57,18.6],[75,19],[75,23],[86.6,22],[87,48],[87,86],[76,92],[68,91],[68,86],[69.4,92.6],[88.4,90],[88.4,48],[88,20.6],[72,18]],.15,scr);w('officialw',[[66,58],[66,62],[84,62.2],[87,64],[87,90],[70,91],[50,91.6],[70,93.4],[88,91.6],[88.6,62],[67,60.8]],.6,red('cgsec'));
    // ---- officers of the royal orders, censors, ministers, eunuchs
    g(by('cl3','x')[0],'official',1,4,.3,{a:ROBE.red,g:1,k:'cgsd'});c('guard',39.8,38,1.6,sol);const D_=by('sgh','c')[0];g(D_,'official',0,-.6,0,green('cgcen'));g(D_,'official',2.6,2.1,-.8,blue('cgcen'));
    const M=by('bbh')[0];g(M,'councillor',0,-2.2,0,{k:'cgmin'});g(M,'councillor',-1.5,-2.0,.2,{k:'cgmin2'});g(M,'councillor',1.5,-2.0,-.2,{k:'cgmin3'});g(M,'official',-2.6,2.3,.3,red('cgmin3'));g(M,'student',3,2.4,-.4,scr);many([['porter',56,80.6,.6,{k:'cgchair'}],['porter',59.4,81,-.5,{k:'cgchair'}],['servant',62,82.6,.4,{k:'cgserv'}],['eunuch',122.6,39,.3,eun],['eunuch',125.4,38.6,-.6,{k:'cgeun2'}],['eunuch',127.4,41.6,2.6,eun]]);g(by('smh','e')[0],'eunuch',1.4,.2,0,{k:'cgeun2'});
    // ---- kitchens
    const K=by('oeh')[0];g(K,'hand',-1.6,8.2,PI,{k:'cgcook'});g(K,'hand',2,8.4,PI,{k:'cgcook'});many([['woman',115.4,64,1.6,maid],['squatwife',112.6,71.6,.6,{k:'cgban'}],['squatwife',110.4,71,-.5,{k:'cgban'}],['porter',112.6,77,2.6,load],['servant',103.6,77.8,.2,{k:'cgban'}],['official',98.8,73.6,1.2,green('cgsaong')],['student',99.8,74.8,-2,scr],['boy',119.6,74,-1.4,{k:'cgsweep'}]]);w('porter',[[109,90],[109,84],[108,79],[99,76],[98.6,64],[98.8,77],[107.4,80.4],[110.4,90]],.3,load);w('woman',[[116,66.4],[107,72],[99.6,69],[99,58],[100,70.4],[108,73.6],[116,69]],.7,maid);
    // ---- clothing, chairs
    const U_=by('sgw');g(U_[0],'squatwife',-.95,.95,PI-.3,{k:'cgsew'});g(U_[0],'squatwife',1.1,.75,-2.4,{k:'cgsew2'});g(U_[1],'squatwife',-.95,.95,PI-.3,{k:'cgsew2'});g(U_[1],'woman',2.4,4,PI,{k:'cgsew'});g(by('nca','u')[0],'official',1.6,5.4,-.3,blue('cgsang2'));many([['servant',-49,147,-E,{k:'cgtail'}],['woman',-33,161,PI,{k:'cgsew2'}],['elder',-47.6,135,-1.4,{k:'cgtail'}],['woman',-35,165,.4,{k:'cgsew'}],['porter',-1,131.6,PI,{k:'cgchair'}],['porter',17,131.4,PI,{k:'cgchair'}],['porter',7,133.6,.4,{k:'cgchair'}],['squatter',11.4,139,-.6,{k:'cgchair'}]]);
    w('woman',[[-36,178],[-36,170],[-39.4,160],[-50,159.6],[-50.4,149],[-37,148.4],[-38,160],[-34.6,170]],.5,{k:'cgsew'});w('officialw',[[-35,186],[-38,180.6],[-62,175],[-69,152],[-75,126],[-80,110],[-73.6,126],[-67.6,151],[-60,174],[-37,178.6]],.2,green('cgsaong'));
    // ---- plant house, orchard, the way to the eastern palace
    g(by('csr')[0],'servant',-1.4,4.6,2.6,{k:'cggard'});g(by('csr')[0],'eunuch',1.4,5.2,-2.6,eun);many([['servant',146,61,.6,{k:'cggard'}],['guard',141.2,102.6,PI,sol],['guard',185.2,102.6,PI,sol],['watergirl',149.6,150.8,-2.4,maid],['servant',164,144,1.2,{k:'cggard'}],['girl',153,133,2.2,{k:'cgsaeng'}],['squatter',171.6,160.4,0,{k:'cggard'}],['guard',202.2,95.4,-E,sol],['guard',202.2,100.6,-E,sol],['guard',206,95.4,E,sol]]);
    w('courtlady',[[196,97],[170,96.4],[131,94],[131,72],[132,52],[133.2,72],[133,92.6],[170,94.8],[196,95.4]],.1,nain);w('eunuch',[[90,91],[130,93.6],[168,95.4],[198,96.4],[168,98.6],[130,96.6],[90,93.4]],.5,{k:'cgeun2'});
    // ---- the ruins of the old Crown Prince's court
    const V=by('smt')[0];g(V,'elder',-1.2,8.6,2.9,{k:'cgold'});g(V,'student',.2,9.0,-2.8,{k:'cgtut'});many([['official',249,170.6,.9,green('cgtut')],['guard',248.4,178.6,-E,sol],['servant',213,193.6,2.6,{k:'cgsweep'}],['lady',192,190.6,1.2,nain]]);g(by('smh','C')[0],'reader',1.4,.2,0,{k:'cgtut'});g(by('cl3','C')[0],'guard',1,4,.2,{k:'cggye'});
  }
}
