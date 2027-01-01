// Changgyeonggung about 1800: the eastern palace, its gates, throne hall, halls of residence and the hill above them.
import {Palace} from './palace.js';
import {ROBE,JADE,NAVY} from './folk.js';
import {terrainH} from './core.js';
import {openings} from './garden.js';
import {inPlot as cgOf} from './naegak.js';
import {G,GR,at,LOCAL,LC,YARD} from './court.js';
const PI=Math.PI,Q_={S:[0,'a'],E:[PI/2,'b'],N:[PI,'c'],W:[-PI/2,'d']};
const EXT={hong:[7.8,4.7],okc:[3.6,5.2],mjm:[7,4.5],mye:[13.1,12.2,3.7],brd:[4.8,2],bny:[5.6,1.3],sung:[5.9,4.9],ham:[5.4,5.4],hwan:[11,8.1,2.4],gyc:[11,5.7],yang:[9.6,7.6,2],yeo:[8,4.8],jib:[6.9,4.2],jag:[12.2,9.2,2.7],sug:[8.7,4.6],ton:[11.6,9.8,3.2],tpo:[3.2,8.7,-1.9],hwa:[10,5,-5],hwb:[10,5,-5],hwc:[10,5,-5],rt:[5,1.6,-1.5],rts:[5,2.6,-.5],gca:[1.6,3,-1.5],sip:[2.4,2.4],hcj:[4.3,3.2],mun:[6.8,7.8,1.6],mung:[4.3,3],sei:[3,1.4],wol:[2.6,1.3],ga:[6.5,3.6],gb:[6.5,3.6],go:[6.5,3.6],ge:[6.8,3.6],gf:[6.8,3.6],gi:[4.6,3.6],gie:[4.9,3.6],gif:[4.9,3.6],gje:[5,3.6],gjf:[5,3.6],wsu:[5.8,3.6],hg:[6,3.3],hgk:[6,3.3],hge:[6.3,3.3],hgf:[6.3,3.3],hgb:[6.6,3.3],hgo:[4.6,3.3],hg3e:[4.9,3.3],hg3f:[4.9,3.3],hg3b:[5.2,3.3],w10:[5,.5],w5:[2.5,.5],w2:[1.25,.5],pgate:[1.9,1.1],bedk:[7.1,2.4,-2.2],jang:[3.7,2.4]};
export class Cha extends Palace{
  constructor(...a){super(...a);this.file='cha'}
  plan(){const P=[],L=LC,a=(k,x,z,f,y,o)=>{const[q,t]=Q_[f],[u,v]=G.to(x,z);P.push({k,x:u,z:v,r:GR+q,t,y,o,g:[x,z,f]})};
    // the front gate, the walled outer court and the stream
    a('hong',131,-2.5,'E',33.6,'홍화문');a('okc',77,-.6,'E',32.1);a('mjm',59.3,0,'E',L.gate,'명정문');
    a('gje',64.9,-27.5,'S');a('wsu',75.4,-27.5,'S',32.55);a('ga',87.7,-27.5,'S');a('gb',100.6,-27.5,'S');a('ga',113.55,-27.5,'S');a('sip',122.4,-27.5,'S');a('w5',127.3,-27.5,'S');
    a('gjf',67.8,27.5,'N');a('wsu',78.3,27.5,'N',32.55);a('gb',90.6,27.5,'N');a('ga',103.5,27.5,'N');a('gb',116.45,27.5,'N');a('sip',125.3,27.5,'N');a('w2',128.9,27.5,'N');
    // throne court
    a('mye',0,0,'E',L.c,'명정전');for(const s of[1,-1]){a('gi',59.3,s*10.25,'W',L.c);a(s>0?'gif':'gie',59.3,s*19.35,'W',L.c);for(let i=0;i<5;i++){const x=56.6-12.95*(i+.5);a(i===4?(s<0?'ge':'gf'):i===2?'go':i%2?'gb':'ga',x,s*20.5,s<0?'S':'N',L.c)}a('w10',-13.3,s*20.5,'S',34.6);a('w10',-18,s*15.5,'W',L.b);a('w5',-18,s*8,'W',L.b)}
    a('brd',-12.4,0,'S',35.3);a('bny',-18,0,'E',L.b);
    // the king's study, the council hall and its court
    a('sung',-28.5,17.4,'E',L.b,'숭문당');a('mun',-6.8,30.9,'S',L.m,'문정전');a('mung',-6.8,55.5,'S',L.m);a('w10',-16.1,55.5,'S',L.m);a('w10',2.6,55.5,'S',L.m);for(const z of[29.4,39.4,49.4])a('w10',-21,z,'E',L.m);a('w2',-21,55,'E',L.m);a('hg',10,30.6,'W',L.m);a('hgf',10,42.6,'W',L.m);a('w5',7.6,51.1,'E',L.m);a('w2',7.6,54.4,'E',L.m);
    // terrace wall below the reception pavilion
    a('rts',-38.5,0,'E',L.b);for(const z of[-10,-20,10,20])a('rt',-38.5,z,'E',L.b);for(const x of[-23.2,-33.2])a('w10',x,-22.6,'S',L.b);
    a('ham',-47,-17.2,'S',L.h,'함인정');a('hg',-61,-7,'E',L.h);a('hge',-61,-19,'E',L.h);a('w10',-56.1,8,'S',L.h);a('pgate',-49.85,8,'S',L.h);a('w10',-43.6,8,'S',L.h);
    // residence court of king and queen dowager
    a('hwan',-53.2,-56.5,'S',L.r,'환경전');a('gyc',-82.9,-51,'E',L.r2,'경춘전');a('hgf',-87.7,-36,'N',39.2);a('hg',-75.7,-36,'N',39.2);a('hgk',-63.7,-36,'N',38.7);a('hgo',-53.2,-36,'N',L.r);a('hge',-42.7,-36,'N',L.r);
    a('hg',-39.1,-42,'W',L.r);a('hge',-39.1,-54,'W',L.r);a('w5',-38.6,-62.8,'W',L.r);a('w2',-38.6,-66.6,'W',L.r);for(const[x,y]of[[-88.6,39.6],[-78.6,39.6],[-68.6,38.9]])a('w10',x,-68,'S',y);a('pgate',-62.35,-68,'S',L.r);for(const x of[-56.1,-46.1])a('w10',x,-68,'S',L.r);a('w2',-39.8,-68,'S',L.r);for(const z of[-44.2,-54.2,-63.2])a('w10',-93.6,z,'E',L.r2);a('bedk',-89.4,-51,'E',L.r2);
    // upper court: the bare platform of Tongmyeongjeon with its pond, and Yanghwadang
    a('ton',-97.8,-109.4,'S',L.t,'통명전 터');a('tpo',-113,-109,'S',L.t);a('yang',-70.8,-109.8,'S',L.t,'양화당');
    a('hgf',-112,-80,'N',L.t);a('hg',-100,-80,'N',L.t);a('hgo',-89.5,-80,'N',L.t);a('hg',-79,-80,'N',L.t);a('hgk',-67,-80,'N',L.t);a('hg3e',-56.5,-80,'N',L.t);a('hg',-54.4,-86,'W',L.t);a('hgk',-54.4,-98,'W',L.t);a('hge',-54.4,-110,'W',L.t);for(const z of[-88,-98,-108,-118])a('w10',-117.5,z,'E',L.t);
    a('hwa',-103,-121,'S',L.t);a('hwb',-83,-121,'S',L.t);a('hwc',-63,-121,'S',L.t);a('jang',-58.2,-117.6,'S',L.t);
    // Jagyeongjeon on its hill, looking east toward the shrine of the king's father
    a('jag',-99.9,-153.7,'E',L.j,'자경전');const h=44.4;for(const x of[-109.25,-99.25,-89.25])a('w10',x,-133.5,'S',h+.2);a('pgate',-83,-133.5,'S',h);a('w10',-76.75,-133.5,'S',h+.1);a('w5',-69.25,-133.5,'S',h);a('w10',-66.7,-138.4,'E',h+.2);a('w10',-66.7,-147.45,'E',L.j);a('pgate',-66.7,-153.7,'E',L.j);a('w10',-66.7,-159.95,'E',L.j);a('w5',-66.7,-167.4,'E',L.j);for(let i=0;i<5;i++)a('w10',-71.7-i*10,-170,'S',L.j);for(const z of[-138.5,-148.5,-158.5])a('w10',-114.4,z,'E',L.j);a('w5',-114.4,-166,'E',L.j);a('w2',-115.6,-170,'S',L.j);a('w2',-114.4,-169,'E',L.j);
    a('hcj',-104,-183,'S',L.p);
    // the king's reading rooms and the house where the crown prince was born
    a('yeo',-12.7,-105.6,'S',L.y,'영춘헌');a('w10',-18.95,-88,'S',L.y);a('pgate',-12.7,-88,'S',L.y);a('w10',-6.45,-88,'S',L.y);for(const z of[-93,-103,-113])a('w10',-1.5,z,'E',L.y);for(const x of[-6.5,-16.5])a('w10',x,-118,'S',L.y);
    a('jib',-32.5,-111,'S',L.i);a('hg3e',-39.5,-99,'E',L.i);a('hg3f',-25.5,-99,'W',L.i);a('hg3f',-37,-94.5,'N',L.i);a('hg3e',-28,-94.5,'N',L.i);for(const x of[-26.5,-36.5])a('w10',x,-118,'S',L.i);a('jang',-21.6,-113.6,'S',L.y);
    // the crown prince's old house, the observatory, two side gates
    a('sug',-92.2,22.5,'S',L.s,'수강재');a('w10',-98.45,42,'S',L.s);a('pgate',-92.2,42,'S',L.s);a('w10',-85.95,42,'S',L.s);for(const s of[-103.4,-81])for(const z of[37,27,17])a('w10',s,z,'E',L.s);for(const x of[-98.4,-88.4])a('w10',x,12,'S',L.s);a('w2',-82.2,12,'S',L.s);
    a('gca',14,90,'S');P.push({k:'sei',x:456.1,z:243.2,r:this.city.objs.find(o=>o.name==='선인문').r,t:'b',y:35.05,o:'선인문'},{k:'wol',x:497.9,z:-170.9,r:this.city.objs.find(o=>o.name==='월근문').r,t:'w',y:35.8,o:'월근문'});
    // quarters of the palace women and offices: guessed ranges on the sites the city already had, where nothing better known stands
    const F=P.filter(p=>p.g).map(p=>{const e=EXT[p.k]||[6.6,3.6],s=p.g[2]==='E'||p.g[2]==='W';return[p.g[0]+(p.g[2]==='E'?(e[2]||0):p.g[2]==='W'?-(e[2]||0):0),p.g[1]+(p.g[2]==='S'?(e[2]||0):p.g[2]==='N'?-(e[2]||0):0),s?e[1]:e[0],s?e[0]:e[1]]}).concat(YARD.map(([a,b,c,d])=>[(a+c)/2,(b+d)/2,(c-a)/2,(d-b)/2]));
    for(const o of this.city.objs){if(o.name!=='전각(추정)')continue;const[x,z]=LOCAL(o.x,o.z);if(!this.mine(x,z)||'SPC'.includes(cgOf(o.x,o.z,7)||'-'))continue;const big=(o.b?.w||10)>12.5,ew=Math.abs(Math.sin(o.r-GR))>.7,f=ew?(x>-60?'W':'E'):z<-60&&z%2>-1?'N':'S',X=big?6.6:5.2,w=ew?3.4:X,d=ew?X:3.4;if(F.some(q=>Math.abs(q[0]-x)<q[2]+w+2.2&&Math.abs(q[1]-z)<q[3]+d+2.2))continue;F.push([x,z,w,d]);a(big?'hgb':'hg3b',x,z,f)}
    return P}
  mine(x,z){return x>-121&&x<22&&z>-192&&z<104}
  async place(){this.pal=1;await this.build(EXT,'Y_');
    this.pv=[];const pv=(k,x,z,E,R)=>{const[u,v]=at(x,z),S=this.site(u,40,v,GR+(E?PI/2:0),['Y_'+k],null,R,E?'b':'a',{});S.k='pave';S.e=null;S.cr=0;S.near[0].children.forEach(m=>m.castShadow=false);this.pv.push(S)};
    pv('yc',0,0,1,60);for(const k of['yo','yb','yh','yk','yt','yj','ym','yg'])pv(k,0,0,0,190);pv('ye',5,0,0,130);
    // plum trees and a willow by the stream, old trees near the observatory, pines on the hill
    this.trees=[[83.6,17,6,.5,.9],[83.8,-13,6,.7,1],[70.6,17.5,6,.4,1],[70.4,-15.6,6,.6,.9],[84,-21,4,.5,.62],[28,84,2,.6,.9],[34,99,2,.4,.8],[-71.5,-164,0,.5,.7],[-109,-138.5,1,.5,.7],[-57.6,4.2,6,.5,.9],[-31,-103.2,6,.3,.7],[-99.6,38,6,.5,.8]].map(([u,v,t,q,s])=>{const[x,z]=at(u,v);return[x,terrainH(x,z)-.03,z,t,s,q]});
    this.clear(/^명정전 행각$/,at(-20,-50),260)}
  gone(o){const[x,z]=LOCAL(o.x,o.z);return/^(전각\(추정\)|협문)$/.test(o.name||'')&&this.mine(x,z)}
  zone(x,z,e){const[u,v]=LOCAL(x,z);return u>-120-e&&u<9+e&&v>-190-e&&v<62+e||u>8-e&&u<139+e&&v>-33-e&&v<33+e||Math.hypot(u-14,v-88)<16+e}
  inside(x,z){return this.on&&this.zone(x,z,0)}
  bare(x,z){if(!this.zone(x,z,3))return false;const[u,v]=LOCAL(x,z);for(const[a,b,c,d]of YARD)if(u>a-.6&&u<c+.6&&v>b-.6&&v<d+.6&&!(Math.abs(u-76.9)<5.3&&Math.abs(v)<24))return true;
    for(const S of this.sites||[]){if(!S.e)continue;const px=x-S.x,pz=z-S.z;if(Math.abs(px)+Math.abs(pz)>30)continue;const m=/^w\d/.test(S.k)?.5:1.3;if(Math.abs(px*S.c-pz*S.sn)<S.e[0]+m&&Math.abs(px*S.sn+pz*S.c-(S.e[2]||0))<S.e[1]+m)return true}return false}
  garden(x,z){const[u,v]=LOCAL(x,z);if(u<-122||u>140||v<-192||v>105)return 0;return this.bare(x,z)?2:u<-46&&v<-122?1:0}
  trees=[]
  set(v){super.set(v);openings('cha',v);this.flora?.addGarden(this,v)}
  near(p){const[x,z]=at(0,-40);return Math.max(0,Math.hypot(p.x-x,p.z-z)-150)}
  nr(S,N){return/^(w\d|pg|ja|rt|gca)/.test(S.k)?N*.65:/^(hong|mye|jag)$/.test(S.k)?N*1.3:N}
  at(x,z){return at(x,z)}
  stand(F){let n=3;const c=(k,x,z,yaw,dy)=>{const[a,b]=at(x,z);F.A.push([k,a,null,b,GR+yaw,(++n*.6180339)%1,this,dy])};
    const E=PI/2,red={a:ROBE.red,g:0,k:'officialR'},blue={a:ROBE.blue,g:1,k:'officialB'},green={a:ROBE.green,g:1,k:'officialB'},maid={a:JADE,b:NAVY,k:'courtlady'},serv={a:[.95,.95,.92],b:[.11,.26,.55],k:'musuri'};
    for(const s of[-1,1]){c('guard',138.4,-2.5+s*3.1,E);c('guard',67.2,s*2.6,E);c('guard',-6.8+s*1.9,58.6,0)}
    c('official',88.5,-6.2,-.4,red);c('official',87.9,-4.9,2.7,blue);c('eunuch',14.6,-4.4,E);c('eunuch',14.6,4.4,E);c('eunuch',1.4,-3.4,1.2);c('official',33,8.6,2.2,green);c('official',34,7.7,-.9,blue);
    c('eunuch',-21.8,20.4,E+.3);c('official',-27.4,16.6,-E-.4,green);c('official',-48.1,-16.1,PI-.5,red);c('official',-45.6,-15.8,PI+.5,blue);c('eunuch',-49.4,-8.6,.3);c('official',-41.2,-7.6,-2.6,green);
    c('eunuch',-51.1,-45.6,.1);c('lady',-55.4,-44.6,1.1,maid);c('lady',-54.5,-44.1,-1.9,maid);c('lady',-74.8,-49.2,1.4,maid);c('lady',-73.8,-53.6,-1.3,serv);
    c('lady',-108.2,-101.8,-1.3,maid);c('lady',-108.3,-100.6,-1.8,maid);c('lady',-68.4,-98.6,.4,maid);c('eunuch',-73.6,-98.2,0);
    c('lady',-85.6,-151.4,1.4,maid);c('lady',-85.2,-156.4,1.7,maid);c('lady',-84.2,-157.1,-1.2,serv);c('eunuch',-81.3,-137.4,2.8);
    c('eunuch',-10.3,-98.9,0);c('official',-14.6,-97.4,PI-.2,red);c('official',-13.2,-96.8,PI+.2,blue);c('lady',-33.6,-103.6,.3,maid);
    c('eunuch',-90.4,30.6,.2);c('official',18.2,92.2,-2.4,blue);c('eunuch',18.6,88.4,-1.1);
    const w=(k,p,t,dy)=>F.walker(this,k,p.map(q=>at(...q)),t,{dy});
    const a=[[122,7],[87,7],[87,9.5],[122,9.5]];w('officialw',a,.1,green);w('eunuch',a,.6);w('porter',[[118,-16],[88,-16],[88,-18.5],[118,-18.5]],.3);
    const b=[[-73,-39.6],[-45,-39.6],[-45,-42],[-73,-42]];w('woman',b,.2,serv);w('eunuch',b,.7);const d=[[-86,-85],[-60,-85],[-60,-95.5],[-86,-95.5]];w('woman',d,.1,serv);w('woman',d,.13,serv);w('officialw',[[50,4.6],[18,4.6],[18,7],[50,7]],.4,red);
    w('woman',[[-80,-139],[-80,-164],[-77,-164],[-77,-139]],.5,serv)}
}
