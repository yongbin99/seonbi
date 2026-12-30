import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# Pictures as they hung for sale at Gwangtonggyo, and the boards of the shops beside it; ninth part of tex/h_art.jpg -> blend/art2.json
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3010,2048,3)
R_=np.random.default_rng(31);INK=(38,34,32);S4=X4
def paper(w,h,c=(236,226,200)):
    n=lambda s:(lambda a:a/a.std())(cv2.GaussianBlur(R_.standard_normal((h*S4,w*S4)).astype('f4'),(0,0),s));return Image.fromarray(np.clip(np.array(c)*(1+.012*n(2)+.022*n(40))[...,None],0,255).astype('u1'))
def wash(im,f,c,a=.5,blur=6): # soft tone: f draws the shape in white
    m=Image.new('L',im.size,0);f(ImageDraw.Draw(m));k=cv2.GaussianBlur(np.asarray(m,'f4')/255,(0,0),blur)*a;x=np.asarray(im,'f4');im.paste(Image.fromarray(np.clip(x*(1-k[...,None])+np.array(c)*k[...,None],0,255).astype('u1')))
def st(im,p,w,c,s=1.): # a brush stroke through points in units of the width of the sheet
    d=ImageDraw.Draw(im);W_=im.width;q=curve([(x*W_,y*W_) for x,y in p],90);n=len(q);ww=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w)*W_
    for (x,y),r in zip(q,ww):d.ellipse([x-r/2,y-r/2,x+r/2,y+r/2],fill=c)
def blob(im,x,y,rx,ry,c,rot=0,o=None):
    W_=im.width;t=np.linspace(0,2*math.pi,30);p=[((x+rx*math.cos(a)*math.cos(rot)-ry*math.sin(a)*math.sin(rot))*W_,(y+rx*math.cos(a)*math.sin(rot)+ry*math.sin(a)*math.cos(rot))*W_) for a in t];ImageDraw.Draw(im).polygon(p,fill=c,outline=o)
def seal(im,x,y,t='印'):W_=im.width;s=.055*W_;ImageDraw.Draw(im).rectangle([x*W_-s/2,y*W_-s/2,x*W_+s/2,y*W_+s/2],fill=(168,46,34));glyph(im,t,x*W_,y*W_,s*.8,(238,224,196))
def txt(im,x,y,t,sz=.06):
    for i,c in enumerate(t):glyph(im,c,x*im.width,(y+i*sz*1.15)*im.width,sz*im.width,INK)
def leafs(im,x,y,n,c,L=.12): # leaves of bamboo, hanging in a fan
    for i in range(n):a=math.radians(62+R_.uniform(-46,46));l=L*R_.uniform(.7,1.2);st(im,[(x,y),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.45),(x+math.cos(a)*l,y+math.sin(a)*l)],[.006,.020,.002],c)
def plum():
    im=paper(124,252);wash(im,lambda d:d.ellipse([.52*496,.12*496,.92*496,.52*496],outline=255,width=60),(150,140,120),.25,14)
    for p,w in(([(.05,1.95),(.22,1.55),(.16,1.2),(.42,.86),(.36,.5),(.62,.18)],[.075,.06,.05,.036,.022,.006]),([(.2,1.3),(.52,1.12),(.7,1.18),(.9,.95)],[.034,.026,.018,.005]),([(.40,.8),(.7,.66),(.82,.42)],[.022,.015,.004]),([(.18,1.55),(.45,1.62),(.66,1.52)],[.024,.014,.004]),([(.37,.55),(.18,.36),(.2,.14)],[.02,.012,.003])):st(im,p,w,INK)
    for x,y in((.60,.2),(.52,.34),(.40,.45),(.2,.2),(.19,.36),(.80,.46),(.72,.62),(.56,.70),(.88,.96),(.74,1.12),(.56,1.10),(.62,1.5),(.46,1.58),(.34,.98),(.28,.72)):
        for k in range(5):a=k*1.2566+x*9;blob(im,x+math.cos(a)*.03,y+math.sin(a)*.03,.024,.021,(202,74,66) if (k+int(x*50))%7 else (222,110,96),a)
        blob(im,x,y,.010,.010,(232,196,96))
    txt(im,.12,.62,'暗香浮動',.062);seal(im,.12,.94);return im
def bamboo():
    im=paper(124,252,(232,226,206))
    for x,c in((.32,(58,60,54)),(.62,(96,98,88)),(.46,(140,140,126))):
        y=2.0
        while y>.05:l=R_.uniform(.24,.32);x2=x+R_.uniform(-.004,.012);st(im,[(x,y),((x+x2)/2,y-l/2),(x2,y-l+.015)],[.046 if c[0]<90 else .032]*3,c);y-=l;x=x2
        for y in np.arange(.2,1.7,.26):
            if c[0]<130:leafs(im,x+R_.uniform(-.2,.2),y+R_.uniform(-.05,.05),6,c)
    txt(im,.88,.16,'淸風高節',.062);seal(im,.88,.50);return im
def orchid():
    im=paper(124,252);wash(im,lambda d:d.polygon([(0,1008),(0,760),(90,640),(210,700),(260,860),(420,900),(496,1008)],fill=255),(92,96,88),.55,9);st(im,[(.0,1.52),(.1,1.32),(.24,1.25),(.42,1.38),(.5,1.66),(.7,1.78)],[.014,.02,.012,.016,.02,.008],INK)
    for a,l in((-160,.8),(-140,.95),(-122,1.1),(-105,1.2),(-88,1.25),(-70,1.1),(-52,1.0),(-34,.85),(-20,.6)):b=math.radians(a);x,y=.46,1.42;st(im,[(x,y),(x+math.cos(b)*l*.35,y+math.sin(b)*l*.55),(x+math.cos(b)*l*.62,y+math.sin(b)*l*.62+.16*abs(math.cos(b)))],[.012,.028,.003],(44,66,50) if a%4 else (64,84,60))
    for x,y in((.32,.62),(.6,.5),(.72,.72)):
        st(im,[(.46,1.40),((.46+x)/2+.03,(1.4+y)/2),(x,y)],[.008,.008,.006],(110,104,74))
        for a in(-2.6,-1.9,-1.2,-.5,.3):st(im,[(x,y),(x+math.cos(a)*.05,y+math.sin(a)*.05),(x+math.cos(a)*.095,y+math.sin(a)*.085)],[.008,.022,.004],(178,130,150))
    txt(im,.12,.12,'幽谷佳人',.062);seal(im,.12,.44);return im
def chrys():
    im=paper(124,252,(234,222,190));wash(im,lambda d:d.ellipse([-120,780,330,1120],fill=255),(104,98,84),.6,12)
    for x,y,x0 in((.30,.42,.5),(.64,.62,.55),(.42,.88,.45),(.74,1.08,.55)):
        st(im,[(x0,1.95),((x+x0)/2+.05,(y+1.95)/2),(x,y)],[.022,.018,.012],(70,86,54))
        for t in np.linspace(.15,.8,5):lx,ly=x+(x0-x)*t,y+(1.95-y)*t;s=1 if int(t*10)%2 else -1;[blob(im,lx+s*(.05+.035*k),ly+.02*(k-1),.045,.022,(74,96,62) if k%2 else (92,112,70),s*.5*(k-1)) for k in range(3)]
        c=[(222,178,70),(236,226,204),(196,92,70),(226,186,84)][int(x*10)%4]
        for r,n in((.115,22),(.085,18),(.055,13),(.028,8)):
            for k in range(n):a=k/n*6.283+r*20;blob(im,x+math.cos(a)*r*.8,y+math.sin(a)*r*.72,.034,.0105,tuple(int(v*(1.06-.9*r+.10*((k*7)%3-1))) for v in c),a,tuple(int(v*.62) for v in c))
    txt(im,.90,.14,'傲霜',.066);seal(im,.90,.33);return im
def carp():
    im=paper(124,252,(228,222,200));W_=496
    for y0 in np.arange(1.35,2.05,.085): # waves
        for x0 in np.arange(-.05,1.1,.19):st(im,[(x0,y0+.05),(x0+.05,y0-.02),(x0+.10,y0-.01),(x0+.09,y0+.03)],[.004,.014,.012,.004],(70,102,118))
    wash(im,lambda d:d.rectangle([0,1.5*W_,W_,2.04*W_],fill=255),(96,130,142),.45,26);wash(im,lambda d:d.ellipse([.62*W_,.10*W_,.92*W_,.40*W_],fill=255),(196,62,44),.95,2)
    b=[(.30,1.62),(.18,1.30),(.26,.98),(.44,.74),(.60,.60)];st(im,b,[.04,.17,.25,.23,.10],(74,66,56));st(im,[(x+.035,y+.02) for x,y in b],[.02,.09,.14,.13,.05],(212,196,160));q=curve(b,30)
    for i,(x,y) in enumerate(q[14:-26:5]): # scales
        for k in(-2,-1,0,1):r=.028;x_,y_=(x+k*.032)*W_,(y+k*.018+(i%2)*.012)*W_;ImageDraw.Draw(im).arc([x_-r*W_,y_-r*W_,x_+r*W_,y_+r*W_],130,310,fill=(30,26,24),width=4)
    for p,w in(([(.28,1.56),(.14,1.74),(.05,1.72)],[.05,.07,.01]),([(.30,1.58),(.36,1.78),(.48,1.80)],[.05,.07,.01]),([(.12,1.10),(.0,1.0),(-.04,.86)],[.05,.05,.01]),([(.40,.96),(.56,1.06),(.66,1.02)],[.04,.05,.01])):st(im,p,w,(92,78,62))
    blob(im,.555,.64,.022,.022,(240,232,206));blob(im,.560,.638,.011,.011,INK);st(im,[(.62,.56),(.70,.55),(.75,.60)],[.008,.006,.003],INK);st(im,[(.62,.62),(.70,.65),(.73,.71)],[.008,.006,.003],INK);st(im,[(.60,.585),(.645,.60)],[.012,.006],(150,60,46))
    txt(im,.12,.12,'魚變成龍',.066);seal(im,.12,.47);return im
def crane_():
    im=paper(124,252,(226,214,176));W_=496
    for k,(x,y,s) in enumerate(((.18,1.66,.5),(.6,1.80,.62),(.95,1.6,.45))):
        for r,c in((1.,(62,98,96)),(.72,(92,128,112)),(.45,(150,160,120))):ImageDraw.Draw(im).polygon([((x-s*.5*r)*W_,2.05*W_),((x-s*.28*r)*W_,(y+.12+(1-r)*.2)*W_),((x-.03)*W_,(y+(1-r)*.25)*W_),((x+s*.2*r)*W_,(y+.08+(1-r)*.2)*W_),((x+s*.5*r)*W_,2.05*W_)],fill=c)
    st(im,[(.95,1.7),(.80,1.3),(.92,.95),(.70,.62),(.78,.30)],[.09,.075,.06,.045,.02],(142,74,48));st(im,[(.88,1.02),(.58,.98),(.34,1.06)],[.04,.028,.008],(142,74,48));st(im,[(.72,.62),(.46,.50),(.24,.54)],[.034,.022,.006],(142,74,48))
    for x,y,r in((.78,.28,.17),(.56,.44,.13),(.26,.50,.12),(.36,1.02,.12),(.62,.92,.11),(.90,.60,.12)):
        blob(im,x,y,r,r*.42,(44,84,62));[st(im,[(x+math.cos(a)*r*.2,y),(x+math.cos(a)*r*.95,y-abs(math.sin(a))*r*.45)],[.005,.003],(116,146,96)) for a in np.linspace(.1,3.04,11)]
    crane(ImageDraw.Draw(im),.42*W_,1.38*W_,.30*W_);d=ImageDraw.Draw(im);d.ellipse([.10*W_,.10*W_,.32*W_,.32*W_],fill=(196,58,40));[cloud(d,x*W_,y*W_,.12*W_,(232,226,206),(120,150,150)) for x,y in((.5,.22),(.16,.78),(.7,1.18))]
    return im
def tiger():
    im=paper(124,252,(230,218,184));W_=496;O1,O2=(204,142,66),(232,196,128)
    st(im,[(1.0,1.9),(.86,1.4),(.96,.9),(.8,.42),(.66,.06)],[.12,.10,.08,.055,.03],(110,72,50));st(im,[(.9,.7),(.55,.44),(.18,.5)],[.05,.034,.008],(110,72,50))
    for x,y,r in((.70,.12,.20),(.40,.40,.15),(.16,.48,.11),(.92,.52,.13)):blob(im,x,y,r,r*.42,(46,82,60));[st(im,[(x+math.cos(a)*r*.2,y),(x+math.cos(a)*r*.95,y-abs(math.sin(a))*r*.45)],[.005,.003],(112,140,92)) for a in np.linspace(.1,3.04,11)]
    for p,w,c in(([(.30,.42),(.40,.36)],[.05,.03],(34,34,40)),([(.24,.40),(.12,.46)],[.03,.008],(34,34,40)),([(.31,.44),(.35,.42)],[.03,.02],(236,232,220)),([(.42,.35),(.46,.355)],[.012,.003],(60,50,40))):st(im,p,w,c)
    st(im,[(.80,1.62),(.88,1.30),(.74,1.06),(.86,.92)],[.05,.05,.045,.02],O1) # tail
    st(im,[(.76,1.66),(.62,1.36),(.44,1.18),(.36,1.06)],[.34,.36,.30,.24],O1);[st(im,[(x,1.35),(x-.02,1.62),(x-.04,1.84)],[.12,.10,.12],O1) for x in(.34,.54,.80)];st(im,[(.50,1.46),(.40,1.28)],[.14,.12],O2);blob(im,.32,.98,.185,.165,O1);blob(im,.30,1.05,.12,.085,(240,226,196));[blob(im,x,.84,.05,.05,O1) or blob(im,x,.845,.026,.026,(240,214,180)) for x in(.19,.46)]
    for x in(.24,.40):blob(im,x,.96,.042,.036,(246,222,110),0,INK);blob(im,x+.004,.965,.017,.017,INK)
    blob(im,.31,1.03,.026,.016,(150,70,60));st(im,[(.22,1.10),(.31,1.075),(.41,1.11)],[.008,.010,.008],INK)
    for p in([(.60,1.22),(.70,1.30),(.72,1.42)],[(.70,1.40),(.80,1.46),(.86,1.56)],[(.50,1.10),(.58,1.18),(.58,1.30)],[(.54,1.50),(.62,1.54),(.64,1.62)],[(.30,1.62),(.37,1.60)],[(.30,1.72),(.37,1.70)],[(.50,1.68),(.57,1.67)],[(.74,1.74),(.82,1.73)],[(.31,.84),(.31,.91)],[(.26,.85),(.27,.91)],[(.36,.85),(.35,.91)],[(.15,.96),(.19,.98)],[(.46,.96),(.50,.93)],[(.84,1.36),(.91,1.30)],[(.75,1.14),(.80,1.08)]):st(im,p,[.006,.020,.004],INK)
    return im
def rooster():
    im=paper(124,176,(236,222,186));wash(im,lambda d:d.ellipse([-60,560,560,800],fill=255),(122,112,84),.5,14);wash(im,lambda d:d.ellipse([350,40,450,140],fill=255),(198,60,42),.95,2)
    for i,c in enumerate(((34,58,52),(44,84,74),(30,44,60),(52,96,80),(34,58,52),(70,44,40))):st(im,[(.60,.80),(.80,.62-.04*i),(.94,.50+.03*i),(.93,.86+.05*i)],[.05,.055,.045,.006],c)
    st(im,[(.62,.86),(.44,.86),(.32,.68)],[.22,.27,.17],(168,72,42));st(im,[(.36,.72),(.30,.54),(.32,.42)],[.18,.13,.09],(214,150,64));st(im,[(.60,.80),(.48,.88),(.40,.86)],[.05,.11,.06],(60,50,44));blob(im,.30,.39,.058,.052,(214,130,60))
    for x,y in((.24,.31),(.28,.285),(.325,.29),(.36,.32)):blob(im,x,y,.026,.038,(192,44,36))
    blob(im,.265,.46,.020,.034,(192,44,36));st(im,[(.245,.40),(.19,.415)],[.026,.004],(216,176,84));blob(im,.285,.385,.014,.014,(244,226,120));blob(im,.285,.385,.007,.007,INK)
    for x in(.44,.54):st(im,[(x,1.0),(x-.01,1.18)],[.026,.018],(206,158,70));[st(im,[(x-.01,1.18),(x-.01+e,1.215)],[.014,.004],(206,158,70)) for e in(-.07,-.02,.05)]
    txt(im,.09,.62,'大吉',.075);seal(im,.09,.86);return im
def lotus_():
    im=paper(124,176,(230,224,198));wash(im,lambda d:d.rectangle([0,560,496,704],fill=255),(120,148,146),.5,30)
    for x,y,r in((.24,.80,.24),(.72,.98,.26),(.55,.50,.15)):st(im,[(x,y),(x+.03,1.40)],[.014,.016],(76,96,64));blob(im,x,y,r,r*.48,(70,104,78),-.12);[st(im,[(x,y-.01),(x+math.cos(a)*r*.9,y+math.sin(a)*r*.42)],[.007,.004],(120,146,106)) for a in np.linspace(0,6.28,13)]
    for x,y,s in((.36,.34,1.),(.80,.56,.7)):
        st(im,[(x,y),(x+.02,1.4)],[.012,.014],(86,104,70));[blob(im,x+math.sin(a)*.055*s,y-math.cos(a)*.045*s,.026*s,.075*s,(226,150,150) if abs(a)>.5 else (236,188,182),a,(176,84,92)) for a in(-1.3,1.3,-.9,.9,-.45,.45,0)]
    for p,w,c in(([(.60,1.16),(.70,1.12),(.80,1.17)],[.05,.085,.03],(196,138,72)),([(.60,1.15),(.56,1.08)],[.036,.044],(60,96,84)),([(.54,1.08),(.50,1.09)],[.02,.006],(206,150,60))):st(im,p,w,c)
    return im
def quail(): # two birds on millet
    im=paper(124,176,(232,220,190))
    for x0,x1 in((.86,.60),(.92,.78),(.80,.40)):st(im,[(x0,1.45),(x0-.02,.9),((x0+x1)/2,.36),(x1,.42)],[.012,.010,.008,.006],(104,112,66));[blob(im,x1+R_.uniform(-.02,.03),.42+t,.022,.016,(196,148,62)) for t in np.linspace(0,.20,14)];st(im,[(x0-.02,.95),(x0-.22,.80),(x0-.32,.94)],[.012,.024,.004],(110,122,72))
    wash(im,lambda d:d.polygon([(0,704),(0,600),(150,560),(320,610),(496,590),(496,704)],fill=255),(116,104,76),.6,8)
    for x,y,f in((.30,1.04,1),(.58,1.10,-1)):
        blob(im,x,y,.125,.085,(150,112,72),-.15*f);blob(im,x+f*.115,y-.075,.045,.040,(140,100,62));[st(im,[(x-f*.02+f*.03*k-f*.04,y-.05+.016*(k%3)),(x-f*.08+f*.03*k-f*.04,y+.01+.016*(k%3))],[.004,.010,.003],(66,46,34)) for k in range(6)];st(im,[(x+f*.155,y-.075),(x+f*.185,y-.068)],[.012,.003],(80,62,46));blob(im,x+f*.125,y-.085,.008,.008,INK);st(im,[(x-.01,y+.08),(x-.01,y+.14)],[.008,.008],(160,110,70))
    return im
def place(k,im,x,y):
    im=np.asarray(small(im).convert('RGB'))[:,:,::-1];h,w=im.shape[:2];o=out[y:y+h,x:x+w];assert o.shape[:2]==(h,w) and o.std((0,1)).max()<26,(k,x,y,o.std((0,1)));out[y:y+h,x:x+w]=im;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
for i,(k,f) in enumerate((('plum',plum),('bamb',bamboo),('orch',orchid),('chry',chrys),('carp',carp),('cran',crane_),('tigr',tiger))):place('p:'+k,f(),1540+(i%4)*127,2062+(i//4)*256)
for i,(k,f) in enumerate((('roos',rooster),('lotu',lotus_),('quai',quail))):place('p:'+k,f(),1666+i*127,700)
for i,t in enumerate(('書畫','冊肆','紙物','藥局','扇子')):
    im=names(t,220,86,(52,38,26),(230,220,196),(74,54,36));a=np.asarray(im.convert('RGB'))[:,:,::-1];x,y=516+i*236,2764;h,w=a.shape[:2];assert out[y:y+h,x:x+w].std()<8;out[y:y+h,x:x+w]=a;K['s:'+t]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036]
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J=json.load(open(ROOT+'/blend/art2.json'));J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'))
A=[out[int(v[1]*1036-1):int(v[3]*1036+1),int(v[0]*2048-1):int(v[2]*2048+1)] for v in K.values()];h=260;r=np.zeros((h*2+6,1500,3),'u1');x=0;y=0
for a in A:
    if x+a.shape[1]>1500:x=0;y=h+4
    r[y:y+a.shape[0],x:x+a.shape[1]]=a;x+=a.shape[1]+6
cv2.imwrite(WORK+'/m.png',r);print(list(K))
