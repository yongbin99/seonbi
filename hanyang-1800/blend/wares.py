# More shops of the licensed streets: wares and rough places after the table of licensed and unlicensed shops (Man'gi yoram, Donggukyeoji bigo; history.go.kr). python3 blend/wares.py [names] builds these and everything in market.py
from market import *
import market as Mk
BLK=(HANJI,'#1a1512');BRS=(BRONZE,[3.4,2.5,1.2]);IRN=(BRONZE,'#4a4642')
def cloth_on(m,x0,x1,z0,z1,y,c,drop=.22): # cloth spread over a table, hanging down in front
    n=max(6,int((x1-x0)/.09));X,V=np.meshgrid(np.linspace(x0,x1,n),np.r_[np.linspace(0,1,6),np.linspace(1.08,1.6,5)],indexing='ij');f=np.clip((V-1)/.6,0,1);Z=z0+(z1-z0)*np.minimum(V,1)+.02*(f>0)+.022*f*np.sin(X*23+3*np.sin(X*5));Y=y+.006-f*drop*(1+.06*np.sin(X*4));m.grid(np.stack([X,Y,Z],-1),np.stack([X,V*(z1-z0)],-1)/.5,(CLOTH,c),flip=True)
def chestk(m,x,z,w=.80,h=.62,d=.40,y=0,a=0,c='#7a4426',iron=True): # half-front clothes chest with iron or brass fittings
    m.push(x,y,z,a);w_=(FINE,c);b=IRN if iron else BRS;m.box(-w/2,.06,-d/2,w/2,h,d/2,w_,.008,.4,ax=0);m.box(-w/2-.025,h,-d/2-.02,w/2+.025,h+.035,d/2+.025,w_,.008,.5,ax=0);[m.box(s*w/2-(.06 if s>0 else 0),0,e*d/2-(.05 if e>0 else 0),s*w/2+(0 if s>0 else .06),.07,e*d/2+(0 if e>0 else .05),w_,.005) for s in(1,-1) for e in(1,-1)]
    f=d/2+.004;k=.06+(h-.06)*.52;m.box(-w/2+.01,k-.004,d/2-.002,w/2-.01,k+.004,f+.001,(STONE,'#1a1008'),0,1)
    for s in(1,-1):
        [m.box(s*w/2-(.07 if s>0 else -.0),yy,f-.004,s*w/2+(.0 if s>0 else .07),yy+.07,f+.003,b,.001,1) for yy in(.07,h-.075)];m.box(s*w*.28-.035,k-.13,f-.003,s*w*.28+.035,k+.12,f+.004,b,.002,1);m.tube([[s*w*.28+.05*math.sin(t),k+.18-.045*math.cos(t),f+.012] for t in np.linspace(-1.3,1.3,7)],.006,b,5)
    m.lathe([(0,0),(.075,.0),(.07,.006),(0,.008)],b,20,0,0,0) if 0 else m.box(-.07,k-.08,f-.003,.07,k+.09,f+.005,b,.003,1);m.box(-.055,k-.03,f+.005,.055,k-.005,f+.03,BRS,.004,1);m.solid(-w/2,-d/2,w/2,d/2,-.1,h);m.pop()
def table_(m,x,z,y=0,a=0,r=.19,c='#5a2416'): # small bare dining table with bowed legs
    m.push(x,y,z,a);m.lathe([(0,.235),(r*.93,.235),(r,.262),(r*.965,.262),(r*.90,.245),(0,.245)],(FINE,c),12);[m.tube([[.62*r*c_,.235,.62*r*s_],[.86*r*c_,.17,.86*r*s_],[.70*r*c_,.06,.70*r*s_],[.86*r*c_,.0,.86*r*s_]],[.018,.017,.011,.016],(FINE,c),7) for c_,s_ in((.71,.71),(-.71,.71),(.71,-.71),(-.71,-.71))];[m.box(-.52*r,.045,e*.52*r-.007,.52*r,.062,e*.52*r+.007,(FINE,c),.003,.3) for e in(1,-1)];m.pop()
def d_lac(m): # chests, wardrobes, lacquered tables and boxes (jangjeon and chilmokgijeon, near Gwangtonggyo)
    rg=m.rg;chestk(m,-1.55,-.55,.95,.72,.44,0,.02);chestk(m,-1.50,-.55,.80,.46,.38,.76,-.03,'#5a2c1a');chestk(m,-.50,-.60,.84,.60,.42,0,-.02,'#8a5630',False)
    for i in range(2): # clothes press in two stages, burl panels, brass hinges
        y=.10+i*.62;x=.62;w=.92;d=.44;m.push(x,y,-.62);m.box(-w/2,0,-d/2,w/2,.60,d/2,(FINE,'#4c2412'),.008,.4);[m.box(-w/2+.05+k*(w-.1)/4+.012,.17,d/2-.004,-w/2+.05+(k+1)*(w-.1)/4-.012,.54,d/2+.006,(FINE,'#a8683a' if k in(1,2) else '#8a4c28'),.004,.6) for k in range(4)];[m.box(-w/2+.05+k*(w-.1)/3+.01,.03,d/2-.004,-w/2+.05+(k+1)*(w-.1)/3-.01,.135,d/2+.010,(FINE,'#8a4c28'),.004,.5,ax=0) for k in range(3)];[m.lathe([(0,0),(.012,.002),(0,.01)],BRS,8) if 0 else m.box(-w/2+.05+(k+.5)*(w-.1)/3-.03,.075,d/2+.008,-w/2+.05+(k+.5)*(w-.1)/3+.03,.09,d/2+.022,BRS,.004,1) for k in range(3)];[m.box(-w/2+.05+(1 if s<0 else 3)*(w-.1)/4-.0,yy,d/2+.004,-w/2+.09+(1 if s<0 else 3)*(w-.1)/4,yy+.06,d/2+.012,BRS,.002,1) for s in(1,-1) for yy in(.22,.43)];m.box(-.045,.30,d/2+.004,.045,.42,d/2+.014,BRS,.004,1);m.pop()
    m.box(.14,1.33,-.86,1.10,1.37,-.36,(FINE,'#4c2412'),.008,.5);[m.box(.62+s*.42-.04,0,-.62+e*.18-.03,.62+s*.42+.04,.11,-.62+e*.18+.03,(FINE,'#4c2412'),.004) for s in(1,-1) for e in(1,-1)];chestk(m,1.72,-.55,.62,.44,.36,0,.05,'#6a3418',False);chestk(m,1.72,-.55,.5,.30,.30,.48,-.05,'#2c1410',False)
    matg(m,-2.05,2.1,.05,1.75);[table_(m,-1.7+i*.46,.42+.08*(i%2),.015+.265*k,rg.uniform(-.3,.3),.19-.004*k,['#5a2416','#3a160e','#7a3a20'][i%3]) for i in range(6) for k in range(1+(i*2)%3)];P=[(-1.75+i*.44,1.2) for i in range(9)]
    for i,(x,z) in enumerate(P): # small boxes with mother-of-pearl
        w,h=rg.uniform(.12,.17),rg.uniform(.08,.18);c=['#1c0c0a','#5a1810','#2a100c','#7a2416'][i%4];m.push(x,.015,z,rg.normal(0,.15));m.box(-w,0,-w*.7,w,h,w*.7,(GLAZE,c),.006,.3);m.box(-w-.006,h,-w*.7-.006,w+.006,h+.035,w*.7+.006,(GLAZE,c),.006,.3);m.box(-.02,h-.03,w*.7,.02,h+.02,w*.7+.008,BRS,.003,1)
        if i%2==0:[m.box(px-.007,h+.0345,pz-.004,px+.007,h+.0365,pz+.004,(GLAZE,rg.choice(['#c8d8d0','#b8c8d8','#d8c8d8'])),0,1) for px,pz in zip(rg.uniform(-w*.85,w*.85,26),rg.uniform(-w*.55,w*.55,26))]
        m.pop()
    [m.lathe([(.05,0),(.055,.01),(.15,.045),(.17,.065),(.165,.068),(.14,.05),(0,.022)],(GLAZE,c),24,1.0+.03*rg.normal(),.015+k*.026,.45) for k,c in enumerate(('#6a1c12','#1e0e0a')*4)];[m.lathe([(.06,0),(.02,.02),(.016,.30),(.05,.33),(.05,.34),(0,.34)],(FINE,'#4a2414'),14,1.45+.22*i,.015,.45) for i in range(3)]
def wig(q): # plaited false hair, a loop of three strands
    t=np.linspace(0,2*PI,61)
    for k in range(3):a=t*6+k*2.094;R=.100+.020*np.cos(a);q.tube(np.c_[R*np.sin(t)*.70+.012*np.sin(t*3),-.14+R*np.cos(t)*1.42,.019*np.sin(2*a)*.8],.0155,(HANJI,'#ffffff'),7,cap=False)
    q.tube([[0,.02,0],[.0,-.02,.02],[.0,-.05,0]],.012,(CLOTH,'#7c1c24'),6)
def switch(q): # length of false hair, plaited, tied top and bottom
    t=np.linspace(0,1,36)
    for k in range(3):a=t*22+k*2.094;q.tube(np.c_[.013*np.cos(a),-t*.72,.013*np.sin(2*a)],.0145*(1-.55*t),(HANJI,'#ffffff'),6,cap=False)
    q.tube([[0,.05,0],[0,-.03,0]],.017,(CLOTH,'#7c1c24'),7);q.tube([[0,-.70,0],[.004,-.76,0],[.02,-.88,0]],[.008,.009,.003],(CLOTH,'#a82c34'),5)
def d_wig(m): # false hair, combs, hair oil, ribbons, mirrors (chegyejeon, near Gwangtonggyo)
    shade(m,4.0,1.8,1.85,2.2,'cloth','#b8a88c',-.1);rg=m.rg;tabl(m,-1.95,1.95,-.45,.6,.58);cloth_on(m,-1.98,1.98,-.46,.62,.585,'#4a5a72',.24);T=.595;hangp(m,-1.95,1.95,1.74,.66);hangp(m,-1.95,1.95,1.62,-.35);W=proto(wig,'wig');strew(m,W,[(-1.85+i*.21,1.73,.66) for i in range(18) if i%5<2]+[(-1.8+i*.24,1.61,-.35) for i in range(16) if i%2],lambda i:rotm(rg.normal(0,.35)),(.85,1.25),['#15110f','#1d1713','#0f0d0c','#2a1f18'])
    strew(m,proto(switch,'switch'),[(-1.85+i*.21,1.72,.66) for i in range(18) if i%5>1]+[(-1.8+i*.24,1.60,-.35) for i in range(16) if i%2<1],lambda i:rotm(rg.uniform(0,6.28)),(.75,1.1),['#15110f','#1d1713','#2a1f18']);[Go.basket(m,-1.5+i*.75,1.05,.27,.2,0) for i in range(5)];strew(m,W,[(-1.5+(i%5)*.75+rg.normal(0,.06),.19+.02*(i//5),1.05+rg.normal(0,.05)) for i in range(20) if i%5<4],lambda i:rotm(rg.uniform(0,6),PI/2),.9,['#15110f','#1d1713']);strew(m,proto(roll_,'roll_'),[(1.5+rg.normal(0,.10),.17+.05*rg.random(),1.05+rg.normal(0,.10)) for _ in range(40)],None,1.,['#a82c34','#7c1c24','#2c4a7c']);strew(m,W,[(-1.75+i*.25,T+.02,-.22) for i in range(10)],lambda i:rotm(0,PI/2)@np.diag([1.,1.,1.6]),(1.,1.3),['#15110f','#1d1713'])
    for i in range(26):m.push(-1.80+(i%13)*.155,T,.12+.13*(i//13),rg.normal(0,.12));m.box(-.045,0,-.022,.045,.009,.0,(FINE,rg.choice(['#7a3c1c','#a0622c','#caa06a','#4a2414'])),.003,.05);[m.box(-.043+k*.0088,.001,0,-.040+k*.0088,.007,.035,(FINE,'#a0622c'),0,1) for k in range(10)];m.pop()
    for i in range(7):m.lathe([(.022,0),(.036,.02),(.034,.05),(.013,.075),(.011,.09),(.017,.094),(0,.094)],(GLAZE,rg.choice(['#d8dcd4','#8fa09a','#e6e4da','#4a6a8a'])),14,.55+.13*i,T,.46)
    for i in range(4):m.push(1.15+.2*i,T+.012,-.25,0,-.5);m.lathe([(0,0),(.07,0),(.07,.008),(0,.009)],BRS,24);m.pop()
    [m.tube([[-1.7+i*.055,T+.012,.44],[-1.7+i*.055+rg.normal(0,.01),T+.012,.58],[-1.7+i*.055,T-.10,.66]],.008,(CLOTH,rg.choice(['#a82c34','#7c1c24','#2c4a7c','#d8b040','#6a3a6c'])),4) for i in range(30)]
def tasl(q): # knotted ornament with a tassel
    q.tube([[.0,.10,0],[-.012,.06,0],[0,.03,0]],.0028,(CLOTH,'#ffffff'),4);q.tube([[.0,.10,0],[.012,.06,0],[0,.03,0]],.0028,(CLOTH,'#ffffff'),4);[q.push(0,.018,0,0,0,a) and q.box(-.012,-.012,-.004,.012,.012,.004,(CLOTH,'#ffffff'),.003,.1) or q.pop() for a in(0,PI/4)]
    q.lathe([(0,-.034),(.011,-.028),(.014,-.014),(.010,.0),(0,.004)],(GLAZE,'#9ab8a0'),10);q.lathe([(.011,-.15),(.0085,-.06),(.006,-.036),(0,-.034)],(CLOTH,'#ffffff'),10)
def pin(q):q.tube([[0,0,-.09],[0,0,.08]],[.0025,.0042],(BRONZE,'#ffffff'),6);q.tube([[0,0,.08],[0,.004,.095],[0,.010,.112]],[.0075,.009,.004],(BRONZE,'#ffffff'),8)
def jangd(q):q.tube([[0,0,-.055],[0,.002,.0],[0,0,.055]],[.007,.0085,.007],(FINE,'#ffffff'),8);[q.tube([[0,0,z-.004],[0,0,z+.004]],.0105,BRS,8) for z in(-.055,0,.012,.055)];q.tube([[0,0,.01],[.03,.002,.03],[.05,.002,-.01]],.002,(CLOTH,'#a82c34'),4)
def d_jew(m): # ornamental knives, hairpins, rings, tassels: spread on cloth at dawn round the bell (dojajeon)
    rg=m.rg;matg(m,-1.9,1.9,-.9,1.0);bench(m,-1.8,1.8,-.30,.40,.32);cloth_on(m,-1.82,1.82,-.32,.42,.322,'#3a2c44',.18);T=.332;cols=['#a82c34','#2c4a7c','#d8b040','#3c6a4c','#6a3a6c','#c87a94','#e8e0d0']
    poles(m,-1.7,1.7,-.45,1.35);strew(m,proto(tasl,'tasl'),[(-1.62+i*.105,1.25-.10*(i%2),-.44) for i in range(32)],lambda i:rotm(rg.normal(0,.3)),(1.0,1.45),cols);strew(m,proto(tasl,'tasl'),[(-1.62+i*.13,T+.008,.27) for i in range(12)],lambda i:rotm(0,PI/2)@rotm(0,0,rg.normal(0,.2)),1.1,cols)
    strew(m,proto(pin,'pin'),[(-1.6+i*.052,T+.010,-.13) for i in range(38)],lambda i:rotm(rg.normal(0,.07)),(.7,1.15),[[3.4,2.5,1.2],[3.2,3.2,3.1],'#7aa88c','#d8d0c0']);strew(m,proto(jangd,'jangd'),[(.45+(i%14)*.085,T+.012,-.14+.17*(i//14)) for i in range(28)],lambda i:rotm(rg.normal(0,.15)),(.8,1.2),['#e8e0c8','#5a2414','#1c1410','#7aa88c'])
    for i in range(44):m.push(.0+(i%22)*.036-.42,T+.006,.05+.05*(i//22));m.tube([[.0095*math.sin(t),0,.0095*math.cos(t)] for t in np.linspace(0,2*PI,13)],.0032,(BRONZE,[[3.4,2.5,1.2],[3.3,3.3,3.2]][i%2]) if i%3 else (GLAZE,'#8ab89a'),5,cap=False);m.pop()
    strew(m,proto(tasl,'tasl'),[(-1.62+i*.085,T+.008,.36+.0*i) for i in range(38)],lambda i:rotm(0,PI/2)@rotm(0,0,rg.normal(0,.15)),.8,cols);strew(m,proto(pouch,'pouch'),[(.15+(i%8)*.2,.06,.70+.17*(i//8)) for i in range(16)],lambda i:rotm(rg.uniform(0,6),1.2),(.9,1.15),cols);[m.push(-1.5+i*.3,T,-.24) and m.box(-.10,0,-.045,.10,.035,.045,(GLAZE,['#1c0c0a','#5a1810'][i%2]),.004,.3) or m.pop() for i in range(11)]
    for i in range(5):w=.10;m.push(-1.55+i*.30,.012,.72,rg.normal(0,.2));m.box(-w,0,-w*.7,w,.07,w*.7,(GLAZE,['#5a1810','#1c0c0a'][i%2]),.005,.3);m.box(-w,.07,-w*.7-.003,w,.15,-w*.7+.006,(GLAZE,'#5a1810'),.003,.3);m.pop();strew(m,proto(juj,'juj'),[(-1.55+i*.30+rg.normal(0,.03),.075,.72+rg.normal(0,.02)) for _ in range(16)],None,.55,[['#c84a30'],['#e8c060'],['#5a88a0'],['#e8e4d8'],['#4a8060']][i])
def kshoe(q,c='#ffffff',lift=0.): # leather shoe: low sides, small opening, toe turned up
    n=28;t=np.linspace(0,2*PI,n+1);sx=.041*np.sin(t)*(1+.10*np.cos(t));sz=.128*np.sign(np.cos(t))*np.abs(np.cos(t))**.88;ox=.030*np.sin(t);oz=-.030+.078*np.cos(t);toe=np.clip((np.cos(t)-.6)/.4,0,1)**1.6;R=[]
    for v in(0,.18,.45,.75,1.):b=math.sin(v*PI)*.007;R.append(np.c_[sx*(1-v)+ox*v+b*np.sin(t),lift+.012+(.046+.004*np.cos(t))*v**.8+toe*.026*(1-v*.55),sz*(1-v)+oz*v+b*np.cos(t)])
    G=np.stack(R,1);q.grid(G,np.stack([t*.1/.3 if 0 else np.tile(t[:,None],(1,5))*.2,np.tile(np.linspace(0,.2,5),(n+1,1))],-1),(CLOTH,'#ffffff'),cu=True);q.grid(G[:,::-1]*[.94,1,.96],np.zeros((n+1,5,2)),(CLOTH,'#d8d0c0'),cu=True,flip=False)
    S=np.stack([np.c_[sx*k,np.full(n+1,lift+y)+toe*.026*(k>.5),sz*k] for k,y in((1.0,.013),(1.05,.010),(1.05,.0),(.0,.0))],1);q.grid(S,np.zeros((n+1,4,2)),(HANJI,'#e8dcc0'),cu=True);q.grid(np.stack([np.c_[ox*k,np.full(n+1,lift+.014),oz*k] for k in(1.25,0)],1),np.zeros((n+1,2,2)),(CLOTH,'#c8b898'),cu=True)
def clog(q): # wooden rain shoe on two blocks
    kshoe(q,lift=.045);[a.__setitem__((slice(None),slice(0,3)),lin('#ffffff')) for a in q.c]
    for c in q.c:c[:,3]=FINE
    [q.box(-.034,0,z-.018,.034,.05,z+.018,(FINE,'#d8c8b0'),.004,.1) for z in(.055,-.065)]
def d_shoe(m): # leather and silk shoes, nailed rain shoes, wooden clogs (hyejeon, round the bell)
    shade(m,4.0,1.8,1.85,2.2,'mat','#a08a5c',-.1);rg=m.rg;K=proto(kshoe,'kshoe');C=proto(clog,'clog')
    for j,(z0,h) in enumerate(((-.55,.86),(-.15,.62),(.25,.38))): # stepped boards
        bench(m,-1.9,1.9,z0,z0+.36,h);P=[(-1.80+i*.235+e*.10,h,z0+.17) for i in range(16) for e in(0,1) if rg.random()<.95];strew(m,K,P,lambda i:rotm(rg.normal(0,.09)),(.9,1.06),['#8c2c30','#2c4a6c','#3c6a4c','#e4dcc8','#6a3a5c','#c8a050','#1e1a18'] if j else ['#1e1a18','#3a2c22','#e4dcc8','#2a2420'])
    matg(m,-1.95,1.95,.72,1.7);strew(m,C,[(-1.75+i*.26+e*.11,.018,.95+.34*k) for k in range(2) for i in range(9) for e in(0,1)],lambda i:rotm(rg.normal(0,.12)),(.95,1.12),['#c8a070','#b48a5a','#a87a4c']);strew(m,K,[(.85+(i%8)*.12,.03+.055*(i//8),1.15+.07*(i//8)) for i in range(24)],lambda i:rotm(rg.uniform(0,6.28)),1.,['#1e1a18','#3a2c22','#8c2c30']);Go.cushion(m,1.62,1.35,'#6a5a44',.18,.05)
def ladle(q):q.lathe([(0,0),(.035,.006),(.052,.035),(.048,.036),(.03,.012),(0,.008)],(FINE,'#ffffff'),14);q.tube([[.045,.030,0],[.12,.045,0],[.25,.085,0]],[.008,.007,.009],(FINE,'#ffffff'),6)
def d_mok(m): # turned bowls, ladles, trays, tubs, mortars, cake moulds, washing bats (mokgijeon)
    rg=m.rg;[m.lathe([(0,y),(.27*.84,y),(.27,y+.2),(.25,y+.2),(.22,y+.04),(0,y+.04)],(PLANK,'#a87a4c'),24,-2.0+.0*y,0,.35,sc=.7) for y in(0,.07)] if 0 else None;tabl(m,-2.0,.9,-.5,.55,.52);T=.525;W=['#c89a68','#a87a4c','#d8b080','#8a5a34','#b88858'];b=scan('wooden_bowl_01')
    for i in range(12): # nests of bowls and dishes
        x=-1.85+(i%6)*.30;z=-.28+.30*(i//6);n=2+int(rg.integers(5));r=rg.uniform(.10,.14);c=W[i%5];[m.lathe([(r*.5,0),(r*.55,.012),(r*.9,r*.35),(r,r*.62),(r*.95,r*.62),(r*.8,r*.35),(0,.025)],(FINE,c),20,x+rg.normal(0,.004),T+k*r*.26,z,wob=.01) for k in range(n)]
    strew(m,proto(ladle,'ladle'),[(.05+(i%4)*.05,T+.01+.02*(i//4),-.35+.10*(i%5)) for i in range(16)],lambda i:rotm(rg.normal(.1,.2)),(.9,1.2),W);[m.box(.45,T+.03*k,-.38+.0*k,.86,T+.03*k+.024,-.05,(FINE,W[k%5]),.008,.5,ax=0) for k in range(5)]
    for i in range(6): # cake moulds
        m.push(.48+.065*i,T,.22,rg.normal(0,.05));m.box(-.027,0,-.20,.027,.045,.20,(FINE,W[(i*2)%5]),.005,.4,ax=2);[m.lathe([(0,.045),(.021,.045),(.021,.051),(.014,.051),(.014,.047),(0,.049)],(FINE,'#6a4224'),12,0,0,z) for z in(-.14,-.05,.04,.13)];m.pop()
    for x,z,r,h,n in((1.25,-.3,.30,.24,3),(1.95,-.25,.34,.30,2),(1.55,.42,.27,.20,4)): # tubs, set into each other
        for k in range(n):
            y=k*.075;m.lathe([(0,y),(r*.84,y),(r,y+h),(r*.93,y+h),(r*.80,y+.04),(0,y+.04)],(PLANK,W[(k+int(x*3))%5]),26,x+rg.normal(0,.006),0,z,sc=.7,wob=.006);t=np.linspace(0,2*PI,25);[m.tube(np.c_[x+np.cos(t)*r*q,np.full(25,y+h*e),z+np.sin(t)*r*q],.010,(MAT,'#a48a54'),5,cap=False) for q,e in((.90,.25),(.985,.80))]
    for x,z in((-1.65,1.05),(-.95,1.15)): # mortar of a hollowed trunk, with its pestle
        m.lathe([(.20,0),(.21,.05),(.13,.20),(.13,.26),(.24,.46),(.255,.62),(.255,.62),(.20,.62),(.13,.42),(0,.36)],(BEAM,'#b09470'),26,x,0,z,wob=.02);m.push(x+.02,.40,z,rg.uniform(0,3),.24);m.tube([[0,0,0],[0,.18,0],[0,.42,0],[0,.62,0],[0,.86,0]],[.055,.055,.024,.055,.05],(FINE,'#b89468'),10);m.pop();m.solid(x-.22,z-.22,x+.22,z+.22,0,.6)
    matg(m,-.45,1.9,.85,1.75);[(m.push(-.25+i*.13,.02,1.15,rg.normal(0,.06)),m.box(-.045,0,-.05,.045,.03,.22,(FINE,W[i%5]),.01,.3,ax=2),m.tube([[0,.015,-.05],[0,.015,-.20]],.016,(FINE,W[i%5]),7),m.pop()) for i in range(8)];[table_(m,1.10+i*.44,1.3,.015+.265*k,.2*i+.1*k,.19,'#9a6a40') for i in range(2) for k in range(2-i)];[m.lathe([(0,0),(.16,0),(.19,.035),(.18,.036),(.155,.012),(0,.012)],(FINE,W[k%5]),26,-.0+.05*(k%2),.02+.02*k,1.52) for k in range(6)]
def packt(q):q.box(-.028,-.07,-.014,.028,0,.014,(HANJI,'#ffffff'),.006,.1);q.tube([[0,-.072,.016],[0,0,.016],[0,.05,0]],.0022,(MAT,'#c8b080'),4);q.box(-.030,-.04,-.0155,.030,-.036,.0155,(MAT,'#a48a54'),.001,1)
def root_(q):q.tube([[0,0,-.055],[0,.002,-.03],[0,0,.01],[.006,0,.045],[.012,.0,.085]],[.006,.012,.013,.008,.001],(HANJI,'#ffffff'),7);q.tube([[0,0,.01],[-.012,0,.04],[-.022,.002,.075]],[.009,.006,.001],(HANJI,'#ffffff'),5);[q.tube([[0,0,-.02+k*.02],[(-1)**k*.02,.002,k*.02]],[.003,.0008],(HANJI,'#ffffff'),3,cap=False) for k in range(4)]
def slic(q):q.lathe([(0,0),(.016,0),(.017,.0025),(0,.003)],(CLOTH,'#ffffff'),8)
def d_med(m): # druggist: chest of small drawers, packets hanging in rows, roots, bark and slices in trays, scales, mortar
    rg=m.rg;shade(m,4.1,1.9,1.90,2.25,'cloth','#c0b090',-.15);w=1.5;m.push(-1.05,0,-.62);m.box(-w/2,.10,-.17,w/2,1.30,.17,(FINE,'#5a3018'),.01,.5);m.box(-w/2-.03,1.30,-.20,w/2+.03,1.34,.20,(FINE,'#4a2614'),.008,.5);[m.box(s*(w/2-.05)-.03,0,-.12,s*(w/2-.05)+.03,.11,.12,(FINE,'#4a2614'),.005) for s in(1,-1)]
    for i in range(10):
        for j in range(8):x=-w/2+.06+(i+.5)*(w-.12)/10;y=.17+j*.138;m.box(x-.062,y,.166,x+.062,y+.122,.178,(FINE,rg.choice(['#a0622c','#8a4c28','#94582e'])),.003,.3);m.box(x-.030,y+.075,.178,x+.030,y+.112,.1795,(HANJI,'#e8dcc0'),0,1);m.tube([[x-.012,y+.05,.180],[x,y+.036,.190],[x+.012,y+.05,.180]],.0025,BRS,4)
    m.pop();m.solid(-1.8,-.8,-.3,-.45,-.1,1.3)
    for z,y in((.70,1.76),(.35,1.84),(-.2,1.92)):hangp(m,-1.95,1.95,y,z);strew(m,proto(packt,'packt'),[(-1.88+i*.078,y-.05-.09*(i%3),z) for i in range(49) if not(z<0 and i<22)],lambda i:rotm(rg.normal(0,.3)),(.85,1.4),['#e8dcc0','#dccfae','#efe6d0','#cfc09a'])
    tabl(m,-1.2,2.0,-.1,.62,.60);T=.605
    for i in range(14): # trays of drugs
        x=-1.02+(i%7)*.43;z=.08+.34*(i//7);Go.tray(m,x-.19,x+.19,z-.145,z+.145,T,.035);q=i%5
        if q==0:strew(m,proto(root_,'root_'),[(x+rg.uniform(-.13,.13),T+.02+.012*(k%3),z+rg.uniform(-.09,.09)) for k in range(24)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.2),['#e0cca0','#cdb07c'])
        elif q==1:strew(m,proto(slic,'slic'),[(x+rg.uniform(-.16,.16),T+.012+.014*rg.random(),z+rg.uniform(-.11,.11)) for k in range(170)],None,(.7,1.3),['#d8bc84','#c8a468','#e4d0a0'])
        elif q==2:[m.tube([[x-.14+k*.028,T+.02+.012*(k%2),z-.11],[x-.14+k*.028+rg.normal(0,.008),T+.022,z+.11]],.010,(BEAM,rg.choice(['#8a5a3a','#6a4028','#a07048'])),6) for k in range(11)]
        elif q==3:strew(m,proto(juj,'juj'),[(x+rg.uniform(-.15,.15),T+.012+.014*rg.random(),z+rg.uniform(-.10,.10)) for k in range(130)],None,(.45,.8),[['#7a1c1c','#a83028'],['#2a201c','#4a3a2c'],['#c8b070','#8a8a50']][i%3])
        else:strew(m,proto(strawp,'strawp'),[(x+rg.normal(0,.05),T+.014+.01*(k%4),z+rg.normal(0,.03)) for k in range(34)],lambda i:rotm(PI/2+rg.normal(0,.3)),(.7,1.1),['#7f8a54','#9a9a60','#6a6a40'])
    m.lathe([(.05,0),(.055,.02),(.09,.10),(.095,.14),(.085,.14),(.05,.04),(0,.03)],IRN,18,1.75,T,.05);m.tube([[1.75,T+.05,.05],[1.83,T+.24,.08]],[.02,.012],IRN,7);matg(m,-1.6,1.7,.85,1.65);[St.openseom(m,-1.35+i*.52,1.2,None,.18,.26) for i in range(6)]
    for i in range(6):strew(m,proto(slic if i%2 else root_,'slic' if i%2 else 'root_'),[(-1.35+i*.52+rg.normal(0,.065),.24+.035*rg.random(),1.2+rg.normal(0,.065)) for _ in range(120 if i%2 else 60)],None,(.8,1.6),[['#d8bc84','#b89460'],['#e0cca0','#b8966a'],['#8a5a3a','#6a4028']][i%3])
PIG=[('#b0281c','#8c1c14'),('#2c5a94','#1c3c6c'),('#3c7a5a','#2c5a40'),('#c89a34','#a87a24'),('#e8e4dc','#d0ccc4'),('#7a3018','#5a2010'),('#1c2438','#101624'),('#c85a28','#a84418')]
def d_pig(m): # colours for painters and dyers: powders in bowls, cakes of indigo, safflower, birch bark, and dried fruit from China (hwapijeon, east of the bell)
    rg=m.rg;shade(m,4.0,1.8,1.85,2.2,'cloth','#b8a888',-.1);tabl(m,-1.95,1.95,-.45,.62,.58);T=.585
    for i in range(24):x=-1.78+(i%12)*.205;z=-.27+.25*(i//12);r=.082;c=PIG[(i*3+i//12)%8][0];m.lathe([(r*.45,0),(r*.5,.012),(r*.8,.035),(r,.062),(r*.97,.062),(r*.72,.035),(0,.018)],(GLAZE,['#d8dcd4','#b8c0b0','#e4e2d6'][i%3]),16,x,T,z);m.lathe([(r*.88,.052),(r*.5,.078),(0,.092)],(EARTH2,np.clip(lin(c)*3.0,0,6)),14,x,T,z,wob=.05)
    for i in range(18):c=PIG[(i*5)%8][1];m.push(.86+(i%6)*.17,T+.035*(i//6),-.27+.0*(i//6),rg.normal(0,.05));m.box(-.06,0,-.10,.06,.032,.10,(EARTH2,np.clip(lin(c)*2.6,0,6)),.006,.3);m.pop()
    [m.push(.88+i*.19,T,.10,rg.normal(0,.1)) and m.box(-.07,0,-.10,.07,.05,.10,(HANJI,'#e8dcc0'),.012,.2) or m.box(-.072,.02,-.012,.072,.053,.012,(CLOTH,PIG[i][0]),.003,1) or m.pop() for i in range(6)];[m.tube([[-1.75+i*.10,T+.02,.42],[-1.75+i*.10,T+.02,.56]],.017,(HANJI,PIG[i%8][0]),8) for i in range(12)]
    matg(m,-1.95,1.95,.85,1.75);[m.push(-1.7+.13*(i%5),.055+.095*(i//5),1.25+.0*i,rg.normal(0,.04)) and m.tube([[0,0,-.32],[0,0,.32]],.052,(HANJI,rg.choice(['#d8c0a4','#c8a888','#e0d0b8'])),12) or m.pop() for i in range(5)];[m.push(-1.635+.13*i,.150,1.25,rg.normal(0,.04)) and m.tube([[0,0,-.32],[0,0,.32]],.052,(HANJI,'#d0b494'),12) or m.pop() for i in range(4)]
    for i in range(5):x=-.75+i*.55;Go.basket(m,x,1.25,.23,.18,.012);heap(m,proto(juj,'juj'),x,1.25,.21,.10,.15,.030,(1.1,1.5),[['#a8643c','#8c4c2c'],['#a82c20','#c04028'],['#c89850','#a87a3c'],['#5a3420','#7a4a30'],['#d8a030','#c08020']][i])
    hangp(m,-1.9,1.9,1.72,.72);strew(m,proto(skein,'skein'),[(-1.8+i*.15,1.72,.72) for i in range(25)],lambda i:rotm(rg.normal(0,.5)),(1.0,1.3),[q[0] for q in PIG]);[Go.basket(m,-1.6+i*.62,.80 if 0 else -.78,.26,.3,0) for i in range(3)]
def tail(q): # bundle of horsehair tied at the top
    r=np.random.default_rng(6)
    for i in range(46):a,b=r.normal(0,.010),r.normal(0,.010);c,d=r.normal(0,.030),r.normal(0,.022);q.tube([[a,0,b],[a*2,-.08,b*2],[(a+c)*1.1,-.32,(b+d)],[c,-.62-r.uniform(-.08,.08),d]],[.0035,.004,.0035,.001],(HANJI,'#ffffff'),3,cap=False)
    q.tube([[0,.015,0],[0,-.05,0]],.021,(MAT,'#c8ac70'),8);q.tube([[0,.10,0],[0,0,0]],.004,(MAT,'#c8ac70'),4)
def hide(q): # tanned skin, stiff and curling
    t=np.linspace(0,2*PI,33);r=.30*(1+.16*np.cos(2*t)+.10*np.cos(4*t+.4)+.05*np.sin(7*t));G=np.stack([np.stack([np.sin(t)*r*.72*k,np.cos(t)*r*1.15*k,.035*np.sin(np.sin(t)*r*k*9)+.05*(np.abs(np.sin(t))*r*k)**2*6],-1) for k in(1,.75,.5,.25,0)],1);q.grid(G,G[...,:2]*1.2,(HANJI,'#ffffff'),cu=True);q.grid(G-[0,0,.004],G[...,:2]*1.2,(HANJI,'#c8b094'),cu=True,flip=True)
def pouch(q):q.lathe([(0,-.10),(.040,-.095),(.056,-.06),(.046,-.022),(.020,-.004),(.026,.012),(0,.010)],(CLOTH,'#ffffff'),14);q.tube([[-.02,0,.02],[-.05,-.05,.03],[-.045,-.13,.03]],.003,(CLOTH,'#d8b040'),4);q.tube([[0,.0,0],[0,.10,0]],.003,(CLOTH,'#d8b040'),4)
def d_san(m): # haberdasher, twelve shops: horsehair, hides, wax, pouches, belts, combs, brushes, letter paper, spectacles, fans (sangjeon: "table shop", because the goods lay on tables)
    rg=m.rg;shade(m,4.2,1.9,1.9,2.25,'cloth','#c4b494',-.1);tabl(m,-2.0,2.0,-.45,.65,.60);T=.605;hangp(m,-2.0,2.0,1.80,.72);poles(m,-2.0,2.0,-.62,2.0);strew(m,proto(tail,'tail'),[(-1.9+i*.17,1.88,-.6) for i in range(11)],lambda i:rotm(rg.normal(0,.5)),(.85,1.1),['#14100e','#2a1e16','#d8ccb8','#4a3626']);strew(m,proto(hide,'hide'),[(.45+i*.52,1.50,-.62) for i in range(3)],lambda i:rotm(rg.normal(0,.12)),(.85,1.),['#8a5a34','#5a3a24','#b08a5c'])
    strew(m,proto(pouch,'pouch'),[(-1.9+i*.125,1.68-.10*(i%2),.72) for i in range(17)],lambda i:rotm(rg.normal(0,.4)),(.9,1.25),['#8c3a3c','#3c4c68','#4a6450','#b89a58','#5c4460','#d8d0bc']);[m.tube([[.35+i*.075,1.79,.72],[.35+i*.075,1.25-rg.uniform(0,.15),.73]],.0085,(CLOTH,rg.choice(['#5a2c3c','#2c3a5c','#3a4a3a','#8a7a5c','#1c1a1a'])),5) for i in range(20)]
    [m.lathe([(0,0),(.085,0),(.095,.025),(.085,.045),(0,.045)],(HANJI,c),18,-1.82+.0*i,T+.045*i,-.25) for i,c in enumerate(('#d8a83c','#c8983c','#e0b850','#c08c30'))];[m.lathe([(0,0),(.085,0),(.095,.025),(.085,.045),(0,.045)],(HANJI,c),18,-1.60,T+.045*i,-.25) for i,c in enumerate(('#d8a83c','#c8983c'))]
    for i in range(24):m.push(-1.35+(i%8)*.125,T,-.30+.14*(i//8),rg.normal(0,.1));m.box(-.045,0,-.035,.045,.008,.030,(FINE,rg.choice(['#caa06a','#7a3c1c','#a0622c'])),.003,.05);m.pop()
    for i in range(9):m.push(-1.75+i*.13,T+.006,.32,rg.normal(0,.06));m.tube([[0,.006,-.12],[0,.006,.08]],.006,(FINE,'#c89a60'),6);m.tube([[0,.006,.08],[0,.006,.10],[0,.007,.135]],[.007,.009,.001],(HANJI,'#4a3424' if i%2 else '#e0d4bc'),7);m.pop()
    strew(m,proto(Go.prollf,'prollf'),[(-.15+.068*i+.034*k,T+.032+.056*k,-.05) for k in range(3) for i in range(7-k)],lambda i:rotm(rg.normal(0,.01)),1.,['#efe6d0','#e4d8bc','#d8a0a0','#a8b8c8']);[m.push(.55+i*.21,T,-.24,rg.normal(0,.08)) and m.box(-.075,0,-.11,.075,.03+.018*(i%4),.11,(HANJI,['#e8dcc0','#2c3a5c','#b08a5c'][i%3]),.003,.3) or m.pop() for i in range(6)]
    for i in range(6): # folding fans, half open
        m.push(.62+i*.23,T+.01,.30,rg.normal(0,.2));a=np.linspace(-.8,.8,17);R=np.array([.06,.21]);G=np.stack([np.stack([np.sin(a)*q,.004+.005*(np.arange(17)%2),np.cos(a)*q-.10],-1) for q in R],1);m.grid(G,np.stack([np.tile(a[:,None],(1,2)),np.tile(R,(17,1))],-1),(HANJI,['#efe6d0','#d8c8a0','#e0b0a0'][i%3]),flip=True);[m.tube([[0,.004,-.10],[math.sin(b)*.21,.005,math.cos(b)*.21-.10]],.0022,(FINE,'#b88a4c'),4) for b in a[::2]];m.pop()
    for i in range(4):m.push(-.25+i*.17,T+.008,.42,rg.normal(0,.2));[m.tube([[s*.030+.024*math.cos(t),.004,.024*math.sin(t)] for t in np.linspace(0,2*PI,17)],.003,(FINE,'#3a2010'),5,cap=False) or m.lathe([(0,.002),(.022,.003),(0,.005)],(GLAZE,'#8a9890'),14,s*.03,0,0) for s in(1,-1)];m.pop()
    matg(m,-1.9,1.9,.95,1.75);strew(m,proto(hide,'hide'),[(-1.4+rg.normal(0,.03),.03+.012*i,1.35) for i in range(6)],lambda i:rotm(rg.normal(0,.2),PI/2),(.8,.95),['#8a5a34','#5a3a24','#b08a5c','#c8a880']);[Go.basket(m,-.6+i*.6,1.35,.24,.18,.012) for i in range(4)];[heap(m,proto(f,n),-.6+i*.6,1.35,.22,.10,.15,d,s,c,fl) for i,(f,n,d,s,c,fl) in enumerate(((roll_,'roll_',.05,1.,['#8c3a3c','#3c4c68','#b89a58','#e0d8c8','#1c1a1a'],False),(pouch,'pouch',.09,.8,['#4a6450','#5c4460','#8c3a3c'],False),(roll_,'roll_',.05,1.1,['#c8b48c','#8a7a5c'],False),(clogm,'clogm',.07,1.,['#a0622c','#7a3c1c'],False)))]
def clogm(q):q.lathe([(.0,0),(.025,.0),(.030,.03),(.012,.05),(.016,.062),(0,.066)],(FINE,'#ffffff'),10)
def robe(q,L=1.05,w=.30): # coat hung by its sleeves over a pole
    n=25
    for sg in(1,-1):
        X,V=np.meshgrid(np.linspace(-w,w,n),np.linspace(0,1,9),indexing='ij');X=X*(1+.35*V*(L>.8));F=.045+.03*V;G=np.stack([X,-V*L,sg*(F*(1-(X/(w*1.36))**4*.8)+.016*V*np.sin(X*34+1.5*np.sin(X*9)))],-1);q.grid(G,np.stack([X,V*L],-1)/.5,(CLOTH,'#ffffff'),flip=sg>0)
        for s in(1,-1):
            X,V=np.meshgrid(np.linspace(w*.9,w+.46,13),np.linspace(0,1,7),indexing='ij');h=.24+.10*((X-w)/.46).clip(0,1);G=np.stack([s*X,-V*h-.06*((X-w)/.46).clip(0,1)**2,sg*(.028+.012*np.sin(V*9+X*13))*(1-(2*V-1)**6)],-1);q.grid(G,np.stack([X,V*h],-1)/.5,(CLOTH,'#ffffff'),flip=(sg>0)!=(s<0))
    q.tube([[-.10,.01,.0],[-.04,-.05,.055],[.05,-.26,.075]],[.018,.02,.02],(CLOTH,'#e8e0d0'),6);q.tube([[.10,.01,0],[.05,-.05,.055],[.0,-.20,.07]],[.018,.02,.02],(CLOTH,'#e8e0d0'),6)
def jacket(q):robe(q,.52,.25)
OLD=['#cfc6b0','#b8ae98','#d8d0be','#8f9aa0','#7a8a94','#a89a7c','#9a7a70','#8a9a7c','#c4b48c']
def d_old(m): # old clothes, sold and lent (uijeon, round the bell)
    rg=m.rg;poles(m,-2.0,2.0,-.35,1.85);poles(m,-2.0,2.0,.25,1.72);R=proto(robe,'robe');J=proto(jacket,'jacket');strew(m,R,[(-1.75+i*.27,1.85,-.35) for i in range(14)],lambda i:rotm(PI/2+rg.normal(0,.25)) if i%5 else rotm(rg.normal(0,.1)),(.92,1.05),OLD);strew(m,J,[(-1.72+i*.25,1.72,.25) for i in range(15)],lambda i:rotm(PI/2+rg.normal(0,.3)) if i%4 else rotm(0),(.9,1.05),OLD+['#c8904c','#7c4a5c','#4a6a5c'])
    matg(m,-2.0,2.0,.55,1.75);Go.stacks(m,-1.9,.2,.88,.02,OLD,hi=(3,9),bands=False);Go.stacks(m,-1.9,-.6,1.30,.02,OLD,hi=(2,6),bands=False)
    for i in range(60):m.push(1.05+rg.normal(0,.30),.03+max(0,.26-.0*i)*rg.random(),1.15+rg.normal(0,.22),rg.uniform(0,6.28),rg.normal(0,.35),rg.normal(0,.35));X,Z=np.meshgrid(np.linspace(-.17,.17,9),np.linspace(-.13,.13,7),indexing='ij');Y=.035*np.sin(X*17+i)*np.cos(Z*19+i*2)+.02*np.sin(Z*31+i);G=np.stack([X,Y,Z],-1);m.grid(G,G[...,[0,2]]*2,(CLOTH,OLD[rg.integers(9)]),flip=True);m.pop()
def puff(q):
    r=np.random.default_rng(8)
    for i in range(6):c=r.normal(0,.019,3);s=r.uniform(.022,.034);q.lathe([(0,-s),(s*.75,-s*.66),(s,0),(s*.75,s*.66),(0,s)],(HANJI,'#ffffff'),6,*c)
def d_wad(m): # raw and carded cotton, seeds, a carding bow (myeonjajeon, by Gwangtonggyo)
    rg=m.rg;matg(m,-2.0,2.0,-.8,1.5);P=proto(puff,'puff');heap(m,P,-1.15,-.05,.62,.62,.012,.085,(1.0,1.5),['#f2eee4','#e8e2d4','#f4f0e8']);heap(m,P,.1,-.25,.48,.42,.012,.085,(1.,1.5),['#efe9dc','#e4dcc8'])
    for i in range(5):Go.basket(m,-1.5+i*.62,1.0,.28,.22,.012);heap(m,P if i%2==0 else proto(juj,'juj'),-1.5+i*.62,1.0,.26,.17 if i%2==0 else .08,.18,.080 if i%2==0 else .03,(.95,1.4) if i%2==0 else (.35,.45),['#f2eee4','#e8e2d4'] if i%2==0 else ['#2a2420','#4a4038','#8a8070'])
    for i in range(16):m.push(1.35+rg.normal(0,.02),.02+.062*(i%8),-.35+.62*(i//8),rg.normal(0,.05));X,Z=np.meshgrid(np.linspace(-.34,.34,12),np.linspace(-.26,.26,9),indexing='ij');e=np.maximum(np.abs(X)/.34,np.abs(Z)/.26);Y=.052*(1-e**8)+.006*np.sin(X*20+i)*np.sin(Z*23+i);m.grid(np.stack([X,Y,Z],-1),np.stack([X,Z],-1),(HANJI,rg.choice(['#f2eee4','#e8e2d4'])),flip=True);m.pop()
    m.tube([[-.35,.05,.45],[-.1,.30,.50],[.45,.42,.55],[.95,.30,.60],[1.05,.12,.62]],[.02,.016,.014,.012,.012],(FINE,'#a87a4c'),7);m.tube([[-.35,.05,.45],[1.05,.12,.62]],.003,(CLOTH,'#e8e0c8'),4);poles(m,-1.9,1.9,-.75,1.6);[m.tube([[-1.8+i*.14,1.59,-.74],[-1.8+i*.14,1.22,-.73],[-1.76+i*.14,1.22,-.73],[-1.76+i*.14,1.59,-.74]],.019,(CLOTH,rg.choice(['#ece6d6','#d8ccb0','#e2d8c0','#8fa0b8'])),6,cap=False) for i in range(26)]
def nuruk(q):q.lathe([(0,.0),(.10,.0),(.118,.008),(.122,.030),(.122,.030),(.112,.046),(.09,.049),(.04,.047),(0,.047)],(EARTH2,'#ffffff'),20,wob=.03,sc=.5)
def d_malt(m): # malt cakes for brewing (eunguk shop, by the silk shop's alley), honey and oil in jars (cheongmil shop)
    rg=m.rg;N=proto(nuruk,'nuruk');nc=[np.array(lin(c))*2.1 for c in('#a89878','#988868','#b8a888','#8a8068')];matg(m,-2.0,.35,-.8,.9)
    for i in range(18):x=-1.80+(i%6)*.27;z=-.55+.30*(i//6);strew(m,N,[(x+rg.normal(0,.008),.014+.049*k,z+rg.normal(0,.008)) for k in range(int(rg.integers(3,9)))],lambda i:rotm(rg.uniform(0,6.28)),(.95,1.04),nc,True)
    poles(m,-1.95,.2,-.85,1.65);[(m.tube([[-1.8+i*.2,1.64,-.84],[-1.8+i*.2,1.0,-.84]],.006,RP,4),strew(m,N,[(-1.8+i*.2-.02,1.45-.24*k,-.80) for k in range(2)],lambda i:rotm(rg.normal(0,.3),PI/2),.9,nc,True)) for i in range(10)]
    strew(m,N,[(-1.75+(i%7)*.27,.02,.62+.27*(i//7)) for i in range(14)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.05)),1.,nc,True);[Go.jar(m,.75+(i%3)*.52,-.55+.52*(i//3),.60-.05*(i%2),0,lid=True) for i in range(6)]
    for i in range(6):Go.jar(m,.75+(i%3)*.52,-.55+.52*(i//3),.60-.05*(i%2),0,lid=True) if 0 else m.lathe([(.17,0),(.19,.012),(.0,.03)],(HANJI,'#e0d0a8'),16,.75+(i%3)*.52,(.60-.05*(i%2))*1.02,-.55+.52*(i//3)) if i%2 else None
    bench(m,.5,2.0,.55,.95,.36);[m.lathe([(0,.0),(.06,.0),(.085,.07),(.075,.14),(.03,.19),(.028,.22),(.04,.235),(0,.235)],(GLAZE,c),14,.66+.21*i,.36,.75) for i,c in enumerate(('#4a2c1a','#d8dcd4','#5a3820','#8fa09a','#4a2c1a','#e4e2d6','#3c2416'))];[m.lathe([(r*.45,0),(r*.8,.035),(r,.06),(r*.95,.06),(0,.018)],(GLAZE,'#d8dcd4'),16,.75+.3*i,.02,1.25) or m.lathe([(r*.86,.048),(0,.050)],(GLAZE,'#c8862c'),14,.75+.3*i,.02,1.25) for i,r in enumerate((.10,.10,.12,.10))];[St.openseom(m,-1.5+i*.55,1.25,lambda m,x,y,z,r:dome(m,x,z,r,r*.55,y,'barley'),.20,.32) for i in range(4)]
def skein(q):
    for k in range(9):a=k*.7;q.tube(np.c_[(.030+.005*np.sin(a))*np.sin(t_:=np.linspace(0,2*PI,17)),-.20+.20*np.cos(t_)+.004*np.sin(a*2),.013*np.cos(a)+.012*np.sin(t_*2+a)],.0062,(CLOTH,'#ffffff'),4,cap=False)
def d_thr(m): # silk thread, hat strings with beads, cords for pouches (jinsajeon, by the State Tribunal)
    rg=m.rg;shade(m,3.9,1.7,1.85,2.2,'cloth','#b09c7c',-.1);tabl(m,-1.85,1.85,-.45,.6,.60);T=.61;C=['#a82c34','#2c4a7c','#d8b040','#3c6a4c','#e8e0d0','#6a3a6c','#c87a94','#1c1a1a','#5a88a0','#c86a2c'];S_=proto(skein,'skein')
    for z,y in((.68,1.74),(-.3,1.82)):hangp(m,-1.85,1.85,y,z);strew(m,S_,[(-1.78+i*.099,y,z) for i in range(37)],lambda i:rotm(rg.normal(0,.6)),(.85,1.15),C)
    strew(m,S_,[(-1.7+i*.14,T+.02+.018*(k),-.05) for i in range(24) for k in range(2)],lambda i:rotm(rg.normal(0,.15),PI/2),.95,C)
    for i in range(16):t=np.linspace(0,2*PI,33);m.push(-1.62+i*.215,T+.006,.36,rg.uniform(0,3));m.tube(np.c_[.075*np.cos(t)*(1+.12*np.sin(3*t)),.0*t+.004,.055*np.sin(t)],.0045,(GLAZE,rg.choice(['#d89030','#3a1c10','#e8dcc0','#7a1c1c'])),5,cap=False);m.pop()
    matg(m,-1.8,1.8,.9,1.6);[coilc(m,-1.6+i*.29,1.10+.27*(k),C[(i*3+k)%10]) for i in range(12) for k in range(2)];strew(m,proto(roll_,'roll_'),[(-1.72+i*.075,T,.18+.0*i) for i in range(46)],lambda i:rotm(0),(1.,1.2),C)
def coilc(m,x,z,c):[m.tube(np.c_[x+np.cos(t)*.09,np.full(17,.03+i*.014),z+np.sin(t)*.09],.008,(CLOTH,c),5,cap=False) for i in range(5) for t in(np.linspace(0,2*PI,17),)]
def umbc(q):q.tube([[0,0,0],[0,.20,0],[0,.72,0],[0,.80,0]],[.006,.018,.040,.008],(HANJI,'#ffffff'),14);q.tube([[0,-.10,0],[0,.0,0],[0,.92,0]],.008,(FINE,'#a87a4c'),6);q.tube([[0,.40,0],[0,.42,0]],.032,(MAT,'#a48a54'),10)
def umbo(q): # open umbrella of oiled paper, handle down
    a=np.linspace(0,2*PI,49);R=np.array([0,.12,.30,.48,.60]);G=np.stack([np.stack([np.sin(a)*r*(1-.012*(np.arange(49)%2)),.0*a-.55*r**1.35+.0,np.cos(a)*r*(1-.012*(np.arange(49)%2))],-1) for r in R],1);U=np.stack([np.tile(a[:,None]*.3,(1,5)),np.tile(R,(49,1))],-1);q.grid(G,U,(HANJI,'#ffffff'),cu=True);q.grid(G-[0,.006,0],U,(HANJI,'#d8c8a0'),cu=True,flip=True);[q.tube([[0,-.02,0],[math.sin(b)*.30,-.118,math.cos(b)*.30],[math.sin(b)*.59,-.285,math.cos(b)*.59]],.004,(FINE,'#b89060'),4) for b in a[:-1:2]];q.tube([[0,.05,0],[0,-.95,0]],.010,(FINE,'#a87a4c'),7)
def lant(q): # lantern of paper on a ribbed frame
    n=12;t=np.linspace(0,2*PI,n*2+1);y=np.linspace(0,.34,8);r=.115*np.sin(np.linspace(.62,PI-.62,8))**.8;G=np.stack([np.stack([np.sin(t)*a,0*t+b,np.cos(t)*a],-1) for a,b in zip(r,y)],1);q.grid(G,np.stack([np.tile(t[:,None]*.1,(1,8)),np.tile(y,(2*n+1,1))],-1)*3,(HANJI,'#ffffff'),cu=True);[q.tube(np.c_[np.sin(b)*(r+.002),y,np.cos(b)*(r+.002)],.0032,(FINE,'#5a3018'),4) for b in t[:-1:2]];[q.lathe([(0,z),(r0,z),(r0,z+.02),(0,z+.02)],(FINE,'#5a3018'),12) for z,r0 in((-.015,.075),(.335,.075))];q.tube([[0,.35,0],[.03,.42,0],[0,.48,0]],.003,(CLOTH,'#7c1c24'),4)
def d_umb(m): # umbrellas, blinds, torches, lanterns (mixed shop beside Hyejeonggyo)
    rg=m.rg;poles(m,-2.0,2.0,-.45,2.0);strew(m,proto(lant,'lant'),[(-1.85+i*.30,1.50-.12*(i%2),-.42) for i in range(13)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.1),['#ece0c4','#c8503c','#e4d4ac','#5a7a9c','#e8dcc0']);strew(m,proto(umbo,'umbo'),[(-1.35,.62,.55),(-.35,.60,.95)],lambda i:rotm(rg.uniform(0,6),1.05-.1*i),1.,['#d0a860','#b88a48'])
    m.lathe([(.18,0),(.24,.10),(.25,.42),(.23,.43),(.2,.06),(0,.05)],(PLANK,'#8a6a48'),20,.45,0,-.1);strew(m,proto(umbc,'umbc'),[(.45+.12*math.cos(i*.9),.14,-.1+.12*math.sin(i*.9)) for i in range(11)],lambda i:rotm(PI/2-i*.9,.14),(.95,1.08),['#c89a50','#b88a48','#7a4a2c','#d0b070'])
    [(m.push(1.05+.13*(i%5),0,-.38+.14*(i//5),0,rg.normal(-.06,.03),rg.normal(0,.04)),m.tube([[0,0,0],[0,1.35+.12*(i%3),0]],.052,(MAT,rg.choice(['#c8ac74','#a88c54','#8a9a5c'])),12),[m.tube([[.056*math.cos(t),y,.056*math.sin(t)] for t in np.linspace(0,2*PI,11)],.006,(CLOTH,'#2c4a7c'),4,cap=False) for y in(.25,1.05)],m.pop()) for i in range(15)]
    matg(m,-.1,2.0,.45,1.6);[m.tube([[.1+(i%7)*.12+(i//7)*.06+a,.05+.075*(i//7)+b,.70],[.1+(i%7)*.12+(i//7)*.06+a*.9,.05+.075*(i//7)+b*.9,1.40]],.0095,(MAT,'#b89c60'),4) for i in range(13) for a,b in[(.022*math.cos(k*2.4)*math.sqrt(k),.018*math.sin(k*2.4)*math.sqrt(k)) for k in range(9)]];[m.push(1.15+.28*(i%3),.03+.055*(i//3),1.1,PI/2+rg.normal(0,.05)) and m.box(-.42,0,-.11,.42,.05,.11,(MAT,rg.choice(['#c8b078','#a89058'])),.02,.3) or m.pop() for i in range(6)]
def crab(q): # shore crab, legs drawn up
    q.lathe([(0,0),(.040,.004),(.052,.014),(.040,.026),(0,.030)],(GLAZE,'#ffffff'),14);[q.tube([[s*.035,.014,-.03+k*.018],[s*.075,.035,-.045+k*.026],[s*.085,.0,-.06+k*.034]],[.007,.006,.002],(GLAZE,'#ffffff'),5) for s in(1,-1) for k in range(4)];[q.tube([[s*.03,.014,.035],[s*.055,.022,.060],[s*.022,.020,.078]],[.008,.012,.004],(GLAZE,'#ffffff'),6) for s in(1,-1)]
def octo(q): # octopus hung up
    q.lathe([(0,.16),(.045,.145),(.058,.09),(.038,.03),(.030,0),(.036,-.02),(0,-.03)],(GLAZE,'#ffffff'),14)
    for k in range(8):a=k*PI/4;c,s=math.cos(a),math.sin(a);q.tube([[c*.025,-.015,s*.025],[c*.045,-.10,s*.045],[c*.03+.01*math.sin(k*2),-.30,s*.03],[c*.045,-.42-.03*(k%3),s*.045],[c*.02,-.45-.03*(k%3),s*.06]],[.014,.012,.009,.005,.002],(GLAZE,'#ffffff'),6)
def clam(q):[q.lathe([(.0,.012),(.018,.010),(.027,.0)],(GLAZE,'#ffffff'),10,0,0,0) for _ in(0,)];q.lathe([(.027,0),(.018,-.008),(0,-.010)],(GLAZE,'#d8d0c0'),10)
def shri(q):t=np.linspace(0,2.4,8);q.tube(np.c_[0*t,.022*np.sin(t),.022*np.cos(t)],np.array([.002,.005,.0065,.007,.006,.005,.0035,.001]),(GLAZE,'#ffffff'),5)
def d_crab(m): # crabs tied in straw, octopus, clams, shrimps, eels in tubs (saengseonjeon, west of the bell)
    rg=m.rg;shade(m,4.1,1.8,1.82,2.18,'mat','#8a764c',-.15);tabl(m,-2.0,2.0,-.5,.5,.52);T=.525;K=proto(crab,'crab');grid_(m,K,-1.95,-.55,-.45,.45,T,.135,3,(.85,1.15),['#6a5a44','#5a5a48','#7a6248'],True,.32);hangp(m,-1.95,1.95,1.70,.66);strew(m,proto(octo,'octo'),[(-1.8+i*.24,1.50,.66) for i in range(8)],lambda i:rotm(rg.uniform(0,6.28)),(.85,1.1),['#a86a64','#8c5450','#b88078'])
    for i in range(7):x=.25+i*.25;m.tube([[x,1.70,.66],[x,1.02,.66]],.006,RP,4);strew(m,K,[(x,1.58-k*.09,.67) for k in range(6)],lambda j:rotm(0,PI/2,rg.normal(0,.2)),.9,['#6a5a44','#7a6248'],True)
    grid_(m,proto(clam,'clam'),-.42,.55,-.42,.42,T,.045,4,(.9,1.3),['#c8bca8','#8a7a68','#a89888','#e0d8c8'],False,.5);heap(m,proto(shri,'shri'),.98,.0,.34,.13,T,.030,(1.,1.5),['#d8a898','#c89484','#e0bcae']);[lay(m,1.42,1.95,-.45,.4,T,c,1.) for c in('#a4a9a8',)]
    for i,x in enumerate((-1.55,-.75,.05,.85,1.62)):
        r=.30;m.lathe([(0,.0),(r*.85,.0),(r,.24),(r*.94,.24),(r*.82,.04),(0,.04)],(PLANK,['#8a6e4c','#7a6040'][i%2]),20,x,0,1.05,wob=.01);m.lathe([(0,.19),(r*.93,.19)],(GLAZE,'#30382f'),20,x,0,1.05)
        if i%2==0:[m.tube([[x+.2*math.cos(a+b*1.1)*(.4+.6*b),.195+.015*math.sin(b*7+a),1.05+.2*math.sin(a+b*1.1)*(.4+.6*b)] for b in np.linspace(0,1,9)],[.004,.014,.017,.017,.016,.014,.010,.006,.002],(GLAZE,rg.choice(['#2a2c24','#3a3a2c','#4a4430'])),7) for a in rg.uniform(0,6.28,9)]
        else:strew(m,K if i==1 else proto(clam,'clam'),[(x+rg.normal(0,.09),.19+.03*rg.random(),1.05+rg.normal(0,.09)) for _ in range(12 if i==1 else 70)],None,1.,['#5a5a48','#7a6248'] if i==1 else ['#4a4438','#6a6050','#a89888'],i==1)
    matg(m,-1.3,1.2,1.45,2.0,0,'#8a7a58');[lay(m,-1.2,1.1,1.5,1.95,.03,c,.95) for c in('#b8964c',)]
def grap(q):
    r=np.random.default_rng(3)
    for y in np.arange(0,.16,.026):k=max(1,int(7*(1-y/.17)));[q.lathe([(0,-.014),(.0105,-.009),(.0145,0),(.0105,.009),(0,.014)],(GLAZE,'#ffffff'),6,math.cos(a+y*40)*.040*(1-y/.17),-y,math.sin(a+y*40)*.040*(1-y/.17)) for a in np.linspace(0,2*PI,k+1)[:-1]]
    q.tube([[0,.0,0],[0,.05,.01]],.003,(BEAM,'#8a7a50'),4)
def waln(q):q.lathe([(0,-.018),(.012,-.014),(.0185,0),(.013,.014),(0,.019)],(BEAM,'#ffffff'),9,wob=.08);q.tube([[.019*math.sin(t),.019*math.cos(t),0] for t in np.linspace(0,2*PI,13)],.0022,(BEAM,'#d8c8b0'),4,cap=False)
def d_nut(m): # wild grapes, walnuts, pine nuts, gingko nuts, dried persimmons, mushrooms, berries: second kind of fruit stand
    rg=m.rg;shade(m,4.2,1.8,1.85,2.2,'mat','#a08c60',-.1);tabl(m,-2.0,2.0,-.45,.62,.55);T=.555;hangp(m,-1.95,1.95,1.74,.70);G=proto(grap,'grap');strew(m,G,[(-1.85+i*.155,1.66-.12*(i%2),.70) for i in range(12)],lambda i:rotm(rg.uniform(0,6.28)),(1.,1.4),['#2a1830','#3a2040','#1e1428'])
    for i in range(10):x=.1+i*.19;m.tube([[x,1.74,.70],[x,1.18,.71]],.004,RP,4);strew(m,proto(mush,'mush'),[(x,1.68-k*.05,.71) for k in range(10)],lambda _:rotm(0,PI/2),.7,['#8a6a44','#a08458','#6a4a30'],True)
    H=[(G,None,.11,(1.,1.3),['#2a1830','#3a2040','#5a3050'],True),(proto(waln,'waln'),0,.036,(.95,1.2),['#b08a5c','#a07848'],False),(proto(juj,'juj'),0,.024,(.75,1.),['#6a4830','#8a6a44'],False),(proto(juj,'juj'),0,.025,(.9,1.1),['#e4d4ac','#d8c494'],False),(proto(persim,'persim'),0,.055,(.62,.75),['#8c4a28','#a05a30','#c89a7c'],True),(proto(mush,'mush'),0,.050,(.9,1.5),['#c8a878','#a88458','#8a6440'],False),(proto(juj,'juj'),0,.025,(.8,1.05),['#a82028','#c83030'],False)]
    for i in range(7):p,_,d,s,c,f=H[i];heap(m,p,-1.70+i*.56,.08,.26,.17,T,d,s,c,f)
    for i in range(7):p,_,d,s,c,f=H[(i*3+1)%7];Go.basket(m,-1.75+i*.58,1.02+.07*(i%2),.27,.22,0);heap(m,p,-1.75+i*.58,1.02+.07*(i%2),.25,.12,.19,d,s,c,f)
    matg(m,-1.7,1.7,1.45,2.05);grid_(m,proto(mush,'mush'),-1.6,-.5,1.5,2.0,.02,.075,2,(1.2,1.9),['#d8c09a','#b89468'],False,.5);heap(m,proto(waln,'waln'),-.05,1.75,.27,.14,.015,.036,(.95,1.2),['#b08a5c','#8a9a50']);grid_(m,G,.4,1.6,1.5,2.0,.05,.10,1,1.2,['#2a1830','#5a3050'],True)
def d_tofu(m): # bean curd, sprouts under a wet cloth, acorn jelly, bean paste blocks: a kitchen booth
    rg=m.rg;hut_(m,3.8,2.2,1.80,'#8c784c');tabl(m,-1.7,1.7,-.25,.5,.62);T=.63
    for b in range(3):x=-1.25+b*.62;m.box(x-.26,T-.005,-.18,x+.26,T+.012,.42,(PLANK,'#b89c74'),.004,.5);[m.box(x-.23+i*.155,T+.012+.072*q,-.14+j*.135,x-.23+i*.155+.148,T+.012+.072*q+.070,-.14+j*.135+.128,(HANJI,['#efe8d8','#e8dfc8','#8a6248'][b]),.010,.2) for i in range(3) for j in range(4) for q in range(1+(i+j+b)%2+(b==0))]
    for i in range(3):x=.55+i*.40;Go.basket(m,x,.12,.17,.14,T);strew(m,proto(sprout,'sprout'),[(x+rg.normal(0,.065),T+.13+rg.uniform(0,.06),.12+rg.normal(0,.065)) for _ in range(120)],None,1.05,['#ece4c0','#e4dcae'])
    hearthc(m,-1.3,-.75,.34,'#e8e0cc');[Go.jar(m,-.35+i*.5,-.8,.62-.07*i,0) for i in range(4)];[m.box(.15+.21*(i%5),.30+.15*(i//5),.95,.34+.21*(i%5),.44+.15*(i//5),1.12,(EARTH2,np.clip(lin('#5a4632')*2.0,0,6)),.025,.2) for i in range(5)];bench(m,-.1,1.4,.9,1.25,.30);[m.lathe([(0,.0),(.24,.0),(.30,.22),(.28,.22),(.23,.04),(0,.04)],(PLANK,'#8a6e4c'),18,-1.45+i*.7,0,1.1) or m.lathe([(0,.17),(.27,.17)],(GLAZE,'#b8b8a8'),18,-1.45+i*.7,0,1.1) or [m.box(-1.45+i*.7-.15+.10*k,.15,1.02,-1.45+i*.7-.06+.10*k,.185,1.18,(HANJI,'#efe8d8'),.01,.2) for k in range(3)] for i in range(2)]
def d_rice3(m): # rice dealer's floor before the shop: one wide stack, winnowing on a mat, emptied sacks
    sacks(m,-1.5,-.95,0,4,1,2);[osack(m,-1.9+i*.58,-.05+.07*(i%2),k,.27,.46) for i,k in enumerate(('rice','brown','rice','rice'))];matg(m,-.1,2.2,-.15,1.5);m.lathe([(.52,0),(.40,.16),(.20,.30),(0,.36)],g_('rice'),30,.65,.012,.45,sc=.2,wob=.05);m.lathe([(.36,0),(.24,.12),(0,.24)],g_('brown'),26,1.62,.012,.35,sc=.2,wob=.05);ki(m,.7,1.12,.012,'rice',.2);ki(m,1.35,1.08,.012,None,-.4);[meas(m,-.0+.34*i,1.25,'rice',.012,.12+.03*i) for i in range(2)];St.emptyseom(m,-1.55,.95,0,5);St.emptyseom(m,-.75,1.05,0,3);strew(m,proto(broom,'broom'),[(2.1,.02,.9)],lambda i:rotm(.4,PI/2),1.);gbask(m,1.9,1.15,'rice')
def d_grain2(m): # grain in shallow baskets and small sacks, seeds, bundles of millet ears
    K=['millet','red','soy','mung','black','sorghum','barley','buck','sesame','perilla','rice'];rg=m.rg;tabl(m,-1.9,1.9,-.55,.35,.42);[gbask(m,-1.62+.36*(i%10),-.32+.42*(i//10),K[(i*7)%11],.165,.12,.425) for i in range(20)];[osack(m,-1.85+i*.53,.75+.08*(i%2),K[(i*4+2)%11],.21,.30) for i in range(8)];matg(m,-1.9,1.9,1.1,1.85);[m.lathe([(.23,0),(.15,.08),(0,.14)],g_(K[(i*3+1)%11]),20,-1.55+.52*i,.012,1.45,sc=.2,wob=.06) for i in range(7)];poles(m,-1.9,1.9,-.7,1.6)
    for i in range(12): # ears of millet and sorghum, maize was still rare
        x=-1.8+i*.32;r=rg.uniform(.7,1.);[m.tube([[x+a*.2,1.60,-.69],[x+a,1.38,-.69+b],[x+a*1.9,1.08-.05*r,-.69+2*b]],[.004,.006,.017],(EARTH2,np.clip(lin(['#c89838','#8a4a30','#b8a048'][i%3])*2.,0,6)),5) for a,b in rg.normal(0,.030,(9,2))]
# ---- porters' back-frames set down in the road
def jige(m,load):
    rg=m.rg;W_=(FINE,'#9a7a54');m.push(0,0,0,0,-.30)
    for s in(1,-1):m.tube([[s*.30,0,0],[s*.20,.55,.01],[s*.10,1.25,0]],[.026,.024,.018],W_,8,seg=.2);m.tube([[s*.235,.42,0],[s*.24,.50,.28],[s*.24,.56,.52]],[.022,.019,.012],W_,7,seg=.15)
    [m.box(-w,y,-.012,w,y+.035,.012,W_,.005) for y,w in((.38,.25),(.70,.19),(1.0,.14))];load(m);[m.tube([[x,.5,.03],[x,1.05,.06],[x,1.07,.44],[x,.55,.48]],.007,RP,5) for x in(-.2,.2)];m.pop();m.tube([[0,0,-.72],[0,1.02,-.29]],.017,W_,7);m.solid(-.35,-.5,.35,.5,0,1.3)
def x_jpot(m):jige(m,lambda m:[Go.jar(m,(i%3-1)*.27+(i//3)*.10,.24,.40-.03*(i%2),.52+.34*(i//3),lid=False) for i in range(5)])
def x_jbas(m):jige(m,lambda m:[Go.basket(m,(i%2-.5)*.42,.24,.24-.006*(i//2),.2,.52+.085*(i//2)) for i in range(14)]+[strew(m,proto(broom,'broom'),[(-.3+.12*k,.9,.05) for k in range(6)],lambda i:rotm(m.rg.uniform(0,6),0,m.rg.normal(0,.08)),.8)])
def x_jsak(m):jige(m,lambda m:[m.scatter(St.seom(k),[rotm(0)*.92],[(0,.53+.20*k,.24)],.1,cols=[lin('#d4bc86')]) for k in range(2)])
def x_jveg(m):jige(m,lambda m:[rads(m,-.42,.42,.02,.50,.54,5),matr_(m)])
def matr_(m):m.tube([[-.46,1.03,.24],[.46,1.03,.24]],.02,(MAT,'#c8b078'),7)
def x_dry(m): # fish and radish leaves drying on a rack
    rg=m.rg;poles(m,-1.0,1.0,0,1.55);hang_(m,-.95,.0,1.53,0,DRY,1.2,.10);strew(m,proto(leafp,'leafp'),[(.08+rg.uniform(0,.85),1.50-rg.uniform(0,.45),rg.normal(0,.03)) for _ in range(90)],lambda i:rotm(rg.uniform(0,6.28),1.4+rg.normal(0,.3)),(.9,1.6),['#6a7a3c','#7f8f48','#5a6034','#8a8a4c'])
NEW={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__module__','')==__name__ and k[:2] in('d_','x_')}
Mk.MOD.update(NEW)
if __name__=='__main__':
    import sys;Mk.main(sys.argv[1:] or list(NEW) if sys.argv[1:]!=['all'] else [])
