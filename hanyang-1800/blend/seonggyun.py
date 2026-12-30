# Seonggyungwan, the national academy: shrine of Confucius, lecture hall, dormitories and offices, as in early summer 1800. build(kind, lod). Front of every model is +z.
from jongmyo import *
import jongmyo as Jo,yukjo as Yu
from yukjo import files,frack,sacks
import huwon as _hu
_gb=_hu.gable
def gable_(m,w,d,yax,ov,ends,ends_=(1,1),**k): # the same roof, with the inner face of both gables laid out finely so that it takes the light of the open room below
    r=_gb(m,w,d,yax,ov,ends,ends_,**k)
    if not m.lod and not k.get('plain'):
        for sg in(1,-1):
            X=sg*(w/2-.12);z=np.linspace(-d/2+.12,d/2-.12,13);t=np.maximum(r.S(np.full(13,X),z,np.abs(z)/r.B)[:,1]-.34,yax+.03);v=np.linspace(0,1,6)[:,None];Y=(yax+.0)*(1-v)+t*v;P=np.stack([np.full(Y.shape,X),Y,np.tile(z,(6,1))],-1);m.grid(P,np.stack([P[...,2],P[...,1]],-1)/1.6,(LIME,"#e6dcc4"),flip=sg>0)
    return r
_hu.gable=gable_
FL_=lambda s,i:V_
def rowx(m,X,Y,z,f,r,**k): # wall set back behind an open veranda: f(i) gives the style of each bay
    for i in range(len(X)-1):
        q=f(i)
        if q:fill(m,(X[i]+r*.8,X[i+1]-r*.8),Y,rg=m.rg,z=z,**{'tr':.40,**q})
# ---- tablets of the sages
def chairs(m,P,y): # small seat with a tablet in its open case, table before it. P: (x, z, yaw)
    def c(q):
        k=(FINE,LACR);d=(FINE,LACB);q.box(-.30,.50,-.26,.30,.55,.22,k,.008);[q.box(a-.025,0,b-.025,a+.025,1.22 if b<0 else .52,b+.025,k,.005) for a in(-.27,.27) for b in(-.23,.19)];q.box(-.30,1.18,-.255,.30,1.25,-.205,k,.008);q.box(-.24,.72,-.245,.24,1.18,-.225,k,.004);[q.box(a-.02,.74,-.23,a+.02,.78,.20,k,.004) for a in(-.27,.27)]
        q.box(-.14,.55,-.12,.14,.60,.10,d,.006);q.box(-.055,.60,-.03,.055,1.0,.002,(FINE,'#c9ae84'),.012)
        q.box(-.42,.76,.42,.42,.81,.96,d,.008);[q.box(a-.028,0,b-.028,a+.028,.76,b+.028,d,.005) for a in(-.37,.37) for b in(.47,.91)];q.box(-.38,.66,.46,.38,.76,.92,d,.005)
        for a,b in((-.24,.56),(0,.56),(.24,.56)):q.lathe([(0,.89),(.055,.89),(.075,.93),(.068,.86),(.020,.845),(.05,.81)],(BRONZE,'#a08c58'),12,a,0,b)
        for a in(-.13,.13):q.lathe([(0,.86),(.03,.86),(.042,.90),(.02,.84),(.03,.81)],(BRONZE,'#a08c58'),10,a,0,.80)
    P=np.array(P,float);m.scatter(proto(c,'sage'),np.array([rotm(a) for a in P[:,2]]),np.c_[P[:,0],np.full(len(P),y),P[:,1]],tint=.05)
    for x,z,a in P:q=abs(math.sin(a))>.5;dx,dz=(math.sin(a)*.35,0) if q else(0,math.cos(a)*.35);u,v=(.65,.43) if q else(.43,.65);m.solid(x+dx-u,z+dz-v,x+dx+u,z+dz+v,y-1,y+1.2)
def master(m,z,y): # seat of Confucius: a canopied lacquer case on a stone base
    k=(FINE,LACR);d=(FINE,LACB);g=(FINE,'#c8a24e');m.push(0,y,z);m.box(-1.35,0,-1.0,1.35,.42,.75,(GRAN,'#ddd4c8'),.03,.7);m.box(-1.40,.36,-1.05,1.40,.44,.80,(GRAN,GR),.02,.7);m.box(-1.02,.44,-.80,1.02,.62,.50,d,.012,.6)
    for a in(-.92,.92):
        for b in(-.70,.40):m.box(a-.05,.62,b-.05,a+.05,2.75,b+.05,k,.008,.6)
    m.box(-.97,.62,-.76,.97,2.7,-.72,k,.006,.6);m.box(-1.10,2.70,-.88,1.10,2.84,.58,d,.014,.7);m.box(-1.0,2.84,-.78,1.0,2.94,.48,g,.012,.7);m.box(-.97,2.42,.36,.97,2.70,.42,k,.006,.6)
    m.box(-.40,.62,-.60,.40,1.06,.10,k,.012);m.box(-.42,1.06,-.62,.42,1.95,-.55,k,.012);[m.box(s*.42-.03,1.06,-.58,s*.42+.03,1.36,.08,k,.008) for s in(1,-1)];m.box(-.17,1.06,-.42,.17,1.16,-.10,d,.01);m.box(-.09,1.16,-.30,.09,1.86,-.24,(FINE,'#c9ae84'),.016)
    for s in(1,-1):t=np.linspace(0,1,9);G=np.stack([np.stack([s*(.90-.20*t),np.full(9,q),.43+.03*np.sin(t*19)],-1) for q in(.66,1.5,2.42)]);[m.grid(G,np.stack([np.tile(t[None]*.5,(3,1)),np.tile(np.array([0,.9,1.8])[:,None],(1,9))],-1),(CLOTH,'#7a2434'),flip=f) for f in(0,1)]
    m.solid(-1.4,-1.05,1.4,.8,-1,2.9);m.pop();table(m,0,z+1.75,y,2.4,.95,.90,LACB);vessels(m,-1.1,1.1,z+1.33,z+2.17,y+.90);table(m,0,z+3.0,y,.8,.5,.55,LACR);m.push(0,y+.55,z+3.0);cens(m,.34);m.pop()
    for s in(1,-1):Na.candle(m,s*1.55,z+1.75,y,1.35)
def dsj(lod): # Daeseongjeon: five bays by four, the front one open; hip-and-gable roof on bracket sets
    m=Mesh(800,lod);rg=m.rg;w,d=20.0,12.8;X=bay(5,w,1.18);Z=np.array([-6.4,-3.2,0,3.2,6.4]);b=1.25;hc=4.15;r=.27;T=(-12.7,12.7,-8.8,17.0,1.05);P3=(-10.85,10.85,-7.3,7.5,.20)
    tier(m,*T,0,rg);tier(m,*P3,1.05,rg,cap=.2);slabs(m,T[0]+.42,T[2]+.42,T[1]-.42,T[3]-.42,1.05,rg,1.,holes=((P3[0]-.02,P3[2]-.02,P3[1]+.02,P3[3]+.02),));slabs(m,P3[0]+.3,P3[2]+.3,P3[1]-.3,P3[3]-.3,b,rg,.7,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for s in(1,-1):
        m.push(s*6.4,0,T[3]);stairs(m,2.3,1.05,0,rg);m.pop()
        for z in(12.3,):m.push(s*T[1],0,z,s*PI/2);stairs(m,1.9,1.05,0,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    ftile(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b);m.floor(-w/2,-d/2,w/2,d/2,b);m.floor(P3[0],P3[2],P3[1],P3[3],b)
    def st(sd,i):
        if sd=='F':return None
        k=i if sd=='R' else 3-i
        return dict(style='wall') if sd=='B' or k>0 else None
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=dapo(m,S,yc,2);roof(m,w,d,.6,yax,ov=1.75,hr=3.9,figs=5,lift=.70,cin=.4,slope=.66,big=1.1);ya=yc+.35+3*TI+.05;zf=3.2
    f=lambda i:dict(style='plank',open_=1) if i in(0,2,4) else dict(style='bars',low=.95)
    rowx(m,X,(b,yc-.42),zf,f,r,tr=.55) if 0 else rowx(m,X,(b,yc-.42),zf,f,r)
    for i in range(5):artbox(m,X[i]+r*.8,yc-.42,zf-.12,X[i+1]-r*.8,yc,zf+.12,'beam');m.box(X[i]+r*.8,yc,zf-.05,X[i+1]-r*.8,ya-.1,zf+.05,(LIME,'#efe8d6'),.003,.9) if not lod else m.quad([X[i],yc,zf],[X[i+1],yc,zf],[X[i+1],ya,zf],[X[i],ya,zf],(LIME,'#d8d0be'),seg=4)
    for i,x in enumerate(X):column(m,x,zf,b,yc+.1 if i in(0,5) else ya,.27 if i in(0,5) else .31,head=1);m.solid(x-.3,zf-.3,x+.3,zf+.3,b-1,b+4)
    if lod:return m
    for x in X[1:-1]:column(m,x,-3.2,b,ya,.31,head=1);m.solid(x-.3,-3.5,x+.3,-2.9,b-1,b+4);beamz(m,zf+.3,d/2-.25,yc-.2,x,.46,.30);beamz(m,-d/2+.25,-3.5,yc-.2,x,.46,.30);beamz(m,-2.9,zf-.3,yc+.1,x,.62,.40)
    for i in(1,2,3):beamx(m,X[i]+.3,X[i+1]-.3,yc+.1,-3.2,.46,.30)
    coffers(m,-w/2+.9,-d/2+.9,w/2-.9,zf-.2,ya-.15,.66);coffers(m,-w/2+.9,zf+.15,w/2-.9,d/2-.6,yc+.62,.62)
    y=b+.012;master(m,-4.7,y);chairs(m,[(s*4.3,z,-s*PI/2) for s in(1,-1) for z in(-3.9,-1.5)],y);chairs(m,[(s*9.1,-5.4+i*1.12,-s*PI/2) for s in(1,-1) for i in range(8)],y)
    for s in(1,-1):Na.candle(m,s*3.0,.4,y,1.3);[m.box(s*2.1-.6,y,1.2+k*1.1,s*2.1+.6,y+.016,2.15+k*1.0,(MAT,'#c9b478'),.003,.6) for k in(0,)]
    m.box(-.9,y,-.1,.9,y+.016,1.3,(MAT,'#c9b478'),.003,.6);board_(m,'s:大成殿',.92,yc+.72,d/2+.9+.40,.26);return m
def mru(lod): # side hall for the lesser sages and scholars: eleven bays, the front half-bay open
    X=np.linspace(-17.05,17.05,12);Z=[-2.5,1.2,2.5];r=.17
    def g(m,X,Z,b):
        for i in range(11):tablets(m,X[i]+.12,X[i+1]-.12,Z[0]+.75,b,5,m.rg)
        for i in(1,5,9):x=(X[i]+X[i+1])/2;table(m,x,Z[0]+1.75,b,.62,.42,.52,LACR);m.push(x,b+.52,Z[0]+1.75);cens(m,.26);m.pop()
    m=pav(lod,801,X,Z,.45,.47,2.75,r,lambda s,i:None if s=='F' or (s in'RL' and i==(0 if s=='R' else 1)) else V_,'gab',.85,1.25,boards=[],steps=(('F',0,2.4),('F',X[1]+1.55,2.0),('F',X[9]+1.55,2.0)),ceil=False,cl=[(x,1.2) for x in X[1:-1]],furn=g)
    rowx(m,X,(.47,2.86),1.2,lambda i:PO if i in(1,5,9) else PL if i in(3,7) else BA,r)
    if not lod:[m.box(X[i]+r*.8,2.86,1.10,X[i+1]-r*.8,3.22,1.30,(PAINT,REDD),.01,.8,ax=0) for i in range(11)]
    return m
# ---- Myeongnyundang: high open hall between two lower wings
def words(m,x,y,z,a,key,h): # writing board on a wall
    u=AR[key];w=h*(u[2]-u[0])*2048/((u[3]-u[1])*1036);m.push(x,y,z,a,.10);m.box(-w/2-.06,-h/2-.06,-.05,w/2+.06,h/2+.06,-.006,(PAINT,'#5a2418'),.01);art(m,[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0],key,seg=9);m.pop()
def readers(m,P,y,c='#d8c890'): # mats with a low reading table and an open book
    for i,(x,z,a) in enumerate(P):m.push(x,y,z,a);m.box(-.45,0,-.33,.45,.014,.33,(MAT,c),.003,.6,ax=0);m.pop();sdesk(m,x+.62*math.sin(a),z+.62*math.cos(a),y,a+PI)
def mrd(lod):
    m=Mesh(802,lod);rg=m.rg;t=.62;b=1.32;T=(-16.4,16.4,-6.4,8.4,t);tier(m,*T,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.95)
    for x,s in((0,3.4),(-10.7,1.8),(10.7,1.8)):m.push(x,0,T[3]);stairs(m,s,t,0,rg);m.pop()
    m.push(0,0,T[2],PI);stairs(m,2.4,t,0,rg);m.pop()
    for x,z,s in((0,4.62,3.0),(-10.7,3.5,1.5),(10.7,3.5,1.5)):m.box(x-s/2,t-.05,z-.18,x+s/2,t+.35,z+.38,(GRAN,'#dcd4c8'),.03,.6);m.floor(x-s/2,z-.5,x+s/2,z+.38,t+.35)
    X=bay(3,13.2,1.08)
    def f(s,i):return ('lift' if s=='F' else PO if i==1 else PL) if s in'FB' else V_
    def g(m,X,Z,b):
        y=b+.006;Na.pscreen(m,0,Z[0]+1.1,y,['mun%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,Z[0]+1.9,y,0,'#3a4a5a','#8a7a54',1.5,.8);sdesk(m,0,Z[0]+2.65,y,PI)
        readers(m,[(s*(1.5+k*1.5),z,PI) for s in(1,-1) for k in(0,1,2) for z in(.6,2.3) if not(k==2 and z>2 and s>0)],y);[Hs.lampstand(m,x,-.45,y) for x in(-1.0,1.0)];words(m,X[0]+.17,b+2.25,-.3,PI/2,'t:rule',1.75);board_(m,'s:明倫堂',.60,b+3.32,Z[0]+.42,.18);frack(m,X[3]-.45,-1.2,y,2.2,1.7,4,-PI/2) if 0 else bookrack(m,X[3]-.42,-1.2,y,-PI/2,2.0,1.6)
    pav(lod,802,X,[-4.3,-1.45,1.45,4.3],t,b,3.75,.20,f,'gab',ov=1.6,sign='s:明倫堂',sh=.80,signoff=.62,boards=[(X[0]+.1,-4.2,X[3]-.1,4.2)],ceil=False,ground=False,furn=g,m=m)
    for s in(1,-1):
        k0,i0=len(m.p),len(m.inst);m.push(s*10.7,0,0);x=bay(3,8.2,1.05)
        def h(q,X,Z,b,s=s):k=b+.013;c=s*1.2;seat_=Na.seat(q,c,Z[0]+1.0,k,0,'#355a48','#c8a04a',1.3,.75);sdesk(q,c,Z[0]+1.8,k,PI);bookrack(q,-s*2.6,Z[0]+.36,k,0,1.6,1.5);mats(q,[(c,.7)],k);Hs.lampstand(q,c+.95,Z[0]+1.5,k)
        W=lambda sd,i:(DO if i==1 else W_) if sd=='F' else (W_ if i==1 else V_) if sd=='B' else (V_ if (sd=='L')==(s>0) else W_)
        pav(lod,803 if s>0 else 804,x,[-2.9,0,2.9],t,b,2.72,.16,W,'hip',ov=1.25,hr=2.5,figs=3,big=.75,lift=.34,rooms=((x[0],x[3],-2.9,2.9),),boards=[],ground=False,ceil=False,furn=h,m=m);m.pop();clip(m,k0,i0,(lambda x,z:x>6.72) if s>0 else (lambda x,z:x<-6.72))
    return m
clip=Hu.clip
# ---- dormitories. Front is the outer side with the veranda, back the side toward the court
XD=np.linspace(-22.95,22.95,19)
def dor(lod):
    X=XD;Z=[-2.15,.95,2.15];r=.14;b=.86
    def f(s,i):
        if s=='F' or(s in'RL' and i==(0 if s=='R' else 1)):return None
        return W_ if s=='B' and i%2 else V_
    def g(m,X,Z,b):
        k=b+.013
        for j,i in((0,0),(1,4),(2,10),(3,16)):
            c=(X[i]+X[i+2])/2;mats(m,[(c-1.4,-.2),(c+.1,.2),(c+1.3,-.3)],k);sdesk(m,c-.6,-1.1,k);sdesk(m,c+1.2,-1.2,k);Hs.quilt(m,X[i]+.7,k,-1.6,0,['#7a8aa0','#c8b890','#8a5a50'],w=.8);Hs.lampstand(m,c+.3,-1.5,k);bookrack(m,X[i+2]-.42,-.4,k,-PI/2,1.4,1.3)
        for i in(6,8,12,14):Hs.quilt(m,X[i]+.8,k,-1.5,0,['#7a8aa0','#c8b890'],w=.8)
    m=pav(lod,805,X,Z,.42,b,2.42,r,f,'gab',.75,1.1,rooms=tuple((X[i],X[i+2],-2.15,.95) for i in range(0,18,2)),boards=[(X[0]+.08,1.04,X[-1]-.08,2.10)],ceil=False,cl=[(x,.95) for x in X[1:-1]],steps=tuple(('F',X[i]+1.28,1.5) for i in range(0,18,2)),
     inner=tuple(('z',.95,X[i],X[i+1],int(i in(0,4,10,16))) for i in range(0,18,2)) if not lod else (),furn=g)
    rowx(m,X,(b,b+2.06),.95,lambda i:(V_ if i%2 else (None if not lod else D_)),r)
    if not lod:[m.box(X[i]+r*.8,b+2.06,.87,X[i+1]-r*.8,b+2.44,1.03,(PAINT,REDD),.01,.8,ax=0) for i in range(18)];[Yu_shoes(m,X[i]+1.3+q*.34,.42+.44*.5+.0,2.62) for i,n in((0,3),(4,2),(10,3),(16,2)) for q in range(n)]
    return m
def Yu_shoes(m,x,y,z): # pair of straw shoes left on the stepping stone
    def s(q):
        for k in(-.05,.05):q.box(k-.038,0,-.12,k+.038,.018,.12,(MAT,'#c0a468'),.008,.3);t=np.linspace(0,PI,7);q.tube(np.c_[k+np.cos(t)*.036,.012+np.sin(t)*.045,np.full(7,.045)],.012,(MAT,'#b09258'),5,cap=False);q.tube([[k-.03,.012,-.10],[k-.03,.05,-.06],[k-.03,.03,.04]],.006,(MAT,'#b09258'),4);q.tube([[k+.03,.012,-.10],[k+.03,.05,-.06],[k+.03,.03,.04]],.006,(MAT,'#b09258'),4)
    m.scatter(proto(s,'sinpair'),np.array([rotm(m.rg.normal(PI,.12))]),np.array([[x,y+.03,z]]),tint=.1)
# ---- dining hall and its kitchen
def rowsoban(m,P,y): # low tables with rice, soup and side dishes
    def t(q):
        k=(FINE,'#7a3a22');q.box(-.25,.24,-.19,.25,.265,.19,k,.008);[q.box(a-.018,0,b-.018,a+.018,.24,b+.018,k,.004) for a in(-.20,.20) for b in(-.14,.14)];[q.box(-.20,.05,b-.01,.20,.075,b+.01,k,.003,ax=0) for b in(-.14,.14)]
        for a,b,rr,c,fc in((-.13,.08,.062,'#c9b27a','#f2ecdc'),(.05,.09,.062,'#c9b27a','#7a6238'),(-.12,-.09,.045,'#e8e6de','#5a7a3a'),(.02,-.09,.045,'#e8e6de','#a04a30'),(.15,-.05,.040,'#e8e6de','#6a4a2a')):q.lathe([(0,.315),(rr*.86,.312)],(HANJI,fc),12,a,0,b);q.lathe([(rr*.88,.31),(rr,.325),(rr*.8,.285),(rr*.45,.268)],(BRONZE if c[1]=='c' else GLAZE,c),14,a,0,b)
        q.box(.16,.268,.06,.17,.274,.17,(BRONZE,'#c9b27a'),.001);q.box(.19,.268,.06,.195,.273,.17,(BRONZE,'#c9b27a'),.001);q.box(.20,.268,.06,.205,.273,.17,(BRONZE,'#c9b27a'),.001)
    P=np.array(P,float);m.scatter(proto(t,'mealtable'),np.array([rotm(a) for a in P[:,2]]),np.c_[P[:,0],np.full(len(P),y),P[:,1]],tint=.08)
def din(lod): # where three hundred meals were signed for morning and evening
    X=np.linspace(-12.6,12.6,9)
    def f(s,i):return ('lift' if i in(2,3,4,5) else DO if i in(1,6) else W_) if s=='F' else (W_ if i%2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;rowsoban(m,[(-10.6+i*1.02,z,a) for i in range(20) for z,a in((-1.35,0),(1.05,PI))],y);mats(m,[(-10.6+i*1.02,z) for i in range(20) for z in(-2.0,1.75)],y,w=.7,d=.6);sdesk(m,11.4,.9,y,-PI/2);files(m,10.6,11.6,Z[0]+.4,y,h=.3);[Hs.lampstand(m,x,-.15,y) for x in(-8.05,-2.95,3.17,8.27)]
    return pav(lod,806,X,[-2.8,0,2.8],.45,.86,2.75,.16,f,'gab',.9,1.25,boards=None,steps=(('F',0,2.4),('F',X[1]+1.5,1.6),('F',X[6]+1.5,1.6)),ceil=False,furn=g)
def kit(lod): # kitchen: three hearths, jars, chopping block
    X=np.linspace(-6.4,6.4,6);f=lambda s,i:(PO if i in(1,2,3) else BA) if s=='F' else (BA if i%2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        for x in(-4.2,0,4.0):stove(m,x,Z[0]+1.05,b,m.rg)
        table(m,-3.6,.9,b,2.2,.8,.78,'#7a5236');table(m,3.4,.9,b,2.2,.8,.78,'#7a5236');[Na.jar_(m,-5.9,-1.2+i*.62,.62,b) for i in range(5)];[m.lathe([(0,.9),(.10,.9),(.13,.95),(.12,.86),(.05,.84)],(GLAZE,'#e6e4da'),14,2.6+i*.32,b-.06,.9) for i in range(5)];m.push(5.6,b,.4);m.lathe([(0,.5),(.30,.5),(.33,.46),(.34,0)],(PLANK,'#a08058'),16);m.solid(-.34,-.34,.34,.34,-.3,.5);m.pop();rowsoban(m,[(-4.4,.9,0),(-2.9,.9,.1)],b+.78)
        Hs.firewood(m,5.2,Z[0]+.7,1.6,1.1) if 0 else None
    return pav(lod,807,X,[-2.8,0,2.8],.28,.30,2.85,.16,f,'gab',.8,1.2,boards=[],steps=(('F',0,5.),),ceil=False,furn=g)
def wood(lod): # firewood stacked under a thatch of its own, split logs along a wall
    m=Mesh(808,lod);rg=m.rg;L=5.2
    if lod:m.box(-L/2,-.1,-.42,L/2,1.35,.42,(PLANK,'#9a7a54'),.02,.6,ax=0)
    else:
        def lg(q):q.box(-.075,-.06,-.40,.075,.06,.40,(PLANK,'#ffffff'),.02,.5,ax=2)
        O=[];M=[];C=[]
        for j in range(11):
            for i in range(int(L/.155)):
                if rg.random()<(.10 if j>8 else .01):continue
                O.append((-L/2+.08+i*.155+rg.normal(0,.012),.06+j*.118,rg.normal(0,.03)));a=rg.uniform(-.5,.5);c,s=math.cos(a),math.sin(a);M.append(np.array([[c,-s,0],[s,c,0],[0,0,1.]])*rg.uniform(.85,1.08));C.append(lin(['#b0895c','#9a7148','#c4a070','#7a5a3e'][int(rg.integers(4))]))
        m.scatter(proto(lg,'splitlog'),np.array(M),np.array(O),tint=.12,cols=C);[m.tube([[s*(L/2+.06),-.3,q],[s*(L/2+.08),1.45,q]],.045,(PLANK,'#7a5c3e'),7) for s in(1,-1) for q in(-.25,.25)]
    m.solid(-L/2-.1,-.45,L/2+.1,.45,-.5,1.4);return m
# ---- library, archery room, offices
def jgg(lod): # Jongyeonggak, the academy's library
    X=bay(5,11.5,1.05);f=lambda s,i:(PO if i==2 else W_) if s=='F' else (BA if i%2 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        y=b+.006;[bookrack(m,x,Z[0]+.45,y,0,1.9,1.9,5) for x in(-4.5,-2.3,2.3,4.5)];[bookrack(m,x,.0,y,PI/2,2.0,1.9,5) for x in(-3.4,3.4)];f_=Hu.chest;[f_(m,s*5.0,1.4,y,-s*PI/2,'#5a3018') for s in(1,-1)];sdesk(m,0,-.5,y,0);mats(m,[(0,-1.3)],y)
    return pav(lod,809,X,[-3.0,0,3.0],.62,1.15,2.85,.17,f,'gab',.95,1.35,sign='s:尊經閣',sh=.55,steps=(('F',0,2.2),),ceil=False,furn=g)
def bow(m,x,y,z,a=0): # horn bow at rest
    t=np.linspace(-1,1,15);m.push(x,y,z,a);m.tube(np.c_[.16*(1-t*t)-.10*np.abs(t)**5+.0,t*.58,0*t],.012,(FINE,'#3a2418'),6);m.tube([[-.10,-.58,0],[-.10,.58,0]],.003,(CLOTH,'#e8dcc0'),4,cap=False);m.pop()
def yig(lod): # Yugilgak (1743): room for the bows and targets of the great archery rite
    X=bay(3,7.2);f=lambda s,i:(PO if i==1 else BA) if s=='F' else V_
    def g(m,X,Z,b):
        y=b+.006;[bow(m,-2.9+i*.42,y+1.35,Z[0]+.22) for i in range(14)];m.box(-3.2,y+1.30,Z[0]+.12,3.2,y+1.36,Z[0]+.18,(FINE,'#5a3018'),.004,.8,ax=0)
        for s in(1,-1):
            m.push(s*2.6,y,.6,-s*.5);m.box(-.75,.35,-.05,.75,1.85,0,(HANJI,'#e8dcc0'),.01);m.box(-.62,.48,0,.62,1.72,.004,(CLOTH,'#8a2a24' if s>0 else '#2a4a6a'),.002);m.box(-.26,.86,.004,.26,1.38,.010,(HART,'#1c1a18') if 0 else (CLOTH,'#1c1a18'),.002);[m.box(q*.78-.04,0,-.06,q*.78+.04,1.95,.02,(FINE,'#6a3420'),.006) for q in(1,-1)];m.pop()
        for k in(-.5,.5):m.lathe([(0,.02),(.16,.02),(.18,.72),(.20,.74),(.17,0)],(FINE,'#5a2418'),14,k,y,-1.6);[m.tube([[k+.05*math.cos(i),y+.05,-1.6+.05*math.sin(i)],[k+.12*math.cos(i),y+1.05,-1.6+.12*math.sin(i)]],.005,(FINE,'#c8b080'),4) for i in range(9)]
        table(m,0,-.35,y,1.4,.5,.6,LACR)
    return pav(lod,810,X,[-2.4,0,2.4],.45,.90,2.6,.15,f,'gab',.85,1.2,sign='s:六一閣',sh=.42,steps=(('F',0,1.8),),ceil=False,furn=g)
def jrc(lod):m=Yu.nca(lod);board_(m,'s:正錄廳',.46,3.44+.32,2.4+.52,.2);return m # officials of the academy
def hgc(lod): # Hyanggwancheong: officials purified themselves here before the rite
    X=bay(5,13.0,1.1);f=lambda s,i:(None if i==2 else DO if i==1 else W_ if i in(0,4) else D_) if s=='F' else (PL if i==2 else W_ if i%2==0 else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;Na.seat(m,X[1]+1.2,-1.2,k,0,'#5a4a34','#8a7a54',1.4,.8);sdesk(m,X[1]+1.2,-.4,k,PI);mats(m,[(X[0]+1.2,.4),(X[1]+1.2,.8)],k);Hs.lampstand(m,X[0]+.6,-1.2,k);Hs.quilt(m,X[4]+1.2,k,-1.6,0,['#6a7a60','#d8c8a8'],w=.8);mats(m,[(-.6,.2),(.6,.2)],b+.006);table(m,0,Z[0]+.7,b,1.4,.5,.6,LACR);m.push(0,b+.6,Z[0]+.7);cens(m,.28);m.pop()
    return pav(lod,811,X,[-2.6,2.6],.52,.92,2.65,.16,f,'gab',.95,1.25,rooms=((X[0],X[2],-2.6,2.6),(X[3],X[5],-2.6,2.6)),inner=(('x',X[2],-2.6,2.6,0),('x',X[3],-2.6,2.6,0)),boards=[(X[2]+.06,-2.5,X[3]-.06,2.5)],sign='s:享官廳',sh=.46,steps=(('F',0,2.2),),ceil=False,furn=g)
def bcd(lod): # Bicheondang (1664): the hall in the pines where examinations were held
    X=bay(4,15.4,1.05);Z=[-4.6,-1.5,1.5,4.6]
    def f(s,i):return ('lift' if i in(1,2) else DO) if s=='F' else (D_ if i in(1,2) else W_) if s=='B' else (W_ if i==1 else V_)
    def g(m,X,Z,b):
        y=b+.006;Na.pscreen(m,0,Z[0]+.9,y,['mun%d'%(i%4) for i in range(6)],.46,1.6);Na.seat(m,0,Z[0]+1.7,y,0,'#3a4a5a','#8a7a54',1.5,.8);sdesk(m,0,Z[0]+2.5,y,PI);mats(m,[(x,z) for x in(-3.,-1.5,1.5,3.) for z in(.6,2.4)],y);[m.box(x-.3,y,z+.55,x+.3,y+.006,z+.95,(HANJI,'#f0ead8'),.001) for x in(-3.,-1.5,1.5,3.) for z in(.6,2.4)]
    return pav(lod,812,X,Z,.60,1.02,3.05,.18,f,'hip',1.1,1.5,hr=3.1,figs=3,sign='s:丕闡堂',sh=.62,rooms=((X[0],X[1],Z[0],Z[3]),(X[3],X[4],Z[0],Z[3])),inner=tuple(('x',x,Z[i],Z[i+1],int(i==1)) for x in(X[1],X[3]) for i in range(3)),boards=[(X[1]+.06,Z[0]+.08,X[3]-.06,Z[3]-.08)],steps=(('F',0,2.6),('F',X[0]+1.9,1.6),('F',X[3]+1.9,1.6)),ceil=False,furn=g)
def sid(lod): # small study beside it (Iryangjae, Byeogipjae)
    X=bay(4,9.6);f=lambda s,i:(None if i in(1,2) else DO if i==0 else D_) if s=='F' else (W_ if i in(0,3) else 'rail') if s=='B' else V_
    def g(m,X,Z,b):k=b+.013;mats(m,[(X[0]+1.2,.5)],k);sdesk(m,X[0]+1.2,-.4,k);bookrack(m,X[0]+.5,-1.0,k,PI/2,1.2,1.3);sdesk(m,X[1]+1.6,-.3,b+.006);mats(m,[(X[1]+1.6,.5),(X[2]+1.2,.2)],b+.006)
    return pav(lod,813,X,[-2.0,2.0],.42,.80,2.45,.14,f,'gab',.8,1.1,rooms=((X[0],X[1],-2.,2.),(X[3],X[4],-2.,2.)),inner=(('x',X[1],-2.,2.,0),('x',X[3],-2.,2.,0)),boards=[(X[1]+.06,-1.92,X[3]-.06,1.92)],steps=(('F',0,2.),),ceil=False,furn=g)
def srb(lod): # quarters of the academy's servants
    X=bay(6,14.4,1.);f=lambda s,i:(D_ if i in(0,3,5) else DO if i==1 else PO if i==2 else W_) if s=='F' else (V_ if i%2 else W_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;mats(m,[(X[1]+1.2,.3)],k);Hs.quilt(m,X[0]+.8,k,-1.2,0,['#8a8a80','#c8b890'],w=.8);Hs.lampstand(m,X[1]+.4,-1.0,k);[Na.jar_(m,X[2]+.5+i*.55,Z[0]+.5,.55,b) for i in range(3)]
    return pav(lod,814,X,[-1.9,1.9],.34,.64,2.35,.13,f,'gab',.75,1.0,rooms=((X[0],X[2],-1.9,1.9),(X[3],X[6],-1.9,1.9)),inner=(('x',X[2],-1.9,1.9,0),('x',X[3],-1.9,1.9,0)),boards=[(X[2]+.06,-1.82,X[3]-.06,1.82)],steps=(('F',X[1]+1.2,2.),('F',X[4]+1.2,2.)),ceil=False,furn=g)
def jgi(lod): # store of ritual vessels
    X=np.linspace(-5.4,5.4,5);f=lambda s,i:(PO if i==1 else PL if i==2 else BA) if s=='F' else V_
    def g(m,X,Z,b):
        for x in(-4.1,-1.4,1.4,4.1):table(m,x,Z[0]+.6,b,2.2,.75,.85,'#5a3018')
        for x in(-1.4,1.4):vessels(m,x-1.,x+1.,Z[0]+.25,Z[0]+.95,b+.85)
        table(m,-1.4,.9,b,2.0,.6,.7,'#5a3018');bells(m,3.6,.7,b,-PI/2+1.2) if 0 else None
    return pav(lod,815,X,[-1.9,1.9],.42,.44,2.45,.14,f,'gab',.8,1.1,boards=[],steps=(('F',X[1]+1.35,2.2),),ceil=False,furn=g)
# ---- stones
def turt(m,s=1.): # tortoise bearing a stele
    g=(GRAN,'#cfc6b8');n=13;t=np.linspace(0,PI/2,6);a=np.linspace(0,2*PI,25);G=np.stack([np.stack([np.sin(a)*.86*np.cos(q),np.full(25,.32+.42*math.sin(q)),np.cos(a)*1.15*np.cos(q)],-1) for q in t]);m.grid(G,np.stack([np.tile(a[None],(6,1)),np.tile(t[:,None],(1,25))],-1),g);m.lathe([(0,0)],g,3) if 0 else None
    m.box(-.80,.12,-1.05,.80,.36,1.05,g,.10,.6);[m.box(x-.22,0,z-.26,x+.22,.30,z+.26,g,.08,.5) for x in(-.78,.78) for z in(-.72,.72)];m.tube([[0,.36,1.0],[0,.52,1.35],[0,.80,1.58]],[.27,.25,.24],g,12);m.box(-.23,.72,1.42,.23,1.06,1.92,g,.09,.5);[m.box(x*.15-.04,.93,1.82,x*.15+.04,1.0,1.94,(STONE,'#3a3632'),.02) for x in(-1,1)]
def mpb(lod): # stele of the shrine (1626) on its tortoise, under a tiled roof
    m=pav(lod,816,[-2.1,2.1],[-2.1,2.1],t=.60,b=.62,hc=3.35,r=.17,st=lambda s,i:dict(style='bars',low=.5),out=.85,figs=3,hr=2.0,big=.75,ov=1.25,steps=(('F',0,1.8),),boards=[],ceil=True)
    m.push(0,.62,-.1);turt(m) if not lod else m.box(-.9,0,-1.1,.9,.7,1.2,(GRAN,GR),.1,.6);m.box(-.52,.70,-.17,.52,2.55,.17,(GRAN,'#a8a296'),.02,.7);m.box(-.60,2.55,-.24,.60,3.12,.24,(GRAN,'#c4bcae'),.12,.5)
    if not lod:art(m,[-.40,2.16,.175],[.40,2.16,.175],[.40,2.40,.175],[-.40,2.40,.175],'t:myo',seg=9);[m.box(-.44+i*.063,.86+.0*i,.169,-.425+i*.063,2.08,.1735,(STONE,'#6a645c'),.001) for i in range(15)]
    m.pop();return m
def tpb(lod): # stele of impartiality (1742), the king's own words
    m=pav(lod,817,[-1.25,1.25],[-1.25,1.25],t=.42,b=.44,hc=2.55,r=.13,st=lambda s,i:dict(style='bars',low=.4),out=.65,figs=0,hr=1.45,big=.6,ov=1.05,steps=(('F',0,1.4),),boards=[],ceil=True)
    m.box(-.62,.40,-.40,.62,.78,.40,(GRAN,GR),.04,.5);m.box(-.38,.78,-.12,.38,2.18,.12,(GRAN,'#b4aca0'),.02,.7);m.box(-.52,2.18,-.27,.52,2.34,.27,(GRAN,GR),.04,.5);m.box(-.40,2.34,-.18,.40,2.56,.18,(GRAN,GR),.09,.5)
    if not lod:art(m,[-.345,.82,.124],[.345,.82,.124],[.345,2.14,.124],[-.345,2.14,.124],'t:tang',seg=9)
    return m
def bsg(lod): # Bansugyo: flat stone bridge before the academy, five metres between banks, deck at y=0
    m=Mesh(818,lod);rg=m.rg;W=2.6;L=3.6
    if lod:m.box(-W,-.32,-L,W,0,L,(GRAN,GR),0,3)
    else:
        for i in range(3):
            z0=-L+i*2*L/3
            x=-W
            while x<W-.05:e=min(W,x+rg.uniform(.75,1.15));e=W if W-e<.4 else e;m.box(x+.008,-.30,z0+.008,e-.008,rg.normal(0,.006),z0+2*L/3-.008,(GRAN,lin(GR)*rg.uniform(.86,1.03)),.02,.8);x=e
        for z in(-1.2,1.2):m.box(-W-.12,-.62,z-.24,W+.12,-.30,z+.24,(GRAN,GR),.03,.8,ax=0);[m.box(x-.24,-3.,z-.22,x+.24,-.60,z+.22,(GRAN,'#d8cfc2'),.03,.7,ax=1) for x in(-1.9,0,1.9)]
    for s in(1,-1):m.box(s*W-.13,-.02,-L,s*W+.13,.20,L,(GRAN,GR),.03,.8,ax=2);m.solid(s*W-.13,-L,s*W+.13,L,-1,.25)
    m.floor(-W-.1,-L-.3,W+.1,L+.3,0);return m
def stp(lod): # flight from the school down to the shrine, 1.8 m over 4 m; top edge at z=0
    m=Mesh(819,lod);stairs(m,2.6,1.8,-1.8,m.rg,n=10,run=.36);return m
def wel(lod):return Jo.well(lod)
def drm(lod):m=Mesh(820,0);drum(m,0,0,0,.52,'#8a2a20');return m # struck at dawn to wake the students, and again to wash and to eat
def gks(lod): # low stone kerb round an old ginkgo
    m=Mesh(821,lod);n=14;R=2.3;[m.box(*(0,)*3,.01,.01,.01,(GRAN,GR)) for _ in()]
    for i in range(n):a=2*PI*(i+.5)/n;m.push(math.sin(a)*R,0,math.cos(a)*R,a);w=R*math.tan(PI/n);m.box(-w+.01,-.3,-.16,w-.01,.24+m.rg.normal(0,.012),.16,(GRAN,lin(GR)*m.rg.uniform(.82,1.02)),.03,.6,ax=0);m.pop()
    t=np.linspace(0,2*PI,25);m.grid(np.stack([np.stack([np.sin(t)*q,np.full(25,y),np.cos(t)*q],-1) for q,y in((R-.1,.16),(1.2,.24),(.1,.30))]),np.stack([np.stack([np.sin(t)*q,np.cos(t)*q],-1) for q in(1.,.5,.05)]),(EARTH2,'#8f8468'),flip=False);m.solid(-1.7,-1.7,1.7,1.7,-1,.3);return m
def cow(lod): # butcher's stall of the Banchon people: block, hanging quarters, baskets, a hide stretched to dry
    m=Mesh(822,lod);rg=m.rg;w=(PLANK,'#8a6a48')
    for s in(1,-1):
        for z in(-.8,.8):m.tube([[s*1.6,-.2,z],[s*1.6,2.25 if z>0 else 2.05,z]],.05,w,8)
    m.tube([[-1.75,2.1,.3],[1.75,2.1,.3]],.04,w,8);G=np.array([[[x,2.28-.0*z-.12*(1-z)*.5+.03*math.sin(x*4),z*1.15] for x in np.linspace(-1.9,1.9,9)] for z in(-1,0,1)]);[m.grid(G,G[...,[0,2]]/1.,(MAT,'#b8a070'),flip=f) for f in(0,1)]
    m.box(-1.5,.62,-.55,.5,.72,.15,w,.01,.6,ax=0);[m.box(x-.05,0,z-.05,x+.05,.62,z+.05,w,.006) for x in(-1.4,.4) for z in(-.45,.05)];m.solid(-1.5,-.6,.5,.2,-.3,.8)
    for i,x in enumerate((-1.0,-.35,.35,1.0)):m.tube([[x,2.08,.3],[x,1.92,.3]],.008,(BRONZE,'#4a4440'),5);t=np.linspace(0,1,8);m.tube(np.c_[np.full(8,x),1.92-t*.78,np.full(8,.3)],.035+.12*np.sin(np.clip(t**1.4*2.75+.02,0,PI))**.8,(FINE,'#8a3428' if i%2 else '#a05a4a'),12);m.box(x-.07,1.28,.22,x+.03,1.70,.245,(FINE,'#ead8c0'),.012);m.box(x-.05,1.35,.40,x+.05,1.75,.425,(FINE,'#e4cdb0'),.012)
    for x,z in((-1.1,-.2),(-.5,-.25),(.1,-.15)):m.box(x-.19,.72,z-.12,x+.19,.80,z+.12,(FINE,'#8c382c'),.03)
    m.push(2.7,0,.1,-.4);[m.tube([[s*.75,0,0],[s*.75,1.7,-.25]],.035,w,7) for s in(1,-1)];m.tube([[-.8,1.62,-.24],[.8,1.62,-.24]],.03,w,7);m.poly([(-.6,.35),(-.3,.25),(.3,.25),(.6,.35),(.55,1.0),(.68,1.5),(.3,1.42),(-.3,1.42),(-.68,1.5),(-.55,1.0)],.03,(CLOTH,'#7a5230'),.006);m.pop();m.solid(1.9,-.4,3.5,.6,-.3,1.5);return m
# ---- ground
EY=dict(ya=lambda l:earth(830,[(-36.6,-16.4,36.6,58.6)],0,20,lambda x,z:not(abs(x)<12.2 and -8.3<z<16.5)),yb=lambda l:earth(831,[(-43.4,-124,40.4,-17.6)],0,-70),yc=lambda l:earth(832,[(41,-126,80,34)],60,-46),yd=lambda l:earth(833,[(-62,-14,-37.6,36)],-50,10),ye=lambda l:earth(834,[(-104,-156,-64,-124)],-84,-141),
 wa=lambda l:samdo(835,[(0,55.5),(0,40),(0,19)],0,37,((-1.6,-.62,.05,0),(-.55,.55,.12,0),(.62,1.6,.05,0))),wb=lambda l:samdo(836,[(-2,-66.6),(-2,-45),(-2,-19)],-2,-43,((-.8,.8,.07,0),)),wc=lambda l:samdo(837,[(0,64),(.5,72),(2,80)],1,72,((-1.6,-.62,.05,0),(-.55,.55,.10,0),(.62,1.6,.05,0))))
CD=Yu
KIND=dict(dsj=dsj,mru=mru,mrd=mrd,dor=dor,din=din,kit=kit,wod=wood,jgg=jgg,yig=yig,jrc=jrc,hgc=hgc,hgw=Yu.ncb,srr=Yu.rc,srb=srb,yhg=Yu.rb,yha=Yu.ra,jsc=Jo.jsc,jgi=jgi,sbb=Jo.sbb,bcd=bcd,sid=sid,mpb=mpb,tpb=tpb,hma=Jo.hma,bsg=bsg,stp=stp,wel=wel,drm=drm,gks=gks,cow=cow,jng=Na.jang,
 smg=lambda l:gt(l,840,13.2,5.0,.62,3.7,(0,1,2),1.18,r=.22,ws=9.5),dsm=lambda l:gt(l,841,8.4,3.8,.40,3.0,(1,2),1.05,r=.18),hym=lambda l:og(l,842,2.7,2.75,.16,None,None,.16,1.6,ov=.6),
 w10=lambda l:wal(l,10.,2.35),w5=lambda l:wal(l,5.,2.35),w2=lambda l:wal(l,2.5,2.35),**EY)
RAW=set(EY)|{'bsg','stp','wel','drm','gks','cow','hma','wod','jng'}
KEEP=Jo.KEEP+('sage','mealtable','sinpair','splitlog','jar')
def build(kind='dsj',lod=0):
    m=KIND[kind](lod)
    if kind in RAW:return m
    if kind!='dsj':plain(m)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in KEEP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_z',(p,n,u,c,t),M,o,cc)
    return m
