import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# the palace buildings. build(kind, lod)
from pkit import *
def sides(X,Z,w,d):return [(0,X,d/2),(PI,-X[::-1],d/2),(PI/2,-Z[::-1],w/2),(-PI/2,Z,w/2)]
def board_(m,key,h,y,z,tilt=.20,src='site'):
    A=json.load(open(ROOT+'/jongno/data/art.json'))
    if key in A:sg=A[key];r=sg[2]/sg[3]
    else:r=400/130
    w=h*r;m.push(0,y,z,0,tilt);m.box(-w/2-.10,-h/2-.10,-.09,w/2+.10,h/2+.10,-.012,(PAINT,'#5a2418'),.012)
    if key in A:m.sign(key,w,h)
    else:art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],key,seg=9)
    for e in((-w/2-.11,h/2,-.04,w/2+.11,h/2+.09,.04),(-w/2-.11,-h/2-.09,-.04,w/2+.11,-h/2,.04),(-w/2-.11,-h/2,-.04,-w/2,h/2,.04),(w/2,-h/2,-.04,w/2+.11,h/2,.04)):m.box(*e,(PAINT,RED),.01)
    m.pop()
def cols_(X,Z,inner=()):return [(x,z) for x in X for z in(Z[0],Z[-1])]+[(x,z) for x in(X[0],X[-1]) for z in Z[1:-1]]
def headbeams(m,S,yc,r,h=.42): # painted beams between the column tops
    for a,X,off in S:
        m.push(0,0,0,a)
        for p,q in zip(X[:-1],X[1:]):artbox(m,p+r*.8,yc-h,off-.13,q-r*.8,yc,off+.13,'beam' if q-p>2.9 else 'beam2')
        m.pop()
def ledgefloor(m,x0,z0,x1,z1,y,s=.42):paving(m,x0,z0,x1,z1,y,s if not m.lod else 2.4,'#8d9094')
def outer(m,X,Z,w,d,b,hc,r,styles,rg,**kw): # columns, beams and walls of one storey. styles: function(side, index) -> dict for fill
    yc=b+hc;S=sides(X,Z,w,d)
    for x,z in cols_(X,Z):column(m,x,z,b,yc,r,head=1)
    headbeams(m,S,yc,r)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,off if 0 else 0,a)
        for i in range(len(E)-1):
            st=styles('FBRL'[sd],i)
            if st:fill(m,(E[i]+r*.80,E[i+1]-r*.80),(b,yc-.42),rg=rg,z=off,**{**kw,**st})
        m.pop()
    return S,yc
def upper(m,W,D,nx,nz,y0,h,n,rg,ov,hr,key=1.12,lift=.6,glaze=False,figs=7,slope=.64,big=1.,kind='sq'): # a second storey standing on the lower one
    X=bay(nx,W,key);Z=bay(nz,D);X=X.copy();S=sides(X,Z,W,D);yc=y0+h
    for x,z in cols_(X,Z):column(m,x,z,y0-.3,yc,.19,base=False,head=1 if h>1.4 else None)
    headbeams(m,S,yc,.19,.36)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a);m.box(E[0]-.2,y0-.35,off-.16,E[-1]+.2,y0+.06,off+.16,(PAINT,REDD),.012,.8,ax=0)
        for p,q in zip(E[:-1],E[1:]):
            fill(m,(p+.15,q-.15),(y0+.06,yc-.36),'win2',rg,z=off) if 0 else None;u0,u1=p+.15,q-.15;k=max(1,int(round((u1-u0)/1.25)))
            for i in range(k):
                a0,a1=u0+(u1-u0)*i/k,u0+(u1-u0)*(i+1)/k
                if m.lod:m.quad([a0,y0,off],[a1,y0,off],[a1,yc-.36,off],[a0,yc-.36,off],(PAINT,'#8d9c82'),seg=3);continue
                for c in(a0,a1-.07):m.box(c,y0+.06,off-.05,c+.07,yc-.36,off+.05,(PAINT,CELD),.005,.6)
                lattice(m,a0+.07,y0+.08,a1-.07,yc-.38,off-.004,kind,(PAINT,CEL),p=.125,w=.020)
        m.pop()
    yax=dapo(m,S,yc,n);r=roof(m,W,D,n*.30,yax,ov=ov,hr=hr,lift=lift,figs=figs,slope=slope,big=big,cin=.4);return S,yc,yax,r
def inj(lod): # Injeongjeon
    m=Mesh(21,lod);rg=m.rg;w,d=23.5,17.5;X=bay(5,w,1.22);Z=bay(4,d);b=2.6;hc=5.0;r=.29
    # two broad terraces and the platform of the hall
    T1=(-18.4,18.4,-11.9,19.3,.95);T2=(-15.6,15.6,-11.2,15.6,.95);P3=(-13.4,13.4,-10.35,10.35,.70)
    tier(m,*T1,0,rg);tier(m,*T2,.95,rg);tier(m,*P3,1.90,rg)
    slabs(m,T1[0]+.42,T1[2]+.42,T1[1]-.42,T1[3]-.42,.95,rg,1.05,holes=((T2[0]-.02,T2[2]-.02,T2[1]+.02,T2[3]+.02),));slabs(m,T2[0]+.42,T2[2]+.42,T2[1]-.42,T2[3]-.42,1.90,rg,1.0,holes=((P3[0]-.02,P3[2]-.02,P3[1]+.02,P3[3]+.02),));slabs(m,P3[0]+.42,P3[2]+.42,P3[1]-.42,P3[3]-.42,2.60,rg,.7,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for y,z in((0,T1[3]),(.95,T2[3])):
        m.push(0,0,z);stairs(m,5.4,.95,y,rg,royal=True);m.pop()
        for s in(-1,1):m.push(s*9.4,0,z);stairs(m,2.0,.95,y,rg);m.pop()
    for y,x in((0,T1[1]),(.95,T2[1])):
        for s in(-1,1):m.push(s*x,0,5.5,s*PI/2);stairs(m,2.2,.95,y,rg);m.pop()
    for x,q in((0,3.6),(-9.3,2.1),(9.3,2.1)):m.push(x,0,P3[3]);stairs(m,q,.70,1.90,rg);m.pop()
    for s in(-1,1):m.push(s*P3[1],0,4.4,s*PI/2);stairs(m,1.9,.70,1.90,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    ledgefloor(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b);m.floor(-w/2,-d/2,w/2,d/2,b)
    def st(sd,i):
        if sd=='F':return dict(style='door',flowers=not lod,open_=i in(1,2,3),tr=.80,low=.72)
        if sd=='B':return dict(style='wall') if i!=2 else dict(style='door',kind='sq',tr=.80,low=.72)
        k=i if sd=='R' else 3-i # counted from the front
        return dict(style='door',tr=.80,low=.72) if k==0 else dict(style='win',kind='sq',tr=.80) if k<3 else dict(style='wall')
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=dapo(m,S,yc,3)
    ins=1.95;W2,D2=w-2*ins,d-2*ins;Lr=roof(m,w,d,.9,yax,ov=1.65,hr=None,cut=ins+.9+1.65-.10,figs=5,lift=.55,cin=.40,slope=.66);yu=float(Lr.S(0,Lr.B-Lr.cut,1-Lr.cut/Lr.B)[1])+.62
    S2,yc2,yax2,R2=upper(m,W2,D2,5,3,yu,1.45,3,rg,ov=1.85,hr=3.1,figs=7,lift=.70,slope=.62,big=1.15)
    # inside: tall columns, painted beams, ceilings
    ring=[(X[i],Z[j]) for i in(1,2,3,4) for j in(1,3)]+[(X[i],Z[2]) for i in(1,4)]
    ya=yc+.20+.15+4*TI+.10;ytop=yc2+.20+.15+3*TI
    for x,z in ring:column(m,x,z,b,ytop,.33,head=1);m.solid(x-.3,z-.3,x+.3,z+.3,b-1,b+4)
    for z in(Z[1],Z[2],Z[3]):
        for s in(-1,1):beamx(m,min(s*w/2,s*X[4]) + (.25 if s>0 else .25),max(s*w/2,s*X[4])-.25,yc-.35,z,.5,.32,'beam')
    for x in X[1:-1]:
        for s in(-1,1):a,c=sorted((s*d/2,s*Z[3]));beamz(m,a+.25,c-.25,yc-.35,x,.5,.32,'beam')
    for z in(Z[1],Z[3]):
        for i in(1,2,3):beamx(m,X[i]+.3,X[i+1]-.3,yc+.15,z,.5,.30);beamx(m,X[i]+.3,X[i+1]-.3,ytop-.75,z,.5,.30)
    for x in(X[1],X[4]):
        for j in(1,2):beamz(m,Z[j]+.3,Z[j+1]-.3,yc+.15,x,.5,.30);beamz(m,Z[j]+.3,Z[j+1]-.3,ytop-.75,x,.5,.30)
    for x in(X[2],X[3]):beamz(m,Z[1]+.3,Z[3]-.3,ytop-.75,x,.62,.42)
    iw,idp=W2/2,D2/2 # aisle ceiling ring, then the wall between it and the upper windows
    e0,e1=w/2-.95,d/2-.95
    for c in((-e0,-e1,e0,-idp),(-e0,idp,e0,e1),(-e0,-idp,-iw,idp),(iw,-idp,e0,idp)):coffers(m,*c,ya,.62)
    for a,E,off in S2:m.push(0,0,0,a);m.quad([E[-1]+.1,ya-.02,off-.02],[E[0]-.1,ya-.02,off-.02],[E[0]-.1,yu-.3,off-.02],[E[-1]+.1,yu-.3,off-.02],(PAINT,'#7f2d1e'),seg=1.2);m.box(E[0]-.1,ya-.30,off-.18,E[-1]+.1,ya+.04,off+.10,(PAINT,GRN),.01,1,ax=0);strip(m,E[0],E[-1],ya-.26,ya,off-.183,'pb',3.4,-1);m.pop()
    cm=1.55;coffers(m,-iw+.95,-idp+.95,iw-.95,idp-.95,ytop+.10,.68,hole=(-cm,-cm-.0,cm,cm))
    if not lod:boss(m,0,0,ytop+.05,2*cm)
    throne(m,Z[1]+.95+.62,b,4.7,3.2,1.10,4.6)
    if not lod:
        for s in(-1,1):
            candle(m,s*1.75,Z[1]+3.6,b);candle(m,s*X[4]*.92,-1.2,b,1.3);candle(m,s*X[4]*.92,3.0,b,1.3)
            m.push(s*3.0,b,.35);cens(m,.62);m.pop() # incense burners
            for k in range(3):m.box(s*1.35-.62+s*(0),b+.004,2.2+k*1.35,s*1.35+.62,b+.016,3.55+k*1.35,(MAT,['#dcc98e','#e2d29c','#d6c184'][k]),.003,.6)
        m.push(0,b,-6.35) if 0 else None
    # bronze water vats and censers on the terrace
        for s in(-1,1):
            m.push(s*11.2,.95 if 0 else 1.90,12.9);vat(m);m.pop();m.push(s*2.05,1.90,13.6);cens(m,1.05);m.pop();m.solid(s*11.2-.6,12.3,s*11.2+.6,13.5,1,3);m.solid(s*2.05-.35,13.2,s*2.05+.35,13.95,1,3)
    m.push(0,0,0);board_(m,'s:仁政殿',.92,yu+1.50,D2/2+.98,.24);m.pop()
    return m
def cens(m,h): # three-legged bronze censer
    B_=(BRONZE,'#9a8a60');s=h/1.05;m.lathe([(0,.98*s),(.05*s,.95*s),(.05*s,.88*s),(.20*s,.84*s),(.25*s,.76*s),(.23*s,.73*s),(.30*s,.71*s),(.30*s,.66*s),(.26*s,.60*s),(.29*s,.46*s),(.22*s,.33*s),(.08*s,.28*s),(0,.27*s)],B_,20)
    for k in range(3):a=k*2*PI/3+.5;q=np.array([math.sin(a),0,math.cos(a)]);m.tube([q*.17*s+[0,.36*s,0],q*.27*s+[0,.22*s,0],q*.22*s+[0,.08*s,0],q*.26*s],[.055*s,.045*s,.032*s,.045*s],B_,8)
    for sg in(-1,1):m.tube([[sg*.26*s,.62*s,0],[sg*.36*s,.70*s,0],[sg*.35*s,.86*s,0],[sg*.27*s,.88*s,0]],.022*s,B_,7)
def vat(m): # wide water vessel kept against fire
    B_=(BRONZE,'#7c7258');m.lathe([(.40,.86),(.60,.86),(.63,.82),(.58,.78),(.62,.55),(.55,.30),(.38,.20),(0,.18)],B_,26);m.lathe([(0,.76),(.56,.76)],(GLAZE,'#1d2a2a'),26)
    for k in range(3):a=k*2*PI/3;q=np.array([math.sin(a),0,math.cos(a)]);m.tube([q*.40+[0,.28,0],q*.46+[0,.12,0],q*.44],[.08,.06,.075],B_,8)
    for s in(-1,1):a=np.linspace(0,2*PI,13);m.push(s*.62,.62,0,PI/2);m.tube(np.c_[np.sin(a)*.09,-.07+np.cos(a)*.09,0*a],.014,B_,6,cap=False);m.pop()
def don(lod): # Donhwamun
    m=Mesh(22,lod);rg=m.rg;w,d=24.5,9.6;X=bay(5,w,1.12);Z=bay(2,d);b=1.0;hc=4.7;r=.28
    tier(m,-13.6,13.6,-6.3,6.3,b,0,rg);slabs(m,-13.15,-5.85,13.15,5.85,b,rg,.85);m.floor(-13.6,-6.3,13.6,6.3,b)
    for s in(1,-1):
        m.push(0,0,s*6.3,0 if s>0 else PI);stairs(m,4.8,b,0,rg,royal=False,n=5,run=.36)
        for q in(-1,1):m.push(q*5.1,0,0);stairs(m,3.4,b,0,rg,n=5,run=.36);m.pop()
        m.pop()
    st=lambda sd,i:None if sd in'FB' and i in(1,2,3) else(None if sd=='F' else dict(style='wall') if sd!='B' else dict(style='wall'))
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None if (sd in'FB' and 0<i<4) or (sd=='F') else dict(style='wall'),rg);yax=dapo(m,S,yc,2)
    for x in X[1:-1]:column(m,x,0,b,yc+.2,.30,head=1);beamz(m,-d/2+.2,-.25,yc-.42,x,.52,.34);beamz(m,.25,d/2-.2,yc-.42,x,.52,.34)
    for i in range(5): # doors stand on the middle line: three pairs of leaves, wall at both ends
        a,c=X[i]+r*.8,X[i+1]-r*.8;artbox(m,a,yc-.42,-.13,c,yc,.13,'beam')
        fill(m,(a,c),(b,yc-.42),'plank' if 0<i<4 else 'wall',rg,open_=1 if i==2 else 0)
    ins=.95;W2,D2=w-2*ins,d-2*ins;Lr=roof(m,w,d,.6,yax,ov=1.7,hr=None,cut=ins+.6+1.7-.10,figs=5,lift=.55,cin=.40,slope=.66);yu=float(Lr.S(0,Lr.B-Lr.cut,1-Lr.cut/Lr.B)[1])+.60
    ya=yc+.20+.15+3*TI+.12;S2,yc2,yax2,R2=upper(m,W2,D2,5,2,yu,1.55,2,rg,ov=1.9,hr=None,figs=7,lift=.70,slope=.68,big=1.15)
    for i in range(int((d-1.4)/.30)+1): # upper floor seen from below
        if lod and i%4:continue
        z=-d/2+.7+i*.30;m.box(-w/2+.7,ya,z,w/2-.7,ya+.05,z+(.294 if not lod else 1.2),(PLANK,'#a08a6c'),.002,1.6,ax=0)
    for x in np.linspace(-w/2+1.2,w/2-1.2,15 if not lod else 5):m.box(x-.09,ya-.20,-d/2+.6,x+.09,ya,d/2-.6,(PAINT,GRN),.01,1.2,ax=2)
    board_(m,'s:敦化門',.95,yu+1.62,D2/2+.70,.24);return m
def gate(lod,w=14.5,d=7.5,nx=3,b=1.0,hc=4.5,n=2,sign=None,ov=1.7,hr=2.7,royal=True,key=1.15,r=.25,lift=.60,openk=(1,),bk=0): # bk: how much higher the ground is behind
    # # one-storey gate of three bays with bracket sets
    m=Mesh(23,lod);rg=m.rg;X=bay(nx,w,key);Z=bay(2,d);px,pz=w/2+1.35,d/2+1.25
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8);k=max(3,int(round(b/.19)))
    for s in(1,-1):
        g_=bk if s<0 else 0;k_=k if not g_ else max(2,int(round((b-g_)/.19)));m.push(0,0,s*pz,0 if s>0 else PI);stairs(m,X[2]-X[1],b-g_,g_,rg,royal=royal and not g_,n=k_)
        for q in(-1,1):m.push(q*(X[2]+X[3])/2,0,0);stairs(m,min(2.6,X[3]-X[2]-.5),b-g_,g_,rg,n=k_);m.pop()
        m.pop()
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None if sd in'FB' else dict(style='wall'),rg);yax=dapo(m,S,yc,n) if n else ik(m,S,yc)
    for x in X[1:-1]:column(m,x,0,b,yc+.2,r+.02,head=1);beamz(m,-d/2+.2,-.25,yc-.42,x,.50,.32);beamz(m,.25,d/2-.2,yc-.42,x,.50,.32)
    for i in range(nx):a,c=X[i]+r*.8,X[i+1]-r*.8;artbox(m,a,yc-.42,-.13,c,yc,.13,'beam');fill(m,(a,c),(b,yc-.42),'plank',rg,open_=int(i in openk))
    R=roof(m,w,d,n*.30 if n else 0,yax,ov=ov,hr=hr,lift=lift,figs=5 if n else 3,big=.95,slope=.66);yo=yc+.20+.15+(n+1)*TI+.1
    top=lambda z:float(R.S(0,z,abs(z)/R.B)[1])-.42
    for x in X[1:-1] if nx>1 else []: # roof frame above
        beamz(m,-d/2+.1,d/2-.1,yo-.42,x,.52,.36);q=d*.25;h1=top(q)-.15;beamz(m,-q-.25,q+.25,h1-.40,x,.40,.30);[m.box(x-.10,yo+.08,s*q-.10,x+.10,h1-.36,s*q+.10,(PAINT,GRN),.01) for s in(-1,1)];m.box(x-.12,h1-.02,-.12,x+.12,top(0)-.1,.12,(PAINT,GRN),.01)
    for z in(-d*.25,0,d*.25):m.tube([[-R.A+R.H+.2,top(z),z],[R.A-R.H-.2,top(z),z]],.14,(PAINT,GRN),12 if not lod else 5,seg=1.)
    if sign:board_(m,sign,.72,yc+.30+(n+1)*TI*.55,d/2+n*.30+.52,.24)
    return m
def ik(m,S,yc): # wing-shaped arms at the columns and carved boards between them
    lod=m.lod
    for a,E,off in S:
        m.push(0,0,0,a)
        for p,q in zip(E[:-1],E[1:]):m.push((p+q)/2,yc,off);artpoly(m,HWA*[.85,.95],.10,'hwaban',b=0) if not lod else None;m.pop()
        m.box(E[0]-.1,yc+.36,off-.06,E[-1]+.1,yc+.52,off+.06,(PAINT,GRN),.01,1,ax=0);m.tube([[E[0]-.5,yc+.66,off],[E[-1]+.5,yc+.66,off]],.145,(PAINT,GRN),14 if not lod else 6,seg=1.)
        for x in E:
            soro(m,x,yc,off,.40,.15,(PAINT,GRN))
            if not lod:m.push(x,yc-.30,off,-PI/2);artpoly(m,WING*[.85,.9],.11,'wing',b=0);m.push(0,.42,0);artpoly(m,WING2*[.8,.9],.10,'wing2',b=0);m.pop();m.pop()
        m.pop()
    return yc+.66
def seon(lod,w=13.5,d=10.5,sign='s:宣政殿',glaze=True,tw=3.6,seed=24,wz=3.6): # Seonjeongjeon, the council hall under blue tiles
    m=Mesh(seed,lod);rg=m.rg;X=bay(3,w,1.15);Z=bay(3,d,1.2);b=1.0;hc=4.2;r=.25;px,pz=w/2+1.5,d/2+1.4
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.7,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    tier(m,-5.6,5.6,pz,pz+wz,.55,0,rg,skip='b');slabs(m,-5.2,pz+.02,5.2,pz+wz-.4,.55,rg,.9)
    m.push(0,0,pz);stairs(m,3.4,b-.55,.55,rg,n=3);m.pop();m.push(0,0,pz+wz);stairs(m,3.4,.55,0,rg,n=3);m.pop()
    for s in(-1,1):m.push(s*px,0,2.6,s*PI/2);stairs(m,1.7,b,0,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    ledgefloor(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b,.40);m.floor(-w/2,-d/2,w/2,d/2,b)
    st=lambda sd,i:dict(style='door',open_=int(i==1),tr=.7) if sd=='F' else dict(style='wall') if sd=='B' and i!=1 else dict(style='door',kind='sq',tr=.7) if sd=='B' else dict(style='win',kind='sq',tr=.7) if (i if sd=='R' else 2-i)<2 else dict(style='wall')
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=dapo(m,S,yc,2);R=roof(m,w,d,.6,yax,ov=1.75,hr=2.75,lift=.62,glaze=glaze,figs=5,slope=.66)
    ya=yc+.35+3*TI+.1
    for x,z in((X[1],Z[1]),(X[2],Z[1])):column(m,x,z,b,ya,.27,head=1);m.solid(x-.27,z-.27,x+.27,z+.27,b-1,b+4);beamz(m,-d/2+.2,z-.25,yc-.15,x,.45,.30);beamz(m,z+.25,d/2-.2,yc-.15,x,.55,.36)
    beamx(m,X[1]+.25,X[2]-.25,yc-.15,Z[1],.45,.28);cm=1.05;coffers(m,-w/2+.65,-d/2+.65,w/2-.65,d/2-.65,ya+.06,.62,hole=(-cm,.2-cm,cm,.2+cm))
    if not lod:
        boss(m,0,.2,ya+.02,2*cm);throne(m,Z[1]+.15,b,tw,2.7,.75,3.55)
        for s in(-1,1):
            candle(m,s*1.45,Z[1]+2.5,b);candle(m,s*4.6,.6,b,1.25)
            for k in range(3):m.box(s*2.9-.45,b+.004,-.3+k*1.45,s*2.9+.45,b+.016,.9+.25+k*1.45,(MAT,['#dcc98e','#e2d29c','#d6c184'][k]),.003,.6) # mats of the councillors
            m.push(s*1.75,b,1.9,s*-PI/2 if 0 else 0);desk(m);m.pop()
    board_(m,sign,.74,yc+.95,d/2+.6+.50,.24);return m
def desk(m): # low writing table of the recording secretaries
    W_=(FINE,'#6a3c22');m.box(-.42,.26,-.17,.42,.285,.17,W_,.006);[m.box(x-.012,.0,-.15,x+.012,.26,.15,W_,.004) for x in(-.37,.37)];m.box(-.37,.17,-.14,.37,.19,.14,W_,.004)
    m.push(-.12,.287,.0,.1);m.quad([-.15,0,.11],[.15,0,.11],[.15,0,-.11],[-.15,0,-.11],(HANJI,'#f6efdc'));m.pop();m.box(.20,.286,-.06,.31,.315,.08,(STONE,'#2a2a2c'),.006);m.tube([[.02,.295,.13],[.26,.30,.12]],.006,(WOODB,'#b88a4c'),6)
WOODB=FINE
def sgate(lod,w=7.0,d=4.2,sign='s:宣政門',rail=False): # small gate with a gabled roof
    m=Mesh(25,lod);rg=m.rg;X=bay(3,w,1.3);Z=np.array([-d/2,0,d/2]);b=.42;hc=3.5;r=.18;px,pz=w/2+.9,d/2+.8
    tier(m,-px,px,-pz,pz,b,0,rg,cap=.2);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.7);[ (m.push(0,0,s*pz,0 if s>0 else PI),stairs(m,3.,b,0,rg,n=3,run=.32,cheek=False),m.pop()) for s in(1,-1)]
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None if sd in'FB' else dict(style='wall'),rg);yax=ik(m,S,yc)
    for i in range(3):a,c=X[i]+r*.8,X[i+1]-r*.8;fill(m,(a,c),(b,yc-.42),'plank',rg,open_=int(i==1))
    for x in X:column(m,x,0,b,yc+.9,r,head=None)
    gable(m,w,d,yax,1.15,.55);board_(m,sign,.50,yc+.30,d/2+.42,.2);return m
def gable(m,w,d,yax,ov,ends,ends_=(1,1),p=.31,slope=.60,rl=True,plain=False,kr=0): # plain gabled roof; ends: how far it runs past the end columns
    kr=kr or (2 if d/2+ov<3 else 6);    B=d/2+ov;A=w/2+ends;R=B*slope;q=(d/2)/B;y=yax+.145+.34-R*((1-q)-.345*q*(1-q));r=PRoof(m,2*A,2*B,y,R,hr=0,lift=.10 if ends>.2 else 0,out=0,pal=True,p=2*A/round(2*A/p),ridge_up=.06 if ends>.2 else 0);lod=m.lod
    if lod:r.lay1()
    else:
        r.lay();r.eave();n=0 if plain else int(2*A/.335);r.H=0
        for sg in(1,-1):
            for i in range(n):
                x=-A+(i+.5)*2*A/n;z=np.linspace((B-.42)*sg,.12*sg,kr);P=r.S(np.full(kr,x),z,np.abs(z)/B);P[:,1]-=.21;m.tube(P,[.068,.072],(PAINT,GRN),n=8,cap=False,seg=1.4 if kr==2 else None);e=P[0];v=P[0]-P[1];v/=np.linalg.norm(v);F=frame(-v);th=np.linspace(0,2*PI,11)[:-1];pp=np.r_[[e],e+.068*(np.cos(th)[:,None]*F[:,0]+np.sin(th)[:,None]*F[:,1])];u0,v0,u1,v1=AR['raft'];U=np.r_[[[.5,.5]],np.c_[.5+.46*np.cos(th),.5+.46*np.sin(th)]]*[u1-u0,v1-v0]+[u0,v0];k=np.arange(10)+1;m.add(pp,np.tile(v,(11,1)),U,np.c_[0*k,k%10+1,k],(HART,'#ffffff'))
    k1,k2=((LIME,'#cfc4b2'),)*2 if plain else((PAINT,'#357a64'),(PAINT,RED));r.deck(-.13,k1);r.ledge(.30,.09,.07,k2,-.10,seg=1.);r.ledge(.08,.08,.06,k2,-.04,seg=1.);r.ledge(.06,.05,.05,(CLAY,'#9a9a9a'),0,seg=1.)
    if rl:
        k=max(3,int(2*A/1.));x=np.linspace(-A+(.02 if ends_[0] else 0),A-(.02 if ends_[1] else 0),k);P=r.S(x,np.zeros(k),0);P[:,1]+=.03;h=.30;r.rail(P+np.array([0,h,0]),.24,h+.1,(LIME,'#f1ecdf'));r.rail(P+np.array([0,h+.035,0]),.30,.035,(CLAY,'#d8d8d8'))
        if not lod:r.capline(P,h+.035)
    for sg,on in((-1,ends_[0]),(1,ends_[1])):
        if not on:continue
        r.mangwa(np.array([sg*A,float(r.S(0,0,0)[1])+.12,0]),(sg,0,0),.46,.36)
        for sz in(1,-1):q=np.linspace(0,B-.12,9);P=r.S(np.full(9,sg*(A-.06)),sz*q,q/B);r.rail(P+np.array([0,-.03,0]),.06,.34,(PAINT,RED))
        if not lod: # gable triangle
            X_=sg*(w/2);z=np.linspace(-d/2,d/2,11);t=r.S(np.full(11,X_),z,np.abs(z)/B)[:,1]-.20
            m.push(X_,0,0,PI/2);m.poly([(-d/2,yax-.1),(d/2,yax-.1)]+[(a,max(yax-.02,b+.03)) for a,b in zip(z[::-1],t[::-1])],.10,(LIME,'#efe8d6'),0);m.pop()
    return r
def cor(lod,L=12.4,nb=4,d=5.5,hc=3.15,b=.5,ends=(0,0),open_=None,sign=None,mid=True,seed=26,styles=None,zmf=None,wood=False,kitch=(),wat=0): # wat: half width of an opening for water below the floor
    # gallery: open colonnade toward +z, rooms or a wall behind
    m=Mesh(seed,lod);rg=m.rg;X=np.linspace(-L/2,L/2,nb+1);r=.16;yc=b+hc;zb=-d/2;zm=(-d*.02 if zmf is None else zmf) if mid else None;pf=d/2+.70
    # base
    m.push(0,0,0)
    for sg in(1,-1):
        m.push(0,0,0,0 if sg>0 else PI)
        if lod:[m.box(a_,-2.2 if e_ else -.12,pf-.5,c_,b,pf,(GRAN,GR),0,3) for a_,c_,e_ in(((-L/2,-wat,1),(-wat,wat,0),(wat,L/2,1)) if wat else ((-L/2,L/2,1),))]
        else:
            st2(m,-L/2,L/2,b-.22,b,pf,rg,big=True);st2(m,-L/2,L/2,-.12,b-.22,pf-.03,rg)
            for a_,c_ in(((-L/2,-wat),(wat,L/2)) if wat else ((-L/2,L/2),)):st2(m,a_,c_,-.9,-.12,pf-.02,rg,big=True);m.box(a_,-2.2,pf-.4,c_,-.9,pf-.02,(GRAN,GR),0,.9,ax=0,skip='y+')
        m.pop()
    for sg,on in((1,ends[1]),(-1,ends[0])):
        if on:m.push(0,0,0,sg*PI/2);m.box(-pf,-.9,L/2-.3,pf,b,L/2+.35,(GRAN,GR),.012,.8,ax=0,skip='z-');m.pop()
    m.pop();m.floor(-L/2-.05,-pf,L/2+.05,pf,b);m.floor(-L/2,pf,L/2,pf+.40,b/2) if 0 else None
    if lod:m.quad([-L/2,b-.004,pf-.4],[L/2,b-.004,pf-.4],[L/2,b-.004,-pf+.4],[-L/2,b-.004,-pf+.4],(EARTH,'#c8b79c'),seg=3)
    else:slabs(m,-L/2,-d/2,L/2,pf-.44,b,rg,.55,col='#d6cec0');m.quad([-L/2,b-.006,-d/2],[L/2,b-.006,-d/2],[L/2,b-.006,-pf+.4],[-L/2,b-.006,-pf+.4],(EARTH,'#c8b79c'),seg=2)
    st_=styles or [['door','win','door','win','door','win'][i%6] for i in range(nb)]
    xs=X if ends[1] else X[:-1]
    for i,x in enumerate(xs):
        for z in(d/2,zb)+((zm,) if mid else ()):column(m,x,z,b,yc if z!=zm else yc+.55,r if z!=zm else r+.02,head=1 if z==d/2 else None,base=not lod)
        if not lod and mid:
            for a,c in((zb+.12,zm-.15),(zm+.15,d/2-.12)):beamz(m,a,c,yc-.05,x,.34,.24,'beam2')
        elif not lod:beamz(m,zb+.12,d/2-.12,yc-.05,x,.38,.26,'beam')
    for sg,z in((1,d/2),(-1,zb)):
        m.push(0,0,0,0 if sg>0 else PI);E=X if sg>0 else -X[::-1]
        for i in range(nb):
            artbox(m,E[i]+r*.8,yc-.30,abs(z)-.10,E[i+1]-r*.8,yc,abs(z)+.10,'beam2')
            if not lod:m.push((E[i]+E[i+1])/2,yc,abs(z));artpoly(m,HWA*[.62,.60],.08,'hwaban',b=0);m.pop()
        m.box(E[0],yc+.24,abs(z)-.05,E[-1],yc+.38,abs(z)+.05,(PAINT,GRN),.008,1.2,ax=0);m.tube([[E[0],yc+.50,abs(z)],[E[-1],yc+.50,abs(z)]],.13,(PAINT,GRN),12 if not lod else 5,seg=1.2,cap=bool(ends[0] or ends[1]))
        if not lod:
            for x in(E if (ends[1] if sg>0 else ends[0]) else(E[:-1] if sg>0 else E[1:])):soro(m,x,yc,abs(z),.32,.12,(PAINT,GRN));m.push(x,yc-.22,abs(z),-PI/2);artpoly(m,WING*[.62,.72],.09,'wing',b=0);m.pop()
        m.pop()
    m.push(0,0,0,PI) # outer wall
    for i in range(nb):
        k=nb-1-i
        if k==open_:fill(m,(-X[k+1]+r*.8,-X[k]-r*.8),(b,yc-.30),'none',rg,z=d/2)
        else:
            a,c=-X[k+1]+r*.8,-X[k]-r*.8;fill(m,(a,c),(b-.35,yc-.30),'wall',rg,z=d/2)
    m.pop()
    if mid:
        for i in range(nb):
            a,c=X[i]+r*.8,X[i+1]-r*.8
            if i==open_:fill(m,(a,c),(b,yc-.02),'plank',rg,z=zm,open_=1);[m.solid(X[j]-.1,zb,X[j]+.1,zm,b-1,yc) for j in(i,i+1)]
            else:fill(m,(a,c),(b,yc-.02),st_[i],rg,z=zm,kind='band',nl=4,tr=.45,low=.55)
        if open_ is not None and not lod:
            for j in(open_,open_+1):m.box(X[j]-.05,b,zb+.1,X[j]+.05,yc,zm-.1,(LIME,'#efe8d6'),.004,.7)
    for s,on in((-1,ends[0]),(1,ends[1])):
        if on:
            m.push(0,0,0,s*PI/2)
            if mid:
                za,zz=sorted((s*zm*-1,s*d/2)) if 0 else (0,0)
            fill(m,(-d/2+r*.8,d/2-r*.8),(b,yc-.05),'wall',rg,z=L/2);m.pop()
    gable(m,L,d,yc+.50,1.05,.55 if False else 0,ends) if not(ends[0] or ends[1]) else gable2(m,L,d,yc+.50,ends)
    for i in ([open_] if open_ is not None else [nb//2]): # stepping stones
        for sg in((1,-1) if open_ is not None else (1,)):
            x=(X[i]+X[i+1])/2;z0,z1=(pf,pf+.42);a,c=(z0,z1) if sg>0 else(-z1,-z0);m.box(x-.95,-.5,a,x+.95,b*.52,c,(GRAN,GR),.02,.7,ax=0);m.floor(x-.95,a,x+.95,c,b*.52)
    if wood and not lod:
        from nae import umaru
        for i in range(nb):
            if i!=open_ and i not in kitch:umaru(m,X[i]+.02,zm+.02,X[i+1]-.02,d/2+.26,b+.24,cols=1);m.box(X[i]+.02,b+.08,d/2+.20,X[i+1]-.02,b+.235,d/2+.25,(PAINT,REDD),.008,.8,ax=0);[m.box(x_-.08,b-.02,d/2+.06,x_+.08,b+.10,d/2+.24,(GRAN,GR),.015,.5) for x_ in(X[i]+.30,(X[i]+X[i+1])/2,X[i+1]-.30)]
        for i in range(nb):
            if i!=open_ and i not in kitch:m.solid(X[i],zm,X[i+1],d/2+.26,b-1,b+.1) if 0 else None
    if sign:board_(m,sign,.42,yc+.10,d/2+.34,.2) if 0 else (m.push((X[open_]+X[open_+1])/2,0,0),board_(m,sign,.42,yc+.12,d/2+.32,.2),m.pop())
    return m
def gable2(m,L,d,yax,ends): # same roof, running past one or both ends
    e=.55;a=e if ends[0] else 0;c=e if ends[1] else 0;m.push((c-a)/2,0,0);w=L+a+c
    r=gable(m,w,d,yax,1.05,0,ends);m.pop();return r
def slab(m,P,y,rg,col,th=.10,bev=.022,buf=None): # one flat stone with worn edges
    P=np.asarray(P,float);n=len(P);c=P.mean(0);Q=c+(P-c)*(1-bev/np.maximum(np.linalg.norm(P-c,axis=1,keepdims=True),.1)*1.2);tx,tz=rg.normal(0,.004,2);h=lambda q:y+(q[:,0]-c[0])*tx+(q[:,1]-c[1])*tz;k=buf['k'];o=rg.random(2);V=np.r_[np.c_[Q[:,0],h(Q),Q[:,1]],np.c_[P[:,0],h(P)-bev*.8,P[:,1]],np.c_[P[:,0],h(P)-th,P[:,1]]];d=(P-c)/np.linalg.norm(P-c,axis=1,keepdims=True);N=np.r_[np.tile([0,1.,0],(n,1)),np.c_[d[:,0]*.75,np.full(n,.66),d[:,1]*.75],np.c_[d[:,0],np.full(n,.05),d[:,1]]];i=np.arange(n);j=(i+1)%n;T_=np.r_[[[0,b+1,b] for b in range(1,n-1)],np.c_[i,j,i+n],np.c_[j,j+n,i+n],np.c_[i+n,j+n,i+2*n],np.c_[j+n,j+2*n,i+2*n]]
    q=lin(col)*rg.uniform(.80,1.10)*np.array([1,rg.uniform(.965,1.01),rg.uniform(.90,1.02)]);buf['P'].append(V);buf['N'].append(N);buf['U'].append((np.c_[V[:,0],V[:,2]]+np.r_[d*0,d*bev*.6,d*th])/1.5+o);buf['T'].append(T_+k);buf['C'].append(np.tile(q,(3*n,1)));buf['k']+=3*n
def flush(m,b,mat=GRAN):
    j=m.jit;m.jit=0;m.add(np.concatenate(b['P']),np.concatenate(b['N']),np.concatenate(b['U']),np.concatenate(b['T']),(mat,'#ffffff'),tint=np.concatenate(b['C']),raw=True);m.jit=j
def nb_():return dict(P=[],N=[],U=[],T=[],C=[],k=0)
def rough(m,x0,z0,x1,z1,rg,holes,buf,y=.055): # thin, irregular slabs of the court
    z=z0
    while z<z1-.2:
        h=rg.uniform(.80,1.35);z2=min(z+h,z1);z2=z1 if z1-z2<.5 else z2;x=x0-rg.uniform(0,.8)
        while x<x1:
            w=rg.uniform(.85,1.9);g=lambda:rg.uniform(.012,.05);a,b=max(x,x0)+g(),min(x+w,x1)-g();x+=w
            if b-a<.25:continue
            c,d=z+g(),z2-g();cx,cz=(a+b)/2,(c+d)/2;sk=rg.normal(0,.05,4)
            if any(a<q[2]+.0 and b>q[0]-.0 and c<q[3] and d>q[1] for q in holes):
                f=[q for q in holes if a<q[2] and b>q[0] and c<q[3] and d>q[1]][0]
                if a<f[0]-.35:b=f[0]-.02
                elif b>f[2]+.35:a=f[2]+.02
                elif c<f[1]-.35:d=f[1]-.02
                elif d>f[3]+.35:c=f[3]+.02
                else:continue
            e=[(a+rg.uniform(.02,.12),c),(b-rg.uniform(.02,.12),c),(b,c+rg.uniform(.02,.12)),(b-abs(sk[0])*.6,d-rg.uniform(.02,.12)),(b-rg.uniform(.04,.14),d),(a+rg.uniform(.04,.14),d-abs(sk[1])*.4),(a+abs(sk[2])*.5,d-rg.uniform(.03,.12)),(a,c+rg.uniform(.03,.12))][::-1];slab(m,e,y+rg.normal(0,.008),rg,rg.choice(['#ddd2c4','#d2c8bc','#e2d3c0','#cbc4ba']),buf=buf)
        z=z2
def way(m,x0,z0,x1,z1,ax,buf,rg,lanes=((-2.3,-.98,.085),(-.95,.95,.15),(.98,2.3,.085))): # raised three-lane royal way along x or z through its middle
    for l0,l1,y in lanes:
        a,b=(z0,z1) if ax==2 else(x0,x1);c=((x0+x1)/2 if ax==2 else(z0+z1)/2);p=a
        while p<b-.05:
            q=p+rg.uniform(.9,1.6);q=b if b-q<.5 else q;g=.008;r=[(c+l0+g,p+g),(c+l1-g,p+g),(c+l1-g,q-g),(c+l0+g,q-g)];r=r if ax==2 else [(u,v) for v,u in r][::-1];slab(m,r[::-1],y+rg.normal(0,.003),rg,'#e4dacb',th=.24,bev=.012,buf=buf);p=q
def pave(lod): # court floor in front of the throne hall, royal ways, rank stones. x,z from the hall; heights are added to the ground
    m=Mesh(40,0);rg=m.rg;b=nb_();gz=65.2;hol=[(-18.45,-11.95,18.45,19.35),(-3.0,19.3,3.0,21.1),(-10.7,19.3,-8.1,21.1),(8.1,19.3,10.7,21.1),(18.4,4.2,20.2,6.8),(-20.2,4.2,-18.4,6.8),(-2.33,20.9,2.33,gz),(-9.95,65.0,9.4,66)]
    rough(m,-25.1,-14.2,24.6,gz,rg,hol,b)
    way(m,-1,21.2,1,63.4,2,b,rg);m.quad([-25.1,.018,gz],[24.6,.018,gz],[24.6,.018,-14.2],[-25.1,.018,-14.2],(EARTH2,'#8f8468'),seg=2.);k0=len(m.c)-1
    way(m,-57.5,95.2,34.2,97.2,0,b,rg);way(m,-1.3,77.3,.7,93.85,2,b,rg)
    for s in(1,-1): # rank stones: civil officials east, military west
        for i in range(12):
            x,z=s*5.2,24.6+i*3.15;m.push(x,0,z);m.box(-.20,-.1,-.13,.20,.14,.13,(GRAN,GR),.015,.5);m.box(-.155,.14,-.075,.155,.86,.075,(GRAN,'#ded5c8'),.012,.5);m.box(-.185,.86,-.10,.185,.92,.10,(GRAN,GR),.02,.5);art(m,[-.135,.19,.0765],[.135,.19,.0765],[.135,.83,.0765],[-.135,.83,.0765],'r%d'%i,seg=1);m.pop();m.solid(x-.2,z-.13,x+.2,z+.13,-.2,.9)
    a=np.linspace(0,2*PI,15)
    for x,z in[(s*q,w) for s in(1,-1) for q in(8.6,13.2) for w in(23.2,31,39)]:m.push(x,.07,z,.4);m.tube(np.c_[np.sin(a)*.07,np.full(15,.012),np.cos(a)*.07],.011,(BRONZE,'#4a423c'),6,cap=False);m.box(-.03,-.02,-.10,.03,.02,-.05,(BRONZE,'#4a423c'),.004);m.pop()
    flush(m,b);return m
def soil(m,x0,z0,x1,z1,y,rg):
    nx,nz=int((x1-x0)/.35),max(2,int((z1-z0)/.35));X_=np.linspace(x0,x1,nx+1);Z_=np.linspace(z0,z1,nz+1);G=np.stack(np.meshgrid(X_,Z_,indexing='ij'),-1);H_=y+rg.normal(0,.025,G.shape[:2])+.05*np.sin((Z_-z0)/(z1-z0)*PI)[None];P=np.stack([G[...,0],H_,G[...,1]],-1);n=np.cross(P[0,1]-P[0,0],P[1,0]-P[0,0]);m.grid(P,G/3.,(EARTH2,'#8a745a'),flip=n[1]<0,cu=False)
def gwall(m,L,h,y,rg,z=0): # palace garden wall: stone foot, brick bands in lime, tiled coping
    lod=m.lod;d=.42;m.push(0,0,z)
    for a in(0,PI):
        m.push(0,0,0,a)
        if lod:m.box(-L/2,y-.9,0,L/2,y+.75,d/2+.05,(GRAN,GR),0,3);m.quad([-L/2,y+.75,d/2],[L/2,y+.75,d/2],[L/2,y+h,d/2],[-L/2,y+h,d/2],(LIME,'#b8a090'),seg=3)
        else:
            st2(m,-L/2,L/2,y+.36,y+.74,d/2+.05,rg,dep=.24);st2(m,-L/2,L/2,y-.02,y+.36,d/2+.06,rg,dep=.24);st2(m,-L/2,L/2,y-.9,y-.02,d/2+.07,rg,big=True,dep=.24);m.box(-L/2,y+.74,0,L/2,y+h,d/2-.012,(LIME,'#e6dccb'),0,.8,ax=0,skip='z-')
            br=proto(lambda q:q.box(-.5,-.5,0,.5,.5,.022,(FINE,'#ffffff'),.004,2,skip='z-'),'brick');O=[];C=[];T_=[];n=int((h-.80)/.082)
            for r in range(n):
                k=int(L/.27)
                for i in range(k):
                    x=-L/2+(i+.5+(.25 if r%2 else -.25))*L/k
                    O.append((x,y+.80+(r+.5)*.082,d/2-.012));c=np.array([.92,.76,.72])*rg.uniform(.75,1.1);c=c if (r%7) not in(3,) else np.array([.55,.62,.85])*rg.uniform(.9,1.1);C.append(c);T_.append(np.diag([L/k-.022,.060,1]))
            m.scatter(br,np.array(T_),np.array(O),tint=.02,cols=np.array(C))
        m.pop()
    gable(m,L,.34,y+h-.42,.36,0,(0,0),slope=.52,plain=True);m.solid(-L/2,-.3,L/2,.3,y-1,y+h);m.pop()
def bed(lod,L=14.): # stepped flower bed against the slope behind the hall, and the wall above it
    m=Mesh(41,lod);rg=m.rg
    for z,y in((0,.72),(-1.75,1.40)):
        if lod:m.box(-L/2,-.8,z-.35,L/2,y,z,(GRAN,GR),0,3)
        else:st2(m,-L/2,L/2,y-.17,y,z,rg,big=True);st2(m,-L/2,L/2,y-.72,y-.17,z-.03,rg,big=True);st2(m,-L/2,L/2,-.8 if not z else .3,y-.72,z-.02,rg,big=True)
        m.solid(-L/2,z-.35,L/2,z,-1,y)
    if lod:m.quad([-L/2,.66,-.3],[L/2,.66,-.3],[L/2,.66,-1.7],[-L/2,.66,-1.7],(EARTH2,'#8a745a'),seg=3);m.quad([-L/2,1.34,-2.],[L/2,1.34,-2.],[L/2,1.34,-3.8],[-L/2,1.34,-3.8],(EARTH2,'#8a745a'),seg=3)
    else:soil(m,-L/2,-1.80,L/2,-.30,.665,rg);soil(m,-L/2,-3.80,L/2,-2.05,1.345,rg)
    m.floor(-L/2,-1.75,L/2,0,.68);m.floor(-L/2,-3.9,L/2,-1.75,1.36);gwall(m,L,2.15,1.36,rg,-3.95);return m
def geum(lod,L=12.9,W=12.5,cs=(-2.9,2.9),ra=2.35,seed=42): # stone bridge of 1411 on two arches; the way runs along z
    m=Mesh(seed,lod);rg=m.rg;cam=lambda s:.34*(1-(2*s/L)**2);yb=-1.05;hy=lambda s:cam(s)-.42
    out=[(-L/2-.6,-3.6)]
    for c in cs:t=np.linspace(PI,0,17);out+=[(c-ra,-3.6)]+[(c+math.cos(a)*ra,yb-ra+.55+math.sin(a)*ra*1.0) for a in t]+[(c+ra,-3.6)]
    out+=[(L/2+.6,-3.6)]+[(s,hy(s)) for s in np.linspace(L/2+.6,-L/2-.6,15)];m.push(0,0,0,-PI/2);m.poly(out,W-.3,(GRAN,'#cfc6ba'),0);m.pop()
    vs=proto(lambda q:q.poly([(-.272,0),(.272,0),(.330,.50),(-.330,.50)],.5,(GRAN,'#dcd2c4'),.02),'vous');O=[];T_=[]
    for sd in(1,-1):
        for c in cs:
            for i in range(13):a=PI*(i+.5)/13;O.append((sd*(W/2-.20),yb-ra+.55+math.sin(a)*ra,c+math.cos(a)*ra));T_.append(rotm(0,PI/2-a+0)@np.diag([.9,1,1.08]))
        m.push(0,0,0,sd*PI/2)
        if not lod:
            for s0 in np.linspace(-L/2-.6,L/2+.4,10)[:-1]:pass
        m.pop()
        P=np.array([[sd*(W/2+.02),hy(s)+.10,s] for s in np.linspace(-L/2-.6,L/2+.6,12)]);[m.beam(P[i],P[i+1],.34,.30,(GRAN,GR),bv=.015) for i in range(11)]
    m.scatter(vs,np.array(T_),np.array(O),tint=.08)
    n=15;S_=np.linspace(-L/2-.6,L/2+.6,n+1)
    for a,b_ in zip(S_[:-1],S_[1:]): # deck in three lanes, the middle one raised for the king
        for l0,l1,dy in((-W/2+.1,-1.25,0),(-1.23,1.23,.07),(1.25,W/2-.1,0)):
            x=l0
            while x<l1-.05:
                e=min(l1,x+rg.uniform(1.1,1.8)) if l1-l0>3 else l1;e=l1 if l1-e<.6 else e;y0,y1=cam(a)+dy,cam(b_)+dy;j=rg.normal(0,.002);m.push((x+e)/2,(y0+y1)/2-.12+j,(a+b_)/2,0,-math.atan2(y1-y0,b_-a));m.box(-(e-x)/2+.005,-.12,-(b_-a)/2+.004,(e-x)/2-.005,.12,(b_-a)/2-.004,(GRAN,lin(GR)*rg.uniform(.85,1.08)),.014 if not lod else 0,.7,ax=0,skip='y-');m.pop();x=e
        m.floor(-W/2,a,W/2,b_,(cam(a)+cam(b_))/2+.02);m.floor(-1.23,a,1.23,b_,(cam(a)+cam(b_))/2+.09)
    pz=np.linspace(-L/2+.1,L/2-.1,5)
    for sd in(1,-1):
        x=sd*(W/2-.22)
        for i,z in enumerate(pz):
            y=cam(z);h=1.02;m.box(x-.14,y-.1,z-.14,x+.14,y+h,z+.14,(GRAN,GR),.018,.6);end=i in(0,4)
            if end: # seated guardian beasts on the end posts
                f=1 if i==4 else -1;m.push(x,y+h,z,0 if f>0 else PI);g=(GRAN,'#d2cabd');m.lathe([(0,.0),(.13,.0),(.15,.06),(.13,.20),(.09,.30),(0,.34)],g,10);m.lathe([(0,.0),(.09,.03),(.115,.10),(.10,.18),(.05,.23),(0,.24)],g,10,0,.27,.07);m.lathe([(0,.0),(.055,.01),(.06,.06),(0,.10)],g,8,0,.31,.17);[(m.tube([[q*.07,.20,.09],[q*.08,.10,.15],[q*.075,.02,.17]],[.045,.04,.045],g,7),m.lathe([(0,0),(.03,.02),(.02,.07),(0,.08)],g,7,q*.075,.46,.04)) for q in(1,-1)];m.pop()
            else:m.lathe([(0,.24),(.06,.21),(.105,.13),(.08,.06),(.12,.03),(.13,0)],(GRAN,GR),12,x,y+h,z)
        for a,c in zip(pz[:-1],pz[1:]):
            y0,y1=cam(a),cam(c);k=4
            for i in range(k+1):s=a+.14+(c-a-.28)*i/k;y=y0+(y1-y0)*i/k;m.lathe([(.05,.30),(.09,.22),(.055,.12),(.075,.04),(.08,0)],(GRAN,GR),8,x,y+.36,s) if 0<i<k else None
            m.beam([x,y0+.20,a+.1],[x,y1+.20,c-.1],.20,.36,(GRAN,GR),bv=.014);m.beam([x,y0+.78,a+.1],[x,y1+.78,c-.1],.20,.20,(GRAN,GR),bv=.03)
        m.solid(x-.16,-L/2,x+.16,L/2,-1,1.4)
    return m
La,Lb=12.95,11.6
KIND=dict(inj=inj,don=don,seon=seon,pave=pave,bed=bed,geum=geum,
 injm=lambda l:gate(l,sign='s:仁政門'),jin=lambda l:gate(l,13.,6.,3,.6,4.1,0,'s:進善門',1.55,2.1,False,1.12,.22),suk=lambda l:gate(l,13.,6.,3,.6,4.1,0,'s:肅章門',1.55,2.1,False,1.12,.22),
 seonm=lambda l:sgate(l),
 cor=lambda l:cor(l,La),corw=lambda l:cor(l,La,styles=['win','wall','door','win'],seed=27),core=lambda l:cor(l,La,ends=(0,1),seed=28),corf=lambda l:cor(l,La,ends=(1,0),seed=33),corg=lambda l:cor(l,La,open_=1,sign='s:光範門',seed=29),corh=lambda l:cor(l,La,open_=2,sign='s:崇範門',seed=30),
 cork=lambda l:cor(l,Lb,seed=35),corke=lambda l:cor(l,Lb,ends=(0,1),seed=36),corkf=lambda l:cor(l,Lb,ends=(1,0),seed=37),cor2=lambda l:cor(l,Lb/2,2,seed=31),
 cors=lambda l:cor(l,10.4,4,3.4,2.75,.40,mid=False,seed=32),corsa=lambda l:cor(l,13.,5,3.4,2.75,.40,ends=(1,0),mid=False,seed=38),corsb=lambda l:cor(l,13.,5,3.4,2.75,.40,ends=(0,1),mid=False,seed=39),corsg=lambda l:cor(l,8.6,3,3.4,2.75,.40,ends=(0,1),mid=False,seed=40),corsh=lambda l:cor(l,10.4,4,3.4,2.75,.40,ends=(1,0),mid=False,seed=41))
TL=np.array([.232,.140,.073]);HAL='inj don injm jin suk seon seonm'.split()
def lac(u,c): # smooth, well kept paint: the palace was repainted regularly
    k=c[:,3]==PAINT;c=c.copy();u=np.array(u,float);c[k,:3]=np.minimum(c[k,:3]*.86/TL,7.9);u[k]*=SC[PAINT]/SC[FINE];c[k,3]=FINE;return u,c
def build(kind='inj',lod=0):
    m=KIND[kind](lod)
    if kind in('pave','bed','geum') and kind!='bed':return m
    for i in range(len(m.c)):m.u[i],m.c[i]=lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):p,n,u,c,t=ar;u,c=lac(u,c);m.inst[i]=(pn+'_p',(p,n,u,c,t),M,o,cc)
    return m
