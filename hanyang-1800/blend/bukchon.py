# Bukchon, the quarter of the great houses between the two palaces: a princess's mansion, a minister's house, a scholar's brick house, the royal observatory and small dwellings, as in early summer 1800. build(kind, lod). Front of every model is +z.
from seonggyun import *
import seonggyun as Sg,namdae as Nd,dongdae as Dd
from yukjo import rng,wlf,CL,PC,OP,BR_,frack,sacks
import goods as Go,jongmyo as J
from huwon import rowof,leafball,PEO,BUS
from nae import nangan,lifted,sheets
_gb=Sg._gb
def ikp(m,S,yc): # private houses had no wing brackets: a plain purlin on a rail, with small bearing blocks between beam and rail
    lod=m.lod
    for a,E,off in S:
        m.push(0,0,0,a);m.box(E[0]-.34,yc+.13,off-.055,E[-1]+.34,yc+.25,off+.055,(PAINT,GRN),.008 if not lod else 0,1,ax=0);m.tube([[E[0]-.42,yc+.36,off],[E[-1]+.42,yc+.36,off]],.125,(PAINT,GRN),14 if not lod else 6,seg=1.)
        if not lod:
            for p,q in zip(E[:-1],E[1:]):n=max(2,int(round((q-p)/.52)));[soro(m,p+(q-p)*i/n,yc,off,.17 if i else .26,.13,(PAINT,GRN)) for i in range(n)]
            soro(m,E[-1],yc,off,.26,.13,(PAINT,GRN))
        m.pop()
    return yc+.36
Hu.ik=ikp;J.ik=ikp
def low(m,x0,x1,z,b,w=.62,side=1): # narrow wooden step along the rooms, on short posts, with a stone to climb it
    if not m.lod:umaru(m,x0+.04,z+.10,x1-.04,z+w,b-.10,cols=1);[m.box(q-.07,b-.62,z+w-.24,q+.07,b-.22,z+w-.08,(GRAN,GR),.015,.5) for q in np.linspace(x0+.3,x1-.3,max(2,int((x1-x0)/2.2)+1))]
    else:m.box(x0,b-.2,z+.1,x1,b-.1,z+w,(PLANK,'#8a6a48'),0,2)
    m.floor(x0,z,x1,z+w,b-.10)
def wing(m,lod,seed,x,z0,L,d,nb,ext,t,b,hc,r,st,ov=1.0,yaw=-PI/2,**k): # building at a right angle to another, its ridge running back into the roof of the first. Local x runs forward from z0; F looks to -x of the house, B to +x, R forward
    m.push(x,0,z0+L/2,yaw);o=Hu.gable
    def g(m,w,dd,yax,o_,e,slope=.6):m.push(-ext/2,0,0);q=_gb(m,w+ext,dd,yax,o_,e,(0,1),slope=slope);m.pop();return q
    Hu.gable=g
    try:pav(lod,seed,np.linspace(-L/2,L/2,nb+1),[-d/2,d/2],t,b,hc,r,st,'gab',ov=ov,ground=False,ceil=False,m=m,**k)
    finally:Hu.gable=o
    m.pop()
def base(m,x0,x1,z0,z1,h,rg): # stone platform laid under a wing
    tier(m,x0,x1,z0,z1,h,0,rg,cap=min(.18,h*.6));slabs(m,x0+.36,z0+.36,x1-.36,z1-.36,h,rg,.7)
def sashes(m,z,Z,k):pass
# ---- things in the rooms
def ddj(m,x,z,y,a=0,w=.95): # rice chest on four posts
    m.push(x,y,z,a);c=(FINE,'#7a4a2c');[m.box(s*(w/2)-.05,0,q*.28-.05,s*(w/2)+.05,.92,q*.28+.05,c,.008,.4) for s in(1,-1) for q in(1,-1)];m.box(-w/2,.18,-.28,w/2,.86,.28,(FINE,'#8f5c38'),.004,.3);m.box(-w/2-.09,.92,-.37,w/2+.09,.97,.37,c,.01,.3);m.box(-.07,.62,.28,.07,.80,.292,(BRONZE,'#6a5a3a'),.003);m.solid(-w/2-.05,-.33,w/2+.05,.33,-.3,1.);m.pop()
def loom(m,x,z,y,a=0): # treadle loom with a warp of ramie
    m.push(x,y,z,a);c=(FINE,'#8a6038')
    for s in(1,-1):m.box(s*.42-.035,0,-.95,s*.42+.035,.09,1.0,c,.006,.6);m.box(s*.42-.035,.09,-.55,s*.42+.035,1.35,-.47,c,.006,.6,ax=1);m.beam([s*.42,.45,.85],[s*.42,1.05,-.5],.06,.07,c,bv=.005);m.box(s*.42-.03,.05,.55,s*.42+.03,.50,.62,c,.006,.6)
    m.box(-.46,.44,.52,.46,.49,.88,c,.008,.5,ax=0);m.tube([[-.5,1.30,-.51],[.5,1.30,-.51]],.055,c,10);m.tube([[-.5,.72,.30],[.5,.72,.30]],.045,c,10);m.tube([[-.45,1.55,-.05],[.45,1.55,-.05]],.02,c,7);[m.tube([[s*.40,1.28,-.5],[s*.40,1.55,-.05]],.018,c,6) for s in(1,-1)]
    for f in(0,1):m.grid(np.array([[[q,1.30-.005,-.45],[q,1.02,-.05],[q,.77,.30]] for q in(-.32,0,.32)]),np.array([[[q,0],[q,.5],[q,1.]] for q in(-.32,0,.32)]),(CLOTH,'#e6dcc2'),flip=f)
    m.box(-.36,.86,.0,.36,1.06,.03,c,.004);[m.tube([[q,1.55,-.05],[q,1.0,.0]],.004,(CLOTH,'#d8cba8'),4) for q in(-.3,.3)];m.solid(-.5,-.95,.5,1.,-.3,1.2);m.pop()
def embro(m,x,z,y,a=0): # embroidery frame, half-finished peonies on red silk
    m.push(x,y,z,a);c=(FINE,'#6a3420')
    for s in(1,-1):m.box(s*.46-.03,0,-.24,s*.46+.03,.05,.24,c,.006);m.box(s*.46-.025,.05,-.03,s*.46+.025,.42,.03,c,.006);m.box(s*.46-.03,.42,-.33,s*.46+.03,.46,.33,c,.006,.5)
    for q in(-.31,.31):m.box(-.52,.425,q-.02,.52,.465,q+.02,c,.006,.5,ax=0)
    m.box(-.42,.440,-.29,.42,.447,.29,(CLOTH,'#e6dcc6'),.001);(m.push(0,.449,0,0,-PI/2),m.sign('peo1',.30,.52),m.pop()) if not m.lod else None;m.solid(-.5,-.33,.5,.33,-.3,.45);m.pop()
def sewing(m,x,z,y):Go.basket(m,x,z,.17,.10,y,(CLOTH,'#a84a4a'));[m.tube([[x-.05+k*.05,y+.13,z-.04],[x-.05+k*.05,y+.13,z+.04]],.018,(CLOTH,['#4a6a9a','#c8a040','#e8e0d0'][k]),8) for k in range(3)]
def tobacco(m,x,z,y,a=0): # long pipes on a stand, a box for the leaf, a spittoon
    m.push(x,y,z,a);m.box(-.16,0,-.12,.16,.13,.12,(FINE,'#4a241a'),.008);m.box(-.17,.13,-.13,.17,.15,.13,(FINE,'#5a2c20'),.006);m.lathe([(0,.01),(.09,.01),(.12,.06),(.07,.10),(.10,.14),(.06,.09),(0,.04)],(BRONZE,'#c9b27a'),18,.34,0,0)
    for k in(0,1):m.tube([[-.5,.02,.20+k*.06],[.35,.02,.22+k*.05]],.008,(FINE,'#5a4028'),6);m.tube([[.35,.02,.22+k*.05],[.42,.02,.22+k*.05],[.425,.055,.22+k*.05]],[.010,.009,.018],(BRONZE,'#c9b27a'),7)
    m.pop()
def baduk(m,x,z,y,a=0): # go board with a game on it
    m.push(x,y,z,a);m.box(-.23,.06,-.23,.23,.24,.23,(FINE,'#c08c4c'),.008,.4);[m.box(s*.18-.03,0,q*.18-.03,s*.18+.03,.06,q*.18+.03,(FINE,'#6a4024'),.006) for s in(1,-1) for q in(1,-1)]
    if not m.lod:
        for k in range(19):q=-.198+k*.022;m.box(q-.0009,.24,-.2,q+.0009,.2408,.2,(STONE,'#1a1612'),0);m.box(-.2,.24,q-.0009,.2,.2408,q+.0009,(STONE,'#1a1612'),0)
        g=np.random.default_rng(4);P=[];C=[];U=set()
        while len(P)<58:
            i,j=g.integers(1,18,2)
            if (i,j) in U:continue
            U.add((i,j));P.append((-.198+i*.022,.2415,-.198+j*.022));C.append(lin('#17150f' if len(P)%2 else '#e8e4d8'))
        m.scatter(proto(lambda q:q.lathe([(0,.006),(.006,.0055),(.0098,.003),(.006,0)],(GLAZE,'#ffffff'),9),'badukdol'),np.tile(np.eye(3),(len(P),1,1)),np.array(P),tint=.02,cols=C)
    for s in(1,-1):m.lathe([(0,.02),(.06,.0),(.085,.05),(.07,.10),(.062,.10),(.07,.05),(0,.04)],(FINE,'#7a4a2a'),16,s*.36,0,s*.12)
    m.pop()
def zelkova(m,x,z,y,a,h=1.55,w=1.25,c='#7a4426'):return Hs.cabinet(m,x,z,a,w,.5,2,y=y,c=c,metal='#c8a860',h=h/2-.08)
def shelfstack(m,x,z,y,a,n=5): # small tables nested upside down on a kitchen shelf
    m.push(x,y,z,a);[m.lathe([(0,k*.09),(.21,k*.09),(.215,k*.09+.03),(0,k*.09+.03)],(FINE,'#8c4a2c'),16) for k in range(n)];m.pop()
# ---- the princess's mansion. High gate, ranges, men's house with a raised pavilion, women's house round a court
def hgt(lod): # high gate: its roof stands above the ranges on both sides, so that a minister's one-wheeled chair could pass
    w=3.3;dd=4.2;Z=[-2.1,.35,2.1];b=.30;hc=3.75
    def g(m,X,Z,b):
        fill(m,(X[0]+.16,X[1]-.16),(b,b+3.05),'plank',m.rg,z=Z[1],open_=1);beamx(m,X[0]+.14,X[1]-.14,b+3.42,Z[1],.36,.24,'beam')
        for x in X:column(m,x,Z[1],b,b+hc+.4,.19)
        if not lod:
            for i in range(19):x=-1.35+i*.15;m.box(x-.018,b+3.42,Z[1]-.018,x+.018,b+3.75,Z[1]+.018,(PAINT,REDD),.004,.8)
            for s in(1,-1):m.box(s*1.42-.14,b-.05,Z[1]-.26,s*1.42+.14,b+.16,Z[1]+.26,(GRAN,'#ded5c8'),.03,.4)
        if not lod: # papers of early spring, still on the posts
            for s,k in((1,'ip1'),(-1,'ip2')):m.push(s*1.645,b+1.5,2.10+.172);m.sign(k,.24,.96);m.pop()
    return pav(lod,1400,[-w/2,w/2],Z,.24,b,hc,.17,lambda s,i:None if s in'FB' else V_,'gab',.45,1.1,boards=[],steps=(('F',0,2.9),('B',0,2.9)),ceil=False,furn=g)
def rks(lod): # servants of the house: kitchen, two rooms, a loom in the open bay
    def g(m,X,Z,b):
        k=b+.013;
        m.push(X[0]+.72,b,-.4,PI/2);stove(m,0,0,0,m.rg);m.pop();Na.jar_(m,X[0]+.5,1.5,.62,b);[Na.jar_(m,X[1]-.4,-1.7+i*.5,.48,b) for i in range(2)];Hs.firewood(m,X[0]+1.7,Z[0]+.35,.8,.0) if 0 else None
        mats(m,[(X[1]+1.2,.5)],k);Hs.quilt(m,X[1]+.65,k,-1.6,0,['#8a8a80','#c8b890'],w=.85);Hs.lampstand(m,X[1]+1.9,-1.2,k);sewing(m,X[1]+1.7,.9,k);Go.basket(m,X[2]+.4,-1.4,.2,.14,k,(CLOTH,'#e8e0cc'));loom(m,X[2]+1.3,-.1,b,PI)
    X=np.linspace(-3.6,3.6,4);return rng(lod,1401,lambda s,i:(OP if i==0 else DO if i==1 else None) if s=='F' else V_,g,rooms=((X[1],X[2],-2.1,2.1),),inner=(('x',X[1],-2.1,2.1,0),('x',X[2],-2.1,2.1,0)),back=(0,1,2),maru=(1,),steps=((0,1.3),(2,1.6)))
def gama(m,x,z,y,a=0,c='#3a5a4e'): # a lady's covered sedan chair on its rests
    m.push(x,y,z,a);k=(FINE,'#4a1c14')
    for s in(1,-1):
        m.box(s*.42-.03,.0,-.52,s*.42+.03,1.12,-.46,k,.006,.6);m.box(s*.42-.03,.0,.46,s*.42+.03,1.12,.52,k,.006,.6);m.box(s*.44-.03,.18,-1.75,s*.44+.03,.25,1.75,(FINE,'#6a3420'),.012,.7,ax=2);m.box(s*.42-.012,.25,-.46,s*.42+.012,.62,.46,(FINE,'#6a2a1c'),.003,.5);m.box(s*.42-.008,.64,-.46,s*.42+.008,1.10,.46,(CLOTH,c),.002)
        m.box(-.42,.25,s*.49-.010,.42,1.10,s*.49+.010,(CLOTH,c if s<0 else '#8c2f2a'),.002)
    m.box(-.45,.16,-.52,.45,.24,.52,k,.008,.6);P=np.array([[[a_*q,1.12+.34*(1-q**1.6),b_*q*1.15] for a_,b_ in((-.56,-.56),(.56,-.56),(.56,.56),(-.56,.56),(-.56,-.56))] for q in(1.,.7,.4,.02)]);m.grid(P,np.stack([np.tile(np.arange(5)*.6,(4,1)),np.tile(np.arange(4)[:,None]*.3,(1,5))],-1),(CLOTH,'#2c2a30'),flip=False);m.grid(P,np.stack([np.tile(np.arange(5)*.6,(4,1)),np.tile(np.arange(4)[:,None]*.3,(1,5))],-1),(CLOTH,'#2c2a30'),flip=True);m.lathe([(0,.12),(.04,.09),(.05,.03),(.02,-.02)],(BRONZE,'#c8a860'),12,0,1.44,0);m.solid(-.5,-.6,.5,.6,-.3,1.4);m.pop()
def rgs(lod): # shed for the chairs, and the porter's room by the gate
    def g(m,X,Z,b):
        gama(m,X[0]+1.25,.0,b);k=b+.013
        m.push(X[1]+1.2,b,-.1);c=(FINE,'#7a3a22');m.box(-.38,.30,-.42,.38,.36,.42,c,.01,.5);m.box(-.38,.36,-.42,.38,.95,-.36,c,.01,.5);[m.box(s*.36-.02,.36,-.40,s*.36+.02,.62,.30,c,.006) for s in(1,-1)];[m.box(s*.40-.03,.22,-1.7,s*.40+.03,.29,1.7,(FINE,'#8a5a34'),.012,.7,ax=2) for s in(1,-1)];[m.box(s*.34-.03,0,q-.03,s*.34+.03,.30,q+.03,c,.006) for s in(1,-1) for q in(-.36,.36)];m.box(-.33,.36,-.34,.33,.42,.36,(CLOTH,'#c8b48a'),.02);m.solid(-.45,-.5,.45,.5,-.3,1.);m.pop()
        mats(m,[(X[2]+1.2,.4)],k);Hs.lampstand(m,X[2]+.4,-1.2,k);Hs.quilt(m,X[2]+1.7,k,-1.6,0,['#7a8aa0','#c8b890'],w=.8);tobacco(m,X[2]+1.2,-.5,k);m.box(X[0]+.4,b+1.35,Z[0]+.12,X[2]-.4,b+1.40,Z[0]+.34,Yu.W1,.006,.6,ax=0);[m.lathe([(0,.0),(.10,.02),(.11,.24),(.09,.26),(0,.27)],(HANJI,['#e8dcc0','#c85a4a'][i%2]),12,X[0]+.8+i*.55,b+1.40,Z[0]+.23) for i in range(7)] # lanterns with their hoods
    X=np.linspace(-3.6,3.6,4);return rng(lod,1402,lambda s,i:(None if i<2 else DO) if s=='F' else V_,g,rooms=((X[2],X[3],-2.1,2.1),),inner=(('x',X[2],-2.1,2.1,0),),back=(0,1,2),maru=(2,),steps=((0,2.2),(1,2.2)))
def srm(lod): # the men's house: heated rooms, open hall, a raised pavilion to the front at the east end
    m=Mesh(1403,lod);rg=m.rg;t=.55;b=1.10;X=np.linspace(-7.8,7.8,7);Z=np.array([-3.1,1.9,3.3]);T=(-8.7,8.7,-4.0,4.3,t);hc=2.80;c=X[5]+1.3
    tier(m,*T,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.9);base(m,c-2.1,c+2.1,4.2,9.2,.30,rg)
    for x,s in((-1.3,2.6),(-6.5,1.6)):m.push(x,0,T[3]);stairs(m,s,t,0,rg);m.pop();m.box(x-.7,t-.05,3.40,x+.7,t+.30,3.86,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-.7,3.1,x+.7,3.86,t+.30)
    def f(s,i):
        if s=='F':return None if i<5 else DO
        if s=='B':return {5:W_,4:V_,3:PO,2:PL,1:W_,0:W_}[i]
        return (None if i==(0 if s=='R' else 1) else W_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;z=Z[1]
        # the master's room
        Na.pscreen(m,X[1]-.1,Z[0]+.42,k,['ink0','ink1','ink2','ink3','ink0','ink1'],.46,1.5);Na.seat(m,X[1]-.1,Z[0]+1.2,k,0,'#355a48','#c8a04a',1.6,.85);sdesk(m,X[1]-.1,Z[0]+2.1,k,PI);bookrack(m,X[0]+.34,-.9,k,PI/2,1.7,1.7,5);bookrack(m,X[0]+.34,.9,k,PI/2,1.3,1.5,4);tobacco(m,X[1]+1.2,-1.6,k,.4);Hs.lampstand(m,X[1]-1.5,-1.7,k);Go.brazier(m,X[1]+1.6,-.2,k);mats(m,[(X[1]-.7,.6),(X[1]+.9,.7)],k)
        zelkova(m,X[2]-.36,.9,k,-PI/2,1.3,1.1)
        # hall: guests, a game of go
        mats(m,[(X[3]-1.4,-.4),(X[3]+.2,-.4),(X[3]+1.3,.7)],y);baduk(m,X[3]-.6,-.4,y,PI/2);Hu.chest(m,X[2]+.7,Z[0]+.5,y,0,'#5a3018');[m.tube([[X[4]-.35-j*.1,y,Z[0]+.35+j*.03],[X[4]-.32-j*.1,y+1.5,Z[0]+.24+j*.02]],.06,(MAT,'#e2d2a4'),10,seg=.3) for j in range(3)]
        # the son's room behind the pavilion
        sdesk(m,X[4]+1.3,-1.6,k,0);mats(m,[(X[4]+1.3,-2.35)],k);bookrack(m,X[5]+1.2,Z[0]+.36,k,0,1.9,1.6,4);Hs.quilt(m,X[5]+2.1,k,-1.5,-PI/2,['#4a6480','#d8c9a0','#5a7a5c'],w=.9);Hs.lampstand(m,X[4]+.5,-1.6,k)
        # pavilion
    pav(lod,1403,X,Z,t,b,hc,.16,f,'gab',ov=1.45,boards=[(X[0]+.1,Z[1]+.06,X[5]-.05,Z[2]-.08),(X[2]+.06,Z[0]+.08,X[4]-.06,Z[1]-.02)],ceil=False,ground=False,furn=g,m=m,cl=[(x,Z[1]) for x in X[1:5]],rooms=((X[0],X[2],Z[0],Z[1]),(X[4],X[6],Z[0],Z[1])),
     inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[1],X[2],1),('x',X[2],Z[0],Z[1],0),('x',X[4],Z[0],Z[1],0),('z',Z[1],X[4],X[5],1)))
    if not lod: # doors of the hall folded and hung, lintel over them
        for i in(2,3):lifted(m,(X[i]+.13,X[i+1]-.13),(b,b+hc-.42),rg,z=Z[1],tr=.40,hz=.5,hy=.8)
        for i in range(5):m.box(X[i]+.12,b+hc-.42,Z[1]-.08,X[i+1]-.12,b+hc+.42,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9)
        for x in X[2:5]:beamz(m,Z[0]+.1,Z[1]-.1,b+hc-.10,x,.42,.28,'beam')
    P=1.62;L=5.2;d=3.0
    wing(m,lod,1404,c,3.35,L,d,2,3.0,.30,P,2.30,.15,lambda s,i:None if s=='L' else 'rail',ov=1.25,boards=None,steps=())
    if not lod:
        for x in(-.95,.95):m.box(c+x-.45,b,3.40,c+x+.45,b+.26,3.72,(PLANK,'#9a7048'),.01,.6)
        k=P+.006;mats(m,[(c-.5,6.2),(c+.6,7.4)],k,'#d8c890');sdesk(m,c-.5,7.0,k,PI);Go.tray(m,c+.45,c+.85,6.1,6.45,k,.05);[m.lathe([(.03,0),(.05,.03),(.046,.05),(.04,.03),(0,.02)],(GLAZE,'#e6e4da'),12,c+.55+i*.14,k+.02,6.28) for i in(0,1)]
    m.floor(c-1.4,3.2,c+1.4,3.8,b+.26);return m
def anm(lod): # the women's house: inner room, hall, room opposite; wings to the front on both sides
    m=Mesh(1405,lod);rg=m.rg;t=.55;b=1.05;hc=2.85;X=np.linspace(-8.4,8.4,7);Z=np.array([-2.9,2.1,3.2]);T=(-9.3,9.3,-3.8,4.1,t);D=4.6;L=10.4;z0=3.25;tw=.36;bw=.40;yw=X[0]+D/2;ye=X[-1]-D/2
    tier(m,*T,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.9);base(m,X[0]-.8,X[0]+D+.8,4.0,z0+L+.8,tw,rg);base(m,X[-1]-D-.8,X[-1]+.8,4.0,z0+L+.8,tw,rg)
    m.push(0,0,T[3]);stairs(m,3.0,t,0,rg);m.pop()
    for x in(-1.4,1.4):m.box(x-.7,t-.05,3.30,x+.7,t+.26,3.74,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-.7,3.0,x+.7,3.74,t+.26)
    def f(s,i):
        if s=='F':return None if 1<=i<=4 else V_
        if s=='B':return {5:W_,4:W_,3:PO,2:PL,1:W_,0:V_}[i]
        return None if i==(0 if s=='R' else 1) else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=X[1]-.3
        # inner room of the lady of the house
        Na.pscreen(m,c,Z[0]+.42,k,['peo0','peo1','peo2','peo3','peo0','peo1'],.46,1.45);Na.seat(m,c,Z[0]+1.2,k,0,'#8c2c34','#d8b04a',1.5,.8);h=zelkova(m,X[0]+.4,-1.2,k,PI/2,1.5,1.1,'#7a2c1e');Hs.quilt(m,X[0]+.4,k+h,-1.2,PI/2,['#a8343c','#3c5c88','#d8b85a','#4f7a5a'],w=.9);h=zelkova(m,X[0]+.4,.25,k,PI/2,1.1,1.1,'#7a4426');Hs.quilt(m,X[0]+.4,k+h,.25,PI/2,['#e4dcc6','#6a7f9c','#c8b088'],w=.9);Na.mirror(m,X[1]+1.7,-2.2,k,-.5);Go.brazier(m,X[1]+.9,-.9,k);sewing(m,X[1]-.9,-.2,k);Hs.lampstand(m,X[1]-1.7,-1.9,k);Hs.soban(m,X[1]+1.4,.6,k,.3);mats(m,[(X[1]-.2,.7)],k)
        # hall
        ddj(m,X[2]+.75,Z[0]+.5,y);ddj(m,X[2]+2.1,Z[0]+.5,y);[Na.jar_(m,X[2]+.55+i*.5,Z[0]+.42,.32,y+.97) for i in range(4)];table(m,X[3]+1.5,Z[0]+.45,y,1.5,.5,.72,'#5a3018');[m.lathe([(0,.0),(.10,.0),(.16,.07),(.17,.16),(.13,.22),(.12,.22),(.14,.15),(0,.05)],(GLAZE,'#e4e6de'),18,X[3]+1.05+i*.45,y+.72,Z[0]+.45) for i in range(3)];shelfstack(m,X[4]-.5,Z[0]+.5,y,0,6);mats(m,[(X[3]-.8,.2),(X[3]+.8,.4)],y);Go.tray(m,X[3]-.3,X[3]+.3,-.1,.4,y,.05)
        # room opposite
        embro(m,X[4]+1.3,-.7,k,0);mats(m,[(X[4]+1.3,-1.5)],k);zelkova(m,X[5]+1.5,Z[0]+.36,k,0,1.2,1.2,'#8a4a2a');Hs.lampstand(m,X[4]+.5,-1.9,k);Na.pscreen(m,X[4]+1.4,Z[0]+.4,k,['mun0','mun1','mun2','mun3'],.42,1.2)
    pav(lod,1405,X,Z,t,b,hc,.16,f,'gab',ov=1.45,boards=[(X[1]+.1,Z[1]+.06,X[5]-.1,Z[2]-.08),(X[2]+.06,Z[0]+.08,X[4]-.06,Z[1]-.02)],ceil=False,ground=False,furn=g,m=m,cl=[(x,Z[1]) for x in X[1:6]],rooms=((X[0],X[2],Z[0],Z[1]),(X[4],X[6],Z[0],Z[1])),
     inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[1],X[2],1),('x',X[2],Z[0],Z[1],0),('x',X[4],Z[0],Z[1],0),('z',Z[1],X[4],X[5],1),('z',Z[1],X[5],X[6],0)))
    if not lod:
        for i in range(6):m.box(X[i]+.12,b+hc-.42,Z[1]-.08,X[i+1]-.12,b+hc+.42,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) if i not in(2,3) else m.box(X[i]+.12,b+hc-.10,Z[1]-.12,X[i+1]-.12,b+hc+.30,Z[1]+.12,(BEAM,'#8a6e52'),.01,.8,ax=0)
        for x in X[2:5]:beamz(m,Z[0]+.1,Z[1]-.1,b+hc-.10,x,.42,.28,'beam')
    # west wing: kitchen on the ground, store room, maids. local x forward, B looks into the court
    def kw(m,X,Z,b):
        k=b+.013;stove(m,X[1]-.1,Z[0]+.85,b,m.rg);[Na.jar_(m,X[0]+.5+i*.6,Z[1]-.55,.62-.06*i,b) for i in range(2)];table(m,X[1]+.6,.75,b,1.5,.7,.72,'#7a5236');rowsoban(m,[(X[1]+.25,.75,0),(X[1]+.95,.75,.1)],b+.72);Go.shelf(m,X[0]+.4,X[0]+2.2,Z[0]+.08,Z[0]+.4,[1.5+b,1.95+b],b,b+2.3) if 0 else None
        Na.jar_(m,X[2]+.5,Z[0]+.5,.7,b);Na.jar_(m,X[2]+1.15,Z[0]+.5,.6,b);ddj(m,X[2]+2.0,Z[0]+.45,b);Hs.quilt(m,X[3]+.8,k,Z[0]+.5,0,['#8a8a80','#c8b890'],w=.8);mats(m,[(X[3]+1.4,.4)],k);Hs.lampstand(m,X[3]+2.0,-1.,k)
    def fw(s,i):
        if s=='L':return None
        if s=='B':return {3:OP,2:BR_,1:PC,0:D_}[i]
        if s=='F':return BR_ if i==0 else V_
        return V_
    wing(m,lod,1406,yw,z0,L,D,4,3.4,tw,bw,3.0,.14,fw,ov=1.15,boards=[],steps=(),furn=kw,rooms=((-L/2+3*L/4,L/2,-D/2,D/2),),inner=(('x',-L/2+3*L/4,-D/2,D/2,0),('x',0,-D/2,D/2,0)))
    # east wing: rooms of the daughter-in-law, a boarded bay, a store. F looks into the court
    be=.92
    def ke(m,X,Z,b):
        k=b+.013;zelkova(m,X[0]+.75,Z[0]+.40,k,0,1.2,1.0,'#7a2c1e');Na.seat(m,X[1]+.6,Z[0]+1.0,k,0,'#3a5a88','#d8b04a',1.2,.7,False);Na.mirror(m,X[1]+1.6,-1.1,k,-.6);sewing(m,X[0]+1.6,.3,k);Hs.lampstand(m,X[0]+.5,.8,k);Hs.quilt(m,X[1]+1.9,k,-1.8,0,['#c84a54','#e8d8a0','#3c5c88'],w=.8)
        m.push(X[1]+.4,k,.9);c=(FINE,'#8a5a34');m.box(-.36,.12,-.20,.36,.15,.20,c,.006);[m.box(-.36,.15,s*.20-.015,.36,.36,s*.20+.015,c,.006) for s in(1,-1)];[m.box(s*.36-.015,.15,-.2,s*.36+.015,.40,.2,c,.006) for s in(1,-1)];[m.tube([[q,.06,-.26],[q,.0,0],[q,.06,.26]],.025,c,7) for q in(-.28,.28)];m.box(-.32,.15,-.17,.32,.24,.17,(CLOTH,'#d8c8e0'),.03);m.pop() # a cradle
        loom(m,X[2]+1.3,-.2,b+.006,PI/2);ddj(m,X[3]+1.3,Z[0]+.45,b)
    def fe(s,i):
        if s=='L':return None
        if s=='F':return {0:DO,1:D_,2:None,3:PC}[i]
        if s=='B':return {3:W_,2:W_,1:PL,0:V_}[i]
        return V_
    q=L/4;wing(m,lod,1407,ye,z0,L,D,4,3.4,tw,be,2.52,.14,fe,ov=1.15,boards=[(.06,-D/2+.08,q-.06,D/2-.08)],steps=(),furn=ke,rooms=((-L/2,0,-D/2,D/2),),inner=(('x',0,-D/2,D/2,0),('x',q,-D/2,D/2,0)))
    m.push(ye,0,z0+L/2,-PI/2);low(m,-L/2,q,D/2,be);m.box(-L/4-.5,-.1,D/2+.62,-L/4+.5,tw+.12,D/2+1.0,(GRAN,GR),.03,.6);m.pop()
    return m
def byd(lod): # separate house in the garden for a daughter of the house
    X=bay(4,10.4);f=lambda s,i:(None if i==2 else DO if i==1 else D_ if i==0 else W_) if s=='F' else (PO if i==1 else W_ if i in(0,3) else V_) if s=='B' else (V_ if s=='L' else W_)
    def g(m,X,Z,b):
        k=b+.013;c=X[0]+2.4;Na.pscreen(m,c-.2,Z[0]+.4,k,['peo2','peo3','peo0','peo1'],.44,1.3);Na.seat(m,c-.2,Z[0]+1.05,k,0,'#c86a7a','#d8c070',1.3,.7,False);embro(m,c-.2,.35,k);zelkova(m,X[0]+.36,-.6,k,PI/2,1.2,1.1,'#7a2c1e');Hs.quilt(m,X[0]+.36,k+1.2,-.6,PI/2,['#c84a54','#e8d8a0','#3c5c88'],w=.85);Na.mirror(m,X[2]-.5,-1.5,k,-.5);Hs.lampstand(m,X[2]-.6,.2,k);J.zither(m,X[2]+1.3,.1,b+.006,0);mats(m,[(X[2]+1.3,-.7)],b+.006);sdesk(m,X[3]+1.3,-.9,k,0);mats(m,[(X[3]+1.3,-1.6)],k);bookrack(m,X[4]-.36,.2,k,-PI/2,1.2,1.2,3)
    m=pav(lod,1408,X,[-2.3,2.3],.45,.90,2.55,.14,f,'hip',.95,1.2,figs=0,big=.65,hr=2.2,lift=.36,rooms=((X[0],X[2],-2.3,2.3),(X[3],X[4],-2.3,2.3)),inner=(('x',X[2],-2.3,2.3,1),('x',X[3],-2.3,2.3,0)),boards=[(X[2]+.06,-2.22,X[3]-.06,2.22)],steps=(('F',X[2]+1.3,1.8),),ceil=False,furn=g)
    low(m,X[0],X[2],2.3,.90,.55);return m
import jongmyo as J
def sdg(lod): # family shrine: four generations in their cases, an open porch before the doors
    X=bay(3,7.8,1.1);Z=[-2.7,1.1,2.3]
    def niche_(m,x,z,y,i):
        k=(FINE,'#3a1c16');m.push(x,y,z);m.box(-.62,.0,-.38,.62,.72,.38,k,.01,.6);m.box(-.44,.72,-.30,.44,1.66,-.26,k,.006);[m.box(s*.44-.03,.72,-.30,s*.44+.03,1.66,.28,k,.006,.6) for s in(1,-1)];m.box(-.54,1.66,-.38,.54,1.74,.36,k,.012,.6);m.box(-.40,.72,-.26,.40,.76,.26,(FINE,'#5a2a1c'),.004)
        if i!=1:[m.box(s*.205-.195,.77,.24,s*.205+.195,1.65,.27,(FINE,'#4a2018'),.005,.5) for s in(1,-1)];[m.box(s*.03-.012,1.16,.27,s*.03+.012,1.24,.285,(BRONZE,'#b89a54'),.002) for s in(1,-1)]
        else:
            for s in(1,-1):
                m.box(-.15+s*.16,.76,-.10,.15+s*.16,.82,.10,(FINE,LACB),.006);m.box(s*.16-.055,.82,-.03,s*.16+.055,1.12,.0,(FINE,'#c9ae84'),.010)
        m.solid(-.62,-.38,.62,.38,-.3,1.6);m.pop()
    def g(m,X,Z,b):
        for i in range(4):niche_(m,-2.7+i*1.8,Z[0]+.62,b,i);table(m,-2.7+i*1.8,Z[0]+1.65,b,1.2,.7,.82,'#4a2018')
        table(m,0,.1,b,.7,.45,.52,'#4a2018');m.push(0,b+.52,.1);cens(m,.24);m.pop();[Na.candle(m,s*.9,.1,b,.9) for s in(1,-1)];m.box(-.8,b,.4,.8,b+.016,1.0,(MAT,'#c9b478'),.003,.6)
        rowx(m,X,(b,b+2.35),Z[1],lambda i:PO if i==1 else PL,.15);[m.box(X[i]+.12,b+2.35,Z[1]-.09,X[i+1]-.12,b+3.1,Z[1]+.09,(LIME,'#e9e0cc'),.004,.9) for i in range(3)]
    return pav(lod,1409,X,Z,.62,.64,2.72,.15,lambda s,i:None if s=='F' or(s in'RL' and i==(0 if s=='R' else 1)) else V_,'gab',.75,1.2,boards=[],steps=(('F',0,2.0),('F',-2.6,1.4),('F',2.6,1.4)),ceil=False,cl=[(x,1.1) for x in X[1:-1]],furn=g)
def bbk(lod):return Sg.kit(lod) # cooking house beside the women's court
def hwg(lod): # planted terraces behind the women's house, with the chimneys standing among the flowers
    m=Mesh(1410,lod);rg=m.rg;L=7.6
    for k in(0,1):
        z=-k*1.5;h=.55*(k+1);tier(m,-L,L,z-1.62 if k else z-1.5,z,h,.55*k if k else 0,rg,cap=.16) if 0 else None
        st2(m,-L,L,.55*k-.2,h,z,rg,big=False) if not lod else m.box(-L,.55*k-.2,z-.3,L,h,z,(GRAN,GR),0,2);m.box(-L,h-.10,z-.26,L,h+.02,z+.03,(GRAN,'#d8d0c2'),.02 if not lod else 0,.9,ax=0);m.solid(-L,z-.4,L,z,-1,h);m.quad([-L,h-.04,z-.2],[L,h-.04,z-.2],[L,h-.04,z-1.5],[-L,h-.04,z-1.5],(EARTH2,'#7d7050'),seg=.8 if not lod else 4)
    m.quad([-L,1.06,-1.7],[L,1.06,-1.7],[L,1.06,-3.6],[-L,1.06,-3.6],(EARTH2,'#7d7050'),seg=.8 if not lod else 4);m.floor(-L,-3.6,L,-1.5,1.08)
    for s in(1,-1):m.box(s*L-.14,-.4,-3.6,s*L+.14,1.10,.02,(GRAN,'#cfc6b8'),.02,.8)
    if not lod:
        for k,z in((0,-.85),(1,-2.35)):
            y=.52+k*.55
            for i,c in enumerate(('#c84a6a','#e8dce0','#b03050')):rowof(m,PEO(c,i),[(x+rg.normal(0,.12),y,z+rg.normal(0,.18)) for x in np.arange(-L+.6+i*.5,L-.4,1.55)],(.8,1.2))
            rowof(m,BUS(),[(x+rg.normal(0,.2),y,z-.35+rg.normal(0,.1)) for x in np.arange(-L+1.1,L-.6,2.4)],(.6,.95));rowof(m,proto(Hu.tuft,'tuft'),[(rg.uniform(-L+.2,L-.2),y,z+rg.uniform(-.45,.45)) for _ in range(46)],(.7,1.3))
        [oddstone_(m,x,.52,-.85) for x in(-2.6,3.3)]
    for x in(-4.6,4.6):Na.chim(m,x,-2.7,1.06,rg)
    return m
def oddstone_(m,x,y,z):m.push(x,y,z);Hu.oddstone(m,m.rg);m.pop()
def dol(lod): # garden before the men's house: a stone basin with lotus, a weathered rock, dwarf plants
    m=Mesh(1411,lod);rg=m.rg;m.box(-.75,-.2,-.5,.75,.62,.5,(GRAN,'#cdc4b6'),.05,.6);m.box(-.60,.42,-.36,.60,.632,.36,(GLAZE,'#1c2a22'),.01) if lod else [m.box(*q,(GRAN,'#d6cdc0'),.03,.5) for q in((-.75,.56,-.5,.75,.72,-.38),(-.75,.56,.38,.75,.72,.5),(-.75,.56,-.38,-.63,.72,.38),(.63,.56,-.38,.75,.72,.38))]
    m.quad([-.63,.66,.38],[.63,.66,.38],[.63,.66,-.38],[-.63,.66,-.38],(GLAZE,'#18241e'));m.solid(-.75,-.5,.75,.5,-.4,.8)
    if not lod:
        Hu.lotus_(m,[(x,.665,z) for x,z in((-.35,.1),(.0,-.12),(.32,.12),(.15,.2),(-.1,.22))],.17,.24);m.push(2.0,0,-.1,.3);Hu.oddstone(m,rg);m.pop();m.push(-2.1,0,.0);Hu.rock(m,rg,0,-.1,0,.62,1.1,.42,(GRAN,'#8e8c86'),5,.28);m.pop();m.solid(-2.6,-.4,-1.6,.4,-.3,1.)
        rowof(m,PEO('#c84a6a',0),[(-2.7,0,.3),(-1.5,0,.5)],(.8,1.1));rowof(m,BUS(),[(2.8,0,-.3),(-2.9,0,-.5)],(.6,.8));rowof(m,proto(Hu.tuft,'tuft'),[(rg.uniform(-3,3),0,rg.uniform(-.8,.8)) for _ in range(30)],(.7,1.2))
    return m
# ---- the minister's house
def srs(lod): # men's house of five bays
    X=bay(5,13.0,1.05);Z=np.array([-2.7,1.5,2.7])
    def f(s,i):
        if s=='F':return 'rail' if i==0 else None
        if s=='B':return {4:'rail',3:PO,2:W_,1:W_,0:V_}[i]
        q=i==(0 if s=='R' else 1);return ('rail' if s=='L' else None if q else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=X[3];mats(m,[(X[0]+1.2,-.6),(X[0]+1.2,.9),(X[1]+1.3,.4)],y);sdesk(m,X[0]+1.2,.15,y,0);Go.brazier(m,X[1]+.6,-.8,y);frack(m,X[1]+1.4,Z[0]+.3,y,2.0,1.6,4)
        Na.pscreen(m,c-.2,Z[0]+.4,k,['mun0','mun1','mun2','mun3','mun0','mun1'],.46,1.45);Na.seat(m,c-.2,Z[0]+1.1,k,0,'#3a4a5a','#b89a54',1.5,.8);sdesk(m,c-.2,Z[0]+1.95,k,PI);tobacco(m,c+1.2,-1.0,k,.5);bookrack(m,X[4]-.36,-.6,k,-PI/2,1.8,1.7,5);Hs.lampstand(m,c-1.5,-1.4,k);mats(m,[(c-.9,.6),(c+.6,.7)],k);Hs.quilt(m,X[4]+1.3,k,-2.1,0,['#4a6480','#d8c9a0'],w=.9);sdesk(m,X[4]+1.3,-.6,k,0)
    m=pav(lod,1412,X,Z,.45,.95,2.65,.15,f,'gab',.9,1.35,rooms=((X[2],X[4],Z[0],Z[1]),(X[4],X[5],Z[0],Z[1])),cl=[(x,Z[1]) for x in X[1:-1]],boards=[(X[0]+.1,Z[0]+.1,X[2]-.06,Z[2]-.08),(X[2]+.02,Z[1]+.06,X[5]-.1,Z[2]-.08)],inner=(('x',X[2],Z[0],Z[1],1),('z',Z[1],X[2],X[3],1),('z',Z[1],X[3],X[4],0),('z',Z[1],X[4],X[5],0)),steps=(('F',X[1]+1.3,2.0),),ceil=False,furn=g)
    if not lod:
        for i in(2,3,4):m.box(X[i]+.12,.95+2.29,Z[1]-.08,X[i+1]-.12,.95+3.0,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9)
    return m
def anl(lod): # women's house on a bent plan: kitchen wing to the west
    m=Mesh(1413,lod);rg=m.rg;t=.42;b=.90;hc=2.70;X=np.linspace(-7.0,7.0,6);Z=np.array([-2.6,1.7,2.7]);D=4.2;L=7.8;z0=2.75;tw=.30;bw=.34;cx=X[0]+D/2
    tier(m,-7.9,7.9,-3.4,3.6,t,0,rg,cap=.2);slabs(m,-7.5,-3.0,7.5,3.2,t,rg,.8);base(m,X[0]-.8,X[0]+D+.8,3.5,z0+L+.8,tw,rg)
    m.push(1.4,0,3.6);stairs(m,2.2,t,0,rg);m.pop();m.box(.7,t-.05,2.80,2.1,t+.24,3.2,(GRAN,'#dcd4c8'),.03,.6);m.floor(.7,2.6,2.1,3.2,t+.24)
    def f(s,i):
        if s=='F':return V_ if i==0 else None
        if s=='B':return {4:V_,3:W_,2:PO,1:PL,0:W_}[i]
        return None if i==(0 if s=='R' else 1) and s=='R' else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;h=zelkova(m,X[0]+.4,-.8,k,PI/2,1.4,1.1,'#8a4a2a');Hs.quilt(m,X[0]+.4,k+h,-.8,PI/2,['#7d3b40','#4a6480','#d8c9a0'],w=.9);Na.pscreen(m,X[1]+.2,Z[0]+.4,k,['peo0','peo1','peo2','peo3'],.46,1.4);Na.seat(m,X[1]+.2,Z[0]+1.1,k,0,'#7a3a54','#d8b04a',1.4,.75);sewing(m,X[1]-.9,.1,k);Go.brazier(m,X[1]+1.4,-.7,k);Hs.lampstand(m,X[1]-1.3,-1.6,k);Hs.soban(m,X[1]+1.6,.5,k,.2)
        ddj(m,X[2]+.75,Z[0]+.5,y);[Na.jar_(m,X[2]+.5+i*.45,Z[0]+.42,.30,y+.97) for i in range(2)];shelfstack(m,X[2]+1.8,Z[0]+.45,y,0,5);table(m,X[3]+1.3,Z[0]+.45,y,1.5,.5,.70,'#5a3018');mats(m,[(X[3]-.4,.2),(X[3]+1.,.4)],y);loom(m,X[3]+1.9,-.6,y,-PI/2) if 0 else None
        Hs.quilt(m,X[4]+.8,k,-2.0,0,['#e4dcc6','#6a7f9c','#c8b088'],w=.8);mats(m,[(X[4]+1.4,.3)],k);sdesk(m,X[4]+1.6,-.7,k,0);Hs.lampstand(m,X[4]+.5,-.8,k)
    pav(lod,1413,X,Z,t,b,hc,.15,f,'gab',ov=1.35,boards=[(X[1]+.1,Z[1]+.06,X[5]-.1,Z[2]-.08),(X[2]+.06,Z[0]+.08,X[4]-.06,Z[1]-.02)],ceil=False,ground=False,furn=g,m=m,cl=[(x,Z[1]) for x in X[1:5]],rooms=((X[0],X[2],Z[0],Z[1]),(X[4],X[5],Z[0],Z[1])),
     inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[1],X[2],1),('x',X[2],Z[0],Z[1],0),('x',X[4],Z[0],Z[1],0),('z',Z[1],X[4],X[5],0)))
    if not lod:
        for i in range(5):m.box(X[i]+.12,b+hc-.40,Z[1]-.08,X[i+1]-.12,b+hc+.38,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) if i not in(2,3) else m.box(X[i]+.12,b+hc-.10,Z[1]-.12,X[i+1]-.12,b+hc+.28,Z[1]+.12,(BEAM,'#8a6e52'),.01,.8,ax=0)
        for x in X[2:5]:beamz(m,Z[0]+.1,Z[1]-.1,b+hc-.10,x,.38,.26,'beam')
    def kw(m,X,Z,b):stove(m,X[1]-.3,Z[0]+.85,b,m.rg);[Na.jar_(m,X[0]+.5+i*.6,Z[1]-.55,.58,b) for i in range(2)];table(m,X[1]+.7,.6,b,1.3,.6,.72,'#7a5236');rowsoban(m,[(X[1]+.6,.6,0)],b+.72);Hs.quilt(m,X[2]+.8,b+.013,Z[0]+.5,0,['#8a8a80','#c8b890'],w=.8);mats(m,[(X[2]+1.4,.3)],b+.013)
    wing(m,lod,1414,cx,z0,L,D,3,3.2,tw,bw,2.85,.13,lambda s,i:None if s=='L' else ({2:OP,1:BR_,0:D_}[i] if s=='B' else (BR_ if i==0 and s=='F' else V_)),ov=1.05,boards=[],steps=(),furn=kw,rooms=((L/6,L/2,-D/2,D/2),),inner=(('x',L/6,-D/2,D/2,0),))
    return m
# ---- the scholar's house of brick
def adobe(m,x0,x1,y0,y1,z,rg,sg,c,holes): # face of large sun-dried bricks in clay joints, cut round the openings (a,b,ya,yb)
    H=[(a if sg>0 else -c_,c_ if sg>0 else -a,p,q) for a,c_,p,q in holes];X0,X1=(x0,x1) if sg>0 else(-x1,-x0);m.push(0,0,z,0 if sg>0 else PI)
    q_=X0;cuts=sorted(H) # backing in pieces
    def back(a,b,p,q):
        if b-a>.01 and q-p>.01:m.box(a,p,-.12,b,q,0,(EARTHW,'#c4b497' if not m.lod else '#a8977c'),0,.8,ax=0,skip='z-')
    for a,b,p,q in cuts:back(q_,a,y0,y1);back(a,b,y0,p);back(a,b,q,y1);q_=b
    back(q_,X1,y0,y1)
    if m.lod:m.pop();return
    br=proto(lambda q:q.box(-.5,-.5,0,.5,.5,.016,(EARTHW,'#ffffff'),.012,1.4,skip='z-'),'adobe');O=[];C=[];T_=[];n=max(1,int(round((y1-y0)/.135)));h=(y1-y0)/n;k=max(1,int(round((X1-X0)/.36)));w=(X1-X0)/k
    for r in range(n):
        E=[X0+i*w for i in range(k+1)] if r%2 else [X0]+[X0+(i+.5)*w for i in range(k)]+[X1];y=y0+(r+.5)*h
        for p,q in zip(E[:-1],E[1:]):
            P_=[(p,q)]
            for a,b,ya,yb in H:
                if ya-h*.4<y<yb+h*.4:P_=[t for u,v in P_ for t in((u,min(v,a)),(max(u,b),v)) if t[1]-t[0]>.05]
            for u,v in P_:O.append(((u+v)/2,y,0));T_.append(np.diag([v-u-.018,h-.016,1]));C.append(np.array(c)*rg.uniform(.80,1.12)*np.array([1,rg.uniform(.97,1.02),rg.uniform(.92,1.05)]))
    m.scatter(br,np.array(T_),np.array(O),tint=.02,cols=np.array(C));m.pop()
def brickwall(m,x0,x1,y0,y1,z,holes=(),t=.30,c=(.60,.52,.41)): # wall of sun-dried brick, both faces laid. z: middle
    adobe(m,x0,x1,y0,y1,z+t/2,m.rg,1,c,holes);adobe(m,x0,x1,y0,y1,z-t/2,m.rg,-1,c,holes);q_=x0
    for a,b,ya,yb in sorted(holes)+[(x1,x1,0,0)]:
        if a>q_:m.box(q_,y0,z-t/2+.01,a,y1,z+t/2-.01,(EARTHW,'#a08c70'),0,.6);m.solid(q_,z-t/2,a,z+t/2,y0-1,y1)
        if b>a and ya>y0+.02:m.box(a,y0,z-t/2+.01,b,ya,z+t/2-.01,(EARTHW,'#a08c70'),0,.6);m.solid(a,z-t/2,b,z+t/2,y0-1,ya)
        if b>a and yb<y1-.02:m.box(a,yb,z-t/2+.01,b,y1,z+t/2-.01,(EARTHW,'#a08c70'),0,.6)
        q_=b
def brk(lod): # Gyesan-chodang: brick walls in the Chinese manner, an upper room at the west end with windows on three sides
    m=Mesh(1415,lod);rg=m.rg;t=.40;b=.42;W=5.0;x0,x1,x2=-5.0,-1.6,4.8;d=W/2;h1=2.75;h2=5.25
    tier(m,x0-.8,x2+.8,-d-.8,d+1.0,t,0,rg,cap=.2);slabs(m,x0-.4,-d-.4,x2+.4,d+.6,t,rg,.7);m.push(1.6,0,d+1.0);stairs(m,2.4,t,0,rg);m.pop()
    m.floor(x0,-d,x2,d,b);ftile(m,x0+.2,-d+.2,x2-.2,d-.2,b)
    G_=(FINE,'#8a6a48')
    def opn(xa,xb,y0,y1,z,kind): # frame and leaves in a wall opening
        Hs.door2(m,xa+.08,xb-.08,y0+.08,y1-.08,z,.9 if kind=='o' else 0,board=.3 if y1-y0>1.6 else 0) if not lod else m.box(xa,y0,z-.05,xb,y1,z+.05,(HANJI,'#e2dac6'),0,1)
    def wallx(xa,xb,y0,y1,z,ops): # wall along x with openings (a,b,ya,yb,kind)
        brickwall(m,xa,xb,y0,y1,z,[(a,c,ya,yb+.10) for a,c,ya,yb,k in ops])
        for a,c,ya,yb,k in ops:m.box(a-.18,yb,z-.17,c+.18,yb+.10,z+.17,G_,.008,.7,ax=0);opn(a,c,ya,yb,z,k)
    def wallz(x,za,zb,y0,y1,ops):m.push(x,0,0,PI/2);wallx(-zb,-za,y0,y1,0,[(-c,-a,ya,yb,k) for a,c,ya,yb,k in ops][::-1]);m.pop()
    B1=b+h1
    wallx(x0+.15,x1,b,b+h2,d-.15,[(-4.1,-2.5,b+.85,b+2.1,'w')]) if 0 else None
    # tower
    y2=b+2.95
    wallx(x0,x1,b,y2+.75,d-.15,[(-4.1,-2.5,b+.9,b+2.2,'w')]);wallx(x0,x1,b,y2+.75,-d+.15,[]);wallz(x0+.15,-d+.3,d-.3,b,y2+.75,[(-.6,.7,b+1.0,b+2.1,'w')]);wallz(x1-.15,-d+.3,d-.3,b,b+2.75,[(.2,1.3,b,b+2.1,'o')]);wallz(x1-.15,-d+.3,d-.3,b+2.75,y2+.75,[])
    # upper windows between posts
    yt=b+h2
    for x in(x0+.15,x1-.15):
        for z in(-d+.15,d-.15):m.box(x-.11,y2+.75,z-.11,x+.11,yt,z+.11,G_,.012,.6)
    for sg,z in((1,d-.15),(-1,-d+.15)):
        m.box(x0,y2+.75,z-.10,x1,y2+.85,z+.10,G_,.008,.7,ax=0);m.box(x0,yt-.18,z-.10,x1,yt,z+.10,G_,.008,.7,ax=0)
        n=3;E=np.linspace(x0+.26,x1-.26,n+1)
        [m.box(e-.03,y2+.8,z-.05,e+.03,yt-.1,z+.05,G_,.006,.7) for e in E]
        for i in range(n):
            if sg>0 and i==1:continue
            a_,c_=(E[i]+.02,E[i+1]-.02) if sg>0 else (-E[i+1]+.02,-E[i]-.02);m.push(0,0,z,0 if sg>0 else PI);Hs.leaf(m,a_,y2+.86,c_,yt-.19,0) if not lod else m.box(a_,y2+.86,-.03,c_,yt-.19,.03,(HANJI,'#e2dac6'),0,1);m.pop()
    for sg,x in((-1,x0+.15),(1,x1-.15)):
        m.push(x,0,0,-PI/2 if sg<0 else PI/2);m.box(-d+.2,y2+.75,-.10,d-.2,y2+.85,.10,G_,.008,.7,ax=0);m.box(-d+.2,yt-.18,-.10,d-.2,yt,.10,G_,.008,.7,ax=0);E=np.linspace(-d+.28,d-.28,5);[m.box(e-.03,y2+.8,-.05,e+.03,yt-.1,.05,G_,.006,.7) for e in E];[Hs.leaf(m,E[i]+.02,y2+.86,E[i+1]-.02,yt-.19,0) if not lod else m.box(E[i],y2+.86,-.03,E[i+1],yt-.19,.03,(HANJI,'#e2dac6'),0,1) for i in range(4)];m.pop()
    m.box(x0+.3,b+2.70,-d+.3,x1-.3,y2-.04,-d+3.6,(PLANK,'#9a7850'),.004,.7,ax=0) if 0 else None
    for q in np.arange(-d+.4,d-.3,.62):m.box(x0+.3,y2-.24,q-.07,x1-.3,y2-.07,q+.07,G_,.008,.7,ax=0) if not(.7<q<2.0) else None
    X0,X1=x0+.3,x1-.3
    for z0_,z1_ in((-d+.3,.62),):umaru(m,X0,z0_,X1,z1_,y2) if not lod else m.box(X0,y2-.05,z0_,X1,y2,z1_,(PLANK,'#8a6a48'),0,1);m.floor(X0,z0_,X1,z1_,y2)
    m.box(X0,y2-.05,2.02,X1,y2,d-.3,(PLANK,'#9a7850'),.004,.7,ax=0);m.floor(X0,2.02,X1,d-.3,y2) # the strip beyond the stair
    n=11 # stair up to the loft along the front wall
    for i in range(n):y=b+(i+1)*2.95/(n+1);x=X1-.15-i*.18;m.box(x-.15,y-.04,.72,x+.12,y,1.95,(PLANK,'#9a7850'),.006,.7);m.floor(x-.2,.68,x+.14,1.98,y) # as steep as a ladder
    m.floor(X0,.6,X0+.80,2.05,y2);m.box(X0,y2-.05,.6,X0+.76,y2,2.05,(PLANK,'#9a7850'),.004,.7)
    [m.beam([X1,b,z],[X0+.74,y2-.05,z],.05,.24,G_,bv=.006) for z in(.68,1.98)];nangan(m,(X0+.86,.64),(X1,.64),y2,.55) if not lod else None
    # lower rooms: an open brick-floored bay with an arch, and the heated room
    xm=2.0
    wallx(x1,x2,b,B1,-d+.15,[(-.4,.9,b+.9,b+2.1,'w'),(2.6,4.0,b+.9,b+2.1,'w')]);wallz(x2-.15,-d+.3,d-.3,b,B1,[(-.7,.7,b+.8,b+2.1,'w')])
    wallx(xm,x2,b,B1,d-.15,[(2.6,4.1,b+.45,b+2.2,'o')]);wallx(x1,xm,b,B1,d-.15,[(-.9,1.2,b,b+2.3,'n')] if 0 else [(-.75,1.05,b,b+2.25,'o')]);wallz(xm,-d+.3,d-.3,b,B1,[(.3,1.4,b+.45,b+2.1,'o')])
    for q in((x1,x2,-d+.02),(x1,x2,d-.02)):m.box(q[0],B1,q[2]-.14,q[1],B1+.18,q[2]+.14,G_,.01,.8,ax=0)
    for sg in(1,-1):m.box(x1,B1+.17,sg*(d-.15)-.09,x2,B1+.58,sg*(d-.15)+.09,(EARTHW,'#b3a184'),0,.7,ax=0);m.box(x0+.05,yt+.17,sg*(d-.15)-.08,x1-.05,yt+.58,sg*(d-.15)+.08,(EARTHW,'#b3a184'),0,.7,ax=0)
    c=(x1+x2)/2;m.push(c+.1,0,0);r=_gb(m,x2-x1-.2,W-.3,B1+.36,.62,.18,(0,1),slope=.62);m.pop()
    for s,on in((1,1),(-1,0)): # brick gable carried up to the tiles
        if on and not lod:z=np.linspace(-d+.15,d-.15,11);tp=r.S(np.full(11,x2-c-.25),z,np.abs(z)/r.B)[:,1]-.24;m.push(x2-.15,0,0,PI/2);m.poly([(-d+.15,B1-.02),(d-.15,B1-.02)]+[(-a if 0 else a,max(B1,h_)) for a,h_ in zip(z[::-1],tp[::-1])],.28,(EARTHW,'#8c7a60'),0);m.pop()
    cx=(x0+x1)/2;m.push(cx,0,0);[m.box(x0-cx,yt,s*(d-.15)-.12,x1-cx,yt+.18,s*(d-.15)+.12,G_,.01,.8,ax=0) for s in(1,-1)];_gb(m,x1-x0-.1,W-.3,yt+.36,.85,.45,slope=.62);m.pop()
    if not lod:
        # heated room with raised papered floor
        k=b+.45;m.box(xm+.15,b,-d+.3,x2-.3,k-.004,d-.3,(HANJI,'#cfae6c'),.004,1.);m.floor(xm+.15,-d+.3,x2-.3,d-.3,k);sheets(m,xm+.16,x2-.31,-d+.31,d-.31,k);k+=.013
        sdesk(m,3.3,-1.2,k,0);Na.seat(m,3.3,-1.85,k,0,'#4a5648','#a89a68',1.2,.65);bookrack(m,x2-.55,.9,k,-PI/2,1.4,1.6,5);bookrack(m,2.45,-1.5,k,PI/2,1.2,1.5,4);Hs.lampstand(m,4.1,-1.7,k);tobacco(m,2.7,.2,k,1.2);mats(m,[(3.4,.6)],k);Hs.quilt(m,2.6,k,1.8,0,['#4a6480','#d8c9a0'],w=.8)
        # brick-floored bay: a high table and stools in the Chinese manner
        table(m,.2,-1.1,b,1.6,.75,.80,'#4a2418');[m.lathe([(0,.45),(.16,.45),(.17,.42),(.13,.38),(.17,.20),(.13,.03),(.15,0)],(FINE,'#5a2c1c'),16,x,b,z) for x,z in((-.9,-1.0),(1.3,-1.0),(.2,-.2))];files(m,-.4,.5,-1.2,b+.80,h=.24);m.lathe([(.04,0),(.06,.03),(.075,.10),(.05,.17),(.03,.21),(.035,.23),(.022,.22),(0,.1)],(GLAZE,'#7c98a4'),18,.75,b+.80,-1.05);bookrack(m,1.4,-d+.55,b,0,.9,1.7,5) if 0 else None
        [m.box(-1.1+i*.55,b+1.0,-d+.32,-.75+i*.55,b+1.9,-d+.335,(HANJI,'#e8dcc0'),.002) for i in(3,4)]
        # loft: books by the window
        k=y2+.006;sdesk(m,-3.3,-1.3,k,PI);mats(m,[(-3.3,-.6),(-2.4,-.3)],k);bookrack(m,X1-.3,-1.3,k,-PI/2,1.5,.75,2);files(m,X0+.1,X0+.8,-2.0,k,h=.4);Hs.lampstand(m,-4.2,-1.6,k)
        board_(m,'s:桂山艸堂',.36,B1+.02,d+.10,.16);m.push(0,0,-.10);board_(m,'s:叢桂書塾',.34,y2+.35,d+.12,.12) if 0 else None;m.pop()
        m.push((x0+x1)/2,0,0);board_(m,'s:叢桂書塾',.34,y2+.42,d+.02,.10);m.pop()
    return m
# ---- royal observatory (Gwansanggam)
def gcd(lod): # the platform: about 4.2 m high, 2.8 by 2.5 on top, a stone rail round it, a stone stand for the instrument in the middle
    m=Mesh(1416,lod);rg=m.rg;A,B=1.40,1.25;H=4.2
    for a,L,o in((0,A,B),(PI,A,B),(PI/2,B,A),(-PI/2,B,A)):
        m.push(0,0,0,a)
        if lod:m.poly([(-L-.12,-.8),(L+.12,-.8),(L,H),(-L,H)],.1,(GRAN,'#b8b0a2'),0) if 0 else m.box(-L-.05,-.8,o-.3,L+.05,H,o+.05,(GRAN,'#b8b0a2'),0,1)
        else:
            y=-.5;k=0
            while y<H-.18:
                h=min(rg.uniform(.42,.60),H-.16-y);h=H-.16-y if H-.16-y-h<.3 else h;e=.14*(1-max(y,0)/H);q=-L-e
                while q<L+e-.02:l=min(rg.uniform(.55,1.05),L+e-q);l=L+e-q if L+e-q-l<.3 else l;m.box(q+.005,y+.005,o-.35,q+l-.005,y+h-.005,o+e+rg.normal(0,.008),(GRAN,lin('#b4aa9a')*rg.uniform(.82,1.08)),.02,.7);q+=l
                y+=h;k+=1
        m.pop()
    m.box(-A-.10,H-.16,-B-.10,A+.10,H,B+.10,(GRAN,'#c0b7a8'),.025 if not lod else 0,.7);m.solid(-A-.1,-B-.1,A+.1,B+.1,-1,H-.4);m.floor(-A,-B-.14,A,B,H)
    for a,L,o,op in((0,A,B,0),(PI,A,B,1),(PI/2,B,A,0),(-PI/2,B,A,0)): # low rail of posts and slabs, open where the steps arrive
        m.push(0,H,0,a);[m.box(q-.09,0,o-.17,q+.09,.78,o+.01,(GRAN,'#c4bbac'),.02,.6) for q in(-L+.09,L-.09)]
        if not op:m.box(-L+.18,.40,o-.14,L-.18,.52,o-.02,(GRAN,'#c4bbac'),.02,.7,ax=0);m.box(-.10,0,o-.14,.10,.40,o-.02,(GRAN,'#c4bbac'),.02,.6);m.solid(-L,o-.2,L,o,-.2,.9)
        m.pop()
    m.push(0,H,0);m.box(-.42,0,-.32,.42,.74,.32,(GRAN,'#cdc4b6'),.03,.5);m.solid(-.45,-.35,.45,.35,-.2,.8)
    # a small bronze quadrant set out for the night's watch
    if not lod:
        c=(BRONZE,'#8a6a40');m.box(-.24,.74,-.18,.24,.79,.18,c,.01);t=np.linspace(0,2*PI,33);m.tube(np.c_[np.cos(t)*.22,1.14+np.sin(t)*.22,0*t],.012,c,7,cap=False);m.tube(np.c_[np.cos(t)*.20,1.14+0*t,np.sin(t)*.20],.010,c,7,cap=False);m.tube([[0,.79,0],[0,.92,0]],.022,c,9);m.tube([[-.17,1.03,-.10],[.17,1.27,.10]],.008,c,6)
    m.pop()
    n=14;run=.34;w=.62 # stone steps on the north side
    for i in range(n):y=H-(i+1)*H/(n+1);z=-B-.10-i*run;m.box(-w,-.6 if not lod else -.3,z-run,w,y,z+.02,(GRAN,lin('#b8ae9e')*rg.uniform(.88,1.05)),.02 if not lod else 0,.7);m.floor(-w,z-run,w,z,y);m.solid(-w-.1,z-run,-w,z,-1,y+.9);m.solid(w,z-run,w+.1,z,-1,y+.9)
    return m
def gsh(lod): # hall of the observatory: charts, calendars and the water clock's reckoners
    X=bay(5,14.0,1.1)
    def globe(m,x,z,y):
        c=(FINE,'#5a2418');[m.box(x+s*.42-.04,y,z+q*.42-.04,x+s*.42+.04,y+.72,z+q*.42+.04,c,.008,.5) for s in(1,-1) for q in(1,-1)];t=np.linspace(0,2*PI,33);m.tube(np.c_[x+np.cos(t)*.52,y+.74+0*t,z+np.sin(t)*.52],.035,c,8,cap=False);a=np.linspace(-PI/2,PI/2,14);m.lathe([(math.cos(q)*.42,.76+math.sin(q)*.42) for q in a[::-1]],(FINE,'#2a3a4a'),28,x,y,z);m.tube(np.c_[x+np.cos(t)*.47,y+.76+np.sin(t)*.47,z+0*t],.012,(BRONZE,'#a08a50'),7,cap=False);m.tube(np.c_[x+np.cos(t)*.425,y+.76+np.sin(t)*.17,z+np.sin(t)*.39],.006,(BRONZE,'#c8a860'),5,cap=False);m.solid(x-.5,z-.5,x+.5,z+.5,y-1,y+1.2)
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;globe(m,X[1]+1.0,-1.0,y);m.push(0,b+1.35,Z[0]+.20);m.box(-.86,-.98,-.02,.86,.98,.0,(FINE,'#4a2418'),.008);art(m,[-.80,-.92,.004],[.80,-.92,.004],[.80,.92,.004],[-.80,.92,.004],'t:sky',seg=9);m.pop();table(m,0,.3,y,1.8,.8,.34,'#6a3420');files(m,-.8,.1,.2,y+.34,h=.13);[m.box(.2+i*.22,y+.342,.05,.38+i*.22,y+.346,.55,(HANJI,'#f0e8d4'),.001) for i in range(3)];mats(m,[(0,-.6),(-1.3,.4),(1.3,.4)],y);frack(m,X[3]+1.2,Z[0]+.35,y,2.2,1.8,5);frack(m,X[1]+2.6,Z[0]+.35,y,1.1,1.8,5);[Hs.lampstand(m,s*1.35,-.35,y) for s in(1,-1)]
        sdesk(m,X[0]+1.3,-.6,k,0);mats(m,[(X[0]+1.3,-1.4)],k);Hs.quilt(m,X[0]+.7,k,1.2,0,['#7a8aa0','#c8b890'],w=.8);sdesk(m,X[4]+1.3,-.6,k,0);mats(m,[(X[4]+1.3,-1.4)],k);bookrack(m,X[5]-.4,.4,k,-PI/2,1.4,1.5,4);Hs.lampstand(m,X[4]+.5,-1.,k)
    return pav(lod,1417,X,[-2.8,2.8],.55,.98,2.75,.16,lambda s,i:(DO if i in(1,3) else None if i==2 else D_) if s=='F' else (V_ if i in(0,2,4) else W_) if s=='B' else W_,'gab',.95,1.35,rooms=((X[0],X[1],-2.8,2.8),(X[4],X[5],-2.8,2.8)),inner=(('x',X[1],-2.8,2.8,0),('x',X[4],-2.8,2.8,0)),boards=[(X[1]+.06,-2.7,X[4]-.06,2.7)],sign='s:觀象監',sh=.52,steps=(('F',0,2.4),),ceil=False,furn=g)
def gis(lod):return Na.gi(lod) # rain gauge, hollow sundial, wind streamer
# ---- small dwellings
def hsm(lod): # tiled house of an interpreter or clerk with its walled yard, as beside Jongno; from afar only walls and roofs
    if not lod:return Hs.build(lod)
    m=Mesh(1419,1);T=(BEAM,'#a48c70')
    for x0,x1,z0,z1,h in((-4.2,5.8,-5.85,-1.95,2.95),(-5.9,-2.75,-1.95,4.9,2.75)):
        m.box(x0-.4,-.3,z0-.4,x1+.4,.36,z1+.5,(GRAN,'#b4a99a'),0,1);m.box(x0,.36,z0,x1,.85,z1,(EARTHW,'#b0a090'),0,1);m.box(x0+.02,.85,z0+.02,x1-.02,h,z1-.02,(LIME,'#ded4c0'),0,1);m.box(x0-.02,h-.2,z0-.03,x1+.02,h,z1+.03,T,0,1);[m.box(x-.09,.3,z1-.08,x+.09,h,z1+.05,T,0,1) for x in np.arange(x0,x1+.1,(x1-x0)/round((x1-x0)/2.4))]
    m.push(.8,0,-3.9);_gb(m,10.0,3.9,3.12,1.0,.45);m.pop();m.push(-4.32,0,1.2,PI/2);_gb(m,7.4,3.15,2.95,.9,.35);m.pop();m.solid(-4.4,-6,5.9,-1.9,-1,3);m.solid(-6,-2,-2.7,5,-1,3)
    for x0,z0,x1,z1 in((-6.9,-6.9,6.9,-6.6),(-6.9,-6.9,-6.6,7.),(6.6,-6.9,6.9,7.),(-6.9,6.7,.5,7.),(3.2,6.7,6.9,7.)):m.box(x0,-.4,z0,x1,1.75,z1,(EARTHW,'#a89a86'),0,1);m.box(x0-.18,1.75,z0-.18,x1+.18,1.95,z1+.18,(CLAY,'#8a8a88'),0,1);m.solid(x0,z0,x1,z1,-1,1.9)
    return m
def hct(lod): # thatched cottage: kitchen and two rooms
    def f(m,X,d,b):Nd.f_home(m,X,d,b)
    return Nd.cho(lod,1420,[-3.8,-1.2,1.3,3.8],2.8,lambda s,i:{'F':['K','D','D'],'B':['M','W','M']}.get(s,['M'])[i],f,part=((1,0),(2,0)),paper=((1,2),(2,3)),maru=((1,3),),col='#a89262')
def hcs(lod):return Nd.cho(lod,1421,[-2.6,.1,2.6],2.7,lambda s,i:{'F':['K','D'],'B':['M','W']}.get(s,['M'])[i],Nd.f_home,part=((1,0),),paper=((1,2),),maru=((1,2),),col='#9c8a66',R=1.25)
def fnc(lod): # fence of brushwood, five metres
    m=Mesh(1422,lod);rg=m.rg;c=(PLANK,'#8a7254')
    if lod:m.box(-2.5,-.1,-.05,2.5,1.45,.05,(MAT,'#8a7450'),0,.8)
    else:
        def tw(q):q.tube([[0,0,0],[.02,.5,.01],[-.01,1.,.0],[.03,1.5,.02]],[.012,.011,.008,.003],(PLANK,'#ffffff'),5)
        X=np.arange(-2.48,2.5,.035);m.scatter(proto(tw,'twig'),np.array([rotm(rg.uniform(0,6),rg.normal(0,.04),rg.normal(0,.05))*rg.uniform(.82,1.1) for _ in X]),np.array([(x,-.1,rg.normal(0,.025)) for x in X]),tint=.2,cols=[lin(['#8a7254','#7a6448','#9a8260'][int(rg.integers(3))]) for _ in X])
        for y in(.45,1.05):[m.tube([[-2.5,y,s*.045],[0,y+.02,s*.05],[2.5,y,s*.045]],.014,(MAT,'#a89060'),5) for s in(1,-1)]
    [m.tube([[x,-.4,0],[x,1.6,.0]],.045,c,7) for x in(-2.42,0,2.42)];m.solid(-2.5,-.1,2.5,.1,-.5,1.5);return m
def vgt(lod): # vegetable beds: radish, cabbage, spring onions, a row of red peppers on canes
    m=Mesh(1423,lod);rg=m.rg
    for i in range(5):
        x=-3.2+i*1.6;m.grid(np.array([[[x+u,.16*max(0,1-(abs(u)/.62)**3)-.03,z] for u in(-.62,-.45,0,.45,.62)] for z in np.linspace(-3,3,5 if lod else 13)]),np.array([[[u,z] for u in(-.62,-.45,0,.45,.62)] for z in np.linspace(-3,3,5 if lod else 13)])/1.6,(EARTH2,'#7a6448'),flip=True)
        if lod:m.box(x-.4,.1,-2.8,x+.4,.28,2.8,(CLOTH,'#5a7a3c'),0,1);continue
        if i in(0,3):rowof(m,leafball('cab',34,.20,.22,'#7a9a4a',flat=.6),[(x+s*.26,.10,z+rg.normal(0,.04)) for s in(1,-1) for z in np.arange(-2.7,2.8,.46)],(.8,1.15))
        elif i==1:
            def on(q):[q.tube([[0,0,0],[math.cos(a)*.04,.2,math.sin(a)*.04],[math.cos(a)*.10,.38,math.sin(a)*.10]],[.010,.009,.002],(CLOTH,'#5a8a44'),5) for a in np.arange(5)*1.257]
            rowof(m,proto(on,'pajuk'),[(x+s*.17,.13,z+rg.normal(0,.03)) for s in(-2,0,2) for z in np.arange(-2.8,2.85,.22)],(.8,1.2))
        elif i==2:rowof(m,leafball('mucheong',26,.16,.24,'#5a8a3c',flat=1.1),[(x+s*.27,.10,z+rg.normal(0,.03)) for s in(1,0,-1) for z in np.arange(-2.7,2.8,.34)],(.7,1.1))
        else:
            O=[(x+s*.24,.10,z+rg.normal(0,.03)) for s in(1,-1) for z in np.arange(-2.6,2.7,.52)];rowof(m,leafball('gochu',40,.22,.13,'#3f7034','#c02c1c',0,1.4),O,(.85,1.1));[m.tube([[a+.03,0,c],[a+.03,.95,c]],.008,(FINE,'#a08c58'),5) for a,_,c in O[::2]]
    return m
# ---- the white pine, brought from Peking long before and already old
def bsp(lod):
    m=Mesh(1424,lod);rg=np.random.default_rng(23);W_=(LIME,'#b3c8de')
    def limb(P,r,n):
        m.tube(P,r,W_,n,seg=1.2)
    tips=[]
    P=lambda *q:np.array(q,float)
    n=14 if not lod else 7
    # one short foot, two trunks leaning apart
    limb(P([0,-.4,0],[0,.35,0],[.05,1.0,0]),[.62,.52,.44],n)
    T1=P([.05,.9,0],[-.45,2.6,.1],[-1.1,5.0,.2],[-1.5,7.6,.0],[-1.7,10.2,.2],[-1.6,12.4,.1]);T2=P([.05,.9,0],[.65,2.4,-.1],[1.5,4.6,-.1],[2.0,7.2,.2],[2.4,9.6,.1],[2.4,11.6,.2])
    limb(T1,[.40,.36,.30,.23,.15,.05],n);limb(T2,[.38,.34,.28,.21,.13,.05],n)
    for T,sg in((T1,-1),(T2,1)):
        for k in range(15):
            u=.36+.62*(k+.5)/15;q=u*(len(T)-1);i=min(int(q),len(T)-2);o=T[i]*(1-q+i)+T[i+1]*(q-i);a=k*2.399+(.3 if sg>0 else 0);L=(3.5-2.5*(u-.36)/.62)*rg.uniform(.8,1.15);d=P([math.cos(a),0,math.sin(a)][0],0,math.sin(a));d[0]+=sg*.35;d/=np.linalg.norm(d);up=rg.uniform(.05,.35)
            B=np.stack([o,o+d*L*.35+[0,L*(up*.5),0],o+d*L*.7+[0,L*up*.9,0],o+d*L+[0,L*(up*1.25),0]]);limb(B,[.10*(1.2-u),.07*(1.2-u)+.012,.035,.012],6 if not lod else 4)
            for f in(.45,.62,.78,.92,1.0):
                c=o+d*L*f+[0,L*up*1.1*f,0]
                for s in range(3 if not lod else 2):tips.append(c+rg.normal(0,.30,3)*[1,.45,1]*(.6+.5*L/3)+[0,.10,0])
    def tuft(q):
        r_=np.random.default_rng(3)
        for i in range(26 if lod else 62):
            z=r_.uniform(-.25,1);a=r_.uniform(0,6.283);s=math.sqrt(max(0,1-z*z));d=P(s*math.cos(a),z*.8,s*math.sin(a));o=d*r_.uniform(.0,.18);w=.009 if not lod else .022;l=r_.uniform(.26,.42);v=np.cross(d,r_.normal(size=3));v/=np.linalg.norm(v)+1e-9
            q.quad(list(o-v*w),list(o+v*w),list(o+d*l+v*w*1.5),list(o+d*l-v*w*1.5),(CLOTH,'#ffffff'));q.quad(list(o-v*w),list(o+d*l-v*w*1.5),list(o+d*l+v*w*1.5),list(o+v*w),(CLOTH,'#ffffff'))
    tips=np.array(tips);m.scatter(proto(tuft,'bspin%d'%lod),np.array([rotm(rg.uniform(0,6.28),rg.normal(0,.25),rg.normal(0,.25))*rg.uniform(1.1,1.75)*(1.25 if lod else 1) for _ in tips]),tips,tint=.16,cols=[lin(['#6f9462','#7fa36e','#61875a'][int(rg.integers(3))]) for _ in tips])
    if not lod: # the bark flakes off in plates and leaves chalk-white and grey-green spots
        pass
    m.solid(-.6,-.6,.6,.6,-1,3);return m
def cng(lod): # small stepping stone path, six metres
    return Yu.plt(lod)
# ---- ground of the yards. Frames: m mansion, y minister, p scholar, o observatory, c small houses
GY=dict(ya=lambda l:earth(1430,[(-28,-6.6,47,45),(8.7,-43,47,-6.6),(-42,-33,-12,-6.6),(23,-65,41,-43)],0,-5),yc=lambda l:earth(1432,[(-40,-22,41,27),(14.5,-36,33.5,-22)]),yd=lambda l:earth(1433,[(-24,-20,8,22),(8,-20,24,2)]),ye=lambda l:earth(1434,[(-28,-22,28,16)]),yf=lambda l:earth(1435,[(-22,-17,24,20)]))
def ws_(l):return wlf(l,2.5)
KIND=dict(hgt=hgt,rks=rks,rgs=rgs,ra=Yu.ra,rb=Yu.rb,rc=Yu.rc,rd=Yu.rd,rg=Yu.rg_,rf=Yu.rf,srm=srm,anm=anm,byd=byd,sdg=sdg,bbk=bbk,hwg=hwg,dol=dol,srs=srs,anl=anl,brk=brk,gcd=gcd,gsh=gsh,gis=gis,hsm=hsm,hct=hct,hcs=hcs,fnc=fnc,vgt=vgt,bsp=bsp,cng=cng,
 smg=lambda l:gt(l,1425,5.8,2.6,.36,2.65,(1,),1.05,r=.15),hym=lambda l:og(l,1426,2.5,2.55,.15,None,None,.14,1.5,ov=.55),wel=Jo.well,jng=Na.jang,wod=wood,hit=Yu.hit,w10=lambda l:wlf(l,10.),w5=lambda l:wlf(l,5.),w2=ws_,**GY)
RAW=set(GY)|{'gcd','gis','hsm','hct','hcs','fnc','vgt','bsp','cng','wel','jng','wod','hit','hwg','dol'}
KEEP=Sg.KEEP+tuple(Yu.KP)+('badukdol','twig','bspin0','bspin1','jangjar','adobe')
def build(kind='srm',lod=0): # all timber here is bare: paint was for palaces, temples and offices
    m=(Yu.slim(KIND[kind]) if kind in('ra','rb','rc','rd','rg','rf','rks','rgs','w10','w5','w2','hgt') else KIND[kind])(lod)
    if kind in RAW:return m
    plain(m);W_=np.array(lin('#f1ecdf'))
    for c in m.c: # ridges of stacked tiles: white plaster was for palaces
        k=(c[:,3]==LIME)&(np.abs(c[:,:3]/np.maximum(c[:,:1],1e-6)-W_/W_[0]).max(1)<.012);c[k,:3]=np.array(lin('#8f9092'));c[k,3]=CLAY
    for c in m.c+[q[1][3] for q in m.inst if q[0] not in KEEP]:Yu.bare(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_u',(p,n,u,c,t),M,o,cc)
    return m
