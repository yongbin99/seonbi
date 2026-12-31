# The western quarter as in early summer 1800: Myeongnyegung (now Deoksugung) with its two old halls, the guesthouse of the Qing envoys Nambyeolgung, the arsenal Gungisi, the remains of the older guesthouse Taepyeonggwan, the tax office Seonhyecheong, the interpreters' office Sayeogwon, the new headquarters of the Training Command. build(kind, lod). Front of every model is +z.
# Recorded: the rooms of Nambyeolgung bay by bay (빈례총람, 1819, after Yi Jongseo 2020): the chief envoy's house with the hall Myeongseolru on its upper floor, the reception hall in the shape of 凸 without walls inside, the garden pavilion of seven bays. That Seogeodang had two floors and no paint is known from its successor of 1904. All heights are guessed after halls of the same time that still stand.
# The other buildings of the quarter are models of older areas, used again.
from namchon import *
import namchon as Nm,dongnam as Dn,dongbu as Db,huwon as Hu,market as Mk,yukjo as Yu
from yukjo import sacks as bales
def topless(m,cut=None,**kw): # a storey whose roof is a skirt round the next one (cut: depth of the skirt), or that has no roof at all
    o=Hu.roof;R=[]
    Hu.roof=lambda q,w,d,out,yax,**k:R.append(o(q,w,d,out,yax,**{**k,'hr':None,'cut':cut}) if cut else yax)
    try:pav(m.lod,1,m=m,**kw)
    finally:Hu.roof=o
    return R[0]
def upper_(m,y,**kw): # posts of an upper storey stand on beams, not on stones
    o=Hu.pads;Hu.pads=lambda q,P,t,b,r:[q.solid(x-r,z-r,x+r,z+r,-.2,b+2.6) for x,z in P];m.push(0,y,0)
    try:pav(m.lod,1,m=m,ground=False,t=-.09,b=0,**kw)
    finally:Hu.pads=o;m.pop()
def armch(m,x,z,y,a=0,skin='#d8923e'): # high chair with arms, a pelt laid over it: for guests who do not sit on the floor
    w=(FINE,'#5a2014');m.push(x,y,z,a);m.box(-.36,.44,-.27,.36,.50,.27,w,.01,.5);[m.box(s*.32-.026,0,q*.23-.026,s*.32+.026,.72 if q>0 else 1.14,q*.23+.026,w,.006,.6) for s in(1,-1) for q in(1,-1)];m.box(-.40,1.08,-.27,.40,1.17,-.19,w,.012,.5,ax=0);m.box(-.12,.50,-.245,.12,1.08,-.215,w,.006,.5);[m.box(s*.33-.026,.70,-.24,s*.33+.026,.75,.30,w,.008,.5,ax=2) for s in(1,-1)];m.box(-.36,.12,.20,.36,.16,.26,w,.005,.5,ax=0)
    G=np.array([[(u*.25,yy+.012,zz) for yy,zz in((1.20,-.29),(1.19,-.18),(.85,-.195),(.54,-.17),(.515,.0),(.515,.24),(.45,.30),(.24,.32))] for u in(-1,-.5,0,.5,1)]);U=np.array([[(u*.4,v*.22) for v in range(8)] for u in range(5)]);m.grid(G,U,(CLOTH,skin));m.grid(G-[0,.007,.007],U,(CLOTH,'#e6d2a8'),flip=True);m.solid(-.36,-.27,.36,.3,-1,1);m.pop()
def tea(m,x,z,y): # white pot and two covered cups on a tray
    m.lathe([(0,.012),(.20,.012),(.215,.035),(.205,.035),(.195,.018)][::-1],(FINE,'#6a2018'),24,x,y,z);m.lathe([(.05,0),(.085,.03),(.095,.08),(.07,.13),(.03,.14),(.03,.155),(.012,.17),(0,.17)],(GLAZE,'#e4e9ea'),20,x-.07,y+.02,z)
    for q in(.07,.13):m.lathe([(.020,0),(.036,.02),(.042,.05),(.040,.055),(.015,.07),(0,.075)],(GLAZE,'#dfe6e8'),14,x+q,y+.02,z+(.06 if q<.1 else -.05))
def bedst(m,x,z,y,a=0): # low wooden bed with bedding, curtains on a frame
    w=(FINE,'#5a2418');m.push(x,y,z,a);m.box(-1.05,.26,-.55,1.05,.34,.55,w,.012,.6);[m.box(s*1.0-.04,0,q*.50-.04,s*1.0+.04,1.95,q*.50+.04,w,.008,.7) for s in(1,-1) for q in(1,-1)];m.box(-1.0,.34,-.50,1.0,.44,.50,(CLOTH,'#c8b070'),.04,.5);m.box(-.98,.44,-.48,.30,.53,.48,(CLOTH,'#8a2a30'),.04,.5);m.lathe([(0,-.42),(.09,-.42),(.10,-.38),(.10,.38),(.09,.42),(0,.42)],(CLOTH,'#e8dfc4'),12,0,0,0) if 0 else m.box(.62,.44,-.36,.86,.58,.36,(CLOTH,'#d8cda8'),.06,.4)
    for q in(1,-1):m.box(-1.0,1.90,q*.50-.03,1.0,1.96,q*.50+.03,w,.006,.6,ax=0)
    for s in(1,-1):
        m.box(s*1.0-.03,1.90,-.5,s*1.0+.03,1.96,.5,w,.006,.6,ax=2);n=22;u=np.linspace(0,1,n);x0=s*.98;P=np.array([[(x0-s*.42*v*(.55+.45*abs(2*h-1)**1.5),.36+1.56*h,.52+.025*math.sin(v*34)) for h in(0,.25,.5,.75,1)] for v in u]);U=np.array([[(v*.8,h*1.2) for h in(0,.25,.5,.75,1)] for v in u]);m.grid(P,U,(CLOTH,'#4a6a78'),flip=s>0);m.grid(P-[0,0,.004],U,(CLOTH,'#4a6a78'),flip=s<0)
    m.solid(-1.05,-.55,1.05,.55,-1,.6);m.pop()
# ---- Myeongnyegung
XG=np.linspace(-9.6,9.6,9);ZG=np.array([-3.5,-1.25,1.25,3.5])
def sgd(lod): # Seogeodang: two floors and no paint; eight bays by three below, six by one above. King Seonjo lived and died in it (1593-1608)
    m=Mesh(2101,lod);X,Z=XG,ZG;f=lambda s,i:(None if 2<=i<=5 else PC) if s=='F' else (V_ if i in(0,7) else W_ if i in(1,6) else D_) if s=='B' else (W_ if i==1 else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006
        Na.pscreen(m,0,Z[0]+.5,y,['ink%d'%(i%4) for i in range(8)],.48,1.7);m.box(-1.0,y,Z[0]+.95,1.0,y+.012,Z[0]+2.0,(MAT,'#d6c48a'),.003,.7);Na.seat(m,0,Z[0]+1.45,y+.012,0,'#8c2c2c','#c8a24a',1.6,.85);table(m,0,-.05,y,.95,.46,.34,LACR_);m.push(0,y+.34,-.05);cens(m,.24);m.pop();[Na.candle(m,s*.75,-.05,y,.9) for s in(1,-1)]
        for q in((X[0]+X[1])/2,(X[1]+X[2])/2):mats(m,[(q,.4)],k)
        sdesk(m,X[1]-.2,-.7,k);bookrack(m,X[0]+1.0,Z[0]+.34,k,0,1.6,1.7);Yu.files(m,X[1]+.3,X[2]-.3,Z[0]+.45,k,3);Hs.lampstand(m,X[2]-.5,-1.6,k);sdesk(m,X[7]+.2,-.7,k);[chest_(m,X[7]+.35+.8*i,Z[0]+.5,k,'#1e2c4a' if i else '#8a2418',.62,.46) for i in range(2)];Go.chest(m,X[6]+.9,Z[0]+.5,0,k) if 1 else None;mats(m,[(X[6]+1.2,.5),(X[7]+1.2,.5)],k)
    z1=Z[2];cut=2.25+1.45+.55-.16
    R=topless(m,cut,X=X,Z=Z,t=.55,b=1.0,hc=2.75,r=.165,st=f,ov=1.45,out=.55 if 0 else 1.0,figs=0,big=.8,lift=.42,furn=g,ceil=False,cl=[(x,z1) for x in X[1:-1]],rooms=((X[0],X[2],Z[0],Z[2]),(X[6],X[8],Z[0],Z[2])),boards=[(X[2]+.06,Z[0]+.08,X[6]-.06,Z[2]-.02),(X[0]+.08,Z[2]+.06,X[8]-.08,Z[3]-.08)],inner=[('z',z1,X[i],X[i+1],int(i in(1,6))) for i in(0,1,6,7)]+[('x',X[2],Z[0],z1,1),('x',X[6],Z[0],z1,1)],steps=(('F',0,2.6),('F',X[1],1.5),('F',X[7],1.5)))
    d2=2*(R.B-R.cut);w2=2*(R.A-R.cut);yu=float(R.S(0,R.B-R.cut,1-R.cut/R.B)[1])+.50;X2=np.linspace(-w2/2+.12,w2/2-.12,7);Z2=np.array([-d2/2+.12,d2/2-.12])
    m.box(X2[0]-.1,yu-.9,Z2[0]-.02,X2[-1]+.1,yu,Z2[0]+.12,(LIME,'#e9e0cc'),0,.9,ax=0);m.box(X2[0]-.1,yu-.9,Z2[1]-.12,X2[-1]+.1,yu,Z2[1]+.02,(LIME,'#e9e0cc'),0,.9,ax=0);[m.box(x-.06,yu-.9,Z2[0],x+.06,yu,Z2[1],(LIME,'#e9e0cc'),0,.9) for x in(X2[0],X2[-1])]
    upper_(m,yu,X=X2,Z=Z2,hc=1.95,r=.14,st=lambda s,i:dict(style='win',kind='sq') if s in'FB' else V_,ov=1.35,hr=2.1,figs=0,big=.8,lift=.40,boards=[],ceil=False,steps=())
    if not lod:m.box(X[2]+.1,1.0+2.72,Z[0]+.1,X[6]-.1,1.0+2.76,Z[2]-.1,(PLANK,'#9a7a54'),0,1.4,ax=0);[beamz(m,Z[0]+.1,Z[3]-.1,1.0+2.45,x,.34,.24,'beam') for x in X[2:7]]
    return m
def jjd(lod): # Jeukjodang, where Injo took the throne in 1623: a floor of three bays between two heated rooms on either side
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.45,y,['ink%d'%(i%4) for i in range(8)],.46,1.65);m.box(-1.3,y,Z[0]+.9,1.3,y+.012,Z[0]+2.2,(MAT,'#d6c48a'),.003,.7);Na.seat(m,0,Z[0]+1.5,y+.012,0,'#8c2c2c','#c8a24a',1.8,.95);table(m,0,.15,y,1.1,.5,.34,LACR_);m.push(0,y+.34,.15);cens(m,.26);m.pop()
        for q in(X[0]+1.1,X[6]+1.1):bookrack(m,q,Z[0]+.34,k,0,1.5,1.6);sdesk(m,q,-.7,k);mats(m,[(q,.3)],k)
        Hs.lampstand(m,X[2]-.5,-1.7,k);chest_(m,X[1]+.7,Z[0]+.5,k,'#8a2418');Hs.quilt(m,X[5]+1.2,k,Z[0]+.42,0,['#7a8aa0','#c8b890'],w=.8);mats(m,[(X[1]+1.2,.3),(X[5]+1.2,.3)],k)
    m=hal(lod,2102,7,18.2,2,2,g,d=(-3.0,1.4,2.9),t=.60,b=1.05,roof='hip',ov=1.35,hr=2.9,figs=0,big=.85);board_(m,'s:卽阼堂',.50,1.05+2.75-.10,2.9+.36,.20);return m
# ---- Nambyeolgung
XE=np.array([-6.3,-3.15,0,3.15,6.3]);ZE=np.array([-4.3,-2.8,0,2.8,4.3]);BE=1.05;UE=BE+3.25
def msr(lod): # house of the chief envoy: two rooms with heated floors in the east, four bays of hall, two boarded rooms in the west; Myeongseolru above it, with a name board written by a Qing envoy in 1735
    m=Mesh(2103,lod);X,Z=XE,ZE;f=lambda s,i:None if s=='F' else (D_ if i in(1,2) else V_) if s=='B' else (None if i==(0 if s=='R' else 3) else V_ if s=='L' else W_)
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;c=(X[1]+X[3])/2;Na.pscreen(m,c,Z[1]+.45,y,['peo%d'%(i%4) for i in range(8)],.52,1.85);m.box(c-2.6,y,Z[1]+.8,c+2.6,y+.014,Z[2]+1.4,(CLOTH,'#7a3a30'),.004,.8)
        armch(m,c-.95,Z[1]+1.5,y+.014,.12);armch(m,c+.95,Z[1]+1.5,y+.014,-.12);table(m,c,Z[1]+1.6,y+.014,.72,.56,.78,LACR_);tea(m,c,Z[1]+1.6,y+.794);[armch(m,c+s*2.1,Z[2]-.1,y+.014,-s*PI/2,'#8a7a68') for s in(1,-1)];[Na.candle(m,c+s*2.2,Z[1]+.9,y,1.35) for s in(1,-1)];Go.brazier(m,c,.75,y+.014)
        q=(X[3]+X[4])/2;bedst(m,q+.15,Z[1]+.85,k,0);Hs.lampstand(m,q-1.1,Z[1]+1.9,k);sdesk(m,q,1.4,k);mats(m,[(q,2.1)],k);chest_(m,q+1.0,Z[2]+.4,k,'#1e2c4a',.6,.46);q=(X[0]+X[1])/2;[chest_(m,q-.9+.8*i,Z[1]+.55,k,['#8a2418','#1e2c4a','#5a3a20'][i],.66,.5) for i in range(3)];Hs.cabinet(m,q-.95,Z[2]+.4,PI/2,.95,.45,2,y=y,c='#7a4426',h=.6);bales(m,q-.4,1.5,y,2,1,2)
    st=lambda s,i:f(s,i)
    topless(m,X=X,Z=Z,t=.60,b=BE,hc=2.85,r=.17,st=st,out=1.15,furn=g,ceil=False,cl=[(x,z) for x in X[1:-1] for z in(Z[1],Z[3])]+[(X[0],Z[2])]*0,rooms=((X[3],X[4],Z[1],Z[3]),),boards=[(X[0]+.08,Z[1]+.06,X[3]-.06,Z[3]-.04),(X[0]+.08,Z[3]+.05,X[4]-.08,Z[4]-.08),(X[0]+.08,Z[0]+.08,X[4]-.08,Z[1]-.05)],inner=[('z',Z[3],X[0],X[1],1),('z',Z[3],X[3],X[4],1),('z',Z[1],X[0],X[1],0),('z',Z[1],X[3],X[4],0),('x',X[1],Z[1],Z[3],1),('x',X[3],Z[1],Z[3],1)],steps=(('F',(X[1]+X[2])/2+1.5,2.8),('B',0,1.6)))
    y=UE
    if not lod:
        m.quad([X[0]+.1,y-.10,Z[0]+.1],[X[4]-.1,y-.10,Z[0]+.1],[X[4]-.1,y-.10,Z[4]-.1],[X[0]+.1,y-.10,Z[4]-.1],(PLANK,'#a07a54'),seg=1.4);[beamx(m,X[0]+.1,X[4]-.1,y-.40,z,.26,.20) for z in(Z[1],-1.4,0,1.4,Z[3])]
        [m.box(X[0]+.12,BE+2.35,z-.08,X[1]-.12,y-.1,z+.08,(LIME,'#e9e0cc'),.004,.9) or m.box(X[3]+.12,BE+2.35,z-.08,X[4]-.12,y-.1,z+.08,(LIME,'#e9e0cc'),.004,.9) for z in(Z[1],Z[3])]
    S=sides(X,Z,X[-1]-X[0],Z[-1]-Z[0])
    for a,E,off in S:m.push(0,0,0,a);m.box(E[0]-.1,y-.36,off-.06,E[-1]+.1,y-.02,off+.06,(PAINT,REDD),.01,.8,ax=0);m.pop()
    def h(m,X,Z,b):
        q=b+.006;Na.pscreen(m,.2,Z[1]+.2,q,['ink%d'%(i%4) for i in range(8)],.46,1.6);table(m,.2,-1.1,q,1.9,.75,.74,LACR_);tea(m,.7,-1.1,q+.74);armch(m,.2,-1.95,q);m.box(-.45,q+.74,-1.3,.15,q+.746,-.92,(HANJI,'#f0ead8'),0,.5);m.lathe([(0,0),(.05,0),(.058,.03),(.05,.10),(.044,.10),(.04,.02)],(GLAZE,'#5a7a90'),14,-.55,q+.74,-1.05);[m.tube([[-.55+.01*i,q+.76,-1.05],[-.58+.035*i,q+1.02,-1.03]],.007,(FINE,'#a07a4a'),6) for i in(-1,0,1)]
        [armch(m,x,z,q,a,'#8a7a68') for x,z,a in((-1.5,.6,PI/2-.3),(1.9,.7,-PI/2+.3))];mats(m,[(-.4,2.0),(.9,2.1)],q);Go.jar(m,X[4]-.6,Z[1]+.2,.5,q) if 0 else None;[Go.lamp(m,x,q+2.0,Z[3],.35) for x in(X[1],X[3])]
    upper_(m,y,X=X,Z=Z,hc=2.55,r=.155,st=lambda s,i:(None if (s=='R' and i==2) else 'rail') if s in'FBR' else PC,ov=1.5,hr=2.9,figs=3,big=.85,lift=.48,furn=h,cl=[(X[1],Z[1]),(X[1],Z[3]),(X[3],Z[1]),(X[3],Z[3])],inner=[('x',X[1],Z[0],Z[1],0),('x',X[1],Z[1],Z[2],1),('x',X[1],Z[2],Z[3],1),('x',X[1],Z[3],Z[4],0)],steps=());m.push(0,y,0);board_(m,'s:明雪樓',.50,2.55-.12,Z[4]+.36,.20);m.pop()
    if not lod: # the stair on the east side
        n=16;run=.27;t=.02;R=(y-t)/n;x=X[-1]+1.62;zt=-.72;z0=zt+n*run
        for i in range(n):yy=t+(i+1)*R;z=z0-(i+1)*run;m.box(x-.45,yy-.05,z-.02,x+.45,yy,z+run,(PLANK,'#b08a62'),.006,.5,ax=0);m.floor(x-.45,z-.01,x+.45,z+run,yy)
        for s in(1,-1):m.beam([x+s*.48,t,z0],[x+s*.48,y,zt],.07,.26,(PAINT,REDD),bv=.008);m.tube([[x+s*.48,t+.95,z0],[x+s*.48,y+.80,zt]],.035,(PAINT,REDD),8);[m.box(x+s*.48-.03,t+(y-t)*q/4,z0-(z0-zt)*q/4-.03,x+s*.48+.03,t+(y-t)*q/4+.92,z0-(z0-zt)*q/4+.03,(PAINT,REDD),.006,.7) for q in range(5)]
        m.box(X[-1]-.05,y-.10,zt-1.15,x+.52,y,zt+.02,(PLANK,'#b08a62'),.006,.6);m.floor(X[-1]-.3,zt-1.15,x+.52,zt+.02,y);[m.box(x+.40,-.2,q-.07,x+.54,y+.8,q+.07,(PAINT,REDD),.01,.8) for q in(zt-1.08,zt)];m.box(X[-1]+.1,y+.72,zt-1.10,x+.5,y+.78,zt-1.04,(PAINT,REDD),.006,.7,ax=0);m.box(x+.44,y+.72,zt-1.1,x+.50,y+.78,zt,(PAINT,REDD),.006,.7,ax=2);m.solid(x+.45,zt-1.1,x+.6,zt,y-.2,y+1);m.solid(X[-1]+.2,zt-1.3,x+.5,zt-1.12,y-.2,y+1)
    return m
XY=np.array([-6.9,-5.0,-1.75,1.75,5.0,6.9]);ZY=np.array([-5.6,-3.0,.2,3.4,5.3])
def syc(lod): # Seoyeoncheong, the reception hall: six bays, galleries on three sides, a rear wing of nine; nothing divides the inside. The host sat in the west, the guests in the east
    m=Mesh(2104,lod);X,Z=XY,ZY;b=1.0;hc=3.15;zb=Z[0]-4.2
    m.push(0,0,Z[0]-1.6,PI/2) # rear wing: its ridge runs back
    pav(lod,1,np.array([-.0,2.6,4.2])-1.6+0,X[1:5],t=.45,b=b,hc=hc,r=.18,m=m,ground=False,roof_='gab',ov=1.35,st=lambda s,i:None if s=='L' else (V_ if s in'FB' else (D_ if i==1 else W_)),ceil=False,boards=[]);m.pop()
    def g(m,X,Z,b):
        y=b+.006;m.box(X[1]+.2,y,Z[0]-.6,X[4]-.2,y+.014,Z[3]-.5,(CLOTH,'#7a3a30'),.004,.8);y+=.014
        for s in(1,-1): # the king's side and the envoys': armchairs face to face, each with a table
            m.push(s*3.7,0,-1.2,-s*PI/2);Na.pscreen(m,0,-1.0,y,['peo%d'%(i%4) for i in range(6)] if s>0 else ['ink%d'%(i%4) for i in range(6)],.50,1.85);m.pop()
            for q in((-1.9,-.5) if s>0 else (-1.2,)):armch(m,s*3.0,q,y,-s*PI/2,'#d8923e' if s<0 or q<-1 else '#8a7a68');table(m,s*2.1,q,y,.62,.90,.80,LACR_) if 1 else None;tea(m,s*2.1,q,y+.80);[Mk.bowlf(m,s*2.1+(.14 if i%2 else -.14),q-.3+.15*i,y+.80,'#e8ecea',['#b8402a','#d8a83a','#6a4a2a','#e8dcc0'][i%4],.075) for i in(0,1,3,4)]
        table(m,0,Z[0]-2.0,y-.014,2.6,.7,.84,LACB_);[m.lathe([(.05,0),(.10,.05),(.12,.18),(.07,.30),(.045,.34),(.06,.38),(.05,.38),(.03,.34)],(GLAZE,'#e6ebee'),18,x,y+.826,Z[0]-2.0) for x in(-.9,-.55,.9)];[Na.candle(m,s*1.5,Z[0]-1.0,y-.014,1.5) for s in(1,-1)];J.drum(m,-4.3,Z[0]-2.2,y-.014,.42,'#8a2a20',.6);[Go.lamp(m,x,b+2.3,z,.55) for x in(X[1]+1.6,X[4]-1.6) for z in(Z[2],)];mats(m,[(x,Z[3]-.2) for x in(-3.2,-1.8,1.8,3.2)],y-.014)
        umaru(m,X[1]+.1,zb+.1,X[4]-.1,Z[0]-.02,b+.005)
    pav(lod,1,X,Z,t=.45,b=b,hc=hc,r=.19,m=m,st=lambda s,i:None if s=='F' or (s=='B' and i in(1,2,3)) else (V_ if s=='B' else W_ if i in((1,2) if s=='R' else (1,2)) else None if i==(0 if s=='R' else 3) else V_),ov=1.6,hr=3.3,figs=5,big=1.0,lift=.52,out=1.3,furn=g if not lod else None,ceil=False,cl=[(X[1],Z[3]),(X[2],Z[3]),(X[3],Z[3]),(X[4],Z[3]),(X[1],Z[1]),(X[4],Z[1])],steps=(('F',0,3.4),('L',-1.2,1.8),('R',1.2,1.8)))
    if not lod: # floors of the wing's base, beams, ceiling boards
        st2_=lambda *q:None;px=5.0+1.3
        for x in(X[1],X[4]):beamz(m,zb+.1,Z[4]-.1,b+hc-.18,x,.42,.30,'beam')
        for z in(Z[0],Z[1],Z[2],Z[3]):beamx(m,X[1]+.1,X[4]-.1,b+hc-.10,z,.40,.28,'beam')
        m.quad([X[0]+.1,b+hc+.16,zb+.1],[X[5]-.1,b+hc+.16,zb+.1],[X[5]-.1,b+hc+.16,Z[4]-.1],[X[0]+.1,b+hc+.16,Z[4]-.1],(PAINT,'#2a5a4c'),seg=1.)
        for z in np.arange(zb+.4,Z[4]-.2,.62):m.box(X[0]+.1,b+hc+.08,z-.035,X[5]-.1,b+hc+.16,z+.035,(PAINT,GRN),0,1.2,ax=0)
    tier(m,-6.3,6.3,zb-1.0,Z[0]-1.0,.45,0,m.rg,cap=.18);slabs(m,-5.95,zb-.65,5.95,Z[0]-1.0,.45,m.rg,.8);m.floor(X[1],zb,X[4],Z[0]+.1,b)
    m.box(-9.6,-.3,-2.6,-8.0,.45,.6,(GRAN,'#cfc6b8'),.02,1.) # terrace for the king's tent
    board_(m,'s:西宴廳',.60,b+hc-.10,Z[4]+.42,.20);return m
def gcj(lod): # Gaechunjeong in the garden: one and a half bays of heated room, the rest floor and gallery
    X=np.array([-3.9,-1.3,1.3,3.4]);Z=np.array([-2.5,0,2.5,3.7]);st=lambda s,i:('rail' if i==2 else None) if s=='F' else (W_ if i==0 else 'rail') if s=='B' else (W_ if s=='L' and i<2 else None if i in(0,2) and s=='R' and i==0 else 'rail')
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;sdesk(m,-2.6,-1.4,k);mats(m,[(-2.6,-.6)],k);Hs.lampstand(m,-3.4,-2.0,k);mats(m,[(.2,-1.2),(1.7,-1.0),(.8,1.2)],y);baduk(m,.95,-1.0,y,PI/2);table(m,1.0,1.0,y,.7,.45,.30,LACR_);tea(m,1.0,1.0,y+.30)
    m=pav(lod,2105,X,Z,.30,.80,2.55,.13,st,'hip',ov=1.25,hr=2.5,lift=.44,figs=3,big=.7,furn=g,cl=[(X[1],Z[2]),(X[2],Z[2])],rooms=((X[0],X[1],Z[0],Z[2]),),inner=[('z',Z[2],X[0],X[1],1),('x',X[1],Z[0],Z[2],1)],boards=[(X[1]+.06,Z[0]+.08,X[3]-.08,Z[2]-.02),(X[0]+.08,Z[2]+.05,X[3]-.08,Z[3]-.08)],steps=(('F',X[0]+1.3,1.3),('F',0,1.3)))
    board_(m,'s:皆春亭',.38,.80+2.55-.10,Z[3]+.32,.2);return m
# ---- the arsenal
def horn(q):t=np.linspace(0,1,9);q.tube(np.c_[.10*np.sin(t*2.2),t*.34,.05*t],.034*(1-t)+.004,(GLAZE,'#ffffff'),8)
def bowf(m,x,y,z,a=0): # a bow drying on its form, bent against the string and tied down
    m.push(x,y,z,a);t=np.linspace(-1,1,17);P=np.c_[t*.46,.10+.24*np.abs(t)**1.7,0*t];m.tube(P,.015+.004*(1-np.abs(t)),(FINE,'#6a4a28'),7);m.box(-.40,0,-.03,.40,.075,.03,(PLANK,'#b08c60'),.012,.5,ax=0);[m.tube([[s*.30,.02,.035],[s*.30,.20,.035],[s*.30,.20,-.035],[s*.30,.02,-.035]],.006,(CLOTH,'#e0d4b0'),4) for s in(1,-1)];m.pop()
def bowm(lod): # the bow makers: black buffalo horn, bamboo and mulberry wood, ox sinew, glue from the swim bladder of the croaker warm over embers; bows bound to their forms, finished ones on the wall
    def g(m,X,Z,b):
        w=(PLANK,'#a07c50');table(m,X[0]+1.35,-.35,b,2.0,.75,.36,'#7a5236')
        for i in range(4):bowf(m,X[0]+.95+.3*i-.1,b+.365,-.55+.14*i,.15)
        for i in range(3):m.push(X[1]+.55,b+.02+.0*i,-1.2+.55*i,PI/2);bowf(m,0,0,0);m.pop()
        for k in range(2):m.box(X[0]+.2,b+.95+.5*k,Z[0]+.10,X[2]-.2,b+1.0+.5*k,Z[0]+.42,w,.005,.8,ax=0)
        m.scatter(proto(horn,'horn'),[rotm(m.rg.uniform(0,6),PI/2-.1) for _ in range(12)],[(X[0]+.4+.30*i,b+1.04,Z[0]+.2+.08*(i%2)) for i in range(12)],.25,cols=[lin('#2a2624')]*12);[m.box(X[0]+.35+.42*i,b+1.5,Z[0]+.14,X[0]+.70+.42*i,b+1.56+.03*(i%3),Z[0]+.38,(FINE,['#d8b87a','#c8a060','#e0caa0'][i%3]),.006,.3) for i in range(9)]
        for i in range(8):m.push(X[1]+.4+i*.25,b+.92,Z[0]+.38);m.tube([[0,0,0],[.02,-.28,.03],[-.01,-.55,.02]],[.022,.034,.010],(CLOTH,'#e8dcc0'),6);m.pop() # sinew hung up to dry
        Go.brazier(m,X[1]+1.6,.55,b);m.lathe([(0,.0),(.10,.01),(.13,.08),(.12,.15),(.135,.16),(.11,.16),(.10,.09),(0,.04)],IRN,20,X[1]+1.6,b+.22,.55);m.lathe([(0,.12),(.105,.12)],(GLAZE,'#c89a50'),14,X[1]+1.6,b+.22,.55);m.tube([[X[1]+1.6,b+.34,.55],[X[1]+1.85,b+.62,.45]],.010,(FINE,'#c0a070'),5)
        for i in range(12):Sg.bow(m,X[2]+.28+.17*i,b+1.62,Z[0]+.16)
        m.box(X[2]+.15,b+1.56,Z[0]+.10,X[3]-.15,b+1.62,Z[0]+.15,PW,.004,.8,ax=0);[m.box(X[2]+.2,b+.02+.06*i,Z[0]+.2,X[3]-.3,b+.07+.06*i,Z[0]+.5-.04*(i%2),(FINE,'#d0aa68'),.005,.6,ax=0) for i in range(5)];mats(m,[(X[0]+1.35,.55),(X[1]+1.0,.3),(X[2]+1.3,.3)],b+.004,'#c8b078');bowf(m,X[2]+1.3,b+.02,.75,.1);bits(m,'shv',(FINE,'#d8bc88'),50,lambda r:(X[0]+1.35+r.normal(0,.6),b+.01,.4+r.normal(0,.3)),.03)
    return rng(lod,2106,lambda s,i:OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def feath(q):q.poly([(0,0),(.022,.05),(.026,.16),(.012,.24),(0,.26),(-.012,.24),(-.026,.16),(-.022,.05)],.002,(CLOTH,'#ffffff'),0)
def arrm(lod): # the arrow makers: shafts of bamboo straightened over embers, pheasant feathers, forged heads; a hundred to the bundle
    def g(m,X,Z,b):
        BM=(FINE,'#d2b878')
        def bun(q):
            r=np.random.default_rng(3);[q.tube([[x,0,z],[x,.86,z]],.0042,BM,4,cap=False) for x,z in r.normal(0,.030,(34,2))];[q.lathe([(.052,y),(.060,y+.01),(.060,y+.03),(.052,y+.04)],(CLOTH,'#7a3a24'),12) for y in(.18,.62)]
            [q.box(x-.010,.68,z-.001,x+.010,.82,z+.001,(CLOTH,'#8a7a5a'),0,1) for x,z in r.normal(0,.034,(14,2))]
        if not lod:m.scatter(proto(bun,'abun'),[rotm(m.rg.uniform(0,6),.10) for _ in range(26)],[(X[2]+.3+.17*(i%13),b+.03,Z[0]+.28+.20*(i//13)) for i in range(26)],.15)
        else:m.box(X[2]+.2,b,Z[0]+.2,X[3]-.2,b+.85,Z[0]+.55,(MAT,'#c8ac70'),0,1)
        m.box(X[2]+.15,b+.52,Z[0]+.60,X[3]-.15,b+.56,Z[0]+.64,PW,.004,.8,ax=0)
        for q in(X[0]+1.3,X[1]+1.2):Go.brazier(m,q,.35,b);mats(m,[(q,-.45)],b+.004,'#c8b078')
        for i in range(24):x=X[0]+.35+.014*(i%12)+(.0 if i<12 else .25);m.tube([[x,b+.02+.012*(i%3),-1.2],[x+m.rg.normal(0,.01),b+.02+.012*(i%3),-.3]],.0045,(FINE,'#d8c48a'),5,cap=False)
        table(m,X[1]+1.3,-1.25,b,1.9,.6,.36,'#7a5236')
        if not lod:rg=m.rg;m.scatter(proto(feath,'feath'),[rotm(rg.uniform(0,6),PI/2-.02) for _ in range(70)],[(X[1]+.5+rg.uniform(0,1.6),b+.368+.0008*i,-1.4+rg.uniform(0,.4)) for i in range(70)],.35,cols=[lin(['#8a5a30','#4a3a2a','#c8b89a','#6a4a30'][i%4]) for i in range(70)])
        [m.box(X[0]+.2,b+.9+.45*k,Z[0]+.10,X[2]-.2,b+.95+.45*k,Z[0]+.40,(PLANK,'#a07c50'),.005,.8,ax=0) for k in range(2)];[Go.basket(m,X[0]+.55+.55*i,Z[0]+.25,.16,.12,b+.95,(BRONZE,'#6c6862') if i%2 else (CLOTH,'#7a5a3a')) for i in range(8)]
        for i in range(6):m.push(X[0]+.5+.7*i,b+1.42,Z[0]+.25);m.lathe([(0,0),(.055,.0),(.060,.02),(.060,.30),(.055,.32),(0,.32)],(FINE,'#7a2a1c' if i%2 else '#2a2420'),14);m.pop()
    return rng(lod,2107,lambda s,i:OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def bullanggi(m,x,z,y=0,a=0,L_=1.0): # breech-loading swivel gun of bronze with its chamber beside it
    m.push(x,y,z,a);m.push(0,.16,0,0,PI/2);B=(BRONZE,'#7a7a52');s=L_;m.lathe([(.0,-.62*s),(.06,-.62*s),(.075,-.56*s),(.075,-.20*s),(.060,-.18*s),(.058,.10*s),(.066,.12*s),(.050,.14*s),(.046,.40*s),(.054,.42*s),(.040,.45*s),(.038,.60*s),(.050,.63*s),(.050,.66*s),(.026,.66*s),(.024,.5*s)],B,20);m.pop();m.box(-.05,.15,-.50*s,.05,.245,-.24*s,(BRONZE,'#2a2a22'),.004,.4);[m.tube([[q*.05,.16,.0],[q*.12,.16,.0]],.022,B,8) for q in(1,-1)];m.pop()
    m.push(x+.26*math.cos(a),y+.05,z-.26*math.sin(a),a,PI/2);m.lathe([(0,-.16),(.045,-.16),(.05,.14),(.03,.17),(0,.17)],(BRONZE,'#6c6c48'),16);m.pop()
def mold(m,x,z,y=0): # bell-shaped clay mould in two halves, bound with rope
    m.lathe([(0,.62),(.10,.60),(.18,.52),(.21,.30),(.24,.04),(.25,0)],(EARTH2,'#8a6a4c'),20,x,y,z);[m.tube(np.c_[x+np.cos(t)*r,np.full(17,y+h),z+np.sin(t)*r],.012,(MAT,'#b89a62'),5,cap=False) for h,r in((.14,.242),(.36,.215)) for t in(np.linspace(0,2*PI,17),)]
def fdy(lod): # the founders: a clay furnace with box bellows, moulds buried in sand, a gun just broken out; round shot and small guns
    def g(m,X,Z,b):
        x=X[0]+1.25;m.lathe([(.80,0),(.82,.05),(.74,.75),(.52,1.20),(.36,1.40),(.36,1.55),(.27,1.55),(.25,1.25),(.30,1.0)],(EARTHW,'#9a7c60'),26,x,b,Z[0]+1.05);m.lathe([(0,1.12),(.28,1.12)],(BRONZE,[2.6,.50,.08]),16,x,b,Z[0]+1.05);m.box(x-.16,b+.05,Z[0]+1.72,x+.16,b+.36,Z[0]+1.92,(EARTHW,'#4a3a30'),.03,.4);m.box(x-.10,b+.09,Z[0]+1.90,x+.10,b+.27,Z[0]+1.93,(BRONZE,[2.0,.36,.05]),0,.3);m.solid(x-.8,Z[0],x+.8,Z[0]+1.9,b-1,b+1.5)
        q=X[1]+.35;m.box(q-.32,b+.03,Z[0]+.45,q+.55,b+.72,Z[0]+1.35,(PLANK,'#7a5a3c'),.012,.5);m.tube([[q+.55,b+.40,Z[0]+.9],[q+1.05,b+.40,Z[0]+.9]],.028,PW,7);m.box(q+1.03,b+.32,Z[0]+.62,q+1.09,b+.48,Z[0]+1.18,PW,.008,.5);m.tube([[q-.32,b+.16,Z[0]+.95],[x+.6,b+.16,Z[0]+1.0]],.055,(EARTHW,'#6a4c38'),8);m.solid(q-.32,Z[0]+.4,q+.55,Z[0]+1.4,b-1,b+.8)
        m.box(X[1]+.2,b,.05,X[2]+.9,b+.16,1.75,(EARTH2,'#4a3d30'),.05,.7);[mold(m,X[1]+.65+.62*i,.55+.5*(i%2),b+.10) for i in range(5)];m.solid(X[1]+.2,.05,X[2]+.9,1.75,b-1,b+.4)
        bullanggi(m,X[2]+1.75,.9,b,.35);bullanggi(m,X[2]+1.75,-.35,b,.15,.85)
        m.box(X[2]+.2,b+.50,Z[0]+.12,X[3]-.2,b+.55,Z[0]+.55,(PLANK,'#a07c50'),.006,.8,ax=0)
        for i in range(9):m.push(X[2]+.36+.23*i,b+.60,Z[0]+.32,.2*(i%3-1),PI/2);m.lathe([(0,-.20),(.030,-.20),(.034,-.16),(.024,-.14),(.022,.10),(.028,.14),(.028,.16),(.012,.16),(.011,.05)],(BRONZE,'#6c6a48'),12);m.pop()
        def ball(q):q.lathe([(0,-1),(.5,-.866),(.866,-.5),(1,0),(.866,.5),(.5,.866),(0,1)],(BRONZE,'#ffffff'),12)
        r=.055;P=[(X[2]+.45+r*2*(i+.5*l),b+r+l*r*1.63,Z[0]+.35+r*2*(j+.5*l)) for l in range(4) for i in range(7-l) for j in range(4-l)];m.scatter(proto(ball,'shot'),[np.eye(3)*r]*len(P),P,.12,cols=[lin('#3a3632')]*len(P)) if not lod else None
        tub(m,X[1]+1.7,Z[0]+.5,b,.30,.36,W8);[m.tube([[X[1]+2.15+.06*i,b,Z[0]+.5],[X[1]+2.10+.1*i,b+1.7,Z[0]+.14]],.016,IRN,6) for i in range(3)];bits(m,'slag2',(STONE,'#4a3f3a'),40,lambda r:(r.uniform(X[0]+.3,X[1]+1.5),b+.01,r.uniform(.2,1.7)),.06)
    return rng(lod,2108,lambda s,i:None if s=='F' and i==0 else OP if s=='F' else V_,g,back=(1,2),steps=((0,1.6),(1,1.3),(2,1.3)))
def gunyd(lod): # finished pieces laid out for the inspector: bronze guns on beams, chambers, iron shot in heaps
    m=Mesh(2109,lod);rg=m.rg
    for z in(-.45,.45):m.box(-2.6,.0,z-.08,2.6,.14,z+.08,(PLANK,'#8a6c4a'),.015,.8,ax=0)
    for i in range(7):bullanggi(m,-2.2+.72*i,0,.12,PI if i%2 else 0,1.15)
    def ball(q):q.lathe([(0,-1),(.5,-.866),(.866,-.5),(1,0),(.866,.5),(.5,.866),(0,1)],(BRONZE,'#ffffff'),12)
    r=.075;P=[(3.1+r*2*(i+.5*l),r+l*r*1.63,-.35+r*2*(j+.5*l)) for l in range(4) for i in range(5-l) for j in range(5-l)];m.scatter(proto(ball,'shot'),[np.eye(3)*r]*len(P),P,.12,cols=[lin('#3a3632')]*len(P)) if not lod else m.box(3.0,0,-.4,3.8,.4,.4,(BRONZE,'#3a3632'),0,1)
    m.solid(-2.6,-.8,3.9,.8,-1,.5);return m
# ---- Taepyeonggwan: what was left
def rui(lod): # stone base of the fallen tower: kerb broken in places, the stones of its posts, heaps of tiles, grass
    m=Mesh(2110,lod);rg=m.rg;w,d,h=8.4,5.4,.62;g=(GRAN,'#b0a798')
    for s in(1,-1):
        for ax in(0,1):
            L_=2*(w if ax==0 else d);x=-L_/2
            while x<L_/2-.3:
                l=rg.uniform(.7,1.4);l=min(l,L_/2-x);gone=rg.random()<.20
                if not gone:
                    m.push(*((x+l/2,0,s*d) if ax==0 else (s*w,0,x+l/2)),(0 if ax==0 else PI/2)+rg.normal(0,.02),0,rg.normal(0,.015));m.box(-l/2+.01,-.3,-.18,l/2-.01,h-.17+rg.normal(0,.01),.18,g,.03,.6,ax=0);rg.random()<.72 and m.box(-l/2+.01,h-.16,-.24,l/2-.01,h+rg.normal(0,.012),.24,(GRAN,'#c2b9aa'),.03,.6,ax=0);m.pop()
                elif rg.random()<.7:m.push(*((x+l/2,.10,s*(d+.8)) if ax==0 else (s*(w+.8),.10,x+l/2)),rg.uniform(0,3),rg.normal(0,.2));m.box(-l/2,-.2,-.2,l/2,.2,.2,g,.04,.6,ax=0);m.pop()
                x+=l
    n=(9,6) if lod else (34,22) # the earth slopes down where kerb stones are gone
    U,V=np.meshgrid(np.r_[-w-.6,-w+.05,np.linspace(-w+.35,w-.35,n[0]),w-.05,w+.6],np.r_[-d-.6,-d+.05,np.linspace(-d+.35,d-.35,n[1]),d-.05,d+.6],indexing='ij');Y=h-.10+.04*np.sin(U*1.7)*np.cos(V*2.1)+.03*np.sin(U*4.1+V*3.3);o_=np.maximum(np.abs(U)-w,np.abs(V)-d);Y=np.where(o_>.1,-.12,np.where(o_>-.2,h-.26,Y));m.grid(np.stack([U,Y,V],-1),np.stack([U,V],-1)/1.6,(EARTH2,'#9a8a68'),flip=True);m.floor(-w,-d,w,d,h-.04)
    for x in np.linspace(-6,6,5):
        for z in(-3.2,0,3.2):
            if rg.random()<.86:m.box(x-.36,h-.25,z-.36,x+.36,h+.06,z+.36,(GRAN,'#c8bfb0'),.05,.5);m.lathe([(.27,.06),(.26,.15),(0,.15)],(GRAN,'#c8bfb0'),18,x,h,z);m.solid(x-.3,z-.3,x+.3,z+.3,-1,h+.12) if 0 else None
    def tilep(q):t=np.linspace(-1,1,6);G=np.array([[(.14*a,.035*(1-a*a),b) for b in(-.17,.17)] for a in t]);U=np.array([[(a*.14,b) for b in(-.17,.17)] for a in t]);q.grid(G,U,(CLAY,'#ffffff'),flip=True);q.grid(G-[0,.018,0],U,(CLAY,'#ffffff'))
    P=[(cx+rg.normal(0,.55),max(.02,hh*math.exp(-((i%9)/5.)**2))+.0,cz+rg.normal(0,.45)) for cx,cz,hh in((9.7,3.2,.32),(-4.6,6.9,.30),(3.9,-6.6,.26)) for i in range(80)]
    if not lod:m.scatter(proto(tilep,'tilep'),[rotm(rg.uniform(0,6),rg.normal(0,.35),rg.normal(0,.35)) for _ in P],P,.25,cols=[lin('#6c6c6c')]*len(P))
    def tuft(q):
        r=np.random.default_rng(5)
        for i in range(22):a=r.uniform(0,6.28);L_=r.uniform(.25,.62);o=r.uniform(0,.10);dx,dz=math.cos(a),math.sin(a);p=[(o*dx,0,o*dz),(o*dx+.12*L_*dx,L_*.6,o*dz+.12*L_*dz),(o*dx+.42*L_*dx,L_,o*dz+.42*L_*dz)];w_=.007;q.grid(np.array([[(x-dz*w_*s*(1-j/2.2),y,z+dx*w_*s*(1-j/2.2)) for j,(x,y,z) in enumerate(p)] for s in(-1,1)]),np.array([[(s*.05,j*.2) for j in range(3)] for s in(0,1)]),(CLOTH,'#ffffff'));q.grid(np.array([[(x-dz*w_*s*(1-j/2.2),y,z+dx*w_*s*(1-j/2.2)) for j,(x,y,z) in enumerate(p)] for s in(1,-1)]),np.array([[(s*.05,j*.2) for j in range(3)] for s in(0,1)]),(CLOTH,'#ffffff'))
    if not lod:
        Q=[(rg.uniform(-w,w),h-.08,rg.uniform(-d,d)) for _ in range(80)]+[((w+.35)*s,0,rg.uniform(-d,d)) for s in(1,-1) for _ in range(14)]+[(rg.uniform(-w,w),0,(d+.35)*s) for s in(1,-1) for _ in range(20)];m.scatter(proto(tuft,'tuft'),[rotm(rg.uniform(0,6))*rg.uniform(.6,1.3) for _ in Q],Q,.25,cols=[lin(['#6a7a38','#7c8a44','#8a8a4c','#5c7034'][i%4]) for i in range(len(Q))])
    m.box(3.1,-.2,d+.22,4.9,.32,d+.72,g,.04,.6,ax=0);m.floor(3.1,d-.3,4.9,d+.72,.32) # a step up in front
    for s in(1,-1):[m.solid(x0,s*d-.2,x1,s*d+.2,-1,h-.1) for x0,x1 in(((-w-.2,3.0),(5.0,w+.2)) if s>0 else ((-w-.2,w+.2),))];m.solid(s*w-.2,-d-.2,s*w+.2,d+.2,-1,h-.1)
    return m
# ---- the tax office
def osack(m,x,z,r,h,f): # open straw sack heaped with grain
    m.lathe([(r*.9,0),(r*1.05,h*.25),(r*1.02,h*.7),(r*.92,h),(r*1.02,h+.03),(r*.90,h+.04),(r*.82,h*.9)],(MAT,'#c8ac70'),20,x,.02,z,wob=.03);m.lathe([(r*.88,h*.92),(r*.6,h*1.12),(r*.25,h*1.22),(0,h*1.25)],f,18,x,.02,z);m.solid(x-r,z-r,x+r,z+r,-1,h)
def myd(lod): # tax rice on mats: one bale opened and measured with the ten-doe box, a strickle to level it, sweepings kept in a basket; bales counted and stacked behind
    m=Mesh(2111,lod);rg=m.rg;Mk.matg(m,-2.6,2.6,-1.6,1.8);R_=(EARTH2,[2.6,2.35,1.75]);heap(m,-.3,.2,1.25,1.0,.50,R_,.03,.02,False)
    def hok(x,z,a,full=1): # hok, the fifteen-mal box
        w=(PLANK,'#a8865a');m.push(x,.03,z,a);[m.box(*q,w,.006,.5) for q in((-.32,0,-.26,.32,.36,-.235),(-.32,0,.235,.32,.36,.26),(-.32,0,-.235,-.295,.36,.235),(.295,0,-.235,.32,.36,.235),(-.30,.0,-.24,.30,.03,.24))];[m.box(-.33,y,-.268,.33,y+.035,.268,IRN,.003,.5) if 0 else None for y in(.05,)];full and m.quad([-.29,.345,.23],[.29,.345,.23],[.29,.345,-.23],[-.29,.345,-.23],R_,seg=.3);m.solid(-.32,-.26,.32,.26,-1,.4);m.pop()
    hok(1.35,.55,.2);hok(1.75,-.55,-.3,0);m.push(1.35,.42,.55,.6);m.lathe([(0,-.42),(.022,-.42),(.022,.42),(0,.42)],(FINE,'#c8a468'),10) if 0 else m.tube([[-.42,0,0],[.42,0,0]],.022,(FINE,'#c8a468'),10);m.pop()
    [m.box(.95+e[0],.03,-.95+e[1],.95+e[2],.16,-.95+e[3],(PLANK,'#a8865a'),.003,.4) for e in((-.12,-.12,.12,-.105),(-.12,.105,.12,.12),(-.12,-.105,-.105,.105),(.105,-.105,.12,.105))];m.lathe([(.145,.10),(.09,.15),(0,.18)],R_,16,.95,.03,-.95);Mk.ki(m,-1.7,1.1,.04,None,.8);m.lathe([(.20,0),(.12,.05),(0,.075)],R_,16,-1.7,.055,1.1);Go.basket(m,-2.1,-.6,.28,.20,.02,R_);osack(m,2.2,1.3,.25,.42,R_);osack(m,-2.15,.35,.24,.40,R_);bales(m,-3.0,-2.7,.0,6,2,3);bales(m,3.6,-1.4,.0,2,3,3)
    m.push(-2.3,.0,2.1,.5);m.tube([[0,.04,0],[0,.08,1.3]],.014,(FINE,'#c0a070'),6);m.pop();m.solid(-1.3,-.7,.7,1.0,-1,.4)
    bits(m,'grain',(HANJI,'#e8dcb8'),90,lambda r:(r.uniform(-2.3,2.3),.035,r.uniform(-1.4,1.6)),.012);return m
# ---- the interpreters' office
def cls(lod): # schoolroom of the four tongues: Chinese, Mongolian, Japanese, Manchu, a table for each with the reader open on its stand
    def g(m,X,Z,b):
        y=b+.006;k=b+.013
        for i,key in enumerate(('bk:zh','bk:mo','bk:jp','bk:ma')):
            x=[X[1]+1.0,X[2]+.45,X[3]+.0+.55,X[4]+.3][i];x=X[1]+.9+i*(X[6]-X[1]-1.8)/3;table(m,x,-.9,y,1.05,.58,.32,'#6a3420');mats(m,[(x,-1.65),(x-.45,.05),(x+.45,.05)],y)
            m.push(x,y+.325,-.72,0,-.95);m.box(-.24,0,-.012,.24,.30,.0,(FINE,'#5a3018'),.004,.4);pg=.012;m.push(0,.155,pg);pict(m,key,.45,.27);m.pop();m.pop();m.box(x+.30,y+.32,-1.05,x+.44,y+.335,-.95,(STONE,'#2a2826'),.004,.2);[m.tube([[x-.42,y+.335,-1.05+.03*j],[x-.22,y+.335,-1.03+.03*j]],.005,(FINE,'#b08a50'),5) for j in(0,1)]
        for i in range(4):Hs.book(m,X[1]+.9+i*(X[6]-X[1]-1.8)/3-.36,y+.32,-.72,.1,3)
        bookrack(m,X[1]+1.3,Z[0]+.34,y,0,1.7,1.7,5);bookrack(m,X[3]+.4,Z[0]+.34,y,0,1.7,1.7,5);bookrack(m,X[5]+1.0,Z[0]+.34,y,0,1.7,1.7,5);[scroll(m,x,b+2.15,Z[0]+.12,q,.52,1.1) for x,q in((X[2]+1.15,'p:bamb'),(X[4]+1.25,'p:cran'))]
        q=(X[0]+X[1])/2;sdesk(m,q,-.6,k);mats(m,[(q,.2)],k);bookrack(m,q,Z[0]+.34,k,0,1.6,1.6);q=(X[6]+X[7])/2;sdesk(m,q,-.6,k);mats(m,[(q,.2)],k);chest_(m,q+.4,Z[0]+.5,k,'#1e2c4a',.6,.46);Hs.lampstand(m,q-.8,-1.6,k)
    return hal(lod,2112,7,18.0,1,1,g,d=(-2.5,1.5,2.7),t=.50,b=.95)
# ---- boards, ground, build
bp5=lambda key:lambda l:nb3(l,key)
KIND=dict(sgd=sgd,jjd=jjd,msr=msr,syc=syc,gcj=gcj,bowm=bowm,arrm=arrm,fdy=fdy,gunyd=gunyd,rui=rui,myd=myd,cls=cls,
 bn=bp5('s:南別宮'),bg=bp5('s:軍器寺'),bs=bp5('s:宣惠廳'),bh=bp5('s:訓局新營'),bm=nam_('s:明禮宮'),bt=nam_('s:太平館'),bi=nam_('s:司譯院'),bw=nam_('s:西學'),bu=nam_('s:右捕盜廳'),bo=nam_('s:奉常寺'),
 ym=Db.gnd(2120,[(-47.2,-49.2,47.2,49.2)],[]),yn=Db.gnd(2121,[(-54.4,-46.4,54.4,46.4)],[]),yg=Db.gnd(2122,[(-43.2,-45.2,43.2,45.2)],[]),yt=Db.gnd(2123,[(-29.2,-27.2,29.2,27.2)],[]),ys=Db.gnd(2124,[(-61.4,-29.4,61.2,29.2)],[]),
 yi=Db.gnd(2125,[(-30.4,-29.4,30.2,29.2)],[]),yh=Db.gnd(2126,[(-36.4,-37.4,36.2,37.2)],[]),yw=Db.gnd(2127,[(-20.4,-17.4,20.2,17.2)],[]),yu=Db.gnd(2128,[(-25.4,-24.4,25.2,24.2)],[]),yo=Db.gnd(2129,[(-30.4,-26.4,30.2,26.2)],[]))
OWN=set(KIND);GR_={'ym','yn','yg','yt','ys','yi','yh','yw','yu','yo'}
RAW=GR_|{'rui','myd','gunyd'};DULL={'msr','syc','gcj','bn','bg','bs','bh','bm','bt','bi','bw','bu','bo'};SHR=set()
KEEP=Nm.KEEP+('horn','abun','feath','shot','tilep','tuft')
def build(kind='sgd',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,{'bowm','arrm','fdy'},KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
