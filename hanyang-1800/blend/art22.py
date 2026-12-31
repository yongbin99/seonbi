import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# The shrines of Guan Yu and the altars outside the walls: name boards, column boards, banners, the stele, tablets, and five wall paintings of the deeds of Guan Yu; twenty-second part of tex/h_art.jpg -> blend/art2.json. The sheet was full: it grows here from 3200 to 3456 rows, so page and light read it at 1036/3456
src=open(ROOT+'/blend/art3.py').read().split('\n');cut=[i for i,l in enumerate(src) if l.startswith('def dragon(')][0];exec('\n'.join(src[:cut]))
import cv2,numpy as np,random;P=ROOT+'/jongno/tex/h_art.jpg';K.clear();out=cv2.imread(P);assert out.shape==(3200,2048,3),'already drawn';out=np.vstack([out,np.zeros((256,2048,3),out.dtype)]);J=json.load(open(ROOT+'/blend/art2.json'));busy=np.ones((3456,2048),bool);busy[3203:]=False
def put(k,im): # first free place that is wide and high enough
    a=np.asarray(im.convert('RGB'))[:,:,::-1];h,w=a.shape[:2];I=np.pad(np.cumsum(np.cumsum(busy,0),1),((1,0),(1,0)));f=I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w];y,x=np.argwhere(f==0)[0] if (f==0).any() else (None,None);assert x is not None,(k,w,h,'no room')
    out[y:y+h,x:x+w]=a;busy[max(0,y-2):y+h+2,max(0,x-2):x+w+2]=True;K[k]=[(x+1.5)/2048,(y+1.5)/1036,(x+w-1.5)/2048,(y+h-1.5)/1036];print(k,x,y,w,h)
INK=(38,30,28)
class Pic: # painted wall: flat mineral colours, dark outlines, hills and clouds behind
    def __init__(s,w,h,sky=(206,190,150),seed=1):s.w,s.h=w,h;s.im=Image.new('RGB',(w*4,h*4),sky);s.d=ImageDraw.Draw(s.im);s.r=random.Random(seed)
    def P(s,L):return [(x*4,y*4) for x,y in L]
    def poly(s,L,f,o=INK,w=3):s.d.polygon(s.P(L),fill=f);s.d.line(s.P(L+[L[0]]),fill=o,width=w,joint='curve') if o else 0
    def line(s,L,c=INK,w=.8):s.d.line(s.P(L),fill=c,width=max(1,int(w*4)),joint='curve')
    def el(s,x,y,a,b,f,o=INK):s.d.ellipse([(x-a)*4,(y-b)*4,(x+a)*4,(y+b)*4],fill=f,outline=o,width=3 if o else 0)
    def ridge(s,y,a,c,n=5,dk=.72): # overlapping peaks with folds
        for i in range(n+1):
            x=s.w*(i+s.r.uniform(-.25,.25))/n;h=a*s.r.uniform(.6,1.15);b=h*s.r.uniform(.7,1.0);L=[(x-b,y),(x-b*.62,y-h*.45),(x-b*.35,y-h*.62),(x-b*.12,y-h*.95),(x+b*.1,y-h),(x+b*.3,y-h*.70),(x+b*.6,y-h*.42),(x+b,y)];s.poly(L,c);[s.line([(x-b*.1+q*b*.3,y-h*.85+abs(q)*h*.35),(x-b*.2+q*b*.55,y-h*.35),(x-b*.1+q*b*.7,y-h*.05)],tuple(int(v*dk) for v in c),1.) for q in(-.8,0,.9)]
            [s.el(x+s.r.uniform(-.6,.6)*b,y-h*s.r.uniform(.05,.4),s.r.uniform(2,4),s.r.uniform(1.5,2.6),(52,78,60),None) for _ in range(5)]
    def cloud(s,x,y,k=1.,c=(232,222,196)):[s.el(x+a*k,y+b*k,r*k*1.5,r*k*.7,c,(150,120,90)) for a,b,r in((-9,1,5),(9,1,5),(0,0,7),(-3,-3,5),(5,-3,4))]
    def pine(s,x,y,h):s.line([(x,y),(x+h*.08,y-h*.5),(x-h*.04,y-h)],(92,58,40),h*.06);[s.el(x+a*h,y-b*h,h*.22,h*.09,(46,88,62)) for a,b in((-.16,.55),(.18,.68),(-.10,.82),(.04,1.0))]
    def peach(s,x,y,h):s.line([(x,y),(x+h*.05,y-h*.45),(x-h*.12,y-h*.8)],(80,54,42),h*.06);s.line([(x+h*.03,y-h*.4),(x+h*.25,y-h*.75)],(80,54,42),h*.04);[s.el(x+s.r.gauss(.03,.17)*h,y-h*s.r.uniform(.55,1.02),1.7,1.6,[(226,150,150),(240,190,186),(212,110,120)][s.r.randrange(3)],None) for _ in range(70)]
    def head(s,x,y,r,face,hat,beard=0,f=1): # f: looks right 1, left -1
        if beard:s.poly([(x-r*.6,y+r*.3),(x+r*.8*f,y+r*.3),(x+r*.55*f,y+r*(1.2+beard)),(x+r*.1*f,y+r*(1.0+beard))],(24,20,22),None)
        s.el(x,y,r*.82,r,face);s.d.line(s.P([(x+f*r*.05,y-r*.12),(x+f*r*.35,y-r*.2)]),fill=INK,width=3);s.d.line(s.P([(x+f*r*.5,y-r*.2),(x+f*r*.72,y-r*.12)]),fill=INK,width=3);s.d.line(s.P([(x+f*r*.45,y-r*.05),(x+f*r*.55,y+r*.25)]),fill=INK,width=2)
        if beard:s.poly([(x-r*.55*0,y+r*.42),(x+r*.75*f,y+r*.40),(x+r*.5*f,y+r*1.0),(x+r*.05*f,y+r*.95)],(24,20,22),None)
        g=hat
        if g=='green':s.poly([(x-r*1.1,y-r*.25),(x-r*.9,y-r*1.1),(x,y-r*1.6),(x+r*.9,y-r*1.1),(x+r*.9,y-r*.45)],(48,104,72));s.poly([(x-f*r*.9,y-r*.4),(x-f*r*1.7,y+r*.8),(x-f*r*1.1,y+r*.9)],(48,104,72))
        elif g=='helm':s.poly([(x-r,y-r*.3),(x-r*.75,y-r*1.2),(x,y-r*1.75),(x+r*.75,y-r*1.2),(x+r,y-r*.3)],(196,160,76));s.line([(x,y-r*1.7),(x,y-r*2.4)],(178,44,34),r*.4)
        elif g=='black':s.poly([(x-r*.95,y-r*.4),(x-r*.85,y-r*1.4),(x+r*.85,y-r*1.4),(x+r*.95,y-r*.4)],(30,28,32))
        else:s.poly([(x-r*.95,y-r*.3),(x-r*.5,y-r*1.1),(x+r*.5,y-r*1.1),(x+r*.95,y-r*.3)],(40,34,36))
    def man(s,x,y,h,c,c2,face,hat,beard=0,f=1,arm=0): # standing, feet at y
        r=h*.085;s.poly([(x-h*.13,y),(x-h*.12,y-h*.45),(x-h*.13,y-h*.75),(x-h*.05,y-h*.83),(x+h*.05,y-h*.83),(x+h*.13,y-h*.75),(x+h*.12,y-h*.45),(x+h*.15,y)],c);s.line([(x,y-h*.8),(x+h*.03*f,y-h*.42),(x+h*.01*f,y-h*.02)],tuple(int(v*.6) for v in c),.8);s.line([(x-h*.12,y-h*.45),(x+h*.12,y-h*.45)],c2,h*.03)
        if arm==1:s.poly([(x-h*.10,y-h*.72),(x+f*h*.10,y-h*.72),(x+f*h*.22,y-h*.56),(x+f*h*.17,y-h*.48),(x-h*.02,y-h*.55)],c)
        elif arm==2:s.poly([(x+f*h*.02,y-h*.76),(x+f*h*.12,y-h*.74),(x+f*h*.27,y-h*.64),(x+f*h*.25,y-h*.54),(x+f*h*.06,y-h*.60)],c)
        s.line([(x-h*.09,y-h*.01),(x+h*.09,y-h*.01)],INK,1.2);s.head(x,y-h*.91,r,face,hat,beard,f)
    def horse(s,x,y,k,c,f=1): # galloping
        X=lambda L:[(x+f*a*k,y-b*k) for a,b in L]
        for a,b,e in(((-.30,.42),(-.52,.22),(-.66,.10)),((-.22,.40),(-.30,.16),(-.48,.02)),((.26,.42),(.50,.30),(.60,.12)),((.18,.40),(.34,.18),(.30,.02))):s.line(X([a,b]),INK,k*.105);s.line(X([b,e]),INK,k*.08);s.line(X([a,b]),c,k*.08);s.line(X([b,e]),c,k*.055)
        s.line(X([(-.42,.62),(-.62,.60),(-.74,.42)]),(40,26,24),k*.07);s.poly(X([(-.44,.62),(-.40,.40),(-.10,.34),(.26,.38),(.36,.52),(.50,.78),(.62,.80),(.78,.66),(.74,.60),(.64,.64),(.52,.56),(.40,.98),(.54,1.02),(.56,.96),(.42,.92),(.30,.72),(.0,.66),(-.28,.70)][:11]+[(.54,1.00),(.44,1.00),(.28,.72),(.0,.64),(-.28,.70)]),c);s.line(X([(.46,.99),(.30,.76),(.24,.66)]),(40,26,24),k*.05);s.poly(X([(-.14,.70),(.14,.68),(.16,.50),(-.16,.50)]),(66,96,140));s.el(x+f*.60*k,y-.84*k,k*.02,k*.02,INK,None)
    def rider(s,x,y,k,hc,c,c2,face,hat,beard=0,f=1,w='glaive'):
        s.horse(x,y,k,hc,f);X=lambda L:[(x+f*a*k,y-b*k) for a,b in L]
        if w:s.line(X([(-.55,.55),(.75,1.55)]),(120,52,36),k*.04)
        if w=='glaive':s.poly(X([(.72,1.50),(.98,1.60),(1.05,1.86),(.92,1.92),(.86,1.72),(.68,1.58)]),(202,206,200))
        elif w=='spear':s.poly(X([(.70,1.48),(.80,1.52),(.90,1.72),(.72,1.56)]),(202,206,200));s.el(x+f*.72*k,y-1.5*k,k*.05,k*.05,(178,44,34))
        s.poly(X([(-.16,.60),(-.20,.90),(-.12,1.16),(.02,1.22),(.14,1.14),(.16,.86),(.22,.62),(.20,.38),(.08,.38)]),c);s.poly(X([(.0,1.12),(.12,1.10),(.32,1.10),(.30,1.0),(.08,.94)]),c);s.line(X([(-.18,.88),(.16,.86)]),c2,k*.05);s.head(x+f*.02*k,y-1.32*k,k*.115,face,hat,beard,f)
    def flag(s,x,y,h,c,t=None,f=1):s.line([(x,y),(x,y-h)],(92,58,40),1.);s.poly([(x,y-h),(x+f*h*.30,y-h*.95),(x+f*h*.26,y-h*.62),(x,y-h*.58)],c);glyph(s.im,t,(x+f*h*.14)*4,(y-h*.78)*4,int(h*.24*4),(240,226,180)) if t else 0
    def end(s): # border, age
        s.d.rectangle([0,0,s.w*4-1,s.h*4-1],outline=(70,96,84),width=18);s.d.rectangle([20,20,s.w*4-21,s.h*4-21],outline=(150,52,40),width=6);a=np.asarray(s.im.resize((s.w,s.h),Image.LANCZOS)).astype('f4');g=np.random.default_rng(s.w);n=cv2.resize(g.normal(0,1,(s.h//6,s.w//6)).astype('f4'),(s.w,s.h),interpolation=cv2.INTER_CUBIC);a=a*(1+.045*n[...,None])*.94+np.array((150,132,104))*.06;return Image.fromarray(np.clip(a,0,255).astype('u1'))
RF=(188,70,48);W1_=(228,188,150);GN=(52,112,76);RD=(170,48,38);BL=(56,84,136);YL=(204,160,72);DK=(120,82,60)
def m_oath():
    p=Pic(250,176,seed=3);p.ridge(96,46,(110,146,124));p.cloud(60,34);p.cloud(196,28,.8);p.poly([(0,92),(250,88),(250,176),(0,176)],(168,164,104),None);[p.peach(x,y,h) for x,y,h in((24,122,80),(222,120,84),(66,102,52),(182,100,54))]
    p.poly([(98,112),(152,112),(156,120),(94,120)],(140,44,36));p.poly([(96,120),(154,120),(152,146),(98,146)],(156,52,40));[p.el(x,109,4,3,YL) for x in(108,142)];p.el(125,108,5,5,(120,110,90));[p.line([(125+q,104),(125+q*2,92)],(90,60,50),.6) for q in(-2,0,2)]
    p.man(62,158,74,GN,YL,RF,'green',2.0,1,1);p.man(126,170,56,YL,RD,W1_,'black',.5,1,1);p.man(188,158,74,(62,66,84),RD,DK,'cap',1.0,-1,1);p.poly([(214,150),(236,150),(234,164),(216,164)],(150,140,130));return p.end()
def m_ride():
    p=Pic(250,176,seed=5);p.ridge(84,56,(104,140,126),6);p.ridge(104,30,(140,150,104),4);p.cloud(118,30);p.poly([(0,102),(250,98),(250,176),(0,176)],(186,170,118),None);p.pine(230,126,66);p.pine(14,150,72)
    p.poly([(196,110),(240,108),(236,92),(200,94)],(150,44,38));p.poly([(192,94),(244,92),(218,80)],(60,74,110));p.poly([(200,110),(236,109),(236,130),(200,130)],(184,150,92));[p.el(x,134,10,10,(120,76,50)) or p.el(x,134,3,3,INK) for x in(206,232)];p.horse(170,140,30,(214,206,190),-1);p.flag(156,120,52,(178,60,42),'漢',-1)
    p.rider(98,160,62,(176,58,40),GN,YL,RF,'green',2.2,-1);p.man(30,164,48,BL,RD,W1_,'helm',.4,1,2);p.man(48,170,44,(120,90,60),BL,W1_,'cap',.3,1,1);return p.end()
def m_pass():
    p=Pic(250,176,(190,180,150),7);p.poly([(0,0),(74,0),(88,60),(70,110),(40,150),(0,160)],(116,130,104));p.poly([(250,0),(166,0),(158,56),(182,104),(214,146),(250,158)],(124,128,98));[p.line([(20+i*14,6),(34+i*12,60),(20+i*9,120)],(84,94,78),1.2) for i in range(4)];[p.line([(182+i*16,6),(172+i*18,60),(196+i*13,116)],(90,92,72),1.2) for i in range(4)];p.pine(60,30,34);p.pine(190,34,34);p.poly([(40,150),(74,108),(178,104),(216,148),(250,176),(0,176)],(182,168,120),None)
    [p.flag(x,y,42,c,t) for x,y,c,t in((92,96,(178,60,42),'關'),(152,92,(178,60,42),'漢'))];p.rider(82,152,58,(176,58,40),GN,YL,RF,'green',2.2,1);p.rider(190,166,48,(60,52,52),(150,44,38),YL,W1_,'black',.8,-1,None);p.man(216,172,42,(130,110,80),INK,W1_,'cap',.3,-1,1);p.man(232,168,40,BL,INK,W1_,'cap',.3,-1,1);p.man(126,134,36,BL,RD,W1_,'helm',.3,1,1);return p.end()
def m_doc():
    p=Pic(250,176,(196,176,134),9);p.poly([(0,112),(250,112),(250,176),(0,176)],(160,130,86),None);p.poly([(6,8),(244,8),(210,44),(40,44)],(150,56,42));[p.poly([(20+i*42,44),(50+i*42,44),(35+i*42,62)],[(196,160,80),(64,110,86)][i%2]) for i in range(5)];p.poly([(8,10),(34,44),(24,120),(8,130)],(180,150,96));p.poly([(242,10),(216,44),(226,120),(242,130)],(180,150,96));[p.flag(x,108,56,c,t) for x,c,t in((54,GN,'關'),(196,(178,60,42),'漢'))]
    p.poly([(78,120),(170,120),(176,134),(72,134)],(120,52,36));p.poly([(104,112),(146,112),(148,121),(102,121)],(222,200,150));[p.line([(104+i*7,112),(103+i*7.5,121)],INK,.4) for i in range(7)];p.man(78,150,82,GN,YL,RF,'green',2.2,1,2);p.poly([(94,96),(116,100),(114,107),(92,106)],RF)
    p.man(134,164,58,(214,204,176),INK,W1_,'cap',1.0,-1,2);p.man(180,150,68,(90,70,110),YL,W1_,'black',.6,-1,1);p.man(214,160,62,BL,RD,DK,'helm',.8,-1,0);p.el(112,160,9,4,(190,90,70));return p.end()
def m_flood():
    p=Pic(250,176,(196,190,160),11);p.ridge(70,44,(112,142,122),6);p.cloud(40,26,.8)
    p.poly([(0,70),(250,66),(250,176),(0,176)],(86,128,140),None);[p.line([(x+q*6,y+(3 if q%2 else 0)) for q in range(5)],(212,222,212),.9) for y in range(78,172,9) for x in range((y*7)%30,240,44)]
    p.poly([(170,84),(240,82),(236,66),(174,68)],(160,150,136));[p.poly([(172+i*13,68),(180+i*13,68),(180+i*13,62),(172+i*13,62)],(160,150,136)) for i in range(5)];p.poly([(196,62),(222,62),(216,50),(202,50)],(150,44,38))
    p.poly([(20,128),(150,128),(134,152),(40,152)],(126,78,48));p.poly([(18,124),(152,124),(150,130),(22,130)],(160,104,60));p.line([(92,126),(92,52)],(92,58,40),1.6);p.poly([(94,54),(134,62),(132,110),(94,116)],(216,196,150));p.flag(30,124,60,(178,60,42),'關');p.man(66,128,66,GN,YL,RF,'green',2.2,1,2);p.line([(84,96),(108,40)],(120,52,36),1.2);p.poly([(106,44),(116,26),(124,30),(112,48)],(202,206,200));p.man(118,128,48,BL,RD,DK,'helm',.8,1,1);p.man(42,128,44,(150,120,70),RD,W1_,'helm',.3,1,1)
    for x,y in((186,130),(214,150),(172,158)):p.el(x,y,5,5,W1_);p.poly([(x-6,y-2),(x,y-10),(x+6,y-2)],(150,150,150));p.line([(x-6,y+6),(x-12,y-6)],W1_,2);p.line([(x+6,y+6),(x+12,y-6)],W1_,2)
    return p.end()
for k,f in(('gw0',m_oath),('gw1',m_ride),('gw2',m_pass),('gw3',m_doc),('gw4',m_flood)):put(k,f())
def vert(t,w,h,bg,fg,rim=None,b=3,z=.86): # characters from top to bottom, on a board or on cloth
    im,d=big(w,h,bg);s=X4
    if rim:[d.rectangle([q*s for q in r],fill=rim) for r in((0,0,w,b),(0,h-b,w,h),(0,0,b,h),(w-b,0,w,h))]
    m=h*.03+b;e=(h-2*m)/len(t);[glyph(im,c,w/2*s,(m+e*(i+.5))*s,int(min((w-2*b)*z,e*z)*s),fg) for i,c in enumerate(t)];return small(im)
GO=(214,170,78)
for t in('萬古忠心','千秋義氣'):put('v:'+t,vert(t,30,150,(126,28,22),GO,(196,150,70)))
put('v:光并日月',vert('光并日月',30,150,(126,28,22),GO,(196,150,70)));put('v:仰不愧俯不怍',vert('仰不愧俯不怍',30,170,(126,28,22),GO,(196,150,70)))
for t,c in(('協天大帝',(176,44,34)),('威鎭華夏',(38,62,104))):put('v:'+t,vert(t,64,236,c,(238,222,176),None,2,.80))
def stele(): # head in seal style is left plain; a few lines of the text can be read
    im=stone(100,180,(92,90,88)).resize((400,720),Image.LANCZOS);T='武安王廟碑銘并序惟王忠義之氣亘古長存英靈赫赫在天之上而我東方亦蒙陰隲之功宜其有廟以妥其靈'
    [glyph(im,c,(92-i*24)*4-20,26*4,20*4,(206,200,186)) for i,c in enumerate('四朝御製')];[glyph(im,c,(92-(i//9)*15.5)*4,(52+(i%9)*13.6)*4,11*4,(196,190,176)) for i,c in enumerate(T)];return im.resize((100,180),Image.LANCZOS)
put('v:stele',stele())
for t,w,h in(('顯靈昭德王廟',168,42),('萬古表名',116,40),('先農壇',100,38),('先蠶壇',100,38),('典祀廳',100,38)):
    if 's:'+t not in J:put('s:'+t,names(t,w,h))
for t in('神農氏神位','后稷氏神位','西陵氏神位'):put('v:'+t,vert(t,24,96,(196,166,120),(40,30,26),None,1,.80))
put('v:王位',vert('武安王之神位',24,110,(150,34,26),GO,(200,154,72),2,.8));put('v:春秋',vert('春秋',22,60,(44,66,96),(236,226,200),(230,220,196),1,.8))
cv2.imwrite(P,out,[cv2.IMWRITE_JPEG_QUALITY,95]);J.update(K);json.dump(J,open(ROOT+'/blend/art2.json','w'));cv2.imwrite(WORK+'/m.png',out[3200:])
