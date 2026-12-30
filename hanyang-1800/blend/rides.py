"""What people of rank were carried in and rode on, for the street of the ministries: python3 blend/rides.py [names] -> V_*.pkl in $HANYANG_WORK/b. unreal/motion.py (`rides`) sets them moving.
Recorded: the one-wheeled chair (choheon) for the second rank and above, with a seat like a chair, a rest for the feet, long shafts before and behind, black lacquer for officials; six to nine men went with it.
Guessed: sizes, the open litter (pyeonggyoja) in detail, where the bearers stand (one behind the other between the poles). Measures: x to the right, z forward, y from the ground."""
import os,sys,math,pickle,numpy as np
from wares import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B=os.environ.get('HANYANG_WORK',ROOT+'/work')+'/b/';PH=.70;PX=.315 # height and half distance of the poles
LAC=(GLAZE,'#17110f');RED=(FINE,'#6e2418');WD=(FINE,'#4a3020');BR=(BRONZE,[3.0,2.2,1.05]);IR=(BRONZE,'#3e3a36');WR=1.286/PI # the wheel makes half a turn while the bearers take two steps
def poles(m,z0,z1,mat,r=.027,y=PH):
    for s in(1,-1):
        m.tube([[s*PX,y,z0],[s*PX,y+.004,0],[s*PX,y,z1]],[r*.8,r,r*.8],mat,9,seg=.25)
        for z in(z0+.02,z1-.02):m.tube([[s*PX,y,z-.03],[s*PX,y,z+.03]],r*.98,BR,9)
def wheel(m): # iron-shod wheel of the one-wheeled chair, turning about x
    a=np.linspace(0,2*PI,49);r=WR
    m.tube(np.c_[0*a,r+np.sin(a)*(r-.040),np.cos(a)*(r-.040)],.030,LAC,8,cap=False);m.tube(np.c_[0*a,r+np.sin(a)*(r-.010),np.cos(a)*(r-.010)],.0165,IR,7,cap=False)
    for k in range(8):t=k*PI/4;d=np.array([0,math.sin(t),math.cos(t)]);m.tube([[0,r,0]+d*.05,[0,r,0]+d*(r-.05)],[.019,.015],LAC,7);m.tube([[0,r,0]+d*(r-.09),[0,r,0]+d*(r-.055)],.020,BR,7)
    m.tube([[-.075,r,0],[.075,r,0]],.060,LAC,14);[m.tube([[s*.055,r,0],[s*.080,r,0]],.064,BR,14) for s in(1,-1)];m.tube([[-.16,r,0],[.16,r,0]],.020,IR,8)
def choh(m):
    r=WR;poles(m,-2.75,2.75,LAC)
    for z in(-1.02,-.36,.36,1.02):m.tube([[-PX,PH,z],[PX,PH,z]],.019,LAC,7)
    for s in(1,-1): # the fork that holds the axle
        m.beam([s*.135,r-.03,0],[s*.150,PH+.02,0],.036,.075,LAC,.008);m.tube([[s*.142,r+.03,.02],[s*.20,PH,.34]],.012,IR,6);m.tube([[s*.142,r+.03,-.02],[s*.20,PH,-.34]],.012,IR,6);m.beam([s*.15,PH,-.42],[s*.15,PH,.42],.05,.05,LAC,.008)
    y=1.145
    for sx in(1,-1):
        for sz in(1,-1):m.beam([sx*.23,PH,sz*.20],[sx*.235,y,sz*.215],.036,.036,LAC,.006);m.lathe([(.026,0),(.030,.012),(.026,.03),(0,.03)],BR,10,sx*.23,PH+.024,sz*.20)
        m.tube([[sx*.23,PH+.03,-.20],[sx*.232,PH+.20,0],[sx*.23,PH+.03,.20]],.010,LAC,6,seg=.05)
    m.box(-.285,y,-.265,.285,y+.040,.275,LAC,.010);m.box(-.255,y+.038,-.235,.255,y+.100,.255,(CLOTH,'#b98a4e'),.026,.12);m.tube([[a,y+.098,.250] for a in np.linspace(-.24,.24,9)],.006,(CLOTH,'#7a2c24'),5) # deer leather cushion
    for s in(1,-1): # arms and back
        m.tube([[s*.262,y+.03,-.245],[s*.268,y+.40,-.285],[s*.262,y+.60,-.330]],[.017,.016,.013],LAC,8,seg=.06);m.tube([[s*.262,y+.27,-.262],[s*.278,y+.285,-.02],[s*.276,y+.262,.215],[s*.262,y+.19,.262],[s*.258,y+.03,.255]],[.016,.017,.016,.014,.014],LAC,8,seg=.04);m.lathe([(0,.0),(.017,.0),(.024,.014),(.017,.030),(0,.036)],BR,10,s*.262,y+.598,-.330)
        for z in(-.12,.04,.16):m.tube([[s*.265,y+.03,z],[s*.274,y+.272,z]],.0075,LAC,6)
    t=np.linspace(0,1,10);X=np.linspace(-.235,.235,9);G=np.stack([np.stack([X,np.full(9,y+.11+.47*q),-.262-.068*q**1.4+.018*(1-(X/.235)**2)*math.sin(q*3)],-1) for q in t],1);U=np.stack([np.repeat(X[:,None],10,1),np.tile(t*.5,(9,1))],-1)/.45
    m.grid(G,U,(CLOTH,'#b98a4e'),cu=True);m.grid(G-[0,0,.030],U,(CLOTH,'#7a5a30'),flip=True,cu=True);m.tube(np.c_[X,np.full(9,y+.585),-.345+.0*X],.017,LAC,8)
    m.box(-.26,PH+.030,.24,.26,PH+.055,.56,LAC,.008);m.box(-.23,PH+.054,.27,.23,PH+.066,.53,(MAT,'#b89a62'),.003,.2);[m.beam([s*.245,PH+.04,.30],[s*.235,y+.01,.24],.022,.022,LAC,.004) for s in(1,-1)] # rest for the feet
    [m.tube([[s*PX,PH-.02,z],[s*PX,PH-.13,z+.01],[s*(PX-.004),PH-.25,z]],[.006,.017,.002],(CLOTH,'#a8322a'),7) for s in(1,-1) for z in(-.62,.62)]
def lattice(m,x,y0,y1,z0,z1,s,mat): # window of thin bars over paper, in a side wall
    m.box(x-.006,y0,z0,x+.006,y1,z1,(HANJI,'#d8ccaa'),.001)
    for z in np.linspace(z0,z1,7):m.box(x-.012,y0,z-.006,x+.012,y1,z+.006,mat,.002)
    for y in np.linspace(y0,y1,6):m.box(x-.011,y-.005,z0,x+.011,y+.005,z1,mat,.002)
    for a,b,c,d in((y0-.03,y0,z0-.03,z1+.03),(y1,y1+.03,z0-.03,z1+.03),(y0,y1,z0-.03,z0),(y0,y1,z1,z1+.03)):m.box(x-.018,a,c,x+.018,b,d,mat,.003)
def gama(m,c='#1b1512'): # closed sedan chair of a high official's house
    k=(GLAZE,c);poles(m,-2.70,2.70,WD);y0=PH-.27;y1=y0+1.12;w=.285+.0;W2_=.455;D_=.49
    W2_=.29 # the box hangs between the poles
    m.box(-W2_-.0,y0,-D_,W2_,y0+.05,D_,k,.008,.4);[m.box(sx*W2_-.022,y0,sz*D_-.022,sx*W2_+.022,y1,sz*D_+.022,k,.005,.5) for sx in(1,-1) for sz in(1,-1)]
    for s in(1,-1):m.box(s*W2_-.010,y0+.04,-D_,s*W2_+.010,y0+.52,D_,(FINE,'#5a1f18'),.002,.4);m.box(s*W2_-.016,y0+.50,-D_,s*W2_+.016,y0+.54,D_,k,.003,.4);lattice(m,s*W2_,y0+.60,y1-.10,-.26,.26,s,k);[m.box(s*W2_-.010,y0+.54,min(a,b),s*W2_+.010,y1,max(a,b),(FINE,'#5a1f18'),.002) for a,b in((-.30,-D_),(.30,D_))];m.box(s*W2_-.010,y1-.075,-.3,s*W2_+.010,y1,.3,(FINE,'#5a1f18'),.002)
    m.box(-W2_,y0+.04,-D_-.010,W2_,y1,-D_+.010,(FINE,'#5a1f18'),.002,.4);[m.box(-W2_,y,-D_-.016,W2_,y+.035,-D_+.016,k,.003) for y in(y0+.5,y1-.04)]
    for i in range(34):y=y0+.09+i*(y1-y0-.13)/34;m.tube([[-W2_+.02,y,D_+.004],[W2_-.02,y,D_+.004]],.0095,(MAT,'#a88a4c' if i%5 else '#7a3a24'),5,cap=False) # blind before the door
    [m.tube([[x,y0+.09,D_+.014],[x,y1-.04,D_+.014]],.005,(CLOTH,'#7a2c24'),5,cap=False) for x in(-.16,0,.16)]
    E=.13;R=[(W2_+E,D_+E,y1+.015),(W2_+E-.004,D_+E-.004,y1+.045),(W2_+.03,D_+.03,y1+.095),(.17,.25,y1+.20),(.055,.09,y1+.27)];n=12 # roof: four slopes, corners a little raised
    def ring(a,b,y,up):
        P=[];q=np.linspace(-1,1,n,endpoint=False)
        for f in(lambda t:(t*a,b),lambda t:(a,-t*b),lambda t:(-t*a,-b),lambda t:(-a,t*b)):
            for t in q:x,z=f(t);P.append([x,y+up*abs(t)**5,z])
        P.append(P[0]);return np.array(P)
    G=np.stack([ring(a,b,y,u) for (a,b,y),u in zip(R,(.045,.045,.02,.0,0))],1);L=len(G);m.grid(G,np.stack([np.repeat(np.linspace(0,4,L)[:,None],5,1),np.tile([0,.05,.2,.5,.6],(L,1))],-1),k,cu=True);u=ring(W2_+E,D_+E,y1+.015,.045);m.grid(np.stack([u,u*[.3,1,.3]+[0,.012,0]],1),np.zeros((L,2,2)),k)
    m.lathe([(0,0),(.075,.0),(.082,.02),(.05,.035),(.035,.06),(.062,.09),(.058,.13),(.02,.165),(0,.17)],BR,16,0,y1+.262,0)
    for sx in(1,-1):
        for sz in(1,-1):q=np.array([sx*(W2_+E),y1+.045,sz*(D_+E)]);m.tube([q,q+[0,-.05,0],q+[0,-.09,0],q+[0,-.27,0]],[.004,.004,.017,.006],(CLOTH,'#a8322a'),7);m.tube([[sx*W2_*.62,y1+.17,sz*.32],q+[-sx*.03,.02,-sz*.03]],.008,BR,6)
    for s in(1,-1):
        for z in(-.40,.40):m.tube([[s*PX,PH+.032,z],[s*(PX-.012),PH+.10,z],[s*(PX-.030),PH+.13,z]],.010,IR,6);m.box(s*PX-.034,PH-.034,z-.022,s*PX+.034,PH+.034,z+.022,IR,.004)
def pyeong(m): # open litter for ministers of the first rank and the old men of the Giroso
    poles(m,-2.95,2.95,RED);y=PH+.035;[m.beam([-PX-.02,PH+.02,z],[PX+.02,PH+.02,z],.05,.045,RED,.006) for z in(-.40,0,.40)];m.box(-.43,y,-.46,.43,y+.035,.46,RED,.008,.4);m.box(-.40,y+.034,-.43,.40,y+.060,.42,(MAT,'#b89a62'),.006,.2)
    a=np.linspace(0,2*PI,61);sp=lambda f:np.stack([np.sin(a)*(.36+.03*np.sin(a*4))*f,np.full(61,y+.064+.010*(1-f)),(.0+np.cos(a)*(.41+.03*np.sin(a*3)))*f],-1);m.grid(np.stack([sp(f) for f in(1,.98,.7,.35,.01)],1),np.stack([np.repeat(a[:,None]*.3,5,1),np.tile([0,.02,.2,.4,.6],(61,1))],-1),(CLOTH,'#b98a42'),cu=True)
    rg=np.random.default_rng(9) # leopard skin
    for i in range(190):
        t,q=rg.uniform(0,2*PI),math.sqrt(rg.uniform(0,.86));x,z=math.sin(t)*.35*q,math.cos(t)*.40*q;h=np.linspace(0,2*PI,8);r=rg.uniform(.011,.020);m.tube(np.c_[x+np.sin(h+t)[:6]*r,np.full(6,y+.0665+.010*(1-q)),z+np.cos(h+t)[:6]*r*1.2],.0036,(CLOTH,'#2a1c12'),3,cap=False)
    for s in(1,-1): # rail on three sides, higher behind
        for z in np.linspace(-.42,.42,8):m.box(s*.405-.010,y+.03,z-.010,s*.405+.010,y+.24,z+.010,RED,.002)
        m.box(s*.405-.017,y+.235,-.44,s*.405+.017,y+.268,.44,RED,.006,.4);m.box(s*.405-.010,y+.125,-.43,s*.405+.010,y+.143,.43,RED,.002,.4);m.box(s*.405-.019,y+.02,.415,s*.405+.019,y+.30,.45,RED,.005);m.lathe([(0,0),(.02,0),(.026,.02),(.012,.04),(0,.045)],BR,10,s*.405,y+.30,.432);m.box(s*.405-.019,y+.02,-.45,s*.405+.019,y+.52,-.415,RED,.005)
    [m.box(x-.010,y+.03,-.442,x+.010,y+.47,-.422,RED,.002) for x in np.linspace(-.36,.36,9)];m.box(-.43,y+.46,-.455,.43,y+.505,-.410,RED,.008,.4);m.box(-.41,y+.235,-.446,.41,y+.262,-.418,RED,.003,.4);m.box(-.20,y+.07,-.40,.20,y+.40,-.31,(CLOTH,'#4a5a78'),.045,.12)
    [m.box(s*PX-.034,PH-.034,z-.022,s*PX+.034,PH+.034,z+.022,IR,.004) for s in(1,-1) for z in(-.43,.43)]
def bow(P,n=6): # an even curve through the points
    P=np.array(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];o=[P[0]]
    for i in range(len(P)-1):
        a,b,c,d=Q[i:i+4]
        for t in np.linspace(0,1,n+1)[1:]:o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
def tack(m,lead=True): # saddle, cloths, girth, breast strap, crupper with red tassels, bridle, and the rope to the groom's hand
    L=(FINE,'#4a2416');RD=(CLOTH,'#a8322a');top=1.095
    def over(z0,z1,y0,mat,up,n=15,hw=lambda y:np.interp(y,[.6,.8,.95,1.05,1.12],[.225,.235,.225,.185,.0])): # cloth lying over the back
        s=np.linspace(-1,1,n);Y=y0+(top+.012-y0)*np.cos(s*PI/2)**.45;X=np.sign(s)*(hw(np.minimum(Y,1.108))+.012)*np.minimum(1,np.abs(s)*3.2)**.7;Z=np.linspace(z0,z1,9);G=np.stack([np.stack([X*(1+up*3)+np.sign(X)*up,Y+up,np.full(n,z)],-1) for z in Z],1);U=np.stack([np.tile(Z,(n,1)),np.repeat(s[:,None]*.5,9,1)],-1)/.45;m.grid(G,U,mat,flip=True,cu=True);m.grid(G-np.stack([np.sign(G[...,0])*.008,0*G[...,0]+.006,0*G[...,0]],-1),U,mat,cu=True)
        for q in(0,-1):m.tube(G[:,q],.008,(CLOTH,'#c8a050'),5,cap=False)
        for q in(0,-1):m.tube(G[q],.008,(CLOTH,'#c8a050'),5,cap=False)
    over(-.36,.34,.56,(CLOTH,'#38506a'),.006);over(-.27,.27,.74,(CLOTH,'#7a5a34'),.022)
    X=np.linspace(-1,1,13);Z=np.linspace(-.23,.23,13);G=np.stack([np.stack([X*.150,1.155-.075*np.abs(X)**1.8+np.full(13,.10*(abs(z)/.23)**3.2),np.full(13,z)],-1) for z in Z],1);U=np.stack([np.repeat(X[:,None]*.15,13,1),np.tile(Z,(13,1))],-1)/.45;m.grid(G,U,(CLOTH,'#5a2a1c'),flip=True,cu=True);m.grid(G-[0,.035,0],U,L,cu=True)
    for z,h in((.235,.16),(-.235,.13)):m.tube([[x*.155,1.125-.07*abs(x)**1.8+h*(1-x*x*.75),z*(1+.10*(1-x*x))] for x in np.linspace(-1,1,13)],.020,L,8);m.tube([[x*.10,1.128+h*(1-x*x*.55),z*(1.02+.10*(1-x*x))+.018*np.sign(z)] for x in np.linspace(-1,1,9)],.007,BR,6)
    a=np.linspace(0,2*PI,33);m.tube(np.c_[np.sin(a)*.236,.835-np.cos(a)*.27,.10+0*a],.011,(CLOTH,'#d0c4a0'),6,cap=False) # girth
    for s in(1,-1):
        X,Y,Z=s*.350,.575,.185;m.tube([[s*.17,1.07,.05],[s*.262,.94,.07],[s*.325,.80,.13],[X,Y+.13,Z]],.009,L,6,seg=.04);t=np.linspace(0,PI,11);m.tube(np.c_[X+np.cos(t)*.062,Y+.01+np.sin(t)*.125,Z+0*t],.0085,IR,7,cap=False);m.box(X-.062,Y-.012,Z-.050,X+.062,Y,Z+.050,IR,.004)
        C=[[s*.16,1.06,.22],[s*.232,.90,.44],[s*.19,.80,.62],[s*.0,.78,.70]];m.tube(C,.011,RD,6,seg=.04);K=[[s*.15,1.07,-.22],[s*.215,1.0,-.45],[s*.20,.90,-.72],[s*.075,.90,-.86],[0,.93,-.88]];m.tube(K,.011,RD,6,seg=.04)
        def tas(P,u):P=np.array(P);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.array([np.interp(u*l[-1],l,P[:,i]) for i in range(3)])+[s*.012,0,0];m.lathe([(0,.012),(.012,.006),(.012,-.006),(0,-.012)],BR,8,*q);m.tube([q,q+[s*.004,-.035,0],q+[s*.004,-.13,0]],[.005,.019,.012],RD,7)
        for u in(.35,.60,.85):tas(C,u);tas(K,u)
        H=[[0,1.500,.86],[s*.080,1.46,.90],[s*.095,1.34,1.00],[s*.075,1.20,1.17],[s*.062,1.12,1.23]];m.tube(H,.008,RD,6,seg=.03);m.tube([[s*.062,1.12,1.23],[s*.058,1.205,1.235],[0,1.235,1.225]],.008,RD,6,seg=.03);m.tube([[s*.062,1.12,1.23],[s*.040,1.055,1.20],[0,1.045,1.19]],.008,RD,6,seg=.03);m.lathe([(0,.010),(.016,.004),(.016,-.004),(0,-.010)],BR,10,s*.070,1.125,1.225)
        if lead is not None:m.tube(bow([[s*.070,1.12,1.22],[s*.125,1.21,.90],[s*.142,1.33,.60],[s*.143,1.435,.40],[s*.10,1.425,.31],[0,1.39,.27]] if lead else [[s*.070,1.12,1.22],[s*.125,1.20,.90],[s*.13,1.24,.55],[s*.075,1.36,.30],[0,1.38,.25]]),.0065,L,5,seg=.05) # reins to the rider's hands
    q=np.array([0,.76,.70]);m.tube([q,q+[0,-.05,.012],q+[0,-.24,.02]],[.010,.036,.022],RD,9)
    if lead:m.tube(bow([[-.06,1.09,1.22],[-.09,.955,1.37],[-.12,.935,1.55],HAND]),.008,(ROPE if 'ROPE' in globals() else CLOTH,'#b8a070'),6,seg=.05)
HAND=[-.13,.955,1.72] # where the groom holds the rope, seen from the middle of the horse
def matt(m): # straw mat to kneel on
    m.box(-.55,0,-.48,.55,.014,.48,(MAT,'#a8905c'),.004,.2);[m.box(-.555,-.002,z-.02,.555,.018,z+.02,(CLOTH,'#4a5a6a'),.003) for z in(-.46,.46)]
def still(f,dy=0.,tilt=0.): # set down on the ground
    def g(m):
        n=type(m)(77);f(n)
        if f is choh:wheel(n)
        p,q,u,c,t=n.arrays();a,b=math.cos(tilt),math.sin(tilt);R=np.array([[1,0,0],[0,a,-b],[0,b,a]]);p=p@R.T+[0,dy,0];return p,q@R.T,u,c,t
    return g
STILL=dict(x_vgama=still(gama,-.425),x_vpye=still(pyeong,-.66),x_vchoh=still(choh,.0,.247),x_mat=still(matt))
KINDS=dict(choh=choh,gama=gama,pyeong=pyeong,tack=tack,tacks=lambda m:tack(m,None))
if __name__=='__main__':
    from lib import Mesh
    for i,k in enumerate(sys.argv[1:] or KINDS):
        m=Mesh(1810+i);KINDS[k](m);pickle.dump(m,open(B+f'V_{k}.pkl','wb'));p=m.arrays();print(k,len(p[0]),'points',len(p[4]),'triangles',p[0].min(0).round(2),p[0].max(0).round(2))
    for k,f in STILL.items() if not sys.argv[1:] else():
        q=f(Mesh(1830));y=q[0][:,1].min();q=(q[0]-[0,y if k=='x_vchoh' else 0,0],*q[1:]);pickle.dump(q,open(B+f'M_{k}.pkl','wb'));print(k,q[0].min(0).round(2),q[0].max(0).round(2))
    m=Mesh(1820);wheel(m);pickle.dump(m,open(B+'V_wheel.pkl','wb'))
