import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# foliage atlas (4x4 cells of 512) from ez-tree leaf scans (MIT) + painted plants; bark strip
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
from scipy import ndimage as ndi
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/raw/ez/';C=512;K=2
rg=np.random.default_rng(11)
L=lambda n:Image.open(A+'leaves/%s_color.png'%n).convert('RGBA')
def crop(im):b=im.getchannel('A').point(lambda v:255*(v>40)).getbbox();return im.crop(b)
def tone(im,m,sat=1.0,g=1.0):
    a=np.asarray(im).astype(float)/255;l=a[...,:3].mean(2,keepdims=True);c=l+(a[...,:3]-l)*sat;c=np.clip(c*np.array(m),0,1)**g;return Image.fromarray((np.concatenate([c,a[...,3:]],2)*255).astype(np.uint8))
ash=tone(crop(L('ash')),(.92,.92,.84),.66);oak=tone(crop(L('oak')),(.80,.84,.74),.66);pine=tone(crop(L('pine')),(.92,.90,.62),.62);asp0=crop(L('aspen'))
a=np.asarray(asp0).astype(float)/255;l=a[...,:3]@[.45,.5,.05];stem=(a[...,0]-a[...,2]<.25)[...,None];g=np.stack([l*.60,l*.80,l*.36],-1);g=np.where(stem,a[...,:3]*.7,g);asp=Image.fromarray((np.clip(np.concatenate([g,a[...,3:]],2),0,1)*255).astype(np.uint8))
def paste(cv,im,x,y,h,ang,ax=.5,ay=1.0,br=1.0):
    """put sprite of height h with its base point at x,y"""
    s=h/im.height;w=max(2,int(im.width*s));im=im.resize((w,max(2,int(h))),Image.LANCZOS)
    if br!=1:im=tone(im,(br,)*3)
    D=int(2*math.hypot(w,h))+4;t=Image.new('RGBA',(D,D));t.paste(im,(int(D/2-ax*w),int(D/2-ay*h)));t=t.rotate(ang,Image.BICUBIC);cv.alpha_composite(t,(max(0,int(x-D/2)),max(0,int(y-D/2)))) if x-D/2>=0 and y-D/2>=0 else cv.alpha_composite(t.crop((max(0,int(D/2-x)),max(0,int(D/2-y)),D,D)),(max(0,int(x-D/2)),max(0,int(y-D/2))))
new=lambda:Image.new('RGBA',(C*K,C*K));S=C*K
def spray(im,n,h,spread,twig=(70,55,40,255),y0=.98):
    cv=new();d=ImageDraw.Draw(cv);items=[]
    for i in range(n):
        f=i/(n-1);yy=S*(y0-f*.55);sd=1 if i%2 else -1;ang=sd*spread*(1-f*.6)+rg.normal()*7;items.append((yy,ang,h*(1-.18*abs(f-.4)),.62+.38*f+rg.normal()*.05))
    d.line([(S/2,S*y0),(S/2,S*(y0-.55))],fill=twig,width=7)
    for yy,ang,hh,b in items:paste(cv,im,S/2,yy,S*hh,ang,br=float(np.clip(b+.1,.6,1.05)))
    return cv
def lf(cx): # cut one heart-shaped leaf out of the aspen spray
    return None
# single leaves: largest connected blobs of the aspen scan
lab,nl=ndi.label((np.asarray(asp)[...,3]>128)&(~stem[...,0]));sz=ndi.sum(np.ones_like(lab),lab,np.arange(1,nl+1));order=np.argsort(-sz);bb=ndi.find_objects(lab);LV=[]
for o in order:
    s=bb[o];h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
    if .6<w/h<1.7 and h>30:
        t=np.asarray(asp)[s].copy();t[...,3]=t[...,3]*(lab[s]==o+1);LV.append(Image.fromarray(t))
    if len(LV)>=6:break
print('leaves',len(LV),[q.size for q in LV])
def willow():
    cv=new();d=ImageDraw.Draw(cv)
    for k in range(9):
        x0=S*(.10+.1*k)+rg.normal()*14;ph=rg.random()*6;L_=S*rg.uniform(.72,.99);P=[(x0+math.sin(t*3+ph)*16+rg.normal()*1,t*L_) for t in np.linspace(0,1,60)];d.line(P,fill=(110,112,58,255),width=3)
        for i in range(2,59):
            for sd in(-1,1):
                if rg.random()<.12:continue
                x,y=P[i];a_=rg.uniform(.25,.6)*sd;ln=rg.uniform(46,74)*(1-.35*(i/59)**3);ex,ey=x+math.sin(a_)*ln,y+math.cos(a_)*ln;mx,my=(x+ex)/2+sd*5,(y+ey)/2;nx,ny=(ey-y)/ln*4.6,-(ex-x)/ln*4.6;c=int(rg.uniform(78,150));d.polygon([(x,y),(mx+nx,my+ny),(ex,ey),(mx-nx,my-ny)],fill=(int(c*.80),c,int(c*.42),255));d.line([(x,y),(ex,ey)],fill=(int(c*.95),int(c*1.12),int(c*.6),255),width=1)
    return cv
def grass(n,h0,h1,lean,cols,seed=0,w=9):
    r=np.random.default_rng(seed);cv=new();d=ImageDraw.Draw(cv);B=[]
    for i in range(n):
        x=float(np.clip(r.normal()*.12,-.3,.3));B.append((r.uniform(.25,1),x*S,float(np.clip(r.normal()*lean,-.44-x,.44-x)),r.uniform(h0,h1)))
    for q,x,le,h in sorted(B,key=lambda b:b[0]):
        x0=S/2+x;y0=S;P=[];m=14;H=h*S
        for t in np.linspace(0,1,m):P.append((x0+le*S*t**1.9,y0-H*(t-.18*abs(le)*t**3)))
        c0=np.array(cols[int(r.integers(len(cols)))])*(.45+.6*q)
        for i in range(m-1):
            ww=w*K*.5*(1-(i/(m-1))**1.6)+1;c=c0*(.55+.55*i/m);d.line([P[i],P[i+1]],fill=tuple(int(v) for v in np.clip(c,0,255))+(255,),width=max(1,int(ww)))
    return cv
GR=[(104,112,58),(86,100,48),(122,122,70),(142,130,84),(74,92,42)]
def leafy(n,ys,size,sp,lv=None,br=(.7,1.1)):
    cv=new();it=[(rg.random(),rg.normal()*sp*S,rg.uniform(*ys)*S,rg.uniform(-100,100)) for _ in range(n)]
    for q,x,y,a in sorted(it):paste(cv,(lv or LV)[int(rg.integers(len(lv or LV)))],S/2+x,y,size*S*rg.uniform(.7,1.2),a,ay=.5,br=br[0]+(br[1]-br[0])*q)
    return cv
def flower(cv,x,y,r,col,eye,n=5):
    d=ImageDraw.Draw(cv)
    for i in range(n):
        a=i/n*6.283+rg.random()*.3;px,py=x+math.cos(a)*r*.55,y+math.sin(a)*r*.5
        for k in range(5):f=1-k*.17;c=tuple(int(np.clip(v*(1.0-.07*k),0,255)) for v in col);d.ellipse([px-r*.58*f,py-r*.52*f,px+r*.58*f,py+r*.52*f],fill=c+(255,))
    d.ellipse([x-r*.2,y-r*.2,x+r*.2,y+r*.2],fill=eye+(255,))
def hollyhock():
    cv=new();d=ImageDraw.Draw(cv)
    for x0,h in((.36,.93),(.62,.80)):
        d.line([(S*x0,S),(S*(x0+.02),S*(1-h))],fill=(96,120,60,255),width=12)
        for i in range(9):f=i/8;paste(cv,LV[i%len(LV)],S*(x0+.01*f),S*(1-h*.55*f)-S*.02,S*.17*(1-.5*f),(-70 if i%2 else 70)+rg.normal()*12,ay=1,br=.75+.3*rg.random())
        for i in range(9):f=i/8;yy=1-h*(.40+.55*f);r=S*.056*(1-.62*f);flower(cv,S*(x0+.015*f)+(18 if i%2 else -18)*(1-f),S*yy,r,[(206,70,108),(226,150,170),(176,38,66)][int(x0>.5)],(238,222,150))
    return cv
def lotus():
    cv=new();d=ImageDraw.Draw(cv);r=S*.47
    for k in range(60):
        f=1-k/60;c=(int(78+34*(1-f)+4*math.sin(k*.7)),int(118+34*(1-f)),int(66+22*(1-f)));P=[]
        for a in np.linspace(0,6.283,90):q=r*f*(1+.035*math.sin(a*7)+.02*math.sin(a*13+1));P.append((S/2+math.cos(a)*q,S/2+math.sin(a)*q))
        d.polygon(P,fill=c+(255,))
    for i in range(20):a=i/20*6.283;d.line([(S/2,S/2),(S/2+math.cos(a)*r*.93,S/2+math.sin(a)*r*.93)],fill=(140,166,104,255),width=5)
    d.ellipse([S/2-16,S/2-16,S/2+16,S/2+16],fill=(178,190,130,255));return cv
def lflower():
    cv=new();d=ImageDraw.Draw(cv);d.line([(S/2,S),(S/2,S*.5)],fill=(104,130,70,255),width=14)
    for k,(n,l,w,b) in enumerate(((9,.42,.10,.86),(7,.40,.10,.94),(5,.36,.10,1.0))):
        for i in range(n):
            a=(i/(n-1)-.5)*(2.5-k*.6);bx,by=S/2,S*.52;tx,ty=bx+math.sin(a)*l*S,by-math.cos(a)*l*S;nx,ny=math.cos(a)*w*S,math.sin(a)*w*S
            for q in np.linspace(1,.1,12):c=(int(250*b),int((150+70*(1-q))*b),int((178+50*(1-q))*b));mx,my=bx+(tx-bx)*.55,by+(ty-by)*.55;d.polygon([(bx,by),(mx-nx*q,my-ny*q),(bx+(tx-bx)*(.6+.4*q),by+(ty-by)*(.6+.4*q)),(mx+nx*q,my+ny*q)],fill=c+(255,))
    return cv
def veg(k):
    cv=new()
    if k==0:
        for i in range(15):a=(i/14-.5)*165+rg.normal()*6;t=LV[i%len(LV)].resize((150,330));paste(cv,t,S/2,S*.97,S*rg.uniform(.42,.66),a,br=.75+.45*rg.random())
        return tone(cv,(.74,.78,.62))
    d=ImageDraw.Draw(cv)
    for i in range(5):a=(i/4-.5)*1.3;d.line([(S/2,S),(S/2+math.sin(a)*S*.4,S-math.cos(a)*S*.75)],fill=(96,112,58,255),width=9)
    for i in range(70):a=rg.normal()*.42;f=rg.uniform(.2,1);paste(cv,LV[i%len(LV)].resize((90,190)),S/2+math.sin(a)*S*.42*f,S-math.cos(a)*S*.78*f,S*.14,rg.uniform(-150,150),br=.65+.5*rg.random())
    for i in range(12):x,y=S/2+rg.normal()*S*.16,S*rg.uniform(.35,.75);d.line([(x,y),(x+3,y+70)],fill=((176,40,28,255) if i%3 else (92,130,50,255)),width=15)
    return cv
def flat(im): # fill transparent texels with the mean leaf colour so mip maps do not grow dark edges
    a=np.asarray(im.resize((C,C),Image.LANCZOS)).astype(float);al=a[...,3:]/255;m=(a[...,:3]*al).sum((0,1))/max(al.sum(),1);w=al.copy();c=a[...,:3]*al
    out=a[...,:3].copy();s=np.zeros_like(c);n=np.zeros_like(al)
    for sg in(1,3,8,24):s=ndi.gaussian_filter(c,(sg,sg,0));n=ndi.gaussian_filter(al,(sg,sg,0));out=np.where((al<.5)&(n>.02)&(sg==1),s/np.maximum(n,1e-6),out) if sg==1 else np.where((al<.5)&(n>.02)&(np.abs(out-a[...,:3]).sum(2,keepdims=True)<1e-9),s/np.maximum(n,1e-6),out)
    out=np.where((al<.02)&(np.abs(out-a[...,:3]).sum(2,keepdims=True)<1e-9),m,out);return np.concatenate([out,a[...,3:]],2)
CE=[spray(ash,5,.56,44),spray(oak,4,.58,46),spray(asp,5,.56,48),spray(pine,5,.54,52),willow(),grass(60,.35,.95,.22,GR,1),grass(34,.55,.98,.13,[(112,132,62),(150,150,86),(96,120,56)],2,13),hollyhock(),
    leafy(75,(.12,.9),.20,.24),lotus(),lflower(),veg(0),veg(1),spray(tone(ash,(.92,.95,.9)),9,.40,62),grass(120,.35,.95,.16,GR,5,8),None]
gv=leafy(60,(.10,.92),.23,.25,br=(.72,1.12))
for i in range(5):flower(gv,S*rg.uniform(.2,.8),S*rg.uniform(.2,.8),S*.055,(244,242,228),(222,214,150))
CE[15]=gv
if __name__=='__main__':
    out=np.zeros((2048,2048,4))
    for i,c in enumerate(CE):out[(i//4)*C:(i//4+1)*C,(i%4)*C:(i%4+1)*C]=flat(c)
    im=Image.fromarray(np.clip(out,0,255).astype(np.uint8));im.save(R+'/jongno/tex/leaf.webp',quality=88,method=6,exact=True)
    P=Image.new('RGB',(2048,2048),(150,170,200));P.paste(im,(0,0),im);P.resize((1200,1200)).save(WORK+'/m.png')
    B=Image.new('RGB',(512*4,1024));
    for i,(n,m) in enumerate((('pine',(1.02,.95,.88)),('oak',(.92,.86,.82)),('willow',(1,1,1)),('birch',(.9,.88,.8)))):
        c=Image.open(A+'bark/%s_color_1k.jpg'%n).convert('RGB').resize((512,512),Image.LANCZOS);c=ImageEnhance.Color(c).enhance(.62);c=Image.fromarray(np.clip(np.asarray(c)*np.array(m),0,255).astype(np.uint8));B.paste(c,(i*512,0));B.paste(Image.open(A+'bark/%s_normal_1k.jpg'%n).convert('RGB').resize((512,512),Image.LANCZOS),(i*512,512))
    B.save(R+'/jongno/tex/bark.jpg',quality=88);print(os.path.getsize(R+'/jongno/tex/leaf.webp'),os.path.getsize(R+'/jongno/tex/bark.jpg'))
