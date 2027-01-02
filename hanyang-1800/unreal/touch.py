"""Models as Unreal gets them. load(name) reads $HANYANG_WORK/b/<name>.pkl and puts right what only this version has: straw sacks instead of round bales (in the whole city), quieter clay walls, plainer bundles in the back rooms. The web version keeps its own baked models."""
import os,sys,pickle,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend');B=os.environ.get('HANYANG_WORK',ROOT+'/work')+'/b/'
from lib import GLAZE as GLZ,lin
SHEET2=2816 # first row of the second sheet of boards; the first goes to row 3010
POND=np.array(lin('#1a2a24'))[:3]
def layers(c):l=np.floor(c[:,3]).astype(int);return np.where(l>=200,l-200,np.where(l>=64,l-64,l))
def whole(m):
    if isinstance(m,tuple):return tuple(np.asarray(a) for a in m[:5])
    p,n,u,c,t=m.arrays();e=m.expand()
    if e:P,N,U,C,T,_=e;t=np.concatenate([t,T+len(p)]) if len(p) else T;p=np.concatenate([p,P]);n=np.concatenate([n,N]);u=np.concatenate([u,U]);c=np.concatenate([c,C])
    return p,np.where(np.isfinite(n),n,[0.,1,0]),u,c,t.astype(np.int64)
def resack(k,m): # the old round bales become stacks of tied straw sacks
    import straw as St
    O=np.concatenate([i[3] for i in m.inst if i[0]=='sack']);m.inst=[i for i in m.inst if i[0]!='sack'];m.rg=np.random.default_rng(12)
    if k in('p_cart','D_crt'):
        from lib import rotm,lin
        p=O[:3];d=(p[2]-p[0])/np.linalg.norm(p[2]-p[0]);a=float(np.arctan2(-d[1],d[2])) # the bed of the cart leans
        for j,(b,n) in enumerate(((p[0],3),((p[0]+p[1])/2,2))):
            for i in range(n):q=b+d*i*.50+np.array([0,.205*j,0]);m.scatter(St.seom(i+2*j),[rotm(m.rg.normal(0,.04)+np.pi*(i%2),0)@np.eye(3) if abs(a)<.02 else rotm(0,a)@rotm(m.rg.normal(0,.04))],[q],.08,cols=[lin(St.SK[(i+j)%5])])
        return m
    y0=O[:,1].min();back=O[O[:,2]<.3];x=back[:,0];cut=np.sort(x);g=cut[np.argmax(np.diff(cut))]+.01
    for s in(back[x<g],back[x>=g]):St.heapseom(m,(s[:,0].min()+s[:,0].max())/2,s[:,2].mean()-.05,y0,3,1,3);St.heapseom(m,(s[:,0].min()+s[:,0].max())/2+.02,s[:,2].mean()-.55,y0,3,1,3)
    f=O[O[:,2]>=.3];St.heapseom(m,f[:,0].mean(),f[0,2],y0,3,1,2);return m
def restack(m): # the round-ended bales of the store rooms, yards and boats: the same tied sacks, in piles of the same size
    import straw as St
    for _,_,M,O,*_ in [i for i in m.inst if i[0]=='bale']:
        x=np.asarray(M)[:,:,0].sum(0);a=float(np.arctan2(-x[2],x[0]));c,s=np.cos(a),np.sin(a);O=np.asarray(O);p=O[:,0]*c-O[:,2]*s;q=O[:,0]*s+O[:,2]*c;e=(np.ptp(p)+.8,np.ptp(q)+.42);X=(p.min()+p.max())/2;Z=(q.min()+q.max())/2
        St.heapseom(m,X*c+Z*s,-X*s+Z*c,O[:,1].min(),max(1,round(e[0]/.875)),max(1,round(e[1]/.545)),max(1,round((np.ptp(O[:,1])+.33)/.2)),turn=a)
    m.inst=[i for i in m.inst if i[0]!='bale'];return m
def outline(p,n,c,t,nu=121,nv=161): # the white Buddha is a grid of points cut off at its edge: round off the steps of that edge
    i=np.where(layers(c)==6)[0][:nu*nv];g=p[i].reshape(nu,nv,3).copy();F=np.pad(g[...,2]>-.06,1);nb=[(a,b) for a in(-1,0,1) for b in(-1,0,1) if a or b];N=lambda M,a,b:M[1+a:M.shape[0]-1+a,1+b:M.shape[1]-1+b]
    f=F[1:-1,1:-1];E=f&~np.all([N(F,a,b) for a,b in nb],0);Q=g[...,:2].copy();B=np.pad(E,1)
    for _ in range(14):
        P_=np.pad(Q,((1,1),(1,1),(0,0)),'edge');w=sum(N(B,a,b) for a,b in nb)[...,None];m=sum(N(P_,a,b)*N(B,a,b)[...,None] for a,b in nb)/np.maximum(w,1);Q=np.where(E[...,None]&(w>1),.4*Q+.6*m,Q)
    for _ in range(3): # the points next to the edge follow it, so that no face folds over
        P_=np.pad(Q,((1,1),(1,1),(0,0)),'edge');m=sum(N(P_,a,b) for a,b in nb)/8;near=f&~E&np.any([N(B,a,b) for a,b in nb],0);Q=np.where(near[...,None],.5*Q+.5*m,Q)
    a_,b_=np.where(E);z=np.argwhere(~f);q=np.hypot(z[:,:1]-a_[None],z[:,1:]-b_[None]);w=q.argmin(1);q=q.min(1);z=z[q<2.3];w=w[q<2.3];Q[z[:,0],z[:,1]]=Q[a_[w],b_[w]] # the sides go straight back into the rock
    g[...,:2]=Q;p=p.copy();p[i]=g.reshape(-1,3);h=np.zeros_like(p);t_=t[np.isin(t[:,0],i)];x=np.cross(p[t_[:,1]]-p[t_[:,0]],p[t_[:,2]]-p[t_[:,0]])
    for j in range(3):np.add.at(h,t_[:,j],x)
    l=np.linalg.norm(h[i],axis=1);s_=np.sign((h[i]*n[i]).sum())or 1.;n=n.copy();n[i]=np.where(l[:,None]>1e-9,h[i]*s_/np.maximum(l,1e-9)[:,None],n[i]);return p,n
def ends(p,n,u,c,t): # vegetable beds: the earth slopes down at both ends, where one could look into the hollow bed
    i=np.where((layers(c)==10)&(np.abs(np.abs(p[:,2])-3)<1e-3))[0].reshape(-1,5);P,N,U,C,T=[p],[n],[u],[c],[t];o=len(p)
    for r in i:
        s=np.sign(p[r[0],2]);a=p[r].astype(float);b=a*[1,0,1]+np.array([0,-.10,.26*s]);q=np.concatenate([a,b]);m=np.tile([0,.86,.51*s],(10,1));g=np.arange(4);f=np.r_[np.c_[g,g+5,g+1],np.c_[g+1,g+5,g+6]]
        if np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]])[1]<0:f=f[:,::-1]
        P.append(q);N.append(m);U.append(np.concatenate([u[r],u[r]+[0,.17*s]]));C.append(np.concatenate([c[r],c[r]]));T.append(f+o);o+=10
    return [np.concatenate(v) for v in(P,N,U,C,T)]
def shut(p,n,u,c,t): # the cliffs are open shells; from every open edge a face goes straight down, or one looks into the hollow rock from behind
    p,n,u,c=[np.asarray(a,float) for a in(p,n,u,c)];_,w=np.unique(p.round(3),axis=0,return_inverse=True);e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);q=np.sort(w.ravel()[e],1);_,i,m=np.unique(q[:,0]*10**7+q[:,1],return_index=True,return_counts=True);e=e[i[m==1]];y0=p[:,1].min();e=e[(p[e][:,:,1]>y0+.1).any(1)]
    d=np.linalg.norm(p[t[:,1]]-p[t[:,0]],axis=1);f=float(np.median(np.linalg.norm(u[t[:,1]]-u[t[:,0]],axis=1)/np.maximum(d,1e-6)));a,b=p[e[:,0]],p[e[:,1]];k=len(e);g=lambda v:np.c_[v[:,0],np.full(k,y0),v[:,2]];P=np.concatenate([a,b,g(a),g(b)]);N=np.cross(a-b,[0,1.,0]);N/=np.maximum(np.linalg.norm(N,axis=1),1e-6)[:,None];C=c[np.r_[e[:,0],e[:,1],e[:,0],e[:,1]]].copy();C[2*k:,:3]*=.7;j=np.arange(k)+len(p)
    o=p.mean(0);N*=np.where(((a+b)/2-o)@[1,0,0]*N[:,0]+((a+b)/2-o)@[0,0,1]*N[:,2]<0,-1,1)[:,None];T=np.concatenate([np.c_[j+k,j,j+2*k],np.c_[j+k,j+2*k,j+3*k]]);x=np.cross(P[T[:,1]-len(p)]-P[T[:,0]-len(p)],P[T[:,2]-len(p)]-P[T[:,0]-len(p)]);r=(x*np.tile(N,(2,1))).sum(1)<0;T[r]=T[r][:,::-1]
    return np.concatenate([p,P]),np.concatenate([n,np.tile(N,(4,1))]),np.concatenate([u,np.c_[P[:,0]+P[:,2],P[:,1]]*f]),np.concatenate([c,C]),np.concatenate([t,T])
def buried(p,t,l): # without the ends of platform stones that lie a few millimetres behind the next stone at a corner: they showed as black patches
    q=p[t];x=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);r=np.linalg.norm(x,axis=1);x/=r[:,None]+1e-12;out=np.zeros(len(t),bool)
    for a in(0,2):
        for s in(1,-1):
            w=np.where((l[t[:,0]]==5)&(x[:,a]*s>.999)&(r>.02))[0];P=q[w][:,:,[1,2-a]];o=q[w][:,:,a].mean(1)*s
            for i,f in enumerate(w):
                j=np.where((o>o[i]+1e-5)&(o<o[i]+.007))[0]
                if not len(j):continue
                pt=P[i]*.94+P[i].mean(0)*.06;A,B,C=P[j,0],P[j,1],P[j,2];side=lambda U,V,z:(V[:,0]-U[:,0])*(z[1]-U[:,1])-(V[:,1]-U[:,1])*(z[0]-U[:,0])
                out[f]=all(any(((side(A,B,z)>=0)==(side(B,C,z)>=0))&((side(B,C,z)>=0)==(side(C,A,z)>=0))) for z in pt)
    return t[~out]
def load(k):
    m=pickle.load(open(B+k+'.pkl','rb'))
    if not isinstance(m,tuple) and any(i[0]=='bale' for i in m.inst):m.rg=np.random.default_rng(sum(map(ord,k)));m=restack(m)
    if k in('g_grain','p_cart','D_crt'):m=resack(k,m)
    p,n,u,c,t=whole(m);c=np.array(c,float);u=np.asarray(u);l=layers(c) if len(c) else np.zeros(0);b=t[(l==42)[t[:,0]]&(u[t][:,:,1].max(1)*1036>3010)].ravel() if len(c) else []
    if len(b):b=np.unique(b);u=u.copy();u[b,1]=(u[b,1]*1036-SHEET2)/(3456-SHEET2);assert u[b,1].min()>-.001,k;c[b,3]+=1 # the newer boards are on a sheet of their own, surface 43
    w=(layers(c)==GLZ)&(np.abs(c[:,:3]-POND).max(1)<.006)&(n[:,1]>.9)&(p[:,1]<-.25) if len(c) else []
    if np.any(w): # ponds get the water of the streams
        f=t[w[t].all(1)];f=f[np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)>.2];c[f.ravel()]=[.10,.11,.075,353.]
    if k in('Sr_jjg','Ne_jjw'):t=buried(np.asarray(p,float),np.asarray(t),layers(c))
    if k in('B_vgt','K_vgt','K_hbd'):p,n,u,c,t=ends(*[np.asarray(a) for a in(p,n,u,c,t)])
    if k in('Hk_cla','Hk_clb'):p,n,u,c,t=shut(p,n,u,c,t)
    if k=='Jh_okb':p,n=outline(np.asarray(p,float),np.asarray(n,float),c,t)
    if k[:2] in('M_','U_','P_','A_','T_','W_','F_','C_'):return p,n,u,c,t
    l=layers(c);w=l==7;c[w,:3]*=[.76,1.,1.42] # clay walls: greyer, as Seoul's weathered granite soil
    if k[:2]=='g_':
        w=(l==12)&(p[:,2]<-1.7)&(p[:,1]>.6);g=(c[w,:3]@[.3,.6,.1])[:,None];c[w,:3]=(g*np.array([1.05,.95,.76])*.72+c[w,:3]*.14)*(.85+.15*np.sin(p[w,1:2]*31+p[w,:1]*23)) # bundles tied up in plain wrapping cloth
    return p,n,u,c,t
def grown(k): # what grows on the ground of the whole city (made by land.py): one number for each point, or nothing
    m=pickle.load(open(B+k+'.pkl','rb'));return np.asarray(m[5]) if isinstance(m,tuple) and len(m)>5 else None
