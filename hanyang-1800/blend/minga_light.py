import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work')
# Light for the ordinary houses. One model stands in every direction, so bounced sunlight is worked out for thirteen places of the sun in the house's own frame; the page mixes the nearest ones.
# python3 minga_light.py name[/occluder] [rays]      writes b/<name>.H.npy, one row per vertex: sky, lamps, warm tint, sun at 80 degrees, 8 directions at 25 degrees, 4 at 55; and b/<name>.F.npy, the same on the ground
import sys,time,math,numpy as np;sys.path.insert(0,ROOT+'/blend')
from multiprocessing import Pool
import light as Li
B=WORK+'/b/'
def sun(el,az):e=math.radians(el);return np.array([math.cos(e)*math.sin(az),math.sin(e),math.cos(e)*math.cos(az)])
DIR=[sun(80,0)]+[sun(25,i*math.pi/4) for i in range(8)]+[sun(55,i*math.pi/2) for i in range(4)];K=len(DIR)
def main():
    nm,occ=(sys.argv[1].split('/')+[''])[:2];NR=int(sys.argv[2]) if len(sys.argv)>2 else 64;t0=time.time();P=[];N=[];T=[];A=[];Y=[];lam=[];k=0
    for q in [nm]+([occ] if occ else []):
        d=np.load(B+q+'.npz');c=d['c'].copy();c[:,3]%=64;P.append(d['p']);N.append(d['n']);T.append(d['t']+k);A.append(Li.albedo(c));Y.append(np.floor(c[:,3])==8);lam.append(d['lamps']);k+=len(d['p'])
        if q==(occ or nm):fl=d['fl']
    n0=len(P[0]);e=np.concatenate(P);h=math.ceil(np.abs(e[:,[0,2]]).max())+1;c_=h+np.array([1,2.5,5,8,13,20,33.]);g=np.r_[-c_[::-1],np.arange(-h,h+.1,.5),c_];q_=len(g);X,Z=np.meshgrid(g,g,indexing='ij');gp=np.stack([X,0*X,Z],-1).reshape(-1,3);i=(np.arange(q_-1)[:,None]*q_+np.arange(q_-1)).ravel()
    gk=k;P.append(gp);N.append(np.tile([0,1.,0],(len(gp),1)));T.append(np.r_[np.c_[i,i+1,i+q_+1],np.c_[i,i+q_+1,i+q_]]+k);A.append(np.tile([.40,.30,.19],(len(gp),1)));Y.append(np.zeros(len(gp),bool));k+=len(gp)
    hy=np.zeros(len(gp)) # floors above the ground are measured too
    for x0,z0,x1,z1,y in fl:
        if y<1.05:s=(gp[:,0]>=x0-.01)&(gp[:,0]<=x1+.01)&(gp[:,2]>=z0-.01)&(gp[:,2]<=z1+.01);hy[s]=np.maximum(hy[s],y)
    qi=np.nonzero(hy>.06)[0];qk=k;qp=gp[qi].copy();qp[:,1]=hy[qi]+.03;P.append(qp);N.append(np.tile([0,1.,0],(len(qp),1)));A.append(np.tile([.3,.25,.2],(len(qp),1)));Y.append(np.zeros(len(qp),bool));k+=len(qp)
    P,N,T,A,Y=[np.concatenate(q) for q in(P,N,T,A,Y)];lam=np.concatenate(lam);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);b=(f*N[T].sum(1)).sum(1)<0;T[b]=T[b][:,::-1]
    c=P[T].mean(1);cn=np.bincount(T.ravel(),minlength=len(P));m=np.stack([np.bincount(T.ravel(),np.repeat(c[:,j],3),len(P)) for j in range(3)],1)/np.maximum(cn,1)[:,None];v=m-P;l=np.linalg.norm(v,axis=1,keepdims=True);O=P+v*np.minimum(.12,.02/np.maximum(l,1e-6))+N*.004
    pair=np.full(len(P),-1)
    if Y.any():
        from scipy.spatial import cKDTree
        yi=np.nonzero(Y)[0];dd,jj=cKDTree(P[yi]).query(P[yi],k=6,distance_upper_bound=.004)
        for q in range(6):ok=(dd[:,q]<.004);a=yi[ok];bq=yi[jj[ok,q]];o=(N[a]*N[bq]).sum(1)<-.5;pair[a[o]]=bq[o]
    ch=[(a,min(a+20000,len(P))) for a in range(0,len(P),20000)];I0=np.zeros((len(P),3+K),np.float32)
    with Pool(int(_o.environ.get('CPU','4')),Li.init,(P,T,O,N,NR)) as pool:
        R=pool.map(Li.trace,ch,1);H,U,V,up=[np.concatenate([r[q] for r in R]) for q in range(4)];del R
        sh=lambda o,d,far:np.concatenate(pool.map(Li.shadow,[(o[a:b],d[a:b],far[a:b]) for a,b in ch],1))
        for i,d in enumerate(DIR):I0[:,2+i]=np.maximum(0,N@d)*sh(O,np.tile(d,(len(O),1)),np.full(len(O),1e9))
        for x,y,zz,w in lam:q=np.array([x,y,zz])-O;r=np.linalg.norm(q,axis=1);q/=r[:,None];I0[:,-1]+=np.where(r<9,np.maximum(0,(N*q).sum(1))*w/np.maximum(r,.18)**2/39.5*np.clip((9-r)/3,0,1),0)*sh(O,q,r-.16)
    I0[:,0]=((H<0)&up).mean(1);I0[:,1]=I0[:,0];al=np.empty(I0.shape,np.float32);al[:]=(A@[.3,.6,.1])[:,None];al[:,0]=A[:,0];al[:,1]=A[:,2];I=I0.copy();out=np.empty_like(I);U=U.astype(np.float32);V=V.astype(np.float32);pk=pair>=0
    for it in range(6):
        J=I.copy()
        if pk.any():J[pk]=.55*I[pk]+.42*I[pair[pk]]
        Li.gather(H,U,V,up,T,al*J,I0,out,0);I,out=out,I
    I=I.astype(np.float64)
    if pk.any():J=I.copy();J[pk]=.55*I[pk]+.42*I[pair[pk]];I[pk]=J[pk]
    s=np.arange(I.shape[1]);dr=(s>=2)&(s<I.shape[1]-1);ind=I-I0*dr
    if pk.any():ind[np.ix_(pk,dr)]=I[np.ix_(pk,dr)]-.55*I0[np.ix_(pk,dr)]
    ind=Li.smooth(np.maximum(ind,0),P,N,T)
    if Y.any():ind[Y]=Li.smooth(ind,P,N,T[Y[T].all(1)],8)[Y]
    fin=lambda a:np.c_[a[:,0]*.6+a[:,1]*.4,a[:,-1],np.clip((a[:,0]-a[:,1])/np.maximum(a[:,0]+a[:,1],1e-3)*2,0,1),a[:,2:-1]].astype(np.float32)
    L=fin(ind[:n0]);np.save(B+nm+'.H.npy',L);ind[gk+qi]=ind[qk:qk+len(qi)];np.save(B+nm+'.F.npy',fin(ind[gk:gk+q_*q_]).reshape(q_,q_,-1)[7:-7,7:-7]);print(nm,len(P),'verts %.0fs'%(time.time()-t0),L.mean(0).round(2).tolist(),flush=True)
if __name__=='__main__':main()
