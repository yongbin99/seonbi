// Changuigung in early summer 1800 and the people in it: keepers of the shrine, eunuchs on guard, the king's inspectors in the men's quarters, cooks and water carriers.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {LOC} from './garden.js';
import {terrainH} from './core.js';
import {F as FR,px,at,plan,onLane,inPlot,green,box,full} from './changui.js';
const PI=Math.PI,E=PI/2,R1=[3.7,2.9],LV=[3.8,3.3];
const EXT={hmj:[12.2,8.6,1.4],ysh:[5.8,3.8],ymd:[4.4,2.7],jbk:[7.2,6,1],usm:[5.2,4.2],esh:[5.2,4.2],yan:[2.3,2.1],ihj:[6.3,5.6,2],iaw:[3.4,2.3],smd:[4.9,3],skp:[4.4,2.9],pnd:[2.6,3.2],gsm:[3.7,1.8],gmx:[2.3,1.1,1],vsl:[2,1,.4],wod:[2.7,.6],crt:[1,2.2],
  gto:[2.6,3.3],ogg:[2,1.7],ra:R1,rb:R1,rc:[3.7,3.2],rh:[2.6,3],rf:[.7,2.9],sta:R1,w10:[5.1,.7],w5:[2.6,.7],w2:[1.3,.7],wel:[2.5,2.5],prv:[1.9,1.6],lou:LV,lob:LV,loc:LV,lof:[.8,3.3],smh:[5,4.1],rks:[3.7,3.2],bsp:[.8,.8],hwg:[7.8,1.9,-1.8],dol:[2.9,.8],jrs:[3.3,.8],stk:[2.2,1.3],jig:[.6,.7]};
const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
export class Cug extends Palace{
  constructor(...a){super(...a);this.file='cug';this.trees=[]}
  async load(...a){if(this.ready||this.busy)return;try{await this.all.guards()}catch(e){console.error(e)}return super.load(...a)}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,full);this.pv=[];
    // in pixels of the palace drawing. 0, 1 pines, 2 zelkova, 3 oak, 4 willow, 5 ginkgo, 6 fruit trees, 7 jujube, 8 juniper
    const T=[[46,104,0,1.05],[206,112,1,.95],[130,98,0,.9],[36,220,8,.9],[262,90,1,1.0],[530,92,0,1.05],[300,92,0,.95],[548,206,8,.85],[272,190,6,.85],
      [604,82,0,1.1],[668,120,1,1.05],[736,78,0,1.15],[800,140,3,1.0],[866,84,1,1.1],[934,128,0,1.05],[990,78,3,1.05],[992,176,6,.9],[612,178,6,.85],[760,172,6,.9],[886,176,2,.95],[700,188,7,.85],
      [270,300,6,.9],[262,352,7,.85],[316,294,6,.8],[268,512,2,1.1],[262,742,6,.9],[366,672,4,.85],[470,690,6,.85],[504,724,8,.85],[700,402,6,.8],[984,300,0,1.0],[986,420,1,1.0],[980,530,0,1.05],[30,430,6,.85],[128,498,6,.9],
      [690,752,2,1.0],[800,742,7,.9],[992,860,0,1.05],[930,930,1,1.0],[998,1010,3,1.0],[920,1096,0,1.0],[190,742,2,1.05],[660,900,2,1.3],[820,960,5,1.05],[846,1100,2,1.05],[90,1120,2,1.1],[260,1200,7,.9],[330,1180,6,.85],[700,1240,2,1.0],[828,1300,0,.95],[556,1000,2,1.1],[480,1180,7,.9],[610,1060,6,.9],[744,1130,7,.95],[720,1010,6,.85],[860,990,0,1.0],[190,1000,6,.9],[230,1120,2,1.0],[300,1290,0,.95],[60,1240,1,1.0],[392,1230,6,.85],[780,1300,7,.9],[690,1100,6,.8]].map(([x,y,k,s])=>[...px(x,y),k,s]);
    this.trees=T.map(([x,z,k,s],i)=>[x,terrainH(x,z)-.05,z,k,s,(i*.618034)%1]);
    this.hs=this.city.hd.filter(h=>box(h[0],h[1])&&(inPlot(h[0],h[1],HR[h[3]]*.42-.4)||onLane(h[0],h[1],HR[h[3]]*.36)));
    this.clear(/^(창의궁|의소묘)/,[FR.x,FR.z],110)}
  gone(o){if(o.lq===20)return true;if(o.dam||o.wall||o.br)return false;return!!inPlot(o.x,o.z,1.6)}
  zone(x,z,e){return!!inPlot(x,z,e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){return!!inPlot(x,z,.4)&&!green(x,z)}
  garden(x,z){return this.bare(x,z)?2:0}
  near(p){return Math.max(0,Math.hypot(p.x-FR.x,p.z-FR.z)-88)}
  nr(S,N){return/^(hmj|jbk|bsp)$/.test(S.k)?N*1.05:/^(w\d+|r.|sta|lo.|ogg|gto|prv|wel|hwg|dol|rks)$/.test(S.k)?N*.6:/^(stk|jig|jrs|pnd)$/.test(S.k)?N*.5:N*.85}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?{col:[],fl:[],segs:null,lights:[],spots:[],spot:[]}:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(x,y){return px(x,y)}
  stand(F){let n=911;const X=(x,z,yaw,k,dy)=>F.A.push([k,x,null,z,yaw,(++n*.6180339)%1,this,dy]),c=(k,x,y,yaw,dy)=>{const[u,v]=px(x,y);X(u,v,FR.r+yaw,k,dy)},by=(k,f)=>this.sites.filter(S=>S.k===k&&(!f||S.P?.pl===f)),s=(k,f,i=0)=>by(k,f)[i],g=(S,k,a,b,yaw,dy)=>S&&X(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,k,dy),w=(k,L,t,dy)=>F.walker(this,k,L.map(q=>px(...q)),t,{dy});
    const red=k=>({a:ROBE.red,g:0,k}),blue=k=>({a:ROBE.blue,g:1,k}),green=k=>({a:ROBE.green,g:1,k}),man=k=>({k}),maid=k=>({a:[.96,.95,.90],b:[.60,.68,.72],k}),eu='eunuch';
    // ---- the gate: two guards, the sedan chair men wait, a petitioner
    c('guard',516,1352,0,man('cuguard'));c('guard',578,1352,0,man('cuguard'));c('warder',560,1300,-.5,man('cugate'));c('commoner',612,1356,-2.4,man('cuask'));c('hand',676,1268,-1.2,man('cuhand'));c('servant',682,1284,-2.0,man('cuhand'));c('squatter',616,1282,1.4,man('cuhand'));c('squatwife',702,792,2.8,maid('cucook'));c('servant',628,1236,-2.0,maid('cuwell'));c('hand',690,922,.4,man('cuhand'));c('elder',674,918,-.6,man('cuold'));
    c('servant',360,1080,.9,man('cusweep'));c('porter',520,1100,-.3,man('cuport'));c('official',282,898,.1,green('curite'));c('servant',262,904,-.4,man('curite2'));g(s('skp','o'),eu,-1.2,3.6,.2,man('cuguarde'));g(s('skp','o'),eu,1.5,.2,-.3,man('cuguarde2'));
    // ---- western shrine: the keepers, one official bows out
    const M=s('usm');g(M,eu,-1.8,4.9,.2,man('cushrine'));g(M,'official',1.4,5.2,PI-.3,green('curite'));c('servant',184,246,-.8,man('cusweep'));c('elder',58,556,E,man('cukeep'));g(s('skp','w'),'reader',1.6,.2,0,man('cukeep'));c('servant',118,500,2.2,man('cukeep2'));c('student',226,330,2.6,man('cupine'));
    // ---- eastern shrine: nobody comes here any more but the man with the broom
    c('servant',428,186,.7,man('cusweep2'));
    // ---- men's quarters: the king's inspectors with list and tape in front of Jangbogak, the eunuch who unlocks; the bookroom; two at the pond
    const J=s('jbk');g(J,eu,-3.9,7.6,.5,man('cukey'));g(J,'officialw',1.6,8.4,PI,blue('cuinsp'));g(J,'student',2.9,8.7,PI+.3,man('cuclerk'));g(J,'hand',4.7,7.6,-2.6,man('cuthatch'));g(J,'hand',5.3,8.6,-2.3,man('cuthatch'));
    const Y=s('ysh');g(Y,eu,1.0,4.4,.2,man('cuyang'));g(s('ihj'),'councillor',-1.2,.1,0,red('cuguest'));g(s('ihj'),'student',1.2,.4,-.3,man('cuclerk'));g(s('iaw'),'yangban',1.4,-.1,0,man('cupond'));c('elder',346,636,-E,man('cupond2'));c('servant',388,520,.4,man('cusweep'));
    // ---- inner quarters: no lady lives here now. Court women keep the rooms aired
    const H=s('hmj');g(H,'courtlady',-1.6,4.7,.1,man('culady'));g(H,'courtlady',5.2,.2,0,man('culady2'));c('courtlady',690,450,-.4,man('culady'));c('servant',650,470,1.9,maid('cumaid'));g(s('smd','i'),'courtlady',-1.2,.2,0,man('culady2'));
    const K=s('rks','i');g(K,'woman',.4,4.2,PI,maid('cucook'));c('watergirl',834,436,-.8,maid('cuwell'));c('squatwife',862,436,-E,maid('cucook'));c('granny',812,372,.5,maid('cujar'));c('porter',884,396,.9,man('cuport'));
    // ---- service court: the food for the shrine
    g(s('smh','s'),eu,1.4,.2,0,man('cufood'));g(s('smh','s'),'servant',-2,4.9,PI,man('cufood2'));g(s('rks','s'),'woman',-.6,4.2,PI,maid('cubrew'));g(s('rks','s',1),'hand',1.2,4.4,PI,man('cubrew2'));c('watergirl',636,724,-.7,maid('cuwell'));c('servant',760,710,1.4,man('cufood2'));
    // ---- on the move
    w('servant',[[540,1290],[542,960],[546,850],[546,800],[544,700],[542,620],[544,760],[548,900],[500,1180]],.1,man('cufood2'));w('warder',[[120,690],[120,900],[200,1180],[420,1200],[560,1200],[780,1230],[780,900],[600,940],[400,925],[330,935],[216,930],[200,700]],.5,man('cugate'));w(eu,[[384,770],[372,690],[384,500],[390,450],[400,500],[380,640],[360,790]],.2,man('cukey'));w('woman',[[690,690],[780,684],[866,684],[770,702],[690,730],[640,736]],.6,maid('cuwell'));w('courtlady',[[610,470],[700,480],[750,420],[700,400],[640,404]],.3,man('culady'))}
}
