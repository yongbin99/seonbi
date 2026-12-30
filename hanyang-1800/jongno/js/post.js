// Picture pipeline: HDR scene -> contact shading (AO) from depth -> bloom -> eye adaptation -> film curve, grade, sharpen.
import * as T from 'three';
import {U,Q} from './core.js';
// One sun, two shadow maps: a sharp one around the visitor and a wide one for the district. The second light only carries its map.
T.ShaderChunk.shadowmap_pars_fragment+=`
#if NUM_DIR_LIGHTS>1 && defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS>1
#define TWO_SUNS
#define SHD(i) getShadow(directionalShadowMap[i],directionalLightShadows[i].shadowMapSize,directionalLightShadows[i].shadowIntensity,directionalLightShadows[i].shadowBias,directionalLightShadows[i].shadowRadius,vDirectionalShadowCoord[i])
float sunShadow(){vec2 a=abs(vDirectionalShadowCoord[0].xy/vDirectionalShadowCoord[0].w-.5)*2.;float e=smoothstep(.86,.97,max(a.x,a.y));float s=1.;if(e<1.)s=SHD(0);if(e>0.){vec2 b=abs(vDirectionalShadowCoord[1].xy/vDirectionalShadowCoord[1].w-.5)*2.;float f=SHD(1);f=mix(f,1.,smoothstep(.88,.99,max(b.x,b.y)));s=mix(s,f,e);}return s;}
#endif
`;
{const c=T.ShaderChunk.lights_fragment_begin,i=c.indexOf('#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )'),j=c.indexOf('#endif',c.indexOf('#pragma unroll_loop_end',i))+6;if(i<0||j<i)throw Error('light chunk');
 T.ShaderChunk.lights_fragment_begin=c.slice(0,i)+`#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
 {DirectionalLight directionalLight=directionalLights[0];getDirectionalLightInfo(directionalLight,directLight);
 #ifdef TWO_SUNS
 if(receiveShadow)directLight.color*=sunShadow();
 #elif defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
 if(receiveShadow){vec2 a=abs(vDirectionalShadowCoord[0].xy/vDirectionalShadowCoord[0].w-.5)*2.;directLight.color*=mix(getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,directionalLightShadows[0].shadowIntensity,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]),1.,smoothstep(.88,.99,max(a.x,a.y)));}
 #endif
 RE_Direct(directLight,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight);}
#endif`+c.slice(j)}
const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const pass=(fs,u,d={})=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:'varying vec2 v;\n'+fs,uniforms:u,defines:d,depthTest:false,depthWrite:false,toneMapped:false});
export class Post{
  constructor(r){this.r=r;this.sc=new T.Scene();this.oc=new T.OrthographicCamera(-1,1,1,-1,0,1);this.q=new T.Mesh(new T.PlaneGeometry(2,2));this.q.frustumCulled=false;this.sc.add(this.q);
    this.ao=Q.level>0;this.samples=Q.level?4:2;const tx=()=>({value:null});
    this.mAO=pass(`uniform sampler2D tD;uniform vec2 uP;uniform vec3 uK;uniform vec2 uNF;uniform float uF;
 float lz(vec2 q){float d=texture2D(tD,q).r;return uNF.x*uNF.y/(uNF.y-d*(uNF.y-uNF.x));}
 vec3 ps(vec2 q){q=(floor(q/uP+.01)+.5)*uP;float z=lz(q);return vec3((q*2.-1.)*uK.xy*z,-z);}
 void main(){vec3 p=ps(v);float z=-p.z;if(z>260.){gl_FragColor=vec4(1.,z,0.,1.);return;}
  vec3 r=ps(v+vec2(uP.x,0.))-p,l=p-ps(v-vec2(uP.x,0.)),t=ps(v+vec2(0.,uP.y))-p,b=p-ps(v-vec2(0.,uP.y));vec3 dx=abs(r.z)<abs(l.z)?r:l,dy=abs(t.z)<abs(b.z)?t:b;vec3 n=normalize(cross(dx,dy));
  float jt=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float R=mix(.55,2.4,smoothstep(4.,60.,z));vec2 rp=R/(uK.xy*z*2.);rp=min(rp,vec2(.11));float occ=0.;
  for(int i=0;i<ND;i++){float a=(float(i)+jt)*3.1415927/float(ND);vec2 d=vec2(cos(a),sin(a));for(int s=-1;s<=1;s+=2){float h=0.;for(int k=1;k<=NS;k++){float f=(float(k)-.5+fract(jt*7.+float(i)*.37)*.6)/float(NS);vec3 q=ps(v+d*rp*f*f*float(s))-p;float ql=length(q);float w=clamp(1.-ql*ql/(R*R),0.,1.);h=max(h,(dot(q,n)/max(ql,1e-4)-.09)*w);}occ+=h;}}
  gl_FragColor=vec4(clamp(1.-occ/float(ND*2)*1.55,0.,1.),z,0.,1.);}`,{tD:tx(),uP:{value:new T.Vector2()},uK:{value:new T.Vector3()},uNF:{value:new T.Vector2()},uF:{value:0}},{ND:Q.fine?6:4,NS:Q.fine?6:4});
    this.mBl=pass(`uniform sampler2D tA;uniform vec2 uP;void main(){vec2 c=texture2D(tA,v).rg;float s=c.r,w=1.;for(int i=-3;i<=3;i++){if(i==0)continue;vec2 q=texture2D(tA,v+uP*float(i)).rg;float k=exp(-float(i*i)*.16)*step(abs(q.g-c.g),.05*c.g+.06);s+=q.r*k;w+=k;}gl_FragColor=vec4(s/w,c.g,0.,1.);}`,{tA:tx(),uP:{value:new T.Vector2()}});
    this.mDn=pass(`uniform sampler2D tA;uniform vec2 uP;uniform float uF;vec3 g(vec2 o){vec3 c=min(texture2D(tA,v+o*uP).rgb,vec3(40.));return uF>.5?c/(1.+max(c.r,max(c.g,c.b))*.35):c;}
 void main(){vec3 c=g(vec2(0.))*.125+(g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.125+(g(vec2(-2.,0.))+g(vec2(2.,0.))+g(vec2(0.,-2.))+g(vec2(0.,2.)))*.0625+(g(vec2(-2.,-2.))+g(vec2(2.,-2.))+g(vec2(-2.,2.))+g(vec2(2.,2.)))*.03125;gl_FragColor=vec4(c,1.);}`,{tA:tx(),uP:{value:new T.Vector2()},uF:{value:0}});
    this.mUp=pass(`uniform sampler2D tA,tB;uniform vec2 uP;uniform float uW;void main(){vec3 s=texture2D(tB,v).rgb*4.;for(int i=0;i<4;i++){vec2 o=i==0?vec2(1.,0.):i==1?vec2(-1.,0.):i==2?vec2(0.,1.):vec2(0.,-1.);s+=texture2D(tB,v+o*uP).rgb*2.;}for(int i=0;i<4;i++){vec2 o=vec2(i<2?1.:-1.,(i==0||i==2)?1.:-1.);s+=texture2D(tB,v+o*uP).rgb;}gl_FragColor=vec4(mix(texture2D(tA,v).rgb,s/16.,uW),1.);}`,{tA:tx(),tB:tx(),uP:{value:new T.Vector2()},uW:{value:.6}});
    this.mLu=pass(`uniform sampler2D tA,tB;uniform float uK;void main(){float s=0.;for(int i=0;i<8;i++)for(int j=0;j<6;j++){vec2 q=(vec2(float(i),float(j))+.5)/vec2(8.,6.);float w=1.;s+=log(max(dot(texture2D(tA,q).rgb,vec3(.2126,.7152,.0722)),1e-4));}s=exp(s/48.);float p=texture2D(tB,vec2(.5)).r;gl_FragColor=vec4(p>0.?mix(p,s,uK):s,0.,0.,1.);}`,{tA:tx(),tB:tx(),uK:{value:1}});
    this.mOut=pass(`uniform sampler2D tC,tA,tB,tL;uniform vec2 uP;uniform float uAO,uBl,uExp,uNight,uIn,uT,uSh,uDk;uniform vec3 uSunS;uniform vec3 uGl;
 vec3 agx(vec3 c){c=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104)*c;c=clamp((log2(max(c,1e-10))+12.47393)/16.5,0.,1.);vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;
  float l=dot(c,vec3(.2126,.7152,.0722));c=pow(max(c,0.),vec3(1.42))*1.10;l=pow(l,1.42)*1.10;c=l+(c-l)*1.22;c=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116)*c;return clamp(c,0.,1.);}
 vec3 C(vec2 q){return texture2D(tC,q).rgb;}
 void main(){vec3 c=C(v);
  if(uSh>0.){vec3 a=C(v+vec2(uP.x,0.)),b=C(v-vec2(uP.x,0.)),d=C(v+vec2(0.,uP.y)),e=C(v-vec2(0.,uP.y));vec3 mn=min(c,min(min(a,b),min(d,e))),mx=max(c,max(max(a,b),max(d,e)));c=clamp(c+(c*4.-a-b-d-e)*uSh,mn*.9,mx*1.1);}
  #ifdef AO
  vec2 ao=texture2D(tA,v).rg;float f=mix(ao.r,1.,smoothstep(90.,240.,ao.g));float lum=dot(c,vec3(.3,.6,.1));c*=mix(vec3(1.),mix(vec3(f),vec3(1.),.18*(1.-f)*c/max(lum,1e-3)),uAO);
  #endif
  c=mix(c,texture2D(tB,v).rgb,uBl);
  float ex=uExp;float L=texture2D(tL,vec2(.5)).r;ex*=clamp(pow(.30/max(L,mix(.012,.002,uIn)),mix(.42,.74,uIn)),.80,mix(mix(2.3,1.25,uNight),mix(20.,8.,uNight),uIn)); // the eye opens further in a dark room
  vec2 q=v-.5;c*=1.-dot(q,q)*.42;c=agx(c*ex);
  float l=dot(c,vec3(.2126,.7152,.0722));c=mix(c,c*vec3(1.035,1.0,.955),smoothstep(.35,.9,l)*.8);c=mix(c,c*vec3(.98,1.,1.02),smoothstep(.35,.0,l)*.7);
  float g=fract(sin(dot(gl_FragCoord.xy+uT*60.,vec2(12.9898,78.233)))*43758.5453)-.5;c+=g*.016*(1.-l*.6);
  gl_FragColor=vec4(pow(c,vec3(2.2)),1.);
  gl_FragColor.rgb=mix(gl_FragColor.rgb*12.92,pow(max(gl_FragColor.rgb,vec3(1e-5)),vec3(.41666))*1.055-.055,step(.0031308,gl_FragColor.rgb));}`,{tC:tx(),tA:tx(),tB:tx(),tL:tx(),uP:{value:new T.Vector2()},uAO:{value:.92},uBl:{value:.055},uExp:{value:1.55},uNight:{value:0},uIn:{value:0},uT:{value:0},uSh:{value:Q.level?.14:0},uDk:{value:0},uSunS:{value:new T.Vector3()},uGl:{value:new T.Color()}},this.ao?{AO:1}:{});
    this.lu=[0,1].map(()=>new T.WebGLRenderTarget(1,1,{type:T.HalfFloatType,format:T.RGBAFormat,depthBuffer:false,minFilter:T.NearestFilter,magFilter:T.NearestFilter}))}
  size(w,h){w=Math.max(8,w|0);h=Math.max(8,h|0);if(this.w===w&&this.h===h&&this.sm===this.samples)return;this.w=w;this.h=h;this.sm=this.samples;this.free();const O={type:T.HalfFloatType,format:T.RGBAFormat,depthBuffer:false};
    this.C=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,format:T.RGBAFormat,samples:this.samples,depthBuffer:true});if(this.ao){this.C.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);const a=Q.fine?w:w>>1,b=Q.fine?h:h>>1;this.A=[0,1].map(()=>new T.WebGLRenderTarget(a,b,O))}
    this.B=[];this.V=[];let a=w,b=h;for(let i=0;i<(Q.level?6:4);i++){a=Math.max(2,a>>1);b=Math.max(2,b>>1);this.B.push(new T.WebGLRenderTarget(a,b,O));this.V.push(new T.WebGLRenderTarget(a,b,O))}this.fresh=1}
  free(){this.C?.depthTexture?.dispose();for(const t of[this.C,...(this.A||[]),...(this.B||[]),...(this.V||[])])t?.dispose()}
  run(m,t){this.q.material=m;this.r.setRenderTarget(t);this.r.render(this.sc,this.oc)}
  render(scene,cam,dt=.016){const r=this.r,s=r.shadowMap.needsUpdate;const v=r.getDrawingBufferSize(this.v||(this.v=new T.Vector2()));this.size(v.x,v.y);r.setRenderTarget(this.C);r.render(scene,cam);this.info=r.info.render.triangles;const u=(m,o)=>{for(const k in o){const q=m.uniforms[k];if(q.value&&q.value.isVector2)q.value.set(...o[k]);else q.value=o[k]}return m};
    const w=this.w,h=this.h;if(this.ao){const e=cam.projectionMatrix.elements;this.mAO.uniforms.uK.value.set(1/e[0],1/e[5],0);this.run(u(this.mAO,{tD:this.C.depthTexture,uP:[1/w,1/h],uNF:[cam.near,cam.far]}),this.A[0]);this.run(u(this.mBl,{tA:this.A[0].texture,uP:[(Q.fine?1.4:2)/w,0]}),this.A[1]);this.run(u(this.mBl,{tA:this.A[1].texture,uP:[0,(Q.fine?1.4:2)/h]}),this.A[0])}
    let p=this.C;this.B.forEach((b,i)=>{this.run(u(this.mDn,{tA:p.texture,uP:[1/p.width,1/p.height],uF:i?0:1}),b);p=b});const n=this.B.length;let up=this.B[n-1];for(let i=n-2;i>=0;i--){this.run(u(this.mUp,{tA:this.B[i].texture,tB:up.texture,uP:[1/up.width,1/up.height],uW:.62}),this.V[i]);up=this.V[i]}
    this.k=1-(this.k||0);const L=this.lu[this.k];this.run(u(this.mLu,{tA:this.B[Math.min(3,n-1)].texture,tB:this.lu[1-this.k].texture,uK:this.fresh?1:1-Math.exp(-dt*1.6)}),L);this.fresh=0;
    this.run(u(this.mOut,{tC:this.C.texture,tA:this.ao?this.A[0].texture:null,tB:up.texture,tL:L.texture,uP:[1/w,1/h],uT:U.uTime.value%10}),null)}
}
