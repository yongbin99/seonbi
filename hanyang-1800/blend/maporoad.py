# The Mapo road and the river islands about 1800: the tombs Uisomyo and Seonhuimyo, the western infirmary, the jar makers and distillers of Ongmak and Gongdeok, the boat builders of Bamseom, the sheep of Yeouido. build(kind, lod). Front of every model is +z.
# Recorded: at Uisomyo a name stone with letters by King Yeongjo, lantern, table, posts, one pair each of officials, horses, tigers and sheep, all small and plain; the stele house and the T-shaped hall of Seonhuimyo; that idle jar kilns between Gongdeok and Daeheung served in winter to brew Samhaeju in hundreds and thousands of jars, which was then distilled; sick huts at the infirmary; that the people of Bamseom lived from building boats on the wide sand; its rock with the shrine Bugundang; sheep and goats for the rites on both islands.
# Guessed: all measures, the order of the words on the stones, the form of kilns, sheds, stills, huts, trestles and tools (after later ones of the same trades), everything inside the shrine.
from northeast import *
import northeast as Ne
CLAYR=['#a8937a','#9c8870','#b39e84','#a48c72'];JARC=['#4a2e1c','#3c2416','#563622','#442a1a','#32211a','#4e321f']
def jar1(q):Go.jar(q,0,0,1.,0,(GLAZE,'#ffffff'),False);q.lathe([(0,.0),(.248,.0)],(GLAZE,'#ffffff'),28)
def jarm(q):Go.jar(q,0,0,1.,0,(EARTHW,'#ffffff'),False);q.lathe([(0,.0),(.248,.0)],(EARTHW,'#ffffff'),28)
def lid1(q):q.lathe([(.36,0),(.368,.02),(.32,.06),(.12,.10),(.05,.11),(.05,.15),(0,.16)],(GLAZE,'#ffffff'),22)
def jars(m,P,cols=JARC,raw=False): # P: x, y, z, height, upside down
    if not len(P):return
    rg=m.rg
    if m.lod:
        for x,y,z,h,u in P:r=h*.4;m.lathe([(r*.62,0),(r,h*.52),(r*.98,h*.7),(r*.72,h),(0,h)] if not u else [(r*.72,0),(r*.98,h*.3),(r,h*.48),(r*.62,h),(0,h)],((EARTHW if raw else GLAZE),rg.choice(cols)),8,x,y,z)
    else:m.scatter(proto(jarm,'okjarr') if raw else proto(jar1,'okjar'),[rotm(rg.uniform(0,6),PI if u else 0)*h for x,y,z,h,u in P],[(x,y+(h if u else 0),z) for x,y,z,h,u in P],.10,cols=[lin(rg.choice(cols)) for _ in P])
def lids(m,P,cols=JARC):
    if len(P) and not m.lod:m.scatter(proto(lid1,'oklid'),[rotm(m.rg.uniform(0,6))*h for x,y,z,h in P],[(x,y+h*.995,z) for x,y,z,h in P],.1,cols=[lin(m.rg.choice(cols)) for _ in P])
def capped(m,x,y,z,h,c): # paper or cloth tied over the mouth
    r=h*.34;m.lathe([(0,h+.025),(r*.8,h+.018),(r*.98,h-.005),(r*1.02,h-.06),(r*1.08,h-.11)],(CLOTH if c[0]=='c' else HANJI,c[1:]),16,x,y,z,wob=.03);m.lathe([(r*.985,h-.052),(r*1.04,h-.046),(r*.985,h-.040)],(MAT,'#b49a58'),16,x,y,z)
# ---- tombs
def psu(lod): # the name stone beside the young prince's mound
    m=Mesh(3601,lod);g=(GRAN,GST);m.box(-.56,-.3,-.40,.56,.30,.40,g,.05 if not lod else 0,.6);m.box(-.27,.30,-.10,.27,1.66,.10,(GRAN,'#aeaaa1'),.015 if not lod else 0,.5);m.box(-.41,1.66,-.23,.41,1.77,.23,g,.03 if not lod else 0,.5);m.box(-.31,1.77,-.16,.31,1.88,.16,g,.05 if not lod else 0,.5);words(m,['懿昭世孫墓'],.25,0,1.58,.1012,.235);m.solid(-.55,-.4,.55,.4,-1,1.9);return m
# ---- jar makers
KL,KS=20.,.20 # length of a climbing kiln and how steeply it climbs
kb=lambda z:(KL/2-z)*KS
def okl(lod,fire): # climbing kiln: one long vault of clay lumps up the slope, mouth at the foot, stoke holes along both sides. y=0 is the ground at the mouth; the ground below rises with it
    m=Mesh(3611+fire,lod);rg=m.rg;import cv2;k=96 if not lod else 20;n=26 if not lod else 9;z=np.linspace(-KL/2,KL/2,k+1);a=np.linspace(0,PI,n+1);N_=cv2.GaussianBlur(rg.normal(0,.03,(k+1,n+1)),(0,0),1.3)*1.9 if not lod else np.zeros((k+1,n+1))
    e=lambda q:1-.28*np.clip((abs(q)-KL/2+2.4)/2.4,0,1)**2;w=lambda q:1.46*e(q)+.03*math.sin(q*4.2);h=lambda q:1.72*e(q)+.05*math.sin(q*4.2);C='#8d7a60' if fire else '#9a886e'
    G=np.array([[[(w(q)+N_[i,j])*math.cos(t),kb(q)+(h(q)+N_[i,j])*math.sin(t)**.8-.05,q] for j,t in enumerate(a)] for i,q in enumerate(z)]);m.grid(G,np.stack(np.meshgrid(z*.5,a*1.2,indexing='ij'),-1),(EARTHW,C),flip=False)
    if not lod: # lumps and old sherds pressed into the clay
        O=[];M=[]
        for _ in range(380):q=rg.uniform(-KL/2+.3,KL/2-.3);t=rg.uniform(.25,PI-.25);O.append((w(q)*math.cos(t)*.985,kb(q)+h(q)*.985*math.sin(t)**.8-.05,q));M.append(rotm(rg.uniform(0,6),rg.uniform(0,6))*rg.uniform(.6,1.5))
        m.scatter(proto(lambda q:q.box(-.06,-.035,-.05,.06,.035,.05,(EARTHW,'#ffffff'),.022),'kclod'),M,O,.1,cols=[lin(rg.choice(['#86725a','#96826a','#7a6850','#745a44'])) for _ in O])
    for zz,s in((KL/2,1),(-KL/2,-1)):P=[(w(zz)*math.cos(t),max(-.05,h(zz)*math.sin(t)**.8-.05)) for t in a];m.push(0,kb(zz),zz,0 if s>0 else PI);m.poly(P,.14,(EARTHW,C),0);m.pop()
    # mouth
    m.push(0,0,KL/2+.10);m.poly([(-.95,-.1),(.95,-.1),(.95,.95),(.66,1.34),(-.66,1.34),(-.95,.95)],.36,(EARTHW,'#7c6650'),.04 if not lod else 0);arch=[(-.42,.05),(.42,.05),(.42,.60),(.28,.84),(0,.94),(-.28,.84),(-.42,.60)];m.push(0,0,.187);m.poly(arch,.006,(CLOTH,'#0c0806'),0)
    if fire:
        m.push(0,0,.006);m.poly([(-.35,.07),(.35,.07),(.35,.5),(.2,.68),(0,.76),(-.2,.68),(-.35,.5)],.004,(GLOW,'#ff7a2a'),0);m.push(0,0,.005);m.poly([(-.22,.08),(.22,.08),(.18,.38),(0,.54),(-.18,.38)],.004,(GLOW,'#ffc26a'),0);m.pop();m.pop();m.lamps.append([0,.7,KL/2+1.1,70.])
        for i in range(5):m.push(-.30+.15*i,.09+.05*(i%2),.05,rg.normal(0,.2));m.tube([[0,0,-.1],[0,.03,1.2+.2*(i%3)]],.045,(WOOD,'#8a6c4a'),n_(m,7,5));m.pop()
    else:m.lathe([(0,.14),(.3,.10),(.60,.0)],(EARTH2,'#6e6a66'),n_(m,16,8),.05,0,.5,wob=.1)
    m.pop();m.pop()
    # stoke holes on both sides; in the firing kiln they glow
    for i,q in enumerate(np.arange(-KL/2+2.0,KL/2-1.2,1.55)):
        for s in(1,-1):
            t=.86;x,y=w(q)*math.cos(t),kb(q)+h(q)*math.sin(t)**.8-.05;m.push(s*x,y,q,s*PI/2,-.72);m.lathe([(.17,-.05),(.16,.05),(.105,.055),(.10,.0)],(EARTHW,'#7a644c'),n_(m,14,7));m.lathe([(.11,.012),(0,.012)],(GLOW,'#ff8a3a') if fire and i%3 else (CLOTH,'#100b08'),10);m.pop()
    # doors for loading on the sunny side: bricked up while the fire burns
    for q in(-4.6,3.4):
        m.push(w(q)*.93,kb(q),q,PI/2);m.poly([(-.62,-.3),(.62,-.3),(.62,.95),(.34,1.28),(-.34,1.28),(-.62,.95)],.46,(EARTHW,'#85715a'),.04 if not lod else 0);D_=[(-.40,.0),(.40,.0),(.40,.80),(.22,1.04),(-.22,1.04),(-.40,.80)];m.push(0,0,.236);m.poly(D_,.008,(EARTHW,'#6a5846') if fire else (CLOTH,'#0e0a08'),0);m.pop()
        if fire and not lod:[m.box(-.38+.19*((i+j%2*.5)%4),.02+.13*j,.225,-.38+.19*((i+j%2*.5)%4)+.17,.14+.13*j,.262,(EARTHW,rg.choice(['#8a745a','#7a6650','#96806a'])),.012) for j in range(7) for i in range(4) if (i+j%2*.5)%4<3.6 or j%2==0]
        m.pop()
    soot=(STONE,'#26221e') # flues at the head
    for x in(-.84,-.42,0,.42,.84):y=kb(-KL/2);m.lathe([(.20,.55),(.17,1.15),(.155,1.48),(.105,1.48),(.105,1.2)],(EARTHW,'#84705a'),n_(m,12,6),x,y,-KL/2-.05,wob=.05);m.lathe([(.104,1.42),(0,1.38)],soot,8,x,y,-KL/2-.05)
    for s in(1,-1): # earth banked against the sides
        u=np.linspace(0,1,8);zz=np.linspace(-KL/2-.9,KL/2+.1,44 if not lod else 12);f=lambda q:min(1,max(0,min((q+KL/2+.9)/1.4,(KL/2+.1-q)/1.2)))**.6;G=np.array([[[s*(1.05+1.5*q*(.5+.5*f(z_))),kb(z_)+.62*f(z_)*(1-q)**1.5-.06+.02*math.sin(z_*3+q*5)*(q<.95),z_] for q in u] for z_ in zz]);m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#8c795c'),flip=s>0)
    m.quad([-3.4,kb(KL/2)-.07,KL/2],[3.4,kb(KL/2)-.07,KL/2],[3.4,kb(-KL/2-1)-.07,-KL/2-1],[-3.4,kb(-KL/2-1)-.07,-KL/2-1],(EARTH2,'#8c795c'),seg=2.5) # lies just below the slope; keeps light from coming from underneath
    for q in np.arange(-KL/2+1,KL/2,2.):m.solid(-1.6,q-1,1.6,q+1,-3,kb(q)+1.3)
    m.solid(-1.3,-KL/2-.4,1.3,-KL/2+.3,-3,kb(-KL/2)+1.4);m.solid(-1.,KL/2,1.,KL/2+.4,-1,1.4)
    if not lod:rowof(m,proto(Hu.tuft,'tuft'),[(s*x,kb(q)-.03,q) for s,x,q in zip(rg.choice([-1,1],90),rg.uniform(1.9,2.6,90),rg.uniform(-KL/2,KL/2-2,90))],(.3,.7))
    if not fire: # winter's use: jars of mash still stand in the doorways, straw mats ready
        P=[];[P.append((w(q)+dx,kb(q+dz),q+dz,hh,0)) for q in(-4.6,3.4) for dx,dz,hh in((.95,-.62,.78),(1.0,.66,.70),(1.62,-.30,.62))];jars(m,P);[capped(m,x,y,z,hh,'h#d8ccb0') for x,y,z,hh,_ in P]
    return m
def jfa(lod,seed=3615): # thrown jars drying in the air: big ones and small ones in rows
    m=Mesh(seed,lod);rg=m.rg;P=[]
    for j,z in enumerate(np.arange(-2.3,2.4,.78)):
        h=[.86,.74,.60,.80,.52,.66][j%6];x=-3.2
        while x<3.3:
            if rg.random()<.93:P.append((x+rg.normal(0,.02),0,z+rg.normal(0,.02),h*rg.uniform(.94,1.06),int(rg.random()<.12)))
            x+=h*.8+.10
    jars(m,P,CLAYR,True);[m.solid(-3.5,z-.3,3.5,z+.3,-1,.8) for z in np.arange(-2.3,2.4,.78)];return m
def jfb(lod,seed=3616): # fired jars waiting for the boats: the lower row upright, smaller ones turned over on their mouths, lids in piles
    m=Mesh(seed,lod);rg=m.rg;P=[]
    for j,z in enumerate((-1.25,-.45,.35)):
        h=[.84,.78,.66][j];x=-3.0
        while x<2.6:
            s=rg.uniform(.95,1.05);P.append((x,0,z,h*s,0))
            if rg.random()<.72:P.append((x,h*s-.01,z,h*.74,1))
            x+=h*.8+.05
    P+=[(rg.uniform(-3,1.5),0,1.15+rg.normal(0,.05),rg.uniform(.26,.44),int(rg.random()<.3)) for _ in range(0)]+[(-3.0+.46*i,0,1.12+.02*(i%3),.38+.05*(i%3),i%4==1) for i in range(11)]
    jars(m,P);[m.lathe([(.36*s,0),(.37*s,.02),(.32*s,.06),(.05,.11),(0,.12)],(GLAZE,rg.choice(JARC)),16,2.9,.055*i,.9-.8*(k),wob=.02) for k in range(3) for i in range(9-2*k) for s in(.9,)] if not lod else None
    m.solid(-3.4,-1.6,2.9,.75,-1,1.3);m.solid(-3.3,.9,2.,1.4,-1,.45);return m
def ptw(lod): # the potters' shed: kick wheels let into the floor, a jar built up from coils, clay beaten into a block, the trough of ash glaze
    m=Mesh(3617,lod);rg=m.rg;Ga.shed(m,10.4,4.8,2.55,1.35,col='#9c8656');wet=(EARTHW,'#8d7a66')
    for i,x in enumerate((-3.4,-.6,2.2)):
        m.lathe([(.62,.015),(.50,.02),(.47,-.10),(0,-.12)],(EARTH2,'#5c5044'),n_(m,22,10),x,0,-.4);m.lathe([(.05,0),(.05,.30),(.27,.31),(.285,.335),(.27,.36),(0,.36)],(WOOD,'#8a7054'),n_(m,20,10),x,0,-.4);h=[.80,.42,.62][i];r=h*.40
        m.lathe([(r*.62,0),(r*.9,h*.25),(r,h*.55),(r*.95,h*.80),(r*.90,h*.98),(r*.86,h),(r*.82,h*.96),(r*.9,h*.55),(0,h*.3)],wet,n_(m,26,12),x,.36,-.4,wob=.012)
        if i==1 and not lod:m.tube(np.c_[x+np.cos(np.linspace(0,5.6,26))*r*.9,np.full(26,.36+h+.022),-.4+np.sin(np.linspace(0,5.6,26))*r*.9],.028,wet,7)
        m.solid(x-.34,-.74,x+.34,-.06,-1,.36+h);m.box(x+.52,0,.10,x+1.15,.22,.42,(PLANK,'#8a7252'),.02 if not lod else 0);[m.tube([[x+.56,.24+.03*(k%2),.14+.07*k],[x+1.12,.24+.03*(k%2),.14+.07*k]],.022,wet,6) for k in range(4)] if not lod else 0 # coils
    Ne.Nm.wallc(m,-4.3,-1.6,0,1.3,.9);m.box(3.6,0,-1.9,4.9,.50,-.9,(PLANK,'#7c6448'),.03 if not lod else 0);m.quad([3.66,.44,-.96],[4.84,.44,-.96],[4.84,.44,-1.84],[3.66,.44,-1.84],(GLAZE,'#5a5040'));m.solid(3.6,-1.9,4.9,-.9,-1,.5)
    jars(m,[(-2.6+.62*i,0,-1.95,.58+.05*(i%3),0) for i in range(9)],CLAYR,True);m.solid(-2.9,-2.2,2.7,-1.7,-1,.7)
    if not lod:[m.box(x,.02,1.2+.1*k,x+.34,.05,1.27+.1*k,(WOOD,'#9a7c56'),.006) for k,x in((0,-2.1),(1,-2.0))];Go.basket(m,.9,1.5,.28,.24,0);Go.jar(m,4.5,1.2,.60,0,lid=False)
    return m
# ---- distillers
def smj(lod,seed=3621,nx=8,nz=5): # Samhaeju, the liquor of the three days of the pig: great jars sunk a little in the ground, paper over their mouths, straw round their necks
    m=Mesh(seed,lod);rg=m.rg;P=[];L=[]
    for i in range(nx):
        for j in range(nz):
            x=(i-(nx-1)/2)*.98+rg.normal(0,.02);z=(j-(nz-1)/2)*.98+rg.normal(0,.02);h=rg.uniform(.92,1.10);P.append((x,-.08,z,h,0));u=rg.random()
            if u<.5:L.append((x,-.08,z,h))
            elif u<.9 and not lod:capped(m,x,-.08,z,h,'h#dccfb2' if u<.75 else 'c#cabf9e')
            if rg.random()<.45 and not lod:r=h*.36;m.lathe([(r*.96,h*.80-.08),(r*1.16,h*.84-.08),(r*1.14,h*.93-.08),(r*.92,h*.95-.08)],(MAT,'#b89c58'),14,x,0,z,wob=.05)
            m.solid(x-.34,z-.34,x+.34,z+.34,-1,1.0)
    jars(m,P);lids(m,L);return m
def still(m,x,z,y,a=0,c='#5a3a24'): # sojutgori: a waisted vessel of jar clay on the cauldron, cold water in its hat, the spout lets the liquor drip
    m.push(x,y,z,a);m.lathe([(.36,0),(.40,.10),(.37,.26),(.23,.37),(.20,.42),(.24,.48),(.37,.60),(.39,.68),(.36,.70),(.33,.66),(0,.60)],(GLAZE,c),n_(m,26,12),wob=.008);m.lathe([(0,.72),(.30,.71),(.35,.74),(.38,.82),(.36,.83),(.33,.77),(0,.76)],(BRONZE,'#3a3634'),n_(m,22,10));m.lathe([(.33,.80),(0,.80)],(GLAZE,'#55707a'),n_(m,18,8));m.tube([[0,.50,.22],[0,.44,.48],[0,.36,.74]],[.034,.026,.020],(GLAZE,c),8);m.pop()
def sjg(lod): # the distillers' shed: a row of cauldrons with stills on them, jars that catch the drops, mash in tubs
    m=Mesh(3622,lod);rg=m.rg;Ga.shed(m,10.8,4.8,2.75,1.5)
    for i,x in enumerate((-3.9,-1.3,1.3,3.9)):
        Dn.big(m,x,-1.15,0,(FINE,'#c8b894'),0,i!=2)
        if i!=2:still(m,x,-1.15,.96,0);Go.jar(m,x,-.06+.20,.46,0,lid=False) if 0 else m.lathe([(.07,0),(.15,.13),(.145,.28),(.06,.42),(.075,.52),(.055,.52),(0,.45)],(GLAZE,['#4a2e1e','#d8dcd4','#5a3a26','#4a2e1e'][i]),n_(m,18,9),x,.82,-.34)
        if i!=2:m.box(x-.2,0,-.54,x+.2,.82,-.14,(PLANK,'#8a7252'),.02 if not lod else 0);m.solid(x-.2,-.54,x+.2,-.14,-1,1.3)
    for x in(-2.6,0,2.6):m.lathe([(.36,0),(.42,.20),(.44,.52),(.40,.52),(.39,.40),(0,.38)],(WOOD,'#8a7052'),n_(m,20,10),x,0,.95);m.lathe([(.395,.44),(0,.45)],(EARTH2,'#d8cfae'),n_(m,16,8),x,0,.95);m.solid(x-.4,.55,x+.4,1.35,-1,.55)
    jars(m,[(-4.7+.02*i,0,.3+.75*i,.72,0) for i in range(2)]+[(4.7,0,.3+.7*i,.66,0) for i in range(2)]);return m
def stb(lod): # rice is steamed for the mash and spread on mats to cool
    m=Mesh(3623,lod);rg=m.rg;Ga.shed(m,8.2,4.4,2.6,1.35)
    for i,x in enumerate((-2.6,-.2)):
        Dn.big(m,x,-1.0,0,(FINE,'#c8d0cc'),0,True);m.lathe([(.50,0),(.56,.06),(.66,.52),(.70,.56),(.64,.57),(.58,.46),(0,.46)],(EARTHW,'#7c6450'),n_(m,26,12),x,.93,-1.0);m.lathe([(.60,.50),(.3,.60),(0,.63)],(EARTH2,[4.4,4.3,4.0]),n_(m,22,10),x,.93,-1.0,wob=.03);[m.box(s*.66-.06,1.17,-1.05,s*.66+.06,1.23,-.95,(EARTHW,'#7c6450'),.01) for s in()]
    for x0,x1 in((-3.8,-1.3),(-1.0,1.6)):Mk.matg(m,x0,x1,.55,1.9);n=(18,10) if not lod else(5,4);X,Z=np.meshgrid(np.linspace(x0+.15,x1-.15,n[0]),np.linspace(.68,1.77,n[1]),indexing='ij');E=np.minimum(np.minimum(X-x0-.15,x1-.15-X),np.minimum(Z-.68,1.77-Z));m.grid(np.stack([X,.03+.075*np.clip(E/.2,0,1)**.6+.018*np.sin(X*9+Z*4)*np.sin(Z*11)*(E>.01),Z],-1),np.stack([X,Z],-1),(EARTH2,[4.3,4.2,3.8]),flip=True)
    Hs.firewood(m,2.9,-1.5,1.8,1.3) if not lod else m.box(2.1,0,-1.8,3.7,1.3,-1.2,(WOOD,'#9a7a54'),0,.6);m.solid(2.0,-1.9,3.8,-1.1,-1,1.3);jars(m,[(2.5,0,.4,.85,0),(3.3,0,.5,.80,0)]);Mk.ki(m,2.4,1.5,.02,None,.4) if not lod else None;return m
def nrk(lod): # cakes of yeast: wheat bran trodden in a round frame, ripening in straw on a rack
    m=Mesh(3624,lod);rg=m.rg;O=[];M=[]
    for x in(-2.0,0,2.0):[m.tube([[x,-.3,z],[x,1.75,z]],.04,LOG,n_(m,7,5)) for z in(-.42,.42)]
    for y in(.42,.98,1.54):
        [m.tube([[-2.15,y,z],[2.15,y,z]],.032,LOG,n_(m,7,5)) for z in(-.42,0,.42)];m.box(-2.1,y+.03,-.48,2.1,y+.065,.48,(MAT,'#bca25e'),.012 if not lod else 0,.4)
        for x in np.arange(-1.92,1.95,.31):[(O.append((x+rg.normal(0,.01),y+.09,z+rg.normal(0,.01))),M.append(rotm(rg.uniform(0,6))*rg.uniform(.92,1.06))) for z in(-.26,.20) if rg.random()<.92]
    if lod:[m.box(-2.,y+.06,-.4,2.,y+.13,.36,(EARTH2,'#b89c68'),0) for y in(.42,.98,1.54)]
    else:m.scatter(proto(lambda q:q.lathe([(0,-.030),(.118,-.032),(.134,-.012),(.134,.012),(.118,.032),(.03,.020),(0,.018)],(EARTH2,'#ffffff'),18),'nuruk'),M,O,.10,cols=[lin(rg.choice(['#c4a872','#b89a64','#a88c5c','#ccb684'])) for _ in O])
    m.solid(-2.1,-.5,2.1,.5,-1,1.7);return m
def sob(lod): # soju for the city: bottles on a mat, jars in nets of straw rope, a dipper and small cups
    m=Mesh(3625,lod);rg=m.rg;Mk.matg(m,-1.5,1.5,-.6,.7);bt=lambda q:q.lathe([(.055,0),(.095,.05),(.10,.14),(.07,.23),(.030,.30),(.032,.36),(.042,.375),(.026,.375),(0,.33)],(GLAZE,'#ffffff'),16)
    O=[(-1.25+.24*i+rg.normal(0,.01),.02,z) for i in range(7) for z in(-.35,-.10)];(m.scatter(proto(bt,'sojubt'),[rotm(rg.uniform(0,6))*rg.uniform(.92,1.12) for _ in O],O,.06,cols=[lin(rg.choice(['#d8dcd4','#e2e4da','#5a3a26','#6a4630','#cfd6d0'])) for _ in O]) if not lod else m.box(-1.3,.02,-.45,.3,.34,0,(GLAZE,'#a8a294'),.05))
    for x,z in((.75,-.2),(1.2,.18)):
        jars(m,[(x,.02,z,.62,0)]);capped(m,x,.02,z,.62,'h#d8ccb0')
        if not lod:[m.tube([[x+.255*math.cos(a+.3*q),.04+.14*k,z+.255*math.sin(a+.3*q)] if 0 else [x+(.16+.095*math.sin(min(k/3,1)*PI*.62))*math.cos(a+.26*q*k),.05+.17*k,z+(.16+.095*math.sin(min(k/3,1)*PI*.62))*math.sin(a+.26*q*k)] for k in range(4)],.009,(MAT,'#b49a58'),5) for a in np.linspace(0,2*PI,9)[:-1] for q in(1,-1)]
    m.lathe([(.05,0),(.09,.02),(.15,.11),(.14,.11),(0,.03)],(GLAZE,'#d8dcd4'),16,-.5,.02,.35);[m.lathe([(.02,0),(.045,.04),(.04,.04),(0,.015)],(GLAZE,'#e0e4dc'),10,-.15+.13*i,.02,.40) for i in range(4)];m.solid(-1.3,-.45,1.45,.45,-1,.55);return m
# ---- the infirmary
def board(t):
    def f(lod):
        h=Up.hang;Up.hang=lambda m,_,*a:h(m,t,*a)
        try:return Up.hjg(lod)
        finally:Up.hang=h
    return f
def bym(lod,seed=3631,L=2.5): # hut for one sick person: poles leaned together, mats and straw over them, a bed of straw
    m=Mesh(seed,lod);rg=m.rg;H_,W=1.72,1.35;nx,nz=(16,12) if not lod else(4,2)
    for s in(1,-1):
        V,Z=np.meshgrid(np.linspace(0,1,nx),np.linspace(-L/2,L/2,nz),indexing='ij');b=rg.uniform(0,6);O_=.05*np.sin(V*9+b)*np.sin(Z*4+b)+.03*np.sin(V*23+Z*5);X=s*(W*V+.10*np.sin(V*PI)+O_*.7+.02);Y=H_*(1-V)+.10*np.sin(V*PI)+O_*.7+.03;G=np.stack([X,np.maximum(Y,-.03),Z+rg.normal(0,.02,Z.shape)],-1);m.grid(G,np.stack([Z*.8,V*1.9],-1),(MAT,'#b09a62'),flip=s<0);m.grid(G-np.array([s*.06,.07,0]),np.stack([Z*.8,V*1.9],-1),(MAT,'#8f7c50'),flip=s>0)
        for z in(-L/2+.1,0,L/2-.1):m.tube([[s*(W-.05),-.2,z],[-s*.10,H_+.12,z]],.032,LOG,n_(m,7,5))
        m.solid(min(s*.55,s*W),-L/2,max(s*.55,s*W),L/2,-1,1.1)
    m.tube([[0,H_+.05,-L/2-.12],[0,H_+.05,L/2+.15]],.04,LOG,n_(m,7,5));m.push(0,0,-L/2+.03);m.poly([(-W,0),(W,0),(0,H_)],.03,(MAT,'#a08c58'),0);m.pop();m.solid(-W,-L/2-.05,W,-L/2+.08,-1,1.6)
    m.box(-.50,0,-L/2+.15,.42,.09,L/2-.35,(MAT,'#c4ae70'),.03 if not lod else 0,.4);X,Z=np.meshgrid(np.linspace(-.42,.36,9),np.linspace(-L/2+.55,L/2-.5,12),indexing='ij');m.grid(np.stack([X,.11+.05*np.sin(X*7+1)*np.sin(Z*4+seed)+.03,Z],-1),np.stack([X,Z],-1),(CLOTH,'#9a9486'),flip=True);m.box(-.25,.10,-L/2+.22,.20,.22,-L/2+.42,(WOOD,'#8a7052'),.03 if not lod else 0) # blanket, wooden pillow
    m.lathe([(.05,0),(.08,.02),(.10,.07),(.09,.07),(0,.02)],(GLAZE,'#c8ccc0'),12,.62,0,L/2-.35)
    if not lod:Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.uniform(-1.1,1.1),.012,rg.uniform(-L/2,L/2+.6)) for _ in range(120)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.4),['#cdb878','#b0a060','#a89858'])
    return m
def gru(lod): # where gruel and medicine are boiled: two cauldrons, a bench with bowls, a pot with a handle for decoctions, herbs hung to dry
    m=Mesh(3633,lod);rg=m.rg;Ga.shed(m,7.4,4.2,2.5,1.25);Dn.big(m,-2.3,-1.0,0,(FINE,'#d8d2bc'),0,True);Dn.big(m,.0,-1.0,0,(FINE,'#c8c2aa'),0,False);Mk.tabl(m,-2.9,-.2,1.0,1.65,.55)
    if not lod:[m.lathe([(.045,0),(.075,.02),(.095,.075),(.085,.075),(0,.025)],(GLAZE,rg.choice(['#d8dcd4','#c8ccbe','#8a6a4c'])),12,-2.7+.24*i,.57,1.2+.24*(i%2)) for i in range(10)]
    for i in range(3):m.box(1.55+.62*i,0,-1.5,2.0+.62*i,.24,-1.05,(EARTHW,'#8a765c'),.04 if not lod else 0);m.lathe([(.07,0),(.13,.05),(.14,.13),(.10,.19),(.11,.21),(.0,.22)],(GLAZE,'#6a5038'),n_(m,16,8),1.775+.62*i,.24,-1.275);m.tube([[1.89+.62*i,.36,-1.2],[2.05+.62*i,.42,-1.05]],.018,(GLAZE,'#6a5038'),6)
    m.solid(1.5,-1.55,3.3,-1.0,-1,.5);m.tube([[-3.5,2.3,1.7],[3.5,2.3,1.7]],.03,LOG,6)
    if not lod:[m.lathe([(0,0),(.05,-.06),(.11,-.34),(.06,-.38),(0,-.36)],(MAT,rg.choice(['#8a8c54','#a09058','#6e7a48'])),9,x,2.28,1.7,wob=.12) for x in np.arange(-3.0,3.1,.42)]
    jars(m,[(2.9,0,.4,.78,0),(2.9,0,1.15,.64,0)]);return m
# ---- boat builders
CHIP=['#d8bd90','#c8a878','#e0c8a0','#b8976a']
def chips(m,x0,x1,z0,z1,n):
    if m.lod:return
    rg=m.rg;O=[(rg.uniform(x0,x1),.012,rg.uniform(z0,z1)) for _ in range(n)];m.scatter(proto(lambda q:q.box(-.05,-.004,-.02,.05,.006,.02,(FINE,'#ffffff'),0),'wchip'),[rotm(rg.uniform(0,6),rg.normal(0,.25),rg.normal(0,.25))*rg.uniform(.5,1.6) for _ in O],O,.1,cols=[lin(rg.choice(CHIP)) for _ in O])
def horse(m,x,z,w,h): # low trestle under a hull
    m.box(x-w/2,h-.16,z-.11,x+w/2,h,z+.11,(WOOD,'#8c7452'),.02 if not m.lod else 0,.7,ax=0);[m.tube([[x+s*w*.40,-.25,z+q*.24],[x+s*w*.36,h-.10,z+q*.04]],.055,LOG,n_(m,8,5)) for s in(1,-1) for q in(1,-1)];m.solid(x-w/2,z-.15,x+w/2,z+.15,-1,h-.05)
NW='#d0b488' # new wood
def bfa(lod): # first day of a boat: the thick planks of its flat bottom, pegged edge to edge on trestles, the first strake bent on with clamps
    m=Mesh(3641,lod);rg=m.rg;[horse(m,0,z,3.0,.62) for z in(-4.6,-1.6,1.6,4.6)];H=Ga.Hull(12.4,(.95,1.45,.95),(.42,.34,.40),.0,1,.10,.15,.25);m.push(0,.62,0);Ga.hull(m,H,None,NW,beams=());n=6 if not lod else 1
    for i in range(n):a,b=i/n*2-1,(i+.97)/n*2-1;t=np.linspace(0,1,13 if not lod else 5);x=H.q(H.w,t)-.06;z=(t-.5)*12.3;P=np.stack([np.stack([x*a,0*z+.10,z],-1),np.stack([x*b,0*z+.10,z],-1)],1);Ga.gr(m,P,np.stack([P[...,2]+i*.4,P[...,0]],-1)/1.2,(WOOD,rg.choice(['#d2b78c','#c4a678','#dcc49c'])),(0,1,0))
    for z in(-4.,-1.3,1.4,4.1):m.box(-1.2,.10,z-.10,1.2,.24,z+.10,(WOOD,'#b89868'),.015 if not lod else 0,.7,ax=0);[m.lathe([(0,.27),(.03,.27),(.03,.24)],(WOOD,'#7a6040'),7,x,0,z) for x in np.linspace(-1.05,1.05,6)] if not lod else 0
    for s in(1,-1):
        for t in(.16,.38,.62,.84):p=H.at(t,1.,s);m.box(p[0]-.16,p[1]-.02,p[2]-.05,p[0]+.16,p[1]+.06,p[2]+.05,(WOOD,'#8a7050'),.01 if not lod else 0);m.box(p[0]+s*.13-.03,p[1]-.34,p[2]-.045,p[0]+s*.13+.03,p[1]+.05,p[2]+.045,(WOOD,'#8a7050'),.01 if not lod else 0)
    m.pop();chips(m,-2.6,2.6,-6.4,6.4,420);m.solid(-1.5,-6,1.5,6,-1,1.);return m
def props(m,H,y0,L): # poles that hold the sides, a walking plank on bearers
    for s in(1,-1):
        for t in L:p=H.at(t,.72,s);m.tube([[p[0]+s*1.15,-.2,p[2]],[p[0]+s*.05,y0+p[1],p[2]]],.05,LOG,n_(m,8,5))
def bfb(lod): # half grown: four strakes up, the cross beams going in, planks leaning ready
    m=Mesh(3642,lod);rg=m.rg;[horse(m,0,z,3.2,.66) for z in(-5,-1.7,1.7,5)];H=Ga.Hull(14.,(1.10,1.72,1.0),(1.32,1.10,1.25),.0,4,.42,1.3,1.5);m.push(0,.66,0);Ga.hull(m,H,None,'#c6aa7e',beams=(.22,.5));m.solid(-1.9,-6.8,1.9,6.8,-3,1.1)
    for t in(.3,.4,.62,.72,.82): # ribs of thin poles between the sides
        p=H.at(t,.55);m.tube([[-p[0]+.08,p[1],p[2]],[p[0]-.08,p[1],p[2]]],.045,(WOOD,'#a8885c'),n_(m,8,5))
    m.pop();props(m,H,.66,(.14,.34,.56,.78));x=3.3
    for z in(-3.2,0,3.2):[m.tube([[x+q*.35,-.2,z],[x,.95,z]],.04,LOG,n_(m,7,5)) for q in(1,-1)];m.tube([[x-.5,.93,z],[x+.4,.93,z]],.04,LOG,6)
    m.box(x-.30,.96,-4.,x+.12,1.01,4.,(PLANK,'#a88c62'),.01 if not lod else 0,.6,ax=2);m.floor(x-.3,-4,x+.12,4,1.01);chips(m,-3.,3.8,-7.4,7.4,520)
    for i in range(5):m.push(-2.55-.08*i,0,-3.+1.2*i,0,0,-.42);m.box(-.16,0,-.02,.16,2.9,.03,(PLANK,rg.choice(['#cdb184','#bda074','#d8c098'])),.006 if not lod else 0,.7,ax=1);m.pop()
    return m
def bfc(lod): # nearly done: on rollers, head toward the water, seams stopped with bark fibre, the mast ready beside it
    m=Mesh(3643,lod);rg=m.rg;[m.tube([[-2.2,.13,z+rg.normal(0,.05)],[2.2,.13,z+rg.normal(0,.05)]],.13,(WOOD,'#8c7452'),n_(m,10,6)) for z in(-5.2,-2.7,-.2,2.3,4.8)];H=Ga.Hull(15.5,(1.15,1.85,1.15),(1.62,1.30,1.50),.0,5,.50,1.6,1.9);m.push(0,.27,0);Ga.hull(m,H,.42,'#bca078',beams=(.2,.46,.8),edge=True);m.solid(-1.95,-7.5,1.95,7.5,-3,1.3)
    if not lod: # pale fibre in the seams
        for s in(1,-1):
            for j in range(1,5):t=np.linspace(.02,.98,24);m.tube(H.at(t,np.full(24,j/5-.008),s,.018),.012,(MAT,'#d8cca8'),4,cap=False)
    m.pop();props(m,H,.27,(.2,.5,.8));[m.box(3.2-.3,0,z-.12,3.2+.5,.28,z+.12,(WOOD,'#8c7452'),.02) for z in(-3.4,2.6)];m.tube([[3.3,.38,-4.6],[3.3,.37,0],[3.3,.36,4.4]],[.13,.115,.07],(WOOD,'#d0b88c'),n_(m,12,6));m.solid(3.0,-4.6,3.7,4.4,-1,.5);chips(m,-3.2,4.0,-7.8,7.8,300);return m
def swp(lod): # a trunk raised on high trestles and sawn lengthwise with a frame saw, one man above, one below
    m=Mesh(3644,lod);rg=m.rg
    for x,h in((-1.9,1.55),(1.9,1.35)):[m.tube([[x+q*.10,-.3,s*.75],[x-q*.06,h+.18,-s*.28]],.07,LOG,n_(m,8,5)) for s in(1,-1) for q in(1,)];m.tube([[x,h,-.5],[x,h,.5]],.07,LOG,n_(m,8,5));m.solid(x-.2,-.8,x+.2,.8,-1,h+.1)
    m.push(0,1.72,0,0,0,-.053);r=.26;L=5.6;A=np.linspace(-PI/2+.0,PI/2,12 if not lod else 5) # trunk in two halves with the cut between them as far as the saw has come
    for s in(1,-1):
        pr=[(s*(.006+r*math.cos(a)),r*math.sin(a)) for a in A];P=np.array([[[x,y,z] for z,y in pr] for x in(-L/2,0,L/2)]);Ga.gr(m,P,np.stack([P[...,0],P[...,1]+s*.3],-1)/1.2,(WOOD,'#8e6e4c'),(0,0,s))
        for e in(1,-1):Q=[(-e*z,y) for z,y in pr];m.push(e*L/2,0,0,e*PI/2);m.poly(Q if s*e<0 else Q[::-1],.01,(WOOD,'#d8bd90'),0);m.pop()
    m.box(-L/2,-.24,-.007,-.1,.24,.007,(FINE,'#4a3a28'),0);m.pop();m.solid(-2.8,-.3,2.8,.3,-1,1.9)
    m.box(-.62,.78,-.004,-.52,2.72,.004,(BRONZE,'#8a8a88'),0);[m.box(-.62,y,-.03,-.10,y+.05,.03,(WOOD,'#a88858'),.01) for y in(.74,2.70)];m.box(-.14,.74,-.03,-.09,2.75,.03,(WOOD,'#a88858'),.01);[m.tube([[-.58,y,-.32],[-.58,y,.32]],.02,(WOOD,'#a88858'),7) for y in(.76,2.73)]
    if not lod:O=[(-.55+rg.normal(0,.35),.015+.06*math.exp(-(i%7)*.4),rg.normal(0,.28)) for i in range(260)];m.scatter(proto(lambda q:q.box(-.012,-.004,-.012,.012,.004,.012,(FINE,'#ffffff'),0),'wdust'),[rotm(rg.uniform(0,6),rg.normal(0,.4))*rg.uniform(.6,1.8) for _ in O],O,.1,cols=[lin('#e0c89c')]*len(O));m.lathe([(0,.09),(.25,.06),(.62,0)],(EARTH2,'#d8c094'),18,-.55,0,0,wob=.1)
    return m
def plk(lod): # planks for the sides, stacked with laths between them so that they dry slowly; pine logs beside them
    m=Mesh(3645,lod);rg=m.rg;y=.18;[m.box(-.95,0,z-.09,.95,.18,z+.09,(WOOD,'#7c6648'),.02 if not lod else 0) for z in(-2.2,0,2.2)]
    for k in range(7 if not lod else 1):
        if lod:m.box(-.88,.18,-2.9,.88,.95,2.9,(PLANK,'#bda074'),0,.6,ax=2);break
        x=-.9
        while x<.72:w=rg.uniform(.26,.36);m.box(x,y,-2.9+rg.normal(0,.10),x+w-.02,y+.065,2.9+rg.normal(0,.10),(PLANK,rg.choice(['#cdb184','#bda074','#d8c098','#b0946a'])),.006,.7,ax=2);x+=w
        y+=.065;[m.box(-.92,y,z-.025,.92,y+.04,z+.025,(WOOD,'#a08458'),0) for z in(-2.2,0,2.2)];y+=.04
    m.solid(-.95,-3,.95,3,-1,.95);[m.tube([[1.55+.40*i+.02,r_,-2.6+.1*i],[1.55+.40*i,r_,2.5]],[r_,r_*.84],(WOOD,rg.choice(['#8e6e4c','#9c7a54','#7c6044'])),n_(m,12,6)) for i,r_ in enumerate((.21,.19,.20))];m.tube([[1.76,.50,-2.4],[1.75,.50,2.3]],[.17,.15],(WOOD,'#8e6e4c'),n_(m,12,6));m.solid(1.3,-2.6,2.6,2.5,-1,.6);return m
def wks(lod): # the carpenters' shed: blocks, adzes, mallets, augers, an ink line, boxes of oak pegs, bark fibre for the seams, a plank bent over a low fire
    m=Mesh(3646,lod);rg=m.rg;Ga.shed(m,8.4,4.2,2.5,1.25);W=(WOOD,'#a8885c');IR=(BRONZE,'#4a4846')
    for x in(-2.7,-.4):m.tube([[x-.8,.24,.3],[x+.8,.24,.3]],.23,(WOOD,'#8a6c48'),n_(m,12,6));m.solid(x-.8,.05,x+.8,.55,-1,.45)
    if not lod:
        for i,x in enumerate((-3.1,-2.3,-.8,.0)): # adzes and mallets on the blocks
            m.tube([[x,.49,.1],[x+.10,.50,.62]],.016,W,6);m.box(x-.05,.455,.05,x+.05,.535,.16,IR if i%2==0 else W,.012)
        for i in range(9):m.tube([[-3.6+.26*i,1.15,-2.02],[-3.58+.26*i,1.15+.5+.06*(i%3),-2.02]],.014,W,6);m.box(-3.64+.26*i,1.60+.06*(i%3),-2.04,-3.54+.26*i,1.72+.06*(i%3),-2.0,IR,.008)
        m.box(-3.9,1.38,-2.06,-1.2,1.44,-2.02,W,.005);O=[(rg.uniform(1.06,1.64),.20+rg.uniform(0,.06),rg.uniform(-1.56,-1.14)) for _ in range(170)];m.scatter(proto(lambda q:q.box(-.06,-.011,-.011,.06,.011,.011,(FINE,'#ffffff'),.003),'opeg'),[rotm(rg.uniform(0,6),0,rg.normal(0,.3)) for _ in O],O,.1,cols=[lin(rg.choice(['#a07c50','#b08c5c','#8c6c44'])) for _ in O])
    Go.tray(m,1.0,1.7,-1.6,-1.1,.0,.24,(WOOD,'#8a7050'));m.solid(1.,-1.6,1.7,-1.1,-1,.3);m.lathe([(0,.52),(.28,.44),(.46,.20),(.52,0)],(MAT,'#a8946a'),n_(m,18,8),2.9,0,-1.3,wob=.10);m.solid(2.4,-1.8,3.4,-.8,-1,.4)
    # the plank over the fire: one end under a log, stones on the other
    m.push(0,0,2.9);m.tube([[-3.0,.26,-.5],[-3.0,.26,.5]],.26,(WOOD,'#7c6044'),n_(m,10,6));m.tube([[.2,.44,-.5],[.2,.44,.5]],.40,(WOOD,'#7c6044'),n_(m,12,6));X=np.linspace(-3.2,3.0,22 if not lod else 7);Y=np.where(X<.2,.52+(X+3)*.105,.86-.055*(X-.2)**2)
    for z0 in(-.2,):P=np.stack([np.stack([X,Y,0*X+z0],-1),np.stack([X,Y,0*X+z0+.36],-1)],1);U=np.stack([P[...,0],P[...,2]],-1)/1.2;Ga.gr(m,P,U,(WOOD,'#c8ac7c'),(0,1,0));Ga.gr(m,P-[0,.06,0],U,(WOOD,'#7a6044'),(0,-1,0));[Ga.gr(m,np.stack([P[:,e],P[:,e]-[0,.06,0]],1),U,(WOOD,'#c0a474'),(0,0,1 if e else -1)) for e in(0,1)]
    [m.lathe([(0,.16),(.12,.13),(.19,.02),(.12,-.08),(0,-.10)],gst(rg,.6,.9,GST),n_(m,10,6),x,float(np.interp(x,X,Y))+.10,-.02) for x in(2.35,2.78)];m.lathe([(0,.05),(.30,.04),(.45,0)],(EARTH2,'#3a3430'),n_(m,14,7),1.5,0,0,wob=.1);m.solid(-3.2,-.5,3.,.5,-1,.7)
    if not lod:m.scatter(proto(lambda q:q.box(-.05,-.03,-.04,.05,.03,.04,(STONE,'#ffffff'),.012),'coal'),[rotm(rg.uniform(0,6),rg.uniform(0,3)) for _ in range(40)],[(1.5+rg.normal(0,.15),.05+rg.uniform(0,.05),rg.normal(0,.12)) for _ in range(40)],.1,cols=[np.array([2.4,.45,.06]) if rg.random()<.45 else lin('#2a2624') for _ in range(40)])
    m.pop();chips(m,-4.,4.,-.6,3.6,360);return m
def brc(lod):return Up.crag(lod,3651,46.,11.,top=7.,lean=.34) # the rocky end of Bamseom
def brd(lod):return Up.crag(lod,3652,30.,7.,top=5.,lean=.4)
def bgd(lod): # Bugundang, the shrine of the island's guardian: one bay of plain wood under tiles, its doors open; table, candles, rice and wine before a red curtain
    def furn(m,X,Z,b):
        y=b+.012;J.table(m,0,-.55,y,1.5,.55,.80,'#4a2418');[Na.candle(m,s*.95,-.5,y,.95) for s in(1,-1)];m.box(-1.15,y+.9,-1.02,1.15,y+2.1,-.99,(CLOTH,'#8a2a20'),0);m.box(-.62,y+.95,-.985,.62,y+2.02,-.965,(CLOTH,'#c8a45c'),0);m.box(-.56,y+1.01,-.964,.56,y+1.96,-.955,(HANJI,'#a89a78'),0);Mk.matg(m,-.9,.9,.15,1.0,y)
        if not m.lod:[m.lathe([(0,0),(.05,0),(.045,.05),(.10,.07),(.105,.085),(0,.08)],(BRONZE,'#9a7c3c'),12,-.5+.25*i,y+.82,-.45) for i in range(5)];[m.lathe([(.105,.0),(.06,.07),(0,.10)],(EARTH2,c),12,-.5+.25*i,y+.895,-.45) for i,c in enumerate(([4.4,4.3,4.1],'#8a4a30','#c8a050',[4.4,4.3,4.1],'#6a7a3c'))]
    m=pav(lod,3653,[-1.5,1.5],[-1.3,1.3],t=.30,b=.34,hc=2.35,r=.12,st=lambda s,i:dict(style='door',nl=4,open_=.95,kind='grid' if 0 else 'diag',low=.5,tr=0) if s=='F' else dict(style='wall'),roof_='gab',out=.50,ov=.85,figs=0,steps=(('F',0,1.2),),boards=[],ceil=False,furn=furn);hang_=Up.hang;hang_(m,'府君堂',.34+2.35-.18,1.3+.16,.26);return m
# ---- the islands' beasts and leaves
def hay(lod,seed=3661): # stack of dry grass round a pole, for winter and wet days
    m=Mesh(seed,lod);rg=m.rg;m.lathe([(1.25,0),(1.42,.5),(1.38,1.1),(1.05,1.75),(.55,2.35),(.12,2.72),(0,2.75)],(EARTH2,'#8f8248'),n_(m,34,12),0,0,0,wob=.05);m.tube([[0,2.4,0],[.03,3.3,0]],.045,LOG,7);m.solid(-1.2,-1.2,1.2,1.2,-1,2.)
    if not lod:
        O=[];M=[]
        for _ in range(1900):t=rg.uniform(0,2*PI);h=2.5*rg.uniform(0,1)**1.25+.02;r=float(np.interp(h,[0,.5,1.1,1.75,2.35,2.72],[1.27,1.44,1.40,1.07,.57,.14]));O.append((r*math.sin(t),h,r*math.cos(t)));M.append(rotm(t+rg.normal(0,.5),rg.uniform(.9,1.7))*rg.uniform(1.1,2.))
        m.scatter(proto(Mk.strawp,'strawp'),M,O,.12,cols=[lin(rg.choice(['#c0b070','#a89c58','#8f8a4c'])) for _ in O]);Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.normal(0,1.5),.012,rg.normal(0,1.5)) for _ in range(140)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.5),['#c0b070','#a89c58'])
    return m
def wht(lod): # the herdsman's lookout: a floor on four posts under a hood of straw, a ladder
    m=Mesh(3662,lod);rg=m.rg;y=1.75
    for x in(-1.15,1.15):
        for z in(-.95,.95):m.tube([[x*1.12,-.4,z*1.12],[x,3.35,z]],.07,LOG,n_(m,9,5));m.solid(x*1.1-.1,z*1.1-.1,x*1.1+.1,z*1.1+.1,-1,3)
    for z in(-.95,.95):m.tube([[-1.35,y-.08,z],[1.35,y-.08,z]],.06,LOG,n_(m,8,5))
    for i in range(13 if not lod else 1):m.tube([[-1.2+.2*i,y,-1.15],[-1.2+.2*i,y,1.15]],.055,(WOOD,'#9a8060'),7) if not lod else m.box(-1.25,y-.06,-1.15,1.25,y+.05,1.15,(WOOD,'#9a8060'),0)
    m.box(-1.1,y+.05,-1.0,1.1,y+.075,1.0,(MAT,'#c4ae70'),.006 if not lod else 0,.5);m.floor(-1.25,-1.15,1.25,1.15,y+.08);Nd.thatch(m,2.5,2.2,3.35,1.0,ov=.45,col='#a08c58')
    for s in(1,-1):m.tube([[s*.24+.5,-.1,2.05],[s*.24+.5,y+.35,1.12]],.035,LOG,7)
    [m.tube([[.24,.32+.36*i,1.86-.19*i],[.76,.32+.36*i,1.86-.19*i]],.025,LOG,6) for i in range(5)];return m
def leaf(q):q.poly([(0,-.055),(.03,-.035),(.042,0),(.028,.035),(0,.062),(-.028,.035),(-.042,0),(-.03,-.035)],.001,(HANJI,'#ffffff'),0)
def mlb(lod): # mulberry leaves for the silkworms, picked into baskets; a round tray with worms
    m=Mesh(3663,lod);rg=m.rg;O=[];M=[]
    for x,z,r,h in((-.62,0,.34,.36),(.15,-.1,.38,.34)):
        Go.basket(m,x,z,r,h,0);m.lathe([(r*.95,h*.85),(r*.7,h*1.08),(0,h*1.25)],(EARTH2,'#4c6a30'),14,x,0,z)
        for _ in range(230):t=rg.uniform(0,6.28);q=math.sqrt(rg.random())*r;O.append((x+q*math.sin(t),h*(1.27-.30*(q/r)**2)+rg.uniform(-.01,.03),z+q*math.cos(t)));M.append(rotm(rg.uniform(0,6),-PI/2+rg.normal(0,.5),rg.normal(0,.4))*rg.uniform(.8,1.5))
    m.lathe([(.44,.0),(.47,.06),(.45,.06),(.43,.02),(0,.02)],(MAT,'#c8a870'),n_(m,26,10),.95,.0,.35)
    for _ in range(90):t=rg.uniform(0,6.28);q=math.sqrt(rg.random())*.40;O.append((.95+q*math.sin(t),.032,.35+q*math.cos(t)));M.append(rotm(rg.uniform(0,6),-PI/2+rg.normal(0,.2))*rg.uniform(.7,1.2))
    if not lod:m.scatter(proto(leaf,'mleaf'),M,O,.2,cols=[lin(rg.choice(['#5c7a34','#4c6a2c','#6c8a40','#547430'])) for _ in O]);W=[(.95+q*math.sin(t),.045,.35+q*math.cos(t)) for q,t in zip(np.sqrt(rg.random(46))*.38,rg.uniform(0,6.28,46))];m.scatter(proto(lambda q:q.tube([[-.03,0,0],[-.01,.006,.004],[.012,.002,-.003],[.032,.002,0]],[.004,.0055,.0055,.004],(FINE,'#ffffff'),6),'sworm'),[rotm(rg.uniform(0,6)) for _ in W],W,.05,cols=[lin('#e8e4d4')]*len(W))
    m.solid(-.95,-.45,.5,.3,-1,.45);return m
KIND=dict(psu=psu,bgy=lambda l:bgn(l,3602,['宣禧墓']),okl=lambda l:okl(l,1),okm=lambda l:okl(l,0),jfa=jfa,jfb=jfb,ptw=ptw,smj=smj,smk=lambda l:smj(l,3626,5,4),sjg=sjg,stb=stb,nrk=nrk,sob=sob,hwg=board('西活人署'),bym=bym,byn=lambda l:bym(l,3632,2.9),gru=gru,
  bfa=bfa,bfb=bfb,bfc=bfc,swp=swp,plk=plk,wks=wks,brc=brc,brd=brd,bgd=bgd,hay=hay,wht=wht,mlb=mlb)
OWN=set(KIND);SHR={'bgy'};RAW=OWN-{'bgy','hwg','bgd'};DULL=set();KEEP=Ne.KEEP+('okjar','okjarr','oklid','kclod','nuruk','sojubt','wchip','wdust','opeg','mleaf','sworm')
def build(kind='psu',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
