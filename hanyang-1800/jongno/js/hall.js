// Whole buildings: hall() turns one record into walls, columns, brackets, roof and furnished rooms; house() composes household compounds.
import {L,D,lerp,rng,clamp} from './core.js';
import {G,ST,roof,thatch,panel,beamStrip,F,ROOM} from './kit.js';
const PI=Math.PI;
const edges=(n,w,k=1.18)=>{const s=[];let t=0;for(let i=0;i<n;i++){const c=n%2&&i===(n-1)/2&&n>2?k:1;s.push(c);t+=c}const o=[-w/2];for(const c of s)o.push(o[o.length-1]+c/t*w);return o};
const REPS={ // default room programme per layout: fn(nb) -> list of [room, bays]
  res:n=>n<4?[['kon',1],['maru',n-1]]:n<6?[['kon',1],['maru',n-3>1?2:1],['sarang',n-(n-3>1?3:2)]]:n<8?[['kon',1],['anbang',1],['maru',n-4],['sarang',2]]:[['kon',1],['anbang',2],['maru',n-6],['sarang',2],['haeng',1]],
  court:n=>n<6?[['lib',1],['office',n-2],['sarang',1]]:[['lib',1],['sarang',1],['office',n-4],['sarang',1],['kon',1]],
  school:n=>[['dorm',1],['maru',n-2],['dorm',1]],
  lib:n=>Array.from({length:Math.max(1,Math.round(n/2))},(_,i,a)=>['lib',i===a?1:Math.floor(n/Math.max(1,Math.round(n/2)))+(i===0?n%Math.max(1,Math.round(n/2)):0)]),
  corr:n=>Array.from({length:Math.ceil(n/2)},(_,i)=>[['haeng','store','haeng','haeng','store'][i%5],i===Math.ceil(n/2)-1&&n%2?1:2]),
  store:n=>Array.from({length:Math.ceil(n/2)},(_,i)=>['store',i===Math.ceil(n/2)-1&&n%2?1:2]),
  dorm:n=>Array.from({length:Math.floor(n/2)},()=>['dorm',2]),dining:n=>Array.from({length:Math.ceil(n/3)},(_,i)=>['dine',Math.min(3,n-i*3)]),
  lecture:n=>n<8?[['dorm',1],['maru',n-2],['dorm',1]]:[['lib',2],['maru',n-4],['dorm',2]],
  kingstudy:n=>n<5?[['kon',1],['king',n-1]]:[['lib',1],['maru',1],['king',2],['haeng',n-4]],
  shrine:n=>Array.from({length:n},()=>['shrine',1]),hall:n=>[['office',n]]};
export function hall(g,o,lod=0){
  const {w,d,nb,nd,h}=o,st=ST[o.st],pal=o.st==='pal',lay=o.l,b=o.b,R=rng((Math.abs(o.x*7+o.z*13)|0)+w*10|0||3);
  const X=edges(nb,w),Z=edges(nd,d,1.1),two=o.roof==='pal2'||o.roof==='hip2';
  const thr=lay==='throne'||two,ov=o.ov||(pal?(thr?2.3:o.w<5?1.0:1.75):o.st==='red'?1.45:o.st==='off'?1.25:o.st==='poor'?.62:1.05);
  const hb=o.hb??(pal?(thr?.85:.45):o.st==='red'?.35:.12),yT=b+h,bw=ov*.62;
  const poor=o.st==='poor';
  // ---- foundation
  const bl=poor?L.rubble:L.granite;
  g.box(-w/2-bw,-2.4,-d/2-bw,w+2*bw,b+2.4,d+2*bw,bl,'#fff','xXzZ');g.quad([-w/2-bw,b,d/2+bw],[w/2+bw,b,d/2+bw],[w/2+bw,b,-d/2-bw],[-w/2-bw,b,-d/2-bw],poor?L.mud:pal||o.st==='red'?L.brick:L.granite,poor?'#c9b190':'#fff');
  g.floor(-w/2-bw,-d/2-bw,w/2+bw,d/2+bw,b);
  const steps=(sg,cw)=>{const n=Math.ceil(b/.21),r=b/n;for(let i=0;i<n-1;i++){const y=b-(i+1)*r,z0=d/2+bw+i*.31,zz=sg>0?z0:-z0-.31;g.box(-cw/2,-.8,zz,cw,y+.8,.31,L.granite,'#f4efe6');g.floor(-cw/2,zz,cw/2,zz+.31,y)}
    if(b>1&&!lod)for(const q of[-1,1])g.box(q*(cw/2+.2)-.2,-.8,sg>0?d/2+bw:-d/2-bw-n*.31+.31,.4,b*.62+.8,(n-1)*.31,L.granite,'#fff')};
  const cb=X[Math.ceil(nb/2)]-X[Math.floor((nb-1)/2)];
  if(b>.3){steps(1,o.st==='poor'?2:Math.max(2.2,Math.min(cb*(nb>3?1.4:1),7)));if(lay==='gate'||lay==='open'||pal||lay==='shrine')steps(-1,Math.max(1.8,Math.min(cb,5)))}
  if(lay==='ruin'){for(const x of X)for(const z of Z){g.lathe(x,b,z,[[.38,0],[.33,.12],[.3,.13],[0,.13]],10,L.granite,'#8f8a80');if(R()>.72)g.cyl(x,b+.1,z,.2,.16,.4+R()*1.1,8,L.bark,'#2b2522')}return g}
  if(lod>1){const c=lay==='open'||lay==='gallery'?'#6b5a4a':st.col[0];const q=(a,c1,x,z)=>g.quad([a[0],b,a[1]],[c1[0],b,c1[1]],[c1[0],yT+hb,c1[1]],[a[0],yT+hb,a[1]],st.pl[1],pal||o.st==='red'?'#a8786a':poor?'#d8c4a4':'#cfc2ae');q([-w/2,d/2],[w/2,d/2]);q([w/2,-d/2],[-w/2,-d/2]);q([w/2,d/2],[w/2,-d/2]);q([-w/2,-d/2],[-w/2,d/2])}
  else{
    // ---- columns
    const cr=pal?(thr?.26:.19):o.st==='red'?.18:poor?.075:.11,[cc,cl]=st.col;
    const colm=(x,z,y0,y1,r=cr)=>{if(lod){g.box(x-r,y0,z-r,r*2,y1-y0,r*2,cl,cc,'xXzZ');return}g.lathe(x,b,z,[[r*1.75,0],[r*1.6,.1],[r*1.45,.14],[0,.14]],st.round?12:4,L.granite,'#e6e0d4');if(st.round)g.cyl(x,y0,z,r*1.03,r*.95,y1-y0,10,cl,cc,false);else g.box(x-r,y0,z-r,r*2,y1-y0,r*2,cl,cc,'xXzZ');g.solid(x-r,z-r,x+r,z+r,b-1,y1)};
    for(let i=0;i<=nb;i++)for(let j=0;j<=nd;j++){const e=i===0||i===nb||j===0||j===nd;if(!e){if(!(thr&&lay==='throne'&&lod===0&&nd>=3&&(i===1||i===nb-1||j===1)&&!(j===nd-1&&i>1&&i<nb-1)))if(!(lay==='shrine'&&j===nd-1)&&!(lay==='gate'&&j===1))continue}colm(X[i],Z[j],b+.05,yT,e?cr:cr*1.1)}
    // ---- beams
    const bh=pal?.42:poor?.14:.26;
    beamStrip(g,-w/2,w/2,yT-bh,bh,d/2+.11,st,lod);g.push(0,0,0,PI);beamStrip(g,-w/2,w/2,yT-bh,bh,d/2+.11,st,lod);g.pop();
    for(const q of[1,-1]){g.push(0,0,0,q*PI/2);beamStrip(g,-d/2,d/2,yT-bh,bh,w/2+.11,st,lod);g.pop()}
    // ---- bracket zone
    const brk=(y,W,DD,H)=>{const f=(L_,D_)=>{if(pal){g.quad([-L_/2,y,D_/2],[L_/2,y,D_/2],[L_/2,y+H,D_/2],[-L_/2,y+H,D_/2],L.dan2,'#e8ddd0',[0,1-Math.min(1,H/1.2),L_/1.2,1]);if(!lod){const step=thr?1.05:Math.max(1.5,L_/Math.max(1,Math.round(L_/2.6)));const n=Math.max(1,Math.round(L_/step));for(let i=0;i<=n;i++){const x=-L_/2+i*L_/n;const t=thr?3:1;for(let k=0;k<t;k++){const hh=H/t;g.box(x-.06,y+k*hh,D_/2,.12,hh*.62,.32+k*.26,L.paint,k%2?'#2f7a68':'#3b8a78','xXyYzZ');g.box(x-.24-k*.1,y+k*hh+hh*.55,D_/2+.12+k*.2,.48+k*.2,hh*.32,.13,L.paint,'#2c6f9a','xXyYzZ');g.quad([x-.06,y+k*hh,D_/2+.325+k*.26],[x+.06,y+k*hh,D_/2+.325+k*.26],[x+.06,y+k*hh+hh*.62,D_/2+.325+k*.26],[x-.06,y+k*hh+hh*.62,D_/2+.325+k*.26],L.smooth,'#d8573c')}}}}
        else{g.quad([-L_/2,y,D_/2],[L_/2,y,D_/2],[L_/2,y+H+.15,D_/2],[-L_/2,y+H+.15,D_/2],st.pl[1],st.pl[0]);if(!lod&&o.st!=='poor'){const n=nb;for(let i=0;i<=n;i++){const x=-L_/2+i*L_/n;g.box(x-.05,y-.12,D_/2,.1,H*.7+.12,.34,cl,st.beam==='grn'?'#3a7563':cc,'xXyYzZ')}}}};
      f(W,DD);g.push(0,0,0,PI);f(W,DD);g.pop();g.push(0,0,0,PI/2);f(DD,W);g.pop();g.push(0,0,0,-PI/2);f(DD,W);g.pop()};
    brk(yT,w,d,hb);
    // ---- walls and rooms
    const f=b+(poor?.32:.42),yP=yT-bh;
    const face=(side,i0,i1,k,y0,op)=>{ // panel on given side for bay range edge coords
      if(side==='F'){g.push(0,0,d/2);panel(g,i0,i1,y0,yP,k,st,lod,op);g.pop()}else if(side==='B'){g.push(0,0,-d/2,PI);panel(g,-i1,-i0,y0,yP,k,st,lod,op);g.pop()}
      else if(side==='R'){g.push(w/2,0,0,PI/2);panel(g,-i1,-i0,y0,yP,k,st,lod,op);g.pop()}else{g.push(-w/2,0,0,-PI/2);panel(g,i0,i1,y0,yP,k,st,lod,op);g.pop()}};
    if(lay==='gate'){const zm=nd===2?Z[1]:0,m0=nb>=5?1:0;g.push(0,0,zm);for(let i=0;i<nb;i++){const a=X[i]+cr,c=X[i+1]-cr;if(i<m0||i>=nb-m0){panel(g,a,c,b,yP,'wall',st,lod);continue}
          const t=yP-.35;g.box(a,t,-.08,c-a,.14,.16,cl,cc,'yYzZ');const side=i!==(nb-1)/2&&nb<=3&&o.st!=='pal';for(const q of[-1,1]){const dw=(c-a)/2-.02;g.push(q<0?a:c,0,0,(q<0?1:-1)*(side?.0:-1.72));const x0=q<0?0:-dw;g.box(x0,b+.08,-.04,dw,t-b-.1,.08,L.paint,o.st==='off'||o.st==='plain'?'#8a5a3c':'#8c3a2b','xXYzZ');
            if(!lod){const cx=x0+dw/2;if(o.st==='red'||(pal&&o.w<8))g.artp('tae3',cx,b+(t-b)*.55,.045,Math.min(dw*.7,.8),Math.min(dw*.7,.8));else if(o.st==='pal')g.artp('tae2',cx,b+(t-b)*.6,.045,Math.min(dw*.6,.9),Math.min(dw*.6,.9));else g.artp(q<0?'ip1':'ip2',cx,b+(t-b)*.6,.045,.3,1.15);g.quad([x0+dw,b+.08,-.05],[x0,b+.08,-.05],[x0,t,-.05],[x0+dw,t,-.05],L.plank,'#8c6a50')}g.pop();if(side)g.solid(a,-.1,c,.1,b,yP)}}
        g.pop();const pk=pal||o.st==='red'?'wall':'wall';if(nd===2||d>3){for(const s of['L','R'])face(s,-d/2+cr,d/2-cr,pk,b)}
        if(!lod){g.spot(X[nb>3?1:0]-.2,b,d/2+bw*.5,0,'guard');g.spot(X[nb-(nb>3?1:0)]+.2,b,d/2+bw*.5,0,'guard');if(w>9){g.quad([-w/2,yT-.02,-d/2],[w/2,yT-.02,-d/2],[w/2,yT-.02,d/2],[-w/2,yT-.02,d/2],L.dan2,'#b8b0a4',[0,0,w/2.4,d/2.4])}}}
    else if(lay==='open'){g.quad([-w/2,f,d/2],[w/2,f,d/2],[w/2,f,-d/2],[-w/2,f,-d/2],L.plank,'#c9a67c');g.floor(-w/2,-d/2,w/2,d/2,f);for(const q of[1,-1]){g.push(0,0,0,q>0?0:PI);g.box(-w/2,b,d/2-.06,w,f-b,.12,L.wood,'#8f6f52','Z');g.pop();g.push(0,0,0,q*PI/2);g.box(-d/2,b,w/2-.06,d,f-b,.12,L.wood,'#8f6f52','Z');g.pop()}
      if(!lod){const rail=(x0,x1,z)=>{g.box(x0,f+.38,z-.03,x1-x0,.06,.06,cl,cc,'xXyYzZ');g.box(x0,f+.05,z-.02,x1-x0,.05,.04,cl,cc,'xXyYzZ');const n=Math.max(2,Math.round((x1-x0)/.35));for(let i=0;i<=n;i++)g.box(lerp(x0,x1,i/n)-.018,f,z-.018,.036,.4,.036,cl,'#3b8570','xXzZ');g.solid(x0,z-.06,x1,z+.06,f-.5,f+.45)};
        rail(-w/2,w/2,-d/2);for(const q of[1,-1]){g.push(0,0,0,q*PI/2);rail(-d/2,d/2,w/2);g.pop()}for(let i=0;i<nb;i++)if(nb>1&&i!==(nb-1)/2&&!(nb%2===0&&i===nb/2))rail(X[i],X[i+1],d/2);
        F.soban(g,.5,-.2,true,f);g.spot(-.1,f,-.4,.3,'yangban');if(w>5){g.spot(1.1,f,-.4,-.8,'kisaeng');F.geomungo;g.push(1.1,f,.1);F.geomungo(g,0,.25,0);g.pop()}}}
    else if(lay==='gallery'){for(let i=0;i<nb;i++)face('B',X[i],X[i+1],'wall',b);for(const s of['L','R'])face(s,-d/2,d/2,'wall',b)}
    else if(lay==='bell'){for(const s of['F','B','L','R']){const E=s==='F'||s==='B'?X:Z;for(let i=0;i<E.length-1;i++){const a=E[i],c=E[i+1];const q=(z,rr)=>{g.push(0,0,0,rr);const n=Math.round((c-a)/.16);for(let k=0;k<n;k++)g.box(lerp(a,c,(k+.5)/n)-.03,b,z-.03,.06,yP-b,.06,cl,cc,'xXzZ');g.solid(a,z-.1,c,z+.1,b-1,yP);g.pop()};q((s==='F'||s==='B'?d:w)/2,{F:0,B:PI,L:-PI/2,R:PI/2}[s])}}
      g.lathe(0,b+.55,0,[[.92,0],[1.0,.05],[.98,.5],[.93,1.2],[.80,1.75],[.55,2.0],[.2,2.1],[.16,2.4],[0,2.5]],24,L.smooth,'#4d5a4a');for(const y of[.5,.62,1.55])g.lathe(0,b+.55+y,0,[[.99-.1*(y>1),0],[1.02-.12*(y>1),.03],[.98-.1*(y>1),.06]],24,L.smooth,'#5c6a56');g.log([1.3,b+1.4,0],[3.1,b+1.4,0],.16,8,L.bark,'#9a7a58');g.log([0,b+3.0,-d/2],[0,b+3.0,d/2],.18,8,L.paint,'#8c3a2b')}
    else if(lay==='throne'||lay==='guan'||lay==='buddha'||lay==='confucian'){
      const mid=(nb-1)/2,brick=o.st==='red';for(let i=0;i<nb;i++){face('F',X[i]+cr,X[i+1]-cr,Math.abs(i-mid)<=(nb>=5?1:0)?'open1':'door',b,{dh:Math.min(2.9,h*.68)});face('B',X[i]+cr,X[i+1]-cr,lay==='throne'&&pal?'door':'wall',b,{dh:2.6})}
      for(let j=0;j<nd;j++)for(const s of['L','R'])face(s,Z[j]+cr,Z[j+1]-cr,brick?'brick':lay==='throne'?'door':'wall',b,{dh:2.6});
      if(!lod){const cy=yT+(two?hb+h*.5:.25),ci=two?Math.max(1.5,d*.13)+.15:0,cw=w/2-ci,cd=d/2-ci;g.quad([-cw,cy,-cd],[cw,cy,-cd],[cw,cy,cd],[-cw,cy,cd],L.dan2,'#a8a096',[0,0,w/2.4,d/2.4]);g.push(0,b,0);
        if(lay==='throne'){g.push(0,0,-d/2+Math.min(3.2,d*.3));F.throne(g,Math.min(2.4,w*.17));g.pop();for(let i=0;i<4;i++)for(const q of[-1,1])g.spot(q*(1.7+(i>1?1.1:0)),0,-d*.06+(i%2)*1.5+.6,-q*PI/2,i>1?'official2':'official');g.spot(-w*.2,0,-d*.2,PI/3,'eunuch');g.spot(w*.2,0,-d*.2,-PI/3,'eunuch')}
        else if(lay==='buddha'){g.box(-w*.32,0,-d/2+.4,w*.64,1.05,1.3,L.paint,'#8c3527');g.box(-w*.32,.2,-d/2+1.7,w*.64,.7,.02,L.dan2,'#fff','Z');g.artp('buddha',0,2.6,-d/2+.2,2.6,2.4);for(const q of[-1,0,1]){const s=q?1:1.35;g.push(q*w*.2,1.05,-d/2+1.05,0,0,0,s);g.lathe(0,0,0,[[.45,0],[.5,.1],[.36,.18],[.42,.26],[.4,.3]],12,L.smooth,'#c98a3a');g.lathe(0,.28,.05,[[.42,0],[.36,.14],[.2,.24],[.22,.5],[.17,.66],[.07,.7],[.12,.78],[.13,.9],[.09,1.0],[.05,1.06],[0,1.08]],12,L.smooth,'#d8ab48');g.pop()}F.altar(g,0,-d/2+2.3,1.8,0,null);F.lamp(g,-.7,-d/2+2.3,.9);F.lamp(g,.7,-d/2+2.3,.9);g.spot(-.8,0,d*.12,PI,'monk');g.spot(.7,0,d*.2,PI,'cwoman')}
        else if(lay==='guan'){g.box(-1.6,0,-d/2+.8,3.2,.9,1.8,L.brick,'#fff');g.push(0,.9,-d/2+1.5,0,0,0,1.5);g.lathe(0,0,0,[[.45,0],[.4,.4],[.33,.75],[.36,1.0],[.2,1.12],[.08,1.15],[.13,1.24],[.14,1.38],[.1,1.48],[.16,1.52],[.1,1.66],[0,1.7]],12,L.smooth,'#c8a03e');g.quad([-.06,.86,.2],[.06,.86,.2],[.09,1.22,.17],[-.09,1.22,.17],L.smooth,'#1d1a18');g.pop();F.altar(g,0,-d/2+3.4,2,0,null);for(const q of[-1,1])g.spot(q*2.2,0,-d/2+2.6,-q*PI/2,'soldier')}
        else{for(let i=0;i<nb;i++)F.altar(g,(X[i]+X[i+1])/2,-d/2+1.4,1.5);for(const q of[-1,1])for(let j=1;j<nd;j++)F.altar(g,q*(w/2-1),(Z[j]+Z[j-1])/2,1.4,-q*PI/2);g.spot(0,0,0,PI,'scholar')}
        g.pop()}}
    else{ // ---- roomed buildings
      const rooms=(o.rooms||REPS[lay]?.(nb)||REPS.res(nb));let i=0;const porch=lay==='shrine'&&nd>=3?Z[nd]-Z[nd-1]:0;
      const low=t=>t==='bu'||t==='store'||t==='stable'||t==='shop'||t==='gate'||t==='shrine'||t==='void';let prev=null;
      rooms.forEach(([t,n],ri)=>{if(i>=nb)return;const i1=Math.min(nb,i+n),a=X[i],c=X[i1],y0=low(t)?b:f,zf=d/2-porch;const end1=i===0,end2=i1===nb;
        if(t==='void'){i=i1;prev=t;return}
        const fl={maru:[L.plank,'#c9a67c'],office:[L.plank,'#c9a67c'],lib:[L.plank,'#b8966e'],bu:[L.mud,'#8f7658'],store:[L.mud,'#a08868'],stable:[L.mud,'#8a7050'],shop:[L.mat,'#e0d0a8'],gate:[L.earth,'#fff'],shrine:[L.brick,'#fff'],dine:[L.mat,'#e8d8b0']}[t]||[poor?L.mat:L.ondol,poor?'#d8c090':'#fff'];
        g.quad([a,y0+.01,zf],[c,y0+.01,zf],[c,y0+.01,-d/2],[a,y0+.01,-d/2],...fl);if(y0>b){g.floor(a,-d/2,c,zf,y0);g.box(a,b,-d/2,c-a,y0-b,d-porch,t==='maru'?L.wood:poor?L.mud:L.plaster,t==='maru'?'#8f6f52':'#e8dcc6',(end1?'x':'')+(end2?'X':'')+'zZ')}
        // front/back
        const F1={maru:'none',office:'none',bu:'pdoor',store:'pdoor',stable:'none',shop:'none',gate:'gate',shrine:'pdoor'}[t]||'sopen';
        for(let k=i;k<i1;k++){const p=X[k]+cr*.6,q=X[k+1]-cr*.6,midk=k===Math.floor((i+i1-1)/2);let kf=F1==='none'?'none':F1==='sopen'?(midk?'sopen':'win'):midk?F1:t==='store'?'plank':'wall';if(t==='shrine')kf='pdoor';
          if(kf==='gate'){for(const e of[-1,1]){const z=e>0?d/2:-d/2;if(e<0){if(!lod)g.box(p,yP-.2,z-.08,q-p,.2,.16,cl,cc,'xXyYzZ');continue}const dw=(q-p)/2-.03;for(const s of[-1,1]){g.push(s<0?p:q,0,z-.1,(s<0?1:-1)*1.72);const x0=s<0?0:-dw;g.box(x0,b+.05,-.04,dw,yP-b-.25,.07,L.plank,'#96745a','xXYzZ');if(!lod)g.artp(s<0?'ip1':'ip2',x0+dw/2,b+1.35,.04,.26,1.0);g.pop()}}}
          else if(kf!=='none'){g.push(0,0,-porch);face('F',p,q,kf,y0,{base:poor||t==='shrine'?0:kf==='win'?L.rubble:0});g.pop()}
          else if(!lod&&(t==='maru'||t==='office')&&!poor){ // lift-up doors hooked under the eaves
            const m=Math.round((q-p)/.82),dw=(q-p)/m;for(let e=0;e<m;e++){const A=p+e*dw;g.quad([A,yP-.05,d/2+.1],[A+dw-.03,yP-.05,d/2+.1],[A+dw-.03,yP+.02,d/2-1.5],[A,yP+.02,d/2-1.5],st.door,'#e8dcc8',[0,0,1,1])}}
          face('B',p,q,t==='maru'||t==='office'?'door':t==='gate'?'none':t==='stable'||t==='store'?'plank':t==='shrine'||t==='shop'||t==='haeng'?'wall':'win',y0)}
        // ends + partition
        const sideK=o.st==='red'?'brick':t==='maru'?'win':'wall';if(end1&&t!=='gate')face('L',-d/2+cr*.6,zf-cr*.6,sideK,y0);if(end2&&t!=='gate')face('R',-zf+cr*.6,d/2-cr*.6,sideK,y0);
        if(end1&&t==='gate')face('L',-d/2,zf,'wall',y0);if(end2&&t==='gate')face('R',-zf,d/2,'wall',y0);
        if(prev&&prev!=='void'&&!(t==='shop'&&prev==='shop'&&0)){g.push(a,0,0,PI/2);const y_=Math.max(y0,low(prev)?b:f);const kk=(t==='maru'||prev==='maru'||t==='office'||prev==='office')&&!(low(t)||low(prev))?'sopen':'wall';if(!lod){if(t!=='shrine'||prev!=='shrine')panel(g,-zf,d/2,Math.min(y_,low(t)&&low(prev)?b:y_),yT+.1,kk,{...st,pl:poor?st.pl:[st.pl[0],L.hanji]},0,{in:1})}g.pop()}
        if(!lod){const ro=ROOM[t];if(ro){g.push(0,y0+.015,0);ro(g,a+.1,c-.1,-d/2+.12,zf-.12,R);g.pop()}
          if(!['maru','office','shrine','bu','gate','stable','store','shop'].includes(t)){const cy=yP+.05;g.quad([a,cy,-d/2],[c,cy,-d/2],[c,cy,zf],[a,cy,zf],L.hanji,'#efe6d2')}}
        i=i1;prev=t});
      if(!lod){ // open ceiling: plaster slopes with exposed rafters
        const gb=o.roof==='gab'||o.roof==='gablong',rz=yT+hb*.3,ry=rz+d*(poor?.2:.25),kx=gb?0:Math.min(w*.4,d*.5),xr=w/2-kx;for(const q of[1,-1]){const A=[-w/2,rz,q*d/2],B_=[w/2,rz,q*d/2],C_=[xr,ry,0],D_=[-xr,ry,0];q>0?g.quad(B_,A,D_,C_,L.plaster,'#dcd0b8'):g.quad(A,B_,C_,D_,L.plaster,'#dcd0b8');const n=Math.round(w/.42);for(let k=0;k<n;k++){const x=-w/2+(k+.5)*w/n,x1=clamp(x,-xr,xr);g.log([x,rz-.06,q*d/2],[x1,ry-.06,0],.055,4,L.wood,poor?'#c8aa84':'#e8c8a0')}}
        for(const q of[1,-1])g.quad([q*w/2,rz,q*d/2],[q*w/2,rz,-q*d/2],[q*xr,ry,0],[q*xr,ry,0],L.plaster,'#cfc2a8');g.log([-xr,ry-.1,0],[xr,ry-.1,0],.13,6,L.wood,'#d0ac84');for(const x of X)g.log([x,yT-.05,-d/2],[x,yT-.05,d/2],.12,6,L.wood,'#d0ac84')}
    }
    // ---- name board
    if(o.s&&!lod){const r=D.art['s:'+o.s];if(r){const hh=pal?(w>14?1.05:w>7?.7:.42):.62,ww=hh*r[2]/r[3];const y=two?yT+hb+h*.55+.5:yT-.05+hb*.4,zz=two?d/2-1.0:d/2+(pal?.75:.42);g.push(0,y,zz,0,.14);g.box(-ww/2-.04,-hh/2-.04,-.08,ww+.08,hh+.08,.07,L.paint,'#4a1f16','xXyYzZ');g.artp('s:'+o.s,0,0,.0,ww,hh);g.pop()}}
  }
  // ---- roofs
  const blue=o.roof==='palb'?'blue':pal;
  if(o.roof==='thatch'||o.roof==='thatchpyr'){thatch(g,{W:w+2*ov,D:d+2*ov,y:yT-.12,R:Math.min(1.9,d*.42+.35),lod,col:o.tc||'#fff'});return g}
  const place=(W,DD,wy,ov_,kind,l2)=>{const B=DD/2,wb=B-ov_,rise=B*(kind==='gab'?.60:.68);const kk=.345,sw=wb/B,R_=rise,pw=R_*((1-sw)-kk*sw*(1-sw));const hr=kind==='gab'?0:kind==='hip'?B:kind==='pyr'?B:Math.min(B*.55+.3,W*.22);
    roof(g,{W,D:DD,y:wy-pw+.34,R:R_,hr,lift:pal?.55:.32,out:pal?.32:.18,lod,st,pal:blue,wallB:wb,wallA:W/2-ov_,jap:pal&&(thr||w>14)?6:pal&&w>9?3:0,vo:kind==='gab'?(w>20?.7:.55):.3})};
  if(two){const ins=Math.max(1.5,d*.13),h2=h*.62,W1=w+2*ov,D1=d+2*ov,B=D1/2,hole=ov+ins,R1=B*.62,s0=1-hole/B,sw=(d/2)/B,kk=.345,pw=s=>R1*((1-s)-kk*s*(1-s));const y=yT+hb-pw(sw)+.34;
    roof(g,{W:W1,D:D1,y,R:R1,hr:hole,hole,lift:.55,out:.32,lod,st,pal,wallB:d/2,wallA:w/2,jap:5});
    const yb=y+pw(s0)-.1,w2=w-2*ins,d2=d-2*ins,y2=yb+h2*.75;const up=(L_,D_)=>{const n=Math.round(L_/1.0);if(lod>1)g.quad([-L_/2,yb,D_/2],[L_/2,yb,D_/2],[L_/2,y2,D_/2],[-L_/2,y2,D_/2],L.paint,'#8a5a4a');else for(let i=0;i<n;i++){const a=-L_/2+i*L_/n;g.quad([a,yb+.3,D_/2],[a+L_/n,yb+.3,D_/2],[a+L_/n,y2-.3,D_/2],[a,y2-.3,D_/2],pal?L.door2:L.door,pal?'#a8c8b8':'#fff',[0,0,1,.7])}
      if(lod<2){beamStrip(g,-L_/2,L_/2,y2-.32,.36,D_/2+.12,st,lod);g.box(-L_/2-.1,yb,D_/2-.1,L_+.2,.32,.2,L.paint,st.col[0],'YZxX')}};
    for(const[q,l,m]of[[0,w2,d2],[PI,w2,d2],[PI/2,d2,w2],[-PI/2,d2,w2]]){g.push(0,0,0,q);up(l,m);g.pop()}
    if(lod<2)for(const a of[1,-1])for(const c of[1,-1])g.cyl(a*w2/2,yb,c*d2/2,.2,.2,y2-yb,8,...[st.col[1],st.col[0]],false);
    const ov2=ov*.95,hb2=lod>1?.4:.6;if(lod<2){const q=(L_,D_)=>{g.quad([-L_/2,y2,D_/2],[L_/2,y2,D_/2],[L_/2,y2+hb2,D_/2],[-L_/2,y2+hb2,D_/2],pal?L.dan2:L.plaster,pal?'#e8ddd0':'#fff',[0,.5,L_/1.2,1]);if(!lod&&pal){const n=Math.round(L_/1.1);for(let i=0;i<=n;i++){const x=-L_/2+i*L_/n;for(let k=0;k<2;k++)g.box(x-.06,y2+k*.3,D_/2,.12,.2,.34+k*.3,L.paint,k?'#2f7a68':'#3b8a78','xXyYzZ')}}};for(const[r,l,m]of[[0,w2,d2],[PI,w2,d2],[PI/2,d2,w2],[-PI/2,d2,w2]]){g.push(0,0,0,r);q(l,m);g.pop()}}
    place(w2+2*ov2,d2+2*ov2,y2+hb2,ov2,o.roof==='hip2'?'hip':'pal')}
  else place(w+2*ov,d+2*ov,yT+hb,ov,o.roof==='gab'||o.roof==='gablong'?'gab':o.roof==='hip'?'hip':o.roof==='pyr'||o.roof==='hex'?'pyr':'pal');
  if(!lod&&(o.roof==='gab'||o.roof==='gablong')&&d>3.5&&!poor)for(const q of[1,-1]){} 
  return g}

// ================= enclosure wall segment
export function dam(g,x0,z0,x1,z1,h,kind,lod,y0=0,y1=0,cap='tile',bot=1.5){const l=Math.hypot(x1-x0,z1-z0),a=Math.atan2(-(z1-z0),x1-x0),t=kind==='brush'?.12:.24;g.push(x0,0,z0,a);const q=(xa,xb,ya,yb,z,f,lay,c)=>f>0?g.quad([xa,ya,z],[xb,ya+(y1-y0),z],[xb,yb+(y1-y0),z],[xa,yb,z],lay,c):g.quad([xb,ya+(y1-y0),-z],[xa,ya,-z],[xa,yb,-z],[xb,yb+(y1-y0),-z],lay,c);
  const L1=kind==='mud'?[L.mud,'#fff']:kind==='brush'?[L.thatch,'#a08c64']:kind==='pal'?[L.granite,'#fff']:[L.rubble,'#fff'];
  if(kind==='pal'){for(const f of[1,-1]){q(0,l,y0-bot,y0+h*.45,t+.03,f,L.granite,'#fff');q(0,l,y0+h*.45,y0+h,t,f,L.plaster,'#e8dcc8')}}else if(kind==='stone')for(const f of[1,-1]){q(0,l,y0-bot,y0+.55,t+.05,f,L.bigstone,'#fff');q(0,l,y0+.55,y0+h,t,f,L.granite,'#fff')}else for(const f of[1,-1])q(0,l,y0-bot,y0+h,t,f,...L1);
  if(kind!=='brush'){const c=cap==='tile'?[L.tile,'#fff']:[L.thatch,'#d8c8a4'],o=.24,r=.26;for(const f of[1,-1]){const A=f>0?[[0,y0+h-.03,t+o],[l,y1+h-.03,t+o],[l,y1+h+r,0],[0,y0+h+r,0]]:[[l,y1+h-.03,-t-o],[0,y0+h-.03,-t-o],[0,y0+h+r,0],[l,y1+h+r,0]];g.quad(...A,...c);if(!lod){g.quad(...(f>0?[[l,y1+h-.03,t+o],[0,y0+h-.03,t+o],[0,y0+h-.02,t-.02],[l,y1+h-.02,t-.02]]:[[0,y0+h-.03,-t-o],[l,y1+h-.03,-t-o],[l,y1+h-.02,-t+.02],[0,y0+h-.02,-t+.02]]),L.smooth,'#5a5448')}}if(cap==='tile'&&!lod){g.log([0,y0+h+r+.02,0],[l,y1+h+r+.02,0],.07,5,L.smooth,'#5a5c5b')}
    if(!lod)for(const[x,y,s]of[[0,y0,-1],[l,y1,1]]){g.quad([x,y-bot,s>0?t:-t],[x,y-bot,s>0?-t:t],[x,y+h,s>0?-t:t],[x,y+h,s>0?t:-t],...L1);g.quad([x,y+h-.03,s>0?t+o:-t-o],[x,y+h-.03,s>0?-t-o:t+o],[x,y+h+r,0],[x,y+h+r,0],L.smooth,'#5a5448')}}
  g.solid(0,-t-.02,l,t+.02,Math.min(y0,y1)-1,Math.max(y0,y1)+h);g.pop()}
// ================= household compounds (front gate toward +z)
const W=(g,x,z,r,o,lod)=>{g.push(x,0,z,r);hall(g,{x:x*3+7,z:z*5+3,b:.3,s:'',...o},lod);g.pop()};
const smallGate=(g,x,z,r,lod,th)=>{g.push(x,0,z,r);if(lod>1){g.pop();return}for(const q of[-1,1])g.box(q*.75-.08,0,-.1,.16,2.15,.2,L.wood,'#b89a78','xXzZ');g.box(-1,2.05,-.12,2,.14,.24,L.wood,'#a98660','xXyYzZ');if(!lod)for(const q of[-1,1]){g.push(q*.68,0,0,q*1.65);g.box(q>0?-.66:0,.08,-.03,.66,1.9,.06,L.plank,'#96745a','xXYzZ');g.artp(q<0?'ip1':'ip2',q>0?-.33:.33,1.25,.035,.24,.95);g.pop()}
  g.push(0,0,0);if(th)thatch(g,{W:2.6,D:1.5,y:2.25,R:.5,lod:Math.max(1,lod)});else roof(g,{W:2.7,D:1.7,y:2.2,R:.55,hr:0,lift:.08,out:.03,lod:Math.max(1,lod),st:ST.plain,wallB:.3,wallA:1.1,vo:.1});g.pop();g.pop()};
const yard=(g,w,d,kind,cap,lod,gx=0,gw=.85)=>{if(lod>1){const m=kind==='mud'?[L.mud,'#fff']:[L.rubble,'#fff'],h=1.75;for(const[a,b,c,e]of[[-w/2,-d/2,w/2,-d/2],[w/2,-d/2,w/2,d/2],[-w/2,d/2,-w/2,-d/2],[w/2,d/2,-w/2,d/2]]){g.quad([a,-1.5,b],[c,-1.5,e],[c,h,e],[a,h,b],...m)}return}
  const h=1.7;dam(g,-w/2,d/2,gx-gw,d/2,h,kind,lod,0,0,cap);dam(g,gx+gw,d/2,w/2,d/2,h,kind,lod,0,0,cap);dam(g,-w/2,-d/2,-w/2,d/2,h,kind,lod,0,0,cap);dam(g,w/2,d/2,w/2,-d/2,h,kind,lod,0,0,cap);dam(g,w/2,-d/2,-w/2,-d/2,h,kind,lod,0,0,cap)};
const poor=(w,d,rooms,x)=>({w,d,nb:rooms.reduce((a,r)=>a+r[1],0),nd:1,h:2.15,b:.28,roof:'thatch',st:'poor',l:'r',rooms,...x}),tile=(w,d,rooms,x)=>({w,d,nb:rooms.reduce((a,r)=>a+r[1],0),nd:1,h:2.45,b:.42,roof:'pal',st:'plain',l:'r',rooms,ov:.95,...x});
export const HT=[
 (g,l)=>{W(g,0,-1.0,0,poor(6.6,3.1,[['bu',1],['anbangp',1],['haeng',1]]),l);if(!l){F.jar(g,-3.2,1.9,.8);F.jar(g,-2.5,2.1,.6);F.wood(g,2.9,1.5,PI/2,1.2,.7);g.spot(.6,0,2.4,.5,'slave')}},
 (g,l)=>{W(g,0,-2.6,0,poor(8.6,3.3,[['bu',1],['anbangp',1],['maru',1],['kon',1]]),l);W(g,-3.9,2.6,PI/2,poor(3.6,2.4,[['store',1],['stable',1]],{b:.12,h:2.0}),l);yard(g,11.6,10.6,'mud','thatch',l,1.2);smallGate(g,1.2,5.2,0,l,1);if(!l){F.jangdok(g,4.2,2.4,4);F.line(g,1,.8,3.6,.4);g.spot(1.4,0,1.6,2,'maid');g.spot(2.6,0,3.4,-1,'child')}},
 (g,l)=>{W(g,.6,-3.7,0,poor(9.8,3.5,[['bu',1],['anbangp',1],['maru',1],['kon',1]]),l);W(g,-4.6,1.2,PI/2,poor(6.4,2.9,[['haeng',1],['store',1],['stable',1]],{b:.15,h:2.05}),l);yard(g,13.6,12.6,'mud','thatch',l,2.2);smallGate(g,2.2,6.2,0,l,1);if(!l){F.jangdok(g,5.1,.6,6);F.well(g,1.9,1.2);F.wood(g,5.2,4.4,PI/2,1.8,1.0);g.spot(3.4,0,2.8,2.6,'slave');g.spot(.6,0,1.9,1.2,'maid')}},
 (g,l)=>{W(g,.8,-3.9,0,tile(10,3.9,[['bu',1],['anbang',1],['maru',1],['kon',1]]),l);W(g,-4.6,1.6,PI/2,tile(6.6,3.2,[['sarang',2],['store',1]]),l);yard(g,13.6,13.6,'rubble','tile',l,2.0);smallGate(g,2,6.7,0,l,0);if(!l){F.jangdok(g,5.0,1.2,6);F.well(g,2.0,.6);F.line(g,1.8,3.6,4.6,3.4);g.spot(1,0,2,1.2,'maid');g.spot(3.2,0,2.2,-2,'child')}},
 (g,l)=>{W(g,0,-5.2,0,tile(14,4.2,[['kon',1],['maru',2],['anbang',2],['bu',1]]),l);W(g,-6.2,1.0,PI/2,tile(6.6,3.3,[['kon',1],['haeng',1],['store',1]],{h:2.3}),l);W(g,.8,6.0,0,tile(14.6,3.2,[['store',1],['haeng',1],['gate',1],['sarang',2]],{b:.2,h:2.35}),l);for(const q of[1])if(l<2){dam(g,8.0,-7.6,-8.2,-7.6,1.8,'rubble',l);dam(g,8.0,4.6,8.0,-7.6,1.8,'rubble',l);dam(g,-8.2,-7.6,-8.2,-2.6,1.8,'rubble',l)}if(!l){F.jangdok(g,6.2,-.6,8);F.well(g,2.6,.9);F.line(g,-2.6,2.6,1,2.6);g.spot(0,0,.8,.5,'maid');g.spot(3.5,0,2.6,-2.4,'lady');g.spot(-1.8,0,-1.2,2,'girl')}},
 (g,l)=>{W(g,0,-7,0,tile(17,4.5,[['kon',1],['maru',2],['anbang',2],['bu',1]],{h:2.6,b:.55}),l);W(g,-7.6,.6,PI/2,tile(9,3.6,[['kon',1],['maru',1],['haeng',1],['store',1]]),l);W(g,7.6,.6,-PI/2,tile(9,3.6,[['store',1],['haeng',1],['sarang',2]]),l);W(g,0,7.6,0,tile(18.6,3.4,[['stable',1],['haeng',1],['gate',1],['store',1],['sarang',2]],{b:.2,h:2.4}),l);if(l<2){dam(g,9.7,-9.6,-9.7,-9.6,1.9,'rubble',l);dam(g,-9.7,-9.6,-9.7,-4,1.9,'rubble',l);dam(g,9.7,-4,9.7,-9.6,1.9,'rubble',l)}if(!l){F.jangdok(g,3.9,-1.6,8);F.well(g,-2.4,2);g.spot(0,0,1,.4,'maid');g.spot(1.4,0,3.2,2.6,'slave');g.spot(-3.6,0,-2.4,1,'lady')}},
 (g,l)=>{ // yangban mansion: servants' range + tall gate, men's quarters, women's quarters, family shrine
   W(g,0,14,0,tile(33,3.6,[['stable',1],['haeng',2],['store',1],['gate',1],['haeng',2],['store',1],['haeng',1]],{b:.2,h:2.5}),l);g.push(0,0,14);if(l<2)roof(g,{W:5.2,D:5.4,y:4.35,R:1.5,hr:0,lift:.2,out:.1,lod:l,st:ST.plain,wallB:1.7,wallA:2});g.pop();
   W(g,-7.8,4.2,0,tile(13.5,5.6,[['lib',1],['sarang',2],['maru',2]],{nd:2,h:2.8,b:.8,ov:1.15}),l);
   W(g,3.6,-9.4,0,tile(17,5.0,[['kon',1],['maru',2],['anbang',2],['bu',1]],{h:2.7,b:.7,ov:1.1}),l);W(g,11.2,-1.8,-PI/2,tile(9.6,3.7,[['bu',1],['kon',1],['anbang',1],['haeng',1]]),l);W(g,-3.9,-2.9,PI/2,tile(7,3.5,[['kon',1],['maru',1],['store',1]]),l);W(g,3.6,4.2,0,tile(6.4,3,[['haeng',1],['gate',1]],{b:.2,h:2.35}),l);
   W(g,-12.6,-11.4,0,{w:5,d:4.2,nb:3,nd:2,h:2.6,b:.6,roof:'gab',st:'red',l:'shrine',ov:1.0},l);
   if(l<2){dam(g,-16.6,-15.6,-16.6,12.4,2.0,'rubble',l);dam(g,16.6,12.4,16.6,-15.6,2.0,'rubble',l);dam(g,16.6,-15.6,-16.6,-15.6,2.0,'rubble',l);dam(g,-5.6,-15.6,-5.6,-7,1.8,'rubble',l);dam(g,-16.6,-6,-8.6,-6,1.7,'rubble',l);dam(g,7,4.2,13.75,4.2,1.8,'rubble',l);dam(g,15.45,4.2,16.6,4.2,1.8,'rubble',l);smallGate(g,14.6,4.2,0,l,0);dam(g,-1.0,4.2,.2,4.2,1.8,'rubble',l)}else yard(g,33.4,31,'rubble','tile',2);
   if(!l){F.jangdok(g,9.6,-14.45,10);F.well(g,8.2,1.6);F.line(g,2,-2.6,6,-2.4);g.spot(-7,0,9.4,.4,'slave');g.spot(-2,0,9.6,-1.4,'yangbanS');g.spot(4.4,0,-3.4,.7,'maid');g.spot(6,0,-4.4,-2,'lady');g.spot(9,0,8.8,2,'slave');g.box(-14.4,-.6,8,3.4,.75,2,L.granite,'#fff');g.quad([-14.2,.16,9.8],[-11.2,.16,9.8],[-11.2,.16,8.2],[-14.2,.16,8.2],L.earth,'#8a7458');for(let i=0;i<4;i++)g.lathe(-13.8+i*.75,.1,9+(i%2)*.4-.2,[[.2,0],[.34,.25+.2*(i%2)],[.2,.6+.3*(i%2)],[0,.8+.3*(i%2)]],7,L.rock,'#b8b2a8')}},
 (g,l)=>{W(g,0,-.6,0,poor(8.4,4.2,[['shop',1],['shop',1],['haeng',1]],{b:.2,h:2.3,ov:.8}),l);if(!l)awning(g,-1.4,1.5,5.2)},
 (g,l)=>{W(g,0,-.6,0,tile(8.8,4.4,[['shop',1],['shop',1],['haeng',1]],{b:.22,h:2.55,ov:1.0,roof:'gab'}),l);if(!l)awning(g,-1.4,1.6,5.4)},
 (g,l)=>{W(g,0,-.4,0,tile(13,5.4,[['shop',1],['shop',1],['shop',1],['shop',1]],{b:.24,h:2.8,ov:1.05,roof:'gab'}),l);if(!l){awning(g,-3.2,2.4,5.6);awning(g,3.2,2.4,5.6)}},
 (g,l)=>{W(g,-.6,-3.1,0,poor(9.4,3.6,[['haeng',1],['maru',2],['bu',1]],{h:2.25,b:.3}),l);if(!l){g.push(4.2,0,1.2);F.hearth(g,0,0,-.5,2);g.pop();for(const[x,z]of[[-3.4,1.2],[-.8,1.6]]){g.box(x-1,.32,z-.7,2,.08,1.4,L.plank,'#b8926a','xXyYzZ');for(const a of[-.9,.9])for(const b of[-.6,.6])g.box(x+a-.05,0,z+b-.05,.1,.33,.1,L.wood,'#8a6a4c');g.floor(x-1,z-.7,x+1,z+.7,.4);F.soban(g,x,z,true,.4);g.spot(x-.6,.4,z-.1,PI/2,'porter0');g.spot(x+.6,.4,z+.1,-PI/2,'commoner0')}g.spot(3.4,0,1.9,2.2,'jumo');F.jar(g,5.4,2.6,1.1,'#5b3423',false);g.log([-6,0,4.6],[-6,3.4,4.6],.04,5,L.wood,'#a98660');g.log([-6,3.3,4.6],[-5.2,3.3,4.6],.025,5,L.wood,'#a98660');g.push(-5.45,2.75,4.6);g.artp('ju',0,0,.13,.34,.5);g.box(-.17,-.25,-.13,.34,.5,.25,41,'#e8b45a','xXz');g.pop();g.light(-5.45,2.6,4.7);dam(g,-6.7,-5.4,-6.7,5,1.5,'brush',0);dam(g,6.7,5,6.7,-5.4,1.5,'brush',0)}},
 (g,l)=>{W(g,-.8,-2.2,0,poor(9.2,3.2,[['bu',1],['anbangp',1],['haeng',1],['store',1]]),l);yard(g,12.6,9.6,'mud','thatch',l,-1.4);smallGate(g,-1.4,4.7,0,l,1);if(!l){F.jar(g,4.6,-.4,.9);F.jar(g,5.3,-.6,.7);F.jar(g,4.8,.4,.6);g.quad([1.8,.03,4.2],[5.6,.03,4.2],[5.6,.03,1.6],[1.8,.03,1.6],L.field,'#fff');g.spot(3.4,0,2.8,.6,'cwoman');F.wood(g,-5.4,.8,PI/2,1.6,.8);g.spot(-3,0,1.6,1,'child')}},
];
function awning(g,x,z,w){g.push(x,0,z+.95);for(const q of[-1,1])g.log([q*w/2,0,1.2],[q*w/2,2.02,1.2],.035,5,L.wood,'#e8c8a0');g.quad([-w/2-.1,2.02,1.3],[w/2+.1,2.02,1.3],[w/2+.1,2.36,0],[-w/2-.1,2.36,0],L.mat,'#d8c8a0');g.pop()}
export function house(t,lod){const g=new G();HT[t](g,lod);return g}
