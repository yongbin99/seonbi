# The temples outside the walls in early summer 1800: Bongwonsa on the west slope of Ansan, Sinheungsa (Heungcheonsa) north of the city, the nunneries Cheongnyongsa, Bomunsa and Mitasa outside the east gates, the stele pavilion of 1771. build(kind, lod). Front of every model is +z.
# Recorded: the stele pavilion (one bay, wing brackets, hip-and-gable roof, its board, the stone with its words and measures); the halls of Sinheungsa (1794) and Bomunsa (1747) as halls of three bays; the boards given by King Yeongjo.
# Guessed: all other plans and measures, the furniture, which figures stood on which altar, every painting. They follow the customs of late Joseon temples.
from jaha import *
import jaha as Jh,homeware as Hw_,minga as Mi,bukbu as Nb
from pkit import *
BU_=np.load(ROOT+'/blend/bud.npz');GOLD=(GLAZE,'#c8962e');GD=(GLAZE,'#b98a34')
SKN='#ffffff'
def bud(m,k,x,y,z,s,a=0,robe=None,skin=None,hair='#1d2a33',edge=None): # one seated figure, s = height. gilt unless other colours are given (painted stone, painted wood)
    p,n,t,c=[BU_[k+'_'+q] for q in'pntk'];p=p.astype(float);n=n.astype(float);t=t.astype(np.int64)
    if m.lod:return m.lathe([(0,y),(.38*s,y),(.34*s,y+.16*s),(.2*s,y+.5*s),(.1*s,y+.65*s),(.1*s,y+.85*s),(0,y+.92*s)],GOLD if not robe else (LIME,robe),8,x,0,z)
    R={0:robe or GOLD[1],1:skin or GOLD[1],2:hair,3:'#a8402e',4:'#1c1a1c',5:'#b8402e'};C=np.array([lin(R[i]) for i in range(6)]);g=np.array([robe is None,skin is None,0,0,0,0]);f=c[t]
    w=np.where((f==f[:,:1]).all(1),f[:,0],np.median(f,1).astype(int));m.push(x,y,z,a)
    for gl in(1,0):
        q=t[g[w]==gl]
        if not len(q):continue
        for j in range(6):
            r=t[(w==j)&(g[w]==gl)]
            if not len(r):continue
            u,i=np.unique(r,return_inverse=True);P=p[u]*s;ao=np.clip(.72+.28*(n[u,1]+.9),.6,1);m.add(P,n[u],np.c_[P[:,0]+P[:,2]*.6,P[:,1]]/1.4,i.reshape(-1,3),GLAZE_ if gl else (LIME,'#ffffff'),tint=C[j]*ao[:,None]*(1.0 if gl else 1.),raw=True)
    l=BU_[k+'_l'].astype(float)
    for i in np.unique(l[:,5]):
        q=l[l[:,5]==i];w=np.ones(len(q));w[[0,-1]]=.35;m.tube(q[:,:3]*s,q[:,3]*s*w,(FINE,{3:'#a8402e',4:'#16181a',6:'#2c4a3c'}[int(q[0,4])]),5,seg=.01)
    m.pop()
GLAZE_=(GLAZE,'#ffffff')
def lotus(m,x,y,z,r,h,cs=('#b8483a','#4a7a5c','#c8a04a')): # throne of petals: a waist, petals hanging below and standing above
    if m.lod:return m.lathe([(0,y),(r,y),(r*.7,y+h*.5),(r,y+h),(0,y+h)],(FINE,cs[0]),8,x,0,z)
    m.lathe([(r*.98,y),(r*1.0,y+h*.10),(r*.66,y+h*.34),(r*.60,y+h*.50),(r*.70,y+h*.58),(r*.90,y+h*.96),(r*.88,y+h),(0,y+h)],(FINE,cs[1]),32,x,0,z)
    pet=proto(lambda q:q.grid(np.array([[[u*math.sin(math.pi*min(1,.18+v*.82))**.7*.5*(1 if v<.999 else .02),v,.16*math.sin(v*2.2)-.22*u*u*.5] for v in np.linspace(0,1,7)] for u in np.linspace(-1,1,7)]),np.array([[[u*.1,v*.1] for v in np.linspace(0,1,7)] for u in np.linspace(-1,1,7)]),(FINE,'#ffffff')),'petal')
    for tier_,(y0,sg,n,c,hh,rr) in enumerate(((h*.50,1,14,cs[0],h*.56,.70),(h*.50,1,14,cs[2],h*.44,.66),(h*.40,-1,14,cs[0],h*.44,.72))):
        A=[(i+.5*(tier_%2))*2*PI/n for i in range(n)];w=2*PI*r*.92/n*1.15;M=[rotm(a,(.42 if sg>0 else PI-.62))@np.diag([w,hh,w]) for a in A];m.scatter(pet,np.array(M),np.array([(x+math.sin(a)*r*rr,y+y0,z+math.cos(a)*r*rr) for a in A]),tint=.05,cols=[lin(c)]*n)
def crown(m,x,y,z,s,a=0): # open crown of gilt plates with hanging strings, on the head of a figure of height s
    if m.lod:return
    m.push(x,y+s*.800,z+.040*s,a);r=.126*s
    m.lathe([(r*1.0,0),(r*1.05,.008*s),(r*1.05,.026*s),(r*1.0,.030*s)],GD,24)
    for row,n_r,dq,hh,ww in((0,9,.34,.060,.046),(1,8,.34,.120,.040)): # two rows of plates like flames and clouds, close together, a flower on each
        for i in range(n_r):
            q=(i-(n_r-1)/2)*dq;h=(hh-.010*abs(q)*3*row)*s;w=ww*s;R=r*(1.06-.05*row);m.push(math.sin(q)*R,.014*s,math.cos(q)*R-.004,q,-.10);m.poly([(-w*.42,0),(w*.42,0),(w*.56,h*.30),(w*.40,h*.48),(w*.44,h*.66),(w*.18,h*.80),(0,h),(-w*.18,h*.80),(-w*.44,h*.66),(-w*.40,h*.48),(-w*.56,h*.30)],.005*s,GD,.001);m.lathe([(0,0),(.008*s,.003*s),(.005*s,.008*s),(0,.010*s)],(GLAZE,['#a83228','#2c6a50','#d8c48a'][(i+row)%3]),8,0,h*.40,.004*s);m.pop()
    for sg in(1,-1):m.tube([[sg*r*1.02,.01*s,.01*s],[sg*r*1.22,-.05*s,.02*s],[sg*r*1.24,-.17*s,.03*s]],.004*s,GD,5)
    m.pop()
# ---- paintings: flat shapes of colour laid one over another on hemp
class Pic:
    def __init__(s,m,w,h,bg):s.m,s.w,s.h=m,w,h;s.P=[];s.T=[];s.C=[];s.k=0;s.z=.002;s.poly([(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)],bg)
    def poly(s,pts,c,up=.0006):
        q=np.clip(np.array(pts,float),[-s.w/2,0],[s.w/2,s.h]);q=np.r_[q.mean(0)[None],q];n=len(q)-1;s.z+=up;s.P.append(np.c_[q,np.full(n+1,s.z)]);t=np.array([[0,1+i,1+(i+1)%n] for i in range(n)]);e=q[t];A=(e[:,1,0]-e[:,0,0])*(e[:,2,1]-e[:,0,1])-(e[:,1,1]-e[:,0,1])*(e[:,2,0]-e[:,0,0]);t[A<0]=t[A<0][:,[0,2,1]];s.T.append(t+s.k);s.k+=n+1;s.C.append(np.tile(lin(c),(n+1,1)))
    def el(s,x,y,a,b,c,n=18,t0=0,t1=2*PI):t=np.linspace(t0,t1,n,endpoint=t1-t0<6.2);s.poly(np.c_[x+np.cos(t)*a,y+np.sin(t)*b],c)
    def line(s,pts,w,c):
        q=np.array(pts,float);d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;n=np.c_[-d[:,1],d[:,0]]*w/2
        for i in range(len(q)-1):s.poly([q[i]-n[i],q[i+1]-n[i+1],q[i+1]+n[i+1],q[i]+n[i]],c,.00001 if i else .0006)
    def done(s):
        P=np.concatenate(s.P);s.m.add(P,np.tile([0,0,1.],(len(P),1)),P[:,:2]/1.2,np.concatenate(s.T),(CLOTH,'#ffffff'),tint=np.concatenate(s.C),raw=True)
CO=['#2f6a4c','#8e2a1e','#2c4672','#b98a3a','#d8c9a0','#6a3a5a']
def figure(p,x,y,s,robe,nim='#2f6a4c',kind='saint',skin='#e2c49a'): # half-length person with a halo; y = chin
    if nim:p.el(x,y+.30*s,.54*s,.54*s,'#c8a04a');p.el(x,y+.30*s,.50*s,.50*s,nim)
    p.poly([(x-.62*s,y-1.05*s),(x+.62*s,y-1.05*s),(x+.60*s,y-.45*s),(x+.42*s,y-.16*s),(x+.14*s,y-.06*s),(x-.14*s,y-.06*s),(x-.42*s,y-.16*s),(x-.60*s,y-.45*s)],robe);p.poly([(x-.15*s,y-.05*s),(x+.15*s,y-.05*s),(x,y-.50*s)],'#ead9b4')
    for g in(1,-1):p.line([(x+g*.16*s,y-.05*s),(x+g*.02*s,y-.52*s)],.05*s,'#c8a04a');p.line([(x+g*.46*s,y-.30*s),(x+g*.34*s,y-.62*s),(x+g*.06*s,y-.56*s)],.035*s,'#22201e')
    p.el(x,y-.50*s,.07*s,.13*s,skin,10);p.el(x,y+.22*s,.215*s,.275*s,skin)
    if kind=='saint':p.poly([(x-.24*s,y+.33*s),(x+.24*s,y+.33*s),(x+.27*s,y+.50*s),(x+.13*s,y+.58*s),(x,y+.74*s),(x-.13*s,y+.58*s),(x-.27*s,y+.50*s)],'#c89a3c');p.el(x,y+.48*s,.06*s,.06*s,'#a83228',8)
    elif kind=='monk':p.el(x,y+.36*s,.205*s,.14*s,'#8a9a8c',12,0,PI)
    elif kind=='king':p.poly([(x-.22*s,y+.36*s),(x+.22*s,y+.36*s),(x+.18*s,y+.56*s),(x+.34*s,y+.60*s),(x+.34*s,y+.66*s),(x-.34*s,y+.66*s),(x-.34*s,y+.60*s),(x-.18*s,y+.56*s)],'#1f1c20');p.el(x,y+.48*s,.05*s,.05*s,'#c8a04a',8);p.poly([(x-.12*s,y+.06*s),(x+.12*s,y+.06*s),(x,y-.22*s)],'#2a2420')
    elif kind=='guard':p.poly([(x-.25*s,y+.30*s),(x+.25*s,y+.30*s),(x+.20*s,y+.52*s),(x,y+.66*s),(x-.20*s,y+.52*s)],'#b98a3a');p.line([(x,y+.62*s),(x,y+.82*s)],.06*s,'#a83228');p.line([(x-.10*s,y+.06*s),(x+.10*s,y+.06*s)],.05*s,'#2a2420')
    for g in(1,-1):p.line([(x+g*.045*s,y+.235*s),(x+g*.10*s,y+.245*s),(x+g*.15*s,y+.235*s)],.022*s,'#1c1a1a');p.line([(x+g*.04*s,y+.30*s),(x+g*.16*s,y+.31*s)],.018*s,'#1c1a1a')
    p.line([(x-.045*s,y+.085*s),(x+.045*s,y+.085*s)],.035*s,'#a83a2c');p.line([(x,y+.22*s),(x+.02*s,y+.14*s)],.015*s,'#8a6a4a')
def great(p,x,y,s,robe='#9a2a1c',hair='#1f2c36',skin='#d8ac54',green=False): # the seated one in the middle; y = lotus
    for r,c in((1.34,'#c8a04a'),(1.30,'#2f6a4c'),(1.17,'#c8a04a'),(1.14,'#a8402e'),(1.02,'#e0cf9c'),(.99,'#31517c')):p.el(x,y+.92*s,r*s,r*s*1.02,c,32)
    for r,c in((.56,'#c8a04a'),(.53,'#2f6a4c'),(.42,'#3f8462')):p.el(x,y+1.55*s,r*s,r*s,c,28)
    for i in range(9):q=(i-4)*.26*s;p.poly([(x+q-.15*s,y+.10*s),(x+q+.15*s,y+.10*s),(x+q+.13*s,y-.08*s),(x+q,y-.20*s),(x+q-.13*s,y-.08*s)],['#c8685a','#e0a890'][i%2])
    p.poly([(x-1.02*s,y+.10*s),(x-.86*s,y+.36*s),(x-.52*s,y+.50*s),(x-.56*s,y+.96*s),(x-.40*s,y+1.16*s),(x+.40*s,y+1.16*s),(x+.56*s,y+.96*s),(x+.52*s,y+.50*s),(x+.86*s,y+.36*s),(x+1.02*s,y+.10*s),(x+.5*s,y-.0*s),(x-.5*s,y-.0*s)],robe);p.poly([(x-.18*s,y+1.16*s),(x+.18*s,y+1.16*s),(x+.05*s,y+.72*s),(x-.05*s,y+.72*s)],skin)
    for g in(1,-1):
        p.line([(x+g*.19*s,y+1.17*s),(x+g*.05*s,y+.70*s)],.05*s,'#d8b45a');p.line([(x+g*.50*s,y+1.0*s),(x+g*.56*s,y+.62*s),(x+g*.22*s,y+.52*s)],.03*s,'#d8b45a');p.line([(x+g*.95*s,y+.14*s),(x+g*.45*s,y+.34*s),(x-g*.25*s,y+.16*s)],.035*s,'#d8b45a')
    p.el(x+.10*s,y+.50*s,.16*s,.07*s,skin,10);p.el(x-.28*s,y+.86*s,.07*s,.15*s,skin,10);p.el(x,y+1.42*s,.235*s,.30*s,skin,22)
    if green:p.el(x,y+1.52*s,.235*s,.21*s,'#3c5a4a',20,0,PI)
    else:p.el(x,y+1.56*s,.245*s,.22*s,hair,20,-.15,PI+.15);p.el(x,y+1.80*s,.12*s,.09*s,hair,14);p.el(x,y+1.72*s,.04*s,.03*s,'#b8402e',8)
    for g in(1,-1):p.el(x+g*.24*s,y+1.38*s,.035*s,.13*s,skin,8);p.line([(x+g*.05*s,y+1.44*s),(x+g*.11*s,y+1.455*s),(x+g*.17*s,y+1.45*s)],.022*s,'#1c1a1a');p.line([(x+g*.04*s,y+1.51*s),(x+g*.11*s,y+1.535*s),(x+g*.18*s,y+1.51*s)],.015*s,'#1c1a1a')
    p.line([(x-.05*s,y+1.27*s),(x+.05*s,y+1.27*s)],.035*s,'#a83a2c');p.line([(x,y+1.42*s),(x+.02*s,y+1.34*s)],.015*s,'#8a5a2a')
def clouds(p,x,y,s,seed,n=5):
    r=np.random.default_rng(seed)
    for i in range(n):c=CO[r.integers(0,5)];a=x+r.uniform(-1,1)*s;b=y+r.uniform(-.5,.5)*s;[p.el(a+k*.16*s,b+.04*s*(k%2),.15*s,.11*s,c if k else '#d8c9a0',10) for k in(-1,1,0)]
def taeng(m,k,w,h): # hanging painting, its foot at y=0, facing +z
    if m.lod:return m.quad([-w/2,0,.01],[w/2,0,.01],[w/2,h,.01],[-w/2,h,.01],(CLOTH,'#7a3424'),seg=4)
    m.box(-w/2-.11,-.10,-.012,w/2+.11,h+.14,.0,(CLOTH,'#3a4a5e'),.002,.5);m.box(-w/2-.02,-.02,-.004,w/2+.02,h+.02,.0026,(CLOTH,'#9a3020'),0,.5);[m.tube([[-w/2-.18,y,.0],[w/2+.18,y,0]],.022,(FINE,'#3a1a12'),9) for y in(-.11,h+.15)];m.push(0,0,.0026)
    p=Pic(m,w,h,dict(sin='#b9a97c',sjg='#7a2a1e').get(k,'#7c2418'));r=np.random.default_rng(len(k)*7+ord(k[0]))
    if k in('ssk','ami','jij'):
        for i in range(8):clouds(p,(-1 if i%2 else 1)*w*.34,h*(.90-.03*(i//2)),w*.13,i+3,3)
        s=min(w*.155,h*.155);cy=h*.34;kd='king' if k=='jij' else 'saint'
        for j,(y,n,t) in enumerate(((.80,6,'monk'),(.66,6,kd),(.50,6,kd))): # rows of the assembly on both sides
            for i in range(n//2):
                for g in(1,-1):figure(p,g*(w*.47-(i+.35)*w*(.145 if j else .13)),h*y-.02*i*h,s*(.60 if j==0 else .70),CO[(i+j*2+(g>0))%6],'#2f6a4c' if t!='king' else None,t)
        great(p,0,cy,s*1.18,green=k=='jij',robe='#2f5a48' if k=='jij' else '#9a2a1c')
        for g in(1,-1):figure(p,g*w*.20,h*.24,s*.95,'#31517c' if g>0 else '#9a3a2a','#3f8462','saint' if k!='jij' else 'monk');figure(p,g*w*.38,h*.22,s*.92,CO[2+(g>0)],None,'guard','#c88a6a' if g>0 else '#a8b8c0');figure(p,g*w*.085,h*.13,s*.66,CO[1 if g>0 else 4],'#2f6a4c',kd)
    elif k=='sjg': # the host of guardians, the one with the winged helmet in the middle
        s=w*.135
        for j,y in enumerate((.82,.62,.42,.22)):
            for i in range(5-(j%2)):x=(i-(4-(j%2))/2)*w*.205;figure(p,x,h*y,s*(1.15 if j==1 and i in(1,2) else .95),CO[(i*2+j)%6],'#2f6a4c' if j<2 else None,'guard' if (i+j)%2 else 'saint','#e2c49a' if (i+j)%3 else '#c88a6a')
        figure(p,0,h*.40,s*1.5,'#b98a3a','#a8402e','guard')
    elif k=='sin': # the spirit of the mountain: a white-bearded old man under a pine, his tiger beside him
        for x,t,c in((-.34,.86,'#3f6a78'),(.30,.92,'#4a7a6a'),(-.05,.80,'#5a8a88'),(.48,.70,'#3a5a68'),(-.52,.66,'#4a7a6a')):p.poly([((x-.22)*w,.30*h),((x-.15)*w,t*h*.80),((x-.04)*w,t*h),((x+.05)*w,t*h*.97),((x+.14)*w,t*h*.78),((x+.22)*w,.30*h)],c)
        p.poly([(-w/2,0),(w/2,0),(w/2,.34*h),(.1*w,.30*h),(-w/2,.38*h)],'#6a7a4a');p.line([(.44*w,.0),(.40*w,.35*h),(.43*w,.60*h),(.30*w,.84*h)],.07*w,'#6a4630')
        for x,y in((.30,.86),(.14,.90),(.42,.76),(.24,.78),(.02,.86)):p.el(x*w,y*h,.13*w,.050*h,'#2a5038',14);p.el(x*w,y*h+.012*h,.10*w,.030*h,'#3c6a48',12)
        s=w*.27;x=.02*w;y=.56*h;p.poly([(x-1.0*s,.14*h),(x+1.0*s,.14*h),(x+.72*s,y-.55*s),(x+.36*s,y-.08*s),(x-.36*s,y-.08*s),(x-.72*s,y-.55*s)],'#a8362a');p.poly([(x-.36*s,y-.1*s),(x+.36*s,y-.1*s),(x+.10*s,.20*h),(x-.10*s,.20*h)],'#e0d4b4');[p.line([(x+g*.40*s,y-.2*s),(x+g*.62*s,y-.8*s),(x+g*.15*s,y-1.0*s)],.04*s,'#4a1a16') for g in(1,-1)]
        p.el(x,y+.24*s,.25*s,.31*s,'#e2c49a');p.poly([(x-.22*s,y+.14*s),(x+.22*s,y+.14*s),(x+.14*s,y-.40*s),(x,y-.72*s),(x-.14*s,y-.40*s)],'#e9e6dc');p.poly([(x-.24*s,y+.40*s),(x+.24*s,y+.40*s),(x+.16*s,y+.66*s),(x-.16*s,y+.66*s)],'#1f1c20');[(p.line([(x+g*.05*s,y+.28*s),(x+g*.16*s,y+.28*s)],.03*s,'#1c1a1a'),p.line([(x+g*.04*s,y+.36*s),(x+g*.19*s,y+.33*s)],.04*s,'#e9e6dc')) for g in(1,-1)];p.line([(x-.05*s,y+.10*s),(x+.05*s,y+.10*s)],.04*s,'#a83a2c')
        p.line([(x+.66*s,.10*h),(x+.72*s,y+.55*s)],.045*s,'#5a3a22');tx,ty=-.22*w,.17*h;p.line([(tx+.34*w,ty+.02*h),(tx+.46*w,ty+.08*h),(tx+.44*w,ty+.18*h)],.045*w,'#c98a3c');p.el(tx+.14*w,ty,.25*w,.085*h,'#c98a3c',20);[p.line([(tx+(-.02+.06*i)*w,ty+.075*h),(tx+(-.005+.06*i)*w,ty-.02*h)],.016*w,'#2a2018') for i in range(6)];[p.el(tx+a*w,ty-.085*h,.045*w,.04*h,'#c98a3c',10) for a in(-.02,.08,.28)]
        p.el(tx-.10*w,ty+.055*h,.115*w,.085*h,'#d39a4a',18);[(p.el(tx-.10*w+g*.085*w,ty+.125*h,.03*w,.022*h,'#8a5a2a',8),p.el(tx-.10*w+g*.045*w,ty+.075*h,.030*w,.020*h,'#f0e8c8',10),p.el(tx-.10*w+g*.045*w,ty+.073*h,.012*w,.012*h,'#1c1a1a',8),p.line([(tx-.10*w+g*.03*w,ty+.115*h),(tx-.10*w+g*.07*w,ty+.105*h)],.012*w,'#2a2018')) for g in(1,-1)];p.el(tx-.10*w,ty+.030*h,.05*w,.028*h,'#f0e8d0',10);p.el(tx-.10*w,ty+.042*h,.018*w,.010*h,'#4a2018',8);p.line([(tx-.13*w,ty+.024*h),(tx-.10*w,ty+.018*h),(tx-.07*w,ty+.024*h)],.008*w,'#2a2018')
    p.done();m.pop()
# ---- what stands in a hall
def sumi(m,x0,x1,z0,z1,y,h,c='#7a2418'): # altar of many low storeys, carved panels between painted rails
    k=(FINE,c);m.box(x0,y,z0,x1,y+h*.14,z1,k,.012,.6);m.box(x0+.10,y+h*.14,z0,x1-.10,y+h*.84,z1-.10,(FINE,'#5a1c12'),.006,.8);m.box(x0+.02,y+h*.84,z0,x1-.02,y+h*.92,z1-.02,(FINE,'#2f6a4c'),.01,.6);m.box(x0-.04,y+h*.92,z0,x1+.04,y+h,z1+.04,k,.012,.6);m.solid(x0,z0,x1,z1,y-1,y+h)
    if m.lod:return
    n=max(3,int(round((x1-x0)/.62)));w=(x1-x0-.24)/n;fl=proto(lambda q:([q.poly([(math.cos(a)*.052+math.cos(t)*.040,math.sin(a)*.052+math.sin(t)*.040) for t in np.linspace(0,2*PI,9)[:-1]],.012,(FINE,'#ffffff'),.003) for a in np.linspace(0,2*PI,6)[:-1]],q.lathe([(0,.016),(.018,.012),(.024,0)],(GLAZE,'#c8a04a'),8)),'bflower')
    for j in range(2):
        for i in range(n):
            cx=x0+.12+w*(i+.5);y0=y+h*(.17+.335*j);y1=y0+h*.30;z=z1-.10;m.box(cx-w/2+.03,y0,z-.004,cx+w/2-.03,y1,z+.012,(FINE,['#2f5a48','#2c4672','#8e3a28'][(i+j)%3]),.006,.5)
            m.scatter(fl,np.stack([rotm(0)*.9]),np.array([(cx,(y0+y1)/2,z+.020)]),tint=.1,cols=[lin(['#d88a7a','#e0d0a0','#c86a5a'][(i*2+j)%3])]);[m.tube([[cx+g*.06,(y0+y1)/2,z+.016],[cx+g*.15,(y0+y1)/2+.05*(1 if i%2 else -1),z+.016],[cx+g*min(.22,w/2-.06),(y0+y1)/2,z+.016]],[.012,.014,.004],(FINE,'#4a8a5c'),6) for g in(1,-1)]
def canop(m,x,z,y,w,d,top): # wooden canopy over the figure: a small roof of brackets and clouds hanging from the ceiling, posts that end in lotus buds
    if m.lod:return
    RD=(FINE,'#8a2418');m.box(x-w/2,y,z-d/2,x+w/2,y+.13,z+d/2,RD,.012,.6)
    for j,(o,hh,c) in enumerate(((.10,.10,'#2f6a4c'),(.22,.10,'#8a2418'),(.34,.07,'#c89a3c'))):m.box(x-w/2-o,y+.13+.19*j,z-d/2,x+w/2+o,y+.13+.19*j+hh,z+d/2+o,(FINE,c),.012,.6)
    for j in range(2):
        for i in range(int(w/.24)+1):
            q=x-w/2+i*w/int(w/.24);zz=z+d/2+.06+.12*j;yy=y+.23+.19*j;[m.box(q-.045*a,yy+b,zz-.03,q+.045*a,yy+b+.035,zz+.06+.03*k,(FINE,['#2f6a4c','#c8685a','#31517c'][k]),.006,.3) for k,(a,b) in enumerate(((1,0),(1.6,.030),(2.1,.058)))]
    Y=y+.72;m.box(x-w/2-.3,Y-.07,z-d/2,x+w/2+.3,top,z+d/2+.25,(FINE,'#6a1c14'),.01,.8) if top-Y>.02 else None
    for a,b in((-w/2,z+d/2),(w/2,z+d/2),(-w/6,z+d/2),(w/6,z+d/2)):m.tube([[x+a,y+.12,b],[x+a,y-.34,b]],.035,RD,10);m.lathe([(.035,0),(.066,-.04),(.072,-.09),(.045,-.15),(.012,-.19),(0,-.20)][::-1],(FINE,'#c8685a'),14,x+a,y-.34,b)
    for a0,a1 in((-w/2,-w/6),(-w/6,w/6),(w/6,w/2)):
        c=(a0+a1)/2;r=(a1-a0)/2-.03;m.push(x+c,y-.01,z+d/2);m.poly([(r,.02),(-r,.02),(-r,-.16),(-r*.82,-.12),(-r*.62,-.17),(-r*.42,-.10),(-r*.20,-.13),(0,-.07),(r*.20,-.13),(r*.42,-.10),(r*.62,-.17),(r*.82,-.12),(r,-.16)],.024,(FINE,'#2f6a4c'),.004);m.poly([(r*.5,.0),(-r*.5,.0),(-r*.3,-.07),(0,-.04),(r*.3,-.07)],.040,(FINE,'#c8a04a'),.004);m.pop()
    m.tube([[x-w*.30,y+.02,z],[x-w*.12,y-.10,z+.14],[x+.02,y-.02,z+.24],[x+w*.14,y-.14,z+.30],[x+w*.10,y-.24,z+.44]],[.03,.055,.06,.05,.035],(FINE,'#3a6a8a'),10,sc=None) # dragon coming out of the cloud
    Oe.dhead(m,x+w*.10,y-.22,z+.46,.2,.30)
def bowls(m,x0,x1,z,y): # rice, fruit and lights before the figures
    if m.lod:return
    br=(BRONZE,'#b8964a');n=max(3,int((x1-x0)/.34))
    for i in range(n):
        x=x0+(i+.5)*(x1-x0)/n;t=i%4
        if t==0:m.lathe([(0,0),(.05,0),(.045,.02),(.085,.07),(.088,.10),(.0,.10)],br,16,x,y,z);m.lathe([(.082,.098),(.060,.16),(.02,.20),(0,.205)],(LIME,'#f0ece0'),14,x,y,z)
        elif t==1:m.lathe([(0,0),(.05,0),(.03,.05),(.10,.085),(.105,.095),(0,.088)],(FINE,'#7a2418'),16,x,y,z);[m.lathe([(0,0),(.028,.012),(.032,.03),(.02,.052),(0,.055)],(FINE,c),9,x+a,y+b,z+d) for a,b,d,c in((-.04,.09,.02,'#c8502c'),(.04,.09,.02,'#d07a30'),(0,.09,-.04,'#b8402c'),(0,.14,0,'#d0702c'))]
        elif t==2:m.lathe([(0,0),(.045,0),(.03,.03),(.062,.07),(.055,.065),(0,.06)],br,14,x,y,z);m.lathe([(0,.08),(.006,.085),(.008,.10),(0,.125)],(GLOW,'#ffc060'),6,x,y,z)
        else:Oe.posy(m,x,y,z)
def bell(m,x,y,z,s,c='#5a6a58'): # bronze bell, its hook a dragon, a band of bosses
    k=(BRONZE,c);m.lathe([(.40,0),(.415,.02),(.41,.09),(.40,.11),(.405,.45),(.375,.72),(.33,.84),(.30,.88),(.0,.92)],k,32,x,y,z,sc=None) if 0 else m.lathe([(a*s,b*s) for a,b in((.36,0),(.415,0),(.415,.02),(.41,.09),(.40,.11),(.405,.45),(.375,.72),(.33,.84),(.30,.88),(.0,.92))],k,32,x,y,z)
    if m.lod:return
    m.tube([[x-.10*s,y+.90*s,z],[x-.08*s,y+1.04*s,z],[x+.05*s,y+1.08*s,z],[x+.10*s,y+.90*s,z]],.028*s,k,8)
    for q in range(4):
        a=q*PI/2+PI/4
        for i in range(3):
            for j in range(3):b=a+(i-1)*.17;r=(.375-.0*j)*s;m.lathe([(0,.0),(.016*s,.004*s),(0,.03*s)],k,6,0,0,0) if 0 else m.box(x+math.sin(b)*r-.012*s,y+(.60+j*.055)*s,z+math.cos(b)*r-.012*s,x+math.sin(b)*r+.012*s,y+(.62+j*.055)*s,z+math.cos(b)*r+.012*s,k,.004,.2)
def moktak(m,x,y,z,a=0,r=.085): # wooden fish of the service, on its cushion, with the stick
    m.push(x,y,z,a);m.box(-r*1.5,0,-r*1.4,r*1.5,.035,r*1.4,(CLOTH,'#8a3a2a'),.015,.3);m.lathe([(0,0),(r*.75,r*.15),(r,r*.7),(r*.8,r*1.35),(r*.3,r*1.6),(0,r*1.62)],(FINE,'#8a4a26'),16,0,.035,0);m.box(-r*.8,.035+r*.55,r*.4,r*.8,.035+r*.66,r*1.02,(FINE,'#1c120c'),.002,.3);m.tube([[r*1.6,.02,-.10],[r*1.7,.02,.16]],[.008,.016],(FINE,'#a8683a'),7);m.pop()
def cushions(m,P,y):[m.box(x-.30,y,z-.27,x+.30,y+.05,z+.27,(CLOTH,c),.022,.3) for (x,z),c in zip(P,('#8a8a80','#77796e','#948c78','#7c8288','#8a8a80','#948c78','#77796e','#8a8a80'))]
def inside(m,X,Z,b,ya,main,side,pk,w,aw=3.6,ah=1.15,big_=1.25,robe=None): # altar before a wall between two tall posts; figures, painting, canopy; guardians' altar on one side wall, the dead remembered on the other
    y=b+.012;zb=Z[0]+1.25;r=.17
    for s in(1,-1):column(m,s*(aw/2+.02),zb,b,ya,r,head=1);m.solid(s*(aw/2+.02)-r,zb-r,s*(aw/2+.02)+r,zb+r,b-1,b+3)
    m.box(-aw/2,b,zb-.05,aw/2,ya,zb+.05,(LIME,'#8a3a28'),.004,.8);m.solid(-aw/2,zb-.1,aw/2,zb+.1,b-1,b+3);sumi(m,-aw/2+.05,aw/2-.05,zb+.05,zb+1.55,y,ah);t=y+ah
    kw=robe or {};bud(m,main,0,t+.30*big_,zb+.68,big_,**kw);lotus(m,0,t,zb+.68,.47*big_,.31*big_);crown(m,0,t+.30*big_,zb+.68,big_) if main in('bos','gwa') else None;thou(m,0,t+.30*big_,zb+.68,big_) if main=='gwa' else None
    for s in(1,-1):
        if side:k=side if isinstance(side,str) else side[s>0];g=big_*.74;bud(m,k,s*(aw/2-.62),t+.28*g,zb+.66,g,**(robe or {}));lotus(m,s*(aw/2-.62),t,zb+.66,.46*g,.29*g,('#3a6a8a','#8a2c20','#c8a04a'));crown(m,s*(aw/2-.62),t+.28*g,zb+.66,g) if k in('bos','gwa') else None
    ph=min(ya-.42-(t+.25),2.5);m.push(0,t+.25,zb+.07);taeng(m,pk,min(aw-.75,ph*1.25),ph-.15);m.pop();canop(m,0,zb+.74,ya-.78,aw*.62,1.15,ya+.1)
    bowls(m,-aw/2+.25,aw/2-.25,zb+1.36,t);table(m,0,zb+2.05,y,1.25,.46,.60,'#5a1a12');m.push(0,y+.60,zb+2.05);cens(m,.26);m.pop();[Na.candle(m,s*.48,zb+2.05,y+.60,.36) for s in(1,-1)];moktak(m,.55,y,zb+2.75,.3);m.lathe([(0,0),(.06,.0),(.07,.03),(.085,.09),(.082,.09),(.06,.03),(0,.02)],(BRONZE,'#a8884a'),16,-.5,y+.03,zb+2.75)
    x=X[-1]-.15;sumi(m,x-.72,x,-.9+.25,.9+.25,y,.82,'#5e2a1a');m.push(x-.06,y+1.0,.25,-PI/2);taeng(m,'sjg',1.45,1.55);m.pop();m.push(x-.38,y+.82,.25);cens(m,.18);m.pop();[Na.candle(m,x-.38,.25+s*.5,y+.82,.30) for s in(1,-1)]
    x=X[0]+.15;sumi(m,x,x+.66,-.8+.25,.8+.25,y,.82,'#5e2a1a');[(m.box(x+.18,y+.82,.25+q-.10,x+.34,y+.87,.25+q+.10,(FINE,'#2a1a14'),.005,.3),m.box(x+.245,y+.87,.25+q-.055,x+.265,y+1.17,.25+q+.055,(FINE,'#d8c49a'),.008,.3)) for q in(-.45,0,.45)];m.push(x+.48,y+.82,.25);cens(m,.16);m.pop()
def thou(m,x,y,z,s): # the many arms: a fan of thirty-eight, each hand with something in it
    if m.lod:return
    R=np.random.default_rng(5);hb=proto(lambda q:(q.lathe([(0,-.035),(.020,-.02),(.026,.01),(.016,.040),(0,.055)],(GLAZE,'#ffffff'),9)),'hnd')
    M=[];O=[]
    for g in(1,-1):
        for j,(n,r,z0) in enumerate(((6,.44,-.03),(7,.56,-.055),(6,.68,-.08))):
            for i in range(n):
                a=-.62+(i+.25*(j%2))*(1.95/(n-1));e=np.array([g*math.cos(a)*r,.40+math.sin(a)*r,z0+.05*math.cos(a*2)])*s;o=np.array([g*.16,.42,-.05])*s;c=(o+e)/2+np.array([g*.03,-.07,-.01])*s;m.tube([(x+o[0],y+o[1],z+o[2]),(x+c[0],y+c[1],z+c[2]),(x+e[0],y+e[1],z+e[2])],[.030*s,.026*s,.017*s],GOLD,8,seg=.05)
                M.append(rotm(0,0,-g*(PI/2-a))*s);O.append((x+e[0],y+e[1],z+e[2]));u=np.array([g*math.cos(a),math.sin(a),0]);q=e+u*.06*s;k=(i+j*2+(g>0))%5;X_=(x+q[0],y+q[1],z+q[2])
                if k==0:m.lathe([(0,-.03*s),(.022*s,-.012*s),(.030*s,0),(.022*s,.012*s),(0,.03*s)],(GLAZE,'#b03a2c'),10,*X_)
                elif k==1:m.lathe([(0,0),(.012*s,.0),(.030*s,.03*s),(.034*s,.055*s),(.0,.03*s)],(FINE,'#d88a88'),10,*X_)
                elif k==2:m.tube([(x+e[0],y+e[1]-.03*s,z+e[2]),(x+e[0]+u[0]*.05*s,y+e[1]+.12*s,z+e[2])],.005*s,GD,5)
                elif k==3:m.lathe([(0,0),(.014*s,.0),(.020*s,.025*s),(.008*s,.045*s),(.012*s,.06*s),(0,.06*s)],(GLAZE,'#7a9a92'),10,*X_)
                else:m.push(*X_);m.poly([(math.cos(t)*.034*s,math.sin(t)*.034*s) for t in np.linspace(0,2*PI,13)[:-1]],.008*s,GD,.001);m.pop()
    m.scatter(hb,np.array(M),np.array(O),tint=.05,cols=[lin(GOLD[1])]*len(M))
# ---- the halls
def bul(lod,seed,X,Z,t,hc,r,roof_,n,key,furn,sh=.62,ov=1.55,hr=3.0,walls=None,out=1.5,ws=2.6,fl=True,kind='se',figs=3): # hall of worship on a platform: painted, bracket sets all round or, under a plain gable, at front and back only
    m=Mesh(seed,lod);rg=m.rg;X=np.array(X,float);Z=np.array(Z,float);w,d=X[-1]-X[0],Z[-1]-Z[0];b=t+.34;T=(-w/2-out,w/2+out,-d/2-out,d/2+out,t);tier(m,*T,0,rg,cap=.2);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,.85,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),));m.push(0,0,T[3]);stairs(m,ws,t,0,rg);m.pop()
    for s in(1,-1):m.push(s*T[1],0,d/2+.2,s*PI/2);stairs(m,1.2,t,0,rg,cheek=False);m.pop()
    f=walls or(lambda s,i:dict(style='door',kind=kind,low=.5,tr=.62,open_=1 if i==(len(X)-1)//2 else 0) if s=='F' else dict(style='plank',open_=1) if s in'RL' and i==(0 if s=='R' else len(Z)-2) else dict(style='wall'))
    for x,z in cols_(X,Z):m.lathe([(r*1.9,t-.02),(r*1.85,t+.10),(r*1.45,t+.15),(r*1.40,b+.02),(0,b+.02)],(GRAN,'#dcd4c8'),16 if not lod else 8,x,0,z);m.solid(x-r,z-r,x+r,z+r,-1,b+3)
    S,yc=outer(m,X,Z,w,d,b,hc,r,f,rg);F2=[S[0],S[1]] if roof_=='gab' else S;yax=dapo(m,F2,yc,n,corner=roof_!='gab');ya=yc+.35+(n+1)*TI+.02
    for s in(-1,1):m.box(-w/2,t-.02,s*d/2-.09,w/2,b-.02,s*d/2+.09,(GRAN,GR),.01,.8,ax=0);m.box(s*w/2-.09,t-.02,-d/2,s*w/2+.09,b-.02,d/2,(GRAN,GR),.01,.8,ax=2)
    for s in(-1,1):m.box(-w/2-.42,t-.30,s*d/2-.38,w/2+.42,t-.008,s*d/2+.38,(GRAN,'#cfc8ba'),.004,.8,ax=0);m.box(s*w/2-.38,t-.30,-d/2-.42,s*w/2+.38,t-.010,d/2+.42,(GRAN,'#cfc8ba'),.004,.8,ax=2)
    m.push(0,0,d/2+.40);m.box(-.9,t-.05,-.28,.9,t+.17,.22,(GRAN,'#dcd4c8'),.03,.6);m.floor(-.9,-.4,.9,.22,t+.17);m.pop();m.floor(-w/2,-d/2,w/2,d/2,b);[m.floor(s*w/2-.5,d/2-1.2 if 0 else Z[-2]+.2,s*w/2+.5,d/2-.2,b) for s in()]
    for s in(1,-1):q=(Z[-1]+Z[-2])/2;m.box(s*(w/2+.38)-.24,t-.05,q-.55,s*(w/2+.38)+.24,t+.17,q+.55,(GRAN,'#dcd4c8'),.03,.6);m.floor(s*(w/2+.38)-.3,q-.55,s*(w/2+.38)+.3,q+.55,t+.17)
    if roof_=='gab':
        gable(m,w,d+2*n*.30,yax,ov,1.25)
        for s in(1,-1):
            if lod:m.quad(*([[s*w/2,yc,d/2],[s*w/2,yc,-d/2],[s*w/2,yax+.9,-d/4],[s*w/2,yax+.9,d/4]][::1 if s>0 else -1]),(LIME,'#d8cfba'),seg=4)
            else:
                e=d/2;Y=lambda z:yax+.30+(e+ov*.2-abs(z))*.60;[m.box(s*w/2-.062,yc-.05,-e,s*w/2+.062,yax+.13,e,(LIME,'#e6dcc4'),.004,.8)]
                beamz(m,-e,e,yc+.25,s*(w/2+.06),.34,.16);[column(m,s*(w/2+.03),z,yc,Y(z)-.2,.13,base=False) for z in(Z[1],Z[-2])];beamz(m,-e*.55,e*.55,yax+.75,s*(w/2+.06),.26,.15)
                G=[(0,2.50),(.4,2.14),(.8,1.84),(1.2,1.55),(1.6,1.27),(2.,1.01),(2.4,.76),(2.8,.52),(3.1,.34)];zz=np.linspace(-3.1,3.1,27);yy=np.maximum(np.interp(np.abs(zz),*np.array(G).T),.14);v_=np.linspace(0,1,6)[None];P=np.stack([0*zz[:,None]*v_+s*(w/2+.066),yax+.10+(yy[:,None]-.10)*v_,zz[:,None]+0*v_],-1);m.grid(P[::-1] if s>0 else P,P[::-1 if s>0 else 1][...,[2,1]]/SC[LIME],(LIME,'#e6dcc4')) # plaster up to the rafters
    else:roof(m,w,d,n*.30,yax,ov=ov,hr=hr,figs=figs,lift=.62,cin=.36,slope=.66,big=.92)
    board_(m,key,sh,yc+.60,d/2+n*.30+.72,.24) if key else None
    if lod:return m
    umaru(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b+.006,7) if fl else None;coffers(m,-w/2+.25,-d/2+.25,w/2-.25,d/2-.25,ya,.60);furn(m,X,Z,b,ya);return m
def bwd(lod): # the main hall of Bongwonsa, about fifty years old, the board in Yi Gwang-sa's hand
    def g(m,X,Z,b,ya):inside(m,X,Z,b,ya,'sak','bos','ssk',0,4.2,1.15,1.35);cushions(m,[(-1.9,1.5),(-1.9,2.5),(1.9,1.5),(1.9,2.5),(-.5,2.6),(.5,2.6)],b+.012);J.drum(m,X[-1]-1.0,2.5,b+.02,.34);m.tube([[X[0]+.9,b,2.9],[X[0]+.9,b+1.5,2.9]],.03,RL,8) if 0 else None;bframe(m,X[0]+1.0,2.4,b+.012,.62)
    return bul(lod,2701,bay(3,11.6,1.14),[-4.0,-1.3,1.3,4.0],.95,3.25,.22,'hip',2,'s:大雄殿',g,.66,hr=3.3)
def sgd(lod): # Sinheungsa, rebuilt in 1794: the paint is six years old. On the altar the thousand-armed Avalokitesvara that the temple still keeps
    def g(m,X,Z,b,ya):inside(m,X,Z,b,ya,'gwa','bos','ami',0,3.7,1.10,1.15);cushions(m,[(-1.7,1.3),(1.7,1.3),(-.5,2.1),(.5,2.1)],b+.012);J.drum(m,X[-1]-.95,2.1,b+.02,.30);bframe(m,X[0]+.95,2.0,b+.012,.55)
    return bul(lod,2702,bay(3,10.2,1.16),[-3.6,-1.2,1.2,3.6],1.15,3.15,.21,'hip',2,'s:大雄殿',g,.60,hr=3.0,kind='diag')
def bmd(lod): # Bomunsa, restored in 1747: low, dark, the colours gone dull
    def g(m,X,Z,b,ya):inside(m,X,Z,b,ya,'sak','bos','ssk',0,3.2,1.0,1.05);cushions(m,[(-1.3,1.2),(1.3,1.2),(-.45,1.9),(.45,1.9)],b+.012);bframe(m,X[0]+.85,1.7,b+.012,.50)
    return bul(lod,2703,bay(3,8.4,1.14),[-3.2,-1.05,1.05,3.2],.62,2.75,.19,'gab',1,'s:大雄殿',g,.52,ov=1.35,out=1.3)
def small(seed,main,pk,key,robe=None,side='bos'): # hall of three bays by two with wing brackets
    def k(lod):
        X=bay(3,7.6,1.14);Z=[-2.5,-.4,2.5]
        def g(m,X,Z,b):
            y=b+.012;zb=Z[0]+.35;aw=3.0;sumi(m,-aw/2,aw/2,zb,zb+1.15,y,.95);t=y+.95;g_=.95;bud(m,main,0,t+.27,zb+.56,g_,**(robe or {}));lotus(m,0,t,zb+.56,.46*g_,.28);crown(m,0,t+.27,zb+.56,g_) if main=='bos' else None
            for s in(1,-1):q=.68;bud(m,side,s*1.02,t+.19,zb+.56,q,**(robe or {}));lotus(m,s*1.02,t,zb+.56,.45*q,.20,('#3a6a8a','#8a2c20','#c8a04a'));crown(m,s*1.02,t+.19,zb+.56,q) if side=='bos' else None
            m.push(0,t+.32,Z[0]+.16);taeng(m,pk,1.9,1.15);m.pop();bowls(m,-1.3,1.3,zb+1.0,t);table(m,0,zb+1.65,y,1.0,.42,.52,'#5a1a12');m.push(0,y+.52,zb+1.65);cens(m,.22);m.pop();[Na.candle(m,s*.38,zb+1.65,y+.52,.3) for s in(1,-1)];moktak(m,.5,y,zb+2.3,.3);cushions(m,[(-1.2,1.0),(1.2,1.0),(-.42,1.7),(.42,1.7)],y)
            if pk=='jij':
                for i in range(10):s=1 if i%2 else -1;z_=-1.75+(i//2)*.72;m.push(s*(X[-1]-.52),y+.02,z_,-s*PI/2);m.box(-.26,0,-.26,.26,.27,.24,(FINE,'#5a2418'),.01,.3);m.box(-.28,.27,-.28,.28,.80,-.24,(FINE,'#6a2c1c'),.01,.3);bud(m,'kin',0,.30,0,.80,robe=['#8c3a2c','#31517c','#3a6a4c','#7a5a2c','#6a3a5a'][(i//2+(s>0))%5],skin='#dcc4a0',hair='#1a1618');khat(m,0,.30,0,.80);m.pop()
            else:x=X[-1]-.12;m.push(x-.05,y+.9,-.7,-PI/2);taeng(m,'sjg',1.15,1.25);m.pop();sumi(m,x-.55,x,-1.35,-.05,y,.72,'#5e2a1a')
        return pav(lod,seed,X,Z,.50,.80,2.60,.15,lambda s,i:dict(style='door',kind='band',low=.45,open_=1 if i==1 else 0) if s=='F' else dict(style='plank',open_=1) if s=='L' and i==1 and pk!='jij' else V_,'gab',1.0,1.15,sign=key,sh=.44,steps=(('F',0,1.9),),boards=None,furn=g)
    return k
def khat(m,x,y,z,s): # crown of a king of the other world: a flat board on a cap, a beard
    if m.lod:return
    m.push(x,y+.80*s,z+.035*s);m.lathe([(.120*s,0),(.124*s,.05*s),(.110*s,.11*s),(.0,.13*s)],BKH,18);m.box(-.135*s,.125*s,-.13*s,.135*s,.145*s,.16*s,(FINE,'#241a17'),.003,.2);m.lathe([(0,0),(.014*s,.004*s),(0,.012*s)],G_,8,0,.055*s,.118*s);[m.tube([[a*.05*s,-.155*s,.085*s],[a*.05*s,-.24*s,.10*s],[a*.035*s,-.31*s,.095*s]],[.016*s,.012*s,.003*s],HAIR,6) for a in(-1,0,1)];m.pop()
def bframe(m,x,z,y,s): # small bell in a wooden frame beside the door
    w=.55*s+.1;[m.box(x+g*w-.035,y,z-.035,x+g*w+.035,y+1.25*s+.35,z+.035,RL,.008,.5) for g in(1,-1)];[m.box(x+g*w-.05,y,z-.25,x+g*w+.05,y+.08,z+.25,RL,.01,.4) for g in(1,-1)];m.box(x-w-.12,y+1.25*s+.33,z-.045,x+w+.12,y+1.25*s+.43,z+.045,RL,.012,.5);bell(m,x,y+.22*s,z,s);m.solid(x-w,z-.2,x+w,z+.2,y-1,y+1.3)
def ujg(lod): # the hall for the prince: his tablet, offerings, the board in the king's hand of 1752
    X=bay(3,7.8,1.14);Z=[-2.7,.9,2.5]
    def g(m,X,Z,b):
        y=b+.012;rg=m.rg;Db.canopy(m,0,Z[0]+1.55,b) if 0 else None;m.box(-1.1,y,Z[0]+.3,1.1,y+.42,Z[0]+1.45,RL,.02,.6);tcase(m,0,Z[0]+.85,y+.42,.60,.95);[blindc(m,s*1.25,Z[0]+1.5,y,2.1) for s in(1,-1)];table(m,0,Z[0]+2.15,y,1.7,.72,.78,LACB_);J.vessels(m,-.75,.75,Z[0]+1.86,Z[0]+2.46,y+.78) if not lod else None;table(m,0,Z[0]+2.95,y,.70,.42,.50,LACR_);m.push(0,y+.50,Z[0]+2.95);cens(m,.24);m.pop();[Na.candle(m,s*1.15,Z[0]+2.2,y,1.2) for s in(1,-1)];J.cab(m,-2.9,Z[0]+.5,y,1.2,1.6,.6,'#5a1a12');chest_(m,2.8,Z[0]+.6,y,'#8a2418',.52,.42)
        for i in range(3):fill(m,(X[i]+.15,X[i+1]-.15),(b,b+2.25),rg=rg,z=Z[1],**(DO if i==1 else D_))
        m.box(X[0],b+2.25,Z[1]-.06,X[3],b+2.95,Z[1]+.06,(LIME,'#efe8d6'),.004,.8)
    return pav(lod,2706,X,Z,.52,.80,2.60,.15,lambda s,i:None if s=='F' or(s in'RL' and i==(0 if s=='R' else 1)) else V_,'gab',1.0,1.2,sign='s:懿昭齋閣',sh=.44,steps=(('F',0,1.9),),cl=[(x,Z[1]) for x in X[1:-1]],furn=g)
def blindc(m,x,z,y,h): # curtain of red silk tied to the side
    if m.lod:return
    t=np.linspace(0,1,12);G=np.array([[[x+(u-.5)*(.55-.30*math.sin(min(1,v*1.25)*PI)**1),y+h*(1-v),z+.05*math.sin(u*22)+.02*v] for v in t] for u in np.linspace(0,1,17)]);m.grid(G,G[...,[0,1]]/1.2,(CLOTH,'#8e2a24'));m.grid(G[::-1]+[0,0,-.004],G[...,[0,1]]/1.2,(CLOTH,'#6a2420'))
def sng(lod): # one-bay shrine of the mountain spirit behind the main hall
    def g(m,X,Z,b):y=b+.012;sumi(m,-.95,.95,Z[0]+.15,Z[0]+.75,y,.80,'#5e2a1a');m.push(0,y+.95,Z[0]+.17);taeng(m,'sin',1.55,1.25);m.pop();m.push(0,y+.80,Z[0]+.55);cens(m,.18);m.pop();[Na.candle(m,s*.5,Z[0]+.5,y+.8,.28) for s in(1,-1)];cushions(m,[(0,.55)],y)
    return pav(lod,2707,[-1.4,1.4],[-1.2,1.2],.36,.60,2.25,.12,lambda s,i:dict(style='door',kind='band',low=.42,open_=1) if s=='F' else V_,'gab',.6,.85,steps=(('F',0,1.2),),furn=g,ceil=False)
def lru(key,seed): # raised open pavilion before the court, with the four things that are struck: drum, bell, wooden fish, cloud of bronze
    def k(lod):
        X=bay(3,8.4,1.1);Z=[-2.2,0,2.2]
        def g(m,X,Z,b):
            y=b+.01;J.drum(m,X[0]+1.35,-.1,y,.62);bframe(m,X[3]-1.35,-.1,y,.95)
            if lod:return
            m.push(-.62,y,-.9);F=(FINE,'#4a7a6a');t=np.linspace(0,1,22);r=.19*np.sin(np.clip(t*1.12,0,1)*PI)**.6+.02;m.tube(np.c_[-.75+1.5*t,1.55+.06*np.sin(t*6),0*t],r,F,16);m.poly([(.72,1.50),(1.05,1.78),(.98,1.55),(1.05,1.30)],.05,(FINE,'#a8402e'),.01);[m.poly([(x,1.68),(x+.22,1.68),(x+.10,1.90)],.03,(FINE,'#c8a04a'),.005) for x in(-.35,-.1,.15)];m.box(-.45,1.34,-.05,.45,1.385,.05,(FINE,'#1c1410'),.004,.3);[m.lathe([(0,0),(.035,.006),(0,.016)],(FINE,'#f0e8d0'),10,-.60,1.60,s*.13) for s in(1,-1)];[m.tube([[x,1.7,0],[x,2.35,0]],.007,ROPE,5) for x in(-.45,.45)];m.pop()
            m.push(.62,y+1.55,.9);a=np.linspace(0,2*PI,25)[:-1];m.poly(np.c_[np.cos(a)*(.33+.05*np.cos(a*6)),np.sin(a)*(.25+.05*np.cos(a*6))],.016,(BRONZE,'#8a7a4a'),.003);m.tube([[0,.24,0],[0,.80,0]],.006,ROPE,5);m.pop();sdesk(m,0,1.0,y,PI);mats(m,[(0,1.6),(-1.2,1.4),(1.2,1.4)],y)
        m=pav(lod,seed,X,Z,.30,1.20,2.50,.16,lambda s,i:'rail' if s in'FRL' else None,'hip',.9,1.25,hr=1.9,sign=key,sh=.42,figs=2,boards=None,cl=[(x,0) for x in X[1:-1]],steps=(('B',0,2.0),),furn=g)
        return m
    return k
def gate(key,seed): # gate of one bay under a tiled gable, the temple's name over the way in
    def k(lod):return pav(lod,seed,[-1.55,1.55],[-.95,.95],.22,.26,2.65,.15,lambda s,i:None if s=='F' else dict(style='plank',open_=1) if s=='B' else V_,'gab',.55,.95,sign=key,sh=.42,steps=(('F',0,1.9),('B',0,1.9)),boards=[],ceil=False)
    return k
def yos(lod,seed,key,nun=0): # where they lived: kitchen, a large heated room for sitting, eating and prayer with a small altar, rooms, an open floor
    X=np.array([-9.0,-6.0,-3.4,-.8,1.8,4.4,7.0]);Z=np.array([-2.3,2.3]);f=lambda s,i:({0:dict(style='plank',open_=1),1:W_,2:DO,3:D_,4:None,5:DO}[i] if s=='F' else ({0:dict(style='plank',open_=1),4:dict(style='plank')}.get(i,W_ if i in(1,3) else V_)) if s=='B' else V_)
    def g(m,X,Z,b):
        rg=m.rg;k=b+.013;J.stove(m,X[0]+1.5,-1.35,.42,rg);J.stove(m,X[1]-.75,-.0,.42,rg) if 0 else None;Bk_shelf(m,X[0]+.5,1.0,.42);tofu(m,X[0]+2.1,1.25,.42);[Na.jar_(m,X[0]+.45+i*.5,2.0-.3,.55,.42) for i in range(1)]
        x=(X[1]+X[4])/2;sumi(m,x-.9,x+.9,Z[0]+.14,Z[0]+.72,k,.62,'#5e2a1a');bud(m,'bos' if nun else 'ami',x,k+.62+.13,Z[0]+.42,.46);lotus(m,x,k+.62,Z[0]+.42,.22,.14);crown(m,x,k+.75,Z[0]+.42,.46) if nun else None;[Na.candle(m,x+s*.55,Z[0]+.5,k+.62,.26) for s in(1,-1)];moktak(m,x+.35,k,Z[0]+1.05,0,.07)
        cushions(m,[(x+(i-1.5)*1.15,z) for z in(.1,1.35) for i in range(4)],k);sdesk(m,X[1]+.75,-1.3,k,PI/2);sutras(m,X[4]-.55,-1.9,k);Hs.lampstand(m,X[3]+.3,.9,k)
        m.tube([[X[1]+.3,b+1.95,Z[0]+.25],[X[1]+1.9,b+1.95,Z[0]+.25]],.016,(FINE,'#8a6a48'),6);[robe_(m,X[1]+.55+i*.55,b+1.95,Z[0]+.27,c) for i,c in enumerate(('#7d7c74','#8a8880','#8e2c24'))]
        y=b+.006;table(m,(X[4]+X[5])/2,-1.6,y,1.1,.5,.34,'#6a3420');[m.lathe([(0,0),(.07,0),(.11,.05),(.105,.05),(.06,.01),(0,.01)],(FINE,'#5a2a18'),14,(X[4]+X[5])/2-.6+i*.24+.1,y+.34,-1.6) for i in range(4)]
        Hs.quilt(m,X[6]-.6,k,-1.5,0,['#8a8a80','#c9c0a8','#6f7468'],w=.8);sdesk(m,X[5]+.9,.2,k,0);Hs.lampstand(m,X[5]+.45,1.2,k);hats(m,X[5]+.5,b+1.75,Z[0]+.16)
    m=pav(lod,seed,X,Z,.38,.72,2.45,.135,f,'gab',.95,1.15,rooms=((X[1],X[4],-2.3,2.3),(X[5],X[6],-2.3,2.3)),inner=(('x',X[1],-2.3,2.3,0),('x',X[4],-2.3,2.3,0),('x',X[5],-2.3,2.3,0)),boards=[(X[4]+.06,-2.22,X[5]-.06,2.22)],sign=key,sh=.34,steps=(('F',X[0]+1.5,1.3),('F',(X[2]+X[3])/2,1.8),('F',(X[4]+X[5])/2,1.6)),ceil=False,furn=g)
    if not lod:m.box(X[0]+.1,.30,-2.2,X[1]-.1,.42,2.2,(EARTH2,'#8a7458'),0,.8)
    m.floor(X[0],-2.3,X[1]-.1,2.3,.42);return m
def Bk_shelf(m,x,z,y): # boards with wooden bowls, one set of four for each of them
    for j in range(3):m.box(x-.28,y+.55+j*.42,z-.9,x+.06,y+.58+j*.42,z+.9,(PLANK,'#8a6a48'),.005,.6);[m.lathe([(0,0),(.05,0),(.085,.06),(.08,.06),(0,.02)],(FINE,'#4a2014'),12,x-.10,y+.58+j*.42,z-.72+i*.24) for i in range(7)] if not m.lod else None
    [m.box(x-.26,y,z+s*.9-.02,x-.20,y+1.5,z+s*.9+.02,LOG,.005,.6) for s in(1,-1)]
def tofu(m,x,z,y): # bean curd: hand mill over a tub, the press under its stone, white blocks on a board
    if m.lod:return
    tub(m,x-.55,z,.30,.34,y) if 0 else m.lathe([(0,.03),(.28,.03),(.31,.34),(.34,.34),(.30,0),(0,0)][::-1],(PLANK,'#9a7a50'),18,x-.55,y,z);m.lathe([(0,.36),(.20,.36),(.21,.40),(.21,.48),(.03,.50),(0,.48)],(STONE,'#8a867e'),18,x-.55,y,z);m.box(x-.92,y+.33,z-.04,x-.18,y+.37,z+.04,(PLANK,'#8a6a48'),.005,.3);m.tube([[x-.40,y+.47,z],[x-.38,y+.64,z]],.014,LOG,6)
    m.box(x+.05,y+.0,z-.28,x+.62,y+.30,z+.24,(PLANK,'#a08058'),.01,.4);m.box(x+.10,y+.30,z-.24,x+.57,y+.40,z+.20,(CLOTH,'#e6dfcc'),.03,.3);m.box(x+.08,y+.40,z-.25,x+.59,y+.43,z+.21,(PLANK,'#8a6a48'),.005,.3);m.lathe([(0,0),(.17,.0),(.19,.08),(.14,.17),(0,.18)],(GRAN,'#b0a898'),12,x+.33,y+.43,z,wob=.1)
def sutras(m,x,z,y): # printed books on a low stand
    m.box(x-.45,y,z-.22,x+.45,y+.30,z+.22,(FINE,'#6a3420'),.01,.4);[Hs.book(m,x-.28+i*.28,y+.30,z,.1*i,4+i) for i in range(3)] if not m.lod else None
def robe_(m,x,y,z,c): # robe hanging over a rod
    if m.lod:return
    G=np.array([[[x+(u-.5)*(.42+.10*v),y+.02-1.25*v,z+.05+.028*math.sin(u*19+v*2)*min(1,v*3)] for v in np.linspace(0,1,9)] for u in np.linspace(0,1,15)]);m.grid(G,G[...,[0,1]]/1.2,(CLOTH,c));m.grid(G[::-1]-[0,0,.006],G[...,[0,1]]/1.2,(CLOTH,c))
def hats(m,x,y,z): # straw hats and a staff on pegs
    if m.lod:return
    [(m.push(x+i*.55,y,z+.03,0,PI/2-.12),m.lathe([(.30,0),(.17,.10),(.03,.20),(0,.21)],(MAT,'#c8b27a'),22),m.pop()) for i in range(2)];m.tube([[x+1.05,y-1.35,z+.05],[x+1.10,y+.35,z+.02]],.014,(FINE,'#6a4a2c'),7)
# ---- the nunnery above Dumopo and Cheongnyangsa below Cheonjangsan
def omd(lod): # hall of paradise of Mitasa at Dumopo: Amitabha of 1707, gilded again in 1744 and 1757, with Mahasthamaprapta and the Avalokitesvara of 1769
    def g(m,X,Z,b,ya):inside(m,X,Z,b,ya,'ami',('bos','bos'),'ami',0,3.5,1.05,1.15);cushions(m,[(-1.5,1.2),(1.5,1.2),(-.5,1.9),(.5,1.9),(-1.5,2.1),(1.5,2.1)],b+.012);J.drum(m,X[-1]-.95,1.9,b+.02,.30);bframe(m,X[0]+.95,1.8,b+.012,.55)
    return bul(lod,2731,bay(3,9.3,1.15),[-3.4,-1.1,1.1,3.4],.80,2.95,.20,'hip',1,'s:極樂殿',g,.56,ov=1.4,hr=2.8,out=1.4,figs=0)
def cld(lod): # the hall of Cheongnyangsa, a poor house: low, the paint old
    def g(m,X,Z,b,ya):inside(m,X,Z,b,ya,'bos','bos','ami',0,3.1,.98,1.0);cushions(m,[(-1.3,1.2),(1.3,1.2),(-.45,1.9)],b+.012);bframe(m,X[0]+.85,1.7,b+.012,.45)
    return bul(lod,2732,bay(3,8.0,1.14),[-3.1,-1.0,1.0,3.1],.48,2.65,.18,'gab',1,'s:淸凉寺',g,.48,ov=1.3,out=1.2)
WHT=(CLOTH,'#e9e4d6');CURD=(GLAZE,'#eae2cc')
def seok(m,x,z,y,a=0,nx=1,ny=1): # straw bales of soy beans
    m.push(x,y,z,a);Mk.sacks(m,0,0,0,nx,1,ny);m.pop()
def millb(m,x,z,y): # hand mill on a cross of wood over a wide tub, white running down from it
    m.solid(x-.42,z-.42,x+.42,z+.42,y-1,y+.8);tub(m,x,z,y,.50,.42,None);m.lathe([(.44,y+.30),(0,y+.30)],(GLAZE,'#e6dfca'),22,x,0,z);[m.box(x-(.62 if k else .05),y+.43,z-(.05 if k else .62),x+(.62 if k else .05),y+.49,z+(.05 if k else .62),(PLANK,'#8a6a48'),.008,.4) for k in(0,1)]
    m.lathe([(0,.49),(.27,.49),(.275,.60),(.262,.605),(.27,.615),(.27,.72),(.20,.75),(.06,.73),(0,.72)],(GRAN,'#9c968a'),26,x,y,z);m.tube([[x+.22,y+.70,z+.02],[x+.24,y+.96,z+.03]],.019,LOG,7);m.lathe([(.055,.755),(0,.755)],(GLAZE,'#d8c48a'),12,x,y,z);[m.tube([[x+math.cos(a)*.272,y+.60,z+math.sin(a)*.272],[x+math.cos(a)*.285,y+.52,z+math.sin(a)*.285],[x+math.cos(a)*.30,y+.33,z+math.sin(a)*.30]],[.014,.010,.016],(GLAZE,'#ece5d0'),5) for a in(.3,1.2,2.0,2.9,4.1,5.2)]
def hearth(m,x,z,y): # clay hearth with two great iron cauldrons: one simmers white, one is covered
    m.box(x-1.75,y,z-.72,x+1.75,y+.66,z+.72,(EARTHW,'#a4907a'),.06,.5);m.solid(x-1.75,z-.72,x+1.75,z+.72,y-1,y+.9)
    for s in(1,-1):
        q=x+s*.85;m.lathe([(0,.60),(.45,.68),(.60,.80),(.66,.86),(.68,.85),(.63,.74),(.60,.64)][::-1],IRN,28,q,y,z);[m.box(q+a*.66-.05,y+.78,z-.06,q+a*.66+.05,y+.82,z+.06,IRN,.008,.4) for a in(1,-1)]
        if s>0:m.lathe([(.58,.80),(0,.80)],(GLAZE,'#ece6d4'),26,q,y,z);[m.lathe([(0,0),(r,.006),(r*.9,.02),(0,.03)],(GLAZE,'#f4efe2'),8,q+a,y+.80,z+b) for a,b,r in((.2,.1,.06),(-.25,.2,.08),(.05,-.28,.07),(-.12,-.06,.05),(.34,-.16,.05),(-.36,-.14,.06))];m.tube([[q+.30,y+.78,z+.1],[q+.62,y+1.10,z+.34],[q+.86,y+1.34,z+.5]],[.03,.018,.018],(PLANK,'#9a7a50'),7)
        else:m.lathe([(0,.94),(.05,.935),(.06,.90),(.60,.885),(.62,.86),(0,.86)][::-1],(PLANK,'#8a6c48'),24,q,y,z);m.box(q-.20,y+.90,z-.035,q+.20,y+.955,z+.035,(PLANK,'#6e5234'),.01,.4)
        m.box(q-.24,y+.02,z+.715,q+.24,y+.40,z+.735,(STONE,'#14100e'),.02);[m.tube([[q+a*.10,y+.06+.03*i,z+.50],[q+a*.14,y+.05+.05*i,z+1.05+.12*i]],.030,BARK,6) for i,a in enumerate((-1,.2,1.1))];[m.lathe([(.05,0),(.035,.09),(0,.20)],(GLOW,'#ff9a3c'),6,q+a,y+.08,z+.70) for a in(-.09,.03,.10)]
def strain(m,x,z,y): # bag of hemp hung on a cross of sticks over a jar, the milk drips through
    m.solid(x-.34,z-.34,x+.34,z+.34,y-1,y+1.2)
    jar=(GLAZE,'#4a3020');m.lathe([(0,0),(.26,0),(.40,.30),(.42,.46),(.34,.66),(.36,.70),(.32,.70),(.30,.60),(0,.56)],jar,24,x,y,z);[m.box(x+s*.17-.02,y+.71,z-.50,x+s*.17+.02,y+.75,z+.50,(PLANK,'#8a6a48'),.005,.4) for s in(1,-1)]
    t=np.linspace(0,2*PI,25);v=np.linspace(0,1,8);R=.30*np.sin(np.clip(v*.9+.14,0,1)*PI)**.55;G=np.stack([np.stack([x+np.cos(t)*r*(1+.05*np.sin(t*7+q*4)),np.full(25,y+.76+.46*q),z+np.sin(t)*r*(1+.05*np.sin(t*7+q*4))],-1) for q,r in zip(v,R)],1);m.grid(G,G[...,[0,1]]/1.1,(CLOTH,'#ddd4bd'),flip=True);m.lathe([(0,0),(.05,.02),(.03,.10),(.07,.18),(0,.16)],(CLOTH,'#d6ccb4'),10,x,y+1.19,z)
def press(m,x,z,y,a=0,st=2): # wooden mould lined with cloth, a lid and stones on it; the whey runs into a tub
    m.push(x,y,z,a);[m.box(s*.62-.05,0,-.34,s*.62+.05,.46,.34,(PLANK,'#7e6244'),.01,.5) for s in(1,-1)];m.box(-.74,.46,-.40,.74,.51,.40,(PLANK,'#8e7050'),.008,.7);m.box(-.46,.51,-.32,.46,.74,.32,(PLANK,'#a08258'),.01,.6);m.box(-.43,.70,-.29,.43,.775,.29,WHT,.02,.5);[m.grid(np.array([[[u*.46,.76-.16*v+.02*math.sin(u*14),s*(.325+.02*v)] for v in(0,.5,1)] for u in np.linspace(-1,1,15)])[::-1 if s>0 else 1],np.array([[[u,v] for v in(0,.1,.2)] for u in np.linspace(0,1,15)]),WHT) for s in(1,-1)]
    m.box(-.41,.775,-.27,.41,.81,.27,(PLANK,'#8a6a48'),.006,.5);rk=m.rg;[m.lathe([(0,0),(r,.01),(r*1.06,r*.5),(r*.7,r*.98),(0,r*1.02)],(GRAN,c),12,q,.81,w,wob=.12) for q,w,r,c in((-.17,0,.17,'#a8a092'),(.17,.02,.15,'#98907f'))][:st];m.solid(-.74,-.40,.74,.40,-1,.9);m.pop()
def curds(m,x0,x1,z0,z1,y,s=.125,miss=0): # blocks of bean curd, set out in rows
    R=m.rg;n=int((x1-x0)/(s+.02));k=int((z1-z0)/(s+.02))
    for i in range(n):
        for j in range(k):
            if i*k+j>=n*k-miss:continue
            a=x0+(i+.5)*(x1-x0)/n;b=z0+(j+.5)*(z1-z0)/k;m.push(a,y,b,R.uniform(-.05,.05));m.box(-s/2,0,-s/2,s/2,s*.62,s/2,CURD,.012,.4);m.pop()
def cbox(m,x,z,y,a=0,n=2,open_=0): # lacquered carrying box in tiers with a lid, corded for the pole
    m.push(x,y,z,a);h=.20
    for i in range(n):m.box(-.36,h*i,-.27,.36,h*(i+1)-.012,.27,(FINE,'#6e2a1c'),.012,.4)
    Y=h*n
    if open_:curds(m,-.31,.31,-.22,.22,Y-.03)
    else:m.box(-.385,Y-.01,-.295,.385,Y+.05,.295,(FINE,'#5a2014'),.014,.4)
    [m.tube([[s*.20,0,.285],[s*.20,Y+(.06 if not open_ else .0),.30],[s*.20,Y+(.06 if not open_ else .0),-.30],[s*.20,0,-.285]],.010,ROPE,6) for s in(1,-1)];m.solid(-.37,-.28,.37,.28,-1,Y);m.pop()
def tfh(lod): # where the bean curd for the royal tomb was made: open to the court, hearth at the back, mills, strainer, presses, water
    X=np.linspace(-5.2,5.2,5);Z=[-2.5,2.5]
    def g(m,X,Z,b):
        if lod:m.box(-2.6,b,-2.2,.9,b+.66,-.8,(EARTHW,'#a4907a'));m.box(1.6,b,-1.2,3.0,b+.8,-.5,(PLANK,'#a08258'));return
        y=b+.006;m.box(X[0]+.1,b-.10,Z[0]+.1,X[-1]-.1,y,Z[1]-.1,(EARTH2,'#8a7860'),0,.8)
        hearth(m,-.9,-1.45,y);millb(m,-4.0,-1.2,y);millb(m,-3.9,.95,y);strain(m,1.72,-1.55,y);press(m,3.9,-1.55,y,.03);press(m,4.05,.35,y,PI/2-.06,1)
        [m.box(*q,(PLANK,'#8e7050'),.01,.5) for q in((1.45,y,.10,2.75,y+.30,.95),(1.45,y+.30,.10,2.75,y+.50,.15),(1.45,y+.30,.90,2.75,y+.50,.95),(1.45,y+.30,.15,1.50,y+.50,.90),(2.70,y+.30,.15,2.75,y+.50,.90))];m.quad([1.50,y+.44,.90],[2.70,y+.44,.90],[2.70,y+.44,.15],[1.50,y+.44,.15],(GLAZE,'#8b958a'),seg=.5);curds(m,1.56,2.64,.20,.86,y+.372,.14,3);m.solid(1.45,.10,2.75,.95,y-1,y+.5)
        table(m,-.9,1.05,y,2.1,.72,.62,'#8a6a46');curds(m,-1.82,-.35,.78,1.32,y+.62,.13,2);m.box(-.20,y+.62,.95,.06,y+.625,1.17,(CLOTH,'#d8d0bc'),.002,.3);m.box(-.14,y+.626,1.02,.0,y+.640,1.05,IRN,.002,.2);m.solid(-1.95,.69,.15,1.41,y-1,y+.62)
        [Na.jar_(m,X[0]+.55+i*.66,Z[0]+.55,.62-.08*i,y) for i in range(2)];seok(m,4.35,-.50,y,PI/2,1,2) if 0 else None;tub(m,.75,.25,y,.34,.36,None);m.lathe([(.30,y+.26),(0,y+.26)],(GLAZE,'#d8cfae'),18,.75,0,.25) # whey and lees
        m.tube([[X[0]+.2,y+2.0,Z[0]+.3],[X[2]-.3,y+2.0,Z[0]+.3]],.020,LOG,6);[m.grid((lambda G:np.concatenate([G,G[::-1]+[0,0,.008]],0))(np.array([[[X[0]+.6+i*.85+(u-.5)*.62,y+2.0-.70*v,Z[0]+.33+.03*math.sin(u*15+i)] for v in np.linspace(0,1,5)] for u in np.linspace(0,1,12)])),np.zeros((24,5,2))+.1,WHT) for i in range(4)]
        [(m.lathe([(0,0),(.08,.02),(.12,.09),(.115,.09),(0,.015)],(FINE,'#b08a4a'),14,-.9+i*.3+.9,y+1.55,Z[0]+.16)) for i in range(0)]
    f=lambda s,i:None if s=='F' else dict(style='plank',open_=1) if s=='L' else (dict(BA) if i in(1,2) else V_) if s=='B' else V_
    return pav(lod,2733,X,Z,.16,.20,2.55,.14,f,'gab',.55,1.15,steps=(),boards=[],ceil=False,furn=g)
def tfo(lod): # before the tofu house: beans soaking and sorted, boxes packed for the tomb, kindling
    m=Mesh(2734,lod)
    if lod:m.box(-1.9,0,-.7,-.5,.5,.7,(MAT,'#c8b27a'));m.box(.5,0,-.4,1.7,.45,.4,(FINE,'#6e2a1c'));return m
    seok(m,-2.1,-.65,0,.05,2,2);m.solid(-2.6,-1.0,-1.2,-.2,-1,.7);tub(m,-.25,-.75,0,.42,.44,None);m.lathe([(.37,.32),(0,.32)],(GLAZE,'#c8b88a'),20,-.25,0,-.75);m.quad([-2.3,.022,1.25],[-.35,.022,1.25],[-.35,.022,.10],[-2.3,.022,.10],(MAT,'#c8b27a'),seg=.5)
    bn=proto(lambda q:q.lathe([(0,0),(.009,.003),(.010,.009),(0,.014)],(FINE,'#ffffff'),5),'bean');R=m.rg;n=900;a=R.uniform(0,2*PI,n);r=.42*np.sqrt(R.uniform(0,1,n));m.scatter(bn,np.stack([np.diag([1.3]*3)]*n),np.c_[-1.35+np.cos(a)*r*1.5,.022+np.maximum(0,.05-.10*r),.68+np.sin(a)*r],tint=.12,cols=[lin('#d8bc78')]*n)
    cbox(m,.85,-.15,0,.06,2);cbox(m,1.75,-.05,0,-.10,2);cbox(m,1.25,.85,0,.5,1,1);m.tube([[.3,.02,-.75],[2.4,.05,-.68]],.030,(PLANK,'#a08258'),8);return m
def ama(lod,seed=2735): # small house of two or three nuns beside the temple: kitchen, a room with a shelf for the Buddha, an open floor
    X=np.array([-4.3,-1.9,.6,2.6,4.6]);Z=np.array([-1.8,1.8]);f=lambda s,i:({0:dict(style='plank',open_=1),1:DO,2:None,3:DO}[i] if s=='F' else {0:dict(style='plank'),1:W_}.get(i,V_) if s=='B' else V_)
    def g(m,X,Z,b):
        k=b+.013;J.stove(m,X[0]+1.0,-1.0,.30,m.rg) if 0 else None;x=(X[1]+X[2])/2;sumi(m,x-.55,x+.55,Z[0]+.14,Z[0]+.58,k,.52,'#5e2a1a');bud(m,'bos',x,k+.52+.10,Z[0]+.36,.36);lotus(m,x,k+.52,Z[0]+.36,.17,.11);crown(m,x,k+.62,Z[0]+.36,.36);[Na.candle(m,x+s*.38,Z[0]+.42,k+.52,.22) for s in(1,-1)];cushions(m,[(x-.5,.3),(x+.5,.3)],k);moktak(m,x+.30,k,Z[0]+.86,0,.06)
        Hs.quilt(m,X[3]+1.0,k,-1.2,0,['#8a8a80','#c9c0a8','#6f7468'],w=.8);sdesk(m,X[3]+.9,.3,k,0);Hs.lampstand(m,X[3]+.4,1.0,k);m.tube([[X[3]+.2,b+1.85,Z[0]+.25],[X[4]-.2,b+1.85,Z[0]+.25]],.016,(FINE,'#8a6a48'),6);[robe_(m,X[3]+.55+i*.6,b+1.85,Z[0]+.27,c) for i,c in enumerate(('#7d7c74','#8a8880'))]
        Na.jar_(m,X[0]+.5,-1.2,.5,.32);tub(m,X[0]+1.5,-1.1,.32,.28,.28,None)
    m=pav(lod,seed,X,Z,.30,.58,2.30,.12,f,'gab',.75,1.0,rooms=((X[1],X[2],-1.8,1.8),(X[3],X[4],-1.8,1.8)),inner=(('x',X[1],-1.8,1.8,0),('x',X[2],-1.8,1.8,0),('x',X[3],-1.8,1.8,0)),boards=[(X[2]+.06,-1.72,X[3]-.06,1.72)],steps=(('F',X[0]+1.2,1.1),('F',(X[1]+X[2])/2,1.3),('F',(X[2]+X[3])/2,1.4)),furn=g)
    if not lod:m.box(X[0]+.1,.22,-1.7,X[1]-.1,.32,1.7,(EARTH2,'#8a7458'),0,.8)
    m.floor(X[0],-1.8,X[1]-.1,1.8,.32);return m
# ---- outside
def jgb(lod): # the pavilion of 1771 over the stone "old site of Jeongeobwon"
    k='刻'
    def g(m,X,Z,b):
        y=b;m.box(-.62,y-.1,-.42,.62,y+.30,.42,(GRAN,'#cfc7ba'),.03,.4);m.box(-.285 if 0 else -.31,y+.30,-.145,.31,y+1.54,.145,(STONE,'#2c2b2e'),.008,.4);m.solid(-.62,-.42,.62,.42,y-1,y+2.3)
        r=[(-.52,1.54),(.52,1.54),(.56,1.62),(.40,1.74),(.22,1.86),(0,1.94),(-.22,1.86),(-.40,1.74),(-.56,1.62)];m.push(0,y,0);m.poly(r,.62,(GRAN,'#c8c0b2'),.03);m.box(-.58,1.60,-.34,.58,1.65,.34,(GRAN,'#c8c0b2'),.015,.4);m.box(-.05,1.92,-.22,.05,2.04,.22,(GRAN,'#c0b8aa'),.02,.3);m.pop()
        if lod:return
        L=(GRAN,'#d8d0c0');m.push(0,y+.92,.1462);Hu.runs(m,'淨業院舊基',0,0,.205,vert=True,col=L,n=64);m.pop();m.push(0,y+.92,-.1462,PI);[Hu.runs(m,t,q,dy,.072,vert=True,col=L,n=34) for t,q,dy in(('皇朝正德十六年辛巳六月初四日後',.16,0),('二百五十一年',.05,.30),('辛卯九月初六日立',-.06,.20),('前後皆親書',-.17,.28))];m.pop()
    m=pav(lod,2710,[-1.45,1.45],[-1.45,1.45],.42,.52,2.35,.15,lambda s,i:dict(style='bars',low=.02) if 0 else None,'hip',.95,1.05,hr=1.15,figs=1,big=.62,boards=[],sign='s:前峯後巖於千萬年',sh=.30,steps=(('F',0,1.5),),furn=g)
    for a in(0,PI/2,PI,-PI/2): # palisade of red posts between the columns, open in front
        m.push(0,0,0,a);R=[(-1.30,-.55),(.55,1.30)] if a==0 else [(-1.30,1.30)]
        for x0,x1 in R:[m.box(x0,.52+h,1.42,x1,.58+h,1.48,RL,.006,.6) for h in(.16,.92)];n=max(2,int((x1-x0)/.16));[m.box(x0+(x1-x0)*i/n-.022,.52,1.43,x0+(x1-x0)*i/n+.022,1.70,1.475,RL,.006,.6) for i in range(n+1)];m.solid(x0,1.35,x1,1.55,-1,1.7)
        m.pop()
    return m
def dmr(lod): # the rock on the peak opposite with the three characters, King Yeongjo's hand
    m=Mesh(2711,lod);rg=m.rg;rock(m,rg,0,-1.2,-1.6,3.1,5.6,2.3,RK2,211,.07,n_(m,40,12),face=.30);[rock(m,rg,x,-1.0,z,a,h,c,RK,q,.11,n_(m,24,8)) for x,z,a,h,c,q in((-3.3,-1.8,1.9,4.0,1.8,212),(3.2,-2.0,2.0,3.3,1.9,213),(2.3,.3,1.1,1.7,.9,214),(-2.5,.5,1.2,1.5,.9,215))]
    m.push(0,0,.335);Hu.runs(m,'東望峰',0,2.05,.78,vert=True,n=56);m.pop();[m.solid(*q,-2,4) for q in((-5,-3.8,5,-.1),(-3.4,-.2,-1.6,1.1),(1.4,-.2,3.2,1.0))];return m
def tap(lod): # old pagoda of five storeys beside Mitasa, which gave Tapgol its name; a smaller one of three beside it stands for nothing recorded and is left out
    m=Mesh(2712,lod);k=(GRAN,'#c2b9aa');kd=(GRAN,'#b4ab9c');m.box(-1.05,-.4,-1.05,1.05,.14,1.05,kd,.03,.5);m.box(-.86,.14,-.86,.86,.34,.86,k,.03,.5);m.box(-.66,.34,-.66,.66,.98,.66,kd,.015,.5);m.box(-.80,.98,-.80,.80,1.12,.80,k,.03,.5)
    if not lod:[(m.push(0,0,0,a*PI/2),[m.box(x-.05,.34,.655,x+.05,.98,.675,k,.005,.4) for x in(-.60,0,.60)],m.pop()) for a in range(4)]
    y=1.12;w=.46
    for i in range(5):
        h=.58 if i==0 else .30-.015*i;m.box(-w,y,-w,w,y+h,w,k,.01,.4)
        if not lod:[(m.push(0,0,0,a*PI/2),[m.box(x-.035,y+.01,w-.004,x+.035,y+h-.01,w+.012,kd,.004,.3) for x in(-w+.045,w-.045)],m.pop()) for a in range(4)]
        y+=h;e=w+.30-.01*i
        for j in range(3):m.box(-w-.08-.06*j,y+.045*j,-w-.08-.06*j,w+.08+.06*j,y+.045*(j+1),w+.08+.06*j,kd,.004,.5)
        y+=.135;n=9;u=np.linspace(-1,1,n);G=lambda q,t:np.stack([np.broadcast_to(u*q,(n,))*1.,np.full(n,y+t)+.05*np.abs(u)**4*(t<.07),np.full(n,q)],-1);hh=.20
        for a in range(4):m.push(0,0,0,a*PI/2);P=np.stack([np.stack([u*w,np.full(n,y),np.full(n,w)],-1),G(e,-.0),G(e,.06),G(e*.80,.10),G(w*.86,hh)],1);m.grid(P,P[...,[0,1]]/1.3,k);m.pop()
        m.box(-w*.84,y+hh-.03,-w*.84,w*.84,y+hh+.03,w*.84,kd,.01,.4);y+=hh+.03;w*=.875
    m.box(-.20,y,-.20,.20,y+.14,.20,k,.02,.3);m.lathe([(0,0),(.16,.02),(.17,.10),(.10,.18),(.05,.20),(.10,.26),(.06,.34),(0,.38)],k,14,0,y+.14,0);m.solid(-1.05,-1.05,1.05,1.05,-1,5);return m
def bdo(lod): # bell-shaped stones over the ashes of abbots
    m=Mesh(2713,lod);k=[(GRAN,c) for c in('#b9b0a0','#aaa292','#c2b9aa')]
    for i,(x,z,s) in enumerate(((-1.7,0,1.0),(.1,-.35,1.2),(1.9,.1,.85))):
        m.box(x-.58*s,-.3,z-.58*s,x+.58*s,.16,z+.58*s,k[i],.04,.5);m.lathe([(a*s,.16+b*s) for a,b in((.46,0),(.48,.10),(.38,.18),(.0,.18))],k[(i+1)%3],8 if i%2 else 20,x,0,z);m.lathe([(a*s,.34+b*s) for a,b in((.33,0),(.40,.10),(.415,.45),(.38,.75),(.27,.98),(.14,1.06),(.12,1.12),(.17,1.18),(.15,1.27),(.05,1.34),(0,1.36))],k[i],24 if not lod else 10,x,0,z);m.solid(x-.55*s,z-.55*s,x+.55*s,z+.55*s,-1,2)
    return m
def spr(lod): # water led from the hill in a hollowed log into a stone trough, gourds on the rim
    m=Mesh(2714,lod);k=(GRAN,'#b4aa9a');w,d,h=1.15,.62,.62
    for a,l,q in((0,w,d),(PI,w,d),(PI/2,d-.155,w),(-PI/2,d-.155,w)):m.push(0,0,0,a);m.box(-l,-.3,q-.16,l,h,q,k,.03,.5);m.pop()
    m.quad([-w+.1,h-.10,d-.1],[w-.1,h-.10,d-.1],[w-.1,h-.10,-d+.1],[-w+.1,h-.10,-d+.1],(GLAZE,'#4a5a54'),seg=.6);m.tube([[.2,1.32,-3.2],[.1,1.12,-1.4],[0,.98,-.28]],.075,LOG,10);[m.tube([[x-.35,-.4,z],[x+.08,y+.12,z]],.035,LOG,6) or m.tube([[x+.45,-.4,z],[x-.02,y+.12,z]],.035,LOG,6) for x,z,y in((.1,-1.3,1.12),(.19,-2.9,1.28))]
    if not lod:m.tube([[0,.95,-.26],[0,.85,-.16],[0,.55,-.11]],[.020,.016,.022],(GLAZE,'#a8bcb8'),8);[(m.lathe([(0,0),(.07,.02),(.095,.07),(.09,.07),(.0,.012)],(FINE,'#b08a4a'),14,x,h,z),m.tube([[x+.08,h+.05,z],[x+.26,h+.07,z+.03]],.012,(FINE,'#b08a4a'),6)) for x,z in((.75,d-.08),(-.8,d-.1))];[m.box(x-.3,-.25,d+.15,x+.3,.06,d+.7,(GRAN,'#a89e8e'),.04,.4) for x in(-.5,.35)]
    m.solid(-w,-d,w,d,-1,h);return m
def lin_(lod): # grey robes and a red one drying
    m=Mesh(2715,lod);[m.tube([[s*2.4,-.4,0],[s*2.4,2.0,0]],.034,LOG,6) for s in(1,-1)];m.tube([[-2.4,1.92,0],[2.4,1.92,0]],.022,LOG,6)
    for i,(x,w,h,c) in enumerate(((-1.75,.95,1.25,'#8a8a82'),(-.62,.85,1.05,'#a09e94'),(.35,.72,.9,'#7d7c74'),(1.42,1.05,.95,'#8e3428'))):
        n=3 if lod else 15
        for g in(1,-1):G=np.array([[[x+(u-.5)*w,1.95-(h*v if g>0 else h*.8*v),g*(.03+.05*v)+.030*math.sin(u*17+i)*v] for v in np.linspace(0,1,2 if lod else 8)] for u in np.linspace(0,1,n)]);m.grid(G if g>0 else G[::-1],G[...,[0,1]]/1.2,(CLOTH,c));m.grid((G if g<0 else G[::-1])-[0,0,g*.006],G[...,[0,1]]/1.2,(CLOTH,c))
    [m.solid(s*2.4-.05,-.05,s*2.4+.05,.05,-1,2) for s in(1,-1)];return m
def trc(lod,L=6.,h=1.8): # retaining wall of field stones under dressed edge stones; y=0 is the lower court, the edge at z=0
    m=Mesh(2716+int(L),lod);rg=m.rg;m.push(0,0,-.0);n=4;yy=np.linspace(-.35,h-.22,n+1)
    for j in range(n):
        x=-L/2
        while x<L/2-.01:
            w=min(rg.uniform(.45,1.05)*(2.2 if lod else 1),L/2-x);w=L/2-x if L/2-x-w<.3 else w;q=.04*(n-j);m.box(x+.008,yy[j],-.5,x+w-.008,yy[j+1]-.012,q+rg.uniform(-.015,.02)-.08,(GRAN,['#b0a696','#a49a8a','#bcb2a2','#9c9488'][rg.integers(0,4)]),.035,.5);x+=w
    k=int(round(L/1.5));[m.box(-L/2+L*i/k+.005,h-.24,-.55,-L/2+L*(i+1)/k-.005,h,.03,(GRAN,'#c9c0b0'),.02,.5) for i in range(k)];m.box(-L/2,-.3,-.45,L/2,h-.25,-.20,(GRAN,'#5a5248'),0,2);m.pop();m.solid(-L/2,-.45,L/2,.06,-1,h-.05);strand(m,-L/2,L/2,h);return m
def strand(m,x0,x1,h): # paved strip behind the edge: the ground of the map is too coarse for an upright step, it slopes away under these slabs
    m.box(x0,h-.30,-4.45,x1,h-.03,-.54,(EARTH2,'#8a7a5e'),0,2);slabs(m,x0,-4.45,x1,-.54,h-.01,m.rg,.9) if not m.lod else m.quad([x0,h,-.5],[x1,h,-.5],[x1,h,-4.45],[x0,h,-4.45],(GRAN,'#a89e8c'),seg=2);m.floor(x0,-4.5,x1,.04,h+.01)
def trs(lod,h=1.8): # stair in such a wall
    m=Mesh(2719,lod);m.push(0,0,0);stairs(m,2.4,h,0,m.rg);m.pop();m.box(-1.5,-.3,-.55,1.5,h,-.0,(GRAN,'#b4aa9a'),.02,.5);m.floor(-1.2,-.6,1.2,.02,h);strand(m,-1.5,1.5,h);[m.solid(s*1.36-.14,-.5,s*1.36+.14,2.6,-1,.9) for s in()];return m
def tst(lod):
    m=Mesh(1,lod)
    for i,k in enumerate(('ami','sak','bos','jij','gwa','kin')):
        x=(i-2.5)*1.25
        if k!='kin':lotus(m,x,0,.05,.46,.34)
        y=.34 if k!='kin' else .36;kw=dict(robe='#8c3a2c',skin='#d8b08a',hair='#1a1618') if k=='kin' else dict(robe='#5a6a4a',skin='#e6d8c0',hair='#3c5a4a') if k=='jij' else {}
        bud(m,k,x,y,0,1.,**kw);crown(m,x,y,0,1.) if k in('bos','gwa') else None
    return m
KIND=dict(tst=tst,bwd=bwd,sgd=sgd,bmd=bmd,cnd=small(2704,'jij','jij',None,dict(robe='#4f6a58',skin='#e6dcc8',hair='#3c5a4a'),'jij'),mtd=small(2705,'ami','ami',None),ujg=ujg,sng=sng,lru=lru('s:雨花樓',2708),lrb=lru('s:奉元寺',2708),gts=gate('s:新興寺',2721),gtb=gate('s:普門寺',2721),yoa=lambda l:yos(l,2709,'s:尋劍堂'),yob=lambda l:yos(l,2720,None,1),
 omd=omd,cld=cld,tfh=tfh,tfo=tfo,ama=ama,gtm=gate('s:彌陀寺',2721),
 jgb=jgb,dmr=dmr,tap=tap,bdo=bdo,spr=spr,lin=lin_,tr6=lambda l:trc(l,6.),tr3=lambda l:trc(l,3.),trs=trs)
RAW={'tst','dmr','tap','bdo','spr','lin','tr6','tr3','trs','bwd','sgd','tfo'};DULL={'bmd','jgb','cld','omd'};SHR=set();KEEP=Jh.KEEP+('petal','bflower','hnd')
_y=(-9.,7.,-2.3,2.3,((2.76,2.85),(3.10,3.36)),((2.38,2.46),),((1.64,1.70),(2.26,2.46)))
SEAL=dict(cnd=(-3.8,3.8,-2.5,2.5,((3.0,3.09),(3.34,3.46)),((2.61,2.69),),()),mtd=(-3.8,3.8,-2.5,2.5,((3.0,3.09),(3.34,3.46)),((2.61,2.69),),()),ujg=(-3.9,3.9,-2.7,2.5,((3.0,3.09),(3.34,3.46)),(),()),yoa=_y,yob=_y,sng=(-1.4,1.4,-1.2,1.2,((2.45,2.54),(2.79,3.02)),((2.06,2.14),),()),
  omd=(-4.65,4.65,-3.4,3.4,((3.64,3.72),(4.04,4.12)),((3.02,3.10),),()),cld=(-4.,4.,-3.1,3.1,((3.02,3.10),(3.42,3.50)),((2.40,2.48),),()),ama=(-4.3,4.6,-1.8,1.8,((2.48,2.56),(2.84,3.04)),((2.09,2.17),),()),
  bwd=(-5.8,5.8,-4.,4.,((4.08,4.17),(4.49,4.58)),((3.47,3.55),),()),sgd=(-5.1,5.1,-3.6,3.6,((.92,.985),(4.18,4.27)),((3.57,3.65),),()),bmd=(-4.2,4.2,-3.2,3.2,((3.26,3.34),(3.66,3.74)),((2.64,2.72),),()))
def seal(m,kind): # thin boards inside the walls where two beams meet: no daylight through the joints
    x0,x1,z0,z1,al,fr,bk=SEAL[kind];c=(FINE,'#3a2c20')
    for a,b in al:[m.box(x-.014,a,z0,x+.014,b,z1,c,0,.3,ax=2) for x in(x0,x1)]
    for z,L in((z1,al+fr),(z0,al+bk)):[m.box(x0,a,z-.014,x1,b,z+.014,c,0,.3,ax=0) for a,b in L]
def halve(m,kind): # narrow faces that run through a wall are cut in its middle: light from outside must not be blended through to the inner edge
    x0,x1,z0,z1=SEAL[kind][:4];k0=0;off=[]
    for p in m.p:off.append(k0);k0+=len(p)
    for d,w,lo,hi in((0,x0,z0,z1),(0,x1,z0,z1),(2,z0,x0,x1),(2,z1,x0,x1)):
        e=2-d
        for i in range(len(off)):
            p,n,t=m.p[i],m.n[i],m.t[i]
            if not len(t):continue
            q=p[:,d]-w
            if q.min()>-.006 or q.max()<.006 or np.ptp(q)>.5 or p[:,e].min()<lo-.3 or p[:,e].max()>hi+.3 or np.abs(n[:,d]).mean()>.3:continue
            T=t-off[i];c=(q[T].min(1)<-.004)&(q[T].max(1)>.004)
            if not c.any():continue
            A=[np.c_[m.p[i],m.n[i],m.u[i],m.c[i]]][0];V=[];F=[]
            for tri in T[c]:
                for sg in(1,-1): # one side after the other
                    P=[];v=A[tri];h=q[tri]*sg
                    for a in range(3):
                        b=(a+1)%3
                        if h[a]>=0:P.append(v[a])
                        if (h[a]>0)!=(h[b]>0) and h[a]!=h[b]:P.append(v[a]+(v[b]-v[a])*(h[a]/(h[a]-h[b])))
                    if len(P)>2:F+=[[len(V),len(V)+j,len(V)+j+1] for j in range(1,len(P)-1)];V+=P
            m.t[i]=t[~c];V=np.array(V);m.p.append(V[:,:3]);m.n.append(V[:,3:6]);m.u.append(V[:,6:8]);m.c.append(V[:,8:12]);m.t.append(np.array(F)+m.k);off.append(m.k);m.k+=len(V)
def build(kind='tst',lod=0): # paint and wear as in dongbu.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        if not lod and kind in SEAL:seal(m,kind);halve(m,kind)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH # pictures of the street goods: here the shared ones of mats and cloth
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
