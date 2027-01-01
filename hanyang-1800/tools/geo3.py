# Finer ground for the harbours on the Han River -> jongno/data/bank.png (heights, 8 m cells, squares of 1024 m, one under the other)
# The river's outline is that of today (Overture); the beaches in front of it and the slope down to the water are guessed, since the old shore lies under embankments.
import sys;sys.path.insert(0,'tools')
import json,numpy as np,pyarrow.parquet as pq,shapely
from scipy import ndimage as ndi
from PIL import Image,ImageDraw
from geo1 import P,G,sample
W=json.load(open('jongno/data/world.json'));N=128;C=8.;WL=1.9
SQ={'m':(-4040,3010),'y':(-3400,4060),'s':(-4960,2230),'b':(420,4980),'d':(2561,2901),'q':(4901,-3099),
  'n':(-2760,5120),'o':(-2760,6020),'t':(-3660,5700)} # Mapo, Yongsan, Seogang, Seobinggo, Dumopo, and the foot of Cheonjangsan with Cheongnyangsa: north-west corners
def rd(f): a=np.asarray(Image.open(f).convert('RGB')).astype('f4');return (a[...,0]*256+a[...,1])*.04-20
HI,HO=rd('jongno/data/height.png'),rd('jongno/data/outer_h.png')
def base(x,z): # the same as terrainH in js/core.js
    u,v=(x-W['x0'])/4,(z-W['z0'])/4;e=np.clip(np.minimum(np.minimum(u,v),np.minimum(2047-u,2047-v))/45,0,1)
    return ndi.map_coordinates(HI,[v,u],order=1,mode='nearest')*e+ndi.map_coordinates(HO,[(z-W['oz'])/32,(x-W['ox'])/32],order=1,mode='nearest')*(1-e)
riv=[shapely.from_wkb(r['geometry']) for r in pq.read_table('raw/water_han.parquet').to_pylist() if ((r.get('names') or {}).get('primary'))=='한강']
riv=[p for g in riv for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
# Noryang: the three squares n, o, t belong together. The sands before the north bank, now embanked or dredged away, are put back (their outline is guessed; old maps show sand there)
NOR='not';SAND=shapely.Polygon([(-2640,5060),(-2600,5300),(-2560,5520),(-2470,5720),(-2405,5796),(-2330,5820),(-2240,5852),(-2120,5900),(-2000,5950),(-1900,5950),(-1700,5900),(-1600,5300),(-1600,5000)]);CUT=[(-2470,5720),(-2405,5796),(-2330,5820),(-2240,5852),(-2120,5900),(-2120,5960),(-2240,5910),(-2330,5880),(-2405,5860),(-2470,5800)] # the shore at the bridge lies 20 m further back than today
def inn(x,z): # metres inside the three squares taken together
    return np.max([np.minimum(np.minimum(x-a,z-b),np.minimum(a+(N-1)*C-x,b+(N-1)*C-z)) for a,b in (SQ[q] for q in NOR)],0)
rows=[]
for k,(x0,z0) in SQ.items():
    if k=='q': # no river: the natural ground alone
        j,i=np.mgrid[0:N,0:N];x,z=x0+i*C,z0+j*C;h=ndi.gaussian_filter(np.maximum(sample(x,z,G),2.2),1.);e=np.minimum(np.minimum(i,j),np.minimum(N-1-i,N-1-j))*C;t=np.clip((e-8)/96,0,1);t=t*t*(3-2*t);h=base(x,z)*(1-t)+h*t;rows.append(h);print(k,'heights',np.round([h.min(),np.median(h),h.max()],1));continue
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
