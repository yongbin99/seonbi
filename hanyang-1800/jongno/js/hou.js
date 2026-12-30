// The ordinary houses of the whole city: fourteen models, from a day labourer's hut to a high official's compound, each stored once and standing many hundred times.
import * as T from 'three';
import {Jongno,houMats,sheetsReady,T8,free} from './jong.js';
import {U,D,Q,terrainH,unpack,clamp,lerp} from './core.js';
const PI=Math.PI;
export const KINDS=['h0a','h0b','h1a','h1b','h2','h3','h4','h5','h6','h7','h8','h9','h10','h11'];
const FILE=Object.fromEntries(KINDS.map((k,i)=>[k,'hm'+String.fromCharCode(97+i)]));
const GOODS={h7:['g7r','g7c','g7p','g7v'],h8:['g8g','g8t','g8i','g8m'],h9:['g9c','g9p','g9f','g9s']},PLAIN=/^(h9|h8|h0b)$/; // models with writing on them are never mirrored
const EXT={h0a:[3.9,3.4],h0b:[3.9,3.4],h1a:[5.8,5.4],h1b:[5.8,5.2],h2:[6.8,6.4],h3:[6.8,6.9],h4:[8.4,7.8],h5:[9.7,10],h6:[16.6,16],h7:[4.6,3.4],h8:[4.8,3],h9:[6.9,3.4],h10:[6.7,5.6],h11:[6.3,4.9]};
const RAD=k=>Math.hypot(...EXT[k])*.86,fr=(a,k)=>(a*k)%1;
// poor scholars lived under Namsan, in the south of the city
export function kindOf(h){if(h.kd)return h.kd;const t=h[3],r=fr(h[5],31.7);return h.kd=t===0?(r<(h[1]>850&&h[1]<1700&&Math.hypot(h[0]-300,h[1]-1300)<900?.5:.12)?'h0b':'h0a'):t===1?(r<.36?'h1b':'h1a'):'h'+t}
// how a compound sits on the ground: the floors lie level and above the soil, walls and yard follow the slope. m: mirrored, y: height of the house, p: plane of the yard
export function seat(h){if(h.st)return h.st;const k=kindOf(h),[A,B]=EXT[k],c=Math.cos(h[2]),s=Math.sin(h[2]),n=2;let S0=0,Sx=0,Sz=0,Xx=0,Zz=0,top=-1e9;for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const u=A*i/n,v=B*j/n,y=terrainH(h[0]+u*c+v*s,h[1]-u*s+v*c);S0+=y;Sx+=y*u;Sz+=y*v;Xx+=u*u;Zz+=v*v;if(j<n)top=Math.max(top,y)}
  const m=!PLAIN.test(k)&&fr(h[5],7.13)<.5?-1:1;return h.st={m,c,s,y:Math.max(h[4],top-.13),p:[S0/25,clamp(Sx/Xx,-.4,.4),clamp(Sz/Zz,-.4,.4)]}}
// places on the thatch where a gourd vine may lie: x, height, z, slope to the front or the back
export const VINE={h0a:[[2.0,3.25,0.36,1],[0.8,3.43,0.06,1],[2.0,3.12,-2.64,-1],[-0.4,3.06,0.66,1],[-2.8,2.83,-2.94,-1],[-1.0,3.46,-2.04,-1],[0.8,2.83,0.96,1],[1.4,3.24,0.36,1]],h0b:[[1.42,3.28,-2.34,-1],[1.42,3.6,-1.74,-1],[-2.78,2.83,-2.94,-1],[0.82,3.09,0.66,1],[0.82,3.11,-2.64,-1],[0.22,3.44,0.06,1],[2.02,3.26,0.36,1],[-0.98,3.07,-2.64,-1]],h1a:[[-2.04,3.12,-4.34,-1],[-2.04,3.41,-1.34,1],[0.96,3.2,-1.04,1],[-0.24,3.11,-4.34,-1],[-0.24,3.43,-1.34,1],[-3.84,2.9,-0.74,1],[2.16,2.87,-4.64,-1],[-0.24,3.76,-1.94,1]],h1b:[[1.95,2.87,-4.65,-1],[-2.85,2.87,-4.65,-1],[0.75,2.87,-4.65,-1],[1.35,2.87,-0.45,1],[-1.05,3.0,-0.75,1],[1.95,3.09,-4.35,-1],[-1.65,3.45,-1.35,1],[-1.05,3.28,-4.05,-1]],h2:[[-0.64,3.8,-2.94,1],[-1.24,3.78,-2.94,1],[2.36,2.9,-1.44,1],[0.56,3.6,-4.74,-1],[-1.84,3.27,-2.04,1],[-1.24,3.78,-4.44,-1],[2.96,3.78,-2.94,1],[2.36,3.78,-4.44,-1]],h10:[[1.65,3.58,-2.25,1],[2.25,3.74,-2.55,1],[2.25,3.58,-2.25,1],[-3.15,3.59,-2.25,1],[2.25,3.7,-3.75,-1],[-1.35,3.58,-2.25,1],[0.45,3.61,-2.25,1],[-0.15,3.57,-4.05,-1]],h11:[[1.06,3.69,-2.94,-1],[-4.34,2.9,-0.24,1],[-0.14,3.35,-3.54,-1],[1.06,3.52,-3.24,-1],[-1.94,2.87,-0.24,1],[1.06,3.66,-1.44,1],[-2.54,3.51,-1.14,1],[-1.94,3.33,-3.54,-1]]};
// who is at home: figure, x, z, height of the floor, facing, how often
const HOME={h0a:[['servant',2.2,1.9,0,.3,.5],['lady',-1.7,-.2,.32,.4,.35]],h0b:[['reader',.15,-.75,.63,0,.75],['lady',-2.9,1.3,0,.6,.3]],h1a:[['lady',2.7,1.6,0,-.6,.45],['elder',1.42,-2.3,.6,.1,.3],['servant',-2.4,2.6,0,1.3,.3]],h1b:[['lady',-.9,1.7,0,2.6,.45],['servant',3.4,2.6,0,-1,.3]],h2:[['servant',1.3,2.4,0,1.2,.5],['lady',3.9,1.1,0,1.2,.4],['elder',1.6,-3.3,.6,.1,.3]],h3:[['lady',2.6,-3.5,.81,-.2,.4],['servant',.6,2.2,0,.5,.45],['student',-3.2,5.2,0,1.2,.25]],h4:[['lady',2.0,-4.8,.85,.2,.45],['servant',-3.2,1.9,0,-.7,.5],['yangban_',3.4,2.9,0,2.6,.35]],h5:[['lady',2.8,-6.5,.89,.1,.5],['servant',-1.2,2.8,0,.4,.5],['elder',2.6,5.6,0,3,.35]],h6:[['elder',-9.6,4.2,.97,.1,.7],['servant',.5,9.6,0,-.4,.8],['lady',6.6,-9.8,.92,0,.7],['servant',9.8,2.2,0,-1.2,.6],['buyer',-5.6,9.4,0,-2.7,.5]],h7:[['vendor',.1,.35,.3,.1,.9],['buyer',-1.2,1.9,0,2.9,.45]],h8:[['vendor',1.6,1.35,.4,.1,.9],['servant',-1.2,2.4,0,2.8,.45]],h9:[['merchant',1.0,1.2,.94,.1,.95],['buyer',1.7,3.4,0,2.9,.5]],h10:[['lady',3.6,2.7,0,1.9,.9],['buyer',-3.4,2.9,0,2.8,.7],['servant',.2,3.4,0,2.9,.7],['elder',-1.7,3.6,0,2.2,.5]],h11:[['servant',.6,2.9,0,1.2,.7],['lady',-3.6,1.2,0,.4,.4]]};
export class Hou extends Jongno{
  constructor(...a){super(...a);this.file='hou';this.fine=true;this.bb=null;this.kd={};this.pool={};this.live=[];this.q=[]}
  async load(step=()=>{}){if(this.ready||this.busy)return;this.busy=true;try{
    const[raw]=await Promise.all([unpack('hou').then(v=>{step(.5);return v}),sheetsReady(v=>step(.5+v*.3)),this.all.people(()=>{})]);this.open(raw);if(!this.m)[this.m,this.mi,this.dep]=houMats();
    this.lv=this.h.lv;this.info=this.h.info;this.gr={};for(const k in this.h.ground){const[o,n]=this.h.ground[k];this.gr[k]={a:T8(this.d,o,n*n,4),n}}
    this.L={};for(const k of KINDS){const e=this.L[k]={};[0,1].forEach(l=>{e[l]={};for(const z of['h','y']){const g=this.h.far[k][l][z];if(g)e[l][z]=this.own(g,k+l+z)}});if(KINDS.indexOf(k)%3===2)await new Promise(r=>setTimeout(r))}
    this.set0();this.d=this.gc=null;this.h={lq:this.h.lq};this.fine=true;this.ready=true;this.busy=false;step(1);this.set(!this.no)}catch(e){this.wipe();this.busy=false;throw e}}
  // ---- numbers of the models
  lit(o,n,A){const a=T8(this.d,o,n,16),q=this.h.lq,own=A===T.BufferAttribute&&this.lv,R=[0,1,2,3].map(()=>new Uint8Array(n*4));for(let i=0;i<n;i++)for(let k=0;k<16;k++)R[k>>2][i*4+(k&3)]=own?a[i*16+k]:q[k][a[i*16+k]];return R.map(r=>new A(r,4,true))}
  own(G,k){const a=this.geo(G,k),g=new T.BufferGeometry();for(const q of['position','normal','uv','aCol'])g.setAttribute(q,a[q]);g.setIndex(a.index);this.lit(G.l,G.nv,T.BufferAttribute).forEach((b,i)=>g.setAttribute('aH'+i,b));g.computeBoundingSphere();for(const t of[...Object.values(g.attributes),g.index])t.onUpload(free);return g}
  many(e,k){const a=this.geo(e.g,k),g=new T.InstancedBufferGeometry(),n=e.n,d=this.d;for(const z of['position','normal','uv','aCol'])g.setAttribute(z,a[z]);g.setIndex(a.index);const m=T8(d,e.m,n,9,Int16Array),o=T8(d,e.o,n,3,Uint16Array),c=T8(d,e.c,n,3),A=[0,1,2,3].map(()=>new Float32Array(n*3)),K=new Uint8Array(n*4);let R=0;const lo=e.lo,sz=e.sz,C=lo.map((v,i)=>v+sz[i]/2);
    for(let i=0;i<n;i++){for(let r=0;r<3;r++){for(let w=0;w<3;w++)A[w][i*3+r]=m[i*9+r*3+w]/32767*e.s;A[3][i*3+r]=lo[r]+o[i*3+r]/65535*sz[r];K[i*4+r]=c[i*3+r]}R=Math.max(R,Math.hypot(...C.map((v,r)=>A[3][i*3+r]-v)))}
    ['iA','iB','iC','iO'].forEach((z,w)=>g.setAttribute(z,new T.InstancedBufferAttribute(A[w],3)));g.setAttribute('iK',new T.InstancedBufferAttribute(K,4,true));this.lit(e.l,n,T.InstancedBufferAttribute).forEach((b,i)=>g.setAttribute('aH'+i,b));g.instanceCount=n;g.boundingSphere=new T.Sphere(new T.Vector3(...C),R+1.6);for(const t of[...Object.values(g.attributes),g.index])t.onUpload(free);return g}
  // ---- the many: one drawing list for every model, distance and mirror image
  set0(){this.S={};for(const k of KINDS)for(const l of[0,1])for(const m of[1,-1])for(const w of['','a','b']){if(l&&w==='a')continue;const e=this.S[k+l+m+w]={n:0,cap:l?(w?64:256):24,k,l,m,w,o:{}};this.mesh(e)}}
  mesh(e){const cast=!!e.w;for(const z in this.L[e.k][e.l]){let g=this.L[e.k][e.l][z];if(cast){let q=e.o[z]?.geometry;if(!q){q=new T.BufferGeometry();q.setAttribute('position',g.attributes.position);q.setIndex(g.index);q.boundingSphere=g.boundingSphere}g=q}const o=new T.InstancedMesh(g,cast?(this.cw||(this.cw=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:T.DoubleSide}))):this.m,e.cap);o.instanceMatrix.setUsage(T.DynamicDrawUsage);o.count=0;o.boundingSphere=new T.Sphere(new T.Vector3(),1e5);o.visible=false;o.frustumCulled=false;o.scale.x=e.m;o.updateMatrix();o.updateMatrixWorld(true);o.matrixAutoUpdate=false;
      if(cast){o.castShadow=true;o.customDepthMaterial=this.dep;const small=e.w==='b';o.onBeforeShadow=(r,ob,c,sc)=>g.setDrawRange(0,small&&sc.right<44?0:Infinity);o.onBeforeRender=()=>g.setDrawRange(0,0)}else o.receiveShadow=true;const old=e.o[z];if(old){this.s.remove(old);old.dispose()}this.s.add(o);e.o[z]=o}}
  begin(){for(const k in this.S)this.S[k].n=0;this.cand=[];}
  add(key,h,M){const e=this.S[key];if(e.n>=e.cap){const n=e.n,old={};for(const z in e.o)old[z]=e.o[z].instanceMatrix.array;e.cap*=2;this.mesh(e);for(const z in e.o)e.o[z].instanceMatrix.array.set(old[z])}for(const z in e.o)e.o[z].instanceMatrix.array.set(M[z],e.n*16);e.n++}
  // H, Y: house and yard in the city; h, y: the same for the drawing lists, which are themselves mirrored where the house is
  mats(h){if(h.hm)return h.hm;const{m,c,s,y,p}=seat(h),H_=[c*m,0,-s*m,0, 0,1,0,0, s,0,c,0, h[0],y,h[1],1],Y=[c*m,p[1]*m,-s*m,0, 0,1,0,0, s,p[2],c,0, h[0],p[0],h[1],1],f=A=>Float32Array.from(A,(v,i)=>i%4?v:v*m);return h.hm={H:H_,Y,h:f(H_),y:f(Y)}}
  push(h,q,d){const k=kindOf(h),m=seat(h).m,M=this.mats(h),r=this.rg;h.dn=q;if(q<r[0]+(h.isN?5:0)){this.cand.push(h);return}this.show(h,q<r[1]?0:1,q,k,m,M)}
  show(h,l,q,k=kindOf(h),m=seat(h).m,M=this.mats(h)){if(l<0)l=0;else this.add(k+l+m,h,M);if(l===0)this.add(k+'0'+m+(q<34?'a':'b'),h,M);else if(q<this.rg[2])this.add(k+'1'+m+'b',h,M)}
  end(){const max=Q.level?Math.round(9*(Q.r||1)):4;this.cand.sort((a,b)=>a.dn-b.dn);const near=new Set();this.cand.forEach((h,i)=>{const k=kindOf(h);if(i<max&&this.kd[k]?.near){near.add(h);this.show(h,-1,h.dn)}else{if(i<max)this.want(k);this.show(h,0,h.dn)}});
    for(const e of this.live)if(!near.has(e.h)){e.h.isN=0;e.h.e=null;e.g.forEach(g=>g.visible=false);this.pool[e.k].push(e)}this.live=this.live.filter(e=>near.has(e.h));for(const h of near)if(!h.e)this.close(h);
    for(const k in this.S){const e=this.S[k];for(const z in e.o){const o=e.o[z];o.count=e.n;o.visible=e.n>0;if(e.n){const a=o.instanceMatrix;a.clearUpdateRanges();a.addUpdateRange(0,e.n*16);a.needsUpdate=true}}}this.people()}
  // ---- the near: every part of the model, with its rooms and goods
  close(h){const k=kindOf(h),P=this.kd[k].near,gd=this.goods(h),pk=k+(gd||''),L=this.pool[pk]||(this.pool[pk]=[]);let e=L.pop();if(!e){const g=[new T.Group(),new T.Group()];g.forEach(o=>{o.matrixAutoUpdate=false;this.s.add(o)});for(const n of[k,...(gd?[gd]:[])])for(const[ge,mt,y]of P[n]){const o=new T.Mesh(ge,mt);o.receiveShadow=true;o.matrixAutoUpdate=false;g[y].add(o)}e={g,k:pk}}
    const M=this.mats(h);['H','Y'].forEach((z,i)=>{const g=e.g[i];g.matrix.fromArray(M[z]);g.visible=true;g.updateMatrixWorld(true)});e.h=h;h.e=e;h.isN=1;this.live.push(e)}
  goods(h){const g=GOODS[kindOf(h)];return g?g[h[3]===9?Math.abs(Math.floor((h[0]+4000)/52)+Math.floor((h[1]+4000)/60)*3)%4:(h[5]*9973|0)%4]:null}
  want(k){const e=this.kd[k];if(e||!this.ready||performance.now()<(this.bad||0))return;this.kd[k]={};this.q.push(k);this.pump()}
  async pump(){if(this.act)return this.act;return this.act=(async()=>{while(this.q.length){const k=this.q.shift();try{const raw=await unpack(FILE[k]),hl=new Uint32Array(raw,0,1)[0],H_=JSON.parse(new TextDecoder().decode(new Uint8Array(raw,4,hl)));if(!this.ready)break;this.d=new Uint8Array(raw,4+hl);this.gc=new Map();const near={};let t=performance.now();for(const n in H_.parts){const p=H_.parts[n],l=near[n]=[];for(const z of['h','y'])if(p[z])l.push([this.own(p[z],n+z),this.m,z==='y'?1:0]);let j=0;for(const e of p.i){l.push([this.many(e,n+j++),this.mi,e.y]);if(performance.now()-t>8){await new Promise(r=>setTimeout(r));t=performance.now()}}}this.kd[k]={near,at:performance.now()};this.city.last[0]=1e9}catch(e){console.error(e);this.kd[k]=null;this.bad=performance.now()+2e4}finally{this.d=this.gc=null}}this.act=null})()}
  // load the close models of the houses round one place before the visitor gets there
  prep(x,z){if(!this.ready||!this.on)return;for(const h of this.around(x,z,34))this.want(kindOf(h))}
  around(x,z,r){const o=[],i0=Math.floor((x-r)/128),i1=Math.floor((x+r)/128),j0=Math.floor((z-r)/128),j1=Math.floor((z+r)/128);for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++)for(const h of this.city.hc.get(i*8192+j)||[])if(!h.nw&&Math.hypot(h[0]-x,h[1]-z)<r+RAD(kindOf(h)))o.push(h);return o}
  // ---- walls, floors and lamps of one house, in its own place and mirror
  solid(h){if(h.hg)return h.hg;const k=kindOf(h),st=seat(h),gd=this.goods(h),I=[this.info[k],...(gd?[this.info[gd]]:[])],up=st.y-h[4],P=(u,v)=>st.p[0]+st.p[1]*u+st.p[2]*v-h[4],mx=(a,b)=>st.m>0?[a,b]:[-b,-a];const col=[],fl=[];
    for(const i of I){const F=i.fl;for(const b of i.col){const[a,c]=mx(b[0],b[2]),y=b[6]?P((a+c)/2,(b[1]+b[3])/2):up;col.push([a,b[1],c,b[3],b[4]+y,b[5]+y])}
      for(const f of F){const[a,c]=mx(f[0],f[2]),y=f[4]+(f[5]?P((a+c)/2,(f[1]+f[3])/2):up);fl.push([a,f[1],c,f[3],y]);if(!f[5]&&f[4]<1.1&&(c-a)*(f[3]-f[1])>3){let lo=1e9;for(const[u,v]of[[a-.6,0],[c+.6,0],[(a+c)/2,f[3]+.6],[(a+c)/2,f[1]-.6]])lo=Math.min(lo,terrainH(h[0]+u*st.c+(v||(f[1]+f[3])/2)*st.s,h[1]-u*st.s+(v||(f[1]+f[3])/2)*st.c)-h[4]);for(let n=1;n<5&&y-n*.45+.45-lo>.6;n++)fl.push([a-.32*n,f[1]-.32*n,c+.32*n,f[3]+.32*n,y-.45*n])}}}
    return h.hg={col,fl,segs:null,lights:I.flatMap(i=>i.lamps.map(l=>[l[0]*st.m,l[1]+up,l[2]])),spots:[],spot:[]}}
  people(){const F=this.all.folk;if(!F)return;F.A=F.A.filter(a=>a[6]!==this);for(const h of this.city.nearH){if(h.nw)continue;if(this.on)h.g=this.solid(h);if(h.dn>(Q.level?46:26))continue;const st=seat(h);(HOME[kindOf(h)]||[]).forEach(([w,x,z,y,a,f],i)=>{const u=fr(h[5]+i*.377+.05,13.7);if(u>f)return;const lx=x*st.m,wx=h[0]+lx*st.c+z*st.s,wz=h[1]-lx*st.s+z*st.c;F.A.push([w==='yangban_'?'buyer':w,wx,y?st.y+y:null,wz,h[2]+a*st.m,fr(u+.31,5.77),this])})}}
  kof(h){return kindOf(h)}
  st(h){return seat(h)}
  // the house of one kind nearest to a point; a place in its plan as a point in the city
  find(k,x,z){const c=this.fd||(this.fd={}),n=k+x+','+z;if(c[n])return c[n];let b=null,m=1e9;for(const h of D.houses)if(h[0]<5e4&&kindOf(h)===k){const d=Math.hypot(h[0]-x,h[1]-z);if(d<m){m=d;b=h}}return c[n]=b}
  at(h,u,v){const s=seat(h);return[h[0]+u*s.m*s.c+v*s.s,h[1]-u*s.m*s.s+v*s.c]}
  // ---- where it is, what it lights
  zone(x,z){return this.around(x,z,34).length>0}
  gap(x,z){return this.zone(x,z)?0:260}
  near(){return 0}
  inside(x,z){return this.on&&this.zone(x,z)}
  light(x,z,L){L.fill(0);L[0]=1;for(const h of this.around(x,z,1)){const st=seat(h),g=this.gr[kindOf(h)],n=g.n,m=n-1,H_=m/4,dx=x-h[0],dz=z-h[1],u=((dx*st.c-dz*st.s)*st.m+H_)*2,v=(dx*st.s+dz*st.c+H_)*2;if(u<0||v<0||u>m||v>m)continue;const o=(Math.round(u)*n+Math.round(v))*4,e=clamp(Math.min(u,v,m-u,m-v)/4,0,1),q=i=>(g.a[o+i]/255)**2*e;L[0]=Math.min(L[0],lerp(1,(g.a[o]/255)**2,e));for(let i=1;i<6;i++)L[i]=Math.max(L[i],q(3)*.6);L[6]=Math.max(L[6],q(1));L[7]=Math.max(L[7],q(2))}return L}
  bare(){return false}
  set(v){if(!this.ready)return;this.on=v;this.all.str.set(v);this.city.nh=v?this:null;if(!v){for(const h of D.houses)if(h.hg&&h.g===h.hg)h.g=null;for(const k in this.S)for(const z in this.S[k].o)this.S[k].o[z].visible=false;for(const e of this.live){e.h.isN=0;e.h.e=null;e.g.forEach(g=>g.visible=false);(this.pool[e.k]||(this.pool[e.k]=[])).push(e)}this.live=[];const F=this.all.folk;if(F)F.A=F.A.filter(a=>a[6]!==this)}this.city.last[0]=1e9}
  async detail(){}
  coarse(){}
  drop(){if(!this.ready||this.busy||this.act)return;this.set(false);this.all.str.drop();this.wipe();this.ready=false}
  free_(k){const e=this.kd[k];if(!e?.near)return;for(const p in this.pool)if(p.replace(/g\d.$/,'')===k){for(const x of this.pool[p])x.g.forEach(g=>this.s.remove(g));delete this.pool[p]}for(const n in e.near)for(const[g]of e.near[n])g.dispose();delete this.kd[k]}
  wipe(){for(const k in this.S||{})for(const z in this.S[k].o){const o=this.S[k].o[z];this.s.remove(o);o.dispose()}for(const k in this.L||{})for(const l of[0,1])for(const z in this.L[k][l])this.L[k][l][z].dispose();for(const k of Object.keys(this.kd))this.free_(k);this.S={};this.L={};this.live=[];this.pool={};this.kd={};this.q=[];this.d=this.gc=this.h=null}
  update(cam){if(!this.ready||!this.on)return;const q=(Q.level?1:.6)*(Q.r||1);this.rg=[17*q,85*q,300*q];
    // close models of a kind not seen for a while are let go
    if(++this.fc_%600===0&&!this.act){const t=performance.now(),use=new Set(this.live.map(e=>kindOf(e.h)));for(const k in this.kd){const e=this.kd[k];if(!e?.near)continue;if(use.has(k)||this.cand.some(h=>kindOf(h)===k))e.at=t;else if(t-e.at>(Q.level?9e4:2e4))this.free_(k)}}}
}
Hou.prototype.fc_=0;Hou.prototype.rg=[17,85,300];
