import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
import sys;sys.path.insert(0,'tools')
from peek import L
from PIL import Image,ImageDraw
lon0,lat0,lon1,lat1=126.9640,37.5685,126.9985,37.5875
S=46000;W=int((lon1-lon0)*S);Hh=int((lat1-lat0)*S*1.257)
im=Image.new('RGB',(W,Hh),'white');d=ImageDraw.Draw(im)
f=lambda p:((p[0]-lon0)*S,(lat1-p[1])*S*1.257)
def ln(g,c,w=1):
    if g.geom_type.startswith('Multi') or g.geom_type=='GeometryCollection':
        for q in g.geoms: ln(q,c,w)
    elif g.geom_type=='LineString': d.line([f(p) for p in g.coords],fill=c,width=w)
    elif g.geom_type=='Polygon': d.line([f(p) for p in g.exterior.coords],fill=c,width=w)
for r in L('segment'):
    if r['class'] in('primary','secondary','tertiary','residential','living_street'): ln(r['g'],(225,225,225) if r['class']!='residential' else (240,235,225))
for r in L('building'):
    if r['g'].area*88300*111000<1500: ln(r['g'],(190,170,150))
for r in L('water'):
    ln(r['g'],(60,120,255),2)
for r in L('infrastructure'):
    if r['class']=='city_wall': ln(r['g'],(255,0,0),3)
    elif r['class']=='wall': ln(r['g'],(200,0,200),2)
for i in range(10):
    lo=126.965+i*.004; d.line([f((lo,lat0)),f((lo,lat1))],fill=(170,220,170)); d.text(f((lo,lat1)),f'{lo:.3f}',fill=(0,120,0))
for i in range(8):
    la=37.570+i*.0025; d.line([f((lon0,la)),f((lon1,la))],fill=(170,220,170)); d.text(f((lon0,la)),f'{la:.4f}',fill=(0,120,0))
im.save(WORK+'/d1.png');print(im.size)
