import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# people, step 2: pinned positions for every frame of the run-up and the loops -> h/<name>_sim.npz
import sys,pickle;sys.path[:0]=[ROOT+'/blend',ROOT+'/tools']
from hb import *
from scipy.spatial.transform import Rotation as RO
PRE=30
def blend(a0,l0,a1,l1,t):
    a={};
    for k in a1:
        u=np.array(list(a0[k])+[0]*(4-len(a0[k])),float);w=np.array(list(a1[k])+[0]*(4-len(a1[k])),float);u[:3]/=np.linalg.norm(u[:3]);w[:3]/=np.linalg.norm(w[:3]);q=u*(1-t)+w*t;a[k]=tuple(q)
    return a,{k:RO.from_rotvec(RO.from_matrix(m).as_rotvec()*t).as_matrix() for k,m in l1.items()}
def prep(nm):
    P_=pickle.load(open(OUT+nm+'.pkl','rb'));sp=P_['sp'];N=sp['frames'];mo=sp['mo'];v=P_['v'];A0=APOSE(sp['top']['hem']>0);a1,l1=motion(mo,0,sp.get('mopt',{}));a1=hands(sp,v,a1,l1);run=[]
    y1=P_['F'][0][2]
    for f in range(PRE):
        t=(f/PRE);t=t*t*(3-2*t);a,l=blend(A0,{},a1,l1,t)
        for b,d in A0.items():
            if b not in a:a[b]=d
        y,g,p=pose(v,a,l,sp.get('curl',(26,34,24)));low=y[:NB,1].min()
        if mo=='sit':z=y[:NB][(W21[:NB,0]+W21[:NB,13]+W21[:NB,14])>.6][:,1].min()-.03;low=low*(1-t)+z*t
        off=np.array([0,-low,0]);run.append((y[:NB]+off,g,p+off))
    B=np.array([r[0] for r in run]+[r[0] for r in P_['F']]);G=np.array([r[1] for r in run]+[r[1] for r in P_['F']]);PP=np.array([r[2] for r in run]+[r[2] for r in P_['F']])
    x=P_['x'][:NB];T=cKDTree(x);o=dict(body=B,bt=BT);c=P_['col'];k=P_['k'];n0=nrm(x,BT)
    tw=WB.copy()
    for g in P_['g']:
        q=P_['g'][g];V,t=q['v'],q['t'];w=near(T,tw,V,6);an=np.array([lbs(V,w,P_['G'],P_['P'],G[f],PP[f]) for f in range(len(G))]);pin=np.zeros(len(V))
        if g=='top':
            ny=P_['J'][3][1];pin=np.clip((V[:,1]-(ny-.055*k))/.03,0,1)*(np.abs(V[:,0])<.15*k);pin=np.maximum(pin,np.where((V[:,2]>P_['J'][3][2])&(np.abs(V[:,0]+.006)<.02+.075*np.clip((V[:,1]-P_['vb'])/(.18*k),0,1))&(V[:,1]>P_['vb']-.012),1.,0))
            if sp.get('belt'): # the cord gathers the robe under the chest
                yb=c['sh'][1]-.235*k;m=(np.abs(V[:,1]-yb)<.012)&(np.abs(V[:,0])<c['crx']+.13);d,i=T.query(V[m]);tgt=x[i]+n0[i]*.020;tgt[:,1]=V[m][:,1];wt=near(T,tw,tgt,6);wt=np.where((W21[:NB][i][:,[0,1,2,3]].sum(1)>.5)[:,None],wt,w[m]);te=np.array([lbs(tgt,wt,P_['G'],P_['P'],G[f],PP[f]) for f in range(len(G))]);s=np.clip(np.arange(len(G))/PRE,0,1)[:,None,None];ok=W21[:NB][i][:,[0,1,2,3]].sum(1)>.5;an[:,m]=np.where(ok[None,:,None],an[:,m]*(1-s)+te*s,an[:,m]);pin[np.where(m)[0][ok]]=1;P_['belty']=yb
        if g=='pants':
            hip=c['hip'];pin=np.clip((V[:,1]-(hip+.06*k))/.04,0,1);m=V[:,1]<.125;d,i=T.query(V[m]);tgt=x[i]+n0[i]*.010;s=np.clip(np.arange(len(G))/PRE*2,0,1)[:,None,None];wt=near(T,tw,tgt,6);te=np.array([lbs(tgt,wt,P_['G'],P_['P'],G[f],PP[f]) for f in range(len(G))]);an[:,m]=an[:,m]*(1-s)+te*s;pin[m]=1
        if g=='skirt':
            pin=(np.arange(len(V))<q['N']*2).astype(float);m=pin>0;s=np.clip(np.arange(len(G))/PRE,0,1)[:,None,None]
        o[g+'_v']=an[0];o[g+'_a']=an;o[g+'_t']=t;o[g+'_p']=pin;q['w']=w
    np.savez(OUT+nm+'_sim.npz',**{k_:np.asarray(v_,np.float32) if v_.dtype==float else v_ for k_,v_ in o.items()},pre=PRE,n=N,**(dict(floor=1) if mo in('wash','squat','kneel') or mo=='sit' and 'pants' in P_['g'] and sp['top']['hem']>0 else {}),**(dict(fix=1) if mo=='kneel' else {}),**(dict(sit=1) if mo=='sit' or mo in('squat','kneel','chair','ride') and 'pants_a' in o else {}));pickle.dump(P_,open(OUT+nm+'.pkl','wb'))
for nm in sys.argv[1:]:prep(nm)
