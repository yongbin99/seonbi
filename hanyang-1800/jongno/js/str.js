// The life of the streets: goods before the shops, booths, household things and litter in the lanes, and the people who stand and walk there.
// The places are those of the Unreal version (unreal/plan.json, fairs.json, streets.json), packed by blend/street_web.py. Belongs to the houses: shown and let go with them.
import * as T from 'three';
import {T8,free,streetMat} from './jong.js';
import {Q,terrainH,unpack,clamp} from './core.js';
import {taken as tk1} from './jungchon.js';
import {taken as tk2} from './gwana.js';
import {taken as tk3} from './dongbu.js';
import {taken as tk4,lift as li1} from './dongnam.js';
import {taken as tk5,lift as li2} from './namchon.js';
import {taken as tk6,lift as li3} from './seobu.js';
import {taken as tk7,lift as li4} from './bukbu.js';
import {taken as tk8,lift as li5} from './oegwak.js';
import {taken as tk9,lift as li6} from './hangang.js';
import {taken as tka,lift as li7,move as mv1,goods} from './seogyo.js';
import {taken as tkb,lift as li8} from './jaha.js';
import {taken as tkc,lift as li9} from './sacha.js';
import {taken as tkd,lift as lia,move as mv2} from './changui.js';
import {taken as tke,lift as lib} from './utdae.js';
import {taken as tkf,lift as lic} from './noryang.js';
import {taken as tkg,lift as lid} from './salgoji.js';import {taken as tkh,lift as lie} from './naegak.js';
const taken=(x,z)=>tk1(x,z)||tk2(x,z)||tk3(x,z)||tk4(x,z)||tk5(x,z)||tk6(x,z)||tk7(x,z)||tk8(x,z)||tk9(x,z)||tka(x,z)||tkb(x,z)||tkc(x,z)||tkd(x,z)||tke(x,z)||tkf(x,z)||tkg(x,z)||tkh(x,z),lift=(x,z)=>li1(x,z)??li2(x,z)??li3(x,z)??li4(x,z)??li5(x,z)??li6(x,z)??li7(x,z)??li8(x,z)??li9(x,z)??lia(x,z)??lib(x,z)??lic(x,z)??lid(x,z)??lie(x,z),move=(x,z)=>mv1(x,z)??mv2(x,z);
const PI=Math.PI,C=Math.cos,S=Math.sin,CE=32,key=(i,j)=>(i+4096)*8192+j+4096;
// who plays whom among the closely modelled people, and among the earlier figures further off
const PLAY={ser0:['servant','servant'],ser1:['hand','commoner2'],ser2:['hand','commoner'],squ1:['squatter','merchants'],squ2:['squatwife','womans'],eld0:['elder','elder'],buy0:['buyer','yangban2'],buy1:['buyer','commoner'],buy2:['farmer','farmer'],ven0:['vendor','womanJ'],ven1:['vendor','womanJ'],ven2:['granny','womanP'],sit0:['merchant','merchants'],sit1:['merchant','merchants'],mom1:['mother','womanB'],stu0:['student','student'],lad0:['lady','lady'],lad1:['lady','ladyN'],eat1:['squatter','merchants'],eat2:['squatter','commoners'],gua0:['guard','soldier'],off0:['official','officialR'],
 por0:['porter','porter'],por1:['porter2','peddler'],por2:['porter2','porterJ'],por3:['porter','commoner2'],por4:['porter2','porterJ'],por5:['porter2','porter'],yang0:['yangban','yangban'],yang1:['yangban','yangban2'],yang2:['yangban','commoner2'],boy0:['boy','boy'],boy1:['boy','girl'],wom0:['woman','womanB'],wom1:['woman','woman'],wom2:['watergirl','womanJ'],wom3:['woman','womanP'],wom4:['watergirl','womanB'],stw0:['studentw','student'],ofw0:['officialw','officialB']};
const BEAST={hen:['A_hen',.9],pig:['A_pig',.5],dogs:['A_dogs',.55],dog:['A_dog',1.55],ox:['A_ox',1],pony:['A_pony',1]},WITH={A_ox:'A_load',A_pony:'A_sacks'},STEP={dog:.78,ox:1.12,pony:1.08},NONE=[],POSES=8,GROOM={a:[.92,.88,.76],k:'ogroom'};
const RANGE=k=>k[1]==='_'&&k[0]==='l'?[14,38,38]:k[0]==='A'?[11,60,60]:k[0]==='d'?[15,46,165]:k==='x_brg'?[40,120,420]:[13,40,115];
export class Streets{
  constructor(scene,city,all){Object.assign(this,{s:scene,city,all,on:false,ready:false,busy:false,t:0,last:[1e9,0,0,0,0]})}
  async load(){if(this.ready||this.busy)return;this.busy=true;try{
    const[raw,mats]=await Promise.all([unpack('str'),this.mats?this.mats:streetMat(),this.all.walkers()]);this.mats=mats;const hl=new Uint32Array(raw,0,1)[0],h=this.h=JSON.parse(new TextDecoder().decode(new Uint8Array(raw,4,hl))),d=this.d=new Uint8Array(raw,4+hl);
    this.M=h.models;this.G={};this.R={};let t=performance.now();for(const k in h.parts){this.G[k]=this.model(h.parts[k],k);const p=h.parts[k];this.R[k]={r:RANGE(k),c:this.box(k,p),b:p.r};if(k==='A_pony')this.coats(k);if(performance.now()-t>8){await new Promise(r=>setTimeout(r));t=performance.now()}}
    const g=(e,ty,k)=>T8(d,e[k],e.n,1,ty),A=h.things,F=h.folk,W=h.walk;this.th={k:g(A,Uint8Array,'k'),x:g(A,Uint16Array,'x'),z:g(A,Uint16Array,'z'),y:g(A,Uint16Array,'y'),r:g(A,Uint8Array,'r'),a:g(A,Int8Array,'a'),b:g(A,Int8Array,'b')};this.pe={k:g(F,Uint8Array,'k'),x:g(F,Uint16Array,'x'),z:g(F,Uint16Array,'z'),y:g(F,Uint16Array,'y'),r:g(F,Uint8Array,'r')};
    this.shift();this.ce=new Map();let a=0,b=0;for(const[i,j,n,m]of h.cells){this.ce.set(key(i,j),{i,j,a,n,b,m,M:null,P:null});a+=n;b+=m}
    // ways: closed lines at even steps
    const[o,np]=h.wp,w=new Int16Array(d.buffer,d.byteOffset+o,np*3);let q=0;this.wa=h.ways.map(([n,l,v,x,y,z])=>{const P=new Float32Array(n*3),bb=[1e9,1e9,-1e9,-1e9];for(let i=0;i<n;i++){x+=w[q+i];y+=w[np+q+i];z+=w[2*np+q+i];const m=move(x/50,z/50),X=m?m[0]:x/50,Z=m?m[1]:z/50;P[i*3]=X;P[i*3+1]=lift(X,Z)??(m?terrainH(X,Z):y/250);P[i*3+2]=Z;bb[0]=Math.min(bb[0],X);bb[1]=Math.min(bb[1],Z);bb[2]=Math.max(bb[2],X);bb[3]=Math.max(bb[3],Z)}q+=n;return{P,n,l,v,bb,a:0,m:0}});
    const wk=g(W,Uint8Array,'k'),ws=g(W,Uint16Array,'s'),wo=g(W,Int8Array,'o'),ww=T8(d,W.w,W.n,1);let c=-1;this.mo=[];for(let i=0;i<W.n;i++){if(ww[i]!==c){c=ww[i];this.wa[c].a=i}this.wa[c].m++;this.mo.push([W.kinds[wk[i]],ws[i]/65535*this.wa[c].l,wo[i]/100,(i*.6180339+.11)%1,{st:1}])}
    this.fill();this.S={};for(const k in this.G)for(let l=0;l<this.G[k].g.length;l++)this.list(k+l,this.G[k].g[l],l,k);this.d=null;this.ready=true;this.set(this.all.hou.on)}catch(e){console.error(e);this.wipe();this.bad=performance.now()+3e4}finally{this.busy=false}}
  // things and people along a road that has been moved go with it, and the goods of the road to the west are added. The lists are sorted by cell again
  shift(){const h=this.h,X=h.models.length,ex=goods(),nm=[...new Set(ex.map(e=>e[0]))].filter(k=>h.parts[k]&&!h.models.includes(k));for(const k of nm)h.models.push(k);const B=new Map(),bin=(i,j)=>{const k=key(i,j);let c=B.get(k);if(!c)B.set(k,c={i,j,t:[],p:[]});return c};
    const go=(T_,a,n,c,to,turn)=>{for(let q=a;q<a+n;q++){const x=(c.i+T_.x[q]/65536)*CE,z=(c.j+T_.z[q]/65536)*CE,m=move(x,z);if(!m){c[to].push([q]);continue}if(m[3])continue;const i=Math.floor(m[0]/CE),j=Math.floor(m[1]/CE);if(to==='t'&&taken(m[0],m[1]))continue;bin(i,j)[to].push([q,m[0]/CE-i,m[1]/CE-j,m[2],terrainH(m[0],m[1])])}};let a=0,b=0;for(const[i,j,n,m]of h.cells){const c=bin(i,j);go(this.th,a,n,c,'t');go(this.pe,b,m,c,'p');a+=n;b+=m}
    for(const[k,x,z,r]of ex){const id=h.models.indexOf(k);if(id<0)continue;const i=Math.floor(x/CE),j=Math.floor(z/CE),g=(u,v)=>terrainH(x+u,z+v);bin(i,j).t.push([-1,x/CE-i,z/CE-j,r,g(0,0),id,(g(.8,0)-g(-.8,0))/1.6,(g(0,.8)-g(0,-.8))/1.6])}
    const C_=[...B.values()].filter(c=>c.t.length+c.p.length),nt=C_.reduce((s,c)=>s+c.t.length,0),np=C_.reduce((s,c)=>s+c.p.length,0),mk=(T_,n)=>Object.fromEntries(Object.entries(T_).map(([k,v])=>[k,new v.constructor(n)])),t2=mk(this.th,nt),p2=mk(this.pe,np),r8=(b0,r)=>((Math.round(b0+r/PI*128)%256)+256)%256;this.own=new Uint8Array(nt);
    let u=0,v=0;h.cells=C_.map(c=>{for(const e of c.t){const q=e[0];if(q>=0)for(const k in t2)t2[k][u]=this.th[k][q];if(e.length>1){t2.x[u]=e[1]*65536;t2.z[u]=e[2]*65536;t2.y[u]=e[4]/.004;t2.r[u]=r8(q>=0?this.th.r[q]:0,e[3]);if(q<0){t2.k[u]=e[5];t2.a[u]=Math.max(-127,Math.min(127,e[6]/.6*127));t2.b[u]=Math.max(-127,Math.min(127,e[7]/.6*127));this.own[u]=1}else t2.a[u]=t2.b[u]=0}u++}
      for(const e of c.p){const q=e[0];for(const k in p2)p2[k][v]=this.pe[k][q];if(e.length>1){p2.x[v]=e[1]*65536;p2.z[v]=e[2]*65536;p2.y[v]=e[4]/.004;p2.r[v]=r8(this.pe.r[q],e[3])}v++}return[c.i,c.j,c.t.length,c.p.length]});this.th=t2;this.pe=p2}
  // ---- models: three levels of detail that share their points
  model(p,k){const d=this.d,n=p.nv,at=(o,m)=>{const q=T8(d,o,n,3,Uint16Array),P=new Float32Array(n*3);for(let i=0;i<n*3;i++)P[i]=p.lo[i%3]+q[i]/65535*p.sz[i%3];const a=T8(d,m,n,3,Int8Array),N=new Int8Array(n*4);for(let i=0;i<n;i++){N[i*4]=a[i*3];N[i*4+1]=a[i*3+1];N[i*4+2]=a[i*3+2]}return[new T.BufferAttribute(P,3),new T.BufferAttribute(N,4,true)]};
    const u=T8(d,p.u,n,2,Uint16Array),V=new Float32Array(n*2);for(let i=0;i<n*2;i++)V[i]=u[i]/65535*p.us[i%2];const A={uv:new T.BufferAttribute(V,2),aCol:new T.BufferAttribute(T8(d,p.c,n,4),4,true),aS:new T.BufferAttribute(T8(d,p.s,n,2),2,true)},I=p.i.map(([b,m])=>{const I=new (n<65536?Uint16Array:Uint32Array)(m);let v=0;for(let i=0;i<m;i++){const z=d[b+i]|d[b+m+i]<<8|d[b+2*m+i]<<16;v+=(z>>>1)^-(z&1);I[i]=v}return new T.BufferAttribute(I,1)}),G=(X,i)=>{const g=new T.BufferGeometry();g.setAttribute('position',X[0]);g.setAttribute('normal',X[1]);for(const z in A)g.setAttribute(z,A[z]);g.setIndex(i);for(const t of[...X,...Object.values(A),i])t.onUpload(free);return g};
    if(p.f){const g=[];for(const f of p.f){const X=at(f[0],f[1]);g.push(...I.map(i=>G(X,i)))}return{g,f:I.length}}const X=at(p.p,p.n),P=X[0].array,b=p.box=[1e9,-1e9,1e9,-1e9];for(let i=0;i<P.length;i+=3){b[0]=Math.min(b[0],P[i]);b[1]=Math.max(b[1],P[i]);b[2]=Math.min(b[2],P[i+2]);b[3]=Math.max(b[3],P[i+2])}return{g:I.map(i=>G(X,i))}}
  // the same pony in the other colours of the king's herd: they share everything but the colour
  coats(k){const c=this.G[k].g[0].attributes.aCol,f=this.G[k].f;COAT.forEach((h,j)=>{const a=new Uint8Array(c.array);for(let i=0;i<a.length;i+=4){const r=a[i]*a[i],g=a[i+1]*a[i+1],b=a[i+2]*a[i+2],l=(r+g+b)/3,s=h[3];[r,g,b].forEach((v,q)=>a[i+q]=Math.min(255,Math.sqrt((l+(v-l)*s)*h[q])))}const n=new T.BufferAttribute(a,4,true);n.onUpload(free);this.G['A_coat'+'abcd'[j]]={f,g:this.G[k].g.map(o=>{const g=new T.BufferGeometry();for(const z in o.attributes)g.setAttribute(z,z==='aCol'?n:o.attributes[z]);g.setIndex(o.index);return g})}})}
  // what one bumps into: the measured boxes of tables and booths, or the outline of the thing itself
  box(k,p){let b=p.col;if(!b.length){if(/^[lA]/.test(k)||p.h<.38||/^x_(mat|plank|slab|brg|dry)/.test(k))return null;const c=[0,2].map(i=>[p.lo[i],p.sz[i]]);b=[]}else b=b.filter(q=>q[5]>.3&&q[4]<1.5).map(q=>[...q.slice(0,5),Math.max(q[5],.75)]); // nobody wades through baskets
    return b.length?{col:b,fl:[],segs:null,lights:[],spots:[]}:null}
  list(id,g,l,k){const e=this.S[id]={n:0,cap:24,g,cast:k[0]!=='l'&&(l<2),o:null};this.mesh(e);return e}
  mesh(e){const o=new T.InstancedMesh(e.g,this.mats[0],e.cap);o.instanceMatrix.setUsage(T.DynamicDrawUsage);if(e.o){o.instanceMatrix.array.set(e.o.instanceMatrix.array);this.s.remove(e.o);e.o.dispose()}o.count=0;o.visible=false;o.frustumCulled=false;o.boundingSphere=new T.Sphere(new T.Vector3(),1e5);o.matrixAutoUpdate=false;o.castShadow=e.cast;o.receiveShadow=true;o.customDepthMaterial=this.mats[1];this.s.add(o);e.o=o}
  put(e,A,i){if(e.n>=e.cap){e.cap*=2;this.mesh(e)}const a=e.o.instanceMatrix.array,n=e.n++*16;for(let k=0;k<16;k++)a[n+k]=A[i+k]}
  // where a thing stands: its place, its direction, and the slope of the ground under it
  mat(c){if(c.M)return c.M;const t=this.th,M=c.M=new Float32Array(c.n*16);for(let q=0;q<c.n;q++){const i=c.a+q,r=t.r[i]/128*PI,ge=t.a[i]/127*.6,gs=t.b[i]/127*.6,l=1/Math.hypot(ge,1,gs),u=[-ge*l,l,-gs*l],a=[C(r),0,-S(r)],d=a[0]*u[0]+a[2]*u[2];let x=a[0]-u[0]*d,y=-u[1]*d,z=a[2]-u[2]*d;const m=1/Math.hypot(x,y,z);x*=m;y*=m;z*=m;M.set([x,y,z,0,...u,0,y*u[2]-z*u[1],z*u[0]-x*u[2],x*u[1]-y*u[0],0,(c.i+t.x[i]/65536)*CE,t.y[i]*.004,(c.j+t.z[i]/65536)*CE,1],q*16);const v=lift(M[q*16+12],M[q*16+14]);if(v!==null)M[q*16+13]=v;if(!this.own[i]&&taken(M[q*16+12],M[q*16+14]))M[q*16+13]-=900}return M}
  // ---- what makes room for it
  fill(){this.fc=new Set();const add=(x,z)=>{const i=Math.floor(x/12),j=Math.floor(z/12);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)this.fc.add(key(i+a,j+b))};for(const w of this.wa)for(let i=0;i<w.n;i+=6)add(w.P[i*3],w.P[i*3+2]);
    this.gone=new Set(this.h.gone.map(([x,z])=>x.toFixed(1)+','+z.toFixed(1)));this.olds=this.city.objs.filter(o=>o.mk&&this.close(o.x,o.z,9))}
  // is there a table, booth or the like within r metres?
  close(x,z,r){let q=false;this.around(x,z,r,c=>{if(q||!c.n)return;const M=this.mat(c);for(let i=0;i<c.n&&!q;i++)if(this.R[this.M[this.th.k[c.a+i]]].c&&Math.hypot(M[i*16+12]-x,M[i*16+14]-z)<r)q=true});return q}
  // at a stop of the tour nothing tall may stand between the visitor and what is shown
  blocks(M,n,k,p){const v=this.view;if(!v||this.h.parts[k].h<1)return false;const near=this.market(p.x,p.z)?.3:4; // in a market the stalls are what one comes to see
    const r=this.R[k],b=this.h.parts[k].box,ax=[M[n],M[n+2]],az=[M[n+8],M[n+10]],far=Math.hypot(v[0]-p.x,v[1]-p.z);
    for(let i=0;i<=8;i++){const s=i/8*Math.min(near,Math.max(0,far-2.5));const x=p.x+(v[0]-p.x)/far*s-M[n+12],z=p.z+(v[1]-p.z)/far*s-M[n+14],u=x*ax[0]+z*ax[1],w=x*az[0]+z*az[1],q=near<1?.1:.4;if(u>b[0]-q&&u<b[1]+q&&w>b[2]-q&&w<b[3]+q){const X=v[0]-M[n+12],Z=v[1]-M[n+14];return near<1||Math.hypot(X,Z)>r.b+1.2}}return false}
  filled(x,z){return this.on&&this.fc.has(key(Math.floor(x/12),Math.floor(z/12)))}
  market(x,z){for(const[l,w]of this.h.zones)for(let i=1;i<l.length;i++){const a=l[i-1],b=l[i],u=b[0]-a[0],v=b[1]-a[1],t=clamp(((x-a[0])*u+(z-a[1])*v)/(u*u+v*v),0,1);if(Math.hypot(x-a[0]-u*t,z-a[1]-v*t)<w)return true}return false}
  // stalls and standing people of the rebuilt places that the fuller streets replace
  off(s){return this.on&&(s.so??(s.so=this.gone.has(s.x.toFixed(1)+','+s.z.toFixed(1))))}
  cut(e,ar,k,x,z){return this.on&&(e.cut??(e.cut=!/^(guard|soldier|official|eunuch)/.test(k)&&(ar===this.all.jong||this.market(x,z)&&(this.h.gone.some(g=>Math.hypot(g[0]-x,g[1]-z)<3.6)||this.touch(x,z)))))}
  touch(x,z){let t=false;const on=this.on;this.on=true;this.solid(x,z,(g,X,Y,Z,c,s)=>{const a=x-X,b=z-Z,u=a*c-b*s,v=a*s+b*c;for(const q of g.col)if(u>q[0]-.25&&u<q[2]+.25&&v>q[1]-.25&&v<q[3]+.25)t=true});this.on=on;return t}
  set(v){if(!this.ready)return;this.on=!!v;for(const o of this.olds){o.str=this.on;for(let l=0;l<2;l++)if(o.lod[l])o.lod[l].m.visible=!this.on&&!o.nw&&o.want===l;if(!v)o.want=-1}this.city.farDirty=true;if(!v)for(const k in this.S)this.S[k].o.visible=false;this.last[0]=1e9}
  drop(){if(!this.ready||this.busy)return;this.set(false);this.wipe()}
  wipe(){if(this.ro){this.s.remove(this.ro);this.ro.geometry.dispose();this.ro.material.dispose();this.ro.dispose();this.ro=null}for(const k in this.S||{}){const e=this.S[k];this.s.remove(e.o);e.o.dispose()}for(const k in this.G||{})for(const g of this.G[k].g)g.dispose();this.ready=this.on=false;this.S=this.G=this.R=this.th=this.pe=this.ce=this.wa=this.mo=this.h=this.d=null}
  look(t){this.view=t&&typeof t[0]==='number'?t:null;this.last[0]=1e9}
  // ---- every picture
  around(x,z,r,f){const i0=Math.floor((x-r)/CE),i1=Math.floor((x+r)/CE),j0=Math.floor((z-r)/CE),j1=Math.floor((z+r)/CE);for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const c=this.ce.get(key(i,j));if(c)f(c)}}
  solid(x,z,cb){if(!this.on)return;this.around(x,z,4.5,c=>{if(!c.n)return;const M=this.mat(c),t=this.th;for(let q=0;q<c.n;q++){const e=this.R[this.M[t.k[c.a+q]]];if(!e.c)continue;const n=q*16,X=M[n+12],Z=M[n+14];if(Math.abs(X-x)+Math.abs(Z-z)>e.b*1.5+1)continue;const r=t.r[c.a+q]/128*PI;cb(e.c,X,M[n+13],Z,C(r),S(r))}})}
  update(cam){if(!this.on)return;const p=cam.position,f=cam.getWorldDirection(this.dv||(this.dv=new T.Vector3())),L=this.last;if(Math.hypot(p.x-L[0],p.y-L[1],p.z-L[2])<.4&&f.x*L[3]+f.z*L[4]>.9995*Math.hypot(f.x,f.z)*Math.hypot(L[3],L[4])&&this.age++<3)return this.beasts(p,f);this.age=0;this.last=[p.x,p.y,p.z,f.x,f.z];
    for(const k in this.S)this.S[k].n=k[0]==='A'?this.S[k].n:0;const q=(Q.level?1:.55)*(Q.r||1),h=Math.hypot(f.x,f.z)||1,fx=f.x/h,fz=f.z/h,flat=h>.55,t=this.th;const g=p.y-terrainH(p.x,p.z);
    if(g<190*q)this.around(p.x,p.z,165*q,c=>{if(!c.n)return;const dx=(c.i+.5)*CE-p.x,dz=(c.j+.5)*CE-p.z,d=Math.hypot(dx,dz);if(d>165*q+24||flat&&d>44&&dx*fx+dz*fz<d*.42-30)return;const M=this.mat(c);
      for(let i=0;i<c.n;i++){const n=i*16,a=M[n+12]-p.x,b=M[n+14]-p.z,e=Math.hypot(a,b,M[n+13]-p.y),k=this.M[t.k[c.a+i]],r=this.R[k].r;if(e>r[2]*q)continue;if(flat&&e>14&&a*fx+b*fz<-6||e<14&&this.view&&this.blocks(M,n,this.M[t.k[c.a+i]],p))continue;let l=e<r[0]*q&&Q.level?0:e<r[1]*q?1:2;l=Math.min(l,this.G[k].g.length-1);this.put(this.S[k+l],M,n)}});
    for(const c of this.ce.values())if(c.M&&Math.abs((c.i+.5)*CE-p.x)+Math.abs((c.j+.5)*CE-p.z)>700)c.M=null;this.beasts(p,f);
    for(const k in this.S)if(k[0]!=='A')this.show(this.S[k])}
  show(e){const o=e.o;o.count=e.n;o.visible=e.n>0;if(e.n){const a=o.instanceMatrix;a.clearUpdateRanges();a.addUpdateRange(0,e.n*16);a.needsUpdate=true}}
  // hens, pigs and dogs: eight moments of their movement follow each other
  beasts(){for(const k in this.S)if(k[0]==='A')this.S[k].n=0;for(const[k,x,y,z,r,sd,ph,sc,lz=1]of this.bl||NONE){const g=this.G[k],l=ph[1]<11?0:1,e=this.S[k+((Math.floor(ph[0]*POSES)%POSES+POSES)%POSES*g.f+l)],c=C(r)*sc,s=S(r)*sc,m=this.bm||(this.bm=new Float32Array(16));m.set([c,0,-s,0,0,sc,0,0,s*lz,0,c*lz,0,x,y,z,1]);this.put(e,m,0)}for(const k in this.S)if(k[0]==='A')this.show(this.S[k])}
  folk(c){if(c.P)return c.P;const t=this.pe,P=c.P=[];for(let i=c.b;i<c.b+c.m;i++)P.push([this.h.people[t.k[i]],(c.i+t.x[i]/65536)*CE,t.y[i]*.004,(c.j+t.z[i]/65536)*CE,t.r[i]/128*PI,(i*.6180339+.37)%1,{st:1}]);c.P=P.filter(p=>!taken(p[1],p[3]));for(const p of c.P)p[2]=lift(p[1],p[3])??p[2];return c.P}
  at(w,s){const n=w.n,u=s/w.l*n,i=Math.floor(u)%n,f=u-Math.floor(u),P=w.P,a=i*3,b=(i+1)%n*3,c=(i+2)%n*3,d=(i+n-1)%n*3,x=P[c]-P[d],z=P[c+2]-P[d+2],l=Math.hypot(x,z)||1;return[P[a]+(P[b]-P[a])*f,P[a+1]+(P[b+1]-P[a+1])*f,P[a+2]+(P[b+2]-P[a+2])*f,x/l,z/l]}
  // the halter rope, slack between the pony's chin and the hand of the one who leads it
  rope([a,b,q],x,y,z,r,w){const o=this.ro||(this.ro=this.line()),e=o.count;if(e>=16)return;const X=[x+Math.sin(r)*.90*w,y+1.03*w,z+Math.cos(r)*.90*w],c=Math.cos(q),s=Math.sin(q),Y=[a+c*(.42-.26)-s*.02,y+.86,b-s*(.42-.26)-c*.02];o.setMatrixAt(e,new T.Matrix4().set(Y[0]-X[0],0,c,X[0],Y[1]-X[1],1,0,X[1],Y[2]-X[2],0,-s,X[2],0,0,0,1));o.count=e+1;o.instanceMatrix.needsUpdate=true}
  line(){const g=new T.TubeGeometry(new T.CatmullRomCurve3([0,.2,.4,.6,.8,1].map(t=>new T.Vector3(t,-.62*t*(1-t),0))),14,.009,5),o=new T.InstancedMesh(g,new T.MeshStandardMaterial({color:0x9a7c4a,roughness:1}),16);o.count=0;o.frustumCulled=false;o.castShadow=true;this.s.add(o);return o}
  // people: the nearest are the closely modelled ones, those behind them the earlier, lighter figures. put: how people.js draws those
  crowd(p,f,put,ni,dt,alt){this.t+=dt;this.bl=[];if(this.ro)this.ro.count=0;this.n=0;if(!this.on||ni>1||alt>150)return;const F=this.all.folk,q=(Q.level?1:.5)*(Q.r||1),R=135*q,L=[],t=this.t,few=ni?.35:1,see=(x,z,d)=>d<5||x*f.x+z*f.z>-d*.25;
    const v=this.view,vd=v?Math.hypot(v[0]-p.x,v[1]-p.z)||1:1,clear=(x,z,d)=>{if(!v||d>4.5)return true;const u=(x*(v[0]-p.x)+z*(v[1]-p.z))/vd,w=Math.abs(x*(v[1]-p.z)-z*(v[0]-p.x))/vd;return u<-.5||w>.6+.22*Math.max(0,u)||u>vd-1.5};
    this.around(p.x,p.z,R,c=>{if(!c.m)return;for(const o of this.folk(c)){const dx=o[1]-p.x,dz=o[3]-p.z,d=Math.hypot(dx,dz,o[2]+1-p.y);if(d>R||!see(dx,dz,d)||o[5]>few||!clear(dx,dz,d))continue;const b=BEAST[o[0]];if(b){if(d<60*q)this.bl.push([b[0],o[1],o[2],o[3],o[4]+(b[0]==='A_hen'?Math.floor(t*.11+o[5]*9)*1.7:0),o[5],[t/7*b[1]*4+o[5]*8,d],.94+o[5]*.12]);continue}L.push([d,o,0])}});
    for(const w of this.wa){if(w.bb[0]>p.x+R||w.bb[2]<p.x-R||w.bb[1]>p.z+R||w.bb[3]<p.z-R)continue;for(let i=w.a;i<w.a+w.m;i++){const o=this.mo[i];if(o[3]>few)continue;const s=(o[1]+t*w.v)%w.l,a=this.at(w,s);let x=a[0]+a[4]*o[2],z=a[2]-a[3]*o[2];const dx=x-p.x,dz=z-p.z,d=Math.hypot(dx,dz,a[1]+1-p.y);if(d>R||!see(dx,dz,d)||!clear(dx,dz,d))continue;if(d<1.3){const e=Math.hypot(dx,dz)||.1,m=(1.3-d)*.8;x+=dx/e*m;z+=dz/e*m}const y=Math.atan2(a[3],a[4]),b=BEAST[o[0]];if(b){const big=WITH[b[0]];if(d<(big?R:60*q)){const h=[s/STEP[o[0]],big?d*.6:d];this.bl.push([b[0],x,a[1],z,y,o[3],h,1]);if(big)this.bl.push([big,x,a[1],z,y,o[3],h,1])}continue}
      L.push([d,[o[0],x,a[1],z,y,o[3],o[4]],s+.001])}}
    for(const A of[this.all.gwa,this.all.dna,this.all.wro])if(A?.on)for(const h of A.herd){if(Math.hypot(h.x-p.x,h.z-p.z)>R*.8)continue;const G=h.s[120]/h.n;for(let i=0;i<h.n;i++){const s=t*h.v+i*G+.4*Math.sin(i*5.3),sd=(i*.6180339+.31)%1,[x,z,r]=h.at(s),y=h.h?h.h(x,z):h.y,d=Math.hypot(x-p.x,z-p.z,y+1-p.y);if(see(x-p.x,z-p.z,d)){const j=HERD[i%HERD.length],w=.94+sd*.1;this.bl.push([j<0?'A_pony':'A_coat'+'abcd'[j],x,y,z,r,sd,[s/STEP.pony,d],w,.88]);if(d<30&&F?.K.porter?.e)this.rope(h.at(s+1.5),x,y,z,r,w)}
      if(F?.K.porter?.e){const e=F.K.porter.e,c=.96+sd*.07,[a,b,q]=h.at(s+1.5),u=a+Math.cos(q)*.42,v=b-Math.sin(q)*.42,l=Math.hypot(u-p.x,v-p.z,h.y+1-p.y);if(see(u-p.x,v-p.z,l))F.put('porter',u,h.y,v,q,sd,s/(Math.abs(e.st)*c)*e.N%e.N,c,l,null,GROOM)}}}
    L.sort((a,b)=>a[0]-b[0]);const max=Q.level?Math.round(64*q):22;let n=0;for(const[d,o,s]of L){if(d<35)this.n++;const[k,k2]=PLAY[o[0]]||NONE;if(!k)continue;const e=F?.K[k]?.e;if(e&&n<max&&d<(Q.level?48:22)){n++;const c=.955+o[5]*.09;F.put(k,o[1],o[2],o[3],o[4],o[5],s?s/(Math.abs(e.st)*c)*e.N%e.N:(t*(10+o[5]*4)+o[5]*24)%(e.N/2),c,d,null,o[0].startsWith('ven')?SELL:OUT)}else put(k2,o[1],o[2],o[3],o[4],o[5],s?s*4.6:0,s?1:0,1,o[6])}}
}
const COAT=[[1.7,1.35,1.1,1.25],[.36,.38,.42,.5],[3.1,3.1,3.05,.12],[2.5,2.3,1.95,.8]],HERD=[-1,0,-1,1,2,-1,0,3,-1,1,0,2,-1]; // -1 bay, 0 chestnut, 1 black, 2 grey, 3 dun
const OUT={out:1},SELL={out:1,k:'seller'};
