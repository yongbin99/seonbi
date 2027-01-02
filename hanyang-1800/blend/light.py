import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Light for every vertex: sky, bounced sun at five hours, lamps. Rays are traced once (Embree), then bounces are solved from the stored hits.
# python3 light.py outprefix "partA+partB[+ctx]" "tag:yaw,tag:yaw" [rays]      writes b/<part>@<tag>.L.npy for parts, ctx names after '/' are only occluders
import sys,time,numpy as np,math,os;sys.path.insert(0,ROOT+'/blend')
from multiprocessing import Pool
import numba as nb
B=WORK+'/b/';HOURS=[7,9.5,12,14.5,17]
def sun(h):
    ha=(h-12.1)*math.pi/12;la=37.57*math.pi/180;de=23.2*math.pi/180;sy=math.sin(la)*math.sin(de)+math.cos(la)*math.cos(de)*math.cos(ha);v=np.array([-math.cos(de)*math.sin(ha),sy,-(math.cos(la)*math.sin(de)-math.sin(la)*math.cos(de)*math.cos(ha))]);return v/np.linalg.norm(v)
def scene(P,T):
    from embreex import rtcore_scene as r;from embreex.mesh_construction import TriangleMesh
    s=r.EmbreeScene();TriangleMesh(s,P.astype('f4'),T.astype('i4'));return s
_G={}
def init(P,T,O,N,NR):_G.update(s=scene(P,T),O=O,N=N,NR=NR)
def basis(n):
    a=np.where(np.abs(n[:,:1])>.8,[[0,1.,0]],[[1.,0,0]]);t=np.cross(a,n);t/=np.linalg.norm(t,axis=1,keepdims=True);return t,np.cross(n,t)
def trace(ab):
    a,b=ab;O,N,NR=_G['O'][a:b],_G['N'][a:b],_G['NR'];k=b-a;rg=np.random.default_rng(a);i=np.arange(NR);u1=(i+.5)/NR;ph=i*2.399963;rot=rg.random((k,1))*6.2832;j=rg.random((k,1))/NR;r=np.sqrt(np.clip(u1[None]+j-.5/NR,0,1));z=np.sqrt(np.maximum(0,1-r*r));t,c=basis(N);x=r*np.cos(ph[None]+rot);y=r*np.sin(ph[None]+rot);D=(t[:,None]*x[...,None]+c[:,None]*y[...,None]+N[:,None]*z[...,None]).reshape(-1,3).astype('f4');q=_G['s'].run(np.repeat(O,NR,0).astype('f4'),D,output=1);g=q['primID'].astype(np.int32);bk=(q['Ng']*D).sum(1)>0;g=np.where((g>=0),g*2+bk,-1).astype(np.int32)
    return g.reshape(k,NR),q['u'].reshape(k,NR).astype(np.float16),q['v'].reshape(k,NR).astype(np.float16),(D[:,1].reshape(k,NR)>0)
def shadow(a):
    o,d,far=a;h=np.empty(len(o),bool);q=_G['s'].run(o.astype('f4'),d.astype('f4'),output=1);return ~((q['primID']>=0)&(q['tfar']<far))
@nb.njit(parallel=True,fastmath=True)
def gather(H,U,V,up,T,R,I0,out,flip):
    n,k=H.shape;C=R.shape[1]
    for i in nb.prange(n):
        a=np.zeros(C)
        for j in range(k):
            h=H[i,j]
            if h<0:continue
            t=T[h>>1];
            if (h&1)!=flip:continue
            u=U[i,j];v=V[i,j];w=1-u-v
            for c in range(C):a[c]+=w*R[t[0],c]+u*R[t[1],c]+v*R[t[2],c]
        for c in range(C):out[i,c]=I0[i,c]+a[c]/k
def boxes(L):
    P=[];T=[]
    for x0,y0,z0,x1,y1,z1 in L:
        k=len(P);P+=[[x,y,z] for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];T+=[[k+a for a in f] for f in((0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3))]
    return np.array(P,float),np.array(T)
LA=np.load(ROOT+'/blend/layalb.npy')
def albedo(c):
    a=c[:,:3].astype(float).copy();l=c[:,3].astype(int);k=l<16;a[k]*=LA[l[k]];a[~k]*=.45;return np.clip(a,.01,.90)
def smooth(L,p,n,t,it=2):
    e=np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]];e=e[(n[e[:,0]]*n[e[:,1]]).sum(1)>.9];w=np.exp(-np.linalg.norm(p[e[:,0]]-p[e[:,1]],axis=1)/.2)
    for _ in range(it):
        A=L.copy();W=np.ones(len(L))
        for a,b in((0,1),(1,0)):
            for c in range(L.shape[1]):A[:,c]+=np.bincount(e[:,a],w*L[e[:,b],c],len(L))
            W+=np.bincount(e[:,a],w,len(L))
        L=A/W[:,None]
    return L
def holed(t,gp,nm): # the ground is open over water
    f=dict(bup=lambda x,z:(abs(x)<17.2)&(abs(z)<14.7),aep=lambda x,z:(abs(x)<15.5)&(abs(z)<11.7),wsp=lambda x,z:(abs(x)<6.6)&(abs(z)<8.2),npp=lambda x,z:(abs(x)<3.5)&(abs(z)<3.5),sqp=lambda x,z:(abs(x)<4.5)&(abs(z)<4.5),sq2=lambda x,z:(abs(x)<5)&(abs(z)<4.5),rnp=lambda x,z:x*x+z*z<30,hmp=lambda x,z:(x*x+z*z<25)&(z<0),buy=lambda x,z:(z<-1.4),ary=lambda x,z:z>.4,jon=lambda x,z:z<-2.8,oam=lambda x,z:(x>.6)&(x<3.4)&(z>1.7)&(z<5.3),brg=lambda x,z:abs(z)<1.4).get(nm[2:].rstrip('1') if nm[:2]=='R_' else '') or dict(tpo=lambda x,z:(abs(x)<2.6)&(abs(z)<6.4),okc=lambda x,z:abs(z)<2.6,wsu=lambda x,z:abs(x)<2.6).get(nm[2:].rstrip('1') if nm[:2]=='Y_' else '') or dict(gcg=lambda x,z:abs(z)<2.6,jlp=lambda x,z:(abs(x)<4.2)&(abs(z)<4.5),jjp=lambda x,z:(abs(x)<2.4)&(abs(z)<2.2),cul=lambda x,z:abs(x)<1.3).get(nm[2:].rstrip('1') if nm[:2]=='W_' else '') or dict(pa=lambda x,z:(abs(x)<6.8)&(abs(z)<5.1),pb=lambda x,z:(abs(x)<7.8)&(abs(z)<6.6),pc=lambda x,z:(abs(x)<4.6)&(abs(z)<3.9)).get(nm[2:].rstrip('1') if nm[:2]=='Z_' else '') or dict(pnd=lambda x,z:(abs(x)<62.9)&(abs(z)<55.9),twr=lambda x,z:(abs(x)<29.2)&(abs(z)<45),egr=lambda x,z:abs(x)<99,rod=lambda x,z:z>.6,yjg=lambda x,z:abs(z)<4.8,**{k:(lambda x,z:(z>0)&(z<9.6)) for k in('rva','rvb','rvc','rvd')}).get(nm[2:].rstrip('1') if nm[:2]=='X_' else '') or dict(pdq=lambda x,z:(abs(x)<6.4)&(abs(z)<5.9),dji=lambda x,z:z>1.9,drn=lambda x,z:abs(z)<.3).get(nm[2:].rstrip('1') if nm[:2]=='U_' else '') or dict(pnl=lambda x,z:(abs(x)<21.9)&(abs(z)<14.9)).get(nm[2:].rstrip('1') if nm[:2]=='N_' else '') or dict(pna=lambda x,z:(abs(x)<10.9)&(abs(z)<10.9),pnb=lambda x,z:(abs(x)<5.9)&(abs(z)<3.9),dyj=lambda x,z:x>.6).get(nm[3:].rstrip('1') if nm[:3]=='Cg_' else '')
    if not f:return t
    c=gp[t].mean(1);return t[~f(c[:,0],c[:,2])]
HALF=[('Cg_gbj',18),('Cg_swj',17),('Cg_pna',15),('Cg_b',4),('O_ggd',16),('O_ych',15),('O_cmd',12),('O_bbh',13),('O_ocd',11),('O_jeh',12),('O_sgh',10),('O_mrh',10),('O_ggk',10),('O_dna',14),('O_nca',11),('O_dgb',11),('O_pnd',11),('O_sta',7),('O_stb',7),('O_tar',7),('O_fod',7),('O_wep',7),('O_can',7),('O_arc',7),('O_pil',7),('O_slp',7),('O_hrb',7),('O_hdo',5),('O_tgt',8),('O_rel',6),('O_crn',4),('O_bgd',5),('O_hbd',6),('O_boi',5),('O_flg',4),('O_arm',6),('O_gto',6),('O_gta',8),('O_wel',4),('O_ogg',4),('O_w10',7),('O_rf',5),('O_gw',5),('O_b',4),('O_r',7),('O_w',5),('K_hdg',18),('K_mgm',7),('K_jmn',6),('K_yjg',6),('K_bgd',5),('K_chu',6),('K_pnd',8),('K_rws',16),('K_cl',7),('K_jof',8),('K_sto',13),('K_cln',13),('K_sch',9),('K_boi',5),('K_hbd',6),('K_prh',13),('K_ins',11),('K_nca',11),('K_dna',14),('K_awn',9),('K_orc',9),('K_geg',4),('K_isr',10),('K_anl',14),('K_yak',8),('K_yk',7),('K_pgd',6),('K_ptp',6),('K_stl',5),('K_rf',5),('K_r',7),('K_h',7),('K_m',7),('K_smg',7),('K_w10',7),('K_wod',5),('K_w',4),('K_gto',5),('K_fra',8),('K_drh',6),('K_plt',5),('K_',5),('D_dni',16),('D_sou',14),('D_hyh',15),('D_gwh',14),('D_chu',14),('D_sjg',11),('D_hji',13),('D_ogd',17),('D_bs',6),('D_st',12),('D_gdh',7),('D_h',7),('D_sye',5),('D_w',4),('D_',5),('J_al',8),('J_hsc',7),('J_hs',5),('J_wst',11),('J_est',7),('J_opn',11),('J_sns',9),('J_ahc',11),('J_jce',9),('J_bjs',8),('J_agc',11),('J_agg',10),('J_cjg',10),('J_jsc',13),('J_jgi',9),('J_jmg',9),('J_jgu',7),('J_jsj',9),('J_sbb',9),('J_mng',11),('J_yeg',5),('J_jng',6),('J_rf',5),('J_r',7),('J_w10',7),('J_v10',7),('J_wod',5),('J_w',4),('J_v',4),('J_',5),('B_srm',12),('B_anm',17),('B_anl',14),('B_srs',9),('B_byd',9),('B_sdg',8),('B_bbk',9),('B_gsh',10),('B_hsm',10),('B_brk',8),('B_gcd',9),('B_bsp',8),('B_hwg',10),('B_hct',7),('B_hcs',6),('B_rf',5),('B_r',7),('B_smg',7),('B_hgt',6),('B_hit',8),('B_w10',7),('B_wod',5),('B_w',4),('B_fnc',4),('B_hym',4),('B_',5),('W_sjj',22),('W_sam',11),('W_hhm',12),('W_sjm',11),('W_gmm',10),('W_gcg',8),('W_jhg',9),('W_sml',9),('W_yct',7),('W_jj',10),('W_trj',12),('W_hsj',16),('W_ybj',15),('W_hjd',13),('W_jgd',15),('W_gmj',19),('W_ybr',7),('W_bed',9),('W_g',8),('W_h',8),('W_w10',7),('W_rs',7),('S_dsj',21),('S_mru',20),('S_mrd',19),('S_dor',26),('S_din',16),('S_kit',10),('S_jgg',9),('S_yig',7),('S_jrc',11),('S_hgc',11),('S_hgw',9),('S_srr',6),('S_srb',11),('S_yh',6),('S_jsc',12),('S_jgi',9),('S_sbb',9),('S_bcd',12),('S_sid',8),('S_mpb',6),('S_smg',11),('S_dsm',8),('S_w10',7),('S_bsg',6),('S_wel',4),('S_',5),('G_gwt',10),('G_sup',15),('G_brc',15),('G_brb',11),('G_bra',8),('G_gau',2),('G_ems',4),('G_em',4),('G_gb',5),('G_pb',7),('G_rf',5),('G_',5),('E_gat',40),('E_stp',12),('E_wk',4),('E_chi',11),('E_oga',19),('E_iga',12),('E_tor',3),('E_hns',3),('E_h',7),('E_st',4),('E_gdh',7),('E_tg',7),('E_smi',7),('E_vga',8),('E_rf',5),('E_wel',4),('E_rai',5),('E_',5),('N_gat',19),('N_stp',13),('N_wk',4),('N_hns',3),('N_h',7),('N_st',4),('N_gdh',7),('N_pnl',25),('N_rf',5),('N_r',7),('N_wel',4),('N_',5),('U_rf',5),('U_r',7),('U_gta',8),('U_n',4),('U_dna',14),('U_dnb',14),('U_nca',11),('U_ncb',9),('U_dji',8),('U_pdq',11),('U_ysg',8),('U_plt',6),('U_drn',7),('U_brs',5),('U_hit',8),('U_wla',7),('U_wlb',4),('U_tim',7),('U_arm',7),('U_scr',4),('U_ogg',4),('U_wel',4),('U_',6),('X_pnd',66),('X_twr',31),('X_ter',35),('X_gwh',27),('X_gcm',10),('X_w',7),('X_smd',5),('X_cr',7),('X_gjm',12),('X_pla',13),('X_plb',19),('X_yjg',9),('X_rv',6),('X_gan',13),('X_iyd',6),('X_st',5),('X_chd',5),('X_wjs',11),('X_sgg',9),('X_rwl',4),('X_ogg',4),('X_jar',5),('X_gwa',7),('X_gwb',4),('X_fen',5),('X_vg',7),('X_rb',7),('X_rod',5),('X_tgt',4),('X_',8),('Z_vm',13),('Z_wo',14),('Z_wx',14),('Z_gsd',16),('Z_jsc',12),('Z_hdc',15),('Z_mg',11),('Z_pa',12),('Z_pb',12),('Z_pc',8),('Z_ajs',11),('Z_agc',11),('Z_w5',4),('Z_w2',4),('Z_l5',4),('Z_w10',7),('Z_l10',7),('Z_el',7),('Z_eu',7),('Z_sl',7),('Z_su',7),('Z_og',5),('Z_hma',3),('Z_ssw',4),('Z_cmd',5),('Z_well',5),('Z_',10),('Y_mye',22),('Y_hong',14),('Y_mjm',13),('Y_ham',11),('Y_sung',11),('Y_hwan',17),('Y_gyc',17),('Y_yang',16),('Y_yeo',13),('Y_jib',12),('Y_jag',18),('Y_sug',13),('Y_ton',18),('Y_tpo',12),('Y_hw',13),('Y_rt',8),('Y_gca',8),('Y_hcj',9),('Y_mung',9),('Y_mun',14),('R_juh',14),('R_buy',11),('R_yhd',11),('R_seo',16),('R_ter',20),('R_eos',14),('R_bup',21),('R_aep',19),('R_wsp',12),('R_eoh',11),('R_bul',9),('R_oam',8),('R_bte',11),('R_pdy',8),('R_gae',9),('R_yeg',8),('R_chg',9),('R_',8),('Q_hui',14),('Q_dae',22),('Q_jing',15),('Q_seong',18),('Q_jip',16),('Q_jung',18),('Q_gwan',13),('P_inj1',26),('P_injm',14),('P_inj',26),('P_don',18),('P_jin',13),('P_suk',13),('P_seonm',10),('P_seon',15)];FMAX=dict(B_srm=1.66,S_dsj=1.3,S_mrd=1.34,S_jgg=1.2,N_gat=.5,U_dna=1.3,U_dnb=1.3,X_ter=3.0,X_twr=1.12,X_gwh=6.3,X_gcm=5.1,X_gan=4.4,X_iyd=1.8,Z_el=1.2,Z_sl=1.2,Y_mye=1.7,Y_mjm=1.6,Y_sung=1.4,Y_ham=1.42,Y_hwan=1.25,Y_gyc=1.5,Y_yang=1.2,Y_jag=1.35,Y_ton=1.2,Y_hwa=3.45,Y_hwb=3.45,Y_hwc=3.45,Y_rt=1.95,Y_rts=1.95,Y_gca=2.25,Y_sip=1.4,R_ter=4.1,R_yhd=1.55,R_tae=1.35,R_nhj=1.1,R_che=1.15,R_bte=1.7,R_yeg=.5,P_inj=2.6,Q_hui=2.0,Q_dae=1.3,Q_jung=1.4,Q_gwan=1.12)
CORR={'P_'+n:v for n,v in [(k,(12.95,5.5,3.65)) for k in('cor','corw','core','corf','corg','corh')]+[(k,(11.6,5.5,3.65)) for k in('cork','corke','corkf')]+[('cor2',(5.8,5.5,3.65)),('cors',(10.4,3.4,3.15)),('corsa',(13.,3.4,3.15)),('corsb',(13.,3.4,3.15)),('corsg',(8.6,3.4,3.15)),('corsh',(10.4,3.4,3.15))]}
CORR.update({'Q_'+k:(12.,4.8,3.41) for k in('hg','hgk','hge','hgf')});CORR.update({'Q_'+k:(9.,4.8,3.41) for k in('hgs','hgo','hg3e','hg3f')});CORR.update({'Y_'+k:(12.95,5.5,3.65) for k in('ga','gb','go','ge','gf')});CORR.update({'Y_'+k:(9.1,5.5,3.65) for k in('gi','gie','gif')});CORR.update({'Y_'+k:(9.4,5.5,3.65) for k in('gje','gjf')});CORR['Y_wsu']=(11.6,5.5,3.65);CORR.update({'W_'+k:(12.95,5.5,3.65) for k in('ga','gb','go','ge','gf')});CORR.update({'Y_'+k:(12.,4.8,3.41) for k in('hg','hgk','hge','hgf')});CORR.update({'Y_'+k:(9.,4.8,3.41) for k in('hgo','hg3e','hg3f')});END0=('ge','gie','gje','core','corke','corsb','corsg','hge','hg3e');END1=('gf','gif','gjf','corf','corkf','corsa','corsh','hgf','hg3f')
WET=('S_bsg','G_gwt','G_sup','G_bra','G_brb','G_brc','G_gau','G_ema','G_emb','G_emc','G_ems') # y=0 is the top of the bank, the ground in the solver is the bed of the stream
LIFT={**{k:7.6 for k in('D_wta','D_wtb','D_wsa','D_wsb','D_wja','D_wjb','D_wma','D_wmb','D_wpa','D_wpb','D_wph')},'D_sta':5.8,'D_stb':5.2,**{k:3.12 for k in WET},'S_stp':1.9,'Bj_ws':1.95,'J_wst':3.62,'J_est':1.52,'E_wk':8.2,'E_stp':6.6,'E_chi':8.2,'N_wk':8.2,'N_stp':7.05,'Nb_t':2.4,'Nb_t5':2.4,'Nb_t2':2.4,'Nb_t1':2.4,'Nb_ts':2.4,'Ut_ta':2.4,'Ut_tb':2.4,'Ut_tc':2.4,'Ut_t':2.4,'No_ld':2.6,'Sg_sg':4.6} # built downwards from the top of the city wall
def main():
    parts,occ=(sys.argv[1].split('/')+[''])[:2];parts=parts.split('+');tags=[t.split(':') for t in sys.argv[2].split(',')];NR=int(sys.argv[3]) if len(sys.argv)>3 else 96;t0=time.time()
    P=[];N=[];T=[];A=[];Y=[];lam=[];rng=[];k=0
    for q in parts:d=np.load(B+q+'.npz');n=len(d['p']);P.append(d['p']+np.float32([0,LIFT.get(q[:5].rstrip('1abc') if q[:4] in('N_wk','E_wk') else q[:5],0),0]));N.append(d['n']);T.append(d['t']+k);A.append(albedo(d['c']));Y.append(np.floor(d['c'][:,3])==8);lam.append(d['lamps']);rng.append((q,k,k+n));k+=n
    h_=next((v for a_,v in HALF if parts[0].startswith(a_)),12);ng=4*h_+1;c_=h_+np.array([1,2.5,5,8,13,20,33.]);g=np.r_[-c_[::-1],np.arange(-h_,h_+.1,.5),c_];X,Z=np.meshgrid(g,g,indexing='ij');gp=np.stack([X,0*X,Z],-1).reshape(-1,3);i=(np.arange(len(g)-1)[:,None]*len(g)+np.arange(len(g)-1)).ravel();q_=len(g);gk=k;P.append(gp);N.append(np.tile([0,1.,0],(len(gp),1)));T.append(holed(np.r_[np.c_[i,i+1,i+q_+1],np.c_[i,i+q_+1,i+q_]],gp,parts[0])+k);A.append(np.tile([.40,.30,.19],(len(gp),1)));Y.append(np.zeros(len(gp),bool));k+=len(gp)
    qk=k;qi=np.zeros(0,int)
    if parts[0][:2] in('P_','Q_','R_','Y_','Z_','X_','U_','N_','E_','G_','S_','W_','B_','J_','D_','K_'): # extra measuring points on every floor above the ground
        up=LIFT[parts[0][:5]] if parts[0][:5] in WET else 0;fl=np.load(B+parts[0]+'.npz')['fl'] if up or parts[0][:5].rstrip('1abc') not in LIFT else [];hy=np.zeros(len(gp))
        for x0,z0,x1,z1,y in fl:
            if y<=FMAX.get(parts[0].rstrip('1'),1.05)+.02:s=(gp[:,0]>=x0-.01)&(gp[:,0]<=x1+.01)&(gp[:,2]>=z0-.01)&(gp[:,2]<=z1+.01);hy[s]=np.maximum(hy[s],y+up)
        qi=np.nonzero(hy>.06)[0];qp=gp[qi].copy();qp[:,1]=hy[qi]+.03;P.append(qp);N.append(np.tile([0,1.,0],(len(qp),1)));T.append(np.zeros((0,3),int));A.append(np.tile([.3,.25,.2],(len(qp),1)));Y.append(np.zeros(len(qp),bool));k+=len(qp)
    if occ=='cor' and parts[0][:2]=='Z_': # the rest of a long hall or terrace on either side
        k_=parts[0][2:].rstrip('1') if parts[0][2:4] not in('el','sl','eu','su') else parts[0][2:4];sd=dict(ha=(1,),vw=(1,),he=(-1,),ve=(-1,)).get(k_,(-1,1));bx=[]
        if k_ in('el','sl','eu','su'):L_,h0=(8.6,1.15) if k_[1]=='l' else (8.2,.9);bx=[(min(s*L_/2,s*22),0,-3,max(s*L_/2,s*22),h0,0) for s in sd]
        else:
            L_,F_,zf_,zn_,yc_,b_=(11.4,6.2,2.9,-2.4,4.4,.6) if k_[0]=='h' else (14.4,4.7,2.,-1.75,3.55,.5) if k_=='vm' else (13.2,5.5,2.5,-2.1,4.2,.6)
            for s in sd:lo,hi=min(s*L_/2,s*24),max(s*L_/2,s*24);bx+=[(lo,yc_+.9,-F_-1.7,hi,yc_+1.9,F_+1.7),(lo,0,-F_-.1,hi,yc_+.9,-F_+.1),(lo,b_,zf_-.08,hi,yc_+.9,zf_+.08),(lo,b_,zn_-.06,hi,yc_+.9,zn_),(lo,0,-F_,hi,b_-.02,F_+1.3)]
        bp,bt=boxes(bx);P.append(bp);N.append(np.tile([0,1.,0],(len(bp),1)));T.append(bt+k);A.append(np.tile([.20,.13,.10],(len(bp),1)));Y.append(np.zeros(len(bp),bool));k+=len(bp);occ=''
    if occ=='cor':L_,D_,h0=CORR[parts[0].rstrip('1')];bx=[b for s in((-1,) if parts[0].rstrip('1')[2:] in END0 else (1,) if parts[0].rstrip('1')[2:] in END1 else (-1,1)) for b in((min(s*L_/2,s*24),h0+.3,-D_/2-1,max(s*L_/2,s*24),h0+1.3,D_/2+1),(min(s*L_/2,s*24),0,-D_/2-.1,max(s*L_/2,s*24),h0+.3,-D_/2+.1),(min(s*L_/2,s*24),0,-.2,max(s*L_/2,s*24),h0+.3,0) if D_>4 else (min(s*L_/2,s*24),0,-D_/2,max(s*L_/2,s*24),.4,D_/2+.7))];bp,bt=boxes(bx);P.append(bp);N.append(np.tile([0,1.,0],(len(bp),1)));T.append(bt+k);A.append(np.tile([.16,.13,.10],(len(bp),1)));Y.append(np.zeros(len(bp),bool));k+=len(bp)
    if 'row' in occ:e_=4.9 if 'shop_s' in parts[0] else 6.8;bx=[];bx+=[(e_,0,-2.7,20,3.6,2.7),(e_+.2,2.9,-3.8,20,3.2,3.8)] if occ in('row','rowR') else [];bx+=[(-20,0,-2.7,-e_,3.6,2.7),(-20,2.9,-3.8,-e_-.2,3.2,3.8)] if occ in('row','rowL') else [];bp,bt=boxes(bx+[(-20,0,27,20,4.2,33)]);P.append(bp);N.append(np.tile([0,1.,0],(len(bp),1)));T.append(bt+k);A.append(np.tile([.10,.075,.05],(len(bp),1)));Y.append(np.zeros(len(bp),bool));k+=len(bp)
    P,N,T,A,Y=[np.concatenate(q) for q in(P,N,T,A,Y)];lam=np.concatenate(lam);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);b=(f*N[T].sum(1)).sum(1)<0;T[b]=T[b][:,::-1]
    c=P[T].mean(1);cn=np.bincount(T.ravel(),minlength=len(P));m=np.stack([np.bincount(T.ravel(),np.repeat(c[:,j],3),len(P)) for j in range(3)],1)/np.maximum(cn,1)[:,None];v=m-P;v-=np.minimum((v*N).sum(1),0)[:,None]*N;l=np.linalg.norm(v,axis=1,keepdims=True);O=P+v*np.minimum(.12,.02/np.maximum(l,1e-6))+N*.004
    if Y.any(): # paper: light passes through to the other face
        from scipy.spatial import cKDTree
        yi=np.nonzero(Y)[0];tr=cKDTree(P[yi]);dd,jj=tr.query(P[yi],k=6,distance_upper_bound=.004);pair=np.full(len(P),-1)
        for q in range(6):ok=(dd[:,q]<.004);a=yi[ok];bq=yi[jj[ok,q]];o=(N[a]*N[bq]).sum(1)<-.5;pair[a[o]]=bq[o]
    else:pair=np.full(len(P),-1)
    ch=[(a,min(a+20000,len(P))) for a in range(0,len(P),20000)]
    with Pool(4,init,(P,T,O,N,NR)) as pool:
        R=pool.map(trace,ch,1);H,U,V,up=[np.concatenate([r[q] for r in R]) for q in range(4)];del R
        sh=lambda o,d,far:np.concatenate(pool.map(shadow,[(o[a:b],d[a:b],far[a:b]) for a,b in ch],1));z=np.zeros((0,3),'f4')
        dirs={}
        for tag,yaw in tags:
            for i,h in enumerate(HOURS):
                d=sun(h);cs,sn=math.cos(-float(yaw)),math.sin(-float(yaw));d=np.array([d[0]*cs+d[2]*sn,d[1],-d[0]*sn+d[2]*cs]);dirs[tag,i]=np.maximum(0,N@d)*sh(O,np.tile(d,(len(O),1)),np.full(len(O),1e9))
        ld=np.zeros(len(P))
        for x,y,zz,w in lam:
            q=np.array([x,y,zz])-O;r=np.linalg.norm(q,axis=1);q/=r[:,None];ld+=np.where(r<9,np.maximum(0,(N*q).sum(1))*w/np.maximum(r,.18)**2/39.5*np.clip((9-r)/3,0,1),0)*sh(O,q,r-.16)
    print('traced %.0fs'%(time.time()-t0),flush=True)
    fr=float((H[H>=0]&1).mean());fl=0;print('back-face share %.2f'%fr)
    I0=np.zeros((len(P),2+5*len(tags)+1),np.float32);I0[:,0]=((H<0)&up).mean(1);I0[:,1]=I0[:,0];I0[:,-1]=ld
    for a,(tag,_) in enumerate(tags):
        for i in range(5):I0[:,2+a*5+i]=dirs[tag,i]
    al=np.empty((len(P),I0.shape[1]),np.float32);al[:]=(A@[.3,.6,.1])[:,None];al[:,0]=A[:,0];al[:,1]=A[:,2];I=I0.copy();out=np.empty_like(I);U=U.astype(np.float32);V=V.astype(np.float32);H2=H;pk=pair>=0
    vf=np.bincount(T.ravel(),minlength=len(P))
    for it in range(6):
        J=I.copy();
        if pk.any():J[pk]=.55*I[pk]+.42*I[pair[pk]]
        gather(H,U,V,up,T,al*J,I0,out,fl);I,out=out,I
    I=I.astype(np.float64);
    if pk.any():J=I.copy();J[pk]=.55*I[pk]+.42*I[pair[pk]]+0;I[pk]=np.maximum(I[pk]*.0+J[pk],0)
    ind=I-I0*(np.arange(I.shape[1])>=2)*(np.arange(I.shape[1])<I.shape[1]-1)
    if pk.any():
        for q in range(2,I.shape[1]-1):ind[pk,q]=I[pk,q]-.55*I0[pk,q]
    ind=smooth(np.maximum(ind,0),P,N,T)
    if parts[0].startswith(('Q_','R_','Y_','Z_','X_','U_','N_','E_','G_','S_','W_','B_','J_','D_','K_')) and Y.any():pf=T[Y[T].all(1)];ind[Y]=smooth(ind,P,N,pf,8)[Y] # large papered faces: take the grain out
    for q,a,b in rng:
        for w,(tag,_) in enumerate(tags):
            L=np.c_[(ind[a:b,0]*.6+ind[a:b,1]*.4),ind[a:b,2+w*5:7+w*5],ind[a:b,-1],np.clip((ind[a:b,0]-ind[a:b,1])/np.maximum(ind[a:b,0]+ind[a:b,1],1e-3)*2,0,1)];np.save(f'{B}{q}@{tag}.L.npy',L.astype(np.float32));print(q,tag,L.mean(0).round(3).tolist(),L.max(0).round(2).tolist())
    for w,(tag,_) in enumerate(tags):
        a,b=gk,gk+q_*q_;ind[gk+qi]=ind[qk:qk+len(qi)];L=np.c_[(ind[a:b,0]*.6+ind[a:b,1]*.4),ind[a:b,2+w*5:7+w*5],ind[a:b,-1],np.clip((ind[a:b,0]-ind[a:b,1])/np.maximum(ind[a:b,0]+ind[a:b,1],1e-3)*2,0,1)].reshape(q_,q_,8)[7:-7,7:-7];np.save(f'{B}{parts[0]}@{tag}.G.npy',L.astype(np.float32))
    print('%d verts, %.0fs'%(len(P),time.time()-t0))
if __name__=="__main__":main()
