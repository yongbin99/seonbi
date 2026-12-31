"""Models as Unreal gets them. load(name) reads $HANYANG_WORK/b/<name>.pkl and puts right what only this version has: straw sacks instead of round bales, quieter clay walls, plainer bundles in the back rooms. The web version keeps its own baked models."""
import os,sys,pickle,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend');B=os.environ.get('HANYANG_WORK',ROOT+'/work')+'/b/'
from lib import GLAZE as GLZ,lin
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
    if k=='p_cart':
        from lib import rotm,lin
        p=O[:3];d=(p[2]-p[0])/np.linalg.norm(p[2]-p[0]);a=float(np.arctan2(-d[1],d[2])) # the bed of the cart leans
        for j,(b,n) in enumerate(((p[0],3),((p[0]+p[1])/2,2))):
            for i in range(n):q=b+d*i*.50+np.array([0,.205*j,0]);m.scatter(St.seom(i+2*j),[rotm(m.rg.normal(0,.04)+np.pi*(i%2),0)@np.eye(3) if abs(a)<.02 else rotm(0,a)@rotm(m.rg.normal(0,.04))],[q],.08,cols=[lin(St.SK[(i+j)%5])])
        return m
    y0=O[:,1].min();back=O[O[:,2]<.3];x=back[:,0];cut=np.sort(x);g=cut[np.argmax(np.diff(cut))]+.01
    for s in(back[x<g],back[x>=g]):St.heapseom(m,(s[:,0].min()+s[:,0].max())/2,s[:,2].mean()-.05,y0,3,1,3);St.heapseom(m,(s[:,0].min()+s[:,0].max())/2+.02,s[:,2].mean()-.55,y0,3,1,3)
    f=O[O[:,2]>=.3];St.heapseom(m,f[:,0].mean(),f[0,2],y0,3,1,2);return m
def load(k):
    m=pickle.load(open(B+k+'.pkl','rb'))
    if k in('g_grain','p_cart'):m=resack(k,m)
    p,n,u,c,t=whole(m);c=np.array(c,float);w=(layers(c)==GLZ)&(np.abs(c[:,:3]-POND).max(1)<.006)&(n[:,1]>.9)&(p[:,1]<-.25) if len(c) else []
    if np.any(w): # ponds get the water of the streams
        f=t[w[t].all(1)];f=f[np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)>.2];c[f.ravel()]=[.10,.11,.075,353.]
    if k[:2] in('M_','U_','P_','A_','T_','W_','F_','C_'):return p,n,u,c,t
    l=layers(c);w=l==7;c[w,:3]*=[.76,1.,1.42] # clay walls: greyer, as Seoul's weathered granite soil
    if k[:2]=='g_':
        w=(l==12)&(p[:,2]<-1.7)&(p[:,1]>.6);g=(c[w,:3]@[.3,.6,.1])[:,None];c[w,:3]=(g*np.array([1.05,.95,.76])*.72+c[w,:3]*.14)*(.85+.15*np.sin(p[w,1:2]*31+p[w,:1]*23)) # bundles tied up in plain wrapping cloth
    return p,n,u,c,t
def grown(k): # what grows on the ground of the whole city (made by land.py): one number for each point, or nothing
    m=pickle.load(open(B+k+'.pkl','rb'));return np.asarray(m[5]) if isinstance(m,tuple) and len(m)>5 else None
