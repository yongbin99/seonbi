"""What stands inside the shops of the long rows (Unreal version): one set for each trade, in the measures of blend/shop.py. python3 blend/stock.py [names] -> $HANYANG_WORK/b/M_i_*.pkl
The licensed shops kept their stock on shelves and in the room behind; which goods lay on which shelf is not recorded: the arrangement is a guess after the wares each trade sold."""
from wares import *
import sys,pickle,shop as Sh
F,B0=Go.F,Go.B0;X=np.linspace(-Sh.W/2+.10,Sh.W/2-.10,5);zm=-.55;PI=math.pi
def seat(m,mat='#efe2c0'): # the merchant's place in the third bay: mat, low desk, money chest, lamps, brazier, pipe
    Go.X=X;Go.desk(m,X[2]+1.0,1.75,.12);Go.chest(m,X[2]+2.25,.30,-.1);Go.lamp(m,(X[1]+X[2])/2,1.98,1.9,.42);Go.lamp(m,(X[2]+X[3])/2,1.98,.4,.42);Go.brazier(m,X[2]+1.95,1.35);Go.pipe(m,X[2]+1.35,F,2.0,.5)
    m.scatter(proto(Go.coins),[rotm(m.rg.normal(0,.12)) for _ in range(9)],[[X[2]+.32,F+.027*(i//3),1.35+.031*(i%3)] for i in range(9)],.15,cols=[[1.7,1.45,1.0]]*9);m.quad([X[2]+.45,F+.004,.75],[X[2]+.45,F+.004,2.25],[X[2]+1.95,F+.004,2.25],[X[2]+1.95,F+.004,.75],(MAT,mat),seg=.4)
def racks(m,f,bays=(0,2,3)): # shelves on the plank wall; f(x, y, z, number of the board, running number) puts one thing in each place, d wide
    n=0
    for i in bays:
        a,b=X[i]+.22,X[i+1]-.22;ys=[F+.10,F+.62,F+1.10,F+1.56];Go.shelf(m,a,b,zm+.09,zm+.44,ys,F,F+1.95)
        for j,y in enumerate(ys):
            g=f(j) or (.5,lambda *_:None);k=max(1,int((b-a-.06)/g[0]))
            for q in range(k):
                if m.rg.random()<.93:g[1](a+.03+(q+.5)*(b-a-.06)/k,y,zm+.27,n)
                n+=1
def rail(m,i,z,y=1.80,a=.3,b=.35):x0,x1=X[i]+a,X[i+1]-b;m.tube([[x0-.1,F+y,z],[x1+.1,F+y,z]],.018,(FINE,'#b89870'),8);return x0,x1,F+y
def floor_(i,a=.35,b=.4):return X[i]+a,X[i+1]-(b if i<3 else 1.45)
def back(m,cols=('#c8b890','#b8a888')):Go.store(m,list(cols))
def box_(m,x,y,z,w,h,d,c,lid=True):m.push(x,y,z,m.rg.normal(0,.04));m.box(-w/2,0,-d/2,w/2,h,d/2,(FINE,c),.006,.3);lid and m.box(-w/2-.006,h-.05,-d/2-.006,w/2+.006,h+.004,d/2+.006,(FINE,c),.005,.3);m.pop()
def nook(m,f): # beside the merchant, at the open front of the third bay
    [f(X[2]+x,z,i) for i,(x,z) in enumerate(((2.68,.98),(2.52,1.52),(2.70,2.05)))]
def on(m,y,f,*a):m.push(0,y,0);f(m,*a);m.pop() # things of market.py that stand at height 0
def i_rice(m):
    rg=m.rg;seat(m)
    for i in(0,3):
        a,b=floor_(i);n=3 if i==0 else 2;St.heapseom(m,(a+b)/2,.02,F,n,1,4,turn=rg.normal(0,.02));St.heapseom(m,(a+b)/2+.05,.62,F,n,1,3 if i else 2,turn=rg.normal(0,.03));[osack(m,a+.25+k*.62,1.30+.06*(k%2),('rice','brown','rice','barley')[k%4],.26,.44,F) for k in range(4 if i==0 else 3)]
    racks(m,lambda j:(.44,lambda x,y,z,n:(meas(m,x,z,'rice',y,.13) if n%3 else ki(m,x,z,y+.02))) if j<2 else (.36,lambda x,y,z,n:Go.basket(m,x,z,.16,.15,y)),(2,));St.heapseom(m,X[1]+.62,.35,B0,1,1,4,turn=PI/2);St.heapseom(m,X[1]+.62,1.25,B0,1,1,3,turn=PI/2);[ki(m,X[0]+.5+.5*i,1.95,F+.02+.02*i,'rice' if i==0 else None) for i in range(3)];nook(m,lambda x,z,i:osack(m,x,z,('brown','rice','rice')[i],.24,.42-.05*i,F));back(m)
def i_grain(m):
    K=['millet','red','soy','mung','black','sorghum','barley','buck','sesame','perilla','rice'];seat(m);racks(m,lambda j:(.40,lambda x,y,z,n:gbask(m,x,z,K[(n*7)%11],.155,.13,y)) if j<3 else (.46,lambda x,y,z,n:Go.jar(m,x,z,.30,y)))
    for i in(0,3):
        a,b=floor_(i);k=int((b-a)/.56);[osack(m,a+.25+q*.56,.42+.60*r+.05*(q%2),K[(q*3+r*5+i)%11],.24,.40-.05*r,F) for r in range(3) for q in range(k)]
    [Go.jar(m,X[1]+.38,z,h,B0) for z,h in((-.1,.72),(.50,.66),(1.05,.58))];nook(m,lambda x,z,i:osack(m,x,z,('soy','millet','red')[i],.23,.40-.05*i,F));back(m)
def i_prov(m): # oil, honey, soy, malt, salt, dried fruit and vegetables
    rg=m.rg;seat(m);rows=[(.30,lambda x,y,z,n:Go.jar(m,x,z,.24+.05*(n%3),y,(GLAZE,['#4a2c1a','#684428','#3c2416','#c8ccba'][n%4]))),(.40,lambda x,y,z,n:(Go.basket(m,x,z,.16,.13,y),heap(m,proto([juj,chil,mush,chest_][n%4],['juj','chil','mush','chest_'][n%4]),x,z,.14,.07,y+.10,.028,(.9,1.2),[['#8a2c1c'],['#b8322a'],['#c8b08a'],['#6a3a1c']][n%4]))),(.27,lambda x,y,z,n:m.scatter(proto(nuruk,'nuruk'),[rotm(0)]*3,[(x,y+.050*k,z) for k in range(3)],.1,cols=[lin('#c8a870')]*3)),(.52,lambda x,y,z,n:Go.basket(m,x,z,.21,.22,y))]
    racks(m,lambda j:rows[j])
    for i in(0,3):
        a,b=floor_(i);k=int((b-a)/.48);[Go.jar(m,a+.22+q*.48,.45,.62-.05*((q+i)%3),F) for q in range(k)];[osack(m,a+.25+q*.60,1.02,('soy','red','rice','mung')[(q+i)%4],.23,.36,F) for q in range(int((b-a)/.60))];[Go.basket(m,a+.25+q*.55,1.62,.23,.17,F) for q in range(int((b-a)/.55))]
        x0,x1,y=rail(m,i,1.35,1.85,b=.35 if i==0 else 1.45);[strew(m,proto(leafp,'leafp'),[(x+rg.normal(0,.03),y-.05-.045*q,1.35+rg.normal(0,.03)) for q in range(12)],lambda i_:rotm(rg.uniform(0,6.28),1.4+rg.normal(0,.3)),(.7,1.),['#8a8a4c','#a89a5c','#74783c']) for x in np.arange(x0,x1,.24)]
    [Go.jar(m,X[1]+.40,z,h,B0) for z,h in((-.05,.90),(.72,.82),(1.42,.62))];nook(m,lambda x,z,i:Go.jar(m,x,z,.52-.08*i,F,lid=i==0) if i<2 else (Go.basket(m,x,z,.21,.16,F),heap(m,proto(juj,'juj'),x,z,.19,.09,F+.12,.022,(.9,1.2),['#8a2c1c','#a03824'])));back(m)
def i_pot(m):
    rg=m.rg;seat(m);J=['#4a2c1a','#5a3820','#3c2416','#684428'];W_=['#d8dcd4','#cdd4cc','#e4e2d6','#b8c0b0'];racks(m,lambda j:[(.42,lambda x,y,z,n:Go.jar(m,x,z,.36,y,(GLAZE,J[n%4]))),(.21,lambda x,y,z,n:bowls(m,x,z,y,3+(n*7)%5,.082,W_[n%4])),(.21,lambda x,y,z,n:bowls(m,x,z,y,2+(n*5)%5,.090,W_[(n+1)%4])),(.36,lambda x,y,z,n:Go.jar(m,x,z,.27,y,(GLAZE,'#c8ccba' if n%2 else J[n%4])))][j])
    for i in(0,3):a,b=floor_(i);[Go.jar(m,a+.26+q*w,z,h-.04*((q*3+i)%3),F,(GLAZE,J[(q+i)%4]),lid=(q+r)%2==0) for r,(z,h,w) in enumerate(((.45,.74,.60),(1.05,.56,.48),(1.55,.40,.36))) for q in range(int((b-a)/w))]
    [Go.jar(m,X[1]+.42,z,h,B0) for z,h in((.0,.98),(.80,.90),(1.55,.70))];nook(m,lambda x,z,i:[bowls(m,x+a,z+b,F,3+(i*3+j)%4,.095,W_[(i+j)%4]) for j,(a,b) in enumerate(((-.12,0),(.12,.05)))]);back(m)
def brs(m,x,z,y,r,n,b=(BRONZE,[3.6,2.7,1.25])):[m.lathe([(r*.5,0),(r*.58,.012),(r*.96,r*.40),(r,r*.55),(r*.95,r*.55),(r*.86,r*.34),(0,.02)],b,18,x+m.rg.normal(0,.003),y+k*r*.30,z) for k in range(n)]
def i_iron(m): # ironmonger and brass
    rg=m.rg;seat(m);[tools(m,X[i]+.3,X[i+1]-.3,F+1.52,zm+.49,.17) for i in(0,2,3)];racks(m,lambda j:[(.62,lambda x,y,z,n:cald(m,x,z,.24,y)),(.26,lambda x,y,z,n:brs(m,x,z,y,.10+.015*(n%2),2+(n*3)%5)),(2.6,lambda x,y,z,n:irons(m,x-1.2,x+1.2,z,y)),(.30,lambda x,y,z,n:brs(m,x,z,y,.125,1+(n*5)%4))][j])
    for i in(0,3):
        a,b=floor_(i);[cald(m,a+.35+q*.74,.52+r*.72,.33-.03*((q+r)%3),F+h) for r in range(2) for q in range(int((b-a)/.74)) for h in((0,.27) if (q+r)%2 else (0,))];x0,x1,y=rail(m,i,1.5,1.85,b=.35 if i==0 else 1.45);tools(m,x0,x1,y,1.5,.16);tabl(m,a,b,1.75,2.15,.30,F);irons(m,a+.1,b-.1,1.95,F+.31)
    nook(m,lambda x,z,i:[cald(m,x,z,.24-.03*i,F+.19*k) for k in range(3-i)]);back(m,('#8a8478','#6a6458'))
def i_med(m): # druggist: walls of small drawers, packets of paper overhead
    rg=m.rg;seat(m)
    for i in(0,2,3):
        a,b=X[i]+.2,X[i+1]-.2;z=zm+.12;m.box(a,F,zm+.06,b,F+1.78,zm+.44,(FINE,'#6a4028'),.006,.4);n=int((b-a)/.215)
        for q in range(n):
            for r in range(9):x=a+.03+(q+.5)*(b-a-.06)/n;w=(b-a-.06)/n/2-.008;y=F+.05+r*.19;m.box(x-w,y,zm+.43,x+w,y+.172,zm+.455,(FINE,['#8a5a38','#94623e','#7e5030'][(q*5+r*3)%3]),.004,.25);m.lathe([(0,0),(.010,.004),(.012,.012),(0,.018)],(BRONZE,'#b89a58'),8,x,y+.045,zm+.462);m.box(x-.030,y+.095,zm+.455,x+.030,y+.150,zm+.458,(HANJI,'#e8dcc0'),0,.1)
        for z,yy in((.75,1.90),(1.30,1.95)):
            x0,x1,y=rail(m,i,z,yy,b=.35 if i<3 else 1.45);strew(m,proto(packt,'packt'),[(x,y-.09-.16*(k%2),z) for k,x in enumerate(np.arange(x0,x1,.085))],lambda q:rotm(rg.normal(0,.3)),(.9,1.3),['#e8dcc0','#dcccaa','#f0e6d0'])
    for i in(0,3):
        a,b=floor_(i);[Go.tray(m,a+q*.62,a+.56+q*.62,.55+r*.58,1.02+r*.58,F,.05) for r in range(2) for q in range(int((b-a)/.62))];[strew(m,proto([root_,slic][(q+r)%2],['root_','slic'][(q+r)%2]),[(a+.28+q*.62+rg.uniform(-.22,.22),F+.03+.012*rg.random(),.78+r*.58+rg.uniform(-.18,.18)) for _ in range(46)],lambda k:rotm(rg.uniform(0,6.28)),(.8,1.3),[['#c8a878'],['#8a6a44'],['#d8c8a4'],['#a87848']][(q*3+r)%4]) for r in range(2) for q in range(int((b-a)/.62))]
        [Go.jar(m,a+.18+q*.36,1.95,.26,F) for q in range(4)]
    nook(m,lambda x,z,i:(Go.tray(m,x-.24,x+.24,z-.2,z+.2,F,.05),strew(m,proto([root_,slic][i%2],['root_','slic'][i%2]),[(x+rg.uniform(-.19,.19),F+.03+.012*rg.random(),z+rg.uniform(-.15,.15)) for _ in range(40)],lambda k:rotm(rg.uniform(0,6.28)),(.8,1.3),[['#c8a878','#d8c8a4','#8a6a44'][i]])));back(m)
def i_lac(m): # chests, wardrobes, small tables
    rg=m.rg;seat(m);C=['#7a4426','#6a2c1c','#8a5a34','#3c2018']
    for i in(0,2,3):
        a,b=X[i]+.55,X[i+1]-.45;[(chestk(m,x,-.18,.86,.64,.42,F,0,C[(k+i)%4]),chestk(m,x,-.18,.84,.60,.40,F+.66,0,C[(k+i)%4]),k%2==0 and box_(m,x,F+1.28,-.18,.52,.26,.30,C[(k+1)%4])) for k,x in enumerate(np.arange(a,b,.92))]
    for i in(0,3):a,b=floor_(i);[chestk(m,a+.45+q*.95,.62,.80,.58,.42,F,rg.normal(0,.05),C[(q+i+2)%4]) for q in range(int((b-a)/.95))];[table_(m,a+.28+q*.52,1.40+.45*r,F,rg.uniform(0,1),.20,['#5a2416','#2a1810'][q%2]) for r in range(2) for q in range(int((b-a)/.52))]
    [table_(m,X[1]+.42,.1+.55*q,B0+.0,0,.21) for q in range(3)];nook(m,lambda x,z,i:table_(m,x,z,F,0,.20,['#5a2416','#2a1810'][i%2]));back(m,('#a8805c','#8a6444'))
def i_hat(m): # hats on their boxes, shoes, cords, ornaments
    rg=m.rg;seat(m);H=proto(hatg,'hatg');K=proto(kshoe,'kshoe');SH=['#2a2422','#7a2c34','#3a4a68','#c8b48a']
    def hb(x,y,z,n):m.lathe([(.15,0),(.15,.15),(0,.15)],(HANJI,['#c8a878','#b08a5c'][n%2]),16,x,y,z);m.scatter(H,[rotm(0)],[(x,y+.155,z)],.1,cols=[lin('#1c1a1a')])
    racks(m,lambda j:(.46,hb) if j in(0,2) else (.27,lambda x,y,z,n:[strew(m,K,[(x+s*.05,y,z+d) for s in(1,-1)],lambda i:rotm(0),1.,[SH[n%4]]) for d in(-.08,.10)]) if j==1 else (.40,lambda x,y,z,n:box_(m,x,y,z,.32,.20,.26,['#7a4426','#a07048'][n%2])))
    for i in(0,3):
        a,b=floor_(i);[hb(a+.25+q*.50,F,.45+.52*r,q) for r in range(2) for q in range(int((b-a)/.50))];Go.tray(m,a,b,1.45,1.95,F,.04);strew(m,K,[(a+.12+q*.17,F+.02,1.6+.22*r) for r in range(2) for q in range(int((b-a-.1)/.17))],lambda i_:rotm(rg.normal(0,.05)),1.,SH)
        x0,x1,y=rail(m,i,1.2,1.9,b=.35 if i==0 else 1.45);[m.tube([[x,y,1.2],[x+.01,y-.55-rg.uniform(0,.2),1.21]],.006,(CLOTH,rg.choice(['#a82c34','#2c4a7c','#d8b040','#3c6a4c','#e8e0d0','#6a3a6c'])),4) for x in np.arange(x0,x1,.055)]
    nook(m,lambda x,z,i:[hb(x,F+.17*k,z,i+k) for k in range(1)]);back(m)
def i_old(m): # clothes sold second-hand and lent out
    rg=m.rg;seat(m);C=['#e8e0cc','#d8d0b8','#8fa0b8','#4a5a74','#a8b89a','#c89a9a','#6a4a58','#e0d0a0'];racks(m,lambda j:(3.,lambda x,y,z,n:Go.stacks(m,x-1.3,x+1.3,z,y,C,(3,6),bands=False)))
    for i in(0,3):
        for z,yy in((.55,1.78),(1.20,1.84)):x0,x1,y=rail(m,i,z,yy,a=.55,b=.55 if i==0 else 1.55);strew(m,proto(robe,'robe'),[(x,y,z) for x in np.arange(x0,x1+.05,.36)],lambda q:rotm(rg.normal(0,.10)),(.88,1.0),C)
        a,b=floor_(i);Go.stacks(m,a,b,1.85,F,C,(2,6),bands=False)
    [chestk(m,X[1]+.42,z,.7,.5,.4,B0,PI/2) for z in(.1,.95)];nook(m,lambda x,z,i:Go.stacks(m,x-.28,x+.28,z,F,C,(3-i%2,6),bands=False));back(m,('#8fa0b8','#d8d0b8'))
def i_san(m): # sundries: horsehair, paper, pouches, boxes, books, brushes
    rg=m.rg;seat(m);Q=['#f0e8d4','#e4d8bc','#2c3a5c','#b08a5c','#7a2c34'];racks(m,lambda j:[(.36,lambda x,y,z,n:box_(m,x,y,z,.30,.24,.28,['#7a4426','#a07048','#5a2c18'][n%3])),(.24,lambda x,y,z,n:[m.box(x-.09,y+.026*k,z-.13,x+.09+.004*(k%2),y+.026*k+.023,z+.12,(HANJI,Q[(n+k//3)%5]),.003,.3) for k in range(4+(n*5)%8)]),(3.,lambda x,y,z,n:strew(m,proto(Go.prollf,'prollf'),[(x-1.25+.07*q+.035*(k%2),y+.032+.056*k,z) for k in range(4) for q in range(36-k)],lambda i:rotm(0),1.,Q[:2]+['#d8a0a0','#a8b8c8'])),(.30,lambda x,y,z,n:Go.basket(m,x,z,.13,.14,y))][j])
    for i in(0,3):
        x0,x1,y=rail(m,i,.75,1.9,b=.35 if i==0 else 1.45);strew(m,proto(pouch,'pouch'),[(x,y-.06-.12*(k%2),.75) for k,x in enumerate(np.arange(x0,x1,.10))],lambda q:rotm(rg.normal(0,.4)),(.9,1.25),['#8c3a3c','#3c4c68','#4a6450','#b89a58','#5c4460','#d8d0bc']);x0,x1,y=rail(m,i,1.35,1.9,b=.35 if i==0 else 1.45);strew(m,proto(tail,'tail'),[(x,y,1.35) for x in np.arange(x0,x1,.19)],lambda q:rotm(rg.normal(0,.5)),(.85,1.1),['#14100e','#2a1e16','#d8ccb8','#4a3626'])
        a,b=floor_(i);[box_(m,a+.22+q*.46,F,.42,.40,.30+.05*(q%3),.34,['#7a4426','#a07048','#5a2c18'][q%3]) for q in range(int((b-a)/.46))];Go.stacks(m,a,b,1.05,F,['#d8d0bc','#8fa0b8','#a8b89a'],(2,5));Go.tray(m,a,b,1.5,1.95,F,.05);strew(m,proto(roll_,'roll_'),[(a+.08+q*.075,F+.02,1.6+.10*r) for r in range(3) for q in range(int((b-a-.1)/.075))],None,1.2,['#a82c34','#2c4a7c','#d8b040','#e8e0d0','#3c6a4c'])
    nook(m,lambda x,z,i:[box_(m,x,F+.20*k,z,.36-.05*k,.19,.27,['#7a4426','#a07048','#5a2c18'][(i+k)%3]) for k in range(3-i)]);back(m)
def i_tob(m):
    rg=m.rg;seat(m);LC=['#a8742e','#8a5a24','#b8863c'];racks(m,lambda j:(.46,lambda x,y,z,n:(m.box(x-.20,y,z-.13,x+.20,y+.12,z+.13,(CLOTH,LC[n%3]),.03,.12),m.box(x-.19,y+.125,z-.12,x+.19,y+.24,z+.12,(CLOTH,LC[(n+1)%3]),.03,.12))) if j<3 else (.38,lambda x,y,z,n:Go.basket(m,x,z,.17,.17,y)))
    for i in(0,3):
        for z,yy in((.45,1.92),(1.0,1.95),(1.55,1.92)):x0,x1,y=rail(m,i,z,yy,b=.35 if i==0 else 1.45);leaves(m,x0,x1,y,z,.05)
        a,b=floor_(i);[(m.push(a+.25+q*.50,F+.12*h,.55+.42*r,rg.normal(0,.06)),m.box(-.21,0,-.15,.21,.11,.15,(CLOTH,LC[(q+h)%3]),.03,.12),m.pop()) for r in range(2) for q in range(int((b-a)/.50)) for h in range(3-r)];[Go.pipe(m,a+.1,F+.012*(k%3),1.62+k*.05,0) for k in range(8)]
    nook(m,lambda x,z,i:[(m.push(x,F+.12*k,z,rg.normal(0,.06)),m.box(-.21,0,-.15,.21,.11,.15,(CLOTH,LC[(i+k)%3]),.03,.12),m.pop()) for k in range(4-i)]);back(m)
def i_wood(m): # turned bowls, trays, straw and bamboo work, umbrellas
    rg=m.rg;seat(m);racks(m,lambda j:[(.40,lambda x,y,z,n:Go.basket(m,x,z,.17,.18,y)),(.36,lambda x,y,z,n:[m.lathe([(.07,0),(.08,.01),(.145,.05),(.15,.07),(.14,.07),(.08,.025),(0,.02)],(FINE,['#b08050','#8a5a34','#6a2c1c'][n%3]),18,x,y+.026*k,z) for k in range(3+n%5)]),(.30,lambda x,y,z,n:strew(m,proto(ladle,'ladle'),[(x-.08,y+.03*k,z) for k in range(4)],lambda i:rotm(PI/2+rg.normal(0,.1)),1.1,['#c89a60','#a8744a'])),(.52,lambda x,y,z,n:Go.basket(m,x,z,.21,.22,y))][j])
    for i in(0,3):
        a,b=floor_(i);[Go.basket(m,a+.3+q*.62,.50,.29-.008*k,.24,F+.085*k) for q in range(int((b-a)/.62)) for k in range(4+(q*3+i)%4)];[(m.push(a+.12+.19*q,F,1.05,0,rg.normal(-.05,.02),rg.normal(0,.04)),m.tube([[0,0,0],[0,1.15+.1*(q%3),0]],.080,(MAT,['#d8c08a','#c8ac74','#b89c68'][q%3]),12),m.pop()) for q in range(int((b-a)/.38))];coil(m,a+.3,1.75,F,.20,7);coil(m,a+.85,1.75,F,.18,5)
        x0,x1,y=rail(m,i,1.45,1.9,b=.35 if i==0 else 1.45);strew(m,proto(shoe,'jipsin'),[(x,y-.10-.16*k,1.45) for x in np.arange(x0,x1,.14) for k in range(3)],lambda q:rotm(rg.normal(0,.2),-PI/2+rg.normal(0,.1)),(.95,1.05),['#d2b87c','#c4a868','#dcc68e'])
    strew(m,proto(broom,'broom'),[(X[1]+.30+.04*(k%3),B0,-.2+.12*k) for k in range(10)],lambda q:rotm(rg.uniform(0,6)),1.);nook(m,lambda x,z,i:[Go.basket(m,x,z,.23-.007*k,.19,F+.07*k) for k in range(5-i)]);back(m)
def cloth_shop(kind): # the sets of the shops at the crossroads, without their signboards
    def f(m):raise NotImplementedError
    f.kind=kind;return f
i_cot,i_silk,i_col,i_ram,i_paper,i_fish=[cloth_shop(k) for k in('cotton','silk','tabby','ramie','paper','fish')]
ALL={k:v for k,v in list(globals().items()) if k[:2]=='i_' and callable(v)}
def build(k):
    f=ALL[k];s=Go.signs;Go.signs=lambda *a:None
    try:
        if hasattr(f,'kind'):return Go.build(f.kind,11)
        m=Mesh(sum(map(ord,k))*7+3);f(m);return m
    finally:Go.signs=s
if __name__=='__main__':
    import time
    for k in sys.argv[1:] or ALL:
        t=time.time();m=build(k);e=m.expand();p=m.arrays()[0]
        for q in(m.p,):[np.add(a,[0,0,-.4],out=a) if isinstance(a,np.ndarray) and a.dtype==float else None for a in q]
        for i in m.inst:i[3][:]=np.asarray(i[3])+[0,0,-.4]
        a=m.arrays()[0];e=m.expand();a=np.concatenate([a,e[0]]) if e is not None and len(e[0]) else a;pickle.dump(m,open(f'{WK}/b/M_{k}.pkl','wb'));print(f'{k:8s} {sum(len(x) for x in m.t)+(0 if e is None else len(e[4])):7d} triangles {a.min(0).round(2)} {a.max(0).round(2)} {time.time()-t:.1f} s',flush=True)
