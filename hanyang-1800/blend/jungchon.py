# Jungchon, the middle quarter: State Tribunal, prison, bureau of painting, people's clinic, music institute, the marble pagoda, an interpreter's house and the druggists' road, as in early summer 1800. build(kind, lod). Front of every model is +z.
from bukchon import *
import bukchon as Bk,wares as Wa,jongmyo as J
from jongmyo import hwabang
KW=(FINE,'#6a3a20');PW=(PLANK,'#8a6c4a');MARB='#efece2'
def pict(m,key,w,h): # picture or lettering facing +z
    if key in AR:art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],key,seg=9)
    else:m.sign(key,w,h)
def scroll(m,x,y,z,key,w,h,a=0): # hanging scroll on a wall, top at y
    m.push(x,y,z,a);m.box(-w/2-.05,-h-.22,-.006,w/2+.05,0,0,(CLOTH,'#c8b890'),.001,.5);m.push(0,-h/2-.11,.002);pict(m,key,w,h);m.pop();[m.tube([[-w/2-.08,q,.004],[w/2+.08,q,.004]],.012,KW,7) for q in(0,-h-.22)];m.pop()
def laid(m,x,z,y,key,w,h,a=0,felt='#8a3a30'): # picture lying on a felt, weighted at the corners
    m.push(x,y,z,a);m.box(-w/2-.12,0,-h/2-.12,w/2+.12,.012,h/2+.12,(CLOTH,felt),.003,.5);m.box(-w/2-.03,.012,-h/2-.03,w/2+.03,.0145,h/2+.03,(HANJI,'#f0e8d4'),0,.5);m.push(0,.0165,0,0,-PI/2);pict(m,key,w,h);m.pop();[m.box(s*(w/2-.11)-.05,.015,q*(h/2-.05)-.015,s*(w/2-.11)+.05,.035,q*(h/2-.05)+.015,(STONE,'#4a4a4c'),.004) for s in(1,-1) for q in(1,-1)];m.pop()
PIG=['#b0281c','#2c5a94','#3c7a5a','#c89a34','#e8e4dc','#7a3018','#1c2438','#c85a28']
def dishes(m,x,z,y,n=6,r=.05,k=0): # saucers of colour, a water jar, brushes on their rest
    for i in range(n):
        a=x+(i%3)*.125;c=z+(i//3)*.125;m.lathe([(r*.45,0),(r*.5,.006),(r,.026),(r*.96,.026),(r*.6,.012),(0,.010)],(GLAZE,'#dcdfd8'),12,a,y,c);m.lathe([(r*.74,.0165),(0,.0175)],(EARTH2,np.clip(lin(PIG[(i+k)%8])*3,0,6)),10,a,y,c)
    m.lathe([(.05,0),(.065,.04),(.05,.08),(.056,.085),(.045,.08),(0,.07)],(GLAZE,'#5a7a90'),14,x+.45,y,z);m.lathe([(0,.068),(.045,.068)],(GLAZE,'#2a3434'),12,x+.45,y,z)
    m.box(x-.02,y,z+.25,x+.30,y+.02,z+.28,KW,.004)
    for i in range(4):m.push(x+.03+i*.08,y+.024,z+.26,m.rg.normal(0,.08));m.tube([[0,0,.14],[0,.004,-.06]],.0055,(FINE,'#c8a06a'),6);m.tube([[0,.004,-.06],[0,.002,-.11]],[.007,.001],(CLOTH,['#2a2420','#8a2a20','#3a5a80','#2a2420'][i]),6);m.pop()
def yakj(m,x,z,y,a=0,nx=9,ny=9,w=1.55,h=1.62): # druggist's chest: small labelled drawers, two wide ones below
    m.push(x,y,z,a);m.box(-w/2,.10,-.19,w/2,h,.17,(FINE,'#5a3018'),.01,.5);m.box(-w/2-.04,h,-.22,w/2+.04,h+.045,.21,(FINE,'#4a2614'),.008,.5);[m.box(s*(w/2-.05)-.035,0,-.14,s*(w/2-.05)+.035,.11,.14,(FINE,'#4a2614'),.005) for s in(1,-1)];m.solid(-w/2,-.2,w/2,.2,-.2,h);dx=(w-.08)/nx;dy=(h-.52)/ny;rg=m.rg
    for i in range(nx):
        for j in range(ny):
            X_=-w/2+.04+(i+.5)*dx;Y_=.44+j*dy;m.box(X_-dx*.46,Y_,.165,X_+dx*.46,Y_+dy*.90,.180,(FINE,['#a0622c','#8a4c28','#94582e'][int(rg.integers(3))]),.003 if not m.lod else 0,.4)
            if not m.lod:m.box(X_-dx*.26,Y_+dy*.50,.180,X_+dx*.26,Y_+dy*.80,.1812,(HANJI,'#e8dcc0'),0,1);m.tube([[X_-.010,Y_+dy*.34,.181],[X_,Y_+dy*.22,.190],[X_+.010,Y_+dy*.34,.181]],.0024,Wa.BRS,4)
    for s in(1,-1):m.box(s*w/4-w/4+.05,.16,.165,s*w/4+w/4-.05,.40,.180,(FINE,'#8a4c28'),.004,.5);m.lathe([(0,0),(.03,.0),(.026,.010),(0,.012)],Wa.BRS,10) if 0 else m.box(s*w/4-.05,.26,.180,s*w/4+.05,.285,.192,Wa.BRS,.003)
    m.pop()
def packs(m,x0,x1,z0,z1,y,rows=3): # packets of drugs hung from poles under the beams
    if m.lod:return
    rg=m.rg
    for z in np.linspace(z0,z1,rows):m.tube([[x0,y,z],[x1,y,z]],.014,(FINE,'#a08050'),6);Wa.strew(m,proto(Wa.packt,'packt'),[(x,y-.06-.10*(i%3),z) for i,x in enumerate(np.arange(x0+.06,x1-.04,.085))],lambda i:rotm(rg.normal(0,.3)),(1.0,1.7),['#e8dcc0','#dccfae','#efe6d0','#cfc09a'])
def yeon(m,x,z,y,a=0): # boat-shaped mortar with its wheel
    m.push(x,y,z,a);t=np.linspace(-1,1,13);m.grid(np.array([[[u*.34,.03+.10*abs(u)**2.2+(.10 if k in(0,4) else .055 if k in(1,3) else .0),(k-2)*.035*(1-.55*u*u)+0] for k in range(5)] for u in t]),np.array([[[u,k*.1] for k in range(5)] for u in t]),(BRONZE,'#4a4440'),flip=True);m.grid(np.array([[[u*.36,.02+.10*abs(u)**2.2+(.105 if k in(0,4) else .04 if k in(1,3) else -.012),(k-2)*.042*(1-.5*u*u)] for k in range(5)] for u in t]),np.array([[[u,k*.1] for k in range(5)] for u in t]),(BRONZE,'#4a4440'),flip=False)
    m.push(.05,.17,0,0,0,0);q=np.linspace(0,2*PI,25);m.push(0,0,0,0,PI/2);m.lathe([(0,-.018),(.06,-.018),(.125,-.003),(.128,0),(.125,.003),(.06,.018),(0,.018)],(BRONZE,'#3a3634'),24);m.pop();m.tube([[0,0,-.20],[0,0,.20]],.013,(FINE,'#8a5a34'),8);m.pop();[m.box(s*.22-.02,0,-.06,s*.22+.02,.03,.06,(BRONZE,'#4a4440'),.004) for s in(1,-1)];m.pop()
def jakdu(m,x,z,y,a=0): # cutter for roots: long blade hinged on a block
    m.push(x,y,z,a);m.box(-.45,0,-.10,.40,.12,.10,PW,.015,.5,ax=0);m.box(-.36,.12,-.012,.28,.17,.012,(BRONZE,'#6a6662'),.003);m.push(-.36,.17,0,0,0,.42);m.poly([(0,0),(.62,-.03),(.66,.0),(.62,.07),(0,.05)],.008,(BRONZE,'#b8b4ac'),.002);m.tube([[.62,.03,0],[.88,.05,0]],.016,(FINE,'#a07a4c'),8);m.pop();m.pop()
    Go.basket(m,x+.1,z+.45,.20,.12,y,(CLOTH,'#a88a54'))
def herbs(m,x0,x1,z0,z1,y,k0=0,dx=.44,dz=.34): # flat trays of roots, slices, bark, berries, leaves
    if m.lod:return
    rg=m.rg;k=k0
    for x in np.arange(x0+dx/2,x1-dx/2+.01,dx):
        for z in np.arange(z0+dz/2,z1-dz/2+.01,dz):
            q=k%5;k+=1;Go.tray(m,x-dx*.44,x+dx*.44,z-dz*.43,z+dz*.43,y,.035);A=dx*.30;B=dz*.28
            if q==0:Wa.strew(m,proto(Wa.root_,'root_'),[(x+rg.uniform(-A,A),y+.02+.012*(i%3),z+rg.uniform(-B,B)) for i in range(20)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.2),['#e0cca0','#cdb07c'])
            elif q==1:Wa.strew(m,proto(Wa.slic,'slic'),[(x+rg.uniform(-A,A)*1.15,y+.012+.014*rg.random(),z+rg.uniform(-B,B)*1.15) for i in range(110)],None,(.8,1.5),['#d8bc84','#c8a468','#e4d0a0'])
            elif q==2:[m.tube([[x-A+i*A*.25,y+.02+.012*(i%2),z-B],[x-A+i*A*.25,y+.022,z+B]],.011,(BEAM,rg.choice(['#8a5a3a','#6a4028','#a07048'])),6) for i in range(9)]
            elif q==3:Wa.strew(m,proto(Wa.juj,'juj'),[(x+rg.uniform(-A,A)*1.1,y+.012+.014*rg.random(),z+rg.uniform(-B,B)*1.1) for i in range(90)],None,(.45,.8),[['#7a1c1c','#a83028'],['#2a201c','#4a3a2c'],['#c8b070','#8a8a50']][k%3])
            else:Wa.strew(m,proto(Wa.strawp,'strawp'),[(x+rg.normal(0,.05),y+.014+.01*(i%4),z+rg.normal(0,.03)) for i in range(28)],lambda i:rotm(PI/2+rg.normal(0,.3)),(.7,1.1),['#7f8a54','#9a9a60','#6a6a40'])
def reed(m,x0,x1,y0,y1,z): # blind of split reeds, bound with three cords
    if m.lod:m.box(x0,y0,z-.01,x1,y1,z+.01,(MAT,'#b89a5c'),0,.8);return
    n=int((y1-y0)/.016);[m.box(x0,y0+i*.016,z-.004,x1,y0+i*.016+.0125,z+.004,(MAT,lin('#c0a062')*m.rg.uniform(.82,1.1)),0,3,ax=0) for i in range(n)];[m.box(x0+(x1-x0)*q-.005,y0,z-.007,x0+(x1-x0)*q+.005,y1,z+.007,(CLOTH,'#4a3a2a'),0,2) for q in(.08,.5,.92)];m.tube([[x0-.04,y1+.02,z],[x1+.04,y1+.02,z]],.016,KW,8)
def straw(m,x0,x1,z0,z1,y): # thin litter of straw
    m.box(x0,y,z0,x1,y+.03,z1,(MAT,'#b39a58'),.012 if not m.lod else 0,.4)
    if not m.lod:rg=m.rg;Wa.strew(m,proto(Wa.strawp,'strawp'),[(rg.uniform(x0+.1,x1-.1),y+.035,rg.uniform(z0+.1,z1-.1)) for _ in range(int((x1-x0)*(z1-z0)*16))],lambda i:rotm(rg.uniform(0,6.28)),(.9,1.6),['#c8b070','#a89050'])
# ---- gates and boards of the offices
def gto(lod,open_=1): # gate of an office of middle rank, its roof a little above the ranges on both sides
    w=3.5;Z=[-2.1,.3,2.1];b=.30;hc=3.55
    def g(m,X,Z,b):
        fill(m,(X[0]+.16,X[1]-.16),(b,b+2.95),'plank',m.rg,z=Z[1],open_=open_);beamx(m,X[0]+.14,X[1]-.14,b+3.28,Z[1],.36,.24,'beam')
        if not open_:m.solid(X[0],Z[1]-.1,X[1],Z[1]+.1,b-1,b+3.3)
        for x in X:column(m,x,Z[1],b,b+hc+.4,.18)
        if not lod:
            for i in range(20):x=-1.52+i*.16;m.box(x-.018,b+3.28,Z[1]-.018,x+.018,b+3.62,Z[1]+.018,(PAINT,REDD),.004,.8)
            for s in(1,-1):m.box(s*1.50-.14,b-.05,Z[1]-.26,s*1.50+.14,b+.16,Z[1]+.26,(GRAN,'#ded5c8'),.03,.4)
    return pav(lod,1500,[-w/2,w/2],Z,.24,b,hc,.175,lambda s,i:None if s in'FB' else V_,'gab',.45,1.1,boards=[],steps=(('F',0,3.0),('B',0,3.0)),ceil=False,furn=g)
def nam_(key):
    def f(lod):m=Mesh(1501,lod);board_(m,key,.50,3.98,2.55,.22);[m.box(s*.5-.03,4.2,2.1,s*.5+.03,4.26,2.55,Yu.IRON,.004) for s in(1,-1)];return m
    return f
# ---- State Tribunal
def hdg(lod): # long hall of nine bays, after the office's own pictures: Hodugak stands out to the south from the middle; west of it the open hall and room of the ten officers, east of it the chiefs' rooms
    m=Mesh(1502,lod);rg=m.rg;t=.62;b=1.18;hc=3.05;X=bay(9,23.6,1.10);Z=np.array([-2.9,2.6]);T=(-13.0,13.0,-4.1,3.8,t);L=5.6;D=4.4;z0=2.85
    tier(m,*T,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.9);base(m,-D/2-.9,D/2+.9,3.75,z0+L+.9,t,rg);x1=(X[1]+X[3])/2;x6=(X[6]+X[7])/2
    for x in(x1,x6):m.push(x,0,T[3]);stairs(m,2.2,t,0,rg);m.pop();m.box(x-.8,t-.05,2.72,x+.8,t+.30,3.15,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-.8,2.5,x+.8,3.15,t+.30)
    O=(1,2,4,6)
    def f(s,i):return (None if i in O else W_) if s=='F' else (D_ if i in(2,4) else W_ if i in(1,3,5,6,7) else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(6)],.40,1.6);Na.seat(m,0,Z[0]+1.25,y,0,'#7a2c2c','#b89a54',1.35,.85);sdesk(m,0,Z[0]+2.1,y,PI);[Na.candle(m,s*1.05,Z[0]+1.3,y,1.1) for s in(1,-1)]
        mats(m,[(x1+q,z) for q in(-1.5,0,1.5) for z in(-1.7,1.0)]+[(x1+s*1.9,-.35) for s in(1,-1)],y);sdesk(m,x1,-.9,y,PI);Hu.pbox(m,x1+.9,-.3,y) if hasattr(Hu,'pbox') else None;Na.pscreen(m,x1,Z[0]+.42,y,['peo%d'%(i%4) for i in range(8)],.42,1.5)
        c=(X[0]+X[1])/2;frack(m,c,Z[0]+.34,k,1.7,1.75,5);mats(m,[(c,.6)],k);sdesk(m,c,-.4,k);Hs.lampstand(m,X[0]+.4,-1.2,k)
        c=(X[3]+X[4])/2;sdesk(m,c,-.6,k);mats(m,[(c,.4)],k);Hs.quilt(m,c,k,Z[0]+.4,0,['#8a6a50','#d0c4a8'],w=.9);Hs.lampstand(m,X[3]+.4,1.4,k)
        c=(X[5]+X[6])/2;sdesk(m,c,-.7,k);Na.seat(m,c,-1.5,k,0,'#3a4a5a','#b89a54',1.3,.75);mats(m,[(c,.5)],k);bookrack(m,X[6]-.3,1.2,k,-PI/2,1.3,1.6)
        mats(m,[(x6,-.6),(x6,.9)],y);Na.seat(m,x6,-1.9,y,0,'#355a48','#b89a54',1.3,.75)
        c=(X[7]+X[8])/2;Na.seat(m,c,-1.5,k,0,'#3a4a5a','#b89a54',1.2,.75);sdesk(m,c,-.7,k);mats(m,[(c,.6)],k);c=(X[8]+X[9])/2;zelkova(m,c,Z[0]+.36,k,0,1.2,1.2);Hs.quilt(m,c,k+1.2,Z[0]+.36,0,['#7a8aa0','#c8b890'],w=.9);Hs.lampstand(m,X[9]-.4,.6,k)
    ix=[('x',X[i],Z[0],Z[1],w) for i,w in((1,1),(3,0),(4,1),(5,1),(6,0),(7,1),(8,0))]
    pav(lod,1502,X,Z,t,b,hc,.18,f,'hip',ov=1.4,hr=2.35,lift=.38,figs=0,big=.85,ceil=False,ground=False,furn=g,m=m,rooms=[(X[i],X[j],Z[0],Z[1]) for i,j in((0,1),(3,4),(5,6),(7,9))],boards=[(X[i]+.06,Z[0]+.08,X[j]-.06,Z[1]-.08) for i,j in((1,3),(4,5),(6,7))],inner=ix)
    if not lod:
        for x in(X[2],X[4],X[5]):beamz(m,Z[0]+.1,Z[1]-.1,b+hc-.10,x,.40,.28,'beam')
    def fh(m,X,Z,b):y=b+.006;[mats(m,[(q,s*1.25)],y,w=.62,d=.9) for q in(-1.2,.6) for s in(1,-1)];sdesk(m,-1.4,-1.0,y,PI/2);sdesk(m,-1.4,1.0,y,PI/2);[Na.candle(m,1.9,s*1.0,y,1.1) for s in(1,-1)]
    wing(m,lod,1503,0,z0,L,D,2,3.2,t,b,2.95,.17,lambda s,i:None if s in'LR' else 'rail',ov=1.35,boards=None,steps=(),furn=fh)
    board_(m,'s:虎頭閣',.56,b+2.95+.30,z0+L+.86,.16);return m
def latt(m,x,y,z,w,h,n=5): # small lattice of bars set in a wall that faces +z
    m.box(x-w/2,y,z-.02,x+w/2,y+h,z+.004,(STONE,'#1c1814'),0,1);[m.box(x-w/2-.05,q-.03,z-.01,x+w/2+.05,q+.03,z+.05,PW,.006,.5,ax=0) for q in(y,y+h)];[m.box(q-.033,y-.034,z-.013,q+.033,y+h+.034,z+.056,PW,.006,.5) for q in(x-w/2-.02,x+w/2+.02)]
    [m.box(x-w/2+(i+.5)*w/n-.022,y,z,x-w/2+(i+.5)*w/n+.022,y+h,z+.04,PW,.004,.6) for i in range(n)];[m.box(x-w/2,y+h*q-.012,z+.02,x+w/2,y+h*q+.012,z+.045,PW,.002,.6,ax=0) for q in(.33,.67)]
def cla(lod): # cells of the Tribunal: plastered panels with a small lattice high up and one low locked door to every room, as the pictures show; the middle one stands open
    def g(m,X,Z,b):
        k=b+.013
        for x in X[1:3]:m.box(x-.05,b,Z[0]+.1,x+.05,b+2.3,Z[1]-.1,(PLANK,'#7a6248'),.006,.6)
        for i in range(3):
            x=X[i];straw(m,x+.3,x+2.1,-1.8,.6,k);m.lathe([(.12,0),(.16,.24),(.17,.25),(.15,.24),(.11,.03),(0,.03)],(PLANK,'#7a6040'),12,x+2.05,k,-1.7);m.lathe([(.05,0),(.08,.05),(.085,.05),(.06,.01),(0,.01)],(GLAZE,'#8a8478'),12,x+.45,k,1.4)
            if i!=1:m.box(x+.4,k+.03,-1.7,x+1.1,k+.09,-1.0,(CLOTH,'#8a8272'),.03)
        m.push(X[1]+1.6,k+.06,-.6,.3);m.box(-.30,0,-.62,.30,.05,.62,PW,.008,.5);m.box(-.09,.045,-.10,.09,.054,.10,(STONE,'#14110e'),0,1);m.pop() # neck board laid by
    m=rng(lod,1504,lambda s,i:(DO if i==1 else V_) if s=='F' else V_,g,back=(),steps=((0,1.0),(1,1.4),(2,1.0)))
    if not lod:
        for i in(0,2): # low plank door with its bolt and lock near the foot
            x=-3.6+i*2.4+.62;m.box(x-.42,.53,2.08,x+.42,2.02,2.287,(PLANK,'#7a6046'),.008,.5);[m.box(x-.46,q,2.08,x+.46,q+.08,2.315,PW,.006,.6,ax=0) for q in(.48,2.0)];[m.box(x+s*.44-.043,.475,2.08,x+s*.44+.043,2.086,2.322,PW,.006,.6) for s in(1,-1)];m.box(x-.05,.74,2.28,x+.42,.81,2.335,(BEAM,'#8a7050'),.01,.6,ax=0);m.box(x+.16,.62,2.29,x+.36,.745,2.365,(BRONZE,'#4a443e'),.01);latt(m,x+1.1,1.55,2.285,.56,.62)
    return m
def jmn(lod): # small gate inside the big one, free-standing on its own platform: three openings, for the three chief judges only
    X=[-2.55,-.9,.9,2.55];Z=[-1.2,1.2]
    def g(m,X,Z,b):
        for i in range(3):fill(m,(X[i]+.13,X[i+1]-.13),(b,b+2.3),'plank',m.rg,z=0,open_=1 if i==1 else 0)
        beamx(m,X[0]+.1,X[3]-.1,b+2.42,0,.24,.18,'beam');[column(m,x,0,b,b+2.75,.13) for x in X]
    return pav(lod,1570,X,Z,.28,.36,2.65,.13,lambda s,i:None,'gab',.5,.95,boards=[],steps=(('F',0,1.7),('B',0,1.7)),ceil=False,furn=g)
def mgm(lod): # outermost gate at the end of the lane, three doors in a wall: officers used the west one, prisoners the east
    X=[-3.3,-1.2,1.2,3.3];Z=[-1.3,1.3]
    def g(m,X,Z,b):
        for i in range(3):fill(m,(X[i]+.14,X[i+1]-.14),(b,b+2.55),'plank',m.rg,z=0,open_=1 if i!=2 else 0)
        beamx(m,X[0]+.1,X[3]-.1,b+2.68,0,.26,.2,'beam');[column(m,x,0,b,b+3.05,.15) for x in X]
    return pav(lod,1571,X,Z,.20,.26,2.9,.15,lambda s,i:None if s in'FB' else V_,'gab',.55,1.0,boards=[],steps=(('F',0,2.2),('B',0,2.2)),ceil=False,furn=g)
def yjg(lod): # pavilion by the lotus pond, where they sat in the summer heat
    def g(m,X,Z,b):y=b+.006;mats(m,[(-.8,.3),(.8,.3)],y);m.push(0,y,-.4);Hs.soban(m,0,0,0) if 0 else table(m,0,0,0,.7,.45,.28,'#6a3420');m.pop()
    return pav(lod,1572,[-1.7,1.7],[-1.5,1.5],.36,.72,2.45,.13,lambda s,i:None if s=='F' else 'rail','hip',.85,1.15,boards=[(-1.6,-1.4,1.6,1.4)],steps=(('F',0,1.4),),ceil=False,furn=g)
def bgd(lod): # shrine of the office's guardian spirit, hung with cut paper
    def g(m,X,Z,b):
        table(m,0,Z[0]+.75,b,1.7,.6,.80,'#5a2a1c');m.push(0,b+1.62,Z[0]+.12);m.box(-.55,-.68,-.01,.55,.68,.0,(CLOTH,'#a8804a'),.002);m.push(0,0,.004);pict(m,'cha0',.92,1.2);m.pop();m.pop();[Na.candle(m,s*.62,Z[0]+.7,b+.80,.32) for s in(1,-1)];m.push(0,b+.80,Z[0]+.85);cens(m,.18);m.pop();[m.lathe([(0,0),(.05,.0),(.09,.05),(.095,.05),(.07,.10),(0,.13)],(GLAZE,c),14,x,b+.80,Z[0]+.62) for x,c in((-.3,'#e8e4d8'),(.3,'#c88a4a'))]
        if m.lod:return
        rg=m.rg # strips of white paper on a cord
        for x in np.arange(-1.35,1.36,.11):l=rg.uniform(.35,.6);u=np.linspace(0,1,6);G=np.array([[[x+q*.035+.02*math.sin(v*6+x*9),b+2.15-l*v,Z[0]+.35+.03*math.sin(v*5+x*5)] for v in u] for q in(-1,1)]);m.grid(G,np.stack(np.meshgrid([0,.1],u*l,indexing='ij'),-1),(HANJI,'#f4efe2'));m.grid(G,np.stack(np.meshgrid([0,.1],u*l,indexing='ij'),-1),(HANJI,'#f4efe2'),flip=True)
    return pav(lod,1505,[-1.6,1.6],[-1.5,1.5],.30,.32,2.35,.13,lambda s,i:PO if s=='F' else V_,'gab',.6,.85,boards=[],steps=(('F',0,1.4),),ceil=False,furn=g)
def chu(lod): # place of questioning before Hodugak: mats, a chair for the accused, a bench, rods in their stand
    m=Mesh(1506,lod);rg=m.rg;m.box(-1.5,.0,-1.1,1.5,.02,1.1,(MAT,'#bfa76a'),.004,.6,ax=0);m.box(-3.6,.0,-.5,-2.2,.02,.9,(MAT,'#c9b478'),.004,.6,ax=0);m.box(2.2,.0,-.5,3.6,.02,.9,(MAT,'#c9b478'),.004,.6,ax=0)
    m.push(0,.02,-.1);[m.box(s*.27-.035,0,q*.24-.035,s*.27+.035,1.12 if q>0 else .46,q*.24+.035,PW,.006,.6) for s in(1,-1) for q in(1,-1)];m.box(-.34,.44,-.32,.34,.49,.30,PW,.01,.5);[m.box(-.27,y,.215,.27,y+.09,.265,PW,.006,.5,ax=0) for y in(.72,.98)];[m.box(s*.27-.03,.66,-.24,s*.27+.03,.71,.24,PW,.006,.5,ax=2) for s in(1,-1)];m.tube([[s_,.53,z_] for s_,z_ in((-.2,-.1),(.0,.12),(.2,-.06),(.05,-.2),(-.18,-.02))],.014,(MAT,'#b89a5c'),6);m.solid(-.34,-.32,.34,.30,-.1,1.1);m.pop()
    m.push(-1.05,.02,.55,PI/2-.2);m.box(-.85,.34,-.21,.85,.40,.21,PW,.012,.5,ax=0);[m.box(x-.04,0,z-.04,x+.04,.34,z+.04,PW,.01) for x in(-.7,.7) for z in(-.15,.15)];m.solid(-.85,-.21,.85,.21,-.1,.4);m.pop()
    m.push(3.9,0,-1.3);[m.box(s*.55-.05,-.2,-.05,s*.55+.05,1.05,.05,PW,.01) for s in(1,-1)];m.box(-.6,.86,-.05,.6,.94,.05,PW,.01,.6,ax=0);[m.tube([[-.42+i*.14,.0,.22],[-.42+i*.14,1.85,-.02]],[.022,.026],(FINE,'#9a3024' if i%2 else '#b0402c'),7) for i in range(7)];m.solid(-.6,-.2,.6,.3,-.2,1.);m.pop();return m
# ---- the prison
def rws(lod): # round wall of the gaol: broken stone in lime under tiles, one plank door toward the office
    m=Mesh(1507,lod);rg=m.rg;n=26;R=12.75;h=3.25;L=2*R*math.tan(PI/n)+.03;a0=.165
    for k in range(n):
        a=a0+k*2*PI/n;m.push(R*math.sin(a),0,R*math.cos(a),a)
        if k==0: # door
            w=1.35
            for s in(1,-1):
                m.box(s*(w/2+.12)-.12,-.3,-.16,s*(w/2+.12)+.12,2.72,.16,(BEAM,'#a48c70'),.012,.7)
                for sg in(1,-1):
                    x0,x1=sorted((s*(w/2+.2),s*L/2));m.push(0,0,0,0 if sg>0 else PI);q0,q1=(x0,x1) if sg>0 else(-x1,-x0);m.box(q0,-1.,-.02,q1,h-.1,.31,(GRAN,'#b9ad9c'),.01,.8);m.pop()
                m.solid(min(s*(w/2),s*L/2),-.33,max(s*(w/2),s*L/2),.33,-1,h)
            m.box(-w/2-.3,2.52,-.19,w/2+.3,2.74,.19,(BEAM,'#a48c70'),.012,.7,ax=0);m.box(-L/2,2.74,-.29,L/2,h-.1,.29,(LIME,'#ddd3bf'),.004,.9);m.box(-w/2,-.1,-.12,w/2,.12,.12,(GRAN,GR),.02,.6);m.floor(-w/2,-.4,w/2,.4,.12)
            m.push(-w/2,0,-.05,-1.9);m.box(0,.14,-.035,w-.02,2.50,.035,PW,.006,.5);[m.box(.02,y,.035,w-.04,y+.12,.075,PW,.006,.6,ax=0) for y in(.45,1.3,2.1)];m.box(w-.42,1.18,.07,w-.06,1.30,.14,(BRONZE,'#4a443e'),.01);m.pop()
        else:
            for sg in(1,-1):
                m.push(0,0,0,0 if sg>0 else PI);hwabang(m,-L/2,L/2,.30,h-.12,.16,rg)
                if lod:m.box(-L/2,-1.3,0,L/2,.30,.30,(GRAN,GR),0,3)
                else:st2(m,-L/2,L/2,-.06,.30,.31,rg,dep=.3);m.box(-L/2,-1.3,0,L/2,-.06,.32,(GRAN,'#b9b0a4'),0,.9)
                m.pop()
            [m.solid(-L/2+j*L/3,-.33,-L/2+(j+1)*L/3,.33,-1.4,h) for j in range(3)]
        gable(m,L+.04,.44,h-.36,.42,0,(0,0),slope=.52,plain=True);m.pop()
    return m
def cell(lod,n,seed): # block of cells: thick planks to the waist, close wooden bars above, so that the air could pass; the last door stands open
    X=np.linspace(-n*1.2,n*1.2,n+1);b0=.44
    def g(m,X,Z,b):
        k=b+.02
        for x in X[1:-1]:m.box(x-.05,b,Z[0]+.08,x+.05,b+2.2,Z[1]-.08,(PLANK,'#6e563c'),.006,.6);m.solid(x-.05,Z[0],x+.05,Z[1],b-1,b+2.2)
        for i in range(n):
            x=X[i];straw(m,x+.12,x+2.28,Z[0]+.12,Z[1]-.2,k);m.lathe([(.13,0),(.17,.26),(.18,.27),(.16,.26),(.12,.03),(0,.03)],(PLANK,'#6a5236'),12,x+2.05,k,Z[0]+.4);m.lathe([(.05,0),(.08,.05),(.085,.05),(.06,.01),(0,.01)],(GLAZE,'#7a7468'),12,x+.5,k+.03,Z[1]-.6)
            if i==0:m.push(x+1.2,k+.04,.1,.5);m.box(-.16,0,-.55,.16,.04,.55,PW,.008,.5);m.box(-.07,.036,-.35,.07,.044,-.2,(STONE,'#14110e'),0,1);m.pop()
            z=Z[1];D0=x+1.22;D1=x+2.08;top=b+2.18;T=(PLANK,'#80684a');B=(BEAM,'#94795a') # front: x+.14 .. x+2.26, its door between D0 and D1
            for p,q in((x+.13,D0-.07),(D1+.07,x+2.27)):
                m.box(p,b,z-.05,q,b+1.02,z+.05,T,.008,.5,ax=0);m.box(p,b+1.02,z-.07,q,b+1.12,z+.07,B,.01,.6,ax=0);m.solid(p,z-.08,q,z+.08,b-1,b+2.2)
                for h in(.33,.67):m.box(p,b+h,z+.05,q,b+h+.012,z+.053,(STONE,'#2a221a'),0,1,ax=0)
                k_=max(1,int(round((q-p)/.125)));[m.box(p+(j+.5)*(q-p)/k_-.034,b+1.10,z-.034,p+(j+.5)*(q-p)/k_+.034,top,z+.034,B,.008,.6) for j in range(k_)]
            m.box(x+.13,top,z-.075,x+2.27,top+.14,z+.075,B,.01,.6,ax=0);[m.box(q-.07,b,z-.08,q+.07,top+.004,z+.08,B,.01,.6) for q in(D0,D1)]
            sh=i<n-1;m.push(D0+.07,0,z+.02,0 if sh else -1.9);w=D1-D0-.14;m.box(0,b+.06,-.035,w,b+1.86,.035,(PLANK,'#7a6046'),.008,.5);[m.box(.01,q,.035,w-.01,q+.10,.075,PW,.006,.6,ax=0) for q in(b+.28,b+1.50)]
            if sh:m.box(w-.42,b+.16,.035,w+.14,b+.235,.10,B,.01,.6,ax=0);m.box(w-.16,b+.03,.08,w+.04,b+.17,.155,(BRONZE,'#4a443e'),.01);m.solid(0,-.05,w,.08,b-1,b+2)
            m.pop();m.box(D0+.07,b+1.92,z-.05,D1-.07,top,z+.05,T,.006,.5,ax=0)
            m.box(x+.35,b+.72,Z[0]-.09,x+.75,b+.98,Z[0]+.09,(STONE,'#14110e'),0,1);[m.box(x+q-.02,b+.68,Z[0]-.115,x+q+.02,b+1.02,Z[0]-.05,PW,.004,.5) for q in(.33,.77)] # hole in the back wall: food, water, air
        m.box(X[0],b,Z[0]+.02,X[-1],b+.02,Z[1]-.02,(PLANK,'#7a6248'),0,.6,ax=0)
    return pav(lod,seed,X,[-1.55,1.55],.24,b0,2.35,.14,lambda s,i:dict(style='none') if s=='F' else V_,'gab',.45,.95,boards=[],steps=(('F',X[0]+1.65,1.),),ceil=False,furn=g)
def jof(lod): # office of three bays: one room open for the officer on duty, clerks to the left, keys on their board
    X=bay(3,8.0,1.12);f=lambda s,i:(DO if i==0 else None if i==1 else D_) if s=='F' else (W_ if i!=1 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;sdesk(m,0,-.5,y,PI);Na.seat(m,0,-1.2,y,0,'#3a4a5a','#8a7a54',1.2,.7);frack(m,-.8,Z[0]+.3,y,1.1,1.6,4);m.push(.75,b+1.45,Z[0]+.14);m.box(-.5,-.32,-.02,.5,.32,.02,PW,.006)
        for i in range(8):m.box(-.40+i*.115,.12,.02,-.38+i*.115,.15,.06,(BRONZE,'#5a5048'),.002);m.box(-.402+i*.115,-.16+.02*(i%3),.035,-.378+i*.115,.13,.043,(BRONZE,'#8a7a50'),.002)
        m.pop();sdesk(m,X[0]+1.2,-.5,k);mats(m,[(X[0]+1.2,.4),(X[2]+1.2,.3)],k);Hs.lampstand(m,X[0]+.4,-1.2,k);frack(m,X[2]+1.2,Z[0]+.32,k,1.8,1.6,4);Hs.quilt(m,X[2]+.6,k,.9,0,['#7a8aa0','#c8b890'],w=.8)
    return pav(lod,1510,X,[-2.1,2.1],.42,.76,2.5,.14,f,'gab',.85,1.1,rooms=((X[0],X[1],-2.1,2.1),(X[2],X[3],-2.1,2.1)),inner=(('x',X[1],-2.1,2.1,0),('x',X[2],-2.1,2.1,0)),boards=[(X[1]+.06,-2.02,X[2]-.06,2.02)],steps=(('F',0,2.0),),ceil=False,furn=g)
# ---- bureau of painting
def sto(lod): # painters' hall: seven bays, every door folded up to the light
    X=bay(7,18.2,1.06);Z=[-3.0,3.0];f=lambda s,i:'lift' if s=='F' else (W_ if i in(1,2,4,5) else V_) if s=='B' else (W_ if s in'LR' else V_)
    def g(m,X,Z,b):
        y=b+.006;rg=m.rg
        # a sun-and-moon screen for a throne, on a low frame, nearly done
        m.box(-1.75,y,-1.55,1.75,y+.05,.35,KW,.01,.6);m.push(0,y+.052,-.60,0,-PI/2);pict(m,'obong',3.3,1.72);m.pop();[dishes(m,x,z,y,6,.05,k) for x,z,k in((-1.4,.75,0),(.2,.72,3),(1.2,.85,5),(-2.35,-.9,2))]
        # tables of the others: flowers, a tiger, a landscape in outline, a map, plates for a book of rites
        laid(m,X[0]+1.4,.6,y,'t:line',1.25,.69,0,'#4a5a48');dishes(m,X[0]+2.2,.35,y,3,.045,6);laid(m,X[1]+1.4,-.9,y,'p:tigr',.62,.86,0);dishes(m,X[1]+2.0,-1.1,y,6,.05,1);laid(m,X[1]+1.2,1.4,y,'p:plum',.46,.90,PI);dishes(m,X[1]+1.7,1.5,y,3,.045,0)
        laid(m,X[5]+.9,-.8,y,'peo1',.50,.92,0,'#4a5a48');dishes(m,X[5]+1.5,-.9,y,6,.05,4);laid(m,X[5]+1.0,1.3,y,'map',1.1,.9,PI,'#8a3a30');dishes(m,X[5]+1.9,1.2,y,3,.045,2);laid(m,X[6]+1.4,.2,y,'edict',.72,.86,0);dishes(m,X[6]+2.0,.0,y,3,.045,6)
        # on the back wall: finished sheets; racks of rolls; a big frame with silk stretched on it
        for i,k in((0,'p:cran'),(3,'p:lotu'),(6,'p:carp')):scroll(m,(X[i]+X[i+1])/2,b+2.25,Z[0]+.13,k,.62,1.15)
        m.push(X[6]+1.6,y,Z[0]+.75,-.25,-.16);[m.box(s*.62-.03,0,-.03,s*.62+.03,1.9,.03,KW,.006,.6) for s in(1,-1)];[m.box(-.65,q,-.03,.65,q+.06,.03,KW,.006,.6,ax=0) for q in(.06,1.84)];m.box(-.60,.12,-.004,.60,1.84,.004,(CLOTH,'#e6dcc2'),0,.5);m.pop();m.solid(X[6]+.9,Z[0]+.4,X[6]+2.3,Z[0]+1.1,y-1,y+1.8)
        for x in(X[0]+.45,X[4]+1.2):
            m.push(x,y,Z[0]+.42);[m.box(-.5,q,-.18,.5,q+.02,.18,KW,.004,.5) for q in(.05,.40,.75)];[m.box(s*.5-.02,0,-.18,s*.5+.02,.95,.18,KW,.004,.5) for s in(1,-1)];O=[(-.40+.09*(i%10),.09+.35*(i//20)+.07*((i//10)%2)+.02,0) for i in range(56)];m.scatter(proto(Go.prollf,'proll'),np.array([rotm(rg.normal(0,.04))*.62 for _ in O]),np.array(O),tint=.1,cols=[lin(['#e9dfc4','#d8c8a0','#c8b890'][i%3]) for i in range(len(O))]);m.pop()
        [mats(m,[(x,z)],y,w=.62,d=.62) for x,z in((X[0]+1.4,1.35),(X[1]+1.4,-.05),(X[1]+1.2,.5),(-1.0,1.35),(.9,1.35),(X[5]+.9,.05),(X[5]+1.0,.45),(X[6]+1.4,1.0),(-2.6,-.2))];Go.brazier(m,X[2]+.5,2.2,y)
    m=pav(lod,1511,X,Z,.50,.94,2.75,.155,f,'gab',.95,1.3,steps=(('F',0,2.6),),ceil=False,furn=g)
    low(m,X[0]+.2,-1.6,3.0,.94,.55);low(m,1.6,X[-1]-.2,3.0,.94,.55);return m
def mnt(lod): # mounting room: paste, wide brushes, scrolls drying flat against boards
    def g(m,X,Z,b):
        table(m,X[1]+.4,.1,b,2.6,1.0,.62,'#7a5236');m.box(X[1]-.75,b+.62,-.30,X[1]+1.55,b+.626,.42,(HANJI,'#f2ead6'),0,.5);m.push(X[1]+.2,b+.629,.05,0,-PI/2);pict(m,'p:orch',.42,.62);m.pop();m.lathe([(.12,0),(.18,.10),(.185,.10),(.15,.05),(0,.04)],(GLAZE,'#8a8478'),16,X[1]+1.45,b+.62,-.15);m.lathe([(0,.075),(.165,.075)],(LIME,'#ece6d4'),14,X[1]+1.45,b+.62,-.15);m.box(X[1]+1.0,b+.63,.25,X[1]+1.3,b+.66,.33,KW,.006);m.box(X[1]+1.02,b+.60+.03,.33,X[1]+1.28,b+.645,.40,(CLOTH,'#c8b48a'),.003)
        for x,k,w,h in((X[0]+.6,'p:bamb',.40,.95),(X[0]+1.45,'ink2',.46,.95),(X[1]+.5,'peo2',.46,.95),(X[1]+1.6,'mun1',.46,.95)):scroll(m,x,b+2.05,Z[0]+.12,k,w,h)
        Na.pscreen(m,X[2]+1.3,Z[0]+.6,b,['peo0','peo1','peo2','peo3'],.42,1.4);O=[(X[2]+.5+(i%6)*.075,b+.04+.065*(i//6),.9) for i in range(22)];m.scatter(proto(Go.prollf,'proll'),np.array([rotm(0)]*22),np.array(O),tint=.1,cols=[lin('#e9dfc4')]*22);Go.jar(m,X[2]+2.0,1.3,.5,b);mats(m,[(X[1]+.4,1.2)],b)
    return rng(lod,1512,lambda s,i:OP if s=='F' and i==1 else DO if s=='F' and i==2 else W_ if s=='F' else V_,g,back=(0,2),steps=((1,1.6),))
def clr(lod): # colour store: minerals ground in bowls, glue kept warm, jars and paper
    def g(m,X,Z,b):
        rg=m.rg;table(m,X[1]+1.2,Z[0]+.65,b,2.2,.7,.66,'#7a5236')
        for i in range(18):x=X[1]+.32+(i%9)*.22;z=Z[0]+.48+.27*(i//9);r=.085;m.lathe([(r*.45,0),(r*.5,.012),(r*.8,.035),(r,.062),(r*.97,.062),(r*.72,.035),(0,.018)],(GLAZE,'#d8dcd4'),14,x,b+.66,z);m.lathe([(r*.88,.052),(r*.5,.078),(0,.092)],(EARTH2,np.clip(lin(PIG[(i*3+i//9)%8])*3.0,0,6)),12,x,b+.66,z,wob=.05)
        for i in range(3):x=X[1]+.5+i*.7;m.lathe([(.12,0),(.21,.10),(.23,.13),(.21,.13),(.12,.03),(0,.03)],(GLAZE,'#c8c4b4'),18,x,b,.55);m.lathe([(0,.06),(.155,.075)],(EARTH2,np.clip(lin(PIG[i*2])*2.6,0,6)),14,x,b,.55);m.tube([[x+.02,b+.06,.55],[x+.12,b+.30,.62]],[.028,.018],(GRAN,'#d8d0c4'),8)
        Go.brazier(m,X[2]+.5,.9,b);m.lathe([(.09,.22),(.12,.30),(.10,.38),(.11,.39),(.09,.38),(0,.36)],(BRONZE,'#3a3634'),16,X[2]+.5,b,.9);[Go.jar(m,X[2]+.5+i*.5,Z[0]+.5,.6-.06*i,b) for i in range(4)];[m.box(X[0]+.3+i*.62,b,Z[0]+.25,X[0]+.85+i*.62,b+.35+.1*i,Z[0]+.70,(HANJI,'#e9e0c8'),.01,.3) for i in range(3)];Go.chest(m,X[2]+1.7,.9,0,b)
    return rng(lod,1513,lambda s,i:(OP if i else PC) if s=='F' else V_,g,back=(0,1,2),steps=((1,1.4),(2,1.2)))
def fra(lod): # in the yard: silk sized and stretched on frames, dyed paper on a line
    m=Mesh(1514,lod);rg=m.rg
    for i,(x,z,a,c) in enumerate(((-2.4,-.3,.15,'#e8dfc8'),(-.4,.1,-.08,'#e2d6b8'),(1.7,-.2,.2,'#ece4d0'))):
        m.push(x,.02,z,a,-.20);[m.box(s*.72-.035,0,-.03,s*.72+.035,2.05,.03,KW,.006,.6) for s in(1,-1)];[m.box(-.76,q,-.035,.76,q+.07,.035,KW,.006,.6,ax=0) for q in(.10,1.92)];m.box(-.66,.20,-.003,.66,1.90,.003,(CLOTH,c),0,.4)
        if not lod:
            for q in np.arange(.26,1.9,.12):[m.tube([[s*.66,q,.0],[s*.70,q+.02,.034]],.004,(MAT,'#c8b078'),4,cap=False) for s in(1,-1)]
        m.tube([[0,1.7,-.03],[0,.36,-.95]],.022,PW,6);m.pop();m.solid(x-.7,z-.5,x+.7,z+.2,-.2,1.9)
    for x in(3.2,6.6):m.tube([[x,-.3,.2],[x,1.95,.2]],.035,PW,8);m.solid(x-.06,.14,x+.06,.26,-.2,1.9)
    m.tube([[3.2,1.86,.2],[4.9,1.80,.2],[6.6,1.86,.2]],.006,(MAT,'#b8a070'),5)
    for i,c in enumerate(('#e8dcc0','#c86a5a','#7a94a8','#d8b860','#8aa07a','#e8dcc0')):
        x=3.55+i*.5;u=np.linspace(0,1,8);G=np.array([[[x+q*.2,1.82-.62*v,.2+.05*math.sin(v*3+i)] for v in u] for q in(-1,0,1)]);U=np.array([[[q*.2,v*.6] for v in u] for q in(-1,0,1)]);m.grid(G,U,(HANJI,c));m.grid(G,U,(HANJI,c),flip=True)
    return m
# ---- people's clinic
def cln(lod): # hall of the clinic: physicians in the middle, women seen by the uinyeo in the room at the east end, a sick room at the west
    X=bay(7,17.6,1.06);Z=np.array([-3.0,1.3,2.6]);f=lambda s,i:None if s=='F' else ((D_ if i==3 else W_) if i in(2,3,4) else W_ if i in(1,5) else V_) if s=='B' else None if i==(0 if s=='R' else 1) else V_
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;yakj(m,X[2]+.95,Z[0]+.36,y);yakj(m,X[5]-.95,Z[0]+.36,y);packs(m,X[2]+.2,X[5]-.2,-2.1,-1.1,b+2.45,3)
        for x,c in((-1.5,'#355a48'),(1.6,'#3a4a5a')):Na.seat(m,x,-1.5,y,0,c,'#8a7a54',1.2,.7,False);sdesk(m,x,-.75,y,PI);mats(m,[(x,.35)],y);m.box(x-.50,y,-.25,x-.28,y+.07,-.11,(CLOTH,'#c8d0d4'),.03,.2)
        m.push(0,y,-1.9);table(m,0,0,0,.8,.4,.42,'#6a3420');m.pop();[m.lathe([(.03,0),(.045,.06),(.03,.10),(.034,.105),(0,.10)],(GLAZE,['#e6e4da','#5a7a90','#8fa858'][i]),12,-.25+i*.22,y+.42,-1.9) for i in range(3)];yeon(m,-.0,1.0,y,.2)
        # women's room: needles laid out, bedding, herbs
        c=X[5]+1.4;Hs.quilt(m,X[7]-.6,k,-2.4,0,['#e4dcc6','#c8b088','#6a7f9c'],w=.9);m.box(c-.45,k,-.9,c+.45,k+.06,1.0,(CLOTH,'#e0d8c4'),.03,.3);m.box(c-.28,k+.06,-.85,c+.28,k+.17,-.60,(CLOTH,'#b86a5a'),.05,.2);sdesk(m,c+1.6,-.8,k,0,False);m.box(c+1.3,k+.30,-.95,c+1.75,k+.312,-.65,(CLOTH,'#8a2a34'),.003) if 0 else None;Hs.lampstand(m,c+1.7,-1.7,k);Go.brazier(m,c+1.2,.6,k);zelkova(m,X[6]+1.0,Z[0]+.36,k,0,1.2,1.1,'#7a4426')
        # sick room
        for i in range(3):x=X[0]+.75+i*1.35;m.box(x-.42,k,-2.2,x+.42,k+.06,-.45,(CLOTH,['#d8d0bc','#c8c0a8','#d0c4a8'][i]),.03,.3);m.box(x-.24,k+.06,-2.15,x+.24,k+.16,-1.95,(CLOTH,'#8a8a80'),.05,.2);m.lathe([(.05,0),(.08,.05),(.085,.05),(.06,.01),(0,.01)],(GLAZE,'#dfe4da'),12,x+.2,k,-.2)
        Hs.lampstand(m,X[0]+.4,.7,k)
    m=pav(lod,1516,X,Z,.55,.98,2.75,.155,f,'gab',.95,1.35,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[2],Z[0],Z[1]),(X[5],X[7],Z[0],Z[1])),boards=[(X[2]+.06,Z[0]+.08,X[5]-.06,Z[1]-.02),(X[0]+.1,Z[1]+.06,X[7]-.1,Z[2]-.08)],
     inner=(('z',Z[1],X[0],X[1],1),('z',Z[1],X[1],X[2],0),('x',X[2],Z[0],Z[1],0),('x',X[5],Z[0],Z[1],0),('z',Z[1],X[5],X[6],1),('z',Z[1],X[6],X[7],0)),steps=(('F',0,3.0),('F',X[6],1.6)),ceil=False,furn=g)
    if not lod:[m.box(X[i]+.12,.98+2.75-.38,Z[1]-.08,X[i+1]-.12,.98+2.75+.36,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,1,5,6)]
    return m
def hrb(lod): # herb store and grinding room
    def g(m,X,Z,b):
        sacks(m,X[0]+.5,Z[0]+.5,b,2,2,3,'#e8dcc0');[Go.basket(m,X[0]+.5+i*.62,1.2,.26,.34,b,(CLOTH,c)) for i,c in enumerate(('#8a9a5a','#c8a468','#8a5a3a'))];yakj(m,X[1]+1.2,Z[0]+.36,b,0,8,9,1.5);jakdu(m,X[1]+.7,.55,b,.2);yeon(m,X[1]+1.75,.7,b,-.3);m.push(X[2]+.6,b,Z[0]+.35);[m.box(-.5,q,-.2,1.7,q+.025,.2,PW,.004,.5,ax=0) for q in(.35,.85,1.35)];[m.box(x-.03,0,-.2,x+.03,1.9,.2,PW,.004,.6) for x in(-.5,1.7)];m.pop();herbs(m,X[2]+.12,X[2]+2.3,Z[0]+.17,Z[0]+.53,b+.88,2);herbs(m,X[2]+.12,X[2]+2.3,Z[0]+.17,Z[0]+.53,b+.38,0);[Go.jar(m,X[2]+.4+i*.5,Z[0]+.35,.34,b+1.375) for i in range(4)];packs(m,X[1]+.2,X[3]-.2,-.6,.4,b+2.25,2);m.lathe([(0,0),(.20,0),(.24,.42),(.25,.43),(.18,.42),(.12,.12),(0,.10)],(BEAM,'#a08868'),18,X[2]+1.5,b,.9);m.tube([[X[2]+1.5,b+.14,.9],[X[2]+1.62,b+1.05,1.0]],[.05,.035],(BEAM,'#b8a080'),8)
    return rng(lod,1517,lambda s,i:OP if s=='F' else V_,g,back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def sch(lod): # schoolroom of the uinyeo, bond girls taught medicine: books of prescriptions, rows of low tables
    X=bay(4,10.4);f=lambda s,i:(DO if i==1 else None if i==2 else D_) if s=='F' else (W_ if i in(1,2) else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;P=[(X[2]+.8,.2,0),(X[2]+1.9,.2,0),(X[2]+.8,1.2,0),(X[2]+1.9,1.2,0)];Sg.readers(m,P,y);sdesk(m,X[2]+1.3,-1.2,y,PI);bookrack(m,X[2]+1.3,Z[0]+.3,y,0,1.8,1.5,4);Sg.readers(m,[(X[1]+.8,-.3,0),(X[1]+1.8,-.3,0),(X[1]+1.3,.8,0)],k);zelkova(m,X[3]+1.3,Z[0]+.36,k,0,1.1,1.2);Hs.quilt(m,X[3]+.8,k,1.0,0,['#e4dcc6','#6a7f9c'],w=.8);Hs.lampstand(m,X[1]+.4,-1.4,k)
    return pav(lod,1518,X,[-2.2,2.2],.42,.80,2.5,.14,f,'gab',.85,1.15,rooms=((X[0],X[2],-2.2,2.2),(X[3],X[4],-2.2,2.2)),inner=(('x',X[2],-2.2,2.2,1),('x',X[3],-2.2,2.2,0),('x',X[1],-2.2,2.2,0)),boards=[(X[2]+.06,-2.12,X[3]-.06,2.12)],steps=(('F',X[2]+1.3,1.8),),ceil=False,furn=g)
def boi(lod): # row of clay stoves with pots of medicine, paper tied over their mouths, under a straw roof
    m=Mesh(1519,lod);rg=m.rg;P=[(-2.6,.9),(2.6,.9),(-2.6,-.9),(2.6,-.9)]
    for x,z in P:m.tube([[x,-.3,z],[x,2.05 if z>0 else 2.35,z]],.055,PW,8);m.solid(x-.08,z-.08,x+.08,z+.08,-.3,2)
    n=13;u=np.linspace(-3.0,3.0,n);v=np.linspace(-1.35,1.4,6);G=np.array([[[a,2.52-.17*(c+1.35)+.02*math.sin(a*3+c*5),c] for c in v] for a in u]);U=np.stack(np.meshgrid(u/.9,v/.9,indexing='ij'),-1);m.grid(G,U,(MAT,'#a08c60'),flip=True);Q=G.copy();Q[...,1]-=.13;m.grid(Q,U,(MAT,'#8a7850'));m.box(-3.0,1.93,1.36,3.0,2.07,1.42,(MAT,'#a89464'),.02,.6,ax=0);[m.tube([[-2.7,q,z],[2.7,q,z]],.04,PW,8) for q,z in((2.03,.9),(2.33,-.9))]
    for i in range(6):
        x=-2.1+i*.84;m.lathe([(.17,0),(.20,.05),(.18,.24),(.20,.28),(.15,.28),(.13,.12),(0,.10)],(EARTHW,'#a8927a'),18,x,0,0);m.box(x-.06,.03,.15,x+.06,.13,.20,(STONE,'#181412'),.01);m.lathe([(.10,.115),(0,.13)],(GLOW,'#e07a3a'),10,x,0,0) if i%2==0 else None
        m.lathe([(.05,.27),(.12,.33),(.135,.41),(.10,.50),(.105,.515),(0,.525)],(GLAZE,['#4a3020','#6a4a30','#3a2a20'][i%3]),18,x,0,0);m.lathe([(.112,.50),(.108,.522),(0,.535)],(HANJI,'#e8dcc0'),16,x,0,0);m.tube([[x+.11,.43,0],[x+.27,.46,0]],.016,(GLAZE,'#4a3020'),7)
    m.solid(-2.3,-.22,2.3,.22,-.2,.55);Hs.firewood(m,-2.3,-.75,1.2,.0) if 0 else None
    for i in range(3):Go.basket(m,-1.6+i*.9,-.72,.22,.26,0,(STONE,'#2a2522') if i==1 else(CLOTH,'#a89060'))
    return m
def hbd(lod): # beds of medicinal plants, each with its label on a stake
    m=Mesh(1520,lod);rg=m.rg
    for i in range(4):
        x=-3.0+i*2.0;V=np.linspace(-3,3,5 if lod else 13);A=(-.8,-.6,0,.6,.8);m.grid(np.array([[[x+u,.15*max(0,1-(abs(u)/.8)**4)-.03,z] for u in A] for z in V]),np.array([[[u,z] for u in A] for z in V])/1.6,(EARTH2,'#7a6448'),flip=True)
        if lod:m.box(x-.55,.1,-2.7,x+.55,.45,2.7,(CLOTH,'#4f7238'),0,1);continue
        if i==0:rowof(m,PEO('#e8dce0',4),[(x+s*.32,.10,z+rg.normal(0,.05)) for s in(1,-1) for z in np.arange(-2.6,2.7,.85)],(.7,1.))
        elif i==1:rowof(m,leafball('yakcho',40,.17,.34,'#5a8240',flat=1.6),[(x+s*.30,.10,z+rg.normal(0,.04)) for s in(1,0,-1) for z in np.arange(-2.7,2.8,.42)],(.8,1.15))
        elif i==2:rowof(m,leafball('ssuk',34,.22,.20,'#8a9a78',flat=.9),[(x+s*.28,.10,z+rg.normal(0,.04)) for s in(1,-1) for z in np.arange(-2.7,2.8,.40)],(.8,1.2))
        else:rowof(m,PEO('#b03050',5),[(x+s*.32,.10,z+rg.normal(0,.05)) for s in(1,-1) for z in np.arange(-2.6,2.7,.85)],(.7,1.))
        m.box(x-.04,-.1,2.98,x+.04,.62,3.0,(PLANK,'#b8a080'),.004)
    return m
def drh(lod): # racks in the sun with cut roots and leaves
    m=Mesh(1521,lod);rg=m.rg
    for i,(x,z) in enumerate(((-2.1,0),(.0,.1),(2.1,-.05))):
        [m.box(x+s*.9-.025,-.05,z+q*.5-.025,x+s*.9+.025,.62,z+q*.5+.025,PW,.005) for s in(1,-1) for q in(1,-1)];[m.box(x-.95,.60,z+q*.5-.03,x+.95,.65,z+q*.5+.03,PW,.006,.6,ax=0) for q in(1,-1)];m.box(x-.93,.65,z-.52,x+.93,.665,z+.52,(MAT,'#c0a878'),.003,.4);herbs(m,x-.92,x+.92,z-.52,z+.52,.668,i*2,.46,.345);m.solid(x-.95,z-.55,x+.95,z+.55,-.1,.7)
        if lod:m.box(x-.9,.665,z-.5,x+.9,.70,z+.5,(CLOTH,['#c8a468','#8a8a54','#b88a5a'][i]),0,1)
    return m
# ---- music institute
def janggu(m,x,z,y,a=0): # hourglass drum
    m.push(x,y+.21,z,a,0,PI/2);m.lathe([(.0,-.29),(.155,-.29),(.165,-.24),(.10,-.12),(.05,-.04),(.05,.04),(.10,.12),(.165,.24),(.155,.29),(0,.29)],(FINE,'#8a2a20'),18);[m.lathe([(0,s*.296),(.20,s*.294),(.205,s*.286)],(HANJI,'#e8dcc0'),18) for s in(1,-1)]
    if not m.lod:
        for i in range(8):a_=i*PI/4;b_=a_+PI/8;m.tube([[.2*math.cos(a_),-.288,.2*math.sin(a_)],[.2*math.cos(b_),.288,.2*math.sin(b_)]],.004,(CLOTH,'#a03028'),4,cap=False)
    m.pop()
def haeg(m,x,z,y,a=0): # two-stringed fiddle and flutes on a stand
    m.push(x,y,z,a);m.box(-.45,0,-.12,.45,.05,.12,KW,.008);[m.box(s*.40-.02,.05,-.02,s*.40+.02,.62,.02,KW,.005) for s in(1,-1)];m.box(-.42,.50,-.03,.42,.55,.03,KW,.005,.5,ax=0)
    for i in range(3):m.tube([[-.30+i*.16,.10,.06],[-.30+i*.16,.78,-.02]],.012,(FINE,['#c8a060','#b88a4a','#8a5a30'][i]),8)
    m.push(.26,.05,.05,0,-.08);m.tube([[0,.05,0],[0,.72,0]],.010,(FINE,'#5a2a1a'),7);m.lathe([(0,-.06),(.055,-.06),(.055,.06),(0,.06)],(FINE,'#a87a4a'),14,0,.09,0);[m.tube([[s*.012,.09,.05],[s*.010,.62,.02]],.0015,(CLOTH,'#e8dcc0'),3,cap=False) for s in(1,-1)];m.pop();m.pop()
def jng(m,x,z,y,R=.20,a=0): # hanging gong
    m.push(x,y,z,a);[m.box(s*(R+.12)-.025,0,-.03,s*(R+.12)+.025,2.4*R+.55,.03,KW,.006) for s in(1,-1)];[m.box(s*(R+.12)-.03,0,-.22,s*(R+.12)+.03,.06,.22,KW,.006) for s in(1,-1)];m.box(-R-.18,2.4*R+.52,-.03,R+.18,2.4*R+.58,.03,KW,.006,.6,ax=0);m.push(0,R+.30,0,0,PI/2);m.lathe([(0,.0),(R*.95,.0),(R,-.05),(R*.96,-.05),(R*.90,-.012),(0,-.010)],(BRONZE,'#c8a24e'),24);m.pop();m.pop()
def prh(lod): # long practice hall, open to the yard
    X=bay(7,18.2,1.04);f=lambda s,i:None if s=='F' else (D_ if i==3 else W_ if i%2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;[J.zither(m,X[0]+1.35+i*1.75,.4+.9*(j),y,.04*(i-j)) for i in range(4) for j in range(2)];[mats(m,[(X[0]+1.35+i*1.75,-.18+.9*j)],y,w=.7,d=.6) for i in range(4) for j in range(2)];[janggu(m,1.6+i*1.3,.9,y,.1*i) for i in range(3)];[mats(m,[(1.6+i*1.3,.25)],y,w=.7,d=.6) for i in range(3)];drum(m,X[6]+1.4,.6,y,.42,'#3a5a4a',-.3);jng(m,X[6]+.3,-1.6,y);[haeg(m,x,Z[0]+.45,y) for x in(X[1]+1.,X[2]+1.,X[4]+1.)];bookrack(m,X[0]+1.2,Z[0]+.34,y,0,1.5,1.3,3);sdesk(m,X[3]+1.3,-1.5,y,0);Na.seat(m,X[3]+1.3,-2.1,y,0,'#5a4a34','#8a7a54',1.1,.6,False)
    return pav(lod,1522,X,[-2.9,0,2.9],.46,.88,2.8,.155,f,'gab',.95,1.3,steps=(('F',X[1]+1.2,2.2),('F',X[5]+1.2,2.2)),ceil=False,furn=g)
def ins(lod): # store of instruments: practice sets were kept apart from those of the altars
    X=bay(5,14.4,1.1);f=lambda s,i:(PO if i in(1,2,3) else PL) if s=='F' else V_
    def g(m,X,Z,b):
        J.bells(m,X[1]+.2,-.9,b);J.bells(m,X[2]+1.8,-1.0,b,.05,True);drum(m,X[3]+1.6,-.7,b,.58);drum(m,X[4]+1.0,-.9,b,.42,'#3a5a4a');[janggu(m,X[0]+.7+.0*i,-1.2+i*.62,b+.0,PI/2) for i in range(4)]
        m.push(X[3]+.2,b,Z[0]+.35);[m.box(-1.2,q,-.22,1.6,q+.03,.22,PW,.004,.5,ax=0) for q in(1.55,1.95)];[m.box(x-.03,0,-.22,x+.03,2.1,.22,PW,.004,.6) for x in(-1.2,1.6)];m.pop();[J.zither(m,X[2]+2.4+i*.0,Z[0]+.35,b+1.58+.40*i,0) for i in range(2)];jng(m,X[2]-.2,.9,b,.18)
        for i in range(5):m.push(X[4]+.5+i*.28,b+.02,Z[0]+.25,0,-.10);m.tube([[0,0,0],[0,1.7,0]],.018,(FINE,'#8a3a24'),7);m.tube([[0,1.7,0],[0,1.78,0]],[.05,.02],(BRONZE,'#c8a24e'),8);m.pop()
    return pav(lod,1523,X,[-2.3,2.3],.42,.44,2.7,.15,f,'gab',.85,1.15,boards=[],steps=(('F',0,2.4),),ceil=False,furn=g)
def msk(lod): # room of the dancers: robes of the five quarters and the masks of Cheoyong, ribbons, long sleeves
    V=['#2f5a8c','#e8e2d2','#a83028','#26242a','#d0a030']
    def mask(m,x,y,z):
        m.push(x,y,z);n=11;a=np.linspace(-1,1,n);G=np.array([[[u*.128*(1-.22*v*v+.10*math.exp(-((v+.45)/.3)**2)),v*.15,.075*math.sqrt(max(0,1-u*u*.92))*(1-.25*v*v)+(.03*max(0,1-(u/.22)**2)*max(0,1-((v+.05)/.38)**2))] for v in a] for u in a]);m.grid(G,np.stack(np.meshgrid(a*.3,a*.3,indexing='ij'),-1),(FINE,'#8a3c24'))
        [m.box(s*.042-.018,.035,.066,s*.042+.018,.046,.079,(STONE,'#14110e'),.003) for s in(1,-1)];[m.box(s*.042-.024,.060,.062,s*.042+.024,.068,.078,(STONE,'#1a1612'),.002) for s in(1,-1)];m.tube([[-.062,-.058,.058],[-.034,-.080,.077],[0,-.088,.082],[.034,-.080,.077],[.062,-.058,.058]],.0085,(HANJI,'#f0e8d4'),6);[(m.lathe([(0,-.045),(.018,-.03),(.024,0),(.018,.035),(0,.045)],(FINE,'#8a3c24'),9,s*.132,.0,.012),m.lathe([(0,-.014),(.014,0),(0,.014)],(BRONZE,'#c8a24e'),8,s*.134,-.062,.02)) for s in(1,-1)]
        m.lathe([(.112,.0),(.128,.02),(.12,.075),(.05,.10),(0,.10)],(CLOTH,'#1c1a1c'),16,0,.125,0);[m.lathe([(0,-.02),(.035,-.012),(.045,.01),(.02,.028),(0,.03)],(CLOTH,c),9,q,.23,.03) for q,c in((-.06,'#c8405a'),(.0,'#d85a70'),(.06,'#c8405a'))];m.pop()
    def g(m,X,Z,b):
        k=b+.013;[m.box(x-.03,b,Z[0]+.70,x+.03,b+2.0,Z[0]+.76,PW,.005) for x in(X[0]+.3,X[2]-.2)];m.tube([[X[0]+.2,b+1.95,Z[0]+.73],[X[2]-.1,b+1.95,Z[0]+.73]],.022,KW,8);m.scatter(proto(Wa.robe,'robe'),np.array([rotm(0.02*i) for i in range(5)])*1.08,np.array([(X[0]+.75+i*.92,b+1.95+.012*(i%2),Z[0]+.73+.11*(i%2)) for i in range(5)]),tint=.02,cols=[lin(c)*1.05 for c in V])
        table(m,X[2]+1.1,Z[0]+.5,b,1.9,.5,.85,'#5a3018')
        for i in range(5):mask(m,X[2]+.38+i*.36,b+1.02,Z[0]+.5)
        zelkova(m,X[2]+1.2,1.2,b,PI,.9,1.1,'#7a2c1e') if 0 else None;[m.lathe([(0,-.05),(.05,-.04),(.085,.0),(.05,.05),(0,.055)],(CLOTH,c),12,X[2]+.4+i*.3,b+.10,.9) for i,c in enumerate(('#c84a5a','#e8d8e0','#c84a5a'))];mats(m,[(X[0]+1.2,.6),(X[1]+1.2,.6)],k);Na.mirror(m,X[1]+1.9,1.0,k,2.6)
    return rng(lod,1524,lambda s,i:(OP if i else DO) if s=='F' else V_,g,back=(0,1,2),steps=((1,1.5),(2,1.3)))
def geg(lod): # Geon-go, the great drum on its post, with a canopy and a crane on top
    m=Mesh(1525,lod);r=(FINE,'#7a2018');g=(FINE,'#c8a24e')
    for a in range(4):m.push(0,0,0,a*PI/2+PI/4);m.box(-.09,0,.1,.09,.20,1.05,(FINE,'#b08a3c'),.04,.4);m.lathe([(0,.0),(.11,.02),(.13,.12),(.07,.24),(0,.26)],(FINE,'#c89a44'),12,0,.12,.98);m.pop()
    m.box(-.075,.1,-.075,.075,3.05,.075,r,.01,.7);m.push(0,1.55,-.42,0,PI/2);R=.62;m.lathe([(0,.0),(R*.90,.0),(R*.96,.03),(R*1.12,.42),(R*.96,.81),(R*.90,.84),(0,.84)],(FINE,'#a02a20'),28);[m.lathe([(0,q),(R*.92,q+d),(R*.95,q+3*d)],(HANJI,'#e8dcc0'),28) for q,d in((.852,-.004),(-.012,.004))];[m.lathe([(0,q),(R*.30,q),(R*.30,q-.001)],(FINE,'#b0281c'),24) for q in(.855,)];m.pop()
    for y,w in((2.42,.92),(2.92,.60)): # two square canopies with hangings
        m.box(-w,y,-w,w,y+.10,w,r,.02,.6);m.box(-w-.03,y+.10,-w-.03,w+.03,y+.14,w+.03,g,.01,.6)
        for a in range(4):
            m.push(0,y,0,a*PI/2);n=17;u=np.linspace(-w,w,n);G=np.array([[[q,-v,w+.012+.018*math.sin(q*18)] for v in(0,.13,.26)] for q in u]);U=np.array([[[q,v] for v in(0,.13,.26)] for q in u]);m.grid(G,U,(CLOTH,'#2f5a8c' if a%2 else '#a83028'));m.grid(G-[0,0,.004],U,(CLOTH,'#2f5a8c'),flip=True);m.tube([[w,.05,w],[w+.16,.10,w+.16]],.016,g,6);m.tube([[w+.16,.10,w+.16],[w+.16,-.30,w+.16]],[.012,.03],(CLOTH,'#c84a3a'),6);m.pop()
    m.lathe([(.16,3.05),(.05,3.12),(.05,3.2)],g,12);m.tube([[0,3.2,-.10],[0,3.30,.0],[0,3.34,.12]],[.02,.09,.03],(CLOTH,'#f0ece0'),9);m.tube([[0,3.34,.10],[0,3.52,.16],[0,3.56,.24]],[.022,.016,.008],(CLOTH,'#f0ece0'),7);[m.tube([[s*.02,3.12,0],[s*.03,3.30,.02]],.006,(STONE,'#2a2622'),5) for s in(1,-1)];m.solid(-.7,-.7,.7,.7,-.2,3);return m
def orc(lod): # set for a rehearsal of the court music, on mats under a wide awning
    m=Mesh(1526,lod);J.bells(m,-5.2,-1.3,0);J.bells(m,5.2,-1.3,0,0,True);[J.mat_(m,x,z,1.4,.9) for x in(-5.2,-1.7,1.7,5.2) for z in(1.6,)];[J.mat_(m,x,-.4,1.4,.9) for x in(-5.2,5.2)];m.box(-3.4,0,-1.9,3.4,.018,.9,(MAT,'#c9b478'),.004,.6,ax=0)
    [J.zither(m,-2.2+i*2.2,.0,.018) for i in range(3)];[janggu(m,-1.7+i*3.4,1.85,.018) for i in range(2)]
    return m
def awn(lod): # white cloth awning on red poles, eleven metres by eight
    m=Mesh(1527,lod);W=5.6;D=4.1;Pz=[(x,z) for x in(-W,0,W) for z in(-D,D)]
    for x,z in Pz:
        h=3.4 if x else 3.75;m.tube([[x,-.3,z],[x,h+.35,z]],[.05,.04],(FINE,'#8a3024'),9);m.solid(x-.08,z-.08,x+.08,z+.08,-.3,3);o=(1.6 if x>0 else -1.6 if x<0 else 0,1.5 if z>0 else -1.5);m.tube([[x,h+.1,z],[x+o[0],.02,z+o[1]]],.012,(MAT,'#c8b48a'),5)
    n=25 if not lod else 7;u=np.linspace(-1,1,n);v=np.linspace(-1,1,17 if not lod else 5);U_,V_2=np.meshgrid(u,v,indexing='ij');Y=3.42+.33*(1-np.abs(U_))-.30*(1-V_2**2)*(1-.25*np.abs(U_))-.10*np.sin(np.abs(U_)*PI)**2+.012*np.sin(U_*22+V_2*3);G=np.stack([U_*W*1.02,Y,V_2*D*1.02],-1);T_=np.stack([U_*W,V_2*D],-1)/.5;m.grid(G,T_,(CLOTH,'#ece6d6'),flip=True);H=G.copy();H[...,1]-=.006;m.grid(H,T_,(CLOTH,'#e4dcc8'))
    if not lod:
        for s in(1,-1): # blue border hanging along both long edges
            G=np.array([[[a*W*1.02,3.42+.33*(1-abs(a))-.10*math.sin(abs(a)*PI)**2-q,s*(D*1.02+.01+.015*math.sin(a*60))] for q in(0,.15,.30)] for a in np.linspace(-1,1,41)]);U=np.array([[[a*W/.5,q/.5] for q in(0,.15,.3)] for a in np.linspace(-1,1,41)]);m.grid(G,U,(CLOTH,'#3a5a88'));m.grid(G-[0,0,.004],U,(CLOTH,'#3a5a88'),flip=True)
    return m
# ---- the marble pagoda of 1467
def crossr(r,k): # outline of a cross: arms of half-length r and half-width r*k, counter-clockwise from above
    a=r*k;return [(a,r),(a,a),(r,a),(r,-a),(a,-a),(a,-r),(-a,-r),(-a,-a),(-r,-a),(-r,a),(-a,a),(-a,r)]
def sqr(r):return [(r,r),(r,-r),(-r,-r),(-r,r)]
def prism(m,P,y0,y1,c,P1=None,seg=.45): # walls of an outline between two heights, facing outward, with a lid
    P1=P1 or P;n=len(P)
    for i in range(n):a,b=P[i],P[(i+1)%n];c0,c1=P1[i],P1[(i+1)%n];m.quad([a[0],y0,a[1]],[b[0],y0,b[1]],[c1[0],y1,c1[1]],[c0[0],y1,c0[1]],(GRAN,c),seg=seg)
def lid(m,P,y,c,up=1): # flat face of a cross or a square
    if len(P)==4:R=[(P[2][0],P[2][1],P[0][0],P[0][1])]
    else:a,r=P[0];R=[(-a,-r,a,r),(-r,-a,-a,a),(a,-a,r,a)]
    for x0,z0,x1,z1 in R:m.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],(GRAN,c),seg=.6) if up>0 else m.quad([x0,y,z0],[x1,y,z0],[x1,y,z1],[x0,y,z1],(GRAN,c),seg=.6)
def off_(P,d): # the same outline grown by d
    k=len(P);r=max(p[0] for p in P)
    if k==4:return sqr(r+d)
    a=P[0][0];R=r+d;return crossr(R,(a+d)/R)
def buddha(q): # seated figure in low relief, 1 high
    w=(GRAN,'#ffffff');q.lathe([(0,0),(.36,.02),(.40,.10),(.30,.20),(0,.22)],w,12);q.tube([[0,.18,0],[0,.45,.02],[0,.60,0]],[.21,.20,.10],w,9);q.lathe([(0,.60),(.10,.63),(.125,.74),(.09,.85),(.045,.88),(.05,.93),(0,.95)],w,10);[q.tube([[s*.18,.52,0],[s*.27,.34,.08],[s*.06,.27,.20]],[.07,.06,.05],w,7) for s in(1,-1)];t=np.linspace(0,2*PI,17);q.tube(np.c_[np.cos(t)*.24,.74+np.sin(t)*.24,0*t-.06],.022,w,5,cap=False)
def stander(q):
    w=(GRAN,'#ffffff');q.tube([[0,0,0],[0,.35,.02],[0,.62,.01],[0,.76,0]],[.15,.13,.15,.05],w,8);q.lathe([(0,.76),(.07,.78),(.085,.86),(.05,.94),(0,1.0)],w,9);[q.tube([[s*.13,.70,0],[s*.17,.52,.05],[s*.03,.50,.13]],[.05,.045,.03],w,6) for s in(1,-1)]
def lotusp(q):w=(GRAN,'#ffffff');u=np.linspace(-1,1,7);v=np.linspace(0,1,5);q.grid(np.array([[[a*.5*math.sqrt(max(0,1-(b*.95)**3)),b,.16*(1-a*a)*(1-b*.4)] for b in v] for a in u]),np.array([[[a,b] for b in v] for a in u]),w)
def carv(m,P,y0,y1,kind,c,rg): # reliefs along the faces of an outline
    if m.lod:return
    O=dict(b=[],s=[],l=[]);h=y1-y0;n=len(P)
    for i in range(n):
        a=np.array(P[i]);b=np.array(P[(i+1)%n]);L=np.linalg.norm(b-a);d=(b-a)/L;nn=np.array([-d[1],d[0]]);nn=nn if nn@((a+b)/2)>0 else -nn;yaw=math.atan2(nn[0],nn[1])
        if kind=='lotus':k=max(1,int(round(L/.19)));[O['l'].append((*(a+d*L*(j+.5)/k),y0,yaw,L/k,h)) for j in range(k)];continue
        k=max(1,int(round(L/(h*.62))))
        for j in range(k):
            q=a+d*L*(j+.5)/k;mid=k>1 and j==k//2 or k==1;O['b' if mid and kind!='dragon' else 's'].append((*q,y0+h*.05,yaw,h*.86*(1 if mid else .92),0))
        if kind=='dragon': # a dragon among clouds, one to a face
            t=np.linspace(0,1,15);p=[a+d*L*(.08+.84*u)+nn*.012 for u in t];m.tube(np.array([[q[0],y0+h*(.5+.24*math.sin(u*13)),q[1]] for q,u in zip(p,t)]),np.interp(t,[0,.12,.8,1],[.055,.05,.04,.012])*h/.45,(GRAN,c),8)
    if kind!='dragon':
        for k,f in(('b',buddha),('s',stander)):
            if O[k]:m.scatter(proto(f,'pg'+k),np.array([rotm(o[3])@np.diag([o[4]*.9,o[4],o[4]*.62]) for o in O[k]]),np.array([(o[0],o[2],o[1]) for o in O[k]]),tint=.05,cols=[lin(c)]*len(O[k]))
    if O['l']:m.scatter(proto(lotusp,'pgl'),np.array([rotm(o[3])@np.diag([o[4],o[5],.30]) for o in O['l']]),np.array([(o[0],o[2],o[1]) for o in O['l']]),tint=.05,cols=[lin(c)]*len(O['l']))
def eave(m,P,y,out,h,c,rg): # tiled roof cut in stone: brackets below, ribs, corners turning up
    A=off_(P,out);n=len(P);B=off_(P,.02);prism(m,off_(P,out*.30),y,y+h*.16,c,off_(P,out*.72))
    r=max(q[0] for q in A);W=(GRAN,c)
    for i in range(n):
        a,b=np.array(A[i]),np.array(A[(i+1)%n]);c0,c1=np.array(B[i]),np.array(B[(i+1)%n]);L=np.linalg.norm(b-a);k=max(2,int(round(L/.075))) if not m.lod else 2
        cv=lambda s,ia:.11*h*((abs(2*s-1))**3) # upward sweep near the outer corners
        S=np.linspace(0,1,k*2+1);T_=np.linspace(0,1,4)
        ca,cb=[1. if np.abs(q).max()>r-.01 and np.abs(q).min()>.05 else .2 for q in(a,b)]
        def pt(s,t,rib):p=(a*(1-s)+b*s)*(1-t)+(c0*(1-s)+c1*s)*t;u=.38*h*((1-s)**4*ca+s**4*cb)*(1-t);return[p[0],y+h*.24+h*.76*(t**1.25)+u+(.018*rib if not m.lod else 0),p[1]]
        G=np.array([[pt(s,t,j%2) for t in T_] for j,s in enumerate(S)]);m.grid(G,np.array([[[s*L,t*.4] for t in T_] for s in S]),W,flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
        E=np.stack([G[:,0],G[:,0]-[0,h*.13,0]],1);nn=np.array([-(b-a)[1],(b-a)[0]]);nn=nn if nn@((a+b)/2)>0 else -nn;m.grid(E,np.array([[[s*L,0],[s*L,.1]] for s in S]),W,flip=np.cross(E[1,0]-E[0,0],E[0,1]-E[0,0])@np.array([nn[0],0,nn[1]])<0)
        D_2=off_(P,out*.72);d0,d1=np.array(D_2[i]),np.array(D_2[(i+1)%n]);F=np.array([[E[j,1],[*(d0*(1-s)+d1*s)][:1]+[y+h*.16]+[*(d0*(1-s)+d1*s)][1:]] for j,s in enumerate(S)]);m.grid(F,np.array([[[s*L,0],[s*L,.2]] for s in S]),W,flip=np.cross(F[1,0]-F[0,0],F[0,1]-F[0,0])[1]>0)
        if not m.lod:
            kk=max(1,int(round(L/.21))) # bracket sets
            for j in range(kk):q=d0*.0+(np.array(off_(P,out*.34)[i])*(1-(j+.5)/kk)+np.array(off_(P,out*.34)[(i+1)%n])*(j+.5)/kk);yaw=math.atan2(nn[0],nn[1]);m.push(q[0],y-.02,q[1],yaw);m.box(-.055,0,-.02,.055,h*.10,out*.22,W,.006);m.box(-.03,-h*.10,-.02,.03,0,out*.14,W,.006);m.pop()
def storey(m,P,y,h,c,rg,roof_=True,sill=.24): # balustrade, body with its reliefs between corner columns, roof. Returns the height of the next floor
    Q=off_(P,.13);yb=y+h*sill;prism(m,Q,y,yb,c,seg=.11 if not m.lod else .45);lid(m,Q,yb,c);prism(m,off_(Q,.035),yb-.05,yb,c);lid(m,off_(Q,.035),yb,c)
    if not m.lod:
        for i in range(len(Q)):a,b=np.array(Q[i]),np.array(Q[(i+1)%len(Q)]);L=np.linalg.norm(b-a);k=max(1,int(round(L/.36)));[m.box(q[0]-.041,y,q[1]-.041,q[0]+.041,yb+.045,q[1]+.041,(GRAN,c),.008,.5) for q in(a+(b-a)*j/k for j in range(k))]
    yt=y+h*.70;prism(m,P,yb,yt,c,seg=.20 if not m.lod else .45);carv(m,P,yb+.02,yt-.03,'fig',c,rg)
    for p in P:
        if abs(p[0])>.05 and not(len(P)==12 and abs(abs(p[0])-abs(p[1]))<1e-6):m.lathe([(.055,0),(.05,.03),(.042,.06),(.042,yt-yb-.05),(.055,yt-yb)],(GRAN,c),9,p[0]*.985,yb,p[1]*.985)
    if roof_:eave(m,P,yt,.24 if len(P)==12 else .19,h*.30,c,rg);T_=off_(P,.02);lid(m,T_,y+h-.002,c)
    return y+h
TOPS=[(4+i,.80-.048*i,.80-.03*i) for i in range(7)] # storeys four to ten: half-width, height
def pgd(lod): # base of three tiers and seven storeys; the three uppermost lie on the ground beside it
    m=Mesh(1530,lod);rg=m.rg;c=MARB;y=.0;T=crossr
    prism(m,T(2.45,.66),-.8,.16,'#d8d0c2');lid(m,T(2.45,.66),.16,'#d8d0c2');y=.16
    for r,h,k in((2.02,.70,'dragon'),(1.86,.66,'fig'),(1.70,.62,'fig')):
        P=T(r,.62);prism(m,off_(P,.09),y,y+.10,c);lid(m,off_(P,.09),y+.10,c);prism(m,P,y+.10,y+h-.16,c,seg=.13 if not lod else .45);carv(m,P,y+.12,y+h-.17,k,c,rg);prism(m,off_(P,.02),y+h-.16,y+h-.06,c,off_(P,.12));carv(m,off_(P,.05),y+h-.16,y+h-.05,'lotus',c,rg);prism(m,off_(P,.13),y+h-.06,y+h,c);lid(m,off_(P,.13),y+h,c);y+=h
    for r,h in((1.42,1.46),(1.33,1.30),(1.24,1.20)):
        if h==1.20:eave(m,T(r,.60),y+h*.50,.20,h*.20,c,rg) # the third storey has two roofs, one above the other
        y=storey(m,T(r,.60),y,h,c,rg)
    for n,r,h in TOPS[:4]:y=storey(m,sqr(r),y,h,c,rg)
    m.solid(-2.5,-1.7,2.5,1.7,-1,8);m.solid(-1.7,-2.5,1.7,2.5,-1,8);return m
def ptp(lod): # the three uppermost storeys set down at the foot of the pagoda, one a little askew
    m=Mesh(1531,lod);rg=m.rg;c=MARB;m.push(0,-.12,0,.12,.035,.02);y=storey(m,sqr(TOPS[4][1]),0,TOPS[4][2],c,rg);y=storey(m,sqr(TOPS[5][1]),y,TOPS[5][2],c,rg);m.pop();m.solid(-1,-1,1,1,-1,1.6)
    m.push(2.15,-.10,.65,.7,.05,-.07);r=TOPS[6][1];y=storey(m,sqr(r),0,TOPS[6][2]+.05,c,rg);[m.box(-(r*1.15 if a else .15),y-.03,-(.15 if a else r*1.15),(r*1.15 if a else .15),y+.12,(.15 if a else r*1.15),(GRAN,c),.03,.5) for a in(0,1)];m.lathe([(.16,y+.10),(.12,y+.22),(.18,y+.30),(.10,y+.42),(0,y+.46)],(GRAN,c),14);m.pop();m.solid(1.4,-.1,2.9,1.4,-1,1.3)
    for x,z,s in((-1.5,1.3,.22),(1.0,1.7,.16),(3.2,-.4,.18)):m.push(x,.0,z,x*3);m.box(-s,-.05,-s*.7,s,s*.7,s*.7,(GRAN,'#dcd6c8'),.04,.4);m.pop()
    return m
def stl(lod): # stele of the temple (1471): marble slab with dragons on a granite tortoise with a lotus leaf on its back
    m=Mesh(1532,lod);S=1.42;m.push(0,0,0,R=np.eye(3)*S)
    if not lod:Sg.turt(m)
    else:m.box(-.86,0,-1.1,.86,.72,1.2,(GRAN,'#cfc6b8'),.1,.6);m.box(-.23,.55,1.2,.23,1.05,1.9,(GRAN,'#cfc6b8'))
    m.pop();m.box(-.78,.92,-.30,.78,1.16,.30,(GRAN,'#c4bcae'),.05,.5);m.box(-.65,1.16,-.19,.65,3.75,.19,(GRAN,'#d8d2c4'),.03,.6);m.box(-.70,3.75,-.23,.70,4.72,.23,(GRAN,'#dcd6c8'),.14,.4)
    if not lod:
        t=np.linspace(0,1,17)
        for s in(1,-1):
            for z in(.25,-.25):m.tube(np.c_[s*(.62-.55*t+.10*np.sin(t*9)),3.85+.75*np.sin(t*PI*.9),0*t+z],[.05,.07,.06,.03],(GRAN,'#d4cdbe'),8)
        m.lathe([(0,-.09),(.09,0),(0,.09)],(GRAN,'#d4cdbe'),12,0,4.42,.26);[m.box(-.56+i*.075,1.35,.189,-.545+i*.075,3.55,.1925,(STONE,'#8a857a'),.001) for i in range(16)]
    m.solid(-1.1,-1.5,1.1,2.6,-1,4);return m
# ---- an interpreter's house
def isr(lod): # men's house: a study with the things brought home from Peking
    X=bay(5,13.0,1.05);Z=np.array([-2.7,1.5,2.7]);f=Bk.srs
    def f(s,i):
        if s=='F':return 'rail' if i==4 else None
        if s=='B':return {0:V_,1:W_,2:W_,3:PO,4:'rail'}[i]
        q=i==(0 if s=='R' else 1);return ('rail' if s=='R' else None if q else V_)
    def cur(m,x,z,y,a,w=2.4,h=1.8): # shelves of books and curiosities
        m.push(x,y,z,a);c=(FINE,'#5a241a');rg=m.rg;[m.box(sx-.021,0,-.184,sx+.021,h+.003,.184,c,.004,.6) for sx in np.linspace(-w/2,w/2,4)];H=[.06,.50,.92,1.34,h-.03];[m.box(-w/2,q,-.18,w/2,q+.025,.18,c,.004,.6,ax=0) for q in H];m.box(-w/2,.06,-.18,w/2,h,-.165,(FINE,'#7a3a24'),.002,.6);m.solid(-w/2,-.2,w/2,.2,-.2,h)
        if m.lod:m.pop();return
        n=w/3;C=[-w/2+n*(i+.5) for i in range(3)]
        def books(x,y,k,c):[m.box(x-.15,y+j*.055,-.12,x+.15,y+j*.055+.05,.13,(CLOTH,c),.004,.3) or m.box(x-.145,y+j*.055+.006,.13,x+.145,y+j*.055+.044,.1335,(HANJI,'#efe6cf'),0,1) for j in range(k)]
        vase=lambda x,y,s,c:m.lathe([(.05*s,0),(.10*s,.08*s),(.115*s,.18*s),(.05*s,.29*s),(.045*s,.34*s),(.065*s,.37*s),(.05*s,.365*s),(0,.30*s)],(GLAZE,c),18,x,y,0)
        y0,y1,y2,y3=[q+.025 for q in H[:4]]
        books(C[0]-.18,y0,6,'#2f4a78');books(C[0]+.18,y0,5,'#7a5a34');books(C[1]-.1,y0,7,'#2f4a78');Hu.chest(m,C[2],0,y0,0,'#5a3018') if 0 else books(C[2]+.1,y0,6,'#8a3a30')
        vase(C[0]-.2,y1,1.0,'#e8ece8');vase(C[0]+.12,y1,.8,'#7a1f1c');books(C[1]+.1,y1,5,'#4a5a3a');m.lathe([(0,0),(.09,0),(.12,.05),(.15,.12),(.145,.12),(.10,.04),(0,.03)],(GLAZE,'#4a7a9a'),18,C[2],y1,0);[m.lathe([(0,-.045),(.04,-.02),(.045,.01),(0,.045)],(GLAZE,'#e8b83a'),10,C[2]+q,y1+.13,p) for q,p in((-.05,0),(.05,.02),(0,-.05))]
        # striking clock from the West
        m.push(C[1]+.0,y2,0);m.box(-.13,0,-.10,.13,.30,.10,(FINE,'#8a5a2a'),.008,.3);m.box(-.15,.30,-.12,.15,.33,.12,(FINE,'#c8a24e'),.006);m.lathe([(.10,.33),(.07,.37),(0,.39)],(BRONZE,'#c8a24e'),14);m.push(0,.19,.102,0,PI/2);m.lathe([(0,.0),(.082,.0),(.088,-.01)],(HANJI,'#f4f0e4'),20);m.lathe([(.080,.002),(.094,.008),(.096,-.01)],(BRONZE,'#d0aa54'),20);m.pop();m.box(-.004,.19,.104,.004,.25,.108,(STONE,'#1a1612'),0,1);m.box(0,.186,.104,.045,.194,.108,(STONE,'#1a1612'),0,1);m.pop()
        books(C[0]-.15,y2,4,'#7a5a34');m.lathe([(.06,0),(.08,.10),(.07,.20),(.075,.21),(0,.18)],(GLAZE,'#8fb09a'),16,C[0]+.2,y2,0);[m.tube([[C[0]+.2+.02*q,y2+.16,.01*q],[C[0]+.2+.06*q,y2+.33,.02*q]],.004,(CLOTH,['#c8a040','#3a6a50','#4a80a0','#c8a040','#3a6a50'][q+2]),4) for q in range(-2,3)]
        vase(C[2]-.15,y2,.9,'#5a7ab0');books(C[2]+.18,y2,4,'#2f4a78');books(C[1]-.1,y3,4,'#8a3a30');vase(C[2],y3,1.05,'#c8d8d0');m.push(C[0],y3,0);m.box(-.16,0,-.02,.16,.38,.0,(FINE,'#3a1a12'),.006);m.box(-.13,.03,.0,.13,.35,.004,(BRONZE,[5.2,5.0,4.4]),.001);m.pop();m.pop()
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;mats(m,[(X[4]+1.2,-.6),(X[4]+1.2,.9),(X[3]+1.2,.4)],y);sdesk(m,X[4]+1.2,.15,y,0);Go.brazier(m,X[3]+.6,-.8,y);frack(m,X[3]+1.3,Z[0]+.3,y,2.0,1.6,4)
        c=X[1]+1.3;cur(m,c,Z[0]+.32,k,0);Na.seat(m,c,Z[0]+1.05,k,0,'#3a5a78','#c8a04a',1.5,.8);sdesk(m,c,Z[0]+1.95,k,PI);cur(m,X[2]+.75,Z[0]+.32,k,0,1.35,1.8);Go.brazier(m,X[2]+1.6,-.4,k);Hs.lampstand(m,c-1.4,-1.2,k);mats(m,[(c-.7,.6),(c+.9,.7),(X[2]+1.2,.6)],k);tobacco(m,c+1.5,-.5,k,.4)
        zelkova(m,X[0]+.36,-.5,k,PI/2,1.3,1.2,'#7a2c1e');Hs.quilt(m,X[0]+.36,k+1.3,-.5,PI/2,['#4a6480','#d8c9a0'],w=.85);m.push(X[0]+1.6,k,Z[0]+.6);[m.box(-.5+i*.02,.0+i*.30,-.22,.5-i*.02,.29+i*.30,.22,(PLANK,'#a07a50'),.01,.4) for i in range(3)];[m.box(s*.3-.02,.0,-.23,s*.3+.02,.9,.23,(MAT,'#b89a5c'),.002) for s in(1,-1)];m.pop() # chests roped for the road to Peking
    m=pav(lod,1540,X,Z,.45,.95,2.65,.15,f,'gab',.9,1.35,rooms=((X[0],X[1],Z[0],Z[1]),(X[1],X[3],Z[0],Z[1])),cl=[(x,Z[1]) for x in X[1:-1]],boards=[(X[3]+.06,Z[0]+.1,X[5]-.1,Z[2]-.08),(X[0]+.1,Z[1]+.06,X[3]-.02,Z[2]-.08)],inner=(('x',X[3],Z[0],Z[1],1),('x',X[1],Z[0],Z[1],0),('z',Z[1],X[0],X[1],0),('z',Z[1],X[1],X[2],1),('z',Z[1],X[2],X[3],1)),steps=(('F',X[3]+1.3,2.0),),ceil=False,furn=g)
    if not lod:[m.box(X[i]+.12,.95+2.29,Z[1]-.08,X[i+1]-.12,.95+3.0,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,1,2)]
    return m
# ---- the druggists of Gurigae: a doctor who sees patients in the room behind
def yak(lod): # tiled house, four bays along the road: open shop, room with a reed blind, papers by the door
    X=np.linspace(-4.8,4.8,5);Z=[-2.1,2.1]
    def f(s,i):return ({0:PC,1:None,2:W_,3:D_}[i] if s=='F' else (V_ if i!=1 else W_))
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;yakj(m,X[1]+.2,Z[0]+.36,y,0,10,9,1.75);sdesk(m,X[1]+.4,-.7,y,PI);Na.seat(m,X[1]+.4,-1.25,y,0,'#5a4a34','#8a7a54',1.1,.55,False);packs(m,X[0]+.3,X[2]-.1,-1.4,1.0,b+2.18,4);herbs(m,X[1]+.1,X[2]-.1,1.12,1.9,y,1,.46,.36);jakdu(m,X[0]+.9,.3,y,PI/2+.3);yeon(m,X[0]+1.8,1.2,y,.3);sacks(m,X[0]+.5,Z[0]+.45,b,2,1,3,'#e8dcc0');[Go.jar(m,X[1]+1.9,-.9+i*.5,.42,y) for i in range(2)]
        mats(m,[(X[2]+1.2,.4),(X[3]+1.2,.3)],k);sdesk(m,X[2]+1.2,-.5,k);bookrack(m,X[2]+1.2,Z[0]+.3,k,0,1.6,1.4,4);Hs.lampstand(m,X[2]+.4,-.9,k);m.box(X[3]+.8,k,-1.7,X[3]+1.6,k+.06,-.1,(CLOTH,'#d8d0bc'),.03,.3);Hs.quilt(m,X[4]-.6,k,-1.5,0,['#e4dcc6','#6a7f9c'],w=.8)
    m=pav(lod,1550,X,Z,.36,.62,2.45,.14,f,'gab',.7,1.05,rooms=((X[2],X[4],-2.1,2.1),),inner=(('x',X[2],-2.1,2.1,1),('x',X[3],-2.1,2.1,0)),boards=[(X[0]+.08,-2.02,X[2]-.06,2.02)],steps=(('F',X[1]+1.2,1.8),),ceil=False,furn=g)
    reed(m,X[2]+.2,X[3]-.2,1.05,2.60,2.30);board_(m,'s:藥局',.42,2.72,2.92,.2) if 0 else None
    for x,k in((X[1]-.0,'i:神農遺業'),(X[2]+.0,'i:萬病回春')):m.push(x,1.75,2.10+.162);pict(m,k,.24,.67) if not lod else m.box(-.12,-.33,-.01,.12,.33,.0,(HANJI,'#e8dcc0'),0);m.pop()
    low(m,X[1]+.1,X[2]-.1,2.1,.62,.60);return m
def yk2(lod): # thatched one with a smaller stock
    def g(m,X,d,b):
        yakj(m,X[0]+1.2,-.95,b,0,8,8,1.35,1.45);packs(m,X[0]+.2,X[1]-.1,-.4,.6,b+1.85,3);herbs(m,X[0]+.2,X[1]-.2,.45,1.15,b+.02,3);yeon(m,X[1]-.5,-.4,b,1.2);[Go.basket(m,X[1]+.5+i*.55,-.8,.24,.3,b,(CLOTH,c)) for i,c in enumerate(('#8a9a5a','#c8a468'))] if 0 else None;Hs.quilt(m,X[2]+.7,b+.313,-.9,0,['#7a8aa0','#d0c4a8'])
    m=Nd.cho(lod,1551,[-3.8,-1.1,1.3,3.8],2.7,lambda s,i:{'F':['O','W','D'],'B':['M','W','M']}.get(s,['M'])[i],g,part=((1,1),(2,0)),paper=((1,2),(2,3)),maru=((1,3),),col='#a89262')
    reed(m,-.9,1.1,1.15,2.0,1.60);m.push(-1.1,1.45,1.35+.13);pict(m,'i:萬病回春',.20,.56) if not lod else None;m.pop();return m
# ---- ground of the yards
def gw(lod): # partition that closes a range where it meets a gate, under the common roof. The range lies toward -x
    m=Mesh(1570,lod);d=4.2;b=.46;yc=b+.02+2.62
    for s in(1,-1):
        column(m,s*0-.0,s*d/2,b+.02,yc,.142,base=True,head=1);m.solid(-.15,s*d/2-.15,.15,s*d/2+.15,-1,yc)
    m.push(0,0,0,PI/2);m.box(-d/2+.1,b,-.05,d/2-.1,yc,.05,(LIME,'#e9e0cc'),0,.5);m.box(-d/2+.1,yc-.34,-.08,d/2-.1,yc,.08,(FINE,'#a07850'),.008,.7,ax=0);m.box(-d/2+.1,b,-.075,d/2-.1,b+.16,.075,(FINE,'#a07850'),.008,.7,ax=0);m.box(-d/2+.1,b+1.1,-.065,d/2-.1,b+1.2,.065,(FINE,'#a07850'),.006,.7,ax=0)
    m.poly([(-d/2,yc-.02),(d/2,yc-.02),(d/2,yc+.10),(0,yc+1.34),(-d/2,yc+.10)],.09,(LIME,'#e9e0cc'),-.045);m.pop();m.solid(-.08,-2.1,.08,2.1,-1,4.2);return m
GY=dict(yu=lambda l:earth(1560,[(-30.4,-27.4,-.6,27.4),(9.8,-27.4,30.4,27.4),(-.6,-27.4,9.8,-25.15),(-.6,-16.25,9.8,27.4)]),yj=lambda l:earth(1561,[(-22.4,-20.4,22.4,20.4)]),yd=lambda l:earth(1562,[(-20.4,-19.4,20.4,19.4)]),yh=lambda l:earth(1563,[(-24.4,-22.4,24.4,22.4)]),yg=lambda l:earth(1564,[(-36.4,-30.4,36.4,30.4)]),yi=lambda l:earth(1565,[(-19.4,-19.4,19.4,19.4)]),yw=lambda l:earth(1566,[(-9,-8,11,9)]))
KIND=dict(gto=gto,gw=gw,nu=nam_('s:義禁府'),nj=nam_('s:典獄署'),nd=nam_('s:圖畫署'),nh=nam_('s:惠民署'),ng=nam_('s:掌樂院'),ra=Yu.ra,rb=Yu.rb,rc=Yu.rc,re=Yu.re_,rh=Yu.rh,rf=Yu.rf,nca=Yu.nca,dna=Yu.dna,chh=Yu.chh,jal=Yu.jal,plt=Yu.plt,hdg=hdg,cla=cla,jmn=jmn,mgm=mgm,yjg=yjg,bgd=bgd,chu=chu,pnd=lambda l:Hu.pond(l,1508,Hu.rect(10.,8.5),lot=60),
 rws=rws,cl3=lambda l:cell(l,3,1508),cl2=lambda l:cell(l,2,1509),jof=jof,sto=sto,mnt=mnt,clr=clr,fra=fra,cln=cln,hrb=hrb,sch=sch,boi=boi,hbd=hbd,drh=drh,prh=prh,ins=ins,msk=msk,geg=geg,orc=orc,awn=awn,pgd=pgd,ptp=ptp,stl=stl,isr=isr,anl=Bk.anl,rks=Bk.rks,vgt=Bk.vgt,dol=Bk.dol,yak=yak,yk2=yk2,
 smg=Bk.KIND['smg'],ogg=lambda l:og(l,1426,2.5,2.55,.15,None,None,.14,1.5,ov=.55),wel=Jo.well,jng=Na.jang,wod=wood,hit=Yu.hit,w10=lambda l:wlf(l,10.),w5=lambda l:wlf(l,5.),w2=ws_,**GY)
RAW=set(GY)|{'chu','pnd','rws','fra','boi','hbd','drh','geg','orc','awn','pgd','ptp','stl','yk2','vgt','dol','wel','jng','wod','hit','plt','chh','jal'}
DULL={'gto','hdg','jmn','mgm','yjg','dna','nca','bgd','prh','nu','nj','nd','nh','ng'} # public halls: one coat of red and green, long ago
SLIM={'ra','rb','rc','re','rh','rf','cla','mnt','clr','hrb','msk','rks','w10','w5','w2','gto'}
KEEP=Bk.KEEP+('root_','slic','juj','strawp','packt','proll','robe','pgb','pgs','pgl','yakcho','ssuk')
def build(kind='hdg',lod=0):
    m=(Yu.slim(KIND[kind]) if kind in SLIM else KIND[kind])(lod)
    if kind in RAW:return m
    plain(m);W_=np.array(lin('#f1ecdf'))
    if kind not in DULL:
        for c in m.c:k=(c[:,3]==LIME)&(np.abs(c[:,:3]/np.maximum(c[:,:1],1e-6)-W_/W_[0]).max(1)<.012);c[k,:3]=np.array(lin('#8f9092'));c[k,3]=CLAY
    for c in m.c+[q[1][3] for q in m.inst if q[0] not in KEEP]:(Yu.dull if kind in DULL else Yu.bare)(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_u',(p,n,u,c,t),M,o,cc)
    return m
