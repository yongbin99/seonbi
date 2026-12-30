// The street of ministries before Gyeongbokgung about 1800: eleven government offices, and the officials, clerks, soldiers and petitioners in them.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {openings,LOC} from './garden.js';
import {OFF,IDS,to,of,which,inZone,plan} from './offices.js';
const PI=Math.PI;
const EXT={ra:[3.8,2.7],rb:[3.8,2.7],rc:[3.8,2.7],rd:[3.8,2.7],re:[3.8,2.7],rg:[3.8,3],rh:[2.5,2.7],rf:[.7,2.7],gta:[3.4,4.8],dna:[10.1,6],dnb:[11.2,6.7],nca:[7.6,3.7],ncb:[6,3.1],dji:[4.8,4,1.3],pdq:[7,6.5],ysg:[4.8,4.2],plt:null,drn:null,brs:null,hit:null,ntb:[1.4,.5],scr:[1.4,1],chh:[1.4,1.8,0],jst:[1,.8],jal:[1.4,1.3,.7],arm:[3.8,.5],ldg:[2.6,.8],tim:[3.8,1],wla:[5,.6],wlb:[2.5,.6],ogg:[1.8,1.5],wel:[2.4,2.4],jar:[3.6,2.6]};
export class Yuk extends Palace{
  constructor(...a){super(...a);this.file='yuk';this.trees=[]}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;this.pv=[];await this.build(EXT,'U_');
    for(const S of this.sites){if(S.P.tilt)for(const g of[...S.near,S.far,S.cast])if(g){g.rotation.set(0,S.r,S.P.tilt,'YXZ');g.updateMatrixWorld(true)}if(/^(drn|plt|brs)$/.test(S.k)){S.cr=0;S.near.forEach(g=>g.children.forEach(m=>m.castShadow=false))}}
    // old trees in the courts: zelkova, scholar tree and pine; willows by the ponds; a few shrubs in the quiet corners
    this.trees=[['ui',-31,18,2,1.15],['ui',33,37,2,.95],['ui',-14,88,0,.9],['ui',6,87,1,.8],['ui',39,90,0,.85],['ui',-38,62,1,.75],['ij',-24,14,2,1.05],['ij',25,84,0,.8],['ij',-33,60,1,.7],['hs',27,13,2,1.1],['hs',-28,62,2,.8],['ho',-30,11,2,.9],['ho',-11.5,66,4,.75],['ho',12,64,4,.7],['ho',30,12,2,.8],['gr',-26,13,0,.95],['gr',25,14,1,.9],['gr',16,60,0,.85],['gr',-29,45,2,.9],
      ['ye',26,14,2,1.1],['ye',-31,86,0,.85],['ye',-32,58,1,.75],['jc',-27,13,2,1.0],['jc',-28,60,0,.8],['jc',18,87,2,.8],['sh',-22,15,2,1.15],['sh',21,87,1,.7],['bj',28,14,2,1.05],['bj',-32,62,0,.75],['hj',-11,80,4,.75],['hj',10.5,71,4,.7],['hj',-31,62,2,.9],['hj',29,13,2,.85],['gj',-25,13,2,.95],['gj',-30,62,1,.75],['gj',14,86,0,.75],['ij',-15,33,6,1],['ye',15,34,6,.95],['bj',-14,34,6,.95],['jc',-22,40,6,.9],['sh',-22,58,6,.9],['gr',-12,27,6,1],['gr',-29.5,31,9,1.2],['ij',14,62,9,1.3],['ij',16,63.6,10,1.1],['ye',-14,63,10,1.2],['ye',-16,64,9,1.2],['ho',-9.5,68,9,1.1],['ho',9.6,53.4,10,1.1],['hj',-9.6,84.6,9,1.2],['hj',9.7,84,10,1.2],['hj',13,75,9,1],['gj',22,64,6,1],['ui',-12,68,9,1.2],['ui',14,67,6,1],['ui',12,69,10,1.1],['jc',-10,66,9,1.1],['gr',12,58,10,1.2],['gr',14,57,9,1.1]].map(([k,s,v,t,sc],i)=>{const[x,z]=to(k,s,v);return[x,terrainH(x,z)-.06,z,t,sc,(i*.618034)%1]});
    this.clear(/^(?!x)x/,[-540,-355],330)}
  gone(o){return!!o.b?.cp&&IDS.has(o.b.cp)}
  zone(x,z,e){return inZone(x,z,e)}
  inside(x,z){return this.on&&inZone(x,z,0)}
  bare(x,z){return!!which(x,z,1)}
  garden(x,z){return which(x,z,1)?2:0}
  near(p){return Math.max(0,Math.hypot(Math.max(0,Math.abs(p.x+540)-130),Math.max(0,Math.abs(p.z+355)-270)))}
  nr(S,N){return/^dn/.test(S.k)?N*1.2:/^(r[a-h]|wl)/.test(S.k)?N*.75:S.k==='drn'||S.k==='plt'?N*.8:N}
  set(v){super.set(v);if(!this.ready)return;openings('yuk',v);this.flora?.addGarden(this,v)}
  at(k,s,v){return to(k,s,v)}
  stand(F){let n=3;const B=PI,L=-PI/2,R=PI/2;const c=(kind,k,s,v,yaw,dy)=>{const[a,b]=to(k,s,v);F.A.push([kind,a,null,b,OFF[k][4]+yaw,(++n*.6180339)%1,this,dy])};
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},mus={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    // two soldiers at each gate, a servant in the yard, a woman at the kitchen; the chief of the office on the hall, clerks before it
    let i=0;for(const k in OFF){const[,,b,,,,,m,hv]=OFF[k],e=(i%3-1)*.12,q=k==='ho'?1:0;i++;
      c('guard',k,-1.75,-1.15,e);c('guard',k,1.75,-1.15,-e);if(k!=='jc'&&k!=='gr')c('guard',k,2.3,m-3.1,e);
      if(k!=='ui'){c('official',k,q?.15:.2,hv-(q?3.7:.4),e,red);c('official',k,q?-2.6:k==='ij'?2.5:-2.5,hv-(q?1.7:1.2),k==='ij'?-1.1:1.1,blue)}
      c('servant',k,(i%2?1:-1)*(b/2-13),15+i%4,(i%2?-1:1)*1.4);c('lady',k,b/2-(k==='ho'?15.6:12.5),hv+(k==='ho'?7:5.5),1.5+e,mus);if(i%2)c('official',k,(i%4<2&&k!=='gr'?-1:1)*(b/2-12.6),q?m+10:hv-13,(i%4<2&&k!=='gr'?1:-1)*1.2,green)}
    // City Hall: people waiting their turn. Justice: petitioners by the stones, the writer of petitions, a crowd at the notice board
    for(const[s,v,y,q]of[[-4.5,30.5,B,'buyer'],[-5.8,31,B+.2,'servant'],[-7,30.4,B-.2,'elder']])c(q,'hs',s,v,y);c('buyer','hs',-8.2,-2.6,B+.3);c('elder','hs',-9.6,-2.8,B);c('servant','hs',-10.6,-2.5,B-.3);
    c('merchant','hs',-15.4,-1.35,0);c('buyer','hs',-15.6,-3.1,B);c('merchant','hj',-15.9,-1.35,0);c('lady','hj',-16.4,-3.1,B+.2);c('elder','hj',-9.2,-2.8,B);c('buyer','hj',-10.4,-2.6,B-.3);
    c('buyer','hj',-10.6,15.6,-1.4);c('guard','hj',22,16.4,R);c('guard','hj',5.2,42,.1);c('servant','hj',2.1,42.6,B);c('guard','bj',-21,16.6,.6);c('guard','bj',-4.2,42,0);c('guard','bj',4.2,42,0);
    c('porter','ho',-28.6,54.6,-2.2);c('servant','ho',-30.4,53,1.9);c('official','ho',-29.4,51.4,2.6,green);c('servant','gj',17,14.4,.6);c('buyer','gj',20.8,15,-.8);c('elder','gr',-1.9,43.6,1.3);c('elder','gr',2,43.6,-1.3);c('elder','ui',-8,52,.7);c('official','ui',-7,51,-2.4,red);
    const w=(kind,p,t,dy)=>F.walker(this,kind,p.map(([k,s,v])=>k?to(k,s,v):[s,v]),t,{dy}),lane=(x,z0,z1,g=1.5)=>[[0,x,z0],[0,x+.4,(z0+z1)/2],[0,x,z1],[0,x+g,z1],[0,x+g+.3,(z0+z1)/2],[0,x+g,z0]];
    // the avenue: officials on their way to work, runners, porters, ladies, children
    const a=lane(-541,-608,-96,4.5),b=lane(-524,-590,-110),d=lane(-556,-600,-120),e=lane(-532,-400,-70,-3),f=lane(-549,-330,-66,3);
    w('officialw',a,.03,red);w('porter',a,.036);w('officialw',a,.2,blue);w('yangban',a,.33);w('porter',a,.47);w('officialw',a,.62,green);w('yangban',a,.78);w('woman',a,.9);
    w('porter',b,.1);w('yangban',b,.27);w('yangban',b,.277);w('woman',b,.45);w('officialw',b,.6,blue);w('boy',b,.74);w('porter',b,.88);w('porter',d,.05);w('officialw',d,.19,red);w('woman',d,.36);w('yangban',d,.52);w('officialw',d,.66,green);w('porter',d,.8);w('yangban',d,.93);
    w('yangban',e,.12);w('porter',e,.4);w('woman',e,.7);w('boy',f,.2);w('boy',f,.206);w('porter',f,.5);w('yangban',f,.8);
    // in and out of the gates
    const inn=(k,x=1)=>{const m=OFF[k][7],h=OFF[k][8]-(k==='ho'?10:9);return[[k,.7*x,-9],[k,.7*x,-2],[k,.7*x,8],[k,.45*x,m-4],[k,.45*x,m+4],[k,.8*x,h],[k,-.8*x,h],[k,-.45*x,m+4],[k,-.45*x,m-4],[k,-.7*x,8],[k,-.7*x,-2],[k,-.7*x,-9]]};
    [['ij','officialw',green],['hs','yangban'],['ho','porter'],['ho','officialw',blue],['ye','officialw',red],['bj','officialw',blue],['hj','yangban'],['hj','woman'],['gj','porter'],['gr','yangban'],['jc','officialw',red],['sh','officialw',blue]].forEach(([k,q,dy],i)=>w(q,inn(k,i%2?1:-1),(i*.37)%1,dy))}
}
