# North-east of the wall about 1800: the royal tombs Jeongneung and Uireung; in the valley Bukjeokdong the army store of the northern post, the bleaching ground, the sheds for blocks of boiled beans, broad rocks in the stream, peaches. build(kind, lod). Front of every model is +z.
# Recorded: at Jeongneung no railing and no military officials, the stone of 1770 with its words; at Uireung two mounds one above the other, both with a railing of stone, the curved wall only behind the king's, military officials, tigers whose tails curl up over the back, a T-shaped hall of eight bays with a wing at each side; that the people of the valley bleached hemp, cotton and ramie and boiled beans for the palace's soy; flat rocks over which the water spread; the peaches.
# Guessed: all measures, the openings of the wings, the words on the stone of Uireung (after the usual form), the board of the store, the form of sheds, racks and cloth.
from namgyo import *
import namgyo as Nm,upriver as Up
# ---- tombs
def rail(m,r,z0): # railing of stone round a mound: twelve posts, pairs of eight-sided bars, a short prop under the middle of each
    g=(GRAN,GST);n=12;Q=[(r*math.sin((i+.5)*2*PI/n),z0+r*math.cos((i+.5)*2*PI/n)) for i in range(n)]
    for i,(x,z) in enumerate(Q):
        m.push(x,0,z,(i+.5)*2*PI/n);m.box(-.15,-.35,-.15,.15,.10,.15,g,.02 if not m.lod else 0,.6);m.box(-.105,.10,-.105,.105,1.02,.105,g,.02 if not m.lod else 0,.6);m.lathe([(0,1.38),(.03,1.36),(.085,1.26),(.10,1.18),(.07,1.10),(.11,1.07),(.11,1.02),(0,1.02)],g,n_(m,14,8));m.pop()
        u,v=Q[(i+1)%n];a=math.atan2(-(v-z),u-x);L=math.hypot(u-x,v-z);m.push((x+u)/2,0,(z+v)/2,a)
        for y,q in((.80,.062),(.42,.055)):m.tube([[-L/2+.08,y,0],[L/2-.08,y,0]],q,g,8 if not m.lod else 6,cap=False)
        m.box(-.10,-.3,-.09,.10,.37,.09,g,.02 if not m.lod else 0,.6);m.lathe([(0,.745),(.05,.745),(.085,.68),(.055,.58),(.08,.475),(0,.475)],g,n_(m,10,6));m.solid(-L/2,-.12,L/2,.12,-1,.95);m.pop()
def foot_(m,r,z0): # ring of flat stones round the mound, sloping outward
    n=24
    for i in range(n):
        a=(i+.5)*2*PI/n;w=2*(r+.75)*math.tan(PI/n);m.push((r+.42)*math.sin(a),0,z0+(r+.42)*math.cos(a),a);m.box(-w/2+.008,-.25,-.38,w/2-.008,.055,.38,gst(m.rg,.9,1.06,GST),.015 if not m.lod else 0,.6);m.pop()
def tmk(lod): # the king's: railing, curved wall behind
    m=Mesh(3501,lod);mound(m,3.7,2.6,-1.5);foot_(m,3.7,-1.5);rail(m,5.0,-1.5);curved(m,16.4,11.,-9.2,1.6);edge(m,18.4,5.9,.55);return m
def tmq(lod): # the queen's: railing, no wall
    m=Mesh(3502,lod);mound(m,3.6,2.5,-1.5);foot_(m,3.6,-1.5);rail(m,4.9,-1.5);edge(m,18.,5.9,.55);return m
def mmo(lod): # military official of stone: helmet, scales, both hands on the sword
    m=Mesh(3505,lod);base_(m,.86,.70,.20)
    def f(P):
        q=P-np.array([0,.2,0]);S=S3(q);y=q[...,1];k=1-.16*np.clip(y/1.3,0,1)
        body=np.sqrt((q[...,0]/(.345*k))**2+(q[...,2]/(.255*k))**2)*.255-.255;body=np.maximum(body,np.maximum(-y,y-1.26));body=su(body,el(S,(.20,1.20,-.01),(.19,.14,.17)),k=.08)
        sl=su(cp(S,(.34,1.14,0),(.37,.84,.11),.125,.115),cp(S,(.37,.84,.11),(.06,.86,.27),.105,.085),k=.05);skirt=su(bx(S,(.135,.44,.240),(.100,.30,.030),.03),bx(S,(.305,.50,.03),(.045,.26,.13),.03),k=.01);belt=su(np.maximum(np.abs(y-.78)-.035,body-.018),el(q,(0,.80,.25),(.10,.075,.04)),k=.01)
        head=su(el(q,(0,1.47,.03),(.145,.18,.155)),el(q,(0,1.44,.185),(.027,.036,.024)),el(S,(.058,1.49,.14),(.042,.030,.03)),k=.025);nk=cp(q,(0,1.18,0),(0,1.40,.02),.10)
        helm=su(np.maximum(el(q,(0,1.56,.0),(.19,.25,.20)),-(q[...,1]-1.55)),el(q,(0,1.555,.02),(.225,.035,.235)),cp(q,(0,1.78,0),(0,1.94,0),.045,.022),el(S,(.165,1.44,-.04),(.045,.16,.13)),k=.02);face=su(el(S,(.058,1.50,.158),(.034,.014,.018)),el(S,(.058,1.535,.160),(.046,.012,.018)),el(q,(0,1.385,.170),(.05,.013,.015)),cp(q,(0,1.35,.15),(0,1.24,.19),.055,.02),k=.006)
        sw=su(bx(q,(0,.42,.335),(.048,.42,.018),.012),bx(q,(0,.865,.335),(.12,.028,.035),.012),cp(q,(0,.88,.335),(0,1.12,.325),.032,.030),k=.008);hands=su(el(q,(0,.94,.325),(.085,.05,.055)),el(q,(0,1.04,.32),(.08,.05,.055)),k=.02)
        sc=.010*np.sin(q[...,0]*58)*np.sin(y*52)*np.clip((1.20-y)/.08,0,1)*np.clip((y-.06)/.06,0,1);d=su(body+sc,sl,k=.05);d=su(d,skirt,belt,k=.02);d=su(d,nk,head,k=.04);d=su(d,helm,k=.012);d=su(d,face,sw,hands,k=.010);return d+worn(P)
    sculpt(m,f,(-.58,.12,-.42),(.58,2.22,.48),.021,(GRAN,GST));m.solid(-.38,-.30,.38,.36,-1,2.);return m
def shu(lod): # tiger of stone, its tail curled up and laid over the back
    m=Mesh(3508,lod);base_(m,.66,1.0,.14)
    def f(P):
        q=P-np.array([0,.14,0]);S=S3(q);body=su(cp(q,(0,.27,-.20),(0,.64,.10),.240,.190),el(S,(.17,.18,-.22),(.13,.17,.22)),k=.10);hd=su(el(q,(0,.91,.16),(.190,.170,.18)),el(q,(0,.845,.315),(.11,.078,.088)),el(S,(.05,.865,.35),(.057,.046,.05)),k=.05);ear=el(S,(.145,1.07,.12),(.064,.060,.030));eye=su(el(S,(.078,.945,.318),(.040,.034,.022)),el(S,(.085,.995,.305),(.062,.016,.024)),el(S,(.170,.87,.19),(.03,.07,.06)),k=.006);nose=el(q,(0,.895,.397),(.036,.023,.02));m_=el(q,(0,.81,.40),(.090,.010,.06))
        leg=su(ch(S,[(.13,.58,.16),(.135,.28,.27),(.13,.05,.29)],.087,.062),el(S,(.13,.045,.36),(.077,.05,.09)),k=.04);hind=el(S,(.22,.05,.04),(.077,.055,.14));tail=ch(q,[(0,.10,-.44),(.03,.30,-.47),(.02,.52,-.33),(-.02,.70,-.17),(.05,.82,-.09),(.11,.76,-.10)],.050,.036)
        st=.010*np.sin(q[...,1]*34+np.abs(q[...,0])*18)*(q[...,2]<.14);d=su(body+st,hd,k=.08);d=su(d,leg,hind,k=.035);d=su(d,ear,eye,nose,tail,k=.012);return np.maximum(d,-m_)+worn(P,.003)
    sculpt(m,f,(-.37,.08,-.60),(.37,1.30,.55),.020,(GRAN,GST));m.solid(-.28,-.48,.28,.46,-1,1.2);return m
def bgn(lod,seed,rows): # stele house of one bay
    m=pav(lod,seed,[-1.5,1.5],[-1.5,1.5],t=.5,b=.53,hc=3.0,r=.135,st=lambda s,i:dict(style='bars',low=.45),out=.70,figs=0,hr=1.6,big=.62,ov=1.1,steps=(('F',0,1.3),),boards=[],ceil=True);stele(m,['']);big_=max(map(len,rows));words(m,rows,.285,0,2.60,.1512,.27 if big_<6 else 1.40/big_/.98);return m
def jjw(lod): # hall for the offerings at Uireung: three bays, a wing of one bay at each side, a porch three bays deep: eight bays in all
    X=[-4.8,-1.8,1.8,4.8];Z=[-2.85,0,2.85];W=2.5;t=.92;b=.96;hc=3.05;m=Mesh(3521,lod);rg=m.rg;n=3;s_=2.45;D_=n*s_+.1;px=2.95;xw=4.8+W
    for x0,x1,z0,z1,sk in((-xw-1.05,xw+1.05,-3.95,3.95,''),(-px,px,3.95,3.95+D_,'b')):tier(m,x0,x1,z0,z1,t,0,rg,skip=sk,cap=.20);slabs(m,x0+.36,z0+.36 if not sk else z0-.4,x1-.36,z1-.36,t,rg,.45,col='#8f8f8c')
    st=lambda s,i:dict(style='door',nl=4,open_=.95 if i==1 else 0,kind='diag',low=.5,tr=0) if s=='F' else dict(style='wall')
    def furn(m,X,Z,b):
        y=b+.012
        for s in(1,-1):m.box(s*1.15-.85,y,-2.35,s*1.15+.85,y+.42,-1.40,(FINE,'#7a2418'),.02,.6);m.box(s*1.15-.78,y+.42,-2.28,s*1.15+.78,y+.47,-1.47,(CLOTH,'#b48a34'),.01,.5);J.table(m,s*1.15,-.55,y,1.9,.78,.82,'#1f1512');Na.candle(m,s*2.3,.4,y,1.05) # a seat for each of the two spirits
        J.table(m,0,.62,y,.62,.42,.62,'#7a2418');m.lathe([(0,.0),(.07,0),(.10,.04),(.11,.12),(.08,.15),(0,.14)],(BRONZE,'#8a7240'),n_(m,16,8),0,y+.64,.62)
        if not m.lod:
            for s in(1,-1):
                for i in range(5):m.lathe([(0,0),(.05,0),(.045,.05),(.10,.07),(.105,.085),(0,.08)],(BRONZE,'#9a7c3c'),12,s*1.15-.68+.34*i,y+.84,-.45)
            Mk.matg(m,-1.3,1.3,1.1,2.1,y)
    pav(lod,3521,X,Z,t,b,hc,.17,st,'gab',out=1.1,ov=1.15,steps=(),boards=[],ceil=True,furn=furn,ground=False,m=m)
    yc=b+hc;r=.165;RC=(PAINT,'#a8392a');GB=(PAINT,'#3f8474')
    # wings: open bays under a lower roof that runs in below the gable of the hall
    yw=yc-.55
    for s in(1,-1):
        for z in(-2.5,0,2.5):
            if z==0 and lod:continue
            Pk.column(m,s*xw,z,t,yw,.15,base=True,head=1);m.solid(s*xw-.15,z-.15,s*xw+.15,z+.15,-1,yw)
        for z in(-2.5,2.5):a,c=sorted((s*(4.8+.16),s*(xw-.12)));Pk.beamx(m,a,c,yw-.17,z,.32,.16,'beam')
        for z0,z1 in((-2.38,-.12),(.12,2.38)):Pk.beamz(m,z0,z1,yw-.17,s*xw,.32,.16,'beam')
        m.push(s*(4.8+W/2-.1),0,0,0 if s>0 else PI);[m.tube([[-W/2+.2,yw+.10,z],[W/2+.55,yw+.10,z]],.11,GB,n_(m,10,6)) for z in(-2.5,2.5)];gable(m,W+.2,5.0,yw+.12,.85,.60,(0,1),slope=.50);m.pop()
        m.push(s*xw,0,0,s*PI/2);m.poly([(-2.5,yw),(2.5,yw),(2.5,yw+.12),(.14,yw+1.32),(-.14,yw+1.32),(-2.5,yw+.12)],.05,RC,0);m.pop()
    # porch
    Xp=[-1.8,1.8];Zp=[2.85+s_*(i+1) for i in range(n)]
    for z in Zp:
        for x in Xp:Pk.column(m,x,z,t,yc,r,base=True,head=1);m.solid(x-r,z-r,x+r,z+r,-1,yc)
    for x in Xp:
        for z0,z1 in zip([2.85]+Zp[:-1],Zp):Pk.beamz(m,z0+.14,z1-.12,yc-.18,x,.34,.17,'beam')
    for z in Zp:Pk.beamx(m,Xp[0]+.12,Xp[1]-.12,yc-.18,z,.34 if z==Zp[-1] else .30,.17,'beam' if z==Zp[-1] else 'beam2')
    L=Zp[-1]-1.0;yax=yc+.34;m.push(0,0,1.0+L/2,-PI/2);[m.tube([[-L/2+1.9,yax,z],[L/2+.5,yax,z]],.12,GB,n_(m,12,6)) for z in Xp];[m.box(-L/2+1.9,yc,z-.05,L/2+.2,yax-.08,z+.05,RC,.01 if not lod else 0,.6,ax=0) for z in Xp];gable(m,L,3.6,yax,1.08,.65,(0,1),slope=.62);m.pop()
    m.push(0,0,Zp[-1]);m.poly([(-1.8,yc),(1.8,yc),(1.8,yc+.34),(.12,yc+1.40),(-.12,yc+1.40),(-1.8,yc+.34)],.05,RC,0);m.pop()
    if not lod:Pk.coffers(m,Xp[0]+.1,2.95,Xp[1]-.1,Zp[-1]-.1,yc+.12,.52) if hasattr(Pk,'coffers') else None
    else:m.quad([Xp[0],yc+.1,2.85],[Xp[1],yc+.1,2.85],[Xp[1],yc+.1,Zp[-1]],[Xp[0],yc+.1,Zp[-1]],(PAINT,'#2a4a3c'),seg=4)
    for s,z,w,c in((1,3.95+1.55,1.5,True),(1,3.95+4.6,1.2,False),(-1,3.95+4.2,1.2,False)):
        m.push(0,0,0,s*PI/2);m.push(-s*z,0,px);stairs(m,w,t,0,rg,n=4,cheek=c)
        if c and not lod:[(m.tube([[q*(w/2+.13)-.09,.30,1.42],[q*(w/2+.13)-.07,.30,1.42],[q*(w/2+.13)+.07,.30,1.42],[q*(w/2+.13)+.09,.30,1.42]],[.25,.29,.29,.25],(GRAN,GST),20)) for q in(1,-1)]
        m.pop();m.pop()
    m.floor(-px,3.9,px,3.95+D_,t);m.floor(-xw-1.05,-3.95,xw+1.05,3.95,t);return m
def bwi(lod): # kneeling place beside the red-arrow gate
    m=Mesh(3530,lod);rg=m.rg;[m.box(x0+.006,-.3,z0+.006,x0+.894,.14,z0+.894,gst(rg,.9,1.08,GST),.02 if not lod else 0,.6) for x0 in(-.9,0) for z0 in(-.9,0)];m.floor(-.9,-.9,.9,.9,.14);return m
def gcb(lod): # low bridge of stone before a tomb: rough blocks in the brook, long slabs across; 5.2 m from bank to bank, walked along z
    m=Mesh(3531,lod);rg=m.rg;g=(GRAN,GST)
    for z in(-1.25,1.25):
        for x in(-1.05,0,1.05):m.push(x,0,z,rg.normal(0,.05));m.box(-.46,-1.8,-.30,.46,-.10,.30,gst(rg,.72,.94,GST),.05 if not lod else 0,.7);m.pop()
    for s in(1,-1):m.box(-1.75,-1.8,s*2.75-.32,1.75,-.10,s*2.75+.32,gst(rg,.78,.95,GST),.05 if not lod else 0,.8)
    for z0,z1 in((-3.0,-1.25),(-1.25,1.25),(1.25,3.0)):
        x=-1.7
        for w in(.66,.72,.64,.70,.68):m.box(x+.008,-.10,z0+.006,x+w-.008,.16+rg.normal(0,.008),z1-.006,gst(rg,.88,1.08,GST),.025 if not lod else 0,.7);x+=w
    for s in(1,-1):m.box(s*1.62-.10,.14,-2.95,s*1.62+.10,.30,2.95,g,.03 if not lod else 0,.8);m.solid(s*1.62-.12,-2.95,s*1.62+.12,2.95,-2,.4)
    m.floor(-1.7,-3.,1.7,3.,.16);return m
# ---- the valley
def bkg(lod): # gate of the army's northern store with its board
    h=Up.hang;Up.hang=lambda m,t,*a:h(m,'城北屯',*a)
    try:return Up.hjg(lod)
    finally:Up.hang=h
CB=('#a8946a','#b8a67e','#c9ba94','#d8ccae','#e4dbc4','#eee8d8')
CL=('#efeadc','#e9e2cf','#ddd0b0','#cdbb92','#f4f1e8','#d6c69e')
def cloth(m,x,z0,z1,w,c,a=0,y=.02): # one length of cloth on the grass, held at the ends by stones
    rg=m.rg;n=max(3,int((z1-z0)/(.28 if not m.lod else 2.4)));k=5 if not m.lod else 1;u=np.linspace(0,1,n+1);p,q=rg.uniform(0,6,2);X,V=np.meshgrid(np.linspace(-w/2,w/2,k+1),z0+(z1-z0)*u,indexing='ij');U=np.meshgrid(np.linspace(0,1,k+1),u,indexing='ij')[1]
    b=.05*np.sin(V*.7+p)*np.sin(V*.31+q);Y=y+.018*np.abs(np.sin(V*2.3+p+X*3))+.012*np.sin(V*5.1+X*9+q)+.012*(np.abs(X)/w*2)**2;P=np.stack([x+X+b,Y,V],-1);m.grid(P,np.stack([X,V],-1)*1.3,(CLOTH,c),flip=False);m.grid(P-[0,.006,0],np.stack([X,V],-1)*1.3,(CLOTH,c),flip=True)
    if not m.lod:
        for e in(z0+.12,z1-.12):
            for s in(-1,1):m.push(x+s*w*.34,y+.05,e+rg.normal(0,.04),rg.uniform(0,3));m.lathe([(0,.05),(.05,.035),(.07,0),(.05,-.03),(0,-.04)],gst(rg,.6,.9,GST),9);m.pop()
def blc(lod,seed=3541,L=11.): # bleaching ground, 8 by 12 metres: lengths of ramie, hemp and cotton side by side, raw ones yellow, finished ones white
    m=Mesh(seed,lod);rg=m.rg;x=-3.7;i=0
    while x<3.7:
        w=rg.choice([.33,.36,.40,.55]);z0=-L/2+rg.uniform(0,1.1);z1=L/2-rg.uniform(0,1.6);stage=(x+3.7)/7.4
        if rg.random()<.90:cloth(m,x+w/2,z0,z1,w,CB[int(np.clip(stage*5+rg.normal(0,.9),0,5))])
        x+=w+rg.uniform(.10,.22);i+=1
    return m
def bll(lod): # wet cloth over poles on forked sticks
    m=Mesh(3543,lod);rg=m.rg
    for z in(-1.0,1.0):
        for x in(-4.2,-1.4,1.4,4.2):m.tube([[x,-.3,z],[x+rg.normal(0,.03),1.95,z]],.035,LOG,7);[m.tube([[x,1.90,z],[x+s*.10,2.08,z]],.022,LOG,6) for s in(1,-1)];m.solid(x-.08,z-.08,x+.08,z+.08,-1,2)
        m.tube([[-4.5,2.0,z],[0,1.96,z],[4.5,2.0,z]],.030,LOG,7);x=-4.0
        while x<3.9:
            w=rg.choice([.34,.38,.54]);f,g=rg.uniform(1.1,1.75),rg.uniform(.9,1.7);c=CL[rg.integers(0,6)];k=4 if not lod else 1;n=10 if not lod else 3;p=rg.uniform(0,6);X,V=np.meshgrid(np.linspace(0,w,k+1),np.linspace(0,1,n+1),indexing='ij')
            for s,h in((1,f),(-1,g)):
                P=np.stack([x+X,2.03-h*V-.035*(1-V)**6,z+s*(.035+.05*V+.030*np.sin(X/w*7+p)*V)],-1);m.grid(P,np.stack([X,V*h],-1)*1.3,(CLOTH,c),flip=s>0);m.grid(P-[0,0,s*.006],np.stack([X,V*h],-1)*1.3,(CLOTH,c),flip=s<0)
            x+=w+rg.uniform(.05,.5)
    return m
def rope(m,x,z,y0,y1):m.tube([[x,y0,z],[x+m.rg.normal(0,.01),(y0+y1)/2,z],[x,y1,z]],.011,(MAT,'#b49a58'),5)
def block(q):q.box(-.085,-.075,-.13,.085,.075,.13,(EARTH2,'#ffffff'),.030,.4) # block of beans, pressed in a frame
BC_=['#b88c54','#a97d48','#c29a62','#9a7242','#8e6c44']
def hung(m,x,z,y,n): # blocks tied in straw, one under the other
    rg=m.rg;rope(m,x,z,y-.02-n*.34,y);O=[(x,y-.28-.34*i,z) for i in range(n)];a=rg.uniform(0,3)
    if m.lod:[m.box(x-.09,p[1]-.08,z-.12,x+.09,p[1]+.08,z+.12,(EARTH2,BC_[0]),0) for p in O];return
    m.scatter(proto(block,'mejublk'),[rotm(a+rg.normal(0,.3),rg.normal(0,.08),rg.normal(0,.08)) for _ in O],O,.08,cols=[lin(rg.choice(BC_)) for _ in O])
    for p in O:[m.tube([[p[0]+s*.095,p[1]-.08,p[2]],[p[0]+s*.10,p[1],p[2]],[p[0],p[1]+.17,p[2]]],.008,(MAT,'#b49a58'),4,cap=False) for s in(1,-1)]
def mej(lod): # long shed with the blocks hung up to dry and take mould: open in front, rows of poles under the roof
    m=Mesh(3551,lod);rg=m.rg;w,d,h,R=9.6,4.2,2.55,1.35;Ga.shed(m,w,d,h,R)
    for z in(-1.35,-.45,.45,1.35):
        m.tube([[-w/2+.1,h-.10,z],[w/2-.1,h-.10,z]],.035,LOG,7)
        for x in np.arange(-w/2+.45,w/2-.3,.42 if not lod else .84):
            if rg.random()<.9:hung(m,x+rg.normal(0,.03),z,h-.12,int(rg.integers(3,5)) if z<1 else int(rg.integers(1,3)))
    for x in(-3.2,0,3.2):m.solid(x-.9,-1.6,x+.9,.7,-1,2)
    if not lod:Mk.strew(m,proto(Mk.strawp,'strawp'),[(rg.uniform(-4.6,4.6),.012,rg.uniform(-1.9,1.9)) for _ in range(220)],lambda i:rotm(rg.uniform(0,6.28)),(.8,1.5),['#cdb878','#b0a060','#a89858'])
    return m
def beans(m,x0,x1,z0,z1,y,n):
    rg=m.rg;O=[(rg.uniform(x0,x1),y+.016,rg.uniform(z0,z1)) for _ in range(n)];m.scatter(proto(lambda q:q.lathe([(0,.016),(.012,.011),(.016,0),(.012,-.011),(0,-.016)],(FINE,'#ffffff'),8),'soybean'),[np.eye(3)*rg.uniform(.85,1.15) for _ in O],O,.08,cols=[lin(rg.choice(['#cfae6a','#c49c54','#d9bd80'])) for _ in O])
def mjb(lod): # where the beans are boiled: three great cauldrons walled into one hearth under a straw roof, one with its lid off, tubs, a mash trough with two long pestles, wood
    m=Mesh(3552,lod);rg=m.rg;Ga.shed(m,9.0,4.6,2.75,1.45)
    for i,x in enumerate((-3.0,-.9,1.2)):
        Dn.big(m,x,-1.1,0,(FINE,'#b08a4c'),0,i<2)
        if i!=1:m.lathe([(0,1.22),(.07,1.21),(.07,1.15),(.25,1.13),(.68,1.04),(.80,1.00),(.80,.97),(0,.97)],(METAL,'#2a2826') if 'METAL' in globals() else (STONE,'#2a2826'),n_(m,28,12),x,0,-1.1)
        elif not lod:beans(m,x-.48,x+.48,-1.1-.48,-1.1+.48,.895,420)
    m.box(-3.4,.05,.85,-.9,.62,1.55,(WOOD,'#7a6044'),.07 if not lod else 0,.7,ax=0);m.box(-3.2,.50,.98,-1.1,.635,1.42,(EARTH2,'#b08c50'),.02 if not lod else 0,.4);m.solid(-3.4,.85,-.9,1.55,-1,.7) # trough hollowed from a trunk
    for x,a in((-2.7,.32),(-1.5,-.28)):m.push(x,.60,1.2,.4,0,a);m.tube([[0,0,0],[0,.35,0],[0,.75,0],[0,1.1,0],[0,1.5,0]],[.075,.07,.03,.065,.07],(WOOD,'#8a7050'),n_(m,10,6));m.pop()
    if lod:m.box(3.0,0,-1.9,4.1,1.3,-.9,(PLANK,'#9a7a54'),0,.6)
    else:Hs.firewood(m,3.5,-1.4,1.8,1.4)
    Go.basket(m,.2,1.3,.36,.34,0);beans(m,-.10,.50,1.02,1.58,.27,260) if not lod else None;Go.jar(m,2.1,1.5,.66);Go.jar(m,2.85,1.35,.58)
    return m
def mjm(lod): # blocks fresh from the frame, drying on straw mats; the wooden frame and a tub beside them
    m=Mesh(3553,lod);rg=m.rg
    for z in(-.95,.55):
        Mk.matg(m,-2.2,2.2,z-.62,z+.62)
        O=[(x+rg.normal(0,.015),.10,zz+rg.normal(0,.015)) for x in np.arange(-1.95,2.0,.30) for zz in(z-.34,z+.02,z+.38) if rg.random()<.9]
        if lod:m.box(-2.05,.02,z-.48,2.05,.15,z+.50,(EARTH2,'#b08c50'),0,.5)
        else:m.scatter(proto(block,'mejublk'),[rotm(rg.normal(0,.08)) for _ in O],O,.07,cols=[lin(rg.choice(['#c29a58','#b88e4c','#cba668'])) for _ in O])
    for s in(1,-1):m.box(2.55,0,.0+s*.17-.02,2.95,.17,.0+s*.17+.02,(PLANK,'#9a7c56'),.006 if not lod else 0);m.box(2.75+s*.13-.02,0,-.17,2.75+s*.13+.02,.17,.17,(PLANK,'#9a7c56'),.006 if not lod else 0)
    Go.basket(m,2.9,.95,.30,.30,0);return m
def flr(lod,seed=3561,R=(6.5,4.6)): # broad flat rock in the stream: granite in two or three sheets, worn round by the water, pools and runnels in it. Its top is y=0
    m=Mesh(seed,lod);g=np.random.default_rng(seed);nt=n_(m,190,40);ne=n_(m,64,10);f=np.linspace(0,2*PI,nt+1);e=np.r_[0,np.linspace(.03,1,ne)];F_,E_=np.meshgrid(f,e,indexing='ij');a1,a2,a3=g.uniform(0,6,3)
    k=1+.13*np.sin(F_*2+a1)+.09*np.sin(F_*3+a2)+.05*np.sin(F_*7+a3);x=E_*k*np.cos(F_)*R[0];z=E_*k*np.sin(F_)*R[1]
    q=x*.45+z*.22+.5*np.sin(x*.5+a1)+.35*np.sin(z*.8+a2);s=np.floor(q);t=q-s;step=.30*(s+np.clip(t/.07,0,1)**2)*-.55 # sheets that step down with the stream
    run=.09*np.exp(-((z-.8*np.sin(x*.5+a3))/.55)**2)+.05*np.exp(-((z+1.6-.5*np.sin(x*.7))/.35)**2);y=.12+step*.5-run+.025*np.sin(x*2.1+a2)*np.sin(z*2.4+a1)+.008*np.sin(x*9)*np.sin(z*8+a3);edge_=np.clip((E_-.86)/.14,0,1);cr=np.maximum(np.exp(-((x-.6*z+.25*np.sin(z*2.2+a1)-1.1)/.07)**2),np.exp(-((z+.35*x+.2*np.sin(x*2.6+a2)+.6)/.06)**2));y=y-.035*cr;y=y-1.5*edge_**2.2
    P=np.stack([x,y,z],-1);m.grid(P,np.stack([x,z],-1)/1.5,(GRAN,'#b9b3a4'),flip=True);wet=np.clip(1-(y+.02)/.07,0,1)*.45
    Up.stain(m,x.size,(1-wet)*(1-.45*np.exp(-(t/.05)**2))*(1-.30*cr)*(1+.14*np.sin(x*.9+a1)*np.sin(z*1.3+a2)+.10*np.sin(s*2.4+a3)),.25*edge_+.15*(run>.05))
    m.floor(-R[0]*.72,-R[1]*.72,R[0]*.72,R[1]*.72,.02);return m
PF=[tuple(int(w)/100 for w in q.split(',')) for q in "201,373,32;-50,421,0;95,320,15;136,257,88;-128,320,90;92,329,81;86,304,-13;-44,286,87;-65,290,-184;-119,336,-145;-121,338,-120;-21,299,-136;-67,336,-188;-68,300,-175;57,412,-51;-4,289,94;81,367,65;8,291,-156;34,329,162;-91,328,84;-9,184,-67;82,376,71;110,284,117;74,395,82;2,321,-152;-25,305,-125;161,322,5;-126,419,-33;48,327,160;43,401,-58;-105,351,-145;100,323,-9;93,325,94;65,406,-11;-5,287,-157;92,310,-18;193,322,-10;15,309,34;124,312,-118;-89,405,-6;-16,265,1;-8,298,-158;-66,318,-190;-45,380,-94;-63,415,10;-98,392,103;45,339,170;67,415,-13;114,287,104;27,314,168;-84,386,86;-65,344,-148;26,222,-67;59,421,-19;124,266,97;59,398,-54;-143,321,-119;-125,402,-28;-100,393,91;-110,317,87;106,311,-130;-102,351,-120;40,319,154;-162,372,49;-37,249,-83;-112,333,-131;186,393,38;140,315,-101;-11,275,111;84,315,1;-10,278,36;1,305,-122;75,392,58;76,415,-70;80,410,-22;89,340,-162;-121,379,84;6,299,-144;-100,410,102;69,379,63;-130,323,75;123,352,-160;-113,385,98;43,421,-53;124,323,-100;34,342,156;-58,315,-170;-64,392,-111;118,280,111;105,291,110;-77,436,30;87,419,-12;25,183,-70;74,416,-92;-77,219,-91;-134,401,-40;-67,295,-165;13,275,108;97,332,102;-92,406,98;122,336,70;-80,393,-72;80,425,-22;-138,408,-35;130,335,-121;181,378,26;-57,372,-78;-13,304,96;-115,390,-13;175,340,18;-77,340,-167;102,324,2;117,314,77;83,291,-2;138,309,-130;-115,314,74;95,349,-160;-23,285,-128;-102,326,-135;8,279,95".split(';')] # points on the leaves of the fruit tree that js/flora.js draws (tree 6)
def pfr(lod): # peaches on a tree of the orchard: the page sets this over the tree it has drawn, with the same turn. Early summer: still small, green with a red cheek
    m=Mesh(3571,lod);rg=m.rg;O=[(x,y-.07,z) for x,y,z in(PF if not lod else PF[::3])]
    def pc(q):
        q.lathe([(0,-.036),(.027,-.025),(.036,.002),(.023,.029),(0,.028)],(FINE,'#ffffff'),9 if not lod else 5)
        if not lod:q.tube([[0,.02,0],[.006,.05,0],[.004,.085,.004]],.0035,(FINE,'#6a5a48'),4)
    m.scatter(proto(pc,'peach'+str(lod)),[rotm(rg.uniform(0,6),rg.uniform(-.4,.4))*(rg.uniform(.82,1.2) if not lod else 1.5) for _ in O],O,.08,cols=[lin(rg.choice(['#dcdc94','#ecb896','#ccd486','#efa68e','#e2d092','#e69884'])) for _ in O]);return m
def wsp(lod):import gaecheon;return gaecheon.wsh(lod) # a place to wash at the edge of the stream
def pbk(lod): # first peaches for the city: three baskets on a mat, one on a back-frame
    m=Mesh(3572,lod);rg=m.rg;Mk.matg(m,-1.1,1.1,-.5,.6);pr=proto(lambda q:q.lathe([(0,-.050),(.030,-.044),(.049,-.014),(.049,.014),(.032,.040),(.012,.047),(0,.040)],(FINE,'#ffffff'),12),'peach0')
    for x,z,r,h in((-.66,0,.31,.26),(.08,.06,.34,.28),(.78,-.02,.29,.24)):
        Go.basket(m,x,z,r,h,.02);O=[]
        for lay in range(4):
            q=r*(.90-.24*lay)
            for i in range(max(1,int(2*PI*q/.10))):O.append((x+q*math.cos(i*.10/q+lay),h+.03+.072*lay,z+q*math.sin(i*.10/q+lay)))
            for i in range(int(2*PI*max(q-.10,0)/.10)):O.append((x+(q-.10)*math.cos(i*.10/(q-.10)+lay),h+.045+.072*lay,z+(q-.10)*math.sin(i*.10/(q-.10)+lay)))
        if lod:m.lathe([(0,h+.28),(r*.5,h+.20),(r*.95,h+.02)],(FINE,'#cf8a5c'),10,x,0,z)
        else:m.scatter(pr,[rotm(rg.uniform(0,6),rg.uniform(-.5,.5)) for _ in O],O,.08,cols=[lin(rg.choice(['#dcb684','#d88e74','#cdbb7c','#e0a088','#c8bc74'])) for _ in O])
    m.solid(-1.,-.35,1.1,.4,-1,.5);return m
KIND=dict(tmk=tmk,tmq=tmq,mmo=mmo,shu=shu,bgj=lambda l:bgn(l,3515,['朝鮮國','神德王后','貞陵']),bgu=lambda l:bgn(l,3516,['朝鮮國','景宗大王懿陵','宣懿王后祔']),jjw=jjw,bwi=bwi,gcb=gcb,bkg=bkg,
  blc=blc,bld=lambda l:blc(l,3542,9.),bll=bll,mej=mej,mjb=mjb,mjm=mjm,flr=flr,fls=lambda l:flr(l,3562,(4.4,3.4)),pfr=pfr,pbk=pbk,wsp=wsp)
OWN=set(KIND);SHR={'bgj','bgu','jjw'};RAW=OWN-{'bgj','bgu','jjw','bkg'};DULL=set();KEEP=Nm.KEEP+('mejublk','soybean','peach0','peach1','coal')
def build(kind='tmk',lod=0):
    k0=(Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR);Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=KIND,RAW,DULL,set(),KEEP,SHR
    try:
        m=Db.build(kind,lod)
        for c in m.c+[q[1][3] for q in m.inst]:q_=np.asarray(c)[:,3];k=q_==256;c[k,3]=MAT;c[k,:3]*=1.35;k=q_>256;c[k,3]=CLOTH
        return m
    finally:Db.KIND,Db.RAW,Db.DULL,Db.SLIM,Db.KEEP,Db.SHR=k0
