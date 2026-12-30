# textures for the people: 6 head skins, 2 body skins, misc (eyes, brows, lashes, hair, beard)
import numpy as np,os
from PIL import Image,ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=R+'/raw/mh/'
from scipy import ndimage as ndi
rg=np.random.default_rng(4)
import sys;sys.path.insert(0,R+'/tools')
import mh
_u=[];
for f,uf in zip(mh.FV,mh.FU):
    if (f<13380).all() and (mh.W21[f,3]>.45).all() and mh.BASE[f,2].mean()>0:_u.append(mh.UV[uf].mean(0))
_u=np.array(_u);TONE=np.array([.80,.605,.470])
def tone(im): # all scans share one neck colour, so any head fits any body
    a=np.asarray(im.convert('RGB')).astype(float)/255;h,w=a.shape[:2];p=a[((1-_u[:,1])*h).astype(int)%h,(_u[:,0]*w).astype(int)%w].mean(0);a=a*(TONE/p);return Image.fromarray((np.clip(a,0,1)**1.0*255).astype(np.uint8))
def head(f,o,k=1.0):
    im=tone(Image.open(S+f));w=im.width;c=im.crop((int(.63*w),int(.18*w),w,int(.86*w))).resize((1024,1024),Image.LANCZOS)
    a=np.asarray(c).astype(float)/255
    return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
os.makedirs(R+'/jongno/tex/p',exist_ok=True)
def bare(n):return 'skin_%s_bare.jpg'%n if os.path.exists(S+'skin_%s_bare.jpg'%n) else 'skin_%s.jpg'%n
L=[]
for k,n in(('ym','young_asian_male'),('mm','middleage_asian_male'),('om','old_asian_male'),('yf','young_asian_female'),('mf','middleage_asian_female'),('of','old_asian_female')):head('skin_%s.jpg'%n,k).save(R+'/jongno/tex/p/%s.jpg'%k,quality=90)
for k,n in(('bm','middleage_asian_male'),('bf','young_asian_female')):tone(Image.open(S+'skin_%s.jpg'%n)).resize((1024,1024),Image.LANCZOS).save(R+'/jongno/tex/p/%s.jpg'%k,quality=88)
# misc
M=np.zeros((1024,1024,4));
def put(im,x,y,w,h):M[y:y+h,x:x+w]=np.asarray(im.convert('RGBA').resize((w,h),Image.LANCZOS)).astype(float)/255
e=Image.open(S+'eyes_blackbrown.png').convert('RGBA');put(e,0,0,256,256);M[:256,:256,3]=1
for i,b in enumerate((6,1)):
    im=Image.open(S+'eyebrows_eyebrow%03d.png'%b);put(im,256,128*i,256,128);a=M[128*i:128*i+128,256:512];a[...,:3]=(.62,.56,.52);a[...,3]=np.clip(a[...,3]*.95,0,1)
put(Image.open(S+'eyelashes_eyelashes01.png'),512,0,256,256);M[:256,512:768,:3]=.07;M[:256,512:768,3]*=.55;ey=M[:256,:256,:3];dk=np.clip(1-ey.mean(2)/.35,0,1)[...,None];ey[:]=np.where(dk>0,ey+dk*np.array([.085,.055,.035]),ey*.93)
def strands(w,h,nn,seed,wav=6):
    r=np.random.default_rng(seed);x=np.arange(w);o=np.zeros((h,w))
    for sc,am in((1.2,.5),(3,.35),(9,.3),(30,.25)):
        n=ndi.gaussian_filter1d(r.normal(size=w*2),sc,mode='wrap');n/=n.std();yy=np.arange(h)[:,None];sh=(np.sin(yy/h*3.1+sc)*wav+x[None])%w;i=sh.astype(int);f=sh-i;o+=am*(n[i]*(1-f)+n[(i+1)%w]*f)
    return o/o.std()
h=strands(1024,512,1,3);g=np.clip(.58+h*.16,.12,1);al=np.ones((512,1024))
# the hairline end (v=1 = top rows) breaks up into single hairs
rs=ndi.gaussian_filter1d(rg.normal(size=1024),1.1,mode='wrap');rs/=rs.std();l=np.clip(13+rs*7,2,40);yy=np.arange(512)[:,None];al=np.clip((yy-l[None])/7,0,1)
M[256:768,:,:3]=g[...,None]*np.array([1.0,.90,.84]);M[256:768,:,3]=al
def tuft(w,h,n,seed,sp=.3,thick=1.0):
    r=np.random.default_rng(seed);a=np.zeros((h*2,w*2));c=np.zeros((h*2,w*2))
    from PIL import ImageDraw
    im=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(im);ic=Image.new('L',(w*2,h*2),60);dc=ImageDraw.Draw(ic)
    for _ in range(n):
        x0=r.uniform(.01,.99)*w*2;L=r.uniform(.45,1.0)*h*2;dx=r.normal()*sp*w*.1;p=[(x0+dx*t*t+r.normal()*.4+np.sin(t*3+x0)*3,t*L) for t in np.linspace(0,1,14)];g=int(r.uniform(30,110))
        for i in range(13):
            wd=max(1,int(round(3.2*thick*(1-i/14))));d.line([p[i],p[i+1]],fill=255,width=wd);dc.line([p[i],p[i+1]],fill=g,width=wd+1)
    return np.asarray(im.resize((w,h),Image.LANCZOS))/255.,np.asarray(ic.resize((w,h),Image.LANCZOS))/255.
for (x,y,w,hh,n,s) in((0,768,512,256,230,1),(512,768,256,256,150,2),(768,768,256,256,60,3)):
    a,c=tuft(w,hh,n,s);M[y:y+hh,x:x+w,:3]=np.clip(c*1.9+.22,0,1)[...,None]*np.array([1,.92,.87]);M[y:y+hh,x:x+w,3]=np.clip(a*1.3,0,1)
Image.fromarray((np.clip(M,0,1)*255).astype(np.uint8)).save(R+'/jongno/tex/p/misc.png')
