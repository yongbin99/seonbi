// The people modelled for the rebuilt places. Their clothes were simulated in Blender along the whole movement;
// the page unpacks every frame into a texture and plays it back on the graphics card.
import * as T from 'three';
import {U,Q,fogPatch,terrainH,clamp} from './core.js';
import {H} from './jong.js';
const W=2048,PI=Math.PI,C=Math.cos,S=Math.sin;
const VS=`uniform highp usampler2D uV;uniform vec3 uLo,uSz;uniform ivec2 uN;attribute vec4 iPos,iVar;
vec3 fo(uint q){vec2 e=vec2(float(q&255u),float(q>>8))/127.5-1.;vec3 n=vec3(e,1.-abs(e.x)-abs(e.y));float t=max(-n.z,0.);n.x+=n.x>=0.?-t:t;n.y+=n.y>=0.?-t:t;return normalize(n);}
void body(out vec3 p,out vec3 n){float f=mod(iVar.x,float(uN.y)),k=fract(f);int a=int(f),b=(a+1)%uN.y,i=a*uN.x+gl_VertexID,j=b*uN.x+gl_VertexID;uvec4 A=texelFetch(uV,ivec2(i&2047,i>>11),0),B=texelFetch(uV,ivec2(j&2047,j>>11),0);
  p=(mix(vec3(A.xyz),vec3(B.xyz),k)/65535.*uSz+uLo)*iVar.y;n=normalize(mix(fo(A.w),fo(B.w),k));float c=cos(iPos.w),s=sin(iPos.w);mat2 m=mat2(c,-s,s,c);p.xz=m*p.xz;n.xz=m*n.xz;p+=iPos.xyz;}`;
function mat(u){
  const m=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.9,metalness:0,envMapIntensity:.8,alphaToCoverage:true});
  m.onBeforeCompile=sh=>{fogPatch(sh);Object.assign(sh.uniforms,H,u,{uSkin:U.uSkin});let v=sh.vertexShader;
    v=v.replace('#include <common>','#include <common>\n'+VS+`attribute vec4 aCol,iA,iB,iL0,iL1;attribute float aSky;varying vec4 fC;varying vec2 fU;varying vec3 vWP,vWN,fB;varying float fS;flat varying float fL;uniform vec3 uS0;uniform vec2 uS1;`);
    v=v.replace('#include <beginnormal_vertex>','vec3 transformed,objectNormal;body(transformed,objectNormal);').replace('#include <begin_vertex>','');
    v=v.replace('#include <project_vertex>',`#include <project_vertex>
      float l=floor(aCol.a*255.+.5);vec3 c=aCol.rgb*aCol.rgb*8.;if(l==44.){c*=iA.rgb;l=12.;}else if(l==45.){c*=iB.rgb;l=16.;}else if(l==70.){l=48.;}else if(l>60.5){c*=iA.a;if(l<66.5&&iB.a>.5)l=60.+iB.a;}fL=l;if(l==12.||l==16.)c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,.80);fC=vec4(c,1.);fU=l==48.?vec2(mix(.00073,.14575,uv.x)+(iVar.z>.5?.14844:0.),mix(1.30068,1.58735,uv.y)*.5):uv;fS=aSky*aSky;vWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=objectNormal;fB=vec3(iL0.x,dot(uS0,iL0.yzw)+dot(uS1,iL1.xy),iL1.z);`);
    sh.vertexShader=v;let f=sh.fragmentShader;
    f=f.replace('#include <common>','#include <common>\nprecision highp sampler2DArray;uniform sampler2DArray uHA,uHN,uSkin;uniform sampler2D uHX;uniform vec3 uSunE,uLa;varying vec4 fC;varying vec2 fU;varying vec3 vWN,fB;varying float fS;flat varying float fL;bool skin,hair,cl;vec4 tn;float cv;');
    f=f.replace('#include <map_fragment>',`skin=fL>60.5;hair=fL==60.;cl=fL==12.||fL==16.;tn=vec4(.5,.5,.6,1.);vec4 ta=vec4(1.);float al=1.;
      if(skin){ta=texture(uSkin,vec3(fU,fL-60.));float g=dot(ta.rgb,vec3(.33));tn.b=.56-.12*smoothstep(.25,.6,g);}
      else if(hair){ta=texture(uSkin,vec3(fU,0.));al=clamp((ta.a-.40)/max(fwidth(ta.a),.35)+.5,0.,1.);tn.b=.42;}
      else if(fL>49.5){vec2 q=fL==50.?vec2(fU.x*24.,fU.y*420.):vec2(fU.x*900.,fU.y*420.);vec2 w=fwidth(q);vec2 a=abs(fract(q)-.5)*2.;float th=max(smoothstep(.45,.7,a.x),smoothstep(.45,.7,a.y));al=mix(th*.55+.42,.74,smoothstep(.2,.6,max(w.x,w.y)));tn.b=.40;}
      else if(fL==48.){ta=texture2D(uHX,fU);tn=vec4(.5,.5,.62,1.);}
      else{float l=min(cl?12.:fL,15.);ta=texture(uHA,vec3(fU,l));tn=texture(uHN,vec3(fU,l));if(cl){float g=texture(uHA,vec3(fU*.23+.4,12.)).g;ta.rgb*=.86+.30*smoothstep(.2,.9,g);tn.b=.92;}}
      if(al<.1)discard;diffuseColor.a=al;diffuseColor.rgb=ta.rgb*fC.rgb;
      if(cl)diffuseColor.rgb*=mix(vec3(.74,.68,.60),vec3(1.),smoothstep(.0,.38,vWP.y-iGy));cv=fS;`.replace('vWP.y-iGy','fH')).replace('varying float fS;','varying float fS,fH;');
    sh.vertexShader=sh.vertexShader.replace('varying float fS;','varying float fS,fH;').replace('fS=aSky*aSky;','fS=aSky*aSky;fH=transformed.y-iPos.y;');
    f=f.replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(tn.b,.08,1.);').replace('#include <metalnessmap_fragment>','float metalnessFactor=fL==13.?.8:0.;');
    f=f.replace('#include <normal_fragment_maps>',`vec3 Nw=dot(vWN,vWN)>1e-3?normalize(vWN)*(gl_FrontFacing||skin?1.:-1.):normalize(cross(dFdx(vWP),dFdy(vWP)));vec3 ng=normalize((viewMatrix*vec4(Nw,0.)).xyz);normal=ng;
      if(!hair&&fL<49.){vec3 dx=dFdx(vWP),dy=dFdy(vWP);vec2 ux=dFdx(fU),uy=dFdy(fU);float dt=ux.x*uy.y-ux.y*uy.x;if(abs(dt)>1e-14){vec3 Tg=normalize((dx*uy.y-dy*ux.y)/dt),Bg=normalize((-dx*uy.x+dy*ux.x)/dt);vec2 q=(tn.rg*2.-1.)*.9;normal=normalize((viewMatrix*vec4(normalize(Tg*q.x+Bg*q.y+Nw*sqrt(max(.05,1.-dot(q,q)))),0.)).xyz);}}
      if(skin){float h=dot(diffuseColor.rgb,vec3(.33));vec3 px=dFdx(-vViewPosition),py=dFdy(-vViewPosition);vec3 r1=cross(py,normal),r2=cross(normal,px);float D=dot(px,r1);vec3 g=sign(D)*(dFdx(h)*r1+dFdy(h)*r2)*.010;if(abs(D)>1e-12)normal=normalize(abs(D)*normal-g);}`);
    f=f.replace('#include <lights_fragment_begin>',T.ShaderChunk.lights_fragment_begin.replace('#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )','#if 0'));
    f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      {vec3 up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);float a=pow(clamp(fB.x,0.,1.),.64)*pow(cv,.8);vec3 E=getIBLIrradiance(normalize(normal+up*.45));
      #if NUM_HEMI_LIGHTS>0
      E+=getHemisphereLightIrradiance(hemisphereLights[0],normal);
      #endif
      float dn=.5-.5*dot(normal,up);vec3 I=E*a+uSunE*(fB.y*1.45+.030*dn*(uS0.x+uS0.y+uS0.z+uS1.x+uS1.y))*vec3(1.10,.98,.82)*mix(.35,1.,cv)+uLa*fB.z*6.*(.6+.4*cv);
      vec3 bl=skin?vec3(1.10,.96,.92):vec3(1.);reflectedLight.indirectDiffuse=I*bl*material.diffuseColor*RECIPROCAL_PI;reflectedLight.indirectSpecular*=a;reflectedLight.directDiffuse*=mix(1.,smoothstep(.0,.35,cv),.6);
      vec3 sd=normalize((viewMatrix*vec4(uSunDir,0.)).xyz);float nl=dot(ng,sd),day=uS0.x+uS0.y+uS0.z+uS1.x+uS1.y;float nv=1.-saturate(dot(normal,normalize(vViewPosition)));
      if(skin)reflectedLight.directDiffuse+=diffuseColor.rgb*uSunE*vec3(.30,.07,.03)*RECIPROCAL_PI*smoothstep(-.30,.05,nl)*(1.-smoothstep(.05,.5,nl))*.30*cv*day*fB.x;
      if(cl){reflectedLight.indirectDiffuse+=I*diffuseColor.rgb*RECIPROCAL_PI*pow(nv,3.)*.45;reflectedLight.directDiffuse+=diffuseColor.rgb*uSunE*RECIPROCAL_PI*max(-nl,0.)*.07*cv*day*fB.x;}}`);
    f=f.replace('uniform vec3 uSunE,uLa;','uniform vec3 uSunE,uLa,uS0;uniform vec2 uS1;');
    f=f.replace('#include <opaque_fragment>','{float q_=dot(outgoingLight,vec3(1.));if(!(q_>=0.&&q_<2000.))outgoingLight=diffuseColor.rgb*.2;}\n#include <opaque_fragment>');sh.fragmentShader=f};
  m.customProgramCacheKey=()=>'folk';return m}
function dep(u){const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,u);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\n'+VS).replace('#include <begin_vertex>','vec3 transformed,dn;body(transformed,dn);')};m.customProgramCacheKey=()=>'folkd';return m}
// who plays whom inside the rebuilt area
const AS={yangban:'yangban',yangban2:'yangban',elder:'yangban',student:'yangban',scholar:'yangban',commoner:'porter',commoner2:'porter',peddler:'porter',porter:'porter',porterJ:'porter',farmer:'porter',servant:'porter',slave:'porter',watch:'porter',woman:'woman',womanB:'woman',womanJ:'woman',womanP:'woman',lady:'woman',ladyN:'woman',boy:'boy',girl:'boy'};
const KEY={yangban:'yangban',porter:'commoner',woman:'womanB',boy:'boy',merchant:'merchants',buyer:'yangban2',elder:'elder',servant:'servant',vendor:'stall',lady:'madam',guard:'soldier',official:'officialR',officialw:'officialB',eunuch:'eunuch',student:'student',studentw:'student',reader:'students',washer:'womans',squatter:'merchants',squatwife:'womans',mother:'womanB',farmer:'farmer',hand:'servant',granny:'womanP',porter2:'porter',watergirl:'womanJ'};
const h=(a)=>a.map(s=>{const c=new T.Color(s);return[c.r,c.g,c.b]});
// dye differences between copies: multiplied onto jacket or robe, then trousers or skirt; [skins]
const ALT={commoner:'farmer',peddler:'porter',girl:'boy'}, // people the districts ask for who have no figure of their own
  STEP={servant:'porter',guard:'runner',warder:'runner',student:'studentw',official:'officialw',councillor:'officialw',scribe:'studentw',merchant:'porter',farmer:'porter',hand:'porter',elder:'yangban',buyer:'yangban',lady:'woman',mother:'woman',granny:'woman'}; // and those whose own figure only stands: who walks in their place
const DY={yangban:[[[1,1,1],[.93,.96,1.0],[.86,.93,.90],[1,.97,.90],[.80,.88,.95]],[[1,1,1]],[1,2]],porter:[[[1,1,1],[1.12,1.10,1.06],[.86,.84,.80],[.95,.90,.82]],[[1,1,1],[.88,.87,.84],[1.1,1.08,1.02]],[1,2,3]],woman:[[[1,1,1],[1.0,.93,.72],[.86,.97,.90],[1,.90,.88]],[[1,1,1],[2.6,.62,.42],[1.5,1.2,.60],[3.2,2.3,1.25],[.9,1.25,.75]],[4,5]],merchant:[[[1,1,1],[.90,.95,.97],[.97,.93,.84]],[[1,1,1]],[1,2,3]],buyer:[[[1,1,1],[1.12,1.08,1.02],[.80,.92,.86]],[[1,1,1]],[1,2]],elder:[[[1,1,1],[.95,.93,.86]],[[1,1,1]],[3]],servant:[[[1,1,1],[1.15,1.15,1.12],[.80,.84,.88]],[[1,1,1]],[2,3]],vendor:[[[1,1,1],[1.05,.95,.80]],[[1,1,1],[1.1,.85,.7]],[5,6]],washer:[[[1,1,1],[.93,.97,.90],[1,.94,.84]],[[1,1,1],[1.3,1.1,.8],[.8,1,1.2]],[4,5]],lady:[[[1,1,1],[.88,.97,.90],[1,.92,.80]],[[1,1,1],[.28,.75,1.75],[.35,1.1,.8]],[4]],boy:[[[1,1,1],[1.05,1.02,.95]],[[1,1,1],[.85,.86,.88]],[1]],guard:[[[1,1,1]],[[1,1,1]],[1,2,3]],official:[[[1,1,1]],[[1,1,1]],[1,2,3]],officialw:[[[1,1,1]],[[1,1,1]],[1,2]],eunuch:[[[1,1,1],[.85,.95,.92]],[[1,1,1]],[1,2]],student:[[[1,1,1],[.80,.92,.96],[.90,.97,.93],[1,.98,.93]],[[1,1,1]],[1,2]],studentw:[[[1,1,1],[.80,.92,.96],[.90,.97,.93]],[[1,1,1]],[1,2]],reader:[[[1,1,1],[.80,.92,.96],[.90,.97,.93],[1,.97,.91]],[[1,1,1]],[1,2]]};
{const m=[[1,1,1],[1.10,1.06,.98],[.84,.84,.84],[.94,.88,.78],[.80,.88,.95]],l=[[1,1,1],[.88,.87,.84],[1.08,1.05,.98]],j=[[1,1,1],[1,.93,.74],[.86,.97,.90],[1,.88,.84]],k=[[1,1,1],[1.3,1.1,.8],[.8,1,1.2],[.92,.9,.86]];Object.assign(DY,{squatter:[m,l,[2,3]],hand:[m,l,[1,2,3]],farmer:[m,l,[2,3]],porter2:[m,l,[1,2,3]],squatwife:[j,k,[4,5]],mother:[j,k,[4]],granny:[j,k,[6]],warder:[[[1,1,1]],[[1,1,1]],[2,3]],runner:[[[1,1,1]],[[1,1,1]],[2,3]],councillor:[[[1,1,1]],[[1,1,1]],[3]],held:[[[1,1,1],[.88,.86,.82],[1.06,1.04,1]],[[1,1,1]],[2,3]],accused:[[[1,1,1]],[[1,1,1]],[2]],uinyeo:[[[1,1,1],[.92,.97,1]],[[1,1,1]],[4]],watergirl:[j,k,[4,5]]})}
{const g=[[1,1,1],[1.10,1.08,1.02],[.86,.86,.86],[.96,.90,.80]],p=[[1,1,1],[.9,.88,.84]];Object.assign(DY,{monk:[g,p,[1,2]],monkp:[g,p,[3,2]],monkr:[g,p,[1,2,3]],monkh:[g,p,[1,2]],abbot:[[[1,1,1]],p,[3]],woodmonk:[g,p,[1,2]],novice:[g,p,[1]],nun:[g,p,[4,5]],nunp:[g,p,[4,5]],nunw:[g,p,[5,6]],nuns:[g,p,[6]]});for(const k of['monk','monkp','monkr','monkh','abbot','woodmonk','novice'])KEY[k]='monk';for(const k of['nun','nunp','nunw','nuns'])KEY[k]='nun'} // the temples
// court colours, multiplied onto the undyed robe: crimson, blue, green; and a court lady's jade jacket over a deep blue skirt
export const ROBE={red:[.60,.075,.075],blue:[.060,.165,.46],green:[.075,.29,.19]};export const JADE=[.30,.62,.44],NAVY=[.05,.62,1.0];
class Set_{constructor(scene,g,cap,m,d,cast){this.cap=cap;this.at=[];for(const[k,s]of[['iPos',4],['iVar',4],['iA',4],['iB',4],['iL0',4],['iL1',4]]){const a=new T.InstancedBufferAttribute(new Float32Array(cap*s),s).setUsage(T.DynamicDrawUsage);g.setAttribute(k,a);this.at.push(a)}this.g=g;const o=this.m=new T.Mesh(g,m);o.frustumCulled=false;o.castShadow=cast;o.receiveShadow=true;o.customDepthMaterial=d;o.visible=false;scene.add(o);this.n=0}
  push(...v){if(this.n>=this.cap)return;v.forEach((a,i)=>this.at[i].array.set(a,this.n*4));this.n++}
  end(){const n=this.n;this.g.instanceCount=n;this.m.visible=n>0;if(n)for(const a of this.at){a.clearUpdateRanges();a.addUpdateRange(0,n*4);a.needsUpdate=true}this.n=0}}
const T8=(d,o,n,k,A=Uint8Array)=>{const a=new A(n*k),s=new A(d.buffer,d.byteOffset+o,n*k);for(let c=0;c<k;c++){let v=0;for(let i=0,q=c*n;i<n;i++,q++){v+=s[q];a[i*k+c]=v}}return a};
export class Folk{
  constructor(scene,all){this.s=scene;this.j=all;this.K={};this.A=[];this.P=[];this.L=new Float32Array(8);this.t=0}
  init(raw,step){const p=(this.q||Promise.resolve()).then(()=>this.open(raw,step));this.q=p.catch(()=>{});return p} // one set of figures after the other: they share the fields h and d
  async open(raw,step){const n=new Uint32Array(raw,0,1)[0];this.h=JSON.parse(new TextDecoder().decode(new Uint8Array(raw,4,n)));this.d=new Uint8Array(raw,4+n);const ks=Object.keys(this.h);for(let i=0;i<ks.length;i++){this.K[ks[i]]=this.make(ks[i]);step((i+1)/ks.length);await new Promise(r=>setTimeout(r))}this.d=null}
  idx(o,m){const d=this.d,I=new Uint32Array(m);let v=0;for(let i=0;i<m;i++){const z=d[o+i]|d[o+m+i]<<8|d[o+2*m+i]<<16;v+=(z>>>1)^-(z&1);I[i]=v}return I}
  make(nm){const e=this.h[nm],d=this.d,n=e.nv,q2=e.mo==='walk'?1:2,N=e.N/q2,K=e.K,n3=n*3,q=T8(d,e.p,n,3,Uint16Array),mu=new Float32Array(n3);for(let i=0;i<n3;i++)mu[i]=e.lo[i%3]+q[i]/65535*e.sz[i%3];
    const B=e.b.map(([o,w])=>{const a=T8(d,o,n,3,w?Int16Array:Int8Array),k=w?32767:127,f=new Float32Array(n3);for(let i=0;i<n3;i++)f[i]=a[i]/k;return f});
    const I=this.idx(e.i,e.ni),I1=this.idx(e.i1,e.n1),da=this.idx(e.da,e.nd),db=this.idx(e.db,e.nd);
    // every frame: shape = average + weighted movements; then smooth normals across the seams
    const P=new Float32Array(n3),X=new Float32Array(n3),rows=Math.ceil(n*N/W),tx=new Uint16Array(W*rows*4),lo=[9,9,9],hi=[-9,-9,-9];const F=[];
    for(let f=0;f<N;f++){const p=new Float32Array(mu);for(let k=0;k<K;k++){const w=e.W[f*q2*K+k],b=B[k];if(Math.abs(w)>1e-5)for(let i=0;i<n3;i++)p[i]+=w*b[i]}for(let i=0;i<n3;i++){const c=i%3,v=p[i];if(v<lo[c])lo[c]=v;if(v>hi[c])hi[c]=v}F.push(p)}
    const sz=hi.map((v,i)=>Math.max(v-lo[i],1e-4));
    for(let f=0;f<N;f++){const p=F[f];X.fill(0);for(let i=0;i<I.length;i+=3){const a=I[i]*3,b=I[i+1]*3,c=I[i+2]*3,ux=p[b]-p[a],uy=p[b+1]-p[a+1],uz=p[b+2]-p[a+2],vx=p[c]-p[a],vy=p[c+1]-p[a+1],vz=p[c+2]-p[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;X[a]+=x;X[a+1]+=y;X[a+2]+=z;X[b]+=x;X[b+1]+=y;X[b+2]+=z;X[c]+=x;X[c+1]+=y;X[c+2]+=z}
      for(let i=0;i<e.nd;i++){const a=da[i]*3,b=db[i]*3;X[b]+=X[a];X[b+1]+=X[a+1];X[b+2]+=X[a+2]}for(let i=0;i<e.nd;i++){const a=da[i]*3,b=db[i]*3;X[a]=X[b];X[a+1]=X[b+1];X[a+2]=X[b+2]}
      let o=f*n*4;for(let i=0;i<n3;i+=3,o+=4){tx[o]=(p[i]-lo[0])/sz[0]*65535;tx[o+1]=(p[i+1]-lo[1])/sz[1]*65535;tx[o+2]=(p[i+2]-lo[2])/sz[2]*65535;let x=X[i],y=X[i+1],z=X[i+2];const l=1/(Math.abs(x)+Math.abs(y)+Math.abs(z)||1);x*=l;y*=l;z*=l;if(z<0){const a=x;x=(1-Math.abs(y))*(x>=0?1:-1);y=(1-Math.abs(a))*(y>=0?1:-1)}tx[o+3]=Math.round((x+1)*127.5)|Math.round((y+1)*127.5)<<8}}
    const t=new T.DataTexture(tx,W,rows,T.RGBAIntegerFormat,T.UnsignedShortType);t.internalFormat='RGBA16UI';t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true;t.onUpdate=()=>{t.image.data=null;t.onUpdate=null};
    const u={uV:{value:t},uLo:{value:new T.Vector3(...lo)},uSz:{value:new T.Vector3(...sz)},uN:{value:new T.Vector2(n,N)}},m=mat(u),dm=dep(u);
    const uu=T8(d,e.u,n,2,Uint16Array),V=new Float32Array(n*2);for(let i=0;i<n*2;i++)V[i]=e.ul[i%2]+uu[i]/65535*e.us[i%2];const at={position:new T.BufferAttribute(mu,3),uv:new T.BufferAttribute(V,2),aCol:new T.BufferAttribute(T8(d,e.c,n,4),4,true),aSky:new T.BufferAttribute(T8(d,e.s,n,1),1,true)};
    const g=ix=>{const o=new T.InstancedBufferGeometry();for(const k in at)o.setAttribute(k,at[k]);o.setIndex(new T.BufferAttribute(ix,1));return o};const w=e.mo==='walk';
    return{e,near:new Set_(this.s,g(I),Q.level?10:5,m,dm,true),far:new Set_(this.s,g(I1),Q.level?90:40,m,dm,true),fps:28}}
  // people who stay in one place: [who, x, y, z, facing, seed]
  stand(area){if(area.stand){area.stand(this);return}const A=this.A;let n=0;const F=.64,add=(k,x,z,yaw,y)=>A.push([k,x,y??terrainH(x,z)+.012,z,yaw,(++n*.6180339)%1,area]);
    for(const S of area.sites){if(!/^shop/.test(S.gk))continue;const at=(x,z)=>[S.x+x*S.c+z*S.sn,S.z-x*S.sn+z*S.c],sm=/^shop_s/.test(S.gk),X2=sm?1.433:0,[mx,mz]=at(X2+1.0-.057,1.26);add('merchant',mx,mz,S.r+.12,S.y+F+.065);const r=(n*.754877)%1;
      if(r<.62){const[bx,bz]=at(X2+.55+r*1.3,sm?3.75:3.72);add(r<.25?'buyer':r<.40?'servant':r<.52?'elder':'lady',bx,bz,S.r+PI-.15+r*.5)}}
    for(const S of area.sites)if(S.gk==='p_vendor@N')add('vendor',S.x+S.sn*-1.05,S.z-S.c*1.05,S.r);
    const pr=(a,b,x,z,t,g=1.15)=>{add(a,x-S_(t)*g/2,z-C(t)*g/2,t);add(b,x+S_(t)*g/2,z+C(t)*g/2,t+PI)},S_=S;pr('buyer','elder',24.6,-8.2,1.9);pr('servant','lady',31.6,43.4,.5,1.3);pr('buyer','servant',-9.5,-8.6,2.6);pr('elder','buyer',14.2,3.0,1.2);add('servant',15.0,-13.6,-2.4);add('lady',-3.1,-10.9,2.7);add('elder',38.4,-10.8,2.6);add('servant',52.5,-9.0,-.8)}
  hide(){for(const k in this.K)for(const s of[this.K[k].near,this.K[k].far]){s.n=0;s.end()}}
  on(x,z){return this.j.among(x,z)?1:this.j.hou.on?2:0} // 2: ordinary streets, where the earlier figures still play those without a new model and everyone far off
  walks(o){return AS[o.k]?1:o.k==='@ox'||o.k==='@cart'||this.on(o.x,o.z)===2?0:2} // 1: plays one of the new walkers, 2: turns back at the edge
  pace(o){const e=this.K[AS[o.k]].e;return Math.abs(e.st)/e.N*28*(1.02+.22*o.sd)*o.sc}
  begin(near,ni,dt){this.near=near;this.ni=ni;this.dt=dt}
  // someone who walks a fixed round: closed path through the given points
  walker(area,k,pts,at,o={}){k=ALT[k]||k;k=STEP[k]||k;const n=pts.length,q=[];for(let i=0;i<n;i++){const[a,b,c,d]=[-1,0,1,2].map(j=>pts[(i+j+n)%n]),m=Math.max(2,Math.ceil(Math.hypot(c[0]-b[0],c[1]-b[1])/.6));for(let j=0;j<m;j++){const t=j/m,t2=t*t,t3=t2*t,w=[-.5*t3+t2-.5*t,1.5*t3-2.5*t2+1,-1.5*t3+2*t2+.5*t,.5*t3-.5*t2];q.push([0,1].map(c_=>a[c_]*w[0]+b[c_]*w[1]+c[c_]*w[2]+d[c_]*w[3]))}}const s=[0];for(let i=0;i<q.length;i++){const a=q[i],b=q[(i+1)%q.length];s.push(s[i]+Math.hypot(a[0]-b[0],a[1]-b[1]))}this.P.push({area,k,q,s,len:s[q.length],y:null,d:(at||0)*s[q.length],sd:(this.P.length*.6180339+.21)%1,...o})}
  round(o){const n=o.q.length,m=o.d%o.len;let lo=0,hi=n;while(hi-lo>1){const c=(lo+hi)>>1;o.s[c]<=m?lo=c:hi=c}const a=o.q[lo],b=o.q[(lo+1)%n],c=o.q[(lo+2)%n],t=(m-o.s[lo])/((o.s[lo+1]-o.s[lo])||1);if(!o.y)o.y=o.q.map(([x,z])=>this.j.city.ground(x,z,o.low?terrainH(x,z)+2.6:1e9));const y0=Math.atan2(b[0]-a[0],b[1]-a[1]);let dy=Math.atan2(c[0]-b[0],c[1]-b[1])-y0;dy=Math.atan2(S(dy),C(dy));return[a[0]+(b[0]-a[0])*t,o.y[lo]+(o.y[(lo+1)%n]-o.y[lo])*t,a[1]+(b[1]-a[1])*t,y0+dy*t]}
  put(k,x,y,z,yaw,sd,f,sc,d,ref,dy){const q=this.K[k];if(!q)return;const D=DY[k],a=dy?.a||D[0][(sd*7919|0)%D[0].length],b=dy?.b||D[1][(sd*6151|0)%D[1].length],s=D[2][(sd*4421|0)%D[2].length],L=this.j.light(x,z,this.L);if(k==='merchant'&&!dy?.out){const c=C(yaw),n=S(yaw);this.j.light(x+n*2.6,z+c*2.6,L);L[0]*=.55}const t=.94+((sd*331)%1)*.12;
    (d<(dy?.out?5:Q.level?10:6)?q.near:q.far).push([x,y,z,yaw],[f,sc,dy?.g||0,0],[...a,t],[...b,s],[Math.max(L[0],.12),L[1],L[2],L[3]],[L[4],L[5],L[6],L[7]]);if(d<9)this.near.push({k:dy?.k||KEY[k],x,y,z,sc,d,ref:ref||null,sd,fk:k})}
  take(k,x,y,z,yaw,sd,sp,sc,ref,d){if(ref?.st)return false;const at=this.j.on&&this.on(x,z);if(!at)return false;if(k==='ox'||k==='oxPlain'||k==='cart')return false;const w=AS[k];if(at===2&&(!w||d>70||!ref||ref.dd===undefined))return false;if(!w||!ref||ref.dd===undefined)return true;
    const e=this.K[w].e,c=(w==='boy'?.93+sd*.18:.96+sd*.07);let f=ref.dd/(Math.abs(e.st)*c)*e.N+sd*e.N;this.put(w,x,y,z,yaw,sd,f,c,d,ref);return true}
  end(){const p=this.cam;if(this.j.on&&p){const tm=U.uTime.value;if(!(this.ni>1))for(const e_ of this.A){let[k,x,y,z,yaw,sd,ar,dy]=e_;k=ALT[k]||k;if(!ar.on||this.ni&&ar.pal&&/^official|^lady/.test(k))continue;if(this.j.str.cut(e_,ar,k,x,z))continue;if(y===null)y=e_[2]=this.j.city.ground(x,z,1e9);const d=Math.hypot(x-p.x,y+1-p.y,z-p.z);if(d>(Q.level?150:80))continue;const e=this.K[k]?.e;if(!e)continue;this.put(k,x,y,z,yaw,sd,(tm*(10+sd*4)+sd*24)%(e.N/2),.965+sd*.07,d,null,dy)}if(!(this.ni>1))for(const o of this.P){if(!o.area.on||this.j.str.cut(o,o.area,o.k,...o.q[o.q.length>>1]))continue;const e=this.K[o.k]?.e;if(!e)continue;const c=.965+o.sd*.06;o.d+=(o.v??Math.abs(e.st)/e.N*28*(1.0+.12*o.sd)*c)*Math.min(.1,this.dt||0);const[x,y,z,yaw]=this.round(o),d=Math.hypot(x-p.x,y+1-p.y,z-p.z);if(d<(Q.level?170:90))this.put(o.k,x,y,z,yaw,o.sd,o.d/(Math.abs(e.st)*c)*e.N%e.N,c,d,null,o.dy)}}for(const k in this.K){this.K[k].near.end();this.K[k].far.end()}}
}
