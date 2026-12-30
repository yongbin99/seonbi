// The city wall about 1800 with its smaller gates, Hongjimun with its water gate, and the beacons on Namsan: models, and the people who guard, pass and walk there.
import * as T from 'three';
import {Palace} from './palace.js';
import {wallMats} from './jong.js';
import {ROBE} from './folk.js';
import {Q,terrainH} from './core.js';
import {LOC} from './garden.js';
import {GT,WG,BC,BY,MARK,plan,lengths,byGate,byFire,onWay} from './seong.js';
const PI=Math.PI,E=PI/2,EMPTY={col:[],fl:[],segs:null,lights:[],spots:[],spot:[]};
const EXT={dni:[10.4,5.4],sou:[8.7,4.9],hyh:[9.4,5.1],gwh:[8.7,4.9],chu:[8.2,4.7],sjg:[6.4,3.4],hji:[7.4,4.1],ogd:[13.6,3.8],bst:[1.8,1.8],bsf:[1.8,1.8],isa:[.2,.1],igy:[.2,.1],sye:[1.1,2.9],sta:[1.7,4.9,-4.9],stb:[1.7,4.3,-4.3],gdh:[4.6,2.9],flg:[2,.3],ntb:[1.4,.5],hut:[1.9,2.2],hha:[4.7,2.4],hhb:[3.6,2.4],crt:[1,2.2],jig:[.6,.7],jar:[3.6,2.6],fwd:[1,1.4],psn:[1.2,.9],wod:[2.6,.6]};
const MODL={a:5,b:5,h:2.5},CELL=32,ck=(i,j)=>i*4096+j;
export class Wal extends Palace{
  constructor(...a){super(...a);this.file='wal';this.trees=[]}
  plan(){const C=this.city,G={...C.gates,hongji:{...C.tangG}},P=plan(G);this.G=G;
    // two builders' marks on the face of the wall
    for(const[x,z,k,h]of MARK){let b=null,d=1e9;for(const q of C.ring){if(q.cut||q.wk)continue;const e=Math.hypot(q.x-x,q.z-z);if(e<d){d=e;b=q}}const y=b.out+h,o=1.80+.066*(b.walk-y)+.07,r=Math.atan2(b.nx,b.nz);P.push({k,x:b.x+b.nx*o,z:b.z+b.nz*o,r,y,t:'a'});this.mk=this.mk||{};this.mk[k]=b}
    for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  // every length of wall with the model it uses; lengths are kept with the part of the old wall that they cover
  async place(){this.pal=1;this.pv=[];const C=this.city;if(!this.mw)[this.mw,this.mwd]=wallMats();
    await this.build(EXT,'D_');
    for(const S of this.sites)if(/^(crt|jig|fwd|hut|psn|sye|hh|wod|jar)/.test(S.k)){const h=(a,b)=>terrainH(S.x+a*S.c+b*S.sn,S.z-a*S.sn+b*S.c),e=S.e[0],u=Math.atan2(h(e,0)-h(-e,0),2*e);if(Math.abs(u)<.14)for(const g of[...S.near,S.far,S.cast])if(g){g.rotation.set(0,S.r,u,'YXZ');g.updateMatrixWorld(true)}}
    this.ws=C.objs.filter(o=>o.wall&&o.wi!==undefined);const by=[new Map(),new Map()];for(const o of this.ws){o.seg=[];by[o.wr].set(o.wi,o)}
    this.grid=new Map();const need=new Set();[C.ring,C.tang].forEach((R,w)=>{for(const q of R)if(!q.wk&&!q.cut){const k=ck(Math.floor(q.x/CELL),Math.floor(q.z/CELL));(this.grid.get(k)||this.grid.set(k,[]).get(k)).push(q)}
      for(const s of lengths(R,!w)){const o=by[w].get(s.i-s.i%26);if(!o)continue;o.seg.push(s);need.add(s.k+s.t);
        // the battlement follows a gentle slope and climbs a steep one in steps
        const a=Math.abs(s.sl);s.p=a<.075?'a':a<.22?'b':'h';if(s.p!=='h')need.add((s.p=s.h<.5?'wpa':'wpb')+s.t);else need.add((s.p='wph')+s.t);s.st=a>=.075}});
    // one hidden copy of each model and direction holds the numbers; the lengths in view draw from it
    this.mods=new Map();for(const n of need){const k=n.slice(0,3),t=n[3];const S=this.site(1e7,0,0,0,['D_'+k],'D_'+k+'1',1,t,{});S.k='mod';S.cr=-1;S.e=null;this.mods.set(n,S);await nap()}
    this.lists();this.hs=[];this.garden_();this.clear(/^(목멱산 봉수대|홍지문 오간수문)$/,[0,0],0)}
  // ---- drawing the wall
  inst(src,mat,cap,cast){const g=new T.InstancedBufferGeometry();if(cast)g.setAttribute('position',src.attributes.position);else for(const q in src.attributes)g.setAttribute(q,src.attributes[q]);g.setIndex(src.index);for(const q of['wA','wB','wN','wK'])g.setAttribute(q,new T.InstancedBufferAttribute(new Float32Array(cap*4),4).setUsage(T.DynamicDrawUsage));g.instanceCount=0;g.boundingSphere=new T.Sphere(new T.Vector3(),1e5);
    const m=new T.Mesh(g,cast?new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:T.DoubleSide}):mat);m.frustumCulled=false;m.visible=false;if(cast){m.castShadow=true;m.customDepthMaterial=this.mwd;m.onBeforeShadow=()=>g.setDrawRange(0,Infinity);m.onBeforeRender=()=>g.setDrawRange(0,0)}else m.receiveShadow=true;this.s.add(m);return{m,g,cap,n:0}}
  lists(){this.unlist();this.L=new Map();this.wlast=null}
  unlist(l){if(!this.L)return;for(const[k,o]of this.L){if(l!==undefined&&k[4]!==l)continue;this.s.remove(o.m);for(const q of Object.keys(o.g.attributes))if(!/^w[ABNK]$/.test(q))o.g.deleteAttribute(q);o.g.index=null;o.g.dispose();if(o.m.material.isMeshBasicMaterial)o.m.material.dispose();this.L.delete(k)}}
  // l: 0 close, 1 far, 2 shadow only
  add(n,l,A,B,y0,y1,k){const key=n+l;let o=this.L.get(key);if(!o){const S=this.mods.get(n),src=(l?S.far:S.near[0])?.children[0].geometry;if(!src)return;o=this.inst(src,this.mw,64,l===2);this.L.set(key,o)}
    if(o.n>=o.cap){const old=o.g;o.cap*=2;for(const q of['wA','wB','wN','wK']){const a=new Float32Array(o.cap*4);a.set(old.attributes[q].array);old.setAttribute(q,new T.InstancedBufferAttribute(a,4).setUsage(T.DynamicDrawUsage))}}
    const t=o.g.attributes,i=o.n++*4;t.wA.array.set([A.x,y0,A.z,A.out],i);t.wB.array.set([B.x,y1,B.z,B.out],i);t.wN.array.set([A.nx,A.nz,B.nx,B.nz],i);t.wK.array.set(k,i)}
  fill(p,N){for(const o of this.L.values())o.n=0;const mix=(a,b,t)=>{const m=k=>a[k]+(b[k]-a[k])*t;return{x:m('x'),z:m('z'),nx:m('nx'),nz:m('nz'),out:m('out'),walk:m('walk')}};
    for(const o of this.ws){if(!(o.want<2)||!o.seg.length)continue;for(const s of o.seg){const d=Math.hypot(s.x-p.x,s.y-p.y,s.z-p.z),n=this.fine&&d<N,l=n?0:1,k=[.93+.13*s.h,s.h*7,5,0];this.add(s.k+s.t,l,s.A,s.B,s.A.walk,s.B.walk,k);const c=d<150;
        if(s.p==='wph'){const M=mix(s.A,s.B,.5);for(const[a,b]of[[s.A,M],[M,s.B]]){const m=(a.walk+b.walk)/2,e=(b.walk-a.walk)*.16,q=[k[0],k[1]+a.x,2.5,0];this.add('wph'+s.t,l,a,b,m-e,m+e,q);if(c)this.add('wph'+s.t,2,a,b,m-e,m+e,q)}}
        else{let u=s.A.walk,v=s.B.walk;if(s.st){const m=(u+v)/2,e=(v-u)*.12;u=m-e;v=m+e}this.add(s.p+s.t,l,s.A,s.B,u,v,k);if(c)this.add(s.p+s.t,2,s.A,s.B,u,v,k)}}}
    for(const o of this.L.values()){o.m.visible=o.n>0;o.g.instanceCount=o.n;for(const q of['wA','wB','wN','wK']){const a=o.g.attributes[q];a.clearUpdateRanges();a.addUpdateRange(0,o.n*4);a.needsUpdate=true}}}
  async detail(){await super.detail();if(this.fine)this.wlast=null}
  coarse(){if(!this.fine||this.busy)return;this.unlist('0');super.coarse();this.wlast=null}
  // rows of the old wall become a backing for the stones while this place is shown
  shrink(v){this.backing(v,q=>!q.wk&&!q.op);this.wlast=null}
  swap(){}
  set(v){if(!this.ready)return;super.set(v);this.props=this.props.filter(S=>S.k!=='mod');this.all.props();this.shrink(v);if(!v)for(const o of this.L.values())o.m.visible=false;this.flora?.addGarden(this,v)}
  wipe(){this.unlist();this.L=null;if(this.ws?.some(o=>o.wall.some(q=>q.np&&!q.wk)))this.shrink(false);this.mods=null;super.wipe()}
  gone(){return false}
  update(cam){if(!this.ready||!this.on)return;const p=cam.position,q=(Q.level?1:.55)*(Q.r||1),N=30*q;
    for(const S of this.sites){if(S.k==='mod')continue;const d=Math.hypot(S.x-p.x,S.z-p.z,S.y+3-p.y),e=d-S.rad,n=S.near.length>0&&e<this.nr(S,N)+(S.isN?4:0),sm=S.rad<5.6;S.isN=n;S.near.forEach(o=>o.visible=n);S.far.visible=!n&&d<1000*(Q.level?1:.6)&&(!sm||e<420*q);S.cast.visible=n||e<(sm?90:330)}
    let w=0;for(const[o]of this.old){const f=Math.hypot(o.x-p.x,o.z-p.z)>1000*(Q.level?1:.6)?1:2;if(o.nw!==f){o.nw=f;this.city.farDirty=true}}
    for(const o of this.ws)w=(w*3+o.want+1)%1000003;const l=this.wlast;if(!l||w!==l[3]||Math.hypot(p.x-l[0],p.y-l[1],p.z-l[2])>5){this.wlast=[p.x,p.y,p.z,w];this.fill(p,46*q)}}
  nr(S,N){return/^(dni|sou|hyh|gwh|chu|sjg|hji|ogd)$/.test(S.k)?N*1.45:/^bs/.test(S.k)?N*1.2:N*.75}
  // ---- where it is
  rd(x,z){let m=1e9;const i=Math.floor(x/CELL),j=Math.floor(z/CELL);if(this.grid)for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const q of this.grid.get(ck(i+a,j+b))||[]){const d=Math.hypot(q.x-x,q.z-z);if(d<m)m=d}return m}
  gap(x,z,h=0){let m=Math.max(0,Math.hypot(x-BC.x,z-BC.z)-30);for(const R of[this.city.ring,this.city.tang])for(let i=0;i<R.length;i+=4){const d=Math.hypot(R[i].x-x,R[i].z-z)-12;if(d<m&&!R[i].wk)m=d}return Math.hypot(Math.max(0,m),Math.max(0,h-12))}
  near(p){return this.gap(p.x,p.z)*1.6}
  zone(x,z,e){return!!byGate(x,z,e)||byFire(x,z,e)||this.rd(x,z)<12+e}
  inside(x,z){return this.on&&(!!byGate(x,z,8)||byFire(x,z,4))}
  bare(x,z){if(onWay(x,z,.3)||this.rd(x,z)<2.2)return true;const k=byGate(x,z,0);if(k){const[a,b]=GT[k].of(x,z);if(Math.abs(a)<13&&b>-21&&b<13&&k!=='sukjeong')return true}if(byFire(x,z,-7))return true;
    if(k||byFire(x,z,4))for(const S of this.sites||[])if(S.e){const dx=x-S.x,dz=z-S.z;if(Math.abs(dx)+Math.abs(dz)<S.rad*1.5&&Math.abs(dx*S.c-dz*S.sn)<S.e[0]+.7&&Math.abs(dx*S.sn+dz*S.c-(S.e[2]||0))<S.e[1]+.7)return true}return false}
  garden(x,z){return(byGate(x,z,2)||byFire(x,z,2)||this.rd(x,z)<2.6)&&this.bare(x,z)?2:0}
  // trees near the gates: pines on the hills, willows by the water, fruit trees in the valleys
  garden_(){const L={donui:[[24,-20,4,.95],[-25,14,1,1],[27,17,1,.85]],soui:[[24,-21,1,.9],[24,15,4,1],[-27,-14,2,.95]],hyehwa:[[24,-20,1,.95],[-24,15,1,.9],[26,14,2,1.05],[-28,-13,1,.8]],gwanghui:[[23,-20,1,.85],[26,15,4,1],[-24,14,4,.9]],changui:[[-22,-20,0,1.1],[-26,-14,1,1],[22,13,0,1],[-22,13,1,1.1],[26,-24,0,.95],[15,19,1,.9],[-15,20,0,1.05]],sukjeong:[[-13,-12,0,.95],[14,-14,1,1],[15,12,0,.9],[-14,13,1,1.05],[-20,6,0,1],[20,-7,1,.9]],hongji:[[-14,17,4,1.05],[-44,14,4,.95],[-43,-22,4,1],[30,-14,1,1],[24,16,1,.9],[36,-26,0,1]]},T_=[];
    for(const k in L)for(const[a,b,t,s]of L[k])T_.push([...GT[k].to(a,b),t,s]);for(const[a,b,t,s]of[[-29,-9,0,1.1],[31,-8,1,1],[-27,11,1,.95],[4,12,0,1.1],[29,14,0,.9]])T_.push([BC.x+a,BC.z+b,t,s]);
    this.trees=T_.map(([x,z,t,s],i)=>[x,terrainH(x,z)-.06,z,t,s,(i*.618034)%1])}
  at(k,a,b){return GT[k].to(a,b)}
  // where the list of places sets you down
  jump(id){const f=GT[id];if(id==='bongsu')return[BC.x+3,BC.z+11,0,[BC.x+2,BC.z-4,2.4],true];if(!f)return null;const s=id==='sukjeong',v=s?[2,-13]:id==='hongji'?[-9,21]:[-3,22];return[...f.to(...v),0,[...f.to(id==='hongji'?-6:0,0),s?2.6:4.6],true]}
  // a place on the wall walk near a point: d metres along the wall from there, q from the middle line outwards
  walk(x,z,d=0,q=0){const R=this.city.ring,n=R.length;let b=0,m=1e9;for(let i=0;i<n;i++){const e=Math.hypot(R[i].x-x,R[i].z-z);if(e<m&&!R[i].cut){m=e;b=i}}b=(b+Math.round(d/5)+n)%n;const r=R[b];return{x:r.x+r.nx*q,z:r.z+r.nz*q,y:r.walk,r:Math.atan2(r.nx,r.nz),i:b}}
  stand(F){let n=5;const still={porter:'servant',yangban:'student',boy:'student'},X=(x,z,yaw,k,dy,y)=>F.A.push([still[k]||k,x,y??null,z,yaw,(++n*.6180339)%1,this,dy]),G=this.G;
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},grd={k:'wguard'},cap={a:ROBE.blue,g:1,k:'wcap'},maid={a:[.95,.95,.92],b:[.55,.66,.70]},hemp={a:[.80,.72,.55],b:[.82,.75,.58],k:'wmourn'},bear={a:[.86,.80,.66],k:'wbear'},walkr={k:'wround'},stu={k:'wexam'},fire={k:'wfire'};
    const g=(id,k,a,b,yaw,dy,y)=>{const f=GT[id],[x,z]=f.to(a,b);X(x,z,f.r+yaw,k,dy,y)};
    for(const id in GT){const f=GT[id],T_=G[id].y+f.h,D_=f.D,s=id==='sukjeong';if(s){g(id,'guard',-2.6,-D_-1.6,PI,{k:'wshut'});g(id,'guard',2.4,-D_-1.4,PI+.2,{k:'wshut'});g(id,'official',4.6,-D_-3.4,-2.2,cap);g(id,'guard',-2,1,0,grd,T_);continue}
      for(const e of[-1,1]){g(id,'guard',e*(f.W*.5),D_+1.5,0,grd);g(id,'guard',e*(f.W*.46),-D_-1.6,PI,grd)}
      g(id,'official',8.6,-12.8,-1.2,cap);g(id,'guard',9.6,-20.4,-E,grd);g(id,'guard',-(f.W-1.6),D_-1.5,-.2,grd,T_);g(id,'guard',1.4,1.4,.1,grd,T_+.33);g(id,'official',-1.0,.8,.3,blue,T_+.33)}
    // travellers waiting, resting, reading the board, selling small things
    for(const[id,k,a,b,y,dy]of[['donui','porter',-6.4,14.2,2.6],['donui','elder',-7.6,-13.4,PI],['donui','yangban',-6.2,-13.2,PI],['donui','lady',6.2,13.4,-1.2,maid],['donui','servant',6.6,-20.6,-E],['soui','porter',-6.6,12.2,.4],['soui','elder',-7.4,-13.2,PI],['soui','lady',-7,-19.4,1.2,maid],['hyehwa','porter',7.6,13,-1.4],['hyehwa','yangban',-6,-13.4,PI],['hyehwa','merchant',-6.2,16.4,.6],['gwanghui','porter',7,11.8,.3],['gwanghui','lady',-9.4,-13.2,PI,maid],['gwanghui','elder',18.4,12,.2],['changui','elder',-6.4,12.2,.5],['changui','porter',6.4,11.6,.2],['changui','yangban',-4.6,-14.2,2.8],['hongji','porter',-3.6,-21,-.6],['hongji','elder',-7.4,-10,0],['hongji','merchant',4.4,12.4,-.8]])g(id,k,a,b,y,dy);
    // a yangban shows a friend the names on the board in Changuimun
    {const y=G.changui.y+5.33;g('changui','yangban',-.9,-1.0,.1,{k:'wnames'},y);g('changui','elder',.4,-1.3,-.15,{k:'wnames'},y)}
    // funerals leave by Gwanghuimun and Souimun; here the bearers have set the bier down
    for(const[id,o,q]of[['gwanghui',-7.4,17],['soui',7.6,16.6]]){for(const[a,b,y]of[[-1.7,-2.2,1.2],[-1.8,.3,1.6],[-1.7,2.3,1.9],[1.7,-1.9,-1.3],[1.8,.7,-1.6],[1.7,2.5,-2.0]])g(id,'porter',o+a,q+b,y,bear);g(id,'elder',o-.7,q-4.1,.2,hemp);g(id,'servant',o+.6,q-4.3,-.1,hemp);g(id,'lady',o-.1,q-5.3,.1,hemp);g(id,'servant',o+1.5,q-4.9,-.3,hemp)}
    // the beacon keepers
    {const b=(k,a,c,y,dy)=>X(BC.x+a,BC.z+c,y,k,dy);b('guard',18.3,.6,PI,fire);b('servant',16.4,-.4,2.4,fire);b('official',7.6,2.2,2.6,{...cap,k:'wfirecap'});b('porter',12.6,5.4,.2,fire);b('elder',21,4.4,PI+.2,fire);b('yangban',-7,3.4,2.7);b('elder',-6,3.9,2.9)}
    // sentries on the wall
    for(const[x,z,L]of[[-1330,170,[-60,70,150]],[-986,842,[-70,60]],[1849,-1986,[-65,75,160]],[2385,640,[-70,70,170]],[-1457,-2510,[-75,70]],[-164,-2836,[-55,60]],[2150,-900,[-130,90]],[397,1975,[-60,30]],[2030,1160,[-90,60]]])for(const d of L){const w=this.walk(x,z,d,.35);X(w.x,w.z,w.r+(n%3-1)*.25,'guard',grd,w.y+.02)}
    // people on foot. Through each gate and back
    const w=(id,pts,t,k,dy)=>F.walker(this,k,pts.map(q=>GT[id].to(...q)),t,{dy,low:true});
    for(const id of['donui','soui','hyehwa','gwanghui','changui']){const o={donui:[-6,24],soui:[1,26],hyehwa:[0,27],gwanghui:[.4,27],changui:[0,27]}[id],I=-28,p=[[1.1,I],[1.1,-16],[1.0,-6],[1.0,6],[1.2,13],[o[0]+1.2,o[1]],[o[0]-1.2,o[1]],[-1.2,13],[-1.0,6],[-1.0,-6],[-1.1,-16],[-1.1,I]];
      const L={donui:[['porter',.04],['officialw',.16,red],['yangban',.3],['woman',.42],['porter',.55],['porter',.68],['boy',.8],['woman',.92]],soui:[['porter',.05],['porter',.2],['woman',.36],['porter',.52],['boy',.68],['woman',.84]],hyehwa:[['porter',.06],['woman',.22],['yangban',.38],['porter',.55],['porter',.72],['woman',.88]],gwanghui:[['porter',.08],['woman',.27],['porter',.45],['yangban',.62],['porter',.85]],changui:[['yangban',.1],['porter',.33],['woman',.55],['porter',.8]]}[id];for(const[k,t,d]of L)w(id,p,t,k,d)}
    {const p=[[1.2,-34],[1.0,-12],[1.0,8],[5,12.4],[14,18.4],[26,26.6],[24.8,28.6],[13,20.6],[3.4,14.6],[-1.0,8],[-1.0,-12],[-1.2,-34]];for(const[k,t]of[['porter',.05],['yangban',.3],['porter',.5],['woman',.7],['porter',.86]])w('hongji',p,t,k)}
    // Sunseong: parties walk the round of the wall on a fine day, and candidates before an examination
    const R=this.city.ring,N=R.length,round=(x,z,d0,m,L)=>{const a=this.walk(x,z,d0).i,Q_=[];for(let i=0;i<=m;i+=2){const q=R[(a+i)%N];if(q.cut)break;Q_.push([q.x+q.nx*.15,q.z+q.nz*.15])}for(let i=Q_.length-1;i>=0;i--){const q=R[(a+i*2)%N];Q_.push([q.x-q.nx*.85,q.z-q.nz*.85])}for(const[k,t,dy]of L)F.walker(this,k,Q_,t,{dy})};
    round(2150,-900,-90,36,[['yangban',.05,walkr],['yangban',.062,walkr],['boy',.078,walkr],['yangban',.4,stu],['yangban',.412,stu],['yangban',.72,walkr]]);round(-1560,-1200,-90,36,[['yangban',.1,walkr],['yangban',.115,walkr],['boy',.13,walkr],['yangban',.6,stu]]);round(620,1950,-60,30,[['yangban',.2,walkr],['boy',.22,walkr]])}
}
const nap=()=>new Promise(r=>setTimeout(r));
