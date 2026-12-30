# Gyeongbokgung in ruins, as in early summer 1800. build(kind, lod)
from jongmyo import *
import jongmyo as J,goods as Go
from palace import soil,rough
from huwon import rock,tuft,sod,rowof,BUS,runs,lotus_,ribbon,GRS,YAW
ST='#cfc8ba';OLD='#b9b3a4';DRK='#8f8b80';MOSS='#8c9070';SOIL=(EARTH2,'#8a7c62');TURF=(EARTH,'#76874a')
# ---- carved stone: a body given by a distance field, turned into a surface
def ell(P,c,r):q=(P-np.array(c))/np.array(r);k=np.sqrt((q**2).sum(-1));return (k-1)*min(r)
def cap(P,a,b,r0,r1=None):
    r1=r0 if r1 is None else r1;a=np.array(a,float);b=np.array(b,float);d=b-a;t=(((P-a)@d)/(d@d)).clip(0,1);return np.sqrt(((P-a-t[...,None]*d)**2).sum(-1))-(r0+(r1-r0)*t)
def chain(P,L,r0,r1=None,k=.03):
    n=len(L)-1;r1=r0 if r1 is None else r1;d=None
    for i in range(n):e=cap(P,L[i],L[i+1],r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n);d=e if d is None else np.minimum(d,e)
    return d
def bx(P,c,h,r=.02):q=np.abs(P-np.array(c))-np.array(h)+r;return np.sqrt((q.clip(0)**2).sum(-1))+q.max(-1).clip(None,0)-r
def su(*D,k=.05):
    d=D[0]
    for e in D[1:]:h=(k-np.abs(d-e)).clip(0)/k;d=np.minimum(d,e)-h*h*k*.25
    return d
def sculpt(m,f,lo,hi,h,mat):
    from skimage.measure import marching_cubes
    h=h*(3. if m.lod else 1);ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);V=f(G).astype(np.float32)
    v,t,_,_=marching_cubes(V,0.);v=v*h+np.array(lo);e=h*.6;N=np.stack([f(v+np.eye(3)[i]*e)-f(v-np.eye(3)[i]*e) for i in range(3)],-1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);bad=(fn*N[t].sum(1)).sum(1)<0;t[bad]=t[bad][:,[0,2,1]];a=np.abs(N[t].sum(1)).argmax(1)
    for i in range(3):
        T=t[a==i]
        if not len(T):continue
        u,inv=np.unique(T,return_inverse=True);m.add(v[u],N[u],v[u][:,[(2,1),(0,2),(0,1)][i]]/1.2,inv.reshape(-1,3),mat)
def beast(m,seed=0,s=1.): # couchant beast with a horn and scaled back, looking down at the water; head toward +z
    rg=np.random.default_rng(seed);t=rg.uniform(-.10,.10);M=lambda p:[(-p[0],p[1],p[2]),p]
    def f(P):
        P=P/s;hd=P-np.array([t,0,0]);S=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);H=np.stack([np.abs(hd[...,0]),hd[...,1],hd[...,2]],-1)
        body=su(ell(P,(0,.33,-.10),(.255,.235,.56)),ell(P,(0,.37,.32),(.25,.26,.26)),ell(S,(.19,.27,-.42),(.14,.22,.24)),k=.12)
        sc=.018*np.sin(P[...,2]*40+np.abs(P[...,0])*18)*np.sin(P[...,0]*40+P[...,1]*18)*((P[...,1]-.30)/.12).clip(0,1);body=body+sc*(P[...,2]<.36)
        head=su(ell(H,(0,.52,.62),(.20,.175,.22)),ell(H,(0,.43,.80),(.150,.105,.15)),ell(H,(0,.35,.74),(.12,.06,.14)),ell(H,(.10,.60,.74),(.075,.045,.075)),ell(H,(.05,.475,.92),(.05,.04,.04)),k=.05)
        head=np.maximum(head,-ell(H,(0,.385,.91),(.13,.016,.12)));head=np.maximum(head,-ell(H,(.122,.535,.805),(.056,.046,.056)));eye=ell(H,(.110,.535,.790),(.040,.036,.038));ear=chain(H,[(.17,.60,.58),(.24,.60,.47),(.25,.54,.40)],.045,.02);horn=chain(P,[(t,.66,.66),(t,.74,.54),(t,.74,.40)],.045,.022)
        mane=np.minimum.reduce([ell(H,(.20,.42-.08*i,.52-.05*i),(.055,.05,.06)) for i in range(3)]+[ell(H,(.11,.66-.03*i,.46-.10*i),(.06,.05,.06)) for i in range(3)])
        leg=su(chain(S,[(.20,.26,.30),(.235,.12,.48),(.225,.075,.74)],.090,.070),ell(S,(.225,.07,.82),(.085,.065,.10)),k=.05);toe=np.minimum.reduce([ell(S,(.225+d,.05,.905),(.026,.042,.035)) for d in(-.05,0,.05)])
        hind=su(chain(S,[(.24,.16,-.40),(.29,.07,-.14)],.085,.07),ell(S,(.29,.06,-.04),(.07,.055,.09)),k=.04);tail=chain(P,[(.02,.22,-.66),(.10,.36,-.68),(.12,.50,-.52),(.03,.57,-.36),(-.06,.555,-.28)],.055,.028)
        spine=np.minimum.reduce([ell(P,(0,.575-.03*abs(i-2)*.4,.12-.13*i),(.028,.035,.05)) for i in range(5)])
        d=su(body,head,k=.09);d=su(d,mane,ear,horn,eye,spine,k=.022);d=su(d,leg,hind,k=.05);d=su(d,toe,tail,k=.02);return su(d,bx(P,(0,-.03,.05),(.34,.075,.86),.03),k=.02)*s+.004*np.sin(P[...,0]*31)*np.sin(P[...,1]*27+1)*np.sin(P[...,2]*29)
    sculpt(m,f,(-.40*s,-.12*s,-.85*s),(.40*s,.86*s,1.02*s),.022*s,(GRAN,OLD));m.solid(-.34*s,-.8*s,.34*s,.9*s,-1,.7*s)
def dog(m,seed=0,pup=False,s=1.): # crouching watch-dog on a corner block, head toward +z
    def f(P):
        P=P/s;S=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1)
        body=su(ell(P,(0,.27,-.16),(.23,.215,.40)),ell(P,(0,.36,.16),(.22,.27,.23)),ell(S,(.18,.21,-.36),(.13,.20,.20)),k=.12)
        head=su(ell(P,(0,.66,.30),(.185,.17,.185)),ell(P,(0,.60,.45),(.115,.09,.115)),ell(S,(.10,.58,.40),(.07,.07,.08)),k=.06);head=np.maximum(head,-ell(P,(0,.565,.54),(.10,.012,.10)))
        head=np.maximum(head,-ell(S,(.080,.695,.462),(.044,.036,.044)));eye=ell(S,(.072,.695,.450),(.032,.029,.030));nose=ell(P,(0,.655,.555),(.045,.03,.03));ear=chain(S,[(.13,.78,.24),(.20,.74,.19),(.215,.62,.20)],.048,.030);neck=cap(P,(0,.40,.16),(0,.60,.26),.20,.17)
        leg=su(chain(S,[(.17,.36,.26),(.17,.16,.36),(.17,.07,.40)],.080,.068),ell(S,(.17,.055,.46),(.078,.055,.10)),k=.05);toe=np.minimum.reduce([ell(S,(.17+d,.045,.545),(.024,.038,.03)) for d in(-.045,0,.045)])
        hind=su(chain(S,[(.24,.14,-.36),(.26,.06,-.10)],.08,.065),ell(S,(.26,.05,-.02),(.066,.05,.085)),k=.04);tail=chain(P,[(0,.18,-.55),(.06,.32,-.58),(.10,.45,-.46),(.03,.50,-.34)],.055,.035)
        coll=np.abs(cap(P,(0,.44,.17),(0,.52,.22),.20,.19))-.012
        d=su(body,neck,k=.10);d=su(d,head,k=.06);d=su(d,ear,eye,nose,k=.02);d=su(d,leg,hind,k=.05);d=su(d,toe,tail,k=.02)
        if pup:
            Q=(P-np.array([0,.10,.52]))/.42;R=np.stack([np.abs(Q[...,0]),Q[...,1],Q[...,2]],-1);q=su(ell(Q,(0,.20,-.05),(.24,.20,.36)),ell(Q,(0,.48,.16),(.20,.18,.19)),ell(Q,(0,.42,.32),(.11,.09,.11)),chain(R,[(.14,.60,.10),(.22,.46,.12)],.06,.04),ell(R,(.20,.06,.26),(.08,.06,.12)),k=.06)*.42;d=su(d,q,k=.02)
        return su(d,bx(P,(0,-.05,.03),(.36,.09,.72),.03),k=.02)*s+.003*np.sin(P[...,0]*33)*np.sin(P[...,1]*29+1)*np.sin(P[...,2]*31)
    sculpt(m,f,(-.42*s,-.16*s,-.74*s),(.42*s,.92*s,.90*s),.021*s,(GRAN,OLD));m.solid(-.34*s,-.7*s,.34*s,.75*s,-1.5,.8*s)
# ---- weathered masonry
def crs(m,x0,x1,y0,y1,z,rg,H=None,lo=.7,hi=1.5,dep=.42,col=ST,rgh=.012,sk='z-'): # one course of blocks facing +z; H(x) = height where the wall is broken off
    x=x0
    while x<x1-.01:
        e=x+rg.uniform(lo,hi);e=x1 if x1-e<lo*.6 else e
        if H is None or min(H(x+.1),H(e-.1))>=y1-.06:
            c=lin(col)*rg.uniform(.74,1.10)*np.array([1,rg.uniform(.965,1.015),rg.uniform(.88,1.02)]);m.box(x+.005,y0+.004,z-dep,e-.005,y1-.004+rg.normal(0,.003),z+rg.normal(0,rgh),(GRAN,c),.022,.9,ax=0,skip=sk)
        x=e
def wgr(q): # clump of wild grass
    r=np.random.default_rng(31)
    for i in range(11):
        a=r.uniform(0,6.28);h=r.uniform(.16,.42);l=r.uniform(.04,.20);d=np.array([math.cos(a),0,math.sin(a)]);s=np.array([-d[2],0,d[0]])*r.uniform(.007,.012);b=np.array([r.normal(0,.05),0,r.normal(0,.05)]);P=[b-s,b+s,b+d*l*.35-s*.8+[0,h*.6,0],b+d*l*.35+s*.8+[0,h*.6,0],b+d*l+[0,h,0]];N=np.tile(d*.25+[0,.93,0],(10,1));T=[[0,1,2],[1,3,2],[2,3,4]];q.add(np.array(P+P),N,np.array(P+P)[:,[0,1]],T+[[a_+5,c_+5,b_+5] for a_,b_,c_ in T],(CLOTH,['#74863e','#86924a','#62783a','#a09a5c'][i%4]))
def weeds(m,P,s=(.7,1.4)): # tufts of grass at the given points
    if m.lod or not len(P):return
    P=np.array(P,float);rg=m.rg;m.scatter(proto(wgr,'wgrass'),np.array([rotm(rg.uniform(0,6.28))*rg.uniform(*s)*.9 for _ in P]),P,tint=.25)
def heap(m,x0,x1,z0,z1,n,h=.5,s=(.22,.55),y=0): # fallen stones
    rg=m.rg
    for i in range(n if not m.lod else n//4):
        x,z=rg.uniform(x0,x1),rg.uniform(z0,z1);k=rg.uniform(*s);t=max(0,1-abs((z-(z0+z1)/2)/((z1-z0)/2)));m.push(x,y+rg.uniform(0,h)*t,z,rg.uniform(0,6.3),rg.normal(0,.3),rg.normal(0,.3));a,b,c=k,k*rg.uniform(.45,.7),k*rg.uniform(.6,.9);m.box(-a,-b*.6,-c,a,b*.6,c,(GRAN,lin(OLD)*rg.uniform(.7,1.1)),.05,1.2);m.pop()
WH=3.7;WT=.72 # palace wall: height below the coping, half thickness
def pwall(lod,seed,kind,L=10.):
    m=Mesh(seed,lod);rg=m.rg;N=8;hc=WH/N;k=rg.normal(size=4);prof=None
    if kind=='c':prof=lambda x:WH-2.6*math.exp(-((x-.4)/2.1)**2)*(1+.12*math.sin(x*3.1+k[0]))
    for sg in(1,-1):
        m.push(0,0,0,0 if sg>0 else PI);H=None if prof is None else (lambda x,sg=sg:prof(x*sg))
        if lod:
            for r in range(6): # courses of the far version: flat blocks of different tones
                x=-L/2;y0,y1=-1.4 if r==0 else (r)*WH/6,(r+1)*WH/6
                while x<L/2-.01:
                    e=min(L/2,x+rg.uniform(.75,1.6));e=L/2 if L/2-e<.5 else e;t_=y1 if prof is None else min(y1,H((x+e)/2))
                    if t_>y0+.12:z_=WT+.05*(1-r/6)+rg.uniform(-.02,.012);m.quad([x,y0,z_],[e,y0,z_],[e,t_,z_],[x,t_,z_],(GRAN,lin(ST)*rg.uniform(.60,.98)),seg=3)
                    x=e
            if prof is None:m.box(-L/2,-1.8,0,L/2,WH,WT-.06,(GRAN,ST),0,3)
            else:
                for i in range(8):a=-L/2+i*L/8;m.box(a,-1.8,0,a+L/8,min(WH,max(.6,H(a+L/16))),WT,(GRAN,ST),0,3)
        else:
            for i in range(-3,N):bat=WT+.10*(1-max(0,i)/N);crs(m,-L/2,L/2,i*hc,(i+1)*hc,bat,rg,H,.55,1.25,.5,ST if i>1 else '#c0b9a9')
        m.pop()
    LB=lambda a,b:m.box(a,WH-.03,-WT+.03,b,WH+.15,WT-.03,(LIME,'#b9b0a0'),0,1.5,ax=0)
    if prof is None:
        LB(-L/2,L/2 if kind=='a' or lod else -1.7);None if kind=='a' or lod else LB(1.2,L/2)
        if kind=='a' or lod:gable(m,L,1.10,WH-.10,.36,0,(0,0),slope=.50,plain=True)
        else: # parts of the coping gone
            for a,b in((-L/2,-1.6),(1.1,L/2)):m.push((a+b)/2,0,0);gable(m,b-a,1.10,WH-.10,.36,0,(0,0),slope=.50,plain=True);m.pop()
            m.box(-1.7,WH-.04,-WT+.05,1.2,WH+.10,WT-.05,SOIL,.05,.5);weeds(m,[(rg.uniform(-1.6,1.1),WH+.08,rg.uniform(-.55,.55)) for _ in range(46)],(.8,1.7));heap(m,-1.8,1.4,WT+.15,WT+.9,9,.12,(.10,.24))
            for _ in range(10):x,z=rg.uniform(-2,1.6),WT+rg.uniform(.2,1.2);m.push(x,.03,z,rg.uniform(0,6),rg.normal(0,.2));m.box(-.13,-.02,-.17,.13,.025,.17,(CLAY,'#77787a'),.012,.4);m.pop()
        m.solid(-L/2,-WT-.1,L/2,WT+.1,-2,WH+.6)
    else:
        q=np.linspace(-L/2,L/2,41 if not lod else 9);Y=np.array([prof(x) for x in q]);G=np.stack([np.stack([q,Y-.12+.10*(1-(z/WT)**2)+(0 if lod else rg.normal(0,.04,len(q))),np.full(len(q),z)],-1) for z in(-WT,-.4,0,.4,WT)],1);m.grid(G,G[...,[0,2]]/2,SOIL,flip=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1])[1]<0)
        for i in range(26 if not lod else 0): # rubble and earth inside the wall
            a=-L/2+i*L/26;y=min(prof(a+.05),prof(a+L/26-.05))-.10;m.box(a-.03,.3,-WT+.22,a+L/26+.03,y,WT-.22,(EARTHW,'#7d705c'),.03,.5)
        for a,b in((-L/2,-4.2),(4.3,L/2)):LB(a,b);m.push((a+b)/2,0,0);gable(m,b-a,1.10,WH-.10,.36,0,(0,0),slope=.50,plain=True);m.pop()
        weeds(m,[(x,prof(x)-.03,rg.uniform(-.5,.5)) for x in rg.uniform(-4.2,4.2,90)],(.9,1.9));heap(m,-2.6,3.6,WT+.05,WT+2.6,34,.75,(.18,.46));heap(m,-1.6,2.6,-WT-1.9,-WT-.05,16,.45,(.18,.42))
        O=[(rg.uniform(-2,3),.12,(WT+rg.uniform(.4,2.2))*rg.choice([1,-.8])) for _ in range(7)];rowof(m,BUS(),O,(.5,1.)) if not lod else None
        for i in range(10):a=-L/2+i;m.solid(a,-WT-.1,a+1,WT+.1,-2,max(1.2,prof(a+.5)))
    return m
# ---- vaulted gate bases, their passages stopped up with stones
def arch_w(a,y):x,w,h=a;hs=h-w/2;return w/2 if y<=hs else math.sqrt(max(0,(w/2)**2-(y-hs)**2))
def face(m,x0,x1,H,z,A,rg,hc=.56,bat=.035,ybot=-1.6): # dressed face with round-headed openings
    n=int(round(H/hc));hc=H/n
    if m.lod:
        X=sorted([x0]+[v for a in A for v in(a[0]-a[1]/2,a[0]+a[1]/2)]+[x1])
        for i in range(0,len(X),2):m.box(X[i],ybot,z-.6,X[i+1],H,z,(GRAN,ST),0,3)
        for a in A:m.box(a[0]-a[1]/2,a[2]-.4,z-.6,a[0]+a[1]/2,H,z,(GRAN,ST),0,3)
        return
    for i in range(int(math.floor(ybot/hc)),n):
        y=i*hc;zz=z+bat*(n-i-1)*.5;S=[(x0,x1)]
        for a in A:
            w=arch_w(a,max(0,y+.05))+.02 if y+.05<a[2] else 0
            if w>.05:S=[q for p,r in S for q in((p,min(r,a[0]-w)),(max(p,a[0]+w),r)) if q[1]-q[0]>.06]
        for p,r in S:crs(m,p,r,y,y+hc,zz,rg,None,.8,1.7,.8,ST if rg.random()>.25 else OLD,.010)
    for a in A:
        k=13;R=a[1]/2;P=[];T=[];vs=proto(lambda q:q.poly([(-.5,0),(.5,0),(.60,.62),(-.60,.62)],.7,(GRAN,'#d6cebf'),.03),'gvous');s=PI*R/k
        for i in range(k):t=PI*(i+.5)/k;P.append((a[0]+math.cos(t)*R,a[2]-R+math.sin(t)*R,z-.20+bat*3));T.append(rotm(0,0,t-PI/2)@np.diag([s*.97,1,1.02]))
        m.scatter(vs,np.array(T),np.array(P),tint=.14)
        for s_ in(1,-1):
            y=-.5
            while y<a[2]-R-.05:e=min(a[2]-R,y+rg.uniform(.5,.75));m.box(*sorted((a[0]+s_*R,a[0]+s_*(R+rg.uniform(.45,.8))))[:1],y,z-.55,sorted((a[0]+s_*R,a[0]+s_*(R+.6)))[1],e-.008,z+bat*4+.03,(GRAN,'#d2cabb'),.025,.8);y=e
def vault(m,a,z0,z1): # inner skin of a passage
    x,w,h=a;R=w/2;t=np.linspace(0,PI,13 if not m.lod else 7);C=np.r_[[[R,-1.]],np.c_[np.cos(t)*R,h-R+np.sin(t)*R],[[-R,-1.]]];Z=np.linspace(z0,z1,max(2,int((z1-z0)/.8)));G=np.stack([np.stack([x+C[:,0],C[:,1],np.full(len(C),z)],-1) for z in Z],0);s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];U=np.stack([np.stack([s/1.5,np.full(len(C),z/1.5)],-1) for z in Z],0);n=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1]);m.grid(G,U,(GRAN,'#b9b1a2'),flip=n[0]*(C[1,0])>0)
def plug(m,a,z,rg,top=1.): # rough stones stacked in the passage
    x,w,h=a;y=-.5
    if m.lod:m.box(x-w/2,-1,z-.5,x+w/2,h*.93,z,(GRAN,DRK),0,3);return
    while y<h*top-.12:
        e=min(h*top,y+rg.uniform(.26,.48));q=arch_w(a,(max(0,y)+e)/2+.05)
        if q>.12:crs(m,x-q,x+q,y,e,z+rg.normal(0,.03),rg,None,.32,.85,.6,rg.choice([OLD,'#a8a294','#c4bcac']),.05)
        y=e
    m.box(x-w/2,-1,z-.75,x+w/2,h*.96,z-.30,(EARTH2,'#6b5e4a'),0,2)
def topping(m,x0,x1,z0,z1,H,rg,parapet=True,cols=None): # overgrown top of a gate base
    q=max(3,int((x1-x0)/(1.2 if not m.lod else 5)));p=max(3,int((z1-z0)/(1.2 if not m.lod else 4)));X=np.linspace(x0,x1,q);Z=np.linspace(z0,z1,p);G=np.stack([np.stack([np.full(p,x),H+.02+(0 if m.lod else rg.normal(0,.03,p))+.16*np.sin((Z-z0)/(z1-z0)*PI),Z],-1) for x in X],0);m.grid(G,G[...,[0,2]]/3,TURF,flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0);m.floor(x0,z0,x1,z1,H+.10)
    if parapet: # low brick parapet, mostly fallen
        for z in(z1-.35,z0+.35):
            x=x0+.3
            while x<x1-1:
                w=rg.uniform(1.6,3.4);h=rg.choice([0,.25,.55,.95],p=[.42,.24,.2,.14]);e=min(x+w,x1-.2)
                if h>0:
                    if m.lod:m.box(x,H-.05,z-.22,e,H+h,z+.22,(GRAN,'#8a7c70'),0,3)
                    else:
                        for j in range(int(round(h/.11))):
                            a,b=x+rg.uniform(0,.25)*(j>1),e-rg.uniform(0,.35)*(j>1)
                            while a<b-.1:c=min(b,a+.30);m.box(a+.005,H-.03+j*.11,z-.21,c-.005,H+.07+j*.11,z+.21,(GRAN,lin('#8f7f72')*rg.uniform(.8,1.12)),.012,.8);a=c
                    m.solid(x,z-.2,e,z+.2,H-1,H+h)
                x=e+rg.uniform(0,.5)
    for x,z in cols or []:
        m.push(x+rg.normal(0,.04),H+.06,z+rg.normal(0,.04),rg.normal(0,.1),rg.normal(0,.03));cstone(m,.42,rg);m.pop()
    n=int((x1-x0)*(z1-z0)*2.2);weeds(m,np.c_[rg.uniform(x0+.2,x1-.2,n),np.full(n,H+.10),rg.uniform(z0+.2,z1-.2,n)],(.8,1.9));k=int((x1-x0)*(z1-z0)/16);rowof(m,BUS(),[(rg.uniform(x0+.8,x1-.8),H+.1,rg.uniform(z0+.8,z1-.8)) for _ in range(k)],(.5,1.2)) if not m.lod else None
def cstone(m,s,rg): # stone that carried a column: square block with a round seat
    c=(GRAN,lin(ST)*rg.uniform(.68,.98));m.box(-s,-.34,-s,s,.04,s,c,.04,.8)
    if not m.lod:m.lathe([(0,.13),(s*.74,.13),(s*.80,.11),(s*.86,.03)],c,16)
def gwh(lod): # Gwanghwamun: only the stone base stands, its three passages walled up; a flight of steps behind leads to the top
    m=Mesh(801,lod);rg=m.rg;H=6.1;W=17.2;D=7.1;A=[(-10.4,4.2,4.5),(0,5.2,5.1),(10.4,4.2,4.5)]
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,A,rg)
        for a in A:vault(m,a,D-3.2,D-.5);plug(m,a,D-(1.5 if s>0 else .9),rg,.985)
        m.pop();m.push(0,0,0,s*PI/2);face(m,-D,D,H,W,[],rg);m.pop()
        m.box(-W-.12,H-.02,s*(D+.12)-.35,W+.12,H+.16,s*(D+.12)+.0 if s<0 else s*(D+.12),(GRAN,ST),.03,1.2,ax=0) if lod else crs_(m,-W-.1,W+.1,H-.02,H+.17,s*(D+.14),rg,s)
    topping(m,-W+.2,W-.2,-D+.2,D-.2,H,rg,True,[(x,z) for x in(-11.8,-7,-2.4,2.4,7,11.8) for z in(-3.1,0,3.1) if rg.random()>.2]);m.solid(-W,-D,W,D,-3,H-.05)
    n=25;r=H/n # steps along the inner side of the wall, east of the base
    for i in range(n-1):
        y=H-(i+1)*r;x=W+.05+i*.32;(m.box(x,-1.5,-D+.4,x+.36,y,-D+2.9,(GRAN,ST),0,3) if lod else (m.box(x,y-r-.1,-D+.45,x+.40,y,-D+2.85,(GRAN,lin(ST)*rg.uniform(.75,1.05)),.02,.9,ax=2)));m.floor(x-.05,-D+.4,x+.34,-D+2.9,y)
    L=(n-1)*.32
    for z in(-D+.25,-D+3.05):m.push(W,0,z);m.poly([(0,-1.6),(L+.6,-1.6),(L+.6,.12),(.3,H+.12),(0,H+.12)],.36,(GRAN,'#c2bbab'),.03);m.pop();m.solid(W,z-.18,W+L*.93,z+.18,-2,.9);[m.solid(W+L*i/12,z-.18,W+L*(i+1)/12,z+.18,-2,H*(1-(i+1)/12)+.35) for i in range(12)]
    heap(m,-W,W,D+.3,D+1.6,14,.12,(.12,.32));O=[(rg.uniform(-W,W),.05,rg.choice([1,-1])*(D+rg.uniform(.2,1.2))) for _ in range(150)];weeds(m,O,(.8,1.7));return m
def crs_(m,x0,x1,y0,y1,z,rg,s):
    x=x0
    while x<x1-.05:e=min(x1,x+rg.uniform(1.,1.9));a,b=sorted((z,z-s*.62));(m.box(x+.006,y0,a,e-.006,y1+rg.normal(0,.01),b,(GRAN,lin(ST)*rg.uniform(.75,1.05)),.03,1.,ax=0) if rg.random()>.12 else None);x=e
def gcm(lod): # side and rear gates: one passage, walled up
    m=Mesh(802,lod);rg=m.rg;H=4.9;W=6.8;D=4.6;A=[(0,4.0,3.9)]
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);face(m,-W,W,H,D,A,rg);vault(m,A[0],D-2.6,D-.5);plug(m,A[0],D-(1.2 if s>0 else .7),rg,.98);m.pop();m.push(0,0,0,s*PI/2);face(m,-D,D,H,W,[],rg);m.pop()
        if not lod:crs_(m,-W-.1,W+.1,H-.02,H+.16,s*(D+.13),rg,s)
    topping(m,-W+.2,W-.2,-D+.2,D-.2,H,rg,True,[(x,z) for x in(-5,-1.7,1.7,5) for z in(-2.,2.) if rg.random()>.25]);m.solid(-W,-D,W,D,-3,H-.05);heap(m,-W,W,D+.3,D+1.4,8,.1,(.12,.3));weeds(m,[(rg.uniform(-W,W),.05,rg.choice([1,-1])*(D+rg.uniform(.2,1.1))) for _ in range(70)],(.8,1.7));return m
def smd(lod): # small door in the wall beside the main gate, for the keepers; 5 m of wall
    m=Mesh(803,lod);rg=m.rg;L=5.;w=.86;N=8;hc=WH/N;hd=5*hc
    for sg in(1,-1):
        m.push(0,0,0,0 if sg>0 else PI)
        for a,b in((-L/2,-w),(w,L/2)):
            if lod:m.box(a,-1.8,0,b,WH,WT,(GRAN,ST),0,3)
            else:[crs(m,a,b,i*hc,(i+1)*hc,WT+.06*(1-max(0,i)/N),rg,None,.5,1.1,.5) for i in range(-3,N)]
        (m.box(-w,hd,0,w,WH,WT,(GRAN,ST),0,3) if lod else [crs(m,-w-.3 if i==5 else -w,w+.3 if i==5 else w,i*hc,(i+1)*hc,WT+.03,rg,None,2.6 if i==5 else .6,3. if i==5 else 1.2,.5) for i in range(5,N)]);m.box(-w-.25,-.5,WT-.8,w+.25,.06,WT+.35,(GRAN,OLD),.03,.8,ax=0);m.pop()
    for s in(1,-1):
        for a in(1,-1):m.box(*sorted((s*w,s*(w-.16)))[:1],0,a*.52-.09,sorted((s*w,s*(w-.16)))[1],hd,a*.52+.09,(PLANK,'#6a4a34'),.012,.8,ax=1)
        m.push(s*(w-.16),.08,.40,(-1 if s>0 else 1)*1.45+(PI if s>0 else 0));planks(m,w-.18,hd-.22,'#7a5a40') if not lod else m.box(0,0,-.03,w-.2,hd-.22,.03,(PLANK,'#6a4a34'),0,2);m.pop()
    for a in(1,-1):m.box(-w,hd-.16,a*.52-.09,w,hd,a*.52+.09,(PLANK,'#6a4a34'),.012,.8,ax=0)
    gable(m,L,1.10,WH-.10,.36,0,(0,0),slope=.50,plain=True)
    for s in(1,-1):m.solid(*sorted((s*(w-.12),s*L/2))[:1],-WT-.1,sorted((s*(w-.12),s*L/2))[1],WT+.1,-2,WH)
    m.floor(-w-.2,-1.1,w+.2,1.1,.06);return m
# ---- the throne hall's double terrace
def turf(m,x0,z0,x1,z1,y,rg,amp=.05,seg=.9): # grassy earth over old paving
    if m.lod:m.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],TURF,seg=5);return
    X=np.linspace(x0,x1,max(2,int((x1-x0)/seg)+1));Z=np.linspace(z0,z1,max(2,int((z1-z0)/seg)+1));k=rg.uniform(0,6,4);G=np.stack([np.stack([np.full(len(Z),x),y+amp*(np.sin(x*1.3+k[0])*np.sin(Z*1.1+k[1])+.6*np.sin(x*2.9+k[2]+Z*2.3)),Z],-1) for x in X],0);m.grid(G,G[...,[0,2]]/3,TURF,flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
def noise(k):return lambda x,z:math.sin(x*.31+k)*math.sin(z*.27+k*1.7)+.6*math.sin(x*.73+z*.51+k*2.3)
def scatter_slabs(m,x0,z0,x1,z1,y,rg,keep=.0,sz=1.1,k=1.,buf=None,holes=()): # what is left of a stone floor: patches where the noise is high
    if m.lod:return
    f=noise(k);b=buf or nb_();z=z0
    while z<z1-.3:
        h=rg.uniform(.85,1.25)*sz;x=x0-rg.uniform(0,.8)
        while x<x1:
            w=rg.uniform(.9,1.8)*sz;a,c,d,e=max(x,x0)+.02,min(x+w,x1)-.02,z+.02,min(z+h,z1)-.02;x+=w
            if c-a<.3 or f((a+c)/2,(d+e)/2)<keep+rg.normal(0,.25) or any(a<q[2] and c>q[0] and d<q[3] and e>q[1] for q in holes):continue
            j=lambda:rg.normal(0,.02);slab(m,np.array([(a+j(),e+j()),(c+j(),e+j()),(c+j(),d+j()),(a+j(),d+j())])[::-1] if 0 else np.array([(a+j(),d+j()),(c+j(),d+j()),(c+j(),e+j()),(a+j(),e+j())]),y+rg.normal(.02,.018),rg,rg.choice([ST,OLD,'#a6a08f']),th=.14,bev=.022,buf=b)
        z+=h
    if buf is None and b['k']:flush(m,b)
def rim(m,x0,x1,h,z,rg,gaps=()): # terrace face: moulded coping over two courses; gaps: where the coping has slipped off
    if m.lod:m.box(x0,-.8,z-.5,x1,h,z,(GRAN,ST),0,4);return
    H=lambda x:-9 if any(a<x<b for a,b in gaps) else 9
    crs(m,x0,x1,h-.26,h,z+.07,rg,H,1.3,2.3,.75,ST,.015);crs(m,x0,x1,h*.36,h-.26,z,rg,None,1.0,1.9,.5);crs(m,x0,x1,-.05,h*.36,z+.02,rg,None,1.0,1.9,.5,OLD);crs(m,x0,x1,-.8,-.05,z+.06,rg,None,1.,2.,.5,'#a9a394')
def ustairs(m,w,h,rg,royal=False,run=.36,miss=.06): # worn steps with settled stones
    n=max(3,int(round(h/.21)));r=h/n;cw=1.7 if royal else 0
    for i in range(n-1):
        y=h-(i+1)*r;z=(i+1)*run
        for a,b in(((-w/2,-cw/2),(cw/2,w/2)) if royal else((-w/2,w/2),)):
            if m.lod:m.box(a,-.4,z-run-.05,b,y,z,(GRAN,ST),0,3)
            else:crs(m,a,b,y-r-(.3 if i==n-2 else 0),y-rg.uniform(0,.012),z,rg,None,1.1,2.1,run+.12,ST,.02)
        m.floor(-w/2,-.1,w/2,z,y)
    L=(n-1)*run;P=[(-.05,-.4),(L+.2,-.4),(L+.2,.14),(.12,h+.04),(-.05,h+.04)]
    for sg in(((w/2+.15),-(w/2+.15)) if not royal else (w/2+.15,-(w/2+.15),cw/2-.06,-(cw/2-.06))):m.push(sg,0,0,-PI/2);m.poly(P,.28 if abs(sg)>cw else .12,(GRAN,OLD),.022);m.pop();m.solid(sg-.14,-.05,sg+.14,L+.16,-1,h) if abs(sg)>cw else None
    if royal:a=np.array([0,h+.0,-.02]);b=np.array([0,.06,L+.06]);x=np.array([cw/2-.1,0,0]);art(m,b-x,b+x,a+x,a-x,'dap',tint='#b9b2a2',seg=.5)
    weeds(m,[(rg.uniform(-w/2,w/2),h-(int(z/run)+1)*r,int(z/run)*run+run*.05+.02) for z in rg.uniform(0,max(.1,L-.3),int(w*5))],(.4,.9)) if not m.lod else None
def ter(lod): # Geunjeongjeon: two terraces, the floor of the hall and its column stones, stone dogs at the southern corners
    m=Mesh(810,lod);rg=m.rg;h1,h2=1.25,1.20;a=(-27.4,-26.,27.4,30.);b=(-22.4,-20.8,22.4,24.);B_=h1+h2
    for (x0,z0,x1,z1),y0,h in((a,0,h1),(b,h1,h2)):
        m.push(0,y0,0)
        for ang,p,q,o in((0,x0,x1,z1),(PI,-x1,-x0,-z0),(PI/2,-z1,-z0,x1),(-PI/2,z0,z1,-x0)):
            m.push(0,0,0,ang);g=[] if ang==0 else [(c,c+rg.uniform(1.5,3.)) for c in rg.uniform(p+3,q-5,3)];rim(m,p,q,h,o,rg,g);m.pop()
            if not lod:
                for c,d in g:m.push(0,0,0,ang);m.push((c+d)/2,.05,o+rg.uniform(.5,1.),rg.normal(0,.3),rg.normal(0,.2),rg.normal(0,.06));m.box(-(d-c)/2+.2,-.12,-.36,(d-c)/2-.2,.14,.36,(GRAN,OLD),.03,1.,ax=0);m.pop();m.pop()
        m.pop();y=y0+h
        inn=b if y0==0 else(-16.9,-11.9,16.9,11.9)
        for r in((x0+.3,z0+.3,x1-.3,inn[1]),(x0+.3,inn[3],x1-.3,z1-.3),(x0+.3,inn[1],inn[0],inn[3]),(inn[2],inn[1],x1-.3,inn[3])):turf(m,*r,y-.05,rg)
        m.floor(x0,z0,x1,z1,y);scatter_slabs(m,x0+.5,z0+.5,x1-.5,z1-.5,y,rg,-.15,1.15,3.1+y0,holes=(inn,))
        if not lod:
            n=1500 if y0==0 else 1400;P=np.c_[rg.uniform(x0+.4,x1-.4,n),np.full(n,y-.05),rg.uniform(z0+.4,z1-.4,n)];f=noise(3.1+y0);k=np.array([not(inn[0]-.1<p[0]<inn[2]+.1 and inn[1]-.1<p[2]<inn[3]+.1) and f(p[0],p[2])<.35 for p in P]);weeds(m,P[k],(.6,1.6));O=P[k][:16];rowof(m,BUS(),O,(.4,1.))
        for ang,w,o,ry,q in((0,7.2,z1,True,0),(PI,4.6,-z0,False,0),(PI/2,3.6,x1,False,-1.),(-PI/2,3.6,-x0,False,1.)):m.push(0,y0,0,ang);m.push(q,0,o+.07);ustairs(m,w,h,rg,ry);m.pop();m.pop()
    # floor of the hall
    m.push(0,B_,0);x,z=16.9,11.9
    for ang,L,o in((0,x,z),(PI,x,z),(PI/2,z,x),(-PI/2,z,x)):m.push(0,0,0,ang);(m.box(-L,-.5,o-.5,L,.42,o,(GRAN,ST),0,4) if lod else crs(m,-L,L,-.05,.42,o,rg,None,1.2,2.2,.6,ST,.012));m.pop()
    turf(m,-x+.5,-z+.5,x-.5,z-.5,.38,rg,.04);m.floor(-x,-z,x,z,.42);X=[-14.6,-9.6,-3.5,3.5,9.6,14.6];Z=[-9.9,-5.9,-2.,2.,5.9,9.9]
    if not lod:
        f=noise(5.5);bf=nb_() # square floor tiles that are left, in patches
        for i in range(74):
            for j in range(50):
                u,v=-15.9+i*.43,-10.8+j*.43
                if f(u,v)>.75+rg.normal(0,.15):t=rg.normal(0,.05);c,s=math.cos(t)*.205,math.sin(t)*.205;slab(m,np.array([(u-c+s,v-c-s),(u+c+s,v-c+s),(u+c-s,v+c+s),(u-c-s,v+c-s)]),.44+rg.normal(0,.008),rg,rg.choice(['#77787a','#6b6c70','#868583']),th=.05,bev=.008,buf=bf)
        flush(m,bf);weeds(m,[(u,.38,v) for u,v in zip(rg.uniform(-x+.6,x-.6,1100),rg.uniform(-z+.6,z-.6,1100)) if f(u,v)<.7],(.6,1.5));rowof(m,BUS(),[(rg.uniform(-15,15),.38,rg.uniform(-10,10)) for _ in range(14)],(.4,1.))
    for i,u in enumerate(X):
        for j,v in enumerate(Z):
            if rg.random()<.07:continue
            big=.62 if 0<i<5 and 0<j<5 else .54;t=rg.random();m.push(u+rg.normal(0,.03),.44,v+rg.normal(0,.03),rg.normal(0,.06)+(.5 if t<.06 else 0),rg.normal(0,.07) if t<.16 else 0);cstone(m,big,rg);m.pop();m.solid(u-big,v-big,u+big,v+big,-1,.5)
    for z_ in(z,):
        for u in(0,-6.5,6.5):m.push(u,0,z_);[m.box(-1.6,-.05,.0+i*.36-.05,1.6,.28-i*.14,.36+i*.36,(GRAN,ST),.02,.8,ax=0) for i in range(2)];m.floor(-1.6,0,1.6,.72,.2);m.pop()
    m.pop()
    for s in(1,-1): # stones set across the corners, a dog on each
        m.push(s*27.35,h1,29.95,s*PI/4);m.box(-.55,-1.3,-1.2,.55,.02,.75,(GRAN,OLD),.03,.7);m.push(0,.06,-.14);dog(m,s,s<0,1.);m.pop();m.pop()
    return m
def cor_strip(lod,seed,L=10.): # footing of a gallery: two rows of column stones between low kerbs, grown over
    m=Mesh(seed,lod);rg=m.rg;D=2.9
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);H=lambda x:-9 if rg.random()<.12 else 9;(m.box(-L/2,-.9,D-.4,L/2,.30,D,(GRAN,OLD),0,4) if lod else (crs(m,-L/2,L/2,.0,.30,D,rg,H,.9,1.8,.45,OLD,.03),crs(m,-L/2,L/2,-.9,.0,D+.03,rg,None,.9,1.8,.45,DRK,.03)));m.pop()
    turf(m,-L/2,-D+.3,L/2,D-.3,.26,rg);m.floor(-L/2,-D,L/2,D,.30)
    for i in range(3):
        for v in(-2.1,2.1):
            if rg.random()<.16:continue
            m.push(-L/2+L*(i+.5)/3+rg.normal(0,.05),.34,v+rg.normal(0,.05),rg.normal(0,.15),rg.normal(0,.04));cstone(m,.36,rg);m.pop()
    n=130;weeds(m,np.c_[rg.uniform(-L/2,L/2,n),np.full(n,.26),rg.uniform(-D+.2,D-.2,n)],(.7,1.6));heap(m,-L/2,L/2,-D-1.,D+1.,4,.05,(.14,.34));rowof(m,BUS(),[(rg.uniform(-4.5,4.5),.26,rg.uniform(-2,2)) for _ in range(2)],(.5,1.));return m
def plat(lod,seed,X,Z,b,out=1.7,steps=(('F',0,3.4),),loss=.12): # platform of a vanished hall
    m=Mesh(seed,lod);rg=m.rg;px,pz=X[-1]+out,Z[-1]+out
    for ang,L,o in((0,px,pz),(PI,px,pz),(PI/2,pz,px),(-PI/2,pz,px)):
        m.push(0,0,0,ang);c=rg.uniform(-L+2,L-4);H=lambda x:-9 if c<x<c+2.2 and ang else 9;(m.box(-L,-.9,o-.5,L,b,o,(GRAN,ST),0,4) if lod else (crs(m,-L,L,b-.24,b,o+.05,rg,H,1.1,2.1,.6),crs(m,-L,L,-.02,b-.24,o,rg,None,.9,1.7,.45,OLD),crs(m,-L,L,-.9,-.02,o+.03,rg,None,.9,1.7,.45,DRK)));m.pop()
    turf(m,-px+.45,-pz+.45,px-.45,pz-.45,b-.05,rg);m.floor(-px,-pz,px,pz,b);scatter_slabs(m,-px+.45,-pz+.45,px-.45,pz-.45,b,rg,.25,.9,seed*.37,holes=((X[0]-.5,Z[0]-.5,X[-1]+.5,Z[-1]+.5),))
    for sd,q,w in steps:m.push(0,0,0,YAW[sd]);m.push(q,0,pz if sd in'FB' else px);ustairs(m,w,b,rg);m.pop();m.pop()
    for u in X:
        for v in Z:
            if rg.random()<loss:continue
            t=rg.random();m.push(u+rg.normal(0,.04),b+.03,v+rg.normal(0,.04),rg.normal(0,.08),rg.normal(0,.08) if t<.2 else 0);cstone(m,.42,rg);m.pop()
    if not lod:
        n=int(px*pz*4.5);weeds(m,np.c_[rg.uniform(-px+.5,px-.5,n),np.full(n,b-.05),rg.uniform(-pz+.5,pz-.5,n)],(.7,1.7));rowof(m,BUS(),[(rg.uniform(-px+1,px-1),b-.05,rg.uniform(-pz+1,pz-1)) for _ in range(int(px*pz/9))],(.5,1.2));heap(m,-px,px,pz+.2,pz+1.4,6,.08,(.14,.32))
        for _ in range(14):x,z=rg.uniform(-px,px),rg.uniform(-pz,pz);m.push(x,b-.0,z,rg.uniform(0,6),rg.normal(0,.15));m.box(-.13,-.02,-.16,.13,.022,.16,(CLAY,'#77787a'),.012,.4);m.pop()
    return m
# ---- the pond, its islets and the stone pillars of Gyeonghoeru
PW,PD_=126.,112.;TX,TZ,TW,TD=33.9,-2.7,43.,38.;IS=[(-36.,-23.,19.,16.),(-36.,21.,19.,16.)];WL=-1.05
def bank(m,L,o,rg,h=.12,gone=.05,dep=2.6): # retaining wall facing +z at distance o
    if m.lod:m.box(-L,-dep,o-.6,L,h,o,(GRAN,ST),0,6);return
    H=lambda x:-9 if rg.random()<gone else 9;n=4;y=h-.28;crs(m,-L-.3,L+.3,y,h,o+.05,rg,H,1.3,2.4,.7,ST,.03,'');k=(y+dep-.6)/n
    for i in range(n):crs(m,-L,L,y-k,y,o+rg.normal(0,.01),rg,None,1.1,2.2,.5,ST if i<1 else OLD if i<2 else DRK,.03);y-=k
def pnd(lod): # the square pond with its two pine-grown islets
    m=Mesh(820,lod);rg=m.rg
    for ang,L,o in((0,PW/2,PD_/2),(PI,PW/2,PD_/2),(PI/2,PD_/2,PW/2),(-PI/2,PD_/2,PW/2)):
        m.push(0,0,-o,0) if ang==0 else m.push(*(0,0,o) if ang==PI else (-o,0,0) if ang==PI/2 else (o,0,0),ang);bank(m,L,0,rg,.12);m.pop()
    m.quad([-PW/2,WL,PD_/2],[PW/2,WL,PD_/2],[PW/2,WL,-PD_/2],[-PW/2,WL,-PD_/2],(GLAZE,'#1c2c25'),seg=1.6 if not lod else 14)
    for i,(x,z,w,d) in enumerate(IS):
        m.push(x,0,z)
        for ang,L,o in((0,w/2,d/2),(PI,w/2,d/2),(PI/2,d/2,w/2),(-PI/2,d/2,w/2)):m.push(0,0,0,ang);bank(m,L,o,rg,-.05,.12);m.pop()
        X=np.linspace(-w/2+.3,w/2-.3,15 if not lod else 4);Z=np.linspace(-d/2+.3,d/2-.3,13 if not lod else 4);G=np.stack([np.stack([np.full(len(Z),a),-.08+.95*np.cos(a/w*PI)*np.cos(Z/d*PI),Z],-1) for a in X],0);m.grid(G,G[...,[0,2]]/2.5,TURF,flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
        if not lod:
            hh=lambda a,b:-.10+.95*math.cos(a/w*PI)*math.cos(b/d*PI);O=[(a,hh(a,b),b) for a,b in zip(rg.uniform(-w/2+.4,w/2-.4,900),rg.uniform(-d/2+.4,d/2-.4,900))];weeds(m,O,(.7,1.8));rowof(m,BUS(),O[:22],(.6,1.5))
        m.pop()
    # water plants: lotus in drifts, prickly waterlily lying flat between them
    if not lod:
        A=[(-10,-40,9,6),(-50,-2,7,10),(8,42,12,6),(-14,40,8,6),(50,42,7,7),(-55,-46,5,6),(-8,4,6,8)];O=[]
        for x,z,a,b in A:
            for _ in range(int(a*b*6.5)):
                u,v=x+rg.normal(0,a),z+rg.normal(0,b)
                if abs(u)<PW/2-.6 and abs(v)<PD_/2-.6 and not any(abs(u-p)<w/2+.6 and abs(v-q)<d/2+.6 for p,q,w,d in IS+[(TX,TZ,TW,TD),(TX+TW/2+4,TZ,10,34)]):O.append((u,WL,v))
        lotus_(m,O,.35,.42)
        def gor(q): # round floating leaf with raised veins
            a=np.linspace(0,2*PI,17);r=np.array([0,.35,.72,.97,1.]);G=np.stack([np.stack([np.sin(a)*k,.012+.02*np.sin(a*8)*(k>.3)*(k<.99)+(.03 if k==1. else 0)+0*a,np.cos(a)*k],-1) for k in r],1);q.grid(G,G[...,[0,2]],(CLOTH,'#5d7a44'),flip=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0)
        Q=[]
        for x,z in((-30,-2),(4,-44),(-52,20),(30,44),(-4,20)):
            for _ in range(26):
                u,v=x+rg.normal(0,5),z+rg.normal(0,4);s=rg.uniform(.35,.85)
                if abs(u)<PW/2-1 and abs(v)<PD_/2-1 and not any(abs(u-p)<w/2+1 and abs(v-q)<d/2+1 for p,q,w,d in IS+[(TX,TZ,TW,TD),(TX+TW/2+4,TZ,10,34)]) and all(math.hypot(u-c[0],v-c[2])>(s+c[3])*.95 for c in Q):Q.append((u,WL+.01,v,s))
        m.scatter(proto(gor,'gorgon'),np.array([rotm(rg.uniform(0,6.28))*c[3] for c in Q]),np.array([c[:3] for c in Q]),tint=.18)
    # keep walkers out of the water, except on the way to the terrace
    x0,x1,z0,z1=TX-TW/2,TX+TW/2,TZ-TD/2,TZ+TD/2;z=[b for b in BR_]
    m.solid(-PW/2,-PD_/2,x0,PD_/2,-4,.9);m.solid(x0,-PD_/2,PW/2,z0,-4,.9);m.solid(x0,z1,PW/2,PD_/2,-4,.9);m.solid(x1,z0,PW/2,TZ-1.25,-4,.9);m.solid(x1,TZ+1.25,PW/2,z1,-4,.9);return m
BR_=[-12.8,0.,12.8]
def dragon(m,h,r,rg,sq=False): # relief: a dragon winding up through clouds
    g=(GRAN,lin('#c9c2b4')*rg.uniform(.85,1.05));t=np.linspace(0,1,104);a0=rg.uniform(0,6.28);tr=2.15 if h>3 else 1.1;a=a0+t*tr*2*PI;y=.45+t*(h-1.15);y=y+.07*np.sin(t*22)
    R=lambda a,y:(r*(1.0-.05*y/h)) if not sq else (r*(1-.03*y/h))/np.maximum(np.abs(np.cos(a)),np.abs(np.sin(a)))
    if sq:rr=np.minimum(R(a,y),r*1.30)
    else:rr=R(a,y)
    P=np.c_[np.sin(a)*rr,y,np.cos(a)*rr];w=.034+.082*np.sin(np.clip(t*1.12+.03,0,1)*PI)**.6;m.tube(P*[.985,1,.985],w*(1+.07*np.sin(t*330)),g,8,cap=True)
    F_=P*[1.055,1,1.055]+np.c_[0*t,w*.80,0*t];m.tube(F_,.012+.026*(np.abs(((t*46)%1)-.5)*2)*np.sin(np.clip(t+.02,0,1)*PI)**.4,g,4,cap=True)
    k=len(t)-1;e=P[k];d=np.array([math.sin(a[k]),0,math.cos(a[k])]);sd=np.array([d[2],0,-d[0]]);yaw=math.atan2(sd[0],sd[2])
    m.push(e[0]+d[0]*.03,e[1]+.05,e[2]+d[2]*.03,yaw);m.lathe([(0,.17),(.09,.14),(.135,.03),(.115,-.08),(0,-.13)],g,9);m.box(-.075,-.055,.02,.075,.065,.29,g,.035);m.box(-.06,-.115,.02,.06,-.065,.22,g,.02);[m.tube([[s*.05,.12,.05],[s*.085,.13,.12]],[.03,.018],g,6) for s in(1,-1)];[m.tube([[s*.045,.07,-.02],[s*.07,.17,-.10],[s*.05,.25,-.20]],[.018,.013,.006],g,5) for s in(1,-1)];[m.tube([[s*.05,.0,.20],[s*.12,.04,.27],[s*.13,-.08,.36]],.007,g,4) for s in(1,-1)];m.pop()
    for q in(.22,.40,.62,.80): # clawed legs
        i=int(q*k);p=P[i];aa=a[i]+.16;c=rr[i];u=lambda an,yy,o=.02:[math.sin(an)*(c+o),yy,math.cos(an)*(c+o)];s=1 if q in(.22,.62) else -1;m.tube([u(a[i],y[i]),u(aa+.12,y[i]+s*.13),u(aa+.30,y[i]+s*.10)],[.038,.030,.022],g,5);[m.tube([u(aa+.30,y[i]+s*.10),u(aa+.42,y[i]+s*.10+z)],[.013,.005],g,4) for z in(-.06,0,.06)]
    for _ in range(12 if h>3 else 4): # clouds: a long streak that curls in at one end
        an,yy=rg.uniform(0,6.28),rg.uniform(.45,h-.35);c=min(float(R(np.array(an),yy)),r*1.3);s=rg.uniform(.07,.12);f=rg.choice([1,-1]);q=np.linspace(0,1,17);cu=PI/2-q*2.3*PI;ra=s*(1-.72*q);T_=np.linspace(-rg.uniform(4.2,6.5),-.45,7)*s
        X=f*np.r_[T_,np.cos(cu)*ra];Y=np.r_[s*(.95+.16*np.sin(T_/s*1.7)),np.sin(cu)*ra];an2=an+X/r;m.tube(np.c_[np.sin(an2)*(c-.004),yy+Y,np.cos(an2)*(c-.004)],np.r_[np.linspace(.006,.026,7),np.linspace(.027,.016,17)],g,5)
def pillar(m,h,sq,rg,broken=False):
    c=(GRAN,lin(ST)*rg.uniform(.78,1.02));r0=.43;m.box(-.72,-.35,-.72,.72,.10,.72,(GRAN,OLD),.05,.7)
    if sq:
        n=1 if m.lod else 6;Y=np.linspace(.08,h-(.36 if broken else 0),n+1);F=lambda y:r0*(1-.12*y/4.7)
        for a in range(4):
            m.push(0,0,0,a*PI/2);K=np.array([[[x*F(y),y,F(y)*(1. if abs(x)<.95 else .955)] for x in(-1,-.9,0,.9,1)] for y in Y]);m.grid(np.transpose(K,(1,0,2)),np.transpose(K,(1,0,2))[...,[0,1]]/1.5,c);m.pop()
        T=F(h)
    else:m.lathe([(r0*(1-.14*y/4.7),y) for y in(np.linspace(h-(.36 if broken else 0),.08,7) if not m.lod else [h-(.36 if broken else 0),.08])],c,22 if not m.lod else 7);T=r0*(1-.14*h/4.7)
    if broken: # snapped off: a slanting, rough top
        an=np.linspace(0,2*PI,25 if not m.lod else 9);sq_=(1/np.maximum(np.abs(np.cos(an)),np.abs(np.sin(an)))) if sq else np.ones(len(an));k0=rg.uniform(0,6.28);J_=lambda r,a:h+.26*r*np.cos(a-k0)+(0 if m.lod else rg.normal(0,.03,len(a)))*(r>0);G=np.stack([np.stack([np.sin(an)*sq_*T*r*1.003,(J_(r,an) if k<4 else 0*an+h-.42),np.cos(an)*sq_*T*r*1.003],-1) for k,r in enumerate((0,.4,.75,.97,1.))],1);G[-1]=G[0];m.grid(G,G[...,[0,2]]+G[...,[1,1]]*.7,(GRAN,'#d2ccbf'),flip=np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0)
    else:m.box(-T-.01,h-.04,-T-.01,T+.01,h,T+.01,c,.02) if sq else m.lathe([(0,h+.002),(T,h+.002),(T+.002,h-.03)],c,22 if not m.lod else 7);(m.box(-.10,h-.01,-.10,.10,h+.004,.10,(STONE,'#2a2622'),0) if not m.lod else None)
    if not m.lod and h>1.3:dragon(m,h,r0*.985,rg,sq)
    m.solid(-r0-.02,-r0-.02,r0+.02,r0+.02,-2,h)
def twr(lod): # stone terrace of Gyeonghoeru with its forty-eight pillars, eight of them broken, and the bridges
    m=Mesh(821,lod);rg=m.rg;h=.95;w,d=TW/2,TD/2;U=np.linspace(-14.7,14.7,8);V=np.linspace(-12.1,12.1,6)
    for ang,L,o in((0,w,d),(PI,w,d),(PI/2,d,w),(-PI/2,d,w)):m.push(0,0,0,ang);bank(m,L,o,rg,.12,.04);m.pop()
    turf(m,-w+.6,-d+.6,w-.6,d-.6,.06,rg);m.floor(-w,-d,w,d,.12);scatter_slabs(m,-w+.6,-d+.6,w-.6,d-.6,.12,rg,-.35,1.15,7.7,holes=((-17.2,-14.6,17.2,14.6),))
    for ang,L,o in((0,17.2,14.6),(PI,17.2,14.6),(PI/2,14.6,17.2),(-PI/2,14.6,17.2)):m.push(0,0,0,ang);(m.box(-L,-.2,o-.5,L,h,o,(GRAN,ST),0,4) if lod else (crs(m,-L,L,h-.28,h,o+.06,rg,None,1.2,2.2,.7),crs(m,-L,L,.0,h-.28,o,rg,None,1.,1.9,.5,OLD)));m.pop()
    turf(m,-16.8,-14.2,16.8,14.2,h-.06,rg);m.floor(-17.2,-14.6,17.2,14.6,h);scatter_slabs(m,-16.7,-14.1,16.7,14.1,h,rg,-.45,1.05,2.2,holes=[(u-.72,v-.72,u+.72,v+.72) for u in U for v in V])
    for q in BR_:m.push(17.2,.12,q,PI/2);ustairs(m,3.,h-.12,rg);m.pop()
    BK={(0,1):2.1,(2,0):1.2,(3,4):.5,(5,2):2.7,(6,5):1.6,(7,3):.8,(1,3):3.1,(4,5):2.2}
    for i,u in enumerate(U):
        for j,v in enumerate(V):
            sq=i in(0,7) or j in(0,5);k=BK.get((i,j));m.push(u+rg.normal(0,.02),h,v+rg.normal(0,.02),rg.normal(0,.01),rg.normal(0,.004),rg.normal(0,.004));pillar(m,k or 4.62,sq,rg,bool(k));m.pop()
    for (i,j),k in list(BK.items())[:6]: # the lengths that fell
        a=rg.uniform(0,3.1);L=min(3.0,4.4-k);u,v=U[i]+math.sin(a+PI/2)*1.35,V[j]+math.cos(a+PI/2)*1.35;m.push(u,h+.33,v,a);(m.box(-.36,-.36,-L/2,.36,.36,L/2,(GRAN,OLD),.05,.8) if i in(0,7) or j in(0,5) else m.tube([[0,0,-L/2],[0,0,L/2]],.36,(GRAN,OLD),16 if not lod else 7));m.solid(-.4,-L/2,.4,L/2,-1,.7);m.pop()
    n=900;P=np.c_[rg.uniform(-16.7,16.7,n),np.full(n,h-.06),rg.uniform(-14.1,14.1,n)];weeds(m,P,(.6,1.6));n=700;P=np.c_[rg.uniform(-w+.5,w-.5,n),np.full(n,.05),rg.uniform(-d+.5,d-.5,n)];P=P[(np.abs(P[:,0])>17.4)|(np.abs(P[:,2])>14.8)];weeds(m,P,(.7,1.8));rowof(m,BUS(),P[:18],(.6,1.4))
    # three bridges to the east bank: only piers are left of two, the middle one is patched with logs
    G=PW/2-TX-w;S=BR_
    for b,q in enumerate(S):
        m.push(w,0,q)
        for x in(G*.30,G*.70):
            for v in(-1.05,0,1.05):m.box(x-.24,-2.6,v-.24,x+.24,-.42,v+.24,(GRAN,OLD),.03,.7)
            m.box(x-.30,-.42,-1.6,x+.30,-.16,1.6,(GRAN,ST),.03,.9,ax=2)
        if b!=1:
            for x0,x1,ti in(((0,G*.30,0),(G*.72,G,.0)) if b==0 else((0,G*.31,0),)):m.push((x0+x1)/2,-.02,-.5,0,ti);m.box(-(x1-x0)/2,-.13,-1.0,(x1-x0)/2,.12,.6,(GRAN,OLD),.03,1.);m.pop()
            m.push(G*.52,-1.15,.4,.2,0,.42);m.box(-1.6,-.13,-.55,1.6,.13,.55,(GRAN,DRK),.04,1.);m.pop()
        else:
            for x0,x1,zs in((0,G*.30,(-1.5,-.5,.5,1.5)),(G*.70,G,(-1.5,-.5,.5,1.5)),(G*.30,G*.70,(-1.5,-.62))):
                for z0,z1 in zip(zs[:-1],zs[1:]):m.push((x0+x1)/2,rg.normal(0,.012),0);m.box(-(x1-x0)/2+.02,-.16,z0+.02,(x1-x0)/2-.02,.12,z1-.02,(GRAN,lin(ST)*rg.uniform(.75,1.)),.03,1.,ax=0);m.pop()
            for i in range(9):z=-.52+i*.215;m.tube([[G*.27,.02,z],[G*.5,.0,z+rg.normal(0,.02)],[G*.73,.02,z]],[.10,.092,.082],(MAT,'#8a7860'),8 if not lod else 5)
            m.floor(-.3,-1.25,G+.3,1.25,.12)
        m.pop()
    return m
def egr(lod): # white egrets standing in the shallows
    m=Mesh(830,lod);rg=m.rg;c=(CLOTH,'#f2f1ea');k=(CLOTH,'#26261f');n=14 if not lod else 6
    for x,z,a,s,up in((0,0,.6,1.,1),(2.3,.9,2.4,.92,0),(5.6,-1.4,-1.,1.05,1),(-3.1,1.7,3.6,.96,0)):
        m.push(x,WL-.10,z,a);m.jit=.02
        for q in(1,-1):m.tube([[q*.045*s,0,.02],[q*.045*s,.26*s,.03],[q*.04*s,.52*s,-.02]],.008,k,5)
        t=np.linspace(0,1,13);b=np.array([0,.60*s,0]);P=b+np.c_[0*t,.02-.10*(t-.45)*1.2,(.5-t)*.62]*s;m.tube(P,.098*s*np.sin(np.clip(t*.93+.04,0,1)*PI)**.7+.004,c,n,sc=(.82,1.) if 0 else None)
        N=[[0,.60,.24],[0,.70,.34],[0,.80,.28],[0,.92,.22],[0,1.03,.27],[0,1.07,.34]] if up else [[0,.60,.24],[0,.66,.36],[0,.72,.32],[0,.80,.36],[0,.80,.46],[0,.76,.52]]
        m.tube(np.array(smooth3(N))*s,np.linspace(.050,.021,len(smooth3(N)))*s,c,9);h=np.array(N[-1])*s;d=np.array([0,-.05 if up else -.35,1.]);d/=np.linalg.norm(d);m.tube([h-d*.05,h,h+d*.05,h+d*.08],[.012,.030,.024,.012],c,9);m.tube([h+d*.06,h+d*.13,h+d*.22],[.012,.008,.002],(CLOTH,'#2c2a22'),6);[m.tube([[q*.015,.58*s,-.18*s],[q*.03,.50*s,-.40*s]],[.02,.003],c,5) for q in(-1,0,1)];m.pop()
    return m
def smooth3(P,k=2):
    P=np.array(P,float)
    for _ in range(k):Q=[P[0]];[Q.extend((a*.75+b*.25,a*.25+b*.75)) for a,b in zip(P[:-1],P[1:])];Q.append(P[-1]);P=np.array(Q)
    return P
# ---- the stream bridge inside the main gate, beasts on its banks
def yjg(lod): # Yeongjegyo: two arches; its railings long gone
    m=Mesh(831,lod);rg=m.rg;L,W=13.8,10.2;cam=lambda s:.30*(1-(2*s/L)**2);ra=2.15;cs=(-2.8,2.8);yb=-.95;hy=lambda s:cam(s)-.40
    out=[(-L/2-.6,-3.4)]
    for c in cs:t=np.linspace(PI,0,15);out+=[(c-ra,-3.4)]+[(c+math.cos(a)*ra,yb-ra+.5+math.sin(a)*ra) for a in t]+[(c+ra,-3.4)]
    out+=[(L/2+.6,-3.4)]+[(s,hy(s)) for s in np.linspace(L/2+.6,-L/2-.6,13)];m.push(0,0,0,-PI/2);m.poly(out,W-.3,(GRAN,'#b3ac9d'),0);m.pop()
    vs=proto(lambda q:q.poly([(-.272,0),(.272,0),(.330,.50),(-.330,.50)],.5,(GRAN,'#c9c1b2'),.03),'vousg0') if 0 else proto(lambda q:(q.push(0,0,0,PI/2),q.poly([(-.272,0),(.272,0),(.336,.50),(-.336,.50)],.5,(GRAN,'#c9c1b2'),.03),q.pop()),'vousg');O=[];T_=[]
    for sd in(1,-1):
        for c in cs:
            for i in range(12):a=PI*(i+.5)/12;O.append((sd*(W/2-.20),yb-ra+.5+math.sin(a)*ra,c+math.cos(a)*ra));T_.append(rotm(0,PI/2-a)@np.diag([1,1,1.02]))
        P=[[sd*(W/2+.04),hy(s)+.10,s] for s in np.linspace(-L/2-.6,L/2+.6,10)];[m.beam(P[i],P[i+1],.42,.30,(GRAN,ST),bv=.03) for i in range(9)]
        m.push(sd*(W/2-.15),-1.05,0,sd*PI/2);m.box(-.34,-.75,-.1,.34,.05,.16,(GRAN,OLD),.06,.5);m.pop()
    m.scatter(vs,np.array(T_),np.array(O),tint=.14);S_=np.linspace(-L/2-.6,L/2+.6,14)
    for a,b in zip(S_[:-1],S_[1:]):
        x=-W/2+.1
        while x<W/2-.15:
            e=min(W/2-.1,x+rg.uniform(1.1,1.9));e=W/2-.1 if W/2-.1-e<.6 else e;y=(cam(a)+cam(b))/2+(.05 if abs((x+e)/2)<1.4 else 0)+rg.normal(0,.012)
            if rg.random()>.05:m.push((x+e)/2,y-.12,(a+b)/2,rg.normal(0,.008),-math.atan2(cam(b)-cam(a),b-a)+rg.normal(0,.008),rg.normal(0,.008));m.box(-(e-x)/2+.012,-.12,-(b-a)/2+.01,(e-x)/2-.012,.12,(b-a)/2-.01,(GRAN,lin(ST)*rg.uniform(.7,1.05)),.025 if not lod else 0,.8,ax=0,skip='y-');m.pop()
            x=e
        m.floor(-W/2,a,W/2,b,(cam(a)+cam(b))/2+.03)
    m.quad([-W/2+.3,-.30,L/2+.5],[W/2-.3,-.30,L/2+.5],[W/2-.3,-.30,-L/2-.5],[-W/2+.3,-.30,-L/2-.5],(EARTH2,'#6b5e4a'),seg=2)
    weeds(m,[(rg.uniform(-W/2+.2,W/2-.2),cam(z)+.0,z) for z in rg.uniform(-L/2,L/2,150)],(.4,1.1))
    if not lod:
        for sd in(1,-1): # a few rail posts: stumps and one still upright
            for z,h in((-5.6,.22),(-1.9,.95 if sd>0 else .12),(1.9,.18),(5.6,.5)):x=sd*(W/2-.25);m.box(x-.15,cam(z)-.1,z-.15,x+.15,cam(z)+h,z+.15,(GRAN,OLD),.04,.6);m.solid(x-.15,z-.15,x+.15,z+.15,-1,h+.3)
    return m
def rev(lod,seed,b=0,empty=False): # 8 m of stone bank facing the water (+z); b: a beast lies on it
    m=Mesh(seed,lod);rg=m.rg;L=8.
    if lod:m.box(-L/2,-3.,-.7,L/2,.06,0,(GRAN,ST),0,4)
    else:
        H=lambda x:-9 if (not b and rg.random()<.12) else 9;y=.06
        for i,h in enumerate((.30,.44,.44,.46,.5)):crs(m,-L/2,L/2,y-h,y,.05 if i==0 else -.03+.03*i,rg,H if i==0 else None,1.,1.9,.7,ST if i<2 else OLD if i<3 else DRK,.025);y-=h
    turf(m,-L/2,-2.2,L/2,-.6,.03,rg);weeds(m,[(rg.uniform(-L/2,L/2),.03,rg.uniform(-2.,-.5)) for _ in range(60)],(.7,1.6))
    if b or empty:
        m.box(-.62,-.62,-1.7,.62,.12,.42,(GRAN,OLD),.05,.6)
        if b:m.push(0,.15,-.42);beast(m,b);m.pop()
        else:m.box(-.40,.08,-1.3,.40,.135,.20,(GRAN,DRK),.03,.6);heap(m,-.9,.9,-.9,.3,3,.1,(.10,.2),.1)
    return m
# ---- platforms in the grounds
def gan(lod): # Ganuidae, the old observatory platform, bare but for one square stone; dark grooved stones to the west
    m=Mesh(840,lod);rg=m.rg;w,d,h=4.9,3.4,4.3;n=8;hc=h/n
    for ang,L,o in((0,w,d),(PI,w,d),(PI/2,d,w),(-PI/2,d,w)):
        m.push(0,0,0,ang)
        if lod:m.box(-L,-1,o-.6,L,h,o,(GRAN,ST),0,4)
        else:
            for i in range(-2,n):crs(m,-L-.03*(n-i),L+.03*(n-i),i*hc,(i+1)*hc,o+.03*(n-i),rg,None,.9,1.9,.7,ST if i%3 else OLD,.02)
        m.pop()
    turf(m,-w+.4,-d+.4,w-.4,d-.4,h-.04,rg,.03);scatter_slabs(m,-w+.3,-d+.3,w-.3,d-.3,h,rg,-.6,1.,1.4);m.floor(-w,-d,w,d,h);m.solid(-w,-d,w,d,-2,h-.05);m.box(-.55,h-.1,-.5,.55,h+.55,.5,(GRAN,ST),.04,.6);m.solid(-.55,-.5,.55,.5,h-1,h+.6)
    if not lod:
        for x,z,q in((-4.7,3.2,.9),(-1.6,3.2,.35),(1.7,3.2,1.),(4.7,3.2,.5),(4.7,0,1.),(4.7,-3.2,.25),(-4.7,-3.2,1.),(-4.7,0,.6)):m.box(x-.14,h-.1,z-.14,x+.14,h+q,z+.14,(GRAN,OLD),.03,.6);m.solid(x-.14,z-.14,x+.14,z+.14,h-1,h+q)
        m.beam([4.7,h+.72,-.1],[4.7,h+.72,3.1],.18,.18,(GRAN,OLD),bv=.05)
    m.push(0,0,-d-.24,PI);nst=17;r=h/nst;m.floor(-1.1,-.4,1.1,.05,h)
    for i in range(nst-1):y=h-(i+1)*r;z=(i+1)*.31;(m.box(-1.1,-.6,z-.36,1.1,y,z,(GRAN,ST),0,3) if lod else crs(m,-1.1,1.1,y-r-.1,y,z,rg,None,1.1,2.3,.45,ST,.012));m.floor(-1.1,z-.33,1.1,z,y)
    L=(nst-1)*.31
    for s in(1,-1):m.push(s*1.28,0,0,-PI/2);m.poly([(-.05,-.8),(L+.3,-.8),(L+.3,.15),(.3,h+.1),(-.05,h+.1)],.32,(GRAN,OLD),.03);m.pop();[m.solid(s*1.28-.16,L*i/10,s*1.28+.16,L*(i+1)/10,-2,h*(1-(i+1)/10)+.35) for i in range(10)]
    m.pop();weeds(m,[(rg.uniform(-w,w),h,rg.uniform(-d,d)) for _ in range(150)]+[(rg.uniform(-w-.8,w+.8),.03,d+rg.uniform(.3,1.)) for _ in range(60)],(.7,1.6))
    for i in range(6): # black stones with a channel cut along the top
        x=-9.2-(i//3)*1.5+rg.normal(0,.05);z=-3.2+(i%3)*2.05+rg.normal(0,.05);m.push(x,0,z,rg.normal(0,.05),0,rg.normal(0,.02));c=(GRAN,lin('#34343a')*rg.uniform(.85,1.15))
        for a,b in((-.48,-.09),(.09,.48)):m.box(a,-.4,-.95,b,.40,.95,c,.035,.6)
        m.box(-.12,-.4,-.95,.12,.30,.95,c,.01,.8);m.pop();m.solid(x-.5,z-1,x+.5,z+1,-1,.5)
    return m
def iyd(lod): # Ilyeongdae, small platform for a sun and star dial
    m=Mesh(841,lod);rg=m.rg;a=1.5;h=1.75
    for r in range(4):
        m.push(0,0,0,r*PI/2)
        if lod:m.box(-a,-.6,a-.5,a,h,a,(GRAN,ST),0,3)
        else:[crs(m,-a,a,y,y+.42,a+(.06 if y>1.2 else 0),rg,None,.9,1.7,.6,ST,.015) for y in(-.35,.07,.49,.91,1.33)]
        m.pop()
    slabs(m,-a+.1,-a+.1,a-.1,a-.1,h,rg,.8,OLD);m.floor(-a,-a,a,a,h);m.solid(-a,-a,a,a,-1,h-.05);m.box(-.34,h,-.34,.34,h+.72,.34,(GRAN,OLD),.03,.5);m.solid(-.34,-.34,.34,.34,h-1,h+.8);m.push(0,0,a+.06);ustairs(m,1.2,h,rg);m.pop();weeds(m,[(rg.uniform(-a,a),h,rg.uniform(-a,a)) for _ in range(26)]+[(rg.uniform(-2,2),.02,rg.choice([1.8,-1.8])+rg.uniform(-.2,.2)) for _ in range(30)],(.5,1.2));return m
def stl(lod,shut=False): # stele pavilion of the silkworm rite, or a second one kept closed
    P_=(['丁亥','親蠶'],) if not shut else ();m=pav(lod,842+shut,[-1.45,1.45],[-1.45,1.45],t=.55,b=.56,hc=2.75,r=.14,st=lambda s,i:(dict(style='bars',open_=0) if not shut else dict(style='plank')) if s!='F' else (None if not shut else dict(style='plank')),out=.75,figs=0,hr=1.6,big=.65,ov=1.1,steps=(('F',0,1.3),),boards=[],ceil=True)
    m.box(-.78,.5,-.45,.78,.98,.45,(GRAN,'#ddd4c6'),.04,.5);m.box(-.48,.98,-.14,.48,2.56,.14,(GRAN,'#77746e'),.02,.6);m.box(-.62,2.56,-.28,.62,2.90,.28,(GRAN,'#ddd4c6'),.06,.5);m.solid(-.78,-.45,.78,.45,0,2.9)
    if not shut:m.push(0,0,.141);runs(m,'丁亥親蠶',0,1.80,.30,col=(GRAN,'#ece8dc'),vert=True);m.pop()
    return m
# ---- people who stayed: guard house, caretakers, gardens
def rack(m,x,z,b,a=0,n=6): # spears and staves in a stand
    m.push(x,b,z,a);k=(FINE,'#4a2c1c')
    for s in(-.75,.75):m.box(s-.04,0,-.16,s+.04,1.25,.16,k,.01,.6)
    for y in(.35,1.12):m.box(-.8,y,-.05,.8,y+.07,.05,k,.008,.6,ax=0)
    for i in range(n):
        u=-.62+i*1.24/(n-1);m.tube([[u,.02,.10],[u,2.25,-.02]],.016,(FINE,'#8a3a24' if i%2 else '#6a4a30'),6)
        if i%2:m.lathe([(0,.26),(.022,.10),(.030,.06),(.012,.0)],(BRONZE,'#8a8f94'),8,u,2.25,-.02);m.lathe([(0,.0),(.05,-.02),(.065,-.10),(.02,-.03)],(CLOTH,'#a02a20'),8,u,2.24,-.02)
        else:m.lathe([(0,.02),(.018,0)],k,6,u,2.25,-.02)
    m.solid(-.8,-.18,.8,.18,-.5,1.4);m.pop()
def lantern(m,x,y,z):m.lathe([(0,.0),(.10,.0),(.13,.06),(.13,.26),(.10,.32),(0,.32)],(HANJI,'#e8d8a8'),12,x,y,z);m.lathe([(0,.36),(.04,.35),(.11,.32)],(FINE,LACB),10,x,y,z)
def wjs(lod): # office of the guard officer
    X=bay(5,13.4,1.05);f=lambda s,i:(DO if i==1 else D_ if i==0 else None if i==2 else W_ if i==3 else PO) if s=='F' else (W_ if i in(1,3) else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;mats(m,[((X[0]+X[1])/2+.2,-.5),((X[1]+X[2])/2,-.5)],k);sdesk(m,X[1]+.4,Z[0]+1.6,k,PI);Na.seat(m,X[1]+.4,Z[0]+.8,k,0,'#3a4a5a','#8a7a54',1.2,.8);Hs.lampstand(m,X[0]+.6,-1.3,k);Hs.quilt(m,X[0]+.75,k,-.3,PI/2,['#6a7a90','#c8b890'],w=.8);Hs.lampstand(m,X[3]+.5,-1.3,k);Hs.quilt(m,X[4]-.7,k,-.4,PI/2,['#8a6a50','#d0c4a8'],w=.8)
        rack(m,(X[2]+X[3])/2,Z[0]+.45,b);bookrack(m,X[1]+.9,Z[0]+.36,b,0,1.3,1.3) if 0 else None;[Na.jar_(m,X[4]+.6+i*.6,Z[0]+.6,.62,b) for i in range(3)];table(m,X[4]+1.4,.6,b,1.6,.6,.7,'#7a5236');lantern(m,X[4]+1.2,b+.70,.6)
    return pav(lod,850,X,[-2.0,2.0],.42,.72,2.55,.15,f,'gab',.95,1.2,rooms=((X[0],X[2],-2.0,2.0),(X[3],X[4],-2.0,2.0)),inner=(('x',X[2],-2.0,2.0,0),('x',X[3],-2.0,2.0,0)),boards=[(X[2]+.06,-1.92,X[3]-.06,1.92)],steps=(('F',X[1]+1.3,1.6),('F',(X[2]+X[3])/2,2.2)),ceil=False,furn=g)
def sgg(lod): # caretakers' house: two old palace servants live here
    X=bay(4,10.4);f=lambda s,i:(PO if i==0 else D_ if i==1 else None if i==2 else DO) if s=='F' else (W_ if i in(1,3) else V_) if s=='B' else V_
    def g(m,X,Z,b):
        k=b+.013;stove(m,X[0]+1.1,Z[0]+.8,.02+.34,m.rg);[Na.jar_(m,X[0]+.5+i*.5,Z[1]-.5,.5,.36) for i in range(2)];mats(m,[((X[1]+X[2])/2,-.2),((X[3]+X[4])/2,-.2)],k);Hs.quilt(m,X[1]+.7,k,-1.1,0,['#7a8aa0','#c8b890'],w=.8);Hs.lampstand(m,X[2]-.5,-1.2,k);Hs.lampstand(m,X[3]+.5,-1.2,k);Hs.quilt(m,X[4]-.8,k,-1.1,0,['#6a7a60','#d8c8a8'],w=.8);sdesk(m,(X[3]+X[4])/2,Z[0]+1.5,k,PI);chest(m,X[4]-.8,Z[1]-.6,k) if 0 else None
        table(m,(X[2]+X[3])/2,-.9,b,.9,.6,.30,'#6a4028');[m.lathe([(0,.02),(.06,.025),(.085,.07),(.09,.07),(.06,.0),(0,0)],(GLAZE,'#dfe4da'),14,(X[2]+X[3])/2+q,b+.30,-.9+.1*q) for q in(-.25,0,.25)]
    return pav(lod,851,X,[-1.9,1.9],.34,.66,2.4,.14,f,'gab',.85,1.1,rooms=((X[1],X[2],-1.9,1.9),(X[3],X[4],-1.9,1.9)),inner=(('x',X[1],-1.9,1.9,0),('x',X[2],-1.9,1.9,0),('x',X[3],-1.9,1.9,0)),boards=[(X[2]+.06,-1.82,X[3]-.06,1.82)],steps=(('F',(X[2]+X[3])/2,2.0),),ceil=False,furn=g)
def shd(lod): # open shed of the gardeners: tools, baskets, straw
    X=np.linspace(-3.6,3.6,4);f=lambda s,i:None if s=='F' else V_
    def g(m,X,Z,b):
        for i in range(5):u=X[0]+.7+i*.42;m.tube([[u,b,Z[0]+.5],[u+.05,b+1.5,Z[0]+.25]],.017,(FINE,'#8a6a48'),6);m.box(u-.09,b+1.42,Z[0]+.14,u+.13,b+1.60,Z[0]+.30,(BRONZE,'#5a5550'),.01) if i%2 else m.box(u-.02,b+1.42,Z[0]+.1,u+.10,b+1.50,Z[0]+.48,(BRONZE,'#5a5550'),.01)
        for i,(u,v) in enumerate(((X[1]+.6,.3),(X[1]+1.3,-.4),(X[2]+.6,.5),(X[2]+1.4,-.5))):Go.basket(m,u,v,.30,.34,b)
        for i in range(5):m.push(X[3]-.8+(i%2)*.1,b+.16+.24*(i//2),Z[0]+.6+.36*(i%2+i//2*.4),0);m.tube([[-.6,0,0],[.6,0,0]],.15,(MAT,'#c8ac68'),9);m.pop()
    return pav(lod,852,X,[-1.5,1.5],.18,.20,2.25,.12,f,'gab',.6,1.0,boards=[],steps=(),ceil=False,furn=g)
def rwell(lod): # well with a round stone rim
    m=Mesh(853,lod);rg=m.rg;tier(m,-2.,2.,-2.,2.,.18,0,rg,cap=.14);slabs(m,-1.7,-1.7,1.7,1.7,.18,rg,.8,OLD,holes=((-.6,-.6,.6,.6),));m.lathe([(.52,-1.2),(.52,.80),(.56,.86),(.72,.86),(.78,.78),(.80,.15)][::-1],(GRAN,ST),26 if not lod else 10);m.lathe([(0,-.55),(.53,-.55)],(GLAZE,'#141c1c'),16);m.solid(-.78,-.78,.78,.78,-.5,.95);m.lathe([(0,.02),(.13,.02),(.17,.22),(.18,.22),(.14,0),(0,0)],(PLANK,'#9a7650'),14,1.2,.18,.7);return m
def leafp(kind): # young vegetables
    def f(q):
        r=np.random.default_rng(ord(kind));N_=dict(c=11,r=8,l=7)[kind]
        for i in range(N_):
            a=i*2.4+r.uniform(-.2,.2);el=dict(c=.35+.09*i,r=.7,l=1.25)[kind]+r.normal(0,.08);L,w=dict(c=(.25-.008*i,.085),r=(.27,.045),l=(.42,.010))[kind];d=np.array([math.cos(a)*math.cos(el),math.sin(el),math.sin(a)*math.cos(el)]);s=np.array([-math.sin(a),0,math.cos(a)]);t=np.linspace(0,1,5);W=w*np.sin(np.clip(t*.86+.10,0,1)*PI)**.7;C=np.outer(t*L,d)+np.outer(-(t**2)*L*(.32 if kind!='l' else .10),[0,1,0]);G=np.stack([C-W[:,None]*s,C+[0,-.012,0],C+W[:,None]*s],1);n=np.cross(G[1,1]-G[0,1],s);n=n if n[1]>0 else -n;c=dict(c='#7f9c4c',r='#5f8a3e',l='#5c8a4c')[kind];P=G.reshape(-1,3);I=[z for j in range(4) for k in(0,1) for z in([j*3+k,j*3+k+1,j*3+3+k],[j*3+k+1,j*3+4+k,j*3+3+k])];nn=np.tile(n/np.linalg.norm(n),(len(P),1));q.add(np.r_[P,P],np.r_[nn,-nn],np.r_[P[:,[0,2]],P[:,[0,2]]]*2,I+[[a_+15,c_+15,b_+15] for a_,b_,c_ in I],(CLOTH,c))
    return f
def veg(lod,seed,rows): # beds of the palace garden, 12 by 8 m
    m=Mesh(seed,lod);rg=m.rg;W,D=6.,4.;n=len(rows);X=np.linspace(-W,W,49 if not lod else 9);Z=np.linspace(-D,D,n*8+1 if not lod else n*2+1);ph=(Z+D)/(2*D)*n;Y=.02+.15*np.abs(np.sin(ph*PI))**.8*(np.abs(Z)<D);G=np.stack([np.stack([np.full(len(Z),x),(Y+(0 if lod else rg.normal(0,.012,len(Z))))*(1 if abs(x)<W-.1 else .1)-.02,Z],-1) for x in X],0);m.grid(G,G[...,[0,2]]/2.2,(EARTH2,'#6e5a44'),flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[1]<0)
    if not lod:
        for k in'crl':
            O=[]
            for i,r in enumerate(rows):
                if r!=k:continue
                z=-D+(i+.5)*2*D/n;s=dict(c=.40,r=.22,l=.13)[k]
                for x in np.arange(-W+.35,W-.3,s):
                    if rg.random()>.07:O+=[(x+rg.normal(0,.03),.14,z+o+rg.normal(0,.02)) for o in((0,) if k=='c' else(-.11,.11))]
            if O:m.scatter(proto(leafp(k),'veg'+k),np.array([rotm(rg.uniform(0,6.28))*rg.uniform(.75,1.2) for _ in O]),np.array(O),tint=.2)
    return m
def fen(lod,L=6.): # brushwood fence
    m=Mesh(856,lod);rg=m.rg
    if lod:m.quad([-L/2,0,.02],[L/2,0,.02],[L/2,1.1,.02],[-L/2,1.1,.02],(PLANK,'#6b6353'),seg=3);m.quad([L/2,0,-.02],[-L/2,0,-.02],[-L/2,1.1,-.02],[L/2,1.1,-.02],(PLANK,'#6b6353'),seg=3)
    else:
        for x in np.linspace(-L/2,L/2,5):m.tube([[x,-.4,0],[x+.02,1.25,0]],.035,(PLANK,'#5f584c'),7)
        for y in(.35,.85):
            for z in(.03,-.03):m.tube([[-L/2,y,z],[0,y+rg.normal(0,.03),z],[L/2,y,z]],.016,(PLANK,'#716a5a'),5)
        tw=proto(lambda q:[q.tube([[a,0,0],[a+.05*k,.55,.01*k],[a+.12*k,1.15,.03*k]],[.011,.008,.003],(PLANK,'#8a7050'),4) for a,k in((-.09,1),(-.03,-1),(.03,1.4),(.09,-1.2))],'twig');n=int(L/.16);m.scatter(tw,np.array([rotm(0 if i%2 else PI)*rg.uniform(.85,1.1) for i in range(n)]),np.array([(-L/2+.08+i*.16,0,0) for i in range(n)]),tint=.25)
    m.solid(-L/2,-.08,L/2,.08,-1,1.3);return m
def rub(lod,seed,n=16,R=4.2): # loose stones of vanished halls gathered in the grass
    m=Mesh(seed,lod);rg=m.rg
    for i in range(n if not lod else n//2):
        a,r=rg.uniform(0,6.28),R*math.sqrt(rg.random());m.push(math.cos(a)*r,rg.uniform(-.05,.16),math.sin(a)*r*.7,rg.uniform(0,6.28),rg.normal(0,.12),rg.normal(0,.12));t=rg.random()
        if t<.42:cstone(m,rg.uniform(.34,.5),rg)
        elif t<.75:l=rg.uniform(.6,1.3);m.box(-l,-.2,-.24,l,.16,.24,(GRAN,lin(OLD)*rg.uniform(.7,1.05)),.04,.9,ax=0)
        else:m.box(-.45,-.2,-.38,.45,.12,.38,(GRAN,lin(OLD)*rg.uniform(.7,1.05)),.05,.9)
        m.pop()
    weeds(m,[(rg.normal(0,R*.6),.0,rg.normal(0,R*.42)) for _ in range(170)],(.8,1.9));rowof(m,BUS(),[(rg.normal(0,R*.5),0,rg.normal(0,R*.35)) for _ in range(4)],(.6,1.3))
    for _ in range(18 if not lod else 0):m.push(rg.normal(0,R*.5),.02,rg.normal(0,R*.35),rg.uniform(0,6),rg.normal(0,.2));m.box(-.13,-.02,-.17,.13,.025,.17,(CLAY,'#77787a'),.012,.4);m.pop()
    m.solid(-R*.5,-R*.3,R*.5,R*.3,-1,.3) if 0 else None;return m
# ---- what is left of the paved ways, and the paths people wear now
def oldway(seed,z0,z1,cx,cz,lanes=((-2.6,-1.05,.04),(-1.0,1.0,.09),(1.05,2.6,.04)),keep=.1,k=1.): # x,z of the palace frame
    m=Mesh(seed,0);rg=m.rg;b=nb_();f=noise(k)
    for l0,l1,y in lanes:
        z=z0
        while z<z1:
            e=min(z1,z+rg.uniform(.8,1.5))
            if e-z>.3 and f(l0*1.3,z*1.1)>keep-.45+rg.normal(0,.3):j=lambda:rg.normal(0,.025);slab(m,np.array([(l0-cx+j(),z-cz+.02+j()),(l1-cx+j(),z-cz+.02+j()),(l1-cx+j(),e-cz-.02+j()),(l0-cx+j(),e-cz-.02+j())]),y+rg.normal(0,.022),rg,rg.choice([ST,OLD,'#a8a292']),th=.18,bev=.022,buf=b)
            z=e
    flush(m,b);return m
def court(seed,x0,z0,x1,z1,cx,cz,keep=.55,k=2.): # patches of the thin court paving
    m=Mesh(seed,0);rg=m.rg;b=nb_();f=noise(k);z=z0
    while z<z1:
        h=rg.uniform(.8,1.3);x=x0-rg.uniform(0,.8)
        while x<x1:
            w=rg.uniform(.85,1.8);u,v=x+w/2,z+h/2;x+=w
            if abs(u)<3.2 or f(u,v)<keep+rg.normal(0,.2):continue
            g=lambda:rg.uniform(.02,.07);j=lambda:rg.normal(0,.05);a,c,d,e=u-w/2+g()-cx,u+w/2-g()-cx,z+g()-cz,z+h-g()-cz;slab(m,np.array([(a+j(),d+j()),((a+c)/2,d+j()),(c+j(),d+j()),(c+j(),e+j()),((a+c)/2,e+j()),(a+j(),e+j())]),.02+rg.normal(0,.014),rg,rg.choice([ST,OLD,'#a6a08f','#bdb6a6']),th=.12,bev=.03,buf=b)
        z+=h
    flush(m,b);return m
TR=dict( # trodden paths, palace frame: centre and lines
 t1=((10,220),[[(25.5,302),(25.5,284),(20,268),(8,240),(3,205),(1.5,176),(1,146)],[(25.5,284),(36,276),(46,268)],[(1,130),(0,110),(0,96),(0,82),(-1,55),(0,34)]]),
 t2=((-35,-30),[[(-2,33),(-22,34),(-31,26),(-33,0),(-40,-40),(-52,-90),(-62,-120),(-66,-129.7)],[(-52,-90),(-20,-84),(20,-88),(24.5,-84)],[(-33,0),(-55,-30),(-62,-62)]]),
 t3=((-60,-230),[[(-62,-122),(-62,-160),(-70,-195),(-88,-225),(-112,-252),(-128,-276)],[(-62,-170),(-20,-190),(30,-178),(70,-160),(92,-150)]]),
 t4=((95,150),[[(46,268),(62,262),(86,240),(104,214),(112,196)],[(112,196),(112,150),(96,60),(60,20),(34,2)]]))
def rod(lod): # an angler's place on the pond's edge: bamboo rod on a forked stick, float, creel. Water lies toward +z
    m=Mesh(862,lod);b=(MAT,'#b3a26c');P=np.array([[.10,.30,.25],[.10,.62,1.2],[.09,.98,2.4],[.07,1.22,3.5],[.05,1.30,4.3]]);m.tube(P,np.array([.016,.014,.011,.007,.004]),b,6,cap=True)
    m.tube([[.05,1.30,4.3],[.05,.2,4.42],[.05,-1.02,4.5]],[.0022]*3,(CLOTH,'#d8d2c0'),3);m.tube([[.05,-1.06,4.5],[.05,-.98,4.5],[.05,-.90,4.5]],[.006,.017,.004],(CLOTH,'#b0402c'),6,cap=True)
    m.tube([[.10,-.05,.95],[.10,.44,.93]],[.014,.011],(PLANK,'#6a543c'),5);[m.tube([[.10,.43,.93],[.10+q*.06,.56,.93]],[.010,.007],(PLANK,'#6a543c'),5) for q in(1,-1)]
    if not lod:Go.basket(m,.62,-.05,.17,.24,0)
    return m
def tgt(lod): # archery target: painted hide on a wooden frame, with a bank of earth behind it. Seen from +z
    m=Mesh(863,lod);w=(PLANK,'#7b6248')
    for x in(-.95,.95):m.box(x-.05,-.4,-.06,x+.05,2.25,.06,w,.01)
    m.box(-1.05,2.10,-.05,1.05,2.2,.05,w,.01);m.box(-1.0,.35,-.04,1.0,.43,.04,w,.01);X=np.linspace(-.9,.9,9);Y=np.linspace(.46,2.08,8)
    G=np.stack([np.stack([np.full(8,x),Y,.05-.05*np.sin((Y-.46)/1.62*PI)*np.cos(x*1.6)],-1) for x in X],0);m.grid(G,G[...,[0,1]],(CLOTH,'#d9d0ba'),flip=np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[2]<0);H_=G*[-1,1,1]-[0,0,.012];m.grid(H_,H_[...,[0,1]],(CLOTH,'#b9ae96'),flip=np.cross(H_[1,0]-H_[0,0],H_[0,1]-H_[0,0])[2]>0)
    m.box(-.34,1.0,.012,.34,1.66,.055,(CLOTH,'#23211f'),.004);rg=m.rg
    for _ in range(5 if not lod else 0):
        x,y=rg.normal(0,.35),1.25+rg.normal(0,.3);e=np.array([x+rg.normal(0,.05),y+.16+rg.normal(0,.04),.82]);m.tube([[x,y,-.06],e],[.004,.004],(PLANK,'#c0a878'),4);m.box(e[0]-.02,e[1]-.004,e[2]-.13,e[0]+.02,e[1]+.004,e[2]-.02,(CLOTH,'#e6e0d0'),0)
    m.solid(-1.0,-.1,1.0,.1,0,2.2);return m
VEG=lambda s,r:(lambda l:veg(l,s,r))
KIND=dict(gwh=gwh,gcm=gcm,smd=smd,wa=lambda l:pwall(l,804,'a'),wb=lambda l:pwall(l,805,'b'),wc=lambda l:pwall(l,806,'c'),we=lambda l:pwall(l,807,'a',5.),
 ter=ter,cra=lambda l:cor_strip(l,811),crb=lambda l:cor_strip(l,812),
 gjm=lambda l:plat(l,813,[-7.2,-2.6,2.6,7.2],[-3.6,0,3.6],.95,1.6,(('F',0,5.),('B',0,5.)),.08),
 pla=lambda l:plat(l,814,[-8.6,-5.2,-1.75,1.75,5.2,8.6],[-4.2,-1.4,1.4,4.2],.85,1.7,(('F',0,3.4),('F',-5.6,2.),('F',5.6,2.)),.14),
 plb=lambda l:plat(l,815,[-14,-10.4,-6.6,-2.2,2.2,6.6,10.4,14],[-5.2,-2.,2.,5.2],1.0,1.8,(('F',0,4.),('F',-8.5,2.2),('F',8.5,2.2)),.16),
 pnd=pnd,twr=twr,egr=egr,yjg=yjg,rva=lambda l:rev(l,832,3),rvb=lambda l:rev(l,833,8),rvc=lambda l:rev(l,834,0,True),rvd=lambda l:rev(l,835),
 gan=gan,iyd=iyd,stl=stl,stm=lambda l:stl(l,True),chd=lambda l:dan(l,6.4,6.4,.55,843),
 wjs=wjs,sgg=sgg,shd=shd,rwl=rwell,ogg=lambda l:og(l,854,2.4,2.55,.13,None,None,.15,1.4,ov=.55),jar=Na.jang,gwa=lambda l:wal(l,10.,1.95),gwb=lambda l:wal(l,5.,1.95),fen=fen,
 vga=VEG(857,'ccrrccll'),vgb=VEG(858,'rrllccrr'),rod=rod,tgt=tgt,rba=lambda l:rub(l,860),rbb=lambda l:rub(l,861,12,3.4))
PV=dict(oa=lambda l:oldway(870,31.5,84,0,58,k=.7,keep=.15),ob=lambda l:oldway(871,98,170,0,135,k=2.4,keep=.35),oc=lambda l:oldway(872,184,282,0,232,k=4.1,keep=.42),ca=lambda l:court(873,-42,33,42,82,0,58),**{k:(lambda l,k=k:ribbon(int(k[1])+880,TR[k][1],*TR[k][0],.8)) for k in TR})
KIND.update(PV)
PLN={'wjs','sgg','shd','ogg','stl','stm','gwa','gwb'};KP=('wgrass','gvous','vousg','tuft','bush','lotuspad','lotus','gorgon','twig','vegc','vegr','vegl')
BARE={'wjs','sgg','shd','ogg'}
def wood(c): # unpainted timber, darkened by weather
    k=c[:,3]==PAINT;v=c[:,:3].max(1)-c[:,:3].min(1);k&=v>.04;c[k,:3]=np.array(lin('#8a6e52'))*(.72+.55*np.clip(c[k,:3].mean(1)/.16,0,1))[:,None];return c
def build(kind='gwh',lod=0):
    m=KIND[kind](lod)
    if kind not in PLN:return m
    plain(m)
    if kind in BARE:
        for c in m.c+[q[1][3] for q in m.inst]:wood(c)
    for i in range(len(m.c)):m.u[i],m.c[i]=Pl.lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in J.KEEP or pn in KP:continue
        p,n,u,c,t=ar;u,c=Pl.lac(u,c);m.inst[i]=(pn+'_x',(p,n,u,c,t),M,o,cc)
    return m
