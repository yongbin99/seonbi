# The northern sites as in early summer 1800: Daebodan, the altar for three Ming emperors behind the palace; Yuksanggung and Seonhuigung, shrines of two royal consorts; Sujingung, shrine of royal children who left no heirs; the kitchen office Naejasi; the king's own purse Naesusa; Banchon, the village of the academy's people; the valley of Samcheong-dong. build(kind, lod). Front of every model is +z.
# Recorded: size of the altar of Daebodan (39 by 30 feet, 5 high, nine steps on each side), of the walled square round it, its red gates, its two burial stones and what lay round it (after Jung and Sim 2013); of Seonhuigung three bays by two, platform of three courses, walls of brick; of Naengcheonjeong three bays, two rooms and a floor; of Sujingung five rooms with 15 tablets.
# Guessed: all other plans, all heights, the furniture. The remaining buildings are models of older areas, used again.
from seobu import *
import seobu as Se,sajik as Sj,huwon as Hw
WAY='#5e5a58'
# ---- Daebodan
PX,PN,PS=15.95,-12.1,17.05 # the walled square, from the middle of the altar
def dbt(lod): # altar with nine steps on each side, on a paved platform; two stones over the pits for the offerings
    m=Mesh(2201,lod);rg=m.rg;h0=.50;h=1.55;w,d=6.05,4.65;tier(m,-PX,PX,PN,PS,h0,0,rg,cap=.2);s=.50 if not lod else 1.6
    for q in((-PX+.4,PN+.4,PX-.4,-d),(-PX+.4,d,PX-.4,PS-.4),(-PX+.4,-d,-w,d),(w,-d,PX-.4,d)):paving(m,*q,h0,s,BR);x0,z0,x1,z1=q;m.quad([x0,h0-.014,z1],[x1,h0-.014,z1],[x1,h0-.014,z0],[x0,h0-.014,z0],(EARTH2,'#6c665a'),seg=4)
    m.floor(-PX,PN,PX,PS,h0);tier(m,-w,w,-d,d,h,h0,rg,cap=.24);m.quad([-w+.3,h0+h-.014,d-.3],[w-.3,h0+h-.014,d-.3],[w-.3,h0+h-.014,-d+.3],[-w+.3,h0+h-.014,-d+.3],(EARTH2,'#6c665a'),seg=4);paving(m,-w+.44,-d+.44,w-.44,d-.44,h0+h,.40 if not lod else 1.4,BR)
    for a,o in((0,d),(PI,d),(PI/2,w),(-PI/2,w)):m.push(0,0,0,a);m.push(0,0,o);stairs(m,2.6,h,h0,rg,n=9,run=.30);m.pop();m.pop()
    for a,x,o in((0,0,PS),(PI,0,-PN),(PI/2,0,PX),(-PI/2,0,PX)):m.push(0,0,0,a);m.push(x,0,o);stairs(m,2.7,h0,0,rg,n=3,run=.36,cheek=False);m.pop();m.pop()
    for x in(-12.4,12.4):
        m.box(x-.62,h0-.1,PN+1.6,x+.62,h0+.24,PN+2.7,(GRAN,'#cfc6b8'),.04,.6);[m.lathe([(.05,.0),(.075,.03),(.05,.06)],(BRONZE,'#4a4038'),12,x+q,h0+.24,PN+2.15) for q in(-.34,.34)];m.solid(x-.6,PN+1.6,x+.6,PN+2.7,0,1.0)
    return m
def brk_(m,x0,x1,y0,y1,z,rg,sg): # face of plain grey brick, simpler than that of the halls because there is so much of it
    m.push(0,0,z,0 if sg>0 else PI);X0,X1=(x0,x1) if sg>0 else(-x1,-x0);br=proto(lambda q:q.box(-.5,-.5,0,.5,.5,.022,(FINE,'#ffffff'),0,2,skip='z-'),'brickp');n=max(1,int(round((y1-y0)/.13)));h=(y1-y0)/n;k=max(1,int(round((X1-X0)/.40)));w=(X1-X0)/k;O=[];T_=[];C=[]
    for r in range(n):
        E=[X0+i*w for i in range(k+1)] if r%2 else [X0]+[X0+(i+.5)*w for i in range(k)]+[X1]
        for p,q in zip(E[:-1],E[1:]):O.append(((p+q)/2,y0+(r+.5)*h,0));T_.append(np.diag([q-p-.016,h-.014,1]));C.append(np.array((.50,.47,.44))*rg.uniform(.78,1.12))
    m.scatter(br,np.array(T_),np.array(O),tint=.02,cols=np.array(C));m.pop()
def lwall(m,x0,x1,z,y,h,rg): # low wall: stone foot, dark brick, tiled coping
    c=(x0+x1)/2;m.box(x0,y-.05,z-.24,x1,y+.24,z+.24,(GRAN,GR),.02,.7,ax=0)
    if m.lod:m.box(x0,y+.24,z-.18,x1,y+h,z+.18,(LIME,'#8c7a6c'),0,1)
    else:m.box(x0,y+.24,z-.105,x1,y+h,z+.105,(LIME,'#d6cbb8'),0,1);brk_(m,x0,x1,y+.24,y+h,z+.10,rg,1);brk_(m,x0,x1,y+.24,y+h,z-.10,rg,-1)
    m.push(c,0,z);Hs.cap(m,x1-x0,y+h,.36);m.pop();m.solid(x0,z-.26,x1,z+.26,y-1,y+h+.3)
def dbw(lod): # its wall with an opening in the middle of each side, where the red gates stand
    m=Mesh(2202,lod);rg=m.rg
    for a,L,R,o in((0,-PX,PX,PS),(PI,-PX,PX,-PN),(PI/2,-PS,-PN,PX),(-PI/2,PN,PS,PX)):
        m.push(0,0,0,a);lwall(m,L+.34,-1.62,o-.42,.5,1.42,rg);lwall(m,1.62,R-.34,o-.42,.5,1.42,rg);m.pop()
    return m
def dtf(lod): # the outer court: flagstones round the square, three terraces down to the gate, the spirit way in the middle, the king's way with its square bend. y=0 is the level of the altar court
    m=Mesh(2203,lod);rg=m.rg;W=-29.4;k=1.35;H=.75;sq=(-PX-.05,PN-.05,PX+.05,PS+.05);b=nb_()
    for x1,z0,z1,y,hl in((28,-13.6,19,0,(sq,)),(28,18.6,29,-H,()),(25,28.6,38,-2*H,())):
        tier(m,W,x1,z0,z1,H,y-H,rg,skip='bl',cap=.2);slabs(m,W,z0+.02 if y==0 else z0+.4,x1-.42,z1-.42,y+.004,rg,k,holes=hl)
    m.quad([W,-.02,-13.2],[28,-.02,-13.2],[28,-.02,-13.6],[W,-.02,-13.6],(EARTH2,'#8f8468'),seg=2);slabs(m,W,38,22,48.4,-3*H+.004,rg,k);m.floor(W,38,22,48.6,-3*H)
    for z,i in((19,0),(29,1),(38,2)):
        for x,w in((0,4.2),(11,2.0)):m.push(x,0,z);stairs(m,w,H,-(i+1)*H,rg,n=4,run=.36,cheek=w>3);m.pop()
    for z0,z1,y in((PS+1.2,18.5,0),(20.6,28.5,-H),(30.6,37.5,-2*H),(39.6,48.4,-3*H)):J.bway(m,-.95,z0,.95,z1,y+.06,b,rg)
    for z0,z1,y in((20.6,28.5,-H),(30.6,37.5,-2*H),(39.6,43.0,-3*H)):J.bway(m,10.45,z0,11.55,z1,y+.05,b,rg)
    J.bway(m,2.2,43.7,9.6,44.8,-3*H+.05,b,rg,0);J.bway(m,1.6,44.9,2.7,48.4,-3*H+.05,b,rg);flush(m,b);return m
def dbo(lod): # the red store: tables, tent poles and cloths for the rite behind painted plank doors
    def g(m,X,Z,b):
        y=b+.012;table(m,X[0]+.75,Z[0]+.9,y,1.0,1.5,.8,LACR_);[table(m,X[1]+.6+i*.95,Z[0]+.55,y,.8,.62,.72 if i else .9,LACB_) for i in range(2)];[m.tube([[X[3]-.35-.09*i,y,Z[0]+.5+.12*i],[X[3]-.28-.05*i,y+2.3,Z[0]+.16]],.030,RL,8) for i in range(6)]
        for i in range(4):m.push(X[2]+.45+.0*i,y+.10+.20*i,Z[0]+.62,PI/2+.03*i);m.lathe([(0,-.62),(.09,-.62),(.105,-.58),(.105,.58),(.09,.62),(0,.62)],(CLOTH,['#c8a23a','#c8a23a','#e6dfd0','#b03a2c'][i]),12) if 0 else m.tube([[0,0,-.55],[0,0,.55]],.10,(CLOTH,['#c8a23a','#c8a23a','#e6dfd0','#b03a2c'][i]),12);m.pop()
        J.vessels(m,X[0]+.4,X[0]+1.1,Z[0]+.3,Z[0]+1.5,y+.8) if not lod else None
    return pav(lod,2204,bay(3,7.2),[-1.9,1.9],.36,.42,2.45,.14,lambda s,i:(PO if i==1 else PL) if s=='F' else V_,'gab',.7,.95,boards=[],steps=(('F',0,2.0),),ceil=False,furn=g)
def scrollbox(m,x,y,z,n,c='#c8a23a'): # rolled writs in brocade, side by side
    def r_(q):q.tube([[-.26,0,0],[.26,0,0]],.034,(CLOTH,'#ffffff'),9);[q.tube([[s*.26,0,0],[s*.31,0,0]],.016,(FINE,'#241a17'),7) for s in(1,-1)]
    P=[(x,y+.036+.062*(i//5),z-.15+.074*(i%5)+.02*(i//5%2)) for i in range(n)];m.scatter(proto(r_,'writ'),np.tile(np.eye(3),(n,1,1)),np.array(P),tint=.1,cols=[lin(['#c8a23a','#a83a2c','#2c4a60','#6a4a7a'][(i*7)%4]) for i in range(n)])
def dkg(lod): # Gyeongbonggak, where the writs and gifts of the Ming emperors were kept; moved here in 1799
    def g(m,X,Z,b):
        y=b+.012
        for i,x in enumerate((X[0]+.85,(X[1]+X[2])/2,X[3]-.85)):
            w=1.35 if i!=1 else 1.9;q=Z[0]+.52
            if i==1:J.cab(m,x,q+.08,y,w,1.95,.7,'#5a1a12')
            else:
                for h in(.08,.62,1.16,1.70):m.box(x-w/2,y+h,q-.32,x+w/2,y+h+.035,q+.32,RL,.005,.6)
                [m.box(x+s*w/2-.03,y,q+t*.30-.03,x+s*w/2+.03,y+1.76,q+t*.30+.03,RL,.006,.6) for s in(1,-1) for t in(1,-1)];m.solid(x-w/2,q-.32,x+w/2,q+.32,-1,1.8)
                if not lod:[scrollbox(m,x+s*.33,y+h+.035,q,15 if h<1 else 10) for h in(.08,.62,1.16) for s in(1,-1)]
        table(m,0,Z[0]+1.75,y,1.3,.6,.62,LACR_);m.push(0,y+.62,Z[0]+1.75);cens(m,.26);m.pop();[Na.candle(m,s*1.0,Z[0]+1.7,y,1.15) for s in(1,-1)];mats(m,[(0,Z[0]+2.7)],y)
    return pav(lod,2205,bay(3,7.8,1.12),[-2.7,.2,2.4],.50,.86,2.75,.155,lambda s,i:(D_ if i!=1 else DO) if s=='F' else V_ if s=='B' else (D_ if i==(0 if s=='R' else 1) else V_),'hip',ov=1.25,lift=.42,figs=3,furn=g,sign='s:敬奉閣',sh=.44,steps=(('F',0,1.8),))
def djj(lod): # the king's house of fasting, three bays: a heated room and two bays of floor, a platform of two steps
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;q=(X[0]+X[1])/2;Hs.quilt(m,q-.4,k,Z[0]+.4,0,['#8a2a30','#2c4a60','#c8b890'],w=.8);sdesk(m,q,-.5,k);mats(m,[(q,.35)],k);Hs.lampstand(m,q+.9,-.9,k)
        c=(X[1]+X[3])/2;Na.pscreen(m,c,Z[0]+.42,y,['obong' if 0 else 'ink%d'%(i%4) for i in range(8)],.42,1.55);Na.seat(m,c,Z[0]+1.2,y,0,'#8a2a30','#c8a04a',1.5,.8);table(m,c,.1,y,1.0,.5,.34,LACR_);m.push(c+.25,y+.34,.1);cens(m,.18);m.pop()
    return hal(lod,2206,3,8.4,1,0,g,d=(-2.4,1.1,2.4),t=.34,b=.74)
def dhr(lod): # room of the guards whose forefathers had come from Ming
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;[(sdesk(m,q,-.6,k),mats(m,[(q,.25)],k),Hs.quilt(m,q+.6,k,Z[0]+.36,0,['#7a8aa0','#c8b890'],w=.7)) for q in((X[0]+X[1])/2,)];Hs.lampstand(m,X[0]+.5,-1.2,k)
        c=(X[1]+X[3])/2;mats(m,[(c-1.0,-1.1),(c+.4,-1.1),(c+1.4,-.3)],y);bookrack(m,c+1.4,Z[0]+.34,y,0,1.5,1.5);[(m.tube([[X[1]+.6+.22*i,y,Z[0]+.4],[X[1]+.6+.22*i,y+2.3,Z[0]+.16]],.018,(PLANK,'#5a3a20'),7),m.poly([(-.03,0),(.03,0),(.02,.26),(0,.34),(-.02,.26)],.02,(BRONZE,'#9a9a98'),.004) if 0 else m.lathe([(.022,0),(.026,.03),(.018,.24),(0,.34)],(BRONZE,'#a0a2a2'),8,X[1]+.6+.22*i,y+2.28,Z[0]+.16)) for i in range(3)]
    return hal(lod,2207,3,7.8,1,0,g,d=(-2.3,1.1,2.4),t=.32,b=.66,sign='s:漢旅廳',sh=.42)
def dwl(lod): # the well for the rites, a round wall about it, its little red gate toward the altar (-z)
    m=Mesh(2208,lod);rg=m.rg;R=2.7;n=20
    for i in range(n):
        a=2*PI*(i+.5)/n
        if abs(a-PI)<.30:continue
        w=(R+.19)*math.tan(PI/n)+.01;m.push(math.sin(a)*R,0,math.cos(a)*R,a)
        if lod:m.box(-w,-.7,-.2,w,1.25,.2,(GRAN,'#a89e90'),0,1.5)
        else:
            for s in(1,-1):m.push(0,0,0,0 if s>0 else PI);[st2(m,-w,w,y0,y1,.2,rg,dep=.2) for y0,y1 in((.86,1.25),(.46,.86),(.06,.46),(-.7,.06))];m.pop()
        0;m.solid(-w,-.22,w,.22,-1,1.5);m.pop()
    a=np.linspace(PI+.33,3*PI-.33,41 if not lod else 17);pr=[(.20,1.25),(.33,1.25),(.33,1.32),(.05,1.50),(-.05,1.50),(-.33,1.32),(-.33,1.25),(-.20,1.25)];q=np.r_[0,np.cumsum([math.dist(u,v) for u,v in zip(pr[:-1],pr[1:])])] # tiled coping, one ring
    for u,v,f in zip(range(7),range(1,8),q):G=np.array([[(math.sin(t)*(R+pr[e][0]),pr[e][1],math.cos(t)*(R+pr[e][0])) for t in a] for e in(u,v)]);m.grid(G,np.array([[(t*R,q[e]) for t in a] for e in(u,v)]),(CLAY,'#86888a') if 1<u<5 else (GRAN,'#c8bfb0'),flip=False)
    slabs(m,-1.55,-1.55,1.55,1.55,.03,rg,.8,holes=((-.6,-.6,.6,.6),));t=np.linspace(0,2*PI,33);c=(GRAN,'#ded5c8');m.lathe([(.56,-1.3),(.56,.58),(.60,.62),(.76,.62),(.80,.58),(.80,-.1)],c,28);m.lathe([(0,-.55),(.56,-.55)],(GLAZE,'#141c1c'),28);m.solid(-.75,-.75,.75,.75,-1,.9);m.lathe([(0,.02),(.13,.02),(.17,.22),(.18,.22),(.14,0),(0,0)],(PLANK,'#9a7650'),14,1.12,.03,.5)
    m.push(0,0,-R,PI)
    for s in(1,-1):m.lathe([(0,.3),(.16,.3),(.19,.25),(.2,-.4)],(GRAN,GR),14,s*.80,0,0);m.tube([[s*.80,.25,0],[s*.80,2.45,0]],[.085,.072],RL,11);m.solid(s*.80-.15,-.15,s*.80+.15,.15,-1,2.4)
    for y in(1.98,2.30):m.box(-1.0,y,-.045,1.0,y+.09,.045,RL,.008,1,ax=0)
    [(m.box(x-.016,1.86,-.016,x+.016,2.62,.016,RL,.003,.8),m.poly([(x-.034,2.62),(x+.034,2.62),(x,2.80)],.018,RL,.002)) for x in np.linspace(-.6,.6,7)];m.pop();return m
def dbr(lod): # Sajagyo: three long slabs over the stream (which runs along z), beside it a boulder like a lion lying down and looking back
    m=Mesh(2209,lod);rg=m.rg;L=3.1;g=(GRAN,'#c8bfb0')
    for i in range(3):z=-1.02+i*1.02;m.box(-L+rg.uniform(-.12,.12),-.32,z-.49,L+rg.uniform(-.12,.12),rg.normal(0,.008),z+.49,g,.035,.8,ax=0)
    for s in(1,-1):m.box(s*1.95-.3,-.68,-1.7,s*1.95+.3,-.32,1.7,g,.04,.7,ax=2);[m.box(s*1.95-.26,-2.6,q-.5,s*1.95+.26,-.68,q+.5,(GRAN,'#b4a99a'),.04,.7) for q in(-1.1,0,1.1)]
    m.floor(-L-.3,-1.55,L+.3,1.55,0);k=(GRAN,'#a59a8c');x,z=-3.9,3.1;Hw.rock(m,rg,x,-.35,z,.85,1.35,1.45,k,31,.10,18 if not lod else 9);Hw.rock(m,rg,x+.10,.30,z-.80,.60,1.12,.56,k,37,.09,16 if not lod else 8);Hw.rock(m,rg,x+.56,.50,z-.88,.32,.54,.34,k,41,.08,12 if not lod else 7) # body, head, muzzle turned to the bridge
    [Hw.rock(m,rg,x-.02,1.20,z-.80+s*.38,.12,.20,.12,k,43+s,.06,10 if not lod else 6) for s in(1,-1)];[Hw.rock(m,rg,x+.55,-.25,z+q,.42,.46,.24,k,47,.08,12 if not lod else 7) for q in(-.35,.85)];m.solid(x-.9,z-1.5,x+.9,z+1.45,-1,1.4);return m
def dak(lod): # shed of the musicians at the altar: four bays open in front, mats, the stands of their instruments
    def g(m,X,Z,b):
        y=b+.02;Mk.matg(m,X[0]+.3,X[2]-.2,-1.3,1.3,y);Mk.matg(m,X[2]+.2,X[4]-.5,-1.3,1.3,y)
        for i,x in enumerate(np.linspace(X[0]+1.0,X[3]+.6,5)):
            m.push(x,y+.05,-.55+.15*(i%2),.12*(i%3-1),-PI/2+.06);h=1.44 if i%2 else 1.20;m.poly([(-.10,0),(.10,0),(.125,h*.55),(.11,h),(-.11,h),(-.125,h*.55)],.085,(FINE,'#7a4422' if i%2 else '#3a2418'),.02);m.pop();[m.box(x-.09+.036*j,y+.142,-.55+.15*(i%2)-h+.12,x-.088+.036*j,y+.146,-.55+.15*(i%2)-.12,(HANJI,'#e2d8b8'),0) for j in range(6)] if not m.lod else None # long zithers laid on the mats
        for s,x in((0,X[3]+1.5),):m.push(x,y,.45);m.lathe([(0,.62),(.26,.62),(.30,.58),(.33,.32),(.30,.06),(.26,.02),(0,.02)],(FINE,'#a8302a'),24);m.lathe([(0,.625),(.255,.625)],(HANJI,'#e0d4b8'),24);m.pop()
    return rng(lod,2234,lambda s,i:None if s=='F' else V_,g,n=4,back=(),steps=((1,2.0),))
def pln(lod): # square stone kerb round an old pine
    m=Mesh(2210,lod);s=1.9;[(m.push(0,0,0,a*PI/2),m.box(-s-.16,-.35,s-.16,s-.17,.46,s+.16,(GRAN,'#cfc6b8'),.03,.7,ax=0),m.pop()) for a in range(4)];m.quad([-s,.36,s],[s,.36,s],[s,.36,-s],[-s,.36,-s],(EARTH2,'#7d7256'),seg=.5);m.solid(-s-.16,-s-.16,s+.16,s+.16,-1,.9);return m
# ---- Yuksanggung and Seonhuigung
def ync(lod): # Naengcheonjeong: two heated rooms on the left, a floor on the right, a veranda with a railing in front
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;q=(X[0]+X[2])/2;[nangan(m,(X[i]+.14,Z[2]),(X[i+1]-.14,Z[2]),b,.50) for i in(0,2)];Na.pscreen(m,q,Z[0]+.42,k,['mun%d'%(i%4) for i in range(8)],.44,1.5);Na.seat(m,q,Z[0]+1.15,k,0,'#8a2a30','#c8a04a',1.5,.8);sdesk(m,q+1.5,-.5,k,-PI/2);Hs.lampstand(m,q-1.4,-.9,k)
        c=(X[2]+X[3])/2;bookrack(m,c,Z[0]+.34,y,0,1.8,1.6);mats(m,[(c,-.2)],y);table(m,c,.45*0-1.0,y,.9,.45,.32,LACR_);m.push(c,y+.32,-1.0);cens(m,.2);m.pop()
    return hal(lod,2211,3,8.7,2,0,g,d=(-2.5,.9,2.2),t=.46,b=.92,roof='hip',ov=1.25,sign='s:冷泉亭',sh=.44)
def yss(lod): # the cold spring: water from the foot of the rock runs through two basins of dressed stone
    m=Mesh(2212,lod);rg=m.rg;k=(GRAN,'#9a9082');[Hw.rock(m,rg,x,-.5,z,a,h,c,k,s,.13,16 if not lod else 8) for x,z,a,h,c,s in((-1.5,-1.9,1.5,2.2,1.0,51),(.9,-2.1,1.7,2.7,1.1,52),(2.9,-1.5,1.0,1.5,.9,53),(-3.1,-1.3,.9,1.2,.8,54))];m.solid(-3.9,-3,3.8,-1.05,-1,1.4)
    for x0,x1,z0,z1,y in((-.95,.95,-1.05,.25,.42),(-.7,.7,.55,1.5,.20)):
        for a,b_,c,d in((x0-.24,z0-.24,x1+.24,z0),(x0-.24,z1,x1+.24,z1+.24),(x0-.24,z0,x0,z1),(x1,z0,x1+.24,z1)):m.box(a,-.4,b_,c,y,d,(GRAN,'#cfc6b8'),.025,.7)
        m.quad([x0,y-.10,z1],[x1,y-.10,z1],[x1,y-.10,z0],[x0,y-.10,z0],(GLAZE,'#2c3a36'));m.solid(x0-.24,z0-.24,x1+.24,z1+.24,-1,y+.3)
    m.box(-.10,.24,.22,.10,.33,.62,(GRAN,'#8a8478'),.01);m.lathe([(0,0),(.07,.005),(.10,.05),(.09,.05),(.06,.015),(0,.01)],(FINE,'#c8a060'),14,1.08,.42,-.4);m.tube([[1.16,.45,-.4],[1.36,.47,-.33]],.011,(FINE,'#b08a4a'),6);slabs(m,-1.6,1.8,1.6,2.9,.03,rg,.8);return m
GB=(.50,.455,.42)
def brickgable(m,w,d,b,y1,rg,rise,n=7): # brick over the whole gable end, narrowing under the roof
    for a in(PI/2,-PI/2):
        m.push(0,0,0,a);J.brick(m,-d[1] if a>0 else d[0],-d[0] if a>0 else d[1],b,y1,w/2+.19,rg,1,GB)
        c=-(d[0]+d[1])/2 if a>0 else (d[0]+d[1])/2;h=(d[1]-d[0])/2
        for i in range(n):q=h*(1-(i+.35)/n);J.brick(m,c-q,c+q,y1+rise*i/n,y1+rise*(i+1)/n,w/2+.19,rg,1,GB)
        m.pop()
def shs(lod): # shrine of Lady Yi: three bays by two, the front bay open; platform of three courses, side walls of brick up to the roof, windows over a half wall at the back
    X=bay(3,10.2,1.12);Z=np.array([-3.5,.3,3.0]);t=.86;b=1.02;hc=3.15;f=lambda s,i:None if s=='F' else dict(style='win',kind='jeong') if 0 else ((dict(style='bars',low=1.35) if s=='B' else V_))
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[1]
        for i in range(3):fill(m,(X[i]+.17,X[i+1]-.17),(b,b+2.45),'plank',rg,z=zf,open_=1);beamx(m,X[i]+.12,X[i+1]-.12,b+2.74,zf,.30,.22,'beam');m.box(X[i]+.12,b+2.74,zf-.05,X[i+1]-.12,b+hc+.3,zf+.05,(LIME,'#efe8d6'),.003,.8)
        for x in X[1:-1]:beamz(m,zf+.15,Z[2]-.1,b+hc-.10,x,.34,.24,'beam2')
        for x in X:
            for z in(Z[2],):m.box(x-.20,t-.02,z-.20,x+.20,b+.14,z+.20,(GRAN,'#e0d8cc'),.02,.6);m.box(x-.17,b+.14,z-.17,x+.17,b+hc-.36,z+.17,RL,.012,.8,ax=1) # square posts on square stones
        ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[2]-.1,b+.004);y=b+.012;m.box(X[0]+.4,y,Z[0]+.3,X[3]-.4,y+.012,zf-.4,(MAT,'#d2c084'),.003,.7);y+=.013;m.push(0,y,Z[0]+.75);m.box(-1.0,0,-.5,1.0,.30,.5,RL,.015,.6);m.pop();tcase(m,0,Z[0]+.72,y+.30,.60,.95);table(m,0,Z[0]+2.0,y,1.9,.8,.84,LACB_)
        if not lod:J.vessels(m,-.85,.85,Z[0]+1.65,Z[0]+2.35,y+.84);brickgable(m,X[3]-X[0],(Z[0]-.1,Z[2]+.1),b,b+hc+.25,rg,1.55);J.brick(m,X[0]-.1,X[3]+.1,b,b+1.32,Z[0]-.19,rg,-1,GB)
        table(m,0,Z[0]+2.95,y,.72,.42,.52,LACR_);m.push(0,y+.52,Z[0]+2.95);cens(m,.28);m.pop();[Na.candle(m,s*1.35,Z[0]+1.9,y,1.3) for s in(1,-1)]
        for s in(1,-1):J.cab(m,s*3.95,Z[0]+.6,y,1.5,1.8,.75,'#5a1a12');chest_(m,s*2.6,Z[0]+.7,y,'#8a2418',.56,.46)
        for x in(X[0]+1.3,0 if 0 else X[3]-1.3):m.box(x-.22,.30,Z[2]+1.06+.19,x+.22,.52,Z[2]+1.06+.31,(STONE,'#1c1a18'),.004) if 0 else None
    m=pav(lod,2213,X,Z,t,b,hc,.17,f,'gab',ov=1.40,out=1.30,furn=g,boards=[],ceil=False,cl=[(x,Z[1]) for x in X[1:-1]],steps=(('F',0,2.6),('F',X[0]+1.5,1.5),('F',X[3]-1.5,1.5)))
    if lod:[m.quad([X[i],b,Z[1]],[X[i+1],b,Z[1]],[X[i+1],b+2.8,Z[1]],[X[i],b+2.8,Z[1]],(PAINT,'#5e2418'),seg=3) for i in range(3)]
    return m
# lengths of a stone wall that holds a terrace: top at y=0
def twl(lod,L):
    m=Mesh(2220+int(L),lod);rg=m.rg
    if lod:m.box(-L/2,-3.4,-.6,L/2,.03,0,(GRAN,'#b4a99a'),0,2)
    else:m.box(-L/2,-3.4,-.7,L/2,-.2,-.3,(GRAN,'#8a8478'),0,2,skip='y+');[st2(m,-L/2,L/2,a,b,o,rg,big=i%2==0) for i,(a,b,o) in enumerate(((-.22,.03,.04),(-.70,-.22,0),(-1.15,-.70,.03),(-1.65,-1.15,.06),(-2.1,-1.65,.09),(-2.65,-2.1,.12),(-3.4,-2.65,.15)))]
    m.quad([-L/2,.0,-.28],[L/2,.0,-.28],[L/2,.0,-7.4],[-L/2,.0,-7.4],(EARTH2,'#a09a8c'),seg=1.4);m.solid(-L/2,-.35,L/2,.05,-4,-.25);m.floor(-L/2,-7.4,L/2,.04,.02);return m
# ---- Sujingung
def sjm(lod): # five rooms side by side for fifteen tablets of royal children without heirs
    X=np.linspace(-7.0,7.0,6);Z=np.array([-3.1,.5,2.5]);t=.50;b=.70;hc=2.75;f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[1];y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[5]-.1,Z[2]-.1,b+.004)
        for i,n in enumerate((6,4,1,2,2)):
            a,c=X[i],X[i+1];q=(a+c)/2;fill(m,(a+.15,c-.15),(b,b+2.10),'plank',rg,z=zf,open_=int(i in(0,2,4)));beamx(m,a+.12,c-.12,b+2.36,zf,.26,.20,'beam');m.box(a+.12,b+2.36,zf-.05,c-.12,b+hc+.25,zf+.05,(LIME,'#efe8d6'),.003,.8)
            i and m.box(a-.06,b,Z[0]+.1,a+.06,b+hc+.2,zf-.1,(LIME,'#efe8d6'),.004,.9);J.tablets(m,q-min(1.15,.22*n+.25),q+min(1.15,.22*n+.25),Z[0]+.55,y,n,rg);table(m,q,Z[0]+1.45,y,1.4,.6,.66,LACB_);m.push(q,y+.66,Z[0]+1.5);cens(m,.2);m.pop();[Na.candle(m,q+s*.95,Z[0]+1.4,y,1.0) for s in(1,-1)];mats(m,[(q,Z[0]+2.4)],y)
            m.box(q-.9,b+1.95,Z[0]+.30,q+.9,b+2.45,Z[0]+.33,(CLOTH,'#6a4a7a' if i%2 else '#8a2a30'),.004)
    m=pav(lod,2214,X,Z,t,b,hc,.15,f,'gab',ov=1.15,out=1.0,furn=g,boards=[],ceil=False,cl=[(x,Z[1]) for x in X[1:-1]],steps=(('F',0,2.0),('F',X[0]+1.4,1.4),('F',X[5]-1.4,1.4)))
    if lod:[m.quad([X[i],b,Z[1]],[X[i+1],b,Z[1]],[X[i+1],b+2.4,Z[1]],[X[i],b+2.4,Z[1]],(PAINT,'#5e2418'),seg=3) for i in range(5)]
    return m
# ---- Naejasi
def njg(lod): # Gwonchogak: the straw mats on which princes had been born, rolled, wrapped in red and laid up in cases with a label
    def g(m,X,Z,b):
        y=b+.012
        for x0,x1 in((X[0]+.3,X[1]-.15),(X[2]+.15,X[3]-.3),(X[1]+.25,X[2]-.25)):
            for h in(.10,.72,1.34):m.box(x0,y+h,Z[0]+.2,x1,y+h+.04,Z[0]+.95,(PLANK,'#8a5a3a'),.006,.6,ax=0)
            [m.box(x-.035,y,z-.035,x+.035,y+1.95,z+.035,(PLANK,'#7a4c30'),.006,.6) for x in(x0,x1) for z in(Z[0]+.22,Z[0]+.92)];m.solid(x0,Z[0]+.2,x1,Z[0]+.95,-1,2);n=max(1,int((x1-x0)/.85))
            for h in(.14,.76,1.38):
                for i in range(n):
                    x=x0+(i+.5)*(x1-x0)/n
                    if m.rg.random()<.14:continue
                    if (i+int(h*10))%3:m.box(x-.33,y+h,Z[0]+.32,x+.33,y+h+.30,Z[0]+.82,(FINE,'#8a2418'),.012,.6);m.box(x-.10,y+h+.10,Z[0]+.821,x+.10,y+h+.24,Z[0]+.826,(HANJI,'#ece2c8'),0,.5);[m.box(x+s*.20-.012,y+h,Z[0]+.318,x+s*.20+.012,y+h+.304,Z[0]+.824,(CLOTH,'#c8a23a'),.002) for s in(1,-1)]
                    else:m.tube([[x-.36,y+h+.13,Z[0]+.56],[x+.36,y+h+.13,Z[0]+.56]],.125,(CLOTH,'#a8302a'),14);[m.tube([[x+s*.2-.012,y+h+.13,Z[0]+.56],[x+s*.2+.012,y+h+.13,Z[0]+.56]],.131,(CLOTH,'#c8a23a'),14) for s in(1,-1)]
        sdesk(m,(X[2]+X[3])/2,.6,y,-.2);mats(m,[((X[2]+X[3])/2,1.2)],y)
    return pav(lod,2215,bay(3,8.4,1.1),[-2.2,2.2],.46,.72,2.55,.145,lambda s,i:(PO if i==1 else PL) if s=='F' else (BA if i==1 else V_) if s=='B' else V_,'gab',ov=1.0,out=.8,furn=g,ceil=False,sign='s:捲草閣',sh=.42,steps=(('F',0,1.8),))
def njj(lod): # the drink room: great jars bedded in straw, a bamboo strainer let into the mash, yeast cakes under the beams, a still over the fire
    def g(m,X,Z,b):
        y=b+.02;rg=m.rg;st=(EARTH2,'#b8a060')
        for i in range(8):
            x=X[0]+.62+.80*i
            if x<X[3]-.5:Go.jar(m,x,Z[0]+.62,.92+.05*(i%3),y,lid=i%3!=1);i%3==1 and (m.lathe([(0,.80),(.17,.80)],(GLAZE,'#d8c890'),16,x,y,Z[0]+.62),m.lathe([(.075,.55),(.085,1.12),(.07,1.12),(.06,.55)],(MAT,'#b08a4a'),14,x,y,Z[0]+.62));m.lathe([(.40,0),(.38,.09),(.28,.13)],(MAT,'#c8a860'),16,x,y,Z[0]+.62,wob=.06)
        for i in range(5):Go.jar(m,X[0]+.55+.62*i,Z[0]+1.55,.50+.06*(i%2),y,lid=i%2==0)
        x=X[2]+1.3;m.lathe([(.42,0),(.44,.30),(.38,.42),(.30,.44)],(EARTHW,'#8a765c'),18,x,y,-.1);m.lathe([(0,.34),(.30,.36),(.34,.52),(.30,.56)],(BRONZE,'#3a3634'),18,x,y,-.1);m.lathe([(.27,.54),(.31,.72),(.17,.86),(.16,.94),(.28,1.10),(.26,1.10),(.13,.95),(0,.93)],(GLAZE,'#5a3a24'),20,x,y,-.1);m.tube([[x+.17,y+.84,-.1],[x+.48,y+.66,-.02],[x+.56,y+.60,.0]],.022,(GLAZE,'#5a3a24'),8);m.lathe([(.05,0),(.11,.10),(.10,.24),(.035,.32),(.045,.40),(.03,.40),(0,.3)],(GLAZE,'#e2e8e8'),16,x+.60,y,.0);m.solid(x-.45,-.55,x+.45,.35,-1,1) # still of two pots
        m.tube([[X[0]+.2,y+2.18,.35],[X[3]-.2,y+2.18,.35]],.03,(PLANK,'#8a6a48'),7);[(m.tube([[q,y+2.17,.35],[q,y+1.98,.35]],.008,(MAT,'#b89a60'),5),m.push(q,y+1.86,.35,rg.uniform(-.5,.5),PI/2),m.lathe([(0,-.04),(.12,-.045),(.135,0),(.12,.045),(0,.04)],(EARTH2,'#c8b078'),16),m.pop()) for q in np.arange(X[0]+.7,X[3]-.5,.52)]
        tub(m,X[1]+.9,.9,y,.34,.36,(GLAZE,'#d8c890'));tub(m,X[2]-.55,1.0,y,.26,.30);[m.lathe([(.09,.0),(.115,.05),(.10,.06),(.07,.02),(0,.01)],(FINE,'#c8a060'),12,X[1]+.9+.1*s,y+.36,.9+.2*s) for s in(1,)]
    return rng(lod,2216,lambda s,i:OP if s=='F' else V_,g,back=(1,2),steps=((0,1.6),(1,1.6),(2,1.6)))
# ---- Banchon
def beef(m,x,z,y1,i): # quarter of beef on its hook
    m.tube([[x,y1,z],[x,y1-.16,z]],.008,(BRONZE,'#4a4440'),5);t=np.linspace(0,1,9);m.tube(np.c_[x+.03*np.sin(t*3),y1-.16-t*.92,np.full(9,z)],.04+.135*np.sin(np.clip(t**1.4*2.75+.02,0,PI))**.8,(FINE,['#8a3428','#a05a4a','#94402f'][i%3]),14);m.box(x-.08,y1-.86,z-.12,x+.03,y1-.38,z-.085,(FINE,'#ead8c0'),.015);m.box(x-.06,y1-.80,z+.10,x+.05,y1-.34,z+.13,(FINE,'#e4cdb0'),.015)
def bch(lod): # beef shop: meat on hooks in the open front, block and knives, tallow and hides in the back, soup on the fire at the side
    def g(m,X,d,b):
        y=b+.01;w=(PLANK,'#8a6a48');m.tube([[X[0]+.15,b+1.98,d/2-.35],[X[2]-.1,b+1.98,d/2-.35]],.036,w,8);[beef(m,X[0]+.5+.62*i,d/2-.35,b+1.96,i) for i in range(int((X[2]-X[0]-.6)/.62)+1)]
        for x,z,a in((X[0]+1.2,.05,0),(X[1]+1.1,.0,.1)):m.push(x,y,z,a);m.lathe([(0,.52),(.33,.52),(.36,.48),(.36,.02),(.33,0)],(PLANK,'#a07a50'),18);m.box(-.20,.52,-.13,.18,.61,.12,(FINE,'#8c382c'),.03);m.box(.10,.53,.14,.42,.545,.20,(BRONZE,'#9a9c9c'),.003);m.solid(-.34,-.34,.34,.34,-1,.7);m.pop()
        m.box(X[0]+.3,b+.62,-d/2+.15,X[1]+.4,b+.68,-d/2+.62,w,.008,.6,ax=0);[Go.basket(m,X[0]+.65+.6*i,-d/2+.4,.22,.18,b+.68,(CLOTH,c)) for i,c in enumerate(('#e6d8bc','#8a4a3a','#d8c4a0'))];[Go.jar(m,X[0]+.55+.6*i,-d/2+.42,.46,b) for i in range(3)]
        m.tube([[X[1]+.7,b+1.75,-d/2+.25],[X[1]+1.9,b+1.78,-d/2+.25]],.012,(BEAM,'#6a4a30'),6);m.tube([[X[1]+1.0,b+1.7,-d/2+.25],[X[1]+1.0,b+1.5,-d/2+.25]],.006,(MAT,'#b89a60'),5);m.lathe([(0,0),(.10,.005),(.115,.02),(.10,.018),(0,.012)],(BRONZE,'#a88a4a'),14,X[1]+1.0,b+1.48,-d/2+.25) # steelyard
        q=(X[2]+X[3])/2;m.push(q,0,-d/2+.62);m.box(-.62,b,-.42,.62,b+.46,.42,(EARTHW,'#9a886c'),.06,.5);m.lathe([(0,.50),(.22,.52),(.30,.58),(.33,.60),(.28,.46),(0,.4)],(BRONZE,'#3a3634'),18,0,b-.02,0);m.lathe([(0,.55),(.27,.55)],(GLAZE,'#c8a878'),16,0,b-.02,0);m.box(-.16,b,.40,.16,b+.26,.44,(STONE,'#181412'),.02);m.solid(-.62,-.42,.62,.42,-1,1);m.pop()
    m=Nd.cho(lod,2217,[-4.2,-1.6,1.2,3.6],3.0,lambda s,i:{'F':['O','O','K'],'B':['M','W','M']}.get(s,['M'])[i if s in'FB' else 0],g,part=((2,1),),R=1.35,hc=2.18,col='#a89262')
    w=(PLANK,'#8a7a60');m.push(-2.6,0,3.1);[m.tube([[s*.95,-.2,0],[s*.95,1.75,-.12]],.035,w,7) for s in(1,-1)];[m.tube([[-1.02,y,z],[1.02,y,z]],.03,w,7) for y,z in((1.68,-.12),(.32,-.02))];m.push(0,0,-.05,0,-.07);m.poly([(-.6,.40),(-.3,.30),(.3,.30),(.6,.40),(.55,1.05),(.72,1.52),(.3,1.46),(-.3,1.46),(-.72,1.52),(-.55,1.05)],.025,(CLOTH,'#8a5c36'),.006);m.pop();m.solid(-1,-.25,1,.15,-1,1.6);m.pop();return m # a hide stretched to dry
def bcl(lod): # lodging house of the students from the country: three small rooms and a kitchen
    def g(m,X,d,b):
        k=b+.313
        for i in range(3):
            q=(X[i]+X[i+1])/2;sdesk(m,q,-.35,k,0);mats(m,[(q,.35)],k);Hs.quilt(m,X[i]+.45,k,-d/2+.32,0,['#7a8aa0','#c8b890'] if i%2 else ['#8a8f86','#d8ccb0'],w=.6);[m.box(X[i+1]-.55,k+j*.028,-d/2+.16,X[i+1]-.25,k+j*.028+.026,-d/2+.44,(HANJI,['#d8c79a','#c8b588','#e0d2ac'][(i+j)%3]),.003 if not lod else 0,.4) for j in range((9,5,13)[i])];Hs.lampstand(m,X[i]+.4,.5,k) if i!=1 else None
        m.push((X[3]+X[4])/2,0,-d/2+.62);m.box(-.62,b,-.42,.62,b+.46,.42,(EARTHW,'#9a886c'),.06,.5);[m.lathe([(0,.50),(.16,.52),(.24,.58),(.26,.60),(.22,.46),(0,.4)],(BRONZE,'#3a3634'),16,s*.30,b-.02,0) for s in(1,-1)];m.solid(-.62,-.42,.62,.42,-1,1);m.pop();Go.jar(m,X[4]-.4,.7,.5,b);Go.jar(m,X[4]-.9,.85,.36,b)
    m=Nd.cho(lod,2218,[-4.7,-2.4,-.1,2.2,4.7],2.7,lambda s,i:{'F':['E','D','E','K'],'B':['W','W','W','M']}.get(s,['M'])[i if s in'FB' else 0],g,part=((1,0),(2,0),(3,1)),paper=((0,1),(1,2),(2,3)),maru=((0,3),),R=1.30,hc=2.05,col='#a89060');return m
def bcs(lod): # the village school: a floor open to the yard where the boys read aloud, the master's room beside it
    def g(m,X,d,b):
        k=b+.313;q=(X[0]+X[1])/2;sdesk(m,q,-.3,k,0);mats(m,[(q,-.95)],k);bookrack(m,X[0]+.55,-d/2+.32,k,0,.8,1.2,3);Hs.quilt(m,X[1]-.5,k,-d/2+.32,0,['#7a8aa0','#c8b890'],w=.6)
        m.box(X[1]+.1,b+.24,-d/2+.1,X[3]-.1,b+.31,d/2-.02,(PLANK,'#a8855c'),.004,.7,ax=0);m.floor(X[1],-d/2,X[3],d/2,b+.31);y=b+.315;c=(X[1]+X[3])/2;sdesk(m,c,-.95,y,PI if 0 else 0)
        for i in range(3):
            x=X[1]+.75+i*(X[3]-X[1]-1.5)/2;m.box(x-.30,y+.20,.02,x+.30,y+.225,.36,(FINE,'#8a5a34'),.005,.5);[m.box(x+s*.26-.018,y,.05,x+s*.26+.018,y+.20,.33,(FINE,'#7a4a2a'),.004) for s in(1,-1)];Hs.book(m,x-.12,y+.225,.18,.1*(i-1),1);mats(m,[(x,.75)],y,w=.55,d=.45)
    return Nd.cho(lod,2219,[-3.6,-1.2,1.2,3.4],2.9,lambda s,i:{'F':['E','O','O'],'B':['W','W','M']}.get(s,['M'])[i if s in'FB' else 0],g,part=((1,0),),paper=((0,1),),R=1.35,hc=2.15,col='#ac9466')
def ahd(lod): # low altar where the village thanked An Hyang, who had given their forefathers to the school
    m=Mesh(2221,lod);rg=m.rg;tier(m,-1.7,1.7,-1.5,1.5,.46,0,rg,cap=.18);slabs(m,-1.4,-1.2,1.4,1.2,.46,rg,.8);m.push(0,0,1.5);stairs(m,1.3,.46,0,rg,n=3,run=.32,cheek=False);m.pop()
    m.box(-.75,.72,-.95,.75,.86,-.25,(GRAN,'#cfc6b8'),.02,.6);[m.box(s*.55-.13,.46,-.85,s*.55+.13,.72,-.35,(GRAN,'#b9b0a4'),.02,.5) for s in(1,-1)];m.push(0,.46,.35);m.box(-.2,0,-.2,.2,.34,.2,(GRAN,'#cfc6b8'),.02,.5);m.lathe([(0,.40),(.06,.40),(.09,.46),(.075,.46),(0,.42)],(BRONZE,'#5a4e3a'),14,0,0,0);m.pop();m.solid(-.75,-.95,.75,-.25,-1,1);return m
# ---- Samcheong-dong
def scr(lod): # rock face above the stream with the carved name of the valley
    m=Mesh(2222,lod);rg=m.rg;k=(GRAN,'#a59b8d');n=lambda q:q if not lod else 11;Hw.rock(m,rg,0,-1.2,-1.75,4.8,6.6,2.9,k,61,.07,n(40),face=.50)
    [Hw.rock(m,rg,x,-1.2,z,a,h,c,k,s,q,n(26)) for x,z,a,h,c,s,q in((-4.6,-2.6,2.9,4.6,2.0,62,.13),(4.4,-2.9,3.1,5.4,2.1,63,.12),(-2.6,.75,1.3,1.6,.9,64,.15),(3.6,.4,1.5,2.0,1.0,65,.14),(-6.6,-.9,1.4,2.2,1.3,66,.15))]
    m.push(0,0,.545);Hw.runs(m,'三淸洞門',0,2.15,.95);m.pop();[m.solid(*q,-2,4) for q in((-7.5,-4.6,7.2,-.3),(-7.8,-2,-5.4,.4),(-3.6,-.4,-1.4,1.4),(2.3,-.4,4.9,1.2))];return m
def scb(lod): # boulders in the valley, one broad and flat, worn by those who sat on it
    m=Mesh(2223,lod);rg=m.rg;k=(GRAN,'#aca294');P=Hw.rock(m,rg,0,-.5,0,2.6,1.15,1.9,k,71,.07,24 if not lod else 10,flat=.36);[Hw.rock(m,rg,x,-.5,z,a,h,c,k,s,.15,16 if not lod else 8) for x,z,a,h,c,s in((3.5,-1.1,1.2,2.0,1.0,72),(-3.2,1.2,.9,1.3,.8,73),(2.4,2.4,.7,1.0,.6,74),(-2.6,-2.2,1.1,1.9,.9,75))];m.solid(2.4,-2,4.6,-.2,-1,1.3);m.solid(-4,.5,-2.4,1.9,-1,.6);m.solid(-3.6,-3,-1.6,-1.4,-1,1.2);m.floor(-1.9,-1.3,1.9,1.3,.40);return m
def sct(lod): # straw-roofed pavilion of four rough posts, a low floor, a wine table and paper for verses
    m=Mesh(2224,lod);rg=m.rg;w=(PLANK,'#8a6e50');h=1.6;b=.42
    for x in(-h,h):
        for z in(-h,h):Hw.rock(m,rg,x,-.25,z,.24,.42,.24,(GRAN,'#b0a698'),81,.08,8 if not lod else 6);m.tube([[x,.1,z],[x*.985,2.45,z*.985]],[.085,.07],w,9);m.solid(x-.12,z-.12,x+.12,z+.12,-1,2.4)
    m.box(-h,b-.09,-h,h,b,h,(PLANK,'#a08460'),.01,.7,ax=0);[m.box(-h-.05,b-.16,s*h-.06,h+.05,b-.02,s*h+.06,w,.01,.7,ax=0) for s in(1,-1)];m.floor(-h,-h,h,h,b);[m.tube([[x,.0,z],[x,b-.1,z]],.05,w,7) for x in(-.0,) for z in(-h,h)];m.box(-.55,.0,h+.1,.55,.20,h+.55,(GRAN,'#b8aea0'),.05,.5);m.floor(-.55,h,.55,h+.55,.2)
    for z,x0,x1 in((-h,-h,h),):m.tube([[x0,b+.42,z],[x1,b+.42,z]],.032,w,7);[m.tube([[q,b,z],[q,b+.42,z]],.02,w,6) for q in np.linspace(x0,x1,9)]
    for x in(-h,h):m.tube([[x,b+.42,-h],[x,b+.42,h]],.032,w,7);[m.tube([[x,b,q],[x,b+.42,q]],.02,w,6) for q in np.linspace(-h,h,9)]
    [m.tube([[-h-.3,2.42,s*h],[h+.3,2.42,s*h]],.065,w,8) for s in(1,-1)];[m.tube([[s*h,2.50,-h-.3],[s*h,2.50,h+.3]],.06,w,8) for s in(1,-1)];Nd.thatch(m,3.2,3.2,2.72,1.35,ov=.72,col='#a8905e')
    mats(m,[(-.8,-.7),(.75,-.7),(-.75,.8)],b+.005);Hs.soban(m,0,-.1,b+.01,.3);m.lathe([(.05,0),(.09,.03),(.10,.14),(.05,.22),(.028,.24),(.035,.30),(.03,.30),(0,.27)],(GLAZE,'#e6ebea'),18,.42,b+.01,.15);sdesk(m,.85,.85,b+.01,-.4);return m
# ---- boards, ground, build
bw_=lambda l,s:Db.gnd(*s)(l)
KIND=dict(dbt=dbt,dbw=dbw,dtf=dtf,dbo=dbo,dkg=dkg,djj=djj,dhr=dhr,dwl=dwl,dbr=dbr,pln=pln,ync=ync,yss=yss,shs=shs,sjm=sjm,njg=njg,njj=njj,bch=bch,bcl=bcl,bcs=bcs,ahd=ahd,scr=scr,scb=scb,sct=sct,dak=dak,oxt=lambda l:Nd.ox(l,2235,None),jrs=lambda l:Mg.jars(l,16,6.4),
 dgt=lambda l:J.gt(l,2230,9.6,4.6,1.65,3.30,(0,1,2),bk=1.35,ws=8.6,r=.19,sign='s:冽泉門'),dcj=lambda l:J.gt(l,2231,8.0,3.8,.42,3.0,(1,),1.1,r=.17,sign='s:朝宗門'),dgb=lambda l:J.gt(l,2232,9.6,4.8,.46,3.75,(0,1,2),r=.19,sign='s:拱北門'),
 t10=lambda l:twl(l,10.),t5=lambda l:twl(l,5.),t2=lambda l:twl(l,2.5),tst=lambda l:Sj.stp_(l,2233,3.2,2.4,14,.36),
 by=nam_('s:毓祥宮'),bs=nam_('s:宣禧宮'),bg=nam_('s:壽進宮'),bj=nam_('s:內資寺'),bn=nam_('s:內需司'),
 yyo=Db.gnd(2240,[(-32.4,-15,32.4,15)],[((-.95,-14,.95,14),2)]),yyi=Db.gnd(2241,[(-32.4,-15,32.4,15)],[((-.95,-2,.95,14),2)]),ysh=Db.gnd(2242,[(-25.4,-29.4,25.4,29.2)],[((-.95,-3,.95,27),2)]),yjn=Db.gnd(2243,[(-30.4,-27.4,30.2,27.2)],[]),yns=Db.gnd(2244,[(-30.4,-19.4,30.2,19.2)],[]),ysj=Db.gnd(2245,[(-29.4,-27.4,29.2,27.2)],[]))
OWN=set(KIND);GR_={'yyo','yyi','ysh','yjn','yns','ysj'}
RAW=GR_|{'dbt','dwl','dbr','pln','yss','t10','t5','t2','tst','jrs','oxt','bch','bcl','bcs','ahd','scr','scb','sct','dtf'};DULL={'njg','njj','dak','djj','dhr','by','bs','bg','bj','bn'};SHR={'dbw','dbo','dkg','shs','sjm','dgt','dcj','dgb','ync'}
KEEP=Se.KEEP+('writ','brickp')
def build(kind='dbt',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,{'njj','dak'},KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
