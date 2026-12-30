// The living quarters of Changdeokgung: the king's hall, the queen's residence with its wings, and the crown prince's side.
import {Palace} from './palace.js';
import {ROBE,JADE,NAVY} from './folk.js';
const PI=Math.PI,A=.1047,HX=713.76,HZ=-1048.86,CA=Math.cos(A),SA=Math.sin(A);
const W=(x,z)=>[HX+x*CA+z*SA,HZ-x*SA+z*CA],LOC=(x,z)=>[(x-HX)*CA-(z-HZ)*SA,(x-HX)*SA+(z-HZ)*CA];
// each court has its own axis; a frame turns metres from its main hall into metres from the throne hall
const fr=(x,z,r)=>{const c=Math.cos(r),s=Math.sin(r);return{x,z,r,to:(a,b)=>[x+a*c+b*s,z-a*s+b*c],of:(u,v)=>[(u-x)*c-(v-z)*s,(u-x)*s+(v-z)*c]}};
export const FR={h:fr(107.3,-16.6,0),d:fr(128.6,-66.8,-.349),p:fr(...fr(128.6,-66.8,-.349).to(39.5,-4),-.349),s:fr(146.5,27,-.157),j:fr(195.1,9.3,-.209)};
const YH={h:46.2,d:46.5,p:45.95,s:45.6,j:44.5};
const TAG={h:['a','c','b','d'],d:['e0','e3','e1','e2'],p:['e0','e2','e0','e2'],s:['a','c','a','c'],j:['j','c','jb','c']};// facing front, west, back, east
const ZONE=[['h',-26.5,-34,26.5,34],['d',-26.5,-39.5,29.5,32],['d',-39.5,-39.5,-23,-8],['p',-13,-10.5,15.2,15.6],['s',-12,-30.5,16.7,13],['j',-17,-10.5,17,31]];
const EXT={hui:[11.3,8,1],dae:[16.6,10.5,3.5],jing:[10.4,6.9],seong:[15.3,6.8],jip:[11,8,2.5],jung:[12.8,9.5,3.2],gwan:[8.6,5.2],hgs:[4.7,3.6],hgo:[4.7,3.6],hg3e:[5.2,3.6],hg3f:[5.2,3.6],yeon:[6.2,3.7],bedk:[7.1,2.4,-2.2],gi:[4.1,.8],jang:[3.7,2.4],w10:[5,.5],w5:[2.5,.5],pgate:[1.9,1.1]};
export class Nae extends Palace{
  constructor(...a){super(...a);this.file='nae'}
  plan(){const P=[],a=(f,k,x,z,q=0,o)=>{const F=FR[f],[u,v]=F.to(x,z);P.push({k,x:u,z:v,r:A+F.r+[0,-PI/2,PI,PI/2][q],t:/^(w|pg)/.test(k)?(f==='d'||f==='p'?(q&1?'e2':'e0'):q&1?'c':'a'):k==='seong'?'s':k==='gwan'?'g':TAG[f][q],y:YH[f],o})};
    // the king's hall and its court
    a('h','hui',0,0,0,'희정당');a('h','hgo',0,30.6,2);for(const s of[1,-1]){a('h','hg',s*10.5,30.6,2);a('h',s<0?'hg3e':'hg3f',s*21,30.6,2);for(const[i,z]of[24.6,12.6,.6].entries())a('h',i<2?'hg':s<0?'hge':'hgf',s*23.1,z,s<0?3:1)}
    a('h','yeon',-13.3,19.4);a('h','w10',-23.1,-10.4,1);a('h','w10',-23.1,-20.4,1);a('h','pgate',23.1,-6.65,1);a('h','w10',23.1,-12.9,1);
    {const u=.457,w=.889,at=(k,t)=>P.push({k,x:84.2+t*w,z:-42-t*u,r:A+.4747,t:'a',y:46.3});at('pgate',.9);at('w10',7.15)}
    // the queen's residence
    a('d','dae',0,0,0,'대조전');a('d','hgs',0,28.4,2);for(const s of[1,-1]){a('d','hg',s*10.5,28.4,2);a('d',s<0?'hg3e':'hg3f',s*21,28.4,2);for(const[i,z]of[22.4,10.4,-1.6].entries())a('d',i===2?(s<0?'hge':'hgf'):s>0&&i===0?'hgk':'hg',s*23.1,z,s<0?3:1)}
    a('d','jing',-25.6,-25.7,0,'징광루');for(const x of[-6.2,7.9,22])a('d','bedk',x,-14);
    for(const z of[-23.6,-33.6])a('d','w10',-13.5,z,1);for(const x of[-18.5,-28.5])a('d','w10',x,-38.6);a('d','w5',-36,-38.6);for(const z of[-33.6,-23.6,-13.6])a('d','w10',-38.5,z,1);a('d','w10',-33.5,-8.6);a('d','pgate',-27.25,-8.6);
    a('d','pgate',26,-8.9,1);a('d','w5',26,-12.65,1);
    // the east wing
    a('p','jip',0,0,0);a('p','w10',-7.9,15);a('p','pgate',-1.65,15);a('p','w10',4.6,15);a('p','w5',12.1,15);for(const z of[10,0])a('p','w10',14.6,z,1);a('p','w5',14.6,-7.5,1);a('p','w10',-5.4,-10);a('p','w10',4.6,-10);a('p','w5',12.1,-10);a('p','jang',-7.4,20.4);
    // the crown prince's study
    a('s','seong',0,0,0,'성정각');{const[u,v]=[151.1,4.6];P.push({k:'gwan',x:u,z:v,r:A-.244,t:'g',y:YH.s,o:'관물헌'})}
    a('s','w10',-6.5,12.5);a('s','pgate',-.25,12.5);a('s','w10',6,12.5);a('s','w5',13.6,12.5);for(const z of[7.5,-2.5,-12.5,-22.5])a('s','w10',-11.5,z,1);a('s','pgate',-11.5,-28.75,1);a('s','pgate',16.2,-8.75,1);for(const z of[7.5,-2.5,-15,-25])a('s','w10',16.2,z,1);a('s','w10',-6.5,-30);a('s','w10',3.5,-30);a('s','w5',11,-30);a('s','w5',13.8,-30.04);
    // the crown prince's hall
    a('j','jung',0,0,0,'중희당');a('j','hgo',0,27,2);a('j','hge',-10.5,27,2);a('j','hgf',10.5,27,2);for(const s of[1,-1]){for(const z of[20,10,0])a('j','w10',s*16.2,z,1);a('j','w5',s*16.2,-7.5,1)}for(const x of[-11.2,-1.2,8.8])a('j','w10',x,-10);a('j','pgate',15.0,-10);a('j','gi',6.6,17.4);
    return P}
  async place(){this.pal=1;await this.build(EXT,'Q_');
    this.pv=[];for(const[k,f]of[['yh','h'],['yd','d'],['yp','p'],['ys','s'],['yj','j']]){const F=FR[f],[x,z]=W(F.x,F.z),S=this.site(x,YH[f],z,A+F.r,['Q_'+k],null,34,'a',{});S.k='pave';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)}
    this.clear(/^대조전 행각$/,W(140,-30),150)}
  at(f,x,z){return W(...FR[f].to(x,z))}
  zone(x,z,e){const[u,v]=LOC(x,z);return ZONE.some(([f,a,b,c,d])=>{const[p,q]=FR[f].of(u,v);return p>a-e&&p<c+e&&q>b-e&&q<d+e})}
  inside(x,z){return this.on&&this.zone(x,z,5)}
  bare(x,z){return this.zone(x,z,.6)}
  near(p){const[x,z]=W(140,-30);return Math.hypot(p.x-x,p.z-z)}
  nr(S,N){return/^(w|pg|gi|ja)/.test(S.k)?N*.6:S.k==='jing'?N*1.2:N}
  stand(F){let n=5;const add=(f,k,x,z,yaw,dy)=>{const[a,b]=W(...FR[f].to(x,z));F.A.push([k,a,null,b,A+FR[f].r+yaw,(++n*.6180339)%1,this,dy])};
    const red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},maid={a:JADE,b:NAVY,k:'courtlady'},serv={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    add('h','eunuch',-1.9,-3.0,.7);add('h','eunuch',6.9,5.6,.2);add('h','official',-3.6,1.3,PI-.5,red);add('h','official',4.0,1.5,PI+.55,blue);add('h','eunuch',-6.6,9.8,.3);for(const x of[-1.7,1.7])add('h','guard',x,34.4,0);add('h','official',9.6,16.2,2.4,green);add('h','official',10.7,15.4,-.8,blue);
    for(const x of[-1.7,1.7])add('d','eunuch',x,32.2,0);add('d','lady',-3.9,1.4,.9,maid);add('d','lady',3.8,1.2,-.9,maid);add('d','lady',-9.6,2.2,-2.6,maid);add('d','lady',12.6,19.5,-.7,serv);add('d','lady',11.6,18.6,2.3,maid);add('d','lady',-22.0,-17.2,.4,maid);add('p','lady',2.4,11.6,-1.2,maid);add('p','lady',-5.6,18.0,2.7,serv);
    add('s','official',2.2,.8,1.5,green);add('s','eunuch',5.9,5.2,0);add('s','official',-3.3,8.8,1.2,blue);add('j','eunuch',-3.2,1.2,.9);add('j','official',5.9,15.6,.6,green);add('j','eunuch',7.6,15.8,-.7);add('j','guard',-1.7,30.9,0);add('j','guard',1.7,30.9,0);
    const w=(f,k,p,at,dy)=>F.walker(this,k,p.map(q=>W(...FR[f].to(...q))),at,{dy});
    const r1=[[-4,23],[-4,14],[14.5,14],[14.5,-10],[17,-10],[17,23]];w('h','eunuch',r1,.1);w('h','woman',r1,.55,serv);w('h','officialw',r1,.8,blue);
    const r2=[[-14,20],[-14,17.2],[14,17.2],[14,20]];w('d','woman',r2,0,serv);w('d','woman',r2,.05,serv);w('d','eunuch',r2,.5);const r3=[[-18.6,22],[-18.6,-8.6],[-11.5,-10.6],[-11.5,-12],[-18.4,-12]];w('d','woman',r3,.3,serv);
    w('s','eunuch',[[-8,9.6],[-1,9.4],[7,9.6],[7,7.6],[-8,7.6]],.2);w('j','eunuch',[[-9,20.5],[4,20.5],[4,21.8],[-9,21.8]],.4)}
}
