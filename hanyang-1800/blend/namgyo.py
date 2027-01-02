# The south road about 1800: the tomb Hyochangmyo of Crown Prince Munhyo with the tomb of his mother, the post station of Cheongpa, the lodge of Itaewon, the animals of the office Jeonsaengseo, the royal tile works Waseo. build(kind, lod). Front of every model is +z.
# Recorded: what stood at the tomb: curved wall, sheep and tigers, pair of posts, stone table, lantern, a pair of civil officials and of horses, a T-shaped hall of three bays with a porch of two bays before it, two stele houses; at the mother's tomb the wall, table, posts, a pair of officials and the stone with its words. Measures of such halls in general: 35.7 by 20.6 feet, two stairs at the east, one at the west. At the tile works: round wooden moulds with cloth, a slab of clay laid round them, paddles, four under tiles or two cover tiles from one cylinder, oxen treading the clay, forty tile makers and four makers of ridge figures, bricks. Black oxen, sheep, goats and pigs for the offerings.
# Guessed: sizes of mounds, stones and walls, colours and furnishing of the hall, shape and size of the kilns, sheds, pens and the bridge.
from salgoji import *
import salgoji as Sl,gyeongbok as Gb,oegwak as Oe,sajik as Sj,pkit as Pk,palace as Pa,utdae as Ut
from gyeongbok import ell as el,cap as cp,chain as ch,bx,su,sculpt
from huwon import pav,runs,rowof
from palace import gable,rough,flush,nb_
from pkit import chwidu,slabs
S3=lambda P:np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1)
GST='#c4bcae';WET_=(EARTH2,'#8a7f72');DRYC=(CLAY,'#c9bba6');FIRED=(CLAY,'#8b8d90')
# ---- the tombs
def mound(m,r,h,z0): # grass mound, a little flattened at the top
    n=40 if not m.lod else 18;k=14 if not m.lod else 6;t=np.linspace(0,1,k+1);a=np.linspace(0,2*PI,n+1);q0=1.22;R=r*np.sin(t*q0)/math.sin(q0);Y=h*(np.cos(t*q0)-math.cos(q0))/(1-math.cos(q0));rg=m.rg;G=np.array([[[R[j]*math.sin(q),Y[j]-.02,z0+R[j]*math.cos(q)] for q in a] for j in range(k+1)]);m.grid(G,G[...,[0,2]]*.7,(EARTH,'#7f9450'),flip=True)
    m.grid(np.array([[[(r+e)*math.sin(q),.0-e*.5+.02,z0+(r+e)*math.cos(q)] for q in a] for e in(0,.55)]),np.array([[[q*2,e] for q in a] for e in(0,.55)]),(EARTH,'#7f9450'),flip=True)
    if not m.lod:
        O=[]
        for _ in range(900):u=math.sqrt(rg.uniform(0,1));q=rg.uniform(0,2*PI);j=u*q0;e=r*math.sin(j)/math.sin(q0);O.append((e*math.sin(q),h*(math.cos(j)-math.cos(q0))/(1-math.cos(q0))-.03,z0+e*math.cos(q)))
        rowof(m,proto(Hu.tuft,'tuft'),O,(.16,.34))
    for s in(.95,.7,.4):w=r*s*.75;m.solid(-w,z0-w,w,z0+w,-1,h*(1-s*s*.8))
def rnd_(m,L,h,lod): # one length of the curved wall: dressed foot stones, round field stones in white mortar, coping of tiles
    rg=m.rg;t=.30;m.box(-L/2-.05,-.5,-t-.04,L/2+.05,.32,t+.04,(GRAN,GST),.03 if not lod else 0,.8);m.box(-L/2,.32,-t,L/2,h,t,(LIME,'#d8cdb8'),0,.9)
    if not lod:
        for s in(1,-1):
            k=0
            for y in np.arange(.50,h-.10,.30):
                O=[(x+rg.normal(0,.02),y+rg.normal(0,.012),s*(t-.03)) for x in np.arange(-L/2+.16+(k%2)*.15,L/2-.08,.31)];k+=1;m.scatter(proto(lambda q:q.lathe([(0,-.05),(.055,-.04),(.085,0),(.055,.04),(0,.05)],(GRAN,'#ffffff'),10),'mstone'),[rotm(0,PI/2,0)*rg.uniform(.95,1.25) for _ in O],O,.1,cols=[lin(rg.choice(['#a89c8c','#95897a','#b5a795','#8e8c86']))*rg.uniform(.85,1.15) for _ in O])
    Hs.cap(m,L+.12,h,.50);m.solid(-L/2-.1,-t-.05,L/2+.1,t+.05,-1,h+.45)
def curved(m,w,d,z0,h): # the wall round three sides, its corners rounded; z0: middle of the back
    R=2.6;P=[]
    def run(x0,z,x1,z1,n):
        for i in range(n):a,b=i/n,(i+1)/n;P.append(((x0+(x1-x0)*a,z+(z1-z)*a),(x0+(x1-x0)*b,z+(z1-z)*b)))
    run(-w/2,z0+d,-w/2,z0+R,2);c=[(-w/2+R-R*math.cos(q),z0+R-R*math.sin(q)) for q in np.linspace(0,PI/2,5)];P+=list(zip(c[:-1],c[1:]));run(-w/2+R,z0,w/2-R,z0,2);c=[(w/2-R+R*math.sin(q),z0+R-R*math.cos(q)) for q in np.linspace(0,PI/2,5)];P+=list(zip(c[:-1],c[1:]));run(w/2,z0+R,w/2,z0+d,2)
    for (x0,za),(x1,zb) in P:L=math.hypot(x1-x0,zb-za);m.push((x0+x1)/2,0,(za+zb)/2,math.atan2(-(zb-za),x1-x0));rnd_(m,L,h,m.lod);m.pop()
def edge(m,w,z,h): # long stones that hold the grave terrace
    x=-w/2;rg=m.rg
    while x<w/2-.05:l=min(rg.uniform(1.5,2.6),w/2-x);l=w/2-x if w/2-x-l<.7 else l;m.push(x+l/2,0,z,rg.normal(0,.004));m.box(-l/2+.008,-h-.35,-.22,l/2-.008,.03,.20,gst(rg,.9,1.08,GST),.03 if not m.lod else 0,.6);m.pop();x+=l
    m.solid(-w/2,z-.2,w/2,z+.2,-2,.03)
def tma(lod):
    m=Mesh(3201,lod);mound(m,3.5,2.45,-1.6);curved(m,13.6,9.6,-7.2,1.55);edge(m,16.,5.0,.55);return m
def tmb(lod):
    m=Mesh(3202,lod);mound(m,2.9,2.05,-1.2);curved(m,10.8,7.6,-5.9,1.35);edge(m,12.6,4.3,.45);return m
def base_(m,w,d,h=.24):m.box(-w/2,-.3,-d/2,w/2,h,d/2,(GRAN,GST),.03 if not m.lod else 0,.6);m.solid(-w/2,-d/2,w/2,d/2,-1,h)
def worn(P,a=.004):return a*np.sin(P[...,0]*31)*np.sin(P[...,1]*27+1)*np.sin(P[...,2]*29)
def msn(lod): # civil official of stone, tablet held before his breast
    m=Mesh(3205,lod);base_(m,.80,.66,.20)
    def f(P):
        q=P-np.array([0,.2,0]);S=S3(q);y=q[...,1];k=1-.20*np.clip(y/1.3,0,1)
        body=np.sqrt((q[...,0]/(.315*k))**2+(q[...,2]/(.235*k))**2)*.235-.235;body=np.maximum(body,np.maximum(-y,y-1.26));body=su(body,el(S,(.16,1.20,-.01),(.16,.13,.15)),k=.10)
        sl=su(cp(S,(.29,1.13,.0),(.31,.84,.10),.105,.11),cp(S,(.31,.84,.10),(.07,.90,.24),.11,.085),k=.05);hang=bx(S,(.185,.62,.215),(.10,.30,.055),.05);belt=np.abs(y-.80)-.02
        head=su(el(q,(0,1.46,.03),(.135,.17,.145)),el(q,(0,1.43,.172),(.022,.035,.022)),el(S,(.055,1.475,.13),(.040,.030,.03)),el(S,(.135,1.46,.01),(.02,.05,.03)),k=.025);nk=cp(q,(0,1.20,0),(0,1.40,.02),.085)
        hat=su(bx(q,(0,1.595,.005),(.145,.055,.150),.05),bx(q,(0,1.69,-.05),(.130,.085,.085),.05),ch(S,[(.10,1.60,-.14),(.22,1.585,-.17),(.27,1.50,-.18)],.020,.022),k=.02);rim=su(el(S,(.056,1.487,.148),(.034,.014,.018)),el(S,(.056,1.522,.150),(.045,.011,.018)),el(q,(0,1.385,.160),(.045,.012,.015)),cp(q,(0,1.35,.14),(0,1.22,.17),.045,.018),k=.006);tab=bx(q,(0,1.06,.285),(.035,.21,.014),.012);hands=el(q,(0,.91,.27),(.085,.055,.05))
        fold=.008*np.sin(q[...,0]*42)*np.clip((.75-y)/.3,0,1);d=su(body+fold,sl,k=.05);d=su(d,hang,k=.03);d=su(d,nk,head,k=.04);d=su(d,hat,rim,tab,hands,k=.012);return d+worn(P)
    sculpt(m,f,(-.52,.12,-.40),(.52,2.08,.46),.021,(GRAN,GST));m.solid(-.34,-.28,.34,.32,-1,2.);return m
def msm(lod): # horse of stone; the block under its belly is left standing
    m=Mesh(3206,lod);base_(m,.66,1.36,.16)
    def f(P):
        q=P-np.array([0,.16,0]);S=S3(q);body=su(el(q,(0,.66,-.06),(.20,.20,.48)),el(q,(0,.69,.28),(.185,.22,.22)),el(q,(0,.70,-.38),(.20,.20,.20)),k=.10);nk=su(cp(q,(0,.78,.36),(0,1.10,.55),.145,.10),k=.1);hd=su(el(q,(0,1.13,.58),(.085,.105,.115)),el(S,(.035,1.06,.60),(.055,.085,.085)),cp(q,(0,1.08,.62),(0,.96,.775),.078,.062),el(q,(0,.945,.79),(.062,.058,.055)),el(S,(.05,1.255,.53),(.020,.055,.024)),k=.035);hd=su(hd,el(S,(.078,1.145,.625),(.018,.022,.030)),k=.008);hd=np.maximum(hd,-el(S,(.040,.965,.838),(.014,.012,.02)));hd=np.maximum(hd,-el(q,(0,.918,.84),(.075,.006,.06)))
        leg=np.minimum(ch(S,[(.12,.55,.34),(.125,.30,.36),(.125,.04,.36)],.085,.055),ch(S,[(.13,.60,-.42),(.14,.30,-.50),(.13,.04,-.46)],.10,.055));slab=bx(q,(0,.24,-.05),(.10,.26,.44),.03)+.01*np.sin(q[...,2]*16)*np.sin(q[...,1]*14);tail=ch(q,[(0,.80,-.56),(0,.55,-.63),(0,.25,-.60)],.05,.04);mane=ch(q,[(0,1.24,.54),(0,1.13,.42),(0,.98,.31),(0,.86,.20)],.040,.038)+.008*np.sin(q[...,1]*55)
        d=su(body,nk,k=.09);d=su(d,hd,mane,k=.03);d=su(d,leg,k=.05);d=su(d,slab,tail,k=.015);return d+worn(P)
    sculpt(m,f,(-.32,.10,-.78),(.32,1.56,1.0),.022,(GRAN,GST));m.solid(-.25,-.66,.25,.8,-1,1.2);return m
def syg(lod): # sheep of stone with its curled horns, standing; grass carved on the block beneath
    m=Mesh(3207,lod);base_(m,.60,1.16,.14)
    def f(P):
        q=P-np.array([0,.14,0]);S=S3(q);body=su(el(q,(0,.50,-.08),(.20,.205,.42)),el(q,(0,.52,.22),(.18,.20,.18)),k=.08);hd=su(cp(q,(0,.58,.30),(0,.76,.46),.13,.10),el(q,(0,.79,.46),(.085,.095,.11)),cp(q,(0,.76,.50),(0,.68,.625),.078,.055),el(S,(.030,.70,.52),(.045,.055,.075)),k=.045);hd=su(hd,el(S,(.074,.80,.515),(.018,.020,.026)),k=.008);hd=np.maximum(hd,-el(q,(0,.650,.68),(.07,.006,.05)));hd=np.maximum(hd,-el(S,(.026,.695,.682),(.012,.010,.02)));horn=ch(S,[(.06,.89,.45),(.15,.90,.38),(.185,.78,.36),(.155,.69,.45),(.14,.74,.53)],.045,.022);ear=el(S,(.15,.75,.44),(.05,.02,.03))
        leg=np.minimum(ch(S,[(.11,.40,.26),(.115,.03,.28)],.062,.048),ch(S,[(.115,.42,-.34),(.12,.03,-.36)],.075,.048));slab=bx(q,(0,.17,-.05),(.085,.20,.34),.03)+.012*np.sin(q[...,2]*26)*np.sin(q[...,1]*9);wool=.006*np.sin(q[...,2]*38)*np.sin(q[...,1]*36+q[...,0]*20)*np.clip((q[...,1]-.30)/.1,0,1)*(q[...,2]<.34)
        d=su(body+wool,hd,k=.06);d=su(d,leg,k=.04);d=su(d,horn,ear,slab,cp(q,(0,.56,-.48),(0,.34,-.52),.05),k=.014);return d+worn(P,.003)
    sculpt(m,f,(-.30,.08,-.66),(.30,1.14,.80),.020,(GRAN,GST));m.solid(-.25,-.56,.25,.7,-1,1.);return m
def shr(lod): # tiger of stone, sitting upright
    m=Mesh(3208,lod);base_(m,.64,.96,.14)
    def f(P):
        q=P-np.array([0,.14,0]);S=S3(q);body=su(cp(q,(0,.26,-.20),(0,.62,.10),.235,.185),el(S,(.17,.18,-.22),(.13,.17,.22)),k=.10);hd=su(el(q,(0,.89,.16),(.185,.165,.175)),el(q,(0,.825,.31),(.105,.075,.085)),el(S,(.05,.845,.345),(.055,.045,.05)),k=.05);ear=el(S,(.145,1.045,.13),(.062,.062,.030));eye=su(el(S,(.075,.925,.312),(.036,.030,.022)),el(S,(.082,.972,.300),(.060,.016,.024)),el(S,(.165,.85,.19),(.03,.07,.06)),k=.006);nose=el(q,(0,.875,.39),(.035,.022,.02));m_=el(q,(0,.79,.39),(.085,.010,.06))
        leg=su(ch(S,[(.13,.56,.16),(.135,.28,.27),(.13,.05,.29)],.085,.060),el(S,(.13,.045,.36),(.075,.05,.09)),k=.04);hind=el(S,(.22,.05,.04),(.075,.055,.14));tail=ch(q,[(0,.12,-.44),(.16,.20,-.46),(.24,.42,-.34),(.20,.56,-.20)],.045,.035)
        st=.009*np.sin(q[...,1]*36+np.abs(q[...,0])*16)*(q[...,2]<.14);d=su(body+st,hd,k=.08);d=su(d,leg,hind,k=.035);d=su(d,ear,eye,nose,tail,k=.014);return np.maximum(d,-m_)+worn(P,.003)
    sculpt(m,f,(-.36,.08,-.56),(.36,1.28,.54),.020,(GRAN,GST));m.solid(-.28,-.46,.28,.46,-1,1.2);return m
def mjs(lod): # eight-sided post with a bud on top; a small beast climbs its side
    m=Mesh(3209,lod);g=(GRAN,GST);n=8;m.lathe([(0,.44),(.34,.44),(.40,.34),(.40,.18),(.47,.14),(.47,-.3)],g,n);m.lathe([(0,1.92),(.145,1.92),(.165,1.2),(.165,.44)],g,n);m.lathe([(.0,2.02),(.20,2.02),(.23,1.97),(.20,1.90),(.10,1.90)],g,n_(m,16,8));m.lathe([(0,2.46),(.05,2.40),(.125,2.24),(.14,2.14),(.09,2.03),(.0,2.02)],g,n_(m,16,8))
    if not lod:sculpt(m,lambda P:su(cp(P,(0,1.20,.175),(0,1.42,.185),.040,.034),el(P,(0,1.47,.20),(.034,.036,.045)),cp(P,(0,1.20,.18),(.03,1.08,.185),.018,.01),k=.02),(-.09,1.02,.10),(.09,1.56,.28),.012,g)
    m.solid(-.4,-.4,.4,.4,-1,2.2);return m
def hys(lod): # stone table for the spirit, on four drums with faces of beasts
    m=Mesh(3210,lod);g=(GRAN,'#cac2b4');m.box(-1.28,.34,-.80,1.28,.70,.80,g,.035 if not lod else 0,.7);m.box(-1.36,-.25,-.90,1.36,.05,.90,(GRAN,GST),.03 if not lod else 0,.7)
    for x in(-.95,.95):
        for z in(-.52,.52):m.lathe([(0,.36),(.17,.36),(.235,.25),(.235,.13),(.17,.03),(0,.03)],g,n_(m,16,8),x,0,z)
    m.solid(-1.3,-.82,1.3,.82,-1,.70);return m
def jmd(lod): # lantern of stone: foot, eight-sided shaft, fire chamber open on four sides, roof with a bud
    m=Mesh(3211,lod);g=(GRAN,GST);n=8;m.lathe([(0,.66),(.30,.66),(.38,.60),(.32,.50),(.23,.44),(.23,.26),(.34,.20),(.42,.10),(.45,-.3)],g,n);m.lathe([(0,.80),(.34,.80),(.38,.74),(.30,.66)],g,n)
    for a in range(4):q=a*PI/2+PI/4;m.push(.235*math.sin(q),0,.235*math.cos(q),q);m.box(-.10,.79,-.06,.10,1.26,.055,g,.01 if not lod else 0,.5);m.pop()
    m.box(-.15,.80,-.15,.15,.82,.15,(STONE,'#3c3832'),0);m.lathe([(0,1.80),(.03,1.78),(.075,1.70),(.05,1.62),(.11,1.58),(.26,1.46),(.50,1.33),(.50,1.27),(.28,1.24),(0,1.24)],g,n);m.solid(-.4,-.4,.4,.4,-1,1.7);return m
def words(m,rows,cw,hw,y1,z,sz,c=(GRAN,'#4a443c')): # columns of carved characters from right to left
    n=len(rows)
    for i,t in enumerate(rows):runs(m,t,((n-1)/2-i)*cw,y1-len(t)*sz*.525,sz,z=z,col=c,vert=True,n=30)
def psk(lod): # the stone at the mother's tomb
    m=Mesh(3212,lod);g=(GRAN,GST);m.box(-.62,-.3,-.44,.62,.34,.44,g,.05 if not lod else 0,.6);m.box(-.30,.34,-.105,.30,1.72,.105,(GRAN,'#a9a59c'),.015 if not lod else 0,.5);m.lathe([(0,2.10),(.06,2.06),(.10,1.98),(.0,1.96)],g,10);m.box(-.44,1.72,-.24,.44,1.84,.24,g,.03 if not lod else 0,.5);m.lathe([(0,2.0),(.10,1.99),(.34,1.86),(.46,1.80),(.46,1.76),(0,1.76)],g,4,0,0,0) if 0 else m.box(-.34,1.84,-.17,.34,1.94,.17,g,.05 if not lod else 0,.5)
    words(m,['宜嬪昌寧','成氏之墓'],.235,0,1.62,.1062,.235);m.solid(-.6,-.42,.6,.42,-1,1.95);return m
def stele(m,rows,title=None): # marble slab on a block, a roof of stone over it
    g=(GRAN,GST);m.box(-.72,.5,-.46,.72,.98,.46,g,.05 if not m.lod else 0,.6);m.box(-.44,.98,-.15,.44,2.72,.15,(GRAN,'#b4b2ac'),.02 if not m.lod else 0,.6);m.box(-.60,2.72,-.30,.60,2.86,.30,g,.03 if not m.lod else 0,.5);m.box(-.46,2.86,-.20,.46,3.0,.20,g,.06 if not m.lod else 0,.5);m.solid(-.7,-.45,.7,.45,-1,2.9)
    if m.lod:return
    if title:words(m,title,.21,0,2.62,.1512,.19);rg=m.rg;O=[(x,y,.1513) for x in np.linspace(-.36,.36,14) for y in np.arange(2.0,1.08,-.048) if rg.random()<.93];m.scatter(proto(lambda q:[q.box(-.012,y-.0022,0,.012,y+.0022,.0006,(GRAN,'#ffffff'),0) for y in(-.011,0,.011)]+[q.box(-.002,-.016,0,.002,.016,.0006,(GRAN,'#ffffff'),0)],'mark'),[np.eye(3)*rg.uniform(.8,1.1) for _ in O],O,.05,cols=[lin('#5a544c')]*len(O))
    else:words(m,rows,.30,0,2.60,.1512,.27)
def bgk(lod,seed,big): # stele house: one bay, red bars above a low wall, hip-and-gable roof
    m=pav(lod,seed,[-1.5,1.5],[-1.5,1.5],t=.5,b=.53,hc=3.0,r=.135,st=lambda s,i:dict(style='bars',low=.45),out=.70,figs=0,hr=1.6,big=.62,ov=1.1,steps=(('F',0,1.3),),boards=[],ceil=True)
    stele(m,['朝鮮國文孝世子','孝昌墓'] if not big else None,['文孝世子','孝昌墓','神道碑銘'] if big else None);return m
def jjg(lod): # the hall for offerings, in the form of the letter T: three bays by two, before them a porch one bay wide and two deep
    X=[-4.95,-1.83,1.83,4.95];Z=[-2.85,0,2.85];t=.92;b=.96;hc=2.95;m=Mesh(3221,lod);rg=m.rg;D_=5.0;px=2.95
    for x0,x1,z0,z1,sk in((-6.05,6.05,-3.95,3.95,''),(-px,px,3.95,3.95+D_,'b')):tier(m,x0,x1,z0,z1,t,0,rg,skip=sk,cap=.20);slabs(m,x0+.36,z0+.36 if not sk else z0-.4,x1-.36,z1-.36,t,rg,.45,col='#8f8f8c')
    def st(s,i):
        if s=='F':return dict(style='door',nl=4 if i==1 else 4,open_=.95 if i==1 else 0,kind='diag',low=.5,tr=0)
        return dict(style='wall')
    def furn(m,X,Z,b):
        y=b+.012;Na.pscreen(m,0,-2.1,y,['obong'],.0,1.) if 0 else None;m.box(-1.25,y,-2.35,1.25,y+.42,-1.35,(FINE,'#7a2418'),.02,.6);m.box(-1.15,y+.42,-2.25,1.15,y+.47,-1.45,(CLOTH,'#b48a34'),.01,.5) # seat of the spirit
        J.table(m,0,-.55,y,2.3,.80,.82,'#1f1512');J.table(m,0,.62,y,.62,.42,.62,'#7a2418');m.lathe([(0,.0),(.07,0),(.10,.04),(.11,.12),(.08,.15),(0,.14)],(BRONZE,'#8a7240'),n_(m,16,8),0,y+.64,.62)
        for s in(1,-1):Na.candle(m,s*1.5,.5,y,1.05)
        if not m.lod:
            for i in range(6):m.lathe([(0,0),(.05,0),(.045,.05),(.10,.07),(.105,.085),(0,.08)],(BRONZE,'#9a7c3c'),12,-.85+.34*i,y+.84,-.45)
            for i in range(4):m.lathe([(0,0),(.05,0),(.045,.05),(.10,.07),(.105,.085),(0,.08)],(BRONZE,'#9a7c3c'),12,-.55+.36*i,y+.84,-.75)
            Mk.matg(m,-1.3,1.3,1.1,2.1,y)
    pav(lod,3221,X,Z,t,b,hc,.17,st,'gab',out=1.1,ov=1.3,steps=(),boards=[],ceil=True,furn=furn,ground=False,m=m)
    # the porch: open, its roof runs into the slope of the hall's
    Xp=[-1.83,1.83];Zp=[2.85+2.55,2.85+5.1];yc=b+hc;r=.165;RC=(PAINT,'#a8392a');GB=(PAINT,'#3f8474')
    for z in Zp:
        for x in Xp:Pk.column(m,x,z,t,yc,r,base=True,head=1);m.solid(x-r,z-r,x+r,z+r,-1,yc)
    for x in Xp:
        for z0,z1 in((2.85+.16,Zp[0]-.12),(Zp[0]+.12,Zp[1]-.12)):Pk.beamz(m,z0,z1,yc-.18,x,.34,.17,'beam')
    Pk.beamx(m,Xp[0]+.12,Xp[1]-.12,yc-.18,Zp[1],.34,.17,'beam');Pk.beamx(m,Xp[0]+.12,Xp[1]-.12,yc-.18,Zp[0],.30,.17,'beam2')
    L=Zp[1]-1.0;m.push(0,0,1.0+L/2,-PI/2);yax=yc+.34;[m.tube([[-L/2+1.9,yax,z],[L/2+.5,yax,z]],.12,(PAINT,'#3f8474'),n_(m,12,6)) for z in(-1.83,1.83)];[m.box(-L/2+1.9,yc,z-.05,L/2+.2,yax-.08,z+.05,RC,.01 if not lod else 0,.6,ax=0) for z in(-1.83,1.83)];gable(m,L,3.66,yax,1.08,.65,(0,1),slope=.62);m.pop()
    m.push(0,0,Zp[1]);m.poly([(-1.83,yc),(1.83,yc),(1.83,yc+.34),(.12,yc+1.42),(-.12,yc+1.42),(-1.83,yc+.34)],.05,RC,0);m.pop()
    if not lod:Pk.coffers(m,Xp[0]+.1,2.95,Xp[1]-.1,Zp[1]-.1,yc+.12,.52) if hasattr(Pk,'coffers') else None
    else:m.quad([Xp[0],yc+.1,2.85],[Xp[1],yc+.1,2.85],[Xp[1],yc+.1,Zp[1]],[Xp[0],yc+.1,Zp[1]],(PAINT,'#2a4a3c'),seg=4)
    # stairs: two at the east, the one for the spirit with its side stones, one at the west
    for s,z,w,c in((1,3.95+1.35,1.5,True),(1,3.95+3.5,1.2,False),(-1,3.95+2.6,1.2,False)):
        m.push(0,0,0,s*PI/2);m.push(-s*z,0,px);stairs(m,w,t,0,rg,n=4,cheek=c)
        if c and not lod:[(m.tube([[q*(w/2+.13)-.09,.30,1.42],[q*(w/2+.13)-.07,.30,1.42],[q*(w/2+.13)+.07,.30,1.42],[q*(w/2+.13)+.09,.30,1.42]],[.25,.29,.29,.25],(GRAN,GST),20)) for q in(1,-1)]
        m.pop();m.pop()
    m.floor(-px,3.9,px,3.95+D_,t);m.floor(-6.05,-3.95,6.05,3.95,t);return m
# ---- beasts for the offerings
def coat(m,k,f): # new colour for everything made since part k
    for i in range(k,len(m.c)):c=np.asarray(m.c[i],float).copy();c[:,:3]=f(c[:,:3],np.asarray(m.p[i]));m.c[i]=c
def oxk(lod,s=1.,seed=3231): # black ox for the altar, without a load
    m=Nd.ox(lod,seed,None);coat(m,0,lambda c,P:c.mean(1,keepdims=True)*np.array([.17,.155,.15])/.55+.010)
    for p in m.p:p[:]=np.asarray(p)*s
    return m
def oxn(lod):m=Nd.ox(lod,3233,None);coat(m,0,lambda c,P:np.clip(c*np.array([.60,.56,.54]),0,1)+.004);return m # darker than the cart oxen: wet with clay
def shp(lod,low=0,seed=3235): # sheep, its fleece not long after shearing
    m=Mesh(seed,lod);z1,y1=(.60,.20) if low else (.66,.66);A=(0,.60,.34);B=(0,.34 if low else .80,.50 if low else .50)
    def f(P):
        S=S3(P);body=su(el(P,(0,.55,-.06),(.20,.215,.40)),el(P,(0,.57,.22),(.175,.20,.20)),k=.08);wool=.011*np.sin(P[...,2]*46+P[...,1]*17)*np.sin(P[...,1]*50)*np.sin(P[...,0]*44+1);nk=cp(P,A,B,.125,.095)
        leg=np.minimum(ch(S,[(.11,.42,.25),(.11,.22,.27),(.11,.02,.26)],.055,.028),ch(S,[(.115,.44,-.30),(.12,.22,-.36),(.115,.02,-.32)],.07,.028));return su(su(su(body,nk,k=.08)+wool,leg,k=.03),el(P,(0,.50,-.47),(.085,.13,.07)),k=.03)
    k=len(m.p);sculpt(m,f,(-.27,-.0,-.60),(.27,1.0,.72),.024,(HANJI,'#cdbf9f'));coat(m,k,lambda c,P:c*(1-.35*np.clip((.34-P[:,1])/.15,0,1))[:,None]*(1+.10*np.sin(P[:,2]*21+P[:,1]*9))[:,None]);k=len(m.p)
    b=np.array(B);e=np.array([0,y1,z1+.10]);sculpt(m,lambda P:su(el(P,b+[0,.012,.03],(.080,.088,.105)),cp(P,b+[0,.005,.05],b*.22+e*.78,.070,.040),el(S3(P),b*.72+e*.28+np.array([.022,-.035,.0]),(.045,.055,.07)),el(S3(P),(.115,b[1]+.02,b[2]-.01),(.06,.022,.032)),k=.03),tuple(np.minimum(b,e)-.20),tuple(np.maximum(b,e)+.20),.016,(HANJI,'#a8977a'))
    if not lod:[m.lathe([(0,-.010),(.010,0),(0,.010)],(GLAZE,'#14100c'),7,s*.070,b[1]*.80+e[1]*.20+.040,b[2]*.80+e[2]*.20+.02) for s in(1,-1)]
    m.solid(-.22,-.5,.22,.7,-.3,.9);return m
def gtk(lod): # black goat, horns bent back, beard
    m=Mesh(3237,lod)
    def f(P):
        S=S3(P);body=su(el(P,(0,.50,-.06),(.155,.18,.36)),el(P,(0,.53,.20),(.14,.175,.17)),k=.08);nk=cp(P,(0,.58,.28),(0,.80,.42),.095,.07);hd=su(el(P,(0,.835,.43),(.066,.075,.09)),cp(P,(0,.81,.47),(0,.72,.585),.058,.042),k=.04);horn=ch(S,[(.035,.89,.40),(.055,.99,.34),(.075,1.03,.25)],.026,.017);ear=el(S,(.105,.82,.39),(.055,.018,.028));beard=cp(P,(0,.67,.57),(0,.55,.56),.022,.005)
        leg=np.minimum(ch(S,[(.09,.40,.22),(.09,.20,.24),(.09,.02,.23)],.048,.024),ch(S,[(.095,.42,-.28),(.10,.22,-.33),(.095,.02,-.29)],.06,.024));d=su(body,nk,k=.08);d=su(d,hd,k=.04);return su(su(d,leg,k=.03),horn,ear,beard,cp(P,(0,.60,-.38),(0,.68,-.47),.03,.014),k=.012)
    k=len(m.p);sculpt(m,f,(-.22,-.0,-.54),(.22,1.10,.72),.017,(HANJI,'#2b2724'));coat(m,k,lambda c,P:np.where((P[:,1]>.905)[:,None],np.array([.16,.13,.10]),c*(1+.5*np.sin(P[:,2]*24+P[:,1]*13)*np.sin(P[:,1]*31))[:,None]))
    if not lod:[m.lathe([(0,-.009),(.011,0),(0,.009)],(GLAZE,'#b08a3a'),7,s*.060,.845,.475) for s in(1,-1)]
    m.solid(-.18,-.45,.18,.65,-.3,.9);return m
def pgk(lod):m=Mesh(3239,lod);Mk.pigw(m);m.solid(-.2,-.45,.2,.65,-.3,.6);return m
def pgl(lod): # sow lying on her side with her young
    m=Mesh(3240,lod);B=(HANJI,'#2a2422');sculpt(m,lambda P:su(el(P,(0,.17,0),(.24,.17,.44)),el(P,(.02,.16,.46),(.12,.12,.19)),cp(P,(.03,.14,.58),(.04,.12,.68),.055,.045),cp(P,(.20,.10,.26),(.42,.05,.30),.05,.03),cp(P,(.20,.10,-.28),(.42,.05,-.22),.06,.03),el(P,(-.08,.25,.42),(.05,.05,.02)),k=.05),(-.30,-.02,-.50),(.50,.42,.78),.024,B)
    def young(q):sculpt(q,lambda P:su(el(P,(0,.075,0),(.05,.06,.12)),el(P,(0,.08,.13),(.035,.038,.06)),cp(S3(P),(.03,.05,.07),(.03,.0,.07),.014),cp(S3(P),(.03,.05,-.08),(.03,.0,-.08),.014),k=.02),(-.08,-.01,-.15),(.08,.16,.22),.013,(HANJI,'#ffffff'))
    O=[(.36+.02*(i%2),0,-.24+.11*i) for i in range(5)];m.scatter(proto(young,'pigling'),[rotm(-PI/2+.15*(i%3-1)) for i in range(5)],O,.1,cols=[lin('#3a312c')]*5);m.solid(-.25,-.45,.45,.7,-.3,.4);return m
def pfn(lod,L=5.,gate=False): # fence of the pens: posts with three poles, lashed
    m=Mesh(3241+int(L)+gate,lod);rg=m.rg;W=(WOOD,'#9a8468');n=max(1,round(L/2.5))
    for i in range(n+1):x=-L/2+L*i/n;m.tube([[x,-.6,0],[x+rg.normal(0,.02),1.28+rg.normal(0,.04),0]],.065,W,n_(m,9,5))
    for y in(.38,.76,1.12):
        if gate:m.push(-L/2,0,.05,-1.15);m.tube([[.06,y,0],[L-.1,y+.02,0]],.04,W,n_(m,8,5));m.pop()
        else:m.tube([[-L/2-.15,y+rg.normal(0,.03),.07],[0,y+rg.normal(0,.03),.075],[L/2+.15,y+rg.normal(0,.03),.07]],[.05,.045,.042],W,n_(m,8,5))
    if gate:m.push(-L/2,0,.05,-1.15);[m.tube([[x,.25,.05],[x,1.25,.05]],.045,W,n_(m,8,5)) for x in(.1,L-.15)];m.solid(0,-.08,L,.1,-1,1.2);m.pop()
    else:m.solid(-L/2,-.08,L/2,.12,-1,1.25)
    return m
def psd(lod): # open shed in the pen: posts, a straw roof, mats at the back, a trough made of a hollowed trunk, litter
    m=Mesh(3245,lod);rg=m.rg;Ga.shed(m,7.8,3.4,2.15,1.15);m.box(-3.3,.28,.55,3.3,.62,1.05,(PLANK,'#8a7252'),.05 if not lod else 0,.7,ax=0);m.box(-3.2,.60,.62,3.2,.655,.98,(MAT,'#b8a660'),.02 if not lod else 0,.3);[m.box(x-.12,0,.58,x+.12,.30,1.02,(PLANK,'#7a6448'),.01) for x in(-2.8,0,2.8)];m.solid(-3.3,.5,3.3,1.1,-1,.7)
    if not lod:Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.uniform(-3.6,3.6),.03,rg.uniform(-1.5,.5)) for _ in range(160)]+[(rg.uniform(-3.1,3.1),.67,rg.uniform(.65,.95)) for _ in range(70)],lambda i:rotm(rg.uniform(0,6.28)),(.9,1.5),['#cdb878','#b0a060','#a89858'])
    m.quad([-3.8,.012,.5],[3.8,.012,.5],[3.8,.012,-1.65],[-3.8,.012,-1.65],(EARTH2,'#9a8a5c'),seg=.8);return m
# ---- tile works
def tcyl(q): # fresh cylinder of clay as it comes from the mould, scored for splitting
    q.lathe([(.150,.36),(.128,.36),(.136,0),(.158,0),(.150,.36)],(EARTHW,'#ffffff'),14);[q.box(math.cos(a)*.1555-.003,.01,math.sin(a)*.1555-.003,math.cos(a)*.1555+.003,.35,math.sin(a)*.1555+.003,(STONE,'#8a8078'),0) for a in np.arange(4)*PI/2]
def utile(q,n=7,M=CLAY): # under tile, one quarter of a cylinder, standing on its edge
    a=np.linspace(-PI/4,PI/4,n);P=lambda r,y:np.array([[r*math.sin(t),y,r*math.cos(t)-.17] for t in a])
    for r,f in((.20,0),(.185,1)):G=np.stack([P(r,0),P(r,.34)],1);q.grid(G,np.stack([np.stack([a*.2,a*0],-1),np.stack([a*.2,a*0+.34],-1)],1),(M,'#ffffff'),flip=bool(1-f))
    G=np.stack([P(.185,.34),P(.20,.34)],1);q.grid(G,G[...,[0,2]],(M,'#ffffff'))
def cylrow(m,O,wet=0):
    c=['#8f8375','#97897a','#877c70'] if wet else ['#b6a78f','#c0b19a','#a89a84'];rg=m.rg;m.scatter(proto(tcyl,'tcyl'),[rotm(rg.uniform(0,6.28))*rg.uniform(.97,1.03) for _ in O],O,.06,cols=[lin(c[int(rg.integers(3))])*rg.uniform(.92,1.08) for _ in O])
def tlw(lod,seed=3251,wet=0): # drying ground, 6 by 8 metres: cylinders in rows on sand, a way left between every four
    m=Mesh(seed,lod);rg=m.rg;m.quad([-3.1,.015,4.1],[3.1,.015,4.1],[3.1,.015,-4.1],[-3.1,.015,-4.1],(EARTH2,'#b3a07c'),seg=.8);O=[]
    for i in range(12):
        for j in range(19):
            if rg.random()<.035:continue
            O.append((-2.72+i*.42+(i//4)*.42+rg.normal(0,.012),.015,-3.8+j*.42+rg.normal(0,.014)))
    if lod:[m.box(x-.15,0,-4,x+.15,.33,4,(EARTHW,'#b6a78f'),0,.4) for x in(-2.3,-.2,1.9)];[m.box(x-.60,0,-3.95,x+.60,.345,3.95,(EARTHW,'#b6a78f'),0,.42) for x in(-2.09,.01,2.11)]
    else:cylrow(m,O,wet)
    for x in(-2.09,.01,2.11):m.solid(x-.75,-3.95,x+.75,3.95,-1,.4)
    return m
def splitp(m,O):rg=m.rg;m.scatter(proto(utile,'utile'),[rotm(rg.normal(0,.05)) for _ in O],O,.10,cols=[lin(rg.choice(['#74777b','#82858a','#6a6c70','#8d8c88'])) for _ in O])
def tls(lod,L=4.2): # finished tiles on edge, three layers high, ready for the carts
    m=Mesh(3255,lod);rg=m.rg;W=3
    if lod:m.box(-L/2,0,-.55,L/2,1.04,.55,(CLAY,'#7c7f84'),0,.35)
    else:splitp(m,[(-L/2+.2+k*.37+rg.normal(0,.01),y*.345,-.52+i*.055) for y in range(W) for k in range(int(L/.37)) for i in range(20) if not(y==2 and (k<1 or i<3+k%2))])
    m.solid(-L/2,-.58,L/2,.58,-1,1.);return m
def brk(lod): # grey bricks, stacked with gaps
    m=Mesh(3257,lod);rg=m.rg
    if lod:m.box(-1.3,0,-.6,1.3,1.1,.6,(CLAY,'#7f8082'),0,.3);m.solid(-1.3,-.6,1.3,.6,-1,1.1);return m
    g=proto(lambda q:q.box(-.145,0,-.070,.145,.062,.070,(CLAY,'#ffffff'),.004,.3),'gbrick');O=[];R=[]
    for y in range(17):
        for i in range(8 if y%2 else 16):
            for k in range(7 if y%2 else 4):
                if y>13 and i>(4 if y%2 else 9)+k%2:continue
                x,z=((-1.15+i*.33),-.51+k*.17) if y%2 else (-1.22+i*.163,-.45+k*.30);O.append((x+rg.normal(0,.006),y*.064,z+rg.normal(0,.006)));R.append(rotm((0 if y%2 else PI/2)+rg.normal(0,.02)))
    m.scatter(g,R,O,.12,cols=[lin('#85878a')*rg.uniform(.85,1.15) for _ in O]);m.solid(-1.3,-.6,1.3,.6,-1,1.1);return m
def cpt(lod): # clay pit: a ring of thrown-up clay, mud trodden soft, water in the hoof marks. The oxen stand in it as models of their own
    m=Mesh(3261,lod);rg=m.rg;n=56 if not lod else 20;k=26 if not lod else 9;u=np.linspace(0,1,k+1);a=np.linspace(0,2*PI,n+1);G=np.zeros((k+1,n+1,3));H=rg.normal(0,1,(k+1,n+1));H[:,-1]=H[:,0]
    B=rg.normal(0,1,(48,48));import cv2;B=cv2.GaussianBlur(B,(0,0),.9);B/=B.std();NO=lambda x,z:float(B[int((z+6)*4)%48,int((x+6)*4)%48])
    for i,r in enumerate(u):
        for j,q in enumerate(a):w=1+.05*math.sin(3*q+1)+.03*math.sin(5*q);R=r*w;rim=.36*math.exp(-((r-.88)/.075)**2)*(1+.35*math.sin(7*q)+.2*math.sin(13*q+2));G[i,j]=[5.0*R*math.sin(q),.035+rim+(.034*NO(R*5*math.sin(q),R*3.9*math.cos(q))*min(1,(.84-r)*9) if r<.84 else .05*NO(R*5*math.sin(q),R*3.9*math.cos(q))*(r<.97))-.14*max(0,(r-.95)/.05),3.9*R*math.cos(q)]
    G[:,-1]=G[:,0];m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#7d6a52'),flip=True);m.grid(np.array([[[3.9*q*math.sin(e),.020,3.05*q*math.cos(e)] for e in np.linspace(0,2*PI,25)] for q in(0,1)]),np.zeros((2,25,2)),(GLAZE,'#6a563e'),flip=True)
    if not lod:
        O=[(4.4*math.sin(q)*rg.uniform(.95,1.05),.26,3.45*math.cos(q)*rg.uniform(.95,1.05)) for q in rg.uniform(0,6.28,30)];m.scatter(proto(lambda q:sculpt(q,lambda P:el(P,(0,0,0),(.14,.09,.12))+.018*np.sin(P[...,0]*29+1)*np.sin(P[...,1]*33)*np.sin(P[...,2]*27+2),(-.2,-.15,-.2),(.2,.15,.2),.045,(EARTH2,'#ffffff')),'clod'),[rotm(rg.uniform(0,6),rg.uniform(0,3))*rg.uniform(.6,1.5) for _ in O],O,.15,cols=[lin('#85725a')]*len(O))
    return m
def clh(lod): # clay as it was dug, spades stuck in it, carrying frame and baskets
    m=Mesh(3263,lod);rg=m.rg;n=n_(m,26,10);m.lathe([(2.0,-.05),(1.75,.25),(1.25,.72),(.62,1.05),(0,1.16)],(EARTH2,'#8a745a'),n,0,0,0,wob=.10);m.lathe([(1.1,-.05),(.95,.2),(.5,.5),(0,.6)],(EARTH2,'#94805f'),n,1.9,0,.5,wob=.12)
    for x,z,a in((.9,.9,.4),(-.5,1.25,-.3)):m.push(x,.35,z,a,-.35);m.tube([[0,.0,0],[0,1.25,0]],.02,(WOOD,'#b09870'),n_(m,7,4));m.box(-.11,-.28,-.012,.11,.06,.012,(STONE,'#4a4644'),.006);m.pop()
    m.solid(-1.5,-1.5,1.5,1.5,-1,1.);return m
def drum(m,x,z,y,clay=0,a=0): # the round mould on its turning block: staves tied side by side, a cloth over them, the slab of clay laid round
    w=(PLANK,'#b0905e');m.lathe([(0,.30),(.26,.30),(.26,.24),(.09,.22),(.11,.0),(0,0)],w,n_(m,16,8),x,y,z);m.lathe([(0,.80),(.125,.80),(.140,.30),(0,.30)],w,n_(m,18,8),x,y,z);m.box(x-.20,y+.80,z-.018,x+.20,y+.84,z+.018,w,.008)
    if clay:m.lathe([(.131,.72),(.158,.72),(.172,.32),(.144,.32)],(EARTHW,'#8c8072'),n_(m,18,8),x,y,z)
    else:m.lathe([(.128,.78),(.134,.78),(.149,.31),(.143,.31)],(CLOTH,'#c8bda6'),n_(m,18,8),x,y,z)
def wallc(m,x,z,a,L=1.5,h=1.0): # block of beaten clay, from which slabs are drawn off with a wire
    m.push(x,0,z,a);y=0
    for i in range(6 if not m.lod else 1):d=h/(6 if not m.lod else 1);m.box(-L/2+m.rg.normal(0,.008),y,-.19,L/2+m.rg.normal(0,.008),y+d-.004,.19,(EARTHW,'#8a7e70'),.006 if not m.lod else 0,.5);y+=d
    m.solid(-L/2,-.2,L/2,.2,-1,h);m.pop()
def mbj(lod): # moulding shed: blocks of clay, moulds on their blocks, paddles, water, the morning's cylinders behind
    m=Mesh(3265,lod);rg=m.rg;Ga.shed(m,9.6,4.6,2.35,1.55,back=False);m.quad([-4.8,.01,2.3],[4.8,.01,2.3],[4.8,.01,-2.3],[-4.8,.01,-2.3],(EARTH2,'#94826a'),seg=.8)
    for i,x in enumerate((-3.5,-.3,2.9)):
        wallc(m,x-.1,.35,.06*(i-1));drum(m,x+1.15,.55,0,1 if i!=1 else 0);drum(m,x+1.15,1.35,0,1 if i==1 else 0)
        if not lod:
            Jh.tub(m,x+.55,1.55,.0,.20,.26,(GLAZE,'#4a5452'),.8) if hasattr(Jh,'tub') else None;m.push(x-.1,1.02,.35,.5);m.box(-.20,0,-.05,.06,.022,.05,(PLANK,'#a8875a'),.006);m.tube([[.06,.011,0],[.30,.011,0]],.016,(PLANK,'#a8875a'),7);m.pop()
            m.push(x+.3,.02,1.85,.2);m.tube([[-.42,0,0],[-.30,.22,0],[0,.30,0],[.30,.22,0],[.42,0,0]],.012,(WOOD,'#a88a5c'),6);m.tube([[-.42,0,0],[.42,0,0]],.003,(STONE,'#3a3836'),4);m.pop()
    O=[(-4.3+i*.40,.01,-1.95+j*.40) for i in range(22) for j in range(4)]
    if lod:m.box(-4.5,0,-2.15,4.5,.34,-.6,(EARTHW,'#8f8375'),0,.4)
    else:cylrow(m,O,1)
    m.solid(-4.5,-2.15,4.5,-.55,-1,.4);return m
def dsd(lod): # long drying shed: three rows of cylinders in the shade, split tiles leaning against each other in front
    m=Mesh(3267,lod);rg=m.rg;Ga.shed(m,11.6,3.2,1.95,1.10,back=False);m.quad([-5.8,.01,1.6],[5.8,.01,1.6],[5.8,.01,-1.6],[-5.8,.01,-1.6],(EARTH2,'#a8977a'),seg=.8)
    if lod:m.box(-5.5,0,-1.4,5.5,.34,.2,(EARTHW,'#b0a18a'),0,.4);m.box(-5.5,0,.6,5.5,.34,1.3,(EARTHW,'#b6a78f'),0,.3)
    else:cylrow(m,[(-5.4+i*.42,.01,-1.3+j*.42) for i in range(26) for j in range(4)]);O=[(-5.3+i*.37,.01,.72+j*.09) for i in range(29) for j in range(7)];m.scatter(proto(lambda q:utile(q,7,EARTHW),'rtile'),[rotm(rg.normal(0,.04),.10) for _ in O],O,.08,cols=[lin('#b9aa93')*rg.uniform(.9,1.1) for _ in O])
    m.solid(-5.6,-1.5,5.6,.25,-1,.4);m.solid(-5.5,.6,5.5,1.4,-1,.4);return m
def kln(lod,fire): # kiln: a long vault of clay, sunk to a third in the ground; fire mouth in front, three flues behind
    m=Mesh(3271+fire,lod);rg=m.rg;L=7.6;n=30 if not lod else 10;k=34 if not lod else 8;a=np.linspace(0,PI,n+1);z=np.linspace(-L/2,L/2,k+1);h=lambda q:(1.75+.28*math.sin((q+L/2)/L*PI)) ;w=lambda q:1.72+.22*math.sin((q+L/2)/L*PI);N_=rg.normal(0,.016,(k+1,n+1));import cv2;N_=cv2.GaussianBlur(N_,(0,0),1.2)*2.4 if not lod else N_*0
    C='#8f7f68' if fire else '#998a76';G=np.array([[[(w(q)+N_[i,j])*math.cos(t),(h(q)+N_[i,j])*math.sin(t)**.85-.05,q] for j,t in enumerate(a)] for i,q in enumerate(z)]);m.grid(G,np.stack(np.meshgrid(z*.5,a*1.2,indexing='ij'),-1),(EARTHW,C),flip=False)
    for zz,s in((L/2,1),(-L/2,-1)): # front and back walls
        P=[(w(zz)*math.cos(t),max(-.05,h(zz)*math.sin(t)**.85-.05)) for t in a];m.push(0,0,zz,0 if s>0 else PI);m.poly([(q*(1 if s>0 else -1),y) for q,y in (P if s>0 else P[::-1])],.10,(EARTHW,C),0);m.pop()
    m.push(0,0,L/2+.10);m.poly([(-.95,0),(.95,0),(.95,1.05),(.70,1.45),(.30,1.62),(-.30,1.62),(-.70,1.45),(-.95,1.05)],.34,(EARTHW,'#7c6650'),.04);R=(CLOTH,'#0c0806');m.push(0,0,.347);arch=[(-.46,.06),(.46,.06),(.46,.62),(.33,.88),(0,1.0),(-.33,.88),(-.46,.62)];m.poly(arch,.006,R,0)
    if fire:
        m.push(0,0,.007);m.poly([(-.38,.08),(.38,.08),(.38,.48),(.22,.66),(0,.74),(-.22,.66),(-.38,.48)],.004,(GLOW,'#ff7a2a'),0);m.push(0,0,.005);m.poly([(-.24,.09),(.24,.09),(.20,.36),(0,.52),(-.20,.36)],.004,(GLOW,'#ffc26a'),0);m.pop();m.pop();m.lamps.append([0,.7,L/2+1.0,60.])
        for i in range(5):m.push(-.32+.16*i,.10+.05*(i%2),.1,rg.normal(0,.2));m.tube([[0,0,-.1],[0,.03,1.25+.2*(i%3)]],.045,(WOOD,'#8a6c4a'),n_(m,7,5));m.pop()
    else:m.lathe([(0,.16),(.3,.12),(.62,.0)],(EARTH2,'#6e6a66'),n_(m,16,8),.1,0,.55,wob=.1)
    m.pop()
    for i in range(0,len(arch)):pass
    m.pop();soot=(STONE,'#2c2824')
    for x in(-.95,0,.95):m.lathe([(.30,.9),(.24,1.9),(.21,2.35),(.15,2.35),(.15,1.9)],(EARTHW,'#84705a'),n_(m,14,7),x,0,-L/2-.05,wob=.05);m.lathe([(.148,2.30),(0,2.24)],soot,10,x,0,-L/2-.05)
    for s in(1,-1): # earth banked against the sides
        u=np.linspace(0,1,8);zz=np.linspace(-L/2-1.1,L/2+.3,18 if not lod else 7);e=lambda q:min(1,max(0,min((q+L/2+1.1)/1.6,(L/2+.3-q)/1.5)))**.6;G=np.array([[[s*(1.30+1.75*q*(.55+.45*e(z_))),.95*e(z_)*(1-q)**1.5-.05+.02*math.sin(z_*3+q*5)*(q<.95),z_] for q in u] for z_ in zz]);m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#8c795c'),flip=s>0)
    if not fire and not lod:splitp(m,[(-2.6+.37*i+rg.normal(0,.02),.345*y,L/2+1.5+.055*j) for y in range(2) for i in range(4) for j in range(12-3*y)])
    for q in np.linspace(-L/2+.6,L/2-.6,5):m.solid(-1.85,q-.8,1.85,q+.8,-1,1.3)
    m.solid(-1.3,-L/2-.4,1.3,-L/2+.3,-1,2.3);m.solid(-1.0,L/2,1.0,L/2+.45,-1,1.6)
    m.scatter(proto(Hu.tuft,'tuft'),[rotm(rg.uniform(0,6.28))*rg.uniform(.3,.7) for _ in range(70)],[(s*rg.uniform(1.9,2.9),.02+.5*max(0,1-(rg.uniform(1.9,2.9)-1.6)),rg.uniform(-3.6,3.0)) for s in rg.choice([-1,1],70)],.2) if not lod else None
    return m
def jsb(lod): # bench of the makers of ridge figures: end pieces drying, small beasts in a row, knives
    m=Mesh(3275,lod);rg=m.rg;Ga.shed(m,5.4,3.0,2.15,1.1);m.box(-2.2,.40,-.9,2.2,.47,-.15,(PLANK,'#94785a'),.012 if not lod else 0,.6,ax=0);[m.box(x-.05,0,z-.05,x+.05,.40,z+.05,(PLANK,'#846a4c'),.01) for x in(-2.0,2.0) for z in(-.8,-.25)];m.solid(-2.2,-.9,2.2,-.15,-1,.5)
    c=(EARTHW,'#a08c74');k=len(m.c)
    for s in(1,-1):chwidu(m,np.array([s*1.55,.0,.75]),s,.80)
    for i in range(k,len(m.c)):q=np.asarray(m.c[i],float).copy();q[:,:3]=np.array(lin('#9c8a74'))*(.7+.6*np.clip(q[:,:3].mean(1,keepdims=True)*3,0,1));q[:,3]=EARTHW;m.c[i]=q
    def imp(q):sculpt(q,lambda P:su(cp(P,(0,.06,-.03),(0,.17,.02),.055,.04),el(P,(0,.235,.04),(.042,.045,.048)),cp(S3(P),(.03,.14,.03),(.035,.0,.06),.018),cp(S3(P),(.03,.05,-.05),(.06,.01,.03),.022),el(P,(0,.285,.03),(.050,.022,.052)),k=.02),(-.09,-.01,-.10),(.09,.34,.12),.012,(EARTHW,'#ffffff'))
    O=[(-2.0+.25*i,.47,-.5+.14*(i%2)) for i in range(16)];m.scatter(proto(imp,'jap'),[rotm(rg.normal(0,.3))*rg.uniform(.85,1.1) for _ in O],O,.06,cols=[lin(rg.choice(['#a08c74','#8f8375','#b0a089'])) for _ in O]);m.scatter(proto(imp,'jap'),[rotm(rg.normal(0,.3))*1.0 for _ in range(10)],[(-.9+.2*i,.0,1.15+.05*(i%2)) for i in range(10)],.06,cols=[lin('#7a7c80')]*10)
    return m
def ctl(lod): # ox cart with its load of tiles packed in straw
    m=Mesh(3277,lod);rg=m.rg;o=Nd.KIND['crt'](lod);Gw.into(m,o,0,0);P=np.concatenate([np.asarray(p) for p in o.p]);return m,P
def crt_(lod):
    m,P=ctl(lod);y=.80;rg=m.rg
    if lod:m.box(-.5,y,-.9,.5,y+.66,.7,(CLAY,'#7c7f84'),0,.35)
    else:splitp(m,[(-.36+.37*k,y+.345*q,-.9+i*.055) for q in range(2) for k in range(3) for i in range(28)])
    return m
def bdr(lod): # Baedari, here a low bridge of timber: four rows of posts, beams, round logs across, brushwood and earth on them
    m=Mesh(3281,lod);rg=m.rg;L=14.;W=(WOOD,'#8c7a62');Z=[-2.4,2.4]
    for z in(-5.0,-1.7,1.7,5.0):
        for x in(-1.7,0,1.7):m.tube([[x*1.06,-3.6,z],[x,-.62,z]],[.17,.15],W,n_(m,11,6))
        m.tube([[-2.25,-.52,z],[2.25,-.52,z]],.16,W,n_(m,11,6));m.solid(-1.9,z-.2,1.9,z+.2,-4,-.4)
    for x in(-1.65,-.55,.55,1.65):m.tube([[x,-.28,-L/2],[x+.03,-.26,0],[x,-.28,L/2]],[.13,.15,.13],W,n_(m,11,6),seg=2.)
    k=int(L/.19) if not lod else 1
    if lod:m.box(-2.2,-.17,-L/2,2.2,-.05,L/2,W,0,.5)
    else:O=[(rg.normal(0,.05),-.085,-L/2+(i+.5)*L/k) for i in range(k)];m.scatter(proto(lambda q:q.tube([[-2.2,0,0],[2.2,0,0]],.085,(WOOD,'#ffffff'),8),'dlog'),[rotm(rg.normal(0,.012))@np.diag([rg.uniform(.96,1.06),1,1]) for _ in O],O,.15,cols=[lin('#8c7a62')*rg.uniform(.8,1.15) for _ in O])
    nx,nz=(13,50) if not lod else (4,8);x=np.linspace(-1.95,1.95,nx);z=np.linspace(-L/2-.4,L/2+.4,nz);H=rg.normal(0,.008,(nx,nz));G=np.array([[[a,.045-.09*max(0,(abs(a)-1.55)/.4)**2+H[i,j]-.02*math.exp(-((abs(a)-.62)/.16)**2),b] for j,b in enumerate(z)] for i,a in enumerate(x)]);m.grid(G,G[...,[0,2]]*.6,(EARTH2,'#9a8462'),flip=True)
    if not lod:
        for s in(1,-1):rowof(m,proto(Hu.tuft,'tuft'),[(s*rg.uniform(1.72,2.0),-.02,rg.uniform(-L/2,L/2)) for _ in range(70)],(.25,.6));m.tube([[s*2.02,.0,-L/2],[s*2.02,.02,0],[s*2.02,.0,L/2]],.07,W,8,seg=2.)
    m.floor(-2.2,-L/2-.4,2.2,L/2+.4,.04);return m
def way(lod,L=6.): # stone way before the hall: the higher half for the spirit, the lower for people
    m=Mesh(3291,lod);rg=m.rg
    for x0,x1,h in((-1.25,.28,.16),(.28,1.25,.08)):
        for x in(x0,x1-.16):
            z=-L/2
            while z<L/2-.05:l=min(rg.uniform(.9,1.5),L/2-z);m.box(x+.004,-.35,z+.005,x+.156,h+.02,z+l-.005,gst(rg,.9,1.08,GST),.012 if not lod else 0,.6);z+=l
        m.quad([x0+.1,h-.02,L/2],[x1-.1,h-.02,L/2],[x1-.1,h-.02,-L/2],[x0+.1,h-.02,-L/2],(GRAN,'#8f887c'),seg=1.)
        if lod:m.box(x0+.15,h-.1,-L/2,x1-.15,h,L/2,(GRAN,'#aaa396'),0,.6)
        else:b=nb_();rough(m,x0+.16,-L/2,x1-.16,L/2,rg,(),b,h);flush(m,b)
    m.floor(-1.25,-L/2,1.25,L/2,.12);return m
def bst(lod):m=Mesh(3293,lod);m.box(-.20,-.5,-.13,.20,.95,.13,(GRAN,'#b3aa9c'),.05 if not lod else 0,.6);words(m,['南壇'],.2,0,.72,.131,.17);m.solid(-.2,-.13,.2,.13,-1,.95);return m # boundary stone; its words are a guess
KIND=dict(bst=bst,wy=way,tma=tma,tmb=tmb,msn=msn,msm=msm,syg=syg,shr=shr,mjs=mjs,hys=hys,jmd=jmd,psk=psk,bga=lambda l:bgk(l,3215,0),bgb=lambda l:bgk(l,3216,1),jjg=jjg,
  oxk=oxk,oxq=lambda l:oxk(l,.93,3232),oxn=oxn,shp=shp,shl=lambda l:shp(l,1,3236),gtk=gtk,pgk=pgk,pgl=pgl,pfn=pfn,pfs=lambda l:pfn(l,2.5),pfg=lambda l:pfn(l,2.5,True),psd=psd,pgs=Mi.pigsty,
  tlw=tlw,tlv=lambda l:tlw(l,3252,1),tls=tls,brk=brk,cpt=cpt,clh=clh,mbj=mbj,dsd=dsd,kla=lambda l:kln(l,1),klb=lambda l:kln(l,0),jsb=jsb,ctl=crt_,bdr=bdr)
OWN=set(KIND);SHR={'bga','bgb','jjg'};RAW=OWN-{'bga','bgb','jjg'};DULL=set();KEEP=Sl.KEEP+('mstone','mark','pigling','tcyl','utile','rtile','gbrick','clod','jap','dlog','tuft')
def build(kind='tma',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
