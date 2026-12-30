# The ordinary houses of the city, as in early summer 1800: huts, thatched cottages, tiled houses, shops, a tavern, a gardener's yard. build(kind, lod).
# Every compound is one model, its gate toward +z, with the outlines that js/hall.js gives to the types 0 to 11.
# What stands on the open ground of the yard (walls, gates, jars, beds) carries a mark: colour layer + 64, or ^ after the name of a repeated part. The page lets it follow the slope; the houses stay level.
from bukchon import *
import bukchon as Bk,lib as Lb,shop as Sh,hashlib
from namdae import cho,thatch,mud,sgt,shoes,coil,matr,bench,bowls,heapb,LOG,LOGD,MUD,BD,RP,rows_,straw3,veg_,weather,lab
import gaecheon as Gc
from gyeongbok import crs
T_=(BEAM,'#c0ae98')
def slip(m,x0,x1,z,y0,y1,rg,col=None,rail=True): # a strip of clay beside a post is too narrow for stones
    if x1-x0>=.15:return mud(m,x0,x1,z,y0,y1,rg,col,rail)
    if x1-x0>=.02:m.box(x0,y0,z-.055,x1,y1,z+.055,(EARTHW,'#b6a68c'),0,1.)
Nd.mud=slip
def stone_(k): # what shows of a field stone in a clay wall: an uneven flat dome, one metre wide and high
    r=np.random.default_rng(40+k);n=8;a=np.arange(n)*2*PI/n+r.uniform(-.22,.22,n);ex=.62;ra=(np.abs(np.cos(a))**(2/ex)+np.abs(np.sin(a))**(2/ex))**(-ex/2)*.5*r.uniform(.86,1.04,n)
    R=[[(ra[i]*f*math.cos(a[i]),ra[i]*f*math.sin(a[i]),z) for i in range(n)] for f,z in((1.0,-.03),(.72,.052))]
    def f(q):
        G=np.array([[*x,x[0]] for x in R]);nn=np.cross(G[1:,1:]-G[:-1,1:],G[1:,1:]-G[1:,:-1]);q.grid(G,G[...,:2]*.42,(GRAN,'#ffffff'),cu=True);c=np.array([[0,0,.066],*R[1]]);q.add(c,np.tile([0,0,1.],(n+1,1)),c[:,:2]*.42,np.array([[0,i+1,(i+1)%n+1] for i in range(n)]),(GRAN,'#ffffff'))
    return proto(f,'fst%d'%k)
STC=['#a9a294','#958e81','#bab2a3','#8b8478','#a59a88','#9b9a93']
def stones(m,L,y0,y1,z,rg): # courses of field stones on both faces, clay between them
    Q=[[[],[],[]] for _ in range(3)]
    for s in(1,-1):
        y=y0
        while y<y1-.10:
            h=min(rg.uniform(.21,.31),y1-y);x=-L/2+rg.uniform(-.1,.02)
            while x<L/2-.05:
                w=min(rg.uniform(.23,.50),L/2+.02-x);hh=h*rg.uniform(.84,1.08)
                if w>.10 and x+w>-L/2+.06:k=int(rg.integers(3));Q[k][0].append((x+w/2,y+h/2+rg.normal(0,.012),s*z));Q[k][1].append((rotm(0) if s>0 else rotm(PI))@rotm(0,0,rg.normal(0,.10))@rotm(0,0,PI*int(rg.integers(2)))@np.diag([w*1.07-.012,hh*1.05-.01,rg.uniform(.7,1.2)]));Q[k][2].append(lin(STC[int(rg.integers(6))])*rg.uniform(.88,1.12))
                x+=w
            y+=h
    for k in range(3):
        if Q[k][0]:m.scatter(proto_[k],np.array(Q[k][1]),np.array(Q[k][0]),tint=.08,cols=Q[k][2])
proto_=[stone_(k) for k in range(3)]
def mwl(lod,L=5.): # wall of clay and field stones under a straw coping
    m=Mesh(1060+int(L*10),lod);rg=m.rg;h=1.62
    if lod:m.box(-L/2,-1.1,-.20,L/2,h,.20,(GRAN,'#a0988a'),0,1.2)
    else:
        m.box(-L/2,-1.1,-.18,L/2,h,.18,(EARTHW,'#8a9496'),0,.7);stones(m,L,-.35,h-.06,.18,rg)
    n=3 if lod else 9;x=np.linspace(-L/2-.02,L/2+.02,n);pr=[(-.42,h-.02),(-.44,h+.05),(-.25,h+.20),(0,h+.29),(.25,h+.20),(.44,h+.05),(.42,h-.02),(0,h+.0)];G=np.array([[[q,y+.012*math.sin(q*3+z*5),z] for z,y in pr] for q in x]);nn=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2]);m.grid(G,np.stack([G[...,0],G[...,2]],-1)/.5,(CLOTH,'#a08a5c'),flip=nn[1]<0)
    if not lod:
        O=[];M=[]
        for s in(1,-1):
            for q in np.arange(-L/2+.1,L/2,.30):O.append((q+rg.normal(0,.05),h+.255,s*.13));M.append(rotm((0 if s>0 else PI)+rg.normal(0,.12),.62)*rg.uniform(.85,1.05))
        rows_(m,straw3_,O,M,[lin('#a8905c')*rg.uniform(.8,1.25) for _ in O],.08);m.tube(np.c_[x,np.full(n,h+.315),0*x],.05,(MAT,'#a88c58'),7,sc=.5)
    m.solid(-L/2,-.22,L/2,.22,-1.5,h+.1);return m
straw3_=proto(straw3,'straw3')
def put(m,s,x=0,y=0,z=0,a=0,yard=0): # lay a finished model into the compound
    A=rotm(a);o=np.array([x,y,z],float)
    for i in range(len(s.p)):
        c=np.array(s.c[i],float);c[:,3]+=64*yard;m.p.append(s.p[i]@A.T+o);m.n.append(s.n[i]@A.T);m.u.append(s.u[i]);m.c.append(c);m.t.append(s.t[i]+m.k)
    m.k+=s.k
    for pn,ar,M,q,cc in s.inst:m.inst.append((pn+('^' if yard and not pn.endswith('^') else ''),tuple(np.array(v) for v in ar),np.einsum('ij,kjl->kil',A,M),q@A.T+o,cc))
    m.cy=getattr(m,'cy',set());sy=getattr(s,'cy',set())
    for i,(x0,z0,x1,z1,y0,y1) in enumerate(s.col):
        if yard or i in sy:m.cy.add(len(m.col))
        q=np.array([[u,0,v] for u in(x0,x1) for v in(z0,z1)])@A.T+o;m.col.append([*q.min(0)[[0,2]],*q.max(0)[[0,2]],y0+y-(.6 if yard else 0),y1+y+(.3 if yard else 0)])
    for r in s.fl:
        x0,z0,x1,z1,h=r[:5];q=np.array([[u,0,v] for u in(x0,x1) for v in(z0,z1)])@A.T+o;m.fl.append([*q.min(0)[[0,2]],*q.max(0)[[0,2]],h+y]+([1] if yard or len(r)>5 else []))
    for l in s.lamps:q=np.array(l[:3])@A.T+o;m.lamps.append([*q,l[3]])
    return m
def fresh(f,*a,**k): # repeated parts are painted in place by the finishing steps, so every model starts from unpainted ones
    keep=dict(Lb._PR);Lb._PR.clear()
    try:return f(*a,**k)
    finally:Lb._PR.clear();Lb._PR.update(keep)
def tiled(m): # bare wood, lime, grey ridges: paint was for palaces, temples and offices
    plain(m);W_=np.array(lin('#f1ecdf'))
    for c in m.c:
        k=(c[:,3]==LIME)&(np.abs(c[:,:3]/np.maximum(c[:,:1],1e-6)-W_/W_[0]).max(1)<.012);c[k,:3]=np.array(lin('#8f9092'));c[k,3]=CLAY
    seen=set()
    for c in m.c+[q[1][3] for q in m.inst if q[0] not in KEEP_]:
        if id(c) not in seen:seen.add(id(c));Yu.bare(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP_:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_u',(p,n,u,c,t),M,o,cc)
    return m
KEEP_=set(Bk.KEEP)|set(Gc.GOODS)|{'jipsin','wpeb','mstone','straw3','gtwig','hen','cog','vdl'}
def weathered(m):weather(m);return m
def H(lod,*a,**k):return weathered(fresh(cho,lod,*a,**k))
def B(kind,lod):return fresh(Bk.build,kind,lod)
def N_(kind,lod):return fresh(Nd.build,kind,lod)
def slimmed(f):return fresh(lambda:tiled(Yu.slim(f)(0)))
def TL(f,lod):return fresh(lambda:tiled(Yu.slim(f)(lod)))
# ---- things of the yard
def one(f,lod,seed=1):
    m=Mesh(seed,lod);f(m);return m
def jars(lod,n=5,w=2.0,seed=1): # jars of soy, bean paste and salt on a low bed of stones
    m=Mesh(1500+seed,lod);rg=m.rg;d=1.35;h=.22
    for a,L_,o in((0,w/2,d/2),(PI,w/2,d/2),(PI/2,d/2,w/2),(-PI/2,d/2,w/2)):
        m.push(0,0,0,a)
        if lod:m.box(-L_,-.7,o-.3,L_,h,o,(GRAN,'#8f8574'),0,2)
        else:crs(m,-L_,L_,.0,h,o,rg,None,.22,.45,.3,'#a49a88',.03);crs(m,-L_,L_,-.7,.0,o-.01,rg,None,.3,.6,.3,'#8f8574',.03)
        m.pop()
    m.quad([-w/2+.1,h-.02,d/2-.1],[w/2-.1,h-.02,d/2-.1],[w/2-.1,h-.02,-d/2+.1],[-w/2+.1,h-.02,-d/2+.1],(EARTH2,'#a8987c'),seg=.6)
    k=(n+1)//2
    for i in range(n):b=i<k;x=(-w/2+.36+(w-.72)*(i/(max(k-1,1)) if b else (i-k+.5)/max(n-k,1)));Na.jar_(m,x,-.28 if b else .32,[.82,.70,.76,.62][i%4] if b else [.42,.50,.38][i%3],h-.02)
    m.solid(-w/2,-d/2,w/2,d/2,-.5,.95);return m
def wood(lod,L_=1.6,h=.9):
    m=Mesh(1511,lod);Hs.firewood(m,0,0,L_,h) if not lod else m.box(-L_/2,-.1,-.28,L_/2,h,.28,(BEAM,'#8a7656'),0,1);[m.tube([[s*(L_/2+.06),-.4,0],[s*(L_/2+.06),h+.12,0]],.035,LOGD,6) for s in(1,-1)];m.solid(-L_/2-.1,-.3,L_/2+.1,.3,-.5,h);return m
def mats_(m,x0,x1,z0,z1,y0,y1): # hanging straw mat, as wall or door
    m.box(x0,y0,z0,x1,y1,z1,(MAT,'#b09a68'),.006 if not m.lod else 0,.35)
def priv(lod): # latrine: straw mats round four posts, a straw cap; ash heap and urine jar beside it
    m=Mesh(1512,lod);P=[(s*.62,q*.62) for s in(1,-1) for q in(1,-1)];[m.tube([[x,-.6,z],[x,1.75,z]],.045,LOG,7) for x,z in P]
    for a in(PI/2,PI,-PI/2):m.push(0,0,0,a);mats_(m,-.62,.62,.60,.64,.0,1.45);m.pop()
    mats_(m,-.05,.62,.60,.64,.12,1.5);m.box(-.6,-.02,-.6,.6,.10,.6,(EARTH2,'#8a7658'),0,.5);[m.box(-.5,.10,-.14+s*.24-.09,.5,.15,-.14+s*.24+.09,BD,.004) for s in(1,-1)];m.box(-.4,.101,-.2,.4,.103,-.08,(STONE,'#120f0c'),0,1)
    thatch(m,1.24,1.24,1.62,.62,.34,None,'#94825a',rope=False);Na.jar_(m,.98,.55,.52,-.12);m.lathe([(.55,0),(.38,.22),(.15,.40),(0,.44)],(EARTH2,'#a8a298'),12,-1.15,-.05,.35,wob=.12);m.solid(-.68,-.68,.68,.60,-.5,1.9);m.solid(.75,.3,1.2,.8,-.4,.6);return m
def pigsty(lod): # low sty of field stones with a lean-to of straw, one black pig
    m=Mesh(1513,lod);rg=m.rg;W=2.2;D_z=1.8
    for x0,z0,x1,z1 in((-W/2,-D_z/2,W/2,-D_z/2),(-W/2,-D_z/2,-W/2,D_z/2),(W/2,-D_z/2,W/2,D_z/2),(-W/2,D_z/2,.25,D_z/2)):
        L_=math.hypot(x1-x0,z1-z0);m.push((x0+x1)/2,0,(z0+z1)/2,0 if z0==z1 else PI/2)
        if lod:m.box(-L_/2,-.6,-.17,L_/2,.72,.17,(GRAN,'#8f8574'),0,2)
        else:
            for s in(0,PI):m.push(0,0,0,s);[crs(m,-L_/2,L_/2,y,y+.24,.17,rg,None,.2,.5,.2,rg.choice(['#a49a88','#958b7a','#b0a693']),.04) for y in(-.6,-.24,.0,.24,.48)];m.pop()
            m.box(-L_/2,.66,-.15,L_/2,.735,.15,(EARTHW,'#a08a6a'),.02,.4)
        m.solid(-L_/2,-.18,L_/2,.18,-.5,.9);m.pop()
    m.box(.25,.1,D_z/2-.04,W/2,.7,D_z/2+.02,(PLANK,'#80684a'),.005);m.solid(.25,D_z/2-.1,W/2,D_z/2+.1,-.5,.9);m.quad([-1,.02,.8],[1,.02,.8],[1,.02,-.8],[-1,.02,-.8],(EARTH2,'#5e4c38'),seg=.4)
    [m.tube([[x,.6,-.95],[x,1.35,-.95]],.04,LOG,6) for x in(-1.05,1.05)];[m.tube([[x,.6,.0],[x,1.10,.0]],.04,LOG,6) for x in(-1.05,1.05)];m.quad([-1.3,1.08,.25],[1.3,1.08,.25],[1.3,1.42,-1.2],[-1.3,1.42,-1.2],(CLOTH,'#94825a'),seg=.4);m.quad([1.3,1.02,.25],[-1.3,1.02,.25],[-1.3,1.36,-1.2],[1.3,1.36,-1.2],(CLOTH,'#7a6844'),seg=.6)
    if not lod:O=[(x+rg.normal(0,.05),1.12+.234*(.28-z),z) for z in(.18,-.2,-.6,-.98) for x in np.arange(-1.25,1.3,.24)];rows_(m,straw3_,O,[rotm(rg.normal(0,.14),.26) for _ in O],[lin('#a08c5e')*rg.uniform(.75,1.2) for _ in O],.08)
    m.push(-.35,.0,.38,1.2);c=(CLOTH,'#2c2826');t=np.linspace(0,1,9);q=(9 if not lod else 6);m.tube(np.c_[0*t,.30+.03*np.sin(t*3),-.38+.78*t],np.array([.02,.11,.165,.18,.18,.17,.135,.085,.055]),c,q+5);m.tube([[0,.27,.36],[0,.23,.52]],[.07,.045],c,q);[m.tube([[s*.09,.28,z],[s*.095,.0,z]],[.05,.028],c,q) for s in(1,-1) for z in(-.24,.24)];[m.poly([(-.05,0),(.05,0),(0,.10)],.01,c,0) for _ in(0,)] if 0 else None;[m.tube([[s*.05,.38,.24],[s*.09,.44,.32]],[.035,.008],c,5) for s in(1,-1)];m.tube([[0,.36,-.36],[.03,.32,-.46]],.008,c,4);m.pop();return m
def cogw(q):pass
def tgate(lod): # brushwood gate under a small straw roof
    m=sgt(lod);thatch(m,2.1,.5,2.02,.38,.34,.30,'#9c8a60',rope=False);m.tube([[-1.2,2.06,0],[1.2,2.06,0]],.06,LOG,7);return m
def draw(lod): # well with a square curb of stones, its bucket and rope
    m=Mesh(1514,lod);rg=m.rg
    for a in range(4):m.push(0,0,0,a*PI/2);m.box(-.62,-.3,.40,.62,.52,.58,(GRAN,'#a89e8e'),.03 if not lod else 0,.5,ax=0);m.quad([.40,-1.2,.40],[-.40,-1.2,.40],[-.40,.3,.40],[.40,.3,.40],(GRAN,'#6a6458'),seg=.8);m.pop()
    m.quad([-.4,-.3,.4],[.4,-.3,.4],[.4,-.3,-.4],[-.4,-.3,-.4],(GLAZE,'#141c1c'))
    if not lod:slabs(m,-1.2,-1.2,1.2,1.2,.05,rg,.6,holes=((-.5,-.5,.5,.5),))
    m.lathe([(0,.02),(.11,.02),(.15,.20),(.16,.20),(.12,0),(0,0)],(PLANK,'#9a7650'),14,.85,.06,.8);coil(m,1.15,.35,.05,.13,4) if not lod else 0;m.solid(-.62,-.62,.62,.62,-.5,.8);return m
def tcap(m,L_,h,ov=.34): # coping of tiles: a ridge of cover tiles over two short slopes
    pr=[(-ov,h-.02),(-ov-.01,h+.05),(-.05,h+.26),(.05,h+.26),(ov+.01,h+.05),(ov,h-.02)];x=np.linspace(-L_/2-.03,L_/2+.03,2 if m.lod else max(2,int(L_/1.2)));G=np.array([[[q,y,z] for z,y in pr] for q in x]);nn=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2]);f=nn[1]<0
    for i,j in((0,2),(1,3),(2,4),(3,5),(4,6)):m.grid(G[:,i:j],np.stack([G[:,i:j,0],G[:,i:j,2]*1.3],-1)/.9,(CLAY,'#8c8c8a'),flip=f)
    m.box(-L_/2,h-.10,-.20,L_/2,h-.0,.20,(EARTHW,'#a89a86'),0,1.)
    if m.lod:return
    def cov(q):n=6;t=np.linspace(0,PI,n);G=np.array([[[.055*math.cos(a),.055*math.sin(a),z] for a in t] for z in(0,.36)]);q.grid(G,G[...,[0,2]]*2,(CLAY,'#ffffff'),flip=True);q.add(np.r_[[[0,0,.36]],G[1]],np.tile([0,0,1.],(n+1,1)),np.zeros((n+1,2)),np.array([[0,i,i+1] for i in range(1,n)]),(CLAY,'#d0d0d0'))
    a=math.atan2(.21,ov-.05);O=[];M=[]
    for q in np.arange(-L_/2+.10,L_/2,.23):
        for s in(1,-1):O.append((q,h+.265,s*.04));M.append(rotm(0 if s>0 else PI,a))
    m.scatter(proto(cov,'cov'),np.array(M),np.array(O),tint=.14,cols=[lin('#8a8a8a')]*len(O));m.tube(np.c_[x,np.full(len(x),h+.30),0*x],.07,(CLAY,'#8a8a8a'),8)
def rwl(lod,L_,h=1.72,lime=0,seed=0): # wall of field stones in clay under tiles; the upper half plastered in richer houses
    m=Mesh(1520+seed,lod);rg=m.rg;c='#8c9698'
    if lod:m.box(-L_/2,-1.1,-.21,L_/2,h if not lime else .95,.21,(GRAN,'#a39c90'),0,1.2)
    else:
        m.box(-L_/2,-1.1,-.185,L_/2,h,.185,(EARTHW,c),0,.8);stones(m,L_,-.35,.95 if lime else h-.10,.185,rg)
    if lime:[m.box(-L_/2,.95,z-.012,L_/2,h-.08,z+.012,(LIME,'#ddd2bd'),0,1.,skip='x-x+') for z in(-.20,.20)];lod and m.box(-L_/2,.95,-.19,L_/2,h,.19,(LIME,'#ddd2bd'),0,2)
    tcap(m,L_,h);m.solid(-L_/2,-.24,L_/2,.24,-1.5,h+.2);return m
def tilegate(lod,h=2.30): # roofed gate between two walls, the plank leaves standing open
    m=Mesh(1530,lod);w=(BEAM,'#8a7054')
    for s in(1,-1):
        m.box(s*1.05-.1,-.05,-.1,s*1.05+.1,h,.1,w,.012 if not lod else 0,.6);m.box(s*1.05-.18,-.6,-.18,s*1.05+.18,.06,.18,(GRAN,'#b4a99a'),.02 if not lod else 0,.5);m.solid(s*1.05-.12,-.2,s*1.05+.12,.2,-.5,h);m.beam([s*1.05,h+.06,-.68],[s*1.05,h+.06,.68],.13,.15,w)
        m.push(s*.94,0,-.06,-s*1.82);a,b=(0,.90) if s<0 else(-.90,0);[m.box(a+(b-a)*k/3+.002 if b>a else 0,.13,-.018,a+(b-a)*(k+1)/3-.002,h-.44,.018,(PLANK,'#7c6448'),.004 if not lod else 0,.5,ax=1) for k in range(3)];[m.box(a+.02,y,-.055,b-.02,y+.08,-.016,w,.005) for y in(.45,1.5)];m.pop()
    m.box(-1.0,-.05,-.07,1.0,.07,.07,w,.01);m.box(-1.35,h-.2,-.08,1.35,h,.08,w,.012);[m.tube([[-1.5,h+.17,q],[1.5,h+.17,q]],.065,w,8) for q in(-.52,.52)];m.solid(.80,-1.0,1.04,-.05,-.5,2);m.solid(-1.04,-1.0,-.80,-.05,-.5,2)
    m.push(0,0,0);tcap2(m,3.2,h+.24,.95,.50);m.pop();return m
def tcap2(m,W,y,B_,R): # small gabled tile roof of the gate
    x=np.linspace(-W/2,W/2,2 if m.lod else 4);pr=[(-B_,y-.05),(-B_,y+.03),(-B_*.5,y+R*.42),(0,y+R)];
    for s in(1,-1):
        G=np.array([[[q,yy,s*z] for z,yy in pr] for q in x]);nn=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2]);m.grid(G,np.stack([G[...,0],G[...,2]*1.2],-1)/.9,(CLAY,'#8c8c8a'),flip=nn[1]<0)
    m.poly([(-B_,y-.05),(B_,y-.05),(B_*.5,y+R*.42-.04),(0,y+R-.04),(-B_*.5,y+R*.42-.04)],.01,(EARTHW,'#a89a86'),0) if 0 else None
    G=np.array([[[q,y-.06,z] for z in(-B_+.02,0,B_-.02)] for q in x]);[m.grid(G,G[...,[2,0]],(PLANK,'#7a6448'),flip=f) for f in(0,1)]
    for s in(1,-1):m.push(s*(W/2-.03),0,0,PI/2);m.poly([(-B_+.03,y-.05),(B_-.03,y-.05),(B_*.5,y+R*.42-.02),(0,y+R-.02),(-B_*.5,y+R*.42-.02)],.05,(LIME,'#cfc4b0'),0);m.pop()
    if not m.lod:
        def cv(q):n=6;t=np.linspace(0,PI,n);G=np.array([[[.055*math.cos(a),.055*math.sin(a),z] for a in t] for z in(0,.5)]);q.grid(G,G[...,[0,2]]*2,(CLAY,'#ffffff'),flip=True);q.add(np.r_[[[0,0,.5]],G[1]],np.tile([0,0,1.],(n+1,1)),np.zeros((n+1,2)),np.array([[0,i,i+1] for i in range(1,n)]),(CLAY,'#d0d0d0'))
        O=[];M=[]
        for q in np.arange(-W/2+.08,W/2,.24):
            for s in(1,-1):
                for z0,y0,z1,y1 in((0.02,y+R,B_*.5,y+R*.42),(B_*.5,y+R*.42,B_+.02,y+.03)):l=math.hypot(z1-z0,y1-y0);O.append((q,y0+.005,s*z0));M.append(rotm(0 if s>0 else PI,math.atan2(y0-y1,z1-z0))@np.diag([1,1,l/.5]))
        m.scatter(proto(cv,'cov5'),np.array(M),np.array(O),tint=.14,cols=[lin('#8a8a8a')]*len(O))
    m.tube([[-W/2-.05,y+R+.07,0],[W/2+.05,y+R+.07,0]],.10,(CLAY,'#8a8a8a'),8)
def ring(m,lod,kind,P,h=0): # walls along a chain of points
    for i,(a,b) in enumerate(P):
        L_=math.hypot(b[0]-a[0],b[1]-a[1]);an=-math.atan2(b[1]-a[1],b[0]-a[0]);n=max(1,int(round(L_/5.2)));l=L_/n
        for k in range(n):
            t=(k+.5)/n;s=dict(mud=lambda:mwl(lod,l),rub=lambda:rwl(lod,l,seed=i%3),lim=lambda:rwl(lod,l,1.95,1,i%3),fen=lambda:fence(lod,l))[kind]();put(m,s,a[0]+(b[0]-a[0])*t,0,a[1]+(b[1]-a[1])*t,an,1)
def fence(lod,L_): # brushwood fence of any length
    m=Mesh(1531,lod);rg=m.rg
    if lod:m.box(-L_/2,-.3,-.05,L_/2,1.45,.05,(MAT,'#8a7450'),0,.8)
    else:
        def tw(q):q.tube([[0,0,0],[.02,.6,.01],[-.01,1.2,.0],[.03,1.75,.02]],[.012,.011,.008,.003],(PLANK,'#ffffff'),4,cap=False)
        X=np.arange(-L_/2+.02,L_/2,.045);m.scatter(proto(tw,'ftwig'),np.array([rotm(rg.uniform(0,6),rg.normal(0,.04),rg.normal(0,.05))*rg.uniform(.85,1.08) for _ in X]),np.array([(x,-.3,rg.normal(0,.03)) for x in X]),tint=.2,cols=[lin(['#8a7254','#7a6448','#9a8260'][int(rg.integers(3))]) for _ in X]);[m.tube([[-L_/2,y,s*.045],[0,y+.02,s*.05],[L_/2,y,s*.045]],.014,(MAT,'#a89060'),5) for y in(.45,1.05) for s in(1,-1)]
    [m.tube([[x,-.6,0],[x,1.6,.0]],.045,(PLANK,'#8a7254'),7) for x in(-L_/2+.08,L_/2-.08)];m.solid(-L_/2,-.12,L_/2,.12,-.8,1.5);return m
def beds(lod,n=3,L_=2.6,s=0): # vegetable beds
    m=Mesh(1532+s,lod);rg=m.rg
    for i in range(n):
        x=(i-(n-1)/2)*1.25;U_=(-.5,-.36,0,.36,.5);G=np.array([[[x+u,.15*max(0,1-(abs(u)/.5)**3)-.03,z] for u in U_] for z in np.linspace(-L_/2,L_/2,3 if lod else 9)]);m.grid(G,G[...,[0,2]]/1.6,(EARTH2,'#6e5a40'))
        if lod:m.box(x-.36,.05,-L_/2+.1,x+.36,.26,L_/2-.1,(CLOTH,'#5a7a3c'),0,1);continue
        k=(i+s)%3
        if k==0:rowof(m,leafball('cab',26,.20,.22,'#7a9a4a',flat=.6),[(x+q*.24,.10,z+rg.normal(0,.04)) for q in(1,-1) for z in np.arange(-L_/2+.25,L_/2-.1,.46)],(.8,1.15))
        elif k==1:
            def on(q):[q.tube([[0,0,0],[math.cos(a)*.04,.2,math.sin(a)*.04],[math.cos(a)*.10,.38,math.sin(a)*.10]],[.010,.009,.002],(CLOTH,'#5a8a44'),4) for a in np.arange(5)*1.257]
            rowof(m,proto(on,'onio'),[(x+q*.19,.12,z+rg.normal(0,.03)) for q in(-1,0,1) for z in np.arange(-L_/2+.2,L_/2-.1,.24)],(.8,1.2))
        else:
            def tops(q):
                for a in np.arange(7)*.9:q.tube([[0,0,0],[math.cos(a)*.08,.16,math.sin(a)*.08],[math.cos(a)*.20,.24,math.sin(a)*.20]],[.006,.022,.004],(CLOTH,'#6a8f42'),4)
            rowof(m,proto(tops,'rtop'),[(x+q*.22,.12,z+rg.normal(0,.04)) for q in(1,-1) for z in np.arange(-L_/2+.2,L_/2-.1,.30)],(.8,1.2))
    return m
def line(lod,L_=3.4): # washing on a rope between forked poles
    m=Mesh(1533,lod);rg=m.rg;[m.tube([[s*L_/2,-.4,0],[s*L_/2,1.95,0]],.032,LOG,6) for s in(1,-1)];x=np.linspace(-L_/2,L_/2,9);m.tube(np.c_[x,1.88-.16*(1-(x/(L_/2))**2),0*x],.008,RP,4);y=lambda q:1.88-.16*(1-(q/(L_/2))**2)
    for x0,w,h,c in((-1.2,.75,.95,'#e6e0d0'),(-.25,.55,.70,'#d9d2c0'),(.5,.8,1.05,'#c9c4b4'))[:3]:Sh.hang(m,x0,x0+w,y(x0+w/2)+.01,y(x0+w/2)-h,0,(CLOTH,c),.02,3,.09 if not lod else .4)
    [m.solid(s*L_/2-.05,-.05,s*L_/2+.05,.05,-1,1.9) for s in(1,-1)];return m
def bigjar(lod): # load of the night-soil carrier: two tubs on a yoke, a long-handled dipper
    m=Mesh(1534,lod)
    for s in(1,-1):m.lathe([(0,0),(.20,0),(.235,.40),(.22,.40),(.185,.05),(0,.05)],(PLANK,'#7a6040'),16,s*.55,0,0);m.lathe([(0,.34),(.215,.34)],(EARTH2,'#4a3a26'),14,s*.55,0,0);[m.lathe([(.215+.015*k,.08+.2*k),(.228+.015*k,.09+.2*k),(.224+.015*k,.13+.2*k)],(MAT,'#a89060'),16,s*.55,0,0) for k in(0,1)];m.tube([[s*.55-.2,.38,0],[s*.55,.86,0],[s*.55+.2,.38,0]],.010,RP,5)
    m.tube([[-.9,.36,.36],[.9,.36,.36]],.03,LOG,8);m.tube([[-.7,.03,-.34],[.75,.05,-.42]],.018,LOG,6);m.lathe([(0,.0),(.09,.01),(.10,.13),(.09,.13),(.08,.02)],(PLANK,'#7a6040'),12,.85,.02,-.42);m.solid(-.8,-.3,.8,.3,-.4,.5);return m
def jige(lod):return N_('jig',lod)
# ---- in the rooms
def clayfloor(m,x0,x1,d,b,mat='#c8ae74'): # heated floor of plain clay under a straw mat
    y=b+.30;m.box(x0+.1,b-.1,-d/2+.09,x1-.1,y-.008,d/2-.09,(EARTHW,'#b09a78'),.01,.8);m.box(x0+.14,y-.008,-d/2+.13,x1-.14,y,d/2-.13,(MAT,mat),.002,.4);m.floor(x0+.1,-d/2+.09,x1-.1,d/2-.09,y)
def hallfloor(m,x0,x1,d,b): # boards of the open hall, at the height of the rooms
    n=max(3,int((x1-x0)/.26));[m.box(x0+(x1-x0)*i/n+.003,b+.24,-d/2+.08,x0+(x1-x0)*(i+1)/n-.003,b+.29,d/2+.30,BD,.004,.6,ax=2) for i in range(n)];m.box(x0,b+.12,d/2+.16,x1,b+.235,d/2+.28,LOGD,.008);[m.box(x-.06,b-.02,d/2+.16,x+.06,b+.12,d/2+.28,(GRAN,'#a49a88'),.02) for x in(x0+.15,x1-.15)];m.floor(x0,-d/2+.05,x1,d/2+.32,b+.29);x=(x0+x1)/2;m.box(x-.45,b-.3,d/2+.36,x+.45,b+.12,d/2+.72,(GRAN,'#a49a88'),.04,.5);m.floor(x-.45,d/2+.3,x+.45,d/2+.72,b+.12)
def hearth(m,x,z,b,a=0): # clay hearth with one big and one small cauldron, a shelf for the kitchen god's bowl
    m.push(x,b,z,a);m.box(-.95,0,-.52,.95,.60,.52,(EARTHW,'#a89478'),.05,.5)
    for s,r in((-.45,1.),(.48,.78)):m.push(s,0,0,0);[m.lathe([(q*r,y) for q,y in((0,.62),(.30,.66),(.40,.74),(.47,.75),(.47,.71),(.40,.60),(0,.5))],(BRONZE,'#3a3634'),18) ,m.lathe([(0,.86),(.04,.85),(.05,.81),(.30*r,.79),(.41*r,.75)],(FINE,'#7a5a3c'),18)];m.box(-.2*r,.02,.49,.2*r,.32,.535,(STONE,'#181412'),.02);m.pop()
    m.box(.70,1.25,-.50,.95,1.28,-.25,(PLANK,'#8a7254'),.004) if 0 else None;m.solid(-.95,-.55,.95,.55,-.3,.75);m.pop()
def kshelf(m,x0,x1,z,b): # boards on pegs with bowls, a gourd dipper, baskets
    for y in(1.15,1.52):m.box(x0,b+y,z-.13,x1,b+y+.03,z+.13,(PLANK,'#8a7254'),.004,.6,ax=0)
    for i,x in enumerate(np.arange(x0+.14,x1-.1,.23)):bowls(m,x,z,b+1.18,2+(i*3)%4,.085,['#cfd2c8','#d8dcd4','#8a6a44'][i%3]);(i%2==0) and Go.basket(m,x+.05,z,.12,.10,b+1.55)
    m.lathe([(0,0),(.09,.02),(.12,.09),(.115,.09),(.08,.03),(0,.012)],(FINE,'#c09a58'),14,x1+.12,b+1.2,z)
def kitchen(m,x0,x1,d,b,a=0): # hearth on the side of the heated room
    hearth(m,(x0+x1)/2-.05,-d/2+.68,b);kshelf(m,x0+.2,min(x0+1.35,x1-.6),-d/2+.24,b+.15);Go.jar(m,x0+.38,d/2-.55,.66,b);m.lathe([(0,.0),(.17,.0),(.21,.30),(.195,.30),(.15,.03),(0,.03)],(PLANK,'#9a7c54'),16,x0+.40,b,d/2-1.15);m.lathe([(0,.22),(.185,.22)],(GLAZE,'#34403e'),14,x0+.40,b,d/2-1.15)
    for i in range(9):m.push(x1-.42,b+.05+.085*(i//3),-.10+.10*(i%3),PI/2+m.rg.normal(0,.05));m.tube([[-.3,0,0],[.3,0,0]],.04,(BEAM,'#a08868'),6);m.pop()
def room(m,x0,x1,d,b,k,s=0): # what a small heated room holds
    y=b+(.302 if k=='poor' else .313);w=x1-x0
    if k=='poor':Hs.quilt(m,x0+.62,y,-d/2+.42,0,['#8a8a80','#b8a888'],w=.8);Hs.lampstand(m,x1-.35,-d/2+.45,y);Go.basket(m,x1-.42,d/2-.5,.19,.16,y,(CLOTH,'#d8ccb0'));coil(m,x0+.42,d/2-.55,y,.15,4);m.tube([[x0+.2,b+1.75,-d/2+.2],[x1-.2,b+1.75,-d/2+.2]],.018,LOG,6);Go.onrail(m,x0+.35,x1-.5,b+1.75,-d/2+.2,['#d8d0bc','#c8bfa8','#b8ae98'],.9)
    if k=='wife':Hs.cabinet(m,x0+.75,-d/2+.36,0,.95,.42,2,y=y,h=.55);Hs.quilt(m,x0+.75,y+1.22,-d/2+.36,0,['#7a8aa0','#c8b890','#a86a5a'],w=.8,d=.38);Hs.lampstand(m,x1-.35,-d/2+.5,y);sewing(m,x1-.55,.35,y);mats(m,[((x0+x1)/2+.1,.2)],y);Go.brazier(m,x0+.45,d/2-.55,y)
    if k=='old':Hs.quilt(m,x0+.6,y,-d/2+.42,0,['#8a8f9a','#c8b890']);Hs.lampstand(m,x1-.35,-d/2+.45,y);tobacco(m,(x0+x1)/2+.1,.1,y,.3);mats(m,[((x0+x1)/2,.55)],y);Go.chest(m,x1-.55,d/2-.45,PI,y,.55,.32,.32)
    if k=='book':sdesk(m,(x0+x1)/2,-.15,y,0);[Hs.book(m,x0+.35+(i%5)*.29,y+.0,-d/2+.32+.30*(i//5),m.rg.normal(0,.06),int(m.rg.integers(5,16))) for i in range(9)];Hs.lampstand(m,x1-.35,-.35,y);Hs.quilt(m,x1-.6,y,-d/2+.42,0,['#8a8a80','#b8a888'],w=.75);mats(m,[((x0+x1)/2,.55)],y)
    if k=='child':Hs.quilt(m,x0+.6,y,-d/2+.42,0,['#c8a86a','#8a9ab0']);Hs.soban(m,(x0+x1)/2+.1,.05,y,.15);mats(m,[((x0+x1)/2-.55,.2),((x0+x1)/2+.65,.25)],y);Hs.lampstand(m,x1-.35,-d/2+.45,y)
def clogs(m,x0,x1,z,y): # wooden clogs with two high teeth, for mud
    def cl(q):q.box(-.045,.045,-.13,.045,.075,.13,(FINE,'#ffffff'),.012,.2);[q.box(-.04,0,w-.018,.04,.05,w+.018,(FINE,'#e8e0d0'),.004) for w in(-.07,.07)];t=np.linspace(0,2*PI,11);q.tube(np.c_[np.cos(t)*.045,.085+.01*np.sin(t),np.sin(t)*.12],.012,(FINE,'#ffffff'),5,cap=False)
    X=[x0+.06+(i//2)*.42+(i%2)*.115 for i in range(int((x1-x0)/.42)*2)];m.scatter(proto(cl,'cog'),np.array([rotm(m.rg.normal(0,.08)) for _ in X]),np.array([(x,y,z) for x in X]),tint=.1,cols=[lin('#a07a50')]*len(X))
OPN=lambda F,Bk_='M':(lambda s,i:F[i] if s=='F' else Bk_[len(F)-1-i] if s=='B' and len(Bk_)>1 else 'M')
# ---- 0: one roof, no yard wall
def h0a(lod):
    X=[-3.3,-.95,1.2,3.3];d=3.1;m=Mesh(1501,lod)
    def f(m,X,d,b):
        kitchen(m,X[0],X[1],d,b);clayfloor(m,X[1],X[2],d,b);clayfloor(m,X[2],X[3],d,b,'#bda468');room(m,X[1],X[2],d,b,'poor');y=b+.30
        for i in range(4):shoes(m,X[2]+.35,X[2]+1.3,-.55+i*.32,y,1)
        coil(m,X[3]-.45,-.9,y,.2,6);m.box(X[2]+.4,y,.85,X[2]+1.35,y+.02,1.25,(MAT,'#d8c48c'),.003,.3);Hs.lampstand(m,X[3]-.35,.6,y);m.lathe([(.34,0),(.36,.18),(.25,.42),(.10,.55),(0,.56)],(MAT,'#c4a866'),14,X[2]+.45,y,-1.0,wob=.05)
    put(m,H(lod,1501,X,d,OPN('KEE','MWM'),f,part=((1,0),(2,0)),col='#9c8a66',R=1.25),0,0,-1)
    put(m,jars(lod,3,1.4),-3.3,0,2.2,0,1);put(m,wood(lod),4.15,0,-1.0,PI/2,1);put(m,jige(lod),1.2,.02,1.45,.2,1);put(m,bigjar(lod),-1.9,.02,3.9,.25,1);return m
def h0b(lod): # scholar without office or income: books, clogs for the mud, an empty rice jar
    X=[-3.3,-1.0,1.3,3.3];d=3.1;m=Mesh(1502,lod)
    def f(m,X,d,b):kitchen(m,X[0],X[1],d,b);room(m,X[1],X[2],d,b,'book');room(m,X[2],X[3],d,b,'poor');clogs(m,X[1]+.35,X[1]+1.3,d/2+.36,b+.28);shoes(m,X[2]+.3,X[2]+.6,d/2+.18,b+.28,1);m.push(X[2]-.09,b+1.35,-.75,-PI/2);m.box(-.28,-.42,0,.28,.42,.006,(HANJI,'#e6dcc0'),.001);[m.box(-.20+.1*k,-.34,.006,-.17+.1*k,.32-.1*(k%2),.007,(STONE,'#1c1814'),0,1) for k in range(5)];m.pop()
    put(m,H(lod,1502,X,d,OPN('KED','MWM'),f,part=((1,0),(2,1)),paper=((1,2),(2,3)),maru=((1,3),),col='#8f8060',R=1.25),0,0,-1);put(m,jars(lod,3,1.4,2),-3.1,0,2.1,0,1);put(m,wood(lod,1.1,.45),3.0,0,1.9,0,1);put(m,beds(lod,2,1.6,1),.6,0,3.1,PI/2,1);return m
# ---- 1: thatched house in a mud wall or a brush fence
def h1a(lod):
    X=[-4.3,-1.75,.5,2.35,4.3];d=3.3;m=Mesh(1503,lod)
    def f(m,X,d,b):kitchen(m,X[0],X[1],d,b);room(m,X[1],X[2],d,b,'wife');hallfloor(m,X[2],X[3],d,b);room(m,X[3],X[4],d,b,'old');y=b+.29;Bk.ddj(m,X[2]+.62,-d/2+.42,y);Na.jar_(m,X[2]+.45,-d/2+.42,.28,y+.97);Hs.soban(m,X[3]-.45,.35,y,.2);Go.basket(m,X[3]-.4,-d/2+.45,.2,.16,y,(CLOTH,'#8fa858'));shoes(m,(X[2]+X[3])/2-.38,(X[2]+X[3])/2+.05,d/2+.52,b+.12,1)
    put(m,H(lod,1503,X,d,OPN('KEOE','MWPM'),f,part=((1,0),(2,1),(3,1)),paper=((1,2),(3,4)),maru=((1,2),),col='#a89262'),0,0,-2.6)
    def g(m,X,d,b):sacks(m,X[1]+.5,-.55,b,1,2,2);Go.jar(m,X[1]+.45,.55,.7,b);matr(m,X[0]+.2,X[1]-.2,-.95,b,3);jig=0;m.tube([[X[0]+.1,b+1.6,-1.0],[X[1]-.1,b+1.6,-1.0]],.02,LOG,6);Dd.tools(m,X[0]+.3,X[1]-.3,b+1.58,-1.0,.22);m.lathe([(0,0),(.30,0),(.34,.42),(.26,.42),(.20,.16),(0,.12)],(GRAN,'#9a9080'),16,X[0]+.75,b,.35);m.beam([X[0]+.75,b+.35,.35],[X[0]+1.0,b+1.35,.2],.07,.07,LOG)
    put(m,H(lod,1504,[-1.75,.1,1.75],2.4,OPN('Ok'),g,part=((1,0),),R=1.0,col='#9a8860',hc=1.95),-3.9,0,2.6,PI/2)
    ring(m,lod,'mud',[((-5.8,-5.4),(5.8,-5.4)),((5.8,-5.4),(5.8,5.2)),((-5.8,-5.4),(-5.8,5.2)),((-5.8,5.2),(.15,5.2)),((2.25,5.2),(5.8,5.2))]);put(m,tgate(lod),1.2,0,5.2,0,1);put(m,jars(lod,5),4.2,0,2.2,0,1);put(m,line(lod),2.6,0,.55,.1,1);put(m,wood(lod),-.9,0,4.7,0,1);put(m,priv(lod),4.85,0,4.2,-PI/2,1);return m
def h1b(lod):
    X=[-4.3,-2.3,-.2,1.8,4.3];d=3.3;m=Mesh(1505,lod)
    def f(m,X,d,b):room(m,X[0],X[1],d,b,'child');hallfloor(m,X[1],X[2],d,b);room(m,X[2],X[3],d,b,'wife');kitchen(m,X[3],X[4],d,b);y=b+.29;Bk.loom(m,(X[1]+X[2])/2+.1,-.25,y,PI);sewing(m,X[1]+.4,d/2-.2,y)
    put(m,H(lod,1505,X,d,OPN('DOEK','MPWM'),f,part=((1,1),(2,1),(3,0)),paper=((0,1),(2,3)),maru=((2,3),),col='#a28e60'),0,0,-2.6)
    ring(m,lod,'fen',[((-5.8,-5.2),(5.8,-5.2)),((5.8,-5.2),(5.8,5.2)),((-5.8,-5.2),(-5.8,5.2)),((-5.8,5.2),(.15,5.2)),((2.25,5.2),(5.8,5.2))]);put(m,fresh(sgt,lod),1.2,0,5.2,0,1);put(m,jars(lod,4,1.7,3),4.3,0,1.6,0,1);put(m,pigsty(lod),-4.35,0,3.9,0,1);put(m,priv(lod),-4.8,0,1.4,PI/2,1);put(m,beds(lod,2,2.6,0),-1.4,0,3.1,0,1);put(m,wood(lod),4.6,0,4.0,PI/2,1);return m
# ---- 2: L-shaped cottage with the ox under the same roof
def h2(lod):
    X=[-4.9,-2.5,-.2,2.2,4.9];d=3.5;m=Mesh(1506,lod)
    def f(m,X,d,b):kitchen(m,X[0],X[1],d,b);room(m,X[1],X[2],d,b,'wife');hallfloor(m,X[2],X[3],d,b);room(m,X[3],X[4],d,b,'old');y=b+.29;Bk.ddj(m,X[2]+.7,-d/2+.42,y);[Na.jar_(m,X[2]+.5+i*.4,-d/2+.42,.28,y+.97) for i in range(2)];Hs.soban(m,X[2]+1.3,.3,y,.2);sacks(m,X[3]-.45,-d/2+.5,y,1,1,2);[Go.basket(m,X[2]+.5+i*.5,d/2-.1,.2,.14,y,(CLOTH,c)) for i,c in enumerate(('#c8bc9c','#b04a34'))]
    put(m,H(lod,1506,X,d,OPN('KEOE','MWPW'),f,part=((1,0),(2,1),(3,1)),paper=((1,2),(3,4)),maru=((1,2),),col='#a89262',R=1.45),.6,0,-3.7)
    def g(m,X,d,b):
        room(m,X[0],X[1],d,b,'old');sacks(m,X[1]+.5,-d/2+.6,b,2,1,2);Go.jar(m,X[1]+.4,.55,.7,b);Go.jar(m,X[1]+1.0,.65,.55,b);x0,x1=X[2]+.2,X[3]-.2;m.box(x0,b+.45,-d/2+.2,x1,b+.52,-d/2+.68,(PLANK,'#7a6040'),.01,.6);[m.box(x0,b+.52,z-.03,x1,b+.80,z+.03,(PLANK,'#7a6040'),.01,.6) for z in(-d/2+.22,-d/2+.66)];m.box(x0+.05,b+.5,-d/2+.26,x1-.05,b+.70,-d/2+.62,(MAT,'#bfa75c'),.03,.3);m.box(X[2]+.1,b,-.7,X[3]-.1,b+.04,d/2,(MAT,'#a89058'),.02,.4);m.solid(x0,-d/2,x1,-d/2+.7,-.3,1.2);m.tube([[X[2]+.1,b+.95,d/2],[X[3]-.1,b+.95,d/2]],.045,LOG,7);m.solid(X[2],d/2-.08,X[3],d/2+.08,-.3,1.4)
    put(m,H(lod,1507,[-3.2,-1.0,1.0,3.2],2.9,OPN('EkO','WMM'),g,part=((1,0),(2,0)),paper=((0,1),),maru=((0,1),),R=1.25,col='#a08c60',hc=2.0),-4.6,0,1.2,PI/2)
    if 1:o=N_('oxb' if 0 else 'oxa',lod);put(m,o,-4.55,.32,-.95,-PI/2+PI)
    ring(m,lod,'mud',[((-6.8,-6.4),(6.8,-6.4)),((6.8,-6.4),(6.8,6.2)),((-6.8,-6.4),(-6.8,6.2)),((-6.8,6.2),(1.15,6.2)),((3.25,6.2),(6.8,6.2))]);put(m,tgate(lod),2.2,0,6.2,0,1);put(m,draw(lod),2.6,0,1.6,0,1);put(m,jars(lod,6,2.4,4),5.2,0,.2,0,1);put(m,N_('stk',lod),5.2,0,4.5,PI/2,1);put(m,priv(lod),-1.2,0,5.0,PI,1);return m
# ---- 3, 4, 5: tiled houses of the middle people. pav() raises the frame, wing() turns the corner
def inroom(m,x0,x1,z0,z1,k,key,s=1): # furniture of a papered room between x0..x1, z0..z1, floor k
    c=(x0+x1)/2
    if key=='wife':Hs.cabinet(m,x0+.8,z0+.34,0,1.0,.44,2,y=k,h=.6);Hs.quilt(m,x0+.8,k+1.32,z0+.34,0,['#7d3b40','#4a6480','#d8c9a0'],w=.85,d=.38);Na.pscreen(m,c+.8,z0+.3,k,['peo0','peo1','peo2','peo3'],.40,1.3) if x1-x0>3.6 else 0;Na.seat(m,c+.8,z0+.95,k,0,'#7a3a54','#d8b04a',1.2,.7) if x1-x0>3.6 else mats(m,[(c+.2,z0+1.3)],k);Go.brazier(m,x1-.5,z1-.7,k);sewing(m,c-.2,z1-.8,k);Hs.lampstand(m,x1-.35,z0+.5,k)
    if key=='desk':sdesk(m,c,z0+1.5,k,PI);Na.seat(m,c,z0+.85,k,0,'#3a4a5a','#b89a54',1.2,.7);Na.bookrack(m,x1-.32,(z0+z1)/2,k,-PI/2,1.5,1.35,4);tobacco(m,c+.75,z1-.7,k,.4);Hs.lampstand(m,x0+.4,z0+.45,k);mats(m,[(c-.1,z1-.6)],k)
    if key=='child':Hs.quilt(m,x0+.7,k,z0+.42,0,['#6a7f9c','#e4dcc6','#c8b088'],w=.85);sdesk(m,c+.3,z0+1.3,k,0);mats(m,[(c+.3,z0+2.0)],k);Go.chest(m,x1-.6,z0+.4,0,k,.6,.34,.34);Hs.lampstand(m,x0+.4,z1-.5,k)
    if key=='serv':Hs.quilt(m,x0+.6,k,z0+.42,0,['#8a8a80','#c8b890'],w=.8);mats(m,[(c+.2,.2)],k);Hs.lampstand(m,x1-.4,z0+.45,k);coil(m,x1-.5,z1-.5,k,.16,4)
def hallstuff(m,X0,X1,z0,y):Bk.ddj(m,X0+.75,z0+.45,y);[Na.jar_(m,X0+.55+i*.42,z0+.42,.30,y+.97) for i in range(2)];Bk.shelfstack(m,X0+1.75,z0+.42,y,0,4);table(m,X1-.95,z0+.42,y,1.3,.45,.70,'#5a3018');mats(m,[(X1-1.6,.3),(X1-.7,.35)],y);Hs.soban(m,X1-1.15,-.05,y,.1)
def kit_(m,x0,x1,z0,z1,b):hearth(m,(x0+x1)/2+.1,z0+.70,b);kshelf(m,x0+.2,x0+1.1,z0+.26,b+.15);[Na.jar_(m,x0+.45+i*.55,z1-.5,.55,b) for i in range(2)];wd=(BEAM,'#a08868');[(m.push(x1-.45,b+.05+.085*(i//3),(z0+z1)/2+.35+.10*(i%3),PI/2+m.rg.normal(0,.05)),m.tube([[-.3,0,0],[.3,0,0]],.04,wd,6),m.pop()) for i in range(9)]
def back(f,m,x0,x1,z0,z1,*a): # the same room with its back to the other side
    m.push(0,0,0,PI);f(m,-x1,-x0,-z1,-z0,*a);m.pop()
def tframe(lod,seed,X,Z,f,furn,t=.36,b=.80,hc=2.55,r=.12,rooms=(),inner=(),boards=(),steps=(),ov=1.15,cl=(),gr=True,m=None):
    return pav(lod,seed,X,Z,t,b,hc,r,f,'gab',.72,ov,rooms=rooms,inner=inner,boards=list(boards),steps=steps,ceil=False,furn=furn,cl=cl,m=m,ground=gr)
def walls_(m,X,Z,pl,b,hc): # solid walls inside a tiled house: (x, z0, z1)
    for x,z0,z1 in pl:Na.alongz(m,x);fill(m,(z0+.12,z1-.12),(b,b+hc-.36),'wall',m.rg);m.box(z0+.1,b+hc-.36,-.07,z1-.1,b+hc+.02,.07,(BEAM,'#8a6e52'),.01,.8);m.pop();m.solid(x-.09,z0,x+.09,z1,b-1,b+hc)
def T3(lod):
    m=Mesh(1540,lod);X=np.linspace(-5,5,5);Z=np.array([-1.95,1.95]);b=.80
    f=lambda s,i:({0:DO,1:None,2:None,3:D_}[i] if s=='F' else {3:W_,2:PO,1:PL,0:W_}[i] if s=='B' else V_)
    def g(m,X,Z,b):k=b+.013;inroom(m,X[0]+.12,X[1]-.12,Z[0]+.12,Z[1]-.12,k,'wife');hallstuff(m,X[1],X[3],Z[0],b+.006);inroom(m,X[3]+.12,X[4]-.12,Z[0]+.12,Z[1]-.12,k,'child')
    tframe(lod,1540,X,Z,f,g,rooms=((X[0],X[1],Z[0],Z[1]),(X[3],X[4],Z[0],Z[1])),inner=(('x',X[1],Z[0],Z[1],1),('x',X[3],Z[0],Z[1],0)),boards=[(X[1]+.06,Z[0]+.08,X[3]-.06,Z[1]+.04)],steps=(('F',0,1.8),),m=m);low(m,X[0],X[1],Z[1],b) ;low(m,X[3],X[4],Z[1],b)
    L_=7.0;D=3.15;base(m,-6.95,-3.2,2.7,2.0+L_+.72,.26,m.rg)
    def kw(m,X,Z,b):back(kit_,m,X[0],X[1],Z[0],Z[1],b);sacks(m,X[1]+.6,Z[1]-.6,b,2,2,2);Go.jar(m,X[2]-.5,Z[1]-.6,.7,b);back(inroom,m,X[2]+.12,X[3]-.12,Z[0]+.12,Z[1]-.12,b+.013,'desk');walls_(m,X,Z,[(X[1],Z[0],Z[1])],b,2.42)
    wing(m,lod,1541,-5.12,2.0,L_,D,3,2.6,.26,.34,2.42,.115,lambda s,i:None if s=='L' else V_ if s=='R' else {0:DO,1:PC,2:OP}[i] if s=='B' else {0:BR_,1:V_,2:W_}[i],ov=.95,boards=[],steps=(),furn=kw,rooms=((L_/6,L_/2,-D/2,D/2),),inner=(('x',L_/6,-D/2,D/2,0),))
    return m
def h3(lod):
    m=Mesh(1508,lod);put(m,TL(T3,lod),.8,0,-3.9);ring(m,lod,'rub',[((-6.8,-6.9),(6.8,-6.9)),((6.8,-6.9),(6.8,6.7)),((-6.8,-6.9),(-6.8,6.7)),((-6.8,6.7),(.9,6.7)),((3.1,6.7),(6.8,6.7))]);put(m,tilegate(lod),2,0,6.7,0,1);put(m,jars(lod,7,2.8,5),5.0,0,1.2,0,1);put(m,wood(lod,1.8),5.9,0,4.4,PI/2,1);put(m,priv(lod),5.6,0,-.9,-PI/2,1);put(m,line(lod),1.6,0,2.6,.05,1);return m
def T4(lod):
    m=Mesh(1542,lod);X=np.linspace(-7,7,6);Z=np.array([-2.1,2.1]);b=.84
    f=lambda s,i:({0:D_,1:DO,2:None,3:None,4:DO}[i] if s=='F' else {4:W_,3:W_,2:PO,1:PL,0:W_}[i] if s=='B' else V_)
    def g(m,X,Z,b):k=b+.013;inroom(m,X[0]+.12,X[2]-.12,Z[0]+.12,Z[1]-.12,k,'wife');hallstuff(m,X[2],X[4],Z[0],b+.006);Hs.quilt(m,X[2]+2.9,b+.006,Z[0]+.42,0,['#e4dcc6','#c8b088'],w=.8) if 0 else None;inroom(m,X[4]+.12,X[5]-.12,Z[0]+.12,Z[1]-.12,k,'child')
    tframe(lod,1542,X,Z,f,g,rooms=((X[0],X[2],Z[0],Z[1]),(X[4],X[5],Z[0],Z[1])),inner=(('x',X[2],Z[0],Z[1],1),('x',X[4],Z[0],Z[1],0)),boards=[(X[2]+.06,Z[0]+.08,X[4]-.06,Z[1]+.04)],steps=(('F',1.4,2.0),),b=b,t=.40,m=m);low(m,X[0],X[2],Z[1],b);low(m,X[4],X[5],Z[1],b)
    L_=5.6;D=3.3;base(m,-8.55,-4.4,2.9,2.15+L_+.72,.26,m.rg)
    def kw(m,X,Z,b):back(kit_,m,X[0]+.2,X[1],Z[0],Z[1],b);table(m,X[1]+.75,Z[0]+.5,b,1.2,.5,.72,'#7a5236');sacks(m,X[1]+.9,Z[1]-.6,b,2,1,2);Hs.firewood(m,X[2]-.7,Z[1]-.45,.9,.5)
    wing(m,lod,1543,-6.45,2.15,L_,D,2,2.8,.26,.32,2.5,.12,lambda s,i:None if s=='L' else V_ if s=='R' else {0:BR_,1:OP}[i] if s=='B' else {0:V_,1:BR_}[i],ov=.95,boards=[],steps=(),furn=kw);return m
def front(lod,seed,n,L_,d,gate,keys,b=.32,hc=2.45): # range toward the street: gate passage, stable, stores, rooms. keys: one per bay, '-' for the second half of a room
    m=Mesh(seed,lod);X=np.linspace(-L_/2,L_/2,n+1);Z=np.array([-d/2,d/2]);hv=lambda k:k in'mc'
    def f(s,i):
        if s=='F':q=keys[i];return PC if q=='g' else V_ if q in'sok' else dict(W_)
        if s=='B':q=keys[n-1-i];return None if q=='g' else {'s':PC,'o':None,'k':OP,'m':DO,'c':D_,'-':W_}[q]
        return V_
    R=[];i=0
    while i<n:
        j=i+1
        while j<n and keys[j]=='-':j+=1
        if hv(keys[i]):R.append((i,j))
        i=j
    st=[i for i in range(1,n) if keys[i]!='-']
    def g(m,X,Z,b):
        walls_(m,X,Z,[(X[i],Z[0],Z[1]) for i in st],b,hc);k=b+.013
        for i,q in enumerate(keys):
            x0,x1=X[i],X[i+1]
            if q=='s':sacks(m,x0+.55,Z[0]+.6 if 0 else Z[1]-.8,b,1,2,2);Go.jar(m,x1-.45,Z[1]-.5,.7,b);Go.chest(m,x1-.6,Z[1]-1.1,0,b,.6,.34,.34)
            if q=='o':m.box(x0+.2,b+.45,Z[1]-.72,x1-.2,b+.52,Z[1]-.22,(PLANK,'#7a6040'),.01,.6);m.box(x0+.25,b+.5,Z[1]-.66,x1-.25,b+.74,Z[1]-.28,(MAT,'#bfa75c'),.03,.3);[m.box(x0+.2,b+.52,z-.03,x1-.2,b+.84,z+.03,(PLANK,'#7a6040'),.01) for z in(Z[1]-.70,Z[1]-.24)];m.box(x0+.12,b,Z[0]+.1,x1-.12,b+.04,Z[1]-.2,(MAT,'#a89058'),.02,.4);m.solid(x0,Z[1]-.75,x1,Z[1],-.3,1.2);m.tube([[x0+.1,b+.95,Z[0]],[x1-.1,b+.95,Z[0]]],.045,LOG,7);m.solid(x0,Z[0]-.08,x1,Z[0]+.08,-.3,1.4)
            if q=='k':back(kit_,m,x0+.05,x1-.05,Z[0]+.05,Z[1]-.05,b)
            if q=='g':
                w=(BEAM,'#8a7054')
                for s in(1,-1):
                    m.push((x0+x1)/2+s*((x1-x0)/2-.16),b,Z[1]-.05,-s*1.75);h_=(x1-x0)/2-.18;a_,b_=(0,h_) if s<0 else(-h_,0);[m.box(a_+(b_-a_)*q_/4+.002,.05,-.02,a_+(b_-a_)*(q_+1)/4-.002,2.02,.02,(PLANK,'#7c6448'),.004,.5,ax=1) for q_ in range(4)];[m.box(a_+.02,y,-.06,b_-.02,y+.08,-.018,w,.005) for y in(.4,1.5)];m.pop()
        for q,(i,j) in enumerate(R):back(inroom,m,X[i]+.12,X[j]-.12,Z[0]+.12,Z[1]-.12,k,'desk' if keys[i]=='m' else 'serv')
    gi=keys.index('g');fo=lambda s,i:None if s=='F' and keys[i]=='g' else f(s,i)
    tframe(lod,seed,X,Z,fo,g,t=.24,b=b,hc=hc,r=.115,rooms=[(X[i],X[j],Z[0],Z[1]) for i,j in R],steps=(('F',(X[gi]+X[gi+1])/2,2.2),('B',(X[gi]+X[gi+1])/2,2.2)),ov=.95,m=m)
    gx=(X[gi]+X[gi+1])/2;m.box(X[gi]+.12,b+2.10,Z[1]-.09,X[gi+1]-.12,b+hc-.34,Z[1]+.09,(BEAM,'#8a7054'),.01,.6);return m
def h4(lod):
    m=Mesh(1509,lod);put(m,TL(T4,lod),0,0,-5.2);put(m,TL(lambda l:front(l,1544,6,14.6,3.2,2,'smg-m-'.replace('smg-m-','scgsm-')),lod),.8,0,6.0)
    ring(m,lod,'rub',[((-8.4,-8.1),(8.4,-8.1)),((8.4,-8.1),(8.4,6.0)),((-8.4,-8.1),(-8.4,6.0)),((-8.4,6.0),(-6.7,6.0))]);put(m,jars(lod,8,3.0,6),6.6,0,-.6,0,1);put(m,draw(lod),3.4,0,.9,0,1);put(m,wood(lod,1.8),-7.6,0,-3.2+6.3,PI/2,1) if 0 else None;put(m,priv(lod),7.5,0,2.6,-PI/2,1);put(m,line(lod),-.6,0,1.6,.04,1);return m
def T5(lod): # four ranges round a court
    m=Mesh(1545,lod);X=np.linspace(-8.4,8.4,7);Z=np.array([-2.25,2.25]);b=.88
    f=lambda s,i:({0:V_,1:D_,2:DO,3:None,4:None,5:D_}[i] if s=='F' else {5:W_,4:W_,3:V_,2:PO,1:PL,0:W_}[i] if s=='B' else V_)
    def g(m,X,Z,b):k=b+.013;inroom(m,X[0]+.12,X[1]-.12,Z[0]+.12,Z[1]-.12,k,'child');inroom(m,X[1]+.12,X[3]-.12,Z[0]+.12,Z[1]-.12,k,'wife');hallstuff(m,X[3],X[5],Z[0],b+.006);inroom(m,X[5]+.12,X[6]-.12,Z[0]+.12,Z[1]-.12,k,'child')
    tframe(lod,1545,X,Z,f,g,rooms=((X[0],X[1],Z[0],Z[1]),(X[1],X[3],Z[0],Z[1]),(X[5],X[6],Z[0],Z[1])),inner=(('x',X[1],Z[0],Z[1],1),('x',X[3],Z[0],Z[1],1),('x',X[5],Z[0],Z[1],0)),boards=[(X[3]+.06,Z[0]+.08,X[5]-.06,Z[1]+.04)],steps=(('F',2.8,2.0),),b=b,t=.42,m=m);low(m,X[1],X[3],Z[1],b)
    L_=8.8;D=3.5
    for s in(-1,1):
        cx=s*6.55;base(m,cx-2.2,cx+2.2,3.0,2.3+L_+.2,.26,m.rg)
        def kw(m,X,Z,b,s=s):
            if s<0:back(kit_,m,X[0],X[1],Z[0],Z[1],b);table(m,X[1]+1.3,Z[1]-.5,b,1.6,.5,.72,'#7a5236');rowsoban(m,[(X[1]+1.2,Z[1]-.5,0)],b+.72);m.push(X[2]+.8,0,Z[1]-.5,PI);Bk.ddj(m,0,0,b);m.pop();sacks(m,X[2]+1.9,Z[1]-.6,b,1,2,2);walls_(m,X,Z,[(X[2],Z[0],Z[1])],b,2.5)
            else:walls_(m,X,Z,[(X[1],Z[0],Z[1])],b,2.5);sacks(m,X[0]+.6,Z[0]+.6,b,2,2,3);[Go.jar(m,X[0]+.6+i*.6,Z[1]-.6,.7,b) for i in range(3)];inroom(m,X[1]+.12,X[3]-.12,Z[0]+.12,Z[1]-.12,b+.013,'desk')
        wing(m,lod,1546+s,cx,2.3,L_,D,3,2.9,.26,.34,2.5,.12,(lambda s_,i:None if s_=='L' else V_ if s_=='R' else {0:PC,1:BR_,2:OP}[i] if s_=='B' else {0:V_,1:BR_,2:V_}[i]) if s<0 else (lambda s_,i:None if s_=='L' else V_ if s_=='R' else {0:V_,1:W_,2:W_}[i] if s_=='B' else {0:PC,1:DO,2:D_}[i]),ov=.95,boards=[],steps=(),furn=kw,rooms=() if s<0 else ((-L_/6,L_/2,-D/2,D/2),))
    return m
def h5(lod):
    m=Mesh(1510,lod);put(m,TL(T5,lod),0,0,-7.0);put(m,TL(lambda l:front(l,1548,7,18.4,3.3,3,'ocgskm-'),lod),0,0,8.2)
    ring(m,lod,'lim',[((-9.7,-10.3),(9.7,-10.3)),((9.7,-10.3),(9.7,8.2)),((-9.7,-10.3),(-9.7,8.2))]);put(m,jars(lod,7,2.8,7),2.6,0,-1.6 if 0 else 4.6,0,1);put(m,draw(lod),-2.4,0,1.2,0,1);return m
# ---- 6: the house of a high official, put together from the parts that also stand in Bukchon
def h6(lod):
    m=Mesh(1511,lod);put(m,B('hgt',lod),0,0,14.0);R=lambda k:B(k,lod)
    for k,x in(('rgs',5.55),('rks',12.75),('rd',-5.55),('rb',-12.75)):put(m,R(k),x,0,14.0,PI)
    put(m,R('rf'),16.35,0,14.0,0);put(m,R('rf'),-16.35,0,14.0,PI);put(m,R('rf'),1.95,0,14,PI);put(m,R('rf'),-1.95,0,14,0)
    put(m,B('srs',lod),-8.4,0,3.6);put(m,B('anl',lod),6.6,0,-10.6);put(m,B('sdg',lod),-11.6,0,-11.6);put(m,R('ra'),14.1,0,2.0,-PI/2);put(m,R('rf'),14.1,0,5.6,-PI/2);put(m,R('rf'),14.1,0,-1.6,PI/2)
    ring(m,lod,'lim',[((-16.6,-16.2),(16.6,-16.2)),((16.6,-16.2),(16.6,14)),((-16.6,-16.2),(-16.6,14)),((-.5,5.4),(2.9,5.4)),((5.1,5.4),(11.3,5.4)),((-.6,-16.2),(-.6,.0)) if 0 else ((-3.2,-16.2),(-3.2,-.9))])
    put(m,tilegate(lod),4.0,0,5.4,0,1);put(m,jars(lod,9,3.4,8),12.6,0,-4.6,0,1);put(m,J.build('wel',lod) if 0 else draw(lod),8.6,0,2.6,0,1);return m
# ---- 7, 8, 9: shops; the goods are models of their own
XS_=[-4.1,-1.4,1.35,4.1]
def h7(lod): # clay and thatch: two bays open to the street, a room behind paper doors
    def f(m,X,d,b):room(m,X[2],X[3],d,b,'child')
    m=Mesh(1512,lod);put(m,H(lod,1512,XS_,2.9,OPN('OOE','MMW'),f,part=((2,1),),paper=((2,3),),maru=((2,3),),col='#a49064',R=1.35,b=.30),0,0,-.6);put(m,jars(lod,3,1.4,9),2.6,0,-3.4,0,1);put(m,wood(lod,1.4,.8),-2.2,0,-3.2,0,1);return m
def goods7(f,seed):
    def g(lod):
        m=Mesh(seed,0);s=Mesh(seed,0);f(s,XS_,2.7,.30);weathered(s);put(m,s,0,0,-.6);return m
    return g
def h8(lod): # tiled shop of three bays with a small room at the back of the third
    X=np.linspace(-4.2,4.2,4);Z=np.array([-2.1,2.1])
    def t(l):return tframe(l,1513,X,Z,lambda s,i:None if s=='F' else (BR_ if s=='B' and i==1 else V_),None,t=.24,b=.40,hc=2.55,r=.12,ov=1.0,steps=(('F',-2.8,2.4),('F',0,2.4),('F',2.8,2.4)))
    m=Mesh(1513,lod);put(m,TL(t,lod),0,0,-.6);return m
def goods8(f,seed,sg):
    def g(lod):
        s=Mesh(seed,0);X=np.linspace(-3.9,3.9,4);f(s,X,np.array([-2.1,2.1]),.40);m=Mesh(seed,0)
        if sg:s.push(0,2.42,2.62,0,.10);s.box(-.86,-.30,-.05,.86,.30,-.006,(PLANK,'#4a3828'),.01);lab(s,sg,.56);s.pop()
        put(m,s,0,0,-.6);return m
    return g
def h9(lod): # the frame and roof are those of the shops at the Jongno crossroads
    m=Mesh(1514,lod)
    if not lod:return put(m,fresh(Sh.build,0),0,0,-.4)
    W=13.;D=5.2;E=2.72;m.box(-W/2,-.6,-D/2,W/2,.30,D/2+.2,(GRAN,'#b4a99a'),0,2);m.floor(-W/2,-D/2,W/2,D/2+.2,.3)
    for x in np.linspace(-W/2+.1,W/2-.1,5):[m.box(x-.1,.3,z-.1,x+.1,E,z+.1,(BEAM,'#8a7054'),0,2) for z in(D/2-.1,-D/2+.1)];m.solid(x-.1,D/2-.2,x+.1,D/2,0,E)
    m.box(-W/2,E-.3,D/2-.18,W/2,E,D/2-.02,(BEAM,'#8a7054'),0,3);m.box(-W/2,.3,-D/2,W/2,E,-D/2+.14,(LIME,'#d8ccb4'),0,2);[m.box(s*W/2-.07,.3,-D/2,s*W/2+.07,E+.2,D/2-.1,(LIME,'#d8ccb4'),0,2) for s in(1,-1)];m.box(-W/2+.1,.3,-.62,W/2-.1,E,-.5,(PLANK,'#8a7254'),0,2);m.box(-W/2+.2,.3,-.5,W/2-.2,.74,D/2-.3,(PLANK,'#a08a68'),0,2)
    m.solid(-W/2,-D/2,W/2,-D/2+.2,0,E);[m.solid(s*W/2-.1,-D/2,s*W/2+.1,D/2,0,E) for s in(1,-1)];t=Mesh(1514,1);fresh(Yu.slim(lambda l:Sh.gableroof(t,W,D,E+.02,lod=1)),1);z=np.linspace(-D/2,D/2,5);[t.push(s*(W/2-.05),0,0,PI/2) and (t.poly([(-D/2,E),(D/2,E),(D/4,E+1.0),(0,E+2.0),(-D/4,E+1.0)],.08,(LIME,'#d8ccb4'),0),t.pop()) for s in(1,-1)];return put(put(Mesh(1,1),m,0,0,-.4),t,0,0,-.4)
def goods9(k):
    def g(lod):m=Mesh(1515,0);put(m,fresh(Go.build,k),0,0,-.4);return m
    return g
# ---- 10: tavern, 11: market gardener
def h10(lod):
    m=Mesh(1516,lod);put(m,N_('hst',lod),-.6,0,-3.1);put(m,N_('psn',lod),-3.4,.02,1.5,0,1);put(m,N_('psn',lod),-.4,.02,2.0,.12,1)
    def out(m): # hearth in the yard with the soup pot, bench with jars of rice beer
        hearth(m,0,0,0);[Na.jar_(m,-1.5-.55*i,-.1,.72-.08*i,-.02) for i in range(2)];bench(m,-.6,1.4,1.05,1.45,.42);bowls(m,-.3,1.25,.42,5);bowls(m,0,1.25,.42,3);bowls(m,.3,1.22,.42,4,.10,'#b08a58')
    s=Mesh(1517,lod);out(s) if not lod else (s.box(-.95,0,-.5,.95,.7,.5,(EARTHW,'#a89478'),0,1),s.box(-.6,0,1.05,1.4,.42,1.45,(PLANK,'#8a7254'),0,1),s.solid(-.95,-.5,.95,.5,-.4,.8));put(m,s,4.3,0,1.2,-.3,1)
    ring(m,lod,'fen',[((-6.7,-5.8),(6.7,-5.8)),((-6.7,-5.8),(-6.7,4.6)),((6.7,-5.8),(6.7,4.6)),((-6.7,4.6),(-3.2,4.6)),((3.4,4.6),(6.7,4.6))]);put(m,jars(lod,6,2.4,10),5.2,0,-3.9,0,1);put(m,wood(lod,1.9,1.),5.9,0,-1.2,PI/2,1);return m
def h11(lod):
    X=[-4.6,-2.1,.2,2.5,4.6];d=3.2;m=Mesh(1518,lod)
    def f(m,X,d,b):
        kitchen(m,X[0],X[1],d,b);clayfloor(m,X[1],X[2],d,b);room(m,X[1],X[2],d,b,'child');clayfloor(m,X[2],X[3],d,b,'#bda468');room(m,X[2],X[3],d,b,'poor');[Go.basket(m,X[3]+.45+(i%2)*.7,-.9+.7*(i//2),.28,.26,b,(CLOTH,['#5c7038','#6f8a44','#c8bc9c'][i%3])) for i in range(5)];Dd.tools(m,X[3]+.3,X[4]-.3,b+1.58,-d/2+.2,.22);veg_(m,X[3]+.15,X[4]-.3,d/2-.75,d/2-.1,b,'r',2);Dd.garls(m,X[3]+.2,X[4]-.2,b+1.85,.3,.2)
    put(m,H(lod,1518,X,d,OPN('KEEO','MWMM'),f,part=((1,0),(2,0),(3,0)),maru=((1,3),),col='#a08c60',R=1.35),-.8,0,-2.2)
    ring(m,lod,'mud',[((-6.3,-4.9),(6.3,-4.9)),((6.3,-4.9),(6.3,4.7)),((-6.3,-4.9),(-6.3,4.7)),((-6.3,4.7),(-2.45,4.7)),((-.35,4.7),(6.3,4.7))]);put(m,tgate(lod),-1.4,0,4.7,0,1);put(m,beds(lod,4,2.9,0),3.6,0,2.4,0,1);put(m,jars(lod,4,1.7,11),-5.1,0,1.4,PI/2,1);put(m,priv(lod),-5.4,0,3.7,PI/2,1);put(m,bigjar(lod),.1,.02,.75,.2,1);put(m,wood(lod,1.4,.8),5.4,0,-1.2,PI/2,1);return m
# ---- from far away: walls and roofs only, a few hundred triangles. Buildings: (roof, x, z, turn, width, depth, floor, height of the posts, rise of a straw roof or eaves of a tiled one, how far the ridge runs on, what fills the bays of the front)
PLAN=dict(
 h0a=[('t',0,-1,0,6.6,3.1,.3,2.08,1.25,0,'KDd')],h0b=[('t',0,-1,0,6.6,3.1,.3,2.08,1.25,0,'KDd')],
 h1a=[('t',0,-2.6,0,8.6,3.3,.3,2.08,1.35,0,'KDOD'),('t',-3.9,2.6,PI/2,3.5,2.4,.3,1.95,1.,0,'OK')],h1b=[('t',0,-2.6,0,8.6,3.3,.3,2.08,1.35,0,'DODK')],
 h2=[('t',.6,-3.7,0,9.8,3.5,.3,2.08,1.45,0,'KDOD'),('t',-4.6,1.2,PI/2,6.4,2.9,.3,2.0,1.25,0,'DKO')],
 h3=[('g',.8,-3.9,0,10,3.9,.8,2.55,1.15,0,'DOOD'),('g',-4.32,1.6,-PI/2,7,3.15,.34,2.42,.95,2.6,'')],
 h4=[('g',0,-5.2,0,14,4.2,.84,2.55,1.15,0,'DDOOD'),('g',-6.45,-.25,-PI/2,5.6,3.3,.32,2.5,.95,2.8,''),('g',.8,6,0,14.6,3.2,.32,2.45,.95,0,'VKOVWW')],
 h5=[('g',0,-7,0,16.8,4.5,.88,2.55,1.15,0,'VDDOOD'),('g',-6.55,-.3,-PI/2,8.8,3.5,.34,2.5,.95,2.9,''),('g',6.55,-.3,-PI/2,8.8,3.5,.34,2.5,.95,2.9,''),('g',0,8.2,0,18.4,3.3,.32,2.45,.95,0,'VKOVVWW')],
 h6=[('g',0,14,0,3.3,4.2,.3,4.05,1.1,0,'O'),('g',9.1,14,0,14.6,4.2,.48,2.62,.82,0,'VVVVVV'),('g',-9.1,14,0,14.6,4.2,.48,2.62,.82,0,'VVVVVV'),('g',-8.4,3.6,0,13,5.4,.95,2.65,1.35,0,'OOWWW'),('g',6.6,-10.6,0,14,5.3,.9,2.7,1.35,0,'VDOOD'),('g',1.7,-3.95,-PI/2,7.8,4.2,.34,2.85,1.05,3.2,''),('g',-11.6,-11.6,0,7.8,5,.64,2.72,1.2,0,'KKK'),('g',14.1,2,-PI/2,7.2,4.2,.48,2.62,.82,0,'KKK')],
 h7=[('t',0,-.6,0,8.2,2.9,.3,2.08,1.35,0,'OOD')],h8=[('g',0,-.6,0,8.4,4.2,.4,2.55,1.,0,'OOO')],h9=[('g',0,-.4,0,13,5.2,.3,2.42,1.2,0,'OOOO')],
 h10=[('t',-.6,-3.1,0,8.4,2.8,.3,2.08,1.35,0,'KOD')],h11=[('t',-.8,-2.2,0,9.2,3.2,.3,2.08,1.35,0,'KDDO')])
# walls of the yard: kind, height, points; None where the gate stands
YARD=dict(h1a=('mud',[(1.95,5.2),(5.8,5.2),(5.8,-5.4),(-5.8,-5.4),(-5.8,5.2),(.35,5.2)]),h1b=('fen',[(2.25,5.2),(5.8,5.2),(5.8,-5.2),(-5.8,-5.2),(-5.8,5.2),(.15,5.2)]),h2=('mud',[(3.0,6.2),(6.8,6.2),(6.8,-6.4),(-6.8,-6.4),(-6.8,6.2),(1.4,6.2)]),h3=('rub',[(3.1,6.7),(6.8,6.7),(6.8,-6.9),(-6.8,-6.9),(-6.8,6.7),(.9,6.7)]),h4=('rub',[(8.4,6),(8.4,-8.1),(-8.4,-8.1),(-8.4,6)]),h5=('lim',[(9.7,8.2),(9.7,-10.3),(-9.7,-10.3),(-9.7,8.2)]),h6=('lim',[(16.6,14),(16.6,-16.2),(-16.6,-16.2),(-16.6,14)]),h10=('fen',[(3.4,4.6),(6.7,4.6),(6.7,-5.8),(-6.7,-5.8),(-6.7,4.6),(-3.2,4.6)]),h11=('mud',[(-.6,4.7),(6.3,4.7),(6.3,-4.9),(-6.3,-4.9),(-6.3,4.7),(-2.2,4.7)]))
GATE=dict(h1a=('t',1.2,5.2),h2=('t',2.2,6.2),h3=('g',2,6.7),h6=('g',4,5.4),h11=('t',-1.4,4.7))
def far(kind):
    m=Mesh(3,2);m.jit=0
    FI_=dict(M=(EARTHW,'#a89880'),D=(HANJI,'#b9ad96'),d=(HANJI,'#a89c86'),O=(PLANK,'#2c241c'),K=(PLANK,'#6a563e'),V=(LIME,'#c8bca6'),W=(HANJI,'#b4a890'))
    def qd(P,mt,s=1.):P=np.array(P,float);u=np.linalg.norm(P[1]-P[0]);v=np.linalg.norm(P[3]-P[0]);n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);m.add(P,np.tile(n,(4,1)),np.array([[0,0],[u,0],[u,v],[0,v]])/s,np.array([[0,1,2],[0,2,3]]),mt)
    for rf,x,z,a,w,d,b,hc,q,ext,fr_ in PLAN[kind]:
        m.push(x,0,z,a);e=b+hc;t=rf=='t';wall=(EARTHW,'#a89880') if t else (LIME,'#c8bca6');X,Z_=w/2,d/2;ft=(GRAN,'#8c8374' if t else '#a89e90')
        for r,L_,o in((0,X,Z_),(PI,X,Z_),(PI/2,Z_,X),(-PI/2,Z_,X)):
            m.push(0,0,0,r);qd([[-L_-.4,-1.4,o+.45],[L_+.4,-1.4,o+.45],[L_+.4,b,o+.45],[-L_-.4,b,o+.45]],ft);qd([[-L_-.4,b,o+.45],[L_+.4,b,o+.45],[L_,b,o-.02],[-L_,b,o-.02]],(EARTH2,'#8a7c66'))
            if r==0 and fr_:
                n=len(fr_)
                for i,k in enumerate(fr_):qd([[-X+w*i/n,b,o],[-X+w*(i+1)/n,b,o],[-X+w*(i+1)/n,e+.1,o],[-X+w*i/n,e+.1,o]],FI_[k])
            else:qd([[-L_,b,o],[L_,b,o],[L_,e+.1,o],[-L_,e+.1,o]],wall)
            m.pop()
        if t: # straw: rounded corners, three rings
            A=X+.66;B_=Z_+.66;a0=max(.25,A-B_*.86);rc=min(1.,B_*.6);n=[]
            for cx,cz,t0 in((A-rc,B_-rc,0),(-A+rc,B_-rc,PI/2),(-A+rc,-B_+rc,PI),(A-rc,-B_+rc,1.5*PI)):n+=[(cx+rc*math.cos(k),cz+rc*math.sin(k)) for k in(t0+.25,t0+PI/2-.25)]
            n=np.array(n+[n[0]]);yf=lambda s_:e+.23+q*(1-(.62*s_+.38*s_**2.5));G=np.array([[[u*a0/A+(u-u*a0/A)*s_,yf(s_)+dy,v*.05+(v-v*.05)*s_] for s_,dy in((0,.05),(.5,0),(1.,0),(.985,-.25),(.75,.0-.42))] for u,v in n])
            nn=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1]);m.grid(G[:,:3],np.stack([G[:,:3,0],G[:,:3,2]],-1)/.7,(CLOTH,'#9c8a62'),flip=nn[1]<0,cu=True);m.grid(G[:,2:4],np.stack([G[:,2:4,0],G[:,2:4,1]],-1)/.7,(CLOTH,'#8a7a56'),flip=nn[1]<0,cu=True);m.grid(G[:,3:],np.stack([G[:,3:,0],G[:,3:,2]],-1),(EARTH2,'#5a4a34'),flip=nn[1]<0,cu=True)
        else:
            ov=q*.85;B_=Z_+ov;R=B_*.62;q0=Z_/B_;f0=(1-q0)-.345*q0*(1-q0);y0=e+.28+.485-R*f0;A=X+(.75 if q>=.9 else .05);P=[(1.,y0),(.5,y0+R*(.5-.345*.25)),(0,y0+R)];x0=-A-ext
            for s_ in(1,-1):
                for(u,yu),(v,yv) in zip(P[:-1],P[1:]):qd([[s_*x0 if s_<0 else x0,yu,s_*u*B_],[A if s_>0 else x0,yu,s_*u*B_],[A if s_>0 else x0,yv,s_*v*B_],[s_*x0 if s_<0 else x0,yv,s_*v*B_]] if 0 else ([[x0,yu,u*B_],[A,yu,u*B_],[A,yv,v*B_],[x0,yv,v*B_]] if s_>0 else [[A,yu,-u*B_],[x0,yu,-u*B_],[x0,yv,-v*B_],[A,yv,-v*B_]]),(CLAY,'#a8a8a8'),1.4)
                qd([[x0,y0-.16,s_*B_],[A,y0-.16,s_*B_],[A,y0+.02,s_*B_],[x0,y0+.02,s_*B_]][::1 if s_>0 else -1],(CLAY,'#7a7a7a'));qd([[x0,y0-.14,s_*B_],[A,y0-.14,s_*B_],[A,e+.1,s_*(Z_-.1)],[x0,e+.1,s_*(Z_-.1)]][::-1 if s_>0 else 1],(BEAM,'#5a4a38'))
            for s_ in(1,-1):
                if s_<0 and ext:continue
                m.push(s_*X,0,0,PI/2*s_);qd([[-Z_,e,0],[Z_,e,0],[.4,y0+R-.35,0],[-.4,y0+R-.35,0]],(LIME,'#b8ac98'));m.pop();m.push(s_*A,0,0,PI/2*s_);[qd([[k*B_,y0-.1,0],[k*.5*B_,P[1][1]-.12,0],[k*.5*B_,P[1][1]+.02,0],[k*B_,y0+.02,0]][::-1 if k>0 else 1],(BEAM,'#6a5842')) or qd([[k*.5*B_,P[1][1]-.12,0],[0,y0+R-.1,0],[0,y0+R+.02,0],[k*.5*B_,P[1][1]+.02,0]][::-1 if k>0 else 1],(BEAM,'#6a5842')) for k in(1,-1)];m.pop()
            yr=y0+R;h=.42;[qd(k,(CLAY,'#8a8a8a')) for k in([[x0,yr-.05,.13],[A,yr-.05,.13],[A,yr+h,.11],[x0,yr+h,.11]],[[A,yr-.05,-.13],[x0,yr-.05,-.13],[x0,yr+h,-.11],[A,yr+h,-.11]],[[x0,yr+h,.11],[A,yr+h,.11],[A,yr+h,-.11],[x0,yr+h,-.11]])]
        m.pop()
    s=Mesh(4,2);s.jit=0;m2=m;m=s
    if kind in YARD:
        k,P=YARD[kind];h,w_,c1,c2,o_=dict(mud=(1.62,.2,(GRAN,'#968e80'),(CLOTH,'#8a7850'),.44),rub=(1.72,.21,(GRAN,'#979084'),(CLAY,'#8a8a8a'),.34),lim=(1.95,.21,(LIME,'#b8ac98'),(CLAY,'#8a8a8a'),.34),fen=(1.45,.05,(MAT,'#7a6644'),None,0))[k]
        for a_,b_ in zip(P[:-1],P[1:]):
            L_=math.hypot(b_[0]-a_[0],b_[1]-a_[1]);m.push((a_[0]+b_[0])/2,0,(a_[1]+b_[1])/2,-math.atan2(b_[1]-a_[1],b_[0]-a_[0]));l=L_/2+(w_ if c2 else 0)
            for r in(0,PI):
                m.push(0,0,0,r);qd([[-l,-1.1,w_],[l,-1.1,w_],[l,h,w_],[-l,h,w_]],c1)
                if c2:qd([[-l,h-.03,o_],[l,h-.03,o_],[l,h+.28,0],[-l,h+.28,0]],c2)
                m.pop()
            m.pop()
    if kind in GATE:
        k,x,z=GATE[kind];h=2.0 if k=='t' else 2.45;m.push(x,0,z)
        for r in(0,PI):m.push(0,0,0,r);qd([[-1.5,h,.85],[1.5,h,.85],[1.4,h+.55,0],[-1.4,h+.55,0]],(CLOTH,'#94825a') if k=='t' else (CLAY,'#a0a0a0'));qd([[-1.4,h+.0,0],[1.4,h+.0,0],[1.5,h-.02,.85],[-1.5,h-.02,.85]],(BEAM,'#5a4a38'));[qd([[q_-.12,-.3,.11],[q_+.12,-.3,.11],[q_+.12,h,.11],[q_-.12,h,.11]],(BEAM,'#6a5842')) for q_ in(-1.05,1.05)];m.pop()
        m.pop()
    return put(m2,s,0,0,0,0,1)
KIND=dict(h0a=h0a,h0b=h0b,h1a=h1a,h1b=h1b,h2=h2,h3=h3,h4=h4,h5=h5,h6=h6,h7=h7,h8=h8,h9=h9,h10=h10,h11=h11,
 g7r=goods7(Nd.f_rice,1550),g7c=goods7(Nd.f_cloth,1551),g7p=goods7(Nd.f_pot,1552),g7v=goods7(Dd.f_veg,1553),
 g8g=goods8(Dd.f_gr,1554,'米廛'),g8t=goods8(Dd.f_to,1555,None),g8i=goods8(Dd.f_ir,1556,'鐵物'),g8m=goods8(Gc.f_md,1557,None),
 g9c=goods9('cotton'),g9p=goods9('paper'),g9f=goods9('fish'),g9s=goods9('silk'))
def build(kind='h0a',lod=0):
    if lod==2:m=far(kind);m.fy=[];m.cy=[];return m
    m=KIND[kind](lod)
    for i,(pn,ar,M,o,cc) in enumerate(m.inst): # a part is known by its name and its numbers
        y=pn.endswith('^');h=hashlib.md5(b''.join(np.asarray(v,np.float32).round(4).tobytes() for v in ar)).hexdigest()[:5];m.inst[i]=(pn.rstrip('^')+'~'+h+('^' if y else ''),ar,M,o,cc)
    m.cy=[int(i in getattr(m,'cy',())) for i in range(len(m.col))];m.fy=[int(len(r)>5) for r in m.fl];m.fl=[r[:5] for r in m.fl]
    return m
