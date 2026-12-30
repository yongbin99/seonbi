# What stands and lies about in the alleys, against the walls of ordinary houses: jars, firewood, straw, tools, washing, things drying in the autumn sun. python3 blend/homeware.py [names]
# Kinds of things as in genre paintings and collections of the late 18th and the 19th century; what stood before which house is guessed.
# x along the wall, the wall itself at z=0, everything in front of it (+z), ground at y 0.
from fairware import *
import shop as Sh
WD=['#8a7252','#7a6248','#98805c'];WH=['#ded6c4','#cfc6b2','#e2dcca','#b9b09c','#8f98a0']
def stub(m,x,z,h,r=.02,lean=.12):m.tube([[x,0,z],[x+m.rg.normal(0,.05),h,max(.03,z-lean*h)]],[r,r*.8],LOG,7)
def x_yjar(m): # jars for soy, water and pickles, one lid off, a gourd dipper
    rg=m.rg;[Go.jar(m,x,z,h,0,(GLAZE,c),l) for x,z,h,c,l in((-.86,.42,.78,'#4a2c1a',True),(-.25,.36,.62,'#5a3820',True),(.24,.40,.46,'#3e2616',False),(-.52,.92,.40,'#6a4228',True),(.02,.86,.33,'#4a2c1a',True),(.66,.30,.30,'#5a3820',False))]
    strew(m,proto(gourd,'gourd'),[(.55,.0,.74)],lambda i:rotm(.6,1.3),1.,['#c8a868']);[m.box(-1.2+i*.42,-.05,.04,-.80+i*.42,.02+rg.uniform(-.01,.012),1.05,(STONE,'#a49a88'),.02,.3) for i in range(5) if i%2]
def x_yjar2(m): # one big water jar, a stand of small ones, earthen basins turned over
    Go.jar(m,-.55,.52,.92,0,(GLAZE,'#46301e'),False);[m.lathe([(.23,0),(.25,.02),(.17,.17),(.0,.18)],(GLAZE,c),22,x,y,z) for x,y,z,c in((.18,0,.36,'#5a3820'),(.18,.10,.36,'#4a2c1a'),(.72,0,.40,'#6a4a32'))];Go.jar(m,.42,.84,.28,0,(GLAZE,'#5a3820'),False);tub(m,.05,1.02,.24,.17)
def x_ywoo(m): # split firewood stacked under a cover of old straw
    rg=m.rg;Hs.firewood(m,0,.34,2.3,1.02);[stub(m,s*1.24,.36,1.2,.03,0) for s in(1,-1)];n=17;X,Z=np.meshgrid(np.linspace(-1.3,1.3,n),np.linspace(.0,.72,8),indexing='ij');Y=1.10+.10*np.sin(Z/.72*PI)+.02*np.sin(X*7+Z*9)-.10*(Z>.6);m.grid(np.stack([X,Y,Z],-1),np.stack([Z,X],-1)/.5,(MAT,'#9a8450'),flip=True);m.grid(np.stack([X,Y-.03,Z],-1),np.stack([Z,X],-1)/.5,(MAT,'#6a5a38'))
    strew(m,proto(strawp,'strawp'),[(rg.uniform(-1.3,1.3),1.10+.10*math.sin(z/.72*PI),z) for z in rg.uniform(.05,.68,130)],lambda i:rotm(rg.normal(0,.4),rg.normal(0,.15)),(1.2,2.4),STR);strew(m,scan('bark_debris_01',0),[(rg.uniform(-1.2,1.2),0,rg.uniform(.7,1.2)) for _ in range(5)],lambda i:rotm(rg.uniform(0,6.28)),(.35,.55),['#b8a890'],True)
    m.push(.7,0,.98,.5);m.lathe([(0,0),(.17,0),(.18,.30),(0,.30)],(BEAM,'#8a7050'),18,wob=.03);m.tube([[-.32,.36,.05],[.38,.56,0]],.017,(FINE,'#a07a50'),7);m.box(-.40,.27,.02,-.27,.40,.055,(STONE,'#4a4848'),.008);m.pop()
def x_ybru(m): # bundles of brushwood and pine branches for the stove, leaning and lying
    rg=m.rg;P=[(-.75+i*.42,.22,.32) for i in range(4)]+[(-.55+i*.42,.55,.30) for i in range(3)]+[(-.30,.86,.27)];TWB(m,P,[rotm(PI/2+rg.normal(0,.05),0,rg.uniform(0,6)) for _ in P]);A,B=[scan('dry_branches_medium_01',i) for i in(0,1)];strew(m,A,[(rg.uniform(-.9,1.),.02+.04*i,.75+.1*(i%2)) for i in range(5)],lambda i:rotm(PI/2+rg.normal(0,.35)),(.55,.8),['#c8b8a0'],True);strew(m,B,[(rg.uniform(-1,1.1),.01,rg.uniform(.7,1.15)) for i in range(6)],lambda i:rotm(rg.uniform(0,6.28)),(.4,.7),['#d8c8b0'],True)
def hoe(q):q.tube([[0,0,0],[.02,1.25,0]],.014,(FINE,'#a08058'),7);q.box(-.05,1.21,0,.07,1.24,.17,(STONE,'#4a4644'),.006)
def rake(q): # wooden rake for grain and leaves
    q.tube([[0,0,0],[0,1.45,0]],.013,(FINE,'#a08058'),7);q.box(-.24,1.43,-.02,.24,1.47,.02,(FINE,'#94734c'),.005);[q.tube([[x,1.45,0],[x,1.44,.09]],.007,(FINE,'#94734c'),5) for x in np.linspace(-.21,.21,8)]
def x_ytoo(m): # empty back-frame with its stick, brooms, hoe, rake, a carrying basket, straw hat and rope on the wall
    rg=m.rg;m.push(-.72,0,.44,0,-.27)
    for s in(1,-1):m.tube([[s*.30,0,0],[s*.20,.55,.01],[s*.10,1.25,0]],[.026,.024,.018],(FINE,'#9a7a54'),8,seg=.2);m.tube([[s*.235,.42,0],[s*.24,.50,.28],[s*.24,.56,.52]],[.022,.019,.012],(FINE,'#9a7a54'),7,seg=.15);m.tube([[s*.10,1.16,.0],[s*.15,.80,-.05],[s*.21,.30,-.02]],.016,RP,6)
    [m.box(-w,y,-.012,w,y+.035,.012,(FINE,'#8e7049'),.005) for y,w in((.38,.25),(.70,.19),(1.0,.14))];m.pop();m.tube([[-1.12,0,.42],[-1.10,1.12,.10]],.016,(FINE,'#9a7a54'),7);strew(m,proto(broom,'broom'),[(.05,0,.30),(.18,0,.33)],lambda i:rotm(rg.uniform(0,6),-.20),(1.15,1.3));strew(m,proto(hoe,'hoe'),[(.46,0,.34)],lambda i:rotm(0,-.21));strew(m,proto(rake,'rake'),[(.78,0,.38)],lambda i:rotm(.05,-.21))
    Go.basket(m,.62,.62,.30,.42,0);Go.basket(m,.14,.70,.23,.16,0);coil(m,-.18,.86,0,.17,4);ki(m,1.05,.42,.02,None,.4)
def bat(q):q.box(-.045,0,-.18,.045,.035,.20,(FINE,'#ffffff'),.012,.2);q.tube([[0,.018,.18],[0,.018,.40]],.017,(FINE,'#ffffff'),7)
def x_ywas(m): # washing: tub of lye water, flat stone, bats, wrung cloths over a trestle
    rg=m.rg;tub(m,-.55,.62,.42,.30);m.lathe([(.30,.26),(.20,.31),(0,.33)],(CLOTH,'#d8d0bc'),18,-.62,0,.60,wob=.16);m.lathe([(0,0),(.42,.0),(.45,.10),(.36,.15),(0,.16)],(GRAN,'#a89e8e'),20,.40,0,.78,wob=.09);strew(m,proto(bat,'bat'),[(.38,.16,.74),(.82,.02,1.02)],lambda i:rotm(1.1+i,0),1.,['#b08c60','#9a7850'])
    m.lathe([(.17,0),(.19,.06),(.10,.12),(0,.14)],(CLOTH,'#cfc6b2'),14,.52,.155,.92,wob=.2);Go.basket(m,1.08,.42,.27,.24,0);m.lathe([(.25,.18),(.20,.30),(0,.36)],(CLOTH,'#d8d2c0'),16,1.08,0,.42,wob=.2);tub(m,.12,.32,.22,.18,0,'#7a6040',None);strew(m,proto(gourd,'gourd'),[(-.98,.0,.92)],lambda i:rotm(2.,1.3),1.,['#c8a868'])
def x_ylin(m): # washing on a rope: jackets, trousers, long strips of cotton
    rg=m.rg;[m.tube([[s*1.75,-.3,.42],[s*1.72,1.98,.40]],[.034,.026],LOG,7) for s in(1,-1)];[m.tube([[s*1.95,0,.62],[s*1.70,1.55,.40]],.020,LOG,6) for s in(1,-1)];x=np.linspace(-1.72,1.72,13);sag=lambda q:1.92-.17*(1-(q/1.72)**2);m.tube(np.c_[x,sag(x),0*x+.40],.007,RP,4)
    for x0,w,h,c in((-1.5,.62,.62,WH[0]),(-.76,.40,1.05,WH[1]),(-.30,.52,.70,WH[4]),(.32,.34,1.20,WH[2]),(.76,.70,.80,WH[3])):Sh.hang(m,x0,x0+w,sag(x0+w/2)+.01,sag(x0+w/2)-h,.40,(CLOTH,c),.03,3,.09)
    Go.basket(m,.1,.85,.28,.20,0)
def x_ydry(m): # peppers and sliced radish on mats, jujubes in a flat basket, a string of persimmons: early autumn
    rg=m.rg;matg(m,-1.35,-.05,.18,1.10,0,'#b09a60');strew(m,proto(chil,'chil'),[(rg.uniform(-1.26,-.14),.03+.012*(i%3),rg.uniform(.27,1.01)) for i in range(620)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.15)),(.8,1.15),['#9a1c14','#b02a18','#84180f','#a83a1c'])
    matg(m,.05,1.30,.20,1.05,0,'#c0a868');strew(m,proto(slic,'slic'),[(rg.uniform(.13,1.22),.03,rg.uniform(.28,.97)) for _ in range(420)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.2)),(1.6,2.3),['#e8e2cc','#ddd4b8','#e4dcc0']);wbask(m,.55,1.35,.0);heap(m,proto(juj,'juj'),.55,1.35,.17,.03,.05,.024,1.,['#7a2c18','#94401f'])
    [m.tube([[x,0,.10],[x,1.62,.05]],.02,LOG,6) for x in(-1.2,1.2)];m.tube([[-1.3,1.6,.06],[1.3,1.6,.06]],.014,LOG,6);[strew(m,proto(persim,'persim'),[(-.95+i*.38,1.50-.075*k,.07) for k in range(int(rg.integers(7,12)))],lambda j:rotm(rg.uniform(0,6.28)),.95,['#b8541c','#a04414','#c86a2a']) or m.tube([[-.95+i*.38,1.6,.07],[-.95+i*.38,.72,.07]],.003,(MAT,'#c8b080'),4) for i in range(6)]
def x_ysir(m): # radish greens hung in bunches from a pole against the wall, a heap waiting below
    rg=m.rg;[m.tube([[x,0,.16],[x,1.78,.08]],.026,LOG,7) for x in(-1.1,1.1)];m.tube([[-1.25,1.74,.09],[1.25,1.74,.09]],.018,LOG,7);strew(m,proto(leafp,'leafp'),[(-1.05+.15*(i%15)+rg.normal(0,.03),1.70-.62*rg.random()**.8,.10+rg.normal(0,.025)) for i in range(420)],lambda i:rotm(rg.uniform(0,6.28),1.4+rg.normal(0,.3)),(1.,1.9),['#5f6e36','#748444','#56592f','#848450']);matg(m,-1.,.2,.45,1.1);rads(m,-.92,.05,.5,1.02,.02,3);Go.basket(m,.68,.72,.32,.28,0)
    strew(m,proto(leafp,'leafp'),[(rg.uniform(-1.2,1.2),0,rg.uniform(.4,1.4)) for _ in range(26)],lambda i:rotm(rg.uniform(0,6.28),rg.uniform(-.3,.3)),(.6,1.2),['#6e7a40','#8a8a4c'])
def x_ymor(m): # wooden mortar with two pestles, hand quern on a mat, sieve and winnowing basket
    m.lathe([(0,0),(.24,0),(.25,.03),(.17,.24),(.17,.34),(.29,.62),(.27,.66),(.23,.64),(.12,.44),(0,.42)],(BEAM,'#7a6246'),24,-.62,0,.55,wob=.02);[m.tube([[-.62+a,.46,.55],[-.62+a*2.4,1.30,.55+b]],[.045,.030],(FINE,'#a8845c'),9) for a,b in((.05,-.36),(-.05,-.34))];matg(m,.0,1.2,.15,1.15,0,'#b8a064')
    m.lathe([(0,0),(.27,0),(.27,.10),(0,.10)],(GRAN,'#8e867a'),26,.58,.02,.62);m.lathe([(0,.105),(.255,.105),(.255,.20),(.06,.20),(.05,.16),(0,.16)],(GRAN,'#9a9286'),26,.58,.02,.62);m.tube([[.78,.2,.62],[.80,.36,.63]],.016,(FINE,'#8a6a44'),7);m.lathe([(.36,.0),(.37,.012),(0,.05)][:2]+[(0,.03)],(CLOTH,'#dccfa8'),20,.58,.018,.62);ki(m,1.0,.34,.03,'barley',.7);[m.lathe([(.18,0),(.18,.08),(.172,.08),(.172,.01),(0,.01)],(PLANK,'#a8845c'),20,-.12,.0,.34+.0)];Go.basket(m,-1.08,.36,.23,.2,0)
def x_yben(m): # low board to sit on before the gate: a bowl, pipe, straw shoes underneath
    rg=m.rg;[m.box(-.95,.33,.12+i*.15,.95,.365+rg.uniform(-.003,.003),.262+i*.15,(PLANK,rg.choice(['#8a7456','#7e6a50','#94805e'])),.006,.7,ax=0) for i in range(5)];[m.box(x-.035,0,z-.035,x+.035,.33,z+.035,(BEAM,'#7a6246'),.008) for x in(-.82,.82) for z in(.2,.78)];[m.box(-.9,.25,z-.02,.9,.33,z+.02,(BEAM,'#7a6246'),.006) for z in(.2,.78)]
    bowlf(m,.35,.42,.368,'#d8dcd4','#c8b890');Go.pipe(m,-.5,.37,.6,.2);shoes(m,-.75,.0,.55,.0,1);wbask(m,.62,.62,.368,1.,None);m.solid(-.95,.1,.95,.88,0,.37)
def x_ythr(m): # rolls of plaited thatch for the new roof, straw in sheaves, a ladder
    rg=m.rg
    for i,(x,y,z) in enumerate(((-.85,.26,.34),(-.82,.26,.86),(-.86,.70,.58))):
        t=np.linspace(0,8*PI,120);r=.05+.21*t/(8*PI);A=np.stack([np.stack([np.full(120,x+s*.42+rg.normal(0,.01,120)),y+np.sin(t)*r,z+np.cos(t)*r],-1) for s in(-1,1)],1);m.grid(A,np.stack([np.stack([0*t,t*.12],-1),np.stack([0*t+1.6,t*.12],-1)],1),(MAT,'#c0a45c'));m.grid(A,np.stack([np.stack([0*t,t*.12],-1),np.stack([0*t+1.6,t*.12],-1)],1),(MAT,'#a88c4c'),flip=True)
        for s in(1,-1):strew(m,proto(strawp,'strawp'),[(x+s*.43,y+math.sin(a)*q,z+math.cos(a)*q) for a,q in zip(rg.uniform(0,6.28,60),.25*np.sqrt(rg.random(60)))],lambda j:rotm(PI/2+rg.normal(0,.4),rg.normal(0,.5)),(.8,1.4),STR)
    for i in range(6): # sheaves set upright
        x,z=.02+(i%3)*.30,.26+.30*(i//3);m.lathe([(.12,0),(.10,.30),(.075,.55),(.12,.86),(.15,.98),(0,.95)],(MAT,'#c8ac64'),14,x,0,z,wob=.10,sc=.4);m.lathe([(.084,.52),(.092,.55),(.084,.58)],RP,14,x,0,z);strew(m,proto(strawp,'strawp'),[(x+.12*math.cos(a),.95,z+.12*math.sin(a)) for a in rg.uniform(0,6.28,26)],lambda j:rotm(rg.uniform(0,6.28),PI/2+rg.normal(0,.3)),(.9,1.5),STR)
    [m.tube([[1.05+s*.17,0,.72],[1.05+s*.14,2.25,.08]],[.030,.024],LOG,7) for s in(1,-1)];[m.tube([[.86,.32+.33*k,.72-.64*(.32+.33*k)/2.25],[1.24,.32+.33*k,.72-.64*(.32+.33*k)/2.25]],.018,LOG,6) for k in range(6)];coil(m,.45,1.0,0,.19,5);coil(m,.62,1.12,.0,.16,3)
def x_yrep(m): # for mending a wall: stones, clay trodden with straw, old roof tiles in stacks, a barrow basket, a trowel board
    rg=m.rg;strew(m,scan('stone_01'),[(rg.uniform(-1.2,-.3),.02+.09*(i//12),.15+rg.uniform(0,.55)) for i in range(26)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.2)),(1.6,2.8),['#c8bca8','#b0a494','#a89c88']);m.lathe([(.46,0),(.42,.12),(.24,.24),(0,.29)],(EARTH2,'#8a7050'),24,.2,-.01,.70,wob=.10);strew(m,proto(strawp,'strawp'),[(.2+.40*q*math.cos(a),.30*(1-q**1.8),.70+.40*q*math.sin(a)) for a,q in zip(rg.uniform(0,6.28,60),rg.random(60))],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.3)),(.8,1.5),STR)
    def tl(q):t=np.linspace(-1.05,1.05,9);[q.grid(np.stack([np.stack([np.sin(t)*r,np.cos(t)*r-.10,np.full(9,s*.16)],-1) for s in(-1,1)],1),np.stack([np.stack([t*.2,0*t],-1),np.stack([t*.2,0*t+.5],-1)],1),(CLAY,'#ffffff'),flip=f) for r,f in((.155,False),(.138,True))]
    strew(m,proto(tl,'tl'),[(.80+.33*(i%2),.03+.022*(i//2),.24+rg.normal(0,.008)) for i in range(30)],lambda i:rotm(rg.normal(0,.04)),1.,['#6e6e6c','#5e5f5e','#7c7b76']);Go.basket(m,.92,.86,.29,.2,0,(EARTH2,'#8a7050'));strew(m,proto(hoe,'hoe'),[(.52,0,.36)],lambda i:rotm(.3,-.24))
def x_ytub(m): # night soil on its way to the fields: two tubs with lids and a yoke, dipper, ash basket
    [tub(m,x,.62,.27,.46,0,'#6a5236',None) for x in(-.55,.55)];[m.lathe([(0,.44),(.25,.44),(.25,.47),(0,.47)],(PLANK,'#5e4a32'),18,x,0,.62) for x in(-.55,)];m.lathe([(.23,.38),(0,.385)],(GLAZE,'#2e2416'),18,.55,0,.62);[m.tube([[x-.26,.44,.62],[x,.86,.62],[x+.26,.44,.62]],.010,RP,5,cap=False) for x in(-.55,.55)];m.tube([[-.80,0,.40],[-.62,1.66,.06]],.026,LOG,8);m.tube([[.12,.05,.28],[.30,1.5,.06]],.014,LOG,6);m.lathe([(0,0),(.09,.01),(.11,.10),(.10,.10),(0,.03)],(PLANK,'#6a5236'),14,.12,.0,.30);Go.basket(m,.05,.95,.28,.2,0,(EARTH2,'#a8a49c'))
def x_ybuc(m): # water carrier's yoke with two pails, wet ground round them
    [(tub(m,x,.55,.22,.33,0,'#8a6a46'),m.tube([[x-.21,.31,.55],[x,.62,.55],[x+.21,.31,.55]],.012,LOG,6)) for x in(-.42,.42)];m.tube([[-.75,.03,.98],[.0,.06,1.02],[.78,.03,.96]],[.018,.028,.018],(FINE,'#a08058'),8);strew(m,proto(gourd,'gourd'),[(.02,.0,.72)],lambda i:rotm(1.,1.3),1.1,['#c8a868'])
def x_ycoo(m): # hens' basket, trough hollowed from a log, chaff
    rg=m.rg;t=np.linspace(0,2*PI,33)
    for h,r in((.02,.42),(.18,.42),(.34,.37),(.48,.26)):m.tube(np.c_[-.5+np.cos(t)*r,np.full(33,h),.55+np.sin(t)*r],.011,(MAT,'#b89a60'),5,cap=False)
    for a in np.linspace(0,2*PI,27)[:-1]:c,s=math.cos(a),math.sin(a);m.tube([[-.5+c*.42,0,.55+s*.42],[-.5+c*.43,.18,.55+s*.43],[-.5+c*.37,.34,.55+s*.37],[-.5+c*.25,.49,.55+s*.25],[-.5+c*.08,.55,.55+s*.08]],.008,(MAT,'#c8a870'),4,cap=False)
    m.box(.22,0,.35,1.12,.06,.68,(BEAM,'#7a6246'),.02);[m.box(.22,.0,z,1.12,.21,z+.05,(BEAM,'#826a4c'),.014) for z in(.33,.65)];[m.box(x,.0,.35,x+.07,.20,.68,(BEAM,'#826a4c'),.014) for x in(.20,1.07)];m.grid(np.stack(np.meshgrid(np.linspace(.27,1.07,9),[0.],np.linspace(.38,.65,4),indexing='ij'),-1)[:,0]+np.r_[0,.12,0]+rg.normal(0,.006,(9,4,1)),np.stack(np.meshgrid(np.linspace(0,2,9),np.linspace(0,.7,4),indexing='ij'),-1),(EARTH2,'#a89468'),flip=True);strew(m,proto(strawp,'strawp'),[(x,0,z+.6) for x,_,z in ground_(m,110,1.1)],lambda i:rotm(rg.uniform(0,6.28)),(.5,1.2),STR)
def x_yold(m): # things past use: cracked jars, a torn mat rolled up, old baskets, a worn door panel against the wall
    rg=m.rg;m.push(-.62,.0,.52,.5,1.25);Go.jar(m,0,0,.56,0,(GLAZE,'#4a3220'),False);m.pop();strew(m,proto(sherd,'sherd'),[(-.7+x*.5,0,.9+z*.4) for x,_,z in ground_(m,22,1.)],lambda i:rotm(rg.uniform(0,6.28),rg.normal(0,.1)),(1.,2.2),['#4a2c1a','#5a3820','#4a3220']);t=np.linspace(0,5*PI,70);r=.03+.07*t/(5*PI);A=np.stack([np.stack([np.full(70,x),.105+np.sin(t)*r,.30+np.cos(t)*r],-1) for x in(-.30,.95)],1);U=np.stack([np.stack([0*t,t*.1],-1),np.stack([0*t+2,t*.1],-1)],1);m.grid(A,U,(MAT,'#94804e'));m.grid(A,U,(MAT,'#7a683e'),flip=True)
    m.push(.62,0,.36,0,-.24);[m.box(-.42+i*.21,.02,-.015,-.22+i*.21,1.55+rg.uniform(-.03,.03),.015,(PLANK,rg.choice(['#6e5e48','#7e6c52','#5e5040'])),.005,.6) for i in range(4)];[m.box(-.43,y,.015,.43,y+.07,.045,(PLANK,'#6a5a44'),.006,.5) for y in(.3,1.15)];m.pop();Go.basket(m,.30,.72,.27,.18,0);m.push(.95,.10,.80,0,1.1);Go.basket(m,0,0,.25,.22,0);m.pop();shoes(m,-.2,.25,1.05,.0,1)
def x_ycar(m): # ox cart with its shafts down: two spoked wheels, a bed of poles; carts were few and slow in the city's lanes
    rg=m.rg;W_=(BEAM,'#7e6648');R=.62
    for s in(1,-1):
        x=s*.78;t=np.linspace(0,2*PI,37)
        for a in range(6):m.push(x,R,1.7,0,a*PI/3+.2);m.box(-.035,.0,-.035,.035,R-.05,.035,W_,.008);m.pop()
        P=[np.c_[np.full(37,x+o),R+np.sin(t)*r,1.7+np.cos(t)*r] for o,r in((-.04,R-.10),(.04,R-.10),(.045,R),(-.045,R),(-.04,R-.10))];m.grid(np.stack(P,1)[:,::1],np.stack([np.repeat(t[:,None]*.4,5,1),np.repeat(np.array([[0,.1,.25,.35,.5]]),37,0)],-1),(BEAM,'#6e5840'));m.grid(np.stack(P,1),np.stack([np.repeat(t[:,None]*.4,5,1),np.repeat(np.array([[0,.1,.25,.35,.5]]),37,0)],-1),(BEAM,'#6e5840'),flip=True);m.push(x,R,1.7,0,0,PI/2);m.lathe([(0,-.12),(.09,-.12),(.11,0),(.09,.12),(0,.12)],W_,14);m.pop()
    m.push(0,R,1.7,0,.19);m.tube([[-.92,0,0],[.92,0,0]],.045,W_,8);[m.tube([[x,.10,-1.25],[x,.10,1.2],[x*.92,.08,2.55]],[.05,.05,.036],W_,8) for x in(-.52,.52)];[m.box(-.60,.14,-1.2+i*.24,.60,.185,-1.06+i*.24,(PLANK,rg.choice(['#8a7456','#7e6a50'])),.006,.5,ax=0) for i in range(10)];[m.tube([[x,.15,z],[x*1.05,.62,z]],.02,LOG,6) for x in(-.55,.55) for z in(-1.1,0,1.0)];[m.tube([[x*1.04,.58,-1.2],[x*1.04,.58,1.1]],.018,LOG,6) for x in(-.55,.55)];m.scatter(St.seom(1),[rotm(PI/2+.1)*.95,rotm(PI/2-.1)*.95,rotm(.1)*.95],[(-.25,.19,-.6),(.24,.19,-.55),(0,.19,.35)],.1,cols=[lin('#cdb886')]);coil(m,.2,.8,.19,.18,4);m.pop();m.solid(-.9,.3,.9,3.,0,1.2)
# small things for narrow places
def x_ys0(m):Go.jar(m,-.15,.30,.52,0,(GLAZE,'#4a3220'));strew(m,proto(broom,'broom'),[(.26,0,.28)],lambda i:rotm(.4,-.20),1.2);m.lathe([(0,0),(.13,.0),(.19,.09),(.185,.09),(.12,.012),(0,.012)],(GLAZE,'#5a3820'),20,.18,0,.62)
def x_ys1(m):
    [Go.basket(m,-.18,.36,.27-.004*k,.24,.085*k) for k in range(3)];coil(m,.36,.34,0,.16,5);m.push(.30,.24,.09,0,-1.25);ki(m,0,0,0,None);m.pop();shoes(m,.12,.5,.66,.0,1)
def x_ys2(m):
    rg=m.rg;strew(m,proto(lambda q:q.tube([[0,0,-.26],[0,0,.26]],.045,(BEAM,'#ffffff'),7),'logs1'),[(-.32+.10*(i%6)+.05*(i//6%2),.05+.085*(i//6),.32+rg.normal(0,.02)) for i in range(16)],lambda i:rotm(rg.normal(0,.08),0,rg.random()*6),1.,['#8a7252','#7a6248','#98805c']);strew(m,proto(broom,'broom'),[(.45,0,.24)],lambda i:rotm(1.,-.17),1.1);Go.basket(m,.36,.60,.21,.15,0)
def x_ys3(m):
    rg=m.rg;m.box(-.42,-.04,.12,.20,.10,.52,(GRAN,'#a49a8a'),.04,.3);m.lathe([(.21,.10),(.23,.12),(.15,.26),(0,.27)],(GLAZE,'#5a3820'),20,-.14,0,.32);Go.jar(m,.42,.28,.36,0,(GLAZE,'#46301e'),False);shoes(m,-.36,.10,.66,.0,1);strew(m,proto(gourd,'gourd'),[(.40,.0,.62)],lambda i:rotm(.4,1.3),.9,['#c8a868'])
NEW={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__module__','')==__name__ and k[:3]=='x_y'}
Mk.MOD.update(NEW)
if __name__=='__main__':
    import sys;Mk.main(sys.argv[1:] or list(NEW))
