import {Jongno} from './jong.js';
import {Palace} from './palace.js';
import {Nae} from './nae.js';
import {Won} from './won.js';
import {Cha} from './cha.js';
import {Jmy} from './jmy.js';
import {Gbg} from './gbg.js';
import {Yuk} from './yuk.js';
import {Sun} from './sun.js';
import {Heu} from './heu.js';
import {Gae} from './gae.js';
import {Sgk} from './sgk.js';
import {Ghg} from './ghg.js';
import {Buk} from './buk.js';
import {Jun} from './jun.js';
import {Gwa} from './gwa.js';
import {Don} from './don.js';
import {Dna} from './dna.js';
import {Nac} from './nac.js';
import {Seo} from './seo.js';
import {Nob} from './nob.js';
import {Oeg} from './oeg.js';
import {Han} from './han.js';
import {Wro} from './wro.js';
import {Jah} from './jah.js';
import {Tem} from './tem.js';
import {Cug} from './cug.js';
import {Utd} from './utd.js';
import {Nor} from './nor.js';
import {Sal} from './sal.js';
import {Sro} from './sro.js';
import {Upr} from './upr.js';import {Lwr} from './lwr.js';import {Nea} from './nea.js';import {Mpo} from './mpo.js';import {Boj} from './boj.js';
import {Cgk} from './cgk.js';
import {Saj} from './saj.js';
import {Wal} from './wal.js';
import {Hou} from './hou.js';
import {Streets} from './str.js';
import {Folk} from './folk.js';
import {unpack} from './core.js';
// the rebuilt places, the people who belong to them, and what they share
export class Rebuilt{
  constructor(scene,city,land,sky){Object.assign(this,{s:scene,city,sky,folk:null,fp:null});this.jong=new Jongno(scene,city,land,sky,this);this.pal=new Palace(scene,city,land,sky,this);this.nae=new Nae(scene,city,land,sky,this);this.won=new Won(scene,city,land,sky,this);this.cha=new Cha(scene,city,land,sky,this);this.jmy=new Jmy(scene,city,land,sky,this);this.gbg=new Gbg(scene,city,land,sky,this);this.yuk=new Yuk(scene,city,land,sky,this);this.sun=new Sun(scene,city,land,sky,this);this.heu=new Heu(scene,city,land,sky,this);this.gae=new Gae(scene,city,land,sky,this);this.sgk=new Sgk(scene,city,land,sky,this);this.ghg=new Ghg(scene,city,land,sky,this);this.buk=new Buk(scene,city,land,sky,this);this.jun=new Jun(scene,city,land,sky,this);this.gwa=new Gwa(scene,city,land,sky,this);this.don=new Don(scene,city,land,sky,this);this.dna=new Dna(scene,city,land,sky,this);this.nac=new Nac(scene,city,land,sky,this);this.seo=new Seo(scene,city,land,sky,this);this.nob=new Nob(scene,city,land,sky,this);this.oes=new Oeg(scene,city,land,sky,this);this.han=new Han(scene,city,land,sky,this);this.wro=new Wro(scene,city,land,sky,this);this.jah=new Jah(scene,city,land,sky,this);this.tem=new Tem(scene,city,land,sky,this);this.cug=new Cug(scene,city,land,sky,this);this.utd=new Utd(scene,city,land,sky,this);this.nor=new Nor(scene,city,land,sky,this);this.sal=new Sal(scene,city,land,sky,this);this.cgk=new Cgk(scene,city,land,sky,this);this.sro=new Sro(scene,city,land,sky,this);this.upr=new Upr(scene,city,land,sky,this);this.lwr=new Lwr(scene,city,land,sky,this);this.nea=new Nea(scene,city,land,sky,this);this.mpo=new Mpo(scene,city,land,sky,this);this.boj=new Boj(scene,city,land,sky,this);this.saj=new Saj(scene,city,land,sky,this);this.wal=new Wal(scene,city,land,sky,this);this.hou=new Hou(scene,city,land,sky,this);this.str=new Streets(scene,city,this);city.str=this.str;this.list=[this.jong,this.pal,this.nae,this.won,this.cha,this.jmy,this.gbg,this.yuk,this.sun,this.heu,this.gae,this.sgk,this.ghg,this.buk,this.jun,this.gwa,this.don,this.dna,this.nac,this.seo,this.nob,this.oes,this.han,this.wro,this.jah,this.tem,this.cug,this.utd,this.nor,this.sal,this.cgk,this.sro,this.upr,this.lwr,this.nea,this.mpo,this.boj,this.saj,this.wal,this.hou]}
  get on(){return this.list.some(a=>a.on)}
  people(step){return this.fp||(this.fp=(async()=>{const raw=await unpack('folk');step(.7);const f=new Folk(this.s,this);await f.init(raw,()=>{});step(.3);this.folk=f})().catch(e=>{this.fp=null;throw e}))}
  court(){return this.cp||(this.cp=unpack('pfolk').then(r=>this.folk.init(r,()=>{})).catch(e=>{this.cp=null;throw e}))}
  walkers(){return this.wp||(this.wp=this.people(()=>{}).then(()=>unpack('sfolk')).then(r=>this.folk.init(r,()=>{})).catch(e=>{this.wp=null;throw e}))}
  // guards of the tribunal, judges, prisoners, women physicians
  guards(){return this.gp||(this.gp=this.people(()=>{}).then(()=>unpack('jfolk')).then(r=>this.folk.init(r,()=>{})).catch(e=>{this.gp=null;throw e}))}
  // monks, novices and nuns
  monks(){return this.mp||(this.mp=this.people(()=>{}).then(()=>unpack('tfolk')).then(r=>this.folk.init(r,()=>{})).catch(e=>{this.mp=null;throw e}))}
  props(){this.city.props=this.list.flatMap(a=>a.props||[])}
  inside(x,z){return this.list.some(a=>a.inside(x,z))}
  // the older places, without the ordinary streets between them
  among(x,z){return this.list.some(a=>a!==this.hou&&a.inside(x,z))}
  light(x,z,L){const a=this.list.find(a=>a.inside(x,z));if(a)return a.light(x,z,L);L.fill(0);L[0]=1;return L}
  mask(x,z){return this.pal.on&&this.pal.bare(x,z)||this.nae.on&&this.nae.bare(x,z)||this.won.on&&this.won.bare(x,z)||this.cha.on&&this.cha.bare(x,z)||this.jmy.on&&this.jmy.bare(x,z)||this.gbg.on&&this.gbg.bare(x,z)||this.yuk.on&&this.yuk.bare(x,z)||this.sun.on&&this.sun.bare(x,z)||this.heu.on&&this.heu.bare(x,z)||this.gae.on&&this.gae.bare(x,z)||this.sgk.on&&this.sgk.bare(x,z)||this.ghg.on&&this.ghg.bare(x,z)||this.buk.on&&this.buk.bare(x,z)||this.jun.on&&this.jun.bare(x,z)||this.gwa.on&&this.gwa.bare(x,z)||this.don.on&&this.don.bare(x,z)||this.dna.on&&this.dna.bare(x,z)||this.nac.on&&this.nac.bare(x,z)||this.seo.on&&this.seo.bare(x,z)||this.nob.on&&this.nob.bare(x,z)||this.oes.on&&this.oes.bare(x,z)||this.han.on&&this.han.bare(x,z)||this.wro.on&&this.wro.bare(x,z)||this.jah.on&&this.jah.bare(x,z)||this.tem.on&&this.tem.bare(x,z)||this.cug.on&&this.cug.bare(x,z)||this.utd.on&&this.utd.bare(x,z)||this.nor.on&&this.nor.bare(x,z)||this.sal.on&&this.sal.bare(x,z)||this.cgk.on&&this.cgk.bare(x,z)||this.sro.on&&this.sro.bare(x,z)||this.upr.on&&this.upr.bare(x,z)||this.lwr.on&&this.lwr.bare(x,z)||this.nea.on&&this.nea.bare(x,z)||this.mpo.on&&this.mpo.bare(x,z)||this.boj.on&&this.boj.bare(x,z)||this.saj.on&&this.saj.bare(x,z)||this.wal.on&&this.wal.bare(x,z)}
  update(cam){if(this.on)Jongno.sun(this.sky);for(const a of this.list)a.update(cam);const q=this.str;if(this.hou.on&&!q.ready&&!q.busy&&performance.now()>(q.bad||0))q.load();q.update(cam)}
}
