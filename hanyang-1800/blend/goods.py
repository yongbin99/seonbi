import os as _o;ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)));WORK=_o.environ.get('HANYANG_WORK',ROOT+'/work');_o.makedirs(WORK+'/b',exist_ok=True)
from lib import *;import shop;from shop import hang;import json
B0,H=.24,2.8;AR=json.load(open(ROOT+'/blend/art.json'));F=B0+.40
def bolt(q): # folded bolt of cloth: 34 cm wide, 21 deep, 6 high; layers show at both ends
    n=8;a=np.linspace(-PI/2,PI/2,n//2+1);r=.03;pr=np.r_[np.c_[.075+np.cos(a)*r,np.sin(a)*r],np.c_[-.075-np.cos(a)*r,-np.sin(a)*r]];pr=np.r_[pr,pr[:1]];th=np.linspace(0,1,len(pr))
    G=np.stack([np.c_[np.full(len(pr),x),pr[:,1]+.03+(.0015 if abs(x)<.1 else 0),pr[:,0]] for x in(-.17,-.165,0,.165,.17)],1);G[:,[0,4],1:]=(G[:,[0,4],1:]-[.03,0])*.95+[.03,0];U=np.stack([np.tile(th[:,None]*.46,(1,5)),np.tile(np.array([0,.01,.17,.33,.34])[None],(len(pr),1))],-1)/.45;q.grid(G,U,(CLOTH,'#ffffff'),cu=True)
    for sg in(1,-1):
        for k in range(5):
            y=.004+k*.0108;z=.095-(.012 if k in(0,4) else .0);q.box(sg*.168,y,-z,sg*.173+sg*.002*(k%2),y+.0085,z,(CLOTH,'#d8d8d8'),0,1,ax=2)
def band(q):q.box(-.022,-.001,-.107,.022,.0625,.107,(HANJI,'#ffffff'),0,1)
def silk(name):
    def f(q):
        u0,v0,u1,v1=AR[name];a=np.linspace(-PI/2,PI/2,5);r=.0305;pr=np.r_[np.c_[.075+np.cos(a)*r,np.sin(a)*r],np.c_[-.075-np.cos(a)*r,-np.sin(a)*r]];pr=np.r_[pr,pr[:1]];th=np.abs(np.linspace(-1,1,len(pr)));G=np.stack([np.c_[np.full(len(pr),x),pr[:,1]+.0308,pr[:,0]] for x in(-.168,0,.168)],1);U=np.stack([np.tile(np.array([u0,(u0+u1)/2,u1])[None],(len(pr),1)),np.tile((v0+(v1-v0)*th)[:,None],(1,3))],-1);q.grid(G,U,(HART,'#ffffff'),cu=True);[q.box(s*.166,.004+k*.0108,-.092,s*.172,.0125+k*.0108,.092,(CLOTH,'#d8d8d8'),0,1,ax=2) for s in(1,-1) for k in range(5)]
    f.__name__=name;return f
def roll(q):q.tube([[-.19,0,0],[.19,0,0]],.038,(CLOTH,'#ffffff'),12,cap=False);[q.lathe([(.038,0),(.03,.003),(.03,.0),(.02,.003),(.02,0),(.008,.003),(.0,.003)][::-1],(CLOTH,'#d0d0d0'),12) if 0 else (q.push(s*.19,0,0,0,0,-s*PI/2),q.lathe([(.0,.0),(.012,.002),(.022,-.002),(.030,.002),(.038,0)],(CLOTH,'#d8d8d8'),12),q.pop()) for s in(1,-1)]
def paperst(q): # a quire stack
    for k in range(7):y=k*.012;j=.004*math.sin(k*2.3);q.box(-.26+j,y,-.18-j,.26+j,y+.0112,.18-j,(HANJI,'#ffffff'),.002,1,ax=0)
def prollf(q):q.tube([[0,0,-.3],[0,0,.3]],.032,(HANJI,'#ffffff'),12)
def fish(q): # dried pollack / croaker, 38 cm, nose at +y (hung by the head)
    L=np.array([(-.19,.010),(-.13,.014),(-.05,.030),(.04,.040),(.10,.041),(.15,.032),(.18,.018),(.192,.004)]);th=np.linspace(0,2*PI,9);G=np.stack([np.c_[r*np.cos(th),np.full(9,y),r*.55*np.sin(th)] for y,r in L],1);U=np.stack([np.tile(th[:,None]*.02,(1,8)),np.tile(L[None,:,0],(9,1))],-1);q.grid(G,U,(GLAZE,'#ffffff'),cu=True)
    q.poly([(-.008,-.18),(-.045,-.245),(-.012,-.225),(.0,-.222),(.012,-.225),(.045,-.245),(.008,-.18)],.004,(GLAZE,'#b8b0a0'),0);q.poly([(.036,.05),(.062,.02),(.028,-.06),(.03,0)],.004,(GLAZE,'#b8b0a0'),0);q.poly([(-.036,.03),(-.03,-.04),(-.052,-.03)],.004,(GLAZE,'#b8b0a0'),0)
    for s in(1,-1):q.push(.018,.15,s*.0135);q.lathe([(0,.0),(.005,.0),(.006,-.002)],(GLAZE,'#181410'),6);q.pop()
def coins(q): # string of 100 cash
    q.tube([[-.13,.0125,0],[.13,.0125,0]],.0122,(BRONZE,'#ffffff'),8);[q.lathe([(0,0),(.0122,0)],(BRONZE,'#fff'),6) for _ in()]
    for k in range(14):q.push(-.125+k*.0192,.0125,0,0,0,PI/2);q.lathe([(.0122,-.002),(.0138,-.002),(.0138,.002),(.0122,.002)],(BRONZE,'#ffffff'),8);q.pop()
def jar(m,x,z,h,y=0,mat=(GLAZE,'#4a2c1a'),lid=True): # stoneware jar
    r=h*.40;p=[(r*.62,0),(r*.66,.02*h),(r*.86,.22*h),(r*1.0,.52*h),(r*.98,.70*h),(r*.82,.88*h),(r*.72,.93*h),(r*.72,.93*h),(r*.80,.955*h),(r*.80,.985*h),(r*.72,h)]
    m.lathe(p,mat,28,x,y,z,wob=.008);m.lathe([(r*.985,.60*h),(r*1.012,.606*h),(r*1.012,.616*h),(r*.985,.622*h)],mat,28,x,y,z)
    if lid:m.lathe([(r*.9,h*1.0),(r*.92,h*1.02),(r*.80,h*1.06),(r*.3,h*1.10),(r*.12,h*1.11),(r*.12,h*1.11),(r*.13,h*1.15),(0,h*1.16)],mat,24,x,y,z)
    else:m.lathe([(r*.72,h),(r*.66,h*.9),(r*.64,h*.86),(0,h*.86)],(GLAZE,'#2a1a12'),24,x,y,z)
def basket(m,x,z,r,h,y=0,fill=None):
    m.lathe([(r*.7,0),(r*.86,h*.4),(r,h*.95),(r*1.05,h),(r*1.02,h*1.03),(r*.93,h*.98),(r*.8,h*.4),(r*.66,h*.08),(0,h*.06)],(MAT,'#e2cda0'),24,x,y,z,sc=.5,wob=.02);t=np.linspace(0,2*PI,25);m.tube(np.c_[x+np.cos(t)*r*1.03,np.full(25,y+h),z+np.sin(t)*r*1.03],.014,(MAT,'#c8a870'),6,cap=False)
    if fill:m.lathe([(r*.92,h*.82),(r*.6,h*1.0),(r*.25,h*1.12),(0,h*1.15)],fill,20,x,y,z,wob=.03)
def shelf(m,x0,x1,z0,z1,ys,y0,y1,mat=(PLANK,'#c0ae98')): # open rack
    for x in np.linspace(x0,x1,max(2,int((x1-x0)/1.0)+1)):[m.box(x-.025,y0,z-.025,x+.025,y1,z+.025,mat,.005,.6) for z in(z0+.025,z1-.025)]
    for y in ys:m.box(x0-.03,y-.026,z0,x1+.03,y,z1+.01,mat,.004,.3,ax=0)
def tray(m,x0,x1,z0,z1,y,h=.05,mat=(FINE,'#c8b094')):
    m.box(x0,y,z0,x1,y+.018,z1,mat,.003,.4);[m.box(*e,mat,.004,.5) for e in((x0,y,z0,x1,y+h,z0+.018),(x0,y,z1-.018,x1,y+h,z1),(x0,y,z0+.018,x0+.018,y+h,z1-.018),(x1-.018,y,z0+.018,x1,y+h,z1-.018))]
def desk(m,x,z,a=0,y=F): # low writing desk with ledger, brush, inkstone, abacus, lamp, cash box and a cushion
    m.push(x,y,z,a);w=(FINE,'#a87a52');m.box(-.38,.25,-.16,.38,.275,.16,w,.005,.4);[m.box(s*.36-.012,.0,-.14,s*.36+.012,.25,.14,w,.004,.4,ax=1) for s in(1,-1)];m.box(-.35,.17,-.13,.35,.25,-.115,w,.003);[m.tube([[s*.40,.275,-.16],[s*.40,.29,.16]],.012,w,8) for s in(1,-1)]
    m.box(-.17,.276,-.09,.03,.288,.10,(HANJI,'#f4ecd8'),.002,.3);m.push(-.07,.2885,.005,0,-PI/2);m.sign('ip1',.18,.17) if 0 else None;m.pop();m.box(-.18,.275,-.095,-.0,.280,.105,(HANJI,'#a8803c'),.001)
    for k in range(7): # columns of figures in the ledger
        for j in range(8):m.box(-.155+k*.025,.2882,-.075+j*.021,-.148+k*.025+m.rg.uniform(0,.004),.2886,-.062+j*.021+m.rg.uniform(-.004,.002),(GLAZE,'#1c1814'),0,1)
    m.box(.10,.275,-.12,.18,.295,.0,(GRAN,'#383838'),.006);m.tube([[.21,.283,-.10],[.225,.283,.10]],.004,(FINE,'#d8b880'),6);m.tube([[.225,.283,.10],[.228,.283,.135]],[.004,.0008],(GLAZE,'#181818'),6)
    m.push(.05,.285,.115,0);tray(m,-.03,.27,-.045,.045,-.008,.022,(FINE,'#6a4630'));[m.box(.0+k*.029,.010,-.032,.012+k*.029,.022,.032,(FINE,'#8a5a38'),.003) if 0 else [m.lathe([(0,-.004),(.009,-.003),(.012,0),(.009,.003),(0,.004)],(FINE,'#8a5a38'),8,-.01+k*.027,.012,-.03+j*.011+(.01 if j>1 else 0)) for j in range(5)] for k in range(10)];m.pop()
    m.pop();m.push(x,y,z,a);m.poly_cushion(0,-.48) if hasattr(m,'poly_cushion') else cushion(m,0,-.48,'#6b2f36');m.pop()
def cushion(m,x,z,c,s=.30,h=.07):
    a=np.linspace(-1,1,11);X,Z=np.meshgrid(a,a,indexing='ij');Y=h*((1-X**4)*(1-Z**4))**.45;P=np.stack([x+X*s,Y+.004,z+Z*s],-1);m.grid(P,np.stack([X,Z],-1)*s/.45,(CLOTH,c),flip=True)
def chest(m,x,z,a=0,y=F,w=.62,h=.34,d=.34): # iron-bound money chest
    m.push(x,y,z,a);c=(FINE,'#a06c42');m.box(-w/2,.04,-d/2,w/2,h,d/2,c,.006,.3);[m.box(sx*(w/2-.04)-.03,0,sz*(d/2-.04)-.03,sx*(w/2-.04)+.03,.045,sz*(d/2-.04)+.03,c,.005) for sx in(1,-1) for sz in(1,-1)];i=(BRONZE,'#6a6a6a')
    for sx in(1,-1):[m.box(sx*w/2-.05 if sx>0 else -w/2-.003,y0,d/2-.002,w/2+.003 if sx>0 else -w/2+.05,y0+.05,d/2+.003,i,.001) for y0 in(.05,h-.055)]
    m.box(-.05,h-.11,d/2,.05,h-.01,d/2+.005,i,.001);m.box(-.035,h-.17,d/2+.004,.035,h-.12,d/2+.03,i,.005);m.box(-w*.42,h,-.02,w*.42,h+.004,d/2-.02,(FINE,'#8c5c38'),.001);m.pop()
def lamp(m,x,y,z,hang_=0): # paper lantern under the beam
    m.tube([[x,y+.30,z],[x,y+.30+hang_,z]],.006,(CLOTH,'#3a3028'),5);w=(FINE,'#5a3824')
    for sx in(1,-1):
        for sz in(1,-1):m.box(x+sx*.11-.008,y,z+sz*.11-.008,x+sx*.11+.008,y+.28,z+sz*.11+.008,w,.002)
    for yy in(y,y+.27):[m.box(*e,w,.002) for e in((x-.12,yy,z-.12,x+.12,yy+.015,z-.10),(x-.12,yy,z+.10,x+.12,yy+.015,z+.12),(x-.12,yy,z-.10,x-.10,yy+.015,z+.10),(x+.10,yy,z-.10,x+.12,yy+.015,z+.10))]
    for a in range(4):m.push(x,y+.14,z,a*PI/2);m.quad([-.1,-.13,.106],[.1,-.13,.106],[.1,.13,.106],[-.1,.13,.106],(GLOW,'#f6e6c0'),uv=(.5,.5,.5,.5));m.pop()
    m.box(x-.12,y+.285,z-.12,x+.12,y+.30,z+.12,w,.003);m.lamps.append([x,y+.12,z,55.])
def brazier(m,x,z,y=F):m.lathe([(.12,0),(.13,.03),(.10,.05),(.17,.12),(.20,.20),(.23,.21),(.23,.225),(.18,.225),(.16,.16),(0,.15)],(BRONZE,'#c8b080'),28,x,y,z);m.lathe([(.17,.18),(.1,.205),(0,.215)],(EARTH2,'#c8c4be'),18,x,y,z);m.tube([[x+.02,y+.21,z],[x+.10,y+.40,z+.08]],.004,(BRONZE,'#888888'),5)
def pipe(m,x,y,z,a=0):m.push(x,y,z,a);m.tube([[0,.012,0],[.72,.012,0]],.006,(FINE,'#c89a60'),7);m.tube([[.72,.012,0],[.80,.012,0]],.008,(BRONZE,'#d8c090'),7);m.lathe([(.006,0),(.013,.01),(.014,.028),(.010,.028),(.004,.012)],(BRONZE,'#d8c090'),10,.80,.012,0);m.pop()
def signs(m,key,X):
    a=json.load(open(ROOT+'/jongno/data/art.json'))[key];w=.36;h=w*a[3]/a[2]
    if h>1.5:h=1.5;w=h*a[2]/a[3]
    m.push(X[1]+.0,H-.42-h/2,2.60+.30,.0);m.box(-w/2-.05,-h/2-.05,-.045,w/2+.05,h/2+.05,-.006,(PLANK,'#7a6450'),.008,.3);m.sign(key,w,h);[m.box(*e,(FINE,'#4a2c1c'),.004) for e in((-w/2-.05,h/2,-.03,w/2+.05,h/2+.05,.012),(-w/2-.05,-h/2-.05,-.03,w/2+.05,-h/2,.012),(-w/2-.05,-h/2,-.03,-w/2,h/2,.012),(w/2,-h/2,-.03,w/2+.05,h/2,.012))];[m.tube([[s*w*.3,h/2+.05,-.02],[s*w*.3,h/2+.55,-.1]],.008,(BRONZE,'#555555'),5) for s in(1,-1)];m.pop()
X=np.linspace(-shop.W/2+.10,shop.W/2-.10,5);zm=-.55
def stacks(m,x0,x1,z,y,cols,hi=(4,9),proto_=None,gap=.38,a=0,bands=True,dz=.0): # rows of folded bolts on a surface
    rg=m.rg;n=int((x1-x0)/gap);T=[];O=[];C=[];TB=[];OB=[];P={}
    for i in range(n):
        x=x0+(i+.5)*(x1-x0)/n;k=rg.integers(*hi);c=cols[rg.integers(len(cols))];pr=proto_[rg.integers(len(proto_))] if proto_ else bolt
        for j in range(k):
            if rg.random()<.35:c=cols[rg.integers(len(cols))]
            r=rotm(a+rg.normal(0,.035));sc=1+rg.normal(0,.02);o=[x+rg.normal(0,.006),y+j*.061,z+rg.normal(0,.006)+dz*j];P.setdefault(pr.__name__,[pr,[],[],[]]);e=P[pr.__name__];e[1].append(r*sc);e[2].append(o);e[3].append(lin(c))
            if bands and rg.random()<.5:TB.append(r*sc);OB.append(o)
    for nm,(pr,t,o,c) in P.items():m.scatter(proto(pr),t,o,.06,cols=c)
    if TB:m.scatter(proto(band),TB,OB,.05,cols=[lin('#efe4cc')]*len(TB))
def onrail(m,x0,x1,y,z,cols,l=1.3,k=None,key=None): # lengths of cloth hung over a pole
    m.tube([[x0-.1,y,z],[x1+.1,y,z]],.018,(FINE,'#b89870'),8);x=x0
    while x<x1-.2:
        w=min(m.rg.uniform(.32,.40),x1-x);c=cols[m.rg.integers(len(cols))];L=l*m.rg.uniform(.75,1.05);hang(m,x,x+w-.03,y+.02,y-L,z+.024,(CLOTH,c),.012,1.4);hang(m,x,x+w-.03,y+.02,y-L*.8,z-.024,(CLOTH,c),.012,1.2);x+=w
def common(m,key):
    signs(m,key,X);desk(m,X[2]+1.0,1.75,PI*.0+.12);chest(m,X[2]+2.25,.1,-.1);lamp(m,(X[1]+X[2])/2,1.98,1.9,.42);lamp(m,(X[2]+X[3])/2,1.98,.2,.42);brazier(m,X[2]+1.75,1.35);pipe(m,X[2]+1.35,F,2.0,.5);k=9;m.scatter(proto(coins),[rotm(m.rg.normal(0,.12)) for _ in range(k)],[[X[2]+.32,F+.0+.027*(i//3),1.35+.031*(i%3)] for i in range(k)],.15,cols=[[1.7,1.45,1.0]]*k)
    m.solid(X[2]+1.95,-.1,X[2]+2.55,.3,F,F+.35);m.quad([X[2]+.45,F+.004,.55],[X[2]+.45,F+.004,2.25],[X[2]+1.95,F+.004,2.25],[X[2]+1.95,F+.004,.55][:3],(MAT,'#efe2c0'),seg=.4)
def racks(m,f): # # shelves along the plank wall in bays 0,2,3; f(bay,x0,x1,z,y) fills each board
    for i in[q for q in range(len(X)-1) if q!=1]:
        a,b=X[i]+.22,X[i+1]-.22;ys=[F+.10,F+.62,F+1.10,F+1.56];shelf(m,a,b,zm+.09,zm+.44,ys,F,F+1.95)
        for j,y in enumerate(ys):f(i,a+.05,b-.05,zm+.27,y,j)
def store(m,cols): # crates and bundles in the back room
    for i in range(int((X[-1]-X[0])/1.8)):
        x=X[0]+.8+i*1.75+m.rg.uniform(-.2,.2);w=m.rg.uniform(.6,.9);h=m.rg.uniform(.35,.6);m.push(x,B0,-2.0+m.rg.uniform(-.1,.1),m.rg.normal(0,.05));m.box(-w/2,0,-.26,w/2,h,.26,(PLANK,'#bca890'),.006,.4);[m.box(s*w*.32-.03,-.0,-.275,s*w*.32+.03,h+.012,.275,(PLANK,'#a08c76'),.004,.4) for s in(1,-1)];m.pop()
        if m.rg.random()<.7:m.push(x,B0+h,-2.0,0);m.lathe([(0,0),(.2,.0),(.26,.06),(.28,.16),(.24,.28),(.1,.33),(.05,.36),(.07,.42),(0,.43)],(CLOTH,cols[i%len(cols)]),20,wob=.05);m.pop()
SILK=['#753e44','#3a4a67','#476a57','#a99051','#5d405d','#a1636f','#cbc5b4','#3c565c','#8a5240','#535d40']
def build(kind,seed=5):
    global X
    small=kind in('grain','brass');X=np.linspace(-4.3,4.3,4) if small else np.linspace(-shop.W/2+.10,shop.W/2-.10,5)
    m=Mesh(seed+sum(map(ord,kind)));rg=m.rg
    if kind=='silk':
        common(m,'t:立廛');P=[silk('silk1'),silk('silk2'),silk('silk3')];racks(m,lambda i,a,b,z,y,j:stacks(m,a,b,z,y,SILK,(3,7),P));[tray(m,X[0]+.3,X[1]-.5,.55+k*.5,.95+k*.5,F) for k in range(4)];[stacks(m,X[0]+.35,X[1]-.55,.75+k*.5,F+.02,SILK,(1,4-k//2),P) for k in range(4)];onrail(m,X[3]+.3,X[4]-1.5,F+1.85,1.6,SILK,1.5);stacks(m,X[3]+.3,X[4]-1.5,.75,F,SILK,(2,6),P);store(m,SILK)
    if kind=='cotton':
        W_=['#f2ede0','#ece4d2','#e6e2d8','#f4f0e6','#3a4f78','#6a7f9c'];common(m,'t:綿布廛');racks(m,lambda i,a,b,z,y,j:stacks(m,a,b,z,y,W_[:4] if j<3 else W_,(4,7)));[stacks(m,X[0]+.3,X[1]-.5,.7+k*.32,F,W_[:4],(6-k,10-k)) for k in range(5)];onrail(m,X[3]+.3,X[4]-1.5,F+1.85,1.7,W_[:4]+['#3a4f78'],1.55);stacks(m,X[3]+.3,X[4]-1.5,.8,F,W_,(3,8));store(m,W_[:4])
    if kind=='tabby':
        W_=['#e8dcc0','#d8c8a0','#c8b890','#a8b8a0','#c89a9a','#8a9ab8','#eee4cc'];common(m,'t:綿紬廛');racks(m,lambda i,a,b,z,y,j:stacks(m,a,b,z,y,W_,(3,7)));[stacks(m,X[0]+.3,X[1]-.5,.7+k*.4,F,W_,(2,7-k)) for k in range(4)];onrail(m,X[3]+.3,X[4]-1.5,F+1.85,1.7,W_,1.4);T=[];O=[];C=[]
        for i in range(24):r=i//8;T.append(rotm(PI/2+rg.normal(0,.03)));O.append([X[3]+.45+(i%8)*.085+r*.04,F+.038+r*.066,1.0]);C.append(lin(W_[i%7]))
        m.scatter(proto(roll),T,O,.05,cols=C);store(m,W_)
    if kind=='ramie':
        W_=['#efe8cf','#e8dfc0','#f4efdf','#dccfa6','#d9d2b4'];common(m,'t:苧廛');racks(m,lambda i,a,b,z,y,j:stacks(m,a,b,z,y,W_,(3,7)));[onrail(m,X[0]+.3,X[1]-.4,F+1.85-k*.05,.5+k*.75,W_,1.2) for k in range(2)];stacks(m,X[0]+.3,X[1]-.5,2.15,F,W_,(2,6));stacks(m,X[0]+.3,X[1]-.5,.85,F,W_,(2,5));T=[];O=[];C=[]
        for i in range(40):r=i//10;T.append(rotm(PI/2+rg.normal(0,.03)));O.append([X[3]+.42+(i%10)*.082+(r%2)*.04,F+.038+r*.066,1.2]);C.append(lin(W_[i%5]))
        m.scatter(proto(roll),T,O,.05,cols=C);store(m,W_)
    if kind=='paper':
        W_=['#f6f0e0','#efe6cf','#f8f4ea','#e4d6b0'];cp=['#b8463c','#3e6a8a','#d8b24a','#5a8a5e'];common(m,'t:紙廛')
        def fill(i,a,b,z,y,j):
            k=int((b-a)/.56);T=[];O=[];C=[]
            for q in range(k):
                for h in range(rg.integers(2,5)):T.append(rotm(rg.normal(0,.04))@np.diag([.93,1,.9]));O.append([a+(q+.5)*(b-a)/k,y+h*.084,z]);C.append(lin(W_[rg.integers(4)] if rg.random()<.85 else cp[rg.integers(4)]))
            m.scatter(proto(paperst),T,O,.05,cols=C)
        racks(m,fill)
        for bay_,z0 in((0,.4),(3,.5)):
            a=X[bay_]+.35;b=X[bay_+1]-(.5 if bay_==0 else 1.5);k=int((b-a)/.6);T=[];O=[];C=[]
            for q in range(k):
                for r in range(3):
                    for h in range(rg.integers(2,8-r*2)):T.append(rotm(rg.normal(0,.04)));O.append([a+(q+.5)*(b-a)/k,F+h*.084,z0+.2+r*.46]);C.append(lin(W_[rg.integers(4)]))
            m.scatter(proto(paperst),T,O,.05,cols=C)
        T=[];O=[];C=[]
        for i in range(30):r=i//10;T.append(rotm(rg.normal(0,.03)));O.append([X[0]+.6+(i%10)*.068+r*.034,F+.032+r*.056,2.1]);C.append(lin((W_+cp)[rg.integers(8)]))
        m.scatter(proto(prollf),T,O,.05,cols=C);m.tube([[X[3]+.2,F+1.85,1.8],[X[4]-1.45,F+1.85,1.8]],.015,(FINE,'#b89870'),8);[hang(m,X[3]+.25+k*.42,X[3]+.62+k*.42,F+1.86,F+.95-(k%2)*.12,1.82,(HANJI,(W_+cp)[(k*3)%8]),.008,.7) for k in range(4)];store(m,['#e8dfc8','#d8ccb0'])
    if kind=='fish':
        common(m,'t:魚物廛');dry='#d8b888';cro='#b39a68';T=[];O=[];C=[]
        for bay_ in(0,3): # poles of dried pollack, tied in bundles by the head
            a=X[bay_]+.3;b=X[bay_+1]-(.4 if bay_==0 else 1.5)
            for z,yy in((.35,F+1.9),(1.05,F+1.95),(1.85,F+1.9)):
                m.tube([[a-.15,yy,z],[b+.15,yy,z]],.02,(BEAM,WDC),8);x=a
                while x<b:
                    m.tube([[x,yy,z],[x,yy-.10,z]],.006,(MAT,'#c8b080'),5)
                    for k in range(11):an=k*.571*2;T.append(rotm(an,rg.normal(.13,.05),rg.normal(0,.05))@np.diag([1,1.05,1])*rg.uniform(.92,1.08));O.append([x+np.sin(an)*.045,yy-.30-.055*(k%3),z+np.cos(an)*.045]);C.append(lin(dry))
                    x+=.30+rg.uniform(-.02,.03)
        def fill(i,a,b,z,y,j):
            x=a
            while x<b-.1: # strings of salted croaker lying flat
                for k in range(8):T.append(rotm(PI/2+rg.normal(0,.05),PI/2,0)@rotm(0,0,0)*.72);O.append([x+.14,y+.022+.03*(k%2),z-.13+k*.036]);C.append(lin(cro))
                x+=.36
        racks(m,fill)
        for r in range(2):
            tray(m,X[0]+.3,X[1]-.5,1.3+r*.55,1.75+r*.55,F,.06)
            for k in range(26):T.append(rotm(rg.normal(0,.12),PI/2,0)*.8);O.append([X[0]+.42+(k%13)*.165,F+.045+.035*(k//13),1.52+r*.55]);C.append(lin('#85888a' if r else cro))
        m.scatter(proto(fish),T,O,.18,cols=C)
        for k in range(5):jar(m,X[1]+.35+(k%2)*.10,.15+k*.0-(.0),.62,B0) if k==0 else None
        [jar(m,X[1]+.36,z,h,B0,lid=l) for z,h,l in((-.15,.66,1),(.42,.58,1),(.95,.52,0))];[basket(m,X[2]-.40,z,.27,.24,B0,f) for z,f in((.1,(GLAZE,'#a8603c')),(.72,(CLOTH,'#cfc8b6')))];[m.solid(X[1]+.1,z-.25,X[1]+.62,z+.25,0,1) for z in(-.1,.4,.95)];m.solid(X[2]-.68,-.2,X[2]-.12,1.0,0,.6)
        for k in range(6): # bundles of dried kelp
            m.push(X[3]+.45+k*.22,F,.78,rg.normal(0,.1));[m.box(-.08+rg.normal(0,.01),.004+j*.013,-.24,.08+rg.normal(0,.01),.014+j*.013,.24,(GLAZE,'#2c3326'),.004,.12,ax=2) for j in range(8)];m.pop()
        store(m,['#b8a888'])
    if kind=='brass':
        common(m,'t:鍮器廛');br=(BRONZE,[6.0,4.6,2.2]);old=(BRONZE,[3.4,2.6,1.4])
        def bowl(q):q.lathe([(.035,0),(.04,.008),(.075,.03),(.088,.065),(.09,.068),(.084,.066),(.07,.034),(0,.022)],(BRONZE,'#ffffff'),20)
        def lid(q):q.lathe([(.092,0),(.092,.012),(.08,.03),(.04,.045),(.012,.048),(.012,.048),(.016,.06),(0,.066)],(BRONZE,'#ffffff'),20)
        def basin(q):q.lathe([(.11,0),(.12,.01),(.17,.08),(.21,.09),(.21,.095),(.165,.088),(.11,.02),(0,.015)],(BRONZE,'#ffffff'),28)
        def cand(q):q.lathe([(.075,0),(.08,.015),(.03,.035),(.014,.06),(.016,.18),(.026,.20),(.014,.22),(.016,.30),(.055,.31),(.055,.318),(.01,.318),(.008,.35),(0,.355)],(BRONZE,'#ffffff'),18)
        def spoon(q):q.tube([[0,.004,0],[.2,.012,0]],[.0035,.0025],(BRONZE,'#ffffff'),5);q.lathe([(0,.0),(.018,.004),(.022,.008)],(BRONZE,'#ffffff'),12,-.018,0,0)
        B_={'bowl':[],'lid':[],'basin':[],'cand':[],'spoon':[]}
        def fill(i,a,b,z,y,j):
            n=int((b-a)/.21)
            for q in range(n):
                x=a+(q+.5)*(b-a)/n
                if j==3:B_['cand' if q%2 else 'basin'].append([x,y,z]);continue
                for zz in(z-.07,z+.10):
                    for h in range(rg.integers(1,4)):B_['bowl'].append([x,y+h*.045,zz])
                    if rg.random()<.4:B_['lid'].append([x,y+h*.045+.068,zz])
        racks(m,fill)
        for r in range(3):
            tray(m,X[0]+.3,X[1]-.4,.75+r*.55,1.2+r*.55,F,.03)
            for q in range(9):x=X[0]+.48+q*.235;B_[('bowl','basin','cand')[r] if not(r==1 and q%2) else 'lid'].append([x,F+.02,.97+r*.55])
        for q in range(16):B_['spoon'].append([X[2]+2.0+(q%2)*.02,F+.0,1.9+q*.03])
        for nm,f in(('bowl',bowl),('lid',lid),('basin',basin),('cand',cand),('spoon',spoon)):
            P=B_[nm];m.scatter(proto(f,'br_'+nm),[rotm(rg.random()*6.28)*rg.uniform(.92,1.06) if nm!='spoon' else rotm(rg.normal(0,.05)) for _ in P],P,.2,cols=[(br if rg.random()<.75 else old)[1] for _ in P])
        store(m,['#b8a888'])
    if kind=='grain':
        common(m,'t:米廛')
        def sack(q): # straw sack
            t=np.linspace(0,1,9);r=.23*np.sin(np.clip(t*PI,.42,PI-.42))**.24;q.tube(np.c_[(t-.5)*.80,np.full(9,.20),0*t],r,(MAT,'#ffffff'),14,sc=.64);[q.tube(np.c_[np.full(13,x),.20+np.sin(np.linspace(0,2*PI,13))*.232,np.cos(np.linspace(0,2*PI,13))*.232],.009,(MAT,'#a88a58'),5,cap=False) for x in(-.2,0,.2)]
        T=[];O=[]
        for bay_ in(0,2):
            a=X[bay_]+.55 if bay_==0 else X[bay_]+.45;n=3
            for h in range(4 if bay_==0 else 3):
                for q in range(n-(h>2)):T.append(rotm(rg.normal(0,.05))@np.diag([1,.92,1]));O.append([a+q*.82+(h%2)*.05,F+h*.36,-.10+rg.normal(0,.02)])
        for q in range(4):T.append(rotm(rg.normal(0,.05)));O.append([X[0]+.6+q%3*.84,F+(q//3)*.37,.62])
        m.scatter(proto(sack,'sack'),T,O,.12,cols=[lin('#dcc894')]*len(T))
        for k,(c,x,z) in enumerate((('#efe9d8',0,0),('#d8b070',1,0),('#8a3a2a',2,0),('#c8b088',0,1),('#3a2a22',1,1),('#e0cc98',2,1),('#6f7a3c',3,1),('#efe6d0',3,0))):basket(m,X[0]+.55+x*.60,1.35+z*.60,.25,.20,F,(EARTH2,np.clip(lin(c)*2.2,0,4)))
        for k in range(3):jar(m,X[1]+.36,-.1+k*.5,.55-.05*k,B0,lid=k!=1)
        m.push(X[1]+1.6,B0,1.7,.3);m.box(-.18,0,-.18,.18,.17,.18,(PLANK,'#c8b498'),.004,.3);m.quad([-.16,.14,.16],[.16,.14,.16],[.16,.14,-.16],[-.16,.14,-.16],(EARTH2,[1.6,1.5,1.3]));m.pop();store(m,['#c8b48c'])
    return m
WDC='#cdbfae'
