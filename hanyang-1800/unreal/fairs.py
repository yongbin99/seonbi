"""Goods, booths, people, animals and dirt for the two great markets outside the licensed streets: python3 unreal/fairs.py -> unreal/fairs.json, $HANYANG_WORK/b/U_fair*.pkl
Chilpae, outside Sungnyemun: fish above all, then rice and cloth. Ihyeon, on the road to the east gate: greens and fruit. "Greens of the eastern district, fish of Chilpae" is an old saying; which seller stood where is guessed.
Uses the placing of plan.py and the walking ways of walks.py, one street after the other. Runs before city.py, which leaves out the simple stalls, the standing people and the loose goods of the web version there ("gone", "zones")."""
import json,math,os,re,sys,collections,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import plan as P,walks,land
from scipy.spatial import cKDTree
PI=math.pi;J=lambda k:json.load(open(land.CY+k+'.json'));D=P.D;OLD=re.compile(r'[NE]_(st[a-h]|vg[gst]|bsk|tof|gsp|cut|psn|ox[ab]|pny|fwd)$');KEEP={'guard','soldier','official','off','eunuch'}
def fr(o,a,b):x,z,r=o;return P.loc(x,z,r,a,b)
class Ground: # what plan.py and walks.py ask the ground for
    def __init__(s,line,pond=None):s.JL=s.NL=line;s.pond=pond;s.near=land.Gd.near;s.ST=[]
    def base(s,x,z,k=0):return land.height(x,z)
    def street(s,x,z):y=land.height(x,z);o=np.zeros(np.shape(y));return y,o,o,o
    def stream(s,x,z):
        x=np.asarray(x,float);z=np.asarray(z,float);e=land.stream(x,z)[0]
        if s.pond:a,b,r,w,d=s.pond;c,q=math.cos(r),math.sin(r);u=np.abs((x-a)*c-(z-b)*q)-w/2;v=np.abs((x-a)*q+(z-b)*c)-d/2;e=np.minimum(e,np.maximum(u,v))
        return e,
GATE=(-677,1116,-.7453);MK=(1544,-86.4,.0516);JN=(2316,-127.6,.0558);OU=(2368.9,-133.2,.2946);POND=(-746,1141.5,-.187,44,30)
FISH=[('d_fmat',4.2),('d_fish',3.2),('d_poll',1.7),('d_jeot',1.7),('d_crab',1.6),('d_dry',1.5),('d_salt',1.)]
def chil(s,side): # s: metres along the way from the gate
    if s<118:return [('d_heap',1.3),('d_pars',1.1),('d_melon',1.2),('d_straw',.9),('d_tob',.8),('d_fmat',1.6),('d_fish',.8),('d_veg2',.8),('d_shoe',.5),('d_hat',.4),('d_chil',.6)]
    if s<222:return FISH+[('d_bird',.25)]
    if s<262:return [('d_rice3',2.4),('d_rice',2.),('d_rice2',1.8),('d_grain2',1.2),('d_grain',1.2),('d_salt',1.),('d_fmat',1.3),('d_jeot',.9),('d_dry',.6),('d_malt',.4)]
    return [('d_cot',2.2),('d_old',2.),('d_wad',1.7),('d_col',.7),('d_shoe',.9),('d_straw',.8),('d_pot',.8),('d_fmat',1.6),('d_poll',1.1),('d_fish',.7),('d_hat',.5),('d_iron',.4)]
GREEN=[('d_heap',3.2),('d_veg2',2.4),('d_veg',2.6),('d_pars',1.3),('d_melon',2.1),('d_chil',1.),('d_fruit',1.5),('d_nut',1.)]
def ihye(s,side):
    if s<52:return GREEN[:5]+[('d_rice2',.9),('d_grain2',1.1),('d_grain',.7),('d_fruit',.8)]
    if s<140:return GREEN+[('d_tofu',.7)]
    return GREEN[:5]+[('d_cot',.9),('d_old',.9),('d_straw',1.),('d_pot',.8),('d_wood',1.),('d_mok',.7),('d_poll',.6),('d_iron',.5)]
def gatefolk(s,side):return [('d_heap',1.8),('d_wood',1.3),('d_straw',1.2),('d_pars',.8),('d_melon',.8),('d_shoe',.4),('d_tob',.6),('d_pot',.5)]
# name, corners of the line, goods row, fronts, booths, trades, food (how many booths, how much of them food), offsets of the ways (the second pair is the wide one), share left out, people who chat, resting porters, heaps, animals
FAIRS=[dict(n='chilpae',sit=280,p=[fr(GATE,0,8),fr(GATE,0,36),(-714,1167),(-738,1170.4),(-806,1157.6),(-858.4,1145),(-910.1,1129.4),(-966.6,1109.3),(-1022,1086.5)],D=8.1,f=9.1,cen=4.35,t=chil,food=(.72,.40),w=((2.25,1.3),(-.1,-1.85)),lo=17,thin=0,talk=62,rest=34,heaps=150,beasts=42,pond=POND,half=8.6),
    dict(n='ihyeon',sit=300,eat=.5,p=[fr(MK,-114,0),fr(MK,110,0)],D=10.35,f=12.3,cen=5.25,t=ihye,food=(.95,.12),w=((2.15,1.2),(-.2,-1.95)),lo=0,thin=0,talk=46,rest=26,heaps=110,beasts=34,half=11.),
    dict(n='ingate',sit=20,p=[fr(JN,-73,0),fr(JN,-6,0)],D=10.35,f=12.3,cen=5.6,t=gatefolk,food=(.4,.6),w=((2.15,1.15),(-.25,-1.85)),lo=0,thin=.80,talk=9,rest=9,heaps=24,beasts=9,half=10.),
    dict(n='outgate',sit=20,p=[fr(OU,27,0),fr(OU,97,0)],D=9.2,f=10.9,cen=5.,t=gatefolk,food=(.45,.6),w=((2.15,1.15),(-.25,-1.85)),lo=0,thin=.72,talk=9,rest=10,heaps=26,beasts=10,half=9.)]
P.LOW|={'d_fmat','d_heap','d_pars'};P.SEL.update(d_fmat=(0,-.98),d_heap=(1.35,1.3),d_pars=(0,-1.05),d_melon=(.1,-.8),d_jeot=(.3,-.95),d_poll=(.5,.15))
_sp=P.SPILL;P.SPILL=lambda k:{'d_fmat':'s_2','d_poll':'s_2','d_crab':'s_2','d_jeot':'s_4','d_heap':P.pick(('s_0',1),('s_6',1.5)),'d_pars':'s_6','d_melon':P.pick(('s_1',1),('s_5',1)),'d_cot':'x_crate'}.get(k) or _sp(k)
SITES=J('sites');FOLK=J('people')['A'];HOUSES=J('houses');REST=J('rest')['objs'];TREES=np.load(land.CY+'plants.npy').astype(float);TREES=TREES[TREES[:,4]<9]
out=dict(things=[],people=[],ways=[],movers=[],gone=[],zones=[]);lit=[]
def turn(a,b): # round the end of a way in a loop, not on the heel: from the end of a to the end of b
    p,q=a[-1],b[-1];m=(p+q)/2;v=q-p;h=np.hypot(*v)/2;v=v/h/2;u=a[-1]-a[-5];u=u-v*(u@v);u/=np.hypot(*u);R=max(.95,h*1.02);c=m+u*(math.sqrt(R*R-h*h)+.25);g=math.pi-math.asin(min(1,h/R));t=np.linspace(-g,g,25);return np.array([c+R*(math.sin(k)*v+math.cos(k)*u) for k in t])
def setup(F,no): # the ground, what already stands there, and the numbers of its own for one street
    L=land.Gd.fine(np.array(F['p'],float),.5);G=P.Gd=Ground(L,F.get('pond'));P.OUT[:]=[];P.PPL[:]=[];P.TK[:]=[];P.MOVE[:]=[];P.TIGHT[:]=[];P.RTV.clear();P.RG=np.random.default_rng(1806+no);P.X0,P.Z0=[float(v) for v in np.floor(L.min(0)-32)];P.X1,P.Z1=[float(v) for v in np.ceil(L.max(0)+32)];P.NX,P.NZ=int((P.X1-P.X0)/D),int((P.Z1-P.Z0)/D);P.OCC=np.zeros((P.NZ,P.NX),np.uint8);T=cKDTree(L);n=len(L);near=lambda x,z:T.query((x,z));box=lambda x,z,m=20:P.X0-m<x<P.X1+m and P.Z0-m<z<P.Z1+m
    for l in SITES.values():
        for ks,x,y,z,r,t,pv,sl,v in l:
            if pv or not box(x,z):continue
            d,i=near(x,z)
            if any(OLD.match(k) for k in ks) and d<F['half']+3:out['gone'].append([round(x,2),round(z,2)]);continue
            for k in ks:P.poly(x,z,r,*P.foot(k),1)
    for h in HOUSES:
        if box(h[1],h[3]):f=P.foot('H_'+h[0]+('_1' if h[0]=='h6' else ''));P.poly(h[1],h[3],h[4],*((-f[1],-f[0],f[2],f[3]) if h[5]<0 else f),1)
    for o in REST:
        if box(o[1],o[3]):P.poly(o[1],o[3],o[4],-o[5]/2-1,o[5]/2+1,-o[6]/2-1,o[6]/2+1,1)
    for q in TREES:
        if box(q[0],q[2]):P.poly(q[0],q[2],0,-.5,.5,-.5,.5,1)
    if G.pond:a,b,r,w,d=G.pond;P.poly(a,b,r,-w/2,w/2,-d/2,d/2,1,1.2)
    if F.get('full'):F['full'](F,L,box)
    zone=F['half']+.6;out['zones'].append([L[::8].round(1).tolist()+[L[-1].round(1).tolist()],zone])
    for a in FOLK:
        if box(a[1],a[3]) and (a[0] in KEEP or near(a[1],a[3])[0]>=zone):P.poly(a[1],a[3],0,-.3,.3,-.3,.3,3);P.TK.append((a[1],a[3]))
    dr=np.gradient(L,axis=0)
    for q in land.WD['roads']: # the mouths of lanes stay open
        p=np.array(q['p'],float).reshape(-1,2)
        for a,b in zip(p[:-1],p[1:]):
            e=(a+b)/2;l=np.hypot(*(b-a));d,i=near(*e)
            if l<.1 or not box(*e) or (d<13 and abs((b-a)[0]*dr[i][1]-(b-a)[1]*dr[i][0])/l/np.hypot(*dr[i])<.45):continue
            P.poly(e[0],e[1],math.atan2(b[0]-a[0],b[1]-a[1]),-max(1.1,q['w']*.32),max(1.1,q['w']*.32),-l/2,l/2,2)
    tt=[t for w in F['w'] for t in w];lo,hi=min(tt)-.55,max(tt)+.5;walks.OPEN['J']=walks.OPEN['N']=(hi,-lo)
    for i in range(n-1):
        e=L[i+1]-L[i]
        for a,b in F.get('keep',((lo,hi),)):P.poly(L[i,0],L[i,1],math.atan2(-e[1],e[0]),-.45,.45,a,b,2)
    occ0=P.OCC.copy();return L,G,n,lo,hi,occ0,lambda x,z:any(occ0[int((z+b-P.Z0)/D),int((x+a-P.X0)/D)]==1 for a in(-.2,0,.2) for b in(-.2,0,.2))
def keep(R): # adds what was planned for one street to the rest
    P.RTV.update({i:q['v'] for i,q in enumerate(R)});P.variety();P.doings();m=len(out['ways']);out['ways']+=[dict(q,p=q['p'].tolist()) for q in R];out['movers']+=[[e[0],e[1]+m]+e[2:] for e in P.MOVE];out['people']+=P.PPL;out['things']+=[['M_'+o[0]]+o[1:] for o in P.OUT]
def fair(F,no):
    L,G,n,lo,hi,occ0,solid=setup(F,no);pl=P.place
    if F['thin']:P.place=lambda k,*a,**k_:False if P.RG.random()<F['thin'] else pl(k,*a,**k_)
    P.row(L,F['D'],F['f'],lambda i,s:(lambda t:t+[(k,.045*sum(b for _,b in t)*w*F.get('eat',1)) for k,w in(('d_soup',1.3),('d_wine',1.1),('d_grid',1.),('d_cake',1.),('d_tofu',.6))])(F['t'](i*.5,s)),F['cen'],lambda i,s:F['food'],F['lo']*2);P.place=pl;P.OUT[:]=[o for o in P.OUT if o[0] not in('x_slab','x_plank')];nd=collections.Counter(o[0] for o in P.OUT if o[0][0]=='d')
    for _ in range(F['sit']): # people from the country who squat by the way with a basket or two
        i=int(P.RG.uniform(F['lo']*2+6,n-8));q=P.RG.choice([-1,1]);t=q*P.RG.uniform((hi if q>0 else -lo)+.75,F['half']-1.2);d=L[i+3]-L[i-3];d=d/np.hypot(*d);c=F['t'];k=P.SPILL(P.pick(*c(i*.5,q)));x,z=L[i,0]-d[1]*t,L[i,1]+d[0]*t;w=math.atan2(d[1]*q,-d[0]*q)+P.RG.normal(0,.35)
        if P.place(k,x,z,w,.12):
            a=P.foot(k);P.person(P.pick(('sit0',2.4),('ser0',.5),('ven0',.7)),*P.loc(x,z,w,P.RG.uniform(-.3,.3),a[2]-.34),w+P.RG.normal(0,.2))
            if P.RG.random()<.55:P.person(P.pick(('buy0',2),('ser0',1),('ven0',1.6),('lad0',1.2),('eld0',.6)),*P.loc(x,z,w,P.RG.uniform(-.5,.5),a[3]+.42),w+PI+P.RG.normal(0,.3))
    P.loads(L,F['rest'],F['half'],F['lo']*2,n-6);P.groups(L,F['talk'],F['half']-1,F['lo']*2,n-6)
    W=walks.Ways(G,occ0,P.OCC,P.X0,P.Z0,D,P.RG,F.get('deck'));R=[]
    u=len(F['w'])-1;P.WIDE={u} # the last pair has the broad way
    for j,(a,b) in enumerate(F['w']):
        z=[]
        for t in(a,b):wide=j==u and t==min(a,b);p=W.lane(L,t,.72 if wide else .5,9,n-9,1.55 if wide else 1.36 if j==u else 1.0 if j==0 else 1.12);W.done.append(p);z.append(p)
        r,l=W.close([z[0],turn(z[0],z[1]),z[1][::-1],turn(z[1][::-1],z[0][::-1])],.8);v=(1.09,.97,1.04)[j];R.append(dict(v=v,l=round(l,3),p=np.c_[r[:,0],W.height(r),r[:,1]].round(3)))
    S=[(cKDTree(q['p'][:,[0,2]]),1. if i==u else .64) for i,q in enumerate(R)];P.PPL[:]=[p for p in P.PPL if not solid(p[1],p[3]) and all(a.query((p[1],p[3]))[0]>b for a,b in S)];P.fill(R,F.get('mean') or (5.6 if not F['thin'] else 11.))
    for _ in range(F['heaps']):
        i=int(P.RG.uniform(8,n-8));t=P.RG.choice([-1,1])*(P.RG.uniform(F['half']-2.6,F['half']+1.6) if P.RG.random()<.6 else P.RG.uniform(2.2,F['half']-2));d=L[i+3]-L[i-3];d=d/np.hypot(*d);P.place(P.pick(('l_0',2.2),('l_1',1.3),('l_2',1.6),('l_3',1),('l_4',.9),('l_5',.4),('l_6',1),('l_7',1)),L[i,0]-d[1]*t,L[i,1]+d[0]*t,P.RG.uniform(0,6.28),.0,lift=.004,fit=[-.3,.3,-.3,.3])
    for _ in range(F['beasts']):
        i=int(P.RG.uniform(F['lo']*2+6,n-8));t=P.RG.choice([-1,1])*P.RG.uniform(max(-lo,hi)+.5,F['half']+1);d=L[i+3]-L[i-3];d=d/np.hypot(*d);k=P.pick(('dogs',1.4),('hen',1.8),('pig',.8));x,z,r=L[i,0]-d[1]*t,L[i,1]+d[0]*t,P.RG.uniform(0,6.28);h=dict(dogs=[-.2,.2,-.4,.5],hen=[-.7,.7,-.7,.7],pig=[-.25,.25,-.5,.7])[k]
        if P.poly(x,z,r,*h,pad=.05,test=True):continue
        P.poly(x,z,r,*h,3)
        if k=='hen':[P.animal('hen',*P.loc(x,z,r,a+P.RG.normal(0,.08),b+P.RG.normal(0,.08)),P.RG.uniform(0,6.28),P.HEN[P.RG.integers(len(P.HEN))],P.RG.uniform(.92,1.08)) for a,b in((0,0),(.5,.32),(-.42,.44),(.22,-.5),(-.5,-.3))[:P.RG.integers(3,6)]]
        else:P.animal(k,x,z,r,P.DOG[P.RG.integers(len(P.DOG))] if k=='dogs' else (1,1,1),P.RG.uniform(.85,1.1))
    keep(R);q=n*.5;t=F.get('lit');P.litter(f'U_fair{no}',[(L[F['lo']*2:],F['half']+.5,int(q*(t or (26 if not F['thin'] else 12))),int(q*.4),int(q*(t/2 if t else 7)))],2 if t else False)
    cl=[float(W.clear(np.array(v['p'])[:,0],np.array(v['p'])[:,2]).min()) for v in R];print(F['n'],'%.0f m'%q,'displays',sum(nd.values()),dict(nd.most_common()),'standing',len(P.PPL),'walking',len(P.MOVE),'narrowest place of the ways',np.round(cl,2),flush=True)
if __name__=='__main__':
    sys.modules['fairs']=sys.modules['__main__'];import avenue;f=HERE+'/fairs.json'
    if sys.argv[1:]==['avenue']:old=json.load(open(f));[out[k].extend(old[k][:old['n'][k]]) for k in out] # only the street of the ministries anew
    else:
        for i,F in enumerate(FAIRS):fair(F,i)
    n={k:len(v) for k,v in out.items()};avenue.street(len(FAIRS));out['n']=n;json.dump(out,open(f,'w'),separators=(',',':'));print({k:len(v) for k,v in out.items()},os.path.getsize(f)>>10,'KB')
