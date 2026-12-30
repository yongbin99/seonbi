// Geometry builder and the parametric Korean timber-frame kit: foundations, columns, brackets, curved tile/thatch roofs, rooms and furniture.
import * as T from 'three';
import {L,SC,lin,D,clamp,lerp,rng} from './core.js';
const S=Math.sin,C=Math.cos,PI=Math.PI;
export class G{
  constructor(limb){this.p=[];this.n=[];this.u=[];this.c=[];this.ix=[];this.l=limb?[]:null;this.limb=0;this.k=0;this.M=[1,0,0,0,0,1,0,0,0,0,1,0];this.st=[];this.col=[];this.fl=[];this.spots=[];this.lights=[]}
  push(x,y,z,ry=0,rx=0,rz=0,s=1){this.st.push(this.M);const a=C(ry),b=S(ry),c=C(rx),d=S(rx),e=C(rz),f=S(rz);
    // R = Ry*Rx*Rz
    const R=[(a*e+b*d*f)*s,(-a*f+b*d*e)*s,b*c*s, c*f*s,c*e*s,-d*s, (-b*e+a*d*f)*s,(b*f+a*d*e)*s,a*c*s],m=this.M,o=[];
    for(let i=0;i<3;i++){const p=m[i*4],q=m[i*4+1],r=m[i*4+2];o.push(p*R[0]+q*R[3]+r*R[6],p*R[1]+q*R[4]+r*R[7],p*R[2]+q*R[5]+r*R[8],p*x+q*y+r*z+m[i*4+3])}
    this.M=o;return this}
  pop(){this.M=this.st.pop();return this}
  tp(x,y,z){const m=this.M;return[m[0]*x+m[1]*y+m[2]*z+m[3],m[4]*x+m[5]*y+m[6]*z+m[7],m[8]*x+m[9]*y+m[10]*z+m[11]]}
  v(p,nx,ny,nz,u,v,c,lay){const m=this.M,x=p[0],y=p[1],z=p[2];this.p.push(m[0]*x+m[1]*y+m[2]*z+m[3],m[4]*x+m[5]*y+m[6]*z+m[7],m[8]*x+m[9]*y+m[10]*z+m[11]);
    let a=m[0]*nx+m[1]*ny+m[2]*nz,b=m[4]*nx+m[5]*ny+m[6]*nz,d=m[8]*nx+m[9]*ny+m[10]*nz;const l=Math.hypot(a,b,d)||1;this.n.push(a/l*127,b/l*127,d/l*127);this.u.push(u,v);this.c.push(c[0],c[1],c[2],lay/255);if(this.l)this.l.push(this.limb);return this.k++}
  // a,b,c,d counter-clockwise from outside. uv: undefined = metres, or [u0,v0,u1,v1] (v0 = top)
  quad(a,b,c,d,lay,col='#fff',uv,rotUV){const k=typeof col==='string'?lin(col):col;const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=d[0]-a[0],vy=d[1]-a[1],vz=d[2]-a[2];let nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;const nl=Math.hypot(nx,ny,nz);if(nl<1e-9){const w=[c[0]-a[0],c[1]-a[1],c[2]-a[2]];nx=uy*w[2]-uz*w[1];ny=uz*w[0]-ux*w[2];nz=ux*w[1]-uy*w[0]}
    let q;if(uv)q=[uv[0],uv[3],uv[2],uv[3],uv[2],uv[1],uv[0],uv[1]];else{const s=SC[lay]||1,lu=Math.hypot(ux,uy,uz)/s,lv=Math.hypot(vx,vy,vz)/s,o=(a[0]*.37+a[1]*.71+a[2]*.53)%1;q=rotUV?[o,o,o,o+lu,o+lv,o+lu,o+lv,o]:[o,-o,o+lu,-o,o+lu,-o-lv,o,-o-lv]}
    const i=this.v(a,nx,ny,nz,q[0],q[1],k,lay);this.v(b,nx,ny,nz,q[2],q[3],k,lay);this.v(c,nx,ny,nz,q[4],q[5],k,lay);this.v(d,nx,ny,nz,q[6],q[7],k,lay);this.ix.push(i,i+1,i+2,i,i+2,i+3);return this}
  // box from min corner + size. f: faces string among 'xXyYzZ' (lower = min side); default all but bottom
  box(x,y,z,w,h,d,lay,col,f='xXYzZ',rot){const X=x+w,Y=y+h,Z=z+d;const q=(a,b,c,e)=>this.quad(a,b,c,e,lay,col,(SC[lay]===0&&lay<40)?[0,0,1,1]:undefined,rot);
    const lng=w>=d&&w>=h?0:d>=h?2:1;if(rot===undefined&&(lay===8||lay===31))rot=null;
    const go=(ff,a,b,c,e,horizLong)=>{if(f.includes(ff)){if(rot===null)this.quad(a,b,c,e,lay,col,undefined,horizLong);else q(a,b,c,e)}};
    go('Z',[x,y,Z],[X,y,Z],[X,Y,Z],[x,Y,Z],lng===0);go('z',[X,y,z],[x,y,z],[x,Y,z],[X,Y,z],lng===0);go('X',[X,y,Z],[X,y,z],[X,Y,z],[X,Y,Z],lng===2);go('x',[x,y,z],[x,y,Z],[x,Y,Z],[x,Y,z],lng===2);go('Y',[x,Y,Z],[X,Y,Z],[X,Y,z],[x,Y,z],lng===0);go('y',[x,y,z],[X,y,z],[X,y,Z],[x,y,Z],lng===0);return this}
  cbox(cx,cy,cz,w,h,d,lay,col,f){return this.box(cx-w/2,cy-h/2,cz-d/2,w,h,d,lay,col,f||'xXyYzZ')}
  lathe(x,y,z,pr,seg,lay,col,cap=false){const k=typeof col==='string'?lin(col):col||lin('#fff'),s=SC[lay]||1;const rows=[];let vl=0;for(let j=0;j<pr.length;j++){const[r,h]=pr[j],a=pr[Math.max(0,j-1)],b=pr[Math.min(pr.length-1,j+1)];const dr=b[0]-a[0],dh=b[1]-a[1];if(j)vl+=Math.hypot(r-a[0],h-a[1]);const row=[];for(let i=0;i<=seg;i++){const t=i/seg*2*PI,cx=S(t),cz=C(t);row.push(this.v([x+cx*r,y+h,z+cz*r],cx*dh,-dr,cz*dh,i/seg*Math.max(1,Math.round(pr[0][0]*6.28/s)),-vl/s,k,lay))}rows.push(row)}
    for(let j=0;j<rows.length-1;j++)for(let i=0;i<seg;i++){const a=rows[j][i],b=rows[j][i+1],c=rows[j+1][i+1],d=rows[j+1][i];this.ix.push(a,b,c,a,c,d)}return this}
  cyl(x,y,z,r0,r1,h,seg,lay,col,cap=true){this.lathe(x,y,z,cap?[[r0,0],[r1,h],[r1*.98,h],[0,h]]:[[r0,0],[r1,h]],seg,lay,col);return this}
  // log between two points
  log(a,b,r,seg,lay,col,r1=r){const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],l=Math.hypot(dx,dy,dz);if(l<1e-4)return this;const w=[dx/l,dy/l,dz/l];let u=Math.abs(w[1])>.9?[1,0,0]:[0,1,0];let p=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const pl=Math.hypot(...p);p=p.map(v=>v/pl);const q=[w[1]*p[2]-w[2]*p[1],w[2]*p[0]-w[0]*p[2],w[0]*p[1]-w[1]*p[0]];const k=lin(col),s=SC[lay]||1;let A=[],B=[];
    for(let i=0;i<=seg;i++){const t=i/seg*2*PI,c=C(t),d=S(t),n=[p[0]*c+q[0]*d,p[1]*c+q[1]*d,p[2]*c+q[2]*d];A.push(this.v([a[0]+n[0]*r,a[1]+n[1]*r,a[2]+n[2]*r],...n,i/seg*r*6.28/s,0,k,lay));B.push(this.v([b[0]+n[0]*r1,b[1]+n[1]*r1,b[2]+n[2]*r1],...n,i/seg*r*6.28/s,l/s,k,lay))}
    for(let i=0;i<seg;i++)this.ix.push(A[i],A[i+1],B[i+1],A[i],B[i+1],B[i]);return this}
  // parametric surface with smooth normals; fn(i/nu, j/nv) -> [x,y,z,u,v]
  grid(nu,nv,fn,lay,col,flip){const P=[],k=lin(col);for(let j=0;j<=nv;j++){const r=[];for(let i=0;i<=nu;i++)r.push(fn(i/nu,j/nv));P.push(r)}const id=[];
    for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const a=P[j][Math.max(0,i-1)],b=P[j][Math.min(nu,i+1)],c=P[Math.max(0,j-1)][i],d=P[Math.min(nv,j+1)][i];const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=d[0]-c[0],vy=d[1]-c[1],vz=d[2]-c[2];let f=flip?-1:1;const q=P[j][i];id.push(this.v(q,(uy*vz-uz*vy)*f,(uz*vx-ux*vz)*f,(ux*vy-uy*vx)*f,q[3],q[4],k,lay))}
    const w=nu+1;for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*w+i,A=id[a],B=id[a+1],c=id[a+w+1],d=id[a+w];flip?this.ix.push(A,d,c,A,c,B):this.ix.push(A,B,c,A,c,d)}return this}
  art(key,a,b,c,d,col='#fff'){const r=D.art[key];if(!r)return this;const[W,H]=D.art._;return this.quad(a,b,c,d,L.art,col,[r[0]/W,r[1]/H,(r[0]+r[2])/W,(r[1]+r[3])/H])}
  // vertical art panel centred at x,y,z facing +z
  artp(key,x,y,z,w,h,col){return this.art(key,[x-w/2,y-h/2,z],[x+w/2,y-h/2,z],[x+w/2,y+h/2,z],[x-w/2,y+h/2,z],col)}
  // colliders in builder space
  solid(x0,z0,x1,z1,y0=-1,y1=3){const P=[this.tp(x0,y0,z0),this.tp(x1,y1,z1),this.tp(x0,y0,z1),this.tp(x1,y1,z0)];this.col.push([Math.min(...P.map(p=>p[0])),Math.min(...P.map(p=>p[2])),Math.max(...P.map(p=>p[0])),Math.max(...P.map(p=>p[2])),Math.min(P[0][1],P[1][1]),Math.max(P[0][1],P[1][1])]);return this}
  floor(x0,z0,x1,z1,y){const P=[this.tp(x0,y,z0),this.tp(x1,y,z1),this.tp(x0,y,z1),this.tp(x1,y,z0)];this.fl.push([Math.min(...P.map(p=>p[0])),Math.min(...P.map(p=>p[2])),Math.max(...P.map(p=>p[0])),Math.max(...P.map(p=>p[2])),P[0][1]]);return this}
  spot(x,y,z,r,role){const p=this.tp(x,y,z),m=this.M;this.spots.push([p[0],p[1],p[2],Math.atan2(m[2],m[10])+r,role]);return this}
  light(x,y,z){this.lights.push(this.tp(x,y,z));return this}
  geo(){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(this.p),3));g.setAttribute('normal',new T.BufferAttribute(new Int8Array(this.n),3,true));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(this.u),2));const c=new Uint8Array(this.c.length);for(let i=0;i<c.length;i++)c[i]=Math.round(clamp(this.c[i],0,1)*255);g.setAttribute('aCol',new T.BufferAttribute(c,4,true));if(this.l)g.setAttribute('aLimb',new T.BufferAttribute(new Float32Array(this.l),1));
    g.setIndex(this.k>65535?new T.BufferAttribute(new Uint32Array(this.ix),1):new T.BufferAttribute(new Uint16Array(this.ix),1));g.computeBoundingSphere();return g}
  get tris(){return this.ix.length/3}
}
// ================= palettes
export const ST={
  pal:{col:['#9c3b2c',L.paint],beam:'dan',lo:['#9c3b2c',L.paint],pl:['#fff',L.plaster],door:L.doorP,dc:'#fff',raf:'#2f7a68',end:'#e9dfc0',fly:true,ridge:['#f1ece0',L.plaster],round:true},
  red:{col:['#8c3a2b',L.paint],beam:'grn',lo:['#8c3a2b',L.paint],pl:['#efe6d2',L.plaster],door:L.door,dc:'#d98a72',raf:'#35715f',end:'#8c3a2b',fly:false,ridge:['#8f908c',L.smooth],round:true},
  off:{col:['#7d4230',L.paint],beam:'grn2',lo:['#7d4230',L.paint],pl:['#fff',L.plaster],door:L.door,dc:'#fff',raf:'#6d4a34',end:'#e2d8bc',fly:false,ridge:['#7f807d',L.smooth],round:true},
  plain:{col:['#f4dcbc',L.wood],beam:'wood',lo:['#f4dcbc',L.wood],pl:['#fff',L.plaster],door:L.door,dc:'#fff',raf:'#e6c8a4',end:'#c9ad8c',fly:false,ridge:['#7f807d',L.smooth],round:false},
  poor:{col:['#e0c4a0',L.wood],beam:'wood',lo:['#b39674',L.wood],pl:['#fff',L.mud],door:L.door,dc:'#e4d3b4',raf:'#d8b894',end:'#a88a68',fly:false,ridge:['#a08a5c',L.thatch],round:false}};
// ================= roofs
// hr: hip run (0 gable, >=B full hip). hole: lower-storey skirt width.
export function roof(g,o){
  const {W,D:DD,y,R,hr=0,lift=.5,out=.25,lod=0,st=ST.plain,col='#fff',hole=0,wallB=DD/2-1.2,wallA=W/2-1.2,vo=.35,pal=false,gab=true,jap=0}=o;
  const A=W/2,B=DD/2,H=Math.min(hr,B,A),kk=.30;
  const prof=s=>R*((1-s)-kk*s*(1-s)*1.15);
  const Yf=(x,z)=>{const ax=Math.min(1,Math.abs(x)/A),az=Math.min(1,Math.abs(z)/B);return lift*(Math.pow(ax,3.4)*Math.pow(az,3.0))};
  const ex=(x,z)=>out*Math.pow(Math.min(1,Math.abs(x)/A),4)*Math.pow(Math.min(1,Math.abs(z)/B),4);
  const P=(x,z,s)=>{const e=ex(x,z);return[x+Math.sign(x)*e,y+prof(s)+Yf(x,z),z+Math.sign(z)*e]};
  const s0=hole?1-hole/B:0,sg=H>0?1-H/B:1;
  const xe=s=>{const t=B*(1-s);return H>0&&t<H?A-t:A-H+(H>0?vo*Math.min(1,(t-H)/.4):0)};
  const cw=pal==='blue'?'#5f9fc8':col;
  const nu=lod>1?1:lod?6:Math.max(8,Math.round(W/1.6)),nv=lod>1?1:lod?3:5;
  // front and back slopes
  for(const sg_ of[1,-1]){const parts=H>0&&s0<sg?[[s0,sg],[sg,1]]:[[s0,1]];for(const[a,b]of parts){if(b-a<.01)continue;g.grid(nu,nv,(u,v)=>{const s=lerp(a,b,v),x=(u*2-1)*xe(s===sg&&b===sg&&H>0?s-1e-4:s)*sg_,p=P(x,sg_*s*B,s);return[p[0],p[1],p[2],(x)/2.4,s*B*1.12/2.4]},L.tile,cw,true)}}
  // side slopes
  if(H>0)for(const sd of[1,-1]){const m=hole?Math.min(hole,H):H;g.grid(lod>1?1:lod?4:Math.max(6,Math.round(DD/1.8)),nv,(u,v)=>{const t=m*(1-v),x=A-t,z=(u*2-1)*(B-t)*-sd,s=(B-t)/B,p=P(sd*x,z,s);return[p[0],p[1],p[2],z/2.4,-t*1.12/2.4]},L.tile,cw,true)}
  // gable triangles
  if(!hole&&H<B-.05&&gab){const zg=B-H,xg=A-H-(H>0?.02:vo+.25);for(const sd of[1,-1]){const n=lod?1:5;for(let i=0;i<n;i++)for(const q of[1,-1]){const a=i/n*zg,b=(i+1)/n*zg;const f=z=>y+prof(z/B)-.08;const bt=H>0?y+prof(zg/B)-.05:y-.15;const p1=[sd*xg,bt,q*a],p2=[sd*xg,bt,q*b],p3=[sd*xg,f(b),q*b],p4=[sd*xg,f(a),q*a];const cc=sd*q>0?[p2,p1,p4,p3]:[p1,p2,p3,p4];g.quad(...cc,H>0?(pal?L.redbrick:st.pl[1]):st.pl[1],H>0?(pal?'#d8c8b8':st.pl[0]):st.pl[0])}
    if(!lod){for(const q of[1,-1]){const n=5,m=H>0?zg+.1:B*.98,X=sd*(A-H+vo-(H>0?.04:.06));for(let i=0;i<n;i++){const a=i/n*m,b=(i+1)/n*m,f=z=>y+prof(z/B)+Yf(X,z);const w=.42;const q1=[X,f(a)-w,q*a],q2=[X,f(b)-w,q*b],q3=[X,f(b),q*b],q4=[X,f(a),q*a];const c=sd*q>0?[q2,q1,q4,q3]:[q1,q2,q3,q4];g.quad(...c,st.lo[1],pal?'#8c3527':st.raf)}}}}}
  if(lod>1){return}
  const edge=(fn,n,col2,h)=>{for(let i=0;i<n;i++){const a=fn(i/n),b=fn((i+1)/n);g.quad([a[0],a[1]-h,a[2]],[b[0],b[1]-h,b[2]],b,a,L.wood,col2)}};
  const ne=lod?6:14;const eh=.20;
  const eF=q=>u=>P((u*2-1)*A*q,B*q,1),eS=q=>u=>P(A*q,(1-u*2)*B*q,1);
  edge(eF(1),ne,'#5c5a56',eh);edge(eF(-1),ne,'#5c5a56',eh);if(H>0){edge(eS(1),ne,'#5c5a56',eh);edge(eS(-1),ne,'#5c5a56',eh)}
  // soffit
  const sy=y+prof(1)-eh;const wy=y+prof(wallB/B)-.32;
  const scol=pal?'#3b8570':st.raf,sl=pal||st===ST.red?L.paint:L.wood;
  const soff=(f,q,al,wl)=>g.grid(ne,1,(u,v)=>{const p=f(u),x=(u*2-1);const e=[p[0],p[1]-eh,p[2]],i=al?[clamp(p[0],-wallA,wallA),wy,q*wallB]:[q*wallA,wy,clamp(p[2],-wallB,wallB)];const w=v;return[lerp(e[0],i[0],w),lerp(e[1],i[1],w),lerp(e[2],i[2],w),u*W/2,v]},sl,st===ST.poor?'#8a7350':(pal?'#c9bfa4':'#d8ccb4'));
  soff(eF(1),1,true);soff(eF(-1),-1,true);if(H>0){soff(eS(1),1,false);soff(eS(-1),-1,false)}
  // ridges
  const rl=Math.max(0,A-H+(H>0?vo:0)),rc=st.ridge;const rh=pal?.55:.34,rw=pal?.34:.26;
  const strip=(f,n,w,h,c)=>{for(let i=0;i<n;i++){const a=f(i/n),b=f((i+1)/n);const dx=b[0]-a[0],dz=b[2]-a[2],l=Math.hypot(dx,dz)||1,px=-dz/l*w/2,pz=dx/l*w/2;const q=(p,s,t)=>[p[0]+px*s,p[1]+t,p[2]+pz*s];g.quad(q(a,1,-.1),q(b,1,-.1),q(b,1,h),q(a,1,h),c[1],c[0]);g.quad(q(b,-1,-.1),q(a,-1,-.1),q(a,-1,h),q(b,-1,h),c[1],c[0]);g.quad(q(a,1.25,h),q(b,1.25,h),q(b,-1.25,h),q(a,-1.25,h),L.smooth,'#4c4e4e')}const e=f(1),d=f(1-1/n);const dx=e[0]-d[0],dz=e[2]-d[2],l=Math.hypot(dx,dz)||1;g.push(e[0],e[1],e[2],Math.atan2(dx,dz));g.quad([-w*.62,-.12,.01],[w*.62,-.12,.01],[w*.62,h+.03,.01],[-w*.62,h+.03,.01],L.smooth,pal?'#e6e0d2':'#6b6d6b');g.pop()};
  if(!hole){const f=u=>{const x=(u*2-1)*rl;return[x,y+prof(0)+.16*Math.pow(Math.abs(u*2-1),2.5)*(pal?2:1),0]};if(rl>.3){strip(f,lod?2:8,rw,rh,rc);strip(u=>f(1-u),1,.01,.01,rc);
      for(const q of[1,-1]){const e=f(q>0?1:0);if(pal){g.box(e[0]-.22-(q>0?.2:0),e[1]+.1,-.2,.62,.95,.4,L.smooth,'#5b5f60','xXYzZ');g.box(e[0]-(q>0?.5:-.1),e[1]+.8,-.13,.4,.5,.26,L.smooth,'#55595a')}else g.box(e[0]-.1,e[1]+.05,-.16,.2,rh+.18,.32,L.smooth,'#55595a')}}
    else g.lathe(0,y+prof(0)-.15,0,[[.42,0],[.34,.35],[.24,.4],[.32,.62],[.22,.85],[.06,1.05],[0,1.1]],8,L.smooth,'#6a6d6c')}
  if(H>0||hole){for(const a of[1,-1])for(const b of[1,-1]){const m=hole||H;const fz=u=>{const t=m*(1-u),x=A-t,z=B-t,p=P(a*x,b*z,z/B);return[p[0],p[1]+.02,p[2]]};strip(fz,lod?2:6,rw*.9,rh*.72,rc);
      if(jap&&!lod)for(let i=0;i<jap;i++){const p=fz(.96-i*.055*(6/Math.max(4,m)));g.push(p[0],p[1]+rh*.72,p[2],Math.atan2(a,b));g.box(-.07,0,-.09,.14,.24,.18,L.smooth,'#6a5f52');g.lathe(0,.24,.02,[[.07,0],[.08,.07],[0,.15]],5,L.smooth,'#6a5f52');g.pop()}
      if(!hole&&H<B-.05&&gab){const X=a*(A-H+vo-.16),zg=B-H;strip(u=>[X,y+prof(u*zg/B)+.02,b*u*zg],lod?1:4,rw*.85,rh*.6,rc)}}
    if(hole){const X=A-hole,Z=B-hole,yy=y+prof(s0)+.02;strip(u=>[(u*2-1)*X,yy,Z],1,.3,.34,rc);strip(u=>[(1-u*2)*X,yy,-Z],1,.3,.34,rc);strip(u=>[X,yy,(1-u*2)*Z],1,.3,.34,rc);strip(u=>[-X,yy,(u*2-1)*Z],1,.3,.34,rc)}}
  else if(!lod){for(const a of[1,-1])for(const b of[1,-1])strip(u=>{const z=u*B;return[a*(A+vo-.45),y+prof(u)+Yf(A,z)+.02,b*z]},4,rw*.8,rh*.55,rc)}
  if(lod)return;
  // convex tile rows + end discs
  const pitch=.30,tc=pal==='blue'?'#5f9fc8':col;
  const row=(pt,s1,s2,seg)=>{const r=.082;let pv=null;for(let j=0;j<=seg;j++){const s=lerp(s1,s2,j/seg),q=pt(s);const c=[q.a,q.b,q.c,q.d];if(pv)for(let k=0;k<3;k++)g.quad(c[k],c[k+1],pv[k+1],pv[k],L.tile,tc,[q.u-.02+k*.013,s*B/2.4-.25/seg*0-(s2-s1)/seg*B*1.12/2.4,q.u-.007+k*.013,s*B*1.12/2.4]);pv=c}
    if(s2>.999){const q=pt(1);g.push(...q.m,q.ry);g.quad([-r*1.15,-.07,.015],[r*1.15,-.07,.015],[r*.9,.10,.015],[-r*.9,.10,.015],L.smooth,pal==='blue'?'#7fb4d0':'#8d918f');g.pop()}};
  const rN=Math.floor(A/pitch-.5);
  for(const q of[1,-1])for(let i=-rN-1;i<=rN;i++){const x=(i+.5)*pitch;let a=s0;const ax=Math.abs(x);if(H>0&&ax>A-H+vo-.1)a=Math.max(a,1-(A-ax)/B);if(a>.98)continue;const f=s=>{const p=k=>{const h=P(x+k,q*s*B,s);return h};const r=.082,m=P(x,q*s*B,s);const l=[m[0]-r*q,m[1],m[2]],ll=[m[0]-r*.55*q,m[1]+r*.85,m[2]],rr=[m[0]+r*.55*q,m[1]+r*.85,m[2]],R_=[m[0]+r*q,m[1],m[2]];return{a:l,b:ll,c:rr,d:R_,u:(i+.5)*pitch/2.4,m,ry:q>0?0:PI}};row(f,a,1,5)}
  if(H>0){const zN=Math.floor(B/pitch-.5);for(const q of[1,-1])for(let i=-zN-1;i<=zN;i++){const z=(i+.5)*pitch,az=Math.abs(z);const m=hole||H;let t0=Math.min(m,B-az);if(t0<.12)continue;const f=s=>{const t=(1-s)*B,p=P(q*(A-t),z,s);const r=.082;return{a:[p[0],p[1],p[2]+r*q],b:[p[0],p[1]+r*.85,p[2]+r*.55*q],c:[p[0],p[1]+r*.85,p[2]-r*.55*q],d:[p[0],p[1],p[2]-r*q],u:(i+.5)*pitch/2.4,m:p,ry:q*PI/2}};row(f,1-t0/B,1,4)}}
  // rafters
  const sp=pal?.36:.34,rr=pal?.085:.065;const raf=(o_,i_)=>{const m=pal||st.fly?.70:1;const oo=[lerp(i_[0],o_[0],m),lerp(i_[1],o_[1]-.10,m),lerp(i_[2],o_[2],m)];g.log(i_,oo,rr,5,sl,st.raf);const dx=oo[0]-i_[0],dz=oo[2]-i_[2];g.push(oo[0],oo[1],oo[2],Math.atan2(dx,dz));g.quad([-rr,-rr,.012],[rr,-rr,.012],[rr,rr,.012],[-rr,rr,.012],L.smooth,st.end);if(st.fly){g.box(-.045,.06,-.35,.09,.10,.36+.30*Math.hypot(o_[0]-i_[0],o_[2]-i_[2])*.93,L.paint,'#2f7a68','xXyZ');g.quad([-.045,.06,.02+.30*Math.hypot(o_[0]-i_[0],o_[2]-i_[2])*.93],[.045,.06,.02+.30*Math.hypot(o_[0]-i_[0],o_[2]-i_[2])*.93],[.045,.16,.02+.30*Math.hypot(o_[0]-i_[0],o_[2]-i_[2])*.93],[-.045,.16,.02+.30*Math.hypot(o_[0]-i_[0],o_[2]-i_[2])*.93],L.smooth,'#c8543c')}g.pop()};
  const nR=Math.floor(W/sp);for(const q of[1,-1])for(let i=0;i<=nR;i++){const p=eF(1)(i/nR);const o_=[p[0],p[1]-eh-.02,p[2]*q];const l=Math.abs(p[0])>wallA;raf(o_,[clamp(p[0],-wallA,wallA)+(l?0:0),wy-.02,q*wallB])}
  if(H>0){const nS=Math.floor(DD/sp);for(const q of[1,-1])for(let i=0;i<=nS;i++){const p=eS(1)(i/nS);raf([p[0]*q,p[1]-eh-.02,p[2]],[q*wallA,wy-.02,clamp(p[2],-wallB,wallB)])}}
}
export function thatch(g,o){const {W,D:DD,y,R,lod=0,col='#fff'}=o;const A=W/2,B=DD/2,th=.34;const pw=3.2;
  const pt=(u,v)=>{ // superellipse plan, bulging profile. u around, v from crown to eave
    const t=u*2*PI,c=C(t),s=S(t),e=2/pw;let x=Math.sign(c)*Math.pow(Math.abs(c),e),z=Math.sign(s)*Math.pow(Math.abs(s),e);const rl=Math.max(0,A-B)/A;const kx=lerp(rl*Math.min(1,Math.abs(x)*1.0),1,v);return[x*(v<1e-3?rl*Math.abs(x)**.2:lerp(rl,1,v))*A,y+R*(1-Math.pow(v,1.75))*(.98),z*v*B,0,0]};
  const nu=lod>1?10:lod?20:36,nv=lod>1?2:lod?3:7;
  g.grid(nu,nv,(u,v)=>{const p=pt(u,v);const w=Math.abs(C(u*2*PI))>.72?p[2]:p[0];return[p[0],p[1]+(lod?0:.03*S(u*61+v*9)*v),p[2],w/2,v*B*1.2/2]},L.thatch,col,true);
  g.grid(nu,1,(u,v)=>{const p=pt(u,1);return[p[0]*(1-.02*v),p[1]-th*v,p[2]*(1-.02*v),u*(W+DD)*2/2,v*.2]},L.thatch,'#b09a72',true);
  if(lod>1)return;g.grid(nu,1,(u,v)=>{const p=pt(u,1);return[p[0]*(.98-.3*v),p[1]-th+.12*v,p[2]*(.98-.3*v),u*8,v]},L.thatch,'#6f5c3e',true);
  if(lod)return;
  // straw-rope net and braided ridge cap
  const h=(x,z)=>{const vx=Math.max(0,(Math.abs(x)-(A-B)))/B,vz=Math.abs(z)/B;const v=Math.min(1,Math.pow(vx**pw+vz**pw,1/pw));return y+R*(1-Math.pow(v,1.75))*.98+.035};
  const rope=(a,b)=>{const n=7;let p=null;for(let i=0;i<=n;i++){const x=lerp(a[0],b[0],i/n),z=lerp(a[1],b[1],i/n),q=[x,h(x,z),z];if(p)g.log(p,q,.016,3,L.thatch,'#8d7544');p=q}};
  const nx=Math.round(W/.95);for(let i=1;i<nx;i++){const x=-A+i*W/nx,lim=Math.abs(x)>A-B?B*Math.pow(Math.max(0,1-((Math.abs(x)-(A-B))/B)**pw),1/pw):B;if(lim>.4)rope([x,-lim*.97],[x,lim*.97])}
  const nz=Math.round(DD/1.0);for(let i=1;i<nz;i++){const z=-B+i*DD/nz,lim=A-B+B*Math.pow(1-Math.abs(z/B)**pw,1/pw);rope([-lim*.97,z],[lim*.97,z])}
  const rl=A-B+.35;for(let i=0;i<Math.round(rl*2/.28);i++){const x=-rl+i*.28;g.cbox(x+.14,y+R+.03,0,.27,.13,.62,L.thatch,i%2?'#c9b27c':'#a8925f','xXYzZ')}
}
// ================= walls & panels (unit panel facing +z, at z=0, x0..x1, y0..y1)
export function panel(g,x0,x1,y0,y1,kind,st,lod,o={}){
  const w=x1-x0,h=y1-y0,[pc,pl]=st.pl,[cc,cl]=st.col;
  const both=(a,b,c,d,l,k,uv)=>{g.quad(a,b,c,d,l,k,uv);if(!lod)g.quad([b[0],b[1],b[2]-.07],[a[0],a[1],a[2]-.07],[d[0],d[1],d[2]-.07],[c[0],c[1],c[2]-.07],o.in||l===L.mud?(l===pl?L.hanji:l):l,k,uv)};
  const doors=(a,b,yb,yt,open)=>{const n=Math.max(1,Math.round((b-a)/.82)),dw=(b-a)/n;for(let i=0;i<n;i++){const X=a+i*dw;const op=open&&(n<=2?i===0||n===1:i===Math.floor((n-1)/2)||i===Math.floor(n/2));
      if(op&&!lod){const left=i<n/2;g.push(left?X:X+dw,0,0,left?-1.75:1.75);const xx=left?0:-dw;both([xx,yb,.03],[xx+dw,yb,.03],[xx+dw,yt,.03],[xx,yt,.03],st.door,st.dc,[0,0,1,1]);g.pop()}
      else if(!op){both([X,yb,.02],[X+dw,yb,.02],[X+dw,yt,.02],[X,yt,.02],st.door,st.dc,[0,0,1,1]);if(!lod)g.solid(X,-.1,X+dw,.1,yb,yt)}
      else g.quad([X,yb,-.4],[X+dw,yb,-.4],[X+dw,yt,-.4],[X,yt,-.4],L.smooth,'#2a241e')}};
  const lintel=yt=>{if(yt<y1-.05){both([x0,yt,0],[x1,yt,0],[x1,y1,0],[x0,y1,0],pl,pc);if(!lod)g.box(x0,yt-.02,-.09,w,.13,.2,cl,cc,'YyzZ')}};
  if(kind==='wall'){both([x0,y0,0],[x1,y0,0],[x1,y1,0],[x0,y1,0],pl,pc);if(!lod){g.box(x0,y0+h*.36,-.09,w,.12,.2,cl,cc,'YyzZ');if(o.base)both([x0,y0,.03],[x1,y0,.03],[x1,y0+h*.36,.03],[x0,y0+h*.36,.03],o.base,'#fff')}g.solid(x0,-.12,x1,.12,y0-.6,y1)}
  else if(kind==='brick'){both([x0,y0,0],[x1,y0,0],[x1,y0+h*.62,0],[x0,y0+h*.62,0],L.brick,'#fff');both([x0,y0+h*.62,0],[x1,y0+h*.62,0],[x1,y1,0],[x0,y1,0],pl,pc);g.solid(x0,-.12,x1,.12,y0-.6,y1)}
  else if(kind==='win'){const a=x0+w*.22,b=x1-w*.22,s=y0+h*.30,t=Math.min(y1-.15,y0+1.75);both([x0,y0,0],[x1,y0,0],[x1,s,0],[x0,s,0],pl,pc);both([x0,s,0],[a,s,0],[a,t,0],[x0,t,0],pl,pc);both([b,s,0],[x1,s,0],[x1,t,0],[b,t,0],pl,pc);both([a,s,.03],[b,s,.03],[b,t,.03],[a,t,.03],L.door2,st.dc,[0,0,1,.7]);if(!lod){g.box(a-.06,s-.08,-.09,b-a+.12,.09,.22,cl,cc,'YyzZxX')}g.solid(x0,-.12,x1,.12,y0-.6,y1);lintel(t)}
  else if(kind==='door'||kind==='open1'){const t=Math.min(y1-.1,y0+(o.dh||1.95));doors(x0,x1,y0,t,kind==='open1');lintel(t);if(!lod)g.box(x0,y0-.12,-.1,w,.13,.24,cl,cc,'YyzZ')}
  else if(kind==='sdoor'||kind==='sopen'){ // single leaf in a plastered wall
    const dw=Math.min(.92,w*.5),a=x0+w/2-dw/2,b=a+dw,t=Math.min(y1-.1,y0+1.75);both([x0,y0,0],[a,y0,0],[a,t,0],[x0,t,0],pl,pc);both([b,y0,0],[x1,y0,0],[x1,t,0],[b,t,0],pl,pc);doors(a,b,y0,t,kind==='sopen');lintel(t);g.solid(x0,-.12,a,.12,y0-.6,y1);g.solid(b,-.12,x1,.12,y0-.6,y1);if(!lod){g.box(a-.07,y0,-.09,.07,t-y0,.2,cl,cc,'xXzZ');g.box(b,y0,-.09,.07,t-y0,.2,cl,cc,'xXzZ')}}
  else if(kind==='plank'){both([x0,y0,0],[x1,y0,0],[x1,y1,0],[x0,y1,0],L.plank,o.pc||'#a88d70');g.solid(x0,-.12,x1,.12,y0-.6,y1)}
  else if(kind==='pdoor'){const t=Math.min(y1-.1,y0+2);const m=(x0+x1)/2,dw=Math.min(.95,w/2-.05);both([x0,y0,0],[m-dw,y0,0],[m-dw,t,0],[x0,t,0],L.plank,'#a88d70');both([m+dw,y0,0],[x1,y0,0],[x1,t,0],[m+dw,t,0],L.plank,'#a88d70');for(const q of[-1,1]){if(lod){g.quad([m,y0,-.3],[m+q*dw,y0,-.3],[m+q*dw,t,-.3],[m,t,-.3],L.smooth,'#2a241e');continue}g.push(m+q*dw,0,0,q*1.7);g.box(q>0?-dw:0,y0,-.03,dw,t-y0,.06,L.plank,'#8c7257','xXYzZ');g.pop()}lintel(t);g.solid(x0,-.12,m-dw,.12,y0-.6,y1);g.solid(m+dw,-.12,x1,.12,y0-.6,y1)}
  else if(kind==='shelf'){}
}
export function beamStrip(g,x0,x1,y,hh,z,st,lod){ // decorated tie beam facing +z
  const w=x1-x0;if(st.beam==='dan'){const n=Math.max(1,Math.round(w/3.2));for(let i=0;i<n;i++){const a=x0+w*i/n,b=x0+w*(i+1)/n;g.quad([a,y,z],[b,y,z],[b,y+hh,z],[a,y+hh,z],L.dan,'#fff',[0,0,1,1])}g.quad([x0,y,z-.24],[x1,y,z-.24],[x1,y,z],[x0,y,z],L.paint,'#2f7a68');g.quad([x1,y,z-.24],[x0,y,z-.24],[x0,y+hh,z-.24],[x1,y+hh,z-.24],L.dan,'#fff',[0,0,1,1])}
  else{const c=st.beam==='grn'?'#3a7563':st.beam==='grn2'?'#4d7d6b':st.col[0];g.box(x0,y,z-.22,w,hh,.22,st.beam==='wood'?L.wood:L.paint,c,'yYzZ')}}
// ================= furniture
export const F={
  screen(g,x,z,r,keys,h=1.55,y=0,pw=.5){const n=keys.length;g.push(x,y,z,r);let px=-n*pw*.46;for(let i=0;i<n;i++){const a=(i%2?-1:1)*.32;const dx=pw*C(a),dz=-pw*S(a);const z0=i%2?-pw*S(.32):0;g.quad([px,0,z0],[px+dx,0,z0+dz],[px+dx,h,z0+dz],[px,h,z0],L.cloth,'#2c3c52');g.art(keys[i],[px+.03,.12,z0+.012],[px+dx-.03,.12,z0+dz+.012],[px+dx-.03,h-.06,z0+dz+.012],[px+.03,h-.06,z0+.012]);g.quad([px+dx,0,z0+dz-.03],[px,0,z0-.03],[px,h,z0-.03],[px+dx,h,z0+dz-.03],L.hanji,'#cfc3a4');px+=dx}g.pop()},
  chest(g,x,z,r,w=.95,h=.85,d=.42,c='#6b3f28',tiers=2){g.push(x,0,z,r);g.box(-w/2,.09,-d/2,w,h,d,L.paint,c,'xXyYzZ');for(const q of[-1,1])g.box(q*w/2-(q>0?.06:0),0,-d/2,.06,.1,d,L.paint,c);for(let t=0;t<tiers;t++){const y=.09+h*t/tiers,hh=h/tiers;g.box(-w/2,y+hh-.03,d/2,w,.03,.012,L.paint,'#3e2416');g.quad([-.10,y+hh*.35,d/2+.014],[.10,y+hh*.35,d/2+.014],[.10,y+hh*.75,d/2+.014],[-.10,y+hh*.75,d/2+.014],L.smooth,'#c8a04a');for(const q of[-1,1])for(const e of[.2,.7])g.quad([q*w*.42-.05,y+hh*e-.04,d/2+.013],[q*w*.42+.05,y+hh*e-.04,d/2+.013],[q*w*.42+.05,y+hh*e+.06,d/2+.013],[q*w*.42-.05,y+hh*e+.06,d/2+.013],L.smooth,'#b8923e')}g.solid(-w/2,-d/2,w/2,d/2,0,h);g.pop()},
  quilts(g,x,y,z,r,n=4){const c=['#b8443c','#3d6b9a','#e2d7b8','#5a8f5a','#c98f3c','#8a4a78'];g.push(x,y,z,r);for(let i=0;i<n;i++)g.box(-.38,i*.13,-.2,.76,.12,.4,L.cloth,c[(i+Math.abs(x*7|0))%6]);g.pop()},
  desk(g,x,z,r,book=true){g.push(x,0,z,r);g.box(-.42,.26,-.16,.84,.035,.32,L.paint,'#7a4a2c','xXyYzZ');for(const q of[-1,1])g.box(q*.36-.02,0,-.14,.04,.27,.28,L.paint,'#7a4a2c');if(book){g.art('page',[-.2,.301,.12],[.2,.301,.12],[.2,.301,-.14],[-.2,.301,-.14])}g.pop()},
  writing(g,x,z,r){g.push(x,0,z,r);g.box(-.17,0,-.12,.34,.12,.24,L.paint,'#5c3420');g.box(-.09,.12,-.07,.12,.03,.17,L.smooth,'#26262a');g.lathe(.1,.12,0,[[.045,0],[.05,.13],[.045,.13]],8,L.smooth,'#dfe6e4');for(let i=0;i<4;i++)g.log([.1,.18,0],[.1+.04*S(i*1.7),.42,.04*C(i*1.7)],.006,4,L.wood,'#c9a878');g.pop()},
  boryo(g,x,z,r,w=1.9){g.push(x,0,z,r);g.box(-w/2,0,-.38,w,.09,.76,L.cloth,'#3f5f86');g.box(-w/2+.08,.09,-.32,w-.16,.012,.64,L.cloth,'#8c3a34');g.box(-.36,.09,-.36,.72,.46,.13,L.cloth,'#31597c');g.lathe(w/2-.35,.09,.05,[[.09,0],[.09,.26]],8,L.cloth,'#a5453a');g.box(w/2-.62,.09,.12,.5,.14,.14,L.cloth,'#5a7f4a');g.pop()},
  lamp(g,x,z,h=.62){g.lathe(x,0,z,[[.13,0],[.14,.03],[.03,.06],[.018,h],[.05,h+.01]],8,L.smooth,'#a8823c');g.lathe(x,h+.01,z,[[.02,0],[.055,.03],[.05,.032]],8,L.smooth,'#e9e4d6');g.lathe(x,h+.045,z,[[.012,0],[.016,.02],[0,.06]],5,41,'#ffb347');g.light(x,h+.1,z)},
  brazier(g,x,z){g.lathe(x,0,z,[[.14,0],[.11,.05],[.21,.13],[.24,.2],[.2,.2],[.17,.15],[0,.16]],12,L.smooth,'#8d6a34');g.lathe(x,.165,z,[[.13,0],[.06,.04],[0,.05]],7,41,'#a33a12')},
  soban(g,x,z,food=true,y=0){g.lathe(x,y,z,[[.17,0],[.18,.02],[.13,.03],[.12,.22],[.24,.24],[.25,.27],[.24,.255],[0,.255]],12,L.paint,'#7c4526');if(food){const b=(dx,dz,r,c,cc)=>{g.lathe(x+dx,y+.258,z+dz,[[r*.55,0],[r,r*.75],[r*.92,r*.72],[0,r*.6]],9,L.smooth,c);g.lathe(x+dx,y+.258+r*.6,z+dz,[[r*.85,0],[r*.5,r*.3],[0,r*.4]],7,L.smooth,cc)};b(-.09,.09,.065,'#c9a24c','#f3eedf');b(.09,.09,.065,'#c9a24c','#8a6a3a');b(0,-.02,.04,'#e8ecec','#a3402c');b(-.12,-.09,.045,'#e8ecec','#4c6a34');b(.12,-.08,.045,'#e8ecec','#8d6b3c');b(0,-.15,.045,'#e8ecec','#b89048')}},
  jar(g,x,z,s=1,c='#5b3423',lid=true,y=0){g.lathe(x,y,z,[[.16*s,0],[.29*s,.22*s],[.33*s,.42*s],[.29*s,.62*s],[.2*s,.72*s],[.23*s,.76*s],...(lid?[[.24*s,.76*s],[.25*s,.80*s],[.1*s,.86*s],[.04*s,.87*s],[.04*s,.91*s],[0,.92*s]]:[[.18*s,.76*s],[.18*s,.5*s],[0,.5*s]])],12,L.smooth,c)},
  sack(g,x,z,r=0,c='#c2a469',y=0){g.push(x,y,z,r,0,PI/2);g.lathe(0,-.38,0,[[.05,0],[.2,.03],[.23,.2],[.24,.38],[.23,.58],[.2,.73],[.05,.76]],9,L.mat,c);for(const h of[.2,.38,.56])g.lathe(0,-.38+h-.01,0,[[.245,0],[.25,.012],[.245,.025]],9,L.thatch,'#8c7440');g.pop()},
  books(g,x,z,r,n=4,y=0){g.push(x,y,z,r);const c=['#c9a45c','#3f6791','#b89248','#7b3a32'];for(let i=0;i<n;i++){g.push(0,i*.035,0,(i*1.7%1-.5)*.25);g.box(-.12,0,-.09,.24,.032,.18,L.hanji,c[i%4]);g.pop()}g.artp;const k=['novel','nonmom','novel2','maeng','novel3'][Math.abs((x*13|0))%5];g.art(k,[-.11,n*.035+.002,.085],[.05,n*.035+.002,.085],[.05,n*.035+.002,-.085],[-.11,n*.035+.002,-.085]);g.pop()},
  shelf(g,x,z,r,w=1.1,h=1.5,fill='books'){g.push(x,0,z,r);for(const q of[-1,1])for(const e of[-1,1])g.box(q*(w/2-.03)-.02,0,e*.16-.02,.04,h,.04,L.paint,'#6e4a30');const R=rng(Math.abs(x*31+z*17|0)+5);for(let t=0;t<4;t++){const y=.1+t*(h-.15)/3.6;g.box(-w/2,y,-.18,w,.03,.36,L.paint,'#7a5436','xXyYzZ');let px=-w/2+.16;while(px<w/2-.1){if(fill==='books')F.books(g,px,0,0,2+(R()*4|0),y+.03);else if(fill==='jars')F.jar(g,px,0,.22+R()*.12,['#dfe6e2','#cfd8cf','#5b3423','#9fb8a8'][R()*4|0],true,y+.03);else g.lathe(px,y+.03,0,[[.05,0],[.11,.08],[.1,.08],[0,.03]],9,L.smooth,fill==='brass'?'#c9a24c':'#e4eae8');px+=.27+R()*.05}}g.solid(-w/2,-.18,w/2,.18,0,h);g.pop()},
  hearth(g,x,z,r,n=2,y=0){g.push(x,y,z,r);const w=n*.95+.3;g.box(-w/2,0,-.55,w,.62,1.0,L.mud,'#b89a78');for(let i=0;i<n;i++){const X=-w/2+.62+i*.95;g.lathe(X,.60,0,[[.36,0],[.39,.05],[.40,.09],[.34,.1],[.3,.02],[0,-.02]],14,L.smooth,'#2a2a2c');if(i%2===0){g.lathe(X,.68,0,[[.37,0],[.3,.07],[.05,.11],[.04,.15],[0,.16]],14,L.smooth,'#333436')}else g.lathe(X,.66,0,[[.31,0],[0,.005]],12,L.smooth,'#d8c9a0');g.quad([X-.17,.02,.452],[X+.17,.02,.452],[X+.17,.36,.452],[X-.17,.36,.452],L.smooth,'#120d0a');g.quad([X-.13,.02,.456],[X+.13,.02,.456],[X+.1,.17,.456],[X-.1,.17,.456],41,'#d8541a')}g.solid(-w/2,-.55,w/2,.45,0,.6);g.pop()},
  wood(g,x,z,r,w=1.4,h=.9){g.push(x,0,z,r);const R=rng(9);for(let j=0;j<h/.13;j++)for(let i=0;i<w/.14;i++)if(R()>.06)g.log([-w/2+i*.14+(j%2)*.07,.07+j*.125,-.3-R()*.06],[-w/2+i*.14+(j%2)*.07,.07+j*.125,.3+R()*.06],.062,5,L.bark,R()>.5?'#b99a7a':'#cbb08c');g.solid(-w/2,-.35,w/2,.35,0,h);g.pop()},
  loom(g,x,z,r){g.push(x,0,z,r);const c='#a98660';for(const q of[-.42,.42]){g.box(q-.03,0,-.9,.06,.07,1.8,L.wood,c);g.log([q,.05,-.75],[q,1.15,-.55],.03,5,L.wood,c);g.log([q,.05,.55],[q,.62,.6],.03,5,L.wood,c);g.log([q,1.15,-.55],[q,.62,.6],.025,5,L.wood,c)}g.log([-.5,1.15,-.55],[.5,1.15,-.55],.03,5,L.wood,c);g.log([-.45,.62,.6],[.45,.62,.6],.05,6,L.cloth,'#efe6cf');g.quad([-.3,.64,.58],[.3,.64,.58],[.3,1.14,-.54],[-.3,1.14,-.54],L.cloth,'#f0e8d2');g.box(-.35,.32,.8,.7,.05,.25,L.wood,c,'xXyYzZ');g.solid(-.5,-.9,.5,1,0,1);g.pop()},
  wheel(g,x,z,r){g.push(x,0,z,r);g.box(-.5,.03,-.05,1,.05,.1,L.wood,'#a98660');for(let i=0;i<8;i++){const a=i*PI/4;g.log([.25,.36,0],[.25+C(a)*.3,.36+S(a)*.3,0],.012,4,L.wood,'#a98660')}for(let i=0;i<16;i++){const a=i*PI/8,b=(i+1)*PI/8;g.log([.25+C(a)*.3,.36+S(a)*.3,0],[.25+C(b)*.3,.36+S(b)*.3,0],.012,4,L.wood,'#8f6f4c')}g.log([-.4,.06,0],[-.4,.3,0],.02,5,L.wood,'#a98660');g.lathe(-.4,.28,0,[[.02,0],[.05,.05],[.02,.12]],6,L.cloth,'#f2ecdc');g.pop()},
  gat(g,x,y,z,rx=0){g.push(x,y,z,0,rx);g.lathe(0,0,0,[[.28,0],[.10,.012],[.095,.17],[0,.175]],16,L.smooth,'#1d1c1e');g.pop()},
  baduk(g,x,z){g.box(x-.23,.12,z-.23,.46,.17,.46,L.wood,'#e6c088');for(const a of[-1,1])for(const b of[-1,1])g.box(x+a*.17-.03,0,z+b*.17-.03,.06,.12,.06,L.wood,'#8a6040');for(let i=0;i<9;i++){g.box(x-.2+i*.05-.002,.2905,z-.2,.004,.001,.4,L.smooth,'#2a2018','Y');g.box(x-.2,.2905,z-.2+i*.05-.002,.4,.001,.004,L.smooth,'#2a2018','Y')}const R=rng(4);for(let i=0;i<26;i++)g.lathe(x-.2+(R()*9|0)*.05,.292,z-.2+(R()*9|0)*.05,[[.02,0],[.018,.009],[0,.012]],7,L.smooth,i%2?'#1b1b1e':'#eeeae0')},
  geomungo(g,x,z,r){g.push(x,0,z,r);g.grid(8,2,(u,v)=>[(u-.5)*1.55,.06+.07*C((v-.5)*2.4),(v-.5)*.22,u,v*.2],L.wood,'#7a4a2c',true);for(let i=0;i<6;i++)g.log([-.7,.145,-.06+i*.024],[.7,.145,-.06+i*.024],.003,3,L.cloth,'#e9dfb8');g.pop()},
  jangdok(g,x,z,n=6){g.push(x,0,z);const w=Math.ceil(n/2)*.72+.3;g.box(-w/2,-.3,-.85,w,.5,1.7,L.rubble,'#fff');const R=rng(n+3);for(let i=0;i<n;i++)F.jar(g,-w/2+.5+(i>>1)*.72,(i%2?-.42:.36),.75+R()*.55,R()>.3?'#54301f':'#6b4128',true,.2);g.solid(-w/2,-.85,w/2,.85,-1,1);g.pop()},
  jige(g,x,z,r,load){g.push(x,0,z,r,-.22);for(const q of[-1,1]){g.log([q*.20,0,0],[q*.10,1.15,0],.022,5,L.wood,'#a98660');g.log([q*.17,.42,0],[q*.15,.55,.42],.018,5,L.wood,'#a98660')}for(const h of[.25,.5,.9])g.log([-.19,h,0],[.19,h,0],.016,4,L.wood,'#a98660');if(load)for(let i=0;i<9;i++)g.log([-.45,.62+(i/3|0)*.13,.08+(i%3)*.13],[.45,.62+(i/3|0)*.13,.08+(i%3)*.13],.055,5,L.bark,'#b99a7a');g.pop()},
  well(g,x,z){for(let i=0;i<4;i++){g.push(x,0,z,i*PI/2);g.box(-.62,0,.45,1.24,.6,.18,L.granite,'#fff');g.pop()}g.quad([x-.45,.1,z+.45],[x+.45,.1,z+.45],[x+.45,.1,z-.45],[x-.45,.1,z-.45],L.smooth,'#1c2a30');g.lathe(x+.95,0,z,[[.17,0],[.2,.26],[.18,.26],[0,.2]],10,L.plank,'#b08c60');g.solid(x-.65,z-.65,x+.65,z+.65,-1,.6)},
  line(g,x0,z0,x1,z1){const h=1.9;g.log([x0,0,z0],[x0,h,z0],.03,5,L.wood,'#a98660');g.log([x1,0,z1],[x1,h,z1],.03,5,L.wood,'#a98660');g.log([x0,h-.05,z0],[x1,h-.05,z1],.008,3,L.thatch,'#a89060');const n=4,c=['#efe9da','#dfe3e0','#8fa9c0','#e8dcc0'];for(let i=0;i<n;i++){const t=(i+.55)/(n+.2),x=lerp(x0,x1,t),z=lerp(z0,z1,t),dx=(x1-x0)/n*.38,dz=(z1-z0)/n*.38;g.quad([x-dx,h-1.0,z-dz],[x+dx,h-1.05,z+dz],[x+dx,h-.05,z+dz],[x-dx,h-.05,z-dz],L.cloth,c[i])}},
  ox(g,x,z,r,c='#a86a34'){g.push(x,0,z,r);oxBody(g,c);g.solid(-.4,-1,.4,1,0,1.4);g.pop()},
  throne(g,w=2.6){ // dais with royal chair, screen and canopy
    g.box(-w*.8,0,-w*.42,w*1.6,.9,w*.95,L.paint,'#8c3527');g.box(-w*.8,.72,w*.53,w*1.6,.18,.03,L.dan2,'#fff','Z');for(let i=0;i<4;i++)g.box(-.7,0,w*.53+.02+(3-i)*.26,1.4,.225*(i+1)-(0),.27,L.paint,'#8c3527');
    for(const q of[-1,1]){g.box(q*w*.78-.04,.9,-w*.40,.08,.55,w*.9,L.paint,'#a8432f');for(let i=0;i<6;i++)g.lathe(q*w*.78,.9,-w*.4+i*w*.17,[[.05,0],[.03,.3],[.055,.5],[.06,.66],[0,.74]],6,L.smooth,'#c9992f')}
    g.artp('obong',0,2.15,-w*.38,w*1.25,2.0);g.box(-w*.66,1.1,-w*.42,w*1.32,2.15,.05,L.paint,'#7a2c20');
    g.box(-.42,.9,-.62,.84,.46,.62,L.paint,'#b03426');g.box(-.46,1.36,-.66,.92,1.0,.09,L.paint,'#b03426');g.quad([-.36,1.4,-.565],[.36,1.4,-.565],[.36,2.3,-.565],[-.36,2.3,-.565],L.smooth,'#d8a83c');for(const q of[-1,1])g.box(q*.44-.04,1.36,-.6,.08,.3,.6,L.smooth,'#d8a83c');g.spot(0,1.36,-.32,0,'king');
    g.solid(-w*.8,-w*.42,w*.8,w*.53,0,.9);
    for(const q of[-1,1]){g.lathe(q*w*1.02,0,w*.7,[[.2,0],[.2,.06],[.05,.12],[.04,1.5],[.12,1.56],[.12,1.6],[0,1.6]],8,L.smooth,'#b8923e');g.lathe(q*w*1.02,1.6,w*.7,[[.04,0],[.04,.25],[0,.33]],6,41,'#ffce7a');g.light(q*w*1.02,1.9,w*.7)}},
  altar(g,x,z,w,r=0,tab='sinwi'){g.push(x,0,z,r);g.box(-w/2,.7,-.35,w,.05,.7,L.paint,'#5a2418','xXyYzZ');for(const a of[-1,1])for(const b of[-1,1])g.box(a*(w/2-.05)-.03,0,b*.3-.03,.06,.7,.06,L.paint,'#5a2418');for(let i=0;i<3;i++){g.lathe(-w*.3+i*w*.3,.75,.05,[[.05,0],[.03,.05],[.03,.12],[.1,.18],[.09,.18],[0,.15]],9,L.smooth,'#b8923e')}if(tab){g.box(-.11,.75,-.24,.22,.52,.07,L.paint,'#4a2c1c');g.artp(tab,0,1.03,-.165,.16,.42)}g.solid(-w/2,-.35,w/2,.35,0,.7);g.pop()},
};
export function oxBody(g,c){const s=(p,seg=8)=>p;g.push(0,0,0);
  g.grid(12,8,(u,v)=>{const a=u*2*PI,z=lerp(-.95,.85,v),e=S(Math.min(1,Math.max(0,v))*PI),r=.24+.17*Math.pow(e,.45)-(v===0||v===1?.24:0);return[S(a)*r*.86,1.02+C(a)*r*(.98)-.03*e,z,u,v*2]},L.smooth,c,false);
  for(const[x,z]of[[-.2,.62],[.2,.62],[-.2,-.72],[.2,-.72]]){g.log([x,.85,z],[x,.38,z+.02],.105,6,L.smooth,c,.06);g.log([x,.4,z+.02],[x,.0,z],.055,6,L.smooth,c,.07)}
  g.log([0,1.16,.7],[0,1.24,1.12],.2,7,L.smooth,c,.15);g.log([0,1.3,1.02],[0,1.02,1.48],.15,7,L.smooth,c,.085);g.log([0,1.02,1.47],[0,1.01,1.50],.085,7,L.smooth,'#3a2a20',.05);for(const q of[-1,1]){g.log([q*.09,1.38,1.06],[q*.24,1.52,1.1],.03,5,L.smooth,'#d8ccb0',.012);g.log([q*.12,1.3,1.02],[q*.27,1.26,1.0],.045,4,L.smooth,c,.02)}g.log([0,1.2,-.92],[0,.55,-1.0],.03,4,L.smooth,c,.02);g.pop()}
// ================= rooms (interior box x0..x1, z0..z1, floor level 0 in pushed space). front = +z
export const ROOM={
  anbang(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2,w=x1-x0;F.screen(g,cx,z0+.35,0,['peo0','peo1','peo2','peo3'].slice(0,Math.min(4,Math.floor(w/.5))),1.35);F.boryo(g,cx,z0+.95,0,Math.min(1.8,w-.7));F.chest(g,x0+.3,(z0+z1)/2+.2,PI/2,.95,.95,.42,'#6b3a24',2);F.quilts(g,x0+.3,1.04,(z0+z1)/2+.2,PI/2,4);F.brazier(g,x1-.45,z0+1.35);F.lamp(g,x1-.35,z0+.6);g.box(cx+.35,0,z1-1.05,.26,.2,.2,L.paint,'#8a2e22');g.art('letter',[cx-.7,.012,z1-.75],[cx-.38,.012,z1-.75],[cx-.38,.012,z1-1.02],[cx-.7,.012,z1-1.02]);g.spot(cx,.1,z0+.95,0,'lady');g.spot(cx-.35,0,z1-1.35,PI*.8,'girl')},
  anbangp(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;F.chest(g,x0+.3,z0+.65,PI/2,.85,.6,.4,'#80583c',1);F.quilts(g,x0+.3,.7,z0+.65,PI/2,3);F.lamp(g,x1-.3,z0+.4,.4);F.soban(g,cx+.1,(z0+z1)/2);g.box(cx-.8,0,(z0+z1)/2-.6,1.6,.015,1.2,L.mat,'#fff','Y');g.spot(cx+.1,0,(z0+z1)/2-.65,0,'cwoman');g.spot(cx+.75,0,(z0+z1)/2+.1,-PI/2,'child')},
  maru(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;F.chest(g,x0+.65,z0+.35,0,1.0,.75,.55,'#7a5030',1);F.jar(g,x0+1.5,z0+.35,.45,'#e2e7e2');F.jar(g,x0+.5,z0+.35,.28,'#4f6fa0',true,.84);F.soban(g,x1-.5,z0+.45,false);F.soban(g,x1-.5,z0+.45,false,.27);g.box(cx-.9,0,(z0+z1)/2-.5,1.8,.015,1.2,L.mat,'#fff','Y');g.spot(cx-.4,0,(z0+z1)/2,PI*.1,'cwoman')},
  kon(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;if(x1-x0>2.3)F.loom(g,cx+.35,(z0+z1)/2-.1,0);else F.wheel(g,cx,(z0+z1)/2,.3);F.quilts(g,x0+.42,0,z0+.35,0,4);F.lamp(g,x1-.25,z1-.35,.45);g.spot(cx-.6,0,z1-.8,PI*.6,'cwoman')},
  bu(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;F.hearth(g,x1-.62,(z0+z1)/2-.15,-PI/2,2);F.jar(g,x0+.42,z0+.45,.95,'#54301f',false);F.wood(g,x0+.5,z1-.95,PI/2,1.1,.6);for(let i=0;i<2;i++){g.box(x0+.9,1.25+i*.4,z0+.12,1.15,.03,.28,L.wood,'#a98660','xXyYzZ');for(let k=0;k<4;k++)g.lathe(x0+1.05+k*.27,1.28+i*.4,z0+.26,[[.05,0],[.1,.08],[.09,.08],[0,.02]],9,L.smooth,k%2?'#c9a24c':'#e4eae8')}g.spot(cx-.15,0,(z0+z1)/2,PI/2,'maid')},
  sarang(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2,w=x1-x0,n=Math.min(6,Math.floor(w/.5));F.screen(g,cx,z0+.35,0,(R()>.5?['cha0','cha1','cha2','cha3','cha0','cha1']:['ink0','ink1','ink2','ink3','ink0','ink1']).slice(0,n),1.5);F.boryo(g,cx,z0+.98,0,Math.min(1.9,w-.6));F.desk(g,cx,z0+1.65,0);F.writing(g,cx+.72,z0+1.55,-.3);F.shelf(g,x0+.22,(z0+z1)/2+.3,PI/2,1.0,1.35);F.lamp(g,cx-.75,z0+1.5,.55);if(w>2.8&&z1-z0>2.8){F.baduk(g,x1-.65,z1-.85);g.spot(x1-.65,0,z1-.32,PI,'scholar')}F.gat(g,x1-.12,1.55,z0+1.2,0);g.spot(cx,.1,z0+.98,0,'yangban')},
  haeng(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;g.box(cx-.8,0,z0+.4,1.5,.02,1.7,L.mat,'#d8c79c','Y');F.quilts(g,x0+.42,0,z0+.3,0,2);F.lamp(g,x1-.25,z0+.3,.3);g.spot(cx+.2,0,z1-1,PI*.9,'slave')},
  store(g,x0,x1,z0,z1,R){for(let i=0;i<Math.floor((x1-x0-.3)/.85);i++)for(let j=0;j<3;j++)F.sack(g,x0+.55+i*.85,z0+.4,0,'#c2a469',.24+j*.42);F.jar(g,x0+.4,z1-.6,.9);F.jige(g,x1-.35,z1-.8,-1.4,false)},
  stable(g,x0,x1,z0,z1,R){const cx=(x0+x1)/2;g.box(x0+.15,.3,z0+.15,x1-x0-.3,.3,.42,L.wood,'#8f7050');F.ox(g,cx,z0+1.75-(z1-z0<3.2?.35:0),PI,R()>.3?'#a86a34':'#5a3a22');g.box(x0+.1,0,z0+.1,x1-x0-.2,.05,z1-z0-.4,L.thatch,'#b8a070','Y')},
  gate(){},void(){},
  shop(g,x0,x1,z0,z1){g.box(x0+.1,0,z0+.1,x1-x0-.2,.45,.9,L.plank,'#a88d70');F.shelf(g,(x0+x1)/2,z0+.3,0,Math.min(2,x1-x0-.4),1.6,'ware');g.spot((x0+x1)/2,.05,z0+1.45,0,'merchant')},
  office(g,x0,x1,z0,z1){const cx=(x0+x1)/2;F.screen(g,cx,z0+.4,0,['poem'],1.5,0,Math.min(3,x1-x0-.6));F.desk(g,cx,z0+1.7,0);F.writing(g,cx+.75,z0+1.6,0);g.box(cx-.8,0,z0+.8,1.6,.06,.8,L.cloth,'#3f5f86');F.shelf(g,x0+.25,z1-1.2,PI/2,1.2,1.5);F.lamp(g,cx-.8,z0+1.6);g.spot(cx,.06,z0+1.15,0,'official');g.spot(cx-1,0,z1-.9,PI*.85,'clerk')},
  lib(g,x0,x1,z0,z1){const w=x1-x0;F.shelf(g,(x0+x1)/2,z0+.3,0,Math.min(2.2,w-.3),1.75);if(z1-z0>3){F.shelf(g,(x0+x1)/2,(z0+z1)/2,0,Math.min(2.2,w-.9),1.75)}F.desk(g,(x0+x1)/2-.2,z1-1.1,0);g.spot((x0+x1)/2-.2,0,z1-1.75,0,'scholar')},
  dorm(g,x0,x1,z0,z1){const cx=(x0+x1)/2;F.desk(g,cx,z0+1.2,0);F.books(g,x0+.3,z0+.3,0,5);F.quilts(g,x1-.45,0,z0+.3,0,2);F.lamp(g,cx+.6,z0+1.1,.4);g.spot(cx,0,z0+.7,0,'student')},
  shrine(g,x0,x1,z0,z1){const cx=(x0+x1)/2;g.box(x0+.12,0,z0+.12,x1-x0-.24,2.3,.06,L.paint,'#7a2c20','Z');F.altar(g,cx,z0+1.35,Math.min(1.6,x1-x0-.5));g.box(cx-.36,0,z0+.35,.72,.5,.55,L.paint,'#8c3527');g.box(cx-.36,.5,z0+.35,.72,.7,.06,L.paint,'#8c3527');g.box(cx-.33,.5,z0+.45,.66,.05,.42,L.cloth,'#d8a83c')},
  king(g,x0,x1,z0,z1){const cx=(x0+x1)/2;F.screen(g,cx,z0+.35,0,['cha0','cha1','cha2','cha3'],1.6,0,Math.min(.7,(x1-x0)/4.4));F.boryo(g,cx,z0+1,0,Math.min(2,x1-x0-.5));F.desk(g,cx,z0+1.7,0);F.writing(g,cx+.75,z0+1.6,0);F.shelf(g,x0+.25,z1-1,PI/2,1.1,1.6);F.lamp(g,cx-.8,z0+1.5);g.spot(cx,.1,z0+1,0,'king')},
  dine(g,x0,x1,z0,z1){for(let i=0;i<2;i++){F.soban(g,x0+.8+i*1.1,(z0+z1)/2);g.spot(x0+.8+i*1.1,0,(z0+z1)/2-.6,0,'student')}},
};
