# Namchon, the quarter under Namsan, as in early summer 1800: Yeonghuijeon, the hall of royal portraits; Jeogyeonggung, the shrine of Lady Kim; the Royal Guards' South Branch with its pavilion over the stream; the garden of Jeong Yak-yong; a poor scholar's cottage; the mountain shrine on the summit; the wrestling ground of Yejang. build(kind, lod). Front of every model is +z.
# Recorded: five rooms side by side in Yeonghuijeon since 1748, in each a large railed platform of wood with a four-panel screen of the five peaks and no canopy; what grew in Jeong Yak-yong's garden, pot by pot, and its bamboo fence; the pictures in the mountain shrine and its three by two bays. All ground plans and heights are guessed after halls of the same time that still stand.
# The other buildings of the quarter are models of older areas (blend/dongbu.py, dongnam.py, bukchon.py), used again.
from dongnam import *
import dongnam as Dn,dongbu as Db,bukchon as Bk
SAND=(EARTH2,'#d8c49a')
# ---- Yeonghuijeon
XY_=np.linspace(-11.25,11.25,6);ZY_=np.array([-5.3,-2.7,.1,2.7,4.9])
def blind(m,x,z,y,w,h,c='#b08c4a'): # fine bamboo blind with a silk border, let down
    m.push(x,y,z)
    if m.lod:m.box(-w/2,0,-.01,w/2,h,.01,(MAT,c),0,1)
    else:
        def rib(q):q.tube([[-.5,0,0],[.5,0,0]],.0085,(FINE,'#ffffff'),5,cap=False)
        n=int(h/.021);m.scatter(proto(rib,'blrib'),np.array([np.diag([w,1,1.]) for _ in range(n)]),np.array([(0,.01+i*.021,0) for i in range(n)]),tint=.18,cols=[lin(c)]*n)
        m.box(-w/2,0,-.004,w/2,h,.002,(MAT,'#7a5e30'),0,1);[m.box(s*w/2-.05,0,-.012,s*w/2+.05,h,.014,(CLOTH,'#2f5a4a'),.003,.5) for s in(1,-1)];[m.box(-w/2-.05,v,-.012,w/2+.05,v+.09,.014,(CLOTH,'#2f5a4a'),.003,.5) for v in(0,h-.09)];[m.box(-.03+s*w*.25,.09,-.012,.03+s*w*.25,h-.09,.013,(CLOTH,'#8a2a30'),.002,.5) for s in(1,-1)]
    m.tube([[-w/2-.12,h+.03,0],[w/2+.12,h+.03,0]],.028,RL,9);m.pop()
def seat5(m,x,y): # one room: the railed platform on the heated floor, screen of the five peaks, the portrait behind its blind; the table for incense before it
    w,d,h=1.62,1.05,.52;z=ZY_[0]+1.55;m.push(x,y,z);m.box(-w-.08,0,-d-.08,w+.08,.10,d+.08,RL,.02);m.box(-w,.10,-d,w,h-.08,d,RL,.01,.6);m.box(-w-.06,h-.08,-d-.06,w+.06,h,d+.06,RL,.02);[(m.push(0,0,0,a),strip(m,-l+.05,l-.05,.15,h-.12,q+.004,'gild',1.0),m.pop()) for a,l,q in((0,w,d),(PI/2,d,w),(-PI/2,d,w))]
    m.box(-w+.06,h,-d+.05,w-.06,h+.018,d-.05,(MAT,'#d8c88c'),.004,.6)
    def rail(a,b): # low railing with cut panels
        a,b=np.array(a),np.array(b);L=np.linalg.norm(b-a);m.push((a[0]+b[0])/2,h,(a[1]+b[1])/2,math.atan2(-(b-a)[1],(b-a)[0]));n=max(1,round(L/.55))
        for i in range(n+1):q=-L/2+L*i/n;m.box(q-.025,0,-.025,q+.025,.46,.025,RL,.005);m.lathe([(.0,.0),(.03,.0),(.036,.03),(.022,.06),(0,.075)][::-1],GD,10,q,.46,0) if not m.lod else 0
        m.box(-L/2,.38,-.02,L/2,.43,.02,RL,.005,.6,ax=0);m.box(-L/2,.17,-.016,L/2,.20,.016,RL,.004,.6,ax=0)
        if not m.lod:[m.box(-L/2+L*i/n+.03,.0,-.010,-L/2+L*(i+1)/n-.03,.17,.010,(PAINT,'#2a6a58'),.003,.5) for i in range(n)]
        m.pop()
    for s in(1,-1):rail((s*(w-.06),-d+.06),(s*(w-.06),d-.06));rail((s*.52,d-.06),(s*(w-.06),d-.06))
    for i in range(2):q=h*(2-i)/3;m.box(-.48,0,d+.08+.26*i,.48,q,d+.36+.26*i,RL,.012)
    m.push(0,h+1.10,-d+.26);[(m.push((i-1.5)*.76,0,0,.12*(1 if i%2 else -1)),m.box(-.39,-1.10,-.022,.39,1.04,-.002,RL,.008),m.pop()) for i in range(4)];m.push(0,.02,.05);pict(m,'obong',2.9,1.94);m.pop();m.pop()
    for s in(1,-1):m.tube([[s*.74,h,-d+.62],[s*.74,h+2.28,-d+.62]],.030,RL,9);m.lathe([(0,.10),(.03,.08),(.045,.04),(.03,0)],GD,10,s*.74,h+2.28,-d+.62);m.box(s*.74-.05,h,-d+.40,s*.74+.05,h+.07,-d+.84,RL,.008)
    m.box(-.62,h+.14,-d+.560,.62,h+2.12,-d+.575,(CLOTH,'#c8b070'),.003,.6);blind(m,0,-d+.62,h+.10,1.22,2.12);m.solid(-w,-d,w,d+.6,-1,h+1);m.pop()
    q=z+d+1.05;table(m,x,q,y,1.5,.62,.84,LACB_);m.push(x,y+.84,q);cens(m,.27);m.pop();[(m.lathe([(0,0),(.05,0),(.055,.02),(.05,.09),(.035,.10),(0,.10)],(BRONZE,'#c8a24e'),14,x+s*.42,y+.84,q),Na.candle(m,x+s*1.05,q-.05,y,1.25)) for s in(1,-1)];table(m,x,q+.92,y,.95,.5,.34,LACR_)
def yhj(lod):
    X,Z=XY_,ZY_;t=.86;b=1.12;hc=3.6;f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 3) else V_)
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[3];ftile(m,X[0]+.1,Z[3]+.05,X[5]-.1,Z[4]-.1,b+.004)
        for i in range(5):
            fill(m,(X[i]+.18,X[i+1]-.18),(b,b+2.78),'door',rg,z=zf,open_=1,kind='diag',low=.7,tr=0);beamx(m,X[i]+.12,X[i+1]-.12,b+3.08,zf,.32,.24,'beam');m.box(X[i]+.12,b+3.08,zf-.05,X[i+1]-.12,b+hc+.35,zf+.05,(LIME,'#efe8d6'),.003,.8)
            m.box(X[i]+.10,b+.002,Z[0]+.10,X[i+1]-.10,b+.018,zf-.10,(HANJI,'#c8a462'),.003,.8);seat5(m,(X[i]+X[i+1])/2,b+.02)
        for x in X[1:-1]:
            beamz(m,zf+.15,Z[4]-.1,b+hc-.10,x,.36,.26,'beam2');m.box(x-.06,b,Z[0]+.1,x+.06,b+hc+.3,zf-.12,(LIME,'#e9e0cc'),.004,.8);m.solid(x-.08,Z[0],x+.08,zf,b-1,b+3)
        for i in range(5):m.quad([X[i]+.1,b+hc+.02,Z[0]+.1],[X[i+1]-.1,b+hc+.02,Z[0]+.1],[X[i+1]-.1,b+hc+.02,zf],[X[i]+.1,b+hc+.02,zf],(PAINT,'#2a5a4c'),seg=1.)
    m=pav(lod,2001,X,Z,t,b,hc,.215,f,'hip',ov=1.8,hr=3.5,lift=.54,figs=5,big=1.0,out=2.3,furn=g,boards=[],ceil=False,cl=[(x,Z[3]) for x in X[1:-1]],steps=(('F',0,3.0),('F',XY_[1]-1.2,1.8),('F',XY_[4]+1.2,1.8)))
    board_(m,'s:永禧殿',.60,b+hc-.10,Z[4]+.42,.20) # under the eaves, before the head beam
    if lod:
        for i in range(5):m.quad([X[i],b,Z[3]],[X[i+1],b,Z[3]],[X[i+1],b+3.0,Z[3]],[X[i],b+3.0,Z[3]],(PAINT,'#7a3a24'),seg=3)
    return m
def hsg(lod): # red arrow gate: two round posts, two bars, a row of arrows through them, the trident with the sign of the Great Ultimate
    m=Mesh(2002,lod);R=(PAINT,'#a8321e');w=2.7;H=7.4
    for s in(1,-1):m.tube([[s*w,.35,0],[s*w,H,0]],[.185,.155],R,18 if not lod else 7,seg=1.5);m.lathe([(0,.62),(.23,.60),(.30,.50),(.38,.0),(.40,-.5)],(GRAN,GR),12,s*w,0,0);m.lathe([(0,.16),(.10,.12),(.17,.03),(.165,0)],R,14,s*w,H,0);m.solid(s*w-.3,-.3,s*w+.3,.3,-1,H)
    for y in(5.35,6.55):m.box(-w-.55,y,-.075,w+.55,y+.17,.075,R,.012 if not lod else 0,1.,ax=0)
    for i in range(13):
        x=-w+.42+i*(2*w-.84)/12
        if i!=6:m.box(x-.030,4.98,-.032,x+.030,7.38,.032,R,.006 if not lod else 0,1.,ax=1);m.lathe([(0,.30),(.022,.20),(.050,.04),(.032,0)],R,6,x,7.38,0)
    m.box(-.045,4.98,-.04,.045,7.0,.04,R,.006,1.,ax=1);n=20;T=np.linspace(0,2*PI,n+1)
    m.push(0,7.28,0);m.poly([(.33*math.cos(a),.33*math.sin(a)) for a in T[:-1]],.07,GD,.01)
    for q,c in((0,'#a8281e'),(PI,'#24508a')):
        P=[(.28*math.cos(a+q),.28*math.sin(a+q)) for a in np.linspace(0,PI,13)]+[(-.14*math.cos(q)*1+.14*math.cos(a+q),.14*math.sin(a+q)-.14*math.sin(q)) for a in np.linspace(PI,2*PI,8)[1:]]+[(.14*math.cos(q)+.14*math.cos(a+q),.14*math.sin(a+q)+.14*math.sin(q)) for a in np.linspace(PI,0,8)[1:-1]]
        m.poly(P,.085,(PAINT,c),0)
    m.pop()
    for s in(-1,0,1):m.tube([[s*.10,7.58,0],[s*.30,7.78,0],[s*.30,8.25+(.28 if s==0 else 0),0]],[.036,.034,.030],R,8);m.lathe([(0,.36),(.02,.26),(.065,.06),(.03,0)],R,8,s*.30,8.22+(.28 if s==0 else 0),0)
    return m
# ---- Jeogyeonggung
def jgh(lod): # shrine of Lady Kim: three bays by three, the front bay open; one tablet on a chair under a canopy
    X=bay(3,10.2,1.12);Z=np.array([-4.0,-1.4,1.4,3.8]);t=.70;b=.92;hc=3.25;f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 2) else V_)
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[2]
        for i in range(3):fill(m,(X[i]+.17,X[i+1]-.17),(b,b+2.55),'plank',rg,z=zf,open_=1);beamx(m,X[i]+.12,X[i+1]-.12,b+2.84,zf,.30,.22,'beam');m.box(X[i]+.12,b+2.84,zf-.05,X[i+1]-.12,b+hc+.3,zf+.05,(LIME,'#efe8d6'),.003,.8)
        for x in X[1:-1]:beamz(m,zf+.15,Z[3]-.1,b+hc-.10,x,.34,.24,'beam2')
        ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[3]-.1,b+.004);y=b+.012;m.box(X[0]+.4,y,Z[0]+.3,X[3]-.4,y+.012,zf-.4,(MAT,'#d2c084'),.003,.7);y+=.013;canopy(m,0,Z[0]+1.55,y);table(m,0,.05,y,2.1,.85,.84,LACB_)
        if not lod:J.vessels(m,-.95,.95,-.32,.42,y+.84)
        table(m,0,.98,y,.72,.42,.52,LACR_);m.push(0,y+.52,.98);cens(m,.28);m.pop();[Na.candle(m,s*1.4,.1,y,1.3) for s in(1,-1)]
        for s in(1,-1):J.cab(m,s*3.95,Z[0]+.6,y,1.5,1.8,.75,'#5a1a12');chest_(m,s*2.75,Z[0]+.7,y,'#8a2418',.56,.46)
    m=pav(lod,2003,X,Z,t,b,hc,.185,f,'gab',ov=1.45,out=1.35,furn=g,boards=[],ceil=False,cl=[(x,Z[2]) for x in X[1:-1]],steps=(('F',0,2.6),('F',X[0]+1.5,1.6),('F',X[3]-1.5,1.6)))
    if lod:[m.quad([X[i],b,Z[2]],[X[i+1],b,Z[2]],[X[i+1],b+2.8,Z[2]],[X[i],b+2.8,Z[2]],(PAINT,'#5e2418'),seg=3) for i in range(3)]
    return m
# ---- the South Branch of the Royal Guards
def chg(lod): # Cheonugak: open on all sides, from bank to bank over the stream (which runs from +z to -z), on tall stone posts
    X=np.array([-5.5,-2.0,2.0,5.5]);Z=np.array([-3.1,0,3.1]);b=1.30;f=lambda s,i:(None if i==0 else 'rail') if s=='R' else 'lift' if s=='L' else 'rail'
    def g(m,X,Z,b):
        y=b+.012;Na.pscreen(m,X[0]+.55,0,y,['ink%d'%(i%4) for i in range(6)],.44,1.35,PI/2);mats(m,[(X[0]+1.5,-.7),(X[0]+1.5,.7),(-1.2,-2.2),(-.1,-2.2),(1.3,-2.2),(2.8,-1.9),(-1.2,2.2),(.4,2.2),(3.6,-.3)],y);sdesk(m,X[0]+2.4,.7,y,-PI/2)
        for x,z in((-1.2,-1.35),(1.0,-1.3),(-.5,1.35)):Hs.soban(m,x,z,y,m.rg.uniform(0,6))
        for x,z in((0,0),(.42,.12)):m.lathe([(.05,0),(.09,.03),(.10,.14),(.05,.22),(.028,.24),(.035,.30),(.03,.30),(0,.27)],(GLAZE,'#e6ebea'),18,x,y,z)
        m.box(1.5,y+.10,-.45,2.4,y+.20,.35,(FINE,'#c8a468'),.01,.4);[m.box(1.5+q*.82,y,-.40+k*.67,1.58+q*.82,y+.10,-.32+k*.67,(FINE,'#6a3a20'),.004) for q in(0,1) for k in(0,1)] # a board for the game of go
        if not lod:
            st=proto(lambda q:q.lathe([(0,.007),(.012,.006),(.016,0),(.012,-.006),(0,-.007)],(GLAZE,'#ffffff'),10),'badukal');rg=m.rg;P=[(1.56+rg.integers(0,18)*.044,y+.207,-.40+rg.integers(0,18)*.040) for _ in range(46)];m.scatter(st,np.array([np.eye(3)]*46),np.array(P),tint=.05,cols=[lin('#e8e6de' if i%2 else '#1c1c1e') for i in range(46)])
        Go.jar(m,X[3]-.5,Z[0]+.5,.52,y);m.lathe([(.0,.0),(.16,.0),(.24,.12),(.25,.26),(.23,.26),(.20,.10),(0,.05)],(GLAZE,'#dfe6e4'),20,X[1]+.3,y,-.2);m.lathe([(0,.22),(.12,.21),(.22,.16)],(CLOTH,'#d8b84a'),14,X[1]+.3,y,-.2) # yellow melons
    m=Mesh(2004,lod);rg=m.rg
    for s in(1,-1): # masonry of both banks under the end posts
        q=s*2.45
        if lod:m.box(min(q,s*6.1),-2.2,-3.9,max(q,s*6.1),.16,3.9,(GRAN,'#b4a99a'),0,2)
        else:
            m.push(q,0,0,-s*PI/2);[st2(m,-3.9,3.9,y0,y1,0,rg,big=True) for y0,y1 in((-.30,.16),(-.80,-.30),(-1.35,-.80),(-2.0,-1.35))];m.pop();[(m.push(0,0,0,0 if e>0 else PI),st2(m,*sorted((s*e*2.45,s*e*6.1)),-.30,.16,3.9,rg,big=True),m.pop()) for e in(1,-1)];slabs(m,*((2.45,-3.9,6.1,3.9) if s>0 else(-6.1,-3.9,-2.45,3.9)),.16,rg,.9)
        m.solid(*sorted((s*2.45,s*6.1)),-9,9) if 0 else m.floor(min(q,s*6.1),-3.9,max(q,s*6.1),3.9,.16)
    m=pav(lod,2004,X,Z,.16,b,2.7,.155,f,'hip',ov=1.45,hr=2.6,lift=.46,figs=3,furn=g,sign='s:泉雨閣',sh=.46,steps=(),ground=False,m=m,wet=lambda x,z:abs(x)<2.5)
    for i in range(4):m.box(5.62+i*.32,.0,.35,5.98+i*.32,b*(4-i)/5+.02,2.75,(GRAN,'#d8cec2'),.02,.7);m.floor(5.5+i*.32,.35,5.98+i*.32,2.75,b*(4-i)/5+.02)
    return m
def wtg(lod): # bars that let the stream through under a wall
    m=Mesh(2005,lod);P=(PLANK,'#7a5a40');m.solid(-2.5,-.15,2.5,.15,-2,2)
    for s in(1,-1):m.box(s*2.55-.14,-2.2,-.14,s*2.55+.14,2.15,.14,P,.015,.8);m.solid(s*2.55-.3,-.3,s*2.55+.3,.3,-2,2)
    m.box(-2.9,1.90,-.10,2.9,2.12,.10,P,.012,1,ax=0);m.box(-2.55,.10,-.08,2.55,.26,.08,P,.010,1,ax=0);[m.box(x-.045,-1.42,-.045,x+.045,1.92,.045,P,.006 if not lod else 0,1,ax=1) for x in np.arange(-2.2,2.3,.40 if lod else .20)]
    m.push(0,2.12,0);m.poly([(-3.0,0),(3.0,0),(3.0,.05),(-3.0,.05)],.62,P,.01);[m.push(0,.05,0,0 if s>0 else PI) or m.quad([-3.0,.0,.36],[3.0,.0,.36],[3.0,.24,0],[-3.0,.24,0],(CLAY,'#8a8a88'),seg=.6) or m.pop() for s in(1,-1)];m.pop();return m
# ---- the garden of Jeong Yak-yong (Jukran, the bamboo rail)
def pot(m,x,z,r=.20,h=.26,c='#6a4a34',sq=False,y=0):
    if sq:m.box(x-r,y,z-r*.75,x+r,y+h,z+r*.75,(GLAZE,c),.015,.4);m.box(x-r+.02,y+h-.03,z-r*.75+.02,x+r-.02,y+h+.004,z+r*.75-.02,(EARTH2,'#5a4a36'),0,.5)
    else:m.lathe([(0,h*.9),(r*.86,h*.9),(r*.9,h),(r*1.04,h),(r*1.04,h*.90),(r*.96,h*.86),(r*.66,.0),(0,0)],(GLAZE,c),18,x,y,z)
    m.solid(x-r,z-r,x+r,z+r,-.5,y+h+.3)
def tree_(m,x,z,H,cr,leaf,n,trunk='#6a5a48',bend=.12,y=.24,flat=False,fl=None,seed=0): # small potted tree of twigs and bunches of leaves
    rg=np.random.default_rng(2100+seed);W_=(PLANK,trunk);P=np.array([[x,y,z],[x+bend*.6,y+H*.30,z+bend*.2],[x-bend*.3,y+H*.62,z-bend*.3],[x+bend*.1,y+H*(.92 if not flat else .82),z]]);m.tube(P,[.030*H**.7,.026*H**.7,.018,.008],W_,7,seg=.4);O=[]
    for i in range(n):
        a=i*2.4;u=.45+.5*i/n;q=u*3;k=min(2,int(q));o=P[k]*(1-q+k)+P[k+1]*(q-k);L=cr*(rg.uniform(.75,1.05) if flat else math.sin(PI*min(1,.28+.72*(1-abs(2*u-1.3))))*rg.uniform(.7,1.05));e=o+[math.cos(a)*L,(H*.9+y-o[1])*(.85 if flat else .3)+rg.uniform(-.03,.05),math.sin(a)*L];m.tube([o,(o+e)/2+[0,.03,0],e],[.010,.007,.003],W_,4) if not m.lod else 0;O+=[e,(o+e*2)/3]
    if m.lod:m.lathe([(0,.5),(.8,.42),(1.,0),(.7,-.3),(0,-.35)],(CLOTH,'#4c7038'),7,x,y+H*.85,z,sc=None) if 0 else m.box(x-cr*.6,y+H*(.62 if flat else .38),z-cr*.6,x+cr*.6,y+H*1.0,z+cr*.6,(CLOTH,'#4c7038'),0,1)
    else:m.scatter(leaf,np.array([rotm(rg.uniform(0,6.28),rg.normal(0,.25))*rg.uniform(.85,1.25) for _ in O]),np.array(O),tint=.15)
def LF(n,c,f=None,nf=0,R=.13,L=.07,k=26,q=4.): # leaves with blossoms of their true size: the ball is made large and shrunk
    if not f:return leafball(n,k,R,L,c)
    a,g=leafball(n,k,R*q,L*q,c,f,max(2,nf//3));return a,(np.asarray(g[0])/q,)+tuple(g[1:])
def bam(m,a,b,r=.032): # cane with its joints
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);n=max(2,int(L/.34));m.tube([a,b],r,(FINE,'#a89a50'),8 if not m.lod else 4)
    if not m.lod:
        for i in range(1,n):q=a+(b-a)*i/n;d=(b-a)/L*.008;m.tube([q-d,q+d],r*1.13,(FINE,'#c0b070'),8)
def jkr(lod): # half of the yard: pots in rows, the bamboo rail toward north and east so that the servants' clothes do not brush the flowers
    m=Mesh(2010,lod);rg=m.rg;X0,X1,Z0,Z1=-4.9,4.9,-3.1,3.1
    for a,b in(((X0,Z0),(X1,Z0)),((X1,Z0),(X1,Z1))):
        a,b=np.array(a),np.array(b);L=np.linalg.norm(b-a);n=round(L/1.2)
        for i in range(n+1):q=a+(b-a)*i/n;bam(m,(q[0],-.2,q[1]),(q[0],1.12,q[1]),.040)
        for y in(.34,.70,1.02):bam(m,(a[0],y,a[1]),(b[0],y,b[1]))
        if not lod:[bam(m,(*(a+(b-a)*(i+.5)/n/3)[:1],.34,(a+(b-a)*(i+.5)/n/3)[1]),(*(a+(b-a)*(i+.5)/n/3)[:1],.70,(a+(b-a)*(i+.5)/n/3)[1]),.016) for i in range(n*3)]
        m.solid(min(a[0],b[0])-.08,min(a[1],b[1])-.08,max(a[0],b[0])+.08,max(a[1],b[1])+.08,-.5,1.1)
    pm,mae=LF('jseok',"#4f8038",'#d8401c',6),LF('jmae','#5c8440',None,0,.12,.08)
    for i,(x,z) in enumerate(((-3.9,-2.1),(3.7,-2.1))):pot(m,x,z,.34,.40,'#5a4030');tree_(m,x,z,2.45,.62,pm,26,bend=.10,y=.36,flat=True,seed=i) # two Japanese pomegranates, more than two metres of bare stem, round on top like a tray
    for i,(x,z) in enumerate(((-2.7,-2.2),(2.5,-2.2))):pot(m,x,z,.27,.32);tree_(m,x,z,1.35,.44,pm,20,y=.29,seed=4+i)
    pot(m,-1.4,-2.2,.26,.30,'#7a8a88');tree_(m,-1.4,-2.2,1.25,.42,LF('jneung','#54843c','#e86a3a',14),20,y=.27,seed=7) # the pomegranate that flowers and bears no fruit
    for i,x in enumerate((-.25,1.1)):pot(m,x,-2.2,.30,.28,'#3a4a5a',True);tree_(m,x,-2.2,1.05,.55,mae,18,'#4a3e34',.34,y=.26,seed=9+i) # old plums
    for i,x in enumerate((-4.1,-3.2)):pot(m,x,-.9,.22,.26);tree_(m,x,-.9,.62,.30,LF('jchi','#3c6a34','#f4f0e4',7),14,y=.24,seed=12+i) # gardenias
    pot(m,-2.2,-.9,.25,.30,'#7a8a88');tree_(m,-2.2,-.9,1.15,.34,LF('jdong','#28502c'),20,y=.27,seed=14) # camellia
    def reed(n,h,w,c,name):
        def f(q):
            r_=np.random.default_rng(7)
            for i in range(n):
                a=r_.uniform(0,6.28);l=r_.uniform(.10,.30);p=np.array([[math.cos(a)*(.02+l*t**2),h*(t-.18*t**3),math.sin(a)*(.02+l*t**2)] for t in np.linspace(0,1,5)]);v=np.array([-math.sin(a),0,math.cos(a)])*w
                for k in range(4):s0,s1=1-(k/4)**2,1-((k+1)/4)**2;A_,B_,C_,D_2=p[k]-v*s0,p[k]+v*s0,p[k+1]+v*s1,p[k+1]-v*s1;q.quad(list(A_),list(B_),list(C_),list(D_2),(CLOTH,c));q.quad(list(A_),list(D_2),list(C_),list(B_),(CLOTH,c))
        return proto(f,name)
    if not lod:rowof(m,reed(16,.42,.011,'#4c7a44','jsusun'),[(-1.0+i*.52,.20,-.9) for i in range(4)],(.85,1.1))
    [pot(m,-1.0+i*.52,-.9,.16,.22,['#7a8a88','#e0e4e0'][i%2]) for i in range(4)] # narcissus, out of flower
    x,z=2.1,-.75;pot(m,x,z,.38,.40,'#5a4030') # the banana, its leaves as wide as a flat rock
    for i in range(7):
        a=i*2.4;h=1.55+.12*i;P=np.array([[x,.38,z],[x+.05*math.cos(a),h*.6,z+.05*math.sin(a)],[x+.42*math.cos(a),h,z+.42*math.sin(a)],[x+1.02*math.cos(a),h-.12,z+1.02*math.sin(a)],[x+1.36*math.cos(a),h-.55,z+1.36*math.sin(a)]]);m.tube(P[:3],[.05,.035,.016],(CLOTH,'#7a9a50'),7);v=np.array([-math.sin(a),0,math.cos(a)]);n=5 if lod else 12;t=np.linspace(0,1,n);C_=np.stack([np.interp(t,np.linspace(0,1,3),P[2:,k]) for k in range(3)],1);w=.27*np.sin(PI*(.12+.88*t))**.6;G_=np.stack([C_-v*w[:,None]-[0,.07,0],C_,C_+v*w[:,None]-[0,.07,0]],1);U_=np.stack([np.stack([-w,t*1.2],1),np.stack([0*w,t*1.2],1),np.stack([w,t*1.2],1)],1)
        for fl in(False,True):m.grid(G_,U_,(CLOTH,'#5a9040'),flip=fl)
    pot(m,3.35,-.8,.30,.34);m.tube([[3.35,.3,-.8],[3.37,1.55,-.8]],[.022,.014],(PLANK,'#6a8a50'),7);rowof(m,LF('jodong','#6a9a48',None,0,.24,.26,16),[(3.37+.16*math.cos(a),1.15+.13*i,-.8+.16*math.sin(a)) for i,a in enumerate((0,2.1,4.2,5.6))],(.9,1.2)) # the two-year-old phoenix tree
    pot(m,4.2,-.85,.22,.26);tree_(m,4.2,-.85,.75,.3,LF('jmanh','#466c3a','#c8b0c8',8),14,y=.24,seed=20);pot(m,4.25,.35,.26,.30,'#7a8a88');tree_(m,4.25,.35,1.2,.42,LF('jbuyong','#5c8c46',None,0,.17,.15,16),14,'#7a8a50',y=.27,seed=21) # manhyang, hibiscus
    O=[];mu=LF('jguk','#5a7a48',None,0,.15,.085,40) # eighteen pots of chrysanthemums, only leaves so early in the year
    for i in range(18):x,z=-4.2+(i%9)*.88,.45+(i//9)*.80;pot(m,x,z,.17,.22,['#6a4a34','#5a4030','#7a8a88'][i%3]);O.append((x,.24,z))
    rowof(m,mu,O,(.9,1.3));m.lathe([(.0,.0),(.20,.0),(.26,.10),(.27,.34),(.24,.34),(.22,.10),(0,.06)],(PLANK,'#8a6c4a'),16,4.3,0,1.6);m.lathe([(0,.26),(.23,.26)],(GLAZE,'#22302e'),14,4.3,0,1.6);bam(m,(4.2,.2,1.5),(4.75,.62,1.9),.014) # tub and dipper for watering
    return m
# ---- a poor scholar's cottage under Namsan
import namdae as Nd
def heo(lod): # three narrow bays of clay under old straw, propped at one corner; it does not keep out the rain. Books inside, wooden clogs on the step
    def f(m,X,d,b):
        k=b+.313;m.push(X[0]+1.0,0,-d/2+.62);m.box(-.62,b,-.42,.62,b+.46,.42,(EARTHW,'#9a886c'),.06,.5);m.lathe([(0,.50),(.22,.52),(.30,.58),(.33,.60),(.28,.46),(0,.4)],(BRONZE,'#3a3634'),16,0,b-.02,0);m.box(-.16,b,.40,.16,b+.26,.44,(STONE,'#181412'),.02);m.pop()
        x=(X[2]+X[3])/2;sdesk(m,x,-.05,k,0);mats(m,[(x,-.62)],k)
        for i,(q,n) in enumerate(((X[2]+.32,9),(X[2]+.72,13),(X[2]+1.12,7),(X[3]-.35,11))): # books piled on the floor along the wall
            for j in range(n if not lod else 1):m.box(q-.15+m.rg.normal(0,.012),k+j*.026,-d/2+.16,q+.15+m.rg.normal(0,.012),k+j*.026+(.024 if not lod else n*.026),-d/2+.44,(HANJI,['#d8c79a','#c8b588','#e0d2ac'][(i+j)%3]),.003 if not lod else 0,.4)
        Hs.quilt(m,X[1]+.6,k,-d/2+.36,0,['#8a8f86','#b8a888'],w=.7);m.lathe([(0,.02),(.12,.02),(.17,.10),(.18,.10),(.13,.0),(0,0)],(GLAZE,'#8a7a64'),16,X[1]+1.5,k,.5) # a bowl set under the leak
    m=Nd.cho(lod,2011,[-3.3,-1.2,.9,3.1],2.4,lambda s,i:{'F':['K','D','E'],'B':['M','M','W']}.get(s,['M'])[i],f,part=((1,0),(2,1)),paper=((2,3),),maru=((1,3),),col='#7c6e50',R=1.12,hc=1.92)
    if not lod:
        rg=m.rg;m.tube([[3.95,-.05,1.95],[3.35,2.0,1.35]],.055,(PLANK,'#8a7a60'),7) # the prop
        pr=proto(lambda q:q.box(-.5,-.02,-.5,.5,.02,.5,(MAT,'#ffffff'),.01),'patch');m.scatter(pr,np.array([rotm(rg.uniform(0,6),.62*s)@np.diag([w,1,w*.8]) for s,w in((1,.9),(1,.7),(-1,.8))]),np.array([(-1.6,2.86,.95),(1.7,2.90,.85),(.3,2.92,-.90)]),tint=.1,cols=[lin('#b09a64'),lin('#a08a58'),lin('#b8a068')])
        for s in(1,-1): # namakshin
            m.push(1.55+s*.075,.33,1.62,s*.06);m.grid(np.array([[[w*math.sin(a),.075+hh*math.cos(a)*.5,z] for a in np.linspace(-PI/2,PI/2,7)] for z,w,hh in((-.13,.03,.02),(-.11,.045,.05),(-.02,.045,.02),(.05,.048,.07),(.11,.036,.07),(.15,.008,.06))]),np.array([[[a,z*3] for a in np.linspace(0,.4,7)] for z in(-.13,-.11,-.02,.05,.11,.15)]),(FINE,'#9a7a50'));m.box(-.045,.055,-.13,.045,.080,.12,(FINE,'#8a6a44'),.01);[m.box(-.045,0,z-.02,.045,.06,z+.02,(FINE,'#8a6a44'),.006) for z in(-.07,.07)];m.pop()
        Go.jar(m,-3.9,1.3,.55,0,lid=False);Go.jar(m,-4.3,.8,.40,0);m.push(-4.6,.0,1.5,.5,1.4);m.lathe([(.12,0),(.17,.12),(.16,.30),(.10,.34),(.09,.33),(.14,.28),(.15,.12),(.10,.02)],(GLAZE,'#4a2c1a'),16);m.pop()
    return m
def smn(lod): # gate of brushwood between two posts, one leaf left ajar
    m=Mesh(2012,lod);rg=m.rg;c=(PLANK,'#7a6448');[m.tube([[s*.95,-.5,0],[s*.98,1.85,.02*s]],.06,c,8) for s in(1,-1)]
    m.push(-.90,0,0,-1.05);[m.tube([[.03,y,0],[1.68,y+.05,0]],.026,c,7) for y in(.35,.95,1.45)];[m.tube([[x,.15,0],[x+.05,1.62,0]],.022,c,6) for x in(.06,.85,1.64)]
    if lod:m.box(.05,.12,-.03,1.66,1.6,.03,(MAT,'#8a7450'),0,.8)
    else:
        def tw(q):q.tube([[0,0,0],[.02,.5,.01],[-.01,1.,.0],[.03,1.5,.02]],[.012,.011,.008,.003],(PLANK,'#ffffff'),5)
        Q=np.arange(.08,1.64,.045);m.scatter(proto(tw,'twig'),np.array([rotm(rg.uniform(0,6),rg.normal(0,.04),rg.normal(0,.06))*rg.uniform(.92,1.12) for _ in Q]),np.array([(x,.10,rg.normal(0,.02)) for x in Q]),tint=.2,cols=[lin(['#8a7254','#7a6448','#9a8260'][int(rg.integers(3))]) for _ in Q])
    m.pop();m.solid(-1.05,-.1,-.85,.1,-1,1.8);m.solid(.85,-.1,1.05,.1,-1,1.8);m.solid(-.9,0,-.05,1.45,-1,1.6) if 0 else None;return m
# ---- the shrine of the mountain god on the summit
def cloths(m,x0,x1,y,z,n=11,L=1.1): # strips of cloth in five colours on a straw rope
    m.tube([[x0+(x1-x0)*t,y-.16*math.sin(PI*t),z] for t in np.linspace(0,1,9)],.016,(MAT,'#c0a868'),6)
    for i in range(n):
        t=(i+.6)/(n+.2);x=x0+(x1-x0)*t;y0=y-.16*math.sin(PI*t);l=L*m.rg.uniform(.7,1.1);w=.055;a=m.rg.uniform(-.2,.2);P=[[x+a*.1*k+.02*math.sin(k*2+i),y0-l*k/5,z+.03*math.sin(k*1.7+i)] for k in range(6)];c=['#b8322a','#2c5a9a','#e8c040','#f0ece0','#3a7a4a'][i%5]
        for fl in(1,-1):m.grid(np.array([[[p[0]-w*fl,p[1],p[2]],[p[0]+w*fl,p[1],p[2]]] for p in P]),np.array([[[0,k*.2],[.1,k*.2]] for k in range(6)]),(CLOTH,c),flip=True)
def figure(m,x,z,y,robe,skirt,hair=True): # clay figure dressed in cloth, two feet high
    m.push(x,y,z);m.lathe([(0,.0),(.17,.0),(.165,.10),(.11,.24),(.10,.26)],(CLOTH,skirt),16);m.lathe([(.12,.22),(.125,.30),(.10,.42),(.045,.46),(.03,.48)],(CLOTH,robe),16);[m.tube([[s*.10,.41,0],[s*.15,.32,.06],[s*.03,.28,.13]],[.038,.036,.028],(CLOTH,robe),8) for s in(1,-1)];m.lathe([(0,.0),(.034,.0),(.058,.035),(.062,.075),(.048,.12),(0,.135)],(FINE,'#ecd2b4'),16,0,.475,0)
    [m.box(s*.024-.010,.552,.052,s*.024+.010,.556,.066,(GLAZE,'#1a1614'),.001) for s in(1,-1)];m.box(-.012,.516,.050,.012,.522,.062,(GLAZE,'#b03028'),.001)
    if hair:m.lathe([(.064,.0),(.069,.05),(.055,.095),(0,.115)],(GLAZE,'#1c1816'),14,0,.51,-.018);[m.lathe([(0,-.010),(.012,-.006),(.013,0),(0,.006)],(CLOTH,'#d86a5a'),8,s*.040,.530,.048) for s in(1,-1)]
    else:m.lathe([(.115,.0),(.118,.006),(.060,.014),(.052,.085),(0,.088)],(CLOTH,'#1c1a1a'),18,0,.578,0)
    m.pop()
def gsd(lod): # three bays by two, whitewashed walls. Pictures of the king, the monks and the mountain spirit; a maiden and a blind man of clay
    X=bay(3,8.4,1.10);Z=[-2.6,.2,2.6]
    def g(m,X,Z,b):
        y=b+.012;m.box(X[0]+.25,b,Z[0]+.22,X[3]-.25,b+.78,Z[0]+1.0,(FINE,'#6a2a1c'),.012,.7);m.box(X[0]+.2,b+.78,Z[0]+.18,X[3]-.2,b+.83,Z[0]+1.06,LAC1,.008,.7);m.box(X[0]+.6,b,Z[0]+1.35,X[3]-.6,b+.50,Z[0]+1.85,LAC1,.01,.7);m.solid(X[0]+.2,Z[0],X[3]-.2,Z[0]+1.9,b-1,b+1)
        for i,k in enumerate(('monk','king','mount','monk','maid')):x=(i-2)*1.52-(0);m.box(x-.64,b+1.02,Z[0]+.11,x+.64,b+2.72,Z[0]+.135,(CLOTH,['#2f4a5c','#7a2a26','#2f5a4a','#5c4a2f','#7a3a5a'][i]),.004,.6);m.push(x,b+1.88,Z[0]+.140);pict(m,'sp:'+k,1.08,1.60);m.pop();[m.tube([[x-.68,b+q,Z[0]+.13],[x+.68,b+q,Z[0]+.13]],.018,LAC1,7) for q in(1.02,2.73)]
        figure(m,2.35,Z[0]+.66,b+.83,'#d8b840','#a8283a');figure(m,-2.35,Z[0]+.66,b+.83,'#e6e2d6','#d8d2c0',False)
        for i in range(9):
            x=-3.0+i*.75
            if i in(1,4,7):m.lathe([(0,.0),(.09,.0),(.03,.03),(.025,.10),(.13,.13),(.135,.145),(0,.145)],(BRONZE,'#c8a24e'),18,x,b+.50,Z[0]+1.6);[m.box(x-.09+.02*j,b+.645+.03*j,Z[0]+1.51+.02*j,x+.09-.02*j,b+.675+.03*j,Z[0]+1.69-.02*j,(LIME,['#f2eee2','#d8c8a0','#c89a9a'][j]),.006) for j in range(3)]
            else:m.lathe([(.05,0),(.055,.008),(.10,.07),(.092,.07),(.07,.03),(0,.02)],(BRONZE,'#c8a24e'),16,x,b+.50,Z[0]+1.6);m.lathe([(0,.10),(.06,.085),(.088,.06)],(CLOTH,['#f4f0e4','#b84a2a','#c8a050'][i%3]),12,x,b+.50,Z[0]+1.6)
        [Na.candle(m,s*3.35,Z[0]+1.6,b,.95) for s in(1,-1)];[m.lathe([(0,.012),(.035,.012),(.045,.03),(.046,.03),(.036,0),(0,0)],(GLAZE,'#e6e4dc'),12,2.35+q,b+.83,Z[0]+.92) for q in(-.12,0,.12)] # rouge and powder for the maiden
        m.push(0,b+.50,Z[0]+2.25);m.pop();table(m,0,Z[0]+2.4,b,.6,.4,.42,LACR_);m.push(0,b+.42,Z[0]+2.4);cens(m,.22);m.pop();J.drum(m,3.05,.9,b,.36,'#8a2a20',-.7);jng(m,-3.0,.8,b,.22,.7);cloths(m,X[0]+.3,X[3]-.3,b+2.5,.15,15,.75);mats(m,[(-.8,1.3),(.6,1.4)],y)
    f=lambda s,i:PO if s=='F' else V_
    m=pav(lod,2013,X,Z,.36,.42,2.75,.16,f,'gab',ov=1.1,out=.9,furn=g,sign='s:木覓神祠',sh=.42,boards=[(X[0]+.08,Z[0]+.08,X[3]-.08,Z[2]-.08)],ceil=False,steps=(('F',0,2.0),))
    return m
LAC1=(FINE,'#5a1a12')
def dol_(m,rg,n,R,H): # heap of field stones, one laid by everyone who passes
    pr=proto(lambda q:Hu.rock(q,np.random.default_rng(1),0,-.5,0,.62,1.0,.5,(GRAN,'#ffffff'),3,.22,7),'dolst');O=[];M=[]
    for i in range(n):h=H*(1-(1-i/n)**.8 if 0 else i/n)**1.0;r=R*(1-h/H)**.75;a=i*2.4;O.append((math.cos(a)*r*rg.uniform(.75,1),h*.92,math.sin(a)*r*rg.uniform(.75,1)));M.append(rotm(rg.uniform(0,6),rg.normal(0,.3))*rg.uniform(.20,.36)*(1.15-.4*h/H))
    m.scatter(pr,np.array(M),np.array(O),tint=.16,cols=[lin(['#a49c8e','#8e877a','#b2a898'][i%3]) for i in range(n)])
def stb(lod): # cairn of the mountain god with a rope of cloth strips to two poles
    m=Mesh(2014,lod);rg=m.rg
    if lod:m.lathe([(0,1.7),(.45,1.35),(1.1,.4),(1.35,-.2)],(GRAN,'#9a9284'),9)
    else:m.lathe([(0,1.45),(.35,1.15),(.95,.3),(1.15,-.2)],(EARTH2,'#6a6050'),12);dol_(m,rg,150,1.25,1.65);[m.tube([[x,-.4,.3],[x+.04,2.5,.3]],.045,(PLANK,'#8a7a60'),7) for x in(-2.1,2.1)];cloths(m,-2.08,2.12,2.4,.3,17,.95)
    m.solid(-1.1,-1.1,1.1,1.1,-.5,1.6);return m
# ---- the wrestling ground
def srg(lod): # ring of sand inside a straw rope, mats round three sides, shoes and hats laid down, the taffy seller's tray, wine in jars
    m=Mesh(2015,lod);rg=m.rg;n=(4,18) if lod else (12,48);R_,T_=np.meshgrid(np.linspace(0,1,n[0]),np.linspace(0,2*PI,n[1]),indexing='ij');U,V=4.3*R_*np.sin(T_),4.3*R_*np.cos(T_);Y=.13*(1-R_**4)+.02*np.sin(U*5)*np.cos(V*4)*(1-R_)-.02;m.grid(np.stack([U,Y,V],-1),np.stack([U,V],-1)/1.4,SAND,flip=True);m.tube([[4.4*math.sin(a),.07,4.4*math.cos(a)] for a in np.linspace(0,2*PI,40)],.055,(MAT,'#b89c5c'),7)
    m.floor(-3.6,-3.6,3.6,3.6,.11)
    for i in range(20):
        a=.55+i*(2*PI-1.1)/19+(rg.normal(0,.02));r=6.0+(i%2)*1.5;m.push(r*math.sin(a),.02,r*math.cos(a),a);m.box(-.95,0,-.62,.95,.012,.62,(MAT,['#cdb67c','#bda468','#d6c490'][i%3]),.003,.6);m.pop()
    if not lod:
        for x,z in((4.9,.8),(-5.0,-.6),(4.6,-2.2)):Nd.shoes(m,x-.15,x+.15,z,.01,1)
        [Go.jar(m,6.9+.5*(i%2),4.6+.45*(i//2),[.55,.42,.48][i],0) for i in range(3)];table(m,6.6,3.6,0,1.1,.5,.36,'#7a5236');[m.lathe([(.05,0),(.055,.01),(.085,.055),(.078,.055),(.05,.02),(0,.018)],(GLAZE,'#d8d4c4'),14,6.3+i*.2,.36,3.6) for i in range(4)]
        m.push(-6.8,0,4.2,.6);m.box(-.45,.62,-.30,.45,.65,.30,(PLANK,'#a07a50'),.006,.4);[m.box(-.45,.62,s*.30-.012,.45,.72,s*.30+.012,(PLANK,'#8a6440'),.004,.4) for s in(1,-1)];[m.box(s*.45-.012,.62,-.30,s*.45+.012,.72,.30,(PLANK,'#8a6440'),.004,.4) for s in(1,-1)];[m.tube([[s*.40,0,t*.26],[s*.30,.62,t*.2]],.018,(PLANK,'#8a6440'),6) for s in(1,-1) for t in(1,-1)]
        for i in range(26):x,z=-.36+(i%9)*.09,-.2+(i//9)*.19;m.tube([[x,.67+.02*(i%2),z-.07],[x+.01,.67+.02*(i%2),z+.08]],.017,(LIME,'#efe4c8' if i%3 else '#d8b878'),7)
        m.pop();m.tube([[-5.2,0,-6.2],[-5.2,4.6,-6.2]],.04,(PLANK,'#9a8a68'),8);m.box(-5.18,3.4,-6.21,-4.3,4.5,-6.19,(CLOTH,'#b8322a'),.002,.3)
    return m
# ---- boards, ground, build
def nb_lay(key):return Db.nam_(key) if hasattr(Db,'nam_') else nam_(key)
C_=lambda z:-36.2-.165*z # course of the stream in the frame of the camp
KIND=dict(yhj=yhj,hsg=hsg,jgh=jgh,chg=chg,wtg=wtg,jkr=jkr,heo=heo,smn=smn,gsd=gsd,stb=stb,srg=srg,
 bn=lambda l:nb3(l,'s:南別營'),bj=nam_('s:儲慶宮'),bk=nam_('s:南學'),bs=nam_('s:南倉'),bt=nam_('s:下南倉'),
 yy=Db.gnd(2020,[(-41.4,-41.4,41.4,29.4)],[]),yj=Db.gnd(2021,[(-25.4,-29.4,25.4,28)],[]),yc=Db.gnd(2022,[(-59.4,-35.4,59.4,34.8)],[],lambda x,z:abs(x-C_(z))>2.9),yn=Db.gnd(2023,[(-29.4,-19.4,29.4,18.6)],[]),ym=Db.gnd(2024,[(-33.4,-19.4,33.4,18.6)],[]),yw=Db.gnd(2025,[(-14.4,-12.4,14.4,12.4)],[]),ya=Db.gnd(2026,[(-24.4,-19,24.4,18.4)],[]),yd=Db.gnd(2027,[(-21.4,-18.4,21.4,18)],[]),yo=Db.gnd(2028,[(-11.6,-9.6,11.6,9.6)],[]),yg=Db.gnd(2029,[(-13,-10,13,12)],[]),yr=Db.gnd(2030,[(-17,-14,17,15)],[]))
OWN=set(KIND)
RAW={'yy','yj','yc','yn','ym','yw','ya','yd','yo','yg','yr','jkr','heo','smn','stb','srg','wtg'};DULL={'chg','bn','bj','bk','bs','bt'};SHR={'yhj','jgh','gsd','hsg'}
KEEP=Dn.KEEP+('blrib','badukal','jseok','jmae','jneung','jchi','jdong','jsusun','jodong','jmanh','jbuyong','jguk','patch','twig','dolst')
def build(kind='yhj',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
