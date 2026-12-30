import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Stage 2: heightmaps, splats, compounds, houses -> jongno/data
import sys,pickle,math,json;sys.path.insert(0,'tools')
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
from PIL import Image,ImageDraw
from geo1 import P,X0,Z0,N,CELL,sample,G,MX,MY,LON0,LAT0
from places import P as PL
from palaces import B,RING
D=pickle.load(open('raw/geo1.pkl','rb'));rng=np.random.default_rng(1800)
wall=D['wall'];wallP=Polygon(wall)
xs,zs=np.meshgrid(X0+np.arange(N)*CELL,Z0+np.arange(N)*CELL)
H=sample(xs,zs,G).astype('f8')
def bump(lon,lat,target,r):
    x,z=P(lon,lat);d=np.hypot(xs-x,zs-z);m=d<120;cur=H[m].max();H[:]+=max(0,target-cur)*np.exp(-(d/r)**2)
bump(126.9738,37.5930,342,230);bump(126.9579,37.5850,338,230);bump(126.9880,37.5517,265,260);bump(127.0073,37.5804,125,150);bump(126.9458,37.5769,296,230)
# rugged micro relief on steep ground
def noise(sh,sc,seed):
    r=np.random.default_rng(seed);o=np.zeros(sh);a=1
    for s in sc:
        g=r.standard_normal((sh[0]//s+3,sh[1]//s+3));z=ndi.zoom(g,s,order=3)[s:s+sh[0],s:s+sh[1]];o+=a*z;a*=.55
    return o
gy,gx=np.gradient(H,CELL);sl=np.hypot(gx,gy)
nz=noise(H.shape,[24,12,6],7)
H+=nz*np.clip((sl-.18)/.35,0,1)*2.6
def blend_pad(cx,cz,w,d,rot,mar,y=None):
    R=(math.hypot(w,d)/2+mar)
    i0,i1=[int(np.clip((v-X0)/CELL,0,N-1)) for v in(cx-R,cx+R)];j0,j1=[int(np.clip((v-Z0)/CELL,0,N-1)) for v in(cz-R,cz+R)]
    sx,sz=xs[j0:j1+1,i0:i1+1]-cx,zs[j0:j1+1,i0:i1+1]-cz
    c,s=math.cos(rot),math.sin(rot);lx=c*sx-s*sz;lz=s*sx+c*sz
    q=np.hypot(np.maximum(np.abs(lx)-w/2,0),np.maximum(np.abs(lz)-d/2,0))
    t=np.clip(1-q/mar,0,1);t=t*t*(3-2*t);h=H[j0:j1+1,i0:i1+1]
    if y is None: y=float((h*(q<=0)).sum()/max(1,(q<=0).sum())) if (q<=0).any() else float(h.mean())
    H[j0:j1+1,i0:i1+1]=h*(1-t)+y*t
    return y
def rotof(a,f):
    f=180 if f is None else f
    c=[a%360,(a+180)%360];return math.radians(min(c,key=lambda t:abs(((180-t)-f+180)%360-180)))
placeD={p[0]:p for p in PL}
bl=[];dams=[]
def addb(n,s,x,z,w,d,rot,nb,nd,h,base,roof,style,lay,**k): bl.append(dict(n=n,s=s,x=round(x,2),z=round(z,2),w=w,d=d,r=round(rot,4),nb=nb,nd=nd,h=h,b=base,roof=roof,st=style,l=lay,**k))
def loc(cx,cz,rot,lx,lz): c,s=math.cos(rot),math.sin(rot);return cx+c*lx+s*lz,cz-s*lx+c*lz
occ=np.zeros((8192,8192),'u1')
def rmask(polys,val,arr=occ,sc=1.0):
    n=arr.shape[0]
    for q in polys:
        for g in (q.geoms if hasattr(q,'geoms') else [q]):
            if g.is_empty: continue
            b=g.bounds;x0=max(0,int((b[0]-X0)*sc)-1);z0=max(0,int((b[1]-Z0)*sc)-1);x1=min(n,int((b[2]-X0)*sc)+2);z1=min(n,int((b[3]-Z0)*sc)+2)
            if x1<=x0 or z1<=z0: continue
            im=Image.new('L',(x1-x0,z1-z0));d=ImageDraw.Draw(im)
            f=lambda c:[((x-X0)*sc-x0,(z-Z0)*sc-z0) for x,z in c]
            d.polygon(f(g.exterior.coords),fill=1)
            for h in g.interiors: d.polygon(f(h.coords),fill=0)
            m=np.asarray(im)>0;arr[z0:z1,x0:x1][m]=val
def rect(cx,cz,w,d,rot): return Polygon([loc(cx,cz,rot,a*w/2,b*d/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
# order pads: big courts first
for n,lo,la,w,d,a,cd,st,gp in RING:
    x,z=P(lo,la);rot=math.radians(a);blend_pad(x,z,w+4,d+4,rot,14)
blocks=[]
for n,s,lo,la,w,d,a,nb,nd,h,b,roof,st,lay,f in B:
    x,z=P(lo,la);rot=rotof(a,f);blend_pad(x,z,w+7,d+9,rot,9)
    addb(n,s,x,z,w,d,rot,nb,nd,h,b,roof,st,lay);blocks.append(rect(x,z,w+7,d+9,rot))
for n,lo,la,w,d,a,cd,st,gp in RING:
    x,z=P(lo,la);rot=math.radians(a);blocks.append(rect(x,z,w+3,d+3,rot))
    for side,(L,off,ang) in dict(S=(w,(0,d/2-cd/2),0),N=(w,(0,-d/2+cd/2),180),E=(d-2*cd,(w/2-cd/2,0),90),W=(d-2*cd,(-w/2+cd/2,0),-90)).items():
        gap=gp['SNEW'.index(side)]
        segs=[(-L/2,L/2)] if not gap else [(-L/2,-gap),(gap,L/2)]
        for u,v in segs:
            m=(u+v)/2;l=v-u
            if l<4: continue
            t=math.radians(ang);lx=off[0]+math.cos(t)*m;lz=off[1]-math.sin(t)*m
            px,pz=loc(x,z,rot,lx,lz)
            # corridors open toward the court: face inward
            addb(n,'',px,pz,round(l,2),cd,rot+t+math.pi,max(2,round(l/3.1)),2 if cd>5 else 1,3.0,.5,'gab',st,'gallery' if cd>4.5 else 'corr')
# ---- office compounds
yx,_=P(126.9769,37.573)
CO={}
for i,(k,w,d,f) in enumerate([('uijeongbu',92,104,270),('ijo',78,100,270),('hanseongbu',78,100,270),('hojo',88,100,270),('giroso',70,96,270),('yejo',78,104,90),('jungchubu',72,104,90),('saheonbu',66,104,90),('byeongjo',80,104,90),('hyeongjo',78,104,90),('gongjo',76,104,90)]): CO[k]=(w,d,f)
for k,w,d,f in [('uigeumbu',62,56,180),('jeonok',46,42,0),('upo',52,50,180),('jwapo',52,50,180),('jangak',74,62,0),('hyemin',50,46,0),('dohwa',42,40,180),('sayeok',60,56,180),('seonhye',86,66,0),('hadogam',110,80,0),('hundo',66,54,180),('eoyeong',90,70,180),('geumwi',72,60,90),('jangyong',84,60,180),('bibyeon',46,44,90),('jeonui',48,46,90),('gwansang',44,40,180),('sabok',72,60,180),('jungak',46,40,180),('donghak',46,42,180),('namhak',46,42,0),('seohak',44,42,90),('jongchin',62,56,180),('sagan',50,46,270),('chunghun',52,48,180),('gungi',84,70,0),('nambyeol',80,76,180),('taepyeong',60,56,180),('bongsang',62,54,180),('naesu',52,46,180),('naeja',50,46,180),('eoui',70,64,180),('sujin',52,50,180),('gyeonggi',110,84,90),('jojiseo',44,40,180),('chongyung',90,60,180),('namso',60,46,0)]: CO[k]=(w,d,f)
cinfo=[]
for k,(w,d,f) in CO.items():
    p=placeD[k];x,z=P(p[4],p[5])
    if k in('uijeongbu','ijo','hanseongbu','hojo','giroso'): x=yx+29+d/2
    if k in('yejo','jungchubu','saheonbu','byeongjo','hyeongjo','gongjo'): x=yx-29-d/2
    rot=math.radians(180-f);y=blend_pad(x,z,w+4,d+4,rot,22)
    big=k in('uijeongbu','ijo','hanseongbu','hojo','yejo','jungchubu','saheonbu','byeongjo','hyeongjo','gongjo','gyeonggi','nambyeol','eoui','hadogam','gungi','seonhye')
    fort=p[6]=='fort'
    blocks.append(rect(x,z,w+3,d+3,rot))
    def A(n,s,lx,lz,ww,dd,r2,nb,nd,h,b,roof,st,lay):
        a,c=loc(x,z,rot,lx,lz);addb(n,s,a,c,ww,dd,rot+r2,nb,nd,h,b,roof,st,lay,cp=k)
    gw=9 if big else 6
    # street range with main gate
    A(p[1],p[2],0,d/2-2.4,gw,4.6,0,3,2,4.2 if big else 3.6,.5,'gab','off','gate')
    L=(w-gw)/2-.6
    for sgn in(-1,1): A(p[1]+' 행랑','',sgn*(gw/2+.3+L/2),d/2-2.2,round(L,2),4.0,math.pi,max(3,round(L/2.7)),1,2.8,.4,'gab','off','corr')
    mw=min(w*.42,26 if big else 17);nb=7 if big else 5
    A(p[1]+' 대청','',0,-d*.16,mw,9.5 if big else 7.5,0,nb,3,3.7 if big else 3.3,1.1,'pal','off','school' if p[6]=='school' else 'court')
    if d>60: A(p[1]+' 내아','',0,-d*.38,mw*.8,7,0,5,2,3.1,.7,'pal','off','res')
    if big: A(p[1]+' 중문','',0,d*.14,8,4,0,3,1,3.4,.4,'gab','off','gate')
    wl=d*.34
    for sgn in(-1,1): A(p[1]+(' 동각' if sgn<0 else ' 서각'),'',sgn*(w/2-6),-d*.12,round(wl,1),5,-sgn*math.pi/2,max(4,round(wl/2.8)),2,2.9,.6,'gab','off','store' if (fort or k in('seonhye','hojo','naesu')) else 'res')
    c=[loc(x,z,rot,a*w/2,b*d/2) for a,b in((-1,1),(-1,-1),(1,-1),(1,1))];dams.append(dict(p=c,h=2.3,k=1))
    cinfo.append((k,x,z,w,d,rot))
# shrine/other precinct walls
def precinct(k,lo,la,w,d,a,gap=None,h=2.4):
    x,z=P(lo,la);rot=math.radians(a);c=[loc(x,z,rot,p*w/2,q*d/2) for p,q in((-.12,1),(-1,1),(-1,-1),(1,-1),(1,1),(.12,1))]
    dams.append(dict(p=c,h=h,k=1));blocks.append(rect(x,z,w+3,d+3,rot))
precinct('gyeongmo',126.99905,37.57960,88,96,5);precinct('yuksang',126.97382,37.58510,50,104,-17);precinct('seonhui',126.96900,37.58345,34,38,5)
precinct('dongmyo',127.01833,37.57300,62,86,22);precinct('nammyo',126.97420,37.55622,46,54,10);precinct('sajik',126.96800,37.57585,110,96,-6,h=1.8)
precinct('mohwa',126.95880,37.57340,56,48,75);precinct('myeongnye',126.97515,37.56622,120,96,-10)
for q in D['pw']: dams.append(dict(p=q,h=3.0,k=2))
GBz=D['zones']
for k in('GB',): dams.append(dict(p=GBz[k],h=3.6,k=3))   # ruined wall
dams.append(dict(p=GBz['GH'],h=3.0,k=2))
dams=[dict(p=[(round(a,1),round(b,1)) for a,b in LineString(q['p']).simplify(.6).coords],h=q['h'],k=q['k']) for q in dams]
# yukjo avenue level
ys0=P(0,37.5756)[1];ys1=P(0,37.5702)[1]
# ---- conjectural palace infill
pocc=np.zeros((8192,8192),'u1');rmask([b.buffer(3) for b in blocks],1,pocc)
def fits(poly,arr):
    x0,z0,x1,z1=poly.bounds
    pts=np.stack(np.meshgrid(np.arange(x0,x1,1.5),np.arange(z0,z1,1.5)),-1).reshape(-1,2)
    a=np.array(poly.exterior.coords)[:4];ins=np.ones(len(pts),bool)
    for i in range(4):
        e=a[(i+1)%4]-a[i];ins&=((pts[:,0]-a[i,0])*e[1]-(pts[:,1]-a[i,1])*e[0])*orient(a)<=0
    q=pts[ins].astype(int)-[int(X0),int(Z0)]
    return not arr[np.clip(q[:,1],0,8191),np.clip(q[:,0],0,8191)].any()
def orient(a): return 1 if ((a[1,0]-a[0,0])*(a[2,1]-a[0,1])-(a[1,1]-a[0,1])*(a[2,0]-a[0,0]))>0 else -1
sbuf=unary_union([LineString(s['p']).buffer(s['w']/2+5) for s in D['streams']])
rmask([sbuf],1,pocc);rmask([LineString(q['p']).buffer(3) for q in dams if q['k']==2],1,pocc)
inf=0
areas=[('CD',[(126.9902,37.5779),(126.9945,37.5779),(126.9949,37.5806),(126.9902,37.5806)],130,-3),('GH',[(126.9663,37.5700),(126.9708,37.5697),(126.9708,37.5735),(126.9668,37.5733)],90,28)]
for zn,pg,cnt,ang in areas:
    pgp=Polygon([P(*q) for q in pg]).intersection(Polygon(GBz[zn]).buffer(-7));b=pgp.bounds;t=0
    for _ in range(9000):
        x,z=rng.uniform(b[0],b[2]),rng.uniform(b[1],b[3])
        w=float(rng.choice([10,13,16,20]));d=float(rng.choice([4.5,5,6]));a=math.radians(ang)+(0 if rng.random()<.62 else math.pi/2)
        r=rect(x,z,w+3.5,d+4,a)
        if not pgp.contains(r) or not fits(r,pocc): continue
        rmask([r],1,pocc)
        addb('전각(추정)','',x,z,w,d,a,round(w/2.6),2 if d>4.8 else 1,3.0,.7,'gab' if rng.random()<.6 else 'pal','plain' if rng.random()<.5 else 'pal','res',c=1);inf+=1;t+=1
        if t>=cnt: break
for zn,pg,cnt,ang in areas:
    m=np.zeros((2048,2048),'u1');rmask([Polygon([P(*q) for q in pg])],1,m,.25);m=ndi.gaussian_filter(m.astype('f8'),4);H=H*(1-m)+ndi.gaussian_filter(H,5)*m
print('infill',inf,'unique',len(bl))
# ---- streams: level banks
def Hs(x,z): return ndi.map_coordinates(H,[(np.asarray(z)-Z0)/CELL,(np.asarray(x)-X0)/CELL],order=1,mode='nearest')
SO=[]
order=[0]+list(range(1,len(D['streams'])))
mainb=None
for i in order:
    s=D['streams'][i];p=np.array(s['p'])
    ins=(p[:,0]>X0+8)&(p[:,0]<X0+8180)&(p[:,1]>Z0+8)&(p[:,1]<Z0+8180)
    if ins.sum()<6: continue
    i0=np.argmax(ins);i1=len(ins)-np.argmax(ins[::-1]);p=p[i0:i1]
    g=Hs(p[:,0],p[:,1])
    if g[0]<g[-1] and s['n'][:3] in('홍제천','정릉천','중랑천','성북천'): p=p[::-1];g=g[::-1]
    g=np.minimum.accumulate(ndi.gaussian_filter1d(g,2));g=ndi.gaussian_filter1d(g,4)
    if mainb is not None and i<19 and '만초' not in s['n']:
        dd,ii=mainb[0].query(p[-1]); 
        if dd<40:
            e=mainb[1][ii];t=np.clip((np.arange(len(g))-len(g)+30)/30,0,1);g=np.maximum(g,e);g=np.minimum.accumulate(g*(1-t)+e*t)
    if i==0: mainb=(cKDTree(p),g.copy())
    w=np.full(len(p),float(s['w']))
    if i==0:
        x=p[:,0];w=np.interp(x,[P(126.9778,0)[0],P(126.983,0)[0],P(126.9903,0)[0],P(127.009,0)[0]],[11,12.5,24,30])
    t=cKDTree(p);m=np.argwhere(np.ones(1)) # noqa
    R=46;b=(p.min(0)-R,p.max(0)+R);ia=np.clip(((b[0]-[X0,Z0])/CELL).astype(int),0,N-1);ib=np.clip(((b[1]-[X0,Z0])/CELL).astype(int)+1,0,N)
    sx=xs[ia[1]:ib[1],ia[0]:ib[0]];sz=zs[ia[1]:ib[1],ia[0]:ib[0]]
    dd,ii=t.query(np.c_[sx.ravel(),sz.ravel()],distance_upper_bound=R);ok=np.isfinite(dd);ii2=np.where(ok,ii,0)
    tt=np.where(ok,np.clip((dd-w[ii2]/2-8)/28,0,1),1);tt=tt*tt*(3-2*tt)
    h=H[ia[1]:ib[1],ia[0]:ib[0]];H[ia[1]:ib[1],ia[0]:ib[0]]=h*tt.reshape(h.shape)+((g[ii2]-.08).reshape(h.shape))*(1-tt.reshape(h.shape))
    SO.append(dict(n=s['n'],d=s['d'],p=p,g=g,w=w))
# junctions may re-level: resample bank heights
H=ndi.gaussian_filter(H,.6)
for s in SO: s['g']=np.minimum.accumulate(ndi.gaussian_filter1d(Hs(s['p'][:,0],s['p'][:,1]),2))+.06
# ---- clip lanes out of compounds, add conjectural lanes into voids
mz=unary_union([LineString(r['p']).buffer(r['w']/2+13) for r in D['roads'] if r['c']==0 and any(k in r['n'] for k in('운종가','남대문로','돈화문로'))]);bu=unary_union([b.buffer(1.5) for b in blocks]);nr=[]
for r in D['roads']:
    if r['c']<2: nr.append(r);continue
    g=LineString(r['p']).difference(bu)
    pc=g.intersection(mz)
    for q in getattr(pc,'geoms',[pc]):
        if q.length>30: g=g.difference(q.buffer(.5))
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='LineString' and q.length>10: nr.append(dict(r,p=list(q.coords)))
D['roads']=nr
gg=np.zeros((1024,1024),'u1')
for r in nr: rmask([LineString(r['p']).buffer(5)],1,gg,.125)
bad=np.zeros((1024,1024),'u1');im=Image.new('L',(1024,1024));ImageDraw.Draw(im).polygon([((a-X0)/8,(b-Z0)/8) for a,b in wall],fill=1);bad[:]=1-np.asarray(im)
gy,gx=np.gradient(ndi.gaussian_filter(H,2),CELL);bad|=(np.hypot(gx,gy)[::2,::2]>.17).astype('u1')
rmask([Polygon(z).buffer(6) for k,z in GBz.items()]+blocks,1,bad,.125);bad=ndi.binary_dilation(bad,iterations=1);nl=0
for _ in range(420):
    dt=ndi.distance_transform_edt(gg==0)*8;dt[bad>0]=0;j=np.unravel_index(dt.argmax(),dt.shape)
    if dt[j]<34: break
    _,ix=ndi.distance_transform_edt(gg[max(0,j[0]-60):j[0]+60,max(0,j[1]-60):j[1]+60]==0,return_indices=True)
    jj=(min(j[0],60),min(j[1],60));t=np.array([ix[0][jj],ix[1][jj]])-jj;L=np.hypot(*t) or 1;t=t/L;pts=[]
    a=np.array(j,float)+t*(L+1);k=0
    while k<34:
        c=a-t*k;k+=1
        q=(int(c[0]),int(c[1]))
        if not(0<=q[0]<1024 and 0<=q[1]<1024) or (bad[q] and k>L): break
        if gg[q] and k>L+3: pts.append(c);break
        pts.append(c+np.array([-t[1],t[0]])*math.sin(k*.35+nl)*.7)
    if len(pts)<3: gg[j]=1;continue
    p=[(X0+c[1]*8+4,Z0+c[0]*8+4) for c in pts[::3]+[pts[-1]]]
    D['roads'].append(dict(n='',w=3.0,c=4,p=p));nl+=1;rmask([LineString(p).buffer(5)],1,gg,.125)
print('conjectural lanes',nl)
# ---- occupancy
for s in SO:
    rmask([LineString(s['p']).buffer(float(np.max(s['w']))/2+(7 if np.max(s['w'])>8 else 3.2))],1)
for r in D['roads']: rmask([LineString(r['p']).buffer(r['w']/2+.2)],1)
rmask([box(yx-28,ys0,yx+28,ys1)],1)
rmask([Polygon(z).buffer(4) for k,z in GBz.items() if k not in('DS','SG','GM','SJ','YS')],1)
rmask(blocks,1);rmask([LineString(wall[i:i+3]).buffer(9) for i in range(0,len(wall)-1,2)],1)
rmask([b.buffer(4) for b in blocks],1)
ANCH=dict(pagoda=(126.9883,37.5715,16),jongnu=(126.98322,37.56983,14),ihyeon=(127.0003,37.57115,26),chilpae=(126.9731,37.5599,26),hull=(127.0036,37.5674,75),seonnong=(127.0319,37.5812,22),seonjam=(126.9993,37.5935,20),yeongeun=(126.9595,37.5723,20),sungnyeout=(126.9750,37.5593,18),heungout=(127.0101,37.5712,30),wongak=(126.9883,37.5715,20))
rmask([Point(*P(a,b)).buffer(r) for a,b,r in ANCH.values()],1)
gy,gx=np.gradient(H,CELL);sl=ndi.gaussian_filter(np.hypot(gx,gy),2)
steep=ndi.zoom((sl>.21).astype('u1'),4,order=0)[:8192,:8192];occ|=steep
# ---- houses
T=[(8.4,7.4),(12,11),(14,13),(14,14),(17,16),(20,20),(34,32),(9,8),(9,8),(12,9),(14,12),(13,10)]
TP=[]
for w,d in T:
    a,b=np.meshgrid(np.linspace(-w/2,w/2,int(w/1.3)+1),np.linspace(-d/2,d/2,int(d/1.3)+1));TP.append(np.stack([a.ravel(),b.ravel()],1))
def tryput(ty,x,z,rot,scale=1.0):
    q=TP[ty];c,s=math.cos(rot),math.sin(rot)
    ix=(x+c*q[:,0]+s*q[:,1]-X0).astype(int);iz=(z-s*q[:,0]+c*q[:,1]-Z0).astype(int)
    if ix.min()<2 or iz.min()<2 or ix.max()>8189 or iz.max()>8189: return False
    if occ[iz,ix].any(): return False
    occ[iz,ix]=2
    if ty in(7,8,9): return True
    occ[iz,np.minimum(ix+1,8191)]=2;occ[np.minimum(iz+1,8191),ix]=2
    return True
hs=[];wx=wallP
from shapely import prepared,contains_xy
bb=lambda lo0,la0,lo1,la1:(P(lo0,la0)[0],P(0,la1)[1],P(lo1,la1)[0],P(0,la0)[1])
DIST=dict(buk=bb(126.980,37.5765,126.9895,37.587),seo=bb(126.9655,37.5745,126.974,37.587),nam=bb(126.980,37.556,127.000,37.5645),jung=bb(126.978,37.5645,126.999,37.5695),ban=bb(126.996,37.580,127.003,37.589),mid=bb(126.977,37.5695,126.999,37.5765))
PR=dict(buk=[.03,.10,.13,.24,.22,.17,.09,0,0,0,0,.02],seo=[.08,.24,.22,.18,.12,.05,.02,0,0,0,0,.09],nam=[.10,.28,.22,.16,.08,.03,.01,0,0,0,0,.12],jung=[.05,.15,.17,.27,.18,.08,0,.02,.04,0,0,.04],ban=[.16,.32,.24,.08,.02,0,0,.02,0,0,0,.16],mid=[.05,.15,.18,.25,.18,.09,.01,.01,.04,0,.01,.03],els=[.14,.33,.23,.08,.03,.01,0,.02,0,0,.01,.15],out=[.22,.38,.20,.02,0,0,0,.01,0,0,.02,.15])
def dist(x,z,ins):
    if not ins: return 'out'
    for k,b in DIST.items():
        if b[0]<x<b[2] and b[1]<z<b[3]: return k
    return 'els'
inside=np.asarray(Image.fromarray(np.zeros((2048,2048),'u1')));im=Image.new('L',(2048,2048));ImageDraw.Draw(im).polygon([((a-X0)/4,(b-Z0)/4) for a,b in wall],fill=1);inside=np.asarray(im)
isin=lambda x,z:bool(inside[int(np.clip((z-Z0)/4,0,2047)),int(np.clip((x-X0)/4,0,2047))])
jx=[P(126.9775,0)[0],P(127.0005,0)[0]]
def walk(r):
    ls=LineString(r['p']);L=ls.length;cl=r['c'];w=r['w']
    for side in(1,-1):
        s=2.+rng.uniform(0,3)
        while s<L-3:
            p=ls.interpolate(s);q=ls.interpolate(min(L,s+1.5));dx,dz=q.x-p.x,q.y-p.y;n=math.hypot(dx,dz) or 1;dx/=n;dz/=n
            nx,nz=-dz*side,dx*side
            ins=isin(p.x+nx*8,p.y+nz*8);k=dist(p.x,p.y,ins)
            if not ins and rng.random()<(.35 if cl<2 else .72): s+=14;continue
            nm=r['n']
            if ('운종가' in nm and jx[0]<p.x<jx[1]) or ('남대문로' in nm and p.y<P(0,37.5655)[1]) or ('돈화문로' in nm): cand=[9,8]
            elif cl==0 and ins: cand=[int(rng.choice([8,7,3,9])),7,1,0]
            elif cl==0: cand=[int(rng.choice([7,10,1,11])),7,0]
            elif cl==1: cand=[int(rng.choice([7,8,3,1,4,10])),int(rng.choice(12,p=PR[k])),1,0]
            else:
                a=int(rng.choice(12,p=PR[k]));cand=[a,1 if a>2 else 11,0]
            put=False
            for ty in cand:
                tw,td=T[ty];o=w/2+1.5+td/2+(0 if ty in(7,8,9) else rng.uniform(0,.8))
                m=ls.interpolate(min(L,s+tw/2));cx,cz=m.x+nx*o,m.y+nz*o
                rot=math.atan2(-nx,-nz)
                if tryput(ty,cx,cz,rot): hs.append((cx,cz,rot,ty));s+=tw+(1.05 if ty in(7,8,9) else rng.uniform(.5,1.6));put=True;break
            if not put: s+=1.5 if cl==0 else 3
def bigpass(n,lo):
    b=wallP.bounds
    pts=np.c_[rng.uniform(b[0],b[2],n),rng.uniform(b[1],b[3],n)]
    pts=pts[occ[np.clip((pts[:,1]-Z0).astype(int),0,8191),np.clip((pts[:,0]-X0).astype(int),0,8191)]==0]
    d,i=rk.query(pts)
    for (x,z),dd,ii in zip(pts,d,i):
        if not isin(x,z) or dd>60: continue
        k=dist(x,z,True);a=int(rng.choice(12,p=PR[k]))
        if a<lo or a in(7,8,10,11): continue
        f=RT[ii]-[x,z];c=[RA[ii]+math.pi/2*j for j in range(4)];rot=max(c,key=lambda t:math.sin(t)*f[0]/(dd+1)+math.cos(t)*f[1]/(dd+1)+.35*math.cos(t))
        o=T[a][1]/2+3.2;fx,fz=math.sin(rot),math.cos(rot)
        if dd<30: x,z=RT[ii][0]-fx*o,RT[ii][1]-fz*o
        if tryput(a,x,z,rot): hs.append((x,z,rot,a))
RT=[];RA=[]
for r in D['roads']:
    p=np.array(r['p'])
    if len(p)>1: p=np.array([LineString(p).interpolate(t).coords[0] for t in np.arange(0,LineString(p).length,6)]+[p[-1]])
    if len(p)<2: continue
    e=np.gradient(p,axis=0);RT.append(p);RA.append(np.arctan2(e[:,0],e[:,1]))
RT=np.concatenate(RT);RA=np.concatenate(RA);rk=cKDTree(RT)
for r in D['roads']:
    if r['c']==0: walk(r)
bigpass(9000,6);bigpass(30000,4);bigpass(40000,3)
print('large lots',len(hs))
for r in sorted(D['roads'],key=lambda r:r['c']): 
    if r['c']: walk(r)
print('frontage houses',len(hs))
def cntin(): return sum(isin(h[0],h[1]) for h in hs)
wb=wallP.bounds
for ps in range(3):
    pts=np.c_[rng.uniform(wb[0]-250,wb[2]+250,70000),rng.uniform(wb[1]-150,wb[3]+250,70000)]
    free=occ[np.clip((pts[:,1]-Z0).astype(int),0,8191),np.clip((pts[:,0]-X0).astype(int),0,8191)]==0;pts=pts[free]
    d,i=rk.query(pts)
    for (x,z),dd,ii in zip(pts,d,i):
        ins=isin(x,z)
        if dd>(75 if ins else 40): continue
        if not ins and rng.random()<.7: continue
        k=dist(x,z,ins);a=int(rng.choice(12,p=PR[k]))
        rot=RA[ii]+math.pi/2*rng.integers(0,4)
        f=RT[ii]-[x,z]
        # face the road-ish and prefer south
        c=[RA[ii]+math.pi/2*j for j in range(4)];rot=max(c,key=lambda t:math.sin(t)*f[0]/(dd+1)+math.cos(t)*f[1]/(dd+1)+.35*math.cos(t))+rng.normal(0,.03)
        for ty in([a,11,0] if ps else [a,1,0]):
            if tryput(ty,x,z,rot): hs.append((x,z,rot,ty));break
    ci=cntin();print('pass',ps,len(hs),'inside',ci)
    if ci>22094: break
ins=np.array([isin(h[0],h[1]) for h in hs]);TARGET=22094
if ins.sum()>TARGET:
    # trim random small back houses to the 1789 census count
    idx=np.flatnonzero(ins&np.array([h[3] in(0,1,2,11) for h in hs]));drop=set(rng.choice(idx,ins.sum()-TARGET,replace=False).tolist());hs=[h for i,h in enumerate(hs) if i not in drop]
# riverside and roadside villages outside
def village(lo,la,n,r):
    x0,z0=P(lo,la);c=0
    for _ in range(n*12):
        a=rng.uniform(0,6.28);q=r*math.sqrt(rng.random());x,z=x0+q*math.cos(a),z0+q*math.sin(a)
        if not(X0+20<x<X0+8170 and Z0+20<z<Z0+8170): continue
        if tryput(ty:=int(rng.choice([0,1,2,11,3],p=[.25,.35,.2,.17,.03])),x,z,rng.normal(0,.5)): hs.append((x,z,rng.normal(0,.2),ty)) if False else hs.append((x,z,0.0,ty));c+=1
        if c>=n: break
for v in[(126.9450,37.5400,260,260),(126.9640,37.5400,240,260),(126.9720,37.5450,150,220),(127.0190,37.5745,160,220),(127.0230,37.5640,200,260),(127.0300,37.5700,120,240),(126.9560,37.5790,90,180),(126.9600,37.6000,60,150),(127.0120,37.5920,120,220),(126.9470,37.5650,90,200),(127.0050,37.5440,70,200),(126.9880,37.5420,110,220),(126.9470,37.5880,60,150)]: village(*v)
hs=np.array(hs);print('houses',len(hs),'inside',sum(isin(a,b) for a,b in hs[:,:2]),np.bincount(hs[:,3].astype(int)))
# trim yards: heights
yy=[]
for x,z,rot,ty in hs:
    w,d=T[int(ty)];q=np.array([loc(x,z,rot,a*w/2,b*d/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(0,0))]);h=Hs(q[:,0],q[:,1]);yy.append(h.mean()*.45+h.max()*.55)
def b2(b): return float(Hs(b['x'],b['z']))
for b in bl:
    q=np.array([loc(b['x'],b['z'],b['r'],a*b['w']/2,c*b['d']/2) for a,c in((-1,-1),(1,-1),(1,1),(-1,1),(0,0))]);b['y']=round(float(np.percentile(Hs(q[:,0],q[:,1]),80)),2)
# ---- bridges: r is the yaw of the span (local x), across the stream; ang and na are the yaw of the width
BR=[]
big={placeD[k][0]:P(placeD[k][4],placeD[k][5]) for k in('gwangtong','supyo','mojeon','jangtong','harang','hyogyeong','majeon','yeongdo','hyejeong')}
for r in D['roads']:
    l=LineString(r['p'])
    for si,s in enumerate(SO):
        sl_=LineString(s['p'])
        x=l.intersection(sl_)
        for g in (getattr(x,'geoms',[x]) if not x.is_empty else []):
            if g.geom_type!='Point': continue
            t=l.project(g);a,b=l.interpolate(max(0,t-3)),l.interpolate(t+3);ang=math.atan2(b.x-a.x,b.y-a.y)
            j=int(np.argmin(np.hypot(*(s['p']-[g.x,g.y]).T)))
            if any(math.hypot(q['x']-g.x,q['z']-g.y)<(10 if s['w'][j]<12 else 28) for q in BR): continue
            # align with stream normal
            e=s['p'][min(j+1,len(s['p'])-1)]-s['p'][max(j-1,0)];na=math.atan2(-e[1],e[0]);dl=((ang-na+math.pi/2)%math.pi)-math.pi/2;ang=na+max(-.6,min(.6,dl))
            nm=next((k for k,v in big.items() if math.hypot(v[0]-g.x,v[1]-g.y)<45),'')
            BR.append(dict(x=round(g.x,1),z=round(g.y,1),r=round(ang+math.pi/2,3),L=round(float(s['w'][j])/max(.75,math.cos(ang-na))+1.6,1),W=max(2.2,round(r['w']*.75,1)) if not nm else {'gwangtong':15,'supyo':7.5}.get(nm,8),y=round(float(s['g'][j]),2),n=nm))
for k,v in big.items():
    if not any(b['n']==k for b in BR):
        si=int(np.argmin([np.min(np.hypot(*(s['p']-v).T)) for s in SO]));s=SO[si];j=int(np.argmin(np.hypot(*(s['p']-v).T)));e=s['p'][min(j+1,len(s['p'])-1)]-s['p'][j-1]
        BR.append(dict(x=round(s['p'][j][0],1),z=round(s['p'][j][1],1),r=round(math.atan2(-e[1],e[0])+math.pi/2,3),L=round(float(s['w'][j])+1.6,1),W={'gwangtong':15,'supyo':7.5}.get(k,7),y=round(float(s['g'][j]),2),n=k))
print('bridges',len(BR),[b['n'] for b in BR if b['n']])
# ---- splats (4096 px, 2 m)
S=4096
def ras(items,dtype='L'):
    im=Image.new('L',(S*2,S*2));d=ImageDraw.Draw(im)
    for it in items: it(d)
    return np.asarray(im.resize((S,S),Image.BOX),'f4')/255
f1=lambda p:[(x-X0,z-Z0) for x,z in p]
road=ras([lambda d,r=r:d.line(f1(r['p']),fill=255,width=max(3,int(r['w'])),joint='curve') for r in D['roads']]+[lambda d:d.rectangle([yx-28-X0,ys0-Z0,yx+28-X0,ys1-Z0],fill=255)]+[lambda d:d.ellipse([a-X0-r,b-Z0-r,a-X0+r,b-Z0+r],fill=255) for a,b,r in[(*P(lo,la),r) for lo,la,r in ANCH.values()]])
chan=ras([lambda d,s=s:[d.line(f1(s['p'][i:i+2]),fill=255,width=int(round(s['w'][i]+3.2))) for i in range(len(s['p'])-1)]+[d.ellipse([a-X0-s['w'][i]/2-1.6,b-Z0-s['w'][i]/2-1.6,a-X0+s['w'][i]/2+1.6,b-Z0+s['w'][i]/2+1.6],fill=255) for i,(a,b) in enumerate(s['p'])] for s in SO])
hm=(occ==2).reshape(4096,2,4096,2).mean((1,3)).astype('f4')
for b in blocks: pass
bm=np.zeros((4096,4096),'u1');rmask(blocks,1,bm,.5)
built=np.clip(ndi.gaussian_filter(np.maximum(hm,bm.astype('f4')),1.2)*1.3,0,1)
sl2=ndi.zoom(np.hypot(*np.gradient(H,CELL)),2,order=1);H2=ndi.zoom(H,2,order=1)
n2=ndi.zoom(noise((2048,2048),[64,32,16],3),2,order=1)
zimg=np.zeros((4096,4096),'u1');rmask([Polygon(GBz['CD'])],1,zimg,.5);gar=zimg.astype(bool)&(np.arange(4096)[:,None]*2+Z0<P(0,37.5806)[1])
zimg2=np.zeros((4096,4096),'u1');rmask([Polygon(GBz['JM'])],1,zimg2,.5);zimg3=np.zeros((4096,4096),'u1');rmask([Polygon(GBz['GB'])],1,zimg3,.5)
near=ndi.gaussian_filter(np.maximum(built,road),14)
forest=np.clip((sl2-.13)/.16+n2*.25,0,1)*np.clip(1-near*1.6,0,1)
forest=np.maximum(forest,gar*np.clip(.75+n2*.3,0,1));forest=np.maximum(forest,(zimg2>0)*np.clip(.7+n2*.3,0,1));forest=np.maximum(forest,(zimg3>0)*np.clip(.28+n2*.35,0,1))
ins2=np.asarray(Image.fromarray(inside).resize((S,S),Image.NEAREST))>0
rock=np.clip((sl2-.42)/.3+n2*.12,0,1)
for lo,la,r in[(126.9579,37.5850,520),(126.9738,37.5930,300),(126.9590,37.5805,260)]:
    x,z=P(lo,la);d=np.hypot(X0+np.arange(S)*2-x,(Z0+np.arange(S)*2-z)[:,None]);rock=np.maximum(rock,np.clip(1.25-d/r,0,1)*np.clip((sl2-.2)/.25+n2*.4,0,1))
forest*=1-rock*.85
field=np.where(ins2,0,1)*np.clip((.10-sl2)/.05,0,1)*np.clip(1-near*2.2,0,1)*np.clip(n2*.8+.75,0,1)
for m in(built,road): forest*=np.clip(1-m*2,0,1)
keepclear=np.zeros((4096,4096),'u1');rmask([b.buffer(5) for b in blocks],1,keepclear,.5)
forest*=1-ndi.gaussian_filter(keepclear.astype('f4'),1)
wm=ras([lambda d:d.line(f1(wall),fill=255,width=26)]);forest*=1-wm
u8=lambda a:(np.clip(a,0,1)*255).astype('u1')
Image.fromarray(np.dstack([u8(road),u8(built),u8(forest)])).save('jongno/data/splat1.jpg',quality=84,subsampling=0)
Image.fromarray(np.dstack([u8(field),u8(chan),u8(rock)])).save('jongno/data/splat2.jpg',quality=90,subsampling=0)
# ---- height png
q=np.round((H+20)/.04).astype('u2');Image.fromarray(np.dstack([(q>>8).astype('u1'),(q&255).astype('u1'),np.zeros_like(q,'u1')])).save('jongno/data/height.png',compress_level=6)
np.save('raw/H.npy',H)
# outer terrain 32.768 km @32 m
M=1024;ox,oz=round(CX_:=X0+4096-16384),Z0+4096-16384
xo,zo=np.meshgrid(ox+np.arange(M)*32.,oz+np.arange(M)*32.);O=sample(xo,zo,G)
from peek import L as LD
import pyarrow.parquet as pq
w=[r['g'] for r in LD('water') if r['n']=='한강' and r['g'].geom_type=='Polygon']
im=Image.new('L',(M*4,M*4));d=ImageDraw.Draw(im)
for g in w:
    d.polygon([((P(a,b)[0]-ox)/8,(P(a,b)[1]-oz)/8) for a,b in g.exterior.coords],fill=255)
    for h in g.interiors: d.polygon([((P(a,b)[0]-ox)/8,(P(a,b)[1]-oz)/8) for a,b in h.coords],fill=0)
riv=np.asarray(im.resize((M,M),Image.BOX),'f4')/255
near_r=ndi.gaussian_filter(riv,7)
O=np.maximum(O,2);bank=np.clip(near_r*3,0,1)*(1-riv);O=np.where((bank>0)&(O<22),O*(1-bank*.6)+5.2*bank*.6,O);O=O*(1-riv)+(-3)*riv
sand=np.clip(near_r*3.2,0,1)*np.clip((13-O)/6,0,1)*(1-riv)
so=np.hypot(*np.gradient(O,32.));no=noise((M,M),[64,32,16,8],5)
fo=np.clip((so-.12)/.14+no*.2,0,1);ro=np.clip((so-.5)/.3,0,1)
q=np.round((O+20)/.04).astype('u2');Image.fromarray(np.dstack([(q>>8).astype('u1'),(q&255).astype('u1'),np.zeros_like(q,'u1')])).save('jongno/data/outer_h.png',compress_level=6)
Image.fromarray(np.dstack([u8(fo),u8(sand),u8(ro)])).save('jongno/data/outer_s.png',compress_level=6)
# ---- json
rd=lambda p,n=1:[round(float(v),n) for q in p for v in q]
W=dict(x0=X0,z0=Z0,ox=ox,oz=oz,yukjo=[round(yx,1),round(ys0,1),round(ys1,1)],
 wall=rd(wall),wallSurveyed=.726,
 streams=[dict(n=s['n'],d=s['d'],p=rd(s['p']),g=[round(float(v),2) for v in s['g']],w=[round(float(v),1) for v in s['w']]) for s in SO],
 roads=[dict(n=r['n'],w=r['w'],c=r['c'],p=rd(LineString(r['p']).simplify(.5).coords)) for r in D['roads']],
 zones={k:rd(v) for k,v in GBz.items()},dams=[dict(h=q['h'],k=q['k'],p=rd(q['p'])) for q in dams],bridges=BR,buildings=bl,compounds=[dict(id=k,x=round(x,1),z=round(z,1),w=w,d=d,r=round(r,4)) for k,x,z,w,d,r in cinfo],
 places=[dict(id=p[0],ko=p[1],hj=p[2],en=p[3],x=round(P(p[4],p[5])[0],1),z=round(P(p[4],p[5])[1],1),cat=p[6],c=p[7],t=p[8]) for p in PL])
for q in W['places']:
    for c in W['compounds']:
        if c['id']==q['id']: q['x'],q['z']=c['x'],c['z']
json.dump(W,open('jongno/data/world.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump([[round(x*10),round(z*10),round((r%(2*math.pi))*1000),int(t),round(y*100)] for (x,z,r,t),y in zip(hs,yy)],open('jongno/data/houses.json','w'),separators=(',',':'))
# preview
v=np.dstack([u8(.55+.2*n2*0+road*.4),u8(.6-built*.2),u8(.4+chan*.6)]);sh=np.clip(1+(np.gradient(H2,2)[0]+np.gradient(H2,2)[1])*1.2,.4,1.5)[...,None]
v=np.stack([.72-.35*forest-.1*built+.2*road+.1*rock,.70-.15*forest-.2*built+.1*road+.1*rock,.52-.25*forest-.15*built+.05*road+.25*rock+.5*chan],-1);v=v*sh
occ2=(occ==2).reshape(4096,2,4096,2).mean((1,3))>.5
v[occ2]*=.75;Image.fromarray(u8(v)).save('raw/preview.png');Image.fromarray(u8(v)).resize((1600,1600)).save(WORK+'/g2.png')
c=(int((P(126.9845,0)[0]-X0)/2),int((P(0,37.5725)[1]-Z0)/2));Image.fromarray(u8(v)).crop((c[0]-560,c[1]-420,c[0]+560,c[1]+420)).resize((1680,1260)).save(WORK+'/g3.png')
