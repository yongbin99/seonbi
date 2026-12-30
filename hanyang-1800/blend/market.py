# Markets of Jongno and Namdaemunno about 1800, early autumn: goods on boards and mats in front of the shops, booths in the street, food sellers, litter.
# Every model: x along the street, front (the buyers) +z, ground at y 0; most are 4 to 4.6 m wide and 1.5 to 2.3 m deep. build('d_rice') etc. A few parts are scans (unreal/scans.py).
from dongdae import *
import dongdae as Dd,namdae as Nd
from gyeongbok import sculpt,ell,cap,su
import straw as St
import os,pickle as _pk
WK=os.environ.get('HANYANG_WORK',ROOT+'/work')
GRN,BEA=254,255 # pictures of loose grain (long and round)
_S={}
def scan(name,i=0): # part i of a scanned model, standing on its lowest point
    if name not in _S:_S[name]=_pk.load(open(f'{WK}/scan/{name}.pkl','rb'))
    n,(p,nn,u,c,t),_,_=_S[name][i];p=p.copy();p[:,1]-=p[:,1].min();return (f'{name}{i}',(p,nn,u,c,t))
def strew(m,pr,P,rot=None,s=1.,cols=('#ffffff',),flat=False,t=.12):
    rg=m.rg;M=[]
    for i in range(len(P)):M.append((rotm(rg.uniform(0,6.28),0 if flat else rg.uniform(0,6.28),0 if flat else rg.uniform(0,6.28)) if rot is None else rot(i))*(s if np.isscalar(s) else rg.uniform(*s)))
    if len(P):m.scatter(pr,np.array(M),np.array(P,float),tint=t,cols=[lin(cols[rg.integers(len(cols))]) for _ in P])
# ---- things in heaps
def heap(m,pr,x,z,r,h,y,d,s=1.,cols=('#ffffff',),flat=False,t=.12,ax=1.): # a rounded heap of parts of size d: only the outer layers are made
    rg=m.rg;m.lathe([(r*.86,0),(r*.80,h*.42),(r*.5,h*.74),(0,h*.86)],(EARTH2,'#4a3a26'),18,x,y,z);P=[];n=int(3.9*(r/d)**2*(1+h/r))
    for i in range(n):q=math.sqrt((i+.5)/n);a=i*2.39996+rg.uniform(-.2,.2);P.append((x+math.cos(a)*r*q*ax,y+max(0,h*(1-q**2.2)-d*.35)+rg.uniform(-.1,.1)*d,z+math.sin(a)*r*q))
    strew(m,pr,P,None,s,cols,flat,t)
def grid_(m,pr,x0,x1,z0,z1,y,d,k=2,s=1.,cols=('#ffffff',),flat=False,dy=.8): # rows in k layers
    P=[];rg=m.rg
    for j in range(k):
        for x in np.arange(x0+d*(.5+.5*(j%2)),x1-d*.3,d):
            for z in np.arange(z0+d*(.5+.5*(j%2)),z1-d*.3,d):
                if (j>=k-2 or min(x-x0,x1-x,z-z0,z1-z)<d*1.2) and rg.random()<(.98 if j<k-1 else .72):P.append((x+rg.normal(0,d*.13),y+j*d*dy+rg.uniform(-.1,.12)*d*(j==k-1),z+rg.normal(0,d*.13)))
    strew(m,pr,P,None,s,cols,flat)
def persim(q):q.lathe([(0,.004),(.018,.0),(.034,.012),(.041,.030),(.037,.048),(.020,.058),(0,.056)],(GLAZE,'#ffffff'),12);[q.push(0,.056,0,a) or q.quad([-.011,0,.004],[.011,0,.004],[.005,.004,.024],[-.005,.004,.024],(CLOTH,'#7a6a44')) or q.pop() for a in np.arange(4)*PI/2]
def chest_(q):q.lathe([(0,0),(.012,.002),(.0165,.009),(.013,.019),(.004,.025),(0,.026)],(GLAZE,'#ffffff'),8)
def juj(q):q.lathe([(0,0),(.007,.003),(.0105,.012),(.0095,.022),(.004,.029),(0,.029)],(GLAZE,'#ffffff'),7)
def eggh(q):q.lathe([(0,0),(.014,.004),(.021,.017),(.019,.033),(.010,.047),(0,.051)],(HANJI,'#ffffff'),10)
def chil(q):q.tube([[0,0,-.045],[.003,.004,-.01],[-.002,.002,.03],[-.008,0,.052]],[.007,.0075,.005,.001],(GLAZE,'#ffffff'),6);q.tube([[0,0,-.045],[-.004,.004,-.066]],[.003,.002],(CLOTH,'#7f8a4a'),4)
def pumpk(q): # old pumpkin with ribs
    th=np.linspace(0,2*PI,41);v=np.linspace(.02,.98,11);r=np.sin(v*PI)**.62*(1-.12*v);G=np.stack([np.stack([np.sin(th)*a*(.150+.012*np.abs(np.sin(th*5)))*1.0,np.full(41,.10-.10*math.cos(b*PI)*(1-.0)),np.cos(th)*a*(.150+.012*np.abs(np.sin(th*5)))],-1) for a,b in zip(r,v)],1);G[...,1]-=.02*np.exp(-(np.hypot(G[...,0],G[...,2])/.045)**2)*(G[...,1]>.1);q.grid(G,np.stack(np.meshgrid(th*.15,v*.4,indexing='ij'),-1),(GLAZE,'#ffffff'),cu=True);q.tube([[0,.17,0],[.008,.205,0],[.028,.225,.006]],[.016,.011,.013],(MAT,'#a89a60'),6)
def squa(q):q.tube([[0,0,-.13],[.006,.004,-.05],[0,.004,.06],[0,0,.13]],[.022,.036,.040,.018],(GLAZE,'#ffffff'),9)
def mush(q):q.lathe([(0,.045),(.022,.040),(.030,.030),(.024,.026),(.008,.028),(.007,0),(0,0)][::-1],(CLOTH,'#ffffff'),9)
def leafp(q): # a dropped cabbage leaf
    t=np.linspace(-1,1,5);X,Z=np.meshgrid(t,t,indexing='ij');w=.055*(1-.35*Z**2);G=np.stack([X*w,.010+.022*X**2+.012*np.sin(Z*4+X*3),Z*.10],-1);q.grid(G,G[...,[0,2]]*4,(CLOTH,'#ffffff'));q.grid(G-[0,.001,0],G[...,[0,2]]*4,(CLOTH,'#d8dcc0'),flip=True)
def strawp(q): # a few straws together
    r=np.random.default_rng(2)
    for i in range(5):
        a=r.uniform(-.5,.5);L=r.uniform(.07,.16);d=np.array([math.sin(a),0,math.cos(a)])*L;s=np.array([d[2],0,-d[0]])/L*.0022;o=np.array([r.uniform(-.03,.03),.004+.004*i,r.uniform(-.04,.04)]);k=o+[0,r.uniform(.0,.012),0]
        q.quad(o-d-s,o-d+s,o+d+s,o+d-s,(MAT,'#ffffff')) if 0 else q.add(np.array([o-d-s,o-d+s,k+s,k-s,o+d+s,o+d-s]),np.tile([0,1.,0],(6,1)),np.array([[0,0],[.01,0],[0,.1],[.01,.1],[0,.2],[.01,.2]]),[[0,1,2],[0,2,3],[3,2,4],[3,4,5]],(MAT,'#ffffff'))
def sherd(q):
    t=np.linspace(-.5,.5,5);X,Z=np.meshgrid(t*.10,t*.07,indexing='ij');G=np.stack([X+Z*.3,.018-3.2*(X**2+Z**2),Z*(1+X*3)],-1);q.grid(G,G[...,[0,2]]*4,(GLAZE,'#ffffff'));q.grid(G-[0,.007,0],G[...,[0,2]]*4,(GLAZE,'#b09070'),flip=True)
def dungp(q):
    for x,z,r in((0,0,.034),(.045,.02,.030),(-.03,.045,.028),(.01,-.05,.031),(.06,-.03,.025)):q.lathe([(r*.9,0),(r,r*.4),(r*.7,r*.9),(0,r*1.05)],(EARTH2,'#ffffff'),8,x,0,z)
STR=['#d8c48c','#c4ac74','#b09a68','#8f7c56'];GRNC={'rice':'#efe8d6','brown':'#d2b88a','barley':'#cdb27c','millet':'#dcb04c','sorghum':'#8f4a34','red':'#7c2a22','mung':'#6f7d3c','soy':'#d8bf86','black':'#2c2624','buck':'#4a3c34','sesame':'#e6d8b4','perilla':'#7a6a58'};LONG={'rice','brown','barley','sesame'}
g_=lambda k:((GRN if k in LONG else BEA),GRNC[k])
def dome(m,x,z,r,h,y,k):m.lathe([(r,0),(r*.88,h*.30),(r*.62,h*.68),(r*.30,h*.92),(0,h)],g_(k),26,x,y,z,sc=.20 if k in('rice','brown','barley','red','soy','black') else .12,wob=.03)
def osack(m,x,z,k,r=.25,h=.42,y=0):St.openseom(m,x,z,lambda m,x,y,z,r:dome(m,x,z,r,r*.60,y,k),r*.96,h*m.rg.uniform(.86,1.12),y) # open straw sack heaped with grain
def sacks(m,x,z,y,nx=3,nz=2,ny=3,c=None):St.heapseom(m,x+(nx-1)*.4,z+(nz-1)*.21-.06*nz,y,nx,nz,ny+(ny>2 and nx>1)) # filled sacks; takes the places of yukjo.sacks
def gbask(m,x,z,k,r=.24,h=.17,y=0):Go.basket(m,x,z,r,h,y);dome(m,x,z,r*.94,r*.50,y+h*.86,k)
def meas(m,x,z,k,y=0,s=.15): # square wooden measure, struck level or heaped
    w=(FINE,'#a07a50')
    for e in((-s,-s,s,-s+.016),(-s,s-.016,s,s),(-s,-s,-s+.016,s),(s-.016,-s,s,s)):m.box(x+e[0],y,z+e[1],x+e[2],y+s*1.05,z+e[3],w,.003,.4)
    m.lathe([(s*1.16,0),(s*.7,s*.24),(0,s*.40)],g_(k),20,x,y+s*.82,z,sc=.2)
def ki(m,x,z,y,k=None,a=0,s=1.): # winnowing basket: flat, open in front
    m.push(x,y,z,a);u=np.linspace(-1,1,13);v=np.linspace(0,1,8);U,V=np.meshgrid(u,v,indexing='ij');w=.30*s*(1-.18*(1-V));G=np.stack([U*w,.015+.13*s*np.maximum(np.abs(U)**4,(1-V)**5)*(1-.55*V),(-.26+.52*V)*s],-1);m.grid(G,np.stack([U*.3,V*.5],-1)/.35,(MAT,'#c8a870'));m.grid(G-[0,.006,0],np.stack([U*.3,V*.5],-1)/.35,(MAT,'#b89860'),flip=True)
    if k:m.lathe([(.20*s,0),(.12*s,.045*s),(0,.062*s)],g_(k),18,0,.022,0,sc=.2)
    m.pop()
def matg(m,x0,x1,z0,z1,y=0,c='#cbb47c'): # straw mat on the ground, edges not quite flat
    n,k=max(3,int((x1-x0)/.22)),max(3,int((z1-z0)/.22));X,Z=np.meshgrid(np.linspace(x0,x1,n),np.linspace(z0,z1,k),indexing='ij');E=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Z-z0,z1-Z));Y=y+.012+.010*np.sin(X*5+Z*3)*np.sin(Z*6)+.028*np.exp(-E/.05)*np.maximum(0,np.sin(X*3.1+Z*4.3+x0));m.grid(np.stack([X,Y,Z],-1),np.stack([X,Z],-1)/.62,(MAT,c),flip=True)
def tabl(m,x0,x1,z0,z1,h=.62,y=0): # rough table: split planks on trestles, never two alike
    n=max(2,int((z1-z0)/.19));rg=m.rg
    for k in range(n):a=z0+k*(z1-z0)/n;m.box(x0+rg.uniform(-.09,.03),y+h-.035,a+.004,x1+rg.uniform(-.03,.09),y+h+rg.uniform(-.004,.004),a+(z1-z0)/n-.004,(PLANK,rg.choice(['#9a8464','#8a7456','#a8916e','#7e6a50'])),.005,.7,ax=0)
    for x in np.linspace(x0+.16,x1-.16,max(2,int((x1-x0)/1.5)+1)):
        m.tube([[x-.03,y+h-.06,z0],[x+.02,y+h-.06,z1]],.030,LOG,7);[m.tube([[x+s*.10,y-.03,z],[x-s*.02,y+h-.06,z+.0]],.026,LOGD,6) for z in(z0+.08,z1-.08) for s in(1,-1)]
    m.solid(x0,z0,x1,z1,y-.3,y+h)
def wbask(m,x,z,y=0,s=1.35,a=None,i=1):m.scatter(scan('wicker_basket_01'),[rotm(m.rg.uniform(0,6.28) if a is None else a)*s],[(x,y,z)],.1,cols=[lin('#d8c8a8')]) # shallow scanned basket: 52 x 40 cm at 1.35
def rope(m,x,z,y=0,r=.17,k=6):coil(m,x,z,y,r,k)
# ---- shelters
def shade(m,w,d,h0,h1,kind='mat',col='#a8905c',z=0,rag=.0): # poles and a sagging cover of mats or old cloth, front lower
    rg=m.rg;m.push(0,0,z);P=[(-w/2,d/2,h0),(w/2,d/2,h0),(w/2,-d/2,h1),(-w/2,-d/2,h1)];k=rg.uniform(0,9,4)
    for x,zz,y in P:m.tube([[x*1.03,-.35,zz*1.03],[x+rg.normal(0,.02),y*.5,zz],[x,y+.10,zz]],[.036,.032,.026],LOG,7,seg=.8);m.solid(x-.04,zz-.04,x+.04,zz+.04,-1,2)
    for a,b in((0,1),(3,2),(0,3),(1,2)):m.tube([[P[a][0]*1.08,P[a][2]+.02,P[a][1]*1.02],[P[b][0]*1.08,P[b][2]+.02,P[b][1]*1.02]],.024,LOG,6)
    n,j=41,27;X,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,j),indexing='ij');sag=.09 if kind=='mat' else .19;f=1+(0 if kind=='mat' else 1)*.55*np.sin(X*PI*3)**2-.3
    Y=h1+.05+(h0-h1)*V-sag*f*np.sin(X*PI)*np.sin(V*PI)+.018*np.sin(X*9+V*4+k[0])+.010*np.sin(X*31+k[1]+5*V)*np.sin(V*9+k[2])-np.clip((V-.93)/.07,0,1)*(.05+.035*np.sin(X*23+k[3])+.02*np.sin(X*57)) # hem hangs over the pole
    G=np.stack([-w/2-.22+(w+.44)*X+.03*np.sin(V*8),Y,-d/2-.18+(d+.46)*V+(.03*np.sin(X*7+k[0])+.022*np.sin(X*41+k[1])+.014*np.sin(X*97+k[2]))*V**6-.02*np.sin(X*33+k[3])*(1-V)**6],-1);mt=(MAT,col) if kind=='mat' else (258,col);U=np.stack([X*w,V*d],-1)/(.7 if kind=='mat' else 2.4)+rg.random(2);m.grid(G,U,mt,cu=kind!='mat')
    N=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1));N/=np.linalg.norm(N,axis=-1,keepdims=True);N*=-np.sign(N[...,1:2]+1e-9);Q=G.copy();Q[...,1]-=.010;m.grid(Q,U,mt,N=N,cu=kind!='mat')
    if kind=='mat':[m.tube([G[i,0]+[0,.03,0],G[i,j//2]+[0,.03,0],G[i,-1]+[0,.03,0]],.014,LOG,5) for i in range(0,n,8)]
    else:[m.tube([G[i,q]+[0,.012,0],np.array([x*1.02,y+.04,zz])],.006,RP,4) for i,q,(x,zz,y) in((2,-1,P[0]),(-3,-1,P[1]),(-3,0,P[2]),(2,0,P[3]))]
    m.pop()
def hut_(m,w=3.4,d=2.3,h=1.78,col='#9c8656'): # temporary booth: thatched shelter on poles, open in front, back and one side hung with mats
    rg=m.rg
    for x in(-w/2,0,w/2):
        for z,q in((d/2,h),(-d/2,h*.94)):m.tube([[x+rg.normal(0,.03),-.35,z],[x,q,z*1.0]],[.045,.035],LOG,7,seg=.7)
    for z,q in((d/2,h),(-d/2,h*.94)):m.tube([[-w/2-.2,q,z],[w/2+.2,q,z]],.038,LOG,7)
    m.tube([[-w/2-.25,h+.62,0],[w/2+.25,h+.62,0]],.04,LOG,7);n,k=17,8
    for s in(1,-1):
        X,V=np.meshgrid(np.linspace(-w/2-.38,w/2+.38,n),np.linspace(0,1,k),indexing='ij');b=(h if s>0 else h*.94);Z=s*(d/2+.42)*V;Y=h+.72-(h+.72-b+.22)*V**.9+.035*np.sin(X*7+V*9)+.02*np.sin(X*17);G=np.stack([X,Y,Z],-1)
        m.grid(G,np.stack([X,V*1.6],-1)/.55,(CLOTH,col),flip=s<0);m.grid(G-[0,.10,0],np.stack([X,V*1.6],-1)/.55,(CLOTH,'#7a6844'),flip=s>0);e=G[:,-1];Q=np.stack([e,e-[0,.10,0]],1);m.grid(Q,np.stack([X[:,:2],np.tile([0,.1],(n,1))],-1)/.55,(CLOTH,'#8c7850'),flip=s>0)
        P=[];[P.append((x,h+.765-(h+.72-b+.22)*v**.9,s*(d/2+.42)*v)) for v in(.02,.16,.30,.44,.58,.72,.86,.97) for x in np.arange(-w/2-.36,w/2+.36,.085)];strew(m,proto(strawb,'strawb'),P,lambda i,s=s:rotm(0 if s>0 else PI,.56+rg.normal(0,.05),rg.normal(0,.12)),(.8,1.15),['#a8945c','#96824e','#b8a268','#7e6c42'])
    X,V=np.meshgrid(np.linspace(-w/2,w/2,9),np.linspace(0,1,5),indexing='ij');G=np.stack([X,.10+(h*.94-.10)*V,-d/2-.04+.03*np.sin(X*4+V*5)],-1);m.grid(G,np.stack([X,V*h],-1)/.7,(MAT,'#a89060'));m.solid(-w/2,-d/2-.1,w/2,-d/2+.05,-.3,1.8)
def strawb(q): # tuft of thatch hanging down a slope
    r=np.random.default_rng(4)
    for i in range(11):x=r.uniform(-.055,.055);L=r.uniform(.20,.34);y=.012*i*.4;d=r.uniform(-.03,.03);q.add(np.array([[x-.004,y,0],[x+.004,y,0],[x+d+.0035,y-.01,L],[x+d-.0035,y-.01,L]]),np.tile([0,1.,.1],(4,1)),np.array([[0,0],[.02,0],[.02,.5],[0,.5]]),[[0,1,2],[0,2,3]],(MAT,'#ffffff'))
def hangp(m,x0,x1,y,z):m.tube([[x0,y,z],[x1,y,z]],.024,LOG,7)
def poles(m,x0,x1,z,h=1.75):[m.tube([[x,-.3,z],[x+m.rg.normal(0,.03),h+.12,z]],[.034,.026],LOG,7,seg=.8) for x in np.linspace(x0,x1,max(2,int((x1-x0)/1.9)+1))];hangp(m,x0-.1,x1+.1,h,z)
# ---- grain
def d_rice(m): # rice shop: bales stacked, sacks open, measures, a winnowing basket
    sacks(m,-1.75,-.75,0,3,2,3);sacks(m,1.35,-.80,0,1,2,2);[osack(m,-1.95+i*.60,.28+.06*(i%2),k) for i,k in enumerate(('rice','rice','brown','rice','rice','brown','rice'))];matg(m,-2.2,2.1,.62,1.75)
    for i,(x,z,k) in enumerate(((-1.75,1.15,'rice'),(-1.05,1.25,'brown'),(.45,1.15,'rice'),(1.65,1.2,'rice'))):m.lathe([(.30,0),(.22,.10),(.10,.19),(0,.22)],g_(k),24,x,.014,z,sc=.2,wob=.06)
    meas(m,-.35,1.2,'rice');meas(m,-.02,1.35,'brown',s=.11);ki(m,1.08,1.28,.014,'rice',.4);gbask(m,2.0,.75,'rice');[m.tube([[2.05,.02,-.2+i*.05],[2.15,1.1,-.75+i*.06]],.012,LOG,5) for i in range(2)]
def d_rice2(m): # rice in open sacks two deep, for a second look
    sacks(m,.2,-.75,0,3,2,4);[osack(m,-2.0+i*.58,-.55,k,.26,.46) for i,k in enumerate(('rice','brown','rice'))];[osack(m,-2.0+i*.60,.22,k,.24,.38) for i,k in enumerate(('rice','rice','barley','rice','rice','brown','rice'))]
    [gbask(m,-1.9+i*.56,.85+.1*(i%2),k,.23) for i,k in enumerate(('brown','rice','rice','brown','rice','rice'))];meas(m,1.55,1.0,'rice');meas(m,1.95,.9,'rice',s=.12);wbask(m,-.2,1.45);sacks(m,1.6,1.55,0,1,1,1)
def d_grain(m): # mixed grain: every colour
    K=['millet','red','soy','mung','black','sorghum','barley','buck','sesame','perilla'];sacks(m,-1.6,-.85,0,2,1,3);sacks(m,1.2,-.85,0,2,1,2);[osack(m,-2.02+i*.58,-.28,K[(i*3)%10],.25,.44) for i in range(8)];[osack(m,-1.95+i*.57,.33,K[(i*7+1)%10],.24,.34) for i in range(8)]
    matg(m,-2.1,2.1,.66,1.62);[gbask(m,-1.85+i*.52,1.0+.12*(i%2),K[(i*3+5)%10],.22,.15,.012) for i in range(8)];meas(m,-1.1,1.5,'millet',.012,.11);meas(m,.6,1.5,'red',.012,.11);ki(m,1.4,1.55,.012,'soy',-.3,.9)
# ---- greens, roots, fruit
VEG=['#ffffff']
def cabs(m,x0,x1,z0,z1,y,k):grid_(m,proto(cabb,'cabb'),x0,x1,z0,z1,y+.10,.20,k,(.9,1.2),dy=.62)
def rads(m,x0,x1,z0,z1,y,ny):veg_(m,x0,x1,z0,z1,y,'r',ny)
def d_veg(m): # radish, cabbage, scallions, chillies, pumpkins; more on the ground than on the boards
    shade(m,4.3,2.0,1.85,2.25,'mat','#a8905c',-.1);tabl(m,-2.0,.0,-.45,.55,.55);tabl(m,.15,2.05,-.4,.5,.50);rads(m,-1.95,-.95,-.42,.5,.55,4);lk(m,-.45,.02,.85,.62,.55,4);cabs(m,.2,1.2,-.38,.45,.50,2);eg(m,1.62,.05,.75,.78,.50,4)
    matg(m,-2.2,2.2,.65,1.95);heap(m,proto(pumpk,'pumpk'),-1.55,1.2,.48,.42,.01,.27,(.75,1.15),['#c8803a','#b8743a','#8a8a4a','#cc9048'],True);cabs(m,-.95,.35,.75,1.75,.01,3);rads(m,.45,1.45,.72,1.75,.01,4);heap(m,proto(chil,'chil'),1.88,1.05,.36,.16,.01,.062,(.9,1.2),['#a82418','#b8301c','#8c1c14']);garls(m,-1.9,1.9,1.72,.78,.21);[wbask(m,x,2.12,0,1.3) for x in(-.3,1.0)];grid_(m,proto(squa,'squa'),-.50,-.12,1.95,2.3,.06,.085,2,1.,['#7f9a4e','#93a85a']);strew(m,scan('food_ginger_01'),[(1.0+m.rg.normal(0,.10),.08,2.12+m.rg.normal(0,.08)) for _ in range(8)],None,.36)
def d_veg2(m): # farmers' loads tipped out by the road
    matg(m,-2.2,-.1,-.7,.9);matg(m,.05,2.2,-.6,1.0,0,'#b8a068');cabs(m,-2.1,-.6,-.6,.8,.01,4);rads(m,-.55,.35,-.6,.75,.01,5);cr(m,.95,-.15,1.0,.8,.01,4);lk(m,1.75,.1,.75,1.1,.01,4);heap(m,proto(pumpk,'pumpk'),1.0,1.15,.42,.32,.0,.28,(.8,1.25),['#c8803a','#9a8a48','#b8743a'],True);cu(m,-.05,1.05,.8,.6,.01,4);[Go.basket(m,-1.8+i*.62,1.25,.28,.26,0) for i in range(3)];[fill(m,-1.8+i*.62,1.25,.28,.24,*q,34) for i,q in enumerate(((egg,'egg',EGG),(squa,'squa',['#8aa050','#9ab062']),(mush,'mush',['#b89a70','#a08458'])))]
    strew(m,proto(leafp,'leafp'),[(m.rg.uniform(-2.2,2.2),.0,m.rg.uniform(.9,2.0)) for _ in range(40)],lambda i:rotm(m.rg.uniform(0,6.28),m.rg.uniform(-.3,.3)),(.7,1.3),['#8fa552','#a9b566','#c2c288','#7f8f48'])
def d_fruit(m): # pears, persimmons, chestnuts, jujubes, pomegranates
    shade(m,4.2,1.9,1.85,2.2,'cloth','#c8b48c',-.1);tabl(m,-2.0,2.0,-.45,.65,.60);T=.61;pe=scan('food_pears_asian_01',2)
    grid_(m,pe,-1.95,-1.0,-.40,.6,T,.092,4,(1.45,1.75),['#e8c070','#dcb060','#d8a85c'],dy=.72);grid_(m,proto(persim,'persim'),-.95,.05,-.40,.6,T,.080,4,(.92,1.08),['#d8641c','#e07828','#cc5418','#e08c38'],True,.62);heap(m,scan('food_pomegranate_01'),.42,.1,.30,.22,T,.11,(.75,.95),['#e0a890','#f0c0a0']);heap(m,scan('food_apple_01'),1.02,.1,.28,.20,T,.055,(.5,.6),['#e8a080','#f0b890']);heap(m,proto(juj,'juj'),1.62,.1,.32,.18,T,.022,(.9,1.15),['#7a2c18','#8c3820','#a8542c'])
    [Go.basket(m,-1.75+i*.68,1.02,.29,.26,0) for i in range(6)]
    for i in range(6):
        x=-1.75+i*.68;q=i%3
        if q==0:heap(m,proto(chest_,'chest_'),x,1.02,.27,.13,.22,.030,(.95,1.25),['#5a2c16','#6a3a20','#4c2412'])
        elif q==1:heap(m,proto(persim,'persim'),x,1.02,.26,.15,.22,.078,(.9,1.05),['#d8641c','#e07828','#c85a20'],True)
        else:heap(m,pe,x,1.02,.26,.15,.22,.090,(1.4,1.7),['#e8c070','#d8a85c'])
    matg(m,-1.6,1.6,1.38,2.0);heap(m,proto(chest_,'chest_'),-1.0,1.7,.27,.12,.01,.030,(.95,1.25),['#5a2c16','#6a3a20']);heap(m,proto(juj,'juj'),-.3,1.68,.25,.10,.01,.022,(.9,1.15),['#7a2c18','#a8542c','#b88a48']);grid_(m,proto(persim,'persim'),.15,1.45,1.42,1.95,.02,.082,2,(.9,1.05),['#d8641c','#e07828'],True,.62)
    for i in range(16): # dried persimmons on straw cords
        x=-1.9+i*.25;m.tube([[x,1.80,.78],[x,1.18,.80]],.004,RP,4);strew(m,proto(persim,'persim'),[(x,1.74-k*.07,.785) for k in range(8)],lambda _:rotm(0,PI/2),.62,['#8c4a28','#a05a30'],True)
    hangp(m,-2.05,2.05,1.81,.78)
def d_chil(m): # chillies, garlic and gourds laid out to dry on mats
    matg(m,-2.0,-.1,-.7,.8);matg(m,.0,2.0,-.65,.85);P=lambda x0,x1,n:[(m.rg.uniform(x0,x1),.022+m.rg.uniform(0,.02),m.rg.uniform(-.58,.70)) for _ in range(n)];strew(m,proto(chil,'chil'),P(-1.9,-.2,620),lambda i:rotm(m.rg.uniform(0,6.28),m.rg.normal(0,.15)),(.9,1.3),['#a82418','#b8301c','#8c1c14','#c23a20']);strew(m,proto(squa,'squa'),P(.15,1.0,40),lambda i:rotm(m.rg.uniform(0,6.28)),(.8,1.1),['#c8c490','#a8b070']);grid_(m,proto(Nd.gourd if hasattr(Nd,'gourd') else gourd,'gourd'),1.05,1.9,-.5,.6,.02,.27,1,1.,['#d8b878','#c8a868'],True);poles(m,-1.8,1.8,-.85);garls(m,-1.7,1.7,1.72,-.83,.17)
# ---- fish, salt, meat, birds
def d_fish(m): # fresh fish on wet boards, baskets and tubs
    shade(m,4.3,1.9,1.82,2.2,'mat','#8f7a50',-.15);tabl(m,-2.05,2.05,-.55,.55,.55);T=.555;lay(m,-2.0,-.9,-.5,.5,T,CRO,1.05,ny=2);lay(m,-.85,-.05,-.5,.5,T,HER,1.15,ny=2);lay(m,.0,.9,-.5,.5,T,SNP,1.35,.13,.40);lay(m,.95,2.0,-.5,.5,T,MUL,1.1,ny=2)
    [fbask(m,-1.8+i*.62,.95+.08*(i%2),.29,.24,0,c,.46,44) for i,c in enumerate((HER,CRO,MUL,HER,'#c8b8a8',CRO,MUL))]
    for x,c in((-1.5,'#7c8a90'),(.4,'#c4b4a8'),(1.6,'#6f7c80')):m.lathe([(0,.0),(.27,.0),(.33,.24),(.31,.24),(.27,.04),(0,.04)],(PLANK,'#8a6e4c'),18,x,0,1.62);m.lathe([(0,.17),(.30,.17)],(GLAZE,'#38443e'),18,x,0,1.62);strew(m,FI,[(x+m.rg.normal(0,.10),.175,1.62+m.rg.normal(0,.10)) for _ in range(9)],lambda i:rotm(m.rg.uniform(0,6.28),PI/2+m.rg.normal(0,.15)),(.7,1.0),[c])
    hang_(m,-1.9,1.9,1.72,.72,DRY,1.3,.14);hangp(m,-2.1,2.1,1.72,.72);matg(m,-.6,1.05,1.95,2.45,0,'#8a7a58');lay(m,-.55,1.0,2.0,2.4,.03,HER,.95);crate(m,-1.35,2.2,0,.8,.5,.14);lay(m,-1.72,-.98,1.98,2.42,.05,CRO,1.)
def d_dry(m): # salted and dried: croakers by the string, pollack, laver, shrimp paste in jars
    poles(m,-2.0,2.0,-.45,1.95);poles(m,-2.0,2.0,.25,1.80);hang_(m,-1.95,1.95,1.93,-.45,DRY,1.4,.10);[dureum(m,-1.9+i*.32,1.80,.25,9,[CRO,'#a88c54','#c0a468'][i%3]) for i in range(13)];tabl(m,-2.0,.5,.45,1.10,.45);[lay(m,-1.95+i*.82,-1.15+i*.82,.48,1.08,.455,c,.95,ny=4) for i,c in enumerate((DRY,CRO,'#b8a070'))]
    [paste(m,.95+(i%3)*.52,.65+.52*(i//3),.52-.05*(i%2),0,c) for i,c in enumerate(('#8a4a3a','#a0604c','#b8a08c','#7a3a2a','#c0a894','#94503c'))];seaw(m,-1.6,1.45,.01,18);seaw(m,-1.0,1.48,.01,26);seaw(m,-.4,1.45,.01,14);matg(m,-1.9,-.1,1.25,1.75);[fbask(m,.3+i*.6,1.95,.25,.18,0,c,.30,60) for i,c in enumerate(('#d8b0a0','#c4ab7c','#d0a898'))]
def d_salt(m): # salt in sacks and a white heap on a mat
    [osack_s(m,-1.9+i*.62,-.45,.27,.48) for i in range(7)];sacks(m,-1.4,-1.05,0,4,1,2,'#d8cfb4');matg(m,-1.9,1.9,.1,1.35);m.lathe([(.62,0),(.46,.20),(.24,.38),(0,.46)],(EARTH2,[5.6,5.6,5.5]),30,-.9,.01,.72,wob=.05);m.lathe([(.44,0),(.30,.16),(.12,.28),(0,.31)],(EARTH2,[5.4,5.4,5.2]),30,.35,.01,.75,wob=.05);w=(FINE,'#a07a50');m.box(1.1,.01,.55,1.42,.22,.87,w,.006);m.lathe([(.17,0),(.09,.07),(0,.09)],(EARTH2,[5.6,5.6,5.5]),16,1.26,.21,.71);m.push(1.65,.02,.4,.5);m.tube([[0,.03,-.3],[0,.03,.12]],.016,LOG,6);m.box(-.10,.0,.1,.10,.03,.38,(PLANK,'#a08a6c'),.006);m.pop()
def osack_s(m,x,z,r,h):St.openseom(m,x,z,lambda m,x,y,z,r:m.lathe([(r,0),(r*.6,r*.35),(0,r*.5)],(EARTH2,[5.0,5.0,4.8]),22,x,y,z,wob=.04),r*.95,h*m.rg.uniform(.85,1.1))
def paint(q,f): # colour a sculpted part by position
    for p,c in zip(q.p,q.c):c[:,:3]=np.clip(f(p),0,8)
def meat(p): # dark flesh with a skin of fat in streaks
    x,y,z=p.T;n=.5+.5*np.sin(x*31+4*np.sin(y*9)+z*17)*np.sin(y*14+3*np.sin(x*12+z*8));f=np.clip((n-.55)*3,0,1)*(.75-.25*np.sin(z*20))+np.clip((x-.08)*9,0,.8);f=np.clip(f,0,.92)[:,None];return lin('#6e1f1a')*(1-f)*(.75+.5*n[:,None])+lin('#d8bfa0')*f
def cockb(p): # copper body, dark green neck with a white ring
    x,y,z=p.T;b=lin('#8a4a22')*(.55+.7*(np.sin(x*90)*np.sin(y*80+z*60)>-.2))[:,None];g=lin('#16322c');w=lin('#e8e4d8');r=lin('#a02a20');k=lambda c:c[:,None];o=np.where(k(y<-.40),g,b);o=np.where(k((y<-.395)&(y>-.425)),w,o);return np.where(k((y<-.53)&(z>.045)),r,o)
def haun(q): # quarter of beef hung by the hock
    f=lambda P:su(cap(P,(0,-.05,0),(0,-.42,.01),.050,.10),ell(P,(.02,-.66,.02),(.17,.30,.12)),ell(P,(-.05,-.82,0),(.13,.18,.10)),k=.07);sculpt(q,f,(-.28,-1.08,-.2),(.28,.04,.2),.018,(GLAZE,'#ffffff'));paint(q,meat);q.tube([[0,.03,0],[0,-.12,0]],[.022,.026],(HANJI,'#f0e6d4'),7);q.tube([[0,.16,0],[.0,.0,.0]],.008,RP,5)
def ribs(q): # side of ribs
    n=9;Y,V=np.meshgrid(np.linspace(0,-.62,12),np.linspace(-.17,.17,n),indexing='ij');G=np.stack([V,Y,.05*np.cos(V*7)+.006*np.sin(Y*62)],-1);q.grid(G,G[...,:2]*3,(GLAZE,'#7c2a22'),flip=True);q.grid(G-[0,0,.035],G[...,:2]*3,(GLAZE,'#e8d8c0'));[q.tube(np.c_[np.linspace(-.17,.17,7),np.full(7,-.05-i*.075),.056*np.cos(np.linspace(-.17,.17,7)*7)],.011,(HANJI,'#f2e8d8'),5) for i in range(8)]
def d_beef(m): # licensed beef seller: quarters and ribs hung, a block, offal in tubs
    poles(m,-1.8,1.8,-.2,2.05);rg=m.rg;strew(m,proto(haun,'haun'),[(-1.6+i*.55,1.9,-.2) for i in range(4)],lambda i:rotm(rg.uniform(-.6,.6)),(.92,1.08),['#ffffff','#e8dcd8','#d8c4c0']);strew(m,proto(ribs,'ribs'),[(.75+i*.46,1.92,-.2) for i in range(3)],lambda i:rotm(rg.uniform(-.4,.4)),1.);tabl(m,-1.7,.6,.35,1.0,.66)
    for i in range(9):x=-1.55+i*.24;m.push(x,.665,.55+.16*(i%2),rg.uniform(-.5,.5));m.box(-.10,0,-.14,.10,rg.uniform(.05,.10),.14,(GLAZE,rg.choice(['#6a1f1a','#7c2a22','#581814'])),.03,.06);m.box(-.10,.0,-.145,.10,.04,-.12,(GLAZE,'#e8d4bc'),.012,.1);m.pop()
    m.lathe([(0,0),(.30,0),(.28,.55),(0,.55)],(BEAM,'#8a7252'),18,1.2,0,.7);m.push(1.2,.555,.7,.5);m.box(-.05,.0,-.02,.17,.012,.09,(BRONZE,'#8a8680'),.002);m.tube([[.17,.01,.03],[.32,.02,.03]],.014,LOG,6);m.box(-.2,.0,-.2,-.04,.07,.02,(GLAZE,'#6a1f1a'),.02,.06);m.pop();[m.lathe([(0,.0),(.24,.0),(.29,.22),(.27,.22),(.23,.04),(0,.04)],(PLANK,'#8a6e4c'),16,-.9+i*.75,0,1.45) for i in range(3)]
    [strew(m,proto(offal,'offal'),[(-.9+i*.75+rg.normal(0,.08),.16,1.45+rg.normal(0,.08)) for _ in range(9)],None,(.8,1.2),['#6c2c26','#a08070','#804038']) for i in range(3)]
def offal(q):sculpt(q,lambda P:ell(P,(0,0,0),(.08,.05,.06))+.010*np.sin(P[...,0]*70)*np.sin(P[...,2]*60),(-.11,-.08,-.09),(.11,.08,.09),.016,(GLAZE,'#ffffff'))
def pheas(q): # cock pheasant hung by the feet
    f=lambda P:su(ell(P,(0,-.26,0),(.078,.15,.072)),cap(P,(0,-.36,.01),(0,-.52,.03),.036,.022),ell(P,(0,-.55,.035),(.026,.034,.026)),k=.05);sculpt(q,f,(-.11,-.62,-.11),(.11,-.08,.11),.010,(CLOTH,'#ffffff'));paint(q,cockb);q.box(-.022,-.545,.03,.022,-.505,.05,(CLOTH,'#d0d0d0'),.004) if 0 else None
    for i in range(7):a=(i-3)*.05;q.add(np.array([[a*.4-.010,-.14,-.03],[a*.4+.010,-.14,-.03],[a+.006,.36-abs(i-3)*.05,-.05],[a-.006,.36-abs(i-3)*.05,-.05]]),np.tile([0,0,1.],(4,1)),np.array([[0,0],[.05,0],[.05,1],[0,1]]),[[0,1,2],[0,2,3]],(CLOTH,'#c8a070'))
    [q.tube([[s*.03,-.12,0],[s*.015,.06,0]],.007,(GLAZE,'#8a7a68'),5) for s in(1,-1)]
def d_bird(m): # pheasants in rows, hens under basket cages, eggs packed in straw
    poles(m,-2.0,.2,-.4,1.75);poles(m,-2.0,.2,.15,1.62);rg=m.rg;[strew(m,proto(pheas,'pheas'),[(-1.88+i*.19,h-.10,z) for i in range(11)],lambda i:rotm(rg.uniform(-.7,.7)),(.92,1.08),['#ffffff','#e8d8c8','#c8b8a8']) for z,h in((-.4,1.75),(.15,1.62))]
    tabl(m,-2.0,.1,.45,1.05,.45);[eggr(m,-1.85+i*.155,.75,.455+.075*(i%2)*0) for i in range(12)];[eggr(m,-1.78+i*.155,.75,.52) for i in range(11)]
    for x,z,r in((.95,-.3,.50),(1.75,.45,.46),(.75,.75,.44),(-.3,1.55,.42)):cage(m,x,z,r)
    [Go.basket(m,x,1.5,.27,.2,0) for x in(-1.6,-1.0)];[heap(m,proto(eggh,'eggh'),x,1.5,.25,.09,.17,.050,(.95,1.1),['#d8b898','#e4ccb0','#c8a484']) for x in(-1.6,-1.0)];strew(m,proto(strawp,'strawp'),[(rg.uniform(.2,2.2),.005,rg.uniform(-.7,1.3)) for _ in range(120)],lambda i:rotm(rg.uniform(0,6.28)),(.7,1.3),STR)
def eggr(m,x,z,y): # ten eggs in a straw sleeve
    m.tube([[x,y+.028,z-.30],[x,y+.032,z],[x,y+.028,z+.30]],[.012,.036,.012],(MAT,'#c8b078'),8,seg=.08);strew(m,proto(eggh,'eggh'),[(x,y+.034,z-.21+k*.047) for k in range(10)],lambda i:rotm(0,PI/2),.95,['#e0c8ac','#d0ac88'])
def cage(m,x,z,r,n=None):
    for i in range(18):a=i*PI/9;c,s=math.cos(a),math.sin(a);m.tube([[x+c*r,0,z+s*r],[x+c*r*.98,.24,z+s*r*.98],[x+c*r*.7,.46,z+s*r*.7],[x+c*.12,.57,z+s*.12]],.008,(MAT,'#c8b078'),4)
    for y,q in((.02,1.),(.13,1.),(.24,.98),(.35,.87),(.46,.7),(.56,.24)):m.tube([[x+math.cos(t)*r*q,y,z+math.sin(t)*r*q] for t in np.linspace(0,2*PI,19)],.009,(MAT,'#b89c64'),4,cap=False)
    k=n or(4 if r>.45 else 3);rows_(m,proto(hen,'hen'),[(x+math.cos(i*2.1)*r*.45,0,z+math.sin(i*2.1)*r*.45) for i in range(k)],[rotm(i*2.1+x)*m.rg.uniform(.85,1.05) for i in range(k)],['#8a4c2c','#d8ccb4','#2e2420','#b87a44'][:k]);m.solid(x-r*.8,z-r*.8,x+r*.8,z+r*.8,-.3,.6)
# ---- cooked food
def hearthc(m,x,z,r=.36,liq='#a07a4c'): # clay hearth out of doors with a cauldron on it, embers, soot
    m.lathe([(r*1.35,0),(r*1.42,.12),(r*1.30,.40),(r*1.12,.50),(r*.98,.50)],(EARTHW,'#7c6852'),22,x,0,z,wob=.03);m.push(x,0,z);m.box(-.15,.0,r*1.18,.15,.24,r*1.45,(STONE,'#14100c'),.03);m.lathe([(.13,.0),(.08,.05),(0,.06)],(GLOW,'#ff8a3a'),10,0,.02,r*1.30,wob=.2);m.pop();cald(m,x,z,r,.36);y=.36+r*.66;m.lathe([(0,y),(r*.93,y)],(GLAZE,liq),20,x,0,z) if liq else None;m.solid(x-r*1.3,z-r*1.3,x+r*1.3,z+r*1.3,-.3,.7);m.lamps.append([x,.25,z+r*1.6,14.])
def bowlf(m,x,z,y,c='#d8dcd4',f='#efe8d6',r=.085):m.lathe([(r*.45,0),(r*.5,.012),(r*.8,.035),(r,.062),(r*.97,.062),(r*.72,.035),(0,.018)],(GLAZE,c),16,x,y,z);m.lathe([(r*.86,.050),(r*.5,.062),(0,.068)],(CLOTH,f),12,x,y,z)
def ricec(m,x,z,y,w,d,n,cols):
    for k in range(n):m.box(x-w/2+m.rg.normal(0,.004),y+k*.062,z-d/2,x+w/2+m.rg.normal(0,.004),y+k*.062+.045,z+d/2,(HANJI,cols[k%len(cols)]),.012,.2);m.box(x-w/2+.006,y+k*.062+.045,z-d/2+.006,x+w/2-.006,y+k*.062+.062,z+d/2-.006,(EARTH2,[1.0,.42,.32] if k%2==0 else [3.6,2.6,1.2]),.004,.2)
def d_cake(m): # rice cakes: steamer on the cauldron, slabs on boards, balls in bowls
    hut_(m,3.8,2.2);hearthc(m,-1.35,-.35,.34,None);m.lathe([(.24,0),(.27,.05),(.36,.34),(.38,.36),(.34,.36),(.31,.33),(0,.31)],(GLAZE,'#8a5a38'),22,-1.35,.62,-.35);m.lathe([(.30,.30),(.15,.35),(0,.36)],(HANJI,'#efe6d4'),16,-1.35,.62,-.35);tabl(m,-.6,1.7,-.3,.5,.60);T=.61;ricec(m,-.30,.1,T,.42,.60,3,['#efe8d8','#e8dcc4']);ricec(m,.22,.1,T,.42,.60,4,['#e4c8c0','#efe8d8']);[bowlf(m,.65+(i%3)*.2,-.12+(i//3)*.2,T,'#d8dcd4',['#efe8d8','#8f9a5c','#c89a8c'][i%3]) for i in range(9)]
    for i in range(5):m.push(1.42,T+.03+.034*i,.1,m.rg.normal(0,.04));m.tube([[-.17,0,0],[.17,0,0]],.024,(HANJI,'#f0ece0'),8) if 0 else m.box(-.17,0,-.26,.17,.032,.26,(HANJI,['#f0ece0','#dfe2c8','#ecd8cc'][i%3]),.012,.2);m.pop()
    bench(m,-.9,1.7,1.05,1.40,.30);[bowls(m,-.7+i*.24,1.2,.30,2+i%4) for i in range(5)];[bowlf(m,.6+i*.22,1.2,.30,'#cdd4cc','#a06a4c') for i in range(5)];[Go.jar(m,-1.6+i*.52,.75,.55-.06*i,0) for i in range(2)];TWB(m,[(-1.5,.17,-.95)],[rotm(PI/2)])
def d_soup(m): # soup kitchen: big cauldrons, bowls, low tables on mats, jars of rice beer
    hut_(m,4.0,2.6,1.85,'#8f7a4e');hearthc(m,-1.45,-.35,.42,'#a8845a');hearthc(m,-.35,-.40,.36,'#c8b088');[Go.jar(m,.45+i*.58,-.85,.80-.06*i,0) for i in range(3)];tabl(m,.3,1.85,-.35,.15,.62);[bowls(m,.45+i*.2,-.15,.62,3+(i*5)%5) for i in range(5)];[bowlf(m,1.45+(i%2)*.2,-.22+(i//2)*.2,.62,'#d8dcd4','#efe8d6') for i in range(4)];m.push(-1.45,.80,-.35,.6,.5);m.tube([[0,0,0],[0,.0,.55]],.012,LOG,5);m.pop()
    matg(m,-1.9,1.9,.45,2.1)
    for x,z in((-1.15,1.2),(.15,1.3),(1.35,1.2)):Hs.soban(m,x,z,.02,m.rg.uniform(-.3,.3));bowlf(m,x+.36,z+.2,.02,'#b08a58','#c8a888')
    TWB(m,[(-1.7,.17,-1.0),(-1.0,.17,-1.05)],[rotm(PI/2),rotm(PI/2,0,1)]);wbask(m,1.7,.35,.02)
def d_grid(m): # pancakes on an upturned iron lid, skewers, bean curd, sprouts, noodles
    shade(m,3.9,2.0,1.80,2.15,'cloth','#a89470',-.1);m.lathe([(.30,0),(.33,.10),(.30,.32),(.22,.34)],(EARTHW,'#7a6652'),18,-1.35,0,-.1);m.lathe([(.38,.34),(.30,.385),(.12,.41),(0,.415)],(BRONZE,'#2c2826'),22,-1.35,0,-.1);[m.lathe([(.09,0),(.085,.010),(0,.012)],(CLOTH,c),12,-1.35+dx,.405,-.1+dz,wob=.06) for dx,dz,c in((-.09,.0,'#c89a4c'),(.10,.05,'#d0a858'),(.0,-.11,'#b88438'))];m.lamps.append([-1.35,.2,.3,10.])
    tabl(m,-.75,1.75,-.35,.55,.60);T=.61;[m.lathe([(.11,0),(.108,.012),(0,.014)],(CLOTH,['#c89a4c','#d0a858','#b88438'][k%3]),14,-.5,T+k*.013,.1,wob=.05) for k in range(12)]
    for i in range(3):
        for j in range(4):[m.box(-.22+i*.15,T+q*.075,-.25+j*.17,-.22+i*.15+.14,T+q*.075+.07,-.25+j*.17+.16,(GLAZE,'#eae2cc'),.010,.2) for q in range(2 if (i+j)%3 else 1)]
    Go.basket(m,.55,.1,.24,.14,T);strew(m,proto(sprout,'sprout'),[(.55+m.rg.normal(0,.09),T+.15+m.rg.uniform(0,.05),.1+m.rg.normal(0,.09)) for _ in range(140)],None,1.,['#ece4c0','#e4dcae']);[nood(m,1.0+(i%3)*.24,-.1+(i//3)*.26,T) for i in range(6)]
    [paste(m,-1.0+i*.58,1.0,.45,0,c) for i,c in enumerate(('#5a2a1e','#8a3a24','#d8d0b8','#6a4a34'))];wbask(m,1.35,1.05);heap(m,proto(mush,'mush'),1.35,1.05,.20,.08,.06,.055,(.8,1.2),['#b89a70','#a08458']);bench(m,-1.8,-.9,.55,.85,.25);bowls(m,-1.6,.7,.25,5);bowls(m,-1.2,.7,.25,3)
def sprout(q):q.tube([[0,0,-.035],[.004,.004,0],[0,0,.03]],.0022,(GLAZE,'#ffffff'),3,cap=False);q.lathe([(0,0),(.005,.003),(0,.008)],(GLAZE,'#e0c050'),5,0,-.003,.034)
def nood(m,x,z,y):[m.tube([[x+math.cos(t)*(.03+.045*(t/38)),y+.02+.02*math.sin(t*3+k)+.012*k,z+math.sin(t)*(.03+.045*(t/38))] for t in np.linspace(0,38,60)],.0042,(HANJI,'#e8dcc0'),4,cap=False) for k in range(3)]
def d_candy(m): # candy seller's tray, puffed rice, honey cakes
    tabl(m,-1.0,1.0,-.35,.45,.55);Go.tray(m,-.95,-.1,-.3,.4,.555,.06);[m.tube([[-.88+i*.05,.60+.03*j,-.25],[-.88+i*.05+m.rg.normal(0,.006),.60+.03*j,.33]],.017,(HANJI,m.rg.choice(['#ece0c4','#e0d0ac','#d8c49c'])),7) for i in range(15) for j in range(2)];grid_(m,proto(yak,'yak'),.0,.95,-.3,.4,.56,.075,3,1.,['#8a4c20','#a0602c'],True,.36);Go.basket(m,-.7,.85,.28,.24,0);heap(m,proto(yak,'yak'),-.7,.85,.25,.12,.2,.07,.9,['#e8d8b0','#dcc890'],True);Go.basket(m,.1,.88,.26,.22,0);heap(m,proto(juj,'juj'),.1,.88,.24,.09,.18,.022,1.,['#7a2c18','#a8542c']);[paste(m,.75,.9,.36,0,'#8a5a20')]
def yak(q):q.lathe([(.028,0),(.032,.008),(.028,.020),(.010,.018),(0,.016)],(GLAZE,'#ffffff'),8)
# ---- wares
def d_pot(m): # brown jars of every size stacked and tied, white bowls in straw
    rg=m.rg
    for i,(x,z,h) in enumerate([(-1.95+.62*k,-.65,.86-.04*(k%3)) for k in range(7)]+[(-1.9+.56*k,.0,.64-.05*(k%2)) for k in range(7)]+[(-1.85+.44*k,.52,.44-.03*(k%3)) for k in range(6)]):Go.jar(m,x,z,h,0,(GLAZE,rg.choice(['#4a2c1a','#5a3820','#3c2416','#684428'])),lid=rg.random()<.45)
    [m.lathe([(.12,0),(.20,.03),(.27,.15),(.285,.155),(.29,.18),(.27,.185),(.18,.06),(0,.05)][::-1] if 0 else [(.29,0),(.30,.02),(.275,.035),(.21,.145),(.13,.165),(0,.165)],(GLAZE,rg.choice(['#4a2c1a','#5a3820','#6a4428'])),24,2.02+.02*rg.normal(),.05*k,-.1,wob=.015) for k in range(6)];matg(m,-2.0,2.1,.95,1.95)
    for i in range(30):x=-1.8+(i%10)*.22;z=1.15+(i//10)*.27;bowls(m,x,z,.012,2+(i*7)%6,.080+.02*(i%3==0),['#d8dcd4','#cdd4cc','#e4e2d6','#b8c0b0'][i%4])
    for i in range(6): # bowls packed in straw rope
        if i>2:m.push(.75+(i%3)*.45,.095,1.36+.21,.04);m.tube([[-.19,0,0],[.19,0,0]],.085,(GLAZE,'#c8ccba'),12);[m.tube([[x,math.cos(t)*.094,math.sin(t)*.094] for t in np.linspace(0,2*PI,13)],.013,(MAT,'#c0a468'),4,cap=False) for x in np.linspace(-.18,.18,7)];m.pop()
        m.push(.75+(i%3)*.45,.095+(i//3)*.155,1.36+.115*(i//3)*1.0+.0,.04);[m.lathe([(.05,0),(.09,.035),(.085,.035),(0,.01)],(GLAZE,'#dcdcd0'),12,0,0,0) or 0 for _ in()];m.tube([[-.19,0,0],[.19,0,0]],.085,(GLAZE,'#d4d8cc'),12);[m.tube([[x,math.cos(t)*.094,math.sin(t)*.094] for t in np.linspace(0,2*PI,13)],.013,(MAT,'#c0a468'),4,cap=False) for x in np.linspace(-.18,.18,7)];m.pop()
    strew(m,proto(sherd,'sherd'),[(rg.uniform(-2.2,2.2),.0,rg.uniform(1.9,2.4)) for _ in range(18)],lambda i:rotm(rg.uniform(0,6.28)),(.6,1.3),['#4a2c1a','#d8dcd4','#5a3820'])
def d_brass(m): # brassware: bowls, basins, spoons and chopsticks in bundles
    tabl(m,-2.0,2.0,-.5,.7,.58);T=.585;b=(BRONZE,[3.6,2.7,1.25]);rg=m.rg
    def bw(x,z,r,n,h=.55):[m.lathe([(r*.5,0),(r*.58,.012),(r*.96,r*h*.7),(r,r*h),(r*.95,r*h),(r*.86,r*h*.6),(0,.02)],b,18,x+rg.normal(0,.003),T+k*r*.30,z) for k in range(n)]
    [bw(-1.8+i*.30,-.28,.115+.02*(i%3),2+i%4) for i in range(13)];[bw(-1.85+i*.26,.10,.095,3+(i*3)%5) for i in range(8)]
    for i in range(9):r=.085;x=.35+(i%5)*.24;z=.08+(i//5)*.24;bw(x,z,r,1,.9);m.lathe([(r*1.02,.0),(r*.9,.03),(r*.4,.05),(.012,.052),(.016,.07),(0,.075)],b,16,x,T+r*.9,z)
    for i in range(16):m.push(-1.85+i*.115,T+.008,.50,rg.normal(0,.05));[m.tube([[k*.008-.012,.004*(k%2),-.10],[k*.008-.012,.004*(k%2),.10]],.0035,b,4) for k in range(4)];m.lathe([(0,0),(.02,.003),(.023,.008)],b,10,0,0,.115);m.pop()
    [cald(m,-1.6+i*.72,1.15+.1*(i%2),.30-.03*(i%3),0) for i in range(6)];matg(m,-2.0,2.0,.8,1.6)
def d_iron(m): # ironmonger: cauldrons, sickles, hoes, knives, nails, horseshoes, locks
    poles(m,-2.0,2.0,-.55,1.9);tools(m,-1.9,1.9,1.88,-.53,.16);[cald(m,-1.75+i*.78,-.15,.36-.04*(i%3),0) for i in range(6)];[cald(m,-1.4+i*.80,-.12,.28,.30) for i in range(4)];tabl(m,-2.0,2.0,.45,1.15,.48);irons(m,-1.85,1.85,.62,.485);irons(m,-1.75,1.8,.92,.485);matg(m,-1.9,1.9,1.3,1.95);irons(m,-1.7,.2,1.6,.02);[m.lathe([(.16,0),(.12,.06),(0,.09)],(BRONZE,'#4a4642'),12,.6+i*.42,.014,1.62,wob=.1) for i in range(3)]
def broom(q):q.tube([[0,0,0],[0,.55,0]],.013,(FINE,'#c0a070'),6);r=np.random.default_rng(3);[q.tube([[r.normal(0,.008),.55,r.normal(0,.008)],[r.normal(0,.06),.98+r.uniform(-.05,.08),r.normal(0,.035)]],[.004,.0015],(MAT,'#c8ac70'),3,cap=False) for _ in range(40)];q.tube([[-.0,.52,0],[0,.60,0]],.022,RP,7)
def d_straw(m): # straw and bush-clover work: shoes, mats, rope, brooms, baskets
    poles(m,-2.0,2.0,-.4,1.80);rg=m.rg;P=[(-1.9+i*.13,1.70-k*.16,-.36) for i in range(30) for k in range(4)];strew(m,proto(shoe,'jipsin'),P,lambda i:rotm(rg.normal(0,.2),-PI/2+rg.normal(0,.1)),(.95,1.05),['#d2b87c','#c4a868','#dcc68e']);shoes(m,-1.95,.1,.35,.02,3);matg(m,-2.0,.15,.15,1.15);[(m.push(.55+.21*(i%5),0,.05+.2*(i//5),0,rg.normal(-.10,.03),rg.normal(0,.05)),m.tube([[0,0,0],[0,1.25+.1*(i%3),0]],.085,(MAT,rg.choice(['#d8c08a','#c8ac74','#b89c68'])),12),m.pop()) for i in range(12)]
    [coil(m,.55+i*.46,.75,0,.20,6+i%3) for i in range(4)];[Go.basket(m,-1.7+(i%6)*.62,1.55+.0*i,.27-.006*k,.22,.075*k) for i in range(6) for k in range(2+i%3)];strew(m,proto(broom,'broom'),[(1.75+.05*(i%4),0,-.15+.09*i) for i in range(9)],lambda i:rotm(rg.uniform(0,6),0,.0),1.);[ki(m,-1.5+i*.75,1.15+.0,.02+.03*i,None,rg.normal(0,.2)) for i in range(4)];wbask(m,1.9,1.25);wbask(m,1.9,1.25,.10)
def d_mat(m):d_straw(m)
def hatg(q): # horsehair hat on its box
    q.lathe([(0,.135),(.055,.135),(.058,.13),(.075,.004),(.075,.004),(.215,-.004),(.217,.0),(.215,.002),(.078,.010)],(STONE,'#ffffff'),26)
def d_hat(m): # hats, headbands, combs, fans, pipes, needles, cords, ink and brushes
    shade(m,4.0,1.8,1.85,2.2,'cloth','#b4a284',-.1);tabl(m,-1.95,1.95,-.45,.65,.60);T=.605;rg=m.rg
    for i in range(5):m.lathe([(.15,0),(.15,.16),(0,.16)],(HANJI,'#c8a878'),16,-1.7+i*.46,T,-.2);m.scatter(proto(hatg,'hatg'),[rotm(0)],[(-1.7+i*.46,T+.165,-.2)],.1,cols=[lin('#1c1a1a')])
    [Go.pipe(m,.65,T+.012*(i%3),-.38+i*.05,0) for i in range(11)]
    for i in range(22):m.push(-1.80+(i%11)*.16,T,.17+.15*(i//11),rg.normal(0,.08));m.box(-.055,0,-.035,.055,.010,.035,(FINE,rg.choice(['#7a3c1c','#a0622c','#5a2c18'])),.004,.05);m.pop()
    for i in range(7):m.push(.15+i*.24,T+.004,.42,rg.normal(0,.2));m.poly([(0,0)]+[(math.sin(a)*.20,math.cos(a)*.20) for a in np.linspace(.75,-.75,9)],.004,(HANJI,rg.choice(['#e8dcc0','#c8504a','#e0d0b0'])),0) if 0 else [m.box(-.006+k*.012,k*.001,-.13,.004+k*.012,.004+k*.001,.13,(FINE,'#c8a468'),.001,.3) for k in range(3)];m.pop()
    hangp(m,-1.95,1.95,1.72,.75);[m.tube([[-1.85+i*.11,1.71,.75],[-1.85+i*.11+.01,1.18+rg.uniform(-.1,.1),.76]],.006,(CLOTH,rg.choice(['#a82c34','#2c4a7c','#d8b040','#3c6a4c','#e8e0d0','#6a3a6c'])),4) for i in range(34)]
    matg(m,-1.9,1.9,.95,1.75);shoes(m,-1.8,-.2,1.15,.02,2);[bowls(m,.1+i*.2,1.2,.02,2+i%3,.05,'#e0ddd0') for i in range(5)];wbask(m,1.45,1.35,.02);grid_(m,proto(roll_,'roll_'),1.25,1.65,1.2,1.5,.10,.06,2,1.,['#a82c34','#2c4a7c','#d8b040','#e8e0d0'])
def roll_(q):q.lathe([(0,0),(.02,0),(.02,.045),(0,.045)],(CLOTH,'#ffffff'),8)
CT=dict(cot=['#ece6d6','#e2d8c0','#f0ece0','#d8ccb0'],col=['#8fa0b8','#5c7a9c','#b8c4a0','#c8a0a0','#e0d0a0','#ece6d6'],silk=['#a8343c','#3c5c88','#d8b85a','#4f7a5a','#8a5a8c','#e8dcc0','#2c3a5c','#c8784a'])
def cloth_(kind):
    def f(m):
        shade(m,4.4,1.9,1.90,2.25,'cloth','#cfc0a0',-.2);tabl(m,-2.1,2.1,-.55,.60,.62);T=.625;C=CT[kind];Go.stacks(m,-2.0,2.0,-.36,T,C,hi=(5,10));Go.stacks(m,-2.0,2.0,-.05,T,C,hi=(4,8));Go.stacks(m,-2.0,2.0,.28,T,C,hi=(1,5));Go.onrail(m,-1.95,1.95,1.74,.70,C,.85)
        P=[(-1.9+i*.42,T+.05,.50) for i in range(9)];strew(m,proto(Go.roll,'roll'),P,lambda i:rotm(m.rg.normal(0,.1)),1.,C);bench(m,-1.9,1.2,.95,1.30,.28);Go.stacks(m,-1.8,1.1,1.12,.28,C,hi=(2,5));Go.basket(m,1.65,1.15,.27,.24,0);strew(m,proto(Go.roll,'roll'),[(1.65+m.rg.normal(0,.05),.24+.02*k,1.15+m.rg.normal(0,.08)) for k in range(7)],None,.8,C)
    return f
d_cot=cloth_('cot');d_col=cloth_('col');d_silk=cloth_('silk')
def d_paper(m): # paper by the quire, rolls, brushes, ink
    shade(m,4.2,1.8,1.9,2.2,'cloth','#c4b494',-.1);tabl(m,-2.0,2.0,-.45,.65,.60);T=.605;rg=m.rg;P=proto(Go.paperst,'paperst');strew(m,P,[(-1.65+.58*i,T+.084*k,-.2) for i in range(6) for k in range(3+(i*2)%4)],lambda i:rotm(rg.normal(0,.04)),1.,['#f0e8d4','#e4d8bc','#e8dcc8','#d8cca8','#c8d0c0']);strew(m,proto(Go.prollf,'prollf'),[(-1.8+.075*i+.03*(k%2),T+.035+.06*k,.32) for k in range(3) for i in range(24-k)],lambda i:rotm(0),1.,['#efe6d0','#e4d8bc','#d8cca8']);[m.tube([[.35+.05*i,T+.01,.12],[.35+.05*i,T+.01,.38]],.006,(FINE,'#b88a4c'),5) for i in range(22)]
    bench(m,-1.9,1.9,1.0,1.42,.30);strew(m,P,[(-1.55+.60*i,.30+.084*k,1.2) for i in range(6) for k in range(1+(i*3)%4)],lambda i:rotm(rg.normal(0,.06)),.95,['#f0e8d4','#e4d8bc','#d0c4a0'])
def d_tob(m): # tobacco leaf hung and cut, pipes
    poles(m,-1.9,1.9,-.45,1.95);poles(m,-1.9,1.9,.1,1.85);leaves(m,-1.85,1.85,1.94,-.45,.05);leaves(m,-1.85,1.85,1.84,.1,.05);tabl(m,-1.9,1.9,.35,1.05,.50);T=.505
    [m.lathe([(.21,0),(.19,.06),(.10,.15),(0,.18)],(CLOTH,c),14,-1.6+i*.52,T,.68,wob=.1) for i,c in enumerate(('#a8742e','#8a5a24','#b8863c','#9a6a30'))];[Go.pipe(m,.55,T+.012*(i%3),.42+i*.052,0) for i in range(11)];matg(m,-1.9,1.9,1.2,1.85)
    for k in range(14):m.push(-1.6+(k%7)*.52,.02+.11*(k//7),1.5,m.rg.normal(0,.1));m.box(-.21,0,-.13,.21,.10,.13,(CLOTH,m.rg.choice(['#8a5a2c','#96642e','#7c4e26'])),.03,.12);[m.tube([[x,-.0,-.135],[x,.105,-.135],[x,.105,.135],[x,0,.135]],.006,RP,4,cap=False) for x in(-.1,.1)];m.pop()
def d_wood(m): # firewood, brushwood, charcoal in sacks
    rg=m.rg;TWB(m,[(-1.6+i*.46+.23*(j%2),.21+.36*j,-.1) for j in range(4) for i in range(5-j)],[rotm(rg.normal(0,.03),0,rg.uniform(0,6)) for j in range(4) for i in range(5-j)]);Hs.firewood(m,1.35,-.35,1.9,1.15);A=scan('dry_branches_medium_01',0);B=scan('dry_branches_medium_01',1);strew(m,A,[(.4+i*.33,.02+.05*(i%3),.62+.1*(i%2)) for i in range(6)],lambda i:rotm(PI/2*0+rg.normal(0,.3)),(.7,.95),['#d8c8b0'],True);strew(m,B,[(rg.uniform(.3,2.1),.02,rg.uniform(.4,1.2)) for i in range(8)],lambda i:rotm(rg.uniform(0,6.28)),(.7,1.),['#d8c8b0'],True)
    for i in range(5):
        x=-1.8+i*.52;St.openseom(m,x,.95,None,.20,.50+.05*(i%2));strew(m,proto(coalp,'coalp'),[(x+rg.normal(0,.075),.46+rg.uniform(0,.08),.95+rg.normal(0,.075)) for _ in range(46)],None,(.8,1.3),['#241f1c','#1a1614'])
    [strew(m,scan('bark_debris_01',k),[(rg.uniform(-2,2.2),.0,rg.uniform(.6,1.6)) for _ in range(3)],lambda i:rotm(rg.uniform(0,6.28)),(.35,.6),['#c8b8a0'],True) for k in range(3)]
def coalp(q):q.tube([[0,0,-.05],[.004,.003,.05]],[.022,.019],(STONE,'#ffffff'),6)
def TWB(m,P,M):
    if len(P):m.scatter(proto(Dd.twb,'twb'),np.array(M),np.array(P,float),tint=.12,cols=[lin(c) for c in m.rg.choice(['#8a7252','#7a6248','#98805c'],len(P))])
def d_wine(m): # rice beer and soy sauce: jars, ladles, gourd dippers, a bench for drinkers
    hut_(m,3.8,2.3,1.8);[Go.jar(m,-1.5+i*.68,-.55,.92-.05*(i%3),0,lid=i%2) for i in range(5)];tabl(m,-1.7,1.7,.15,.62,.66);T=.665;[bowls(m,-1.5+i*.23,.36,T,2+(i*3)%5,.085,['#d8dcd4','#b08a58'][i%2]) for i in range(8)];[m.lathe([(0,.0),(.09,.0),(.14,.11),(.12,.21),(.05,.28),(.045,.32),(.06,.34),(0,.34)],(GLAZE,c),16,.55+i*.32,T,.38) for i,c in enumerate(('#4a2c1a','#d8dcd4','#5a3820'))];bench(m,-1.6,1.6,1.15,1.45,.38);[bowlf(m,-1.1+i*.7,1.28,.38,'#d8dcd4','#d8d0b4') for i in range(4)];grid_(m,proto(gourd,'gourd'),1.35,1.9,.8,1.1,.0,.24,1,.9,['#d8b878'],True)
# ---- small loads that spill into the road
def s_mix(m,k): # one seller's basket-loads
    rg=m.rg;matg(m,-.75,.75,-.45,.5)
    if k==0:cabs(m,-.7,.05,-.4,.4,.01,2);lk(m,.4,.0,.6,.6,.01,3)
    if k==1:[Go.basket(m,-.45+i*.45,.0,.20,.16,.012) for i in range(3)];heap(m,proto(chest_,'chest_'),-.45,0,.19,.08,.14,.03,1.1,['#5a2c16','#6a3a20']);heap(m,proto(juj,'juj'),0,0,.19,.08,.14,.022,1.,['#7a2c18','#a8542c']);heap(m,proto(eggh,'eggh'),.45,0,.18,.06,.14,.05,1.,['#d8b898','#e4ccb0'])
    if k==2:fbask(m,-.4,0,.26,.2,.012,CRO,.44,36);fbask(m,.25,.05,.26,.2,.012,HER,.40,40);lay(m,-.6,.6,.28,.55,.03,MUL,.8)
    if k==3:shoes(m,-.7,.7,-.35,.02,3);coil(m,-.9,.2,0)
    if k==4:[bowls(m,-.6+i*.2,-.2+.25*(i%2),.012,3+i%4,.08,['#d8dcd4','#b8c0b0'][i%2]) for i in range(7)];[Go.jar(m,-.5+i*.4,.42,.30,0) for i in range(3)]
    if k==5:grid_(m,scan('food_pears_asian_01',1),-.65,.65,-.4,.4,.02,.095,3,(1.4,1.7),['#e8c070','#d8a85c'],dy=.72)
    if k==6:rads(m,-.7,.7,-.45,.45,.01,4)
    if k==7:TWB(m,[(-.35,.2,0),(.15,.2,0),(-.1,.55,0)],[rotm(0),rotm(.05,0,2),rotm(0,0,4)])
def x_crate(m): # empty baskets, ropes, straw sacks and boards left by the wall
    rg=m.rg;[Go.basket(m,-.7,-.1,.30-.004*k,.26,.09*k) for k in range(5)];Go.basket(m,-.1,.15,.27,.22);coil(m,.5,.2,0,.2,5);sacks(m,.75,-.35,0,1,1,2);[m.push(-.2+i*.07,0,-.42,0,-.22+rg.normal(0,.03)) or m.box(-.09,0,-.015,.09,1.5+.2*(i%2),.015,(PLANK,'#8a7456'),.005,.6) or m.pop() for i in range(3)];strew(m,proto(broom,'broom'),[(1.2,0,-.35)],lambda i:rotm(0,-.18),1.);m.tube([[-1.2,.0,-.1],[-1.05,1.7,-.45]],.03,LOG,7)
# ---- dirt: patches about 3 m across, to lie on the ground
def ground_(m,n,R):return [(R*math.sqrt(m.rg.random())*math.cos(a),0.,R*math.sqrt(m.rg.random())*math.sin(a)) for a in m.rg.uniform(0,6.28,n)]
def ash(m): # basketfuls tipped out one beside the other, washed flat at the foot; charred ends sticking out
    rg=m.rg;C=[(0,0,.42,.15),(.42,.16,.34,.11),(-.30,.30,.30,.09),(.14,-.36,.27,.08),(-.42,-.14,.24,.06)];n=57;q=np.linspace(-1.15,1.15,n);X,Z=np.meshgrid(q,q,indexing='ij');X=X+rg.normal(0,.008,X.shape);Z=Z+rg.normal(0,.008,Z.shape)
    H=lambda x,z:np.max([h*np.clip(1-((x-a)**2+(z-b)**2)/r/r/1.6,0,None)**1.35 for a,b,r,h in C],0)*(1+.16*np.sin(x*17+z*9)+.12*np.sin(z*23-x*7))
    Y=H(X,Z)+rg.normal(0,.0035,X.shape);Y=np.where(H(X,Z)<.006,-.04,Y-.004);m.grid(np.stack([X,Y,Z],-1),np.stack([X,Z],-1)*.8,(EARTH2,[.76,.78,.80]))
    P=[(x*.62,z*.62) for x,_,z in ground_(m,70,1.)];strew(m,proto(coalp,'coalp'),[(x,float(H(np.array(x),np.array(z)))+.004,z) for x,z in P],None,(.2,.75),['#1c1816','#2c2724','#5c5650'])
def litter(k):
    def f(m):
        rg=m.rg;lie=lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.08),rg.normal(0,.08));S_=lambda n,R,c=STR:strew(m,proto(strawp,'strawp'),ground_(m,n,R),lie,(.6,1.5),c)
        if k==0:S_(230,1.7)
        if k==1:S_(90,1.4);strew(m,proto(leafp,'leafp'),ground_(m,34,1.3),lie,(.6,1.3),['#8fa552','#a9b566','#c2b878','#7a7a48','#8a7a4c'])
        if k==2:S_(60,1.2,['#8f7c56','#6f6048']);strew(m,proto(dungp,'dungp'),ground_(m,5,.9),lie,(.9,1.5),['#5a4a30','#4c3e2a','#6a5838'])
        if k==3:S_(70,1.4);[strew(m,scan('bark_debris_01',i),ground_(m,2,1.2),lie,(.25,.5),['#b8a890']) for i in range(4)];strew(m,scan('dry_branches_medium_01',2),ground_(m,4,1.2),lie,(.5,.8),['#c8b8a0'])
        if k==4:strew(m,proto(sherd,'sherd'),ground_(m,16,1.1),lie,(.6,1.3),['#4a2c1a','#d8dcd4','#5a3820','#8a8a80']);S_(40,1.2);strew(m,scan('stone_01'),ground_(m,12,1.4),lie,(.3,.9),['#c8bca8','#b0a494'])
        if k==5:strew(m,FI,[(x,.012,z) for x,_,z in ground_(m,7,.8)],lambda i:rotm(rg.uniform(0,6.28),PI/2),(.4,.7),['#8d9298','#a4a9a8']);S_(50,1.0,['#8f7c56','#6f6048']);strew(m,proto(leafp,'leafp'),ground_(m,10,1.),lie,(.5,1.),['#7a7a48','#6a6a40'])
        if k==6: # ashes and kitchen waste thrown out by a gate
            ash(m);strew(m,proto(sherd,'sherd'),ground_(m,7,1.),lie,(.6,1.2),['#4a2c1a','#d8dcd4']);strew(m,proto(leafp,'leafp'),ground_(m,16,1.1),lie,(.6,1.2),['#8a7a4c','#7a7a48','#a9b566']);S_(60,1.3)
        if k==7:strew(m,scan('stone_01'),ground_(m,46,1.6),lie,(.25,1.1),['#c8bca8','#b0a494','#d0c4b0'])
    return f
def x_rat(m):strew(m,scan('street_rat'),[(-.18,0,.0),(.14,0,.12),(.05,0,-.22)],lambda i:rotm(i*2.1),(1.35,1.6),['#a89c90'])
def x_hens(m):rows_(m,proto(hen,'hen'),[(0,0,0),(.55,0,.35),(-.45,0,.5),(.25,0,-.55)],[rotm(a)*s for a,s in((.4,.95),(2.2,.9),(-1.3,1.05),(3.6,.95))],['#8a4c2c','#d8ccb4','#2e2420','#b87a44'])
def x_dog(m,col='#c49a62'):d=dogy(0,col);[getattr(m,k).extend(getattr(d,k)) for k in('p','n','u','c')];m.t.extend(d.t);m.k=d.k
def pigw(m): # black pig rooting about
    f=lambda P:(lambda Q:su(ell(P,(0,.36,0),(.17,.19,.38)),ell(P,(0,.30,.42),(.10,.11,.17)),cap(P,(0,.24,.54),(0,.20,.62),.050,.042),cap(Q,(-.10,.24,.24),(-.10,.02,.26),.052,.032),cap(Q,(-.10,.26,-.26),(-.10,.02,-.28),.060,.032),ell(Q,(-.085,.42,.36),(.045,.055,.018)),k=.05))(np.stack([-np.abs(P[...,0]),P[...,1],P[...,2]],-1));sculpt(m,f,(-.24,-.02,-.45),(.24,.62,.70),.02,(HANJI,'#2a2422'));m.tube([[0,.42,-.38],[.03,.46,-.44],[-.01,.42,-.47],[.01,.38,-.47]],.010,(HANJI,'#2a2422'),5)
def grime(m): # stains and wear in patches; lower parts are muddy
    a=m.rg.uniform(0,9,8)
    for i,p in enumerate(m.p):
        c=m.c[i];l=int(c[0,3])
        if l in(5,6,13,14,15,41) or not len(p):continue
        x,y,z=p.T;n=np.sin(x*2.3+a[0]+1.7*np.sin(z*1.9+a[1]))*np.sin(z*2.9+a[2]+1.3*np.sin(y*3.1+x+a[3]))+.6*np.sin(x*7.1+a[4]+z*3)*np.sin(z*8.3+a[5]+y*5)+.35*np.sin(x*17+a[6])*np.sin(z*19+y*13+a[7]);k=np.clip(1-.17*np.maximum(n,0)-(.10 if l in(11,12,2,1) else 0),.45,1);b=np.clip(1-y/.35,0,1)*(.35+.2*n).clip(0,.6)*(l!=8);mud=np.array([.42,.36,.28])
        if l==12:w=np.clip((y-1.45)/.2,0,1)*(.45+.35*n+.35*np.sin(x*11+a[1]+2*np.sin(z*5))*np.sin(z*3.3+a[2])).clip(0,1);k=k[:,None]*(1-w[:,None]*(1-np.array([.56,.47,.36]))) # covers: rain, smoke and dust of years
        else:k=k[:,None]
        c[:,:3]=c[:,:3]*k*(1-b[:,None]*(1-mud))
def x_plank(m): # boards laid over the ditch in front of a shop
    rg=m.rg;n=int(rg.integers(3,5));[(m.push(-.32+i*.24,.02+rg.uniform(0,.02),0,rg.normal(0,.06),rg.normal(0,.02)),m.box(-.11,0,-.62-rg.uniform(0,.15),.11,.045,.62+rg.uniform(0,.15),(PLANK,rg.choice(['#8a7456','#7a6448','#9a8464'])),.008,.6,ax=2),m.pop()) for i in range(n)]
def x_slab(m): # stone slabs over the ditch
    rg=m.rg;[m.box(-.5+i*.52,-.02,-.52,.0+i*.52,.09+rg.uniform(-.01,.01),.52,(GRAN,'#c8beae'),.03,.25) for i in range(2)]
def x_load(m): # brushwood on the back of an ox: two bundles on a pack frame, straw pad, ropes
    m.box(-.30,1.28,-.55,.30,1.36,.25,(MAT,'#a8905c'),.03,.2);TWB(m,[(s*.40,y,-.15) for s in(1,-1) for y in(1.10,1.42)]+[(0,1.68,-.15)],[rotm(0,0,i*1.3) for i in range(5)])
    for z in(-.45,.12):m.tube([[-.62,1.0,z],[-.56,1.55,z],[0,1.94,z],[.56,1.55,z],[.62,1.0,z],[0,.62,z],[-.62,1.0,z]],.012,RP,5,cap=False)
def x_sacks(m): # sacks of grain on a pony: one on either side of the pack frame, tied over
    m.box(-.26,1.22,-.45,.26,1.29,.20,(MAT,'#a8905c'),.03,.2)
    for s in(1,-1):m.scatter(St.seom(2 if s>0 else 3),[rotm(PI/2,0,0)@rotm(0,s*1.25,0)*.92],[(s*.47,1.00,-.12)],.1,cols=[lin('#cdb886')])
    [m.tube([[-.58,.92,z],[-.42,1.28,z],[-.2,1.32,z],[.2,1.32,z],[.42,1.28,z],[.58,.92,z],[.3,.66,z],[0,.60,z],[-.3,.66,z],[-.58,.92,z]],.011,RP,5,cap=False) for z in(-.38,.12)]
def x_brg(m): # stone bridge that carries Jongno over the brook at Cheolmul: long slabs on piers, low kerb. Guess; only that a bridge stood here is recorded
    rg=m.rg;L,Wd=3.6,9.6
    for x in(-2.35,0,2.35):[m.box(x-.22,-1.75,z-.42,x+.22,-.42,z+.42,(GRAN,'#b4a898'),.05,.4) for z in np.linspace(-Wd+.6,Wd-.6,8)];m.box(x-.28,-.46,-Wd,x+.28,-.16,Wd,(GRAN,'#bcb0a0'),.05,.5)
    n=26
    for i in range(n):
        a=-Wd+i*2*Wd/n
        for x0,x1 in((-L,0),(0,L)):m.box(x0+.01,-.17,a+.012,x1-.01,.05+rg.uniform(-.012,.012),a+2*Wd/n-.012,(GRAN,rg.choice(['#c4b8a6','#b4a896','#cabfae'])),.03,.5,ax=0)
    [m.box(-L,.03,s*Wd-.16,L,.22,s*Wd+.16,(GRAN,'#b8ac9c'),.04,.5) for s in(1,-1)];m.solid(-L,-Wd,L,Wd,-2,.05)
MOD={k:v for k,v in list(globals().items()) if k[:2]=='d_' and k!='d_mat'}
MOD.update({f's_{k}':(lambda k:lambda m:s_mix(m,k))(k) for k in range(8)});MOD.update({f'l_{k}':litter(k) for k in range(8)});MOD.update(x_plank=x_plank,x_slab=x_slab,x_load=x_load,x_sacks=x_sacks,x_brg=x_brg,x_crate=x_crate,x_rat=x_rat,x_hens=x_hens,x_dog=x_dog,x_dog2=lambda m:x_dog(m,'#3a322c'),x_pig=pigw)
def build(kind,lod=0,seed=None):
    import zlib
    m=Mesh(seed or zlib.crc32(kind.encode())%9973,lod);MOD[kind](m);grime(m);return m
def main(names): # save each model as $HANYANG_WORK/b/<name>.pkl
    import time
    for k in names or MOD:
        t=time.time();m=build(k);e=m.expand();p=m.arrays()[0];q=p if e is None else np.concatenate([p,e[0]]) if len(p) else e[0];n=sum(len(x) for x in m.t)+(0 if e is None else len(e[4]));_pk.dump(m,open(f'{WK}/b/M_{k}.pkl','wb'));print(f'{k:9s} {n:7d} triangles  {q.min(0).round(2)} {q.max(0).round(2)}  {time.time()-t:.1f} s',flush=True)
