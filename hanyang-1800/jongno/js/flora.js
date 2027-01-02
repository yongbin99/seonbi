// Trees, shrubs, gardens and grass. Meshes come from data/trees.txt (tools/trees.py), positions from data/plants.txt
// (tools/plant.py). Near trees are full meshes, middle ones lighter meshes, far ones cards photographed from the
// mesh at start-up (colour + normal, three heights of view), so that they are lit like the real thing.
import * as T from 'three';
import {U,D,unpack,Q,clamp,rng,terrainH,splat,fogPatch,Inst} from './core.js';
import {pic} from './edition.js';
import {VINE,kindOf,seat} from './hou.js';
const PI=Math.PI,K=['pine0','pine1','zelk','oak','willow','ginkgo','fruit','jujube','juniper','shrub','azalea','hedge','grass','sward','reed','holly','veg','pepper','gourd','lotus'],KI=Object.fromEntries(K.map((k,i)=>[k,i])),NT=11;
const TR=[.24,.28,.50,.27,.36,.66,.14,.12,.36];const F={};let hdr;
export async function loadFlora(){
  const im=async u=>{const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'})};
  const [b,p,lf,bk,np]=await Promise.all([unpack('trees'),unpack('plants'),im('tex/leaf.webp'),im('tex/bark.jpg'),im(pic('data/noplant.png'))]);
  const n=new DataView(b).getUint32(0,true);hdr=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n)));const o=4+n;
  F.geo=K.map(k=>hdr[k].l.map(e=>{const g=new T.BufferGeometry(),A=(n_,a,s,z)=>g.setAttribute(n_,new T.BufferAttribute(a,s,z));A('position',Float32Array.from(new Int16Array(b,o+e.p,e.nv*4),v=>v/1500),4);A('normal',new Int8Array(b,o+e.n,e.nv*4),4,true);A('uv',Float32Array.from(new Int16Array(b,o+e.u,e.nv*2),v=>v/2048),2);A('aCol',new Uint8Array(b,o+e.c,e.nv*4),4,true);g.setIndex(new T.BufferAttribute(new Uint16Array(b,o+e.i,e.ni),1));return g}));
  for(const g of F.geo.flat()){const p4=g.attributes.position.array,p3=new Float32Array(p4.length/4*3),n4=g.attributes.normal.array,n3=new Int8Array(p3.length);for(let i=0,j=0;i<p4.length;i+=4,j+=3)for(let q=0;q<3;q++){p3[j+q]=p4[i+q];n3[j+q]=n4[i+q]}g.setAttribute('position',new T.BufferAttribute(p3,3));g.setAttribute('normal',new T.BufferAttribute(n3,3,true))}
  F.leaf=leafTex(lf);F.bark=arr(bk);F.plants=p;
  const c=new OffscreenCanvas(np.width,np.height),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(np,0,0);const d=x.getImageData(0,0,np.width,np.height).data;D.np=new Uint8Array(np.width*np.height);for(let i=0;i<D.np.length;i++)D.np[i]=d[i*4]>200?2:d[i*4]>60?1:0;D.npN=np.width}
let UR;const urb=(x,z)=>{if(!UR){const n=D.sN,m=128,q=n/m;let a=new Float32Array(m*m);for(let j=0;j<n;j+=2)for(let i=0;i<n;i+=2)a[(j/q|0)*m+(i/q|0)]+=D.built[j*n+i]/255*4/q/q;UR=new Float32Array(m*m);for(let j=1;j<m-1;j++)for(let i=1;i<m-1;i++){let s=0;for(let b=-1;b<2;b++)for(let c=-1;c<2;c++)s+=a[(j+b)*m+i+c]/9;UR[j*m+i]=s}}const i=((x-D.W.x0)/64)|0,j=((z-D.W.z0)/64)|0;return i<0||j<0||i>127||j>127?0:UR[j*128+i]};
export const noPlant=(x,z)=>{const n=D.npN,i=((x-D.W.x0)*n/8192)|0,j=((z-D.W.z0)*n/8192)|0;return i<0||j<0||i>=n||j>=n?D.open?.(x,z)?2:0:D.np[j*n+i]};
function leafTex(bm){const S=512,c=new OffscreenCanvas(S,S),x=c.getContext('2d',{willReadFrequently:true}),o=new Uint8Array(S*S*4*16);for(let i=0;i<16;i++){x.clearRect(0,0,S,S);x.drawImage(bm,(i%4)*S,(i>>2)*S,S,S,0,0,S,S);const d=x.getImageData(0,0,S,S).data;let r=0,g=0,b=0,n=0;for(let k=0;k<d.length;k+=4)if(d[k+3]>200){r+=d[k];g+=d[k+1];b+=d[k+2];n++}for(let k=0;k<d.length;k+=4)if(d[k+3]<12){d[k]=r/n;d[k+1]=g/n;d[k+2]=b/n}o.set(d,i*S*S*4)}const t=new T.DataArrayTexture(o,S,S,16);t.format=T.RGBAFormat;t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t}
function arr(bm){const S=512,c=new OffscreenCanvas(S,S),x=c.getContext('2d',{willReadFrequently:true}),o=new Uint8Array(S*S*4*8);for(let i=0;i<8;i++){x.drawImage(bm,(i%4)*S,(i>>2)*S,S,S,0,0,S,S);o.set(x.getImageData(0,0,S,S).data,i*S*S*4)}const t=new T.DataArrayTexture(o,S,S,8);t.format=T.RGBAFormat;t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=8;t.needsUpdate=true;return t}
// ---------- materials
const VP=`attribute vec4 aCol;attribute vec4 iPos,iVar;varying vec4 vCol;varying vec2 vU;varying vec3 vWP,vWN;varying vec2 vS;uniform float uTime;
void sway(inout vec3 p){float a=aCol.b;float t=uTime,q=iPos.x*.13+iPos.z*.17;float g=.6+.4*sin(t*.35+q*.6);p.x+=a*g*(sin(t*1.25+q)*.055+sin(t*3.7+q*3.+p.y*2.+p.z*3.)*.018);p.z+=a*g*(cos(t*1.05+q*1.3)*.045+cos(t*4.3+q*2.+p.x*3.)*.016);}`;
const PLACE=`transformed*=iVar.w;sway(transformed);float ic=cos(iPos.w),is=sin(iPos.w);mat2 im=mat2(ic,-is,is,ic);transformed.xz=im*transformed.xz;transformed+=iPos.xyz;`;
const FH=`precision highp sampler2DArray;uniform sampler2DArray uLeaf,uBark;varying vec4 vCol;varying vec2 vU,vS;varying vec3 vWN;
// leaf sheet: cell from the vertex colour, coverage kept as the image shrinks
vec4 leafT(float c){vec2 q=vec2(fract(vU.x*4.),fract(vU.y*4.));vec2 dx=dFdx(vU)*4.,dy=dFdy(vU)*4.;vec4 t=textureGrad(uLeaf,vec3(q,c),dx,dy);float l=.5*log2(max(dot(dx,dx),dot(dy,dy))*262144.+1e-6);t.a*=1.+max(0.,l)*((c>4.5&&c<6.5)||c>13.5&&c<14.5?.05:.28);return t;}`;
const uni=()=>({uLeaf:{value:F.leaf},uBark:{value:F.bark}});
const LIT=`#if NUM_DIR_LIGHTS>0
 {vec3 V=normalize(vViewPosition);vec3 Lr=directionalLights[0].direction;float th=pow(clamp(dot(-V,Lr)*.55+.45,0.,1.),3.)*.42+.05;
 #ifdef TWO_SUNS
 float sv=receiveShadow?sunShadow():1.;
 #elif defined(USE_SHADOWMAP)&&NUM_DIR_LIGHT_SHADOWS>0
 float sv=receiveShadow?getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,directionalLightShadows[0].shadowIntensity,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]):1.;
 #else
 float sv=1.;
 #endif
 reflectedLight.directDiffuse+=lfK*sv*th*directionalLights[0].color*diffuseColor.rgb*vec3(1.05,1.08,.6)*RECIPROCAL_PI*2.2*vCol.r;reflectedLight.directSpecular*=1.-lfK*.8;reflectedLight.indirectSpecular*=1.-lfK*.6;}
#endif`;
export function floraMat(){const m=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.72,metalness:0,envMapIntensity:.55});m.alphaToCoverage=true;
  m.onBeforeCompile=sh=>{fogPatch(sh);Object.assign(sh.uniforms,uni());let v=sh.vertexShader;
    v=v.replace('#include <common>','#include <common>\n'+VP).replace('#include <beginnormal_vertex>',`vec3 objectNormal=vec3(normal);vec3 transformed=vec3(position);${PLACE}objectNormal.xz=im*objectNormal.xz;`).replace('#include <begin_vertex>','').replace('#include <project_vertex>','#include <project_vertex>\nvCol=aCol;vU=uv;vWP=transformed;vWN=objectNormal;vS=iVar.xy;');sh.vertexShader=v;
    let f=sh.fragmentShader;f=f.replace('#include <common>','#include <common>\n'+FH);
    f=f.replace('#include <map_fragment>',`float lay=floor(vCol.a*255.+.5);float lfK=lay<19.5?1.:0.;vec3 bn=vec3(.5,.5,1.);if(lfK>.5){vec4 t=leafT(lay);float a=(t.a-.42)/max(fwidth(t.a),.0001)+.5;if(a<.35)discard;diffuseColor.a=clamp(a,0.,1.);
 float g=vCol.g*.6+vS.x*.4;vec3 tint=mix(vec3(.80,.90,.72),vec3(1.14,1.08,.86),g);if(vS.y>1.5)tint*=vec3(1.05,1.02,.8);diffuseColor.rgb=t.rgb*tint*mix(.42,1.,vCol.r);}
 else{float b=lay-20.;vec4 t=texture(uBark,vec3(vU,b));diffuseColor.rgb=pow(t.rgb,vec3(2.2))*vCol.r;bn=texture(uBark,vec3(vU,b+4.)).rgb;diffuseColor.a=1.;}`);
    f=f.replace('#include <normal_fragment_maps>',`if(lfK<.5){vec3 dx=dFdx(vWP),dy=dFdy(vWP);vec2 ux=dFdx(vU),uy=dFdy(vU);float dt=ux.x*uy.y-ux.y*uy.x;if(abs(dt)>1e-12){vec3 Tg=normalize((dx*uy.y-dy*ux.y)/dt),Bg=normalize((-dx*uy.x+dy*ux.x)/dt);vec2 q=(bn.rg*2.-1.)*1.3;normal=normalize((viewMatrix*vec4(normalize(Tg*q.x+Bg*q.y+normalize(vWN)),0.)).xyz);}}
 else normal=normalize((viewMatrix*vec4(normalize(normalize(vWN)+vec3(0.,.35,0.)),0.)).xyz);`);
    f=f.replace('#include <roughnessmap_fragment>','float roughnessFactor=lfK>.5?.62:.95;').replace('#include <lights_fragment_end>',LIT+'\n#include <lights_fragment_end>');sh.fragmentShader=f};
  m.customProgramCacheKey=()=>'flora';return m}
export function floraDepth(){const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,uni(),{uTime:U.uTime});sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\n'+VP).replace('#include <begin_vertex>',`vec3 transformed=vec3(position);${PLACE}vCol=aCol;vU=uv;vS=vec2(0.);vWP=transformed;vWN=vec3(0.);`);sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;\n'+FH).replace('#include <map_fragment>','float lay=floor(vCol.a*255.+.5);if(lay<19.5&&leafT(lay).a<.4)discard;')};m.customProgramCacheKey=()=>'floraD';return m}
// ---------- cards photographed from the meshes
const EL=[.06,.70,1.30],AZ=2,COL=EL.length*AZ;
function bake(r){const C=Q.level?256:128,w=C*COL,h=C*NT,mk=()=>new T.WebGLRenderTarget(w,h,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter,anisotropy:4,depthBuffer:true});const rt=[mk(),mk()];F.sz=[];
  const cam=new T.OrthographicCamera(-1,1,1,-1,.1,200),sc=new T.Scene(),mat=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...uni(),uM:{value:0},uV:{value:new T.Matrix3()}},vertexShader:`attribute vec4 aCol;varying vec4 vCol;varying vec2 vU,vS;varying vec3 vWN;void main(){vCol=aCol;vU=uv;vS=vec2(0.);vWN=normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader:FH+`uniform float uM;uniform mat3 uV;void main(){float lay=floor(vCol.a*255.+.5);vec3 c;if(lay<19.5){vec4 t=leafT(lay);if(t.a<.42)discard;c=t.rgb*mix(vec3(.80,.90,.72),vec3(1.14,1.08,.86),vCol.g)*mix(.42,1.,vCol.r);}else c=pow(texture(uBark,vec3(vU,lay-20.)).rgb,vec3(2.2))*vCol.r;vec3 n=normalize(vWN+(lay<19.5?vec3(0.,.35,0.):vec3(0.)));gl_FragColor=uM<.5?vec4(sqrt(c),1.):vec4(uV*n*.5+.5,1.);}`});
  const me=new T.Mesh(new T.BufferGeometry(),mat);me.frustumCulled=false;sc.add(me);const ac=r.autoClear,tm=r.toneMapping,cc=new T.Color(),ca=r.getClearAlpha();r.getClearColor(cc);r.toneMapping=T.NoToneMapping;r.autoClear=false;
  for(let m=0;m<2;m++){r.setRenderTarget(rt[m]);r.setClearColor(m?0x80c0a0:0x5a6640,0);r.clear();mat.uniforms.uM.value=m;
    for(let k=0;k<NT;k++){const H=hdr[K[k]],s=Math.max(H.r*2,H.h)*1.04;F.sz[k]=[s,H.h/2];me.geometry=F.geo[k][Q.level?0:1];cam.left=cam.bottom=-s/2;cam.right=cam.top=s/2;cam.updateProjectionMatrix();
      for(let e=0;e<EL.length;e++)for(let a=0;a<AZ;a++){const y=a*PI/2+.3,ce=Math.cos(EL[e]);cam.position.set(Math.sin(y)*ce*60,H.h/2+Math.sin(EL[e])*60,Math.cos(y)*ce*60);cam.lookAt(0,H.h/2,0);cam.updateMatrixWorld();mat.uniforms.uV.value.setFromMatrix4(cam.matrixWorldInverse);rt[m].viewport.set((e*AZ+a)*C,k*C,C,C);rt[m].scissor.set((e*AZ+a)*C,k*C,C,C);rt[m].scissorTest=true;r.setRenderTarget(rt[m]);r.render(sc,cam)}}}
  r.setRenderTarget(null);r.autoClear=ac;r.toneMapping=tm;r.setClearColor(cc,ca);F.imp=rt.map(t=>t.texture)}
function cardMat(){const m=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.8,metalness:0,envMapIntensity:.55});m.alphaToCoverage=true;
  m.onBeforeCompile=sh=>{fogPatch(sh);Object.assign(sh.uniforms,{uI0:{value:F.imp[0]},uI1:{value:F.imp[1]},uSz:{value:F.sz.map(a=>new T.Vector2(...a))}});let v=sh.vertexShader;
    v=v.replace('#include <common>',`#include <common>\nattribute vec4 iPos,iVar;varying vec2 vU,vS;varying vec3 vWP,vR,vP,vO;uniform vec2 uSz[${NT}];uniform vec3 uCam;`).replace('#include <beginnormal_vertex>',`int k=int(iVar.z+.5);vec2 sz=uSz[k]*iVar.w;vec3 c=iPos.xyz+vec3(0.,sz.y,0.);vec3 o=normalize(uCam-c);float el=asin(clamp(o.y,-1.,1.))+(iVar.x-.5)*.12;float e=el<.38?0.:el<1.0?1.:2.;vec3 hz=vec3(o.x,0.,o.z);float hl=length(hz);hz=hl>1e-3?hz/hl:vec3(0.,0.,1.);vec3 rt=vec3(hz.z,0.,-hz.x);vec3 u=cross(o,rt);float fl=iVar.y>.5?-1.:1.;
 vec3 transformed=c+(rt*position.x*fl+u*position.y)*sz.x;vec3 objectNormal=o;float az=floor(fract(iVar.x*7.31)*${AZ}.);vU=(vec2(e*${AZ}.+az,float(k))+clamp(uv,.004,.996))/vec2(${COL}.,${NT}.);vR=rt*fl;vP=u;vO=o;vS=iVar.xy;`).replace('#include <begin_vertex>','').replace('#include <project_vertex>','#include <project_vertex>\nvWP=transformed;');sh.vertexShader=v;
    let f=sh.fragmentShader;f=f.replace('#include <common>','#include <common>\nuniform sampler2D uI0,uI1;varying vec2 vU,vS;varying vec3 vR,vP,vO;const vec4 vCol=vec4(1.);');
    f=f.replace('#include <map_fragment>',`float lfK=1.;vec4 t=texture2D(uI0,vU);vec2 dx=dFdx(vU)*vec2(${COL}.,${NT}.)*256.,dy=dFdy(vU)*vec2(${COL}.,${NT}.)*256.;float l=.5*log2(max(dot(dx,dx),dot(dy,dy))+1e-6);t.a*=1.+max(0.,l)*.22;float a=(t.a-.42)/max(fwidth(t.a),.0001)+.5;if(a<.35)discard;diffuseColor.a=clamp(a,0.,1.);t.rgb=min(t.rgb/max(t.a/(1.+max(0.,l)*.22),.02),vec3(1.));diffuseColor.rgb=t.rgb*t.rgb*mix(vec3(.86,.92,.82),vec3(1.10,1.06,.92),vS.x);`);
    f=f.replace('#include <normal_fragment_maps>','{vec4 q4=texture2D(uI1,vU);vec3 q=q4.rgb/max(q4.a,.02)*2.-1.;normal=normalize((viewMatrix*vec4(normalize(vR*q.x+vP*q.y+vO*q.z+vec3(0.,.15,0.)),0.)).xyz);}').replace('#include <lights_fragment_end>',LIT+'\n#include <lights_fragment_end>');sh.fragmentShader=f};
  m.customProgramCacheKey=()=>'fcard';return m}
// ---------- placement and streaming
export class Flora{
  constructor(scene,land,r){this.land=land;bake(r);const mat=floraMat(),dmat=floraDepth(),A={mat,dmat,cast:true},B={mat};this.mat=mat;
    const near=[260,200,260,260,70,12,420,420,30,900,900,500,3200,5200,500,500,420,320,120,60],mid=[1500,1200,1300,1300,260,12,1800,1800,90,2600,2600,1200,2600,0,900,1400,1200,900,360,60];
    this.nr=K.map((k,i)=>new Inst(scene,F.geo[i][0],near[i],i<12||i===15?A:B));this.md=K.map((k,i)=>new Inst(scene,F.geo[i][1],mid[i]||1,i<9?A:B));
    const q=new T.PlaneGeometry(1,1);this.far=new Inst(scene,q,Q.level?52000:20000,{mat:cardMat(),recv:false});
    this.cells=new Map();this.fc=new Map();this.last=[1e9,0,0];this.pc=new Map();
    const a=new DataView(F.plants),n=a.byteLength/8;if(D.open)for(let i=0;i<D.np.length;i++){const x=D.W.x0+(i%D.npN+.5)*8192/D.npN;if((x<1160||x>2330)&&(x<-2320||x>-1290))continue;if(D.open(x,D.W.z0+((i/D.npN|0)+.5)*8192/D.npN))D.np[i]=2}
    for(let i=0;i<n;i++){const o=i*8,x=a.getInt16(o,true)/5,z=a.getInt16(o+2,true)/5;if(D.open?.(x,z))continue;this.key(x,z).push(x,null,z,a.getUint8(o+6)/255*2*PI,a.getUint8(o+4),a.getUint8(o+7)/255,a.getUint8(o+5)/127)}}
  key(x,z){const k=(Math.floor(x/64)+512)*4096+Math.floor(z/64)+512;let c=this.pc.get(k);if(!c)this.pc.set(k,c=[]);return c}
  // hedges, lotus ponds and gourds on thatched roofs, which depend on finished buildings
  dress(city){const R=rng(1801);for(const[x0,z0,x1,z1,h]of city.hedges){const l=Math.hypot(x1-x0,z1-z0),m=Math.max(1,Math.round(l));for(let i=0;i<m;i++){const t=(i+.5)/m,x=x0+(x1-x0)*t,z=z0+(z1-z0)*t;this.key(x,z).push(x,null,z,Math.atan2(-(z1-z0),x1-x0)+(R()>.5?PI:0),KI.hedge,R(),h||1.2)}}
    for(const o of city.objs)if(o.pd&&/부용지|애련지/.test(o.name||''))for(let i=0;i<13;i++){const lx=(R()-.5)*(o.pd[0]*2-4),lz=(R()-.5)*(o.pd[1]*2-4);if(o.name==='부용지'&&Math.hypot(lx,lz)<6.5)continue;const x=o.x+lx*o.c+lz*o.sn,z=o.z-lx*o.sn+lz*o.c;this.key(x,z).push(x,o.y+.07,z,R()*6.28,KI.lotus,R(),.8+R()*.5)}
D.houses.forEach((h,i)=>{const r=rng(i+77);if(r()>.16||h.nw||h[0]>5e4)return;const V=VINE[kindOf(h)];if(!V)return;const t=seat(h),[u,y,v,s]=V[r()*V.length|0],a=u*t.m;this.key(h[0]+a*t.c+v*t.s,h[1]-a*t.s+v*t.c).push(h[0]+a*t.c+v*t.s,t.y+y+.05,h[1]-a*t.s+v*t.c,h[2]+(s<0?PI:0),KI.gourd,r(),.85+r()*.3)})}
  cell(i,j){const k=i*8192+j;let c=this.cells.get(k);if(c)return c;const R=rng(i*7349+j*911+77),o=[],s=7.2,L_=this.land,pk=this.pc.get((i+512)*4096+j+512);if(pk)for(let q=0;q<pk.length;q+=7)if(this.gd?.garden(pk[q],pk[q+2])<2&&!L_.wet(pk[q],pk[q+2]))o.push(pk[q],pk[q+1]??L_.ground(pk[q],pk[q+2])-.03,pk[q+2],pk[q+3],pk[q+4],pk[q+5],pk[q+6]);
    for(let a=0;a<64/s-.5;a++)for(let b=0;b<64/s-.5;b++){const x=i*64+(a+R())*s,z=j*64+(b+R())*s,r=R(),t=R(),sc=R(),t2=R(),gd=this.gd?.garden(x,z)|0,f=gd?1:splat(D.forest,x,z),np=noPlant(x,z);if(gd>1||np===2||!gd&&splat(D.road,x,z)>.2||splat(D.chan,x,z)>.2||L_.wet(x,z))continue;const bu=gd?0:splat(D.built,x,z);let p=gd?.9:f>.25?f*.72:(bu<.1&&splat(D.field,x,z)<.3?.04:0);if(r>p||np){if(f>.2&&r<p+.3&&bu<.3)o.push(x,L_.ground(x,z)-.03,z,t*6.28,t2<.6?9:10,t,.7+sc*.7);continue}
      const ty=f>.25?(t<.36?0:t<.66?1:t<.86?3:t<.94?2:9):(t<.5?3:2);o.push(x,L_.ground(x,z)-.06,z,t2*6.28,ty,(t*17)%1,(ty===2?.5:.62)+sc*.5)}
    if(this.gd){for(let q=0;q<70;q++){const x=(i+R())*64,z=(j+R())*64,t=R(),v=R(),sc=R();if(this.gd.garden(x,z)!==1||noPlant(x,z)===2||splat(D.chan,x,z)>.2)continue;if(q<14)o.push(x,L_.ground(x,z)-.06,z,v*6.28,t<.5?0:t<.8?1:3,(t*17)%1,.5+sc*.6);else o.push(x,L_.ground(x,z)-.03,z,v*6.28,v<.55?9:10,t,.55+sc*.8)}const e=[];this.own(e,i*64,j*64,64);for(const a of e)o.push(...a)}
    if(this.cells.size>1200)this.cells.clear();this.cells.set(k,c=new Float32Array(o));return c}
  fcell(i,j){const k=i*8192+j;let c=this.fc.get(k);if(c)return c;const R=rng(i*131+j*7717+5),o=[],s=12.8;for(let a=0;a<20;a++)for(let b=0;b<20;b++){const x=i*256+(a+R())*s,z=j*256+(b+R())*s,r=R(),t=R(),h=R(),gd=this.gd?.garden(x,z)|0,f=gd?+(gd===1):splat(D.forest,x,z);if(f*.98>r&&(gd||splat(D.built,x,z)<.3)&&!this.land.wet(x,z))o.push(x,terrainH(x,z)-.6,z,t,t<.36?0:t<.68?1:t<.9?3:2,h,.95+R()*.55,(a+b)&1)}
    for(let a=0;a<4;a++)for(let b=0;b<4;b++){const pk=this.pc.get((i*4+a+512)*4096+j*4+b+512);if(pk)for(let q=0;q<pk.length;q+=7){const t=pk[q+4];if(t<9&&!(t>5&&t<8&&pk[q+5]>.7)&&!this.land.wet(pk[q],pk[q+2]))o.push(pk[q],terrainH(pk[q],pk[q+2])-.03,pk[q+2],pk[q+3],t,pk[q+5],pk[q+6],0)}}
    this.fc.set(k,c=new Float32Array(o));return c}
  // the rebuilt garden: denser old woodland around its courts and paths, and a few trees that belong to one spot
  addGarden(g,v){const L=(this.gl||[]).filter(o=>o!==g);if(v)L.push(g);if(!v&&!(this.gl||[]).includes(g))return;this.gl=L;this.gd=L.length?{garden:(x,z)=>{let m=0;for(const o of L)m=Math.max(m,o.garden(x,z));return m},trees:L.flatMap(o=>o.trees)}:null;this.cells.clear();this.fc.clear();this.last=[1e9,0,0]}
  own(o,x0,z0,s){for(const[x,y,z,t,sc,q]of this.gd?.trees||[])if(x>=x0&&x<x0+s&&z>=z0&&z<z0+s)o.push([x,y,z,q*6.28,t,q,sc])}
  // trunks: push a walker out, and tell whether a viewpoint is free of trees
  trunks(x,z,R,cb){for(let i=Math.floor((x-R)/64);i<=Math.floor((x+R)/64);i++)for(let j=Math.floor((z-R)/64);j<=Math.floor((z+R)/64);j++){const c=this.cell(i,j);for(let k=0;k<c.length;k+=7)if(c[k+4]<9&&Math.abs(c[k]-x)<R&&Math.abs(c[k+2]-z)<R)cb(c[k],c[k+2],TR[c[k+4]]*c[k+6],c[k+1])}}
  collide(p,r,feet){this.trunks(p.x,p.z,1.6,(x,z,t,y)=>{if(feet>y+3||feet<y-3)return;const dx=p.x-x,dz=p.z-z,d=Math.hypot(dx,dz),m=t+r;if(d<m){if(d<1e-4){p.x+=m;return}p.x=x+dx/d*m;p.z=z+dz/d*m}})}
  clear(x,z,R=2.6){let ok=true;this.trunks(x,z,R,(a,b,t)=>{if(Math.hypot(a-x,b-z)<R)ok=false});return ok}
  update(cam,force){const p=cam.position,l=this.last,f=cam.getWorldDirection(this.d||(this.d=new T.Vector3())),hi=clamp(p.y-terrainH(p.x,p.z),0,4000),mv=Math.hypot(p.x-l[0],p.z-l[1],p.y-(l[4]||0));if(!force&&mv<Math.max(3,hi*.08)&&f.x*l[2]+f.z*l[3]>.97)return;this.last=[p.x,p.z,f.x,f.z,p.y];
    const hf=Math.hypot(f.x,f.z)||1,fx=f.x/hf,fz=f.z/hf,q0=Q.r||1,R0=(Q.level?30:14)*q0,R1=(Q.level?105:48)*q0,G0=(Q.level?22:12)*q0,G1=(Q.level?85:40)*q0,R2=Q.level?400:220,R3=Q.level?3800:2000,cone=hf<.35||hi>250?-2:.30;
    const all=[...this.nr,...this.md,this.far],K_=U.uCut.value,cut=(x,z)=>K_.z>K_.x&&x>K_.x&&z>K_.y&&x<K_.z&&z<K_.w||!!this.mask?.(x,z);all.forEach(a=>a.begin());const vis=(cx,cz,r)=>{const dx=cx-p.x,dz=cz-p.z,d=Math.hypot(dx,dz);return d<r*1.8||(dx*fx+dz*fz)/d>cone-r/d};
    if(hi<R2){const n=Math.ceil(R2/64),ci=Math.floor(p.x/64),cj=Math.floor(p.z/64);for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const cx=(ci+i+.5)*64,cz=(cj+j+.5)*64,d=Math.hypot(cx-p.x,cz-p.z);if(d>R2+45||!vis(cx,cz,46))continue;const c=this.cell(ci+i,cj+j);
      for(let k=0;k<c.length;k+=7){const x=c[k],y=c[k+1],z=c[k+2],q=Math.hypot(x-p.x,z-p.z,y-p.y);if(q>R2)continue;const t=c[k+4],s=c[k+5],sc=c[k+6],m=.9+s*.2,sm=t>8;if((sm||z<30)&&cut(x,z)&&!(t<9&&this.gd?.trees.some(o=>o[0]-x<.1&&x-o[0]<.1&&o[2]-z<.1&&z-o[2]<.1)))continue;if(q<(sm?G0:R0)*m)this.nr[t].push(x,y,z,c[k+3],s,s,t,sc);else if(q<(sm?G1:R1)*m)this.md[t].push(x,y,z,c[k+3],s,s,t,sc);else if(t<NT&&(t<9||q<230))this.far.push(x,y,z,0,s,(s*31)%1,t,sc)}}}
    const n=Math.ceil(R3/256),ci=Math.floor(p.x/256),cj=Math.floor(p.z/256);for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const cx=(ci+i+.5)*256,cz=(cj+j+.5)*256,d=Math.hypot(cx-p.x,cz-p.z);if(d>R3||!vis(cx,cz,185))continue;const c=this.fcell(ci+i,cj+j);for(let k=0;k<c.length;k+=8){const q=Math.hypot(c[k]-p.x,c[k+2]-p.z,c[k+1]-p.y);if(q<R2&&hi<R2)continue;const fr=q>1700&&c[k+4]<4&&c[k+6]>.94;if(fr&&c[k+7])continue;this.far.push(c[k],c[k+1],c[k+2],0,c[k+5],(c[k+5]*31)%1,c[k+4],c[k+6]*(fr?1.35:1))}}
    if(hi<9){const R=Q.level?21:11,s=Q.level?.62:.8;for(let i=Math.floor((p.x-R)/s);i<(p.x+R)/s;i++)for(let j=Math.floor((p.z-R)/s);j<(p.z+R)/s;j++){const h=Math.abs(Math.sin(i*12.9898+j*78.233)*43758.5453)%1,h2=(h*97)%1,h3=(h*811)%1,x=(i+h)*s,z=(j+h2)*s,dx=x-p.x,dz=z-p.z,e=Math.hypot(dx,dz);if(e>R*(.75+h3*.25)||dx*fx+dz*fz<-2)continue;const np=noPlant(x,z);if(np===2||cut(x,z))continue;const ro=splat(D.road,x,z),bu=splat(D.built,x,z),ch=splat(D.chan,x,z);if(ro>.35||ch>.45)continue;
      const fo=splat(D.forest,x,z),wild=fo>.25||(bu<.05&&urb(x,z)<.035),tf=np!==1&&!wild&&D.turf?.(x,z),w=wild?.85:np===1?.26:tf?.5:.035;if(h2>w)continue;const tall=h3>(wild?.62:tf?.985:.85);this[e<11?'nr':'md'][tall||e>=11?12:13].push(x,this.land.ground(x,z)-.02,z,h*6.28,h3,0,0,(np===1?.62:tf?.34:.8)+h3*(tf?.3:.45))}}
    all.forEach(a=>a.end())}
}
