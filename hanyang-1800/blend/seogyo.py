# The road to Uiju outside the west gate about 1800: the office of the governor of Gyeonggi, his guest hall, the West Pond with the pavilion Cheonyeonjeong and the camp beside it, the envoys' gate Yeongeunmun and the hall Mohwagwan, shops on the road. build(kind, lod). Front of every model is +z.
# Recorded: what stood in the office and in what order (painting of the governor's procession, early 19th century, and its study by the Academy of Korean Studies); the measure of the pond at its founding, 380 by 300 feet, with a round island; the two stone pillars of the envoys' gate, which still stand; its hipped roof of blue tiles on brackets, one bay wide.
# Guessed: every height except the pillars', the number of bays where the painting does not show it, all that stands indoors, the goods of the shops.
from gang import *
import oegwak as Oe,seobu as Se,market as Mk,namdae as Nd,namchon as Nc,gyeongbok as Gb,huwon as Hu,jongmyo as J,dongbu as Db,yukjo as Yu,goods as Go
from minga import put
from palace import outer,sides,gable,cols_,board_,ik
from pkit import dapo,roof,tier,slabs,stairs,fill,beamx,beamz,coffers,column,artbox,strip
from huwon import pav,lotus_
from market import hangp,poles
from namdae import bench
STN='#d9d1c3'
GC=dict(rice='#e9e3d2',brown='#b99561',barley='#c9aa6c',red='#84352c',soy='#cfb47c',black='#2c2826') # grain, as the shared ground picture with its own colour
def grain(k):
    a=lin(GC.get(k,'#c9aa6c'))/np.maximum(np.load(ROOT+'/blend/layalb.npy')[EARTH2],.02);return(EARTH2,[float(v) for v in a])
def taper(m,y0,y1,a0,a1,c0,c1,mat,seg=.5): # shaft of eight faces: a square with its corners cut off, growing thinner
    def ring(a,c):return [(a,-a+c),(a,a-c),(a-c,a),(-a+c,a),(-a,a-c),(-a,-a+c),(-a+c,-a),(a-c,-a)]
    A,B=ring(a0,c0),ring(a1,c1)
    for i in range(8):
        p,q=A[i],A[(i+1)%8];r,s=B[i],B[(i+1)%8];m.quad([q[0],y0,q[1]],[p[0],y0,p[1]],[r[0],y1,r[1]],[s[0],y1,s[1]],mat,seg=seg)
    m.quad([-a1+c1*.3,y1,a1-c1*.3],[a1-c1*.3,y1,a1-c1*.3],[a1-c1*.3,y1,-a1+c1*.3],[-a1+c1*.3,y1,-a1+c1*.3],mat,seg=seg)
def nak(m,x,y,z,sg,w=.95,h=.95): # carved bracket under the beam beside a post, in red with a green edge
    P=[(0,0),(w,0),(w*.97,-.10),(w*.72,-.14),(w*.60,-.26),(w*.42,-.24),(w*.34,-.42),(w*.20,-.44),(w*.17,-.66),(.09,-.72),(.08,-h),(0,-h)]
    for th,k,c in((.07,1.,'#2f6e58'),(.10,.86,RED)):m.push(x,y,z);m.poly([(sg*a*k,b*k) for a,b in(P if sg>0 else P[::-1])],th,(PAINT,c),.006);m.pop()
def yem(lod): # Yeongeunmun, one bay: two stone pillars, round red posts on them, six bracket sets, a hipped roof of blue tiles. The straw ropes are in the painting
    m=Mesh(2501,lod);rg=m.rg;w=2.75;y1=4.35;yc=7.05
    for s in(1,-1):
        m.push(s*w,0,0);[m.box(-1.05 if q<0 else .03,-.6,-1.0+.05*q,-.03 if q<0 else 1.06,.17+.02*q,1.02,(GRAN,'#b4a998'),.05,.6) for q in(-1,1)];m.box(-.80,.15,-.80,.80,1.12,.80,(GRAN,STN),.035,.55);m.box(-.86,1.02,-.86,.86,1.15,.86,(GRAN,STN),.03,.55)
        for a in(0,PI/2,PI,-PI/2):
            m.push(0,0,0,a)
            for q in(-.38,.38):
                m.box(q-.32,.30,.775,q+.32,.92,.806,(GRAN,'#c9c0b0'),.012,.5);P=[(-.26,.36),(-.20,.36),(-.15,.43),(.15,.43),(.20,.36),(.26,.36),(.26,.70),(.17,.80),(.08,.78),(0,.85),(-.08,.78),(-.17,.80),(-.26,.70)];m.push(q,0,.808);m.poly(P,.012,(GRAN,'#8f8778'),0);m.pop()
            m.pop()
        taper(m,1.14,y1,.60,.47,.20,.17,(GRAN,STN),.45);m.box(-.40,y1-.01,-.40,.40,y1+.14,.40,(GRAN,'#cfc6b6'),.03,.5);column(m,0,0,y1+.14,yc,.235,base=False,head=1);m.solid(-.85,-.85,.85,.85,-1,yc);m.pop()
    X=np.array([-w,w]);e=.16;S=sides(X,np.array([-e,e]),2*w,2*e)
    artbox(m,-w-.62,yc-.44,-.17,w+.62,yc,.17,'beam');artbox(m,-w+.15,yc-.92,-.11,w-.15,yc-.60,.11,'beam');[m.box(q-.10,yc-.60,-.09,q+.10,yc-.44,.09,(PAINT,GRN),.01) for q in(-1.4,0,1.4)]
    for s in(1,-1):
        for z in(.0,):nak(m,s*(w-.22),yc-.90,z,-s)
    yax=dapo(m,S,yc,3,sp=1.08,inner=False);roof(m,2*w,2*e,.90,yax,ov=1.45,hr=None,slope=.80,lift=.72,figs=5,big=.95,glaze=True);board_(m,'s:迎恩門',.80,yc+.52,1.62,.26)
    if not lod:
        for s in(1,-1):
            for z in(-4.2,4.2):a=np.array([s*(w+.12),yc-.95,0]);b=np.array([s*(w+4.3),.12,z]);t=np.linspace(0,1,9)[:,None];P=a+(b-a)*t;P[:,1]-=.35*np.sin(t[:,0]*PI);m.tube(P,.022,(MAT,'#a89062'),6);m.box(b[0]-.07,-.4,z-.07,b[0]+.07,.30,z+.07,(FINE,'#8a6a48'),.01)
        [m.tube([[s*w+.27*math.cos(a),yc-1.0+.04*k,.27*math.sin(a)] for a in np.linspace(0,2*PI,13)],.024,(MAT,'#a89062'),6) for s in(1,-1) for k in(0,1)]
    return m
def hl(lod,seed,X,Z,rl,rr,furn,t,b,hc,r,ov,hr,figs,big,sign=None,step=3.,roof_='hip',lift=.45,sh=.5): # hall with a veranda along the front: rl heated rooms on the left, rr on the right, an open floor between them
    X=np.asarray(X,float);Z=np.asarray(Z,float);nx=len(X)-1;a,c=X[rl],X[nx-rr];sd=lambda i:i<rl or i>=nx-rr;f=lambda s,i:None if s=='F' else (W_ if sd(i) else D_) if s=='B' else None if i==(0 if s=='R' else 1) else (W_ if s=='R' else V_)
    inn=[('z',Z[1],X[i],X[i+1],int(i in(rl-1,nx-rr))) for i in range(nx) if sd(i)]+([('x',a,Z[0],Z[1],1)] if rl else [])+([('x',c,Z[0],Z[1],1)] if rr else [])
    if rl>1:inn.append(('x',X[1],Z[0],Z[1],0))
    m=pav(lod,seed,X,Z,t,b,hc,r,f,roof_,ov=ov,hr=hr,figs=figs,big=big,lift=lift,out=1.05,boards=[(a+.06,Z[0]+.08,c-.06,Z[1]-.02),(X[0]+.08,Z[1]+.06,X[-1]-.08,Z[2]-.08)],ceil=False,furn=furn,cl=[(x,Z[1]) for x in X[1:-1]],rooms=tuple(([(X[0],X[1],Z[0],Z[1])]+([(X[1],a,Z[0],Z[1])] if rl>1 else []) if rl else [])+([(c,X[-1],Z[0],Z[1])] if rr else [])),inner=tuple(inn),steps=(('F',(a+c)/2,step),))
    if sign:board_(m,sign,sh,b+hc-.32,Z[2]+.42,.22)
    if not lod:
        [m.box(X[i]+.12,b+hc-.40,Z[1]-.08,X[i+1]-.12,b+hc+.36,Z[1]+.08,(LIME,'#e9e0cc'),.004,.9) for i in range(nx) if sd(i)]
        for x in X[rl+1:nx-rr]:beamz(m,Z[0]+.1,Z[2]-.1,b+hc-.25,x,.40,.28)
    return m
def shd(lod): # Seonhwadang, where the governor held court: the seat with a tiger's pelt before a painted screen, the case of his seal, arms on racks, the clerks' tables; rooms at both ends
    X=np.linspace(-11.2,11.2,9);Z=(-4.4,2.0,4.4)
    def g(m,X,Z,b):
        y=b+.006;k=b+.013;Na.pscreen(m,0,Z[0]+.55,y,['peo%d'%(i%4) for i in range(8)],.54,2.0);m.box(-1.9,y,Z[0]+1.0,1.9,y+.012,Z[0]+3.4,(MAT,'#d6c48a'),.003,.7);Se.armch(m,0,Z[0]+1.7,y+.012);table(m,0,Z[0]+2.65,y+.012,1.35,.55,.66,LACR_);chest_(m,-.35,Z[0]+2.65,y+.67,'#8a2418',.34,.30);[Na.candle(m,s*1.25,Z[0]+1.5,y,1.35) for s in(1,-1)]
        sdesk(m,-2.6,-.4,y,PI/2);sdesk(m,2.6,-.4,y,-PI/2);mats(m,[(-3.4,-.4),(3.4,-.4),(-1.3,.9),(1.3,.9)],y);Gb.rack(m,-4.6,Z[0]+.5,b,0,8);Gb.rack(m,4.6,Z[0]+.5,b,0,8);Go.brazier(m,-1.6,Z[0]+2.7,y)
        for i,q in enumerate((X[0]+1.4,X[1]+1.4,X[6]+1.4,X[7]+1.4)):
            (Yu.files(m,q-1.0,q+1.0,Z[0]+.45,k,3) if i in(1,2) else bookrack(m,q,Z[0]+.34,k,0,1.7,1.7));sdesk(m,q,-.9,k);mats(m,[(q,.3)],k);Hs.lampstand(m,q+1.0,-1.7,k)
        Hs.quilt(m,X[0]+1.4,k,Z[0]+1.1,0,['#4a6a88','#c8b890'],w=.9) if 0 else None
    m=hl(lod,2502,X,Z,2,2,g,.92,1.30,3.05,.185,1.55,3.3,5,1.0,'s:宣化堂',4.6,sh=.62)
    for s in(1,-1): # the two standing stones before the terrace
        m.box(s*4.4-.24,-.3,8.2,s*4.4+.24,.22,8.7,(GRAN,'#c0b6a6'),.03,.5);m.push(s*4.4,.2,8.45);taper(m,0,1.02,.15,.12,.03,.03,(GRAN,STN),.4);m.pop();m.solid(s*4.4-.25,8.2,s*4.4+.25,8.7,-1,1.3)
    return m
def pjm(lod): # Pojeongmun, the storeyed gate of the office: three bays with plank doors, above them an open floor with the drum and the bell
    m=Mesh(2503,lod);rg=m.rg;X=bay(3,11.4,1.12);Z=np.array([-2.7,0,2.7]);b,hc=.42,3.6;yc=b+hc;cut=2.15
    R=Se.topless(m,cut,X=X,Z=Z,t=.36,b=b,hc=hc,r=.20,st=lambda s,i:V_ if s in'RL' else None,out=.95,ov=1.35,figs=3,big=.8,lift=.45,ceil=False,cl=[(x,0) for x in X[1:-1]],boards=[],steps=(('F',0,8.6),('B',0,8.6)))
    for i in range(3):a,c=X[i]+.17,X[i+1]-.17;beamx(m,a,c,yc,0,.42,.26,'beam');fill(m,(a,c),(b,yc-.42),'plank',rg,open_=1)
    d2,w2=2*(R.B-R.cut),2*(R.A-R.cut);yu=float(R.S(0,R.B-R.cut,1-R.cut/R.B)[1])+.46;X2=np.linspace(-w2/2+.12,w2/2-.12,4);Z2=np.array([-d2/2+.12,d2/2-.12])
    for s in(1,-1):m.box(X2[0]-.1,yu-1.0,s*Z2[1]-.07,X2[-1]+.1,yu-.02,s*Z2[1]+.07,(PAINT,REDD),0,.9,ax=0);m.box(s*X2[-1]-.07,yu-1.0,Z2[0],s*X2[-1]+.07,yu-.02,Z2[1],(PAINT,REDD),0,.9,ax=2)
    m.box(X[0]+.3,yc+.28,Z[0]+.4,X[-1]-.3,yc+.34,Z[-1]-.4,(PLANK,'#a07a54'),0,1.4,ax=0)
    def g(m,X,Z,b):J.drum(m,-w2/2+1.5,0,b,.62,'#8a2a20',PI/2-.4);J.drum(m,w2/2-1.4,.1,b,.34,'#6a3a24',-.4);mats(m,[(.2,-.3)],b+.006)
    Se.upper_(m,yu,X=X2,Z=Z2,hc=2.15,r=.16,st=lambda s,i:'rail',ov=1.45,hr=2.3,figs=5,big=.9,lift=.52,boards=[(X2[0]+.05,Z2[0]+.05,X2[-1]-.05,Z2[1]-.05)],ceil=False,steps=(),furn=g);board_(m,'s:畿輔布政司',.62,yu+1.98,Z2[1]+.62,.24);return m
def sam(lod): # red gate of three bays, the middle one raised for the man of rank
    m=Mesh(2504,lod);rg=m.rg;d=3.3;b=.34;r=.155;tier(m,-5.2,5.2,-d/2-.8,d/2+.8,b,0,rg,cap=.18);slabs(m,-4.8,-d/2-.4,4.8,d/2+.4,b,rg,.7);Z=np.array([-d/2,d/2])
    for s in(1,-1):m.push(0,0,s*(d/2+.8),0 if s>0 else PI);stairs(m,7.4,b,0,rg,n=2);m.pop()
    for x,w,hc,e in((-2.98,2.6,2.75,.30),(2.98,2.6,2.75,.30),(0,3.0,3.55,.62)):
        X=np.array([-w/2,w/2]);m.push(x,0,0);S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:dict(style='wall') if x and sd==('R' if x>0 else 'L') else None,rg);yax=ik(m,S,yc);gable(m,w,d,yax,.95,e,slope=.60);a,c=X[0]+r*.8,X[1]-r*.8;beamx(m,a,c,yc,0,.38,.22,'beam');fill(m,(a,c),(b,yc-.38),'plank',rg,open_=1);[column(m,q,0,b,yc+.1,r) for q in X];m.pop()
        for q in(x-w/2,x+w/2):m.solid(q-r,-d/2-r,q+r,-d/2+r,-1,3);m.solid(q-r,d/2-r,q+r,d/2+r,-1,3);m.solid(q-r,-r,q+r,r,-1,3)
    [m.box(s*1.5-.08,b+2.75,-d/2+.1,s*1.5+.08,b+4.5,d/2-.1,(LIME,'#e9e0cc'),0,.9) for s in(1,-1)];m.floor(-5.2,-d/2-.8,5.2,d/2+.8,b);return m
def gpg(lod): # Gwanpunggak: four bays under one roof, and a wing whose floor stands on posts out in the yard, for looking at the weather and the flowers
    X=[-5.0,-2.5,0,2.5,5.0];Z=[-1.9,1.9]
    def g(m,X,Z,b):k=b+.013;bookrack(m,-3.7,Z[0]+.34,k,0,1.6,1.6);sdesk(m,-3.7,-.2,k);mats(m,[(-3.7,.7),(-1.2,.2)],k);Hs.lampstand(m,-4.6,.9,k);chest_(m,-1.2,Z[0]+.45,k,'#1e2c4a');mats(m,[(1.2,-.3),(1.2,.7)],b+.006);Hs.soban(m,1.9,.2,b+.006,.1)
    m=pav(lod,2505,X,Z,t=.42,b=.90,hc=2.55,r=.14,st=lambda s,i:{'F':[W_,DO,None,None],'B':[W_,D_,D_,W_],'L':[W_],'R':['rail']}[s][i],figs=3,rooms=((-5.0,-2.5,-1.9,1.9),(-2.5,0,-1.9,1.9)),inner=(('x',-2.5,-1.9,1.9,1),('x',0,-1.9,1.9,1)),boards=[(.05,-1.82,4.92,1.82)],steps=(('F',1.2,1.7),),furn=g,ov=1.1,big=.72)
    m.push(3.75,0,4.3);pav(lod,2506,[-1.25,1.25],[-2.1,0,2.1],t=.42,b=1.55,hc=2.2,r=.13,st=lambda s,i:None if s=='B' else 'rail',roof_='gab',ov=1.05,sign='s:觀風閣',sh=.42,signoff=.85,steps=(),m=m,furn=lambda m,X,Z,b:mats(m,[(0,-.6),(.1,.9)],b+.006));m.pop()
    if not lod:m.box(2.8,.90,1.95,4.7,1.20,2.35,(PLANK,'#9a7048'),.01,.6)
    m.floor(2.6,1.85,4.9,2.4,1.22);return m
def pvo(lod):return Hu.one(lod,2507,None,2.9,.42,.84,st=lambda s,i:None if s=='F' else 'rail',steps=(('F',0,1.4),),furn=lambda m,X,Z,b:mats(m,[(-.5,-.3),(.5,.2)],b+.006))
def pdo(lod):return Hu.pond(lod,2508,Hu.rect(15.,12.5),lot=95)
PW,PD_,WY,ISR=118.,78.,-1.15,10.
def swj(lod): # the West Pond: four stone banks, a round island, lotus over half of the water
    m=Mesh(2509,lod);rg=m.rg
    for ang,x,z,L in((0,0,-PD_/2,PW/2),(PI,0,PD_/2,PW/2),(PI/2,-PW/2,0,PD_/2),(-PI/2,PW/2,0,PD_/2)):m.push(x,0,z,ang);Gb.bank(m,L,0,rg,.10,.10,2.4);m.pop()
    m.quad([-PW/2,WY,PD_/2],[PW/2,WY,PD_/2],[PW/2,WY,-PD_/2],[-PW/2,WY,-PD_/2],(GLAZE,'#1c2c25'),seg=1.7 if not lod else 15);R=ISR;q=26 if not lod else 13;ix,iz=8.,-3.
    for i in range(q):a=(i+.5)*2*PI/q;L=R*math.tan(PI/q);m.push(ix,0,iz,a);(m.box(-L,-2.2,R-.5,L,-.10,R,(GRAN,GR),0,3) if lod else (st2(m,-L-.02,L+.02,-.46,-.10,R+.04,rg,big=True),st2(m,-L,L,-2.2,-.46,R,rg,big=True)));m.pop()
    rr=np.linspace(0,R-.35,6);a=np.linspace(0,2*PI,41 if not lod else 17);G=np.stack([ix+rr[None]*np.sin(a)[:,None],-.12+.9*(1-(rr[None]/R)**2)+0*a[:,None],iz+rr[None]*np.cos(a)[:,None]],-1);m.grid(G,G[...,[0,2]]/2.2,Gb.TURF,flip=bool(np.cross(G[1,2]-G[0,2],G[0,3]-G[0,2])[1]<0))
    if not lod:
        O=[(ix+k*math.sin(t),-.12+.9*(1-(k/R)**2),iz+k*math.cos(t)) for k,t in zip(R*.95*np.sqrt(rg.random(420)),rg.uniform(0,6.28,420))];Gb.weeds(m,O,(.7,1.6));rowof(m,BUS(),O[:16],(.7,1.5));P=[]
        for x,z,a,b in((-40,-24,11,6),(-12,-30,13,4),(34,-26,9,6),(-48,4,5,11),(-14,16,9,7),(20,27,14,6),(46,12,6,11),(-10,2,6,5),(30,-4,6,7),(-50,30,5,4),(4,32,9,3)):
            for _ in range(int(a*b*5.2)):
                u,v=x+rg.normal(0,a*.8),z+rg.normal(0,b*.8)
                if abs(u)<PW/2-.7 and abs(v)<PD_/2-.7 and math.hypot(u-ix,v-iz)>R+.6 and not(abs(u+30)<9 and v>PD_/2-7):P.append((u,WY,v))
        lotus_(m,P,.46,.46)
    m.solid(-PW/2,-PD_/2,PW/2,PD_/2,-4,.9);return m
def cyj(lod): # Cheonyeonjeong at the edge of the pond, built in 1793: four bays by three, one heated room in the corner, the front posts of stone in the water
    X=[-5.6,-2.8,0,2.8,5.6];Z=[-4.0,-1.4,1.4,4.0]
    def g(m,X,Z,b):y=b+.006;Na.pscreen(m,1.4,Z[0]+.5,y,['ink%d'%(i%4) for i in range(6)],.48,1.65);mats(m,[(1.4,-2.2),(-.8,.2),(2.9,.4),(.8,2.4),(-2.2,2.2)],y);Hs.soban(m,1.2,-.6,y,.1);Hs.soban(m,-1.4,1.3,y,.3);sdesk(m,3.6,1.8,y,.3);k=b+.013;bookrack(m,-4.2,Z[0]+.34,k,0,1.6,1.6);mats(m,[(-4.2,-1.6)],k)
    m=pav(lod,2510,X,Z,t=.40,b=1.15,hc=2.85,r=.165,st=lambda s,i:'rail' if s in'FR' else ((W_ if i==3 else None if i in(1,2) else 'rail') if s=='B' else (W_ if i==0 else 'rail')),ov=1.45,hr=2.9,figs=5,big=.9,lift=.5,rooms=((X[0],X[1],Z[0],Z[1]),),inner=(('x',X[1],Z[0],Z[1],1),('z',Z[1],X[0],X[1],1)),boards=[(X[0]+.08,Z[0]+.08,X[-1]-.08,Z[-1]-.08)],cl=[(x,z) for x in X[1:-1] for z in Z[1:-1]],steps=(('B',0,2.6),),wet=lambda x,z:z>3.9,furn=g);board_(m,'s:天然亭',.50,3.80,4.42,.2);m.push(0,0,0,PI);board_(m,'s:天然亭',.50,3.80,4.42,.2);m.pop();return m
def mhg(lod): # Mohwagwan, where the court met the envoys: five bays under a hipped-gable roof, floor of stone; the carriage for the emperor's letter waits inside
    X=bay(5,18.,1.12);Z=[-5.0,-2.6,2.6,5.0]
    def g(m,X,Z,b):
        y=b+.01;Na.pscreen(m,0,Z[0]+.7,y,['peo%d'%(i%4) for i in range(8)],.56,2.05);m.box(-1.5,y,Z[0]+1.1,1.5,y+.32,Z[0]+3.0,(PAINT,REDD),.02,.7);Se.armch(m,0,Z[0]+2.0,y+.32);[Na.candle(m,s*1.9,Z[0]+1.9,y,1.5) for s in(1,-1)];table(m,0,-1.0,y,1.5,.6,.80,LACR_);m.push(0,y+.80,-1.0);cens(m,.34);m.pop()
        R_=(PAINT,RED);m.push(3.3,y,.4,.12) # small carriage with a pointed roof, on carrying poles
        m.box(-.62,.34,-.62,.62,.46,.62,R_,.012);[m.box(s*.56-.035,0,q*.56-.035,s*.56+.035,1.62,q*.56+.035,R_,.008) for s in(1,-1) for q in(1,-1)];[m.box(s*.72-.035,.52,-1.9,s*.72+.035,.60,1.9,(FINE,'#7a3018'),.01,.6,ax=2) for s in(1,-1)];m.quad([-.52,.47,.52],[.52,.47,.52],[.52,.47,-.52],[-.52,.47,-.52],(CLOTH,'#c8a040'),seg=.5)
        for a in range(4):m.push(0,0,0,a*PI/2);m.quad([-.86,1.62,.86],[.86,1.62,.86],[.03,2.12,.03],[-.03,2.12,.03],(PAINT,'#2f6e58'),seg=.4);m.quad([.86,1.60,.86],[-.86,1.60,.86],[-.03,2.10,.03],[.03,2.10,.03],(PAINT,RED),seg=.4);m.quad([-.60,1.42,.60],[.60,1.42,.60],[.60,1.62,.60],[-.60,1.62,.60],(CLOTH,'#a02a24'),seg=.3);m.pop()
        m.lathe([(0,.24),(.03,.20),(.07,.10),(.04,.03),(.06,0)],GD,12,0,2.10,0);m.solid(-.7,-1.9,.7,1.9,-1,1.8);m.pop()
    m=pav(lod,2511,X,Z,t=.86,b=.90,hc=3.45,r=.21,st=lambda s,i:(None if i in(1,2,3) else D_) if s=='F' else (D_ if i in(1,2,3) else V_) if s=='B' else (V_ if i!=1 else W_),out=1.5,ov=1.65,hr=3.6,figs=5,big=1.05,lift=.58,boards=[],steps=(('F',0,6.4),('B',0,2.8)),cl=[(x,z) for x in X[1:-1] for z in(Z[1],Z[2])],furn=g);board_(m,'s:慕華館',.62,4.02,5.0+.46,.22);return m
def mst(lod): # tall mast with crosspieces beside the hall, as in the painting; what it was for is not known
    m=Mesh(2512,lod);R=(PAINT,'#8a3a26');H=14.5;[m.box(s*.34-.13,-.6,-.20,s*.34+.13,1.5,.20,(GRAN,STN),.03,.5) for s in(1,-1)];m.tube([[0,-.4,0],[0,H*.5,0],[0,H,0]],[.17,.14,.085],R,14 if not lod else 6,seg=1.2);m.box(-.42,.95,-.05,.42,1.07,.05,(FINE,'#6a4a30'),.01)
    [m.box(-.42+.012*i,1.9+.92*i,-.035,.42-.012*i,1.97+.92*i,.035,R,.008,.6,ax=0) for i in range(13)];m.box(-.55,H-.05,-.30,.55,H+.03,.30,R,.01,.6);m.lathe([(0,.34),(.05,.28),(.10,.14),(.04,.04),(.07,0)],GD,12,0,H+.03,0);m.solid(-.5,-.25,.5,.25,-1,3);return m
def tnt(lod): # soldiers' tent of dark cloth: a ridge between two poles, the front lifted on two more
    m=Mesh(2513,lod);w,h=4.6,2.45;PO=(FINE,'#8a6a44');C=(CLOTH,'#26343e');CI=(CLOTH,'#3a4a52');n=25 if not lod else 7
    [m.tube([[s*w/2,-.3,0],[s*w/2,h+.25,0]],.04,PO,8,seg=1) for s in(1,-1)];m.tube([[-w/2-.2,h,0],[w/2+.2,h,0]],.035,PO,8,seg=1);[m.tube([[s*(w/2-.1),-.3,2.3],[s*(w/2-.1),1.75,2.15]],.03,PO,7,seg=1) for s in(1,-1)];u=np.linspace(-w/2-.12,w/2+.12,n)
    for pr in([(0,h+.03),(-.55,h*.80),(-1.15,h*.50),(-1.75,h*.20),(-2.2,.02)],[(0,h+.03),(.55,h*.90),(1.15,h*.80),(1.75,h*.73),(2.35,h*.68),(2.42,h*.55)]):
        G=np.array([[(x,y-.09*math.sin((x/w+.5)*PI)*math.sin(min(1,abs(z)/2.2)*PI)+.012*math.sin(x*7+z*3),z) for z,y in pr] for x in u]);U=np.stack([G[...,0],np.broadcast_to(np.r_[0,np.cumsum(np.hypot(np.diff([p[0] for p in pr]),np.diff([p[1] for p in pr])))][None],G.shape[:2])],-1)/1.2;f=np.cross(G[1,1]-G[0,1],G[0,2]-G[0,1])[1]<0;m.grid(G,U,C,flip=f);m.grid(G-[0,.012,0],U,CI,flip=not f)
    for s in(1,-1): # sides
        G=np.array([[(s*(w/2+.02+.03*math.sin(z*5+v*4)),(1-v)*(h if abs(z)<.01 else h*(1-abs(z)/2.2*.97) if z<0 else h*(1-.10*z/.6))+.01,z) for v in np.linspace(0,1,5)] for z in np.linspace(-2.15,.9,9)]);U=G[...,[2,1]]/1.2;f=(np.cross(G[1,0]-G[0,0],G[0,1]-G[0,0])[0]*s)<0;m.grid(G,U,C,flip=f);m.grid(G-[s*.012,0,0],U,CI,flip=not f)
    m.box(-w/2+.2,0,-1.7,w/2-.2,.02,1.3,(MAT,'#b89c62'),.004,.7)
    if not lod:
        [m.tube([[s*(w/2+.05),h+.15,0],[s*(w/2+1.7),.05,0]],.012,(MAT,'#a89062'),5) for s in(1,-1)];[m.tube([[s*(w/2-.1),1.72,2.2],[s*(w/2+.3),.05,3.5]],.012,(MAT,'#a89062'),5) for s in(1,-1)];Go.basket(m,-1.5,-.9,.24,.24,.02);[Hs.quilt(m,.2+i*1.1,.03,-1.15,0,['#5a6a78','#8a7a58'],w=.7) for i in range(2)]
    m.solid(-w/2-.1,-2.1,w/2+.1,-1.5,-1,1.6);[m.solid(s*w/2-.1,-2.1,s*w/2+.1,.6,-1,1.8) for s in(1,-1)];return m
def ban(lod): # the guest hall: open to the front and the sides, on a stone base
    X=bay(5,15.4,1.1);Z=[-3.8,-1.3,1.3,3.8]
    def g(m,X,Z,b):y=b+.006;Na.pscreen(m,0,Z[0]+.5,y,['ink%d'%(i%4) for i in range(8)],.52,1.85);m.box(-2.2,y,Z[0]+.95,2.2,y+.012,Z[0]+3.0,(MAT,'#d6c48a'),.003,.7);[Na.seat(m,q,Z[0]+1.6,y+.012,0,'#8c2c2c','#c8a24a',1.4,.85) for q in(-1.0,1.0)];[Hs.soban(m,q,-.3,y,.1) for q in(-1.0,1.0)];mats(m,[(-4.2,-1.2),(-4.2,.3),(4.2,-1.2),(4.2,.3)],y);[Na.candle(m,s*2.6,Z[0]+1.4,y,1.3) for s in(1,-1)]
    return pav(lod,2514,X,Z,t=.95,b=1.32,hc=2.95,r=.18,st=lambda s,i:None if s=='F' else V_ if s=='B' and i in(0,2,4) else D_ if s=='B' else V_ if i==(0 if s=='L' else 2) else None,roof_='gab',ov=1.5,out=1.1,cl=[(x,Z[1]) for x in X[1:-1]],steps=(('F',0,4.4),('B',0,1.8)),furn=g,ceil=False)
def sau(lod): # small red shrine house of three bays with its own tablets
    X=np.linspace(-3.3,3.3,4)
    def g(m,X,Z,b):y=b+.006;J.tablets(m,-2.6,2.6,Z[0]+.5,y,3,m.rg);table(m,0,Z[0]+1.35,y,1.8,.5,.6,LACR_);m.push(0,y+.6,Z[0]+1.35);cens(m,.22);m.pop();[Na.candle(m,s*.7,Z[0]+1.35,y+.6,.4) for s in(1,-1)]
    return pav(lod,2515,X,[-1.8,1.8],.55,.60,2.6,.145,lambda s,i:(DO if i==1 else D_) if s=='F' else V_,'gab',.75,1.1,boards=[],steps=(('F',0,2.2),),ceil=False,furn=g)
def shelfd(m,x0,x1,z,b,rows=7): # chest of small drawers for drugs, each with its slip of paper
    n=max(3,int((x1-x0)/.185));w=(x1-x0)/n;m.box(x0-.05,b,z-.20,x1+.05,b+rows*.17+.42,z+.16,(FINE,'#6a4024'),.012,.7);k=np.random.default_rng(5)
    for i in range(n):
        for j in range(rows):
            x=x0+i*w;y=b+.30+j*.17;m.box(x+.008,y+.008,z+.15,x+w-.008,y+.162,z+.178,(FINE,k.choice(['#a8764a','#9a6a40','#b48254'])),.004,.4)
            if not m.lod:m.box(x+.035,y+.075,z+.176,x+w-.035,y+.145,z+.180,(HANJI,'#e8dfc8'),0,.4);m.lathe([(0,.022),(.010,.018),(.010,0)],(BRONZE,'#c8a860'),6,x+w/2,y+.045,z+.178) if 0 else m.box(x+w/2-.011,y+.030,z+.178,x+w/2+.011,y+.054,z+.196,(BRONZE,'#c8a860'),.003)
def yak(lod): # medicine shop: white walls with writing on them, a wall of drawers, bundles of herbs under the beam; a stall with a straw roof before it
    X=np.linspace(-4.5,4.5,4);Z=np.array([-2.2,2.2])
    def g(m,X,Z,b):
        y=b+.006;shelfd(m,X[0]+.5,X[1]-.2,Z[0]+.42,y);shelfd(m,X[1]+.2,X[2]-.2,Z[0]+.42,y);m.box(-4.0,y+.0,.55,-1.2,y+.36,1.15,(FINE,'#8a5a34'),.012,.7);[m.box(-3.8+.42*i,y+.36,.65,-3.5+.42*i,y+.366,1.0,(HANJI,'#efe6d0'),0,.4) for i in range(6)];Go.pipe(m,-1.9,y+.37,.9,.4)
        m.push(-.4,y,.5,.3);m.box(-.38,0,-.09,.38,.07,.09,(FINE,'#8a6a48'),.01);m.poly([(-.34,.10),(.30,.09),(.33,.20),(-.10,.24),(-.34,.16)],.012,(BRONZE,'#5a5854'),.003);m.pop();m.lathe([(0,.03),(.10,.05),(.14,.16),(.16,.18),(.13,.0),(.10,-.0)][::-1],(BRONZE,'#8a7a58'),16,.7,y,.6);m.tube([[.7,y+.08,.6],[.80,y+.38,.66]],.02,(BRONZE,'#8a7a58'),7);sdesk(m,-.2,1.35,y);mats(m,[(-2.6,-.4),(.6,-.5)],y);k=b+.013;bookrack(m,X[3]-1.5,Z[0]+.34,k,0,1.5,1.5);mats(m,[(X[3]-1.5,.2)],k)
        c=['#7a6a3a','#8a5a3a','#5f6a40','#a88a54','#6a4a34'];hangp(m,X[0]+.3,X[2]-.2,b+2.32,1.2);q=proto(lambda q:(q.lathe([(0,-.30),(.055,-.28),(.075,-.16),(.045,-.03),(.0,.0)],(MAT,'#ffffff'),8),q.tube([[0,0,0],[0,.08,0]],.004,(MAT,'#a89062'),4)),'herbb');O=np.array([(x,b+2.28,1.2+.05*math.sin(x*9)) for x in np.arange(X[0]+.5,X[2]-.3,.17)]);m.scatter(q,np.array([rotm(m.rg.uniform(0,6))*m.rg.uniform(.8,1.2) for _ in O]),O,tint=.15,cols=[lin(c[i%5]) for i in range(len(O))])
    m=pav(lod,2516,X,Z,.30,.52,2.65,.125,lambda s,i:(None if i<2 else D_) if s=='F' else V_ if s!='B' else (W_ if i==2 else V_),'gab',.75,1.05,rooms=((X[2],X[3],Z[0],Z[1]),),inner=(('x',X[2],Z[0],Z[1],1),),boards=[(X[0]+.06,Z[0]+.06,X[2]-.05,Z[1]-.06)],steps=(('F',-1.5,3.),),ceil=False,furn=g)
    for x,k in((X[0]-.02,'v:新設藥局'),(X[2]+.02,'v:萬病回春')):m.push(x,1.62,Z[1]+.17);m.box(-.23,-.86,-.03,.23,.86,-.006,(PLANK,'#6a5038'),.008);pict(m,k,.42,1.62);m.pop()
    m.push(-3.1,0,5.2);Mk.hut_(m,3.8,2.0,1.95) if not lod else (Nd.thatch(m,3.6,2.,1.9,.8,ov=.4,col='#9c8a5e'),[m.tube([[a*1.8,0,q],[a*1.8,1.95,q]],.045,LOG,5) for a in(1,-1) for q in(1,-1)]);m.pop()
    if not lod:
        m.push(-3.1,0,5.2);bench(m,-1.5,1.5,-.2,.6,.46);[Mk.ki(m,-1.15+.76*i,.2,.47,None,.1*i,.8) for i in range(4)];[Mk.dome(m,-1.15+.76*i,.2,.20,.07,.50,q) for i,q in enumerate(('red','soy','brown','barley'))];[Go.basket(m,-1.2+.62*i,.95,.22,.20,0,(MAT,['#8a7a4a','#a8683a','#6a6a40','#b89a60'][i%4])) for i in range(4)];m.pop();m.solid(-4.7,4.9,-1.5,5.9,-1,.6)
    return m
def mij(lod): # rice shop: a tiled range of four bays standing open, sacks two deep, measures, grain spread on round mats before it
    X=np.linspace(-6.4,6.4,5);Z=np.array([-2.2,2.2])
    def g(m,X,Z,b):
        y=b+.006;Mk.sacks(m,X[0]+.7,Z[0]+.8,y,3,2,4);Mk.sacks(m,X[2]+.6,Z[0]+.8,y,4,2,3);[Mk.osack(m,X[1]+.35+.62*i,1.2,['rice','brown','barley','red','soy','rice','brown','barley','rice'][i],.27,.46,y) for i in range(9)];[Mk.osack(m,X[1]+.65+.62*i,.45,['soy','rice','red','rice','barley','brown','rice','soy'][i],.27,.46,y) for i in range(8)]
        sdesk(m,X[0]+1.5,.8,y,.2);mats(m,[(X[0]+1.5,.05)],y);[Mk.meas(m,X[1]+.9+1.5*i,1.72,'rice',y) for i in range(3)];[Mk.ki(m,X[0]+.6+.7*i,1.7,y,['rice','red'][i],.2) for i in range(2)]
    m=pav(lod,2517,X,Z,.24,.36,2.6,.125,lambda s,i:None if s=='F' else V_,'gab',.70,1.05,boards=[(X[0]+.06,Z[0]+.06,X[4]-.06,Z[1]-.06)],steps=(('F',-3.2,2.6),('F',0,2.6),('F',3.2,2.6)),ceil=False,furn=g);board_(m,'s:米廛',.40,2.86,Z[1]+.72,.12)
    c=[('rice',-4.8,4.6),('brown',-3.0,5.2),('red',-1.1,4.7),('barley',.9,5.3),('rice',2.8,4.7),('soy',4.6,5.2)]
    for i,(k,x,z) in enumerate(c):
        n=24 if not lod else 10;m.lathe([(0,.034),(.70,.030),(.78,.045),(.80,.02),(.78,.0)][::-1],(MAT,'#c0a468'),n,x,0,z)
        if not lod:Mk.dome(m,x,z,.62,.10,.035,k)
        else:m.lathe([(.62,.04),(.3,.11),(0,.13)],(CLOTH,{'rice':'#e6dfcc','brown':'#b8925a','red':'#8a3a30','barley':'#c8a868','soy':'#d0b478'}[k]),8,x,0,z)
    return m
def jsn(lod): # straw-shoe maker: a low clay house with a straw roof, shoes in strings on poles, mats and rope, the maker's bench
    m=Mesh(2518,lod);X=[-3.4,-.4,1.5,3.4]
    def f(m,X,d,b):
        m.box(X[0]+.2,b,-1.1,X[1]-.1,b+.02,1.2,(MAT,'#b89c62'),.004,.7);hangp(m,X[0]+.2,X[1]-.1,b+1.75,1.0);[Nd.shoes(m,X[0]+.4,X[1]-.4,.55-.42*i,b+.02,5) for i in range(3)];[coil(m,X[1]+.5+(i%2)*.55,-.6+.6*(i//2),b+.01,.22,5) for i in range(4)];Nd.matr(m,X[1]+.2,X[2]-.2,-1.05,b,5)
    put(m,Nd.cho(lod,2518,X,2.8,lambda s,i:{'F':['O','O','D'],'B':['M','M','W']}.get(s,['M'])[i],f,part=((2,0),),paper=((2,3),),maru=((2,3),),col='#a08c60'),0,0,-.5)
    if not lod:
        for x0,x1 in((-3.3,-1.2),(1.7,3.4)):poles(m,x0,x1,2.35,1.5);hangp(m,x0,x1,1.5,2.35);q=proto(Nd.shoe,'shoe');O=[];M=[];[(O.append((x+.05*(j%2),1.38-.13*j,2.35+.05*((j%2)*2-1))),M.append(rotm(PI/2*(j%2)+.2,-1.35))) for x in np.arange(x0+.2,x1-.1,.26) for j in range(7)];m.scatter(q,np.array(M),np.array(O),tint=.18,cols=[lin('#c8ac70')]*len(O))
        Mk.matg(m,-1.0,1.5,1.7,3.0);Nd.shoes(m,-.9,1.4,2.7,.02,4);Nd.shoes(m,-.9,1.4,2.2,.02,3)
    return m
def awl(lod,seed,L,seams): # long awning of straw mats on poles along the road; the wares under it are the shared ones of the streets
    m=Mesh(seed,lod);w=L/seams
    if lod:
        for x in np.linspace(-L/2,L/2,seams+1):[m.tube([[x,-.2,z],[x,h,z]],.035,LOG,5) for z,h in((-1.55,2.62),(1.55,2.25))]
        P=[[-L/2-.2,2.24,1.8],[L/2+.2,2.24,1.8],[L/2+.2,2.66,-1.7],[-L/2-.2,2.66,-1.7]];m.quad(*P,(MAT,'#a08850'),seg=2);m.quad(*[[a,b-.02,c] for a,b,c in P[::-1]],(MAT,'#80683c'),seg=2);return m
    for i in range(seams):m.push(-L/2+w*(i+.5),0,0);Mk.shade(m,w-.12,3.2,2.24+.05*(i%2),2.64,'mat',['#a8905c','#9c8450','#b09a64'][i%3]);m.pop()
    return m
def kyo(lod): # Gyeonggyo, the stone bridge on the road from the gate: long slabs on three rows of posts. The road runs along x. That a bridge stood here is recorded, not its form
    m=Mesh(2521,lod);rg=m.rg;L,Wd=5.4,5.2;X=(-3.6,0,3.6)
    for x in X:[m.box(x-.22,-2.6,z-.36,x+.22,-.46,z+.36,(GRAN,'#b4a898'),.05 if not lod else 0,.5) for z in np.linspace(-Wd+.6,Wd-.6,5)];m.box(x-.30,-.50,-Wd,x+.30,-.18,Wd,(GRAN,'#bcb0a0'),.05 if not lod else 0,.6)
    n=17 if not lod else 1;E=(-L,-1.8,1.8,L)
    for i in range(n):
        a=-Wd+i*2*Wd/n
        for x0,x1 in zip(E[:-1],E[1:]):m.box(x0+.01,-.19,a+.012,x1-.01,.05+rg.uniform(-.012,.012),a+2*Wd/n-.012,(GRAN,rg.choice(['#c4b8a6','#b4a896','#cabfae'])),.03 if not lod else 0,.6,ax=0)
    for s in(1,-1):m.box(-L,.03,s*Wd-.17,L,.30,s*Wd+.17,(GRAN,'#b8ac9c'),.04 if not lod else 0,.6)
    for s in(1,-1):m.box(s*L-.35 if s>0 else -L-.35,-2.6,-Wd-.5,s*L+.35 if s>0 else -L+.35,.0,Wd+.5,(GRAN,'#a89c8c'),.03 if not lod else 0,.7)
    m.floor(-L-.3,-Wd,L+.3,Wd,.05);[m.solid(-L,s*Wd-.17,L,s*Wd+.17,-1,.95) for s in(1,-1)];return m
def bow(lod): # rack on the archery ground: strung horn bows hung on a rail, quivers with arrows below
    m=Mesh(2523,lod);WD=(FINE,'#8a6a48');BR=(FINE,'#b8925a');DK=(FINE,'#4a3020');q=9 if not lod else 5;W2=1.75
    for s in(1,-1):m.tube([[s*W2,-.4,0],[s*W2,1.62,0]],[.05,.04],WD,q,seg=1);[m.tube([[s*W2,.9,0],[s*W2,-.1,t*.42]],.026,WD,q,seg=1) for t in(1,-1)]
    for y in(1.5,.42):m.tube([[-W2-.14,y,0],[W2+.14,y,0]],.032,WD,q,seg=1)
    H=[(-.075,.60),(-.02,.555),(.015,.50),(.085,.42),(.155,.31),(.175,.19),(.155,.08),(.135,0)];H=H+[(a,-b) for a,b in H[-2::-1]];r=[.008,.010,.012,.014,.015,.015,.017,.019];r=r+r[-2::-1]
    if not lod:H,r=[[v for a,b in zip(L,L[1:]) for v in((a*.75+b*.25),(a*.25+b*.75))] for L in(np.array(H),np.array(r))]
    for i in range(8):
        x=-1.46+i*.40;m.push(x,.90,.055+.01*(i%2),0);k=1 if i%3 else -1
        m.tube([[k*a,b,0] for a,b in H],r,(BR,DK,(FINE,'#7a5a34'))[i%3],7 if not lod else 4,seg=.3);m.tube([[k*a,b,0] for a,b in(H[13:17] if not lod else H[6:9])],[.023]*(3 if lod else 4),(CLOTH,'#7c3026'),7 if not lod else 4,seg=.3);m.tube([[k*.012,.50,0],[k*.004,0,0],[k*.012,-.50,0]],.0035,(FINE,'#d8cba8'),4 if not lod else 3,seg=1);m.tube([[k*-.01,.52,0],[k*-.01,.60,-.05]],.012,WD,5 if not lod else 3,seg=1);m.pop()
    for i in range(5): # quivers of leather lean on the lower rail, feathered ends up
        x=-1.2+i*.6+.05*(i%2);a=.30;P=lambda t,o=0,u=0:[x+o,.04+t*math.cos(a),.36-t*math.sin(a)+u];m.tube([P(0),P(.62)],[.055,.068],(FINE,('#5a2c1c','#3a2418','#6a3a20')[i%3]),10 if not lod else 5,seg=.4);[m.tube([P(t),P(t+.03)],.071,(FINE,'#a8853c'),10 if not lod else 5,seg=.4) for t in(.05,.55)]
        for j in range(9 if not lod else 3):
            u=j*2.4;o,w=.045*math.cos(u)*(j%3+1)/3,.045*math.sin(u)*(j%3+1)/3;m.tube([P(.4,o,w),P(.90+.02*(j%3),o*1.3,w*1.3)],.0045,(FINE,'#caa86a'),4,seg=1);m.tube([P(.80+.02*(j%3),o*1.27,w*1.27),P(.88+.02*(j%3),o*1.3,w*1.3)],[.014,.011],(FINE,('#ece6d6','#8a8278')[j%2]),4,seg=1)
    m.solid(-W2-.1,-.4,W2+.1,.42,-1,1.5);return m
KIND=dict(bow=bow,yem=yem,shd=shd,pjm=pjm,sam=sam,gpg=gpg,pvo=pvo,pdo=pdo,swj=swj,cyj=cyj,mhg=mhg,mst=mst,tnt=tnt,ban=ban,sau=sau,yak=yak,mij=mij,jsn=jsn,kyo=kyo,awa=lambda l:awl(l,2519,10.2,2),awb=lambda l:awl(l,2520,15.3,3))
OWN=set(KIND);RAW={'yem','awa','awb','kyo','tnt','swj','bow'};DULL={'jsn','mij','cyj','pvo'};SHR={'shd','pjm','sam','mhg','ban','sau'};KEEP=Oe.KEEP+Mk.KEEP+('herbb','shoe') if hasattr(Mk,'KEEP') else Oe.KEEP+('herbb','shoe')
def build(kind='yem',lod=0): # paint and wear as in dongbu.py; fresh wood toned as in gang.py
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);g0=Mk.g_;Mk.g_=grain;Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:k=np.asarray(c)[:,3]==256;c[k,3]=MAT;c[k,:3]*=1.35 # coarse straw weave: here the picture of the mats
        for c in m.c if kind not in RAW else ():c=np.asarray(c);k=c[:,3]==FINE;c[k,:3]*=(.95,1.32,1.85)
        return m
    finally:Mk.g_=g0;Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
