// Places everything in the city, streams detail around the visitor and answers "what is under / in front of me".
import * as T from 'three';
import {U,L,D,Q,clamp,lerp,rng,terrainH,splat,worldMat,depthMat,Inst,pad} from './core.js';
import {G,ST,roof} from './kit.js';
import {hall,house,dam} from './hall.js';
import * as M from './mon.js';
import {ground} from './garden.js';
import {courts,oldWall} from './court.js';
import {shrine,oldJm} from './shrine.js';
import {level,oldYk} from './offices.js';
import {nammun} from './nammun.js';
import {gaecheon} from './gaechon.js';
import {academy,oldSg} from './academy.js';
import {westpal,oldGh} from './westpal.js';
import {bukchon,oldBk} from './bukchon.js';
import {jungchon,oldJw} from './jungchon.js';
import {gwana,oldGw} from './gwana.js';
import {dongbu,oldDw} from './dongbu.js';
import {dongnam,oldEw} from './dongnam.js';
import {namchon,oldNw} from './namchon.js';
import {seobu,oldSw} from './seobu.js';
import {bukbu,oldNb} from './bukbu.js';
import {oegwak,oldNb as oldOe} from './oegwak.js';
import {hangang} from './hangang.js';
import {seogyo} from './seogyo.js';
import {jaha} from './jaha.js';
import {sacha} from './sacha.js';
import {changui} from './changui.js';
import {utdae} from './utdae.js';
import {noryang} from './noryang.js';
import {salgoji} from './salgoji.js';import {naegak} from './naegak.js';import {namgyo} from './namgyo.js';import {hangangjin} from './hangangjin.js';import {yanghwa,rockTop} from './yanghwa.js';import {northeast} from './northeast.js';import {mapo} from './mapo.js';import {bojewon} from './bojewon.js';
import {altar,oldSj} from './altar.js';
import {dongmun,openRows,bastion,OG,IG} from './dongmun.js';
import {seong,WG} from './seong.js';
import {ruins,oldGb,K as KG,POND as PG} from './ruins.js';
const PI=Math.PI,key=(i,j)=>i*8192+j;
export const HR=[6,9,10.5,10.5,12.5,15,25,6.5,6.5,8,9.5,9];
const HW=[[8.4,7.4],[12,11],[14,13],[14,14],[17,16],[20,20],[34,32],[9,8],[9,8],[13,9],[14,12],[13,10]];
function tiny(t){ // farthest version: walls + roof prism
  const g=new G();const pr=(x,z,w,d,h,R,th)=>{const o=.7,W=w/2+o,B=d/2+o,l=th?L.thatch:L.tile,wl=th?[L.mud,'#e8d8c0']:[L.plaster,'#c8bca8'];g.box(x-w/2,-2,z-d/2,w,h+2,d,...wl,'xXzZ');const r=th?W-B*.7:W-B*.35;g.quad([x-W,h-.1,z+B],[x+W,h-.1,z+B],[x+r,h+R,z],[x-r,h+R,z],l,'#fff');g.quad([x+W,h-.1,z-B],[x-W,h-.1,z-B],[x-r,h+R,z],[x+r,h+R,z],l,'#fff');g.quad([x+W,h-.1,z+B],[x+W,h-.1,z-B],[x+r,h+R,z],[x+r,h+R,z],l,'#fff');g.quad([x-W,h-.1,z-B],[x-W,h-.1,z+B],[x-r,h+R,z],[x-r,h+R,z],l,'#fff')};
  const P={0:[[0,-1,6.6,3.1,2.4,1.5,1]],1:[[0,-2.6,8.6,3.3,2.4,1.6,1],[-3.9,2.6,2.4,3.6,2.1,1.2,1]],2:[[.6,-3.7,9.8,3.5,2.4,1.6,1],[-4.6,1.2,2.9,6.4,2.2,1.4,1]],3:[[.8,-3.9,10,3.9,2.9,1.9],[-4.6,1.6,3.2,6.6,2.8,1.6]],4:[[0,-5.2,14,4.2,2.9,2],[-6.2,1,3.3,6.6,2.7,1.6],[.8,6,14.6,3.2,2.6,1.6]],5:[[0,-7,17,4.5,3.1,2.1],[-7.6,.6,3.6,9,2.8,1.7],[7.6,.6,3.6,9,2.8,1.7],[0,7.6,18.6,3.4,2.6,1.7]],6:[[0,14,33,3.6,2.7,1.8],[-7.8,4.2,13.5,5.6,3.6,2.6],[3.6,-9.4,17,5,3.4,2.4],[11.2,-1.8,3.7,9.6,2.8,1.8],[-3.9,-2.9,3.5,7,2.8,1.7],[3.6,4.2,6.4,3,2.5,1.5],[-12.6,-11.4,5,4.2,3.2,1.9]],7:[[0,-.6,8.4,4.2,2.5,1.7,1]],8:[[0,-.6,8.8,4.4,2.8,1.9]],9:[[0,-.4,13,5.4,3,2.3]],10:[[-.6,-3.1,9.4,3.6,2.5,1.6,1]],11:[[-.8,-2.2,9.2,3.2,2.4,1.5,1]]}[t];
  for(const p of P)pr(...p);return g}
// ground graded by hand for terraces, courts, ponds and altars; runs before the height textures are made
export const LQ=[[107,-8,54,52,0,46.2,5],[150.13,18.77,27.7,42.5,-.157,45.6,4],[167.17,-54.36,28,27,-.349,45.95,4],[193.03,19.08,33,40,-.209,44.5,5],[112.21,-97.78,28,32,-.349,46.5,4],[127.92,-64.92,54,60,-.349,46.5,4]];
const inLQ=(X,Z)=>{const a=.1047,c=Math.cos(a),s=Math.sin(a),dx=X-713.76,dz=Z+1048.86,x=dx*c-dz*s,z=dx*s+dz*c;return[...LQ,[88,-49,17,19,0]].some(([u,v,w,d,r])=>{const C=Math.cos(r),S=Math.sin(r),e=x-u,f=z-v;return Math.abs(e*C-f*S)<w/2+4&&Math.abs(e*S+f*C)<d/2+4})};
export function grade(){const W=D.W,B=n=>W.buildings.find(b=>b.s===n||b.n===n),P=id=>W.places.find(p=>p.id===id),loc=(b,x,z)=>[b.x+x*Math.cos(b.r)+z*Math.sin(b.r),b.z-x*Math.sin(b.r)+z*Math.cos(b.r)];
  pad(615.83,-871.27,31,19,.2094,39.74,6);shrine();let b=B('仁政殿');{const y0=45.07,q=B('宣政殿');pad(...loc(b,0,27.5),60,80,b.r,y0,5);pad(...loc(b,-11,87),106,30,b.r,x=>{const u=x-11;return u<-30?43.5+Math.max(0,(u+66)/36)*.82:44.32+(u+30)*.004},4);pad(...loc(b,57.7,-9),24,38,b.r,46.15,4);for(const o of W.buildings){if(o.n==='인정전 행각'||o===b)o.y=y0;if(o.n==='선정전 행각'||o===q||o.s==='宣政門')o.y=46.15}B('仁政門').y=44.42;
    // level courts of the living quarters: outer court, crown prince's side, and the queen's residence with its wings
    for(const[x,z,w,d,r,y,m]of LQ){pad(...loc(b,x,z),w,d,b.r+r,y,m)}for(const[n,y]of[['熙政堂',46.2],['大造殿',46.5],['澄光樓',46.5],['誠正閣',45.6],['觀物軒',45.6],['重熙堂',44.5]])B(n).y=y;for(const o of W.buildings)if(o.n==='대조전 행각')o.y=46.5}b=B('崇政殿');pad(...loc(b,0,31),38,36,b.r,b.y-.2,4);
  ruins();
  for(const[id,w,d]of[['wongak',30,24],['seonnong',30,30],['seonjam',26,26],['daebodan',30,30],['bongsu',46,14]]){const p=P(id);pad(p.x,p.z,w,d,0,terrainH(p.x,p.z),12)}pad(1818,289,70,70,0,terrainH(1818,289),10);ground();courts();level();nammun();dongmun();gaecheon();academy();westpal();bukchon();jungchon();gwana();dongbu();dongnam();namchon();seobu();bukbu();oegwak();hangang();seogyo();jaha();sacha();changui();utdae();noryang();salgoji();naegak();namgyo();hangangjin();yanghwa();northeast();mapo();bojewon();altar();seong()}
export class City{
  constructor(scene,land){this.s=scene;this.land=land;this.mI=worldMat({inst:true});this.dI=depthMat({inst:true});this.m=worldMat({});this.d=depthMat({});this.last=[1e9,0,0,0,0];this.objs=[];this.og=new Map();this.queue=[];this.extraTrees=[];this.hedges=[]}
  *build(){ // generator so the loading bar can advance
    const o={mat:this.mI,dmat:this.dI,cast:true},o2={mat:this.mI};this.hg=[];this.H=[[],[],[],[]];
    const caps=[[70,340,2600,9000],[70,340,2600,9000],[60,260,1800,4500],[60,260,1800,4500],[50,200,1500,3200],[24,120,700,1200],[10,40,102,110],[30,160,700,1100],[30,120,500,700],[50,240,718,730],[24,120,500,600],[60,240,1600,3600]];
    for(let t=0;t<12;t++){const g0=house(t,0);this.hg.push(g0);[g0,house(t,1),house(t,2),tiny(t)].forEach((g,l)=>{const i=new Inst(this.s,g.geo(),caps[t][l],l<2?o:o2);this.H[l].push(i)});yield}
    this.wares=M.WARES.map((_,k)=>new Inst(this.s,M.ware(k).geo(),60,o));
    // houses by 128 m cell
    this.hc=new Map();const ho=D.houses;this.hd=ho;for(let i=0;i<ho.length;i++){const h=ho[i];h[0]/=10;h[1]/=10;h[2]/=1000;h[4]/=100;h.push(((i*0.61803)%1));const k=key(Math.floor(h[0]/128),Math.floor(h[1]/128));(this.hc.get(k)||this.hc.set(k,[]).get(k)).push(h)}
    yield;
    // unique buildings
    for(const b of D.W.buildings)if(b.y==null){let y=-1e9;for(const[u,v]of[[0,0],[1,1],[-1,1],[1,-1],[-1,-1]]){const x=u*b.w/2,z=v*b.d/2;y=Math.max(y,terrainH(b.x+x*Math.cos(b.r)+z*Math.sin(b.r),b.z-x*Math.sin(b.r)+z*Math.cos(b.r)))}b.y=y+.02}
    for(const b of D.W.buildings){const rad=Math.hypot(b.w,b.d)/2+3;this.add({x:b.x,z:b.z,y:b.y,r:b.r,rad,b,name:b.n,make:l=>hall(new G(),b,l)})}
    this.monuments();yield;this.walls();yield;this.dams();yield;this.bridges();yield;
    this.lod2();yield;
  }
  add(o){o.c=Math.cos(o.r);o.sn=Math.sin(o.r);o.lod=[null,null];o.id=this.objs.length;this.objs.push(o);const R=o.rad;for(let i=Math.floor((o.x-R)/64);i<=Math.floor((o.x+R)/64);i++)for(let j=Math.floor((o.z-R)/64);j<=Math.floor((o.z+R)/64);j++){const k=key(i,j);(this.og.get(k)||this.og.set(k,[]).get(k)).push(o)}return o}
  place(id){return D.W.places.find(p=>p.id===id)}
  put(x,z,r,rad,make,o={}){const y=o.y??terrainH(x,z);return this.add({x,z,y,r,rad,make,...o})}
  monuments(){const W=D.W,P=id=>this.place(id),B=n=>W.buildings.find(b=>b.s===n||b.n===n);const loc=(b,x,z)=>[b.x+x*Math.cos(b.r)+z*Math.sin(b.r),b.z-x*Math.sin(b.r)+z*Math.cos(b.r)];
    // gates in the ring: orientation from the wall line, outward
    const w=W.wall,n=w.length/2;let ar=0;for(let i=0;i<n;i++){const j=(i+1)%n;ar+=w[i*2]*w[j*2+1]-w[j*2]*w[i*2+1]}this.side=ar>0?1:-1;const side=this.side;this.gates={};
    const near=(x,z)=>{let bi=0,bd=1e9;for(let i=0;i<n;i++){const d=Math.hypot(w[i*2]-x,w[i*2+1]-z);if(d<bd){bd=d;bi=i}}const a=(bi-3+n)%n,b=(bi+3)%n;let dx=w[b*2]-w[a*2],dz=w[b*2+1]-w[a*2+1];const l=Math.hypot(dx,dz);dx/=l;dz/=l;const nx=dz*side,nz=-dx*side;return{i:bi,x:w[bi*2],z:w[bi*2+1],nx:nx,nz:nz,r:Math.atan2(nx,nz)}};this.nearWall=near;
    for(const id in M.GATES){if(id==='hongji')continue;const p=P(id),q=M.GATES[id],a=near(p.x,p.z);const y=(terrainH(a.x+a.nx*8,a.z+a.nz*8)+terrainH(a.x-a.nx*8,a.z-a.nz*8)+terrainH(a.x,a.z)*2)/4;this.gates[id]={...a,y,q};this.put(a.x,a.z,a.r,Math.hypot(q.w,q.d)/2+3,l=>M.gate(id,l),{y,name:p.ko});
      if(q.ong){const R=21,pts=[];for(let t=-.98;t<=.62;t+=.055){const g=t*PI/2,lx=Math.sin(g)*R,lz=Math.cos(g)*R*1.05+4;pts.push(a.x+lx*Math.cos(a.r)+lz*Math.sin(a.r),a.z-lx*Math.sin(a.r)+lz*Math.cos(a.r))}this.ong=M.wallRows(pts,false,{flat:y+5.2,side:-1});{const c=this.ong[this.ong.length>>1];if((c.nx*(c.x-a.x)+c.nz*(c.z-a.z))<0)this.ong=M.wallRows(pts,false,{flat:y+5.2,side:1})}for(const r of this.ong)r.walk=y+5.2;const O=this.ong;this.put(a.x+a.nx*14,a.z+a.nz*14,0,34,l=>this.shift(M.wallChunk(O,0,O.length-1,l,{inner:1}),a.x+a.nx*14,y,a.z+a.nz*14,O),{y})}}
    for(const[id,k,aw,pw,ah,o]of[['ogan',5,3.95,1.8,4.05,OG],['igan',2,3.3,1.7,4,IG]]){const p=P(id),a={...near(p.x,p.z),x:o.x,z:o.z,r:o.r,nx:Math.sin(o.r),nz:Math.cos(o.r)};const ww=o.w,y=o.y,h=o.h;this.gates[id]={...a,y,q:{w:ww,d:7,h}};this.put(a.x,a.z,a.r,ww/2+4,l=>{const g=new G();const as=[];for(let i=0;i<k;i++)as.push({x:(i-(k-1)/2)*(aw+pw),w:aw,h:ah});M.stoneGate(g,{w:ww,d:7,h,arches:as,grille:1,b:3},l);return g},{y,name:p.ko})}
    // Hongjimun and the Tangchundae wall
    {const p=P('hongji'),a=near(-2150,-1700);const r0=.9,y=terrainH(p.x,p.z);const pts=[];const A=[w[a.i*2],w[a.i*2+1]],C=[p.x,p.z],E=[p.x-250,p.z-900];const add=(p1,p2)=>{const l=Math.hypot(p2[0]-p1[0],p2[1]-p1[1]),m=Math.round(l/5);for(let i=0;i<m;i++){const t=i/m;const wob=Math.sin(t*PI*3)*60*Math.sin(t*PI);const dx=(p2[0]-p1[0])/l,dz=(p2[1]-p1[1])/l;pts.push(lerp(p1[0],p2[0],t)-dz*wob,lerp(p1[1],p2[1],t)+dx*wob)}};add(A,C);const gi=pts.length/2;add(C,E);const R=M.wallRows(pts,false,{side:-1,hh:4,up:.9});this.tang=R; // its outer side looks west, away from the city
     const c=R[gi];this.put(c.x,c.z,Math.atan2(c.nx,c.nz),12,l=>M.gate('hongji',l),{y,name:'홍지문'});this.tangG={x:c.x,z:c.z,w:14,y,h:5,r:Math.atan2(c.nx,c.nz)};this.put(WG.x,WG.z,WG.r,16,l=>{const g=new G();M.stoneGate(g,{w:26.72,d:6.8,h:5.23,arches:[-2,-1,0,1,2].map(i=>({x:i*5.05,w:3.76,h:2.78})),b:3},l);return g},{y:y-.72,name:'홍지문 오간수문'})}
    const pg=P('wongak');this.put(pg.x,pg.z,0,14,l=>M.pagoda(l),{name:pg.ko});
    const sj=P('sajik');this.put(sj.x,sj.z,-.478,40,l=>M.altar({w:7.8,tiers:1,h:.95,two:1,wall:2,c1:'#c8a070',c2:'#8a7a58'},l),{name:sj.ko});
    for(const[id,ww,h]of[['seonnong',9,1],['seonjam',8,.9]]){const p=P(id);this.put(p.x,p.z,.1,26,l=>M.altar({w:ww,tiers:1,h,wall:1},l),{name:p.ko})}const db=P('daebodan');this.put(db.x,db.z,.2,28,l=>M.altar({w:10,tiers:1,h:1.3,wall:1},l),{name:db.ko});
    const gw=P('gwansang');this.put(gw.x+16,gw.z+30,0,8,()=>M.observatory(),{name:'관천대'});const ye=P('yeongeun');this.put(ye.x,ye.z,3.858,7,()=>M.yeongeun(),{name:ye.ko});const bs=P('bongsu');this.put(bs.x,bs.z,0,24,l=>M.beacons(l),{name:bs.ko});
    const GB=P('gyeongbok');{const g=(x,z)=>KG.to(x,z);this.put(...g(0,0),KG.r,40,l=>M.ruinsBig(l),{name:'근정전 터'});this.put(...g(PG[0],PG[1]),KG.r,78,l=>M.gyeonghoeru(l),{name:'경회루 터',pd:[57,51]});this.put(...g(-2.4,290),KG.r,24,l=>M.gateBaseRuin(l),{name:'광화문 터'})}
    const by=B('芙蓉亭'),jh=B('宙合樓');{const[x,z]=loc(jh,0,38);this.put(x,z,jh.r,30,l=>M.pond({w:33,d:28,isle:4.2},l),{y:Math.min(terrainH(x,z),by.y+.1),name:'부용지',pd:[16.5,14]})}const al=B('愛蓮亭');{const[x,z]=loc(al,0,16);this.put(x,z,al.r,24,l=>M.pond({w:28,d:24},l),{y:al.y,name:'애련지',pd:[14,12]})}const hp=B('翠寒亭');
    for(const[s,wd,dd,off]of[['仁政殿',44,46,42],['明政殿',34,30,27],['崇政殿',36,34,31]]){const b=B(s),[x,z]=loc(b,0,off);this.put(x,z,b.r,Math.hypot(wd,dd)/2,l=>M.court({w:wd,d:dd,ranks:1},l),{y:terrainH(x,z),name:b.n+' 조정'})}
    {const b=B('종묘 정전'),[x,z]=loc(b,0,30);this.put(x,z,b.r,60,l=>{const g=new G();g.box(-50,-3,-22,100,3.9,44,L.granite,'#e6dfd2','xXzZ');g.quad([-50,.9,22],[50,.9,22],[50,.9,-22],[-50,.9,-22],L.granite,'#cfc7b8');g.box(-2.2,.88,-22,4.4,.06,44,L.brick,'#fff','Y');g.floor(-50,-22,50,22,.9);for(const q of[-1,1])for(let i=0;i<4;i++){for(const X of[-24,0,24]){g.box(X-1.6,-.4,q>0?22+i*.32:-22-(i+1)*.32,3.2,1.1-i*.22,.32,L.granite,'#efe8da');g.floor(X-1.6,q>0?22+i*.32:-22-(i+1)*.32,X+1.6,q>0?22.32+i*.32:-22-i*.32,.7-i*.22)}}return g},{y:b.y,name:'정전 월대'})}
    for(const[s,off]of[['성균관',0]]){}const hg=(x,z,r,ww=3.6)=>this.put(x,z,r,4,()=>{const g=new G();M.hong(g,ww,5.6);return g});{const b=B('종묘 외대문');if(b)hg(...loc(b,0,16),b.r)}{const b=B('신삼문');if(b)hg(...loc(b,0,14),b.r)}{const b=B('景慕宮');if(b)hg(...loc(b,0,34),b.r)}{const b=B('毓祥廟');if(b)hg(...loc(b,0,26),b.r)}
    // Dano swings and wrestling, archery ground, dismount stones
    const hx=1818,hz=289;this.put(hx,hz-6,0,70,l=>M.archery(),{name:'훈련원 사장',near:1});for(const[x,z,r]of[[1290,-1440,.4],[-1440,-830,1.2],[860,900,.2]])this.put(x,z,r,8,()=>M.swing(),{name:'그네',near:1});this.put(hx+38,hz+34,0,9,()=>M.ssireum(),{name:'씨름판',near:1});
    // markets
    const mk=(cx,cz,r,rows,cols,dx,dz,sd)=>{const R=rng(sd);for(let i=0;i<rows;i++)for(let j=0;j<cols;j++){const x=cx+(j-(cols-1)/2)*dx+R()*.8,z=cz+(i-(rows-1)/2)*dz+R()*.8;if(this.land.water(x,z)!==null&&this.land.water(x,z)<10)continue;const k=R()*10|0;this.put(x,z,r+(i%2?PI:0)+(R()-.5)*.2,2.2,()=>M.stall(k),{near:1,mk:1})}};const ih=P('ihyeon'),cp=P('chilpae'),sg=this.gates.sungnye;mk(ih.x,ih.z,0,4,9,4.6,6.2,3);mk(cp.x,cp.z,.2,4,9,4.4,6,5);mk(sg.x+sg.nx*42,sg.z+sg.nz*42,sg.r,2,6,4.6,8,8);mk(60,2,0,1,5,5,6,9);
  }
  shift(g,ox,oy,oz,rows){for(let i=0;i<g.p.length;i+=3){g.p[i]-=ox;g.p[i+1]-=oy;g.p[i+2]-=oz}if(rows){g.segs=[];for(let i=0;i<rows.length-1;i++){const a=rows[i],b=rows[i+1];if(a.cut||b.cut)continue;g.segs.push([a.x-ox,a.z-oz,b.x-ox,b.z-oz,1.7,-9,a.walk-oy-.5])}}return g}
  walls(){const W=D.W;const R=this.ring=M.wallRows(W.wall,true,{side:1});{let s=0;for(let i=0;i<R.length;i+=20)s+=Math.sign(R[i].nx*(R[i].x-500)+R[i].nz*(R[i].z+500));if(s<0){this.ring=M.wallRows(W.wall,true,{side:-1})}}
    const r=this.ring,cutG=(rows,gx,gz,half,top,nx,nz)=>{for(const q of rows){const d=Math.hypot(q.x-gx,q.z-gz);if(d<half-1.2)q.cut=1;else if(d<half+45&&top)q.walk=Math.max(lerp(top,q.walk,clamp((d-half)/45,0,1)),q.c+.6)}
      // end the wall exactly against the gate block instead of at the nearest row
      const n=rows.length,add=[];for(let i=0;i<n;i++){const a=rows[i],b=rows[(i+1)%n];if(!a.cut===!b.cut||(i===n-1&&rows!==r))continue;const o=a.cut?b:a,c=a.cut?a:b;if(Math.hypot(c.x-gx,c.z-gz)>half+3)continue;const dx=o.x-gx,dz=o.z-gz,l=Math.hypot(dx,dz);let ux=dx/l,uz=dz/l;if(nx!==undefined){const t=Math.sign(dx*nz-dz*nx)||1;ux=nz*t;uz=-nx*t}add.push([i+1,{...o,x:gx+ux*(half-.35),z:gz+uz*(half-.35),walk:top?Math.max(top-.02,o.c+.6):o.walk}])}
      for(const[i,q]of add.reverse())rows.splice(i,0,q)};
    for(const id in this.gates){const g=this.gates[id];cutG(r,g.x,g.z,g.q.w/2,g.y+g.q.h,g.nx,g.nz)}cutG(this.tang,this.tangG.x,this.tangG.z,this.tangG.w/2,this.tangG.y+5);cutG(this.tang,WG.x,WG.z,WG.W,this.tangG.y+4.5);
    openRows(r);{const b=bastion();this.put(b.x,b.z,b.r,9,l=>{const g=new G();g.box(-4.5,-8.5,1.2,9,8.5,8.4,L.oldstone,'#eee6d8','xXZY');for(const q of[[-4.5,9,9,.7],[-4.5,1,.7,8],[3.8,1,.7,8]])g.box(q[0],0,q[1],q[2],1.35,q[3],L.brick,'#b8b0a0');g.floor(-4.5,-.4,4.5,9.6,0);return g},{y:b.y,name:'치성'})}
    const chunk=(rows,cl)=>{const N=26;for(let i=0;i<rows.length-(cl?0:1);i+=N){const e=Math.min(i+N,rows.length-(cl?0:1)),m=rows[(i+e)>>1];let rad=0;for(let k=i;k<=e;k++){const q=rows[k%rows.length];rad=Math.max(rad,Math.hypot(q.x-m.x,q.z-m.z))}const sub=[];for(let k=i;k<=e;k++)sub.push(rows[k%rows.length]);const y=m.walk;this.add({x:m.x,z:m.z,y,r:0,rad:rad+12,wall:sub,wr:cl?0:1,wi:i,make:l=>this.shift(M.wallChunk(rows,i,e,l),m.x,y,m.z,null)})}};chunk(r,true);chunk(this.tang,false)}
  // height on the wall walk or its earth bank, else null
  wallGround(x,z){const L_=this.og.get(key(Math.floor(x/64),Math.floor(z/64)));let best=null;if(L_)for(const o of L_){if(!o.wall)continue;const s=o.wall;for(let i=0;i<s.length-1;i++){const a=s[i],b=s[i+1];if(a.cut||b.cut)continue;const dx=b.x-a.x,dz=b.z-a.z,t=((x-a.x)*dx+(z-a.z)*dz)/(dx*dx+dz*dz);if(t<-.05||t>1.05)continue;const q=(x-a.x-dx*t)*a.nx+(z-a.z-dz*t)*a.nz,wk=lerp(a.walk,b.walk,t),bw=lerp(a.bw,b.bw,t),inn=lerp(a.inn,b.inn,t);if(q<=1.9&&q>=-1.6-bw){const h=q>-1.6?wk:lerp(wk,inn,(-1.6-q)/bw);if(best===null||h>best.h)best={h,q,a,wk}}}}return best}
  dams(){const cells=new Map();const inB=(x,z)=>{const L_=this.og.get(key(Math.floor(x/64),Math.floor(z/64)));if(L_)for(const o of L_){if(!o.b)continue;const dx=x-o.x,dz=z-o.z,lx=dx*o.c-dz*o.sn,lz=dx*o.sn+dz*o.c;if(Math.abs(lx)<o.b.w/2+.2&&Math.abs(lz)<o.b.d/2+.2)return true}return false};const R=rng(99);
    for(const d of D.W.dams){let cx=0,cz=0;const m=d.p.length/2;for(let i=0;i<m;i++){cx+=d.p[i*2]/m;cz+=d.p[i*2+1]/m}if(d.k===2&&cx>-850&&cx<-255&&cz<-640&&cz>-1530)continue;let sz=0,cg=0;for(let i=0;i<m;i++)sz=Math.max(sz,Math.hypot(d.p[i*2]-cx,d.p[i*2+1]-cz));const gw=sz<75&&d.k!==2&&oldGw(cx,cz),dw=sz<75&&oldDw(cx,cz),ew=sz<90&&oldEw(cx,cz),nw_=sz<90&&oldNw(cx,cz),ow=sz<110&&d.k!==2&&oldSw(cx,cz);if(sz<30)for(let i=0;i<m-1&&!cg;i++)for(let t=0;t<1;t+=.1)if(oldWall(lerp(d.p[i*2],d.p[i*2+2],t),lerp(d.p[i*2+1],d.p[i*2+3],t),3))cg=1;
      for(let i=0;i<m-1;i++){const x0=d.p[i*2],z0=d.p[i*2+1],x1=d.p[i*2+2],z1=d.p[i*2+3],l=Math.hypot(x1-x0,z1-z0),n=Math.max(1,Math.round(l/4));for(let k=0;k<n;k++){const a=k/n,b=(k+1)/n,xa=lerp(x0,x1,a),za=lerp(z0,z1,a),xb=lerp(x0,x1,b),zb=lerp(z0,z1,b);if(inB((xa+xb)/2,(za+zb)/2))continue;
          // a stream under the wall: carry the wall across on a stone lintel with posts in the water
          if(splat(D.chan,(xa+xb)/2,(za+zb)/2)>.4&&d.k!==4&&!d.wr&&!d.jh){let k0=k,k1=k+1;const at=q=>[lerp(x0,x1,q/n),lerp(z0,z1,q/n)];while(k0>-3&&splat(D.chan,...at(k0))>.25)k0--;while(k1<n+3&&splat(D.chan,...at(k1))>.25)k1++;const h0=terrainH(...at(k0)),h1=terrainH(...at(k1)),kx=Math.floor(xa/256),kz=Math.floor(za/256),kk=key(kx,kz);let c=cells.get(kk);if(!c)cells.set(kk,c={x:kx*256+128,z:kz*256+128,s:[],w:[]});(c.w||(c.w=[])).push([xa-c.x,za-c.z,xb-c.x,zb-c.z,d.h,lerp(h0,h1,(k-k0)/(k1-k0)),lerp(h0,h1,(k+1-k0)/(k1-k0)),terrainH((xa+xb)/2,(za+zb)/2)]);continue}
          if(d.k===4){this.hedges.push([xa,za,xb,zb,d.h]);continue}if(d.k===3){if(Math.hypot((xa+xb)/2+546,(za+zb)/2+658)<21)continue;if(R()<.16)continue}
          const pw=d.k===2&&xa>640&&xa<775&&za>-985&&za<-925;const kx=Math.floor(xa/256),kz=Math.floor(za/256),lq=pw?0:d.cu?20:d.jh?19:d.wr?18:inLQ((xa+xb)/2,(za+zb)/2)?1:cg||oldWall((xa+xb)/2,(za+zb)/2,d.k===2?.5:3)?2:d.k===2&&oldJm((xa+xb)/2,(za+zb)/2)?3:oldGb(d.k,(xa+xb)/2,(za+zb)/2)?4:oldYk(d.k,(xa+xb)/2,(za+zb)/2)?5:oldSg(d.k,(xa+xb)/2,(za+zb)/2)?6:oldGh(d.k,(xa+xb)/2,(za+zb)/2)?7:oldBk(d.k,(xa+xb)/2,(za+zb)/2)?8:oldSj(d.k,(xa+xb)/2,(za+zb)/2)?9:oldJw((xa+xb)/2,(za+zb)/2)?10:gw||oldGw((xa+xb)/2,(za+zb)/2)?11:dw||oldDw((xa+xb)/2,(za+zb)/2)?12:ew||oldEw((xa+xb)/2,(za+zb)/2)?13:nw_||oldNw((xa+xb)/2,(za+zb)/2)?14:ow||d.k!==2&&oldSw((xa+xb)/2,(za+zb)/2)?15:oldNb((xa+xb)/2,(za+zb)/2,d.k)?16:oldOe((xa+xb)/2,(za+zb)/2)?17:0,kk=pw?-kx*1e4-kz-1:lq?'lq'+lq:key(kx,kz);let c=cells.get(kk);if(!c)cells.set(kk,c={x:kx*256+128,z:kz*256+128,s:[],pw,lq});const ya=terrainH(xa,za),yb=terrainH(xb,zb);c.s.push([xa-c.x,za-c.z,xb-c.x,zb-c.z,d.k===3?d.h*(.45+R()*.55):d.h,d.k,ya,yb])}}}
    for(const c of cells.values()){const y=c.s.length?c.s[0][6]:c.w[0][5];this.add({x:c.x,z:c.z,y,r:0,rad:190,dam:1,pw:c.pw,lq:c.lq,make:l=>{const g=new G();for(const s of c.s)dam(g,s[0],s[1],s[2],s[3],s[4],s[5]===2?'stone':'rubble',l,s[6]-y,s[7]-y,s[5]===3?'none':'tile');for(const s of c.w||[])M.waterGate(g,s,y,l);g.col=[];g.segs=[...c.s,...(c.w||[]).map(s=>[s[0],s[1],s[2],s[3],s[4],0,s[5],s[6]])].map(s=>[s[0],s[1],s[2],s[3],.27,Math.min(s[6],s[7])-y-1,Math.max(s[6],s[7])-y+s[4]]);return g}})}}
  bridges(){for(const b of D.W.bridges){const s=this.land.sg.get(Math.floor(b.x/32)*8192+Math.floor(b.z/32));b.dp=s?s[0][8]:2;this.add({x:b.x,z:b.z,y:b.y,r:b.r,rad:Math.hypot(b.L+3,b.W)/2+1,br:b,name:b.n?this.place(b.n)?.ko:null,make:l=>M.bridge(b,l)})}}
  lod2(){ // one merged far mesh whose index is rebuilt when objects change level
    let nv=0;const gs=this.objs.map(o=>{if(o.near)return null;const g=o.make(2);nv+=g.k;return g});const p=new Float32Array(nv*3),n=new Int8Array(nv*3),u=new Float32Array(nv*2),c=new Uint8Array(nv*4);let v=0;this.ir=[];let ni=0;
    gs.forEach((g,i)=>{const o=this.objs[i];if(!g){this.ir.push(null);return}for(let k=0;k<g.k;k++){const x=g.p[k*3],y=g.p[k*3+1],z=g.p[k*3+2];p[(v+k)*3]=o.x+x*o.c+z*o.sn;p[(v+k)*3+1]=o.y+y;p[(v+k)*3+2]=o.z-x*o.sn+z*o.c;const a=g.n[k*3],b=g.n[k*3+2];n[(v+k)*3]=a*o.c+b*o.sn;n[(v+k)*3+1]=g.n[k*3+1];n[(v+k)*3+2]=-a*o.sn+b*o.c;u[(v+k)*2]=g.u[k*2];u[(v+k)*2+1]=g.u[k*2+1];for(let q=0;q<4;q++)c[(v+k)*4+q]=Math.round(clamp(g.c[k*4+q],0,1)*255)}const ix=new Uint32Array(g.ix.length);for(let k=0;k<ix.length;k++)ix[k]=g.ix[k]+v;this.ir.push(ix);ni+=ix.length;v+=g.k});
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));g.setAttribute('uv',new T.BufferAttribute(u,2));g.setAttribute('aCol',new T.BufferAttribute(c,4,true));this.fi=new Uint32Array(ni);g.setIndex(new T.BufferAttribute(this.fi,1).setUsage(T.DynamicDrawUsage));const m=new T.Mesh(g,this.m);m.frustumCulled=false;m.castShadow=true;m.receiveShadow=true;m.customDepthMaterial=this.d;this.s.add(m);this.far=m;this.farDirty=true;this.farTris=ni/3}
  mesh(o,l){let e=o.lod[l];if(e)return e;const g=o.make(l),m=new T.Mesh(g.geo(),this.m);m.position.set(o.x,o.y,o.z);m.rotation.y=o.r;m.castShadow=m.receiveShadow=true;m.customDepthMaterial=this.d;m.updateMatrixWorld();m.matrixAutoUpdate=false;m.visible=false;this.s.add(m);if(l===0)o.g={col:g.col,fl:g.fl,segs:g.segs,spots:g.spots,lights:g.lights};e=o.lod[l]={m,t:0};return e}
  update(cam,force,budget=6){const p=cam.position,f=cam.getWorldDirection(this.dv||(this.dv=new T.Vector3())),l=this.last,hi=Math.max(0,p.y-terrainH(p.x,p.z));const k=Q.level?1:.6,R0=58*k*(Q.r||1),R1=330*k*(Q.r||1),R2=1500*k;
    const moved=force||Math.hypot(p.x-l[0],p.z-l[1],p.y-l[2])>5||f.x*l[3]+f.z*l[4]<.94;
    if(moved){this.last=[p.x,p.z,p.y,f.x,f.z];const all=this.H.flat();all.forEach(i=>i.begin());this.wares.forEach(i=>i.begin());const hf=Math.hypot(f.x,f.z)||1,fx=f.x/hf,fz=f.z/hf,cone=hf<.4?-2:Math.cos(Math.min(1.5,cam.fov*cam.aspect*.5*PI/180*1.12+(hf<.8?.35:0)+.1));this.nearH=[];this.nh?.begin();
      const R3=9000,n=Math.ceil(5200/128),ci=Math.floor(p.x/128),cj=Math.floor(p.z/128);for(const[kk,c]of this.hc){const i=Math.floor((kk+4096)/8192),j=kk-i*8192,cx=(i+.5)*128,cz=(j+.5)*128,dx=cx-p.x,dz=cz-p.z,d=Math.hypot(dx,dz);if(d>220&&(dx*fx+dz*fz)/d<cone-110/d)continue;
          for(const h of c){const q=Math.max(0,Math.hypot(h[0]-p.x,h[1]-p.z,h[4]-p.y)-HR[h[3]]);const lv=q<R0?0:q<R1?1:q<R2?2:3;if(h.nw===2)continue;if(this.nh&&!h.nw&&lv<3){this.nh.push(h,q);if(lv===0)this.nearH.push(h);continue}if(!(h.nw&&lv<2))this.H[lv][h[3]].push(h[0],h[4],h[1],h[2],h[5],0,0,1);if(lv===0){this.nearH.push(h);if(!h.nw&&h[3]>6&&h[3]<10)this.shop(h)}}}
      all.forEach(i=>i.end());this.wares.forEach(i=>i.end());this.nh?.end();
      for(const o of this.objs){const q=Math.max(0,Math.hypot(o.x-p.x,o.z-p.z,o.y-p.y)-o.rad);const a=o.near?(q<130*k?0:9):q<(o.rad>40?95:75)*k?0:q<520*k?1:2;if(a!==o.want){o.want=a;if(!this.queue.includes(o))this.queue.push(o)}}
      this.queue.sort((a,b)=>Math.hypot(a.x-p.x,a.z-p.z)-a.rad-Math.hypot(b.x-p.x,b.z-p.z)+b.rad)}
    const t0=performance.now();while(this.queue.length&&(force||performance.now()-t0<budget)){const o=this.queue.shift();if(o.want<2&&!o.nw&&!o.str)this.mesh(o,o.want).t=performance.now();for(let l=0;l<2;l++)if(o.lod[l])o.lod[l].m.visible=o.want===l&&!o.nw&&!o.str;const far=o.want===2;if(o.isFar!==far){o.isFar=far;this.farDirty=true}
      if(o.want>0&&o.lod[0]&&Math.random()<.5){o.lod[0].m.geometry.dispose();this.s.remove(o.lod[0].m);o.lod[0]=null;o.g=null}}
    if(this.farDirty&&!(this.queue.length&&!force&&this.fc++<20)){this.fc=0;this.farDirty=false;let n=0;for(let i=0;i<this.objs.length;i++){const o=this.objs[i],ix=this.ir[i];if(!ix||o.isFar===false||o.nw===2||o.str)continue;this.fi.set(ix,n);n+=ix.length}this.far.geometry.setDrawRange(0,n);this.far.geometry.index.needsUpdate=true}}
  shop(h){const c=Math.cos(h[2]),s=Math.sin(h[2]);const bays=h[3]===9?[-4.9,-1.63,1.63,4.9]:h[3]===8?[-2.95,0]:[-2.8,0];const seed=(h[5]*9973)|0;const lic=h[3]===9;let k=lic?this.guild(h):seed%10;bays.forEach((x,i)=>{const z=h[3]===9?1.35:.75,wx=h[0]+x*c+z*s,wz=h[1]-x*s+z*c;this.wares[lic?k:(k+(i>1?1:0))%10].push(wx,h[4]+.24,wz,h[2],.4+h[5]*.4,0,0,1)})}
  guild(h){const a=Math.floor((h[0]+4000)/52)+Math.floor((h[1]+4000)/60)*3;return [0,0,1,0,2,4,3,6,0,5][Math.abs(a)%10]}
  // ----- queries
  colliders(x,z,r,cb){for(const h of this.nearH||[]){const dx=x-h[0],dz=z-h[1];if(Math.abs(dx)+Math.abs(dz)>HR[h[3]]*1.6+3)continue;cb(h.g||this.hg[h[3]],h[0],h[4],h[1],Math.cos(h[2]),Math.sin(h[2]))}
    const L_=this.og.get(key(Math.floor(x/64),Math.floor(z/64)));if(L_)for(const o of L_)if((o.ng||o.g)&&!o.str){const q=o.nS||o;cb(o.ng||o.g,q.x,q.y,q.z,q.c,q.sn,o)}this.str?.solid(x,z,cb);for(const o of this.props||[])if(Math.abs(x-o.x)+Math.abs(z-o.z)<(o.cr||6)&&!this.str?.off(o))cb(o.g,o.x,o.y,o.z,o.c,o.sn)}
  ground(x,z,feet=1e9){const B=Math.max(this.land.ground(x,z),rockTop(x,z));let h=B;const w=this.wallGround(x,z);if(w&&(w.h<feet+.7||w.h<h+.8||feet>1e8))h=Math.max(h,w.h);this.colliders(x,z,0,(g,ox,oy,oz,c,s)=>{const dx=x-ox,dz=z-oz,lx=dx*c-dz*s,lz=dx*s+dz*c;for(const f of g.fl)if(lx>=f[0]&&lx<=f[2]&&lz>=f[1]&&lz<=f[3]){const y=oy+f[4];if(y>h&&y<feet+.66)h=y}});return h}
  collide(p,r,feet){ // p:{x,z}; pushes out of walls, returns true when touched
    let hit=false;for(let it=0;it<2;it++){this.colliders(p.x,p.z,r,(g,ox,oy,oz,c,s)=>{const dx=p.x-ox,dz=p.z-oz;let lx=dx*c-dz*s,lz=dx*s+dz*c,m=false;const f0=feet-oy+.48,f1=feet-oy+1.62;for(const b of g.col){if(f1<b[4]||f0>b[5])continue;const qx=clamp(lx,b[0],b[2]),qz=clamp(lz,b[1],b[3]),ex=lx-qx,ez=lz-qz,d=ex*ex+ez*ez;if(d>=r*r)continue;m=true;if(d>1e-9){const e=Math.sqrt(d);lx=qx+ex/e*r;lz=qz+ez/e*r}else{const a=[lx-b[0],b[2]-lx,lz-b[1],b[3]-lz],i=a.indexOf(Math.min(...a));if(i===0)lx=b[0]-r;else if(i===1)lx=b[2]+r;else if(i===2)lz=b[1]-r;else lz=b[3]+r}}
        if(g.plat)for(const f of g.fl){const u=oy+f[4]-feet,e=r*.4;if(u<.66||u>1.55||lx<f[0]-e||lx>f[2]+e||lz<f[1]-e||lz>f[3]+e)continue;const a=[lx-f[0],f[2]-lx,lz-f[1],f[3]-lz],i=a.indexOf(Math.min(...a));m=true;if(i===0)lx=f[0]-e;else if(i===1)lx=f[2]+e;else if(i===2)lz=f[1]-e;else lz=f[3]+e} // terraces are climbed by their steps
        if(g.segs)for(const q of g.segs){if(f1<q[5]||f0>q[6])continue;const ax=q[2]-q[0],az=q[3]-q[1],t=clamp(((lx-q[0])*ax+(lz-q[1])*az)/(ax*ax+az*az),0,1),ex=lx-q[0]-ax*t,ez=lz-q[1]-az*t,d=Math.hypot(ex,ez),R=r+q[4];if(d<R&&d>1e-6){lx+=ex/d*(R-d);lz+=ez/d*(R-d);m=true}}
        if(m){hit=true;p.x=ox+lx*c+lz*s;p.z=oz-lx*s+lz*c}})}
    // outer face of the city wall
    const w=this.wallGround(p.x,p.z);if(w&&feet<w.wk-.7&&w.q>-1.2&&w.h>feet+.7){const k=2.35-w.q;p.x+=w.a.nx*k;p.z+=w.a.nz*k;hit=true}else if(w&&!w.a.op&&w.q>.85&&feet>w.wk-.6&&feet<w.wk+1){const k=w.q-.85;p.x-=w.a.nx*k;p.z-=w.a.nz*k;hit=true}
    return hit}
}
