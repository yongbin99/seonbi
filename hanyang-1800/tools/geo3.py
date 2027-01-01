# Finer ground for the harbours on the Han River -> jongno/data/bank.png (heights, 8 m cells, squares of 1024 m, one under the other)
# The river's outline is that of today (Overture); the beaches in front of it and the slope down to the water are guessed, since the old shore lies under embankments.
import sys;sys.path.insert(0,'tools')
import json,numpy as np,pyarrow.parquet as pq,shapely
from scipy import ndimage as ndi
from PIL import Image,ImageDraw
from geo1 import P,G,sample
W=json.load(open('jongno/data/world.json'));N=128;C=8.;WL=1.9
SQ={'m':(-4040,3010),'y':(-3400,4060),'s':(-4960,2230),'b':(420,4980),'d':(2561,2901),'q':(4901,-3099),
  'n':(-2760,5120),'o':(-2760,6020),'t':(-3660,5700),
  'g':(4860,1330),'h':(5840,1330),'i':(5440,350),'j':(4150,1900),'k':(3440,2580),'u':(6100,3400),'v':(7300,2120)} # Mapo, Yongsan, Seogang, Seobinggo, Dumopo, the foot of Cheonjangsan with Cheongnyangsa, Noryang (three); Salgoji with the two streams (five), Ttukseom, Hwayangjeong: north-west corners
def rd(f): a=np.asarray(Image.open(f).convert('RGB')).astype('f4');return (a[...,0]*256+a[...,1])*.04-20
HI,HO=rd('jongno/data/height.png'),rd('jongno/data/outer_h.png')
def base(x,z): # the same as terrainH in js/core.js
    u,v=(x-W['x0'])/4,(z-W['z0'])/4;e=np.clip(np.minimum(np.minimum(u,v),np.minimum(2047-u,2047-v))/45,0,1)
    return ndi.map_coordinates(HI,[v,u],order=1,mode='nearest')*e+ndi.map_coordinates(HO,[(z-W['oz'])/32,(x-W['ox'])/32],order=1,mode='nearest')*(1-e)
riv=[shapely.from_wkb(r['geometry']) for r in pq.read_table('raw/water_han.parquet').to_pylist() if ((r.get('names') or {}).get('primary'))=='한강']
riv=[p for g in riv for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
# Noryang: the three squares n, o, t belong together. The sands before the north bank, now embanked or dredged away, are put back (their outline is guessed; old maps show sand there)
NOR='not';SAND=shapely.Polygon([(-2640,5060),(-2600,5300),(-2560,5520),(-2470,5720),(-2405,5796),(-2330,5820),(-2240,5852),(-2120,5900),(-2000,5950),(-1900,5950),(-1700,5900),(-1600,5300),(-1600,5000)]);CUT=[(-2470,5720),(-2405,5796),(-2330,5820),(-2240,5852),(-2120,5900),(-2120,5960),(-2240,5910),(-2330,5880),(-2405,5860),(-2470,5800)] # the shore at the bridge lies 20 m further back than today
def inn(x,z,K=NOR): # metres to the rim of the squares K taken together; the distance to the rim of the nearest square would be small in the middle of every joint and leave a bar of the old ground across the water there
    u=shapely.unary_union([shapely.box(a,b,a+(N-1)*C,b+(N-1)*C) for a,b in (SQ[q] for q in K)]);return shapely.distance(shapely.points(x,z),u.boundary)*shapely.covers(u,shapely.points(x,z))
# Salgoji: the five squares g h i j k belong together. Below the bridge the survey's line of the Jungnang stream is followed, above it both streams are given back some of the bends that were cut off in the 20th century (guessed). x, z, width of the water
SAL='ghijk';JUNG=[(3690,3200,90),(3840,3034,74),(3989,2929,66),(4102,2849,62),(4238,2745,60),(4400,2598,60),(4640,2320,58),(4844,2120,58),(5085,1976,56),(5293,1894,54),(5450,1862,50),(5594,1856,48),(5760,1862,50),(5960,1900,56),(6160,1996,54),(6330,2030,50),(6500,2120,50),(6700,2240,50),(6900,2200,48),(7100,2120,48)]
GAE=[(5600,120,26),(5640,330,26),(5760,540,27),(5790,740,26),(5900,930,28),(6050,1100,28),(6020,1290,27),(6110,1440,28),(6090,1620,30),(6030,1780,32),(5966,1900,34)]
def band(L): # the water of a stream as an area
    P_=np.array(L,float);t=np.arange(len(P_));u=np.linspace(0,len(P_)-1,len(P_)*12);from scipy.interpolate import CubicSpline as Cs;q=Cs(t,P_)(u);return shapely.unary_union([shapely.LineString(q[i:i+2,:2]).buffer(q[i,2]/2) for i in range(len(q)-1)])
STR=[band(JUNG),band(GAE)]
rng=np.random.default_rng(1483);WOB=ndi.gaussian_filter(rng.standard_normal((420,420)),1.3);WOB/=np.abs(WOB).max() # the same unevenness in every square: one value for 12 m
rows=[]
for k,(x0,z0) in SQ.items():
    if k in 'qv': # no river: the natural ground alone
        j,i=np.mgrid[0:N,0:N];x,z=x0+i*C,z0+j*C;h=ndi.gaussian_filter(np.maximum(sample(x,z,G),2.2),1.);e=np.minimum(np.minimum(i,j),np.minimum(N-1-i,N-1-j))*C;t=np.clip((e-8)/96,0,1);t=t*t*(3-2*t);h=base(x,z)*(1-t)+h*t;rows.append(h);print(k,'heights',np.round([h.min(),np.median(h),h.max()],1));continue
    if k in SAL+'u':
        q=2.;M=260;n=int((N*C+2*M)/q);im=Image.new('L',(n,n));d=ImageDraw.Draw(im)
        for p in [shapely.transform(p,lambda a:np.array([P(*b) for b in a])) for p in riv]+(STR if k!='u' else []):
            d.polygon([((a-x0+M)/q,(b-z0+M)/q) for a,b in p.exterior.coords],fill=1)
            for h in p.interiors:d.polygon([((a-x0+M)/q,(b-z0+M)/q) for a,b in h.coords],fill=0)
        w=np.asarray(im)>0;D=(ndi.distance_transform_edt(~w)-ndi.distance_transform_edt(w))*q;D=ndi.gaussian_filter(D,3);j,i=np.mgrid[0:N,0:N];x,z=x0+i*C,z0+j*C
        D=ndi.map_coordinates(D,[(z-z0+M)/q,(x-x0+M)/q],order=1)+5*ndi.map_coordinates(WOB,[(z-300)/12,(x-3400)/12],order=1,mode='wrap')
        g=ndi.gaussian_filter(np.maximum(sample(x,z,G),2.2),1.2);hl=np.clip((g-17)/12,0,1) # meadows that the floods reach; where hills come close the bank is steep
        bed=WL+np.maximum(.060*D,-1.5 if k!='u' else -4.6);e=.05*np.minimum(D,45)+(.055+.33*hl)*np.clip(D-45,0,None);h=np.where(D<0,bed,np.minimum(np.maximum(g,WL+.05*np.minimum(D,60)),WL+e));h=np.where(D>-8,ndi.gaussian_filter(h,.7),h)
        b_=base(x,z)
        if k=='k': # over the square of Dumopo
            u,v=(x-SQ['d'][0])/C,(z-SQ['d'][1])/C;t=np.clip((np.minimum(np.minimum(u,v),np.minimum(N-1-u,N-1-v))-1)/4,0,1);b_=b_*(1-t)+ndi.map_coordinates(rows[4],[v,u],order=1,mode='nearest')*t
        e=inn(x,z,SAL) if k!='u' else np.minimum(np.minimum(i,j),np.minimum(N-1-i,N-1-j))*C;t=np.clip((e-8)/(96 if k!='k' else 70),0,1);t=t*t*(3-2*t);h=b_*(1-t)+h*t;rows.append(h);print(k,'heights',np.round([h.min(),np.median(h),h.max()],1))
        print('\n'.join(''.join('~' if v<1.9 else '.' if v<3 else ',' if v<5 else ':' if v<8 else '+' if v<12 else 'o' if v<20 else '#' if v<40 else '^' for v in r[::3]) for r in h[::6]));continue
    q=2.;M=120;n=int((N*C+2*M)/q);im=Image.new('L',(n,n));d=ImageDraw.Draw(im);f=lambda c:[((P(a,b)[0]-x0+M)/q,(P(a,b)[1]-z0+M)/q) for a,b in c]
    for p in riv:
        d.polygon(f(p.exterior.coords),fill=1)
        for h in p.interiors:d.polygon(f(h.coords),fill=0)
    if k in NOR:
        for c,v in((CUT,1),(SAND.exterior.coords,0)):d.polygon([((a-x0+M)/q,(b-z0+M)/q) for a,b in c],fill=v)
    w=np.asarray(im)>0;D=(ndi.distance_transform_edt(~w)-ndi.distance_transform_edt(w))*q # metres from the water's edge, positive on land
    rng=np.random.default_rng(7);wob=ndi.gaussian_filter(rng.standard_normal((n,n)),14);D=ndi.gaussian_filter(D,5)+wob/np.abs(wob).max()*7
    j,i=np.mgrid[0:N,0:N];x,z=x0+i*C,z0+j*C;D=ndi.map_coordinates(D,[(z-z0+M)/q,(x-x0+M)/q],order=1)
    g=np.maximum(sample(x,z,G),2.2);g=ndi.gaussian_filter(g,1.2)
    beach=WL+np.where(D<0,np.maximum(.075*D,-4.6),.05*np.minimum(D,45)+.17*np.clip(D-45,0,40)+.42*np.clip(D-85,0,None)) # sand, then a low bank, then the natural ground
    if k in NOR: # the sands rise gently to 2 m above the river
        s=shapely.contains_xy(SAND,x,z);u=WL+.35+1.1*np.clip(D/160,0,1)+.035*np.clip(5480-z,0,None);g=np.where(s,np.where(g<4,u,np.minimum(g,u)),g)
    low=WL+.05*np.minimum(D,60)
    if k in NOR:low=np.where(s,np.minimum(low,u),low);g=np.where(s,np.maximum(g,low),g)
    h=np.where(D<0,beach,np.minimum(np.maximum(g,low),beach));h=np.where(D>-8,ndi.gaussian_filter(h,.8),h)
    e=inn(x,z) if k in NOR else np.minimum(np.minimum(i,j),np.minimum(N-1-i,N-1-j))*C;t=np.clip((e-8)/96,0,1);t=t*t*(3-2*t);h=base(x,z)*(1-t)+h*t
    rows.append(h);print(k,'land',round((D>0).mean(),2),'heights',np.round([h.min(),np.median(h),h.max()],1))
    print('\n'.join(''.join('~' if v<0 else '-' if v<1.9 else '.' if v<4 else ':' if v<8 else '+' if v<20 else '#' if v<40 else '^' for v in r[::3]) for r in h[::6]))
q=np.round((np.concatenate(rows)+20)/.04).astype('u2');Image.fromarray(np.dstack([(q>>8).astype('u1'),(q&255).astype('u1'),np.zeros_like(q,'u1')])).save('jongno/data/bank.png',optimize=True)
