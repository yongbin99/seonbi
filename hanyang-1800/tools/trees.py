# grows trees by space colonisation inside a crown shape -> jongno/data/trees.bin (two levels of detail each)
import numpy as np,math,json,struct,os,sys,time
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PI=math.pi
def ell(c,r,n,rg,lo=0,hi=1):
    d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);return np.array(c)+d*np.array(r)*np.cbrt(rg.uniform(lo**3,hi**3,(n,1)))
def colonise(trunk,pts,D,di,dk,rg,grav=0,it=200,wob=.12):
    P=[np.array(p,float) for p in trunk];par=[-1]+list(range(len(P)-1));A=pts.copy()
    for _ in range(it):
        if len(A)<3:break
        T=cKDTree(np.array(P));d,i=T.query(A);m=d<di
        if not m.any():
            j=np.argmin(d);k=i[j];v=A[j]-P[k];P.append(P[k]+v/np.linalg.norm(v)*D);par.append(k);continue
        G={}
        for a,k in zip(A[m],i[m]):v=a-P[k];G.setdefault(k,np.zeros(3));G[k]+=v/(np.linalg.norm(v)+1e-9)
        new=[]
        for k,v in G.items():
            v=v/(np.linalg.norm(v)+1e-9)+rg.normal(size=3)*wob+np.array([0,grav,0]);v/=np.linalg.norm(v);q=P[k]+v*D
            new.append((q,k))
        n0=len(P)
        for q,k in new:P.append(q);par.append(k)
        nw=np.array([q for q,_ in new]);d,_=cKDTree(nw).query(A);A=A[d>dk]
        if len(P)>6000:break
    return np.array(P),np.array(par)
class M:
    def __init__(s):s.v=[];s.n=[];s.u=[];s.c=[];s.t=[];s.k=0
    def add(s,v,n,u,c,t):s.v.append(v);s.n.append(n);s.u.append(u);s.c.append(c);s.t.append(np.asarray(t)+s.k);s.k+=len(v)
    def out(s):return [np.concatenate(x) for x in(s.v,s.n,s.u,s.c,s.t)]
# c: ao, tint, sway, layer(0-15 leaf cell, 20+ bark)
def limbs(m,P,par,rad,rmin,bark,seg,Ht,aof,vs=1.0):
    n=len(P);ch=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0:ch[p].append(i)
    st=[(0,None)];
    while st:
        s,prev=st.pop();path=[s] if prev is None else [prev,s];c=s
        while True:
            k=[q for q in ch[c] if rad[q]>=rmin]
            if not k:break
            k.sort(key=lambda q:-rad[q]);[st.append((q,c)) for q in k[1:]];c=k[0];path.append(c)
        if len(path)<2:continue
        X=P[path].copy();r=rad[path].copy();
        if prev is not None:r[0]=min(r[0],r[1]*1.25)
        T_=np.gradient(X,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;sg=max(4,int(seg*(.45+.55*min(1,r.max()/rad[0]))));u=np.cross(T_[0],[.31,.12,.94]);u/=np.linalg.norm(u);V=[];N=[];U=[];C=[];L=0
        for i in range(len(X)):
            u=u-T_[i]*(u@T_[i]);u/=np.linalg.norm(u)+1e-9;w=np.cross(T_[i],u)
            if i:L+=np.linalg.norm(X[i]-X[i-1])
            a=np.arange(sg+1)/sg*2*PI;d=np.outer(np.cos(a),u)+np.outer(np.sin(a),w);rr=r[i]
            if prev is None and X[i][1]<.6:rr=rr*(1+.55*(1-X[i][1]/.6)**2*(1+.35*np.sin(a*5)))[:,None] # root flare
            V.append(X[i]+d*rr);N.append(d);rep=max(1,round(2*PI*r[0]/(.9*vs)));U.append(np.c_[a/2/PI*rep,np.full(sg+1,L/(.9*vs))]);C.append(np.tile([aof(X[i]),.5,min(1,X[i][1]/Ht)*.35,(bark+20)/255],(sg+1,1)))
        t=[z for i in range(len(X)-1) for j in range(sg) for z in((i*(sg+1)+j,i*(sg+1)+j+1,(i+1)*(sg+1)+j+1),(i*(sg+1)+j,(i+1)*(sg+1)+j+1,(i+1)*(sg+1)+j))];V=np.concatenate(V);t=np.array(t);a,b,c_=V[t[0]];N=np.concatenate(N)
        if np.cross(b-a,c_-a)@N[t[0][0]]<0:t=t[:,::-1]
        m.add(V,N,np.concatenate(U),np.concatenate(C),t)
def card(m,p,up,side,h,w,cell,nrm,ao,tint,sway,bend=.12,piv=0):
    f=np.cross(side,up);V=[p-side*w/2-up*piv*h,p+side*w/2-up*piv*h,p+side*w/2*1.0+up*h*(.5-piv)+f*bend*h,p-side*w/2+up*h*(.5-piv)+f*bend*h,p+side*w/2+up*h*(1-piv),p-side*w/2+up*h*(1-piv)]
    x,y=cell%4,cell//4;e=.004;u0,u1=x/4+e,(x+1)/4-e;v1,v0=y/4+e,(y+1)/4-e;vm=(v0+v1)/2
    m.add(np.array(V),np.array([nrm]*6) if np.ndim(nrm)==1 else nrm,np.array([[u0,v0],[u1,v0],[u1,vm],[u0,vm],[u1,v1],[u0,v1]]),np.tile([ao,tint,sway,cell/255],(6,1)),[[0,1,2],[0,2,3],[3,2,4],[3,4,5]])
SP={}
def grow(k,seed,o):
    rg=np.random.default_rng(seed);H=o['H'];tr=[];p=np.zeros(3);d=np.array([o.get('lean',0)*rg.normal(),1,o.get('lean',0)*rg.normal()]);D=o['D'];th=o['trunk'];tw=rg.normal(size=3)*o.get('twist',.08)
    while p[1]<th:
        tr.append(p.copy());d=d/np.linalg.norm(d);p=p+d*D;tw=tw*.82+rg.normal(size=3)*o.get('twist',.08)*.45;d=d+tw*[1,.2,1];d[1]=max(d[1],.6)
    top=tr[-1];pts=np.concatenate([ell(np.array(c)+np.array([top[0],0,top[2]])*min(1,c[1]/th),r,n,rg,.25 if o.get('shell',1) else 0) for c,r,n in o['crown'](rg)]);pts=pts[pts[:,1]>o.get('ymin',th*.75)]
    P,par=colonise(tr,pts,D,o.get('di',D*9),o.get('dk',D*2.1),rg,o.get('grav',0),wob=o.get('wob',.12));n=len(P);cnt=np.zeros(n);kids=np.zeros(n,int)
    for i in range(n-1,0,-1):kids[par[i]]+=1
    e=2.35;r=np.zeros(n)
    for i in range(n-1,-1,-1):
        if kids[i]==0:r[i]=.011**e
        if par[i]>=0:r[par[i]]+=r[i]
    r=r**(1/e);r*=o['R']/r[0];cen=np.array([top[0],pts[:,1].mean(),top[2]]);ext=np.ptp(pts,0)/2+.01
    aof=lambda q:float(np.clip(.45+.55*np.linalg.norm((q-cen)/ext)**1.3,.4,1)) if q[1]>o.get('ymin',th*.75)-1 else .95
    tips=np.where((kids==0)|((r<r[0]*o.get('lr',.11))&(rg.random(n)<o.get('lp',.5)*1.35)))[0];tips=tips[P[tips][:,1]>o.get('ymin',th*.6)];out=[]
    for lod in(0,1):
        m=M();rg2=np.random.default_rng(seed+1);limbs(m,P,par,r,[o.get('rm',.018),r[0]*.20][lod],o['bark'],[11,5][lod],H,aof)
        T=tips if lod==0 else tips[rg2.random(len(tips))<o.get('l1',.5)];sc=[1,1.5][lod]
        for i in T:
            q=P[i];dr=q-P[par[i]] if par[i]>=0 else np.array([0,1,0]);dr=dr/np.linalg.norm(dr);on=(q-cen)/ext;on=on/(np.linalg.norm(on)+1e-9);on[1]+=.35;on/=np.linalg.norm(on)
            for c in range([o.get('nc',2),1][lod]):
                if o.get('hang'):
                    up=np.array([0,1,0]);a=rg2.uniform(0,PI);sd=np.array([math.cos(a),0,math.sin(a)]);hh=min(o['leaf']*rg2.uniform(.6,1.25),q[1]-.5);card(m,q+[0,.12,0],up,sd,hh,hh*.42*sc**.7,o['cell'],on*.8+[0,.2,0],aof(q),rg2.random(),1.0,.03,piv=1)
                    if q[1]>o['H']*.56 and c<2: # strands arching over the crown
                        b=math.atan2(q[2]-cen[2],q[0]-cen[0])+rg2.normal()*.8;od=np.array([math.cos(b),0,math.sin(b)]);ua=np.array([0,1,0])-od*rg2.uniform(.6,1.5);ua/=np.linalg.norm(ua);sa=np.array([-od[2],0,od[0]]);ha=o['leaf']*rg2.uniform(.45,.8);card(m,q+np.array([0,rg2.uniform(.25,.7),0])-od*.45,ua,sa,ha,ha*.9*sc**.6,o['cell'],on*.6+[0,.6,0],.96,rg2.random(),.7,.16,piv=1)
                else:
                    up=dr*o.get('fw',.75)+on*.35+rg2.normal(size=3)*o.get('sp',.42)+np.array([0,o.get('lift',.05),0]);up/=np.linalg.norm(up);sd=np.cross(up,rg2.normal(size=3));sd/=np.linalg.norm(sd)
                    if o.get('flat'):sd=np.cross(up,[0,1,0])+rg2.normal(size=3)*.35;sd/=np.linalg.norm(sd)
                    h=o['leaf']*rg2.uniform(.75,1.2)*sc;card(m,q-up*h*.18,up,sd,h,h*o.get('asp',.95),o['cell'],on,aof(q),rg2.random(),min(1,.35+.65*q[1]/H),.10)
        out.append(m.out())
    return k,out
def pinecrown(H,w,k):
    def f(rg):
        L=[]
        for i in range(k):
            y=H*(.56+.40*i/(k-1));a=rg.uniform(0,2*PI);q=w*(1-.55*(i/(k-1))**1.5)
            for j in range(2 if i<k-1 else 1):b=a+j*PI+rg.normal()*.5;o=q*.55 if i<k-1 else 0;L.append(((math.cos(b)*o,y+rg.normal()*.2,math.sin(b)*o),(q*.62,H*.050,q*.62),120))
        return L
    return f
one=lambda c,r,n:lambda rg:[(c,r,n)]
def lumpy(H,y,r,ry,n,k=7):
    def f(rg):
        L=[((0,y,0),(r*.72,ry*.8,r*.72),n//3)]
        for i in range(k):a=i/k*2*PI+rg.normal()*.25;L.append(((math.cos(a)*r*.58,y+rg.uniform(-.35,.55)*ry,math.sin(a)*r*.58),(r*.46,ry*.48,r*.46),n*2//3//k))
        return L
    return f
S_=dict(
 pine0=dict(H=9,D=.34,trunk=5.4,twist=.17,lean=.28,crown=pinecrown(9,3.4,5),R=.21,bark=0,cell=3,leaf=1.02,nc=3,flat=1,fw=.8,lift=.28,sp=.30,ymin=4.2,lp=.55,l1=.52,rm=.028),
 pine1=dict(H=13,D=.42,trunk=8.6,twist=.09,lean=.12,crown=pinecrown(13,3.7,6),R=.25,bark=0,cell=3,leaf=1.15,nc=3,flat=1,fw=.8,lift=.28,sp=.30,ymin=6.5,lp=.55,l1=.52,rm=.034),
 zelk=dict(H=14,D=.46,trunk=2.8,twist=.05,crown=lumpy(14,8.6,6.4,4.3,1250,8),R=.46,bark=2,cell=0,leaf=1.42,nc=3,grav=.10,ymin=3.6,lp=.42,lr=.075,l1=.52,rm=.045,di=6),
 oak=dict(H=11,D=.40,trunk=3.6,twist=.09,lean=.08,crown=lumpy(11,7.2,3.7,3.5,800,6),R=.24,bark=1,cell=1,leaf=1.18,nc=3,ymin=3.2,lp=.46,l1=.52,rm=.034),
 willow=dict(H=9.5,D=.38,trunk=2.8,twist=.09,lean=.14,crown=lumpy(9.5,7.0,3.7,2.0,560,6),R=.33,bark=2,cell=4,leaf=3.3,nc=3,hang=1,ymin=3.8,lp=.36,lr=.09,l1=.52,rm=.036),
 ginkgo=dict(H=19,D=.52,trunk=6.0,twist=.04,crown=lambda rg:[((0,5.5+i*2.0,0),(4.4*(1-(i/6.4)**2)+.6,1.5,4.4*(1-(i/6.4)**2)+.6),230) for i in range(7)],R=.62,bark=1,cell=2,leaf=1.35,nc=3,grav=.08,ymin=3.6,lp=.42,l1=.52,rm=.05,di=5.5),
 fruit=dict(H=5,D=.24,trunk=1.35,twist=.13,lean=.22,crown=lumpy(5,3.2,1.9,1.45,560,5),R=.105,bark=1,cell=2,leaf=.74,nc=3,ymin=1.6,lp=.5,l1=.52,rm=.016),
 jujube=dict(H=6,D=.26,trunk=1.9,twist=.12,lean=.18,crown=lumpy(6,4.1,1.7,1.75,520,5),R=.095,bark=2,cell=0,leaf=.72,nc=3,ymin=1.9,lp=.5,l1=.52,rm=.016),
 juniper=dict(H=6,D=.30,trunk=2.2,twist=.26,lean=.5,crown=lumpy(6,3.9,2.6,1.4,520,6),R=.34,bark=2,cell=3,leaf=.86,nc=3,ymin=2.2,lp=.55,l1=.52,rm=.024),
 shrub=dict(H=1.4,D=.12,trunk=.14,crown=one((0,.75,0),(.72,.62,.72),260),R=.035,bark=1,cell=13,leaf=.50,nc=3,ymin=.15,lp=.6,l1=.52,rm=.007,di=1.2),
 azalea=dict(H=1.0,D=.10,trunk=.10,crown=one((0,.50,0),(.62,.42,.62),240),R=.03,bark=1,cell=0,leaf=.34,nc=3,ymin=.1,lp=.6,l1=.52,rm=.006,di=1.0))
def hedge():
    out=[]
    for lod in(0,1):
        m=M();rg=np.random.default_rng(4);
        for i in range([150,46][lod]): # one metre of clipped hedge, 1 m high, .7 deep
            f=rg.integers(0,4);x=rg.uniform(-.5,.5);n=[(0,0,1),(0,0,-1),(0,1,0),(0,1,0)][f];p=np.array([x,rg.uniform(.05,.92),.27*n[2]]) if f<2 else np.array([x,.86,rg.uniform(-.27,.27)]);n=np.array(n,float);up=n*.5+rg.normal(size=3)*.6+[0,.5,0];up/=np.linalg.norm(up);sd=np.cross(up,n+rg.normal(size=3)*.4);sd/=np.linalg.norm(sd);h=.32*[1,1.7][lod];card(m,p-up*h*.4,up,sd,h,h,13,n*.8+[0,.25,0],.55+.45*p[1],rg.random(),.06)
        out.append(m.out())
    return 'hedge',out
def plants(k,cell,n,h,w,spread,tilt=.12,ao0=1):
    out=[]
    for lod in(0,1):
        m=M();rg=np.random.default_rng(7);c=n if lod==0 else max(1,n//3)
        for i in range(c):
            a=i/c*PI+rg.uniform(0,.5);sd=np.array([math.cos(a),0,math.sin(a)]);p=np.array([rg.normal()*spread,0,rg.normal()*spread]);up=np.array([rg.normal()*tilt,1,rg.normal()*tilt]);up/=np.linalg.norm(up);hh=h*rg.uniform(.75,1.15);nn=np.array([[0,1,0]]*6)*1.0;x=len(m.c);card(m,p-[0,.02,0],up,sd,hh,w*hh/h*(1 if lod==0 else 1.4),cell,nn,1,rg.random(),.5,.08);m.c[-1]=m.c[-1].copy();m.c[-1][:2,0]=.45;m.c[-1][:2,2]=0;m.c[-1][4:,2]=.9
        out.append(m.out())
    return k,out
def flatp(k,cell,n,r,y0,y1,size,extra=None):
    out=[]
    for lod in(0,1):
        m=M();rg=np.random.default_rng(3)
        for i in range(n if lod==0 else n//2):
            a=rg.uniform(0,2*PI);q=math.sqrt(rg.random())*r;s=size*rg.uniform(.6,1.15);p=np.array([math.cos(a)*q,rg.uniform(y0,y1),math.sin(a)*q]);b=rg.uniform(0,2*PI);up=np.array([math.cos(b),rg.normal()*.10,math.sin(b)]);sd=np.array([-math.sin(b),rg.normal()*.10,math.cos(b)]);card(m,p-up*s/2,up,sd,s,s,cell,np.array([0,1.,0]),.95,rg.random(),.15,-.04)
        if extra:
            for i in range(extra[1] if lod==0 else 1):a=rg.uniform(0,2*PI);q=math.sqrt(rg.random())*r*.9;h=extra[2];sd=np.array([math.cos(a),0,math.sin(a)]);[card(m,np.array([math.cos(a)*q,-.05,math.sin(a)*q]),np.array([0,1.,0]),s_,h,h*.8,extra[0],np.array([0,1.,0]),1,.5,.2,.0) for s_ in(sd,np.cross(sd,[0,1,0]))]
        out.append(m.out())
    return k,out
def job(a):return grow(a[0],a[1],S_[a[0]])
if __name__=='__main__':
    t0=time.time();jobs=[(k,31+i) for i,k in enumerate(S_)]
    with ProcessPoolExecutor(4) as ex:res=list(ex.map(job,jobs))
    res+=[hedge(),plants('grass',5,8,.46,.50,.16),plants('sward',14,6,.24,.42,.20),plants('reed',6,7,1.7,1.1,.22),plants('holly',7,3,1.75,1.5,.10,.05),plants('veg',11,3,.36,.44,.03),plants('pepper',12,3,.62,.55,.03),flatp('gourd',15,9,1.5,.02,.10,1.25),flatp('lotus',9,15,1.7,.02,.34,.62,(10,3,.62))]
    H={};bl=[];o=0
    def put(b):
        global o
        b+=b'\0'*(-len(b)%4);s=o;bl.append(b);o+=len(b);return s
    for k,ls in res:
        H[k]=dict(h=round(float(ls[0][0][:,1].max()),2),r=round(float(np.abs(ls[0][0][:,[0,2]]).max()),2),l=[])
        for v,n,u,c,t in ls:
            nn=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);z=lambda a:np.c_[a,np.zeros(len(a))]
            H[k]['l'].append(dict(nv=len(v),ni=t.size,p=put(z(np.round(v*1500)).astype('<i2').tobytes()),n=put(z(np.round(nn*127)).astype('i1').tobytes()),u=put(np.round(u*2048).astype('<i2').tobytes()),c=put(np.round(np.clip(c,0,1)*255).astype('u1').tobytes()),i=put(t.astype('<u2').tobytes())));assert len(v)<65536
    j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-len(j)%4);open(R+'/jongno/data/trees.bin','wb').write(struct.pack('<I',len(j))+j+b''.join(bl));print({k:[(e['nv'],e['ni']//3) for e in v['l']]+[v['h'],v['r']] for k,v in H.items()},round(o/1e6,2),'MB',round(time.time()-t0,1),'s')
