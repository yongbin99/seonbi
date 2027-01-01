# Noryang on the Han River about 1800: the bridge of boats of King Jeongjo with its landings, boats, gates and flags; the pavilion where he rested; the stores of the bridge office; the graves of the six loyal ministers and the academies. build(kind, lod). Front of every model is +z. Boats: bow toward +z, y=0 is the water. Deck of the bridge: it runs along z, y=0 is its surface in the middle.
# Recorded (rules of the bridge office, 1793; after Jang and Son 1992 and the Encyclopedia of Korean Culture): 36 to 38 boats, large ones in the middle and smaller ones toward the banks; 72 beams across, 175 beams along, 1,039 planks, a road 24 feet wide, sods laid on it, 242 rail posts, three red gates, landings of river stones laid like fish scales and bound with lime.
# Seen on the painting of 1795 (National Palace Museum): red rails with crossed bars; on every boat a square flag and streamers, crew, a windlass and an anchor chain; the empty boats on the north bank; the blue and black tents; red posts and green doors of the pavilion.
# Recorded: the pavilion of six bays by two, warm room in the middle, floors at both sides; the stone of the six ministers of 1782; four graves with small stones "grave of Pak" and so on, and a fifth behind them.
# Guessed: the foot (31.2 cm), the shape of every hull, heights of rails, gates and poles, the furniture, the academies and their shrines, the stores, the size of the graves.
from gang import *
import gang as Ga,huwon as Hu,jaha as Jh,nae as Na,jongmyo as J,house as Hs,market as Mk,goods as Go,bukchon as Bk,utdae as Ut,namdae as Nd
from utdae import sign,n_
FT=.312;ML=30*FT;SL=.0085;HW=3.75 # a boat's share of the bridge, its slope, half the width of the road
RD=(PAINT,'#b23a28');W_=Hu.W_;D_=Hu.D_;DO=Hu.DO;V_=Hu.V_;SOD=['#7d8450','#8a8a58','#737a48','#958f62','#80804e']
def deck(lod,s): # share of one boat: beams, planks, sods, red rails
    m=Mesh(2801,lod);rg=m.rg;L=ML;y=lambda z:z*s;B=(WOOD,'#a89a82')
    def bar(x0,x1,h0,h1,mat,b=.01): # along the bridge, with its slope
        m.push(0,0,0,0,-math.atan(s));m.box(x0,h0,-L/2,x1,h1,L/2,mat,b if not lod else 0,1.2,ax=2);m.pop()
    for x in(-3.1,-1.55,0,1.55,3.1):bar(x-.13,x+.13,-.42,-.13,B)
    for z in(-1.55,1.55):m.box(-4.75,y(z)-.74,z-.16,4.75,y(z)-.42,z+.16,(WOOD,'#9c8d74'),.02 if not lod else 0,1.,ax=0)
    if lod:m.quad([-HW,y(L/2),L/2],[HW,y(L/2),L/2],[HW,y(-L/2),-L/2],[-HW,y(-L/2),-L/2],(EARTH2,'#8d8558'),seg=3);bar(-HW,HW,-.13,-.03,B)
    else:
        w=.312
        for i in range(30):z=-L/2+(i+.5)*w;m.box(-HW-rg.uniform(0,.07),y(z)-.13,z-w/2+.006,HW+rg.uniform(0,.07),y(z)-.045,z+w/2-.006,(WOOD,rg.choice(['#c8b898','#b9a888','#d4c6a8'])),.006,1.5,ax=0)
        bar(-HW+.02,-HW+.14,-.05,.03,(WOOD,'#b0a084'));bar(HW-.14,HW-.02,-.05,.03,(WOOD,'#b0a084'))
        for j in range(20): # sods, trodden bare in the middle
            z0=-L/2+j*L/20;z1=z0+L/20;x=-3.62;c0=rg.normal(0,.3,2)
            while x<3.6:
                x1=min(x+rg.uniform(.55,.95),3.62);x1=3.62 if 3.62-x1<.3 else x1;k=abs((x+x1)/2+c0[0])/3.6;e=rg.uniform(-.004,.010);col=rg.choice(SOD if rg.random()<1.5*k-.30 else ['#948a5e','#9a8f66','#8f8a5a','#a1946c']);m.quad([x,y(z1)+e,z1],[x1,y(z1)+e,z1],[x1,y(z0)+e,z0],[x,y(z0)+e,z0],(EARTH2,col),seg=.5);x=x1
        O=[(sg*(3.45-abs(rg.normal(0,.5))),0,rg.uniform(-L/2,L/2)) for sg in(1,-1) for _ in range(85)];rowof(m,proto(Hu.tuft,'tuft'),[(x,y(z)-.01,z) for x,_,z in O],(.25,.6))
    for sg in(1,-1): # rails: a post every ten feet, two bars, crossed laths between them
        x=sg*(HW-.08)
        for i in range(3):
            z=-L/2+(i+.5)*L/3;m.box(x-.055,y(z)-.42,z-.055,x+.055,y(z)+1.16,z+.055,RD,.008 if not lod else 0,.8)
            if not lod:m.lathe([(.05,0),(.085,.03),(.085,.07),(.05,.10),(.075,.15),(.06,.21),(0,.25)],RD,12,x,y(z)+1.16,z)
        for h in(.20,.98):bar(x-.03,x+.03,h,h+.075,RD,.006)
        n=12 if not lod else 0;q=L/12
        for i in range(n):
            z=-L/2+i*q
            for a,b in((.24,1.0),(1.0,.24)):m.tube([[x,y(z)+a,z],[x,y(z+q)+b,z+q]],.021,RD,5,cap=False)
        if lod:m.quad(*[[x,y(z)+h,z] for z,h in((-sg*L/2*-1,.26),(-sg*L/2,.26),(-sg*L/2,1.),(sg*L/2,1.))],(PAINT,'#b86a52'),seg=4) if 0 else None
        m.solid(x-.08,-L/2,x+.08,L/2,-1,1.3)
    for i in range(4):z=-L/2+i*L/4;m.floor(-HW,z,HW,z+L/4,y(z+L/8))
    return m
BIG=Hull(18.4,(1.6,2.35,1.5),(3.2,3.0,3.5),.62,8,1.25,2.0,2.9);MID=Hull(17.0,(1.45,2.15,1.35),(2.7,2.45,3.0),.55,7,1.15,1.8,2.6);SML=Hull(15.4,(1.3,1.95,1.2),(2.15,1.9,2.4),.48,6,1.05,1.6,2.3)
def chain(m,a,b,sag=.25,r=.035): # anchor chain: every link a small ring, seen from some way off a knotted line
    a,b=np.array(a,float),np.array(b,float);n=int(np.linalg.norm(b-a)/.17);t=np.linspace(0,1,n if not m.lod else 4);P=a+(b-a)*t[:,None];P[:,1]-=sag*4*t*(1-t);c=(BRONZE,'#3c3835')
    if m.lod:m.tube(P,.03,c,4,cap=False);return
    def link(q):th=np.linspace(0,2*PI,11);q.tube(np.c_[.045*np.cos(th),0*th,.085*np.sin(th)],.014,c,5,cap=False)
    d=(b-a)/np.linalg.norm(b-a);e=np.cross(d,[0,1,0]);e/=np.linalg.norm(e);f=np.cross(e,d);R=[np.stack([e,f,d] if i%2 else [f,-e,d],1) for i in range(len(P))];m.scatter(proto(link,'nlink'),np.array(R),P,tint=.1)
def boat(lod,H,seed,bare=False): # one pier of the bridge: props under the beams, windlass and anchor chain
    m=Mesh(seed,lod);top=H.top(.5);y=.35;hull(m,H,y,beams=(.14,.30,.70,.86),k=23,edge=True)
    for z in(-3.3,-1.1,1.1,3.3): # the props stand in the boat and carry the beams of the road
        x=H.hw(z,y)-.16
        for s in(1,-1):m.box(s*x-.10,y,z-.10,s*x+.10,top+.42,z+.10,(WOOD,'#a8977c'),.012 if not lod else 0,.8)
    for z in(-3.3,3.3):x=H.hw(z,top)-.1;m.box(-x,top+.05,z-.13,x,top+.28,z+.13,(WOOD,'#9c8d74'),.012 if not lod else 0,.8,ax=0)
    windl(m,0,y,H.L*.5-2.1,2.0);b=H.at(1,1.);chain(m,[.35,b[1]+.12,b[2]-.1],[.9,-.05,b[2]+3.4]);chain(m,[-.45,b[1]+.12,b[2]-.1],[-1.1,-.05,b[2]+2.9],.18)
    if not lod:Mk.coil(m,-1.2,-H.L*.5+2.2,y,.34,7);Go.jar(m,1.3,-H.L*.5+2.0,.55,y);splits(m,-.5,.9,-H.L*.5+2.8,-H.L*.5+3.4,y,.5,1)
    return m
OPN=Hull(14.6,(1.35,1.95,1.25),(1.75,1.55,1.95),.42,5,.85,1.5,2.2)
def spare(lod,seed,guard): # boats not used in the bridge, empty, drawn up in rows; or a guard boat with its oars
    m=Mesh(seed,lod);H=OPN;y=.02;hull(m,H,y,beams=(.14,.30,.46,.62,.78),k=23,edge=True);b=H.at(1,1.)
    if guard:[oar(m,s*.9,H.top(0)+.08,-7.4,s,7.) for s in(1,-1)];windl(m,0,y,5.0,1.5)
    else:chain(m,[.3,b[1]+.1,b[2]],[.8,-.1,b[2]+2.6],.1);Mk.coil(m,-.6,4.6,y,.3,6) if not lod else None
    return m
def cloth(m,P,U,c): # a flag: both faces
    P=np.asarray(P,float);U=np.asarray(U,float);m.grid(P,U,(CLOTH,c));m.grid(P,U,(CLOTH,c),flip=True)
def flag(m,x,y,z,w,h,c,c2,ph,an=0.): # square flag with a border, moving in a light wind
    m.push(x,y,z,an);n=(9,5) if not m.lod else (3,2);u,v=np.meshgrid(np.linspace(0,1,n[0]),np.linspace(0,1,n[1]),indexing='ij');f=lambda u,v:np.stack([u*w*.97,-v*h-.06*u*u,.10*u*np.sin(u*6.5+ph+v*.6)*w],-1)
    cloth(m,f(u,v),np.stack([u*w,v*h],-1),c2);e=.16;q=f(e+(1-2*e)*u,e+(1-2*e)*v);q[...,2]+=.012;m.grid(q,np.stack([u,v],-1),(CLOTH,c));q=q.copy();q[...,2]-=.024;m.grid(q,np.stack([u,v],-1),(CLOTH,c),flip=True);m.pop()
def streamer(m,x,y,z,L,c,c2,ph,an=0.): # long pennant with a forked tail of another colour
    m.push(x,y,z,an);n=17 if not m.lod else 6;t=np.linspace(0,1,n)
    def f(u):return np.stack([u*L*.96,-.55*u**1.6*L*.35+.10*np.sin(u*9+ph),.20*u*np.sin(u*7+ph)],-1)
    w=.36*(1-.25*t);P=np.stack([f(t)+np.c_[0*t,w/2,0*t],f(t)-np.c_[0*t,w/2,0*t]],1);k=int(n*.78);U=np.stack([np.c_[t*L,0*t],np.c_[t*L,0*t+.3]],1);cloth(m,P[:k+1],U[:k+1],c)
    for s in(1,-1):q=t[k:];a=(q-t[k])/(1-t[k]);Q=f(q);w=.36*(1-.25*q);o=np.c_[0*q,s*w/2,0*q];i=np.c_[0*q,s*w/2*a*.9,0*q];cloth(m,np.stack([Q+o,Q+i],1),U[k:],c2)
    m.pop()
COL=dict(r='#b02a20',b='#2c4678',w='#ece6d6',k='#26242a',y='#d09a2c')
def mastf(lod,seed,a,b,s,t): # flagpole of a boat: square flag below, streamer above, tuft at the top
    m=Mesh(seed,lod);p=seed%7;m.tube([[0,-.4,0],[0,6.2,0]],[.045,.028],(FINE,'#8a2f20'),n_(m,9,5));flag(m,.04,4.6,0,1.35,1.25,COL[a],COL[b],p,.35);streamer(m,.03,5.85,0,3.3,COL[s],COL[t],p*1.3,.2)
    if not lod:m.lathe([(0,0),(.05,.02),(.10,.16),(.03,.34),(0,.36)],(CLOTH,'#3a5a3a'),10,0,6.18,0,wob=.1)
    m.solid(-.05,-.05,.05,.05,-.4,2);return m
def hsm(lod): # red gate over the bridge and at both its ends: two posts, two bars, arrows, the three-pointed sign in the middle
    m=Mesh(2821,lod);h=6.9;X=4.05
    for s in(1,-1):
        m.tube([[s*X,-.9,0],[s*X,h,0]],[.17,.14],RD,n_(m,14,7),seg=1.);m.solid(s*X-.2,-.2,s*X+.2,.2,-1,h)
        for q in(1,-1):m.tube([[s*X,1.5,q*.1],[s*X,-.35,q*1.1]],.07,RD,n_(m,8,5));m.box(s*X-.1,-.5,-1.3,s*X+.1,-.32,1.3,RD,.01,.8,ax=2) if q==1 else None
        if not lod:m.lathe([(.14,0),(.19,.04),(.17,.12),(0,.2)],RD,12,s*X,h,0)
    for y in(5.45,6.25):m.box(-X-.42,y,-.08,X+.42,y+.16,.08,RD,.012 if not lod else 0,1.,ax=0)
    for i in range(25):
        x=-X+.16+(i+.5)*(2*X-.32)/25;m.box(x-.028,5.2,-.028,x+.028,7.0,.028,RD,.005 if not lod else 0,.8)
        if not lod:m.poly([(x-.055,7.0),(x+.055,7.0),(x,7.26)],.03,RD,.003)
    m.lathe([(0,-.24),(.15,-.19),(.24,0),(.15,.19),(0,.24)],RD,n_(m,18,8),0,7.0,0) if 0 else None
    def disc(c,r0,r1,z):t=np.linspace(r0,r1,13);P=np.stack([np.c_[.25*np.cos(t),.25*np.sin(t)+7.05,0*t+z],np.c_[0*t,0*t+7.05,0*t+z]],1);m.grid(P,P[...,:2],(PAINT,c));Q=P*[1,1,-1];m.grid(Q,Q[...,:2],(PAINT,c),flip=True)
    disc('#b02a20',0,PI,.05);disc('#2c4678',PI,2*PI,.05)
    for x,a in((-.30,.35),(0,0),(.30,-.35)):m.tube([[x*.6,7.25,0],[x*1.1,7.55,0],[x*.9,7.95,0]],[.05,.055,.005],RD,n_(m,8,5))
    return m
def landing(lod): # the lasting landing: river stones laid like fish scales, joints of lime; a hinged floor of planks goes over to the first boat (+z)
    m=Mesh(2822,lod);rg=m.rg;w=4.9;D=13.;H=3.4;m.quad([-w,.0,0],[w,.0,0],[w,-.05,-D],[-w,-.05,-D],(EARTH2,'#c4b494'),seg=1.6);m.floor(-w,-D,w,0,0)
    for a,l0,l1,o in((0,-w,w,0.),(PI/2,0,D,w),(-PI/2,-D,0,w)):
        m.push(0,0,0,a)
        if lod:m.box(l0,-H,o-.4,l1,-.02,o+.05,(GRAN,'#b0a798'),0,1.6)
        else:
            m.box(l0,-H,o-.5,l1,-.05,o-.02,(LIME,'#cfc8ba'),0,1.6,skip='y+')
            for j in range(9):
                y=-.16-j*.37;x=l0+(.3 if j%2 else 0)
                while x<l1-.1:
                    q=rg.uniform(.42,.78);q=min(q,l1-x);r=q/2;c=x+r;t=np.linspace(0,1,9);e=o+.03+j*.028;P=np.array([[[c-r*1.02*math.cos(u*PI),y+.20*math.sin(u*PI)*(1-abs(v)*.0)+(-.20*v),e+.12*math.sin(u*PI)*math.sin((1-v*.5)*PI*.9)] for v in np.linspace(0,1,4)] for u in t]);m.grid(P,P[...,:2],(GRAN,rg.choice(['#b9b0a2','#a69c8c','#c6beb0','#9a9184','#b3a48e'])),flip=False);x+=q
        m.pop()
    for s in(1,-1):m.box(s*w-.2,-.12,-D,s*w+.2,.10,0,(GRAN,'#c8beae'),.04 if not lod else 0,1.,ax=2);m.solid(s*w-.3,-D,s*w+.3,0,-3,-.3)
    for i in range(9 if not lod else 1):q=2.6/(9 if not lod else 1);z=-.5+i*q;m.box(-HW,-.02,z+.008,HW,.05,z+q-.008,(WOOD,rg.choice(['#c8b898','#b9a888','#d4c6a8'])),.008 if not lod else 0,1.4,ax=0)
    for x in(-3.1,0,3.1):m.box(x-.12,-.26,-.3,x+.12,-.02,2.2,(WOOD,'#a89a82'),.01,1.,ax=2)
    for s in(1,-1):
        x=s*(HW-.08);[m.box(x-.055,-.2,z-.055,x+.055,1.16,z+.055,RD,.008,.8) for z in(-.3,1.9)];[m.box(x-.03,h,-.3,x+.03,h+.075,1.95,RD,.006,.8,ax=2) for h in(.20,.98)];m.solid(x-.08,-.4,x+.08,2.1,-1,1.3);[m.tube([[x,a,-.3],[x,b,1.9]],.021,RD,5) for a,b in((.24,1.),(1.,.24))]
    m.floor(-HW,-.5,HW,2.15,.05);return m
# ---- the temporary palace
def ybj(lod): # Yongyangbongjeojeong: "the dragon tosses its head, the phoenix soars"
    X=np.linspace(-6.9,6.9,7);Z=[-2.7,0,2.7];b=.92;hc=2.95
    def g(m,X,Z,b):
        y=b+.013;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(6)],.52,1.75);Na.seat(m,0,Z[0]+1.05,y,0,'#8c2c2c','#c8a24a',2.0,1.0);sdesk(m,0,Z[0]+2.0,y,PI);[Na.candle(m,s*1.5,Z[0]+1.1,y,1.1) for s in(1,-1)];mats(m,[(-1.5,1.2),(1.5,1.2),(-2.6,1.2),(2.6,1.2)],y);Hs.soban(m,.95,Z[0]+1.9,y,.1);J.cab(m,X[1]+.55,Z[0]+.5,y,.9,1.3,.5,'#5a1a12');mats(m,[(X[5]+1.1,-.8),(X[5]+1.1,.9),(X[0]+1.2,.9)],b+.006)
    f=lambda s,i:('lift' if s=='F' and i in(0,2,3,5) else DO if s=='F' else W_)
    m=pav(lod,2831,X,Z,.60,b,hc,.165,f,'hip',out=.95,ov=1.55,hr=2.9,figs=3,big=.78,lift=.5,rooms=((X[1],X[5],Z[0],Z[2]),),inner=(('x',X[1],Z[0],Z[2],1),('x',X[5],Z[0],Z[2],1)),boards=[(X[0]+.08,Z[0]+.08,X[1]-.07,Z[2]-.08),(X[5]+.07,Z[0]+.08,X[6]-.08,Z[2]-.08)],steps=(('F',0,2.6),('F',-4.6,1.5),('F',4.6,1.5)),furn=g,lg=True);sign(m,'龍驤鳳翥亭',0,b+hc-.30,Z[2]+.34,.44,c='#1d1a18',ink='#e9dcb0');return m
def store(lod): # shed of the bridge office: planks, rails, posts and beams kept dry for the next crossing
    m=Mesh(2832,lod);rg=m.rg;w,d,h=12.0,4.6,2.5;c=(FINE,'#9a8f7e');n=5;X=np.linspace(-w/2,w/2,n+1);m.box(-w/2-.4,-.3,-d/2-.4,w/2+.4,.12,d/2+.4,(GRAN,'#a89f90'),.03,1.2);m.floor(-w/2-.4,-d/2-.4,w/2+.4,d/2+.4,.12)
    for x in X:
        for z in(-d/2,d/2):m.box(x-.1,.1,z-.1,x+.1,h,z+.1,c,.01 if not lod else 0,.8);m.solid(x-.12,z-.12,x+.12,z+.12,-1,h)
    for z in(-d/2,d/2):m.box(-w/2-.2,h-.05,z-.09,w/2+.2,h+.15,z+.09,c,.01,1.,ax=0)
    m.box(-w/2,.12,-d/2-.05,w/2,h,-d/2+.05,(PLANK,'#8f8270'),0,1.2);m.solid(-w/2,-d/2-.1,w/2,-d/2+.1,-1,h)
    for s in(1,-1):m.box(s*w/2-.05,.12,-d/2,s*w/2+.05,h,d/2,(PLANK,'#8f8270'),0,1.2);m.solid(s*w/2-.1,-d/2,s*w/2+.1,d/2,-1,h)
    gable(m,w,d,h+.15,.8,.5,slope=.55);T=lambda x0,x1,z0,z1,y0,nx,ny,th,mats_,ax=0:[m.box(*(x0,y0+j*th,z0+(z1-z0)*i/nx+.008,x1+rg.uniform(-.15,.1),y0+(j+1)*th-.006,z0+(z1-z0)*(i+1)/nx-.008),(WOOD,rg.choice(mats_)),.005,1.4,ax=0) for i in range(nx) for j in range(ny)] if not lod else m.box(x0,y0,z0,x1,y0+ny*th,z1,(WOOD,mats_[0]),0,2,ax=0)
    PL_=['#c8b898','#b9a888','#d4c6a8','#a8977c'];T(X[0]+.3,X[2]-.3,-1.9,.1,.28,6,12,.10,PL_);T(X[2]+.15,X[3]+1.2,-1.9,-.7,.28,4,5,.25,['#a89a82','#9c8d74']);[m.box(x-.08,.12,-2,x+.08,.28,.2,c,.01,.8,ax=2) for x in(-5.2,-3.9,-2.0,.2,2.0)]
    m.solid(X[0]+.2,-2,X[2]-.1,.2,-1,1.4);m.solid(X[2]+.1,-2,X[3]+1.3,-.6,-1,1.4)
    for i in range(9 if not lod else 2): # rails and posts leaning at the back of the last two bays
        x=X[4]-.4+i*.33 if not lod else X[4]+i;m.tube([[x,.12,-1.1+rg.uniform(-.1,.1)],[x+rg.uniform(-.1,.1),2.05,-2.1]],.05,RD,n_(m,6,4))
    for i in range(3):Mk.coil(m,X[4]-.3+i*.85,.9,.13,.32,8) if not lod else None
    for j,(z,x) in enumerate(((1.3,-4.4),(1.3,-2.4))):anchor(m,x,.5,z,.3+j)
    return m
def tentb(lod): # blue tent with a red knob, for officials who wait
    m=Mesh(2833,lod);a=1.9;h=2.15;n=9 if not lod else 3;B='#2f4f86'
    for s in(1,-1):
        for q in(1,-1):m.tube([[s*a,0,q*a],[s*a,h,q*a]],.04,(FINE,'#8a2f20'),n_(m,8,5));m.solid(s*a-.06,q*a-.06,s*a+.06,q*a+.06,-1,2)
    t=np.linspace(-1,1,n)
    for k in range(4): # four slopes that sag a little
        m.push(0,0,0,k*PI/2);P=np.array([[[x*a*1.06*(1-v*.97),h-.05*math.cos(x*PI/2)*(1-v)+1.05*v-.16*math.sin(v*PI),a*1.06*(1-v*.97)] for v in np.linspace(0,1,7 if not lod else 3)] for x in t]);cloth(m,P,P[...,:2],B)
        P=np.array([[[x*a*1.06,h-.05*math.cos(x*PI/2)-.28*v,a*1.07+.02*math.sin(x*14)] for v in(0,1)] for x in np.linspace(-1,1,n*3)]);cloth(m,P,P[...,:2],'#c8a03a')
        if k:P=np.array([[[x*a,h-v*h*.99,a+.035*math.sin(x*19+k)*(.3+v)] for v in np.linspace(0,1,3)] for x in np.linspace(-1,1,n*4)]);cloth(m,P,P[...,:2],'#2a4678');m.solid(-a,a-.05,a,a+.05,-1,2)
        m.pop()
    m.lathe([(.05,0),(.20,.05),(.24,.16),(.12,.28),(.05,.36),(0,.40)],RD,n_(m,16,8),0,h+1.0,0)
    if not lod:Mk.matg(m,-1.5,1.5,-1.4,1.4,0,'#cdb67e');table(m,0,-.6,.01,1.1,.5,.42,LACB_)
    return m
def sods(lod): # cut sods waiting to be laid, a spade, a hand barrow
    m=Mesh(2834,lod);rg=m.rg
    for x,z,k in((-.8,0,7),(.1,-.1,9),(.95,.1,4)):
        for j in range(k):a=rg.normal(0,.05);m.push(x+rg.normal(0,.02),j*.085,z,a);m.box(-.40,0,-.28,.40,.05,.28,(EARTH2,'#6e5a42'),.01 if not lod else 0,.5,skip='y+');m.box(-.41,.05,-.29,.41,.083,.29,(EARTH2,rg.choice(SOD)),.012 if not lod else 0,.5);m.pop()
        m.solid(x-.4,z-.3,x+.4,z+.3,-1,k*.085);rowof(m,proto(Hu.tuft,'tuft'),[(x+rg.uniform(-.35,.35),k*.085-.01,z+rg.uniform(-.24,.24)) for _ in range(22)],(.25,.55))
    w=(FINE,'#b09878')
    for s in(1,-1):m.tube([[-.9,.16,1.1+s*.28],[1.1,.16,1.1+s*.28]],.03,w,n_(m,7,4))
    for i in range(6):m.box(-.45+i*.16,.17,.80,-.33+i*.16,.20,1.40,w,.004,.6,ax=2)
    m.push(.1,.20,1.1);m.box(-.38,0,-.26,.38,.09,.26,(EARTH2,SOD[0]),.012,.5);m.pop();m.tube([[1.75,0,-.3],[1.55,1.25,-.1]],.022,w,n_(m,7,4));m.box(1.62,-.02,-.33,1.88,.26,-.29,(BRONZE,'#55504a'),.01,.4);return m
def scr(lod): # white cloth screen on poles that shuts off the yards while the king is there, five metres
    m=Mesh(2835,lod);n=41 if not lod else 9
    for x in np.linspace(-2.5,2.5,4):m.tube([[x,0,-.03],[x,2.15,-.03]],.028,(FINE,'#8a2f20'),n_(m,7,4))
    t=np.linspace(-2.5,2.5,n);P=np.array([[[x,2.02-.06*abs(math.sin((x+2.5)*PI/1.667))-v*1.92,.035*math.sin(x*9.3)*(.3+v)+.02*math.sin(x*23+v*2)] for v in np.linspace(0,1,4)] for x in t]);cloth(m,P,P[...,:2],'#ece6d6')
    P=P[:,:2].copy();P[:,1,1]=P[:,0,1]-.22;P[...,2]+=.012;m.grid(P,P[...,:2],(CLOTH,'#3a5a86'));P=P.copy();P[...,2]-=.024;m.grid(P,P[...,:2],(CLOTH,'#3a5a86'),flip=True);m.solid(-2.5,-.08,2.5,.08,-1,2);return m
# ---- the six ministers
def tomb(lod,t,s=1.): # low mound under grass with a small stone; there is no other ornament
    m=Mesh(2841+(ord(t[0])%50 if t else 0),lod);rg=m.rg;n=(34,9) if not lod else(12,4);R=1.75*s;H=1.30*s;u=np.linspace(0,2*PI,n[0]);v=np.linspace(0,1,n[1]);P=np.array([[[R*(1+.16*max(0,-math.cos(a)))*math.sin(a)*q**.72*(1+.02*math.sin(5*a)),H*(1-q**1.9)-.06+.02*math.sin(7*a+q*5),R*(1+.25*max(0,-math.cos(a)))*math.cos(a)*q**.72] for q in v] for a in u]);m.grid(P,P[...,[0,2]],(EARTH2,'#7c8350'),flip=True);m.solid(-R*.8,-R*.9,R*.8,R*.8,-1,H)
    O=[];
    for _ in range(0 if lod else 420):a,q=rg.uniform(0,6.28),rg.uniform(0,1);r=q**.5;k=1+.25*max(0,-math.cos(a));O.append((R*r*math.sin(a),H*(1-r**2.64)-.05,R*k*r*math.cos(a)))
    rowof(m,proto(Hu.tuft,'tuft'),O,(.45,.95))
    if t:m.box(-.34,-.1,R+.38,.34,.10,R+.70,(GRAN,'#b8afa0'),.03,.5);m.box(-.20,.08,R+.47,.20,.92,R+.60,(GRAN,'#c2b9aa'),.03 if not lod else 0,.5);m.push(0,0,R+.602);Hu.runs(m,t,0,.52,.155,vert=True);m.pop();m.solid(-.3,R+.4,.3,R+.68,-1,.9)
    return m
def sdb(lod): # stone of the six ministers, set up in 1782
    m=Mesh(2846,lod);m.box(-1.15,-.2,-.80,1.15,.12,.80,(GRAN,'#b4ab9c'),.04 if not lod else 0,.6);m.box(-.82,.12,-.50,.82,.58,.50,(GRAN,'#c0b6a6'),.04 if not lod else 0,.6);m.box(-.43,.58,-.15,.43,2.45,.15,(GRAN,'#6a6661'),.015 if not lod else 0,.6)
    roofs=[(-.66,2.45,-.36,.66,2.58,.36),(-.52,2.58,-.26,.52,2.74,.26),(-.40,2.74,-.12,.40,2.86,.12)];[m.box(*q,(GRAN,'#c6bdae'),.05 if not lod else 0,.5) for q in roofs]
    m.push(0,0,.1515);Hu.runs(m,'六臣墓碑',0,1.55,.36,vert=True,col=(GRAN,'#d8d2c6'));m.pop();m.solid(-.85,-.52,.85,.52,-1,2.6);return m
def shrine(lod,n,t): # shrine of an academy: three bays, porch, the tablets on one long shelf
    X=bay(3,7.2,1.12);Z=np.array([-2.3,.9,2.3]);b=.78
    def g(m,X,Z,b):y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[2]-.1,b+.004);J.tablets(m,-.52*n,.52*n,Z[0]+.60,y,n,m.rg);table(m,0,Z[0]+1.55,y,.62,.38,.55,LACR_);m.push(0,y+.55,Z[0]+1.55);cens(m,.24);m.pop();[Na.candle(m,s*(.52*n+.1),Z[0]+1.3,y,1.1) for s in(1,-1)];mats(m,[(0,Z[1]-.8)],y)
    m=pav(lod,2851,X,Z,.56,b,2.8,.155,lambda s,i:None if s=='F' else V_ if s=='B' or i==(0 if s=='R' else 0) or True else None,'gab',out=.85,ov=1.25,boards=[],steps=(('F',-X[2]-.9,1.4),('F',X[2]+.9,1.4)),ceil=False,furn=g)
    for i in range(3): # the front of the cell stands one bay back
        q=(X[i]+.13,X[i+1]-.13);m.push(0,0,0)
        if lod:m.quad([q[0],b,Z[1]],[q[1],b,Z[1]],[q[1],b+2.6,Z[1]],[q[0],b+2.6,Z[1]],(PAINT,'#7a3024'),seg=3)
        else:fill(m,q,(b,b+2.42),rg=m.rg,z=Z[1],style='plank',open_=int(i==1))
        m.pop()
    sign(m,t,0,b+2.8+.04,Z[2]+.40,.42);return m
def gdd(lod,t): # lecture hall of an academy: hall of three bays between two heated rooms
    X=np.array([-6.5,-3.8,-1.3,1.3,3.8,6.5]);Z=np.array([-2.6,0,2.6]);b=1.0
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;sdesk(m,0,Z[0]+1.5,y,0);mats(m,[(0,Z[0]+.8),(-2.4,-.9),(-2.4,.3),(2.4,-.9),(2.4,.3),(-1,1.4),(1,1.4)],y);bookrack(m,X[0]+.5,Z[0]+.34,k,0,.9,1.4,5);sdesk(m,X[0]+1.5,-.9,k,0);Hs.quilt(m,X[5]-.6,k,Z[0]+.35,0,['#7a8aa0','#c8b890'],w=.8);sdesk(m,X[4]+1.3,-.9,k,0);Hs.lampstand(m,X[1]-.4,-1.8,k)
    m=pav(lod,2855,X,Z,.50,b,2.75,.16,lambda s,i:(None if i in(1,2,3) else DO) if s=='F' else ('lift' if i in(1,2,3) else W_) if s=='B' else W_,'hip',out=.9,ov=1.35,hr=2.8,figs=0,big=.74,rooms=((X[0],X[1],Z[0],Z[2]),(X[4],X[5],Z[0],Z[2])),inner=(('x',X[1],Z[0],Z[2],1),('x',X[4],Z[0],Z[2],1)),boards=[(X[1]+.07,Z[0]+.08,X[4]-.07,Z[2]-.08)],steps=(('F',0,2.2),),ceil=False,furn=g);sign(m,t,0,b+2.75-.10,Z[2]+.30,.44);return m
KIND=dict(brd=lambda l:deck(l,SL),brf=lambda l:deck(l,0.),bsb=lambda l:boat(l,BIG,2811),bsm=lambda l:boat(l,MID,2812),bss=lambda l:boat(l,SML,2813),emp=lambda l:spare(l,2814,0),gbt=lambda l:spare(l,2815,1),fa=lambda l:mastf(l,2816,'r','b','w','r'),fb=lambda l:mastf(l,2817,'b','r','r','w'),fc=lambda l:mastf(l,2818,'y','r','b','w'),fd=lambda l:mastf(l,2819,'k','w','w','b'),fe=lambda l:mastf(l,2820,'w','y','r','b'),
  hsm=hsm,ldg=landing,ybj=ybj,sto=store,tnt=tentb,scr=scr,sod=sods,tma=lambda l:tomb(l,'朴氏之墓'),tmb=lambda l:tomb(l,'兪氏之墓'),tmc=lambda l:tomb(l,'李氏之墓'),tmd=lambda l:tomb(l,'成氏之墓'),tme=lambda l:tomb(l,'',1.05),sdb=sdb,mjs=lambda l:shrine(l,6,'愍節祠'),scs=lambda l:shrine(l,4,'四忠祠'),gda=lambda l:gdd(l,'愍節書院'),gdb=lambda l:gdd(l,'四忠書院'))
OWN=set(KIND);BOATS={'bsb','bsm','bss','emp','gbt','sto','brd','brf','ldg'}
RAW=OWN-{'gda','gdb'};DULL=set();SHR={'mjs','scs'};KEEP=Se.KEEP+('blrib','apri','nlink')
def build(kind='brd',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        if kind in BOATS: # weathered wood as at the harbours
            seen=set()
            for c in m.c+[q[1][3] for q in m.inst if q[0] in('gsplit','gtwig','gchip')]:
                if id(c) in seen:continue
                seen.add(id(c));c=np.asarray(c);k=c[:,3]==FINE;c[k,:3]*=(.95,1.32,1.85)
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
