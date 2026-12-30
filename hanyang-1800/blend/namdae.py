# Sungnyemun, the South Pond and the market of Chilpae, as in early summer 1800. build(kind, lod). Front of every model is +z; at the gate +z is outside the city.
from yukjo import *
from palace import ledgefloor,upper,outer
from nae import nangan
import yukjo as Yu,gyeongbok as Gb,goods as Go,house as Hs,palace as Pl,huwon as Hu,nae as Na,jongmyo as J,props as Pr
LOG=(BEAM,'#9a8464');LOGD=(BEAM,'#76624a');MUD=(EARTHW,'#b4a48a');BD=(PLANK,'#a08a6c');STRAW=(CLOTH,'#b99a58');RP=(MAT,'#b09058');BRK='#8b7c70'
# ---- the gate: stone base with one passage, brick parapet, two-storey pavilion
GH,GW,GD=7.0,15.5,6.25
def brick(q):q.box(-.145,-.047,-.05,.145,.047,.05,(GRAN,'#ffffff'),0,2,skip='z-')
def pline(m,L,y,h,rg,holes=True,seg=3.0): # brick parapet along x, middle at z=0, in lengths with narrow gaps and three loopholes each
    n=max(1,int(round(L/seg)));l=L/n;O=[];M=[];nr=int(round(h/.105))
    for i in range(n):
        a=-L/2+i*l+.05;b=a+l-.10;m.box(a,y-.1,-.205,b,y+h,.205,(LIME,'#b8b0a2') if not m.lod else (GRAN,'#93867b'),0,1.5);H=[a+(b-a)*t for t in(.22,.5,.78)] if holes and l>1.6 else []
        for x in H:m.box(x-.09,y+.42,-.262,x+.09,y+.74,.262,(STONE,'#15120f'),0,1) if not m.lod else None
        if m.lod: # seen from afar one skin of stone colour is enough; a row of points at half height keeps the light, for the corners lie in the dark
            for q in(1,-1):
                for u,v in((y,y+h*.45),(y+h*.45,y+h)):Q=[[a,u,q*.212],[b,u,q*.212],[b,v,q*.212],[a,v,q*.212]];m.quad(*(Q if q>0 else [Q[1],Q[0],Q[3],Q[2]]),(GRAN,'#8a7566'),seg=1.5)
            continue
        for j in range(nr):
            for s in(1,-1):
                x=a+(.15 if j%2 else 0)
                while x<b-.06:
                    e=min(b,x+.30);c=(x+e)/2
                    if not any(abs(c-q)<.20 and 3<j<7 for q in H):O.append((c,y+.0525+j*.105,s*.205));M.append((rotm(0) if s>0 else rotm(PI))@np.diag([(e-x-.012)/.29,1,1]))
                    x=e
    if O:m.scatter(proto(brick,'pbrick'),np.array(M),np.array(O),tint=.16,cols=[lin(BRK)]*len(O))
    Hs.cap(m,L,y+h+.06,.36);m.solid(-L/2,-.26,L/2,.26,y-1.5,y+h)
def plate(q): # iron plate with its nails
    q.box(-.145,-.19,0,.145,.19,.012,(BRONZE,'#ffffff'),.004,1,skip='z-');[q.lathe([(.017,0),(.014,.008),(0,.011)],(BRONZE,'#d0d0d0'),6) if 0 else (q.push(x,y,.012,0,PI/2),q.lathe([(.018,0),(.013,.009),(0,.012)],(BRONZE,'#e0e0e0'),6),q.pop()) for x in(-.11,.11) for y in(-.15,.15)]
def gleaf(m,x0,x1,h,rg): # leaf of the great gate: planks clad with iron plates in front, bars behind
    m.box(x0,0,-.07,x1,h,.055,(PLANK,'#6a5238'),.01,.8,ax=1);w=x1-x0
    for y in np.linspace(.35,h-.4,5):m.box(x0+.02,y-.11,-.17,x1-.02,y+.11,-.07,(PLANK,'#6f573c'),.012,.9,ax=0)
    if m.lod:m.box(x0,0,.05,x1,h,.075,(BRONZE,'#4a4541'),0,2);return
    nx=int(round(w/.27));ny=int(round(h/.33));O=[(x0+(i+.5)*w/nx,(j+.5)*h/ny,.055+.004*((i+j)%2)) for i in range(nx) for j in range(ny)];m.scatter(proto(plate,'gplate'),np.array([rotm(0,.02)]*len(O))*[[[w/nx/.285],[h/ny/.37],[1]]] if 0 else np.array([rotm(0,.02)@np.diag([w/nx/.285,h/ny/.37,1])]*len(O)),np.array(O),tint=.18,cols=[lin('#57504a')]*len(O))
def upst(m,W,D,nx,nz,y0,h,n,rg,ov,figs,lift,slope,big,open_=()): # upper storey with board shutters all round
    X=bay(nx,W,1.12);Z=bay(nz,D);S=sides(X,Z,W,D);yc=y0+h
    for x,z in cols_(X,Z):column(m,x,z,y0-1.2,yc,.20,base=False,head=1)
    headbeams(m,S,yc,.20,.36);R_=(PAINT,REDD);B_=(PAINT,'#7c4030')
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a);m.box(E[0]-.2,y0-.35,off-.16,E[-1]+.2,y0+.06,off+.16,R_,.012,.8,ax=0)
        for i,(p,q) in enumerate(zip(E[:-1],E[1:])):
            u0,u1=p+.16,q-.16;k=max(1,int(round((u1-u0)/1.45)));yt=yc-.36;m.box(u0,yt-.12,off-.07,u1,yt,off+.07,R_,.006,.8,ax=0)
            for j in range(k):
                a0,a1=u0+(u1-u0)*j/k,u0+(u1-u0)*(j+1)/k
                for c in(a0,a1-.08):m.box(c,y0+.06,off-.06,c+.08,yt-.12,off+.06,R_,.006,.7)
                b0,b1=a0+.09,a1-.09;w=(b1-b0)/2;op=(sd,i,j) in open_ and not m.lod
                for s in(0,1):
                    if op:m.push(b0 if not s else b1,y0+.08,off-.05,PI/2-.12 if not s else -PI/2+.12+PI) if 0 else m.push(b0+.02 if not s else b1-.02,y0+.08,off-.06,(PI/2-.12) if not s else (PI/2+.12))
                    else:m.push(b0+s*w,y0+.08,off)
                    hh=yt-.12-y0-.10;m.box(.004,0,-.022,w-.004,hh,.022,B_,.004,.7,ax=1);[m.box(.03,yy-.04,-.045,w-.03,yy+.04,-.02,B_,.004,.7,ax=0) for yy in(.3,hh-.3)] if not m.lod else 0;m.pop()
        m.pop()
    yax=dapo(m,S,yc,n);r=roof(m,W,D,n*.30,yax,ov=ov,hr=None,lift=lift,figs=figs,slope=slope,big=big,cin=.4);return X,Z,yc,r
SUN=dict(seed=1000,H=GH,W=GW,D=GD,A=(0,5.2,5.4),YC=6.32,pw=21.4,pd=8.3,name='s:崇禮門',nh=2.75,leaf=5.95)
def gat(lod,seed,H,W,D,A,YC,pw,pd,name,nh,leaf,fit=lambda m,b,X:(J.drum(m,7.3,-1.4,b,.62,'#8a2a20',.5),Gb.rack(m,-7.6,1.6,b,.0,7))):
    m=Mesh(seed,lod);rg=m.rg;X1=A[1]/2+.38;ZI=3.2;hc=A[1]/2
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,[A],rg,hc=.64,bat=.055,ybot=-1.4);vault(m,A,ZI,D-.22)
        if not lod: # mortar behind the ring of the arch, so that no daylight shows between its stones
            vault(m,(0,A[1]+.12,A[2]+.06),D-.3,D+.02);m.box(-X1-.4,-1,-ZI-.25,-X1-.06,YC,ZI+.25,(GRAN,'#6e675d'),0,2) if s>0 else m.box(-X1-.4,-1,-ZI-.25,-X1-.06,YC,ZI+.25,(GRAN,'#6e675d'),0,2);t=np.linspace(0,PI,25);r0,r1,y0=A[1]/2,A[1]/2+.8,A[2]-A[1]/2
            for i in range(24):(c,s_),(d,e)=(math.cos(t[i]),math.sin(t[i])),(math.cos(t[i+1]),math.sin(t[i+1]));m.quad([c*r0,y0+s_*r0,D-.16],[c*r1,y0+s_*r1,D-.16],[d*r1,y0+e*r1,D-.16],[d*r0,y0+e*r0,D-.16],(GRAN,'#6e675d'),seg=1.)
        n=12;t=np.linspace(0,PI,n+1);R=A[1]/2;yy=A[2]-R # wall over and beside the arch, seen from the wider middle of the passage
        for i in range(n):p,q=(math.cos(t[i])*R,yy+math.sin(t[i])*R),(math.cos(t[i+1])*R,yy+math.sin(t[i+1])*R);m.quad([p[0],p[1],ZI],[q[0],q[1],ZI],[q[0],YC,ZI],[p[0],YC,ZI],(GRAN,'#b4ac9e'),seg=1.5)
        for e in(1,-1):a,b=sorted((e*R,e*X1));m.quad([b,-1,ZI],[a,-1,ZI],[a,YC,ZI],[b,YC,ZI],(GRAN,'#b4ac9e'),seg=1.5)
        m.pop();e_=.02 if lod and seed!=1000 else 0;m.push(0,0,0,s*PI/2);face(m,-D+e_,D-e_,H,W-e_*0,[],rg,hc=.64,bat=.055,ybot=-1.4);m.pop()
        m.push(0,0,0,-s*PI/2) # inner side walls
        if lod:m.box(-ZI,-1,-X1-.4,ZI,YC,-X1,(GRAN,ST),0,3)
        else:[crs(m,-ZI,ZI,j*.64,(j+1)*.64 if j<int(YC/.64) else YC+.1,-X1+rg.normal(0,.006),rg,None,.8,1.6,.5,ST if rg.random()>.3 else OLD,.008) for j in range(-1,int(YC/.64)+1)]
        m.pop();m.solid(-W,s*ZI if s>0 else -D,-hc,D if s>0 else -ZI,-3,H-.05);m.solid(hc,s*ZI if s>0 else -D,W,D if s>0 else -ZI,-3,H-.05);m.solid(*((-W,-ZI,-X1,ZI) if s<0 else (X1,-ZI,W,ZI)),-3,H-.05)
        # string course under the parapet
        m.box(-W-.10,H-.16,s*(D+.10)-(.5 if s>0 else 0),W+.10,H+.04,s*(D+.10)+(.5 if s<0 else 0),(GRAN,ST),0,2,ax=0) if lod else crs_(m,-W-.08,W+.08,H-.16,H+.03,s*(D+.10),rg,s)
        m.push(0,0,0,s*PI/2);m.box(-D-.05,H-.16,W-.4,D+.05,H+.03,W+.10,(GRAN,'#c4bcae'),.03 if not lod else 0,1.,ax=0);m.pop()
    # ceiling of the passage: boards with a pair of dragons; the leaves of the gate folded back against the walls
    for i in range(10 if not lod else 1):w=2*ZI/(10 if not lod else 1);m.box(-X1,YC,-ZI+i*w+.004,X1,YC+.06,-ZI+(i+1)*w-.004,(PAINT,'#2f5a5e'),.004,1.,ax=0)
    h=X1-.26;art(m,[-h,YC-.006,-h],[h,YC-.006,-h],[h,YC-.006,h],[-h,YC-.006,h],'dragon',seg=1.);[m.box(-X1,YC-.16,s*(ZI-.14)-.13,X1,YC,s*(ZI-.14)+.13,(PAINT,GRN),.012,.8,ax=0) for s in(1,-1)];[m.box(*sorted((e*X1,e*(X1-.24)))[:1],YC-.16,-ZI+.27,sorted((e*X1,e*(X1-.24)))[1],YC,ZI-.27,(PAINT,GRN),.012,.8,ax=2) for e in(1,-1)]
    m.push(-X1+.20,.07,ZI-.12,PI/2);gleaf(m,.0,hc+.2,leaf,rg);m.pop();m.push(X1-.20,.07,ZI-.12,-PI/2);gleaf(m,-hc-.2,0,leaf,rg);m.pop();m.solid(-X1,.2,-X1+.3,ZI,-1,6);m.solid(X1-.3,.2,X1,ZI,-1,6)
    for e in(1,-1):m.box(e*(X1-.32)-.28,-.2,ZI-.42,e*(X1-.32)+.28,.12,ZI+.06,(GRAN,'#ded5c8'),.03,.5) # socket stones
    m.box(-hc,-.3,ZI-.02,hc,.09,ZI+.34,(GRAN,'#c8c0b2'),.03 if not lod else 0,.9,ax=0);m.floor(-hc,ZI-.1,hc,ZI+.4,.09)
    if not lod:m.beam([-X1+.35,.06,-2.9],[-X1+.14,5.1,-1.2],.24,.24,(PLANK,'#7a6246'),.02) # bar of the gate, leaning in the corner
    slabs(m,-hc-.02,-D-.8,hc+.02,-ZI,.03,rg,1.1,OLD);slabs(m,-X1,-ZI,X1,ZI-.02,.03,rg,1.1,OLD);slabs(m,-hc-.02,ZI+.34,hc+.02,D+.8,.03,rg,1.1,OLD);m.floor(-X1,-D-.8,X1,D+.8,.03)
    # top of the base
    m.floor(-W,-D,W,D,H);b=H+.32;(ledgefloor(m,-W+.4,-D+.4,W-.4,D-.4,H+.004,.34) if not lod else m.quad([-W,H,D],[W,H,D],[W,H,-D],[-W,H,-D],(GRAN,'#8d857b'),seg=4))
    for s in(1,-1):
        m.push(0,0,s*(D-.30));pline(m,2*W-.2,H,1.16,rg);m.pop()
        for z0,z1 in((-D+.55,-1.02),(.62,D-.55)):m.push(s*(W-.30),0,(z0+z1)/2,PI/2);pline(m,z1-z0,H,1.16,rg);m.pop()
        for z in(-1.02,.62): # little gate to the wall walk
            q=z+(-.0 if z<0 else 0);m.box(s*(W-.30)-.24,H,q-.17,s*(W-.30)+.24,H+2.06,q+.17,(GRAN,BRK),.012 if not lod else 0,.6);m.solid(s*(W-.30)-.25,q-.18,s*(W-.30)+.25,q+.18,H-1,H+2.1)
        m.box(s*(W-.30)-.16,H+1.98,-1.2,s*(W-.30)+.16,H+2.16,.80,LOGD,.01 if not lod else 0,.7,ax=2);m.push(s*(W-.30),0,-.2,PI/2);Hs.cap(m,2.5,H+2.26,.52);m.push(-.66,H+.03,.12,PI/2-.1 if s>0 else PI/2-.1);m.box(0,0,-.03,.62,1.88,.03,(PLANK,'#7a5c40'),.006,.6,ax=1);m.pop();m.pop()
        m.box(s*W-.6,H-.1,-.86,s*W+.6,H+.03,.46,(GRAN,'#cfc7b8'),.02 if not lod else 0,.7)
    # pavilion
    w,d=pw,pd;X=bay(5,w,1.16);Z=bay(2,d);hc=3.7;r=.29;tier(m,-w/2-1.0,w/2+1.0,-d/2-.95,d/2+.95,b-H,H,rg);slabs(m,-w/2-.6,-d/2-.55,w/2+.6,d/2+.55,b,rg,.85)
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None,rg);yax=dapo(m,S,yc,2)
    for x in X[1:-1]:column(m,x,0,b,yc+1.2,.34,head=None);beamz(m,-d/2+.2,-.25,yc-.42,x,.52,.34);beamz(m,.25,d/2-.2,yc-.42,x,.52,.34);m.solid(x-.34,-.34,x+.34,.34,b-1,yc+1)
    for i in range(1,4):a,c=X[i]+.3,X[i+1]-.3;artbox(m,a,yc-.42,-.13,c,yc,.13,'beam')
    for e in(X[0],X[-2]):artbox(m,e+.3,yc-.42,-.13,e+(X[1]-X[0])-.3,yc,.13,'beam')
    for x,z in cols_(X,Z):m.solid(x-.29,z-.29,x+.29,z+.29,b-1,yc+1)
    a,c=X[2]+.42,X[3]-.42;umaru(m,a,-d/2+.3,c,d/2-.3,b+.012) if not lod else 0 # boards in the middle bay
    ins=.95;W2,D2=w-2*ins,d-2*ins;Lr=roof(m,w,d,.6,yax,ov=1.75,hr=None,cut=ins+.6+1.75-.10,figs=5 if not lod else 0,lift=.55,cin=.40,slope=.66);yu=float(Lr.S(0,Lr.B-Lr.cut,1-Lr.cut/Lr.B)[1])+.60;ya=yu-1.0
    XU,ZU,yc2,R2=upst(m,W2,D2,5,2,yu,1.95,3,rg,1.95,7 if not lod else 0,.50,.70,1.25,open_={(0,2,0),(0,2,1),(0,2,2),(1,2,0),(1,2,1),(0,1,1),(0,3,0),(2,0,1),(3,1,1)})
    # upper floor with the opening for the stair
    hx0,hx1,hz0,hz1=X[1]+.95,X[2]-.10,-2.72,-1.62;n=int((D2-.1)/.30);rows=1 if lod else n
    for i in range(rows):
        z0=-D2/2+.05+i*(D2-.1)/rows;z1=z0+(D2-.1)/rows-.006
        for p,q in(((-W2/2+.05,hx0),(hx1,W2/2-.05)) if z1>hz0 and z0<hz1 else ((-W2/2+.05,W2/2-.05),)):m.box(p,ya,z0,q,ya+.05,z1,(PLANK,'#a08a6c'),.002,1.6,ax=0)
    for x in np.linspace(-w/2+1.2,w/2-1.2,15 if not lod else 5):
        for p,q in(((-d/2+.6,hz0),(hz1,d/2-.6)) if hx0<x<hx1 else ((-d/2+.6,d/2-.6),)):m.box(x-.09,ya-.20,p,x+.09,ya,q,(PAINT,GRN),.01,1.2,ax=2)
    F_=ya+.05;[m.floor(*q,F_) for q in((-W2/2,-D2/2,W2/2,hz0),(-W2/2,hz1,W2/2,D2/2),(-W2/2,hz0,hx0,hz1),(hx1,hz0,W2/2,hz1))]
    for s in(1,-1):m.solid(-W2/2-.2,s*D2/2-.2,W2/2+.2,s*D2/2+.2,ya-.5,ya+3);m.solid(s*W2/2-.2,-D2/2,s*W2/2+.2,D2/2,ya-.5,ya+3)
    n=int(round((F_-b)/.25));r_=(F_-b)/n;run=(hx1-.05-(hx0-.45))/n
    for i in range(1,n+1):
        x=hx0-.45+(i-1)*run;y=b+i*r_;m.floor(x,hz0+.06,x+run+(.2 if i==n else .02),hz1-.06,y)
        if i<n:m.box(x-.02,y-.05,hz0+.1,x+run+.02,y,hz1-.1,(PLANK,'#8a7050'),.008 if not lod else 0,.6,ax=2)
    for z in(hz0+.08,hz1-.08):m.beam([hx0-.55,b+.02,z],[hx1,F_-.12,z],.07,.30,(PLANK,'#7a6246'),.01);m.tube([[hx0-.3,b+1.0,z],[hx1-.9,F_+.05,z]],.032,(PAINT,REDD),8);[m.tube([[x,b+(x-hx0+.45)/run*r_,z],[x,b+(x-hx0+.45)/run*r_+.95,z]],.026,(PAINT,REDD),6) for x in np.linspace(hx0-.2,hx1-1.1,5)]
    if not lod:nangan(m,(hx0,hz1),(hx1,hz1),F_,.75);nangan(m,(hx0,hz0),(hx1,hz0),F_,.75);nangan(m,(hx0,hz0),(hx0,hz1),F_,.75)
    m.solid(hx0,hz1-.05,hx1,hz1+.05,F_-.3,F_+.8);m.solid(hx0,hz0-.05,hx1,hz0+.05,F_-.3,F_+.8);m.solid(hx0-.05,hz0,hx0+.05,hz1,F_-.3,F_+.8)
    for x in XU[1:-1]:column(m,x,0,F_,yc2+.4,.24,base=False);m.solid(x-.24,-.24,x+.24,.24,F_-.3,F_+3);beamz(m,-D2/2+.2,D2/2-.2,yc2-.40,x,.50,.34)
    m.push(0,0,0);board_(m,name,nh,yu+1.78,D2/2+.86,.20);m.pop()
    if not lod:fit(m,b,X);print('base',b,'eave beam',round(yc,2),'upper floor',round(F_,2),'upper sill',round(yu,2),'top beam',round(yc2,2),'ridge',round(float(R2.S(0,0,0)[1]),2),'steps',n,round(run,3))
    return m
def stp(lod,seed=1001,GH=GH,n=30): # steps from the city side up to the wall walk, laid on the earth bank; y=0 is the walk
    m=Mesh(seed,lod);rg=m.rg;r=GH/n;run=.385;w=1.35
    for i in range(n):y=-(i)*r;z=-(i)*run;(m.box(-w,y-r-.9,z-run-.06,w,y,z,(GRAN,OLD),0,3,skip='y-z+') if lod else st2(m,-w,w,y-r-.02,y,0,rg,big=True,dep=.5) if 0 else m.box(-w+rg.normal(0,.02),y-r-.05,z-run-.10,w+rg.normal(0,.02),y,z,(GRAN,lin(OLD)*rg.uniform(.82,1.08)),.022,1.2,ax=0,skip='y-'));m.floor(-w,z-run-.05,w,z+.05,y)
    for s in(1,-1):m.push(s*(w+.17),0,0,PI/2);m.poly([(0,.12),(0,-1.2),(n*run,-GH-1.2),(n*run,-GH+.10)],.34,(GRAN,'#c0b8aa'),.03);m.pop()
    return m
def wskin(lod,seed,par=True): # city wall beside the gate: dressed face and low battlement, 4.5 m long. y=0 is the wall walk, z=0 the middle line of the wall
    m=Mesh(seed,lod);rg=m.rg;L=4.5;f=lambda y:1.80+.066*max(0,-y)
    if lod:
        m.quad([-L/2,-8.6,f(-8.6)-.05],[L/2,-8.6,f(-8.6)-.05],[L/2,.06,f(.06)-.05],[-L/2,.06,f(.06)-.05],(GRAN,'#5e5850'),seg=3) # joints, with the stones in front of them
        y=.06;hs=[.40,.46,.5,.5,.55,.55,.6,.6,.62,.62,.66,.66,.7,.7,.7]
        for k,h in enumerate(hs):
            x=-L/2
            while x<L/2-.05:
                w=min(rg.uniform(.5+.04*k,.95+.06*k),L/2-x);w=L/2-x if L/2-x-w<.3 else w;m.quad([x+.012,y-h+.012,f(y-h)],[x+w-.012,y-h+.012,f(y-h)],[x+w-.012,y-.012,f(y)],[x+.012,y-.012,f(y)],(GRAN,lin(rg.choice([ST,OLD,'#c4b8a2','#b2a994']))*rg.uniform(.85,1.1)),seg=4);x+=w
            y-=h
    else:
        y=.06;hs=[.40,.46,.5,.5,.55,.55,.6,.6,.62,.62,.66,.66,.7,.7,.7]
        for k,h in enumerate(hs):
            crs(m,-L/2,L/2,y-h,y,f(y-h/2),rg,None,.5+.04*k,.95+.06*k,.5,rg.choice([ST,OLD,'#c4b8a2','#b2a994']),.014);y-=h
    if not par:return m
    a=-L/2+.07;b=L/2-.07;z0,z1=1.02,1.78 # one length of the battlement with three loopholes, the middle one slanting
    if lod:m.box(a,.075,z0,b,1.275,z1,(GRAN,'#b4aa9a'),0,2)
    else:
        for s,z in((1,z1),(-1,z0)):
            m.push(0,0,0 if s>0 else 2*z0,0) if 0 else m.push(0,0,0,0 if s>0 else PI);zz=z if s>0 else -z;y=.04
            for j in range(5):
                h=.25
                for p,q in(((a,-1.42),(-1.18,-.13),(.13,1.18),(1.42,b)) if j in(2,) else ((a,b),)):p,q=(p,q) if s>0 else (-q,-p);crs(m,p,q,y,y+h,zz,rg,None,.34,.75,.3,rg.choice([ST,OLD,'#c4b8a2']),.012)
                y+=h
            m.pop()
        m.box(a,-.05,z0+.25,b,.5,z1-.25,(EARTHW,'#a89a84'),0,1.5);m.box(a,.80,z0+.25,b,1.27,z1-.25,(EARTHW,'#a89a84'),0,1.5);[m.box(e-.01,0,z0+.03,e+.01,1.28,z1-.03,(EARTHW,'#a89a84'),0,1.) for e in(a+.02,b-.02)]
    zc=(z0+z1)/2
    if lod:m.box(a-.05,1.28,z0-.1,b+.05,1.46,z1+.1,(GRAN,'#c4bcae'),0,2)
    else:
        x=a-.05
        while x<b-.1:e=min(b+.05,x+rg.uniform(.9,1.4));e=b+.05 if b-e<.5 else e;m.push(0,0,zc,PI/2);c=(GRAN,lin(ST)*rg.uniform(.8,1.05));m.push(0,0,(x+e)/2);m.poly([(-.50,1.29),(.50,1.29),(.50,1.36),(.0,1.56),(-.50,1.36)],e-x-.012,c,.015);m.pop();m.pop();x=e
    m.solid(-L/2,z0,L/2,z1,-1,1.4);return m
# ---- thatched houses
def straw3(g):
    r=np.random.default_rng(8)
    for i in range(34):x=r.uniform(-.20,.20);L=r.uniform(.34,.60);w_=r.uniform(.0028,.0050);y0=r.uniform(-.004,.026);z0=r.uniform(-.06,.06);P=[[x-w_,y0+.014,z0],[x+w_,y0+.014,z0],[x+w_*.6+r.normal(0,.014),y0+.002,z0+L],[x-w_*.6,y0+.002,z0+L]];g.add(np.array(P),np.tile([0,1.,.1],(4,1)),np.array(P)[:,[0,2]],[[0,2,1],[0,3,2]],(CLOTH,'#ffffff'))
def thatch(m,w,d,y,R,ov=.62,ovx=None,col='#a08c60',rg=None,rope=True): # rounded straw roof; y: lower edge at the eaves
    rg=rg or m.rg;A=w/2+(ov if ovx is None else ovx);B=d/2+ov;a0=max(.25,A-B*.86);rc=min(1.0,B*.6);Q=[]
    for cx,cz,t0 in((A-rc,B-rc,0),(-A+rc,B-rc,PI/2),(-A+rc,-B+rc,PI),(A-rc,-B+rc,1.5*PI)):[Q.append((cx+rc*math.cos(t),cz+rc*math.sin(t))) for t in np.linspace(t0,t0+PI/2,5)]
    Q=np.array(Q+[Q[0]]);l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=max(20,int(l[-1]/(.45 if not m.lod else 1.6)));tt=np.linspace(0,l[-1],n+1);Pb=np.stack([np.interp(tt,l,Q[:,k]) for k in(0,1)],1);ph=rg.uniform(0,6,3)
    T=.25;yf=lambda s:R*(1-(.62*s+.38*np.maximum(s,0)**2.5))
    def at(xb,zb,s,dy=0,wb=1):k=.028*np.sin(xb*1.7+ph[0]+s*3)+.022*np.sin(zb*2.3+ph[1]-s*4);return np.stack([xb*a0/A+(xb-xb*a0/A)*s,y+T+yf(s)+dy+wb*k*(.4+s),zb*.05+(zb-zb*.05)*s],-1)
    prof=[(s,0) for s in np.linspace(0,1,9 if not m.lod else 5)]+[(1.012,-.09),(1.0,-T*.9),(.965,-T)];xb,zb=Pb[:,0],Pb[:,1]
    G=np.stack([at(xb,zb,np.full(n+1,s),dy) for s,dy in prof],1);U=np.stack([np.tile(tt[:,None]/.5,(1,len(prof))),np.tile(np.array([s*B+(-dy) for s,dy in prof])[None]/.5,(n+1,1))],-1);nn=np.cross(G[1,3]-G[0,3],G[0,4]-G[0,3]);m.grid(G,U,(CLOTH,col),flip=nn[1]<0,cu=True)
    su=np.linspace(.965,.12,5 if not m.lod else 3);G=np.stack([at(xb,zb,np.full(n+1,s),-T,0) for s in su],1);nn=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1]);m.grid(G,np.stack([G[...,0],G[...,2]],-1)/2,(EARTH2,'#8a7350'),flip=nn[1]>0,cu=True) # underside: earth on brushwood
    if m.lod:return A,B
    sl=lambda s,X_,Z_:None;O=[];M=[];L=math.hypot(B,R);k=int(L/.24);C=[]
    base=lin(col)
    for j in range(k+2):
        s=min(.992,(j+.35)/k*1.0);
        if s>1:break
        e=.02;per=l[-1]*(.18+.82*s);c=max(8,int(per/.27));u=(np.arange(c)+rg.uniform(-.3,.3,c))/c*l[-1];xx=np.interp(u%l[-1],l,Q[:,0]);zz=np.interp(u%l[-1],l,Q[:,1]);P0=at(xx,zz,np.full(c,s));P1=at(xx,zz,np.full(c,s+e))
        for a,b in zip(P0,P1):v=(b-a)/np.linalg.norm(b-a);O.append(a+[0,.012,0]);M.append(rotm(math.atan2(v[0],v[2])+rg.normal(0,.10),math.asin(-v[1])+rg.normal(-.03,.035)));C.append(base*rg.uniform(.62,1.02)*np.array([1,rg.uniform(.96,1.02),rg.uniform(.86,1.06)])*(1.12 if s>.9 else 1))
    m.scatter(proto(straw3,'straw3'),np.array(M),np.array(O),tint=.08,cols=C)
    # ridge cover woven from straw, ropes over the roof
    a=np.linspace(-a0-.30,a0+.30,14);m.tube(np.c_[a,y+T+R+.035-.10*(np.abs(a)/(a0+.3))**4,0*a],.115,(MAT,'#b89a60'),9,sc=.5);[m.tube([[x_,y+T+R-.06,-.26],[x_,y+T+R+.155,0],[x_,y+T+R-.06,.26]],.016,RP,5,cap=False) for x_ in np.arange(-a0,a0+.01,.24)]
    if rope:
        for s in(.42,.74,.95):q=at(xb,zb,np.full(n+1,s),.045);m.tube(q,.0125,RP,5,cap=False)
        for x_ in np.arange(-A+.75,A-.6,.95):q=[at(np.array([x_]),np.array([B]),np.array([s]),.05)[0] for s in np.linspace(.985,.0,7)];q2=[at(np.array([x_+.25]),np.array([-B]),np.array([s]),.05)[0] for s in np.linspace(.0,.985,7)];m.tube(np.array(q+q2),.0125,RP,5,cap=False)
    for u in np.arange(0,l[-1],.52): # round rafters under the straw
        x_,z_=np.interp(u,l,Q[:,0]),np.interp(u,l,Q[:,1]);p=[at(np.array([x_]),np.array([z_]),np.array([s]),-T-.045,0)[0] for s in(.945,.70,.42)];m.tube(p,[.036,.042,.046],LOGD,6)
    return A,B
def mud(m,x0,x1,z,y0,y1,rg,col=None,rail=True): # clay on wattle between posts, stones in clay at the foot
    if x1-x0<.05:return
    c=col or '#b6a68c';m.box(x0,y0,z-.055,x1,y1,z+.055,(EARTHW,lin(c)*rg.uniform(.92,1.06)),0,.6 if not m.lod else 2);f=y0+.36;m.box(x0,y0-.05,z-.10,x1,f,z+.10,(EARTHW,'#8f7c64'),.03 if not m.lod else 0,.5)
    if not m.lod:
        O=[(rg.uniform(x0+.08,x1-.08),rg.uniform(y0+.05,f-.06),z+s*.085) for _ in range(int((x1-x0)*7)) for s in(1,-1)]
        def peb(q):q.push(0,0,0,0,PI/2);q.lathe([(0,-.03),(.055,-.02),(.075,0),(.055,.03),(0,.045)],(GRAN,'#ffffff'),7);q.pop()
        m.scatter(proto(peb,'wpeb'),np.array([(rotm(0,0,rg.uniform(0,6)) if o[2]>z else rotm(PI,0,rg.uniform(0,6)))@np.diag([rg.uniform(.8,1.7),rg.uniform(.6,1.1),1]) for o in O]),np.array(O),tint=.2,cols=[lin('#a49a88')]*len(O))
        if rail:m.box(x0,y1-.52,z-.062,x1,y1-.44,z+.062,LOGD,.008,.7,ax=0)
def cho(lod,seed,X,d,st,furn=None,part=(),b=.30,hc=2.08,R=1.35,col='#b0955c',paper=(),ov=.66,maru=(),solidf=(),pre=None): # thatched house of posts and clay walls. st(side,i) -> what fills a bay
    m=Mesh(seed,lod);rg=m.rg;X=np.array(X,float);w=X[-1]-X[0];Z=(-d/2,d/2);yc=b+hc;px,pz=w/2+.42,d/2+.46;r=.075
    for a,L,o in((0,px,pz),(PI,px,pz),(PI/2,pz,px),(-PI/2,pz,px)): # footing of field stones
        m.push(0,0,0,a)
        if lod:m.box(-L,-.7,o-.4,L,b,o,(GRAN,'#8f8574'),0,3)
        else:[crs(m,-L,L,y0,y1,o+dz,rg,None,.24,.58,.34,rg.choice(['#a49a88','#958b7a','#b0a693']),.03) for y0,y1,dz in((b-.17,b-.005,0),(b-.36,b-.17,.02),(b-.78,b-.36,.05))]
        m.pop()
    m.quad([-px+.1,b-.012,pz-.1],[px-.1,b-.012,pz-.1],[px-.1,b-.012,-pz+.1],[-px+.1,b-.012,-pz+.1],(EARTH2,'#b5a084'),seg=.7 if not lod else 3);m.floor(-px,-pz,px,pz,b)
    for x in X:
        for z in Z:m.tube([[x+rg.normal(0,.008),b-.02,z],[x+rg.normal(0,.012),b+hc*.5,z+rg.normal(0,.008)],[x,yc,z]],[r*1.06,r,r*.95],LOG,9 if not lod else 5,seg=.8);m.box(x-.15,b-.12,z-.15,x+.15,b+.05,z+.15,(GRAN,'#a8a090'),.03 if not lod else 0,.4)
        m.tube([[x,yc+.02,-d/2-.2],[x,yc+.05,0],[x,yc+.02,d/2+.2]],.085,LOGD,8 if not lod else 5,seg=1.)
    for z in Z:m.tube([[-w/2-.35,yc+.11,z],[w/2+.35,yc+.11,z]],.075,LOGD,8 if not lod else 5,seg=1.)
    T_=dict(M=lambda *a:None)
    def opening(x0,x1,z,o0,o1,y1,yo=None,sill=None): # wall round an opening
        mud(m,x0,o0-.07,z,b,yc,rg);mud(m,o1+.07,x1,z,b,yc,rg);m.box(o0-.08,y1+.06,z-.055,o1+.08,yc,z+.055,(EARTHW,'#b6a68c'),0,1.)
        if sill:mud(m,o0-.07,o1+.07,z,b,sill-.07,rg,rail=False)
    for sd,(a,E,off) in enumerate(sides(X,np.array(Z),w,d)):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=st('FBRL'[sd],i);x0,x1=E[i]+r*.55,E[i+1]-r*.55;c=(x0+x1)/2
            if q in(None,'O'):continue
            if q=='M':mud(m,x0,x1,off,b,yc,rg);m.solid(x0,off-.09,x1,off+.09,b-1,yc);continue
            if q in'Dd':
                ww=.98 if q=='D' else .62;y0,y1=b+.34,b+1.74;opening(x0,x1,off,c-ww/2,c+ww/2,y1,sill=y0)
                if q=='D' and not lod:Hs.door2(m,c-ww/2,c+ww/2,y0,y1,off,0)
                elif not lod:m.box(c-ww/2-.06,y0-.06,off-.05,c+ww/2+.06,y0,off+.05,LOGD,.006);m.box(c-ww/2-.06,y1,off-.05,c+ww/2+.06,y1+.06,off+.05,LOGD,.006);[m.box(e-.03,y0,off-.05,e+.03,y1,off+.05,LOGD,.006) for e in(c-ww/2-.03,c+ww/2+.03)];Hs.leaf(m,c-ww/2,y0,c+ww/2,y1,off)
                else:m.box(c-ww/2,y0,off-.06,c+ww/2,y1,off+.06,(HANJI,'#e2d8c0'),0,1)
                m.solid(x0,off-.09,x1,off+.09,b-1,yc)
            elif q=='E': # paper door with both leaves standing open
                y0,y1,h=b+.34,b+1.90,.51;opening(x0,x1,off,c-h,c+h,y1,sill=y0);m.box(c-h-.06,y0-.06,off-.05,c+h+.06,y0,off+.05,LOGD,.006);m.box(c-h-.06,y1,off-.05,c+h+.06,y1+.06,off+.05,LOGD,.006);[m.box(e-.03,y0,off-.05,e+.03,y1,off+.05,LOGD,.006) for e in(c-h-.03,c+h+.03)]
                for s in(-1,1):m.push(c+s*h,0,off+.05,s*2.0);Hs.leaf(m,*((.0,y0+.01,h-.01) if s<0 else(-h+.01,y0+.01,.0)),y1-.01,0) if not lod else m.box(*((.0,y0,-.015,h,y1,.015) if s<0 else(-h,y0,-.015,0,y1,.015)),(HANJI,'#e2d8c0'),0,1);m.pop()
                m.solid(x0,off-.09,c-h,off+.09,b-1,yc);m.solid(c+h,off-.09,x1,off+.09,b-1,yc)
            elif q=='W':
                y0,y1=b+.95,b+1.45;opening(x0,x1,off,c-.3,c+.3,y1,sill=y0);m.box(c-.36,y0-.06,off-.06,c+.36,y0,off+.06,LOGD,.006);m.box(c-.36,y1,off-.06,c+.36,y1+.06,off+.06,LOGD,.006);[m.box(c-.27+k*.108,y0,off-.02,c-.24+k*.108,y1,off+.02,LOGD,.004) for k in range(6) if not lod];m.solid(x0,off-.09,x1,off+.09,b-1,yc)
            elif q in('K','k'): # plank doors of the kitchen, one leaf open
                ww=min(1.5,x1-x0-.3);y1=b+1.84;opening(x0,x1,off,c-ww/2,c+ww/2,y1);[m.box(e-.05,b,off-.07,e+.05,y1,off+.07,LOGD,.008) for e in(c-ww/2-.03,c+ww/2+.03)];m.box(c-ww/2-.1,y1,off-.07,c+ww/2+.1,y1+.09,off+.07,LOGD,.008,.6,ax=0)
                for s in(-1,1):
                    op=q=='K' and s>0;h=ww/2;m.push(c+s*h,b+.05,off,(-1.75 if s>0 else 0) if op else 0);m.box(*sorted((0,-s*(h-.008)))[:1],0,-.018,sorted((0,-s*(h-.008)))[1],y1-b-.06,.018,(PLANK,'#8f7552'),.004,.6,ax=1);[m.box(*sorted((-s*.03,-s*(h-.04)))[:1],yy,.018,sorted((-s*.03,-s*(h-.04)))[1],yy+.07,.045,LOGD,.004) for yy in(.3,1.3)];m.pop()
                m.solid(x0,off-.09,c-ww/2 if q=='K' else x1,off+.09,b-1,yc);q=='K' and (m.solid(c+ww/2,off-.09,x1,off+.09,b-1,yc),m.solid(c-ww/2,off-.05,c-.02,off+.05,b-1,yc))
            elif q=='P': # boards set in a groove, shop shut
                k=int((x1-x0)/.24);[m.box(x0+j*(x1-x0)/k+.004,b+.06,off-.02+.006*(j%2),x0+(j+1)*(x1-x0)/k-.004,yc-.16,off+.02+.006*(j%2),(PLANK,lin('#94795a')*rg.uniform(.85,1.1)),.003,.8,ax=1) for j in range(k)] if not lod else m.box(x0,b,off-.02,x1,yc,off+.02,(PLANK,'#94795a'),0,1);m.box(x0,b,off-.05,x1,b+.07,off+.05,LOGD,.006);m.box(x0,yc-.18,off-.05,x1,yc-.08,off+.05,LOGD,.006);m.solid(x0,off-.06,x1,off+.06,b-1,yc)
        m.pop()
    for i,door in part: # clay partition, with or without a doorway
        m.push(X[i],0,0,PI/2)
        if door:mud(m,-d/2+r,-.45,0,b,yc,rg);mud(m,.45,d/2-r,0,b,yc,rg);m.box(-.45,b+1.75,-.05,.45,yc,.05,(EARTHW,'#b6a68c'),0,1);m.solid(-d/2,-.08,-.45,.08,b-1,yc);m.solid(.45,-.08,d/2,.08,b-1,yc)
        else:mud(m,-d/2+r,d/2-r,0,b,yc,rg);m.solid(-d/2,-.08,d/2,.08,b-1,yc)
        m.pop()
    for i,j in paper:m.box(X[i]+.1,b-.1,-d/2+.09,X[j]-.1,b+.30,d/2-.09,(HANJI,'#cfae6c'),.01 if not lod else 0,1.);m.floor(X[i]+.1,-d/2+.09,X[j]-.1,d/2-.09,b+.30)
    for i,j in maru: # narrow wooden step in front of the rooms
        for k in range(4):m.box(X[i]+.05,b+.24,d/2+.08+k*.125,X[j]-.05,b+.28,d/2+.198+k*.125,BD,.004,.7,ax=0)
        for x_ in np.linspace(X[i]+.2,X[j]-.2,2+(j-i)):m.box(x_-.05,b-.02,d/2+.42,x_+.05,b+.24,d/2+.54,LOGD,.008)
        m.floor(X[i],d/2,X[j],d/2+.58,b+.28);x_=(X[i]+X[j])/2;m.box(x_-.4,b-.4,d/2+.60,x_+.4,b+.02,d/2+.95,(GRAN,'#a49a88'),.04,.5);m.floor(x_-.4,d/2+.5,x_+.4,d/2+.95,b+.02)
    thatch(m,w,d,yc-.02,R,ov,None,col)
    for s in(1,-1): # clay under the ends of the roof
        m.push(s*w/2,0,0,PI/2);m.poly([(-d/2,yc),(d/2,yc),(d/2*.55,yc+R*.36),(0,yc+R*.50),(-d/2*.55,yc+R*.36)],.09,(EARTHW,'#ab9a80'),0);m.pop()
    if furn and not lod:furn(m,X,d,b)
    if lod:[m.box(X[i]+.2,b,-.2,X[i+1]-.2,b+.5,d/2-.2,(GLAZE,'#a08c68'),0,1) for i in range(len(X)-1) if st('F',i)=='O']
    return m
# ---- goods
def rows_(m,pr,P,M,cols,t=.12):
    if len(P):m.scatter(pr,np.array(M),np.array(P),tint=t,cols=[lin(c) if isinstance(c,str) else c for c in cols])
FI=proto(Go.fish,'fish');CRO='#b8964c';HER='#a4a9a8';COD='#a39474';MUL='#8d9298';DRY='#c4ab7c';SNP='#b86a58'
def lay(m,x0,x1,z0,z1,y,col,s=1.,dx=.105,dz=.37,a=0,ny=1): # fish laid side by side
    rg=m.rg;P=[];M=[];C=[];dx,dz=dx*s,dz*s
    for k in range(ny):
        for x in np.arange(x0+dx*.6+(k%2)*dx*.4,x1-dx*.4,dx):
            for z in (z0+(z1-z0)*(np.arange(max(1,round((z1-z0)/dz)))+.5)/max(1,round((z1-z0)/dz))):P.append((x,y+.022*s+k*.038*s,z));M.append(rotm(a+rg.normal(0,.07),PI/2+rg.normal(0,.03),PI/2 if 0 else 0)*s);C.append(lin(col)*rg.uniform(.85,1.15))
    rows_(m,FI,P,M,C)
def hang_(m,x0,x1,y,z,col,s=1.,dx=.10): # fish hung by the head along a pole
    rg=m.rg;X=np.arange(x0+.05,x1-.04,dx*s);rows_(m,FI,[(x,y-.20*s-.02,z+rg.normal(0,.012)) for x in X],[rotm(PI/2+rg.normal(0,.25),rg.normal(0,.05),0)*s for x in X],[lin(col)*rg.uniform(.85,1.15) for x in X])
def dureum(m,x,y,z,n=10,col=CRO,s=.72): # croakers tied by twenties to a straw rope
    P=[];M=[];rg=m.rg
    for i in range(n):
        for e in(1,-1):P.append((x+e*.03,y-.10-i*.075*s/.72,z+e*.012));M.append(rotm(0 if e>0 else PI,0,-1.15+rg.normal(0,.05))*s)
    rows_(m,FI,P,M,[lin(col)*rg.uniform(.85,1.12) for _ in P]);m.tube([[x,y,z],[x,y-.14-n*.075*s/.72,z]],.011,RP,5)
def crate(m,x,z,y,w=.8,d=.5,h=.10,mat=(PLANK,'#a48a64')):Go.tray(m,x-w/2,x+w/2,z-d/2,z+d/2,y,h,mat)
def bench(m,x0,x1,z0,z1,h,y=0,leg=True): # low board to sell from
    n=max(2,int((z1-z0)/.2));[m.box(x0,y+h-.035,z0+k*(z1-z0)/n+.003,x1,y+h,z0+(k+1)*(z1-z0)/n-.003,BD,.004,.7,ax=0) for k in range(n)];[m.box(x-.035,y,z-.035,x+.035,y+h-.035,z+.035,LOGD,.006) for x in np.linspace(x0+.1,x1-.1,max(2,int((x1-x0)/1.3)+1)) for z in(z0+.08,z1-.08)];m.solid(x0,z0,x1,z1,y-.3,y+h)
def heapb(m,x,z,r,h,y,c,mat=GLAZE):Go.basket(m,x,z,r,h,y,(mat,c))
def fbask(m,x,z,r,h,y,c,s=.42,n=26): # basket heaped with small fish
    rg=m.rg;Go.basket(m,x,z,r,h,y,(GLAZE,'#6a675c'));a=rg.uniform(0,6.28,n);q=r*.80*np.sqrt(rg.uniform(0,1,n));rows_(m,FI,[(x+q[i]*math.cos(a[i])*.85,y+h*(1.13-.22*(q[i]/r)**2)+rg.uniform(0,.03),z+q[i]*math.sin(a[i])*.85) for i in range(n)],[rotm(rg.uniform(0,6.28),PI/2+rg.normal(0,.12),0)*s*r/.27 for _ in range(n)],[lin(c)*rg.uniform(.8,1.2) for _ in range(n)])
def grain(q):q.box(-.5,0,-.5,.5,.001,.5,(CLOTH,'#fff'),0,1)
def mal(m,x,z,y,c='#ece5d2',s=.17): # square measure heaped with grain
    w=(FINE,'#b08a5c');m.box(x-s,y,z-s,x+s,y+s*1.1,z+s,w,.006,.4);m.lathe([(s*.92,0),(s*.6,s*.32),(0,s*.52)],(EARTH2 if 0 else CLOTH,c),14,x,y+s*1.1,z)
def paste(m,x,z,h,y,c):Go.jar(m,x,z,h,y,lid=False);m.lathe([(h*.27,0),(h*.15,.012),(0,.016)],(GLAZE,c),16,x,y+h*.93,z)
def shoe(q): # straw shoe
    t=np.linspace(0,2*PI,13);q.tube(np.c_[np.cos(t)*.038*(1-.15*np.sin(t)),.012+0*t,np.sin(t)*.12],.012,(MAT,'#ffffff'),5,cap=False);q.box(-.034,.0,-.11,.034,.014,.11,(MAT,'#e8e0d0'),.004,.4);[q.tube([[-.036,.015,z],[0,.055,z+.01],[.036,.015,z]],.008,(MAT,'#ffffff'),4,cap=False) for z in(.10,.075,.05)];q.tube([[-.036,.014,-.02],[-.034,.05,-.09],[.034,.05,-.09],[.036,.014,-.02]],.007,(MAT,'#ffffff'),4,cap=False)
def shoes(m,x0,x1,z,y,n=3):
    P=[];M=[];rg=m.rg
    for x in np.arange(x0+.06,x1-.05,.115):
        for k in range(n):P.append((x,y,z+k*.27));M.append(rotm(rg.normal(0,.06)))
    rows_(m,proto(shoe,'jipsin'),P,M,[lin('#d2b87c')]*len(P))
def coil(m,x,z,y,r=.2,k=5,c='#c2a468'):[m.tube(np.c_[x+np.cos(t)*(r-.01*(i%2)),np.full(17,y+.018+i*.032),z+np.sin(t)*(r-.01*(i%2))],.018,(MAT,c),6,cap=False) for i in range(k) for t in(np.linspace(0,2*PI,17),)]
def matr(m,x0,x1,z,y,n=4,c='#d8c08a'):
    for i in range(n):m.tube([[x0+m.rg.normal(0,.03),y+.085+.15*(i%2 if n>2 else 0)*.95,z+.17*(i//2)+.085*(i%2)],[x1+m.rg.normal(0,.03),y+.085+.15*(i%2 if n>2 else 0)*.95,z+.17*(i//2)+.085*(i%2)]],.082,(MAT,c),12)
def bowls(m,x,z,y,n=6,r=.085,c='#d8dcd4'):
    for i in range(n):m.lathe([(r*.45,0),(r*.5,.012),(r*.8,.035),(r,.062),(r*.97,.062),(r*.72,.035),(0,.018)],(GLAZE,c),14,x+m.rg.normal(0,.002),y+i*.026,z)
# Leaves are sheets over a bent midrib: rows along it, points across it. LEAVES remembers where the sheets of a part begin, for the lighter copies of the web page (street_web.py)
LEAVES={};A6=[-1,-.52,-.11,.11,.52,1];LK=dict(c=([0,.18,.38,.58,.76,.91,1],[.26,.46,.78,.98,.95,.62,0],A6),r=([0,.22,.38,.55,.70,.86,1],[.10,.62,.42,1.,.68,.90,0],[-1,0,1]),d=([0,.22,.45,.66,.85,.95,1],[.30,.64,.93,1.,.76,.46,0],A6)) # cabbage, radish, a single fallen leaf: rows, widths, points across
def leaf(q,part,kind,P,s,W,col,rib,ph=0.,cup=.3,ruf=.10,thick=.0006): # P: three points of the midrib, s: direction across, rib: colour of the midrib, brightest at the stalk
    V,B,U=LK[kind];U=np.array(U,float);k=len(U);V=np.array(V)[:,None];P=np.asarray(P,float);C=(1-V)**2*P[0]+2*V*(1-V)*P[1]+V*V*P[2];D=2*(1-V)*(P[1]-P[0])+2*V*(P[2]-P[1]);s=np.asarray(s,float)/np.linalg.norm(s);N=np.cross(D,s);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    w=np.array(B)[:,None]*W;G=C[:,None]+s*(U*w)[...,None]+N[:,None]*((cup*U*U*w)+ruf*W*np.abs(U)**1.5*(w>0)*np.sin(ph+V*11+(U>0)*2.1))[...,None];R=len(V)
    I=np.arange(R*k).reshape(R,k);T=np.concatenate([np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:]],-1).reshape(-1,3),np.stack([I[:-1,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,3)]);G=G.reshape(-1,3);f=np.cross(G[T[:,1]]-G[T[:,0]],G[T[:,2]]-G[T[:,0]]);n=np.zeros_like(G)
    for i in range(3):np.add.at(n,T[:,i],f)
    n[-k:]=n[-k:].sum(0);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;m=np.clip(1.12-np.abs(U)*2.6,0,1)*(1-V)**1.4+.75*np.clip(.24-V,0,1)/.24;m=np.clip(m,0,1).reshape(-1,1);t=lin(col)*(1-m)*(.86+.14*np.repeat(V,k,1).reshape(-1,1))+lin(rib)*m;uv=np.stack([(U*w).reshape(-1),np.repeat(V,k,1).reshape(-1)*np.linalg.norm(P[2]-P[0])],-1)*2
    LEAVES.setdefault(part,[]).append((q.k,kind)) if (q.k,kind) not in LEAVES.get(part,[]) else 0;q.add(G,n,uv,T,(CLOTH,'#ffffff'),tint=t);q.add(G-n*thick,-n,uv,T,(CLOTH,'#ffffff'),tint=t*.93)
def radish(q):
    q.lathe([(0,.0),(.012,.03),(.034,.10),(.046,.22),(.040,.29),(.02,.31),(0,.312)],(GLAZE,'#efeee2'),9);r=np.random.default_rng(1)
    for i in range(7):a=i*2.4;d=np.array([math.cos(a),0,math.sin(a)]);o=.05+.022*(i%4);h=.21+.03*(i%3);leaf(q,'radish','r',[d*.008+[0,.300,0],d*o*.5+[0,.31+h*.62,0],d*(o+.075)+[0,.31+h,0]],[-d[2],0,d[0]],.032+.004*(i%2),['#54762f','#658a3a','#486a2a'][i%3],'#c2cc90',i*1.7,.25,.16)
def cabb(q): # an open head, as cabbages were then: the outer leaves lie back, the inner ones stand
    r=np.random.default_rng(5);q.lathe([(.021,0),(.025,.010),(.021,.026)],(CLOTH,'#d9dabb'),7);q.lathe([(.021,.001),(0,.004)][::-1],(CLOTH,'#c9c49c'),7)
    for i in range(13):
        a=i*2.4;d=np.array([math.cos(a),0,math.sin(a)]);t=(i/12)**.8;h=.265-.045*t+.02*r.random();o=.045+.085*t;leaf(q,'cabb','c',[d*.018,d*(.050+.045*t)+[0,h*.55,0],d*o+[0,h,0]],[-d[2],0,d[0]],.052+.016*t,['#c3cb84','#a5b963','#86a24b','#6d8c3c'][min(3,int(t*4))],'#eef0d6',i*2.1,-.30+.34*t,.13)
def veg_(m,x0,x1,z0,z1,y,what='r',ny=1):
    rg=m.rg;P=[];M=[]
    for j in range(ny):
        for x in np.arange(x0+.08,x1-.05,.10 if what=='r' else .21):
            for z in np.arange(z0+.05,z1-.3,.5 if what=='r' else .32):P.append((x,y+.05+.08*j,z));M.append(rotm(rg.normal(0,.12),PI/2-.05,rg.uniform(0,6)))
    rows_(m,proto(radish if what=='r' else cabb,'radish' if what=='r' else 'cabb'),P,M,[lin('#ffffff')]*len(P),.16)
def seaw(m,x,z,y,n=9): # dried laver and kelp in flat bundles
    for i in range(n):m.push(x,y+i*.022,z,m.rg.normal(0,.05));m.box(-.23,0,-.15,.23,.019,.15,(GLAZE,['#1f2a22','#262a20','#1a2220'][i%3]),.004,.3);m.pop()
# ---- shops and houses of the market
OP3=lambda a:(lambda s,i:a[i] if s=='F' else 'M')
def f_fish(m,X,d,b): # fresh fish on boards, big ones hung, scales
    bench(m,X[0]+.15,X[1]-.15,.35,1.15,.46,b);lay(m,X[0]+.2,X[1]-.2,.38,1.12,b+.46,CRO,1.05);bench(m,X[1]+.15,X[2]-.15,.55,1.25,.46,b);lay(m,X[1]+.2,X[1]+1.1,.58,1.24,b+.46,HER,1.2);lay(m,X[1]+1.12,X[2]-.18,.58,1.24,b+.46,SNP,1.25)
    for x in(X[0]+.1,X[1]+.1):m.tube([[x,b+1.72,-.2],[x+(X[1]-X[0])-.2,b+1.72,-.2]],.025,LOG,7)
    hang_(m,X[0]+.2,X[1]-.2,b+1.72,-.2,DRY,1.5,.13);hang_(m,X[1]+.2,X[2]-.2,b+1.72,-.2,COD,2.0,.14);[paste(m,X[2]+.45+i*.62,-.75,.6+.05*i,b,c) for i,c in enumerate(('#8a4a34','#a05a44'))];fbask(m,X[2]+.5,.5,.28,.24,b,MUL);fbask(m,X[2]+1.2,.6,.26,.22,b,HER,.34,34);crate(m,X[0]+1.1,-1.0,b,.9,.5,.2);lay(m,X[0]+.7,X[0]+1.5,-1.22,-.8,b+.06,MUL,1.0);Go.coins if 0 else None;seaw(m,X[2]+1.75,-.9,b,12)
def f_dry(m,X,d,b): # dried and salted fish
    for z in(-.75,-.25,.25):m.tube([[X[0]+.1,b+1.74,z],[X[2]-.1,b+1.74,z]],.025,LOG,7);hang_(m,X[0]+.18,X[2]-.18,b+1.74,z,[DRY,'#b59a68','#cdb98c'][int(z*2+1.5)],1.15)
    [dureum(m,X[0]+.3+i*.36,b+1.80,d/2-.14) for i in range(10)];bench(m,X[0]+.15,X[2]-.15,.55,1.15,.42,b);[lay(m,X[0]+.2+i*1.05,X[0]+1.2+i*1.05,.57,1.14,b+.42,c,.95,ny=3) for i,c in enumerate((DRY,'#b8a070',CRO,'#c0b08c'))]
    [paste(m,X[2]+.45+(i%3)*.58,-.9+.62*(i//3),.62-.06*(i//3),b,c) for i,c in enumerate(('#7a3a2a','#8c5a48','#b09a88','#a0402c','#6a4034','#c0a894'))];seaw(m,X[2]+.5,.75,b,14);seaw(m,X[2]+1.1,.78,b,8);sacks(m,X[2]+1.0,.2,b,1,1,2) if 0 else None
def f_rice(m,X,d,b):
    sacks(m,X[0]+.55,-1.0,b,2,1,4);sacks(m,X[1]+.55,-1.0,b,2,1,3);[(heapb(m,X[0]+.4+i*.62,.55,.27,.26,b,c,CLOTH),mal(m,X[0]+.4+i*.62,1.02,b,c)) for i,c in enumerate(('#efe9da','#e2d6b0','#8a4a3a','#c9b078','#3a3230','#d8c890'))];Go.desk(m,X[2]+.9,-.2,0,b+.30);Hs.lampstand(m,X[2]+1.8,-.8,b+.30)
def f_cloth(m,X,d,b): # plain cotton, hemp and ramie, straw shoes, hats
    bench(m,X[0]+.12,X[2]-.12,.25,1.1,.46,b);Go.stacks(m,X[0]+.25,X[2]-.25,.5,b+.46,['#ece6d6','#e2d8c0','#cdbf9c','#dccfae','#f0ece0'],hi=(3,7));Go.stacks(m,X[0]+.25,X[2]-.25,.86,b+.46,['#ece6d6','#8fa0b8','#cdbf9c','#e8e2d2'],hi=(1,4));m.tube([[X[0]+.1,b+1.7,-.6],[X[2]-.1,b+1.7,-.6]],.022,LOG,7);Go.onrail(m,X[0]+.3,X[2]-.3,b+1.7,-.6,['#ece6d6','#d8ccb0','#7f90a8','#e6dcc4'],1.2)
    shoes(m,X[2]+.15,X[3]-.2,.45,b+.02,3);coil(m,X[2]+.5,-.8,b);coil(m,X[2]+1.05,-.85,b,.22,4);matr(m,X[2]+.2,X[3]-.4,-.45,b,3)
def f_pot(m,X,d,b): # brown jars, bowls, salt
    [Go.jar(m,X[0]+.42+(i%4)*.62,-.95+.62*(i//4),.72-.07*(i%4)-.1*(i//4),b) for i in range(12)];bench(m,X[1]+1.0 if 0 else X[1]+.7,X[2]-.12,.3,1.1,.44,b);[bowls(m,X[1]+.9+(i%6)*.2,.5+.22*(i//6),b+.44,3+(i*7)%5,.08,['#d8dcd4','#cdd4cc','#e4e2d6'][i%3]) for i in range(18) if X[1]+.9+(i%6)*.2<X[2]-.2];sacks(m,X[2]+.55,-.9,b,2,1,3,'#e6e0d0');heapb(m,X[2]+.5,.3,.3,.26,b,'#f4f4f0',CLOTH);mal(m,X[2]+1.15,.35,b,'#f4f4f0')
def f_tav(m,X,d,b): # tavern: hearth, jars of rice beer, a shelf of bowls, a room for guests
    stove(m,X[0]+1.75,-d/2+.80,b,m.rg);[Go.jar(m,X[1]+.55+i*.66,-d/2+.5,.8-.06*i,b) for i in range(3)];Go.shelf(m,X[1]+.2,X[2]-.25,-d/2+.12,-d/2+.42,(b+1.15,b+1.5),b+.9,b+1.6);[bowls(m,X[1]+.35+i*.2,-d/2+.27,b+1.15,2+i%4,.08) for i in range(8)];[bowls(m,X[1]+.4+i*.22,-d/2+.27,b+1.5,2+(i*3)%4,.095,'#b08a58') for i in range(7)]
    bench(m,X[1]+.2,X[2]-.2,.75,1.2,.72,b);bowls(m,X[1]+.5,.98,b+.72,5);bowls(m,X[1]+.75,1.0,b+.72,3);m.lathe([(0,.0),(.10,.0),(.15,.12),(.13,.22),(.06,.29),(.05,.33),(.065,.35),(0,.35)],(GLAZE,'#4a2c1a'),16,X[1]+1.25,b+.72,.95);heapb(m,X[1]+1.75,.97,.16,.12,b+.72,'#a03c22')
    k=b+.313;Hs.soban(m,X[2]+1.1,.2,k,.2);mats(m,[(X[2]+1.1,-.55),(X[2]+1.9,.4)],k);Hs.lampstand(m,X[3]-.4,-.9,k);Go.lamp(m,(X[1]+X[2])/2,b+1.95,.1,.5) if not m.lod else 0
def f_home(m,X,d,b):
    stove(m,X[0]+1.75 if X[1]-X[0]>3 else X[0]+1.3,-d/2+.80,b,m.rg) if X[1]-X[0]>2.9 else (m.push(X[0]+1.2,0,-d/2+.7),m.box(-.9,b,-.5,.9,b+.6,.5,(EARTHW,'#a89478'),.05,.5),m.lathe([(0,.62),(.30,.66),(.40,.74),(.47,.75),(.40,.60),(0,.5)],(BRONZE,'#3a3634'),18,0,b,0),m.box(-.2,b,.47,.2,b+.32,.51,(STONE,'#181412'),.02),m.solid(-.9,-.5,.9,.5,b-.3,b+.7),m.pop());k=b+.313
    Hs.quilt(m,X[1]+.7,k,-d/2+.4,0,['#8a8f9a','#c8b890']);Hs.lampstand(m,X[1]+.35,.7,k);Hs.soban(m,X[2]+.9,.0,k,.1,0) if len(X)>3 else 0;Go.jar(m,X[0]+.4,d/2-.6,.62,b)
XS=[-3.9,-1.35,1.35,3.9];XL=[-4.2,-.95,1.6,4.2]
def hsa(lod):return cho(lod,1021,XS,2.7,OP3('OOO'),f_fish,part=((2,1),),col='#ab9260')
def hsb(lod):return cho(lod,1022,XS,2.7,OP3('OOO'),f_dry,part=((2,1),),col='#a08c62')
def hsc(lod):return cho(lod,1023,XS,2.7,OP3('OOD'),f_rice,part=((2,0),),paper=((2,3),),maru=((2,3),),col='#b89c60')
def hsd(lod):return cho(lod,1024,XS,2.7,OP3('OOO'),f_cloth,part=((2,1),),col='#a4906a')
def hse(lod):return cho(lod,1025,XS,2.7,OP3('OOP'),f_pot,col='#b0955c')
def hst(lod): # tavern with its strainer basket on a pole and a lantern
    m=cho(lod,1026,XL,3.0,lambda s,i:{'F':['K','O','D']}.get(s,['M','d','W'] if s=='B' else ['M'])[i],f_tav,part=((1,1),(2,0)),paper=((2,3),),maru=((2,3),),col='#ac9460')
    x,z=-.6,3.1;m.tube([[x,-.4,z],[x+.04,2.6,z],[x,5.1,z]],[.05,.042,.03],LOG,8);m.tube([[x,4.85,z],[x+.75,4.95,z]],.022,LOG,6);m.lathe([(.15,0),(.17,.2),(.15,.5),(.10,.62),(0,.64)],(MAT,'#c0a060'),16,x+.68,4.22,z);m.solid(x-.06,z-.06,x+.06,z+.06,-1,4)
    m.push(x+.02,2.9,z+.24);m.tube([[0,.62,-.2],[0,.62,.02]],.012,LOG,5);m.lathe([(.12,.0),(.13,.0),(.19,.12),(.19,.36),(.13,.48),(0,.48)],(GLOW,'#f6e6c0'),14);[m.lathe([(.135,y0),(.142,y0+.015),(.135,y0+.03)],LOGD,14) for y0 in(.0,.46)];m.push(0,.24,.197);lab(m,'酒',.20);m.pop();m.pop();m.lamps.append([x+.02,2.84,z+.24,55.]) if not lod else 0;return m
def lab(m,ch,h): # one drawn character or board from the second art sheet
    key='s:'+ch
    if key in AR:u0,v0,u1,v1=AR[key];r=(u1-u0)*2048/((v1-v0)*1036);w=h*r;art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],key,seg=9)
def hha(lod):return cho(lod,1031,[-3.7,-1.1,1.3,3.7],2.7,lambda s,i:{'F':['K','D','D'],'B':['M','W','M']}.get(s,['M'])[i],f_home,part=((1,0),(2,0)),paper=((1,2),(2,3)),maru=((1,3),),col='#a89262')
def hhb(lod):return cho(lod,1032,[-2.5,.1,2.5],2.6,lambda s,i:{'F':['K','d'],'B':['M','M']}.get(s,['M'])[i],f_home,part=((1,0),),paper=((1,2),),col='#9c8a66',R=1.2)
def hhc(lod):return cho(lod,1033,[-3.6,-1.1,1.1,3.6],2.7,lambda s,i:{'F':['D','D','K'],'B':['W','M','M']}.get(s,['M'])[i],lambda m,X,d,b:(Hs.quilt(m,X[0]+.8,b+.313,-.9,0,['#7a8aa0','#d0c4a8']),Go.jar(m,X[3]-.5,-.8,.7,b),Go.jar(m,X[3]-1.1,-.85,.6,b)),part=((1,0),(2,0)),paper=((0,1),(1,2)),maru=((0,2),),col='#b49a62')
def wpo(lod): # post of the seventh night patrol: one open bay, bench, clappers, staves, name board
    def f(m,X,d,b):
        bench(m,X[0]+.2,X[1]-.2,-.95,-.15,.42,b);m.box(X[0]+.25,b+.42,-.9,X[1]-.25,b+.44,-.2,(MAT,'#d8c48c'),.004,.4);[m.tube([[X[1]-.35-.13*i,b,.75],[X[1]-.25-.12*i,b+1.9,1.05]],.017,(FINE,'#8a6038'),6) for i in range(4)]
        for s in(1,-1):m.box(-.35+s*.05-.025,b+.45,-.6,-.35+s*.05+.025,b+.49,-.3,(FINE,'#b89a68'),.006)
        Go.brazier(m,-.6,.4,b);Go.lamp(m,.1,b+1.75,.1,.4) if not m.lod else 0
    m=cho(lod,1034,[-1.35,1.35],2.4,lambda s,i:'O' if s=='F' else 'M',f,R=1.05,col='#a89262',ov=.6);y=.30+2.08-.02
    m.push(0,y+.02,1.42,0,.16);m.box(-.52,-.20,-.03,.52,.20,-.004,(PLANK,'#5a4632'),.008);lab(m,'七牌',.34);m.pop();m.tube([[1.75,-.3,1.9],[1.75,2.6,1.9]],[.045,.035],LOG,7);m.tube([[1.75,2.5,1.9],[1.75,2.5,2.25]],.018,LOG,5);m.lathe([(.10,.0),(.11,.0),(.14,.07),(.14,.26),(.10,.33),(0,.33)],(GLOW,'#f6e6c0'),12,1.75,2.02,2.2);m.lathe([(0,.37),(.04,.36),(.12,.33)],(FINE,'#2a2220'),10,1.75,2.02,2.2);m.lamps.append([1.75,1.95,2.2,50.]) if not lod else 0;m.solid(1.69,1.84,1.81,1.96,-1,2.5);return m
# ---- stalls. Mat or cloth on poles, the goods on boards and on the ground
def awn(m,w,d,h0,h1,kind,col): # poles and a sagging cover, front lower
    rg=m.rg;P=[(-w/2,d/2,h0),(w/2,d/2,h0),(w/2,-d/2,h1),(-w/2,-d/2,h1)]
    for x,z,y in P:m.tube([[x*1.03,-.35,z*1.03],[x+rg.normal(0,.02),y*.5,z],[x,y+.10,z]],[.036,.032,.026],LOG,7,seg=.8);m.solid(x-.04,z-.04,x+.04,z+.04,-1,2)
    for a,b in((0,1),(3,2),(0,3),(1,2)):m.tube([[P[a][0]*1.08,P[a][2]+.02,P[a][1]*1.02],[P[b][0]*1.08,P[b][2]+.02,P[b][1]*1.02]],.024,LOG,6)
    n=11 if not m.lod else 4;u=np.linspace(0,1,n);X,V=np.meshgrid(u,u,indexing='ij');sag=.10 if kind=='mat' else .20;Y=h1+.05+(h0-h1)*V-sag*np.sin(X*PI)*np.sin(V*PI)+.03*np.sin(X*9+V*4);G=np.stack([-w/2-.22+(w+.44)*X+.03*np.sin(V*8),Y,-d/2-.18+(d+.46)*V+.03*np.sin(X*7)],-1);mt=(MAT,col) if kind=='mat' else (CLOTH,col);sc=.7 if kind=='mat' else .45;U=np.stack([X*w,V*d],-1)/sc;m.grid(G,U,mt);Q=G.copy();Q[...,1]-=.012;m.grid(Q,U,mt,N=np.tile([0,-1.,0],(n,n,1)))
    if kind=='mat' and not m.lod:[m.tube([G[i,0]+[0,.03,0],G[i,n//2]+[0,.03,0],G[i,-1]+[0,.03,0]],.014,LOG,5) for i in range(0,n,2)]
def stall(seed,w,d,h0,h1,kind,col,goods,box=None):
    def f(lod):
        m=Mesh(seed,lod);awn(m,w,d,h0,h1,kind,col)
        if lod:m.box(-w*.42,0,-d*.3,w*.42,.42,d*.3,(PLANK,'#a08a6c') if not box else (GLAZE,box),0,1);m.solid(-w*.42,-d*.3,w*.42,d*.3,-.3,.5)
        else:goods(m)
        return m
    return f
def g1(m):bench(m,-1.25,1.25,-.1,.75,.44);lay(m,-1.2,-.1,-.06,.72,.44,CRO,1.0);lay(m,-.05,1.2,-.06,.72,.44,HER,1.0);fbask(m,-1.0,1.15,.27,.22,0,HER);fbask(m,-.35,1.2,.24,.2,0,SNP,.5,16);fbask(m,1.05,-.65,.3,.35,0,CRO);Go.jar(m,.45,-.7,.5)
def g2(m):
    for z,y in((-.75,1.75),(-.1,1.68)):m.tube([[-1.4,y,z],[1.4,y,z]],.022,LOG,6);hang_(m,-1.3,1.3,y,z,[DRY,COD][z>-.5],1.25)
    [dureum(m,-1.2+i*.34,1.72,.62) for i in range(8)];bench(m,-1.3,1.3,.15,.85,.36);lay(m,-1.25,0,.18,.84,.36,DRY,.95,ny=3);lay(m,.05,1.25,.18,.84,.36,'#b9a47a',.95,ny=2)
def g3(m):
    m.box(-1.2,0,-.6,1.2,.012,.9,(MAT,'#dcc690'),.003,.4);veg_(m,-1.1,-.1,-.45,.55,.01,'r',2);veg_(m,.05,1.1,-.45,.5,.01,'c',1);[heapb(m,-.9+i*.6,1.15,.22,.18,0,c,CLOTH) for i,c in enumerate(('#6d8a3c','#8a9a58','#d8c898','#5a4a30'))];Go.basket(m,1.5,-.4,.3,.36)
def g4(m):[paste(m,-1.05+(i%4)*.68,-.55+.68*(i//4),.66-.05*(i%3),0,c) for i,c in enumerate(('#7a3a2a','#a0543c','#c8b0a0','#5a3a30','#b85a44','#8a6a58','#9a3a2a','#d0c0b0'))];bench(m,-1.1,.6,.95,1.35,.34);bowls(m,-.9,1.15,.34,5);seaw(m,-.35,1.15,.34,8);seaw(m,.2,1.15,.34,6)
def g5(m):
    m.box(-1.3,0,-.7,1.3,.012,1.1,(MAT,'#c8b078'),.003,.4);[bowls(m,-1.1+(i%8)*.22,.3+.24*(i//8),.012,2+(i*5)%6,.085,['#d8dcd4','#cdd4cc','#e4e2d6','#c4ccc0'][i%4]) for i in range(24)];[Go.jar(m,-1.0+i*.55,-.4,.5-.05*(i%3),.01) for i in range(4)];[m.lathe([(0,.0),(.12,.0),(.17,.14),(.155,.14),(.10,.02),(0,.02)],(FINE,'#b08a5c'),14,.95,.012+i*.04,.55) for i in range(4)]
def g6(m):m.box(-1.3,0,-.7,1.3,.012,1.1,(MAT,'#d0b880'),.003,.4);shoes(m,-1.2,.35,.05,.014,4);[coil(m,.65+(i%2)*.45,.1+.5*(i//2),.012,.19,3+i) for i in range(4)];matr(m,-1.2,.3,-.55,.012,4);[Go.basket(m,.75,-.5,.28-.0*i,.12,.01+.10*i) for i in range(4)];m.tube([[-1.3,1.7,-.7],[1.3,1.7,-.7]],.02,LOG,6);[rows_(m,proto(shoe,'jipsin'),[(-1.1+i*.17,1.52-.13*k,-.68) for k in range(5)],[rotm(PI/2*(k%2),PI/2) for k in range(5)],[lin('#d2b87c')]*5) for i in range(12)]
def g7(m):bench(m,-1.25,1.25,-.35,.65,.46);Go.stacks(m,-1.1,1.1,-.05,.46,['#ece6d6','#e2d8c0','#cdbf9c','#8fa0b8','#f0ece0'],hi=(3,7));Go.stacks(m,-1.1,1.1,.32,.46,['#ece6d6','#b06a58','#cdbf9c','#e8e2d2'],hi=(1,4));Go.chest(m,.9,-.8,0,0,.5,.3,.3)
def g8(m): # soup and rice cakes
    m.box(-.9,0,-.8,.2,.62,.05,(EARTHW,'#9a866a'),.06,.4);m.lathe([(0,.58),(.30,.62),(.40,.72),(.46,.73),(.47,.70),(.40,.58),(0,.46)],(BRONZE,'#3a3634'),22,-.35,0,-.38);m.lathe([(0,.68),(.37,.68)],(GLAZE,'#b8a070'),20,-.35,0,-.38);m.box(-.55,.02,.02,-.15,.34,.055,(STONE,'#181412'),.02);m.solid(-.9,-.8,.2,.05,-.3,.8);bench(m,.35,1.35,-.75,.0,.5);bowls(m,.55,-.5,.5,6);bowls(m,.8,-.5,.5,4);Go.tray(m,.5,1.25,-.32,-.04,.5);[m.lathe([(0,0),(.035,.004),(.04,.02),(.03,.035),(0,.04)],(CLOTH,['#f0ece0','#c8a878','#8aa068'][i%3]),10,.57+(i%8)*.085,.52,-.25+.09*(i//8)) for i in range(16)]
    bench(m,-1.3,1.3,.75,1.1,.36);[m.lathe([(.045,0),(.05,.012),(.08,.035),(.098,.062),(.094,.062),(.07,.035),(0,.04)],(GLAZE,'#cdd4cc'),14,x,.36,.92) for x in(-.7,.1,.8)]
    for i in range(9):m.push(-1.25,.05+.09*(i//3),-.7+.2*(i%3)*.5,0);m.tube([[-.25,0,0],[.25,0,0]],.04,LOG,6);m.pop()
def drk(lod): # poles with split fish drying in the wind
    m=Mesh(1050,lod);rg=m.rg
    for x in(-2.6,0,2.6):
        for s in(1,-1):m.tube([[x+rg.normal(0,.03),-.2,s*.75],[x,2.15,-s*.08]],[.04,.032],LOG,7);
        m.solid(x-.1,-.7,x+.1,.7,-1,2)
    for y,o in((2.02,.06),(1.35,.36),(1.35,-.36)):
        m.tube([[-2.85,y,o],[2.85,y,o]],.028,LOG,7)
        if lod:m.box(-2.7,y-.42,o-.03,2.7,y-.03,o+.03,(GLAZE,'#b8a27a'),0,1)
        else:hang_(m,-2.7,2.7,y,o,[DRY,'#b59a68','#cdb98c'][int(o*3+1.2)],1.2,.115)
    return m
def gsp(lod): # things spread on mats on the ground
    m=Mesh(1051,lod);m.box(-1.6,0,-.7,-.05,.012,.7,(MAT,'#dcc690'),.003,.5);m.box(.1,0,-.65,1.6,.012,.75,(MAT,'#c8b078'),.003,.5)
    if lod:m.box(-1.4,0,-.5,1.4,.12,.5,(GLAZE,'#a89a70'),0,1);return m
    lay(m,-1.5,-.7,-.6,.6,.012,HER,1.);[heapb(m,-.42,-.35+i*.5,.2,.17,.01,c,CLOTH) for i,c in enumerate(('#5a6a4a','#8a5a48'))];veg_(m,.2,.9,-.55,.45,.012,'c');[m.lathe([(0,0),(r*.7,.01),(r,r*.55),(r*.95,r),(r*.55,r*1.4),(0,r*1.48)],(GLAZE,['#c8b878','#b8a860'][i%2]),16,1.1+.22*(i%2),.012,-.4+i*.2,wob=.03) for i,r in enumerate((.12,.10,.13,.11,.12))];return m
def psn(lod): # wide low bench of the tavern, with small tables
    m=Mesh(1052,lod);[m.box(-1.2,.36,-.9+k*.2+.003,1.2,.40,-.7+k*.2-.003,BD,.004,.7,ax=0) for k in range(9)];[m.box(x-.05,-.1,z-.05,x+.05,.36,z+.05,LOGD,.01) for x in(-1.05,1.05) for z in(-.75,.75)];m.box(-1.2,.28,-.92,1.2,.36,-.86,LOGD,.006,.7,ax=0);m.box(-1.2,.28,.86,1.2,.36,.92,LOGD,.006,.7,ax=0);m.floor(-1.2,-.9,1.2,.9,.40)
    if not lod:m.box(-1.0,.40,-.7,1.0,.412,.7,(MAT,'#d8c48c'),.003,.4);Hs.soban(m,-.35,.05,.412,.3);m.lathe([(0,.0),(.09,.0),(.13,.10),(.11,.19),(.05,.25),(.045,.28),(.055,.30),(0,.30)],(GLAZE,'#4a2c1a'),16,.45,.412,-.2)
    return m
def ldd(lod): # bales, baskets and crates just brought in, by the wholesaler's gate
    m=Mesh(1053,lod);sacks(m,-1.8,-.35,.0,3,2,3)
    if not lod:[fbask(m,1.0+(i%2)*.62,-.3+.6*(i//2),.29,.40,0,[HER,DRY,CRO,MUL][i]) for i in range(4)];matr(m,-1.9,-.6,.75,0,3);coil(m,.35,.6,0,.24,4)
    return m
# ---- walls, fences, yard things
def mwl(lod,L=5.): # wall of clay and field stones under a straw coping
    m=Mesh(1060,lod);rg=m.rg;h=1.62
    if lod:m.box(-L/2,-.8,-.20,L/2,h,.20,(EARTHW,'#a8926f'),0,1.5)
    else:
        m.box(-L/2,-.8,-.19,L/2,h,.19,(EARTHW,'#b29a76'),0,.7);O=[];M=[]
        def stn(q):q.push(0,0,0,0,PI/2);q.lathe([(0,-.05),(.07,-.04),(.105,0),(.085,.035),(.04,.055),(0,.058)],(GRAN,'#ffffff'),8);q.pop()
        for s in(1,-1):
            for j in range(8):
                x=-L/2+.08+(j%2)*.10
                while x<L/2-.06:O.append((x+rg.normal(0,.02),-.02+j*.205+rg.normal(0,.015),s*.175));M.append((rotm(0) if s>0 else rotm(PI))@rotm(0,0,rg.normal(0,.3))@np.diag([rg.uniform(1.0,1.55),rg.uniform(.75,1.1),1.1]));x+=rg.uniform(.24,.33)
        rows_(m,proto(stn,'mstone'),O,M,[lin(rg.choice(['#c4b498','#a8987e','#d0c2a6','#b09c7c'])) for _ in O],.16)
    n=9;x=np.linspace(-L/2-.02,L/2+.02,n);pr=[(-.42,h-.02),(-.44,h+.05),(-.25,h+.20),(0,h+.29),(.25,h+.20),(.44,h+.05),(.42,h-.02),(0,h+.0)];G=np.array([[[q,y+.012*math.sin(q*3+z*5),z] for z,y in pr] for q in x]);nn=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2]);m.grid(G,np.stack([G[...,0],G[...,2]],-1)/.5,(CLOTH,'#a08a5c'),flip=nn[1]<0)
    if not lod:
        O=[];M=[]
        for s in(1,-1):
            for q in np.arange(-L/2+.1,L/2,.24):
                for zz,yy in((.05,h+.285),(.21,h+.225)):O.append((q+rg.normal(0,.04),yy,s*zz));M.append(rotm((0 if s>0 else PI)+rg.normal(0,.12),.62)*.8)
        rows_(m,proto(straw3,'straw3'),O,M,[lin('#a8905c')*rg.uniform(.8,1.25) for _ in O],.08);m.tube(np.c_[x,np.full(n,h+.315),0*x],.05,(MAT,'#a88c58'),7,sc=.5)
    m.solid(-L/2,-.22,L/2,.22,-1.5,h+.1);return m
def sgt(lod): # gate of brushwood between two posts, one leaf open
    m=Mesh(1061,lod);rg=m.rg
    for s in(1,-1):m.tube([[s*1.0,-.4,0],[s*1.0,2.1,0]],.075,LOG,8);m.solid(s*1.0-.08,-.08,s*1.0+.08,.08,-1,2)
    for s in(1,-1):
        m.push(s*.92,0,0,1.25 if s<0 else 0);d_=-s;[m.tube([[d_*.02,y,0],[d_*.88,y,0]],.02,LOGD,6) for y in(.35,.95,1.5)]
        if not lod:
            def tw(q):q.tube([[0,0,0],[.01,.85,.01],[-.01,1.72,0]],[.012,.010,.005],(BEAM,'#ffffff'),4,cap=False)
            O=[(d_*(.04+i*.035),.06+rg.uniform(0,.1),rg.choice([.025,-.025])) for i in range(24)];rows_(m,proto(tw,'gtwig'),O,[rotm(0,rg.normal(0,.03),rg.normal(0,.04)) for _ in O],[lin('#8a7656')]*24,.2)
        else:m.box(*sorted((d_*.02,d_*.88))[:1],.08,-.03,sorted((d_*.02,d_*.88))[1],1.75,.03,(BEAM,'#8a7656'),0,1)
        m.pop()
    return m
def stk(lod): # stack of straw and of firewood
    m=Mesh(1062,lod);rg=m.rg;n=20;t=np.linspace(0,2*PI,n+1);pr=[(1.05,0),(1.12,.5),(1.02,1.2),(.7,1.75),(.28,2.1),(0,2.2)];G=np.array([[[r*math.sin(a)*(1+.03*math.sin(a*3)),y,r*math.cos(a)] for r,y in pr] for a in t]);nn=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1]);m.grid(G,np.stack([np.tile(t[:,None]*2,(1,6)),G[...,1]*2],-1),(CLOTH,'#b8a066'),flip=nn[0]*G[0,1,0]+nn[2]*G[0,1,2]<0,cu=True)
    if not lod:O=[];M=[];[(O.append((r*math.sin(a)*1.01,y,r*math.cos(a)*1.01)),M.append(rotm(a+rg.normal(0,.12),1.35+rg.normal(0,.05)))) for r,y in((1.10,.75),(1.06,1.2),(.80,1.65),(.40,2.05)) for a in np.arange(0,2*PI,.30/r)];rows_(m,proto(straw3,'straw3'),O,M,[lin('#c0a668')*rg.uniform(.8,1.2) for _ in O])
    m.solid(-.95,-.95,.95,.95,-.5,2);Hs.firewood(m,2.4,0,1.5,1.0) if not lod else m.box(1.6,0,-.3,3.2,1.,.3,(BEAM,'#8a7656'),0,1);return m
def pnl(lod):return Hu.pond(lod,1070,Hu.rect(44.,30.),yw=-.70,lot=560,cop=.6,top=.08)
def gdh(lod): # guard room inside the gate
    X=bay(3,7.5);f=lambda s,i:('open' and None if i==1 else D_) if s=='F' else V_
    def g(m,X,Z,b):
        k=b+.013;mats(m,[(X[0]+1.2,.2),(X[2]+1.2,.3)],k);Hs.quilt(m,X[0]+.8,k,-1.4,0,['#7a8aa0','#8a6a50'],w=.8);Hs.lampstand(m,X[2]+.4,-1.2,k);Gb.rack(m,0,Z[0]+.45,b+.006,0,7);sdesk(m,X[2]+1.3,-.7,k)
    return pav(lod,1080,X,[-1.9,1.9],.36,.66,2.45,.14,f,'gab',.8,1.05,rooms=((X[0],X[1],-1.9,1.9),(X[2],X[3],-1.9,1.9)),inner=(('x',X[1],-1.9,1.9,0),('x',X[2],-1.9,1.9,0)),boards=[(X[1]+.06,-1.84,X[2]-.06,1.84)],steps=(('F',0,2.0),),ceil=False,furn=g)
def flg(lod): # guards' banners and the stand of spears before the gate
    m=Mesh(1081,lod);n=8;u=np.linspace(0,1,n);X,V=np.meshgrid(u,u,indexing='ij')
    for i,c in enumerate(('#33527a','#a33a2a')):
        x=-.55+i*1.1;m.tube([[x,-.4,0],[x,3.7,0]],[.04,.026],(FINE,'#8a3a24'),7);G=np.stack([x+.03+.95*X,3.6-.95*V-.08*X,.11*np.sin(X*5+V*1.5+i)*X],-1);[m.grid(G+np.array([0,0,z]),np.stack([X,V],-1)*2,(CLOTH,c),flip=fl) for z,fl in((0,False),(.05,True))];m.lathe([(0,0),(.035,.02),(.02,.10),(0,.26)],IRON,8,x,3.7,0);m.solid(x-.05,-.05,x+.05,.05,-1,3)
    m.push(2.9,0,0);Gb.rack(m,0,0,0,0,6) if not lod else m.box(-.8,.9,-.05,.8,1.0,.05,(PLANK,'#7a5c40'),0,1);m.pop();return m
# ---- animals
def fur(c):return(HANJI,c)
def tone(m,k,f): # coat colours: f(points) gives a factor for every point made since index k
    for i in range(k,len(m.p)):
        P=np.asarray(m.p[i]);n=np.sin(P[:,2]*17+P[:,1]*9)*np.sin(P[:,1]*23-P[:,2]*5+P[:,0]*31)*.06+1;q=np.asarray(f(P),float);q=q if q.ndim==2 else q[:,None]*np.ones(3);m.c[i]=np.asarray(m.c[i],float).copy();m.c[i][:,:3]*=q*n[:,None]
st_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ox(lod,seed=1090,load='sacks'): # brown ox of the country, 1.3 m at the shoulder, head toward +z
    m=Mesh(seed,lod);A=np.array;S=lambda P,f:np.minimum(f(P*[1,1,1]),f(P*[-1,1,1]))
    def leg(P):return np.minimum(chain(P,[(-.17,.78,.52),(-.18,.45,.55),(-.175,.38,.55),(-.175,.10,.53),(-.175,.03,.56)],.12,.052),chain(P,[(-.17,.80,-.62),(-.18,.52,-.56),(-.175,.42,-.68),(-.175,.12,-.66),(-.175,.03,-.63)],.15,.052))
    def f(P):
        q=P*[1,1,1];Q=np.stack([-np.abs(P[...,0]),P[...,1],P[...,2]],-1)
        body=su(ell(q,(0,.89,-.05),(.33,.37,.72)),ell(q,(0,.93,.44),(.25,.36,.32)),ell(q,(0,.97,-.60),(.28,.29,.30)),ell(Q,(-.15,1.10,-.66),(.10,.10,.14)),ell(q,(0,1.15,.42),(.13,.14,.26)),k=.14)
        nk=su(cap(q,(0,1.06,.52),(0,1.13,.98),.215,.155),cap(q,(0,.70,.62),(0,.96,.98),.085,.07),k=.13);hd=su(ell(q,(0,1.16,1.10),(.125,.135,.15)),cap(q,(0,1.12,1.15),(0,.94,1.33),.108,.086),ell(q,(0,.915,1.355),(.092,.068,.055)),ell(Q,(-.10,1.18,1.17),(.035,.035,.05)),k=.05)
        ear=su(cap(Q,(-.10,1.19,1.04),(-.23,1.17,1.02),.030,.040),k=.02)
        return su(body,nk,hd,leg(Q),ear,k=.06)
    k0=len(m.p);sculpt(m,f,(-.40,-.0,-1.0),(.40,1.48,1.5),.032,fur('#855c38'));Y=lambda P:P[:,1]
    tone(m,k0,lambda P:(1-.42*st_(.55,.15,P[:,1]))[:,None]*np.ones(3)*(1-.25*st_(1.0,1.25,P[:,1])*st_(.2,.5,P[:,2])*st_(1.1,.8,P[:,2]))[:,None]*(1+st_(1.33,1.37,P[:,2]-.25*(P[:,1]-.9))[:,None]*np.array([.35,.45,.7])))
    for s in(1,-1):m.tube([[s*.075,1.25,1.07],[s*.13,1.30,1.075],[s*.175,1.355,1.10],[s*.19,1.42,1.14]],[.030,.026,.018,.005],(GLAZE,'#8a7a5c'),8)
    m.tube([[0,1.12,-.86],[.02,1.0,-.96],[.03,.7,-.98],[.02,.5,-.97]],[.03,.022,.018,.03],fur('#7a4626'),6)
    for s in(1,-1):m.lathe([(0,.0),(.055,.0),(.05,.05),(0,.05)],(STONE,'#2a2420'),9,s*.175,0,.56);m.lathe([(0,.0),(.055,.0),(.05,.05),(0,.05)],(STONE,'#2a2420'),9,s*.175,0,-.63);m.push(s*.122,1.185,1.19,s*1.0);m.lathe([(0,0),(.02,0),(.012,.012)],(GLAZE,'#120e0c'),8) if 0 else m.box(-.016,-.012,-.004,.016,.012,.012,(GLAZE,'#120e0c'),.007);m.pop()
    m.box(-.085,.93,1.40,.085,.945,1.44,(GLAZE,'#3a2a22'),.005) if 0 else None;m.tube([[-.07,.90,1.41],[0,.875,1.455],[.07,.90,1.41]],.012,LOG,5) # nose ring
    m.tube([[.07,.90,1.41],[.12,1.12,1.15],[.10,1.22,1.0],[-.10,1.22,1.0],[-.12,1.12,1.15],[-.07,.90,1.41]],.010,RP,5)
    if load: # pack saddle
        for z in(.12,-.42):m.beam([-.36,.98,z],[0,1.50,z],.06,.07,LOG);m.beam([.36,.98,z],[0,1.50,z],.06,.07,LOG)
        for s in(1,-1):m.beam([s*.34,1.03,-.55],[s*.34,1.03,.25],.05,.05,LOG);m.box(*sorted((s*.10,s*.33))[:1],1.12,-.5,sorted((s*.10,s*.33))[1],1.25,.2,(MAT,'#b09458'),.04,.4)
        if load=='sacks':
            for s in(1,-1):
                m.push(s*.52,.72,-.15,PI/2);sacks(m,0,0,0,1,1,2);m.pop()
            m.push(0,1.30,-.15,PI/2);sacks(m,0,0,.0,1,1,1);m.pop()
        else:
            for s in(1,-1):(fbask(m,s*.55,.05,.24,.45,.62,HER),fbask(m,s*.55,-.42,.24,.45,.62,CRO)) if not lod else Go.basket(m,s*.55,-.2,.3,.45,.62)
    m.solid(-.4,-1.,.4,1.4,-.3,1.4);return m
def pony(lod,pack=True): # small horse with a pack, head toward +z
    m=Mesh(1091,lod)
    def f(P):
        q=P;Q=np.stack([-np.abs(P[...,0]),P[...,1],P[...,2]],-1);leg=np.minimum(chain(Q,[(-.13,.72,.44),(-.13,.42,.45),(-.13,.09,.43),(-.13,.03,.46)],.09,.036),chain(Q,[(-.13,.76,-.48),(-.14,.50,-.44),(-.13,.40,-.56),(-.13,.10,-.54),(-.13,.03,-.51)],.115,.038))
        b=su(ell(q,(0,.86,0),(.235,.25,.58)),ell(q,(0,.89,-.44),(.215,.24,.23)),ell(q,(0,.88,.38),(.19,.25,.24)),k=.14);nk=su(cap(q,(0,.96,.44),(0,1.22,.76),.165,.10),cap(q,(0,.86,.50),(0,1.08,.76),.13,.085),k=.1);h=su(ell(q,(0,1.24,.82),(.082,.105,.115)),cap(q,(0,1.21,.86),(0,1.00,1.03),.082,.058),ell(q,(0,.985,1.035),(.056,.05,.05)),ell(Q,(-.055,1.24,.89),(.03,.03,.04)),k=.045);e=cap(Q,(-.048,1.31,.77),(-.058,1.40,.77),.024,.007)
        return su(b,nk,h,leg,e,k=.06)
    sculpt(m,f,(-.27,0,-.78),(.27,1.52,1.2),.026,fur('#5e4028'));tone(m,0,lambda P:(1-.5*st_(.5,.12,P[:,1]))*(1-.35*st_(1.0,1.06,P[:,2])));mn=(CLOTH,'#1e1612');t=np.linspace(0,1,7)
    if not lod:
        for s in(1,-1):G=np.stack([np.stack([0*t+s*.012,1.37-.27*t**1.2+.02,.74-.34*t],-1),np.stack([0*t+s*(.075+.05*t),1.26-.27*t**1.2,.70-.33*t],-1),np.stack([0*t+s*(.10+.05*t),1.13-.26*t**1.2,.67-.30*t],-1)],1);nn=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0]);m.grid(G,G[...,1:]*3,mn,flip=nn[0]*s<0)
    m.tube([[0,1.0,-.64],[0,.92,-.76],[0,.55,-.80],[0,.32,-.78]],[.03,.05,.065,.02],mn,7);[m.lathe([(0,0),(.042,0),(.036,.05),(0,.05)],(STONE,'#2a2420'),8,s*.13,0,z) for s in(1,-1) for z in(.46,-.51)]
    m.tube([[-.066,1.06,.99],[0,1.10,1.045],[.066,1.06,.99],[.088,1.22,.83],[0,1.355,.79],[-.088,1.22,.83],[-.066,1.06,.99]],.007,RP,5)
    for s in(1,-1):m.push(s*.078,1.245,.905,s*1.0);m.box(-.014,-.011,-.004,.014,.011,.010,(GLAZE,'#120e0c'),.006);m.pop()
    if not pack:m.solid(-.3,-.8,.3,1.1,-.3,1.3);return m
    for z in(.14,-.26):m.beam([-.29,.90,z],[0,1.32,z],.045,.05,LOG);m.beam([.29,.90,z],[0,1.32,z],.045,.05,LOG)
    for s in(1,-1):m.push(s*.38,.70,-.06,PI/2);m.box(-.36,0,-.13,.36,.42,.13,(CLOTH,'#cdbf9c'),.06,.3);[m.box(x-.012,-.004,-.135,x+.012,.424,.135,(MAT,'#8a7040'),.004,.4) for x in(-.18,.18)];m.pop()
    m.solid(-.3,-.8,.3,1.1,-.3,1.3);return m
def dogy(lod,col='#c49a62'): # yellow village dog, sitting; head toward +z
    m=Mesh(1092,lod)
    def f(P):
        Q=np.stack([-np.abs(P[...,0]),P[...,1],P[...,2]],-1);b=su(cap(P,(0,.17,-.14),(0,.36,.05),.115,.095),cap(P,(0,.36,.05),(0,.50,.12),.08,.065),k=.06);h=su(ell(P,(0,.555,.14),(.065,.062,.075)),cap(P,(0,.54,.18),(0,.52,.265),.036,.024),k=.03);e=cap(Q,(-.042,.595,.12),(-.055,.665,.125),.022,.006);l=np.minimum(chain(Q,[(-.055,.33,.08),(-.06,.16,.10),(-.06,.02,.10),(-.06,.018,.14)],.040,.020),chain(Q,[(-.075,.15,-.12),(-.10,.12,.03),(-.10,.02,-.04),(-.10,.018,.05)],.075,.022))
        return su(b,h,e,l,k=.035)
    sculpt(m,f,(-.19,0,-.32),(.19,.70,.32),.013,fur(col));tone(m,0,lambda P:(1+.45*st_(.05,.17,P[:,2]-.35*(P[:,1]-.3))*st_(.62,.45,P[:,1])));t=np.linspace(0,1,9);m.tube(np.c_[.03+.09*np.sin(t*2.6),.10+.24*t**1.2,-.21-.11*np.sin(t*PI*.9)],np.interp(t,[0,.5,.9,1],[.022,.034,.022,.006]),fur(col),8);[(m.push(s*.036,.572,.198,s*.6),m.box(-.008,-.007,-.003,.008,.007,.006,(GLAZE,'#14100e'),.004),m.pop()) for s in(1,-1)];m.lathe([(0,0),(.012,.003),(0,.012)],(GLAZE,'#14100e'),7,0,.515,.285);return m
def hen(q):
    f=lambda P:su(ell(P,(0,.19,0),(.075,.085,.125)),cap(P,(0,.22,.08),(0,.33,.12),.045,.028),ell(P,(0,.345,.13),(.028,.028,.034)),cap(P,(0,.22,-.10),(0,.31,-.18),.045,.02),k=.04);sculpt(q,f,(-.1,.08,-.22),(.1,.40,.2),.014,(HANJI,'#ffffff'));q.box(-.004,.355,.10,.004,.395,.16,(CLOTH,'#e05040'),.002);q.poly([(-.0,0),(.03,.008),(0,.016)],.01,(GLAZE,'#ffe0a0'),0) if 0 else q.tube([[0,.342,.155],[0,.334,.185]],[.009,.002],(GLAZE,'#e8c070'),5);[q.tube([[s*.03,.12,0],[s*.03,.0,.01],[s*.03,.005,.05]],.006,(GLAZE,'#d8a850'),4) for s in(1,-1)]
def hns(lod):
    m=Mesh(1093,lod);O=[(0,0,0),(.6,0,.35),(-.5,0,.5),(.2,0,-.7),(-.7,0,-.3)]
    if not lod:rows_(m,proto(hen,'hen'),O,[rotm(a)*s for a,s in((.4,1.),(2.2,.95),(-1.3,1.12),(3.6,1.),(5.,.6))],['#a0603a','#e8e2d4','#3a2a22','#b87a44','#e0c078'])
    else:[m.lathe([(0,.08),(.08,.16),(.07,.25),(0,.36)],(CLOTH,c),8,x,0,z) for (x,_,z),c in zip(O,['#a0603a','#e8e2d4','#3a2a22','#b87a44','#e0c078'])]
    return m
def prp(k):
    def f(lod):
        m=Pr.build(k)
        if lod:m.lod=1
        return m
    return f
# a barber-free street needs tools of trade: fish cutter's block, scales
def cut_(lod): # block with a big fish and knife, tub of water
    m=Mesh(1094,lod);m.lathe([(0,0),(.26,0),(.25,.46),(0,.46)],(BEAM,'#a08a68'),16);m.push(0,.46,0,.4);m.scatter(FI,np.array([rotm(0,PI/2)*1.5]),np.array([(0,.035,0)]),cols=[lin(SNP)]);m.box(.12,.0,-.1,.17,.006,.12,(BRONZE,'#9a9a9a'),.002);m.box(.13,0,-.24,.16,.02,-.1,LOGD,.005);m.pop();m.lathe([(0,0),(.34,0),(.40,.30),(.38,.30),(.33,.04),(0,.04)],(PLANK,'#9a7c54'),18,.85,0,.1);m.lathe([(0,.22),(.375,.22)],(GLAZE,'#34403e'),18,.85,0,.1);lay(m,.65,1.05,-.1,.35,.17,MUL,.9);[m.lathe([(.36+.03*k,.06+.16*k),(.372+.03*k,.07+.16*k),(.366+.03*k,.10+.16*k)],LOGD,18,.85,0,.1) for k in(0,1)];m.solid(-.25,-.25,.25,.25,-.3,.5);m.solid(.5,-.25,1.2,.45,-.3,.4);return m
S1=stall(1041,2.9,2.3,1.9,2.25,'mat','#c8b078',g1,'#a0a090');S2=stall(1042,2.9,2.1,1.95,2.3,'mat','#bda470',g2,'#b8a27a');S3=stall(1043,2.7,2.2,1.9,2.3,'cloth','#cfc4a8',g3,'#8a9a58')
S4=stall(1044,2.7,2.1,1.95,2.25,'cloth','#b8ab8c',g4,'#5a3a2a');S5=stall(1045,2.8,2.2,1.9,2.25,'mat','#c0a872',g5,'#cdd4cc');S6=stall(1046,2.8,2.2,1.95,2.3,'mat','#c8b078',g6,'#c8b078');S7=stall(1047,2.8,2.2,1.95,2.3,'cloth','#c4b898',g7,'#e2d8c0');S8=stall(1048,2.9,2.5,1.95,2.35,'mat','#b39a68',g8,'#9a866a')
KIND=dict(gat=lambda l:gat(l,**SUN),stp=stp,wka=lambda l:wskin(l,1005),wkb=lambda l:wskin(l,1006),wkc=lambda l:wskin(l,1007),hsa=hsa,hsb=hsb,hsc=hsc,hsd=hsd,hse=hse,hst=hst,hha=hha,hhb=hhb,hhc=hhc,wpo=wpo,sta=S1,stb=S2,stc=S3,std=S4,ste=S5,stf=S6,stg=S7,sth=S8,drk=drk,gsp=gsp,psn=psn,ldd=ldd,mwl=mwl,mws=lambda l:mwl(l,2.5),sgt=sgt,stk=stk,pnl=pnl,gdh=gdh,flg=flg,oxa=lambda l:ox(l),oxb=lambda l:ox(l,1095,'fish'),pny=pony,dga=dogy,hns=hns,crt=prp('cart'),jig=prp('jige'),cut=cut_,ntb=Yu.ntb,jar=Na.jang,wel=J.well,
 ra=Yu.KIND['ra'],rb=Yu.KIND['rb'],rc=Yu.KIND['rc'],rf=Yu.KIND['rf'],rg=Yu.KIND['rg'])
TIL={'ra','rb','rc','rf','rg','gdh','ntb'};LAC={'gat'}
def build(kind='gat',lod=0):
    if kind in('ra','rb','rc','rf','rg','ntb'):return Yu.build(kind,lod)
    m=KIND[kind](lod)
    if kind=='gdh':
        plain(m)
        for c in m.c+[q[1][3] for q in m.inst if q[0] not in KP]:Yu.bare(c)
    if kind in('gat','gdh'):
        for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
        for i,(pn,ar,M,o,cc) in enumerate(m.inst):
            if pn in KP or pn in('pbrick','gplate'):continue
            p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_n',(p,n,u,c,t),M,o,cc)
    elif kind not in('pnl','stp','wka','wkb','wkc','flg'):weather(m)
    return m
def weather(m): # straw, clay and hides that have stood outdoors: less yellow, a little greyer
    K=np.array([.88,.98,1.42]);w=lambda q:(q[:,0]>q[:,1]*1.02)&(q[:,1]>q[:,2]*1.22)
    for i in range(len(m.c)):
        c=np.array(m.c[i],float);k=w(c)&np.isin(np.floor(c[:,3]),[EARTHW,HANJI,EARTH,EARTH2,MAT,CLOTH]);c[k,:3]*=K;m.c[i]=c
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        cc=np.array(cc,float);q=ar[3][:,:3].mean(0)*cc[:,:3];k=w(q)&(int(ar[3][0,3]) in(EARTHW,HANJI,MAT,CLOTH));cc[k,:3]*=K;m.inst[i]=(pn,ar,M,o,cc)
