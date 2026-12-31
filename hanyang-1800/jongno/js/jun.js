// Jungchon about 1800: the State Tribunal, the prison, the painters, the clinic, the musicians, the pagoda, an interpreter's house, the druggists, and the people in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC,openings} from './garden.js';
import {F as FR,at,plan,onLane,inPlot,inShop,oldJn} from './jungchon.js';
const PI=Math.PI,E=PI/2;
const EXT={hdg:[13.6,7.4,2.6],mgm:[4.2,2.3],jmn:[3.4,2.2],yjg:[3.2,3],bgd:[2.5,2.5],chu:[4.6,1.5],pnd:[5.5,4.8],cla:[3.7,2.9],gto:[2.1,3.1],cl3:[4.4,2.5],cl2:[3.2,2.5],rws:[13.4,13.4],jof:[4.9,3.2],sto:[10.1,4.6],clr:[3.7,2.9],mnt:[3.7,2.9],fra:[5,.8],nca:[7.7,3.9],cln:[9.8,4.4],hrb:[3.7,2.9],boi:[3,1.4],drh:[3.1,.7],sch:[6.1,3.4],hbd:[3.8,3],msk:[3.7,2.9],dna:[10.4,6.2],awn:[7.2,5.6],orc:[6.7,2],geg:[1.2,1.2],prh:[10.1,4.2],ins:[8.1,3.5],smg:[3.9,2.8],pgd:[2.5,2.5],ptp:[2.6,1.4],stl:[1.5,2.8],isr:[7.5,4],anl:[8,7.6,3.7],rks:[3.7,3.2],vgt:[3.9,3.1],wod:[2.7,.6],yak:[5.7,3.2],yk2:[5,2.6],ra:[3.7,2.9],rb:[3.7,2.9],rc:[3.7,3.2],rh:[2.6,2.9],rf:[.7,2.9],gw:[.2,2.2],ogg:[1.9,1.6],wel:[2.4,2.4],jng:[3.7,2.9],plt:[1,4],w10:[5,.6],w5:[2.5,.6],w2:[1.25,.6]};
export class Jun extends Palace{
  constructor(...a){super(...a);this.file='jun';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  async place(){this.pal=1;await this.build(EXT,'K_');
    this.pv=[];const pv=(k,f,R,t)=>{const[u,v]=at(f,0,0),S=this.site(u,terrainH(u,v),v,FR[f].r,['K_'+k],null,R,t,{});S.k='pave';S.gk='';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);S.f=f;this.pv.push(S)};
    pv('yu','u',42,'a');pv('yj','j',32,'c');pv('yd','d',30,'a');pv('yh','h',34,'c');pv('yg','g',48,'c');pv('yi','i',29,'d');
    // trees: great willows behind the tribunal and in its front court, as the pictures show; the rest is guessed
    const T=[],t=(f,L)=>L.forEach(([a,b,k,s])=>{const[x,z]=at(f,a,b);T.push([x,z,k,s])});
    t('u',[[-13,-23,4,1.15],[11.4,-24,4,1.05],[-9.4,-16.6,4,.9],[27,-15.4,4,.95],[-12,22.8,4,.95],[14,22.8,4,.9],[-27.4,9.4,2,1.05],[-28.2,20.4,0,.95],[20.6,1,2,.95],[-24.8,-14,6,.8]]);
    t('j',[[19,14.4,2,1],[-19,-15.4,2,1.05],[19.6,-7.6,6,.8]]);
    t('d',[[-13.6,17,4,.9],[8.8,2.4,6,.7],[-6.6,1.4,6,.7],[17.4,17,2,.95],[16.6,-7,6,.85],[13.6,-17,8,.7],[-9.4,-10.8,6,.75]]);
    t('h',[[-21.4,16,2,1],[14.4,6.8,6,.85],[21,3,6,.7],[20.6,-18.6,1,.95],[-20,-18.6,6,.9],[-1.2,-8.6,6,.7]]);
    t('g',[[-32,24,2,1.1],[32,23,2,1.05],[-33,-8,1,1],[33.4,-8,0,1],[-12.4,-19.6,6,.9],[33,-27,0,1.05],[-17.4,-21.6,6,.75],[17,-1.4,6,.8]]);
    t('w',[[-7,9,2,1.1],[9,-6,0,.95],[14.6,8,6,.8]]);
    t('i',[[2.4,14.6,0,.75],[-1.4,2.6,6,.65],[11.4,-1.6,3,.9],[16.6,-15.6,2,.95],[-17,-3.6,6,.7],[3.6,-16.6,6,.8]]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>h[0]>-140&&h[0]<640&&h[1]>-200&&h[1]<540&&(inPlot(h[0],h[1],HR[h[3]]*.5-.4)||inShop(h[0],h[1],HR[h[3]]*.56)||onLane(h[0],h[1],HR[h[3]]*.4)));
    this.clear(/^(의금부|전옥서|장악원|혜민서|도화서)/,[-31,-111],42)}
  gone(o){if(o.lq===10||oldJn(o))return true;if(o.dam||o.wall)return false;const f=inPlot(o.x,o.z,2.2);if(!f||o.br)return f==='w'&&!!o.name;return true}
  zone(x,z,e){return!!inPlot(x,z,e)||inShop(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){if(x<-130||x>625||z<-145||z>530)return false;if(inShop(x,z,1))return true;const f=inPlot(x,z,.4);if(!f)return false;if(f!=='w')return true;const[a,b]=FR.w.of(x,z);return Math.hypot(a,b)<6||Math.hypot(a-7,b-5)<3.6||Math.hypot(a-11.6,b-14)<3}
  garden(x,z){return this.bare(x,z)?2:0}
  near(p){let d=1e9;for(const f in FR)d=Math.min(d,Math.hypot(p.x-FR[f].x,p.z-FR[f].z)-(f==='g'?45:f==='w'?16:36));return Math.max(0,Math.min(d,Math.hypot(p.x-134,p.z-437)-60))}
  nr(S,N){return/^(w\d|r\w|ogg|wel|wod|vgt|plt|jng|smg|gto|fra|drh|boi|hbd|geg|ptp|stl|chu|bgd)$/.test(S.k)?N*(/^(r\w|gto|chu)$/.test(S.k)?.7:.55):S.k==='rws'?N*.7:/^(hdg|sto|cln|dna|anl|pgd|prh)$/.test(S.k)?N*1.05:/^cl/.test(S.k)?N*.65:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;openings('jun',v);this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(f,a,b){return at(f,a,b)}
  stand(F){let n=5;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(f,k,a,b,yaw,dy)=>{const[x,z]=at(f,a,b);X(x,z,FR[f].r+yaw,k,dy)},S_={},by=k=>S_[k]||(S_[k]=this.sites.filter(S=>S.k===k)),g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(f,k,L,t,dy)=>F.walker(this,k,L.map(q=>at(f,...q)),t,{dy});
    const najang={k:'jguard'},red={a:ROBE.red,g:0,k:'jjudge'},dosa={a:ROBE.blue,g:1,k:'jdosa'},green={a:ROBE.green,g:1,k:'jdosa'},held={k:'jheld'},jail={k:'jjail'},clerk={k:'jclerk'},paint={k:'jpaint'},pupil={a:[.86,.93,.90],k:'jpupil'},mount={k:'jmount'},doc={k:'jdoc'},uin={k:'juin'},girl={k:'juingirl'},sick={k:'jsick'},boil={k:'jboil'},mus={a:[.62,.10,.09],k:'jmus'},mast={k:'jmast'},dance={k:'jdance'},inter={a:[.80,.88,.95],k:'jinter'},guest={k:'jguest'},drug={k:'jdrug'},buy={k:'jbuy'},maid={a:[.96,.95,.90],b:[.62,.70,.74],k:'bmaid'},man={k:'bman'};
    // ---- the State Tribunal: a hearing before Hodugak, with three chief judges
    const H=by('hdg')[0];g(H,'councillor',0,-1.65,0,{k:'jjudge'});g(H,'councillor',-1.9,1.7,E,{k:'jjudge'});g(H,'councillor',1.9,1.7,-E,{k:'jjudge'});g(H,'official',-1.7,5.4,.2,dosa);g(H,'official',1.7,5.4,-.2,green);g(H,'reader',-5.6,-.35,E*.2,clerk);
    c('u','accused',0,3.6,PI,{k:'jaccused'});c('u','warder',-1.5,4.7,2.7,najang);c('u','warder',1.6,4.6,-2.7,najang);c('u','warder',-4.6,1.2,2.2,najang);c('u','warder',4.4,1.0,-2.2,najang);c('u','official',-3.4,6.8,2.7,dosa);c('u','clerk',3.2,3,-2.4,clerk);
    c('u','warder',-2.7,28,.1,najang);c('u','warder',2.7,28,-.1,najang);c('u','warder',2.9,14.2,PI,najang);c('u','warder',-2.9,14.2,PI,najang);
    const L=by('cla');g(L[1],'held',.2,-.4,0,held);g(L[5],'held',-.3,-.2,.5,held);g(L[6],'held',.3,-.6,-.4,held);g(L[9],'held',0,-.3,.2,held);c('u','warder',-14.6,5.6,-E,najang);c('u','warder',21.4,-2,E,najang);
    c('u','official',-6.4,-20.6,-E,green);c('u','official',-7.6,-21.8,.3,dosa);
    w('u','runner',[[-10,-1],[-13,6],[-12.6,13],[-6,14],[-5.4,11],[-11,8]],.1,najang);w('u','runner',[[12,1],[20.6,4],[21,12],[11,13.8],[8,7]],.5,najang);
    // ---- the prison
    c('j','warder',-2.6,22,0,jail);c('j','warder',2.6,22,.1,jail);c('j','warder',3.4,8,PI,jail);const J=by('jof')[0];g(J,'reader',0,-1.2,0,clerk);g(J,'servant',2.4,3.9,.4,jail);const C=by('cl3');g(C[0],'held',2.6,-.4,.2,held);g(C[0],'held',1.7,-.9,.9,held);g(C[1],'held',2.5,-.5,-.3,held);g(C[2],'held',2.6,-.2,0,held);g(C[3],'washer',2.5,-.7,0,{k:'jheldw'});g(by('cl2')[0],'washer',1.3,-.6,.3,{k:'jheldw'});
    c('j','lady',5.2,21.8,PI-.3,{k:'jkin'});c('j','girl',6.1,21.9,PI,null);c('j','woman',10.4,12.4,1.2,{k:'jkin'});w('j','runner',[[-12,14],[0,14],[14,13.4],[15.4,2],[14.4,13],[0,13],[-11,12.6]],.3,jail);
    // ---- the painters at work, the mounters, the colour grinders
    const P=by('sto')[0];for(const[x,z,a]of[[-7.7,1.35,PI],[-5.1,-.05,PI],[-1,1.35,PI],[.9,1.35,PI],[5,.45,PI],[7.7,1,PI]])g(P,'reader',x,z,a,(x*7|0)%2?paint:pupil);g(P,'official',-2.6,6,PI,{a:ROBE.green,g:1,k:'jpaintm'});g(P,'elder',1.6,6.4,2.8,paint);
    const M=by('mnt');g(M[0],'servant',.4,1.3,PI,mount);g(M[1],'servant',-.4,1.2,PI,mount);c('d','boy',4.4,7.2,2.4,{k:'jpupil'});c('d','servant',-4.6,7,1.9,mount);c('d','woman',-9.4,12,.4,maid);c('d','student',-13.2,1,.7,pupil);c('d','student',-12.2,1.8,-2.3,pupil);w('d','woman',[[-14,5],[-8,8.6],[0,8.4],[8,9.4],[0,9.6],[-8,10]],.2,maid);
    // ---- the clinic: patients on the open floor and in line, women with the women physicians, medicine on the stoves
    const K=by('cln')[0];g(K,'merchant',-1.5,-1.4,0,doc);g(K,'merchant',1.6,-1.4,0,doc);g(K,'reader',-1.5,.5,PI,sick);g(K,'washer',1.6,.5,PI,sick);g(K,'uinyeo',6.6,.9,-2.6,uin);g(K,'washer',5.2,1.0,E,sick);
    [[-3.4,6.1,'elder',sick],[-1.8,6.3,'mother',sick],[-.6,6.9,'servant',sick],[1.2,6.4,'granny',sick],[3.0,6.2,'uinyeo',uin],[3.6,7.4,'lady',sick],[-5,7.6,'squatter',sick],[5.4,7.9,'squatwife',sick]].forEach(([a,b,k,d],i)=>c('h',k,a,b,PI+.3*Math.sin(i*3),d));
    const B=by('boi')[0];g(B,'squatter',-1.7,2.1,PI,boil);g(B,'uinyeo',.8,2.3,PI,uin);g(by('drh')[0],'woman',-1.2,1.5,PI,girl);g(by('drh')[0],'uinyeo',1.4,1.5,PI,uin);const U=by('sch')[0];g(U,'uinyeo',.5,3.9,.4,uin);g(U,'girl',1.8,4.3,-2.2,girl);g(U,'girl',2.7,4.0,-1.8,girl);c('h','washer',-9.6,-10.4,1,girl);c('h','servant',16.4,3,-E,boil);c('h','servant',2.6,24.4,.4,sick);
    w('h','woman',[[0,16],[-7,13.4],[-12,13.6],[-14.6,8],[-8,8.4],[0,9]],.1,girl);w('h','porter',[[0,24.6],[0,16],[6,14.4],[14,13],[15,8],[6,8.6],[1.4,14]],.5,{k:'jherb'});
    // ---- the musicians: a rehearsal under the awning, dancers in the yard, practice in the long hall
    const O=by('orc')[0];for(let i=0;i<3;i++)g(O,'merchant',-2.2+i*2.2,-.75,0,mus);for(const s of[-1,1]){g(O,'eunuch',s*5.2,-.2,PI,mus);g(O,'reader',s*5.2,1.6,PI,mus);g(O,'reader',s*1.7,2.6,PI,mus)}
    for(const s of[-1,1])for(let i=0;i<4;i++)c('g','boy',s*(1.9+i*1.9),1.6+.5*Math.sin(i*2),0,dance);c('g','official',-9.4,12.4,E*.8,{a:ROBE.green,g:1,k:'jmast'});c('g','elder',9.6,13.4,-E,mast);g(by('geg')[0],'servant',0,1.9,PI,mus);
    const Z=by('prh')[0];for(let i=0;i<4;i++)g(Z,'reader',-7.75+i*1.75,-.18,0,mus);for(let i=0;i<3;i++)g(Z,'reader',1.6+i*1.3,.25,0,mus);g(Z,'elder',-2,5.4,PI,mast);c('g','servant',23.6,4,E,mus);c('g','lady',-13,-20.6,.4,{k:'jgirl'});c('g','servant',-2.8,31.6,.1,man);c('g','reader',-24,-14.4,0,mast);
    w('g','officialw',[[0,22],[0,18.6],[-10,16.6],[-14,10],[-15.6,0],[-14,8],[-8,18]],.2,{a:ROBE.green,g:1,k:'jmast'});w('g','porter',[[14,20],[20,14],[21,2],[16,-5],[19.6,4],[17,15]],.6,man);
    // ---- the pagoda among the houses
    c('w','yangban',-3.6,5.4,2.6,guest);c('w','elder',-2.4,6,-2.9,guest);c('w','boy',4.4,7.4,-2,null);c('w','girl',7.8,7.8,-2.8,null);c('w','boy',9.2,5.6,-1.4,null);c('w','student',10.2,18.2,2.8,{k:'jrub'});c('w','woman',-6.4,.6,1.2,null);
    // ---- an interpreter at home
    const I=by('isr')[0];g(I,'reader',-1.5,-1.4,0,inter);g(I,'reader',.4,-.5,-E,guest);g(I,'boy',4.4,5,PI,{k:'jison'});c('i','servant',5.4,13,PI,man);c('i','porter',9.4,9,-1.2,{k:'jload'});const A=by('anl')[0];g(A,'washer',-4.1,-1.5,0,{k:'bdame'});g(A,'lady',.6,1,-2.4,{a:[.86,.92,.55],b:[2.4,.38,.40],k:'bbride'});g(A,'lady',-3.6,7.2,-E,maid);c('i','washer',7.4,-12.6,1.8,maid);
    // ---- the druggists of Gurigae
    by('yak').forEach((S,i)=>{g(S,'merchant',-2.5,-1.25,0,drug);g(S,'buyer',-2.3+.4*i,4.1,PI+.2,buy);if(i%2)g(S,'lady',-.8,4.3,PI-.3,buy);else g(S,'servant',2,4,-.4,buy)});by('yk2').forEach((S,i)=>{g(S,'merchant',-3.2,-.9,0,drug);g(S,i%2?'elder':'mother',-2.8,3.5,PI,buy)})}
}
