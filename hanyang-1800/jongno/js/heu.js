// Heunginjimun, the great east gate, with the water gates south of it, and Ihyeon, the market of the eastern city, about 1800.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {GATE,OG,IG,MK,JN,OU,HY,HILLS,P_,O_,plan,taken,bastion,inMarket,inYard,byGate,byWater,onHill,onLane,onWay,inOng} from './dongmun.js';
const PI=Math.PI,B=PI,L=-PI/2,R=PI/2,EMPTY={col:[],fl:[],segs:null,lights:[],spots:[],spot:[]};
const H_=[4.9,2.4],S_=[1.75,1.4],EXT={gat:[15.4,7],ong:[23,20,17],stp:[1.7,5.6,-5.6],wka:[2.3,1],wkb:[2.3,1],wkc:[2.3,1],chi:[4.8,4.6,5],oga:[17.4,4.6,-.8],iga:[8.6,8,0],tor:[.7,1],gdh:[4.6,2.9],flg:[2,.3],tga:[3.8,2.9],tgb:[3.8,2.9],tgc:[3.8,2.9],rf:[.7,2.9],vga:H_,smi:[3.8,2.6],hsc:H_,hsd:H_,hse:H_,hst:[5.2,3,.5],hha:[4.7,2.4],hhb:[3.6,2.4],hhc:[4.6,2.4],vgs:S_,vgt:S_,tof:S_,bsk:S_,stc:S_,std:S_,ste:S_,stf:S_,stg:S_,sth:S_,vgg:[1.7,.9],gsp:[1.6,.8],psn:[1.2,.9],ldd:[2.2,1],mwl:[2.5,.5],mws:[1.3,.5],sgt:[1.1,.5],stk:[2.2,1.3],oxa:[.9,1.4],fwd:[1,1.4],cow:[.4,1.2],pny:[.6,1.1],hrs:[.35,1],dga:[.3,.4],hns:[.8,.8],crt:[1,2.2],jig:[.6,.7],rai:[2.7,1],brw:[2.6,.9,0],coo:[1.2,1],hut:[1.9,2.2],ntb:[1.4,.5],jar:[3.6,2.6],wel:[2.4,2.4]};
export class Heu extends Palace{
  constructor(...a){super(...a);this.file='heu';this.trees=[]}
  plan(){const P=plan(this.city.ring);for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;this.pv=[];await this.build(EXT,'E_');
    // things that stand on a slope lean with it, the way stalls and walls of clay do
    for(const S of this.sites){if(/^(mw|st[a-h]|vg[gst]|tof|bsk|gsp|crt|ox|fwd|cow|hrs|pny|ldd|psn|jig|rai|brw|coo|hut)/.test(S.k)){const h=(a,b)=>terrainH(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c),e=S.e[0],u=Math.atan2(h(e,0)-h(-e,0),2*e);if(Math.abs(u)<.14)for(const g of[...S.near,S.far,S.cast])if(g){g.rotation.set(0,S.r,u,'YXZ');g.updateMatrixWorld(true)}}}
    // the curved wall is solid along its bend: both faces, the end at the gap, the tie to the city wall, and the parapets above
    {const S=this.sites.find(S=>S.k==='ong'),A=-2.0246,Z=1.2043,q=(r,a)=>[-.75+Math.sin(a)*r,14.46+Math.cos(a)*r],G=[],H=GATE.h,s=(a,b,r,y0,y1)=>G.push([...a,...b,r,y0,y1]);
      for(const[r,w,y0,y1,a0]of[[22.04,.6,-3,H-.3,A],[17.01,.6,-3,H-.3,A+.1],[22.34,.27,H-.1,H+1.3,A],[16.71,.27,H-.1,H+1.1,A+.13]])for(let i=0,n=r>20?22:17;i<n;i++)s(q(r,a0+(Z-a0)*i/n),q(r,a0+(Z-a0)*(i+1)/n),w,y0,y1);
      s(q(17,Z-.03),q(22,Z-.026),.6,-3,H-.3);s(q(16.7,Z-.016),q(22.3,Z-.012),.27,H-.1,H+1.3);
      for(const[x,z0,z1,h]of[[-21.95,1.9,6.6,1.3],[-15.25,6.6,8.3,1.1]]){const d=x<-20?.35:-.35;s([x+d,z0],[x+d,z1],.65,-3,H-.3);s([x,z0],[x,z1],.27,H-.1,H+h)}
      if(S)S.g={...S.g,segs:G}}
    this.wk=this.sites.filter(S=>/^(wk|chi)/.test(S.k)).map(S=>[S.x,S.z]);
    // willows on the made hills, pear trees behind the market, old zelkovas at the gate and in the yards
    const T=[];HILLS.forEach((q,k)=>{for(let i=0;i<(k?17:24);i++){const t=i*2.39996,e=Math.sqrt((i+.6)/(k?17:24))*.86;T.push([q.x+Math.cos(t)*q.a*e,q.z+Math.sin(t)*q.b*e,4,.8+((i*.618)%1)*.45])}});
    const m=(k,L)=>{for(const[a,b,t,s]of L)T.push([...P_(k,a,b),t,s])};m('m',[[-70,-24,1,.75],[-67,-32,1,.8],[-73,-37,1,.7],[-22,-28,1,.8],[-26,-36,1,.75],[22,-24,1,.8],[27,-33,1,.85],[34,-26,1,.7],[39,-36,1,.8],[78,-26,2,1],[-76.5,25,1,.8],[-70,31,2,1.05],[-50,27,1,.75],[-44,36,2,.95],[-6,28,1,.8],[2,36,1,.75],[8,26,0,.7],[50.5,30,1,.8],[-102,-39,1,.7],[-32.6,-38.6,1,.75],[12.6,-38,0,.75],[46.6,-38.6,1,.7],[-82,39,1,.7],[24.4,24,0,.7],[77.4,39,1,.75],[88,28,2,1]]);m('h',[[-24,20,2,1.1],[23,20,2,1.05],[2,-19,2,.95],[0,22,4,.95],[12,24,4,1]]);m('j',[[-6,-26,2,1.15],[-68,-24,1,.8],[-30,26,2,1],[-66,28,1,.75],[-14,24,0,.8]]);m('u',[[13,34,2,1.05],[44,-24,1,.8],[80,-24,2,1],[26,26,1,.8],[62,24,2,.95],[88,24,1,.8]]);m('o',[[26,-13,4,1.05],[-27,-14,4,.95],[25,16,4,1],[-26,17,4,1.05]]);m('i',[[13,-15,4,.9],[-14,-17,4,1]]);
    this.trees=T.map(([x,z,t,s],i)=>[x,terrainH(x,z)-.06,z,t,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>(Math.abs(h[0]-1550)<150&&Math.abs(h[1]+20)<150||Math.abs(h[0]-2350)<150&&Math.abs(h[1]+30)<290)&&taken(h[0],h[1],HR[h[3]]));
    this.clear(/^(흥인지문|오간수문|이간수문|치성)$/,[2370,0],420)}
  gone(o){return!!o.mk&&inMarket(o.x,o.z,8)||!o.name&&!o.b&&!o.wall&&!o.dam&&!o.br&&Math.abs(o.rad-34)<.01&&inOng(o.x,o.z)}
  byWall(x,z,e){if(x<2310||x>2490||z<-200||z>320)return false;for(const[a,b]of this.wk||[])if(Math.abs(a-x)<e&&Math.abs(b-z)<e)return true;return false}
  zone(x,z,e){return inMarket(x,z,e)||inYard(x,z,e+4)||onLane(x,z,e+3)||byGate(x,z,e)||byWater(x,z,e)||onHill(x,z,e+4)||this.byWall(x,z,7+e)}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){let[s,v]=O_('m',x,z);if(s>-114&&s<108&&Math.abs(v)<18||onLane(x,z,.4)||inYard(x,z,0)||onWay(x,z,.5)||inOng(x,z,1))return true;[s,v]=O_('g',x,z);if(Math.abs(s)<20&&v>-15&&v<20)return true;[s,v]=O_('j',x,z);if(s>-80&&s<14&&Math.abs(v)<18)return true;[s,v]=O_('u',x,z);if(s>8&&s<92&&Math.abs(v)<16)return true;
    for(const S of this.sites||[])if(S.e&&/^(hh|stk|jar|wel|mw|gdh|t[go]|wk|stp|chi|og|ig|hut|h[s])/.test(S.k)){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){return inMarket(x,z,0)||inYard(x,z,2)||onLane(x,z,2)||byGate(x,z,0)||byWater(x,z,0)||onHill(x,z,2)||this.byWall(x,z,5)?2:0}
  near(p){const d=(x0,z0,x1,z1)=>Math.hypot(Math.max(0,x0-p.x,p.x-x1),Math.max(0,z0-p.z,p.z-z1));return Math.min(d(1430,-140,1660,90),d(2235,-190,2470,290))}
  nr(S,N){return S.k==='gat'?N*1.7:/^(ong|oga|iga)$/.test(S.k)?N*1.3:/^(h[sh]|tg|gdh|vga|smi)/.test(S.k)?N*.8:/^(wk|stp|mw|chi|rf)/.test(S.k)?N*.75:N*.62}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?EMPTY:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.backing(v,q=>q.wk&&!q.op&&Math.hypot(q.x+677,q.z-1116)>=500);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(k,a,b){return P_(k,a,b)}
  stand(F){let n=9;const E=(x,z,yaw,kind,dy,y)=>F.A.push([kind,x,y??null,z,yaw,(++n*.6180339)%1,this,dy]),O={g:GATE,o:OG,i:IG,m:MK,j:JN,u:OU,h:HY},p=(k,kind,a,b,yaw,dy,y)=>{const[x,z]=P_(k,a,b);E(x,z,O[k].r+yaw,kind,dy,y)},g=(...a)=>p('g',...a),m=(...a)=>p('m',...a),h=(...a)=>p('h',...a);
    const blue={a:ROBE.blue,g:1,k:'officialB'},red={a:ROBE.red,g:0,k:'officialR'},maid={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'},T=GATE.y+GATE.h+.32,U=GATE.y+12.94,K=GATE.y+GATE.h;
    // the watch: at the arch, at the end of the curved wall, on the walk and in the pavilion
    g('guard',-3.5,7.2,0);g('guard',3.5,7.2,0);g('guard',-3.4,-7.2,B);g('guard',3.4,-7.2,B);g('guard',12.4,8.4,R);g('guard',21.6,18.6,.9);g('guard',-13.8,-14.4,R);g('official',-12.2,-17,1.2,blue);
    g('guard',-10.5,29.4,-.5,null,K);g('guard',6,32.6,.2,null,K);g('guard',14.6,26,.8,null,K);g('official',-1.2,1.0,.1,red,T);g('guard',3.2,2.0,0,null,T);g('guard',1.6,1.9,-.1,null,U);{const b=bastion(),c=Math.cos(b.r),s=Math.sin(b.r);E(b.x+1.6*c+7.6*s,b.z-1.6*s+7.6*c,b.r+.2,'guard',null,b.y+.02);E(b.x-2*c+6*s,b.z+2*s+6*c,b.r-.5,'guard',null,b.y+.02)}
    p('o','guard',-18.2,-5.6,B);p('o','guard',19.6,-9.2,B+.4);p('i','guard',-9.8,-7.4,B-.3);
    // sellers behind their stalls and in the shops, buyers in front of them, taken from where the stalls stand
    let i=0;for(const S of this.sites){const q=(kind,a,b,yaw,dy)=>E(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,kind,dy),t=((++i*.618)%1-.5)*.5;
      if(/^(st[a-h]|vg[st]|tof|bsk)$/.test(S.k)){q(/^(vgs|tof|sth|stg)$/.test(S.k)&&i%4?'lady':'merchant',.35+t,-1.05,t*.4,S.k==='stg'?maid:null);if(i%4)q(['buyer','lady','elder','lady','servant'][i%5],-.5+t,1.95,B+t);if(i%5===1)q('buyer',.75,2.05,B-.2)}
      else if(S.k==='vgg'){q(i%2?'lady':'porter',.2+t,-1.15,t*.4);if(i%3)q(i%2?'servant':'lady',-.5+t,1.35,B+t)}
      else if(/^(hs[a-e]|vga)$/.test(S.k)){q(S.k==='vga'&&i%2?'lady':'merchant',-.6+t,-1.05,t*.5);if(i%3)q(i%2?'buyer':'servant',1.1+t,2.9,B+t)}
      else if(/^tg/.test(S.k)){if(i%2)q('merchant',1.7,.35,t*.5);if(i%3===0)q(i%2?'elder':'buyer',.4+t,3.1,B+t)}
      else if(S.k==='smi'){q('servant',.62,-.75,.35);q('porter',2.35,-.35,-1.1)}
      else if(S.k==='hst'){q('lady',0,-1.15,.1);q('buyer',2.9,3.3,-2.2);q('elder',1.2,3.4,2.1)}
      else if(S.k==='cow'&&i%2)q('porter',.95,1.1,-1.9);else if(S.k==='hrs'&&i%2)q(i%4===1?'merchant':'buyer',.95,1.0,-1.8);else if(/^(ox|fwd|pny)/.test(S.k))q('porter',1.25,1.0,-1.9);else if(S.k==='hut'&&i%3)q(i%2?'servant':'elder',.9,3.0,.3+t)}
    // dealers and brokers over a beast, readers at the board, women at the wells, idlers by the water
    h('merchant',4.6,8.2,.4);h('elder',5.1,9.8,2.4);h('buyer',8.4,9.6,-2.3);h('merchant',5.8,-4.2,1.2);h('buyer',5.6,-2.4,1.9);h('official',-1.4,-6,.4,{a:[.93,.93,.9],k:'officialB'});h('buyer',-.3,-5.2,-2.4);h('elder',.9,-6.2,-1.2);h('servant',-3,-8,.4);
    m('lady',-82,-23.4,-2.4,maid);m('lady',50.4,-24,-2.2);m('lady',-31,37.2,2.6,maid);m('buyer',-22.8,-10.8,B);m('elder',-21.2,-10.7,B-.2);g('buyer',-9.2,-15,0);g('elder',-10.5,-15.1,.2);p('o','elder',-21.4,-10,.3);p('o','lady',21,-10.4,0);p('o','lady',22.2,-10.2,-.3,maid);
    const w=(kind,pts,t,dy,low)=>F.walker(this,kind,pts,t,{dy,low}),run=(k,s0,s1,v)=>{const q=[];for(let s=s0;s<=s1;s+=12)q.push(P_(k,s,-v+.4*Math.sin(s*.11)));for(let s=s1;s>=s0;s-=12)q.push(P_(k,s,v+.4*Math.sin(s*.13+1)));return q};
    const a=run('m',-106,98,1.3),b=run('m',-92,40,2.1),c=run('m',-20,96,1.9),j=run('j',-76,-6,2);
    [['porter',.02],['woman',.07],['yangban',.13],['porter',.19],['porter',.2],['woman',.27],['boy',.33],['woman',.39],['porter',.46],['officialw',.52,blue],['woman',.58],['porter',.64],['yangban',.7],['woman',.76],['porter',.82],['boy',.88],['porter',.94]].forEach(([k,t,d])=>w(k,a,t,d));
    [['woman',.05],['porter',.18],['yangban',.31],['boy',.45],['woman',.6],['porter',.74],['woman',.9]].forEach(([k,t])=>w(k,b,t));[['porter',.1],['woman',.28],['yangban',.5],['porter',.66],['woman',.84]].forEach(([k,t])=>w(k,c,t));[['porter',.08],['woman',.3],['yangban',.52],['porter',.7],['boy',.86]].forEach(([k,t])=>w(k,j,t));
    // down the lane to the horse dealers and back
    const l=[P_('m',90,2),P_('m',89.6,14),[1633.2,-40],[1634,0],[1634.4,31],P_('h',1.4,-15),P_('h',2.6,2),P_('h',2.4,16),P_('h',-.6,16),P_('h',-.8,1),P_('h',0,-15),[1636.4,31],[1636,0],[1635.4,-40],P_('m',91.6,14),P_('m',91.8,2)];[['porter',.04],['yangban',.2],['porter',.37],['woman',.5],['porter',.66],['boy',.8],['merchant',.9]].forEach(([k,t])=>w(k==='merchant'?'yangban':k,l,t));
    // through the arch, across the yard and out by the gap in the curved wall
    const n0=[P_('j',-24,-1.4),P_('j',-6,-1.4),P_('g',1.2,-11),P_('g',1.2,-4),P_('g',1.2,5),P_('g',7,10.6),P_('g',15.6,13.2),P_('g',26,23.4),P_('g',27,38.4),P_('g',18,51.4),P_('u',34,-1.5),P_('u',60,-1.6),P_('u',86,-1.6),P_('u',86,1.6),P_('u',60,1.6),P_('u',34,1.5),P_('g',15.4,48.6),P_('g',23.6,37.4),P_('g',23.2,25),P_('g',14.6,15.8),P_('g',5,12.6),P_('g',-1.2,5),P_('g',-1.2,-4),P_('g',-1.2,-11),P_('j',-6,1.6),P_('j',-24,1.6)];
    [['porter',.03],['officialw',.1,red],['porter',.17],['woman',.24],['porter',.31],['porter',.32],['yangban',.4],['woman',.48],['porter',.55],['boy',.62],['porter',.69],['woman',.76],['yangban',.84],['porter',.92]].forEach(([k,t,d])=>w(k,n0,t,d,true))}
}
