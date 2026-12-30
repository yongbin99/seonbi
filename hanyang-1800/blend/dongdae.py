# Heunginjimun with its curved outer wall, the two water gates, a bastion, and the market at Ihyeon, as in early summer 1800. build(kind, lod). Front of every model is +z; at the walls +z is outside the city.
from namdae import *
import namdae as Nd
# ---- the gate. Outline of base and outer wall after the survey of the standing gate; the building of 1800 stood lower, on the ground before it was raised in 1869
EH,EW,ED=6.6,15.0,6.4
def sign2(m,y,z,h=2.3): # the board: two columns read from the right
    c=h/2-.09;m.push(0,y,z,0,.20);m.box(-h/2-.10,-h/2-.10,-.09,h/2+.10,h/2+.10,-.012,(PAINT,'#5a2418'),.012);m.box(-h/2,-h/2,-.012,h/2,h/2,-.004,(GLAZE,'#161414'),0,1)
    for ch,x,q in(('興',1,1),('仁',1,-1),('之',-1,1),('門',-1,-1)):a,b=x*c/2-c*.48,q*c/2-c*.48;w=c*.96;art(m,[a,b,0],[a+w,b,0],[a+w,b+w,0],[a,b+w,0],'h:'+ch,seg=9)
    for e in((-h/2-.12,h/2,-.04,h/2+.12,h/2+.10,.045),(-h/2-.12,-h/2-.10,-.04,h/2+.12,-h/2,.045),(-h/2-.12,-h/2,-.04,-h/2,h/2,.045),(h/2,-h/2,-.04,h/2+.12,h/2,.045)):m.box(*e,(PAINT,RED),.01)
    m.pop()
def crs_(m,x0,x1,y0,y1,z,rg,s): # string course, whole
    x=x0
    while x<x1-.05:e=min(x1,x+rg.uniform(1.,1.9));e=x1 if x1-e<.5 else e;a,b=sorted((z,z-s*.62));m.box(x+.006,y0,a,e-.006,y1+rg.normal(0,.006),b,(GRAN,lin(ST)*rg.uniform(.8,1.05)),.03,1.,ax=0);x=e
near_face=face
def face(m,x0,x1,H,z,A,rg,hc=.56,bat=.035,ybot=-1.6): # from a distance: flat blocks with dark joints behind them, round-headed openings
    if not m.lod:return near_face(m,x0,x1,H,z,A,rg,hc=hc,bat=bat,ybot=ybot)
    n=int(round(H/hc));hc=H/n;S=(GRAN,'#5e5850');q=lambda a,b,c,d:m.quad(a,b,c,d,S,seg=4);X=sorted([x0]+[v for a in A for v in(a[0]-a[1]/2,a[0]+a[1]/2)]+[x1])
    for i in range(0,len(X),2):q([X[i],ybot,z-.02],[X[i+1],ybot,z-.02],[X[i+1],H,z-.02],[X[i],H,z-.02])
    for a in A:
        R=a[1]/2;t=np.linspace(PI,0,9);c=a[0]+np.cos(t)*R;y=a[2]-R+np.sin(t)*R
        for k in range(8):q([c[k],y[k],z-.02],[c[k+1],y[k+1],z-.02],[c[k+1],H,z-.02],[c[k],H,z-.02]);m0=(t[k]+t[k+1])/2;P=lambda r,u:[a[0]+math.cos(u)*r,a[2]-R+math.sin(u)*r,z+.03];m.quad(P(R,t[k]-.02),P(R,t[k+1]+.02),P(R+.62,t[k+1]+.02),P(R+.62,t[k]-.02),(GRAN,lin('#d6cebf')*rg.uniform(.9,1.06)),seg=4)
    for i in range(int(math.floor(ybot/hc)),n):
        y=i*hc;zz=z+bat*(n-i-1)*.5;S_=[(x0,x1)]
        for a in A:
            w=arch_w(a,max(0,y+.05))+.02 if y+.05<a[2] else 0
            if w>.05:S_=[u for p,r in S_ for u in((p,min(r,a[0]-w)),(max(p,a[0]+w),r)) if u[1]-u[0]>.06]
        for p,r in S_:
            x=p
            while x<r-.05:e=min(r,x+rg.uniform(1.,2.));e=r if r-e<.5 else e;m.quad([x+.012,y+.012,zz],[e-.012,y+.012,zz],[e-.012,y+hc-.012,zz],[x+.012,y+hc-.012,zz],(GRAN,lin(ST if rg.random()>.3 else OLD)*rg.uniform(.78,1.08)),seg=4);x=e
def fitg(m,b,X):J.drum(m,-6.9,-1.3,b,.62,'#8a2a20',-.4);Gb.rack(m,7.2,1.5,b,.0,7)
def gat(lod):
    o=Nd.board_,Nd.crs_,Nd.face;Nd.face=face;Nd.board_=lambda m,k,h,y,z,t=.2:sign2(m,y-.05,z);Nd.crs_=crs_
    try:return Nd.gat(lod,1200,EH,EW,ED,(0,4.9,5.0),5.92,20.2,8.0,'',2.3,5.5,fitg)
    finally:Nd.board_,Nd.crs_,Nd.face=o
# the curved outer wall. Centre (CX,CZ), angles from the outward direction towards +x (north). It joins the city wall south of the gate and stops short on the north side
CX,CZ,RO,RI,A0,A1=-.75,14.46,22.64,16.41,math.radians(-116),math.radians(69)
def arc(m,R,sg,y0,y1,rg,a0,a1,lo=.8,hi=1.7,dep=.7,col=None):
    a=a0
    while a<a1-1e-6:
        w=rg.uniform(lo,hi)/R;e=a1 if a1-a-w<lo*.6/R else a+w;t=(a+e)/2;h=(e-a)*R/2;m.push(CX+math.sin(t)*R,0,CZ+math.cos(t)*R,t if sg>0 else t+PI);c=lin(col or (ST if rg.random()>.3 else OLD))*rg.uniform(.74,1.1)*np.array([1,rg.uniform(.965,1.015),rg.uniform(.88,1.02)])
        m.box(-h+.005,y0+.004,-dep,h-.005,y1-.004,rg.normal(0,.010),(GRAN,c),.022,.9,ax=0,skip='z-') if not m.lod else m.quad([-h+.012,y0+.012,0],[h-.012,y0+.012,0],[h-.012,y1-.012,0],[-h+.012,y1-.012,0],(GRAN,c),seg=4);m.pop();a=e
def ring(m,Ra,Rb,y,col,a0=A0,a1=A1,flip=False,n=44): # flat part of a ring
    t=np.linspace(a0,a1,n+1);R=np.linspace(Ra,Rb,3);G=np.array([[[CX+math.sin(a)*r,y,CZ+math.cos(a)*r] for r in R] for a in t]);nn=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0]);m.grid(G,G[...,[0,2]]/1.5,col,flip=nn[1]<0)
def ong(lod):
    m=Mesh(1201,lod);rg=m.rg;H=EH;n=11;hc=H/n;P=lambda R,a:(CX+math.sin(a)*R,CZ+math.cos(a)*R);J0,J1=-22.25,-14.95 # the stretch that ties it to the city wall
    for i in range(-3,n):
        y=i*hc;q=.055*(n-i-1)*.5
        for R,sg in((RO,1),(RI,-1)):
            r=R+sg*q;a0=A0+(.0 if sg>0 else .12)
            if lod:arc(m,r,sg,y,y+hc,rg,a0,A1,1.6,2.6)
            else:arc(m,r,sg,y,y+hc,rg,a0,A1)
        m.push(*[(P((RO+RI)/2,A1)[k] if k<2 else 0) for k in(0,)],0,P((RO+RI)/2,A1)[1],A1+PI/2) # the end, looking to the gap
        L=(RO-RI)/2+q;crs(m,-L,L,y,y+hc,q,rg,None,.8,1.6,.6,ST if rg.random()>.3 else OLD,.010) if not lod else m.box(-L,y+.01,q-.5,L,y+hc-.01,q,(GRAN,lin(ST)*rg.uniform(.85,1.05)),0,3);m.pop()
        for x,sg in((J0,-1),(J1,1)): # sides of the tie
            m.push(x-(-sg)*0,0,0,sg*PI/2);z0,z1=(1.75,7.6) if sg<0 else (6.2,8.2);p0,p1=sorted((-sg*z0,-sg*z1));(crs(m,p0,p1,y,y+hc,q,rg,None,.7,1.4,.6,ST if rg.random()>.3 else OLD,.010) if not lod else m.box(p0,y+.01,q-.5,p1,y+hc-.01,q,(GRAN,lin(ST)*rg.uniform(.85,1.05)),0,3));m.pop()
    # string course and paving of the walk
    for R,sg in((RO,1),(RI,-1)):arc(m,R+sg*.09,sg,H-.16,H+.03,rg,A0,A1,1.2,2.2,.5,'#c4bcae')
    if lod:
        for y in(-1.4,H*.5):pass
        t=np.linspace(A0,A1,45)
        for R,sg in((RO-.03,1),(RI+.03,-1)):G=np.array([[[*[P(R,a)[0]],y,P(R,a)[1]] for y in(-1.6,H)] for a in t]);nn=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0]);c=math.sin(t[0])*nn[0]+math.cos(t[0])*nn[2];m.grid(G,np.stack([np.tile(t[:,None]*R,(1,2)),G[...,1]],-1)/1.5,(GRAN,'#5e5850'),flip=c*sg<0)
    ring(m,RI,RO,H-.02,(GRAN,'#8d857b'));m.quad([J0,H-.024,8.2],[J1,H-.024,8.2],[J1,H-.024,-1.6],[J0,H-.024,-1.6],(GRAN,'#8d857b'),seg=2 if not lod else 5)
    if not lod: # slabs of the walk, three rows
        for k in range(5):
            r0=RI+.5+k*1.045;a=A0
            while a<A1-.01:
                w=rg.uniform(.7,1.3)/r0;e=min(A1,a+w);t=(a+e)/2;m.push(*P(r0+.52,t)[:1],0,P(r0+.52,t)[1],t);h=(e-a)*(r0+.5)/2;m.box(-h+.008,H-.06,-.515,h-.008,H+rg.uniform(.0,.012),.515,(GRAN,lin(OLD)*rg.uniform(.72,1.0)),.012,1.2,skip='y-');m.pop();a=e
        slabs(m,J0+.1,-1.5,J1-.1,7.9,H+.016,rg,.95,OLD)
    k0=len(m.col) # brick parapets on both sides, higher outside
    for R,h in((RO-.30,1.16),(RI+.30,.95)):
        a0=A0+(.0 if R>20 else .13);c=int(round((A1-a0)*R/2.95))
        for i in range(c):t=a0+(A1-a0)*(i+.5)/c;L=2*(R+.1)*math.sin((A1-a0)/c/2);m.push(*P(R,t)[:1],0,P(R,t)[1],t);pline(m,L,H,h,rg,holes=R>20 or 0,seg=9);m.pop()
    q=P((RO+RI)/2,A1);m.push(q[0]-math.cos(A1)*.32,0,q[1]+math.sin(A1)*.32,A1+PI/2);pline(m,RO-RI-1.1,H,1.16,rg,seg=2.7);m.pop()
    for x,z0,z1,h in((J0+.3,1.9,6.6,1.16),(J1-.3,6.6,8.3,.95)):m.push(x,0,(z0+z1)/2,PI/2);pline(m,z1-z0,H,h,rg);m.pop()
    m.col=m.col[:k0] # the page lays the obstacles along the curve
    for z in np.arange(CZ-RO,CZ+RO,.5): # floor in strips
        zc=z+.25-CZ;w=math.sqrt(max(0,RO*RO-zc*zc));v=math.sqrt(max(0,RI*RI-zc*zc))
        for a,b in(((-w,-v),(v,w)) if v else ((-w,w),)):
            for s in range(1):
                X=[x for x in np.arange(a,b,.25) if A0-.02<=math.atan2(x+.12,zc)<=A1+.01]
                if X:m.floor(CX+X[0],z,CX+X[-1]+.25,z+.5,H)
    m.floor(J0+.2,-1.7,J1-.2,8.2,H+.02);return m
def batt(m,L,rg): # city battlement along x, middle at z=0, foot at y=0; lengths of about 4.2 m with three loopholes
    n=max(1,int(round(L/4.3)));l=L/n
    for i in range(n):
        o=-L/2+(i+.5)*l;a,b=-l/2+.07,l/2-.07;g=l*.262;m.push(o,0,0)
        if m.lod:m.box(a,.0,-.38,b,1.275,.38,(GRAN,'#b4aa9a'),0,2);m.box(a-.05,1.28,-.48,b+.05,1.46,.48,(GRAN,'#c4bcae'),0,2);m.pop();continue
        for s in(1,-1):
            m.push(0,0,0,0 if s>0 else PI);y=.0
            for j in range(5):
                for p,q in(((a,-g-.12),(-g+.12,-.13),(.13,g-.12),(g+.12,b)) if j==2 else ((a,b),)):p,q=(p,q) if s>0 else(-q,-p);crs(m,p,q,y,y+.25,.38,rg,None,.34,.75,.3,rg.choice([ST,OLD,'#c4b8a2']),.012)
                y+=.25
            m.pop()
        for y0,y1 in((-.05,.5),(.76,1.25)):m.box(a,y0,-.13,b,y1,.13,(EARTHW,'#a89a84'),0,1.5)
        [m.box(e-.03,0,-.372,e+.03,1.25,.372,(GRAN,'#b3a998'),0,.6) for e in(a+.02,b-.02)];x=a-.05
        while x<b-.1:e=min(b+.05,x+rg.uniform(.9,1.4));e=b+.05 if b-e<.5 else e;m.push((x+e)/2,0,0,PI/2);m.poly([(-.50,1.26),(.50,1.26),(.50,1.33),(.0,1.53),(-.50,1.33)],e-x-.012,(GRAN,lin(ST)*rg.uniform(.8,1.05)),.015);m.pop();x=e
        m.pop()
def chi(lod): # bastion of 1753: a square stage standing out from the wall. y=0 is the wall walk, z=0 the middle of the wall
    m=Mesh(1202,lod);rg=m.rg;W,Z0,Z1=4.5,1.2,9.7;bt=.066;hs=[.40,.46,.5,.5,.55,.55,.6,.6,.62,.62,.66,.66,.7,.7,.7];y=.06
    for k,h in enumerate(hs):
        o=bt*max(0,-(y-h/2));c=rg.choice([ST,OLD,'#c4b8a2','#b2a994'])
        for x,z,a,L in((0,Z1,0,W),(W,(Z0+Z1)/2,PI/2,(Z1-Z0)/2),(-W,(Z0+Z1)/2,-PI/2,(Z1-Z0)/2)):
            m.push(x,0,z,a);crs(m,-L-(o if a==0 else 0),L+(o if a==0 else 0),y-h,y,o,rg,None,.5+.04*k,.95+.06*k,.5,c,.014) if not lod else m.box(-L-(o if a==0 else 0),y-h+.01,o-.4,L+(o if a==0 else 0),y-.01,o,(GRAN,lin(c)*rg.uniform(.85,1.08)),0,2.5);m.pop()
        y-=h
    (slabs(m,-W+.2,.2,W-.2,Z1-.3,.02,rg,.9,OLD) if not lod else m.quad([-W,.02,Z1],[W,.02,Z1],[W,.02,.2],[-W,.02,.2],(GRAN,'#8d857b'),seg=3));m.floor(-W,-.4,W,Z1,.02)
    m.push(0,.02,Z1-.42);batt(m,2*W-1.46,rg);m.pop();m.solid(-W,Z1-.8,W,Z1-.04,-8,1.4)
    for s in(1,-1):m.push(s*(W-.42),.02,(Z0-.2+Z1-.10)/2,PI/2);batt(m,Z1-.10-Z0+.2,rg);m.pop();m.solid(s*(W-.42)-.38,Z0-.2,s*(W-.42)+.38,Z1,-8,1.4)
    return m
# ---- the water gates. y=0 is the bed of the stream
def water(m,xs,aw,ah,W,D,H,rg,pw,iron,nose=1.9): # xs: centres of the arches
    A=[(x,aw,ah) for x in xs];np_=len(xs)
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,[(s*x,w,h) for x,w,h in A],rg,hc=.62,bat=.05,ybot=-1.2);[vault(m,(s*x,w,h),-.02,D-.22) for x,w,h in A]
        if not m.lod:
            for x,w,h in A: # behind the ring of each arch, so that no daylight shows between its stones
                vault(m,(s*x,w+.12,h+.06),D-.3,D+.02);t=np.linspace(0,PI,17);r0,r1,y0=w/2,w/2+.8,h-w/2
                for i in range(16):(c,q),(d,e)=(math.cos(t[i]),math.sin(t[i])),(math.cos(t[i+1]),math.sin(t[i+1]));m.quad([s*x+c*r0,y0+q*r0,D-.16],[s*x+c*r1,y0+q*r1,D-.16],[s*x+d*r1,y0+e*r1,D-.16],[s*x+d*r0,y0+e*r0,D-.16],(GRAN,'#6e675d'),seg=1.)
        m.pop();m.push(0,0,0,s*PI/2);face(m,-D,D,H,W,[],rg,hc=.62,bat=.05,ybot=-1.2);m.pop()
        m.box(-W-.08,H-.16,s*(D+.08)-(.5 if s>0 else 0),W+.08,H+.03,s*(D+.08)+(.5 if s<0 else 0),(GRAN,ST),0,2,ax=0) if m.lod else crs_(m,-W-.08,W+.08,H-.16,H+.02,s*(D+.08),rg,s)
    E=[-W]+[v for x in xs for v in(x-aw/2,x+aw/2)]+[W]
    for i in range(0,len(E),2):m.solid(E[i],-D,E[i+1],D,-3,H-.05)
    (slabs(m,-W+.4,-D+.4,W-.4,D-.4,H+.005,rg,1.,OLD) if not m.lod else m.quad([-W,H,D],[W,H,D],[W,H,-D],[-W,H,-D],(GRAN,'#8d857b'),seg=4));m.floor(-W,-D,W,D,H)
    m.push(0,H,D-.42);batt(m,2*W-.1,rg);m.pop();m.solid(-W,D-.80,W,D-.04,H-1,H+1.4)
    for s in(1,-1):m.push(s*(W-.42),H,(1.3+D-.80)/2,PI/2);batt(m,D-2.1,rg);m.pop();m.solid(s*(W-.42)-.38,1.3,s*(W-.42)+.38,D,H-1,H+1.4) # back to the parapet of the wall
    # piers with pointed breasts against the current, on the city side
    ps=[(xs[i]+xs[i+1])/2 for i in range(np_-1)]
    for x in ps:
        y=-1.2;h=pw/2
        while y<nose-.05:
            e=min(nose,y+rg.uniform(.45,.62));k=.03*(nose-y);m.push(x,(y+e)/2,-D,PI,PI/2) if 0 else m.push(x,0,-D-.02);P=[(-h-k,.3),(-h-k,-.75),(0,-2.0-k),(h+k,-.75),(h+k,.3)];m.push(0,(y+e)/2,0,0,PI/2);m.poly([(a,b) for a,b in P][::-1] if 0 else P,e-y-.012,(GRAN,lin(ST)*rg.uniform(.78,1.05)),.02 if not m.lod else 0);m.pop();m.pop();y=e
        m.solid(x-h,-D-1.5,x+h,-D,-3,nose)
    # bars in the openings
    IR=(BRONZE,'#4c443e') if iron else (BEAM,'#7c6a52')
    for x in xs:
        z=.9;top=lambda q:ah-aw/2+math.sqrt(max(0,(aw/2)**2-q*q));n=int(aw/(.24 if iron else .34))
        for i in range(n):q=-aw/2+(i+.5)*aw/n;(m.tube([[x+q,-.5,z],[x+q,top(q)+.05,z]],.022,IR,6) if iron else m.box(x+q-.065,-.5,z-.065,x+q+.065,top(q)+.05,z+.065,IR,.01 if not m.lod else 0,.8,ax=1))
        for y in((.7,1.5,2.3,3.1) if iron else (.8,2.3)):w=aw/2 if y<ah-aw/2 else math.sqrt(max(0,(aw/2)**2-(y-ah+aw/2)**2));m.box(x-w-.05,y-.03 if iron else y-.09,z-.035 if iron else z-.16,x+w+.05,y+.03 if iron else y+.09,z+.035 if iron else z-.05,IR,.006 if not m.lod else 0,.9,ax=0)
        m.solid(x-aw/2,z-.12,x+aw/2,z+.12,-1,ah)
    return ps
OX=[(i-2)*5.75 for i in range(5)]
def oga(lod): # Ogansumun, five arches with iron bars; long stones laid from pier to pier on the city side, to cross the stream inside the wall
    m=Mesh(1203,lod);rg=m.rg;aw,pw=3.95,1.8;W=16.6;D=3.5;ps=water(m,OX,aw,4.05,W,D,8.0,rg,pw,True,2.62);y=3.02
    B=[-15.2]+ps+[15.2]
    for x in(-15.2,15.2): # abutments of the walk
        s=1 if x>0 else -1;m.box(min(x-s*1.2,x+s*2.2),-1.2,-D-1.9,max(x-s*1.2,x+s*2.2),2.62,-D+.1,(GRAN,'#b9b0a4'),.03 if not lod else 0,1.);m.solid(min(x-s*1.2,x+s*2.2),-D-1.9,max(x-s*1.2,x+s*2.2),-D,-3,2.6)
    for a,b in zip(B[:-1],B[1:]):
        for k in range(3):m.box(a+.01-(.9 if a==B[0] else 0),2.62,-D-1.62+k*.53,b-.01+(.9 if b==B[-1] else 0),y+rg.normal(0,.006),-D-1.62+k*.53+.515,(GRAN,lin(ST)*rg.uniform(.82,1.05)),.025 if not lod else 0,1.1,ax=0)
    m.floor(-17.2,-D-1.65,17.2,-D,y)
    return m
def iga(lod): # Igansumun, two arches with wooden bars; the wall of the banks narrows towards the pier
    m=Mesh(1204,lod);rg=m.rg;aw=3.3;W=8.2;D=3.7;xs=[-2.5,2.5];ps=water(m,xs,aw,4.0,W,D,7.7,rg,1.7,False,2.3)
    for s in(1,-1):
        for sg,L,q in((-1,7.,.03),(1,5.,.03)): # wing walls along the banks, inside and outside, opening outwards
            x0,z0=s*(2.5+aw/2-.06),sg*(D-.05);dx,dz=s*math.sin(q),sg*math.cos(q);a=math.atan2(-dz*-1 if 0 else 0,1);nx,nz=(-s*math.cos(q),sg*math.sin(q));yaw=math.atan2(nx,nz);ux=math.cos(yaw)*dx-math.sin(yaw)*dz;X0,X1=(0,L) if ux>0 else(-L,0);m.push(x0,0,z0,yaw)
            for j in range(5):
                y=-1.2+j*.66;x1=(X0+(j>3)*(L*.3)*(0 if ux>0 else 1),X1-(j>3)*(L*.3)*(1 if ux>0 else 0));crs(m,*x1,y,y+.66,0,rg,None,.7,1.4,.6,ST if rg.random()>.4 else OLD,.012) if not lod else m.box(x1[0],y+.01,-.5,x1[1],y+.65,0,(GRAN,lin(ST)*rg.uniform(.85,1.05)),0,3)
            m.box(X0,-1.2,-1.0,X1,2.08,-.4,(GRAN,'#8f877b'),0,1.5);m.pop()
    return m
def tor(lod): # stone tortoise that lay by the five arches
    m=Mesh(1205,lod);f=lambda P:(lambda Q:su(ell(P,(0,.24,-.02),(.42,.24,.56)),cap(P,(0,.22,.45),(0,.36,.74),.12,.10),ell(P,(0,.38,.80),(.11,.09,.14)),cap(Q,(-.30,.10,.34),(-.42,.05,.46),.10,.08),cap(Q,(-.30,.10,-.36),(-.42,.05,-.46),.10,.08),cap(P,(0,.12,-.5),(.05,.08,-.70),.06,.03),k=.05))(np.stack([-np.abs(P[...,0]),P[...,1],P[...,2]],-1))
    m.box(-.6,-.5,-.85,.6,.02,.85,(GRAN,'#b4ab9d'),.04 if not lod else 0,.6);sculpt(m,f,(-.58,-.02,-.82),(.58,.62,1.02),.028,(GRAN,'#bcb3a4'))
    if not lod:
        for x,z,r in((0,0,.15),(0,.27,.13),(0,-.27,.13),(.2,.14,.12),(-.2,.14,.12),(.2,-.14,.12),(-.2,-.14,.12)): # plates of the shell
            t=np.linspace(0,2*PI,7);h=lambda X,Z:.24+.24*np.sqrt(np.maximum(0,1-(X/.42)**2-((Z+.02)/.56)**2))+.003;X,Z=x+np.cos(t)*r,z+np.sin(t)*r;m.tube(np.c_[X,h(X,Z),Z],.009,(GRAN,'#9a9184'),4,cap=False)
    m.solid(-.55,-.8,.55,.95,-.5,.5);return m
# ---- vegetables and other goods of early summer
def cuc(q):q.tube([[0,0,-.12],[.006,.004,-.06],[.010,.006,0],[.006,.004,.07],[-.004,0,.13]],[.010,.021,.023,.021,.008],(GLAZE,'#ffffff'),7)
def egg(q):q.tube([[0,0,-.10],[.004,.0,-.03],[.0,.0,.05],[0,0,.10]],[.015,.027,.031,.010],(GLAZE,'#ffffff'),8);q.lathe([(.020,-.012),(.026,0),(.010,.012),(.006,.03),(0,.03)],(GLAZE,'#7fa070'),7) if 0 else q.tube([[0,0,-.13],[0,0,-.09]],[.006,.019],(CLOTH,'#9ab080'),6)
def leek(q): # bundle of spring onions
    r=np.random.default_rng(6)
    for i in range(11):x,y=r.uniform(-.045,.045),r.uniform(0,.05);q.tube([[x,y,-.02],[x*.9,y+.004,.16]],.0075,(GLAZE,'#f4f2e6'),4,cap=False);q.tube([[x*.9,y+.004,.16],[x*1.1,y+.012,.34],[x*1.6,y+.004,.52+r.uniform(-.06,.06)]],[.0075,.008,.003],(CLOTH,'#7fa254'),4,cap=False)
    q.tube([[-.06,.02,.14],[0,.065,.14],[.06,.02,.14],[0,-.004,.14],[-.06,.02,.14]],.006,(MAT,'#e0c890'),4,cap=False)
def cress(q): # bundle of water parsley
    r=np.random.default_rng(9)
    for i in range(16):
        x,y=r.uniform(-.05,.05),r.uniform(0,.05);L=.28+r.uniform(-.03,.05);q.tube([[x,y,0],[x*1.2,y+.006,L]],.004,(CLOTH,'#a8c07a'),3,cap=False);s=np.array([.03,0,0]);p=np.array([x*1.25,y+.01,L]);d=np.array([r.uniform(-.03,.03),.01,.07]);V=[p-s,p+s,p+d+s*1.2,p+d-s*1.2];q.add(np.array(V),np.tile([0,1.,0],(4,1)),np.array(V)[:,[0,2]],[[0,1,2],[0,2,3]],(CLOTH,'#6f9446'))
    q.tube([[-.06,.02,.06],[0,.065,.06],[.06,.02,.06],[0,-.004,.06],[-.06,.02,.06]],.006,(MAT,'#e0c890'),4,cap=False)
def garl(q): # plaited garlic, a string of heads
    for i in range(9):
        for s in(1,-1):q.lathe([(0,0),(.022,.008),(.027,.022),(.016,.042),(.006,.055),(0,.055)],(GLAZE,'#efe6da'),7,s*.032,-.10-i*.055,.012)
    q.tube([[0,.05,0],[0,-.30,.0],[0,-.62,0]],[.016,.024,.014],(MAT,'#d8c48c'),6)
def melon(q):q.push(0,0,0,0,PI/2);q.lathe([(0,-.085),(.035,-.078),(.056,-.03),(.058,.03),(.036,.078),(0,.085)],(GLAZE,'#ffffff'),10);q.pop();[q.push(math.cos(a)*.0555,math.sin(a)*.0555,0,0,0,a),q.box(-.004,-.006,-.06,.003,.006,.06,(GLAZE,'#fff6d8'),0,1),q.pop()] if 0 else [ (q.push(0,0,0,0,0,a),q.tube([[.056,0,-.045],[.0600,0,0],[.056,0,.045]],.004,(GLAZE,'#fff6cc'),3,cap=False),q.pop()) for a in np.arange(5)*2*PI/5]
def wmel(q):q.lathe([(0,0),(.07,.012),(.115,.06),(.128,.12),(.11,.185),(.06,.225),(0,.232)],(GLAZE,'#ffffff'),14)
PC_=lambda f,n:proto(f,n)
def pile(m,f,nm,cols,x,z,w,d,y,k,sx,sz,sy,a=0.,ja=.12): # heap in layers that get smaller upwards
    rg=m.rg;P=[];M=[];C=[]
    for j in range(k):
        ww,dd=w-j*sx*1.1,d-j*sz*1.0
        for u in np.arange(-ww/2+sx/2,ww/2-sx/2+.001,sx):
            for v in np.arange(-dd/2+sz/2,dd/2-sz/2+.001,sz):P.append((x+u+rg.normal(0,.006),y+sy*(j+.45),z+v+rg.normal(0,.01)));M.append(rotm(a+rg.normal(0,ja)));C.append(lin(rg.choice(cols))*rg.uniform(.8,1.15))
    rows_(m,proto(f,nm),P,M,C,.08)
CUC=['#7d9c48','#8fae56','#6f9040'];EGG=['#3a2144','#46284e','#30203a'];MEL=['#d9b23a','#e0be4e','#cfa634'];WML=['#33502c','#2c4628','#3d5a32']
cu=lambda m,x,z,w,d,y,k=3:pile(m,cuc,'cuc',CUC,x,z,w,d,y,k,.048,.27,.036);eg=lambda m,x,z,w,d,y,k=3:pile(m,egg,'egg',EGG,x,z,w,d,y,k,.064,.24,.05);lk=lambda m,x,z,w,d,y,k=2:pile(m,leek,'leek',['#ffffff'],x,z-.0,w,d,y,k,.125,.56,.055,0,.07);cr=lambda m,x,z,w,d,y,k=2:pile(m,cress,'cress',['#ffffff'],x,z,w,d,y,k,.125,.40,.05,0,.1);ml=lambda m,x,z,w,d,y,k=3:pile(m,melon,'melon',MEL,x,z,w,d,y,k,.125,.185,.085,0,.25)
def wm(m,x,z,nx,nz,y,k=2):pile(m,wmel,'wmel',WML,x,z,nx*.26,nz*.26,y,k,.26,.26,.17,0,3)
def fill(m,x,z,r,y,f,nm,cols,k=16,h=.10): # what lies heaped in a basket
    if m.lod:return
    rg=m.rg;P=[];M=[]
    for i in range(k):a,q=i*2.4,math.sqrt((i+.4)/k)*(r-.09);P.append((x+math.cos(a)*q,y+h*(1-(q/r)**2)+rg.uniform(-.01,.02),z+math.sin(a)*q));M.append(rotm(rg.uniform(0,6.28),rg.uniform(-.25,.25)))
    rows_(m,proto(f,nm),P,M,[lin(rg.choice(cols))*rg.uniform(.8,1.15) for _ in P],.1)
BK=((cuc,'cuc',CUC),(egg,'egg',EGG),(cress,'cress',['#ffffff']),(leek,'leek',['#ffffff']))
def garls(m,x0,x1,y,z,dx=.17):X=np.arange(x0+.08,x1-.05,dx);rows_(m,proto(garl,'garl'),[(x,y,z) for x in X],[rotm(m.rg.normal(0,.2)) for _ in X],[lin('#ffffff')]*len(X))
def f_veg(m,X,d,b): # greengrocer: what came in from the fields outside the gate before dawn
    bench(m,X[0]+.15,X[1]-.15,.30,1.2,.42,b);veg_(m,X[0]+.2,X[0]+1.2,.32,1.15,b+.42,'r',2);cu(m,X[0]+1.85,.75,.95,.84,b+.42,4);bench(m,X[1]+.15,X[2]-.15,.30,1.2,.42,b);eg(m,X[1]+.55,.75,.6,.8,b+.42,4);lk(m,X[1]+1.45,.62,1.0,.62,b+.42,3);cr(m,X[1]+2.18,.70,.4,.6,b+.42,3)
    for x0,x1 in((X[0]+.1,X[1]-.1),(X[1]+.1,X[2]-.1)):m.tube([[x0,b+1.72,.1],[x1,b+1.72,.1]],.024,LOG,7)
    garls(m,X[0]+.2,X[1]-.2,b+1.70,.1);garls(m,X[1]+.2,X[1]+1.3,b+1.70,.1,.2);[(Go.basket(m,X[0]+.5+i*.72,-.75,.31,.34,b,(CLOTH,'#5c7038')),fill(m,X[0]+.5+i*.72,-.75,.31,b+.31,*BK[i])) for i in range(3)];veg_(m,X[1]+.2,X[2]-.3,-1.15,-.2,b+.02,'c',2);wm(m,X[2]+.75,-.55,4,4,b+.02,2);ml(m,X[2]+1.75,.55,1.0,.9,b+.02,4);cu(m,X[2]+.65,.65,.9,.8,b+.02,3)
def vga(lod):return cho(lod,1221,XS,2.7,OP3('OOO'),f_veg,part=((2,1),),col='#a49064')
def smi(lod): # smithy: hearth with a box bellows, anvil on a block, tools on the wall, charcoal
    def f(m,X,d,b):
        m.box(X[0]+.35,b,-1.1,X[0]+1.65,b+.72,-.15,(EARTHW,'#8f7a62'),.05,.4);m.box(X[0]+.35,b+.72,-1.1,X[0]+.60,b+1.35,-.15,(EARTHW,'#7a6652'),.05,.4);m.lathe([(0,.70),(.26,.72),(.30,.80),(.34,.80),(.34,.70)],(STONE,'#2a2420'),16,X[0]+1.1,b,-.62);m.lathe([(.25,.745),(.13,.79),(0,.81)],(GLOW,'#ff9a4a'),12,X[0]+1.1,b,-.62,wob=.12);m.lathe([(.29,.735),(.24,.775),(.2,.76)],(STONE,'#1c1816'),12,X[0]+1.1,b,-.62,wob=.1);m.solid(X[0]+.35,-1.1,X[0]+1.65,-.15,b-1,b+.8);m.lamps.append([X[0]+1.1,b+.95,-.62,45.])
        m.box(X[0]+1.95,b+.12,-1.0,X[0]+2.45,b+.72,.35,(PLANK,'#8a6e4c'),.012,.6,ax=2);m.tube([[X[0]+2.2,b+.45,.35],[X[0]+2.2,b+.45,.85]],.025,LOG,7);m.tube([[X[0]+2.02,b+.45,.85],[X[0]+2.38,b+.45,.85]],.022,LOG,7);m.tube([[X[0]+1.95,b+.3,-.7],[X[0]+1.6,b+.5,-.66]],.045,(EARTHW,'#7a6652'),8);m.solid(X[0]+1.9,-1.,X[0]+2.45,.4,b-1,b+.8)
        x=X[1]+.75;m.lathe([(0,0),(.27,0),(.25,.48),(0,.48)],(BEAM,'#8a7252'),14,x,b,.1);m.box(x-.16,b+.48,-.0,x+.16,b+.66,.2,(BRONZE,'#6a6560'),.02,.3);m.beam([x-.05,b+.70,.1],[x+.55,b+.70,.35],.02,.02,(BRONZE,'#8a4a2a'));m.solid(x-.27,-.17,x+.27,.37,b-1,b+.66)
        m.lathe([(0,.0),(.28,.0),(.33,.38),(.31,.38),(.27,.05),(0,.05)],(PLANK,'#9a7c54'),16,X[1]+1.75,b,.55);m.lathe([(0,.30),(.305,.30)],(GLAZE,'#2c3634'),16,X[1]+1.75,b,.55);m.tube([[X[1]+.1,b+1.6,-1.12],[X[2]-.1,b+1.6,-1.12]],.025,LOG,7);tools(m,X[1]+.25,X[2]-.2,b+1.58,-1.10);sacks(m,X[2]-.5,-.75,b,1,1,2,'#3a342e');bench(m,X[1]+.2,X[2]-.2,1.0,1.4,.40,b);irons(m,X[1]+.35,X[2]-.35,1.2,b+.40)
    return cho(lod,1222,[-2.8,.0,2.8],2.9,OP3('OO'),f,part=(),col='#94835f',b=.18)
def sick(q): # sickle
    t=np.linspace(0,2.0,8);q.tube(np.c_[.13*np.sin(t),-.16-.13*(1-np.cos(t))*.9,0*t],[.004,.009,.011,.011,.010,.008,.006,.002],(BRONZE,'#ffffff'),4);q.tube([[0,.10,0],[0,-.17,0]],.014,(FINE,'#c8a070'),6)
def hoe(q):q.tube([[0,.12,0],[0,-.10,0]],.014,(FINE,'#c8a070'),6);q.tube([[0,-.10,0],[.0,-.20,.02],[.02,-.25,.06]],.006,(BRONZE,'#ffffff'),4);q.poly([(-.07,-.24),(.03,-.24),(.05,-.35),(-.02,-.39)],.010,(BRONZE,'#ffffff'),0)
def tools(m,x0,x1,y,z,dx=.19):X=np.arange(x0,x1,dx);[rows_(m,proto(f,n),[(x,y-.10,z+.04) for x in X[k::2]],[rotm(m.rg.normal(0,.1)) for _ in X[k::2]],[lin('#6a6662')]*len(X[k::2])) for k,(f,n) in enumerate(((sick,'sick'),(hoe,'hoe')))]
def irons(m,x0,x1,z,y): # blades laid out on the board
    for i,x in enumerate(np.arange(x0,x1,.24)):
        m.push(x,y,z,m.rg.normal(0,.12))
        if i%3==0:m.box(-.05,0,-.09,.05,.03,.05,IRON,.006);m.tube([[0,.02,.05],[0,.02,.09]],.02,IRON,6)
        elif i%3==1:m.box(-.03,0,-.15,.03,.012,.05,(BRONZE,'#8a8680'),.003);m.box(-.014,0,.05,.014,.018,.16,LOGD,.004)
        else:[m.tube([[-.05+k*.035,.008,-.09],[-.05+k*.035,.008,.06]],.006,IRON,4) for k in range(4)]
        m.pop()
# ---- the licensed shops: long tiled range, each length three bays, open to the street
def tr(seed,furn,sg=None):
    def g(lod):
        m=rng(lod,seed,lambda s,i:None if s=='F' else V_,furn,b=.40,hc=2.55,back=(1,),lof=True)
        if sg and not lod:m.push(0,2.36,2.32,0,.10);m.box(-.86,-.30,-.05,.86,.30,-.006,(PLANK,'#4a3828'),.01);lab(m,sg,.56);m.pop()
        return m
    return g
def f_gr(m,X,Z,b): # grain
    for i in range(3):sacks(m,X[i]+.6,Z[0]+.55,b,2 if i<2 else 1,2,4-i)
    bench(m,X[0]+.2,X[2]-.2,.9,1.85,.30,b);[(heapb(m,X[0]+.55+i*.66,1.2,.27,.24,b+.30,c,CLOTH),mal(m,X[0]+.55+i*.66,1.66,b+.30,c,.12) if i%2 else None) for i,c in enumerate(('#efe9da','#e2d6b0','#8a4a3a','#c9b078','#d8c890','#3a3230','#a8b078'))];Go.desk(m,X[2]+1.1,-.2,0,b);cush=Go.cushion(m,X[2]+1.1,-1.0,'#6a7a8a');Go.chest(m,X[2]+1.95,-.6,-.4,b,.55,.34,.34);mal(m,X[2]+.5,1.4,b);mal(m,X[2]+1.0,1.45,b,'#c9b078')
def tleaf(q): # dried tobacco leaf, hanging
    t=np.linspace(0,1,6);w=.085*np.sin(np.clip(t*1.05+.03,0,1)*PI)**.7;G=np.stack([np.stack([w*s+.0*t,-t*.42,.018*np.sin(t*7+s)+.02*abs(s)],-1) for s in(-1,0,1)],1);q.grid(G,G[...,:2]*4,(CLOTH,'#ffffff'));q.grid(G-np.array([0,0,.004]),G[...,:2]*4,(CLOTH,'#d8d8d8'),flip=True)
def leaves(m,x0,x1,y,z,dx=.075):
    X=np.arange(x0,x1,dx);rows_(m,proto(tleaf,'tleaf'),[(x,y+m.rg.normal(0,.02),z+m.rg.normal(0,.02)) for x in X],[rotm(m.rg.uniform(-1,1))*m.rg.uniform(.85,1.2) for _ in X],[lin(m.rg.choice(['#a8743c','#96642e','#b8864a','#8a5a2c'])) for _ in X],.1)
def f_to(m,X,Z,b): # tobacco: leaves hung, cut fine with a hinged knife, sold by weight, with pipes
    for z in(-1.3,-.6,.1):m.tube([[X[0]+.1,b+2.0,z],[X[3]-.2,b+2.0,z]],.024,LOG,7);leaves(m,X[0]+.2,X[3]-.3,b+1.99,z)
    bench(m,X[0]+.2,X[1]-.1,.9,1.85,.34,b);[m.lathe([(.17,0),(.16,.05),(.09,.12),(0,.15)],(CLOTH,c),12,X[0]+.5+i*.45,b+.34,1.3,wob=.08) for i,c in enumerate(('#a8742e','#8a5a24','#b8863c','#9a6a30'))];m.box(X[1]+.6,b,.55,X[1]+1.5,b+.24,1.0,(BEAM,'#8a7252'),.02,.4);m.box(X[1]+.55,b+.25,.74,X[1]+1.45,b+.42,.76,(BRONZE,'#8a8680'),.004);m.tube([[X[1]+1.45,b+.36,.75],[X[1]+1.9,b+.62,.75]],.022,LOG,7);m.lathe([(.22,0),(.18,.08),(0,.13)],(CLOTH,'#a8742e'),12,X[1]+.75,b,1.35,wob=.1);[Go.pipe(m,X[2]+.35,b+.46,.95+i*.12,0) for i in range(8)];bench(m,X[2]+.2,X[3]-.25,.85,1.9,.45,b);Go.stacks(m,X[2]+1.4,X[3]-.4,1.3,b+.45,['#c8b890','#d8c8a0'],hi=(1,3)) if 0 else None;Go.desk(m,X[2]+1.1,-.6,0,b);Go.brazier(m,X[1]+.4,-.3,b)
def cald(m,x,z,r,y):m.lathe([(0,0),(r*.45,.02),(r*.85,r*.35),(r,r*.72),(r*1.10,r*.74),(r*1.10,r*.80),(r*.95,r*.80),(r*.8,r*.38),(r*.4,.06),(0,.05)],(BRONZE,'#3e3a37'),20,x,y,z)
def f_ir(m,X,Z,b): # ironware and brass
    [cald(m,X[0]+.55+(i%4)*.72,-1.35+.85*(i//4),.34-.05*(i%3),b) for i in range(8)];m.tube([[X[0]+.1,b+2.0,.6],[X[2]-.1,b+2.0,.6]],.024,LOG,7);tools(m,X[0]+.25,X[2]-.2,b+1.98,.6,.17);bench(m,X[0]+.2,X[2]-.2,1.0,1.85,.36,b);irons(m,X[0]+.35,X[2]-.35,1.2,b+.36);irons(m,X[0]+.45,X[2]-.35,1.6,b+.36);bench(m,X[2]+.2,X[3]-.25,.8,1.85,.36,b)
    for i in range(12):r=.07+.018*(i%3);m.lathe([(r*.5,0),(r*.6,.012),(r,.05),(r*1.05,.075),(r*.97,.075),(r*.85,.04),(0,.02)],(BRONZE,'#e0b860'),16,X[2]+.42+(i%4)*.42,b+.36,1.02+.28*(i//4))
    Go.desk(m,X[2]+1.15,-.6,0,b);Go.chest(m,X[2]+1.9,-1.2,-.3,b)
tga=tr(1231,f_gr,'米廛');tgb=tr(1232,f_to);tgc=tr(1233,f_ir,'鐵物')
# ---- stalls and things on the ground
def h1(m):bench(m,-1.25,1.25,-.2,.75,.30);lk(m,-.85,.28,.75,.6,.30,3);cu(m,-.05,.28,.7,.84,.30,4);eg(m,.72,.28,.7,.8,.30,3);[(Go.basket(m,-1.0+i*.68,1.2,.27,.24,0,(CLOTH,'#5c7038')),fill(m,-1.0+i*.68,1.2,.27,.21,*BK[(i*3)%4])) for i in range(4)];m.tube([[-1.35,1.72,-.75],[1.35,1.72,-.75]],.02,LOG,6);garls(m,-1.2,1.2,1.70,-.75);veg_(m,-1.1,1.1,-1.0,-.25,.01,'c',1)
def h2(m):m.box(-1.3,0,-.8,1.3,.012,1.2,(MAT,'#cdb67c'),.003,.4);ml(m,-.62,.62,1.15,.95,.012,5);ml(m,.7,.72,1.0,.75,.012,4);wm(m,-.75,-.45,4,3,.012,3);wm(m,.6,-.4,4,3,.012,2);bench(m,1.45,1.95,-.3,.3,.4) if 0 else None
def h3(m): # tofu, bean sprouts, acorn jelly
    bench(m,-1.25,1.25,-.15,.75,.50)
    for x,c in((-.85,'#f0ead6'),(-.2,'#efe8d2'),(.45,'#a07a5a')):
        m.box(x-.29,.50,.0,x+.29,.53,.62,(PLANK,'#a48a64'),.005,.4)
        for i in range(3):
            for j in range(4):
                if m.rg.random()<.88:m.box(x-.27+i*.182,.53,.02+j*.148,x-.27+i*.182+.170,.61,.02+j*.148+.136,(GLAZE,c),.012,.2)
    for x in(.92,):Go.basket(m,x,.3,.2,.16,.50,(CLOTH,'#d8cf90'))
    [paste(m,-.95+i*.62,-.75,.56,0,c) for i,c in enumerate(('#d8d2be','#6a3a2a','#e6e0cc'))];m.lathe([(0,.0),(.28,.0),(.34,.34),(.32,.34),(.28,.05),(0,.05)],(PLANK,'#9a7c54'),16,1.0,0,-.7);m.lathe([(0,.26),(.32,.26)],(GLAZE,'#c8c6b4'),16,1.0,0,-.7);bench(m,-.6,.6,1.0,1.3,.28);bowls(m,-.35,1.15,.28,5);bowls(m,.0,1.15,.28,4)
def gourd(q):q.lathe([(0,0),(.08,.012),(.12,.07),(.105,.13),(.05,.17),(.03,.21),(.045,.25),(.03,.285),(0,.29)],(GLAZE,'#ffffff'),12)
def h4(m): # baskets, sieves, gourds, wooden shoes and dippers
    m.box(-1.3,0,-.8,1.3,.012,1.1,(MAT,'#c8b078'),.003,.4)
    for i,(x,z,r,h,n) in enumerate(((-.95,.6,.30,.16,5),(-.25,.65,.26,.22,3),(.42,.62,.24,.18,4),(-.9,-.15,.34,.30,3))):[Go.basket(m,x,z,r-.004*k,h,.012+k*h*.34) for k in range(n)]
    rows_(m,proto(gourd,'gourd'),[(.25+(i%4)*.29,.012,-.35+.28*(i//4)) for i in range(8)],[rotm(i*1.7) for i in range(8)],['#d8b878','#c8a868']*4);m.tube([[-1.35,1.72,-.75],[1.35,1.72,-.75]],.02,LOG,6)
    for i in range(6):m.push(-1.1+i*.44,1.45,-.72,0,PI/2-.1);m.lathe([(.17,0),(.18,.07),(.17,.07),(.165,.012),(0,.010)],(FINE,'#c09868'),18);m.pop()
    [m.push(.95+.0*i,.012+.055*i,.75,.4) or m.box(-.22,0,-.12,.22,.05,.12,(FINE,'#b08a5c'),.02,.3) or m.pop() for i in range(3)]
T1=stall(1241,2.9,2.3,1.9,2.25,'mat','#c4ac74',h1,'#7d9450');T2=stall(1242,2.9,2.4,1.95,2.3,'cloth','#cabd9c',h2,'#c8a848');T3=stall(1243,2.8,2.2,1.9,2.25,'cloth','#d2c8ac',h3,'#e0d8c0');T4=stall(1244,2.9,2.3,1.95,2.3,'mat','#b8a068',h4,'#c0a468')
def vgg(lod): # a farmer's load spread on mats
    m=Mesh(1251,lod);m.box(-1.6,0,-.7,-.05,.012,.7,(MAT,'#d4bd84'),.003,.5);m.box(.1,0,-.65,1.6,.012,.75,(MAT,'#c4ac74'),.003,.5)
    if lod:m.box(-1.4,0,-.5,1.4,.12,.5,(GLAZE,'#7f9650'),0,1);return m
    veg_(m,-1.55,-.75,-.6,.6,.012,'r',2);cr(m,-.4,-.2,.6,.45,.012,3);lk(m,-.4,.42,.6,.5,.012,2);cu(m,.5,.05,.7,1.1,.012,3);eg(m,1.25,-.2,.6,.6,.012,2);Go.basket(m,1.25,.45,.24,.22,.012,(CLOTH,'#5c7038'));fill(m,1.25,.45,.24,.2,*BK[0]);return m
def twb(q): # bundle of brushwood
    r=np.random.default_rng(12)
    for i in range(22):a,s=r.uniform(0,6.28),.20*math.sqrt(r.random());q.tube([[math.cos(a)*s*1.1,math.sin(a)*s*1.1,-.72+r.uniform(-.06,.1)],[math.cos(a)*s*.9,math.sin(a)*s*.9,0],[math.cos(a)*s*1.4,math.sin(a)*s*1.4,.72+r.uniform(-.1,.2)]],[.015,.013,.006],(BEAM,'#ffffff'),4,cap=False)
    for z in(-.35,.3):q.tube([[math.cos(t)*.215,math.sin(t)*.215,z] for t in np.linspace(0,2*PI,11)],.010,(MAT,'#e8d8b0'),4,cap=False)
TWB=lambda m,P,M,c='#8a7050':rows_(m,proto(twb,'twb'),P,M,[lin(c)]*len(P),.2)
def oxl(lod,seed=1261,load=None):
    m=ox(lod,seed,None)
    if load=='wood': # frame with brushwood and split logs for the hearths of the city
        for z in(.12,-.42):m.beam([-.40,.86,z],[0,1.56,z],.06,.07,LOG);m.beam([.40,.86,z],[0,1.56,z],.06,.07,LOG)
        P=[(s*x,y,-.15) for s in(1,-1) for x,y in((.52,.98),(.50,1.36),(.78,1.14),(.30,1.66))]+[(0,1.82,-.15)]
        if lod:[m.box(x-.2,y-.2,z-.75,x+.2,y+.2,z+.75,(BEAM,'#7a6448'),0,2) for x,y,z in P]
        else:TWB(m,P,[rotm(m.rg.normal(0,.04),0,m.rg.uniform(0,6)) for _ in P])
        for z in(-.45,.15):m.tube([[-.98,1.1,z],[-.55,1.78,z],[0,2.04,z],[.55,1.78,z],[.98,1.1,z]],.012,RP,5)
    return m
def rai(lod): # rail for tying beasts, a trough, hay
    m=Mesh(1262,lod)
    for x in(-2.4,0,2.4):m.tube([[x,-.4,0],[x+.02,1.15,0]],[.07,.055],LOG,8);m.solid(x-.07,-.07,x+.07,.07,-1,1.2)
    m.tube([[-2.7,.98,.05],[0,1.0,.05],[2.7,.97,.05]],.045,LOG,8,seg=1.);m.box(-2.0,.0,-.95,-.2,.38,-.5,(BEAM,'#8a7252'),.03 if not lod else 0,.5);m.box(-1.92,.2,-.88,-.28,.381,-.57,(STONE,'#2a2822'),0,1) if 0 else m.box(-1.9,.375,-.87,-.3,.386,-.58,(CLOTH,'#b8a060'),0,.4);m.solid(-2.0,-.95,-.2,-.5,-.3,.4)
    m.lathe([(.62,0),(.55,.25),(.3,.42),(0,.48)],(CLOTH,'#b09a58'),14,1.2,0,-.7,wob=.06)
    if not lod:O=[(1.2+math.cos(a)*r,.45-.6*r*r+.05,-.7+math.sin(a)*r) for a,r in((m.rg.uniform(0,6.28),m.rg.uniform(0,.6)) for _ in range(26))];rows_(m,proto(straw3,'straw3'),O,[rotm(m.rg.uniform(0,6),.3) for _ in O],[lin('#b8a262')]*26)
    m.solid(.75,-1.1,1.65,-.3,-.3,.35);return m
def brw(lod): # firewood for sale: bundles of brush and split logs
    m=Mesh(1263,lod);P=[(-1.3+i*.46+.23*(j%2),.21+.38*j,0) for j in range(3) for i in range(5-j)]
    if lod:m.box(-1.6,0,-.7,.7,1.1,.7,(BEAM,'#7a6448'),0,1);m.box(1.1,0,-.3,2.8,1.,.3,(BEAM,'#8a7656'),0,1)
    else:TWB(m,P,[rotm(m.rg.normal(0,.03),0,m.rg.uniform(0,6)) for _ in P]);Hs.firewood(m,1.95,0,1.7,1.0)
    m.solid(-1.6,-.7,.8,.7,-.5,1.1);m.solid(1.1,-.35,2.85,.35,-.5,1.1);return m
def coo(lod): # hens under basket cages
    m=Mesh(1264,lod)
    for x,z,r in((-.75,0,.52),(.45,.15,.46),(-.1,-.85,.42)):
        if lod:m.lathe([(r,0),(r*.95,.3),(r*.5,.55),(.0,.6)],(MAT,'#a89058'),10,x,0,z);continue
        for i in range(16):a=i*PI/8;c,s=math.cos(a),math.sin(a);m.tube([[x+c*r,0,z+s*r],[x+c*r*.98,.24,z+s*r*.98],[x+c*r*.7,.46,z+s*r*.7],[x+c*.12,.57,z+s*.12]],.009,(MAT,'#d0b880'),4)
        for y,q in((.02,1.),(.13,1.),(.24,.98),(.35,.87),(.46,.7),(.56,.24)):m.tube([[x+math.cos(t)*r*q,y,z+math.sin(t)*r*q] for t in np.linspace(0,2*PI,19)],.010,(MAT,'#c4aa70'),4,cap=False)
        n=3 if r>.45 else 2;rows_(m,proto(hen,'hen'),[(x+math.cos(i*2.3)*r*.42,0,z+math.sin(i*2.3)*r*.42) for i in range(n)],[rotm(i*2.1+x) for i in range(n)],['#a0603a','#e8e2d4','#3a2a22'][:n]);m.solid(x-r*.8,z-r*.8,x+r*.8,z+r*.8,-.3,.6)
    if lod:m.solid(-1.2,-.5,.9,.6,-.3,.6)
    return m
def hut(lod): # dugout of the homeless under the made hill: a straw roof on the earth, a mat for a door
    m=Mesh(1265,lod);rg=m.rg;L,W,R=3.4,1.55,1.5;n=9 if not lod else 3
    for s in(1,-1):
        u=np.linspace(0,1,n);X,V=np.meshgrid(np.linspace(-L/2,L/2,n),u,indexing='ij');G=np.stack([s*(W*(1-V)+.02),-.1+R*V**.86+.05*np.sin(X*3+V*5),X*(1-.10*V)],-1);nn=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0]);m.grid(G,np.stack([X,V*2],-1)/.5,(CLOTH,'#94815a'),flip=nn[1]<0)
        if not lod:
            O=[];M=[]
            for v in np.linspace(.06,.98,10):
                for x in np.arange(-L/2+.1,L/2,.27):O.append((s*(W*(1-v)+.05),-.06+R*v**.86,x*(1-.1*v)+rg.normal(0,.03)));M.append(rotm(s*PI/2+rg.normal(0,.12),.75))
            rows_(m,proto(straw3,'straw3'),O,M,[lin('#9a8658')*rg.uniform(.6,1.1) for _ in O])
    for z,s in((L/2-.12,1),(-L/2+.12,-1)):m.push(0,0,z,0 if s>0 else PI);m.poly([(-W+.12,-.1),(W-.12,-.1),(.55,R*.62),(0,R-.06),(-.55,R*.62)],.12,(EARTHW,'#8a7860'),.0);m.pop()
    m.box(-.42,-.05,L/2-.05,.42,1.0,L/2+.02,(MAT,'#a08a58'),.006,.4);m.tube([[-.5,1.02,L/2+.02],[.5,1.02,L/2+.02]],.022,LOG,6);m.tube([[0,R-.05,-L/2-.1],[0,R+.02,L/2+.15]],.05,LOGD,7);Go.jar(m,1.15,L/2+.35,.34,0,lid=False) if not lod else 0
    if not lod:[m.push(-.95+.05*i,.02+.0*i,L/2+.55,.5+i) or m.tube([[-.28,.03,0],[.28,.03,0]],.02,LOG,5) or m.pop() for i in range(4)]
    m.solid(-1.25,-L/2,1.25,L/2,-.5,1.2);return m
W3=lambda s:(lambda l:wskin(l,s))
KIND=dict(gat=gat,ong=ong,stp=lambda l:Nd.stp(l,1206,EH,28),wka=W3(1207),wkb=W3(1208),wkc=W3(1209),chi=chi,oga=oga,iga=iga,tor=tor,gdh=gdh,flg=flg,vga=vga,smi=smi,tga=tga,tgb=tgb,tgc=tgc,vgs=T1,vgt=T2,tof=T3,bsk=T4,vgg=vgg,fwd=lambda l:oxl(l,1266,'wood'),cow=lambda l:oxl(l),hrs=lambda l:pony(l,False),rai=rai,brw=brw,coo=coo,hut=hut,rf=Yu.KIND['rf'],**{k:Nd.KIND[k] for k in('hsc','hsd','hse','hst','hha','hhb','hhc','stc','std','ste','stf','stg','sth','gsp','jig','crt','oxa','pny','dga','hns','psn','ldd','mwl','mws','sgt','stk','jar','wel','ntb')})
RNG={'tga','tgb','tgc'}
def build(kind='gat',lod=0):
    if kind in('rf','ntb'):return Yu.build(kind,lod)
    if kind=='gdh':return Nd.build(kind,lod)
    m=KIND[kind](lod)
    if kind in RNG: # tiled ranges: bare wood and lime, no paint
        plain(m)
        for c in m.c+[q[1][3] for q in m.inst if q[0] not in KP and q[0] not in GOODS]:Yu.bare(c)
    if kind=='gat' or kind in RNG:
        for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
        for i,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn in KP or pn in GOODS or pn in('pbrick','gplate'):continue
            p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_n',(p,n,u,c,t),M,o,cc)
    elif kind in('cow','hrs','fwd','oxa','pny'):weather(m);coat(m,kind)
    elif kind not in('stp','wka','wkb','wkc','flg','ong','chi','oga','iga','tor'):weather(m)
    return m
def coat(m,kind): # hair: streaks along the body, darker legs and ridge, a paler belly and muzzle
    for i in range(len(m.c)):
        p,c=np.asarray(m.p[i],float),np.array(m.c[i],float);k=np.floor(c[:,3])==HANJI
        if k.sum()<400:continue
        x,y,z=p.T;s=np.sin(x*61+np.sin(z*9)*2.1+y*23)*np.sin(z*17+y*41+np.sin(x*31))*.5+np.sin(y*97+z*13)*np.sin(x*83-z*21)*.35+np.sin(z*5.1+x*7+1)*.4;top=y.max();f=(1+.26*s)*np.array(.74);f*=np.where(y<.42,.62+.38*np.clip(y/.42,0,1)**.7,1);f*=1-.22*np.clip((y-top*.80)/(top*.12),0,1)*(np.abs(x)<.12);b=np.clip((.78-y)/.14,0,1)*np.clip((y-.42)/.1,0,1)*(np.abs(x)<.26);c[k,:3]=((c[:,:3]*.86+c[:,:3].mean(1,keepdims=True)*.14)*f[:,None]+b[:,None]*np.array([.10,.075,.05]))[k];m.c[i]=c
GOODS=('straw3','sick','hoe','tleaf','cuc','egg','leek','bale','fish')
