# Gyeonghuigung, the western palace, as in early summer 1800: in good repair, but no king lives in it. build(kind, lod). Front of every model is +z.
from chang import *
import jongmyo as Jo,inspect
from jongmyo import well,hma,tier
from nae import gwall
SA=['door','win','door','win'];SB=['plank','win','door','plank']
# ---- what is left in the rooms of an empty palace: mats rolled up, screens folded and tied, chests and covered seats
def kept(m,P): # P: (what, x, z, y, yaw)
    if m.lod:return
    rg=m.rg
    def rol(q):q.tube([[-.46,.09,0],[.46,.09,0]],.09,(MAT,'#d4bf80'),14);[q.tube([[x-.012,.09,0],[x+.012,.09,0]],.094,(CLOTH,'#3c4a5c'),12,cap=False) for x in(-.25,.25)]
    def scr(q):
        for i in range(8):q.box(-.25,0,-.13+i*.034,.25,1.72,-.13+i*.034+.028,(FINE,'#5a2a1c' if i in(0,7) else '#b8a070'),.004,.8)
        [q.box(-.262,y,-.142,.262,y+.03,.152,(CLOTH,'#7a2434'),.004,.5) for y in(.45,1.2)]
    def che(q):q.box(-.48,.08,-.27,.48,.62,.27,(FINE,'#7a3a22'),.012,.7);q.box(-.50,.62,-.29,.50,.70,.29,(FINE,'#6a3020'),.012,.7);[q.box(x-.04,0,z-.04,x+.04,.08,z+.04,(FINE,'#4a2418'),.004) for x in(-.4,.4) for z in(-.2,.2)];q.box(-.09,.44,.268,.09,.68,.284,(BRONZE,'#8a7a4c'),.004);[q.box(x-.03,.09,.268,x+.03,.61,.280,(BRONZE,'#6a5c3c'),.003) for x in(-.42,.42)]
    def cov(q): # seat of the king under its cloth
        t=sp(-1,1,17);G=np.array([[[x*.95,(.10+.42*np.exp(-((z+.35)/.16)**2)*(abs(x)<.9)+.16*np.exp(-((abs(x)-.75)/.14)**2)*(z>-.2))*(1-max(0,abs(x)-.93)*9),z*.55] for z in t] for x in t]);q.grid(G,G[...,[0,2]]/1.1,(CLOTH,'#8c3040'),flip=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0);q.box(-.94,0,-.54,.94,.10,.54,(CLOTH,'#7a2a38'),.02,.6)
    F=dict(rol=rol,scr=scr,che=che,cov=cov);D={}
    for k,x,z,y,a in P:D.setdefault(k,[]).append((x,y,z,a));w={'rol':.45,'scr':.3,'che':.5,'cov':.9}[k];m.solid(x-w,z-.3,x+w,z+.3,y-1,y+(.5 if k in('rol','cov') else 1.0)) if k!='rol' else None
    for k,L in D.items():m.scatter(proto(F[k],'kept_'+k),np.array([rotm(q[3]) for q in L]),np.array([q[:3] for q in L]),tint=.10)
def rolls(x,z,y,n):return [('rol',x+.02*i,z+.0+.19*i,y,0) for i in range(n)]+[('rol',x,z+.095+.19*i,y+.16,.03) for i in range(n-1)]
def f_kept(seat_=True,screens=2,racks=0,lamp=True):
    def f(m,X,Z,b,zf,zb,xl,xr):
        y=b+.006;k=b+.013;i0=(X[0]+X[-1])/2;P=[]
        if seat_:P+=[('cov',0,zb+1.0,y,0)]
        kept(m,P+[('scr',xl+.5,zb+.35+.33*i,k,0) for i in range(screens)]+[('che',xr-.75,zb+.45,k,0),('che',xr-.75-1.1,zb+.45,k,0)]+rolls(xl+1.6,zb+.35,k,3))
        for i in range(racks):bookrack(m,xr-.32,zb+1.9+i*1.7,k,-PI/2,1.5,1.7,5)
        if lamp:[candle(m,s*1.5,zb+.9,y,1.2) for s in(1,-1)]
    return f
# ---- the gates
def hhm(lod): # Heunghwamun, the main gate: three bays by two under a hipped roof, facing east
    return Pl.gate(lod,13.9,6.4,3,.95,4.25,2,'s:興化門',ov=1.75,hr=None,royal=False,key=1.12,lift=.58)
def gmm(lod):return Pl.gate(lod,10.6,5.4,3,.75,3.7,1,'s:建明門',ov=1.5,hr=2.2,key=1.12,r=.22,lift=.5)
def sjm(lod):return Pl.gate(lod,10.4,6.2,3,1.75,3.75,2,'s:崇政門',ov=1.6,hr=2.4,key=1.18,lift=.55,bk=1.45)
def gcg(lod):
    s=inspect.getsource(okc).replace('def okc','def f').replace('402','902');g=dict(globals());exec(s,g);return g['f'](lod)
# ---- the throne hall
def sjj(lod): # Sungjeongjeon: five bays by four, one storey, bracket sets on the columns only, two terraces
    m=Mesh(901,lod);rg=m.rg;w,d=19.0,12.8;X=bay(5,w,1.2);Z=np.array([-6.4,-3.7,0,3.7,6.4]);b=1.95;hc=4.35;r=.27
    T1=(-13.8,13.8,-9.0,16.6,.95);T2=(-11.6,11.6,-8.6,13.0,.80);P3=(-10.9,10.9,-7.8,7.8,.20)
    tier(m,*T1,0,rg);tier(m,*T2,.95,rg);tier(m,*P3,1.75,rg,cap=.2)
    slabs(m,T1[0]+.42,T1[2]+.42,T1[1]-.42,T1[3]-.42,.95,rg,1.,holes=((T2[0]-.02,T2[2]-.02,T2[1]+.02,T2[3]+.02),));slabs(m,T2[0]+.42,T2[2]+.42,T2[1]-.42,T2[3]-.42,1.75,rg,.95,holes=((P3[0]-.02,P3[2]-.02,P3[1]+.02,P3[3]+.02),));slabs(m,P3[0]+.3,P3[2]+.3,P3[1]-.3,P3[3]-.3,b,rg,.7,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for y,z,h in((0,T1[3],.95),(.95,T2[3],.80)):
        m.push(0,0,z);stairs(m,5.2,h,y,rg,royal=True);m.pop()
        for s in(-1,1):m.push(s*7.6,0,z);stairs(m,1.9,h,y,rg);m.pop()
    for y,x,h in((0,T1[1],.95),(.95,T2[1],.80)):
        for s in(-1,1):m.push(s*x,0,4.8,s*PI/2);stairs(m,2.0,h,y,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    ledgefloor(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b);m.floor(-w/2,-d/2,w/2,d/2,b)
    def st(sd,i):
        if sd=='F':return dict(style='door',flowers=not lod and i in(1,2,3),open_=int(i in(1,2,3)),tr=.78,low=.66)
        if sd=='B':return dict(style='door',kind='sq',tr=.78,low=.66,open_=1) if i==2 else dict(style='wall')
        k=i if sd=='R' else 3-i
        return dict(style='door',tr=.78,low=.66) if k==0 else dict(style='win',kind='sq',tr=.78) if k==1 else dict(style='wall')
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=dapo(m,S,yc,2,only=True)
    roof(m,w,d,.6,yax,ov=1.85,hr=3.7,figs=7,lift=.74,cin=.4,slope=.66,big=1.12);ya=yc+.20+.15+3*TI+.55
    for x in X[1:-1]:
        for z in(Z[1],Z[3]):
            if z==Z[3] and abs(x)<4:continue # the throne stands free
            column(m,x,z,b,ya if z==Z[1] else yc+.3,.31,head=1);m.solid(x-.3,z-.3,x+.3,z+.3,b-1,b+4)
    for x in X[1:-1]:beamz(m,Z[1]+.3,d/2-.25,yc+.05,x,.62,.40);beamz(m,-d/2+.25,Z[1]-.3,yc-.35,x,.42,.28,'beam2')
    for i in(1,2,3):beamx(m,X[i]+.3,X[i+1]-.3,ya-.80,Z[1],.5,.30)
    cm=1.4;zc=(Z[1]+d/2)/2;coffers(m,-w/2+.95,Z[1]+.2,w/2-.95,d/2-.95,ya+.04,.68,hole=(-cm,zc-cm,cm,zc+cm));coffers(m,-w/2+.9,-d/2+.9,w/2-.9,Z[1]-.2,yc+.62,.64)
    if not lod:boss(m,0,zc,ya,2*cm)
    throne(m,Z[1]+.85+.75,b,4.2,3.0,1.05,ya-b-.15)
    if not lod:
        for s in(-1,1):
            candle(m,s*1.8,Z[1]+4.1,b);m.push(s*2.8,b,.6);Pl.cens(m,.62);m.pop();m.push(s*9.8,1.75,11.3);Pl.vat(m);m.pop();m.solid(s*9.8-.6,10.7,s*9.8+.6,11.9,.5,2.9)
        kept(m,[(k,s*6.9,z,b,s*-PI/2) for s in(1,-1) for k,z in(('che',-1.6),('scr',-2.8))]+[('rol',s*6.9,.1+.19*i,b,0) for s in(1,-1) for i in range(5)])
    m.push(0,0,0);board_(m,'s:崇政殿',.92,yc+.85,d/2+.6+.62,.26);m.pop();return m
# ---- halls
def tow(lod,seed,X,Z,sign=None,sh=.46,low=None,hc=2.55,b=3.05,stair=True,figs=3): # two storeys: a closed room below, an open floor for the view above. low: function(side,bay)
    t=.45;r=.16;X=np.array(X,float);Z=np.array(Z,float);w,d=X[-1]-X[0],Z[-1]-Z[0]
    def furn(m,X,Z,b):y=b+.006;kept(m,[('rol',X[0]+.7,Z[0]+.3+.19*i,y,0) for i in range(3)]+[('scr',X[-1]-.5,Z[0]+.35,y,0)])
    m=pav(lod,seed,X,Z,t=t,b=b,hc=hc,r=r,st=lambda s,i:'lift' if s=='F' else (None if s=='R' and i==1 else 'rail'),figs=figs,ov=1.4,hr=min(2.2,d/2+.6),sign=sign,sh=sh,signoff=.72,steps=(),furn=furn);rg=m.rg;yl=b-.30
    low=low or (lambda s,i:dict(style='plank',open_=int(i==1)) if s=='F' else dict(style='plank') if s=='B' else V_)
    for sd,(a,E,off) in zip('FBRL',sides(X,Z,w,d)):
        m.push(0,0,0,a)
        for i in range(len(E)-1):fill(m,(E[i]+r*.8,E[i+1]-r*.8),(t,yl),rg=rg,z=off,**low(sd,i))
        m.pop()
    if lod:return m
    m.quad([X[0]+.1,b-.06,Z[0]+.1],[X[-1]-.1,b-.06,Z[0]+.1],[X[-1]-.1,b-.06,Z[-1]-.1],[X[0]+.1,b-.06,Z[-1]-.1],(PLANK,'#a07a54'),seg=1.4);[beamx(m,X[0]+.1,X[-1]-.1,b-.04,z,.24,.18) for z in(Z[0]*.5,0,Z[-1]*.5)];slabs(m,X[0]+.1,Z[0]+.1,X[-1]-.1,Z[-1]-.1,t+.002,rg,.7);m.floor(X[0],Z[0],X[-1],Z[-1],t)
    if stair: # open stair along the east side, up to the gap in the railing
        n=11;run=.27;R=(b-t)/n;x=X[-1]+.62;z0=Z[-1]+.35
        for i in range(n):yy=t+(i+1)*R;z=z0-(i+1)*run;m.box(x-.42,yy-.05,z-.02,x+.42,yy,z+run,(PLANK,'#b08a62'),.006,.5,ax=0);m.floor(x-.42,z-.01,x+.42,z+run,yy)
        for s in(1,-1):m.beam([x+s*.45,t,z0],[x+s*.45,b,z0-n*run],.07,.26,(PAINT,REDD),bv=.008)
        zt=z0-n*run;m.box(X[-1]-.1,b-.10,zt-1.0,x+.48,b,zt+.02,(PLANK,'#b08a62'),.006,.6);m.floor(X[-1]-.1,zt-1.0,x+.48,zt+.02,b);[m.box(x+.36,-.2,q-.06,x+.48,b,q+.06,(PAINT,REDD),.01,.8) for q in(zt-.9,zt)]
    return m
def jhg(lod): # Jonhyeongak, the study of Jeongjo as heir, and above it the book room Juhamnu
    X=[-5.6,-2.8,0,2.8,5.6];Z=[-2.5,0,2.5]
    m=tow(lod,903,X,Z,'s:尊賢閣',.44,lambda s,i:dict(style='door',kind='band',low=.42,open_=int(i==1)) if s=='F' else dict(style='win',kind='band') if s=='B' or i==0 else V_,b=3.15)
    if not lod:
        y=.462;umaru(m,-5.5,-2.4,5.5,2.4,y);kept(m,[('cov',-1.4,-1.6,y,0),('che',4.8,-2.0,y,0),('scr',-5.0,-2.0,y,0)]+rolls(-3.9,-2.0,y,3));sdesk(m,-1.4,-.75,y,PI);[bookrack(m,x,-2.15,y,0,1.6,1.8,5) for x in(1.2,3.0)];[bookrack(m,s*5.25,.2,3.156,-s*PI/2,1.5,1.5,4) for s in(-1,)]
    return m
def small(lod):return jeon(lod,10.4,5.6,4,3,.72,2.85,(1,3),904,hr=2.4,ov=1.35,furn=f_kept(False,1,0,False),figs=0,key=1.,out=1.05,r=.18)
def bd(key,sx=0): # name board of a small hall, hung by itself
    def f(l):m=Mesh(5,l);m.push(sx,0,0);board_(m,key,.52,3.57+.32,2.8+.46,.22);m.pop();return m
    return f
def bh(key,yc,d,h): # the same for the larger halls
    def f(l):m=Mesh(5,l);board_(m,key,h,yc+(.32 if h<.65 else .10),d/2+(.46 if h<.65 else .62),.22);return m
    return f
def bt(key):
    def f(l):m=Mesh(5,l);board_(m,key,.42,3.05+2.55+.16+.126,2.3+.72,.22);return m
    return f
def bg(key):
    def f(l):m=Mesh(5,l);board_(m,key,.42,2.95+.14+.10,.75+.34,.2);return m
    return f
def yct(lod): # Yeongchwijeong in the pine garden
    return pav(lod,905,[-3.3,-1.1,1.1,3.3],[-2.2,0,2.2],t=.5,b=.95,hc=2.55,st=lambda s,i:None if s=='F' and i==1 else 'rail',out=.9,ov=1.25,hr=2.2,figs=3,sign='s:靈鷲亭',sh=.48,steps=(('F',0,1.5),),furn=lambda m,X,Z,b:kept(m,[('rol',-2.6,-1.9+.19*i,b+.006,0) for i in range(3)]))
def cht(lod):return one(lod,906,'s:春和亭',2.7,.5,.92,furn=lambda m,X,Z,b:None)
def jjt(lod): # Jukjeong, the bamboo pavilion by the pond: posts, rails and roof of bamboo
    m=Mesh(907,lod);rg=m.rg;B=(PAINT,'#a8a050');w=1.25;t=.30;b=.62;yc=2.75;tier(m,-1.85,1.85,-1.85,1.85,t,0,rg,cap=.16);slabs(m,-1.5,-1.5,1.5,1.5,t,rg,.6)
    def pole(p,q,r,s=8):
        m.tube([p,q],r,(FINE,lin('#b0a052')*rg.uniform(.85,1.1)),s if not lod else 4,seg=.5)
        if not lod:
            p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);k=int(L/.34)
            for i in range(1,k):e=p+(q-p)*i/k;d=(q-p)/L*.008;m.tube([e-d,e+d],r*1.13,(FINE,'#8a7c3c'),s,cap=False)
    for x in(-w,w):
        for z in(-w,w):m.box(x-.14,t-.05,z-.14,x+.14,t+.14,z+.14,(GRAN,'#e8e2d6'),.02,.5);pole([x,t+.12,z],[x,yc,z],.055,10);m.solid(x-.08,z-.08,x+.08,z+.08,-1,3)
    for a in range(4):
        m.push(0,0,0,a*PI/2);pole([-w-.3,yc-.06,w],[w+.3,yc-.06,w],.045);pole([-w,b-.06,w],[w,b-.06,w],.045)
        if a:pole([-w,b+.44,w],[w,b+.44,w],.028);[pole([x,b,w],[x,b+.44,w],.014,5) for x in sp(-w+.12,w-.12,13)] if not lod else None;m.solid(-w,w-.08,w,w+.08,t-1,b+.5)
        m.pop()
    n=27 if not lod else 8;[m.tube([[-w,b,x],[w,b,x]],w/n*.98,(FINE,lin('#b8a65c')*rg.uniform(.85,1.1)),7 if not lod else 4) for x in sp(-w+w/n,w-w/n,n)];m.floor(-w,-w,w,w,b);A=w+.75;H=1.35;y0=yc-.12
    for a in range(4): # split bamboo laid down the four slopes
        m.push(0,0,0,a*PI/2);k=24 if not lod else 6
        for i in range(k):
            x=-A+(i+.5)*2*A/k;f=abs(x)/A;m.tube([[x,y0+.03,A],[x,y0+H*(1-f)*.55+.02-.05*(1-f),A*(f+(1-f)*.45)],[x,y0+H*(1-f)+.03,A*f]],A/k*1.04,(FINE,lin('#a89850')*rg.uniform(.8,1.08)),7 if not lod else 4)
        pole([-A,y0+.06,A],[0,y0+H+.08,0],.05);m.pop()
    m.lathe([(0,.34),(.05,.30),(.09,.18),(.05,.10),(.12,.0)],(CLAY,'#8a8078'),12,0,y0+H,0);m.box(-.45,.05,1.85,.45,.18,2.3,(GRAN,GR),.02,.6);m.floor(-.45,1.8,.45,2.3,.18);return m
# ---- Seoam, the rock the palace was built for
def sam(lod): # a shelf of broken bedrock with the spring under its lip, a runnel cut in the stone, and the slab with two characters
    m=Mesh(908,lod);rg=m.rg;mt=(GRAN,'#a7a095');n=22 if lod else 74
    x=sp(-7.6,7.6,n*2+1);z=sp(-5.4,5.0,n+n//2+1);X,Z=np.meshgrid(x,z,indexing='ij');k=np.random.default_rng(23);wob=lambda f,a:sum(a/(1+j*.6)*np.sin(X*q[0]+Z*q[1]+o) for j,(q,o) in enumerate([(k.normal(size=2)*f*(1+j*.7),k.uniform(0,6)) for j in range(5)]))
    base=lambda x_,z_:.25+2.75*(lambda t:t*t*(3-2*t))(np.clip((2.9-z_)/6.6,0,1))*(1-.055*x_)
    SX=k.uniform(-8,8,46);SZ=k.uniform(-5.8,5.2,46);SX[0],SZ[0]=-1.6,1.45;w=np.array([.62,1.]);Xw,Zw=X+wob(1.3,.16),Z+wob(1.3,.12) # joint blocks, longer along the beds
    D=np.sqrt(((Xw[...,None]-SX)*w[0])**2+((Zw[...,None]-SZ)*w[1])**2);o=np.argsort(D,-1);c0=o[...,0];d0=np.take_along_axis(D,o[...,:1],-1)[...,0];d1=np.take_along_axis(D,o[...,1:2],-1)[...,0]
    hb=base(SX,SZ)+k.uniform(-.16,.22,46);tx,tz=k.normal(0,.05,46),k.normal(-.13,.06,46);H=hb[c0]+tx[c0]*(X-SX[c0])+tz[c0]*(Z-SZ[c0]);H=H-.10*np.exp(-((d1-d0)/.05)**2)+wob(5.,.012)+wob(2.2,.03)
    cave=np.exp(-(((X+1.6)/1.15)**8+((Z-1.40)/.72)**8));H=H*(1-cave)-.40*cave
    C=np.array([[-1.35,1.95],[-1.0,2.5],[-.2,2.95],[.8,3.2],[1.7,3.9],[2.2,5.4]]);Q=[]
    for i in range(len(C)-1):
        for u in sp(0,1,12)[:-1]:p0,p1,p2,p3=C[max(i-1,0)],C[i],C[i+1],C[min(i+2,len(C)-1)];Q.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    Q=np.array(Q);bed_=.14-.12*np.arange(len(Q))/len(Q);DD=np.sqrt((X[...,None]-Q[:,0])**2+(Z[...,None]-Q[:,1])**2);ix=DD.argmin(-1);dm=DD.min(-1);f=np.clip((dm-.15)/.09,0,1);far=np.clip((dm-.3)/.7,0,1);out=np.clip((Z-1.9)/.25,0,1);cut=(bed_[ix]-.20)*(1-f)+(np.maximum(H,.12)*far+(bed_[ix]+.09)*(1-far))*f;H=H*(1-out)+cut*out;H=np.where((Z>1.75)&(Z<2.15)&(dm<.17),np.minimum(H,-.06),H)
    e=(np.abs(X-.2)/7.3)**4+(np.abs(Z+.2)/5.0)**4;H=H*np.clip(1.3-e,0,1)-.7*np.clip(e-.62,0,2)
    P=np.stack([X,H,Z],-1);N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));L_=lambda a:np.linalg.norm(np.diff(P,axis=a),axis=-1);U_=np.stack([np.cumsum(np.r_[np.zeros((1,len(z))),L_(0)],0),np.cumsum(np.c_[np.zeros(len(x)),L_(1)],1)],-1);t0=len(m.c);m.grid(P,U_/2.2,mt,flip=N[...,1].mean()<0)
    a=sp(0,2*PI,25);G=np.stack([np.stack([-1.6+np.sin(a)*q,np.full(25,.05),1.42+np.cos(a)*q*.62],-1) for q in(.01,.55,1.04)]);m.grid(G,G[...,[0,2]],(GLAZE,'#16262a'),flip=np.cross(G[1,1]-G[0,1],G[1,2]-G[1,1])[1]<0)
    d=np.gradient(Q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nn=np.c_[-d[:,1],d[:,0]]*.17;yw=bed_-.10;yw[0]=.045;yw=np.minimum(yw,.045);G=np.stack([np.c_[Q[:,0]+nn[:,0],yw,Q[:,1]+nn[:,1]],np.c_[Q[:,0]-nn[:,0],yw,Q[:,1]-nn[:,1]]],1);m.grid(G,G[...,[0,2]],(GLAZE,'#1c2c2c'),flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
    at_=lambda a,b:float(H[np.abs(x-a).argmin(),np.abs(z-b).argmin()])
    rock(m,rg,-1.75,.72,.62,1.55,.85,.62,mt,31,.16,26 if not lod else 9);y=min(at_(a,b) for a in(2.4,3.8) for b in(-.1,.6));m.push(3.1,y-.02,.2,.12);m.box(-.95,-.2,-.34,.95,.24,.42,(GRAN,'#cfc6b8'),.05,.6);m.box(-.68,.20,-.12,.68,1.56,.13,(GRAN,'#ddd4c6'),.035,.6);m.push(0,0,.133);runs(m,'瑞巖',0,.88,.50);m.pop();m.solid(-.95,-.4,.95,.45,-1,1.9);m.pop()
    for q in((-6.6,-3.6,1.5,2.1,1.2,3),(-4.2,-4.6,1.6,2.5,1.1,5),(-.4,-4.9,1.8,2.2,.9,8),(6.3,-3.9,1.2,1.5,1.0,11),(7.1,.8,.9,.9,.8,13),(-7.2,1.6,.9,1.0,.8,17),(4.6,4.6,.6,.6,.5,19)):rock(m,rg,q[0],-.4,q[1],q[2],q[3]+.4,q[4],mt,q[5],.17,16 if not lod else 7);m.solid(q[0]-q[2]*.75,q[1]-q[4]*.75,q[0]+q[2]*.75,q[1]+q[4]*.75,-1,q[3]+.3)
    m.solid(-3.1,.2,-.4,1.1,-1,1.5)
    for i in range(-7,7): # walkable shelves
        for j in range(-5,5):
            h=at_(i+.5,j+.5)
            if h>.12:m.floor(i,j,i+1,j+1,h-.02)
    m.lathe([(0,.02),(.13,.02),(.17,.20),(.18,.20),(.14,0),(0,0)],(PLANK,'#9a7650'),14,.35,at_(.35,1.6)+.03,1.6);return m
def cul(lod): # stone mouth through which the stream leaves under the palace wall; y=0 is the bank, water runs toward +z
    m=Mesh(909,lod);rg=m.rg;W=2.6
    if lod:m.box(-W,-1.8,-.3,W,.35,.3,(GRAN,GR),0,3)
    else:
        for s in(1,-1):m.push(s*(W/2+.55),0,0);st2(m,-W/2+.55-.35,W/2-.55+.35,-1.8,-.62,.3,rg,big=True,dep=.6);m.pop()
        st2(m,-W,W,-.62,-.10,.34,rg,big=True,dep=.68);st2(m,-W,W,-.10,.30,.30,rg,big=True,dep=.6);m.push(0,0,0,PI);st2(m,-W,W,-.62,-.10,.34,rg,big=True,dep=.5);st2(m,-W,W,-.10,.30,.30,rg,big=True,dep=.5);[(m.push(s*(W/2+.55),0,0),st2(m,-W/2+.2,W/2-.2,-1.8,-.62,.3,rg,big=True,dep=.6),m.pop()) for s in(1,-1)];m.pop()
        [m.box(x-.045,-1.8,-.30,x+.045,-.6,-.21,(BRONZE,'#3a3634'),.01) for x in sp(-1.05,1.05,8)]
    m.solid(-W,-.35,W,.35,-2,1.);return m
def rst(lod):return rt(lod,424,L=10.,h=2.0,st=True)
def rsw(lod):return rt(lod,425,L=10.,h=2.0)
# ---- courts, drawn from the throne hall: x runs east, z south. Heights are added to the ground
def yth(lod): # paved court of the throne hall with its rank stones
    m=Mesh(930,0);rg=m.rg;b=nb_();gx=18.7;gz=51.75;hol=[(-13.85,-9.05,13.85,16.65),(-2.8,16.6,2.8,18.1),(-8.8,16.6,-6.4,18.1),(6.4,16.6,8.8,18.1),(13.8,3.6,15.6,6.0),(-15.6,3.6,-13.8,6.0),(-2.33,18.0,2.33,50.6),(-7.4,50.3,7.4,52)]
    for z0,z1 in((-13.5,8),(8,gz)):rough(m,-gx,z0,gx,z1,rg,hol,b)
    way(m,-1,18.05,1,50.4,2,b,rg);m.quad([-gx-.1,.018,gz],[gx+.1,.018,gz],[gx+.1,.018,-13.5],[-gx-.1,.018,-13.5],(EARTH2,'#8f8468'),seg=2.)
    for s in(1,-1):
        for i in range(12):
            x,z=s*5.1,20.6+i*2.45;m.push(x,0,z);m.box(-.20,-.1,-.13,.20,.14,.13,(GRAN,GR),.015,.5);m.box(-.155,.14,-.075,.155,.82,.075,(GRAN,'#ded5c8'),.012,.5);m.box(-.185,.82,-.10,.185,.88,.10,(GRAN,GR),.02,.5);art(m,[-.135,.17,.0765],[.135,.17,.0765],[.135,.79,.0765],[-.135,.79,.0765],'r%d'%i,seg=1);m.pop();m.solid(x-.2,z-.13,x+.2,z+.13,-.2,.9)
    flush(m,b);return m
W1=((-.95,.95,.07),)
out_=lambda *H:(lambda x,z:not any(a<x<c and b<z<d for a,b,c,d in H))
def yd3(seed,R,ways,keep=lambda x,z:True):
    return lambda l:yard(seed,R,ways,keep,lanes=W3 if seed<940 else W1,back=.04,front=.04)
Y_=dict(yth=yth,
 ymn=yd3(931,[(-18.7,59.2,18.7,109.6)],[(-1,60.4,1,109.4)]),
 yjj=yd3(941,[(-17,-61.6,5,-33)],[(-7,-40.8,-5,-32.9)]),
 ytr=yd3(942,[(-63.6,-47,-36.4,-14.6)],[(-51,-29.8,-49,-15.)]),
 yhj=yd3(943,[(52.1,22.4,81.9,66.9)],[(69.6,51,71.6,66.6)]),
 yjg=yd3(944,[(48.6,92,75.4,132.4)],[(61,115.6,63,132.)]),
 yhs=yd3(945,[(62.4,-30.4,124.3,11.3)],[(80.6,-5.8,82.6,11.2),(114.9,-6,116.9,11.2)],out_((93,-6,99,0))),
 yjk=yd3(946,[(35.2,-13.6,59.8,12)],[(46,1.4,48,11.4)]),
 yjl=yd3(947,[(138.4,-21.6,179.6,43.6)],[(157,2.,159,8.8)],out_((153,9,163,19))),
 ygm=yd3(948,[(105.2,-84,134.8,-49.4)],[(119,-56.2,121,-48.)]))
def ways(seed,W,lanes): # stone ways only
    def f(l):
        m=Mesh(seed,0);b=nb_();[way(m,*w[:4],w[4],b,m.rg,lanes) for w in W];flush(m,b);return m
    return f
WY=dict(wya=ways(950,[(-1,-23.5,1,23.5,2)],W3),wyb=ways(951,[(-31,-1,31,1,0)],W3),wyc=ways(952,[(-12.5,-1,12.5,1,0)],W3)) # southward from Geonmyeongmun; from there to the bridge; from the bridge to the gate
gc_=lambda l,L,nb,seed,**k:Pl.cor(l,L,nb,5.5,3.15,.5,seed=seed,**k);hg_=Na.hg
KIND=dict(hhm=hhm,gmm=gmm,sjm=sjm,gcg=gcg,sjj=sjj,jhg=jhg,sml=small,yct=yct,cht=cht,jjt=jjt,sam=sam,cul=cul,rst=rst,rsw=rsw,hma=hma,wel=well,jang=Na.jang,
 jjm=lambda l:sgate(l,6.6,4.0,'s:資政門'),
 jjj=lambda l:Pl.seon(l,10.4,9.2,'s:資政殿',False,3.0,910,3.0),
 trj=lambda l:jeon(l,14.4,6.8,5,3,1.0,3.15,(1,4),911,hr=2.8,ov=1.55,furn=f_kept(True,1),figs=3,signh=.66),
 hsj=lambda l:jeon(l,19.6,9.6,7,4,1.2,3.4,(2,5),912,sign='s:會祥殿',toe=True,nr=True,wol=(11.,4.8,.70),hr=3.2,ov=1.8,furn=f_kept(True,2),signh=.82,lift=.6),
 ybj=lambda l:jeon(l,17.6,9.2,6,4,1.2,3.4,(2,4),913,toe=True,wol=(10.4,4.8,.70),hr=3.2,ov=1.8,furn=f_kept(True,2),signh=.82,lift=.6),
 hjd=lambda l:jeon(l,14.0,7.8,4,3,1.05,3.3,(1,3),915,sign='s:興政堂',wol=(9.4,4.0,.50),hr=3.0,ov=1.65,furn=f_kept(True,2,1),signh=.76),
 jgd=lambda l:jeon(l,15.6,8.4,5,3,1.15,3.35,(1,4),916,sign='s:景賢堂',wol=(12.4,5.4,.70),hr=3.1,ov=1.7,furn=f_kept(True,2),signh=.78),
 gmj=lambda l:jeon(l,21.0,10.0,7,4,1.35,3.55,(2,5),918,sign='s:光明殿',toe=True,wol=(17.,8.0,.95),hr=3.4,ov=1.85,furn=f_kept(True,2),signh=.86,lift=.62),
 ybr=lambda l:tow(l,919,[-2.5,0,2.5],[-2.3,0,2.3]),
 jlp=lambda l:pond(l,920,rect(8.4,9.0),lot=30),jjp=lambda l:pond(l,921,rect(4.9,4.4),lot=11),
 bed=lambda l:Na.bedk(l),
 mun=lambda l:og(l,922,2.8,2.95,.14,None,None,.16,1.5,ov=.6),
 b_tn=bh('s:泰寧殿',4.15,6.8,.66),b_jk=bh('s:集慶堂',4.15,6.8,.66),b_yb=bh('s:隆福殿',4.6,9.2,.82),b_jl=bh('s:長樂殿',4.6,9.2,.82),b_dy=bd('s:德游堂'),b_ej=bd('s:魚藻堂'),b_sm=bd('s:四勿軒'),b_yr=bt('s:龍飛樓'),b_bs=bt('s:鳳翔樓'),b_tr=bg('s:泰寧門'),b_sy=bg('s:崇陽門'),b_jh=lambda l:None,
 ga=lambda l:gc_(l,12.95,4,960,styles=SA),gb=lambda l:gc_(l,12.95,4,961,styles=SB),go=lambda l:gc_(l,12.95,4,962,styles=SB,open_=2),ge=lambda l:gc_(l,12.95,4,963,styles=SA,ends=(1,0)),gf=lambda l:gc_(l,12.95,4,964,styles=SA,ends=(0,1)),
 gj=lambda l:gc_(l,9.1,3,965,styles=SB,ends=(1,1)),
 ha=lambda l:hg_(l,(1,1),seed=966,styles=['door','win','door','plank']),ho=lambda l:hg_(l,(1,1),open_=1,seed=968,L=9.,nb=3),hc=lambda l:hg_(l,(1,1),L=9.,nb=3,seed=969),
 w10=lambda l:Na.wall(l,10.),w5=lambda l:Na.wall(l,5.),w2=lambda l:Na.wall(l,2.5),**Y_,**WY)
KIND.pop('b_jh')
RAW=set(Y_)|set(WY)|{'gcg','sam','cul','rst','rsw','jlp','jjp','wel','hma','jang'}
def build(kind='sjj',lod=0):
    m=KIND[kind](lod)
    if kind in RAW:return m
    for i in range(len(m.c)):m.u[i],m.c[i]=lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in('hclump','rice','straw','lotuspad','lotus','bush') or pn[:5]=='peony':continue
        p,n,u,c,t=ar;u,c=lac(u,c);m.inst[i]=(pn+'_p',(p,n,u,c,t),M,o,cc)
    return m
