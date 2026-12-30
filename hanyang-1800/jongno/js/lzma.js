// Written by blend/lzgen.py. Unpacks the raw stream of the LZMA method (lc 3, lp 0, pb 2), made after the public description of the format.
// inp: packed bytes without the header, n: size when unpacked. Hands the thread back every few milliseconds through turn().
const LIT=1848;
// places in P: 0 match[12*16], 192 rep[12], 204 rep0[12], 216 rep1[12], 228 rep2[12], 240 rep0long[12*16], 432 slot[4*64], 688 near distances, 804 align[16], 820 lengths, 1334 lengths of repeats, 1848 single bytes
function run(q,inp,out,P,end,n){
  let{ip,rg,cd,op,st,r0,r1,r2,r3}=q,i=0,p=0,x=0,m=0,l=0,k=0,b=0,a=0;
  while(op<end){const ps=op&3;l=0;
    i=(st<<4)+ps;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}
      b=LIT+768*(op?out[op-1]>>>5:0);m=1;
      if(st>=7){let c=out[op-r0-1];do{const h=c>>>7&1;c=c<<1&255;let v=0;i=b+((1+h)<<8)+m;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}v=1}m=m<<1^v;if(h!==v)break}while(m<256)}
      while(m<256){i=b+m;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m<<=1}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m=m<<1^1}}
      out[op++]=m;st=st<4?0:st<10?st-3:st-6;continue}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}
    let rep=0;
    i=192+st;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}rep=1}
    if(rep){let w=0;
      i=204+st;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}w=1}
      if(!w){let s=0;i=240+(st<<4)+ps;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}s=1}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}if(s){out[op]=out[op-r0-1];op++;st=st<7?9:11;continue}}
      else{let d=r1;i=216+st;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}w=2}if(w===2){i=228+st;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}d=r2}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}d=r3;r3=r2}r2=r1}r1=r0;r0=d}
      st=st<7?8:11;b=1334}
    else{r3=r2;r2=r1;r1=r0;st=st<7?7:10;b=820}
    let c=0;i=b;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}c=1}if(c){i=b+1;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}c=2}}
    if(c===0){a=0;k=8;b+=2+(ps<<3)}else if(c===1){a=8;k=8;b+=130+(ps<<3)}else{a=16;k=256;b+=258}
    m=1;while(m<k){i=b+m;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m<<=1}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m=m<<1^1}}l=m-k+a;
    if(!rep){b=432+((l<4?l:3)<<6);m=1;while(m<64){i=b+m;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m<<=1}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m=m<<1^1}}const s=m-64;
      if(s<4)r0=s;else{const e=(s>>1)-1;let d=(2|s&1)*2**e,v=0;
        if(s<14){b=688+d-s;k=e}else{for(let j=e-4;j>0;j--){rg>>>=1;if(cd>=rg){cd-=rg;v=v*2+1}else v*=2;if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}}d+=v*16;b=804;k=4}
        m=1;v=0;for(let j=0;j<k;j++){i=b+m;p=P[i];x=(rg>>>11)*p;if(cd<x){rg=x;P[i]=p+((2048-p)>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m<<=1}else{rg-=x;cd-=x;P[i]=p-(p>>5);if(rg<16777216){rg=rg*256;cd=(cd<<8|inp[ip++])>>>0}m=m<<1^1;v|=1<<j}}r0=d+v}}
    l+=2;let f=op-r0-1;if(f<0||!(ip<=inp.length+8))throw Error('packed data is damaged');const e=Math.min(op+l,n);
    if(l>24&&r0>=l){out.copyWithin(op,f,f+e-op);op=e}else if(l>24&&r0===0){out.fill(out[f],op,e);op=e}else while(op<e)out[op++]=out[f++]}
  q.ip=ip;q.rg=rg;q.cd=cd;q.op=op;q.st=st;q.r0=r0;q.r1=r1;q.r2=r2;q.r3=r3}
export async function unlzma(inp,n,turn=()=>Promise.resolve(),slice=8){
  const out=new Uint8Array(n),P=new Uint16Array(LIT+6144).fill(1024),q={ip:5,rg:4294967295,cd:((inp[1]<<24)|(inp[2]<<16)|(inp[3]<<8)|inp[4])>>>0,op:0,st:0,r0:0,r1:0,r2:0,r3:0};let t=performance.now();
  while(q.op<n){run(q,inp,out,P,Math.min(n,q.op+131072),n);if(performance.now()-t>slice){await turn();t=performance.now()}}
  return out}
