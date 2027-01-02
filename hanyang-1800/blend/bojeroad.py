# The Bojewon road outside the East Gate about 1800: the state inn Bojewon with its pavilion and the kitchen for the hungry, herb sellers, the cold spring and the clay dragon of Yongdu, the tomb Wonbin-myo, the temples Yeongdosa and Yeonhwasa, the emptied tomb Yeonguwon, the crossing of the Jungnang stream with a funeral on its way, the eastern infirmary. build(kind, lod). Front of every model is +z.
# Recorded: that Bojewon had a pavilion where retired ministers were feasted, and a T-shaped building of two bays for feeding the hungry; that the hall of Lady Hong lost its front wing in 1786 while the main hall stayed, that the stone was cut anew, the red gate and the stone tigers taken away; that the stones of Yeonguwon were buried on the spot when Crown Prince Sado was moved to Suwon in 1789; an altar for the blue dragon of the east, made of clay, beside Seonnongdan; the spring that was cold in summer and warm in winter; burials were forbidden within ten ri of the city, which ended at the Jungnang stream.
# Guessed: all measures, the words on the stones and on the banner, the form of pavilion, kitchen, spring, altar, dragon, bridge and bier (after later ones), both temple halls inside and out.
from maporoad import *
import maporoad as Mp,sachal as Sa
Bu,Ut,hang=Up.Bu,Up.Ut,Up.hang
EW='#8c7860'
def tufts(m,P,a=.3,b=.7):
    if not m.lod:rowof(m,proto(Hu.tuft,'tuft'),P,(a,b))
# ---- the inn
def npv(lod): # pavilion raised on pillars, open on all sides: a stair of planks behind
    X=[-4.8,-1.6,1.6,4.8];Z=[-2.9,0,2.9];b=1.72;hc=2.7;m=Mesh(3701,lod);rg=m.rg
    def furn(m,X,Z,b):
        y=b+.012;[Up.mat_(m,x,z,y) for x,z in((-3.4,1.1),(-3.4,-.5),(-2.1,.3),(3.2,1.2),(3.9,-.1),(0,1.7),(.9,-1.0))];Up.feast(m,-2.9,.4,y,.15);Up.feast(m,3.1,.3,y,-.2);Bu.sdesk(m,.15,.85,y,0);Ut.paper(m,.0,.05,y,.1)
    pav(lod,3701,X,Z,.02,b,hc,.18,lambda s,i:None if (s,i)==('B',1) else 'rail','hip',out=.8,ov=1.4,lift=.5,figs=3,hr=2.7,steps=(),furn=furn,ground=True,ceil=False,m=m)
    n=7;W=(PLANK,'#8a7050')
    for i in range(n):y=b*(i+1)/(n+1);z=-2.9-.25-.30*(n-i-.5);m.box(-.72,y-.05,z-.16,.72,y,z+.16,W,.01 if not lod else 0,.6,ax=0);m.floor(-.72,z-.17,.72,z+.17,y)
    m.floor(-.72,-3.25,.72,-2.8,b)
    for s in(1,-1):m.box(s*.74-.035,-.1,-5.35,s*.74+.035,.16,-5.05,W,.0);m.push(s*.74,0,-2.98,PI,0);L=2.35;a=math.atan2(b-.05,L);m.tube([[0,b-.06,0],[0,.02,L]],.07,(WOOD,'#7c6244'),n_(m,8,5));m.tube([[0,b+.80,.05],[0,.86,L]],.035,(WOOD,'#7c6244'),6);[m.tube([[0,.02+(b-.06)*(1-t),L*t],[0,.86+(b-.06)*(1-t),L*t+.02]],.03,(WOOD,'#7c6244'),6) for t in(.5,1)];m.pop();m.solid(s*.80-.05,-5.3,s*.80+.05,-2.9,-1,2.4)
    hang(m,'普濟院',b+hc+.10,2.9+.27,.50);return m
def jjh(lod): # the kitchen for the hungry: a cross wing with three cauldrons, in front of it a long roof where the bowls are handed out; the plan makes the letter T
    m=Mesh(3702,lod);rg=m.rg;Ga.shed(m,10.2,4.4,2.75,1.45)
    for i,x in enumerate((-3.3,0,3.3)):Dn.big(m,x,-1.0,0,(FINE,['#d8d2bc','#d4ccb2','#cfc6a8'][i]),0,i!=1)
    zs=(3.6,6.2,8.8);H=2.35
    for z in zs:
        for x in(-1.75,1.75):m.tube([[x,-.4,z],[x,H+.1,z]],.075,LOG,n_(m,9,5));m.solid(x-.1,z-.1,x+.1,z+.1,-1,H)
        m.tube([[-1.95,H+.08,z],[1.95,H+.08,z]],.07,LOG,n_(m,8,5))
    [m.tube([[x,H,2.2],[x,H,9.0]],.07,LOG,n_(m,8,5)) for x in(-1.75,1.75)];m.push(0,0,5.5,PI/2);Nd.thatch(m,6.9,3.5,H+.02,1.15,ov=.6,col='#a8905e');m.pop()
    for z0,z1 in((3.95,5.85),(6.55,8.45)):
        m.box(-.42,.0,z0+.15,-.30,.66,z0+.27,(WOOD,'#8a7052'),0);m.box(.30,.0,z0+.15,.42,.66,z0+.27,(WOOD,'#8a7052'),0);m.box(-.42,.0,z1-.27,-.30,.66,z1-.15,(WOOD,'#8a7052'),0);m.box(.30,.0,z1-.27,.42,.66,z1-.15,(WOOD,'#8a7052'),0);m.box(-.48,.66,z0,.48,.72,z1,(PLANK,'#a08660'),.01 if not lod else 0,.6,ax=2);m.solid(-.48,z0,.48,z1,-1,.72)
        if not lod:O=[(-.32+.21*(i%4)+rg.normal(0,.012),.72,z0+.16+.21*(i//4)+rg.normal(0,.012)) for i in range(32) if rg.random()<.86];m.scatter(proto(lambda q:q.lathe([(.045,0),(.075,.02),(.095,.075),(.086,.075),(.07,.045),(0,.042)],(GLAZE,'#ffffff'),14),'gbowl'),[rotm(rg.uniform(0,6))*rg.uniform(.95,1.1) for _ in O],O,.06,cols=[lin(rg.choice(['#d8d8cc','#c8c4b2','#b8ae98','#8a6a4c'])) for _ in O])
    Mk.ki(m,4.5,1.2,.0,None,.4) if not lod else None;jars(m,[(-4.5,0,.7,.86,0),(-4.5,0,1.5,.74,0)]);[Go.sack(m,4.45,-.3+.55*i,0) if hasattr(Go,'sack') else m.box(4.1,0,-.5+.62*i,4.8,.42,.02+.62*i,(CLOTH,'#d8ccb0'),.10 if not lod else 0,.5) for i in range(2)];m.solid(4.0,-.6,4.9,.8,-1,.5)
    m.lathe([(.30,0),(.34,.20),(.36,.44),(.33,.44),(.31,.36),(0,.34)],(WOOD,'#8a7052'),n_(m,18,9),1.65,0,.6);m.solid(1.3,.25,2.0,.95,-1,.44);return m
ROOT=['#b89a68','#a88a5c','#c8ac7c','#8c6c48','#9c7c54'];LEAFY=['#7a8450','#8c8a54','#6a7444','#9a8c5c','#8a6a4a']
def hbs(lod,seed=3703): # herbs from the hills of Gyeonggi and Gangwon laid out on straw mats: roots tied in bundles, dried stalks on a pole, baskets, a hand scale
    m=Mesh(seed,lod);rg=m.rg;Mk.matg(m,-2.1,-.05,-.75,.85);Mk.matg(m,.05,2.1,-.70,.9)
    def rootb(q): # a handful of long roots tied at the neck, their tails loose
        r=np.random.default_rng(4)
        for i in range(8):a=r.uniform(0,6.28);d=.030*math.sqrt(r.random());w=r.normal(0,.05);q.tube([[-.13,d*math.cos(a)+.035,d*math.sin(a)],[-.05,d*math.cos(a)*1.1+.035,d*math.sin(a)*1.3],[.05,.022+.01*math.cos(a),d*math.sin(a)*2.2+w*.4],[.16+r.normal(0,.03),.010,d*math.sin(a)*3+w]],[.013,.017,.010,.002],(EARTH2,'#ffffff'),6)
        q.tube([[-.075,.035+.046*math.cos(t),.046*math.sin(t)] for t in np.linspace(0,6.28,11)],.005,(MAT,'#c8b070'),5)
    O=[];M=[];C=[];H=[];K=[];D_=[]
    for x0,z0,c in((-1.72,-.42,0),(-1.72,.30,3),(.50,.42,2)): # roots, two rows with their heads together
        for i in range(5):
            for s_ in(1,-1):
                for k in range(2 if i%4 else 1):O.append((x0+s_*.17+rg.normal(0,.01),.028+.055*k,z0+.115*(i-2)+.03*k));M.append(rotm(0 if s_>0 else PI)@rotm(rg.normal(0,.07)));C.append(lin(ROOT[c]))
    for x0,z0,r_,c in((-.98,-.40,.27,['#e0d0ac','#d4c094','#e8dcc0']),(-.98,.34,.25,['#8a5a3a','#a06a44','#744a30']),(-.34,-.42,.24,['#6c6a3c','#82804c','#9a9258']),(1.20,.38,.27,['#c89a4a','#d8b060','#b8863c'])): # heaps: slices of root, bark, leaves
        m.lathe([(r_*.96,.022),(r_*.6,.085),(0,.135)],(EARTH2,c[0]),n_(m,18,9),x0,0,z0,wob=.04)
        for _ in range(0 if lod else 150):t=rg.uniform(0,6.28);q=math.sqrt(rg.random())*r_*1.08;H.append((x0+q*math.sin(t),.03+.115*max(0,1-q/r_),z0+q*math.cos(t)));K.append(rotm(rg.uniform(0,6),rg.normal(0,.45),rg.normal(0,.45))*rg.uniform(.7,1.3));D_.append(lin(rg.choice(c)))
    if not lod:m.scatter(proto(rootb,'hroot'),M,O,.14,cols=C);m.scatter(proto(lambda q:q.lathe([(.020,-.003),(.024,0),(.018,.004),(0,.004)],(EARTH2,'#ffffff'),8),'hslice'),K,H,.14,cols=D_)
    else:[m.box(x-.33,.02,z-.28,x+.33,.10,z+.28,(EARTH2,ROOT[c]),.0) for x,z,c in((-1.72,-.42,0),(-1.72,.30,3),(.50,.42,2))]
    for i,(x,z) in enumerate(((.35,-.42),(.95,-.42),(1.60,-.35),(-.35,.35))):
        Go.basket(m,x,z,.24,.20,0);m.lathe([(.22,.15),(.15,.24),(0,.28)],(EARTH2,['#9a5a3a','#c8b078','#5a4a38','#8a8a58'][i]),12,x,.0,z,wob=.03)
    for x in(-1.9,1.9):m.tube([[x,-.2,-1.0],[x*1.01,1.75,-1.02]],.03,LOG,6);m.solid(x-.05,-1.06,x+.05,-.95,-1,1.7)
    m.tube([[-2.1,1.66,-1.02],[2.1,1.68,-1.02]],.028,LOG,7)
    def bunch(q): # dried stalks hung head down
        r=np.random.default_rng(6);q.tube([[.0,.0,0],[0,-.05,0]],.016,(MAT,'#c8b070'),6)
        for i in range(13):
            a=r.uniform(0,6.28);d=r.uniform(.03,.13);h=r.uniform(.75,1.);q.tube([[.008*math.cos(a),.04,.008*math.sin(a)],[d*.5*math.cos(a),-h*.45,d*.5*math.sin(a)],[d*math.cos(a),-h,d*math.sin(a)]],[.006,.005,.003],(WOOD,'#d8ccb0'),4)
            for k in np.linspace(.1,1,7):u=.35+.65*k;q.push(d*u*math.cos(a),-h*u,d*u*math.sin(a),r.uniform(0,6),r.uniform(-.6,.6),r.uniform(2.3,3.9));q.poly([(0,0),(.024,.05),(0,.13),(-.024,.05)],.001,(HANJI,'#ffffff'),0);q.pop()
    X_=np.arange(-1.75,1.8,.25)
    if lod:[m.box(x-.06,1.1,-1.06,x+.06,1.62,-.98,(MAT,rg.choice(LEAFY)),0) for x in X_]
    else:m.scatter(proto(bunch,'hbunch'),[rotm(rg.uniform(0,6))@np.diag([1,rg.uniform(.45,.68),1]) for _ in X_],[(x,1.66,-1.02) for x in X_],.1,cols=[lin(rg.choice(LEAFY))*1.15 for _ in X_])
    if not lod:m.tube([[1.55,.14,.55],[2.0,.16,.72]],.009,(WOOD,'#6a4a30'),6);m.lathe([(0,.03),(.10,.035),(.115,.06),(.108,.06),(0,.042)],(BRONZE,'#8a7240'),14,1.55,.0,.62);m.lathe([(0,0),(.03,0),(.026,.05),(.01,.07),(0,.07)],(BRONZE,'#6a5a3a'),9,1.95,.03,.72);Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.uniform(-2.2,2.2),.012,rg.uniform(-1,1.1)) for _ in range(60)],lambda i:rotm(rg.uniform(0,6.28)),(.7,1.2),['#8a8a58','#a8945c','#9a7c54'])
    m.solid(-2.0,-.8,1.95,.62,-1,.26);return m
# ---- Wonbin-myo
def wjj(lod): # the hall after 1786: three bays by two, the porch before it gone; two of its base stones still lie in the grass
    X=[-4.95,-1.83,1.83,4.95];Z=[-2.85,0,2.85];t=.80;b=.84;hc=2.9;m=Mesh(3711,lod);rg=m.rg
    tier(m,-6.05,6.05,-3.95,4.15,t,0,rg,cap=.20);slabs(m,-5.69,-3.59,5.69,3.79,t,rg,.45,col='#8f8f8c')
    def furn(m,X,Z,b):
        y=b+.012;m.box(-1.25,y,-2.35,1.25,y+.42,-1.35,(FINE,'#7a2418'),.02,.6);m.box(-1.15,y+.42,-2.25,1.15,y+.47,-1.45,(CLOTH,'#9a7a3a'),.01,.5);J.table(m,0,-.55,y,2.1,.76,.80,'#1f1512');J.table(m,0,.62,y,.60,.42,.60,'#7a2418');m.lathe([(0,.0),(.07,0),(.10,.04),(.11,.12),(.08,.15),(0,.14)],(BRONZE,'#8a7240'),n_(m,16,8),0,y+.62,.62);[Na.candle(m,s*1.4,.5,y,1.0) for s in(1,-1)];m.lod or Mk.matg(m,-1.3,1.3,1.1,2.1,y)
    pav(lod,3711,X,Z,t,b,hc,.165,lambda s,i:dict(style='door',nl=4,open_=.95 if i==1 else 0,kind='diag',low=.5,tr=0) if s=='F' else dict(style='wall'),'gab',out=1.1,ov=1.3,steps=(),boards=[],ceil=True,furn=furn,ground=False,m=m)
    for s in(1,-1):m.push(s*3.4,0,4.15);stairs(m,1.3,t,0,rg,n=4,cheek=s>0);m.pop()
    for x in(-1.83,1.83):m.lathe([(.34,-.2),(.33,.06),(.24,.10),(0,.10)],(GRAN,'#bdb5a6'),n_(m,14,7),x,0,9.1,wob=.03);m.solid(x-.3,8.8,x+.3,9.4,-1,.1)
    m.floor(-6.05,-3.95,6.05,4.15,t);tufts(m,[(rg.uniform(-2.3,2.3),0,rg.uniform(5.4,10)) for _ in range(70)],.25,.7);return m
def wms(lod): # the small stone beside the mound
    m=Mesh(3712,lod);g=(GRAN,GST);m.box(-.52,-.3,-.37,.52,.26,.37,g,.05 if not lod else 0,.6);m.box(-.25,.26,-.09,.25,1.44,.09,(GRAN,'#b4b0a7'),.02 if not lod else 0,.5);words(m,['元嬪洪氏之墓'],.25,0,1.37,.0912,.185);m.solid(-.5,-.36,.5,.36,-1,1.45);return m
# ---- the temples
def yds(lod): # hall of Yeongdosa, moved here in 1779
    def g(m,X,Z,b,ya):Sa.inside(m,X,Z,b,ya,'ami',('bos','bos'),'ami',0,3.3,1.02,1.1);Sa.cushions(m,[(-1.5,1.2),(1.5,1.2),(-.5,1.9),(.5,1.9)],b+.012);J.drum(m,X[-1]-.95,1.8,b+.02,.28);Sa.bframe(m,X[0]+.95,1.8,b+.012,.5)
    m=Sa.bul(lod,3721,bay(3,8.8,1.15),[-3.3,-1.1,1.1,3.3],.74,2.85,.195,'hip',1,None,g,.5,ov=1.4,hr=2.7,out=1.35,figs=0);hang(m,'永導寺',4.10,3.3+.98,.50)
    if not lod:Sa.SEAL['yds']=(-4.4,4.4,-3.3,3.3,((3.48,3.56),(3.88,3.96)),((2.86,2.94),),());Sa.seal(m,'yds');Sa.halve(m,'yds')
    return m
def yhb(lod): # hall of Yeonhwasa beside Hoemyo: three small bays under a plain gable
    m=Sa.small(3722,'ami','ami',None)(lod);hang(m,'蓮花寺',3.34,2.5+.52,.40)
    if not lod:Sa.SEAL['yhb']=Sa.SEAL['mtd'];Sa.seal(m,'yhb');Sa.halve(m,'yhb')
    return m
# ---- Yongdu
def dragon(m,y): # the blue dragon of clay, coiled in two bends, its head raised toward the east
    t=np.linspace(0,1,64 if not m.lod else 16);x=-1.45+2.75*t;z=.46*np.sin(t*PI*2.35+.5)*(1-.25*t);r=.155*np.interp(t,[0,.12,.5,.82,1],[.12,.55,1.,.92,.72]);yy=y+r*.9+.52*np.clip((t-.80)/.2,0,1)**1.5+.05*np.sin(t*PI*4)**2;C=(EARTHW,'#4f7f88');m.tube(np.c_[x,yy,z],r,C,n_(m,18,9))
    hx,hy,hz=x[-1]+.10,yy[-1]+.06,z[-1];a=math.atan2(-(z[-1]-z[-3]),x[-1]-x[-3]);m.push(hx,hy,hz,a);G=(EARTHW,'#5a8a90')
    m.lathe([(0,-.13),(.11,-.10),(.15,0),(.13,.10),(.07,.17),(0,.19)],G,n_(m,16,8));m.box(.05,-.055,-.085,.36,.045,.085,G,.035 if not m.lod else 0);m.box(.05,-.13,-.07,.29,-.085,.07,(EARTHW,'#a8483a'),.02 if not m.lod else 0);m.box(.05,-.18,-.075,.31,-.13,.075,G,.02 if not m.lod else 0)
    for s in(1,-1):
        m.lathe([(0,0),(.035,.005),(.03,.03),(0,.04)],(EARTHW,'#ece6d4'),8,.10,.08,s*.085);m.tube([[-.03,.13,s*.05],[-.16,.30,s*.10],[-.30,.36,s*.09]],[.026,.018,.008],(EARTHW,'#c8b48a'),7);m.tube([[.34,0,s*.06],[.46,-.03,s*.15],[.50,-.13,s*.22]],[.010,.007,.003],(EARTHW,'#c8b48a'),5);m.tube([[-.08,.02,s*.13],[-.20,-.02,s*.24],[-.32,.06,s*.28]],[.04,.03,.01],(EARTHW,'#3c6a60'),6)
    m.pop()
    if not m.lod: # fins along the back, scales pressed in with a stick
        for i in range(3,60,2):k=(x[i+1]-x[i-1],z[i+1]-z[i-1]);m.push(x[i],yy[i]+r[i]*.90,z[i],math.atan2(-k[1],k[0]));m.poly([(-.045,0),(.045,0),(-.03,.075+.03*math.sin(i))],.012,(EARTHW,'#c89a4a'),0);m.pop()
        O=[];M=[]
        for i in range(5,62):
            for q in np.linspace(-1.25,1.25,7):d=np.array([x[min(i+1,63)]-x[i-1],0,z[min(i+1,63)]-z[i-1]]);d/=np.linalg.norm(d);n_s=np.array([-d[2],0,d[0]]);p=np.array([x[i],yy[i],z[i]])+(n_s*math.sin(q+.2*(i%2))+np.array([0,1,0])*math.cos(q+.2*(i%2)))*r[i]*.985;O.append(p);M.append(rotm(math.atan2(-d[2],d[0]),q)*(.5+r[i]*3.4))
        m.scatter(proto(lambda q:q.lathe([(.030,-.004),(.026,.008),(0,.012)],(EARTHW,'#ffffff'),7),'dscale'),M,O,.16,cols=[lin(m.rg.choice(['#56889a','#4a7a84','#6496a0'])) for _ in O])
    for i,s in((int(len(t)*.33),1),(int(len(t)*.33)+1,-1),(int(len(t)*.68),1),(int(len(t)*.68)+1,-1)):
        m.tube([[x[i],yy[i],z[i]+s*.08],[x[i]+.10,yy[i]+.03,z[i]+s*.28],[x[i]+.20,y+.03,z[i]+s*.36]],[.06,.045,.035],C,n_(m,9,5));[m.tube([[x[i]+.20,y+.03,z[i]+s*.36],[x[i]+.30,y+.015,z[i]+s*.36+q]],[.022,.006],(EARTHW,'#c8b48a'),5) for q in(-.07,0,.07)]
def cdr(lod): # altar for rain: a low square of beaten earth, the dragon, jars of water with willow twigs, a table
    m=Mesh(3731,lod);rg=m.rg;h=.62;u=2.9
    for k,(a,y0,y1) in enumerate(((u,-.4,h*.5),(u-.42,h*.5,h))):m.box(-a,y0,-a,a,y1,a,(EARTH2,'#8f7c5e'),.07 if not lod else 0,.6);m.solid(-a,-a,a,a,-1,y1);m.floor(-a,-a,a,a,y1)
    dragon(m,h);J.table(m,0,1.55,h,1.3,.46,.55,'#3a2418');P=[(s*2.0,h,z,.60,0) for s in(1,-1) for z in(1.9,-1.9)];jars(m,P)
    if not lod:
        [m.lathe([(0,0),(.05,0),(.045,.05),(.10,.07),(.105,.085),(0,.08)],(BRONZE,'#9a7c3c'),12,-.45+.3*i,h+.56,1.55) for i in range(4)];tw=proto(lambda q:[q.tube([[0,0,0],[.06*math.cos(a),.35,.06*math.sin(a)],[.30*math.cos(a),.55+.05*math.sin(a*3),.30*math.sin(a)]],[.006,.005,.002],(WOOD,'#7a7a48'),4) for a in np.linspace(0,5.6,7)]+[q.poly([(0,-.05),(.009,0),(0,.05),(-.009,0)],.001,(HANJI,'#6c8a44'),0) for _ in()],'wtwig')
        m.scatter(tw,[rotm(rg.uniform(0,6)) for _ in P],[(x,y+h_*.9,z) for x,y,z,h_,_ in P]);lf=proto(lambda q:q.poly([(0,-.055),(.010,0),(0,.055),(-.010,0)],.001,(HANJI,'#ffffff'),0),'wleaf');O=[];M=[]
        for x,y,z,h_,_ in P:
            for _ in range(70):a=rg.uniform(0,6.28);q=rg.uniform(.03,.33);O.append((x+q*math.cos(a),y+h_*.9+.30+.28*min(1,q/.3)-rg.uniform(0,.16),z+q*math.sin(a)));M.append(rotm(rg.uniform(0,6),rg.normal(0,.8))*rg.uniform(.8,1.3))
        m.scatter(lf,M,O,.2,cols=[lin(rg.choice(['#6c8a44','#7c9a50','#5c7a3c'])) for _ in O])
    for s,c in((1,'#3f6f8c'),(-1,'#3f6f8c')):m.tube([[s*2.35,h,-1.0],[s*2.35,h+2.9,-1.0]],.028,LOG,6);G=np.array([[[s*2.35-.02+.02*math.sin(v*5+u_*3),h+2.8-v*1.25,-1.0+.62*u_+.05*math.sin(v*4)*u_] for v in np.linspace(0,1,10 if not lod else 3)] for u_ in np.linspace(0,1,8 if not lod else 2)]);m.grid(G,G[...,[2,1]],(CLOTH,c));m.grid(G-np.array([.006,0,0]),G[...,[2,1]],(CLOTH,c),flip=True);m.solid(s*2.35-.05,-1.05,s*2.35+.05,-.95,-1,3)
    tufts(m,[(s*rg.uniform(2.9,3.1),0,rg.uniform(-2.9,2.9)) for s in(1,-1) for _ in range(30)]);return m
def boulder(m,x,y,z,s,c=None):
    c=c or m.rg.choice(['#9a948a','#8c867c','#a8a296'])
    if m.lod:m.box(x-s[0],y-s[1],z-s[2],x+s[0],y+s[1],z+s[2],(STONE,c),0,.5)
    else:Up.block(m,x,y-s[1]*1.0,z,s[0]*1.15,s[1]*2.1,s[2]*1.15,int(m.rg.integers(1,9999)),(STONE,c),n=16);P=m.p[-1];m.u[-1]=np.c_[P[:,0]+.8*P[:,1],P[:,2]+.6*P[:,1]]/1.9
def spg(lod): # the spring: a ring of field stones round clear water, flat stones to kneel on, a lip where it runs over into a trough, gourds
    m=Mesh(3741,lod);rg=m.rg;n=13 if not lod else 9
    for i in range(n):
        a=i*2*PI/n
        if abs((a+PI)%(2*PI)-PI)<.18:continue
        boulder(m,1.05*math.sin(a),.12,1.05*math.cos(a),(.27,rg.uniform(.19,.27),.24))
    m.lathe([(.98,.20),(.6,.20),(0,.20)],(GLAZE,'#22383a'),n_(m,30,14));m.lathe([(.95,.198),(.9,-.1),(0,-.1)],(STONE,'#5a5a50'),n_(m,24,10));m.solid(-1.2,-1.2,1.2,1.1,-1,.34)
    for x,z,w,d in((-1.75,.5,.55,.42),(1.7,.35,.5,.45),(-.9,1.75,.5,.40),(1.05,1.8,.52,.38),(-1.5,-.9,.45,.5)):boulder(m,x,-.03,z,(w,.10,d),'#a39c90');m.floor(x-w*.7,z-d*.7,x+w*.7,z+d*.7,.06)
    m.box(-.14,.02,.86,.14,.17,1.50,(GRAN,'#b0a898'),.03 if not lod else 0,.6);m.box(-.07,.165,.80,.07,.18,1.52,(GLAZE,'#2c4446'),0) # lip
    for a,b,c_,d_ in((-.42,1.52,.42,1.62),(-.42,2.36,.42,2.46),(-.42,1.62,-.32,2.36),(.32,1.62,.42,2.36)):m.box(a,-.1,b,c_,.16,d_,(GRAN,'#b4ac9c'),.02 if not lod else 0,.6)
    m.box(-.33,-.1,1.60,.33,.02,2.38,(GRAN,'#8c867a'),0,.6);m.quad([-.32,.115,2.36],[.32,.115,2.36],[.32,.115,1.62],[-.32,.115,1.62],(GLAZE,'#2a4040'));m.solid(-.45,1.5,.45,2.48,-1,.18)
    if not lod:
        for x,z,a in((-.72,.86,.6),(1.55,.42,2.)):m.push(x,.33 if z>.5 else .08,z,a);m.lathe([(0,0),(.06,.008),(.095,.05),(.10,.085),(.092,.085),(.06,.02),(0,.014)],(FINE,'#b8904c'),14);m.tube([[.09,.07,0],[.20,.09,0],[.28,.085,0]],[.02,.015,.011],(FINE,'#a88040'),7);m.pop()
        P=[((1.35+abs(rg.normal(0,.5)))*math.sin(a),0,(1.35+abs(rg.normal(0,.5)))*math.cos(a)) for a in rg.uniform(.5,5.8,90)];tufts(m,P,.2,.6)
    return m
def gjl(lod): # rope of straw with slips of white paper between two poles: the village keeps its shrine clean for the rite
    m=Mesh(3742,lod);rg=m.rg
    for s in(1,-1):m.tube([[s*1.75,-.3,0],[s*1.70,2.75,0]],.05,LOG,n_(m,8,5));m.solid(s*1.75-.08,-.08,s*1.75+.08,.08,-1,2.7)
    t=np.linspace(-1,1,40 if not lod else 7);y=2.42+.22*t**2
    for q in(0,PI):m.tube(np.c_[t*1.71,y+.016*np.sin(t*60+q),.016*np.cos(t*60+q)],.018,(MAT,'#c8ae6c'),6)
    for x in np.linspace(-1.4,1.4,8):yy=2.42+.22*(x/1.71)**2;m.push(x,yy,0,rg.normal(0,.5));m.poly([(-.035,-.34),(.035,-.32),(.03,-.02),(-.03,-.02)],.002,(HANJI,'#f2eee2'),0);m.pop();m.lod or m.tube([[x+.17,yy,0],[x+.19,yy-.20,.02]],[.012,.003],(MAT,'#c8ae6c'),4)
    return m
# ---- Yeonguwon, emptied
def fnd(lod): # where the hall had stood: the edge of its platform, stones carried off here and there, grass on the floor
    m=Mesh(3751,lod);rg=m.rg
    def edge_(x0,z0,x1,z1):
        L=math.hypot(x1-x0,z1-z0);n=max(1,int(L/1.1));a=math.atan2(-(z1-z0),x1-x0)
        for i in range(n):
            if rg.random()<.26:continue
            t=(i+.5)/n;m.push(x0+(x1-x0)*t,rg.normal(0,.015),z0+(z1-z0)*t,a+rg.normal(0,.03),0,rg.normal(0,.02));m.box(-L/n/2+.01,-.3,-.16,L/n/2-.01,.24,.16,(GRAN,rg.choice(['#b4ac9c','#a8a092','#c0b8a8'])),.025 if not lod else 0,.6);m.pop()
            p=(x0+(x1-x0)*t,z0+(z1-z0)*t);e=L/n/2;m.solid(min(p[0]-abs(math.cos(a))*e,p[0]-.16),min(p[1]-abs(math.sin(a))*e,p[1]-.16),max(p[0]+abs(math.cos(a))*e,p[0]+.16),max(p[1]+abs(math.sin(a))*e,p[1]+.16),-1,.24)
    edge_(-6,-3.9,6,-3.9);edge_(-6,-3.9,-6,3.9);edge_(6,-3.9,6,3.9);edge_(-6,3.9,-2.9,3.9);edge_(2.9,3.9,6,3.9);edge_(-2.9,3.9,-2.9,8.9);edge_(2.9,3.9,2.9,8.9)
    for x in(-4.95,-1.83,1.83,4.95):
        for z in(-2.85,0,2.85):
            if rg.random()<.72 and not(z==0 and abs(x)<2):m.lathe([(.36,-.2),(.35,.13),(.25,.17),(0,.17)],(GRAN,'#bdb5a6'),n_(m,14,7),x,0,z,wob=.03);m.solid(x-.3,z-.3,x+.3,z+.3,-1,.17)
    tufts(m,[(rg.uniform(-5.6,5.6),0,rg.uniform(-3.6,3.6)) for _ in range(260)]+[(rg.uniform(-2.6,2.6),0,rg.uniform(4,8.6)) for _ in range(90)],.3,1.)
    if not lod: # broken tiles
        O=[(rg.uniform(-5.5,5.5),.012,rg.uniform(-3.5,8)) for _ in range(90)];m.scatter(proto(lambda q:q.box(-.07,-.012,-.05,.07,.012,.05,(CLAY,'#ffffff'),0),'tshard'),[rotm(rg.uniform(0,6),rg.normal(0,.2),rg.normal(0,.2))*rg.uniform(.5,1.4) for _ in O],O,.1,cols=[lin(rg.choice(['#6a6c70','#5c5e62','#7a7a78'])) for _ in O])
    return m
def rem(lod): # heap of earth over the buried stones: corners of slabs and the head of a post look out of it
    m=Mesh(3752,lod);rg=m.rg;n=(26,20) if not lod else(8,6);x=np.linspace(-3.6,3.6,n[0]);z=np.linspace(-2.3,2.3,n[1]);b=rg.uniform(0,6,3);H=lambda a,c:max(0,1-((a/3.5)**2+(c/2.2)**2))**.8*(.85+.14*math.sin(a*2.1+b[0])+.10*math.sin(c*3+a+b[1]))
    G=np.array([[[a,H(a,c)-.05,c] for c in z] for a in x]);m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#8a7654'),flip=True);g=(GRAN,'#a8a498')
    for X,Z,a,t,w,l in((-1.3,.5,.4,.35,.42,.9),(1.1,-.3,-.7,.28,.5,1.1),(.2,1.0,1.9,.45,.34,.8)):m.push(X,H(X,Z)-.20,Z,a,.10,t*.8);m.box(-l,-.14,-w,l,.14,w,g,.03 if not lod else 0,.6);m.pop()
    m.push(-2.1,H(-2.1,-.5)-.05,-.5,.9,0,1.15);m.lathe([(0,-.6),(.15,-.6),(.15,.75),(.20,.80),(.13,.86),(.16,.98),(.08,1.10),(0,1.13)],g,n_(m,12,7));m.pop()
    m.solid(-2.8,-1.5,2.8,1.5,-1,.62);tufts(m,[(a,H(a,c)-.06,c) for a,c in zip(rg.uniform(-3.5,3.5,150),rg.uniform(-2.1,2.1,150))],.3,1.);return m
# ---- the crossing
def spb(lod,L=34.): # bridge of brushwood: forked poles in the stream, poles across, twigs and turf on them. Walked along z; its deck lies at y=0
    m=Mesh(3761,lod);rg=m.rg;W=(WOOD,'#8a7658');Z=np.arange(-L/2+1.6,L/2,3.1)
    for z in Z:
        for s in(1,-1):m.tube([[s*1.25,-3.2,z+rg.normal(0,.06)],[s*.98,-.42,z]],[.10,.08],W,n_(m,9,5));m.lod or m.tube([[s*1.02,-.75,z],[s*1.22,-.22,z+.03]],.05,W,6);m.solid(s*1.1-.15,z-.15,s*1.1+.15,z+.15,-4,-.3)
        m.tube([[-1.45,-.34,z],[1.45,-.33+rg.normal(0,.02),z]],.085,W,n_(m,9,5))
    for x in(-.85,-.28,.28,.85):m.tube(np.c_[np.full(12,x)+rg.normal(0,.03,12),np.full(12,-.20),np.linspace(-L/2,L/2,12)],.06,W,n_(m,8,5))
    if lod:m.box(-1.3,-.16,-L/2,1.3,-.04,L/2,(MAT,'#8a7a50'),0,.5)
    else:
        k=int(L/.055);O=[(rg.normal(0,.10),-.10+rg.normal(0,.012),-L/2+(i+.5)*L/k) for i in range(k)];m.scatter(proto(lambda q:q.tube([[-1.35,0,0],[0,.02,.03],[1.35,-.02,0]],[.020,.024,.008],(WOOD,'#ffffff'),5),'btwig'),[rotm(rg.normal(0,.10)+(PI if rg.random()<.5 else 0))@np.diag([rg.uniform(.85,1.15),1,1]) for _ in O],O,.2,cols=[lin(rg.choice(['#7a6a48','#8a7850','#6c5c40','#94845c'])) for _ in O])
    nx,nz=(11,90) if not lod else(4,12);x=np.linspace(-1.08,1.08,nx);z=np.linspace(-L/2-.5,L/2+.5,nz);H=rg.normal(0,.010,(nx,nz));G=np.array([[[a+.03*math.sin(c*2.1)*abs(a),.03-.11*max(0,(abs(a)-.72)/.36)**2+H[i,j]-.02*math.exp(-(a/.22)**2),c] for j,c in enumerate(z)] for i,a in enumerate(x)]);m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#94805c'),flip=True)
    tufts(m,[(s*rg.uniform(.85,1.15),-.03,rg.uniform(-L/2,L/2)) for s in(1,-1) for _ in range(90)],.25,.7);m.floor(-1.25,-L/2-.5,1.25,L/2+.5,.03);[m.solid(s*1.32-.06,-L/2+2,s*1.32+.06,L/2-2,-.6,1) for s in(1,-1)];return m
def gmb(lod): # stone at the edge of the land where nobody may be buried
    m=Mesh(3762,lod);m.box(-.24,-.5,-.14,.24,1.30,.14,(GRAN,'#a8a294'),.06 if not lod else 0,.6);words(m,['禁葬'],.3,0,1.18,.1412,.36);m.solid(-.24,-.16,.24,.16,-1,1.3);rg=m.rg;tufts(m,[(rg.normal(0,.4),0,rg.normal(0,.35)) for _ in range(26)],.3,.8);return m
def sgy(lod): # bier set down on two trestles: long carrying poles, the coffin under a canopy of white and blue cloth, paper flowers, tassels
    m=Mesh(3763,lod);rg=m.rg;W=(WOOD,'#8a6c48');y=.82
    for z in(-1.55,1.55):m.box(-.85,y-.17,z-.07,.85,y-.05,z+.07,(WOOD,'#7c6244'),.01 if not lod else 0,.6,ax=0);[m.tube([[s*.80,-.1,z+q*.25],[s*.62,y-.10,z]],.045,LOG,n_(m,7,5)) for s in(1,-1) for q in(1,-1)]
    for s in(1,-1):m.tube([[s*.58,y+.03,-3.9],[s*.58,y+.03,3.9]],.075,W,n_(m,10,6))
    for z in(-3.4,-2.5,-1.25,1.25,2.5,3.4):m.tube([[-1.15,y+.13,z],[1.15,y+.13,z]],.045,W,n_(m,8,5))
    m.box(-.46,y+.17,-1.18,.46,y+.72,1.18,(CLOTH,'#e6e0cc'),.03 if not lod else 0,.5) # coffin under its cloth
    for z in(-1.3,1.3):
        for s in(1,-1):m.tube([[s*.66,y+.1,z],[s*.66,y+1.32,z]],.03,(FINE,'#2f5a6a'),6)
    Y=y+1.30;k=(13,17) if not lod else(5,5);x=np.linspace(-1,1,k[0]);z=np.linspace(-1,1,k[1]);G=np.array([[[a*.90,Y+.34*(1-abs(a)**1.6)-.02*math.cos(c*9),c*1.58] for c in z] for a in x]);m.grid(G,G[...,[0,2]],(CLOTH,'#eeeadc'),flip=True);m.grid(G-np.array([0,.02,0]),G[...,[0,2]],(CLOTH,'#cfc8b4'))
    def frill(p,q,d): # hanging border
        N=int(40*np.linalg.norm(np.subtract(q,p))/3.2) if not lod else 4;t=np.linspace(0,1,N+1);P=np.array(p)+(np.array(q)-np.array(p))*t[:,None];n=np.array(d,float);w=.022*np.sin(t*N*1.3)
        for c,y0,y1 in(('#35637c',0,-.14),('#eeeadc',-.14,-.30)):A=P+n*w[:,None]+[0,y0,0];B=P+n*(w*1.4)[:,None]+[0,y1,0];S_=np.stack([A,B],1);U=np.stack([np.c_[t*3,0*t],np.c_[t*3,0*t+.3]],1);m.grid(S_,U,(CLOTH,c));m.grid(S_-n*.005,U,(CLOTH,c),flip=True)
    frill((-.90,Y,-1.58),(-.90,Y,1.58),(-1,0,0));frill((.90,Y,1.58),(.90,Y,-1.58),(1,0,0));frill((-.90,Y+.0,1.58),(.90,Y+.0,1.58),(0,0,1));frill((.90,Y,-1.58),(-.90,Y,-1.58),(0,0,-1))
    for z in(1.575,-1.575):m.push(0,Y,z);m.poly([(a*.90,.34*(1-abs(a)**1.6)) for a in np.linspace(-1,1,13)],.01,(CLOTH,'#e4decb'),0);m.pop()
    fl=proto(lambda q:[(q.push(0,.01+.012*k,0,a+k*.5,0,.35+.35*k),q.poly([(0,0),(.05,.03),(.085,.0),(.05,-.03)],.002,(HANJI,'#ffffff'),0),q.pop()) for k in range(3) for a in np.linspace(0,2*PI,8)[:-1]],'pflow');O=[];C=[]
    for s in(1,-1):
        for z_ in(1.58,-1.58):O.append((s*.90,Y+.02,z_));C.append(lin('#c84a3c'));m.tube([[s*.92,Y,z_],[s*.94,Y-.52,z_]],.012,(CLOTH,'#b03a30'),5);m.lathe([(0,0),(.03,-.02),(.045,-.20),(0,-.20)],(CLOTH,'#b03a30'),8,s*.94,Y-.50,z_)
        for q in np.linspace(-1.2,1.2,6):O.append((s*.90,Y+.03,q));C.append(lin(rg.choice(['#e8e2d0','#d88a90','#c8a04a','#5a8a9a'])))
    for q in np.linspace(-1.3,1.3,5):O.append((0,Y+.345,q));C.append(lin(rg.choice(['#c84a3c','#e8e2d0','#d88a90'])))
    if not lod:m.scatter(fl,[rotm(rg.uniform(0,6))*1.3 for _ in O],O,.05,cols=C);[m.tube([[s*.58,y+.10,z],[s*.80,y+.02,z+.05],[s*.93,y-.28,z+.12],[s*.86,y-.42,z+.17],[s*.76,y-.26,z+.14],[s*.66,y-.02,z+.06]],.014,(MAT,'#d8cca4'),5) for s in(1,-1) for z in(-3.3,-2.4,2.4,3.3)]
    m.solid(-.95,-1.6,.95,1.6,-1,2.4);m.solid(-.65,-3.9,.65,3.9,-1,1.1);return m
def mjg(lod): # the red banner with the name of the dead, carried before the bier
    m=Mesh(3764,lod);m.tube([[0,-.3,0],[0,3.5,0]],.026,(FINE,'#8a7248'),7);m.tube([[-.30,3.30,.03],[.30,3.30,.03]],.016,(FINE,'#6a4c30'),6);k=(6,18) if not lod else(2,4);G=np.array([[[a,3.28-2.15*v,.035+.035*math.sin(v*6+a*3)*v] for v in np.linspace(0,1,k[1])] for a in np.linspace(-.27,.27,k[0])]);m.grid(G,G[...,[0,1]],(CLOTH,'#9c2a22'));m.grid(G-np.array([0,0,.008]),G[...,[0,1]],(CLOTH,'#9c2a22'),flip=True)
    [m.tube([[s*.9,0,-.5],[0,1.1,0]],.02,LOG,5) for s in(1,-1)];m.solid(-.1,-.1,.1,.1,-1,3)
    words(m,['學生府君之柩'],.3,0,3.16,.082,.30,(FINE,'#f0ead8'));return m
def hjs(lod): # sweat bath of the infirmary: a dome of clay and field stones, heated with pine brushwood, a hole to creep in
    m=Mesh(3771,lod);rg=m.rg;n=n_(m,40,14);k=n_(m,15,6);H=2.35;R=2.05;th=np.linspace(.27,2*PI-.27,n+1);v=np.linspace(0,PI/2,k+1);b=rg.uniform(0,6,4)
    def surf(R,H,th,v,o=0):return np.array([[[(R*math.cos(q)**.8+o)*(1+.022*math.sin(a*3+b[0]+q*4)+.016*math.sin(a*7+b[1]))*math.sin(a),H*math.sin(q)+.02*math.sin(a*5+q*6+b[2]),(R*math.cos(q)**.8+o)*(1+.022*math.sin(a*3+b[0]+q*4)+.016*math.sin(a*7+b[1]))*math.cos(a)] for q in v] for a in th])
    uv=lambda G,th,v:np.stack(np.meshgrid(th*2,v*2,indexing='ij'),-1);lo=v[v<=.62];hi=v[v>=lo[-1]-1e-9];t2=np.linspace(-.27,.27,5)
    G=surf(R,H,th,v);m.grid(G,uv(G,th,v),(EARTH2,'#9c8258'),flip=True);G=surf(R-.34,H-.30,th,v);m.grid(G,uv(G,th,v),(EARTH2,'#4a3c2c'));G=surf(R,H,t2,hi);m.grid(G,uv(G,t2,hi),(EARTH2,'#9c8258'),flip=True);G=surf(R-.34,H-.30,t2,hi);m.grid(G,uv(G,t2,hi),(EARTH2,'#4a3c2c'))
    z=R*.97;h=H*math.sin(lo[-1]);[boulder(m,s*.66,.25+.42*i,z-.16,(.20,.24,.34),'#8c867c') for s in(1,-1) for i in range(3)];m.box(-.90,h-.02,z-.5,.90,h+.20,z+.06,(STONE,'#9a948a'),.04 if not lod else 0,.6)
    if not lod:
        for i in range(70): # field stones pressed into the clay
            a=rg.uniform(.45,5.8);q=rg.uniform(.05,1.05);P=surf(R,H,[a],[q])[0][0];boulder(m,P[0]*.945,P[1]*.965,P[2]*.945,(rg.uniform(.08,.17),rg.uniform(.06,.11),rg.uniform(.08,.17)))
        Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.uniform(-1.2,1.2),.014,rg.uniform(-1.3,2.6)) for _ in range(80)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.3),['#a8945c','#9a8450'])
    m.lathe([(1.5,.012),(0,.012)],(EARTH2,'#3a3026'),n_(m,24,9));Mk.matg(m,-.9,.9,-.9,.7,.02) if not lod else None
    for a in np.linspace(.42,2*PI-.42,13):x,z_=R*.90*math.sin(a),R*.90*math.cos(a);m.solid(x-.24,z_-.24,x+.24,z_+.24,-1,2.)
    return m
def wst(lod):import sajik;return sajik.stp_(lod,3722,1.5,1.95,8,.36) # steps from the meadow down to the bed of the Anam stream
KIND=dict(wst=wst,hjs=hjs,npv=npv,bjg=Mp.board('普濟院'),dhg=Mp.board('東活人署'),jjh=jjh,hbs=hbs,hbt=lambda l:hbs(l,3704),wjj=wjj,wms=wms,yds=yds,yhb=yhb,cdr=cdr,spg=spg,gjl=gjl,fnd=fnd,rem=rem,spb=spb,gmb=gmb,sgy=sgy,mjg=mjg)
OWN=set(KIND);SHR={'wjj'};DULL={'yhb'};RAW=OWN-{'wjj','bjg','dhg','npv','yhb'};KEEP=Mp.KEEP+Sa.KEEP+('gbowl','hroot','dscale','wtwig','wleaf','tshard','btwig','pflow','hslice','hbunch')
def build(kind='npv',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
