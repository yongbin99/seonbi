import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# decides where every tree, shrub and vegetable bed stands -> jongno/data/plants.bin + jongno/data/noplant.png
import json,math,numpy as np,cv2,struct,time,os,sys
S=WORK+'/';R=ROOT+'/';J=json.load(open(S+'colliders.json'));W=json.load(open(R+'jongno/data/world.json'));t0=time.time()
K=['pine0','pine1','zelk','oak','willow','ginkgo','fruit','jujube','juniper','shrub','azalea','hedge','grass','sward','reed','holly','veg','pepper','gourd','lotus'];KI={k:i for i,k in enumerate(K)}
CR=dict(pine0=2.2,pine1=2.4,zelk=4.2,oak=2.8,willow=2.8,ginkgo=3.6,fruit=1.6,jujube=1.5,juniper=2.0,shrub=.7,azalea=.6,holly=.4,veg=1.9,pepper=1.9)   # spacing radius
X0,Z0,X1,Z1=-3655,-4651,4537,3541;P=.5;n=int((X1-X0)/P);occ=np.zeros((n,n),np.uint8);road=np.zeros((n,n),np.uint8);roof=np.zeros((n,n),np.uint8)
def poly(m,pts,v=255):cv2.fillConvexPoly(m,np.round((np.asarray(pts,float)-[X0,Z0])/P*16).astype(np.int32),v,shift=4)
def rect(m,x,z,r,x0,z0,x1,z1,v=255):
    c,s=math.cos(r),math.sin(r);poly(m,[(x+a*c+b*s,z-a*s+b*c) for a,b in((x0,z0),(x1,z0),(x1,z1),(x0,z1))],v)
HP={0:[[0,-1,6.6,3.1]],1:[[0,-2.6,8.6,3.3],[-3.9,2.6,2.4,3.6]],2:[[.6,-3.7,9.8,3.5],[-4.6,1.2,2.9,6.4]],3:[[.8,-3.9,10,3.9],[-4.6,1.6,3.2,6.6]],4:[[0,-5.2,14,4.2],[-6.2,1,3.3,6.6],[.8,6,14.6,3.2]],5:[[0,-7,17,4.5],[-7.6,.6,3.6,9],[7.6,.6,3.6,9],[0,7.6,18.6,3.4]],6:[[0,14,33,3.6],[-7.8,4.2,13.5,5.6],[3.6,-9.4,17,5],[11.2,-1.8,3.7,9.6],[-3.9,-2.9,3.5,7],[3.6,4.2,6.4,3],[-12.6,-11.4,5,4.2]],7:[[0,-.6,8.4,4.2]],8:[[0,-.6,8.8,4.4]],9:[[0,-.4,13,5.4]],10:[[-.6,-3.1,9.4,3.6]],11:[[-.8,-2.2,9.2,3.2]]}
HW=[[8.4,7.4],[12,11],[14,13],[14,14],[17,16],[20,20],[34,32],[9,8],[9,8],[13,9],[14,12],[13,10]]
ins=lambda x,z,m=40:X0+m<x<X1-m and Z0+m<z<Z1-m
H=J['H'];HT=[[np.array(k[1:]).reshape(-1,2) for k in t] for t in J['HT']]
for x,z,r,t in H:
    if not ins(x,z):continue
    c,s=math.cos(r),math.sin(r)
    for k in HT[t]:poly(occ,np.stack([x+k[:,0]*c+k[:,1]*s,z-k[:,0]*s+k[:,1]*c],1))
    for a in HP[t]:rect(roof,x,z,r,a[0]-a[2]/2-.7,a[1]-a[3]/2-.7,a[0]+a[2]/2+.7,a[1]+a[3]/2+.7)
for k in J['R']:
    if ins(k[1],k[2]):poly(occ,np.array(k[1:]).reshape(-1,2))
for b in W['buildings']:
    if ins(b['x'],b['z']):
        e=1.3 if b.get('l')!='gate' else .8;rect(roof,b['x'],b['z'],b['r'],-b['w']/2-e,-b['d']/2-e,b['w']/2+e,b['d']/2+e)
        if b.get('l')=='gate':rect(road,b['x'],b['z'],b['r'],-b['w']/2,-b['d']/2-9,b['w']/2,b['d']/2+9)  # keep every gateway clear
ln=lambda m,p,w,cl=False:[cv2.line(m,(int((p[i]-X0)/P),int((p[i+1]-Z0)/P)),(int((p[(i+2)%len(p)]-X0)/P),int((p[(i+3)%len(p)]-Z0)/P)),255,max(1,int(round(w/P)))) for i in range(0,len(p)-(0 if cl else 2),2)]
for r in W['roads']:ln(road,r['p'],r['w']+(9 if r['c']==0 else .8))
yx,ya,yb=W['yukjo'];ln(road,[yx,ya-10,yx,yb+10],54)
for s in W['streams']:
    for i in range(0,len(s['p'])-2,2):ln(road,s['p'][i:i+4],max(s['w'][i//2],s['w'][i//2+1])+3.4)
rg=J['ring'];ln(road,[v for q in rg for v in q[:2]],13,True)
for n_,x,z,r,w,d in J['gates']:rect(road,x,z,r,-w/2-2,-34,w/2+2,34)
B=lambda s:next(b for b in W['buildings'] if b['s']==s or b['n']==s);PL={p['id']:p for p in W['places']}
def lo(b,lx,lz):c,s=math.cos(b['r']),math.sin(b['r']);return b['x']+lx*c+lz*s,b['z']-lx*s+lz*c
def keep(b,lx,lz,w,d):x,z=lo(b,lx,lz);rect(road,x,z,b['r'],-w/2,-d/2,w/2,d/2)
for s,w,d,o in(('仁政殿',46,50,42),('明政殿',36,34,27),('崇政殿',38,38,31),('종묘 정전',106,54,30),('영녕전',60,32,18)):keep(B(s),0,o,w,d)
keep(B('宙合樓'),0,38,38,34);keep(B('愛蓮亭'),0,16,33,29)
_g=next(g for g in J['gates'] if '흥인' in str(g[0]) or 'heungin' in str(g[0]));_n=(math.sin(_g[3]),math.cos(_g[3]));_o=1 if _n[0]>0 else -1;EGX,EGZ=_g[1]+_o*_n[0]*44-_o*_n[1]*17,_g[2]+_o*_n[1]*44+_o*_n[0]*17
def disc(m,x,z,r,v=255):cv2.circle(m,(int((x-X0)/P),int((z-Z0)/P)),int(r/P),v,-1)
for i,q in(('ihyeon',26),('chilpae',26),('wongak',16),('sajik',21),('seonnong',16),('seonjam',14),('daebodan',18),('bongsu',26)):disc(road,PL[i]['x'],PL[i]['z'],q)
for x,z,q in((-538,-1000,33),(-643,-1095,62),(-538,-660,26),(1818,283,60),(1856,323,12),(EGX,EGZ,34),(1290,-1440,9),(-1440,-830,9),(860,900,9),(36,30,16)):disc(road,x,z,q)
for b in W['bridges']:rect(road,b['x'],b['z'],b['r'],-b['L']/2-8,-b['W']/2-2,b['L']/2+8,b['W']/2+2);rect(road,b['x'],b['z'],b['r'],-b['W']/2-2,-b['L']/2-8,b['W']/2+2,b['L']/2+8)
print('raster',round(time.time()-t0,1))
sp1=cv2.imread(R+'jongno/data/splat1.jpg');sp2=cv2.imread(R+'jongno/data/splat2.jpg');up=lambda a:cv2.resize(a,(n,n),interpolation=cv2.INTER_LINEAR);forest=sp1[:,:,0];field=sp2[:,:,2] # BGR
solid=cv2.bitwise_or(occ,roof)
# grass mask: 0 open, 128 along a wall or a road edge, 255 none (2 m cells)
m=cv2.bitwise_or(solid,road);q=n//4;blk=cv2.resize(m,(q,q),interpolation=cv2.INTER_AREA);near=cv2.dilate((blk>8).astype(np.uint8),np.ones((3,3)));gm=np.where(blk>90,255,np.where(near>0,128,0)).astype(np.uint8);cv2.imwrite(R+'jongno/data/noplant.png',gm,[cv2.IMWRITE_PNG_COMPRESSION,9])
free=(m==0).astype(np.uint8);dt=cv2.distanceTransform(free,cv2.DIST_L2,3)*P;dt=np.minimum(dt,25).astype(np.float32);dt0=dt.copy();print('dist',round(time.time()-t0,1))
rg=np.random.default_rng(1800);O=[]
def D(x,z):return float(dt[int((z-Z0)/P),int((x-X0)/P)])
def put(k,x,z,sc=1,yaw=None):
    O.append((KI[k],x,z,sc,rg.random()*6.283 if yaw is None else yaw%6.283,rg.random()))
    r=CR.get(k,1);i,j=int((x-X0)/P),int((z-Z0)/P);e=int((r+3)/P)+1;a=dt[max(0,j-e):j+e+1,max(0,i-e):i+e+1];yy,xx=np.mgrid[-e:e+1,-e:e+1][:, :a.shape[0],:a.shape[1]];np.minimum(a,np.maximum(0,np.hypot(xx,yy)*P-r*sc),out=a)
def pick(cands,need,far=9,want=None):
    b=None;bs=1e9
    for x,z in cands:
        if not ins(x,z,10):continue
        d=D(x,z)
        if d<need:continue
        s=abs(d-(want or need+.3))+rg.random()*.5
        if s<bs and d<far:bs=s;b=(x,z)
    return b
F=['fruit','jujube','fruit','jujube','zelk','oak']
# ---- household yards
order=rg.permutation(len(H))
for i in order:
    x,z,r,t=H[i]
    if not ins(x,z):continue
    w,d=HW[t];c,s=math.cos(r),math.sin(r);L=lambda a,b:(x+a*c+b*s,z-a*s+b*c)
    def ring(m,k):  # candidates in and just outside the plot, off the axis of the gate and out of the open yard
        o=[]
        for _ in range(k):
            a,b=rg.uniform(-w/2-m,w/2+m),rg.uniform(-d/2-m,d/2+m)
            if b>-1 and abs(a)<w*.20:continue
            o.append(L(a,b))
        return o
    shop=6<t<10
    if not shop and rg.random()<(.62,.72,.75,.85,.95,1,1,0,0,0,.6,.6)[t]:
        p=pick(ring(1.6,26),1.15,want=1.6)
        if p:put('fruit' if rg.random()<.56 else 'jujube',*p,rg.uniform(.75,1.25))
    if t in(4,5,6) and rg.random()<.75:
        p=pick(ring(2,40),2.0,want=2.8)
        if p:put(('pine0','fruit','oak','juniper','zelk')[int(rg.choice(5,p=(.36,.2,.18,.1,.16)))],*p,rg.uniform(.6,.95))
    for _ in range((0,1,1,1,3,4,8,0,0,0,1,1)[t]):
        p=pick(ring(1.0,14),.65,want=.75)
        if p:put(('shrub','azalea','holly')[int(rg.choice(3,p=(.36,.26,.38)))],*p,rg.uniform(.75,1.2))
    if t in(0,1,2,3,10,11) and rg.random()<.42:
        p=pick(ring(3.4,22),1.7,want=2.0)
        if p:put('veg' if rg.random()<.62 else 'pepper',*p,rg.uniform(.85,1.1),r+(PI2 if rg.random()<.5 else 0) if False else r)
print('yards',len(O),round(time.time()-t0,1))
# ---- palace terraces and courts behind the halls
gb=np.array(W['zones']['GB']).reshape(-1,2).astype(np.float32);inz=lambda z,x,y:cv2.pointPolygonTest(np.array(W['zones'][z]).reshape(-1,2).astype(np.float32),(float(x),float(y)),False)>0
for x,z,w,d,r,back,gx in W['courts']:
    c,s=math.cos(r),math.sin(r);L=lambda a,b:(x+a*c+b*s,z-a*s+b*c)
    for k,need,cnt in(('T',1.9,2),('shrub',.65,4),('azalea',.6,6)):
        for _ in range(cnt):
            p=pick([L(rg.uniform(-w/2,w/2),rg.uniform(-d/2,-d/2+max(4,d*.32))) for _ in range(16)],need,want=need+.4)
            if p:put(('pine0','fruit','juniper','jujube')[int(rg.choice(4,p=(.4,.38,.1,.12)))] if k=='T' else k,*p,rg.uniform(.65,.95) if k=='T' else rg.uniform(.8,1.2))
for co in W['compounds']: # government offices: one or two old shade trees each, shrubs by the walls
    x,z,w,d,r=co['x'],co['z'],co['w'],co['d'],co['r'];c,s=math.cos(r),math.sin(r);L=lambda a,b:(x+a*c+b*s,z-a*s+b*c)
    for k,need,cnt in(('zelk',3.6,1),('T',2.2,4),('shrub',.65,8)):
        for _ in range(cnt):
            p=pick([L(rg.uniform(-w/2+1,w/2-1),rg.uniform(-d/2+1,d/2-1)) for _ in range(40)],need,want=need+.4)
            if p:put(('oak','pine0','fruit','zelk')[int(rg.integers(4))] if k=='T' else k,*p,rg.uniform(.7,1.0))
# ---- trees on record
b=B('敦化門')  # pagoda trees inside Donhwamun (Natural Monument 472)
for lx,lz in((-16,-17),(-20,-27),(17,-16),(22,-26),(-25,-38),(27,-37),(14,-46),(-14,-50)):
    x,z=lo(b,lx,lz);p=pick([(x+rg.normal()*2.5,z+rg.normal()*2.5) for _ in range(40)],1.6,99,2.4)
    if p:put('zelk',*p,rg.uniform(.8,1.0))
x,z=PL['munmyo']['x'],PL['munmyo']['z']  # the ginkgos of Seonggyungwan (Natural Monument 59)
for k,sc in((0,1.12),(1,1.0)):
    p=pick([(x+rg.uniform(-28,28),z+rg.uniform(-62,-8)) for _ in range(400)],2.6,99,6)
    if p:put('ginkgo',*p,sc)
x,z=PL['daebodan']['x'],PL['daebodan']['z'];p=pick([(x+80+rg.normal()*25,z+230+rg.normal()*30) for _ in range(200)],2.2,99,3)
if p:put('juniper',*p,1.25)  # the old juniper of Changdeokgung (Natural Monument 194)
# ruins of Gyeongbokgung: pines had taken over the unbuilt palace; zones of shrines too
def scatter(zn,step,mix,need,dens):
    a=np.array(W['zones'][zn]).reshape(-1,2);
    for X in np.arange(a[:,0].min(),a[:,0].max(),step):
        for Z in np.arange(a[:,1].min(),a[:,1].max(),step):
            x,z=X+rg.random()*step,Z+rg.random()*step
            if rg.random()<dens and inz(zn,x,z) and D(x,z)>need and forest[int((z-Z0)/2),int((x-X0)/2)]<60:put(mix[int(rg.integers(len(mix)))],x,z,rg.uniform(.7,1.15))
scatter('GB',11,['pine0','pine1','pine0','oak','pine1'],2.6,.55);scatter('GB',7,['shrub','azalea','shrub'],.8,.35)
for zn in('CD','JM','GH','GM','SJ','YS','SG','DS'):scatter(zn,12,['pine0','pine1','oak','zelk','fruit'],3.0,.5);scatter(zn,8,['shrub','azalea'],.9,.35)
print('monuments',len(O),round(time.time()-t0,1))
# ---- willows and elms along the streams, shade trees at open corners
for si,s in enumerate(W['streams'][:19]):
    p=s['p'];st=26 if si==0 else 34
    for i in range(0,len(p)-2,2):
        dx,dz=p[i+2]-p[i],p[i+3]-p[i+1];l=math.hypot(dx,dz) or 1
        for sd in(-1,1):
            if rg.random()>l/st*(1.15 if si==0 else 1):continue
            o=s['w'][i//2]/2+2.6+rg.random()*1.8;x,z=p[i]-dz/l*o*sd,p[i+1]+dx/l*o*sd
            q=pick([(x+rg.normal()*.9,z+rg.normal()*.9) for _ in range(14)],.35,99,.8)
            if q:put('willow' if rg.random()<.8 else 'zelk',*q,rg.uniform(.7,1.05))
urb=cv2.GaussianBlur((sp1[:,:,1]).astype(np.float32),(0,0),22);cnt=0
for X in np.arange(-2300,2800,9.5):
    for Z in np.arange(-3100,2450,9.5):
        x,z=X+rg.random()*9.5,Z+rg.random()*9.5;i,j=int((x-X0)/2),int((z-Z0)/2)
        if urb[j,i]<22 or forest[j,i]>60 or field[j,i]>90:continue
        d=D(x,z);u=rg.random()
        if d>3.6 and u<.30:put(('zelk','oak','pine0','zelk')[int(rg.integers(4))],x,z,rg.uniform(.65,1.0))
        elif d>2.1 and u<.55:put(('fruit','jujube','veg','pepper','oak')[int(rg.choice(5,p=(.2,.2,.3,.18,.12)))],x,z,rg.uniform(.8,1.1))
        elif d>.75 and u<.6:put(('shrub','azalea','holly','shrub')[int(rg.integers(4))],x,z,rg.uniform(.7,1.2))
# kitchen plots: a lone vegetable in a yard becomes a small bed of two or three rows, or goes
vg={K.index('veg'):0,K.index('pepper'):1};nb=0;N_=[]
for o in O:
    if o[0] not in vg:N_.append(o);continue
    x,z=o[1],o[2]
    if rg.random()>.42 or any(inz(q,x,z) for q in W['zones']) or any(abs(x-c[0])<c[2]/2+4 and abs(z-c[1])<c[3]/2+4 for c in W['courts']) or any(math.hypot(x-c['x'],z-c['z'])<max(c['w'],c['d'])*.6 for c in W['compounds']):continue
    a=rg.random()*3.14;ca,sa=math.cos(a),math.sin(a);st=.44 if vg[o[0]]==0 else .52;nb+=1
    for i in range(int(rg.integers(2,4))):
        for j in range(int(rg.integers(4,6))):
            u=(j-2)*st+rg.normal()*.04;v=(i-1)*st*1.25+rg.normal()*.03;X=x+u*ca+v*sa;Z=z-u*sa+v*ca
            if dt0[int((Z-Z0)/P),int((X-X0)/P)]>.45:N_.append((o[0],X,Z,rg.uniform(.8,1.15),rg.random()*6.283,rg.random()))
O=N_;print('kitchen beds',nb)
a=np.array([o[0] for o in O]);print({k:int((a==i).sum()) for i,k in enumerate(K) if (a==i).any()},len(O))
O.sort(key=lambda o:(int((o[1]-X0)//64),int((o[2]-Z0)//64)));buf=b''.join(struct.pack('<hhBBBB',int(round(x*5)),int(round(z*5)),k,int(np.clip(s*127,1,255)),int(y/6.2832*255),int(v*255)) for k,x,z,s,y,v in O);open(R+'jongno/data/plants.bin','wb').write(buf);print(len(buf),os.path.getsize(R+'jongno/data/noplant.png'),round(time.time()-t0,1),'s')
from PIL import Image
im=Image.fromarray((gm//127).astype(np.uint8),'P');im.putpalette([0,0,0,128,128,128,255,255,255]);im.save(R+'jongno/data/noplant.png',bits=2,optimize=True);print(os.path.getsize(R+'jongno/data/noplant.png'))
