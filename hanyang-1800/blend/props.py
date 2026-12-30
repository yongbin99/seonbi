from lib import *;from goods import basket,jar,tray;from shop import hang,_peb
W_=(BEAM,'#c0ae98')
def wheel(m,x,r=.62): # spoked wooden wheel, axle along x
    m.push(x,r,0);t=np.linspace(0,2*PI,37);n=8
    for k in range(n): # felloes
        a0,a1=2*PI*k/n+.008,2*PI*(k+1)/n-.008;q=np.linspace(a0,a1,7);o=np.r_[np.c_[np.cos(q)*r,np.sin(q)*r],np.c_[np.cos(q[::-1])*(r-.11),np.sin(q[::-1])*(r-.11)]];m.push(0,0,0,PI/2);m.poly(o,.075,W_,.008);m.pop()
    for k in range(16):a=2*PI*k/16+.1;m.tube([[0,math.cos(a)*.08,math.sin(a)*.08],[0,math.cos(a)*(r-.09),math.sin(a)*(r-.09)]],[.024,.019],W_,7,cap=False)
    m.push(0,0,0,0,0,-PI/2);m.lathe([(0,-.17),(.055,-.17),(.075,-.12),(.10,-.06),(.10,.06),(.075,.12),(.055,.17),(0,.17)],W_,18);m.pop();m.push(0,0,0,0,0,-PI/2);[m.lathe([(r+.001,y-.02),(r+.010,y-.02),(r+.010,y+.02),(r+.001,y+.02)],(BRONZE,'#8a7a6a'),40) for y in(0,)];m.pop();m.pop()
def build(kind,seed=9):
    m=Mesh(seed);rg=m.rg
    if kind=='cart': # ox cart resting on its shafts, front = +z
        r=.62;[wheel(m,s*.72,r) for s in(1,-1)];m.tube([[-.92,r,0],[.92,r,0]],.045,W_,10)
        m.push(0,r+.05,0,0,.20)
        for s in(1,-1):m.beam([s*.46,.05,-1.15],[s*.40,.05,2.45],.09,.10,W_,.014)
        for z in np.arange(-1.05,1.0,.185):m.box(-.56,.10,z,.56,.125,z+.17,(PLANK,'#b8a894'),.006,.3,ax=0)
        for s in(1,-1):[m.box(s*.55-.025,.10,z-.03,s*.55+.025,.52,z+.03,W_,.008) for z in(-1.0,-.35,.30,.92)];m.box(s*.55-.02,.44,-1.08,s*.55+.02,.51,1.0,W_,.008,.4);m.box(s*.55-.015,.26,-1.08,s*.55+.015,.31,1.0,W_,.006,.4)
        m.tube([[-.46,.10,2.36],[.46,.10,2.36]],.04,W_,9)
        def sack(q):
            t=np.linspace(0,1,9);rr=.23*np.sin(np.clip(t*PI,.42,PI-.42))**.24;q.tube(np.c_[(t-.5)*.80,np.full(9,.20),0*t],rr,(MAT,'#ffffff'),14,sc=.64);[q.tube(np.c_[np.full(13,x),.20+np.sin(np.linspace(0,2*PI,13))*.232,np.cos(np.linspace(0,2*PI,13))*.232],.009,(MAT,'#a88a58'),5,cap=False) for x in(-.2,0,.2)]
        m.scatter(proto(sack,'sack'),[rotm(rg.normal(0,.06)) for _ in range(5)],[[0,.12,-.78],[.02,.12,-.32],[-.01,.12,.14],[.02,.47,-.56],[-.02,.47,-.10]],.1,cols=[lin('#dcc894')]*5);m.pop();m.solid(-.95,-1.2,.95,2.3,0,1.5)
    if kind=='jige': # porter's A-frame propped on its stick, loaded with firewood
        m.push(0,0,0,0,-.30)
        for s in(1,-1):m.tube([[s*.30,0,0],[s*.20,.55,.01],[s*.10,1.25,.0]],[.026,.024,.018],W_,8,seg=.2);m.tube([[s*.235,.42,.0],[s*.24,.50,.28],[s*.24,.56,.52]],[.022,.019,.012],W_,7,seg=.15)
        [m.box(-w,y,-.012,w,y+.035,.012,W_,.005) for y,w in((.38,.25),(.70,.19),(1.0,.14))]
        def log(q):q.tube([[-.42,0,0],[.42,0,0]],.028,(BEAM,'#ffffff'),7)
        T=[];O=[]
        for i in range(46):T.append(rotm(rg.normal(0,.05),0,rg.normal(0,.05))@np.diag([rg.uniform(.85,1.2),*[rg.uniform(.6,1.2)]*2]));O.append([rg.normal(0,.03),.56+(i//7)*.062,.06+(i%7)*.062+rg.normal(0,.006)])
        m.scatter(proto(log,'twig'),T,O,.25,cols=[lin('#c0ac92')]*46);[m.tube([[x,.5,.03],[x,1.02,.06],[x,1.04,.42],[x,.55,.48]],.007,(MAT,'#c8b080'),5) for x in(-.2,.2)];m.pop();m.tube([[0,0,-.72],[0,1.02,-.29]],.017,W_,7);m.solid(-.35,-.5,.35,.5,0,1.3)
    if kind=='vendor': # cloth awning on poles, greens, gourds and jars on mats
        P=[(-1.35,1.0),(1.35,1.0),(1.35,-.9),(-1.35,-.9)];hh=(1.95,1.95,2.3,2.3)
        for (x,z),y in zip(P,hh):m.tube([[x*1.05,-.1,z*1.05],[x,y+.04,z]],[.03,.024],W_,8,seg=.4)
        n=17;u=np.linspace(0,1,n);X,V=np.meshgrid(u,u,indexing='ij');Y=(2.32+(1.97-2.32)*V)-.22*np.sin(X*PI)*np.sin(V*PI)-.05*np.sin(X*2*PI)**2*V;G=np.stack([-1.4+2.8*X,Y,-.95+2.0*V],-1);U=np.stack([X*2.8,V*2.0],-1)/.45;m.grid(G,U,(CLOTH,'#d8ccb0'));Q=G.copy();Q[...,1]-=.004;m.grid(Q,U,(CLOTH,'#d8ccb0'),N=np.tile([0,-1.,0],(n,n,1)));hang(m,-1.4,1.4,1.97,1.80,1.05,(CLOTH,'#d8ccb0'),.012,5)
        m.quad([-1.2,.012,.75],[1.2,.012,.75],[1.2,.012,-.7],[-1.2,.012,-.7],(MAT,'#e0d0a0'),seg=.25)
        def leek(q):[q.tube([[0,0,0],[.02*k,.02,.16],[.045*k,.012+.01*abs(k),.36]],[.011,.007,.003],(GLAZE,'#ffffff'),5) for k in(-1.5,-.5,.5,1.5)]
        def cab(q):
            for k in range(9):
                a=k*2.4;r=.03+.008*k;u=np.linspace(-1,1,5);v=np.linspace(0,1,6);U_,V_=np.meshgrid(u,v,indexing='ij');w=.075*np.sin(np.clip(V_*2.6+.35,0,PI))**.7;R=r+.05*V_**2*(k/8);p=np.stack([U_*w,V_*.30-.02*(k/9),R+.018*U_**2*np.sin(V_*9+k)],-1);M=rotm(a);q.grid(p@M.T,np.stack([U_,V_],-1),(GLAZE,'#ffffff'));p2=p.copy();p2[...,2]-=.003;q.grid(p2@M.T,np.stack([U_,V_],-1),(GLAZE,'#ffffff'),N=np.tile(M@[0,.1,-1.],(5,6,1)))
        T=[];O=[]
        for i in range(24):T.append(rotm(rg.normal(0,.2)));O.append([-1.0+(i%12)*.055,.03+.02*(i//12),-.35])
        m.scatter(proto(leek,'leek'),T,O,.2,cols=[lin('#5f7f3c')]*24);T=[];O=[]
        for i in range(13):T.append(rotm(rg.random()*6,PI/2*.92,0)@np.diag([1,1,1]));O.append([.0+(i%5)*.235,.10+.13*(i//5),-.35+.0*(i//5)])
        m.scatter(proto(cab,'cab'),T,O,.15,cols=[lin('#8fa858')]*13)
        for i in range(6):r=rg.uniform(.10,.14);m.lathe([(0,0),(r*.7,.01),(r,r*.55),(r*.95,r*1.0),(r*.55,r*1.4),(0,r*1.48)],(GLAZE,['#c8b878','#b8a860'][i%2]),18,-.95+i*.27,.015,.42,wob=.03)
        basket(m,.95,.45,.24,.18,.01,(GLAZE,'#8a3a22'));jar(m,1.55,-.55,.55);jar(m,1.95,-.35,.42);m.solid(-1.2,-.7,1.2,.7,0,.5);m.solid(1.3,-.85,2.2,-.1,0,.6)
    if kind=='street': # kerbs of the drains and slabs across them: y is added from the terrain in the page
        def kerb(q):q.box(-.5,-.30,-.09,.5,.035,.09,(GRAN,'#ffffff'),.022,.25)
        def slab(q):q.box(-.5,.03,-.42,.5,.115,.42,(GRAN,'#ffffff'),.03,.25)
        T=[];O=[]
        for z0,xs in((-15.9,(-31.5,67.5)),(4.75,(31,67.5)),(4.75,(-31.5,-10))):
            for s in(1,-1):
                x=xs[0]
                while x<xs[1]:l=rg.uniform(.55,1.15);T.append(rotm(rg.normal(0,.012),0,rg.normal(0,.008))@np.diag([l-.01,1,1]));O.append([x+l/2,rg.normal(0,.006),z0+s*.265+rg.normal(0,.008)]);x+=l
        m.scatter(proto(kerb,'kerb'),T,O,.16,cols=[lin('#d8d0c4')*rg.uniform(.9,1.05) for _ in T]);T=[];O=[]
        for x,z0 in [(q-1.6+k,-15.9) for q in(6.9,19.9,33,46,59.1,-23.6) for k in(0,)]+[(q+5,-15.9) for q in(6.9,33,59.1)]+[(q+1.6,4.75) for q in(48.6,62)]+[(37.1,4.75),(-16.5,4.75),(-27,4.75)]:
            for k in range(2):T.append(rotm(rg.normal(0,.03))@np.diag([.62,1,1]));O.append([x+k*.64,0,z0+rg.normal(0,.02)])
        m.scatter(proto(slab,'slab'),T,O,.12,cols=[lin('#dcd4c8')]*len(T));T=[];O=[]
        for i in range(700):
            z=[-15.4,-16.4,4.2,5.3][i%4]+rg.normal(0,.35);x=rg.uniform(-31,67);r=rg.uniform(.015,.05)
            if z>0 and -9.5<x<30:continue
            T.append(rotm(rg.random()*6)@rotm(0,-PI/2)@np.diag([r*1.3,r,r*.7]));O.append([x,-.005,z])
        m.scatter(proto(_peb),T,O,.25,cols=[lin('#c8beb0')]*len(T))
    return m
