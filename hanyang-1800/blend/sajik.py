# Sajikdan, the altars of Soil and Grain, with the houses of its office, as in early summer 1800. build(kind, lod). Front of every model is +z.
from seonggyun import *
import seonggyun as Sg,yukjo as Yu,jongmyo as J,gyeongbok as Gb,goods as Go
from yukjo import frack,sacks,files
from nae import nangan
RW=(PAINT,RED)
# ---- the altars: 7.65 m square, one metre high, three steps on every side; earth of five colours on top
EC=dict(e='#7389a3',s='#b46a4e',w='#fbf5ea',n='#57545a',c='#d8b670')
def soil5(m,h,I=3.52,c=1.30): # coloured earth: blue east, red south, white west, black north, yellow in the middle, worn together at the joins
    rg=m.rg;n=57 if not m.lod else 15;t=np.linspace(-I,I,n);X,Z=np.meshgrid(t,t,indexing='ij');jx=.10*np.sin(Z*2.3+X*.7)+.05*np.sin(Z*5.1);jz=.10*np.sin(X*2.1-Z*.6+1)+.05*np.sin(X*4.7);x=X+jx;z=Z+jz;H=h-.030+.012*np.sin(X*1.7+Z*1.1)+.010*np.sin(X*3.1-Z*2.3)+rg.normal(0,.003,X.shape)
    f=lambda k:np.array(lin(EC[k]));s=lambda v:1/(1+np.exp(np.clip(-v/.07,-40,40)))
    dg=s(np.abs(x)-np.abs(z));W=np.zeros(X.shape+(3,));ew=s(x)[...,None]*f('e')+(1-s(x))[...,None]*f('w');ns=s(z)[...,None]*f('s')+(1-s(z))[...,None]*f('n');W=dg[...,None]*ew+(1-dg)[...,None]*ns;q=s(np.maximum(np.abs(x),np.abs(z))-c)[...,None];W=q*W+(1-q)*f('c');W=W*(1+.10*np.sin(X*6.1+Z*2.7)*np.sin(Z*5.3-X)[...])[...,None];W=W*(.90+.14*rg.random(X.shape))[...,None]*.90+np.array(lin('#b5a284'))*.10
    k0=len(m.c);m.grid(np.stack([X,H,Z],-1),np.stack([X,Z],-1)/2.2,(LIME,'#ffffff'),flip=False);C=np.concatenate([np.asarray(c_) for c_ in m.c[k0:]]);P=np.concatenate([np.asarray(p) for p in m.p[k0:]])
    i=np.clip(np.round((P[:,0]+I)/(2*I)*(n-1)).astype(int),0,n-1);j=np.clip(np.round((P[:,2]+I)/(2*I)*(n-1)).astype(int),0,n-1);k=k0;o=0
    for a in range(k0,len(m.c)):L=len(m.c[a]);q=np.array(m.c[a],float);q[:,:3]*=W[i[o:o+L],j[o:o+L]];m.c[a]=q;o+=L
def alt(lod,post): # post: the upright stone of the altar of Soil, half sunk above its south steps
    m=Mesh(1500+post,lod);rg=m.rg;s=3.825;h=.95;tier(m,-s,s,-s,s,h,0,rg,cap=.22)
    if lod:m.quad([-s,h-.02,s],[s,h-.02,s],[s,h-.02,-s],[-s,h-.02,-s],(GRAN,GR),seg=2)
    soil5(m,h)
    for a in range(4):m.push(0,0,0,a*PI/2);m.push(0,0,s);stairs(m,1.55,h,0,rg,n=4,run=.36);m.pop();m.pop()
    if post:m.lathe([(0,h+.40),(.05,h+.395),(.11,h+.35),(.145,h+.25),(.155,h+.10),(.16,h-.1)],(GRAN,'#c2b8aa'),18 if not lod else 8,0,0,2.72);m.solid(-.16,2.56,.16,2.88,h-.2,h+.4)
    return m
# ---- red gates with arrows, set in the walls
def hsg(lod,seed,X,H,leaf=0,hm=0,r=.115): # X posts, H height of the posts; the bay in the middle may be higher
    m=Mesh(seed,lod);n=len(X)-1;L=[H+(hm if n==3 and i==1 else 0) for i in range(n)]
    for i,x in enumerate(X):
        y=max(L[max(0,i-1)],L[min(n-1,i)]);m.lathe([(0,.42),(r*1.55,.42),(r*1.85,.36),(r*2.0,0),(r*2.0,-.6)],(GRAN,GR),16,x,0,0);m.tube([[x,.36,0],[x,y,0]],[r,r*.84],RW,12,seg=1.);m.solid(x-r*1.9,-r*1.9,x+r*1.9,r*1.9,-1,y)
    for i in range(n):
        a,b=X[i],X[i+1];y=L[i]
        for q in(y-1.02,y-.36):m.box(a-.16,q,-.065,b+.16,q+.12,.065,RW,.010,1.,ax=0)
        k=max(5,int(round((b-a)/.21)))
        for j in range(1,k):x=a+(b-a)*j/k;m.box(x-.022,y-1.20,-.022,x+.022,y+.16,.022,RW,.004,.8);m.poly([(x-.045,y+.16),(x+.045,y+.16),(x,y+.40)],.024,RW,.002)
        m.box(a+r*1.6,-.35,-.19,b-r*1.6,.045,.19,(GRAN,GR),.02,.7,ax=0);m.floor(a,-.6,b,.6,.045)
        if leaf:
            w=(b-a)/2-r*1.3
            for s in(1,-1):
                m.push(a+r*1.2 if s>0 else b-r*1.2,.07,-.02,(PI/2+.12) if s>0 else (PI/2-.12))
                if lod:m.box(0,0,-.03,w,1.72,.03,RW,0,1)
                else:
                    [m.box(q-.045,0,-.032,q+.045,1.72,.032,RW,.006,.7) for q in(.045,w-.045)];[m.box(.05,q,-.028,w-.05,q+.09,.028,RW,.005,.7,ax=0) for q in(.05,.72,1.58)];m.box(.08,.14,-.012,w-.08,.72,.012,RW,.002,.7);[m.box(.09+(w-.18)*(j+.5)/7-.014,.80,-.014,.09+(w-.18)*(j+.5)/7+.014,1.6,.014,RW,.003,.7) for j in range(7)]
                m.pop();x=(a+.12 if s>0 else b-.12);m.solid(x-.06,-w-.05,x+.06,0,-.5,1.8)
    return m
# ---- ways of the altar court
def wst(lod):return stp_(lod,1510,3.0,3.6,19,.42)
def est(lod):return stp_(lod,1511,2.8,1.5,8,.42)
def stp_(lod,seed,w,h,n,run): # stone flight down a bank; top edge at z=0, y=0
    m=Mesh(seed,lod);stairs(m,w,h,-h,m.rg,n=n,run=run);return m
def pwi(lod): # the king's standing place: a square of dark brick with a stone border
    m=Mesh(1512,lod);rg=m.rg;s=1.25;tier(m,-s,s,-s,s,.16,0,rg,cap=.1);paving(m,-s+.24,-s+.24,s-.24,s-.24,.165,.31 if not lod else 1.,'#5e5a58');return m
def yeg(lod): # pit where silk, prayer and offerings were buried after the rite: stone-lined, two metres square, a cover of boards laid aside
    m=Mesh(1513,lod);rg=m.rg;s=1.05
    for a in range(4):
        m.push(0,0,0,a*PI/2);m.box(-s-.30,-.25,s,s,.24,s+.30,(GRAN,GR),.03,.8,ax=0) if lod else st2(m,-s-.30,s,-.25,.24,s+.30,rg,big=True,dep=.30);m.quad([s,-1.35,s],[-s,-1.35,s],[-s,.0,s],[s,.0,s],(GRAN,'#8a8478'),seg=.5);m.pop();
    m.quad([-s,-1.3,s],[s,-1.3,s],[s,-1.3,-s],[-s,-1.3,-s],(EARTH2,'#6d6048'),seg=.5);m.solid(-s-.3,-s-.3,s+.3,s+.3,-2,.35)
    for i in range(7):m.box(2.1+i*.27,.0+.02*(i%2),-1.2,2.35+i*.27,.055+.02*(i%2),1.2,(PLANK,'#9a7a54'),.006,.7,ax=2)
    return m
# ---- tablet house: the four tablets rest here between the rites
def cas(m,x,z,y,w,wide): # lacquer case on a stand with its doors folded back, tablet of chestnut wood inside
    k=(FINE,LACR);d=(FINE,LACB);g=(FINE,'#c8a24e');m.push(x,y,z);m.box(-w/2-.08,0,-.42,w/2+.08,.78,.42,d,.014,.6);m.box(-w/2,.78,-.34,w/2,.86,.34,k,.01);m.box(-w/2,.86,-.34,w/2,1.92,-.30,k,.006);[m.box(s*(w/2-.02)-.02,.86,-.34,s*(w/2-.02)+.02,1.92,.32,k,.005) for s in(1,-1)];m.box(-w/2-.09,1.92,-.42,w/2+.09,2.03,.42,d,.014,.6);m.box(-w/2-.04,2.03,-.36,w/2+.04,2.09,.36,g,.01,.6)
    for s in(1,-1):m.push(s*(w/2-.01),.87,.31,0 if s<0 else PI);m.push(0,0,0,-1.9 if s<0 else 1.9);m.box(0,0,-.015,w/2-.03,1.03,.015,k,.004,.5);m.pop();m.pop()
    m.box(-.20,.86,-.14,.20,.95,.14,d,.01);m.box(-wide/2,.95,-.045,wide/2,1.50,.0,(FINE,'#c9ae84'),.012);m.solid(-w/2-.1,-.44,w/2+.1,.44,-.5,2.);m.pop()
def sns(lod):
    X=bay(3,8.4,1.15)
    def g(m,X,Z,b):
        for x,w,e in((-1.0,1.05,.17),(1.0,1.05,.17),(-3.1,.85,.13),(3.1,.85,.13)):cas(m,x,Z[0]+.75,b,w,e);table(m,x,Z[0]+1.75,b,w,.6,.72,LACR)
        for x in(-1.0,1.0):m.push(x,b+.72,Z[0]+1.75);cens(m,.26);m.pop()
        for s in(1,-1):Na.candle(m,s*2.05,Z[0]+1.7,b,1.15)
        m.box(-.8,b,.2,.8,b+.016,1.3,(MAT,'#c9b478'),.003,.6)
    return pav(lod,1520,X,[-2.6,.9,2.6],.62,.64,2.85,.17,lambda s,i:(PO if i==1 else PL) if s=='F' else V_,'gab',.95,1.3,boards=[],steps=(('F',0,2.4),),ceil=False,furn=g)
# ---- hall of incense: four bays by two (recorded). Incense and prayers lay here, and the king kept his fast here
def ahc(lod):
    X=bay(4,11.2,1.06);Z=[-3.0,0,3.0]
    def f(s,i):return (DO if i==0 else 'lift' if i in(1,2) else D_) if s=='F' else (D_ if i==1 else W_ if i==2 else V_) if s=='B' else (V_ if i else W_)
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;cx=X[2];Na.pscreen(m,cx,Z[0]+.55,y,['mun%d'%(i%4) for i in range(8)],.46,1.7);table(m,cx-1.2,Z[0]+1.35,y,1.5,.6,.74,LACR);m.push(cx-1.2,y+.74,Z[0]+1.35);cens(m,.30);m.pop();table(m,cx+1.2,Z[0]+1.35,y,1.5,.6,.74,LACR)
        for i in range(4):m.box(cx+.62+i*.32,y+.74,Z[0]+1.18,cx+.88+i*.32,y+.80,Z[0]+1.52,(FINE,'#a8302a' if i%2 else '#c8a24e'),.006)
        [Na.candle(m,cx+s*2.25,Z[0]+1.4,y,1.15) for s in(1,-1)];mats(m,[(cx-.9,.9),(cx+.9,.9),(cx-.9,2.1),(cx+.9,2.1)],y)
        Na.seat(m,X[0]+1.35,Z[0]+1.0,k,0,'#5a4a34','#8a7a54',1.6,.85);sdesk(m,X[0]+1.35,Z[0]+1.8,k,PI);Hs.lampstand(m,X[0]+.5,-1.0,k);Hs.quilt(m,X[0]+.75,k,.7,PI/2,['#7a2c34','#d8c8a8','#c8a04a'],w=.9);mats(m,[(X[0]+1.4,1.6)],k)
        J.cab(m,X[4]-1.3,Z[0]+.5,k,1.3,1.6,.6,LACR);J.cab(m,X[4]-.5,-.8,k,1.0,1.3,.55,'#3a1a14') if 0 else None;sdesk(m,X[4]-1.4,-.6,k,0);frack(m,X[4]-.42,1.2,k,1.7,1.7,5,-PI/2);mats(m,[(X[4]-1.5,-1.3),(X[4]-1.6,1.0)],k);Hs.lampstand(m,X[4]-2.2,-.6,k)
    return pav(lod,1521,X,Z,.66,1.04,2.9,.17,f,'gab',1.05,1.4,sign='s:安香廳',sh=.62,signoff=.66,rooms=((X[0],X[1],Z[0],Z[2]),(X[3],X[4],Z[0],Z[2])),inner=tuple(('x',x,Z[i],Z[i+1],int(i==1 and x<0)) for x in(X[1],X[3]) for i in range(2)),boards=[(X[1]+.06,Z[0]+.08,X[3]-.06,Z[2]-.08)],steps=(('F',X[2],2.6),('F',X[0]+1.35,1.5),('B',X[1]+1.4,1.5)),ceil=False,furn=g)
def jce(lod):m=Yu.ncb(lod);return m # rooms of the officers of the rite, east and west of the court
# ---- by the main gate
def bjs(lod): # post of the guard officer
    X=bay(3,7.2);f=lambda s,i:(None if i==1 else DO if i==0 else D_) if s=='F' else (W_ if i==1 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Gb.rack(m,X[1]+1.2,Z[0]+.35,y,0,6);sdesk(m,X[0]+1.2,-.6,k);mats(m,[(X[0]+1.2,.3),(X[2]+1.1,.2)],k);Hs.quilt(m,X[2]+.8,k,Z[0]+.5,0,['#7a8aa0','#c8b890'],w=.8);Hs.lampstand(m,X[0]+.45,-1.2,k);mats(m,[(X[1]+1.2,.6)],y)
    return pav(lod,1522,X,[-1.9,1.9],.40,.74,2.5,.14,f,'gab',.8,1.1,sign='s:部將直所',sh=.42,rooms=((X[0],X[1],-1.9,1.9),(X[2],X[3],-1.9,1.9)),inner=(('x',X[1],-1.9,1.9,0),('x',X[2],-1.9,1.9,0)),boards=[(X[1]+.06,-1.82,X[2]-.06,1.82)],steps=(('F',0,2.0),),ceil=False,furn=g)
def agc(lod): # musicians' hall, four bays as in the drawing of 1783
    X=bay(4,11.6);f=lambda s,i:(None if i<3 else DO) if s=='F' else (W_ if i==1 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;mats(m,[(X[0]+.9+i*1.32,z) for i in range(6) for z in(-1.3,.7)],y);[zither(m,X[0]+1.2+i*1.9,Z[0]+.7,y,.04*i) for i in range(2)];J.drum(m,X[2]+1.6,Z[0]+.7,y,.40,'#3a5a4a');Hs.quilt(m,X[3]+.8,k,Z[0]+.5,0,['#8a8a80','#c8b890'],w=.8);mats(m,[(X[3]+1.4,.5)],k);Hs.lampstand(m,X[3]+.5,.4,k)
        [m.box(X[0]+.5+i*.62,y+1.55,Z[0]+.14,X[0]+.9+i*.62,y+2.0,Z[0]+.20,(CLOTH,'#9c2c26'),.02,.3) for i in range(5)];m.box(X[0]+.3,y+2.0,Z[0]+.12,X[2]-.4,y+2.06,Z[0]+.2,(FINE,'#5a3018'),.004,.8,ax=0)
    return pav(lod,1523,X,[-2.4,2.4],.36,.66,2.6,.15,f,'gab',.85,1.15,sign='s:樂工廳',sh=.44,signoff=.66,rooms=((X[3],X[4],-2.4,2.4),),inner=(('x',X[3],-2.4,2.4,0),),boards=[(X[0]+.08,-2.32,X[3]-.06,2.32)],steps=(('F',X[1]+1.4,2.6),('F',X[3]+1.4,1.4)),ceil=False,furn=g)
def agg(lod): # store of the instruments
    X=np.linspace(-6.0,6.0,5);f=lambda s,i:(PO if i in(1,2) else BA) if s=='F' else V_
    def g(m,X,Z,b):J.bells(m,-4.2,-.7,b,.05);J.bells(m,-1.0,-.8,b,-.04,True);J.drum(m,2.0,-.7,b,.58);J.drum(m,3.7,-.6,b,.42,'#3a5a4a');[zither(m,5.0,-1.2+i*.62,b+.0,PI/2+.05*i) for i in range(1)];table(m,4.9,.9,b,1.6,.6,.7,'#5a3018');[m.tube([[4.4+i*.18,b+.72,.75],[4.4+i*.18,b+.72,1.15]],.022,(FINE,'#b8925a'),7) for i in range(6)]
    return pav(lod,1524,X,[-2.0,2.0],.36,.38,2.5,.14,f,'gab',.8,1.1,sign='s:樂器庫',sh=.42,signoff=.66,boards=[],steps=(('F',0,4.2),),ceil=False,furn=g)
def cjg(lod): # store of the tents that were pitched over the altars in rain or sun
    X=np.linspace(-5.4,5.4,5);f=lambda s,i:(PO if i==1 else PL if i==2 else BA) if s=='F' else V_
    def g(m,X,Z,b):
        rg=m.rg
        def rl(q):q.tube([[-.95,0,0],[.95,0,0]],.17,(CLOTH,'#ffffff'),14,sc=.8);[q.tube(np.c_[np.full(13,u),np.sin(np.linspace(0,2*PI,13))*.178,np.cos(np.linspace(0,2*PI,13))*.178],.010,(MAT,'#8a6a42'),4,cap=False) for u in(-.5,.5)];q.lathe([(0,0),(0,0)],(CLOTH,'#fff'),3) if 0 else None
        for x in(-4.1,-1.45,3.95):
            for yy in(.55,1.25):m.box(x-1.12,b+yy,Z[0]+.12,x+1.12,b+yy+.06,Z[0]+.86,(PLANK,'#9a7850'),.006,.8,ax=0)
            [m.box(x+s*1.08-.04,b,Z[0]+q-.04,x+s*1.08+.04,b+1.9,Z[0]+q+.04,(FINE,'#6a4428'),.005) for s in(1,-1) for q in(.16,.80)]
            O=[(x+rg.normal(0,.03),b+yy+.06+.175+l*.30,Z[0]+.30+k*.36+(.18 if l else 0)) for yy in(.0-.06,.55,1.25) for l in(0,) for k in range(2)];m.scatter(proto(rl,'tentroll'),np.array([rotm(rg.normal(0,.03)) for _ in O]),np.array(O),tint=.05,cols=[lin(['#e8e2d2','#5a7690','#e8e2d2','#d9cfb6'][int(rg.integers(4))]) for _ in O])
        [m.tube([[1.0+i*.13,b+.04,Z[0]+.35+.02*i],[1.05+i*.13,b+2.35,Z[0]+.16]],.030,(FINE,'#b8925a'),7) for i in range(8)]
        for i in range(3):t=np.linspace(0,6*PI,50);m.tube(np.c_[-2.4+i*.8+np.cos(t)*(.22-.004*t),b+.04+t*.008,1.1+np.sin(t)*(.22-.004*t)],.018,(MAT,'#b09258'),5)
        [m.lathe([(0,.0),(.0,.62),(.12,.62),(.13,.0)],(MAT,'#c9b478'),12,3.0+i*.34,b,1.2) for i in range(4)]
    return pav(lod,1525,X,[-1.9,1.9],.36,.38,2.55,.14,f,'gab',.8,1.1,sign='s:遮帳庫',sh=.42,signoff=.66,boards=[],steps=(('F',X[1]+1.35,2.2),),ceil=False,furn=g)
# ---- where the offerings were made ready
def jsc(lod):m=J.jsc(lod);board_(m,'s:典祀廳',.50,.38+2.85+.20,3.3+.50,.2);return m
def jgi(lod):m=Sg.jgi(lod);board_(m,'s:祭器庫',.42,.44+2.45+.18,1.9+.66,.2);return m
def jmg(lod): # store for everything else: mats, tables, ladders, brooms, jars
    X=np.linspace(-5.2,5.2,5);f=lambda s,i:(PO if i==2 else PL if i==1 else BA) if s=='F' else V_
    def g(m,X,Z,b):
        rg=m.rg;[Na.jar_(m,X[0]+.5+i*.62,Z[0]+.55,.8,b) for i in range(3)];sacks(m,X[1]+.6,Z[0]+.5,b,2,2,3)
        for i in range(5):m.push(X[2]+1.2,b+i*.115,Z[0]+.55+.01*i,.03*(i%3));m.box(-.75,0,-.3,.75,.04,.3,(FINE,LACB),.008);m.box(-.70,.04,-.26,.70,.10,.26,(FINE,'#5a2a1a'),.004);m.pop()
        for i in range(6):q=X[3]+.5+i*.34;m.tube([[q,b+.02,Z[0]+.5],[q,b+1.5,Z[0]+.20]],.075,(MAT,'#cdb87c'),10)
        m.push(X[3]+1.3,b,1.2,0,-.0);[m.tube([[s*.24,0,0],[s*.20,2.2,-.0]],.03,(FINE,'#9a7650'),7) for s in(1,-1)] if 0 else None;m.pop()
        for i in range(4):x=X[2]+.35+i*.22;m.tube([[x,b+.45,1.62],[x+.02,b+1.55,1.72]],.012,(FINE,'#a88a5a'),6);m.lathe([(0,.46),(.03,.46),(.10,.02),(0,.0)],(MAT,'#a88c50'),9,x,b,1.60)
    return pav(lod,1526,X,[-1.8,1.8],.32,.34,2.45,.13,f,'gab',.75,1.05,boards=[],steps=(('F',X[2]+1.3,2.),),ceil=False,furn=g)
def jgu(lod): # mortar house: grain for the offerings was husked and pounded here with a treadle
    X=bay(2,5.6);f=lambda s,i:None if s=='F' else V_ if s!='R' else BA
    def g(m,X,Z,b):
        w=(PLANK,'#9a7650');m.push(.3,b,-.2,-PI/2);m.beam([0,.62,-1.35],[0,.46,.65],.20,.18,w,.02);[m.beam([0,.47,.55],[s*.36,.30,1.55],.13,.12,w,.015) for s in(1,-1)];[m.box(s*.24-.07,0,.10,s*.24+.07,.72,.26,(FINE,'#7a5636'),.01) for s in(1,-1)];m.tube([[-.36,.52,.18],[.36,.52,.18]],.04,(FINE,'#5a3c24'),8);m.tube([[0,.60,-1.22],[0,.02,-1.22]],[.07,.055],w,10);m.lathe([(.52,-.05),(.50,.12),(.36,.12),(.28,-.02),(.16,-.12),(0,-.16)],(GRAN,'#cfc6b8'),18,0,0,-1.22);[m.box(s*.55-.05,0,.55,s*.55+.05,1.5,.65,(FINE,'#7a5636'),.01) for s in(1,)];m.solid(-.5,-1.75,.5,1.5,-.3,.7);m.pop()
        Go.basket(m,-2.1,-1.0,.34,.24,b,(FINE,'#e6dab8'));Go.basket(m,-1.3,-1.1,.30,.22,b,(FINE,'#c8a85c'));sacks(m,1.9,Z[0]+.5,b,1,2,2);[m.lathe([(0,.02),(.42,.03),(.46,.10),(.44,.10),(.40,.05),(0,.04)],(MAT,'#c2a462'),18,-2.0,b+.02+i*.05,.9) for i in range(2)]
    return pav(lod,1527,X,[-1.9,1.9],.26,.28,2.4,.13,f,'gab',.7,1.05,boards=[],steps=(('F',0,4.),),ceil=False,furn=g)
def jsj(lod): # pavilion where the ox, the sheep and the pig for the altar were killed
    X=bay(3,8.4);f=lambda s,i:None if s=='F' else (BA if i==1 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        slabs(m,-1.9,-1.2,1.9,1.5,b+.03,m.rg,.8,GR);m.box(-.10,b-.02,1.5,.10,b+.034,2.6,(GRAN,'#8a8478'),.01);[(m.tube([[x,b-.2,-.9],[x,b+1.15,-.9]],.07,(FINE,'#7a5636'),10),m.tube(np.c_[x+np.cos(np.linspace(0,2*PI,13))*.10,np.full(13,b+.9),-.80+np.sin(np.linspace(0,2*PI,13))*.10],.012,(BRONZE,'#4a4440'),5,cap=False),m.solid(x-.08,-1.,x+.08,-.8,-1,b+1.1)) for x in(-1.1,1.1)]
        table(m,-3.1,-.6,b,1.5,.8,.72,'#8a5a3a');[m.box(-3.6+i*.30,b+.72,-.8,-3.55+i*.30,b+.735,-.45,(BRONZE,'#8a8f94'),.002) for i in range(4)];stove(m,2.9,Z[0]+.95,b,m.rg) if 0 else None
        for i,x in enumerate((2.6,3.2,3.8)):m.lathe([(.26,.34),(.24,.34),(.20,.04),(0,.04)],(PLANK,'#9a7650'),16,x,b,-.9+.3*(i%2));m.lathe([(0,.26),(.23,.26)],(GLAZE,'#26302e'),16,x,b,-.9+.3*(i%2))
        m.box(-1.5,b+2.05,-1.5,1.5,b+2.13,-1.42,(FINE,'#5a3018'),.006,.8,ax=0);[m.tube([[x,b+2.06,-1.46],[x,b+1.85,-1.46],[x+.05,b+1.80,-1.42]],.010,(BRONZE,'#5a5450'),5) for x in np.linspace(-1.2,1.2,6)]
    return pav(lod,1528,X,[-2.2,2.2],.30,.32,2.6,.15,f,'gab',.85,1.15,boards=[],steps=(('F',0,6.),),ceil=False,furn=g)
def cmd(lod): # platform where the dishes were looked over before they went to the altar, with two long tables
    m=dan(lod,5.0,4.2,.42,1529);[table(m,x,0,.42,.8,2.8,.70,LACR) for x in(-1.1,1.1)];vessels(m,-1.42,-.78,-1.2,1.2,1.12) if not lod else None;return m
def sgd(lod):return dan(lod,2.6,2.2,.26,1530) # where the animals were shown
# ---- old pine beside the altar: a low trunk that turns like a dragon, its long limb on props
def opn(lod):
    m=Mesh(1540,lod);rg=np.random.default_rng(41);n=16 if not lod else 7;P=lambda *q:np.array(q,float)
    def bark(p,r,k=None):
        q=np.array(p,float);t=np.linspace(0,1,len(q));e=max(2,int(np.linalg.norm(np.diff(q,axis=0),axis=1).sum()/.28)) if not lod else len(q)*2;u=np.linspace(0,1,e);from_=np.stack([np.interp(u,t,q[:,i]) for i in range(3)],1)
        for _ in range(3):from_[1:-1]=(from_[:-2]+2*from_[1:-1]+from_[2:])/4
        m.tube(from_,np.interp(u,t,r)*(1+(.05*np.sin(np.arange(e)*1.9) if not lod else 0)),(STONE,'#8d6146'),k or n,seg=None,sc=.9);return from_,np.interp(u,t,r)
    T,R=bark([[0,-.5,0],[.05,.5,.05],[-.35,1.4,.1],[-1.1,2.1,.0],[-2.1,2.45,-.25],[-3.0,2.9,-.1],[-3.4,3.8,.35],[-3.0,4.7,.5],[-2.2,5.3,.2],[-1.6,6.1,-.2],[-1.5,7.0,-.1]],[.66,.55,.50,.46,.42,.36,.30,.25,.20,.14,.06])
    A,Ra=bark([[-1.3,2.15,.0],[-.2,2.9,.35],[1.1,3.05,.8],[2.5,2.75,.9],[3.9,2.95,1.3],[5.1,3.5,1.2],[6.3,3.4,1.6]],[.36,.32,.28,.24,.19,.13,.04]);B,Rb=bark([[-2.9,2.85,-.1],[-4.0,3.2,-.9],[-5.2,3.25,-1.2],[-6.2,3.7,-1.9]],[.28,.21,.14,.04]);C,Rc=bark([[-3.2,4.4,.4],[-3.9,4.9,1.4],[-4.9,5.1,2.0]],[.20,.13,.03]);D_,Rd=bark([[-1.9,5.6,.0],[-.6,5.9,-.8],[.7,5.7,-1.4],[1.7,6.0,-1.6]],[.16,.12,.08,.03]);E_,Re=bark([[.2,2.95,.45],[.6,3.8,-.7],[1.3,4.4,-1.6]],[.18,.12,.03])
    tips=[]
    for L,s0,k,l0 in((T,.62,16,1.9),(A,.35,26,2.1),(B,.3,16,1.7),(C,.25,11,1.4),(D_,.2,16,1.6),(E_,.35,10,1.3)):
        for i in range(k if not lod else int(k*.75)):
            u=s0+(1-s0)*(i+.5)/k;o=L[min(len(L)-1,int(u*(len(L)-1)))];a=i*2.399+rg.uniform(-.3,.3);d=P(math.cos(a),0,math.sin(a));l=l0*rg.uniform(.55,1.1)*(1.15-.4*u);up=rg.uniform(.25,.55);q=np.stack([o,o+d*l*.4+[0,l*up*.35,0],o+d*l*.75+[0,l*up*.75,0],o+d*l+[0,l*up,0]]);m.tube(q,[.055,.040,.025,.010],(STONE,'#8a6048'),6 if not lod else 4)
            for f in(.55,.8,1.0):
                c=o+d*l*f+[0,l*up*f+.10,0];[tips.append(c+rg.normal(0,1,3)*[.30,.07,.30]) for _ in range(3 if not lod else 2)]
    def tuft(q): # a flat cloud of needles
        r_=np.random.default_rng(5)
        for i in range(24 if lod else 70):
            z=r_.uniform(.0,1);a=r_.uniform(0,6.283);s=math.sqrt(max(0,1-z*z));d=P(s*math.cos(a),z*.75+.1,s*math.sin(a));o=P(r_.uniform(-.24,.24),r_.uniform(-.03,.05),r_.uniform(-.24,.24));w=.008 if not lod else .022;l=r_.uniform(.15,.26);v=np.cross(d,r_.normal(size=3));v/=np.linalg.norm(v)+1e-9
            q.quad(list(o-v*w),list(o+v*w),list(o+d*l+v*w*1.4),list(o+d*l-v*w*1.4),(CLOTH,'#ffffff'));q.quad(list(o-v*w),list(o+d*l-v*w*1.4),list(o+d*l+v*w*1.4),list(o+v*w),(CLOTH,'#ffffff'))
    tips=np.array(tips);m.scatter(proto(tuft,'opin%d'%lod),np.array([rotm(rg.uniform(0,6.28),rg.normal(0,.12),rg.normal(0,.12))*rg.uniform(1.0,1.5)*(1.2 if lod else 1) for _ in tips]),tips,tint=.15,cols=[lin(['#54763f','#5f8247','#486a3a'][int(rg.integers(3))]) for _ in tips])
    for x,y,z in((2.5,2.52,.9),(4.6,3.10,1.27),(-4.6,3.03,-1.05)): # props under the long limbs
        for s in(1,-1):m.tube([[x+s*.34,-.3,z+s*.1],[x+s*.03,y+.05,z]],.05,(FINE,'#8a6a48'),8)
        m.box(x-.30,y-.04,z-.07,x+.30,y+.05,z+.07,(FINE,'#8a6a48'),.02,.5,ax=0);m.solid(x-.35,z-.15,x+.35,z+.15,-1,2.4)
    m.solid(-.6,-.55,.55,.6,-1,2.6);m.solid(-2.3,-.5,-.5,.4,1.2,2.6);return m
def mng(lod): # main gate of the office: three bays by two, wing-shaped brackets, gabled roof
    m=gt(lod,1541,10.6,5.0,.44,3.65,(0,1,2),1.10,r=.21,ws=8.6);board_(m,'s:社稷署',.62,.44+3.65+.06,2.5+.52,.2);return m
# ---- ground
SY=dict(ya=lambda l:earth(1550,[(-15.2,-15.2,15.2,15.2)],0,0,lambda x,z:not(3.6<abs(x)<10.4 and abs(z)<3.4)),

 yk=lambda l:earth(1553,[(-85,-24.6,-50.4,33)],-68,4),yy=lambda l:earth(1554,[(42.6,-77.4,79.4,-53)],61,-65),yg=lambda l:earth(1555,[(38,-46,86,-12)],62,-29),ys=lambda l:earth(1556,[(-76,-50,-56,-26)],-66,-38),
 wa=lambda l:samdo(1557,[(83,-44),(70,-45),(56,-46.5),(40,-48.5),(22,-50),(8,-50.4),(2.4,-49.4),(0,-46.6)],41,-48,((-1.75,-.68,.05,0),(-.60,.60,.11,0),(.68,1.75,.05,0))),
 wb=lambda l:samdo(1558,[(0,-44),(0,-30),(0,-16.6)],0,-30,((-.62,.62,.08,0),)),wc=lambda l:samdo(1559,[(0,-14.6),(0,-10),(0,-6.4)],0,-10,((-.62,.62,.08,0),)))
KIND=dict(als=lambda l:alt(l,1),alg=lambda l:alt(l,0),hsa=lambda l:hsg(l,1505,[-1.4,1.4],3.9),hsb=lambda l:hsg(l,1506,[-1.45,1.45],4.3,1),hsc=lambda l:hsg(l,1507,[-4.1,-1.6,1.6,4.1],4.3,1,.55),
 wst=wst,est=est,pwi=pwi,yeg=yeg,sns=sns,ahc=ahc,jce=jce,bjs=bjs,agc=agc,agg=agg,cjg=cjg,jsc=jsc,jgi=jgi,jmg=jmg,jgu=jgu,jsj=jsj,cmd=cmd,sgd=sgd,sbb=J.sbb,opn=opn,mng=mng,wel=J.well,hma=J.hma,jng=Na.jang,wod=wood,
 rb=Yu.rb,rc=Yu.rc,rd=Yu.rd,ra=Yu.ra,rg=Yu.rg_,rf=Yu.rf,hym=lambda l:og(l,1542,2.5,2.55,.15,None,None,.14,1.5,ov=.55),
 w10=lambda l:wal(l,10.,2.1),w5=lambda l:wal(l,5.,2.1),w2=lambda l:wal(l,2.5,2.1),v10=lambda l:wal(l,10.,1.4),v5=lambda l:wal(l,5.,1.4),v2=lambda l:wal(l,2.5,1.4),**SY)
RAW=set(SY)|{'als','alg','wst','est','pwi','yeg','opn','wel','hma','jng','wod','sgd'}
KEEP=Sg.KEEP+tuple(Yu.KP)+('opin0','opin1','tentroll')
def build(kind='als',lod=0):
    m=(Yu.slim(KIND[kind]) if kind in('ra','rb','rc','rd','rg','rf','w10','w5','w2','v10','v5','v2') else KIND[kind])(lod)
    if kind in RAW:return m
    plain(m)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_z',(p,n,u,c,t),M,o,cc)
    return m
