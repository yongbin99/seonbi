# The Han River below Seogang about 1800: the garrison Yanghwajin, the cliff Jamdubong, the pavilion Mangwonjeong, the rock Seonyubong with the letters on its northern cliff and the pavilion Samyujeong on its slope. build(kind, lod). Front of every model is +z.
# Recorded: the three pictures of Jeong Seon from about 1740 (a bare cone with streaks running down from its top; a wooded cliff that rises straight from the water); the letters 砥柱 on the northern cliff of Seonyubong; that Samyujeong had six posts at first and five more were added; its name; that Mangwonjeong was neither lavish nor poor, had an upper floor with a railing all round and stood on rock close to the water; its two names.
# Guessed: all measures, furniture and the shape of the rocks; the plan of both pavilions (an undated picture shows Mangwonjeong with three bays by one, the one rebuilt in 1989 has three by two: we follow the second); the letters are set from a printed face, not the hand of the envoy; gate and flag of the garrison.
from upriver import *
import upriver as Up
RK4=(GRAN,'#aeaa9a')
# ---- Seonyubong: the surface of the rock, from the same lines as peak() in jongno/js/yanghwa.js
def peak(a,b):
    t=np.arctan2(b,a);e=np.hypot(a/np.where(a>0,58,64),b/np.where(b>0,50,41));k=np.hypot(e,.07)-.07;q=np.minimum(e,1)
    rib=1-2*np.abs(np.sin(t*6.5+1+.8*np.sin(t*3+2)+.5*np.sin(e*6)));bd=np.sin(np.pi*np.minimum(e,1))
    return 2.4+37.6*np.maximum(0,1-k)**1.06+bd*(2.1*rib+1.0*np.sin(e*13+2.2*np.sin(t*3+.5)))-np.maximum(0,e-1)*14
def pek(lod):
    m=Mesh(3401,lod);g=np.random.default_rng(3401);nt=n_(m,500,96);ne=n_(m,128,30);f=np.linspace(0,2*PI,nt+1);e=np.r_[0,np.linspace(.015,1.13,ne)];F_,E_=np.meshgrid(f,e,indexing='ij')
    a=E_*np.cos(F_)*np.where(np.cos(F_)>0,58,64);b=E_*np.sin(F_)*np.where(np.sin(F_)>0,50,41);y=peak(a,b);T=np.arctan2(b,a);d=np.hypot(a,b);w=np.clip(E_*3.5,0,1)
    def cells(K,sa,sd,seed): # plates of stone, longer down the slope than across it: nearest seed and distance to the joint
        h=np.random.default_rng(seed);R=66*np.sqrt(h.uniform(0,1,K));t=h.uniform(-PI,PI,K);C=np.c_[R*np.cos(t),R*np.sin(t)];V=h.normal(0,1,(K,3));o=np.zeros(a.shape);c=np.zeros(a.shape)
        for i0 in range(0,a.shape[0],40):
            A=a[i0:i0+40,:,None]-C[:,0];B=b[i0:i0+40,:,None]-C[:,1];n=np.maximum(R,1.);u=(A*C[:,0]+B*C[:,1])/n;v=(-A*C[:,1]+B*C[:,0])/n;q=(u/sd)**2+(v/sa)**2;i=q.argmin(-1);J=np.take_along_axis;d1=J(q,i[...,None],-1)[...,0];uu=J(u,i[...,None],-1)[...,0];vv=J(v,i[...,None],-1)[...,0];np.put_along_axis(q,i[...,None],1e9,-1);d2=q.min(-1)
            o[i0:i0+40]=V[i,0]*.5+V[i,1]*.34*vv/sa+V[i,2]*.30*uu/sd;c[i0:i0+40]=np.clip(1-(np.sqrt(d2)-np.sqrt(d1))/.26,0,1)**1.4
        return o,c
    o1,c1=cells(190,3.4,9.5,61);o2,c2=cells(900,1.5,4.,62);rib=1-2*np.abs(np.sin(T*23+1+1.2*np.sin(d*.14)+.9*np.sin(T*5)))
    bed=.10*np.sin(y*2.3+2*np.sin(T*3));r=(.74*o1+.46*o2-.50*c1-.36*c2+.12*rib+.28)*w;r=np.clip(r,-.5,1.35);y=y+r+bed*w;bed=bed*0+.25*o1
    nx=np.cos(T)*(r+bed)*.5*w;nz=np.sin(T)*(r+bed)*.5*w;P=np.stack([a+nx,y,b+nz],-1);U=np.stack([a,b],-1)/1.7
    m.grid(P,U,RK4);h=np.clip(.5-.9*(1-2*np.abs(np.sin(T*6.5+1+.8*np.sin(T*3+2)+.5*np.sin(E_*6)))),0,1)*np.clip(E_*1.6-.2,0,1) # grass and moss in the hollows, dark joints
    Up.stain(m,a.size,(1-.6*c1-.45*c2)*(1+.16*o1+.14*o2)*(1+.18*np.clip(r-.3,-.5,1))*(.86+.14*np.sin(T*37+3*np.sin(d*.1))),.25+h*1.5)
    if not m.lod:
        Q=[]
        for _ in range(1500):
            i,j=g.integers(0,nt),int(ne*g.uniform(.05,.99)**.7)
            if c1[i,j]>.3 or g.random()<.2:Q.append(tuple(P[i,min(j,ne)]-np.array([0,.06,0])))
        Gb.weeds(m,Q,(.6,1.7))
    return m
def jju(lod): # the northern cliff with its two letters
    m=crag(lod,3402,20.,8.6,5.,.20,foot=((-6.4,-.8,1.8,1.7,2.2,1.4,431),(5.2,-.8,2.3,2.1,2.0,1.5,432),(8.,-.6,.9,1.2,1.5,1.,433)),flat=(0,4.5,2.9,1.7),big_=1.3)
    m.push(0,4.5,-.20*4.5+.5,0,-math.atan(.20));Hu.runs(m,'砥柱',0,0,1.75,z=.012,col=(CLOTH,'#4b473f'));m.pop();return m
def jca(lod):return crag(lod,3411,36.,22.5,7.,.15,foot=((-11,-.9,1.8,2.6,3.6,1.9,441),(-4.6,-1.,2.9,1.7,2.1,1.4,442),(2.6,-1.,2.0,3.0,3.2,2.2,443),(10.2,-.9,1.4,2.1,2.9,1.7,444),(7.0,-.7,4.0,1.1,1.4,1.,445),(14.8,-.9,.4,1.9,3.3,1.6,446)),big_=2.1)
def jcb(lod):return crag(lod,3412,26.,13.,5.,.24,foot=((-7,-.9,1.8,2.0,2.8,1.6,451),(1.8,-.9,2.5,2.4,2.4,1.8,452),(8.6,-.8,.9,1.6,2.2,1.4,453)),big_=1.5)
# ---- Mangwonjeong
def mwj(lod):
    X=[-3.9,-1.3,1.3,3.9];Z=[-2.4,0,2.4];b=1.45;hc=2.7;m=Mesh(3421,lod);rg=m.rg
    def furn(m,X,Z,b):
        y=b+.012;[mat_(m,x,z,y) for x,z in((-2.6,.9),(-2.6,-.5),(-3.3,.2),(2.4,1.3),(3.1,.5),(.1,1.5))];feast(m,-2.0,.2,y,.2);feast(m,2.3,.4,y,-.3);Bu.sdesk(m,.1,.75,y,0);Ut.paper(m,-.05,.05,y,.1)
    pav(lod,3421,X,Z,.02,b,hc,.17,lambda s,i:None if (s,i)==('B',1) else 'rail','hip',out=.8,ov=1.35,lift=.48,figs=0,hr=2.5,steps=(('B',0,1.5),),furn=furn,ground=True,ceil=False,m=m)
    m.box(-.62,-.04,-3.38,.62,.47,-2.93,(GRAN,'#d6cec2'),.03,.6);m.floor(-.62,-3.38,.62,-2.9,.47);m.box(-.5,.70,-2.90,.5,.96,-2.52,(GRAN,'#d9d1c5'),.025,.6);m.floor(-.54,-2.92,.54,-2.3,.96) # lower step, and a slab on the upper one
    hang(m,'望遠亭',b+hc+.10,2.4+.26,.46);m.push(0,0,-2.4);hang(m,'喜雨亭',b+hc-.30,.22,.28);m.pop()
    return m
# ---- Samyujeong: eleven posts, two bays of warm rooms and two of open floor
def syj(lod):
    X=[-4.9,-2.5,0,2.5,4.9];Z=[-1.7,1.7];b=1.05;hc=2.5;m=Mesh(3422,lod);rg=m.rg;r=.13
    def st(s,i):
        if s=='F':return dict(style='door',nl=4,kind='diag',low=.5,open_=.95 if i==1 else 0) if i<2 else None if i==2 else 'rail'
        if s=='B':return dict(style='win') if i<2 else 'rail'
        return dict(style='wall') if s=='L' else 'rail'
    def furn(m,X,Z,b):
        y=b+.012;Bu.sdesk(m,-2.2,.1,y,0);mat_(m,-2.2,-.55,y,1.1,.7);Hs.lampstand(m,-.6,-1.1,y);mat_(m,3.1,.3,y);mat_(m,4.1,-.4,y);feast(m,3.7,.5,y,.3)
    pav(lod,3422,X,Z,.45,b,hc,r,st,'hip',out=.7,ov=1.15,lift=.40,figs=0,hr=1.9,steps=(('F',1.25,1.4),),rooms=((-4.9,0,-1.7,1.7),),furn=furn,m=m)
    m.push(0,0,0,PI/2);Pk.fill(m,(-1.57,1.57),(b,b+hc-.36),rg=rg,z=0,tr=.4,style='door',nl=4,low=.5);m.pop();Pk.column(m,-2.5,0,b,b+hc,r*.9,base=False,head=1) if 0 else None
    hang(m,'三有亭',b+hc+.02,1.7+.24,.36);return m
# ---- garrison
def yjg(lod):
    h=Up.hang;Up.hang=lambda m,t,*a:h(m,'楊花鎭',*a)
    try:return Up.hjg(lod)
    finally:Up.hang=h
def pol(lod): # flagpole of the garrison, held by two posts of stone; the old map draws one beside the office
    m=Mesh(3432,lod);W=(WOOD,'#8a3a2a');m.tube([[0,-.4,0],[0,5,0],[0,10.2,0]],[.085,.07,.045],W,n_(m,12,6));m.solid(-.3,-.25,.3,.25,-1,3)
    for s in(1,-1):m.box(s*.13 if s>0 else -.31,-.5,-.11,.31 if s>0 else -.13,1.25,.11,(GRAN,'#b9b1a2'),.025 if not m.lod else 0,.7,ax=1)
    [m.tube([[-.2,y,0],[.2,y,0]],.035,(WOOD,'#5e4630'),6) for y in(.5,1.0)];m.lathe([(0,0),(.05,.02),(.075,.12),(.04,.24),(0,.42)],(FINE,'#c9a24a'),n_(m,12,6),0,10.2,0)
    n=18 if not m.lod else 6;k=7 if not m.lod else 3;u=np.linspace(0,1,n);Q=np.array([[[.06+2.5*a,9.95-.10*a-(1.35*(1-a))*v-.25*a*v,.16*a*math.sin(a*8+v)+.05*a*math.sin(a*17)] for v in np.linspace(0,1,k)] for a in u]);V=Q[...,[0,1]]*.8
    for c,z,y0,y1 in(((CLOTH,'#2d4f7c'),0,0,1),):m.grid(Q,V,c,flip=True);m.grid(Q-np.array([0,0,.008]),V,c)
    E_=Q[:,[0,1]].copy();E_[:,1]=Q[:,0]*.86+Q[:,-1]*.14;L_=Q[:,[-2,-1]].copy();L_[:,0]=Q[:,-1]*.86+Q[:,0]*.14;R=(CLOTH,'#a83428')
    for G in(E_,L_):m.grid(G+np.array([0,0,.006]),G[...,[0,1]]*.8,R,flip=True);m.grid(G-np.array([0,0,.014]),G[...,[0,1]]*.8,R)
    return m
KIND=dict(pek=pek,jju=jju,jca=jca,jcb=jcb,mwj=mwj,syj=syj,yjg=yjg,pol=pol)
OWN=set(KIND);SHR=set();RAW=OWN-{'yjg','mwj','syj'};DULL=set();KEEP=Nm.KEEP
def build(kind='mwj',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
