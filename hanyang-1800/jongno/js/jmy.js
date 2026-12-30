// Jongmyo, the shrine of the kings, about 1800: the main hall with fifteen chambers, the second hall, and the houses where the rites were prepared.
import {Palace} from './palace.js';
import {ROBE} from './folk.js';
import {terrainH} from './core.js';
import {openings,LOC} from './garden.js';
import {G,V,H,M,F_,LJ,CX,VX,POND,YARD,WAYS,at,LOCAL} from './shrine.js';
const PI=Math.PI,Q_={S:0,E:PI/2,N:PI,W:-PI/2},TG={G:{S:'a',E:'b',N:'c',W:'d'},V:{S:'e',E:'f',N:'c',W:'g'},H:{S:'h'},M:{S:'w'}};
const EXT={ha:[6,8,0],hb:[5.7,8],hm:[5.7,8],he:[6,8],vm:[7.8,7.3],vw:[6.9,6.4],ve:[6.9,6.4],sr:[4,6.4],wo:[11.9,3.8],wx:[11.9,3.8],vo:[7.4,3.6],vx:[7.4,3.6],el:[4.3,.2],sl:[4.3,1.2,1],eu:[4.1,.2],su:[4.1,1,.8],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5],l10:[5,.5],l5:[2.5,.5],mg:[7.4,4.8],sg:[6.8,4.3],eg:[5.4,3.6],vg:[5.9,3.8],og:[2,1.4],gsd:[13.4,2.9],cst:[4.8,2.9],agc:[8.4,3.4],sbb:[6.2,2.6],jsc:[9.4,4.4],wga:[6,2.8],wgb:[6,2.8],well:[2.4,2.4],cmd:[2.6,2.6],ssw:[1.5,1.1],ajs:[8.2,5.3],sjs:[6.1,3.8],bth:[5.7,3.5],hdc:[12.1,3.4],mml:[5,4.2],gmd:[3.5,2.8],spm:[3,.4],hma:[.7,.3],oru:[5.2,1],orl:[6.6,1],jang:[3.7,2.4],pa:[7.6,5.8],pb:[8.6,7.4],pc:[5.3,4.6]};
export class Jmy extends Palace{
  constructor(...a){super(...a);this.file='jmy'}
  plan(){const P=[],L=LJ,a=(k,x,z,f,y,o,fn='G',t)=>{const fr=F_[fn],[u,v]=fr.to(x,z);P.push({k,x:u,z:v,r:fr.r+Q_[f],t:t||TG[fn][f],y,o})};
    // a run of wall between two corners, made of 10, 5 and 2.5 m pieces
    const run=(x0,z0,x1,z1,fn='G',low=0)=>{const D_=Math.hypot(x1-x0,z1-z0),ew=Math.abs(x1-x0)>Math.abs(z1-z0),q=[];let l=D_;while(l>0){const n=l>7.5?10:l>(low?.4:2.5)?5:2.5;q.push(n);l-=n}const over=(q.reduce((s,n)=>s+n,0)-D_)/Math.max(1,q.length-1);let t=0;for(const n of q){const m=Math.min(D_-n/2+.02,t+n/2),x=x0+(x1-x0)*m/D_,z=z0+(z1-z0)*m/D_;t+=n-over;const[u,v]=F_[fn].to(x,z);a((low?'l':'w')+(n===2.5?2:n),x,z,ew?'S':'E',terrainH(u,v)+.02,null,fn,ew?'a':'b')}};
    // main hall: chambers one to fifteen from the west, side rooms, and the two arms that reach forward on the terrace
    const u=L.c+2.05;['ha','hb','hm','hb','he'].forEach((k,i)=>a(k,(i-2)*11.4,0,'S',u,k==='hm'?'종묘 정전':null));for(const s of[-1,1])a('sr',s*32.3,0,'S',u);a('wx',-38.8,5.9,'E',u);a('wo',38.8,5.9,'W',u);
    for(let i=-5;i<=5;i++){const s=i===0||Math.abs(i)===3;a(s?'sl':'el',i*8.6,52,'S',L.c);a(s?'su':'eu',i*8.2,20.5,'S',L.c+1.15)}
    for(const s of[-1,1]){const f=s>0?'E':'W';for(let k=0;k<7;k++)a(k===5?'sl':'el',s*47.3,-3.9+8.6*k,f,L.c);for(let k=0;k<4;k++)a('eu',s*45.1,16.4-8.2*k,f,L.c+1.15)}
    a('oru',-13,16.2,'S',L.c+2.1);a('orl',-13,45.5,'S',L.c+1.2);
    a('gsd',34,65,'N',null,'공신당');a('cst',-30,65,'N');a('sg',0,80,'S',L.g,'정전 남신문');a('eg',CX,39.1,'E',L.k+.35);a('og',-CX,39.1,'W',L.c+.02);a('agc',-24,91,'S');
    for(const s of[-1,1])run(s*5.6,80,s*CX,80);run(-CX,-19,CX,-19);run(CX,-19,CX,34.8);run(CX,43.4,CX,80);run(-CX,-19,-CX,37.6);run(-CX,40.6,-CX,80);
    // second hall
    const v=L.v+2.05;a('vm',0,0,'S',v,'영녕전','V');a('vw',-13.8,0,'S',v,null,'V');a('ve',13.8,0,'S',v,null,'V');a('vx',-23.7,2.2,'E',v,null,'V');a('vo',23.7,2.2,'W',v,null,'V');
    for(let i=-3;i<=3;i++){const s=i%2===0;a(s?'sl':'el',i*8.6,34.9,'S',L.v,null,'V','a');a(s?'su':'eu',i*8.2,14.3,'S',L.v+1.15,null,'V','a')}
    for(const s of[-1,1]){const f=s>0?'E':'W',t=s>0?'b':'d';for(let k=0;k<5;k++)a(k===3?'sl':'el',s*30.1,-3.8+8.6*k,f,L.v,null,'V',t);for(let k=0;k<3;k++)a('eu',s*28.7,10.2-8.2*k,f,L.v+1.15,null,'V',t)}
    a('vg',0,50,'S',L.vg,'영녕전 남신문','V');a('og',VX,22,'E',L.v+.02,null,'V','b');a('agc',-20,58,'S',null,null,'V','a');for(const s of[-1,1])run(s*4.7,50,s*VX,50,'V');run(-VX,-17,VX,-17,'V');run(VX,-17,VX,20.5,'V');run(VX,23.5,VX,50,'V');run(-VX,-17,-VX,50,'V');
    // kitchen court, well, keepers' room, platforms for the offerings
    const k=L.k;a('jsc',78,-34,'S',k,'전사청');a('wga',65.4,-20.5,'E',k);a('wgb',90.6,-20.5,'W',k);a('og',78,-4,'S',k);a('jang',84.6,-10,'S',k);run(62,-41.5,95,-41.5,'G',1);run(62,-4,76.5,-4,'G',1);run(79.5,-4,95,-4,'G',1);run(62,-41.5,62,-4,'G',1);run(95,-41.5,95,-4,'G',1);
    a('well',101,-26,'S',k-.5);run(96,-31,106.5,-31,'G',1);run(106.5,-31,106.5,-21,'G',1);run(102.6,-21,106.5,-21,'G',1);a('og',101,-21,'S',k-.5);run(95.4,-21,99.4,-21,'G',1);
    a('sbb',62.2,14,'E',k);a('cmd',71.5,20,'S',k);a('ssw',71.5,28,'S',k);
    // where king and crown prince prepared themselves
    const r=L.r;a('ajs',103.5,72.6,'S',r,'재실');a('sjs',115.6,87.2,'W',r);a('bth',90.6,86.6,'E',r);a('og',122.5,79.5,'E',r-.05);a('og',84.6,77,'W',r);run(84.6,65.5,122.5,65.5,'G',1);run(84.6,94.5,122.5,94.5,'G',1);run(84.6,65.5,84.6,75.5,'G',1);run(84.6,78.5,84.6,94.5,'G',1);run(122.5,65.5,122.5,78,'G',1);run(122.5,81,122.5,94.5,'G',1);
    // incense house with its pavilion, King Gongmin's shrine, ponds, main gate
    a('hdc',0,0,'S',L.h,'향대청','H');a('mml',17.6,.4,'S',L.h,null,'H');{const[x,z]=G.to(173.1,178.1);P.push({k:'gmd',x,z,r:M.r,t:'w',y:terrainH(x,z)+.02,o:'공민왕 신당'})}
    for(const[k_,x,z,,,y]of POND)a(k_,x,z,'S',y);
    a('mg',0,0,'S',L.m,'종묘 외대문','M');a('spm',0,16,'S',null,null,'M');a('hma',7.6,9.5,'S',null,null,'M');for(const p of P)[p.x,p.z]=LOC(p.x,p.z);return P}
  async place(){this.pal=1;await this.build(EXT,'Z_');
    this.pv=[];const pv=(k,f,x,z,y,R,t='a')=>{const[u,v]=f.to(x,z),S=this.site(u,y,v,f.r,['Z_'+k],null,R,t,{});S.k='pave';S.e=null;S.cr=k==='td'?95:k==='tv'?70:0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    pv('ea',G,0,0,33.4,90);pv('ev',V,0,0,37.7,60);pv('ek',G,78,-10,32,50);pv('er',G,103,80,30,30);pv('eh',H,0,0,28,25);
    pv('td',G,0,0,LJ.c,80);pv('tv',V,0,0,LJ.v,55);for(const[k,x,z]of[['wa',165,220],['wb',130,140],['wc',55,105],['wd',127,102],['we',75,60],['wf',160,170],['wv',-70,60]])pv(k,G,x,z,31,90);
    // old trees: junipers on the island and by the ponds, zelkovas along the way
    this.trees=[[161.3,193.2,1,.6,.62],[127,226,4,.4,1],[151.5,186,6,.5,1],[95,126.5,1,.5,.8],[131,150,4,.7,1.05],[153,140,4,.3,1],[-48,71,1,.5,.8],[62,102,4,.6,1.05],[160,240,4,.2,1.1],[188,240,1,.4,1]].map(([u,v,t,q,s],i)=>{const[x,z]=at(u,v);return[x,i?terrainH(x,z)-.03:POND[1][5]+.35,z,t,s,q]});
    this.clear(/^정전 월대$/,at(0,30),420)}
  // terraces stand on levelled ground: their paving keeps its own height
  gone(o){if(!o.b&&!o.name){const[x,z]=M.of(o.x,o.z);return Math.hypot(x,z-16)<1.5}return false}
  zone(x,z,e){const[u,v]=LOCAL(x,z);if(u>-70-e&&u<215+e&&v>-60-e&&v<292+e)return true;const[a,b]=V.of(x,z);return a>-46-e&&a<70+e&&b>-28-e&&b<72+e}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){if(!this.zone(x,z,3))return false;const[u,v]=LOCAL(x,z);for(const[a,b,c,d]of YARD)if(u>a-.6&&u<c+.6&&v>b-.6&&v<d+.6)return true;const[a,b]=V.of(x,z);if(Math.abs(a)<VX+.6&&b>-17.6&&b<50.6)return true;const[p,q]=H.of(x,z);if(p>-16&&p<23&&q>-9&&q<14)return true;
    for(const[w,...L]of WAYS)for(let i=1;i<L.length;i++){const[ax,az]=L[i-1],dx=L[i][0]-ax,dz=L[i][1]-az;if(u<Math.min(ax,ax+dx)-5||u>Math.max(ax,ax+dx)+5||v<Math.min(az,az+dz)-5||v>Math.max(az,az+dz)+5)continue;const t=Math.max(0,Math.min(1,((u-ax)*dx+(v-az)*dz)/(dx*dx+dz*dz)));if(Math.hypot(u-ax-dx*t,v-az-dz*t)<w+.7)return true}
    for(const S of this.sites||[]){if(!S.e)continue;const px=x-S.x,pz=z-S.z;if(Math.abs(px)+Math.abs(pz)>30)continue;const m=/^[wl]\d/.test(S.k)?.7:1.6;if(Math.abs(px*S.c-pz*S.sn)<S.e[0]+m&&Math.abs(px*S.sn+pz*S.c-(S.e[2]||0))<S.e[1]+m)return true}return false}
  garden(x,z){return this.bare(x,z)?2:0}
  trees=[]
  set(v){super.set(v);openings('jmy',v);this.flora?.addGarden(this,v)}
  near(p){const[x,z]=at(20,90);return Math.max(0,Math.hypot(p.x-x,p.z-z)-190)}
  nr(S,N){return/^([wl]\d|e[lu]|s[lu]|og|ja|ssw|hma|spm|well)/.test(S.k)?N*.65:/^(h[abme]|v[mwe])$/.test(S.k)?N*1.35:N}
  at(x,z){return at(x,z)}
  stand(F){let n=5;const c=(k,x,z,yaw,dy,f=G)=>{const[a,b]=f.to(x,z);F.A.push([k,a,null,b,f.r+yaw,(++n*.6180339)%1,this,dy])};
    const E=PI/2,red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},mus={a:[.62,.10,.09],k:'musician'},dan={a:[.60,.09,.10],k:'dancer'},keep={k:'keeper'};
    // practice for the summer offering: six rows of six dancers, and the musicians at their stands
    for(let i=0;i<6;i++)for(let j=0;j<6;j++)c('eunuch',9+i*1.75,28+j*1.75,PI,dan);
    for(const x of[-17.6,-14.4,-11.6,-9.7])c('eunuch',x,17.3,PI,mus);for(const x of[-18,-14.8,-11.4,-9.1,-7])c('eunuch',x,46.7,PI,mus);
    c('official',-7.4,39.6,PI-.3,red);c('official',-6.1,39.1,PI+.5,blue);c('official',5.6,14.5,PI,red);c('official',4.2,14.7,PI,green);c('official',7,14.4,PI,blue);
    c('eunuch',-21.4,5.2,.4,keep);c('eunuch',3.4,5.1,-.3,keep);c('eunuch',27.6,5.1,.1,keep);
    for(const s of[-1,1]){c('guard',s*4.6,85.4,0);c('guard',s*4.4,5.1,0,null,M);c('guard',s*3.9,54.6,0,null,V)}for(const s of[-1,1])c('guard',61.9,39.1+s*3.4,E);
    c('official',46.5,60.3,-2.2,green);c('official',45.2,59.4,.9,blue);
    c('eunuch',74.6,-27.6,.4,keep);c('lady',82,-13,-2.2,{a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'});c('lady',86,-26.4,-.5,{a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'});c('eunuch',66.4,12.2,E,keep);c('eunuch',98.6,-24.6,1.9,keep);
    c('eunuch',105.8,79.3,.2);c('official',100.5,80.2,2.4,red);c('official',99.2,79,-.8,green);c('guard',125.3,82,E);
    c('official',2.4,6.4,.5,blue,H);c('official',3.5,7.2,-2.4,red,H);c('eunuch',-6,5.4,.1,keep,H);c('eunuch',6.4,4.4,-2.7,keep,V);c('eunuch',-3.2,5.1,.2,keep,V);
    const w=(k,p,t,dy,f=G)=>F.walker(this,k,p.map(q=>f.to(...q)),t,{dy});
    const r1=[[171.9,242],[160.8,225],[152.9,210],[148,196],[147,180],[144.6,165],[135,140.4],[127,129],[118,120],[116.6,121.6],[125.2,130.8],[133.2,141.6],[142.6,165.4],[145,180],[146,196.2],[151,211.4],[159.2,226.6],[170.4,243.4]];w('officialw',r1,.05,red);w('officialw',r1,.12,green);w('porter',r1,.45);w('eunuch',r1,.7);
    w('eunuch',[[90,-14],[90.0,-9.5],[70,-9.5],[70,-14]],.2,keep);w('woman',[[88,-13],[88,-28.6],[70,-28.6],[70,-13]],.5,{a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'});
    w('eunuch',[[-7,57],[-52,57],[-52,59],[-7,59]],.3,keep);w('eunuch',[[8,103.4],[50,104.6],[90,111],[90,113],[50,106.6],[8,105.4]],.4,keep);w('officialw',[[-22,37.6],[22,37.6],[22,40],[-22,40]],.4,blue,V)}
}
