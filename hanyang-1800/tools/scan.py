import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# photo-scanned materials (Poly Haven, ambientCG; CC0) + regenerated Korean layers -> jongno/tex/{albedo,normal}{,_1k}.jpg, 8x4 sheets
import sys,os,io,zipfile,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tex;S=1024;tex.S=S;tex.Y,tex.X=np.mgrid[0:S,0:S]/S;import inspect
from scipy import ndimage as ndi
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
R=ROOT+'/';OLD=np.asarray(Image.open(R+'raw/albedo_v1.jpg').convert('RGB'),float)/255;old=lambda i:OLD[(i//8)*512:(i//8+1)*512,(i%8)*512:(i%8+1)*512]
li=lambda a:a**2.2;sr=lambda a:np.clip(a,0,1)**(1/2.2)
def ph(n):
    g=lambda m:np.asarray(Image.open(R+'raw/ph/%s_%s_1k.jpg'%(n,m)).convert('RGB').resize((S,S),Image.LANCZOS),float)/255
    a,b=g('diff'),g('nor_gl');o=g('ao')[...,0] if os.path.exists(R+'raw/ph/%s_ao_1k.jpg'%n) else np.ones((S,S));return a,b,o
def acg(n):
    z=zipfile.ZipFile(R+'raw/acg/%s.zip'%n);g=lambda k:np.asarray(Image.open(io.BytesIO(z.read('%s_1K-JPG_%s.jpg'%(n,k)))).convert('RGB').resize((S,S),Image.LANCZOS),float)/255
    return g('Color'),g('NormalGL'),(g('AmbientOcclusion')[...,0] if '%s_1K-JPG_AmbientOcclusion.jpg'%n in z.namelist() else np.ones((S,S)))
def match(a,mean,sat=.6,con=1.0,flat=.0):
    """scan recoloured to a target mean (sRGB 0-255), keeping its own light and dark and part of its hue"""
    l=li(a)
    if flat:lo=np.dstack([ndi.gaussian_filter(l[...,k],S*.10,mode='wrap') for k in range(3)]);l=l*(1-flat+flat*l.mean((0,1))/np.maximum(lo,1e-4))
    m=l.mean((0,1));t=li(np.array(mean)/255.);Y_=l@[.3,.59,.11];g=(Y_/Y_.mean())[...,None]*t;h=l/m*t;o=g*(1-sat)+h*sat;o=t*np.maximum(o/t,1e-3)**con;return sr(o*(t.mean()/o.mean()))
def nor(b,k=1.):
    x=(b[...,0]*2-1)*k;y=-(b[...,1]*2-1)*k;return x,y  # +y = down the image
def pack(a,x,y,o):l=np.sqrt(x*x+y*y+1);return np.clip(a,0,1),np.dstack([x/l*.5+.5,y/l*.5+.5,np.clip(o,0,1)])
def scan(s,mean,sat=.6,con=1.,k=1.,flat=.35,rot=0,aok=1.):
    a,b,o=s
    x,y=nor(b,k)
    if rot:a=np.rot90(a);o=np.rot90(o);x,y=np.rot90(y),-np.rot90(x)
    return pack(match(a,mean,sat,con,flat),x,y,1-(1-o)*aok)
def half(i): # layers drawn in 512 px units, enlarged
    tex.S=512;tex.Y,tex.X=np.mgrid[0:512,0:512]/512
    try:a,n=tex.F[i]()
    finally:tex.S=S;tex.Y,tex.X=np.mgrid[0:S,0:S]/S
    z=lambda v:np.dstack([ndi.zoom(v[...,k],2,order=3,mode='grid-wrap',grid_mode=True) for k in range(3)]);return np.clip(z(a),0,1),np.clip(z(n),0,1)
def grain(i,s,amt=.6,nk=.8): # drawn layer at 1K with the fine grain of a scan
    a,n=half(i) if i in(16,17,18) else tex.F[i]();g,b,o=s;Y_=li(g)@[.3,.59,.11];Y_=Y_/ndi.gaussian_filter(Y_,40,mode='wrap');a=sr(li(a)*np.clip(Y_,.3,2.2)[...,None]**amt);x,y=nor(b,nk);return pack(a,x+(n[...,0]*2-1),y+(n[...,1]*2-1),n[...,2]*(1-(1-o)*.5))
def thatch():
    a,b,o=acg('ThatchedRoof001A');A,N=tex.F[7]();band=ndi.gaussian_filter(li(A)@[.3,.59,.11],(6,14),mode='wrap');band=band/ndi.gaussian_filter(band,(150,150),mode='wrap');c=match(a,(172,146,102),.55,1.25,.2);x,y=nor(b,1.3);return pack(sr(li(c)*np.clip(band,.35,1.4)[...,None]**.9),x+(N[...,0]*2-1)*.5,y+(N[...,1]*2-1)*1.2,o*N[...,2])
def field():
    a,b,o=ph('farm_soil');A,N=tex.F[5]();c=match(a,(112,88,60),.5,1.,.3);g=np.clip((A[...,1]-A[...,0])*6+.25,0,1)[...,None];x,y=nor(b,1.);return pack(c*(1-g*.75)+A*.86*g*.75,x+(N[...,0]*2-1)*.6,y+(N[...,1]*2-1)*.8,o*N[...,2])
def mat():
    a,b,o=ph('tatami_mat');q=slice(540,980);a,b,o=[np.asarray(Image.fromarray((np.clip(v[q]if v.ndim==3 else np.dstack([v[q]]*3),0,1)*255).astype('u1')).resize((S,440)),float)/255 for v in(a,b,o)]
    t=lambda v:np.concatenate([v,v[::-1][:0],v,v])[:S];w=80;v=[];
    for u in(a,b,o):
        r=np.linspace(0,1,w)[:,None,None];h=u.shape[0]-w;c=u[:h].copy();c[:w]=u[h:h+w]*(1-r)+u[:w]*r;c=np.asarray(Image.fromarray((np.clip(c,0,1)*255).astype('u1')).resize((S,S//2)),float)/255;v.append(np.concatenate([c,c]))
    A,N=tex.F[26]();c=match(v[0],(190,164,112),.5,1.4,.3);x,y=nor(v[1],1.5);return pack(c*(.72+.28*A/A.mean((0,1))),x+(N[...,0]*2-1)*.5,y+(N[...,1]*2-1)*.5,v[2][...,0]*N[...,2])
def plaster():
    a,b,o=ph('white_plaster_02');A,N=tex.F[10]();c=match(a,(226,220,206),.5,.9,.45);x,y=nor(b,1.3);return pack(c*np.clip(A/A.mean((0,1)),.6,1.05)**.6,x,y,o)
def macro(): # large-scale variation: three independent noises, 0-1, stored linear-ish (decoded as sRGB in the shader)
    f=lambda a,b,hi:np.clip(.5+.21*tex.fn(a,b,1,hi),0,1);a=np.dstack([sr(f(201,1.45,60)),sr(f(202,1.9,24)),sr(f(203,1.05,300))]);return a,np.dstack([np.full((S,S),.5)]*2+[np.ones((S,S))])
M={29:macro,0:lambda:scan(ph('dirt_floor'),(150,130,106),.45,1.25,1.4,.3),1:lambda:scan(ph('leafy_grass'),(104,108,62),.75,1.15,1.2),2:lambda:scan(ph('brown_mud_leaves_01'),(94,82,58),.6,1.1,1.1),3:lambda:scan(ph('rock_boulder_dry'),(160,156,148),.5,1.1,1.2,.2),4:lambda:scan(ph('coast_sand_01'),(190,174,142),.5,1.,1.),5:field,
 6:lambda:grain(6,ph('plaster_grey_04'),1.1,.8),7:thatch,8:lambda:scan(ph('rough_wood'),(92,68,48),.5,1.15,1.2,.5),9:lambda:scan(ph('weathered_brown_planks'),(146,112,76),.45,1.,1.2,.5),10:plaster,11:lambda:scan(ph('raked_dirt'),(162,128,90),.8,1.35,1.4,.4),
 12:lambda:scan(ph('medieval_blocks_03'),(180,175,165),.35,1.15,1.1,.4),13:lambda:scan(ph('stone_wall'),(136,122,102),.75,1.1,1.1,.3),14:lambda:scan(ph('japanese_stone_wall'),(172,164,148),.55,1.1,1.1,.35),15:lambda:scan(ph('medieval_blocks_02'),(140,132,116),.38,1.05,1.1,.35),
 16:lambda:grain(16,ph('oak_wood_planks'),.5,.4),17:lambda:grain(17,ph('oak_wood_planks'),.5,.4),18:lambda:grain(18,ph('rough_wood'),.35,.4),19:lambda:grain(19,ph('rough_wood'),.45,.6),20:lambda:grain(20,ph('rough_wood'),.45,.6),21:lambda:grain(21,acg('Paper001'),1.,.8),22:lambda:grain(22,acg('Paper001'),1.4,1.2),
 23:lambda:grain(23,ph('rock_boulder_dry'),.7,.8),24:lambda:grain(24,ph('plaster_grey_04'),.8,.8),25:lambda:scan(ph('rough_linen'),(222,222,218),.05,1.3,1.6,.6),26:mat,27:lambda:pack(*(lambda a,n:(np.clip(a.mean()+(a-a.mean())*.35,0,1),(n[...,0]-.5)*.35,(n[...,1]-.5)*.35,np.ones((S,S))))(*tex.F[27]())),28:lambda:scan(ph('pine_bark'),(120,92,70),.7,1.1,1.2),31:lambda:grain(31,ph('rough_wood'),.5,.9)}
def run(i):
    if i in M:return M[i]()
    return tex.F[i]()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:Q=list(ex.map(run,range(32)))
    A=np.zeros((S*4,S*8,3),'f4');B=np.zeros_like(A)
    for i,(a,b) in enumerate(Q):y,x=divmod(i,8);A[y*S:(y+1)*S,x*S:(x+1)*S]=a;B[y*S:(y+1)*S,x*S:(x+1)*S]=b
    u=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('u1'));a,b=u(A),u(B)
    a.save(R+'jongno/tex/albedo_1k.jpg',quality=84);b.save(R+'jongno/tex/normal_1k.jpg',quality=80,subsampling=0);h=(S*4,S*2);a.resize(h,Image.BOX).save(R+'jongno/tex/albedo.jpg',quality=86);b.resize(h,Image.BOX).save(R+'jongno/tex/normal.jpg',quality=80,subsampling=0)
    a.resize((2048,1024),Image.LANCZOS).save(WORK+'/m.png');print([os.path.getsize(R+'jongno/tex/'+f) for f in('albedo_1k.jpg','normal_1k.jpg','albedo.jpg','normal.jpg')])
