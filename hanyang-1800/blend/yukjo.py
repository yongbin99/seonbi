# The street of ministries before Gyeongbokgung, as in early summer 1800. build(kind, lod). Front of every model is +z.
from gyeongbok import *
import gyeongbok as Gb,jongmyo as J,goods as Go,palace as Pl,huwon as Hu,house as Hs,nae as Na
IRON=(BRONZE,'#5a5550');W1=(PLANK,'#8a6a48');W2=(FINE,'#6a4028');BW=2.4;PC=dict(style='plank');OP=dict(style='plank',open_=1);BR_=dict(style='bars',low=.3)
def ovl(m,x,y,z,a=0):m.push(x,y,z,a);return m
def ikf(m,S,yc): # plain round purlin on the head beams, cut off square where the next length begins
    for a,E,off in S[:2]:m.push(0,0,0,a);m.box(E[0],yc,off-.05,E[-1],yc+.17,off+.05,(PAINT,GRN),.008,1.2,ax=0);m.tube([[E[0],yc+.28,off],[E[-1],yc+.28,off]],.125,(PAINT,GRN),12 if not m.lod else 5,seg=1.2,cap=False);m.pop()
    return yc+.28
import roof as Rf
def slim(f): # far models of things that stand here by the hundred: coarser corrugation on the roof
    def g(lod):
        if not lod:return f(lod)
        C=next(c for c in vars(Rf).values() if isinstance(c,type) and 'lay1' in vars(c));o=C.lay1
        def l1(s):
            m=s.m
            for cs,q in s.paths():
                w=(cs[1]-cs[0])/2
                for c in cs:
                    P=q(c)
                    if P is None:continue
                    P=P[[0,len(P)//2,-1]];h=P[-1]-P[0];h[1]=0;h/=np.linalg.norm(h);sd=np.cross([0,1,0],h);r=m.rg.random();m.grid(np.stack([P+sd*a+np.array([0,b,0]) for a,b in((-w,.015),(0,.115),(w,.015))]),np.stack([np.tile(np.array([[0],[.15],[.30]])+r,(1,3)),np.tile([0,1.5,3.],(3,1))],-1),(CLAY,'#f0f0f0'),flip=True)
        C.lay1=l1
        try:return f(lod)
        finally:C.lay1=o
    return g
def wlf(lod,L): # far wall: a stone band between two lime ones, zigzag tiles above
    if not lod:return wal(lod,L,2.05)
    m=Mesh(521,1);m.box(-L/2,-1.3,-.30,L/2,.30,.30,(GRAN,GR),0,1.2,ax=0,skip='y-');m.box(-L/2,.30,-.27,L/2,1.95,.27,(GRAN,'#bdb0a4'),0,.8,ax=0,skip='y-y+')
    n=int(round(L/.3))
    for s in(1,-1):
        X=np.linspace(-L/2,L/2,2*n+1);y=np.where(np.arange(2*n+1)%2,.10,0);G=np.stack([np.stack([X,2.12+y,np.full(len(X),s*.62)],-1),np.stack([X,2.50+y,np.full(len(X),s*.07)],-1)],1);m.grid(G,np.stack([np.stack([X,0*X],-1),np.stack([X,0*X+.7],-1)],1),(CLAY,'#f0f0f0'),flip=s<0)
        m.quad(*[[a,2.02,s*b] for a,b in((-L/2,.27),(L/2,.27),(L/2,.62),(-L/2,.62))],(CLAY,'#8a8a8a'),seg=5);m.box(-L/2,2.0,min(s*.58,s*.63),L/2,2.13,max(s*.58,s*.63),(CLAY,'#cfcfcf'),0,2,ax=0)
    m.box(-L/2,2.46,-.10,L/2,2.66,.10,(LIME,'#d8cfbd'),0,1.2,ax=0);m.solid(-L/2,-.33,L/2,.33,-1.4,2.05);return m
# ---- ranges: long low buildings in lengths of three bays, joined end to end. The back (-z) may look to a street
def rng(lod,seed,st,furn=None,rooms=(),inner=(),n=3,boards=(),b=.46,hc=2.62,d=4.2,steps=(),back=None,maru=(),lof=True):
    L=n*BW;X=np.linspace(-L/2,L/2,n+1);o_c,o_g,o_k=Hu.cols_,Hu.gable,Hu.ik;Hu.ik=ikf
    Hu.cols_=lambda X_,Z_,inner=():[c for c in cols_(X_,Z_) if c[0]<X_[-1]-.01]
    Hu.gable=lambda m,w,dd,yax,ov,e,slope=.6:gable(m,w,dd,yax,.70,0,(0,0),slope=.60)
    f=lambda s,i:st(s,i) if s in'FB' else (V_ if s=='L' else None)
    m=Mesh(seed,lod);rg=m.rg;pf=d/2+.45
    for sg in(1,-1): # foundation stones
        m.push(0,0,0,0 if sg>0 else PI)
        if lod:m.box(-L/2,-1.6,pf-.4,L/2,b,pf,(GRAN,GR),0,3)
        else:st2(m,-L/2,L/2,b-.24,b,pf,rg,big=True);st2(m,-L/2,L/2,-.10,b-.24,pf-.03,rg);m.box(-L/2,-1.6,pf-.4,L/2,-.10,pf-.02,(GRAN,'#b9b0a4'),0,.9,ax=0,skip='y+')
        m.pop()
    m.floor(-L/2,-pf,L/2,pf,b);m.quad([-L/2,b-.006,pf-.05],[L/2,b-.006,pf-.05],[L/2,b-.006,-pf+.05],[-L/2,b-.006,-pf+.05],(EARTH,'#b9a88c'),seg=.8 if not lod else 3)
    if lod: # from a distance: plain panels between posts, one roof
        y0,y1=b+.02,b+.02+hc;T_=(BEAM,'#e2d2b6')
        for z,sd in((d/2,'F'),(-d/2,'B')):
            for i in range(n):
                q=st(sd,i);x0,x1=X[i]+.10,X[i+1]-.10
                if q is None:continue
                k=q.get('style') if isinstance(q,dict) else None;s_=1 if z>0 else -1
                if q is V_ or q==V_:m.box(x0,y0,z-.09,x1,y0+.86,z+.09,(GRAN,'#b4a99a'),0,.8,ax=0);m.box(x0,y0+.86,z-.07,x1,y1-.36,z+.07,(LIME,'#e9e0cc'),0,.9,ax=0);m.box(x0,y0+.80,z-.095,x1,y0+.90,z+.095,T_,0,1,ax=0)
                elif q.get('open_') or q==DO:m.box(x0,y1-.95,z-.05,x1,y1-.36,z+.05,T_,0,1,ax=0)
                elif k in('plank','bars'):m.box(x0,y0,z-.05,x1,y1-.36,z+.05,(PLANK,'#eadcc4'),0,.7);m.box(x0,y1-.95,z-.07,x1,y1-.86,z+.07,T_,0,1,ax=0)
                else:m.box(x0,y0,z-.05,x1,y1-.36,z+.05,(HANJI,'#e2dac6'),0,.8);[m.box(x-.035,y0,z-.06,x+.035,y1-.36,z+.06,T_,0,1) for x in(x0+.04,(x0+x1)/2,x1-.04)];m.box(x0,y0+.02,z-.06,x1,y0+.42,z+.06,T_,0,1,ax=0)
            m.box(-L/2,y1-.36,z-.08,L/2,y1+.02,z+.08,T_,0,1,ax=0);m.box(-L/2,y1+.16,z-.12,L/2,y1+.40,z+.12,T_,0,1,ax=0);[m.box(x-.12,y0,z-.12,x+.12,y1,z+.12,T_,0,1,skip='y+y-') for x in X[:-1]]
        m.box(-L/2,y0,-d/2+.1,-L/2+.06,y1+.3,d/2-.1,(LIME,'#d9cfba'),0,1);m.quad([-L/2,y1+.1,-d/2],[L/2,y1+.1,-d/2],[L/2,y1+.1,d/2],[-L/2,y1+.1,d/2],(BEAM,'#5a4a38'),seg=3)
        gable(m,L,d,yc_:=y1+.28,.70,0,(0,0),slope=.60)
    try:0 if lod else pav(lod,seed,X,[-d/2,d/2],b,b+.02,hc,.13,f,'gab',.45,.82,boards=[],steps=(),ceil=False,ground=False,rooms=rooms,inner=inner,furn=furn,m=m)
    finally:Hu.cols_,Hu.gable,Hu.ik=o_c,o_g,o_k
    for i,w in steps:m.box(X[i]+BW/2-w/2,-.4,pf,X[i]+BW/2+w/2,b*.52,pf+.42,(GRAN,GR),.02,.7,ax=0);m.floor(X[i]+BW/2-w/2,pf-.1,X[i]+BW/2+w/2,pf+.42,b*.52)
    for i in maru: # narrow wooden step along the rooms
        if not lod:umaru(m,X[i]+.04,d/2+.10,X[i+1]-.04,d/2+.74,b+.30,cols=1);[m.box(x_-.07,b-.02,d/2+.50,x_+.07,b+.18,d/2+.66,(GRAN,GR),.015,.5) for x_ in(X[i]+.3,X[i+1]-.3)]
        else:m.box(X[i],b+.2,d/2+.1,X[i+1],b+.31,d/2+.74,(PLANK,'#8a6a48'),0,2)
        m.floor(X[i],d/2,X[i+1],d/2+.74,b+.30);x_=(X[i]+X[i+1])/2;m.box(x_-.55,-.4,d/2+.80,x_+.55,.36,d/2+1.18,(GRAN,GR),.03 if not lod else 0,.6,ax=0);m.floor(x_-.55,d/2+.7,x_+.55,d/2+1.18,.36)
    if back: # small barred opening high in the wall toward the street
        for i in back:
            x=(X[i]+X[i+1])/2;m.push(-x if 0 else x,b+1.72,-d/2,PI);m.box(-.46,-.05,.03,.46,.01,.12,(PAINT,REDD),.006);m.box(-.46,.46,.03,.46,.52,.12,(PAINT,REDD),.006);[m.box(s*.43-.03,0,.03,s*.43+.03,.47,.12,(PAINT,REDD),.006) for s in(1,-1)];m.box(-.40,0,.055,.40,.46,.062,(STONE,'#14110e'),0,1)
            [m.box(-.36+k*.12-.018,0,.07,-.36+k*.12+.018,.47,.106,(PAINT,REDD),.004) for k in range(7) if not lod];m.pop()
    return m
def sacks(m,x,z,y,nx=3,nz=2,ny=3,c='#f4ecd6'): # straw bales of rice
    def bale(q):
        t=np.linspace(0,1,7);r=.21*np.sin(np.clip(t*PI,.55,PI-.55))**.3;q.tube(np.c_[(t-.5)*.78,np.full(7,.20),0*t],r,(MAT,'#ffffff'),12,sc=.6);[q.tube(np.c_[np.full(11,u),.20+np.sin(np.linspace(0,2*PI,11))*.212,np.cos(np.linspace(0,2*PI,11))*.212],.010,(MAT,'#9a7a48'),4,cap=False) for u in(-.22,0,.22)]
    O=[(x+i*.80+(j%2)*.05,y+j*.35,z+k*.42+(j%2)*.1) for j in range(ny) for k in range(nz-(j>1)) for i in range(nx)]
    m.scatter(proto(bale,'bale'),np.array([rotm(m.rg.normal(0,.05)) for _ in O]),np.array(O),tint=.14,cols=[lin(c)]*len(O));m.solid(x-.4,z-.2,x+(nx-1)*.8+.4,z+(nz-1)*.42+.2,-.1,y+ny*.35)
def files(m,x0,x1,z,y,rows=1,h=.24,c=('#d9c79c','#cbb483','#e2d6b8')): # bundles of papers tied with cord
    rg=m.rg;O=[];M=[];C=[]
    def bun(q):q.box(-.105,0,-.14,.105,.10,.14,(HANJI,'#ffffff'),.006,.3);q.box(-.112,.035,-.146,.112,.05,.146,(CLOTH,'#4a5a78'),.002,.4)
    for j in range(rows):
        x=x0+.12
        while x<x1-.1:
            for k in range(int(rg.integers(1,max(2,int(h/.105))+1))):O.append((x+rg.normal(0,.006),y+j*0+k*.104,z+rg.normal(0,.012)));M.append(rotm(rg.normal(0,.05)));C.append(lin(c[int(rg.integers(len(c)))])*rg.uniform(.85,1.05))
            x+=.235
    m.scatter(proto(bun,'pbundle'),np.array(M),np.array(O),tint=.05,cols=C)
def frack(m,x,z,y,w=1.8,h=1.9,n=5,a=0): # rack filled with bundles
    m.push(x,y,z,a);f=(FINE,'#7a4a2c')
    for sx in(1,-1):[m.box(sx*(w/2-.02)-.025,0,sz*.18-.025,sx*(w/2-.02)+.025,h,sz*.18+.025,f,.003,.8) for sz in(1,-1)]
    for i in range(n):
        yy=.10+(h-.2)*i/n;m.box(-w/2,yy,-.2,w/2,yy+.025,.2,f,.004,.5,ax=0)
        if not m.lod:files(m,-w/2+.05,w/2-.05,.0,yy+.025,h=(h-.2)/n-.05)
    m.box(-w/2,h-.03,-.2,w/2,h,.2,f,.004,.5,ax=0);m.solid(-w/2,-.2,w/2,.2,-.2,h);m.pop()
CL=lambda s,i:PC if s=='F' else V_
def ra(lod):return rng(lod,900,CL,back=(0,1,2),steps=((1,1.2),)) # closed stores
def rb(lod): # store standing open: grain, cloth, cash
    def g(m,X,Z,b):sacks(m,X[1]+.5,Z[0]+.5,b,2,3,4);Go.shelf(m,X[2]-.55,X[2]-.1,Z[0]+.2,Z[0]+2.6,(b+.7,b+1.3),b,b+1.6) if 0 else None;sacks(m,X[1]+.5,Z[0]+2.0,b,1,2,2);Go.chest(m,X[2]-.5,.3,-.3,b,.7,.42,.42);Go.chest(m,X[2]-.5,1.0,-.2,b,.62,.36,.36);Go.basket(m,X[1]+.55,1.35,.24,.3,b,(FINE,'#d8c088'))
    return rng(lod,901,lambda s,i:(OP if i==1 else PC) if s=='F' else V_,g,back=(0,1,2),steps=((1,1.4),))
def rc(lod): # clerks: two heated rooms with writing tables, one room open
    X=np.linspace(-3.6,3.6,4)
    def g(m,X,Z,b):
        k=b+.013;mats(m,[(X[0]+1.1,.2),(X[1]+.9,.3),(X[1]+1.7,-.6)],k);Go.desk(m,X[1]+.85,-.55,0,k);Go.desk(m,X[1]+1.75,.55,PI,k);frack(m,X[1]+1.2,Z[0]+.36,k,1.9,1.75,5);sdesk(m,X[0]+1.1,-.5,k);Hs.lampstand(m,X[0]+.4,-1.3,k);Hs.quilt(m,X[0]+1.8,k,-1.45,0,['#7a8aa0','#c8b890'],w=.8);Hs.lampstand(m,X[1]+.3,1.2,k)
        table(m,X[2]+1.2,Z[0]+.55,b,1.7,.55,.75,'#7a5236');files(m,X[2]+.5,X[2]+1.9,Z[0]+.55,b+.75,h=.34);Go.jar(m,X[2]+.5,1.2,.55,b)
    return rng(lod,902,lambda s,i:(D_ if i==0 else DO if i==1 else OP) if s=='F' else(W_ if i==1 and 0 else V_),g,rooms=((X[0],X[2],-2.1,2.1),),inner=(('x',X[2],-2.1,2.1,0),),back=(0,1),maru=(0,1),steps=((2,1.3),))
def rd(lod): # stable
    def g(m,X,Z,b):
        for i in range(3):
            c=(X[i]+X[i+1])/2;m.box(X[i]+.18,b+.55,Z[0]+.15,X[i+1]-.18,b+.62,Z[0]+.72,W1,.01,.6,ax=0);[m.box(X[i]+.18,b+.62,z-.03,X[i+1]-.18,b+.95,z+.03,W1,.01,.6,ax=0) for z in(Z[0]+.18,Z[0]+.70)];[m.box(x-.05,b,Z[0]+.60,x+.05,b+.9,Z[0]+.74,W1,.01) for x in(X[i]+.25,X[i+1]-.25)];m.box(X[i]+.2,b+.62,Z[0]+.2,X[i+1]-.2,b+.80,Z[0]+.68,(MAT,'#bfa75c'),.03,.3)
            if i:m.tube([[X[i],b+1.0,Z[0]+.8],[X[i],b+1.02,1.9]],.05,W1,8);m.tube([[X[i],b+.55,Z[0]+.8],[X[i],b+.56,1.9]],.045,W1,8)
            m.tube([[X[i]+.15,b+1.05,2.05],[X[i+1]-.35,b+1.03,2.05]],.045,W1,8) if i!=1 else None
        m.box(X[0]+.1,b+.0,-1.2,X[3]-.1,b+.045,1.9,(MAT,'#b39a58'),.02,.4,ax=0)
        for s in(0,1):m.lathe([(0,.0),(.20,.0),(.25,.32),(.27,.33),(.23,.30),(0,.24)],(PLANK,'#9a7650'),16,X[1+s]-.4,b,2.0)
        m.solid(X[0],Z[0],X[3],Z[0]+.75,b-1,b+1);m.solid(X[0],1.95,X[1],2.15,b-1,b+1.1);m.solid(X[2],1.95,X[3],2.15,b-1,b+1.1)
    return rng(lod,903,lambda s,i:None if s=='F' else V_,g,back=(0,1,2))
def re_(lod): # kitchen where tea and meals were made for the office
    def g(m,X,Z,b):
        stove(m,X[1]+.2,Z[0]+.85,b,m.rg);[Go.jar(m,X[2]+.55+i*.62,Z[0]+.55,.75-.08*i,b) for i in range(3)];table(m,X[2]+1.2,.5,b,1.5,.7,.72,'#7a5236');Go.basket(m,X[2]+.8,.5,.2,.18,b+.72,(GLAZE,'#8fa858'));[m.lathe([(0,.02),(.06,.025),(.085,.07),(.09,.07),(.06,.0),(0,0)],(GLAZE,'#dfe4da'),14,X[2]+1.35+q*.2,b+.72,.55-.1*q) for q in(0,1,2)];Hs.firewood(m,X[0]+.3,Z[0]+2.2,1.0,.8,PI/2) if 0 else None
        for i in range(12):m.push(X[0]+.45+(i%4)*.02,b+.09+.13*(i//4),.3+.28*(i%4),0);m.tube([[-.33,0,0],[.33,0,0]],.055,(BEAM,'#a08868'),7);m.pop()
    return rng(lod,904,lambda s,i:(OP if i==1 else BR_) if s=='F' else(V_ if i!=1 else V_),g,back=(0,2),steps=((1,1.4),))
def rg_(lod): # range with the passage of the inner gate in the middle
    def g(m,X,Z,b):
        fill(m,(X[1]+.10,X[2]-.10),(b,b+2.26),'plank',m.rg,z=0,open_=1)
        for x in(X[1],X[2]):m.box(x-.05,b,Z[0]+.1,x+.05,b+2.3,Z[1]-.1,(LIME,'#e6dcc6'),.004,.7);m.solid(x-.1,Z[0],x+.1,Z[1],b-1,b+3)
        if m.lod:return
        Hs.lampstand(m,X[0]+.5,-.9,b+.013);mats(m,[(X[0]+1.2,.2)],b+.013)
    X=np.linspace(-3.6,3.6,4);m=rng(lod,905,lambda s,i:None if i==1 else(D_ if s=='F' else V_),g,rooms=((X[0],X[1],-2.1,2.1),),back=(0,2),maru=(0,2),steps=((1,1.9),),hc=2.75);b=.46
    m.push(0,0,0,PI);m.box(-.95,-.4,2.55,.95,b*.52,2.97,(GRAN,GR),.02,.7,ax=0);m.floor(-.95,2.45,.95,2.97,b*.52);m.pop();return m
def rh(lod):return rng(lod,906,lambda s,i:(PC if i==0 else BR_) if s=='F' else V_,n=2,back=(0,1),steps=((0,1.2),))
def rf(lod): # end of a range: gable wall, end posts, the tiles running out over it. The range lies toward -x
    m=Mesh(907,lod);rg=m.rg;d=4.2;b=.46;yc=b+.02+2.62;pf=d/2+.45;m.push(0,0,0,PI/2) # local z -> outward
    st2(m,-pf,pf,b-.24,b,.45,rg,big=True) if not lod else m.box(-pf,-1.6,0,pf,b,.45,(GRAN,GR),0,3)
    if not lod:st2(m,-pf,pf,-.10,b-.24,.42,rg);m.box(-pf,-1.6,0,pf,-.10,.42,(GRAN,'#b9b0a4'),0,.9,ax=0,skip='y+')
    for s in(1,-1):column(m,s*d/2,0,b+.02,yc,.142,base=True,head=1);m.solid(s*d/2-.15,-.15,s*d/2+.15,.15,-1,yc)
    fill(m,(-d/2+.11,d/2-.11),(b+.02,yc-.36),'wall',rg,z=.02);artbox(m,-d/2+.1,yc-.36,-.09,d/2-.1,yc,.11,'beam2');m.pop();m.floor(-.4,-pf,.45,pf,b)
    e=.62;L=e+.0;yax=None
    # same height of the outer purlin as pav gives a range
    S=sides(np.array([-1.,1.]),np.array([-d/2,d/2]),2.,d);t=Mesh(1,1);yax=yc+.28;m.push(L/2,0,0);A=L/2
    r=gable(m,L-.0,d,yax,.70,0,(0,1),slope=.60,p=.31);m.pop()
    z=np.linspace(-d/2,d/2,11);B=d/2+.70;top=r.S(np.full(11,0.),z,np.abs(z)/B)[:,1]-.20;m.push(.02,0,0,PI/2);m.poly([(-d/2,yc-.02),(d/2,yc-.02)]+[(a,max(yc+.02,q)) for a,q in zip(z[::-1],top[::-1])],.12,(LIME,'#e9e0cc'),0)
    if not lod:m.box(-.06,yc,.05,.06,float(top.max())-.05,.12,(PAINT,GRN),.008);m.box(-1.2,yc+.42,.05,1.2,yc+.53,.12,(PAINT,GRN),.008,.8,ax=0)
    m.pop()
    for s in(1,-1):m.tube([[-.1,yax,s*d/2],[e-.08,yax,s*d/2]],.11,(PAINT,GRN),10)
    return m
# ---- gates
def gta(lod): # the high gate to the street, after the excavated footing of the Inspector-General's gate: one bay of 5.12 m, three deep of 2.38
    w,dd=5.12,7.14;Z=np.linspace(-dd/2,dd/2,4);yb=.50;hc=4.05
    def g(m,X,Z,b):
        fill(m,(X[0]+.17,X[1]-.17),(b,b+3.35),'plank',m.rg,z=Z[2],open_=1);beamx(m,X[0]+.15,X[1]-.15,b+3.75,Z[2],.40,.26,'beam')
        for z in Z[1:3]:column(m,X[0],z,b,b+hc+.5,.215);column(m,X[1],z,b,b+hc+.5,.215);beamx(m,X[0],X[1],b+hc+.48,z,.44,.32,'beam')
        n=int(4.6/.17)
        if not lod: # arrows over the lintel
            for i in range(n):x=-2.3+(i+.5)*4.6/n;m.box(x-.02,b+3.76,Z[2]-.02,x+.02,b+4.5,Z[2]+.02,(PAINT,REDD),.004,.8)
        for s in(1,-1): # stones for mounting inside the passage are left out; drums hold the leaves
            m.box(s*2.36-.16,b-.05,Z[2]-.32,s*2.36+.16,b+.20,Z[2]+.32,(GRAN,'#ded5c8'),.03,.4)
    m=pav(lod,910,[-w/2,w/2],Z,.42,yb,hc,.20,lambda s,i:None if s in'FB' else V_,'gab',.85,1.35,boards=[],steps=(('F',0,4.4),('B',0,4.4)),ceil=False,furn=g);return m
def nam(key): # name board of an office, hung under the eaves of its gate
    def f(lod):m=Mesh(911,lod);board_(m,key,.60,4.72,4.02,.22);[m.box(s*.62-.03,4.98,3.55,s*.62+.03,5.04,4.0,IRON,.004) for s in(1,-1)];return m
    return f
# ---- halls
X10=bay(5,17.0,1.06)
def dna(lod): # great hall of a ministry: ten bays of floor, open hall in the middle, a heated room at each end, a veranda in front
    X=X10;Z=np.array([-4.1,-1.1,2.1,3.9]);h=lambda i:i in(1,2,3)
    f=lambda s,i:None if s=='F' else (dict(D_) if h(i) and i!=2 else D_ if i==2 else V_) if s=='B' else (None if i==(0 if s=='R' else 2) else W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.55,y,['ink%d'%(i%4) for i in range(8)],.46,1.65);Na.seat(m,0,Z[0]+1.3,y,0,'#7a2c2c','#b89a54',1.8,.9);sdesk(m,0,Z[0]+2.05,y,PI);[Na.candle(m,s*1.45,Z[0]+1.35,y,1.1) for s in(1,-1)]
        mats(m,[(s*2.6,z) for s in(1,-1) for z in(-2.0,-.8,.4)],y);[sdesk(m,s*3.9,z,y,-s*PI/2) for s in(1,-1) for z in(-1.4,)]
        for s in(1,-1):q=(X[0]+X[1])/2*(-s);mats(m,[(q,.2)],k);sdesk(m,q,-.6,k);Hs.lampstand(m,q+.9,-1.6,k);Hs.quilt(m,q-.2,k,-3.55,0,['#7a8aa0','#c8b890'] if s>0 else ['#8a6a50','#d0c4a8'],w=.9)
    b=1.18;m=pav(lod,920,X,Z,.78,b,3.0,.18,f,'hip',1.15,1.45,hr=2.6,lift=.40,figs=0,big=.85,cl=[(x,Z[2]) for x in X[1:-1]]+[(x,Z[1]) for x in(X[1],X[-2])],rooms=((X[0],X[1],Z[0],Z[2]),(X[-2],X[-1],Z[0],Z[2])),
     inner=(('z',Z[2],X[0],X[1],0),('z',Z[2],X[-2],X[-1],0),('x',X[1],Z[0],Z[1],0),('x',X[1],Z[1],Z[2],0),('x',X[-2],Z[0],Z[1],0),('x',X[-2],Z[1],Z[2],0)),boards=[(X[1]+.06,Z[0]+.08,X[-2]-.06,Z[-1]-.08),(X[0]+.08,Z[2]+.06,X[1]-.06,Z[-1]-.08),(X[-2]+.06,Z[2]+.06,X[-1]-.08,Z[-1]-.08)],steps=(('F',0,3.0),('F',X[0]+1.7,1.7),('F',X[-1]-1.7,1.7)),furn=g)
    if not lod: # beams over the open hall
        for x in X[1:-1]:beamz(m,Z[0]+.15,Z[2]-.1,b+2.80,x,.40,.28,'beam')
    return m
X12=np.array([-9.6,-8.1,-5.4,-2.7,0,2.7,5.4,8.1,9.6])
def dnb(lod): # hall of twelve bays with a veranda on all four sides, as recorded for the Board of Taxation in 1788
    X=X12;Z=np.array([-4.5,-3.0,0,3.0,4.5]);P=[X[1],X[3],X[5],X[7]];b=1.18
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,-2.35,y,['ink%d'%(i%4) for i in range(8)],.46,1.65);Na.seat(m,0,-1.6,y,0,'#7a2c2c','#b89a54',1.8,.9);sdesk(m,0,-.85,y,PI);[Na.candle(m,s*1.45,-1.5,y,1.1) for s in(1,-1)];mats(m,[(s*1.7,z) for s in(1,-1) for z in(.4,1.5)],y)
        for s in(1,-1):q=s*5.4;mats(m,[(q-1.3,.4),(q+1.3,.4)],k);sdesk(m,q,-.6,k);bookrack(m,q-1.2,-2.7,k,0,1.6,1.5);Hs.lampstand(m,q+.7,-1.6,k);Hs.quilt(m,q+1.6,k,-2.6,0,['#7a8aa0','#c8b890'],w=.9)
    I=[('z',z,X[i],X[i+1],int(0)) for z in(-3.,3.) for i in(1,2,5,6)]+[('z',-3.,X[3],X[4],0),('z',-3.,X[4],X[5],0)]+[('x',x,a,c,0) for x in P for a,c in((-3.,0),(0,3.))]
    m=pav(lod,921,X,Z,.78,b,3.05,.18,lambda s,i:None,'hip',1.15,1.45,hr=2.75,lift=.42,figs=0,big=.9,cl=[(x,z) for x in X[1:-1] for z in(-3.,3.)]+[(x,0.) for x in P],rooms=((X[1],X[3],-3.,3.),(X[5],X[7],-3.,3.)),inner=I,
     boards=[(X[0]+.08,3.06,X[-1]-.08,4.42),(X[0]+.08,-4.42,X[-1]-.08,-3.06),(X[0]+.08,-3.0,X[1]-.06,3.0),(X[7]+.06,-3.,X[-1]-.08,3.),(X[3]+.06,-2.94,X[5]-.06,3.0)],steps=(('F',0,3.0),('F',-6.75,1.8),('F',6.75,1.8),('B',0,1.8)),furn=g)
    if not lod:[beamz(m,-2.9,2.9,b+2.85,x,.40,.28,'beam') for x in X[2:-2]]
    return m
XC=bay(5,13.4,1.05)
def nca(lod): # hall of the section chiefs: boards in the middle, rooms at the ends
    X=XC;f=lambda s,i:(DO if i==1 else D_ if i in(0,4) else None if i==2 else W_) if s=='F' else (W_ if i in(1,3) else D_ if i==2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;mats(m,[(X[0]+1.4,.2),(X[1]+1.9,.4)],k);sdesk(m,X[1]+1.0,-.5,k);Na.seat(m,X[1]+1.0,-1.25,k,0,'#3a4a5a','#8a7a54',1.2,.7);frack(m,X[0]+1.5,Z[0]+.36,k,2.0,1.7,5);Hs.lampstand(m,X[1]+.4,.9,k);sdesk(m,X[3]+1.2,-.6,k);bookrack(m,X[4]+1.3,Z[0]+.36,k,0,1.8,1.6);Hs.lampstand(m,X[3]+2.2,-1.2,k);Hs.quilt(m,X[4]+1.5,k,.9,PI/2,['#6a7a60','#d8c8a8'],w=.8)
        y=b+.006;mats(m,[((X[2]+X[3])/2+s*.6,.3) for s in(1,-1)],y);Go.desk(m,(X[2]+X[3])/2,-1.1,0,y)
    return pav(lod,922,X,[-2.4,2.4],.48,.84,2.6,.15,f,'gab',.95,1.2,rooms=((X[0],X[2],-2.4,2.4),(X[3],X[5],-2.4,2.4)),inner=(('x',X[2],-2.4,2.4,0),('x',X[3],-2.4,2.4,0)),boards=[(X[2]+.06,-2.32,X[3]-.06,2.32)],steps=(('F',0,2.2),('F',X[0]+1.4,1.5)),ceil=False,furn=g)
def ncb(lod): # duty rooms and quarters, closed
    X=bay(4,10.4);f=lambda s,i:(D_ if i in(0,3) else DO if i==1 else W_) if s=='F' else(W_ if i==2 else V_) if s=='B' else V_
    def g(m,X,Z,b):k=b+.013;mats(m,[(X[1]+1.3,.3)],k);sdesk(m,X[1]+1.3,-.6,k);Hs.quilt(m,X[2]+.8,k,-1.4,0,['#7a8aa0','#c8b890'],w=.8);Hs.lampstand(m,X[1]+.5,-1.2,k)
    return pav(lod,923,X,[-2.0,2.0],.40,.74,2.45,.14,f,'gab',.85,1.1,rooms=((X[0],X[4],-2.0,2.0),),boards=[],steps=(('F',X[1]+1.3,2.0),),ceil=False,furn=g)
# what lay about in each great hall. Same frame as dna (or dnb), lit inside it
B_=1.18+.006;ZB=-4.1
def fur(seed,f):
    def k(lod):m=Mesh(seed,0);f(m,B_);return m
    return k
def f_ij(m,y): # Personnel: files of every official, slips with candidates' names
    for x in(-4.0,4.0):frack(m,x,ZB+.36,y,1.7,1.95,6)
    table(m,3.3,.9,y,1.5,.7,.32,'#6a3420');files(m,2.7,3.9,.9,y+.32,h=.14)
    for i in range(14):m.box(-3.9+i*.12,y+.02,.5,-3.82+i*.12,y+.024,1.25,(HANJI,'#f2ead4'),.001,.5);[m.box(-3.875+i*.12,y+.0242,.58+j*.09,-3.845+i*.12,y+.0248,.64+j*.09,(GLAZE,'#241e18'),0,1) for j in range(3)]
def f_hj(m,y): # Taxation (hall of twelve bays): scales, silver, cloth, ledgers
    table(m,1.75,2.1,y,1.3,.6,.62,'#6a3420');z=2.1;h=y+.62;m.tube([[1.75,h,z],[1.75,h+.62,z]],.014,IRON,7);m.tube([[1.40,h+.60,z],[2.10,h+.60,z]],.009,IRON,6)
    for s in(1,-1):m.lathe([(0,.0),(.09,.012),(.11,.03),(.105,.03),(0,.012)],(BRONZE,'#b89a58'),18,1.75+s*.34,h+.16,z);[m.tube([[1.75+s*.34,h+.60,z],[1.75+s*.34+.09*math.cos(a),h+.19,z+.09*math.sin(a)]],.002,(CLOTH,'#4a3a2c'),3) for a in(0,2.1,4.2)]
    for i in range(9):m.box(-2.0+(i%3)*.13,y+.20+.045*(i//3),1.9,-1.9+(i%3)*.13,y+.242+.045*(i//3),1.96,(GLAZE,'#c4c8cb'),.012,.2)
    m.box(-2.15,y,1.7,-1.5,y+.20,2.2,(FINE,'#6a4028'),.01);Go.chest(m,-1.7,1.0,.1,y,.72,.42,.42);[Go.stacks(m,-2.2,-1.0,-2.4+j*.0,y,['#e8e0cc','#ddd2b8','#cfc4a8'],hi=(5,8)) for j in range(1)];files(m,.9,2.4,-2.45,y,h=.44)
def f_yj(m,y): # Rites: vessels, examination papers in rolls
    table(m,-3.9,ZB+.55,y,1.9,.75,.72,'#5a1a12');J.vessels(m,-4.8,-3.0,ZB+.22,ZB+.88,y+.72);table(m,3.9,ZB+.55,y,1.9,.75,.72,'#5a1a12')
    O=np.array([(3.12+(i%14)*.115+(i//14%2)*.055,y+.755+.062*(i//14),ZB+.55) for i in range(40)]);m.scatter(proto(Go.prollf,'proll'),np.array([rotm(m.rg.normal(0,.03)) for _ in O]),O,tint=.10,cols=[lin('#e9dfc4')]*40)
    mats(m,[(3.6,.9)],y);files(m,3.2,4.1,.9,y+.02,h=.2)
def f_bj(m,y): # War: weapons in racks, map of the country, registers of soldiers
    Gb.rack(m,-4.1,ZB+.5,y);Gb.rack(m,4.1,ZB+.5,y,0,7);table(m,3.4,1.0,y,1.6,.9,.32,'#6a3420');m.push(3.4,y+.324,1.0,0,-PI/2);m.sign('map',1.0,.78);m.pop();files(m,-4.4,-3.2,1.0,y,h=.32)
    J.drum(m,-3.9,.0,y,.42,'#8a2a20',.6)
def f_hy(m,y): # Justice: law books and case files
    bookrack(m,-4.0,ZB+.36,y,0,1.7,1.9,5);frack(m,4.0,ZB+.36,y,1.7,1.95,6);table(m,3.3,.9,y,1.5,.7,.32,'#6a3420');files(m,2.7,3.9,.9,y+.32,h=.24);files(m,-4.4,-2.9,1.1,y,h=.44)
def f_gj(m,y): # Works: a bracket model, rules, tiles, drawings
    table(m,-3.7,.9,y,1.6,.8,.32,'#6a3420');m.push(-3.7,y+.32,.9,.3);[m.box(-w/2,h,-.05,w/2,h+.06,.05,(FINE,'#c8a070'),.006) for w,h in((.22,.0),(.5,.10),(.22,.20),(.62,.30))];[m.box(-.05,h,-d_/2,.05,h+.06,d_/2,(FINE,'#b88f60'),.006) for d_,h in((.4,.05),(.55,.25))];m.pop()
    table(m,3.7,.9,y,1.6,.8,.32,'#6a3420');[m.box(3.1,y+.325,.62+i*.12,4.3-.2*i,y+.34,.66+i*.12,(FINE,'#a87a48'),.002) for i in range(3)];m.box(3.4,y+.32,1.02,4.2,y+.324,1.26,(HANJI,'#efe6cc'),.001)
    for i in range(10):m.push(-4.6+.0*i,y+.06+.045*i,ZB+.5);m.box(-.16,-.012,-.2,.16,.012,.2,(CLAY,'#7a7c80'),.01,.4);m.pop()
    frack(m,4.0,ZB+.36,y,1.7,1.7,5);[Go.jar(m,-4.0+i*.42,ZB+.5,.40+.06*i,y,(GLAZE,'#dfe6e2')) for i in range(3)]
def f_hs(m,y): # City Hall: household registers, remade every third year
    for x in(-4.05,4.05):frack(m,x,ZB+.36,y,1.75,2.15,7)
    for i,(x,z) in enumerate(((-4.2,1.1),(-3.6,1.2),(3.5,1.1),(4.2,1.0),(4.2,.4))):[files(m,x-.24,x+.24,z,y+k*.0,h=.62) for k in(0,)]
def f_sh(m,y): # Inspectorate: papers of accusation, nothing for show
    frack(m,-4.05,ZB+.36,y,1.7,1.7,5);bookrack(m,4.05,ZB+.36,y,0,1.7,1.7);table(m,3.3,.9,y,1.4,.6,.32,'#6a3420');files(m,2.8,3.8,.9,y+.32,h=.12)
def f_gr(m,y): # Club of Elders: staffs, wine, cushions
    table(m,0,1.0,y,1.5,.8,.30,'#5a1a12');[m.lathe([(0,.0),(.05,.0),(.075,.06),(.07,.13),(.025,.18),(.022,.24),(.03,.25),(0,.25)],(GLAZE,'#e6ecea'),18,x,y+.30,1.0) for x in(-.4,.45)];[m.lathe([(0,.02),(.03,.025),(.042,.05),(.045,.05),(.03,.0),(0,0)],(GLAZE,'#e6ecea'),12,-.15+i*.16,y+.30,.85+.1*(i%2)) for i in range(3)]
    for i,(x,z) in enumerate(((-1.5,1.0),(1.5,1.0),(-.9,2.0),(.9,2.0))):Go.cushion(m,x,z,['#6b2f36','#34506a','#5a6a3a','#7a5a2a'][i],.36,.09) if 0 else m.box(x-.36,y,z-.36,x+.36,y+.07,z+.36,(CLOTH,['#6b2f36','#34506a','#5a6a3a','#7a5a2a'][i]),.03,.2)
    for s in(-1,1):m.box(s*4.1-.5,y,ZB+.3,s*4.1+.5,y+.9,ZB+.36,W2,.01);[m.tube([[s*4.1-.4+i*.2,y+.02,ZB+.55],[s*4.1-.4+i*.2,y+1.25,ZB+.40]],.014,(FINE,'#8a6038'),6) for i in range(5)]
def f_jc(m,y): # the ministers without portfolio had little to do: a go board, tea
    m.box(-.24,y+.10,.90,.24,y+.27,1.36,(FINE,'#c89a5c'),.012,.3);[m.box(-.2+i*.0222-.0008,y+.2705,.93,-.2+i*.0222+.0008,y+.2712,1.33,(GLAZE,'#2a2018'),0,1) for i in range(19)];[m.box(-.2,y+.2705,.93+i*.0222-.0008,.2,y+.2712,.93+i*.0222+.0008,(GLAZE,'#2a2018'),0,1) for i in range(19)]
    def st(q):q.lathe([(0,.0),(.0095,.003),(0,.007)],(GLAZE,'#ffffff'),8)
    O=np.array([(-.2+.0222*int(i),y+.2712,.93+.0222*int(j)) for i,j in m.rg.integers(2,17,(46,2))]);m.scatter(proto(st,'gost'),np.tile(np.eye(3),(46,1,1)),O,tint=.02,cols=[lin('#e8e6de') if i%2 else lin('#1a1a1c') for i in range(46)])
    for s in(-1,1):m.box(s*.62-.30,y,.85,s*.62+.30,y+.06,1.45,(CLOTH,'#4a5a48'),.025,.2);m.lathe([(0,.0),(.09,.0),(.11,.07),(.115,.075),(.09,.02),(0,.02)],(FINE,'#6a4028'),16,s*.33,y,1.55)
    for x in(-4.0,4.0):bookrack(m,x,ZB+.36,y,0,1.6,1.4,3)
# ---- garden pavilion with its foot in the pond, T-shaped as the record of the Board of Taxation says
def dji(lod):
    wet=lambda x,z:z>1.9;m=pav(lod,930,[-3.6,-1.35,1.35,3.6],[-1.3,1.3],.36,.78,2.45,.13,lambda s,i:{'F':['rail',None,'rail'],'B':['rail',None,'rail'],'L':['rail'],'R':['rail']}[s][i],'hip',.7,1.1,hr=1.55,lift=.36,figs=0,big=.65,steps=(('B',0,1.5),),furn=lambda m,X,Z,b:(mats(m,[(-2.4,0),(2.4,0)],b+.006),None))
    m.push(0,0,2.95,-PI/2);pav(lod,931,[-1.65,1.65],[-1.35,1.35],.0,.78,2.45,.13,lambda s,i:None if s=='L' else 'rail','gab',.0,1.0,steps=(),ground=False,wet=lambda x,z:x>0,furn=lambda m,X,Z,b:(mats(m,[(.5,0)],b+.006),table(m,.5,.75,b+.006,.7,.4,.26,'#5a1a12')),m=m);m.pop();return m
def pdq(lod):return Hu.pond(lod,932,Hu.rect(13.,12.),lot=70)
def ysg(lod): # Yeongsugak in the Club of Elders (1719): the royal album lies here
    X=bay(3,7.8);f=lambda s,i:None if s=='F' else V_ if s=='B' else(None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        y=b+.006;table(m,0,Z[0]+.8,y,1.8,.7,.78,LACR);m.box(-.5,y+.78,Z[0]+.55,.5,y+1.10,Z[0]+1.05,(FINE,'#7a1f16'),.012);m.box(-.53,y+1.10,Z[0]+.52,.53,y+1.17,Z[0]+1.08,(FINE,'#7a1f16'),.012);m.box(-.06,y+.98,Z[0]+1.05,.06,y+1.13,Z[0]+1.062,(BRONZE,'#c8a24e'),.003);Na.pscreen(m,0,Z[0]+.25,y,['ju%d'%(1+i%4) for i in range(6)],.42,1.8)
        blind(m,X[1]+.15,X[2]-.15,b+.6,b+2.5,Z[1]-.12,True);[Na.candle(m,s*1.1,Z[0]+.9,y,1.1) for s in(1,-1)]
    return pav(lod,935,X,[-2.7,1.3,2.7],.62,.92,2.75,.16,f,'gab',.95,1.25,sign='s:靈壽閣',sh=.46,cl=[(x,1.3) for x in X[1:-1]],inner=(('z',1.3,X[0],X[1],0),('z',1.3,X[1],X[2],1),('z',1.3,X[2],X[3],0)),steps=(('F',0,2.4),),furn=g)
# ---- things in the courts and in the street
def plt(lod): # flat stones laid as a path from gate to hall, eight metres
    m=Mesh(940,lod);rg=m.rg;z=-4.
    while z<3.9:
        d=rg.uniform(.55,.9);w=rg.uniform(1.5,1.9);k=2 if rg.random()<.6 else 1;x=-w/2
        for i in range(k):
            e=w/k;P=[(x+.02,z+.03),(x+e-.03,z+rg.uniform(.01,.06)),(x+e-.02,z+d-.05),(x+rg.uniform(.01,.05),z+d-.04)];slab(m,np.array(P),.045+rg.normal(0,.006),rg,(GRAN,lin(OLD)*rg.uniform(.85,1.1))[1],th=.12) if 0 else m.box(x+.02,-.12,z+.02,x+e-.02,.045+rg.normal(0,.006),z+d-.03,(GRAN,lin(OLD)*rg.uniform(.85,1.1)),.02,.6);x+=e
        z+=d
    m.floor(-.9,-4,.9,4,.045);return m
def drn(lod): # stone-lined drain along the front of the offices, ten metres
    m=Mesh(941,lod);rg=m.rg
    for s in(1,-1):
        if lod:m.box(-5,-.5,s*.40-.13,5,.15,s*.40+.13,(GRAN,'#c8c0b2'),0,3)
        else:
            x=-5.
            while x<5-.01:
                l=rg.uniform(.6,1.25);e=x+l
                if 5-e<.35:e=5
                m.box(x+.008,-.55,s*.40-.13+rg.normal(0,.01),e-.008,.15+rg.normal(0,.010),s*.40+.13,(GRAN,lin('#d2cabc')*rg.uniform(.82,1.08)),.02,.5,ax=0);x=e
    m.quad([-5,.012,.28],[5,.012,.28],[5,.012,-.28],[-5,.012,-.28],(EARTH2,'#241f1a'),seg=1 if not lod else 5);m.solid(-5,-.27,5,.27,-1,.0) if 0 else None;return m
def brs(lod): # slab bridge over the drain before a gate
    m=Mesh(942,lod);rg=m.rg
    for i in range(7):x=-2.6+i*.745;m.box(x+.01,.14,-.85,x+.735,.27+rg.normal(0,.006),.85,(GRAN,lin('#d6cec0')*rg.uniform(.88,1.05)),.03,.5)
    m.floor(-2.65,-.88,2.65,.88,.27);return m
def hit(lod): # mounting stone and tethering posts
    m=Mesh(943,lod);g=(GRAN,'#cfc6b8');m.box(-.55,-.3,-.35,.55,.42,.35,g,.04,.4);m.box(-1.0,-.3,-.35,-.55,.21,.35,g,.04,.4);m.floor(-.55,-.35,.55,.35,.42);m.floor(-1.,-.35,-.55,.35,.21)
    for x in(1.6,3.4,5.2):m.tube([[x,-.4,0],[x+.02,.6,.01],[x,1.25,0]],[.085,.075,.065],(PLANK,'#7a6248'),9);m.solid(x-.08,-.08,x+.08,.08,-1,1.25);m.lathe([(.075,.95),(.09,.97),(.075,.99)],IRON,12,x,0,0)
    m.tube([[1.6,1.05,0],[3.4,1.03,0],[5.2,1.05,0]],.035,(PLANK,'#8a7050'),7);return m
def ntb(lod): # roofed notice board with a posted order in Chinese and Korean
    m=Mesh(944,lod);w=(PLANK,'#7a5c40')
    for s in(1,-1):m.box(s*1.05-.07,-.5,-.07,s*1.05+.07,2.35,.07,w,.012,.6);m.solid(s*1.05-.08,-.08,s*1.05+.08,.08,-1,2.3)
    m.box(-1.0,.85,-.03,1.0,2.05,.03,(PLANK,'#a08860'),.006,.5,ax=0);m.box(-1.1,2.08,-.05,1.1,2.18,.05,w,.01,.6,ax=0);m.box(-1.1,.76,-.05,1.1,.85,.05,w,.01,.6,ax=0)
    m.push(-.42,1.46,.034);m.sign('edict',.80,1.02) if 1 else None;m.pop();m.push(.50,1.48,.034);m.sign('letter',.62,.86);m.pop()
    for s in(1,-1):m.push(0,2.34,0,0,s*.55);m.box(-1.45,-.02,0 if s>0 else -.55,1.45,.02,.55 if s>0 else 0,(PLANK,'#6a5038'),.006,.5,ax=0);m.pop()
    m.solid(-1.05,-.1,1.05,.1,-1,2.3);return m
def scr(lod): # writer of petitions under a cloth awning
    m=Mesh(945,lod);rg=m.rg;P=[(-1.3,.95),(1.3,.95),(1.3,-.9),(-1.3,-.9)];[m.tube([[x*1.04,-.2,z*1.04],[x,y,z]],[.03,.024],(PLANK,'#8a7050'),7) for (x,z),y in zip(P,(1.95,1.95,2.25,2.25))]
    n=13 if not lod else 5;u=np.linspace(0,1,n);X,V=np.meshgrid(u,u,indexing='ij');Y=2.26-.32*V-.2*np.sin(X*PI)*np.sin(V*PI);G=np.stack([-1.38+2.76*X,Y,-.95+1.98*V],-1);U=np.stack([X*2.8,V*2],-1)/.45;m.grid(G,U,(CLOTH,'#cfc4a8'));Q=G.copy();Q[...,1]-=.005;m.grid(Q,U,(CLOTH,'#cfc4a8'),N=np.tile([0,-1.,0],(n,n,1)))
    m.box(-1.15,.0,-.75,1.15,.02,.75,(MAT,'#c9b478'),.004,.6,ax=0)
    if lod:return m
    sdesk(m,-.1,.02,.02,PI);O=np.array([(.75+(i%4)*.075+(i//4%2)*.03,.055+.06*(i//4),-.35) for i in range(10)]);m.scatter(proto(Go.prollf,'proll'),np.array([rotm(rg.normal(0,.05)) for _ in O]),O,tint=.1,cols=[lin('#e9dfc4')]*10);m.push(.0,.02,.52);m.box(.35,0,-.12,.72,.004,.14,(HANJI,'#f2ead4'),.001);[m.box(.39+k*.04,.0042,-.09,.40+k*.04,.0048,.08,(GLAZE,'#241e18'),0,1) for k in range(7)];m.pop();m.solid(-.7,-.3,1.1,.3,-.1,.4);return m
def chh(lod): # a minister's one-wheeled chair on its rests, and an open litter
    m=Mesh(946,lod);r=.48;w=(FINE,'#7a2c1c');a=np.linspace(0,2*PI,33 if not lod else 13)
    m.push(0,0,0);m.tube(np.c_[0*a,r+np.sin(a)*(r-.03),np.cos(a)*(r-.03)],.036,W2,8,cap=False);m.tube(np.c_[0*a,r+np.sin(a)*(r+.004),np.cos(a)*(r+.004)],.018,IRON,6,cap=False);[m.tube([[0,r,0],[0,r+math.sin(k*PI/4)*(r-.04),math.cos(k*PI/4)*(r-.04)]],.016,W2,6) for k in range(8)];m.tube([[-.30,r,0],[.30,r,0]],.03,IRON,8);m.lathe([(0,-.07),(.07,-.07),(.07,.07),(0,.07)],W2,12,0,r,0) if 0 else None
    for s in(1,-1):m.tube([[s*.30,r+.03,-1.7],[s*.30,r+.05,0],[s*.30,r+.02,1.9]],[.026,.034,.024],w,8);m.box(s*.27-.03,r+.05,-.22,s*.27+.03,r+1.02,-.16,w,.008);m.box(s*.27-.03,r+.05,.18,s*.27+.03,r+1.02,.24,w,.008);[m.tube([[s*.30,r+.02,z],[s*.34,0,z*1.04]],.024,w,7) for z in(-1.45,1.5)]
    y=r+1.02;m.box(-.36,y,-.32,.36,y+.05,.34,w,.01);m.box(-.31,y+.05,-.28,.31,y+.10,.30,(CLOTH,'#c8944a'),.03,.2);[m.box(s*.33-.022,y+.05,-.30,s*.33+.022,y+.36,.20,w,.008) for s in(1,-1)];m.box(-.34,y+.05,-.32,.34,y+.62,-.27,w,.012);m.box(-.28,y+.10,-.268,.28,y+.55,-.255,(CLOTH,'#7a2c2c'),.004);m.box(-.26,y-.42,.42,.26,y-.38,.66,w,.008);[m.tube([[s*.24,y-.40,.62],[s*.30,y,.30]],.014,w,6) for s in(1,-1)];m.solid(-.4,-1.7,.4,1.9,-.2,1.6);m.pop()
    m.push(1.75,0,.1);[m.tube([[s*.36,.34,-1.55],[s*.36,.34,1.55]],.030,w,8) for s in(1,-1)];m.box(-.38,.36,-.36,.38,.42,.38,w,.01);m.box(-.33,.42,-.32,.33,.47,.34,(CLOTH,'#34506a'),.02,.2);[m.box(s*.35-.02,.42,-.34,s*.35+.02,.70,.22,w,.008) for s in(1,-1)];m.box(-.36,.42,-.36,.36,.96,-.32,w,.012);[m.box(x*.33-.03,0,z*.31-.03,x*.33+.03,.36,z*.31+.03,w,.008) for x in(1,-1) for z in(1,-1)];m.solid(-.4,-1.5,.4,1.5,-.2,.9);m.pop();return m
def jst(lod): # one of the two judgement stones in the front court of the Board of Justice
    m=Mesh(947,lod);Hu.rock(m,m.rg,0,-.35,0,.62,1.95,.42,(GRAN,'#b4ac9c'),7,.12,22 if not lod else 9);m.box(-.95,-.3,-.75,.95,.12,.75,(GRAN,'#cfc6b8'),.03,.5);m.solid(-.9,-.7,.9,.7,-.4,1.5);return m
def jal(lod): # Board of Justice: neck boards and staves on a rack, the bench
    m=Mesh(948,lod);k=(PLANK,'#8a6c4a')
    for s in(1,-1):m.box(s*1.3-.05,-.3,-.05,s*1.3+.05,1.65,.05,k,.01);m.beam([s*1.3,1.0,-.04],[s*1.3,0,-.55],.07,.07,k)
    m.box(-1.4,1.55,-.05,1.4,1.65,.05,k,.01,.6,ax=0);m.box(-1.4,.50,-.05,1.4,.58,.05,k,.01,.6,ax=0)
    for i in range(3):m.push(-.95+i*.42,.03,.16,0,-.11);m.poly([(-.15,0),(.15,0),(.19,1.62),(-.19,1.62)],.045,(PLANK,'#a5895f'),.006);m.box(-.075,1.22,-.026,.075,1.37,.026,(STONE,'#1a1612'),0,1);m.pop()
    for i in range(5):m.tube([[.42+i*.15,.02,.22],[.42+i*.15,1.72,.04]],[.020,.028],(PLANK,'#94754e'),6)
    m.push(.2,0,1.75);m.box(-1.0,.42,-.24,1.0,.49,.24,k,.012,.5,ax=0);[m.box(x-.04,0,z-.04,x+.04,.42,z+.04,k,.01) for x in(-.85,.85) for z in(-.18,.18)];m.box(-.9,.2,-.02,.9,.26,.02,k,.006);m.solid(-1.,-.25,1.,.25,-.2,.5);m.pop();m.solid(-1.4,-.5,1.4,.3,-.2,1.7);return m
def arm(lod): # arms put out in the court of the Board of War, a drum, the ministry's banner
    m=Mesh(949,lod);Gb.rack(m,-1.9,0,0);Gb.rack(m,0,0,0,0,7);J.drum(m,2.2,0,0,.55);m.tube([[3.7,-.4,0],[3.7,4.6,0]],[.045,.028],(FINE,'#8a3a24'),8);n=9;u=np.linspace(0,1,n);X,V=np.meshgrid(u,u,indexing='ij');G=np.stack([3.74+1.15*X,4.45-1.35*V-.10*X,.13*np.sin(X*5+V*1.5)*X],-1);m.grid(G,np.stack([X,V],-1)*2,(CLOTH,'#b0402c'));Q=G.copy();Q[...,2]-=.006;m.grid(Q,np.stack([X,V],-1)*2,(CLOTH,'#b0402c'),flip=True);return m
def loads(lod): # tribute cloth and grain being taken in at the Board of Taxation
    m=Mesh(950,0);sacks(m,-1.6,-.4,.0,3,3,3);m.box(.9,.0,-.7,2.5,.10,.6,(PLANK,'#8a7050'),.01,.6,ax=0);Go.stacks(m,1.0,2.4,-.35,.10,['#e8e0cc','#ddd2b8','#d2c6a6','#e4dcc6'],hi=(6,10));Go.stacks(m,1.0,2.4,.1,.10,['#e8e0cc','#ddd2b8'],hi=(4,8));Go.basket(m,3.0,.1,.28,.34,0,(FINE,'#d8c088'));m.solid(.9,-.7,2.5,.6,-.2,.8);return m
def tim(lod): # yard of the Board of Works: squared timber, tiles, a mast crane left out
    m=Mesh(951,lod);rg=m.rg;c=(BEAM,'#f0e6d2')
    for j in range(3):
        for i in range(5-j):m.box(-2.6+rg.normal(0,.08),.14+j*.30,-.85+i*.34+j*.17,2.6+rg.normal(0,.08),.42+j*.30,-.56+i*.34+j*.17,c,.012,.5,ax=0)
    [m.box(x-.09,0,-1.0,x+.09,.14,.9,(BEAM,'#a08a6a'),.01) for x in(-1.8,0,1.8)];m.solid(-2.6,-.9,2.6,.9,-.2,1.1)
    def tl(q):t=np.linspace(-.5,.5,6);q.grid(np.stack([np.stack([np.sin(t)*.17/.48*1.0,.05-.05*np.cos(t*2.2),np.full(6,z)],-1) for z in(-.17,.17)],1),np.stack(np.meshgrid(t,[0,1.],indexing='ij'),-1),(CLAY,'#ffffff'));q.grid(np.stack([np.stack([np.sin(t)*.17/.48*1.0,.038-.05*np.cos(t*2.2),np.full(6,z)],-1) for z in(-.17,.17)],1),np.stack(np.meshgrid(t,[0,1.],indexing='ij'),-1),(CLAY,'#ffffff'),flip=True)
    if not lod:O=np.array([(3.4+(i%4)*.42,.02+.028*(i//4),-.4+.0*i) for i in range(72)]);m.scatter(proto(tl,'roughtile'),np.array([rotm(rg.normal(0,.03)) for _ in O]),O,tint=.1,cols=[lin('#75787c')]*72)
    else:m.box(3.2,0,-.6,4.9,.5,-.2,(CLAY,'#75787c'),0,2)
    m.solid(3.2,-.65,4.9,-.15,-.2,.6);return m
OFF=dict(ui='議政府',ij='吏曹',hs='漢城府',ho='戶曹',gr='耆老所',ye='禮曹',jc='中樞府',sh='司憲府',bj='兵曹',hj='刑曹',gj='工曹')
KIND=dict(**{k:slim(f) for k,f in dict(ra=ra,rb=rb,rc=rc,rd=rd,re=re_,rg=rg_,rh=rh,rf=rf,gta=gta,ogg=lambda l:og(l,952,2.5,2.6,.13,None,None,.15,1.4,ov=.55)).items()},dna=dna,dnb=dnb,nca=nca,ncb=ncb,dji=dji,pdq=pdq,ysg=ysg,plt=plt,drn=drn,brs=brs,hit=hit,ntb=ntb,scr=scr,chh=chh,jst=jst,jal=jal,arm=arm,ldg=loads,tim=tim,
 wla=lambda l:wlf(l,10.),wlb=lambda l:wlf(l,5.),wel=J.well,jar=Na.jang,
 **{'f'+k:fur(960+i,f) for i,(k,f) in enumerate(dict(ij=f_ij,ho=f_hj,ye=f_yj,bj=f_bj,hj=f_hy,gj=f_gj,hs=f_hs,sh=f_sh,gr=f_gr,jc=f_jc).items())},**{'n'+k:nam('s:'+v) for k,v in OFF.items()})
RAW={'pdq','plt','drn','brs','hit','jst','wel'}|{'f'+k for k in OFF};KP=tuple(J.KEEP)+Gb.KP+('bale','pbundle','proll','gost','roughtile')
BARE={'ra','rb','rc','rd','re','rg','rh','rf','ogg'} # timber left without paint
def bare(c): # also the grey-green frames of doors
    k=(c[:,3]==PAINT)&(c[:,1]>c[:,0]*1.06);wood(c);c[k,:3]=np.array(lin('#8a6e52'))*.95;return c
def dull(c): # plain ground colours, put on once and left to the weather
    k=c[:,3]==PAINT;c[k,:3]=c[k,:3]*.80+np.array(lin('#7a5a40'))*.14;return c
def build(kind='ra',lod=0):
    m=KIND[kind](lod)
    if kind in RAW:return m
    plain(m)
    for c in m.c+[q[1][3] for q in m.inst if q[0] not in KP]:(bare if kind in BARE else dull)(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_u',(p,n,u,c,t),M,o,cc)
    return m
