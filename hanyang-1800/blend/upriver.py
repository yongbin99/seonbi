# The Han River between Seobinggo and Dumopo about 1800: the ferry and garrison Hangangjin, the villa Cheoniljeong, the ruin of the royal pavilion Jecheonjeong, the pavilion Apgujeong on the south bank. build(kind, lod). Front of every model is +z.
# Recorded: Apgujeong as Jeong Seon painted it in 1741 (a large hall with a hipped and gabled roof and a railing, on high terraces of stone on top of a cliff, pines about it) and Kim Seok-sin after him (rocks, a pleasure boat with an awning on poles); Cheoniljeong as it stood in the 19th century: a plan like the letter L, its raised floor on tall square posts of stone before a terrace. That ten boats of the state served the ferry in 1800 and that soldiers of the garrison looked at travellers' papers.
# Guessed: all measures and the furniture, the shape of the rocks, gate and guard shed of the garrison. What was left of Jecheonjeong in 1800 is not known: accounts of it end after it burned in 1624; the bare terrace with its base stones is our guess.
from namgyo import *
import namgyo as Nm,gang as Gn,utdae as Ut,bukbu as Bu,jaha as Jh,huwon as Hu,gyeongbok as Gb,market as Mk,goods as Go,house as Hs,jongmyo as J
from utdae import rocks,sign,bottle
n_=Ut.n_;RK2=(GRAN,'#b9b2a4')
def mat_(m,x,z,y,w=.9,d=.9,c='#c8b47e'):Mk.matg(m,x-w/2,x+w/2,z-d/2,z+d/2,y,c)
def cups(m,x,z,y,n=3):
    if not m.lod:[m.lathe([(0,.0),(.022,.0),(.038,.030),(.034,.030),(0,.012)],(GLAZE,'#e4e8e4'),12,x+.10*math.cos(i*2.1),y,z+.10*math.sin(i*2.1)) for i in range(n)]
def feast(m,x,z,y,a=0):Hs.soban(m,x,z,y,a);bottle(m,x+.36,z+.05,y)
def hang(m,t,y,z,h):m.push(0,y,z,0,.16);sign(m,t,0,0,0,h);m.pop()
# ---- Apgujeong
def apj(lod): # the hall on its two terraces: a room in the middle of the back, floors with a railing on all sides
    X=[-6.0,-3.6,-1.2,1.2,3.6,6.0];Z=[-3.6,-1.2,1.2,3.6];m=Mesh(3301,lod);rg=m.rg
    t0=1.5;tier(m,-10.2,10.2,-7.2,8.4,t0,0,rg,cap=.22);slabs(m,-9.8,-6.8,9.8,8.0,t0,rg,.8,holes=((-6.4,-4,6.4,4),),col='#a09a8c');m.push(0,0,8.4);stairs(m,2.6,t0,0,rg,n=8,cheek=True);m.pop();m.push(-10.2,0,-3.,-PI/2);stairs(m,1.8,t0,0,rg,n=8,cheek=True);m.pop()
    def st(s,i):
        if s=='F':return None if i==2 else 'rail'
        if s=='B':return dict(style='win') if i in(1,2,3) else 'rail'
        return None if s=='L' and i==0 else 'rail'
    def furn(m,X,Z,b):
        y=b+.012
        for(x,z) in((-4.4,1.9),(-4.4,.6),(-5.1,1.25),(4.5,2.0),(4.5,.5)):mat_(m,x,z,y)
        feast(m,-3.9,1.25,y);feast(m,3.8,1.3,y,.3);Go.cushion(m,4.5,2.0,'#8a8a80') if not m.lod else 0
    b=.95
    m.push(0,t0,0);pav(lod,3301,X,Z,.55,b,2.85,.16,st,'hip',out=1.0,ov=1.35,lift=.5,figs=0,hr=2.9,steps=(('F',0,1.8),('L',-2.4,1.2)),rooms=((-3.6,3.6,-3.6,-1.2),),inner=(('x',-3.6,3.6,-1.2),) if 0 else (),furn=furn,m=m)
    hang(m,'狎鷗亭',b+2.85+.10,3.6+.26,.46)
    # the heated room at the back, its doors toward the river
    yt=b+2.85-.36
    for x in(-3.6,-1.2,1.2,3.6):Pk.column(m,x,-1.2,b,b+2.85,.14,base=False,head=1);m.solid(x-.14,-1.34,x+.14,-1.06,-1,b+2.8)
    Pk.beamx(m,-6.0,6.0,b+2.85-.18,-1.2,.34,.16,'beam')
    for i,(x0,x1) in enumerate(((-3.6,-1.2),(-1.2,1.2),(1.2,3.6))):Pk.fill(m,(x0+.13,x1-.13),(b,yt),rg=rg,z=-1.2,tr=.40,style='door',nl=4,kind='diag',low=.5,open_=.95 if i==1 else 0)
    for x,a in((-3.6,-PI/2),(3.6,PI/2)):m.push(x,0,-2.4,a);Pk.fill(m,(-1.07,1.07),(b,yt),rg=rg,z=0,tr=.40,style='wall');m.pop()
    m.pop();return m
# ---- the cliff: three pieces of rock, y=0 is the foot at the water
def block(m,x,y,z,r,h,d,seed,c=RK2,n=26,k=15): # boulder with flat faces: a sphere cut by planes, a little rough
    g=np.random.default_rng(seed);N=g.normal(size=(k,3));N[:,1]*=.75;N/=np.linalg.norm(N,axis=1,keepdims=True);D=g.uniform(.66,1.,k);n=n_(m,n,9);th=np.linspace(0,2*PI,n*2+1);ph=np.linspace(-PI/2,PI/2,n+1)
    V=np.stack([np.cos(ph)[None]*np.sin(th)[:,None],np.sin(ph)[None]+0*th[:,None],np.cos(ph)[None]*np.cos(th)[:,None]],-1);q=V@N.T;R=np.where(q>.05,D/np.maximum(q,.05),9).min(-1).clip(0,1.18);w=g.normal(size=(5,3))*3.1;R=R*(1+sum(.011*np.sin(V@a*2.3+i) for i,a in enumerate(w)));P=V*R[...,None]*np.array([r,h/2,d])+np.array([x,y+h/2,z])
    m.grid(P,np.stack([th[:,None]*r+0*ph,ph[None]*h/2+0*th[:,None]],-1)/1.9,c,flip=False)
def small(U,S_,L,H,seed): # smaller plates on large blocks: height only
    g=np.random.default_rng(seed+9);K=int(L*H/2.2);C=np.c_[g.uniform(-L/2-1,L/2+1,K),g.uniform(-1,H,K)];V=g.normal(0,1,(K,3));o=np.zeros(U.shape)
    for a in range(0,U.shape[0],24):
        x=U[a:a+24,:,None]-C[:,0];y=S_[a:a+24,:,None]-C[:,1];q=(x/.8)**2+(y/1.7)**2;i=q.argmin(-1)[...,None];J=np.take_along_axis;u,v,d=J(x,i,-1)[...,0],J(y,i,-1)[...,0],J(q,i,-1)[...,0];i=i[...,0];o[a:a+24]=V[i,0]*.17+V[i,1]*.12*u+V[i,2]*.05*v-.05*d
    return o
def stain(m,n,k,green): # colour of the last n corners: dark joints, lichen
    c=m.c[-1];assert len(c)==n,(len(c),n);k=np.asarray(k).reshape(-1,1);g=np.clip(np.asarray(green).reshape(-1,1),0,1);c[:,:3]=c[:,:3]*k*(1-g*np.array([.20,.10,.30]))
def crag(lod,seed,L,H,top=5.,lean=.30,foot=(),flat=None,big_=1.): # face of a cliff: blocks between upright and level joints; runs back into the hill at its top and its ends
    m=Mesh(seed,lod);g=np.random.default_rng(seed);nu=n_(m,int(L/.34),int(L/1.9));nv=n_(m,int((H+top)/.34),int((H+top)/1.9));u=np.linspace(-L/2,L/2,nu+1);s=np.linspace(0,H+top,nv+1);U,S_=np.meshgrid(u,s,indexing='ij');e=np.abs(2*U/L)
    hp=H*(1-.55*e**3)*(1+(.07*np.sin(U*.55+seed)+.05*np.sin(U*1.3+2*seed))/big_);up=np.minimum(S_/H,1);y=up*hp-.8;back=np.maximum(0,S_-H)
    z=-lean*y-7.5*e**3.2-back*1.0;y=y-.10*back**1.25
    W=U+.22*S_*math.sin(seed);K=int(L*H/5.2/big_**2);C=np.c_[g.uniform(-L/2-2,L/2+2,K),g.uniform(-1,H+top,K)];T=g.normal(0,1,(K,3));dx=(W[...,None]-C[:,0])/1.25/big_;dy=(S_[...,None]-C[:,1])/2.5/big_;d=dx*dx+dy*dy;i=d.argmin(-1);d1=np.sqrt(np.take_along_axis(d,i[...,None],-1)[...,0]);d[np.arange(d.shape[0])[:,None],np.arange(d.shape[1])[None],i]=1e9;d2=np.sqrt(d.min(-1))
    f=T[i,0]*.52+T[i,1]*.20/big_*(W-C[i,0])+T[i,2]*.13/big_*(S_-C[i,1]);crack=np.clip(1-(d2-d1)/(.13 if big_==1 else .24),0,1)**1.5;big=.9*np.sin(W*.42+seed)+.6*np.sin(W*.9-S_*.2);k=np.clip(1-back/2.5,.25,1);fl=0 if flat is None else np.clip(2.2-2*np.maximum(np.abs(U-flat[0])/flat[2],np.abs(y-flat[1])/flat[3]),0,1)*(back<.01);hi=.05*np.sin(U*7+S_*5) if big_==1 else small(U,S_,L,H+top,seed);z=z+(f*.95-crack*.42+big+hi)*k*(1-fl)+fl*.5;y=y+T[i,2]*.10*k*(1-fl)
    if big_!=1 and not m.lod: # round off the edges of the blocks a little
        for _ in range(2):z[1:-1]=(z[:-2]+2*z[1:-1]+z[2:])/4;z[:,1:-1]=(z[:,:-2]+2*z[:,1:-1]+z[:,2:])/4;y[1:-1]=(y[:-2]+2*y[1:-1]+y[2:])/4
    # big_: size of the blocks; flat: middle and half size of a smooth place for letters
    P=np.stack([U,y,z],-1);m.grid(P,np.stack([U,S_],-1)/2.0,RK2);big_!=1 and stain(m,P.shape[0]*P.shape[1],(1-.55*crack)*(1+.10*T[i,0]*.5)*(1-.10*np.sin(U*1.7+2*np.sin(S_*.3))**4)*(.80+.20*np.clip(y/3,0,1)),.5+.5*np.sin(U*.8+S_*.35+2*np.sin(U*.27)));[block(m,*q) for q in foot]
    for j in range(6): # steps of the face, for walking and for the hand
        x0,x1=-L/2+L*j/6,-L/2+L*(j+1)/6;q=(U>=x0)&(U<=x1)
        for a in(0,.5):r=q&(y>=H*a-1);m.solid(x0,float(z[q].min())-1,x1,float(np.percentile(z[r],70)) if r.any() else -3,-3,float(y[q&(back<1)].max())*(1 if a else .5))
    return m
def cla(lod):return crag(lod,3311,31.,17.,foot=((-9,-.9,2.2,2.4,3.4,1.8,401),(-3.6,-.7,3.4,1.5,2.0,1.3,402),(3.4,-.9,2.6,2.8,3.0,2.0,403),(9.4,-.8,1.8,1.9,2.6,1.6,404),(6.6,-.6,4.4,1.0,1.3,.9,405),(-12.6,-.8,.4,1.8,2.9,1.5,406)))
def clb(lod):return crag(lod,3312,23.,11.,4.,.36,foot=((-6,-.8,2.2,1.9,2.6,1.5,411),(2.6,-.8,2.9,2.2,2.3,1.7,412),(7.6,-.7,1.1,1.5,2.0,1.3,413),(-1.6,-.5,3.9,.9,1.2,.8,414)))
def clc(lod): # blocks in the sand
    m=Mesh(3313,lod);[block(m,*q) for q in((-1.8,-.7,0,2.2,3.0,1.7,421),(1.5,-.6,.7,1.5,2.2,1.3,422),(.9,-.4,-1.5,1.1,1.5,1.0,423),(3.6,-.3,-.2,.8,1.1,.7,424))];m.solid(-3.6,-1.4,2.8,1.6,-2,1.4);return m
# ---- Cheoniljeong: the floor in front stands free on stone posts
def cij(lod):
    H=1.9;m=Mesh(3321,lod);rg=m.rg;X=[-4.8,-2.4,0,2.4,4.8];Z=[-2.4,0,2.4];b=.62;hc=2.55;r=.13
    tier(m,-6.0,6.0,-3.6,3.3,H,0,rg,skip='b',cap=.22);slabs(m,-5.7,-3.6,5.7,3.0,H,rg,.6,holes=((-4.6,-2.2,4.6,2.2),),col='#a09a8c')
    for i in range(5):m.box(-7.1,-.1+.0*i,-3.3+i*.36+.0,-6.0,H*(1-i/5.)-.0,-3.3+(i+1)*.36+.02,(GRAN,'#b9b1a4'),.02 if not m.lod else 0,.7) # steps at the side
    [m.floor(-7.1,-3.3+i*.36,-6.0,-3.3+(i+1)*.36+.05,H*(1-i/5.)) for i in range(5)];m.floor(-6.0,-3.6,6.0,3.3,H)
    def st(s,i):
        if s=='F':return dict(style='door',nl=4,kind='diag',low=.5,open_=.95 if i==1 else 0) if i<2 else None if i==3 else 'rail'
        if s=='B':return dict(style='win') if i<2 else 'lift'
        if s=='L':return dict(style='wall')
        return 'rail'
    def furn(m,X,Z,b):
        y=b+.012;k=dict(z0=0);sdesk=Bu.sdesk
        sdesk(m,-3.4,-.9,y,0);Hs.lampstand(m,-1.0,-1.6,y);mat_(m,1.2,-1.2,y,1.,1.9);feast(m,1.9,-.5,y)
    m.push(0,H,0);pav(lod,3321,X,Z,.02,b,hc,r,st,'hip',out=.5,ov=1.2,figs=0,lift=.42,hr=2.1,steps=(),rooms=((-4.8,0,-2.4,2.4),),furn=furn,ground=False,m=m)
    m.push(0,0,0);Pk.fill(m,(-2.2,2.2),(b,b+hc-.36),rg=rg,z=0,tr=.4,style='wall') if 0 else None;m.pop()
    m.push(0,0,0,PI/2);Pk.fill(m,(-2.27,-.1),(b,b+hc-.36),rg=rg,z=0,tr=.40,style='door',nl=2,low=.5,open_=.9);Pk.fill(m,(.1,2.27),(b,b+hc-.36),rg=rg,z=0,tr=.40,style='door',nl=2,low=.5);m.pop();m.pop()
    # the raised floor: two bays deep, before the two bays at the right
    x0,x1=.0,4.8;zz=(4.9,7.4);yb=H+b;yc=yb+hc;G=(GRAN,'#cfc6b6')
    for x in(x0,(x0+x1)/2,x1):
        for z in(3.55,)+zz:
            m.box(x-.20,-1.5,z-.20,x+.20,yb-.30,z+.20,G,.03 if not m.lod else 0,.7,ax=1);m.solid(x-.2,z-.2,x+.2,z+.2,-2,yb-.3)
            if z>4 and not(x==(x0+x1)/2 and z<7):Pk.column(m,x,z,yb-.02,yc,r,base=False,head=1);m.solid(x-r,z-r,x+r,z+r,yb-.2,yc)
    W=(WOOD,'#a58b66');y0=yb-.30
    for z in(3.55,)+zz:m.box(x0-.25,y0,z-.13,x1+.25,y0+.24,z+.13,W,.015 if not m.lod else 0,.7,ax=0)
    for x in(x0,(x0+x1)/2,x1):m.box(x-.12,y0+.02,2.4,x+.12,y0+.26,zz[1]+.25,W,.015 if not m.lod else 0,.7)
    n=18 if not m.lod else 1
    for i in range(n):a=2.45+(zz[1]+.12-2.45)*i/n;c=2.45+(zz[1]+.12-2.45)*(i+.97)/n;m.box(x0-.12,yb-.06,a,x1+.12,yb,c,(PLANK,rg.choice(['#a98c68','#9c805e','#b0946e'])),0,.8,ax=0)
    m.floor(x0-.1,2.3,x1+.1,zz[1]+.1,yb)
    nangan(m,(x0+.14,zz[1]),(x1-.14,zz[1]),yb,.52)
    for s,x in((1,x0),(1,x1)):
        m.push(x,0,(2.55+zz[1])/2,PI/2);L=(zz[1]-2.55)/2-.12;nangan(m,(-L,0),(L,0),yb,.52);m.pop()
    for x in(x0,x1):
        for a,c in((2.4+.13,zz[0]-.12),(zz[0]+.12,zz[1]-.12)):Pk.beamz(m,a,c,yc-.18,x,.32,.15,'beam')
    Pk.beamx(m,x0+.12,x1-.12,yc-.18,zz[1],.32,.15,'beam');Pk.beamx(m,x0+.12,x1-.12,yc-.18,zz[0],.30,.15,'beam2')
    L=zz[1]-.6;cx=(x0+x1)/2;m.push(cx,0,.6+L/2,-PI/2);yax=yc+.30;[m.tube([[-L/2+1.9,yax,z],[L/2+.5,yax,z]],.11,(WOOD,'#9a7f5c'),n_(m,12,6)) for z in(-2.4,2.4)];[m.box(-L/2+1.9,yc,z-.05,L/2+.2,yax-.08,z+.05,(WOOD,'#9a7f5c'),0,.6,ax=0) for z in(-2.4,2.4)];gable(m,L,4.8,yax,1.05,.65,(0,1),slope=.60);m.pop()
    hang(m,'天一亭',yc-.02,zz[1]+.20,.38);feast(m,3.3,6.1,yb+.01,.4);[mat_(m,x,z,yb+.01) for x,z in((1.5,6.2),(2.5,5.3),(3.9,5.2))];return m
# ---- Jecheonjeong: what may have been left
def jcr(lod):
    m=Mesh(3331,lod);rg=m.rg;h=1.0;tier(m,-8.2,8.2,-5.6,5.6,h,0,rg,cap=.2);soil=(EARTH,'#83905c')
    n=24 if not m.lod else 8;k=18 if not m.lod else 6;xs=np.linspace(-7.9,7.9,n);zs=np.linspace(-5.3,5.3,k);G=np.array([[[x,h-.02+.03*math.sin(x*1.7+z)+.02*math.sin(z*2.3),z] for x in xs] for z in zs]);m.grid(G,G[...,[0,2]]*.7,soil,flip=True);m.floor(-8.2,-5.6,8.2,5.6,h)
    for i,x in enumerate((-5.2,-2.6,0,2.6,5.2)):
        for j,z in enumerate((-3.0,-.2,2.8)):
            if (i,j) in((1,1),(3,0)):continue
            d=rg.uniform(-.05,.05,2);m.push(x+d[0],0,z+d[1],rg.normal(0,.08),rg.normal(0,.03),0);m.box(-.36,h-.3,-.36,.36,h+.14,.36,(GRAN,'#b6afa0'),.05 if not m.lod else 0,.7);m.lathe([(.26,h+.14),(.25,h+.20),(0,h+.20)],(GRAN,'#bdb6a8'),n_(m,20,8),0,0,0);m.pop();m.solid(x-.35,z-.35,x+.35,z+.35,-1,h+.22)
    m.push(0,0,5.6);stairs(m,2.6,h,0,rg,n=5,cheek=False);m.pop()
    for q in((-7.6,-3.5,5.8,7.2,8),(3.4,7.8,5.8,7.4,10),(-9.6,-8.4,-3,3,7)):Gb.heap(m,*q,h=.25,s=(.16,.42))
    if not m.lod:
        P=[(rg.uniform(-7.8,7.8),h,rg.uniform(-5.2,5.2)) for _ in range(150)]+[(rg.uniform(-8.6,8.6),0,s*rg.uniform(5.7,6.3)) for s in(1,-1) for _ in range(34)];Gb.weeds(m,P,(.7,1.7))
        for _ in range(60):x,z=rg.uniform(-7,7),rg.uniform(-5,5);m.push(x,h+.012,z,rg.uniform(0,6.3),rg.normal(0,.12));a=rg.uniform(.05,.14);m.box(-a,0,-a*.7,a,.022,a*.7,(CLAY,rg.choice(['#5e6064','#6b6c6e','#54565a'])),.004,.8);m.pop() # broken tiles
    return m
# ---- garrison
def hjg(lod): # gate of the garrison with its board
    m=pav(lod,3341,[-3.9,-1.35,1.35,3.9],[-1.3,1.3],t=.22,b=.24,hc=2.75,r=.15,st=lambda s,i:dict(style='wall') if s in'LR' or (s in 'FB' and i!=1) else None,roof_='gab',out=.55,ov=1.1,figs=0,boards=[],steps=())
    hang(m,'漢江鎭',.24+2.75+.08,1.3+.26,.42)
    for s in(1,-1): # the two leaves stand open
        m.push(s*1.2,.26,-.1,s*.08);m.box(-.035,0,-1.25,.035,2.15,0,(PLANK,'#7d6248'),.01,.8);[m.box(-.06,y,-1.2,.06,y+.10,-.05,(WOOD,'#5e4630'),.008,.6) for y in(.35,1.1,1.8)] if not m.lod else 0;m.pop()
    return m
def lgt(lod): # gate of the lower house at Apgujeong: one bay of plain wood under a gable, both leaves open
    m=pav(lod,3343,[-1.45,1.45],[-.95,.95],t=.16,b=.18,hc=2.55,r=.13,st=lambda s,i:dict(style='wall') if s in'LR' else None,roof_='gab',out=.40,ov=.85,figs=0,boards=[],steps=())
    for s in(1,-1):
        m.push(s*1.28,.19,-.1,s*.10);m.box(-.03,0,-1.15,.03,2.0,0,(PLANK,'#85694a'),.01,.8);[m.box(-.055,y,-1.1,.055,y+.09,-.05,(WOOD,'#5e4630'),.008,.6) for y in(.35,1.0,1.65)] if not m.lod else 0;m.pop()
    return m
def chk(lod): # the guards' shed by the road to the boats: where travellers show their papers
    m=Mesh(3342,lod);Gn.shed(m,4.6,2.8,2.35,1.15,True) ;y=.36
    m.box(-2.0,.0,-1.15,1.0,y,.55,(PLANK,'#9c8060'),.02 if not m.lod else 0,.8,ax=0);m.floor(-2.0,-1.15,1.0,.55,y);m.solid(-2.0,-1.15,1.0,.55,-1,y);mat_(m,-.5,-.35,y,2.6,1.3)
    if not m.lod:
        Bu.sdesk(m,-.35,.05,y,0);Gb.rack(m,1.62,-.95,0,0,6)
        for i in range(5):m.box(-1.75+i*.17,y,-.95,-1.62+i*.17,y+.03+.01*(i%2),-.72,(HANJI,'#e6dcc2'),.003,.5)
        [m.box(1.35,1.2+i*.22,-1.19,1.95,1.34+i*.22,-1.17,(FINE,'#c9b080'),.004,.6) for i in range(3)] # wooden tallies and notices
    return m
# ---- pleasure boat: an awning on poles, mats, a table with wine
PLH=Gn.Hull(9.4,(.92,1.35,.72),(.86,.70,.84),.30,3,.24,1.1,1.7)
def plb(lod):
    m=Mesh(3351,lod);H=PLH;y=.06;Gn.hull(m,H,y,beams=(.14,.86));Gn.oar(m,.5,H.top(0)+.07,-4.7,1,5.6,.3);hp=y+2.05;P=(WOOD,'#c6ac80')
    for z in(-2.3,0.,2.3):
        for s in(1,-1):x=min(1.18,H.hw(z,.35));m.tube([[s*x,y,z],[s*(x-.03),hp,z]],.030,P,7)
    for s in(1,-1):m.tube([[s*1.05,hp,-2.6],[s*1.05,hp,2.6]],.022,P,6)
    n=20 if not m.lod else 5;k=9 if not m.lod else 3;C=(CLOTH,'#d9d2bc')
    G=np.array([[[x*(1+.02*math.sin(z*3)),hp+.34*(1-(x/1.35)**2)-.03+.05*math.cos(z*PI/2.3)*(1-.4*abs(x)),z] for x in np.linspace(-1.35,1.35,k)] for z in np.linspace(-2.75,2.75,n)]);U=G[...,[0,2]]*.8;m.grid(G,U,C,flip=True);m.grid(G-np.array([0,.012,0]),U,C)
    for s in(1,-1):
        Q=np.array([[[s*1.35*(1+.02*math.sin(z*3)),hp-.03+.05*math.cos(z*PI/2.3)*.46-e,z] for e in(0,.24+.03*math.sin(z*5))] for z in np.linspace(-2.75,2.75,n)]);V=np.stack([Q[...,2],Q[...,1]],-1)*.8;m.grid(Q,V,(CLOTH,'#44566a'),flip=s>0);m.grid(Q-np.array([s*.01,0,0]),V,(CLOTH,'#44566a'),flip=s<0)
    Mk.matg(m,-.95,.95,-2.2,2.2,y+.005,'#cbb77f');feast(m,0,-.1,y+.03,.2);feast(m,.1,1.5,y+.03,-.3)
    if not m.lod:cups(m,-.35,.3,y+.03);Go.basket(m,.1,-3.1,.24,.26,y+.01)
    return m
KIND=dict(lgt=lgt,apj=apj,cla=cla,clb=clb,clc=clc,cij=cij,jcr=jcr,hjg=hjg,chk=chk,plb=plb)
OWN=set(KIND);SHR=set();RAW=OWN-{'apj','cij','hjg','lgt'};DULL=set();KEEP=Nm.KEEP
def build(kind='apj',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        if kind=='plb':
            seen=set()
            for c in m.c+[q[1][3] for q in m.inst]:
                if id(c) in seen:continue
                seen.add(id(c));c=np.asarray(c);k=c[:,3]==FINE;c[k,:3]*=(.95,1.32,1.85)
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
