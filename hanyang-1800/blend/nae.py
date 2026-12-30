# the living quarters of Changdeokgung. build(kind, lod)
from palace import *
import house as Hs,goods as Gd
Hs.FL='#d9ae5e'
WD_='#b08a62';FLM=(FINE,'#a87a4c') # oiled floor boards
def umaru(m,x0,z0,x1,z1,y,cols=None,hole=None): # floor of short boards let into long beams running along z
    m.floor(x0,z0,x1,z1,y) if not hole else None;rg=m.rg
    if m.lod:m.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],(PLANK,'#a98a68'),seg=3);return
    k=cols or max(1,int(round((x1-x0)/1.35)));xs=np.linspace(x0,x1,k+1);b=.09;inh=lambda a,c:hole and hole[0]-.01<a<hole[2]+.01 and hole[1]-.01<c<hole[3]+.01
    pr=proto(lambda q:q.box(-.5,-.03,-.5,.5,0,.5,(PLANK,'#ffffff'),.004,2,ax=0,skip='y-x-x+'),'mboard');O=[];M=[];C=[]
    def put(cx,cz,w,d,dy=0):
        O.append((cx,y+dy,cz));M.append(np.diag([w,1,d]));C.append(lin('#e0b47e')*rg.uniform(.80,1.12)*np.array([1,rg.uniform(.95,1.02),rg.uniform(.88,1.02)]))
    for i in range(k):
        a,c=xs[i]+b,xs[i+1]-b;n=max(1,int(round((z1-z0)/.165)));zz=np.linspace(z0,z1,n+1)
        for j in range(n):
            if not inh((a+c)/2,(zz[j]+zz[j+1])/2):put((a+c)/2,(zz[j]+zz[j+1])/2,c-a-.004,zz[j+1]-zz[j]-.004,rg.normal(-.0015,.0008))
    for i in range(k+1): # beams, in lengths
        n=max(1,int(round((z1-z0)/1.6)));zz=np.linspace(z0,z1,n+1);x=np.clip(xs[i],x0+b/2,x1-b/2)
        for j in range(n):
            if inh(x,(zz[j]+zz[j+1])/2):continue
            m.box(max(x0,xs[i]-b),y-.05,zz[j]+.002,min(x1,xs[i]+b),y,zz[j+1]-.002,(PLANK,'#e0b47e'),.004,.6,ax=2,skip='y-')
    m.scatter(pr,np.array(M),np.array(O),tint=.04,cols=np.array(C))
def lifted(m,X,Y,rg,z=0,kind='band',tr=.60,hooks=True,hz=.93,hy=.75): # four leaves folded in pairs and hung level under the eaves
    x0,x1=X;y0,y1=Y;fill(m,X,Y,'bars',rg,z=z,tr=tr);a,b=x0+.13,x1-.13;yt=y1-tr-.11;h=yt-y0-.105;w=(b-a)/4;ye=yt-.05
    for i in range(2):
        q=a+i*2*w
        for s in range(2):
            m.push(q+.02+s*w,ye+(.07 if s else 0)*0,z+.10,0,PI/2-.03);leaf(m,w-.02,h,kind,.35);m.pop()
        if hooks and not m.lod:
            for x in(q+.25,q+2*w-.25):m.tube([[x,ye+.10,z+h*hz],[x,ye+hy,z+h*hz]],.010,(BRONZE,'#4a423c'),6);m.box(x-.05,ye-.12,z+h*hz-.02,x+.05,ye-.09,z+h*hz+.02,(BRONZE,'#4a423c'),.004)
    m.solid(x0,z-.1,a+.02,z+.1,y0-1,y1);m.solid(b-.02,z-.1,x1,z+.1,y0-1,y1)
def nangan(m,a,b,y,h=.62): # veranda rail with cut panels and curved uprights
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);u=(b-a)/L;m.push(a[0],y,a[1],math.atan2(-u[1],u[0]));R_=(PAINT,REDD);G_=(PAINT,GRN);n=max(1,int(round(L/.85)))
    if m.lod:m.box(0,.02,-.03,L,.42,.03,R_,0,3);m.tube([[0,h,.05],[L,h,.05]],.045,G_,5,seg=2)
    else:
        m.box(0,.0,-.04,L,.10,.04,G_,.006,.8,ax=0);m.box(0,.38,-.04,L,.44,.04,G_,.006,.8,ax=0);m.tube([[0,h,.10],[L,h,.10]],.040,R_,10,seg=.8)
        o=smoothpoly([(-.02,0),(.05,0),(.055,.20),(.085,.36),(.14,.50),(.10,.58),(.06,.52),(.03,.40),(-.02,.28)],1)
        for i in range(n+1):
            x=L*i/n;m.push(np.clip(x,.04,L-.04),0,0,-PI/2);m.poly(o,.06,G_,.006);m.pop()
            if i<n:
                x2=L*(i+1)/n;m.box(x+.05,.10,-.012,x2-.05,.38,.012,R_,.003,.6,ax=0);c=(x+x2)/2;e=smoothpoly([(-.20,-.03),(-.07,-.075),(.07,-.075),(.20,-.03),(.13,.05),(0,.08),(-.13,.05)],1);m.push(c,.25,0);m.poly(e,.032,(CLOTH,'#14100c'),0);m.pop()
    m.solid(0,-.06,L,.14,-.6,h+.35);m.pop()
def sheets(m,x0,x1,z0,z1,y): # oiled paper floor: one lit surface, lapped seams on top
    c=(HANJI,'#dcb468');m.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],c,seg=.45)
    if m.lod:return
    nx=max(1,int(round((x1-x0)/.95)));nz=max(1,int(round((z1-z0)/.75)));e=(HANJI,'#c79c50')
    for i in range(1,nx):x=x0+(x1-x0)*i/nx;m.quad([x-.012,y+.0012,z1],[x+.012,y+.0012,z1],[x+.012,y+.0012,z0],[x-.012,y+.0012,z0],e,seg=.45)
    for j in range(1,nz):z=z0+(z1-z0)*j/nz;m.quad([x0,y+.0012,z+.012],[x1,y+.0012,z+.012],[x1,y+.0012,z-.012],[x0,y+.0012,z-.012],e,seg=.45)
def skin(m,x0,x1,z0,z1,y,h,gaps,ond=True):
    if ond:sheets(m,x0,x1,z0,z1,y+.012);m.floor(x0,z0,x1,z1,y+.012)
    if m.lod:return
    Hs.roomskin(m,x0,x1,z0,z1,y,y+h,gaps);Hs.ceil(m,x0,x1,z0,z1,y+h)
def door_(m,a,c,b,yt,rg,z=0,open_=0,inz=-1,kind='sq',low=.40):fill(m,(a,c),(b,yt),'door',rg,z=z,kind=kind,tr=.55,low=low,open_=open_,inz=inz)
def alongz(m,x):m.push(x,0,0,-PI/2) # local x runs with z, local +z looks to -x
# ---- furniture
def pscreen(m,x,z,y,keys,w=.50,h=1.75,a=0): # tall folding screen on silk borders
    n=len(keys);m.push(x,y,z,a);cx=-(n-1)*w*.478
    for k,ky in enumerate(keys):
        s=1 if k%2 else -1;m.push(cx,0,0,s*.26);m.box(-w/2,.03,-.013,w/2,h,.013,(CLOTH,'#2f4a5c'),.003,.5);[m.box(e*w/2-.012,0,-.016,e*w/2+.012,h+.01,.016,(FINE,'#2a1810'),.002) for e in(1,-1)]
        m.push(0,h*.55,.0145);m.sign(ky,w*.86,h*.80);m.pop();m.pop();cx+=w*.956
    m.solid(-n*w*.48,-.15,n*w*.48,.12,-.2,h);m.pop()
def seat(m,x,z,y,a=0,c='#8c2c2c',c2='#c8a24a',w=1.9,d=.95,arm=True): # long mattress with back cushion and arm bolsters
    m.push(x,y,z,a);m.box(-w/2,.0,-d/2,w/2,.07,d/2,(CLOTH,c),.03,.2);m.box(-w/2+.09,.066,-d/2+.09,w/2-.09,.078,d/2-.09,(CLOTH,c2),.004,.2);m.box(-w/2+.13,.07,-d/2+.13,w/2-.13,.083,d/2-.13,(CLOTH,c),.004,.2)
    m.push(0,.08,-d/2+.12,0,-.22);m.box(-.52,0,-.07,.52,.44,.07,(CLOTH,c),.05,.12);m.box(-.40,.09,.066,.40,.36,.078,(CLOTH,c2),.004,.2);m.pop()
    if arm:
        for s in(1,-1):
            if m.lod:continue
            m.push(s*(w/2-.22),.08,-.02);m.box(-.12,0,-.14,.12,.24,.14,(CLOTH,'#355a48'),.045,.1);m.pop()
    m.pop()
def sdesk(m,x,z,y,a=0,book=True,c='#6a3420'): # writing table with book, brushes, inkstone
    m.push(x,y,z,a);w=(FINE,c);m.box(-.50,.27,-.19,.50,.30,.19,w,.008,.4,ax=0);[m.box(s*.44-.016,0,-.16,s*.44+.016,.27,.16,w,.005,.4,ax=1) for s in(1,-1)];m.box(-.42,.19,-.16,.42,.27,-.14,w,.004,.4);[m.tube([[s*.51,.30,-.19],[s*.51,.325,.19]],.016,w,8) for s in(1,-1)]
    if book and not m.lod:
        for s in(1,-1):m.push(s*.105,.302,.0,0,0,s*-.05);m.box(-.10,0,-.14,.10,.013,.14,(HANJI,'#f3ead2'),.004,.3);[m.box(-.085+k*.024,.0132,-.115,-.081+k*.024+m.rg.uniform(0,.006),.0137,.105,(GLAZE,'#241e18'),0,1) for k in range(8)];m.pop()
        m.box(.32,.30,-.13,.42,.322,.02,(GRAN,'#2c2c30'),.008);m.lathe([(.034,0),(.040,.02),(.040,.13),(.034,.13),(.032,.02),(0,.02)],(GLAZE,'#e6ebea'),14,-.37,.30,-.06);[m.tube([[-.37+math.cos(k)*.014,.33,-.06+math.sin(k)*.014],[-.37+math.cos(k)*.03,.56,-.06+math.sin(k)*.03]],.005,(FINE,'#c8a468'),5) for k in range(4)]
    m.pop()
def bookrack(m,x,z,y,a=0,w=1.5,h=1.75,n=4,d=.40):
    m.push(x,y,z,a);f=(FINE,'#7a4426')
    for sx in(1,-1):[m.box(sx*(w/2-.02)-.02,0,sz*(d/2-.02)-.02,sx*(w/2-.02)+.02,h,sz*(d/2-.02)+.02,f,.003,.8) for sz in(1,-1)]
    for i in range(n+1):yy=.10+(h-.14)*i/n;m.box(-w/2,yy,-d/2,w/2,yy+.025,d/2,f,.004,.5,ax=0)
    if not m.lod:
        for i in range(n):
            q=-w/2+.16;yy=.125+(h-.14)*i/n
            while q<w/2-.12:k=int(m.rg.integers(4,14));Hs.book(m,q,yy,0,0,k) if m.rg.random()<.88 else None;q+=.235
    m.solid(-w/2,-d/2,w/2,d/2,-.2,h);m.pop()
def mats(m,P,y,c='#dcc98e',w=.9,d=.62):
    for x,z in P:m.box(x-w/2,y+.003,z-d/2,x+w/2,y+.017,z+d/2,(MAT,c),.003,.6);[m.box(x+s*w/2-.03,y+.004,z-d/2,x+s*w/2+.03,y+.0185,z+d/2,(CLOTH,'#3a4a68'),.001) for s in(1,-1)]
def mirror(m,x,z,y,a=0): # lacquer mirror box, combs
    m.push(x,y,z,a);w=(FINE,'#5a1f18');m.box(-.15,0,-.19,.15,.20,.19,w,.006,.3);[m.box(-.13,.03+k*.085,.19,.13,.10+k*.085,.194,(FINE,'#7a2c20'),.002) for k in range(2)];m.push(0,.20,-.02,0,-.35);m.box(-.13,0,-.01,.13,.32,.01,w,.004);m.box(-.11,.02,.010,.11,.30,.012,(BRONZE,[5.2,5.0,4.4]),.001);m.pop();m.pop()
def chamber(m,x0,x1,z0,z1,y,who): # things in a heated bedroom
    cx=(x0+x1)/2;w=x1-x0;q={'queen':('#8c2c34','#d8b04a'),'king':('#5a2430','#c8a04a'),'prince':('#2f4f78','#c8a04a')}[who]
    pscreen(m,cx,z0+.42,y,{'queen':['peo0','peo1','peo2','peo3','peo0','peo1'],'king':['ink0','ink1','ink2','ink3','ink0','ink1'],'prince':['mun0','mun1','mun2','mun3','mun0','mun1']}[who],w=.46,h=1.45)
    seat(m,cx,z0+1.15,y,0,*q);sdesk(m,cx,z0+2.05,y,PI,who!='queen')
    h=Hs.cabinet(m,x0+.34,z0+1.9,PI/2,1.05,.48,2,y=y,c='#7a2c1e' if who=='queen' else '#7a4426',metal='#c8a860');m.solid(x0,z0+1.35,x0+.6,z0+2.45,y,2.6)
    Hs.quilt(m,x0+.34,y+h,z0+1.9,PI/2,['#a8343c','#3c5c88','#d8b85a','#4f7a5a'],w=.85)
    Hs.lampstand(m,x1-.45,z0+1.1,y);Gd.brazier(m,x1-.55,z0+2.35,y)
    if who=='queen':mirror(m,x1-.35,z1-1.1,y,-PI/2);Hs.soban(m,cx+.9,z1-1.5,y,.4)
    else:bookrack(m,x1-.24,z1-1.35,y,-PI/2,1.3,1.35,3)
# ---- one-storey halls with heated rooms either side of a boarded hall
def jeon(lod,w,d,nx,nz,b,hc,hall,seed,sign=None,toe=False,ends=False,nr=False,key=1.1,r=.22,wol=None,tb=True,hr=None,ov=1.6,figs=5,skz=None,furn=None,lift=.55,signh=.72,out=1.35,sst=True,back=True,open_front=None,plainw=False):
    m=Mesh(seed,lod);rg=m.rg;X=bay(nx,w,key) if not ends else None
    if ends:s=np.array([.80]+[1.]*(nx-2)+[.80]);s[nx//2]=1.12 if nx%2 else 1;X=np.r_[-w/2,-w/2+np.cumsum(s/s.sum())*w]
    if toe:e=1.75;Z=np.r_[-d/2,np.linspace(-d/2+e,d/2-e,nz-1),d/2]
    else:Z=bay(nz,d)
    px,pz=w/2+out,d/2+out;i0,i1=hall;zf,zb=(Z[-2],Z[1]) if toe else (Z[-1],Z[0]);H=hc-.42;yt=b+H
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    sx=(X[i0]+X[i1])/2
    if wol: # broad terrace in front
        W,D,h=wol;tier(m,sx-W/2,sx+W/2,pz,pz+D,h,0,rg,skip='b');slabs(m,sx-W/2+.42,pz+.02,sx+W/2-.42,pz+D-.42,h,rg,1.);m.push(sx,0,pz);stairs(m,min(W-2,X[i1]-X[i0]),b-h,h,rg,n=max(2,round((b-h)/.17)),cheek=False);m.pop()
        for q in((-W*.30,W*.30,0) if W>10 else (0,)):m.push(sx+q,0,pz+D);stairs(m,2.2,h,0,rg);m.pop()
        for s in(1,-1):m.push(sx+s*W/2,0,pz+D*.55,s*PI/2);stairs(m,1.7,h,0,rg);m.pop()
    else:
        for i in range(i0,i1):m.push((X[i]+X[i+1])/2,0,pz);stairs(m,1.9,b,0,rg);m.pop()
    if sst:
        for s in(1,-1):m.push(s*px,0,d/2-.9,s*PI/2);stairs(m,1.5,b,0,rg);m.pop()
    if back:m.push(sx,0,-pz,PI);stairs(m,2.,b,0,rg);m.pop()
    inh=lambda i:i0<=i<i1
    def st(sd,i):
        if sd=='F':return None if inh(i) else dict(style='win',kind='band',tr=.55) if (i in(0,nx-1)) or (i%2 and not toe) else dict(style='door',kind='band',tr=.55,low=.42)
        if sd=='B':
            k=nx-1-i
            return dict(style='door',kind='band',tr=.55,low=.42,open_=int(k==(i0+i1-1)//2 and tb)) if inh(k) else dict(style='win',kind='band',tr=.55) if k%2 else dict(style='wall')
        k=i if sd=='R' else nz-1-i
        return dict(style='door',kind='band',tr=.55,low=.42) if k==0 and toe else dict(style='win',kind='band',tr=.55) if k==(1 if toe else 0) else dict(style='wall')
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=ik(m,S,yc)
    of=set(range(i0,i1)) if open_front is None else open_front
    for i in range(i0,i1):
        if i in of:lifted(m,(X[i]+r*.8,X[i+1]-r*.8),(b,yt),rg,z=d/2,tr=.55)
        else:fill(m,(X[i]+r*.8,X[i+1]-r*.8),(b,yt),'door',rg,z=d/2,kind='band',tr=.55,low=.42)
    m.floor(-w/2,-d/2,w/2,d/2,b);roof(m,w,d,0,yax,ov=ov,hr=hr or min(d/2+ov-.01,3.4),lift=lift,figs=figs,slope=.66,big=.9,nr=nr)
    if sign:m.push(sx,0,0);board_(m,sign,signh,yc+(.32 if signh<.65 else .10),d/2+(.46 if signh<.65 else .62),.22);m.pop()
    if lod:
        m.quad([-w/2,b,d/2],[w/2,b,d/2],[w/2,b,-d/2],[-w/2,b,-d/2],(PLANK,'#8a6a48'),seg=4);m.quad([-w/2,yc,-d/2],[w/2,yc,-d/2],[w/2,yc,d/2],[-w/2,yc,d/2],(PAINT,'#2a4a3c'),seg=4)
        for x in(X[i0],X[i1]):
            for s in(1,-1):q=[[x,b,s*d/2],[x,b,-s*d/2],[x,yc,-s*d/2],[x,yc,s*d/2]];m.quad(*q,(HANJI,'#d8ccb0'),seg=3)
        return m
    e=.13;xl,xr=(X[1],X[-2]) if ends else (X[0],X[-1])
    # floors
    if toe:umaru(m,-w/2+.12,zf+.02,w/2-.12,d/2-.1,b+.006);umaru(m,-w/2+.12,-d/2+.1,w/2-.12,zb-.02,b+.006)
    umaru(m,X[i0]+.02,zb+(.02 if toe else .1),X[i1]-.02,zf-(.02 if toe else .1),b+.006)
    if ends:umaru(m,-w/2+.1,zb+.02,X[1]-.02,zf-.02,b+.006,1);umaru(m,X[-2]+.02,zb+.02,w/2-.1,zf-.02,b+.006,1)
    # inner columns, beams
    zi=[z for z in Z[1:-1]] if toe else []
    for i,x in enumerate(X):
        for z in Z[1:-1]:
            if i in(0,nx):continue
            on=(z in(zf,zb)) if toe else True
            if inh(i) and i!=i0 and not toe:continue # the boarded hall stays clear of columns
            if not on and i not in(i0,i1) and not(ends and i in(1,nx-1)):continue
            column(m,x,z,b,yc+.1,r*.95,base=False,head=1 if i0<=i<=i1 else None);m.solid(x-r,z-r,x+r,z+r,b-1,b+3)
        if i0<=i<=i1 and 0<i<nx:
            q=[Z[0]]+([Z[1],Z[-2]] if toe else [])+[Z[-1]]
            for a,c in zip(q[:-1],q[1:]):beamz(m,a+.2,c-.2,yc-.30,x,.40,.28,'beam' if c-a>2.5 else 'beam2')
    if toe:
        for z in(zf,zb):
            for i in range(i0,i1):beamx(m,X[i]+r*.8,X[i+1]-r*.8,yc-.42,z,.42,.24)
    coffers(m,X[i0]+.14,zb+.1,X[i1]-.14,zf-.1,yc+.12,.60)
    if toe:coffers(m,-w/2+.1,zf+.1,w/2-.1,d/2-.12,yc+.12,.58);coffers(m,-w/2+.1,-d/2+.12,w/2-.1,zb-.1,yc+.12,.58)
    # heated rooms
    zl=[z for z in Z if zb-.01<=z<=zf+.01];gw=lambda a,c:(a+.33,c-.33)
    for sd,(a,c) in((-1,(xl,X[i0])),(1,(X[i1],xr))):
        if c-a<.5:continue
        ks=[i for i in range(nx) if a-.01<=X[i] and X[i+1]<=c+.01];g={'n':[],'s':[],'w':[],'e':[]}
        for i in ks:
            u=gw(X[i],X[i+1])
            if toe:
                door_(m,X[i]+r*.8,X[i+1]-r*.8,b,yt,rg,z=zf,kind='band');g['s'].append((*u,b,yt));door_(m,X[i]+r*.8,X[i+1]-r*.8,b,yt,rg,z=zb,kind='band');g['n'].append((*u,b,yt))
            else:
                g['s'].append((*u,b,yt))
                if i%2:g['n'].append((*u,b+.95,yt))
        xi=X[i0] if sd<0 else X[i1];xo=a if sd<0 else c
        for j,(p,q) in enumerate(zip(zl[:-1],zl[1:])):
            op=int(j==len(zl)-2);alongz(m,xi);door_(m,p+r*.8,q-r*.8,b,yt,rg,open_=op,inz=1 if sd<0 else -1);m.pop();g['e' if sd<0 else 'w'].append((*gw(p,q),b,yt))
            if ends:alongz(m,xo);door_(m,p+r*.8,q-r*.8,b,yt,rg,kind='band');m.pop();g['w' if sd<0 else 'e'].append((*gw(p,q),b,yt))
            elif len(zl)-2-j==0:g['w' if sd<0 else 'e'].append((*gw(p,q),b+.95,yt))
        skin(m,a+e,c-e,zb+e,zf-e,b,H-.02,g)
    if furn:furn(m,X,Z,b,zf,zb,xl,xr)
    return m
def f_dae(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;pscreen(m,0,zb+.62,y,['peo%d'%(i%4) for i in range(8)],.52,1.85);seat(m,0,zb+1.45,y,0,'#9a2c34','#d8b04a',2.1,1.05)
    for s in(1,-1):candle(m,s*1.75,zb+1.5,y,1.2);candle(m,s*3.9,zb+.8,y,1.2);mats(m,[(s*1.7,zb+3.6),(s*1.7,zb+4.6),(s*1.7,zb+5.6)],y)
    mats(m,[(0,zb+4.2)],y,'#e6d6a4',1.6,1.1);Gd.brazier(m,-1.05,zb+2.4,y);Gd.brazier(m,1.05,zb+2.4,y)
    chamber(m,xl+.13,X[3]-.13,zb+.13,zf-.13,b+.013,'queen');chamber(m,X[6]+.13,xr-.13,zb+.13,zf-.13,b+.013,'king')
def f_jung(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;pscreen(m,0,zb+.62,y,['cha%d'%(i%4) for i in range(8)],.50,1.85);seat(m,0,zb+1.45,y,0,'#2f4f78','#c8a04a',2.0,1.);sdesk(m,0,zb+2.3,y,PI)
    for s in(1,-1):candle(m,s*1.7,zb+1.5,y,1.2);mats(m,[(s*1.9,zb+3.2),(s*1.9,zb+4.1)],y);sdesk(m,s*1.1,zb+3.65,y,s*-PI/2);bookrack(m,s*(X[6]-.45),zb+1.1,y,s*-PI/2,1.4)
    chamber(m,xl+.13,X[3]-.13,zb+.13,zf-.13,b+.013,'prince')
    k=b+.013;x0,x1=X[6]+.13,xr-.13;[bookrack(m,x0+1.+i*1.75,zb+.40,k,0,1.6,1.9,4) for i in range(int((x1-x0-.6)/1.75))];sdesk(m,(x0+x1)/2,zb+2.6,k,PI);seat(m,(x0+x1)/2,zb+1.9,k,0,'#355a48','#c8a04a',1.2,.7,False);Hs.lampstand(m,x0+.5,zb+2.6,k)
def f_seong(m,X,Z,b,zf,zb,xl,xr): # the crown prince's lessons
    y=b+.006;cx=(X[3]+X[6])/2;bookrack(m,X[4],Z[0]+.45,y,0,1.7);bookrack(m,X[5]+.2,Z[0]+.45,y,0,1.7) if 0 else None;pscreen(m,X[6]-.42,0,y,['mun%d'%(i%4) for i in range(6)],.42,1.6,-PI/2);seat(m,X[6]-1.1,0,y,-PI/2,'#2f4f78','#c8a04a',1.5,.8);sdesk(m,X[6]-1.9,0,y,PI/2)
    mats(m,[(X[6]-3.3,-.8),(X[6]-3.3,.8),(X[6]-4.5,-.8),(X[6]-4.5,.8)],y);sdesk(m,X[6]-2.75,-.8,y,-PI/2);sdesk(m,X[6]-2.75,.8,y,-PI/2)
    k=b+.013;bookrack(m,X[0]+1.2,Z[0]+.42,k,0,1.6,1.7);bookrack(m,X[0]+3.0,Z[0]+.42,k,0,1.6,1.7);seat(m,X[0]+.75,.4,k,PI/2,'#355a48','#c8a04a',1.5,.8);sdesk(m,X[0]+1.6,.4,k,-PI/2);Hs.lampstand(m,X[0]+.5,1.7,k)
def f_gwan(m,X,Z,b,zf,zb,xl,xr):
    y=b+.006;cx=(X[2]+X[4])/2;pscreen(m,cx,Z[0]+.5,y,['ink%d'%(i%4) for i in range(6)],.44,1.6);seat(m,cx,Z[0]+1.2,y,0,'#355a48','#c8a04a',1.6,.85);sdesk(m,cx,Z[0]+1.95,y,PI)
    for a,c in((X[0],X[2]),(X[4],X[6])):bookrack(m,(a+c)/2,Z[0]+.42,b+.013,0,1.7,1.7);Hs.lampstand(m,a+.6,Z[0]+1.2,b+.013)
# ---- Huijeongdang: floor raised on stone posts, 5 x 3 bays, nine bays of boards and six heated
def wstep(m,w,h,y0,n): # wooden ladder-stair, z=0 at the top edge
    F=(PLANK,'#a07a54');r=h/n;run=.27
    for i in range(n-1):y=y0+h-(i+1)*r;m.box(-w/2+.05,y-.045,i*run,w/2-.05,y,(i+1)*run+.03,F,.008,.5,ax=0);m.floor(-w/2,i*run-.02,w/2,(i+1)*run,y)
    L=(n-1)*run
    for s in(1,-1):m.beam([s*w/2,y0+h-.02,-.02],[s*w/2,y0+.02,L+.10],.07,.26,(PAINT,REDD),bv=.008);m.beam([s*w/2,y0+h+.75,.02],[s*w/2,y0+.85,L+.02],.05,.06,(PAINT,REDD),bv=.008);[m.box(s*w/2-.03,y0+h-(h-0)*t-.02,L*t-.03,s*w/2+.03,y0+h+.76-(h-.10)*t,L*t+.03,(PAINT,REDD),.006,.8) for t in(.04,.5,.96)];m.solid(s*w/2-.04,0,s*w/2+.04,L+.1,y0-1,y0+h+.8)
def hui(lod):
    m=Mesh(61,lod);rg=m.rg;w,d=17.,10.;X=bay(5,w,1.12);Z=bay(3,d,1.1);t=.38;b=1.90;hc=3.45;r=.23;H=hc-.42;yt=b+H;v=1.25
    tier(m,-w/2-2.6,w/2+2.6,-d/2-1.6,d/2+3.6,t,0,rg);slabs(m,-w/2-2.18,-d/2-1.18,w/2+2.18,d/2+3.18,t,rg,1.)
    for q in(-5.4,0,5.4):m.push(q,0,d/2+3.6);stairs(m,2.,t,0,rg,n=2,cheek=False);m.pop()
    for s in(1,-1):m.push(s*(w/2+2.6),0,2.,s*PI/2);stairs(m,1.8,t,0,rg,n=2,cheek=False);m.pop()
    m.push(0,0,-d/2-1.6,PI);stairs(m,1.8,t,0,rg,n=2,cheek=False);m.pop()
    # stone posts, taller than a child, under the front and sides; stone walls under the heated rooms
    P=[(x,z) for x in X for z in(Z[2],Z[3])]+[(x,Z[3]+v-.15) for x in X]+[(s*(w/2+v-.15),z) for s in(1,-1) for z in Z[1:]]+[(s*(w/2+v-.15),Z[3]+v-.15) for s in(1,-1)]
    for x,z in P:
        k=.20;m.push(x,0,z);m.poly([(-k*1.18,t),(k*1.18,t),(k,b-.42),(-k,b-.42)],2*k,(GRAN,'#e0d8cb'),.02) if not lod else m.box(-k,t,-k,k,b-.4,k,(GRAN,GR),0,2);m.pop();m.solid(x-k,z-k,x+k,z+k,0,b-.4)
    for a,c,z in((X[0],X[5],Z[2]-.12),):
        for x0,x1 in((X[0],X[1]),(X[1],X[2]),(X[3],X[4]),(X[4],X[5]),(X[2],X[3])):
            if lod:m.box(x0,t,z-.2,x1,b-.36,z,(GRAN,GR),0,3)
            else:
                xm=(x0+x1)/2;[st2(m,p,q,t+.38*i,t+.38*(i+1),z,rg,dep=.3) for i in range(3) for p,q in(((x0,xm-.30),(xm+.30,x1)) if i<2 else ((x0,x1),))];m.box(xm-.3,t,z-.6,xm+.3,t+.76,z-.28,(CLOTH,'#0a0806'),0,2)
            m.solid(x0,z-.3,x1,z,0,b-.3)
    for a,L,o in((PI,w,d/2),(PI/2,Z[2]-Z[0],w/2),(-PI/2,Z[2]-Z[0],w/2)):
        m.push(0,0,0 if a==PI else (Z[0]+Z[2])/2,a);[st2(m,-L/2,L/2,t+.38*i,t+.38*(i+1),o,rg,dep=.3) for i in range(3)] if not lod else m.box(-L/2,t,o-.3,L/2,b-.36,o,(GRAN,GR),0,3);m.solid(-L/2,o-.3,L/2,o,0,b-.3);m.pop()
    # floor frame and veranda
    zv=d/2+v;xv=w/2+v;zs=Z[1]
    for z in(Z[2],Z[3],zv-.1):m.box(-xv if z>Z[2] else -w/2,b-.42,z-.13,xv if z>Z[2] else w/2,b-.05,z+.13,(PAINT,REDD),.012,.8,ax=0)
    for x in X:m.box(x-.12,b-.40,Z[2],x+.12,b-.05,zv,(PAINT,REDD),.012,.8,ax=2)
    for s in(1,-1):m.box(s*(xv-.1)-.12,b-.42,zs,s*(xv-.1)+.12,b-.05,zv,(PAINT,REDD),.012,.8,ax=2);[m.box(min(s*w/2,s*xv),b-.40,z-.1,max(s*w/2,s*xv),b-.05,z+.1,(PAINT,REDD),.01,.8,ax=0) for z in(zs+.1,Z[2])]
    m.quad([-xv,b-.052,zs],[xv,b-.052,zs],[xv,b-.052,zv],[-xv,b-.052,zv],(PLANK,'#8a6a4a'),seg=1.5) # underside
    umaru(m,-xv,d/2+.1,xv,zv,b+.006);[umaru(m,*sorted((s*(w/2+.1),s*xv))[:1],zs,sorted((s*(w/2+.1),s*xv))[1],d/2+.1,b+.006,1) for s in(1,-1)]
    m.floor(-w/2-.12,-d/2,w/2+.12,d/2+.12,b)
    n=8;gp=[(X[1]+X[0])/2+.2,0,(X[4]+X[5])/2-.2];cw=.95;xs=[-xv+.05]
    for g in gp:xs+=[g-cw,g+cw]
    xs+=[xv-.05]
    for a,c in zip(xs[::2],xs[1::2]):nangan(m,(a,zv-.1),(c,zv-.1),b)
    for s in(1,-1):nangan(m,*(((s*(xv-.1),zv-.1),(s*(xv-.1),zs)) if s>0 else ((s*(xv-.1),zs),(s*(xv-.1),zv-.1))),b)
    for g in gp:m.push(g,0,zv);wstep(m,1.7,b-t,t,n);m.pop()
    for z in(zs+.0,):[m.solid(*sorted((s*w/2,s*xv))[:1],z-.05,sorted((s*w/2,s*xv))[1],z+.02,b-.5,b+1) for s in(1,-1)]
    # walls
    st=lambda sd,i:(None if i in(1,2,3) else dict(style='door',kind='band',tr=.55,low=.42,open_=1)) if sd=='F' else (dict(style='door',kind='band',tr=.55,low=.42) if i==2 else dict(style='win',kind='band',tr=.55)) if sd=='B' else dict(style='door',kind='band',tr=.55,low=.42) if (i if sd=='R' else 2-i)==0 else dict(style='win',kind='band',tr=.55)
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);yax=ik(m,S,yc)
    for i in(1,2,3):lifted(m,(X[i]+r*.8,X[i+1]-r*.8),(b,yt),rg,z=d/2,tr=.55)
    roof(m,w,d,0,yax,ov=2.05,hr=3.3,lift=.62,figs=5,slope=.66,big=.95);board_(m,'s:熙政堂',.80,yc+.10,d/2+.62,.22)
    if lod:
        m.quad([-w/2,b,d/2],[w/2,b,d/2],[w/2,b,-d/2],[-w/2,b,-d/2],(PLANK,'#8a6a48'),seg=4);m.quad([-w/2,yc,-d/2],[w/2,yc,-d/2],[w/2,yc,d/2],[-w/2,yc,d/2],(PAINT,'#2a4a3c'),seg=4);m.quad([-w/2,b,Z[1]],[w/2,b,Z[1]],[w/2,yc,Z[1]],[-w/2,yc,Z[1]],(HANJI,'#c8bca0'),seg=3);return m
    umaru(m,-w/2+.1,Z[2]+.02,w/2-.1,d/2-.1,b+.006);umaru(m,X[1]+.02,Z[1]+.02,X[4]-.02,Z[2]-.02,b+.006);umaru(m,X[2]+.02,-d/2+.1,X[3]-.02,Z[1]-.02,b+.006,2)
    for x,z in[(X[1],Z[1]),(X[1],Z[2]),(X[4],Z[1]),(X[4],Z[2]),(X[2],Z[1]),(X[3],Z[1])]:column(m,x,z,b,yc+.1,r,base=False,head=1);m.solid(x-r,z-r,x+r,z+r,b-1,b+3)
    for x in X[1:-1]:
        beamz(m,Z[2]+.2 if x in(X[1],X[4]) else Z[1]+.2,Z[3]-.2,yc-.30,x,.42,.30)
        if x in(X[1],X[4]):beamz(m,Z[1]+.2,Z[2]-.2,yc-.30,x,.42,.30)
    coffers(m,-w/2+.12,Z[2]+.1,w/2-.12,d/2-.12,yc+.12,.62);coffers(m,X[1]+.1,Z[1]+.1,X[4]-.1,Z[2]+.1,yc+.12,.62);coffers(m,X[2]+.1,-d/2+.1,X[3]-.1,Z[1]+.1,yc+.12,.62)
    e=.13;gw=lambda a,c:(a+.33,c-.33)
    for s in(-1,1): # L-shaped heated rooms of three bays each side
        a,c,f=(X[0],X[1],X[2]) if s<0 else (X[4],X[5],X[3]);lo,hi=(X[1],X[2]) if s<0 else (X[3],X[4]);xi=X[1] if s<0 else X[4]
        door_(m,a+r*.8,c-r*.8,b,yt,rg,z=Z[2],open_=1,inz=-1);alongz(m,xi);door_(m,Z[1]+r*.8,Z[2]-r*.8,b,yt,rg);m.pop()
        door_(m,lo+r*.8,hi-r*.8,b,yt,rg,z=Z[1]);alongz(m,f);door_(m,Z[0]+r*.8,Z[1]-r*.8,b,yt,rg);m.pop()
        I,O=('e','w') if s<0 else ('w','e')
        skin(m,a+e,c-e,Z[0]+e,Z[2]-e,b,H-.02,{'s':[(*gw(a,c),b,yt)],'n':[(*gw(a,c),b+.95,yt)],I:[(*gw(Z[1],Z[2]),b,yt),(Z[0]+.5,Z[1]-.3,b,yt)],O:[(*gw(Z[0],Z[1]),b+.95,yt),(*gw(Z[1],Z[2]),b+.95,yt)]})
        p,q=(c-e,f-e) if s<0 else (f+e,a+e);skin(m,p,q,Z[0]+e,Z[1]-e,b,H-.02,{'n':[(*gw(lo,hi),b+.95,yt)],'s':[(*gw(lo,hi),b,yt)],I:[(*gw(Z[0],Z[1]),b,yt)],O:[(Z[0]+.5,Z[1]-.3,b,yt)]})
    # the seat stands empty before a screen of painted bookshelves
    y=b+.006;pscreen(m,0,-d/2+.55,y,['cha%d'%(i%4) for i in range(6)],.52,1.95);seat(m,0,-d/2+1.45,y,0,'#9a2c2c','#d8b04a',2.0,1.05);sdesk(m,0,-d/2+2.45,y,PI)
    for s in(1,-1):
        candle(m,s*1.35,-d/2+1.3,y,1.2);mats(m,[(s*2.7,Z[1]+.9),(s*2.7,Z[1]+1.75),(s*2.7,Z[1]+2.6)],y);candle(m,s*4.6,Z[2]+.7,y,1.25);Gd.brazier(m,s*1.3,Z[1]+.7,y)
    m.push(1.75,y,Z[1]+1.4);desk(m);m.pop();m.push(-1.75,y,Z[1]+1.4);desk(m);m.pop()
    k=b+.013;bookrack(m,X[0]+.42,Z[1]+1.3,k,PI/2,1.7);bookrack(m,X[0]+.42,Z[1]-.9,k,PI/2,1.7);sdesk(m,X[0]+2.1,Z[1]-.3,k,-PI/2);seat(m,X[0]+1.35,Z[1]-.3,k,PI/2,'#355a48','#c8a04a',1.5,.8);bookrack(m,X[1]+1.6,Z[0]+.42,k,0,1.8);Hs.lampstand(m,X[1]-.5,Z[0]+.8,k)
    pscreen(m,X[5]-.45,Z[1]-.4,k,['ink%d'%(i%4) for i in range(6)],.44,1.5,-PI/2);seat(m,X[5]-1.15,Z[1]-.4,k,-PI/2,'#5a2430','#c8a04a',1.7,.9);h=Hs.cabinet(m,X[4]-1.6,Z[0]+.42,0,1.05,.48,2,y=k,c='#7a4426');Hs.quilt(m,X[4]-1.6,k+h,Z[0]+.42,0,['#a8343c','#3c5c88','#d8b85a']);Hs.lampstand(m,X[5]-.5,Z[1]+.9,k);Gd.brazier(m,X[4]+.7,Z[1]+.3,k);Hs.soban(m,X[4]+1.1,Z[1]+1.2,k,.3)
    m.solid(X[4]-2.2,Z[0],X[4]-1.,Z[0]+.7,b,b+2);return m
# ---- Gyeonghungak below, Jingwangnu above: two storeys under blue tiles
def jing(lod):
    m=Mesh(62,lod);rg=m.rg;w,d=17.5,10.4;X=bay(5,w,1.12);Z=np.r_[-d/2,-d/2+1.9,0,d/2-1.9,d/2];b=.95;hc=3.15;r=.24;yt=b+hc-.42;y2=b+hc+.42;h2=2.75;o=1.15;px,pz=w/2+1.5,d/2+1.5
    tier(m,-px,px,-pz,pz,b,0,rg);slabs(m,-px+.42,-pz+.42,px-.42,pz-.42,b,rg,.8,holes=((-w/2+.2,-d/2+.2,w/2-.2,d/2-.2),))
    for i in(1,2,3):m.push((X[i]+X[i+1])/2,0,pz);stairs(m,1.9,b,0,rg);m.pop()
    for s in(1,-1):m.push(s*px,0,2.5,s*PI/2);stairs(m,1.6,b,0,rg);m.pop()
    for s in(-1,1):m.box(-w/2,b-.12,s*d/2-.08,w/2,b+.03,s*d/2+.08,(GRAN,GR),0,.8,ax=0);m.box(s*w/2-.08,b-.12,-d/2,s*w/2+.08,b+.03,d/2,(GRAN,GR),0,.8,ax=2)
    st=lambda sd,i:dict(style='door',kind='band',tr=.5,low=.42,open_=int(i==2)) if sd=='F' else dict(style='win',kind='band',tr=.5) if (sd=='B' and i%2) or (sd in'RL' and i in(1,2)) else dict(style='wall')
    S,yc=outer(m,X,Z,w,d,b,hc,r,st,rg);m.floor(-w/2,-d/2,w/2,d/2,b)
    # balcony
    for a,L,q in((0,w/2,d/2),(PI,w/2,d/2),(PI/2,d/2,w/2),(-PI/2,d/2,w/2)):
        m.push(0,0,0,a);m.box(-L-o,y2-.34,q+o-.16,L+o,y2-.04,q+o,(PAINT,GRN),.012,.8,ax=0);m.box(-L-.15,yc,q-.14,L+.15,y2-.05,q+.14,(PAINT,REDD),.012,.8,ax=0);m.quad([-L-o,y2-.05,q],[L+o,y2-.05,q],[L+o,y2-.05,q+o],[-L-o,y2-.05,q+o],(PLANK,'#8a6a4a'),seg=1.6)
        E=X if a in(0,PI) else Z
        for e_ in E:
            e_=e_ if a in(0,-PI/2) else -e_;m.box(e_-.09,y2-.36,q,e_+.09,y2-.05,q+o-.1,(PAINT,GRN),.01,.8,ax=2)
            if not lod:m.push(e_,yc-.18,q,-PI/2);artpoly(m,WING*[.95,.95],.11,'wing',b=0);m.pop()
        m.pop()
    hol=(X[3]+.15,-d/2+.45,X[3]+4.15,-d/2+1.65)
    umaru(m,-w/2-o,d/2+.1,w/2+o,d/2+o,y2);umaru(m,-w/2-o,-d/2-o,w/2+o,-d/2-.1,y2);[umaru(m,*q,-d/2-.1,q2,d/2+.1,y2,1) for q,q2 in(((-w/2-o,),-w/2-.1),((w/2+.1,),w/2+o))]
    for q in((-w/2-.12,hol[3],w/2+.12,d/2+.12),(-w/2-.12,-d/2-.12,hol[0],hol[3]),(hol[2],-d/2-.12,w/2+.12,hol[3]),(hol[0],-d/2-.12,hol[2],hol[1])):m.floor(*q,y2)
    B=[(-w/2-o+.08,d/2+o-.08),(w/2+o-.08,d/2+o-.08),(w/2+o-.08,-d/2-o+.08),(-w/2-o+.08,-d/2-o+.08)]
    for i in range(4):nangan(m,B[i],B[(i+1)%4],y2,.66)
    # upper storey
    rr=.20;y3=y2+h2
    for x,z in cols_(X,Z):column(m,x,z,y2-.05,y3,rr,base=False,head=1)
    headbeams(m,S,y3,rr,.36)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=(E[i]+rr*.8,E[i+1]-rr*.8)
            if (sd==0 and i in(1,2,3)) or (sd==2 and i in(1,2)):lifted(m,q,(y2,y3-.36),rg,z=off,tr=.40)
            else:fill(m,q,(y2,y3-.36),'door',rg,z=off,kind='band',tr=.40,low=.42)
        m.pop()
    yax=ik(m,S,y3);roof(m,w,d,0,yax,ov=1.75,hr=3.3,lift=.64,glaze=True,figs=5,slope=.68,big=1.)
    board_(m,'s:澄光樓',.80,y3+.32,d/2+.46,.22);board_(m,'s:景薰閣',.62,yc-.06,d/2+.32,.10)
    if lod:
        m.quad([-w/2,b,d/2],[w/2,b,d/2],[w/2,b,-d/2],[-w/2,b,-d/2],(PLANK,'#8a6a48'),seg=4);m.quad([-w/2,y3,-d/2],[w/2,y3,-d/2],[w/2,y3,d/2],[-w/2,y3,d/2],(PAINT,'#2a4a3c'),seg=4);m.quad([-w/2,y2-.02,d/2],[w/2,y2-.02,d/2],[w/2,y2-.02,-d/2],[-w/2,y2-.02,-d/2],(PLANK,'#a98a68'),seg=3);return m
    # below: entrance hall with the stair, a heated suite on the west
    umaru(m,X[2]+.02,-d/2+.1,w/2-.1,d/2-.1,b+.006);e=.13;g=lambda a,c:(a+.33,c-.33);H=hc-.42
    for z in Z[1:-1]:
        for x in(X[1],X[2],X[3],X[4]):column(m,x,z,b,y2-.35,r,base=False,head=1 if x>X[1] else None);m.solid(x-r,z-r,x+r,z+r,b-1,b+3)
    for x in X[2:-1]:
        for a,c in zip(Z[:-1],Z[1:]):beamz(m,a+.2,c-.2,yc-.05,x,.40,.28,'beam' if c-a>2.5 else 'beam2')
    for i in(2,3,4):
        for z in Z[1:-1]:beamx(m,X[i]+.2,X[i+1]-.2,yc-.05,z,.38,.26)
    q=.42 # joists and underside of the floor above
    x=X[2]+.25
    while x<w/2-.1:
        for a,c in(((-d/2,hol[1]),(hol[3],d/2)) if hol[0]<x<hol[2] else ((-d/2,d/2),)):m.box(x-.05,y2-.20,a+.1,x+.05,y2-.045,c-.1,(PLANK,'#a07a54'),.004,1.2,ax=2)
        x+=q
    for a,c,e0,e1 in((X[2],hol[0],-d/2,d/2),(hol[2],w/2,-d/2,d/2),(hol[0],hol[2],hol[3],d/2),(hol[0],hol[2],-d/2,hol[1])):m.quad([a,y2-.046,e0],[c,y2-.046,e0],[c,y2-.046,e1],[a,y2-.046,e1],(PLANK,'#a07a54'),seg=1.5)
    zl=list(Z)
    for j,(a,c) in enumerate(zip(zl[:-1],zl[1:])):alongz(m,X[2]);door_(m,a+r*.8,c-r*.8,b,yt,rg,open_=int(j==2),inz=1);m.pop()
    skin(m,X[0]+e,X[2]-e,-d/2+e,d/2-e,b,H-.02,{'s':[(*g(X[i],X[i+1]),b,yt) for i in(0,1)],'n':[(*g(X[1],X[2]),b+.95,yt)],'w':[(*g(Z[i],Z[i+1]),b+.95,yt) for i in(1,2)],'e':[(*g(a,c),b,yt) for a,c in zip(zl[:-1],zl[1:])]})
    chamber(m,X[0]+e,X[2]-e,-d/2+e,d/2-e,b+.013,'king')
    n=17;R_=(y2-b)/n;run=(hol[2]-hol[0]-.15)/(n-1);zc=(hol[1]+hol[3])/2;ws=.94 # stair climbing toward the east
    for i in range(n-1):
        xa=hol[0]+.05+i*run;yy=b+(i+1)*R_;m.box(xa,yy-.045,zc-ws/2,xa+run+.04,yy,zc+ws/2,(PLANK,'#b08a62'),.006,.5,ax=2);m.box(xa+.01,yy-R_,zc-ws/2,xa+.03,yy-.04,zc+ws/2,(PLANK,'#8a6a4a'),0,.6);m.floor(xa,zc-ws/2,xa+run+(.02 if i<n-2 else .16),zc+ws/2,yy)
    for s in(1,-1):
        z=zc+s*(ws/2+.04);m.beam([hol[0]-.05,b+.05,z],[hol[2]-.05,y2-.05,z],.07,.30,(PAINT,REDD),bv=.008);m.beam([hol[0]+.05,b+1.0,z],[hol[2]-.05,y2+.85,z],.05,.06,(PAINT,REDD),bv=.008);m.box(hol[0]+.02,b,z-.03,hol[0]+.10,b+1.02,z+.03,(PAINT,REDD),.006,.8)
        for i in range(n-1):yy=b+(i+1)*R_;xa=hol[0]+.05+i*run;m.solid(xa,z-.04,xa+run,z+.04,yy-.5,yy+1.0)
    nangan(m,(hol[2]-1.0,hol[3]+.05),(hol[0]-.05,hol[3]+.05),y2,.7);nangan(m,(hol[0]-.05,hol[3]+.05),(hol[0]-.05,-d/2+.2),y2,.7) # guard round the opening
    # above
    umaru(m,-w/2+.1,-d/2+.1,w/2-.1,d/2-.1,y2+.003,hole=hol)
    for x in X[1:-1]:
        beamz(m,-d/2+.2,d/2-.2,y3-.10,x,.46,.32)
    coffers(m,-w/2+.12,-d/2+.12,w/2-.12,d/2-.12,y3+.42,.66)
    y=y2+.004;pscreen(m,-1.2,-d/2+.7,y,['ink%d'%(i%4) for i in range(8)],.48,1.7);seat(m,-1.2,-d/2+1.55,y,0,'#355a48','#c8a04a',1.9,1.);sdesk(m,-1.2,-d/2+2.5,y,PI);mats(m,[(-3.1,-1.2),(.7,-1.2),(-3.1,.2),(.7,.2)],y);Hs.soban(m,-1.2,0.2,y,.2)
    for x,z in((-3.6,-3.6),(1.2,-3.6),(-6,2.5),(4.8,2.5)):candle(m,x,z,y,1.2)
    m.push(5.2,y,.6,.5);w_=(FINE,'#5a2a1c');m.box(-.75,.10,-.14,.75,.16,.14,w_,.02,.3);[m.box(s*.6-.03,0,-.10,s*.6+.03,.10,.10,w_,.004) for s in(1,-1)];[m.tube([[-.72,.175,-.08+k*.032],[.70,.175,-.08+k*.032]],.0022,(HANJI,'#f0e4c0'),4) for k in range(6)];m.pop();return m # six-stringed zither
# ---- Seongjeonggak with its corner pavilion
def seong(lod):
    m=jeon(lod,15.6,5.8,6,2,.95,3.05,(3,6),63,sign='s:誠正閣',hr=2.6,ov=1.45,figs=3,sst=False,furn=f_seong,key=1.,out=1.15,signh=.6);rg=m.rg
    w,d=4.7,7.4;cx,cz=7.8+.35+w/2+1.45,1.0;b=2.15;hc=2.9;r=.20;X=bay(1,w) if 0 else np.array([-w/2,0,w/2]);Z=np.linspace(-d/2,d/2,4);m.push(cx,0,cz)
    tier(m,-w/2-.8,w/2+.8,-d/2-.8,d/2+.8,.30,0,rg)
    if not lod:slabs(m,-w/2-.4,-d/2-.4,w/2+.4,d/2+.4,.30,rg,.7)
    # lower storey walled, as the painting of the eastern palaces shows it
    for x,z in cols_(X,Z):m.box(x-.19,.30,z-.19,x+.19,b-.38,z+.19,(GRAN,'#e0d8cb'),.02,.6)
    for a,E,off in sides(X,Z,w,d):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            p,q=E[i]+.19,E[i+1]-.19
            if lod:m.box(p,.3,off-.1,q,b-.38,off+.08,(LIME,'#b8a090'),0,3)
            else:hwabang(m,p,q,.30,b-.40,off,rg)
        m.box(E[0]-.16,b-.38,off-.15,E[-1]+.16,b-.04,off+.15,(PAINT,REDD),.012,.8,ax=0);m.box(E[0]-.75,b-.20,off+.55,E[-1]+.75,b-.03,off+.72,(PAINT,GRN),.01,.8,ax=0);m.quad([E[0]-.72,b-.04,off],[E[-1]+.72,b-.04,off],[E[-1]+.72,b-.04,off+.7],[E[0]-.72,b-.04,off+.7],(PLANK,'#8a6a4a'),seg=1.6);m.solid(E[0],off-.15,E[-1],off+.1,-1,b-.1);m.pop()
    v=.72;umaru(m,-w/2-v,-d/2-v,w/2+v,d/2+v,b);C=[(-w/2-v+.07,d/2+v-.07),(w/2+v-.07,d/2+v-.07),(w/2+v-.07,-d/2-v+.07),(-w/2-v+.07,-d/2-v+.07)]
    nangan(m,C[0],C[1],b);nangan(m,C[1],C[2],b);nangan(m,C[2],(.75,C[2][1]),b);nangan(m,(-.75,C[2][1]),C[3],b);nangan(m,C[3],C[0],b)
    S=sides(X,Z,w,d);yc=b+hc
    for x,z in cols_(X,Z):column(m,x,z,b,yc,r,base=False,head=1)
    headbeams(m,S,yc,r,.38)
    for sd,(a,E,off) in enumerate(S):
        m.push(0,0,0,a)
        for i in range(len(E)-1):
            q=(E[i]+r*.8,E[i+1]-r*.8)
            if sd==1 and i==0:fill(m,q,(b,yc-.38),'door',rg,z=off,kind='band',tr=.45,low=.42)
            else:lifted(m,q,(b,yc-.38),rg,z=off,tr=.45)
        m.pop()
    yax=ik(m,S,yc);m.push(0,0,0,PI/2);roof(m,d,w,0,yax,ov=1.5,hr=2.3,lift=.55,figs=3,slope=.68,big=.85);m.pop();board_(m,'s:報春亭',.52,yc+.30,d/2+.44,.22);m.push(0,0,0,PI/2);board_(m,'s:喜雨樓',.52,yc+.30,w/2+.44,.22);m.pop()
    m.push(0,0,-d/2-v,PI);stairs(m,1.4,b,0,rg,run=.29,n=11);m.pop()
    if not lod:coffers(m,-w/2+.12,-d/2+.12,w/2-.12,d/2-.12,yc+.36,.62);seat(m,0,-.6,b+.004,0,'#355a48','#c8a04a',1.6,.85);sdesk(m,0,.25,b+.004,PI);mats(m,[(-1.2,1.5),(1.2,1.5)],b+.002);candle(m,-1.7,-1.6,b)
    m.pop();return m
# ---- small things of the courts
def yeon(lod): # lotus pond behind a stone kerb
    m=Mesh(64,lod);rg=m.rg;W,D=11.5,6.5;k=.42
    for a,L,o in((0,W/2+k,D/2+k),(PI,W/2+k,D/2+k),(PI/2,D/2,W/2+k),(-PI/2,D/2,W/2+k)):
        m.push(0,0,0,a)
        if lod:m.box(-L,-.5,o-k,L,.44,o,(GRAN,GR),0,3)
        else:st2(m,-L,L,.20,.44,o,rg,big=True,dep=k);st2(m,-L,L,-.5,.20,o-.02,rg,dep=.2);m.box(-L,-.2,o-k-.02,L,.215,o-k+.1,(GRAN,'#b8b0a4'),.01,.8,ax=0)
        m.solid(-L,o-k,L,o,-1,.46);m.pop()
    m.quad([-W/2,.14,D/2],[W/2,.14,D/2],[W/2,.14,-D/2],[-W/2,.14,-D/2],(GLAZE,'#1a2a24'),seg=.8)
    if lod:return m
    def pad_(q):
        a=np.linspace(.12,2*PI-.12,19);P=[[0,0,0]]+[[math.cos(t)*.5,.05+.02*math.sin(5*t),math.sin(t)*.5] for t in a]+[[math.cos(t)*.25,.012,math.sin(t)*.25] for t in a];n=19;T_=[[0,n+1+i+1,n+1+i] for i in range(n-1)]+[z for i in range(n-1) for z in([n+1+i,n+2+i,1+i],[n+2+i,2+i,1+i])];q.add(P,np.tile([0,1.,0],(len(P),1)),np.array(P)[:,[0,2]],T_,(CLOTH,'#4f7f45'))
    def flo(q):
        for r,h,c in((8,.20,'#e88fa8'),(6,.22,'#f0b4c4')):
            for i in range(r):t=i*2*PI/r+(.3 if r==6 else 0);s=.13 if r==8 else .09;p=np.array([[0,0,0],[math.cos(t-.35)*s,.08,math.sin(t-.35)*s],[math.cos(t)*s*1.5,h,math.sin(t)*s*1.5],[math.cos(t+.35)*s,.08,math.sin(t+.35)*s]]);nn=np.tile([math.cos(t)*.5,.8,math.sin(t)*.5],(4,1));q.add(np.r_[p,p],np.r_[nn,-nn],np.r_[p[:,:2],p[:,:2]],[[0,1,2],[0,2,3],[4,6,5],[4,7,6]],(CLOTH,c))
        q.lathe([(0,.10),(.035,.10),(.03,.04),(0,.0)],(CLOTH,'#d8c050'),8);q.tube([[0,.02,0],[0,-.55,0]],.008,(CLOTH,'#5a8048'),5)
    O=[];M=[];F=[]
    for i in range(95):
        x,z=rg.uniform(-W/2+.4,W/2-.4),rg.uniform(-D/2+.4,D/2-.4)
        if abs(x)<1.6 and rg.random()<.8:continue
        up=rg.random()<.45;y=.16 if not up else rg.uniform(.35,.75);s=rg.uniform(.45,.95);O.append((x,y,z));M.append(rotm(rg.uniform(0,6.3),rg.normal(0,.18 if up else .01),0)*s)
        if up:m.tube([[x,.1,z],[x+rg.normal(0,.03),y,z]],.008,(CLOTH,'#5a8048'),4)
        if up and rg.random()<.4:F.append((x+.3,y+.25,z+.1))
    m.scatter(proto(pad_,'lotuspad'),np.array(M),np.array(O),tint=.25);m.scatter(proto(flo,'lotus'),np.array([np.eye(3)*rg.uniform(.9,1.3) for _ in F]),np.array(F),tint=.12);return m
def chim(m,x,z,y,rg,key=None): # brick chimney with a tiled cap and clay hoods
    m.push(x,y,z);w,h=.62,2.45
    for a in range(4):
        m.push(0,0,0,a*PI/2)
        if m.lod:m.box(-w,-.6,0,w,h,w,(LIME,'#b0846c'),0,3)
        else:
            st2(m,-w-.04,w+.04,-.5,.34,w+.04,rg,dep=.3);m.box(-w+.0,.34,0,w,h,w-.012,(LIME,'#e6dccb'),0,1.2,skip='z-y-');br=proto(lambda q:q.box(-.5,-.5,0,.5,.5,.022,(FINE,'#ffffff'),.004,2,skip='z-'),'brick');O=[];T_=[];C=[]
            for r in range(25):
                yy=.34+(r+.5)*.082;B=2*w/5;E=[-w+i*B for i in range(6)] if r%2 else [-w]+[-w+(i+.5)*B for i in range(5)]+[w]
                for p_,q_ in zip(E[:-1],E[1:]):
                    if .90<yy<1.90:
                        if p_>-.42 and q_<.42:continue
                        p_,q_=(p_,min(q_,-.43)) if p_<0 else (max(p_,.43),q_)
                        if q_-p_<.05:continue
                    O.append(((p_+q_)/2,yy,w-.012));T_.append(np.diag([q_-p_-.022,.060,1]));C.append(np.array([.92,.58,.45])*rg.uniform(.75,1.1))
            m.scatter(br,np.array(T_),np.array(O),tint=.02,cols=np.array(C))
            for e in((-.42,.90,.42,.95),(-.42,1.85,.42,1.90),(-.42,.95,-.37,1.85),(.37,.95,.42,1.85)):m.box(e[0],e[1],w-.03,e[2],e[3],w+.02,(FINE,[.85,.52,.40]),.004)
            f=(FINE,[.80,.42,.34]);t=.017 # fret of thin bricks set in lime
            for q in(.30,.19,.08):
                m.box(-q,1.4-q*1.25-t,w-.02,q,1.4-q*1.25+t,w+.012,f,.003);m.box(-q,1.4+q*1.25-t,w-.02,q,1.4+q*1.25+t,w+.012,f,.003);[m.box(e*q-t,1.4-q*1.25+t,w-.02,e*q+t,1.4+q*1.25-t,w+.012,f,.003) for e in(1,-1)]
            [m.box(e*.245-.036,1.4-t,w-.02,e*.245+.036,1.4+t,w+.012,f,.003) for e in(1,-1)];[m.box(-t,1.4+e*.306-.05,w-.02,t,1.4+e*.306+.05,w+.012,f,.003) for e in(1,-1)]
        m.pop()
    m.box(-w+.016,.3,-w+.016,w-.016,h+.05,w-.016,(LIME,'#c8bca8'),0,1) if not m.lod else None
    gable(m,2*w,2*w,h-.48,.22,.18,slope=.62,plain=True,p=.28)
    for s in(-.32,0,.32):m.lathe([(0,.42),(.05,.40),(.13,.30),(.14,.26),(.10,.26),(.10,.0)],(CLAY,'#8a8078'),12,s,h+.42,0)
    m.solid(-w,-w,w,w,-1,h);m.pop()
def bedk(lod):m=bed(lod,14.);chim(m,-3.6,-2.95,1.36,m.rg);chim(m,3.6,-2.95,1.36,m.rg);return m
def gauge(m,x,z,y=0): # rain gauge: iron cylinder on a dressed block
    m.push(x,y,z);m.box(-.55,-.2,-.55,.55,.16,.55,(GRAN,GR),.02,.5);m.box(-.23,.16,-.23,.23,.62,.23,(GRAN,'#ded5c8'),.015,.4);m.lathe([(.075,.62),(.08,.62),(.08,.70),(.086,.71),(.086,.74),(.08,.75),(.08,.90),(.086,.91),(.086,.935),(.076,.935),(.070,.90),(.068,.66),(0,.66)],(BRONZE,'#4c4a48'),24);m.solid(-.25,-.25,.25,.25,-.2,1.);m.pop()
def gi(lod): # instruments before the crown prince's hall
    m=Mesh(65,0);gauge(m,-3.4,0);m.push(0,0,0);m.box(-.6,-.2,-.6,.6,.16,.6,(GRAN,GR),.02,.5);m.lathe([(.30,.16),(.31,.22),(.22,.30),(.18,.44),(.20,.60),(.32,.70),(.34,.76),(0,.76)],(GRAN,'#ded5c8'),20)
    m.lathe([(.0,.80),(.10,.80),(.22,.86),(.27,.97),(.275,1.0),(.255,1.0),(.245,.96),(.19,.87),(.08,.825),(0,.82)],(BRONZE,'#8a6a40'),28);[m.tube([[math.cos(a)*.18,.86,math.sin(a)*.18],[math.cos(a)*.22,.76,math.sin(a)*.22]],.018,(BRONZE,'#8a6a40'),8) for a in np.arange(4)*PI/2+PI/4];m.tube([[0,.83,-.19],[0,.96,0]],[.012,.001],(BRONZE,'#8a6a40'),6);m.solid(-.3,-.3,.3,.3,-.2,1.);m.pop()
    m.push(3.4,0,0);m.box(-.5,-.2,-.5,.5,.14,.5,(GRAN,GR),.02,.5);o=[(-.20,.14),(.20,.14),(.17,1.05),(-.17,1.05)];m.poly(o,.36,(GRAN,'#ded5c8'),.02);m.tube([[0,1.0,0],[0,5.6,0]],[.045,.025],(PAINT,'#7a2a1c'),10,seg=1.);m.tube([[0,5.45,0],[.5,5.45,.1]],.012,(PAINT,'#7a2a1c'),6)
    t=np.linspace(0,1,14);G=np.stack([np.stack([.08+q*.32+.18*t*t,5.43-t*1.7,.02+.10*np.sin(t*7+q)+.25*t],1) for q in(0,1)]);[m.grid(G,np.stack([np.tile(np.array([0,.32])[:,None],(1,14)),np.tile(t[None]*1.7,(2,1))],-1)/.45,(CLOTH,'#b83a30'),flip=f) for f in(0,1)];m.solid(-.22,-.22,.22,.22,-.2,1.2);m.pop();return m
def jang(lod): # sauce jars on their terrace
    m=Mesh(66,lod);rg=m.rg;tier(m,-3.6,3.6,-2.2,2.2,.55,0,rg);slabs(m,-3.2,-1.8,3.2,1.8,.55,rg,.6)
    for j,(h,n) in enumerate(((1.15,6),(.88,8),(.62,10))):
        for i in range(n):x=-3.0+6.0*(i+.5)/n+rg.normal(0,.03);z=-1.35+j*1.25+rg.normal(0,.03);jar_(m,x,z,h*rg.uniform(.92,1.06),.55)
    m.solid(-3.3,-1.9,3.3,-.8,0,1.8);m.solid(-3.2,-.55,3.2,.35,0,1.5);m.solid(-3.2,.85,3.2,1.45,0,1.2);m.push(0,0,2.2);stairs(m,1.6,.55,0,rg);m.pop();return m
def jar_(m,x,z,h,y):
    if m.lod:m.lathe([(0,h),(h*.3,h),(h*.4,h*.55),(h*.26,0)],(GLAZE,'#4a2c1a'),8,x,y,z)
    else:
        def f(q):Gd.jar(q,0,0,1.,0)
        m.scatter(proto(f,'jangjar'),np.array([rotm(m.rg.uniform(0,6))*h]),np.array([[x,y,z]]),tint=.2)
def wall(lod,L):m=Mesh(67+int(L),lod);gwall(m,L,2.35,0,m.rg);return m
def pgate(lod): # one-bay gate in a garden wall
    m=Mesh(70,lod);rg=m.rg;w=2.5;b=.18;hc=2.75;r=.15;m.box(-w/2-.5,-.5,-.9,w/2+.5,b,.9,(GRAN,GR),.02,.8,ax=0);m.floor(-w/2-.5,-.9,w/2+.5,.9,b);yc=b+hc;X=np.array([-w/2,w/2])
    for x in X:column(m,x,0,b,yc,r,head=1);m.solid(x-r,-r,x+r,r,-1,yc)
    artbox(m,-w/2+.12,yc-.30,-.10,w/2-.12,yc,.10,'beam2');fill(m,(-w/2+.12,w/2-.12),(b,yc-.30),'plank',rg,open_=1)
    for x in X:
        beamz(m,-.75,.75,yc-.02,x,.26,.18,'beam2');[m.box(x-.05,yc-.55,s*.42-.05,x+.05,yc,s*.42+.05,(PAINT,GRN),.006,.6) if 0 else m.beam([x,yc-.75,s*.12],[x,yc-.02,s*.68],.09,.10,(PAINT,GRN),bv=.006) for s in(1,-1)]
    for s in(1,-1):m.tube([[-w/2-.45,yc+.35,s*.70],[w/2+.45,yc+.35,s*.70]],.09,(PAINT,GRN),10,seg=1.)
    gable(m,w,1.4,yc+.35,.62,.5);return m
R4=['door','win','door','win']
def hg(l,ends=(0,0),open_=None,sign=None,seed=71,styles=None,L=12.,nb=4,kitch=()):
    m=cor(l,L,nb,4.8,2.95,.46,ends=ends,open_=open_,seed=seed,styles=styles or R4,zmf=1.30,wood=True,kitch=kitch)
    if sign:m.push(0,0,0,PI);board_(m,sign,.56,3.41+.30,2.4+.42,.20);m.pop() # the name faces the visitor outside
    return m
# earth of the courts with flagged ways, in the frame of the main hall; heights come from the ground
def yard(seed,rects,ways,keep=lambda x,z:True,lanes=((-1.0,1.0,.05),),axis=2,back=.05,front=.018):
    m=Mesh(seed,0);b=nb_()
    for w in ways:way(m,*w[:4],w[4] if len(w)>4 else axis,b,m.rg,lanes)
    P={};V=[];T_=[]
    def v(i,j):
        if (i,j) not in P:P[i,j]=len(V);V.append((i*1.,j*1.))
        return P[i,j]
    x0,x1=min(r[0] for r in rects),max(r[2] for r in rects);z0,z1=min(r[1] for r in rects),max(r[3] for r in rects)
    for i in range(math.floor(x0),math.ceil(x1)):
        for j in range(math.floor(z0),math.ceil(z1)):
            if any(r[0]<=i+.5<=r[2] and r[1]<=j+.5<=r[3] for r in rects) and keep(i+.5,j+.5):a,c,d,e=v(i,j),v(i+1,j),v(i+1,j+1),v(i,j+1);T_+=[[a,e,c],[c,e,d]]
    V=np.array(V);m.add(np.c_[V[:,0],np.where(V[:,1]<-7,back,front),V[:,1]],np.tile([0,1.,0],(len(V),1)),V/2.2,T_,(EARTH2,'#a09a8c'));flush(m,b) if ways else None;return m
def hk(x,z): # the front court ends under the slanting gallery of the queen's residence
    X,Z=x+107.3,z-16.6;q=-(X-128.6)*.342+(Z+66.8)*.94;return q>29.5 and (X-84.2)*.457+(Z+42)*.889>-.5
Y_=dict(yh=lambda l:yard(80,[(-23.6,-32,23.5,28.6)],[(-1.1,9.5,1.1,27.6)],hk),yd=lambda l:yard(81,[(-21,-9,21,26),(-23,-14.5,29,-7),(-38.5,-38.5,-13,-8)],[(-1.1,15.4,1.1,25.4)]),yp=lambda l:yard(82,[(-13,-10,14.7,15)],[(-2.7,11.4,-.6,14.6)]),ys=lambda l:yard(83,[(-11.5,-30,16.2,12.5)],[(-1.3,6.6,.8,12.1)]),yj=lambda l:yard(84,[(-16.4,-10,16.4,25)],[(-1.1,13.4,1.1,23.4)]))
KIND=dict(hui=hui,jing=jing,seong=seong,yeon=yeon,bedk=bedk,gi=gi,jang=jang,pgate=pgate,
 dae=lambda l:jeon(l,30.,11.,9,4,1.25,3.5,(3,6),60,sign='s:大造殿',toe=True,ends=True,nr=True,wol=(13.6,7.2,1.0),hr=3.5,ov=1.9,furn=f_dae,lift=.62,signh=.85),
 jip=lambda l:jeon(l,19.,8.6,7,4,1.05,3.2,(2,5),68,sign='s:集祥殿',toe=True,nr=True,wol=(9.,4.6,.62),hr=3.0,ov=1.7,open_front={3}),
 jung=lambda l:jeon(l,22.5,9.8,9,4,1.35,3.4,(3,6),69,sign='s:重熙堂',toe=True,wol=(12.,5.6,1.0),hr=3.3,ov=1.8,furn=f_jung,signh=.85),
 gwan=lambda l:jeon(l,14.6,6.2,6,3,1.10,3.05,(2,4),72,sign='s:觀物軒',hr=2.7,ov=1.5,furn=f_gwan,figs=3,key=1.,signh=.6),
 hg=lambda l:hg(l),hgk=lambda l:hg(l,seed=73,styles=['door','plank','win','door'],kitch=(1,)),hge=lambda l:hg(l,(0,1),seed=74),hgf=lambda l:hg(l,(1,0),seed=75),hgs=lambda l:hg(l,open_=1,sign='s:宣平門',seed=76,L=9.,nb=3),hgo=lambda l:hg(l,open_=1,seed=77,L=9.,nb=3),hg3e=lambda l:hg(l,(0,1),L=9.,nb=3,seed=78),hg3f=lambda l:hg(l,(1,0),L=9.,nb=3,seed=79),
 w10=lambda l:wall(l,10.),w5=lambda l:wall(l,5.),**Y_)
def build(kind='hui',lod=0):
    m=KIND[kind](lod)
    if kind in('gi','yeon') or kind in Y_:return m
    for i in range(len(m.c)):m.u[i],m.c[i]=lac(np.asarray(m.u[i]),np.asarray(m.c[i]))
    for i,(pn,ar,M,o,cc) in enumerate(m.inst):p,n,u,c,t=ar;u,c=lac(u,c);m.inst[i]=(pn+'_p',(p,n,u,c,t),M,o,cc)
    return m
