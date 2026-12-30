# licensed shop on Jongno: 13 x 5.4 m, four bays, tiled gable roof; open front with removable planks, raised selling floor, store room behind
from lib import *;from roof import *;from pavilion import column,stones,paving,bay;import json
W,D,H,B0=13.,5.4,2.8,.24;WD='#cdbfae';WDD='#a8998a'
def wallpanel(m,x0,x1,y0,y1,z,mat,th=.09,rails=2):m.box(x0,y0,z-th/2,x1,y1,z+th/2,mat,.004,.4)
def gableroof(m,W,D,eave,ov=1.05,end=.35,R=None,lod=0,lift=.20):
    B=D/2+ov;R=R or B*.60;q=(D/2)/B;ys=eave+.30;y=ys-R*((1-q)-.345*q*(1-q));r=Roof(m,W+2*end,2*B,y,R,hr=0,lift=lift,out=.05,k=.30,ridge_up=.10);(r.lay1 if lod else r.lay)()
    if not lod:r.eave();rafters(r,D/2,.055,(BEAM,WD),step=.31,dy=-.14,off=.10,inner=.05)
    r.deck(-.085,(EARTHW,'#e6dcc8'));r.ledge(.07,.09,.045,(BEAM,WD),-.045);r.ledge(.05,.04,.045,(CLAY,'#8c8c8c'),.0)
    ridge(r,r.A-.04,n=5 if not lod else 2,w=.23);return r
def endgable(m,r,D,eave,mat=(LIME,'#e8e0d0'),x=None,W=W):
    zz=np.linspace(-D/2+.08,D/2-.08,13)
    for sx in(1,-1):
        top=r.S(np.full(13,W/2),zz,np.abs(zz)/r.B)[:,1]-.13;P=np.stack([np.c_[np.full(13,sx*(W/2-.03)),np.full(13,eave-.06),zz],np.c_[np.full(13,sx*(W/2-.03)),top,zz]],1);U=np.stack([np.stack([zz]*2,1),np.stack([np.full(13,eave),top],1)],-1)/SC[mat[0]];m.grid(P,U,mat,N=np.tile([sx,0,0],(13,2,1)));P=P.copy();P[...,0]-=sx*.06;m.grid(P,U,mat,N=np.tile([-sx,0,0],(13,2,1)))
        for sz in(1,-1):q=np.linspace(0,r.B-.04,10);E=r.S(np.full(10,sx*(r.A-.06)),sz*q,q/r.B);r.rail(E+np.array([0,-.035,0]),.045,.24,(BEAM,WDD))
        m.box(sx*(W/2-.14),eave-.02,-D/2,sx*(W/2+.02),eave+.16,D/2,(BEAM,WD),.012);[m.box(sx*(W/2-.08),eave+.16,z-.07,sx*(W/2+.03),float(r.S(W/2,z,abs(z)/r.B)[1])-.14,z+.07,(BEAM,WD),.01) for z in(-1.3,0,1.3)]
def build(lod=0,seed=21,W=13.,nb=4):
    m=Mesh(seed,lod);rg=m.rg;X=np.linspace(-W/2+.10,W/2-.10,nb+1);zf,zb=D/2-.10,-D/2+.10;zm=-.55
    for r,(hx,hz) in((0,(W/2+.12,D/2+.28)),(PI,(W/2+.12,D/2+.12)),(PI/2,(D/2+.2,W/2+.12)),(-PI/2,(D/2+.2,W/2+.12))):m.push(0,0,0,r);stones(m,-hx,hx,-.35,B0,hz,rg,lmin=.5,lmax=1.3,dep=.36,col='#e6ddcf');m.pop()
    m.box(-W/2,-.3,-D/2,W/2,B0-.015,D/2,(EARTH2,'#e8e0d4'),.0,.4);m.floor(-W/2-.12,-D/2-.12,W/2+.12,D/2+.28,B0)
    for x in X:
        for z in(zf,zb,zm):column(m,x,z,B0,H+.02,.105,(BEAM,WD));m.solid(x-.1,z-.1,x+.1,z+.1,0,H)
    for z in(zf,zb,zm):
        for a,b in zip(X[:-1],X[1:]):m.box(a+.08,H-.20,z-.07,b-.08,H-.02,z+.07,(BEAM,WD),.012,.4,ax=0)
        m.tube([[-W/2-.28,H+.115,z],[W/2+.28,H+.115,z]],.115,(BEAM,WD),12,seg=.5)
    for x in X:m.beam([x,H+.10,zb-.12],[x,H+.10,zf+.22],.18,.26,(BEAM,WD),.02);m.beam([x,H+1.0,-1.35],[x,H+1.0,1.35],.15,.2,(BEAM,WD),.02);[m.box(x-.07,H+.2,z-.07,x+.07,H+.95,z+.07,(BEAM,WD),.01) for z in(-1.2,1.2)];m.box(x-.07,H+1.1,-.07,x+.07,H+1.62,.07,(BEAM,WD),.01)
    m.tube([[-W/2+.1,H+1.72,0],[W/2-.1,H+1.72,0]],.10,(BEAM,WD),10,seg=.6)
    for z in(-1.3,1.3):m.tube([[-W/2+.1,H+1.12,z],[W/2-.1,H+1.12,z]],.09,(BEAM,WD),10,seg=.6)
    # end walls: rubble-and-clay foot, plaster above, timber rails
    for sx in(1,-1):
        x=sx*(W/2-.10)
        for a,b in((zb,zm),(zm,zf)):
            a+=.09;b-=.09;m.push(x,0,0,sx*PI/2);u0,u1=sorted((-sx*a,-sx*b));y=B0
            while y<B0+.78:
                h=rg.uniform(.13,.19);q=u0
                while q<u1-.02:
                    l=min(rg.uniform(.16,.34),u1-q);l=u1-q if u1-q-l<.09 else l;[pebble(m,q+l/2,y+h/2,bk*-.012+(1-bk)*.012,l/2-.004,h/2-.003,.075,(STONE,'#dcd2c2'),bk) for bk in(0,1)];q+=l
                y+=h
            m.box(u0,B0,-.055,u1,B0+.86,.055,(EARTHW,'#e2d6c0'),0);m.box(u0,B0+.84,-.06,u1,B0+.94,.06,(BEAM,WD),.008);m.box(u0,B0+.94,-.035,u1,H+.06,.035,(LIME,'#ece4d4'),0,.35);mid=(u0+u1)/2;m.box(mid-.045,B0+.94,-.055,mid+.045,H+.02,.055,(BEAM,WD),.008);m.box(u0,B0+1.75,-.05,u1,B0+1.83,.05,(BEAM,WD),.008);m.pop()
        m.solid(x-.1,-D/2,x+.1,D/2,0,H)
    # back wall
    for a,b in zip(X[:-1],X[1:]):
        a+=.09;b-=.09;m.push(0,0,zb,PI);m.box(-b,B0,-.05,-a,B0+.9,.05,(EARTHW,'#dccfb8'),0,.35);m.box(-b,B0+.9,-.06,-a,B0+1.0,.06,(BEAM,WD),.008);m.box(-b,B0+1.,-.035,-a,H-.18,.035,(LIME,'#e6dccb'),0,.35);c=-(a+b)/2
        if True: # small barred window
            m.box(c-.42,B0+1.32,-.055,c+.42,B0+1.38,.06,(BEAM,WDD),.006);m.box(c-.42,B0+1.92,-.055,c+.42,B0+1.98,.06,(BEAM,WDD),.006)
            for k in range(8):m.box(c-.37+k*.1,B0+1.38,.0,c-.34+k*.1,B0+1.92,.05,(BEAM,WDD),.004)
            m.box(c-.42,B0+1.38,.02,c+.42,B0+1.92,.036,(CLOTH,'#1c1712'),0)
        m.pop()
    m.solid(-W/2,zb-.1,W/2,zb+.1,0,H)
    # partition to the store room: plank wall, one doorway with a hung cloth in the second bay
    for i,(a,b) in enumerate(zip(X[:-1],X[1:])):
        a+=.09;b-=.09
        if i==1:
            m.box(a,B0,zm-.05,a+.95,H-.2,zm+.05,(PLANK,WDD),.004,.4,ax=1);m.box(b-.95,B0,zm-.05,b,H-.2,zm+.05,(PLANK,WDD),.004,.4,ax=1);m.box(a+.95,B0+2.02,zm-.05,b-.95,H-.2,zm+.05,(PLANK,WDD),.004,.4);w=(b-a-1.9)/2
            for s_ in(0,1):
                x0=a+.95+s_*w;hang(m,x0+.01,x0+w-.01,B0+2.0,B0+.62,zm+.06,(CLOTH,'#4a5a74'),.02)
            m.solid(a,zm-.06,a+.95,zm+.06,0,H);m.solid(b-.95,zm-.06,b,zm+.06,0,H)
        else:
            k=int((b-a)/.27);
            for j in range(k):q0=a+(b-a)*j/k;m.box(q0+.002,B0,zm-.02,q0+(b-a)/k-.002,H-.2,zm+.018+rg.normal(0,.002),(PLANK,WDD),.005,.45,ax=1)
            for y in(.5,1.5,2.2):m.box(a,B0+y,zm-.06,b,B0+y+.09,zm-.015,(BEAM,WD),.006)
            m.solid(a-.1,zm-.08,b+.1,zm+.08,0,H)
    # raised selling floor in bays 0,2,3; bay 1 is the earthen way in
    for i,(a,b) in enumerate(zip(X[:-1],X[1:])):
        if i==1:continue
        y=B0+.40;z0,z1=zm+.05,zf-.02;k=int((b-a)/.24)
        for j in range(k):q=a+(b-a)*j/k;m.box(q+.002,y-.035,z0,q+(b-a)/k-.002,y+rg.normal(0,.0015),z1,(PLANK,'#d8c8b4'),.005,.35,ax=2)
        m.box(a+.10,y-.17,z1-.06,b-.10,y-.03,z1+.02,(BEAM,WD),.01,.4);[m.box(q-.05,B0,z1-.09,q+.05,y-.16,z1-.01,(BEAM,WD),.008) for q in(a+.9,b-.9)];m.floor(a,z0,b,z1+.05,y);
        [m.box(x0-.02,B0,z0,x0+.02,y-.03,z1-.06,(PLANK,WDD),.004) for x0 in((b-.1,) if i==0 else (a+.1,) if i==2 else ())]
    # front: grooved sill and lintel, a few shop planks still standing, the rest stacked at the end bay
    for i,(a,b) in enumerate(zip(X[:-1],X[1:])):
        m.box(a+.09,H-.32,zf-.05,b-.09,H-.20,zf+.05,(BEAM,WDD),.008,.4)
        if i==nb-1:
            for j in range(4):q=b-.09-(j+1)*.30;m.box(q+.003,B0+.02,zf-.02,q+.297,H-.32,zf+.02,(PLANK,'#b8a890'),.005,.4,ax=1)
            m.solid(b-1.3,zf-.05,b,zf+.05,0,H)
    for j in range(5):m.push(-W/2+.30+j*.012,B0,zf+.23+j*.048,0,-.075);m.box(0,0,-.018,.30,2.32,.018,(PLANK,'#b8a890'),.005,.4,ax=1);m.pop()
    # rolled reed blinds under the eave and hung cloth awning poles
    for i in[q for q in range(nb) if q!=1]:a,b=X[i]+.15,X[i+1]-.15;m.tube([[a,H-.42,zf+.13],[b,H-.42,zf+.13]],.075,(MAT,'#e6d8b0'),14,seg=.3);[m.tube(np.c_[np.full(9,q),H-.42+np.sin(np.linspace(0,2*PI,9))*.08,zf+.13+np.cos(np.linspace(0,2*PI,9))*.08],.007,(CLOTH,'#5a4a38'),5,cap=False) for q in(a+.35,b-.35)]
    r=gableroof(m,W,D,H+.02,lod=lod);endgable(m,r,D,H+.02,W=W)
    return m
def hang(m,x0,x1,y1,y0,z,mat,amp=.03,waves=3,seg=.06):
    nx=max(3,int((x1-x0)/seg));ny=max(2,int((y1-y0)/.12));u=np.linspace(0,1,nx+1)[:,None];v=np.linspace(0,1,ny+1)[None];f=m.rg.random()*6;zz=z+amp*(v**.7)*np.sin(u*waves*2*PI+f+v*.8)+amp*.4*v*np.sin(u*7+f*2);P=np.stack([x0+(x1-x0)*(u+0*v)+.01*v*np.sin(u*9+f),y1+(y0-y1)*(v+0*u),zz],-1);U=np.stack([(u+0*v)*(x1-x0),(v+0*u)*(y1-y0)],-1)/SC[mat[0]] if mat[0]<16 else None
    m.grid(P,U,mat);Q=P.copy();Q[...,2]-=.004;du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True);m.grid(Q,U,mat,N=n if n[...,2].mean()<0 else -n)
def _peb(q): # unit field stone: rounded front and sides, no back (it sits in the clay)
    n=3.4;f=lambda P:P/((np.abs(P)**n).sum(-1,keepdims=True))**(1/n);g=np.linspace(-1,1,5);h=np.array([1,.45,-.35])
    X,Y=np.meshgrid(g,g,indexing='ij');F=[np.stack([X,Y,0*X+1],-1)]
    for sx,ax in((1,0),(-1,0),(1,1),(-1,1)):
        A,B=np.meshgrid(g,h,indexing='ij');P=np.empty(A.shape+(3,));P[...,ax]=sx;P[...,1-ax]=A;P[...,2]=B;F.append(P)
    for P in F:
        Q=f(P);N=np.sign(Q)*np.abs(Q)**(n-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);U=np.stack([Q[...,0]*.17+Q[...,2]*.05,Q[...,1]*.12+Q[...,2]*.05],-1)/SC[STONE];q.grid(Q,U,(STONE,'#ffffff'),N=N)
def pebble(m,x,y,z,rx,ry,rz,mat,back=0):
    A=rotm(PI if back else 0)@rotm(m.rg.normal(0,.06),m.rg.normal(0,.06),m.rg.normal(0,.07));m.scatter(proto(_peb),[A@np.diag([rx*m.rg.uniform(.94,1.03),ry*m.rg.uniform(.92,1.03),rz*m.rg.uniform(.85,1.15)])],[[x,y,z]],tint=.2,cols=[lin(mat[1])*np.array([1,m.rg.uniform(.94,1.0),m.rg.uniform(.85,1.02)])])
