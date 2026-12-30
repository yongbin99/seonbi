# Changgyeonggung about 1800. build(kind, lod)
from huwon import *
import palace as Pl,nae as Na
R5=['door','win','door','plank']
def srail(m,P,b=0,h=.78,sp_=1.35,beast=()): # stone rail: posts with bud heads, panel and round handrail along the polyline P
    seen=set()
    for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]):
        L=math.hypot(x1-x0,z1-z0);n=max(1,round(L/sp_));q=[(x0+(x1-x0)*i/n,z0+(z1-z0)*i/n) for i in range(n+1)]
        for x,z in q:
            if (round(x,2),round(z,2)) in seen:continue
            seen.add((round(x,2),round(z,2)));m.box(x-.10,b-.1,z-.10,x+.10,b+h,z+.10,(GRAN,GR),.014,.6);m.lathe([(0,.22),(.05,.19),(.085,.11),(.06,.05),(.10,.02),(.10,0)],(GRAN,GR),10 if not m.lod else 5,x,b+h,z)
        for (a,c),(e,f) in zip(q[:-1],q[1:]):
            m.beam([a,b+.17,c],[e,b+.17,f],.13,.30,(GRAN,GR),bv=.012);m.beam([a,b+h-.13,c],[e,b+h-.13,f],.15,.15,(GRAN,GR),bv=.03)
            if not m.lod:g=((a+e)/2,(c+f)/2);m.lathe([(.05,.26),(.085,.18),(.05,.10),(.07,.03),(.075,0)],(GRAN,GR),8,g[0],b+.32,g[1])
        m.solid(min(x0,x1)-.1,min(z0,z1)-.1,max(x0,x1)+.1,max(z0,z1)+.1,b-1,b+h+.2)
def hong(lod): # Honghwamun: two storeys, three bays by two
    m=Mesh(401,lod);rg=m.rg;w,d=13.35,6.48;X=bay(3,w,1.10);Z=bay(2,d);b=.95;hc=4.15;r=.26;px,pz=w/2+1.05,d/2+1.35
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8)
    for s in(1,-1):
        m.push(0,0,s*pz,0 if s>0 else PI);stairs(m,3.7,b,0,rg,n=5,run=.36)
        for q in(-1,1):m.push(q*4.45,0,0);stairs(m,3.2,b,0,rg,n=5,run=.36);m.pop()
        m.pop()
    S,yc=outer(m,X,Z,w,d,b,hc,r,lambda sd,i:None if sd in'FB' else dict(style='wall'),rg);yax=dapo(m,S,yc,2)
    for x in X[1:-1]:column(m,x,0,b,yc+.2,.28,head=1);beamz(m,-d/2+.2,-.25,yc-.42,x,.50,.32);beamz(m,.25,d/2-.2,yc-.42,x,.50,.32)
    for i in range(3):a,c=X[i]+r*.8,X[i+1]-r*.8;artbox(m,a,yc-.42,-.13,c,yc,.13,'beam');fill(m,(a,c),(b,yc-.42),'plank',rg,open_=int(i==1))
    ins=.80;W2,D2=w-2*ins,d-2*ins;Lr=roof(m,w,d,.6,yax,ov=1.5,hr=None,cut=ins+.6+1.5-.10,figs=5,lift=.50,cin=.40,slope=.66);yu=float(Lr.S(0,Lr.B-Lr.cut,1-Lr.cut/Lr.B)[1])+.58
    ya=yc+.20+.15+3*TI+.12;S2,yc2,yax2,R2=upper(m,W2,D2,3,2,yu,1.45,2,rg,ov=1.7,hr=None,figs=7,lift=.62,slope=.70,big=1.05)
    for i in range(int((d-1.2)/.30)+1):
        if lod and i%4:continue
        z=-d/2+.6+i*.30;m.box(-w/2+.6,ya,z,w/2-.6,ya+.05,z+(.294 if not lod else 1.2),(PLANK,'#a08a6c'),.002,1.6,ax=0)
    for x in np.linspace(-w/2+1.,w/2-1.,9 if not lod else 4):m.box(x-.09,ya-.20,-d/2+.5,x+.09,ya,d/2-.5,(PAINT,GRN),.01,1.2,ax=2)
    board_(m,'s:弘化門',.86,yu+1.50,D2/2+.68,.24);return m
def okc(lod): # Okcheongyo: 9.9 by 6.6 m on two half-round arches, a demon face carved between them
    m=Pl.geum(lod,9.9,6.6,(-1.95,1.95),1.62,402)
    for s in(1,-1):
        m.push(s*3.32,0,0,s*PI/2);m.box(-.36,-1.25,-.05,.36,-.52,.05,(GRAN,'#d2cabc'),.05,.5)
        if not lod:
            g=(GRAN,'#c4bbac');m.lathe([(0,.20),(.12,.17),(.17,.08),(.18,0)],g,14,0,-1.02,0) if 0 else None
            m.push(0,-.86,.05);m.lathe([(0,.15),(.09,.13),(.20,.06),(.26,0)],g,18) if 0 else None
            for q in(-1,1):
                for rr,dp,c in((.085,.075,'#d8d0c2'),(.045,.11,'#8a8276')):t=sp(0,2*PI,15)[:-1];m.push(q*.13,.07,0);m.poly([(math.cos(a)*rr,math.sin(a)*rr) for a in t],dp,(GRAN,c),.012);m.pop()
                m.poly([(q*x,y) for x,y in((.02,.17),(.26,.24),(.30,.17),(.10,.13))][::q],.08,g,.012);m.poly([(q*x,y) for x,y in((.18,.25),(.24,.40),(.31,.34),(.27,.22))][::q],.05,g,.01);m.poly([(q*x,y) for x,y in((.05,-.13),(.09,-.13),(.07,-.24))][::q],.12,(GRAN,'#e6decf'),.008)
            m.poly([(-.08,-.06),(.08,-.06),(.05,.05),(-.05,.05)],.13,g,.02);m.poly([(-.20,-.10),(.20,-.10),(.16,-.20),(-.16,-.20)],.05,(GRAN,'#7c7468'),.012);m.pop()
        m.pop()
    return m
def mjm(lod):return Pl.gate(lod,11.2,6.4,3,1.55,3.75,2,'s:明政門',ov=1.6,hr=2.35,key=1.18,lift=.55,bk=1.2)
def mye(lod): # Myeongjeongjeon: one storey, five bays by three and an open bay behind
    m=Mesh(403,lod);rg=m.rg;w,d=18.03,12.1;X=bay(5,w,1.22);Z=np.array([-6.05,-3.55,-.75,3.25,6.05]);b=1.65;hc=4.35;r=.27
    T1=(-13.0,13.0,-8.4,15.8,.75);T2=(-10.9,10.9,-8.0,12.4,.75);P3=(-10.35,10.35,-7.4,7.4,.15)
    tier(m,*T1,0,rg);tier(m,*T2,.75,rg);tier(m,*P3,1.5,rg,cap=.15)
    slabs(m,T1[0]+.42,T1[2]+.42,T1[1]-.42,T1[3]-.42,.75,rg,1.,holes=((T2[0]-.02,T2[2]-.02,T2[1]+.02,T2[3]+.02),));slabs(m,T2[0]+.42,T2[2]+.42,T2[1]-.42,T2[3]-.42,1.5,rg,.95,holes=((P3[0]-.02,P3[2]-.02,P3[1]+.02,P3[3]+.02),));slabs(m,P3[0]+.3,P3[2]+.3,P3[1]-.3,P3[3]-.3,b,rg,.7,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for y,z in((0,T1[3]),(.75,T2[3])):
        m.push(0,0,z);stairs(m,5.0,.75,y,rg,royal=y>0);m.pop()
        for s in(-1,1):m.push(s*7.2,0,z);stairs(m,1.9,.75,y,rg);m.pop()
    for y,x in((0,T1[1]),(.75,T2[1])):
        for s in(-1,1):m.push(s*x,0,4.6,s*PI/2);stairs(m,2.0,.75,y,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    ledgefloor(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,b);m.floor(-w/2,-d/2,w/2,d/2,b)
    def st(sd,i):
        if sd=='F':return dict(style='door',flowers=not lod and i in(1,2,3),open_=int(i in(1,2,3)),tr=.78,low=.66)
        if sd=='B':return None
        k=i if sd=='R' else 3-i
        return dict(style='door',tr=.78,low=.66) if k==0 else dict(style='win',kind='sq',tr=.78) if k==1 else dict(style='wall') if k==2 else None
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=dapo(m,S,yc,3)
    R=roof(m,w,d,.9,yax,ov=1.75,hr=3.55,figs=7,lift=.72,cin=.4,slope=.66,big=1.12)
    # the wall stands one bay in from the back, leaving a covered way outside
    for i in range(5):fill(m,(X[i]+r*.8,X[i+1]-r*.8),(b,yc-.42),rg=rg,z=Z[1],**(dict(style='door',kind='sq',tr=.78,low=.66,open_=1,inz=1) if i==2 else dict(style='wall')));artbox(m,X[i]+r*.8,yc-.42,Z[1]-.12,X[i+1]-r*.8,yc,Z[1]+.12,'beam')
    ya=yc+.20+.15+4*TI+.05
    for i,x in enumerate(X):column(m,x,Z[1],b,yc+.1 if i in(0,5) else ya,.27 if i in(0,5) else .31,head=1);m.solid(x-.3,Z[1]-.3,x+.3,Z[1]+.3,b-1,b+4) if 0<i<5 else None
    for i in range(1,5):beamz(m,Z[1]+.3,d/2-.25,yc+.05,X[i],.62,.40);beamz(m,-d/2+.25,Z[1]-.3,yc-.35,X[i],.42,.28,'beam2')
    for i in(1,2,3):beamx(m,X[i]+.3,X[i+1]-.3,ya-.80,Z[1],.5,.30)
    cm=1.35;zc=(Z[1]+d/2)/2;coffers(m,-w/2+.95,Z[1]+.2,w/2-.95,d/2-.95,ya+.04,.66,hole=(-cm,zc-cm,cm,zc+cm));coffers(m,-w/2+.9,-d/2+.9,w/2-.9,Z[1]-.2,yc+.62,.60)
    if not lod:boss(m,0,zc,ya,2*cm)
    throne(m,Z[1]+.85+.75,b,4.0,2.9,1.0,ya-b-.15)
    if not lod:
        for s in(-1,1):
            candle(m,s*1.7,Z[1]+4.,b);candle(m,s*6.6,-.9,b,1.3);candle(m,s*6.6,3.4,b,1.3);m.push(s*2.7,b,.6);Pl.cens(m,.62);m.pop()
            for k in range(2):m.box(s*1.35-.62,b+.004,2.2+k*1.35,s*1.35+.62,b+.016,3.55+k*1.35,(MAT,['#dcc98e','#e2d29c'][k]),.003,.6)
            m.push(s*9.0,1.5,10.9);Pl.vat(m);m.pop();m.solid(s*9.-.6,10.3,s*9.+.6,11.5,.5,2.6)
    board_(m,'s:明政殿',.90,yc+.85,d/2+.9+.60,.26);return m
def og(lod,seed,w,hc,b=.22,sign=None,half=None,r=.17,d=1.5,wh=2.35,ov=.6): # one-bay gate under its own gable, walls either side out to half
    m=Mesh(seed,lod);rg=m.rg;m.box(-w/2-.5,-.6,-d/2-.25,w/2+.5,b,d/2+.25,(GRAN,GR),.02,.8,ax=0);m.floor(-w/2-.5,-d/2-.25,w/2+.5,d/2+.25,b);yc=b+hc;X=np.array([-w/2,w/2])
    for x in X:column(m,x,0,b,yc,r,head=1);m.solid(x-r,-r,x+r,r,-1,yc)
    artbox(m,-w/2+r*.8,yc-.34,-.11,w/2-r*.8,yc,.11,'beam');fill(m,(-w/2+r*.8,w/2-r*.8),(b,yc-.34),'plank',rg,open_=1)
    for x in X:
        beamz(m,-d/2,d/2,yc-.02,x,.28,.20,'beam2');[m.beam([x,yc-.80,s*.13],[x,yc-.02,s*(d/2-.08)],.10,.11,(PAINT,GRN),bv=.006) for s in(1,-1)]
    for s in(1,-1):
        m.tube([[-w/2-.45,yc+.36,s*(d/2-.05)],[w/2+.45,yc+.36,s*(d/2-.05)]],.095,(PAINT,GRN),10,seg=1.)
        if not lod:m.push(0,yc,0,0 if s>0 else PI);[(m.push(q*w,0,0),artpoly(m,HWA*[.7,.62],.08,'hwaban',b=0),m.pop()) for q in(-.25,.25)];m.pop()
    gable(m,w,d-.1,yc+.36,.72,ov)
    if half:
        L=half-w/2-r
        for s in(1,-1):m.push(s*(w/2+r+L/2),0,0);gwall(m,L,wh,0,rg);m.pop()
    if sign:board_(m,sign,.44,yc+.10,d/2+.34,.2)
    return m
def brd(lod,L=8.9,d=2.7): # covered way from the back of the throne hall to Binyangmun; floor level with the hall
    m=Mesh(405,lod);rg=m.rg;X=sp(-L/2,L/2,5);b=.25;hc=2.95;r=.14;yc=b+hc
    for s in(1,-1):
        m.push(0,0,0,0 if s>0 else PI);(m.box(-L/2,-1.9,d/2,L/2,b,d/2+.45,(GRAN,GR),0,3) if lod else (st2(m,-L/2,L/2,b-.2,b,d/2+.45,rg,big=True),st2(m,-L/2,L/2,-.7,b-.2,d/2+.42,rg,big=True),st2(m,-L/2,L/2,-1.9,-.7,d/2+.43,rg,big=True)));m.pop()
    slabs(m,-L/2,-d/2-.02,L/2,d/2+.02,b,rg,.55,col='#8d9094') if not lod else m.quad([-L/2,b,d/2],[L/2,b,d/2],[L/2,b,-d/2],[-L/2,b,-d/2],(BRICKF if 0 else GRAN,'#8d9094'),seg=3);m.floor(-L/2-.4,-d/2-.45,L/2+.4,d/2+.45,b)
    for s in(1,-1):
        for i,x in enumerate(X):column(m,x,s*d/2,b,yc,r,head=1);m.solid(x-r,s*d/2-r,x+r,s*d/2+r,b-1,b+3)
        m.push(0,0,0,0 if s>0 else PI);[artbox(m,X[i]+.11,yc-.28,d/2-.09,X[i+1]-.11,yc,d/2+.09,'beam2') for i in range(4)];m.tube([[-L/2-.3,yc+.30,d/2],[L/2+.3,yc+.30,d/2]],.11,(PAINT,GRN),10 if not lod else 5,seg=1.);[(m.push((X[i]+X[i+1])/2,yc,d/2),artpoly(m,HWA*[.55,.5],.07,'hwaban',b=0),m.pop()) for i in range(4)] if not lod else None;m.pop()
    for x in X:beamz(m,-d/2+.1,d/2-.1,yc-.04,x,.28,.20,'beam2')
    gable(m,L,d,yc+.30,.80,.25);return m
def sung(lod): # Sungmundang: the king's study, its floor raised on tall stones
    X=[-4.8,-2.4,0,2.4,4.8];Z=[-3.8,-2.2,0,2.2,3.8]
    def st(s,i):
        if s=='F':return None if i in(1,2) else 'rail'
        if s=='B':return W_ if i in(1,2) else V_
        k=i if s=='L' else 3-i # from the back
        return 'rail' if k==3 else W_ if k==1 else V_
    def f(m,X,Z,b):
        y=b+.006;pscreen(m,0,-3.35,y,['mun%d'%(i%4) for i in range(8)],.46,1.65);seat(m,0,-2.6,y,0,'#8c2c2c','#c8a04a',1.8,.95);sdesk(m,0,-1.85,y,PI)
        for s in(1,-1):sdesk(m,s*1.35,-.7,y,s*-PI/2);mats(m,[(s*1.85,-.7),(s*1.35,.5),(s*1.35,1.3)],y);candle(m,s*1.6,-2.7,y,1.15);bookrack(m,s*3.6,-3.4,b+.013,0,1.8,1.7);Hs.lampstand(m,s*4.3,.9,b+.013)
        sdesk(m,-3.6,-.6,b+.013,0);seat(m,3.6,-1.2,b+.013,0,'#355a48','#c8a04a',1.3,.8,False)
    return pav(lod,406,X,Z,t=.35,b=1.38,hc=2.85,r=.16,st=st,out=1.0,ov=1.4,hr=2.7,slope=.67,lift=.52,figs=5,big=.9,sign='s:崇文堂',sh=.62,steps=(('F',-1.2,1.9),('F',1.2,1.9)),cl=[(x,2.2) for x in X[1:-1]]+[(-2.4,0),(2.4,0),(-2.4,-2.2),(2.4,-2.2)],rooms=((-4.8,-2.4,-3.8,2.2),(2.4,4.8,-3.8,2.2)),inner=(('x',-2.4,-3.8,2.2,1),('x',2.4,-3.8,2.2,1),('z',2.2,-4.8,-2.4,0),('z',2.2,2.4,4.8,0)),boards=[(-2.38,-3.72,2.38,2.16),(-4.72,2.24,4.72,3.72)],furn=f)
def ham(lod): # Haminjeong: reception pavilion, closed on three sides in the palace painting
    X=[-4.3,-1.9,1.9,4.3];Z=[-4.3,-1.9,1.9,4.3]
    st=lambda s,i:None if s=='F' else ('lift' if i==1 else W_) if s!='B' else (dict(D_,open_=0) if i==1 else W_)
    def f(m,X,Z,b):
        y=b+.006
        for s in(1,-1):m.box(s*1.9-.17,b-.17,-4.2,s*1.9+.17,b-.001,4.2,(PLANK,'#8a6242'),.006,1.,ax=2)
        m.box(-1.75,b+.0,-1.75,1.75,b+.14,1.75,(PLANK,'#a87a4c'),.01,1.);m.floor(-1.75,-1.75,1.75,1.75,b+.14);y2=b+.146;pscreen(m,0,-1.45,y2,['ink%d'%(i%4) for i in range(8)],.42,1.65);seat(m,0,-.75,y2,0,'#8c2c2c','#d8b04a',1.7,.9);sdesk(m,0,0,y2,PI)
        for s in(1,-1):candle(m,s*1.5,-.9,y2,1.15);mats(m,[(s*2.9,-.6),(s*2.9,.4),(s*2.9,1.4)],y);sdesk(m,s*2.35,-.1,y,s*-PI/2);mats(m,[(s*.8,3.0)],y)
    return pav(lod,407,X,Z,t=.85,b=1.25,hc=2.95,r=.17,st=st,out=1.05,ov=1.4,hr=2.9,slope=.68,lift=.55,figs=5,big=.9,sign='s:涵仁亭',sh=.64,steps=(('F',0,2.0),('F',-3.1,1.4),('F',3.1,1.4),('L',2.6,1.2),('R',-2.6,1.2)),cl=[(x,z) for x in(-1.9,1.9) for z in(-1.9,1.9)],furn=f)
def f_hwan(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;pscreen(m,0,zb+.6,y,['peo%d'%(i%4) for i in range(8)],.46,1.75);seat(m,0,zb+1.35,y,0,'#9a2c34','#d8b04a',1.9,1.)
    for s in(1,-1):candle(m,s*1.6,zb+1.4,y,1.2);mats(m,[(s*1.5,zb+3.0),(s*1.5,zb+3.9)],y)
    Gd.brazier(m,-1.0,zb+2.3,y);chamber(m,xl+.13,X[2]-.13,zb+.13,zf-.13,b+.013,'king');chamber(m,X[5]+.13,xr-.13,zb+.13,zf-.13,b+.013,'prince')
def f_gyc(m,X,Z,b,zf,zb,xl,xr): # Lady Hyegyeong's hall: her writing table with the memoir in progress
    y=b+.006;pscreen(m,0,zb+.6,y,['cha%d'%(i%4) for i in range(8)],.46,1.7);seat(m,0,zb+1.35,y,0,'#355a48','#d8b04a',1.8,.95);mats(m,[(-1.4,zb+3.),(1.4,zb+3.),(0,zb+3.9)],y);candle(m,1.6,zb+1.3,y,1.1);Gd.brazier(m,-1.3,zb+2.2,y)
    chamber(m,xl+.13,X[2]-.13,zb+.13,zf-.13,b+.013,'queen')
    k=b+.013;x0,x1=X[5]+.13,xr-.13;c=(x0+x1)/2;pscreen(m,c,zb+.5,k,['peo%d'%(i%4) for i in range(6)],.44,1.4);seat(m,c,zb+1.2,k,0,'#6a3a5c','#d8b04a',1.5,.8);sdesk(m,c,zb+1.95,k,PI);bookrack(m,x1-.26,zb+1.7,k,-PI/2,1.2,1.3,3);Hs.lampstand(m,x0+.5,zb+1.5,k)
    for i in range(5):m.push(c-.9+i*.05,k+.012+i*.02,zb+2.75,.1*i);m.box(-.12,0,-.16,.12,.018,.16,(HANJI,['#efe4c4','#e8d8b0'][i%2]),.002,.4);m.pop()
def f_yang(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;pscreen(m,0,zb+.6,y,['mun%d'%(i%4) for i in range(8)],.46,1.7);seat(m,0,zb+1.35,y,0,'#2f4f78','#c8a04a',1.8,.95);sdesk(m,0,zb+2.1,y,PI)
    for s in(1,-1):candle(m,s*1.7,zb+1.3,y,1.15);mats(m,[(s*1.7,zb+2.7),(s*1.7,zb+3.6)],y)
    chamber(m,xl+.13,X[2]-.13,zb+.13,zf-.13,b+.013,'king');k=b+.013;x0,x1=X[4]+.13,xr-.13;[bookrack(m,x0+1.+i*1.8,zb+.42,k,0,1.6,1.7) for i in range(2)];sdesk(m,(x0+x1)/2,zb+2.4,k,0);Hs.lampstand(m,x0+.5,zb+2.4,k)
def f_yeo(m,X,Z,b,zf,zb,xl,xr): # Jeongjo's plain reading rooms: books on every side
    y=b+.006;c=(X[1]+X[3])/2;bookrack(m,c-1.3,zb+.42,y,0,1.8,1.9,5);bookrack(m,c+1.3,zb+.42,y,0,1.8,1.9,5);sdesk(m,c,zb+3.4,y,0);mats(m,[(c-1.2,zb+4.3),(c+1.2,zb+4.3)],y)
    k=b+.013
    for a,e in((X[0],X[1]),(X[3],X[5])):bookrack(m,a+1.1,zb+.42,k,0,1.6,1.8,5);bookrack(m,e-.30,zb+2.1,k,-PI/2,1.4,1.6)
    c=(X[3]+X[5])/2-.3;seat(m,c,zb+2.6,k,0,'#5a4a34','#8a7a54',1.4,.8);sdesk(m,c,zb+3.4,k,PI);Hs.lampstand(m,c-1.0,zb+2.9,k);Gd.brazier(m,c+1.1,zb+3.3,k);sdesk(m,X[0]+1.2,zb+3.0,k,0);Hs.lampstand(m,X[0]+.45,zb+3.2,k)
def f_jib(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;c=(X[1]+X[3])/2;pscreen(m,c,zb+.5,y,['peo%d'%(i%4) for i in range(6)],.44,1.5);mats(m,[(c-1.,zb+2.6),(c+1.,zb+2.6),(c,zb+3.5)],y);Gd.brazier(m,c,zb+1.7,y)
    chamber(m,X[3]+.13,xr-.13,zb+.13,zf-.13,b+.013,'queen');k=b+.013;h=Hs.cabinet(m,X[0]+.4,zb+1.7,PI/2,1.,.46,2,y=k,c='#7a4426',metal='#c8a860');Hs.quilt(m,X[0]+.4,k+h,zb+1.7,PI/2,['#d8b85a','#3c5c88','#a8343c'],w=.8);Hs.lampstand(m,X[1]-.5,zb+1.2,k)
def f_jag(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;c=(X[3]+X[5])/2;pscreen(m,c,zb+.6,y,['peo%d'%(i%4) for i in range(8)],.52,1.85);seat(m,c,zb+1.45,y,0,'#6a3a5c','#d8b04a',2.0,1.05)
    for s in(1,-1):candle(m,c+s*1.8,zb+1.5,y,1.2);mats(m,[(c+s*1.6,zb+3.3),(c+s*1.6,zb+3.94),(c+s*.6,zb+5.)],y)
    Gd.brazier(m,c-1.1,zb+2.5,y);chamber(m,xl+2.7,X[3]-.13,zb+.13,zf-.13,b+.013,'queen');k=b+.013;x0,x1=X[5]+.13,xr-.13;e=(x0+x1)/2;pscreen(m,e,zb+.5,k,['cha%d'%(i%4) for i in range(8)],.46,1.5);seat(m,e,zb+1.25,k,0,'#355a48','#c8a04a',1.7,.9);sdesk(m,e,zb+2.1,k,PI);bookrack(m,x1-.26,zb+2.6,k,-PI/2,1.4,1.4,3);Hs.lampstand(m,x0+.6,zb+1.6,k);Hs.soban(m,e-1.8,zb+3.2,k,.3)
def f_sug(m,X,Z,b,zf,zb,xl,xr):
    f_gwan(m,X,Z,b,zf,zb,xl,xr)
def ton(lod): # Tongmyeongjeon: only the platform, the broad terrace and the column stones were left after the fire of 1790
    m=Mesh(415,lod);rg=m.rg;w,d=20.4,10.4;b=1.15;px,pz=w/2+1.3,d/2+1.35;X=bay(7,w,1.1);Z=[-d/2,-d/2+1.9,0,d/2-1.9,d/2]
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8,holes=((-w/2+.25,-d/2+.25,w/2-.25,d/2-.25),));tier(m,-7.6,7.6,pz,pz+6.4,.78,0,rg,skip='b');slabs(m,-7.2,pz+.02,7.2,pz+6.0,.78,rg,1.)
    m.push(0,0,pz);stairs(m,3.4,b-.78,.78,rg,n=2,cheek=False);m.pop()
    for q in(-4.6,0,4.6):m.push(q,0,pz+6.4);stairs(m,2.2,.78,0,rg);m.pop()
    m.push(px,0,2.4,PI/2);stairs(m,1.6,b,0,rg);m.pop() # the pond lies against the west side
    m.floor(-w/2,-d/2,w/2,d/2,b-.03)
    if lod:m.quad([-w/2,b-.03,d/2],[w/2,b-.03,d/2],[w/2,b-.03,-d/2],[-w/2,b-.03,-d/2],(EARTH2,'#8f8468'),seg=4)
    else:Pl.soil(m,-w/2+.2,-d/2+.2,w/2-.2,d/2-.2,b-.09,rg)
    for x in X:
        for z in Z: # column stones, a few split or tipped by the heat
            j=rg.random();m.push(x+rg.normal(0,.015),b-.06,z+rg.normal(0,.015),rg.normal(0,.04),rg.normal(0,.05) if j<.15 else 0);m.box(-.40,-.12,-.40,.40,.12,.40,(GRAN,lin(GR)*rg.uniform(.72,.98)),.03,.5);m.lathe([(0,.21),(.27,.21),(.29,.19),(.30,.10)],(GRAN,lin(GR)*rg.uniform(.7,.95)),16 if not lod else 7);m.pop();m.solid(x-.3,z-.3,x+.3,z+.3,b-1,b+.18)
    if not lod:
        for z in(Z[1],Z[3]): # sill stones of the rooms
            for i in(0,1,5,6):m.box(X[i]+.42,b-.10,z-.10,X[i+1]-.42,b+.03,z+.10,(GRAN,lin(GR)*rg.uniform(.75,.95)),.02,.6,ax=0)
        for _ in range(16):x,z=rg.uniform(-9,9),rg.uniform(-4.4,4.4);m.push(x,b-.05,z,rg.uniform(0,6));s=rg.uniform(.08,.17);m.box(-s*1.4,-.02,-s,s*1.4,rg.uniform(.05,.10),s,(CLAY,'#8a8a88'),.012,.4);m.pop()
        O=[(rg.uniform(-w/2+.4,w/2-.4),b-.08,rg.uniform(-d/2+.4,d/2-.4)) for _ in range(20)];rowof(m,BUS(),O,(.35,.7));sod(m,-w/2+.3,-d/2+.3,w/2-.3,d/2-.3,b-.10,1500)
    return m
def tpo(lod): # stone-railed pond west of Tongmyeongjeon and the round-rimmed spring that feeds it
    m=pond(lod,416,rect(5.2,12.8),yw=-1.05,dep=1.75,lot=0,cop=.42,top=.08);rg=m.rg;x,z=2.6+.21,6.4+.21
    for P in([(-x,-1.0),(-x,-z),(x,-z),(x,-1.0)],[(-x,1.0),(-x,z),(x,z),(x,1.0)]):srail(m,P,.08)
    if not lod:m.push(0,0,0)
    else:m.push(0,0,0)
    for q in(-1,0,1): # flat stone bridge of three slabs on a bowed line
        m.box(-3.0,.02,q*.58-.285,3.0,.27,q*.58+.285,(GRAN,lin(GR)*rg.uniform(.92,1.05)),.03,.7,ax=0)
    m.box(-.18,-1.75,-.8,.18,.02,.8,(GRAN,GR),.02,.6);m.floor(-3.1,-.87,3.1,.87,.27)
    for s in(1,-1):srail(m,[(-2.6,s*.92),(2.6,s*.92)],.22,.62,1.3)
    m.pop()
    m.col=[c for c in m.col if not(c[0]<-2 and c[3]>2 and c[1]<0<c[4])] if 0 else m.col
    m.push(0,0,-9.3);t=sp(0,2*PI,25)[:-1];g=(GRAN,'#dcd4c8');m.lathe([(.42,-.55),(.42,.12),(.45,.17),(.62,.17),(.66,.12),(.66,-.3)],g,26 if not lod else 10);m.lathe([(0,-.02),(.43,-.02)],(GLAZE,'#1c2c2a'),20);m.box(-.16,-.2,.60,.16,.05,2.5,g,.02,.6,ax=2);m.box(-.055,.045,.60,.055,.056,2.5,(GLAZE,'#1c2c2a'),0,.6,ax=2);m.solid(-.6,-.6,.6,.6,-1,.5);slabs(m,-1.7,-1.6,1.7,-.7,.04,rg,.6) if not lod else None;m.pop();return m
def hwg(lod,seed=420,L=20.,st=False,ch=False): # four planted steps against the hillside; z=0 at the foot, the hill behind
    m=Mesh(seed,lod);rg=m.rg;x0,x1=-L/2,L/2;h=.85;dz=2.1;n=4;gp=((x0,-1.35),(1.35,x1)) if st else((x0,x1),)
    for i in range(n):
        y=(i+1)*h;z=-i*dz;zb=-(i+1)*dz-(1.6 if i==n-1 else 0)
        for a,c in gp:
            if lod:m.box(a,y-1.9,z-.4,c,y,z,(GRAN,GR),0,3)
            else:st2(m,a,c,y-.22,y,z+.03,rg,big=True);st2(m,a,c,y-.52,y-.22,z,rg,big=True);st2(m,a,c,y-h-(.9 if i==0 else .1),y-.52,z+.01,rg,big=True)
            m.quad([a,y-.03,z-.35],[c,y-.03,z-.35],[c,y-.03,zb],[a,y-.03,zb],GRS,seg=1.2);m.floor(a,zb,c,z+.02,y);m.solid(a,z-.35,c,z,y-1.5,y) if 0 else None
        if not lod:
            for a,c in gp:
                sod(m,a+.2,zb+.1,c-.2,z-.5,y-.04,int(22*(c-a)));k=int((c-a)*.62);O=[(rg.uniform(a+.6,c-.6),y-.02,z-.45-rg.uniform(.2,1.3)) for _ in range(k)];cc=['#c83c54','#f0e6e0','#e89ab0'];[rowof(m,PEO(cc[j],j),O[j::3],(.8,1.2)) for j in range(3)];rowof(m,BUS(),[(rg.uniform(a+.6,c-.6),y-.02,z-rg.uniform(.6,1.6)) for _ in range(int((c-a)*.25))],(.6,1.1))
            if i==1:
                for q in((-6.4,6.4) if st else (-6.,1.,7.)):m.push(q,y-.03,z-1.05);oddstone(m,rg);m.pop()
    if ch:
        for q in(-3.4,3.4):Na.chim(m,q,-2.95,2*h,rg)
    if st:
        H_=n*h;N=19;run=n*dz/(N-1)
        if lod:m.beam([0,-.1,.6],[0,H_-.05,-(n*dz)+.1],2.5,.3,(GRAN,GR),bv=0)
        else:
            for i in range(N):y=(i+1)*H_/N;z=.10-i*run;st2(m,-1.2,1.2,y-H_/N-.02,y,z,rg,big=True,dep=.55)
            for s in(1,-1):m.beam([s*1.33,-.05,.5],[s*1.33,H_+.02,-(n*dz)+.05],.26,.42,(GRAN,'#e8e2d6'),bv=.02)
        for i in range(N):m.floor(-1.35,.10-(i+1)*run-.02 if i<N-1 else -n*dz-1.6,1.35,.10-i*run,(i+1)*H_/N)
    return m
def rt(lod,seed=425,L=10.,h=1.9,st=False): # low terrace wall, with steps when st
    m=Mesh(seed,lod);rg=m.rg;x0,x1=-L/2,L/2
    if lod:m.box(x0,-.6,-.45,x1,h,0,(GRAN,GR),0,3)
    else:st2(m,x0,x1,h-.24,h,.03,rg,big=True);st2(m,x0,x1,h*.45,h-.24,0,rg,big=True);st2(m,x0,x1,-.6,h*.45,.01,rg,big=True)
    m.quad([x0,h+.012,-.4],[x1,h+.012,-.4],[x1,h+.045,-5.4],[x0,h+.045,-5.4],(EARTH2,'#a09a8c'),seg=1.5);m.floor(x0,-4.8,x1,.03,h)
    if st:stairs(m,4.2,h,0,rg)
    return m
def gca(lod): # Gwancheondae: granite platform of 1688 for watching the sky
    m=Mesh(426,lod);rg=m.rg;h=2.2;a=1.45
    for r in range(4):
        m.push(0,0,0,r*PI/2)
        if lod:m.box(-a,-.4,a-.4,a,h,a,(GRAN,GR),0,3)
        else:
            y=-.3
            for i,q in enumerate((.62,.54,.50,.46,.38)):st2(m,-a-.0,a+.0,y,y+q-.004,a+(.05 if i==4 else 0)-i*.012,rg,big=i%2==0,dep=.5);y+=q
        m.pop()
    m.floor(-a,-a,a,a,h);m.solid(-a,-a,a,a,-1,h-.05);slabs(m,-a+.1,-a+.1,a-.1,a-.1,h,rg,.8) if not lod else m.quad([-a,h,a],[a,h,a],[a,h,-a],[-a,h,-a],(GRAN,GR),seg=3)
    e=a-.12;srail(m,[(-.55,-e),(-e,-e),(-e,e),(e,e),(e,-e),(.55,-e)],h,.62,.95)
    m.box(-.42,h,-.32,.42,h+.62,.32,(GRAN,'#ded5c8'),.02,.5);m.solid(-.45,-.35,.45,.35,h-1,h+1.2);B_=(BRONZE,'#8a7440') # a small instrument with two rings
    if not lod:
        t=sp(0,2*PI,33)
        for q,R in((0,.30),(1,.27)):P=np.c_[np.cos(t)*R,np.sin(t)*R*(.62 if q==0 else 1),np.sin(t)*R*(.78 if q==0 else 0)];m.tube(P+[0,h+.98,0],.014,B_,7,cap=False)
        m.tube([[0,h+.98-.27*.78,.27*.62],[0,h+.98+.27*.78,-.27*.62]],.008,B_,6);[m.tube([[s*.30,h+.62,0],[s*.30,h+.98,0]],.016,B_,7) for s in(1,-1)]
    m.push(0,0,-a,PI);stairs(m,1.0,h,0,rg,run=.27);m.pop();return m
def sip(lod): # corner pavilion where the walls of the front gate meet the galleries
    m=Mesh(427,lod);rg=m.rg;w=3.0;b=1.35;hc=2.85;r=.17;X=Z=np.array([-w/2,w/2]);tier(m,-2.35,2.35,-2.35,2.35,b,0,rg);slabs(m,-1.95,-1.95,1.95,1.95,b,rg,.6);S,yc=outer(m,X,Z,w,w,b,hc,r,lambda sd,i:None,rg)
    for a,E,off in S:m.push(0,0,0,a);nangan(m,(E[0]+.15,off),(E[1]-.15,off),b,.6) if a!=0 else None;m.pop()
    pyr(m,w,w,ik(m,S,yc),1.35,.72,.45,3);m.push(0,0,2.35);stairs(m,1.2,b,0,rg);m.pop();return m
def hcj(lod): # Hwanchwijeong
    return pav(lod,428,[-3.3,-1.1,1.1,3.3],[-2.2,0,2.2],t=.5,b=.92,hc=2.55,st=lambda s,i:('rail',None,W_)[i] if s=='F' else (W_,'rail','rail')[i] if s=='B' else 'rail' if s=='L' else W_,out=.9,ov=1.25,hr=2.2,figs=3,sign='s:環翠亭',sh=.50,rooms=((1.1,3.3,-2.2,2.2),),inner=(('x',1.1,-2.2,2.2,1),),boards=[(-3.22,-2.12,1.08,2.12)],steps=(('F',0,1.5),),furn=lambda m,X,Z,b:(mats(m,[(-2.2,-.6),(-2.2,.6),(-.4,-.6)],b+.006),sdesk(m,-1.3,-.4,b+.006,0),seat(m,2.2,-1.3,b+.013,0,'#355a48','#c8a04a',1.2,.7,False),Hs.lampstand(m,2.9,-.2,b+.013)))
def yc_(lod): # paved court of the throne hall
    m=Mesh(430,0);rg=m.rg;b=nb_();gx=17.0;gz=55.9;hol=[(-13.05,-8.45,13.05,15.85),(-2.7,15.8,2.7,17.0),(-8.4,15.8,-6.0,17.0),(6.0,15.8,8.4,17.0),(12.9,3.4,14.6,5.8),(-14.6,3.4,-12.9,5.8),(-2.33,16.9,2.33,54.4),(-7.0,54.0,7.0,56)]
    rough(m,-gx,-16.,gx,gz,rg,hol,b);way(m,-1,16.95,1,53.9,2,b,rg);m.quad([-gx-.1,.018,gz],[gx+.1,.018,gz],[gx+.1,.018,-16.],[-gx-.1,.018,-16.],(EARTH2,'#8f8468'),seg=2.)
    for s in(1,-1):
        for i in range(12):
            x,z=s*4.9,20.2+i*2.75;m.push(x,0,z);m.box(-.20,-.1,-.13,.20,.14,.13,(GRAN,GR),.015,.5);m.box(-.155,.14,-.075,.155,.82,.075,(GRAN,'#ded5c8'),.012,.5);m.box(-.185,.82,-.10,.185,.88,.10,(GRAN,GR),.02,.5);art(m,[-.135,.17,.0765],[.135,.17,.0765],[.135,.79,.0765],[-.135,.79,.0765],'r%d'%i,seg=1);m.pop();m.solid(x-.2,z-.13,x+.2,z+.13,-.2,.9)
    flush(m,b);return m
W3=((-2.3,-.98,.085),(-.95,.95,.15),(.98,2.3,.085))
# courts are drawn in one frame: x runs east from the throne hall, z south
nost=lambda x,z:abs(x-76.9-(z*.045))>3.3
def yd_(*a,**k):
    k.setdefault('lanes',((-1.0,1.0,.09),));return yard(*a,back=.04,front=.04,**k)
Y_=dict(
 yo=lambda l:yd_(440,[(62.6,-24.2,126,24.2)],[(65.3,-1,72.2,1,0),(82.1,-2.6,124.6,-.6,0)],nost,lanes=W3),
 yc=yc_,
 yb=lambda l:yd_(442,[(-37.6,-22,-18.2,24.5)],[(-36.2,-1,-19.6,1,0)]),
 yh=lambda l:yd_(443,[(-60.8,-33,-40.6,7.6)],[(-46.8,-9.6,-44.8,7.2)]),
 yk=lambda l:yd_(444,[(-93,-68,-38.4,-34)],[(-54.2,-45.3,-52.2,-39.8),(-76.4,-52,-55.,-50,0)]),
 yt=lambda l:yd_(445,[(-117,-121.3,-52,-81)],[(-98.8,-95.6,-96.8,-83.6),(-71.8,-99.0,-69.8,-83.6)],lambda x,z:not(abs(x+113)<3.0 and abs(z+109)<6.8)),
 yj=lambda l:yd_(446,[(-114,-169.6,-67,-133.8)],[(-86,-154.7,-69,-152.7,0)]),
 ye=lambda l:yd_(447,[(-48.,-117.8,-6.6,-88.4)],[(-18.7,-100.4,-16.7,-88.8)]),
 ym=lambda l:yd_(448,[(-20.8,24.3,8,60)],[(-7.8,40.8,-5.8,52.4)]),
 yg=lambda l:yd_(449,[(-103.2,12.2,-81,45.)],[(-93.2,27.6,-91.2,41.4)]))
cr=lambda l,L,nb,seed,**k:Pl.cor(l,L,nb,5.5,3.15,.5,seed=seed,**k);SA=['door','win','door','win'];SB=['plank','win','door','plank']
hg=Na.hg
KIND=dict(hong=hong,okc=okc,mjm=mjm,mye=mye,brd=brd,sung=sung,ham=ham,ton=ton,tpo=tpo,gca=gca,sip=sip,hcj=hcj,
 bny=lambda l:og(l,404,3.0,3.05,.10,'s:賓陽門',5.5,d=1.9),sei=lambda l:og(l,431,3.7,3.5,.18,'s:宣仁門',3.0,.21,2.2,2.7,.7),wol=lambda l:og(l,432,3.1,3.3,.18,'s:月覲門',2.5,.19,2.0,2.7,.65),
 mun=lambda l:Pl.seon(l,10.6,9.4,'s:文政殿',False,3.1,408,3.2),mung=lambda l:sgate(l,6.6,4.0,'s:文政門'),
 hwan=lambda l:jeon(l,19.12,8.62,7,4,1.20,3.35,(2,5),409,sign='s:歡慶殿',toe=True,wol=(10.4,4.8,.66),hr=3.1,ov=1.75,furn=f_hwan,signh=.82,lift=.6),
 gyc=lambda l:jeon(l,19.12,8.62,7,4,1.45,3.30,(2,5),410,sign='s:景春殿',toe=True,hr=3.1,ov=1.75,furn=f_gyc,signh=.82,lift=.6),
 yang=lambda l:jeon(l,16.4,8.4,6,4,1.15,3.25,(2,4),411,sign='s:養和堂',toe=True,wol=(9.6,4.0,.60),hr=3.0,ov=1.7,furn=f_yang,signh=.78),
 yeo=lambda l:jeon(l,13.2,6.8,5,3,.80,2.95,(1,3),412,sign='s:迎春軒',hr=2.7,ov=1.45,furn=f_yeo,figs=0,key=1.,signh=.6),
 jib=lambda l:jeon(l,11.6,6.2,5,3,.75,2.90,(1,3),413,sign='s:集福軒',hr=2.6,ov=1.4,furn=f_jib,figs=0,key=1.,signh=.56,out=1.1),
 jag=lambda l:jeon(l,21.6,10.2,8,4,1.30,3.4,(3,5),414,sign='s:慈慶殿',toe=True,wol=(12.,5.4,.80),hr=3.4,ov=1.8,furn=f_jag,signh=.84,lift=.62),
 sug=lambda l:jeon(l,14.6,6.4,6,3,.95,3.05,(2,4),429,sign='s:壽康齋',hr=2.7,ov=1.5,furn=f_sug,figs=3,key=1.,signh=.6),
 hwa=lambda l:hwg(l,420),hwb=lambda l:hwg(l,421,st=True),hwc=lambda l:hwg(l,422,ch=True),
 rt=lambda l:rt(l),rts=lambda l:rt(l,424,st=True),
 bedk=lambda l:Na.bedk(l),jang=Na.jang,pgate=Na.pgate,w10=lambda l:Na.wall(l,10.),w5=lambda l:Na.wall(l,5.),w2=lambda l:Na.wall(l,2.5),
 ga=lambda l:cr(l,12.95,4,450,styles=SA),gb=lambda l:cr(l,12.95,4,451,styles=SB),go=lambda l:cr(l,12.95,4,452,styles=SB,open_=2),ge=lambda l:cr(l,12.95,4,453,styles=SA,ends=(1,0)),gf=lambda l:cr(l,12.95,4,454,styles=SA,ends=(0,1)),
 gi=lambda l:cr(l,9.1,3,455,styles=SA),gie=lambda l:cr(l,9.1,3,456,styles=SB,ends=(1,0)),gif=lambda l:cr(l,9.1,3,457,styles=SB,ends=(0,1)),gje=lambda l:cr(l,9.4,3,458,styles=SA,ends=(1,0)),gjf=lambda l:cr(l,9.4,3,459,styles=SA,ends=(0,1)),
 wsu=lambda l:cr(l,11.6,4,460,styles=['win','win','win','win'],wat=2.75),
 hg=lambda l:hg(l,seed=461),hgk=lambda l:hg(l,seed=462,styles=['door','plank','win','door'],kitch=(1,)),hge=lambda l:hg(l,(1,0),seed=463),hgf=lambda l:hg(l,(0,1),seed=464),hgo=lambda l:hg(l,open_=1,seed=465,L=9.,nb=3),hg3e=lambda l:hg(l,(1,0),L=9.,nb=3,seed=466),hg3f=lambda l:hg(l,(0,1),L=9.,nb=3,seed=467),hgb=lambda l:hg(l,(1,1),seed=468,styles=['door','plank','win','door'],kitch=(1,)),hg3b=lambda l:hg(l,(1,1),L=9.,nb=3,seed=469),**Y_)
def build(kind='hong',lod=0):
    m=KIND[kind](lod)
    if kind in('ton','tpo','gca','rt','rts','okc') or kind in Y_:return m
    for i in range(len(m.c)):m.u[i],m.c[i]=lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):
        if pn in('hclump','rice','straw','lotuspad','lotus','bush') or pn[:5]=='peony':continue
        p,n,u,c,t=ar;u,c=lac(u,c);m.inst[i]=(pn+'_p',(p,n,u,c,t),M,o,cc)
    return m
