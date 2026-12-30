// Gaecheon, the open stream through the city, and its bridges, with the picture sellers of Gwangtonggyo, about 1800.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {LOC} from './garden.js';
import {FR,P_,O_,X0,X1,plan,taken,mid,bank,along,onPath,PATH,byBridge,byShops,inZone,MOUTH} from './gaechon.js';
const PI=Math.PI,B=PI,L=-PI/2,R=PI/2,EMPTY={col:[],fl:[],segs:null,lights:[],spots:[],spot:[]};
const W_=[3.1,.5],SH=[3.8,2.9],EXT={gwt:[7.7,7],sup:[4,12.8],bra:[4.2,6.6],brb:[3.7,9.3],brc:[3.7,13.4],gau:[.6,.5],ema:W_,emb:W_,emc:W_,ems:[1.9,.8,.7],gba:[3.4,1.4,1.2],gbb:[4.4,1.7,1.5],wsh:[3.6,1.3,1.2],dry:[2.7,.3],pca:[1.9,.2],pcb:[1.9,.2],pcc:[1.9,.2],sca:[1.3,.2],scb:[1.3,.2],msh:[1.5,.75],pba:SH,pbb:SH,pbc:SH,pbd:SH,pbe:SH,rf:[.7,2.9],dre:[2.9,1.5],stm:[.85,.6],hut:[1.9,2.1]};
export class Gae extends Palace{
  constructor(...a){super(...a);this.file='gae';this.trees=[];this.paths=PATH}
  plan(){const P=plan();for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;this.pv=[];await this.build(EXT,'G_');
    for(const S of this.sites){let u=0;if(S.P.sl!=null)u=S.P.sl;else if(/^(dry|dre|stm|msh|sc)/.test(S.k)&&S.P.y==null||S.k==='dre'){const h=(a,b)=>terrainH(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c),e=S.e[0];u=Math.atan2(h(e,0)-h(-e,0),2*e)}
      if(Math.abs(u)>.002&&Math.abs(u)<.14)for(const g of[...S.near,S.far,S.cast])if(g){g.rotation.set(0,S.r,u,'YXZ');g.updateMatrixWorld(true)}}
    // willows along the banks, planted after the great dredging
    const T=[];for(const q of[-1,1])for(let x=X0+8,i=q>0?3:0;x<X1;x+=13+((i*.618)%1)*15,i++){const p=bank(x,q,3.1+((i*.382)%1)*.8);if(byBridge(p.x,p.z,2)||byShops(p.x,p.z,-6)||MOUTH.some(m=>m.q===q&&Math.abs(m.x-x)<m.w/2+3.5)||this.sites.some(S=>/^(dre|dry|ems)/.test(S.k)&&Math.hypot(S.x-p.x,S.z-p.z)<4.6))continue;T.push([p.x,p.z,4,.72+((i*.7548)%1)*.5])}
    this.trees=T.map(([x,z,t,s],i)=>[x,terrainH(x,z)-.06,z,t,s,(i*.618034)%1]);
    const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];this.hs=this.city.hd.filter(h=>h[0]>X0-20&&h[0]<X1+20&&Math.abs(h[1]-150)<110&&taken(h[0],h[1],HR[h[3]]));
    this.clear(/^(모전교|광통교|장통교|수표교.*|하랑교|효경교|마전교)$/,[650,150],1080)}
  gone(o){return!!o.br&&Object.values(FR).some(f=>Math.hypot(f.x-o.x,f.z-o.z)<2)}
  zone(x,z,e){return inZone(x,z,e)}
  inside(x,z){return this.on&&inZone(x,z,0)}
  bare(x,z){if(x<X0-10||x>X1+10||Math.abs(z-150)>110)return false;if(along(x,z)<1.4||onPath(x,z,0))return true;const[s,v]=O_('gwangtong',x,z);if(Math.abs(s)<17.4&&Math.abs(v)<41.6)return true;for(const k in FR){const[a,b]=O_(k,x,z);if(Math.abs(a)<FR[k].hw+.4&&Math.abs(b)<FR[k].c/2+8)return true}return false}
  garden(x,z){return x>X0&&x<X1&&along(x,z)<5||byShops(x,z,0)||byBridge(x,z,-3)?2:0}
  near(p){const x=Math.max(X0,Math.min(X1,p.x)),m=mid(x);return Math.hypot(p.x-x,Math.max(0,Math.abs(p.z-m.z)-m.w-8))}
  nr(S,N){return /^(gwt|sup)$/.test(S.k)?N*1.5:/^br/.test(S.k)?N*1.2:/^em/.test(S.k)?N*.8:/^p[bc]/.test(S.k)?N*.85:N*.62}
  fq(S){return /^em[abc]/.test(S.k)?230:420}
  old2(v){for(const h of this.hs||[]){h.nw=v?2:0;h.g=v?EMPTY:null}}
  swap(fw){if(fw===this.fw)return;super.swap(fw);this.old2(this.on&&!fw);this.city.last[0]=1e9}
  set(v){super.set(v);if(!this.ready)return;this.old2(v);this.flora?.addGarden(this,v)}
  wipe(){this.old2(false);super.wipe()}
  at(k,a,b){return P_(k,a,b)}
  bk(x,q,e){const p=bank(x,q,e);return[p.x,p.z]}
  stand(F){let n=17;const E=(x,z,yaw,kind,dy,y)=>F.A.push([kind,x,y??null,z,yaw,(++n*.6180339)%1,this,dy]),p=(k,kind,a,b,yaw,dy,y)=>{const[x,z]=P_(k,a,b);E(x,z,FR[k].r+yaw,kind,dy,y)},Y=FR.gwangtong.y+.31,g=(kind,a,b,yaw,dy,y=Y)=>p('gwangtong',kind,a,b,yaw,dy,y),G=(kind,a,b,yaw,dy)=>p('gwangtong',kind,a,b,yaw,dy),s=(...a)=>p('supyo',...a);
    const blue={a:ROBE.blue,g:1,k:'officialB'},maid={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'},stu={a:[.93,.93,.9],k:'officialB'};
    // on Gwangtonggyo: sellers by the pictures, people looking at them
    g('merchant',-6.1,-2.95,R);g('buyer',-4.7,-5,L);g('elder',-4.5,-4,L-.2);g('lady',-4.8,-.8,L);g('boy',-4.6,.1,L+.2);g('merchant',-6.3,2.0,R);g('buyer',-3.9,1.7,L);g('official',-4.4,4.7,L,stu);g('buyer',-4.7,5.7,L-.3);
    g('merchant',6.2,-1.9,L);g('elder',3.9,-1.7,R);g('lady',4.1,-2.7,R-.2,maid);g('buyer',4.7,-5.2,R);g('buyer',4.5,.9,R);g('servant',4.4,1.8,R+.3);g('lady',4.8,4.6,R);g('merchant',5.9,2.95,L);
    G('merchant',-9.9,-11.2,R);G('buyer',-7.6,-9.2,L);G('official',-7.4,-8.2,L-.3,blue);G('merchant',10,-11.9,L);G('lady',7.6,-10,R);G('merchant',10.2,9.9,L-.2);G('elder',7.5,10.2,R);G('buyer',7.4,9.2,R+.3);G('merchant',-10.2,10.2,R);G('servant',-7.8,10.4,L);G('merchant',10.2,-13.6,L);G('buyer',7.8,-13.2,R);
    // shops, washers, those who live under the bridges, dredgers: from where the things stand
    let i=0;for(const S of this.sites){if(!/^(pb|wsh|hut|dre|dry|stm)/.test(S.k))continue;const q=(kind,a,b,yaw,dy,y)=>E(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c,S.r+yaw,kind,dy,y),t=((++i*.618)%1-.5)*.5;
      if(/^pb/.test(S.k)){if(i%2)q('merchant',1.7,.35,t*.5);if(i%3)q(['buyer','elder','official','lady'][i%4],.3+t,3.7,B+t,i%4===2?stu:null)}
      else if(S.k==='wsh'){const y=S.y+.235;q('washer',-1.72,1.42,.06,null,S.y+.05);q('washer',1.12,1.44,-.05,null,S.y+.05);if(i%2)q('washer',-.38,1.62,.03,null,S.y+.05);if(i%3===0)q('lady',2.9,.9,-1.2,maid,S.y+.08)}
      else if(S.k==='hut'){q('servant',-2.7,.6,.3+t,null,S.y-.02);if(i%2)q('boy',2.8,.3,-.4,null,S.y-.02)}
      else if(S.k==='dre'){q('porter',1.6,2.1,B);q('servant',-1.5,2.2,B+.3);q('porter',3.2,.4,-1.4)}
      else if(S.k==='dry'&&i%2)q('lady',.6,-.8,.1,maid);
      else if(S.k==='stm'){q('elder',-.1,-.75,0,null);for(let j=0;j<9;j++){if(j===1||j===2)continue;const a=-1.05+j*.262,r=2.5+.45*(j%2);q(['buyer','boy','servant','lady','porter','elder','boy','buyer','servant'][j],Math.sin(a)*r,-.75+Math.cos(a)*r,B+a+t*.2)}}}
    // the reader of the gauge and his clerk, two men looking down from Supyogyo, an officer of the dredging office
    {const y=FR.supyo.y+.46;s('official',-3.1,-2.4,L,blue,y);s('servant',-3.0,-1.2,L-.2,null,y);s('boy',3.1,3.4,R,null,y-.03);s('elder',2.9,-6,R+.2,null,y-.08);const[x,z]=bank(706,1,5.6).x?this.bk(706,1,6.4):[0,0];E(x,z,mid(706).r+B,'official',blue)}
    p('jangtong','official',-2.8,1.2,L,stu,FR.jangtong.y+.27);p('jangtong','buyer',-2.6,2.2,L+.5,null,FR.jangtong.y+.27);p('harang','porter',-2.8,-2,L,null,FR.harang.y+.33);p('mojeon','lady',2.9,1,R,null,FR.mojeon.y+.23);
    // people crossing and going along the water
    const w=(kind,pts,t,dy)=>F.walker(this,kind,pts,t,{dy}),run=(k,b0,b1,v)=>{const q=[];for(let b=b0;b<=b1;b+=9)q.push(P_(k,-v+.3*Math.sin(b*.13),b));for(let b=b1;b>=b0;b-=9)q.push(P_(k,v+.3*Math.sin(b*.17),b));return q};
    const a=run('gwangtong',-45,45,1.1),b=run('gwangtong',-36,45,2.3),c=run('supyo',-24,26,.9);
    [['porter',.02],['woman',.09],['yangban',.17],['porter',.24],['officialw',.31,blue],['woman',.39],['boy',.46],['porter',.53],['porter',.545],['yangban',.63],['woman',.7],['porter',.78],['woman',.86],['yangban',.93]].forEach(([k,t,d])=>w(k,a,t,d));[['woman',.06],['porter',.2],['yangban',.36],['woman',.52,maid],['porter',.68],['boy',.8],['yangban',.92]].forEach(([k,t,d])=>w(k,b,t,d));
    [['porter',.05],['woman',.2],['yangban',.37],['porter',.55],['boy',.7],['woman',.85,maid]].forEach(([k,t,d])=>w(k,c,t,d));
    const br=(k,L_)=>{const e=FR[k].c/2+9,q=[P_(k,-1.2,-e),P_(k,-1,-e/2),P_(k,-.9,0),P_(k,-1,e/2),P_(k,-1.2,e),P_(k,1.2,e),P_(k,1,e/2),P_(k,.9,0),P_(k,1,-e/2),P_(k,1.2,-e)];L_.forEach(([k_,t,d])=>w(k_,q,t,d))};
    br('jangtong',[['yangban',.1],['porter',.4],['woman',.75]]);br('harang',[['porter',.2],['woman',.65]]);br('hyogyeong',[['porter',.3],['elder',.6],['woman',.85]].map(q=>q[0]==='elder'?['yangban',q[1]]:q));br('mojeon',[['woman',.15],['porter',.5],['boy',.8]]);br('majeon',[['porter',.1],['porter',.45],['yangban',.8]])}
}
