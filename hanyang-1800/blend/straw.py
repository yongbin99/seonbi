# Straw sacks of 1800 (seom): a coarse woven mat, folded, its ends tucked in and sewn, tied with straw rope. Pillow-shaped, so they lie flat and are stacked like sandbags.
# The round-ended bale and the fine kamani bag came later (kamani: about 1900). Front +z, ground at y 0, metres.
from lib import *
WEAVE=256 # picture of the coarse straw weave (unreal/pictures.py), 0.6 m wide
ROPE='#d9c088'
def lump(P,s,a,k=0): # soft unevenness of a filled sack
    x,y,z=P[...,0],P[...,1],P[...,2];f=6.28/s;return a*(np.sin(x*f+1.7*np.sin(z*f*.8+k)+k)*np.cos(z*f*1.1+y*f*.7+2*k)+.5*np.sin(x*f*2.3+k*3+y*f*2)*np.sin(z*f*2.1+k))
def twist(q,P,r=.008,n=5):q.tube(P,r,(MAT,ROPE),n,cap=False)
def stray(q,P,D,L=(.05,.13),w=.0022,cols=('#d8c48c','#b89c60')): # loose stalk ends sticking out of the weave
    r=q.rg
    for p,d in zip(P,D):
        p=np.asarray(p);d=np.asarray(d,float)+r.normal(0,.35,3);d/=np.linalg.norm(d);l=r.uniform(*L);s=np.cross(d,r.normal(0,1,3));s/=np.linalg.norm(s)+1e-9;e=p+d*l+[0,-l*.25,0];m=p+d*l*.55;s=s*w
        q.add(np.array([p-s,p+s,m+s,m-s,e]),np.tile(np.cross(s,d)/w,(5,1)),np.array([[0,0],[.01,0],[.01,.05],[0,.05],[.005,.1]]),[[0,1,2],[0,2,3],[3,2,4]],(MAT,cols[r.integers(len(cols))]))
def seom(k=0,L=.43,W=.265,H=.140,ny=26,nt=30): # filled sack lying down, long side x, 0.86 x 0.53 x 0.27
    def f(q):
        q.rg=np.random.default_rng(40+k);r=q.rg;u=np.linspace(-1,1,ny);t=np.linspace(0,2*PI,nt+1);U,T=np.meshgrid(u,t,indexing='ij');e=np.abs(U)
        w=W*(1-.10*e**3);h=H*np.maximum(1-e**5.5,0)**.55+.012;n=2/2.5;c,s=np.cos(T),np.sin(T)
        X=L*U*(1-.05*np.abs(s)**2*(e>.8));Z=w*np.sign(c)*np.abs(c)**n;Y=h*np.sign(s)*np.abs(s)**n
        g=sum(np.exp(-((U-a)/.055)**2) for a in RP_[k%3]);Z=Z*(1-.055*g);Y=Y*(1-.10*g) # drawn in where the ropes sit
        P=np.stack([X,Y,Z],-1);d=lump(P,.30,.013,k)*(1-e**6);P[...,1]+=d*np.tanh(s*5);P[...,2]+=d*.6*np.tanh(c*5)
        P[...,1]+=(-.030*(U-.1*(k%3-1))**2 if k%2 else .010*U**2);P[...,1]=np.where(P[...,1]<-.105,-.105+(P[...,1]+.105)*.25,P[...,1])+.118 # settled on its underside
        a=T*W*1.35/.6;q.grid(P,np.stack([a,(U+1)*L/.6],-1)[...,::-1],(WEAVE,'#ffffff'),cu=False)
        for x in RP_[k%3]: # ropes
            i=int(np.argmin(np.abs(u-x)));R=P[i]-[0,.118,0];m=np.hypot(R[:,1],R[:,2])[:,None];R=R*(1+.010/m)+[0,.118,0];twist(q,R,.0085);j=int(r.integers(4,9));z=R[j];[twist(q,[z,z+[.01*b,.018,.02],z+[.045*b,.004,.045]],.006,4) for b in(1,-1)]
        R=[P[i,nt//4]+[0,.010,0] for i in range(1,ny-1,2)];twist(q,R,.008)
        for b in(1,-1): # the end: folded in and sewn over with rope
            i=0 if b<0 else ny-1;E=P[i];z=np.linspace(-.9,.9,19)*W*.9;y0=E[:,1].mean();S=np.c_[np.full(19,b*(L*.965)),y0+.024*np.where(np.arange(19)%2,1,-1),z];twist(q,S,.006,4)
            m=26;zz=r.uniform(-.85,.85,m)*W;stray(q,np.c_[np.full(m,b*L*.97),y0+r.normal(0,.014,m),zz],np.tile([b,.1,0],(m,1)))
        m=16;i=r.integers(2,ny-2,m);j=r.integers(0,nt//2,m);stray(q,P[i,j],P[i,j]-[0,.118,0]*np.ones((m,3))+r.normal(0,.1,(m,3)),(.03,.09))
    return proto(f,f'seom{k}')
RP_=[(-.52,0.02,.55),(-.36,.40),(-.60,-.18,.22,.58)]
SK=['#e6d2a0','#d4bc86','#c4a970','#dcc692','#b89d68']
def heapseom(m,x,z,y=0,nx=3,nz=2,ny=3,cols=SK,turn=0.,s=1.): # stack in courses, every sack over a joint of the course below; sagging, never straight
    rg=m.rg;O=[[] for _ in range(6)];pitch=.200*s;m.push(x,y,z,turn);ny=min(ny,3 if nx==1 else 5);dx,dz=.875*s,.545*s;W0=(nx-1)*dx/2;D0=(nz-1)*dz/2
    for j in range(ny):
        a=nx-(j%2 if nx>1 else 0);b=nz-(1 if nz>1 and j>=2 else 0)
        if j==ny-1 and a>1:a-=int(rg.integers(0,2)) # the top course is begun
        for i in range(a):
            for k in range(b):
                O[int(rg.integers(6))].append((-W0+(j%2)*dx/2*(nx>1)+i*dx+rg.normal(0,.022),j*pitch,-D0+k*dz+(j>=2)*dz/2*(nz>1)+rg.normal(0,.020),rg.normal(0,.045)+(PI if rg.random()<.5 else 0),rg.normal(0,.018),rg.normal(0,.018)))
    for k,P in enumerate(O):
        if P:m.scatter(seom(k),np.array([rotm(*p[3:])*s for p in P]),np.array([p[:3] for p in P]),.10,cols=[lin(cols[rg.integers(len(cols))]) for _ in P])
    m.solid(-W0-.42*s,-D0-.27*s,W0+.42*s,D0+.27*s,-.1,ny*pitch);m.pop()
def openseom(m,x,z,fill=None,r=.24,h=.44,y=0,top=.55): # sack standing open, its mouth rolled down, slumped by its own weight; fill(m,x,y,z,r) heaps what is in it
    rg=m.rg;k=float(rg.uniform(0,9));n=34;t=np.linspace(0,2*PI,n+1);v=np.array([0,.03,.10,.22,.38,.55,.72,.86,.96]);R=np.array([.86,1.0,1.10,1.15,1.12,1.05,.98,.97,1.0])*r
    T,V=np.meshgrid(t,v,indexing='ij');Q=R[None]*(1/(np.abs(np.cos(T+k))**2.7+np.abs(np.sin(T+k))**2.7)**(1/2.7)*.93)*(1+.035*np.sin(3*T+k)+.03*np.sin(2*T+2*k)*V) # squarish in plan
    P=np.stack([Q*np.sin(T),V*h+.012*np.sin(2*T+k)*V,Q*np.cos(T)],-1);d=lump(P,.24,.010,k);P=P*(1+d[...,None]/r*[1,.0,1]);P[-1]=P[0];tint=np.clip(lin(SK[rg.integers(5)])*rg.uniform(.85,1.05),0,8);m.push(x,y,z,0,rg.normal(0,.02),rg.normal(0,.02))
    m.grid(P,np.stack([T*r*1.1/.6,V*h/.6],-1)+rg.random(2),(WEAVE,tint),cu=True)
    E=P[:,-1];o=E*[1,0,1];o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9;a=np.linspace(-.6,4.6,9);b=.026+.007*np.sin(5*t+k)+.004*np.sin(11*t+2*k);b[-1]=b[0] # the roll at the mouth
    G=np.stack([E+o*(np.cos(q)*b*-1.0+b*.55)[:,None]+[0,1,0]*(np.sin(q)*b*1.05)[:,None] for q in a],1);m.grid(G,np.stack([np.tile(t[:,None]*r/.6,(1,9)),np.tile(a[None]*.045/.6,(n+1,1))],-1),(WEAVE,tint*1.08),cu=True)
    j=rg.integers(0,n,22);stray(m,G[j,5],o[j]+[0,-.5,0],(.03,.08))
    if fill is None:m.lathe([(r*.98,h*.55),(r*.5,h*.50),(0,h*.48)],(MAT,'#4a3c24'),20,0,0,0)
    m.pop()
    if fill:fill(m,x,y+h*.95,z,r*1.0)
    m.solid(x-r,z-r,x+r,z+r,y-.1,y+h)
def emptyseom(m,x,z,y=0,n=4): # emptied sacks folded flat in a pile
    rg=m.rg
    for i in range(n):
        m.push(x+rg.normal(0,.02),y+i*.030,z+rg.normal(0,.02),rg.normal(0,.12));X,Z=np.meshgrid(np.linspace(-.34,.34,12),np.linspace(-.26,.26,10),indexing='ij');Y=.030+.006*np.sin(X*14+i)*np.sin(Z*12+i*2)-.028*np.maximum(0,np.maximum(np.abs(X)/.34,np.abs(Z)/.26)-.88)/.12;G=np.stack([X,Y,Z],-1);m.grid(G,np.stack([Z,X],-1)/.6+rg.random(2),(WEAVE,SK[rg.integers(5)]),flip=True);m.pop()
