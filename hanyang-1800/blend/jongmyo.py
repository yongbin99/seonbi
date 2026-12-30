# Jongmyo, the shrine of the kings, as in early summer 1800. build(kind, lod)
from pkit import *
import palace as Pl,nae as Na,huwon as Hu,house as Hs
from palace import sides,cols_,headbeams,outer,ik,gable,gable2,board_,slab,flush,nb_,rough,way,soil,cens
from nae import yard,umaru,mats,bookrack,sdesk
from huwon import pav,pond,rect,circ,D_,W_,DO,V_,sp
from chang import og
Hs.BZ=.0015;LACR='#5a1a12';LACB='#241a17';BR='#8d9094'
PL=dict(style='plank');PO=dict(style='plank',open_=1);BA=dict(style='bars',low=.3)
def brick(m,x0,x1,y0,y1,z,rg,sg=1,c=(.62,.50,.44)): # wall face of dark brick in lime joints, facing sg*z
    a=0 if sg>0 else PI;m.push(0,0,z,a);X0,X1=(x0,x1) if sg>0 else(-x1,-x0)
    if m.lod:m.quad([X0,y0,0],[X1,y0,0],[X1,y1,0],[X0,y1,0],(LIME,'#8c7a6c'),seg=3);m.pop();return
    m.box(X0,y0,-.12,X1,y1,0,(LIME,'#d6cbb8'),0,.8,ax=0,skip='z-');br=proto(lambda q:q.box(-.5,-.5,0,.5,.5,.022,(FINE,'#ffffff'),.004,2,skip='z-'),'brick');O=[];C=[];T_=[];n=max(1,int(round((y1-y0)/.092)));h=(y1-y0)/n;k=max(1,int(round((X1-X0)/.31)));w=(X1-X0)/k
    for r in range(n):
        E=[X0+i*w for i in range(k+1)] if r%2 else [X0]+[X0+(i+.5)*w for i in range(k)]+[X1]
        for p,q in zip(E[:-1],E[1:]):O.append(((p+q)/2,y0+(r+.5)*h,0));T_.append(np.diag([q-p-.020,h-.018,1]));C.append(np.array(c)*rg.uniform(.76,1.12))
    m.scatter(br,np.array(T_),np.array(O),tint=.02,cols=np.array(C));m.pop()
def ftile(m,x0,z0,x1,z1,y,s=.37):paving(m,x0,z0,x1,z1,y,s if not m.lod else 3.,BR)
def cab(m,x,z,y,w,h,d,c=LACR): # lacquered cabinet with two doors and brass fittings
    m.push(x,y,z);k=(FINE,c);g=(BRONZE,'#c8a24e');m.box(-w/2-.03,0,-d/2-.02,w/2+.03,.10,d/2+.03,(FINE,LACB),.01);m.box(-w/2,.10,-d/2,w/2,h-.07,d/2,k,.012,.6);m.box(-w/2-.05,h-.07,-d/2-.03,w/2+.05,h,d/2+.05,k,.014)
    for s in(-1,1):
        a,b=sorted((s*.012,s*(w/2-.07)));m.box(a,.18,d/2,b,h-.15,d/2+.022,k,.008,.6)
        for y_ in(.32,h-.30):m.box(*sorted((s*(w/2-.10),s*(w/2-.02)))[:1],y_-.05,d/2+.004,sorted((s*(w/2-.10),s*(w/2-.02)))[1],y_+.05,d/2+.027,g,.003)
    m.lathe([(0,.03),(.05,.026),(.06,0)],g,14,0,0,0) if 0 else m.box(-.07,h*.5-.07,d/2+.02,.07,h*.5+.07,d/2+.030,g,.004);m.box(-.012,h*.5-.12,d/2+.03,.012,h*.5-.02,d/2+.045,g,.003);m.solid(-w/2,-d/2,w/2,d/2,-.5,h);m.pop()
def vessels(m,x0,x1,z0,z1,y): # bamboo baskets on the left, wooden stands on the right, grain vessels and cups between
    rg=m.rg
    def pyeon(q):q.lathe([(0,.15),(.080,.15),(.088,.17),(.094,.165),(.082,.12),(.022,.09),(.020,.05),(.062,.008),(.064,0)],(MAT,'#a8885a'),14)
    def du(q):q.lathe([(0,.235),(.016,.23),(.018,.21),(.06,.195),(.088,.165),(.090,.15),(.082,.115),(.024,.085),(.022,.05),(.064,.010),(.066,0)],(FINE,'#4a1c14'),14)
    def bo(q):q.box(-.12,.03,-.09,.12,.12,.09,(BRONZE,'#8f7f58'),.02);q.box(-.10,0,-.07,.10,.03,.07,(BRONZE,'#8f7f58'),.006);q.box(-.125,.12,-.095,.125,.16,.095,(BRONZE,'#97875e'),.03);q.box(-.05,.16,-.03,.05,.185,.03,(BRONZE,'#97875e'),.01)
    def jak(q):q.lathe([(0,.10),(.026,.10),(.040,.17),(.046,.172),(.036,.095),(.0,.075)],(BRONZE,'#a08c58'),14);[q.tube([[math.sin(a)*.02,.09,math.cos(a)*.02],[math.sin(a)*.05,0,math.cos(a)*.05]],.006,(BRONZE,'#a08c58'),5) for a in(0,2.1,4.2)]
    I=np.tile(np.eye(3),(12,1,1));w=(x1-x0);g=lambda a:np.array([(a+i*.20,y,z0+.12+j*(z1-z0-.24)/3) for i in range(3) for j in range(4)])
    m.scatter(proto(pyeon,'pyeon'),I,g(x0+.12),tint=.08);m.scatter(proto(du,'du'),I,g(x1-.52),tint=.08);c=(x0+x1)/2
    m.scatter(proto(bo,'bogwe'),I[:4],np.array([(c+a,y,z0+.18+b) for a in(-.17,.17) for b in(0,.26)]),tint=.05);m.scatter(proto(jak,'jak'),I[:3],np.array([(c+a,y,z1-.14) for a in(-.18,0,.18)]),tint=.05)
def table(m,x,z,y,w,d,h,c=LACB,top=.05):
    m.push(x,y,z);k=(FINE,c);m.box(-w/2,h-top,-d/2,w/2,h,d/2,k,.01,.6,ax=0);m.box(-w/2+.05,h-top-.10,-d/2+.05,w/2-.05,h-top,d/2-.05,k,.006,.6,ax=0)
    for a in(-1,1):
        for b in(-1,1):m.box(a*(w/2-.09)-.035,0,b*(d/2-.09)-.035,a*(w/2-.09)+.035,h-top-.05,b*(d/2-.09)+.035,k,.008,.6)
        m.box(-w/2+.10,.14,a*(d/2-.09)-.018,w/2-.10,.19,a*(d/2-.09)+.018,k,.005,.6,ax=0)
    m.solid(-w/2,-d/2,w/2,d/2,-.5,h);m.pop()
def blind(m,x0,x1,y0,y1,z,up=False): # fine bamboo blind with a cloth border
    w=x1-x0
    if up:m.tube([[x0+.05,y1-.10,z],[x1-.05,y1-.10,z]],.085,(MAT,'#b99a4e'),10);[m.tube([[x,y1,z+.09],[x,y1-.22,z+.09]],.012,(CLOTH,'#7a2434'),6) for x in(x0+w*.22,x1-w*.22)];y0=y1-.08
    for sg in(1,-1):
        k=lambda a,b,c,d,q,mt:m.quad(*([[a,b,z+sg*q],[c,b,z+sg*q],[c,d,z+sg*q],[a,d,z+sg*q]] if sg>0 else [[c,b,z+sg*q],[a,b,z+sg*q],[a,d,z+sg*q],[c,d,z+sg*q]]),mt,seg=.9)
        if not up:k(x0+.02,y0,x1-.02,y1,.006,(MAT,'#b99a4e'))
        for a,c in((x0+.02,x0+.16),(x1-.16,x1-.02),(x0+w/3-.05,x0+w/3+.05),(x1-w/3-.05,x1-w/3+.05)):
            if not up:k(a,y0,c,y1,.010,(CLOTH,'#3a4a68'))
        k(x0+.02,y1-.20,x1-.02,y1,.014,(CLOTH,'#3a4a68'))
        if not up:k(x0+.02,y0,x1-.02,y0+.12,.012,(CLOTH,'#3a4a68'))
def niche(m,x0,x1,zb,zn,b,yh,state,rg): # raised wooden recess behind the blind. state: shut, open, empty
    y=b+.48;w=(FINE,'#6a2c1c');m.box(x0,b,zn-.06,x1,y-.05,zn+.02,w,.006,.7,ax=0);umaru(m,x0,zb,x1,zn+.04,y,1) if state!='shut' else m.quad([x0,y,zn],[x1,y,zn],[x1,y,zb],[x0,y,zb],(PLANK,'#6a4630'),seg=2)
    m.solid(x0,zb,x1,zn+.02,b-1,b+.5)
    for x,sg in((x0,1),(x1,-1)):m.push(x,0,0,sg*PI/2);z0,z1=(-zn,-zb) if sg>0 else(zb,zn);m.quad([z0,y,.03],[z1,y,.03],[z1,yh+.5,.03],[z0,yh+.5,.03],(PLANK,'#7a4a30'),seg=.8);m.pop()
    m.quad([x0,yh+.45,zb],[x1,yh+.45,zb],[x1,yh+.45,zn],[x0,yh+.45,zn],(PLANK,'#7a4a30'),seg=.9)
    if state=='shut':blind(m,x0+.04,x1-.04,y+.02,yh,zn-.02);return
    c=(x0+x1)/2
    if state=='empty':return
    blind(m,x0+.04,x1-.04,y,yh,zn-.02,True);k=y+.006;cab(m,c,zb+.62,k,1.42,1.92,.78);cab(m,x0+.62,zb+.55,k,.88,1.30,.62);cab(m,x1-.62,zb+.55,k,.88,1.30,.62,'#3a1a14')
    m.push(c,k,zb+1.62);m.box(-.80,0,-.36,.80,.30,.36,(FINE,LACR),.02,.6);m.box(-.74,.30,-.30,.74,.36,.30,(CLOTH,'#b8963c'),.02,.5);m.box(-.80,.30,-.36,.80,.78,-.31,(FINE,LACR),.012,.6);[m.box(s*.80-.02,.30,-.34,s*.80+.02,.54,.20,(FINE,LACR),.008) for s in(1,-1)]
    m.box(-.16,.36,-.12,.16,.42,.08,(FINE,LACB),.01);m.box(-.085,.42,-.07,.085,.70,.02,(FINE,'#c8a878'),.02);m.pop() # stool with the tablet in its case
def hall(lod,seed,L,n,st,d=12.4,zf=2.9,zn=-2.4,b=.6,hc=3.8,r=.23,ends=(0,0),ov=1.9,step=None,out=1.35):
    # one stretch of a shrine hall: open bay in front, plank doors, one long room, a recess for every king. st: per chamber (door open, recess state)
    m=Mesh(seed,lod);rg=m.rg;X=np.linspace(-L/2,L/2,n+1);yc=b+hc;F=d/2;pf=F+out;H=L/2
    for sg,q in((1,pf),(-1,F+.95)):
        m.push(0,0,0,0 if sg>0 else PI)
        x0,x1=[-H-(.62 if ends[0] else 0),H+(.62 if ends[1] else 0)][::sg];x0,x1=x0*sg,x1*sg
        if lod:m.box(x0,-.4,q-.5,x1,b,q,(GRAN,GR),0,3)
        else:st2(m,x0,x1,b-.22,b,q,rg,big=True);st2(m,x0,x1,-.10,b-.22,q-.03,rg,big=True);st2(m,x0,x1,-.7,-.10,q-.02,rg,big=True)
        m.pop()
    for s,on in zip((-1,1),ends):
        if on:m.push(0,0,0,s*PI/2);(m.box(-pf if s>0 else -F-.95,-.4,H-.3,F+.95 if s>0 else pf,b,H+.62,(GRAN,GR),0,3) if lod else (st2(m,*((-pf,F+.95) if s>0 else(-F-.95,pf)),b-.22,b,H+.62,rg,big=True),st2(m,*((-pf,F+.95) if s>0 else(-F-.95,pf)),-.4,b-.22,H+.59,rg,big=True)));m.pop()
    m.floor(-H-(.6 if ends[0] else .03),-F-.95,H+(.6 if ends[1] else .03),pf,b)
    if step is not None:
        x=(X[step]+X[step+1])/2
        for i in range(2):h=b*(2-i)/3;(m.box(x-1.7,-.3,pf-.05,x+1.7,h,pf+.36*(i+1),(GRAN,GR),0,3,ax=0) if lod else st2(m,x-1.7,x+1.7,h-b/3-(.3 if i else 0),h,pf+.36*(i+1),rg,big=True,dep=.42));m.floor(x-1.7,pf-.1,x+1.7,pf+.36*(i+1),h)
    if lod:m.quad([-H,b,pf],[H,b,pf],[H,b,-F],[-H,b,-F],(GRAN,BR),seg=4)
    else:slabs(m,-H-(.2 if ends[0] else 0),F+.28,H+(.2 if ends[1] else 0),pf-.42,b,rg,.9);ftile(m,-H,zn+.02,H,F+.28,b)
    R=gable2(m,L,d,yc+.66,ends) if 0 else None
    e=.62;a_,c_=(e if ends[0] else 0),(e if ends[1] else 0);m.push((c_-a_)/2,0,0);r_=Mesh.__new__(Mesh) if 0 else None;gw=m.p.__len__();R=gableA(m,L+a_+c_,d,yc+.66,ov,ends,L,(a_,c_));m.pop()
    top=lambda z:float(R.S(0,z,abs(z)/R.B)[1])-.42
    cx=X if ends[1] else X[:-1]
    for x in cx:
        column(m,x,F,b,yc,r,head=1);m.solid(x-r,F-r,x+r,F+r,b-1,yc);column(m,x,zf,b,top(zf)-.05,r*1.04);m.solid(x-r,zf-r,x+r,zf+r,b-1,yc)
        if not lod:
            column(m,x,zn,b,top(zn)-.05,r*1.04);beamz(m,zf+.2,F-.12,yc-.02,x,.42,.28,'beam2');y0=yc+.30;beamz(m,-F+.1,zf-.2,y0,x,.56,.36)
            q=d*.25;h1=top(q)-.15;beamz(m,-q-.3,q+.3,h1-.05,x,.42,.30);[m.box(x-.12,y0+.0,s*q-.12,x+.12,h1-.40,s*q+.12,(PAINT,GRN),.01) for s in(-1,1)];m.box(x-.14,h1-.06,-.14,x+.14,top(0)-.1,.14,(PAINT,GRN),.01)
    S=[(0,X,F)];headbeams(m,S,yc,r);ik(m,S,yc)
    for z in((-d*.25,0,d*.25) if not lod else ()):m.tube([[-H,top(z),z],[H,top(z),z]],.15,(PAINT,GRN),12,seg=1.4,cap=False)
    if not lod:m.tube([[-H,top(zf)-.02,zf],[H,top(zf)-.02,zf]],.13,(PAINT,GRN),10,seg=1.4,cap=False);m.tube([[-H,yc+.66,-F],[H,yc+.66,-F]],.145,(PAINT,GRN),10,seg=1.4,cap=False)
    # wall of doors
    for i in range(n):
        a,c=X[i]+r*.8,X[i+1]-r*.8;fill(m,(a,c),(b,yc-.10),'plank',rg,z=zf,open_=int(st[i][0]))
        if lod:m.quad([X[i],yc-.1,zf],[X[i+1],yc-.1,zf],[X[i+1],top(zf),zf],[X[i],top(zf),zf],(LIME,'#d8d0be'),seg=4)
        else:beamx(m,a,c,yc+.24,zf,.34,.26,'beam');m.box(a,yc+.24,zf-.05,c,top(zf)-.08,zf+.05,(LIME,'#efe8d6'),.003,.8)
    # back wall: dressed stone below, brick above, limewashed inside
    m.push(0,0,0,PI)
    if lod:m.quad([-H,-.1,F+.12],[H,-.1,F+.12],[H,yc+.6,F+.12],[-H,yc+.6,F+.12],(LIME,'#94867a'),seg=4)
    else:hwabang(m,-H,H,b-.02,b+1.12,F+.02,rg);m.box(-H,b+1.12,F-.12,H,b+1.24,F+.13,(GRAN,GR),.01,1.2,ax=0)
    m.pop();brick(m,-H,H,b+1.24,yc+.50,-F-.10,rg,-1) if not lod else None
    if not lod:m.quad([-H,b,-F+.13],[H,b,-F+.13],[H,yc+.6,-F+.13],[-H,yc+.6,-F+.13],(LIME,'#e6dfce'),seg=1.4)
    m.solid(-H,-F-.15,H,-F+.15,b-1,yc)
    for s,on in zip((-1,1),ends): # end walls behind the open bay
        if not on:continue
        x=s*H;m.solid(x-.2,-F,x+.2,zf,b-1,yc);m.push(x,0,0,s*PI/2);p,q=(-zf,F) if s>0 else(-F,zf)
        if lod:m.quad([p,b,.14],[q,b,.14],[q,yc+.6,.14],[p,yc+.6,.14],(LIME,'#94867a'),seg=4)
        else:hwabang(m,p,q,b-.02,b+1.12,.03,rg);brick(m,p,q,b+1.12,yc+.5,.13,rg);m.quad([q,b,-.12],[p,b,-.12],[p,yc+.5,-.12],[q,yc+.5,-.12],(LIME,'#e6dfce'),seg=1.4)
        m.pop()
    if lod:return m
    yh=b+2.95
    for i in range(n):
        a,c=X[i]+.05,X[i+1]-.05;niche(m,a,c,-F+.15,zn,b,yh,st[i][1],rg);p,q=X[i]+r,X[i+1]-r;beamx(m,p,q,yh+.36,zn,.36,.24,'beam');m.box(p,yh+.36,zn-.05,q,top(zn)-.08,zn+.05,(LIME,'#e6dfce'),.003,.8)
        x=(a+c)/2
        if st[i][1]!='empty':
            table(m,x,zn+.95,b,2.1,.92,.86,LACB);table(m,x,zn+2.35,b,.72,.44,.52,LACR);m.push(x,b+.52,zn+2.35);cens(m,.30);m.pop()
            if st[i][1]=='open':
                vessels(m,x-1.0,x+1.0,zn+.53,zn+1.37,b+.86)
                for s in(1,-1):Na.candle(m,x+s*1.36,zn+1.0,b,1.35)
    return m
def gableA(m,w,d,yax,ov,ends,L,e): # gable roof whose end boards stand at the end columns of the stretch
    R=gable(m,w,d,yax,ov,0,(0,0),p=.31,slope=.60,kr=7)
    for s,on in zip((-1,1),ends):
        if not on:continue
        A=w/2;B=R.B;R.mangwa(np.array([s*A,float(R.S(0,0,0)[1])+.12,0]),(s,0,0),.50,.40)
        for sz in(1,-1):q=np.linspace(0,B-.12,11);P=R.S(np.full(11,s*(A-.06)),sz*q,q/B);R.rail(P+np.array([0,-.03,0]),.06,.44,(PAINT,RED))
        z=np.linspace(-d/2,d/2,11);x_=s*(A-(e[0] if s<0 else e[1]));t=R.S(np.full(11,x_),z,np.abs(z)/B)[:,1]-.20;m.push(x_,0,0,PI/2);m.poly([(-d/2,yax-.12),(d/2,yax-.12)]+[(a,max(yax-.02,b+.03)) for a,b in zip(z[::-1],t[::-1])],.12,(LIME,'#efe8d6'),0);m.pop()
        for q in(-d*.25,0,d*.25):y=float(R.S(0,q,abs(q)/B)[1])-.42;m.tube([[x_-s*.2,y,q],[s*(A-.1),y,q]],.13,(PAINT,GRN),8)
    return R
SH=(0,'shut')
# ---- terraces
def edge(lod,seed,L,h,stair=0,ws=3.4):
    m=Mesh(seed,lod);rg=m.rg
    if lod:m.box(-L/2,-.9,-.5,L/2,h,0,(GRAN,GR),0,3)
    else:
        st2(m,-L/2,L/2,h-.25,h,.03,rg,big=True);y=h-.25;k=max(1,int(round((h-.25)/.33)));c=(h-.25)/k
        for i in range(k):st2(m,-L/2,L/2,y-c,y,0,rg,big=True);y-=c
        st2(m,-L/2,L/2,-.9,0,.01,rg,big=True)
    m.quad([-L/2,h-.10,-.40],[L/2,h-.10,-.40],[L/2,h-.10,-5],[-L/2,h-.10,-5],(EARTH,'#b8ab98'),seg=1.2 if not lod else 5);m.floor(-L/2-.02,-3,L/2+.02,.03,h)
    if stair:m.push(0,0,.03);stairs(m,ws,h,0,rg,run=.36);m.pop()
    return m
def bway(m,x0,z0,x1,z1,y,buf,rg,ax=2): # spirit way of dark brick between stone borders
    c='#77716c';w=(x1-x0) if ax==2 else(z1-z0);a,b=(z0,z1) if ax==2 else(x0,x1);o=x0 if ax==2 else z0
    def put_(p,q,r,s,col,yy):
        e=[(o+p,r),(o+q,r),(o+q,s),(o+p,s)];e=e if ax==2 else [(v,u) for u,v in e][::-1];slab(m,e[::-1],yy+rg.normal(0,.002),rg,col,th=.12,bev=.010,buf=buf)
    t=a
    while t<b-.05:
        e=min(b,t+rg.uniform(1.0,1.7));e=b if b-e<.5 else e
        for p,q in((0,.22),(w-.22,w)):put_(p+.004,q-.004,t+.005,e-.005,'#e4dacb',y+.02)
        t=e
    n=int(round((b-a)/.34));s=(b-a)/n;k=max(1,int(round((w-.46)/.34)));u=(w-.46)/k
    for i in range(n):
        for j in range(k):put_(.23+j*u+.004,.23+(j+1)*u-.004,a+i*s+.004,a+(i+1)*s-.004,c,y)
def ring(q):a=np.linspace(0,2*PI,13);q.tube(np.c_[np.sin(a)*.07,.02+.0*a,np.cos(a)*.07],.012,(BRONZE,'#4a4440'),6,cap=False);q.box(-.05,-.02,-.09,.05,.012,-.05,(BRONZE,'#4a4440'),.004)
def terr(seed,W1,z0,z1,h1,W2,z2,h2,hz,gz,east,hw): # tops of both terraces with the ways across them; W half width. hz: front of the hall plinth, gz: south gate
    m=Mesh(seed,0);rg=m.rg;b=nb_();zu=hz;E=W1-.44;e2=W2-.44;z2_=z2-.42;z1_=z1-.42
    # lower: in front of and beside the upper one
    rough(m,-E,z2+.05,E,z1_,rg,[(-.95,z2-1,.95,z1+1),(E-9.4,z2+6.4,E-6.6,z2+9.2)],b,h1);[rough(m,*q,rg,[],b,h1) for q in((-E,z0,-W2-.05,z2+.02),(W2+.05,z0,E,z2+.02))]
    rough(m,-e2,hz-.05,e2,z2_,rg,[(-.95,hz,.95,z2+1)],b,h2);[rough(m,*q,rg,[],b,h2) for q in((-e2,z0-1.5,-hw,hz-.03),(hw,z0-1.5,e2,hz-.03))]
    bway(m,-.95,z2+.45,.95,z1_,h1+.07,b,rg);bway(m,-.95,hz+.8,.95,z2_,h2+.07,b,rg);bway(m,-.95,z1+2.3,.95,gz,.10,b,rg)
    # where the king waits: a square of dark brick on the east side
    x0,z_=E-9.3,z2+6.5
    for i in range(8):
        for j in range(8):slab(m,[(x0+i*.33+.003,z_+j*.33+.003),(x0+i*.33+.003,z_+j*.33+.327),(x0+i*.33+.327,z_+j*.33+.327),(x0+i*.33+.327,z_+j*.33+.003)],h1+.13,rg,'#5e5a58',th=.2,bev=.01,buf=b)
    if east:bway(m,E-6.6,z1-13.6,E+.0,z1-12.2,h1+.06,b,rg,0)
    flush(m,b)
    for x0_,z0_,x1_,z1_2,y in((-E,z2-1,E,z1_,h1),(-E,z0,-W2,z2,h1),(W2,z0,E,z2,h1),(-e2,z0-1.5,e2,z2_,h2)):m.quad([x0_-.1,y-.02,z1_2+.1],[x1_+.1,y-.02,z1_2+.1],[x1_+.1,y-.02,z0_],[x0_-.1,y-.02,z0_],(EARTH2,'#8f8468'),seg=2.)
    O=[(x,h1+.09,z) for x in np.arange(-E+4,E,7.6) for z in(z2+3.2,(z2+z1)/2+1,z1-3.4) if abs(x)>2 and not(x>E-10 and z<z2+10)];m.scatter(proto(ring),np.array([rotm(rg.uniform(0,6)) for _ in O]),np.array(O),tint=.1)
    m.floor(-W1,z0,W1,z1,h1+.05);m.floor(-W2,z0-1.5,W2,z2,h2+.05);return m
# ---- walls and gates of the precinct
def wal(lod,L,h=2.5): # broken stone in lime with a tiled coping
    m=Mesh(520+int(L*2),lod);rg=m.rg
    for sg in(1,-1):
        m.push(0,0,0,0 if sg>0 else PI);hwabang(m,-L/2,L/2,.30,h-.12,.16,rg)
        if lod:m.box(-L/2,-1.3,0,L/2,.30,.30,(GRAN,GR),0,3)
        else:st2(m,-L/2,L/2,-.06,.30,.31,rg,dep=.3);st2(m,-L/2,L/2,-1.3,-.06,.33,rg,big=True,dep=.3)
        m.pop()
    gable(m,L,.44,h-.36,.42,0,(0,0),slope=.52,plain=True);m.solid(-L/2,-.33,L/2,.33,-1.4,h);return m
def gt(lod,seed,w,d,b,hc,openk=(1,2),key=1.12,r=.20,sign=None,steps=(1,1),bk=0,ws=None): # gabled gate of three bays, two deep
    m=Mesh(seed,lod);rg=m.rg;X=bay(3,w,key);Z=np.array([-d/2,0,d/2]);px,pz=w/2+1.0,d/2+1.0;tier(m,-px,px,-pz,pz,b,0,rg,cap=.2);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8)
    for s,on in zip((1,-1),steps):
        if on:h=b-(bk if s<0 else 0);m.push(0,0,s*pz,0 if s>0 else PI);stairs(m,ws or w*.92,h,b-h,rg,n=max(2,round(h/.17)),run=.36,cheek=h>.5);m.pop()
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None if sd in'FB' else dict(style='wall'),rg);yax=ik(m,S,yc)
    R=gable(m,w,d,yax,1.35,.75);top=lambda z:float(R.S(0,z,abs(z)/R.B)[1])-.42
    for i in range(3):a,c=X[i]+r*.8,X[i+1]-r*.8;beamx(m,a,c,yc,0,.42,.26,'beam');fill(m,(a,c),(b,yc-.42),'plank',rg,open_=int(i in openk))
    for x in X:column(m,x,0,b,top(0)-.1,r+.01)
    for x in X[1:-1]:beamz(m,-d/2+.1,d/2-.1,yc+.50,x,.44,.30)
    if not lod:[m.tube([[-w/2,top(z),z],[w/2,top(z),z]],.13,(PAINT,GRN),10,seg=1.2) for z in(0,)]
    if sign:board_(m,sign,.62,yc+.06,d/2+.52,.2)
    return m
# ---- smaller buildings
def tablets(m,x0,x1,z,y,n,rg): # row of spirit tablets of subjects on a long shelf
    table(m,(x0+x1)/2,z,y,x1-x0,.62,.72,LACR)
    def t(q):q.box(-.09,0,-.06,.09,.05,.06,(FINE,LACB),.006);q.box(-.055,.05,-.016,.055,.30,.016,(FINE,'#c9ae84'),.010)
    O=np.array([(x0+(i+.5)*(x1-x0)/n,y+.72,z-.06) for i in range(n)]);m.scatter(proto(t,'wipae'),np.tile(np.eye(3),(n,1,1)),O,tint=.08)
def gsd(lod): # hall of the kings' ministers
    w=25.2;X=np.linspace(-w/2,w/2,13);d=3.7;f=lambda s,i:(PO if i in(5,6) else PL if i in(4,7) else BA) if s=='F' else V_
    return pav(lod,530,X,[-d/2,d/2],.32,.34,2.55,.14,f,'gab',.85,1.15,boards=[],steps=(('F',0,4.2),),ceil=False,furn=lambda m,X,Z,b:[tablets(m,X[i]+.1,X[i+4]-.1,Z[0]+.62,b,14,m.rg) for i in(0,4,8)])
def cst(lod): # shrine of the seven minor deities
    X=np.linspace(-3.9,3.9,4);f=lambda s,i:(PO if i==1 else BA) if s=='F' else V_
    return pav(lod,531,X,[-1.9,1.9],.32,.34,2.5,.14,f,'gab',.85,1.1,boards=[],steps=(('F',0,2.4),),ceil=False,furn=lambda m,X,Z,b:tablets(m,-3.2,3.2,Z[0]+.62,b,7,m.rg))
def drum(m,x,z,y,R,c='#8a2a20',a=0,sk='#e6d8b8'):
    m.push(x,y,z,a);w=(FINE,'#5a2418');[m.box(s*(R+.12)-.05,0,-.05,s*(R+.12)+.05,2*R+.55,.05,w,.01) for s in(1,-1)];[m.box(s*(R+.12)-.05,0,-.40,s*(R+.12)+.05,.10,.40,w,.01) for s in(1,-1)];m.box(-R-.2,2*R+.50,-.06,R+.2,2*R+.60,.06,w,.012,ax=0)
    m.push(0,R+.28,-.28,0,PI/2);m.lathe([(0,.0),(R*.92,.0),(R*.97,.03),(R*1.06,.28),(R*.97,.53),(R*.92,.56),(0,.56)],(FINE,c),26);m.lathe([(0,.575),(R*.90,.572),(R*.93,.54)],(HANJI,sk),26);m.lathe([(0,-.012),(R*.90,-.010),(R*.93,.02)],(HANJI,sk),26);m.pop();m.solid(-R-.2,-.4,R+.2,.4,-.2,2*R);m.pop()
def bells(m,x,z,y,a=0,stone=False): # set of sixteen bells or stone chimes on its stand
    m.push(x,y,z,a);w=(FINE,'#7a2a1c' if stone else '#5a2418');g=(FINE,'#c8a24e');W=1.25
    for s in(1,-1):m.box(s*W-.05,.30,-.05,s*W+.05,1.86,.05,w,.01,.6);m.box(s*W-.16,0,-.34,s*W+.16,.30,.34,(FINE,'#d8d2c4' if stone else '#c89a44'),.05,.4);m.box(s*(W+.16)-.10,1.84,-.05,s*(W+.16)+.10,2.02,.05,g,.03)
    for yy in(1.80,1.10):m.box(-W-.12,yy,-.05,W+.12,yy+.10,.05,w,.012,.8,ax=0)
    m.box(-W,1.90,-.02,W,2.04,.02,g,.01,.8,ax=0);O=np.array([(-W+.22+i*(2*W-.44)/7,yy-.02,.03) for yy in(1.80,1.10) for i in range(8)])
    if stone:
        def ch(q):q.poly([(-.19,-.12),(-.15,-.24),(.02,-.13),(.13,-.30),(.21,-.25),(.05,-.02)],.032,(STONE,'#7c8a84'),.004);q.tube([[0,-.08,.02],[0,.03,.02]],.004,(CLOTH,'#8a2a30'),4)
        m.scatter(proto(ch,'chime'),np.tile(np.eye(3)*.74,(16,1,1)),O,tint=.06)
    else:
        def be(q):q.lathe([(0,-.045),(.052,-.05),(.062,-.07),(.076,-.16),(.082,-.25),(.078,-.31),(.070,-.31),(.074,-.25),(.0,-.08)],(BRONZE,'#8a7a50'),16);q.tube([[-.02,-.05,0],[-.02,.01,0],[.02,.01,0],[.02,-.05,0]],.008,(BRONZE,'#8a7a50'),5)
        m.scatter(proto(be,'bell16'),np.tile(np.eye(3),(16,1,1)),O,tint=.06)
    m.solid(-W-.2,-.3,W+.2,.3,-.2,2);m.pop()
def zither(m,x,z,y,a=0):
    m.push(x,y,z,a);m.box(-.78,.10,-.15,.78,.155,.15,(FINE,'#7a4a2a'),.02,.5,ax=0);[m.box(s*.6-.03,0,-.12,s*.6+.03,.10,.12,(FINE,'#4a2a1a'),.006) for s in(1,-1)];[m.tube([[-.70,.172,-.10+i*.033],[.70,.172,-.10+i*.033]],.0022,(CLOTH,'#e8dcc0'),3,cap=False) for i in range(7)];[m.box(-.4+i*.11,.155,-.10+i*.032,-.385+i*.11,.172,-.07+i*.032,(FINE,'#d8c090'),.002) for i in range(6)];m.pop()
def orch(lod,which): # instruments set out on the terrace for the rite
    m=Mesh(560,0)
    if which=='u':bells(m,-4.6,0,0);bells(m,-1.4,0,0,0,True);[zither(m,1.4+i*1.9,.1,0) for i in range(2)];[mat_(m,x,1.0) for x in(-4.6,-1.4,1.4,3.3)]
    else:
        bells(m,-5.0,0,0);bells(m,-1.8,0,0,0,True);drum(m,1.6,0,0,.62);drum(m,3.9,.1,0,.42,'#3a5a4a');m.push(6.0,0,0);m.box(-.40,0,-.40,.40,.52,.40,(FINE,'#8a3a28'),.02,.5);m.box(-.30,.52,-.30,.30,.56,.30,(FINE,'#4a7a6a'),.01);m.tube([[0,.40,0],[.05,1.25,.05]],.022,(FINE,'#5a2418'),8);m.solid(-.4,-.4,.4,.4,-.2,.9);m.pop();[mat_(m,x,1.05) for x in(-5,-1.8,1.6,3.9,6.)]
    return m
def mat_(m,x,z,w=1.5,d=.95):m.box(x-w/2,.0,z-d/2,x+w/2,.018,z+d/2,(MAT,'#c9b478'),.004,.6,ax=0)
def agc(lod): # open hall of the musicians, instruments put away under its roof
    X=np.linspace(-7.5,7.5,7)
    def f(m,X,Z,b):bells(m,-5.4,-.8,b,.1);bells(m,-2.2,-1.0,b,-.05,True);drum(m,.9,-.9,b,.60);drum(m,3.2,-1.0,b,.44,'#3a5a4a');[zither(m,5.6,-1.2+i*.62,b,.05*i) for i in range(4)];[m.box(-6.8+i*2.3,b,1.0,-5.2+i*2.3,b+.02,2.0,(MAT,'#c9b478'),.004,.6,ax=0) for i in range(6)]
    return pav(lod,532,X,[-2.4,0,2.4],.30,.32,2.7,.14,lambda s,i:V_ if s=='B' and i in(0,5) else None,'gab',.8,1.15,boards=[],steps=(('F',0,3.),),ceil=False,furn=f)
def sbb(lod): # room of the shrine keepers
    X=np.linspace(-5.4,5.4,5);f=lambda s,i:(W_ if i in(0,3) else D_ if i==1 else PO) if s=='F' else V_
    return pav(lod,533,X,[-1.7,1.7],.34,.62,2.35,.13,f,'gab',.7,1.05,rooms=((-5.4,2.7,-1.7,1.7),),inner=(('x',2.7,-1.7,1.7,0),),ceil=False,furn=lambda m,X,Z,b:(mats(m,[(-3.6,0),(-2.2,.3)],b+.013),Hs.lampstand(m,-4.6,-.9,b+.013),Hs.quilt(m,-4.7,b+.013,-1.2,0,['#7a8aa0','#c8b890'],w=.8)))
def stove(m,x,z,y,rg): # kitchen hearth with two iron cauldrons
    m.push(x,y,z);m.box(-1.6,0,-.65,1.6,.72,.65,(EARTHW,'#a89478'),.05,.5)
    for s in(-.8,.8):m.lathe([(0,.74),(.30,.78),(.40,.86),(.46,.87),(.47,.83),(.40,.72),(0,.60)],(BRONZE,'#3a3634'),22,s,0,0);m.lathe([(0,.98),(.04,.97),(.05,.93),(.30,.91),(.41,.87)],(FINE,'#7a5a3c'),22,s,0,0) if s<0 else m.lathe([(0,.80),(.38,.80)],(GLAZE,'#2a2620'),20,s,0,0);m.box(s-.22,.02,.62,s+.22,.36,.665,(STONE,'#181412'),.02)
    m.solid(-1.6,-.65,1.6,.65,-.3,.8);m.pop()
def jsc(lod): # kitchen where the offerings were prepared
    X=np.linspace(-8.4,8.4,8);f=lambda s,i:(PO if i in(2,3,4) else BA if i in(1,5) else W_) if s=='F' else (dict(BA) if i%2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        stove(m,-1.6,Z[0]+1.1,b,m.rg);stove(m,2.6,Z[0]+1.1,b,m.rg);table(m,-5.6,-.2,b,2.6,.9,.80,'#7a5236');table(m,5.6,-.2,b,2.6,.9,.80,'#7a5236');vessels(m,-6.6,-4.6,-.6,.2,b+.80);vessels(m,4.6,6.6,-.6,.2,b+.80);bookrack(m,-6.6,Z[0]+.42,b,0,1.8,1.5) if 0 else None
        for i in range(5):Na.jar_(m,-7.7+i*.62,Z[0]+.6,.62,b)
        table(m,.6,1.3,b,2.2,.8,.80,'#7a5236')
    return pav(lod,534,X,[-3.3,0,3.3],.36,.38,2.85,.16,f,'gab',.95,1.25,boards=[],steps=(('F',0,6.),),ceil=False,furn=g)
def wng(lod,seed,op): # store wings of the kitchen court
    X=np.linspace(-5.2,5.2,5);f=lambda s,i:(PO if i==op else PL if i%2 else BA) if s=='F' else V_
    def g(m,X,Z,b):[Na.jar_(m,X[op]+.5+i*.55,Z[0]+.6,.9,b) for i in range(4)];table(m,X[op]+1.3 if op<3 else X[op]+1.3,.3,b,1.5,.6,.7,'#7a5236')
    return pav(lod,seed,X,[-1.8,1.8],.32,.34,2.45,.13,f,'gab',.75,1.05,boards=[],steps=(('F',X[op]+1.3,2.),),ceil=False,furn=g)
def well(lod): # square stone well
    m=Mesh(536,lod);rg=m.rg;tier(m,-2.4,2.4,-2.4,2.4,.22,0,rg,cap=.16);slabs(m,-2.0,-2.0,2.0,2.0,.22,rg,.8,holes=((-.72,-.72,.72,.72),))
    for a in range(4):m.push(0,0,0,a*PI/2);m.box(-.95,.1,.62,.70,.92,.88,(GRAN,'#ded5c8'),.02,.5,ax=0);m.quad([.62,-1.4,.62],[-.62,-1.4,.62],[-.62,.2,.62],[.62,.2,.62],(GRAN,'#8a8478'),seg=.6);m.pop()
    m.quad([-.62,-.35,.62],[.62,-.35,.62],[.62,-.35,-.62],[-.62,-.35,-.62],(GLAZE,'#141c1c'));m.solid(-.9,-.9,.9,.9,-.5,1.);m.lathe([(0,.02),(.13,.02),(.17,.22),(.18,.22),(.14,0),(0,0)],(PLANK,'#9a7650'),14,1.25,.23,.9);return m
def dan(lod,w,d,h,seed): # brick-topped platform: food tent, inspection of the animals
    m=Mesh(seed,lod);rg=m.rg;tier(m,-w/2,w/2,-d/2,d/2,h,0,rg,cap=min(.2,h*.7));paving(m,-w/2+.40,-d/2+.40,w/2-.40,d/2-.40,h,.33 if not lod else 1.,BR);return m
def ajs(lod): # the king's room of preparation
    X=bay(5,14.2,1.1);f=lambda s,i:(DO if i==2 else D_ if i in(1,3) else W_) if s=='F' else (D_ if i==2 else V_) if s=='B' else (W_ if i==(0 if s=='R' else 2) else V_)
    def g(m,X,Z,b):
        y=b+.006;Na.pscreen(m,0,Z[0]+.6,y,['mun%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,Z[0]+1.3,y,0,'#5a4a34','#8a7a54',1.7,.9);sdesk(m,0,Z[0]+2.0,y,PI);[Na.candle(m,s*1.35,Z[0]+1.3,y,1.1) for s in(1,-1)];k=b+.013;mats(m,[(X[0]+1.6,-.8),(X[4]+1.0,-.8)],k);Hs.lampstand(m,X[0]+.6,-1.4,k);Hs.lampstand(m,X[5]-.6,-1.4,k)
    return pav(lod,540,X,[-3.5,-1.2,1.2,3.5],.62,.98,2.85,.16,f,'gab',1.05,1.35,rooms=((X[0],X[1],-3.5,3.5),(X[4],X[5],-3.5,3.5)),inner=(('x',X[1],-3.5,3.5,0),('x',X[4],-3.5,3.5,0)),boards=[(X[1]+.06,-3.42,X[4]-.06,3.42)],steps=(('F',0,2.2),('B',0,1.6)),furn=g)
def sjs(lod): # the crown prince's
    X=bay(4,10.4);f=lambda s,i:(DO if i==1 else D_ if i==2 else W_) if s=='F' else V_ if s!='B' else (W_ if i in(1,2) else V_)
    def g(m,X,Z,b):y=b+.006;Na.seat(m,0,Z[0]+1.1,y,0,'#355a48','#c8a04a',1.5,.8);sdesk(m,0,Z[0]+1.9,y,PI);mats(m,[(-1.4,.9),(1.4,.9)],y)
    return pav(lod,541,X,[-2.7,0,2.7],.46,.78,2.65,.14,f,'gab',.9,1.2,rooms=((X[0],X[1],-2.7,2.7),(X[3],X[4],-2.7,2.7)),inner=(('x',X[1],-2.7,2.7,0),('x',X[3],-2.7,2.7,0)),boards=[(X[1]+.06,-2.62,X[3]-.06,2.62)],steps=(('F',X[1]+1.3,2.),),furn=g)
def bth(lod): # bath house
    X=bay(4,9.6);f=lambda s,i:(PO if i==1 else PL if i==2 else W_) if s=='F' else V_
    def g(m,X,Z,b):
        w=(PLANK,'#a07a50');n=16
        for i in range(n):a=2*PI*(i+.5)/n;m.push(-1.2+math.sin(a)*.78,b,-1.0+math.cos(a)*.78,a);m.box(-.156,0,-.02,.156,.66,.02,w,.004);m.pop()
        m.lathe([(0,.5),(.76,.5)],(GLAZE,'#1c2a2a'),24,-1.2,b,-1.0);[m.lathe([(.80,q),(.82,q+.02),(.80,q+.04)],(MAT,'#b89a5a'),24,-1.2,b,-1.0) for q in(.12,.48)];m.solid(-2.,-1.8,-.4,-.2,-.5,b+.7);stove(m,1.5,Z[0]+.9,b,m.rg)
    return pav(lod,542,X,[-2.4,0,2.4],.34,.36,2.5,.14,f,'gab',.85,1.15,boards=[],steps=(('F',X[1]+1.2,2.),),ceil=False,furn=g)
def hdc(lod): # long building where incense and prayers were kept
    X=np.linspace(-11.2,11.2,10);f=lambda s,i:(DO if i==4 else (D_,W_,PL)[i%3]) if s=='F' else (W_ if i%3==1 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;cx=(X[4]+X[5])/2;table(m,cx,Z[0]+.75,y,1.7,.6,.72,LACR);m.push(cx,y+.72,Z[0]+.75);cens(m,.32);m.pop();[cab(m,X[i]+1.25,Z[0]+.5,y,1.3,1.5,.6,LACR if i%2 else '#3a1a14') for i in(3,5)];sdesk(m,X[3]+1.2,.6,y,0);Hs.lampstand(m,X[5]+.4,.6,y)
    return pav(lod,543,X,[-2.4,2.4],.44,.74,2.6,.14,f,'gab',.85,1.15,rooms=((X[0],X[3],-2.4,2.4),(X[6],X[9],-2.4,2.4)),inner=(('x',X[3],-2.4,2.4,0),('x',X[6],-2.4,2.4,0)),boards=[(X[3]+.06,-2.32,X[6]-.06,2.32)],steps=(('F',(X[4]+X[5])/2,2.4),('F',X[1]+1.2,1.6)),furn=g)
def mml(lod): # pavilion from which the king looked toward the shrine
    def g(m,X,Z,b):y=b+.006;Na.seat(m,0,Z[0]+1.2,y,0,'#355a48','#c8a04a',1.6,.9);sdesk(m,0,Z[0]+2.0,y,PI);bookrack(m,-2.0,Z[0]+.36,y,0,1.5,1.5);bookrack(m,2.0,Z[0]+.36,y,0,1.5,1.5);mats(m,[(-1.5,1.2),(1.5,1.2)],y)
    return pav(lod,544,bay(3,7.2),[-2.6,0,2.6],.42,1.30,2.7,.15,lambda s,i:'rail' if s=='F' else ('rail' if i==0 else W_) if s=='R' else ('rail' if i==1 else W_) if s=='L' else (D_ if i==1 else W_),'hip',.9,1.35,hr=2.3,figs=3,sign='s:望廟樓',sh=.52,steps=(('B',0,1.8),),furn=g)
def gmd(lod): # little shrine of King Gongmin, his portrait behind a silk curtain
    X=bay(3,5.4)
    def g(m,X,Z,b):
        table(m,0,Z[0]+1.35,b,1.5,.55,.74,LACR);m.push(0,b+.74,Z[0]+1.35);cens(m,.28);m.pop();t=np.linspace(-1.5,1.5,61);G=np.stack([np.stack([t,np.full(61,y),Z[0]+.42+.05*np.sin(t*21)*(1.1-(y-b)/3)],1) for y in np.linspace(b+.55,b+2.3,6)]);[m.grid(G,np.stack([np.tile(t[None],(6,1)),np.tile(np.linspace(0,1.75,6)[:,None],(1,61))],-1)/.45,(CLOTH,'#c49a34'),flip=q) for q in(0,1)];m.box(-1.6,b+2.28,Z[0]+.36,1.6,b+2.42,Z[0]+.48,(FINE,LACR),.01,ax=0);[Na.candle(m,s*1.05,Z[0]+1.3,b,1.0) for s in(1,-1)]
    return pav(lod,545,X,[-1.8,1.8],.40,.42,2.55,.14,lambda s,i:(PO if i==1 else W_) if s=='F' else V_,'gab',.8,1.1,boards=[],steps=(('F',0,2.),),ceil=False,furn=g)
def spm(lod): # red gate of the spirits with its arrows
    m=Mesh(546,lod);w=(PAINT,RED)
    for s in(1,-1):m.lathe([(0,.5),(.30,.5),(.34,.44),(.36,0),(.36,-.6)],(GRAN,GR),20,s*2.6,0,0);m.tube([[s*2.6,.45,0],[s*2.6,7.0,0]],[.19,.15],w,14,seg=1.);m.solid(s*2.6-.3,-.3,s*2.6+.3,.3,-1,7)
    for y in(5.35,6.25):m.box(-2.85,y,-.09,2.85,y+.17,.09,w,.012,1.,ax=0)
    for i in range(19):x=-2.25+i*.25;m.box(x-.03,5.1,-.03,x+.03,7.2,.03,w,.005,.8);m.poly([(x-.055,7.2),(x+.055,7.2),(x,7.48)],.03,w,.003)
    return m
def hma(lod): # stone where riders dismounted
    m=Mesh(547,lod);m.box(-.62,-.4,-.17,.62,.16,.17,(GRAN,GR),.02,.5,ax=0);m.poly([(-.33,.1),(.33,.1),(.33,1.62),(.24,1.74),(-.24,1.74),(-.33,1.62)],.20,(GRAN,'#ded5c8'),.02);m.solid(-.4,-.2,.4,.2,-1,1.7);return m
# ---- ways and earth
def samdo(seed,pts,cx,cz,lanes,step=(.7,1.25),col='#d8cec0'): # stone way of several lanes along a curve; lies on the ground
    m=Mesh(seed,0);rg=m.rg;b=nb_();q=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=max(3,int(d[-1]/.25));t=np.linspace(0,d[-1],n);C=np.c_[np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])]
    for _ in range(160):C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);at=lambda u,o:np.array([np.interp(u,s,C[:,0])-o*np.interp(u,s,T[:,1])-cx,np.interp(u,s,C[:,1])+o*np.interp(u,s,T[:,0])-cz])
    for l0,l1,y,br in lanes:
        u=0
        while u<s[-1]-.1:
            v=min(s[-1],u+(rg.uniform(*step) if not br else .36));k=1 if not br else max(1,int(round((l1-l0)/.36)))
            for j in range(k):
                a,c=l0+(l1-l0)*j/k,l0+(l1-l0)*(j+1)/k;g=.008 if br else rg.uniform(.012,.035);jt=0 if br else .05;cut=rg.uniform(.35,.65) if (not br and l1-l0>1.0) else None
                for p,r in(((a,c),) if cut is None else((a,a+(c-a)*cut),(a+(c-a)*cut,c))):
                    e=[at(u+g,p+g),at(u+g,r-g),at(v-g,r-g),at(v-g,p+g)];e=[z+rg.normal(0,jt*.25,2) for z in e];ar=sum(e[i][0]*e[(i+1)%4][1]-e[(i+1)%4][0]*e[i][1] for i in range(4));e=e if ar<0 else e[::-1];slab(m,np.array(e),y+rg.normal(0,.004),rg,'#77716c' if br else rg.choice([col,'#cfc4b6','#e0d3c2']),th=.16,bev=.016,buf=b)
            u=v
    flush(m,b);return m
L3=((-2.05,-.80,.05,0),(-.72,.72,.11,0),(.80,2.05,.05,0));L1=((-.75,.75,.08,0),)
WAY=dict( # shrine frame of 1800: x east of the hall's middle, z south
 wa=((165,220),[(178.1,258.3),(171,243),(160,226),(152,211),(147,196),(146,180),(143.5,165)],L3),
 wb=((130,140),[(143.5,165.2),(141,154),(134,141),(126,130),(117,121),(108,115.5)],L3),
 wc=((55,105),[(108,115.6),(92,110),(74,106),(50,103),(25,102),(9,99.5),(1.5,94),(0,86)],((-.72,.72,.11,0),)),
 wd=((127,102),[(141,154),(139,138),(136,122),(134,104),(132.5,90),(129.5,81.5),(125,79.5)],L1),
 we=((75,60),[(83.4,77),(77,71),(71,60),(68,50),(65.5,42.5),(62,39.2)],L1),
 wf=((160,170),[(146,180),(152,176),(160,171),(167.5,168)],L1),
 wv=((-70,60),[(8,99.4),(-10,103),(-34,104),(-58,99),(-80,86),(-101,68),(-118,48),(-129,27),(-138,8),(-142.3,-10.6)],((-.72,.72,.11,0),)),
)
def lane_(k):return lambda l:samdo(570+ord(k[1]),WAY[k][1],*WAY[k][0],WAY[k][2])
def earth(seed,rects,cx=0,cz=0,keep=lambda x,z:True): # bare ground of the yards, with feathered level
    return yard(seed,[tuple(np.array(r)-np.array([cx,cz,cx,cz])) for r in rects],[],lambda x,z:keep(x+cx,z+cz),back=.035,front=.035)
E1,E2=8.6,8.2;H1,H2=1.15,.90
PV=dict(td=lambda l:terr(600,E1*5.5,-8.2,52.,H1,E2*5.5,20.5,H1+H2,7.55,75.4,True,41.6),
 tv=lambda l:terr(601,E1*3.5,-8.1,34.9,H1,E2*3.5,14.3,H1+H2,6.85,46.,True,26.4),
 ea=lambda l:earth(602,[(-58,-19,58,80)],0,0,lambda x,z:not(abs(x)<47 and -8<z<51.6)),
 ev=lambda l:earth(603,[(-37.5,-17,37.5,50)],0,0,lambda x,z:not(abs(x)<29.8 and -8<z<34.5)),
 ek=lambda l:earth(604,[(59,-42,95,-3),(96,-31,106,-21),(59,-3,78,46)],78,-10),
 er=lambda l:earth(605,[(85,66,122,94)],103,80),
 eh=lambda l:earth(606,[(-16,-9,23,14)]),
 **{k:lane_(k) for k in WAY})
K3=lambda *a:list(a)
SM=dict(d=11.0,zf=2.5,zn=-2.1,hc=3.6,r=.21);SL=dict(d=9.4,zf=2.0,zn=-1.75,hc=3.05,r=.19,b=.5,ov=1.65)
KIND=dict(
 ha=lambda l:hall(l,500,11.4,3,[(1,'open'),SH,SH],ends=(1,0),step=0),hb=lambda l:hall(l,501,11.4,3,[SH]*3),hm=lambda l:hall(l,502,11.4,3,[SH,(1,'open'),SH],step=1),he=lambda l:hall(l,503,11.4,3,[SH,SH,(1,'empty')],ends=(0,1),step=2),
 vm=lambda l:hall(l,504,14.4,4,[SH,(1,'open'),SH,SH],ends=(1,1),step=1,**SM),vw=lambda l:hall(l,505,13.2,4,[SH]*4,ends=(1,0),**SL),ve=lambda l:hall(l,506,13.2,4,[SH]*4,ends=(0,1),**SL),
 sr=lambda l:pav(l,507,[-3.4,0,3.4],[-5.2,-1.6,2.2,5.2],.45,.47,3.15,.18,lambda s,i:None if s=='F' or (s in'RL' and i==(0 if s=='R' else 2)) else V_,'gab',.55,1.5,boards=[],steps=(),ceil=False,inner=(),furn=lambda m,X,Z,b:([fill(m,(X[i]+.15,X[i+1]-.15),(b,b+2.8),'plank',m.rg,z=2.2) for i in(0,1)])),
 wo=lambda l:pav(l,508,np.linspace(-11.1,11.1,8),[-2.7,2.7],.45,.47,2.9,.17,lambda s,i:None,'gab',.75,1.25,boards=[],steps=(),ceil=False),
 wx=lambda l:pav(l,509,np.linspace(-11.1,11.1,8),[-2.7,2.7],.45,.47,2.9,.17,lambda s,i:(PL if i%3==1 else BA) if s=='F' else V_,'gab',.75,1.25,boards=[],steps=(),ceil=False),
 vo=lambda l:pav(l,510,np.linspace(-6.6,6.6,5),[-2.5,2.5],.45,.47,2.7,.16,lambda s,i:None,'gab',.7,1.2,boards=[],steps=(),ceil=False),
 vx=lambda l:pav(l,511,np.linspace(-6.6,6.6,5),[-2.5,2.5],.45,.47,2.7,.16,lambda s,i:(PL if i%3==1 else BA) if s=='F' else V_,'gab',.7,1.2,boards=[],steps=(),ceil=False),
 el=lambda l:edge(l,512,E1,H1),sl=lambda l:edge(l,513,E1,H1,1),eu=lambda l:edge(l,514,E2,H2),su=lambda l:edge(l,515,E2,H2,1),
 w10=lambda l:wal(l,10.),w5=lambda l:wal(l,5.),w2=lambda l:wal(l,2.5),l10=lambda l:wal(l,10.,1.95),l5=lambda l:wal(l,5.,1.95),
 mg=lambda l:gt(l,516,12.6,5.6,.62,3.75,(1,2),sign='s:蒼葉門',r=.23,ws=5.2),sg=lambda l:gt(l,517,11.4,5.0,.55,3.6,(1,2),r=.22),eg=lambda l:gt(l,518,8.7,4.4,.42,3.2,(0,1),r=.19),vg=lambda l:gt(l,519,9.6,4.6,.45,3.3,(1,2),r=.20),
 og=lambda l:og(l,521,2.9,2.95,.14,None,None,.17,1.7,ov=.6),
 gsd=gsd,cst=cst,agc=agc,sbb=sbb,jsc=jsc,wga=lambda l:wng(l,535,1),wgb=lambda l:wng(l,538,2),well=well,cmd=lambda l:dan(l,5.2,5.2,.36,537),ssw=lambda l:dan(l,2.9,2.2,.22,539),
 ajs=ajs,sjs=sjs,bth=bth,hdc=hdc,mml=mml,gmd=gmd,spm=spm,hma=hma,oru=lambda l:orch(l,'u'),orl=lambda l:orch(l,'l'),jang=Na.jang,
 pa=lambda l:pond(l,550,rect(14,10.5),lot=26),pb=lambda l:pond(l,551,rect(16,13.6),lot=14,isle=(0,0,2.7)),pc=lambda l:pond(l,552,rect(9.5,8.0),lot=18),**PV)
RAW=set(PV)|{'pa','pb','pc','well','hma','oru','orl'}
KEYS=('beam','beam2','head','wing','wing2','hwaban','raft')
def plain(m): # no patterns here: the shrine was painted in flat red and green only
    B_=[AR[k] for k in KEYS if k in AR]
    def f(p,u,c):
        if not len(c) or c[0,3]<41.5:return u,c
        q=u.mean(0)
        if not any(a-1e-4<=q[0]<=e+1e-4 and b-1e-4<=q[1]<=d+1e-4 for a,b,e,d in B_):return u,c
        c=c.copy();c[:,:3]=lin(GRN);c[:,3]=PAINT;o=p-p.min(0);return np.c_[o[:,0]+o[:,2],o[:,1]]/SC[PAINT],c
    def g(c): # iron-red and celadon earth are duller than palace paint
        c=np.array(c,float);k=c[:,3]==PAINT
        if k.any():gr=k&(c[:,1]>c[:,0]*1.15);rd=k&(c[:,0]>c[:,1]*2);c[gr,:3]*=[1.9,.86,.92];c[rd,:3]*=[.66,1.12,1.30]
        return c
    def v_(p,u,c): # flower panels of doors and ceilings, wherever they sit in a part
        c=np.array(c,float);u=np.array(u,float);p=np.asarray(p);k=np.zeros(len(c),bool)
        for key in('panel','ceil'):x0,y0,x1,y1=AR[key];k|=(c[:,3]>41.5)&(u[:,0]>x0-1e-4)&(u[:,0]<x1+1e-4)&(u[:,1]>y0-1e-4)&(u[:,1]<y1+1e-4)
        if k.any():c[k,:3]=lin(GRN);c[k,3]=PAINT;u[k]=np.c_[p[k,0]+p[k,2]*.37,p[k,1]+p[k,2]]/SC[PAINT]
        return u,c
    for i in range(len(m.c)):u,c=v_(m.p[i],*f(np.asarray(m.p[i]),np.asarray(m.u[i]),np.asarray(m.c[i])));m.u[i]=u;m.c[i]=g(c)
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):p,n,u,c,t=ar;u,c=v_(p,u,c);m.inst[i]=(pn,(p,n,u,g(c),t),M,o,cc)
KEEP=('pyeon','du','bogwe','jak','wipae','brick','chime','bell16','lotuspad','lotus','hclump','ring','tuft','bush')
def build(kind='ha',lod=0):
    m=KIND[kind](lod)
    if kind in RAW:return m
    plain(m)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_z',(p,n,u,c,t),M,o,cc)
    return m
