# The government offices inside Changdeokgung, the residence of the dowager queens and what was left of the old Crown Prince's court, early summer 1800. build(kind, lod). Front of every model is +z.
# Recorded: Gyeongbokjeon nine bays by three with an arm of two bays to the front at both ends, before it a long terrace (the foundations on the great palace painting, 1824-30, drawn after it burnt in 1824); Seonwonjeon nine bays by four, two royal portraits in it about 1800; Imunwon, the office of the royal library, in the old headquarters of the five guards,
# its name board in the king's hand, its stores of books, seals and jade books; Daeyujae, in which the king passed the night before the rites, built out on posts to the middle of the stream; the daily record kept by the scribes of the Royal Secretariat; the sewing women of the office of royal clothing; the thatched plant house with potted flowers; guard huts roofed with bark or straw;
# hedges trained on bamboo frames; Simindang, three bays by three, facing east, burnt in 1780 and never built again. Guessed: all heights, doors and windows, colours, the furniture of every room.
from changui import *
import namdae as Nm,utdae as Ut,jaha as Jh,chang as Ch
MC='#8c2c34';BLUE_='#2a4a6a';GREEN_='#355a48'
def gbj(lod): # Gyeongbokjeon, residence of the dowagers, on a plan like a staple
    m=Mesh(3301,lod);rg=m.rg;t=.92;b=1.50;hc=3.3;w=np.full(9,2.72);w[4]=3.1;X=np.r_[0,np.cumsum(w)];X=X-X[-1]/2;Z=np.array([-4.5,-2.9,2.5,4.1]);T=(X[0]-1.2,X[-1]+1.2,-5.8,5.3);D=X[2]-X[0];L=5.8;z0=4.1;X9=X[9]
    tier(m,*T,t,0,rg);slabs(m,T[0]+.4,T[2]+.4,T[1]-.4,T[3]-.4,t,rg,1.0);[base(m,min(s*(X9+1.0),s*(X[7]-.9)),max(s*(X9+1.0),s*(X[7]-.9)),5.2,z0+L+1.0,.66,rg) for s in(1,-1)]
    tier(m,-6.08,6.08,T[3],11.4,t-.16,0,rg);slabs(m,-5.7,T[3]+.1,5.7,11.0,t-.16,rg,1.0) # the long terrace
    for x,s in((0,3.2),(-3.9,1.6),(3.9,1.6)):m.push(x,0,11.4);stairs(m,s,t-.16,0,rg);m.pop()
    m.push(0,0,T[2],PI);stairs(m,2.2,t,0,rg);m.pop()
    for a in(0,PI):
        zz=(4.22,4.66);m.push(0,0,0,a);e=.5 if a else 0;m.box(-1.2,t-.05,zz[0]+e,1.2,t+.30,zz[1]+e,(GRAN,'#dcd4c8'),.03,.6);m.pop();m.floor(-1.2,-zz[1]-e-.1,1.2,-zz[0]-e+.4,t+.30) if a else m.floor(-1.2,zz[0]-.3,1.2,zz[1],t+.30)
    def f(s,i):
        if s=='F':return V_ if i<2 or i>6 else None
        if s=='B':return W_ if i in(1,2,6,7) else D_ if i==4 else V_
        return V_ if i==1 else None if i==0 else V_
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;zb=Z[1]
        # hall of three bays: screen of peonies, the dowager's seat, a lacquered table, incense
        Na.pscreen(m,0,zb+.45,y,['peo%d'%(i%4) for i in range(8)],.54,1.95);m.box(-1.6,y,zb+.9,1.6,y+.012,zb+2.9,(MAT,'#d6c48a'),.003,.7);Na.seat(m,0,zb+1.6,y+.012,0,MC,'#d8b04a',2.0,1.0);table(m,0,.15,y,1.3,.6,.34,LACR_);m.push(0,y+.34,.15);cens(m,.28);m.pop();[Na.candle(m,s*1.7,zb+1.3,y,1.25) for s in(1,-1)]
        for s in(1,-1):
            [chest_(m,s*(X[6]-.7-j*.85),zb+.55,y,['#8a2418','#1e2c4a'][j],.66,.54) for j in range(2)];J.cab(m,s*(X[6]+.5),0,y,1.1,1.5,.5,LACR) if 0 else None;mats(m,[(s*2.4,.3),(s*2.4,1.4)],y)
        c=(X[6]+X[8])/2 # her own heated room in the east: screen of old coins of long life, chests, bedding
        Na.pscreen(m,c,zb+.42,k,['cha0','cha1','cha2','cha3','cha0','cha1'],.50,1.6);Na.seat(m,c,zb+1.3,k,0,'#a8343c','#d8b85a',1.7,.9);Bk.zelkova(m,X[8]-.42,-.8,k,-PI/2,1.5,1.3);q=Bk.zelkova(m,X[8]-.42,.9,k,-PI/2,1.3,1.1,'#8a4a2a');Hs.quilt(m,X[8]-.42,k+q,.9,-PI/2,['#a8343c','#3c5c88','#d8b85a','#4f7a5a'],w=.95);Na.mirror(m,c-1.5,-1.6,k,.5);Go.brazier(m,c-1.1,.1,k);Hs.lampstand(m,c+1.2,-1.9,k);Hs.soban(m,c+.2,1.0,k,.2);sdesk(m,c,-.3,k,PI,False);mats(m,[(c-.9,1.6),(c+1.1,1.6)],k)
        c=-c # room of the ladies in the west
        for i in range(3):Bk.zelkova(m,-X[8]+.42,-2.0+i*1.5,k,PI/2,1.3,1.25-.1*i,['#7a4426','#8a4a2a','#6a3a22'][i])
        Bk.embro(m,c,-.4,k);Bk.sewing(m,c+1.1,.6,k);Bk.sewing(m,c-.9,.9,k);Hs.lampstand(m,c+1.3,-1.8,k);mats(m,[(c,.5),(c+1.5,1.3),(c-1.2,1.6)],k);shelfstack(m,c,zb+.5,k,0,5)
    z1,z2=Z[1],Z[2];R=((X[1],X[3],z1,z2),(X[6],X[8],z1,z2))
    pav(lod,3301,X,Z,t,b,hc,.20,f,'hip',ov=1.6,hr=3.3,lift=.46,figs=3,big=.95,boards=[(X[3]+.06,z1+.08,X[6]-.06,z2-.02),(X[0]+.08,z1+.08,X[1]-.06,z2-.02),(X[8]+.06,z1+.08,X[9]-.08,z2-.02),(X[2]+.06,z2+.06,X[7]-.06,Z[3]-.08),(X[0]+.08,Z[0]+.08,X[9]-.08,z1-.05)],ceil=False,ground=False,furn=g,m=m,cl=[(x,z) for x in X[1:-1] for z in(z1,z2)],rooms=R,
     inner=tuple(('z',z2,X[i],X[i+1],int(i in(2,6))) for i in(0,1,2,6,7,8))+tuple(('z',z1,X[i],X[i+1],int(i==4)) for i in range(9))+(('x',X[1],z1,z2,0),('x',X[3],z1,z2,1),('x',X[6],z1,z2,1),('x',X[8],z1,z2,0)))
    wall_(m,X,z2,b,hc,skip=());wall_(m,X,z1,b,hc)
    for i in(3,4,5):
        if not lod:Bk.lifted(m,(X[i]+.14,X[i+1]-.14),(b,b+hc-.42),rg,z=z2,tr=.40,hz=.5,hy=.8)
    if not lod:[beamz(m,z1+.1,z2-.1,b+hc-.06,x,.46,.32,'beam') for x in X[3:7]];[beamz(m,z2+.1,Z[3]-.1,b+hc-.16,x,.28,.20,'beam2') for x in X[2:8]]
    for s in(1,-1):
        def aw(m,X,Z,b,s=s):
            k=b+.013;Na.pscreen(m,X[0]+1.5,s*(-Z[0]-.4)*-1,k,['ink0','ink1','ink2','ink3'],.48,1.4) if 0 else None;e=-s # outer side of the arm
            Bk.zelkova(m,X[0]+.9,e*(Z[1]-.45)*-1,k,0 if s<0 else 0,1.1,1.1) if 0 else None;q=Z[0]+.42 if s>0 else Z[1]-.42
            Hs.quilt(m,X[1]+.7,k,-e*0+(-q),0,['#4a6480','#d8c9a0','#8a3a44'],w=.9);Bk.sewing(m,X[1]+.4,.5,k);mats(m,[(X[1]-.3,.4),(X[1]+1.5,.2)],k);Hs.lampstand(m,X[0]+.5,-.9,k);Go.brazier(m,X[1]-.2,-.7,k)
        win=dict(style='win',kind='sq')
        Bk.wing(m,lod,3302+(s>0),X[1] if s<0 else X[8],z0,L,D,2,4.2,.66,1.26,3.2,.17,lambda sd,i,s=s:None if sd=='L' else (DO if sd==('B' if s<0 else 'F') else win if sd=='R' else V_),ov=1.25,boards=[],steps=(),furn=aw,rooms=((-L/2,L/2,-D/2,D/2),))
        x0=min(s*X[7],s*(X[7]-.98));x1=x0+.98;xo=x0 if s>0 else x1 # veranda along the arm, towards the court
        if not lod:m.push((x0+x1)/2,0,z0+L/2,PI/2);umaru(m,-L/2+.3,-.46,L/2-.3,.40,1.20,cols=1);m.pop();[m.box(xo-.11,.64,z-.10,xo+.11,1.08,z+.10,(GRAN,GR),.02,.5) for z in(z0+1.3,z0+L/2,z0+L-.5)]
        else:m.box(x0,1.04,z0+.3,x1,1.2,z0+L-.3,(PLANK,'#8a6a48'),0,2)
        m.floor(x0,z0+.2,x1,z0+L-.3,1.20);e=min(xo,xo-s*.45);m.box(e,-.1,z0+L/2-.6,e+.45,.86,z0+L/2+.6,(GRAN,GR),.03 if not lod else 0,.6);m.floor(min(xo-.2,e),z0+L/2-.6,max(e+.45,xo+.2),z0+L/2+.6,.86);e-=s*.42;m.box(e,-.1,z0+L/2-.6,e+.45,.43,z0+L/2+.6,(GRAN,GR),.03 if not lod else 0,.6);m.floor(e,z0+L/2-.6,e+.45,z0+L/2+.6,.43)
    Ut.sign(m,'景福殿',0,b+hc-.10,Z[3]+.40,.52,a=0);[Na.chim(m,s*(X[8]-1),-8.2,0,rg) if not lod else m.box(s*(X[8]-1)-.4,0,-8.6,s*(X[8]-1)+.4,2.8,-7.8,(LIME,'#a88a78'),0,1) for s in(1,-1)];return m
def swj(lod): # Seonwonjeon: nine bays by four. Two royal portraits behind blinds, each on its railed platform before the five peaks; closed stores at the ends
    X=bay(9,22.6,1.0);X[:]=np.linspace(-11.3,11.3,10);Z=np.array([-5.2,-2.0,.6,3.0,5.2]);t=.92;b=1.20;hc=3.6;ZN=np.array([-5.2,-2.0,.6,3.0,5.2])
    f=lambda s,i:None if s=='F' else V_ if s=='B' else (None if i==(0 if s=='R' else 3) else V_)
    def g(m,X,Z,b):
        rg=m.rg;zf=Z[3];ftile(m,X[0]+.1,zf+.05,X[9]-.1,Z[4]-.1,b+.004);C=(X[1],X[3],X[6],X[8]);S=((X[3]+X[4])/2+.35,(X[5]+X[6])/2-.35)
        for i in range(9):
            op=i in(2,3,5,6);fill(m,(X[i]+.17,X[i+1]-.17),(b,b+2.78),'door',rg,z=zf,open_=int(op),kind='diag',low=.7,tr=0);beamx(m,X[i]+.12,X[i+1]-.12,b+3.08,zf,.32,.24,'beam');m.box(X[i]+.12,b+3.08,zf-.05,X[i+1]-.12,b+hc+.35,zf+.05,(LIME,'#efe8d6'),.003,.8)
        m.box(X[0]+.1,b+.002,Z[0]+.10,X[9]-.1,b+.018,zf-.10,(HANJI,'#c8a462'),.003,.8);o=Nc.ZY_;Nc.ZY_=Z
        try:[Nc.seat5(m,q,b+.02) for q in S]
        finally:Nc.ZY_=o
        for x in(X[1],0,X[8]):m.box(x-.06,b,Z[0]+.1,x+.06,b+hc+.3,zf-.12,(LIME,'#e9e0cc'),.004,.8);m.solid(x-.08,Z[0],x+.08,zf,b-1,b+3)
        for x in X[1:-1]:beamz(m,zf+.15,Z[4]-.1,b+hc-.10,x,.36,.26,'beam2')
        [Na.candle(m,s*(X[8]-.9),-1.2,b+.02,1.35) for s in(1,-1)];m.quad([X[0]+.1,b+hc+.02,Z[0]+.1],[X[9]-.1,b+hc+.02,Z[0]+.1],[X[9]-.1,b+hc+.02,zf],[X[0]+.1,b+hc+.02,zf],(PAINT,'#2a5a4c'),seg=1.)
    m=pav(lod,3303,X,Z,t,b,hc,.205,f,'hip',ov=1.8,hr=3.5,lift=.54,figs=5,big=1.0,out=2.3,furn=g,boards=[],ceil=False,cl=[(x,Z[3]) for x in X[1:-1]],steps=(('F',0,3.0),('F',X[2],1.8),('F',X[7],1.8)))
    Ut.sign(m,'璿源殿',0,b+hc-.02,Z[4]+.44,.46)
    if lod:[m.quad([X[i],b,Z[3]],[X[i+1],b,Z[3]],[X[i+1],b+3.0,Z[3]],[X[i],b+3.0,Z[3]],(PAINT,'#7a3a24'),seg=3) for i in range(9)]
    return m
def jade(m,x,z,y,a=0): # low stand with a seal box in yellow cloth and a case of jade leaves
    m.push(x,y,z,a);table(m,0,0,0,1.15,.5,.34,LACR_);m.box(-.46,.34,-.16,-.14,.62,.16,(CLOTH,'#d0a038'),.02,.3);m.box(-.34,.62,-.04,-.26,.66,.04,(CLOTH,'#a8322a'),.01);m.box(.0,.34,-.17,.46,.46,.17,(CLOTH,'#2c4a7a'),.01,.3);m.box(.20,.34,-.172,.24,.462,.172,(CLOTH,'#c8a04a'),0);m.pop()
def imw(lod): # Imunwon, office of the royal library: open floor in the middle, books to the ceiling, heated rooms of the officers at both ends, a raised store at the back
    X=bay(7,15.6,1.16);Z=np.array([-3.9,-1.9,1.7,3.3]);h=lambda i:i in(2,3,4)
    f=lambda s,i:None if s=='F' else (D_ if i==3 else V_) if s=='B' else (None if i==(0 if s=='R' else 2) else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;zb=Z[1]
        Na.pscreen(m,0,zb+.45,y,['mun%d'%(i%4) for i in range(6)],.48,1.7);m.box(-1.1,y,zb+.85,1.1,y+.012,zb+2.2,(MAT,'#d6c48a'),.003,.7);Na.seat(m,0,zb+1.35,y+.012,0,'#7a2c2c','#c8a04a',1.5,.85) # kept free for the king
        sdesk(m,0,zb+2.1,y,PI)
        for s in(1,-1):
            jade(m,s*1.9,zb+.45,y);table(m,s*2.0,.55,y,.75,1.6,.36,'#6a3420')
            if not m.lod:
                for i in range(3):Hs.book(m,s*2.0+.02*i,y+.36,.05+i*.48,.1*s,3+i*2)
                m.box(s*2.0-.24,y+.36,1.02,s*2.0+.24,y+.372,1.28,(HANJI,'#efe6cf'),.003,.4)
            mats(m,[(s*1.2,.3),(s*1.2,1.1)],y);q=s*(X[5]+X[6])/2;c=s*(X[6]+X[7])/2
            sdesk(m,q,-.7,k);mats(m,[(q,.1),(c,.3)],k);bookrack(m,c,zb+.34,k,0,1.8,1.75,5);bookrack(m,q,zb+.34,k,0,1.6,1.75,5);Hs.lampstand(m,q+s*.75,-1.1,k);Hs.quilt(m,s*(X[7]-.5),k,1.1,PI/2,['#7a8aa0','#c8b890'],w=.8)
        for i in range(7): # store behind: the king's writings
            if i!=3:bookrack(m,(X[i]+X[i+1])/2,Z[0]+.36,y,0,min(1.9,X[i+1]-X[i]-.3),1.9,5)
    m=pav(lod,3304,X,Z,.80,1.20,3.1,.18,f,'hip',ov=1.5,hr=2.9,lift=.42,figs=0,big=.90,ceil=False,furn=g,cl=[(x,z) for x in X[1:-1] for z in(Z[1],Z[2])],rooms=((X[0],X[2],Z[1],Z[2]),(X[5],X[7],Z[1],Z[2])),
     inner=[('z',Z[2],X[i],X[i+1],int(i in(1,5))) for i in(0,1,5,6)]+[('z',Z[1],X[i],X[i+1],int(i in(2,4))) for i in range(7)]+[('x',X[2],Z[1],Z[2],1),('x',X[5],Z[1],Z[2],1)],boards=[(X[2]+.06,Z[1]+.08,X[5]-.06,Z[2]-.02),(X[0]+.08,Z[2]+.06,X[7]-.08,Z[3]-.08),(X[0]+.08,Z[0]+.08,X[7]-.08,Z[1]-.05)],steps=(('F',0,2.6),('F',-5.6,1.5),('F',5.6,1.5),('B',0,1.6)))
    wall_(m,X,Z[2],1.20,3.1);wall_(m,X,Z[1],1.20,3.1)
    if not lod:[beamz(m,Z[1]+.1,Z[2]-.1,4.24,x,.42,.30,'beam') for x in X[2:6]]
    Ut.sign(m,'摛文之院',0,1.20+2.72,Z[3]+.36,.42,'#1d1a18','#e9dcb0');return m
def dyj(lod): # Daeyujae: one heated room and a floor that stands on tall posts in the stream
    X=np.array([-3.6,-1.2,1.2,3.6]);Z=np.array([-1.7,1.7]);b=1.35
    m=Mesh(3305,lod);rg=m.rg;tier(m,-4.5,.35,-2.7,2.7,.70,0,rg);slabs(m,-4.1,-2.3,0,2.3,.70,rg,.8)
    for x in(1.2,3.6): # stone posts down to the bed
        for z in(-1.7,1.7):m.box(x-.20,-2.2,z-.20,x+.20,b-.22,z+.20,(GRAN,GR),.03 if not lod else 0,.6);m.solid(x-.22,z-.22,x+.22,z+.22,-3,b)
    m.push(-2.4,0,2.7);stairs(m,1.5,.70,0,rg);m.pop();m.box(-3.1,.65,1.92,-1.7,1.02,2.34,(GRAN,'#dcd4c8'),.03,.6);m.floor(-3.1,1.6,-1.7,2.34,1.02)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,-2.4,Z[0]+.36,k,['ink0','ink1','ink2','ink3'],.48,1.4);Na.seat(m,-2.4,-.55,k,0,'#7a2c2c','#c8a04a',1.4,.8);sdesk(m,-2.4,.45,k,PI);Hs.lampstand(m,-3.25,-.9,k);Hs.quilt(m,-1.55,k,-1.2,0,['#8a3a44','#d8c9a0'],w=.6);Na.seat(m,1.2,0,y,-PI/2,GREEN_,'#b89a54',1.2,.75,False);table(m,2.3,0,y,.5,.9,.32,LACR_);m.push(2.3,y+.32,.2);cens(m,.16);m.pop()
    pav(lod,3305,X,Z,.70,b,2.5,.145,lambda s,i:(DO if i==0 else 'rail') if s=='F' else (W_ if i==0 else 'rail') if s=='B' else ('rail' if s=='R' else W_),'hip',ov=1.25,hr=1.9,lift=.38,figs=0,big=.72,ceil=False,ground=False,m=m,furn=g,wet=lambda x,z:x>.5,rooms=((X[0],X[1],Z[0],Z[1]),),inner=(('x',X[1],Z[0],Z[1],1),),boards=[(X[1]+.06,Z[0]+.08,X[3]-.08,Z[1]-.08)],steps=())
    Ut.sign(m,'大酉齋',-.0,b+2.42,Z[1]+.30,.30);return m
def sjw(lod): # Seungjeongwon: the six secretaries sit in two rows by their rank, at the ends the scribes of the daily record
    X=bay(7,16.8,1.10);Z=np.array([-3.1,1.5,2.9])
    f=lambda s,i:None if s=='F' else (D_ if i==3 else W_ if i in(2,4) else V_) if s=='B' else (None if i==(0 if s=='R' else 1) else V_)
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;Na.pscreen(m,0,Z[0]+.42,y,['ink%d'%(i%4) for i in range(8)],.46,1.65)
        for i,(x,z,a) in enumerate(((-.9,-2.0,0),(.9,-2.0,0),(-2.7,-1.1,PI/2),(2.7,-1.1,-PI/2),(-2.7,.35,PI/2),(2.7,.35,-PI/2))):Na.seat(m,x,z,y,a,[MC,MC,BLUE_,BLUE_,GREEN_,GREEN_][i],'#b89a54',1.05,.72,False);sdesk(m,x+math.sin(a)*.82,z+math.cos(a)*.82,y,a+PI)
        scrollbox_(m,0,-.1,y)
        for s in(1,-1):
            q=s*(X[5]+X[6])/2;c=s*(X[6]+X[7])/2
            for z in(-1.4,.3):sdesk(m,q,z,k);mats(m,[(q,z+.75)],k)
            bookrack(m,c,Z[0]+.36,k,0,1.9,1.85,5);frack(m,s*(X[7]-.36),-1.0,k,1.7,1.8,5,-s*PI/2);sdesk(m,c-s*.2,.1,k);mats(m,[(c-s*.2,.85)],k);Hs.lampstand(m,q-s*.8,-.5,k);Hs.lampstand(m,c-s*.8,-.6,k)
    m=pav(lod,3306,X,Z,.68,1.08,2.95,.175,f,'hip',ov=1.4,hr=2.5,lift=.40,figs=0,big=.86,ceil=False,furn=g,cl=[(x,Z[1]) for x in X[1:-1]],rooms=((X[0],X[2],Z[0],Z[1]),(X[5],X[7],Z[0],Z[1])),
     inner=[('z',Z[1],X[i],X[i+1],int(i in(1,5))) for i in(0,1,5,6)]+[('x',X[2],Z[0],Z[1],1),('x',X[5],Z[0],Z[1],1)],boards=[(X[2]+.06,Z[0]+.08,X[5]-.06,Z[2]-.08),(X[0]+.08,Z[1]+.06,X[2]-.02,Z[2]-.08),(X[5]+.02,Z[1]+.06,X[7]-.08,Z[2]-.08)],steps=(('F',0,2.8),('F',X[1]+.9,1.5),('F',X[6]-.9,1.5)))
    wall_(m,X,Z[1],1.08,2.95,skip=(2,3,4))
    if not lod:[beamz(m,Z[0]+.15,Z[1]-.1,1.08+2.76,x,.40,.28,'beam') for x in X[2:6]]
    Ut.sign(m,'承政院',0,1.08+2.62,Z[2]+.34,.40);return m
def scrollbox_(m,x,z,y): # rolled memorials in a tray
    m.box(x-.42,y,z-.18,x+.42,y+.03,z+.18,(FINE,LACB),.005)
    if not m.lod:[m.tube([[x-.33+i*.11,y+.05,z-.15],[x-.33+i*.11,y+.05,z+.15]],.026,(HANJI,['#efe6cf','#e4d8b8'][i%2]),8) for i in range(7)]
def sgw(lod): # sewing hall of the office of royal clothing: a dragon robe half made, bolts of silk, irons in the brazier, robes on a pole
    def g(m,X,Z,b):
        k=b+.013;y=b+.006;c=0
        m.box(-.95,k,-1.0,.95,k+.02,.35,(CLOTH,'#e8e0cc'),.005,.6);m.box(-.55,k+.02,-.75,.55,k+.045,.2,(CLOTH,'#a82a2a'),.01,.3);[m.box(s*.72-.20,k+.02,-.72,s*.72+.20,k+.040,-.35,(CLOTH,'#a82a2a'),.01,.3) for s in(1,-1)]
        if not m.lod:m.push(0,k+.047,-.30);m.lathe([(0,0),(.155,0),(.155,.004),(0,.004)],(CLOTH,'#c8a040'),26,0,0,0);m.lathe([(0,.004),(.11,.004),(.11,.007),(0,.007)],(CLOTH,'#7a1e1e'),22,0,0,0);m.pop()
        for x,z in((-1.5,-.2),(1.5,-.5),(.2,.9)):Bk.sewing(m,x,z,k)
        mats(m,[(-1.0,.95),(1.15,.75),(0,-1.45)],k)
        for s in(1,-1): # side bays: shelves with bolts of silk, the robes on their pole
            q=s*(X[2]+X[3])/2
            if s>0:
                for j in range(4):
                    m.box(q-.95,k+.25+j*.42,Z[0]+.14,q+.95,k+.28+j*.42,Z[0]+.60,(FINE,'#7a4426'),.004,.6)
                    if not m.lod:[m.tube([[q-.80+i*.23,k+.345+j*.42,Z[0]+.17],[q-.80+i*.23,k+.345+j*.42,Z[0]+.57]],.064,(CLOTH,['#a8343c','#2c4a7a','#4f7a5a','#d8b85a','#e8e0d0','#6a3a6a','#8fb0b8'][(i*3+j*2)%7]),12) for i in range(8)]
                [m.box(q+e*.95-.03,k,Z[0]+.12,q+e*.95+.03,k+1.7,Z[0]+.62,(FINE,'#7a4426'),.004,.6) for e in(1,-1)];m.solid(q-1,Z[0],q+1,Z[0]+.64,0,3);Go.brazier(m,q-.4,.6,k);Hs.lampstand(m,q+.7,.2,k);sdesk(m,q+.3,1.2,k,PI) if 0 else None
            else:
                m.tube([[q-1.05,k+1.78,-.95],[q+1.05,k+1.78,-.95]],.022,(FINE,LACB),8);[m.tube([[q+e*1.0,k,-.95],[q+e*1.0,k+1.8,-.95]],.025,(FINE,LACB),8) for e in(1,-1)]
                for i,cc in enumerate(('#a82a2a','#2a4a7a','#3a6a4a')):
                    x=q-.62+i*.62;m.box(x-.20,k+.42,-1.00,x+.20,k+1.80,-.90,(CLOTH,cc),.03 if not m.lod else 0,.3);m.box(x-.29,k+1.30,-.99,x+.29,k+1.80,-.91,(CLOTH,cc),.03 if not m.lod else 0,.3)
                    if not m.lod:m.push(x,k+1.48,-.895,0,0);m.box(-.10,-.10,0,.10,.10,.004,(CLOTH,'#c8a040'),.001);m.box(-.07,-.07,.004,.07,.07,.006,(CLOTH,'#e0c878'),.001);m.pop()
                [Bk.zelkova(m,q-.5+i*1.05,Z[0]+.4,k,0,1.0,1.0+.1*i,['#7a4426','#5a2a1c'][i]) for i in range(2)]
    return rng(lod,3307,lambda s,i:OP if s=='F' and i in(0,2) else DO if s=='F' else V_,g,rooms=((-3.6,3.6,-2.1,2.1),),steps=((1,1.4),),back=(0,2))
def gyg(lod): # shed of the palace chairs: open front, two closed chairs and a light open one on trestles
    def g(m,X,Z,b):
        for i,(c,c2) in enumerate((('#7a1e1e','#c8a040'),('#24344a','#c8a040'),('#2c4a38','#b89a54'))):
            x=(X[i]+X[i+1])/2;y=b+.30;[m.box(x-.5,b,s*.55-.05,x+.5,b+.30,s*.55+.05,(PW if 0 else (FINE,'#5a3a24')),.01,.5) for s in(1,-1)];h=1.12 if i<2 else .34;m.box(x-.44,y,-.56,x+.44,y+.07,.56,(FINE,LACB),.01);m.box(x-.40,y+.07,-.52,x+.40,y+h,.52,(FINE,c),.012,.4)
            [m.tube([[x+s*.50,y+.16,-1.5],[x+s*.50,y+.16,1.5]],.035,(FINE,'#3a1c14'),8) for s in(1,-1)]
            if i<2:
                Rf=[[0,.34,0]];P=[(-.56,0,-.68),(.56,0,-.68),(.56,0,.68),(-.56,0,.68)]
                for q in range(4):A=np.array(P[q]);B=np.array(P[(q+1)%4]);o=np.array([x,y+h,0]);m.quad(list(A+o),list(B+o),[x,y+h+.34,0],[x,y+h+.34,0],(CLOTH,c),seg=.5);m.quad(list(B+o),list(A+o),[x,y+h+.34,0],[x,y+h+.34,0],(CLOTH,c),seg=.5)
                m.lathe([(0,.16),(.03,.13),(.055,.08),(.03,.02),(.02,0)],(BRONZE,'#c8a24e'),14,x,y+h+.33,0)
                if not m.lod:[m.box(x-.405,y+.50,e*.52-.006,x+.405,y+h-.08,e*.52+.006,(MAT,'#8a9a5a'),.003,.4) for e in(1,-1)];[m.box(x+e*.40-.006,y+.50,-.40,x+e*.40+.006,y+h-.1,.40,(MAT,'#8a9a5a'),.003,.4) for e in(1,-1)];[m.box(x-.42,y+.44,e*.53-.008,x+.42,y+.48,e*.53+.008,(BRONZE,c2),.002) for e in(1,-1)]
            else:m.box(x-.40,y+h,-.50,x+.40,y+h+.05,.50,(CLOTH,'#a8343c'),.02,.3);m.box(x-.42,y+h,-.55,x+.42,y+h+.62,-.49,(FINE,c),.01);[m.box(x+e*.40-.03,y+h,-.5,x+e*.40+.03,y+h+.28,.35,(FINE,c),.01) for e in(1,-1)]
            m.solid(x-.6,-1.4,x+.6,1.4,0,2.2)
    return rng(lod,3308,lambda s,i:None if s=='F' else V_,g,back=())
def csr(lod): # Changsunru, the plant house: straw roof over a warm room with paper windows all along the south, pots on stepped shelves inside and out
    m=Mesh(3309,lod);rg=m.rg;w,d=8.4,3.4;tier(m,-w/2-.5,w/2+.5,-d/2-.5,d/2+.6,.30,0,rg,cap=.14) ;[slabs(m,*q,.30,rg,.7) for q in((-w/2+.1,-d/2+.1,w/2-.1,d/2-.06),(-w/2-.3,d/2-.06,w/2+.3,d/2+.4),(-w/2-.3,-d/2-.3,w/2+.3,-d/2+.1),(-w/2-.3,-d/2+.1,-w/2+.1,d/2-.06),(w/2-.1,-d/2+.1,w/2+.3,d/2-.06))];W=(PLANK,'#8a6a4a');y0=.30;H=2.25
    X=np.linspace(-w/2,w/2,5)
    for x in X:
        for z in(-d/2,d/2):m.box(x-.075,y0,z-.075,x+.075,y0+H,z+.075,W,.008 if not lod else 0,.6);m.solid(x-.09,z-.09,x+.09,z+.09,0,3)
    for z in(-d/2,d/2):m.box(-w/2-.1,y0+H-.02,z-.08,w/2+.1,y0+H+.14,z+.08,W,.008 if not lod else 0,.6,ax=0)
    CL=(CLAY,'#a8906c');m.box(-w/2,y0,-d/2-.10,w/2,y0+H,-d/2+.10,CL,.01,.8);[m.box(s*w/2-.10,y0,-d/2,s*w/2+.10,y0+H,d/2,CL,.01,.8) for s in(1,-1)];m.solid(-w/2,-d/2-.12,w/2,-d/2+.12,0,3);[m.solid(s*w/2-.12,-d/2,s*w/2+.12,d/2,0,3) for s in(1,-1)]
    for i in range(4):
        a,b_=X[i]+.075,X[i+1]-.075
        if i==1:continue # left open by day
        m.box(a,y0,d/2-.06,b_,y0+.45,d/2+.06,CL,.01,.8);m.box(a,y0+.45,d/2-.05,b_,y0+.50,d/2+.05,W,.004,.5,ax=0);m.box(a,y0+.5,d/2-.012,b_,y0+H-.02,d/2+.0,(HANJI,'#efe6cf'),0,.6);m.solid(a,d/2-.08,b_,d/2+.08,0,3)
        if not lod:[m.box(a+(b_-a)*j/9-.012,y0+.5,d/2+.002,a+(b_-a)*j/9+.012,y0+H-.02,d/2+.022,W,.002,.5) for j in range(1,9)];[m.box(a,y0+.5+j*.34-.01,d/2+.002,b_,y0+.5+j*.34+.01,d/2+.02,W,.002,.5,ax=0) for j in range(1,5)]
    L_=[LF('jseok','#4f8038','#d8401c',6),LF('jchi','#3c6a34','#f4f0e4',7),LF('jmae','#5c8440',None,0,.12,.08)];cs=['#6a4a34','#3a4a5a','#7a8a88','#8a5a3a']
    for st,(z,h) in enumerate(((-1.25,.62),(-.80,.32))): # stepped shelf along the back wall
        m.box(-w/2+.3,y0+h-.05,z-.20,w/2-.3,y0+h,z+.20,W,.006,.6,ax=0);[m.box(x-.04,y0,z-.16,x+.04,y0+h-.05,z+.16,W,.004,.5) for x in(-3.6,-1.2,1.2,3.6)]
        for i in range(9):x=-3.5+i*.875+st*.2;pot(m,x,z,.13,.17,cs[(i+st)%4],False,y0+h);Nc.tree_(m,x,z,.42+.1*((i*7+st)%3),.20,L_[(i+st)%3],8,y=y0+h+.15,seed=300+i+st*20)
    m.solid(-w/2,-1.5,w/2,-.55,0,1.6)
    for i,x in enumerate((-3.9,-3.0,-.3,.8,1.9,3.0,3.9)):r=.20+.05*(i%3);pot(m,x,d/2+1.15+.15*(i%2),r,.30,cs[(i*3)%4],i%3==1);Nc.tree_(m,x,d/2+1.15+.15*(i%2),.75+.2*((i*5)%3),.32,L_[i%3],14,y=.28,seed=340+i,bend=.2)
    Nm.thatch(m,w,d,y0+H+.02,1.5,ov=.75);m.box(-3.1,y0+H+1.0,-.55,3.1,y0+H+1.06,.55,(CLAY,'#8a7048'),0,.8);m.box(-3.3,y0+H+.84,-.09,3.3,y0+H+1.01,.09,W,.01,.6,ax=0);return m
pot=Nc.pot;LF=Nc.LF;bam=Nc.bam
def gdh(lod,straw=False): # guard hut of one bay, its roof of bark under stones, or of straw: a man can sit in it out of the rain
    m=Mesh(3310+straw,lod);rg=m.rg;W=(PLANK,'#7a6048');w=1.9;H=1.9;m.box(-w/2,.22,-w/2,w/2,.30,w/2,(PLANK,'#94785a'),.006,.8,ax=0);m.floor(-w/2,-w/2,w/2,w/2,.30)
    for sx in(1,-1):
        for sz in(1,-1):m.tube([[sx*w/2,-.1,sz*w/2],[sx*w/2,H,sz*w/2]],[.07,.06],W,8 if not lod else 5,seg=.6);m.solid(sx*w/2-.07,sz*w/2-.07,sx*w/2+.07,sz*w/2+.07,-1,H)
    for a in(PI/2,PI,-PI/2):
        m.push(0,0,0,a);n=9 if not lod else 1;[m.box(-w/2+.05+(w-.1)*i/n,.30,w/2-.02,-w/2+.05+(w-.1)*(i+1)/n-.008,1.45 if a!=PI else 1.72,w/2+.015,(PLANK,['#8a7056','#7c644c','#94785a'][i%3]),.003 if not lod else 0,.7,ax=1) for i in range(n)];m.pop()
    m.solid(-w/2,-w/2-.05,w/2,-w/2+.05,-1,2);[m.solid(s*w/2-.05,-w/2,s*w/2+.05,w/2,-1,2) for s in(1,-1)]
    [m.box(-w/2-.1,H-.06,s*w/2-.05,w/2+.1,H+.04,s*w/2+.05,W,.005,.6,ax=0) for s in(1,-1)];m.box(-.55,.30,-.5,.55,.315,.45,(MAT,'#cdb987'),.003,.6);m.tube([[.7,.3,-.75],[.78,2.0,-.9]],.022,(FINE,'#6a4a30'),6)
    if straw:Nm.thatch(m,w,w,H+.02,.95,ov=.5);return m
    e=w/2+.48;rh=.95
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);sl=math.atan2(rh,e);n=4;k=5 if not lod else 1
        for r in range(n): # rows of bark sheets lapping downward
            z1=e*(1-r/n)+.10;z2=e*(1-(r+1)/n)-.02;f=lambda z:H+.04+rh*(1-z/e)+.03*r/n
            for i in range(k):
                x0=-w/2-.45+(w+.9)*i/k-.03;x1=x0+(w+.9)/k+.06;j=rg.uniform(0,.02) if not lod else 0;c=['#6a5444','#7a6250','#5c483a','#84705c'][int(rg.integers(4))];m.quad([x0,f(z1)+j,z1],[x1,f(z1)+j,z1],[x1,f(z2)+.03+j,z2],[x0,f(z2)+.03+j,z2],(PLANK,c),seg=.6);m.quad([x1,f(z1)+j-.02,z1],[x0,f(z1)+j-.02,z1],[x0,f(z2)+.01+j,z2],[x1,f(z2)+.01+j,z2],(PLANK,'#4a3c30'),seg=.6)
        if not lod:[Jh.rock(m,rg,x,f_(z),z,.11,.06,.09,(STONE,'#8a8880'),int(rg.integers(99)),.1,8) for f_ in(lambda z:H+.13+rh*(1-z/e),) for x,z in((-1.0,.95),(.1,1.05),(.95,.9),(-.5,.45),(.6,.4))]
        m.pop()
    m.tube([[-w/2-.5,H+rh+.10,0],[w/2+.5,H+rh+.10,0]],.07,(PLANK,'#6a5444'),8);return m
def chb(lod): # five metres of hedge trained on a frame of bamboo
    m=Mesh(3312,lod);rg=m.rg;L=2.5;h=1.75
    for x in np.linspace(-L,L,6):[bam(m,(x,-.3,z),(x,h+.06,z),.022) for z in(.24,-.24)]
    for y in(.25,.95,h-.05):[bam(m,(-L-.05,y,z),(L+.05,y,z),.018) for z in(.25,-.25)]
    m.box(-L,-.2,-.10,L,h-.12,.10,(CLOTH,'#1c2a16'),0,1.);m.solid(-L,-.3,L,.3,-1,h)
    if lod:m.box(-L,.0,-.22,L,h,.22,(CLOTH,'#44602e'),0,1.);return m
    for c,n,k in(('#3f6230',950,0),('#5a7e3c',560,1)):
        lf=leafball('chb%d'%k,24,.17,.085,c);P=np.stack([rg.uniform(-L,L,n),rg.uniform(.0,h+.02,n),np.where(rg.random(n)<.5,1,-1)*rg.uniform(.12,.22,n)],1);P[:n//8,1]=h;P[:n//8,2]=rg.uniform(-.2,.2,n//8);m.scatter(lf,np.array([rotm(rg.uniform(0,6.28),rg.normal(0,.3))*rg.uniform(.9,1.3) for _ in P]),P,tint=.16)
    return m
def smt(lod): # Simindang burnt in 1780: a platform, its base stones three bays by three, steps, black beam ends, broken tiles, weeds
    m=Mesh(3313,lod);rg=m.rg;t=.85;X=np.linspace(-5.1,5.1,4);Z=np.linspace(-4.5,4.5,4);tier(m,-6.9,6.9,-6.3,6.3,t,0,rg);slabs(m,-6.5,-5.9,6.5,6.0,t-.02,rg,1.1)
    for x,s in((0,2.8),(-4.2,1.5),(4.2,1.5)):m.push(x,0,6.3);stairs(m,s,t,0,rg);m.pop()
    for x in X:
        for z in Z:m.box(x-.44,t-.1,z-.44,x+.44,t+.10,z+.44,(GRAN,'#c8beb2'),.03 if not lod else 0,.6);m.lathe([(0,.16),(.27,.16),(.30,.13),(.30,.08),(0,.08)],(GRAN,'#b8aca0'),18 if not lod else 8,x,t,z)
    if lod:return m
    for i in range(34): # fallen tiles raked into a heap at the back, a few left where they fell
        a=rg.uniform(0,6.28);r=rg.uniform(0,1)**.7;x,z=(-3.6+math.cos(a)*r*1.5,-3.1+math.sin(a)*r*.9) if i<26 else(rg.uniform(-6,6),rg.uniform(-5,5.5));m.push(x,t+.02+(1-r)*.28*(i<26),z,rg.uniform(0,6.28),rg.normal(0,.25));m.box(-.13,0,-.16,.13,.022,.16,(CLAY,['#55585a','#63625f','#484a4c'][i%3]),.004,.4);m.pop()
    for x,z,a,l in((2.4,-2.2,.3,1.9),(3.1,-1.7,.9,1.3),(-1.0,2.0,-.5,1.1)):m.push(x,t+.10,z,a);m.box(-l/2,-.09,-.10,l/2,.09,.10,(PLANK,'#26201c'),.02,.5,ax=0);m.pop()
    lf=leafball('smt0',16,.16,.10,'#6a8444',None);P=[];[P.append([rg.uniform(-6.7,6.7),t+.04,rg.uniform(-6.1,6.1)]) for _ in range(70)];[P.append([rg.uniform(-7.2,7.2),.06,s*rg.uniform(6.35,6.8)]) for s in(1,-1) for _ in range(20)];P=np.array(P);m.scatter(lf,np.array([rotm(rg.uniform(0,6.28),0)*rg.uniform(.5,1.2) for _ in P]),P,tint=.2);return m
def wel2(lod): # spring in the orchard: a square basin of four dressed stones, water almost to the rim, a gourd
    m=Mesh(3314,lod);rg=m.rg
    for a in range(4):m.push(0,0,0,a*PI/2);e=.85 if a%2 else .595;m.box(-e,-.5,.60,e,.24,.845,(GRAN,'#c0b8ac'),.025 if not lod else 0,.6);m.pop()
    m.box(-.62,-.4,-.62,.62,.12,.62,(GLAZE,'#2a3a38'),0,1);m.solid(-.9,-.9,.9,.9,-1,.5);m.box(-1.9,-.1,.86,1.9,.05,2.0,(GRAN,'#b0a89c'),.02,.6);m.floor(-1.9,.86,1.9,2.0,.05)
    if not lod:m.lathe([(0,0),(.06,.01),(.085,.05),(.08,.055),(.055,.02),(0,.012)],(FINE,'#c8a468'),14,.3,.24,.72);m.tube([[.38,.28,.72],[.56,.30,.78]],.012,(FINE,'#c8a468'),6)
    return m
def gate(seed,w,hc,key,half=3.3): # gate in the palace wall: one bay, its threshold a little above the road
    def f(lod):
        m=Ch.og(lod,seed,w,hc,.30,None,half,.21,2.2,2.95,.7);Ut.sign(m,key,0,.30+hc+.22,1.1+.42,.42);[(m.push(0,0,0,a),m.push(0,0,1.35),stairs(m,w-.3,.30,0,m.rg,n=2,cheek=False),m.pop(),m.pop()) for a in(0,PI)];return m
    return f
def wtr(y0,key,h=.40,zz=2.55,y=3.98):
    def f(lod):
        m=Mesh(3320,lod);m.push(0,y,zz,0,.22);Ut.sign(m,key,0,0,0,h);m.pop();return m
    return f
KIND=dict(gbj=gbj,swj=swj,imw=imw,dyj=dyj,sjw=sjw,sgw=sgw,gyg=gyg,csr=csr,gdh=gdh,gds=lambda l:gdh(l,True),chb=chb,smt=smt,spr=wel2,gmh=gate(3321,3.7,3.6,'金虎門'),dbm=gate(3322,3.7,3.5,'丹鳳門'),pna=lambda l:Hw.pond(l,3323,Hw.rect(22.,22.),yw=-.70,lot=190,cop=.5,top=.08),pnb=lambda l:Hw.pond(l,3324,Hw.rect(12.,8.),yw=-.60,lot=40),
 bna=wtr(0,'內閣'),bok=wtr(0,'玉堂'),byb=wtr(0,'藥房'),bbc=wtr(0,'賓廳'),bsu=wtr(0,'尙衣院'),bsg=wtr(0,'宣傳官廳'),bjy=wtr(0,'集英門'),bch=wtr(0,'春坊'),bnb=wtr(0,'內班院'),bsj=wtr(0,'壽靜殿'),bbk=wtr(0,'藝文館'),bhw=wtr(0,'衛將所'))
RAW={'gmh','dbm','pna','pnb','gdh','gds','chb','csr','spr','smt'};DULL={'sgw','gyg','gbj','swj','imw','dyj','sjw'};SHR=set()
KEEP=KEEP+('chb','smt','jseok','jmae','jchi')
def build(kind='gbj',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:return Db.build(kind,lod)
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
