import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# palace ornament: second half of tex/h_art.jpg (v 1..2) + blend/art2.json
import sys,json,math,glob,os;sys.path[:0]=[ROOT+'/blend',ROOT+'/tools']
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
W,H=2048,1036;AT=Image.new('RGB',(W,H),(120,110,95));K={};X4=4
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
G,GD,R,O,Y,Wh,B,BL,K_=map(hx,('#2f6e5a','#1f5145','#9c3524','#c8663a','#d8b25a','#ece4d0','#3c5f8c','#8fb0c0','#1c1a18'));GOLD=hx('#d9ac4e');GOLD2=hx('#a8762c')
def put(n,x,y,im):
    AT.paste(im.convert('RGB'),(x,y));w,h=im.size;K[n]=[(x+1.5)/W,1+(y+1.5)/H,(x+w-1.5)/W,1+(y+h-1.5)/H]
def big(w,h,c):im=Image.new('RGB',(w*X4,h*X4),c);return im,ImageDraw.Draw(im)
def small(im):return im.resize((im.width//X4,im.height//X4),Image.LANCZOS)
FT={}
def font(c,sz):
    if not FT:
        for pk,wt in(('yuji-boku','400'),('lxgw-wenkai-tc','700')):
            for f in glob.glob(WORK+f'/npm/node_modules/@fontsource/{pk}/files/*-{wt}-normal.woff'):
                o=WORK+f'/ttf/{os.path.basename(f)[:-5]}.ttf';t=TTFont(f)
                if not os.path.exists(o):t.flavor=None;t.save(o)
                for q in t.getBestCmap():FT.setdefault(q,o)
    return ImageFont.truetype(FT[ord(c)],sz)
def glyph(im,c,cx,cy,sz,fill,sy=1.):
    t=Image.new('L',(int(sz*1.6),)*2);ImageDraw.Draw(t).text((sz*.8,sz*.8),c,font=font(c,int(sz)),fill=255,anchor='mm',stroke_width=max(1,int(sz*.012)));b=t.getbbox();g=t.crop(b);k=min(sz/g.width,sz/g.height,1.25);g=g.resize((max(1,int(g.width*k)),max(1,int(g.height*k*sy))),Image.LANCZOS);im.paste(Image.new('RGB',g.size,fill),(int(cx-g.width/2),int(cy-g.height/2)),g)
rng=np.random.default_rng(4)
def stone(w,h,c=(178,170,156)):n=cv2.GaussianBlur(rng.standard_normal((h,w)).astype('f4'),(0,0),1.1);n/=n.std();m=cv2.GaussianBlur(rng.standard_normal((h,w)).astype('f4'),(0,0),14);m/=m.std();return Image.fromarray(np.clip(np.array(c)*(1+.055*n+.05*m)[...,None],0,255).astype('u1'))
# rank stones: cut characters
RANK=['正一品','從一品','正二品','從二品','正三品','從三品','正四品','正五品','正六品','正七品','正八品','正九品']
for i,t in enumerate(RANK):
    w,h=84,300;im=stone(w*2,h*2);m=Image.new('RGB',im.size,(0,0,0))
    for j,c in enumerate(t):glyph(m,c,w,h*2*(.18+.30*j),118,(255,255,255))
    a=np.asarray(m,'f4')[...,0]/255;a=cv2.GaussianBlur(a,(0,0),1.2);gx=np.roll(a,-3,0)-np.roll(a,3,0);x=np.asarray(im,'f4')*(1-.58*a)[...,None]*(1+.45*gx)[...,None];put('r%d'%i,i*86,0,Image.fromarray(np.clip(x,0,255).astype('u1')).resize((w,h),Image.LANCZOS))
def pt(pts,cx,cy,s,f=1,rot=0):
    c,q=math.cos(rot),math.sin(rot);return[(cx+(x*f*c-y*q)*s,cy+(x*f*q+y*c)*s) for x,y in pts]
def curve(p,n=16): # Catmull-Rom through points
    p=np.array(p,float);p=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]];o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):a,b,c,d=p[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-2]])
def ribbon(d,pts,w,fill,cx,cy,s,f=1,rot=0):
    c=curve(pts);t=np.gradient(c,axis=0);n=np.c_[-t[:,1],t[:,0]];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;ww=np.interp(np.linspace(0,1,len(c)),np.linspace(0,1,len(w)),w)[:,None];d.polygon(pt(np.r_[c+n*ww,(c-n*ww)[::-1]].tolist(),cx,cy,s,f,rot),fill=fill)
def cloud(d,cx,cy,s,c1,c2,f=1):
    for k,c in((1.12,c2),(1.,c1)):
        for x,y,r in((-.5,.05,.22),(-.2,-.12,.30),(.15,-.05,.26),(.45,.08,.20)):d.ellipse([cx+f*x*s-r*s*k,cy+y*s-r*s*k,cx+f*x*s+r*s*k,cy+y*s+r*s*k],fill=c)
    ribbon(d,[(.45,.18),(.9,.22),(1.25,.05)],[.07,.05,.01],c1,cx,cy,s,f)
    for x,y,r in((-.2,-.12,.16),(.15,-.05,.13)):d.arc([cx+f*x*s-r*s,cy+y*s-r*s,cx+f*x*s+r*s,cy+y*s+r*s],0,300,fill=c2,width=max(1,int(s*.045)))
def crane(d,cx,cy,s,f=1,rot=0):
    wh=(240,236,226);sh=(196,196,190);bk=(28,28,34)
    for side in(1,-1): # wings up, long black flight feathers
        for i in range(9):
            a=math.radians(-62-14*i if side>0 else -118+13*i-20);L=.92-.03*abs(i-3);b=(.02*side+.05,-.05);e=(b[0]+math.cos(a)*L*(1 if side>0 else .85),b[1]+math.sin(a)*L*.9)
            if side<0 and i>6:continue
            m=(b[0]+(e[0]-b[0])*.6,b[1]+(e[1]-b[1])*.6);ribbon(d,[b,m,e],[.05,.055,.012],wh if i>1 else sh,cx,cy,s,f,rot);ribbon(d,[m,((m[0]+e[0])/2,(m[1]+e[1])/2-.005),e],[.052,.045,.012],bk,cx,cy,s,f,rot)
    ribbon(d,[(-.52,.16),(-.25,.08),(.1,.02),(.32,-.06)],[.03,.14,.16,.07],wh,cx,cy,s,f,rot)
    for k in range(4):ribbon(d,[(-.42,.10+.03*k),(-.66,.16+.05*k),(-.80,.26+.06*k)],[.03,.035,.006],bk,cx,cy,s,f,rot)
    ribbon(d,[(.24,-.03),(.46,-.10),(.52,-.30),(.66,-.42)],[.09,.055,.042,.05],wh,cx,cy,s,f,rot);ribbon(d,[(.40,-.05),(.50,-.16),(.52,-.30)],[.02,.03,.02],bk,cx,cy,s,f,rot)
    ribbon(d,[(.66,-.42),(.80,-.44),(.98,-.42)],[.04,.022,.004],(200,170,90),cx,cy,s,f,rot);ribbon(d,[(.60,-.46),(.66,-.47),(.72,-.455)],[.01,.028,.01],(196,40,34),cx,cy,s,f,rot);x,y=pt([(.68,-.43)],cx,cy,s,f,rot)[0];d.ellipse([x-s*.012,y-s*.012,x+s*.012,y+s*.012],fill=bk)
    for q in(0,.05):ribbon(d,[(-.15+q,.16),(-.42+q,.42),(-.62+q,.56)],[.016,.013,.01],bk,cx,cy,s,f,rot)
def badge(two):
    n=300;im,d=big(n,n,(27,36,66));s=X4;rg=np.random.default_rng(8)
    for x,y,k,c in((60,50,30,0),(150,36,30,1),(245,58,30,2),(40,130,28,3),(262,140,28,0),(150,120,24,2),(90,190,26,1),(215,196,26,3)):cloud(d,x*s,y*s,k*s,[(206,106,62),(94,156,138),(222,200,150),(120,96,160)][c],[(236,214,170),(210,228,214),(150,110,60),(206,196,226)][c],1 if x<150 else -1)
    for r in range(3): # sea waves and rocks
        for k in range(-1,9):
            x=(k*40+20*(r%2))*s;y=(262+r*16)*s
            for q,c in((26,(228,222,204)),(22,(44,104,120)),(15,(228,222,204)),(11,(86,150,156))):d.pieslice([x-q*s,y-q*s,x+q*s,y+q*s],180,360,fill=c)
    for x,h in((150,64),(118,40),(182,40)):d.polygon([((x-16)*s,300*s),((x-11)*s,(292-h)*s),(x*s,(282-h)*s),((x+11)*s,(292-h)*s),((x+16)*s,300*s)],fill=(60,120,96));d.polygon([((x-8)*s,300*s),((x-5)*s,(296-h)*s),(x*s,(290-h)*s),((x+5)*s,(296-h)*s),((x+8)*s,300*s)],fill=(200,150,70))
    if two:crane(d,96*s,132*s,92*s,1,.10);crane(d,206*s,150*s,88*s,-1,.10)
    else:crane(d,150*s,140*s,118*s,1,.05)
    for q,c in((0,(120,84,34)),(3,(212,170,88)),(10,(120,84,34))):d.rectangle([q*s,q*s,(n-q)*s-1,(n-q)*s-1],outline=c,width=7*s)
    im=small(im);x=np.asarray(im,'f4');yy,xx=np.mgrid[0:n,0:n];th=1+.10*np.sin((xx+yy)*1.25)+.05*rng.standard_normal((n,n));return Image.fromarray(np.clip(x*th[...,None],0,255).astype('u1'))
put('crane2',0,310,badge(1));put('crane1',304,310,badge(0))
def phoenix(d,cx,cy,s,f,c1=GOLD,c2=GOLD2,c3=(120,44,30)):
    for i in range(5): # tail
        a=-.55+.28*i;ribbon(d,[(-.15,.05),(-.55,.10+a*.45),(-1.0,.05+a*1.0),(-1.32,-.22+a*1.35)],[.05,.075,.085,.012],c2,cx,cy,s,f);ribbon(d,[(-.15,.05),(-.55,.10+a*.45),(-1.0,.05+a*1.0),(-1.30,-.20+a*1.33)],[.03,.05,.055,.004],c1,cx,cy,s,f);x,y=pt([(-1.0,.05+a*1.0)],cx,cy,s,f)[0];d.ellipse([x-s*.05,y-s*.05,x+s*.05,y+s*.05],fill=c3)
    for i in range(8):
        a=math.radians(-150+17*i);L=.78-.02*i;b=(.05,-.02);e=(b[0]+math.cos(a)*L,b[1]+math.sin(a)*L);m=(b[0]+(e[0]-b[0])*.55,b[1]+(e[1]-b[1])*.62);ribbon(d,[b,m,e],[.045,.065,.012],c2,cx,cy,s,f);ribbon(d,[b,m,e],[.03,.045,.004],c1,cx,cy,s,f)
    ribbon(d,[(-.25,.08),(.05,.05),(.30,-.05),(.42,-.28),(.56,-.40)],[.06,.17,.13,.06,.075],c1,cx,cy,s,f)
    for i in range(4):
        for j in range(3):x,y=pt([(-.12+.12*i,-.04+.07*j)],cx,cy,s,f)[0];d.arc([x-s*.05,y-s*.05,x+s*.05,y+s*.05],20,160,fill=c3,width=max(1,int(s*.018)))
    ribbon(d,[(.60,-.40),(.70,-.36),(.76,-.27)],[.045,.03,.004],(200,90,40),cx,cy,s,f)
    for q in(-.05,.05,.15):ribbon(d,[(.54,-.45),(.46+q,-.60),(.36+q*1.7,-.70)],[.02,.028,.006],(196,60,40),cx,cy,s,f)
    x,y=pt([(.57,-.42)],cx,cy,s,f)[0];d.ellipse([x-s*.02,y-s*.02,x+s*.02,y+s*.02],fill=(20,18,18))
def medallion():
    n=400;im,d=big(n,n,G);s=X4
    for r,c in((198,GD),(192,Wh),(188,R),(172,Wh),(168,hx('#24486e'))):d.ellipse([(200-r)*s,(200-r)*s,(200+r)*s,(200+r)*s],fill=c)
    for i in range(10):a=i*math.pi/5;cloud(d,(200+136*math.cos(a))*s,(200+136*math.sin(a))*s,20*s,[(206,106,62),(94,156,138),(222,200,150)][i%3],Wh,1 if i%2 else -1)
    phoenix(d,232*s,140*s,82*s,1);phoenix(d,168*s,262*s,82*s,-1);return small(im)
put('phx',1036,0,medallion())
def coffer():
    n=256;im,d=big(n,n,GD);s=X4;c=128
    d.rectangle([14*s,14*s,(n-14)*s,(n-14)*s],fill=R);d.rectangle([20*s,20*s,(n-20)*s,(n-20)*s],fill=Wh);d.rectangle([24*s,24*s,(n-24)*s,(n-24)*s],fill=G)
    for q in range(4):a=math.pi/4+q*math.pi/2;cloud(d,(c+104*math.cos(a)*1.0)*s,(c+104*math.sin(a))*s,15*s,O,Wh)
    for r,col in((86,Wh),(82,GD)):d.ellipse([(c-r)*s,(c-r)*s,(c+r)*s,(c+r)*s],fill=col)
    for k,(r0,cc) in enumerate(((78,Wh),(74,O),(62,R),(50,Y))):
        for i in range(8):a=i*math.pi/4+(k%2)*math.pi/8*0;x,y=c+math.cos(a)*r0*.52,c+math.sin(a)*r0*.52;q=r0*.42;d.ellipse([(x-q)*s,(y-q)*s,(x+q)*s,(y+q)*s],fill=cc)
    for r,col in((30,Wh),(27,G),(12,Y)):d.ellipse([(c-r)*s,(c-r)*s,(c+r)*s,(c+r)*s],fill=col)
    for i in range(6):a=i*math.pi/3;d.ellipse([(c+18*math.cos(a)-3)*s,(c+18*math.sin(a)-3)*s,(c+18*math.cos(a)+3)*s,(c+18*math.sin(a)+3)*s],fill=Wh)
    return small(im)
put('ceil',608,310,coffer())
def carved(): # low relief: two phoenixes among clouds in granite
    w,h=580,400;m=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(m);s=2
    class D: # draw every shape brighter than the last, so edges stay visible
        q=0
        def __getattr__(o,n):
            def f(*a,**k):
                D.q=(D.q+37)%90
                for z in('fill','outline'):
                    if z in k:k[z]=150+D.q
                return getattr(d,n)(*a,**k)
            return f
    dd=D();phoenix(dd,365*s,160*s,118*s,1);phoenix(dd,215*s,262*s,118*s,-1)
    for x,y,k in((80,80,32),(290,60,30),(500,330,34),(70,340,32),(300,345,30),(520,60,28),(60,200,26),(530,215,26)):cloud(dd,x*s,y*s,k*s,1,1,1 if x<290 else -1)
    d.rectangle([0,0,w*2-1,h*2-1],outline=230,width=26);a=cv2.GaussianBlur(np.asarray(m,'f4')/255,(0,0),1.6);gy=np.roll(a,-3,0)-np.roll(a,3,0);gx=np.roll(a,-3,1)-np.roll(a,3,1);ao=cv2.GaussianBlur(a,(0,0),7)-a;x=np.asarray(stone(w*2,h*2,(184,176,162)),'f4')*np.clip(1+1.1*gy+.6*gx-.35*np.maximum(ao,0)-.10*(1-a),.35,1.35)[...,None];return Image.fromarray(np.clip(x,0,255).astype('u1')).resize((w,h),Image.LANCZOS)
put('dap',1440,0,carved())
def names(t,w=400,h=130):
    im,d=big(w,h,(22,20,20));s=X4;b=11
    for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h)):d.rectangle([q*s for q in r],fill=(150,44,34))
    for i,c in enumerate(t):glyph(im,c,(w-b-(w-2*b)/len(t)*(i+.5))*s,h/2*s,86*s,(236,230,214))
    return small(im)
for i,t in enumerate(('光範門','崇範門')):put('s:'+t,868+i*404,404,names(t))
# striped arms: outline-following bands
from pbr import SAL,CHAM
import cv2 as cv
def stripe(n,x,y,w,h,pts,base,rim=1.):
    a=np.zeros((h,w,3),'f4');m=np.zeros((h,w),np.uint8);q=np.asarray(pts,float);lo,hi=q.min(0),q.max(0);p=np.c_[(q[:,0]-lo[0])/(hi[0]-lo[0])*(w-1),(1-(q[:,1]-lo[1])/(hi[1]-lo[1]))*(h-1)];cv.fillPoly(m,[p.round().astype(np.int32)],1);m=cv.copyMakeBorder(m,1,1,1,1,cv.BORDER_CONSTANT);dt=cv.distanceTransform(m,cv.DIST_L2,5)[1:-1,1:-1]/rim;a[:]=K_
    for t,c in((2,Wh),(7,O),(15,Y),(20,Wh),(24,base),(44,GD),(48,base)):k=cv.GaussianBlur((dt>t).astype('f4'),(0,0),.7)[...,None];a=a*(1-k)+np.array(c,'f4')*k
    put(n,x,y,Image.fromarray(a.astype('u1')))
stripe('sal',0,620,560,190,SAL[1],G);stripe('salb',564,620,560,190,SAL[2],B);stripe('cham',1128,620,360,110,CHAM(.36),G,.9);stripe('chamb',1128,734,360,110,CHAM(.36),B,.9)
def strip(n,x,y,w,h,cell,f):
    im,d=big(w,h,GD);s=X4
    for i in range(w//cell+1):f(d,(i+.5)*cell*s,h/2*s,s,i)
    put(n,x,y,small(im))
def pbf(d,x,y,s,i):
    c=[R,B][i%2];d.rectangle([x-32*s,y-32*s,x+32*s,y+32*s],fill=GD);d.ellipse([x-30*s,y-27*s,x+30*s,y+27*s],fill=Wh);d.ellipse([x-27*s,y-24*s,x+27*s,y+24*s],fill=c)
    for k in range(6):a=k*math.pi/3;d.ellipse([x+(13*math.cos(a)-8)*s,y+(12*math.sin(a)-8)*s,x+(13*math.cos(a)+8)*s,y+(12*math.sin(a)+8)*s],fill=Y if i%2 else O)
    d.ellipse([x-7*s,y-7*s,x+7*s,y+7*s],fill=Wh)
strip('pb',0,814,1024,64,64,pbf)
def pob(): # panel between bracket sets: lotus vase
    n=200;im,d=big(n,n,hx('#7f2d1e'));s=X4
    for q,c in((0,GD),(8,Wh),(11,hx('#7f2d1e'))):d.rectangle([q*s,q*s,(n-q)*s,(n-q)*s],fill=c)
    ribbon(d,[(0,.8),(0,.3),(0,-.1)],[.05,.04,.04],G,100*s,100*s,100*s)
    for f in(1,-1):ribbon(d,[(0,.6),(.35,.35),(.62,.42),(.70,.1)],[.03,.09,.12,.02],G,100*s,100*s,100*s,f);ribbon(d,[(0,.4),(.3,.05),(.5,-.05)],[.02,.07,.02],hx('#5a9a80'),100*s,100*s,100*s,f)
    for r,c in((.40,Wh),(.36,O),(.24,Y)):
        for i in range(7):a=math.pi+i*math.pi/6;ribbon(d,[(0,-.1),(r*.7*math.cos(a),-.1+r*.9*math.sin(a)),(r*1.2*math.cos(a),-.14+r*1.2*math.sin(a))],[.05,.10,.01],c,100*s,100*s,100*s)
    return small(im)
put('pob',868,540-0,pob().resize((76,76),Image.LANCZOS)) if 0 else put('pob',1492,620,pob())
def gild(): # gilt openwork for throne and canopy
    w,h=512,128;im,d=big(w,h,hx('#7c2418'));s=X4
    for i in range(4):
        x=(64+128*i)*s
        for f in(1,-1):ribbon(d,[(0,.35),(.35,.2),(.62,-.15),(.35,-.42),(.10,-.2),(.28,-.02)],[.05,.10,.10,.09,.06,.02],GOLD2,x,64*s,88*s,f);ribbon(d,[(0,.35),(.35,.2),(.62,-.15),(.35,-.42),(.10,-.2),(.28,-.02)],[.03,.07,.07,.06,.04,.01],GOLD,x,64*s,88*s,f)
        d.ellipse([x-13*s,48*s,x+13*s,74*s],fill=GOLD);d.ellipse([x-6*s,55*s,x+6*s,67*s],fill=(150,44,34))
    d.rectangle([0,0,w*s,5*s],fill=GOLD);d.rectangle([0,(h-5)*s,w*s,h*s],fill=GOLD);return small(im)
put('gild',1028,848,gild())
def flower(): # lower door panel: lotus, on celadon green
    w,h=200,200;im,d=big(w,h,hx('#4a7f68'));s=X4;d.rectangle([12*s,12*s,188*s,188*s],outline=Wh,width=3*s);c=100
    for r,q,col in((46,30,Wh),(43,26,R),(30,20,O),(18,14,Y)):
        for i in range(8):a=i*math.pi/4;x,y=c+r*math.cos(a),c+r*math.sin(a);d.ellipse([(x-q)*s,(y-q)*s,(x+q)*s,(y+q)*s],fill=col)
    d.ellipse([88*s,88*s,112*s,112*s],fill=G);return small(im)
put('panel',1696,620,flower())
def far(): # a row of bracket sets as seen from far away
    w,h=1024,128;a=np.zeros((h,w,3),'f4');a[:]=np.array(GD)*.55
    im,d=big(w,h,tuple(int(q*.5) for q in GD));s=X4
    for i in range(8):
        x=(64+128*i)*s
        for k in range(4):y=(110-28*k)*s;l=(20+13*k)*s;d.rounded_rectangle([x-l,y-9*s,x+l,y+7*s],6*s,fill=G if k%2 else hx('#467f9a'),outline=Wh,width=2*s);[d.rectangle([x+q*l*.86-7*s,y-18*s,x+q*l*.86+7*s,y-8*s],fill=R) for q in(-1,0,1)];d.rectangle([x-6*s,y-14*s,x+6*s,y+14*s],fill=O)
    return small(im)
put('dfar',0,882,far())
def leaf(): # one door leaf for the distant models
    w,h=120,186;im,d=big(w,h,hx('#44705c'));s=X4;d.rectangle([10*s,10*s,110*s,122*s],fill=hx('#d8cfb4'))
    for k in range(-14,14):
        for f in(1,-1):d.line([((60+k*11-60*f)*s,10*s),((60+k*11+52*f)*s,122*s)],fill=hx('#3b6452'),width=int(3.2*s))
    d.rectangle([0,0,w*s,10*s],fill=hx('#44705c'));d.rectangle([0,122*s,w*s,h*s],fill=hx('#44705c'));d.rectangle([0,0,10*s,h*s],fill=hx('#3d6654'));d.rectangle([110*s,0,w*s,h*s],fill=hx('#3d6654'));d.rectangle([14*s,132*s,106*s,178*s],outline=Wh,width=2*s);return small(im)
put('leaf',1560,846,leaf())
put('s:宣平門',1676,404,names('宣平門').resize((368,120),Image.LANCZOS))
for i,t in enumerate(('景薰閣','集祥殿','喜雨樓','報春亭')):put('s:'+t,868+i*254,537,names(t).resize((250,79),Image.LANCZOS))
a=np.asarray(AT)[:,:,::-1];old=cv2.imread(WORK+'/jongno_v3/tex/h_art.jpg');assert old.shape==(1036,2048,3),old.shape
cv2.imwrite(ROOT+'/jongno/tex/h_art.jpg',np.vstack([old,a]),[cv2.IMWRITE_JPEG_QUALITY,91]);cv2.imwrite(WORK+'/x2.png',a);json.dump(K,open(ROOT+'/blend/art2.json','w'));print(len(K))
