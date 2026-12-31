// The rebuilt palace: the ceremonial heart of Changdeokgung, and the class that looks after both rebuilt places.
import * as T from 'three';
import {Jongno,sheetsReady} from './jong.js';
import {Folk,ROBE,JADE,NAVY} from './folk.js';
import {U,D,Q,terrainH} from './core.js';
const PI=Math.PI,A=.1047,HX=713.76,HZ=-1048.86,CA=Math.cos(A),SA=Math.sin(A),Y0=45.07,Y1=46.15;
// positions below are given in metres from the throne hall: x to its left hand (east), z to the front (south)
const W=(x,z)=>[HX+x*CA+z*SA,HZ-x*SA+z*CA],LOC=(x,z)=>[(x-HX)*CA-(z-HZ)*SA,(x-HX)*SA+(z-HZ)*CA];
const S_=A,N_=A+PI,W_=A-PI/2,E_=A+PI/2,L=12.95; // facing south, north, west, east
const EXT={inj:[20,13,4],don:[15.5,8.5],injm:[10.3,6.6],jin:[8.6,5.2],suk:[8.6,5.2],seon:[10,8],seonm:[4.6,3.6],geum:[7,7],bed:[7,2.6,-2.3],pave:null,cork:[5.8,3.6],corke:[6.2,3.6],corkf:[6.2,3.6],cor2:[2.9,3.6],cors:[5.2,2.6],corsa:[6.8,2.6],corsb:[6.8,2.6],corsg:[4.6,2.6],corsh:[5.6,2.6]};
const EMPTY={col:[],fl:[],segs:null,lights:[],spots:[],spot:[]},nap=()=>new Promise(r=>setTimeout(r));
export class Palace extends Jongno{
  constructor(...a){super(...a);this.file='pal';this.fw=null}
  plan(){const P=[],a=(k,x,z,r,t,y,o)=>P.push({k,x,z,r,t,y,o});
    a('inj',0,0,S_,'a',Y0,'인정전');a('injm',-.3,70.3,S_,'a',44.42,'인정문');
    for(let i=0;i<6;i++){const z=-9.6+L*(i+.5);a(['corf','cor','corg','corw','cor','corw'][i],28,z,W_,'c',Y0);a(['core','corw','corh','cor','corw','cor'][i],-28.5,z,E_,'d',Y0)}
    a('corkf',24.95,68.1,N_,'b',Y0);a('cork',13.35,68.1,N_,'b',Y0);a('corke',-25,68.1,N_,'b',Y0);a('cork',-13.4,68.1,N_,'b',Y0);for(const x of[-21,-7,7,21])a('bed',x,-14.3,S_,'a',Y0);
    // the court in front of the inner gate
    for(let i=0;i<8;i++)a(i?i%3===1?'corw':'cor':'core',-69.2+L*(i+.5),105.6,N_,'b');a('corkf',40.2,105.6,N_,'b');
    a('cor',-37.7,68.1,S_,'a');a('cor',-50.65,68.1,S_,'a');a('corf',-63.6,68.1,S_,'a');a('core',37.2,68.1,S_,'a');
    a('cork',-66.5,85.6,E_,'d');a('cork',-66.5,74,E_,'d');a('cork',41.5,78.9,W_,'c');a('cor2',41.5,70.2,W_,'c');a('cor2',41.5,100.6,W_,'c');
    a('jin',-67.1,97.9,4.9742,'w',null,'진선문');a('suk',41.9,91.2,1.8326,'e',null,'숙장문');
    // the council hall and its yard
    a('seon',57.8,-18.5,S_,'a',Y1,'선정전');a('seonm',56.5,8.9,S_,'a',Y1,'선정문');for(let i=0;i<4;i++){const z=-25.8+10.4*i;a('cors',69,z,W_,'c',Y1);a('cors',46.4,z,E_,'d',Y1)}
    a('corsa',51.2,-29.3,S_,'a',Y1);a('corsb',64.2,-29.3,S_,'a',Y1);a('corsg',49,8.9,N_,'b',Y1);a('corsh',65.2,8.9,N_,'b',Y1);
    const q=LOC(615.83,-871.27),b=LOC(619.1,-934.3);a('don',q[0],q[1],.2094,'d0',39.76,'돈화문');a('geum',b[0],b[1],4.9742,'w',null);return P}
  nr(S,N){return S.k==='inj'||S.k==='don'?N*1.5:N}
  async build(EXT,X){const fn=typeof X==='function'?X:k=>X+k;for(const q of this.plan()){const[x,z]=W(q.x,q.z),c=Math.cos(q.r),s=Math.sin(q.r),e=EXT[q.k]||[6.6,3.6],at=(a,b)=>terrainH(x+a*c+b*s,z-a*s+b*c);
      let y=q.y;if(y==null)y=q.k==='geum'?Math.max(at(0,8.5),at(0,-8.5))-.02:q.k==='jin'||q.k==='suk'?(at(0,5)+at(0,-5))/2-.14:(at(-e[0]*.8,3.6)+at(0,3.6)+at(e[0]*.8,3.6))/3+.04;
      let o=q.o&&this.city.objs.find(o=>o.name===q.o),was=null;if(o&&Math.hypot(o.x-x,o.z-z)>.4){was=o;o=null}const S=this.site(x,y,z,q.r,[fn(q.k),...(q.f||[]).map(f=>typeof X==='function'?f:X+f)],fn(q.k)+'1',Math.hypot(e[0],e[1]),q.t,{o,tl:q.tl});S.k=q.k;S.e=e;S.was=was;S.g.plat=true;S.cr=(Math.hypot(e[0],e[1])+Math.abs(e[2]||0))*1.45;S.P=q;await nap()}}
  async place(){this.pal=1;await this.build(EXT,'P_');
    {const S=this.site(HX,Y0,HZ,A,['P_pave'],null,40,'a',{});S.k='pave';S.e=null;S.cr=130;S.near[0].children.forEach(m=>m.castShadow=false);this.pv=[S]}
    this.clear(/^(인정전 행각|인정문 앞마당|선정전 행각|인정전 조정)$/,[690,-980],190)}
  // older things that stand where the new ones do
  clear(re,c,R){if(this.old)return;this.old=[];const O=this.sites.filter(S=>S.o).map(S=>S.o);for(const o of this.city.objs){if(O.includes(o)){this.old.push([o,1]);continue}if(this.sites.some(S=>S.was===o)){this.old.push([o,0]);continue}if(this.file==='pal'&&o.pw||this.file==='nae'&&o.lq===1||this.file==='cha'&&o.lq===2||this.file==='jmy'&&o.lq===3||this.file==='gbg'&&o.lq===4||this.file==='yuk'&&o.lq===5||this.file==='sgk'&&o.lq===6||this.file==='ghg'&&o.lq===7||this.file==='buk'&&o.lq===8||this.file==='saj'&&o.lq===9||re.test(o.name||'')||this.gone?.(o)){this.old.push([o,0]);continue}if(!o.b&&!(this.file==='nae'&&o.name==='협문')||o.hid||Math.hypot(o.x-c[0],o.z-c[1])>R)continue;
      const w=(o.b?.w||2)/2+.8,d=(o.b?.d||2)/2+.8;let hit=this.file==='nae'&&this.bare(o.x,o.z);for(const S of this.sites){if(!S.e||hit)continue;if(Math.hypot(S.x-o.x,S.z-o.z)>S.rad+w+d+4)continue;for(let i=-4;i<=4&&!hit;i++)for(let j=-2;j<=2;j++){const px=o.x+i/4*w*o.c+j/2*d*o.sn-S.x,pz=o.z-i/4*w*o.sn+j/2*d*o.c-S.z,lx=px*S.c-pz*S.sn,lz=px*S.sn+pz*S.c-(S.e[2]||0);if(Math.abs(lx)<S.e[0]&&Math.abs(lz)<S.e[1]){hit=true;break}}}if(hit){this.old.push([o,0]);o.hid=1}}}
  // paving takes its height from the ground and its light from the buildings around it
  ground(){for(const pv of this.pv)this.court(pv)}
  court(pv){const g=pv.near[0].children[0].geometry.clone(),P=g.attributes.position.array,n=P.length/3,a=new Uint8Array(n*4),b=new Uint8Array(n*4),L=new Float32Array(8);let k=-1,X=1e9,Z=1e9;for(let i=0;i<n;i++){const x=P[i*3],z=P[i*3+2],wx=pv.x+x*pv.c+z*pv.sn,wz=pv.z-x*pv.sn+z*pv.c;P[i*3+1]+=terrainH(wx,wz)-pv.y;if(Math.abs(x-X)+Math.abs(z-Z)>.25){this.light(wx,wz,L);X=x;Z=z}for(let c=0;c<4;c++){a[i*4+c]=Math.sqrt(Math.min(1,L[c]))*255;b[i*4+c]=Math.sqrt(Math.min(1,L[c+4]))*255}}
    g.setAttribute('aL0',new T.BufferAttribute(a,4,true));g.setAttribute('aL1',new T.BufferAttribute(b,4,true));g.computeBoundingSphere();pv.near[0].children[0].geometry=g}
  inside(x,z){const[a,b]=LOC(x,z);return this.on&&((a>-72&&a<74&&b>-34&&b<111)||Math.hypot(x-616,z+871)<24||Math.hypot(x-619,z+934)<14)}
  bare(x,z){const[a,b]=LOC(x,z);return(a>-31.5&&a<31.5&&b>-19&&b<71.5)||(a>-70.5&&a<46.5&&b>64&&b<109.5)||(a>43.5&&a<72&&b>-32.5&&b<11.5)||Math.hypot(x-616,z+871)<13||Math.hypot(x-619,z+934)<8.5}
  near(p){return Math.hypot(p.x-690,p.z+980)}
  swap(fw){if(fw===this.fw)return;this.fw=fw;for(const[o]of this.old)o.nw=this.on?fw?1:2:0;this.city.farDirty=true}
  // the old wall behind modelled lengths shrinks to a dark backing: rows picks the rows of the old wall that are covered here
  backing(v,rows){let n=0;for(const o of this.city.objs){if(!o.wall||o.wi===undefined)continue;let hit=0;for(const q of o.wall)if(!q.cut&&rows(q,o)){const w=v?1:0;if((q.np||0)!==w){q.np=w;hit=1}}if(!hit)continue;n++;for(let l=0;l<2;l++)if(o.lod[l]){o.lod[l].m.geometry.dispose();this.s.remove(o.lod[l].m);o.lod[l]=null}o.g=null;o.want=-1}if(n)this.city.last[0]=1e9}
  set(v){if(!this.ready)return;this.on=v;for(const[o,own]of this.old){o.nw=v?2:0;o.nS=v&&own?this.sites.find(S=>S.o===o):null;o.ng=v?o.nS?o.nS.g:EMPTY:null;for(let l=0;l<2;l++)if(o.lod[l])o.lod[l].m.visible=!v&&o.want===l;if(!v)o.want=-1}this.fw=null;this.props=v?this.sites.filter(S=>!S.o):[];this.all.props();this.city.farDirty=true;
    if(!v)for(const S of this.sites){S.near.forEach(g=>g.visible=false);if(S.far)S.far.visible=S.cast.visible=false}this.city.last[0]=1e9}
  update(cam){if(!this.ready||!this.on)return;const p=cam.position,q=(Q.level?1:.55)*(Q.r||1),far=this.near(p)>1100*(Q.level?1:.7);this.swap(far);const N=30*q;for(const S of this.sites){const d=Math.hypot(S.x-p.x,S.z-p.z,S.y+3-p.y);if(S.k==='pave'){S.near[0].visible=!far&&d<420;continue}if(this.all.str.off(S)){if(S.near[0]?.visible||S.far.visible||S.cast.visible||S.isN){S.near.forEach(o=>o.visible=false);S.far.visible=S.cast.visible=S.isN=false}continue}const e=d-S.rad,n=S.near.length>0&&e<this.nr(S,N)+(S.isN?4:0);S.isN=n;S.near.forEach(o=>o.visible=n);const sm=S.rad<5.6;S.far.visible=!n&&!far&&(!sm||e<(this.fq?.(S)??420)*q);S.cast.visible=n||(!far&&e<(sm?90:330))}}
  stand(F){let n=0;const add=(k,x,z,yaw,dy)=>{const[a,b]=W(x,z);F.A.push([k,a,null,b,A+yaw,(++n*.6180339)%1,this,dy])};
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},maid={a:JADE,b:NAVY,k:'courtlady'},serv={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    // an assembly: civil officials on the east side, military on the west, facing the hall beside their stones
    for(const s of[1,-1])for(const i of[0,1,2,3,4,5,7,8,10,11]){if(s<0&&(i===3||i===8))continue;add('official',s*(6.35+(i%3)*.08),24.9+i*3.15,PI,i<5?red:i<8?blue:green)}
    for(const s of[1,-1]){add('guard',s*4.2,17.3,0);add('guard',s*13.2,17.4,s*.06);add('guard',s*3.2-.3,77.6,0);add('guard',s*3.4-.3,64.3,PI)}
    const g=(S,k,x,z,yaw,dy)=>{const[a,b]=LOC(S.x+x*S.c+z*S.sn,S.z-x*S.sn+z*S.c);add(k,a,b,S.r-A+yaw,dy)},by=k=>this.sites.find(S=>S.k===k);
    const d=by('don');for(const x of[-7.6,-2.9,2.9,7.6])g(d,'guard',x,5.75,0);for(const x of[-2.9,2.9])g(d,'guard',x,-5.75,PI);for(const k of['jin','suk'])for(const x of[-2.7,2.7])g(by(k),'guard',x,3.75,0);for(const x of[-1.6,1.6])g(by('seonm'),'guard',x,2.6,0);
    add('lady',52.6,-5.2,.5,maid);add('lady',53.7,-4.4,-2.6,maid);add('official',61.6,-3.0,2.2,red);add('official',62.7,-3.8,-1.0,blue);add('official',-20.5,48,1.7,green);add('official',-19.2,47.7,-1.5,blue);add('lady',23.6,8,-1.2,maid);
    const w=(k,p,at,dy)=>F.walker(this,k,p.map(q=>W(...q)),at,{dy});
    const r1=[[-52,96.6],[-22,97],[-5,95],[-1.4,80],[.8,80],[3,97.5],[-20,99.6],[-52,99.6]];w('officialw',r1,0,red);w('officialw',r1,.46,blue);w('eunuch',r1,.75);
    const r2=[[21.5,24],[21.5,58],[9.5,61],[9.5,24]];w('eunuch',r2,.1);w('woman',r2,.6,serv);const r3=[[-21,23],[-9.6,23],[-9.6,60],[-21,58]];w('eunuch',r3,.3);w('officialw',r3,.8,green);
    const r4=[[52,3.5],[63,3.5],[63,-1.5],[52,-1.5]];w('woman',r4,0,serv);w('woman',r4,.07,serv);w('eunuch',r4,.55);
    const r5=[[-115.5,150],[-117,120],[-114.5,106.6],[-106,105.6],[-92,103.6],[-78,101.4],[-78,99],[-92,101],[-106,103],[-117,104.2],[-120,120],[-118.6,150]];w('officialw',r5,.05,red);w('eunuch',r5,.09);w('officialw',r5,.55,green);w('woman',r5,.75,serv);w('woman',r5,.765,serv)}
}
