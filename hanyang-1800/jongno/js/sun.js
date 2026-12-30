// Sungnyemun, the great south gate, and Chilpae, the market outside it, about 1800: the gate you can climb, the lotus pond, and the people who come to sell and buy.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {openings,LOC} from './garden.js';
import {GATE,POND,YARD,gt,gof,to,of,pt,pof,road,plan,taken,inMarket,inPond,byGate,yardY} from './nammun.js';
const PI=Math.PI,B=PI,L=-PI/2,R=PI/2,EMPTY={col:[],fl:[],segs:null,lights:[],spots:[],spot:[]};
const H_=[4.9,2.4],S_=[1.75,1.4],EXT={gat:[16,7],stp:[1.7,5.8,-5.8],wka:[2.3,1],wkb:[2.3,1],wkc:[2.3,1],gdh:[4.6,2.9],flg:[2,.3],pnl:[22.6,15.6],hsa:H_,hsb:H_,hsc:H_,hsd:H_,hse:H_,hst:[5.2,3,.5],hha:[4.7,2.4],hhb:[3.6,2.4],hhc:[4.6,2.4],wpo:[2.4,2.3],sta:S_,stb:S_,stc:S_,std:S_,ste:S_,stf:S_,stg:S_,sth:S_,drk:[2.9,.8],gsp:[1.6,.8],psn:[1.2,.9],ldd:[2.2,1],mwl:[2.5,.5],mws:[1.3,.5],sgt:[1.1,.5],stk:[2.2,1.3],oxa:[.9,1.4],oxb:[.9,1.4],pny:[.6,1.1],dga:[.3,.4],hns:[.8,.8],crt:[1,2.2],jig:[.6,.7],cut:[1,.5],ntb:[1.4,.5],jar:[3.6,2.6],wel:[2.4,2.4],ra:[3.8,2.9],rb:[3.8,2.9],rc:[3.8,3],rg:[3.8,3.2],rf:[.7,2.9]};
export class Sun extends Palace{
  constructor(...a){super(...a);this.file='sun';this.trees=[]}
  // the wall beside the gate follows the wall walk that is there already, one length after the other
  plan(){const P=plan(),W=this.city.ring;for(const s of[1,-1]){const Q=[];for(const w of W){const[a,b]=gof(w.x,w.z);if(!w.cut&&a*s>14&&a*s<75&&Math.abs(b)<30)Q.push(w)}Q.sort((p,q)=>s*(gof(p.x,p.z)[0]-gof(q.x,q.z)[0]));const D=[0];for(let i=1;i<Q.length;i++)D.push(D[i-1]+Math.hypot(Q[i].x-Q[i-1].x,Q[i].z-Q[i-1].z));
      const S=d=>{let i=0;while(i<Q.length-2&&D[i+1]<d)i++;const t=(d-D[i])/(D[i+1]-D[i]),m=(k)=>Q[i][k]+(Q[i+1][k]-Q[i][k])*t;return{x:m('x'),z:m('z'),y:m('walk'),r:Math.atan2(m('nx'),m('nz'))}};
      // where the wall turns outwards its face is longer than the walk, so the lengths move closer together
      for(let i=0,d=2.4;i<11&&d+2.2<D[D.length-1];i++){const q=S(d);P.push({k:['wka','wkb','wkc'][(i+(s>0?0:1))%3],x:q.x,z:q.z,r:q.r,y:q.y+.015,t:'a'});let e=S(d+4.42).r-q.r;e=Math.atan2(Math.sin(e),Math.cos(e));d+=4.42-Math.max(0,Math.min(1,e*s*2.75))}
      const q=S(2.6),[x,z]=[q.x-Math.sin(q.r)*1.62,q.z-Math.cos(q.r)*1.62];P.push({k:'stp',x,z,r:q.r,y:q.y+.01,t:'a'})}
    for(const p of P){if(p.y==='s')p.y=terrainH(p.x,p.z)+.02;[p.x,p.z]=LOC(p.x,p.z)}return P}
  async place(){this.pal=1;this.pv=[];await this.build(EXT,'N_');
    // things that stand on a slope lean with it, the way stalls and walls of clay do
    for(const S of this.sites){if(/^(mw|st[a-h]|gsp|drk|cut|crt|ox|pny|ldd|psn|jig)/.test(S.k)){const h=(a,b)=>terrainH(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c),e=S.e[0],u=Math.atan2(h(e,0)-h(-e,0),2*e);if(Math.abs(u)<.12)for(const g of[...S.near,S.far,S.cast])if(g){g.rotation.set(0,S.r,u,'YXZ');g.updateMatrixWorld(true)}}}
    // willows round the pond, old zelkovas in the market and before the gate, a few trees in the yards
    this.trees=[...[[-25,-13,1],[-25.4,4,.85],[-13,-18,.95],[4,-18.4,1.1],[17,-18,.9],[25,-9,1.05],[25.6,8,.9],[14,18.6,.95],[-4,18.4,1.05],[-19,18.6,.9]].map(([a,b,s])=>[...pt(a,b),4,s]),...[[-34,-27,2,1.1],[6.2,31.6,0,.75],[43,-25,2,.9],[44,27,1,.8],[92,-38,2,1],[78,27,2,.95],[112,27,1,.75],[146,24,2,1.05],[-1,30,1,.7],[-30,30,2,.85],[100,-28,0,.8],[138,-24,1,.8],[34,-34,1,.7],[4,-35,0,.75],[127,35.5,1,.75],[86,35,0,.7]].map(([s,v,t,q])=>[...to(s,v),t,q]),...[[-20,24,2,1.15],[17,34,2,.95]].map(([a,b,t,q])=>[...gt(a,b),t,q])].map(([x,z,t,s],i)=>[x,terrainH(x,z)-.06,z,t,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>Math.abs(h[0]+800)<230&&Math.abs(h[1]-1140)<130&&taken(h[0],h[1],HR[h[3]]));
    this.clear(/^숭례문$/,[-800,1140],230)}
  gone(o){return!!o.mk&&(inMarket(o.x,o.z,8)||byGate(o.x,o.z,40))}
  zone(x,z,e){return inMarket(x,z,e)||inPond(x,z,8+e)||byGate(x,z,4+e)||(()=>{const[s,v]=of(x,z);return s>-112-e&&s<0&&Math.abs(v)<18+e})()}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){const[s,v]=of(x,z);if(s>-34&&s<158&&Math.abs(v)<17||s>-112&&s<0&&Math.abs(v)<14)return true;const[p,q]=pof(x,z);if(Math.abs(p)<23.6&&Math.abs(q)<16.6)return true;const[a,b]=gof(x,z);if(Math.abs(a)<21&&b>-15&&b<44)return true;for(const S of this.sites||[])if(S.e&&/^(hh|stk|jar|wel|mw|drk|gdh|r[a-g]$|wk|stp)/.test(S.k)){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){const[s,v]=of(x,z);return s>-34&&s<158&&Math.abs(v)<39||s>-112&&s<0&&Math.abs(v)<14||inPond(x,z,3)||byGate(x,z,8)?2:0}
  near(p){const[s,v]=of(p.x,p.z);return Math.hypot(Math.max(0,-118-s,s-158),Math.max(0,Math.abs(v)-60))}
  nr(S,N){return S.k==='gat'?N*1.7:/^(h[sh]|r[a-g]$|gdh|wpo|pnl)/.test(S.k)?N*.8:/^(wk|stp|mw)/.test(S.k)?N*.8:N*.62}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?EMPTY:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.backing(v,q=>q.wk&&!q.op&&Math.hypot(q.x+677,q.z-1116)<500);openings('sun',v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(k,a,b){return(k==='g'?gt:k==='p'?pt:to)(a,b)}
  stand(F){let n=5;const E=(x,z,yaw,kind,dy,y)=>F.A.push([kind,x,y??null,z,yaw,(++n*.6180339)%1,this,dy]),m=(kind,s,v,yaw,dy)=>{const[x,z]=to(s,v);E(x,z,road(s).r+yaw,kind,dy)},g=(kind,a,b,yaw,dy,y)=>{const[x,z]=gt(a,b);E(x,z,GATE.r+yaw,kind,dy,y)},p=(kind,a,b,yaw,dy)=>{const[x,z]=pt(a,b);E(x,z,POND.r+yaw,kind,dy)};
    const blue={a:ROBE.blue,g:1,k:'officialB'},red={a:ROBE.red,g:0,k:'officialR'},maid={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'},T=GATE.y+7.32,U=GATE.y+13.34;
    // the watch: at the arch, on the wall and in the pavilion
    g('guard',-3.7,7.6,0);g('guard',3.7,7.6,0);g('guard',-3.6,-7.4,B);g('guard',3.6,-7.4,B);g('guard',-12.9,-14.2,R);g('official',-11.4,-16.8,1.2,blue);
    g('guard',-13.2,3.9,.2,null,GATE.y+7);g('guard',13.2,4.1,-.2,null,GATE.y+7);g('official',-1.2,1.1,.1,red,T);g('guard',3.4,2.2,0,null,T);g('guard',1.8,2.1,-.1,null,U);
    // sellers behind their stalls and in the shops, buyers in front of them, taken from where the stalls stand
    let i=0;for(const S of this.sites){const q=(kind,a,b,yaw,dy)=>E(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,kind,dy),t=((++i*.618)%1-.5)*.5;
      if(/^st[a-h]$/.test(S.k)){q(S.k==='sth'||S.k==='stg'||i%3===0?'lady':'merchant',.35+t,-1.05,t*.4,S.k==='stg'?maid:null);if(i%4)q(['buyer','elder','buyer','lady','servant'][i%5],-.5+t,1.95,B+t);if(i%5===1)q('buyer',.75,2.05,B-.2)}
      else if(/^hs[a-e]$/.test(S.k)){q('merchant',-.6+t,-1.05,t*.5);if(i%3)q(i%2?'buyer':'servant',1.1+t,2.9,B+t)}
      else if(S.k==='hst'){q('lady',0,-1.15,.1);q('buyer',2.9,3.3,-2.2);q('elder',1.2,3.4,2.1)}
      else if(S.k==='wpo'){q('guard',-1.4,2.75,.1);q('guard',.6,.2,.3)}
      else if(S.k==='cut')q('merchant',-.1,-.75,0);else if(S.k==='drk'&&i%2)q('lady',.8,1.5,B);else if(/^ox|^pny/.test(S.k))q('porter',1.15,1.0,-1.9)}
    // the wholesaler and the agents who count his bales, women at the wells, people at the notice boards and by the pond
    const y=(kind,x,z,yaw,dy)=>m(kind,YARD.s-x,YARD.v-z,yaw,dy);y('official',-1.6,-6.4,.4,{a:[.93,.93,.9],k:'officialB'});y('buyer',-.4,-5.4,-2.4);y('elder',1.0,-6.4,-1.2);y('porter',-3.2,-3.6,2.7);y('servant',2.6,.2,-2.2);
    m('lady',27.6,24.4,-.6,maid);m('lady',24.8,-30.2,.4);m('lady',13.6,28.2,2.6);m('lady',86,28.2,.5,maid);m('buyer',11.9,6.6,.1+0*B);m('elder',10.6,6.7,-.1);g('buyer',-13.2,15.1,B);g('elder',-14.6,15.2,B+.2);g('servant',-12,15,B-.3);
    p('elder',-6,17.4,B);p('official',-4.6,17.6,B+.3,blue);p('lady',9,-16.9,0);p('lady',10.2,-17,-.2,maid);p('elder',24.2,2,-1.5);
    let n0;const w=(kind,pts,t,dy)=>F.walker(this,kind,pts,t,{dy,low:pts===n0}),V=(s,v)=>to(s,v);
    // along the market street, up one side and down the other; the long round goes through the arch
    const run=(s0,s1,v)=>{const q=[];for(let s=s0;s<=s1;s+=12)q.push(V(s,v+.5*Math.sin(s*.11)));for(let s=s1;s>=s0;s-=12)q.push(V(s,-v+.5*Math.sin(s*.13+1)));return q},a=run(-28,152,1.4),b=run(-20,100,2.6),c=run(40,150,2.3);
    [['porter',.02],['yangban',.09],['woman',.15],['porter',.21],['porter',.225],['boy',.3],['woman',.37],['yangban',.44],['porter',.5],['officialw',.57,blue],['woman',.63],['porter',.7],['yangban',.76],['boy',.82],['porter',.88],['woman',.95]].forEach(([k,t,d])=>w(k,a,t,d));
    [['woman',.05],['porter',.16],['yangban',.31],['boy',.45],['boy',.455],['porter',.6],['woman',.74],['yangban',.9]].forEach(([k,t])=>w(k,b,t));[['porter',.1],['woman',.33],['yangban',.55],['porter',.8]].forEach(([k,t])=>w(k,c,t));
    n0=[gt(-1.1,-26),gt(-1.2,-13),gt(-1.2,-4),gt(-1.2,5),gt(-1.4,14),gt(-2,30),gt(-6,46),V(-104,1.6),V(-85,1.6),V(-60,1.5),V(-36,1.4),V(-36,-1.6),V(-60,-1.6),V(-85,-1.7),V(-100,-2.4),gt(-1,46),gt(2.4,30),gt(1.6,14),gt(1.2,5),gt(1.2,-4),gt(1.2,-13),gt(1.4,-26)];
    [['porter',.03],['officialw',.11,red],['porter',.18],['yangban',.27],['woman',.36],['porter',.43],['porter',.44],['yangban',.55],['woman',.64],['porter',.73],['boy',.8],['yangban',.88],['porter',.95]].forEach(([k,t,d])=>w(k,n0,t,d))}
}
