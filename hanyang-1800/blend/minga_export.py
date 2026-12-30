import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work')
# The ordinary houses -> jongno/data/hou.txt (all types from the middle distance and from afar, with walls, floors and lamps) and one file for every type seen close (hma, hmb, ...). pack.py packs them.
# python3 minga_export.py hou|hma|hmb...|all
import sys,json,gzip,base64,pickle,numpy as np;sys.path.insert(0,ROOT+'/blend');import export as X
from scipy.spatial import cKDTree
from lib import GRAN
B=WORK+'/b/';OUT=ROOT+'/jongno/data/'
KIND='h0a h0b h1a h1b h2 h3 h4 h5 h6 h7 h8 h9 h10 h11'.split()
FILE={f'hm{chr(97+i)}':[k]+{'h7':['g7r','g7c','g7p','g7v'],'h8':['g8g','g8t','g8i','g8m'],'h9':['g9c','g9p','g9f','g9s']}.get(k,[]) for i,k in enumerate(KIND)}
LQ=[X.STEPS[0],X.STEPS[1],X.STEPS[7]]+[X.steps((6,120),(9,255))]*13
def light(L,fine=False): # fine: the plain values, for fields.py
    v=np.sqrt(np.clip(np.c_[L[:,0],L[:,1]/6,L[:,2:]],0,1))*255
    if fine:return np.round(v).astype(np.uint8)
    return np.stack([np.searchsorted((np.array(q)[1:]+np.array(q)[:-1])/2,v[:,k]) for k,q in enumerate(LQ)],1).astype(np.uint8)
def far(nm,P,N,C,T): # surface 21: straw from some way off, its courses drawn by the page; 22: yard wall of field stones, likewise
    if nm[-2]!='_':return
    y=np.floor(C[:,3]);w=(y%64==12)&(N[:,1]>-.75)&(P[:,1]>1.2);w=np.setdiff1d(np.nonzero(w)[0],T[~w[T].all(1)]);C[w,3]+=9
    if nm[2:-2] in('h1a','h2','h3','h4','h5','h11'):v=(np.ptp(P[T][:,:,1],axis=1)>.3)&((y==64+GRAN)&(abs(N[:,1])<.2))[T].all(1);C[np.unique(T[v]),3]+=22-GRAN
def model(nm): # own surfaces, repeated parts, light of both
    m=pickle.load(open(B+nm+'.pkl','rb'));p,n,u,c,t=m.arrays();L=np.load(B+nm+'.H.npy').copy();EX=m.expand() if m.inst else None
    ap,an=(np.concatenate([p,EX[0]]),np.concatenate([n,EX[1]])) if EX else(p,n);an=an/np.maximum(np.linalg.norm(an,axis=1,keepdims=True),1e-9)
    if nm[2]=='h': # what reaches into the ground is laid bare on a slope: it takes the light of the surface just above
        lo=ap[:,1]<.02;hi=np.nonzero(~lo&(ap[:,1]<1.6))[0];key=lambda i:np.c_[ap[i]*[1,.35,1],an[i]*1.2]
        if lo.any() and len(hi):L[np.nonzero(lo)[0]]=L[hi[cKDTree(key(hi)).query(key(lo))[1]]]
    if nm[-2]=='_': # simple roofs: a corner of the thatch hidden under the ridge must not darken the whole slope
        w=np.nonzero((np.floor(c[:,3])%64==12)&(n[:,1]>.2)&(p[:,1]>1.3))[0];g=L[w,0]>.55
        if g.any() and not g.all():key=lambda i:np.c_[p[i],n[i]*1.5];L[w[~g]]=L[w[g]][cKDTree(key(w[g])).query(key(w[~g]))[1]]
    if nm[2]=='h' and nm[-2]!='_':w=(np.floor(c[:,3])==65)&(abs(n[:,1])<.3)&(p[:,1]<1.9);L[np.nonzero(w)[0],0]=np.maximum(L[np.nonzero(w)[0],0],.2) # clay between the stones of a yard wall is never quite black
    p=X.apart(p,n,t);g={};k0=0;iv=EX[5] if EX else None;st=np.argsort(iv,kind='stable') if EX else None;cut=np.r_[0,np.cumsum(np.bincount(iv))] if EX else None
    for pn,ar,M,o,cc in m.inst:g.setdefault(pn,[]).append((ar,M,o,cc,np.arange(len(M))+k0));k0+=len(M)
    P=[p];N=[n];U=[u];C=[c];T=[t];Lo=[L[:len(p)]];k=len(p);nv=len(p);I={}
    for pn,q in g.items():
        ar=q[0][0];y=pn.endswith('^');M=np.concatenate([x[1] for x in q]);o=np.concatenate([x[2] for x in q]);cc=np.concatenate([x[3] for x in q]);ix=np.concatenate([x[4] for x in q]);v=len(ar[0])
        if len(M)*v<=2600 or len(M)<5: # a few copies: part of the surface itself
            for a,b,e,i in zip(M,o,cc,ix):
                P.append(ar[0]@a.T+b);z=ar[1]@(np.linalg.inv(a));N.append(z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-9));U.append(ar[2]);w=np.array(ar[3],float);w[:,:3]*=e;w[:,3]+=64*y;C.append(w);T.append(ar[4]+k);Lo.append(L[nv+st[cut[i]:cut[i+1]]]);k+=v
        else:I[pn]=(ar,M,o,cc,ix)
    if EX:
        w=L[nv:];nk=iv.max()+1;s=w[:,0]+w[:,3:].mean(1)*.5;mean=np.bincount(iv,s,nk)/np.bincount(iv,minlength=nk);up=(s>=mean[iv]*.98)+1e-6;A=np.stack([np.bincount(iv,w[:,j]*up,nk)/np.bincount(iv,up,nk) for j in range(w.shape[1])],1);A=X.boards(np.c_[A[:,0],A[:,3:8],A[:,1:3],A[:,8:]],{a:[(b[1],b[2])] for a,b in I.items()},[b[4] for b in I.values()]);A=np.c_[A[:,0],A[:,6:8],A[:,1:6],A[:,8:]]
    P,N,U,C,T,L=[np.concatenate(q) for q in(P,N,U,C,T,Lo)];far(nm,P,N,C,T);yd=np.floor(C[T[:,0],3]).astype(int)>=64;P[(P[:,1]<-.45)&(np.floor(C[:,3])<64),1]-=1.5;C[:,3]%=64;out={}
    for z,s in(('h',~yd),('y',yd)):
        t=T[s]
        if not len(t):continue
        f,t=np.unique(t,return_inverse=True);t=t.reshape(-1,3);G,od=X.geo(P[f],N[f],U[f],C[f],t);G['l']=X.comp(light(L[f],True)[od],'v');out[z]=G
    out['i']=[];
    for pn,(ar,M,o,cc,ix) in I.items():
        s=float(np.abs(M).max());th=np.linalg.norm(M.reshape(-1,3,3),axis=1).min();s_=max(s,min(X.STEP*.8,th/40)*32767);lo=o.min(0);sz=X.span(np.maximum(o.max(0)-lo,1e-4))
        G,_=X.geo(*ar,fine=True);out['i'].append(dict(g=G,y=int(pn.endswith('^')),n=len(M),s=s_,lo=lo.round(5).tolist(),sz=sz.round(6).tolist(),m=X.comp(np.round(M.reshape(-1,9)/s_*32767).astype(np.int16),'m'),o=X.comp(X.q16(o,lo,sz),'o'),c=X.comp(np.round(X.col(np.asarray(cc,float))*255).astype(np.uint8),'q'),l=X.comp(light(A[ix]),'w')))
    return m,out
def main(f):
    X.BUF.clear();H=dict(lq=LQ,lv=1,parts={}) # footings of the houses reach far down, for plots on a slope
    if f=='hou':
        H['far']={};H['info']={};H['ground']={}
        for k in KIND:
            H['far'][k]=[{q:g for q,g in model(f'H_{k}_{l}')[1].items() if q!='i'} for l in(1,2)]
        for k in [q for v in FILE.values() for q in v]:
            m=pickle.load(open(B+f'H_{k}.pkl','rb'));H['info'][k]=dict(col=[[*np.round(r,2).tolist(),y] for r,y in zip(m.col,m.cy)],fl=[[*np.round(r,3).tolist(),y] for r,y in zip(m.fl,m.fy)],lamps=np.round(np.array(m.lamps).reshape(-1,4)[:,:3],2).tolist() if m.lamps else [])
            if k[0]=='h':F=np.load(B+f'H_{k}.F.npy');g=np.c_[F[...,0].ravel(),F[...,1].ravel()/6,F[...,2].ravel(),F[...,3:].max(-1).ravel()];H['ground'][k]=[X.comp(np.round(np.sqrt(np.clip(g,0,1))*255).astype(np.uint8),'g'),len(F)]
    else:
        for k in FILE[f]:H['parts'][k]=model(f'H_{k}')[1]
    body=X.layout();h=json.dumps(H,separators=(',',':'),default=X.Place.__json__).encode();h+=b' '*((-len(h))%4);raw=np.uint32(len(h)).tobytes()+h+body;open(OUT+f+'.txt','wb').write(base64.b64encode(gzip.compress(raw,1,mtime=0)));print(f,len(raw),flush=True)
if __name__=='__main__':
    for f in (['hou',*FILE] if sys.argv[1:]==['all'] else sys.argv[1:]):main(f)
