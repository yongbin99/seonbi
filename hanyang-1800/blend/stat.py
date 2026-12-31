import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work')
# Bodies of the painted clay and gilt bronze statues in the shrines of Guan Yu, taken from finished people of the city (clothed, cloth simulated): welded, thinned out, faces painted into the points -> blend/stat.npz. Needs WORK/h/*_fin.pkl; run only when a statue changes.
import pickle,numpy as np,cv2,sys;sys.path.insert(0,ROOT+'/blend')
import fast_simplification as fs
from scipy.spatial import cKDTree
SK=['misc','ym','mm','om','yf','mf','of','bm','bf'];TX={k:cv2.imread(ROOT+'/jongno/tex/p/%s.%s'%(k,'png' if k=='misc' else 'jpg'),-1)[...,:4] for k in SK}
def samp(k,uv):
    a=TX[k].astype(float)/255;h,w=a.shape[:2];u=uv-np.floor(uv);x=np.clip((u[:,0]*w).astype(int),0,w-1);y=np.clip((u[:,1]*h).astype(int),0,h-1);q=a[y,x];rgb=q[:,2::-1];return np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4),(q[:,3] if q.shape[1]>3 else np.ones(len(q)))
def weld(p,t,c,tol=1e-4):
    k=np.round(p/tol).astype(np.int64);_,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();P=p[i];n=len(P);C=np.zeros((n,3));m=np.zeros(n);np.add.at(C,inv,c);np.add.at(m,inv,1);T=inv[t];T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])];return P,T,C/m[:,None]
def thin(p,t,c,n):
    if len(t)>n:
        q,f=fs.simplify(p.astype(np.float32),t.astype(np.uint32),target_reduction=1-n/len(t),agg=3);_,i=cKDTree(p).query(q);p,t,c=q.astype(float),f.astype(int),c[i]
    N=np.zeros_like(p);f=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);[np.add.at(N,t[:,j],f) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;u=np.unique(t);mp=np.full(len(p),-1);mp[u]=np.arange(len(u));return p[u],N[u],c[u],mp[t]
# source, parts to leave out, triangles (robe, jacket or skirt, head, hands), height of the hat cut away
JOB=dict(guan=('minister',5200,2600,900),jun=('guard',4200,2600,800),off=('official',4600,2600,800),eun=('eunuch',4600,2600,800),maid=('lady',4600,2400,800))
def main():
    O={}
    for k,(src,nc,nh,nb) in JOB.items():
        d=pickle.load(open(WORK+'/h/'+src+'_fin.pkl','rb'));p,t,c,uv=d['mu'],d['t'],d['c'],d['uv'];L=c[:,3].astype(int);tl=L[t[:,0]]
        for nm,ls,n in(('top',(44,),nc),('low',(45,),nc if src=='lady' else 1500),('hem',(12,),900)):
            q=np.isin(tl,ls)
            if q.any():r=thin(*weld(p,t[q],c[:,:3]),n);[O.__setitem__('%s_%s_%s'%(k,nm,a),v) for a,v in zip('pnct',r)]
        q=np.isin(tl,(15,))&(p[t].mean(1)[:,1]<p[:,1].min()+.30)
        if q.any():r=thin(*weld(p,t[q],c[:,:3]),500);[O.__setitem__('%s_shoe_%s'%(k,a),v) for a,v in zip('pnct',r)]
        hl=[l for l in(61,62,63,64,65,66) if (tl==l).any()][0];bl=[l for l in(67,68) if (tl==l).any()][0]
        C=c[:,:3].copy();m=L==hl;C[m]*=samp(SK[hl-60],uv[m])[0];m=L==bl;C[m]*=samp(SK[bl-60],uv[m])[0]
        # brows, lashes, moustache: their cards are painted onto the skin below; the eyeballs stay
        m=np.where(L==60)[0];rgb,al=samp('misc',uv[m]);eye=(uv[m,0]%1<.25)&(uv[m,1]%1<.25);hs=np.where(L==hl)[0];ii=np.arange(len(p));tm=t[tl==60];te=np.isin(tm[:,0],m[eye])
        cen=p[tm[~te]].mean(1);ua=uv[tm[~te]].mean(1);_,aa=samp('misc',ua);dd,jj=cKDTree(p[hs]).query(cen,k=5);w=np.zeros(len(p))
        for a in range(5):np.maximum.at(w,hs[jj[:,a]],aa*np.exp(-(dd[:,a]/.0065)**2))
        C=C*(1-w[:,None]*.93)+w[:,None]*.93*.012
        r=thin(*weld(p,t[tl==hl],C),nh);[O.__setitem__('%s_head_%s'%(k,a),v) for a,v in zip('pnct',r)]
        r=thin(*weld(p,t[tl==bl],C),nb);[O.__setitem__('%s_hand_%s'%(k,a),v) for a,v in zip('pnct',r)]
        C[m]=rgb;r=thin(*weld(p,tm[te],C),500);[O.__setitem__('%s_eye_%s'%(k,a),v) for a,v in zip('pnct',r)]
        print(k,{a:(len(O['%s_%s_p'%(k,a)]),len(O['%s_%s_t'%(k,a)]),O['%s_%s_p'%(k,a)].min(0).round(2).tolist(),O['%s_%s_p'%(k,a)].max(0).round(2).tolist()) for a in('top','low','hem','shoe','head','hand','eye') if '%s_%s_p'%(k,a) in O})
    np.savez_compressed(ROOT+'/blend/stat.npz',**{k:(v.astype(np.uint16) if k.endswith('_t') else v.astype(np.float16) if k[-1] in'nc' else v.astype(np.float32)) for k,v in O.items()})
if __name__=='__main__':main()
