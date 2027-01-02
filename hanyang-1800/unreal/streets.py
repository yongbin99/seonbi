"""Life in the rest of the city: python3 unreal/streets.py  (after fairs.py, before city.py) -> unreal/streets.json, $HANYANG_WORK/b/U_fair2*.pkl, U_fair3*.pkl
First the other main streets, with the means of fairs.py: people walking, porters, led animals, sheds with goods at the sides, hawkers, talk, dung and straw. Then every smaller street and alley: a few people walking, some who stand, squat or work, and against the walls what a household has outside: jars, firewood, straw, tools, washing, things drying (blend/homeware.py).
Recorded: temporary sheds (gaga) stood along Jongno and the road to Sungnyemun until a royal procession had them cleared away; druggists kept shop along Guriggae; firewood, brushwood and night soil went through the lanes on men's and animals' backs. Guessed: how many people, which shed sold what, what stood before which house."""
import collections,json,math,multiprocessing as mp,os,sys,time,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import fairs as Fa,avenue,plan as P,walks,land
from scipy.spatial import cKDTree
PI=math.pi;D=P.D;J=Fa.J;P.DA.update(mom=P.DA['lad']);P.PER.update(mom=6.8);ROADS=[np.array(q['p'],float).reshape(-1,2) for q in land.WD['roads']];WIDTH=[q['w'] for q in land.WD['roads']];fine=lambda p,s=.5:land.Gd.fine(p,s)
if os.path.exists(land.CY+'foot.json'):P._F.update({k:v for k,v in json.load(open(land.CY+'foot.json')).items() if os.path.getmtime(P.B+k+'.pkl')<os.path.getmtime(land.CY+'foot.json')})
RING=cKDTree(np.array([(q[0],q[1]) for q in J('ring')[0]]))
JN=(P.Gd.JL,P.Gd.NL);PARTS=None
def town():
    from PIL import Image,ImageDraw;im=Image.new('1',(2048,2048));ImageDraw.Draw(im).polygon([((q[0]+4096)/4,(q[1]+4096)/4) for q in J('ring')[0]],fill=1);a=np.asarray(im);return lambda x,z:bool(a[min(2047,max(0,int((z+4096)/4))),min(2047,max(0,int((x+4096)/4)))])
# ---- the main streets
W=[('d_wood',1.6),('d_straw',1.3),('d_pot',1.),('d_heap',1.4),('d_veg2',1.),('d_shoe',.7),('d_grain2',.6),('d_mok',.8),('d_tob',.6),('d_iron',.5),('d_old',.5)]
def west(s,side):return W # fuel, straw goods, pots by the road from the west gate
def east(s,side):return W[:6]+[('d_heap',1.),('d_pars',.8),('d_melon',.8),('d_salt',.6),('d_dry',.6),('d_rice2',.6),('d_grain',.6)]
def south(s,side):return [('d_cot',1.),('d_old',.9),('d_paper',.6),('d_hat',.6),('d_med',.5),('d_tob',.9),('d_rice2',.8),('d_rice',.8),('d_grain',.7),('d_iron',.7),('d_mok',.6),('d_wood',.8),('d_straw',.7),('d_fmat',.7),('d_poll',.6),('d_heap',.7),('d_shoe',.7),('d_pot',.7)]
def drugs(s,side):return [('d_med',4.),('d_tob',.6),('d_paper',.4),('d_wood',.5),('d_veg2',.5),('d_straw',.4),('d_pot',.4)]
def few(s,side):return [('d_heap',1.3),('d_wood',1.2),('d_straw',1.),('d_shoe',.6),('d_pot',.6),('d_fruit',.5),('d_tob',.5),('d_veg2',.6)]
TWO=((3.0,1.75),(-.2,-2.1));ONE=((1.0,-1.0),)
# road: middle of the goods row, half width used, ways, mean gap between walkers, share of displays left out, booths, trades; people who sit, talk, rest, heaps, animals per 100 m; straw per metre
R0=dict(w=TWO,f=0,cen=5.4,lo=2,food=(.3,.6),lit=7);big=dict(R0,mean=8.,thin=.50,per=(9,9,6,16,5));mid=dict(R0,w=ONE,cen=3.9,mean=8.5,thin=.80,food=(.10,.7),lit=4,per=(4,6,3.5,11,4));out=dict(mid,mean=15.,thin=.88,food=(.07,.8),lit=2.5,per=(3,3,3,8,3))
MAIN={0:dict(big,D=10.35,half=11.,t=lambda s,side:W),1:dict(big,D=8.6,half=9.2,t=west,mean=9.),2:dict(big,D=9.3,half=9.9,t=south),3:dict(big,D=8.8,half=9.4,t=few,mean=11.,thin=.80,food=(.08,.7),per=(3,6,2,8,3)),
    4:dict(mid,D=7.6,half=8.2,t=few),5:dict(mid,D=5.7,half=6.3,t=drugs,thin=.68),6:dict(mid,D=5.6,half=6.2,t=south,thin=.70),7:dict(out,D=5.0,half=5.6,t=few),8:dict(mid,D=5.8,half=6.4,t=few,mean=11.,thin=.88),9:dict(mid,D=5.8,half=6.4,t=few,mean=11.,thin=.88),11:dict(out,D=5.0,half=5.6,t=few,mean=11.),
    12:dict(out,D=7.4,half=8.,t=west,lim=700),13:dict(out,D=5.6,half=6.2,t=west,lim=620),14:dict(out,D=6.4,half=7.,t=south,lim=620),15:dict(out,D=5.6,half=6.2,t=west,thin=.8,mean=11.),16:dict(out,D=8.,half=8.6,t=east,lim=800,mean=11.),17:dict(out,D=5.6,half=6.2,t=east,lim=520),18:dict(out,D=5.6,half=6.2,t=few,lim=420)}
def dressed(): # the lines of the streets that plan.py and fairs.py have filled, and how far they reach to either side
    Z=[(np.array(l,float),h) for l,h in json.load(open(HERE+'/fairs.json'))['zones']];return Z+[(JN[0],12.),(JN[1],10.)]
def parts(): # the main streets, cut where they meet a street with a crowd of its own, and at the city wall
    Z=dressed();o=[]
    for i in sorted(MAIN,key=lambda i:(-WIDTH[i],i)):
        F=MAIN[i];L=fine(ROADS[i])[:int(F.get('lim',9e3)*2)];ok=RING.query(L)[0]>17
        for l,h in Z:ok&=cKDTree(fine(l,1.) if len(l)>1 else l).query(L)[0]>max(h+3.,9.)
        a=0
        while a<len(L):
            if not ok[a]:a+=1;continue
            b=a
            while b<len(L) and ok[b]:b+=1
            if b-a>90:
                for c in np.array_split(np.arange(a,b),max(1,round((b-a)/1100))): # no longer than about 550 m, so that nobody has to walk for ever
                    s=dict(F,n='%s %d'%(land.WD['roads'][i]['n'].split()[0],len(o)),p=L[c[0]:c[-1]+1:4],road=i);k=(c[-1]-c[0])/200;s.update(zip(('sit','talk','rest','heaps','beasts'),(int(round(q*k)) for q in F['per'])));o.append(s)
            a=b
        Z.append((L[::4],F['half']))
    return o,Z
BR=J('dams')['b']
def deck(): # points on the slabs of the small bridges
    p=[]
    for x,y,z,r,l,w,dp,nm in BR:u,v=np.meshgrid(np.arange(-l/2-.4,l/2+.41,.12),np.arange(-w/2,w/2+.01,.12));c,s=math.cos(r),math.sin(r);u,v=u.ravel(),v.ravel();p.append(np.c_[x+u*c+v*s,z-u*s+v*c,np.full(len(u),y)])
    p=np.concatenate(p);return cKDTree(p[:,:2]),p[:,2]
GT=dict(h1a=(1.2,5.2),h1b=(1.2,5.2),h2=(2.2,6.2),h3=(2.,6.7),h4=(-2.8,7.6),h5=(0.,9.9),h6=(4.,14.5),h11=(-1.4,4.7),h10=(.1,4.6),h0a=(0.,3.4),h0b=(0.,3.4)) # where the gate of each kind of house is
def ground(box,gone=()): # what the older parts do not know: compound walls, city wall, streams and their bridges, the ways up to the gates
    for x0,z0,x1,z1,yb,yt,th in J('dams')['w']:
        l=math.hypot(x1-x0,z1-z0)
        if l>.3 and box((x0+x1)/2,(z0+z1)/2):P.poly((x0+x1)/2,(z0+z1)/2,math.atan2(-(z1-z0),x1-x0),-l/2,l/2,-.4,.4,1)
    for b,pp,h,_,st,A,E in J('wall'):
        x,z=(A[0]+E[0])/2,(A[1]+E[1])/2
        if box(x,z):l=math.hypot(E[0]-A[0],E[1]-A[1]);P.poly(x,z,math.atan2(-(E[1]-A[1]),E[0]-A[0]),-l/2,l/2,-2,2,1)
    for (x,z),w in zip(land.CP[::2],land.CW[::2]):
        if box(x,z):w=w+.35;P.poly(x,z,0,-w,w,-w,w,1)
    for x,y,z,r,l,w,dp,nm in BR:
        if box(x,z):P.poly(x,z,r,-l/2-.9,l/2+.9,-w/2+.12,w/2-.12,3)
    P.OCC[P.OCC==3]=2
    for h in J('houses'):
        if box(h[1],h[3]) and h[0] in GT:a,b=GT[h[0]];P.poly(h[1],h[3],h[4],a*(-1 if h[5]<0 else 1)-1.05,a*(-1 if h[5]<0 else 1)+1.05,b,b+2.6,2)
def others(box,extra=()): # goods, people and ways that plan.py, fairs.py (and the main streets) have put here
    for q in [json.load(open(HERE+'/plan.json')),json.load(open(HERE+'/fairs.json')),*extra]:
        for o in q['things']:
            if box(o[1],o[3],3):P.poly(o[1],o[3],o[4],*P.foot(o[0][2:] if o[0][:2]=='M_' else o[0]),3)
        for a in q['people']:
            if box(a[1],a[3],0):P.poly(a[1],a[3],0,-.3,.3,-.3,.3,3)
        for w in q['ways']:
            if not w.get('dash'):
                p=np.array(w['p'])[:,[0,2]]
                for x,z in p[::2]:
                    if box(x,z,0):P.poly(x,z,0,-.6,.6,-.6,.6,2)
def street(no): # one length of a main street, in a process of its own
    F=dict((PARTS or parts()[0])[no]);t=time.time();sys.stdout=log=__import__('io').StringIO();[Fa.out[k].clear() for k in Fa.out];F['p']=np.array(F['p']).tolist()
    F['full']=lambda F,L,box:(ground(box),others(box));F['deck']=deck()
    try:Fa.fair(F,20+no)
    finally:sys.stdout=sys.__stdout__
    print(log.getvalue().strip().splitlines()[-1].split("{")[0],'standing',len(Fa.out['people']),'walking',len(Fa.out['movers']),log.getvalue().strip().split('ways')[-1],'%.0f s'%(time.time()-t),flush=True);return {k:list(v) for k,v in Fa.out.items()}
# ---- smaller streets and alleys
KEEP=dict(x_yjar=1.,x_yjar2=.8,x_ywoo=1.6,x_ybru=1.3,x_ytoo=1.2,x_ywas=.8,x_ylin=.8,x_ydry=.9,x_ysir=.7,x_ymor=.6,x_yben=1.,x_ythr=.8,x_yrep=.5,x_ytub=.6,x_ybuc=.5,x_ycoo=.6,x_yold=1.1,x_ycar=.10,x_crate=.7,x_ys0=.5,x_ys1=.5,x_ys2=.6,x_ys3=.5)
SMALL=['x_ys0','x_ys1','x_ys2','x_ys3','x_ytub','x_ybuc']
AT=dict(x_ywas=(('squ2',.35,1.42,PI,.75),),x_ydry=(('squ2',-.6,1.55,PI,.30),),x_ymor=(('squ2',.58,1.38,PI,.5),),x_ysir=(('squ2',.75,1.35,PI,.4),),x_yben=(('ser0',-1.35,.55,0,.35),('eld0',.6,1.45,PI,.35)),x_ybuc=(('ser0',.0,1.45,.4,.4),),x_ythr=(('ser0',.5,1.75,PI,.35),),x_ytoo=(('ven0',.2,1.55,2.6,.2),),x_ywoo=(('ser0',-.2,1.6,PI,.2),),x_yjar=(('lad0',.1,1.5,PI,.22),),x_ycar=(('ser0',-1.35,2.2,1.4,.6),)) # who is busy there: figure, place, turn, how often
def tours(ok,rg,want): # walks through the smaller streets, there and back, that never meet: a street or a crossing belongs to one walk only
    nd=lambda p:(round(float(p[0])),round(float(p[1])));E=collections.defaultdict(list);L={}
    for i,p in enumerate(ROADS):
        if WIDTH[i]>=7:continue
        q=fine(p);g=ok(q,WIDTH[i]);w=np.flatnonzero(~g);e0,e1=nd(p[0]),nd(p[-1])
        if len(w): # keep the longer clear end
            a,b=w[0],len(q)-1-w[-1]
            if max(a,b)<50:continue
            q,e0,e1=(q[:a],e0,None) if a>=b else (q[-b:],None,e1)
        if len(q)<16:continue
        L[i]=(q,e0,e1);[E[e].append(i) for e in(e0,e1) if e]
    used=set();seen=set();T=[];tot=0
    for i in sorted(L,key=lambda i:-min(WIDTH[i],5.2)*.6-rg.random()):
        if i in used:continue
        q,a,b=L[i]
        if {a,b}&seen:continue
        mine={i};path=[q];ends=[a,b];N={a,b}-{None}
        for side in(1,0):
            while ends[side] and sum(map(len,path))<1100:
                n=ends[side];tail=path[-1] if side else path[0];d=(tail[-1]-tail[-6]) if side else (tail[0]-tail[5]);best=None
                for j in E[n]:
                    if j in used or j in mine:continue
                    r,c,e=L[j];r=r if c==n else r[::-1];m=e if c==n else c
                    if m in N or m in seen:continue
                    u=r[5]-r[0];co=float(u@d)/np.hypot(*u)/np.hypot(*d);v=co+.25*(WIDTH[j]>=5)
                    if co>-.1 and (best is None or v>best[0]):best=(v,j,r,m)
                if not best:break
                _,j,r,m=best;mine.add(j);path=path+[r] if side else [r[::-1]]+path;ends[side]=m;N|={m}-{None}
        n=sum(map(len,path))
        if n<170:continue
        used|=mine;seen|=N;T.append(np.concatenate(path));tot+=n*.5
        if tot>want:break
    print('walks through the lanes',len(T),'%.1f km'%(tot/1000),flush=True);return T
def lanes(S,Z): # S: what the main streets hold already
    import cv2;t0=time.time();inn=town();rg=P.RG=np.random.default_rng(1806);[l.clear() for l in(P.OUT,P.PPL,P.TK,P.MOVE,P.TIGHT)];P.RTV.clear();P.Gd=Fa.Ground(np.array([[0,0],[1,0.]]));P.gy=lambda x,z:float(land.height(x,z));P.X0,P.Z0,P.X1,P.Z1=-2300.,-2850.,3300.,2300.;P.NX,P.NZ=int((P.X1-P.X0)/D),int((P.Z1-P.Z0)/D);P.OCC=np.zeros((P.NZ,P.NX),np.uint8);box=lambda x,z,m=0:P.X0+20<x<P.X1-20 and P.Z0+20<z<P.Z1-20;gone={tuple(g) for q in(json.load(open(HERE+'/fairs.json')),S) for g in q['gone']}
    for l in Fa.SITES.values():
        for ks,x,y,z,r,t,pv,sl,v in l:
            if not pv and (round(x,2),round(z,2)) not in gone:[P.poly(x,z,r,*P.foot(k),1) for k in ks]
    for h in Fa.HOUSES:f=P.foot('H_'+h[0]+('_1' if h[0]=='h6' else ''));P.poly(h[1],h[3],h[4],*((-f[1],-f[0],f[2],f[3]) if h[5]<0 else f),1)
    for o in Fa.REST:P.poly(o[1],o[3],o[4],-o[5]/2-1,o[5]/2+1,-o[6]/2-1,o[6]/2+1,1)
    WALL=P.OCC==1;ground(box);WALL|=(P.OCC==1);st=np.zeros_like(P.OCC);sv,P.OCC=P.OCC,st
    for (x,z),w in zip(land.CP[::2],land.CW[::2]):w=w+.35;P.poly(x,z,0,-w,w,-w,w,1) # water is no wall to lean things on
    P.OCC=sv;WALL&=~(st==1);del st,sv
    for q in Fa.TREES:P.poly(q[0],q[2],0,-.5,.5,-.5,.5,1)
    zone=[(cKDTree(fine(l,1.) if len(l)>1 else l),h) for l,h in Z];near=lambda x,z,p:any(t.query((x,z))[0]<h+p for t,h in zone)
    for a in Fa.FOLK:
        if a[0] in Fa.KEEP or not near(a[1],a[3],.6):P.poly(a[1],a[3],0,-.3,.3,-.3,.3,3)
    others(box,[S]);print('city laid out %.0f s'%(time.time()-t0),flush=True)
    C=cv2.distanceTransform(((P.OCC==0)|(P.OCC==2)).astype(np.uint8),cv2.DIST_L2,3)*np.float32(D);cell=lambda q:(np.clip(((q[:,1]-P.Z0)/D).astype(int),0,P.NZ-1),np.clip(((q[:,0]-P.X0)/D).astype(int),0,P.NX-1));W_=cv2.distanceTransform((~WALL).astype(np.uint8),cv2.DIST_L2,3)
    def ok(q,w):
        g=(C[cell(q)]>.75)&(W_[cell(q)]*D<26)&np.array([box(*p) for p in q])
        for t,h in zone:g&=t.query(q)[0]>h+2.5
        return g if inn(*q[len(q)//2]) or w>=5 else g&False
    G=P.Gd;dk=deck();R=[]
    for L in tours(ok,rg,37000):
        w=walks.Ways.__new__(walks.Ways);a,b=L.min(0)-12,L.max(0)+12;i0,j0=int((a[1]-P.Z0)/D),int((a[0]-P.X0)/D);w.G=G;w.rg=rg;w.d=D;w.x0,w.z0=P.X0+j0*D,P.Z0+i0*D;w.C=C[i0:int((b[1]-P.Z0)/D),j0:int((b[0]-P.X0)/D)];w.done=[];w.deck=dk;L=fine(L[::3]);n=len(L);z=[]
        for t in(.68,-.68):p=w.lane(L,t,.56,3,n-3,1.25);w.done.append(p);z.append(p)
        r,l=w.close([z[0],Fa.turn(z[0],z[1]),z[1][::-1],Fa.turn(z[1][::-1],z[0][::-1])],.9,.8);c=w.clear(r[:,0],r[:,1])
        if c.min()<.34 or np.isnan(r).any():continue
        y=w.height(r);R.append(dict(v=float(rg.choice([.96,1.0,1.04,1.08])),l=round(l,3),p=np.c_[r[:,0],y,r[:,1]].round(2)));[P.poly(q[0],q[1],0,-.55,.55,-.55,.55,2) for q in r]
    P.WIDE=set(range(len(R)))
    for i,q in enumerate(R): # few people: one in about sixty metres of lane
        s=rg.uniform(3,60);E=q['l']-4
        while s<E:
            k=P.pick(('por0',3.2),('yang0',1.5),('wom0',3.2),('boy0',1.9),('stw0',.5),('dog',.8));P.mover(k,i,s,q['v'],float(np.clip(rg.normal(1,.03),.93,1.07)) if k!='dog' else float(rg.uniform(.85,1.1)),float(rg.uniform(-.12,.12)))
            if k in('wom0','yang0','por0') and rg.random()<.3:k=P.pick(('wom0',1),('boy0',1.6)) if k=='wom0' else 'por0';s+=rg.uniform(1.3,1.8);P.mover(k,i,min(s,E),q['v'],float(np.clip(rg.normal(1,.03),.93,1.07)),float(rg.uniform(-.12,.12)))
            s+=12+rg.exponential(100)
    print('walks',len(R),'%.1f km, walking'%(sum(q['l'] for q in R)/2000),len(P.MOVE),'%.0f s'%(time.time()-t0),flush=True)
    S_=np.arange(.4,9.,.125)
    def cast(x,z,dx,dz):i,j=((z+dz*S_-P.Z0)/D).astype(int),((x+dx*S_-P.X0)/D).astype(int);v=WALL[i,j];return float(S_[v.argmax()]) if v.any() else None
    names=list(KEEP);pr=np.array([KEEP[k] for k in names]);dep={k:P.foot(k) for k in names};last=collections.deque(maxlen=14);cnt=collections.Counter();STAND=[('buy0',3.9),('eld0',1.1),('ser0',3.3),('stu0',.6),('ven0',1.8),('mom1',1.1),('lad0',.65)]
    for i,p in enumerate(ROADS):
        q=fine(p);w=WIDTH[i];inside=inn(*q[len(q)//2])
        if len(q)<12:continue
        for side in(1,-1): # things against the walls
            a=rg.uniform(1,12)
            while a<len(q)*.5-2:
                k=int(a*2);x,z=q[k];a+=(2.2+rg.exponential(4.2) if w<7 else 4+rg.exponential(12.)) if inside else 6+rg.exponential(26.)
                if not box(x,z):continue
                e=q[min(k+3,len(q)-1)]-q[max(0,k-3)];e/=np.hypot(*e);nx,nz=-e[1]*side,e[0]*side;d=cast(x,z,nx,nz)
                if d is None or d>7.5: # no wall near: heaps and stacks at the edge of open ground
                    if inside and w<7 and rg.random()<.30:
                        n=P.pick(('x_ywoo',1.),('x_ybru',1.4),('x_ythr',1.2),('x_ycoo',1.),('x_yrep',.8),('x_ybuc',.6),('x_ylin',.5),('x_yold',.6),('x_ycar',.12));o=rg.uniform(3.2,4.4);cnt['open '+n]+=bool(P.place(n,x+nx*o,z+nz*o,math.atan2(-nx,-nz)+rg.normal(0,.3),.15,lift=-.01))
                    continue
                if d<1.5:continue
                m=.7;d1,d2=cast(x+e[0]*m,z+e[1]*m,nx,nz),cast(x-e[0]*m,z-e[1]*m,nx,nz)
                if d1 is None or d2 is None or abs(d1+d2-2*d)>.5 or abs(d1-d2)>1.2:continue
                t=np.array([e[0]*2*m+nx*(d1-d2),e[1]*2*m+nz*(d1-d2)]);t/=np.hypot(*t);f=np.array([-t[1],t[0]]);f=f if f[0]*nx+f[1]*nz<0 else -f;r=math.atan2(f[0],f[1]) # f: from the wall to the street
                free=d-(.75 if w<5 else 1.2 if w<7 else 2.2);g=pr*np.array([(dep[n][3]<free)*(.12 if any(n==c and math.hypot(x-a_,z-b_)<45 for a_,b_,c in last) else 1) for n in names])
                if g.sum()<=0:continue
                n=names[rg.choice(len(names),p=g/g.sum())];X,Z_=x+nx*d+f[0]*.10,z+nz*d+f[1]*.10
                if n=='x_crate':X,Z_=X+f[0]*.5,Z_+f[1]*.5
                fit=lambda n:(lambda f:[f[0],f[1],max(.03,f[2]),f[3]])(P.foot(n)) # what little lies behind the wall line does not count
                n=next((c for c in(n,*rg.permutation(SMALL)[:3]) if P.place(c,X,Z_,r+rg.normal(0,.03),.03,lift=-.01,fit=fit(c))),None)
                if not n:cnt['no room']+=1;continue
                last.append((x,z,n));cnt[n]+=1
                for k_,u,v,tn,sh in AT.get(n,()):
                    if rg.random()<sh and P.person(k_,*P.loc(X,Z_,r,u,v),r+tn+rg.normal(0,.2)) and k_=='squ2':P.PPL[-1][6]=[1,1,1]
                if n=='x_yben' and rg.random()<.45:P.person('sit0',*P.loc(X,Z_,r,-.25,.44),r+rg.normal(0,.15),force=True);P.PPL[-1][2]=round(P.PPL[-1][2]+.368,3)
                if n=='x_ycoo':
                    for _ in range(int(rg.integers(2,6))):b=P.loc(X,Z_,r,rg.normal(0,.9),1.2+rg.uniform(0,1.2));P.OCC[int((b[1]-P.Z0)/D),int((b[0]-P.X0)/D)]==0 and P.animal('hen',*b,rg.uniform(0,6.28),P.HEN[rg.integers(len(P.HEN))],rg.uniform(.92,1.08))
        a=rg.uniform(2,14)
        while a<len(q)*.5-2: # dung, ash, straw, sherds along the edges
            k=int(a*2);x,z=q[k];a+=(2+rg.exponential(4.) if inside else 10+rg.exponential(40.))*(1. if w<7 else 1.6)
            if not box(x,z) or (not inside and W_[cell(q[k:k+1])][0]*D>16):continue
            e=q[min(k+3,len(q)-1)]-q[max(0,k-3)];e/=np.hypot(*e);o=rg.choice([-1,1])*rg.uniform(.3,2.6 if w<7 else w/2);n=P.pick(('l_0',2.),('l_1',1.2),('l_2',1.4),('l_3',1.2),('l_4',1.1),('l_6',.9),('l_7',1.4));X,Z_=x-e[1]*o,z+e[0]*o
            if C[cell(np.array([[X,Z_]]))][0]>1.1 and P.poly(X,Z_,0,-.4,.4,-.4,.4,test=True)in(0,2):P.place(n,X,Z_,rg.uniform(0,6.28),0,lift=.004,force=True,val=0,fit=[-.1,.1,-.1,.1]);cnt['litter']+=1
        a=rg.uniform(5,40)
        while a<len(q)*.5-3: # neighbours who talk, people who wait, squat, mind children; dogs, hens, pigs
            k=int(a*2);x,z=q[k];a+=rg.exponential(46 if inside else 130)+6
            if not box(x,z) or near(x,z,2.5) or C[cell(q[k:k+1])][0]>8:continue
            e=q[min(k+3,len(q)-1)]-q[max(0,k-3)];e/=np.hypot(*e);s=rg.choice([-1,1]);o=s*rg.uniform(1.5,2.7);x,z=x-e[1]*o,z+e[0]*o;back=math.atan2(e[1]*s,-e[0]*s);u=rg.random()
            if u<.46:
                m=2 if rg.random()<.65 else 3 if rg.random()<.75 else 4;rr=.42+.13*m;b=rg.uniform(0,6.28);[P.person(P.pick(*STAND),x+math.sin(b+j*6.283/m)*rr,z+math.cos(b+j*6.283/m)*rr,b+j*6.283/m+PI+rg.normal(0,.15)) for j in range(m)]
            elif u<.66:P.person(P.pick(*STAND),x,z,back+rg.normal(0,.5))
            elif u<.78:P.person(P.pick(('squ1',1),('squ2',1)),x,z,back+rg.normal(0,.4)) and P.PPL[-1].__setitem__(6,[1,1,1])
            else:
                n=P.pick(('dogs',.4),('hen',.45),('pig',.15));c=dict(dogs=P.DOG,hen=P.HEN,pig=[(1,1,1)])[n]
                for _ in range(1 if n!='hen' else rg.integers(3,6)):
                    X,Z_=x+rg.normal(0,.6)*(n=='hen'),z+rg.normal(0,.6)*(n=='hen')
                    if P.poly(X,Z_,0,-.35,.35,-.35,.35,test=True)==0:P.animal(n,X,Z_,rg.uniform(0,6.28),c[rg.integers(len(c))],float(rg.uniform(.9,1.1)));P.poly(X,Z_,0,-.12,.12,-.12,.12,3)
    print('things against the walls',dict(cnt.most_common()),'people and animals',len(P.PPL),'%.0f s'%(time.time()-t0),flush=True)
    for k in Fa.out:Fa.out[k].clear()
    Fa.keep(R);return {k:list(v) for k,v in Fa.out.items()}
def join(Q):
    o={k:[] for k in('things','people','ways','movers','gone','zones')}
    for q in Q:
        n=len(o['ways'])
        for k in o:o[k]+=[[e[0],e[1]+n]+e[2:] for e in q[k]] if k=='movers' else q[k]
    return o
if __name__=='__main__':
    T,Z=parts();f=os.environ.get('HANYANG_WORK',land.ROOT+'/work')+'/streets_main.json';t=time.time()
    if sys.argv[1:]!=['lanes']: # with "lanes" only the smaller streets anew
        for k in os.listdir(P.B):
            if k[:6]=='U_fair' and len(k)>12:os.remove(P.B+k) # those of an earlier run
        PARTS=T
        with mp.get_context('fork').Pool(4) as p:S=join(p.imap(street,range(len(T)),1))
        json.dump(S,open(f,'w'),separators=(',',':'));print('main streets %.0f s'%(time.time()-t),{k:len(v) for k,v in S.items()},flush=True)
    S=json.load(open(f));O=lanes(S,Z);O=join([S,O]);O=dict(O,ways=[dict(q,p=[[round(c,2) for c in p] for p in q['p']]) for q in O['ways']]);f=HERE+'/streets.json';json.dump(O,open(f,'w'),separators=(',',':'));print({k:len(v) for k,v in O.items()},os.path.getsize(f)>>10,'KB %.0f s'%(time.time()-t))
