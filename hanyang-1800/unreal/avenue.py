"""Life on the Street of the Six Ministries (Yukjo-geori), before the old palace gate: called by fairs.py, adds to unreal/fairs.json.
Not a market: ministers carried by with runners who clear the way, officials on ponies led by grooms, clerks with document boxes, petitioners on their knees before the gates of justice, soldiers at the Ministry of War, chairs and ponies that wait, a few peddlers at the Jongno end.
Recorded: who might ride in what (open litter from the first rank, one-wheeled chair from the second), that runners called out to clear the road, the runners' dress, pale pink robes for the third rank and above and green ones below it since 1757, the leaf-shaped fan of the State Councillors. Guessed: how many went along and in what order, where people waited, the peddlers.
Offsets t are metres from the middle of the street, east positive; the line runs from Jongno north to the palace gate."""
import math,numpy as np
from scipy.spatial import cKDTree
import fairs as Fa,plan as P,walks
PI=math.pi;D=P.D;X=-538.;LANES=((3.1,-3.1),(20.6,17.4),(-17.4,-20.6),(11.6,9.0),(-9.0,-11.6));KEEP=[(-5.2,5.2)]+[(min(a,b)-.65,max(a,b)+.65) for a,b in LANES[1:]]
F=dict(n='ministries',p=[(X,-38.),(X,-602.)],half=25.6,w=LANES,keep=KEEP)
EAST=dict(nui=-577,nij=-466,nhs=-372,nho=-278,ngr=-122);WEST=dict(nye=-555,njc=-472,nsh=-404,nbj=-322,nhj=-228,ngj=-144) # State Council, Personnel, City Hall, Taxation, Club of Elders; Rites, Central Council, Inspectorate, War, Justice, Works
def mv(k,w,s,v,o=0.,start=None,size=1.,plain=False): # like plan.mover, but those who carry one thing together keep step
    R=P.RG;ani=k in('pony','tack','choh','gama','pyeong','ox','dog');n='yang' if k[:4]=='yang' else dict(ofw='off',stw='stu').get(k[:3],k[:3]);cl=lambda A:list(A[R.integers(len(A))]);one=[1,1,1]
    a=one if ani or plain else cl(P.DA[n]);b=one if ani or plain else cl(P.DB.get(n,[(1,1,1)]));t=one if ani else [round(float(q),3) for q in (P.SKN[n][R.integers(3)]*R.uniform(.94,1.06) if n in P.SKN else np.array([1,.97,.93])*R.uniform(.88,1.06))]
    P.MOVE.append([('A_' if ani else 'P_')+k,w,round(float(s),2),a,b,t,round(size,3),round(v/(walks.STRIDE[k]*size),4),round(float(R.random() if start is None else start),3),round(o,2)])
P.DA.update(squ=P.DA['buy'],off=[(1.02,.62,.60),(.20,.42,.25),(.24,.40,.22),(.17,.36,.25)]);P.PER.update(squ=6.2)
sz=lambda:float(np.clip(P.RG.normal(1,.025),.94,1.05))
def crew(w,s,v,kind,rank): # those who carry a chair, what goes before and behind; returns the length it takes before and behind
    g=float(P.RG.random());mv(kind,w,s,v,0,g)
    for i,z in enumerate((2.18,1.32,-1.32,-2.18)):mv('bea%d'%(i%2),w,s+z,v,0,g)
    if kind=='choh':mv('min0',w,s,v,0,g);[mv('bea1',w,s+.25,v,o,size=sz()) for o in(.98,-.98)]
    if kind=='pyeong':mv('cou0',w,s,v,0,g);mv('lea0',w,s-3.9,v,0.,size=1.);[mv('bea1',w,s+z,v,o,size=sz()) for z,o in((.3,1.05),(-.3,-1.05))]
    n=dict(choh=2,pyeong=3,gama=0)[kind];[mv('run0',w,s+4.6+i*1.75+P.RG.uniform(-.1,.1),v,o,size=sz()) for i in range(n) for o in(.95,-.95)]
    if kind=='gama':mv(P.pick(('bea1',1),('run0',1)),w,s+4.2,v,.3,size=sz());[mv(P.pick(('bea1',2),('cle0',1),('wom0',1)),w,s-3.7-i*1.4,v,o,size=sz()) for i,o in enumerate((.5,-.5)[:P.RG.integers(1,3)])];return 5.,6.
    e=s-(5.3 if kind=='pyeong' else 3.9)
    for i,(k,o) in enumerate((('cle0',.62),('cle1',-.62),('bea1',.7),('por0',-.7),('spe0',.6),('spe0',-.6))[:6 if rank else 4]):mv(k,w,e-(i//2)*1.45,v,o,size=sz())
    return 5.2+n*1.75,e-s+4.6
HANDZ=.384;HANDX=.342 # from the groom's middle back and across to the hand with the rope: measured on the figure
def ride(w,s,v,k,back=2): # an official on a led pony
    g=float(P.RG.random());o=.0;[mv(q,w,s,v,o,g) for q in('pony','tack')];mv(k,w,s,v,o,g);mv('gro0',w,s+1.72+HANDZ,v,HANDX-.13);[mv(q,w,s-1.95-i*1.3,v,(.5,-.5)[i%2],size=sz()) for i,q in enumerate(('cle0','bea0','run0')[:back])]
def street(no):
    L,G,n,lo,hi,occ0,solid=Fa.setup(F,no);R=P.RG;at=lambda t,z:(X+t,float(z));pal=lambda o:P.OUT[-1]
    def who(k,t,z,r,force=False,gap=.34):x,zz=at(t,z);return False if solid(x,zz) else P.person(k,x,zz,r,gap,force)
    def poles(t,z,r):P.poly(*at(t,z),r,-.3,.3,-2.8,2.8,3)
    face=lambda s:-s*PI/2 # those on the east side (s 1) look west
    # ---- soldiers drawn up before the Ministry of War, their officer before them
    z=WEST['nbj']+12.5
    for i in range(16):who('gua0',-23.9+(i%2)*1.25,z+(i//2)*1.06,PI/2,gap=.2)
    who('off0',-21.2,z+3.7,-PI/2);who('scr0',-21.0,z+4.9,-PI/2-.2);who('war0',-21.1,z+2.5,-PI/2);P.poly(X-22.6,z+3.7,0,-1.9,2.1,-4.6,4.6,3)
    # ---- before the gates
    def pony(t,z,r): # a saddled pony left waiting
        x,zz=at(t,z)
        if P.poly(x,zz,r,-.36,.36,-1.05,1.42,pad=.03,test=True):return False
        P.poly(x,zz,r,-.36,.36,-1.05,1.42,3);P.animal('ponys',x,zz,r,(1,1,1),1.);e=list(P.PPL[-1]);e[0]='A_tacks';P.PPL.append(e);return True
    np_=0
    for s,A in((1,EAST),(-1,WEST)):
        for k,z in A.items():
            hz=z+9*s # the rail lies to the left hand of the gate
            for q in(1,-1): # ponies beside the rail, or on the street side of the drain
                for j in range(2):
                    if R.random()<.78:
                        for t in(29.0,28.25,24.2):
                            if pony(s*(t+R.uniform(-.05,.05)),hz+s*(1.0+j*2.9)+R.uniform(-.15,.15),(0 if q>0 else PI)+R.normal(0,.05)):np_+=1;break
            who(P.pick(('squ1',1),('sit0',1.2),('ser0',.8)),s*24.1,hz+s*R.uniform(-.6,6),face(s)+R.normal(0,.8))
    # ---- chairs set down, their bearers at rest
    for s,z,k in((1,-566.5,'x_vpye'),(1,-589,'x_vgama'),(-1,-541,'x_vgama'),(1,-452.5,'x_vchoh'),(-1,-458,'x_vgama'),(1,-292,'x_vchoh'),(-1,-309,'x_vgama'),(-1,-390,'x_vgama'),(1,-137,'x_vpye'),(1,-355,'x_vgama'),(-1,-158,'x_vchoh')):
        for t in(23.6,23.0,14.4):
            r=(0 if R.random()<.5 else PI)+R.normal(0,.04);x,zz=at(s*t,z)
            if P.place(k,x,zz,r,.1,tilt=False,fit=[-.62,.62,-2.95,2.95]):
                for _ in range(4):
                    b,a=R.uniform(-2.6,2.6),R.choice([-1,1])*R.uniform(1.,1.5);who(P.pick(('squ1',2),('sit0',1.6),('ser0',1)),s*t+a,z+b,math.atan2(-a,-b*.3)+R.normal(0,.4))
                break
    # ---- petitioners on their knees before Justice, the Inspectorate and the City Hall, friends behind them
    for s,z,m in((-1,WEST['nhj'],15),(-1,WEST['nsh'],9),(1,EAST['nhs'],11)):
        for i in range(m):
            b=(i%5-2)*1.32+R.normal(0,.1);t=s*(24.45-1.5*(i//5))+R.normal(0,.07);r=-face(s)+R.normal(0,.10);x,zz=at(t,z+b)
            if R.random()<.72 and P.place('x_mat',x,zz,r,.0,lift=.006,fit=[-.5,.5,-.42,.42]):P.person('ple0',x,zz,r,force=True)
            elif R.random()<.7:who(P.pick(('squ1',1.4),('squ2',.8),('ple0',1)),t,z+b,r)
        for _ in range(7):who(P.pick(('buy0',1.4),('eld0',1),('lad0',1.2),('ven0',1),('ser0',1)),s*R.uniform(13.2,16.4),z+R.uniform(-4.5,4.5),-face(s)+R.normal(0,.4))
        for q in(1,-1):who('war0',s*24.6,z+q*3.7,face(s),gap=.2)
    # ---- notice boards and the writers of petitions
    for s,z in((1,-380.8),(-1,-218.)):
        for _ in range(16):t,b=s*R.uniform(22.6,24.7),R.uniform(-2.3,2.3);who(P.pick(('buy0',2),('stu0',1.4),('eld0',1),('ser0',1.6),('ven0',.8),('por0',0.),('lad0',.6)),t,z+b,math.atan2(X+s*27.8-X-t,-b*.6)+R.normal(0,.18),gap=.27)
        w=z+(-6.5 if s>0 else 6.5)
        for i in range(6):who(P.pick(('ple0',.6),('buy0',1.4),('eld0',1),('ven0',1),('squ1',.8)),s*(24.5-.72*(i//2)),w+(i%2-.5)*1.1+R.normal(0,.12),-face(s)+R.normal(0,.25),gap=.27)
    # ---- those who stand about before the gates
    for s,A in((1,EAST),(-1,WEST)):
        for z in A.values():
            for _ in range(int(R.integers(4,8))): # clerks and officials who have stopped to speak
                c=s*R.uniform(13.4,15.8) if R.random()<.35 else s*R.uniform(22.4,24.4);zc=z+R.choice([-1,1])*R.uniform(3.4,27);a=R.uniform(0,6.28);m=2 if R.random()<.6 else 3
                for j in range(m):b=a+j*2*PI/m+R.normal(0,.2);who(P.pick(('scr0',2.4),('off0',1.7),('stu0',1.),('buy0',1.3),('eld0',.6),('war0',.8)),c+math.sin(b)*.50,zc+math.cos(b)*.50,b+PI)
            for _ in range(6):who(P.pick(('war0',1.5),('ser0',1.3),('buy0',1),('scr0',.8)),s*R.uniform(22.3,24.6),z+R.uniform(-22,22),face(s)+(PI if R.random()<.5 else 0)+R.normal(0,.6))
    # ---- people who bow as someone of rank goes by, along the middle
    for _ in range(46): # others who have stopped in the middle to talk or look
        q=R.choice([-1,1]);t,z=q*R.uniform(6.3,7.6),-R.uniform(56,585);a=R.uniform(0,6.28);m=P.pick((1,1),(2,2),(3,1))
        for j in range(m):b=a+j*2*PI/m+R.normal(0,.2);who(P.pick(('buy0',2),('stu0',1.2),('ven0',1.),('eld0',1),('ser0',1.2),('scr0',1),('lad0',.6),('war0',.5)),t+math.sin(b)*.5*(m>1),z+math.cos(b)*.5*(m>1),b+PI)
    for _ in range(34):
        q=R.choice([-1,1]);z=-R.uniform(60,580)
        for j in range(int(R.integers(1,4))):who(P.pick(('bow0',3),('ser0',.7),('ven0',.4)),q*(6.3+R.uniform(0,.9)),z+j*.85+R.normal(0,.1),-q*PI/2+R.normal(0,.15))
    # ---- peddlers, thick at the Jongno end, a few farther up
    for s in(1,-1):
        for z,k in zip((-49,-56.5,-64,-72,-80.5,-90,-99.5,-109),(('d_soup','d_tob','d_shoe','d_cake','d_hat','d_wine','d_paper','d_nut') if s>0 else ('d_wine','d_cake','d_mok','d_soup','d_fruit','d_shoe','d_tob','d_umb'))):
            for t in(23.2,22.4,14.4):
                x,zz=at(s*t,z+R.uniform(-.8,.8));r=face(s)+R.normal(0,.06)
                if P.place(k,x,zz,r,.1):P.staff(k,x,zz,r,2.2);break
    for _ in range(46):
        q=R.choice([-1,1]);t=q*(R.uniform(22.3,24.3) if R.random()<.6 else R.uniform(13.2,16.2));z=-46-(R.random()**1.7)*530;k=P.pick(('s_5',1),('s_1',1.2),('s_3',1.),('s_0',.5),('x_jbas',.7),('x_jsak',.4),('x_dry',.5));x,zz=at(t,z);w=face(q)+R.normal(0,.3)
        if P.place(k,x,zz,w,.12):
            a=P.foot(k);P.person(P.pick(('sit0',2),('ven0',1),('ser0',.6)),*P.loc(x,zz,w,R.uniform(-.2,.2),a[2]-.36),w+R.normal(0,.2))
            if R.random()<.6:P.person(P.pick(('buy0',2),('ser0',1),('stu0',.6),('lad0',.6)),*P.loc(x,zz,w,R.uniform(-.4,.4),a[3]+.44),w+PI+R.normal(0,.3))
    P.loads(L,16,24.3,14,n-20)
    # ---- the ways, and who goes on them
    W=walks.Ways(G,occ0,P.OCC,P.X0,P.Z0,D,R);WY=[]
    for j,(a,b) in enumerate(LANES):
        z=[]
        for t in(a,b):p=W.lane(L,t,1.15 if j==0 else .5,8+3*(j>0),n-8-3*(j>0),4. if j==0 else 1.6);W.done.append(p);z.append(p)
        r,l=W.close([z[0],Fa.turn(z[0],z[1]),z[1][::-1],Fa.turn(z[1][::-1],z[0][::-1])],.8);WY.append(dict(v=(.95,1.06,1.1,1.02,.98)[j],l=round(l,3),p=np.c_[r[:,0],W.height(r),r[:,1]].round(3)))
    T=[(cKDTree(q['p'][:,[0,2]]),1.75 if i==0 else .66) for i,q in enumerate(WY)];P.PPL[:]=[p for p in P.PPL if not solid(p[1],p[3]) and all(a.query((p[1],p[3]))[0]>b for a,b in T)]
    R=P.RG=np.random.default_rng(1800) # the same order whatever stands about: the places to look from depend on it
    v=WY[0]['v'];E=WY[0]['l'];plan=[('choh',1),'rid0',('gama',0),('pyeong',1),'off','rid1',('choh',0),'rid0','sold',('gama',0),'rid1',('choh',1),'off','rid0',('gama',0),'rid1'];s=9.;gap=(E-9*len(plan)-150)/len(plan) # processions round the middle way
    for q in plan:
        if isinstance(q,tuple):a,b=crew(0,s+5,v,*q);a+=5;b=5 if q[0]!='gama' else 2
        elif q=='off':[mv(k,0,s+5-i*1.5,v,o,size=sz()) for i,(k,o) in enumerate((('run0',.0),('ofw0',.0),('cle1',.6),('bea1',-.6)))];a=6
        elif q=='sold':[mv('spe0',0,s+10-(i//2)*1.35,v,(.62,-.62)[i%2],size=sz()) for i in range(14)];a=11
        else:ride(0,s+3,v,q,int(R.integers(1,4)));a=6
        s+=a+gap*R.uniform(.75,1.1)+6
    print('middle way: used %.0f of %.0f m'%(s,E))
    MIX=(('cle0',2.),('cle1',1.6),('run0',1.8),('yang0',2.8),('ofw0',1.3),('stw0',1.),('bea0',1.),('por0',1.8),('wom0',1.),('boy0',.6),('spe0',.7),('dog',.25))
    for w in range(1,5):
        s=2.;v=WY[w]['v'];E=WY[w]['l']-4.;led=0
        while s<E:
            if w in(3,4) and led<3 and R.random()<.07 and s<E-9:ride(w,s+3.6,v,P.pick(('rid0',1),('rid1',.7)),1);s+=9.;led+=1;continue
            k=P.pick(*MIX);mv(k,w,s,v,R.uniform(-.16,.16),size=sz());s+=R.uniform(1.2,1.7) if R.random()<.38 else 1.7+R.exponential(8.5)
    for _ in range(170): # dung and ash in the road, scraps by the drains
        t=R.uniform(-5,5) if R.random()<.35 else R.choice([-1,1])*R.uniform(12.6,25);P.place(P.pick(('l_0',3.4),('l_1',.8),('l_2',.8),('l_3',.8),('l_4',.5),('l_6',.8),('l_7',.7)),*at(t,-R.uniform(44,598)),R.uniform(0,6.28),.0,lift=.004,fit=[-.3,.3,-.3,.3])
    for _ in range(15):
        x,z=at(R.choice([-1,1])*R.uniform(13,24.5),-R.uniform(45,595));r=R.uniform(0,6.28)
        if not P.poly(x,z,r,-.2,.2,-.4,.5,pad=.05,test=True):P.poly(x,z,r,-.2,.2,-.4,.5,3);P.animal('dogs',x,z,r,P.DOG[R.integers(len(P.DOG))],R.uniform(.85,1.1))
    m=len(P.OUT);Fa.keep(WY);P.litter(f'U_fair{no}',[(L,25.,3600,260,8200),(L,6.,1300,260,2300)],True)
    cl=[float(W.clear(np.array(q['p'])[:,0],np.array(q['p'])[:,2]).min()) for q in WY];import collections
    print('ministries: things',m,'standing',len(P.PPL),dict(collections.Counter(p[0] for p in P.PPL).most_common(30)),'\nwalking',len(P.MOVE),'waiting ponies',np_,'narrowest place of the ways',np.round(cl,2),flush=True)
