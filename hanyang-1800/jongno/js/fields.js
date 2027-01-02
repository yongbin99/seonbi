// Fills in the numbers that belong to the points of a surface: stored light, movement of people. The other half is blend/fields.py, which also explains the method.
// raw: the unpacked file with room left for them, followed by what is needed to fill them in; n: length of the file itself; z: the packed values.
const QZ=new Uint8Array(25);[0,1,2,3,3,4,4,4,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,7].forEach((v,i)=>QZ[i]=v);
const Q3=QZ.map(v=>v/3|0),cap=v=>v>24?24:v,ZR=256,MG=ZR+96*192;
// the triangles of a surface, and for every point: two corners of the triangle that brings it in, and the far corner across their edge
function corners(d,o,m,nv){const t=new Int32Array(m),A=new Int32Array(nv*3).fill(-1),hd=new Int32Array(nv).fill(-1),nx=new Int32Array(m);let v=0,seen=0;
  for(let i=0;i<m;i++){const z=d[o+i]|d[o+m+i]<<8|d[o+2*m+i]<<16;v+=(z>>>1)^-(z&1);t[i]=v}
  for(let k=0;k<m;k+=3){for(let j=0;j<3;j++){const i=t[k+j];if(i!==seen)continue;let a=-1,b=-1;for(let q=0;q<3;q++){const w=t[k+q];if(q!==j&&w<seen){if(a<0)a=w;else if(w>a){b=a;a=w}else b=w}}
      A[i*3]=a;A[i*3+1]=b;if(b>=0)for(let e=hd[a];e>=0;e=nx[e]){const f=e-e%3,x=t[f],y=t[f+1],w=t[f+2];if(x===b||y===b||w===b){const c=x+y+w-a-b;if(c<i&&c!==a&&c!==b){A[i*3+2]=c;break}}}seen++}
    for(let j=0;j<3;j++){const w=t[k+j];nx[k+j]=hd[w];hd[w]=k+j}}
  return A}
// points i0 to i1 of one surface with K numbers each. S: range, code, place in z; F and G: a quick and a slow running count of zeros for every question
function run(S,z,F,G,A,out,st,K,nv,i0,i1,D0){let rg=S[0],cd=S[1],ip=S[2],p=0,x=0,k=0,v=0;
  const bit=k=>{let p=(F[k]+G[k])>>>5;if(p<8)p=8;else if(p>4088)p=4088;const x=(rg>>>12)*p;let v;if(cd<x){rg=x;F[k]+=(65535-F[k])>>4;G[k]+=(65535-G[k])>>7;v=0}else{rg-=x;cd-=x;F[k]-=F[k]>>4;G[k]-=G[k]>>7;v=1}while(rg<16777216){rg=rg*256;cd=(cd<<8|z[ip++])>>>0}return v},
    half=()=>{rg=rg>>>1;let v=0;if(cd>=rg){cd-=rg;v=1}while(rg<16777216){rg=rg*256;cd=(cd<<8|z[ip++])>>>0}return v};
  for(let i=i0;i<i1;i++){const a=A[i*3],b=A[i*3+1],c=A[i*3+2],h=i?i-1:nv,pc=st[h*2]*3,ps=st[h*2+1],ss=st[(a<0?nv:a)*2+1],o=i*K;let best=0;
    if(bit(pc))best=bit(pc+1)?1+bit(pc+2):3;
    const same=bit(16+best*9+Q3[cap(ps*4/K|0)]*3+Q3[cap(ss*4/K|0)]);let sm=0,last=0;
    if(best===3)for(let d=0;d<K;d++)out[o+d]=out[a*K+d]+out[b*K+d]-out[c*K+d];else if(best===2&&!i)out.fill(0,0,K);else out.copyWithin(o,(best===0?a:best===1?b:i-1)*K,(best===0?a:best===1?b:i-1)*K+K);
    if(!same){const k1=QZ[cap((ps+ss)*4/K|0)];
      for(let d=0;d<K;d++){const k2=QZ[cap(sm*4/(d>4?d:4)|0)];k=ZR+(d+D0)*192+(last===0?0:last<3?64:128)+k1*8+k2;
        // is it zero? written out, for this is asked most often
        p=(F[k]+G[k])>>>5;if(p<8)p=8;else if(p>4088)p=4088;x=(rg>>>12)*p;if(cd<x){rg=x;F[k]+=(65535-F[k])>>4;G[k]+=(65535-G[k])>>7;while(rg<16777216){rg=rg*256;cd=(cd<<8|z[ip++])>>>0}last=0;continue}
        rg-=x;cd-=x;F[k]-=F[k]>>4;G[k]-=G[k]>>7;while(rg<16777216){rg=rg*256;cd=(cd<<8|z[ip++])>>>0}
        const neg=bit(64+d+D0),w=MG+((d+D0)*8+(d?k2:k1))*20;let j=0;while(j<20&&bit(w+j))j++;let m=j+1;
        if(j===20){let n=0;while(half())n++;v=1;while(n--)v=v*2+half();m=20+v}
        out[o+d]+=neg?-m:m;sm+=m;last=m}}
    st[i*2]=best;st[i*2+1]=sm>65535?65535:sm}
  S[0]=rg;S[1]=cd;S[2]=ip}
export async function fill(raw,n,z,turn,slice=8){
  const hl=new Uint32Array(raw.buffer,raw.byteOffset,1)[0],at=4+hl,tl=new DataView(raw.buffer,raw.byteOffset+n).getUint32(0,true),T=JSON.parse(new TextDecoder().decode(raw.subarray(n+4,n+4+tl))),X=new Int16Array(raw.slice(n+4+tl).buffer);
  const F=new Uint16Array(34100).fill(32768),G=F.slice(),S=[4294967295,((z[0]<<24)|(z[1]<<16)|(z[2]<<8)|z[3])>>>0,4];let t=performance.now();const rest=async()=>{if(performance.now()-t>slice){await turn();t=performance.now()}};
  let A,of=-1;for(const j of T.j){const N=j.n,K=j.k;if(of!==j.i){A=corners(raw,at+j.i,j.m,N);of=j.i}const out=new Int32Array(N*K),st=new Uint16Array(N*2+2),step=Math.max(500,60000/K|0);await rest();
    for(let i=0;i<N;i+=step){run(S,z,F,G,A,out,st,K,N,i,Math.min(N,i+step),j.d||0);await rest()}
    if(j.c)for(let d=0;d<j.c.length;d++){const[c,O]=j.c[d],B=T.t[c],top=B.length-1,mean=X[j.u+d]/64,W=new Float64Array(K);for(let k=0;k<K;k++)W[k]=X[j.a+k*j.c.length+d]*j.f; // back to the old axes, then to the values
        const o=at+O[0];let was=0;for(let i=0,q=0;i<N;i++){let y=mean;for(let k=0;k<K;k++)y+=out[q++]*W[k];y=y<0?0:y>top?top:y;let e=y|0;if(e===top)e--;const v=Math.floor(B[e]+(B[e+1]-B[e])*(y-e)+.5);raw[o+i]=v-was;was=v}
        for(let k=1;k<O.length;k++)raw.copyWithin(at+O[k],o,o+N);await rest()}
    else if(j.e!==undefined){const R=new Uint16Array(raw.buffer,raw.byteOffset+at+j.e,N*K);for(let k=0;k<K;k++){const f=j.f[k];let was=0;for(let i=0,q=k;i<N;i++,q+=K){let v=Math.floor(out[q]*f+.5);v=v>65535?65535:v<0?0:v;R[k*N+i]=v-was;was=v}}await rest()} // the points themselves and their places on the cloth
    else for(let k=0;k<j.b.length;k++){const[o,w]=j.b[k],f=j.f[k],top=w?32767:127,R=w?new Int16Array(raw.buffer,raw.byteOffset+at+o,N*3):new Int8Array(raw.buffer,raw.byteOffset+at+o,N*3);
        for(let c=0;c<3;c++){let was=0;for(let i=0,q=3*k+c;i<N;i++,q+=K){let v=Math.floor(out[q]*f+.5);v=v>top?top:v<-top?-top:v;R[c*N+i]=v-was;was=v}}await rest()}}
  return new Uint8Array(raw.buffer.transfer?raw.buffer.transfer(n):raw.buffer)}
