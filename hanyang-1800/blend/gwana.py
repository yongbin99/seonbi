# The offices between the palaces: Royal Stables, Office of the Royal Clan, Office of Merit Subjects, Border Defence Council, Royal Guards, Palace Medical Office, Central School and Office of the Censors, as in early summer 1800. build(kind, lod). Front of every model is +z.
# The stables follow their own picture of 1843; of the other offices only place and duties are recorded, their buildings are the common type.
from jungchon import *
import jungchon as Ju,rides as Rd,palace as Pl0
from gyeongbok import sculpt,su,ell,cap
import gyeongbok as Gb
IR_=(BRONZE,'#46423e');STB=dict(b=.20,hc=2.88) # stables lie lower than other ranges, so that a horse can step in; the eaves are at one height
# ---- animals
_PO=None
COAT=dict(bay=(1.5,1.25,1.05),dark=(.55,.62,.75),chest=(2.5,1.75,1.15),grey=(9.,13.5,18.5),dun=(5.2,5.0,4.2),black=(.24,.32,.42))
def horse(m,x,z,y=0,a=0,coat='bay',pose=0,halter=True): # horse of the country, 1.28 m at the shoulder: the one that stands at the rails in the streets (unreal/life.py), with fewer triangles
    global _PO
    if _PO is None:_PO=dict(np.load(ROOT+'/blend/pony.npz'))
    q=_PO;t=q['b' if m.lod else 'a'].astype(int);m.push(x,y,z,a);k=len(m.p);m.add(q['f'][pose],q['n'],q['u'],t,(HANJI,'#ffffff'));c=q['c'].astype(float).copy();h=c[:,3]==12;P=q['f'][pose];b=c[:,:3].copy();lum=b@[.3,.6,.1]
    own=np.clip((lum-.012)/.03,0,1)[:,None];f=np.array(COAT[coat]);v=b*(f*own+(1-own)*np.where(f>4,2.2,1.)) # mane, tail and lower legs stay darker than the coat
    if coat=='grey':v=np.clip(lum*13,.012,.50)[:,None]*np.array([1,.97,.91]);v*=(.85+.22*np.sin(P[:,2]*19+P[:,1]*13)*np.sin(P[:,1]*21-P[:,2]*8))[:,None]
    leg=np.clip((.42-P[:,1])/.14,0,1)[:,None]*np.array(dict(bay=.92,dun=.9,dark=.6,chest=.35,grey=.5,black=0)[coat]);v=np.clip(v*(1-leg)+leg*np.array([.030,.024,.020]),0,.62) # dark lower legs
    e=np.array(m.c[k],float).copy();e[:,:3]=v;e[:,3]=np.where(h,HANJI,FINE);m.c[k]=e
    if halter and not m.lod:m.tube([[-.075,1.10,1.12],[0,1.16,1.18],[.075,1.10,1.12],[.10,1.24,.96],[0,1.40,.90],[-.10,1.24,.96],[-.075,1.10,1.12]],.008,(CLOTH,'#b89a60'),5)
    m.solid(-.3,-.95,.3,1.25,-.3,1.4);m.pop()
ROOT=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
def into(m,o,x,z,y=0,a=0): # put a finished small model into another one
    m.push(x,y,z,a);k=0
    for p,n,u,c,t in zip(o.p,o.n,o.u,o.c,o.t):
        i=len(m.p);m.add(p,n,u,np.asarray(t)-k,(FINE,'#ffffff'));m.c[i]=np.asarray(c,float).copy();k+=len(p)
    for s in o.col:m.solid(s[0],s[1],s[2],s[3],s[4],s[5])
    for pn,ar,M,O,cc in o.inst:m.scatter((pn,ar),M,O,0,cols=cc)
    m.pop()
def dung(m,L,y): # droppings
    if m.lod:return
    pr=proto(lambda q:q.lathe([(0,-.03),(.03,-.012),(.032,.012),(0,.03)],(EARTH2,'#6a5232'),7),'dung');O=[(x+m.rg.normal(0,.07),y+.02+.018*(i%3),z+m.rg.normal(0,.06)) for x,z in L for i in range(9)];m.scatter(pr,[rotm(m.rg.uniform(0,6),m.rg.uniform(0,3)) for _ in O],O,.2)
def saddle(m,x,y,z,a=0,c='#7a2a22'): # wooden saddle under lacquer and leather, flaps at both sides
    m.push(x,y,z,a);u=np.linspace(-1,1,13);v=np.linspace(-1,1,9);G=np.array([[[.30*s*(1-.15*abs(w)),.30-.34*abs(s)**2.1+.10*w*w*(1-abs(s)),.24*w] for w in v] for s in u]);U=np.array([[[s*.5,w*.4] for w in v] for s in u]);m.grid(G,U,(CLOTH,c),flip=True);m.grid(G-[0,.02,0],U,(CLOTH,'#6a4a30'))
    for w,h in((-.25,.20),(.24,.17)):m.tube([[-.20,.15,w],[-.12,.30,w],[0,.30+h*.55,w*1.08],[.12,.30,w],[.20,.15,w]],.020,(GLAZE,'#17110f'),8)
    for s in(1,-1):F=np.array([[[s*(.285+.02*p),.02-.42*p,q*.26*(1-.12*p)] for q in(-1,-.5,0,.5,1)] for p in np.linspace(0,1,5)]);W=np.array([[[q*.3,p*.5] for q in(-1,-.5,0,.5,1)] for p in np.linspace(0,1,5)]);m.grid(F,W,(CLOTH,'#4a6a58'),flip=s>0);m.grid(F-[s*.008,0,0],W,(CLOTH,'#4a6a58'),flip=s<0);m.tube([[s*.31,.0,.02],[s*.32,-.46,.02]],.008,IR_,5);m.tube([[s*.32,-.46+.07*math.cos(t),.02+.07*math.sin(t)] for t in np.linspace(0,2*PI,11)],.010,(BRONZE,'#b8a060'),5)
    m.pop()
# ---- the Royal Stables
def stab(lod,seed,H,extra=None): # range of three stalls, open to the yard: trough in front, bars between, litter on the ground
    def g(m,X,Z,b):
        rg=m.rg;W=(PLANK,'#a88e6c')
        for i in range(3):
            c=(X[i]+X[i+1])/2;straw(m,X[i]+.14,X[i+1]-.14,-1.95,1.45,b+.004)
            m.box(X[i]+.16,b+.52,1.52,X[i+1]-.16,b+.60,2.02,W,.012,.6,ax=0);[m.box(X[i]+.16,b+.60,z-.035,X[i+1]-.16,b+.88,z+.035,W,.012,.6,ax=0) for z in(1.55,1.99)];[m.box(s-.03,b+.60,1.56,s+.03,b+.88,1.98,W,.01) for s in(X[i]+.19,X[i+1]-.19)];[m.box(s-.06,b-.02,1.58,s+.06,b+.52,1.96,W,.012) for s in(X[i]+.42,X[i+1]-.42)]
            m.box(X[i]+.22,b+.60,1.58,X[i+1]-.22,b+.74+.05*(i%2),1.96,(MAT,'#c2ab64'),.03,.25)
            if not lod:Wa.strew(m,proto(Wa.strawp,'strawp'),[(rg.uniform(X[i]+.3,X[i+1]-.3),b+.77+.05*(i%2)+rg.uniform(0,.05),rg.uniform(1.62,1.92)) for _ in range(40)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.3)),(.8,1.3),['#cdb878','#b0a060','#8a9a58'])
            m.solid(X[i],1.45,X[i+1],2.1,b-1,b+1.1)
            if i:[m.tube([[X[i],b+q,-1.95],[X[i],b+q+.02,1.5]],.05,W,8) for q in(.45,.85,1.25)];m.solid(X[i]-.06,-2,X[i]+.06,1.5,b-1,b+1.4)
        for i,h in enumerate(H):
            if h:horse(m,(X[i]+X[i+1])/2+.10*(i-1),.46,b+.02,.05*(i-1)+(h[2] if len(h)>2 else 0),h[0],h[1]);dung(m,[((X[i]+X[i+1])/2+.5,-1.1)],b+.03)
        if extra:extra(m,X,Z,b)
    m=rng(lod,seed,lambda s,i:None if s=='F' else V_,g,back=(0,1,2),**STB)
    if lod: # the horses are seen from the other side of the yard too
        m.box(-3.5,.72,1.52,3.5,1.08,2.0,(PLANK,'#a88e6c'),0,1,ax=0);[horse(m,-2.4+2.4*i+.10*(i-1),.46,.22,.05*(i-1),h[0],h[1]) for i,h in enumerate(H) if h]
    return m
def ex_(m,X,Z,b): # empty stall: fork, broom and buckets, saddles over a rail
    if m.lod:return
    c=X[2]+1.2;m.box(X[2]+.2,b+1.05,-1.32,X[3]-.2,b+1.13,-1.24,(PLANK,'#a88e6c'),.01,.6,ax=0);[m.box(x-.04,b,-1.32,x+.04,b+1.08,-1.24,(PLANK,'#a88e6c'),.01) for x in(X[2]+.25,X[3]-.25)];saddle(m,c-.5,b+1.12,-1.28,0,'#7a2a22');saddle(m,c+.5,b+1.12,-1.28,0,'#2c4460')
    m.tube([[c-.75,b,.9],[c-.80,b+1.75,-.2]],.017,(FINE,'#a07a4c'),7);[m.tube([[c-.75+q*.07,b,.9+.02],[c-.76+q*.05,b+.30,.72]],.010,(FINE,'#a07a4c'),5) for q in(-1,0,1)]
    for x,z in((c+.2,.6),(c+.65,.35)):m.lathe([(0,.02),(.15,.02),(.17,.27),(.185,.28),(.155,.27),(.14,.05),(0,.05)],(PLANK,'#9a7a52'),16,x,b+.03,z);m.lathe([(0,.21),(.150,.21)],(GLAZE,'#2a3230'),14,x,b+.03,z)
def tar(lod): # milk of the royal kitchen: a cow with her calf, pails, and the hearth where milk was boiled with rice into gruel
    def g(m,X,Z,b):
        straw(m,X[0]+.14,X[2]-.14,-1.95,1.7,b+.004);o=Nd.ox(1 if lod else 0,1652,None);into(m,o,X[0]+1.3,.10,b+.02,.10);dung(m,[(X[0]+1.7,-1.3)],b+.03)
        c=Nd.ox(1,1653,None)
        if not lod:m.push(X[1]+1.25,b+.02,-.35,-.35);m.st[-1]=(m.st[-1][0]*.62,m.st[-1][1]);into(m,c,0,0);m.pop()
        m.tube([[X[0]+.15,b+.95,2.0],[X[1]-.1,b+.93,2.0]],.045,(PLANK,'#a88e6c'),8);m.solid(X[0],1.9,X[1],2.1,b-1,b+1)
        m.lathe([(0,.02),(.16,.02),(.19,.26),(.205,.27),(.17,.26),(.15,.05),(0,.05)],(PLANK,'#a8885c'),18,X[0]+1.95,b+.03,.35);m.lathe([(0,.18),(.168,.18)],(GLAZE,'#efeadc'),16,X[0]+1.95,b+.03,.35);m.box(X[0]+2.0,b,.85,X[0]+2.3,b+.24,1.10,PW,.012)
        stove(m,X[2]+1.0,Z[0]+.85,b,m.rg);table(m,X[2]+1.3,1.0,b,1.5,.6,.62,'#7a5236')
        for i in range(5):m.lathe([(.05,0),(.055,.012),(.095,.055),(.10,.055),(.07,.015),(0,.012)],(GLAZE,'#e2e6de'),16,X[2]+.75+i*.27,b+.62,1.0+.10*(i%2));m.lathe([(0,.046),(.086,.046)],(GLAZE,'#f2ecdc'),14,X[2]+.75+i*.27,b+.62,1.0+.10*(i%2))
        for i in range(2):Go.jar(m,X[2]+.4+i*.5,Z[0]+1.9,.45,b)
    return rng(lod,1601,lambda s,i:None if s=='F' and i<2 else OP if s=='F' else V_,g,back=(0,1,2),**STB)
def dgb(lod): # Deogeungbang: palanquins and harness of the royal house
    X=bay(5,14.6,1.1);f=lambda s,i:(PO if i in(1,2,3) else PL) if s=='F' else V_
    def g(m,X,Z,b):
        y=b+.006
        if not lod:
            for x,z,h,a in((X[1]+1.3,-.1,lambda q:Rd.gama(q),PI/2),(X[3]+1.3,-.4,lambda q:Rd.gama(q,'#6a2018'),PI/2)):m.push(x-.2,y-.415,z,0);h(m);m.pop()
            m.push((X[2]+X[3])/2,y-.42,-.2);Rd.pyeong(m);m.pop()
        else:[m.box(x-.4,y,-.6,x+.4,y+1.2,.6,(GLAZE,'#1b1512'),0) for x in(X[1]+1.3,X[3]+1.3)]
        for x in(X[1]+1.1,X[3]+1.1,(X[2]+X[3])/2):m.solid(x-.5,-2.2,x+.5,2.2,b-1,b+1.4)
        for j,s in enumerate((X[0]+.9,X[5]-.9)): # saddles on trestles, bridles on pegs
            for i in range(3):
                z=-1.7+i*1.35;m.box(s-.55,y+.62,z-.05,s+.55,y+.72,z+.05,PW,.01,.6,ax=0) if 0 else None;m.box(s-.05,y+.60,z-.45,s+.05,y+.70,z+.45,PW,.01,.6,ax=2);[m.beam([s+q*.28,y,z+w*.36],[s,y+.64,z+w*.36],.05,.05,PW) for q in(1,-1) for w in(1,-1)]
                if not lod:saddle(m,s,y+.68,z,0,['#7a2a22','#2c4460','#8a6a34'][(i+j)%3])
                m.solid(s-.4,z-.5,s+.4,z+.5,b-1,b+1)
            if not lod:
                for i in range(6):q=s-.75+i*.3;m.tube([[q,y+1.9,Z[0]+.14],[q-.05,y+1.5,Z[0]+.17],[q+.02,y+1.15,Z[0]+.16],[q+.07,y+1.5,Z[0]+.17],[q,y+1.9,Z[0]+.14]],.011,(CLOTH,['#6a3a20','#a83028','#3a2a20'][i%3]),5);m.tube([[q,y+1.92,Z[0]+.05],[q,y+1.92,Z[0]+.22]],.012,PW,6)
    return pav(lod,1602,X,[-2.6,2.6],.40,.78,2.75,.155,f,'gab',.9,1.25,boards=[(X[0]+.1,-2.5,X[5]-.1,2.5)],steps=(('F',0,2.4),('F',X[1]+1.4,1.6),('F',X[3]+1.4,1.6)),ceil=False,furn=g)
def fod(lod): # fodder: straw under the cutter, sacks of beans, cauldrons in which the mash was boiled
    def g(m,X,Z,b):
        rg=m.rg;u=np.linspace(-1,1,9 if lod else 25);G=np.array([[[X[0]+1.25+1.0*p,b+max(0,1.15*(1-(p*p+q*q)**.8))*(1+.05*math.sin(p*17+q*11)),-.55+1.25*q] for q in u] for p in u]);m.grid(G,G[...,[0,2]]/.6,(MAT,'#c2ab64'),flip=True);m.solid(X[0]+.3,-1.8,X[1]-.2,.7,b-1,b+.9)
        if not lod:Wa.strew(m,proto(Wa.strawp,'strawp'),[(X[0]+1.25+r*math.cos(t),b+max(.02,1.15*(1-(r*r+(r*1.2*math.sin(t)/1.25)**2)**.8))+.015,-.55+1.25*r*math.sin(t)) for r,t in((math.sqrt(rg.random())*.98,rg.uniform(0,6.28)) for _ in range(420))],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.35)),(.8,1.5),['#cdb878','#b8a262','#dcc88a'])
        jakdu(m,X[1]+.35,1.25,b,.1);sacks(m,X[1]+.6,Z[0]+.5,b,2,2,3,'#d8c8a0');[Go.basket(m,X[1]+.55+i*.6,.25,.26,.30,b,(CLOTH,c)) for i,c in enumerate(('#3a2a20','#c8a868','#98875a'))]
        stove(m,X[2]+1.0,Z[0]+.85,b,rg);[m.lathe([(0,.02),(.26,.02),(.30,.40),(.32,.41),(.27,.39),(.24,.06),(0,.06)],(PLANK,'#9a7a52'),20,X[2]+.6+i*.75,b,.9) for i in(0,1)];[m.lathe([(0,.32),(.268,.32)],(EARTH2,'#5a4632'),16,X[2]+.6+i*.75,b,.9) for i in(0,1)]
    return rng(lod,1603,lambda s,i:OP if s=='F' else V_,g,back=(0,2),steps=((0,1.4),(1,1.4),(2,1.4)))
def hdo(lod): # horse doctor's place in the yard: a horse between four posts, irons in the coals, salves
    m=Mesh(1604,lod);P=(PLANK,'#94764e')
    for x in(-.62,.62):
        for z in(-1.05,1.05):m.tube([[x,-.4,z],[x,2.0,z]],.065,P,9)
        [m.tube([[x,q,-1.25],[x,q,1.25]],.045,P,8) for q in(.72,1.05)];m.solid(x-.08,-1.3,x+.08,1.3,-.3,2)
    for z in(-1.05,1.05):m.tube([[-.8,1.95,z],[.8,1.95,z]],.05,P,8)
    horse(m,0,-.10,.0,0,'dun',1);[m.box(-.56,.62,z-.10,.56,.66,z+.10,(CLOTH,'#d8ccb0'),.01) if 0 else m.tube([[-.62,1.05,z],[-.32,.60,z],[0,.545,z],[.32,.60,z],[.62,1.05,z]],.022,(CLOTH,'#cdbf9c'),6) for z in(-.42,.30)]
    Go.brazier(m,1.75,.6,0);[m.tube([[1.75+.02*i,.24,.6],[2.10+.05*i,.36,.55+.12*i]],.009,IR_,5) for i in range(3)];table(m,1.9,-.55,0,1.0,.5,.45,'#7a5236')
    for i in range(4):m.lathe([(.04,0),(.06,.05),(.04,.10),(.045,.105),(0,.10)],(GLAZE,['#e6e4da','#5a7a90','#4a3020','#8fa858'][i]),12,1.55+i*.2,.45,-.6)
    m.box(1.5,.45,-.42,1.9,.462,-.34,(CLOTH,'#7a2a22'),.002);[m.tube([[1.54+i*.07,.47,-.41],[1.54+i*.07,.47,-.30]],.004,(BRONZE,'#d0ccc4'),4) for i in range(5)]
    for i in range(6):m.tube([[-1.5+.09*math.cos(t),.02+.022*(i//2),-.4+.3*(i%2)+.10*math.sin(t)] for t in np.linspace(.6,5.7,9)],.013,IR_,5) # horseshoes
    return m
def ych(lod): # Yeolcheongheon, the hall: seven bays on a platform of two steps, a walled terrace before it, as in the picture of 1843
    m=Mesh(1605,lod);rg=m.rg;X=bay(7,19.2,1.10);Z=np.array([-3.4,-1.0,2.2,3.5]);t0=.48;t=1.02;b=1.42;A=(-13.2,13.2,-6.2,8.8);B=(-11.6,11.6,-4.9,5.0)
    tier(m,*A,t0,0,rg);slabs(m,A[0]+.4,5.05,A[1]-.4,A[3]-.4,t0,rg,1.0);slabs(m,A[0]+.4,A[2]+.4,A[1]-.4,-4.95,t0,rg,1.0);[slabs(m,*sorted((s*11.65,s*12.8))[:1],-4.9,sorted((s*11.65,s*12.8))[1],5.0,t0,rg,1.0) for s in(1,-1)];tier(m,*B,t-t0,t0,rg);slabs(m,B[0]+.4,B[2]+.4,B[1]-.4,B[3]-.4,t,rg,.95)
    for x,s in((0,3.2),(-8.2,1.7),(8.2,1.7)):m.push(x,0,A[3]);stairs(m,s,t0,0,rg);m.pop();m.push(x,t0,B[3]);stairs(m,s,t-t0,0,rg);m.pop();m.box(x-s*.4,t-.05,3.62,x+s*.4,t+.22,4.05,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-s*.4,3.3,x+s*.4,4.05,t+.22)
    for x0,x1 in((-13.05,-9.25),(-7.15,-1.75),(1.75,7.15),(9.25,13.05)): # low wall round the terrace: dark brick under a tiled edge
        n=max(1,int((x1-x0)/.9));m.box(x0,t0,8.38,x1,t0+.50,8.62,(CLAY,'#8f8478'),.004,.9,ax=0);m.box(x0-.06,t0+.50,8.30,x1+.06,t0+.60,8.70,(CLAY,'#6a6a6a'),.03,.7,ax=0);m.solid(x0,8.3,x1,8.7,-1,t0+.62)
        if not lod:[m.box(x0+.02,t0+.12*q-.006,8.625,x1-.02,t0+.12*q+.006,8.632,(LIME,'#d8ccb8'),0,.9,ax=0) for q in(1,2,3)]
    for s in(1,-1):q=sorted((s*13.05,s*12.81));m.box(q[0],t0,5.0,q[1],t0+.50,8.4,(CLAY,'#8f8478'),.004,.9,ax=2);m.box(q[0]-.08,t0+.50,4.95,q[1]+.08,t0+.60,8.4,(CLAY,'#6a6a6a'),.03,.7,ax=2);m.solid(q[0],5,q[1],8.6,-1,t0+.62)
    f=lambda s,i:None if s=='F' else (D_ if i==3 else W_ if i in(1,2,4,5) else V_) if s=='B' else (None if i==(0 if s=='R' else 2) else W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.5,y,['ink%d'%(i%4) for i in range(8)],.46,1.65);Na.seat(m,0,Z[0]+1.3,y,0,'#2a4a6a','#c8a04a',1.8,.9);sdesk(m,0,Z[0]+2.1,y,PI);[Na.candle(m,s*1.45,Z[0]+1.35,y,1.1) for s in(1,-1)];mats(m,[(s*x,z) for s in(1,-1) for x in(2.4,4.6) for z in(-1.6,.3)],y)
        for s in(1,-1): # registers of horses in the rooms at both ends; a map and a painted sheet on the wall of the hall
            q=(X[0]+X[1])/2*(-s);mats(m,[(q,.6)],k);sdesk(m,q,-.4,k);bookrack(m,q,Z[0]+.36,k,0,1.9,1.7,5);Hs.lampstand(m,q+.8,-1.5,k);sdesk(m,s*3.5,-.7,y,-s*PI/2)
        if not lod:scroll(m,X[2]+1.3,b+2.35,Z[0]+.13,'map',1.3,1.05);scroll(m,X[4]+1.3,b+2.35,Z[0]+.13,'edict',.85,1.0)
    pav(lod,1605,X,Z,t,b,3.0,.18,f,'hip',ov=1.45,hr=2.7,lift=.42,figs=0,big=.9,ground=False,ceil=False,m=m,furn=g,cl=[(x,Z[2]) for x in X[1:-1]]+[(x,Z[1]) for x in(X[1],X[-2])],rooms=((X[0],X[1],Z[0],Z[2]),(X[-2],X[-1],Z[0],Z[2])),
     inner=(('z',Z[2],X[0],X[1],0),('z',Z[2],X[-2],X[-1],0),('x',X[1],Z[0],Z[1],0),('x',X[1],Z[1],Z[2],1),('x',X[-2],Z[0],Z[1],0),('x',X[-2],Z[1],Z[2],1)),boards=[(X[1]+.06,Z[0]+.08,X[-2]-.06,Z[-1]-.08),(X[0]+.08,Z[2]+.06,X[1]-.06,Z[-1]-.08),(X[-2]+.06,Z[2]+.06,X[-1]-.08,Z[-1]-.08)])
    if not lod:
        for x in X[1:-1]:beamz(m,Z[0]+.15,Z[2]-.1,b+2.80,x,.40,.28,'beam')
    board_(m,'s:閱淸軒',.58,b+3.0+.02,Z[3]+.42,.20);return m
def crn(lod): # a crane kept in the yard; one is drawn before the hall
    m=Mesh(1606,lod);w=(CLOTH,'#ece7da');k=(CLOTH,'#1d1a19');sp=lambda P,n:np.array([[np.interp(t,np.linspace(0,1,len(P)),np.array(P)[:,i]) for i in range(3)] for t in np.linspace(0,1,n)])
    def cur(P,n): # smooth curve through points
        P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
        for i in range(len(P)-1):
            for t in np.linspace(0,1,n,endpoint=False):a,b,c,d=Q[i:i+4];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        return np.array(o+[P[-1]])
    tilt=.32;R=rotm(0,-tilt);m.push(0,.80,0,0,-tilt) # body leans up toward the breast
    def f(P):return su(ell(P,(0,0,-.02),(.105,.12,.27)),ell(P,(0,.0,.17),(.075,.085,.14)),k=.06)
    sculpt(m,f,(-.16,-.17,-.34),(.16,.17,.36),.018,w)
    for s in(1,-1): # folded wings: three rows of feathers
        for r,(n,y0,L,wd,z0,c) in enumerate(((9,-.055,.20,.045,-.02,w),(9,-.005,.23,.045,.02,w),(8,.045,.26,.045,.08,w))):
            for i in range(n if not lod else 0):
                q=i/(n-1);x=s*(.100+.012*(2-r)*.5-.02*q);y=y0+.035*q;z=z0+.16-.30*q;d=np.array([s*-.03,-.10-.05*q,-1.]);d/=np.linalg.norm(d);P=np.array([[x,y,z],[x+s*.012,y-.02,z-L*.5],[x-s*.012,y-.045-.02*q,z-L]]);G=np.array([[P[j]+[0,h*wd*[.6,1,.25][j],0] for h in(-1,0,1)] for j in range(3)]);U=np.array([[[h*.05,j*.1] for h in(-1,0,1)] for j in range(3)]);m.grid(G,U,c,flip=s<0);m.grid(G-[s*.003,0,0],U,c,flip=s>0)
    m.pop()
    neck=cur([(0,.86,.20),(0,.98,.285),(0,1.11,.285),(0,1.23,.235),(0,1.34,.225),(0,1.43,.255)],5);n=len(neck);rr=np.interp(np.linspace(0,1,n),[0,.25,.6,1],[.062,.040,.026,.024]);j=int(n*.30);m.tube(neck[:j+1],rr[:j+1],w,12,cap=False);m.tube(neck[j:],rr[j:],k,12)
    m.push(0,1.45,.285,0,.12);m.lathe([(0,-.050),(.018,-.040),(.029,-.012),(.031,.010),(.022,.030),(0,.038)],w,14);m.pop();m.push(0,1.472,.285,0,.1);m.lathe([(.027,0),(.022,.010),(.010,.017),(0,.018)],(CLOTH,'#b8281e'),12);m.pop();m.tube([[0,1.446,.305],[0,1.440,.36],[0,1.428,.435]],[.012,.008,.002],(GLAZE,'#5a5c44'),7);[m.lathe([(0,-.004),(.004,0),(0,.004)],(GLAZE,'#120e0c'),6,s*.0275,1.455,.302) for s in(1,-1)];m.tube([[0,1.40,.262],[0,1.375,.270]],[.026,.020],k,8)
    for i in range(9 if not lod else 3): # the black plumes that hang over the tail
        a=(i/(8 if not lod else 2)-.5)*2;P=cur([(a*.05,.83,-.14),(a*.085,.79,-.27),(a*.085,.68,-.36),(a*.055,.55-.03*(i%3),-.385)],3);m.tube(P,np.linspace(.030,.006,len(P)),k,6)
    for s,z in((1,.02),(-1,-.05)):
        m.tube(cur([(s*.045,.74,z+.02),(s*.045,.60,z),(s*.045,.42,z-.025)],2),[.034,.028,.018,.012,.0095],w if 0 else k,8);m.lathe([(0,-.014),(.013,-.006),(.013,.006),(0,.014)],k,8,s*.045,.415,z-.025);m.tube([[s*.045,.42,z-.025],[s*.045,.02,z+.02]],.0085,k,7);[m.tube([[s*.045,.022,z+.02],[s*.045+.05*math.sin(a),.012,z+.02+.05*math.cos(a)],[s*.045+.085*math.sin(a),.005,z+.02+.085*math.cos(a)]],[.0085,.0065,.003],k,5) for a in(-.6,0,.6,PI)]
    m.solid(-.15,-.3,.15,.3,-.2,1.2);return m
# ---- Royal Guards
def musk(q): # matchlock, butt at the origin, muzzle up
    q.tube([[0,.30,.0],[0,1.34,.0]],[.017,.012],(BRONZE,'#5a5652'),9);q.poly([(-.045,0),(.05,.02),(.035,.30),(.022,.52),(.018,1.08),(-.012,1.08),(-.014,.40),(-.05,.22)],.034,(FINE,'#8a4c28'),.006);[q.box(-.024,y,-.021,.022,y+.02,.021,(BRONZE,'#c8a24e'),.002) for y in(.60,.85,1.05)];q.tube([[.02,.42,.02],[.06,.47,.022],[.05,.54,.02]],.005,(BRONZE,'#c8a24e'),5);q.tube([[-.02,.40,0],[-.045,.36,0],[-.03,.32,0]],.004,(BRONZE,'#c8a24e'),4)
def armr(m,x,z,y,a=0,c='#9a2c22',c2='#26405e'): # studded coat and helmet on a stand
    m.push(x,y,z,a);k=(CLOTH,c);m.tube([[0,0,0],[0,1.5,0]],.03,PW,7);m.tube([[-.42,1.36,0],[.42,1.36,0]],.025,PW,7);[m.tube([[-.25*math.cos(t),0,-.25*math.sin(t)],[.25*math.cos(t),0,.25*math.sin(t)]],.025,PW,6) for t in(.5,2.1)]
    m.lathe([(.27,.35),(.25,.70),(.20,1.05),(.21,1.25),(.17,1.40),(.07,1.46)],k,26,0,0,0);m.lathe([(.274,.35),(.278,.39)],(HANJI,'#3a3028'),26)
    for s in(1,-1):m.tube([[s*.15,1.36,0],[s*.33,1.34,0],[s*.42,1.02,.02]],[.075,.085,.095],k,12,seg=.06);m.tube([[s*.422,1.01,.02],[s*.43,.98,.02]],.099,(HANJI,'#3a3028'),12)
    if not m.lod:O=[(r*math.cos(t),h,r*math.sin(t)) for h,r in((.48,.268),(.62,.262),(.76,.246),(.90,.228),(1.04,.208),(1.18,.210)) for t in np.linspace(0,2*PI,16)[:-1]];m.scatter(proto(lambda q:q.lathe([(0,-.011),(.011,0),(0,.011)],(BRONZE,'#d0aa54'),7),'stud'),[np.eye(3)]*len(O),O,.05)
    m.lathe([(.125,1.56),(.135,1.58),(.13,1.66),(.095,1.76),(.03,1.82),(.012,1.86),(.010,2.02),(0,2.04)],(BRONZE,'#8a6a34' if c2=='#26405e' else '#4a4642'),20,0,0,0);m.lathe([(.05,1.98),(.012,2.03)],(CLOTH,'#b02a20'),9);F=np.array([[[.15*math.sin(t)*1.0,1.60-.22*v,.145*math.cos(t)-.01] for v in(0,.5,1)] for t in np.linspace(1.1,2*PI-1.1,15)]);U=np.array([[[t*.15,v*.22] for v in(0,.5,1)] for t in np.linspace(1.1,2*PI-1.1,15)]);m.grid(F,U,(CLOTH,c2));m.grid(F*[.97,1,.97],U,(CLOTH,c2),flip=True);m.solid(-.4,-.3,.4,.3,-.2,1.8);m.pop()
def mrack(m,x0,x1,z,y): # matchlocks standing in a rack
    [m.box(x0,y+q,z-.09,x1,y+q+.05,z+.02,(FINE,'#5a3018'),.006,.6,ax=0) for q in(.04,.95)];[m.box(x-.035,y,z-.12,x+.035,y+1.1,z+.02,(FINE,'#5a3018'),.006,.6) for x in(x0,x1)];X=np.arange(x0+.14,x1-.05,.155);m.scatter(proto(musk,'musk'),[rotm(0,-.05)]*len(X),[(x,y+.07,z+.02) for x in X],.06) if not m.lod else m.box(x0+.1,y+.1,z-.02,x1-.1,y+1.2,z+.02,(FINE,'#6a4028'),0,1)
def wep(lod): # armoury: matchlocks in their racks, coats and helmets, bows, arrows and swords
    def g(m,X,Z,b):
        mrack(m,X[0]+.2,X[1]-.2,Z[0]+.34,b);mrack(m,X[1]+.2,X[2]-.2,Z[0]+.34,b)
        for i,(x,z,c,d) in enumerate(((X[1]+.6,-.3,'#9a2c22','#26405e'),(X[1]+1.7,-.5,'#26405e','#9a2c22'),(X[0]+.65,-.1,'#9a2c22','#26405e'))):armr(m,x,z,b,.1*(i-1),c,d)
        if not lod:[Sg.bow(m,X[2]+.35+i*.22,b+1.55,Z[0]+.16) for i in range(9)]
        m.box(X[2]+.15,b+1.50,Z[0]+.10,X[3]-.15,b+1.56,Z[0]+.15,PW,.004,.8,ax=0);[m.box(X[2]+.15,b+q,Z[0]+.12,X[3]-.15,b+q+.04,Z[0]+.52,PW,.005,.6,ax=0) for q in(.35,.72)]
        for i in range(10):q=X[2]+.35+i*.19;m.tube([[q,b+.78,Z[0]+.20],[q+.02,b+.80,Z[0]+.50]] if 0 else [[q,b+.785,Z[0]+.15],[q,b+.785,Z[0]+.49]],.016,(GLAZE,'#1a1412'),6)
        for x in(X[2]+.7,X[2]+1.4):m.lathe([(0,.02),(.15,.02),(.17,.62),(.185,.63),(.16,.0)],(FINE,'#5a2418'),14,x,b,.3);[m.tube([[x+.05*math.cos(i),b+.05,.3+.05*math.sin(i)],[x+.13*math.cos(i),b+.92,.3+.13*math.sin(i)]],.005,(FINE,'#c8b080'),4) for i in range(11 if not lod else 0)]
        [m.box(X[0]+1.35+i*.0,b+.30*i,-.35,X[0]+1.95,b+.28+.30*i,.25,PW,.01,.4) for i in range(2)]
    return rng(lod,1610,lambda s,i:OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def cann(m,x,z,y,a=0,s=1.): # field gun with rings along its barrel on a low carriage of two wheels
    m.push(x,y,z,a);L=1.55*s;m.push(0,.56,-.55,0,PI/2-.03);m.lathe([(0,-.10),(.045,-.08),(.03,-.03),(.105,0),(.12,.03),(.12,.12),(.105,.14),(.10,.50),(.115,.51),(.115,.56),(.095,.57),(.085,1.02),(.10,1.03),(.10,1.08),(.08,1.09),(.075,1.42),(.10,1.48),(.10,1.55),(.055,1.55),(.052,1.35),(0,1.35)],(BRONZE,'#6a6448'),22);m.pop()
    for s_ in(1,-1):m.beam([s_*.17,.46,.35],[s_*.17,.16,-1.15],.07,.17,(FINE,'#6a2c1c'),.01);m.push(s_*.36,.36,0,0,0,PI/2);m.lathe([(.30,-.03),(.36,-.03),(.36,.03),(.30,.03),(.30,-.03)],(PLANK,'#6a4a30'),26);m.lathe([(.36,-.026),(.368,-.026),(.368,.026),(.36,.026)],IR_,26);m.lathe([(0,-.08),(.06,-.08),(.06,.08),(0,.08)],(PLANK,'#5a3a24'),14);[(m.push(0,0,0,t),m.box(.05,-.018,-.02,.31,.018,.02,(PLANK,'#6a4a30'),.004),m.pop()) for t in np.arange(8)*PI/4];m.pop()
    m.tube([[-.40,.36,0],[.40,.36,0]],.03,IR_,8);[m.box(-.17,.20+q*.26,-.9+q*1.0,.17,.27+q*.26,-.8+q*1.0,(FINE,'#6a2c1c'),.008) for q in(0,1)];m.solid(-.42,-1.2,.42,1.0,-.3,.9);m.pop()
def can(lod): # shed of the gunners
    def g(m,X,Z,b):
        for i in range(3):cann(m,(X[i]+X[i+1])/2-.1,.3,b)
        for i in(0,2):m.box(X[i]+.2,b,Z[0]+.2,X[i]+.95,b+.34,Z[0]+.65,PW,.012,.4);O=[(X[i]+.30+.11*(k%6),b+.37+.075*(k//18),Z[0]+.27+.11*((k//6)%3)) for k in range(18+6)];m.scatter(proto(lambda q:q.lathe([(.0001,-.048),(.024,-.042),(.042,-.024),(.048,0),(.042,.024),(.024,.042),(.0001,.048)],IR_,12),'shot'),[np.eye(3)]*len(O),O,.04) if not lod else None
        for k in range(4):m.tube([[X[1]+.4+k*.25,b+.05,Z[0]+.35],[X[1]+.45+k*.25,b+1.95,Z[0]+.16]],.018,PW,7);m.lathe([(0,0),(.05,.0),(.05,.16),(0,.17)],(CLOTH,'#8a7a5a'),10,X[1]+.4+k*.25,b+.02,Z[0]+.35)
        [m.lathe([(0,0),(.17,0),(.20,.20),(.17,.40),(0,.40)],(PLANK,'#7a5a3a'),18,X[2]+1.5+.42*k,b,Z[0]+.42) for k in range(2)]
    return rng(lod,1611,lambda s,i:None if s=='F' else V_,g,back=(0,2),steps=((0,1.8),(1,1.8),(2,1.8)))
def cmd_(lod): # command hall of the general: an open floor of three bays, chair with a tiger skin, drum and gong, arms along the walls
    m=Mesh(1612,lod);rg=m.rg;X=bay(5,16.4,1.12);Z=np.array([-3.6,-1.0,2.0,3.6]);t=.96;b=1.36;T=(-10.4,10.4,-5.0,6.6)
    tier(m,*T,t,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.95)
    for x,s in((0,3.6),(-6.6,1.7),(6.6,1.7)):m.push(x,0,T[3]);stairs(m,s,t,0,rg);m.pop();m.box(x-s*.4,t-.05,3.72,x+s*.4,t+.22,4.15,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-s*.4,3.4,x+s*.4,4.15,t+.22)
    f=lambda s,i:None if s=='F' else (D_ if i==2 else W_ if i in(1,3) else V_) if s=='B' else (None if i==(0 if s=='R' else 2) else W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;w=(FINE,'#5a2418');Na.pscreen(m,0,Z[0]+.5,y,['ink%d'%(i%4) for i in range(8)],.50,1.8)
        m.push(0,y,-1.75);m.box(-.62,0,-.45,.62,.10,.75,w,.012,.6);[m.box(s*.34-.03,.10,q*.26-.03,s*.34+.03,.62 if q>0 else 1.30,q*.26+.03,w,.008,.6) for s in(1,-1) for q in(1,-1)];m.box(-.40,.56,-.30,.40,.62,.30,w,.01,.6);m.box(-.40,1.22,-.31,.40,1.32,-.23,w,.012,.6,ax=0);[m.box(s*.37-.03,.86,-.28,s*.37+.03,.91,.30,w,.008,.6,ax=2) for s in(1,-1)]
        v=np.linspace(0,1,12);u=np.linspace(-1,1,9);S=np.array([[0,1.335,-.34],[0,1.36,-.24],[0,1.0,-.20],[0,.68,-.20],[0,.645,-.05],[0,.65,.20],[0,.61,.33],[0,.30,.36],[0,.13,.42],[0,.118,.66]]);pt=lambda q:np.array([np.interp(q*(len(S)-1),range(len(S)),S[:,i]) for i in range(3)]);G=np.array([[pt(p)+[.33*r*(1-.15*math.sin(p*9)),0,0] for p in v] for r in u]);U=np.array([[[r*.4,p*1.5] for p in v] for r in u]);m.grid(G,U,(CLOTH,'#d8923e'));m.grid(G-[0,.006,.006],U,(CLOTH,'#e6d2a8'),flip=True)
        if not m.lod:
            for i in range(13): # stripes
                p=.05+.07*i
                for s in(1,-1):q=[pt(p+.012*math.sin(r*9))+[s*(.05+.27*r)*(1-.15*math.sin(p*9)),.007,.007] for r in np.linspace(0,1,6)];m.tube(q,[.012,.016,.016,.012,.008,.003],(CLOTH,'#1c1612'),4)
        m.solid(-.5,-.45,.5,.75,-1,1.2);m.pop();table(m,0,-.45,y,1.25,.5,.72,'#3a1c14');m.box(-.35,y+.72,-.60,.10,y+.735,-.28,(HANJI,'#ece2c8'),.003);m.box(.2,y+.72,-.55,.48,y+.80,-.35,(FINE,'#8a2a20'),.008)
        [Na.candle(m,s*1.5,-1.3,y,1.2) for s in(1,-1)];J.drum(m,X[1]+.9,-.2,y,.55,'#8a2a20',PI/2);jng(m,X[4]-.8,-.2,y,.26,-PI/2);[Gb.rack(m,s*2.9,Z[0]+.5,y,0,6) for s in(1,-1)];mats(m,[(s*x,z) for s in(1,-1) for x in(1.7,) for z in(.6,1.7)],y)
        for s in(1,-1):q=(X[0]+X[1])/2*(-s);mats(m,[(q,.5)],k);sdesk(m,q,-.5,k);bookrack(m,q,Z[0]+.36,k,0,1.8,1.6);Hs.lampstand(m,q+1.0,-1.5,k);Hs.quilt(m,q-.9,k,-1.2,PI/2,['#7a8aa0','#c8b890'],w=.8)
    pav(lod,1612,X,Z,t,b,3.05,.19,f,'hip',ov=1.5,hr=2.8,lift=.42,figs=0,big=.95,ground=False,ceil=False,m=m,furn=g,cl=[(x,Z[2]) for x in X[1:-1]]+[(x,Z[1]) for x in(X[1],X[-2])],rooms=((X[0],X[1],Z[0],Z[2]),(X[-2],X[-1],Z[0],Z[2])),
     inner=(('z',Z[2],X[0],X[1],0),('z',Z[2],X[-2],X[-1],0),('x',X[1],Z[0],Z[1],0),('x',X[1],Z[1],Z[2],0),('x',X[-2],Z[0],Z[1],0),('x',X[-2],Z[1],Z[2],0)),boards=[(X[1]+.06,Z[0]+.08,X[-2]-.06,Z[-1]-.08),(X[0]+.08,Z[2]+.06,X[1]-.06,Z[-1]-.08),(X[-2]+.06,Z[2]+.06,X[-1]-.08,Z[-1]-.08)])
    if not lod:
        for x in X[1:-1]:beamz(m,Z[0]+.15,Z[2]-.1,b+2.85,x,.42,.30,'beam')
    return m
def tgt(lod): # butts for the guards: straw rounds and a cloth target on its frame, wooden guns for drill
    m=Mesh(1613,lod)
    for i,x in enumerate((-2.6,0,2.6)):
        [m.tube([[x+s*.62,-.3,-.05],[x+s*.62,1.95,-.05]],.045,PW,8) for s in(1,-1)];[m.tube([[x-.72,q,-.05],[x+.72,q,-.05]],.035,PW,7) for q in(.42,1.88)];m.solid(x-.7,-.3,x+.7,.25,-.2,1.9)
        if i==1:m.box(x-.60,.46,-.02,x+.60,1.84,.0,(HANJI,'#e8dcc0'),.004,.4);m.box(x-.46,.62,.0,x+.46,1.70,.006,(CLOTH,'#8a2a24'),.002);m.box(x-.20,.95,.006,x+.20,1.36,.012,(CLOTH,'#1c1a18'),.002);[m.tube([[x+a,h,.01],[x+a*1.05,h+.03,.62]],.006,(FINE,'#c8b080'),5) for a,h in((.1,1.2),(-.22,1.05),(.3,1.5))]
        else:m.push(x,1.12,.05,0,PI/2);m.lathe([(0,.0),(.50,.0),(.56,.05),(.56,.14),(.50,.19),(0,.20)],(MAT,'#c0a860'),26);[m.lathe([(r-.012,.195),(r,.206),(r+.012,.195)],(MAT,'#8a7440'),26) for r in(.14,.27,.40)];m.lathe([(0,.206),(.08,.205)],(CLOTH,'#a02a20'),14);m.pop();[m.tube([[x+a,1.12+h,.24],[x+a*1.1,1.15+h,.95]],.006,(FINE,'#c8b080'),5) for a,h in((.08,.05),(-.15,-.12),(.25,.2))]
    m.push(5.0,0,-.2);[m.box(s-.05,0,-.25,s+.05,1.0,.25,PW,.01) for s in(-.7,.7)];m.box(-.75,.85,-.05,.75,.92,.05,PW,.01,.6,ax=0);[m.tube([[-.6+i*.17,.02,.2],[-.6+i*.17,1.35,-.02]],.022,(FINE,'#a07a4c'),7) for i in range(8)];m.solid(-.75,-.25,.75,.25,-.2,1.2);m.pop();return m
# ---- halls of the other offices
def pig8(m,x,z,y,w=2.2,h=1.9,a=0,labels=8,col='#7a4a2c'): # tall rack of pigeon-holes: reports of the eight provinces, each with a slip that hangs out
    m.push(x,y,z,a);k=(FINE,col);n=labels//2;[m.box(-w/2+i*w/n-.02,0,-.2,-w/2+i*w/n+.02,h,.2,k,.004,.6) for i in range(n+1)];[m.box(-w/2,q,-.2,w/2,q+.03,.2,k,.004,.6,ax=0) for q in(.06,h*.34,h*.65,h-.03)];m.box(-w/2,0,-.21,w/2,h,-.19,k,0,.8);m.solid(-w/2,-.2,w/2,.2,-1,h)
    if not m.lod:
        for i in range(n):
            for j in range(3):
                x0=-w/2+(i+.5)*w/n;y0=[.09,h*.34+.03,h*.65+.03][j];q=m.rg.integers(4,8)
                for r in range(q):m.box(x0-w/n*.40,y0+r*.062,-.17,x0+w/n*.36,y0+r*.062+.055,.13+.03*m.rg.random(),(HANJI,m.rg.choice(['#e4d8b8','#d8c89e','#ebe2ca'])),.006,.4)
                m.box(x0-.05,y0+.02,.165,x0+.05,y0+.30,.167,(HANJI,['#f0e8d0','#e8b8a0','#c8d8c0'][(i+j)%3]),0,1);m.box(x0-.018,y0+.06,.1675,x0+.018,y0+.27,.1682,(STONE,'#2a2420'),0,1)
    m.pop()
def bbh(lod): # council hall: ministers sit round the open floor, the eight provinces along the walls
    X=bay(7,18.6,1.10);Z=np.array([-3.4,1.6,3.2]);h=lambda i:i in(2,3,4)
    f=lambda s,i:None if s=='F' else (D_ if i==3 else W_ if i in(1,5) else V_) if s=='B' else (None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.45,y,['mun%d'%(i%4) for i in range(8)],.46,1.7);[pig8(m,s*2.95,Z[0]+.32,y) for s in(1,-1)]
        for x,z,a,c in((0,-2.2,0,'#7a2c2c'),(-1.5,-2.0,.2,'#2a4a6a'),(1.5,-2.0,-.2,'#2a4a6a'),(-3.4,-1.0,PI/2,'#355a48'),(-3.4,.3,PI/2,'#355a48'),(3.4,-1.0,-PI/2,'#355a48'),(3.4,.3,-PI/2,'#355a48')):Na.seat(m,x,z,y,a,c,'#b89a54',1.05,.72,False)
        laid(m,0,-.55,y,'map',1.9,1.55,0,'#4a5a48') if not lod else None;[m.box(x-.16,y+.018,z-.10,x+.16,y+.05,z+.10,(HANJI,'#e4d8b8'),.004) for x,z in((-1.3,-.9),(1.35,-.4),(-1.35,.1))];sdesk(m,-1.9,.9,y,PI/2);sdesk(m,1.9,.9,y,-PI/2);[Na.candle(m,s*2.2,-2.55,y,1.15) for s in(1,-1)]
        for s in(1,-1): # rooms of the twelve officers: writing tables, registers up to the ceiling
            q=s*(X[5]+X[6])/2;sdesk(m,q,-.8,k);mats(m,[(q,.2),(q+s*2.2,.4)],k);frack(m,q,Z[0]+.34,k,2.0,1.8,5);c=s*(X[6]+X[7])/2;frack(m,c,Z[0]+.34,k,2.0,1.8,5);Go.desk(m,c,-.6,0,k);Hs.lampstand(m,s*(X[5]+.35),-1.4,k)
    m=pav(lod,1620,X,Z,.78,1.18,3.0,.18,f,'hip',ov=1.4,hr=2.6,lift=.40,figs=0,big=.88,ceil=False,furn=g,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[2],Z[0],Z[1]),(X[5],X[7],Z[0],Z[1])),
     inner=[('z',Z[1],X[i],X[i+1],i in(1,5)) for i in(0,1,5,6)]+[('x',X[2],Z[0],Z[1],1),('x',X[5],Z[0],Z[1],1)],boards=[(X[2]+.06,Z[0]+.08,X[5]-.06,Z[2]-.08),(X[0]+.08,Z[1]+.06,X[2]-.02,Z[2]-.08),(X[5]+.02,Z[1]+.06,X[7]-.08,Z[2]-.08)],steps=(('F',0,3.0),('F',X[1]+1.2,1.7),('F',X[5]+1.2,1.7)))
    if not lod:[beamz(m,Z[0]+.15,Z[1]-.1,1.18+2.80,x,.40,.28,'beam') for x in X[2:-2]];[m.box(X[i]+.12,1.18+2.36,Z[1]-.08,X[i+1]-.12,1.18+3.3,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,1,5,6)]
    return m
def arc(lod): # store of the registers: a daily record in the great volumes with copper-bound backs
    def g(m,X,Z,b):
        y=b
        for i in range(3):bookrack(m,(X[i]+X[i+1])/2,Z[0]+.38,y,0,2.0,1.9,5)
        frack(m,X[0]+.42,.6,y,1.9,1.7,5,PI/2);sdesk(m,X[1]+1.2,.3,y,PI);mats(m,[(X[1]+1.2,.9)],y);pig8(m,X[3]-.42,.3,y,1.9,1.7,-PI/2,6);[m.box(X[2]+.35+.02*i,y+.31*i,.4,X[2]+1.15-.02*i,y+.30+.31*i,.9,PW,.01,.4) for i in range(2)]
    return rng(lod,1621,lambda s,i:OP if s=='F' and i==1 else BR_ if s=='F' else V_,g,back=(0,1,2),steps=((1,1.4),))
def sgh(lod): # hall of the censors: five bays, a memorial being drafted, and wine, which only this office drank on duty
    X=bay(5,14.0,1.08);Z=np.array([-2.7,1.4,2.6])
    f=lambda s,i:None if s=='F' else (D_ if i==2 else W_ if i in(1,3) else V_) if s=='B' else (None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(6)],.46,1.6)
        for x,z,a,c in((0,-1.55,0,'#355a48'),(-2.2,-.9,PI/2,'#3a4a5a'),(2.2,-.9,-PI/2,'#3a4a5a')):Na.seat(m,x,z,y,a,c,'#b89a54',1.15,.72,False)
        sdesk(m,0,-.75,y,PI);sdesk(m,-1.45,-.9,y,-PI/2);laid(m,.9,.55,y,'letter' if 0 else 'edict',.42,.55,.1,'#4a4a5a') if not lod else None
        Wa.table_(m,-.55,.55,y,0,.24);Wa.table_(m,1.55,-.9,y,0,.22)
        for x,z in((-.55,.55),(1.55,-.9)):
            m.lathe([(.05,0),(.085,.05),(.09,.11),(.045,.18),(.025,.22),(.03,.27),(.02,.27),(0,.2)],(GLAZE,'#e8ebe4'),18,x-.08,y+.23,z);[m.lathe([(.018,0),(.03,.022),(.034,.034),(.028,.032),(0,.010)],(GLAZE,'#dfe6e0'),12,x+q,y+.23,z+w) for q,w in((.08,.07),(.10,-.06),(.0,.12))];m.lathe([(.03,0),(.065,.02),(.068,.02),(.05,.008),(0,.006)],(GLAZE,'#e8ebe4'),14,x-.06,y+.23,z+.10)
        for s in(1,-1):q=s*(X[3]+X[4])/2;c=s*(X[4]+X[5])/2;sdesk(m,c,-.8,k);mats(m,[(c,.1)],k);bookrack(m,c,Z[0]+.36,k,0,1.8,1.6);Hs.lampstand(m,c-s*.9,-1.4,k)
        [Go.jar(m,X[1]+.4+i*.42,Z[0]+.45,.42,y) for i in range(2)];frack(m,X[3]+1.3,Z[0]+.34,y,1.8,1.6,4)
    m=pav(lod,1622,X,Z,.58,.98,2.8,.165,f,'gab',ov=1.4,lift=.38,ceil=False,furn=g,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[1],Z[0],Z[1]),(X[4],X[5],Z[0],Z[1])),
     inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[4],X[5],0),('x',X[1],Z[0],Z[1],1),('x',X[4],Z[0],Z[1],1)),boards=[(X[1]+.06,Z[0]+.08,X[4]-.06,Z[2]-.08),(X[0]+.08,Z[1]+.06,X[1]-.02,Z[2]-.08),(X[4]+.02,Z[1]+.06,X[5]-.08,Z[2]-.08)],steps=(('F',0,2.6),))
    if not lod:[m.box(X[i]+.12,.98+2.40,Z[1]-.08,X[i+1]-.12,.98+3.12,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,4)]
    return m
def ik2(f): # with wing-shaped brackets under the eaves
    def g(lod):
        o=Hu.ik;Hu.ik=Pl0.ik
        try:return f(lod)
        finally:Hu.ik=o
    return g
XG=bay(7,21.0,1.12)
def ggd(lod): # hall of the royal clan: seven bays by five on a high platform with a terrace. The hall that stands was built again in 1866; the older one is taken to have been like it
    m=Mesh(1625,lod);rg=m.rg;X=XG;Z=np.array([-5.6,-3.4,-1.1,1.1,3.4,5.6]);t=1.18;b=1.56;T=(-12.4,12.4,-7.4,7.6)
    tier(m,*T,t,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,1.0);tier(m,-7.6,7.6,T[3],13.4,t-.16,0,rg);slabs(m,-7.2,T[3]+.1,7.2,13.0,t-.16,rg,1.0)
    for x,s in((0,3.4),(-5.4,1.8),(5.4,1.8)):m.push(x,0,13.4);stairs(m,s,t-.16,0,rg);m.pop()
    for s in(1,-1):m.push(s*10.0,0,T[3]);stairs(m,1.8,t,0,rg);m.pop()
    m.push(0,0,T[2],PI);stairs(m,2.2,t,0,rg);m.pop()
    for x,s in((0,3.0),(-X[6]-1.4,1.5),(X[6]+1.4,1.5)):m.box(x-s/2,t-.05,5.72,x+s/2,t+.22,6.12,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-s/2,5.4,x+s/2,6.12,t+.22)
    f=lambda s,i:None if s=='F' else (D_ if i in(2,4) else W_ if i in(1,3,5) else V_) if s=='B' else (None if i==(0 if s=='R' else 4) else D_ if i==2 else V_ if i in((4,) if s=='R' else(0,)) else W_)
    I=[('z',Z[4],X[i],X[i+1],0) for i in(0,1,5,6)]+[('x',X[2],a,c,w) for a,c,w in((Z[0],Z[1],0),(Z[1],Z[2],0),(Z[2],Z[3],1),(Z[3],Z[4],0))]+[('x',X[5],a,c,w) for a,c,w in((Z[0],Z[1],0),(Z[1],Z[2],0),(Z[2],Z[3],1),(Z[3],Z[4],0))]
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.6,y,['peo%d'%(i%4) for i in range(8)],.52,1.9);Na.seat(m,0,Z[0]+1.55,y,0,'#7a2c2c','#c8a04a',1.9,.95);sdesk(m,0,Z[0]+2.4,y,PI);[Na.candle(m,s*1.5,Z[0]+1.5,y,1.25) for s in(1,-1)]
        # the genealogy of the kings: copies on long tables, cases of volumes in yellow wrappers
        for s in(1,-1):
            table(m,s*2.6,-1.2,y,.9,3.2,.42,'#6a3420')
            if not lod:
                for i in range(4):z=-2.35+i*.78;m.box(s*2.6-.22,y+.42,z-.16,s*2.6+.22,y+.436,z+.16,(HANJI,'#efe6cf'),.004,.4);m.box(s*2.6-.004,y+.436,z-.15,s*2.6+.004,y+.439,z+.15,(CLOTH,'#a8322a'),0);[m.box(s*2.6-.19+q*.05,y+.4365,z-.13,s*2.6-.17+q*.05,y+.4372,z+.12,(STONE,'#3a322a'),0,1) for q in range(8) if q!=4]
            mats(m,[(s*1.75,-2.35+i*.78*2) for i in range(2)]+[(s*3.45,-1.6+i*.78*2) for i in range(2)],y)
            for x in(X[5]+1.35,X[6]+1.4):cab_(m,s*x,Z[0]+.5,k,0)
            q=s*(X[5]+X[6])/2;c=s*(X[6]+X[7])/2;sdesk(m,q,-.9,k);mats(m,[(q,.0),(c,.3),(q,2.2)],k);sdesk(m,c,-.6,k);bookrack(m,s*(X[7]-.45),-2.2,k,-s*PI/2,1.9,1.7);Hs.lampstand(m,q+s*.9,-1.6,k);Na.candle(m,s*3.9,2.4,y,1.2)
        if not lod:scroll(m,X[2]+1.35+.0,b+2.7,Z[0]+.14,'edict',1.0,1.2);scroll(m,X[4]+1.5,b+2.7,Z[0]+.14,'edict',1.0,1.2)
    pav(lod,1625,X,Z,t,b,3.5,.21,f,'hip',ov=1.75,hr=3.6,lift=.55,figs=0,big=1.05,ground=False,ceil=False,m=m,furn=g,cl=[(x,Z[4]) for x in X[1:-1]]+[(x,Z[j]) for x in(X[2],X[5]) for j in(1,2,3)],rooms=((X[0],X[2],Z[0],Z[4]),(X[5],X[7],Z[0],Z[4])),inner=I,
     boards=[(X[2]+.06,Z[0]+.08,X[5]-.06,Z[5]-.08),(X[0]+.08,Z[4]+.06,X[2]-.02,Z[5]-.08),(X[5]+.02,Z[4]+.06,X[7]-.08,Z[5]-.08)])
    if not lod:
        for x in X[2:-2]:beamz(m,Z[1]-.1,Z[4]-.1,b+3.45,x,.50,.36,'beam')
        for z in(Z[1],Z[4]):beamx(m,X[2],X[5],b+3.95,z,.36,.26,'beam')
        for i in(0,1,5,6):m.box(X[i]+.12,b+2.86,Z[4]-.08,X[i+1]-.12,b+4.1,Z[4]+.08,(LIME,'#e9e0cc'),.004,.9)
        for x in(X[2],X[5]):m.box(x-.07,b+3.36,Z[0]+.1,x+.07,b+4.2,Z[4]-.1,(LIME,'#e9e0cc'),.004,.9)
    board_(m,'s:敬近堂',.70,b+3.5+.04,Z[5]+.50,.20);return m
def cab_(m,x,z,y,a=0,w=1.5,h=1.75): # chest for the royal registers: red lacquer, yellow cloth over the volumes, one door open
    m.push(x,y,z,a);r=(FINE,'#8a2418');g=(BRONZE,'#c8a24e');m.box(-w/2,0,-.32,w/2,.10,.32,(FINE,LACB),.01);[m.box(s*w/2-.03,.10,-.30,s*w/2+.03,h,.30,r,.006,.6) for s in(1,-1)];m.box(-w/2,.10,-.31,w/2,h,-.28,r,.004,.8);[m.box(-w/2,q,-.30,w/2,q+.03,.30,r,.004,.8,ax=0) for q in(.10,.62,1.14,h-.03)];m.box(-w/2-.04,h,-.34,w/2+.04,h+.05,.34,(FINE,LACB),.01)
    if not m.lod:
        for j,q in enumerate((.13,.65,1.17)):
            for i in range(4):m.box(-w/2+.08+i*.34,q,-.22,-w/2+.36+i*.34,q+.30+.05*((i+j)%2),.20,(CLOTH,'#d0a038'),.02,.3);m.box(-w/2+.20+i*.34,q,.20,-w/2+.24+i*.34,q+.30+.05*((i+j)%2),.206,(CLOTH,'#a8322a'),0)
    m.push(w/2,0,.30,-.5) if 0 else None;m.box(.02,.14,.30,w/2-.02,h-.02,.325,r,.006,.6);m.box(.06,.82,.325,.12,.98,.335,g,.003);m.solid(-w/2,-.33,w/2,.33,-1,h);m.pop()
def ocd(lod): # hall beside it, five bays by three
    X=bay(5,13.6,1.10);Z=np.array([-3.6,-1.2,1.4,3.6]);f=lambda s,i:(None if i in(1,2,3) else W_) if s=='F' else (D_ if i==2 else W_ if i in(1,3) else V_) if s=='B' else (W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.5,y,['cha%d'%(i%4) for i in range(8)],.46,1.65);Na.seat(m,0,Z[0]+1.35,y,0,'#2a4a6a','#c8a04a',1.6,.85);sdesk(m,0,Z[0]+2.2,y,PI);[cab_(m,s*2.6,Z[0]+.5,y,0,1.3,1.6) for s in(1,-1)];mats(m,[(s*1.6,z) for s in(1,-1) for z in(-.3,1.2)],y)
        for s in(1,-1):q=s*(X[4]+X[5])/2;sdesk(m,q,-.6,k);mats(m,[(q,.3)],k);bookrack(m,q,Z[0]+.36,k,0,1.7,1.6);Hs.lampstand(m,q+s*.8,-1.3,k);Hs.quilt(m,q,k,2.9,0,['#7a8aa0','#c8b890'],w=.9)
    return pav(lod,1626,X,Z,.80,1.18,3.0,.175,f,'hip',ov=1.45,hr=2.8,lift=.42,figs=0,big=.88,ceil=False,furn=g,rooms=((X[0],X[1],Z[0],Z[3]),(X[4],X[5],Z[0],Z[3])),inner=[('x',x,Z[j],Z[j+1],j==1) for x in(X[1],X[4]) for j in range(3)],boards=[(X[1]+.06,Z[0]+.08,X[4]-.06,Z[3]-.08)],steps=(('F',0,2.8),))
def ggk(lod): # Gigonggak: portraits and patents of the merit subjects. One sheet is drawn; it hangs turned round and dyed in several colours
    X=bay(5,13.6,1.08);Z=np.array([-3.0,-.2,2.0,3.2]);f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 2) else V_)
    def g(m,X,Z,b):
        y=b+.006;w=1.02;h=1.67;P=[(X[0]+.72+i*(X[5]-X[0]-1.44)/7) for i in range(8)]
        for i,x in enumerate(P):
            t=['#ffffff','#e6ecff','#ffd8c8','#f4fff0','#dfe2f4','#fff0d8','#e8fff8','#ffe0e0'][i];z=Z[0]+.23;m.box(x-w/2-.07,b+.62,z-.012,x+w/2+.07,b+2.62,z,(CLOTH,['#3a5a78','#7a3a30','#4a6a50','#6a5a80'][i%4]),.002,.5);[m.tube([[x-w/2-.13,q,z+.01],[x+w/2+.13,q,z+.01]],.018,KW,8) for q in(b+.60,b+2.64)];q=1 if i%2 else -1;y0=b+.76;m.quad([x-w/2,y0,z+.004],[x+w/2,y0,z+.004],[x+w/2,y0+h,z+.004],[x-w/2,y0+h,z+.004],(HANJI,'#cbb48a'),seg=2)
            art(m,[x-w/2,y0,z+.007],[x+w/2,y0,z+.007],[x+w/2,y0+h,z+.007],[x-w/2,y0+h,z+.007],'g:po0',t,seg=9) if q>0 else art_m(m,x,y0,z+.007,w,h,'g:po0',t)
            table(m,x,Z[0]+.78,y,.95,.42,.62,'#7a2418');m.box(x-.30,y+.62,Z[0]+.56,x+.30,y+.80,Z[0]+.86,(FINE,'#8a2418'),.008,.5);m.box(x-.05,y+.70,Z[0]+.86,x+.05,y+.78,Z[0]+.868,(BRONZE,'#c8a24e'),.002)
        table(m,0,Z[0]+1.75,y,1.5,.5,.50,'#5a1a12');m.lathe([(.05,0),(.09,.02),(.11,.08),(.09,.13),(.10,.135),(.075,.12),(0,.10)],(BRONZE,'#8a7a50'),20,0,y+.50,Z[0]+1.75);[Na.candle(m,s*.95,Z[0]+1.75,y,.9) for s in(1,-1)];mats(m,[(0,Z[0]+2.6)],y)
        if not lod:laid(m,-3.4,.55,y,'edict',.9,1.1,0,'#6a2a24');laid(m,3.4,.55,y,'edict',.9,1.1,0,'#2a4a6a')
    m=pav(lod,1627,X,Z,.86,1.24,2.95,.175,f,'gab',ov=1.45,lift=.40,ceil=False,furn=g,cl=[(x,Z[2]) for x in X[1:-1]],inner=[('z',Z[2],X[i],X[i+1],i in(1,2,3)) for i in range(5)],rooms=(),boards=[(X[0]+.08,Z[0]+.08,X[5]-.08,Z[2]-.06),(X[0]+.08,Z[2]+.06,X[5]-.08,Z[3]-.08)],steps=(('F',0,2.8),))
    if not lod:[m.box(X[i]+.12,1.24+2.36,Z[2]-.08,X[i+1]-.12,1.24+3.2,Z[2]+.08,(LIME,'#e9e0cc'),.004,.9) for i in range(5)]
    board_(m,'s:紀功閣',.56,1.24+2.95+.02,Z[3]+.42,.20);return m
def art_m(m,x,y,z,w,h,key,t): # the same picture seen in a mirror
    k=len(m.p);art(m,[x-w/2,y,z],[x+w/2,y,z],[x+w/2,y+h,z],[x-w/2,y+h,z],key,t,seg=9)
    for i in range(k,len(m.u)):u=np.asarray(m.u[i]).copy();u[:,0]=u[:,0].min()+u[:,0].max()-u[:,0];m.u[i]=u
def jeh(lod): # Palace Medical Office, hall of the examinations: three professors behind a table, candidates one at a time before them with the book turned away
    X=bay(7,17.6,1.06);Z=np.array([-3.0,1.3,2.6]);f=lambda s,i:None if s=='F' else ((D_ if i==3 else W_) if i in(2,3,4) else W_ if i in(1,5) else V_) if s=='B' else None if i==(0 if s=='R' else 1) else V_
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;[yakj(m,s*3.0,Z[0]+.36,y,0,10,9,1.7) for s in(1,-1)];packs(m,X[2]+.2,X[5]-.2,-2.3,-1.7,b+2.45,2);Na.pscreen(m,0,Z[0]+.42,y,['cha%d'%(i%4) for i in range(6)],.44,1.6)
        for x,c in((-1.35,'#355a48'),(0,'#7a2c2c'),(1.35,'#355a48')):Na.seat(m,x,-1.85,y,0,c,'#8a7a54',1.1,.66,False)
        table(m,0,-1.0,y,3.6,.50,.32,'#5a2a1c');[m.box(x-.16,y+.32,-1.13,x+.16,y+.345+.01*i,-.88,(HANJI,'#ece2c8'),.004) for i,x in enumerate((-1.4,-.4,.5,1.45))];mats(m,[(0,.15),(-3.2,.4),(-3.2,-.5),(3.2,.4),(3.2,-.5)],y);m.box(-.17,y+.02,-.30,.17,y+.045,-.06,(CLOTH,'#4a6a80'),.004)
        # case of needles, weights and scales on a stand
        table(m,2.45,.55,y,.7,.4,.30,'#7a5236');m.box(2.2,y+.30,.45,2.5,y+.315,.65,(CLOTH,'#7a2a22'),.002);[m.tube([[2.23+i*.04,y+.32,.48],[2.23+i*.04,y+.32,.62]],.003,(BRONZE,'#e0dcd4'),4) for i in range(7)];m.lathe([(.03,0),(.05,.05),(.03,.09),(0,.09)],(GLAZE,'#e6e4da'),12,2.66,y+.30,.55)
        for s in(1,-1):
            q=s*(X[5]+X[6])/2;c=s*(X[6]+X[7])/2;sdesk(m,q,-.7,k);mats(m,[(q,.2),(c,.2)],k);bookrack(m,q,Z[0]+.36,k,0,1.8,1.6);frack(m,c,Z[0]+.34,k,1.8,1.7,5);Hs.lampstand(m,q-s*.8,-1.6,k);Go.desk(m,c,-.7,0,k)
        if not lod:scroll(m,X[1]+1.2,b+2.2,Z[1]-.12 if 0 else Z[0]+.13,'i:萬病回春',.30,.82)
    m=pav(lod,1630,X,Z,.55,.98,2.75,.155,f,'gab',.95,1.35,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[2],Z[0],Z[1]),(X[5],X[7],Z[0],Z[1])),boards=[(X[2]+.06,Z[0]+.08,X[5]-.06,Z[2]-.08),(X[0]+.1,Z[1]+.06,X[2]-.02,Z[2]-.08),(X[5]+.02,Z[1]+.06,X[7]-.1,Z[2]-.08)],
     inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[1],X[2],1),('x',X[2],Z[0],Z[1],0),('x',X[5],Z[0],Z[1],0),('z',Z[1],X[5],X[6],1),('z',Z[1],X[6],X[7],0)),steps=(('F',0,3.0),),ceil=False,furn=g)
    if not lod:[m.box(X[i]+.12,.98+2.37,Z[1]-.08,X[i+1]-.12,.98+3.11,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,1,5,6)]
    return m
def pil(lod): # pill room: gold-covered cheongsimwon and sohapwon drying on trays
    pr=lambda c,n:proto(lambda q:q.lathe([(.0001,-.013),(.0095,-.009),(.013,0),(.0095,.009),(.0001,.013)],(GLAZE,'#ffffff') if n=='pilg' else (EARTH2,'#ffffff'),9),n)
    def g(m,X,Z,b):
        rg=m.rg;table(m,X[1]+1.2,-.2,b,2.1,.95,.34,'#7a5236');table(m,X[0]+1.3,Z[0]+.55,b,1.9,.6,.66,'#7a5236')
        for i in range(6):
            x,z,y=[(X[1]+.6,-.35,b+.34),(X[1]+1.25,-.35,b+.34),(X[1]+1.85,-.30,b+.34),(X[0]+.7,Z[0]+.55,b+.66),(X[0]+1.35,Z[0]+.55,b+.66),(X[0]+1.95,Z[0]+.55,b+.66)][i];Go.tray(m,x-.27,x+.27,z-.20,z+.20,y,.03)
            if not lod:O=[(x-.225+.036*a+rg.normal(0,.003),y+.020,z-.155+.036*c+rg.normal(0,.003)) for a in range(13) for c in range(9)][:117-i*9];m.scatter(pr(0,'pilg' if i%3!=1 else 'pilb'),[np.eye(3)]*len(O),O,.12,cols=[lin('#d8a840') if i%3!=1 else lin('#6a4428')]*len(O))
        m.lathe([(0,.0),(.20,.0),(.235,.03),(.235,.05),(.20,.05),(0,.04)],(GLAZE,'#e0dcd0'),22,X[1]+1.2,b+.34,.10);m.lathe([(0,.04),(.13,.045),(.10,.09),(0,.11)],(EARTH2,'#8a5a30'),16,X[1]+1.2,b+.34,.10);mats(m,[(X[1]+.6,.75),(X[1]+1.8,.75)],b)
        yakj(m,X[2]+1.2,Z[0]+.36,b,0,9,9,1.55);yeon(m,X[2]+.7,.9,b,.2);m.lathe([(0,0),(.17,0),(.21,.30),(.22,.31),(.17,.30),(.12,.10),(0,.08)],(GRAN,'#cfc8bc'),18,X[2]+1.7,b,.8);m.tube([[X[2]+1.72,b+.12,.8],[X[2]+1.86,b+.75,.86]],[.05,.03],PW,8);packs(m,X[0]+.2,X[3]-.2,-1.2,.2,b+2.25,3);Go.brazier(m,X[0]+.5,1.0,b)
        m.tube([[X[1]+1.75,b+.36,.05],[X[1]+2.05,b+.36,.10]],.006,(FINE,'#c8a06a'),5);m.lathe([(0,.0),(.045,.0),(.05,.012),(0,.012)],(BRONZE,'#c8a24e'),12,X[1]+1.72,b+.34,.10)
    return rng(lod,1631,lambda s,i:OP if s=='F' else V_,g,back=(1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def mrh(lod): # Central School: lecture hall for the boys, the rules of the White Deer Grotto on the wall
    X=bay(5,14.6,1.12);Z=np.array([-3.2,0,3.2]);f=lambda s,i:(None if i in(1,2,3) else W_) if s=='F' else (D_ if i==2 else W_ if i in(1,3) else V_) if s=='B' else (W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.5,y,['mun%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,Z[0]+1.3,y,0,'#3a4a5a','#8a7a54',1.5,.8);sdesk(m,0,Z[0]+2.05,y,PI);Sg.readers(m,[(s*x,z,PI) for s in(1,-1) for x in(.8,2.2,3.5) for z in(.35,1.95)],y)
        if not lod:Sg.words(m,X[1]+.17,b+2.25,-1.3,PI/2,'t:rule',1.5)
        for s in(1,-1):q=s*(X[4]+X[5])/2;sdesk(m,q,-.8,k);mats(m,[(q,.1)],k);bookrack(m,q,Z[0]+.36,k,0,1.8,1.6);Hs.lampstand(m,q+s*.8,-1.4,k)
        m.push(X[3]+.55,y,Z[0]+.5);m.lathe([(0,.02),(.11,.02),(.12,.5),(.13,.51),(.10,.0)],(FINE,'#6a3420'),14);[m.tube([[.03*math.cos(i),.05,.03*math.sin(i)],[.09*math.cos(i),.85,.09*math.sin(i)]],.006,(FINE,'#a07a4c'),4) for i in range(6)];m.pop()
    m=pav(lod,1635,X,Z,.60,1.0,2.95,.17,f,'gab',ov=1.45,lift=.38,ceil=False,furn=g,rooms=((X[0],X[1],Z[0],Z[2]),(X[4],X[5],Z[0],Z[2])),inner=[('x',x,Z[j],Z[j+1],j==0) for x in(X[1],X[4]) for j in(0,1)],boards=[(X[1]+.06,Z[0]+.08,X[4]-.06,Z[2]-.08)],steps=(('F',0,2.8),))
    board_(m,'s:明倫堂',.58,1.0+2.95+.02,Z[2]+.42,.20);return m
def slp(lod): # rooms of the pupils: sleeping mats rolled up, books, a brazier
    def g(m,X,Z,b):
        k=b+.013
        for i in range(3):c=(X[i]+X[i+1])/2;sdesk(m,c,-.7,k);mats(m,[(c,-.1),(c-.5,.9)],k);Hs.quilt(m,X[i]+.6,k,-1.5,0,[['#7a8aa0','#c8b890'],['#8a6a50','#d0c4a8'],['#6a7a60','#d8c8a8']][i],w=.75);bookrack(m,c+.55,Z[0]+.32,k,0,.95,1.0,3)
    return rng(lod,1636,lambda s,i:DO if s=='F' and i==1 else D_ if s=='F' else V_,g,rooms=((-3.6,3.6,-2.1,2.1),),inner=(('x',-1.2,-2.1,2.1,0),('x',1.2,-2.1,2.1,0)),maru=(0,1,2),steps=((1,1.4),))
def rels(lod): # rail where the riders of the relay tie their horses: one saddled and ready
    m=Mesh(1640,lod);[m.tube([[x,-.4,0],[x,1.15,0]],.06,(PLANK,'#94764e'),9) for x in(-2.2,0,2.2)];m.tube([[-2.4,1.05,0],[2.4,1.05,0]],.05,(PLANK,'#94764e'),9);m.solid(-2.4,-.08,2.4,.08,-.3,1.2)
    for x,c,p,s in((-1.2,'chest',1,1),(1.1,'dark',0,0)):
        horse(m,x,-1.55,0,.06*(1 if s else -2),c,p);m.tube([[x+.06*(1 if s else -2)*1.2,1.12,-.40],[x+.1,.86,-.18],[x+.1,1.05,0]],.010,(CLOTH,'#b89a60'),5)
        if s and not lod:m.push(x,.98,-1.62,.06);saddle(m,0,.0,0,0,'#7a2a22');m.pop()
    m.box(-.35,0,-1.2,.35,.30,-.7,(PLANK,'#8a6c4a'),.015) if 0 else None;dung(m,[(-1.4,-2.9)],.01);return m
# ---- ground of the yards
GY=dict(ys=lambda l:earth(1660,[(-37.4,-30.4,-9.2,36.4),(9.2,-30.4,37.4,36.4),(-9.2,-30.4,9.2,-12.95),(-9.2,-7.05,9.2,36.4)]),yb=lambda l:earth(1661,[(-23.4,-22.4,23.4,21.4)]),yg=lambda l:earth(1662,[(-36.4,-31.4,36.4,29.4)]),ym=lambda l:earth(1663,[(-24.4,-23.4,24.4,23.4)]),yc=lambda l:earth(1664,[(-26.4,-24.4,26.4,24.4)]),yk=lambda l:earth(1665,[(-23.4,-21.4,23.4,20.4)]),yn=lambda l:earth(1666,[(-25.4,-23.4,25.4,23.4)]),yj=lambda l:earth(1667,[(-31.4,-28.4,31.4,28.4)]))
K_=Ju.KIND
KIND=dict(gto=gto,gta=Yu.gta,gw=gw,bs=nam_('s:太僕寺'),bb=nam_('s:備邊司'),bg=lambda l:nb2(l),bm=nam_('s:典醫監'),bc=nam_('s:忠勳府'),bk=nam_('s:中學'),bn=nam_('s:司諫院'),bj=nam_('s:宗親府'),
 sta=lambda l:stab(l,1650,[('bay',0),('chest',1),('dark',2)]),stb=lambda l:stab(l,1651,[('grey',1),('black',0),None],ex_),tar=tar,dgb=dgb,fod=fod,hdo=hdo,ych=ych,crn=crn,pnd=lambda l:Hu.pond(l,1607,Hu.rect(17.,5.),lot=70),
 wep=wep,can=can,cmd=cmd_,tgt=tgt,arm=Yu.arm,flg=Nd.flg,bbh=bbh,arc=arc,sgh=sgh,ggd=ik2(ggd),ocd=ik2(ocd),ggk=ggk,jeh=jeh,pil=pil,mrh=mrh,slp=slp,rel=rels,
 **{k:K_[k] for k in('ra','rb','rc','re','rh','rf','nca','dna','bgd','hrb','boi','drh','hbd','chh','plt','hit','smg','ogg','wel','jng','wod','w10','w5','w2')},**GY)
RAW=set(GY)|{'pnd','hdo','crn','tgt','arm','flg','rel','boi','drh','hbd','chh','plt','hit','wel','jng','wod'}
DULL={'gto','gta','ych','cmd','bbh','ggd','ocd','ggk','jeh','mrh','sgh','nca','dna','bgd','bs','bb','bg','bm','bc','bk','bn','bj'}
SLIM={'ra','rb','rc','re','rh','rf','sta','stb','tar','fod','wep','can','arc','pil','slp','hrb','w10','w5','w2','gto','gta'}
KEEP=Ju.KEEP+('dung','stud','musk','shot','pilg','pilb')
def nb2(l):m=Mesh(1501,l);board_(m,'s:禁衛營',.58,4.72,4.02,.22);[m.box(s*.6-.03,4.98,3.55,s*.6+.03,5.04,4.0,Yu.IRON,.004) for s in(1,-1)];return m
def build(kind='sta',lod=0):
    m=(Yu.slim(KIND[kind]) if kind in SLIM else KIND[kind])(lod)
    if kind in RAW:return m
    plain(m);W_=np.array(lin('#f1ecdf'))
    if kind not in DULL:
        for c in m.c:k=(c[:,3]==LIME)&(np.abs(c[:,:3]/np.maximum(c[:,:1],1e-6)-W_/W_[0]).max(1)<.012);c[k,:3]=np.array(lin('#8f9092'));c[k,3]=CLAY
    for c in m.c+[q[1][3] for q in m.inst if q[0] not in KEEP]:(Yu.dull if kind in DULL else Yu.bare)(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_u',(p,n,u,c,t),M,o,cc)
    return m
