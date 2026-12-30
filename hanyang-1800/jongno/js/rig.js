// Skinned crowds: every person is a GPU-instanced body + head + gear, posed from one texture of bone matrices.
import * as T from 'three';
import {U,Q,unpack,fogPatch,RIGGLSL} from './core.js';
const PI=Math.PI,S=Math.sin,C=Math.cos;export const FR=32;
const BN=['hips','spine','chest','neck','head','claL','claR','armL','armR','forL','forR','hanL','hanR','thiL','thiR','shiL','shiR','fooL','fooR','toeL','toeR'],BP=[-1,0,1,2,3,2,2,5,6,7,8,9,10,0,0,13,14,15,16,17,18];
export const RIG={row:{},J:{},g:null};
export async function loadRig(){
  const b=await unpack('people'),n=new DataView(b).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),o=4+n;
  const geo=e=>{const g=new T.BufferGeometry(),A=(k,t,s,nm,norm)=>g.setAttribute(nm,new T.BufferAttribute(new t(b,o+e[k],e.nv*s),s,norm));A('p',Int16Array,4,'position',false);A('n',Int8Array,4,'normal',true);A('u',Int16Array,2,'uv',false);A('c',Uint8Array,4,'aCol',true);A('m',Uint8Array,4,'aMat',false);A('bi',Uint8Array,4,'aBI',false);A('bw',Uint8Array,4,'aBW',true);g.setIndex(new T.BufferAttribute(new Uint16Array(b,o+e.i,e.ni),1));return g};
  const G=RIG.g={};let r=0;for(const kind of['body','head','beast']){G[kind]={};for(const k in H[kind]){const h=H[kind][k];G[kind][k]={g:h.l.map(geo),top:h.top,badge:h.badge};RIG.J[k]=h.J;if(kind!=='head')RIG.row[k]=[r++,kind]}}
  // ---- bone matrices for every body and walk frame
  const w=64,rows=r*FR,a=new Float32Array(w*rows*4);for(const k in RIG.row){const[row,kind]=RIG.row[k],J=RIG.J[k];for(let f=0;f<FR;f++){const M=kind==='body'?walk(J,k,f/FR):trot(J,f/FR);const o=(row*FR+f)*w*4;for(let i=0;i<21;i++)a.set(M[i],o+i*12);a.set([...J[4],0],o+63*4)}}
  const t=new T.DataTexture(a,w,rows,T.RGBAFormat,T.FloatType);t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true;U.uAnim={value:t};
  // ---- skin scans, hair, eyes
  const N=['misc.png','ym.jpg','mm.jpg','om.jpg','yf.jpg','mf.jpg','of.jpg','bm.jpg','bf.jpg'],Z=Q.level?1024:512,px=new Uint8Array(Z*Z*4*N.length),c=new OffscreenCanvas(Z,Z),x=c.getContext('2d',{willReadFrequently:true});
  const I=await Promise.all(N.map(async u=>createImageBitmap(await(await fetch('tex/p/'+u)).blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'})));
  I.forEach((im,i)=>{x.clearRect(0,0,Z,Z);x.drawImage(im,0,0,Z,Z);px.set(x.getImageData(0,0,Z,Z).data,i*Z*Z*4)});
  const s=new T.DataArrayTexture(px,Z,Z,N.length);s.colorSpace=T.SRGBColorSpace;s.minFilter=T.LinearMipmapLinearFilter;s.magFilter=T.LinearFilter;s.generateMipmaps=true;s.anisotropy=8;s.needsUpdate=true;U.uSkin={value:s};
}
// ---------- motion: joint angles over one stride (heel strike of the left foot at 0)
const tab=(A,t)=>{t=(t%1+1)%1*A.length;const i=t|0,f=t-i;return A[i]*(1-f)+A[(i+1)%A.length]*f};
const HIP=[27,24,15,5,-4,-10,-3,14,27,31],KNE=[5,14,16,10,6,9,34,58,44,12],ANK=[0,-5,1,6,9,8,-14,-6,0,1],TOE=[0,0,0,0,-6,-24,-20,0,0,0];
const mul=(a,b)=>{const r=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)r.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return r},ap=(m,v)=>[m[0]*v[0]+m[1]*v[1]+m[2]*v[2],m[3]*v[0]+m[4]*v[1]+m[5]*v[2],m[6]*v[0]+m[7]*v[1]+m[8]*v[2]];
const Rx=d=>{const a=d*PI/180,c=C(a),s=S(a);return[1,0,0,0,c,-s,0,s,c]},Ry=d=>{const a=d*PI/180,c=C(a),s=S(a);return[c,0,s,0,1,0,-s,0,c]},Rz=d=>{const a=d*PI/180,c=C(a),s=S(a);return[c,-s,0,s,c,0,0,0,1]},ID=[1,0,0,0,1,0,0,0,1];
function chain(J,D,root){const R=[],P=[];for(let i=0;i<21;i++){const p=BP[i];if(p<0){R[i]=D[i]||ID;P[i]=[J[i][0]+root[0],J[i][1]+root[1],J[i][2]+root[2]]}else{const d=ap(R[p],[J[i][0]-J[p][0],J[i][1]-J[p][1],J[i][2]-J[p][2]]);P[i]=[P[p][0]+d[0],P[p][1]+d[1],P[p][2]+d[2]];R[i]=D[i]?mul(R[p],D[i]):R[p]}}return[R,P]}
const mats=(J,R,P)=>R.map((r,i)=>{const q=ap(r,J[i]);return[r[0],r[1],r[2],P[i][0]-q[0],r[3],r[4],r[5],P[i][1]-q[1],r[6],r[7],r[8],P[i][2]-q[2]]});
function walk(J,k,t){
  if(J[13][1]<.5&&!/^[GB]d/.test(k)||k==='Wgrap'||k==='Sbow')return mats(J,...chain(J,{},[0,0,0]));
  const fem=k[0]==='F'||k[0]==='G',robe=/^[YSOM]/.test(k)&&k!=='Shold',am=fem?.72:robe?.62:1,arm=/down/.test(k)?1:.16,D={};
  for(const[s,u]of[[0,t],[1,t+.5]]){D[13+s]=Rx(-tab(HIP,u)*am);D[15+s]=Rx(tab(KNE,u)*(fem?.8:robe?.55:1));D[17+s]=Rx(-tab(ANK,u));D[19+s]=Rx(-tab(TOE,u)*.7);const sw=C(2*PI*(u-.02));const one=k==='Shold'||k==='Phold'||k==='Yhold'?(s?1:.12):k==='Fup'?(s?1:0):arm;D[7+s]=Rx(sw*19*one*(robe?.8:1)+2*one);D[9+s]=Rx(-(7-sw*7)*one)}
  const c=C(2*PI*t),s1=S(2*PI*t);D[0]=mul(Ry(-c*5*am),Rz(s1*2.2));D[1]=mul(Ry(c*4*am),Rz(-s1*1.6));D[2]=mul(Ry(c*5*am),mul(Rz(-s1*.8),Rx(2.0)));D[3]=Ry(-c*2*am);D[4]=mul(Ry(-c*2*am),Rx(-2.0));
  let[R,P]=chain(J,D,[s1*.018,0,0]);let lo=9;for(const[a,q]of[[17,[0,0,-.055]],[18,[0,0,-.055]],[19,[0,0,.01]],[20,[0,0,.01]],[19,[0,0,.075]],[20,[0,0,.075]]]){const y0=J[a][1];const v=ap(R[a],[q[0],-y0,q[2]]);lo=Math.min(lo,P[a][1]+v[1])}
  for(const p of P)p[1]-=lo;return mats(J,R,P)}
function trot(J,t){ // four-beat walk: LH, LF, RH, RF
  const D={},F=[22,12,2,-9,-19,-24,-8,16,26,27],K=[0,0,0,0,2,16,42,40,16,2];for(const[u,l,p,q]of[[7,9,.25,-1],[8,10,.75,-1],[13,15,0,1],[14,16,.5,1]]){D[u]=Rx(-tab(F,t+p)*(q<0?.85:.8));D[l]=Rx(tab(K,t+p)*(q<0?1:.75))}
  D[3]=Rx(3*C(4*PI*t));D[4]=Rx(-2*C(4*PI*t));D[20]=Rz(9*S(2*PI*t));
  const R=[],P=[],pa={3:0,4:3,7:0,8:0,9:7,10:8,13:0,14:0,15:13,16:14,20:0};for(let i=0;i<21;i++){R[i]=ID;P[i]=J[i].slice()}R[0]=Rz(1.2*S(2*PI*t));P[0][1]+=.012*C(4*PI*t);for(const i of[3,4,7,8,13,14,9,10,15,16,20]){const p=pa[i],d=ap(R[p],[J[i][0]-J[p][0],J[i][1]-J[p][1],J[i][2]-J[p][2]]);P[i]=[P[p][0]+d[0],P[p][1]+d[1],P[p][2]+d[2]];R[i]=mul(R[p],D[i])}return mats(J,R,P)}
// ---------- shared vertex code: iVar = body row, stride phase, amount of walking, size; iMis = head turn, seed
export const RIG_P=`uniform highp sampler2D uAnim;uniform float uTime;attribute vec2 iMis;
void rigB(int b,int row,out vec4 a,out vec4 c,out vec4 d){a=texelFetch(uAnim,ivec2(b*3,row),0);c=texelFetch(uAnim,ivec2(b*3+1,row),0);d=texelFetch(uAnim,ivec2(b*3+2,row),0);}
int rigRow(){return int(iVar.x+.5)*${FR}+int(fract(iVar.y*.15915494)*${FR}.);}
vec3 rigHead(){return texelFetch(uAnim,ivec2(63,rigRow()),0).xyz;}
void rigIdle(inout vec3 p,inout vec3 n,float hw,vec3 H){ // breathing, shifting weight, looking about
  float sd=iMis.y*40.,q=1.-iVar.z;float t=(iMis.x+sin(uTime*.37+sd)*sin(uTime*.23+sd*1.7)*.5*q)*hw,e=sin(uTime*.31+sd*2.3)*.07*q*hw;
  p-=H;float c=cos(t),s=sin(t);mat2 m=mat2(c,-s,s,c);p.xz=m*p.xz;n.xz=m*n.xz;c=cos(e);s=sin(e);m=mat2(c,s,-s,c);p.yz=m*p.yz;n.yz=m*n.yz;p+=H;
  float y=max(0.,p.y-.25)/max(H.y,.4);p.x+=sin(uTime*.42+sd)*.016*y*q;p.z+=(sin(uTime*.55+sd*1.3)*.007+sin(uTime*1.7+sd)*.0022*step(.55*H.y,p.y))*y*q;}
void rigSkin(inout vec3 p,inout vec3 n,vec4 bi,vec4 bw){int r=rigRow();vec4 A=vec4(0.),B=vec4(0.),D=vec4(0.),a,b,d;
  for(int i=0;i<4;i++){if(bw[i]<.004)continue;rigB(int(bi[i]+.5),r,a,b,d);A+=a*bw[i];B+=b*bw[i];D+=d*bw[i];}
  float k=iVar.z;A=mix(vec4(1.,0.,0.,0.),A,k);B=mix(vec4(0.,1.,0.,0.),B,k);D=mix(vec4(0.,0.,1.,0.),D,k);vec4 q=vec4(p,1.);p=vec3(dot(A,q),dot(B,q),dot(D,q));n=normalize(vec3(dot(A.xyz,n),dot(B.xyz,n),dot(D.xyz,n)));}`;
RIGGLSL.src='attribute float aLimb;'+RIG_P;
const PV=`attribute vec4 iPos,iVar,iC1,iC2,iC3,aCol,aMat,aBI,aBW;varying vec4 pC;varying vec2 pU;varying vec4 pM;varying vec3 vWP;varying vec3 vWN;
${RIG_P}
void person(out vec3 p,out vec3 n){p=position/8192.;n=normal;int row=rigRow();vec3 H=rigHead();
  #ifdef HEAD
  p+=H;
  #endif
  float g=aMat.z,fl=iC3.a;bool hide=(g>.5&&g<1.5&&mod(fl,2.)>.5)||(g>1.5&&fl>1.5);
  float hw=0.;for(int i=0;i<4;i++)if(abs(aBI[i]-4.)<.5)hw+=aBW[i];
  rigIdle(p,n,hw,H);if(iVar.z>.01)rigSkin(p,n,aBI,aBW);p*=iVar.w;if(hide)p=vec3(0.,-50.,0.);
  float ic=cos(iPos.w),is=sin(iPos.w);mat2 im=mat2(ic,-is,is,ic);p.xz=im*p.xz;n.xz=im*n.xz;p+=iPos.xyz;}`;
export function peopleMat(head){
  const m=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.9,metalness:0});if(head)m.defines={HEAD:1};if(head)m.alphaToCoverage=true;
  m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{uTime:U.uTime,uAnim:U.uAnim,uSkin:U.uSkin,uNrm:U.uNrm});let v=sh.vertexShader;
    v=v.replace('#include <common>','#include <common>\n'+PV).replace('#include <beginnormal_vertex>','vec3 transformed,objectNormal;person(transformed,objectNormal);').replace('#include <begin_vertex>','');
    v=v.replace('#include <project_vertex>',`#include <project_vertex>\n pU=uv/4096.;pM=aMat;vWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=objectNormal;vec3 kc=pow(aCol.rgb,vec3(2.2));float sl=aMat.y;
      kc*=sl<.5?vec3(1.):sl<1.5?iC1.rgb:sl<2.5?iC2.rgb:sl<3.5?iC3.rgb:sl<9.5?vec3(1.02,1.,.97)*iC1.a:mix(vec3(.055,.045,.04),vec3(1.25,1.22,1.16),iC2.a);pC=vec4(kc,aCol.a);`);
    sh.vertexShader=v;fogPatch(sh);let f=sh.fragmentShader;
    f=f.replace('#include <common>','#include <common>\nprecision highp sampler2DArray;uniform sampler2DArray uSkin,uNrm;varying vec4 pC,pM;varying vec2 pU;varying vec3 vWN;float pmat,pcloth;');
    f=f.replace('#include <map_fragment>',`pmat=floor(pM.x+.5);pcloth=pmat<.5||pmat>12.5?1.:0.;vec4 tx=vec4(1.);
      if(pmat>3.5&&pmat<12.5){tx=texture(uSkin,vec3(pU,pmat-4.));if(pmat<4.5){float a=tx.a;a=(a-.40)/max(fwidth(a),.35)+.5;if(a<.12)discard;diffuseColor.a=clamp(a,0.,1.);}}
      else if(pmat>12.5){vec2 q=pU*vec2(60.,9.);float h=fract(sin(dot(floor(q),vec2(12.9,78.2)))*43758.5);tx.rgb*=.86+.28*h;}
      else{vec3 cl=texture(uNrm,vec3(pU*2.6,25.)).rgb;tx.rgb*=mix(.92,1.05,cl.b);if(pmat>2.5)tx.rgb*=.75+.35*sin(pU.x*900.)*sin(pU.y*700.);}
      float pao=pC.a;diffuseColor.rgb=tx.rgb*pC.rgb*mix(1.,pao,pcloth>.5?.72:.5);`);
    f=f.replace('#include <roughnessmap_fragment>','float roughnessFactor=pM.w/255.;if(pmat>4.5&&pmat<12.5)roughnessFactor=.50;');
    f=f.replace('#include <metalnessmap_fragment>','float metalnessFactor=pmat>1.5&&pmat<2.5?.85:0.;');
    f=f.replace('#include <normal_fragment_maps>',`{vec3 Nw=normalize(vWN)*(gl_FrontFacing||(pmat>4.5&&pmat<12.5)?1.:-1.);if(pcloth>.5||pmat>2.5&&pmat<3.5){vec3 dx=dFdx(vWP),dy=dFdy(vWP);vec2 ux=dFdx(pU),uy=dFdy(pU);float dt=ux.x*uy.y-ux.y*uy.x;if(abs(dt)>1e-13){vec3 Tg=normalize((dx*uy.y-dy*ux.y)/dt),Bg=normalize((-dx*uy.x+dy*ux.x)/dt);vec2 q=(texture(uNrm,vec3(pU*2.6,25.)).rg*2.-1.)*.55;Nw=normalize(Tg*q.x+Bg*q.y+Nw);}}normal=normalize((viewMatrix*vec4(Nw,0.)).xyz);}`);
    f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      {float nv=1.-saturate(dot(normal,normalize(vViewPosition)));if(pcloth>.5)reflectedLight.indirectDiffuse+=diffuseColor.rgb*irradiance*RECIPROCAL_PI*pow(nv,3.)*.6;
       if(pmat>4.5&&pmat<12.5){float d=dot(normalize(vWN),uSunDir);reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(.42,.10,.05)*smoothstep(-.25,.08,d)*(1.-smoothstep(.08,.45,d))*.35*(1.-uGlow);}
       reflectedLight.indirectDiffuse*=mix(1.,pC.a,.55);reflectedLight.indirectSpecular*=pC.a*pC.a;}`);
    sh.fragmentShader=f};
  m.customProgramCacheKey=()=>'pp'+(head?1:0);return m}
export function peopleDepth(head){const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});if(head)m.defines={...m.defines,HEAD:1};
  m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{uTime:U.uTime,uAnim:U.uAnim});sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\n'+PV).replace('#include <begin_vertex>','vec3 transformed,dn;person(transformed,dn);')};m.customProgramCacheKey=()=>'pd'+(head?1:0);return m}
export class RInst{ // instanced mesh with the attributes above
  constructor(scene,geo,cap,o={}){const g=this.g=new T.InstancedBufferGeometry();g.index=geo.index;for(const k in geo.attributes)g.setAttribute(k,geo.attributes[k]);this.cap=cap;this.at=[];for(const[k,s]of[['iPos',4],['iVar',4],['iMis',2],...(o.gear?[]:[['iC1',4],['iC2',4],['iC3',4]])]){const a=new T.InstancedBufferAttribute(new Float32Array(cap*s),s).setUsage(T.DynamicDrawUsage);g.setAttribute(k,a);this.at.push(a)}
    this.mesh=new T.Mesh(g,o.mat);this.mesh.frustumCulled=false;this.mesh.castShadow=o.cast!==false;this.mesh.receiveShadow=true;this.mesh.customDepthMaterial=o.dmat;this.mesh.visible=false;scene.add(this.mesh);this.n=0}
  begin(){this.n=0}
  push(pos,vr,mis,c){const n=this.n;if(n>=this.cap)return;const A=this.at;A[0].array.set(pos,n*4);A[1].array.set(vr,n*4);A[2].array.set(mis,n*2);if(c&&A[3]){A[3].array.set(c[0],n*4);A[4].array.set(c[1],n*4);A[5].array.set(c[2],n*4)}this.n++}
  end(){const n=this.n;this.g.instanceCount=n;this.mesh.visible=n>0;if(n)for(const a of this.at){a.clearUpdateRanges();a.addUpdateRange(0,n*a.itemSize);a.needsUpdate=true}}
}
