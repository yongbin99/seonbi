"""Ways of the people and animals that walk through the market streets; used by plan.py.
Every way is a closed line walked in one direction at one speed, so those on it keep their distance. The ways lie beside each other and nest round the corner of Namdaemunno without crossing.
Two run up and down Jongno, one joins its western half with Namdaemunno, one the eastern half."""
import math,numpy as np
try:from scipy import ndimage
except ImportError:ndimage=None # only place_at is needed then (look.py)
STRIDE=dict(por1=1.270,por2=1.274,por3=1.274,por4=1.274,por5=1.274,yang1=1.149,yang2=1.174,wom1=.926,wom2=.923,wom3=.926,wom4=.923,boy1=.864,yang0=1.1446,por0=1.2679,wom0=.9344,boy0=.9772,ofw0=1.1464,stw0=1.1446,bea0=1.286,bea1=1.286,choh=1.286,gama=1.286,pyeong=1.286,min0=1.286,cou0=1.286,run0=1.281,lea0=1.281,spe0=1.281,cle0=1.119,cle1=1.119,gro0=1.252,tack=1.08,rid0=1.08,rid1=1.08,ox=1.12,pony=1.08,dog=.78,rat=.16) # metres per loop of the movement
JT=(2.75,1.6,.45,-.7,-1.85,-3.2);NT=(1.85,.65,-.65,-1.85);OPEN=dict(J=(4.0,3.15),N=(2.3,2.3)) # distances from the middle of the road; the way with JT[4:] is wide enough for loaded animals
class Ways:
    def __init__(s,Gd,occ0,occ,x0,z0,d,rg,deck=None):
        s.deck=deck
        s.G=Gd;s.rg=rg;s.x0,s.z0,s.d=x0,z0,d;n,m=occ.shape;X,Z=np.meshgrid(x0+(np.arange(m)+.5)*d,z0+(np.arange(n)+.5)*d);mid=(Gd.near(Gd.JL,X,Z)[2]<OPEN['J'][0]+.3)|((Gd.near(Gd.NL,X,Z)[2]<OPEN['N'][0]+.3)&(Z>8))
        s.C=ndimage.distance_transform_edt(~((occ==1)|((occ==3)&~((occ0==3)&mid))))*d;s.done=[]
    def clear(s,x,z):return ndimage.map_coordinates(s.C,[(z-s.z0)/s.d-.5,(x-s.x0)/s.d-.5],order=1,mode='nearest')
    def lane(s,line,t0,R,i0,i1,sep=.92): # the smoothest line near offset t0 that keeps R away from everything
        from scipy.spatial import cKDTree
        P=line[i0:i1];d=np.gradient(line,axis=0)[i0:i1];d/=np.hypot(d[:,0],d[:,1])[:,None];T=np.arange(-1.0,1.01,.05);n=len(P);t=t0+T[None]+0*P[:,:1];X=P[:,:1]-d[:,1:]*t;Z=P[:,1:]+d[:,:1]*t;a=np.arange(n)*.5
        want=.16*np.sin(a*.09+s.rg.uniform(0,6))+.10*np.sin(a*.21+s.rg.uniform(0,6));c=np.clip(R-s.clear(X,Z),0,None)*120+(T[None]-want[:,None])**2*2.
        if s.done:q=cKDTree(np.concatenate(s.done)).query(np.stack([X,Z],-1))[0];c=c+np.clip(sep-q,0,None)*160
        K=4;cost=c[0].copy();B=np.zeros((n,len(T)),int);sh=np.arange(-K,K+1)
        for i in range(1,n):
            M=np.full((len(sh),len(T)),1e9)
            for j,k in enumerate(sh):a_=slice(max(0,-k),len(T)-max(0,k));b_=slice(max(0,k),len(T)-max(0,-k));M[j,b_]=cost[a_]+(k*.05)**2*60
            b=M.argmin(0);B[i]=np.arange(len(T))-sh[b];cost=M.min(0)+c[i]
        j=int(cost.argmin());o=np.zeros(n)
        for i in range(n-1,-1,-1):o[i]=T[j];hit=c[i,j];j=B[i,j]
        o=ndimage.gaussian_filter1d(o,2.5);t=t0+o;p=np.stack([P[:,0]-d[:,1]*t,P[:,1]+d[:,0]*t],1);return p
    def close(s,parts,soft=1.1,step=.5): # one closed line at even steps, corners rounded
        p=np.concatenate(parts);q=np.r_[p,p[:1]];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=int(l[-1]/.1);u=np.arange(n)*l[-1]/n;r=np.stack([np.interp(u,l,q[:,i]) for i in(0,1)],1);r=ndimage.gaussian_filter1d(r,soft/.1,axis=0,mode='wrap')
        q=np.r_[r,r[:1]];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];m=int(round(l[-1]/step));u=np.arange(m)*l[-1]/m;r=np.stack([np.interp(u,l,q[:,i]) for i in(0,1)],1);return r,float(l[-1])
    def height(s,p,soft=1.7): # the ground, or the deck of a bridge where one lies over it
        y=s.G.street(p[:,0],p[:,1])[0]
        if s.deck is not None:
            T,h=s.deck
            for i,q in enumerate(T.query_ball_point(p[:,:2],.16)):
                if q:
                    v=h[q];v=v[(v>y[i]-.35)&(v<y[i]+.5)]
                    if len(v):y[i]=max(y[i],np.percentile(v,85))
        return (ndimage.gaussian_filter1d(y,soft,mode='wrap') if soft else y)-.006
def build(Gd,occ0,occ,x0,z0,d,rg,deck):
    w=Ways(Gd,occ0,occ,x0,z0,d,rg,deck);J,N=Gd.JL,Gd.NL;E=int(len(J)*.90);xn=lambda t:int(np.abs(J[:,0]-(N[0,0]-t)).argmin());lanes={};R=.5
    jl=lambda t,a,b,sep=.92,R=R:(lambda p:(w.done.append(p),p)[1])(w.lane(J,t,R,a,b,sep));nl=lambda t:(lambda p:(w.done.append(p),p)[1])(w.lane(N,t,R,4,len(N)-8))
    S=[jl(t,6,E,g,r) for t,g,r in zip(JT[2:],(1.,1.,1.1,1.36),(R,R,R,.80))] # straight through
    ro=[];C=lambda *q:ro.append(w.close(q))
    C(S[0],S[1][::-1]);C(S[2],S[3][::-1])
    k=5;A=[jl(t,6,xn(n)+1) for t,n in((JT[1],NT[1]),(JT[0],NT[0]))];An=[nl(NT[1]),nl(NT[0])];Bn=[nl(NT[2]),nl(NT[3])];Bj=[jl(t,xn(n),E) for t,n in((JT[1],NT[2]),(JT[0],NT[3]))]
    C(A[1],An[1],An[0][::-1],A[0][::-1]);C(Bj[1][::-1],Bn[1],Bn[0][::-1],Bj[0])
    V=(1.13,.98,1.04,1.09);return [dict(v=v,l=round(l,3),p=np.c_[r[:,0],w.height(r),r[:,1]].round(3)) for (r,l),v in zip(ro,V)],w
def rats(Gd,rg,n): # short dashes along the kerb of the ditch and back
    O=[]
    for i in range(n):
        ln,D=((Gd.JL,Gd.DR),(Gd.NL,Gd.DN))[i%4==3];a=int(rg.uniform(60,len(ln)*.8));m=int(rg.uniform(9,17));t=(D+rg.uniform(.42,.55))*rg.choice([-1,1]);P=ln[a:a+m];d=ln[a+m]-ln[a];d=d/np.hypot(*d);o=np.array([-d[1],d[0]]);q=np.r_[P+o*t,(P+o*(t+.10))[::-1]]
        w=Ways.__new__(Ways);w.G=Gd;r,l=w.close([q],.08,.25);O.append(dict(v=.55,l=round(l,3),dash=1,p=np.c_[r[:,0],Gd.street(r[:,0],r[:,1])[0]-.004,r[:,1]].round(3)))
    return O
def place_at(W,s,o=0.): # where a way is after s metres, o metres to its left, and the way it points
    n=len(W['p']);u=(s%W['l'])/W['l']*n;i=int(u)%n;f=u-int(u);p=W['p'][i]*(1-f)+W['p'][(i+1)%n]*f;b=W['p'][(i+2)%n]-W['p'][i-1];l=math.hypot(b[0],b[2]);return np.array([p[0]+b[2]/l*o,p[1],p[2]-b[0]/l*o]),math.atan2(b[0],b[2])
def inside(P,x,z,e=.4): # is this inside one of the plots of yards.json?
    for X,Z,r,a0,b0,a1,b1 in P:
        c,s=math.cos(r),math.sin(r);a=(x-X)*c-(z-Z)*s;b=(x-X)*s+(z-Z)*c
        if a0-e<a<a1+e and b0-e<b<b1+e:return True
    return False
def short(w,P,e=1.): # a way without the stretch that cuts into a plot, and where what walks on it is now
    p=np.array(w['p']);n=len(p);k=[i for i in range(n) if inside(P,p[i][0],p[i][2],e)]
    if not k:return w,lambda s:s
    a,b=k[0]-3,k[-1]+4;assert 0<a and b<n and b-a<n/3 and np.hypot(*(p[a]-p[b])[[0,2]])<4,(a,b,n);u=w['l']/n;q=p[a]+(p[b]-p[a])*np.linspace(0,1,2+int(np.hypot(*(p[a]-p[b])[[0,2]])/u))[1:-1,None];r=np.r_[p[:a+1],q,p[b:]]
    for _ in range(8):q=r.copy();q[a-3:a+7]=(r[a-4:a+6]+2*r[a-3:a+7]+r[a-2:a+8])/4;r=q # a round turn
    l=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[r,r[:1]][:,[0,2]],axis=0).T))];m=len(r);t=np.arange(m)*l[-1]/m;c=np.r_[r,r[:1]];r=np.stack([np.interp(t,l,c[:,i]) for i in range(3)],1).round(3)
    return dict(w,l=round(float(l[-1]),3),p=r.tolist()),lambda s:s if s<a*u else (s-(b-a)*u if s>b*u else a*u*(s-a*u)/((b-a)*u)*.2+a*u*.8)
def together(*names): # what several plans hold, as one: the ways are numbered on, and nothing of the streets stands inside a yard
    import json,os;H=os.path.dirname(os.path.abspath(__file__));o={};Y=json.load(open(H+'/yards.json')) if os.path.exists(H+'/yards.json') else {};B=Y.get('plots',())
    for f in names:
        q=Y if f=='yards' else json.load(open(os.path.join(H,f+'.json')));n=len(o.get('ways',()));at={}
        if f!='yards':import moved;moved.apply(q)
        if f!='yards' and B:
            for k in('things','people'):q[k]=[e for e in q.get(k,()) if not inside(B,e[1],e[3])]
            for i,w in enumerate(q.get('ways',())):q['ways'][i],at[i]=short(w,B)
        for k in('things','people','ways','movers','gone','zones'):o.setdefault(k,[]).extend([[e[0],e[1]+n,at[e[1]](e[2]) if e[1] in at else e[2]]+e[3:] for e in q['movers']] if k=='movers' else q.get(k,()))
    return o
