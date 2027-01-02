// Shared state, data loading, materials. Units are metres; x = east, y = up, z = south; origin = the Jongnu bell.
import * as T from 'three';
import {unlzma} from './lzma.js';
import {pic,LOCAL} from './edition.js';
import {fill} from './fields.js';
export const U={ // uniforms shared by every material
  uTime:{value:0},uSunDir:{value:new T.Vector3(.4,.7,.5).normalize()},uFogA:{value:new T.Color(.66,.74,.84)},uFogB:{value:new T.Color(1,.86,.66)},uFogD:{value:1/9000},
  uAlb:{value:null},uNrm:{value:null},uArt:{value:null},uGlow:{value:0},uH:{value:null},uHO:{value:null},uHB:{value:null},uNB:{value:null},uSB:{value:null},uBO:{value:null},uS1:{value:null},uS2:{value:null},uSO:{value:null},uCam:{value:new T.Vector3()},uCut:{value:new T.Vector4()}};
export const L={earth:0,grass:1,forest:2,rock:3,sand:4,field:5,tile:6,thatch:7,wood:8,plank:9,plaster:10,mud:11,granite:12,rubble:13,bigstone:14,oldstone:15,door:16,door2:17,doorP:18,dan:19,dan2:20,ondol:21,hanji:22,brick:23,redbrick:24,cloth:25,mat:26,smooth:27,bark:28,pine:29,leaf:30,paint:31,art:40,glow:41};
// metres covered by one repeat (0 = unit uv)
export const SC=[3,3,4,9,3,5,2.4,2,1.4,1.8,3,3,2.6,2.4,4,4,0,0,0,0,1.2,2,2,2.2,2,1,1,1,1.4,0,0,1.4];
export const isMobile=matchMedia('(pointer:coarse)').matches&&Math.min(innerWidth,innerHeight)<900;
export const Q={level:isMobile?0:1,fine:false}; // fine: full detail, only in the local version and only on a strong graphics card (main.js)
export const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,sst=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
export function rng(seed){let a=(seed*2654435761)>>>0||1;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const c1=new T.Color();const cc=new Map();
export function lin(hex){let v=cc.get(hex);if(!v){c1.set(hex);v=[c1.r,c1.g,c1.b];cc.set(hex,v)}return v}

// ---------- loading
export const D={};
async function img(url){const r=await fetch(pic(url));if(!r.ok)throw Error(url+' '+r.status);const b=await r.blob();return createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'})}
function pixels(bm){const c=new OffscreenCanvas(bm.width,bm.height),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(bm,0,0);return x.getImageData(0,0,bm.width,bm.height).data}
function heights(bm){const p=pixels(bm),n=bm.width*bm.height,o=new Float32Array(n);for(let i=0;i<n;i++)o[i]=(p[i*4]*256+p[i*4+1])*.04-20;return o}
function layers(bm,srgb){const S=bm.width>>3,c=new OffscreenCanvas(S,S),x=c.getContext('2d',{willReadFrequently:true}),o=new Uint8Array(S*S*4*32);
  for(let i=0;i<32;i++){x.drawImage(bm,(i%8)*S,(i>>3)*S,S,S,0,0,S,S);o.set(x.getImageData(0,0,S,S).data,i*S*S*4)}
  const t=new T.DataArrayTexture(o,S,S,32);t.format=T.RGBAFormat;t.type=T.UnsignedByteType;t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=8;t.needsUpdate=true;t.onUpdate=()=>{t.image.data=null;t.onUpdate=null};return t}
function tex(bm,srgb,mip=true,dig){const c=new OffscreenCanvas(bm.width,bm.height),x=c.getContext('2d');x.drawImage(bm,0,0);dig?.(x);const t=new T.Texture(c);t.flipY=false;t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.minFilter=mip?T.LinearMipmapLinearFilter:T.LinearFilter;t.generateMipmaps=mip;t.anisotropy=8;t.needsUpdate=true;return t}
function ftex(a,n,m=n){const t=new T.DataTexture(a,n,m,T.RedFormat,T.FloatType);t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true;return t}
export async function load(step,pre){
  const hi_=Q.level?'_1k':'';let n=0;const N=12,s=p=>p.then(v=>{step(++n/N);return v});
  const J=async n=>LOCAL?(await fetch(`data/${n}.json`)).json():JSON.parse(new TextDecoder().decode(await unpack(n))); // packed like the buildings in the lighter copy
  const [w,h,a,hi,oh,os,s1,s2,al,nr,ar,bk]=await Promise.all([s(J('world')),s(J('houses')),s(J('art')),s(img('data/height.png')),s(img('data/outer_h.png')),s(img('data/outer_s.png')),s(img('data/splat1.jpg')),s(img('data/splat2.jpg')),s(img(`tex/albedo${hi_}.jpg`)),s(img(`tex/normal${hi_}.jpg`)),s(img('tex/art.jpg')),s(img('data/bank.png'))]);
  Object.assign(D,{W:w,houses:h,art:a,H:heights(hi),O:heights(oh),B:fine(heights(bk))});fillBank();
  const p1=pixels(s1),n1=s1.width;D.sN=n1;D.forest=new Uint8Array(n1*n1);D.road=new Uint8Array(n1*n1);D.built=new Uint8Array(n1*n1);D.chan=new Uint8Array(n1*n1);D.field=new Uint8Array(n1*n1);const p2=pixels(s2);for(let i=0;i<n1*n1;i++){D.forest[i]=p1[i*4+2];D.road[i]=p1[i*4];D.built[i]=p1[i*4+1];D.field[i]=p2[i*4];D.chan[i]=p2[i*4+1]}
  pre?.();if(D.dig){const m=new OffscreenCanvas(n1/4,n1/4),x=m.getContext('2d',{willReadFrequently:true}),[a,b]=[-900,-1560].map((v,i)=>Math.floor((v-(i?w.z0:w.x0))/2));x.translate(-a,-b);D.dig(x);const q=x.getImageData(0,0,512,512).data;for(let j=0;j<512;j++)for(let i=0;i<512;i++)if(q[(j*512+i)*4+1])D.chan[(j+b)*n1+i+a]=Math.max(D.chan[(j+b)*n1+i+a],q[(j*512+i)*4+1]);
    for(const g of D.digs||[]){const A=Math.floor((g[0]-w.x0)/2),B=Math.floor((g[1]-w.z0)/2);x.setTransform(1,0,0,1,0,0);x.drawImage(s2,-A,-B);x.translate(-A,-B);D.dig(x);const p=x.getImageData(0,0,512,512).data;for(let j=0;j<512;j++)for(let i=0;i<512;i++)D.chan[(j+B)*n1+i+A]=p[(j*512+i)*4+1]}}U.uNI={value:normals(D.H,2048,4)};U.uNO={value:normals(D.O,1024,32)}
  U.uHB.value=ftex(columns(D.B),BN*BC,BN*16);U.uNB.value=bnorm(D.B);{const c=new OffscreenCanvas(BN*2*BC,BN*32),x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);BANK.forEach(([k,a,b],i)=>{const u=(i>>4)*BN*2,v=(i&15)*BN*2;x.save();x.beginPath();x.rect(u,v,BN*2,BN*2);x.clip();x.translate(u-a/2,v-b/2);x.scale(.5,.5);D.shore?.(x,k);x.restore()});const t=new T.Texture(c);t.flipY=false;t.minFilter=t.magFilter=T.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;U.uSB.value=t}U.uBO.value=BANK.map(b=>new T.Vector2(b[1],b[2]));
  U.uH.value=ftex(D.H,2048);U.uHO.value=ftex(D.O,1024);U.uS1.value=tex(s1,false,true,D.sweep);U.uS2.value=tex(s2,false,true,D.dig);U.uSO.value=tex(os,false);
  U.uAlb.value=layers(al,true);U.uNrm.value=layers(nr,false);U.uArt.value=tex(ar,true);
}
// squares of finer ground on the river bank (tools/geo3.py): name, north-west corner; 256 cells of 4 m, one under the other
export const BN=256,BANK=[['m',-4040,3010],['y',-3400,4060],['s',-4960,2230],['b',420,4980],['d',2561,2901],['q',4901,-3099],['n',-2760,5120],['o',-2760,6020],['t',-3660,5700],['g',4860,1330],['h',5840,1330],['i',5440,350],['j',4150,1900],['k',3440,2580],['u',6100,3400],['v',7300,2120],['A',-1847,3401],['B',-2439,4061],['C',-1479,4061],['D',1700,3880],['E',3440,3640],['F',2400,4980],['G',1640,2900],['H',-7900,1520],['I',-6920,1520],['J',-7900,2500],['K',-6920,2500],['L',-5940,1500],['M',6100,-4230],['N',-5420,2990],['O',-6440,3800],['P',-4440,20],['Q',5520,-2990],['R',6500,-2600],['T',7480,-2620],['U',5520,-2010],['V',4540,-2010]],MEAS=16,BC=Math.ceil(BANK.length/16); // the first 16 are measured (data/bank.png), further ones start from the ground that is there and are shaped by the plans; on the graphics card they stand in columns of 16
const columns=a=>{if(BC<2)return a;const o=new Float32Array(BN*BC*BN*16);for(let q=0;q<BANK.length;q++)for(let j=0;j<BN;j++)o.set(a.subarray((q*BN+j)*BN,(q*BN+j+1)*BN),((q&15)*BN+j)*BN*BC+(q>>4)*BN);return o};
export function fillBank(){for(let q=MEAS;q<BANK.length;q++){const[,X,Z]=BANK[q];for(let j=0;j<BN;j++)for(let i=0;i<BN;i++)D.B[(q*BN+j)*BN+i]=terrainH(X+i*4,Z+j*4,q)}}
function fine(a){const n=128,o=new Float32Array(BN*BN*BANK.length);for(let q=0;q<MEAS;q++)for(let j=0;j<BN;j++)for(let i=0;i<BN;i++){const u=Math.min(i/2,n-1.001),v=Math.min(j/2,n-1.001),x=u|0,y=v|0,f=u-x,g=v-y,k=(q*n+y)*n+x;o[(q*BN+j)*BN+i]=(a[k]*(1-f)+a[k+1]*f)*(1-g)+(a[k+n]*(1-f)+a[k+n+1]*f)*g}return o}
function bnorm(a){const o=new Uint8Array(BN*BC*BN*16*4);for(let q=0;q<BANK.length;q++)for(let j=0;j<BN;j++)for(let i=0;i<BN;i++){const h=(u,v)=>a[(q*BN+clamp(v,0,BN-1))*BN+clamp(u,0,BN-1)],x=(h(i+1,j)-h(i-1,j))/8,z=(h(i,j+1)-h(i,j-1))/8,l=1/Math.hypot(x,1,z),k=(((q&15)*BN+j)*BN*BC+(q>>4)*BN+i)*4;o[k]=(-x*l*.5+.5)*255;o[k+1]=(-z*l*.5+.5)*255;o[k+3]=255}const t=new T.DataTexture(o,BN*BC,BN*16,T.RGBAFormat);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t}
export function bankAt(x,z){for(let q=0;q<BANK.length;q++){const u=(x-BANK[q][1])/4,v=(z-BANK[q][2])/4,e=Math.min(u,v,BN-1-u,BN-1-v);if(e>1)return{q,u,v,t:clamp((e-1)/4,0,1)}}return null}
function normals(a,n,s){const o=new Uint8Array(n*n*4);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=j*n+i,x=(a[j*n+Math.min(n-1,i+1)]-a[j*n+Math.max(0,i-1)])/(2*s),z=(a[Math.min(n-1,j+1)*n+i]-a[Math.max(0,j-1)*n+i])/(2*s),l=1/Math.hypot(x,1,z);o[k*4]=(-x*l*.5+.5)*255;o[k*4+1]=(-z*l*.5+.5)*255;o[k*4+3]=255}
  const t=new T.DataTexture(o,n,n,T.RGBAFormat);t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t}
// level a rotated rectangle of ground (w x d) at height y, easing out over m metres
export function pad(x,z,w,d,r,y,m=10){const W=D.W,c=Math.cos(r),s=Math.sin(r),R=Math.hypot(w,d)/2+m;
  for(let q=0;q<BANK.length;q++){const[,X,Z]=BANK[q];if(x+R<X||z+R<Z||x-R>X+1020||z-R>Z+1020)continue;for(let j=Math.max(0,Math.floor((z-R-Z)/4));j<=Math.min(BN-1,Math.ceil((z+R-Z)/4));j++)for(let i=Math.max(0,Math.floor((x-R-X)/4));i<=Math.min(BN-1,Math.ceil((x+R-X)/4));i++){const dx=X+i*4-x,dz=Z+j*4-z,a=dx*c-dz*s,b=dx*s+dz*c,g=Math.hypot(Math.max(0,Math.abs(a)-w/2-2),Math.max(0,Math.abs(b)-d/2-2));if(g>=m)continue;const k=(q*BN+j)*BN+i;D.B[k]=lerp(typeof y==='function'?y(a,b):y,D.B[k],sst(0,m,g))}}
  const i0=Math.max(0,Math.floor((x-R-W.x0)/4)),i1=Math.min(2047,Math.ceil((x+R-W.x0)/4)),j0=Math.max(0,Math.floor((z-R-W.z0)/4)),j1=Math.min(2047,Math.ceil((z+R-W.z0)/4));for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const dx=W.x0+i*4-x,dz=W.z0+j*4-z,a=dx*c-dz*s,b=dx*s+dz*c,lx=Math.abs(a)-w/2-2,lz=Math.abs(b)-d/2-2,q=Math.hypot(Math.max(0,lx),Math.max(0,lz));if(q>=m)continue;const k=j*2048+i;D.H[k]=lerp(typeof y==='function'?y(a,b):y,D.H[k],sst(0,m,q))}
  const n=D.sN;for(let j=Math.floor((z-R-W.z0)/2);j<(z+R-W.z0)/2;j++)for(let i=Math.floor((x-R-W.x0)/2);i<(x+R-W.x0)/2;i++){const dx=W.x0+i*2-x,dz=W.z0+j*2-z;if(Math.abs(dx*c-dz*s)<w/2+1&&Math.abs(dx*s+dz*c)<d/2+1){const k=j*n+i;if(i>=0&&i<n&&k>=0&&k<n*n){D.forest[k]=0;D.built[k]=200}}}}
const bil=(a,n,u,v)=>{u=clamp(u,0,n-1.001);v=clamp(v,0,n-1.001);const i=u|0,j=v|0,f=u-i,g=v-j,k=j*n+i;return(a[k]*(1-f)+a[k+1]*f)*(1-g)+(a[k+n]*(1-f)+a[k+n+1]*f)*g};
const bankH=b=>{const u=Math.min(b.u,BN-1.001),v=Math.min(b.v,BN-1.001),i=u|0,j=v|0,f=u-i,g=v-j,k=(b.q*BN+j)*BN+i,a=D.B;return(a[k]*(1-f)+a[k+1]*f)*(1-g)+(a[k+BN]*(1-f)+a[k+BN+1]*f)*g};
export function terrainH(x,z,to=BANK.length){if(!D.B)return baseH(x,z);let h=null;for(let q=0;q<to;q++){const u=(x-BANK[q][1])/4,v=(z-BANK[q][2])/4,e=Math.min(u,v,BN-1-u,BN-1-v);if(e>1){const t=Math.min((e-1)/4,1),b=bankH({q,u,v});h=t>=1?b:lerp(h??baseH(x,z),b,t)}}return h??baseH(x,z)} // squares overlap by 40 m; each fades in over 16 m, so that one of two neighbours always counts fully. Same order as on the graphics card
function baseH(x,z){ // bilinear, matches the GPU mesh closely
  const W=D.W,u=(x-W.x0)/4,v=(z-W.z0)/4,e=clamp(Math.min(u,v,2047-u,2047-v)/45,0,1);
  const hi=e>0?bil(D.H,2048,u,v):0;if(e>=1)return hi;return lerp(bil(D.O,1024,(x-W.ox)/32,(z-W.oz)/32),hi,e)}
export function splat(arr,x,z){const W=D.W,i=((x-W.x0)/2)|0,j=((z-W.z0)/2)|0,n=D.sN;return i<0||j<0||i>=n||j>=n?0:arr[j*n+i]/255}

// ---------- shader patches
const FOG_P=`uniform vec3 uSunDir,uFogA,uFogB,uCam;uniform float uFogD,uGlow,uTime;varying vec3 vWP;
vec3 haze(vec3 c){if(!(c.r+c.g+c.b<4e4))c=vec3(.02);c=min(c,vec3(60.));vec3 d=vWP-uCam;float l=length(d);d/=max(l,1e-3);float h=clamp(exp(-max(0.,(vWP.y+uCam.y)*.5-40.)/420.),.12,1.);float f=1.-exp(-l*uFogD*h*1.0);float g=pow(max(dot(d,uSunDir),0.),6.);return mix(c,mix(uFogA,uFogB,g*.75),f);}`;
export function fogPatch(sh){Object.assign(sh.uniforms,{uSunDir:U.uSunDir,uFogA:U.uFogA,uFogB:U.uFogB,uFogD:U.uFogD,uCam:U.uCam,uTime:U.uTime,uGlow:U.uGlow});
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\n'+FOG_P).replace('#include <tonemapping_fragment>','gl_FragColor.rgb=haze(gl_FragColor.rgb);\n#include <tonemapping_fragment>')}
const INST_P=`attribute vec4 iPos;attribute vec4 iVar;varying vec3 vTint;`;
const TREE_WIND=`float wv=smoothstep(1.,7.,transformed.y)*.05;transformed.x+=sin(uTime*1.3+iPos.x*.3+transformed.y*.5)*wv;transformed.z+=cos(uTime*1.1+iPos.z*.3)*wv;`;
export const RIGGLSL={src:'',use:n=>`{vec3 H=rigHead();float hb=abs(aLimb-4.)<.5?1.:0.;rigIdle(transformed,${n},hb,H);if(iVar.z>.01)rigSkin(transformed,${n},vec4(aLimb,0.,0.,0.),vec4(1.,0.,0.,0.));transformed*=iVar.w;}`};
function vertPatch(sh,o){
  let v=sh.vertexShader;const uT=o.rig?'':'uniform float uTime;';if(o.rig)sh.uniforms.uAnim=U.uAnim;
  v=v.replace('#include <common>',`#include <common>\nattribute vec4 aCol;varying vec4 vCol;varying vec2 vU;varying vec3 vWP;varying vec3 vWN;${uT}`+(o.inst?INST_P:'')+(o.rig?RIGGLSL.src:''));
  v=v.replace('#include <beginnormal_vertex>',`vec3 objectNormal=vec3(normal);vec3 transformed=vec3(position);
  ${o.rig?RIGGLSL.use('objectNormal'):''}
  ${o.inst?`${o.tree?'transformed*=iVar.w;transformed.y*=.85+.3*iVar.y;'+TREE_WIND:''}
  float ic=cos(iPos.w),is=sin(iPos.w);mat2 im=mat2(ic,-is,is,ic);transformed.xz=im*transformed.xz;objectNormal.xz=im*objectNormal.xz;transformed+=iPos.xyz;`:''}`);
  if(!v.includes('vec3 transformed=vec3(position);'))throw Error('patch');
  v=v.replace('#include <begin_vertex>','');
  const post=`vCol=aCol;vU=uv;vWP=(modelMatrix*vec4(transformed,1.)).xyz;vWN=normalize(mat3(modelMatrix)*objectNormal);${o.inst?(o.rig?'vTint=vec3(iMis.y);':'vTint=vec3(iVar.x);'):''}`;
  v=v.replace('#include <project_vertex>','#include <project_vertex>\n'+post);
  sh.vertexShader=v;sh.uniforms.uTime=U.uTime}
export function worldMat(o={}){
  const m=new T.MeshStandardMaterial({side:T.DoubleSide,roughness:.9,metalness:0,envMapIntensity:.8});
  if(o.rig)m.alphaToCoverage=true;
  m.onBeforeCompile=sh=>{vertPatch(sh,o);fogPatch(sh);Object.assign(sh.uniforms,{uAlb:U.uAlb,uNrm:U.uNrm,uArt:U.uArt});
    let f=sh.fragmentShader;
    f=f.replace('#include <common>',`#include <common>\nprecision highp sampler2DArray;uniform sampler2DArray uAlb,uNrm;uniform sampler2D uArt;varying vec4 vCol;varying vec2 vU;varying vec3 vWN;${o.inst?'varying vec3 vTint;':''}`);
    f=f.replace('#include <map_fragment>',`float lay=floor(vCol.a*255.+.5);bool isArt=lay>39.;vec4 ta=texture(uAlb,vec3(vU,isArt?27.:lay));vec4 tn=texture(uNrm,vec3(vU,isArt?27.:lay));vec4 tr=texture2D(uArt,vU);
      if(lay>37.5&&lay<38.5){${o.rig?'diffuseColor.a=.74;':''}ta=vec4(1.);tn=vec4(.5,.5,1.,1.);}
      float aoT=1.;if(lay>28.5&&lay<30.5){if(tn.b<.42)discard;}else aoT=tn.b;
      if(lay==8.||lay==9.){float wl=dot(ta.rgb,vec3(.3,.6,.1));ta.rgb=mix(ta.rgb,vec3(wl)*vec3(1.12,1.,.84),.45)*1.9+.008;}
      if(lay==11.)ta.rgb=mix(ta.rgb,vec3(dot(ta.rgb,vec3(.4,.5,.1)))*vec3(1.1,1.,.86),.45);
      if(!isArt&&lay<28.5){vec2 wq=vWP.xz+vWP.y*vec2(.9,1.3);vec3 mc=texture(uAlb,vec3(wq/23.,29.)).rgb;float up=normalize(vWN).y;
        if(lay==0.){vec3 mA=texture(uAlb,vec3(vWP.xz/67.,29.)).rgb,mB=texture(uAlb,vec3(vWP.xz/239.+.3,29.)).rgb;ta.rgb=mix(ta.rgb,texture(uAlb,vec3(vU*.88,4.)).rgb*vec3(.80,.78,.76),smoothstep(.50,.66,mA.b*.6+mB.b*.4)*.85)*vec3(.86,.88,.92)*mix(.80,1.14,mA.b)*mix(.90,1.08,mB.g);}
        else if(lay==6.){ta.rgb*=mix(.74,1.24,mc.r);ta.rgb=mix(ta.rgb,vec3(.105,.115,.07),smoothstep(.62,.85,mc.b)*.45);}
        else if(lay==7.)ta.rgb*=mix(vec3(.74,.76,.80),vec3(1.16,1.14,1.08),mc.r);
        else if(lay==10.||lay==11.){ta.rgb*=mix(.84,1.08,mc.r);ta.rgb*=mix(vec3(1.),vec3(.80,.74,.64),smoothstep(.56,.9,mc.b)*.6);}
        else if(lay>11.5&&lay<15.5){ta.rgb*=mix(.76,1.16,mc.r);ta.rgb=mix(ta.rgb,ta.rgb*vec3(.62,.70,.48),smoothstep(.55,.85,mc.b)*.6);}
        else if(lay==8.||lay==9.||lay==31.)ta.rgb*=mix(.80,1.14,mc.b);}
      if(isArt)ta=lay>40.5?vec4(1.):tr;
      diffuseColor.rgb=ta.rgb*vCol.rgb${o.inst?'*(lay==7.||lay==11.||lay==29.||lay==30.?(.72+.5*vTint.x):(.88+.2*vTint.x))':''}*mix(1.,aoT,.75);`);
    f=f.replace('#include <roughnessmap_fragment>','float roughnessFactor=lay==6.?.80:(lay==27.||lay==21.)?.5:(lay==9.?.62:.93);');
    f=f.replace('#include <normal_fragment_maps>',`if(!isArt){vec3 dx=dFdx(vWP),dy=dFdy(vWP);vec2 ux=dFdx(vU),uy=dFdy(vU);float dt=ux.x*uy.y-ux.y*uy.x;
      if(abs(dt)>1e-12){vec3 Tg=normalize((dx*uy.y-dy*ux.y)/dt),Bg=normalize((-dx*uy.x+dy*ux.x)/dt);vec3 Nw=normalize(vWN)*(gl_FrontFacing?1.:-1.);vec2 q=(tn.rg*2.-1.);
      vec3 nw=normalize(Tg*q.x+Bg*q.y+Nw*sqrt(max(.05,1.-dot(q,q))));normal=normalize((viewMatrix*vec4(nw,0.)).xyz);}}
      ${o.tree?'if(lay>28.5&&lay<30.5)normal=normalize((viewMatrix*vec4(normalize(vWN+vec3(0.,.9,0.)),0.)).xyz);':''}`);
    f=f.replace('#include <emissivemap_fragment>','if(lay>40.5)totalEmissiveRadiance+=vCol.rgb*(.25+uGlow*3.2);if(lay==16.||lay==17.||lay==18.)totalEmissiveRadiance+=ta.rgb*vCol.rgb*vec3(1.,.62,.28)*uGlow*step(.55,ta.g)*.8'+(o.inst?'*step(.45,fract(vTint.x*37.))':'')+';');
    sh.fragmentShader=f};
  m.customProgramCacheKey=()=>'w'+JSON.stringify(o);return m}
export function depthMat(o){const m=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});
  m.onBeforeCompile=sh=>{let v=sh.vertexShader;sh.uniforms.uTime=U.uTime;sh.uniforms.uNrm=U.uNrm;if(o.rig)sh.uniforms.uAnim=U.uAnim;
    v=v.replace('#include <common>','#include <common>\nattribute vec4 aCol;varying vec4 vCol;varying vec2 vU;'+(o.rig?'':'uniform float uTime;')+(o.inst?INST_P:'')+(o.rig?RIGGLSL.src:''));
    v=v.replace('#include <begin_vertex>',`vec3 transformed=vec3(position);vec3 dn=vec3(0.,1.,0.);vCol=aCol;vU=uv;${o.rig?RIGGLSL.use('dn'):''}${o.tree?'transformed*=iVar.w;transformed.y*=.85+.3*iVar.y;'+TREE_WIND:''}${o.inst?'float ic=cos(iPos.w),is=sin(iPos.w);transformed.xz=mat2(ic,-is,is,ic)*transformed.xz;transformed+=iPos.xyz;':''}`);
    sh.vertexShader=v;sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nprecision highp sampler2DArray;uniform sampler2DArray uNrm;varying vec4 vCol;varying vec2 vU;').replace('#include <map_fragment>','float lay=floor(vCol.a*255.+.5);if(lay>28.5&&lay<30.5&&texture(uNrm,vec3(vU,lay)).b<.42)discard;')};
  m.customProgramCacheKey=()=>'d'+JSON.stringify(o);return m}

// ---------- instanced set with (x,y,z,yaw)+(var) attributes
export class Inst{
  constructor(scene,geo,cap,o={}){this.cap=cap=Q.fine?cap*2:cap;const g=new T.InstancedBufferGeometry();g.index=geo.index;for(const k in geo.attributes)g.setAttribute(k,geo.attributes[k]);
    this.a=new Float32Array(cap*4);this.b=new Float32Array(cap*4);this.A=new T.InstancedBufferAttribute(this.a,4).setUsage(T.DynamicDrawUsage);this.B=new T.InstancedBufferAttribute(this.b,4).setUsage(T.DynamicDrawUsage);g.setAttribute('iPos',this.A);g.setAttribute('iVar',this.B);g.instanceCount=0;
    this.g=g;this.mesh=new T.Mesh(g,o.mat);this.mesh.frustumCulled=false;this.mesh.castShadow=!!o.cast;this.mesh.receiveShadow=o.recv!==false;if(o.cast)this.mesh.customDepthMaterial=o.dmat;scene.add(this.mesh);this.n=0;this.max=Infinity}
  begin(){this.n=0}
  push(x,y,z,r,a,b,c,d){const n=this.n;if(n>=this.cap)return;const i=n*4;this.a[i]=x;this.a[i+1]=y;this.a[i+2]=z;this.a[i+3]=r;this.b[i]=a;this.b[i+1]=b;this.b[i+2]=c;this.b[i+3]=d;this.n++}
  end(){this.g.instanceCount=this.n;this.mesh.visible=this.n>0;if(this.n){for(const A of[this.A,this.B]){A.clearUpdateRanges();A.addUpdateRange(0,this.n*4);A.needsUpdate=true}}}
}
// binary data travels as the grey pixels of lossless PNG files (blend/pack.py); the number is how many files a set has
const PNG={};
const had=new Set(); // read again after unloading: the browser's own copy will do
const turn=()=>new Promise(r=>{const c=new MessageChannel();c.port1.onmessage=()=>{c.port1.close();r()};c.port2.postMessage(0)});
async function pngBytes(f){const res=await fetch('data/'+f+'.png',had.has(f)?{cache:'force-cache'}:{});if(!res.ok)throw Error(f+' data did not load');const b=await res.arrayBuffer(),d=new DataView(b),z=[];let n=0,w=0,big=0,own=0,len=0;
  for(let p=8;p<b.byteLength;){const l=d.getUint32(p),t=d.getUint32(p+4);if(t===0x49484452)w=d.getUint32(p+8);else if(t===0x6c654e67)n=d.getUint32(p+8);else if(t===0x6c7a4d61)big=d.getUint32(p+8);else if(t===0x66694c64){own=d.getUint32(p+8);len=d.getUint32(p+12)}else if(t===0x49444154)z.push(new Uint8Array(b,p+8,l));p+=l+12}
  const o=new Uint8Array(n),r=new Blob(z).stream().pipeThrough(new DecompressionStream('deflate')).getReader();let at=0,c=0,t0=performance.now(); // c = place in the row; every row starts with one filter byte
  for(;;){const{done,value:v}=await r.read();if(done)break;if(performance.now()-t0>6){await turn();t0=performance.now()} // the picture keeps moving while files are read
    for(let i=0;i<v.length;){if(!c){c=1;i++;continue}const k=Math.min(w+1-c,v.length-i),m=Math.min(k,n-at);if(m>0){o.set(v.subarray(i,i+m),at);at+=m}i+=k;c+=k;if(c>w)c=0}}
  if(at!==n)throw Error(f+' data is incomplete');had.add(f);if(!big)return o;if(!own)return unlzma(o,big,turn);return fill(await unlzma(o.subarray(0,own),big,turn),len,o.subarray(own),turn)}
export async function unpack(name){
  const q=await Promise.all(Array.from({length:PNG[name]||1},(_,i)=>pngBytes(name+(i?i+1:''))));if(q.length===1)return q[0].buffer;
  const o=new Uint8Array(q.reduce((s,a)=>s+a.length,0));let at=0;for(const a of q){await turn();o.set(a,at);at+=a.length}return o.buffer;
}
