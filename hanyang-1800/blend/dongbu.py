# The eastern quarter as in early summer 1800: Gyeongmogung, the shrine of Crown Prince Sado, with the royal garden Hamchunwon beside it; the Royal Guards at Ihyeon, the Left Police Bureau, the King's Own Guard and Eouigung. build(kind, lod). Front of every model is +z.
# The shrine follows the plan printed in its own record of 1783 (본궁전도설) and the bay counts given there; heights, inner fittings and colours follow shrine halls of the same time that still stand.
from gwana import *
import gwana as Gw,jongmyo as J,gyeonghui as Gh,palace as Pl0,minga as Mg
from palace import gable as palace_gable,cens,nb_,flush,rough,slab
GD=(FINE,'#c39a4a');RL=(FINE,'#8a2418');BK_=(FINE,'#241a17')
# ---- Gyeongmogung: the hall
XM_=bay(5,14.6,1.10);ZM=np.array([-4.9,-2.3,.3,2.7,4.9])
def tcase(m,x,z,y,w=.62,h=1.0,open_=True): # tablet of the prince in its case on a chair with a foot stool
    m.push(x,y,z);m.box(-w*.72,0,-.42,w*.72,.42,.42,RL,.02,.6);m.box(-w*.66,.42,-.38,w*.66,.47,.38,(CLOTH,'#b8963c'),.02,.5);[m.box(s*w*.72-.03,.42,-.40,s*w*.72+.03,.70,.26,RL,.01) for s in(1,-1)];m.box(-w*.72,.42,-.44,w*.72,1.05,-.38,RL,.014,.6)
    m.box(-w/2,.47,-.30,w/2,.55,.24,BK_,.01);[m.box(s*w/2-.025,.55,-.28,s*w/2+.025,.47+h,.20,BK_,.006,.6) for s in(1,-1)];m.box(-w/2,.55,-.29,w/2,.47+h,-.26,BK_,.004,.6);m.box(-w/2-.05,.47+h,-.34,w/2+.05,.53+h,.27,BK_,.012);m.box(-w/2-.02,.53+h,-.29,w/2+.02,.57+h,.22,GD,.008)
    m.box(-.15,.55,-.14,.15,.60,.10,BK_,.01);m.box(-.085,.60,-.05,.085,.60+.36,.01,(FINE,'#c8a878'),.02);m.box(-.055,.64,.0101,.055,.92,.011,(STONE,'#2a2018'),0,1) if 0 else None;m.box(-.34,0,.48,.34,.14,.80,RL,.012);m.solid(-.5,-.45,.5,.8,-1,1.5);m.pop()
def canopy(m,x,z,b): # raised platform under a canopy, as over a throne: posts, coffered lid, a hanging edge of carved clouds, the five peaks behind
    w,d=1.75,1.35;h=.62;m.push(x,b,z);m.box(-w-.1,0,-d-.1,w+.1,.10,d+.1,RL,.02);m.box(-w,.10,-d,w,h-.09,d,RL,.01,.6);m.box(-w-.06,h-.09,-d-.06,w+.06,h,d+.06,RL,.02);[(m.push(0,0,0,a),strip(m,-l+.05,l-.05,.16,h-.14,q+.004,'gild',1.0),m.pop()) for a,l,q in((0,w,d),(PI/2,d,w),(-PI/2,d,w))]
    m.box(-w+.05,h,-d+.05,w-.05,h+.02,d-.05,(MAT,'#d8c88c'),.004,.6);[m.box(s*.34-.03,h+.02,d-.05-.3*0,s*.34+.03,h+.025,d-.05,GD,0) for s in(1,-1)]
    for i in range(2):q=(h)*(1-i)/2;m.box(-.55,0,d+.1+.30*i,.55,h*(2-i)/3,d+.42+.30*i,RL,.012)
    for s in(1,-1):
        for t in(1,-1):m.tube([[s*(w-.10),h,t*(d-.10)],[s*(w-.10),h+2.35,t*(d-.10)]],.065,RL,12);m.lathe([(.11,0),(.12,.05),(.08,.10),(.07,.12)],GD,14,s*(w-.10),h,t*(d-.10))
    y=h+2.35;m.box(-w,y,-d,w,y+.16,d,RL,.015,.6);m.box(-w-.12,y+.16,-d-.12,w+.12,y+.27,d+.12,GD,.02,.6);m.box(-w-.05,y+.27,-d-.05,w+.05,y+.46,d+.05,RL,.02);m.box(-w-.18,y+.46,-d-.18,w+.18,y+.53,d+.18,GD,.02)
    for a,l,q in((0,w,d),(PI/2,d,w),(-PI/2,d,w)):
        m.push(0,0,0,a);strip(m,-l+.02,l-.02,y+.285,y+.445,q+.055,'gild',.9);n=int(l*2/.42)
        for i in range(n):c=-l+(i+.5)*2*l/n;r=l/n;m.poly([(c-r,y),(c-r,y-.13),(c-r*.62,y-.10),(c-r*.30,y-.20),(c,y-.15),(c+r*.30,y-.20),(c+r*.62,y-.10),(c+r,y-.13),(c+r,y)],.03,GD if i%2 else RL,.004) if 0 else (m.push(0,0,q-.03),m.poly([(c+r,y),(c-r,y),(c-r,y-.13),(c-r*.5,y-.09),(c,y-.22),(c+r*.5,y-.09),(c+r,y-.13)],.026,GD if i%2 else RL,.004),m.pop())
        m.pop()
    m.quad([-w,y-.002,-d],[w,y-.002,-d],[w,y-.002,d],[-w,y-.002,d],(PAINT,'#2a6a58'),seg=.6)
    m.push(0,h+.98,-d+.24);[(m.push((i-1.5)*.76,0,0,.12*(1 if i%2 else -1)),m.box(-.39,-.98,-.022,.39,.92,-.002,RL,.008),m.pop()) for i in range(4)];m.push(0,0,.05);pict(m,'obong',2.9,1.62);m.pop();m.pop()
    tcase(m,0,-.25,h+.02);m.solid(-w,-d,w,d,-1,h+.02);m.pop()
def chest_(m,x,z,y,c='#8a2418',w=.62,h=.50,a=0): # square lacquered case for seals and jade books, tied with a cord, on a low stand
    m.push(x,y,z,a);m.box(-w/2-.05,0,-w/2-.05,w/2+.05,.16,w/2+.05,BK_,.01);m.box(-w/2,.16,-w/2,w/2,.16+h*.7,w/2,(FINE,c),.012);m.poly([(-w/2-.01,.16+h*.7),(w/2+.01,.16+h*.7),(w/2-.10,.16+h),(-w/2+.10,.16+h)],w+.02,(FINE,c),.01);m.box(-.05,.16+h*.5,w/2,.05,.16+h*.78,w/2+.014,(BRONZE,'#c8a24e'),.003);[m.tube([[s*w*.3,.17,w/2+.012],[s*w*.3,.16+h*.7,w/2+.012]],.010,(CLOTH,'#c8a23a'),6) for s in(1,-1)];m.solid(-w/2,-w/2,w/2,w/2,-.3,h+.2);m.pop()
def mainh(lod): # five bays by four; an open bay in front, plank doors behind it, one tall room
    X,Z=XM_,ZM;t=.42;b=.60;f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 3) else V_);hc=3.55
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[3]
        for i in range(5):fill(m,(X[i]+.17,X[i+1]-.17),(b,b+2.75),'plank',rg,z=zf,open_=int(i in(1,2,3)));beamx(m,X[i]+.12,X[i+1]-.12,b+3.06,zf,.32,.24,'beam');m.box(X[i]+.12,b+3.06,zf-.05,X[i+1]-.12,b+hc+.35,zf+.05,(LIME,'#efe8d6'),.003,.8)
        for x in X[1:-1]:
            beamz(m,Z[3]+.15,Z[4]-.1,b+hc-.10,x,.36,.26,'beam2')
            for z in(Z[1],):column(m,x,z,b,b+hc+.7,.19) if x in(X[1],X[4]) else None
        ftile(m,X[0]+.1,Z[0]+.1,X[5]-.1,Z[4]-.1,b+.004);y=b+.012
        for x0,x1 in((X[0]+.35,X[2]-.25),(X[2]+.3,X[3]-.3),(X[3]+.25,X[5]-.35)):m.box(x0,y,Z[0]+.4,x1,y+.012,Z[3]-.35,(MAT,'#d2c084'),.003,.7);[m.box(x-.05,y+.012,Z[0]+.4,x+.05,y+.016,Z[3]-.35,(CLOTH,'#3a4a68'),0,.8) for x in(x0+.05,x1-.05)]
        y+=.014;canopy(m,0,Z[0]+1.62,y);table(m,0,.55,y,2.3,.95,.86,LACB_);J.vessels(m,-1.05,1.05,.12,.98,y+.86) if not lod else None;table(m,0,1.55,y,.80,.46,.55,LACR_);m.push(0,y+.55,1.55);cens(m,.32);m.pop();[Na.candle(m,s*1.45,.6,y,1.45) for s in(1,-1)]
        for s in(1,-1):J.cab(m,s*(X[4]+X[5])/2,Z[0]+.62,y,1.7,2.0,.8,'#5a1a12');chest_(m,s*2.75,Z[0]+.75,y,'#8a2418' if s>0 else '#2a1a14');chest_(m,s*3.65,Z[0]+.75,y,'#8a2418',.52,.42);m.tube([[s*3.2,y,-1.2],[s*3.2,y+2.4,-1.2]],.028,RL,9);m.lathe([(0,2.30),(.30,2.32),(.34,2.20),(.34,2.02),(.32,2.02),(.31,2.18),(0,2.24)],(CLOTH,'#a83a2c' if s>0 else '#2c4a60'),20,s*3.2,y,-1.2);m.lathe([(.20,0),(.22,.05),(.08,.10),(.03,.14)],BK_,16,s*3.2,y,-1.2)
        table(m,X[1]-.9,1.6,y,1.3,.6,.62,LACR_);m.box(X[1]-1.3,y+.62,1.40,X[1]-.6,y+.66,1.78,(HANJI,'#ece2c8'),.004)
    m=pav(lod,1700,X,Z,t,b,hc,.205,f,'hip',ov=1.75,hr=3.4,lift=.52,figs=5,big=1.0,out=1.15,furn=g,boards=[],ceil=False,steps=(('F',0,3.0),('F',X[1]-1.0,1.7),('F',X[4]+1.0,1.7)))
    if lod:
        for i in range(5):m.quad([X[i],b,Z[3]],[X[i+1],b,Z[3]],[X[i+1],b+3.0,Z[3]],[X[i],b+3.0,Z[3]],(PAINT,'#5e2418'),seg=3)
    return m
LACB_='#241a17';LACR_='#5a1a12'
def ftile(m,*a):J.ftile(m,*a)
def wingp(lod,seed,kit): # wing pavilion: three bays open to the terrace, two shut for the vessels
    X=bay(5,14.2,1.04);sh=(3,4) if kit else (0,1);f=lambda s,i:((PO if i==(3 if kit else 1) else PL) if i in sh else None) if s=='F' else V_
    def g(m,X,Z,b):
        ftile(m,X[0]+.1,Z[0]+.1,X[5]-.1,Z[1]-.1,b+.004);x=X[3] if kit else X[2];m.box(x-.05,b,Z[0]+.1,x+.05,b+2.9,Z[1]-.1,(LIME,'#e6dfce'),.003,.8);m.solid(x-.06,Z[0],x+.06,Z[1],b-1,b+3)
        a,c=(X[3],X[5]) if kit else(X[0],X[2])
        if kit:
            for q in(.35,.95,1.55):m.box(a+.2,b+q,Z[0]+.25,c-.2,b+q+.05,Z[0]+.95,(FINE,LACR_),.006,.6,ax=0)
            for x in(a+.25,(a+c)/2,c-.25):[m.box(x-.035,b,z-.035,x+.035,b+1.9,z+.035,(FINE,LACR_),.006) for z in(Z[0]+.28,Z[0]+.92)]
            if not lod:[J.vessels(m,a+.4+i*2.45,a+2.5+i*2.45,Z[0]+.25,Z[0]+.95,b+q) for i in range(2) for q in(.40,1.0)]
            [J.cab(m,a+1.0+i*1.9,Z[1]-.75,b,1.2,1.0,.6) for i in(1,)]
        else:
            J.cab(m,a+1.1,Z[0]+.55,b,1.4,1.7,.65);J.cab(m,a+2.7,Z[0]+.55,b,1.2,1.3,.6,'#3a1a14');[m.lathe([(0,0),(.12,0),(.12,1.1),(0,1.1)],(MAT,'#d0bb7c'),14,a+4.0+.27*i,b,Z[0]+.45) for i in range(4)]
        q=(X[0]+X[1])/2 if kit else(X[4]+X[5])/2;table(m,q,Z[0]+.9,b,1.6,.6,.72,LACR_);mats(m,[(q+(2.4+i*1.5)*(1 if kit else -1),Z[0]+1.2) for i in range(3)],b+.012)
    return pav(lod,seed,X,[-2.1,2.1],.40,.42,2.95,.165,f,'gab',.80,1.25,boards=[],steps=(('F',0,2.6),),ceil=False,furn=g)
def ianh(lod): # the hall of 1764, kept behind the new one: the tablet was moved here when the great hall was repaired
    X=bay(3,8.4,1.08);f=lambda s,i:(PO if i==1 else PL) if s=='F' else V_
    def g(m,X,Z,b):
        ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[2]-.1,b+.004);table(m,0,Z[0]+1.0,b,2.0,1.1,.5,LACR_);m.box(-.55,b+.50,Z[0]+.65,.55,b+.52,Z[0]+1.35,(CLOTH,'#b8963c'),.004,.5);Na.pscreen(m,0,Z[0]+.32,b,['peo%d'%(i%4) for i in range(6)],.46,1.7);table(m,0,.3,b,1.2,.5,.70,LACB_);m.push(0,b+.70,.3);cens(m,.28);m.pop();[J.cab(m,s*3.1,Z[0]+.5,b,1.3,1.4,.6) for s in(1,-1)];mats(m,[(0,1.2)],b+.01)
    return pav(lod,1703,X,[-2.4,0,2.4],.50,.52,2.8,.165,f,'gab',.85,1.25,boards=[],steps=(('F',0,2.4),),ceil=False,furn=g)
# ---- terraces, ways, small things of the rite
HU,HD=1.35,.70 # upper and lower terrace above the court
UT=(-21.4,21.4,-8.6,16.4);DT=(-19.0,19.0,16.4,46.6)
def terr_(lod):
    m=Mesh(1705,lod);rg=m.rg;tier(m,*DT,HD,0,rg,skip='b');tier(m,*UT,HU,0,rg)
    for x,s in((0,3.6),(-10.2,1.9),(10.2,1.9)):m.push(x,HD,UT[3]);stairs(m,s,HU-HD,0,rg);m.pop()
    m.push(0,0,DT[3]);stairs(m,10.6,HD,0,rg,run=.38);m.pop();[(m.push(s*UT[1],0,-3.0,s*PI/2),stairs(m,1.6,HU,0,rg),m.pop()) for s in(1,-1)]
    for x in(-1.9,1.9):m.push(x,0,DT[3]+.0,-PI/2);m.poly([(0,-.2),(1.45,-.2),(1.45,.16),(1.2,.22),(.05,HD+.05),(0,HD+.05)],.20,(GRAN,GR),.012);m.pop()
    if lod:m.quad([DT[0],HD,DT[3]],[DT[1],HD,DT[3]],[DT[1],HD,DT[2]],[DT[0],HD,DT[2]],(GRAN,'#c9beb0'),seg=4);m.quad([UT[0],HU,UT[3]],[UT[1],HU,UT[3]],[UT[1],HU,UT[2]],[UT[0],HU,UT[2]],(GRAN,'#cfc5b8'),seg=4);return m
    hall_=(-8.5,-6.1,8.5,6.1);W_=((-20.3,1.4,-14.4,17.),(14.4,1.4,20.3,17.));slabs(m,UT[0]+.42,UT[2]+.42,UT[1]-.42,UT[3]-.42,HU,rg,1.0,holes=(hall_,)+W_)
    b=nb_();rough(m,DT[0]+.44,DT[2]+.03,DT[1]-.44,DT[3]-.42,rg,[(-.95,DT[2]-1,.95,DT[3]+1),(5.6,32.2,8.4,35.0),(9.5,18.4,10.9,28.2),(6.2,26.9,10.9,28.2),(6.2,28.2,7.6,32.2),(6.2,35.0,7.6,41.8),(.95,40.5,7.6,41.8)],b,HD)
    J.bway(m,-.95,UT[3]+1.5,.95,DT[3]-.42,HD+.07,b,rg)
    for q,ax in(((9.6,18.4,10.8,28.1),2),((6.3,27.0,9.6,28.1),0),((6.3,28.1,7.5,32.2),2),((6.3,35.,7.5,41.7),2),((.95,40.6,6.3,41.7),0)):J.bway(m,*q,HD+.06,b,rg,ax)
    for i in range(8):
        for j in range(8):x0,z_=5.65,32.25;slab(m,[(x0+i*.335+.003,z_+j*.335+.003),(x0+i*.335+.003,z_+j*.335+.332),(x0+i*.335+.332,z_+j*.335+.332),(x0+i*.335+.332,z_+j*.335+.003)],HD+.13,rg,'#5e5a58',th=.2,bev=.01,buf=b)
    flush(m,b);m.quad([DT[0]+.3,HD-.03,DT[3]-.3],[DT[1]-.3,HD-.03,DT[3]-.3],[DT[1]-.3,HD-.03,DT[2]],[DT[0]+.3,HD-.03,DT[2]],(EARTH2,'#8f8468'),seg=1.6);return m
def panw(lod): # square of dark brick on which the king stood
    m=Mesh(1706,lod);tier(m,-1.5,1.5,-1.5,1.5,.16,0,m.rg,cap=.12);J.ftile(m,-1.25,-1.25,1.25,1.25,.162);return m
def altar(lod):return J.dan(lod,4.2,3.4,.34,1707) # where the animals were looked over
def tentp(lod):return J.dan(lod,2.6,2.6,.24,1708)
def pit(lod): # pit in which the prayer and the silk were buried after the rite, under a stone lid
    m=Mesh(1709,lod);rg=m.rg;tier(m,-1.3,1.3,-1.3,1.3,.20,0,rg,cap=.15);slabs(m,-1.0,-1.0,1.0,1.0,.20,rg,.7,holes=((-.6,-.6,.6,.6),));m.quad([-.6,-.1,.6],[.6,-.1,.6],[.6,-.1,-.6],[-.6,-.1,-.6],(EARTH2,'#4a4030'));[(m.push(0,0,0,a*PI/2),m.quad([.6,-.12,-.6],[-.6,-.12,-.6],[-.6,.2,-.6],[.6,.2,-.6],(GRAN,'#8a8478'),seg=.6),m.pop()) for a in range(4)];m.box(-.62,.20,-.50,.62,.30,.80,(GRAN,'#ded5c8'),.02,.5);m.solid(-.7,-.7,.7,.8,-.4,.5);return m
def scrn(lod): # wall of three sides that hides what stands behind it, with a small gate in the middle
    m=Mesh(1710,lod);rg=m.rg;o=J.og(1 if lod else 0,1710,1.7,2.1,.14,None,None,.12,1.1,ov=.45);into_(m,o)
    for s in(1,-1):
        for x,z,L,a in((s*3.10,0,4.2,0),(s*5.2,1.3,2.6,PI/2)):m.push(x,0,z,a);Pl0.gwall(m,L,1.75,0,rg);m.solid(-L/2,-.2,L/2,.2,-1,1.9);m.pop()
    return m
def into_(m,o): # put a finished model into another one, as it is
    k=0
    for p,n,u,c,t in zip(o.p,o.n,o.u,o.c,o.t):
        i=len(m.p);m.add(p,n,u,np.asarray(t)-k,(FINE,'#ffffff'));m.c[i]=np.asarray(c,float).copy();m.u[i]=np.asarray(u,float).copy();k+=len(p)
    for s in o.col:m.solid(s[0],s[1],s[2],s[3],s[4],s[5])
    for f in o.fl:m.floor(*f)
    for pn,ar,M,O,cc in o.inst:m.scatter((pn,ar),M,O,0,cols=cc)
def ilm(lod): # Ilcheommun, the king's own gate at the back of the shrine
    return J.og(lod,1711,2.6,2.9,.16,'s:日瞻門',None,.16,1.6,ov=.6)
def tentr(lod): # store of tents, poles and awnings, two bays
    def g(m,X,Z,b):
        for i in range(9):m.tube([[X[0]+.3+.13*i,b+.02,Z[0]+.4],[X[0]+.34+.13*i,b+2.3,Z[0]+.16]],.028,(PLANK,'#9a7a52'),7)
        for i in range(6):q=X[1]+.55+.52*(i%3);m.tube([[q,b+.22+.40*(i//3),Z[0]+.2],[q,b+.22+.40*(i//3),Z[0]+2.0]],.19,(CLOTH,['#e6dfca','#4a6a80','#d9d0b8'][i%3]),14);[m.tube([[q,b+.22+.40*(i//3),z],[q,b+.22+.40*(i//3),z+.03]],.197,(MAT,'#a08a50'),14) for z in(Z[0]+.6,Z[0]+1.5)]
        m.box(X[0]+.2,b,.7,X[0]+1.2,b+.42,1.35,PW,.012,.5);[m.tube([[X[0]+.5+.12*math.cos(t),b+.47+.02*k,1.0+.12*math.sin(t)] for t in np.linspace(0,6.2,12)],.014,(CLOTH,'#b89a60'),5) for k in range(3)]
    return rng(lod,1712,lambda s,i:OP if s=='F' else V_,g,n=2,back=(0,1),steps=((0,1.4),(1,1.4)))
def corr(lod): # corridor at both sides of the inner gate, open to the court
    return rng(lod,1713,lambda s,i:None if s=='F' else V_,lambda m,X,Z,b:[m.box(X[i]+.5,b+.38,Z[0]+.25,X[i+1]-.5,b+.43,Z[0]+.65,(PLANK,'#8a5a3a'),.008,.6,ax=0) or [m.box(X[i]+q-.03,b,Z[0]+.3,X[i]+q+.03,b+.38,Z[0]+.6,(PLANK,'#8a5a3a'),.006) for q in(.7,1.7)] for i in(0,2)],n=3)
def bathh(lod): # bath and royal kitchen at the end of the row
    def g(m,X,Z,b):
        w=(PLANK,'#a07a50');n=16;c=(X[0]+X[1])/2
        for i in range(n):a=2*PI*(i+.5)/n;m.push(c+math.sin(a)*.66,b,-.5+math.cos(a)*.66,a);m.box(-.132,0,-.02,.132,.62,.02,w,.004);m.pop()
        m.lathe([(0,.48),(.64,.48)],(GLAZE,'#1c2a2a'),24,c,b,-.5);[m.lathe([(.68,q),(.70,q+.02),(.68,q+.04)],(MAT,'#b89a5a'),24,c,b,-.5) for q in(.12,.48)];m.solid(c-.7,-1.2,c+.7,.2,-.5,b+.7);stove(m,X[1]+1.65 if 0 else X[2]-.6,Z[0]+.95,b,m.rg);table(m,X[2]+1.4,.9,b,1.4,.6,.72,'#7a5236');[Go.jar(m,X[3]-.45,Z[0]+.4+i*.5,.42,b) for i in range(3)]
    return rng(lod,1714,lambda s,i:OP if s=='F' else V_,g,back=(0,2),steps=((0,1.3),(1,1.3),(2,1.3)))
def clepr(lod): # room of the water clock: three jars one below the other, a float with its rod
    def g(m,X,Z,b):
        c=X[0]+1.2
        for i,(q,h) in enumerate(((1.35,.52),(.72,.46),(.10,.60))):
            z=Z[0]+.5+i*.62;m.box(c-.42,b,z-.30,c+.42,b+q,z+.30,(GRAN if i<2 else FINE,'#cfc6b8' if i<2 else '#5a2418'),.02,.5) if q>.2 else None;r=.27 if i<2 else .20;m.lathe([(0,.0),(r*.8,0),(r,.08),(r*.96,h-.06),(r*1.05,h),(r*.92,h),(r*.86,h-.10),(0,h-.12)],(BRONZE,'#6a6448'),22,c,b+q,z);m.tube([[c,b+q+.10,z+r*.9],[c,b+q+.06,z+r+.16]],.014,(BRONZE,'#6a6448'),7) if i<2 else m.box(c-.02,b+q+.2,z-.004,c+.02,b+q+1.15,z+.004,(FINE,'#c8a878'),.002)
        m.solid(c-.45,Z[0],c+.45,Z[0]+2.1,b-1,b+1.8);J.drum(m,X[1]+1.0,Z[0]+.6,b,.36,'#8a2a20');jng(m,X[1]+2.0,Z[0]+.5,b,.2);mats(m,[(X[1]+1.2,.7)],b+.01);sdesk(m,X[1]+1.2,.0,b+.01)
    return rng(lod,1715,lambda s,i:OP if s=='F' else V_,g,n=2,back=(0,1),steps=((0,1.4),(1,1.4)))
def shed3(lod): # guards of the gate: a heated room and an open one with staves and lanterns
    def g(m,X,Z,b):
        k=b+.013;mats(m,[(X[0]+1.2,.2)],k);sdesk(m,X[0]+1.2,-.7,k);Hs.lampstand(m,X[0]+.5,-1.3,k);Gb.rack(m,X[1]+1.2,Z[0]+.35,b,0,6) if 0 else None
        for i in range(8):m.tube([[X[2]+.4+.2*i,b,Z[0]+.42],[X[2]+.4+.2*i,b+1.95,Z[0]+.16]],.02,(FINE,'#8a3a24'),7)
        [m.lathe([(.05,0),(.15,.04),(.17,.22),(.15,.40),(.05,.44)],(HANJI,'#e8d8b0'),12,X[1]+.6+.6*i,b+1.5,Z[0]+.35) for i in range(3)];m.tube([[X[1]+.2,b+1.98,Z[0]+.35],[X[2]-.2,b+1.98,Z[0]+.35]],.018,PW,6);table(m,X[1]+1.2,.2,b,1.3,.6,.4,'#7a5236')
    return rng(lod,1716,lambda s,i:(DO if i==0 else OP) if s=='F' else V_,g,rooms=((-3.6,-1.2,-2.1,2.1),),inner=(('x',-1.2,-2.1,2.1,0),),maru=(1,),back=(0,1,2),steps=((0,1.2),(1,1.3),(2,1.3)))
# ---- Left Police Bureau
ROPE=(CLOTH,'#a8281e')
def coil(m,x,y,z,r=.13,n=4,ax=2): # hank of the red cord with which robbers were tied
    for k in range(n):m.tube([([x+r*math.sin(t),y-r*1.5+r*1.5*math.cos(t),z+.018*k] if ax==2 else [x+r*math.sin(t),y+.016*k,z+r*math.cos(t)]) for t in np.linspace(0,2*PI,15)],.010,ROPE,5,cap=False)
def pdh(lod): # hall of the police: the captain before his screen, cords and iron rods along the wall, a night board with the beats of the city
    X=bay(5,14.2,1.10);Z=np.array([-2.9,1.4,2.7]);f=lambda s,i:None if s=='F' else (D_ if i==2 else W_ if i in(1,3) else V_) if s=='B' else (None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,-1.6,y,0,'#2a4a6a','#c8a04a',1.7,.85);sdesk(m,0,-.75,y,PI);[Na.candle(m,s*1.35,-1.6,y,1.1) for s in(1,-1)]
        for s in(1,-1):
            x0=s*2.15;m.box(x0-.75,b+1.72,Z[0]+.10,x0+.75,b+1.80,Z[0]+.16,PW,.006,.6,ax=0)
            if not lod:
                for i in range(6):
                    q=x0-.62+i*.25;m.tube([[q,b+1.76,Z[0]+.16],[q,b+1.76,Z[0]+.24]],.010,IR_,5)
                    if s>0:coil(m,q,b+1.76,Z[0]+.20)
                    else:m.tube([[q,b+1.70,Z[0]+.21],[q,b+1.05,Z[0]+.21]],[.012,.020],IR_,8);m.tube([[q,b+1.70,Z[0]+.21],[q,b+1.52,Z[0]+.21]],.017,(CLOTH,'#7a2a22'),7) # iron rod with a cloth grip
            q=s*(X[4]+X[5])/2;sdesk(m,q,-.8,k);mats(m,[(q,.1)],k);frack(m,q,Z[0]+.34,k,1.8,1.7,5);Hs.lampstand(m,q-s*.9,-1.5,k);mats(m,[(s*1.7,.1),(s*3.0,.1)],y)
        if not lod:laid(m,-2.0,.75,y,'map',1.0,.82,.05,'#4a4a5a')
    m=pav(lod,1730,X,Z,.55,.95,2.8,.16,f,'gab',.95,1.35,ceil=False,furn=g,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[1],Z[0],Z[1]),(X[4],X[5],Z[0],Z[1])),inner=(('z',Z[1],X[0],X[1],0),('z',Z[1],X[4],X[5],0),('x',X[1],Z[0],Z[1],1),('x',X[4],Z[0],Z[1],1)),
     boards=[(X[1]+.06,Z[0]+.08,X[4]-.06,Z[2]-.08),(X[0]+.08,Z[1]+.06,X[1]-.02,Z[2]-.08),(X[4]+.02,Z[1]+.06,X[5]-.08,Z[2]-.08)],steps=(('F',0,2.6),))
    if not lod:[m.box(X[i]+.12,.95+2.40,Z[1]-.08,X[i+1]-.12,.95+3.12,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in(0,4)]
    return m
def patr(lod): # room of the night watch: lanterns, clappers, staves, the tallies of the beats on their pegs
    def g(m,X,Z,b):
        k=b+.013
        for i in range(10):m.tube([[X[0]+.3+.18*i,b,Z[0]+.42],[X[0]+.3+.18*i,b+1.9,Z[0]+.16]],.021,(FINE,'#9a7448' if i%3 else '#8a3a24'),7)
        m.tube([[X[1]+.15,b+2.05,-.6],[X[2]-.15,b+2.05,-.6]],.018,PW,6)
        for i in range(4):x=X[1]+.45+i*.5;m.tube([[x,b+2.05,-.6],[x,b+1.72,-.6]],.006,IR_,4);m.lathe([(.04,0),(.13,.04),(.16,.20),(.13,.36),(.04,.40)],(HANJI,'#ecd9a8' if i%2 else '#d8604a'),14,x,b+1.32,-.6)
        m.box(X[1]+.4,b+.85,Z[0]+.10,X[2]-.3,b+1.75,Z[0]+.14,(PLANK,'#7a5a3a'),.008,.5)
        if not lod:[(m.tube([[X[1]+.62+.26*i,b+1.62-.28*j,Z[0]+.14],[X[1]+.62+.26*i,b+1.62-.28*j,Z[0]+.19]],.007,IR_,4),m.box(X[1]+.59+.26*i,b+1.44-.28*j,Z[0]+.165,X[1]+.65+.26*i,b+1.60-.28*j,Z[0]+.180,(FINE,'#d0b078'),.003)) for i in range(6) for j in range(3) if (i*5+j*3)%7]
        [m.tube([[X[1]+1.0+.34*i,b+.42,.6],[X[1]+1.24+.34*i,b+.42,.72]],.035,(FINE,'#a8804c'),8) for i in range(3)];table(m,X[1]+1.2,.65,b,1.5,.5,.38,'#7a5236')
        mats(m,[(X[2]+1.2,.3)],k);Hs.quilt(m,X[2]+.65,k,-1.4,0,['#7a8aa0','#c8b890'],w=.75);Hs.quilt(m,X[2]+1.7,k,-1.4,0,['#8a6a50','#d0c4a8'],w=.75)
    return rng(lod,1731,lambda s,i:(DO if i==2 else OP) if s=='F' else V_,g,rooms=((1.2,3.6,-2.1,2.1),),inner=(('x',1.2,-2.1,2.1,0),),back=(0,1,2),steps=((0,1.3),(1,1.3),(2,1.2)))
def loot(lod): # goods taken from thieves, each with a paper slip: chests, brass, bolts of cloth, hats
    def g(m,X,Z,b):
        rg=m.rg;tag=lambda x,y,z:m.box(x-.03,y-.11,z,x+.03,y+.05,z+.003,(HANJI,'#f0e8d0'),0,1)
        for x,q in((X[0]+.8,.35),(X[0]+1.75,.45)):Hs.cabinet(m,x,Z[0]+.42,0,.85,.45,2,y=b,c='#8a4a2c',metal='#c8a860',h=.62);tag(x+.25,b+1.0,Z[0]+.66)
        for q in(.45,1.0,1.55):m.box(X[1]+.15,b+q,Z[0]+.16,X[2]-.15,b+q+.04,Z[0]+.66,PW,.005,.6,ax=0)
        [m.box(x-.03,b,Z[0]+.16,x+.03,b+1.95,Z[0]+.66,PW,.005,.6) for x in(X[1]+.15,X[2]-.15)]
        for i in range(6):x=X[1]+.38+i*.31;m.lathe([(.05,0),(.10,.02),(.12,.09),(.125,.09),(.09,.03),(0,.02)],(BRONZE,'#c8a24e'),18,x,b+.49,Z[0]+.42);m.lathe([(.03,0),(.05,.05),(.045,.14),(.03,.16),(.035,.18),(0,.17)],(BRONZE,'#b8924a'),14,x,b+1.04,Z[0]+.42) if i%2 else m.box(x-.12,b+1.04,Z[0]+.24,x+.12,b+1.16+.05*(i%3),Z[0]+.58,(CLOTH,['#e6dfca','#4a6a80','#a84a4a'][i//2]),.02,.3);i%2==0 and tag(x,b+1.13,Z[0]+.60)
        for i in range(5):m.tube([[X[1]+.3+i*.38,b+1.68,Z[0]+.2],[X[1]+.3+i*.38,b+1.68,Z[0]+.62]],.075,(CLOTH,['#e8e2d0','#5a7a90','#d8c07a','#b85a5a','#e8e2d0'][i]),12)
        Go.jar(m,X[2]+.5,Z[0]+.45,.6,b);Go.jar(m,X[2]+1.05,Z[0]+.40,.45,b);sacks(m,X[2]+1.5,Z[0]+.5,b,1,2,2,'#d8c8a0');table(m,X[2]+1.0,.8,b,1.5,.6,.5,'#7a5236');m.box(X[2]+.5,b+.50,.6,X[2]+.95,b+.515,.98,(HANJI,'#ece2c8'),.003)
        [m.lathe([(0,.0),(.20,.0),(.205,.008),(.085,.016),(.080,.12),(0,.125)],(GLAZE,'#17130f'),20,X[2]+1.35+.12*i,b+.50+.03*i,.8) for i in range(2)]
    return rng(lod,1732,lambda s,i:OP if s=='F' else V_,g,back=(0,2),steps=((0,1.3),(1,1.3),(2,1.3)))
# ---- the two guards
def forge(lod): # workshop of the guards: a hearth with its bellows, anvil on a stump, blades and arrowheads
    def g(m,X,Z,b):
        rg=m.rg;x=X[0]+1.2;m.box(x-.75,b,Z[0]+.3,x+.75,b+.62,Z[0]+1.35,(EARTHW,'#8a7862'),.06,.5);m.box(x-.40,b+.62,Z[0]+.5,x+.40,b+.66,Z[0]+1.1,(STONE,'#2a2420'),.02);m.poly([(-.5,.62),(.5,.62),(.28,2.4),(-.28,2.4)],.5,(EARTHW,'#8a7862'),.03) if 0 else None;m.push(x,b,Z[0]+.42);m.poly([(-.74,.60),(.74,.60),(.34,2.7),(-.34,2.7)],.42,(EARTHW,'#a8947a'),.03);m.pop();m.solid(x-.8,Z[0],x+.8,Z[0]+1.4,b-1,b+1)
        pr=proto(lambda q:q.box(-.05,-.03,-.04,.05,.03,.04,(STONE,'#ffffff'),.012),'coal');O=[(x+rg.uniform(-.34,.34),b+.68+rg.uniform(0,.05),Z[0]+.8+rg.uniform(-.25,.25)) for _ in range(70)];m.scatter(pr,[rotm(rg.uniform(0,6),rg.uniform(0,3)) for _ in O],O,.1,cols=[np.array([2.2,.42,.06]) if rg.random()<.35 else lin('#2a2624') for _ in O]) if not m.lod else None
        m.box(x+.85,b+.05,Z[0]+.45,x+1.65,b+.62,Z[0]+1.05,(PLANK,'#8a6a48'),.012,.5);m.tube([[x+1.65,b+.36,Z[0]+.75],[x+2.05,b+.36,Z[0]+.75]],.03,PW,7);m.tube([[x+.70,b+.40,Z[0]+.75],[x+.86,b+.40,Z[0]+.75]],.05,IR_,8);m.solid(x+.85,Z[0]+.4,x+1.65,Z[0]+1.1,b-1,b+.7) # box bellows with its push rod
        m.lathe([(0,0),(.26,0),(.24,.45),(0,.45)],(PLANK,'#7a5a3a'),14,x+.2,b,.6);m.box(x+.02,b+.45,.48,x+.38,b+.60,.72,IR_,.015);m.solid(x-.1,.3,x+.5,.9,b-1,b+.6);m.tube([[x+.05,b+.63,.55],[x+.42,b+.64,.68]],.012,(BRONZE,'#e06a28'),6)
        m.lathe([(0,0),(.24,0),(.27,.34),(.29,.35),(.25,.33),(.22,.05),(0,.05)],(PLANK,'#8a6c4a'),16,x+1.1,b,.7);m.lathe([(0,.27),(.25,.27)],(GLAZE,'#22302e'),14,x+1.1,b,.7)
        c=X[1]+1.4;table(m,c+.9,Z[0]+.6,b,2.4,.7,.62,'#7a5236')
        if not m.lod:
            for i in range(9):q=c-.15+i*.26;m.poly([(q-.018,b+.63),(q+.018,b+.63),(q+.02,b+.64),(q-.02,b+.64)],.7,(BRONZE,'#b8b8b4'),0) if 0 else m.box(q-.016,b+.62,Z[0]+.32,q+.016,b+.632,Z[0]+.88,(BRONZE,'#aeb0ae'),.004)
            for i in range(5):Sg.bow(m,X[2]+.5+i*.30,b+1.55,Z[0]+.16)
        m.box(X[2]+.2,b+1.50,Z[0]+.10,X[3]-.2,b+1.56,Z[0]+.15,PW,.004,.8,ax=0);table(m,X[2]+1.2,.8,b,1.5,.5,.36,'#7a5236');[m.tube([[X[2]+.6+.05*i,b+.385,.62],[X[2]+.7+.05*i,b+.385,1.0]],.006,(FINE,'#c8b080'),4) for i in range(16)]
    return rng(lod,1740,lambda s,i:None if s=='F' and i==0 else OP if s=='F' else V_,g,back=(1,2),steps=((0,1.6),(1,1.3),(2,1.3)))
def barr(lod): # quarters of the soldiers: a long heated floor, bedding, hats and quivers on the wall
    def g(m,X,Z,b):
        k=b+.013
        for i in range(3):
            for j in range(2):Hs.quilt(m,X[i]+.6+j*1.1,k,-1.45,0,[['#7a8aa0','#c8b890'],['#5a6a80','#d0c4a8']][j],w=.72)
            m.tube([[X[i]+.25,b+1.72,Z[0]+.12],[X[i+1]-.25,b+1.72,Z[0]+.12]],.014,PW,5)
            for j in range(3):q=X[i]+.55+.62*j;m.push(q,b+1.55,Z[0]+.24,0,1.2);m.lathe([(0,.16),(.06,.155),(.10,.09),(.11,.0),(.24,-.012),(.245,-.004),(.11,.01)],(CLOTH,'#2a2624'),18);m.lathe([(.111,.0),(.113,.03)],ROPE,16);m.pop()
        mats(m,[(X[0]+1.2,.5),(X[1]+1.0,.4),(X[2]+1.2,.6)],k);Wa.table_(m,X[1]+1.2,.9,k,0,.24)
    return rng(lod,1741,lambda s,i:DO if s=='F' and i==1 else D_ if s=='F' else V_,g,rooms=((-3.6,3.6,-2.1,2.1),),maru=(0,1,2),steps=((0,1.1),(1,1.2),(2,1.1)))
# ---- ground of the yards. Shrine: g inner court, h fasting yard beside it, m middle yard, i yard of the royal fasting house, o outer yard
def gnd(seed,rects,ways,keep=lambda x,z:True):
    def f(lod):
        m=J.earth(seed,rects,0,0,keep);b=nb_();[J.bway(m,*q,.10,b,m.rg,ax) for q,ax in ways];flush(m,b) if ways else None;return m
    return f
GY=dict(yg=gnd(1760,[(-29.4,-22,33.4,64.4)],[((-.95,48.6,.95,61.6),2)],lambda x,z:not(abs(x)<20.6 and -8<z<15.6) and not(abs(x)<18.4 and 15<z<46)),yh=gnd(1761,[(35,36.8,54.4,71.6)],[]),
 ym=gnd(1762,[(-26,71,29,105.6),(-46,86,-26,105.6)],[((-.95,72.6,.95,103.6),2),((.95,81.7,17.2,82.9),0),((.95,91.4,29.4,92.6),0)]),yi=gnd(1763,[(30.4,74,58.4,105.6)],[]),yo=gnd(1764,[(-55.6,110.4,67.6,156)],[]),
 yp=gnd(1765,[(-24.4,-23.4,24.4,22.4)],[]),ye=gnd(1766,[(-44.4,-34.4,44.4,33.4)],[]))
gt_=lambda l:J.gt(l,1701,9.6,4.8,1.45,3.4,(1,2),bk=1.0,ws=4.4,r=.20)
KIND=dict(mh=mainh,wpa=lambda l:wingp(l,1718,True),wpb=lambda l:wingp(l,1719,False),ia=ianh,te=terr_,ig=gt_,eg=lambda l:J.gt(l,1702,11.0,5.2,.55,3.75,(1,),r=.225,ws=5.0),pan=panw,alt=altar,tnt=tentp,pit=pit,scr=scrn,ilm=ilm,tnr=tentr,cor=corr,bat=bathh,clp=clepr,g3=shed3,
 ajs=J.ajs,mml=J.mml,hdc=J.hdc,jsc=J.jsc,wga=lambda l:J.wng(l,1717,1),agc=J.agc,ins=Ju.ins,wel=J.well,hma=J.hma,stp=lambda l:step_(l),og=lambda l:J.og(l,521,2.7,2.85,.14,None,None,.16,1.6,ov=.6),
 v10=lambda l:J.wal(l,10.),v5=lambda l:J.wal(l,5.),v2=lambda l:J.wal(l,2.5),l10=lambda l:J.wal(l,10.,1.95),l5=lambda l:J.wal(l,5.,1.95),l2=lambda l:J.wal(l,2.5,1.95),
 pdh=pdh,pat=patr,lot=loot,cl3=lambda l:Ju.cell(l,3,1735),jal=Yu.jal,frg=forge,bar=barr,cmd=Gw.cmd_,wep=wep,can=can,tgt=tgt,arm=Yu.arm,flg=Nd.flg,sta=lambda l:stab(l,1742,[('dun',0),('bay',1),('dark',0)]),
 gto=gto,gtc=lambda l:gto(l,0),gta=Yu.gta,gw=gw,bp=nam_('s:左捕盜廳'),be=lambda l:nb3(l,'s:御營廳'),
 **{k:K_[k] for k in('ra','rb','rc','re','rh','rf','nca','bgd','hit','ogg','w10','w5','w2')},**GY)
def step_(lod):m=Mesh(1720,lod);stairs(m,2.2,1.0,0,m.rg);return m
def nb3(l,key):m=Mesh(1501,l);board_(m,key,.58,4.72,4.02,.22);[m.box(s*.6-.03,4.98,3.55,s*.6+.03,5.04,4.0,Yu.IRON,.004) for s in(1,-1)];return m
SHR={'mh','wpa','wpb','ia','ig','eg','scr','ilm','ajs','mml','hdc','jsc','wga','agc','og','v10','v5','v2','l10','l5','l2'} # the shrine: flat red and green, well kept
IK={'mh','wpa','wpb','ia','ajs','mml','hdc','jsc','wga','agc'}
RAW=set(GY)|{'te','pan','alt','tnt','pit','wel','hma','stp','jal','tgt','arm','flg','hit'}
DULL={'gto','gtc','gta','cmd','pdh','nca','bgd','bp','be','ins','cor'}
SLIM={'ra','rb','rc','re','rh','rf','sta','wep','can','frg','bar','pat','lot','bat','clp','g3','tnr','cor','w10','w5','w2','gto','gtc','gta'}
# ---- the King's Own Guard at Ihyeon, after the drawings of its headquarters of 1799 and 1801 with the bays written beside each building
def st_range(lod,seed,goods,op=1,d=4.8,b=.36,hf=2.62,hu=1.95): # stores of two floors, three bays long: stone and brick below, planks and lattice above; the next length joins on to the right
    L=7.2;X=np.linspace(-L/2,L/2,4);m=Mesh(seed,lod);rg=m.rg;pf=d/2+.42;yf=b+hf;yc=yf+hu;zf=d/2
    for sg in(1,-1):
        m.push(0,0,0,0 if sg>0 else PI)
        if lod:m.box(-L/2,-1.6,pf-.4,L/2,b,pf,(GRAN,GR),0,3)
        else:st2(m,-L/2,L/2,b-.24,b,pf,rg,big=True);m.box(-L/2,-1.6,pf-.4,L/2,b-.24,pf-.02,(GRAN,'#b9b0a4'),0,.9,ax=0,skip='y+')
        m.pop()
    m.floor(-L/2,-pf,L/2,pf,b);m.quad([-L/2,b-.006,pf-.05],[L/2,b-.006,pf-.05],[L/2,b-.006,-pf+.05],[-L/2,b-.006,-pf+.05],(EARTH,'#b9a88c'),seg=.8 if not lod else 3)
    for sg,z in((1,zf),(-1,-zf)):
        m.push(0,0,z,0 if sg>0 else PI)
        for i in range(3):
            x0,x1=X[i]+.12,X[i+1]-.12;j=i if sg>0 else 2-i
            if sg>0 and j==op or(sg>0 and op<0 and j==1):fill(m,(x0,x1),(b,yf-.42),'plank',rg,open_=int(op>=0))
            else:
                hwabang(m,x0,x1,b,yf-.42,0,rg) if not lod else m.box(x0,b,-.12,x1,yf-.42,.12,(GRAN,'#aca294'),0,.8,ax=0);m.solid(x0,-.14,x1,.14,b-1,yf)
                if sg>0:xm=(x0+x1)/2;m.box(xm-.36,yf-1.02,-.02,xm+.36,yf-.62,.15,(BEAM,'#8a6a4c'),.006,.6);[m.box(xm-.30+k*.10,yf-.97,.02,xm-.27+k*.10,yf-.67,.165,(BEAM,'#5a4430'),0,1) for k in range(7)]
            m.box(X[i],yf-.42,-.13,X[i+1],yf-.06,.13,(BEAM,'#c8b08e'),.01 if not lod else 0,.9,ax=0) # beam of the upper floor
            y0,y1=yf-.06,yc-.30
            if sg>0:
                xm=(x0+x1)/2;w=.46;m.box(x0,y0,-.05,x1,y1,.0,(PLANK,'#a8845c'),0,.8)
                if not lod:
                    n=int((x1-x0)/.26);[m.box(x0+(x1-x0)*k/n+.005,y0,.0,x0+(x1-x0)*(k+1)/n-.005,y1,.028,(PLANK,lin('#b08a60')*rg.uniform(.85,1.12)),.004,.7) for k in range(n)]
                    m.box(xm-w-.07,y0+.48,.02,xm+w+.07,y0+1.42,.05,(BEAM,'#8a6a4c'),.006,.6);m.quad([xm-w,y0+.55,.054],[xm+w,y0+.55,.054],[xm+w,y0+1.35,.054],[xm-w,y0+1.35,.054],(HANJI,'#cfc4a4'),seg=.6);lattice(m,xm-w,y0+.55,xm+w,y0+1.35,.055,'sq',(BEAM,'#6a4c34'),p=.13)
                else:m.box(xm-w,y0+.5,0,xm+w,y0+1.4,.05,(BEAM,'#6f5a44'),0,1)
            else:m.box(x0,y0,-.06,x1,y1,.06,(LIME,'#e6ddc8'),.003,.8)
            m.box(X[i],yc-.32,-.11,X[i+1],yc,.11,(BEAM,'#c8b08e'),.01 if not lod else 0,.9,ax=0)
        for x in(X[:-1] if sg>0 else X[1:]):
            (column(m,x,0,b,yc,.15,base=True,head=1) if not lod else m.box(x-.13,b,-.13,x+.13,yc,.13,(BEAM,'#a88a68'),0,1));m.solid(x-.15,-.15,x+.15,.15,-1,yc)
        m.pop();m.tube([[-L/2,yc+.28,z],[L/2,yc+.28,z]],.125,(PAINT,GRN),12 if not lod else 5,seg=1.2,cap=False);m.box(-L/2,yc,z-.05,L/2,yc+.17,z+.05,(PAINT,GRN),.008 if not lod else 0,1.2,ax=0)
    m.box(-L/2-.0,b,-zf+.1,-L/2+.10,yc+.3,zf-.1,(LIME,'#e1d8c4'),0,.9);m.solid(-L/2-.05,-zf,-L/2+.12,zf,-1,yc)
    [m.beam([x,yf-.20,-zf],[x,yf-.20,zf],.20,.26,(BEAM,'#a88a68')) for x in X[1:3]];m.quad([-L/2,yf-.08,-zf],[L/2,yf-.08,-zf],[L/2,yf-.08,zf],[-L/2,yf-.08,zf],(PLANK,'#8a6a48'),seg=1.4 if not lod else 4)
    m.quad([-L/2,yc+.2,-zf],[L/2,yc+.2,-zf],[L/2,yc+.2,zf],[-L/2,yc+.2,zf],(BEAM,'#5a4a38'),seg=3)
    palace_gable(m,L,d,yc+.28,.70,0,(0,0),slope=.58)
    if not lod:
        column(m,X[1],0,b,yf-.3,.13,base=True,head=None);column(m,X[2],0,b,yf-.3,.13,base=True,head=None)
        x=X[3]-.95;[m.beam([x+s*.28,b,.9],[x+s*.28,yf-.1,-1.0],.05,.10,PW) for s in(1,-1)];[m.box(x-.30,b+(yf-.1-b)*k/8-.02,.9-1.9*k/8-.09,x+.30,b+(yf-.1-b)*k/8+.02,.9-1.9*k/8+.09,PW,.004,.6,ax=0) for k in range(1,8)];m.solid(x-.35,-1.0,x+.35,1.0,b-1,b+1.6)
        goods(m,X,b,-zf)
    return m
def st_end(lod,d=4.8,b=.36,yc=.36+2.62+1.95,seed=1784): # its gable end
    m=Mesh(seed,lod);rg=m.rg;pf=d/2+.42;m.push(0,0,0,PI/2);m.box(-pf,-1.6,0,pf,b,.45,(GRAN,GR),0 if lod else .01,.9 if not lod else 3,ax=0)
    [(column(m,s*d/2,0,b,yc,.15,base=not lod,head=1),m.solid(s*d/2-.15,-.15,s*d/2+.15,.15,-1,yc)) for s in(1,-1)]
    ym=b+2.2;hwabang(m,-d/2+.12,d/2-.12,b,ym,.02,rg) if not lod else m.box(-d/2+.12,b,-.1,d/2-.12,ym,.12,(GRAN,'#aca294'),0,.8,ax=0);m.box(-d/2,ym,-.11,d/2,ym+.30,.13,(BEAM,'#c8b08e'),.01 if not lod else 0,.9,ax=0);m.box(-d/2+.12,ym+.30,-.06,d/2-.12,yc-.30,.06,(LIME,'#e6ddc8'),.003 if not lod else 0,.8);m.box(-d/2,yc-.32,-.11,d/2,yc,.11,(BEAM,'#c8b08e'),.01 if not lod else 0,.9,ax=0);m.box(-.08,ym+.3,-.08,.08,yc-.3,.08,(BEAM,'#c8b08e'),0,.9);m.solid(-d/2,-.2,d/2,.2,-1,yc);m.pop();m.floor(-.4,-pf,.45,pf,b)
    e=.62;yax=yc+.28;m.push(e/2,0,0);r=palace_gable(m,e,d,yax,.70,0,(0,1),slope=.58,p=.31);m.pop()
    z=np.linspace(-d/2,d/2,11);B=d/2+.70;top=r.S(np.full(11,0.),z,np.abs(z)/B)[:,1]-.20;m.push(.02,0,0,PI/2);m.poly([(-d/2,yc-.02),(d/2,yc-.02)]+[(a,max(yc+.02,q)) for a,q in zip(z[::-1],top[::-1])],.12,(LIME,'#e9e0cc'),0);m.pop()
    for s in(1,-1):m.tube([[-.1,yax,s*d/2],[e-.08,yax,s*d/2]],.11,(PAINT,GRN),10)
    return m
def g_cloth(m,X,b,z): # bolts, paper, chests: what the camp's fields and duties brought in
    for q in(.35,.95,1.55):m.box(X[0]+.3,b+q,z+.25,X[1]-.1,b+q+.04,z+.85,PW,.005,.6,ax=0)
    [m.box(x-.03,b,z+.25,x+.03,b+1.95,z+.85,PW,.005,.6) for x in(X[0]+.3,X[1]-.12)]
    for j,q in enumerate((.39,.99,1.59)):[m.tube([[X[0]+.52+i*.25,b+q+.09,z+.30],[X[0]+.52+i*.25,b+q+.09,z+.82]],.085,(CLOTH,['#e6dfca','#d8cca8','#5a7a90','#e8e2d0','#8a4a3a','#cfc4a0','#e6dfca'][(i+j)%7]),12) for i in range(7)]
    for i in range(3):Go.chest(m,X[1]+.5+i*.72,z+.5,0,b,.66,.40,.44);Go.chest(m,X[1]+.55+i*.72,z+.5,.04,b+.42,.60,.34,.40) if i<2 else None
    sacks(m,X[0]+.65,-.1,b,2,2,3);files(m,X[2]+.2,X[3]-.4,z+.4,b,3) if 1 else None
def g_arms(m,X,b,z): # spears, bows, boxes of arrows, shields
    for i in range(14):m.tube([[X[0]+.35+.14*i,b,z+.62],[X[0]+.35+.14*i,b+2.1,z+.20]],.016,(FINE,'#8a5a34'),6);m.lathe([(.016,0),(.03,.05),(0,.22)],(BRONZE,'#a8aaa6'),6,X[0]+.35+.14*i,b+2.08,z+.205)
    m.box(X[0]+.2,b+1.62,z+.24,X[1]-.05,b+1.68,z+.30,PW,.004,.8,ax=0)
    [Go.chest(m,X[1]+.5+i*.74,z+.5,0,b+.42*k,.68,.40,.44) for i in range(3) for k in range(2)]
    for i in range(4): # round shields
        m.push(X[2]+.45+i*.28,b+.46,z+.42+.03*i,.0,-1.35);m.lathe([(0,.10),(.12,.095),(.30,.05),(.44,.0),(.45,-.02),(.43,-.02),(.28,.03),(0,.07)],(FINE,'#7a2a20' if i%2 else '#2c3c4c'),24);m.pop()
    for i in range(5):Sg.bow(m,X[0]+.45+i*.32,b+1.35,z+.15) if 0 else None
    sacks(m,X[0]+.65,.2,b,1,2,1);[m.lathe([(0,0),(.20,0),(.24,.30),(.20,.58),(0,.58)],(PLANK,'#7a5a3a'),16,X[0]+1.5+.5*i,b,.4) for i in range(2)]
def rice(lod): # rice store of the camp: walls of stone and brick up to the eaves, the bales piled to the beams
    def g(m,X,Z,b):
        sacks(m,X[0]+.6,Z[0]+.6,b,2,3,5);sacks(m,X[2]+.55,Z[0]+.6,b,2,3,5);sacks(m,X[1]+.7,Z[0]+.6,b,2,2,4);m.box(X[1]+.5,b,.6,X[1]+1.7,b+.02,1.7,(MAT,'#c4ae72'),.004,.6);[(m.box(x-.16,b+.02,1.0-.16,x+.16,b+.28,1.0+.16,(FINE,'#a07a50'),.006,.4)) for x in(X[1]+.8,)]
        m.lathe([(.30,0),(.20,.10),(0,.17)],(CLOTH,'#e8e0cc'),18,X[1]+1.35,b+.02,1.15)
    return rng(lod,1785,lambda s,i:(OP if i==1 else V_) if s=='F' else V_,g,back=(0,1,2),steps=((1,1.5),))
def hwacha(m,x,z,y,a=0): # fire cart: a box of gun barrels, five rows deep, on two high wheels
    w=(PLANK,'#7a5636');m.push(x,y,z,a)
    for s in(1,-1):
        m.push(s*.62,.52,0,0,0,PI/2);m.lathe([(.44,-.035),(.52,-.035),(.52,.035),(.44,.035),(.44,-.035)],w,28);m.lathe([(.52,-.03),(.53,-.03),(.53,.03),(.52,.03)],IR_,28);m.lathe([(0,-.12),(.085,-.12),(.085,.12),(0,.12)],(PLANK,'#5a3a24'),14);[(m.push(0,0,0,t),m.box(.07,-.022,-.024,.46,.022,.024,w,.004),m.pop()) for t in np.arange(10)*PI/5];m.pop()
        m.beam([s*.36,.60,.65],[s*.36,.52,-1.75],.07,.09,w);m.box(s*.36-.03,.62,-.45,s*.36+.03,1.45,-.38,w,.005);m.box(s*.36-.03,.62,.42,s*.36+.03,1.45,.49,w,.005)
    m.tube([[-.68,.52,0],[.68,.52,0]],.04,w,8);m.box(-.34,.54,-1.74,.34,.60,-1.66,w,.005,.6,ax=0)
    m.box(-.42,.66,-.40,.42,1.42,.44,(PLANK,'#6a2a1c'),.012,.6);m.box(-.47,1.42,-.45,.47,1.48,.50,w,.01)
    if not m.lod:pr=proto(lambda q:q.lathe([(.020,0),(.034,0),(.036,.02),(.036,.10),(.030,.11),(.030,.0)],(BRONZE,'#6a6448'),12),'hwach');O=[(-.36+i*.08,.74+j*.145,.44) for j in range(5) for i in range(10)];R=np.array([[1,0,0],[0,0,-1],[0,1,0]]);m.scatter(pr,[R]*len(O),O,.05)
    m.solid(-.7,-1.7,.7,.6,-.2,1.5);m.pop()
def firec(lod):
    def g(m,X,Z,b):
        [hwacha(m,(X[i]+X[i+1])/2,.35,b,0) for i in(0,1)];cann(m,(X[2]+X[3])/2+.1,.3,b)
        for i in(0,1):m.box(X[i]+.2,b,Z[0]+.16,X[i]+.95,b+.32,Z[0]+.5,PW,.012,.4)
        [m.lathe([(0,0),(.17,0),(.20,.20),(.17,.40),(0,.40)],(PLANK,'#7a5a3a'),18,X[2]+.45+.42*k,b,Z[0]+.32) for k in range(2)]
    return rng(lod,1786,lambda s,i:None if s=='F' else V_,g,back=(1,),steps=((0,1.8),(1,1.8),(2,1.8)))
def openst(lod): # open-fronted store: kettles, tents, banners rolled round their poles, shovels
    def g(m,X,Z,b):
        for i in range(3):m.push(X[0]+.65+i*.62,b,Z[0]+.65+(i%2)*.5);m.lathe([(0,.05),(.16,.06),(.27,.16),(.31,.30),(.34,.31),(.34,.335),(.30,.335),(.26,.20),(0,.10)],IR_,26);m.pop();m.solid(X[0]+.35+i*.62,Z[0]+.35+(i%2)*.5,X[0]+.95+i*.62,Z[0]+.95+(i%2)*.5,b-1,b+.35)
        for i in range(9):h=2.05+.1*(i%3);x=X[1]+.3+i*.21;m.tube([[x,b,Z[0]+.55],[x,b+h,Z[0]+.18]],.018,(FINE,'#7a2a1c'),7);m.tube([[x,b+h-1.1,Z[0]+.42],[x,b+h-.2,Z[0]+.25]],[.05,.055],(CLOTH,['#9a2c22','#2c4a6a','#c8a23a','#e8e0cc','#1e1c1a'][i%5]),10)
        m.box(X[1]+.2,b+1.62,Z[0]+.16,X[2]-.1,b+1.68,Z[0]+.22,PW,.004,.8,ax=0)
        for k in range(3):[m.box(X[2]+.2+j*.95,b+.24*k,Z[0]+.25,X[2]+1.05+j*.95,b+.22+.24*k,Z[0]+.95,(CLOTH,['#d8cda8','#cabf98','#e0d6b4'][(j+k)%3]),.05,.4) for j in range(2)]
        [m.beam([X[1]+.5+.12*i,b+.05,.9],[X[1]+.6+.12*i,b+.05,-.3],.05,.05,PW) for i in range(7)]
    return rng(lod,1787,lambda s,i:None if s=='F' else V_,g,back=(0,2),steps=((1,1.6),))
def naedae(lod): # inner great hall: seven bays with a narrow gallery round them, on a terrace half a man high; the general's seat, his officers along both sides
    X=np.r_[-9.8,-8.5+np.arange(8)*17./7,9.8];Z=np.array([-4.0,-2.75,2.35,4.0]);w=len(X)-1;t=1.45;b=1.92
    f=lambda s,i:None if s=='F' else (D_ if i==w//2 else W_ if i in(1,2,6,7) else V_ if i in(0,w-1) else D_) if s=='B' else None if i==(0 if s=='R' else 2) else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;z=Z[0];Na.pscreen(m,0,z+.55,y,['ink%d'%(i%4) for i in range(8)],.50,1.8);Na.seat(m,0,z+1.5,y,0,'#2f5a46','#c8a04a',1.8,.95);sdesk(m,0,z+2.5,y,PI);[Na.candle(m,s*1.5,z+1.5,y,1.2) for s in(1,-1)]
        for s in(1,-1):
            for j in range(3):q=s*(1.5+j*1.35);mats(m,[(q,.2+.0*j)],y);
            sdesk(m,s*3.0,-1.0,y,-s*PI/2);[Gb.rack(m,s*3.4,z+.45,y,0,6)];armr(m,s*2.35,z+.55,y,-s*.2,'#9a2c22' if s>0 else '#26405e','#26405e' if s>0 else '#9a2c22')
            q=s*7.2;Na.seat(m,q,-1.7,k,0,'#3a5a78','#c8a04a',1.4,.8,False);sdesk(m,q,-.8,k,PI);bookrack(m,q+s*.9,z+1.65,k,-s*PI/2,1.5,1.6) if 0 else None;frack(m,q-s*.1,z+1.62,k,2.2,1.8,6);mats(m,[(q,.4),(q-s*1.0,1.1)],k);Hs.lampstand(m,q+s*.95,-1.7,k);Hs.quilt(m,q-s*1.7,k,-1.9,0,['#7a8aa0','#c8b890'],w=.8)
        J.drum(m,3.9,1.2,y,.5,'#8a2a20',PI/2);jng(m,-3.9,1.3,y,.24,PI/2);laid(m,1.1,-.5,y,'map',1.0,.82,.05,'#4a4a5a') if not lod else None
    a,c=X[3],X[6];m=pav(lod,1788,X,Z,t,b,3.05,.18,f,'hip',ov=1.45,hr=3.0,lift=.42,figs=0,big=.95,out=1.35,ceil=False,furn=g,cl=[(x,Z[2]) for x in X[1:-1]]+[(x,Z[1]) for x in X[1:-1]],
     rooms=((X[1],a,Z[1],Z[2]),(c,X[-2],Z[1],Z[2])),inner=(('z',Z[2],X[1],X[2],0),('z',Z[2],X[2],a,1),('z',Z[2],c,X[7],1),('z',Z[2],X[7],X[-2],0),('x',a,Z[1],Z[2],1),('x',c,Z[1],Z[2],1),('x',X[1],Z[1],Z[2],0),('x',X[-2],Z[1],Z[2],0),('z',Z[1],X[1],X[2],0),('z',Z[1],X[2],a,0),('z',Z[1],c,X[7],0),('z',Z[1],X[7],X[-2],0)),
     boards=[(X[0]+.08,Z[2]+.06,X[-1]-.08,Z[3]-.08),(a+.06,Z[0]+.08,c-.06,Z[2]-.02),(X[0]+.08,Z[0]+.08,a-.06,Z[1]-.06),(c+.06,Z[0]+.08,X[-1]-.08,Z[1]-.06),(X[0]+.08,Z[1]+.02,X[1]-.06,Z[2]-.02),(X[-2]+.06,Z[1]+.02,X[-1]-.08,Z[2]-.02)],steps=(('F',0,3.2),('F',-6.6,1.7),('F',6.6,1.7),('B',0,1.6)))
    if not lod:
        for x in X[3:7]:beamz(m,Z[1]+.1,Z[2]-.1,b+2.9,x,.40,.28,'beam')
        for i in(1,2,6,7):m.box(X[i]+.12,b+2.45,Z[2]-.08,X[i+1]-.12,b+3.4,Z[2]+.08,(LIME,'#e9e0cc'),.004,.9)
    return m
def oedae(lod): # outer great hall: three bays with a gallery all round, its floor on stone posts as high as a man
    X=np.array([-5.2,-3.9,-1.3,1.3,3.9,5.2]);Z=np.array([-3.9,-2.6,2.6,3.9]);b=1.85
    def g(m,X,Z,b):
        y=b+.006;Na.pscreen(m,0,Z[1]+.4,y,['ink%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,Z[1]+1.3,y,0,'#2a4a6a','#c8a04a',1.6,.85);table(m,0,-.3,y,1.1,.5,.32,'#6a3420');mats(m,[(s*(1.6),z) for s in(1,-1) for z in(-1.0,.2,1.4)],y);J.drum(m,3.2,-1.8,y,.42,'#8a2a20',PI/2+.5);[Gb.rack(m,s*2.7,Z[1]+.35,y,0,5) for s in(-1,)]
    m=pav(lod,1789,X,Z,.30,b,2.85,.165,lambda s,i:None if s=='B' and i==2 else 'rail','hip',ov=1.4,hr=2.8,lift=.42,figs=0,big=.9,out=.9,boards=[(X[0]+.08,Z[0]+.08,X[-1]-.08,Z[-1]-.08)],ceil=False,furn=g,wet=lambda x,z:True,cl=[(x,z) for x in(X[1],X[4]) for z in(Z[1],Z[2])],steps=())
    if not lod:[beamz(m,Z[1]+.1,Z[2]-.1,b+2.7,x,.36,.26,'beam') for x in(X[1],X[4])]
    n=9;R=(b-.3)/n;zb=Z[0]-.05
    for i in range(n):y=b-(i+0)*R;m.box(-.95,-.3 if i>5 else .28,zb-(i+1)*.30,.95,y-R*.0,zb-i*.30,(GRAN,GR),.015 if not lod else 0,.8,ax=0);m.floor(-.95,zb-(i+1)*.30,.95,zb-i*.30+.12,y)
    return m
def hal(lod,seed,nx,w,rl,rr,furn,d=(-2.4,1.5,2.7),t=.48,b=.92,**k): # office hall: rl rooms to the left, rr to the right, the rest open
    X=bay(nx,w,1.10 if nx%2 else 1);Z=np.array(d);a,c=X[rl],X[nx-rr];f=lambda s,i:None if s=='F' else (W_ if i<rl or i>=nx-rr else D_) if s=='B' else None if i==(0 if s=='R' else 1) else V_
    inn=[('z',Z[1],X[i],X[i+1],1 if i in(rl-1,nx-rr) else 0) for i in range(nx) if i<rl or i>=nx-rr]+([('x',a,Z[0],Z[1],1)] if rl else [])+([('x',c,Z[0],Z[1],1)] if rr else [])
    rooms=([(X[0],a,Z[0],Z[1])] if rl else [])+([(c,X[-1],Z[0],Z[1])] if rr else [])
    n=nx-rl-rr;i=rl+n//2-(1 if n%2==0 and rl>=rr else 0);sx=(X[i]+X[i+1])/2 # the steps lead between two columns
    m=pav(lod,seed,X,Z,t,b,2.75,.155,f,k.get('roof','gab'),ov=k.get('ov',.95),boards=[((X[0]+.08) if not rl else a+.06,Z[0]+.08,(X[-1]-.08) if not rr else c-.06,Z[1]-.02),(X[0]+.08,Z[1]+.06,X[-1]-.08,Z[2]-.08)],ceil=False,furn=furn,cl=[(x,Z[1]) for x in X[1:-1]],rooms=tuple(rooms),inner=tuple(inn),steps=(('F',sx,min(2.4,c-a-.3)),),**{q:v for q,v in k.items() if q not in('roof','ov')})
    if not lod:[m.box(X[i]+.12,b+2.35,Z[1]-.08,X[i+1]-.12,b+3.10,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in range(nx) if i<rl or i>=nx-rr]
    return m
def dangs(lod): # room of the officers on duty: a hall of five bays, two rooms on each side of the floor
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.4,y,['ink%d'%(i%4) for i in range(6)],.42,1.5);Na.seat(m,0,Z[0]+1.2,y,0,'#2a4a6a','#c8a04a',1.5,.8);sdesk(m,0,-.3,y,PI)
        for s in(1,-1):
            q=s*(X[4]+X[5])/2;sdesk(m,q,-.7,k);mats(m,[(q,.3)],k);bookrack(m,q,Z[0]+.34,k,0,1.7,1.6);q=s*(X[3]+X[4])/2;sdesk(m,q,-.6,k,PI if s>0 else 0);mats(m,[(q,-1.4),(q,.5)],k);Hs.lampstand(m,q-s*.8,-1.6,k);Hs.quilt(m,q+s*.7,k,-2.0,0,['#7a8aa0','#c8b890'],w=.8)
    return hal(lod,1790,5,13.2,2,2,g)
def smallh(lod): # hall of three bays: a heated room, an open floor
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;q=(X[0]+X[1])/2;sdesk(m,q,-.6,k);mats(m,[(q,.2)],k);bookrack(m,q,Z[0]+.34,k,0,1.7,1.6);Hs.lampstand(m,q+.9,-1.5,k);mats(m,[(.2,-1.2),(1.6,-1.2),(3.0,-1.0),(1.0,.4)],y);baduk(m,2.3,.2,y,PI/2);[Sg.bow(m,X[2]+.35+i*.3,b+1.5,Z[0]+.16) for i in range(3)] if 0 else None
    return hal(lod,1791,3,8.2,1,0,g)
def hexp(lod): # six-sided pavilion of straw standing in the north pond
    m=Mesh(1792,lod);R=1.75;b=.72;yc=b+2.05;P=[(R*math.sin(PI/6+k*PI/3),R*math.cos(PI/6+k*PI/3)) for k in range(6)]
    for x,z in P:m.lathe([(0,b-.1),(.15,b-.1),(.17,b-.16),(.19,-.2),(.22,-1.7)],(GRAN,'#dcd4c8'),8,x,0,z);m.tube([[x,b-.1,z],[x,yc,z]],.075,(FINE,'#9a7a54'),10 if not lod else 6);m.solid(x-.1,z-.1,x+.1,z+.1,-1,yc)
    Hu.hexfloor(m,R+.12,b)
    for k in range(6):
        m.push(0,0,0,k*PI/3);c=R*math.cos(PI/6);m.box(-R/2,b-.16,c-.05,R/2,b-.03,c+.07,(BEAM,'#a88a68'),.008,.8,ax=0);m.box(-R/2,yc-.12,c-.05,R/2,yc+.03,c+.05,(BEAM,'#a88a68'),.008,.8,ax=0)
        if k:
            for h in(.16,.44):m.tube([[-R/2,b+h,c],[R/2,b+h,c]],.026,(FINE,'#9a7a54'),7)
            [m.tube([[q,b,c],[q,b+.44,c]],.018,(FINE,'#9a7a54'),6) for q in(-.45,0,.45)];m.solid(-R/2,c-.05,R/2,c+.05,b-1,b+.5)
        m.pop()
    Nd.thatch(m,2.7,2.7,yc+.02,1.25,.62,None,'#b89a58');mats(m,[(-.5,-.4),(.6,.1)],b+.006);m.push(0,b+.006,-.1);table(m,0,.6,0,.6,.4,.24,'#6a3420');m.pop()
    [m.box(-.42,b-.12-.06*i,R*.866+.05+i*.62,.42,b-.06-.06*i,R*.866+.64+i*.62,(PLANK,'#a07c54'),.006 if not lod else 0,.6,ax=0) for i in range(6)];[m.floor(-.42,R*.866-.1+i*.62,.42,R*.866+.70+i*.62,b-.06-.06*i) for i in range(6)];[m.tube([[s*.34,-1.6,R*.866+2.0],[s*.34,b-.2,R*.866+2.0]],.05,(FINE,'#8a6a48'),7) for s in(1,-1)]
    return m
def gkt(lod): # stone-kept terrace round the old ginkgo, with a second step before it. The tree stands at the middle of the upper step
    m=Mesh(1793,lod);rg=m.rg;W=7.4;tier(m,-6.6,6.6,-3.7,3.7,.85,0,rg);tier(m,-W,W,3.7,8.3,.40,0,rg,skip='b')
    m.quad([-6.3,.83,3.4],[6.3,.83,3.4],[6.3,.83,-3.4],[-6.3,.83,-3.4],(EARTH2,'#8f8468'),seg=1 if not lod else 4);m.quad([-W+.3,.38,8.0],[W-.3,.38,8.0],[W-.3,.38,3.7],[-W+.3,.38,3.7],(EARTH2,'#a2967a'),seg=1 if not lod else 4)
    m.push(0,0,8.3);stairs(m,2.0,.40,0,rg,n=2,cheek=False);m.pop();m.push(0,.4,3.7);stairs(m,1.6,.45,0,rg,n=3,cheek=False);m.pop()
    m.floor(-6.6,-3.7,6.6,3.7,.85);m.floor(-W,3.7,W,8.3,.40)
    if not lod:Hu.sod(m,-6,-3.2,6,3.2,.84,260)
    m.solid(-.7,-.7,.7,.7,-1,4);return m
sam=lambda l:J.gt(l,1794,8.2,2.8,.28,2.95,(1,),key=1.25,r=.16)
# ---- Eouigung, the house of King Hyojong as a prince, after the painting of 1792
def goose(m,x,z,y,a=0): # wooden goose of the wedding rite, wrapped in red cloth
    m.push(x,y,z,a);t=np.linspace(0,1,9);m.tube(np.c_[0*t,.10+.02*np.sin(t*PI),-.20+.40*t],.085*np.sin(np.clip(t*PI,.35,PI-.5))**.6,(FINE,'#8a6a48'),14);m.tube([[0,.13,.13],[0,.22,.19],[0,.31,.19],[0,.335,.23]],[.042,.034,.032,.034],(FINE,'#4a3a2c'),10);m.tube([[0,.335,.23],[0,.325,.30]],[.018,.008],(FINE,'#2a2018'),7);m.box(-.10,.04,-.12,.10,.16,.06,(CLOTH,'#a8282a'),.04,.3);m.pop()
def joyang(lod): # Joyangnu: rooms with plank doors below, an open floor under latticed doors above
    return Gh.tow(lod,1800,[-3.3,0,3.3],[-2.7,0,2.7],None,.40,lambda s,i:dict(style='plank',open_=int(i==0)) if s=='F' else W_ if s=='B' else V_,hc=2.55,b=3.0,figs=0)
def jb(lod):m=Mesh(1804,lod);board_(m,'s:朝陽樓',.36,5.36,3.12,.16);return m # its name board
def wedh(lod): # inner hall made ready for a royal bride: the table with the geese and tied candles, the peony screen, her room with its chests
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['peo%d'%(i%4) for i in range(8)],.48,1.7)
        m.box(-1.9,y,Z[0]+.8,1.9,y+.012,1.35,(MAT,'#d6c48a'),.003,.7);table(m,0,-.55,y+.012,1.7,.75,.72,'#7a1c18');h=y+.732;m.box(-.86,h,-.93,.86,h+.004,-.17,(CLOTH,'#a8282a'),.002,.5);[goose(m,s*.28,-.5,h+.004,s*PI/2) for s in(1,-1)];[Na.candle(m,s*.72,-.7,h,.55) for s in(1,-1)]
        for s,c in((1,'#a8282a'),(-1,'#2c4a7a')):m.lathe([(.045,0),(.075,.05),(.05,.16),(.022,.20),(.028,.26)],(GLAZE,'#e8e6dc'),16,s*.60,h+.004,-.32);[m.tube([[s*.60,h+.24,-.32],[s*.60+.12*math.cos(q),h+.46+.05*math.sin(q*3),-.32+.12*math.sin(q)]],.006,(FINE,'#4a6a34'),4) for q in np.arange(5)*1.25] if not lod else None
        for s in(1,-1):Na.seat(m,s*1.45,-.5,y+.012,-s*PI/2,'#a8282a' if s>0 else '#2c4a7a','#d8b04a',.95,.8,False)
        c=(X[0]+X[1])/2;Na.seat(m,c,-1.5,k,0,'#a8343c','#d8b04a',1.4,.8);h=Hs.cabinet(m,c-.75,Z[0]+.30,0,.85,.42,2,y=k,c='#8a2a1c',metal='#d8b060',h=.62);Hs.cabinet(m,c+.35,Z[0]+.30,0,.85,.42,2,y=k,c='#8a2a1c',metal='#d8b060',h=.62);Hs.lampstand(m,c+1.0,-1.0,k);mats(m,[(c,.2)],k)
        c=(X[1]+X[2])/2;Hs.quilt(m,c+.5,k,Z[0]+.45,0,['#a8343c','#3c5c88','#d8b85a','#4f7a54'],w=.95);chest_(m,c-.6,Z[0]+.55,k,'#8a2418');chest_(m,c-.6,.35,k,'#1e2c4a',.5,.42);mats(m,[(c+.4,.2)],k)
        c=(X[4]+X[5])/2;zelkova(m,c+.5,Z[0]+.36,k,0,1.4,1.1);sdesk(m,c-.3,-.4,k);mats(m,[(c-.3,.5),(c+.7,.2)],k)
    return hal(lod,1801,5,13.6,2,1,g,d=(-2.9,1.6,2.9),t=.62,b=1.07,roof='gab',ov=1.1)
def gearh(lod): # store of the wedding rites: the bride's sedan chair, red boxes tied with cord, parasols, lanterns
    def g(m,X,Z,b):
        Bk.gama(m,X[1]+1.25,-.2,b+.006,0,'#8a2420');[chest_(m,X[0]+.65+i*.85,Z[0]+.6,b+.006,['#8a2418','#8a2418'][i%2],.62,.5) for i in range(2)];[chest_(m,X[0]+.7+i*.8,Z[0]+1.55,b+.006,'#1e2c4a' if i else '#8a2418',.52,.42) for i in range(2)]
        for i,c in enumerate(('#a8282a','#2c4a7a','#c8a23a','#a8282a')):x=X[2]+.6+i*.55;m.tube([[x,b,Z[0]+.7],[x,b+2.3,Z[0]+.35]],.02,RL,8);m.lathe([(.05,-.95),(.075,-.85),(.085,-.05),(.03,.0),(0,.04)],(CLOTH,c),12,x,b+2.25,Z[0]+.36)
        m.tube([[X[2]+.2,b+2.1,.5],[X[4]-.3,b+2.1,.5]],.018,PW,6)
        for i in range(5):x=X[2]+.6+i*.85;m.lathe([(.05,0),(.15,.05),(.18,.24),(.15,.42),(.05,.47)],(CLOTH,'#b8322c' if i%2 else '#2c5a8a'),14,x,b+1.56,.5);m.tube([[x,b+2.03,.5],[x,b+2.1,.5]],.005,IR_,4)
        table(m,X[3]+1.2,.2 if 0 else -.6,b,1.6,.6,.7,'#7a1c18');[goose(m,X[3]+.8+i*.45,-.6,b+.7,.3) for i in range(2)]
    X=bay(4,10.4,1.);f=lambda s,i:(PO if i in(1,2) else PL) if s=='F' else V_
    return pav(lod,1802,X,[-2.4,2.4],.42,.44,2.7,.15,f,'gab',.8,1.0,boards=[],steps=(('F',0,3.0),),ceil=False,furn=g)
def gyeh(lod): # raised hall at the south of the front yard: stores with plank doors below, a floor with latticed doors above
    return Gh.tow(lod,1803,[-3.6,-1.2,1.2,3.6],[-2.6,0,2.6],None,.4,lambda s,i:dict(style='plank') if s in 'FB' else V_,hc=2.55,b=2.05,figs=0)
KIND.update(lou=lambda l:st_range(l,1780,g_cloth,1),lob=lambda l:st_range(l,1781,g_arms,1),loc=lambda l:st_range(l,1782,lambda *a:None,-1),lof=st_end,mig=rice,hwa=firec,opn=openst,nih=naedae,oeh=oedae,dsc=dangs,smh=smallh,hxp=hexp,gkt=gkt,sam=sam,by=lambda l:nb3(l,'s:壯勇營'),
 pn1=lambda l:Hu.pond(l,1795,Hu.rect(15.,13.),lot=70),pn2=lambda l:Hu.pond(l,1796,Hu.rect(46.,36.),yw=-.70,lot=620,cop=.6,top=.08),pn3=lambda l:Hu.pond(l,1797,Hu.rect(6.8,4.8),lot=16),jrs=lambda l:Mg.jars(l,12,4.6,298),prv=Mg.priv,
 jyr=joyang,jb=jb,wed=wedh,uhg=gearh,gyh=gyeh)
RAW|={'gkt','pn1','pn2','pn3','jrs','prv','hxp'};DULL|={'by','jb'};SLIM|={'lou','lob','loc','lof','mig','hwa','opn'}
KEEP=Gw.KEEP+J.KEEP+('coal','hwach')
def build(kind='mh',lod=0):
    if kind in SHR:
        m=(ik2(KIND[kind]) if kind in IK else KIND[kind])(lod);J.plain(m)
        for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
        for i,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn in KEEP:continue
            p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_z',(p,n,u,c,t),M,o,cc)
        return m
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
