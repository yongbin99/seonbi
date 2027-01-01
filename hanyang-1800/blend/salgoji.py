# The east road about 1800: the stone bridge at Salgoji, the royal horse pasture beyond it with the pavilion Hwayangjeong and the altars of the horse spirits, the vegetable plots of Wangsimni. build(kind, lod). Front of every model is +z. The bridge runs along z, y=0 is the top of its deck.
# Recorded: the bridge of 1483, 76 m long and 6 m wide, 21 rows of four pillars cut to a rhombus, the two inner pillars of a row lower than the outer ones, three beam stones over each row, long stones and floor slabs on them, no railing, abutments of dressed stone (Encyclopedia of Korean Culture); the altars 21 feet square and 2.5 feet high with steps on all four sides (Gukjo oryeui); the pavilion of 1432, square, more than a hundred kan, hip-and-gable roof, columns thicker than an arm-span around; stone walls and gates of the pasture (map of 1789 to 1802).
# Guessed: height of the bridge, size of its stones, height and storeys of the pavilion, form of the wall, gate, huts and plots.
from noryang import *
import noryang as No,gaecheon as Gc,gwana as Gw,minga as Mi
from gaecheon import post,cross,crs,damp,gst,ST,OLD
from pkit import tier,stairs
P_=76/22 # one bay of the bridge
DX=(-2.62,-.90,.90,2.62);DIP=(0,-.13,-.13,0) # lines of the pillars, and how much lower the inner ones stand
def bays(seed,n): # n bays, each with the row of pillars at its near end
    def g(lod):
        m=Mesh(seed,lod);rg=m.rg;L=n*P_;h,t=.42,.24
        for i in range(n):
            z=-L/2+i*P_
            for x,o in zip(DX,DIP):
                yb=-.03+o-h-.46;m.push(x,0,z,rg.normal(0,.05));m.box(-.50,-4.5,-.50,.50,-3.70+rg.normal(0,.05),.50,gst(rg,.66,.9),.05,.6);m.pop();post(m,x,z,.56*rg.uniform(.92,1.08),-3.75,yb,rg,PI/4+rg.normal(0,.05),.05,ST if rg.random()<.6 else OLD)
            for a,b in((0,1),(1,2),(2,3)): # three beam stones, one after the other, sloping to the middle
                xa=DX[a]-(.62 if a==0 else -.004);xb=DX[b]+(.62 if b==3 else -.004);ya,yb=DIP[a]-.03-h-.23,DIP[b]-.03-h-.23;m.beam([xa,ya,z],[xb,yb,z],.62*rg.uniform(.94,1.06),.45,gst(rg,.78,1.02,ST if rg.random()<.5 else OLD),bv=.05 if not lod else 0,seg=.6)
            for x,o in zip(DX,DIP):w=.50*rg.uniform(.9,1.1);m.beam([x,o-.03-h/2,z+.006],[x,o-.03-h/2+1e-6,z+P_-.006],w,h,gst(rg,.84,1.08),bv=.035 if not lod else 0,seg=.6)
            for k,(a,b) in enumerate(((0,1),(1,2),(2,3))): # floor slabs: uneven, worn by carts and hooves
                q=1 if lod else 4;c=np.cumsum(np.r_[0,rg.uniform(.75,1.3,q)]);c=z+c/c[-1]*P_;A=DX[a]+.20,DIP[a];B=DX[b]-.20,DIP[b];W=B[0]-A[0];r=math.atan2(B[1]-A[1],W)
                for p0,p1 in zip(c[:-1],c[1:]):m.push((A[0]+B[0])/2,(A[1]+B[1])/2-.03+(rg.normal(0,.010) if not lod else 0),(p0+p1)/2,0,rg.normal(0,.006) if not lod else 0,r);m.box(-W/2,-t,-(p1-p0)/2+.007,W/2,0,(p1-p0)/2-.007,gst(rg,.80,1.12,ST if rg.random()<.75 else OLD),.03 if not lod else 0,.5,ax=0);m.pop()
            if not lod: # the outer line: edge stones
                O=[(rg.uniform(-2.7,2.7),-.03-.13*(1-abs(rg.uniform(0,1))),z+rg.uniform(0,P_)) for _ in range(6)]
        if not lod: # grass in the joints
            O=[(DX[int(rg.integers(4))]+rg.choice([-.22,.22]),0,rg.uniform(-L/2,L/2)) for _ in range(16*n)];rowof(m,proto(Hu.tuft,'tuft'),[(x,-.05+(-.11 if abs(x)<1.3 else -.04),z) for x,_,z in O],(.15,.42))
        m.floor(-2.9,-L/2,2.9,L/2,-.08);damp_(m);return m
    return g
def damp_(m): # a dark tide mark and green just above the water, which stands 2.55 m below the deck
    for p,c in zip(m.p,m.c):
        p=np.asarray(p);c_=np.asarray(c,float)
        if p[:,1].min()<-2.2:k=np.clip((-1.75-p[:,1])/.9,0,1)[:,None];c_[:,:3]*=1-k*np.array([.50,.42,.55]);c[:]=c_
def end(lod): # abutment of long dressed stones, land on the +z side; wing walls
    m=Mesh(3101,lod);rg=m.rg;H=[.60,.56,.54,.52,.50,.48,.46,.42];y0=-4.15
    for s,x0,x1,a in((0,-3.25,3.25,0),(1,0,6.2,-.62),(-1,-6.2,0,.62)):
        m.push(s*3.2,0,.12 if s else 0,a);y=y0
        if lod:
            if s:m.quad(*([[0,y0,0],[6.2,y0,0],[6.2,-1.7,0],[0,-.1,0]] if s>0 else [[-6.2,y0,0],[0,y0,0],[0,-.1,0],[-6.2,-1.7,0]]),(GRAN,ST),seg=2)
            else:m.box(x0,y0,0,x1,-.05,.6,(GRAN,ST),0,2)
        else:
            for k,h in enumerate(H): # the face looks toward the water (-z)
                lim=lambda x:-.1-1.6*abs(x)/6.2 if s else 0
                m.push(0,0,0,PI);f=dict(H=(lambda x:lim(x))) if s else {};crs(m,*((-x1,-x0)),y,y+h,-.05+.018*k,rg,lo=.8,hi=1.7,dep=.5,col=ST if k%3 else OLD,rgh=.02,**f);m.pop();y+=h
        m.solid(x0,0 if s else 0,x1,.6,-5,-.1 if not s else -.5);m.pop()
    n=5 if not lod else 2;c=np.linspace(0,4.2,n+1)
    for a,b in zip(c[:-1],c[1:]): # paved threshold, going over into the trodden road
        x=-3.0
        while x<2.9:w=min(rg.uniform(.7,1.4) if not lod else 3.,3.0-x);w=3.0-x if 3.0-x-w<.4 else w;m.push(x+w/2,-.05+rg.normal(0,.01),(a+b)/2,rg.normal(0,.01));m.box(-w/2+.008,-.3,-(b-a)/2+.008,w/2-.008,0,(b-a)/2-.008,gst(rg,.78,1.05,OLD),.03 if not lod else 0,.5);m.pop();x+=w
    m.floor(-3,0,3,4.2,-.05);damp_(m);return m
# ---- pavilion
def hwa(lod): # Hwayangjeong, "the sunny side of Hua": from here the horses were watched and the cavalry reviewed
    n=7;X=np.linspace(-11.9,11.9,n+1);Z=X.copy();b,hc=1.05,4.1;I=[X[2],X[5]];cl=[(x,z) for x in X[1:-1] for z in Z[1:-1] if (abs(x) in(abs(X[2]),) and abs(z)<=abs(X[2])+.01) or (abs(abs(z)-abs(X[2]))<.01 and abs(x)<=abs(X[2])+.01)]
    def g(m,X,Z,b):
        y=b+.006;Na.pscreen(m,0,-3.4,y,['ink%d'%(i%4) for i in range(8)],.60,1.9);Na.seat(m,0,-2.3,y,0,'#8c2c2c','#c8a24a',2.2,1.2);sdesk(m,0,-1.1,y,PI);mats(m,[(-3.2,.4),(-3.2,2.1),(3.2,.4),(3.2,2.1),(-1.4,3.2),(1.4,3.2)],y);sdesk(m,3.2,1.2,y,PI/2)
    m=pav(lod,3111,X,Z,.62,b,hc,.25,lambda s,i:None,'hip',out=1.25,ov=2.1,hr=6.2,figs=5,big=1.05,lift=.95,slope=.50,boards=[(X[0]+.1,Z[0]+.1,X[-1]-.1,Z[-1]-.1)],steps=(('F',0,3.0),('B',0,2.4),('L',0,2.4),('R',0,2.4)),cl=cl,ceil=False,furn=g,lg=True);q=abs(X[2]);yc=b+hc;RC=(PAINT,'#a8392a');GB=(PAINT,'#3f8474')
    for x,z in cl:m.tube([[x,yc-.44,z],[x,yc+2.35,z]],[.25,.23],RC,n_(m,16,7)) # the inner posts run on up to the roof, tied to each other and to the outer row
    for s in(1,-1):
        for u0,u1 in zip(X[2:5],X[3:6]):m.box(u0,yc+1.75,s*q-.14,u1,yc+2.2,s*q+.14,GB,.03 if not lod else 0,.8,ax=0);m.box(s*q-.14,yc+1.75,u0,s*q+.14,yc+2.2,u1,GB,.03 if not lod else 0,.8,ax=2)
        for u in X[2:6]:m.box(u-.13,yc-.62,min(s*q,s*X[-1]),u+.13,yc-.22,max(s*q,s*X[-1]),GB,.03 if not lod else 0,.8,ax=2);m.box(min(s*q,s*X[-1]),yc-.62,u-.13,max(s*q,s*X[-1]),yc-.22,u+.13,GB,.03 if not lod else 0,.8,ax=0)
    sign(m,'華陽亭',0,b+hc-.10,Z[-1]+.52,.86,c='#1d1a18',ink='#e9dcb0');return m
def alt(lod): # altar of the horse spirits: 21 feet square, 2.5 feet high, steps on all four sides
    m=Mesh(3121,lod);rg=m.rg;w=21*FT/2;h=2.5*FT;tier(m,-w,w,-w,w,h,0,rg,cap=.2);m.box(-w+.36,0,-w+.36,w-.36,h-.015,w-.36,(EARTH2,'#9a8a62'),0,1.)
    for a in range(4):m.push(0,0,0,a*PI/2);m.push(0,0,w);stairs(m,1.5,h,0,rg,n=4,cheek=True);m.pop();m.pop()
    if not lod:rowof(m,proto(Hu.tuft,'tuft'),[(rg.uniform(-w+.4,w-.4),h-.03,rg.uniform(-w+.4,w-.4)) for _ in range(150)],(.3,.8))
    m.box(-.45,h-.05,-.62,.45,h+.26,-.10,(GRAN,'#b8afa0'),.03 if not lod else 0,.5);m.floor(-w,-w,w,w,h);m.solid(-.45,-.62,.45,-.10,0,h+.3);return m
# ---- pasture
def pwall(lod,L): # wall of field stones without clay, chest high, sunk deep for sloping ground
    m=Mesh(3131+int(L),lod);rg=m.rg;h=1.38
    m.box(-L/2,-1.5,-.34,L/2,h-.10,.34,(GRAN,'#5f5a50' if not lod else '#8f887a'),0,.9)
    if not lod:
        Mi.stones(m,L,-.45,h-.02,.36,rg);k=int(L/.36);O=[(-L/2+(i+.5)*L/k,h-.05+rg.normal(0,.03),rg.normal(0,.05)) for i in range(k)]
        for q in range(3):sel=O[q::3];m.scatter(Mi.proto_[q],[rotm(rg.uniform(0,6.28),-PI/2+rg.normal(0,.18))@np.diag([rg.uniform(.42,.60),rg.uniform(.55,.85),rg.uniform(1.8,3.0)]) for _ in sel],sel,.12,cols=[lin(Mi.STC[int(rg.integers(6))])*rg.uniform(.9,1.2) for _ in sel])
    m.solid(-L/2,-.38,L/2,.38,-2,h);return m
def pgate(lod): # gate of the pasture: two posts with a cross-beam, a leaf of poles standing open, bars beside it
    m=Mesh(3135,lod);rg=m.rg;W=(WOOD,'#a08a6c')
    for s in(1,-1):m.tube([[s*2.0,-.8,0],[s*2.0,1.4,0],[s*1.98,3.05,0]],[.17,.155,.14],W,n_(m,14,7));m.solid(s*2-.18,-.18,s*2+.18,.18,-1,3);m.box(s*2-.3,-.3,-.3,s*2+.3,.22,.3,(GRAN,'#a59c8c'),.05 if not lod else 0,.5)
    m.tube([[-2.5,2.72,0],[0,2.78,0],[2.5,2.72,0]],[.10,.115,.10],W,n_(m,12,6));m.tube([[-2.2,3.02,.02],[2.2,3.02,.02]],.07,W,n_(m,10,6))
    m.push(-1.86,0,.12,-1.25);[m.tube([[.05,y,0],[3.5,y+.02,0]],.045,W,n_(m,9,5)) for y in(.35,.85,1.35,1.8)];[m.tube([[x,.2,.05],[x,1.95,.05]],.05,W,n_(m,9,5)) for x in(.12,1.75,3.4)];m.tube([[.12,.3,.1],[3.4,1.85,.1]],.035,W,n_(m,8,5));m.solid(0,-.1,3.5,.12,-1,1.9);m.pop()
    for i in range(3):m.tube([[2.5+.08*i,.05+.11*i,.5],[5.6+.1*i,.05+.11*i,.62]],.05,W,n_(m,9,5))
    return m
def bend(P,N,th,tip,side=0.): # lower the neck of the standing horse: it is bent along its length, the head follows
    a=np.array([0,1.00,.50]);b=np.array([0,1.34,.98]);d=b-a;l=np.linalg.norm(d);d/=l;s=(P-a)@d;t=np.clip(s/l,0,1.0);hd=np.clip((s-l*.92)/(.14),0,1);hd=hd*hd*(3-2*hd);k=np.clip((P[:,1]-.55)/.25,0,1)*np.clip((P[:,2]-.30)/.20,0,1)
    u=np.linspace(0,1,60);e_=lambda v:np.clip(v/.55,0,1)**2*(3-2*np.clip(v/.55,0,1));an=th*e_(u);C=np.cumsum(np.r_[[[0,0]],np.c_[np.cos(an),-np.sin(an)][:-1]*l*(1+.24*min(1,th))/59],0) # centre line in (along, down)
    up=np.array([0,d[2],-d[1]]);q=(P-a)-s[:,None]*d;w=q@up;sx=q[:,0];A=th*e_(t);cx,cy=np.interp(t,u,C[:,0]),np.interp(t,u,C[:,1]);ex=np.where(s<0,s,np.where(s>l,s-l,0))
    R=lambda x,y,A:(x*np.cos(A)+y*np.sin(A),-x*np.sin(A)+y*np.cos(A));A2=A+tip*hd;ax,ay=R(ex,w,A2);al=cx+ax;dn=cy+ay;o=a+al[:,None]*d+dn[:,None]*up;o[:,0]+=sx+side*t*t*.25;o=P*(1-k[:,None])+o*k[:,None]
    nx,ny=R(N@d,N@up,A2*k);n=nx[:,None]*d+ny[:,None]*up;n[:,0]+=N[:,0];return o,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
def bare(m,k): # no halter on a loose horse: its straps take the colour of the coat beside them
    c0=Gw._PO['c'];r=c0[:,0]>2.6*c0[:,1]+.004;r&=c0[:,0]>.05;P=Gw._PO['f'][0]
    if r.any():from scipy.spatial import cKDTree as T;j=np.where(~r&(P[:,2]>.7)&(c0[:,:3]@[.3,.6,.1]>.03))[0];_,i=T(P[j]).query(P[r]);c=np.asarray(m.c[k],float).copy();c[r,:3]=c[j[i],:3];m.c[k]=c
def herd(lod,coat,th=1.80,tip=-1.12,s=1.,pose=0,side=0.,foal=None): # a horse at grass, without halter; now and then with its foal
    m=Mesh(3141+len(coat)+int(th*10),lod);Gw.horse(m,0,0,0,0,coat,pose,False);k=len(m.p)-1;bare(m,k)
    if coat=='chest':c=np.asarray(m.c[k],float).copy();c[:,:3]*=(.62,.80,1.02);m.c[k]=c
    P,N=bend(np.asarray(m.p[k],float),np.asarray(m.n[k],float),th,tip,side);m.p[k][:]=P*s;m.n[k][:]=N
    if foal:
        Gw.horse(m,0,0,0,0,foal,1,False);k=len(m.p)-1;bare(m,k);P,N=bend(np.asarray(m.p[k],float),np.asarray(m.n[k],float),.5,.1);P=P*np.array([.52,.60,.50]);a=.5;c,q=math.cos(a),math.sin(a);P=np.c_[P[:,0]*c+P[:,2]*q+.95,P[:,1],-P[:,0]*q+P[:,2]*c-.3];N=np.c_[N[:,0]*c+N[:,2]*q,N[:,1],-N[:,0]*q+N[:,2]*c];m.p[k][:]=P;m.n[k][:]=N
    return m
# ---- vegetable plots of Wangsimni
def leafp(n,l,w,c,up=.6,seed=5): # one plant: a rosette of n leaves
    def f(q):
        r=np.random.default_rng(seed)
        for i in range(n):
            a=i*2.4+r.uniform(-.3,.3);L=l*r.uniform(.75,1.1);d=np.array([math.sin(a),0,math.cos(a)]);s=np.array([d[2],0,-d[0]]);t=np.linspace(0,1,4);W=w*np.array([.15,.85,1.,.1]);C=np.array([d*(L*.85*u)+[0,L*up*(1.5*u-1.05*u*u)+.01,0] for u in t]);G=np.array([C-s*W[:,None]*.5,C+s*W[:,None]*.5]);U=np.stack([np.tile(t,(2,1)),np.tile(np.array([0,1])[:,None],(1,4))],-1)*.2;q.grid(G,U,(CLOTH,c));q.grid(G-[0,.002,0],U,(CLOTH,c),flip=True)
    return f
def plot(lod,kind): # 6 by 9 metres; ridges run along z
    m=Mesh(3160+ord(kind[0]),lod);rg=m.rg;W,L=6.,9.;wet=kind=='minari';n=8;dx=W/n
    if wet: # shallow water between low banks, water dropwort standing in it
        m.quad([-W/2,.03,L/2],[W/2,.03,L/2],[W/2,.03,-L/2],[-W/2,.03,-L/2],(EARTH2,'#3c3a28'),seg=3)
        for a,b,c,d in((-W/2-.3,-L/2-.3,W/2+.3,-L/2),(-W/2-.3,L/2,W/2+.3,L/2+.3),(-W/2-.3,-L/2,-W/2,L/2),(W/2,-L/2,W/2+.3,L/2)):m.box(a,-.3,b,c,.16,d,(EARTH2,'#7d6c4c'),.07 if not lod else 0,.8)
        pr=proto(leafp(4,.36,.10,'#6c9a42',1.25,7),'minr');O=[(rg.uniform(-W/2+.15,W/2-.15),.02,rg.uniform(-L/2+.15,L/2-.15)) for _ in range(330 if not lod else 70)]
    else:
        x=np.linspace(-W/2,W/2,n*(6 if not lod else 2)+1);z=np.linspace(-L/2,L/2,13 if not lod else 3);y=lambda x:.02+.15*np.clip(.5-.5*np.cos((x+W/2)/dx*2*PI),0,1)**.8;e=lambda z:np.clip((L/2-abs(z))/.35,0,1);G=np.array([[[a,y(a)*e(b)-.03*(1-e(b)),b] for b in z] for a in x]);m.grid(G,G[...,[0,2]]*.8,(EARTH2,'#7a6444'),flip=True)
        c,k,l,w,u={'mu':('#5f8a3a',6,.34,.10,1.0),'baechu':('#86aa4c',7,.27,.15,.75)}[kind];pr=proto(leafp(k,l,w,c,u,3),kind);O=[(-W/2+(i+.5)*dx+rg.normal(0,.03),.14,-L/2+.3+(j+rg.uniform(-.2,.2))*(L-.6)/(23 if not lod else 6)) for i in range(n) for j in range(24 if not lod else 7) if rg.random()<.93]
    m.scatter(pr,[rotm(rg.uniform(0,6.28))*rg.uniform(.75,1.25)*(1.7 if lod else 1) for _ in O],O,.22);return m
def hut(lod): # lookout in the fields on four poles: a floor of sticks under a straw roof, a ladder
    m=Mesh(3171,lod);rg=m.rg;y=1.55;W=(WOOD,'#a48e70')
    for x in(-1.15,1.15):
        for z in(-.95,.95):m.tube([[x*1.12,-.4,z*1.12],[x,y,z],[x*.97,3.15,z*.97]],[.075,.07,.06],W,n_(m,9,5));m.solid(x-.1,z-.1,x+.1,z+.1,-1,3)
    for z in(-.95,.95):m.tube([[-1.35,y-.05,z],[1.35,y-.05,z]],.06,W,n_(m,8,5));m.tube([[-1.3,3.12,z],[1.3,3.12,z]],.055,W,n_(m,8,5))
    for i in range(16 if not lod else 6):x=-1.2+2.4*i/(15 if not lod else 5);m.tube([[x,y+.03,-1.1],[x+rg.normal(0,.02),y+.035,1.1]],.045 if not lod else .1,W,n_(m,6,4))
    Mk.matg(m,-.9,.9,-.75,.75,y+.085);Nd.thatch(m,2.3,1.9,3.1,.85,ov=.55);[m.tube([[q*.22+.5,-.1,1.95],[q*.20+.5,y+.35,1.08]],.035,W,6) for q in(1,-1)];[m.tube([[.27,.25+.33*i,1.80-.18*i],[.73,.25+.33*i,1.80-.18*i]],.024,W,6) for i in range(4)];m.floor(-1.2,-1.1,1.2,1.1,y+.08);return m
KIND=dict(sga=bays(3001,4),sgb=bays(3002,3),sge=end,hwa=hwa,alt=alt,pwa=lambda l:pwall(l,10.),pwb=lambda l:pwall(l,5.),pgt=pgate,
  hga=lambda l:herd(l,'bay'),hgb=lambda l:herd(l,'chest',1.68,-.92,1.02,1,.5),hgc=lambda l:herd(l,'grey',.15,.05,1.04,2),hgd=lambda l:herd(l,'black',1.84,-1.2,.98,0,-.4),hge=lambda l:herd(l,'dun',1.74,-1.05,1.,1,.2,foal='bay'),hgf=lambda l:herd(l,'dark',.35,-.1,1.,1,.9),
  vga=lambda l:plot(l,'mu'),vgb=lambda l:plot(l,'baechu'),vgc=lambda l:plot(l,'minari'),hut=hut)
OWN=set(KIND);RAW=set(OWN);DULL=set();SHR=set();KEEP=No.KEEP+('minr','mu','baechu')
def build(kind='sga',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
