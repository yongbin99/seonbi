import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# packs the finished people -> jongno/data/folk.txt; with pal: the court (pfolk.txt); with mkt and names: people of the streets (sfolk.txt); with jun and names: people of Jungchon (jfolk.txt); with tem: monks and nuns (tfolk.txt)
import pickle,sys,numpy as np,json,gzip,base64,os;sys.path[:0]=[ROOT+'/blend',ROOT+'/tools']
import export as X
from hspec import SPEC
from scipy.spatial import cKDTree
import fast_simplification as fs
H_=WORK+'/h/'
BUF=[];AT=[0]
def put(a):b=a.tobytes();b+=b'\0'*((-len(b))%4);o=AT[0];BUF.append(b);AT[0]+=len(b);return o
def comp(a):return put(np.concatenate([X.delta(a[:,i]) for i in range(a.shape[1])]))
def zz(i):i=i.ravel().astype(np.int64);d=np.diff(i,prepend=0);z=((d<<1)^(d>>63)).astype(np.uint32);return put(np.concatenate([(z>>(8*k)&255).astype(np.uint8) for k in range(3)]))
def far(mu,t,w,c,uv,target): # a light version that reuses the same points
    u,wi=np.unique(w,return_inverse=True);tw=wi[t];P=mu[u];q,f=fs.simplify(P.astype(np.float32),tw.astype(np.uint32),target_reduction=1-target,agg=6);
    # a decimated triangle takes its corners from the original triangle nearest to it, so patterns and layers stay right
    cen=mu[t].mean(1);T=cKDTree(cen);d,i=T.query(q[f].mean(1));out=[];lay=c[:,3];vt=cKDTree(mu)
    dd,cand=vt.query(q,k=12)
    grp=np.unique(np.c_[lay],return_inverse=True)[1].ravel();G=grp[t[i,0]]
    r=np.zeros_like(f)
    for j in range(3):
        cc=cand[f[:,j]];cost=dd[f[:,j]]+(grp[cc]!=G[:,None])*9+np.linalg.norm(uv[cc]-uv[t[i,0]][:,None],axis=2).clip(0,3)*.004;r[:,j]=cc[np.arange(len(cc)),cost.argmin(1)]
    ok=(r[:,0]!=r[:,1])&(r[:,1]!=r[:,2])&(r[:,0]!=r[:,2])&(grp[r[:,0]]==grp[r[:,1]])&(grp[r[:,1]]==grp[r[:,2]]);return r[ok]
def main():
    H={};pal='pal' in sys.argv[1:];jun='jun' in sys.argv[1:];mkt='mkt' in sys.argv[1:];tem='tem' in sys.argv[1:];AR='tfolk' if tem else 'jfolk' if jun else 'pfolk' if pal else 'sfolk' if mkt else 'folk'
    for nm in SPEC:
        if jun:
            if nm not in sys.argv[1:]:continue
        elif (SPEC[nm].get('set')=='tem')!=tem:continue
        elif tem:pass
        elif (SPEC[nm].get('set')=='mkt')!=mkt or mkt and nm not in sys.argv[1:] or (SPEC[nm].get('set')=='pal')!=pal:continue
        f=H_+nm+'_fin.pkl'
        if not os.path.exists(f):print('missing',nm);continue
        r=pickle.load(open(f,'rb'));t=r['t'];l=t.ravel();_,i=np.unique(l,return_index=True);od=l[np.sort(i)];mp=np.full(len(r['mu']),-1);mp[od]=np.arange(len(od));t=mp[t];rep=np.full(len(mp),-1);w=r['w'][od];
        for a,b in enumerate(w):
            if rep[b]<0:rep[b]=a
        w=rep[w];mu,uv,c,sky=r['mu'][od],r['uv'][od],r['c'][od],r['sky'][od];B=r['B'][:,od];lo=mu.min(0);sz=np.maximum(mu.max(0)-lo,1e-6);ul=uv.min(0);us=np.maximum(uv.max(0)-ul,1e-6);amp=np.abs(r['W']).max(0);K=len(B);bs=[]
        for k in range(K):a16=bool(amp[k]>.035);bs.append([comp(np.round(B[k]*(32767 if a16 else 127)).astype(np.int16 if a16 else np.int8)),int(a16)])
        dv=np.where(w!=np.arange(len(w)))[0];t1=far(mu,t,w,c,uv,.16)
        H[nm]=dict(nv=len(mu),ni=t.size,n1=t1.size,lo=lo.round(5).tolist(),sz=sz.round(6).tolist(),ul=ul.round(5).tolist(),us=us.round(6).tolist(),K=K,N=r['N'],W=[round(float(a),5) for a in r['W'].ravel()],st=round(r['stride'],3),h=round(r['h'],3),p=comp(X.q16(mu,lo,sz)),u=comp(np.round((uv-ul)/us*65535).astype(np.uint16)),c=comp(np.c_[np.round(X.col(c)*255),c[:,3]].astype(np.uint8)),s=comp(np.round(np.sqrt(sky)[:,None]*255).astype(np.uint8)),b=bs,i=zz(t),i1=zz(t1),nd=len(dv),da=zz(dv),db=zz(w[dv]))
        print(nm,len(mu),len(t),len(t1),K)
    h=json.dumps(H,separators=(',',':')).encode();h+=b' '*((-len(h))%4);raw=np.uint32(len(h)).tobytes()+h+b''.join(BUF);z=base64.b64encode(gzip.compress(raw,9,mtime=0));open(X.OUT+AR+'.txt','wb').write(z);print('raw %.1f MB, sent %.1f MB'%(len(raw)/1e6,len(z)/1e6))
if __name__=='__main__':main()
