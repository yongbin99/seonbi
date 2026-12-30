import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
# tiled courtyard house of a comfortable commoner family near Jongno: main wing with kitchen, inner room, open hall, side room; west wing with study and store
from lib import *;from roof import *;from pavilion import column,stones;import shop,goods,json
from shop import gableroof,endgable,pebble,hang;from goods import jar,basket,tray,cushion,brazier,pipe,shelf,lamp
WD,WDD='#c6b49e','#a08c78';FL='#dcb868' # oiled paper floor
G0=.36;FH=.80;H=2.95
BZ=-.004 # back of the lattice bars; jongmyo.py brings them clear of the paper
def leaf(m,x0,y0,x1,y1,z,paper=True,kind='se',t=.034,board=0): # one lattice door or window leaf, front face toward +z
    w=(BEAM,WD);f=.05;m.box(x0,y0,z-t/2,x0+f,y1,z+t/2,w,.004,.6);m.box(x1-f,y0,z-t/2,x1,y1,z+t/2,w,.004,.6);m.box(x0+f,y0,z-t/2,x1-f,y0+f,z+t/2,w,.004,.6);m.box(x0+f,y1-f,z-t/2,x1-f,y1,z+t/2,w,.004,.6);yb=y0+f
    if board:m.box(x0+f,yb,z-.007,x1-f,yb+board,z+.007,(PLANK,WD),.002,.4);m.box(x0+f,yb+board,z-t/2,x1-f,yb+board+.04,z+t/2,w,.003,.6);yb+=board+.04
    X0,X1,Y0,Y1=x0+f,x1-f,yb,y1-f;b=.0055
    if not m.lod:
        n=max(2,int(round((X1-X0)/.062)))
        for k in range(1,n):q=X0+(X1-X0)*k/n;m.box(q-b,Y0,z+BZ,q+b,Y1,z+.012,w,0,.6)
        hh=Y1-Y0
        for c,r in(((.09,3),(.5,5),(.91,3)) if hh>.9 else ((.18,3),(.82,3))):
            for j in range(r):q=Y0+hh*c+(j-(r-1)/2)*.055;m.box(X0,q-b,z+BZ,X1,q+b,z+.0125,w,0,.6)
    if paper:
        q=(HANJI,'#fdf6e6')
        for s,zz in((1,z-.0045),(-1,z-.0055)):a,c=(X0,X1) if s>0 else (X1,X0);m.quad([a,Y0,zz],[c,Y0,zz],[c,Y1,zz],[a,Y1,zz],q,seg=.4)
    m.tube([[ (x0+x1)/2-.02,(y0+y1)/2,z+t/2],[(x0+x1)/2+.02,(y0+y1)/2,z+t/2]],.006,(BRONZE,'#666666'),5) if 0 else None
def door2(m,x0,x1,y0,y1,z,op=0.,board=0): # pair of leaves in a frame; op = opening angle of the right leaf (outward)
    w=(BEAM,WDD);m.box(x0-.07,y0-.07,z-.05,x1+.07,y0,z+.05,w,.006,.5);m.box(x0-.07,y1,z-.05,x1+.07,y1+.07,z+.05,w,.006,.5);[m.box(*e,w,.006,.5) for e in((x0-.07,y0,z-.05,x0,y1,z+.05),(x1,y0,z-.05,x1+.07,y1,z+.05))];c=(x0+x1)/2
    for sg,a in((-1,op if op<0 else 0),(1,op if op>0 else 0)):
        hx=x0 if sg<0 else x1
        if op and (op>0)==(sg>0):m.push(hx,0,z+.03,-sg*(PI-abs(op)) if 0 else (abs(op) if sg>0 else -abs(op)));leaf(m,-(c-x0)+.003 if sg>0 else .003,y0+.005,-.003 if sg>0 else (c-x0)-.003,y1-.005,0,board=board);m.pop()
        else:leaf(m,x0+.003 if sg<0 else c+.002,y0+.005,c-.002 if sg<0 else x1-.003,y1-.005,z+.01,board=board)
        if not m.lod:
            r=c+sg*.05
            if not(op and (op>0)==(sg>0)):t=np.linspace(0,2*PI,11);m.tube(np.c_[r+np.cos(t)*.022,(y0+y1)/2+np.sin(t)*.022,np.full(11,z+.036)],.0035,(BRONZE,'#777777'),5,cap=False)
def wall(m,x0,x1,z,y0=G0,y1=H,foot=.44,out=1,inside='#efe6d2',rail=()): # timber-framed wall: earth-plastered foot, white panel; out=+1 outside faces +z
    w=(BEAM,WD);m.box(x0,y0,z-.05,x1,y0+foot-.1,z+.05,(EARTHW,'#b8ada0'),0,.35);m.box(x0,y0+foot-.1,z-.06,x1,y0+foot,z+.06,w,.008,.5);m.box(x0,y0+foot,z-.03,x1,y1,z+.03,(LIME,'#eee6d6'),0,.32);[m.box(x0,y-.04,z-.05,x1,y+.04,z+.05,w,.007,.5) for y in rail]
def soban(m,x,z,y,a=0,food=1): # small dining table
    m.push(x,y,z,a);w=(FINE,'#8c4a2c');m.lathe([(0,.235),(.20,.235),(.21,.262),(.222,.262),(.215,.232),(.205,.222),(0,.222)][::-1],w,24)
    for k in range(4):an=k*PI/2+PI/4;m.tube([[math.cos(an)*.15,.225,math.sin(an)*.15],[math.cos(an)*.175,.14,math.sin(an)*.175],[math.cos(an)*.15,.05,math.sin(an)*.15],[math.cos(an)*.18,.0,math.sin(an)*.18]],[.013,.017,.011,.014],w,7)
    if food:
        for q,(r,h,xx,zz,c,fc) in enumerate(((.058,.062,-.09,.08,'#d8b870','#f4f0e4'),(.058,.055,.06,.09,'#d8b870','#8c6a3a'),(.04,.024,-.10,-.06,'#e8e6de','#5c7038'),(.04,.024,.0,-.09,'#e8e6de','#a03c22'),(.04,.024,.10,-.05,'#e8e6de','#4a3222'))):
            mt=(BRONZE,[5.5,4.3,2.2]) if q<2 else (GLAZE,c);m.lathe([(r*.5,.236),(r*.55,.24),(r*.95,.236+h*.6),(r,.236+h),(r*.94,.236+h),(r*.86,.236+h*.6),(0,.236+h*.45)],mt,16,xx,0,zz);m.lathe([(r*.9,.236+h*.8),(r*.5,.236+h*(1.25 if q==0 else .95)),(0,.236+h*(1.4 if q==0 else 1.0))],((CLOTH if q==0 else GLAZE),fc),14,xx,0,zz)
        m.tube([[.15,.27,.02],[.16,.268,.16]],.0035,(BRONZE,[5.5,4.3,2.2]),5);m.tube([[.17,.27,.02],[.18,.268,.16]],.0035,(BRONZE,[5.5,4.3,2.2]),5)
    m.pop()
def cabinet(m,x,z,a,w,d,tiers,y=FH,c='#9a5f38',h=.62,metal='#9a8a60'): # stacked clothes chests
    m.push(x,y,z,a);fw=(FINE,c);[m.box(sx*(w/2-.05)-.04,0,sz*(d/2-.05)-.04,sx*(w/2-.05)+.04,.09,sz*(d/2-.05)+.04,fw,.006) for sx in(1,-1) for sz in(1,-1)];i=(BRONZE,[3.0,2.5,1.5])
    for t in range(tiers):
        y0=.09+t*(h+.01);m.box(-w/2,y0,-d/2,w/2,y0+h,d/2,fw,.006,.3);m.box(-w/2+.03,y0+.03,d/2,w/2-.03,y0+h-.03,d/2+.006,(FINE,'#b8814e'),.003,.3)
        for k in(-1,1):m.box(k*w*.16-w*.15,y0+.16,d/2+.006,k*w*.16+w*.15,y0+h-.08,d/2+.014,fw,.003,.3);[m.box(k*w*.31-.03,yy,d/2+.012,k*w*.31+.03,yy+.045,d/2+.018,i,.001) for yy in(y0+.2,y0+h-.16)]
        m.lathe([(0,.006),(.05,.005),(.055,0)],i,20) if 0 else m.box(-.045,y0+h*.5-.05,d/2+.013,.045,y0+h*.5+.07,d/2+.02,i,.003);[m.box(k*(w/2-.035)-.035,yy,d/2+.004,k*(w/2-.035)+.035,yy+.05,d/2+.010,i,.001) for k in(1,-1) for yy in(y0,y0+h-.05)]
    m.box(-w/2-.05,.09+tiers*(h+.01),-d/2-.01,w/2+.05,.12+tiers*(h+.01),d/2+.04,fw,.006,.3);m.pop();return .12+tiers*(h+.01)
def quilt(m,x,y,z,a,cs,w=.75,d=.42): # folded bedding
    m.push(x,y,z,a)
    for k,c in enumerate(cs):
        n=9;t=np.linspace(-PI/2,PI/2,5);r=.04;pr=np.r_[np.c_[d/2-r+np.cos(t)*r,np.sin(t)*r],np.c_[-(d/2-r)-np.cos(t)*r,-np.sin(t)*r]];pr=np.r_[pr,pr[:1]];xs=np.linspace(-w/2,w/2,n);G=np.stack([np.c_[np.full(len(pr),q),(pr[:,1]*(.55 if abs(q)>w/2-.01 else 1))+.045+k*.085+.006*np.sin(q*9+k),pr[:,0]] for q in xs],1);U=np.stack([np.tile(np.linspace(0,1.1,len(pr))[:,None],(1,n)),np.tile(xs[None],(len(pr),1))],-1)/.45;m.grid(G,U,(CLOTH,c),cu=True)
        for s in(1,-1):q=G[:-1,0 if s<0 else -1];m.add(np.r_[[q.mean(0)],q],np.tile([s,0,0],(len(q)+1,1)),np.r_[[[0,0]],q[:,1:]]/.45,[[0,i+1,(i+1)%len(q)+1] for i in range(len(q))],(CLOTH,c))
    m.pop()
def screen(m,x,z,a,keys,y=FH,w=.42,h=1.45): # folding screen
    m.push(x,y,z,a);n=len(keys);cx=-n*w*.47
    for k,ky in enumerate(keys):s=1 if k%2 else -1;an=s*.30;m.push(cx+w*.47,0,0,an);m.box(-w/2,0,-.012,w/2,h,.012,(CLOTH,'#4a5460'),.003,.4);m.push(0,h*.54,.0135);m.sign(ky,w*.80,h*.76);m.pop();m.pop();cx+=w*.955
    m.pop()
def book(m,x,y,z,a,n):
    for k in range(n):m.push(x,y+k*.017,z,a+m.rg.normal(0,.08));m.box(-.10,0,-.14,.10,.0155,.14,(HANJI,['#b8924c','#a8823c','#c09a58'][k%3]),.002,1);m.box(-.097,.002,-.143,.099,.0135,.143,(HANJI,'#e8dcc0'),0,1);m.pop()
def lampstand(m,x,z,y=FH):m.lathe([(.11,0),(.12,.02),(.03,.05),(.018,.08),(.016,.5),(.03,.53),(.07,.55),(.075,.57),(.03,.565),(0,.56)],(FINE,'#6a3a24'),16,x,y,z);m.lathe([(.025,.565),(.045,.60),(.042,.60),(0,.59)],(GLAZE,'#e8e6de'),14,x,y,z);m.box(x-.004,y+.60,z-.004,x+.004,y+.625,z+.004,(GLOW,'#ffd890'),0);m.lamps.append([x,y+.68,z,38.])
def floorpaper(m,x0,x1,z0,z1,y=FH):
    m.box(x0,y-.12,z0,x1,y-.004,z1,(EARTHW,'#aea496'),0,.5);nx=max(1,int(round((x1-x0)/.95)));nz=max(1,int(round((z1-z0)/.75)))
    for i in range(nx):
        for j in range(nz):a,b=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx;c,d=z0+(z1-z0)*j/nz,z0+(z1-z0)*(j+1)/nz;m.box(a-.015,y-.004,c-.015,b+.015,y+((i+j)%2)*.0015,d+.015,(HANJI,FL),0,.3,ax=0)
def ceil(m,x0,x1,z0,z1,y):
    m.quad([x0,y,z0],[x1,y,z0],[x1,y,z1],[x0,y,z1],(HANJI,'#f3ead4'),seg=.45)
def roomskin(m,x0,x1,z0,z1,y0,y1,gaps): # papered inside faces; gaps: side -> list of (a,b,ya,yb) openings
    q=(HANJI,'#f1e8d2');e=.0
    for sd in'nsew':
        L=[(x0,x1)] if sd in'ns' else [(z0,z1)];a0,a1=L[0];R=[(a0,a1,y0,y1)]
        for g in gaps.get(sd,[]):
            N=[]
            for a,b,c,d in R:
                ga,gb,gc,gd=max(a,g[0]),min(b,g[1]),max(c,g[2]),min(d,g[3])
                if ga>=gb or gc>=gd:N.append((a,b,c,d));continue
                N+=[r for r in((a,ga,c,d),(gb,b,c,d),(ga,gb,c,gc),(ga,gb,gd,d)) if r[1]-r[0]>.005 and r[3]-r[2]>.005]
            R=N
        for a,b,c,d in R:
            if sd=='n':m.quad([a,c,z0],[b,c,z0],[b,d,z0],[a,d,z0],q,seg=.35)
            if sd=='s':m.quad([b,c,z1],[a,c,z1],[a,d,z1],[b,d,z1],q,seg=.35)
            if sd=='w':m.quad([x0,c,b],[x0,c,a],[x0,d,a],[x0,d,b],q,seg=.35)
            if sd=='e':m.quad([x1,c,a],[x1,c,b],[x1,d,b],[x1,d,a],q,seg=.35)
def yardwall(m,x0,x1,z,h=1.75,out=1): # rubble in clay with a small tile coping, along x
    rg=m.rg;y=-.25;t=.21
    m.box(x0,-.4,z-t+.05,x1,h,z+t-.05,(EARTHW,'#b0a596'),0,.4)
    if not m.lod:
        while y<h-.05:
            hh=rg.uniform(.15,.24);hh=h-y if h-y-hh<.10 else hh
            for s in(1,-1):
                q=x0
                while q<x1-.02:l=min(rg.uniform(.2,.44),x1-q);l=x1-q if x1-q-l<.12 else l;pebble(m,q+l/2,y+hh/2,z+s*(t-.075),l/2-.007,hh/2-.007,.095,(STONE,'#d8cdbb'),s<0);q+=l
            y+=hh
    else:[m.quad([x0,-.3,z+t],[x1,-.3,z+t],[x1,h,z+t],[x0,h,z+t],(STONE,'#cdc2b0'),seg=1),m.quad([x1,-.3,z-t],[x0,-.3,z-t],[x0,h,z-t],[x1,h,z-t],(STONE,'#cdc2b0'),seg=1)]
    m.push((x0+x1)/2,0,z);cap(m,x1-x0,h,.33);m.pop()
def cap(m,L,y,ov,lift=0,end=0): # little two-sided tile roof
    R=ov*.62;r=Roof(m,L+2*end,2*ov,y,R,hr=0,lift=lift,out=0,k=.12,ridge_up=0)
    (r.lay1 if m.lod else r.lay)();
    if not m.lod:r.eave()
    r.deck(-.03,(EARTHW,'#b4aa9c'),nz=3);[m.box(-L/2-end,y-.10,s*.16-.05,L/2+end,y+.10,s*.16+.05,(EARTHW,'#b4aa9c'),0,.6) for s in(1,-1)];ridge(r,r.A-.02,n=2,w=.17,ends=0);return r
def build(lod=0,seed=33):
    m=Mesh(seed,lod);rg=m.rg;w=(BEAM,WD)
    XM=[-4.2,-1.7,1.35,3.75,5.8];zb,zf,zw=-5.85,-1.95,-2.85;x0,x1=XM[0],XM[-1]
    # ---- platforms
    def plat(a,b,c,d,h):
        for r,(hx,hz) in((0,((b-a)/2,(d-c)/2)),(PI,((b-a)/2,(d-c)/2)),(PI/2,((d-c)/2,(b-a)/2)),(-PI/2,((d-c)/2,(b-a)/2))):m.push((a+b)/2,0,(c+d)/2,r);stones(m,-hx,hx,-.3,h,hz,rg,lmin=.4,lmax=1.0,dep=.3,col='#e0d6c6');m.pop()
        m.box(a+.05,-.3,c+.05,b-.05,h-.012,d-.05,(EARTH2,'#e0d8ca'),0,.35);m.floor(a,c,b,d,h)
    plat(x0-.45,x1+.45,zb-.4,zf+.62,G0);plat(-6.25,-2.35,-1.30,5.3,G0-.02)
    for q in((.0,zf+.95),(2.6,zf+.95),(-2.9,zf+.95),(-2.0,3.4)):m.push(q[0],0,q[1],0 if q[0]>-2 or q[1]<0 else PI/2);m.box(-.42,-.2,-.19,.42,.17,.19,(GRAN,'#dcd4c6'),.03,.2);m.pop();m.floor(q[0]-.4,q[1]-.3,q[0]+.4,q[1]+.3,.17)
    m.box(-.45,G0,zf+.02,.35,G0+.20,zf+.34,(GRAN,'#dcd4c6'),.025,.2);m.floor(-.45,zf,.35,zf+.34,G0+.2);m.box(1.9,G0,zf+.02,2.9,G0+.20,zf+.34,(GRAN,'#dcd4c6'),.025,.2);m.floor(1.9,zf,2.9,zf+.34,G0+.2) # step stones to the veranda
    # ---- main wing frame
    sq=lambda x,z,y1=H:(m.lathe([(0,G0+.12),(.155,G0+.12),(.165,G0+.09),(.19,G0-.02)],(GRAN,'#dcd4c8'),14,x,0,z),m.box(x-.095,G0+.115,z-.095,x+.095,y1,z+.095,w,.014,.5),m.solid(x-.1,z-.1,x+.1,z+.1,0,H))
    for x in XM:
        for z in(zb,zf)+((zw,) if x>-2 else ()):sq(x,z)
        m.beam([x,H-.02,zb-.1],[x,H-.02,zf+.2],.19,.27,w,.02);
        if x in(x0,x1):continue
        m.beam([x,H+.78,-1.0-3.9],[x,H+.78,1.0-3.9],.16,.2,w,.02);[m.box(x-.07,H+.1,z-.07,x+.07,H+.7,z+.07,w,.01) for z in(-4.8,-3.0)];m.box(x-.07,H+.88,-3.97,x+.07,H+1.35,-3.83,w,.01)
    for z in(zb,zf):m.tube([[x0-.2,H+.12,z],[x1+.2,H+.12,z]],.11,w,12,seg=.5);m.box(x0,H-.2,z-.06,x1,H-.02,z+.06,w,.012,.5,ax=0)
    m.tube([[-3.2,H+1.46,-3.9],[4.8,H+1.46,-3.9]],.10,w,10,seg=.6);[m.tube([[-3.2,H+.88,z],[4.8,H+.88,z]],.085,w,10,seg=.6) for z in(-4.85,-2.95)]
    # ---- main walls. outer north
    K0,K1,A0,A1,M0,M1,B0_,B1=XM[0],XM[1],XM[1],XM[2],XM[2],XM[3],XM[3],XM[4]
    m.push(0,0,zb,PI);wall(m,-K1+.1,-K0-.1,0,rail=(1.35,2.2));wall(m,-B1+.1,-B0_-.1,0,rail=(1.9,))
    wall(m,-A1+.1,-A0-.1,0,rail=(1.2,2.15));m.box(-M1+.1,G0,-.02,-M0-.1,FH+.35,.02,(PLANK,WD),.004,.4,ax=0)
    [m.box(-M1+.1+k*.44,FH+.35,-.018,-M1+.1+(k+1)*.44-.004,H-.2,.018,(PLANK,WD),.004,.4,ax=1) for k in range(5) if k not in(2,)];m.box(-M1+.1+.88,FH+1.6,-.018,-M1+.1+1.32,H-.2,.018,(PLANK,WD),.004,.4);leaf(m,-M1+.98,FH+.36,-M1+1.41,FH+1.58,.0,board=.2);m.pop();m.solid(x0,zb-.08,x1,zb+.08,0,H)
    for x,r,s in((x0,-PI/2,-1),(x1,PI/2,1)): # end walls
        m.push(x,0,0,r);a,b=(zb,zf) if s<0 else (-zf,-zb);wall(m,a+.1,b-.1,0,rail=(1.35,2.2) if s<0 else (1.9,),y1=H+.0);m.pop();m.solid(x-.08,zb,x+.08,zf,0,H)
    # cross walls between rooms
    def cross(x,a,b,y1=H-.2):m.push(x,0,0,PI/2);wall(m,-b+.05,-a-.05,0,y1=y1);m.pop();m.solid(x-.07,a,x+.07,b,0,H)
    cross(K1,zb,zf);cross(A1,zb,zw);cross(M1,zb,zw)
    # fronts: kitchen plank doors (one open), rooms
    f=zf;wall(m,K0+.1,K0+.62,f,rail=(2.2,));wall(m,K1-.62,K1-.1,f,rail=(2.2,));m.box(K0+.62,G0,f-.09,K1-.62,G0+.16,f+.09,w,.012,.4);m.box(K0+.6,2.42,f-.07,K1-.6,2.52,f+.07,w,.01);m.box(K0+.62,2.52,f-.03,K1-.62,H-.2,f+.03,(LIME,'#eee6d6'),0,.4);m.solid(K0,f-.07,K0+.62,f+.07,0,H);m.solid(K1-.62,f-.07,K1,f+.07,0,H)
    for sg,an in((-1,-1.75),(1,1.5)):
        hx=K0+.64 if sg<0 else K1-.64;L=(K1-K0-1.28)/2;m.push(hx,0,f-.02,-an*1.0 if 0 else (an if sg<0 else an));a,b=(0,L) if sg<0 else (-L,0)
        [m.box(a+(b-a)*k/3+.002,G0+.18,-.016,a+(b-a)*(k+1)/3-.002,2.40,.016,(PLANK,WDD),.004,.4,ax=1) for k in range(3)];[m.box(a+.02,y,-.045,b-.02,y+.07,-.014,w,.005) for y in(G0+.4,1.5,2.15)];m.pop()
    # inner room and side room fronts behind the veranda
    for a,b,op in((A0,A1,1.95),(B0_,B1,-1.9)):
        c=(a+b)/2;hw=.62;wall(m,a+.1,c-hw-.07,zw,rail=(2.42,));wall(m,c+hw+.07,b-.1,zw,rail=(2.42,));m.box(c-hw-.07,G0,zw-.05,c+hw+.07,FH-.0,zw+.05,(EARTHW,'#b8ada0'),0,.4);m.box(c-hw-.07,2.50,zw-.03,c+hw+.07,H,zw+.03,(LIME,'#eee6d6'),0,.4);door2(m,c-hw,c+hw,FH+.07,2.42,zw,op=op,board=.22)
        m.solid(a,zw-.07,c-hw if op<0 and 0 else c-hw,zw+.07,0,H);m.solid(c+hw,zw-.07,b,zw+.07,0,H);m.solid(c-hw if op>0 else c,zw-.05,c if op>0 else c+hw,zw+.05,0,H)
    # hall floor (short boards set in a frame) and veranda
    def maru(a,b,c,d,y,nx):
        m.box(a,y-.10,c,b,y-.05,d,(PLANK,WDD),0,.5);xs=np.linspace(a,b,nx+1)
        for i in range(nx+1):m.box(max(a,xs[i]-.05),y-.05,c,min(b,xs[i]+.05),y,d,(PLANK,'#cbb79e'),.003,.35,ax=2)
        for i in range(nx):
            z=c
            while z<d-.02:e=min(d,z+rg.uniform(.13,.17));e=d if d-e<.06 else e;m.box(xs[i]+.052,y-.05,z+.0015,xs[i+1]-.052,y+rg.normal(-.001,.0008),e-.0015,(PLANK,'#cbb79e'),.003,.4,ax=0);z=e
        m.floor(a,c,b,d,y)
    maru(M0+.07,M1-.07,zb+.07,zw,FH,3);maru(A0+.1,B1-.05,zw+.06,zf+.02,FH-.02,8);[m.box(q-.05,G0,zf-.10,q+.05,FH-.1,zf-.0,w,.008) for q in(-.7,.4,2.5,4.7)];m.box(A0+.1,FH-.17,zf-.05,B1,FH-.05,zf+.05,w,.01,.4)
    # rooms: paper skin, floors, ceilings
    c=(A0+A1)/2;roomskin(m,A0+.055,A1-.055,zb+.055,zw-.055,FH,2.62,{'s':[(c-.69,c+.69,FH,2.5)]});floorpaper(m,A0+.055,A1-.055,zb+.055,zw-.055);ceil(m,A0+.055,A1-.055,zb+.055,zw-.055,2.62);m.floor(A0,zb,A1,zw+.06,FH)
    c=(B0_+B1)/2;roomskin(m,B0_+.055,B1-.055,zb+.055,zw-.055,FH,2.62,{'s':[(c-.69,c+.69,FH,2.5)]});floorpaper(m,B0_+.055,B1-.055,zb+.055,zw-.055);ceil(m,B0_+.055,B1-.055,zb+.055,zw-.055,2.62);m.floor(B0_,zb,B1,zw+.06,FH)
    # ---- west wing: frame, study (south) and store (north)
    WX0,WX1=-5.92,-3.0;WZ=[-1.75,1.45,4.9];h2=2.72;F2=FH-.06
    for z in WZ:
        for x in(WX0,WX1):m.box(x-.09,G0+.09,z-.09,x+.09,h2,z+.09,w,.014,.5);m.solid(x-.1,z-.1,x+.1,z+.1,0,h2)
        m.beam([WX0-.15,h2,z],[WX1+.15,h2,z],.17,.24,w,.02)
    for x in(WX0,WX1):m.tube([[x,h2+.12,WZ[0]-.1],[x,h2+.12,WZ[2]+.25]],.10,w,12,seg=.5)
    m.push(WX0,0,0,-PI/2);wall(m,WZ[0]+.1,WZ[1]-.1,0,y1=h2,rail=(1.9,));wall(m,WZ[1]+.1,WZ[2]-.1,0,y1=h2,rail=(1.9,));m.pop();m.solid(WX0-.08,WZ[0],WX0+.08,WZ[2],0,h2)
    m.push(0,0,WZ[2],0);wall(m,WX0+.1,-5.3,0,y1=h2);wall(m,-3.95,WX1-.1,0,y1=h2);m.box(-5.3,G0,-.05,-3.95,1.18,.05,(EARTHW,'#b8ada0'),0,.4);m.box(-5.3,2.2,-.03,-3.95,h2,.03,(LIME,'#eee6d6'),0,.4);door2(m,-5.23,-4.02,1.25,2.13,0);m.pop();m.solid(WX0,WZ[2]-.08,WX1,WZ[2]+.08,0,h2)
    m.push(0,0,WZ[1],0);wall(m,WX0+.1,WX1-.1,0,y1=h2);m.pop();m.solid(WX0,WZ[1]-.07,WX1,WZ[1]+.07,0,h2)
    m.push(WX1,0,0,PI/2);cz=-3.2;hw=.62 # local x = -z
    wall(m,-WZ[2]+.1,cz-hw-.07,0,y1=h2);wall(m,cz+hw+.07,-WZ[1]-.1,0,y1=h2);m.box(cz-hw-.07,G0,-.05,cz+hw+.07,F2,.05,(EARTHW,'#b8ada0'),0,.4);m.box(cz-hw-.07,2.42,-.03,cz+hw+.07,h2,.03,(LIME,'#eee6d6'),0,.4);door2(m,cz-hw,cz+hw,F2+.07,2.34,0,op=2.0,board=.22)
    a,b=-WZ[1]+.1,-WZ[0]-.1;wall(m,a,a+.7,0,y1=h2);wall(m,b-.7,b,0,y1=h2);m.box(a+.7,2.3,-.05,b-.7,2.4,.05,w,.01);m.box(a+.7,2.4,-.03,b-.7,h2,.03,(LIME,'#eee6d6'),0,.4);n=6;L=b-a-1.4;[m.box(a+.7+L*k/n+.002,G0+.08,-.016,a+.7+L*(k+1)/n-.002,2.3,.016,(PLANK,WDD),.004,.4,ax=1) for k in range(n)];[m.box(a+.7,y,.014,b-.7,y+.08,.05,w,.006) for y in(.75,1.75)];m.box(a+.7,G0,-.07,b-.7,G0+.09,.07,w,.01);m.tube([[(a+b)/2-.3,1.25,.075],[(a+b)/2+.3,1.25,.075]],.022,w,8);[m.box((a+b)/2+s*.2-.03,1.17,.015,(a+b)/2+s*.2+.03,1.33,.11,w,.006) for s in(1,-1)];m.pop()
    m.solid(WX1-.07,WZ[0],WX1+.07,WZ[1],0,h2);m.solid(WX1-.07,WZ[1],WX1+.07,2.58,0,h2);m.solid(WX1-.07,3.82,WX1+.07,WZ[2],0,h2);m.solid(WX1-.05,3.2,WX1+.05,3.82,0,h2)
    m.push(0,0,0);[m.box(WX1+.05+k*.17,F2-.06,WZ[1]+.2,WX1+.05+(k+1)*.17-.003,F2-.02,WZ[2]-.1,(PLANK,'#cbb79e'),.004,.4,ax=2) for k in range(3)];[m.box(WX1+.42,G0,z-.04,WX1+.50,F2-.06,z+.04,w,.006) for z in(1.9,3.2,4.6)];m.pop();m.floor(WX1,WZ[1]+.1,WX1+.56,WZ[2]-.1,F2-.02)
    roomskin(m,WX0+.055,WX1-.055,WZ[1]+.055,WZ[2]-.055,F2,2.46,{'e':[(2.51,3.89,F2,2.42)],'s':[(-5.3,-3.95,1.18,2.2)]});floorpaper(m,WX0+.055,WX1-.055,WZ[1]+.055,WZ[2]-.055,F2);ceil(m,WX0+.055,WX1-.055,WZ[1]+.055,WZ[2]-.055,2.46);m.floor(WX0,WZ[1],WX1+.05,WZ[2],F2)
    # ---- roofs; the west roof runs into the main one, parts inside are cut away
    m.push((x0+x1)/2,0,-3.9);W,D=x1-x0,3.9;B=D/2+1.05;R=B*.64;q=(D/2)/B;y=H+.12+.11+.19-R*((1-q)-.345*q*(1-q));r=Roof(m,W+2.0,2*B,y,R,hr=1.75,lift=.30,out=.16,k=.32,ridge_up=.10);(r.lay1 if lod else r.lay)()
    if not lod:r.eave();rafters(r,D/2,.052,w,step=.30,dy=-.135,off=.10,inner=.05)
    r.deck(-.08,(EARTHW,'#c0b6a8'));r.ledge(.07,.09,.045,w,-.045);r.ledge(.05,.04,.045,(CLAY,'#8c8c8c'),0);ridge(r,r.A-r.H+.12,n=6 if not lod else 2,w=.24);hips(r,m);gab(r,m);m.pop();mr=r
    m2=Mesh(seed+1,lod);Lw=WZ[2]+3.6;cz=(WZ[2]-3.6)/2;m2.push((WX0+WX1)/2,0,cz,PI/2);r2=gableroof(m2,Lw-.0,WX1-WX0,h2+.10,ov=.95,end=.38,lod=lod,lift=.12);gb(m2,r2,Lw,h2);m2.pop()
    def inside(p):
        q=p-np.array([(x0+x1)/2,0,-3.9]);d=np.maximum(np.abs(q[:,2])/mr.B,(np.abs(q[:,0])-(mr.A-mr.B))/mr.B);ys=mr.y+mr.prof(np.clip(d,0,1.5));return (q[:,2]<mr.B-.05)&((p[:,1]<ys+.02)|(p[:,2]<-3.55))
    P,N,U,C,T=m2.arrays();k=~inside(P[T].mean(1))
    m.p.append(P);m.n.append(N);m.u.append(U);m.c.append(C);m.t.append(T[k]+m.k);m.k+=len(P)
    for nm,ar,M,o,cc in m2.inst:
        k=~inside(o+M[:,:,2]*.5 if nm in('cover','under') else o)
        if k.any():m.inst.append((nm,ar,M[k],o[k],cc[k]))
    # ---- yard wall and gate
    G=1.45;E=6.70;yardwall(m,-E,2-G,E);yardwall(m,2+G,E,E);m.push(0,0,0,PI/2);yardwall(m,-E,E,E);m.pop();m.push(0,0,0,PI);yardwall(m,-E,E,E);m.pop();m.push(0,0,0,-PI/2);yardwall(m,-E,E,E);m.pop()
    m.solid(-E,E-.22,2-G,E+.22,0,2);m.solid(2+G,E-.22,E,E+.22,0,2);m.solid(-E-.2,-E-.2,E+.2,-E+.2,0,2);m.solid(-E-.2,-E,-E+.2,E,0,2);m.solid(E-.2,-E,E+.2,E,0,2);gate(m,2,E,G)
    if not lod:inside_things(m,XM,zb,zf,zw,WX0,WX1,WZ,F2)
    yard(m);return m
def hips(r,m): # ridges of stacked tiles for the hip-and-gable roof
    for sx in(1,-1):
        for sz in(1,-1):
            xg=r.A-r.H+.06;zg=r.B-r.H;z=np.linspace(.1,zg+.2,7);P=r.S(np.full(7,sx*xg),sz*z,z/r.B)+[0,.03,0];r.course(P[::-1],3 if not m.lod else 1,.21,(CLAY,'#dcdcdc'));r.capline(P[::-1],.09);r.mangwa(P[-1]+[0,.0,0],P[-1]-P[-2],.28,.25)
            t=np.linspace(r.H,.35,10);x=r.A-t;zz=r.B-t;P=r.S(sx*x,sz*zz,zz/r.B)+[0,.03,0];r.course(P[::-1],3 if not m.lod else 1,.21,(CLAY,'#dcdcdc'));r.capline(P[::-1],.09);r.mangwa(P[-1],P[-1]-P[-2],.28,.25);m.beam(r.S(sx*(r.A-.22),sz*(r.B-.22),1)+[0,-.13,0],r.S(sx*(r.A-r.H),sz*(r.B-r.H),(r.B-r.H)/r.B)+[0,-.13,0],.14,.18,(BEAM,WD),bv=.012)
def gab(r,m):
    zg=r.B-r.H;xg=r.A-r.H-.03
    for sx in(1,-1):
        z=np.linspace(-zg,zg,13);top=r.S(np.full(13,xg),z,np.abs(z)/r.B)[:,1]-.06;bot=np.full(13,r.y+r.prof(zg/r.B)-.1);P=np.stack([np.c_[np.full(13,sx*xg),bot,z],np.c_[np.full(13,sx*xg),np.maximum(top,bot),z]],1);m.grid(P,np.stack([np.stack([z]*2,1),np.stack([bot,top],1)],-1)/2.4,(LIME,'#e8e0d0'),N=np.tile([sx,0.,0],(13,2,1)))
        for sz in(1,-1):q=np.linspace(0,zg+.1,8);E=r.S(np.full(8,sx*(xg+.10)),sz*q,q/r.B);r.rail(E+np.array([0,-.02,0]),.04,.2,(BEAM,WDD))
def gb(m,r,L,h): # south gable of the west wing (local +x end after the turn is north, -x south)
    D=3.15;zz=np.linspace(-D/2,D/2,13);sx=-1;top=r.S(np.full(13,L/2),zz,np.abs(zz)/r.B)[:,1]-.12;P=np.stack([np.c_[np.full(13,sx*L/2),np.full(13,h-.02),zz],np.c_[np.full(13,sx*L/2),top,zz]],1);m.grid(P,np.stack([np.stack([zz]*2,1),np.stack([np.full(13,h),top],1)],-1)/2.4,(LIME,'#e8e0d0'),N=np.tile([sx,0.,0],(13,2,1)))
    for sz in(1,-1):q=np.linspace(0,r.B-.04,10);E=r.S(np.full(10,sx*(r.A-.06)),sz*q,q/r.B);r.rail(E+np.array([0,-.035,0]),.045,.22,(BEAM,WDD))
def gate(m,x,z,G): # roofed gate: two posts, plank leaves standing open inward
    w=(BEAM,WD);m.push(x,0,z);h=2.35
    for s in(1,-1):m.box(s*1.05-.1,.05,-.1,s*1.05+.1,h,.1,w,.014,.5);m.lathe([(0,.10),(.17,.10),(.2,-.1)],(GRAN,'#dcd4c8'),14,s*1.05,0,0);m.solid(s*1.05-.12,-.2,s*1.05+.12,.2,0,h);a,b=sorted((s*1.15,s*G));m.box(a,-.3,-.16,b,1.9,.16,(EARTHW,'#b0a596'),0,.3);m.solid(a,-.2,b,.2,0,2)
    m.box(-1.0,.0,-.07,1.0,.10,.07,w,.012,.4);m.box(-1.35,h-.22,-.08,1.35,h-.02,.08,w,.014,.4);m.box(-1.0,h-.42,-.05,1.0,h-.32,.05,w,.01);[m.beam([s*1.05,h+.06,-.75],[s*1.05,h+.06,.75],.14,.16,w,.014) for s in(1,-1)];[m.tube([[-1.5,h+.2,q],[1.5,h+.2,q]],.07,w,10,seg=.5) for q in(-.6,.6)]
    for s in(1,-1):
        m.push(s*.94,0,-.06,-s*1.82);a,b=(0,.92) if s<0 else(-.92,0);[m.box(a+(b-a)*k/3+.002,.13,-.018,a+(b-a)*(k+1)/3-.002,h-.44,.018,(PLANK,WDD),.004,.4,ax=1) for k in range(3)];[m.box(a+.02,y,-.055,b-.02,y+.08,-.016,w,.006) for y in(.45,1.6)];m.pop()
    m.solid(.86,-1.0,1.04,-.05,0,2);m.solid(-1.04,-1.0,-.86,-.05,0,2);B=1.12;R=.62;r=Roof(m,3.3,2*B,h+.17,R,hr=0,lift=.10,out=.03,k=.25,ridge_up=.05);(r.lay1 if m.lod else r.lay)()
    if not m.lod:r.eave();rafters(r,.6,.042,w,step=.27,dy=-.115,off=.07,inner=.05)
    r.deck(-.07,(EARTHW,'#bcb2a4'));r.ledge(.06,.08,.04,w,-.04);ridge(r,r.A-.03,n=3,w=.2)
    zz=np.linspace(-1.0,1.0,9)
    for sx in(1,-1):q=np.linspace(0,B-.03,8);[r.rail(r.S(np.full(8,sx*(r.A-.05)),sz*q,q/B)+np.array([0,-.035,0]),.04,.18,(BEAM,WDD)) for sz in(1,-1)];P=np.stack([np.c_[np.full(9,sx*1.3),np.full(9,h),zz],np.c_[np.full(9,sx*1.3),r.S(np.full(9,1.3),zz,np.abs(zz)/B)[:,1]-.10,zz]],1);[m.grid(P-np.array([k*.02*sx,0,0]),np.stack([np.stack([zz]*2,1),P[...,1]],-1)/2.4,(LIME,'#e6dcc8'),N=np.tile([sx*(1-2*k),0.,0],(9,2,1))) for k in(0,1)]
    m.quad([-.42,h-.31,.053],[-.10,h-.31,.053],[-.10,h-.31,.053],[-.42,h-.31,.053],(HANJI,'#eee2c4')) if 0 else None
    for s,k in((-1,'ip1'),(1,'ip2')):
        a=json.load(open(ROOT+'/jongno/data/art.json'))[k];hh=1.0;ww=min(.2,hh*a[2]/a[3]);hh=ww*a[3]/a[2];m.push(s*1.05,1.45,.102);m.sign(k,ww,hh);m.pop()
    m.pop()
def firewood(m,x,z,L,h,a=0):
    m.push(x,0,z,a)
    def log(q):q.tube([[0,0,-.26],[0,0,.26]],.045,(BEAM,'#ffffff'),7)
    T=[];O=[];y=.05
    while y<h:
        q=-L/2+m.rg.uniform(0,.05)
        while q<L/2:T.append(rotm(m.rg.normal(0,.05),m.rg.normal(0,.04),m.rg.random()*6)@np.diag([m.rg.uniform(.7,1.15)]*2+[1]));O.append([q,y,m.rg.normal(0,.02)]);q+=.09
        y+=.078
    m.scatter(proto(log,'log'),T,O,.25,cols=[lin('#c8b49a')]*len(T));m.pop();
def inside_things(m,XM,zb,zf,zw,WX0,WX1,WZ,F2):
    rg=m.rg;K0,K1,A0,A1,M0,M1,B0_,B1=XM[0],XM[1],XM[1],XM[2],XM[2],XM[3],XM[3],XM[4]
    # kitchen: hearth bench with three cauldrons against the inner-room wall
    e=(EARTHW,'#c8b494');x0=K1-.98;m.box(x0,G0-.05,-5.55,K1-.06,G0+.50,-2.95,e,.05,.15);m.solid(x0,-5.6,K1,-2.9,0,G0+.52)
    for z,rr in((-5.05,.27),(-4.25,.33),(-3.4,.24)):
        m.lathe([(rr*.96,-.02),(rr*1.12,.0),(rr*1.12,.02),(rr,.025),(rr*.98,.05),(rr*.8,.10),(rr*.4,.13),(.04,.135),(.04,.135),(.045,.17),(0,.175)],(BRONZE,'#5a5450'),30,K1-.52,G0+.50,z);[m.box(K1-.52+s*rr*1.08-.03,G0+.50,z-.05,K1-.52+s*rr*1.08+.03,G0+.525,z+.05,(BRONZE,'#5a5450'),.004) for s in(1,-1)]
        m.push(x0,G0,z,-PI/2);m.poly([(-.19,0),(.19,0),(.19,.18),(.13,.27),(0,.30),(-.13,.27),(-.19,.18)],.012,(CLOTH,'#0a0806'),0);[m.box(*q,(STONE,'#8a8076'),.02,.2) for q in((-.27,-.02,-.05,-.18,.30,.04),(.18,-.02,-.05,.27,.30,.04),(-.27,.28,-.05,.27,.37,.04))];m.box(-.10,.01,.0,.10,.05,.02,(GLOW,'#ff7a30'),0) if z==-4.25 else None;m.pop()
        if z==-4.25:m.lamps.append([x0-.12,G0+.2,z,30.]);[m.tube([[x0-.45+rg.normal(0,.02),G0+.04,z-.1+k*.06],[x0+.02,G0+.07,z-.06+k*.04]],.022,(BEAM,'#a89684'),6) for k in range(4)]
    shelf(m,K0+.15,K0+2.35-.9,zb+.12,zb+.46,[1.25,1.65,2.02],G0,2.3)
    for y in(1.25,1.65,2.02):
        for k in range(6):r=rg.uniform(.06,.10);h=rg.uniform(.05,.09);gl=rg.random()<.6;m.lathe([(r*.5,0),(r*.52,.01),(r*.9,h*.6),(r,h),(r*.94,h),(r*.8,h*.55),(0,h*.35)],(GLAZE,['#e4e2da','#d6dcd4','#c8c4b8'][k%3]) if gl else (BRONZE,[5,4,2.1]),18,K0+.28+k*.205,y,zb+.29)
    jar(m,K0+.55,-3.7,.78,G0);jar(m,K0+.5,-3.0,.55,G0,lid=False);m.solid(K0+.1,-4.1,K0+.95,-2.7,0,1.1);basket(m,K0+1.25,-4.75,.24,.2,G0,(CLOTH,'#e8e0cc'));firewood(m,K0+.55,-4.7,.8,0,0) if 0 else None;[m.push(K0+.06,1.9-k*.0,-3.1-k*.45,PI/2,0,0) or m.lathe([(0,0),(.20,.0),(.215,.03),(.205,.035),(.19,.012),(0,.01)],(FINE,'#8c4a2c'),20) or m.pop() for k in range(0)]
    for k in range(3):m.push(K0+.075,1.75,-2.6-k*.5,PI/2,PI/2-.08);m.lathe([(0,.0),(.19,.0),(.205,.03),(.198,.034),(.182,.012),(0,.01)],(FINE,'#8c4a2c'),20);m.pop()
    lamp(m,(K0+K1)/2-.2,2.05,-3.6,.6)
    # inner room
    c=(A0+A1)/2;h=cabinet(m,A0+.72,zb+.36,0,1.0,.46,2,c='#8f5230');quilt(m,A0+.72,FH+h,zb+.33,0,['#7d3b40','#4a6480','#d8c9a0','#5a7a5c']);h=cabinet(m,A1-.58,zb+.36,0,.85,.42,1,h=.72,c='#7a4a2e');m.push(A1-.58,FH+h,zb+.34);jar(m,-.2,0,.24,0,(GLAZE,'#e6e4dc'),lid=False);[m.lathe([(0,0),(.09,.0),(.10,.05),(.095,.09),(0,.10)],(GLAZE,'#7a2c22'),18,.14,0,0)];m.pop();m.solid(A0+.2,zb,A0+1.25,zb+.6,FH,2.5);m.solid(A1-1.02,zb,A1-.1,zb+.6,FH,1.8)
    m.push(A0+.62,FH,-3.95,0);m.box(-.42,.0,-.75,.42,.055,.75,(CLOTH,'#7a3440'),.025,.2);m.box(-.36,.05,-.69,.36,.062,.69,(CLOTH,'#cfc3a4'),.004,.2);m.tube([[-.28,.13,-.60],[.28,.13,-.60]],.085,(CLOTH,'#4a6480'),14);m.pop() # mattress and bolster
    soban(m,c+.35,-3.95,FH,.3);brazier(m,A1-.45,-3.6,FH);lampstand(m,A0+1.25,-5.05);basket(m,A1-.5,-4.3,.17,.10,FH,(CLOTH,'#a84a4a'));m.push(A1-.5,FH+.11,-4.3);[m.tube([[-.05+k*.05,.02,-.04],[-.05+k*.05,.02,.04]],.018,(CLOTH,['#4a6a9a','#c8a040','#e8e0d0'][k]),8) for k in range(3)];m.pop()
    m.push(A0+.062,1.95,-3.9,PI/2);m.sign('hwajo' if 0 else 'ju',.5,.8) if 0 else None;m.pop();screen(m,c-.02,zb+.72,0,['peo0','peo1','peo2','peo3'],w=.36,h=1.25) if 0 else None
    # hall: rice chest, jars, rolled mats, lifted lattice doors
    m.push(M0+.62,FH,zb+.45);cc=(FINE,'#8a5a38');[m.box(sx*.36-.05,0,sz*.24-.05,sx*.36+.05,.82,sz*.24+.05,cc,.008,.4) for sx in(1,-1) for sz in(1,-1)];m.box(-.36,.14,-.24,.36,.76,.24,(FINE,'#9a6840'),.004,.3);m.box(-.45,.82,-.32,.45,.87,.32,cc,.01,.3);[jar(m,-.26+k*.26,0,.24-.03*(k%2),.87,(GLAZE,['#e8e6de','#5a3a24','#d8dcd6'][k]),lid=k==1) for k in range(3)];m.pop();m.solid(M0+.15,zb,M0+1.1,zb+.8,FH,2)
    [m.tube([[M1-.2-k*.1,FH+.02,zb+.25+k*.03],[M1-.17-k*.1,FH+1.45,zb+.16+k*.02]],.06,(MAT,'#e2d2a4'),12,seg=.3) for k in range(3)];m.quad([M0+.35,FH+.003,-4.75],[M0+.35,FH+.003,-3.2],[M1-.35,FH+.003,-3.2],[M1-.35,FH+.003,-4.75],(MAT,'#efe2c0'),seg=.35)
    for k in range(3):q=M0+.12+k*.72;m.push(0,2.52,zw+.06,0,PI/2*.97);leaf(m,q,0,q+.70,1.5 if 0 else .82,0,board=0);m.pop()
    lamp(m,(M0+M1)/2,2.2,-3.6,.62);m.solid(M1-.45,zb,M1,zb+.35,FH,2.3)
    # side room: spinning wheel, chest, bedding
    c=(B0_+B1)/2;h=cabinet(m,c-.2,zb+.36,0,.95,.44,1,h=.6,c='#9a6a42');quilt(m,c-.2,FH+h,zb+.33,0,['#e4dcc6','#6a7f9c','#c8b088']);m.solid(c-.75,zb,c+.35,zb+.6,FH,2);m.push(c+.35,FH,-3.75,.4);t=np.linspace(0,2*PI,25);[m.tube(np.c_[np.cos(t)*.27,.36+np.sin(t)*.27,np.full(25,s*.045)],.008,(FINE,'#a8804c'),6,cap=False) for s in(1,-1)];[m.tube([[math.cos(a)*.27,.36+math.sin(a)*.27,s*.045],[-math.cos(a)*.27,.36-math.sin(a)*.27,s*.045]],.006,(FINE,'#a8804c'),5) for a in(0,PI/4,PI/2,3*PI/4) for s in(1,-1)];m.tube([[0,.36,-.1],[0,.36,.1]],.018,(FINE,'#8a6038'),8);[m.box(-.03,0,s*.09-.015,.03,.40,s*.09+.015,(FINE,'#8a6038'),.004) for s in(1,-1)];m.box(-.04,0,-.14,.62,.035,.14,(FINE,'#8a6038'),.005,.4);m.tube([[.58,.10,-.02],[.58,.10,.18]],[.012,.003],(CLOTH,'#efe8d4'),7);m.box(.55,.03,-.05,.61,.16,-.02,(FINE,'#8a6038'),.003);m.pop();cushion(m,c-.35,-3.75,'#6a7f9c');m.pop() if 0 else None;lampstand(m,c+.75,-5.2)
    # study
    x0,x1=WX0,WX1;zc=3.6;m.push(x0+.62,F2,zc,PI/2);goods.desk(m,0,.35,0,0);m.pop();cushion_y=F2;m.push(x0+.45,F2,zc,PI/2);m.box(-.75,.0,-.33,.75,.05,.33,(CLOTH,'#3f5a4a'),.02,.2);m.tube([[-.35,.14,-.30],[.35,.14,-.30]],.10,(CLOTH,'#8c3a3a'),14);m.pop()
    screen(m,x0+.16,zc,PI/2,['ink0','ink1','ink2','ink3'],y=F2,w=.46,h=1.35);m.solid(x0,zc-1,x0+.25,zc+1,F2,2.2)
    m.push(-4.35,F2,WZ[1]+.30,0);ff=(FINE,'#7a4a2c')
    for sx in(1,-1):
        for sz in(1,-1):m.box(sx*.42-.014,0,sz*.17-.014,sx*.42+.014,1.35,sz*.17+.014,ff,.002,.6)
    for y in(.12,.46,.80,1.12):m.box(-.44,y,-.185,.44,y+.02,.185,ff,.003,.3)
    [book(m,-.28+k*.27,.14+j*.34,0,0,rg.integers(3,9)) for k in range(3) for j in range(3) if (k+j)%4!=3];jar(m,-.2,0,.17,1.14,(GLAZE,'#e6e6e0'),lid=False);m.lathe([(.05,0),(.055,.02),(.055,.14),(.048,.14),(.045,.03),(0,.03)],(FINE,'#c8a060'),14,.2,1.14,0);[m.tube([[.2+math.cos(k)*.03,1.17,math.sin(k)*.03],[.2+math.cos(k)*.05,1.40,math.sin(k)*.05]],.004,(FINE,'#d8c090'),5) for k in range(5)];m.pop();m.solid(-4.8,WZ[1],-3.9,WZ[1]+.55,F2,2.2)
    lampstand(m,x0+.45,4.65,F2);pipe(m,x0+1.2,F2+.005,4.25,.5)
    m.push(-5.45,1.95,WZ[1]+.075);m.tube([[0,.05,0],[0,.05,.09]],.007,(FINE,'#5a3824'),6);m.lathe([(.235,.0),(.10,.012),(.085,.012),(.078,.12),(.0,.125)],(CLOTH,'#15110e'),26,0,-.06,.10) if 1 else None;m.pop() # black horsehair hat on a peg
    # store
    [jar(m,-5.7+k*.75,-1.1,h,G0) for k,h in enumerate((.8,.7,.75))];firewood(m,-5.2,.9,1.6,1.2,0)
def yard(m):
    rg=m.rg
    # jar terrace
    m.push(5.0,0,1.2)
    for a in range(4):L=(1.15,1.45)[a%2];m.push(0,0,0,a*PI/2);x=-L
        # noqa
    [m.pop() for _ in range(4)]
    for r,(hx,hz) in((0,(1.2,1.5)),(PI,(1.2,1.5)),(PI/2,(1.5,1.2)),(-PI/2,(1.5,1.2))):
        m.push(0,0,0,r);q=-hx
        while q<hx-.02:l=min(rg.uniform(.2,.4),hx-q);l=hx-q if hx-q-l<.1 else l;pebble(m,q+l/2,.10,hz-.08,l/2-.004,.13,.10,(STONE,'#d8cdbb'));q+=l
        m.pop()
    m.box(-1.12,-.1,-1.42,1.12,.185,1.42,(EARTH,'#dcd2c2'),0,.3);m.floor(-1.2,-1.5,1.2,1.5,.2)
    for x,z,h in((-.7,-1.05,.86),(-.02,-1.05,.92),(.68,-1.0,.8),(-.72,-.32,.66),(-.12,-.28,.58),(.42,-.3,.62),(.86,-.28,.42),(-.8,.30,.44),(-.36,.36,.38),(.06,.32,.46),(.5,.36,.36),(-.75,.82,.30),(-.38,.85,.26),(.0,.80,.32)):jar(m,x,z,h,.19,(GLAZE,['#4a2c1a','#54331e','#3e2415','#5a3a22'][rg.integers(4)]));m.solid(x-h*.35,z-h*.35,x+h*.35,z+h*.35,0,1)
    m.pop()
    # well with a timber curb
    m.push(4.9,0,4.4);g=(GRAN,'#d8d0c2')
    for a in range(4):m.push(0,0,0,a*PI/2);m.box(-.70+.14*(a%2),-.2,.42,.70-.14*(a%2),.62,.70 if a%2==0 else .70,g,.03,.2);m.pop()
    m.quad([-.45,.05,.45],[.45,.05,.45],[.45,.05,-.45],[-.45,.05,-.45],(GLAZE,'#0c1412'),seg=.5);m.lathe([(.14,0),(.17,.26),(.16,.26),(.13,.03),(0,.03)],(PLANK,'#c8b498'),16,.95,0,.35);m.solid(-.65,-.65,.65,.65,0,.9);m.pop()
    firewood(m,-1.2,-1.0,0,0) if 0 else None;firewood(m,5.95,-1.1,1.3,.95,PI/2);m.solid(5.6,-1.8,6.4,-.4,0,1)
    # drying mat with peppers, basket, broom, quern
    m.push(.9,.012,2.7,.25);m.quad([-.9,0,.6],[.9,0,.6],[.9,.0,-.6],[-.9,0,-.6],(MAT,'#e4d4a4'),seg=.2)
    def pep(q):q.tube([[0,0,0],[.02,.002,0],[.05,.0,.003],[.072,.0,.010]],[.006,.009,.007,.002],(GLAZE,'#ffffff'),6)
    n=420;m.scatter(proto(pep,'pep'),[rotm(rg.random()*6.28) for _ in range(n)],np.c_[rg.uniform(-.72,.72,n),np.full(n,.010),rg.uniform(-.45,.45,n)],.3,cols=[lin('#8a2416')]*n);m.pop()
    m.push(3.1,0,-.2);m.lathe([(0,.0),(.32,.0),(.34,.05),(.33,.17),(.30,.20),(.30,.20),(.23,.20),(.235,.31),(.21,.33),(.05,.32),(.05,.32),(.045,.26),(0,.26)],(GRAN,'#c8c2b6'),28);m.tube([[.2,.26,0],[.2,.52,0]],.015,(BEAM,'#c8b498'),7);m.solid(-.35,-.35,.35,.35,0,.4);m.pop()
    m.push(-2.05,G0,1.0,0,.12,-.1);m.tube([[0,.35,0],[0,1.35,0]],.013,(FINE,'#c8a878'),7);[m.tube([[rg.normal(0,.01),.42,rg.normal(0,.01)],[rg.normal(0,.07),.0,rg.normal(0,.05)]],[.008,.004],(MAT,'#c8aa70'),4) for _ in range(28)];m.pop()
    # clothes line
    a,b=np.array([-1.4,2.05,4.9]),np.array([3.0,2.0,3.6]);t=np.linspace(0,1,13)[:,None];L=a+(b-a)*t-np.array([0,.22,0])*4*t*(1-t);m.tube(L,.006,(MAT,'#c8b080'),5);[m.tube([[p[0],-.1,p[2]],[p[0],2.12,p[2]]],.028,(BEAM,WD),8) for p in(a,b)]
    an=math.atan2(-(b-a)[2],(b-a)[0]);
    for t0,wd,h,c in((.18,.75,1.05,'#efe9da'),(.42,.6,.8,'#e8e0cc'),(.62,.8,1.15,'#8a9cb0')):p=a+(b-a)*t0;yy=p[1]-.22*4*t0*(1-t0);m.push(p[0],0,p[2],an);hang(m,0,wd,yy+.01,yy-h,.0,(CLOTH,c),.045,1.5);m.pop()
    basket(m,-.6,3.4,.26,.2,0,(GLAZE,'#5f7a3a'));basket(m,3.0,5.4,.3,.34,0)
