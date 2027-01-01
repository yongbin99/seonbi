# The valleys under Inwangsan, called Utdae, as in early summer 1800: Cheongpunggye, the garden of the Kim family; Ongnyudong with the pavilion Cheonghwigak; Songseogwon, house of the poet Cheon Su-gyeong; the gorge Suseongdong with the bridge Giringyo; the cliff Pirundae. build(kind, lod). Front of every model is +z.
# Recorded (an account of 1766, after Lee and Lee 2011): Taegojeong, a straw-roofed pavilion of more than one kan and less than two; three square ponds that run over one into the next; the flat rock for the zither; Cheongpungjigak, a raised house with a hall of four kan, rooms of two and half a kan in front of them, its board and the king's writing in red and blue silk; the terrace of three steps; the shrine with the likeness of Kim Sang-yong; the two carved rocks.
# Recorded elsewhere: Jang Hon's house of three rooms; the poets on the broad rock under the cliff (painting of 1791); Giringyo, whole stones laid over the gorge; the letters of Pirundae.
# Guessed: all measures and heights, the furniture, the shape of every rock, the houses of Cheon Su-gyeong and Jang Hon apart from what is said above, Cheonghwigak apart from its rock and its pond. The likeness in the shrine is a sheet drawn for another hall. The letters of Songseogwon were cut in 1817 and are not shown.
from seobu import *
import seobu as Se,bukbu as Bu,jaha as Jh,huwon as Hu,bukchon as Bk,dongnam as Dn,goods as Go,market as Mk,jongmyo as J,gwana as Gw
RK=Jh.RK;RK2=Jh.RK2;RK3=(GRAN,'#cdc3b2');INK=(CLOTH,'#26231f');RU=(CLOTH,'#a83a30')
n_=lambda m,q,l=9:q if not m.lod else l
rocks=lambda m,L,mat=None:[Jh.rock(m,m.rg,x,y,z,a,h,c,mat or (RK2 if s%3 else RK),s,q,n_(m,n,8),flat=f) for x,y,z,a,h,c,s,q,n,f in L]
def sign(m,t,x,y,z,h=.34,c='#1d1a18',ink='#e9dcb0',a=0): # name board, its letters laid on
    w=len(t)*h*1.08+h*.5;m.push(x,y,z,a);m.box(-w/2,-h*.72,-.03,w/2,h*.72,0,(FINE,c),.006 if not m.lod else 0,.5,ax=0)
    if not m.lod:[m.box(*q,(FINE,'#4a2a1c'),.006,.5) for q in((-w/2-.04,-h*.72-.04,-.03,w/2+.04,-h*.72,.022),(-w/2-.04,h*.72,-.03,w/2+.04,h*.72+.04,.022),(-w/2-.04,-h*.72,-.03,-w/2,h*.72,.022),(w/2,-h*.72,-.03,w/2+.04,h*.72,.022))]
    Hu.runs(m,t,0,0,h,z=.006,col=(CLOTH,ink));m.pop()
def bottle(m,x,z,y):m.lathe([(.05,0),(.09,.03),(.10,.14),(.05,.22),(.028,.24),(.035,.30),(.03,.30),(0,.27)],(GLAZE,'#e6ebea'),n_(m,18,8),x,y,z)
def paper(m,x,z,y,a=0,w=.36,l=.62,t=None): # sheet with verses under two stones, ink and brush beside it
    m.push(x,y,z,a);m.box(-w/2,0,-l/2,w/2,.004,l/2,(HANJI,'#efe6d0'),0,.5)
    if not m.lod:
        [m.box(w/2-.06-i*.055,.0045,-l/2+.05,w/2-.045-i*.055,.006,-l/2+.05+m.rg.uniform(.28,l-.12),INK,0) for i in range(int((w-.1)/.055))];[Jh.rock(m,m.rg,s*.10,-.005,-l/2+.03,.035,.03,.025,(STONE,'#4a4a4c'),int(7+s),.1,6) for s in(1,-1)];m.box(w/2+.07,0,-.10,w/2+.20,.03,.10,(STONE,'#26262a'),.006,.3);m.tube([[w/2+.26,.012,-.1],[w/2+.28,.012,.13]],.007,(FINE,'#c8a468'),6)
    m.pop()
# ---- Cheongpunggye
def tgj(lod): # Taegojeong: a little more than one kan, straw roof with a clay finial
    m=Mesh(2701,lod);rg=m.rg;h=1.5;b=.56;w=(FINE,'#8c969e');tier(m,-2.25,2.25,-2.25,2.25,.30,0,rg,cap=.14);m.quad([-2,.302,2],[2,.302,2],[2,.302,-2],[-2,.302,-2],(EARTH2,'#b5a084'),seg=1)
    for x in(-h,h):
        for z in(-h,h):Jh.rock(m,rg,x,.16,z,.25,.30,.25,RK,301,.08,n_(m,9,6));m.tube([[x,.38,z],[x*.99,2.86,z*.99]],[.10,.085],w,n_(m,12,6),seg=.8);m.solid(x-.13,z-.13,x+.13,z+.13,-1,2.6)
    m.box(-h,b-.07,-h,h,b,h,(PLANK,'#a89a80'),.008 if not lod else 0,.7,ax=0);[m.box(-h-.05,b-.17,s*h-.07,h+.05,b-.01,s*h+.07,w,.01,.7,ax=0) for s in(1,-1)];[m.box(s*h-.07,b-.17,-h-.05,s*h+.07,b-.01,h+.05,w,.01,.7,ax=2) for s in(1,-1)]
    m.floor(-h,-h,h,h,b);m.floor(-2.25,-2.25,2.25,2.25,.30);m.box(-.55,.28,h+.08,.55,.43,h+.48,(GRAN,'#b8aea0'),.04,.5);m.floor(-.55,h,.55,h+.48,.43);m.push(0,0,2.25);stairs(m,1.3,.30,0,rg,n=2,run=.32,cheek=False);m.pop()
    for a in(PI/2,PI,-PI/2): # low railing on three sides
        m.push(0,0,0,a);m.solid(-h,h-.05,h,h+.05,-1,b+.9);m.tube([[-h,b+.44,h],[h,b+.44,h]],.034,w,n_(m,8,5));[m.tube([[q,b,h],[q,b+.43,h]],.021,w,6) for q in np.linspace(-h+.2,h-.2,9) if not lod];m.pop()
    for s in(1,-1):m.tube([[-h-.35,2.84,s*h],[h+.35,2.84,s*h]],.075,w,n_(m,9,5));m.tube([[s*h,2.92,-h-.35],[s*h,2.92,h+.35]],.07,w,n_(m,9,5))
    Nd.thatch(m,3.1,3.1,3.14,1.45,ov=.85,col='#a8905e');Hu.fin(m,(0,4.55,0),.62);sign(m,'太古亭',0,2.62,h+.12,.26)
    if lod:return m
    mats(m,[(-.75,-.6),(.75,-.6),(-.72,.7)],b+.005);sdesk(m,.72,.75,b+.008,-.5);Hs.soban(m,-.02,-.15,b+.01,.3);bottle(m,.34,.12,b+.01);Go.brazier(m,-1.2,-1.2,b);return m
def cpg(lod): # Cheongpungjigak: hall of four kan, two rooms to the right of it, half a kan of floor before the rooms; raised on stones
    X=[-3.9,-1.3,1.3,3.9];Z=[-2.5,0,2.5];t=.40;b=1.62;hc=2.65
    def g(m,X,Z,b):
        k=b+.013;y=b+.006
        m.push(X[2]-.13,b+2.06,0,-PI/2);m.box(-1.25,-.36,-.03,1.25,.36,0,(CLOTH,'#2f4f86'),.004,.6);m.box(-1.14,-.27,0,1.14,.27,.008,RU,.002,.6);Hu.runs(m,'淸風溪',0,0,.46,z=.012,col=(CLOTH,'#e8c878'),step=1.5);m.pop() # the king's writing in its silk
        mats(m,[(X[0]+.9,-1.3),(X[0]+2.0,-1.5),(X[0]+.9,1.2),(X[1]+1.2,1.1),(X[1]+1.3,-1.4)],y);Bk.baduk(m,X[0]+2.9,-.2,y,.3);Hs.soban(m,X[0]+1.4,.1,y,.2);bottle(m,X[0]+1.75,.35,y);J.zither(m,X[1]+1.2,Z[0]+.7,y);Na.seat(m,X[1]+1.2,-.55,y,0,'#355a48','#c8a04a',1.3,.75)
        sdesk(m,X[2]+1.3,-1.2,k,0);Na.seat(m,X[2]+1.3,-1.9,k,0,'#5a4a78','#c8a04a',1.1,.6);bookrack(m,X[3]-.34,-1.2,k,-PI/2,1.5,1.4,5);Na.pscreen(m,X[2]+1.3,Z[1]+.34,k,['ink%d'%(i%4) for i in range(5)],.42,1.3);mats(m,[(X[2]+1.3,1.3)],k);Hs.quilt(m,X[3]-.5,k,.6,-PI/2,['#7a8aa0','#c8b890'],w=.8);Hs.lampstand(m,X[2]+.4,2.0,k)
    m=pav(lod,2702,X,Z,t,b,hc,.15,lambda s,i:('rail' if i==0 else None if i==1 else DO) if s=='F' else ('lift' if i!=(0 if s=='B' else 9) else W_) if s=='B' else ('rail' if s=='L' else W_),'hip',out=.95,ov=1.35,hr=2.6,figs=3,big=.72,ceil=False,furn=g,boards=[(X[0]+.08,Z[0]+.08,X[2]-.07,Z[2]-.08)],rooms=((X[2],X[3],Z[0],Z[2]),),inner=(('x',X[2],Z[0],Z[1],1),('x',X[2],Z[1],Z[2],0),('z',Z[1],X[2],X[3],1)),steps=())
    rg=m.rg;c=(GRAN,'#b6ab9b') # earth and stone under the rooms with the fire hole at the side, floor before them
    [m.box(*q,(GRAN,'#a89c8a'),0,1.2) for q in((X[2]-.1,t,Z[0]-.06,X[3]+.06,b-.14,Z[2]+.06),)] if lod else ([st2(m,X[2]-.1,X[3]+.06,t+i*.36,t+(i+1)*.36,Z[2]+.06,rg) for i in range(3)],[(m.push(0,0,0,a),st2(m,l0,l1,t+i*.36,t+(i+1)*.36,o,rg),m.pop()) for a,l0,l1,o in((PI/2,Z[0]-.06,Z[2]+.06,X[3]+.06),(PI,-X[3]-.06,-X[2]+.1,-Z[0]+.06),(-PI/2,Z[0]-.06,Z[2]+.06,-X[2]+.1)) for i in range(3)])
    m.box(X[3]+.04,t,-1.55,X[3]+.10,t+.62,-.95,(CLOTH,'#1a1512'),0,1);m.solid(X[2]-.1,Z[0],X[3]+.1,Z[2]+.06,-1,b-.1)
    w=(PLANK,'#c0ae90');m.box(X[2],b-.16,Z[2]+.1,X[3]+.1,b-.04,Z[2]+1.15,w,.008,.7,ax=0);m.floor(X[2]-.1,Z[2],X[3]+.1,Z[2]+1.15,b-.04);[m.box(x-.07,t,Z[2]+.98,x+.07,b-.16,Z[2]+1.12,(FINE,'#a8acac'),.01,.7) for x in(X[2]+.1,X[3]-.05)];nangan(m,(X[2]+1.0,Z[2]+1.06),(X[3]+.05,Z[2]+1.06),b-.04,.5);m.push(0,0,0,PI/2);nangan(m,(-Z[2]-1.06,X[3]+.05),(-Z[2]-.15,X[3]+.05),b-.04,.5);m.pop()
    m.push(0,0,Z[2]+.18);stairs(m,1.7,b-.03,0,rg,n=8,run=.30,cheek=False);m.pop();m.floor(-.85,Z[2]-.1,.85,Z[2]+.3,b-.02)
    sign(m,'靑楓池閣',0,b+hc-.20,Z[2]+.30,.40);m.push(0,0,0,PI/2);sign(m,'嘯傲軒',0,b+hc+.0,X[3]+.34,.32);m.pop();return m
def pds(lod): # Josim, Hambyeok, Cheokgeum: each of the three ponds runs over into the next. They go down toward +z
    m=Mesh(2703,lod);rg=m.rg;c=(GRAN,'#c4baa9');w=2.15;D=7.2;F_=.54
    def water(x0,z0,x1,z1,y0,y1=None):y1=y0 if y1 is None else y1;m.quad([x0,y1,z1],[x1,y1,z1],[x1,y0,z0],[x0,y0,z0],(GLAZE,'#1c2f2a'),seg=1. if not lod else 4)
    for k,t in enumerate(('照心','涵碧','滌衿')):
        cz=(k-1)*D;y=-(k-1)*F_;m.push(0,y,cz)
        for q in((-w-.36,-w-.36,w+.36,-w),(-w-.36,w,w+.36,w+.36),(-w-.36,-w,-w,w),(w,-w,w+.36,w)):
            ax=0 if q[2]-q[0]>q[3]-q[1] else 2;n=4 if not lod else 1
            for i in range(n):a=list(q);l=(q[2+ax//2]-q[ax//2])/n;a[ax//2]=q[ax//2]+l*i+.006;a[2+ax//2]=q[ax//2]+l*(i+1)-.006;m.box(a[0],-.9,a[1],a[2],.24+rg.uniform(-.015,.015),a[3],c,.03 if not lod else 0,.7,ax=ax)
            m.floor(*q,.24)
        water(-w,-w,w,w,.10);m.solid(-w,-w,w,w,-1,1.1);m.push(-w-.18,.246,0,0,0) if 0 else None
        if not lod:
            m.push(w+.18,.258,0,-PI/2,-PI/2);Hu.runs(m,t,0,0,.24,z=.004,vert=False);m.pop()
            if k:Hu.lotus_(m,[(rg.uniform(-w+.3,w-.3),.105,rg.uniform(-w+.3,w-.9)) for _ in range(16 if k==1 else 9)],.16,.30)
            rowof(m,proto(Hu.tuft,'tuft'),[(s*(w+.55),0,rg.uniform(-w,w)) for s in(1,-1) for _ in range(8)],(.6,1.1))
        m.pop()
        if k<2: # spout, channel, water
            z0,z1=cz+w-.05,cz+D-w+.1;y0,y1=y+.17,y-F_+.20
            for s in(1,-1):m.tube([[s*.25,y0+.02,z0],[s*.25,y1+.02,z1]],.085,c,n_(m,8,4),seg=.9)
            water(-.2,z0,.2,z1,y0-.03,y1-.01);m.box(-.26,y0-.16,z0-.02,.26,y0-.05,z0+.5,c,.02,.5)
            if not lod:[m.tube([[rg.uniform(-.16,.16),y1+.0,z1-.02],[rg.uniform(-.16,.16),y1-.06,z1+.10],[rg.uniform(-.16,.16),y-F_+.10,z1+.16]],.018,(CLOTH,'#dfe9ea'),5) for _ in range(9)]
    z0=-D-w-4.2 # the feed from the stream
    for s in(1,-1):m.tube([[s*.25,F_+.62,z0],[s*.25,F_+.24,-D-w]],.09,c,n_(m,8,4),seg=.9)
    water(-.2,z0,.2,-D-w+.05,F_+.58,F_+.19);return m
def tgs(lod): # Tangeumseok, the flat rock on which the zither was played
    m=Mesh(2704,lod);P=Jh.rock(m,m.rg,0,-.55,0,2.7,1.5,1.75,RK3,311,.05,n_(m,34,11),flat=.40);rocks(m,((3.0,-.4,-.9,.8,.9,.7,312,.13,16,None),(-2.9,-.4,.8,.7,.7,.6,313,.13,16,None)));m.floor(-2.0,-1.2,2.0,1.2,.43);y=.45
    if not lod:m.box(-1.25,y-.02,-.75,1.05,y+.008,.72,(MAT,'#cdb67e'),.003,.7);J.zither(m,-.1,.25,y,.04);bottle(m,1.5,-.2,y-.03)
    return m
def nys(lod): # shrine with the likeness of Kim Sang-yong (1561-1637), who blew himself up on the south gate of Ganghwa when it fell
    X=bay(3,6.0,1.2);Z=np.array([-1.9,1.7]);t=.66;b=.84;hc=2.75;
    def g(m,X,Z,b):
        y=b+.012;ftile(m,X[0]+.1,Z[0]+.1,X[3]-.1,Z[1]-.1,b+.004);w,h=1.02,1.67;z=Z[0]+.24;y0=b+.92;m.box(-w/2-.07,b+.78,z-.012,w/2+.07,b+2.72,z,(CLOTH,'#3a5a78'),.002,.5);[m.tube([[-w/2-.13,q,z+.01],[w/2+.13,q,z+.01]],.018,(FINE,'#4a2a1a'),8) for q in(b+.76,b+2.74)];m.quad([-w/2,y0,z+.004],[w/2,y0,z+.004],[w/2,y0+h,z+.004],[-w/2,y0+h,z+.004],(HANJI,'#cbb48a'),seg=2);art(m,[-w/2,y0,z+.007],[w/2,y0,z+.007],[w/2,y0+h,z+.007],[-w/2,y0+h,z+.007],'g:po0','#f4efe4',seg=9)
        for s in(1,-1):m.grid(np.array([[[s*(.62+.22*u+.02*math.sin(u*25)),b+2.8-v*2.0,z+.10+.03*math.sin(u*25)] for v in(0,1)] for u in np.linspace(0,1,14)]),np.array([[[u*.3,v*2.] for v in(0,1)] for u in np.linspace(0,1,14)]),(CLOTH,'#6a4a7a'),flip=s<0)
        table(m,0,Z[0]+1.05,y,1.5,.6,.76,LACB_);[Na.candle(m,s*.95,Z[0]+1.05,y,1.1) for s in(1,-1)];table(m,0,Z[0]+1.85,y,.62,.38,.48,LACR_);m.push(0,y+.48,Z[0]+1.85);cens(m,.24);m.pop();mats(m,[(0,Z[0]+2.7)],y);J.cab(m,X[0]+.8,Z[0]+.5,y,1.0,1.5,.6,'#5a1a12')
    m=pav(lod,2705,X,Z,t,b,hc,.15,lambda s,i:dict(style='plank',open_=int(i==1)) if s=='F' else V_,'gab',out=.85,ov=1.2,boards=[],steps=(('F',0,1.8),),ceil=False,furn=g);sign(m,'凜然祠',0,b+hc+.02,Z[1]+.40,.42);return m
def hsd(lod): # Hoesimdae, the terrace of three steps, its stair at the side toward the shrine
    m=Mesh(2706,lod);rg=m.rg
    for i,(w,z1,y0,y1) in enumerate(((4.6,3.0,-.5,.62),(4.1,1.1,.62,1.24),(3.6,-.8,1.24,1.86))):
        for a,l,o in((0,w,z1),(PI/2,3.1+z1 if 0 else 0,w),(-PI/2,0,w)):
            m.push(0,0,0,a);x0,x1=(-l,l) if a==0 else((-z1,3.4) if a>0 else(-3.4,z1))
            if lod:m.box(x0,y0,o-.4,x1,y1,o,(GRAN,'#a89c8a'),0,1.2)
            else:[st2(m,x0,x1,y0+(y1-y0)*j/2,y0+(y1-y0)*(j+1)/2,o+.03*(1-j),rg,big=j==1) for j in(0,1)]
            m.pop()
        m.quad([-w+.1,y1-.01,z1-.3],[w-.1,y1-.01,z1-.3],[w-.1,y1-.01,-3.4],[-w+.1,y1-.01,-3.4],(EARTH2,'#a39a80'),seg=1.);m.floor(-w,-3.4,w,z1,y1);m.solid(-w,-3.4,w,z1-.1,-2,y1-.1)
        m.push(1.2,0,z1);stairs(m,1.3,.62,max(y0,0),rg,n=3,run=.30,cheek=False);m.pop()
    if not lod:mats(m,[(-1.6,-2.0),(-.5,-2.2)],1.87);rowof(m,proto(Hu.tuft,'tuft'),[(rg.uniform(-3.4,3.4),y,z) for y,z0,z1 in((.62,1.3,2.6),(1.24,-.6,.7),(1.86,-3,-1.2)) for z in rg.uniform(z0,z1,9)],(.5,1.))
    return m
def dmr(lod): # the rock before the shrine: sun and moon of Great Ming
    m=Mesh(2707,lod);Jh.rock(m,m.rg,0,-.9,-1.2,1.7,3.6,1.8,RK2,321,.07,n_(m,34,10),face=.20);rocks(m,((-1.9,-.7,-1.0,1.1,1.9,1.1,322,.13,20,None),(1.8,-.7,-.8,1.0,1.5,.9,323,.13,20,None)));m.push(0,0,.225);Hu.runs(m,'大明日月',0,1.22,.44,vert=True);m.pop();m.solid(-2.7,-2.6,2.6,-.05,-2,2.5);return m
def bsr(lod): # Cheonyudae, the cliff: pure wind of a hundred generations
    m=Mesh(2708,lod);rg=m.rg;Jh.rock(m,rg,0,-1.4,-2.6,6.0,7.6,3.6,RK,331,.06,n_(m,48,13),flat=5.9,face=.50);rocks(m,((-6.6,-1.2,-2.4,3.4,6.4,2.8,332,.12,28,4.4),(6.4,-1.2,-2.8,3.6,7.4,3.0,333,.12,28,5.2),(-3.9,-.8,.9,1.5,1.7,1.0,334,.13,20,None),(4.4,-.8,.8,1.7,2.0,1.1,335,.13,20,None),(-9.2,-1,-1.6,2.0,3.6,1.9,336,.14,22,None),(9.3,-1,-1.8,2.0,4.0,1.9,337,.14,22,None)),None)
    m.push(0,0,.535);Hu.runs(m,'百世淸風',0,2.55,1.12,step=1.12);m.pop();m.solid(-10.5,-5.5,10.6,.0,-3,5);m.solid(-5,.2,-2.8,1.7,-2,1);m.solid(3,.2,5.8,1.7,-2,1.2);return m
# ---- Songseogwon and Ongnyudong
def ssw(lod): # house of Cheon Su-gyeong, poet and teacher of fifty or sixty boys: kitchen, room, and a wide schoolroom open to the yard
    def g(m,X,d,b):
        k=b+.313;q=(X[1]+X[2])/2;sdesk(m,q,-.35,k,0);mats(m,[(q,-1.0)],k);bookrack(m,X[1]+.5,-d/2+.32,k,0,.8,1.2,3);Hs.quilt(m,X[2]-.5,k,-d/2+.32,0,['#7a8aa0','#c8b890'],w=.6);Hs.lampstand(m,X[1]+.35,.6,k)
        m.box(X[2]+.1,b+.24,-d/2+.1,X[4]-.1,b+.31,d/2-.02,(PLANK,'#a8855c'),.004,.7,ax=0);m.floor(X[2],-d/2,X[4],d/2,b+.31);y=b+.315
        for i in range(4):
            for j in range(2):
                x=X[2]+.75+i*(X[4]-X[2]-1.5)/3;z=-.55+j*1.05;m.box(x-.30,y+.20,z-.16,x+.30,y+.225,z+.16,(FINE,'#8a5a34'),.005,.5);[m.box(x+s*.26-.018,y,z-.14,x+s*.26+.018,y+.20,z+.14,(FINE,'#7a4a2a'),.004) for s in(1,-1)];Hs.book(m,x-.1,y+.225,z,.1*(i-1),1);mats(m,[(x,z-.42)],y,w=.5,d=.4)
        m.push((X[0]+X[1])/2,0,-d/2+.62);m.box(-.62,b,-.42,.62,b+.46,.42,(EARTHW,'#9a886c'),.06,.5);[m.lathe([(0,.50),(.16,.52),(.24,.58),(.26,.60),(.22,.46),(0,.4)],(BRONZE,'#3a3634'),16,s*.30,b-.02,0) for s in(1,-1)];m.solid(-.62,-.42,.62,.42,-1,1);m.pop();Go.jar(m,X[0]+.4,.9,.5,b)
    return Nd.cho(lod,2711,[-5.0,-2.8,-.4,2.2,4.8],3.2,lambda s,i:{'F':['K','E','O','O'],'B':['M','W','W','W']}.get(s,['M'])[i if s in'FB' else 0],g,part=((1,1),(2,0)),paper=((1,2),),R=1.45,hc=2.15,col='#ac9466')
def iie(lod): # Ieeom, house of the proof-reader Jang Hon: "a broken house of three rooms, and no more"
    def g(m,X,d,b):
        k=b+.313;q=(X[0]+X[1])/2;sdesk(m,q,-.25,k,0);mats(m,[(q,-.85)],k);bookrack(m,X[0]+.5,-d/2+.3,k,0,.8,1.3,4);rg=m.rg
        [[m.box(X[1]-.52+rg.uniform(-.02,.02),k+j*.03,z-.15,X[1]-.20,k+j*.03+.028,z+.15,(HANJI,['#d8c79a','#c8b588','#e0d2ac','#8a7a5a'][(i+j)%4]),.003 if not lod else 0,.4) for j in range((14,8,11)[i])] for i,z in enumerate((-.85,-.45,.0))]
        q=(X[1]+X[2])/2;Hs.quilt(m,X[1]+.5,k,-d/2+.3,0,['#8a8f86','#d8ccb0'],w=.6);mats(m,[(q,.1)],k);Hs.lampstand(m,X[2]-.35,-.6,k);Bk.sewing(m,q+.3,.5,k)
        m.push((X[2]+X[3])/2,0,-d/2+.6);m.box(-.6,b,-.42,.6,b+.46,.42,(EARTHW,'#9a886c'),.06,.5);[m.lathe([(0,.50),(.16,.52),(.24,.58),(.26,.60),(.22,.46),(0,.4)],(BRONZE,'#3a3634'),16,s*.28,b-.02,0) for s in(1,-1)];m.solid(-.6,-.42,.6,.42,-1,1);m.pop();Go.jar(m,X[3]-.4,.7,.5,b)
    return Nd.cho(lod,2712,[-3.3,-1.1,1.1,3.3],2.7,lambda s,i:{'F':['E','D','K'],'B':['W','W','M']}.get(s,['M'])[i if s in'FB' else 0],g,part=((1,0),(2,1)),paper=((0,1),(1,2)),maru=((0,2),),R=1.30,hc=2.02,col='#9c8454')
def grk(lod): # the cliff under the house and the broad rock at its foot where the poets met; paper, ink, wine. y=0 is the top of the broad rock
    m=Mesh(2713,lod);rg=m.rg
    rocks(m,((-5.6,-1.6,-6.6,5.2,7.6,3.0,341,.09,38,4.9),(3.4,-1.6,-7.0,5.8,8.2,3.2,342,.09,40,5.2),(-10.6,-1.6,-5.4,3.2,5.4,2.6,343,.13,26,3.0),(10.0,-1.6,-5.6,3.4,6.0,2.8,344,.13,26,3.4),(-1.2,-1.4,-4.2,2.2,3.0,1.4,345,.12,24,None)))
    for x,z,a,h,c,t,s in((0,0,7.4,2.2,3.5,0.,351),(-7.6,1.2,3.6,1.8,2.6,-.26,352),(7.4,1.4,3.8,1.8,2.7,-.34,353),(1.0,4.2,5.4,1.8,1.9,-.55,354)):q_=Jh.rock(m,rg,x,t-h*.62,z,a,h*1.25,c,RK if s%2 else RK3,s,.085,n_(m,40,12),flat=t-.06);Q=q_ if s==351 else Q;m.floor(x-a*.78,z-c*.76,x+a*.78,z+c*.76,t)
    m.solid(-13,-9.5,13,-4.6,-3,5);m.solid(-3,-5.2,.8,-3.2,-3,1.4);m.solid(-13,-5,-8.4,-3.4,-3,2);m.solid(7.6,-5,12.6,-3.4,-3,2)
    if lod:return m
    Q=Q.reshape(-1,3);top=lambda x,z,r=.6:float(Q[np.hypot(Q[:,0]-x,Q[:,2]-z)<r][:,1].max())
    def on(x,z,f,r=.6):m.push(x,top(x,z,r)+.004,z);f();m.pop()
    for x0,x1,z0,z1 in((-3.6,-.9,-1.6,.6),(-.3,2.6,-1.4,.9)):on((x0+x1)/2,(z0+z1)/2,lambda:Mk.matg(m,-(x1-x0)/2,(x1-x0)/2,-(z1-z0)/2,(z1-z0)/2,0,'#cdb67e'),1.6)
    A_=top(-2.25,-.5,1.6)+.03;B_=top(1.15,-.25,1.6)+.03
    [paper(m,x,z,A_ if x<0 else B_,a) for x,z,a in((-2.9,-.1,.2),(-1.7,-.8,-.3),(.5,-.6,.1),(1.6,.1,-.5))];on(-4.6,.5,lambda:paper(m,0,0,0,.7));Hs.soban(m,-1.5,.2,A_,.3);Hs.soban(m,1.1,-.9,B_,-.2);bottle(m,-1.1,.35,A_);bottle(m,1.5,-1.0,B_);on(3.9,-.6,lambda:J.zither(m,0,0,0,.3),.8);on(4.4,.9,lambda:Go.basket(m,0,0,.24,.22,0));return m
def chw(lod): # Cheonghwigak on its flat rock beside the stream
    X=[-2.5,0,2.5]
    def g(m,X,Z,b):y=b+.006;mats(m,[(-1.5,-.4),(-.6,.4),(1.2,-.3)],y);Hs.soban(m,-.9,-.5,y,.2);bottle(m,-.5,-.55,y);sdesk(m,1.3,.45,y,PI);Bk.baduk(m,1.9,-.5,y,.1) if 0 else None
    m=pav(lod,2714,X,[-1.5,1.5],.22,.74,2.5,.125,lambda s,i:(None if i==0 else 'rail') if s=='F' else 'rail','hip',out=.55,ov=1.05,hr=1.6,figs=0,big=.55,lift=.38,steps=(),ceil=False,furn=g);m.push(-1.25,0,2.05);stairs(m,1.2,.22,-.1,m.rg,n=2,cheek=False);m.pop();m.box(-1.8,.2,1.6,-.7,.50,2.0,(GRAN,'#c8beae'),.03,.6);m.floor(-1.8,1.4,-.7,2.0,.5)
    rocks(m,((0,-1.5,0,4.4,2.5,3.1,361,.05,34,.10),(4.3,-1.5,1.6,1.9,2.4,1.5,362,.12,22,None),(-4.2,-1.4,-1.4,1.7,2.2,1.4,363,.12,22,None)));m.floor(-3.5,-2.4,3.5,2.4,.12);sign(m,'淸暉閣',0,3.3,1.5+.34,.36);return m
def okr(lod): # the rock with the name of the valley
    m=Mesh(2715,lod);Jh.rock(m,m.rg,0,-1.0,-1.7,3.0,4.6,2.3,RK,371,.07,n_(m,36,11),face=.30);rocks(m,((-3.2,-.9,-1.4,1.9,2.9,1.5,372,.13,24,None),(3.1,-.9,-1.6,2.0,3.4,1.6,373,.13,24,None)));m.push(0,0,.33);Hu.runs(m,'玉流洞',0,1.72,.74);m.pop();m.solid(-4.6,-3.4,4.6,-.05,-2,3);return m
# ---- Suseongdong
def grg(lod): # Giringyo: two whole stones laid side by side over the narrowest place. The path runs along x, y=0 is their top
    m=Mesh(2721,lod);rg=m.rg;c=(GRAN,'#d2c8b8')
    for z0,z1,l,o in((-.66,-.03,3.05,.06),(.02,.62,2.92,-.08)):m.box(-l+o,-.40,z0,l+o,rg.uniform(-.015,.015),z1,c,.06 if not lod else 0,.8,ax=0)
    rocks(m,((-4.0,-3.4,0,2.3,5.4,2.5,381,.08,32,-.36),(4.1,-3.4,-.2,2.4,5.4,2.5,382,.08,32,-.34),(-3.4,-3.6,2.9,1.9,4.4,1.7,383,.12,24,None),(3.6,-3.6,-3.0,2.0,4.6,1.6,384,.12,24,None),(-3.6,-3.6,-3.0,1.8,4.0,1.5,385,.12,24,None),(3.6,-3.6,2.9,1.8,3.9,1.6,386,.12,24,None)));m.floor(-3.1,-.66,3.1,.62,0);m.floor(-6,-1.6,-2.4,1.6,-.02);m.floor(2.4,-1.6,6,1.6,-.02)
    return m
def gorge(lod,seed,L): # one side of the gorge, water along its foot (+z); y=0 is the bed
    m=Mesh(seed,lod);rg=m.rg
    for i,(x,z,a,h,c,f,t) in enumerate(L):Jh.rock(m,rg,x,-1.2,z,a,h+1.2,c,RK if i%3==0 else RK2 if i%3==1 else RK3,seed*2+i,.09 if f is not None else .13,n_(m,34 if a>3 else 22,10 if a>3 else 7),flat=t,face=f)
    m.solid(-6.6,-5,6.6,.1,-3,4);return m
SGA=((-3.0,-2.2,4.4,5.6,2.9,.35,4.4),(3.6,-2.4,4.2,6.6,3.0,.15,5.2),(-5.6,-.4,2.0,2.4,1.5,None,1.5),(.5,-.1,1.9,1.6,1.1,None,1.0),(5.9,-.3,1.9,2.9,1.5,None,None),(-.6,-4.2,3.2,7.2,2.4,None,None),(2.4,.8,.9,.9,.7,None,None))
SGB=((-3.8,-2.3,4.0,4.4,2.8,.2,3.4),(3.0,-2.1,4.8,5.0,2.8,.4,3.8),(0,-.3,2.6,2.1,1.5,None,1.4),(-6.0,-.3,1.8,3.2,1.5,None,None),(5.9,-.2,1.9,1.7,1.4,None,1.1),(3.6,-4.3,3.0,6.2,2.3,None,None),(-2.2,.9,.8,.8,.7,None,None))
def sgf(lod): # the fall at the head of the gorge, lower than the one outside Changuimun
    m=Jh.dnp(lod)
    for p in m.p:p[:,1]*=.62
    return m
# ---- Pirundae and the flower viewers
def prd(lod): # the cliff behind the old house of Yi Hang-bok
    m=Mesh(2731,lod);rg=m.rg;Jh.rock(m,rg,0,-1.4,-2.5,5.4,7.4,3.3,RK2,391,.06,n_(m,46,13),face=.45);rocks(m,((-6.0,-1.2,-2.4,3.3,6.0,2.7,392,.12,28,3.9),(6.1,-1.2,-2.2,3.4,5.4,2.7,393,.12,28,3.3),(-3.4,-.8,1.0,1.4,1.4,.9,394,.13,20,.5),(3.9,-.8,1.0,1.9,1.5,1.1,395,.13,20,.55),(-9.0,-1,-1.4,1.9,3.0,1.8,396,.14,22,None),(9.1,-1,-1.5,2.0,3.3,1.8,397,.14,22,None)))
    m.push(-1.5,0,.48);Hu.runs(m,'弼雲臺',0,2.55,.86,vert=True);m.pop();m.solid(-10.3,-5,10.4,.0,-3,5);m.solid(-4.4,.3,-2.5,1.6,-2,.5);m.solid(2.6,.3,5.2,1.8,-2,.55);return m
def pic(lod): # an outing: awning, mats, food boxes, wine, a zither, paper for verses
    m=Mesh(2732,lod);Mk.shade(m,4.4,3.2,2.05,2.35,'cloth','#e9e3d2')
    if lod:m.quad([-2,.02,1.3],[2,.02,1.3],[2,.02,-1.3],[-2,.02,-1.3],(MAT,'#cdb67e'),seg=3);return m
    Mk.matg(m,-2.0,2.0,-1.3,1.3,0,'#cdb67e');y=.03;Hs.soban(m,-.6,-.1,y,.1);Hs.soban(m,.7,.2,y,-.3);bottle(m,-.1,.3,y);J.zither(m,1.1,-.85,y,.1);paper(m,-1.4,.5,y,.3)
    for j in range(3):m.box(-1.75,y+j*.13,-1.05,-1.40,y+j*.13+.12,-.70,(FINE,'#7a2418'),.008,.4)
    Go.basket(m,1.7,1.0,.22,.20,y);return m
def apb(lod): # the apricots are ripe: ladder under the tree, full baskets
    m=Mesh(2733,lod);rg=m.rg;w=(FINE,'#b09878');P=[[(-.28+s*.0+(.56 if s>0 else 0)),0,.9] for s in(-1,1)]
    for s in(1,-1):m.tube([[s*.27,-.05,.95],[s*.20,3.1,-.25]],.032,w,n_(m,8,5),seg=1)
    [m.tube([[-.27+.02*i,.25+i*.36,.84-i*.14],[.27-.02*i,.25+i*.36,.84-i*.14]],.022,w,n_(m,7,4)) for i in range(8)];m.solid(-.3,-.1,.3,1.0,-1,1.6)
    for x,z,r,h in((.95,.7,.30,.24),(1.5,.25,.26,.22),(-.9,.75,.32,.26)):
        Go.basket(m,x,z,r,h,0);Dn.heap(m,x,z,r*.86,r*.86,.11,(MAT,'#c87a28'),h-.05,.0,solid=False) if lod else None
        if not lod:pr=proto(lambda q:q.lathe([(0,-.026),(.018,-.021),(.027,0),(.018,.021),(0,.026)],(CLOTH,'#e0922e'),9),'apri');O=[(x+a*math.cos(t),h-.03+.13*(1-(a/(r*.9))**2)+rg.uniform(-.008,.008),z+a*math.sin(t)) for a,t in zip(r*.86*np.sqrt(rg.uniform(0,1,110)),rg.uniform(0,6.28,110))];rowof(m,pr,O,(.9,1.15),.25)
    return m
def twl(lod,L): # the terrace wall of bukbu.py with the pale trodden earth of this garden behind it
    m=Mesh(2740+int(L),lod);rg=m.rg
    if lod:m.box(-L/2,-3.4,-.6,L/2,.03,0,(GRAN,'#b4a99a'),0,2)
    else:m.box(-L/2,-3.4,-.7,L/2,-.2,-.3,(GRAN,'#8a8478'),0,2,skip='y+');[Bu.st2(m,-L/2,L/2,a,b,o,rg,big=i%2==0) for i,(a,b,o) in enumerate(((-.22,.03,.04),(-.70,-.22,0),(-1.15,-.70,.03),(-1.65,-1.15,.06),(-2.1,-1.65,.09),(-2.65,-2.1,.12),(-3.4,-2.65,.15)))]
    m.quad([-L/2,.0,-.28],[L/2,.0,-.28],[L/2,.0,-4.6],[-L/2,.0,-4.6],(EARTH2,'#ece4d2'),seg=1.4);m.solid(-L/2,-.35,L/2,.05,-4,-.25);m.floor(-L/2,-4.6,L/2,.04,.02);return m
KIND=dict(tgj=tgj,ta=lambda l:twl(l,10.),tb=lambda l:twl(l,5.),tc=lambda l:twl(l,2.5),cpg=cpg,pds=pds,tgs=tgs,nys=nys,hsd=hsd,dmr=dmr,bsr=bsr,ssw=ssw,iie=iie,grk=grk,chw=chw,okr=okr,grg=grg,sga=lambda l:gorge(l,2722,SGA),sgb=lambda l:gorge(l,2723,SGB),sgf=sgf,prd=prd,pic=pic,apb=apb)
OWN=set(KIND)
RAW=OWN-{'cpg','nys','chw'};DULL=set();SHR={'nys'}
KEEP=Se.KEEP+('blrib','apri')
def build(kind='tgj',lod=0): # paint and wear as in dongbu.py: the shrine painted, the houses of bare wood; pictures of the street goods become the shared ones
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
