// The rear garden of Changdeokgung about 1800: the lotus pond below Juhamnu, Aeryeonji, the ponds at Jondeokjeong and the rock stream at the top.
import {Palace} from './palace.js';
import {ROBE,JADE,NAVY} from './folk.js';
import {fr,W,LOC,A,B,LV,openings,TRAIL,wet} from './garden.js';
const PI=Math.PI;
const EXT={juh:[9,7,0],buy:[5.4,5.4],yhd:[6.2,4.6],seo:[12,4.6],hui:[3.1,2.2],che:[4,3.4,1],eos:[11.7,1.3],ter:[16.6,7.2,-6.5],bte:[9.1,2.7,2.5],bup:[17.8,15.2],ste:[2,2],yeg:[4,3.4],gae:[4.6,2.9],aep:[16,12.3],ary:[2.4,2.4],wsp:[7.2,8.7],eoh:[5.6,4.1],bul:[6.4,.6],jon:[4,3.6],hmp:[5.6,3,-2.5],npp:[4,4],sqp:[5,5],rnp:[6,6],sq2:[5.5,5],brg:[1.2,2],pye:[4,2.5],chg:[2.3,2.3],cwg:[3.1,1.9],nhj:[2.3,2.3],chh:[3.3,1.9],soy:[2.2,2.2],tae:[2.3,2.3],pdy:[4.8,4.1],nsj:[5.1,1.9],oam:[4.8,4.6],w10:[5,.5]};
export class Won extends Palace{
  constructor(...a){super(...a);this.file='won'}
  plan(){const P=[],b=(k,x,z,y,o,q=0)=>{const[u,v]=B.to(x,z);P.push({k,x:u,z:v,r:A+B.r+q,t:'a',y,o})},a=(k,x,z,r,y,o,t='a')=>P.push({k,x,z,r:A+r,t,y,o});
    b('bup',0,0,LV.b);b('buy',0,16.2,LV.b,'부용정');b('bte',0,22.6,LV.b);b('eos',2.5,-20.55,LV.b,'어수문');b('ter',2.5,-22.5,LV.b);b('juh',2.5,-44.1,LV.j,'주합루');b('seo',-22.4,-47.6,LV.j,'서향각',PI/2);b('hui',-9,-62.5,LV.j);b('che',21,-50,LV.j);b('ste',-26.5,-4,46.6,null,PI/2);b('yeg',-9,36,47.7,null,PI);b('gae',1.6,36.4,47.7,null,PI);
    a('yhd',210.1,-251.5,1.9548,LV.y,'영화당');
    const F=fr(210.6,-351.8,-.0997),f=(k,x,z,y,o)=>{const[u,v]=F.to(x,z);a(k,u,v,F.r,y,o)};f('aep',0,0,LV.a);f('ary',6.2,-12.15,LV.a,'애련정');a('bul',230.2,-329.5,1.447,LV.a);for(let i=0;i<3;i++)a('w10',223.9-i*9.92,-322.95-i*1.27,-.1276,LV.a);a('eoh',183.4,-352,1.471,LV.e);a('wsp',168.6,-357.5,-.0997,LV.w);
    a('jon',211.8,-501.4,0,LV.d,'존덕정');a('hmp',211.8,-504.3,0,LV.d);a('npp',211.8,-515.8,0,LV.d);a('sqp',224.5,-474,0,LV.s1);a('rnp',235.5,-459,0,LV.s2);a('sq2',244.5,-441.5,0,LV.s3);
    a('pye',199.1,-481.2,.419,59.3,'폄우사');a('chg',169.7,-577.7,.3665,66.6,'청심정');a('cwg',187.3,-673,.436,68.1,'취규정');a('nhj',-9.1,-627.6,0,71.8,'능허정');
    a('chh',206.1,-745.6,-.314,70.6,'취한정');a('soy',182.9,-767.3,.279,LV.o,'소요정');a('tae',172.4,-784.6,.0698,LV.t,'태극정');a('pdy',159.6,-778.4,.1,LV.t,'청의정');a('nsj',201.8,-784.1,-PI/2,72.7);a('oam',181,-778,0,LV.o);
    for(const[x,z,r,y]of TRAIL.bridges)a('brg',x,z,r,y);
    return P}
  async place(){this.pal=1;await this.build(EXT,'R_');
    this.pv=[];const pv=(k,x,z,r,R)=>{const[u,v]=W(x,z),S=this.site(u,46,v,A+r,['R_'+k],null,R,'a',{});S.k='pave';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    pv('gy1',183.8,-231.5,B.r,34);pv('gy2',260,-237,0,60);pv('gp1',205,-180,0,150);pv('gp2',225,-430,0,150);pv('gp3',195,-680,0,130);pv('gp4',85,-600,0,100);
    this.clear(/^(부용지|애련지)$/,W(195,-480),420)}
  court(pv){super.court(pv);const P=pv.near[0].children[0].geometry.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),z=P.getZ(i);if(wet(pv.x+x*pv.c+z*pv.sn,pv.z-x*pv.sn+z*pv.c))P.setY(i,P.getY(i)-2)}P.needsUpdate=true}
  zone(x,z,e){const[u,v]=LOC(x,z);return u>-30-e&&u<305+e&&v>-805-e&&v<-188+e}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  // 0 outside, 1 woodland, 2 kept clear of trees and grass
  garden(x,z){const[u,v]=LOC(x,z);if(u<-30||u>300||v<-803||v>-188)return 0;const[a,b]=B.of(u,v);
    if(a>-25&&a<26&&b>-24&&b<21.6)return 2;if(a>-16&&a<22&&b>-60&&b<-22)return 2;if(a>-29&&a<-15&&b>-61&&b<-34)return 2;if(u>221&&u<301&&v>-283&&v<-191)return 2;
    for(const S of this.sites||[]){if(!S.e||S.k==='brg')continue;const px=x-S.x,pz=z-S.z;if(Math.abs(px)+Math.abs(pz)>34)continue;const lx=px*S.c-pz*S.sn,lz=px*S.sn+pz*S.c-(S.e[2]||0),m=S.k==='w10'||S.k==='bul'?.4:1.4;if(Math.abs(lx)<S.e[0]+m&&Math.abs(lz)<S.e[1]+m)return 2}
    for(const L of TRAIL.p)for(let i=1;i<L.length;i++){const[ax,az]=L[i-1],dx=L[i][0]-ax,dz=L[i][1]-az,t=Math.max(0,Math.min(1,((u-ax)*dx+(v-az)*dz)/(dx*dx+dz*dz)));if(Math.hypot(u-ax-dx*t,v-az-dz*t)<1.9)return 2}
    return 1}
  bare(x,z){return this.zone(x,z,0)&&this.garden(x,z)===2}
  near(p){const[x,z]=W(200,-480);return Math.max(0,Math.hypot(p.x-x,p.z-z)-300)}
  nr(S,N){return/^(w10|brg|sqp|sq2|npp|rnp|hmp|wsp)$/.test(S.k)?N*.7:/^(juh|bup|ter|eos)$/.test(S.k)?N*1.15:N}
  at(x,z){return W(x,z)}
  trees=(()=>{const y=LV.b+.3,p=B.to(-.4,.3),o=(u,v,h,t,s,q)=>{const[x,z]=W(u,v);return[x,h,z,t,s,q]};return[o(...p,y,0,.62,.3)]})()
  set(v){super.set(v);openings('won',v);this.flora?.addGarden(this,v)}
  stand(F){let n=9;const add=(k,x,z,yaw,dy)=>{const[a,b]=W(x,z);F.A.push([k,a,null,b,A+yaw,(++n*.6180339)%1,this,dy])},b=(k,x,z,yaw,dy)=>add(k,...B.to(x,z),B.r+yaw,dy);
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},maid={a:JADE,b:NAVY,k:'courtlady'},serv={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    // officials of the royal library wait below their gate; eunuchs and guards at the doors
    b('official',5.4,-18.4,.5,red);b('official',6.5,-17.7,-2.4,green);b('official',-2.4,-18.6,.2,blue);b('guard',.3,-19.2,0);b('guard',4.7,-19.2,0);b('eunuch',-1.7,23.0-1.6,PI);b('eunuch',7.4,18.6,-2.2);b('lady',-7.3,18.4,2.3,maid);b('lady',-8.2,17.6,-.6,maid);b('official',21.5,-3,-1.4,blue);b('eunuch',2.5,-35.2,.1);b('official',7.7,-35.4,-.7,green);b('official',-13.6,-45,-1.4,blue);b('official',-13.4,-48.4,-1.7,red);
    add('guard',230.6,-331.2,1.45);add('guard',231.0,-327.7,1.45);add('eunuch',190.6,-350,-1.4);add('lady',213.8,-369.3,.4,maid);add('lady',214.9,-370.1,-.5,maid);
    add('eunuch',214.4,-495.9,-.3);add('official',209.2,-495.8,.6,red);add('lady',201.6,-476.3,2.7,maid);add('eunuch',186,-771.8,-1.0);add('official',185.4,-769.9,-2.2,green);add('lady',196.9,-780.3,1.2,serv);add('eunuch',165.7,-772.6,-2);
    // examination ground
    for(let i=0;i<6;i++)add('official',232+(i%3)*2.6,-246-(i>>1)*2.1,-1.7+i*.13,[red,blue,green][i%3]);for(const z of[-259,-244])add('guard',221,z,1.6);
    const w=(k,p,at,dy)=>F.walker(this,k,p.map(q=>W(...q)),at,{dy}),bb=p=>p.map(q=>B.to(...q));
    const r1=bb([[-20.5,-18],[-20.5,18.5],[-8,19.6],[-20.5,18.5]]);w('eunuch',r1,.1);w('woman',r1,.6,serv);const r2=bb([[20.8,-17],[20.8,18],[21.8,18],[21.8,-17]]);w('officialw',r2,.2,blue);w('eunuch',r2,.7);
    const r3=[[234,-290],[234,-326],[236,-350],[240,-404],[238.5,-404],[234.5,-350],[232.8,-326],[232.8,-290]];w('officialw',r3,.1,green);w('eunuch',r3,.35);w('woman',r3,.7,serv);w('woman',r3,.715,serv);
    const r4=[[220,-507],[218,-521],[207,-530],[203,-541],[206,-560],[204.8,-560],[201.8,-541],[206.2,-529],[217,-520],[219,-507]];w('eunuch',r4,.2);const r5=[[214.8,-737],[211.2,-757],[200,-765.4],[191.5,-769.6],[200,-766.6],[210.6,-757.8],[214,-737]];w('woman',r5,.3,serv);w('eunuch',r5,.75)}
}
