# Changuigung, the house in which King Yeongjo lived as a prince, as in early summer 1800. build(kind, lod). Front of every model is +z.
# Recorded: the plan of the whole house with the names and the bays of its halls (a palace drawing, read after Hong and Kim 2022); the main house Hamiljae: nine bays, a hall of six kan in the middle, a heated room of four kan in the east, a boarded hall of four in the west, one more room of four kan on an arm to the front, verandas before and behind;
# the hall Jangbogak with ridge ornaments, awning and reed blinds, in which the king's portrait was kept from 1789; the shrine of Prince Uiso, three bays by two; that the mats and seats of Yangseongheon were left as they had been.
# Guessed: all heights, doors and windows, colours, the furniture of every room. Bays follow the scale of the drawing (2.4 m), which is a little less than the measures of the main house after it was moved in 1866.
from seobu import *
import seobu as Se,bukchon as Bk,namchon as Nc,huwon as Hw,dongnam as Dn,goods as Go,rides as Rd
def wall_(m,X,z,b,hc,k=.42,skip=()): # lime over the doors inside the veranda
    if not m.lod:[m.box(X[i]+.12,b+hc-k,z-.08,X[i+1]-.12,b+hc+k-.02,z+.08,(LIME,'#e9e0cc'),.004,.9) for i in range(len(X)-1) if i not in skip]
def hmj(lod): # Hamiljae, the main house of the inner quarters, on a bent plan
    m=Mesh(2601,lod);rg=m.rg;t=.62;b=1.20;hc=2.95;w=np.full(9,2.46);w[5]=2.76;X=np.r_[0,np.cumsum(w)];X=X-X[-1]/2;Z=np.array([-4.0,-2.55,2.55,4.0]);T=(X[0]-.95,X[-1]+.95,-5.0,4.9,t);D=X[2]-X[0];L=5.6;z0=4.0;cx=X[1]
    tier(m,*T,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.9);base(m,X[0]-.8,X[2]+.8,4.8,z0+L+.8,.44,rg)
    for x,s,z,a in((X[5]+1.38,3.2,T[3],0),(X[8],1.5,T[3],0),(X[5]+1.38,2.2,-T[2],PI)):
        m.push(0,0,0,a);x_=x if not a else -x;m.push(x_,0,z);stairs(m,s,t,0,rg);m.pop();o=4.18;m.box(x_-.8,t-.05,o,x_+.8,t+.30,o+.44,(GRAN,'#dcd4c8'),.03,.6);m.pop()
        zz=(o,o+.44) if not a else(-o-.44,-o);m.floor(x-.8,zz[0]-.3,x+.8,zz[1]+.3,t+.30)
    def f(s,i):
        if s=='F':return V_ if i<2 else None
        if s=='B':return None if i>=2 else V_
        return None if i in((0,2) if s=='R' else(0,)) else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;zb=Z[1];c=X[8]
        # the hall: a screen and a seat nobody uses, boxes and presents of the house
        h=(X[5]+X[6])/2;Na.pscreen(m,h,zb+.45,y,['peo%d'%(i%4) for i in range(8)],.52,1.85);m.box(h-1.5,y,zb+.9,h+1.5,y+.012,zb+2.6,(MAT,'#d6c48a'),.003,.7);Na.seat(m,h,zb+1.5,y+.012,0,'#8c2c34','#d8b04a',1.8,.95);table(m,h,.45,y,1.2,.55,.34,LACR_);m.push(h,y+.34,.45);cens(m,.26);m.pop();[Na.candle(m,h+s*1.5,zb+1.2,y,1.15) for s in(1,-1)]
        for i,q in enumerate((X[4]+.7,X[4]+1.5,X[7]-1.5,X[7]-.7)):chest_(m,q,zb+.55,y,['#8a2418','#1e2c4a'][i%2],.64,.52)
        mats(m,[(X[4]+1.1,.4),(X[4]+1.1,1.5),(X[7]-1.1,.4),(X[7]-1.1,1.5)],y)
        # heated room of four kan in the east
        Na.pscreen(m,c,zb+.42,k,['peo0','peo1','peo2','peo3','peo0','peo1'],.48,1.5);Na.seat(m,c,zb+1.25,k,0,'#a8343c','#d8b85a',1.6,.85);q=Bk.zelkova(m,X[9]-.42,-.9,k,-PI/2,1.6,1.25);Hs.quilt(m,X[9]-.42,k+q,-.9,-PI/2,['#a8343c','#3c5c88','#d8b85a','#4f7a5a'],w=.95);Bk.zelkova(m,X[9]-.42,.7,k,-PI/2,1.1,1.1,'#8a4a2a');Na.mirror(m,c-1.5,-1.3,k,.5);Go.brazier(m,c-1.1,.2,k);Hs.lampstand(m,c+1.2,-1.6,k);Hs.soban(m,c+.3,.9,k,.2);mats(m,[(c-.5,1.6),(c+1.1,1.7)],k)
        # boarded hall in the west: rice chests, jars, shelves, low tables
        for i in range(3):Bk.ddj(m,X[2]+.75+i*1.25,zb+.5,y);[Na.jar_(m,X[2]+.55+i*1.25+j*.42,zb+.45,.32,y+.97) for j in range(2)]
        shelfstack(m,X[4]-.5,zb+.5,y,0,6);table(m,X[3],1.3,y,1.7,.7,.36,'#5a3018');[m.lathe([(0,0),(.09,0),(.15,.06),(.16,.15),(.12,.20),(.13,.14),(0,.05)],(GLAZE,'#e6e6de'),18,X[3]-.55+i*.37,y+.36,1.3) for i in range(4)];mats(m,[(X[3]-.5,.3),(X[3]+.7,.3)],y)
        # closed room behind the arm
        [Go.chest(m,X[0]+.8+i*.95,zb+.5,0,b) for i in range(4)];[Bk.zelkova(m,X[0]+.42,q_,k,PI/2,1.0,1.1,'#7a4426') for q_ in(-.7,.5)]
    R=((X[0],X[2],Z[1],Z[2]),(X[7],X[9],Z[1],Z[2]));z1,z2=Z[1],Z[2]
    pav(lod,2601,X,Z,t,b,hc,.17,f,'gab',ov=1.5,boards=[(X[2]+.06,z1+.08,X[7]-.06,z2-.02),(X[2]+.06,z2+.06,X[9]-.08,Z[3]-.08),(X[2]+.06,Z[0]+.08,X[9]-.08,z1-.05)],ceil=False,ground=False,furn=g,m=m,cl=[(x,z) for x in X[1:-1] for z in(z1,z2)],rooms=R,
     inner=tuple(('z',z2,X[i],X[i+1],int(i in(2,8))) for i in(0,1,2,3,7,8))+tuple(('z',z1,X[i],X[i+1],int(i==5)) for i in range(9))+(('x',X[2],z1,z2,0),('x',X[4],z1,z2,1),('x',X[7],z1,z2,1)))
    for i in(4,5,6):
        if not lod:Bk.lifted(m,(X[i]+.14,X[i+1]-.14),(b,b+hc-.42),rg,z=z2,tr=.40,hz=.5,hy=.8)
    wall_(m,X,z2,b,hc,skip=());wall_(m,X,z1,b,hc)
    if not lod:[beamz(m,z1+.1,z2-.1,b+hc-.06,x,.44,.30,'beam') for x in X[3:8]]
    if not lod:[(beamz(m,z2+.1,Z[3]-.1,b+hc-.16,x,.28,.20,'beam2'),beamz(m,Z[0]+.1,z1-.1,b+hc-.16,x,.28,.20,'beam2')) for x in X[3:-1]]
    def aw(m,X,Z,b): # room on the arm: the lady's own room, a writing table by the window to the court
        k=b+.013;Na.pscreen(m,X[0]+1.5,Z[0]+.4,k,['ink0','ink1','ink2','ink3','ink0'],.44,1.4);Na.seat(m,X[0]+1.5,Z[0]+1.1,k,0,'#355a48','#c8a04a',1.5,.8);sdesk(m,X[0]+1.5,-.5,k,PI);bookrack(m,X[2]-.4,-.6,k,-PI/2,1.5,1.6,4);Hs.quilt(m,X[2]-.5,k,1.1,-PI/2,['#4a6480','#d8c9a0','#8a3a44'],w=.9);Hs.lampstand(m,X[0]+.5,.9,k);Bk.sewing(m,X[1]+.3,.8,k);mats(m,[(X[1]-.2,1.2)],k)
    Bk.wing(m,lod,2602,cx,z0,L,D,2,3.9,.44,1.02,2.95,.15,lambda s,i:None if s=='L' else (DO if s=='B' else dict(style='win',kind='sq') if s=='R' else V_),ov=1.15,boards=[],steps=(),furn=aw,rooms=((-L/2,L/2,-D/2,D/2),))
    x=X[2]+.10 # narrow step of boards along the arm, towards the court
    if not lod:m.push((X[2]+.62),0,z0+L/2,PI/2);umaru(m,-L/2+.3,-.46,L/2-.3,.38,1.0,cols=1);m.pop();[m.box(X[2]+.72,.40,z-.10,X[2]+.94,.90,z+.10,(GRAN,GR),.02,.5) for z in(z0+.8,z0+L/2,z0+L-.8)]
    else:m.box(X[2]+.1,.86,z0+.3,X[2]+1.0,1.0,z0+L-.3,(PLANK,'#8a6a48'),0,2)
    m.floor(X[2]+.1,z0+.2,X[2]+1.0,z0+L-.3,1.0);m.box(X[2]+1.04,-.1,z0+L/2-.6,X[2]+1.42,.62,z0+L/2+.6,(GRAN,GR),.03 if not lod else 0,.6);m.floor(X[2]+1.0,z0+L/2-.6,X[2]+1.45,z0+L/2+.6,.62)
    board_(m,'s:咸一齋',.54,b+hc-.02,Z[3]+.36,.20);Na.chim(m,X[8]+.4,-6.5,0,rg) if not lod else m.box(X[8],0,-6.9,X[8]+.8,2.6,-6.1,(LIME,'#a88a78'),0,1);return m
def ysh(lod): # Yangseongheon, two rooms left as the king had lived in them, and the floor of Daecheongheon, where he had read the Great Learning with the prince
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=X[1];Na.pscreen(m,c,Z[0]+.42,k,['ink%d'%(i%4) for i in range(8)],.48,1.55);Na.seat(m,c,Z[0]+1.25,k,0,'#2c4a6a','#c8a04a',1.7,.9);sdesk(m,c,-.45,k,PI);bookrack(m,X[0]+.36,-.9,k,PI/2,1.6,1.65,5);bookrack(m,X[0]+.36,.8,k,PI/2,1.3,1.4,4);Hs.lampstand(m,c+1.3,-1.5,k);Bk.zelkova(m,X[2]-.42,-1.1,k,-PI/2,1.2,1.15);Hs.quilt(m,X[2]-.42,k,.5,-PI/2,['#e4dcc6','#4a6480'],w=.85);mats(m,[(c-.6,.8),(c+.6,.8)],k)
        c=X[3];Na.pscreen(m,c,Z[0]+.42,y,['ink%d'%(i%4) for i in range(6)],.48,1.55);m.box(c-1.2,y,Z[0]+.85,c+1.2,y+.012,Z[0]+2.1,(MAT,'#d6c48a'),.003,.7);Na.seat(m,c,Z[0]+1.35,y+.012,0,'#8c2c2c','#c8a24a',1.7,.9);sdesk(m,c,-.25,y,PI);[Na.candle(m,c+s*1.35,Z[0]+1.3,y,1.1) for s in(1,-1)];mats(m,[(c-.9,.7),(c,.9),(c+.9,.7)],y)
    m=hal(lod,2603,4,10.0,2,0,g,d=(-2.65,1.45,2.65),t=.60,b=1.12,roof='hip',ov=1.3,hr=2.5,figs=0,big=.7)
    board_(m,'s:養性軒',.48,1.12+2.68,2.65+.34,.20);m.push(2.5,0,0);board_(m,'s:臺淸軒',.46,1.12+2.68,2.65+.34,.20);m.pop();return m
def link(lod): # Yeongmodang: one room deep, between the men's house and the inner quarters
    X=np.linspace(-3.6,3.6,4)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=X[1];Na.pscreen(m,c,Z[0]+.36,k,['ink%d'%(i%4) for i in range(6)],.44,1.3);Na.seat(m,c,Z[0]+1.05,k,0,'#4a3a5a','#c8a04a',1.4,.75);Hs.lampstand(m,X[0]+.5,-.9,k);bookrack(m,X[2]-.36,-.3,k,-PI/2,1.2,1.4,4);mats(m,[(c,.9)],k);table(m,X[2]+1.0,Z[0]+.5,y,1.1,.5,.7,LACR_);m.push(X[2]+1.0,y+.70,Z[0]+.5);cens(m,.24);m.pop()
    m=pav(lod,2604,X,[-1.7,1.7],.46,.92,2.60,.14,lambda s,i:(DO if i<2 else None) if s=='F' else (W_ if i else V_) if s=='B' else V_,'gab',ov=1.0,steps=(('F',X[2]+1.2,1.9),),ceil=False,furn=g,boards=[(X[2]+.06,-1.62,X[3]-.08,1.62)],rooms=((X[0],X[2],-1.7,1.7),),inner=(('x',X[2],-1.7,1.7,1),))
    m.push(1.2,0,0);board_(m,'s:永慕堂',.44,.92+2.52,1.7+.34,.20);m.pop();return m
def jbk(lod): # Jangbogak: a closed room of five bays behind an open veranda; the king's portrait on a railed platform behind its blind, the prince's yearbook and the king's household papers in locked cases
    X=bay(5,12.2,1.12);Z=np.array([-3.15,1.75,3.15]);t=.78;b=1.02;hc=3.25
    def g(m,X,Z,b):
        y=b+.006;o=Nc.ZY_;Nc.ZY_=Z
        try:Nc.seat5(m,0,y)
        finally:Nc.ZY_=o
        for s in(1,-1):
            J.cab(m,s*(X[5]-.75),Z[0]+1.1,y,1.3,1.9,.75,'#5a1a12');J.cab(m,s*(X[5]-.75),Z[0]+2.9,y,1.3,1.9,.75,'#5a1a12') if 0 else None
            [chest_(m,s*(X[4]+.1-j*.9),Z[0]+.65,y,'#1e2c4a' if (j+(s>0))%2 else '#8a2418',.62,.52) for j in range(2)];table(m,s*(X[4]-.1),Z[0]+2.2,y,1.1,.55,.62,LACR_);[m.box(s*(X[4]-.1)-.34+.36*i,y+.62,Z[0]+2.05,s*(X[4]-.1)-.06+.36*i,y+.70,Z[0]+2.42,(CLOTH,['#2c4a7a','#8a2a30'][i]),.01,.4) for i in range(2)]
        m.box(-2.2,y,Z[0]+2.9,2.2,y+.012,Z[1]-.3,(MAT,'#d6c48a'),.003,.7)
    inn=tuple(('z',Z[1],X[i],X[i+1],int(i in(1,2,3))) for i in range(5))
    m=pav(lod,2605,X,Z,t,b,hc,.17,lambda s,i:None if s=='F' else W_ if s=='B' and i in(1,3) else None if (s=='R' and i==0 or s=='L' and i==1) else V_,'hip',out=1.0,ov=1.45,hr=2.7,figs=0,big=.9,steps=(('F',0,2.8),),furn=g,boards=[(X[0]+.08,Z[1]+.06,X[5]-.08,Z[2]-.08),(X[0]+.08,Z[0]+.08,X[5]-.08,Z[1]-.06)],cl=[(x,Z[1]) for x in X[1:-1]],inner=inn)
    wall_(m,X,Z[1],b,hc)
    for i in(0,4):reed(m,X[i]+.22,X[i+1]-.22,b+.9,b+hc-.5,Z[2]+.02) # reed blinds, let down at the ends
    for i in(1,3):
        y=b+hc-.56;m.tube([[X[i]+.25,y,Z[2]+.02],[X[i+1]-.25,y,Z[2]+.02]],.10,(MAT,'#b89a5c'),12);[m.tube([[q,y+.2,Z[2]-.02],[q,y-.12,Z[2]-.02],[q,y-.12,Z[2]+.13],[q,y+.2,Z[2]+.13]],.008,(CLOTH,'#4a3a2a'),5) for q in(X[i]+.6,X[i+1]-.6)]
    n=12;u=np.linspace(0,1,n);P=np.array([[(x,b+2.72-.62*v-.16*math.sin(v*PI)*(1+.3*math.sin(x*2.1)),Z[2]+.75+2.5*v) for v in np.linspace(0,1,7)] for x in np.linspace(-3.4,3.4,n)]);U=np.array([[(x*4,v*1.6) for v in np.linspace(0,1,7)] for x in u]);m.grid(P,U,(CLOTH,'#d8cfb4'),flip=True);m.grid(P-[0,.006,0],U,(CLOTH,'#d8cfb4')) # awning of hemp cloth before the steps
    for s in(1,-1):m.tube([[s*3.4,-.2,Z[2]+3.25],[s*3.4,b+2.16,Z[2]+3.25]],.035,(PLANK,'#8a6a48'),8);m.tube([[s*3.4,b+2.12,Z[2]+3.25],[s*3.9,.0,Z[2]+4.3]],.008,(MAT,'#b8a070'),5);m.solid(s*3.4-.06,Z[2]+3.19,s*3.4+.06,Z[2]+3.31,-1,2)
    m.tube([[-3.45,b+2.11,Z[2]+3.25],[3.45,b+2.11,Z[2]+3.25]],.022,(PLANK,'#8a6a48'),7);board_(m,'s:藏譜閣',.56,b+hc-.02,Z[2]+.38,.20);return m
def shrine(lod,seed,sign,used): # three bays by two, the front bay open; the tablet of the prince in the western one, the eastern one emptied
    X=bay(3,8.2,1.14);Z=np.array([-2.8,.40,2.8]);t=.74;b=.92;hc=3.0
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[1];y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[2]-.1,b+.004)
        for i in range(3):fill(m,(X[i]+.17,X[i+1]-.17),(b,b+2.35),'plank',rg,z=zf,open_=1 if used or i==1 else 0);beamx(m,X[i]+.12,X[i+1]-.12,b+2.62,zf,.30,.22,'beam');m.box(X[i]+.12,b+2.62,zf-.05,X[i+1]-.12,b+hc+.3,zf+.05,(LIME,'#efe8d6'),.003,.8)
        for x in X[1:-1]:beamz(m,zf+.15,Z[2]-.1,b+hc-.10,x,.34,.24,'beam2')
        m.box(X[0]+.4,y,Z[0]+.3,X[3]-.4,y+.012,zf-.4,(MAT,'#d2c084'),.003,.7);y+=.013;m.push(0,y,Z[0]+.72);m.box(-.95,0,-.46,.95,.30,.46,RL,.015,.6);m.pop()
        if used:
            tcase(m,0,Z[0]+.70,y+.30,.56,.9);table(m,0,Z[0]+1.85,y,1.7,.70,.80,LACB_);table(m,0,Z[0]+2.60,y,.68,.40,.50,LACR_);m.push(0,y+.50,Z[0]+2.60);cens(m,.26);m.pop();[Na.candle(m,s*1.2,Z[0]+1.8,y,1.2) for s in(1,-1)]
            if not lod:J.vessels(m,-.75,.75,Z[0]+1.55,Z[0]+2.15,y+.80)
            for s in(1,-1):J.cab(m,s*3.1,Z[0]+.6,y,1.3,1.75,.7,'#5a1a12')
        else:
            m.box(-.62,y+.30,Z[0]+.42,.62,y+.72,Z[0]+1.02,RL,.02,.6);m.box(-.68,y+.72,Z[0]+.36,.68,y+.76,Z[0]+1.08,(CLOTH,'#b8963c'),.02,.5);table(m,2.9,Z[0]+.7,y,1.6,.7,.80,LACB_);table(m,-2.9,Z[0]+.7,y,1.6,.7,.80,LACB_);J.cab(m,3.1,zf-.9,y,1.1,1.6,.6,'#5a1a12') if 0 else None
            [m.box(-3.5+i*.13,y,zf-.75,-3.42+i*.13,y+1.6,zf-.25,(PLANK,'#6a3420'),.006,.5) for i in range(4)];m.solid(-3.6,zf-.8,-2.95,zf-.2,-1,2)
    m=pav(lod,seed,X,Z,t,b,hc,.165,lambda s,i:None if s=='F' or(s=='R' and i==0 or s=='L' and i==1) else V_,'gab',out=.9,ov=1.35,boards=[],steps=(('F',-X[2]-.2,1.5),('F',X[2]+.2,1.5)),ceil=False,furn=g,cl=[(x,Z[1]) for x in X[1:-1]])
    if sign:board_(m,sign,.52,b+hc-.02,Z[2]+.34,.20)
    return m
def yan(lod): # Ianheon, a cell of one bay to which the tablet was carried during repairs
    return pav(lod,2608,[-1.35,1.35],[-1.35,1.35],.40,.44,2.5,.14,lambda s,i:dict(style='plank',open_=0) if s=='F' else V_,'gab',out=.6,ov=.95,boards=[],steps=(('F',0,1.4),),ceil=False)
def ihj(lod): # Ilhanjae, where guests were received, and the wing Iyuheon, both round a small garden
    m=Mesh(2609,lod);rg=m.rg;t=.42;b=.90;hc=2.65;X=np.linspace(-5.4,5.4,5);Z=np.array([-1.7,1.7]);D=3.0;L=6.6;z0=1.8;cx=X[0]+D/2
    tier(m,-6.1,6.1,-2.5,2.5,t,0,rg,cap=.2);slabs(m,-5.8,-2.2,5.8,2.2,t,rg,.8);base(m,X[0]-.7,X[0]+D+.7,2.4,z0+L+.7,.34,rg)
    for x,s,a in((1.35,2.0,0),(-1.35,2.0,PI)):m.push(0,0,0,a);m.push(x,0,2.5);stairs(m,s,t,0,rg);m.pop();m.box(x-.6,t-.05,1.9,x+.6,t+.24,2.3,(GRAN,'#dcd4c8'),.03,.6);m.pop();z=2.1 if not a else -2.1;m.floor((x if not a else -x)-.6,z-.3,(x if not a else -x)+.6,z+.3,t+.24)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=X[3]+1.35;Na.pscreen(m,X[4]-.4,0,k,['ink%d'%(i%4) for i in range(5)],.44,1.35,-PI/2);Na.seat(m,X[4]-1.15,0,k,-PI/2,'#355a48','#c8a04a',1.4,.75);sdesk(m,X[3]+.65,0,k,PI/2);mats(m,[(X[1]+1.0,-.4),(X[1]+2.2,.4),(X[2]+1.2,-.5),(X[2]+1.9,.6)],y);table(m,X[2]+.1,0,y,.9,.5,.30,'#5a3018');Se.tea(m,X[2]+.1,0,y+.30);Bk.zelkova(m,X[0]+.42,-.6,k,PI/2,1.0,1.0);Hs.lampstand(m,X[1]-.4,-1.1,k)
    pav(lod,2609,X,Z,t,b,hc,.14,lambda s,i:(V_ if i==0 else 'lift' if i in(1,2) else DO) if s=='F' else ('lift' if i in(1,2) else V_ if i==3 else W_) if s=='B' else V_,'gab',ov=1.1,boards=[(X[1]+.06,-1.62,X[3]-.06,1.62)],ceil=False,ground=False,m=m,furn=g,rooms=((X[0],X[1],-1.7,1.7),(X[3],X[4],-1.7,1.7)),inner=(('x',X[1],-1.7,1.7,0),('x',X[3],-1.7,1.7,1)))
    def h(m,X,Z,b):
        k=b+.013;bookrack(m,X[1]+1.1,Z[0]+.34,k,0,1.7,1.6,5);bookrack(m,X[2]+1.0,Z[0]+.34,k,0,1.5,1.5,5);sdesk(m,X[1]+1.1,-.1,k,0);mats(m,[(X[1]+1.1,-.75),(X[2]+.9,.5)],k);Hs.lampstand(m,X[3]-.45,.6,k);Hs.quilt(m,X[3]-.5,k,-.5,-PI/2,['#8a8a80','#c8b890'],w=.8)
    Bk.wing(m,lod,2610,cx,z0,L,D,3,2.4,.34,.84,2.60,.13,lambda s,i:None if s=='L' else (DO if s=='B' and i else dict(style='win',kind='sq') if s=='R' else W_ if s=='F' and i==1 else V_),ov=.95,boards=[(-L/2+.08,-D/2+.08,-L/6-.06,D/2-.08)],steps=(),furn=h,rooms=((-L/6,L/2,-D/2,D/2),),inner=(('x',-L/6,-D/2,D/2,0),))
    board_(m,'s:日閑齋',.44,b+hc-.06,1.7+.34,.20)
    m.push(0,0,0,PI);board_(m,'s:日閑齋',.44,b+hc-.06,1.7+.34,.20);m.pop();m.push(X[0]+D,0,z0+L*.66,PI/2);board_(m,'s:二酉軒',.40,.84+2.54,.32,.20);m.pop();return m
def iaw(lod): # Ianwa beside the pond: a heated room and a raised floor with a railing
    X=[-2.5,.1,2.5]
    def g(m,X,Z,b):k=b+.013;sdesk(m,X[0]+1.2,-.3,k,PI);bookrack(m,X[0]+.34,-.1,k,PI/2,1.2,1.3,4);mats(m,[(X[0]+1.2,-.9)],k);Hs.lampstand(m,X[1]-.4,-.9,k);mats(m,[(X[1]+.8,-.3),(X[1]+1.6,.5)],b+.006);Bk.baduk(m,X[1]+1.2,.1,b+.006,.4)
    return pav(lod,2611,X,[-1.45,1.45],.34,.86,2.5,.12,lambda s,i:(DO if i==0 else 'rail' if s=='B' else None) if s in'FB' else ('rail' if s=='R' else W_),'hip',out=.6,ov=1.0,hr=1.5,figs=0,big=.5,lift=.36,steps=(('F',1.2,1.5),),ceil=False,furn=g,boards=[(X[1]+.06,-1.38,X[2]-.07,1.38)],rooms=((X[0],X[1],-1.45,1.45),),inner=(('x',X[1],-1.45,1.45,1),))
def smd(lod): # rooms of the inner quarters, four bays: two rooms for the women of the house, a floor, a store
    X=np.linspace(-4.8,4.8,5)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,X[0]+1.2,Z[0]+.4,k,['peo0','peo1','peo2','peo3'],.46,1.3);Na.seat(m,X[0]+1.2,Z[0]+1.1,k,0,'#7a3a54','#d8b04a',1.3,.75);Bk.embro(m,X[0]+1.2,.5,k);Hs.lampstand(m,X[0]+.4,-.6,k);q=Bk.zelkova(m,X[1]+.9,Z[0]+.36,k,0,1.2,1.1);Hs.quilt(m,X[1]+.9,k+q,Z[0]+.36,0,['#a8343c','#3c5c88','#d8b85a'],w=.85);Bk.sewing(m,X[1]+1.3,.2,k);mats(m,[(X[1]+.8,.4),(X[1]+1.7,.9)],k);Go.brazier(m,X[1]+1.9,-.6,k)
        Bk.ddj(m,X[2]+.7,Z[0]+.5,y);shelfstack(m,X[2]+1.75,Z[0]+.45,y,0,5);Bk.loom(m,X[2]+1.3,.3,y,PI/2) if 1 else None;[Go.chest(m,X[3]+.5+i*.75,Z[0]+.5,0,b) for i in range(2)];[Na.jar_(m,X[3]+.5+i*.5,Z[0]+1.5,.45,b) for i in range(3)]
    return Yu.rng(lod,2612,lambda s,i:(DO if i<2 else None if i==2 else OP) if s=='F' else (W_ if i in(0,1) else V_) if s=='B' else V_,g,rooms=((X[0],X[2],-2.1,2.1),),inner=(('x',X[1],-2.1,2.1,1),('x',X[2],-2.1,2.1,0),('x',X[3],-2.1,2.1,0)),n=4,maru=(0,1),steps=((2,1.6),(3,1.2)))
def gard(lod): # room of the shrine's keepers, three bays: two heated rooms and a store for the vessels
    X=np.linspace(-3.6,3.6,4)
    def g(m,X,Z,b):
        k=b+.013;sdesk(m,X[0]+1.2,-.6,k,PI);mats(m,[(X[0]+1.2,.2),(X[1]+1.1,.3)],k);Hs.quilt(m,X[1]+.6,k,Z[0]+.45,0,['#8a8a80','#c8b890'],w=.8);Hs.lampstand(m,X[0]+.4,-1.2,k);[m.tube([[X[1]+1.5+i*.22,k+1.4,Z[0]+.16],[X[1]+1.5+i*.22,k+.5,Z[0]+.20]],[.02,.13],(CLOTH,['#3a5a78','#e4dcc6'][i%2]),8) for i in range(3)]
        for j in range(3):m.box(X[2]+.2,b+.3+j*.55,Z[0]+.2,X[3]-.2,b+.34+j*.55,Z[0]+.72,(PLANK,'#8a5a3a'),.006,.6,ax=0);[m.lathe([(0,0),(.07,0),(.10,.05),(.11,.12),(.10,.12),(.06,.04),(0,.03)],(BRONZE,'#b89a5a') if j<2 else (GLAZE,'#e6e6de'),14,X[2]+.42+i*.3,b+.34+j*.55,Z[0]+.46) for i in range(6)]
        [m.box(x-.03,b,Z[0]+.2,x+.03,b+1.7,Z[0]+.72,(PLANK,'#8a5a3a'),.006,.6) for x in(X[2]+.2,X[3]-.2)]
    return Yu.rng(lod,2613,lambda s,i:(DO if i<2 else OP) if s=='F' else V_,g,rooms=((X[0],X[2],-2.1,2.1),),inner=(('x',X[1],-2.1,2.1,1),('x',X[2],-2.1,2.1,0)),back=(1,2),maru=(0,1),steps=((2,1.3),))
def pnd(lod): # square pond with a raised edge of cut stone, lotus in the water
    m=Mesh(2614,lod);rg=m.rg;w,d=1.9,2.5;c=(GRAN,'#cdc4b6')
    for q in((-w-.34,-d-.34,w+.34,-d),(-w-.34,d,w+.34,d+.34),(-w-.34,-d,-w,d),(w,-d,w+.34,d)):
        n=max(1,round(max(q[2]-q[0],q[3]-q[1])/1.25));ax=0 if q[2]-q[0]>q[3]-q[1] else 2
        for i in range(n):
            a=list(q);l=(q[2+ax//2]-q[ax//2])/n;a[ax//2]=q[ax//2]+l*i+.006;a[2+ax//2]=q[ax//2]+l*(i+1)-.006;h=.40+rg.uniform(-.012,.012);m.box(a[0],-.4,a[1],a[2],h,a[3],c,.03 if not lod else 0,.7,ax=ax)
        m.floor(*q,.40)
    m.quad([-w,.20,d],[w,.20,d],[w,.20,-d],[-w,.20,-d],(GLAZE,'#1a2a24'),seg=1.0 if not lod else 4);m.solid(-w,-d,w,d,-1,1.3)
    if not lod:Hu.lotus_(m,[(rg.uniform(-w+.3,w-.3),.205,rg.uniform(-d+.3,d-.3)) for _ in range(20)],.16,.30);Hu.oddstone_(m) if 0 else None;rowof(m,proto(Hu.tuft,'tuft'),[(s*(w+.5),0,rg.uniform(-d,d)) for s in(1,-1) for _ in range(7)],(.7,1.2))
    return m
def gmx(lod): # sedan chairs that wait near the gate: two closed ones and an open litter, set down on their rests
    m=Mesh(2617,lod)
    if lod:[m.box(x-.36,.05,-.55,x+.36,1.32 if i<2 else .5,.55,(GLAZE,'#2a1d18'),0,1) for i,x in enumerate((-1.75,0,1.75))]
    else:
        for f,x,z,q in((lambda u:Rd.gama(u),-1.75,0,.415),(lambda u:Rd.gama(u,'#4a2018'),0,.25,.415),(lambda u:Rd.pyeong(u),1.75,-.1,.64)):m.push(x,-q,z,0);f(m);m.pop()
    m.solid(-2.2,-.9,2.2,.9,-1,1.3);return m
def vsl(lod): # brass vessels of the rites, scoured and turned over to dry on two benches; a tub of water, baskets of greens
    m=Mesh(2618,lod);rg=m.rg
    for x0,z in((-1.75,-.35),(.25,-.30)):
        m.box(x0,.42,z-.28,x0+1.55,.47,z+.28,(PLANK,'#a98560'),.008 if not lod else 0,.6,ax=0);[m.box(x0+q,0,z+s*.20-.03,x0+q+.07,.42,z+s*.20+.03,(PLANK,'#8a6a48'),.006 if not lod else 0,.6) for q in(.1,1.38) for s in(1,-1)]
        if lod:continue
        up=proto(lambda q:q.lathe([(.092,0),(.095,.012),(.088,.045),(.060,.075),(.045,.080),(.047,.098),(0,.098)],(GLAZE,'#c9963a'),20),'cubw')
        rowof(m,up,[(x0+.14+i*.21+rg.uniform(-.012,.012),.47,z-.15+j*.28) for i in range(7) for j in range(2) if (i*5+j*3)%9],(.82,1.12))
    Dn.tub(m,-.35,.85,0,.44,.40,(GLAZE,'#3c4a48'),.72);Dn.tub(m,.72,.98,0,.27,.26,(GLAZE,'#3c4a48'),.6)
    if not lod:
        Go.basket(m,-1.45,.78,.30,.17,0,(MAT,'#6f8a3a'));Go.basket(m,1.55,.72,.26,.15,0,(MAT,'#e6e0d0'));m.box(-2.0,.0,.36,-.95,.012,1.30,(MAT,'#c8b078'),.003,.7)
    m.solid(-1.8,-.7,1.8,0,-1,.5);m.solid(-.8,.4,1.0,1.3,-1,.42);return m
def nbd(key,y,z,h=.44):
    def f(lod):m=Mesh(2615,lod);board_(m,key,h,y,z,.20);return m
    return f
KIND=dict(hmj=hmj,ysh=ysh,ymd=link,jbk=jbk,usm=lambda l:shrine(l,2606,'s:懿昭廟',True),esh=lambda l:shrine(l,2607,None,False),yan=yan,ihj=ihj,iaw=iaw,smd=smd,skp=gard,pnd=pnd,gmx=gmx,vsl=vsl,
 gsm=lambda l:J.gt(l,2616,6.6,3.0,.36,2.75,(0,1,2),1.2,r=.15),nbg=nam_('s:彰義宮'),nsd=nbd('s:四美堂',3.02,2.42),ngs=nbd('s:玖思齋',3.02,2.42),nyd=nbd('s:六德齋',3.02,2.42),nps=nbd('s:八祥檻',3.02,2.42),nso=nbd('s:三吾軒',3.02,2.42),ncs=nbd('s:七相樓',4.55,2.72,.46))
OWN=set(KIND)
RAW={'pnd','gmx','vsl'};DULL={'nbg'};SHR={'usm','esh','yan','gsm','jbk'}
KEEP=Se.KEEP+('blrib',)
def build(kind='hmj',lod=0): # paint and wear as in dongbu.py: shrines and the portrait hall painted, the house of bare wood
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,{'smd','skp'},KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
