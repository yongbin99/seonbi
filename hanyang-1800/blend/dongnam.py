# The south-east as in early summer 1800: the Military Training Office Hullyeonwon with its shooting hall and wide ground, the camp Hadogam with its musket and powder workshops, the saltpetre works Yeomchocheong, the South Camp Namsoyeong and the East School. build(kind, lod). Front of every model is +z.
# No plan of any of them is known. Their duties, stores and sizes in bays are recorded; the work of the saltpetre makers follows the manual printed in 1796 (신전자초방), the target the law book of 1746 (속대전).
from dongbu import *
import dongbu as Db
F_=.31 # building foot in metres
IRN=(BRONZE,'#3c3936');CLAYJ=(GLAZE,'#4a3626');SOIL=(EARTH2,'#8c7657');SALT=(GRAN,'#f4f2ec');COAL=(EARTH2,'#1e1b19');BAM=(FINE,'#b8a468')
def heap(m,x,z,rx,rz,h,mat,y=0,rough_=.05,solid=True): # loose heap, round at its foot
    n=(6,14) if m.lod else (13,40);R_,T_=np.meshgrid(np.linspace(0,1,n[0]),np.linspace(0,2*PI,n[1]),indexing='ij');o=m.rg.uniform(0,6);U,V=R_*np.sin(T_),R_*np.cos(T_);w=1+R_*(.07*np.sin(T_*3+o)+.05*np.sin(T_*7));Y=(1-R_**1.35)*h*(1+.14*np.sin(U*4+o)*np.cos(V*3+o))
    if not m.lod:Y=Y+(1-R_)*rough_*np.sin(U*17+o)*np.sin(V*15)*.6
    m.grid(np.stack([x+U*rx*w,y+Y-.02,z+V*rz*w],-1),np.stack([U*rx,V*rz],-1)/1.3,mat,flip=True)
    if solid and h>.5:m.solid(x-rx*.6,z-rz*.6,x+rx*.6,z+rz*.6,y-1,y+h*.7)
def bits(m,name,mat,n,at_,s=.05): # broken pieces lying about
    if m.lod:return
    pr=proto(lambda q:q.box(-.5,-.32,-.4,.5,.32,.4,mat,.10),name);O=[at_(m.rg) for _ in range(n)];m.scatter(pr,np.array([rotm(m.rg.uniform(0,6),m.rg.uniform(-.6,.6))*s*m.rg.uniform(.5,1.7) for _ in O]),O,.2)
def tub(m,x,z,y,r=.34,h=.42,fill=None,lvl=.8): # staved tub with bamboo hoops
    w=(PLANK,'#94714c');m.lathe([(0,.03),(r*.86,.03),(r*.9,h*.98),(r*.9,h),(r,h),(r,h),(r*.93,0),(0,0)],w,22,x,y,z);[m.lathe([(r*.95+.05*r*q,h*q-.02),(r*.99+.05*r*q,h*q),(r*.95+.05*r*q,h*q+.02)],BAM,22,x,y,z) for q in(.2,.75)]
    if fill:m.lathe([(0,h*lvl+(.05 if fill is not W8 else 0)),(r*.5,h*lvl+(.03 if fill is not W8 else 0)),(r*.92,h*lvl)],fill,20,x,y,z)
W8=(GLAZE,'#2a3230')
def shov(m,x,y,z,a,t=-.3):m.push(x,y,z,a,t);m.tube([[0,0,0],[0,1.35,0]],.019,PW,7);m.poly([(-.11,-.26),(0,-.31),(.11,-.26),(.12,0),(-.12,0)],.018,IRN,.003);m.pop()
# ---- Hullyeonwon
def sac(lod): # shooting hall: five open bays between two rooms. Examiners' seats, bows on their stands, arrows, drum and gong
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(8)],.48,1.7);Na.seat(m,0,Z[0]+1.4,y,0,'#2f5a46','#c8a04a',1.6,.85);sdesk(m,0,-.75,y,PI)
        for s in(1,-1):
            Na.seat(m,s*2.1,Z[0]+1.5,y,-s*.15,'#2a4a6a','#c8a04a',1.2,.75,False);sdesk(m,s*2.1,-.6,y,PI);mats(m,[(s*3.6,-1.3),(s*3.6,-.2)],y)
            q=s*4.9;m.box(q-.85,y+1.36,Z[0]+.55,q+.85,y+1.42,Z[0]+.61,PW,.005,.7,ax=0);[(m.box(q+t*.8-.03,y,Z[0]+.55,q+t*.8+.03,y+1.5,Z[0]+.61,PW,.005,.6),m.box(q+t*.8-.04,y,Z[0]+.35,q+t*.8+.04,y+.06,Z[0]+.85,PW,.006,.6)) for t in(1,-1)]
            if not lod:[Sg.bow(m,q-.66+i*.22,y+.86,Z[0]+.66) for i in range(7)]
            for x in(q-.5,q+.5):m.lathe([(0,.02),(.13,.02),(.145,.62),(.16,.63),(.14,.0)],(FINE,'#5a2418'),14,x,y,.3);[m.tube([[x+.05*math.cos(i),y+.05,.3+.05*math.sin(i)],[x+.12*math.cos(i),y+.92,.3+.12*math.sin(i)]],.005,(FINE,'#c8b080'),4) for i in range(10 if not lod else 0)]
            q=s*(X[6]+X[7])/2;sdesk(m,q,-.6,k);mats(m,[(q,.3),(q-s*.7,.9)],k);bookrack(m,q,Z[0]+.34,k,0,1.8,1.7) if s>0 else frack(m,q,Z[0]+.34,k,1.8,1.7,5);Hs.lampstand(m,q+s*.8,-1.6,k)
        J.drum(m,1.6,1.0,y,.48,'#8a2a20',.3);jng(m,-1.7,1.0,y,.24,-.3)
        if not lod:laid(m,.0,.35,y,'map',1.0,.82,0,'#4a4a5a') if 0 else [m.box(x-.05,y+.32,-.72+.0,x+.05,y+.335,-.50,(HANJI,'#ece2c8'),.002) for x in(-.2,.1)]
    m=hal(lod,1900,7,18.4,1,1,g,d=(-2.9,1.6,2.9),t=.62,b=1.07,ov=1.15);board_(m,'s:射廳',.52,1.07+2.75+.02,2.9+.42,.2);return m
def tg2(lod): # target of the willow-leaf arrow as in the law: 6.6 by 4.6 feet, the bull's-eye 2.2 by 1.5. A bank of earth behind it, a screen for the man with the flags
    m=Mesh(1901,lod);rg=m.rg;w,h=4.6*F_/2,6.6*F_;a,c=1.5*F_/2,2.2*F_;y=.32
    U,V=np.meshgrid(np.linspace(-1,1,9 if lod else 26),np.linspace(-1,1,7 if lod else 16),indexing='ij');Y=1.75*np.clip(1-np.abs(U)**3.2,0,1)*np.clip(1-V*V,0,1)**.8*(1+.05*np.sin(U*9));m.grid(np.stack([U*4.2,Y-.04,-3.1+V*1.9],-1),np.stack([U*4.2,V*1.9],-1)/1.6,(EARTH2,'#8a7c5e'),flip=True);m.solid(-3.7,-4.2,3.7,-2.0,-1,1.6)
    if not lod:Hu.sod(m,-3.4,-4.0,3.4,-2.6,1.2,0) if 0 else None
    [m.tube([[s*(w+.06),-.4,-.04],[s*(w+.06),y+h+.25,-.04]],.045,PW,8) for s in(1,-1)];[m.tube([[-w-.18,q,-.05],[w+.18,q,-.05]],.032,PW,7) for q in(y-.03,y+h+.05)];[m.tube([[s*(w+.06),y+h*.7,-.05],[s*(w+.3),-.1,-1.1]],.035,PW,7) for s in(1,-1)]
    m.box(-w,y,-.02,w,y+h,.0,(CLOTH,'#ece6d6'),.004,.4);cy=y+h*.52;m.box(-w+.05,y+.05,.0,w-.05,y+h-.05,.003,(CLOTH,'#e6dfcc'),0,.4);m.box(-a,cy-c/2,.003,a,cy+c/2,.008,(CLOTH,'#1c1a18'),.001,.4)
    for q,mat in((.10,'#1c1a18'),):[m.box(-w+.03,yy-.02,.003,w-.03,yy+.02,.006,(CLOTH,mat),0,.4) for yy in(y+.06,y+h-.06)]
    arrow=lambda x,yy,z,d,e:m.tube([[x,yy,z],[x+d,yy+e,z+.80]],.005,(FINE,'#c8b080'),5) if not lod else None
    for x,yy,d,e in((.08,cy+.1,.03,.10),(-.16,cy-.12,-.04,.12),(.42,cy+.55,.05,.08),(-.48,cy-.6,-.02,.11),(.30,cy-.35,.02,.09)):arrow(x,yy,-.02,d,e)
    for _ in range(9):x=rg.uniform(-2.6,2.6);arrow(x,.62+rg.uniform(0,.5),-1.55,.03,.32)
    for _ in range(6):arrow(rg.uniform(-3,3),-.03,rg.uniform(.6,3),.02,.38)
    m.solid(-w-.1,-.12,w+.1,.08,-.3,y+h);m.push(4.7,0,.2,.12);[m.tube([[s*.75,-.3,0],[s*.75,1.75,0]],.04,PW,7) for s in(1,-1)];m.box(-.78,.05,-.02,.78,1.65,.03,(MAT,'#bfa468'),.006,.4);[m.box(-.80,q,.03,.80,q+.04,.05,PW,.004,.6) for q in(.3,1.3)];m.solid(-.8,-.1,.8,.1,-.2,1.6)
    for x,c_ in((-.45,'#a8322a'),(-.1,'#e8e2d0'),(.3,'#26405e')):m.tube([[x,0,-.25],[x+.05,2.1,-.08]],.014,PW,6);m.quad([x+.06,1.62,-.09],[x+.66,1.56,-.16],[x+.68,1.98,-.16],[x+.06,2.06,-.08],(CLOTH,c_),seg=.2);m.quad([x+.66,1.56,-.162],[x+.06,1.62,-.092],[x+.06,2.06,-.082],[x+.68,1.98,-.162],(CLOTH,c_),seg=.2)
    m.pop();return m
def bst(lod): # stand with the candidates' bows and a jar of arrows beside the shooting line
    m=Mesh(1916,lod);m.box(-1.1,.92,-.03,1.1,.98,.03,PW,.005,.7,ax=0);[(m.box(s*1.05-.03,0,-.03,s*1.05+.03,1.08,.03,PW,.005,.6),m.box(s*1.05-.035,0,-.28,s*1.05+.035,.06,.28,PW,.006,.6)) for s in(1,-1)];m.box(-1.05,.10,-.02,1.05,.15,.02,PW,.004,.7,ax=0);m.solid(-1.1,-.2,1.1,.2,-.3,1.1)
    [Sg.bow(m,-.92+i*.30,.62,.06) for i in range(6)];m.lathe([(0,.02),(.12,.02),(.135,.60),(.15,.61),(.13,.0)],(FINE,'#5a2418'),14,1.0,0,.25)
    if not lod:[m.tube([[1.0+.05*math.cos(i),.05,.25+.05*math.sin(i)],[1.0+.11*math.cos(i),.90,.25+.11*math.sin(i)]],.005,(FINE,'#c8b080'),4) for i in range(12)]
    return m
def hay(lod): # figure of straw for the mounted archers and the flail, with a red patch on its breast
    m=Mesh(1902,lod);s=(MAT,'#c2a660');m.lathe([(0,.16),(.5,.14),(1.0,.0)],(EARTH2,'#8a7c5e'),16);m.tube([[0,-.3,0],[0,1.7,0]],.045,PW,7)
    m.lathe([(0,.42),(.25,.40),(.24,.6),(.17,.92),(.23,1.22),(.20,1.38),(.07,1.46)],s,20);m.lathe([(.07,1.42),(.13,1.50),(.145,1.62),(.10,1.74),(.03,1.80),(0,1.9)],s,16)
    for t in(1,-1):m.tube([[t*.15,1.32,0],[t*.42,1.18,.03],[t*.62,1.10,.05]],[.085,.07,.05],s,10);m.tube([[t*.60,1.11,.05],[t*.70,1.06,.06]],[.05,.075],(MAT,'#d2bc7a'),8)
    for h,r in((.92,.178),(1.30,.225),(.55,.247),(1.46,.10)):m.lathe([(r,h-.018),(r+.014,h),(r,h+.018)],(CLOTH,'#7a5a34'),18)
    m.push(0,1.10,.218,0,.06);m.box(-.15,-.16,0,.15,.16,.012,(CLOTH,'#a8322a'),.002,.3);m.box(-.05,-.06,.012,.05,.06,.016,(CLOTH,'#1c1a18'),0,.3);m.pop()
    if not lod:
        pr=proto(lambda q:q.tube([[0,0,0],[0,.10,.03],[0,.2,.09]],.004,(MAT,'#d6c284'),4),'hayst');O=[(.24*math.cos(t),.43,.24*math.sin(t)) for t in np.linspace(0,6.2,22)];m.scatter(pr,[rotm(m.rg.uniform(0,6),PI+m.rg.uniform(-.3,.3)) for _ in O],O,.2)
        for x,y,d in((.06,1.12,.05),(-.12,.98,-.06)):m.tube([[x,y,.18],[x+d,y+.10,.95]],.005,(FINE,'#c8b080'),5)
    m.solid(-.3,-.25,.3,.25,-.3,1.7);return m
def cab(lod): # field of cabbages: ridges a stride apart, two rows on each
    m=Mesh(1903,lod);rg=m.rg;L=9.4;n=6
    for i in range(n):
        x=(i-(n-1)/2)*1.2;U_=(-.52,-.36,0,.36,.52);G=np.array([[[x+u,.17*max(0,1-(abs(u)/.52)**3)-.03,z] for u in U_] for z in np.linspace(-L/2,L/2,3 if lod else 12)]);m.grid(G,G[...,[0,2]]/1.6,(EARTH2,'#6e5a40'))
        if lod:m.box(x-.38,.08,-L/2+.15,x+.38,.33,L/2-.15,(CLOTH,'#5f8040'),0,1);continue
        Mg.rowof(m,Mg.leafball('cab',26,.20,.22,'#7a9a4a',flat=.6),[(x+q*.24,.12,z+rg.normal(0,.05)) for q in(1,-1) for z in np.arange(-L/2+.3,L/2-.2,.52) if rg.random()>.05],(.85,1.35))
    return m
def awn(lod): # awning for the examiners: a white cloth on poles held by ropes, mats, a table with the lists
    m=Mesh(1904,lod);W,D,H=2.6,1.9,2.55;U,V=np.meshgrid(np.linspace(-1,1,5 if lod else 17),np.linspace(-1,1,5 if lod else 13),indexing='ij');Y=H-.20*(1-U**2)*(1-V**2)-.05*np.abs(np.sin(U*V*3));P=np.stack([U*W*1.08,Y,V*D*1.08],-1);T=np.stack([U*W,V*D],-1)/1.4;m.grid(P,T,(CLOTH,'#e8e2d2'),flip=True);m.grid(P-[0,.012,0],T,(CLOTH,'#d8d2c0'))
    for s in(1,-1):
        for t in(1,-1):m.tube([[s*W,-.3,t*D],[s*W,H+.18,t*D]],.045,PW,8);m.tube([[s*W,H+.02,t*D],[s*(W+1.25),.02,t*(D+.95)]],.010,(CLOTH,'#c8b080'),5);m.tube([[s*(W+1.25),-.1,t*(D+.95)],[s*(W+1.30),.22,t*(D+1.0)]],.022,PW,6);m.solid(s*W-.06,t*D-.06,s*W+.06,t*D+.06,-.3,H)
    m.box(-2.1,0,-1.5,2.1,.014,1.3,(MAT,'#c8b078'),.003,.5);m.box(-1.5,.014,-1.3,1.5,.024,.1,(CLOTH,'#7a2c2c'),.003,.5);table(m,0,.35,.014,1.7,.55,.36,'#5a2a1a');m.box(-.6,.376,.18,.1,.388,.52,(HANJI,'#ece2c8'),.003);m.box(.25,.376,.22,.55,.40,.44,(STONE,'#26221e'),.006);[m.tube([[.65+.05*i,.385,.22],[.65+.05*i,.385,.48]],.008,(FINE,'#9a7a4a'),6) for i in range(2)]
    [m.box(x-.3,.024,-.95,x+.3,.09,-.35,(CLOTH,c),.03,.3) for x,c in((-.95,'#2a4a6a'),(0,'#2f5a46'),(.95,'#2a4a6a'))];return m
# ---- Yeomchocheong, the saltpetre works
def eth(lod): # shed for the earth scraped from under old floors and eaves, kept dry; ashes of oak and mugwort beside it
    def g(m,X,Z,b):
        heap(m,X[1]-.1,-.5,2.05,1.5,1.25,SOIL,b);heap(m,X[2]+1.3,-.7,1.1,1.1,.62,(EARTH2,'#a8a49a'),b);[Go.basket(m,x,z,.30,.24,b,f) for x,z,f in((X[0]+.5,1.35,SOIL),(X[2]+.2,1.4,None),(X[2]+.85,1.3,(EARTH2,'#a8a49a')))];shov(m,X[1]+.9,b+.25,.75,.4);shov(m,X[2]+1.9,b+.25,.45,-.6)
        bits(m,'clod',SOIL,40,lambda r:(X[1]-.1+r.normal(0,1.0),b+.03,r.uniform(.7,1.8)),.07);m.box(X[2]+.05,b,Z[0]+.12,X[2]+.16,b+1.1,1.2,PW,.006,.8)
    return rng(lod,1905,lambda s,i:None if s=='F' else V_,g,back=(0,2),steps=((0,1.8),(1,1.8),(2,1.8)))
def lye(lod): # the washing of the earth: bamboo screens over great jars, earth heaped on them, boiling water poured on, the lye dripping through
    def g(m,X,Z,b):
        for i in range(5):
            x=X[0]+.85+i*1.38;z=-.85+.12*(i%2);h=.92;Go.jar(m,x,z,h,b,CLAYJ,False);r=.52
            m.lathe([(r*.98,h+.0),(r,h+.02),(r,h+.05),(0,h+.05),(0,h+.02),(r*.9,h+.0)],BAM,24,x,b,z)
            if not lod:[m.tube([[x+q,b+h+.055,z-math.sqrt(max(0,r*r-q*q))],[x+q,b+h+.055,z+math.sqrt(max(0,r*r-q*q))]],.010,BAM,5) for q in np.linspace(-r*.92,r*.92,13)]
            if i!=3:m.lathe([(0,h+.40),(.12,h+.37),(.30,h+.20),(.43,h+.06)],(SOIL[0],'#6e5c44' if i%2 else '#7a684c'),20,x,b,z,wob=.04)
            m.solid(x-.45,z-.45,x+.45,z+.45,b-1,b+1.2)
        tub(m,X[0]+1.4,.95,b,.42,.44,W8);tub(m,X[1]+1.0,1.05,b,.36,.40,(GLAZE,'#4a3a1c'));tub(m,X[2]+1.5,1.0,b,.42,.44,W8);m.push(X[1]+1.0,b+.38,1.05,.6);m.tube([[0,.02,0],[.1,.30,.75]],.016,PW,6);m.lathe([(0,-.06),(.07,-.05),(.09,.03),(.08,.03),(.06,-.03),(0,-.04)],(FINE,'#b08a50'),12);m.pop()
        Go.basket(m,X[2]+.35,1.25,.30,.24,b,SOIL)
    return rng(lod,1906,lambda s,i:None if s=='F' else V_,g,back=(0,1,2),steps=((0,1.8),(1,1.8),(2,1.8)))
def big(m,x,z,y,fill,a=0,fire=True): # great iron cauldron walled into its clay hearth
    m.push(x,y,z,a);m.box(-1.0,0,-.95,1.0,.82,.95,(EARTHW,'#a08a6c'),.07,.5);m.lathe([(0,.80),(.62,.86),(.74,.90),(.82,.98),(.88,.99),(.88,.95),(.80,.86),(.80,.80)],IRN,30);m.lathe([(0,.885),(.70,.905)],fill,24);[m.box(s*.86-.05,.955,-.09,s*.86+.12*s+.05,.985,.09,IRN,.006) for s in(1,)]
    m.box(-.27,.03,.92,.27,.46,.962,(STONE,'#15110e'),.02);m.solid(-1.0,-.95,1.0,.95,-.5,.95)
    if fire and not m.lod:pr=proto(lambda q:q.box(-.05,-.03,-.04,.05,.03,.04,(STONE,'#ffffff'),.012),'coal');O=[(m.rg.uniform(-.23,.23),.06+m.rg.uniform(0,.07),.965+m.rg.uniform(0,.12)) for _ in range(36)];m.scatter(pr,[rotm(m.rg.uniform(0,6),m.rg.uniform(0,3)) for _ in O],O,.1,cols=[np.array([2.4,.45,.06]) if m.rg.random()<.5 else lin('#2a2624') for _ in O]);[m.tube([[-.15+.15*k,.12,.95],[-.2+.2*k,.10,1.55]],.035,PW,6) for k in range(3)]
    m.pop()
def bol(lod): # boiling house, built high and wide against fire: three great cauldrons, a trough, a tank of water, wood
    X=bay(5,14.5,1.06);Z=np.array([-3.3,3.3]);f=lambda s,i:None if s=='F' and i in(1,2,3) else (dict(style='bars',low=.3) if s=='F' or(s=='B' and i in(1,3)) else V_)
    def g(m,X,Z,b):
        for i,(c,fl) in enumerate(((1,(GLAZE,'#4a3418')),(2,(GLAZE,'#5a4424')),(3,(GLAZE,'#c8c0a8')))):big(m,(X[c]+X[c+1])/2,-1.4,b,fl,0,i<3)
        m.box(X[0]+.35,b,Z[0]+.45,X[0]+1.75,b+.85,Z[0]+2.9,(PLANK,'#8a6a48'),.02,.7);m.quad([X[0]+.45,b+.857,Z[0]+2.8],[X[0]+1.65,b+.857,Z[0]+2.8],[X[0]+1.65,b+.857,Z[0]+.55],[X[0]+.45,b+.857,Z[0]+.55],W8);m.solid(X[0]+.35,Z[0]+.45,X[0]+1.75,Z[0]+2.9,b-1,b+.9)
        Hs.firewood(m,X[4]+1.6,Z[0]+.55,2.2,1.5) if not lod else m.box(X[4]+.5,b,Z[0]+.3,X[4]+2.6,b+1.4,Z[0]+.8,(PLANK,'#9a7a54'),0,.6);m.box(X[4]+.55,b,.4,X[5]-.4,b+.10,1.7,(PLANK,'#8a6a48'),.02,.6)
        tub(m,X[4]+1.0,.9,b+.1,.38,.42,(GLAZE,'#5a4424'));tub(m,X[4]+1.95,1.1,b+.1,.34,.38,SALT,.7);tub(m,X[1]+.2,1.3,b,.36,.40,W8);tub(m,X[3]+.1,1.5,b,.36,.40,W8)
        for x,a in((X[2]-.2,.3),(X[3]+.1,-.4)):m.push(x,b+.95,-1.3,a,-.45);m.tube([[0,0,0],[0,1.9,0]],.020,PW,7);m.lathe([(0,-.10),(.10,-.09),(.13,.02),(.12,.02),(.09,-.07),(0,-.08)],IRN,14);m.pop()
        heap(m,X[1]+.1,2.1,.5,.4,.12,(EARTH2,'#8a8478'),b,.02)
    return pav(lod,1907,X,Z,.30,.32,3.95,.19,f,'gab',.75,1.05,boards=[],steps=(('F',0,7.6),),ceil=False,furn=g)
def coo(lod): # cooling house: basins of coarse earthenware on shelves, needles of saltpetre grown overnight; jars, a balance, straw sacks ready for the powder makers
    def g(m,X,Z,b):
        for x0,x1 in((X[0]+.2,X[1]-.12),(X[1]+.12,X[2]-.12)):
            for q in(.30,.85,1.40):m.box(x0,b+q,Z[0]+.2,x1,b+q+.045,Z[0]+.95,PW,.005,.7,ax=0)
            [m.box(x-.035,b,z-.035,x+.035,b+1.75,z+.035,PW,.005,.7) for x in(x0+.03,x1-.03) for z in(Z[0]+.24,Z[0]+.91)]
            if lod:continue
            for j,q in enumerate((.345,.895,1.445)):
                for i in range(4):
                    x=x0+.32+i*(x1-x0-.62)/3;z=Z[0]+.57;m.lathe([(0,.0),(.13,.0),(.235,.13),(.25,.13),(.25,.145),(.225,.145),(.13,.03),(0,.03)],CLAYJ,18,x,b+q,z);m.lathe([(0,.075),(.17,.085)],(GLAZE,'#8a7a58') if (i+j)%4==3 else SALT,14,x,b+q,z)
            pr=proto(lambda q:q.box(-.004,0,-.004,.004,.07,.004,SALT,.001),'needle');O=[(x0+.32+i*(x1-x0-.62)/3+m.rg.normal(0,.07),b+q+.07,Z[0]+.57+m.rg.normal(0,.07)) for q in(.345,.895,1.445) for i in range(4) for _ in range(9)];m.scatter(pr,[rotm(m.rg.uniform(0,6),m.rg.uniform(-.9,.9)) for _ in O],O,.05)
        [Go.jar(m,X[2]+.5+i*.68,Z[0]+.5,.68,b,CLAYJ) for i in range(3)];sacks(m,X[2]+1.1,.75,b,1,1,2);table(m,X[1]+1.1,.9,b,1.4,.6,.42,'#7a5236')
        if not lod:m.lathe([(0,.0),(.16,.0),(.19,.07),(.17,.07),(.14,.015),(0,.015)],(FINE,'#a07a50'),18,X[1]+.8,b+.42,.9);heap(m,X[1]+.8,.9,.15,.15,.09,SALT,b+.44,.01,False);m.tube([[X[1]+1.15,b+.44,.75],[X[1]+1.15,b+.46,1.15]],.010,(FINE,'#5a3018'),6);m.lathe([(0,0),(.08,.01),(.10,.03)],(BRONZE,'#c8a24e'),14,X[1]+1.4,b+.43,.9)
        Go.basket(m,X[0]+.5,1.1,.28,.24,b,SALT)
    return rng(lod,1908,lambda s,i:OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def vat(lod): # wooden tank against fire, buckets with ropes, hooks on long poles
    m=Mesh(1909,lod);w=(PLANK,'#8a6a48');m.box(-1.5,.12,-.65,1.5,.98,.65,w,.02,.7,ax=0);[m.box(x-.07,0,-.78,x+.07,1.06,.78,(PLANK,'#6e5236'),.012,.6) for x in(-1.1,0,1.1)];m.quad([-1.40,.985,.55],[1.40,.985,.55],[1.40,.985,-.55],[-1.40,.985,-.55],W8);m.solid(-1.55,-.8,1.55,.8,-.3,1.0)
    tub(m,-1.9,.7,0,.19,.28,None);tub(m,-2.0,.15,0,.19,.28,W8);[m.push(1.85+.12*i,0,-.1+.2*i,PI/2,-.16) or m.tube([[0,0,0],[0,2.6,0]],.020,PW,7) or m.tube([[0,2.6,0],[0,2.72,.02],[.0,2.70,.14],[0,2.60,.18]],.012,IRN,6) or m.pop() for i in range(3)];return m
# ---- Hadogam
def barrel(q):q.tube([[0,0,0],[0,1.04,0]],[.019,.015],(BRONZE,'#6c6862'),10);q.box(-.014,.02,-.026,.014,.05,-.012,(BRONZE,'#6c6862'),.002)
def brl(lod): # where the barrels were bored: a barrel clamped to the bench, a long bit turned by a hand wheel, others waiting in the rack
    def g(m,X,Z,b):
        w=(PLANK,'#80603e')
        for i in(0,1):
            x=(X[i]+X[i+1])/2+.0;m.box(x-.22,b+.62,-1.55,x+.22,b+.72,1.35,w,.012,.7,ax=2);[m.box(x+s*.16-.05,b,z-.05,x+s*.16+.05,b+.62,z+.05,w,.008,.6) for s in(1,-1) for z in(-1.4,-.1,1.2)]
            m.tube([[x,b+.80,-1.35],[x,b+.80,-.30]],[.019,.016],(BRONZE,'#6c6862'),10);[m.box(x-.09,b+.72,z-.05,x+.09,b+.86,z+.05,(PLANK,'#5a4430'),.008,.5) for z in(-1.2,-.55)];m.tube([[x,b+.80,-.45],[x,b+.80,.95]],.008,(BRONZE,'#a8a8a4'),7);m.box(x-.06,b+.72,.40,x+.06,b+.86,.48,(PLANK,'#5a4430'),.006,.5)
            m.push(x,b+.80,.95);m.push(0,0,0,0,PI/2);m.lathe([(.36,-.02),(.41,-.02),(.41,.02),(.36,.02),(.36,-.02)],w,26);m.lathe([(0,-.05),(.05,-.05),(.05,.05),(0,.05)],w,12);m.pop();[(m.push(0,0,0,0,0,t*PI/2+.3),m.box(-.02,.03,-.014,.02,.38,.014,w,.004),m.pop()) for t in range(4)];m.tube([[.27,.27,.02],[.27,.27,.18]],.014,(FINE,'#8a6a48'),7);m.pop();m.solid(x-.3,-1.6,x+.3,1.4,b-1,b+1.0)
            bits(m,'swarf',(BRONZE,'#8a8680'),24,lambda r:(x+r.normal(0,.22),b+.01,r.uniform(.2,1.4)),.018)
        [m.box(X[2]+.2,b+q,Z[0]+.16,X[3]-.2,b+q+.06,Z[0]+.40,PW,.005,.8,ax=0) for q in(.06,.92)];X_=np.arange(X[2]+.32,X[3]-.25,.115);m.scatter(proto(barrel,'barrel'),[rotm(0,-.06)]*len(X_),[(x,b+.12,Z[0]+.36) for x in X_],.1) if not lod else m.box(X[2]+.3,b+.1,Z[0]+.25,X[3]-.3,b+1.1,Z[0]+.31,(BRONZE,'#6c6862'),0,1)
        table(m,X[2]+1.2,.7,b,1.6,.6,.62,'#7a5236');[m.tube([[X[2]+.6+.28*i,b+.635,.52],[X[2]+.66+.28*i,b+.635,.88]],.010,(BRONZE,'#9a9a96'),6) for i in range(5)];tub(m,X[2]+.4,1.45,b,.24,.30,W8)
    return rng(lod,1910,lambda s,i:None if s=='F' and i<2 else OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.6),(1,1.6),(2,1.3)))
def stock_(q):q.poly([(-.03,0),(.05,.0),(.04,.16),(.024,.30),(.022,1.18),(-.012,1.18),(-.02,.32),(-.045,.18)],.036,(FINE,'#a8703c'),.006)
def stk(lod): # joiners of the musket department: stocks of oak half cut, a saw, planes, shavings; finished matchlocks at the wall
    def g(m,X,Z,b):
        Hs_=(PLANK,'#a8845a')
        for x in(X[0]+1.2,X[1]+1.2):
            m.box(x-.95,b+.40,-.45,x+.95,b+.50,.15,Hs_,.012,.7,ax=0);[m.box(x+s*.8-.05,b,-.35,x+s*.8+.05,b+.40,.05,Hs_,.008,.6) for s in(1,-1)];m.solid(x-.95,-.45,x+.95,.15,b-1,b+.5)
            for i in range(3):m.push(x-.55+.1*i,b+.52,-.32+i*.17,0,0,-PI/2);m.scatter(proto(stock_,'stock'),[np.eye(3)],[(0,0,0)],.15);m.pop()
        bits(m,'shav',(FINE,'#d8b888'),130,lambda r:(r.uniform(X[0]+.3,X[2]-.3),b+.012,r.normal(.45,.45)),.045)
        if not lod:m.scatter(proto(stock_,'stock'),[rotm(0,-.12)]*13,[(X[0]+.35+i*.16,b+.02,Z[0]+.42) for i in range(13)],.2)
        [m.box(X[1]+.2+.0*i,b+.06*i,Z[0]+.2,X[2]-.3,b+.05+.06*i,Z[0]+.2+.3+.05*(i%2),(PLANK,'#b08c60'),.006,.6,ax=0) for i in range(8)]
        Db.Gw.mrack(m,X[2]+.2,X[3]-.2,Z[0]+.34,b);table(m,X[2]+1.2,.6,b,1.5,.6,.38,'#7a5236');[m.box(X[2]+.7+.22*i,b+.38,.45,X[2]+.82+.22*i,b+.42,.70,(BRONZE,'#b89a4c'),.006,.3) for i in range(4)]
    return rng(lod,1911,lambda s,i:None if s=='F' and i<2 else OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.6),(1,1.6),(2,1.3)))
def pow_(lod): # powder mill: three treadle mortars; saltpetre, willow charcoal and sulphur pounded wet, sieved
    def g(m,X,Z,b):
        w=(PLANK,'#86683f')
        for i in range(3):
            x=(X[i]+X[i+1])/2-.1;up=.20 if i==1 else .02;m.lathe([(.30,-.02),(.34,.04),(.30,.10),(.22,.10),(.16,-.02),(0,-.05)],(GRAN,'#b8b0a4'),22,x,b,.95);m.lathe([(0,.0),(.17,.02)],COAL,16,x,b,.95)
            m.push(x,b+.42,-.15,0,-up);m.beam([0,0,-1.55],[0,0,1.25],.15,.13,w,.012);m.box(-.17,.06,-1.55,.17,.10,-1.15,w,.008,.5);m.tube([[0,.02,1.10],[0,-.40,1.10]],[.055,.075],(PLANK,'#5a4430'),10);m.pop()
            [m.box(x+s*.17-.04,b,-.21,x+s*.17+.04,b+.56,-.09,w,.008,.5) for s in(1,-1)];m.tube([[x-.24,b+.42,-.15],[x+.24,b+.42,-.15]],.028,PW,8);m.solid(x-.2,-1.6,x+.2,1.3,b-1,b+.6)
            [m.tube([[x+s*.55,b,-1.35],[x+s*.55,b+1.15,-1.35]],.03,PW,7) for s in(1,-1)] if i!=1 else None;m.tube([[x-.6,b+1.10,-1.35],[x+.6,b+1.10,-1.35]],.03,PW,7) if i!=1 else None
        for x,z,f in((X[0]+.35,1.5,COAL),(X[1]+.15,1.55,(GRAN,'#e0c040')),(X[2]+.1,1.5,SALT)):tub(m,x,z,b,.24,.26,f)
        tub(m,X[3]-.4,-1.5,b,.30,.36,W8);m.lathe([(.26,0),(.27,.09),(.25,.09),(.24,.01),(0,.012)],(FINE,'#c8a468'),22,X[2]+1.95,b,1.45)
    return rng(lod,1912,lambda s,i:None if s=='F' else V_,g,back=(0,1,2),steps=((0,1.7),(1,1.7),(2,1.7)))
def mag(lod): # powder magazine: thick walls of stone, small barred openings, a low door with a lock; kegs and jars on planks clear of the floor
    def g(m,X,Z,b):
        m.box(X[0]+.3,b,Z[0]+.3,X[3]-.3,b+.16,Z[0]+1.5,(PLANK,'#8a6a48'),.01,.7,ax=0);[m.lathe([(0,0),(.20,0),(.24,.29),(.20,.58),(0,.58)],(PLANK,'#7a5a3a'),18,X[0]+.65+.55*i,b+.16+.59*k,Z[0]+.62) for i in range(11) for k in range(2)];[Go.jar(m,X[0]+.7+.8*i,Z[0]+1.25,.55,b+.16,CLAYJ) for i in(0,1,6,7)]
    m=rng(lod,1913,lambda s,i:OP if s=='F' and i==1 else V_,g,back=(0,1,2),steps=((1,1.4),));rg=m.rg;hc=.46+2.2
    for s in(1,-1): # a second face of stone up to the eaves
        for x0,x1,sd in((-3.58,-1.32,1),(1.32,3.58,1)) if s>0 else((-3.58,3.58,-1),):m.push((x0+x1)/2,0,s*2.24,0 if s>0 else PI);h=(x1-x0)/2;(hwabang(m,-h,h,.46,hc,.06,rg) if not lod else m.box(-h,.46,-.05,h,hc,.14,(GRAN,'#aca294'),0,.8,ax=0));m.pop()
    return m
def dry(lod): # powder in grains drying on mats laid over low frames, far from every fire; wooden rakes
    m=Mesh(1914,lod);rg=m.rg
    for i in range(3):
        x=(i-1)*2.3;m.push(x,0,0,rg.normal(0,.03));[m.box(s*.9-.04,0,z-.04,s*.9+.04,.34,z+.04,PW,.005,.6) for s in(1,-1) for z in(-1.2,0,1.2)];[m.tube([[s*.9,.36,-1.45],[s*.9,.36,1.45]],.028,PW,7) for s in(1,-1)];m.box(-1.0,.385,-1.45,1.0,.40,1.45,(MAT,'#c4ac70'),.004,.4);U,V=np.meshgrid(np.linspace(-1,1,5 if lod else 15),np.linspace(-1,1,5 if lod else 21),indexing='ij');Y=.402+.022*np.clip(1-np.maximum(np.abs(U),np.abs(V))**6,0,1)*(1+.5*np.sin(V*26));m.grid(np.stack([U*.86,Y,V*1.28],-1),np.stack([U,V],-1)*.8,COAL,flip=True);m.solid(-1.0,-1.45,1.0,1.45,-.3,.42);m.pop()
    m.push(1.15,.42,.4,.2,1.25);m.tube([[0,0,0],[0,1.7,0]],.016,PW,6);m.box(-.28,-.03,-.03,.28,.03,.03,PW,.005,.4);m.pop();return m
def slg(lod): # yard of the smiths: charcoal, slag and broken crucibles, bars of iron
    m=Mesh(1915,lod);heap(m,-1.3,0,1.35,1.05,.80,COAL);heap(m,1.5,.2,1.1,.9,.48,(EARTH2,'#5a4a40'));bits(m,'char',(STONE,'#1c1a19'),120,lambda r:((lambda u,v:(-1.3+u,max(.02,.80*(1-(math.hypot(u/1.35,v/1.05))**1.35)),v))(r.normal(0,.6),r.normal(0,.5))),.09);bits(m,'slag',(STONE,'#4a3f3a'),60,lambda r:((lambda u,v:(1.5+u,max(.02,.48*(1-(math.hypot(u/1.1,v/.9))**1.35)),.2+v))(r.normal(0,.5),r.normal(0,.42))),.11)
    [m.box(-.3+.09*i,.02+.045*(i%2),.95,-.24+.09*i,.06+.045*(i%2),2.0,IRN,.003,.4) for i in range(7)];shov(m,-.1,.28,.5,.9);Go.basket(m,.35,-.8,.32,.26,0,COAL);return m
KIND=dict(sac=sac,bst=bst,tg2=tg2,hay=hay,cab=cab,awn=awn,eth=eth,lye=lye,bol=bol,coo=coo,vat=vat,brl=brl,stk=stk,mag=mag,dry=dry,slg=slg,wod=Sg.wood,rel=Gw.rels,slp=Gw.slp,
 bh=lambda l:nb3(l,'s:訓鍊院'),bd=lambda l:nb3(l,'s:下都監'),bn=lambda l:nb3(l,'s:南小營'),bx=nam_('s:焰硝廳'),bk=nam_('s:東學'))
KIND['pow']=pow_;KIND['mrh']=Gw.mrh
KIND.update(yh=Db.gnd(1960,[(-43.4,-69.4,43.4,-15)],[]),yd=Db.gnd(1961,[(-75.2,-99.2,75.2,94)],[],lambda x,z:(x-75.4)*44.4+(z-50)*25<-60),yn=Db.gnd(1962,[(-48.6,-40.2,49.2,40.2)],[]),yk=Db.gnd(1963,[(-21.2,-23.2,21.2,22.6)],[]))
OWN={k for k in KIND}
KIND.update({k:Db.KIND[k] for k in('gto','gta','gw','ra','rb','rc','rh','rf','frg','bar','wep','can','mig','lou','lob','lof','sta','cmd','smh','dsc','arm','flg','tgt','wel','ogg','w10','w5','w2','prv','nca','hit')})
RAW={'bst','yh','yd','yn','yk','tg2','hay','cab','awn','vat','dry','slg','wod','rel'};DULL={'sac','mrh','bh','bd','bn','bx','bk'};SLIM={'eth','lye','coo','brl','stk','pow','mag','slp'}
KEEP=Db.KEEP+('clod','char','slag','swarf','shav','stock','barrel','needle','hayst','coal','musk')
def build(kind='sac',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR)
    Db.KIND=KIND
    if kind in OWN:Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=RAW,DULL,SLIM,KEEP,set()
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
