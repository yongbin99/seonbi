import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work')
"""Goods, tables, household things, litter and people of the streets for the web page -> jongno/data/str.txt, jongno/tex/h_str.jpg and h_strn.jpg
The models and their places are those of the Unreal version (unreal/plan.json, fairs.json, streets.json); here every model is reduced to three levels that share their points.
python3 blend/street_web.py [models] [pack] [pictures]; needs meshoptimizer (pip) and embreex. Then: python3 blend/pack.py str"""
import sys,os,json,gzip,base64,pickle,collections,math,numpy as np;sys.path[:0]=[ROOT+'/blend',ROOT+'/unreal',ROOT+'/tools']
from PIL import Image
TX=ROOT+'/unreal/Hanyang/Source/tex/';C_=WORK+'/strweb/';os.makedirs(C_,exist_ok=True)
AVG={1:(.231,.159,.098),5:(.324,.298,.259),11:(.332,.235,.09),15:(.755,.755,.755)} # mean colour of the surfaces in jongno/tex/h_alb.jpg
TO={60:15,61:15,62:15,63:15,64:1,65:1,69:11,81:5} # scanned things carry their colour in the points and borrow one of the page's surfaces
OWN=[54,55,56,58] # surfaces the page has only for the streets: long grain, round grain, straw weave, old cloth
def aims(k):
    if k=='M_x_brg':return 8000,2000,500
    if k in('M_d_veg','M_d_melon','M_d_greens'):return 15000,3000,300 # large leaves and roots
    if k[:4]=='M_d_':return 9500,2100,260
    if k[:4]=='M_l_':return 2200,360,0
    if k[:4]=='M_x_' and k[4]!='y':return 3600,800,120
    return 3600,700,110
_im={}
def sheet(l):
    if l not in _im:
        f=next(f for f in os.listdir(TX) if f[:4]==f'a{l}.');q=Image.open(TX+f).convert('RGB');q=q.resize((q.width//4,q.height//4),Image.BOX);_im[l]=(np.asarray(q)/255.)**2.2
    return _im[l]
def light(c):return c@np.array([.3,.6,.1])
def surf(p,n,u,c,t,l): # layers the page does not have
    c=c.copy();u=u.copy();l=l.copy()
    for a,b in TO.items():
        w=l==a
        if not w.any():continue
        S=sheet(a);h,W=S.shape[:2];q=S[np.floor(u[w,1]%1*h).astype(int)%h,np.floor(u[w,0]%1*W).astype(int)%W];c[w,:3]*=q/np.array(AVG[b]);m=np.abs(n[w]);P=p[w];ax=m.argmax(1);u[w]=np.stack([np.where(ax==0,P[:,2],P[:,0]),np.where(ax==1,P[:,2],P[:,1])],1)/.5;l[w]=b
    return p,n,u,c,t,l
def tight(p,n,u,c,l,t): # one point for everything that is alike
    a=np.c_[np.round(p*4000),np.round(n*24),np.round(u*512),np.round(np.sqrt(np.clip(c[:,:3],0,8)/8)*255),l].astype(np.int64);_,i,j=np.unique(a,axis=0,return_index=True,return_inverse=True);t=j.reshape(-1)[t];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];v,q=np.unique(t,return_inverse=True);i=i[v];return p[i],n[i],u[i],c[i],l[i],q.reshape(-1,3)
def rays(n,m,seed=0): # directions around each normal, denser near it
    r=np.random.default_rng(seed);i=np.arange(m);z=np.sqrt(1-(i+.5)/m);f=i*2.399963+r.random((len(n),1))*6.2832;s=np.sqrt(1-z*z);a=np.where(np.abs(n[:,:1])>.8,[[0,1.,0]],[[1.,0,0]]);x=np.cross(a,n);x/=np.linalg.norm(x,axis=1,keepdims=True);y=np.cross(n,x);return x[:,None]*(s*np.cos(f))[...,None]+y[:,None]*(s*np.sin(f))[...,None]+n[:,None]*z[:,None]
def scene(p,t):
    from embreex import rtcore_scene as r;from embreex.mesh_construction import TriangleMesh
    s=r.EmbreeScene();TriangleMesh(s,p.astype('f4'),t.astype('i4'));return s
def free(s,O,D):
    D=np.where(np.isfinite(D),D,[0,1.,0]);h=s.run(np.repeat(O,D.shape[1],0).astype('f4'),D.reshape(-1,3).astype('f4'));return (np.asarray(h)<0).reshape(D.shape[:2])
def seen(p,t,own=None): # faces that can be seen from anywhere above the ground. own: 1 for faces of round things, which only count by themselves, 2 for those made by balls()
    s=scene(p,t);a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]];g=np.cross(b-a,c-a);A=np.linalg.norm(g,axis=1,keepdims=True);g=g/np.maximum(A,1e-12);o=(a+b+c)/3;k=np.zeros(len(t),bool)
    for q in(1,-1):
        D=rays(g*q,20 if len(t)>40000 else 40,q+1);h=(free(s,o+g*q*.0015,D)&(D[...,1]>-.12)).sum(1);k|=h>=(1 if own is None else np.where(own>1,D.shape[1]//5,np.where(own>0,D.shape[1]//10,1))) # of a heap, what only shows through a chink is left out
        w=np.flatnonzero(~k&((A[:,0]>2e-3)|(0 if own is None else own>0))) # large faces: their middle can be covered while the rest shows
        for x,y in((.8,.1),(.1,.8),(.1,.1),(.45,.45),(.45,.1),(.1,.45)):
            if len(w):D=rays(g[w]*q,24,q+3);k[w]|=(free(s,a[w]*x+b[w]*y+c[w]*(1-x-y)+g[w]*q*.0015,D)&(D[...,1]>-.12)).any(1)
    w=np.unique(np.round(p*4000).astype(np.int64),axis=0,return_inverse=True)[1].reshape(-1)[t];m=np.zeros(w.max()+1,bool);m[w[k if own is None else k&(own<1)]]=True;k|=m[w].any(1) if own is None else m[w].any(1)&(own<1);return k if own is None else k&~((own==1)&(g[:,1]<-.35)&(o[:,1]<1.3)) # nor the undersides of fruit below the eye; and their neighbours, or the cut would widen the holes
def lib_(): # the calls themselves: the Python wrapper does not say which numbers are real
    import ctypes as q;from meshoptimizer._loader import lib;v,z,f=q.c_void_p,q.c_size_t,q.c_float;lib.meshopt_simplifyWithAttributes.argtypes=[v,v,z,v,z,z,v,z,v,z,v,z,f,q.c_uint,v];lib.meshopt_simplifyWithAttributes.restype=z;lib.meshopt_simplifySloppy.restype=z;return lib
def pieces(p,t): # what hangs together: number of the piece of each point and each face
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    _,w=np.unique(np.round(p*4000).astype(np.int64),axis=0,return_inverse=True);w=w.reshape(-1);W=w[t];n=w.max()+1;_,g=cc(coo_matrix((np.ones(len(W)*2),(np.r_[W[:,0],W[:,1]],np.r_[W[:,1],W[:,2]])),(n,n)),directed=False);G=g[w];return G,G[t[:,0]],g.max()+1
def strings(p,t,aim): # points of cords, poles and straws, which would be the first to vanish
    G,gt,k=pieces(p,t);a=p[t];A=np.bincount(gt,np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)/2,k);lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,G[t.ravel()],p[t.ravel()]);np.maximum.at(hi,G[t.ravel()],p[t.ravel()]);L=np.linalg.norm(hi-lo,axis=1);N=np.bincount(gt,minlength=k)
    b=np.flatnonzero((N>0)&(L>.2)&(A/np.maximum(L,1e-9)/math.pi<.012));b=b[np.argsort(-L[b]/N[b])];b=b[np.cumsum(N[b])<aim*.3];m=np.zeros(k,bool);m[b]=True;return np.ascontiguousarray(m[G],np.uint8)
def cut(p,n,u,c,l,t,aim,far=0): # fewer triangles between the same points; a strong turn of the surface counts as much as a centimetre
    if len(t)<=aim:return t
    L=lib_();q=lambda a:a.ctypes.data
    P=np.ascontiguousarray(p,np.float32);k=np.sqrt(np.clip(c[:,:3],0,8)/8);e_=float((p.max(0)-p.min(0)).max());A=np.ascontiguousarray(np.c_[n,k,u],np.float32);w=np.array([.006/e_]*3+[(.05 if far else .03)/e_]*3+[.02/e_]*2,np.float32);I=np.ascontiguousarray(t.ravel(),np.uint32);D=np.zeros_like(I);K=np.zeros(len(P),np.uint8) if far else strings(p,t,aim)
    m=L.meshopt_simplifyWithAttributes(q(D),q(I),I.size,q(P),len(P),12,q(A),32,q(w),8,q(K),aim*3,1.,0,None);r=D[:m].reshape(-1,3).astype(np.int64)
    if far and len(r)>aim*1.4:E=np.zeros_like(I);J=np.ascontiguousarray(r.ravel(),np.uint32);m=sloppy(L,E,J,P,aim*3);r=E[:m].reshape(-1,3).astype(np.int64)
    return r
def parted(p,n,u,c,l,t,aim,far=0): # mats, covers and boards each by themselves, the rest together: a mat under very many small things would be the first to go
    if len(t)<=aim:return t
    gt,N,_,e=sizes(p,t);W=np.flatnonzero((N>0)&(e[:,2]>1.2)&(e[:,1]>.35));K=[cut(p,n,u,c,l,t[gt==i],max(24,min(120 if far else 400,int(N[i]*.5)))) for i in W];q=sum(map(len,K));return np.concatenate([*K,cut(p,n,u,c,l,t[~np.isin(gt,W)],max(200,aim-q),far)])
def thin(p,t,aim,seed=1): # heaps of very many small things: some go, the others grow a little to fill the gaps
    if len(t)<=aim*1.05:return p,t
    G,gt,k=pieces(p,t);N=np.bincount(gt,minlength=k)
    lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,G[t.ravel()],p[t.ravel()]);np.maximum.at(hi,G[t.ravel()],p[t.ravel()]);ex=(hi-lo).max(1);small=(ex<.34)&(N>0);big=np.minimum(N[~small],160).sum();need=np.minimum(N[small],LEAST).sum();f=(aim-big)/max(1,need)
    if f>=1:return p,t
    f=max(f,.10);rg=np.random.default_rng(seed);e=np.where(small,ex,0)**1.5;x,y=0.,1e9 # the larger ones stay sooner
    for _ in range(60):m=(x+y)/2;v=(np.minimum(1,e*m)*np.minimum(N,LEAST)).sum()<f*need;x,y=(m,y) if v else (x,m)
    f=np.maximum(np.minimum(1,e*x),.02);keep=~small|(rg.random(k)<f);t=t[keep[gt]];sc=np.where(small,np.minimum(1.4,f**-.30),1.);c=(lo+hi)/2;p=p.copy();u=np.unique(t);p[u]=c[G[u]]+(p[u]-c[G[u]])*sc[G[u]][:,None];return p,t
def sizes(p,t):
    G,gt,k=pieces(p,t);N=np.bincount(gt,minlength=k);lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,G[t.ravel()],p[t.ravel()]);np.maximum.at(hi,G[t.ravel()],p[t.ravel()]);return gt,N,lo,np.sort(np.where(N[:,None]>0,hi-lo,0),1)
ROUND=30000 # triangles for all the round things of a display
NEAR=[7,11,22,38,64,120,200];MIDDLE=[2,4,7,11,18,34,60] # triangles of a round thing 1.5, 3, 5, 8, 14, 22 and 30 cm across
def each(p,n,c,t,aim,part=1.): # simplify every piece by itself, so that none of them loses its roundness to another
    gt,N,lo,e=sizes(p,t);L=lib_();o=np.argsort(gt,kind='stable');a=np.r_[0,np.cumsum(N)];R=[t[:0]];q=lambda a:a.ctypes.data;w=np.array([.10]*6,np.float32)
    for i in np.flatnonzero(N):
        f=t[o[a[i]:a[i+1]]];v,j=np.unique(f,return_inverse=True);b=int(np.interp(e[i,1],[.015,.03,.05,.08,.14,.22,.30],aim)*part*min(2.,(e[i,2]/max(e[i,1],1e-6))**.5));b=max(b,min(aim[0],6))
        if len(f)<=b:R.append(f);continue
        P=np.ascontiguousarray((p[v]-lo[i])/e[i,2],np.float32);A=np.ascontiguousarray(np.c_[n[v],np.sqrt(np.clip(c[v,:3],0,8)/8)],np.float32);I=np.ascontiguousarray(j.ravel(),np.uint32);D=np.zeros_like(I);z=L.meshopt_simplifyWithAttributes(q(D),q(I),I.size,q(P),len(P),12,q(A),24,q(w),6,None,b*3,1.,0,None);R.append(v[D[:z].reshape(-1,3).astype(np.int64)])
    return np.concatenate(R)
def whole(p,n,c,t): # one point for each place, or the seams of the pattern would keep all their corners
    v=np.unique(t);_,f,w=np.unique(np.round(p[v]*4000).astype(np.int64),axis=0,return_index=True,return_inverse=True);w=w.reshape(-1);k=len(f);d=np.bincount(w,minlength=k)[:,None];g=np.stack([np.bincount(w,n[v,i],k) for i in range(3)],1);n[v[f]]=g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9);c[v[f],:3]=np.stack([np.bincount(w,c[v,i],k) for i in range(3)],1)/d;q=np.zeros(len(p),np.int64);q[v]=v[f][w];t=q[t];return t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
def dome(k,rows,tip): # part of a ball from the top down: rows of k points at these heights, and the point below
    P=[(0,1,0)];T=[];M=[];a0=0
    for i,h in enumerate(rows):
        c=math.cos(h);P+=[(c*math.sin((j+i/2)*2*math.pi/k),math.sin(h),c*math.cos((j+i/2)*2*math.pi/k)) for j in range(k)];b=1+(i-1)*k;e=1+i*k
        for j in range(k):T+=[(0,e+j,e+(j+1)%k)] if i==0 else [(b+j,e+j,b+(j+1)%k),(b+(j+1)%k,e+j,e+(j+1)%k)]
    e=1+(len(rows)-1)*k;h=k//2;U=[1+2*j for j in range(h)];V=[e+2*j for j in range(h)];M=[(U[0],U[j],U[j+1]) for j in range(1,h-1)]+[f for j in range(h) for f in((U[j],V[j],U[(j+1)%h]),(U[(j+1)%h],V[j],V[(j+1)%h]))] if k>5 else [(e,e+j,e+j+1) for j in range(1,k-1)] # farther off: every second point
    if tip:P.append((0,-1,0));q=[(len(P)-1,e+(j+1)%k,e+j) for j in range(k)];T+=q;M+=[(len(P)-1,V[(j+1)%h],V[j]) for j in range(h)] if k>5 else []
    return np.array(P,float),np.array(T),np.array(M)
def balls(p,n,u,c,l,t): # small fruit, nuts and eggs: each becomes a part of a ball stretched to its shape. Returns the new points, their faces near by and farther off with the number of the piece, and the faces that stay
    from scipy.spatial import cKDTree
    gt,N,lo,e=sizes(p,t);k=len(N);A,B,C=p[t[:,0]],p[t[:,1]],p[t[:,2]];g=np.cross(B-A,C-A);ar=np.linalg.norm(g,axis=1)/2;S=np.maximum(np.bincount(gt,ar,k),1e-12);mean=lambda f:np.stack([np.bincount(gt,ar*f[:,i],k) for i in range(3)],1)/S[:,None];o=mean((A+B+C)/3);K=np.zeros((k,3,3))
    for q in((A+B)/2,(B+C)/2,(C+A)/2):d=q-o[gt];np.add.at(K,gt,(ar/3)[:,None,None]*d[:,:,None]*d[:,None])
    L,R=np.linalg.eigh(K/S[:,None,None]);a=np.sqrt(np.maximum(3*L,1e-12));vol=np.abs(np.bincount(gt,((A-o[gt])*g).sum(1)/6,k));q=vol/(4.18879*a.prod(1));m=(N>0)&(q>.72)&(q<1.25)&(a[:,0]>.42*a[:,2])&(a[:,1]<.052);rg=np.random.default_rng(4);X=[];T=[];M=[];at=len(p);D={}
    for i in np.flatnonzero(m):
        z=0 if a[i,1]<.0165 else 1 if a[i,1]<.030 else 2;h=o[i,1]>1.1;q=(z,h)
        if q not in D:D[q]=dome(*((5,(-.12,)),(6,(.72,-.15)),(8,(.66,-.10)))[z],h)
        s_,f,w=D[q];y=rg.random()*6.2832;b=s_@np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]);F=R[i]*a[i]*(1.10,1.06,1.04)[z]@R[i].T;G=b@np.linalg.inv(F);X.append((o[i]+b@F,G/np.linalg.norm(G,axis=1,keepdims=True)));T.append(np.c_[f+at,np.full(len(f),i)]);M.append(np.c_[w+at,np.full(len(w),i)]);at+=len(b)
    if not X:return p[:0],n[:0],u[:0],c[:0],l[:0],np.zeros((0,4),int),np.zeros((0,4),int),t
    P=np.concatenate([x for x,_ in X]);v=np.unique(t[m[gt]]);j=cKDTree(p[v]).query(P,k=4)[1];cc=c[v][j].mean(1);cc[:,3:]=c[v][j[:,0],3:];return P,np.concatenate([x for _,x in X]),u[v][j[:,0]],cc,l[v][j[:,0]],np.concatenate(T),np.concatenate(M),t[~m[gt]]
def cores(p,c,l,t,r): # the mound under a heap takes the colour of what lies on it, and sinks a little
    from scipy.spatial import cKDTree
    d=np.array([.0685,.0423,.0194]);w=np.flatnonzero((np.abs(c[:,:3]/np.maximum(c[:,:1],1e-6)-d/d[0]).max(1)<.03)&(np.abs(c[:,0]-d[0])<.03)&(l==CORE))
    if not len(w) or not len(r):return
    v=np.unique(r);j=cKDTree(p[v]).query(p[w],k=12)[1];c[w,:3]=c[v][j][...,:3].mean(1)*.45*.755/sheet(12).reshape(-1,3).mean(0);l[w]=12;G=pieces(p,t)[0][w]
    for g in np.unique(G):q=w[G==g];a,b=p[q].min(0),p[q].max(0);o=(a+b)/2;o[1]=a[1];p[q]=o+(p[q]-o)*[.86,.86,.86]
CORE=next(iter([__import__('lib').EARTH2]))
def rounds(p,t): # which faces belong to heaps of round things: fruit, roots, eggs, squashes
    gt,N,lo,e=sizes(p,t);m=(N>=np.where(e[:,0]>.55*e[:,2],14,40))&(N<2500)&(e[:,2]<.42)&(e[:,0]>.42*e[:,1])&(e[:,1]>.012);return m[gt] if m.sum()>=30 else np.zeros(len(t),bool)
LEAF=12000 # triangles for the leaves of a display that show well; the others have a simpler outline
E_=lambda *R:[(i,q) for i in R for q in(0,2)]
SHAPE=dict( # what is left of a leaf: points (row, 0 left edge, 1 midrib, 2 right edge), faces near by, faces farther off
 c=([(0,1)]+[(i,q) for i in(2,4,5) for q in range(3)]+[(6,1)],[(0,2,1),(0,3,2)]+[f for a in(1,4) for b in(a,a+1) for f in((b,b+1,b+4),(b,b+4,b+3))]+[(7,8,10),(8,9,10)],[(0,6,4),(4,6,9),(4,9,7),(7,9,10)]),
 d=([(0,1)]+[(i,q) for i in(2,4) for q in range(3)]+[(6,1)],[(0,2,1),(0,3,2)]+[f for b in(1,2) for f in((b,b+1,b+4),(b,b+4,b+3))]+[(4,5,7),(5,6,7)],[(0,3,1),(1,3,6),(1,6,4),(4,6,7)]),
 r=([(0,1),(3,1)]+E_(1,2,3,4,5)+[(6,1)],[(1,a,b) for a,b in zip((0,2,4,6,8,10),(2,4,6,8,10,12))]+[(1,b,a) for a,b in zip((0,3,5,7,9,11),(3,5,7,9,11,12))],[(0,7,6),(6,7,11),(6,11,10),(10,11,12)]))
def foliage(m,p,n,u,c,l,t): # leaves of cabbage and radish (namdae.leaf): one sheet each in place of two, along the same outline. Returns what balls() returns
    import namdae as Nd,market as Mk;from lib import proto;proto(Nd.radish,'radish');proto(Nd.cabb,'cabb');proto(Mk.leafp,'leafp');at=len(m.arrays()[0]) if hasattr(m,'arrays') else 0;own=np.zeros(len(p),bool);X=[];T=[];M=[];o=len(p);g=0
    for nm,q,A,_,_ in getattr(m,'inst',[]):
        k,z=len(A),len(q[0])
        for a,kd in Nd.LEAVES.get(nm,[]):
            V,B,U=Nd.LK[kd];R,w=len(V),len(U);P,N_,F=SHAPE[kd];J=at+np.arange(k)[:,None,None]*z+a+np.arange(R*w).reshape(1,R,w)
            for y in(0,R*w):own[(J+y).ravel()]=True
            G=np.stack([np.stack([J[:,i,(w-1)//2],J[:,i,w//2]],1) if q==1 else np.stack([J[:,i,q and w-1]]*2,1) for i,q in P],1);h=len(P);b=o+np.arange(k)[:,None,None]*h;X.append(G.reshape(-1,2));e=p[G].mean(2);N0,F0=np.array(N_),np.array(F)
            for f,O in((N0,T),(F0,M)): # faces turn the way the normals look
                x=np.cross(e[:,f[:,1]]-e[:,f[:,0]],e[:,f[:,2]]-e[:,f[:,0]]);y=(x*n[G].mean(2)[:,f].sum(2)).sum(2)<0;f=np.where(y[...,None],f[None,:,::-1],f[None]);O.append(np.concatenate([f+b,np.broadcast_to(g+np.arange(k)[:,None,None],(k,len(F0) if O is M else len(N0),1))],2).reshape(-1,4))
            o+=h*k;g+=k
        at+=k*z
    if not X:return None,t
    G=np.concatenate(X);N=n[G].mean(1);assert at==len(p);return(p[G].mean(1),N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9),u[G].mean(1),c[G].mean(1),l[G[:,0]],np.concatenate(T),np.concatenate(M)),t[~own[t[:,0]]]
def shown(p,t,L,aim): # which leaves show at all, and which show enough to keep their full outline near by
    s=scene(p,t);f=L[:,:3];a,b,c=p[f[:,0]],p[f[:,1]],p[f[:,2]];g=np.cross(b-a,c-a);g/=np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-12);o=(a+b+c)/3;v=np.zeros(len(f))
    for q in(1,-1):D=rays(g*q,24,q+1);v=np.maximum(v,(free(s,o+g*q*.0015,D)&(D[...,1]>-.12)).mean(1))
    k=L[:,3].max()+1;v=np.bincount(L[:,3],v,k)/np.maximum(np.bincount(L[:,3],minlength=k),1);j=np.argsort(-v);n_=np.cumsum(np.bincount(L[:,3],minlength=k)[j]);y=np.zeros(k,bool);y[j[(n_<=aim)&(v[j]>.12)]]=True;return v>.025,y
LEAST=14 # triangles a small thing needs to keep its shape
def sloppy(L,E,J,P,m):
    import meshoptimizer as mo;import ctypes as q;f=L.meshopt_simplifySloppy;v,z=q.c_void_p,q.c_size_t;f.argtypes=[v,v,z,v,z,z,v,z,q.c_float,v] if SL else [v,v,z,v,z,z,z,q.c_float,v];a=(E.ctypes.data,J.ctypes.data,J.size,P.ctypes.data,len(P),12);return f(*a,None,m,1.,None) if SL else f(*a,m,1.,None)
SL=0
def model(k):
    import touch
    q=C_+k+'.pkl';src=WORK+'/b/'+k+'.pkl'
    if os.path.exists(q) and os.path.getmtime(q)>max(os.path.getmtime(src),os.path.getmtime(__file__)):return k,pickle.load(open(q,'rb'))
    m=pickle.load(open(src,'rb'));col=np.array(getattr(m,'col',[]) or []).reshape(-1,6);p,n,u,c,t=touch.load(k);t=np.asarray(t).reshape(-1,3).astype(np.int64);p,n,u=[np.asarray(a,float) for a in(p,n,u)];c=np.asarray(c,float);p,n,u,c,t,l=surf(p,n,u,c,t,touch.layers(c));t0=len(t);lf,t=foliage(m,p,n,u,c,l,t);w_=len(p)
    a,b,e=aims(k);p,n,u,c,l,t=tight(p,n,u,c,l,t);W=t
    m=rounds(p,t) if k[2:4]in('d_','x_') else np.zeros(len(t),bool);r=whole(p,n,c,t[m]) if m.any() else t[:0];t=t[~m];Bn=Bm=np.zeros((0,4),int)
    if len(r):
        cores(p,c,l,t,r);x=balls(p,n,u,c,l,r);c=c[:,:x[3].shape[1]];p,n,u,c,l=[np.concatenate([a_,b_]) for a_,b_ in zip((p,n,u,c,l),x)];Bn,Bm,r=x[5:]
    if len(t)>150000:t=cut(p,n,u,c,l,t,150000)
    Ln=Lm=np.zeros((0,4),int)
    if lf:o=len(p);Ln,Lm=[np.c_[f[:,:3]+o-w_,f[:,3]] for f in lf[5:]];p,n,u,c,l=[np.concatenate([a_,b_[:,:a_.shape[1]] if a_.ndim>1 else b_]) for a_,b_ in zip((p,n,u,c,l),lf[:5])]
    good=lambda t:np.linalg.norm(np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]),axis=1)>1e-9 # rays from a face without a direction never end
    t=t[good(t)];part=1.
    for _ in range(3 if len(r) else 1): # round things: as fine as the number of those that show allows
        R=each(p,n,c,r,NEAR,part) if len(r) else r;R=R[good(R)];q_=np.r_[t,R,Bn[:,:3]];h_=len(q_);q_=np.r_[q_,Ln[:,:3]];m=np.arange(len(q_))>=len(t);i=np.arange(len(q_));ok=seen(p,q_,m*1+(i>=len(t)+len(R)) if m.any() else None);ok[h_:]=False;f=ROUND/max(1,(ok&m).sum())
        if f>.95 or not len(R):break
        part*=f
    y=ok&(i>=len(t)+len(R));B1=Bm[np.isin(Bm[:,3],Bn[y[len(t)+len(R):h_],3]),:3];r=q_[ok&m&~y];B0=q_[y];t=q_[ok&~m]
    if len(Ln):v,w_=shown(p,q_,Ln,LEAF if k[2]!='l' else 500);B0=np.r_[B0,Ln[w_[Ln[:,3]],:3],Lm[(v&~w_)[Lm[:,3]],:3]];B1=np.r_[B1,Lm[v[Lm[:,3]],:3]];a=max(a-int(v[Ln[:,3]].sum())//2,a//2)
    p,t=thin(p,t,a);T0=parted(p,n,u,c,l,t,a);z=len(T0);y=z+len(r);v,i=np.unique(np.r_[T0,r,B0,B1],return_inverse=True);p,n,u,c,l=p[v],n[v],u[v],c[v],l[v];i=i.reshape(-1,3);T0,B1=i[:y+len(B0)],i[y+len(B0):]
    T1=parted(p,n,u,c,l,T0[:z],b if z==len(T0) else int(b*1.4),1)
    T1=np.r_[T1,each(p,n,c,T0[z:y],MIDDLE,part) if y>z else T0[:0],B1];T2=cut(p,n,u,c,l,T1,e,1) if e else T1[:0]
    # light: how much sky each point sees, and how much of the ground and of other things around it. The ground lies at the lowest point
    n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);y0=min(0.,float(np.percentile(p[:,1],.5)));s=scene(p,T0);S=np.zeros((len(p),2))
    for f in(1,-1):
        D=rays(n*f,72,3);F=free(s,p+n*f*.012,D);up=D[...,1]>0;q_=np.stack([(F&up).mean(1),(F&~up).mean(1)+.45*(~F).mean(1)*np.maximum(.2,(F&up).mean(1))],1);S=np.where((q_.sum(1)>S.sum(1))[:,None],q_,S)
    lo=p[:,1]-y0;S[:,1]*=.55+.45*np.clip(lo/.35,0,1)
    for x in np.unique(l):w=l==x;u[w]-=np.floor(u[w].min(0)) # no negative places on the surface
    o=dict(p=p.astype('f4'),n=n.astype('f4'),u=u.astype('f4'),c=np.c_[c[:,:3],l].astype('f4'),s=S.astype('f4'),t=[T0,T1,T2],col=col,t0=t0);pickle.dump(o,open(q,'wb'));return k,o
def used(): # everything the streets hold, except what the page already has: shop interiors, and the avenue of the ministries with its processions
    import walks;P=walks.together('plan','fairs','streets');skip=lambda x,z:-600<x<-478 and -640<z<-58
    P['things']=[o for o in P['things'] if o[0][:4]!='M_i_' and not skip(o[1],o[3])];P['people']=[o for o in P['people'] if not skip(o[1],o[3])];return P,skip
def models():
    from concurrent.futures import ProcessPoolExecutor as X
    ks=sorted({o[0] for o in used()[0]['things']});R={}
    with X(4) as q:
        for k,o in q.map(model,ks):R[k]=o;print(f"{k:9s} {o['t0']:7d} -> {len(o['p']):6d} points",*[len(t) for t in o['t']])
    print('points',sum(len(o['p']) for o in R.values()),'triangles',[sum(len(o['t'][i]) for o in R.values()) for i in range(3)]);return R
def pictures():
    S=1024;A=Image.new('RGB',(S*2,S*2));N=Image.new('RGB',(S*2,S*2))
    for i,l in enumerate(OWN):
        for q,D in(('a',A),('n',N)):
            b=Image.open(TX+f'{q}{l}.jpg').convert('RGB').resize((S,S),Image.LANCZOS)
            if q=='n':g=np.array(b);g[...,1]=255-g[...,1];b=Image.fromarray(g)
            D.paste(b,(i%2*S,i//2*S))
    A.save(ROOT+'/jongno/tex/h_str.jpg',quality=74);N.save(ROOT+'/jongno/tex/h_strn.jpg',quality=66);print([os.path.getsize(ROOT+'/jongno/tex/'+f) for f in('h_str.jpg','h_strn.jpg')])
POSES=8
def beast(k): # hen, pig, dogs, ox and pony with their loads: eight moments of their movement (unreal/motion.py)
    import touch
    p,n,u,c,t=[np.asarray(a) for a in touch.load(k)[:5]];t=t.reshape(-1,3).astype(np.int64);c=c.astype(float).copy();l=touch.layers(c);w=l==57;c[w,:3]*=sheet(57).reshape(-1,3).mean(0)/.725;l=np.where(w,12,l);c[w,:3]=c[w,:3]*.8+light(c[w,:3])[:,None]*.12 if k in('A_ox','A_pony') else c[w,:3];z=np.load(WORK+'/b/'+k+'.mov.npz');u=u.astype(float);u-=np.floor(u.min(0))
    a,b=dict(A_ox=(3600,700),A_pony=(3600,700),A_load=(2600,420),A_sacks=(1800,300)).get(k,(1800,420));p,n,u,c,t,l=surf(p,n,u,c,t,l);T0=cut(p,n,u,c,l,t,a);v,i=np.unique(T0,return_inverse=True);T0=i.reshape(-1,3);p,n,u,c,l=p[v],n[v],u[v],c[v],l[v];T1=cut(p,n,u,c,l,T0,b,1);f=[(p+z['D'][q][z['i']][v],z['V'][q][z['i']][v].astype(float)) for q in range(0,32,32//POSES)];s=np.c_[np.clip(.5+.5*n[:,1],.08,1)*np.clip(p[:,1]/.12,.4,1),np.clip(.5-.5*n[:,1],.05,1)*.7]
    return dict(p=p,n=n,u=u,c=np.c_[c[:,:3],l],s=s,t=[T0,T1,T1[:0]],col=np.zeros((0,6)),f=f)
CELL=32
def part(X,o): # one model with its levels of detail; they share their points, in the order in which the triangles first use them
    col=o['col']
    T0,T1,T2=o['t'];f=np.concatenate([T0.ravel(),T1.ravel(),T2.ravel()]);_,i=np.unique(f,return_index=True);od=f[np.sort(i)];mp=np.full(len(o['p']),-1,np.int64);mp[od]=np.arange(len(od));p,n,u,c,s=[o[q][od] for q in('p','n','u','c','s')];lo=p.min(0);sz=X.span(np.maximum(p.max(0)-lo,1e-6));us=np.maximum(u.max(0),1e-3)
    def ix(t):
        i=mp[t].ravel();d=np.diff(i,prepend=0);z=((d<<1)^(d>>63)).astype(np.uint32);return X.put(np.concatenate([(z>>(8*q)&255).astype(np.uint8) for q in range(3)]),'i')
    r=float(np.hypot(p[:,0],p[:,2]).max())
    if 'f' in o:F=[(a[od],b[od]) for a,b in o['f']];q=np.concatenate([a for a,_ in F]+[p]);lo=q.min(0);sz=X.span(np.maximum(q.max(0)-lo,1e-6))
    return dict(**(dict(f=[[X.comp(X.q16(a,lo,sz),'p'),X.comp(np.round(b*127).clip(-127,127).astype(np.int8),'n')] for a,b in F]) if 'f' in o else {}),nv=len(p),lo=lo.round(5).tolist(),sz=sz.round(6).tolist(),us=us.round(5).tolist(),p=X.comp(X.q16(p,lo,sz),'p'),n=X.comp(np.round(n*127).astype(np.int8),'n'),u=X.comp(np.round(u/us*65535).clip(0,65535).astype(np.uint16),'u'),c=X.comp(np.c_[np.round(X.col(c)*255),c[:,3]].astype(np.uint8),'c'),s=X.comp(np.round(np.sqrt(s.clip(0,1))*255).astype(np.uint8),'s'),i=[[ix(t),t.size] for t in(T0,T1,T2) if t.size],r=round(r,2),h=round(float(p[:,1].max()),2),col=[[round(float(v),2) for v in b] for b in col])
def pack():
    import export as X
    P,skip=used();R=models();ks=sorted(R);X.BUF.clear();H=dict(cell=CELL,parts={});Z={'A_'+k:beast('A_'+k) for k in('hen','pig','dog','dogs','ox','load','pony','sacks')};R.update(Z)
    for k in ks+list(Z):
        H['parts'][k if 'f' in o else k[2:]]=part(X,R[k])
    # ---- places, square by square. Heights in steps of 4 mm, directions in 256ths of a turn
    cell=lambda x,z:(math.floor(x/CELL),math.floor(z/CELL));yaw=lambda r:int(round(r/(2*math.pi)*256))&255;C=collections.defaultdict(lambda:[[],[]]);kd={k:i for i,k in enumerate(ks)};pk=sorted({o[0][2:] for o in P['people']});pd={k:i for i,k in enumerate(pk)}
    for o in P['things']:C[cell(o[1],o[3])][0].append((kd[o[0]],o))
    for o in P['people']:C[cell(o[1],o[3])][1].append((pd[o[0][2:]],o))
    cs=sorted(C,key=lambda c:(c[0]//8,c[1]//8,c[0],c[1]));T=[];M=[];S=np.random.default_rng(5)
    for c in cs:
        C[c][0].sort(key=lambda q:q[0]);C[c][1].sort(key=lambda q:q[0]);f=lambda v,a:min(65535,int((v/CELL-a)*65536))
        for i,o in C[c][0]:T.append((i,f(o[1],c[0]),f(o[3],c[1]),int(round(o[2]/.004)),yaw(o[4]),int(np.clip(round(o[5]/.6*127),-127,127)),int(np.clip(round(o[6]/.6*127),-127,127))))
        for i,o in C[c][1]:M.append((i,f(o[1],c[0]),f(o[3],c[1]),int(round(o[2]/.004)),yaw(o[4])))
    T=np.array(T);M=np.array(M);put=lambda a,ty,k:X.put(X.delta(a.astype(ty)),k);H['models']=[k[2:] for k in ks];H['people']=pk
    H['things']=dict(n=len(T),k=put(T[:,0],np.uint8,'a'),x=put(T[:,1],np.uint16,'b'),z=put(T[:,2],np.uint16,'b'),y=put(T[:,3],np.uint16,'b'),r=put(T[:,4],np.uint8,'a'),a=put(T[:,5],np.int8,'a'),b=put(T[:,6],np.int8,'a'));H['folk']=dict(n=len(M),k=put(M[:,0],np.uint8,'a'),x=put(M[:,1],np.uint16,'b'),z=put(M[:,2],np.uint16,'b'),y=put(M[:,3],np.uint16,'b'),r=put(M[:,4],np.uint8,'a'))
    H['cells']=[[c[0],c[1],len(C[c][0]),len(C[c][1])] for c in cs]
    # ---- ways and who walks them. An ox walks with its load, a pony with its sacks; what only the avenue has stays away
    no={'rat','load','sacks','tack','choh','gama','pyeong','min0','cou0','rid0','rid1','gro0','bea0','bea1','run0','lea0','spe0','cle0','cle1'};MV=[o for o in P['movers'] if o[0][2:] not in no and not skip(*P['ways'][o[1]]['p'][0][::2])];wk=sorted({o[0][2:] for o in MV});wd={k:i for i,k in enumerate(wk)};use=sorted({o[1] for o in MV});wi={w:i for i,w in enumerate(use)};W=[];Q=[]
    for w in use:
        q=P['ways'][w];p=np.array(q['p']);p=p[::2] if len(p)>60 else p;g=np.round(p*[50,250,50]).astype(np.int64);W.append([len(p),round(q['l'],2),round(q['v'],3),*g[0].tolist()]);d=np.diff(g,axis=0,prepend=g[:1]);assert np.abs(d).max()<32000;Q.append(d.astype(np.int16))
    Q=np.concatenate(Q);H['ways']=W;H['wp']=[X.put(np.concatenate([Q[:,i] for i in range(3)]),'w'),len(Q)];MV.sort(key=lambda o:(wi[o[1]],o[2]));L=[P['ways'][o[1]]['l'] for o in MV];A=np.array([(wd[o[0][2:]],int(o[2]%l/l*65535),int(np.clip(round(o[-1]/.01),-127,127)),wi[o[1]]) for o,l in zip(MV,L)]);H['walk']=dict(kinds=wk,n=len(A),k=put(A[:,0],np.uint8,'a'),s=put(A[:,1],np.uint16,'b'),o=put(A[:,2],np.int8,'a'),w=X.put(np.diff(A[:,3],prepend=0).astype(np.uint8),'a'))
    # ---- what makes room: the simple stalls of the first version of the markets, a few houses, and everyone who only filled the page before
    import re;G=json.load(open(ROOT+'/unreal/fairs.json'));H['gone']=[g for g in G['gone'] if not skip(*g)];H['zones']=[[[[round(a,1),round(b,1)] for a,b in l[::3]+l[-1:]],round(h,1)] for l,h in walks_zones(G,skip)];H['homes']=homes()
    body=X.layout();h=json.dumps(H,separators=(',',':'),default=X.Place.__json__).encode();h+=b' '*((-len(h))%4);raw=np.uint32(len(h)).tobytes()+h+body;open(ROOT+'/jongno/data/str.txt','wb').write(base64.b64encode(gzip.compress(raw,1,mtime=0)));print('things',len(T),'people',len(M),'walkers',len(A),wk,'ways',len(W),'squares',len(cs),'head',len(h),'raw %.1f MB'%(len(raw)/1e6),{k:round(v[0]/1e6,2) for k,v in X.BUF.items()})
def walks_zones(G,skip):return [(l,h) for l,h in G['zones'] if not skip(*l[len(l)//2])]
def homes(): # the few houses that stood where plan.json puts displays (city.py leaves them out as well)
    P=json.load(open(ROOT+'/unreal/plan.json'))['things'];T=np.array([(o[1],o[3]) for o in P if 'd_' in o[0][:4]]);L=np.array([(h[1],h[3]) for h in json.load(open(ROOT+'/unreal/layout.json'))['houses']]);os.environ.setdefault('HANYANG_WORK',WORK);import land;H=json.load(open(land.CY+'houses.json'));import city
    return [[round(h[1],1),round(h[3],1)] for h in H if city.inside(h[1],h[3]) and np.hypot(L[:,0]-h[1],L[:,1]-h[3]).min()>.6 and np.hypot(T[:,0]-h[1],T[:,1]-h[3]).min()<6]
if __name__=='__main__':
    a=sys.argv[1:] or ['pictures','pack']
    if 'pictures' in a:pictures()
    if a==['models']:models()
    if 'pack' in a:pack()
