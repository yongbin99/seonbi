# small position-based cloth solver + mesh helpers
import numpy as np,math
from numba import njit
from scipy.spatial import cKDTree
from mh import tris,normals
@njit(cache=True,fastmath=True)
def _solve(x,v,w,e,L,ks,pt,pn,th,hasc,g,dt,damp,it,floor,maxv):
    n=len(x);q=x.copy()
    for i in range(n):
        if w[i]>0:
            v[i,1]-=g*dt
            s=math.sqrt(v[i,0]**2+v[i,1]**2+v[i,2]**2)
            k=min(1.,maxv/(s+1e-9))
            for c in range(3):v[i,c]*=k*damp;x[i,c]+=v[i,c]*dt
    for _ in range(it):
        for k in range(len(e)):
            a=e[k,0];b=e[k,1];W=w[a]+w[b]
            if W==0:continue
            dx=x[b,0]-x[a,0];dy=x[b,1]-x[a,1];dz=x[b,2]-x[a,2];l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9
            s=(l-L[k])/l/W*(ks[k] if l>L[k] else ks[k]*.55)
            x[a,0]+=dx*s*w[a];x[a,1]+=dy*s*w[a];x[a,2]+=dz*s*w[a];x[b,0]-=dx*s*w[b];x[b,1]-=dy*s*w[b];x[b,2]-=dz*s*w[b]
        for i in range(n):
            if w[i]==0:continue
            if hasc[i]:
                d=(x[i,0]-pt[i,0])*pn[i,0]+(x[i,1]-pt[i,1])*pn[i,1]+(x[i,2]-pt[i,2])*pn[i,2]-th[i]
                if d<0:
                    for c in range(3):x[i,c]-=d*pn[i,c]
                    fr=.35
                    for c in range(3):x[i,c]+=(q[i,c]-x[i,c])*fr*.3
            if x[i,1]<floor:x[i,1]=floor;x[i,0]+=(q[i,0]-x[i,0])*.4;x[i,2]+=(q[i,2]-x[i,2])*.4
    for i in range(n):
        for c in range(3):v[i,c]=(x[i,c]-q[i,c])/dt
def edges(t,x,bend=.18):
    E={};op={}
    for a,b,c in t:
        for i,j,k in((a,b,c),(b,c,a),(c,a,b)):
            q=(min(i,j),max(i,j));E[q]=1;op.setdefault(q,[]).append(k)
    e=list(E);n=len(e);b=[(min(o),max(o)) for o in op.values() if len(o)==2 and o[0]!=o[1]];return np.array(e+b),np.r_[np.ones(n),np.full(len(b),bend)],n
def drape(x0,t,fixed,body,steps=220,rest=None,scale=1.0,thick=.006,floor=-1,g=9.8,bend=.18,damp=.985,it=14,wfix=None,seed=1,restlen=None):
    """body: (points,normals). rest: reference geometry whose edge lengths are kept (times scale)."""
    x=x0.copy();e,ks,n=edges(t,x,bend);r=x0 if rest is None else rest;L=np.linalg.norm(r[e[:,0]]-r[e[:,1]],axis=1)
    if restlen is not None:L=restlen(e,L,n)
    L=L*scale;w=np.ones(len(x));w[fixed]=0;v=np.zeros_like(x);rg=np.random.default_rng(seed);o=np.r_[rg.permutation(n),n+rg.permutation(len(e)-n)];e=e[o].astype(np.int64);L=L[o];ks=ks[o]
    T=cKDTree(body[0]);th=np.broadcast_to(np.asarray(thick,float),(len(x),)).copy();dt=1/90
    for s in range(steps):
        if s%2==0:
            d,i=T.query(x,k=3,workers=1);wt=1/(d+1e-3);wt/=wt.sum(1,keepdims=True);pn=np.einsum('ij,ijk->ik',wt,body[1][i]);pn/=np.maximum(np.linalg.norm(pn,axis=1,keepdims=True),1e-9);pt=np.einsum('ij,ijk->ik',wt,body[0][i]);has=d[:,0]<.09
        _solve(x,v,w,e,L,ks,pt,pn,th,has,g,dt,damp if s<steps*.75 else .9,it,floor,2.5)
    return x
def smooth(x,t,k=1,lam=.5,fixed=None):
    n=len(x);import scipy.sparse as sp
    i=np.r_[t[:,0],t[:,1],t[:,2],t[:,1],t[:,2],t[:,0]];j=np.r_[t[:,1],t[:,2],t[:,0],t[:,0],t[:,1],t[:,2]];A=sp.coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    x=x.copy()
    for _ in range(k):
        y=x+lam*(A@x/d[:,None]-x)
        if fixed is not None:y[fixed]=x[fixed]
        x=y
    return x
def subdiv(v,q,attrs=()):
    """split quads in 4 (bilinear); returns verts, quads, attrs"""
    E={};nv=[v];at=[[a] for a in attrs];n=len(v);ev=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in E:E[k]=n+len(ev);ev.append(k)
        return E[k]
    Q=[];fc=[]
    m=[(mid(a,b),mid(b,c),mid(c,d),mid(d,a)) for a,b,c,d in q];n2=n+len(ev)
    for f,((a,b,c,d),(e,g,h,i)) in enumerate(zip(q,m)):
        z=n2+f;Q+=[(a,e,z,i),(e,b,g,z),(z,g,c,h),(i,z,h,d)]
    ev=np.array(ev);r=lambda x:np.concatenate([x,(x[ev[:,0]]+x[ev[:,1]])/2,x[q].mean(1)]);return r(v),np.array(Q),[r(a) for a in attrs]
def compact(q,*a):
    u,i=np.unique(q,return_inverse=True);return i.reshape(q.shape),u
def ao(x,t,k=9,s=1.0):
    """creases are darker: compare with a smoothed copy"""
    n=normals(x,t);r=np.ones(len(x))
    for it,g in((3,22),(k,9),(k*3,4)):r-=np.clip(np.einsum('ij,ij->i',smooth(x,t,it)-x,n)*g*s,-.12,.45)
    return np.clip(r,.35,1.0)
