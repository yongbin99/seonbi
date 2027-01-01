# The valley outside Changuimun about 1800: the pavilion Segeomjeong on its boulder, the flat awning rock Chail-am, the carved rock Yeonyungdae, the two flagpole stones of the temple Jangui-sa in the yard of the camp Chongyungcheong, its shooting pavilion, the paper works Jojiseo, the white Buddha on the rock downstream. build(kind, lod). Front of every model is +z.
# Recorded: the pavilion's T-shaped plan, three bays and one, ten stone posts of different heights on the living rock, railing on all sides (foundations and the fan painting by Jeong Seon); the three characters on the standing rock; the two pillars, 3.63 m high, corners cut, one round hole on the inner side near the top; the steps of paper making and the tools; the seated figure on the rock, 4.83 m high, white.
# Guessed: every measure of the pavilion, the shape of the rocks, all workshops of the paper office, the shooting pavilion, the bridge, the fall, the paint of the figure.
from gang import *
import oegwak as Oe,dongnam as Dn,market as Mk,namdae as Nd,jungchon as Jc,huwon as Hu,dongbu as Db,yukjo as Yu,goods as Go,jongmyo as J,seonggyun as Sg
from palace import cols_,board_,ik
from huwon import pav,clip
from namdae import bench
from dongnam import tub,heap,big,IRN,W8
PRoof=Hu.PRoof;umaru=Hu.umaru;coffers=Hu.coffers;nangan=Hu.nangan;headbeams=Hu.headbeams;frame_=Hu.frame_
RK=(GRAN,'#ded8cd');RK2=(GRAN,'#cbc5ba');PULP=(CLOTH,'#e9e2cf');SHEET=(HANJI,'#efe6d0');BARK=(MAT,'#d8c9a4');BARKD=(MAT,'#5e4c38');PW=(FINE,'#8a6a48')
n_=lambda m,q,l=9:q if not m.lod else l
def rock(m,rg,x,y,z,rx,h,rz,mat,seed=1,amp=.18,n=22,flat=None,face=None): # as in huwon.py, with the sheet joints of this valley's granite and a picture that does not stretch on the flat top
    k=np.random.default_rng(seed);W=[(k.normal(size=3)*q,k.uniform(0,6.28),amp/(1+j*.55)) for j,q in enumerate((1.6,1.9,3.1,3.6,5.7,6.5,10,12))];th=np.linspace(0,2*PI,n*2+1);ph=np.linspace(-PI/2,PI/2,n+1);D=np.stack([np.cos(ph)[None]*np.sin(th)[:,None],np.sin(ph)[None]+0*th[:,None],np.cos(ph)[None]*np.cos(th)[:,None]],-1);r=1+sum(a*np.sin(D@f+o) for f,o,a in W);P=D*r[...,None]*[rx,h/2,rz]+[x,y+h/2,z]
    if flat is not None:P[...,1]=np.minimum(P[...,1],flat+.16*(P[...,1]-flat).clip(0));P[...,1]+=(P[...,1]>flat-.02)*.018*np.sin(P[...,0]*2.1+seed)*np.sin(P[...,2]*2.7)
    if face is not None:P[...,2]=np.minimum(P[...,2],face+.008*(P[...,2]-face).clip(0))
    if not m.lod and h>1.3: # joints: shallow grooves, nearly level, that run round the rock
        for j in range(3):q=y+h*(.34+.17*j+k.uniform(-.05,.05))+.10*h*.3*np.sin(th*2+k.uniform(0,6))[:,None];e=.9*h/n;g=np.exp(-((P[...,1]-q)/e)**2)*min(.10,.022*h);P[...,0]-=D[...,0]*g;P[...,2]-=D[...,2]*g
    N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9;s_=np.sign((N*D).sum(-1).mean());N=N*s_;u_=[N[:,j].mean(0) for j in(1,-2)];N[:,0]=u_[0]/np.linalg.norm(u_[0]);N[:,-1]=u_[1]/np.linalg.norm(u_[1]);v_=N[0]+N[-1];N[0]=N[-1]=v_/(np.linalg.norm(v_,axis=-1,keepdims=True)+1e-9);a,c=P.shape[:2];I=np.arange(a*c).reshape(a,c);q=[I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]];T_=np.concatenate([np.stack([q[i].ravel() for i in t],-1) for t in((0,1,2),(0,2,3))]);V=P.reshape(-1,3);M=N.reshape(-1,3)
    f=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]]);ok=np.linalg.norm(f,axis=1)>1e-9;T_=T_[ok];f=f[ok];w=(f*M[T_].sum(1)).sum(1)<0;T_[w]=T_[w][:,::-1];ax=np.argmax(np.abs(f)*[1,1.15,1],1)
    for g,(i,j) in enumerate(((2,1),(0,2),(0,1))): # the picture is laid on from the side each face looks to
        t=T_[ax==g]
        if len(t):u,inv=np.unique(t,return_inverse=True);m.add(V[u],M[u],V[u][:,[i,j]]/1.7+seed*.37,inv.reshape(-1,3),mat)
    return P
def segeom(lod): # the pavilion over the stream: a bar of three bays along the rock, one bay thrust out toward the water. y=0 is the court behind it
    m=Mesh(2601,lod);rg=m.rg;h,L,E_=1.25,3.35,3.6;r=.125;b=1.72;hc=2.45;yc=b+hc;yt=yc-.34;zb=-h
    # the living rock: a shelf under the bar, a lower one under the front, blocks at its foot
    rock(m,rg,0,-3.4,-1.1,7.6,5.2,3.5,RK,101,.06,n_(m,44,14),flat=.30);rock(m,rg,-.4,-3.6,3.4,6.6,4.2,4.6,RK,107,.06,n_(m,44,14),flat=-.75)
    for x,z,a,hh,c,s in((-7.4,2.2,2.4,3.4,2.6,111),(7.2,1.2,2.3,3.0,2.8,112),(5.4,6.6,2.2,2.2,1.9,113),(-4.8,7.4,2.4,1.9,1.7,114),(1.2,8.3,2.6,1.6,1.5,115)):rock(m,rg,x,-3.3,z,a,hh,c,RK2 if s%2 else RK,s,.11,n_(m,24,8))
    P=[(x,z) for z in(-h,h) for x in(-L,-h,h,L)]+[(s*h,E_) for s in(1,-1)]
    for x,z in P: # shafts of stone, four faces with cut corners, thinner at the top; none as tall as its neighbour
        y0=(.02 if z<0 else -.35 if z==h else -1.3);y1=b-.30;a0,a1=.25,.17
        for i in range(8):
            g=lambda a,c,y:[(a,y,-a+c),(a,y,a-c),(a-c,y,a),(-a+c,y,a),(-a,y,a-c),(-a,y,-a+c),(-a+c,y,-a),(a-c,y,-a)];A,B=g(a0,.07,y0),g(a1,.05,y1);k=(i+1)%8;o=np.array([x,0,z]);m.quad(np.array(A[k])+o,np.array(A[i])+o,np.array(B[i])+o,np.array(B[k])+o,(GRAN,'#d2c8b8'),seg=.5)
        column(m,x,z,b-.32,yc,r,base=False,head=1);m.solid(x-.2,z-.2,x+.2,z+.2,-4,b+2.6)
    S=[(0,np.array([-L,-h]),h),(0,np.array([h,L]),h),(0,np.array([-h,h]),E_),(PI,np.array([-L,-h,h,L]),h),(PI/2,np.array([-h,h]),L),(-PI/2,np.array([-h,h]),L),(PI/2,np.array([-E_,-h]),h),(-PI/2,np.array([h,E_]),h),(0,np.array([-h,h]),h)]
    headbeams(m,S,yc,r,.34);frame_(m,S,b);o=.34 # the floor runs a hand beyond the posts and carries the railing
    V=[(-L-o,-h-o),(L+o,-h-o),(L+o,h+o),(h+o,h+o),(h+o,E_+o),(-h-o,E_+o),(-h-o,h+o),(-L-o,h+o)]
    for i in range(8):
        a,c=V[(i+1)%8],V[i];a_,c_=np.array(a,float),np.array(c,float);d=np.sign(c_-a_);nn=np.array([-d[1],d[0]])
        if i==0:nangan(m,tuple(a_-nn*.07),(.75,a[1]-nn[1]*.07),b,.52);nangan(m,(-.75,a[1]-nn[1]*.07),tuple(c_-nn*.07),b,.52)
        else:nangan(m,tuple(a_-nn*.07),tuple(c_-nn*.07),b,.52)
        lo,hi=np.minimum(a_,c_)-.05,np.maximum(a_,c_)+.05;e=.052 if d[0]==0 else 0;m.box(lo[0],b-.24,lo[1]+e,hi[0],b-.03,hi[1]-e,(PAINT,GRN),.01,.8)
    R4=((-L-o,-h-o,L+o,h+o),(-h-o,h+o,h+o,E_+o))
    for x0,z0,x1,z1 in R4:m.floor(x0,z0,x1,z1,b);m.quad([x0,b-.10,z0],[x1,b-.10,z0],[x1,b-.10,z1],[x0,b-.10,z1],(PLANK,'#8a6a4a'),seg=1.5)
    yax=ik(m,S[:-1],yc);kw=dict(ov=1.20,hr=1.55,lift=.42,figs=3,slope=.70,big=.66,p=.29);g=.10
    k0,i0=len(m.p),len(m.inst);roof(m,2*L,2*h,0,yax,**kw);clip(m,k0,i0,lambda x,z:~((z>0)&(np.abs(x)<z-g)))
    k0,i0=len(m.p),len(m.inst);m.push(0,0,(E_-h)/2,-PI/2);roof(m,E_+h,2*h,0,yax,**kw);m.pop();clip(m,k0,i0,lambda x,z:z>np.abs(x)-g)
    B_=h+1.20;R=B_*.70;q=h/B_;y_=yax+.50-R*((1-q)-.345*q*(1-q))
    for sx in(1,-1):u=np.linspace(.25,B_-.05,9);qv=u/B_;yv=y_+R*((1-qv)-.345*qv*(1-qv));PRoof.rail(type('o',(),dict(m=m))(),np.stack([sx*u,yv+.05,u],-1),.34,.05,(CLAY,'#a8a8a8'))
    board_(m,'s:洗劍亭',.44,yc+.18,E_+.42,.22)
    # steps from the court, the last one as high as the sill
    m.push(0,0,-h-o-.55,PI);stairs(m,1.5,1.38,0,rg,n=7,run=.30,cheek=False);m.pop();m.box(-.75,-.4,-h-o-.58,.75,1.38,-h-o+.02,(GRAN,'#cfc6b6'),.03,.6);m.floor(-.75,-h-o-.6,.75,-h-o+.05,1.38)
    m.floor(-6.2,-3.4,6.2,1.9,.28);m.floor(-5.2,1.9,4.6,6.6,-.78)
    if lod:[m.quad([x0,b,z1],[x1,b,z1],[x1,b,z0],[x0,b,z0],(PLANK,'#8a6a48'),seg=4) for x0,z0,x1,z1 in R4];[m.quad([x0,yc,z0],[x1,yc,z0],[x1,yc,z1],[x0,yc,z1],(PAINT,'#2a4a3c'),seg=4) for x0,z0,x1,z1 in((-L,-h,L,h),(-h,h,h,E_))];return m
    umaru(m,-L-o,-h-o,L+o,h+o,b+.005,7);umaru(m,-h-o,h+o+.01,h+o,E_+o,b+.005,3);[coffers(m,*c,yc+.13,.5) for c in((-L+.1,-h+.1,-h-.1,h-.1),(-h+.1,-h+.1,h-.1,h-.1),(h+.1,-h+.1,L-.1,h-.1),(-h+.1,h+.1,h-.1,E_-.1))]
    y=b+.01;mats(m,[(-2.2,-.3),(-2.2,.5),(0,.2),(.4,2.1)],y);Hs.soban(m,-1.2,.1,y,.2);sdesk(m,.3,2.9,y,PI);m.lathe([(.05,0),(.09,.03),(.10,.14),(.05,.22),(.028,.24),(.035,.30),(.03,.30),(0,.27)],(GLAZE,'#e6ebea'),18,-1.55,y,.35)
    m.box(-.52,yc-.33,-h+.16,.52,yc+.06,-h+.20,(FINE,'#2c2622'),.01,.5);m.box(-.56,yc-.37,-h+.145,.56,yc+.10,-h+.165,(PAINT,RED),.01,.5) # the board with the king's poem; its words are not in what we read, so none are shown
    return m
def yyd(lod): # standing rock beside the road with the three characters cut by order of King Yeongjo in 1754
    m=Mesh(2602,lod);rg=m.rg;rock(m,rg,0,-1.0,-1.5,2.5,6.3,2.3,RK2,121,.07,n_(m,36,11),face=.35);[rock(m,rg,x,-.8,z,a,h,c,RK,s,.12,n_(m,22,8)) for x,z,a,h,c,s in((-2.7,-1.6,1.6,4.2,1.7,122),(2.6,-1.9,1.7,3.4,1.8,123),(1.9,.5,1.0,1.5,.8,124),(-2.0,.5,.9,1.3,.7,125))]
    m.push(0,0,.385);Hu.runs(m,'鍊戎臺',0,2.75,.92,vert=True);m.pop();[m.solid(*q,-2,4) for q in((-4,-3.4,4,-.1),(-2.7,-.2,-1.2,1.1),(1,-.2,2.8,1.1))];return m
SL=((0,0,9.4,2.6,5.0,0.,131),(-8.2,2.6,5.0,2.2,3.6,-.32,132),(7.6,3.0,5.2,2.0,3.6,-.42,133),(1.4,5.4,6.2,2.0,2.8,-.70,134),(-5.2,-4.0,4.6,2.0,2.6,.18,135))
def chl(lod): # Chail-am, the broad rock before the pavilion on which awnings were pitched: shelves of pale granite worn smooth. y=0 is its top
    m=Mesh(2603,lod);rg=m.rg
    Q=[]
    for x,z,a,h,c,t,s in SL:Q.append(rock(m,rg,x,t-h*.62,z,a,h*1.25,c,RK if s%2 else (GRAN,'#cdc3b2'),s,.05,n_(m,40,13),flat=t-.06));m.floor(x-a*.76,z-c*.74,x+a*.76,z+c*.74,t)
    for x,z,a,h,c,s in((-11.6,-1.8,1.5,2.2,1.3,141),(10.4,-1.9,1.9,2.6,1.4,142),(4.4,-4.9,1.6,2.2,1.1,143)):rock(m,rg,x,-1.1,z,a,h,c,RK2,s,.13,n_(m,22,8));m.solid(x-a*.7,z-c*.7,x+a*.7,z+c*.7,-2,h*.5)
    if lod:return m
    Q=np.concatenate([q.reshape(-1,3) for q in Q]);top=lambda x,z,r=.55:float(Q[np.hypot(Q[:,0]-x,Q[:,2]-z)<r][:,1].max())
    m.push(3.4,max(top(3.4+u,-.6+v) for u in(-1.5,0,1.5) for v in(-.9,0,.9))-.01,-.6,.12);Mk.shade(m,4.6,3.2,2.05,2.35,'cloth','#e9e3d2');Mk.matg(m,-1.9,1.9,-1.2,1.2,0,'#cdb67e');Hs.soban(m,-.5,-.1,.03,.1);Hs.soban(m,.9,.1,.03,-.3);m.lathe([(.05,0),(.09,.03),(.10,.14),(.05,.22),(.028,.24),(.035,.30),(.03,.30),(0,.27)],(GLAZE,'#e6ebea'),18,.25,.03,.35);Go.basket(m,-1.6,-.8,.24,.22,.03);m.pop()
    INK=(CLOTH,'#26231f') # children practised their writing on the stone
    for t,x,z,a,s in(('天地',-4.6,.2,.25,.50),('玄黃',-3.3,1.0,-.15,.42),('日月',-5.6,1.6,.5,.46),('春',-2.4,-.6,.1,.55),('山水',-6.2,-.4,-.3,.40)):m.push(x,top(x,z)+.006,z,a,-PI/2);Hu.runs(m,t,0,0,s,col=INK,vert=True);m.pop()
    for x,z in((-3.9,.1),(-4.7,2.2)):m.push(x,top(x,z),z);m.box(-.07,.0,-.10,.07,.035,.10,(STONE,'#26262a'),.006,.3);m.tube([[.14,.01,-.08],[.18,.01,.14]],.007,(FINE,'#c8a468'),6);m.pop()
    return m
def boul(lod,seed,L): # boulders of the stream
    m=Mesh(seed,lod);rg=m.rg
    for i,(x,z,a,h,c,fl) in enumerate(L):
        rock(m,rg,x,-h*.45,z,a,h,c,(RK,RK2,(GRAN,'#cdc3b2'))[i%3],seed*3+i,.06 if fl else .12,n_(m,26,8),flat=h*.40 if fl else None)
        (m.floor if fl else m.solid)(x-a*.7,z-c*.7,x+a*.7,z+c*.7,*((h*.42,) if fl else (-2,h*.45)))
    return m
def dnp(lod): # a fall of some eight metres over ledges, the pool at its foot. The hill closes in behind
    m=Mesh(2606,lod);rg=m.rg
    for i,(x,z,a,h,c,f,t) in enumerate(((-5.4,-4.6,3.9,11.6,3.0,None,8.9),(5.3,-4.8,3.7,11.0,2.9,None,8.2),(0,-4.6,4.4,10.4,3.4,-1.5,None),(.3,-2.2,2.5,6.2,2.0,-.45,None),(-.3,-.6,2.6,2.8,1.5,None,None),(-4.6,1.5,1.9,2.6,1.6,None,None),(4.5,1.4,2.0,2.2,1.7,None,None),(-3.9,-2.5,2.3,8.4,2.0,None,6.1),(3.9,-2.3,2.2,7.6,1.9,None,5.2),(-6.3,-1.6,2.6,6.4,2.3,None,4.0),(6.1,-1.5,2.4,5.8,2.2,None,3.3),(-3.3,-.5,1.5,4.4,1.3,None,2.5),(3.2,-.3,1.5,3.9,1.3,None,2.0),(-2.2,-5.2,2.4,13.2,2.2,None,9.6),(2.9,-5.4,2.4,12.6,2.2,None,10.2))):rock(m,rg,x,-1.6,z,a,h,c,RK2 if i%3 else RK,151+i,.15 if i<3 or i>6 else .09,n_(m,28 if i<3 else 20,8),face=f,flat=t)
    st=((8.75,-1.75,.42),(5.35,-1.02,.62),(4.35,-.72,.72),(1.55,.35,.95),(.95,.62,1.05),(-.45,1.75,1.15)) # lip, ledges and pool: height, depth, half width of the water
    for k in range(5):
        (ya,za,wa),(yb,zb,wb)=st[k],st[k+1];n=n_(m,(17,15,21,19,25)[k],4)
        for j in range(n):
            f=(j+.5)/n*2-1+rg.normal(0,.05);t=np.linspace(.0,1.03,n_(m,10,3));dr=t**(1.6 if k%2==0 else 1.);X=f*(wa+(wb-wa)*t)+.05*np.sin(t*rg.uniform(3,9)+j);Y=ya+(yb-ya)*dr;Z=za+(zb-za)*t**.7+.10*(1-f*f)+rg.uniform(0,.09);W_=(.075 if not lod else .2)*rg.uniform(.5,1.5)*(1+.5*t)*(1-.5*np.clip((t-.9)/.13,0,1))
            G=np.stack([np.stack([X-W_,Y,Z],-1),np.stack([X,Y,Z+.022],-1),np.stack([X+W_,Y,Z],-1)],0);m.grid(G,np.stack([G[...,0],G[...,1]],-1)/1.1,(CLOTH,('#ffffff','#dde7e8','#b4c6c8','#f2f6f6','#93a9ab')[int(rg.integers(5))]),flip=bool(np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[2]<0))
    a=np.linspace(0,2*PI,n_(m,41,13));q=np.linspace(0,1,n_(m,6,3));G=np.stack([3.0*q[:,None]*np.sin(a),-.42+0*q[:,None]*a,3.0+2.4*q[:,None]*np.cos(a)],-1);m.grid(G,G[...,[0,2]]/1.4,(GLAZE,'#3a4a44'),flip=bool(np.cross(G[1,1]-G[0,1],G[1,2]-G[1,1])[1]<0))
    if not lod:[m.lathe([(0,q*.45),(q*.7,q*.25),(q,0)],(CLOTH,'#f4f8f8'),8,x,y,z,wob=.15) for y,z0,w_,n in((-.43,1.9,1.5,46),(1.0,.72,1.0,16),(4.4,-.70,.7,12)) for _ in range(n) for x,z,q in((rg.normal(0,w_*.55),z0+abs(rg.normal(0,.35 if y<0 else .06)),rg.uniform(.05,.17)),)]
    m.solid(-8,-7,8,.2,-3,7);m.solid(-6.3,-.4,-3,2.2,-3,1);m.solid(2.9,-.4,6.2,2.4,-3,1);return m
def skd(lod): # bridge of pine trunks with brushwood and earth on top, as laid each year after the floods. The road runs along x, y=0 is its top
    m=Mesh(2607,lod);rg=m.rg;L,W_=8.,1.9;LG=(FINE,'#8f7e68')
    for x in(-4.6,-1.5,1.5,4.6):
        for s in(1,-1):m.tube([[x,-3.,s*1.75],[x+.03,-.42,s*1.5]],[.13,.11],LG,n_(m,10,5),seg=1);m.solid(x-.12,s*1.6-.12,x+.12,s*1.6+.12,-3,-.5)
        m.tube([[x,-.38,-2.1],[x,-.38,2.1]],.12,LG,n_(m,10,5),seg=1)
    for z in np.linspace(-1.5,1.5,n_(m,7,3)):m.tube([[-L,-.24,z],[L,-.24+rg.normal(0,.01),z+rg.normal(0,.04)]],[.11,.09],LG,n_(m,8,4),seg=1.5)
    if not lod:pr=proto(lambda q:q.tube([[0,0,-1],[.02,.02,0],[0,0,1]],.02,(FINE,'#ffffff'),5),'brush');O=[(x,-.13,rg.normal(0,.1)) for x in np.arange(-L,L,.11)];m.scatter(pr,np.array([rotm(rg.normal(0,.08))@np.diag([1,1,2.05+rg.uniform(0,.18)]) for _ in O]),np.array(O),.2,cols=[lin('#7a6a50')]*len(O))
    k=(n_(m,49,9),n_(m,15,5));X,Z=np.meshgrid(np.linspace(-L-.5,L+.5,k[0]),np.linspace(-1.98,1.98,k[1]),indexing='ij');Y=.0-.10*np.abs(Z/1.98)**6-.03*np.cos(Z*2.2)**2+.02*np.sin(X*2.3+Z)*np.sin(Z*3+X*.7);m.grid(np.stack([X,Y,Z],-1),np.stack([X,Z],-1)/1.5,(EARTH2,'#a39072'),flip=True)
    for s in(1,-1):G=np.array([[[x,-.02-.13*v,s*(1.90+.10*v)] for v in(0,1)] for x in np.linspace(-L-.5,L+.5,9)]);m.grid(G,G[...,:2]/1.3,(EARTH2,'#8b7a5c'),flip=bool(np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[2]*s<0))
    if not lod:Gb.weeds(m,[(rg.uniform(-L,L),-.04,s*rg.uniform(1.72,1.95)) for s in(1,-1) for _ in range(60)],(.25,.6))
    m.floor(-L-.5,-1.98,L+.5,1.98,0);return m
def dgj(lod): # the two flagpole stones of the temple Jangui-sa, 3.63 m high, standing east and west of each other
    m=Mesh(2608,lod);rg=m.rg;H=3.63;mt=(GRAN,'#c6bba9');m.box(-1.15,-.5,-.62,1.15,.10,.62,(GRAN,'#aea392'),.06,.6)
    for s in(1,-1):
        o=[(-.25,0),(.25,0),(.245,H-.30),(.16,H-.10),(0,H),(-.16,H-.10),(-.245,H-.30)];m.push(s*.72,0,0,PI/2);m.poly(o,.46,mt,.045);m.push(0,H-.62,-s*.232);m.box(-.07,-.07,-.006,.07,.07,.006,(STONE,'#221e19'),.05,.2);m.pop();m.pop();m.solid(s*.72-.25,-.28,s*.72+.25,.28,-1,4)
    return m
def sjp(lod): # shooting pavilion of the camp: three bays open to the range, a closed back, bows hung along it, the drum for a hit
    X=np.linspace(-3.9,3.9,4);Z=(-1.8,1.8)
    def g(m,X,Z,b):
        y=b+.006;mats(m,[(-1.0,-.2),(.2,-.2),(1.4,-.3)],y);sdesk(m,2.7,-.3,y,0);J.drum(m,-3.0,.7,y,.42,'#8a2a20',.3);m.box(-2.6,y+1.5,Z[0]+.20,2.6,y+1.56,Z[0]+.26,(FINE,'#6a4a30'),.005,.7,ax=0)
        if not lod:[Sg.bow(m,-2.3+i*.42,y+1.0,Z[0]+.34) for i in range(12)]
        for x in(-3.2,3.2):m.lathe([(0,.02),(.13,.02),(.145,.62),(.16,.63),(.14,.0)],(FINE,'#5a2418'),14,x,y,-1.1);[m.tube([[x+.05*math.cos(i),y+.05,-1.1+.05*math.sin(i)],[x+.12*math.cos(i),y+.92,-1.1+.12*math.sin(i)]],.005,(FINE,'#c8b080'),4) for i in range(n_(m,10,0))]
    return pav(lod,2609,X,Z,t=.50,b=.72,hc=2.55,r=.14,st=lambda s,i:None if s=='F' else dict(style='plank') if s=='B' else 'rail',figs=3,big=.7,sign='s:射亭',sh=.40,ceil=False,steps=(('F',0,3.),),furn=g)
# ---- the paper works. All sheds alike: posts, a floor of beaten earth, tiles
def shed(lod,seed,nx,w,d,hc,furn,open_='F',step=None,b=.24,**k):
    X=np.linspace(-w/2,w/2,nx+1);return pav(lod,seed,X,np.array([-d/2,d/2]),.20,b,hc,.14,lambda s,i:None if s in open_ else V_,'gab',.65,1.1,boards=[],steps=(('F',0,step or w*.7),),ceil=False,furn=furn,**k)
def stackp(m,x,z,y,w,d,h,c='#efe6d0',bands=3): # finished sheets in piles, an edge here and there out of line
    k=max(1,int(h/.07)) if not m.lod else 1
    for i in range(k):j,q=(m.rg.normal(0,.008,2) if k>1 else (0,0));m.box(x-w/2+j,y+h*i/k,z-d/2+q,x+w/2+j,y+h*(i+1)/k-.002,z+d/2+q,(HANJI,c if i%3 else '#e4d9bf'),.003,.5)
    if not m.lod:[m.box(x-w/2+w*(i+1)/(bands+1)-.02,y-.002,z-d/2-.014,x-w/2+w*(i+1)/(bands+1)+.02,y+h+.004,z+d/2+.014,(CLOTH,'#b8a888'),0,.4) for i in range(bands)]
def jtg(lod): # vat house: four wooden vats, over each the screen on its single cord; behind, the wet sheets in a pile under a board and a stone
    def g(m,X,Z,b):
        w=(PLANK,'#9a7c58')
        for i in range(4):
            x=(X[i]+X[i+1])/2;z=.35;a,c,h=1.12,.66,.74
            for s in(1,-1):m.box(x-a,b,z+s*c-.035,x+a,b+h,z+s*c+.035,w,.008,.7,ax=0);m.box(x+s*a-.035,b,z-c,x+s*a+.035,b+h,z+c,w,.008,.7)
            m.quad([x-a,b+h-.13,z+c],[x+a,b+h-.13,z+c],[x+a,b+h-.13,z-c],[x-a,b+h-.13,z-c],(GLAZE,'#c9c6b4'),seg=.5);m.solid(x-a-.05,z-c-.05,x+a+.05,z+c+.05,b-1,b+.8)
            m.tube([[x,b+2.5,z-.1],[x,b+1.62,z-.1]],.008,ROPE,5);m.push(x,b+1.10-.12*(i%2),z-.02,0,.16-.3*(i%2)) # screen of split bamboo on its frame, a fresh sheet on two of them
            [m.box(-.78,-.02,q-.018,.78,.02,q+.018,(FINE,'#a8875c'),.004,.5,ax=0) for q in(-.38,0,.38)];[m.box(q-.018,-.02,-.38,q+.018,.02,.38,(FINE,'#a8875c'),.004,.5) for q in(-.76,0,.76)];m.box(-.75,.022,-.36,.75,.028,.36,(FINE,'#c8b27c') if i%2 else (CLOTH,'#ddd6c0'),.001,.4,ax=0);m.tube([[-.5,.02,-.38],[0,.55,0],[.5,.02,-.38]],.006,ROPE,4,cap=False);m.pop()
            zz=Z[0]+.75;m.box(x-.85,b,zz-.50,x+.85,b+.22,zz+.50,w,.01,.7,ax=0);hh=.20+.13*((i*2)%3);m.box(x-.72,b+.22,zz-.38,x+.72,b+.22+hh,zz+.38,(CLOTH,'#e2dbc6'),.02,.5);m.solid(x-.85,zz-.5,x+.85,zz+.5,b-1,b+.8)
            if i!=1:m.box(x-.80,b+.22+hh,zz-.44,x+.80,b+.27+hh,zz+.44,w,.008,.7,ax=0);rock(m,m.rg,x-.25,b+.27+hh,zz,.24,.28,.20,RK2,161+i,.12,n_(m,14,6));rock(m,m.rg,x+.32,b+.27+hh,zz+.05,.20,.24,.19,RK,171+i,.12,n_(m,14,6))
        for x,f in((X[1],W8),(X[3],(GLAZE,'#8f9478'))):tub(m,x,1.55,b,.34,.52,f) # slime of hibiscus root, which keeps the fibres afloat
        if not lod:m.tube([[X[1]+.1,b+.3,1.5],[X[1]+.42,b+1.25,1.72]],.016,PW,6);Go.basket(m,X[2]+.05,1.6,.30,.26,b,PULP)
    return shed(lod,2610,4,12.0,5.0,2.7,g)
def bsk(lod): # boiling house: bark cooked in lye of ashes in two great cauldrons; the leached ash in a sieve over a jar, washed bark draining on a hurdle
    def g(m,X,Z,b):
        big(m,(X[0]+X[1])/2+.2,-.9,b,(GLAZE,'#5a4c34'));big(m,(X[1]+X[2])/2,-.9,b,(MAT,'#b9a67c'))
        x=(X[2]+X[3])/2;Go.jar(m,x,-1.1,.85,b,(GLAZE,'#4a3626'),False);m.lathe([(.50,.86),(.54,.90),(.54,1.14),(.50,1.14),(.48,.94),(0,.92)],(FINE,'#b8a468'),22,x,b,-1.1);m.lathe([(0,1.24),(.2,1.20),(.48,1.06)],(EARTH2,'#a39e94'),18,x,b,-1.1,wob=.03);m.solid(x-.45,-1.55,x+.45,-.65,b-1,b+1.1)
        heap(m,X[3]-.1,-1.6,.5,.45,.45,(EARTH2,'#8f8a80'),b);x=X[3]-.7;[m.tube([[x+q,b,z],[x+q,b+.55,z]],.03,PW,6) for q in(-.7,.7) for z in(.5,1.3)];[m.tube([[x-.85,b+.57,z],[x+.85,b+.57,z]],.022,PW,6) for z in np.linspace(.45,1.35,n_(m,7,3))];m.push(x,b+.60,.9);bun(m,-.35,0,0,.95);bun(m,.35,0,0,.9);m.pop();m.solid(x-.85,.4,x+.85,1.4,b-1,b+.8)
        tub(m,X[1],1.2,b,.38,.44,W8);tub(m,X[2]-.1,1.35,b,.36,.42,(MAT,'#c4b48c'))
        if not lod:Hs.firewood(m,X[0]+.9,Z[0]+.42,1.6,1.1);m.tube([[X[1]-.15,b+.95,-.9],[X[1]-.05,b+1.9,-.35]],.022,PW,7)
    return shed(lod,2611,3,10.0,5.2,3.1,g)
def bun(m,x,y,z,L,c='#d9cba8',a=0,r=.17): # bundle of bark strips tied twice
    m.push(x,y,z,a);rg=m.rg
    if m.lod:m.tube([[0,r*.8,-L/2],[0,r*.8,L/2]],r,(MAT,c),6,seg=1)
    else:
        for i in range(13):t=i*2.4;q=r*.78*math.sqrt(i/13);u,v=q*math.cos(t),q*math.sin(t)*.8+r*.8;e=lambda:rg.uniform(.9,1.06);m.tube([[u*1.3+rg.normal(0,.02),v*.8,-L/2*e()],[u*.8,v,-L/5],[u*.8,v,L/5],[u*1.3+rg.normal(0,.02),v*.8,L/2*e()]],r*.27,(MAT,c),5,seg=.5)
        [m.tube([[1.02*r*math.cos(t),r*.8+1.02*r*.85*math.sin(t),q] for t in np.linspace(0,2*PI,13)],.011,(MAT,'#8a7448'),5,cap=False) for q in(-L*.2,L*.2)]
    m.pop()
def bts(lod): # beating shed: washed fibre pounded with clubs on slabs of stone until it is pulp; specks are picked out in baskets of water beforehand
    def g(m,X,Z,b):
        for i in range(3):
            x=(X[i]+X[i+1])/2;z=-.15;m.box(x-.80,b,z-.50,x+.80,b+.46,z+.50,(GRAN,'#b9ae9e'),.06,.6);m.box(x-.66,b+.455,z-.38,x+.66,b+.475,z+.38,(CLOTH,'#d9d2bd'),.01,.4);heap(m,x-.1,z,.42,.28,.16,PULP,b+.46,.03,False);m.solid(x-.8,z-.5,x+.8,z+.5,b-1,b+.6)
            for j,(u,v,a) in enumerate(((.42,.30,.5),(-.5,-.28,-.7))):m.push(x+u,b+.53,z+v,a,0,PI/2-.12);m.tube([[0,-.34,0],[0,-.05,0],[0,.0,0],[0,.30,0]],[.045,.05,.022,.018],(FINE,'#a08560'),n_(m,10,5),seg=.5);m.pop()
            mats(m,[(x,z+1.0),(x,z-1.0)],b+.01,'#b89f66')
        tub(m,X[0]+.5,1.3,b,.40,.44,(CLOTH,'#dcd6c2'));tub(m,X[3]-.5,1.35,b,.40,.44,W8);Go.basket(m,X[1]+.05,1.35,.34,.24,b,PULP);Go.basket(m,X[2],-1.5,.34,.24,b,PULP)
    return shed(lod,2612,3,9.0,4.6,2.6,g)
def dch(lod): # fulling house: piles of damp sheets under hammers worked by foot, blow upon blow until they are smooth and close. Convicts served their sentence here
    def g(m,X,Z,b):
        w=(PLANK,'#86683f')
        for i in range(4):
            x=(X[i]+X[i+1])/2;up=(.20,.03,.03,.17)[i];m.box(x-.42,b-.05,.62,x+.42,b+.20,1.42,(GRAN,'#b5aa9b'),.05,.5);stackp(m,x,1.02,b+.20,.62,.56,.10+.03*(i%2),bands=0)
            m.push(x,b+.66,-.15,0,-up);m.beam([0,0,-1.75],[0,0,1.35],.16,.15,w,.012);m.box(-.17,.07,-1.75,.17,.11,-1.3,w,.008,.5);m.box(-.15,-.34,1.0,.15,.14,1.32,(PLANK,'#5a4430'),.02,.5);m.pop();[m.box(x+s*.18-.045,b,-.22,x+s*.18+.045,b+.82,-.08,w,.008,.5) for s in(1,-1)];m.tube([[x-.27,b+.66,-.15],[x+.27,b+.66,-.15]],.03,PW,8);m.solid(x-.3,-1.9,x+.3,1.45,b-1,b+.85)
            [m.tube([[x+s*.55,b,-1.5],[x+s*.55,b+1.15,-1.5]],.03,PW,7) for s in(1,-1)];m.tube([[x-.62,b+1.1,-1.5],[x+.62,b+1.1,-1.5]],.03,PW,7)
        stackp(m,X[2],1.6,b,.75,.5,.34);tub(m,X[0]+.35,1.65,b,.28,.34,W8)
    return shed(lod,2613,4,10.4,4.8,2.75,g)
def jst(lod): # finishing room: sheets trimmed with a long knife against a board, counted by twenty, tied; rolls for the great letters to Peking; a heated room whose floor is covered with sheets to dry
    X=np.linspace(-6,6,6);Z=(-2.3,2.3)
    def g(m,X,Z,b):
        y=b+.006;[stackp(m,X[0]+.75+.95*i,Z[0]+.55,y,.78,.52,.30+.14*((i*5)%3),('#efe6d0','#e9dcc0','#f2ead8')[i%3]) for i in range(7)];m.box(-2.6,y,.1,-.6,y+.20,1.3,(FINE,'#b08a5c'),.01,.7,ax=0);stackp(m,-1.7,.7,y+.20,.9,.62,.09,bands=0);m.box(-2.3,y+.30,.36,-1.1,y+.315,.44,(FINE,'#6a4a30'),.003,.5,ax=0);m.push(-1.0,y+.31,.46,.2);m.poly([(-.30,-.02),(.02,-.03),(.02,.03),(-.28,.03)],.006,IRN,.001);m.tube([[.02,0,0],[.18,0,0]],.014,PW,7);m.pop()
        mats(m,[(-1.7,1.75),(-4.4,.2),(-4.4,1.2)],y);sdesk(m,-4.4,-.55,y,PI);q=proto(lambda q:q.tube([[0,0,-.42],[0,0,.42]],.036,(HANJI,'#ffffff'),12),'jroll')
        if not lod:O=[(X[0]+.5+.085*(i%7)+.04*((i//7)%2),y+.04+.068*(i//7),1.55) for i in range(28)];m.scatter(q,np.array([np.eye(3)]*28),np.array(O),.04,cols=[lin('#ece2ca')]*28)
        k=b+.013 # sheets on the warm floor
        for i in range(4):
            for j in range(3):x=X[3]+.62+i*1.16;z=Z[0]+.65+j*1.30;m.box(x-.52,k,z-.42,x+.52,k+.004,z+.42,(HANJI,('#f3ecda','#eee4cc','#f6f0e0')[(i+j)%3]),.001,.5)
    return pav(lod,2614,X,Z,.42,.60,2.6,.135,lambda s,i:(None if i<3 else DO if i==3 else W_) if s=='F' else (W_ if i<2 else V_) if s=='B' else V_,'gab',.75,1.05,rooms=((X[3],X[5],Z[0],Z[1]),),inner=(('x',X[3],Z[0],Z[1],1),),boards=[(X[0]+.06,Z[0]+.06,X[3]-.05,Z[1]-.06)],steps=(('F',-2.4,3.),),ceil=False,furn=g)
def gjb(lod): # boards leaning toward the sun, damp sheets brushed on them
    m=Mesh(2615,lod);rg=m.rg;L=7.4
    for x in(-L/2,0,L/2):m.tube([[x,-.4,-.62],[x,1.42,-.62]],.045,LOG,n_(m,8,5),seg=1)
    m.tube([[-L/2-.2,1.38,-.56],[L/2+.2,1.38,-.56]],.038,LOG,n_(m,8,5),seg=1)
    for i in range(6):
        x=-L/2+.62+i*1.235;m.push(x,.02,.42+rg.uniform(-.05,.05),rg.normal(0,.03),-.46);m.box(-.55,0,-.02,.55,2.05,.02,(PLANK,rg.choice(['#a58a66','#97805e','#b0966f'])),.008,.8,ax=1)
        for j in range(2):
            if i==4 and j:continue
            y=.10+j*.97;m.box(-.48,y,.02,.48,y+.86,.0235,(HANJI,'#f4eddb' if (i+j)%3 else '#e6dcc2'),.001,.5)
        m.pop()
    m.solid(-L/2-.1,-.75,L/2+.1,.5,-1,1.5);return m
def jgw(lod): # racks with peeled bark hung to dry, black bark in bundles waiting to be scraped
    m=Mesh(2616,lod);rg=m.rg;L=5.6
    for z in(-.5,.9):
        [m.tube([[x,-.4,z],[x+.02,1.72,z]],.045,LOG,n_(m,8,5),seg=1) for x in(-L/2,0,L/2)];m.tube([[-L/2-.25,1.64,z],[L/2+.25,1.64,z]],.034,LOG,n_(m,8,5),seg=1);m.solid(-L/2,z-.12,L/2,z+.12,-1,1.6)
        for x in np.arange(-L/2+.14,L/2-.1,.13 if not lod else .55):
            if abs(x)<.08:continue
            s=rg.choice([1,-1]);a,c=rg.uniform(.75,1.15),rg.uniform(.6,1.1);w=.028 if not lod else .2;f=lambda y,o:[[x-w,y,z+o],[x+w,y,z+o]]
            G=np.array([f(1.66-a,-.07+rg.normal(0,.02)),f(1.2,-.05),f(1.68,0),f(1.2,.05),f(1.66-c,.07+rg.normal(0,.02))]);mt=(MAT,rg.choice(['#e0d3b2','#cfbf99','#b9a67c'] if z<0 else ['#8a7456','#6a5640','#a08a66']));m.grid(G,G[...,:2]/.7,mt);m.grid(G+[0,0,.004],G[...,:2]/.7,mt,flip=True)
    for i in range(7):bun(m,-2.4+.42*(i%5),.0+.26*(i//5),2.0,1.0,('#5e4c38','#6e5a42')[i%2],rg.normal(0,.06))
    for i in range(3):bun(m,1.4+.45*i,0,1.9,1.0,'#cbbb94',.1)
    m.solid(-2.7,1.5,-.4,2.5,-1,.6);return m
def mok(lod): # steaming pit: mulberry stems stood in bundles under straw mats and earth over hot stones; stripped sticks in a stack
    m=Mesh(2617,lod);rg=m.rg;heap(m,0,0,2.3,1.55,1.05,(EARTH2,'#8d7a5b'),0,.05);[m.box(2.15+.34*(i%3)+rg.uniform(-.03,.03),.0+.22*(i//3),-.62,2.48+.34*(i%3),.21+.22*(i//3),-.2,(GRAN,'#8a7f70'),.05,.4) for i in range(6)];[m.box(2.15+.34*(i%3)+rg.uniform(-.03,.03),.0+.22*(i//3),.2,2.48+.34*(i%3),.21+.22*(i//3),.62,(GRAN,'#857a6b'),.05,.4) for i in range(6)];m.box(2.15,.40,-.66,3.2,.56,.66,(GRAN,'#7a6f61'),.05,.5)
    m.box(2.3,.0,-.2,3.1,.40,.2,(STONE,'#1a1512'),0,.5);None
    if not lod:[m.tube([[3.0,.05,-.1+.1*i],[3.75,.06,-.2+.2*i]],.04,LOGD,6) for i in range(3)]
    for i in range(6):bun(m,-3.4+.02*i,.27*(i//3),-.9+.42*(i%3),1.5,'#b59a70',PI/2+rg.normal(0,.03),.19)
    for i in range(4):bun(m,-.9+.5*i,0,2.25,1.5,'#7a6248',PI/2+.1*i,.18) if i<2 else None
    m.solid(-1.7,-1.1,1.7,1.1,-1,.9);m.solid(2.1,-.7,3.2,.7,-1,.7);m.solid(-4.2,-1.2,-2.6,.3,-1,.7);return m
def swb(lod): # washing place at the edge of the water: white fibre spread to bleach on the rock, baskets set in the stream, a beam to rinse from
    m=Mesh(2618,lod);rg=m.rg
    for x,z,a,h,c,t,s in((0,0,3.6,1.6,1.9,.0,181),(-3.6,.7,2.2,1.5,1.5,-.16,182),(3.4,.8,2.3,1.4,1.4,-.22,183)):rock(m,rg,x,t-h*.7,z,a,h*1.3,c,RK,s,.05,n_(m,28,10),flat=t-.05);m.floor(x-a*.74,z-c*.72,x+a*.74,z+c*.72,t)
    for x,z,a,w,d in((-1.5,-.4,.2,1.0,.6),(0,-.5,-.1,1.1,.6),(1.5,-.3,.15,.9,.6),(-.7,.5,0,.9,.5)):
        m.push(x,.0,z,a);X,Z=np.meshgrid(np.linspace(-w/2,w/2,n_(m,15,4)),np.linspace(-d/2,d/2,n_(m,9,3)),indexing='ij');m.grid(np.stack([X+.03*np.sin(Z*9),.03+.022*np.sin(X*17+Z*5)*np.sin(Z*13),Z+.03*np.sin(X*8)],-1),np.stack([X,Z],-1)/.5,(MAT,'#ece3cb'),flip=True);m.pop()
    Go.basket(m,2.9,-.2,.40,.26,-.16,PULP);Go.basket(m,-3.5,.5,.42,.28,-.10,PULP);Go.basket(m,1.0,1.75,.42,.30,-.42,PULP);Go.basket(m,-1.3,1.85,.42,.30,-.42,(MAT,'#d6c8a4'));tub(m,3.9,.9,-.2,.34,.36,W8);return m
# ---- the white Buddha
def okb(lod): # the seated Bodhisattva cut in the face of a boulder beside the water, white from top to bottom, hair black, a tall crown. A table for lamps and rice before it
    m=Mesh(2619,lod);rg=m.rg;rock(m,rg,0,-1.4,-2.6,4.6,9.0,3.4,RK2,191,.06,n_(m,46,14),face=-.05);[rock(m,rg,x,-1.2,z,a,h,c,k,s,.11,n_(m,24,8)) for x,z,a,h,c,k,s in((-4.9,-2.2,2.4,5.2,2.3,RK,192),(4.8,-2.5,2.3,4.4,2.2,RK,193),(-3.6,.7,1.1,1.7,.9,RK2,194),(4.0,.8,1.2,1.9,.9,RK2,195))]
    nu,nv=(121,161) if not lod else (31,41);U,V=np.meshgrid(np.linspace(-2.45,2.45,nu),np.linspace(0,5.15,nv),indexing='ij')
    e=lambda cx,cy,a,c,d:d*np.sqrt(np.clip(1-((U-cx)/a)**2-((V-cy)/c)**2,0,1)) # half a flattened ball
    def caps(x0,y0,x1,y1,r,d):t=np.clip(((U-x0)*(x1-x0)+(V-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1);return d*np.sqrt(np.clip(1-((U-x0-t*(x1-x0))**2+(V-y0-t*(y1-y0))**2)/r**2,0,1))
    body=np.maximum.reduce([e(0,2.15,1.05,1.35,.42),caps(-.95,2.75,.95,2.75,.42,.34),e(0,.72,2.1,.66,.55),caps(-1.9,.55,.5,.42,.42,.62),caps(1.9,.55,-.5,.42,.42,.62)]);arms=np.maximum.reduce([caps(-1.12,2.65,-1.25,1.55,.27,.50),caps(1.12,2.65,1.25,1.5,.27,.50),caps(-1.25,1.55,-.45,2.05,.22,.62),caps(1.25,1.5,1.35,.85,.20,.66)]);hand=np.maximum.reduce([caps(-.45,2.05,-.38,2.45,.16,.66)]+[caps(-.50+.075*i,2.4,-.52+.085*i,2.78-.04*abs(i-1.5),.040,.60) for i in range(4)]+[caps(1.35,.85,1.42,.55,.15,.72)])
    neck=caps(0,2.9,0,3.35,.24,.34);head=e(0,3.70,.53,.66,.58);tc=np.clip((V-4.02)/.95,0,1);crown=(V>4.02)*(np.abs(U)<.50+.13*tc**1.5)*(V<4.90+.11*np.cos(U*10)+.05*np.abs(U))*(.46-.16*(U/.6)**2+.05*tc+.035*np.sin(U*12)*np.sin(V*11)*(V>4.25))
    face=e(0,3.66,.075,.17,.10)+caps(-.10,3.37,.10,3.37,.045,.03)+caps(-.29,3.79,-.10,3.77,.05,.025)+caps(.10,3.77,.29,3.79,.05,.025);ears=caps(-.52,3.85,-.50,3.45,.09,.38)+caps(.52,3.85,.50,3.45,.09,.38)
    fold=.028*np.sin((V*7.5+np.abs(U)*3.2))*((body>.05)&(V<2.7)&(arms<.05))+.020*np.sin((V-np.abs(U)*.45)*16)*((V<1.25)&(body>.05));edge=np.clip(np.minimum(2.42-np.abs(U),V-.02)/.10,0,1);D=edge*np.maximum.reduce([body+fold,arms,hand,neck,np.where(head>.02,head+face,0),crown,ears])
    if not lod:
        for _ in range(2):D[1:-1,1:-1]=.5*D[1:-1,1:-1]+.125*(D[2:,1:-1]+D[:-2,1:-1]+D[1:-1,2:]+D[1:-1,:-2])
    G=np.stack([U,V+.55,np.where(D>.015,-.05+D*.86,-1.4)],-1);k0=len(m.p);m.grid(G,np.stack([U,V],-1)/1.3,(LIME,'#efeae0'))
    c=np.array(m.c[-1]);P=np.asarray(m.p[-1]);u,v,z=P[:,0],P[:,1]-.55,P[:,2];put=lambda q,h:c.__setitem__((q,slice(0,3)),np.array(lin(h))*c[q][:,:3]/np.maximum(np.array(lin('#efeae0')),1e-3))
    put((np.abs(u)<.58)&(v>3.98)&(v<4.10)&(z>0),'#2a2622');put((v>4.10)&(v<4.20)&(z>0),'#b99a4a');put((v>4.78)&(v<4.86)&(z>0),'#b99a4a');put((v>4.24)&(v<4.74)&(np.hypot(np.abs(u)%.38-.0,v-4.48)<.10)&(z>0),'#a8503e');put((v>4.24)&(v<4.74)&(np.hypot((np.abs(u)+.19)%.38-.0,v-4.48)<.08)&(z>0),'#55806c');put((np.abs(np.abs(u)-.56)<.07)&(v>2.98)&(v<3.42)&(z>0),'#4a443c');m.c[-1]=c
    if not lod:
        zf=lambda x,y:float(G[np.argmin(np.abs(U[:,0]-x)),np.argmin(np.abs(V[0]-y)),2])+.012
        arc=lambda L,r,c:m.tube([[x,y+.55,zf(x,y)] for x,y in L],r,(CLOTH,c),5,seg=.2)
        for s in(1,-1):arc([(s*q,3.90+.035*math.sin((q-.08)/.26*PI)) for q in np.linspace(.08,.34,7)],.011,'#2e2a26');arc([(s*q,3.755-.012*math.sin((q-.10)/.20*PI)) for q in np.linspace(.10,.30,6)],.009,'#26231f')
        arc([(q,3.375-.02*math.cos(q*16)) for q in np.linspace(-.11,.11,7)],.014,'#a04a3c');arc([(0,3.98),(0,3.95)],.028,'#b8863a');[arc([(x,2.95-.16*math.cos(x*1.7)+.0*j-.07*j) for x in np.linspace(-.42,.42,11)],.013,'#b99a4a') for j in(0,1)]
    m.box(-2.75,-.3,-.9,2.75,.66,.34,RK2,.10,.6);table(m,0,1.35,.0,1.5,.55,.62,'#5a3a26');[Na.candle(m,s*.55,1.35,.62,.34) for s in(1,-1)];m.push(0,.62,1.35);cens(m,.22);m.pop();m.box(-1.6,-.5,.75,1.6,.04,2.5,(GRAN,'#b9ae9e'),.05,.6);m.floor(-1.6,.75,1.6,2.5,.04)
    m.solid(-6.8,-5.5,6.8,-.1,-2,7);m.solid(-.75,1.05,.75,1.65,-1,.8);m.solid(-4.5,.1,-2.8,1.4,-1,.8);m.solid(3.1,.1,5,1.5,-1,.9);return m
KIND=dict(sgj=segeom,yyd=yyd,chl=chl,dnp=dnp,skd=skd,dgj=dgj,sjp=sjp,jtg=jtg,bsk=bsk,bts=bts,dch=dch,jst=jst,gjb=gjb,jgw=jgw,mok=mok,swb=swb,okb=okb,bdc=lambda l:Db.nb3(l,'s:摠戎廳'),bdj=Jc.nam_('s:造紙署'),bdp=Jc.nam_('s:平倉'),
 rka=lambda l:boul(l,2604,((0,0,2.4,1.9,1.7,1),(2.9,.8,1.2,1.3,1.0,0),(-2.6,1.0,1.5,1.0,1.2,1),(.6,2.2,1.1,.8,.8,0),(-1.2,-1.9,.9,1.1,.8,0),(3.4,-1.0,.7,.8,.6,0))),rkb=lambda l:boul(l,2605,((0,0,1.5,2.2,1.3,0),(-2.2,.5,2.1,1.2,1.3,1),(1.9,1.2,1.0,1.0,.9,0),(-.3,1.9,1.3,.8,.9,1),(2.2,-1.2,1.2,1.5,1.0,0))))
RAW={'bdc','bdj','bdp','yyd','chl','dnp','skd','dgj','gjb','jgw','mok','swb','okb','rka','rkb'};DULL={'sgj','sjp'};SHR=set();KEEP=Oe.KEEP+('herbb','shoe','jroll','brush')
def build(kind='sgj',lod=0): # paint and wear as in dongbu.py; fresh wood toned as in gang.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH # pictures of the street goods: here the shared ones of mats and cloth
        for c in m.c if kind not in RAW else ():c=np.asarray(c);k=c[:,3]==FINE;c[k,:3]*=(.95,1.12,1.3) if kind in('jtg','bsk','bts','dch','jst') else (.95,1.32,1.85)
        if kind in('jtg','bsk','bts','dch','jst'):
            for c in m.c+[q[1][3] for q in m.inst]:k=np.asarray(c)[:,3]==PLANK;c[k,:3]*=(1.0,1.10,1.22)
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
