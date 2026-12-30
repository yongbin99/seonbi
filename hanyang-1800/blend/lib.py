import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Modelling kit for the close-up quarter. Game axes: x east, y up, z south (building front = +z). Metres.
import numpy as np,math
PI=math.pi
CLAY,BEAM,PLANK,FINE,PAINT,GRAN,LIME,EARTHW,HANJI,EARTH,EARTH2,MAT,CLOTH,BRONZE,STONE,GLAZE=range(16);ART,GLOW,HART=40,41,42
SC=[1.1,1.5,1.5,1.3,1.5,1.5,2.4,1.8,1.2,2.4,3.0,1.28,.45,1.0,1.6,.8]
def lin(h):
    if not isinstance(h,str):return np.asarray(h,float)
    c=np.array([int(h[i:i+2],16) for i in(1,3,5)])/255 if len(h)==7 else np.array([int(h[i]*2,16) for i in(1,2,3)])/255
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def rotm(a,b=0,c=0): # yaw about y, then pitch about x, then roll about z (matches the page's G.push)
    ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c)
    Y=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]);X=np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]]);Z=np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]]);return Y@X@Z
def frame(d,up=(0,1,0)): # columns: side, normal, direction
    d=np.asarray(d,float);d=d/np.linalg.norm(d);s=np.cross(up,d);n=np.linalg.norm(s)
    if n<1e-6:s=np.cross((1,0,0),d);n=np.linalg.norm(s)
    s/=n;return np.stack([s,np.cross(d,s),d],1)
def axis(h,b,seg): # sample positions along one side of a box: edge, bevel, inner points
    n=max(1,int(math.ceil((2*h-2*b)/seg)));return np.r_[-h,np.linspace(-h+b,h-b,n+1),h]
class Mesh:
    def __init__(s,seed=1,lod=0):s.p=[];s.n=[];s.u=[];s.c=[];s.t=[];s.k=0;s.st=[(np.eye(3),np.zeros(3))];s.rg=np.random.default_rng(seed);s.lod=lod;s.col=[];s.fl=[];s.spots=[];s.lamps=[];s.jit=.07;s.inst=[]
    # ---- transform stack
    def push(s,x=0,y=0,z=0,a=0,b=0,c=0,R=None):
        A,t=s.st[-1];B=rotm(a,b,c) if R is None else R;s.st.append((A@B,A@np.array([x,y,z],float)+t));return s
    def pop(s):s.st.pop()
    def __enter__(s):return s
    def __exit__(s,*a):s.pop()
    def add(s,p,n,u,t,mat,tint=None,raw=False):
        if len(p)==0:return
        p=np.asarray(p,float);n=np.asarray(n,float);t=np.asarray(t,np.int64);u=np.asarray(u,float)
        f=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);q=(f*n[t].sum(1)).sum(1)<0;t=np.where(q[:,None],t[:,::-1],t);t=t[np.linalg.norm(f,axis=1)>1e-10]
        if mat[0]<16:u=u-np.floor(u.min(0))
        A,o=s.st[-1];L,h=mat[0],mat[1];j=1 if raw else 1+s.rg.uniform(-s.jit,s.jit)
        s.p.append(np.asarray(p,float)@A.T+o);s.n.append(np.asarray(n,float)@A.T);s.u.append(np.asarray(u,float));c=np.empty((len(p),4));c[:,:3]=np.clip(lin(h)*j,0,8) if tint is None else tint;c[:,3]=L;s.c.append(c);s.t.append(np.asarray(t,np.int64)+s.k);s.k+=len(p)
    def grid(s,P,U,mat,flip=False,N=None,cu=False): # P[i,j,3] surface, smooth normals
        P=np.asarray(P,float);a,b=P.shape[:2]
        if N is None:
            du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1)
            if cu:du[0]=du[-1]=(P[1]-P[0]+P[-1]-P[-2])/2
            N=np.cross(du,dv);l=np.linalg.norm(N,axis=2,keepdims=True)
            bad=l[...,0]<1e-12
            if bad.any():
                m=N.reshape(-1,3).sum(0);N[bad]=m/(np.linalg.norm(m)+1e-9);l=np.linalg.norm(N,axis=2,keepdims=True)
            N=N/np.maximum(l,1e-12)
        i=np.arange((a-1)*b).reshape(a-1,b)[:,:-1].ravel();t=np.r_[np.c_[i,i+b,i+b+1],np.c_[i,i+b+1,i+1]]
        if flip:N=-N;t=t[:,::-1]
        s.add(P.reshape(-1,3),N.reshape(-1,3),np.asarray(U,float).reshape(-1,2),t,mat)
    # ---- rounded box between two corners; the grain (v) follows the longest side unless told
    def box(s,x0,y0,z0,x1,y1,z1,mat,b=.006,seg=.5,ax=None,skip='',uv=None):
        c=np.array([x0+x1,y0+y1,z0+z1])/2;h=np.abs(np.array([x1-x0,y1-y0,z1-z0]))/2;b=min(b,h.min()*.49);sc=SC[mat[0]] if mat[0]<16 else 1;g=int(np.argmax(h)) if ax is None else ax;o=s.rg.random(2) if uv is None else uv
        if s.lod:b=0
        for d in range(3):
            i,j=[k for k in range(3) if k!=d];gv=g if g!=d else (j if h[j]>=h[i] else i);gu=[k for k in(i,j) if k!=gv][0]
            for sg in(-1,1):
                if 'xyz'[d]+('-' if sg<0 else '+') in skip:continue
                if b>0:A=axis(h[gu],b,seg);B=axis(h[gv],b,seg)
                else:A=np.linspace(-h[gu],h[gu],1+max(1,int(math.ceil(2*h[gu]/seg))));B=np.linspace(-h[gv],h[gv],1+max(1,int(math.ceil(2*h[gv]/seg))))
                p=np.zeros((len(A),len(B),3));p[...,gu]=A[:,None];p[...,gv]=B[None];p[...,d]=sg*h[d];n=np.zeros_like(p);n[...,d]=sg
                if b>0:
                    q=np.clip(p,-(h-b),h-b);r=p-q;l=np.linalg.norm(r,axis=2,keepdims=True);n=r/l;p=q+n*b
                U=np.stack([(A[:,None]+h[gu]+(d*1.7+sg)*.13)/sc+o[0]+0*B[None],(B[None]+h[gv])/sc+o[1]+0*A[:,None]],-1)
                w=np.cross(np.eye(3)[gu],np.eye(3)[gv])[d]*sg;s.grid(p+c,U,mat,flip=False,N=n) if w>0 else s._gridf(p+c,U,mat,n)
    def _gridf(s,P,U,mat,N):
        a,b=P.shape[:2];i=np.arange((a-1)*b).reshape(a-1,b)[:,:-1].ravel();t=np.r_[np.c_[i,i+b+1,i+b],np.c_[i,i+1,i+b+1]];s.add(P.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),t,mat)
    def beam(s,a,b,w,h,mat,bv=.012,seg=.5,roll=0,top=False): # squared timber from a to b, w wide h high (centre line, or top line)
        a=np.asarray(a,float);b=np.asarray(b,float);l=np.linalg.norm(b-a);F=frame(b-a);s.push(*a,R=F@rotm(0,0,roll));y1=0 if top else h/2;s.box(-w/2,y1-h,0,w/2,y1,l,mat,bv,seg,ax=2);s.pop()
    def tube(s,pts,r,mat,n=10,cap=True,seg=None,sc=None,prof=None): # swept round section; r scalar or per point
        P=np.asarray(pts,float)
        if seg:
            q=[P[0]]
            for a,b in zip(P[:-1],P[1:]):
                m=max(1,int(math.ceil(np.linalg.norm(b-a)/seg)));q+=[a+(b-a)*(k+1)/m for k in range(m)]
            rr=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r));P=np.array(q);r=rr
        r=np.atleast_1d(np.asarray(r,float));r=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(r)),r) if len(r)>1 else np.full(len(P),r[0]);T=np.gradient(P,axis=0);F=frame(T[0]);R=[];sc=sc or(SC[mat[0]] if mat[0]<16 else 1)
        for k in range(len(P)):
            d=T[k]/(np.linalg.norm(T[k])+1e-12);x=F[:,0]-d*(F[:,0]@d);x/=np.linalg.norm(x);F=np.stack([x,np.cross(d,x),d],1);R.append(F)
        th=np.linspace(0,2*PI,n+1);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];o=s.rg.random(2);G=np.empty((n+1,len(P),3));U=np.empty((n+1,len(P),2))
        for k in range(len(P)):G[:,k]=P[k]+r[k]*(np.cos(th)[:,None]*R[k][:,0]+np.sin(th)[:,None]*R[k][:,1]);U[:,k,0]=th*r.mean()/sc+o[0];U[:,k,1]=L[k]/sc+o[1]
        s.grid(G,U,mat,cu=True)
        if cap:
            for k,sg in((0,-1),(len(P)-1,1)):
                if r[k]<1e-4:continue
                nn=R[k][:,2]*sg;q=np.r_[[P[k]],G[:-1,k]];u=np.r_[[[0,0]],np.c_[np.cos(th[:-1]),np.sin(th[:-1])]*r[k]/sc]+o;i=np.arange(n)+1;j=(i%n)+1;s.add(q,np.tile(nn,(n+1,1)),u,np.c_[0*i,i,j] if sg>0 else np.c_[0*i,j,i],mat)
    def lathe(s,prof,mat,n=24,x=0,y=0,z=0,sc=None,wob=0): # prof [(r,y)...]; corners are kept sharp by doubling points in the list
        pr=np.asarray(prof,float);q_=np.r_[pr,[[0,pr[-1,1]],[0,pr[0,1]]]];pr=pr[::-1] if (q_[:,0]*np.roll(q_[:,1],-1)-np.roll(q_[:,0],-1)*q_[:,1]).sum()<-1e-9 else pr;n=n if not s.lod else max(8,n//3);th=np.linspace(0,2*PI,n+1);sc=sc or(SC[mat[0]] if mat[0]<16 else 1);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))];o=s.rg.random(2)
        cut=[0]+[i for i in range(1,len(pr)) if L[i]-L[i-1]<1e-9]+[len(pr)];w=1+wob*np.sin(th*2+s.rg.random()*6);w[-1]=w[0]
        for a,b in zip(cut[:-1],cut[1:]):
            q=pr[a:b]
            if len(q)<2:continue
            G=np.stack([x+q[None,:,0]*np.sin(th)[:,None]*w[:,None],y+np.tile(q[:,1],(n+1,1)),z+q[None,:,0]*np.cos(th)[:,None]*w[:,None]],-1);R=max(.05,pr[:,0].max())
            U=np.stack([np.tile(th[:,None]*R/sc+o[0],(1,len(q))),np.tile(L[a:b]/sc+o[1],(n+1,1))],-1);s.grid(G,U,mat,cu=True)
    def poly(s,pts,th,mat,b=.006): # flat outline (x,y) counter-clockwise, extruded +-th/2 in z, with a chamfer; concave outlines are ear-cut
        q=np.asarray(pts,float);n=len(q);e=np.roll(q,-1,0)-q;l=np.linalg.norm(e,axis=1);nn=np.c_[e[:,1],-e[:,0]]/l[:,None];m=nn+np.roll(nn,1,0);m/=np.maximum((m*m).sum(1,keepdims=True)/2,.5);t=earcut(q);sc=SC[mat[0]] if mat[0]<16 else 1;o=s.rg.random(2)
        if s.lod:b=0
        for sg in(1,-1):
            i=q-m*b;s.add(np.c_[i,np.full(n,sg*th/2)],np.tile([0,0,sg],(n,1)),i/sc+o,t if sg>0 else t[:,::-1],mat)
            if b:
                k=np.arange(n);j=(k+1)%n;P=np.r_[np.c_[i,np.full(n,sg*th/2)],np.c_[q,np.full(n,sg*(th/2-b))]];mm=m/np.linalg.norm(m,axis=1,keepdims=True);N=np.tile(np.c_[mm*.7,np.full(n,sg*.7)],(2,1));T=np.r_[np.c_[k,k+n,j+n],np.c_[k,j+n,j]];s.add(P,N,np.r_[i,q]/sc+o,T if sg>0 else T[:,::-1],mat)
        L=np.r_[0,np.cumsum(l)]
        for k in range(n):
            a,c=q[k],q[(k+1)%n];z=th/2-b;s.add([[*a,z],[*a,-z],[*c,-z],[*c,z]],[[*nn[k],0]]*4,np.array([[z,L[k]],[-z,L[k]],[-z,L[k+1]],[z,L[k+1]]])/sc+o,[[0,1,2],[0,2,3]],mat,raw=True)
    def quad(s,a,b,c,d,mat,uv=None,seg=.5,bend=None): # a b c d counter-clockwise seen from the front
        a,b,c,d=[np.asarray(v,float) for v in(a,b,c,d)];nu=max(1,int(math.ceil(max(np.linalg.norm(b-a),np.linalg.norm(c-d))/seg)));nv=max(1,int(math.ceil(max(np.linalg.norm(d-a),np.linalg.norm(c-b))/seg)));u=np.linspace(0,1,nu+1)[:,None,None];v=np.linspace(0,1,nv+1)[None,:,None];P=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v
        if uv is None:sc=SC[mat[0]] if mat[0]<16 else 1;o=s.rg.random(2);U=np.concatenate([u*np.linalg.norm(b-a)/sc+o[0]+0*v,v*np.linalg.norm(d-a)/sc+o[1]+0*u],2)
        else:x0,y0,x1,y1=uv;U=np.concatenate([x0+(x1-x0)*u+0*v,y0+(y1-y0)*v+0*u],2)
        if bend is not None:P=bend(P,u[...,0],v[...,0])
        s.grid(P,U,mat)
    # many copies of one small part: T (k,3,3) rotations*scale, o (k,3)
    def scatter(s,proto,T,o,tint=.12,uvj=True,cols=None): # proto: (name, arrays); kept as a list of copies, expanded only for baking and previews
        T=np.asarray(T,float);o=np.asarray(o,float);k=len(T);A,O=s.st[-1];c=np.ones((k,3))*(1+s.rg.uniform(-tint,tint,k))[:,None]
        if cols is not None:c=c*np.asarray(cols)
        s.inst.append((proto[0],proto[1],np.einsum('ij,kjl->kil',A,T),o@A.T+O,np.clip(c,0,8)))
    def expand(s):
        P=[];N=[];U=[];C=[];T=[];I=[];b=0;i0=0
        for nm,(p,n,u,c,t),M,o,col in s.inst:
            k=len(M);q=np.einsum('kij,vj->kvi',M,p)+o[:,None];inv=np.linalg.inv(M).transpose(0,2,1);nn=np.einsum('kij,vj->kvi',inv,n);nn/=np.linalg.norm(nn,axis=2,keepdims=True);cc=np.tile(c[None],(k,1,1));cc[...,:3]=np.clip(cc[...,:3]*col[:,None],0,8);uu=np.tile(u[None],(k,1,1))
            P.append(q.reshape(-1,3));N.append(nn.reshape(-1,3));U.append(uu.reshape(-1,2));C.append(cc.reshape(-1,4));T.append((t[None]+np.arange(k)[:,None,None]*len(p)+b).reshape(-1,3));I.append(np.repeat(np.arange(k)+i0,len(p)));b+=k*len(p);i0+=k
        if not P:return None
        return tuple(np.concatenate(x) for x in(P,N,U,C,T,I))
    def arrays(s):
        if not s.p:return np.zeros((0,3)),np.zeros((0,3)),np.zeros((0,2)),np.zeros((0,4)),np.zeros((0,3),int)
        return np.concatenate(s.p),np.concatenate(s.n),np.concatenate(s.u),np.concatenate(s.c),np.concatenate(s.t)
    def solid(s,x0,z0,x1,z1,y0,y1):
        A,o=s.st[-1];q=np.array([[x,0,z] for x in(x0,x1) for z in(z0,z1)])@A.T+o;s.col.append([*q.min(0)[[0,2]],*q.max(0)[[0,2]],y0+o[1],y1+o[1]])
    def floor(s,x0,z0,x1,z1,y):
        A,o=s.st[-1];q=np.array([[x,0,z] for x in(x0,x1) for z in(z0,z1)])@A.T+o;s.fl.append([*q.min(0)[[0,2]],*q.max(0)[[0,2]],y+o[1]])
_PR={}
def proto(f,name=None,seed=3,lod=0): # small part used many times; the same name always gives the same part
    name=name or f.__name__
    if name in _PR:return _PR[name]
    m=Mesh(seed,lod);m.jit=0;f(m);_PR[name]=(name,m.arrays());return _PR[name]
def earcut(q):
    idx=list(range(len(q)));out=[];cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);g=0
    while len(idx)>3 and g<9999:
        g+=1;ok=False
        for k in range(len(idx)):
            i,j,l=idx[k-1],idx[k],idx[(k+1)%len(idx)]
            if cr(q[i],q[j],q[l])<=1e-12:continue
            if any(cr(q[i],q[j],q[m])>=0 and cr(q[j],q[l],q[m])>=0 and cr(q[l],q[i],q[m])>=0 for m in idx if m not in(i,j,l)):continue
            out.append((i,j,l));idx.pop(k);ok=True;break
        if not ok:idx.pop(0)
    out.append(tuple(idx));return np.array(out)
def smoothpoly(p,k=2): # Chaikin rounding of a closed outline
    p=np.asarray(p,float)
    for _ in range(k):q=np.roll(p,-1,0);p=np.stack([p*.75+q*.25,p*.25+q*.75],1).reshape(-1,2)
    return p
_A=None;AW=4096
def sign(s,key,w,h,tint='#ffffff'): # picture or lettering from the city's drawn atlas, centred, facing +z
    global _A
    import json
    if _A is None:_A=json.load(open(ROOT+'/jongno/data/art.json'))
    x,y,a,b=_A[key];e=1.5;s.quad([-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],(ART,tint),uv=((x+e)/AW,(y+b-e)/AW,(x+a-e)/AW,(y+e)/AW),seg=9)
Mesh.sign=sign
