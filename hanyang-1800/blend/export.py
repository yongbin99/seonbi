import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# geometry + light -> jongno/data/jong.txt (gzip, base64). Values are split by component and delta coded so they pack well.
import pickle,numpy as np,json,gzip,base64,sys,glob,os,re
sys.path.insert(0,ROOT+'/blend');B=WORK+'/b/';OUT=ROOT+'/jongno/data/'
# Numbers of one kind (positions, light, ...) lie together in the file, because they pack better that way. put() returns a place that is known only once all sizes are.
BUF={};BASE={}
class Place:
    def __init__(s,k,o):s.k=k;s.o=o
    def __json__(s):return BASE[s.k]+s.o
def put(a,k):
    b=a.tobytes();b+=b'\0'*((-len(b))%4);L=BUF.setdefault(k,[0,[]]);r=Place(k,L[0]);L[0]+=len(b);L[1].append(b);return r
def layout():
    o=0
    for k in sorted(BUF):BASE[k]=o;o+=BUF[k][0]
    return b''.join(b for k in sorted(BUF) for b in BUF[k][1])
STEP=.0005 # metres: nothing is stored finer than this, except where a thing is so small that it needs it (a 4000th of its size)
def span(sz,top=65535):return np.maximum(sz,min(STEP,float(np.max(sz))/4000)*top)
def delta(a):a=np.asarray(a);d=a.copy();d[1:]=a[1:]-a[:-1];return d # wraps in its own type
def comp(a,k):return put(np.concatenate([delta(a[:,i]) for i in range(a.shape[1])]),k)
def q16(p,lo,sz):return np.round((p-lo)/sz*65535).clip(0,65535).astype(np.uint16)
def col(c):return np.sqrt(np.clip(c[:,:3],0,8)/8)
def apart(p,n,t,by=.00075):
    # two faces back to back in one place flicker through each other: each moves a little way out
    t=t.reshape(-1,3);r=np.round((p-p.min(0))/STEP).astype(np.int64)@np.array([1,1000003,998244353]);k=np.sort(r[t],1)@np.array([1,31,961]);o=np.argsort(k,kind='stable');s=k[o];e=np.nonzero(s[1:]==s[:-1])[0];a,b=o[e],o[e+1];m=n[t].mean(1);w=(m[a]*m[b]).sum(1)<-.9
    v=np.unique(t[np.concatenate([a[w],b[w]])]);p=p.copy();p[v]+=n[v]*by;return p
def geo(p,n,u,c,t,fine=False):
    # order vertices by first use so indices stay small
    f=t.ravel();_,i=np.unique(f,return_index=True);od=f[np.sort(i)];mp=np.empty(len(p),np.int64);mp[od]=np.arange(len(od));t=mp[t];p,n,u,c=p[od],n[od],u[od],c[od];lo=p.min(0);sz=np.maximum(p.max(0)-lo,1e-6);sz=sz if fine else span(sz);n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);ul=u.min(0)*0;us=16. if (u.max()<16) else float(np.ceil(u.max()))
    i=t.ravel().astype(np.int64);d=np.diff(i,prepend=0);z=((d<<1)^(d>>63)).astype(np.uint32)
    return dict(nv=len(p),ni=len(i),lo=lo.round(5).tolist(),sz=sz.round(6).tolist(),us=us,p=comp(q16(p,lo,sz),'p'),n=comp(np.round(n*127).astype(np.int8),'n'),u=comp(np.round(np.clip(u,0,us)/us*65535).astype(np.uint16),'u'),c=comp(np.c_[np.round(col(c)*255),c[:,3]].astype(np.uint8),'c'),i=put(np.concatenate([(z>>(8*k)&255).astype(np.uint8) for k in range(3)]),'i')),od
USE={'g_silk':'N W','g_cotton':'N E','g_paper':'N S','g_tabby':'N S','g_ramie':'N S W','g_fish':'N S','g_brass':'SL','g_grain':'SR N0','shop':'N S W E','shop1':'N S W E','shop_s':'SL SR N0','shop_s1':'SL SR N0'}
for k_ in 'ga:ac gb:ac go:ac ge:a gf:c hg:bcd hge:bcd hgf:cd hgk:cd hgo:c hg3e:bc hg3f:cd hgb:acd hg3b:abd w5:abd'.split(): # Changgyeonggung: only the directions in which js/cha.js places them
    a_,b_=k_.split(':');USE['Y_'+a_]=USE['Y_'+a_+'1']=' '.join(b_)
for k_ in 'mig:bd wep:bd can:bd opn:bcd lou:bc lob:ab loc:abc dsc:a sta:cd gto:ab gw:bcd tgt:d hit:a jal:a wed:b'.split(): # eastern quarter: only the directions in which js/dongbu.js places them
    a_,b_=k_.split(':');USE['L_'+a_]=USE['L_'+a_+'1']=' '.join(b_)
for k_ in 'gta:ad gw:bc sta:bc w2:ab w10:ab w5:ab dsc:a smh:a nca:a wel:a prv:abc sac:a awn:a tg2:c bst:a hay:d rel:a cab:a bar:abc can:cd cmd:a arm:ab flg:a tgt:cd ogg:ab frg:ab brl:a stk:a lof:bd lou:d lob:d slg:a vat:a wod:a pow:a dry:a coo:d mig:d mag:ac gto:ad eth:bc lye:a bol:a hit:a mrh:a slp:bd'.split(): # the south-east: only the directions in which js/dongnam.js places them
    a_,b_=k_.split(':');USE['I_'+a_]=USE['I_'+a_+'1']=' '.join(b_)
for k_ in 'fsh:abc jos:bc rsa:bc rja:bc rwo:bc rup:abcd sma:abc fer:bc raf:bd gpk:bc rmp:bc net:ad slt:d jry:ad fwd:ad tim:ad shl:d ich:a icl:a'.split(): # the harbours: only the directions in which js/hangang.js places them
    a_,b_=k_.split(':');USE['Ga_'+a_]=USE['Ga_'+a_+'1']=' '.join(b_)
BOR={'boj':'B_vgt:a Ga_fsh:b Ga_fwd:abcd Ga_tim:b Hk_clc:bc I_ogg:a I_prv:bc I_ra:abd I_rb:abd I_rc:d I_rf:abcd I_rh:abd I_smh:ad I_sta:b I_w10:a I_w2:a I_w5:a I_wel:ad Jh_rka:b Jh_rkb:c K_drh:bd K_hrb:c Mp_bgd:a Mp_bym:a Mp_byn:a Mp_gru:a N_crt:b N_gsp:abd N_hhb:c N_hst:ac N_jig:abcd N_ldd:ad N_mwl:ab N_mws:ab N_oxa:b N_oxb:b N_pny:a N_psn:abcd N_stk:abc Nb_jrs:acd Ne_bll:ad Ne_mmo:bd Ne_tmq:a Ne_wsp:d S_jng:a Sr_hys:a Sr_jmd:a Sr_mjs:a Sr_msm:bd Sr_msn:bd Sr_syg:bd Sr_tma:a Sr_wy:ad Tm_gts:a Tm_lin:a Tm_spr:a Tm_yob:bd',
  'mpo':'B_vgt:a Ga_fer:a Ga_fsh:a Ga_fwd:abcd Ga_net:c Ga_raf:a Ga_rup:bd Ga_sma:ad Ga_tim:a Hk_clc:bc I_ogg:a I_prv:a I_ra:cd I_rb:bcd I_rc:b I_rf:abcd I_rh:bcd I_smh:ab I_sta:a I_wel:ab J_hsa:a Jh_rka:bc Jh_rkb:b N_crt:bd N_drk:c N_gsp:bc N_hha:c N_hhb:a N_hhc:cd N_hst:a N_jig:abcd N_ldd:abc N_mwl:ab N_mws:ab N_oxb:cd N_psn:acd N_stk:abcd Nb_jrs:ad Sr_gtk:a Sr_hys:a Sr_jjg:a Sr_jmd:a Sr_mjs:a Sr_msm:bd Sr_msn:bd Sr_pfg:a Sr_pfn:ab Sr_pfs:ab Sr_psd:ac Sr_shl:a Sr_shp:a Sr_shr:bd Sr_syg:bd Sr_tma:a Sr_tmb:a Sr_wy:ad',
'nea':'B_vgt:a Ga_fwd:ac Ga_tim:ac Hk_clc:ab I_flg:a I_ogg:bd I_prv:c I_ra:ab I_rb:abc I_rc:a I_rf:abcd I_rh:ab I_smh:abd I_sta:ad I_w10:a I_w2:a I_w5:a I_wel:abcd J_hsa:ab Jh_bsk:a Jh_rka:abcd Jh_rkb:abcd Jh_skd:ab K_jng:a N_crt:ac N_gsp:abcd N_hha:a N_hhb:a N_hst:a N_jig:abc N_ldd:a N_mwl:ab N_mws:ab N_oxb:b N_pny:b N_psn:ad N_stk:bcd Nb_jrs:abd Sr_hys:b Sr_jjg:b Sr_jmd:b Sr_mjs:b Sr_msm:ac Sr_msn:ac Sr_shr:ac Sr_syg:ac Sr_tma:b Sr_wy:ab Tm_gts:a Tm_lin:a Tm_sgd:a Tm_spr:a Tm_yob:bd',
'lwr':'Ga_fer:bcd Ga_fsh:abcd Ga_fwd:a Ga_gpk:cd Ga_ich:a Ga_icl:a Ga_net:ab Ga_raf:a Ga_rja:c Ga_rsa:c Ga_rup:abcd Ga_sma:bcd Ga_tim:a Hk_chk:b Hk_clb:ad Hk_clc:ab Hk_lgt:a Hk_plb:b I_flg:a I_prv:a I_ra:bd I_rb:bc I_rc:bd I_rf:abcd I_rh:bcd I_smh:a I_w10:ab I_w2:ab I_w5:ab I_wel:a L_hma:a N_crt:b N_dga:ab N_drk:a N_gsp:ad N_hha:a N_hhb:a N_hhc:ac N_hsb:a N_hst:ad N_jig:abc N_ldd:abd N_mwl:ab N_mws:ab N_oxb:b N_pny:ad N_psn:abd N_stk:a Nb_jrs:ad',
'upr':'Ga_fer:ac Ga_gpk:ac Ga_sma:ac Ga_fsh:abcd Ga_rsa:ac Ga_rwo:ac Ga_rja:a Ga_rup:bd Ga_raf:d Ga_net:ac Ga_fwd:ac Ga_tim:a I_flg:a I_smh:ac I_rf:abcd I_ra:bd I_rb:bc I_rh:bcd I_rc:bd I_wel:ac I_prv:a I_w10:ab I_w5:ab I_w2:ab I_ogg:d L_hma:a N_psn:acd N_hst:ac N_hhb:ac N_hsb:ac N_hhc:ac N_hha:ac N_ldd:ac N_jig:abcd N_oxa:c N_oxb:ac N_crt:cd N_pny:abc N_gsp:ac N_drk:a N_stk:acd N_dga:cd N_mwl:ab N_mws:ab Nb_jrs:acd',
'sro':'Na_hsg:a J_hsa:abcd Oe_snd:a Oe_y10:ab Oe_y5:ab Oe_y2:ab O_sta:ac O_stb:ac O_fod:ac O_tar:a O_rel:bd O_hdo:b I_ogg:ab I_smh:abd I_gto:abd I_wel:abd I_prv:ac I_rf:abcd I_rb:b I_ra:abd I_rc:b I_rh:ab N_hst:d N_psn:bd N_mwl:ab N_mws:ab N_stk:abcd N_crt:acd N_oxa:a N_oxb:a N_pny:a N_jig:abd N_gsp:a N_ldd:d Ut_nys:a Ga_fwd:a Ga_tim:ad Jh_skd:a Nb_jrs:bd',
     'nac':'L_eg:a L_ig:a L_ia:b L_jsc:b L_hdc:d L_ajs:a L_og:ab L_hma:b L_v10:bc L_v5:bc L_v2:bc L_lou:abcd L_lob:abcd L_lof:abcd B_anl:a B_srs:a B_fnc:ab I_mrh:a I_slp:bd I_cmd:a I_gto:ac I_ogg:ab I_sta:bc I_bar:ac I_smh:a I_nca:a I_awn:a I_flg:a I_arm:a I_tgt:d I_mag:ac I_wel:a I_ra:abc I_rb:abc I_rc:abc I_rh:abc I_rf:abcd I_gw:bc I_prv:bc I_w10:ab I_w5:ab I_w2:ab',
 'seo':'I_arm:a I_awn:a I_brl:a I_can:bd I_cmd:a I_dry:a I_flg:a I_gta:abc I_gto:abd I_hit:a I_mag:a I_mrh:b I_nca:a I_ogg:ab I_pow:a I_prv:b I_ra:abcd I_rb:abcd I_rc:acd I_rf:abcd I_rh:abcd I_slg:a I_slp:abcd I_stk:a I_tgt:d I_w10:ab I_w2:ab I_w5:ab I_wel:a I_wep:abd I_wod:a L_ajs:a L_bar:bd L_cl3:d L_dsc:ac L_frg:b L_gw:acd L_hdc:d L_hwa:d L_ig:a L_jal:a L_jsc:b L_lob:abcd L_loc:bcd L_lof:abcd L_lot:b L_lou:abcd L_oeh:a L_og:ab L_pat:c L_pdh:a L_smh:a L_sta:ac L_v10:bc L_v2:bc L_v5:bc',
 'nob':'B_fnc:ab I_gto:a I_ogg:b I_prv:a I_ra:abcd I_rb:abcd I_rc:c I_rf:abcd I_rh:abcd I_smh:a I_sta:bc I_w10:ab I_w2:ab I_w5:ab I_wel:a J_hsa:abcd J_pwi:a L_dsc:a L_gw:c L_hma:b L_ia:bd L_ig:a L_lob:abd L_loc:abd L_lof:abcd L_lou:abcd L_og:ab L_pn3:a L_v10:bc L_v2:bc L_v5:bc Na_heo:a Na_jgh:a Na_wtg:a',
 'oes':'I_prv:a I_ra:cd I_rb:c I_rf:abcd I_rh:cd I_smh:a I_w10:ab I_w2:ab I_w5:ab I_wel:a J_hsa:abcd J_pwi:a J_yeg:a L_hma:b L_og:ab L_stp:ad L_v10:bc L_v2:bc L_v5:bc Na_heo:a Nb_t10:ad Nb_t2:ad',
 'han':'I_gto:ad I_w10:ab I_w2:ab I_w5:ab I_wel:ad L_hma:ad L_lob:abcd L_loc:acd L_lof:abcd L_lou:abcd L_smh:ad N_crt:bcd N_dga:d N_drk:ad N_gsp:d N_hha:ad N_hhb:ad N_hhc:ad N_hsa:ad N_hsb:d N_hsc:ad N_hse:ad N_hst:ad N_jig:abd N_ldd:ad N_mwl:ab N_mws:ab N_oxa:bcd N_oxb:ab N_pny:d N_psn:ad N_sgt:d N_stk:ad Se_myd:ad',
 'wro':'I_arm:ab I_cmd:b I_dsc:abc I_flg:ab I_gto:bc I_nca:d I_ogg:abd I_prv:d I_ra:abcd I_rb:abcd I_rc:bcd I_rf:abcd I_rh:bc I_smh:a I_sta:abcd I_tgt:a I_w10:ab I_w2:ab I_w5:ab I_wel:abcd L_lob:c L_lof:ac L_lou:c N_crt:abcd N_dga:c N_hha:bd N_hhb:d N_hhc:bd N_hsa:bd N_hsb:cd N_hsc:bd N_hse:b N_hst:cd N_jig:abcd N_oxa:d N_oxb:a N_pny:abcd N_psn:bcd N_stk:ac Na_hsg:abc',
 'jah':'I_w5:ab I_w2:ab I_ogg:ab I_w10:ab I_gta:a I_rb:bcd I_ra:bc I_rh:c I_rf:abcd I_rc:bcd I_cmd:a I_arm:a I_flg:a I_dsc:ab I_nca:d L_lof:abcd L_lou:abd L_lob:ad I_smh:a I_wel:a I_prv:d I_sta:d N_stk:cd N_pny:b N_crt:ad I_tgt:a I_gto:a N_jig:a L_loc:ab N_oxb:b',
 'tem':'I_wod:bc K_jng:abc N_jig:abcd B_vgt:ab I_w10:ab I_w5:ab I_w2:ab I_wel:ab',
 'cug':'B_bsp:b B_dol:a B_hwg:a B_rks:ad I_gto:a I_ogg:abd I_prv:cd I_ra:abc I_rb:abc I_rc:abcd I_rf:abcd I_rh:abc I_sta:c I_smh:a I_w10:ab I_w2:ab I_w5:ab I_wel:a L_lob:bd L_loc:d L_lof:bd L_lou:d N_jig:a N_stk:ad Nb_jrs:ab N_crt:a I_wod:a',
 'utd':'I_gto:b I_rh:ad I_rf:abcd I_ra:ad I_rb:ad I_rc:d N_mwl:ab N_mws:ab I_wel:ab Nb_jrs:ab N_stk:cd N_pny:c N_psn:c N_jig:a I_prv:c Nb_tst:b Jh_rkb:abcd Jh_rka:abcd N_sgt:ab V_pnd:a Jh_skd:ab',
 'nor':'Ga_fer:a Ga_fsh:a Ga_fwd:c Ga_net:c Ga_rsa:a Ga_sma:a I_awn:c I_gto:c I_ogg:c I_ra:abd I_rb:abd I_rc:a I_rf:abcd I_rh:ab I_smh:c I_w10:ab I_w2:ab I_w5:ab I_wel:c Jh_rka:ab Jh_rkb:cd L_loc:b L_lof:bd L_lou:b N_crt:bc N_gsp:ac N_hst:c N_jig:c N_ldd:c N_mwl:ab N_mws:ab N_oxa:bc N_oxb:bc N_pny:d N_psn:ac N_sgt:c N_stk:ad Nb_jrs:c Nb_tst:c Ut_ta:c Ut_tb:c Ut_tc:c',
 'sal':'Ga_fer:c Ga_fsh:c Ga_fwd:ac Ga_net:a Ga_raf:b Ga_rup:a Ga_rwo:ac Ga_sma:c Ga_tim:a I_ogg:a I_prv:a I_smh:a I_wel:a N_crt:b N_gsp:a N_hst:a N_jig:a N_ldd:a N_mwl:ab N_oxa:b N_oxb:b N_pny:bc N_psn:ac N_stk:a Nb_jrs:a',
 'cgk':'I_arm:ab I_gto:abcd I_ra:bcd I_rb:abd I_rc:abd I_rf:abcd I_rh:abcd I_wel:a I_wep:bcd I_wod:ab K_boi:b K_cl3:a K_drh:c K_hbd:c K_hrb:b L_dsc:a L_lob:bd L_loc:abd L_lof:bcd L_lou:bd L_oeh:a L_smh:ad L_sta:d N_jig:a Nb_jrs:a O_arc:bd O_bbh:a O_jeh:a O_pil:d O_sgh:a Q_jip:a U_chh:b U_nca:a U_ntb:d V_gmx:a V_iaw:b V_vsl:a Y_hg3b:bd Y_hgb:abd Y_pgate:ab Y_w10:ab Y_w2:ab Y_w5:ab'} # models of older areas that stand in Namchon, in the west, at the northern sites, at the outer shrines, at the harbours and on the road to the west too, and the directions in which js/namchon.js, js/seobu.js, js/bukbu.js, js/oegwak.js, js/hangang.js and js/seogyo.js place them
BOR={a_:{q+e:' '.join(d) for q,d in(k_.split(':') for k_ in v_.split()) for e in('','1')} for a_,v_ in BOR.items()}
PFX={'pal':'P_','nae':'Q_','won':'R_','cha':'Y_','jmy':'Z_','gbg':'X_','yuk':'U_','sun':'N_','heu':'E_','gae':'G_','sgk':'S_','ghg':'W_','buk':'B_','saj':'J_','wal':'D_','jun':'K_','gwa':'O_','don':'L_','dna':'I_','nac':'Na_','seo':'Se_','nob':'Nb_','oes':'Oe_','han':'Ga_','wro':'Wr_','jah':'Jh_','tem':'Tm_','cug':'V_','utd':'Ut_','nor':'No_','sal':'Sg_','cgk':'Cg_','sro':'Sr_','upr':'Hk_','lwr':'Lw_','nea':'Ne_','mpo':'Mp_','boj':'Bj_'}
for p_,q_ in(('B_','anl:e fnc:ef srs:e'),('N_','crt:ac dga:ac drk:a gsp:ac hsa:ac hsb:ac hsc:ac hse:ac hst:ac jig:ac oxa:acd oxb:ac pny:ac psn:ac sgt:ac stk:ac')): # Bukchon and the market at Sungnyemun: the light they use themselves, where other districts asked for more
    for k_ in q_.split():a_,b_=k_.split(':');USE[p_+a_]=USE[p_+a_+'1']=' '.join(b_)
AREAS={k_:PFX[k_] for k_ in('buk','sun','heu','yuk','jun','gwa','don','dna','nac','seo','nob','oes','han','wro','jah','tem','cug','utd','nor','sal','cgk','sro','upr','lwr','nea','mpo','boj','jmy','cha','won','ghg','wal','sgk','saj')} # districts that take their common models from com.png (blend/common.py)
COM=json.load(open(ROOT+'/blend/common.json')) if os.path.exists(ROOT+'/blend/common.json') else {}
WHO={}
for a_,q_ in AREAS.items():
    for n_,c_ in COM.items():
        if n_ in BOR.get(a_,{}) or n_.startswith(q_):WHO.setdefault(c_.rstrip('1'),set()).add(a_)
def shelf(c):k=len(WHO.get(c.rstrip('1'),()));return 'com' if k>2 else 'cob' if k==2 else None # which file keeps a common model: com.png for three districts and more, cob.png for two
LQ=None # light steps per channel (sky, five hours of sun, lamps, warm tint), coarser where the noise of the calculation is larger than the step anyway
def used(n,t):return n not in USE or t in USE[n].split()
def steps(*seg):
    # the values that can be stored for one channel: steps of a up to b, for every (a,b)
    v=[0]
    for a,b in seg:
        while v[-1]<b:v.append(min(255,v[-1]+a))
    return v
STEPS=[steps((1,14),(2,40),(3,70),(4,255))]+[steps((6,255))]*6+[steps((12,255))] # sky light finer in the dark: there it is all one sees by
def light(L,fine=False): # fine: the plain values, for fields.py; else places in LQ
    v=np.sqrt(np.clip(np.c_[L[:,:6],L[:,6]/6,L[:,7]],0,1))*255
    if fine or not LQ:return np.round(v).astype(np.uint8)
    return np.stack([np.searchsorted((np.array(q)[1:]+np.array(q)[:-1])/2,v[:,k]) for k,q in enumerate(LQ)],1).astype(np.uint8)
def boards(A,g,order): # a floor board whose ends lie under mats measures no light: it takes that of the boards round it
    from scipy.spatial import cKDTree
    for pn,ix in zip(g,order):
        if not pn.startswith('mboard') or len(ix)<9:continue
        o=np.concatenate([x[1] for x in g[pn]]);l=A[ix,0]+A[ix,1:6].sum(1)*.2;nb=cKDTree(o*[1,3,1]).query(o*[1,3,1],9)[1];md=np.median(l[nb],1);bad=l<md*.6
        if bad.any():
            v=A[ix].copy();B_=np.median(A[ix][nb],1);v[bad]=B_[bad];A[ix]=v
    return A
def main():
    global LQ
    BUF.clear();H=dict(protos={},parts={},light={},ground={})
    AR=(sys.argv[1:]+['jong'])[0];pal=AR!='jong';PF=PFX.get(AR);bor=BOR.get(AR,{});USE.update(bor);LQ=H['lq']=STEPS;H['lv']=1;own=lambda n:n in bor or n.startswith(PF) and not re.match('U_(bed|ditch|fair|far|jong|lit|nam|near|pud|water)|L_(stp|l10)1?$',n) if PF else not re.match('[A-Z][a-z]?_',n) # capital letter and _ : another area, or something only Unreal has
    lit=lambda nm:{os.path.basename(f).split('@')[1][:-6]:f for f in glob.glob(B+nm+'@*.L.npy') if used(nm,os.path.basename(f).split('@')[1][:-6])};flo=lambda nm:B+nm+'@%s.G.npy'
    if AR in('com','cob'): # each common model once, with every light any of its districts needs
        want={}
        for a_,q_ in list(AREAS.items()):
            b_=BOR.get(a_,{})
            for n,c in COM.items():
                if shelf(c)==AR and (n in b_ or n.startswith(q_)):want.setdefault(c,set()).update(b_[n].split() if n in b_ else [t for t in 'abcdefgh' if used(n,t) and os.path.exists(B+n+'@'+t+'.L.npy')])
        kin={}
        for n,c in COM.items():kin.setdefault(c,[c]).append(n)
        own=lambda n:n in want
        def lit(nm):
            o={}
            for t in sorted(want[nm]):
                f=[B+n+'@'+t+'.L.npy' for n in kin[nm] if os.path.exists(B+n+'@'+t+'.L.npy')]
                if f:o[t]=f[0]
                else:print('no light',nm,t)
            return o
    elif AR in AREAS:H['as']={n:c for n,c in COM.items() if own(n) and shelf(c) and os.path.exists(B+n+'.pkl')};H['com']=sorted({shelf(c) for c in H['as'].values()});own_=own;own=lambda n:own_(n) and n not in H['as']
    floor_=[]
    for f in sorted(glob.glob(B+'*.pkl')):
        nm=os.path.basename(f)[:-4]
        if not own(nm):continue
        m=pickle.load(open(f,'rb'))
        if isinstance(m,tuple): # people and weeds for Unreal
            assert not glob.glob(B+nm+'@*.L.npy'),nm+': the weeds of unreal/life.py lie where a wall of Gyeonghuigung was; make that wall again, or repack the finished file with pack.py -r'
            continue
        P=dict(col=np.round(np.array(m.col).reshape(-1,6),2).tolist(),fl=np.round(np.array(m.fl).reshape(-1,5),3).tolist(),lamps=np.round(np.array(m.lamps).reshape(-1,4)[:,:3],2).tolist() if m.lamps else []);od=None;p,n,u,c,t=m.arrays()
        if len(p):P['geo'],od=geo(apart(p,n,t),n,u,c,t)
        g={};k0=0
        for q,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn not in H['protos']:H['protos'][pn],_=geo(*ar,fine=True) # drawn at many sizes
            g.setdefault(pn,[]).append((M,o,cc,np.arange(len(M))+k0,len(ar[0])));k0+=len(M)
        P['inst']=[];order=[]
        for pn,L in g.items():
            M=np.concatenate([x[0] for x in L]);o=np.concatenate([x[1] for x in L]);cc=np.concatenate([x[2] for x in L]);ix=np.concatenate([x[3] for x in L]);s=float(np.abs(M).max());th=np.linalg.norm(M.reshape(-1,3,3),axis=1).min();s_=max(s,min(STEP*.8,th/40)*32767);lo=o.min(0);sz=span(np.maximum(o.max(0)-lo,1e-4));P['inst'].append(dict(k=pn,n=len(M),s=s_,lo=lo.round(5).tolist(),sz=sz.round(6).tolist(),m=comp(np.round(M.reshape(-1,9)/s_*32767).astype(np.int16),'m'),o=comp(q16(o,lo,sz),'o'),c=comp(np.round(np.sqrt(np.clip(cc,0,8)/8)*255).astype(np.uint8),'k')));order.append(ix)
        H['parts'][nm]=P
        for tag,lf in sorted(lit(nm).items()):
            L=np.load(lf);nv=len(p);e=dict()
            if AR in('com','cob') and os.path.exists(lf[:-6]+'.G.npy') and not nm.endswith('1'):floor_.append((nm+'@'+tag,lf[:-6]+'.G.npy'))
            if nm.rstrip('1') in('P_inj','P_seon','Q_hui','Q_dae','Q_jing','Q_seong','Q_jung','R_juh','R_buy','Y_mye','Y_mun','Y_hwan','Y_gyc','Y_yang','Y_jag','Y_sung','Y_ham','Z_ha','Z_hm','Z_vm','W_sjj','W_jjj','W_hsj','W_ybj','W_gmj','W_trj'):L=L.copy();L[:,6]*=9 # stands for more candles than the two modelled pairs
            if nm.startswith(('K_gw','O_gw')):L=L.copy();L[:,:7]*=.3 # calculated in the open, but it stands under a roof
            if pal: # courses that reach below the level used for the light borrow it from the stones just above
                from scipy.spatial import cKDTree
                EX=m.expand();ap,an=(np.concatenate([p,EX[0]]),np.concatenate([n,EX[1]])) if EX else(p,n);lo_=ap[:,1]<.07;q_=nm.rstrip('1');lo_&=((np.abs(ap[:,0])>63.02)|(np.abs(ap[:,2])>56.02)) if q_=='X_pnd' else ap[:,2]<-.02 if q_[:4]=='X_rv' else np.abs(ap[:,2])>5.2 if q_=='X_yjg' else ap[:,2]<1.88 if q_=='U_dji' else ((np.abs(ap[:,0])>22.02)|(np.abs(ap[:,2])>15.02)) if q_=='N_pnl' else True
                if 'geum' not in nm and nm not in('Q_yeon','Q_yeon1') and nm.rstrip('1') not in('D_wta','D_wtb','D_wsa','D_wsb','D_wja','D_wjb','D_wma','D_wmb','D_wpa','D_wpb','D_wph','R_bup','R_aep','R_wsp','R_npp','R_sqp','R_sq2','R_rnp','R_hmp','R_pdy','R_oam','R_ter','Y_okc','Y_tpo','Y_wsu','Z_pa','Z_pb','Z_pc','Z_well','X_twr','X_egr','X_rod','X_rwl','U_pdq','U_wel','U_drn','N_wel','N_wka','N_wkb','N_wkc','N_stp','E_wel','E_wka','E_wkb','E_wkc','E_stp','E_chi','S_bsg','S_stp','S_wel','W_gcg','W_jlp','W_jjp','W_sam','W_cul','W_wel','W_rst','W_rsw','W_yth','W_ymn','J_yeg','J_wst','J_est','J_wel','K_wel','K_pnd','K_yu','K_yj','K_yd','K_yh','K_yg','K_yi','K_yw','O_wel','O_pnd','O_ys','O_yb','O_yg','O_ym','O_yc','O_yk','O_yn','O_yj','D_sta','D_stb','D_ogd','D_isa','D_igy','J_ya','J_yb','J_yc','J_yk','J_yy','J_yg','J_ys','B_wel','B_ya','B_yc','B_yd','B_ye','B_yf','G_gwt','G_sup','G_bra','G_brb','G_brc','G_gau','G_ema','G_emb','G_emc','G_ems','G_gba','G_gbb') and lo_.any():hi_=np.nonzero((ap[:,1]>=.07)&(ap[:,1]<(.75 if nm.rstrip("1")!="Q_w" and not nm.startswith(("Q_w","Q_j","Q_y","Y_w","Y_y","Z_w1","Z_w5","Z_w2","Z_l","X_w","X_g","X_s","X_ter","U_r","U_w","U_g","U_o","N_r","N_g","N_m","E_t","E_g","E_m","E_o","E_i","G_pb","G_rf","W_w","W_g","W_h","B_w1","B_w5","B_w2","B_r","B_hgt","J_w1","J_w5","J_w2","J_v","J_r","K_w1","K_w5","K_w2","K_r","K_gto","K_cla","K_clr","K_hrb","K_mnt","K_msk","O_w1","O_w5","O_w2","O_r","O_g","O_st","O_tar","O_fod","O_wep","O_can","O_arc","O_pil","O_slp","O_hrb","D_w","D_g","D_s","D_o")) else 1.6))&(L[:len(ap),0]>.02))[0]
                else:hi_=[]
                key_=lambda i:np.c_[ap[i]*[1,.35,1],an[i]*1.2]
                if len(hi_):L[np.nonzero(lo_)[0]]=L[hi_[cKDTree(key_(hi_)).query(key_(lo_))[1]]]
            if nm=='B_brk' and order: # clay joints lie so deep between the bricks that they measure hardly any light: they take most of that of the bricks round them
                from scipy.spatial import cKDTree
                EX=m.expand();br=np.isin(EX[5],np.concatenate([np.concatenate([x[3] for x in g[k_]]) for k_ in g if k_.startswith('adobe')]));j_=np.nonzero((np.floor(c[:,3])==np.floor(EX[3][br][0,3]))&(np.abs(n[:,1])<.3))[0];bi=np.nonzero(br)[0];L=L.copy()
                if len(j_) and len(bi):L[j_]=np.maximum(L[j_],np.median(L[nv+bi[cKDTree(np.c_[EX[0][br],EX[1][br]*.4]).query(np.c_[p[j_],n[j_]*.4],9)[1]]],1)*.8)
            if od is not None:e['v']=comp(light(L[:nv],True)[od],'v')
            if order:
                I=m.expand()[5];w=L[nv:];nk=I.max()+1
                lum=w[:,0]+w[:,3]*.5;mean=np.bincount(I,lum,nk)/np.bincount(I);up=(lum>=mean[I]*.98).astype(float)+1e-6
                if PF=='W_': # bracket sets on the inner side of a wall pass through it: their few outer edges must not light the rest
                    k0=0;ord_=np.argsort(I,kind='stable');st_=np.r_[0,np.cumsum(np.bincount(I,minlength=nk))]
                    for pn,ar,M,o,cc in m.inst:
                        if pn.startswith('set_i'):
                            for i in range(k0,k0+len(M)):j=ord_[st_[i]:st_[i+1]];a_,b_=np.percentile(lum[j],[45,88]);up[j]=((lum[j]>=a_)&(lum[j]<=b_))+1e-6
                        k0+=len(M)
                A=np.stack([np.bincount(I,w[:,k]*up,nk)/np.bincount(I,up,nk) for k in range(8)],1);A=boards(A,g,order);e['i']=[comp(light(A[ix]),'w') for ix in order]
            H['light'][nm+'@'+tag]=e
    if AR not in('com','cob'):floor_=[(n,f) for f in sorted(glob.glob(B+'*.G.npy')) for n in[os.path.basename(f)[:-6]] if own(n.split('@')[0]) and used(*n.split('@')) and not n.split('@')[0].endswith('1')]
    for nm,f in sorted(floor_):
        LQ=None;g=np.load(f);H['ground'][nm]=[comp(light(g.reshape(-1,8)),'g'),len(g)]
    body=layout();h=json.dumps(H,separators=(',',':'),default=Place.__json__).encode();h+=b' '*((-len(h))%4);raw=np.uint32(len(h)).tobytes()+h+body;z=base64.b64encode(gzip.compress(raw,1,mtime=0));cut=20*2**20;[os.remove(f) for f in glob.glob(OUT+AR+'[2-9].txt')];[open(OUT+AR+('' if i==0 else str(i+1))+'.txt','wb').write(z[i*cut:(i+1)*cut]) for i in range(max(1,-(-len(z)//cut)))] if AR in('nae','won','cha','jmy','gbg','yuk','sun','heu','gae','sgk','ghg','buk','saj','wal') else open(OUT+AR+'.txt','wb').write(z);print('raw %.1f MB, sent %.1f MB'%(len(raw)/1e6,len(z)/1e6),len(H['parts']),'parts',len(H['protos']),'protos',len(H['light']),'lights')
if __name__=="__main__":main()
