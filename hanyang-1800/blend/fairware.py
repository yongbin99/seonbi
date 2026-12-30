# Wares of the two great unlicensed markets, Chilpae (fish, rice, cloth) and Ihyeon (greens, fruit): "greens of the eastern district, fish of Chilpae". python3 blend/fairware.py [names]
# That these were sold there is recorded in general; how they were laid out is guessed. Same measures as in market.py: x along the street, buyers at +z.
from wares import *
import market as Mk
def tub(m,x,z,r=.33,h=.26,y=0,c='#8a6e4c',w='#38443e',lv=.72):
    m.lathe([(0,.0),(r*.84,.0),(r,h),(r*.94,h),(r*.82,.04),(0,.04)],(PLANK,c),20,x,y,z,wob=.01)
    if w:m.lathe([(0,h*lv),(r*.92,h*lv)],(GLAZE,w),20,x,y,z)
def ray(q): # skate laid flat, back up
    a=np.linspace(0,2*PI,33);t=np.linspace(0,1,7);A,T=np.meshgrid(a,t,indexing='ij');R=.19*(1+.42*np.abs(np.sin(A))**3-.10*np.cos(2*A)+.12*np.maximum(0,np.cos(A))**6);X=np.sin(A)*R*T;Z=np.cos(A)*R*T;Y=.004+.030*(1-T**1.6)+.006*np.sin(A*2)*T;q.grid(np.stack([X,Y,Z],-1),np.stack([X,Z],-1)*4,(GLAZE,'#ffffff'));q.grid(np.stack([X,Y*0+.001,Z],-1),np.stack([X,Z],-1)*4,(GLAZE,'#e8dcd0'),flip=True)
    q.tube([[0,.012,-.15],[.01,.008,-.28],[-.01,.006,-.42]],[.012,.007,.002],(GLAZE,'#ffffff'),6)
def codf(q): # big gutted cod or sea bass: heavy head, belly, forked fins
    def f(P):return np.minimum(ell(P,(0,.045,.05),(.058,.055,.20)),ell(P,(0,.045,-.17),(.024,.030,.14)))
    sculpt(q,f,(-.08,-.02,-.34),(.08,.12,.28),.014,(GLAZE,'#ffffff'));q.grid(np.array([[[0,.010,-.36],[0,.085,-.38]],[[0,.030,-.29],[0,.062,-.29]]]),np.zeros((2,2,2)),(GLAZE,'#c8c4b8'));q.grid(np.array([[[.002,.010,-.36],[.002,.085,-.38]],[[.002,.030,-.29],[.002,.062,-.29]]]),np.zeros((2,2,2)),(GLAZE,'#c8c4b8'),flip=True)
def pollk(q): # twenty dried pollack tied together
    r=np.random.default_rng(4)
    for i in range(20):x=(i%5-2)*.040;y=.022+(i//5)*.034;q.tube([[x,y,-.21],[x+r.normal(0,.004),y,-.05],[x,y+.004,.10],[x,y,.20]],[.006,.020,.021,.010],(EARTH2,'#ffffff'),6)
    for z in(-.12,.09):q.tube([[-.10,0,z],[-.105,.13,z],[.105,.13,z],[.10,0,z]],.006,(MAT,'#c8b078'),5)
def parsl(q): # sheaf of water parsley or spring onions: pale stems, leafy tops, tied
    r=np.random.default_rng(6)
    for i in range(34):
        a=i*2.4;d=.034*math.sqrt(i/34);x,y=math.cos(a)*d,math.sin(a)*d+.036;u,v=r.normal(0,.030,2);q.tube([[x,y,-.20],[x*.8,y,0],[x*1.3+u*.5,y+abs(v)*.4,.16]],[.0036,.0034,.002],(CLOTH,'#d2d8a4'),4,cap=False)
        for k in range(3):
            w=np.array([x*1.6+u*(1+k*.5),y+abs(v)*(.5+.4*k)+.004,.13+.045*k+r.uniform(-.01,.02)]);s=np.array([r.uniform(.014,.024),r.uniform(-.01,.01),r.uniform(-.008,.008)]);t=np.array([r.uniform(-.01,.01),r.uniform(-.004,.012),r.uniform(.022,.036)]);q.add(np.array([w-s,w+s,w+t+s*.6,w+t-s*.6]),np.tile([0,1.,0],(4,1)),np.array([[0,0],[.05,0],[.05,.05],[0,.05]]),[[0,2,1],[0,3,2],[0,1,2],[0,2,3]],(CLOTH,'#ffffff'))
    q.tube([[.042*math.cos(t),.036+.042*math.sin(t),-.05] for t in np.linspace(0,2*PI,11)],.004,(MAT,'#c8b078'),4,cap=False)
def melon(q):
    a=np.linspace(0,2*PI,41);t=np.linspace(0,PI,13);A,T=np.meshgrid(a,t,indexing='ij');R=np.sin(T)*.052*(1-.07*np.abs(np.cos(A*5))**6);G=np.stack([np.cos(A)*R,.050+np.sin(A)*R,-np.cos(T)*.078],-1);q.grid(G,np.stack([A*.1,T*.1],-1),(GLAZE,'#ffffff'));q.tube([[0,.05,.076],[.004,.054,.092]],.004,(GLAZE,'#8a9a50'),5)
CROAK=['#c8a24c','#b8903c','#d0b060','#a88838'];HERR=['#9aa8b0','#8896a0','#a8b4b8'];SKT=['#7a6a5c','#8a7868','#6a5a50'];MEL=['#e0b838','#d8a830','#e8c848','#c8b050']
def d_fmat(m): # what the porters brought up from the river before dawn, turned out on wet mats: croaker, herring, skate, cod, baskets full
    rg=m.rg;matg(m,-2.25,-.05,-.85,1.05,0,'#9a8458');matg(m,.0,2.25,-.80,1.10,0,'#8a7a58')
    lay(m,-2.15,-1.15,-.75,.95,.02,CROAK[0],1.05,ny=3);lay(m,-1.10,-.15,-.75,.95,.02,HERR[0],1.15,ny=3)
    strew(m,proto(ray,'ray'),[(.33+(i%3)*.36+rg.normal(0,.03),.02+.028*(i//6)+.01*(i%2),-.50+(i%6//3)*.42+rg.normal(0,.03)) for i in range(15)],lambda i:rotm(rg.normal(0,.3),rg.normal(0,.04),rg.normal(0,.04)),(.95,1.2),SKT)
    strew(m,proto(codf,'codf'),[(1.42+(i%4)*.21,.02+.075*(i//8)+rg.uniform(0,.01),-.42+(i%8//4)*.62) for i in range(13)],lambda i:rotm(rg.normal(0,.10)+PI*(i%2),0,PI/2+rg.normal(0,.12)),(1.,1.25),['#8a8c80','#a09c88','#787c74'])
    lay(m,.10,1.25,.42,1.02,.02,MUL,1.1,ny=2)
    [fbask(m,-1.95+i*.66,1.42+.07*(i%2),.31,.27,0,c,.5,48) for i,c in enumerate((CROAK[0],HERR[1],CROAK[2],'#b8b0a0',HERR[0],CROAK[1],HERR[2]))];[fbask(m,-1.7+i*.75,-1.12,.33,.30,0,c,.5,46) for i,c in enumerate((HERR[0],CROAK[0],HERR[1],CROAK[2],HERR[2]))]
    for i,x in enumerate((-1.1,1.55)):tub(m,x,2.0,.36,.28);strew(m,proto(codf,'codf') if i else FI,[(x+rg.normal(0,.08),.19+.02*k,2.0+rg.normal(0,.06)) for k in range(4 if i else 12)],lambda j:rotm(rg.uniform(0,6.28),0,PI/2),(.8,1.),['#8a8c80','#a09c88'] if i else HERR)
def d_jeot(m): # salted shrimps, fish pastes and roe in jars and tubs, a yoke with two pails
    rg=m.rg;shade(m,4.2,1.9,1.84,2.2,'mat','#8a764c',-.15);C=['#c88a80','#a0604c','#c8a090','#8a4a3a','#b8a08c','#94503c','#d0a898']
    [Go.jar(m,-1.85+i*.62+rg.normal(0,.03),-.62,rg.uniform(.62,.82),lid=i%3!=1) for i in range(7)];[paste(m,-1.75+i*.58,.02+.05*(i%2),.50-.05*(i%3),0,C[i]) for i in range(7)];[paste(m,-1.6+i*.52,.62+.04*(i%2),.36-.03*(i%2),0,C[(i*3+1)%7]) for i in range(7)]
    for i,x in enumerate((-1.55,-.75,.1,.95,1.7)):tub(m,x,1.22,.31,.24,0,['#8a6e4c','#7a6040'][i%2],None);heap(m,proto(shri,'shri'),x,1.22,.24,.10,.16,.030,(1.,1.5),['#d8a898','#c89484','#e0bcae']) if i%2 else m.lathe([(.28,.17),(.18,.21),(0,.22)],(GLAZE,C[i]),20,x,0,1.22,wob=.05)
    strew(m,proto(ladle,'ladle'),[(-1.17,.46,.05),(.0,.40,.62),(1.2,.44,.1)],lambda i:rotm(rg.uniform(0,6.28),0,.35),.9,['#a8845c','#8a6844']);[bowlf(m,-.4+i*.24,1.68,.0,'#d8dcd4',C[i]) for i in range(4)];m.tube([[-1.9,.04,1.72],[-.75,.05,1.85]],.028,LOG,7)
def d_poll(m): # dried pollack from the east coast in bundles of twenty, croaker on straw, seaweed: stacked shoulder high
    rg=m.rg;P=proto(pollk,'pollk')
    for x0,nx,ny in((-2.0,5,6),(-.62,5,8),(.76,5,5)):
        m.box(x0-.04,.02,-.72,x0+nx*.25+.02,.09,.02,(PLANK,'#8a6e4c'),.01);strew(m,P,[(x0+.12+i*.25+rg.normal(0,.008),.09+.128*j,-.35+rg.normal(0,.015)) for j in range(ny) for i in range(nx) if j<ny-1 or rg.random()<.6],lambda i:rotm(PI*(i%2)+rg.normal(0,.03)),1.,['#b89a68','#a88858','#c4a878','#9a7c50'])
    poles(m,-2.1,2.1,.30,1.86);[dureum(m,-1.95+i*.30,1.86,.30,9,CROAK[i%4]) for i in range(14)];matg(m,-2.1,2.1,.55,1.75);seaw(m,-1.6,.95,.01,24);seaw(m,-1.0,.98,.01,34);strew(m,P,[(-.25+i*.27,.02,1.02) for i in range(4)]+[(-.12+i*.27,.148,1.02) for i in range(3)],lambda i:rotm(rg.normal(0,.05)),1.,['#b89a68','#c4a878']);[fbask(m,1.05+i*.58,1.05,.27,.2,0,c,.32,60) for i,c in enumerate(('#c4ab7c','#d0a898'))];lay(m,-1.9,1.2,1.38,1.72,.03,CROAK[1],.95)
def d_pars(m): # water parsley and spring onions from the wet ground of Wangsimni: washed, sheafed, set in tubs
    rg=m.rg;P=proto(parsl,'parsl');GR=['#5f8a34','#74993c','#4f7a30','#86a648'];matg(m,-2.2,2.2,-.75,.95,0,'#a89058')
    for x0,x1,k in((-2.1,-.75,6),(-.62,.62,5),(.75,2.1,6)):
        q=[(x,.015+.066*j,-.45+rg.normal(0,.03)+.40*(z)) for j in range(k) for z in(0,1,2) for x in np.arange(x0+.06+.045*(j%2),x1-.04*j,.095) if (z==2 or j>=k-2 or x<x0+.25 or x>x1-.3) and rg.random()<.97-.25*(j==k-1)];strew(m,P,q,lambda i:rotm(rg.normal(0,.10)),(.95,1.15),GR)
    for i,x in enumerate((-1.6,-.65,.35,1.4)):tub(m,x,1.42,.34,.24);strew(m,P,[(x+.19*math.cos(a)*(k%3)/2,.30,1.42+.19*math.sin(a)*(k%3)/2) for k,a in enumerate(rg.uniform(0,6.28,17))],lambda j:rotm(rg.uniform(0,6.28),-PI/2+rg.normal(0,.16)),(.95,1.1),GR)
    strew(m,proto(leafp,'leafp'),[(rg.uniform(-2.2,2.2),0,rg.uniform(.9,2.0)) for _ in range(34)],lambda i:rotm(rg.uniform(0,6.28),rg.uniform(-.3,.3)),(.5,.9),GR)
def d_melon(m): # the last melons of the year, cucumbers, aubergines, squashes and gourds under a cloth
    rg=m.rg;shade(m,4.3,2.0,1.85,2.2,'cloth','#b8a888',-.1);M_=proto(melon,'melon');tabl(m,-2.0,2.0,-.5,.5,.42);grid_(m,M_,-1.95,-.35,-.45,.45,.43,.118,4,(.9,1.15),MEL,True,.74);cu(m,.18,.0,.90,.85,.43,4);eg(m,1.32,.0,1.25,.85,.43,4)
    matg(m,-2.2,2.2,.6,1.95);heap(m,M_,-1.55,1.2,.50,.36,.01,.125,(.9,1.15),MEL,True);heap(m,M_,-.45,1.25,.42,.30,.01,.125,(.85,1.05),['#8aa050','#a8b060','#c8b848'],True);heap(m,proto(pumpk,'pumpk'),.62,1.22,.46,.38,.0,.27,(.75,1.2),['#c8803a','#8a8a4a','#b8743a'],True);grid_(m,proto(squa,'squa'),1.2,2.1,.75,1.65,.03,.10,3,(.9,1.15),['#8aa050','#9ab062','#7f9a4e'],True)
    [Go.basket(m,-1.7+i*.8,2.1,.30,.24,0) for i in range(5)];[heap(m,M_ if i%2 else proto(squa,'squa'),-1.7+i*.8,2.1,.225,.15,.17,.085,(.6,.8),MEL if i%2 else ['#8aa050','#9ab062'],True) for i in range(5)]
def d_heap(m): # a farmer's whole load by the road: a wall of radish, cabbages as high as the knee, straw rope, a pole and two baskets
    rg=m.rg;matg(m,-2.3,2.3,-1.0,1.1,0,'#b09a60');rads(m,-2.15,-.35,-.85,.35,.01,9);cabs(m,-.2,2.15,-.85,.45,.01,6);rads(m,-2.0,-.9,.5,1.0,.01,3);cabs(m,-.75,.45,.6,1.05,.01,2)
    lk(m,1.1,.78,.9,.55,.01,5);[Go.basket(m,x,1.62,.38,.34,0) for x in(-1.55,-.35)];[fill(m,x,1.62,.36,.32,*q,40) for x,q in((-1.55,(cabb,'cabb',['#ffffff'])),(-.35,(egg,'egg',EGG)))];m.tube([[-1.75,.05,2.12],[-.2,.06,2.05]],.026,LOG,7);rope(m,.9,1.6);rope(m,1.35,1.72,0,.14,4)
    strew(m,proto(leafp,'leafp'),[(rg.uniform(-2.3,2.3),0,rg.uniform(.9,2.3)) for _ in range(70)],lambda i:rotm(rg.uniform(0,6.28),rg.uniform(-.3,.3)),(.7,1.4),['#8fa552','#a9b566','#c2c288','#7f8f48','#a89a58'])
NEW={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__module__','')==__name__ and k[:2]=='d_'}
Mk.MOD.update(NEW)
if __name__=='__main__':
    import sys;Mk.main(sys.argv[1:] or list(NEW))
