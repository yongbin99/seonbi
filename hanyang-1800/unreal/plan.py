"""Where the goods, booths, people, animals, weeds and dirt of the market streets stand: python3 unreal/plan.py  layout.json -> plan.json ([model, x, y, z, turn, slope east, slope south] ...)"""
import collections,json,math,os,pickle,sys,numpy as np
from scipy.spatial import cKDTree
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);sys.path.insert(0,ROOT+'/blend');sys.path.insert(0,HERE);W=os.environ.get('HANYANG_WORK',ROOT+'/work');B=W+'/b/'
L=json.load(open(HERE+'/layout.json'));PI=math.pi
import ground as Gd
def height0(x,z,k=0):
    G=L['ground'][k];n,m=G['nx'],G['nz'];y=np.asarray(G['y'],float).reshape(m,n)/100;i=np.clip((np.asarray(x,float)-G['x0'])/G['d'],0,n-1.001);j=np.clip((np.asarray(z,float)-G['z0'])/G['d'],0,m-1.001);a=i.astype(int);b=j.astype(int);u=i-a;v=j-b
    return y[b,a]*(1-u)*(1-v)+y[b,a+1]*u*(1-v)+y[b+1,a]*(1-u)*v+y[b+1,a+1]*u*v
X0,Z0,X1,Z1,D=-370,-120,690,330,.25;NX,NZ=int((X1-X0)/D),int((Z1-Z0)/D);OCC=np.zeros((NZ,NX),np.uint8) # 1 building, 2 lane kept open, 3 taken
def poly(cx,cz,r,x0,x1,z0,z1,val=None,pad=0,test=False): # cells of a turned box; r as in the page: local (x,z) -> x cos + z sin, -x sin + z cos
    c,s=math.cos(r),math.sin(r);R=max(abs(x0),abs(x1),abs(z0),abs(z1))*1.5+pad+1;i0,i1=max(0,int((cx-R-X0)/D)),min(NX,int((cx+R-X0)/D)+1);j0,j1=max(0,int((cz-R-Z0)/D)),min(NZ,int((cz+R-Z0)/D)+1)
    if i1<=i0 or j1<=j0:return 9 if test else None
    X,Z=np.meshgrid(X0+(np.arange(i0,i1)+.5)*D-cx,Z0+(np.arange(j0,j1)+.5)*D-cz);u=X*c-Z*s;v=X*s+Z*c;m=(u>x0-pad)&(u<x1+pad)&(v>z0-pad)&(v<z1+pad);q=OCC[j0:j1,i0:i1]
    if test:return int(q[m].max()) if m.any() else 0
    q[m]=np.maximum(q[m],val) if val!=3 else 3
_F={}
def foot(k): # outline of what stands between knee and head height
    if k not in _F:
        m=pickle.load(open(B+('M_' if k[:2] in('d_','s_','x_','l_','i_') else '')+k+'.pkl','rb'));p=m[0] if isinstance(m,tuple) else m.arrays()[0]
        if not isinstance(m,tuple):e=m.expand();p=p if e is None else np.concatenate([p,e[0]])
        q=p[(p[:,1]>.15)&(p[:,1]<1.7)];q=q if len(q) else p;_F[k]=[*np.percentile(q[:,0],[.2,99.8]),*np.percentile(q[:,2],[.2,99.8])]
    return _F[k]
def occupancy():
    for h in L['houses']:poly(h[1],h[3],h[4],*foot('H_'+h[0]),1)
    for N,x,y,z,r in L['sites']:
        for k in N:
            if not k.startswith('g_'):poly(x,z,r,*foot('H_h9' if 0 else k),1)

RG=np.random.default_rng(1800);OUT=[];TREAD=[]
_V={}
def solid_at(k): # points spread over the surface of a display between shin and head height
    if k not in _V:
        import touch;p,_,_,_,t=touch.load(('M_' if k[:2] in('d_','s_','x_','l_','i_') else '')+k);a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]];w=np.linalg.norm(np.cross(b-a,c-a),axis=1);r=np.random.default_rng(1);i=r.choice(len(t),60000,p=w/w.sum());u,v=r.random((2,60000,1));f=u+v>1;u=np.where(f,1-u,u);v=np.where(f,1-v,v);q=a[i]+(b[i]-a[i])*u+(c[i]-a[i])*v;q=q[(q[:,1]>.045)&(q[:,1]<1.62)];_V[k]=cKDTree(q[:,[0,2]])
    return _V[k]
def room(k,a,b,R=.27): # the free spot nearest to (a, b) beside, behind or between the goods of a display
    f=foot(k);T=solid_at(k);A,Z=np.meshgrid(np.arange(max(f[0]-.45,a-2.6),min(f[1]+.45,a+2.6),.09),np.arange(max(f[2]-.6,b-1.1),min(f[3]+.3,b+1.1),.09));A=np.r_[a,A.ravel()];Z=np.r_[b,Z.ravel()];d=T.query(np.c_[A,Z])[0];g=np.hypot(A-a,(Z-b)*1.3)+np.maximum(0,R-d)*30;i=int(g.argmin());return float(A[i]),float(Z[i]),float(d[i])
one=lambda f,x,z:float(np.ravel(f(np.array([x]),np.array([z])))[0])
def gy(x,z): # height of the ground a thing stands on, ruts and all
    d=min(float(Gd.near(Gd.JL,np.array([x]),np.array([z]))[2][0]),float(Gd.near(Gd.NL,np.array([x]),np.array([z]))[2][0])+2);return float(Gd.street(np.array([x]),np.array([z]))[0][0]) if d<14.5 else one(Gd.base,x,z)
def slope(x,z):e=1.5;return one(Gd.base,x+e,z)/(2*e)-one(Gd.base,x-e,z)/(2*e),one(Gd.base,x,z+e)/(2*e)-one(Gd.base,x,z-e)/(2*e)
def loc(x,z,r,a,b):c,s=math.cos(r),math.sin(r);return x+a*c+b*s,z-a*s+b*c # a to the right, b to the front
def place(k,x,z,r,pad=.12,lift=0.,tilt=True,force=False,val=3,fit=None):
    f=fit or foot(k)
    if not force and poly(x,z,r,*f,pad=pad,test=True):return False
    poly(x,z,r,*f,val);sx,sz=slope(x,z) if tilt else (0,0);OUT.append([k,round(x,3),round((one(Gd.base,x,z) if tilt else gy(x,z))+lift,3),round(z,3),round(r,4),round(sx,4),round(sz,4)]);return True
# dyes: jacket or robe, trousers or skirt (multiplied onto the cloth of the figure)
DA=dict(yang=[(1,1,1),(.93,.96,1.),(.86,.93,.90),(1,.97,.90),(.80,.88,.95)],por=[(1,1,1),(1.12,1.10,1.06),(.86,.84,.80),(.95,.90,.82),(.7,.72,.74)],wom=[(1,1,1),(1.,.93,.72),(.86,.97,.90),(1,.90,.88),(.72,.80,.92)],sit=[(1,1,1),(.90,.95,.97),(.97,.93,.84)],buy=[(1,1,1),(1.12,1.08,1.02),(.80,.92,.86)],eld=[(1,1,1),(.95,.93,.86)],ser=[(1,1,1),(1.15,1.15,1.12),(.80,.84,.88)],ven=[(1,1,1),(1.05,.95,.80)],was=[(1,1,1),(.93,.97,.90)],lad=[(1,1,1),(.88,.97,.90),(1,.92,.80)],boy=[(1,1,1),(1.05,1.02,.95)],stu=[(1,1,1),(.80,.92,.96)],gua=[(1,1,1)],**dict.fromkeys(('bea','run','spe','lea','cle','ple','war','scr','rid','min','cou'),[(1,1,1),(.94,.95,.97),(1.04,1.02,.98)]),gro=[(1,1,1),(1.15,1.12,1.08),(.85,.86,.86)],**dict.fromkeys(('mon','moh','mop','mor','mow','nov','nun','nup','nuw','nus'),[(1,1,1),(1.10,1.08,1.02),(.86,.86,.86),(.96,.90,.80)]),bow=[(1,1,1),(1.08,1.06,1.02),(.80,.88,.94)],off=[(.60,.075,.075),(.060,.165,.46),(.075,.29,.19)])
DB=dict(por=[(1,1,1),(.88,.87,.84),(1.1,1.08,1.02)],wom=[(1,1,1),(7.4,.95,.36),(9.4,6.5,2.4),(16,7.4,2.7),(7.8,3.8,1.7),(15,6.9,2.4),(7.6,2.2,.5),(5.2,4.1,2.7)],ven=[(1,1,1),(1.1,.85,.7)],was=[(1,1,1),(1.3,1.1,.8)],lad=[(1,1,1),(.28,2.6,3.6),(.5,3.4,1.8)],boy=[(1,1,1),(.85,.86,.88)])
SKN={n:np.array(v) for n,v in dict(por=[(.80,.74,.68),(.70,.62,.55),(.90,.85,.80)],ven=[(.82,.76,.70),(.74,.66,.59),(.92,.87,.82)],ser=[(.86,.80,.74),(.76,.69,.62),(.94,.90,.86)],**dict.fromkeys(('bea','gro','run','ple','bow','mow','moh','nuw'),[(.86,.80,.74),(.76,.69,.62),(.94,.90,.86)]),boy=[(.88,.82,.76),(.80,.73,.66),(.98,.95,.92)]).items()} # sunburnt outdoor workers
PPL=[];TK=[]
def person(k,x,z,r,gap=.34,force=False):
    if not force and (poly(x,z,0,-.22,.22,-.22,.22,test=True) or any(math.hypot(x-a,z-b)<gap*2 for a,b in TK[-400:])):return False
    if not force:poly(x,z,0,-.24,.24,-.24,.24,3) # nothing is set down later where someone stands
    n=k[:3] if k[:4]!='yang' else 'yang';a=DA[n][RG.integers(len(DA[n]))];b=DB.get(n,[(1,1,1)]);b=b[RG.integers(len(b))];TK.append((x,z));PPL.append(['P_'+k,round(x,3),round(gy(x,z)-.015,3),round(z,3),round(r,4),list(a),list(b),list(SKN[n][RG.integers(3)]*RG.uniform(.94,1.06)) if n in SKN else [round(float(v),3) for v in np.array([1,.97,.93])*RG.uniform(.86,1.08)*np.array([1,RG.uniform(.96,1.03),RG.uniform(.92,1.04)])],round(float(np.clip(RG.normal(1,.030),.93,1.07)),3),*idle(k)]);return True
PER=dict(mop=6.5,mor=7.5,abb=7.,nup=6.5,nus=7.5,ple=7.,bow=6.,war=8.,scr=6.5,ponys=7.5,tacks=7.5,sit=6.6,buy=5.6,eld=7.4,ser=6.4,ven=5.0,lad=6.8,was=2.5,stu=6.0,gua=8.,off=7.5,dogs=11.,pig=6.5,hen=8.) # seconds for one loop of someone who stays in place
def idle(k):return [round(1/(PER[k if k in PER else k[:3]]*RG.uniform(.85,1.2)),4),round(float(RG.random()),3)]
def animal(k,x,z,r,dye,size):PPL.append(['A_'+k,round(x,3),round(gy(x,z)-.004,3),round(z,3),round(r,4),list(dye),[1,1,1],[1,1,1],round(size,3),*idle(k)])
pick=lambda *w:(lambda k,v:k[RG.choice(len(k),p=np.array(v,float)/sum(v))])([a for a,_ in w],[b for _,b in w])
# where each trade stood, by the page's east coordinate along Jongno (the bell at 0)
def trade(x,north):
    if x<-268:return [('d_beef',1),('d_wood',1.3),('d_straw',1.2),('d_veg2',1),('d_pot',.7),('d_grain2',.5),('d_mok',1.6),('d_umb',1.3),('d_tofu',.5)] # woodenware by the ministries, umbrellas and torches beside Hyejeonggyo
    if x<-146:return [('d_rice',4),('d_rice2',3.4),('d_rice3',3.6),('d_grain',.6),('d_grain2',.6),('d_straw',.4),('d_salt',.4)] # upper rice shops
    if x<-52:return [('d_fish',4),('d_crab',3.4),('d_dry',2.4),('d_bird',1.8),('d_salt',1),('d_veg',.5)]+([('d_thr',1.6)] if north and x>-100 else []) # fresh fish, pheasant beside it; thread shops by the State Tribunal
    if x<72:return [('d_veg',1.5),('d_fruit',1.4 if north else .9),('d_nut',1),('d_cot',.6),('d_hat',1.7),('d_straw',.7),('d_brass',.8),('d_paper',.5),('d_silk',.5),('d_jew',1.7),('d_shoe',1.8),('d_old',1.7),('d_san',1.6)] # round the bell: vegetables, fruit, spoons, shoes, hats, ornaments, old clothes, sundries
    if x<185:return [('d_pig',1.8),('d_san',1.6),('d_col',1),('d_cot',.8),('d_hat',1),('d_brass',.9),('d_iron',1.1),('d_paper',.9),('d_tob',1.1),('d_malt',1.3),('d_nut',.6),('d_chil',.3)]
    if x<268:return [('d_pot',1.3),('d_straw',1.2),('d_veg2',1),('d_salt',1),('d_iron',.8),('d_wood',.8),('d_dry',.7),('d_tob',.5),('d_malt',.6),('d_shoe',.5),('d_old',.5)]
    if x<330:return [('d_grain',4.5),('d_grain2',4.5),('d_rice2',.8),('d_straw',.4)] # mixed grain, west of the bridge
    if x<440:return [('d_rice',4),('d_rice2',3.4),('d_rice3',3.6),('d_grain',.8),('d_grain2',.5),('d_salt',.4)] # lower rice shops
    return [('d_veg2',1.7),('d_wood',1.3),('d_pot',.9),('d_straw',.8),('d_chil',.9),('d_veg',1.2),('d_mok',1.4),('d_tofu',.7),('d_crab',.5)]
def trade_n(z):
    if z<92:return [('d_silk',1.1),('d_cot',1.6),('d_col',1.6),('d_hat',.8),('d_paper',.9),('d_brass',.6),('d_old',.8),('d_malt',.8)]
    if z<180:return [('d_lac',3),('d_wig',2.2),('d_wad',2.2),('d_bird',1.4),('d_beef',.7),('d_nut',.6),('d_paper',.5)] # Gwangtonggyo: chests and lacquer, false hair, cotton wadding
    return [('d_med',3.4),('d_veg2',.8),('d_pot',.8),('d_wood',.6),('d_tob',.7),('d_iron',.7),('d_dry',.6),('d_straw',.7)] # towards Guriggae: druggists
FOOD=[('d_soup',2),('d_cake',1.8),('d_grid',1.8),('d_wine',1.8),('d_candy',1.1),('d_tofu',1.1)]
SEL=dict(d_rice=(.55,-.72),d_rice2=(2.25,.55),d_grain=(.15,-.95),d_veg2=(-.1,-1.05),d_salt=(.4,-.02),d_wood=(.25,.35),d_pot=(2.3,.4),d_straw=(.25,.6),d_bird=(-.9,-.85),d_cake=(.5,-.72),d_soup=(.35,-1.0),d_wine=(.2,-.12),d_grid=(-.5,-.7),d_candy=(0,-.75),d_beef=(-.4,.05),d_dry=(-.7,.0),d_iron=(0,-.95),d_tob=(0,-.15),d_med=(.6,-.55),d_lac=(1.2,-.1),d_mok=(-.6,-.85),d_shoe=(.4,-.95),d_malt=(.45,-.2),d_wad=(.75,-.45),d_rice3=(.75,.95),d_umb=(.0,-.75),d_old=(-1.0,-.75),d_tofu=(.3,-.45),d_jew=(.2,-.75))
LOW={'d_veg2','d_salt','d_chil','d_straw','d_rice2','d_wood','d_jew','d_wad','d_rice3'}
TIGHT=[]
def staff(k,x,z,r,busy): # someone behind the goods, people in front
    a,b=SEL.get(k,(RG.uniform(-.7,.7),-.80));a,b,free=room(k,a,b);px,pz=loc(x,z,r,a,b)
    TIGHT.append((k,round(free,2)))
    if k in LOW and RG.random()<.7:person(pick(('sit0',1)),px,pz,r+RG.normal(0,.15),.2,True)
    else:person(pick(('ser0',4),('ven0',4.8),('buy0',.6)),px,pz,r+RG.normal(0,.2),.2,True)
    n=RG.poisson(busy);T=solid_at(k)
    for _ in range(min(n,5)):u=RG.uniform(-1.9,1.9);w=T.data[np.abs(T.data[:,0]-u)<.32,1];px,pz=loc(x,z,r,u,(w.max() if len(w) else 0)+RG.uniform(.34,.9));person(pick(('buy0',4.4),('ser0',3.),('eld0',.9),('ven0',1.5),('lad0',1.4),('stu0',.8)),px,pz,r+PI+RG.normal(0,.45))
def row(line,D,front,trades,cen,food,lo=0,hi=None):
    n=len(line);hi=hi or n;d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None];at=lambda i,t:(line[i,0]-d[i,1]*t,line[i,1]+d[i,0]*t)
    for s in(-1,1): # -1: left hand of the way (north of Jongno)
        face=lambda i:math.atan2(d[i,1]*s,-d[i,0]*s) # looking at the middle of the street
        i=lo+int(RG.uniform(0,6))
        while i<hi-6: # goods before the shops, on the street side of the ditch
            k=pick(*trades(i,s));w=(foot(k)[1]-foot(k)[0])/2;c=min(hi-1,i+int(w*2)+1);x,z=at(c,s*(D-1.28));r=face(c)+RG.normal(0,.06)
            if place(k,x,z,r,lift=.005):
                staff(k,x,z,r,1.7);i=c+int(w*2)+int(RG.uniform(0,2.6) if RG.random()<.72 else RG.uniform(2.5,7));q=RG.uniform(-1.5,1.5);px,pz=at(min(n-1,max(0,c+int(q*2))),s*D);OUT.append(['x_slab' if RG.random()<.4 else 'x_plank',round(px,3),round(one(Gd.base,px,pz)+.0,3),round(pz,3),round(r+RG.normal(0,.06),4),0,0])
                if RG.random()<.62: # some of it stands out in the road
                    a=foot(k);px,pz=loc(x,z,r,RG.uniform(-1.7,1.7),a[3]+.62);place(SPILL(k),px,pz,r+RG.normal(0,.25),.03,tilt=True)
            else:i+=2
        i=lo+int(RG.uniform(0,5))
        while front and i<hi-4: # against the fronts
            k=pick(('x_crate',1.6),('x_jpot',.5),('x_jbas',.5),('x_jsak',.6),('x_jveg',.6),('x_dry',.8),*[(f's_{q}',.7) for q in range(8)]);x,z=at(i,s*(front-.62));r=face(i)+RG.normal(0,.06)
            if RG.random()<.68 and place(k,x,z,r,.02):
                if RG.random()<.35:person(pick(('sit0',2),('ser0',.6)),*loc(x,z,r,1.05,.05),r)
            i+=int(RG.uniform(5,11))
        i=lo+int(RG.uniform(0,12))
        while i<hi-8: # booths out in the road
            q=food(i,s)
            if RG.random()<q[0]:
                k=pick(*(FOOD if RG.random()<q[1] else trades(i,s)));w=(foot(k)[1]-foot(k)[0])/2;x,z=at(min(hi-1,i+int(w*2)),s*cen);r=face(i)+(0 if RG.random()<.62 else PI)+RG.normal(0,.05)
                if place(k,x,z,r,.1):staff(k,x,z,r,2.3);i+=int(w*4+RG.uniform(1,5));continue
            i+=int(RG.uniform(3,9))
def SPILL(k):return {'d_veg':'s_0','d_veg2':'s_6','d_fruit':pick(('s_1',1),('s_5',1.4)),'d_fish':'s_2','d_dry':'s_2','d_straw':'s_3','d_pot':'s_4','d_wood':'s_7','d_brass':'s_4','d_bird':'s_1','d_crab':'s_2','d_nut':'s_5','d_mok':'x_jbas','d_rice3':'x_jsak','d_rice':'x_jsak','d_tofu':'s_6'}.get(k,pick(('x_crate',2),('s_3',1),('s_1',1)))
def decks(): # points on the upper sides of the bridges
    from scipy.spatial import cKDTree;import touch;V=[]
    for N,x,y,z,r in L['stream']+[[['M_x_brg'],*o[1:5]] for o in OUT if o[0]=='x_brg']:
        if min(float(Gd.near(q,np.array([x]),np.array([z]))[2][0]) for q in(Gd.JL,Gd.NL))>12:continue
        for k in N:
            p,_,_,_,t=touch.load(k);t=np.asarray(t);a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]];n=np.cross(b-a,c-a);A=np.linalg.norm(n,axis=1);u=np.abs(n[:,1])>.8*A;a,b,c,A=a[u],b[u],c[u],A[u]
            if not len(A):continue
            g=np.random.default_rng(2);i=g.choice(len(A),200000,p=A/A.sum());e,f=g.random((2,200000,1));w=e+f>1;e,f=np.where(w,1-e,e),np.where(w,1-f,f);q=a[i]+(b[i]-a[i])*e+(c[i]-a[i])*f;q=q[q[:,1]<1.2];C,S_=math.cos(r),math.sin(r);V.append(np.c_[x+q[:,0]*C+q[:,2]*S_,z-q[:,0]*S_+q[:,2]*C,y+q[:,1]])
    V=np.concatenate(V);print('bridge decks',len(V));return cKDTree(V[:,:2]),V[:,2]
def groups(line,n,half,lo,hi): # people who have stopped to talk
    d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]
    for _ in range(n):
        i=int(RG.uniform(lo,hi));t=RG.choice([-1,1])*RG.uniform(3.4,half);x,z=line[i,0]-d[i,1]*t,line[i,1]+d[i,0]*t
        if Gd.stream(np.array([x]),np.array([z]))[0][0]<1.:continue
        a=RG.uniform(0,6.28);m=2 if RG.random()<.7 else 3
        for j in range(m):b=a+j*2*PI/m+RG.normal(0,.2);person(pick(('eld0',1.2),('stu0',1.1),('buy0',1.6),('ser0',1.2),('lad0',1.2),('ven0',.8),('gua0',.12),('off0',.10)),x+math.sin(b)*.48,z+math.cos(b)*.48,b+PI)
MOVE=[];RTV={};WIDE={1} # numbers of the ways that are broad enough for loaded animals and back-frames
def mover(k,w,s,v,size=1.,o=0.): # k: figure, w: number of the way, s: metres along it, o: metres to the left of its middle
    import walks;n=k[:3] if k[:4]!='yang' else 'yang';n='off' if n=='ofw' else 'stu' if n=='stw' else n;ani=k in('ox','pony','dog','rat');cl=lambda D:list(D[RG.integers(len(D))])
    a=cl(DOG) if k=='dog' else [1,1,1] if ani else cl(DA[n]);b=[1,1,1] if ani else cl(DB.get(n,[(1,1,1)]));t=[1,1,1] if ani else [round(float(q),3) for q in (SKN[n][RG.integers(3)]*RG.uniform(.94,1.06) if n in SKN else np.array([1,.97,.93])*RG.uniform(.86,1.08)*np.array([1,RG.uniform(.96,1.03),RG.uniform(.92,1.04)]))]
    r=[round(v/(walks.STRIDE[k]*size),4),round(float(RG.random()),3)];MOVE.append([('A_' if ani else 'P_')+k,w,round(s,2),a,b,t,round(size,3),*r,round(o,2)])
    if k in('ox','pony'):MOVE.append(['A_'+dict(ox='load',pony='sacks')[k],*MOVE[-1][1:]])
# the rooms of the long shop rows: stock of the trade of that stretch, a merchant on the mat in some. Numbers of their own again
ROOM=dict(d_rice='rice',d_rice2='rice',d_rice3='rice',d_grain='grain',d_grain2='grain',d_salt='prov',d_malt='prov',d_nut='prov',d_fruit='prov',d_veg='prov',d_veg2='prov',d_chil='prov',d_pot='pot',d_iron='iron',d_brass='iron',d_med='med',d_lac='lac',d_hat='hat',d_shoe='hat',d_jew='hat',d_wig='hat',d_old='old',d_wad='cot',d_cot='cot',d_thr='col',d_col='col',d_silk='silk',d_paper='paper',d_san='san',d_tob='tob',d_straw='wood',d_mok='wood',d_umb='wood',d_wood='wood',d_fish='fish',d_crab='fish',d_dry='fish',d_bird='prov',d_beef='prov',d_pig='san',d_tofu='prov')
def rooms():
    g=np.random.default_rng(1790);last=[];n=0
    for h in L['houses']:
        if h[0]!='h9':continue
        x,z=h[1],h[3];q=np.array([x]),np.array([z]);dj=float(Gd.near(Gd.JL,*q)[2][0]);dn=float(Gd.near(Gd.NL,*q)[2][0])
        if min(dj,dn)>19:continue
        T=trade(x,z<np.interp(x,*Gd.JL[np.argsort(Gd.JL[:,0])].T)) if dj<dn+3 else trade_n(z);w={}
        for a,b in T:k=ROOM.get(a,'san');w[k]=w.get(k,0)+b*(2.2 if k in('old','hat','lac','pot') else 1)*(.25 if (k in[l[2] for l in last if math.hypot(l[0]-x,l[1]-z)<26]) else 1)
        k=pick_(g,*w.items());last.append((x,z,k));OUT.append(['i_'+k,*[round(float(v),3) for v in h[1:4]],round(h[4],4),0,0]);n+=1
        for a,b,p in((1.0+.10,1.08,.62),(-4.9,1.35,.0)): # behind the low desk
            if g.random()<p:
                px,pz=loc(x,z,h[4],a,b-.4-.78);f='sit' ;PPL.append(['P_sit0',round(px,3),round(h[2]+.645,3),round(pz,3),round(h[4]+float(g.normal(0,.10)),4),[float(v) for v in DA['sit'][g.integers(len(DA['sit']))]],[1,1,1],[round(float(v),3) for v in np.array([1,.97,.93])*g.uniform(.88,1.06)],round(float(g.uniform(.96,1.03)),3),round(1/(6.6*g.uniform(.85,1.2)),4),round(float(g.random()),3)])
    print('shop rooms',n)
# other people for the same part: (figure, share). Chosen last, with numbers of their own, so that nothing else in the street changes place
VAR=dict(por0=[('por0',1),('por1',1)],yang0=[('yang0',1),('yang1',.75),('yang2',1)],wom0=[('wom0',1),('wom1',.8),('wom2',.9),('wom3',.8),('wom4',.8)],boy0=[('boy0',1),('boy1',.8)],ser0=[('ser0',1),('ser1',1),('ser2',.8)],ven0=[('ven0',1),('ven1',.9),('ven2',.9)],buy0=[('buy0',1),('buy1',.8),('buy2',.9)],sit0=[('sit0',1),('sit1',.9)],lad0=[('lad0',1),('lad1',.9)])
def pick_(g,*w):p=np.array([b for _,b in w],float);return w[g.choice(len(w),p=p/p.sum())][0]
def variety():
    import walks;from lib import lin;g=np.random.default_rng(77);base=dict(wom='#2c4a74',lad='#7a2c38');own=dict(wom1='#8a8674',wom2='#59604f',wom3='#8a8674',wom4='#59604f',lad1='#39506a') # skirts: the dyes are meant for the cloth of the first figure
    def choose(k,near):
        V=[(a,b*(.04 if a in near else 1)) for a,b in VAR[k]];p=np.array([b for _,b in V]);return V[g.choice(len(V),p=p/p.sum())][0]
    def wear(e,k,i): # i: where the second dye stands in the entry
        e[0]='P_'+k
        if k in own and list(e[i])!=[1,1,1]:e[i]=[round(float(v),3) for v in np.array(e[i])*lin(base[k[:3]])/lin(own[k])]
    q=[]
    for e in sorted(PPL,key=lambda e:e[1]):
        k=e[0][2:];near=[b for a,c,b in q[-160:] if math.hypot(a-e[1],c-e[3])<4.2]
        if k in VAR and e[0][0]=='P':k=choose(k,near);wear(e,k,6)
        q.append((e[1],e[3],k))
    n=0
    for w in sorted({m[1] for m in MOVE}):
        L_=sorted([m for m in MOVE if m[1]==w and m[0] not in('A_load','A_sacks','A_rat')],key=lambda m:m[2]);last=[]
        for i,m in enumerate(L_):
            k=m[0][2:]
            if k not in VAR or m[0][0]!='P':continue
            behind=m[2]-L_[i-1][2] if i else 9;ahead=L_[i+1][2]-m[2] if i+1<len(L_) else 9;beast=i and L_[i-1][0] in('A_ox','A_pony')
            if k=='por0' and w in WIDE and not beast and behind>1.55 and ahead>1.1 and g.random()<.62:k=pick_(g,('por2',1),('por3',.9),('por4',1),('por5',.8));m[9]=0.;n+=1 # a back-frame needs the wide way
            else:k=choose(k,last[-4:])
            last.append(k);wear(m,k,4);m[7]=round(RTV[w]/(walks.STRIDE[k]*m[6]),4)
    print('back-frames',n)
def doings(): # some customers crouch before goods on the ground, some eat at the kitchens, some of the women carry a child on the back
    from lib import lin;g=np.random.default_rng(61);n=collections.Counter();done=set()
    def turn(i,k,b=None):PPL[i][0]='P_'+k;PPL[i][6]=b or PPL[i][6];done.add(i);n[k]+=1
    for o in OUT:
        k=o[0];eat=k in('d_soup','d_wine','d_grid')
        if not(eat or k in LOW or k in('s_0','s_3','s_6','d_shoe','d_mok')):continue
        c,s=math.cos(o[4]),math.sin(o[4]);m=0
        for i,e in enumerate(PPL):
            dx,dz=e[1]-o[1],e[3]-o[3]
            if i in done or abs(dx)+abs(dz)>5 or e[0][:5] not in('P_buy','P_ser','P_ven','P_lad','P_eld'):continue
            a,b=dx*c-dz*s,dx*s+dz*c;away=abs((e[4]-o[4]-PI+PI)%(2*PI)-PI)
            if abs(a)>2.7 or not .2<b<3.4 or away>(PI if eat else 1.1):continue
            w=e[0][2:5] in('ven','lad')
            if eat and not w and m<4 and g.random()<.95:turn(i,'eat1' if g.random()<.5 else 'eat2',[1,1,1]);e[4]=round(e[4]+float(g.normal(0,.5)),4);m+=1
            elif not eat and m<2 and g.random()<.5:turn(i,'squ2' if w else 'squ1',[1,1,1]);m+=1
    for i,e in enumerate(PPL):
        if i not in done and e[0][:5]=='P_lad' and g.random()<.26:
            b=e[6]
            if e[0]=='P_lad0' and list(b)!=[1,1,1]:b=[round(float(v),3) for v in np.array(b)*lin('#7a2c38')/lin('#4a5a48')]
            else:b=[1,1,1]
            turn(i,'mom1',b)
    print('doings',dict(n))
DOG=[(.95,.72,.44),(.95,.72,.44),(.13,.11,.10),(.60,.36,.19),(1.15,1.08,.95)];HEN=[(.50,.21,.085),(.50,.21,.085),(.95,.88,.75),(.10,.085,.08),(.62,.36,.16)]
def fill(R,mean): # walkers, led oxen and ponies, dogs, in random order along each way
    q=0
    for w,r in enumerate(R):
        s=2.;last='';E=r['l']-3.
        while s<E:
            if w in WIDE and RG.random()<.10 and s<E-7: # someone leading a loaded animal
                b=pick(('ox',1.6),('pony',1.1));mover('por0',w,s+4.75,r['v'],1.);mover(b,w,s+2.05,r['v']);s+=6.6;q+=1;continue
            k=pick(('por0',3.6),('yang0',2.4),('wom0',2.7),('boy0',1.1),('stw0',.6),('ofw0',.13),('dog',.42));g=0
            mover(k,w,s,r['v'],float(np.clip(RG.normal(1,.030),.93,1.07)) if k!='dog' else float(RG.uniform(.85,1.1)),float(RG.uniform(-.21,.21)));s+=RG.uniform(1.15,1.7) if RG.random()<.42 else 1.6+RG.exponential(mean*1.45)
    print('led animals',q)
def loads(line,n,half,lo,hi): # porters resting beside their back-frames
    d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]
    for _ in range(n):
        i=int(RG.uniform(lo,hi));t=RG.choice([-1,1])*RG.uniform(half*.5,half);x,z=line[i,0]-d[i,1]*t,line[i,1]+d[i,0]*t;r=RG.uniform(0,6.28)
        if Gd.stream(np.array([x]),np.array([z]))[0][0]>2 and place(pick(('x_jpot',1),('x_jbas',1),('x_jsak',1),('x_jveg',1)),x,z,r,.1):person(pick(('sit0',1.6),('ser0',1),('ven0',.5)),*loc(x,z,r,RG.choice([-.95,.95]),.1),r+RG.normal(0,.3))
def on_bridge(x,z):return any(abs((x-a)*math.cos(r)-(z-b)*math.sin(r))<w and abs((x-a)*math.sin(r)+(z-b)*math.cos(r))<l for a,b,r,w,l in((-13.8,133.97,-.092,6.6,7.),(333.7,-18.45,.056,3.6,9.4),(-327.3,99.35,-.117,3.4,6.4)))
# ---- litter, stones: built as one piece per stretch so that every straw lies on the ground
def litter(tag='U_lit',ways=None,split=False): # ways: [(line, half width, straws, dung, stones)] for a street without kerbs
    import market as M;from lib import Mesh,rotm,lin
    seg={};N=0;sh=1 if not ways else .55 if len(ways)<2 else .7;cell=(lambda x,z:(int(x//160),int(z//160))) if split==2 else (lambda x,z:(0,int(z//95))) if split else lambda x,z:(int((x+352)//120),int(z>12))
    def add(proto,x,z,s,cols,n_,lift=.004,flat=.12,tr=None):
        x=np.atleast_1d(x);z=np.atleast_1d(z)
        if not len(x):return
        y=Gd.street(x,z)[0]+lift
        for key in set(map(cell,x,z)):
            m=seg.setdefault(key,Mesh(9));i=[j for j in range(len(x)) if cell(x[j],z[j])==key];T=np.array([(tr(j) if tr else rotm(RG.uniform(0,6.28),RG.normal(0,flat),RG.normal(0,flat)))*(RG.uniform(*s) if not np.isscalar(s) else s) for j in i]);m.scatter(proto,T,np.c_[x[i],y[i],z[i]],.14,cols=[lin(cols[RG.integers(len(cols))]) for _ in i])
    pt=M.proto;st=pt(M.strawp,'strawp');P=[(o[1],o[3]) for o in OUT if o[0][:2] in('d_','s_','x_')and o[0] not in('x_plank','x_slab')]
    def around(n,spread,src=P):
        if not src:return np.zeros((0,2))
        n=int(n*sh);c=np.array(src)[RG.integers(len(src),size=n)]+RG.normal(0,spread,(n,2));e=Gd.stream(c[:,0],c[:,1])[0];return c[e>1.2]
    def lane(line,n,half):i=RG.integers(5,len(line)-5,n);d=line[i+4]-line[i-4];d/=np.hypot(d[:,0],d[:,1])[:,None];t=RG.uniform(-half,half,n);c=np.c_[line[i,0]-d[:,1]*t,line[i,1]+d[:,0]*t];return c[Gd.stream(c[:,0],c[:,1])[0]>1.2]
    if ways:q_=sum(w[2] for w in ways);scat=[(0,around(int(q_*1.1),2.1))]+[(0,lane(w[0],w[2],w[1])) for w in ways]
    else:scat=((9500,around(15000,2.1)),(9500,lane(Gd.JL,9500,10)),(3000,lane(Gd.NL,3000,8)))
    for n,q in scat:add(st,q[:,0],q[:,1],(.9,2.6),[*M.STR,'#c9b684','#b09a66','#7a6a4c'],n)
    veg=[(o[1],o[3]) for o in OUT if o[0] in('d_veg','d_veg2','s_0','s_6','d_fruit','d_soup','d_grid','d_heap','d_pars','d_melon')];q=around(2600,1.7,veg);add(pt(M.leafp,'leafp'),q[:,0],q[:,1],(.45,1.0),['#8fa552','#a9b566','#c2b878','#7a7a48','#8a7a4c','#6a6238'],0)
    q=around(420,3.0,[(o[1],o[3]) for o in OUT if o[0] in('d_pot','s_4','d_wine','d_soup')]);add(pt(M.sherd,'sherd'),q[:,0],q[:,1],(.5,1.3),['#4a2c1a','#d8dcd4','#5a3820','#8a8a80'],0)
    q=np.concatenate([lane(w[0],w[3],w[1]*.75) for w in ways] if ways else [lane(Gd.JL,330,7.5),lane(Gd.NL,90,6)]);q=np.repeat(q,3,0)+RG.normal(0,.12,(len(q)*3,2));add(pt(M.dungp,'dungp'),q[:,0],q[:,1],(.8,1.5),['#5a4a30','#4c3e2a','#6a5838'],0,-.004)
    fi=[(o[1],o[3]) for o in OUT if o[0] in('d_fish','d_dry','s_2','d_fmat')];q=around(260,1.5,fi);add(M.FI,q[:,0],q[:,1],(.35,.75),['#8d9298','#a4a9a8','#b8964c'],0,.012,tr=lambda j:rotm(RG.uniform(0,6.28),PI/2))
    wo=[(o[1],o[3]) for o in OUT if o[0] in('d_wood','s_7')];q=around(700,1.8,wo);add(pt(chipp,'chipp'),q[:,0],q[:,1],(.6,1.6),['#a88a60','#8a6e4a','#c0a070'],0);q=np.concatenate([lane(w[0],w[4],w[1]) for w in ways] if ways else [lane(Gd.JL,5200,11),lane(Gd.NL,1800,9)]);add(pt(pebb,'pebb'),q[:,0],q[:,1],(.4,1.9),['#a89c88','#8c8272','#b8ac98','#75695a'],0,-.004,.6)
    # kerbs of dressed stone along the licensed shops, rough stones elsewhere
    kb=pt(kerbp,'kerbp');rk=pt(pebb,'pebb')
    for line,D,ok,dress in() if ways else((Gd.JL,Gd.DR,lambda x,z,s:not(s>0 and -11<x<28.5),lambda x,z:-150<x<190),(Gd.NL,Gd.DN,lambda x,z,s:z>27,lambda x,z:z<176)):
        d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]
        for s in(1,-1):
            for e in(-.25,.25):
                a=4.
                while a<len(line)*.5-4:
                    i=int(a*2);l=RG.uniform(.5,1.1);x,z=line[i,0]-d[i,1]*s*(D+e),line[i,1]+d[i,0]*s*(D+e)
                    if ok(x,z,s) and one(lambda p,q:Gd.stream(p,q)[0],x,z)>1.4:
                        m=seg.setdefault(cell(x,z),Mesh(9));r=-math.atan2(d[i,1],d[i,0]);y=one(Gd.base,x,z)
                        if dress(x,z):RG.random()<.96 and m.scatter(kb,[rotm(r+RG.normal(0,.02),0,RG.normal(0,.012))@np.diag([l-.015,1,1])],[(x,y+RG.normal(0,.008),z)],.1,cols=[lin('#b8ac9a')*RG.uniform(.75,1.05)])
                        elif RG.random()<.42:m.scatter(rk,[rotm(r,RG.normal(0,.2),RG.normal(0,.2))@np.diag([l*4.5,RG.uniform(3,6),RG.uniform(3,5)])],[(x,y-.03,z)],.1,cols=[lin('#a0937f')*RG.uniform(.6,1.05)])
                    a+=l
    for i,(k,m) in enumerate(sorted(seg.items())):pickle.dump(m,open(B+f'{tag}{i}.pkl','wb'));e=m.expand();print(f'{tag}{i}',k,len(e[4]),'triangles')
def chipp(q):q.box(-.012,0,-.045,.012,.007,.045,(1,'#ffffff'),0,1)
def pebb(q):
    from lib import rotm;r=np.random.default_rng(5);v=[];a=np.linspace(0,2*PI,8)[:-1]
    for y,s in((0,.8),(.012,1.),(.024,.62)):v+=[(math.cos(t)*.028*s*r.uniform(.8,1.15),y,math.sin(t)*.021*s*r.uniform(.8,1.15)) for t in a]
    v.append((0,.028,0));v=np.array(v);i=np.arange(7);j=(i+1)%7;t=np.r_[np.c_[i,i+7,j],np.c_[j,i+7,j+7],np.c_[i+7,i+14,j+7],np.c_[j+7,i+14,j+14],np.c_[i+14,0*i+21,j+14]];n=v-[0,.006,0];n/=np.linalg.norm(n,axis=1,keepdims=True);q.add(v,n,v[:,[0,2]]*3,t,(5,'#ffffff'))
def kerbp(q):q.box(-.5,-.34,-.075,.5,.045,.075,(5,'#ffffff'),.022,.25)
PK=['pine0','pine1','zelk','oak','willow','ginkgo','fruit','jujube','juniper','shrub','azalea','hedge','grass','sward','reed','holly','veg','pepper','gourd','lotus']
def green(): # trees where the city map has them, weeds at the feet of walls and along ditches
    T=[];n=0
    for k,x,y,z,r,s in L['plants']:
        nm=PK[k];dj=Gd.near(Gd.JL,np.array([x]),np.array([z]))[2][0];dn=Gd.near(Gd.NL,np.array([x]),np.array([z]))[2][0];far=min(dj,dn)
        if far<13:continue
        yy=one(Gd.base,x,z)-.03 if y is None else y
        if nm in('grass','sward'):
            if far<130 and RG.random()<.5:T.append(['M_wd%d'%RG.choice([0,1,3,5]),x,yy,z,r,1.])
        elif nm=='holly':continue
        elif nm in('veg','pepper','gourd') and far>75:continue
        else:T.append(['T_'+nm,x,yy,z,r,s])
    for h in L['houses']+[[n_[0],x,y,z,r,1] for n_,x,y,z,r in L['sites'] if n_[0][:4] in('shop','hous')]:
        k,x,y,z,r=h[:5];dj=Gd.near(Gd.JL,np.array([x]),np.array([z]))[2][0];dn=Gd.near(Gd.NL,np.array([x]),np.array([z]))[2][0]
        if min(dj,dn)>115:continue
        f=foot(('H_' if k[0]=='h' and k!='house' else '')+k)
        for _ in range(RG.integers(1,4)):
            s=RG.integers(4);a=RG.uniform(-.9,.9);b,c,q=((f[0]-.18,(f[2]+f[3])/2+a*(f[3]-f[2])/2,PI/2),(f[1]+.18,(f[2]+f[3])/2+a*(f[3]-f[2])/2,PI/2),((f[0]+f[1])/2+a*(f[1]-f[0])/2,f[2]-.2,0),((f[0]+f[1])/2+a*(f[1]-f[0])/2,f[3]+.2,0))[s];px,pz=loc(x,z,r,b,c)
            if min(Gd.near(Gd.JL,np.array([px]),np.array([pz]))[2][0],Gd.near(Gd.NL,np.array([px]),np.array([pz]))[2][0]+2)<11 or poly(px,pz,0,-.05,.05,-.05,.05,test=True):continue
            T.append(['M_wd%d'%RG.choice(7,p=[.24,.2,.16,.16,.1,.05,.09]),round(px,3),round(gy(px,pz),3),round(pz,3),round(r+q,3),round(RG.uniform(.8,1.3),2)]);n+=1
    for line,D in((Gd.JL,Gd.DR),(Gd.NL,Gd.DN)): # along the ditches
        d=np.gradient(line,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]
        for i in range(6,len(line)-6,3):
            for s in(1,-1):
                if RG.random()<.33:
                    t=s*(D+RG.choice([-.42,.42]));x,z=line[i,0]-d[i,1]*t,line[i,1]+d[i,0]*t
                    if Gd.stream(np.array([x]),np.array([z]))[0][0]>1.4 and not(s>0 and D>10 and -11<x<28) and poly(x,z,0,-.1,.1,-.1,.1,test=True)!=1:T.append(['M_wd%d'%RG.choice([0,1,3]),round(x,3),round(gy(x,z)-.01,3),round(z,3),round(-math.atan2(d[i,1],d[i,0]),3),round(RG.uniform(.55,.95),2)]);n+=1
    T+=Gd.hills()+Gd.town();print('weeds at walls and ditches',n);return [[a[0]]+[round(float(v),3) for v in a[1:]] for a in T]
if __name__=='__main__':
    occupancy();import collections
    for w,p in L['roads']: # keep the mouths of lanes open
        if w>=16:continue
        p=np.array(p,float).reshape(-1,2)
        for a,b in zip(p[:-1],p[1:]):
            l=np.hypot(*(b-a))
            if l>.1 and min(a[0],b[0])<X1 and max(a[0],b[0])>X0 and min(a[1],b[1])<Z1 and max(a[1],b[1])>Z0:
                q=max(1.1,w*.32);e=(a+b)/2;t=math.atan2(b[0]-a[0],b[1]-a[1]);d=float(Gd.near(Gd.JL,np.array([e[0]]),np.array([e[1]]))[2][0]);c,s=math.cos(t),math.sin(t)
                poly(e[0],e[1],t,-q,q,-l/2,l/2,2)
    import walks
    for ln,k in((Gd.JL,'J'),(Gd.NL,'N')): # the middle of the road belongs to those who walk
        for i in range(0,len(ln)-1):e=ln[min(i+1,len(ln)-1)]-ln[i];poly(ln[i,0],ln[i,1],math.atan2(-e[1],e[0]),-.45,.45,-walks.OPEN[k][0],walks.OPEN[k][1],2)
    poly(-1.,6.,0,-3.2,3.2,-7.,8.,2) # where the two streets meet
    OCC0=OCC.copy()
    poly(333.7,-18.45,.056,-5.2,5.2,-11,11,3);[poly(s['f'][i,0],s['f'][i,1],0,-s['fw'][i]-.5,s['fw'][i]+.5,-s['fw'][i]-.5,s['fw'][i]+.5,3) for s in Gd.ST for i in range(0,len(s['f']),2)]
    OUT.append(['x_brg',333.7,one(Gd.base,328.5,-18.2)*.5+one(Gd.base,339,-18.8)*.5+.02,-18.45,.056,0,0]);J,N=Gd.JL,Gd.NL;nx=lambda i:J[min(i,len(J)-1),0]
    fj=lambda i,s:(.85 if abs(nx(i)-10)<75 or -260<nx(i)<-150 or 330<nx(i)<440 else .66,.62) if nx(i)<470 else (.2,.5)
    for a,b in((0,len(J)),):row(J,Gd.DR,12.45,lambda i,s:trade(nx(i),s<0),5.4,fj,a,b)
    row(N,Gd.DN,10.6,lambda i,s:trade_n(N[min(i,len(N)-1),1]),4.05,lambda i,s:(.30 if (i//60)%2==(s>0) else .04,.6),34)
    for q in(1,-1): # fruit sellers at the bridge named after them
        for sd in(1,-1):
            for i in range(3):
                fk='d_nut' if (i+(sd>0)+(q>0))%2 else 'd_fruit'
                x,z=loc(-327.3,99.35,-.117,sd*4.6,q*(10.5+i*5.));r=-.117-sd*PI/2
                if place(fk,x,z,r,.05,lift=.01):staff(fk,x,z,r,1.5)
    nd=sum(o[0][0]=='d' for o in OUT);loads(J,46,9.,20,len(J)-40);loads(N,14,7.,40,len(N)-10);groups(J,120,8.4,0,int(len(J)*.86));groups(N,34,6.4,34,len(N)-10);RT,WY=walks.build(Gd,OCC0,OCC,X0,Z0,D,RG,decks());T_=[(cKDTree(q['p'][:,[0,2]]),1. if i==1 else .64) for i,q in enumerate(RT)];PPL[:]=[p for p in PPL if all(a.query((p[1],p[3]))[0]>b for a,b in T_)];fill(RT,7.2);h_=WY.height(np.array([(p[1],p[3]) for p in PPL]),0)
    for p,v in zip(PPL,h_):p[2]=round(float(max(p[2],v)),3) # nobody stands knee-deep in a bridge
   
    for _ in range(560): # heaps of dung, ash, straw, scraps and sherds: along the ditches, beside booths, a few in the road
        q=RG.random();ln=J if q<.76 else N;i=int(RG.uniform(8,len(ln)-8));t=(RG.choice([-1,1])*(RG.uniform(8.6,12.2) if RG.random()<.6 else RG.uniform(2.2,8.6)))*(1 if ln is J else .84);d=ln[i+3]-ln[i-3];d=d/np.hypot(*d);place(pick(('l_0',2.2),('l_1',1.3),('l_2',1.6),('l_3',1),('l_4',.9),('l_5',.4),('l_6',1),('l_7',1)),ln[i,0]-d[1]*t,ln[i,1]+d[0]*t,RG.uniform(0,6.28),.0,lift=.004,fit=[-.3,.3,-.3,.3])
    for _ in range(170):
        i=int(RG.uniform(10,len(J)-10));t=RG.uniform(-11.6,11.6);k=pick(('dogs',1.4),('hen',1.8),('pig',.8));x,z,r=J[i,0],J[i,1]+t,RG.uniform(0,6.28);h=dict(dogs=[-.2,.2,-.4,.5],hen=[-.7,.7,-.7,.7],pig=[-.25,.25,-.5,.7])[k]
        if abs(t)<3.4 or poly(x,z,r,*h,pad=.05,test=True):continue
        poly(x,z,r,*h,3)
        if k=='hen':[animal('hen',*loc(x,z,r,a+RG.normal(0,.08),b+RG.normal(0,.08)),RG.uniform(0,6.28),HEN[RG.integers(len(HEN))],RG.uniform(.92,1.08)) for a,b in((0,0),(.5,.32),(-.42,.44),(.22,-.5),(-.5,-.3))[:RG.integers(3,6)]]
        else:animal(k,x,z,r,DOG[RG.integers(len(DOG))] if k=='dogs' else (1,1,1),RG.uniform(.85,1.1))
    RA=walks.rats(Gd,RG,26)
    for i,_ in enumerate(RA):mover('rat',len(RT)+i,0.,.55,float(RG.uniform(.85,1.15)))
    RT+=RA
    RTV.update({i:q['v'] for i,q in enumerate(RT)});rooms();variety();doings()
    json.dump(dict(things=[[('M_' if o[0][:2] in('d_','s_','x_','l_','i_') else '')+o[0]]+o[1:] for o in OUT],people=PPL,ways=[dict(q,p=q['p'].tolist()) for q in RT],movers=MOVE,green=(g:=green())),open(HERE+'/plan.json','w'),separators=(',',':'));print(collections.Counter(o[0] for o in OUT).most_common());tt=np.array([q for _,q in TIGHT]);print('sellers',len(tt),'closer than 0.2 m to goods',int((tt<.2).sum()),collections.Counter(k for k,q in TIGHT if q<.2).most_common());print('displays',nd,'standing',len(PPL),'walking',len(MOVE),collections.Counter(m[0] for m in MOVE).most_common(),collections.Counter(p[0] for p in PPL).most_common(),'green',len(g),collections.Counter(a[0] for a in g).most_common());litter()
